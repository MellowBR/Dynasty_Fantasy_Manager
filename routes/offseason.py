"""
routes/offseason.py — Offseason flow: standings, lottery, rollover.

Steps:
  1. Close Season (import standings)
  2. Lock Draft Order (lottery for picks 1-6 — M15)
  3. Update ESPN Values
  4. Season Rollover
  5-7. Rookie Draft, Keepers, FA Auction (informational)
"""

import hashlib
import json as _json
import random
import secrets
import requests as req
from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for
from flask_login import login_required, current_user
from models import (
    db, Team, Pick, Player, SalaryHistory, AuctionLog, PlayerHistory,
    SeasonStandings, DraftLotteryResult, AppConfig, LotteryAudit,
    get_config, set_config, get_current_season, is_offseason,
    SALARY_CAP, MY_OWNER_ID, MY_TEAM_NAME, LEAGUE_ID,
    espn_final_import, latest_espn_import,
)
from routes.auth import admin_required

offseason_bp = Blueprint("offseason", __name__)

SLEEPER_BASE = "https://api.sleeper.app/v1"

# ── M15: fonte única da configuração do lottery ───────────────────────────────
# seed_idx → peso (bolinhas). seed 1 = 12º (pior); seed N = (13 - N)º colocado.
# Decisão da liga 05/06/2026: 6 seeds — o 7º colocado entra com 1 bolinha.
# M24 (owner, 16/12/2026): o padrão é 24/12/6/3/2/1 (soma 48), a regra da liga e o
# conjunto do sorteio oficial de 2026. Os pesos seguem editáveis por execução; isto é
# só o valor inicial. TODOS os pontos do lottery (pool, simulação, persistência,
# fronteira, legendas, paleta) derivam daqui. Sorteios já gravados guardam os próprios
# pesos e pool (`LotteryAudit`) e não dependem deste valor.
DEFAULT_LOTTERY_WEIGHTS = {1: 24, 2: 12, 3: 6, 4: 3, 5: 2, 6: 1}


def _normalize_weights(weights):
    """Normaliza weights (chaves int ou str, vindos de JSON ou do default) → {int: float}."""
    if not weights:
        weights = DEFAULT_LOTTERY_WEIGHTS
    return {int(k): float(v) for k, v in weights.items()}


def _seed_rank(seed_idx) -> int:
    """seed 1 = 12º (pior colocado). Rank no standing = 13 - seed."""
    return 13 - int(seed_idx)


# ── M8: Auditable draw via literal balls + seed ───────────────────────────────

def _draw_weighted_lottery(pool: list, seed: str) -> list:
    """
    Pure, testable draw for the lottery picks using literal balls (each team
    repeated 'weight' times) + random.shuffle with a seeded RNG.

    Option B (continuous seed): random.seed(seed) called ONCE at start.
    Subsequent shuffles consume the RNG state; determinism is preserved as
    long as same seed + same pool are provided.

    pool: list of {"team_id", "team_name", "weight"} (N items; N = nº de seeds)
    seed: hex string (secrets.token_hex result)
    returns: list of N {"pick_number", "team_id", "team_name"}

    M15: a contagem de picks deriva de len(pool) (NUNCA de constante global),
    garantindo que audits antigas de 5 seeds reproduzam exatamente 5 picks.
    """
    # Expand into literal balls
    balls = []
    for entry in pool:
        balls.extend([(entry["team_id"], entry["team_name"])] * int(entry["weight"]))

    random.seed(seed)

    results = []
    for pick_num in range(1, len(pool) + 1):
        if not balls:
            break
        random.shuffle(balls)
        drawn_team_id, drawn_team_name = balls[0]
        results.append({
            "pick_number": pick_num,
            "team_id": drawn_team_id,
            "team_name": drawn_team_name,
        })
        balls = [b for b in balls if b[0] != drawn_team_id]

    return results


def _compute_result_hash(lottery_picks: list) -> str:
    """SHA256 of 'picknum:team_name' comma-joined, for tampering detection.
    M15: deriva do tamanho da lista recebida — mesmo algoritmo p/ qualquer nº
    de seeds (5 ou 6); audits antigas mantêm o mesmo hash."""
    ordered = sorted(lottery_picks, key=lambda p: p["pick_number"])
    key = ",".join(f"{p['pick_number']}:{p['team_name']}" for p in ordered)
    return hashlib.sha256(key.encode("utf-8")).hexdigest()


# ── M15: builders únicos de pool / fronteira / ordem padrão ───────────────────

def _build_lottery_pool(standings, weights=None):
    """Pool do lottery a partir dos standings + weights. Fonte única:
    seed i → rank (13-i). Retorna lista ordenada por seed
    [{team_name, team_id, seed, weight}, ...], só com times presentes nos standings."""
    by_rank = {s.rank: s for s in standings}
    w = _normalize_weights(weights)
    pool = []
    for seed_idx in sorted(w.keys()):
        s = by_rank.get(_seed_rank(seed_idx))
        if s:
            pool.append({
                "team_name": s.team_name,
                "team_id": s.team_id,
                "seed": seed_idx,
                "weight": w[seed_idx],
            })
    return pool


def _playoff_finalists(playoff, standings):
    """(campeão, vice) entre os times de playoff, ou None quando a regra vigente não se
    aplica: finalistas ainda desconhecidos, só um marcado, mais de um de cada, o mesmo
    time nos dois papéis ou finalista fora dos times de playoff. Esses casos não são
    decididos aqui (regra de liga): a ordem sai provisória."""
    champions = [s for s in standings if s.is_champion]
    runners = [s for s in standings if s.is_runner_up]
    if len(champions) != 1 or len(runners) != 1:
        return None
    champ, vice = champions[0], runners[0]
    in_playoff = {id(s) for s in playoff}
    if champ is vice or id(champ) not in in_playoff or id(vice) not in in_playoff:
        return None
    return champ, vice


def _build_fixed_picks(standings, num_lottery_seeds):
    """Picks fixos (os times fora do lottery), logo após os picks do lottery.

    M23 — regra vigente (owner, 16/12/2026): campeão na última escolha, vice na
    penúltima, e os demais times de playoff nas anteriores pela posição na temporada
    regular, do pior para o melhor. Ex (6 seeds): 7–10 = demais por rank decrescente,
    11 = vice, 12 = campeão. Cada time aparece uma única vez.

    Enquanto campeão e vice não forem conhecidos (ou nos casos que a regra não cobre —
    `_playoff_finalists`), a ordem é a da temporada regular, do pior para o melhor, e
    cada pick sai com `provisional: True`. Quem persiste ordem oficial recusa
    provisória (`run_lottery`/`replace`); quem projeta a exibe como não travada."""
    lottery_ranks = {_seed_rank(i) for i in range(1, num_lottery_seeds + 1)}
    playoff = sorted((s for s in standings if s.rank not in lottery_ranks),
                     key=lambda s: -s.rank)                     # do pior para o melhor
    finalists = _playoff_finalists(playoff, standings)
    if finalists:
        champ, vice = finalists
        order = [s for s in playoff if s is not champ and s is not vice] + [vice, champ]
    else:
        order = playoff
    return [{"pick_number": num_lottery_seeds + 1 + i, "team_name": s.team_name,
             "team_id": s.team_id, "source": "standings",
             "provisional": finalists is None}
            for i, s in enumerate(order)]


def fixed_order_is_provisional(standings, weights=None):
    """True quando as escolhas fixas ainda são provisórias (sem campeão e vice válidos).
    Mesma decisão de `_build_fixed_picks` — não há segunda definição."""
    pool = _build_lottery_pool(standings, weights)
    fixed = _build_fixed_picks(standings, len(pool))
    return any(f["provisional"] for f in fixed)


def _build_default_draft_order(standings, weights=None, with_status=False):
    """Ordem completa picks 1-12 por standings, SEM sorteio real (fallback de
    projeção quando não há lottery). Picks 1..N = seeds (rank 13-seed, worst
    first); picks N+1..12 = fixos. Mesma fonte/fronteira do sorteio real.

    S3: retorna [(pick_number, team_id, team_name), ...] — o `team_id` é a chave
    estável do join da projeção; o `team_name` fica só como rótulo. Não altera o
    sorteio nem a auditoria (M8): `_build_lottery_pool`/`_build_fixed_picks`, que
    alimentam o `pool_json` congelado, seguem intocados.

    M23: com `with_status=True` cada item ganha um 4º campo, `provisional` (True nas
    escolhas fixas enquanto campeão e vice não forem conhecidos — `_build_fixed_picks`);
    sem o parâmetro a forma é a de sempre (3 campos)."""
    w = _normalize_weights(weights)
    by_rank = {s.rank: s for s in standings}
    order = []
    for seed_idx in sorted(w.keys()):
        s = by_rank.get(_seed_rank(seed_idx))
        if s:
            order.append((seed_idx, s.team_id, s.team_name, False))
    num_seeds = len(order) if order else len(w)
    for f in _build_fixed_picks(standings, num_seeds):
        order.append((f["pick_number"], f["team_id"], f["team_name"], f["provisional"]))
    return order if with_status else [o[:3] for o in order]


# ── Helper: step status ─────────────────────────────────────────────────────

def _get_step_statuses():
    """Compute status of each offseason step."""
    season = get_current_season()
    step = int(get_config("offseason_step", "0"))

    standings_exist = SeasonStandings.query.filter_by(season=season).count() > 0
    lottery_locked = DraftLotteryResult.query.filter_by(
        season=season + 1, locked=True).count() > 0
    espn_updated = get_config("espn_values_updated", "false") == "true"
    # OFF26-25: DUPLA condição no passo 4. A flag acima é confirmação HUMANA e continua
    # valendo (passo 3 do painel, intacto); a condição abaixo é a MECÂNICA — derivada do
    # registro real de import, para a season que o rollover vai valorizar. Sozinha, a flag
    # nunca soube QUAL tabela estava no banco: podia estar `true` desde uma provisória de
    # junho, e o rollover (once-only) rodava sobre ela sem recusa.
    espn_final = espn_final_import(season + 1) is not None
    rollover_done = get_config("rollover_done", "false") == "true"
    rookie_done = get_config("rookie_draft_done", "false") == "true"
    auction_done = get_config("auction_done", "false") == "true"
    # OFF26-1: passo 6 concluído = snapshot canônico da janela de cortes existe
    from models import CutWindowAudit
    cuts_done = CutWindowAudit.query.filter_by(
        season=season, is_canonical=True).count() > 0

    steps = [
        {"num": 1, "name": "Fechar Temporada", "key": "season_closed",
         "done": standings_exist, "locked": False},
        {"num": 2, "name": "Travar Sorteio do Draft", "key": "season_locked",
         "done": lottery_locked, "locked": not standings_exist},
        {"num": 3, "name": "Atualizar ESPN Values", "key": "espn_values_updated",
         "done": espn_updated, "locked": False},
        {"num": 4, "name": "Season Rollover", "key": "rollover_done",
         "done": rollover_done,
         "locked": not (lottery_locked and espn_updated and espn_final)},
        {"num": 5, "name": "Rookie Draft", "key": "rookie_draft_done",
         "done": rookie_done, "locked": False},
        {"num": 6, "name": "Definir Keepers / Cortes", "done": cuts_done, "locked": False},
        {"num": 7, "name": "FA Auction", "key": "auction_done",
         "done": auction_done, "locked": False},
    ]

    for s in steps:
        if s["done"]:
            s["status"] = "done"
        elif s.get("locked"):
            s["status"] = "locked"
        else:
            s["status"] = "pending"

    return steps


# ── Page route ───────────────────────────────────────────────────────────────

@offseason_bp.route("/offseason")
@login_required
def offseason_page():
    season = get_current_season()
    steps = _get_step_statuses()
    standings = SeasonStandings.query.filter_by(season=season)\
        .order_by(SeasonStandings.rank).all()
    lottery = DraftLotteryResult.query.filter_by(season=season + 1)\
        .order_by(DraftLotteryResult.pick_number).all()
    teams = Team.query.order_by(Team.name).all()

    # M8: só consideramos que houve sorteio oficial se existir audit canônica.
    # DraftLotteryResult pode ter rows de execuções pré-M8 sem audit — nesse
    # caso a UI deve mostrar o toggle + botão de simulação/oficial.
    has_canonical_audit = LotteryAudit.query.filter_by(
        season=season + 1, is_canonical=True).first() is not None

    # Build lottery seed → team name map from standings (M15: deriva da config)
    lottery_seeds = {}  # seed i = (13-i)º colocado
    by_rank = {s.rank: s for s in standings}
    for seed_idx in DEFAULT_LOTTERY_WEIGHTS:
        s = by_rank.get(_seed_rank(seed_idx))
        if s:
            lottery_seeds[seed_idx] = s.team_name

    return render_template("offseason.html",
                           season=season,
                           steps=steps,
                           standings=standings,
                           lottery=lottery,
                           has_canonical_audit=has_canonical_audit,
                           teams=teams,
                           lottery_weights=DEFAULT_LOTTERY_WEIGHTS,
                           lottery_seeds=lottery_seeds)


@offseason_bp.route("/api/offseason/status")
@login_required
def offseason_status():
    return jsonify({
        "season": get_current_season(),
        "offseason_mode": is_offseason(),
        "steps": _get_step_statuses(),
    })


# ══════════════════════════════════════════════════════════════════════════════
# STEP 1 — Close Season (standings)
# ══════════════════════════════════════════════════════════════════════════════

@offseason_bp.route("/api/offseason/check_previous_league")
@login_required
def check_previous_league():
    """Check if Sleeper has a previous league matching current_season."""
    season = get_current_season()
    data = _sleeper_get(f"{SLEEPER_BASE}/league/{LEAGUE_ID}")
    if not data:
        return jsonify({"available": False, "reason": "Erro ao consultar Sleeper API"})

    prev_id = data.get("previous_league_id")
    if not prev_id:
        return jsonify({"available": False,
                        "reason": "O Sleeper ainda nao gerou a liga anterior. "
                                  "Preencha os standings manualmente."})

    prev_data = _sleeper_get(f"{SLEEPER_BASE}/league/{prev_id}")
    if not prev_data:
        return jsonify({"available": False, "reason": "Erro ao buscar liga anterior"})

    prev_season = prev_data.get("season")
    if str(prev_season) != str(season):
        return jsonify({"available": False,
                        "reason": f"Liga anterior e da temporada {prev_season}, "
                                  f"nao {season}. Preencha manualmente."})

    return jsonify({"available": True, "previous_league_id": prev_id, "season": prev_season})


@offseason_bp.route("/api/offseason/import_standings", methods=["POST"])
@admin_required
def import_standings():
    """Import standings from Sleeper previous league."""
    season = get_current_season()
    data = request.get_json() or {}
    prev_league_id = data.get("previous_league_id")

    if not prev_league_id:
        return jsonify({"error": "previous_league_id obrigatorio"}), 400

    # Fetch rosters (have W/L/points)
    rosters = _sleeper_get(f"{SLEEPER_BASE}/league/{prev_league_id}/rosters") or []
    users = _sleeper_get(f"{SLEEPER_BASE}/league/{prev_league_id}/users") or []

    if not rosters:
        return jsonify({"error": "Nao foi possivel buscar rosters"}), 500

    # Build owner_id → user info
    user_map = {}
    for u in users:
        uid = u.get("user_id", "")
        meta = u.get("metadata", {}) or {}
        team_name = meta.get("team_name", "") or u.get("display_name", "")
        if uid == MY_OWNER_ID:
            team_name = MY_TEAM_NAME
        user_map[uid] = team_name or u.get("display_name", "")

    # Fetch winners bracket to identify champion/runner-up
    bracket = _sleeper_get(f"{SLEEPER_BASE}/league/{prev_league_id}/winners_bracket") or []
    champion_rid, runner_up_rid = _find_champion_runner_up(bracket)

    # Build standings from rosters
    standings_data = []
    for r in rosters:
        rid = str(r.get("roster_id", ""))
        oid = str(r.get("owner_id", "") or "")
        settings = r.get("settings", {}) or {}
        team_name = user_map.get(oid, f"Team {rid}")

        # Match to local team
        local_team = Team.query.filter_by(sleeper_owner_id=oid).first()

        standings_data.append({
            "roster_id": rid,
            "team_name": local_team.name if local_team else team_name,
            "team_id": local_team.id if local_team else None,
            "wins": settings.get("wins", 0),
            "losses": settings.get("losses", 0),
            "points_for": settings.get("fpts", 0) + settings.get("fpts_decimal", 0) / 100,
            "is_champion": rid == champion_rid,
            "is_runner_up": rid == runner_up_rid,
        })

    # Sort by wins desc, then points desc
    standings_data.sort(key=lambda x: (-x["wins"], -x["points_for"]))

    # Clear previous standings for this season and save
    SeasonStandings.query.filter_by(season=season).delete()
    for i, s in enumerate(standings_data):
        entry = SeasonStandings(
            season=season,
            team_id=s["team_id"],
            team_name=s["team_name"],
            rank=i + 1,
            wins=s["wins"],
            losses=s["losses"],
            points_for=s["points_for"],
            is_champion=s["is_champion"],
            is_runner_up=s["is_runner_up"],
        )
        db.session.add(entry)

    set_config("season_closed", "true")
    db.session.commit()

    return jsonify({"success": True, "count": len(standings_data)})


@offseason_bp.route("/api/offseason/save_standings", methods=["POST"])
@admin_required
def save_standings():
    """Salvamento manual da classificação — DESATIVADO (M26, MAN-M26-F2A, 16/12/2026).

    O caminho antigo gravava só o nome enviado pelo cliente (sem vínculo com o time),
    aceitava o mesmo time em duas linhas e, em 16/12/2026, produziu em produção uma
    classificação de 2026 errada (desfeita pelo owner). Decisão do owner: bloquear até
    a intertemporada. O desbloqueio É a correção completa do M26 (dono visível, vínculo
    pelo id do time, recusa de time repetido ou faltando) junto com o caminho próprio do
    M22 — não há flag para religar. Recusa antes de qualquer leitura ou escrita.
    A importação pós-temporada (`import_standings`) não muda."""
    return jsonify({
        "error": ("O preenchimento manual da classificação está desativado. A classificação "
                  "de 2026 será gravada na intertemporada, por um caminho próprio que liga "
                  "cada linha ao time pelo dono. Nada foi gravado."),
        "blocked_by": "classificacao_manual_desativada",
    }), 409


# ══════════════════════════════════════════════════════════════════════════════
# STEP 2 — Draft Order + Lottery
# ══════════════════════════════════════════════════════════════════════════════

@offseason_bp.route("/api/offseason/run_lottery", methods=["POST"])
@admin_required
def run_lottery():
    """
    Run weighted lottery for picks 1..N and assign fixed picks N+1..12.
    M15: N = nº de seeds (default 6 — inclui o 7º colocado com 1 bolinha).
    Draft order rules (6 seeds) — M23, regra vigente (owner, 16/12/2026):
      Picks 1-6:   Lottery among 7th-12th place (worst teams)
      Picks 7-10:  os outros quatro times de playoff, pela temporada regular, do pior
                   para o melhor (campeão e vice fora)
      Pick 11:     Runner-up
      Pick 12:     Champion
    Recusa (409) enquanto campeão e vice não forem conhecidos: a ordem fixa seria
    provisória e ficaria gravada como oficial (`fixed_order_is_provisional`).
    """
    # M8: block duplicate official execution — force /replace with reason
    season = get_current_season()
    draft_season = season + 1
    existing = LotteryAudit.query.filter_by(season=draft_season, is_canonical=True).first()
    if existing:
        return jsonify({
            "error": "Lottery já foi executada oficialmente. Use /api/offseason/lottery/replace com justificativa se precisa re-executar."
        }), 409

    data = request.get_json() or {}
    weights = data.get("weights", DEFAULT_LOTTERY_WEIGHTS)

    standings = SeasonStandings.query.filter_by(season=season)\
        .order_by(SeasonStandings.rank).all()
    if len(standings) < 12:
        return jsonify({"error": f"Standings incompletos ({len(standings)} times)"}), 400
    if fixed_order_is_provisional(standings, weights):
        return jsonify({"error": "Campeão e vice ainda não estão definidos na classificação: "
                                 "a ordem das escolhas fixas é provisória e o sorteio "
                                 "oficial não pode ser gravado.",
                        "blocked_by": "ordem_fixa_provisoria"}), 409

    audit, all_results = _execute_lottery_and_persist(
        season=season,
        draft_season=draft_season,
        standings=standings,
        weights=weights,
        previous_audit_id=None,
        reason=None,
    )
    return jsonify({"success": True, "results": all_results, "audit": audit.to_dict()})


@offseason_bp.route("/api/offseason/lottery/simulate", methods=["POST"])
@login_required
def lottery_simulate():
    """
    M8: Simulação pura — roda o sorteio em memória com seed descartável, NÃO
    persiste nada. Zero impacto em LotteryAudit e DraftLotteryResult.
    Apenas retorna resultados para preview animado na UI.
    MAN-M8-02: aberto para owners (login_required) + bloqueado após oficial.
    """
    season = get_current_season()
    draft_season = season + 1

    # MAN-M8-02: bloqueio pós-oficial — espelha guarda do run_lottery
    existing = LotteryAudit.query.filter_by(
        season=draft_season, is_canonical=True).first()
    if existing:
        return jsonify({
            "error": f"Sorteio oficial da temporada {draft_season} já realizado. Simulação indisponível até a próxima temporada."
        }), 409

    data = request.get_json() or {}
    weights = data.get("weights", DEFAULT_LOTTERY_WEIGHTS)

    standings = SeasonStandings.query.filter_by(season=season)\
        .order_by(SeasonStandings.rank).all()
    if len(standings) < 12:
        return jsonify({"error": f"Standings incompletos ({len(standings)} times)"}), 400

    # M15: mesma fonte única do sorteio oficial
    pool = _build_lottery_pool(standings, weights)

    # Disposable seed — no persistence
    sim_seed = secrets.token_hex(16)
    lottery_draws = _draw_weighted_lottery(pool, sim_seed)
    lottery_results = [{**d, "source": "lottery"} for d in lottery_draws]

    fixed_results = _build_fixed_picks(standings, len(pool))

    return jsonify({
        "simulated": True,
        "results": lottery_results + fixed_results,
    })


@offseason_bp.route("/api/offseason/lottery/replace", methods=["POST"])
@admin_required
def lottery_replace():
    """
    M8: Re-executa lottery depois da canônica ter sido criada. Exige reason.
    Marca canônica anterior como superseded (is_canonical=False), grava nova row
    com previous_audit_id = id da anterior.
    """
    season = get_current_season()
    draft_season = season + 1
    data = request.get_json() or {}
    reason = (data.get("reason") or "").strip()
    if not reason:
        return jsonify({"error": "Campo 'reason' é obrigatório para re-execução"}), 400

    prev_audit = LotteryAudit.query.filter_by(season=draft_season, is_canonical=True).first()
    if not prev_audit:
        return jsonify({"error": "Nenhuma lottery canônica encontrada. Use /run_lottery primeiro."}), 404

    standings = SeasonStandings.query.filter_by(season=season)\
        .order_by(SeasonStandings.rank).all()
    if len(standings) < 12:
        return jsonify({"error": f"Standings incompletos ({len(standings)} times)"}), 400

    weights = data.get("weights", DEFAULT_LOTTERY_WEIGHTS)
    if fixed_order_is_provisional(standings, weights):
        return jsonify({"error": "Campeão e vice ainda não estão definidos na classificação: "
                                 "a ordem das escolhas fixas é provisória e o sorteio "
                                 "oficial não pode ser gravado.",
                        "blocked_by": "ordem_fixa_provisoria"}), 409

    # Demote previous
    prev_audit.is_canonical = False
    db.session.add(prev_audit)

    audit, all_results = _execute_lottery_and_persist(
        season=season,
        draft_season=draft_season,
        standings=standings,
        weights=weights,
        previous_audit_id=prev_audit.id,
        reason=reason,
    )
    return jsonify({
        "success": True,
        "results": all_results,
        "audit": audit.to_dict(),
        "superseded_audit_id": prev_audit.id,
    })


def _execute_lottery_and_persist(season, draft_season, standings, weights,
                                  previous_audit_id, reason):
    """
    M8/M15 shared body: draws picks 1..N via _draw_weighted_lottery, computes
    picks N+1..12 from standings (fonte única), replaces DraftLotteryResult,
    persists LotteryAudit. Returns (audit_row, all_results_list).
    """
    # M15: pool + fronteira derivam da fonte única (_build_lottery_pool /
    # _build_fixed_picks). Picks 1..N = lottery; picks N+1..12 = standings.
    lottery_pool = _build_lottery_pool(standings, weights)

    # Generate seed + draw via helper (contagem deriva de len(pool))
    random_seed = secrets.token_hex(16)
    lottery_draws = _draw_weighted_lottery(lottery_pool, random_seed)
    lottery_results = [{**d, "source": "lottery"} for d in lottery_draws]

    fixed_results = _build_fixed_picks(standings, len(lottery_pool))

    all_results = lottery_results + fixed_results

    # Save picks (replaces unlocked rows)
    DraftLotteryResult.query.filter_by(season=draft_season, locked=False).delete()
    for r in all_results:
        db.session.add(DraftLotteryResult(
            season=draft_season,
            pick_number=r["pick_number"],
            team_id=r["team_id"],
            team_name=r["team_name"],
            source=r["source"],
            locked=False,
        ))

    # M8: persist audit
    result_hash = _compute_result_hash(lottery_results)
    pool_json_str = _json.dumps(lottery_pool, ensure_ascii=False)
    # Convert weights keys to string for JSON stability
    weights_serializable = {str(k): v for k, v in weights.items()}
    weights_json_str = _json.dumps(weights_serializable, ensure_ascii=False)

    audit = LotteryAudit(
        season=draft_season,
        random_seed=random_seed,
        weights_json=weights_json_str,
        pool_json=pool_json_str,
        executed_by=current_user.id if current_user.is_authenticated else None,
        result_hash=result_hash,
        previous_audit_id=previous_audit_id,
        reason=reason,
        is_canonical=True,
    )
    db.session.add(audit)
    db.session.commit()

    return audit, all_results


@offseason_bp.route("/api/offseason/save_lottery", methods=["POST"])
@admin_required
def save_lottery():
    """Save manually edited lottery results (picks 1..N do lottery)."""
    season = get_current_season()
    draft_season = season + 1
    data = request.get_json() or {}
    picks = data.get("picks", [])

    # M15: edita só os picks do lottery (1..N), mantém os fixos N+1..12
    num_seeds = len(DEFAULT_LOTTERY_WEIGHTS)
    for p in picks:
        pick_num = p.get("pick_number")
        if not pick_num or pick_num > num_seeds:
            continue
        existing = DraftLotteryResult.query.filter_by(
            season=draft_season, pick_number=pick_num, locked=False).first()
        if existing:
            existing.team_name = p.get("team_name", existing.team_name)
            existing.team_id = p.get("team_id", existing.team_id)
            existing.source = "lottery"
        else:
            db.session.add(DraftLotteryResult(
                season=draft_season, pick_number=pick_num,
                team_name=p.get("team_name", ""),
                team_id=p.get("team_id"),
                source="lottery", locked=False,
            ))

    db.session.commit()
    return jsonify({"success": True})


@offseason_bp.route("/api/offseason/lock_lottery", methods=["POST"])
@admin_required
def lock_lottery():
    """Irreversibly lock lottery results."""
    season = get_current_season()
    draft_season = season + 1

    results = DraftLotteryResult.query.filter_by(season=draft_season).all()
    if len(results) < 12:
        return jsonify({"error": "Sorteio incompleto — faltam picks"}), 400

    for r in results:
        r.locked = True

    set_config("season_locked", "true")
    db.session.commit()

    return jsonify({"success": True, "locked": len(results)})


# ══════════════════════════════════════════════════════════════════════════════
# STEP 3 — ESPN Values (just a gate check)
# ══════════════════════════════════════════════════════════════════════════════

@offseason_bp.route("/api/offseason/confirm_espn", methods=["POST"])
@admin_required
def confirm_espn():
    """Mark ESPN values as updated."""
    set_config("espn_values_updated", "true")
    return jsonify({"success": True})


# ══════════════════════════════════════════════════════════════════════════════
# STEP 4 — Season Rollover
# ══════════════════════════════════════════════════════════════════════════════

def espn_gate_message(target_season, log):
    """OFF26-25 — núcleo PURO do gate da tabela definitiva (sem DB, sem rede).

    `log` = o import mais recente da season alvo (`models.latest_espn_import`) ou None;
    quem decide "qualifica ou não" é `models.espn_final_import` — aqui só se traduz a
    recusa em mensagem acionável. Devolve dict de erro (molde do `rollover_order_gate`
    do OFF26-23) ou None.

    A season alvo é DERIVADA (`current_season + 1`, a que o rollover vai valorizar e a
    mesma que o import ESPN usa por default) — ⛔ nunca literal."""
    if log is not None and log.status == "final":
        return None

    onde = ("Importação ESPN (/admin/espn_import) com o checkbox "
            "\"Importação final (valores definitivos)\" MARCADO")
    if log is None:
        falta = (f"não há NENHUM import ESPN registrado para a temporada "
                 f"{target_season}")
        motivo = "sem_import"
    else:
        # ⚠️ "UTC" explícito: esta string é composta no SERVIDOR, enquanto o preview
        # formata o mesmo carimbo no fuso do device (M18, `formatLocalDT`). Sem o rótulo,
        # as duas telas exibem DATAS DIFERENTES para o mesmo import perto da meia-noite —
        # observado no smoke (28/07 UTC × 27/07 21:30 local).
        quando = (log.imported_at.strftime("%d/%m/%Y %H:%M UTC")
                  if log.imported_at else "data desconhecida")
        falta = (f"o import mais recente da temporada {target_season} é "
                 f"PROVISÓRIO (de {quando})")
        motivo = "provisorio"

    return {
        "error": (
            f"Rollover bloqueado: {falta}. O rollover valoriza TODOS os contratos a "
            f"partir da tabela ESPN que estiver no banco e é irreversível (roda uma vez "
            f"só) — com a provisória (valores ≈1.0) a folha inteira sai errada e a "
            f"definitiva que chegar depois não corrige nada. Reimporte o PDF em "
            f"{onde}."
        ),
        "blocked_by": "espn_nao_definitiva",
        "espn_gate": motivo,
        "target_season": target_season,
        "import": log.to_dict() if log is not None else None,
    }


@offseason_bp.route("/api/offseason/rollover", methods=["POST"])
@admin_required
def do_rollover():
    """Execute season rollover (gated by steps 2+3 + tabela ESPN definitiva).

    MAN-OFF26-25 (14/08/2026): gate MECÂNICO — o passo 4 só destrava se o import mais
    recente da season alvo for `final` (`models.espn_final_import`). A flag manual
    `espn_values_updated` continua valendo como confirmação humana, mas deixou de ser
    suficiente sozinha: ela nunca soube QUAL tabela estava no banco. Recusa dura, sem
    `force` — não existe cenário legítimo de rodar sobre provisória (se a definitiva
    atrasa, a reação certa é adiar o dia), e o dano é irreversível.

    MAN-OFF26-10-AJUSTES (07/08/2026): gate NOVO — a urna do late drop ([[OFF26-10]])
    trava o rollover enquanto estiver viva e não revelada. Bilhetes e snapshot são
    escopados por `current_season`; virar a season no meio deixaria os bilhetes órfãos e a
    revelação sairia VAZIA, sem erro nenhum. Era instrução de runbook — virou código."""
    steps = _get_step_statuses()
    step4 = next(s for s in steps if s["num"] == 4)
    # OFF26-25: o once-only vem PRIMEIRO de propósito — rollover já executado tem que
    # recusar por "já executado", nunca pela condição nova (pós-rollover a season alvo
    # vira `current+1` = a seguinte, que naturalmente não tem tabela definitiva; sem esta
    # ordem a mensagem passaria a mentir sobre o motivo). Equivalente ao comportamento
    # antigo: `_get_step_statuses` já dá precedência a "done" sobre "locked".
    if step4["done"]:
        return jsonify({"error": "Rollover ja foi executado"}), 400

    season = get_current_season()
    gate_espn = espn_gate_message(season + 1, latest_espn_import(season + 1))
    if gate_espn:
        return jsonify(gate_espn), 409

    if step4["status"] == "locked":
        return jsonify({"error": "Rollover bloqueado — complete etapas anteriores"}), 400

    from routes.late_drop import urn_blocks_rollover
    motivo = urn_blocks_rollover(get_current_season())
    if motivo:
        return jsonify({"error": motivo, "blocked_by": "urna_late_drop"}), 409

    from salary_engine import apply_season_rollover
    season = get_current_season()
    next_season = season + 1

    players = Player.query.filter_by(is_dropped=False).all()
    applied = 0
    renewals = 0

    for p in players:
        new_sal, new_yr, rule = apply_season_rollover(p)
        p.salary = new_sal
        p.contract_year = new_yr
        if new_yr == 1:
            p.contract_start_season = next_season
            renewals += 1
        db.session.add(SalaryHistory(
            player_id=p.id, season=next_season, salary=new_sal,
            contract_year=new_yr, rule_applied=rule,
            espn_ref_value=p.espn_ref_value or 0.0,
        ))
        # OFF26-36: o rollover grava o EVENTO de timeline junto ao SalaryHistory
        # (lacuna 222/222 medida em 17/08/2026 — omissão de nascença). ref
        # 'rollover:<season>' = o formato que o rebuild F8 PRESERVA (deleta só
        # ref NULL); 'renewal' é o vocabulário do backfill legacy p/ pós-ano 4.
        db.session.add(PlayerHistory(
            player_id=p.id, season=next_season,
            team_name=p.fantasy_team or "",
            event_type="renewal" if new_yr == 1 else "rollover",
            salary=new_sal, contract_year=new_yr,
            notes=rule,
            sleeper_event_ref=f"rollover:{next_season}",
        ))
        applied += 1

    # Advance season
    set_config("current_season", str(next_season))
    set_config("offseason_mode", "true")
    set_config("rollover_done", "true")
    db.session.commit()

    return jsonify({
        "success": True,
        "applied": applied,
        "renewals": renewals,
        "new_season": next_season,
    })


# ══════════════════════════════════════════════════════════════════════════════
# STEP 5 — Rookie Draft Done
# ══════════════════════════════════════════════════════════════════════════════

@offseason_bp.route("/api/offseason/rookie_draft_done", methods=["POST"])
@admin_required
def toggle_rookie_draft():
    """OFF26-23 (poka-yoke nº 2): marcar o passo 5 dispara o clear do store — e o
    consumidor mais crítico do store é o PRÓPRIO import do draft (salário da classe
    via rookie_espn_adjusted). Clicar antes de importar zeraria a classe para $1.
    O gate recusa quando não há NENHUM registro de rookie_draft na season corrente;
    o cenário legítimo de pular o import (season sem draft, ambiente de teste) passa
    por confirmação explícita e informada: `force: true`. Nunca silêncio."""
    data = request.get_json() or {}
    undo = data.get("undo", False)
    val = "false" if undo else "true"

    if not undo:
        season = get_current_season()
        imported = AuctionLog.query.filter_by(entry_type="rookie_draft",
                                              season=season).count()
        if imported == 0 and not data.get("force"):
            return jsonify({
                "error": (f"Nenhum contrato de rookie draft registrado em {season} — "
                          f"marcar o passo 5 agora APAGARIA o store de valores ESPN "
                          f"que o próprio import do draft usa para calcular os "
                          f"salários (a classe inteira nasceria a $1). Importe o "
                          f"draft primeiro (OFF26-3). Se esta season realmente não "
                          f"tem rookie draft a importar, reenvie com force: true."),
                "order_gate": "import_pendente",
                "requires_force": True,
                "season": season,
            }), 409

    set_config("rookie_draft_done", val)
    # E2: limpeza do store transitório de valores ESPN de rookie ao concluir o draft
    # (o contrato vivo passa a ser a fonte). Reverter não repopula pelo toggle — mas
    # OFF26-23 deu rede ao clear: backup automático em dirname(DYNASTY_DB), e
    # restore_rookie_espn_backup(path) reidrata pela porta única.
    cleared, backup_path = 0, None
    if not undo:
        from models import clear_rookie_espn_store
        cleared, backup_path = clear_rookie_espn_store()
    db.session.commit()
    msg = "Rookie Draft revertido" if undo else "Rookie Draft marcado como concluido"
    return jsonify({"ok": True, "key": "rookie_draft_done", "value": val,
                    "message": msg, "rookie_store_cleared": cleared,
                    "rookie_store_backup": backup_path})


# ══════════════════════════════════════════════════════════════════════════════
# STEP 7 — FA Auction Done
# ══════════════════════════════════════════════════════════════════════════════

@offseason_bp.route("/api/offseason/auction_done", methods=["POST"])
@admin_required
def toggle_auction():
    data = request.get_json() or {}
    undo = data.get("undo", False)
    val = "false" if undo else "true"
    set_config("auction_done", val)
    msg = "FA Auction revertido" if undo else "FA Auction marcado como concluido"
    return jsonify({"ok": True, "key": "auction_done", "value": val, "message": msg})


# ══════════════════════════════════════════════════════════════════════════════
# Season Flags API
# ══════════════════════════════════════════════════════════════════════════════

SEASON_FLAG_KEYS = [
    "offseason_mode", "current_season", "rollover_done",
    "rookie_draft_done", "auction_done", "playoffs_started",
    "season_closed", "season_locked", "espn_values_updated",
]


@offseason_bp.route("/api/offseason/season_flags")
@login_required
def season_flags():
    return jsonify({k: get_config(k, "false") for k in SEASON_FLAG_KEYS})


# ══════════════════════════════════════════════════════════════════════════════
# Helpers
# ══════════════════════════════════════════════════════════════════════════════

def _sleeper_get(url, timeout=15):
    try:
        r = req.get(url, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except Exception:
        return None


def _find_champion_runner_up(bracket):
    """Parse Sleeper winners_bracket to find champion and runner-up roster IDs."""
    if not bracket:
        return None, None

    # The championship match has p=1 (determines 1st place)
    # Fallback: highest round, lowest matchup number
    final = None
    for match in bracket:
        if match.get("p") == 1:
            final = match
            break

    if not final:
        max_round = max((m.get("r", 0) for m in bracket), default=0)
        candidates = [m for m in bracket if m.get("r") == max_round]
        if candidates:
            final = min(candidates, key=lambda m: m.get("m", 999))

    if not final:
        return None, None

    winner = str(final.get("w", ""))
    loser = str(final.get("l", ""))
    return winner, loser

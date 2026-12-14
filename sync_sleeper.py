"""
sync_sleeper.py — Sleeper API sync for Dynasty SB.

Sleeper is the SOURCE OF TRUTH for who is on each team.
Local DB is the SOURCE OF TRUTH for salaries and contracts.

Flow:
  1. Fetch Sleeper player DB (cached weekly, ~5MB)
  2. Fetch league users → team display names
  3. Fetch rosters → authoritative player→team mapping
  4. Create/update teams from Sleeper roster data
  5. For each player on a Sleeper roster:
     - Match to existing DB player by sleeper_player_id or normalized name
     - Assign to correct team (Sleeper is authoritative)
     - Update name/position/nfl_team from Sleeper
     - NEVER overwrite salary/contract/acquisition_type
  6. Players on a team but NOT in that team's Sleeper roster → is_dropped=True
  7. Sync traded draft picks
"""

import json
import os
import re
import requests
from datetime import datetime
from models import (db, Team, Player, Pick, SyncLog,
                    LEAGUE_ID, MY_TEAM_NAME, MY_OWNER_ID, CURRENT_SEASON,
                    get_current_season)

BASE_URL = "https://api.sleeper.app/v1"
PLAYER_CACHE_TTL_HOURS = 168  # 1 week


def _player_cache_path() -> str:
    """F13 — caminho ÚNICO do cache do pool, em FS GRAVÁVEL: diretório do dynasty.db
    (volume persistente /data no Render), nunca a raiz do app (read-only em produção).
    Mesmo padrão do estado de review do import ESPN (E1, `_espn_review_path`). Derivado
    de `DYNASTY_DB`; fallback = BASE_DIR/dynasty.db (dev local → raiz do app, gravável)."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.environ.get("DYNASTY_DB", os.path.join(base_dir, "dynasty.db"))
    return os.path.join(os.path.dirname(os.path.abspath(db_path)),
                        ".sleeper_players_cache.json")


def _get(url: str, timeout: int = 15) -> dict | list | None:
    try:
        r = requests.get(url, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        print(f"[sync] HTTP error {url}: {e}")
        return None


def _cache_envelope_age_hours(env: dict) -> float:
    """F13 — idade do cache pelo carimbo `fetched_at` DENTRO do arquivo (não pelo mtime
    do FS — imune ao mtime renovado por deploy). Carimbo ausente/ilegível → inf (vencido).
    Mesmo critério do `dynasty_values._cache_age_hours`."""
    ts = env.get("fetched_at")
    if not ts:
        return float("inf")
    try:
        dt = datetime.fromisoformat(ts)
    except Exception:
        return float("inf")
    return (datetime.utcnow() - dt).total_seconds() / 3600


def _load_players_db() -> dict:
    """Load Sleeper's player DB. F13: cache no volume persistente (`_player_cache_path`),
    validade pelo carimbo `fetched_at` no próprio arquivo (não mtime). Arquivo ausente,
    ilegível, no formato ANTIGO (dict cru de players, sem envelope), sem carimbo ou
    vencido (≥TTL) → re-baixa. Retorna sempre o dict cru {sid: {...}} (formato consumido
    pelos leitores — envelope só na camada de disco)."""
    path = _player_cache_path()
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                raw = json.load(f)
        except Exception:
            raw = None
        # Formato novo = envelope {fetched_at, players}. Formato antigo (dict cru de
        # players) não tem 'fetched_at' → tratado como vencido, dispara refresh.
        if (isinstance(raw, dict) and "fetched_at" in raw and "players" in raw
                and _cache_envelope_age_hours(raw) < PLAYER_CACHE_TTL_HOURS
                and isinstance(raw.get("players"), dict)):
            return raw["players"]

    print("[sync] Downloading Sleeper player DB (~15MB)...")
    data = _get(f"{BASE_URL}/players/nfl")
    if data:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"fetched_at": datetime.utcnow().isoformat(),
                           "players": data}, f)
        except Exception:
            pass
        return data
    return {}


# ── Name normalization for matching ──────────────────────────────────────────

def _norm_name(name: str) -> str:
    """Normalize a player name for fuzzy matching."""
    n = name.lower().strip()
    n = re.sub(r"[''`]", "'", n)        # normalize apostrophes
    n = re.sub(r"[.\-]", "", n)          # remove dots and hyphens
    n = re.sub(r"\s+(jr|sr|ii|iii|iv|v)$", "", n)  # remove suffixes
    n = re.sub(r"\s+", " ", n)           # collapse whitespace
    return n.strip()


# ── Main sync ────────────────────────────────────────────────────────────────

def sync_freeze_reason() -> str | None:
    """OPS2 — freeze administrativo do sync (18/08/2026): durante operação MANUAL no
    Sleeper (ex.: draft replay do OFF26-30), os rosters ficam em estado transitório e
    um sync fotografaria os 36 como dropados — sujeira em folha/keeper sheet na semana
    de cortes. Lição OFF26-23: o sistema RECUSA, não depende de disciplina dos 3 admins.
    ⛔ GUARDA ÚNICA: as duas entradas de motor (`run_sync` e `_sync_trades`) a consultam;
    nenhuma porta de rota replica a checagem. Liga/desliga: POST /api/admin/sync_freeze."""
    from models import get_config
    if get_config("sync_frozen", "false") == "true":
        return ("Sync congelado pelo admin — operação manual no Sleeper em curso. "
                "Destrave no painel /admin (card Sleeper Sync) quando ela terminar.")
    return None


def run_sync() -> dict:
    """
    Full Sleeper sync. Returns a summary dict.
    """
    # OPS2: recusa ANTES de qualquer I/O — nada é lido, nada é escrito, nenhum SyncLog.
    frozen = sync_freeze_reason()
    if frozen:
        return {"frozen": True, "error": frozen, "teams_updated": 0,
                "players_updated": 0, "players_added": 0, "picks_updated": 0,
                "new_unknown": [], "errors": [frozen]}

    summary = {
        "players_updated": 0,
        "players_added": 0,
        "teams_updated": 0,
        "picks_updated": 0,
        "new_unknown": [],
        "errors": [],
        "timestamp": datetime.utcnow().isoformat(),
    }

    # 1. Load player DB
    players_db = _load_players_db()

    # 2. Fetch league data
    league_data = _get(f"{BASE_URL}/league/{LEAGUE_ID}")
    if not league_data:
        summary["errors"].append("Could not fetch league info")
        _log_sync(summary, had_errors=True)
        return summary

    # 3. Fetch users (team names)
    users_data = _get(f"{BASE_URL}/league/{LEAGUE_ID}/users") or []
    user_map = {}  # owner_id → {display_name, team_name}
    for u in users_data:
        uid = u.get("user_id", "")
        meta = u.get("metadata", {}) or {}
        team_name = meta.get("team_name", "") or u.get("display_name", "")
        if uid == MY_OWNER_ID:
            team_name = MY_TEAM_NAME
        user_map[uid] = {
            "display_name": u.get("display_name", ""),
            "team_name": team_name or u.get("display_name", ""),
            "avatar": u.get("avatar", "") or "",
        }

    # 4. Fetch rosters
    rosters = _get(f"{BASE_URL}/league/{LEAGUE_ID}/rosters") or []
    if not rosters:
        summary["errors"].append("Could not fetch rosters")
        _log_sync(summary, had_errors=True)
        return summary

    # 5. Sync teams — create/update from Sleeper data
    teams_by_roster: dict[str, Team] = {
        t.sleeper_roster_id: t
        for t in Team.query.filter(Team.sleeper_roster_id.isnot(None)).all()
    }

    for roster in rosters:
        rid = str(roster.get("roster_id", ""))
        oid = str(roster.get("owner_id", "") or "")
        user_info = user_map.get(oid, {})
        team_name = user_info.get("team_name", "") or f"Team {rid}"
        if oid == MY_OWNER_ID:
            team_name = MY_TEAM_NAME

        owner_display = user_info.get("display_name", "")
        owner_avatar = user_info.get("avatar", "")

        team = teams_by_roster.get(rid)
        if team:
            if team.name != team_name and oid != MY_OWNER_ID:
                old_name = team.name
                team.name = team_name
                team.display_name = team_name
                # Cascade: update fantasy_team on all players of this team
                Player.query.filter_by(team_id=team.id).update(
                    {"fantasy_team": team_name}, synchronize_session="fetch")
                summary.setdefault("names_changed", []).append(
                    f"{old_name} -> {team_name}")
            team.sleeper_owner_id = oid
            team.owner_name = owner_display
            if owner_avatar:
                team.owner_avatar = owner_avatar
            team.is_my_team = (oid == MY_OWNER_ID)
        else:
            team = Team(
                name=team_name,
                display_name=team_name,
                sleeper_roster_id=rid,
                sleeper_owner_id=oid,
                owner_name=owner_display,
                owner_avatar=owner_avatar or None,
                is_my_team=(oid == MY_OWNER_ID),
            )
            db.session.add(team)
            db.session.flush()
            teams_by_roster[rid] = team

        summary["teams_updated"] += 1

    db.session.flush()

    # 6. Build player indexes for matching
    # Index by sleeper_player_id (for previously synced players)
    players_by_sid: dict[str, Player] = {}
    # Index by normalized name (for CSV-imported players without sleeper_player_id)
    players_by_norm_name: dict[str, Player] = {}

    for p in Player.query.all():
        if p.sleeper_player_id:
            players_by_sid[p.sleeper_player_id] = p
        else:
            nn = _norm_name(p.name)
            # If multiple players share same normalized name, keep first (avoid overwrite)
            if nn not in players_by_norm_name:
                players_by_norm_name[nn] = p

    # Track which sleeper IDs belong to each team (for drop logic)
    team_assigned_sids: dict[int, set] = {}

    # OFF26-42: transições dropado→rosterado observadas NESTE sync (a régua de contrato
    # decide vivo × morto no passo 8b — ⛔ nenhuma decisão aqui, só a captura).
    readd_candidates: list = []
    # OFF26-42 (18/11/2026): TODO jogador hoje em roster é candidato — o 8b decide pelas
    # transações da varredura, não pela transição observada (fecha os modos A e B).
    rostered_now: list = []

    # OFF26-24-F1 (raiz do carimbo 2025): stub novo carimbava contract_start_season com a
    # CONSTANTE de módulo (fixa em 2025), que o rollover nunca avança — todo entrante
    # pós-rollover nascia na season errada. A fonte canônica é o AppConfig, lida UMA vez
    # por sync; a constante segue existindo só como fallback de última instância dentro
    # de get_current_season() (o que o comentário dela sempre prescreveu).
    stub_season = get_current_season()

    # 7. Sync players per roster
    for roster in rosters:
        rid = str(roster.get("roster_id", ""))
        team = teams_by_roster.get(rid)
        if not team:
            continue

        player_ids = roster.get("players") or []
        ir_ids = set(str(x) for x in (roster.get("reserve") or []))

        if team.id not in team_assigned_sids:
            team_assigned_sids[team.id] = set()

        for sp_id in player_ids:
            sp_id_str = str(sp_id)
            sp_info = players_db.get(sp_id_str, {})
            full_name = (
                sp_info.get("full_name")
                or f"{sp_info.get('first_name', '')} {sp_info.get('last_name', '')}".strip()
                or str(sp_id)
            )
            position = sp_info.get("position", "")
            nfl_team = sp_info.get("team", "")

            # --- Find existing player ---
            p = players_by_sid.get(sp_id_str)

            if not p:
                # Try matching by normalized name (CSV imports)
                nn = _norm_name(full_name)
                p = players_by_norm_name.pop(nn, None)

                # NOTE: Last-name fallback was REMOVED here.
                # It caused the "3 Browns" bug where Marquise Brown,
                # A.J. Brown, and Amon-Ra St. Brown had their salaries
                # swapped because all matched on surname "Brown" + WR.
                # Now unmatched players are logged and added as new.

                if p:
                    # Link this CSV player to Sleeper ID
                    p.sleeper_player_id = sp_id_str
                    players_by_sid[sp_id_str] = p

            if p:
                # Update mutable fields (NEVER salary/contract/acquisition_type)
                if full_name and p.name != full_name:
                    p.name = full_name
                if position and p.position != position:
                    p.position = position
                if nfl_team and p.nfl_team != nfl_team:
                    p.nfl_team = nfl_team

                # Assign to correct team
                if p.team_id != team.id:
                    p.team_id = team.id
                    p.fantasy_team = team.name
                    p.is_my_team = team.is_my_team
                    summary["players_updated"] += 1

                p.is_on_ir = sp_id_str in ir_ids
                # OFF26-42: a transição dropado→rosterado deixou de ser invisível — o
                # estado anterior é capturado ANTES do reset e a régua vivo × morto
                # roda no passo 8b (decisão em contract_regua.decide_readd, nunca aqui).
                if p.is_dropped:
                    readd_candidates.append((p, team))
                p.is_dropped = False  # back on a roster = not dropped

            else:
                # New player not in local DB — create with defaults
                p = Player(
                    sleeper_player_id=sp_id_str,
                    name=full_name,
                    position=position,
                    nfl_team=nfl_team,
                    team_id=team.id,
                    fantasy_team=team.name,
                    salary=1.0,
                    contract_year=1,
                    contract_start_season=stub_season,
                    acquisition_type="unknown",
                    espn_ref_value=0.0,
                    is_on_ir=(sp_id_str in ir_ids),
                    is_my_team=team.is_my_team,
                    needs_review=True,
                )
                db.session.add(p)
                db.session.flush()
                players_by_sid[sp_id_str] = p
                summary["players_added"] += 1
                summary["new_unknown"].append({"name": full_name, "team": team.name})

            team_assigned_sids[team.id].add(sp_id_str)
            rostered_now.append((p, team))

    # 8. Drop logic: players assigned to a team but NOT in that team's Sleeper roster
    newly_dropped: list = []
    for team_id, assigned_sids in team_assigned_sids.items():
        team_players = Player.query.filter_by(team_id=team_id, is_dropped=False).all()
        for p in team_players:
            if not p.sleeper_player_id or p.sleeper_player_id not in assigned_sids:
                p.is_dropped = True
                newly_dropped.append(p)

    # 8b. OFF26-42 + OFF26-36: régua de contrato no re-add + eventos de timeline de
    # drop (fato = data da transação na API; fase = data × kickoff do state/nfl).
    # Falha na varredura (decisão 7) → NENHUMA mudança de contrato, só reporte; o
    # espelhamento de roster acima (autoridade do Sleeper) não é afetado.
    # OFF26-42 (18/11/2026): roda em TODO sync — a decisão vem das transações, e um add
    # não visto (modo A) ou um 8b pulado (modo B) é alcançado no sync seguinte.
    # ⛔ LIBERAÇÃO CONTROLADA: os rosterados só entram como candidatos com a env
    # REGUA_POR_TRANSACAO=1 (o push já é deploy; o 1º sync real não pode acontecer antes do
    # ensaio aprovado). Sem a chave, o 8b decide só os re-adds OBSERVADOS (como até 18/11).
    summary["contract_regua"] = _process_contract_regua(
        readd_candidates, newly_dropped, league_data,
        rostered=rostered_now if regua_por_transacao() else None)

    # 9. Fetch traded picks and derive active seasons
    traded_picks = _get(f"{BASE_URL}/league/{LEAGUE_ID}/traded_picks") or []
    traded_seasons = set(str(tp.get("season", "")) for tp in traded_picks)

    # 10. Ensure default picks exist (only for future seasons)
    _ensure_default_picks(list(teams_by_roster.values()), traded_seasons)

    # 11. Sync traded picks (overrides default ownership)
    # S2-F2: desconta a permutação administrativa do board (no-op quando desarmado).
    from board_mirror import load_board_discount
    discount = load_board_discount(list(teams_by_roster.values()))
    summary["picks_updated"] = _sync_traded_picks(traded_picks, teams_by_roster, discount)
    if discount.active:
        summary["board_discount"] = {
            "draft_season": discount.draft_season,
            "picks_rekeyed": discount.applied,
        }
    elif discount.reason:
        summary["board_discount_off"] = discount.reason

    # 11b. S3: renomes de time refletem nos rótulos das picks (display derivado).
    renamed = _refresh_pick_team_names(list(teams_by_roster.values()))
    if renamed:
        summary["pick_names_refreshed"] = renamed

    db.session.commit()

    # 12. Sync trades (S1) — completed trades from the current league
    try:
        trades_result = _sync_trades(LEAGUE_ID, discount=discount)
        summary["trades_imported"] = trades_result["imported"]
        summary["trades_skipped"] = trades_result["skipped"]
        if trades_result.get("warnings"):
            summary["trade_warnings"] = trades_result["warnings"]
        # M1: propagate soft-cap alerts for teams affected by trade movement
        if trades_result.get("cap_alerts"):
            summary["cap_alerts"] = trades_result["cap_alerts"]
    except Exception as e:
        summary["errors"].append(f"trade sync: {e}")
        summary["trades_imported"] = 0
        summary["trades_skipped"] = 0

    _log_sync(summary, had_errors=bool(summary["errors"]))
    _production_step(league_data, players_db)
    return summary


def _production_step(league_data: dict, players_db: dict) -> None:
    """C3 fatia 1 (MAN-C3-F2A, D3): coleta da produção semanal ao FIM do sync, depois do
    commit e do SyncLog. Ligada só por `COLETA_PRODUCAO=1` (env; ⛔ não fica no
    AppConfig, que é replicado ao Optimizer). Transação e tratamento de erro próprios;
    o resultado NÃO entra no retorno do sync nem no SyncLog (fica no log de coleta).
    O freeze do OPS2 a cobre: `run_sync` sai antes de chegar aqui."""
    if os.environ.get("COLETA_PRODUCAO") != "1":
        return
    try:
        from production_collect import collect
        collect(league=league_data, pool=players_db, origin="sync")
    except Exception as e:   # collect já não levanta; cinto de segurança
        db.session.rollback()
        print(f"[sync] coleta de produção falhou: {e}")
    # C3 fatia 2 (MAN-C3-F2B, D4): estimador ao fim da coleta, mesma variável, transação e
    # tratamento de erro próprios. Insumos iguais → nada gravado. Falha aqui não afeta a
    # coleta (já gravada) nem o retorno do sync.
    try:
        from cap_estimate import run_estimate
        run_estimate(pool=players_db)
    except Exception as e:
        db.session.rollback()
        print(f"[sync] estimador de cap hit falhou: {e}")


PICK_ROUNDS = [1, 2, 3]
MAX_FUTURE_YEARS = 3  # create picks up to 3 years ahead


def _ensure_default_picks(teams: list, traded_seasons: set):
    """
    Create default picks for seasons that Sleeper still tracks.
    Uses traded_seasons from the API as the source of truth for which seasons
    are active. Falls back to current_year .. current_year+MAX_FUTURE_YEARS.
    Also removes picks for past seasons no longer in Sleeper.
    """
    current_year = datetime.now().year

    if traded_seasons:
        active_seasons = sorted(int(s) for s in traded_seasons if s.isdigit())
    else:
        active_seasons = list(range(current_year, current_year + MAX_FUTURE_YEARS + 1))

    # Remove picks for past seasons (drafts already completed)
    past_deleted = Pick.query.filter(Pick.season < current_year).delete()
    if past_deleted:
        print(f"[sync] Removed {past_deleted} picks from past seasons")

    # Create missing picks for active seasons
    # S3: a identidade da pick é (season, round, original_team_id) — NUNCA o nome.
    # `Team.name` é mutável (o próprio sync o reescreve quando o owner renomeia no
    # Sleeper, ver :181-189) e não cascateia para `Pick`. Casar por nome fazia o
    # rename não encontrar a linha existente e cair no ramo de criação abaixo,
    # gerando 9 picks duplicadas por time renomeado (3 seasons × 3 rounds).
    existing = set()
    for p in Pick.query.all():
        existing.add((p.season, p.round, p.original_team_id))

    added = 0
    for season in active_seasons:
        for rnd in PICK_ROUNDS:
            for team in teams:
                key = (season, rnd, team.id)
                if key not in existing:
                    pick = Pick(
                        season=season,
                        round=rnd,
                        original_team_id=team.id,
                        current_team_id=team.id,
                        original_team_name=team.name,
                        current_team_name=team.name,
                        traded_away=False,
                    )
                    db.session.add(pick)
                    added += 1
    if added:
        db.session.flush()
        print(f"[sync] Created {added} default picks for seasons {active_seasons}")


def _resolve_traded_pick_identity(tp: dict, teams_by_roster: dict, discount=None):
    """
    S3 — porta única de tradução "entrada de /traded_picks → identidade da pick".

    Retorna (season, round, orig_team, cur_team) com **objetos Team**, nunca nomes.
    O payload do Sleeper nesta fronteira só traz `roster_id`/`owner_id`; o nome é
    introduzido pelo próprio Manager, e por isso nunca deve virar chave.

    ── COSTURA S3 × S2-F2 (ambos ligados) ───────────────────────────────────────
    O S3 responde "COMO se acha a Pick" (por id estável). O **S2-F2** responde
    "QUAL pick é essa": durante a janela em que o board do Sleeper está espelhado
    para o rookie draft, o time original é re-chaveado de `x` para `L(S⁻¹(x))`
    (desconto da permutação administrativa — ver `board_mirror.py`), operando em
    Team/id, jamais em string de nome. Fora da janela `discount.apply` é a
    identidade e esta função se comporta exatamente como antes do S2-F2.
    """
    season = tp.get("season")
    round_num = tp.get("round")
    orig_team = teams_by_roster.get(str(tp.get("roster_id", "") or ""))  # dono original
    cur_team = teams_by_roster.get(str(tp.get("owner_id", "") or ""))    # dono atual
    if discount is not None:
        orig_team = discount.apply(season, round_num, orig_team)
    return season, round_num, orig_team, cur_team


def _sync_traded_picks(traded_picks: list, teams_by_roster: dict, discount=None) -> int:
    updated = 0
    for tp in traded_picks:
        season, round_num, orig_team, cur_team = _resolve_traded_pick_identity(
            tp, teams_by_roster, discount)

        if not orig_team or not cur_team or not season or not round_num:
            continue

        # S3: casa por id estável, alinhado ao precedente de `_sync_trades` (:670).
        pick = Pick.query.filter_by(
            season=season,
            round=round_num,
            original_team_id=orig_team.id,
        ).first()

        if pick:
            pick.current_team_id = cur_team.id
            pick.current_team_name = cur_team.name
            pick.traded_away = (cur_team.id != pick.original_team_id)
        else:
            pick = Pick(
                season=season,
                round=round_num,
                original_team_id=orig_team.id,
                current_team_id=cur_team.id,
                original_team_name=orig_team.name,
                current_team_name=cur_team.name,
                traded_away=(cur_team.id != orig_team.id),
            )
            db.session.add(pick)
        updated += 1

    return updated


def _refresh_pick_team_names(teams: list) -> int:
    """
    S3 — `Pick.original_team_name` / `current_team_name` são **display derivado**
    do time vivo, não chave. Reescreve os dois a partir de `Team.name` a cada sync,
    no mesmo espírito do cascade já existente para `Player.fantasy_team` (:186-187).

    Idempotente: sem rename, nenhuma linha muda (retorna 0).
    """
    by_id = {t.id: t.name for t in teams}
    fixed = 0
    for p in Pick.query.all():
        orig_name = by_id.get(p.original_team_id)
        cur_name = by_id.get(p.current_team_id)
        if orig_name and p.original_team_name != orig_name:
            p.original_team_name = orig_name
            fixed += 1
        if cur_name and p.current_team_name != cur_name:
            p.current_team_name = cur_name
            fixed += 1
    return fixed


def _log_sync(summary: dict, had_errors: bool = False):
    new_names = ", ".join(p["name"] for p in summary.get("new_unknown", [])[:5])
    more = len(summary.get("new_unknown", [])) - 5
    extra = f" (+{more} mais)" if more > 0 else ""
    desc_parts = [
        f"{summary['players_updated']} jogadores atualizados",
        f"{summary['players_added']} novos",
        f"{summary['teams_updated']} times",
        f"{summary['picks_updated']} picks",
    ]
    if "trades_imported" in summary:
        desc_parts.append(f"{summary['trades_imported']} trades novas, {summary['trades_skipped']} já sincronizadas")
    if summary.get("trade_warnings"):
        desc_parts.append(f"⚠️ {len(summary['trade_warnings'])} warning(s) em trades")
    # OFF26-42 (18/11/2026), complemento: o resultado do passo 8b fica no log do sync —
    # inclusive quando a etapa é PULADA (antes só ia na resposta HTTP e se perdia).
    reg = summary.get("contract_regua")
    if reg is not None:
        if reg.get("skipped"):
            desc_parts.append(f"Regua PULADA: {reg['skipped']} (nenhum contrato mudou; "
                              f"o sync seguinte decide)")
        else:
            desc_parts.append(
                f"Regua: {len(reg.get('contratos_novos') or [])} contrato(s) novo(s), "
                f"{len(reg.get('mantidos') or [])} mantido(s), "
                f"{len(reg.get('pendencias') or [])} pendencia(s), "
                f"{reg.get('drop_events', 0)} drop(s), "
                f"{len(reg.get('bloqueados') or [])} bloqueado(s)")
    if new_names:
        desc_parts.append(f"Needs review: {new_names}{extra}")
    if summary.get("errors"):
        desc_parts.append(f"Erros: {'; '.join(summary['errors'][:3])}")

    log = SyncLog(
        players_updated=summary["players_updated"],
        players_added=summary["players_added"],
        teams_updated=summary["teams_updated"],
        picks_updated=summary["picks_updated"],
        summary=". ".join(desc_parts),
        had_errors=had_errors,
    )
    db.session.add(log)
    db.session.commit()


# ── S1: Sleeper Trade Sync ───────────────────────────────────────────────────

def _build_team_map_for_league(league_id: str) -> dict:
    """
    Build roster_id (str) → Team mapping for a given league (current or previous).
    Owners (sleeper_owner_id) are constant across seasons, so we join via owner_id.
    """
    rosters = _get(f"{BASE_URL}/league/{league_id}/rosters") or []
    teams_by_owner = {
        t.sleeper_owner_id: t
        for t in Team.query.filter(Team.sleeper_owner_id.isnot(None)).all()
    }
    team_by_roster = {}
    for r in rosters:
        rid = str(r.get("roster_id", ""))
        oid = str(r.get("owner_id", "") or "")
        team = teams_by_owner.get(oid)
        if team:
            team_by_roster[rid] = team
    return team_by_roster


def _compute_cap_alerts(affected_team_ids: set) -> list[dict]:
    """M1 — soft-cap alerts for teams affected by a trade leg.

    Computes Team.total_salary() post-movement (within current session, sees
    pending writes via autoflush). Reports any team strictly above SALARY_CAP.

    Soft-cap semantics: hard enforcement only at FA auction entry. M1 alerts,
    never blocks. Caller wraps in try/except so a failure here logs but does
    not abort the sync (Sleeper is source of truth for asset movement).

    Returns list of {"team": str, "salary_total": float, "over_by": float}.
    """
    from salary_engine import SALARY_CAP
    alerts = []
    for tid in affected_team_ids:
        team = db.session.get(Team, tid)
        if not team:
            continue
        active = team.total_salary()
        if active > SALARY_CAP:
            alerts.append({
                "team": team.name,
                "salary_total": round(active, 2),
                "over_by": round(active - SALARY_CAP, 2),
            })
    return alerts


def _sync_trades(league_id: str, league_season: int | None = None, discount=None) -> dict:
    """
    Sync completed trades from a Sleeper league. Idempotent via sleeper_transaction_id.
    2-way trades: normal Trade row.
    N-way trades (N>2): placeholder Trade row with team_b="N-way: <others>", description
    prefixed "[N-WAY]". Players/picks still move correctly via adds/drops/draft_picks.
    Returns {"imported": N, "skipped": M, "warnings": [str, ...], "cap_alerts": [dict, ...]}.

    MAN-S1-FIX (cross-season guard): se a liga sendo processada pertence a uma season
    anterior à `current_season` global (caso típico: backfill de previous_league_id ou
    F8a iterando pela chain), Trade row + PlayerHistory event continuam sendo criados
    (preserva histórico canônico), mas Player.team_id/fantasy_team NÃO são mutados
    (evita sobrescrever estado pós-trades da current league). PlayerHistory.season é
    sempre a season da liga sendo processada, não `get_current_season()`.

    `league_season` pode ser passada pelo caller para evitar I/O redundante; se None,
    é derivada uma única vez via /league/{league_id}.

    M1 — cap_alerts populated post-movement, pre-commit, in try/except (failure
    logs to warnings, sync continues — soft cap, alert never blocks).
    """
    # OPS2: a 2ª entrada de motor — o backfill de trades (/api/admin/sync_trades/backfill)
    # chama esta função DIRETO, sem passar pelo run_sync; a guarda é o mesmo helper.
    frozen = sync_freeze_reason()
    if frozen:
        return {"frozen": True, "error": frozen, "imported": 0, "skipped": 0,
                "warnings": [frozen], "cap_alerts": []}

    from models import Trade, PlayerHistory, get_current_season

    result = {"imported": 0, "skipped": 0, "warnings": [], "cap_alerts": []}
    affected_team_ids: set = set()
    team_by_roster = _build_team_map_for_league(league_id)
    if not team_by_roster:
        result["warnings"].append(f"Nenhum roster mapeado para liga {league_id}")
        return result

    if league_season is None:
        league_data = _get(f"{BASE_URL}/league/{league_id}") or {}
        try:
            league_season = int(league_data.get("season")) if league_data.get("season") else None
        except (ValueError, TypeError):
            league_season = None
        if league_season is None:
            result["warnings"].append(
                f"Liga {league_id}: season indisponível — guard cross-season pulado, "
                f"comportamento legado (movimentação aplicada)"
            )

    current_season = get_current_season()
    is_previous_season = (
        league_season is not None and league_season < current_season
    )

    players_by_sid = {
        p.sleeper_player_id: p
        for p in Player.query.filter(Player.sleeper_player_id.isnot(None)).all()
    }

    for leg in range(1, 19):
        txs = _get(f"{BASE_URL}/league/{league_id}/transactions/{leg}") or []
        for tx in txs:
            if tx.get("type") != "trade" or tx.get("status") != "complete":
                continue
            tx_id = tx.get("transaction_id")
            if not tx_id:
                result["warnings"].append(f"Trade sem transaction_id (leg {leg})")
                continue

            # Idempotency
            if Trade.query.filter_by(sleeper_transaction_id=tx_id).first():
                result["skipped"] += 1
                continue

            roster_ids = tx.get("roster_ids") or []
            if len(roster_ids) < 2 or not all(team_by_roster.get(str(rid)) for rid in roster_ids):
                missing = [str(rid) for rid in roster_ids if not team_by_roster.get(str(rid))]
                result["warnings"].append(f"tx={tx_id}: roster_ids não mapeados: {missing}")
                continue

            is_n_way = len(roster_ids) > 2
            adds = tx.get("adds") or {}
            drops = tx.get("drops") or {}
            flow_info = []

            # Move players via adds/drops
            for pid_str, dst_rid in adds.items():
                src_rid = drops.get(pid_str)
                player = players_by_sid.get(str(pid_str))
                dst_team = team_by_roster.get(str(dst_rid))
                src_team = team_by_roster.get(str(src_rid)) if src_rid is not None else None
                if not dst_team:
                    continue
                if not player:
                    result["warnings"].append(
                        f"tx={tx_id}: player sleeper_id={pid_str} não existe no DB (dropado?)"
                    )
                    continue

                # MAN-S1-FIX: só muta asset live se a trade pertence à current
                # league. Trades de previous leagues (backfill, F8a chain walk) só
                # geram Trade row + PH event histórico, sem sobrescrever team_id.
                if not is_previous_season:
                    player.team_id = dst_team.id
                    player.fantasy_team = dst_team.name
                    player.is_my_team = dst_team.is_my_team
                    player.via_trade = True

                    # M1: track teams whose roster changed (cap recompute target).
                    # Só dentro do guard — trade cross-season não muda cap atual.
                    affected_team_ids.add(dst_team.id)
                    if src_team:
                        affected_team_ids.add(src_team.id)

                src_name = src_team.name if src_team else "?"
                notes_prefix = "N-way trade " if is_n_way else "Trade sleeper_sync "
                db.session.add(PlayerHistory(
                    player_id=player.id,
                    season=league_season,
                    team_name=dst_team.name,
                    event_type="trade",
                    salary=player.salary,
                    contract_year=player.contract_year,
                    notes=f"{notes_prefix}tx={tx_id} ({src_name}→{dst_team.name})",
                ))
                flow_info.append(f"{player.name} ({src_name}→{dst_team.name})")

            # Move picks via draft_picks
            for p_info in tx.get("draft_picks") or []:
                p_season_raw = p_info.get("season")
                p_round = p_info.get("round")
                orig_rid = p_info.get("roster_id")
                dst_rid = p_info.get("owner_id")
                src_rid = p_info.get("previous_owner_id")
                orig_team = team_by_roster.get(str(orig_rid))
                dst_team = team_by_roster.get(str(dst_rid))
                src_team = team_by_roster.get(str(src_rid))
                # S2-F2: uma trade REAL fechada dentro da janela de espelhamento é
                # registrada pelo Sleeper contra o rótulo do slot no board. O ativo que
                # de fato mudou de mão é o direito de escolher naquela posição, então o
                # mesmo desconto de `_sync_traded_picks` vale aqui — sem isso a trade
                # entraria com o rótulo errado e desfaria a correção até o sync seguinte.
                if discount is not None:
                    orig_team = discount.apply(p_season_raw, p_round, orig_team)
                if not orig_team or not dst_team:
                    result["warnings"].append(
                        f"tx={tx_id}: pick {p_season_raw} R{p_round} com teams não mapeados"
                    )
                    continue
                try:
                    p_season_int = int(p_season_raw) if p_season_raw else None
                except (ValueError, TypeError):
                    p_season_int = None
                pick = Pick.query.filter_by(
                    season=p_season_int,
                    round=p_round,
                    original_team_id=orig_team.id,
                ).first()
                if pick:
                    pick.current_team_id = dst_team.id
                    pick.current_team_name = dst_team.name
                    pick.traded_away = (dst_team.id != pick.original_team_id)
                else:
                    result["warnings"].append(
                        f"tx={tx_id}: pick {p_season_raw} R{p_round} ({orig_team.name}) não encontrada (drafada?)"
                    )
                src_name = src_team.name if src_team else orig_team.name
                flow_info.append(f"Pick {p_season_raw} Rd{p_round} ({src_name}→{dst_team.name})")

            # Build Trade row
            desc_raw = "; ".join(flow_info) if flow_info else "(sem ativos rastreáveis)"
            created_ms = tx.get("created") or 0
            trade_dt = datetime.fromtimestamp(created_ms / 1000) if created_ms else datetime.utcnow()

            team_a_obj = team_by_roster[str(roster_ids[0])]
            if is_n_way:
                others = [team_by_roster[str(rid)].name for rid in roster_ids[1:]]
                trade = Trade(
                    team_a=team_a_obj.name,
                    team_b=f"N-way: {', '.join(others)}",
                    description=f"[N-WAY] {desc_raw}",
                    source="sleeper_sync",
                    sleeper_transaction_id=tx_id,
                    trade_date=trade_dt,
                )
                result["warnings"].append(
                    f"N-way tx={tx_id} (N={len(roster_ids)}) registrada como placeholder"
                )
            else:
                team_b_obj = team_by_roster[str(roster_ids[1])]
                trade = Trade(
                    team_a=team_a_obj.name,
                    team_b=team_b_obj.name,
                    description=desc_raw,
                    source="sleeper_sync",
                    sleeper_transaction_id=tx_id,
                    trade_date=trade_dt,
                )
            db.session.add(trade)
            result["imported"] += 1

    # M1: compute cap-overrun alerts for teams whose roster changed.
    # Wrapped in try/except — soft cap, alert never blocks sync. Asset
    # movement is committed regardless of alert computation outcome.
    try:
        result["cap_alerts"] = _compute_cap_alerts(affected_team_ids)
    except Exception as e:
        result["warnings"].append(f"cap_alerts computation failed: {e}")
        result["cap_alerts"] = []

    db.session.commit()
    return result


# ── F8a: Reconstruir PlayerHistory via Sleeper chain ─────────────────────────

_ACTIVE_ACQUISITION_TYPES = {
    "auction_draft", "rookie_draft", "fa_auction",
    "fa_waiver", "free_agent", "commissioner", "trade",
}


def _walk_league_chain(start_league_id: str) -> list[dict]:
    """
    Walk previous_league_id chain until None. Returns chronological list
    (startup → current) of league info dicts.
    """
    chain = []
    lid = start_league_id
    seen = set()
    while lid and lid not in seen:
        seen.add(lid)
        data = _get(f"{BASE_URL}/league/{lid}")
        if not data:
            break
        chain.append({
            "league_id": data.get("league_id"),
            "name": data.get("name"),
            "season": data.get("season"),
            "status": data.get("status"),
            "previous_league_id": data.get("previous_league_id"),
        })
        lid = data.get("previous_league_id")
    chain.reverse()  # startup first
    return chain


def _classify_draft(draft: dict, is_first_in_chain: bool) -> str | None:
    """
    Classify a Sleeper draft into a PlayerHistory event_type.
    Returns None to skip the draft (status != complete).
    """
    if draft.get("status") != "complete":
        return None
    dtype = draft.get("type")
    settings = draft.get("settings") or {}
    rounds = settings.get("rounds") or 0
    if dtype == "linear":
        return "rookie_draft"
    if dtype == "auction":
        if rounds >= 20 and is_first_in_chain:
            return "auction_draft"  # startup auction
        return "fa_auction"
    return None


def _collect_draft_events(league_info: dict, is_first: bool,
                          team_by_roster: dict, warnings: list) -> list[dict]:
    """
    Fetch drafts + picks for a league. Returns list of event dicts.
    Each event: {sleeper_player_id, season, event_type, team_name, salary,
                 timestamp, sleeper_event_ref, notes, contract_year}.
    """
    events = []
    lid = league_info["league_id"]
    season_raw = league_info.get("season")
    try:
        season = int(season_raw) if season_raw else None
    except (ValueError, TypeError):
        season = None

    drafts = _get(f"{BASE_URL}/league/{lid}/drafts") or []
    for d in drafts:
        event_type = _classify_draft(d, is_first)
        if not event_type:
            continue
        did = d.get("draft_id")
        start_time = d.get("start_time") or 0
        picks = _get(f"{BASE_URL}/draft/{did}/picks") or []
        for pk in picks:
            sid = pk.get("player_id")
            if not sid:
                continue
            roster_id = str(pk.get("roster_id", ""))
            team = team_by_roster.get(roster_id)
            if not team:
                warnings.append(
                    f"draft {did} season {season}: roster {roster_id} não mapeado "
                    f"(player sid={sid} pick={pk.get('pick_no')})"
                )
                continue
            md = pk.get("metadata") or {}
            amount_raw = md.get("amount")
            try:
                salary = int(amount_raw) if amount_raw not in (None, "") else None
            except (ValueError, TypeError):
                salary = None
            events.append({
                "sleeper_player_id": str(sid),
                "season": season,
                "event_type": event_type,
                "team_name": team.name,
                "salary": salary,
                "timestamp": start_time,
                "sleeper_event_ref": f"draft:{did}:{pk.get('pick_no')}",
                "notes": f"{event_type} r{pk.get('round')}p{pk.get('pick_no')} (draft {did})",
            })
    return events


def _collect_transaction_events(league_id: str, season: int | None,
                                team_by_roster: dict, warnings: list) -> list[dict]:
    """
    Iterate transactions/<leg> for waiver/free_agent/commissioner events.
    Skips type=trade (delegated to _sync_trades via S1). Returns list of event dicts.
    """
    events = []
    type_map = {
        "waiver": "fa_waiver",
        "free_agent": "free_agent",
        "commissioner": "commissioner",
    }
    for leg in range(1, 19):
        txs = _get(f"{BASE_URL}/league/{league_id}/transactions/{leg}") or []
        for tx in txs:
            if tx.get("status") != "complete":
                continue
            ttype = tx.get("type")
            if ttype == "trade":
                continue  # S1 handles trades
            event_type = type_map.get(ttype)
            if not event_type:
                continue
            tx_id = tx.get("transaction_id")
            if not tx_id:
                warnings.append(f"{ttype} sem transaction_id (leg {leg})")
                continue
            created = tx.get("created") or 0
            adds = tx.get("adds") or {}
            drops = tx.get("drops") or {}
            add_sids = set(adds.keys())

            # Add events (acquisition)
            for sid, dst_rid in adds.items():
                team = team_by_roster.get(str(dst_rid))
                if not team:
                    warnings.append(
                        f"tx={tx_id} leg {leg}: roster destino {dst_rid} não mapeado (sid={sid})"
                    )
                    continue
                events.append({
                    "sleeper_player_id": str(sid),
                    "season": season,
                    "event_type": event_type,
                    "team_name": team.name,
                    "salary": None,
                    "timestamp": created,
                    "sleeper_event_ref": f"tx:{tx_id}",
                    "notes": f"{event_type} (leg {leg}, tx {tx_id})",
                })

            # Drop events (só emitimos drop se o player não está em adds
            # dentro da mesma tx — move intra-tx já é coberto pelo add)
            for sid, src_rid in drops.items():
                if sid in add_sids:
                    continue
                team = team_by_roster.get(str(src_rid))
                if not team:
                    warnings.append(
                        f"tx={tx_id} leg {leg}: roster origem {src_rid} não mapeado (sid={sid})"
                    )
                    continue
                events.append({
                    "sleeper_player_id": str(sid),
                    "season": season,
                    "event_type": "drop",
                    "team_name": team.name,
                    "salary": None,
                    "timestamp": created,
                    "sleeper_event_ref": f"tx:{tx_id}",
                    "notes": f"drop (leg {leg}, tx {tx_id})",
                })
    return events


def _snapshot_player_history(path: str) -> int:
    """Dump all PlayerHistory rows as JSON for rollback. Returns row count."""
    from models import PlayerHistory
    rows = PlayerHistory.query.all()
    data = []
    for r in rows:
        data.append({
            "id": r.id,
            "player_id": r.player_id,
            "season": r.season,
            "team_name": r.team_name,
            "event_type": r.event_type,
            "salary": r.salary,
            "contract_year": r.contract_year,
            "notes": r.notes,
            "sleeper_event_ref": r.sleeper_event_ref,
            "created_at": r.created_at.isoformat() if r.created_at else None,
        })
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return len(data)


def _rebuild_player_history(dry_run: bool = False) -> dict:
    """
    F8a — Rebuild PlayerHistory canonicamente a partir da Sleeper chain.
    Preserva rows S1 (sleeper_event_ref LIKE 'tx:%') e rollover (LIKE 'rollover:%').
    DELETE apenas rows com sleeper_event_ref IS NULL (legacy _backfill_player_history).
    Emite eventos de drafts + transactions (exceto trade — delegado ao S1 via _sync_trades).
    Idempotente via UNIQUE uq_player_history_event.
    """
    from models import PlayerHistory, Player, F8PlayerBackup, get_current_season

    result = {
        "events_written": 0,
        "events_skipped": 0,
        "warnings": [],
        "players_corrected": 0,
        "ligas_visitadas": [],
        "snapshot_path": None,
        "deleted_legacy": 0,
    }

    chain = _walk_league_chain(LEAGUE_ID)
    if not chain:
        result["warnings"].append("Walk chain retornou vazio — abortando")
        return result
    result["ligas_visitadas"] = [c["season"] for c in chain]

    # Step 1: collect all events from chain (chronological)
    all_events = []
    for idx, league in enumerate(chain):
        is_first = (idx == 0)
        lid = league["league_id"]
        team_by_roster = _build_team_map_for_league(lid)
        if not team_by_roster:
            result["warnings"].append(
                f"Liga {league.get('name')} {league.get('season')}: nenhum roster mapeado"
            )
            continue

        # Trades via S1 (idempotente). Só executa se not dry_run.
        # MAN-S1-FIX: passar league_season para o guard cross-season de _sync_trades.
        if not dry_run:
            try:
                lid_season = int(league.get("season")) if league.get("season") else None
            except (ValueError, TypeError):
                lid_season = None
            trade_result = _sync_trades(lid, league_season=lid_season)
            result["warnings"].extend(
                f"[{league.get('season')}] {w}" for w in trade_result.get("warnings", [])
            )

        try:
            season_int = int(league.get("season")) if league.get("season") else None
        except (ValueError, TypeError):
            season_int = None

        all_events.extend(
            _collect_draft_events(league, is_first, team_by_roster, result["warnings"])
        )
        all_events.extend(
            _collect_transaction_events(lid, season_int, team_by_roster, result["warnings"])
        )

    # Step 2: resolve sid → player_id
    players_by_sid = {
        p.sleeper_player_id: p
        for p in Player.query.filter(Player.sleeper_player_id.isnot(None)).all()
    }
    players_without_sid = [
        p for p in Player.query.filter(
            (Player.sleeper_player_id.is_(None)) | (Player.sleeper_player_id == "")
        ).all()
    ]
    for p in players_without_sid:
        result["warnings"].append(
            f"Player pid={p.id} name={p.name!r}: sem sleeper_player_id — pulado"
        )

    resolved_events = []
    unresolved_sids = set()
    for ev in all_events:
        player = players_by_sid.get(ev["sleeper_player_id"])
        if not player:
            unresolved_sids.add(ev["sleeper_player_id"])
            continue
        resolved_events.append({**ev, "player_id": player.id})
    if unresolved_sids:
        sample = list(sorted(unresolved_sids))[:10]
        result["warnings"].append(
            f"{len(unresolved_sids)} sleeper_player_ids sem match no DB. "
            f"Amostra: {sample}"
        )

    # Sort chronologically for determinism
    resolved_events.sort(key=lambda e: (e["season"] or 0, e["timestamp"] or 0))

    if dry_run:
        # Count what WOULD be written without touching DB
        existing_refs = {
            (r.player_id, r.season, r.event_type, r.team_name, r.sleeper_event_ref)
            for r in PlayerHistory.query.filter(
                PlayerHistory.sleeper_event_ref.isnot(None)
            ).all()
        }
        legacy_count = db.session.execute(
            db.text("SELECT COUNT(*) FROM player_history WHERE sleeper_event_ref IS NULL")
        ).scalar()
        result["deleted_legacy"] = legacy_count
        for ev in resolved_events:
            key = (ev["player_id"], ev["season"], ev["event_type"],
                   ev["team_name"], ev["sleeper_event_ref"])
            if key in existing_refs:
                result["events_skipped"] += 1
            else:
                result["events_written"] += 1
        # Count players that would be corrected
        result["players_corrected"] = _count_players_to_correct(resolved_events, players_by_sid)
        return result

    # Step 3: snapshot before destructive ops
    snapshot_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "data",
        f".player_history_snapshot_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
    )
    _snapshot_player_history(snapshot_path)
    result["snapshot_path"] = snapshot_path

    # Step 4: DELETE legacy rows (sleeper_event_ref IS NULL)
    legacy_deleted = db.session.execute(
        db.text("DELETE FROM player_history WHERE sleeper_event_ref IS NULL")
    ).rowcount
    result["deleted_legacy"] = legacy_deleted
    db.session.commit()

    # Step 5: bulk INSERT new events (idempotent via UNIQUE)
    existing_refs = {
        (r.player_id, r.season, r.event_type, r.team_name, r.sleeper_event_ref)
        for r in PlayerHistory.query.filter(
            PlayerHistory.sleeper_event_ref.isnot(None)
        ).all()
    }
    for ev in resolved_events:
        key = (ev["player_id"], ev["season"], ev["event_type"],
               ev["team_name"], ev["sleeper_event_ref"])
        if key in existing_refs:
            result["events_skipped"] += 1
            continue
        db.session.add(PlayerHistory(
            player_id=ev["player_id"],
            season=ev["season"],
            team_name=ev["team_name"],
            event_type=ev["event_type"],
            salary=ev["salary"] if ev["salary"] is not None else 0.0,
            contract_year=0,  # F8 não sabe contract_year histórico
            notes=ev["notes"],
            sleeper_event_ref=ev["sleeper_event_ref"],
        ))
        existing_refs.add(key)
        result["events_written"] += 1
    db.session.commit()

    # Step 6: reconcile Player.contract_start_season and acquisition_type
    current_season = get_current_season()
    players_corrected = 0
    by_player = {}
    for ev in resolved_events:
        if ev["event_type"] not in _ACTIVE_ACQUISITION_TYPES:
            continue
        if ev["season"] is None or ev["season"] > current_season:
            continue
        # Keep the most recent active acquisition <= current_season
        existing = by_player.get(ev["player_id"])
        if existing is None or (ev["season"], ev["timestamp"] or 0) > (existing["season"], existing["timestamp"] or 0):
            by_player[ev["player_id"]] = ev

    # Add trades from DB (S1 rows) to the candidate pool for reconciliation.
    # S1 rows live in PlayerHistory with sleeper_event_ref='tx:<id>' and event_type='trade'.
    # Use Trade.trade_date (ms epoch from Sleeper) as real timestamp for ordering.
    from models import Trade
    trade_date_by_tx = {
        t.sleeper_transaction_id: t.trade_date
        for t in Trade.query.filter(Trade.sleeper_transaction_id.isnot(None)).all()
    }
    trade_rows = PlayerHistory.query.filter(
        PlayerHistory.event_type == "trade",
        PlayerHistory.sleeper_event_ref.like("tx:%"),
    ).all()
    for tr in trade_rows:
        if tr.season is None or tr.season > current_season:
            continue
        tx_id = tr.sleeper_event_ref.split(":", 1)[1]
        trade_dt = trade_date_by_tx.get(tx_id)
        trade_ts = int(trade_dt.timestamp() * 1000) if trade_dt else 0
        candidate = {
            "player_id": tr.player_id,
            "season": tr.season,
            "event_type": "trade",
            "timestamp": trade_ts,
        }
        existing = by_player.get(tr.player_id)
        if existing is None:
            by_player[tr.player_id] = candidate
        elif (candidate["season"], candidate["timestamp"]) > (existing["season"], existing["timestamp"] or 0):
            by_player[tr.player_id] = candidate

    for player_id, ev in by_player.items():
        player = db.session.get(Player, player_id)
        if not player:
            continue
        old_css = player.contract_start_season
        old_acq = player.acquisition_type
        new_css = ev["season"]
        # Only update acquisition_type if last event is >= 2025
        # (protege year-1 rules do salary_engine para contratos vigentes).
        if ev["season"] >= 2025:
            new_acq = ev["event_type"]
        else:
            new_acq = old_acq

        if old_css == new_css and old_acq == new_acq:
            continue

        # Snapshot for rollback (only first time per player)
        if not F8PlayerBackup.query.filter_by(player_id=player_id).first():
            db.session.add(F8PlayerBackup(
                player_id=player_id,
                old_contract_start_season=old_css,
                old_acquisition_type=old_acq,
            ))
        player.contract_start_season = new_css
        player.acquisition_type = new_acq
        players_corrected += 1
    db.session.commit()
    result["players_corrected"] = players_corrected

    # F8b — mark DB as post-rebuild so run_import() stops overwriting
    # acquisition_type and contract_start_season on next boots.
    from models import set_config
    set_config("f8_rebuilt", "true")

    return result


def _backfill_missing_trade_history() -> dict:
    """
    F8-GAP — cria rows de PlayerHistory para Trade rows que existem no banco
    mas não têm eventos correspondentes.

    Situação ocorre quando, durante testes do F8c, o endpoint /restore apagou
    PlayerHistory (via snapshot pré-rebuild) mas não as Trade rows criadas pelo
    run anterior. Re-runs do _sync_trades skipam via idempotência de Trade,
    então nunca recriam os PlayerHistory events. Esta função preenche o gap.

    Percorre a Sleeper chain para localizar cada transação órfã, resolve adds
    via team map da liga correta, e cria PlayerHistory com season real (da liga
    da transação), não get_current_season().

    Idempotente via UNIQUE uq_player_history_event.
    NÃO atualiza Player.team_id/fantasy_team/via_trade — backfill retroativo
    só cria rastro histórico.

    Returns {processed, events_created, warnings, txs_not_found}.
    """
    from models import Trade, PlayerHistory, Player

    result = {
        "processed": 0,
        "events_created": 0,
        "warnings": [],
        "txs_not_found": [],
    }

    # 1. Find Trade rows without any PlayerHistory
    orphan_rows = db.session.execute(db.text("""
        SELECT t.sleeper_transaction_id
        FROM trades t
        LEFT JOIN player_history ph ON ph.sleeper_event_ref = 'tx:' || t.sleeper_transaction_id
        WHERE t.sleeper_transaction_id IS NOT NULL
        GROUP BY t.id, t.sleeper_transaction_id
        HAVING COUNT(ph.id) = 0
    """)).fetchall()
    orphan_tx_ids = {row[0] for row in orphan_rows}

    if not orphan_tx_ids:
        return result

    # 2. Walk chain and try to locate each orphan tx
    chain = _walk_league_chain(LEAGUE_ID)
    players_by_sid = {
        p.sleeper_player_id: p
        for p in Player.query.filter(Player.sleeper_player_id.isnot(None)).all()
    }

    for league in chain:
        if not orphan_tx_ids:
            break
        lid = league["league_id"]
        team_by_roster = _build_team_map_for_league(lid)
        if not team_by_roster:
            continue
        try:
            season = int(league.get("season")) if league.get("season") else None
        except (ValueError, TypeError):
            season = None

        for leg in range(1, 19):
            if not orphan_tx_ids:
                break
            txs = _get(f"{BASE_URL}/league/{lid}/transactions/{leg}") or []
            for tx in txs:
                tx_id = tx.get("transaction_id")
                if tx_id not in orphan_tx_ids:
                    continue
                if tx.get("type") != "trade" or tx.get("status") != "complete":
                    continue

                adds = tx.get("adds") or {}
                drops = tx.get("drops") or {}

                for sid, dst_rid in adds.items():
                    player = players_by_sid.get(str(sid))
                    if not player:
                        result["warnings"].append(
                            f"tx={tx_id} season={season}: sid {sid} não existe no DB"
                        )
                        continue
                    dst_team = team_by_roster.get(str(dst_rid))
                    if not dst_team:
                        continue
                    src_rid = drops.get(sid)
                    src_team = team_by_roster.get(str(src_rid)) if src_rid is not None else None
                    src_name = src_team.name if src_team else "?"

                    # Idempotency: UNIQUE (player_id, season, event_type, team_name, sleeper_event_ref)
                    existing = PlayerHistory.query.filter_by(
                        player_id=player.id,
                        season=season,
                        event_type="trade",
                        team_name=dst_team.name,
                        sleeper_event_ref=f"tx:{tx_id}",
                    ).first()
                    if existing:
                        continue

                    db.session.add(PlayerHistory(
                        player_id=player.id,
                        season=season,
                        team_name=dst_team.name,
                        event_type="trade",
                        salary=player.salary,
                        contract_year=player.contract_year,
                        notes=f"Trade sleeper_sync tx={tx_id} ({src_name}→{dst_team.name})",
                        sleeper_event_ref=f"tx:{tx_id}",
                    ))
                    result["events_created"] += 1

                result["processed"] += 1
                orphan_tx_ids.discard(tx_id)

    # Trades not located in any league of the chain (shouldn't happen, but log)
    result["txs_not_found"] = sorted(orphan_tx_ids)
    if orphan_tx_ids:
        result["warnings"].append(
            f"{len(orphan_tx_ids)} tx_ids não localizados na chain Sleeper: "
            f"{sorted(orphan_tx_ids)[:5]}"
        )

    db.session.commit()
    return result


def _count_players_to_correct(resolved_events: list, players_by_sid: dict) -> int:
    """Dry-run helper: count how many players would be corrected."""
    from models import Player, get_current_season
    current_season = get_current_season()
    by_player = {}
    for ev in resolved_events:
        if ev["event_type"] not in _ACTIVE_ACQUISITION_TYPES:
            continue
        if ev["season"] is None or ev["season"] > current_season:
            continue
        existing = by_player.get(ev["player_id"])
        if existing is None or (ev["season"], ev["timestamp"] or 0) > (existing["season"], existing["timestamp"] or 0):
            by_player[ev["player_id"]] = ev

    count = 0
    for pid, ev in by_player.items():
        p = db.session.get(Player, pid)
        if not p:
            continue
        new_css = ev["season"]
        new_acq = ev["event_type"] if ev["season"] >= 2025 else p.acquisition_type
        if p.contract_start_season != new_css or p.acquisition_type != new_acq:
            count += 1
    return count


# ══════════════════════════════════════════════════════════════════════════════
# OFF26-42 + OFF26-36 — régua de contrato vivo × morto no sync + timeline de drop
#
# A DECISÃO vive em `contract_regua.decide_readd` (helper único — guarda AST em
# `contract_regua_test.py`); aqui é só IO (varredura, âncora, escrita) e EXECUÇÃO
# das ações que o helper devolve. A arbitragem do admin (routes/admin.py) executa
# consequências pelo MESMO executor (`apply_regua_consequence`).
# ══════════════════════════════════════════════════════════════════════════════

def _sweep_transactions(league_id: str):
    """Varredura COMPLETA das transações da season corrente (legs 0..18).

    Medido em 09/09/2026: leg 0 VAZIA — a intertemporada inteira (208 txs, 08/06 a
    08/09, incl. os drops de Aiyuk 12/08 e Wicks 20/08) vive na leg 1. A leg 0 fica
    na varredura por segurança (custo zero quando vazia).

    ⛔ `status == 'complete'` é filtro OBRIGATÓRIO (lição Jones×Goff: os 3 claims
    `failed` do Goff mudariam a cadeia). type='trade' é do S1. Falha de QUALQUER leg
    (`_get` → None) invalida a varredura inteira — decisão 7: sem varredura completa,
    nenhum contrato muda."""
    import contract_regua as cr
    index: dict = {}
    for leg in range(0, 19):
        txs = _get(f"{BASE_URL}/league/{league_id}/transactions/{leg}")
        if txs is None:
            return None, f"transactions leg {leg} indisponivel — varredura incompleta"
        for tx in txs:
            if tx.get("status") != "complete":
                continue
            ttype = tx.get("type")
            if ttype == "trade":
                continue  # S1 (contrato carregado — fora da régua)
            tx_id = tx.get("transaction_id")
            if not tx_id:
                continue
            rec = {"ts": cr.tx_timestamp(tx), "tx_id": str(tx_id), "type": ttype}
            adds = tx.get("adds") or {}
            drops = tx.get("drops") or {}
            # `roster` (OFF26-42, 18/11): o roster que adicionou/dropou — time da trilha
            # retroativa e nota da classe Gordon (add seguido de trade antes do sync).
            for sid in adds:
                index.setdefault(str(sid), {"adds": [], "drops": []})["adds"].append(
                    dict(rec, roster=adds[sid]))
            for sid in drops:
                if sid in adds:
                    continue  # move intra-tx (mesma convenção do rebuild F8)
                index.setdefault(str(sid), {"adds": [], "drops": []})["drops"].append(
                    dict(rec, roster=drops[sid]))
    return index, None


def _freeze_anchor():
    """Âncora do veredito sugerido de comissário: carimbo do congelamento da lista de
    exclusão (OFF26-11) + sids congelados. Lista ausente/limpa → (None, set()) — a
    sugestão degrada para None; NUNCA bloqueia (decisão do owner, 09/09/2026)."""
    try:
        from keeper_exclusion import get_frozen_exclusion
        frozen = get_frozen_exclusion()
        if not frozen or not frozen.get("frozen_at"):
            return None, set()
        from datetime import timezone
        raw = str(frozen["frozen_at"]).rstrip("Z")
        ms = int(datetime.fromisoformat(raw).replace(tzinfo=timezone.utc).timestamp() * 1000)
        sids = {str(k.get("sleeper_player_id")) for k in (frozen.get("keepers") or [])
                if k.get("sleeper_player_id")}
        return ms, sids
    except Exception:
        return None, set()


def _build_regua_context(league_data: dict):
    """Insumos da régua, TODOS da API/config — nenhum literal de janela no código:
    janela = settings.waiver_clear_days da liga; fronteira de fase =
    season_start_date do /state/nfl (decisão 6 — offseason_mode NÃO é fonte)."""
    import contract_regua as cr
    settings = (league_data or {}).get("settings") or {}
    wcd = settings.get("waiver_clear_days")
    if wcd is None:
        return None, "settings.waiver_clear_days ausente na resposta da liga"
    state = _get(f"{BASE_URL}/state/nfl")
    if not isinstance(state, dict) or not state.get("season_start_date"):
        return None, "state/nfl indisponivel — fase nao derivavel"
    index, err = _sweep_transactions(LEAGUE_ID)
    if err:
        return None, err
    freeze_ms, frozen_sids = _freeze_anchor()
    from models import Team
    return {
        "window_ms": cr.waiver_window_ms(wcd),
        "start_ms": cr.season_start_ms(state["season_start_date"]),
        "index": index,
        "freeze_ms": freeze_ms,
        "frozen_sids": frozen_sids,
        "team_by_roster": {str(t.sleeper_roster_id): t for t in Team.query.all()
                           if t.sleeper_roster_id},
    }, None


def _team_of_roster(ctx: dict, roster):
    """Time do roster de uma transação (None se desconhecido / ctx sem o mapa)."""
    if roster is None:
        return None
    return (ctx.get("team_by_roster") or {}).get(str(roster))


def _fmt_tx_ts(ts_ms) -> str:
    from datetime import timezone
    try:
        return datetime.fromtimestamp(int(ts_ms) / 1000, timezone.utc).strftime(
            "%d/%m/%Y %H:%M UTC")
    except (ValueError, TypeError, OSError):
        return "?"


def _write_drop_event(player, rec: dict, ctx: dict, season: int) -> bool:
    """Evento de drop na timeline: FATO (data da transação na API — nunca a do sync)
    + FASE (data × kickoff). ref `tx:<id>` = o formato que o rebuild F8 emite para o
    mesmo drop — a UNIQUE `uq_player_history_event` dedupa nas duas direções.
    Idempotente por check-before-insert; devolve True se gravou."""
    import contract_regua as cr
    from models import PlayerHistory
    fase = cr.phase_of(rec["ts"], ctx["start_ms"])
    ref = f"tx:{rec['tx_id']}"
    drop_team = _team_of_roster(ctx, rec.get("roster"))
    team_name = (drop_team.name if drop_team else None) or player.fantasy_team or ""
    # D3 (owner, 18/11/2026): dedupe por (jogador, tipo, ref) — SEM team_name e SEM
    # season: um evento do rebuild F8 (ou do sync) com o nome de time da época, ou um
    # time renomeado depois, é o MESMO drop e não pode sair duplicado.
    dup = PlayerHistory.query.filter_by(
        player_id=player.id, event_type="drop", sleeper_event_ref=ref).first()
    if dup:
        return False
    db.session.add(PlayerHistory(
        player_id=player.id, season=season, team_name=team_name,
        event_type="drop", salary=player.salary, contract_year=player.contract_year,
        notes=f"drop ({fase}) — {_fmt_tx_ts(rec['ts'])}, tx {rec['tx_id']}",
        sleeper_event_ref=ref,
    ))
    return True


def _write_add_event(player, team, add: dict, ctx: dict, season: int,
                     motivo: str = "") -> bool:
    """Evento de ADD com contrato MANTIDO (caso 2 / manobra arbitrada). event_type =
    vocabulário do rebuild F8 (`EVENT_TYPE_BY_TX`), ref `tx:<id>` — dedupe simétrico."""
    import contract_regua as cr
    from models import PlayerHistory
    event_type = cr.EVENT_TYPE_BY_TX.get(add.get("type"), "free_agent")
    fase = cr.phase_of(add["ts"], ctx["start_ms"])
    ref = f"tx:{add['tx_id']}"
    marker = cr.manter_marker(add["tx_id"])
    add_team = _team_of_roster(ctx, add.get("roster")) or team
    # Dedupe por (jogador, tipo, ref), sem team_name: um evento do rebuild F8 para o
    # mesmo add é o MESMO fato. Se ele ainda não carrega o marcador D2, recebe-o — é o
    # registro de que a régua decidiu este add (senão o add ficaria "não decidido" para
    # sempre, e cada sync o reavaliaria).
    dup = PlayerHistory.query.filter_by(
        player_id=player.id, event_type=event_type, sleeper_event_ref=ref).first()
    if dup:
        if cr.notes_mark_manter(dup.notes, add["tx_id"]):
            return False
        dup.notes = (marker + " " + (dup.notes or ""))[:500]
        return True
    db.session.add(PlayerHistory(
        player_id=player.id, season=season, team_name=add_team.name,
        event_type=event_type, salary=player.salary,
        contract_year=player.contract_year,
        # D2: o marcador vai NO INÍCIO — o corte em 500 nunca o atinge.
        notes=(f"{marker} {event_type} ({fase}) — {_fmt_tx_ts(add['ts'])}, "
               f"tx {add['tx_id']}; contrato mantido (caso 2 da régua)"
               + (f" — {motivo}" if motivo else ""))[:500],
        sleeper_event_ref=ref,
    ))
    return True


def _upsert_pendency(player, team, kind: str, tx_rec: dict, ctx: dict, season: int,
                     decision: dict, add: dict = None, drop: dict = None):
    """Cria/atualiza a pendência de arbitragem (UNIQUE por tx+player+kind). Pendência
    já ARBITRADA nunca renasce; aberta tem o contexto atualizado (ex.: o re-add chegou
    depois da pendência do drop). Devolve a row."""
    import contract_regua as cr
    from models import ContractPendency
    existing = ContractPendency.query.filter_by(
        sleeper_transaction_id=tx_rec["tx_id"], player_id=player.id, kind=kind).first()
    context = {
        "add": add, "drop": drop,
        "motivo": decision.get("motivo", ""),
        "sinais": decision.get("sinais"),
        "window_ms": ctx["window_ms"], "start_ms": ctx["start_ms"],
        "team_name": player.fantasy_team or (team.name if team else ""),
    }
    if existing:
        if existing.status == "aberta":
            existing.context_json = json.dumps(context, ensure_ascii=False)
        return existing
    drop_ts = (drop or {}).get("ts") if drop else (
        tx_rec["ts"] if kind == "comissario_drop" else None)
    suggested = None
    if kind in (cr.KIND_COMISSARIO_DROP, cr.KIND_COMISSARIO_ADD):
        sid = player.sleeper_player_id
        suggested = cr.suggest_commissioner_verdict(
            drop_ts, ctx.get("freeze_ms"), sid in (ctx.get("frozen_sids") or set()))
    row = ContractPendency(
        season=season, player_id=player.id,
        team_id=player.team_id, kind=kind,
        sleeper_transaction_id=tx_rec["tx_id"], tx_type=tx_rec.get("type", ""),
        tx_timestamp_ms=tx_rec.get("ts") or 0,
        phase=cr.phase_of(tx_rec.get("ts") or 0, ctx["start_ms"]),
        suggested_verdict=suggested,
        context_json=json.dumps(context, ensure_ascii=False),
        status="aberta",
    )
    db.session.add(row)
    return row


def _short_note(note: str, event_ref: str) -> str:
    """Nota do AuctionLog SEMPRE curta o bastante para o token `[ref:]` sobreviver ao
    truncamento em 200 da porta (armadilha OFF26-39.1) — corta a NOTA, nunca o token."""
    tag = f" [ref:{event_ref}]"
    max_note = 200 - len(tag)
    return (note or "")[:max_note]


def _execute_decision(player, team, decision: dict, ctx: dict, season: int,
                      out: dict, add: dict = None, drop: dict = None):
    """Executor ÚNICO das ações de `decide_readd` — usado pelo sync (passo 8b) e pela
    arbitragem (via `apply_regua_consequence`). ⛔ Nenhuma decisão aqui."""
    import contract_regua as cr
    from models import record_acquisition, acquisition_already_recorded
    acao = decision.get("acao")
    label = f"{player.name} ({player.sleeper_player_id})"

    if acao == cr.ACAO_MANTER:
        if add:
            if _write_add_event(player, team, add, ctx, season,
                                motivo=decision.get("motivo", "")):
                out["add_events"] = out.get("add_events", 0) + 1
        out.setdefault("mantidos", []).append(f"{label}: {decision.get('motivo', '')}")
        return "manter"

    if acao == cr.ACAO_CONTRATO_NOVO:
        event_ref = f"tx:{add['tx_id']}" if add else None
        if event_ref and acquisition_already_recorded(event_ref):
            out.setdefault("mantidos", []).append(
                f"{label}: aquisição {event_ref} já registrada — idempotência")
            return "ja_registrado"
        espn_atual = player.espn_ref_value or 0.0   # ⛔ armadilha OFF26-39.2: repassar
        # ⛔ Armadilha OFF26-39.3: a porta chama set_espn_value com is_final=False por
        # default e REBAIXA a linha do store. Lê (raw, adjusted, is_final) antes e
        # restaura pelo MESMO helper logo depois (molde do off26_42_fix, 18/11/2026).
        from models import EspnValueStore, set_espn_value
        store = (EspnValueStore.query.filter_by(
            sleeper_player_id=str(player.sleeper_player_id), season=season).first()
            if player.sleeper_player_id else None)
        store_orig = (None if store is None else
                      (store.espn_raw, store.espn_adjusted, bool(store.is_final)))
        # Classe Gordon: o add foi de OUTRO roster e o jogador chegou ao time atual por
        # trade antes do sync. A porta grava o time ATUAL (nunca muda time); a nota diz
        # quem adicionou (decisão 2 do owner em 18/11, agora regra do sync).
        add_team = _team_of_roster(ctx, (add or {}).get("roster"))
        quem = ""
        if add_team is not None and team is not None and add_team.id != team.id:
            quem = f" — add por {add_team.name} (r{add['roster']}); time atual via trade"
        note = _short_note(
            f"Regua OFF26-42: caso 3 (contrato morto){quem} — {decision.get('motivo', '')}",
            event_ref or "")
        record_acquisition(
            team=team,
            acquisition_type=decision.get("acq_type", "free_agent"),
            season=season,
            player=player,
            value_paid=0.0,
            espn_adjusted=espn_atual,
            sleeper_player_id=player.sleeper_player_id,
            event_ref=event_ref,
            notes=note,
        )
        if store_orig is not None:
            if float(store_orig[1] or 0) == float(espn_atual or 0):
                set_espn_value(player, season, store_orig[1], raw=store_orig[0],
                               is_final=store_orig[2])
            else:
                # Coluna × store divergentes: restaurar o store pelo helper mudaria a
                # coluna do jogador. Não restaura — reporta (fora do escopo da régua).
                out.setdefault("warnings", []).append(
                    f"{label}: espn_ref_value {espn_atual} != store {store_orig[1]} - "
                    f"is_final do store NAO restaurado")
        out.setdefault("contratos_novos", []).append(
            f"{label}: ano 1 · {season} · {decision.get('acq_type')} — "
            f"{decision.get('motivo', '')}")
        return "contrato_novo"

    if acao == cr.ACAO_PENDENCIA:
        tx_rec = add if decision.get("kind") != cr.KIND_COMISSARIO_DROP else (drop or add)
        row = _upsert_pendency(player, team, decision["kind"], tx_rec, ctx, season,
                               decision, add=add, drop=drop)
        out.setdefault("pendencias", []).append(
            f"{label}: {decision.get('kind')} — {decision.get('motivo', '')}"
            + (f" (sugerido: {row.suggested_verdict})" if row.suggested_verdict else ""))
        return "pendencia"

    out.setdefault("warnings", []).append(f"{label}: {decision.get('motivo', '')}")
    return "indeterminado"


def _arbitrated_drop_verdict(drop, player):
    """Veredito ARBITRADO de um drop de comissário (None = aberto/inexistente)."""
    import contract_regua as cr
    from models import ContractPendency
    if not drop or drop.get("type") != "commissioner":
        return None
    row = ContractPendency.query.filter_by(
        sleeper_transaction_id=drop["tx_id"], player_id=player.id,
        kind=cr.KIND_COMISSARIO_DROP, status="arbitrada").first()
    return row.verdict if row else None


_TOKEN_TX_RE = re.compile(r"\[ref:tx:([^\]]+)\]")

REGUA_TX_ENV = "REGUA_POR_TRANSACAO"


def regua_por_transacao() -> bool:
    """OFF26-42 — chave de LIBERAÇÃO da detecção por transação (env, não AppConfig: o
    app_config é contrato externo replicado ao Optimizer). '1' liga; ausente/qualquer
    outro valor = só re-adds observados. Reverter = remover a env no Render."""
    return os.environ.get(REGUA_TX_ENV, "") == "1"


def _dt_ms(dt) -> int:
    """datetime naive (UTC, como gravado por utcnow) → epoch ms. None → 0."""
    from datetime import timezone
    if dt is None:
        return 0
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt)
    return int(dt.replace(tzinfo=timezone.utc).timestamp() * 1000)


def _load_decision_markers() -> dict:
    """player_id → o que o banco registra de decisões da régua (uma leitura por sync):
    tokens `[ref:tx:<add>]` do auction_log, eventos de manter com marcador D2 (ou frase
    legada), pendências (tx, kind, status, add do contexto) e os carimbos de TODA
    aquisição registrada (guarda d)."""
    import contract_regua as cr
    from models import AuctionLog, PlayerHistory, ContractPendency
    out = {}

    def m(pid):
        return out.setdefault(pid, {"tokens": set(), "manter": set(), "pend": [],
                                    "acq_ms": []})
    for pid, notes, created in db.session.query(
            AuctionLog.player_id, AuctionLog.notes, AuctionLog.created_at).all():
        if pid is None:
            continue
        mm = m(pid)
        mm["tokens"].update(_TOKEN_TX_RE.findall(notes or ""))
        mm["acq_ms"].append(_dt_ms(created))
    for pid, ref, notes in db.session.query(
            PlayerHistory.player_id, PlayerHistory.sleeper_event_ref, PlayerHistory.notes
    ).filter(PlayerHistory.sleeper_event_ref.like("tx:%"),
             PlayerHistory.event_type != "drop").all():
        tx = ref[3:]
        if cr.notes_mark_manter(notes, tx):
            m(pid)["manter"].add(tx)
    for row in ContractPendency.query.all():
        try:
            ctx_add = ((json.loads(row.context_json or "{}").get("add")) or {}).get("tx_id")
        except (ValueError, AttributeError):
            ctx_add = None
        m(row.player_id)["pend"].append({"tx": row.sleeper_transaction_id, "kind": row.kind,
                                         "status": row.status, "ctx_add": ctx_add})
    return out


def _mark_of(mk: dict, add: dict, drop, floor_ms: int):
    """A marca de UM add (contract_regua.MARK_*) a partir dos registros do banco."""
    import contract_regua as cr
    if not mk:
        return None
    tx = add["tx_id"]
    if tx in mk["tokens"]:
        return cr.MARK_TOKEN
    if tx in mk["manter"]:
        return cr.MARK_MANTER
    for p in mk["pend"]:
        if p["tx"] == tx:
            return cr.MARK_PEND_ABERTA if p["status"] == "aberta" else cr.MARK_PEND_FECHADA
        if drop and p["tx"] == drop["tx_id"] and p["kind"] == cr.KIND_COMISSARIO_DROP:
            if p["status"] == "aberta":
                return cr.MARK_PEND_ABERTA
            if p["ctx_add"] == tx:     # arbitrada COM este add: a consequência já rodou
                return cr.MARK_PEND_FECHADA
            # arbitrada antes do add existir: não marca — o veredito alimenta a régua.
    # Guarda (d): o contrato vigente nasceu DEPOIS do drop que precede o add (aquisição
    # canônica registrada — leilão importado, porta do /auction, runner). O add é a
    # materialização desse contrato na liga real, não a ressurreição do morto. Sem esta
    # guarda, o arremate do FA auction da intertemporada (contrato do importador, ref
    # draft:) seria reescrito a $1 pelo caso 3.
    ref_ms = drop["ts"] if drop else floor_ms
    if any(a >= ref_ms for a in mk["acq_ms"]):
        return cr.MARK_ANCORA
    return None


def _process_contract_regua(readds: list, dropped: list, league_data: dict,
                            rostered: list = None) -> dict:
    """Passo 8b do sync: aplica a régua por TRANSAÇÃO e grava os eventos de drop.

    readds: [(Player, Team)] com transição dropado→rosterado observada neste sync.
    dropped: [Player] recém-marcados is_dropped=True no passo 8.
    rostered: [(Player, Team)] de TODOS os jogadores hoje em roster (passo 7). OFF26-42
        (18/11/2026): os candidatos vêm da VARREDURA de transações — todo add que não é
        trade, depois do corte D1, de jogador que já existia antes do add — e não mais
        só da transição observada (modo A: drop+add inteiros entre dois syncs; modo B: 8b
        pulado consumia a transição). A escolha dos adds é `contract_regua.plan_chain`;
        a decisão de cada um continua sendo `decide_readd` (fonte única).
    Decisão 7: varredura/insumo indisponível → skipped com motivo, NADA muda — e, como a
    detecção não depende mais do `is_dropped`, o sync seguinte decide o mesmo caso."""
    import contract_regua as cr
    from models import get_current_season, get_config
    out = {"mantidos": [], "contratos_novos": [], "pendencias": [],
           "drop_events": 0, "add_events": 0, "warnings": [], "skipped": None,
           "bloqueados": [], "drops_retroativos": [], "superados": 0}

    ctx, err = _build_regua_context(league_data)
    if err:
        out["skipped"] = err
        return out
    season = get_current_season()

    # Decisão 6 (log-only): divergência entre a fase derivada e a flag offseason_mode.
    flag_off = get_config("offseason_mode", "false") == "true"
    import time as _time
    fase_agora = cr.phase_of(int(_time.time() * 1000), ctx["start_ms"])
    if flag_off and fase_agora == cr.FASE_TEMPORADA:
        out["warnings"].append(
            "offseason_mode=true com fase derivada 'temporada' — a flag NÃO é fonte "
            "de fase (decisão 6); eventos carimbados pela data da transação")

    # Drops: evento com fato + fase; drop de comissário vira pendência (sem evento
    # até o admin arbitrar 'real').
    for p in dropped:
        sid = p.sleeper_player_id
        entry = ctx["index"].get(sid) or {}
        rec = cr.latest_before(entry.get("drops"))
        if not rec:
            out["warnings"].append(
                f"drop de {p.name} ({sid}): sem transação na varredura — evento NÃO "
                f"gravado (sem síntese sem fonte, lição F8)")
            continue
        if rec.get("type") == "commissioner":
            decision = {"acao": cr.ACAO_PENDENCIA, "kind": cr.KIND_COMISSARIO_DROP,
                        "motivo": "drop por transação de comissário — arbitragem "
                                  "humana (real × manobra); sem evento até o veredito"}
            _execute_decision(p, p.team_rel, decision, ctx, season, out, drop=rec)
            continue
        if _write_drop_event(p, rec, ctx, season):
            out["drop_events"] += 1

    # Re-adds por TRANSAÇÃO: cadeia de adds de cada candidato → plano puro → executor.
    floor_ms = cr.tx_floor_ms()
    markers = _load_decision_markers()
    observed = {p.id for p, _t in readds}
    cands = {}
    for p, team in list(readds) + list(rostered or []):
        if p.sleeper_player_id and p.id not in cands:
            cands[p.id] = (p, team)
    for pid, (p, team) in cands.items():
        entry = ctx["index"].get(p.sleeper_player_id) or {}
        all_adds = sorted(entry.get("adds") or [], key=lambda a: int(a.get("ts") or 0))
        adds = [a for a in all_adds if int(a.get("ts") or 0) >= floor_ms]
        if pid in observed:
            # Transição observada AGORA: por definição não decidida — vale o último add
            # mesmo se anterior ao corte (comportamento de 09/09, preservado).
            if not adds and all_adds:
                adds = [all_adds[-1]]
        else:
            # Add em que o jogador NASCEU (stub criado pelo sync depois do add) não é
            # re-add: quem cuida é a revisão do stub.
            born = _dt_ms(p.created_at)
            adds = [a for a in adds if int(a.get("ts") or 0) >= born]
        if not adds:
            if pid in observed:
                out["warnings"].append(
                    f"{p.name} ({p.sleeper_player_id}): re-add sem transação de add na "
                    f"varredura da season — contrato intocado, reportado")
            continue
        mk = markers.get(pid)
        items, open_tx = [], set()
        for a in adds:
            drop = cr.latest_before(entry.get("drops"), before_ts_ms=a["ts"])
            items.append({"add": a, "drop": drop,
                          "mark": _mark_of(mk, a, drop, floor_ms),
                          "drop_verdict": _arbitrated_drop_verdict(drop, p)})
            open_tx.add(a["tx_id"])
            if drop:
                open_tx.add(drop["tx_id"])
        orphan = any(pp["status"] == "aberta" and pp["tx"] not in open_tx
                     for pp in (mk or {}).get("pend", []))

        # D3 (owner, 18/11/2026): drop pós-corte que antecede um add da cadeia e não tem
        # evento → evento retroativo (fato + fase). Comissário fica sem evento até o
        # veredito, como no passo 8.
        for it in items:
            d = it["drop"]
            if (d and int(d.get("ts") or 0) >= floor_ms and d.get("type") != "commissioner"
                    and _write_drop_event(p, d, ctx, season)):
                out["drop_events"] += 1
                out["drops_retroativos"].append(
                    f"{p.name} ({p.sleeper_player_id}): drop {_fmt_tx_ts(d['ts'])} tx {d['tx_id']}")

        plan = cr.plan_chain(items, window_ms=ctx["window_ms"], start_ms=ctx["start_ms"],
                             orphan_open_pendency=orphan)
        if plan["bloqueado"]:
            out["bloqueados"].append(f"{p.name} ({p.sleeper_player_id}): {plan['bloqueado']}")
            continue
        out["superados"] += len(plan["superados"])
        steps = ([plan["novo"]] if plan["novo"] is not None else []) + plan["manter"] + \
            ([plan["pendencia"]] if plan["pendencia"] is not None else [])
        for i in steps:
            _execute_decision(p, team, plan["decisions"][i], ctx, season, out,
                              add=items[i]["add"], drop=items[i]["drop"])

    return out


def apply_regua_consequence(pendency, verdict: str) -> dict:
    """OFF26-42 — consequência da ARBITRAGEM (chamado só pelo endpoint do admin, depois
    do race guard; a arbitragem é sempre humana — o sync jamais chama isto).

    comissario_drop: 'real' → evento de drop (fato+fase) e, se o re-add já aconteceu,
        a régua plena roda agora (drop_verdict='real'); 'manobra' → sem evento de drop,
        contrato intacto (e o add, se houver, entra na timeline como mantido).
    comissario_add: 'real' → régua plena com o add valendo; 'manobra' → intacto.
    sinal_divergente: 'vivo' → mantém (evento de add); 'morto' → ano 1 pela porta.
    Não faz commit — o chamador decide."""
    import contract_regua as cr
    from models import db as _db, Player, get_current_season
    ctx_stored = json.loads(pendency.context_json or "{}")
    ctx = {"window_ms": ctx_stored.get("window_ms"),
           "start_ms": ctx_stored.get("start_ms"),
           "index": {}, "freeze_ms": None, "frozen_sids": set()}
    add = ctx_stored.get("add")
    drop = ctx_stored.get("drop")
    player = _db.session.get(Player, pendency.player_id)
    if player is None:
        return {"error": "jogador da pendência não existe mais"}
    team = player.team_rel
    season = get_current_season()
    out = {"mantidos": [], "contratos_novos": [], "pendencias": [],
           "drop_events": 0, "add_events": 0, "warnings": []}

    if pendency.kind == cr.KIND_COMISSARIO_DROP:
        drop_rec = drop or {"ts": pendency.tx_timestamp_ms,
                            "tx_id": pendency.sleeper_transaction_id,
                            "type": "commissioner"}
        if verdict == "real":
            if _write_drop_event(player, drop_rec, ctx, season):
                out["drop_events"] += 1
            if add and team is not None:
                decision = cr.decide_readd(add=add, drop=drop_rec,
                                           window_ms=ctx["window_ms"],
                                           start_ms=ctx["start_ms"],
                                           drop_verdict="real")
                _execute_decision(player, team, decision, ctx, season, out,
                                  add=add, drop=drop_rec)
        else:  # manobra: contrato intacto, SEM evento de drop
            if add and team is not None:
                _write_add_event(player, team, add, ctx, season,
                                 motivo="drop de comissário arbitrado manobra")
    elif pendency.kind == cr.KIND_COMISSARIO_ADD:
        if verdict == "real" and add and team is not None:
            decision = cr.decide_readd(add=add, drop=drop,
                                       window_ms=ctx["window_ms"],
                                       start_ms=ctx["start_ms"],
                                       drop_verdict=_arbitrated_drop_verdict(drop, player),
                                       commissioner_add_as_real=True)
            _execute_decision(player, team, decision, ctx, season, out,
                              add=add, drop=drop)
        # manobra: contrato intacto, nada a escrever.
    elif pendency.kind == cr.KIND_SINAL_DIVERGENTE:
        if team is not None and add:
            if verdict == "vivo":
                decision = {"acao": cr.ACAO_MANTER,
                            "motivo": "sinais divergentes arbitrados VIVO pelo admin"}
            else:
                decision = {"acao": cr.ACAO_CONTRATO_NOVO, "caso": 3,
                            "acq_type": cr.ACQ_TYPE_BY_TX.get(add.get("type"),
                                                              "free_agent"),
                            "motivo": "sinais divergentes arbitrados MORTO pelo admin"}
            _execute_decision(player, team, decision, ctx, season, out,
                              add=add, drop=drop)
    return out

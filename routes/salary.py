from types import SimpleNamespace

from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from timeutil import utc_iso
from models import db, Player, Team, PlayerHistory, SALARY_CAP, MAX_ROSTER, sort_players_by_pos
from salary_engine import (
    full_contract_table, project_next_salary, draft_budget
)
# C2: horizonte de contratos — núcleo puro (cadeia do rollover real). Na fase 1
# (MAN-C2-F2B) o horizonte saiu da tela e das respostas; daqui só sai a marca de
# último ano de contrato, por um horizonte INTERNO de uma temporada (decisão D2).
from contract_horizon import (
    horizon_seasons, player_horizon, repeated_table, is_last_year,
)
from routes.auth import admin_required

salary_bp = Blueprint("salary", __name__)


# ── L3: composição ÚNICA "salário-base → roster sintético → draft_budget" ─────
def compose_budget(players, projected=True, extra_salaries=(), base=None):
    """Budget de um elenco sobre a BASE SALARIAL escolhida — fonte única (L3).

    Era a composição inline do POST `/budget` do cap projector: montar um roster
    sintético com o salário-base de cada jogador e entregá-lo ao `draft_budget`.
    Virou helper nomeado quando a `/league` e o `/team/<id>` passaram a exibir o cap
    PROJETADO (L3, 13/08/2026) — sem isso a mesma composição existiria em dois
    lugares, que é exatamente a réplica que o [[F10]] eliminou do JS.

    - `projected=True` (default): salário-base = `project_next_salary` — a projeção
      da próxima season (mesma fonte da coluna PROJ do roster, T4 do [[OFF26-20]],
      e do rollover real).
    - `projected=False`: salário-base = `p.salary` CORRENTE. É o modo D9 do
      [[OFF26-1]] (pós-rollover o salário armazenado já está valorizado; re-projetar
      duplicaria) e a régua do **Bid Máximo** da `/league` e da keeper sheet.
    - `extra_salaries`: salários que ocupam spot sem ser Player do roster — hoje só
      os rookies do cenário do board DP2.
    - `base` (C3 fatia 3, MAN-C3-F2C): mapa `player.id → salário` que, quando dado,
      substitui a base acima — é o piso ou a estimativa da execução gravada do
      estimador, nos dois extremos da faixa do modo de projeção. Sem ele (padrão), o
      comportamento é o de sempre; `/league` e `/team` nunca o passam (teste).

    ⛔ Nenhuma aritmética de cap aqui: quem soma, conta vagas e reserva o $1 por vaga
    segue sendo `salary_engine.draft_budget` (fonte única, [[OFF26-18]]).
    """
    if base is not None:
        sal = lambda p: base[p.id]                       # noqa: E731
    else:
        sal = project_next_salary if projected else (lambda p: p.salary)
    roster = [SimpleNamespace(salary=sal(p), is_dropped=False)
              for p in players if not getattr(p, "is_dropped", False)]
    roster += [SimpleNamespace(salary=s, is_dropped=False) for s in extra_salaries]
    return draft_budget(roster)


@salary_bp.route("/salary")
@login_required
def salary_page():
    return render_template("salary.html")


def _planning_ctx():
    """UX23 — (target_season, mode) do projector. `mode` é rótulo de exibição derivado
    do helper único: 'corrente' quando o alvo É a season atual (pós-rollover, auction
    pendente — base D9), 'projetado' caso contrário. ⛔ Nenhuma derivação `+ 1` aqui."""
    from models import planning_target_season, get_current_season
    target = planning_target_season()
    return target, ("corrente" if target == get_current_season() else "projetado")


@salary_bp.route("/cap_projector")
@login_required
def cap_projector_page():
    teams = Team.query.order_by(Team.name).all()
    # M17: pré-seleção deriva do usuário logado (não mais da flag legada is_my_team).
    # Usuário sem time vinculado → "" (nenhuma opção pré-selecionada).
    my_team = current_user.team_rel
    target_season, mode = _planning_ctx()   # UX23: títulos e JS recebem do servidor
    # C3 fatia 3 (MAN-C3-F2C, U1): o seletor de modo só existe com projeção disponível.
    import cap_projection
    pctx = cap_projection.context()
    return render_template("cap_projector.html",
                           teams=[t.name for t in teams],
                           my_team=my_team.name if my_team else "",
                           target_season=target_season, mode=mode,
                           projecao=cap_projection.meta(pctx) if pctx else None)


@salary_bp.route("/salary_history")
@login_required
def salary_history_page():
    teams = Team.query.order_by(Team.name).all()
    return render_template("salary_history.html", teams=[t.name for t in teams])


# ── API ──────────────────────────────────────────────────────────────────────

@salary_bp.route("/api/salary/calculate", methods=["POST"])
@login_required
def calculate():
    data = request.get_json() or {}
    try:
        espn_raw = float(data.get("espn_ref_value", 0) or 0)
        espn_adj = espn_raw * 1.2  # UI sends raw; engine expects already-adjusted
        table = full_contract_table(
            acquisition_type=data.get("acquisition_type", "auction_draft"),
            year1_value_paid=float(data.get("year1_value", 0) or 0),
            espn_adj=espn_adj,
            current_contract_year=int(data.get("contract_year", 1) or 1),
        )
        return jsonify({
            "player_name": data.get("player_name", ""),
            "espn_ref_value": espn_raw,
            "espn_adjusted": espn_adj,
            "acquisition_type": data.get("acquisition_type", ""),
            "table": table,
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400


def _row_ctx(target_season):
    """Insumos por requisição das linhas do planejador (ver `_player_row`)."""
    from models import get_current_season, EspnValueStore, contracted_player_ids
    # E4-c-1: badge PROV lê a marca provisório/definitivo do STORE canônico (por
    # sleeper_id), na season-alvo do helper único.
    store_vals = {r.sleeper_player_id: r for r in
                  EspnValueStore.query.filter_by(season=target_season).all()}
    # UX26: decisão de exibição do PROV calculada AQUI (fonte única) — jogador com
    # contrato gravado na season corrente NUNCA exibe PROV (o salário dele é contrato
    # real, não projeção), independentemente do carimbo do store: record_acquisition
    # grava a row com is_final=False por default, e foi isso que pintou PROV nos 36
    # do reparo OFF26-26. `espn_is_final` segue no payload como dado CRU do store.
    contracted = contracted_player_ids(get_current_season())
    # C2 fase 1 (MAN-C2-F2B, D2): a marca de último ano vem do sinal de renovação do
    # motor, por um horizonte INTERNO de uma temporada — nada do horizonte vai para a
    # resposta. Uma definição só de "vence" (⛔ nunca `contract_year >= 4`).
    seasons = horizon_seasons(get_current_season(), length=1)
    return store_vals, contracted, seasons


def _player_row(p, ctx):
    """Linha do planejador — helper ÚNICO (C2 fase 1, MAN-C2-F2C, D3): o GET monta o
    elenco com ele e o `/budget` monta os jogadores que chegam na troca com ele."""
    store_vals, contracted, seasons = ctx
    sv = store_vals.get(p.sleeper_player_id)
    next_sal = project_next_salary(p)
    return {
        **p.to_dict(),
        # D3 (F2B): a coluna "Sal <alvo>" do modo projetado é o MESMO valor que a barra
        # soma (`compose_budget` → `project_next_salary`), e o Δ é calculado aqui. ⚠️ Nos
        # casos do [[F16]] (ano 4 sem ESPN) a projeção repete o salário e o rollover
        # renovaria a $1; alcance zero hoje, documentado no C2.
        "next_salary": next_sal,
        "delta": next_sal - p.salary,
        "espn_is_final": sv.is_final if sv else None,
        "espn_season": sv.season if sv else None,
        "espn_prov": bool(sv and sv.is_final is False and p.id not in contracted),
        "last_year": is_last_year(player_horizon(p, repeated_table(p, seasons))),
    }


def _ids_or_recusas(raw, campo, recusas):
    """Lista de ids do corpo do /budget; id não inteiro vira recusa (C2, MAN-C2-F2C)."""
    out = []
    for i in (raw or []):
        try:
            out.append(int(i))
        except (TypeError, ValueError):
            recusas.append({"id": i, "campo": campo, "motivo": "id inválido"})
    return out


@salary_bp.route("/api/cap_projector/<path:team_name>")
@login_required
def cap_projector_data(team_name):
    team = Team.query.filter_by(name=team_name).first()
    if not team:
        return jsonify({"error": "Team not found"}), 404

    players = sort_players_by_pos(
        Player.query.filter_by(team_id=team.id, is_dropped=False).all()
    )

    target_season, mode = _planning_ctx()
    ctx = _row_ctx(target_season)
    player_data = [_player_row(p, ctx) for p in players]

    budget = draft_budget(players)

    # ESPN import status — OFF26-25: mesma LEITURA que o gate do rollover e o preview
    # usam (`latest_espn_import`); esta consulta inline era byte a byte a mesma coisa.
    from models import latest_espn_import
    last_import = latest_espn_import(target_season)
    espn_status = None
    if last_import:
        espn_status = {
            "status": last_import.status,
            "date": utc_iso(last_import.imported_at),  # M18: ISO 'Z' → formatLocalDT no cliente
            "season": last_import.season,
        }

    resp = {
        "team": team.to_dict(),
        "players": player_data,
        "budget": budget,
        "salary_cap": SALARY_CAP,
        "espn_status": espn_status,
        # UX23: o cliente rotula colunas/título por aqui — nenhuma derivação no JS.
        "target_season": target_season,
        "mode": mode,
    }
    # C3 fatia 3 (MAN-C3-F2C, T1): só com `?projecao=1` a resposta ganha o bloco
    # `projecao` e o campo `proj` por jogador (prontos no servidor). Sem o parâmetro, a
    # resposta é a de antes (teste).
    if request.args.get("projecao") == "1":
        import cap_projection
        pctx = cap_projection.context()
        if pctx is None:
            resp["projecao"] = {"disponivel": False}
        else:
            resp["projecao"] = cap_projection.meta(pctx)
            for row, p in zip(player_data, players):
                row["proj"] = cap_projection.player_projection(p, pctx)
    return jsonify(resp)


@salary_bp.route("/api/cap_projector/<path:team_name>/budget", methods=["POST"])
@login_required
def cap_projector_budget(team_name):
    """
    F10 + DP2 — budget do cenário de planejamento (keep/corte + rookies do cenário)
    calculado no BACKEND, fonte ÚNICA `draft_budget`. Body:
    `{"kept_ids": [id, ...], "rookie_sids": ["sid", ...]}` e, na simulação de troca do
    C2 (MAN-C2-F2C), `incoming_ids` (jogadores de outros times que chegam, com o contrato
    gravado) e `out_ids` (jogadores do time que saem na troca). Recusas → 400 com a lista.

    Cadeia única de planejamento (DP2): cada jogador MANTIDO entra com o salário
    PROJETADO da próxima season (`project_next_salary` — mesma fonte da coluna de
    próximo salário do GET); cortados ficam fora. Cada rookie do cenário entra como
    membro de roster adicional com `year1_salary` (modo rookie) — ocupa spot e custa
    salário, exatamente como um pick real. Projeção pura — nada é escrito.

    Antes (DP1-F2) o board simulava sobre o roster integral com salário ATUAL via
    `/simulate`; o DP2 funde os dois caminhos aqui (base = cenário keep/corte do
    summary), eliminando a 2ª fonte de cálculo. `cap_pct`/`shortfall`/`scenario_*` são
    derivados de display do retorno do helper — o cliente não faz nenhuma aritmética.

    OFF26-1 (D9) — AMPLIAÇÃO DELIBERADA, não réplica: `projected` (default True)
    seleciona a BASE DE SALÁRIO do mantido. `true` = `project_next_salary` (default
    intocado p/ o cap_projector). `false` = salário CORRENTE (`p.salary`) — usado pela
    janela de cortes selada, que roda PÓS-rollover (salário já valorizado); re-projetar
    duplicaria. A FONTE DE CÁLCULO segue única (`draft_budget`); muda só qual salário
    alimenta o helper — não há aritmética nova nem 2ª rota (invariante F10 preservada).

    L3 (13/08/2026): a composição (base salarial → roster sintético → `draft_budget`)
    saiu daqui para o helper `compose_budget`, consumido também pela `/league` e pelo
    `/team/<id>`. Refactor puro — o payload deste endpoint não mudou.
    """
    from models import rookie_espn_adjusted
    from salary_engine import year1_salary
    team = Team.query.filter_by(name=team_name).first()
    if not team:
        return jsonify({"error": "Team not found"}), 404

    data = request.get_json() or {}
    # D9: modo de base salarial — projetado (default) vs. corrente (já rollado)
    projected = data.get("projected", True)
    kept_ids = set()
    for i in (data.get("kept_ids") or []):
        try:
            kept_ids.add(int(i))
        except (TypeError, ValueError):
            continue

    players = Player.query.filter_by(team_id=team.id, is_dropped=False).all()

    # C2 fase 1, troca (MAN-C2-F2C): jogadores de OUTROS times que chegam no cenário
    # (`incoming_ids`, com o contrato gravado — a trade carrega o contrato, regulamento
    # 6.7) e jogadores do time exibido que SAEM na troca (`out_ids`, estado próprio,
    # distinto do corte — D2). Simulação pura: nada é escrito e nenhuma porta de
    # aquisição é chamada. Recusas são TODAS listadas e nada é calculado com elas.
    recusas = []
    incoming_raw = _ids_or_recusas(data.get("incoming_ids"), "incoming_ids", recusas)
    out_raw = _ids_or_recusas(data.get("out_ids"), "out_ids", recusas)
    incoming, vistos = [], set()
    if incoming_raw:
        achados = {p.id: p for p in Player.query.filter(Player.id.in_(incoming_raw)).all()}
        for pid in incoming_raw:
            p = achados.get(pid)
            motivo = ("repetido" if pid in vistos else
                      "inexistente" if p is None else
                      "dropado (sem time)" if p.is_dropped else
                      "do próprio time" if p.team_id == team.id else None)
            vistos.add(pid)
            if motivo:
                recusas.append({"id": pid, "campo": "incoming_ids", "motivo": motivo})
            else:
                incoming.append(p)
    roster_ids = {p.id for p in players}
    out_ids = set()
    for pid in out_raw:
        if pid not in roster_ids:
            recusas.append({"id": pid, "campo": "out_ids", "motivo": "não é do time exibido"})
        else:
            out_ids.add(pid)
    if recusas:
        return jsonify({"error": "cenário de troca recusado", "recusas": recusas}), 400

    # Quem sai na troca deixa o cenário pela MESMA régua do corte; quem chega entra na
    # MESMA lista dos mantidos — folha, vagas, roster e estouro saem das contas que já
    # existem abaixo (⛔ nenhuma terceira leitura de vaga, nenhum `over_cap` novo).
    kept = [p for p in players if p.id in kept_ids and p.id not in out_ids] + incoming

    # DP2: rookies do cenário entram na MESMA base (ocupam spot + custam year1_salary).
    # Dedup defensivo; sid fora do store da season é ignorado. Mesma régua de cálculo
    # do board DP1 antigo (year1_salary modo rookie) — caso de referência $46→$55 / $3→$3.
    # UX23: season do helper de fase — com `atual+1` fixo, pós-rollover o sid não achava
    # o store (só tem a season corrente) e o rookie do cenário era IGNORADO EM SILÊNCIO.
    from models import planning_target_season
    season = planning_target_season()
    scenario = []
    seen = set()
    for sid in (data.get("rookie_sids") or []):
        sid = str(sid)
        if sid in seen:
            continue
        seen.add(sid)
        adj = rookie_espn_adjusted(sid, season)
        if adj is None:
            continue
        sal = year1_salary("rookie_draft", 0, adj)
        scenario.append({"sleeper_player_id": sid, "projected_salary": sal})

    # C3 fatia 3 (MAN-C3-F2C): `projecao: true` → faixa piso × estimativa da execução
    # gravada, nos dois extremos pela MESMA composição (`compose_budget(base=...)`).
    # Rookies do board não entram (R-a). Indisponível → `projecao.disponivel=False` e o
    # resto da resposta é a fotografia de sempre.
    proj_extra, pctx = {}, None
    if data.get("projecao") is True:
        import cap_projection
        pctx = cap_projection.context()
        if pctx is None:
            proj_extra = {"projecao": {"disponivel": False}}
    if pctx is not None:
        scenario = []
        kept_p, base_piso, base_est = cap_projection.bases(kept, pctx)
        b_piso = compose_budget(kept_p, base=base_piso)
        budget = compose_budget(kept_p, base=base_est)
        tgt = pctx["target_season"]
        proj_extra = {
            "projecao": cap_projection.meta(pctx),
            "faixa": cap_projection.band_payload(b_piso, budget, tgt),
        }
        avisos = cap_projection.band_avisos(b_piso, budget, tgt, _budget_avisos)
    else:
        budget = compose_budget(kept, projected=projected,
                                extra_salaries=[r["projected_salary"] for r in scenario])
        avisos = _budget_avisos(budget, projected)

    # UX25-b: obrigação de corte VIVA — recalculada aqui porque este POST já roda a
    # cada toggle (F10: o cliente exibe, não agrega). Mesma régua do UX25: limite =
    # MAX_ROSTER ATIVOS, IR fora da conta (regulamento 1.3); rookies do cenário OCUPAM
    # vaga de ativo e entram na contagem. ⛔ Campo NOVO — `budget` (D9) intocado.
    active_kept = sum(1 for p in kept if not p.is_on_ir)
    ir_kept = len(kept) - active_kept
    # C2 fase 1 (MAN-C2-F2B): a folha comprometida por temporada (`horizon_totals`) saiu
    # da resposta — a flag `horizon` é ignorada. O cálculo segue em `contract_horizon`.
    extra = {}
    if incoming or out_ids:
        extra = _trade_payload(team, incoming, out_ids)
        if pctx is not None:
            for row, p in zip(extra["incoming"], incoming):
                row["proj"] = cap_projection.player_projection(p, pctx)
    return jsonify({
        **extra,
        **proj_extra,
        "team": team.name,
        "budget": budget,
        "avisos": avisos,
        "cap_pct": min(100.0, budget["keeper_salaries"] / budget["salary_cap"] * 100.0),
        "shortfall": max(0, -budget["usable_draft_budget"]),
        "scenario_count": len(scenario),
        "scenario_salary_total": sum(r["projected_salary"] for r in scenario),
        "roster": {
            "active": active_kept + len(scenario),
            "ir": ir_kept,
            "limit": MAX_ROSTER,
            "cut_needed": max(0, active_kept + len(scenario) - MAX_ROSTER),
        },
    })


def _money(v):
    """Valor monetário no texto de um aviso: inteiro quando não tem fração ($129, não
    $129.0) — o mesmo que o `${...}` do template exibia antes do UX15."""
    v = float(v)
    return str(int(v)) if v.is_integer() else str(v)


def _budget_avisos(budget, projected):
    """UX15 (pendências 1 e 2 do smoke do C2): os avisos da barra do planejador vêm
    MONTADOS do servidor; o cliente só exibe a lista. Lê as flags canônicas do
    `draft_budget` (UX18) — ⛔ o motor fica intocado: a regra "budget só com vaga" vive
    aqui porque `insufficient_budget` também serve ao `/league` e ao `draft_import`.

    - estouro: "Folha" no modo corrente, "Projeção" no modo projetado;
    - budget insuficiente: só com vaga a preencher. Com zero vagas o bid máximo é o
      próprio restante, e a flag acende junto do estouro — era uma duplicata dele com o
      texto "para preencher 0 spots";
    - cenário inviável: como antes (`cannot_fill_roster` já exige vaga)."""
    b, avisos = budget, []
    cap = _money(b["salary_cap"])
    if b["over_cap"]:
        rotulo = "Projeção" if projected else "Folha"
        avisos.append({"tipo": "over_cap", "texto": f"⚠️ {rotulo} acima do cap de ${cap}!"})
    if b["insufficient_budget"] and b["empty_spots"] > 0:
        falta = _money(max(0, -b["usable_draft_budget"]))
        avisos.append({"tipo": "insufficient_budget",
                       "texto": f"⚠️ Budget insuficiente: faltam ${falta} para preencher "
                                f"{b['empty_spots']} spots."})
    elif b["cannot_fill_roster"]:
        avisos.append({"tipo": "cannot_fill_roster",
                       "texto": f"⚠️ Cenário inviável: com ${_money(b['raw_budget'])} não dá "
                                f"para preencher {b['empty_spots']} spot(s) a $1 cada — o teto "
                                f"de lance é ${_money(b['usable_draft_budget'])}."})
    return avisos


TRADE_LINKS_NOTA = ("Com mais de um time de origem, quem sai não vai no link: escolha na "
                    "tela de trades.")


def _trade_payload(team, incoming, out_ids):
    """C2 fase 1, troca: linhas de quem chega (helper único do GET, D3) com o time de
    origem, os ids de quem sai e um link para `/trades` por time de origem (D5).

    UX15 (D1 = M1): cada link leva quem chega daquela origem em `player_b`. Quem sai vai
    em `player_a` só quando há UM time de origem — com mais de um, o destino de quem sai
    é indefinido (a tela de trades compara dois times), e a resposta traz a nota
    `trade_links_nota` para o cliente exibir. A tela de trades revalida cada jogador."""
    from urllib.parse import urlencode
    target_season, _mode = _planning_ctx()
    ctx = _row_ctx(target_season)
    rows = [{**_player_row(p, ctx), "origin_team": p.fantasy_team_name,
             "origin_team_id": p.team_id} for p in incoming]
    por_origem = {}
    for p in incoming:
        por_origem.setdefault(p.team_id, []).append(p)
    unica = len(por_origem) == 1
    saem = sorted(out_ids)
    links = []
    for jogadores in por_origem.values():
        origem = jogadores[0].fantasy_team_name
        params = [("team_a", team.name), ("team_b", origem)]
        params += [("player_b", p.id) for p in jogadores]
        if unica:
            params += [("player_a", pid) for pid in saem]
        links.append({"team": origem, "url": "/trades?" + urlencode(params)})
    nota = TRADE_LINKS_NOTA if (len(por_origem) > 1 and saem) else None
    return {"incoming": rows, "out_ids": saem, "trade_links": links,
            "trade_links_nota": nota}


# ── DP1: board de planejamento de cap pré-draft (rookies) ─────────────────────

@salary_bp.route("/api/cap_projector/rookies")
@login_required
def cap_projector_rookies():
    """
    DP1 + DP3 — lista a CLASSE ENTRANTE da season-alvo (get_current_season()+1) com o
    valor ESPN de referência (raw) e o salário projetado (floor(ESPN×1.2)).

    DP3 (snapshot materializado): a membership vem de RookieEspnValue.in_class=True,
    escrita pela captura admin (critério único is_entering_class_member — o endpoint
    NÃO reavalia classe, só lê o snapshot). Rookies JÁ ROSTERADOS (draftados →
    materializados como Player via record_acquisition) saem do board — sob a cadeia
    keep/corte do DP2 eles entram pelo roster, e listá-los aqui seria dupla contagem.
    Sem valor ESPN (fora do Top-300) → espn_adjusted=0 → year1_salary devolve $1
    (regra da liga, D2) — a MESMA fonte única do import de draft, sem réplica.
    Leitura pura: 2 queries indexadas, nada é escrito.
    """
    from models import planning_target_season, RookieEspnValue, Player
    from salary_engine import year1_salary
    # UX23: season do helper de fase — com `atual+1` fixo, pós-rollover o board pedia a
    # classe de uma season que o store não tem e vinha VAZIO no meio da janela da auction.
    season = planning_target_season()
    rostered_sids = (db.session.query(Player.sleeper_player_id)
                     .filter(Player.is_dropped == False,           # noqa: E712
                             Player.sleeper_player_id.isnot(None)))
    rows = (RookieEspnValue.query
            .filter(RookieEspnValue.season == season,
                    RookieEspnValue.in_class == True,              # noqa: E712
                    ~RookieEspnValue.sleeper_player_id.in_(rostered_sids))
            .order_by(RookieEspnValue.espn_adjusted.desc(), RookieEspnValue.name.asc())
            .all())
    rookies = [{
        "sleeper_player_id": r.sleeper_player_id,
        "name": r.name,
        "position": r.position,
        "nfl_team": r.nfl_team or "—",
        "espn_ref_value": r.espn_raw,                 # raw (ex.: $46) — referência exibida
        "espn_adjusted": r.espn_adjusted,             # raw×1.2 (base do floor)
        "projected_salary": year1_salary("rookie_draft", 0, r.espn_adjusted),
    } for r in rows]
    return jsonify({"season": season, "rookies": rookies})


# DP2: o antigo POST /api/cap_projector/simulate foi REMOVIDO — sua conta (rookies do
# cenário somados ao budget) foi fundida no /budget acima (base = cenário keep/corte,
# não mais roster integral com salário atual). Fonte única de cálculo, sem segunda rota.


@salary_bp.route("/api/salary_history")
@login_required
def salary_history_data():
    """
    Returns events from PlayerHistory (not SalaryHistory) to narrate how each
    player got to their current salary. Filters by current team, player name,
    or event season. Grouped client-side by player_id.
    """
    team_name = request.args.get("team")
    player_name = request.args.get("player")
    season = request.args.get("season", type=int)

    q = PlayerHistory.query.join(Player, PlayerHistory.player_id == Player.id)

    if team_name:
        team = Team.query.filter_by(name=team_name).first()
        if team:
            q = q.filter(Player.team_id == team.id)
    if player_name:
        q = q.filter(Player.name.ilike(f"%{player_name}%"))
    if season:
        q = q.filter(PlayerHistory.season == season)

    records = q.order_by(
        Player.name.asc(),
        PlayerHistory.season.desc(),
        PlayerHistory.id.desc(),
    ).limit(500).all()

    out = []
    for ph in records:
        p = ph.player
        out.append({
            "player_id": p.id,
            "player_name": p.name,
            "sleeper_player_id": p.sleeper_player_id,
            "position": p.position,
            "team_name": p.fantasy_team_name,
            "current_salary": p.salary,
            "season": ph.season,
            "event_type": ph.event_type,
            "notes": ph.notes or "",
            "salary": ph.salary,
            "contract_year": ph.contract_year,
            "created_at": ph.created_at.strftime("%d/%m/%Y %H:%M") if ph.created_at else "",
        })
    return jsonify(out)


@salary_bp.route("/api/espn_values/update", methods=["POST"])
@admin_required
def update_espn_values():
    """
    Bulk update ESPN ref values.
    Body: {players: [{player_id or name, espn_value}, ...]}
    """
    from models import ESPNValue, get_current_season, set_espn_value
    data = request.get_json() or {}
    updates = data.get("players", [])
    updated = 0
    errors = []

    for entry in updates:
        pid = entry.get("player_id")
        name = entry.get("name", "").strip()
        espn_raw = float(entry.get("espn_value", 0) or 0)

        if pid:
            player = Player.query.get(pid)
        elif name:
            from player_lookup import find_player_by_name
            player = find_player_by_name(name)
        else:
            continue

        if not player:
            errors.append(f"Player not found: {name or pid}")
            continue

        # E4-c-1: valor via fonte única (store canônico season+1 + materializa a coluna).
        set_espn_value(player, get_current_season() + 1, espn_raw * 1.2, raw=espn_raw)
        # Log legado em ESPNValue (sem leitor após o repontamento da badge; removido no E4-c-2)
        ev = ESPNValue.query.filter_by(player_id=player.id, season=get_current_season()).first()
        if ev:
            ev.espn_raw = espn_raw
            ev.espn_adjusted = espn_raw * 1.2
        else:
            ev = ESPNValue(player_id=player.id, season=get_current_season(),
                           espn_raw=espn_raw, espn_adjusted=espn_raw * 1.2)
            db.session.add(ev)
        updated += 1

    db.session.commit()
    return jsonify({"updated": updated, "errors": errors})

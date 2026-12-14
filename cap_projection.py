"""C3 fatia 3 (MAN-C3-F2C) — modo de projeção do planejador de elenco: LEITURA.

Lê a última execução gravada do estimador (`cap_estimate_runs`, fatia 2) e entrega ao
planejador, por jogador, o piso, a estimativa, o texto do gatilho e os avisos — tudo
PRONTO, para o cliente só exibir.

- ⛔ Nenhuma regra de salário aqui: piso, estimativa e gatilho vêm da execução gravada
  (que os calculou pela cadeia do rollover, `contract_horizon` → `salary_engine`). Para o
  contrato que mudou depois da execução, o piso vem da MESMA cadeia
  (`contract_horizon.player_horizon` com ESPN zero) — decisão S1.
- ⛔ Nenhuma escrita: só leitura do banco, sem rede.
- ⛔ Não satisfaz o gate de ESPN definitiva nem mexe na temporada-alvo: o modo só existe
  quando a temporada-alvo É a corrente (sem import ESPN do ano seguinte, decisão 7).
"""
import json

import cap_estimator as ce
from contract_horizon import player_horizon

# Decisão G2 (owner, 14/12/2026): "poucos jogos" proporcional às semanas usadas, na
# razão medida pela F1C (≤ 10 jogos numa temporada de 17). N = semanas da execução,
# limitado a 17 (jogos possíveis numa temporada regular): 13 semanas → ≤ 8; 17 ou 18 → ≤ 10.
FEW_GAMES_NUM, FEW_GAMES_DEN = 10, 17

# Decisão 1 do MAN-C3-F2C: erro medido do método adotado nos contratos reais de 2026
# (F1B: produção por jogo, mín. 4 → $9,3 líquido por time, pior time $21).
ERRO_TEXTO = "cerca de $9 por time (pior $21)"


def few_games_limit(n_weeks: int) -> int:
    n = min(int(n_weeks), FEW_GAMES_DEN)
    return int(n * FEW_GAMES_NUM / FEW_GAMES_DEN + 0.5)


def _fmt_date(dt) -> str:
    return dt.strftime("%d/%m/%Y") if dt else "—"


def context():
    """Contexto do modo de projeção, ou None quando o modo NÃO é oferecido (U1).

    Condições, todas ao mesmo tempo:
    1. a temporada-alvo do planejador é a corrente (sem import ESPN de `current+1`);
    2. existe execução gravada com base na temporada corrente;
    3. a execução tem a versão de método atual;
    4. a disponibilidade da temporada corrente está ok (semanas 1..N contínuas, N ≥ 13).
    """
    from models import CapEstimateRun, get_current_season, planning_target_season
    import cap_estimate
    current = int(get_current_season())
    if int(planning_target_season()) != current:
        return None
    run = (CapEstimateRun.query
           .filter_by(base_season=current, method_version=ce.METHOD_VERSION)
           .order_by(CapEstimateRun.id.desc()).first())
    if run is None:
        return None
    ok, _reason, _weeks = cap_estimate.availability(current)
    if not ok:
        return None
    weeks = json.loads(run.weeks_json)
    n = len(weeks)
    payload = json.loads(run.payload_json)
    first, last = (weeks[0][0], weeks[-1][0]) if weeks else (None, None)
    data = _fmt_date(run.created_at)
    return {
        "run_id": run.run_id,
        "base_season": run.base_season,
        "target_season": run.target_season,
        "n_weeks": n,
        "few_games_limit": few_games_limit(n),
        "created_label": data,
        "rows": {int(r["player_id"]): r for r in payload["contracts"]},
        "texto": (f"Estimativa pela produção de {run.base_season} (semanas {first}–{last}, "
                  f"execução de {data}) — não é a tabela ESPN {run.target_season}. "
                  f"Erro medido em 2026: {ERRO_TEXTO}. O piso é certo; a estimativa é "
                  f"provável."),
    }


def meta(ctx) -> dict:
    """O que a página e o GET expõem do contexto (sem as linhas da execução)."""
    return {"disponivel": True, "base_season": ctx["base_season"],
            "target_season": ctx["target_season"], "n_weeks": ctx["n_weeks"],
            "execucao": ctx["created_label"], "texto": ctx["texto"]}


def _same_contract(row, p) -> bool:
    return (int(row["salary"]) == int(p.salary or 0)
            and int(row["contract_year"]) == int(p.contract_year or 1)
            and row["acquisition_type"] == p.acquisition_type)


def _floor(p, target):
    cell = player_horizon(p, [(target, 0.0)])[0]
    return None if cell["vencido"] else cell["piso"]


def _avisos(row, ctx) -> list:
    out = []
    t = ctx["target_season"]
    if (row.get("warnings") or {}).get("rookie_current_season") is True:
        out.append({"codigo": "segundo_ano", "texto": f"2º ANO EM {t}",
                    "dica": f"2º ano de carreira em {t}: perfil com mais altas perdidas "
                            f"na medição."})
    g, n = int(row.get("games") or 0), ctx["n_weeks"]
    if g <= ctx["few_games_limit"]:
        out.append({"codigo": "poucos_jogos", "texto": f"POUCOS JOGOS · {g} de {n}",
                    "dica": f"{g} jogos em {n} semanas: a estimativa é menos confiável."})
    return out


def player_projection(p, ctx) -> dict:
    """Campos de projeção de UMA linha do planejador. `piso`/`estimativa` = None quando
    o contrato vence antes do alvo (sai dos dois extremos; alcance zero até 2028,
    decisão 9)."""
    row = ctx["rows"].get(p.id)
    t = ctx["target_season"]
    if row is not None and _same_contract(row, p):
        if row["vencido"]:
            piso = est = None
        else:
            piso, est = int(row["piso"]), int(row["estimate"])
        gat = ("sem alta possível" if row["trigger_unreachable"]
               else f"sobe se ESPN ≥ ${int(row['trigger_adj'])}")
        sem, dica = False, None
        avisos = _avisos(row, ctx)
    else:
        piso = _floor(p, t)
        piso = None if piso is None else int(piso)
        est = piso
        gat = "—"
        sem = True
        dica = (f"contrato mudou depois da execução de {ctx['created_label']}; conta o "
                f"piso nos dois extremos e atualiza no próximo sync")
        avisos = _avisos(row, ctx) if row is not None else []
    sobe = piso is not None and est > piso
    if piso is None:
        sal = "vence"
    elif sobe:
        sal = f"${piso} → ${est} (est.)"
    else:
        sal = f"${piso}"
    return {"piso": piso, "estimativa": est, "sobe": sobe, "gatilho_texto": gat,
            "sal_texto": sal, "sem_estimativa": sem, "sem_estimativa_dica": dica,
            "avisos": avisos}


def bases(players, ctx):
    """(mantidos, base_piso, base_estimativa) para `compose_budget(base=...)`. Contrato
    que vence antes do alvo sai dos dois extremos."""
    kept, bp, be = [], {}, {}
    for p in players:
        pr = player_projection(p, ctx)
        if pr["piso"] is None:
            continue
        kept.append(p)
        bp[p.id], be[p.id] = pr["piso"], pr["estimativa"]
    return kept, bp, be


def _money(v) -> str:
    v = float(v)
    return str(int(v)) if v.is_integer() else str(v)


def band_payload(b_piso, b_est, target) -> dict:
    """Textos e larguras da barra em faixa — montados aqui; o cliente só exibe."""
    cap = b_piso["salary_cap"]

    def pct(b):
        return min(100.0, b["keeper_salaries"] / cap * 100.0)

    def din(v):
        return f"−${_money(-v)}" if v < 0 else f"${_money(v)}"

    def par(campo):
        return f"piso {din(b_piso[campo])} · estimativa {din(b_est[campo])}"

    pp, pe = pct(b_piso), pct(b_est)
    return {
        "piso": b_piso, "estimativa": b_est,
        "textos": {"folha": par("keeper_salaries"), "restante": par("raw_budget"),
                   "bid": par("usable_draft_budget")},
        "rotulo_folha": f"Folha {target} (projeção)",
        "barra": {"piso_pct": round(pp, 2), "extra_pct": round(max(0.0, pe - pp), 2)},
    }


def band_avisos(b_piso, b_est, target, budget_avisos) -> list:
    """Avisos da barra em faixa. Estouro nas duas formas aprovadas; os demais avisos
    (budget insuficiente, cenário inviável) vêm do `_budget_avisos` de sempre sobre o
    extremo da ESTIMATIVA, marcados "(na estimativa)"."""
    cap = _money(b_piso["salary_cap"])
    out = []
    if b_piso["over_cap"]:
        out.append({"tipo": "over_cap",
                    "texto": f"⚠️ Projeção {target} acima do cap de ${cap} já no piso "
                             f"(${_money(b_piso['keeper_salaries'])})."})
    elif b_est["over_cap"]:
        out.append({"tipo": "over_cap",
                    "texto": f"⚠️ Projeção {target} acima do cap de ${cap} na estimativa "
                             f"(${_money(b_est['keeper_salaries'])}). No piso: "
                             f"${_money(b_piso['keeper_salaries'])}."})
    for a in budget_avisos(b_est, True):
        if a["tipo"] != "over_cap":
            out.append({**a, "texto": a["texto"] + " (na estimativa)"})
    return out

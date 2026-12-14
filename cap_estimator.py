"""
cap_estimator.py — C3 fatia 2 (MAN-C3-F2B): núcleo PURO do estimador da tabela ESPN do
ano seguinte e do cap hit de cada contrato. Sem banco, sem rede, sem Flask. Quem monta
os insumos e grava é `cap_estimate.py`.

Método (decisão 2 do C3; D1/D2 do MAN-C3-F2B):
- produção por jogo da temporada corrente (total ÷ jogos), só quem tem ≥ 4 jogos e
  pontos > 0; quem fica abaixo SAI do ranking e fica no piso (ESPN 0);
- ranking por posição sobre a NFL inteira, desempate por `sleeper_id`;
- a colocação i recebe o valor AJUSTADO da colocação i da curva corrente da posição;
  além do fim da curva, 0. O bruto da mesma linha vai só como metadado — ⛔ nenhuma
  conversão bruto → ajustado aqui (decisão 8);
- K e DEF pelo mesmo método, sem exceção.

Cap hit (decisões 2 e 9): pela cadeia do rollover real, via
`contract_horizon.player_horizon` → `salary_engine.apply_season_rollover`. Piso = a
mesma cadeia com ESPN zero. ⛔ Nenhuma regra de salário neste módulo (guarda AST na
suíte): o gatilho numérico é o PRIMEIRO valor ajustado inteiro, de 0 até o teto da curva
da posição, que a cadeia devolve acima do piso — sem reescrever a valorização.
Renovação fora (decisão 9): contrato que vence na cadeia sai sem valor.
"""
import hashlib
import json
from collections import defaultdict
from types import SimpleNamespace

from contract_horizon import player_horizon

METHOD_VERSION = "c3-decisao2-v1"
MIN_GAMES = 4


def _canon_hash(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode("utf-8")).hexdigest()


def build_curve(rows) -> dict:
    """rows: [(position, adj, raw|None, key)] → {position: [(adj, raw), ...]} em ordem
    decrescente de ajustado (desempate: bruto, depois chave — determinístico)."""
    byp = defaultdict(list)
    for pos, adj, raw, key in rows:
        if pos and adj is not None:
            byp[pos].append((float(adj), None if raw is None else float(raw), str(key)))
    return {p: [(a, r) for a, r, _ in sorted(v, key=lambda t: (-t[0], -(t[1] or 0.0), t[2]))]
            for p, v in byp.items()}


def curve_hash(curve: dict) -> str:
    return _canon_hash({p: v for p, v in sorted(curve.items())})


def per_game(production: dict) -> dict:
    """production: {sid: (position, total_points, games)} → {sid: ppg} dos elegíveis."""
    out = {}
    for sid, (pos, pts, games) in production.items():
        if pos and games >= MIN_GAMES and pts > 0:
            out[sid] = pts / games
    return out


def rank_values(production: dict, curve: dict) -> dict:
    """{sid: {position, rank, ppg, adj, raw}} para todo jogador ranqueado."""
    ppg = per_game(production)
    byp = defaultdict(list)
    for sid, v in ppg.items():
        byp[production[sid][0]].append((v, sid))
    out = {}
    for pos, lst in byp.items():
        lst.sort(key=lambda t: (-t[0], t[1]))
        cv = curve.get(pos, [])
        for i, (v, sid) in enumerate(lst):
            adj, raw = cv[i] if i < len(cv) else (0.0, None)
            out[sid] = {"position": pos, "rank": i + 1, "ppg": round(v, 4),
                        "adj": adj, "raw": raw}
    return out


def _stub(c):
    return SimpleNamespace(salary=float(c["salary"]), contract_year=int(c["contract_year"]),
                           acquisition_type=c["acquisition_type"], espn_ref_value=None)


def _cell(stub, target: int, adj: float) -> dict:
    return player_horizon(stub, [(target, float(adj))])[0]


def trigger_value(stub, target: int, ceiling: float):
    """Primeiro ajustado inteiro em [0, teto] que a cadeia leva acima do piso; None =
    inalcançável. Busca na função canônica — sem fórmula própria."""
    base = _cell(stub, target, 0.0)
    if base["vencido"]:
        return None
    for v in range(0, int(ceiling) + 1):
        c = _cell(stub, target, float(v))
        if c["hipotese"] > c["piso"]:
            return v
    return None


def estimate_contracts(contracts: list, values: dict, production: dict, curve: dict,
                       target: int, years_exp: dict) -> list:
    """contracts: [{player_id, sleeper_player_id, name, team_id, team, position, salary,
    contract_year, acquisition_type}] → linhas congeláveis por contrato."""
    top = {p: (v[0][0] if v else 0.0) for p, v in curve.items()}
    top_all = max(top.values()) if top else 0.0
    out = []
    for c in contracts:
        sid = c["sleeper_player_id"]
        stub = _stub(c)
        val = values.get(sid)
        adj = val["adj"] if val else 0.0
        cell = _cell(stub, target, adj)
        prod = production.get(sid)
        rank_pos = (val or {}).get("position") or (prod[0] if prod else None) or c["position"]
        ceiling = top.get(rank_pos, top_all)
        trig = trigger_value(stub, target, ceiling)
        ye = years_exp.get(sid)
        row = {
            "player_id": c["player_id"], "sleeper_player_id": sid, "name": c["name"],
            "team_id": c["team_id"], "team": c["team"], "position": c["position"],
            "salary": int(c["salary"]), "contract_year": int(c["contract_year"]),
            "acquisition_type": c["acquisition_type"],
            "games": int(prod[2]) if prod else 0,
            "ranked": val is not None,
            "rank_position": rank_pos,
            "rank": val["rank"] if val else None,
            "est_adj": adj, "est_raw_slot": val["raw"] if val else None,
            "vencido": bool(cell["vencido"]),
            "piso": cell["piso"], "estimate": cell["hipotese"],
            "trigger": (not cell["vencido"]) and cell["hipotese"] > cell["piso"],
            "trigger_adj": trig, "trigger_unreachable": trig is None,
            "warnings": {"rookie_current_season": (ye == 0) if isinstance(ye, int) else None},
        }
        out.append(row)
    return out


def summarize(rows: list) -> dict:
    teams = {}
    for r in rows:
        t = teams.setdefault(r["team_id"], {"team": r["team"], "contracts": 0, "piso": 0,
                                             "estimate": 0, "triggers": 0, "vencidos": 0})
        t["contracts"] += 1
        if r["vencido"]:
            t["vencidos"] += 1
            continue
        t["piso"] += r["piso"]
        t["estimate"] += r["estimate"]
        t["triggers"] += int(r["trigger"])
    league = {k: sum(t[k] for t in teams.values())
              for k in ("contracts", "piso", "estimate", "triggers", "vencidos")}
    return {"league": league,
            "teams": [dict(team_id=k, **v) for k, v in sorted(teams.items(), key=lambda kv: str(kv[0]))]}


def inputs_hash(*, base_season, target, weeks, curve, contracts, years_exp) -> str:
    keys = [(c["player_id"], c["sleeper_player_id"], float(c["salary"]), int(c["contract_year"]),
             c["acquisition_type"], c["team_id"]) for c in contracts]
    return _canon_hash({"method": METHOD_VERSION, "base": base_season, "target": target,
                        "weeks": weeks, "curve": curve_hash(curve),
                        "contracts": sorted(keys, key=lambda k: (k[0], k[1] or "")),
                        "years_exp": {c["sleeper_player_id"]: years_exp.get(c["sleeper_player_id"])
                                      for c in contracts}})


def contracts_hash(contracts: list) -> str:
    return _canon_hash(sorted([(c["player_id"], float(c["salary"]), int(c["contract_year"]),
                                c["acquisition_type"], c["team_id"]) for c in contracts]))

"""
cap_estimate.py — C3 fatia 2 (MAN-C3-F2B): monta os insumos do estimador a partir do
banco, roda o núcleo puro (`cap_estimator`) e guarda a execução, congelada, em
`cap_estimate_runs`. Sem rede: o pool vem do cache F13 em disco (o mesmo leitor da
página do jogador) ou do pool já carregado pelo sync.

Insumos (decisões do owner, 14/12/2026):
- produção: `player_week_production` da temporada corrente, semanas 1..N completas;
  disponível só com N ≥ 13 (decisão 4 do C3);
- curva (D3 = C2, só leitura): `espn_value_store` da temporada corrente + o
  `players.espn_ref_value` de quem não está no store; posição de `players.position`;
- contratos: jogadores em elenco (time, não dropados), estado gravado;
- aviso de rookie na temporada corrente: `years_exp == 0` do pool, congelado.

Gravação: só se o `run_id` (hash dos insumos) for novo. Nada é atualizado nem apagado.
⛔ Nenhuma escrita fora de `cap_estimate_runs` (listener + AST na suíte).
"""
import json

import cap_estimator as ce

MIN_WEEKS = 13
CURVE_SOURCE = "espn_value_store+players.espn_ref_value"


def _complete_weeks(season: int) -> list:
    from models import ProductionWeekStatus
    rows = (ProductionWeekStatus.query.filter_by(season=season, status="complete")
            .order_by(ProductionWeekStatus.week).all())
    return [(r.week, r.content_hash, r.revision) for r in rows]


def availability(season: int):
    """(disponível, motivo, semanas usadas). Semanas 1..N contíguas e N ≥ 13."""
    weeks = _complete_weeks(season)
    nums = [w for w, _, _ in weeks]
    n = 0
    while n < len(nums) and nums[n] == n + 1:
        n += 1
    used = weeks[:n]
    if n < MIN_WEEKS:
        return False, (f"estimativa indisponível: {n} semana(s) contínua(s) coletada(s) "
                       f"em {season}; mínimo {MIN_WEEKS}"), used
    return True, None, used


def _production(season: int, upto: int) -> dict:
    from models import db, PlayerWeekProduction as P
    q = (db.session.query(P.sleeper_player_id, P.position, P.points, P.games, P.week)
         .filter(P.season == season, P.week <= upto).order_by(P.week))
    acc = {}
    for sid, pos, pts, games, _w in q:
        p, t, g = acc.get(sid, (pos, 0.0, 0))
        acc[sid] = (pos, t + pts, g + games)      # posição: a da semana mais recente
    return acc


def _curve(season: int) -> dict:
    from models import db, EspnValueStore, Player
    pos_by_sid = {sid: pos for sid, pos in
                  db.session.query(Player.sleeper_player_id, Player.position)
                  if sid}
    rows, seen = [], set()
    for s in EspnValueStore.query.filter_by(season=season).all():
        if s.espn_raw is None or s.espn_adjusted is None:
            continue
        seen.add(s.sleeper_player_id)
        rows.append((pos_by_sid.get(s.sleeper_player_id), s.espn_adjusted, s.espn_raw,
                     s.sleeper_player_id))
    for p in Player.query.filter(Player.espn_ref_value.isnot(None),
                                 Player.espn_ref_value > 0).all():
        if p.sleeper_player_id and p.sleeper_player_id not in seen:
            rows.append((p.position, p.espn_ref_value, None, p.sleeper_player_id))
    return ce.build_curve(rows)


def _contracts() -> list:
    from models import Player
    q = (Player.query.filter(Player.is_dropped == False, Player.team_id.isnot(None))  # noqa: E712
         .order_by(Player.team_id, Player.id))
    return [{"player_id": p.id, "sleeper_player_id": p.sleeper_player_id, "name": p.name,
             "team_id": p.team_id, "team": p.team_rel.name if p.team_rel else None,
             "position": p.position, "salary": float(p.salary or 0),
             "contract_year": int(p.contract_year or 1),
             "acquisition_type": p.acquisition_type} for p in q]


def _years_exp(pool, sids) -> dict:
    if pool is None:
        from nfl_context import _read_pool_file   # leitura do cache em disco, sem rede
        pool = _read_pool_file()
    out = {}
    for sid in sids:
        ye = (pool.get(sid) or {}).get("years_exp") if sid else None
        out[sid] = ye if isinstance(ye, int) and not isinstance(ye, bool) else None
    return out


def compute(season: int | None = None, pool=None) -> dict:
    """Calcula sem gravar. {available, reason?, run_id, ...}."""
    from models import get_current_season
    season = int(season or get_current_season())
    ok, reason, weeks = availability(season)
    if not ok:
        return {"available": False, "reason": reason, "base_season": season,
                "weeks": [w for w, _, _ in weeks]}
    target = season + 1
    production = _production(season, weeks[-1][0])
    curve = _curve(season)
    contracts = _contracts()
    yexp = _years_exp(pool, [c["sleeper_player_id"] for c in contracts])
    values = ce.rank_values(production, curve)
    rows = ce.estimate_contracts(contracts, values, production, curve, target, yexp)
    weeks_meta = [[w, h, r] for w, h, r in weeks]
    return {
        "available": True,
        "run_id": ce.inputs_hash(base_season=season, target=target, weeks=weeks_meta,
                                 curve=curve, contracts=contracts, years_exp=yexp),
        "base_season": season, "target_season": target,
        "method_version": ce.METHOD_VERSION, "weeks": weeks_meta,
        "curve_source": CURVE_SOURCE, "curve_hash": ce.curve_hash(curve),
        "contracts_hash": ce.contracts_hash(contracts),
        "summary": ce.summarize(rows),
        "payload": {"contracts": rows,
                    "values": {sid: [v["position"], v["rank"], v["adj"], v["raw"], v["ppg"]]
                               for sid, v in sorted(values.items())}},
    }


def run_estimate(season: int | None = None, pool=None) -> dict:
    """Calcula e grava se o `run_id` for novo. Devolve {available, run_id, written, ...}."""
    from models import db, CapEstimateRun
    res = compute(season, pool)
    if not res["available"]:
        return {**res, "written": False}
    if CapEstimateRun.query.filter_by(run_id=res["run_id"]).first():
        return {"available": True, "run_id": res["run_id"], "written": False}
    try:
        novo = CapEstimateRun(
            run_id=res["run_id"], base_season=res["base_season"],
            target_season=res["target_season"], method_version=res["method_version"],
            weeks_json=json.dumps(res["weeks"]), curve_source=res["curve_source"],
            curve_hash=res["curve_hash"], contracts_hash=res["contracts_hash"],
            summary_json=json.dumps(res["summary"], ensure_ascii=False),
            payload_json=json.dumps(res["payload"], ensure_ascii=False, sort_keys=True))
        db.session.add(novo)
        db.session.flush()
        pruned = prune_runs(novo)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    return {"available": True, "run_id": res["run_id"], "written": True,
            "pruned": pruned, "summary": res["summary"]}


def prune_runs(keep) -> int:
    """Retenção R1 (MAN-C3-F2C, decisão do owner 14/12/2026): uma execução por conjunto
    de semanas. Apaga as execuções da MESMA temporada-base, do MESMO conjunto de semanas
    (semanas + hash + revisão, o `weeks_json`) e da MESMA versão de método que `keep`,
    mantendo `keep` (a recém-gravada). Conjuntos de semanas diferentes nunca se apagam:
    sobra a estimativa congelada de cada semana, e a última de todas serve à medição do
    erro na substituição (decisão 7). Roda na transação de quem grava; não faz commit."""
    from models import CapEstimateRun
    q = (CapEstimateRun.query
         .filter(CapEstimateRun.base_season == keep.base_season,
                 CapEstimateRun.weeks_json == keep.weeks_json,
                 CapEstimateRun.method_version == keep.method_version,
                 CapEstimateRun.id != keep.id))
    n = 0
    for r in q.all():
        from models import db
        db.session.delete(r)
        n += 1
    return n


def latest(include_payload: bool = True) -> dict:
    """Última execução guardada — só leitura do banco, sem rede."""
    from models import CapEstimateRun, get_current_season
    run = CapEstimateRun.query.order_by(CapEstimateRun.id.desc()).first()
    season = get_current_season()
    ok, reason, weeks = availability(int(season))
    out = {"current": {"base_season": int(season), "available": ok, "reason": reason,
                       "weeks_complete": len(weeks)},
           "runs_stored": CapEstimateRun.query.count()}
    if run is None:
        return {**out, "available": False, "reason": "nenhuma execução guardada"}
    out.update({
        "available": True, "run_id": run.run_id, "base_season": run.base_season,
        "target_season": run.target_season, "method_version": run.method_version,
        "weeks": json.loads(run.weeks_json), "curve_source": run.curve_source,
        "curve_hash": run.curve_hash[:12], "contracts_hash": run.contracts_hash[:12],
        "created_at": run.created_at.isoformat() + "Z" if run.created_at else None,
        "summary": json.loads(run.summary_json)})
    if include_payload:
        out["payload"] = json.loads(run.payload_json)
    return out

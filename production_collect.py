"""
production_collect.py — C3 fatia 1 (MAN-C3-F2A): coleta da produção semanal dos
jogadores pela API de estatísticas do Sleeper, pontuada pelas regras da liga
(`league_scoring`), em armazenamento próprio (models: ScoringRules,
PlayerWeekProduction, ProductionWeekStatus, ProductionCollectLog).

Decisões do owner (14/12/2026):
- D1: regras lidas da liga a cada coleta, retrato com hash, um único núcleo de pontuação.
- D2: pontos, jogos, posição e as estatísticas pontuáveis; revisão e hash por semana;
  log só quando a coleta muda dados ou falha; todas as temporadas ficam guardadas.
- D3: passo ao fim do `run_sync` ligado por `COLETA_PRODUCAO=1` + CLI de recuperação.
- D4: no máximo 3 semanas novas por execução, até alcançar a última semana encerrada.
- D5: regra nova → repontuar as semanas gravadas pelas estatísticas guardadas.
- D6: mínimo de 400 ativos por semana; recusa abaixo de 90% da versão gravada;
  reconsulta das 2 últimas semanas encerradas.
- D7: as 6 posições; jogo de defesa = semana com estatística.

Invariantes:
- A semana é atômica: gravada inteira (linhas + estado `complete`) ou não gravada.
- Semana em andamento nunca é coletada (última encerrada = `last_scored_leg` da liga;
  com a temporada da NFL encerrada, as 18 semanas).
- Execução que não muda nada não grava nada.
- `collect` nunca levanta exceção: falha vira linha no log.
- ⛔ Nada aqui escreve em `players`, `espn_value_store`, `espn_import_log` ou
  `app_config` (guarda AST + listener de flush na suíte).

Fonte sem documentação pública: `/v1/stats/nfl/regular/<season>/<week>`, chaveada por
`sleeper_id` (DEF = sigla do time).
"""
import hashlib
import json
from datetime import datetime

import requests

import league_scoring

BASE_URL = "https://api.sleeper.app/v1"
POSITIONS = ("QB", "RB", "WR", "TE", "K", "DEF")
REGULAR_WEEKS = 18
MAX_NEW_WEEKS = 3       # D4
RECHECK_WEEKS = 2       # D6
MIN_ACTIVE = 400        # D6
SHRINK_FLOOR = 0.90     # D6
CORE_KEYS = ("pass_yd", "rush_yd", "rec")
ACTIVITY_KEYS = ("pass_att", "rush_att", "rec_tgt", "fga", "xpa", "pts_allow")


class SourceError(RuntimeError):
    """Fonte fora do ar, HTTP de erro ou resposta que não é JSON."""


class FormatError(ValueError):
    """Resposta em formato diferente do esperado."""


class PartialError(ValueError):
    """Resposta parcial: poucos ativos, ou encolheu frente à versão gravada."""


# ── Núcleo puro ──────────────────────────────────────────────────────────────

def is_active(stats: dict) -> bool:
    return bool(stats.get("gp", 0) or stats.get("gms_active", 0)
                or any(k in stats for k in ACTIVITY_KEYS))


def games(stats: dict, position: str) -> int:
    """D7: um jogo quando a fonte informa gp > 0; defesa = semana com estatística."""
    if position == "DEF":
        return 1
    gp = stats.get("gp", 0)
    return 1 if isinstance(gp, (int, float)) and gp > 0 else 0


def position_of(info) -> str | None:
    """Posição da linha: a do pool quando é uma das 6; senão a primeira das
    `fantasy_positions` que seja (jogador de duas vias: Travis Hunter vem como DB no
    pool e é escalável como WR — medido no MAN-C3-F2A)."""
    if not isinstance(info, dict):
        return None
    pos = info.get("position")
    if pos in POSITIONS:
        return pos
    for fp in info.get("fantasy_positions") or ():
        if fp in POSITIONS:
            return fp
    return None


def last_closed_week(season: int, league: dict, state: dict | None) -> int:
    """Última semana encerrada da temporada regular. Base: `last_scored_leg` da liga
    (semana em andamento nunca conta). A liga para de pontuar no fim do fantasy
    (semana 17): com a temporada da NFL encerrada (estado em `post`, ou já numa
    temporada seguinte), as 18 semanas estão encerradas."""
    settings = (league or {}).get("settings") or {}
    leg = settings.get("last_scored_leg")
    if not isinstance(leg, int) or isinstance(leg, bool) or leg < 0:
        raise FormatError(f"last_scored_leg inválido: {leg!r}")
    closed = leg
    if isinstance(state, dict):
        try:
            s_season = int(state.get("season"))
        except (TypeError, ValueError):
            s_season = None
        if s_season is not None and (s_season > season or
                                     (s_season == season and state.get("season_type") == "post")):
            closed = REGULAR_WEEKS
    return max(0, min(closed, REGULAR_WEEKS))


def plan_weeks(last_closed: int, complete: set, max_new: int = MAX_NEW_WEEKS,
               recheck: int = RECHECK_WEEKS) -> list:
    """Semanas a buscar: até `max_new` faltantes (em ordem) + as `recheck` últimas
    encerradas que já estão gravadas (correções de estatística)."""
    missing = [w for w in range(1, last_closed + 1) if w not in complete][:max_new]
    again = [w for w in range(max(1, last_closed - recheck + 1), last_closed + 1)
             if w in complete]
    return sorted(set(missing) | set(again))


def build_week(raw, pool: dict, rules: dict) -> dict:
    """Valida a resposta de uma semana e devolve {sid: linha}. Levanta FormatError
    (estrutura) ou PartialError (menos de MIN_ACTIVE ativos)."""
    if not isinstance(raw, dict):
        raise FormatError(f"resposta não é objeto ({type(raw).__name__})")
    rows, keys_seen = {}, set()
    for sid, st in raw.items():
        if not isinstance(st, dict):
            raise FormatError(f"linha {sid} não é objeto ({type(st).__name__})")
        pos = position_of(pool.get(sid))
        if pos is None or not is_active(st):
            continue
        keys_seen.update(st)
        rows[sid] = {
            "position": pos,
            "points": league_scoring.score(st, rules),
            "games": games(st, pos),
            "stats": league_scoring.scorable_stats(st, rules),
        }
    missing = [k for k in CORE_KEYS if k not in keys_seen]
    if rows and missing:
        raise FormatError(f"chaves centrais ausentes: {missing}")
    if len(rows) < MIN_ACTIVE:
        raise PartialError(f"{len(rows)} ativos (mínimo {MIN_ACTIVE})")
    return rows


def week_hash(rows: dict) -> str:
    canon = json.dumps({sid: [r["position"], r["points"], r["games"],
                              sorted(r["stats"].items())]
                        for sid, r in sorted(rows.items())},
                       sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


# ── IO ───────────────────────────────────────────────────────────────────────

def fetch_json(url: str, timeout: int = 20):
    """Leitura estrita: qualquer falha vira SourceError (o `_get` do sync engole o
    erro e devolve None, o que aqui esconderia uma fonte fora do ar)."""
    try:
        r = requests.get(url, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except (requests.RequestException, ValueError) as e:
        raise SourceError(f"{url}: {e}") from e


def _league_of_season(league, league_id, season: int, fetch):
    """A liga cuja temporada é a coletada. Liga renovada antes do rollover (liga da
    temporada seguinte, `current_season` ainda na anterior) → desce pela cadeia
    `previous_league_id`. Sem liga da temporada na cadeia → FormatError."""
    for _ in range(5):
        if not isinstance(league, dict):
            raise FormatError("objeto da liga ausente")
        try:
            lseason = int(league.get("season"))
        except (TypeError, ValueError):
            raise FormatError(f"temporada da liga ilegível: {league.get('season')!r}")
        if lseason == season:
            return league, str(league.get("league_id") or league_id)
        prev = league.get("previous_league_id")
        if lseason < season or not prev:
            break
        league = fetch(f"{BASE_URL}/league/{prev}")
        league_id = prev
    raise FormatError(f"nenhuma liga da temporada {season} na cadeia "
                      f"(liga lida: {(league or {}).get('season')!r})")


def _rules_row(league_id: str, season: int, rules: dict):
    from models import db, ScoringRules
    h = league_scoring.rules_hash(rules)
    row = ScoringRules.query.filter_by(rules_hash=h).first()
    if row:
        return row, False
    row = ScoringRules(league_id=str(league_id), season=season,
                       rules_json=json.dumps(rules, sort_keys=True), rules_hash=h)
    db.session.add(row)
    db.session.commit()
    return row, True


def _rescore(season: int, rules_row, rules: dict) -> list:
    """D5: repontua, pelas estatísticas guardadas, as semanas gravadas com outra regra."""
    from models import db, PlayerWeekProduction, ProductionWeekStatus
    done = []
    stale = (ProductionWeekStatus.query
             .filter(ProductionWeekStatus.season == season,
                     ProductionWeekStatus.scoring_rules_id != rules_row.id)
             .order_by(ProductionWeekStatus.week).all())
    for st in stale:
        prod = PlayerWeekProduction.query.filter_by(season=season, week=st.week).all()
        rows = {}
        for p in prod:
            stats = json.loads(p.stats_json)
            p.points = league_scoring.score(stats, rules)
            p.scoring_rules_id = rules_row.id
            rows[p.sleeper_player_id] = {"position": p.position, "points": p.points,
                                         "games": p.games, "stats": stats}
        st.content_hash = week_hash(rows)
        st.scoring_rules_id = rules_row.id
        st.revision += 1
        st.collected_at = datetime.utcnow()
        db.session.commit()
        done.append(st.week)
    return done


def _write_week(season: int, week: int, rows: dict, rules_row) -> bool:
    """Grava a semana inteira numa transação. False = sem mudança (nada gravado)."""
    from models import db, PlayerWeekProduction, ProductionWeekStatus
    h = week_hash(rows)
    st = ProductionWeekStatus.query.filter_by(season=season, week=week).first()
    if st and st.content_hash == h and st.scoring_rules_id == rules_row.id:
        return False
    if st and len(rows) < SHRINK_FLOOR * st.n_rows:
        raise PartialError(f"{len(rows)} linhas contra {st.n_rows} gravadas "
                           f"(abaixo de {int(SHRINK_FLOOR * 100)}%)")
    PlayerWeekProduction.query.filter_by(season=season, week=week).delete()
    for sid, r in rows.items():
        db.session.add(PlayerWeekProduction(
            season=season, week=week, sleeper_player_id=sid, position=r["position"],
            points=r["points"], games=r["games"],
            stats_json=json.dumps(r["stats"], sort_keys=True),
            scoring_rules_id=rules_row.id))
    if st is None:
        st = ProductionWeekStatus(season=season, week=week, revision=0)
        db.session.add(st)
    st.status = "complete"
    st.n_rows = len(rows)
    st.content_hash = h
    st.revision = (st.revision or 0) + 1
    st.scoring_rules_id = rules_row.id
    st.collected_at = datetime.utcnow()
    db.session.commit()
    return True


def collect(season: int | None = None, *, league: dict | None = None,
            pool: dict | None = None, league_id: str | None = None,
            origin: str = "sync", max_new: int = MAX_NEW_WEEKS,
            fetch=None) -> dict:
    """Coleta incremental da temporada. Nunca levanta exceção. Devolve o resumo
    {season, last_closed_week, weeks_written, rescored_weeks, rules_changed, errors}."""
    from models import db, ProductionWeekStatus, LEAGUE_ID, get_current_season
    result = {"season": None, "last_closed_week": None, "weeks_written": [],
              "rescored_weeks": [], "rules_changed": False, "errors": []}
    changed = False
    fetch = fetch or fetch_json
    try:
        season = int(season or get_current_season())
        result["season"] = season
        league_id = league_id or LEAGUE_ID
        if league is None:
            league = fetch(f"{BASE_URL}/league/{league_id}")
        league, league_id = _league_of_season(league, league_id, season, fetch)
        try:
            state = fetch(f"{BASE_URL}/state/nfl")
        except SourceError as e:
            state = None
            result["errors"].append(f"estado da NFL indisponível: {e}")
        last = last_closed_week(season, league, state)
        result["last_closed_week"] = last

        rules = league_scoring.rules_from_league(league)
        had_weeks = ProductionWeekStatus.query.filter_by(season=season).count() > 0
        rules_row, new_rules = _rules_row(league_id, season, rules)
        result["rescored_weeks"] = _rescore(season, rules_row, rules)
        result["rules_changed"] = bool(result["rescored_weeks"]) or (new_rules and had_weeks)
        changed = new_rules or bool(result["rescored_weeks"])

        complete = {w for (w,) in db.session.query(ProductionWeekStatus.week)
                    .filter_by(season=season, status="complete")}
        weeks = plan_weeks(last, complete, max_new=max_new)
        if weeks and pool is None:
            from sync_sleeper import _load_players_db
            pool = _load_players_db()
        if weeks and not pool:
            raise SourceError("pool de jogadores do Sleeper indisponível")
        for w in weeks:
            try:
                raw = fetch(f"{BASE_URL}/stats/nfl/regular/{season}/{w}")
                rows = build_week(raw, pool, rules)
                if _write_week(season, w, rows, rules_row):
                    result["weeks_written"].append(w)
                    changed = True
            except (SourceError, FormatError, PartialError) as e:
                db.session.rollback()
                result["errors"].append(f"semana {w}: {e}")
    except Exception as e:   # nunca derruba o sync nem o app
        db.session.rollback()
        result["errors"].append(f"{type(e).__name__}: {e}")

    if changed or result["errors"]:
        _log(result, origin)
    return result


def _log(result: dict, origin: str):
    from models import db, ProductionCollectLog
    try:
        db.session.add(ProductionCollectLog(
            season=result["season"], origin=origin,
            last_closed_week=result["last_closed_week"],
            weeks_written_json=json.dumps(result["weeks_written"]),
            rescored_weeks_json=json.dumps(result["rescored_weeks"]),
            rules_changed=bool(result["rules_changed"]),
            errors_json=json.dumps(result["errors"], ensure_ascii=False)))
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"[producao] log de coleta não gravado: {e}")


def status(season: int | None = None, log_limit: int = 10) -> dict:
    """Leitura do estado da coleta — só banco, sem rede (endpoint e CLI `--status`)."""
    from models import (db, ScoringRules, ProductionWeekStatus, ProductionCollectLog,
                        PlayerWeekProduction, get_current_season)
    season = int(season or get_current_season())
    weeks = (ProductionWeekStatus.query.filter_by(season=season)
             .order_by(ProductionWeekStatus.week).all())
    known = (ProductionCollectLog.query
             .filter(ProductionCollectLog.season == season,
                     ProductionCollectLog.last_closed_week.isnot(None))
             .order_by(ProductionCollectLog.id.desc()).first())
    last_closed = known.last_closed_week if known else None
    complete = [w.week for w in weeks if w.status == "complete"]
    missing = ([w for w in range(1, last_closed + 1) if w not in complete]
               if last_closed is not None else None)
    rules = (ScoringRules.query.filter_by(season=season)
             .order_by(ScoringRules.id.desc()).first())
    logs = (ProductionCollectLog.query.order_by(ProductionCollectLog.id.desc())
            .limit(log_limit).all())
    seasons = [{"season": s, "rows": n} for s, n in db.session.query(
        PlayerWeekProduction.season, db.func.count(PlayerWeekProduction.id))
        .group_by(PlayerWeekProduction.season).order_by(PlayerWeekProduction.season)]
    return {
        "season": season,
        "last_closed_week": last_closed,
        "complete_weeks": complete,
        "missing_weeks": missing,
        "load_complete": bool(last_closed is not None and not missing),
        "weeks": [{"week": w.week, "status": w.status, "rows": w.n_rows,
                   "revision": w.revision, "content_hash": w.content_hash[:12],
                   "collected_at": w.collected_at.isoformat() + "Z" if w.collected_at else None}
                  for w in weeks],
        "rules": ({"hash": rules.rules_hash[:12], "keys": len(json.loads(rules.rules_json)),
                   "fetched_at": rules.fetched_at.isoformat() + "Z" if rules.fetched_at else None}
                  if rules else None),
        "seasons_stored": seasons,
        "log": [l.to_dict() for l in logs],
    }

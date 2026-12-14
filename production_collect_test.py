# -*- coding: utf-8 -*-
"""
production_collect_test.py — C3 fatia 1 (MAN-C3-F2A): coleta e armazenamento da produção
semanal + pontuação da liga. Sem rede: a fonte é simulada; ORM em memória.

O que se prova:
  * a pontuação da liga reproduz os 6 jogadores de referência da F1B (2025), em pontos e
    jogos (fixture `production_fixtures_2025.json`, estatísticas do Sleeper, sem ESPN);
  * a coleta avança no máximo 3 semanas por execução até a última encerrada; a semana em
    andamento nunca é buscada; execução sem mudança não grava nada;
  * reconsulta das 2 últimas encerradas regrava só se o hash mudar; regra nova repontua;
  * fonte fora do ar, formato alterado, resposta parcial, resposta encolhida e regras
    ausentes: nada gravado como completo, erro no log, nenhuma exceção;
  * isolamento: nenhuma escrita em players / espn_value_store / espn_import_log /
    app_config (listener de flush + guarda AST); pesos de pontuação só no league_scoring;
  * endpoint de status: exige admin, só lê, não usa rede;
  * passo do sync: desligado sem `COLETA_PRODUCAO=1`, retorno do sync idêntico com e
    sem, falha da coleta não derruba o sync;
  * create_all repetido não muda o schema.
"""
import ast
import json
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent
FIX = json.loads((ROOT / "production_fixtures_2025.json").read_text(encoding="utf-8"))
RULES = FIX["scoring_settings"]


# ── Núcleo puro ──────────────────────────────────────────────────────────────

class TestPontuacaoReferencia(unittest.TestCase):
    def test_seis_jogadores_de_2025(self):
        import league_scoring as ls
        import production_collect as pc
        rules = ls.validate_rules(RULES)
        for sid, ref in FIX["players"].items():
            pts, gms = 0.0, 0
            for w in range(1, 19):
                st = FIX["weeks"][str(w)].get(sid)
                if st is None or not pc.is_active(st):
                    continue
                pts += ls.score(st, rules)
                gms += pc.games(st, ref["position"])
            with self.subTest(jogador=ref["name"]):
                self.assertAlmostEqual(round(pts, 1), ref["points"], places=1)
                self.assertEqual(gms, ref["games"])

    def test_pontua_igual_pelas_estatisticas_guardadas(self):
        import league_scoring as ls
        rules = ls.validate_rules(RULES)
        st = FIX["weeks"]["1"]["9488"]
        self.assertEqual(ls.score(st, rules), ls.score(ls.scorable_stats(st, rules), rules))

    def test_regras_validacao_e_hash(self):
        import league_scoring as ls
        with self.assertRaises(ls.RulesError):
            ls.validate_rules({})
        with self.assertRaises(ls.RulesError):
            ls.validate_rules({"rec": "1"})
        with self.assertRaises(ls.RulesError):
            ls.rules_from_league({"season": "2026"})
        a = ls.rules_hash({"rec": 1, "rush_yd": 0.1})
        self.assertEqual(a, ls.rules_hash({"rush_yd": 0.1, "rec": 1.0}))
        self.assertNotEqual(a, ls.rules_hash({"rec": 0.5, "rush_yd": 0.1}))

    def test_posicao_de_jogador_de_duas_vias(self):
        import production_collect as pc
        self.assertEqual(pc.position_of({"position": "DB", "fantasy_positions": ["DB", "WR"]}), "WR")
        self.assertEqual(pc.position_of({"position": "WR", "fantasy_positions": ["DB", "WR"]}), "WR")
        self.assertIsNone(pc.position_of({"position": "LB", "fantasy_positions": ["LB"]}))
        self.assertIsNone(pc.position_of(None))

    def test_jogo_de_defesa_e_semana_com_estatistica(self):
        import production_collect as pc
        self.assertEqual(pc.games({"pts_allow": 17}, "DEF"), 1)
        self.assertEqual(pc.games({"gp": 1}, "WR"), 1)
        self.assertEqual(pc.games({"gms_active": 1, "rec_tgt": 0}, "WR"), 0)


class TestSemanas(unittest.TestCase):
    def test_ultima_encerrada(self):
        import production_collect as pc
        lg = {"settings": {"last_scored_leg": 13}}
        self.assertEqual(pc.last_closed_week(2026, lg, {"season": "2026", "season_type": "regular", "week": 14}), 13)
        self.assertEqual(pc.last_closed_week(2026, lg, None), 13)
        lg17 = {"settings": {"last_scored_leg": 17}}
        self.assertEqual(pc.last_closed_week(2026, lg17, {"season": "2026", "season_type": "regular", "week": 18}), 17)
        self.assertEqual(pc.last_closed_week(2026, lg17, {"season": "2026", "season_type": "post"}), 18)
        self.assertEqual(pc.last_closed_week(2025, lg17, {"season": "2026", "season_type": "regular"}), 18)
        self.assertEqual(pc.last_closed_week(2026, lg17, {"season": "2026", "season_type": "off"}), 17)
        with self.assertRaises(pc.FormatError):
            pc.last_closed_week(2026, {"settings": {}}, None)

    def test_plano(self):
        import production_collect as pc
        self.assertEqual(pc.plan_weeks(13, set()), [1, 2, 3])
        self.assertEqual(pc.plan_weeks(13, {1, 2, 3}), [4, 5, 6])
        self.assertEqual(pc.plan_weeks(13, set(range(1, 12))), [12, 13])
        self.assertEqual(pc.plan_weeks(13, set(range(1, 14))), [12, 13])
        self.assertEqual(pc.plan_weeks(0, set()), [])

    def test_formato_e_parcial(self):
        import production_collect as pc
        pool = {f"P{i}": {"position": "WR"} for i in range(500)}
        with self.assertRaises(pc.FormatError):
            pc.build_week([], pool, RULES)
        with self.assertRaises(pc.FormatError):
            pc.build_week({"P1": [1, 2]}, pool, RULES)
        sem_centrais = {f"P{i}": {"gp": 1, "fum": 0} for i in range(450)}
        with self.assertRaises(pc.FormatError):
            pc.build_week(sem_centrais, pool, RULES)
        poucos = {f"P{i}": {"gp": 1, "rec": 1, "rush_yd": 1, "pass_yd": 0} for i in range(399)}
        with self.assertRaises(pc.PartialError):
            pc.build_week(poucos, pool, RULES)


# ── ORM em memória + fonte simulada ──────────────────────────────────────────

N_PLAYERS = 450


def _stats(i, week, bump=0):
    return {"gp": 1, "rec": (i % 7) + bump, "rec_yd": 10 + i % 40, "rush_yd": i % 5,
            "pass_yd": 0, "rec_tgt": 5}


class FakeSource:
    """Fonte simulada do Sleeper. Registra as URLs pedidas."""

    def __init__(self, leg=13, season="2026"):
        self.leg = leg
        self.season = season
        self.rules = dict(RULES)
        self.down = False
        self.week_override = {}
        self.bump = {}
        self.urls = []

    def league(self):
        return {"league_id": "L1", "season": self.season, "previous_league_id": None,
                "settings": {"last_scored_leg": self.leg}, "scoring_settings": self.rules}

    def __call__(self, url):
        import production_collect as pc
        self.urls.append(url)
        if self.down:
            raise pc.SourceError(f"{url}: fora do ar")
        if url.endswith("/state/nfl"):
            return {"season": self.season, "season_type": "regular", "week": self.leg + 1}
        if "/league/" in url:
            return self.league()
        w = int(url.rsplit("/", 1)[1])
        if w in self.week_override:
            return self.week_override[w]
        return {f"P{i}": _stats(i, w, self.bump.get(w, 0)) for i in range(N_PLAYERS)}


POOL = {f"P{i}": {"position": ("QB", "RB", "WR", "TE", "K", "DEF")[i % 6]} for i in range(N_PLAYERS)}

FORBIDDEN_MODELS = ("Player", "EspnValueStore", "ESPNImportLog", "AppConfig", "ESPNValue",
                    "RookieEspnValue")


class _OrmBase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from flask import Flask
        from flask_login import LoginManager
        from models import db, User
        from routes.admin import admin_bp
        cls.app = Flask(__name__, template_folder="templates", static_folder="static")
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "t"
        db.init_app(cls.app)
        lm = LoginManager()
        lm.init_app(cls.app)

        @lm.user_loader
        def load_user(uid):
            return db.session.get(User, int(uid))

        cls.app.register_blueprint(admin_bp)
        cls.ctx = cls.app.app_context()
        cls.ctx.push()
        cls.client = cls.app.test_client()

    @classmethod
    def tearDownClass(cls):
        from models import db
        db.session.remove()
        db.drop_all()
        cls.ctx.pop()

    def setUp(self):
        from flask import g
        from models import db, AppConfig
        if hasattr(g, "_login_user"):
            del g._login_user
        db.session.remove()
        db.drop_all()
        db.create_all()
        db.session.add(AppConfig(key="current_season", value="2026"))
        db.session.commit()
        self.src = FakeSource()
        self.forbidden = []
        from sqlalchemy import event

        def spy(session, ctx, inst):
            for o in list(session.new) + list(session.dirty) + list(session.deleted):
                if type(o).__name__ in FORBIDDEN_MODELS:
                    self.forbidden.append(type(o).__name__)
        self._spy = spy
        event.listen(db.session, "before_flush", spy)

    def tearDown(self):
        from sqlalchemy import event
        from models import db
        event.remove(db.session, "before_flush", self._spy)
        self.assertEqual(self.forbidden, [], "escrita fora das tabelas de produção")

    def collect(self, **kw):
        import production_collect as pc
        return pc.collect(pool=POOL, fetch=self.src, origin="cli", **kw)

    def dump(self):
        from models import db
        from sqlalchemy import text
        out = {}
        for t in ("scoring_rules", "player_week_production", "production_week_status",
                  "production_collect_log"):
            out[t] = db.session.execute(text(f"SELECT * FROM {t} ORDER BY id")).fetchall()
        return out

    def load_all(self):
        for _ in range(6):
            self.collect()

    def logs(self):
        from models import ProductionCollectLog
        return ProductionCollectLog.query.order_by(ProductionCollectLog.id).all()


class TestColeta(_OrmBase):
    def test_lotes_de_3_ate_a_ultima_encerrada(self):
        r = self.collect()
        self.assertEqual(r["weeks_written"], [1, 2, 3])
        self.assertEqual(r["last_closed_week"], 13)
        for esperado in ([4, 5, 6], [7, 8, 9], [10, 11, 12], [13]):
            self.assertEqual(self.collect()["weeks_written"], esperado)
        from models import ProductionWeekStatus, PlayerWeekProduction
        self.assertEqual(ProductionWeekStatus.query.count(), 13)
        self.assertEqual(PlayerWeekProduction.query.count(), 13 * N_PLAYERS)
        self.assertTrue(all(s.status == "complete" and s.revision == 1
                            for s in ProductionWeekStatus.query))

    def test_semana_em_andamento_nunca_e_buscada(self):
        self.load_all()
        stats_urls = [u for u in self.src.urls if "/stats/" in u]
        self.assertTrue(stats_urls)
        self.assertFalse(any(u.endswith("/2026/14") for u in stats_urls))

    def test_execucao_repetida_nao_grava_nada(self):
        self.load_all()
        antes = self.dump()
        r = self.collect()
        self.assertEqual(r["weeks_written"], [])
        self.assertEqual(r["errors"], [])
        self.assertEqual(self.dump(), antes)
        # a reconsulta das 2 últimas aconteceu (e não mudou nada)
        self.assertTrue(self.src.urls[-1].endswith("/2026/13"))

    def test_correcao_de_estatistica_regrava_com_revisao(self):
        self.load_all()
        n_logs = len(self.logs())
        self.src.bump[13] = 1
        r = self.collect()
        self.assertEqual(r["weeks_written"], [13])
        from models import ProductionWeekStatus
        self.assertEqual(ProductionWeekStatus.query.filter_by(week=13).one().revision, 2)
        self.assertEqual(ProductionWeekStatus.query.filter_by(week=12).one().revision, 1)
        self.assertEqual(len(self.logs()), n_logs + 1)

    def test_regra_nova_repontua_e_registra(self):
        self.load_all()
        from models import PlayerWeekProduction, ProductionWeekStatus
        p0 = PlayerWeekProduction.query.filter_by(week=5, sleeper_player_id="P3").one().points
        self.src.rules = dict(RULES, rec=RULES["rec"] + 1.0)
        r = self.collect()
        self.assertTrue(r["rules_changed"])
        self.assertEqual(r["rescored_weeks"], list(range(1, 14)))
        p1 = PlayerWeekProduction.query.filter_by(week=5, sleeper_player_id="P3").one().points
        self.assertAlmostEqual(p1 - p0, _stats(3, 5)["rec"], places=2)
        self.assertTrue(all(s.revision == 2 for s in ProductionWeekStatus.query))
        self.assertTrue(self.logs()[-1].rules_changed)
        # e a execução seguinte volta a não gravar nada
        antes = self.dump()
        self.collect()
        self.assertEqual(self.dump(), antes)

    def test_liga_renovada_desce_a_cadeia(self):
        src = self.src
        nova = {"league_id": "L2", "season": "2027", "previous_league_id": "L1",
                "settings": {"last_scored_leg": 0}, "scoring_settings": RULES}
        import production_collect as pc
        r = pc.collect(league=nova, pool=POOL, fetch=src, origin="cli")
        self.assertEqual(r["errors"], [])
        self.assertEqual(r["weeks_written"], [1, 2, 3])
        self.assertTrue(any(u.endswith("/league/L1") for u in src.urls))


class TestFalhas(_OrmBase):
    def _sem_completo(self):
        from models import ProductionWeekStatus, PlayerWeekProduction
        self.assertEqual(ProductionWeekStatus.query.count(), 0)
        self.assertEqual(PlayerWeekProduction.query.count(), 0)

    def test_fonte_fora_do_ar(self):
        self.src.down = True
        r = self.collect()
        self.assertTrue(r["errors"])
        self._sem_completo()
        self.assertEqual(len(self.logs()), 1)
        self.assertIn("fora do ar", self.logs()[0].errors_json)

    def test_formato_alterado(self):
        for w in (1, 2, 3):
            self.src.week_override[w] = [{"player_id": "P1"}]
        r = self.collect()
        self.assertEqual(len(r["errors"]), 3)
        self._sem_completo()
        self.assertEqual(len(self.logs()), 1)

    def test_resposta_parcial(self):
        for w in (1, 2, 3):
            self.src.week_override[w] = {f"P{i}": _stats(i, w) for i in range(120)}
        r = self.collect()
        self.assertEqual(len(r["errors"]), 3)
        self.assertIn("mínimo 400", r["errors"][0])
        self._sem_completo()

    def test_resposta_encolhida_mantem_versao_gravada(self):
        self.load_all()
        from models import ProductionWeekStatus, PlayerWeekProduction
        h = ProductionWeekStatus.query.filter_by(week=13).one().content_hash
        self.src.week_override[13] = {f"P{i}": _stats(i, 13, 1) for i in range(401)}
        r = self.collect()
        self.assertEqual(r["weeks_written"], [])
        self.assertTrue(any("semana 13" in e and "90%" in e for e in r["errors"]))
        st = ProductionWeekStatus.query.filter_by(week=13).one()
        self.assertEqual((st.content_hash, st.revision), (h, 1))
        self.assertEqual(PlayerWeekProduction.query.filter_by(week=13).count(), N_PLAYERS)

    def test_regras_ausentes(self):
        self.src.rules = {}
        r = self.collect()
        self.assertTrue(any("scoring_settings" in e for e in r["errors"]))
        self._sem_completo()
        self.assertEqual(len(self.logs()), 1)

    def test_excecao_inesperada_nao_escapa(self):
        import production_collect as pc
        with mock.patch.object(pc, "build_week", side_effect=RuntimeError("boom")):
            r = self.collect()
        self.assertTrue(any("RuntimeError" in e for e in r["errors"]))
        self._sem_completo()


class TestEndpointStatus(_OrmBase):
    def _login(self, admin):
        from models import db, User
        u = User(email=f"{'a' if admin else 'u'}@x.com", is_admin=admin)
        db.session.add(u)
        db.session.commit()
        with self.client.session_transaction() as s:
            s["_user_id"] = str(u.id)
            s["_fresh"] = True

    def test_exige_admin(self):
        from flask import g
        self.assertEqual(self.client.get("/api/admin/production_status").status_code, 401)
        if hasattr(g, "_login_user"):
            del g._login_user
        self._login(False)
        self.assertEqual(self.client.get("/api/admin/production_status").status_code, 403)

    def test_so_le_e_sem_rede(self):
        self.load_all()
        self._login(True)
        antes = self.dump()
        with mock.patch("requests.get", side_effect=AssertionError("rede no status")):
            r = self.client.get("/api/admin/production_status")
        self.assertEqual(r.status_code, 200)
        d = r.get_json()
        self.assertEqual(d["season"], 2026)
        self.assertEqual(d["last_closed_week"], 13)
        self.assertEqual(d["complete_weeks"], list(range(1, 14)))
        self.assertEqual(d["missing_weeks"], [])
        self.assertTrue(d["load_complete"])
        self.assertEqual(len(d["weeks"]), 13)
        self.assertTrue(d["log"])
        self.assertEqual(self.dump(), antes)

    def test_carga_incompleta(self):
        self.collect()
        import production_collect as pc
        d = pc.status()
        self.assertFalse(d["load_complete"])
        self.assertEqual(d["missing_weeks"], list(range(4, 14)))


class TestPassoDoSync(_OrmBase):
    def _fake_get(self, url, timeout=15):
        if url.endswith("/league/1316547584378048512"):
            return self.src.league() | {"league_id": "1316547584378048512"}
        if url.endswith("/users"):
            return [{"user_id": "o1", "display_name": "dono", "metadata": {"team_name": "Time 1"}}]
        if url.endswith("/rosters"):
            return [{"roster_id": 1, "owner_id": "o1", "players": [], "reserve": []}]
        if url.endswith("/traded_picks"):
            return []
        if "/transactions/" in url:
            return []
        return None

    def _run_sync(self, env):
        import sync_sleeper
        with mock.patch.dict(os.environ, env, clear=False), \
             mock.patch.object(sync_sleeper, "_get", side_effect=self._fake_get), \
             mock.patch.object(sync_sleeper, "_load_players_db", return_value=POOL), \
             mock.patch("production_collect.fetch_json", side_effect=self.src), \
             mock.patch("production_collect.collect", wraps=None) as col:
            col.return_value = {}
            out = sync_sleeper.run_sync()
        return out, col

    def test_desligado_sem_a_variavel(self):
        os.environ.pop("COLETA_PRODUCAO", None)
        out, col = self._run_sync({})
        col.assert_not_called()

    def test_ligado_chama_depois_do_synclog_e_resultado_igual(self):
        os.environ.pop("COLETA_PRODUCAO", None)
        sem, _ = self._run_sync({})
        com, col = self._run_sync({"COLETA_PRODUCAO": "1"})
        col.assert_called_once()
        self.assertEqual(col.call_args.kwargs["pool"], POOL)
        self.assertEqual(col.call_args.kwargs["origin"], "sync")
        for d in (sem, com):
            d.pop("timestamp", None)
        self.assertEqual(sem, com)

    def test_coleta_real_no_sync_e_falha_nao_derruba(self):
        import sync_sleeper
        import production_collect as pc
        with mock.patch.dict(os.environ, {"COLETA_PRODUCAO": "1"}), \
             mock.patch.object(sync_sleeper, "_get", side_effect=self._fake_get), \
             mock.patch.object(sync_sleeper, "_load_players_db", return_value=POOL), \
             mock.patch.object(pc, "fetch_json", side_effect=self.src):
            # a liga do sync é usada; estado e semanas vêm da fonte simulada
            out = sync_sleeper.run_sync()
        self.assertNotIn("production", out)
        from models import ProductionWeekStatus
        self.assertEqual(ProductionWeekStatus.query.count(), 3)
        self.assertFalse(any(u.endswith("/league/L1") for u in self.src.urls))
        with mock.patch.dict(os.environ, {"COLETA_PRODUCAO": "1"}), \
             mock.patch.object(sync_sleeper, "_get", side_effect=self._fake_get), \
             mock.patch.object(sync_sleeper, "_load_players_db", return_value=POOL), \
             mock.patch.object(pc, "collect", side_effect=RuntimeError("boom")):
            out2 = sync_sleeper.run_sync()
        self.assertEqual(out2["errors"], [])

    def test_freeze_cobre_a_coleta(self):
        import sync_sleeper
        from models import set_config
        set_config("sync_frozen", "true")
        self.forbidden.clear()   # a escrita do AppConfig é do próprio teste
        with mock.patch.dict(os.environ, {"COLETA_PRODUCAO": "1"}), \
             mock.patch("production_collect.collect") as col:
            out = sync_sleeper.run_sync()
        self.assertTrue(out.get("frozen"))
        col.assert_not_called()


# ── Guardas estáticas ────────────────────────────────────────────────────────

class TestGuardas(unittest.TestCase):
    FORBIDDEN_NAMES = {"espn_ref_value", "EspnValueStore", "ESPNImportLog", "ESPNValue",
                       "RookieEspnValue", "set_espn_value", "AppConfig", "set_config",
                       "Player", "espn_value_store", "espn_import_log", "app_config"}

    def _names(self, path):
        tree = ast.parse((ROOT / path).read_text(encoding="utf-8"))
        out = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Name):
                out.add(n.id)
            elif isinstance(n, ast.Attribute):
                out.add(n.attr)
            elif isinstance(n, ast.alias):
                out.add(n.name)
            elif isinstance(n, ast.Constant) and isinstance(n.value, str):
                out.update(w for w in self.FORBIDDEN_NAMES if w in n.value.split())
        return out

    def test_modulos_novos_nao_tocam_valor_espn_nem_config(self):
        for f in ("production_collect.py", "league_scoring.py", "tools/production_collect.py"):
            with self.subTest(arquivo=f):
                self.assertEqual(self._names(f) & self.FORBIDDEN_NAMES, set())

    def test_scoring_settings_so_no_league_scoring(self):
        achados = []
        for p in ROOT.rglob("*.py"):
            rel = p.relative_to(ROOT).as_posix()
            if rel.endswith("_test.py") or rel == "league_scoring.py" or "/." in "/" + rel:
                continue
            if "scoring_settings" in p.read_text(encoding="utf-8", errors="ignore"):
                achados.append(rel)
        self.assertEqual(achados, [])

    def test_score_definido_so_no_league_scoring(self):
        achados = []
        for p in ROOT.rglob("*.py"):
            rel = p.relative_to(ROOT).as_posix()
            if rel.endswith("_test.py") or "/." in "/" + rel:
                continue
            tree = ast.parse(p.read_text(encoding="utf-8-sig", errors="ignore"))
            for n in ast.walk(tree):
                if isinstance(n, ast.FunctionDef) and n.name in ("score", "rules_hash") \
                        and rel != "league_scoring.py":
                    achados.append(f"{rel}:{n.name}")
        self.assertEqual(achados, [])


class TestSchemaRepetivel(unittest.TestCase):
    def test_create_all_duas_vezes(self):
        from flask import Flask
        from models import db
        d = tempfile.mkdtemp()
        path = os.path.join(d, "s.db")

        def boot():
            app = Flask(__name__)
            app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + path.replace("\\", "/")
            app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
            db.init_app(app)
            with app.app_context():
                db.create_all()
                db.session.remove()
                db.engine.dispose()
            c = sqlite3.connect(path)
            try:
                return c.execute("SELECT type, name, sql FROM sqlite_master ORDER BY name").fetchall()
            finally:
                c.close()
        um = boot()
        self.assertTrue(any(r[1] == "player_week_production" for r in um))
        self.assertEqual(boot(), um)


if __name__ == "__main__":
    unittest.main(verbosity=1)

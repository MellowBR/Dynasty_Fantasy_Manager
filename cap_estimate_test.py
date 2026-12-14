# -*- coding: utf-8 -*-
"""
cap_estimate_test.py — C3 fatia 2 (MAN-C3-F2B): estimador da tabela ESPN do ano seguinte e
do cap hit. Sem rede; ORM em memória.

O que se prova:
  * método (decisão 2 / D1-D2): produção por jogo com mínimo de 4 jogos, quem fica abaixo
    sai do ranking e fica no piso, desempate por sleeper_id, colocação além da curva = 0,
    K e DEF pelo mesmo método;
  * cadeia: piso = cadeia com ESPN zero, estimativa ≥ piso, gatilho numérico pela função
    canônica e "inalcançável";
  * disponibilidade (≥ 13 semanas contínuas), identidade pelos insumos, execução nova sem
    apagar a anterior;
  * isolamento: escrita só em cap_estimate_runs; nenhuma regra de salário no módulo;
    rollover simulado, gate de ESPN definitiva e temporada-alvo iguais com e sem execuções;
  * passo do sync: retorno idêntico com e sem o estimador; falha do estimador não derruba;
  * endpoint: exige admin, só lê, sem rede; create_all repetido;
  * REFERÊNCIA LOCAL (SKIP explícito sem os arquivos): reproduz a medição F1B de 2025 —
    233 acertos, 9 altas perdidas, 15 alarmes falsos, 13 valores errados nos 270 contratos
    e os seis jogadores nominais.
"""
import ast
import csv
import hashlib
import json
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent


# ── Núcleo puro ──────────────────────────────────────────────────────────────

class TestMetodo(unittest.TestCase):
    def setUp(self):
        import cap_estimator as ce
        self.ce = ce
        self.curve = ce.build_curve([
            ("WR", 60, 50, "a"), ("WR", 30, 25, "b"), ("WR", 12, 10, "c"),
            ("K", 1, 0, "k1"), ("DEF", 1, 0, "d1")])

    def test_curva_ordenada(self):
        self.assertEqual(self.curve["WR"], [(60.0, 50.0), (30.0, 25.0), (12.0, 10.0)])

    def test_ranking_por_jogo_minimo_e_desempate(self):
        prod = {"w1": ("WR", 100.0, 10),      # 10/jogo
                "w2": ("WR", 90.0, 6),        # 15/jogo → 1º
                "w3": ("WR", 300.0, 3),       # 3 jogos → fora (piso)
                "w4": ("WR", 50.0, 5),        # 10/jogo, empata com w1 → desempate por sid
                "w5": ("WR", 20.0, 10),       # 4º → além da curva = 0
                "w6": ("WR", 0.0, 8)}         # pontos 0 → fora
        v = self.ce.rank_values(prod, self.curve)
        self.assertEqual(v["w2"]["adj"], 60.0)
        self.assertEqual((v["w1"]["rank"], v["w4"]["rank"]), (2, 3))
        self.assertEqual(v["w1"]["raw"], 25.0)
        self.assertEqual(v["w5"]["adj"], 0.0)
        self.assertNotIn("w3", v)
        self.assertNotIn("w6", v)

    def test_k_e_def_pelo_mesmo_metodo(self):
        v = self.ce.rank_values({"k": ("K", 80.0, 8), "d": ("DEF", 90.0, 9)}, self.curve)
        self.assertEqual((v["k"]["adj"], v["d"]["adj"]), (1.0, 1.0))


def _c(**kw):
    base = {"player_id": 1, "sleeper_player_id": "s1", "name": "X", "team_id": 1,
            "team": "T", "position": "WR", "salary": 10.0, "contract_year": 2,
            "acquisition_type": "auction_draft"}
    base.update(kw)
    return base


class TestCadeia(unittest.TestCase):
    def setUp(self):
        import cap_estimator as ce
        self.ce = ce
        self.curve = ce.build_curve([("WR", 67, 56, "a"), ("WR", 40, 33, "b")])

    def _est(self, c, adj, prod=None):
        vals = {c["sleeper_player_id"]: {"position": "WR", "rank": 1, "ppg": 1.0,
                                         "adj": adj, "raw": None}} if adj is not None else {}
        return self.ce.estimate_contracts([c], vals, prod or {}, self.curve, 2027, {})[0]

    def test_piso_e_a_cadeia_com_espn_zero(self):
        from contract_horizon import player_horizon
        c = _c(salary=10, contract_year=2)
        r = self._est(c, 40.0)
        stub = SimpleNamespace(salary=10.0, contract_year=2, acquisition_type="auction_draft",
                               espn_ref_value=None)
        self.assertEqual(r["piso"], player_horizon(stub, [(2027, 0.0)])[0]["hipotese"])
        self.assertEqual((r["piso"], r["estimate"], r["trigger"]), (10, 20, True))

    def test_gatilho_numerico_pela_funcao_canonica(self):
        self.assertEqual(self._est(_c(salary=10), 0.0)["trigger_adj"], 22)    # floor(0,5×22)=11
        w = self._est(_c(salary=1, contract_year=1, acquisition_type="free_agent"), 0.0)
        self.assertEqual(w["trigger_adj"], 3)                                  # floor(0,8×3)=2

    def test_gatilho_inalcancavel(self):
        r = self._est(_c(salary=42, contract_year=1), 67.0)
        self.assertEqual((r["estimate"], r["trigger"], r["trigger_adj"], r["trigger_unreachable"]),
                         (42, False, None, True))

    def test_sem_ranking_fica_no_piso(self):
        r = self._est(_c(salary=7), None, prod={"s1": ("WR", 30.0, 3)})
        self.assertEqual((r["ranked"], r["estimate"], r["piso"], r["games"]), (False, 7, 7, 3))

    def test_estimativa_nunca_abaixo_do_piso(self):
        for adj in range(0, 70, 3):
            for acq, yr, sal in (("auction_draft", 1, 5), ("free_agent", 1, 1),
                                 ("rookie_draft", 2, 9), ("waiver", 3, 2)):
                r = self._est(_c(salary=sal, contract_year=yr, acquisition_type=acq), float(adj))
                self.assertGreaterEqual(r["estimate"], r["piso"])

    def test_aviso_de_rookie(self):
        c = _c()
        r = self.ce.estimate_contracts([c], {}, {}, self.curve, 2027, {"s1": 0})[0]
        self.assertTrue(r["warnings"]["rookie_current_season"])
        r = self.ce.estimate_contracts([c], {}, {}, self.curve, 2027, {})[0]
        self.assertIsNone(r["warnings"]["rookie_current_season"])


# ── ORM em memória ───────────────────────────────────────────────────────────

FORBIDDEN_MODELS = ("Player", "EspnValueStore", "ESPNImportLog", "AppConfig", "ESPNValue",
                    "RookieEspnValue", "PlayerWeekProduction", "ProductionWeekStatus",
                    "ScoringRules", "ProductionCollectLog", "SalaryHistory", "Team")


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
        from models import db
        if hasattr(g, "_login_user"):
            del g._login_user
        db.session.remove()
        db.drop_all()
        db.create_all()
        self._seed()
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
        self.assertEqual(self.forbidden, [], "escrita fora de cap_estimate_runs")

    def _seed(self, weeks=13):
        from models import (db, AppConfig, Team, Player, EspnValueStore, PlayerWeekProduction,
                            ProductionWeekStatus, ScoringRules)
        db.session.add(AppConfig(key="current_season", value="2026"))
        t1, t2 = Team(name="Time A"), Team(name="Time B")
        db.session.add_all([t1, t2])
        db.session.flush()
        sr = ScoringRules(league_id="L", season=2026, rules_json="{}", rules_hash="h")
        db.session.add(sr)
        db.session.flush()
        self.rules_id = sr.id
        spec = [("p1", "WR", t1, 10.0, 2, "auction_draft", 20.0),
                ("p2", "WR", t1, 42.0, 1, "auction_draft", 15.0),
                ("p3", "RB", t2, 1.0, 1, "free_agent", 12.0),
                ("p4", "WR", t2, 3.0, 3, "rookie_draft", 2.0),
                ("p5", "RB", None, 5.0, 2, "auction_draft", 30.0)]   # sem time: fora
        for sid, pos, team, sal, yr, acq, _ in spec:
            db.session.add(Player(name=sid.upper(), position=pos, team_id=team.id if team else None,
                                  salary=sal, contract_year=yr, acquisition_type=acq,
                                  sleeper_player_id=sid, espn_ref_value=None, is_dropped=False))
        db.session.add(Player(name="ROOK", position="RB", team_id=None, salary=1, contract_year=1,
                              acquisition_type="rookie_draft", sleeper_player_id="r1",
                              espn_ref_value=54.0, is_dropped=False))
        for sid, adj, raw in (("p1", 67, 56), ("p2", 40, 33), ("p3", 30, 25), ("p4", 12, 10)):
            db.session.add(EspnValueStore(sleeper_player_id=sid, season=2026, espn_raw=raw,
                                          espn_adjusted=adj))
        db.session.commit()
        self.spec = spec
        for w in range(1, weeks + 1):
            self._add_week(w)

    def _add_week(self, w, bump=0.0):
        from models import db, PlayerWeekProduction, ProductionWeekStatus
        for sid, pos, _t, _s, _y, _a, ppg in self.spec:
            db.session.add(PlayerWeekProduction(season=2026, week=w, sleeper_player_id=sid,
                                                position=pos, points=ppg + bump, games=1,
                                                stats_json="{}", scoring_rules_id=self.rules_id))
        db.session.add(ProductionWeekStatus(season=2026, week=w, n_rows=len(self.spec),
                                            content_hash=f"h{w}-{bump}", revision=1,
                                            scoring_rules_id=self.rules_id))
        db.session.commit()

    def runs(self):
        from models import CapEstimateRun
        return CapEstimateRun.query.order_by(CapEstimateRun.id).all()


class TestExecucoes(_OrmBase):
    POOL = {"p1": {"years_exp": 3}, "p3": {"years_exp": 0}}

    def test_executa_e_congela(self):
        import cap_estimate
        r = cap_estimate.run_estimate(pool=self.POOL)
        self.assertTrue(r["written"])
        run = self.runs()[0]
        p = json.loads(run.payload_json)
        by = {c["sleeper_player_id"]: c for c in p["contracts"]}
        self.assertEqual(set(by), {"p1", "p2", "p3", "p4"})
        # p5 (20/jogo) é o 1º RB: leva os 54 do rookie, que só existe no espn_ref_value (C2)
        self.assertEqual(p["values"]["p5"][2], 54.0)
        self.assertEqual(by["p3"]["est_adj"], 30.0)
        self.assertEqual(by["p1"]["est_adj"], 67.0)
        self.assertEqual(by["p2"]["estimate"], 42)
        self.assertTrue(by["p2"]["trigger_unreachable"])
        self.assertTrue(by["p3"]["warnings"]["rookie_current_season"])
        self.assertEqual(by["p1"]["games"], 13)
        self.assertEqual(json.loads(run.weeks_json)[-1][0], 13)
        self.assertEqual(run.target_season, 2027)
        for c in p["contracts"]:
            self.assertGreaterEqual(c["estimate"], c["piso"])
            self.assertGreaterEqual(c["estimate"], c["salary"])

    def test_mesmos_insumos_mesmo_id_nada_gravado(self):
        import cap_estimate
        a = cap_estimate.run_estimate(pool=self.POOL)
        b = cap_estimate.run_estimate(pool=self.POOL)
        self.assertEqual(a["run_id"], b["run_id"])
        self.assertFalse(b["written"])
        self.assertEqual(len(self.runs()), 1)

    def test_semana_nova_e_contrato_alterado_geram_execucao_nova(self):
        import cap_estimate
        from models import db, Player
        a = cap_estimate.run_estimate(pool=self.POOL)
        self._add_week(14)
        b = cap_estimate.run_estimate(pool=self.POOL)
        self.assertNotEqual(a["run_id"], b["run_id"])
        Player.query.filter_by(sleeper_player_id="p4").one().salary = 4.0
        db.session.commit()
        self.forbidden.clear()   # a escrita do Player é do próprio teste
        c = cap_estimate.run_estimate(pool=self.POOL)
        self.assertTrue(c["written"])
        # Retenção R1 (MAN-C3-F2C): a execução `b` (mesmo conjunto de semanas 1–14) é
        # substituída por `c`; a de 1–13 (`a`) é de outro conjunto e fica.
        self.assertEqual(c["pruned"], 1)
        self.assertEqual([r.run_id for r in self.runs()], [a["run_id"], c["run_id"]])

    def test_indisponivel_com_menos_de_13_semanas(self):
        import cap_estimate
        from models import db, PlayerWeekProduction, ProductionWeekStatus
        ProductionWeekStatus.query.filter_by(week=13).delete()
        PlayerWeekProduction.query.filter_by(week=13).delete()
        db.session.commit()
        self.forbidden.clear()
        r = cap_estimate.run_estimate(pool=self.POOL)
        self.assertFalse(r["available"])
        self.assertIn("12 semana", r["reason"])
        self.assertEqual(self.runs(), [])

    def test_buraco_nas_semanas_e_indisponivel(self):
        import cap_estimate
        from models import db, ProductionWeekStatus
        ProductionWeekStatus.query.filter_by(week=5).delete()
        db.session.commit()
        self.forbidden.clear()
        self.assertFalse(cap_estimate.run_estimate(pool=self.POOL)["available"])

    def test_nada_muda_no_rollover_gate_e_temporada_alvo(self):
        import cap_estimate
        from models import Player, espn_final_import, planning_target_season
        from salary_engine import apply_season_rollover

        def estado():
            return ([apply_season_rollover(p) for p in Player.query.order_by(Player.id)],
                    espn_final_import(2027), planning_target_season())
        antes = estado()
        cap_estimate.run_estimate(pool=self.POOL)
        self._add_week(14)
        self.forbidden.clear()   # a semana nova é escrita pelo próprio teste
        cap_estimate.run_estimate(pool=self.POOL)
        self.assertEqual(len(self.runs()), 2)
        self.assertEqual(estado(), antes)


class TestEndpoint(_OrmBase):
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
        self.assertEqual(self.client.get("/api/admin/cap_estimate").status_code, 401)
        if hasattr(g, "_login_user"):
            del g._login_user
        self._login(False)
        self.assertEqual(self.client.get("/api/admin/cap_estimate").status_code, 403)

    def test_so_le_sem_rede(self):
        import cap_estimate
        self._login(True)
        r = self.client.get("/api/admin/cap_estimate").get_json()
        self.assertFalse(r["available"])
        self.assertEqual(r["reason"], "nenhuma execução guardada")
        self.assertEqual(self.runs(), [])
        cap_estimate.run_estimate(pool={})
        with mock.patch("requests.get", side_effect=AssertionError("rede")):
            r = self.client.get("/api/admin/cap_estimate").get_json()
            r0 = self.client.get("/api/admin/cap_estimate?payload=0").get_json()
        self.assertTrue(r["available"])
        self.assertEqual(r["target_season"], 2027)
        self.assertEqual(len(r["payload"]["contracts"]), 4)
        self.assertNotIn("payload", r0)
        self.assertEqual(len(self.runs()), 1)


class TestPassoDoSync(_OrmBase):
    def _fake_get(self, url, timeout=15):
        if url.endswith("/league/1316547584378048512"):
            return {"league_id": "1316547584378048512", "season": "2026",
                    "settings": {"last_scored_leg": 13}, "scoring_settings": {"rec": 1.0}}
        if url.endswith("/users"):
            return [{"user_id": "o1", "display_name": "dono", "metadata": {"team_name": "Time A"}}]
        if url.endswith("/rosters"):
            return [{"roster_id": 1, "owner_id": "o1", "players": [], "reserve": []}]
        if url.endswith("/traded_picks") or "/transactions/" in url:
            return []
        return None

    def _sync(self, **patches):
        import sync_sleeper
        with mock.patch.dict(os.environ, {"COLETA_PRODUCAO": "1"}), \
             mock.patch.object(sync_sleeper, "_get", side_effect=self._fake_get), \
             mock.patch.object(sync_sleeper, "_load_players_db", return_value={}), \
             mock.patch("production_collect.collect", return_value={}):
            if "estimator" in patches:
                with mock.patch("cap_estimate.run_estimate", side_effect=patches["estimator"]) as m:
                    out = sync_sleeper.run_sync()
                return out, m
            return sync_sleeper.run_sync(), None

    def test_retorno_identico_com_e_sem_o_estimador(self):
        com, _ = self._sync()
        self.assertEqual(len(self.runs()), 1)          # o estimador rodou de verdade
        sem, m = self._sync(estimator=lambda **k: None)
        m.assert_called_once()
        for d in (com, sem):
            d.pop("timestamp", None)
        self.assertEqual(com, sem)
        self.forbidden.clear()   # o próprio sync escreve Team/Player; não é o estimador

    def test_falha_do_estimador_nao_derruba(self):
        out, m = self._sync(estimator=RuntimeError("boom"))
        m.assert_called_once()
        self.assertEqual(out["errors"], [])
        self.forbidden.clear()

    def test_desligado_sem_a_variavel(self):
        import sync_sleeper
        os.environ.pop("COLETA_PRODUCAO", None)
        with mock.patch("cap_estimate.run_estimate") as m:
            sync_sleeper._production_step({}, {})
        m.assert_not_called()


# ── Guardas estáticas ────────────────────────────────────────────────────────

class TestGuardas(unittest.TestCase):
    MODS = ("cap_estimator.py", "cap_estimate.py", "tools/cap_estimate.py")

    def _tree(self, f):
        return ast.parse((ROOT / f).read_text(encoding="utf-8-sig"))

    def test_sem_segunda_definicao_da_regra_de_salario(self):
        proibidos = {"valorization_rule", "waiver_year2_salary", "year1_salary",
                     "project_next_salary", "full_contract_table", "compute_salary_for_year",
                     "_floor", "_WAIVER_TYPES", "CONTRACT_LENGTH"}
        for f in self.MODS:
            t = self._tree(f)
            with self.subTest(arquivo=f):
                nomes = {n.id for n in ast.walk(t) if isinstance(n, ast.Name)} | \
                        {n.attr for n in ast.walk(t) if isinstance(n, ast.Attribute)} | \
                        {a.name for n in ast.walk(t) if isinstance(n, ast.ImportFrom) for a in n.names}
                self.assertEqual(nomes & proibidos, set())
                consts = {n.value for n in ast.walk(t) if isinstance(n, ast.Constant)
                          and isinstance(n.value, float)}
                self.assertEqual(consts & {0.5, 0.8, 1.2}, set())
                mods = {n.module for n in ast.walk(t) if isinstance(n, ast.ImportFrom)}
                self.assertNotIn("salary_engine", mods)

    def test_sem_escrita_fora_da_tabela_propria(self):
        proibidas = {"set_espn_value", "set_config", "upsert_rookie_espn", "record_acquisition",
                     "correct_player_salary", "clear_rookie_espn_store"}
        for f in self.MODS:
            t = self._tree(f)
            with self.subTest(arquivo=f):
                chamadas = {(n.func.attr if isinstance(n.func, ast.Attribute) else
                             getattr(n.func, "id", None))
                            for n in ast.walk(t) if isinstance(n, ast.Call)}
                self.assertEqual(chamadas & proibidas, set())
                atribs = [n.attr for n in ast.walk(t) if isinstance(n, ast.Attribute)
                          and isinstance(n.ctx, ast.Store)]
                self.assertEqual(atribs, [])
                for n in ast.walk(t):
                    if isinstance(n, ast.Call) and getattr(n.func, "attr", None) == "add":
                        alvo = n.args[0] if n.args else None
                        nome = getattr(getattr(alvo, "func", None), "id", None)
                        self.assertIn(nome, (None, "CapEstimateRun"))

    def test_ordenacao_e_colocacao_so_no_estimador(self):
        achados = []
        for p in ROOT.rglob("*.py"):
            rel = p.relative_to(ROOT).as_posix()
            if rel.endswith("_test.py") or rel == "cap_estimator.py" or "/." in "/" + rel:
                continue
            t = ast.parse(p.read_text(encoding="utf-8-sig", errors="ignore"))
            for n in ast.walk(t):
                if isinstance(n, ast.FunctionDef) and n.name in ("rank_values", "build_curve",
                                                                  "per_game", "trigger_value"):
                    achados.append(f"{rel}:{n.name}")
        self.assertEqual(achados, [])


class TestSchemaRepetivel(unittest.TestCase):
    def test_create_all_duas_vezes(self):
        from flask import Flask
        from models import db
        path = os.path.join(tempfile.mkdtemp(), "s.db")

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
        self.assertTrue(any(r[1] == "cap_estimate_runs" for r in um))
        self.assertEqual(boot(), um)


# ── Referência local (medição F1B, 2025 → 2026) ──────────────────────────────

PDF_2025 = Path(r"C:/Users/Erico Mello/Fantasy/sleeper/NFL25_CS_PPR300.pdf")
PDF_2025_MD5 = "ba0a6df460ba7915a0dba005421ffbbb"
CSV_2025 = ROOT / "data" / "dynasty_rosters_clean.csv"
FIX_2025 = ROOT / "cap_estimate_fixtures_2025.json"
SEIS = {"Cam Skattebo": (36, 21), "Jaxon Smith-Njigba": (55, 33), "James Cook": (46, 27),
        "Rashee Rice": (51, 30), "Emeka Egbuka": (7, 4), "Quinshon Judkins": (4, 2)}


class TestReferenciaLocal2025(unittest.TestCase):
    """Lê material fora do repositório (tabela ESPN 2025 e contratos de 2025). Sem os
    arquivos, o teste é SKIP com o motivo — nunca "passou"."""

    def setUp(self):
        faltam = [str(p) for p in (PDF_2025, CSV_2025, ROOT / "dynasty.db") if not p.is_file()]
        if faltam:
            self.skipTest(f"referência local indisponível: faltam {faltam}")
        if hashlib.md5(PDF_2025.read_bytes()).hexdigest() != PDF_2025_MD5:
            self.skipTest(f"PDF de 2025 com md5 diferente do da medição ({PDF_2025_MD5})")

    def test_reproduz_a_medicao_f1b(self):
        import cap_estimator as ce
        from espn_pdf_parser import parse_pdf_bytes, _norm
        from salary_engine import apply_season_rollover
        prod = {s: (v[0], v[1], v[2]) for s, v in
                json.loads(FIX_2025.read_text(encoding="utf-8"))["production"].items()}
        rows = parse_pdf_bytes(PDF_2025.read_bytes())
        curve = ce.build_curve([("DEF" if r["position"] == "DST" else r["position"],
                                 r["espn_adjusted"], r["espn_raw"], r["name"]) for r in rows])
        values = ce.rank_values(prod, curve)
        con = sqlite3.connect(f"file:{(ROOT / 'dynasty.db').as_posix()}?mode=ro", uri=True)
        t26, by_name = {}, {}
        for sid, adj, n in con.execute(
                "select s.sleeper_player_id, s.espn_adjusted, p.name from espn_value_store s "
                "left join players p on p.sleeper_player_id = s.sleeper_player_id "
                "where s.season = 2026 and s.espn_raw is not null"):
            t26[sid] = adj
            if n:
                by_name[_norm(n)] = sid
        con.close()
        contracts, reais = [], []
        for r in csv.DictReader(CSV_2025.open(encoding="utf-8")):
            n = _norm(r["name"])
            if n not in by_name or not r["contract_year_2025"]:
                continue
            c = {"player_id": len(contracts), "sleeper_player_id": by_name[n], "name": r["name"],
                 "team_id": r["team"], "team": r["team"], "position": None,
                 "salary": float(r["salary_2025"] or 1),
                 "contract_year": int(float(r["contract_year_2025"])),
                 "acquisition_type": r["acquisition_type"]}
            stub = SimpleNamespace(salary=c["salary"], contract_year=c["contract_year"],
                                   acquisition_type=c["acquisition_type"], espn_ref_value=None)
            reais.append(apply_season_rollover(stub, new_espn_adj=t26[c["sleeper_player_id"]])[0])
            contracts.append(c)
        est = ce.estimate_contracts(contracts, values, prod, curve, 2026, {})
        n = {"acerta": 0, "perdida": 0, "falso": 0, "valor_errado": 0}
        for c, e, real in zip(contracts, est, reais):
            s, sal = e["estimate"], int(c["salary"])
            n["acerta"] += s == real
            if real > sal and not s > sal:
                n["perdida"] += 1
            elif s > sal and not real > sal:
                n["falso"] += 1
            elif real > sal and s > sal and s != real:
                n["valor_errado"] += 1
        self.assertEqual(len(contracts), 270)
        self.assertEqual(n, {"acerta": 233, "perdida": 9, "falso": 15, "valor_errado": 13})
        by = {e["name"]: e for e in est}
        for nome, (bruto, cap) in SEIS.items():
            with self.subTest(jogador=nome):
                self.assertEqual((by[nome]["est_raw_slot"], by[nome]["estimate"]), (bruto, cap))


if __name__ == "__main__":
    unittest.main(verbosity=1)

# -*- coding: utf-8 -*-
"""
planning_target_test.py — season-alvo do planejador de elenco (fonte única desde o UX23).

Regra do C2 fase 1 (MAN-C2-F2B, decisão D1 do owner, 14/12/2026), pelo FATO:
  existe import ESPN de current+1 (provisório ou final) → current+1 (modo projetado);
  senão → current (modo corrente, fotografia com os salários gravados).
Nenhuma flag de ciclo é lida (`rollover_done`/`auction_done` nunca voltam a "false") e a
evidência de leilão do UX23 saiu. Um caso por ramo abaixo.

Guardas estáticas (molde OFF26-29): os sítios do projector NÃO podem voltar a derivar
`get_current_season() + 1` inline — nem a rota, nem o template.
"""

import ast
import unittest


class _Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from flask import Flask
        from models import db
        cls.app = Flask(__name__)
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["LOGIN_DISABLED"] = True
        cls.app.config["TESTING"] = True
        db.init_app(cls.app)
        cls.ctx = cls.app.app_context()
        cls.ctx.push()
        db.create_all()

    @classmethod
    def tearDownClass(cls):
        from models import db
        db.session.remove()
        db.drop_all()
        cls.ctx.pop()

    def setUp(self):
        from models import db
        db.session.remove()
        db.drop_all()
        db.create_all()

    def _fa_logs(self, n, season=2026, entry_type="fa_auction"):
        from models import db, AuctionLog
        for i in range(n):
            db.session.add(AuctionLog(season=season, team_id=1, player_name=f"P{i}",
                                      team_name="T", entry_type=entry_type, value_paid=1))
        db.session.commit()


class TestRegraPeloFato(_Base):
    """Um caso por ramo da regra D1."""

    def setUp(self):
        super().setUp()
        from models import db, set_config
        set_config("current_season", "2026")
        db.session.commit()

    def _import(self, season, status, dia):
        from datetime import datetime
        from models import db, ESPNImportLog
        db.session.add(ESPNImportLog(season=season, status=status,
                                     imported_at=datetime(2026, 6, dia)))
        db.session.commit()

    def test_sem_import_do_ano_seguinte_mira_a_corrente(self):
        from models import planning_target_season
        self._import(2026, "final", 1)   # o estado de 14/12/2026: só a tabela corrente
        self.assertEqual(planning_target_season(), 2026)

    def test_import_provisorio_do_ano_seguinte_mira_o_ano_seguinte(self):
        from models import planning_target_season
        self._import(2027, "provisional", 8)
        self.assertEqual(planning_target_season(), 2027)

    def test_import_final_do_ano_seguinte_mira_o_ano_seguinte(self):
        from models import planning_target_season
        self._import(2027, "final", 9)
        self.assertEqual(planning_target_season(), 2027)

    def test_qualquer_status_do_mais_recente_vale(self):
        from models import planning_target_season
        self._import(2027, "final", 9)
        self._import(2027, "provisional", 10)
        self.assertEqual(planning_target_season(), 2027)

    def test_import_da_corrente_ou_de_dois_anos_a_frente_nao_vira_a_chave(self):
        from models import planning_target_season
        self._import(2026, "final", 1)
        self._import(2028, "provisional", 2)
        self.assertEqual(planning_target_season(), 2026)

    def test_flags_de_ciclo_e_leilao_nao_pesam(self):
        """As flags que nunca são reiniciadas e a evidência de leilão do UX23 não são
        lidas: o estado de dezembro (rollover feito, leilão importado) fica na corrente."""
        from models import db, set_config, planning_target_season
        import models
        set_config("rollover_done", "true")
        set_config("auction_done", "true")
        db.session.commit()
        self._fa_logs(54)
        self.assertEqual(planning_target_season(), 2026)
        self.assertFalse(hasattr(models, "AUCTION_EVIDENCE_MIN"),
                         "a constante do ramo 'depois do leilão' do UX23 voltou")

    def test_reinicia_sozinha_no_rollover(self):
        """O rollover avança `current_season`: a tabela que era do ano seguinte vira a
        corrente e o alvo volta à fotografia até o import do próximo ano."""
        from models import db, set_config, planning_target_season
        self._import(2027, "final", 9)
        self.assertEqual(planning_target_season(), 2027)
        set_config("current_season", "2027")
        db.session.commit()
        self.assertEqual(planning_target_season(), 2027)
        self._import(2028, "provisional", 20)
        self.assertEqual(planning_target_season(), 2028)


class TestEndpointMode(_Base):
    """O payload do GET carrega target_season/mode — o cliente não deriva nada."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        from routes.salary import salary_bp
        cls.app.register_blueprint(salary_bp)
        cls.client = cls.app.test_client()

    def test_payload_em_modo_corrente(self):
        from models import db, set_config, Team, Player
        set_config("current_season", "2026")
        set_config("rollover_done", "true")
        t = Team(name="Cangaceiros da Colina")
        db.session.add(t)
        db.session.flush()
        db.session.add(Player(name="X", position="QB", team_id=t.id, salary=10,
                              contract_year=1, acquisition_type="auction_draft"))
        db.session.commit()
        r = self.client.get("/api/cap_projector/Cangaceiros%20da%20Colina")
        self.assertEqual(r.status_code, 200)
        d = r.get_json()
        self.assertEqual((d["target_season"], d["mode"]), (2026, "corrente"))

    def test_payload_em_modo_projetado(self):
        from datetime import datetime
        from models import db, set_config, Team, ESPNImportLog
        set_config("current_season", "2025")
        db.session.add(ESPNImportLog(season=2026, status="provisional",
                                     imported_at=datetime(2026, 6, 8)))
        db.session.add(Team(name="mongoloides"))
        db.session.commit()
        r = self.client.get("/api/cap_projector/mongoloides")
        d = r.get_json()
        self.assertEqual((d["target_season"], d["mode"]), (2026, "projetado"))

    def test_board_de_rookies_usa_o_alvo_de_fase(self):
        from models import db, set_config, upsert_rookie_espn
        set_config("current_season", "2026")
        set_config("rollover_done", "true")
        upsert_rookie_espn(2026, "9901", "Rookie X", "RB", "DAL",
                           espn_raw=40.0, espn_adjusted=48.0, in_class=True)
        db.session.commit()
        d = self.client.get("/api/cap_projector/rookies").get_json()
        self.assertEqual(d["season"], 2026)
        self.assertEqual(len(d["rookies"]), 1,
                         "sem tabela do ano seguinte, o board lê a classe da season CORRENTE")


class TestGuardasEstaticas(unittest.TestCase):
    """⛔ `current+1` inline não pode voltar aos sítios do projector (F1: eram 6)."""

    PROJECTOR_FUNCS = {"cap_projector_page", "cap_projector_data",
                       "cap_projector_budget", "cap_projector_rookies",
                       "_planning_ctx"}

    def test_rotas_do_projector_sem_derivacao_inline(self):
        with open("routes/salary.py", encoding="utf-8") as f:
            tree = ast.parse(f.read())
        for fn in ast.walk(tree):
            if not (isinstance(fn, ast.FunctionDef) and fn.name in self.PROJECTOR_FUNCS):
                continue
            for node in ast.walk(fn):
                if (isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add)
                        and isinstance(node.left, ast.Call)
                        and isinstance(node.left.func, ast.Name)
                        and node.left.func.id == "get_current_season"):
                    self.fail(f"{fn.name}: derivação `get_current_season() + 1` inline "
                              f"voltou (linha {node.lineno}) — use planning_target_season()")

    def test_template_sem_derivacao_inline(self):
        with open("templates/cap_projector.html", encoding="utf-8") as f:
            src = f.read()
        self.assertNotIn("g_current_season + 1", src,
                         "o template deve receber target_season da rota")


if __name__ == "__main__":
    unittest.main(verbosity=2)

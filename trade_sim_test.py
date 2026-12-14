"""
trade_sim_test.py — simulação de troca no planejador de elenco (C2 fase 1, MAN-C2-F2C).

Decisões do owner protegidas aqui (14/12/2026):

- **D1:** quem chega vem de OUTRO time da liga; o `/budget` valida de novo e recusa, todas
  juntas e sem calcular nada: id inválido, inexistente, dropado (sem time = dropado),
  do próprio time, repetido, e saída que não seja do time exibido.
- **D2:** "sai na troca" é estado próprio, mas o efeito na folha é o do corte — mesma régua.
- **D3:** a linha de quem chega é montada pelo MESMO helper do GET (`_player_row`).
- **D4:** quem chega em IR conta como IR, na régua que a barra já usa, e entra na folha.
- **D5:** um link para `/trades` por time de origem.
- **UX15 (D1 = M1):** o link leva quem chega daquela origem (`player_b`); quem sai
  (`player_a`) só vai quando há UM time de origem — com mais de um, a resposta traz a nota.
- **UX15 (D3):** os avisos da barra vêm montados do servidor (`avisos`): estouro diz "Folha"
  no modo corrente e "Projeção" no projetado; budget insuficiente só com vaga a preencher.
- **Simulação pura:** nenhuma escrita no banco (evento `before_flush` + commit espionado +
  retrato das tabelas antes e depois) e nenhuma porta de aquisição chamada.
- **Sem réplica:** folha, vagas, roster e estouro saem das contas que o `/budget` já tinha
  (`compose_budget` → `draft_budget`; `over_cap` canônico).
"""

import json
import unittest
from unittest import mock

TEAM = "Cangaceiros da Colina"
URL = "/api/cap_projector/Cangaceiros%20da%20Colina"


class _Base(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        from flask import Flask
        from models import db
        from routes.salary import salary_bp
        cls.app = Flask(__name__)
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["LOGIN_DISABLED"] = True
        cls.app.config["TESTING"] = True
        db.init_app(cls.app)
        cls.app.register_blueprint(salary_bp)
        cls.ctx = cls.app.app_context()
        cls.ctx.push()
        db.create_all()
        cls.client = cls.app.test_client()

    @classmethod
    def tearDownClass(cls):
        from models import db
        db.session.remove()
        db.drop_all()
        cls.ctx.pop()

    def setUp(self):
        from models import db, Team, Player, set_config
        db.session.remove()
        db.drop_all()
        db.create_all()
        set_config("current_season", "2026")     # sem import de 2027 → modo corrente
        self.casa = Team(name=TEAM)
        self.pit = Team(name="Pitbull do Samba")
        self.rafa = Team(name="rafaelferreirap")
        self.espn = Team(name="ESPN FANTASY LEAGUE")
        db.session.add_all([self.casa, self.pit, self.rafa, self.espn])
        db.session.commit()

        def add(name, team, sal, yr=2, ir=False, dropped=False, espn=10.0):
            p = Player(name=name, position="WR", team_id=team.id, salary=sal,
                       contract_year=yr, espn_ref_value=espn, acquisition_type="auction_draft",
                       is_on_ir=ir, is_dropped=dropped)
            db.session.add(p)
            return p
        # elenco da casa: folha $129 em 4 jogadores (1 em IR)
        self.harrison = add("Marvin Harrison", self.casa, 42)
        self.outro = add("Outro Casa", self.casa, 50)
        self.terceiro = add("Terceiro Casa", self.casa, 30)
        self.ir_casa = add("IR Casa", self.casa, 7, ir=True)
        # outros times
        self.chase = add("Ja'Marr Chase", self.pit, 59, yr=3, espn=67.0)
        self.bijan = add("Bijan Robinson", self.rafa, 63)
        self.ajb = add("A.J. Brown", self.espn, 47, ir=True)
        self.dropado = add("Dropado Pit", self.pit, 5, dropped=True)
        db.session.commit()
        self.casa_ids = [self.harrison.id, self.outro.id, self.terceiro.id, self.ir_casa.id]

    def budget(self, status=200, **extra):
        body = {"kept_ids": self.casa_ids, "rookie_sids": [], "projected": False, **extra}
        r = self.client.post(URL + "/budget", data=json.dumps(body),
                             content_type="application/json")
        self.assertEqual(r.status_code, status, r.get_data(as_text=True))
        return r.get_json()


class TestEfeitoNaBarra(_Base):

    def test_base_sem_troca(self):
        d = self.budget()
        self.assertEqual((d["budget"]["keeper_salaries"], d["budget"]["raw_budget"]), (129, 71))
        self.assertEqual((d["roster"]["active"], d["roster"]["ir"]), (3, 1))
        for k in ("incoming", "out_ids", "trade_links"):
            self.assertNotIn(k, d)

    def test_chegada_soma_o_contrato_gravado(self):
        d = self.budget(incoming_ids=[self.chase.id])
        self.assertEqual(d["budget"]["keeper_salaries"], 129 + 59)
        self.assertEqual(d["budget"]["raw_budget"], 71 - 59)
        self.assertEqual((d["roster"]["active"], d["roster"]["ir"]), (4, 1))
        self.assertFalse(d["budget"]["over_cap"])

    def test_chegada_com_saida(self):
        d = self.budget(incoming_ids=[self.chase.id], out_ids=[self.harrison.id])
        self.assertEqual(d["budget"]["keeper_salaries"], 129 + 59 - 42)
        self.assertEqual(d["out_ids"], [self.harrison.id])
        self.assertEqual(d["roster"]["active"], 3)

    def test_saida_tem_o_efeito_do_corte(self):
        """D2: mesma régua — sair na troca e ser cortado dão a mesma barra."""
        saida = self.budget(out_ids=[self.harrison.id])
        corte = self.budget(kept_ids=[i for i in self.casa_ids if i != self.harrison.id])
        self.assertEqual(saida["budget"], corte["budget"])
        self.assertEqual(saida["roster"], corte["roster"])

    def test_remover_volta_ao_estado_original(self):
        base = self.budget()
        self.budget(incoming_ids=[self.chase.id])
        self.assertEqual(self.budget(incoming_ids=[]), base)

    def test_estouro_pelo_over_cap_canonico(self):
        d = self.budget(incoming_ids=[self.chase.id, self.bijan.id])
        self.assertEqual(d["budget"]["keeper_salaries"], 129 + 59 + 63)
        self.assertTrue(d["budget"]["over_cap"])

    def test_chegada_em_ir_conta_como_ir_e_entra_na_folha(self):
        d = self.budget(incoming_ids=[self.ajb.id])
        self.assertEqual(d["budget"]["keeper_salaries"], 129 + 47)
        self.assertEqual((d["roster"]["active"], d["roster"]["ir"]), (3, 2))
        linha = d["incoming"][0]
        self.assertTrue(linha["is_on_ir"])

    def test_modo_projetado_usa_o_salario_do_alvo(self):
        from salary_engine import project_next_salary
        from models import Player
        d = self.budget(incoming_ids=[self.chase.id], projected=True)
        esperado = sum(project_next_salary(p) for p in Player.query.filter(
            Player.id.in_(self.casa_ids + [self.chase.id])).all())
        self.assertEqual(d["budget"]["keeper_salaries"], esperado)

    def test_contas_sao_as_que_ja_existiam(self):
        """Sem réplica: o /budget continua passando tudo por `compose_budget`."""
        import routes.salary as rs
        with mock.patch.object(rs, "compose_budget", wraps=rs.compose_budget) as cb:
            self.budget(incoming_ids=[self.chase.id], out_ids=[self.harrison.id])
        nomes = sorted(p.name for p in cb.call_args.args[0])
        self.assertEqual(nomes, ["IR Casa", "Ja'Marr Chase", "Outro Casa", "Terceiro Casa"])


class TestRecusas(_Base):

    def test_cada_recusa(self):
        casos = {
            "do próprio time": {"incoming_ids": [self.outro.id]},
            "dropado (sem time)": {"incoming_ids": [self.dropado.id]},
            "inexistente": {"incoming_ids": [999999]},
            "id inválido": {"incoming_ids": ["abc"]},
            "não é do time exibido": {"out_ids": [self.chase.id]},
        }
        for motivo, body in casos.items():
            with self.subTest(motivo):
                d = self.budget(status=400, **body)
                self.assertEqual([r["motivo"] for r in d["recusas"]], [motivo])
                self.assertNotIn("budget", d)

    def test_repetido(self):
        d = self.budget(status=400, incoming_ids=[self.chase.id, self.chase.id])
        self.assertEqual([r["motivo"] for r in d["recusas"]], ["repetido"])

    def test_todas_as_recusas_juntas(self):
        d = self.budget(status=400, incoming_ids=[self.outro.id, self.dropado.id, self.chase.id],
                        out_ids=[self.bijan.id])
        self.assertEqual(sorted(r["motivo"] for r in d["recusas"]),
                         sorted(["do próprio time", "dropado (sem time)", "não é do time exibido"]))


class TestLinhasELinks(_Base):

    def test_linha_de_quem_chega_e_a_do_get(self):
        """D3: o mesmo helper monta o elenco do GET e as chegadas do /budget."""
        d = self.budget(incoming_ids=[self.chase.id])
        chegada = dict(d["incoming"][0])
        self.assertEqual((chegada.pop("origin_team"), chegada.pop("origin_team_id")),
                         ("Pitbull do Samba", self.pit.id))
        get = self.client.get("/api/cap_projector/Pitbull%20do%20Samba").get_json()
        linha_get = next(p for p in get["players"] if p["id"] == self.chase.id)
        self.assertEqual(chegada, linha_get)

    @staticmethod
    def _q(link):
        from urllib.parse import parse_qs, urlparse
        u = urlparse(link["url"])
        assert u.path == "/trades", u.path
        return parse_qs(u.query)

    def test_um_link_por_time_de_origem(self):
        d = self.budget(incoming_ids=[self.chase.id, self.bijan.id])
        self.assertEqual([l["team"] for l in d["trade_links"]],
                         ["Pitbull do Samba", "rafaelferreirap"])
        for l in d["trade_links"]:
            q = self._q(l)
            self.assertEqual((q["team_a"], q["team_b"]), ([TEAM], [l["team"]]))
        self.assertIsNone(d["trade_links_nota"])          # ninguém sai: nota irrelevante

    def test_uma_origem_leva_quem_chega_e_quem_sai(self):
        d = self.budget(incoming_ids=[self.chase.id], out_ids=[self.harrison.id])
        self.assertEqual(self._q(d["trade_links"][0]),
                         {"team_a": [TEAM], "team_b": ["Pitbull do Samba"],
                          "player_b": [str(self.chase.id)], "player_a": [str(self.harrison.id)]})
        self.assertIsNone(d["trade_links_nota"])

    def test_uma_origem_sem_saida(self):
        d = self.budget(incoming_ids=[self.chase.id])
        q = self._q(d["trade_links"][0])
        self.assertEqual(q["player_b"], [str(self.chase.id)])
        self.assertNotIn("player_a", q)

    def test_duas_origens_quem_sai_fica_fora_com_nota(self):
        from routes.salary import TRADE_LINKS_NOTA
        d = self.budget(incoming_ids=[self.chase.id, self.bijan.id], out_ids=[self.harrison.id])
        por_time = {l["team"]: self._q(l) for l in d["trade_links"]}
        self.assertEqual(por_time["Pitbull do Samba"]["player_b"], [str(self.chase.id)])
        self.assertEqual(por_time["rafaelferreirap"]["player_b"], [str(self.bijan.id)])
        for q in por_time.values():
            self.assertNotIn("player_a", q)
        self.assertEqual(d["trade_links_nota"], TRADE_LINKS_NOTA)


class TestAvisos(_Base):
    """UX15, pendências 1 e 2 do smoke do C2 (cross-ref UX18): avisos montados no servidor."""

    def _encher_casa(self, extra_salarios):
        """Completa o elenco da casa até 22 com os salários dados (lista de 18)."""
        from models import db, Player
        assert len(extra_salarios) == 18
        for i, sal in enumerate(extra_salarios):
            p = Player(name=f"Fill {i}", position="WR", team_id=self.casa.id, salary=sal,
                       contract_year=1, acquisition_type="auction_draft")
            db.session.add(p)
        db.session.commit()
        self.casa_ids = [p.id for p in Player.query.filter_by(team_id=self.casa.id).all()]

    def test_sem_avisos_na_base(self):
        self.assertEqual(self.budget()["avisos"], [])

    def test_estouro_com_zero_vagas_da_um_aviso_so(self):
        self._encher_casa([1] * 18)                     # 22 no elenco, $147
        d = self.budget(incoming_ids=[self.chase.id, self.bijan.id])
        b = d["budget"]
        self.assertEqual((b["empty_spots"], b["over_cap"]), (0, True))
        self.assertTrue(b["insufficient_budget"], "motor intocado: a flag segue acesa")
        self.assertEqual(d["avisos"], [{"tipo": "over_cap",
                                        "texto": "⚠️ Folha acima do cap de $200!"}])

    def test_modo_projetado_diz_projecao(self):
        self._encher_casa([1] * 18)
        d = self.budget(incoming_ids=[self.chase.id, self.bijan.id], projected=True)
        self.assertTrue(d["budget"]["over_cap"])
        self.assertTrue(d["avisos"][0]["texto"].startswith("⚠️ Projeção acima do cap"))

    def test_budget_insuficiente_so_com_vaga(self):
        d = self.budget(incoming_ids=[self.chase.id, self.bijan.id])    # 6 no elenco
        b = d["budget"]
        self.assertGreater(b["empty_spots"], 0)
        self.assertEqual([a["tipo"] for a in d["avisos"]], ["over_cap", "insufficient_budget"])
        falta = int(-b["usable_draft_budget"])
        self.assertEqual(d["avisos"][1]["texto"],
                         f"⚠️ Budget insuficiente: faltam ${falta} para preencher "
                         f"{b['empty_spots']} spots.")

    def test_cenario_inviavel_como_antes(self):
        # 21 no elenco com folha exatamente $200: 1 vaga, bid $0
        self._encher_casa([1] * 16 + [55, 1])
        ids = [i for i in self.casa_ids]
        from models import Player
        um = Player.query.filter_by(name="Fill 17").one().id
        d = self.budget(kept_ids=[i for i in ids if i != um])
        b = d["budget"]
        self.assertEqual((b["keeper_salaries"], b["empty_spots"]), (200, 1))
        self.assertEqual([a["tipo"] for a in d["avisos"]], ["cannot_fill_roster"])
        self.assertIn("não dá para preencher 1 spot(s)", d["avisos"][0]["texto"])


class TestSimulacaoPura(_Base):

    def _retrato(self):
        from models import db
        tabelas = ("players", "teams", "salary_history", "auction_log", "player_history",
                   "trades")
        out = {}
        for t in tabelas:
            out[t] = [tuple(r) for r in db.session.execute(db.text(f"select * from {t} order by 1"))]
        return out

    def test_nada_e_escrito(self):
        """Falha se a simulação escrever no banco: flush com mudança pendente, commit ou
        porta de aquisição — e o retrato das tabelas não muda."""
        from sqlalchemy import event
        import models
        from models import db
        antes = self._retrato()
        escritas = []

        def _flush(session, ctx, inst):
            if session.new or session.dirty or session.deleted:
                escritas.append(("flush", len(session.new), len(session.dirty), len(session.deleted)))

        event.listen(db.session, "before_flush", _flush)
        try:
            with mock.patch.object(db.session, "commit",
                                   side_effect=AssertionError("commit na simulação")), \
                 mock.patch.object(models, "record_acquisition",
                                   side_effect=AssertionError("porta de aquisição chamada")):
                self.budget(incoming_ids=[self.chase.id, self.ajb.id], out_ids=[self.harrison.id])
                self.budget(incoming_ids=[self.chase.id, self.bijan.id], projected=True)
                self.budget(status=400, incoming_ids=[self.outro.id])
        finally:
            event.remove(db.session, "before_flush", _flush)
        self.assertEqual(escritas, [])
        db.session.rollback()
        self.assertEqual(self._retrato(), antes)
        # o elenco de origem não mudou
        from models import Player
        self.assertEqual(db.session.get(Player, self.chase.id).team_id, self.pit.id)


class TestCliente(unittest.TestCase):
    """O template só envia estado e exibe; a guarda de cliente do C2 cobre o JS novo."""

    def test_guarda_de_cliente_no_template_com_troca(self):
        from contract_horizon_test import violacoes_cliente, _script_planejador
        js = _script_planejador()
        self.assertIn("incoming_ids", js)
        self.assertIn("out_ids", js)
        self.assertEqual(violacoes_cliente(js), [])

    def test_avisos_nao_sao_montados_no_cliente(self):
        """UX15 D3: o cliente só exibe `d.avisos` — nada de escolher aviso por flag nem de
        texto fixo de estouro; e o "Budget Draft Bruto" (D4) saiu da barra."""
        from contract_horizon_test import _script_planejador
        from pathlib import Path
        js = _script_planejador()
        self.assertIn("d.avisos", js)
        for proibido in ("warnings.push", "Projeção acima", "Budget insuficiente",
                         "proj-budget"):
            self.assertNotIn(proibido, js)
        html = (Path(__file__).resolve().parent / "templates" / "cap_projector.html").read_text(
            encoding="utf-8")
        self.assertNotIn("Budget Draft Bruto", html)

    def test_reset_zera_chegadas_e_saidas(self):
        from contract_horizon_test import _script_planejador
        import re
        corpo = re.search(r"function resetScenario\(\)\s*\{(.*?)\n\}", _script_planejador(), re.S).group(1)
        self.assertIn("incoming = []", corpo)
        self.assertIn("outState.clear()", corpo)


if __name__ == "__main__":
    unittest.main(verbosity=2)

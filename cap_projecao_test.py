# -*- coding: utf-8 -*-
"""
cap_projecao_test.py — C3 fatia 3 (MAN-C3-F2C): modo de projeção do planejador de elenco.
Sem rede; ORM em memória. A execução gravada é montada pela função REAL do estimador
(`cap_estimator.estimate_contracts`), com valores escolhidos para reproduzir os casos de
referência (Coleman $1 → $21 com gatilho 4; Harrison $42 sem alta; Odunze gatilho $60;
Chase $59 sem alta).

Decisões do owner protegidas aqui (14/12/2026):
  * U1: o modo só existe com as quatro condições (alvo = corrente, execução da base
    corrente, versão de método atual, ≥ 13 semanas); sem elas, nada muda na resposta;
  * T1: `?projecao=1` / `projecao: true` só ACRESCENTAM; sem eles, GET e POST idênticos;
  * faixa piso × estimativa pela MESMA composição (`compose_budget(base=...)`); corte,
    saída e chegada valem nos dois extremos; rookies fora (R-a);
  * S1: contrato alterado depois da execução conta o piso nos dois extremos, com etiqueta;
  * G2: poucos jogos ≤ arredondamento de min(N, 17) × 10/17;
  * textos aprovados (gatilho, Sal, avisos, estouro nas duas formas, texto da estimativa);
  * R1: retenção de uma execução por conjunto de semanas;
  * simulação pura (nenhuma escrita) e `/league`/`/team` sem a base nova.
"""
import ast
import json
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent
TEAM = "Cangaceiros da Colina"
URL = "/api/cap_projector/Cangaceiros%20da%20Colina"


class TestLimiarPoucosJogos(unittest.TestCase):
    def test_g2(self):
        from cap_projection import few_games_limit
        self.assertEqual(few_games_limit(13), 8)
        self.assertEqual(few_games_limit(17), 10)
        self.assertEqual(few_games_limit(18), 10)      # limitado a 17 jogos possíveis
        self.assertEqual(few_games_limit(14), 8)
        self.assertEqual(few_games_limit(15), 9)


class TestComposicaoUnica(unittest.TestCase):
    def test_padrao_identico_e_base_substitui(self):
        from routes.salary import compose_budget
        ps = [SimpleNamespace(id=i, salary=s, contract_year=2, acquisition_type="auction_draft",
                              espn_ref_value=0.0, is_dropped=False)
              for i, s in ((1, 10.0), (2, 30.0), (3, 5.0))]
        self.assertEqual(compose_budget(ps), compose_budget(ps, base=None))
        self.assertEqual(compose_budget(ps, projected=False),
                         compose_budget(ps, projected=False, base=None))
        b = compose_budget(ps, base={1: 1, 2: 2, 3: 3})
        self.assertEqual(b["keeper_salaries"], 6)

    def test_league_e_team_nao_passam_base(self):
        src = (ROOT / "routes" / "league.py").read_text(encoding="utf-8")
        for node in ast.walk(ast.parse(src)):
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "compose_budget":
                self.assertNotIn("base", [k.arg for k in node.keywords])
        self.assertNotIn("cap_projection", src)
        self.assertNotIn("cap_estimate", src)

    def test_modulo_sem_regra_de_salario(self):
        """Piso/estimativa/gatilho vêm da execução ou da cadeia canônica: o módulo não
        importa o motor, não chama regra de salário e não multiplica por constante."""
        tree = ast.parse((ROOT / "cap_projection.py").read_text(encoding="utf-8"))
        importados = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                importados |= {a.name for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                importados.add(n.module)
            elif isinstance(n, ast.Call):
                nome = getattr(n.func, "id", None) or getattr(n.func, "attr", None)
                self.assertNotIn(nome, {"apply_season_rollover", "valorization_rule",
                                        "waiver_year2_salary", "floor", "year1_salary"})
            elif isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult):
                for lado in (n.left, n.right):
                    self.assertFalse(isinstance(lado, ast.Constant)
                                     and lado.value in (1.2, 0.5, 0.8), ast.dump(n))
        self.assertNotIn("salary_engine", importados)
        self.assertNotIn("math", importados)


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
        from models import db, Team, Player, set_config, ScoringRules, ProductionWeekStatus
        db.session.remove()
        db.drop_all()
        db.create_all()
        set_config("current_season", "2026")
        self.casa, self.pit = Team(name=TEAM), Team(name="Pitbull do Samba")
        db.session.add_all([self.casa, self.pit])
        db.session.commit()

        def add(name, sid, pos, team, sal, yr, acq, ir=False):
            p = Player(name=name, sleeper_player_id=sid, position=pos, team_id=team.id,
                       salary=sal, contract_year=yr, acquisition_type=acq, is_on_ir=ir,
                       espn_ref_value=0.0, is_dropped=False)
            db.session.add(p)
            return p
        self.harrison = add("Marvin Harrison", "h", "WR", self.casa, 42, 1, "auction_draft")
        self.coleman = add("Jonah Coleman", "c", "RB", self.casa, 1, 1, "rookie_draft")
        self.odunze = add("Rome Odunze", "o", "WR", self.casa, 29, 3, "auction_draft")
        self.claiborne = add("Demond Claiborne", "d", "RB", self.casa, 1, 1, "auction_draft")
        self.ir = add("IR Casa", "i", "WR", self.casa, 7, 2, "auction_draft", ir=True)
        self.chase = add("Ja'Marr Chase", "j", "WR", self.pit, 59, 3, "auction_draft")
        db.session.commit()
        self.casa_ids = [p.id for p in (self.harrison, self.coleman, self.odunze,
                                        self.claiborne, self.ir)]
        sr = ScoringRules(league_id="L", season=2026, rules_json="{}", rules_hash="h")
        db.session.add(sr)
        db.session.flush()
        for w in range(1, 14):
            db.session.add(ProductionWeekStatus(season=2026, week=w, n_rows=1,
                                                content_hash=f"h{w}", revision=1,
                                                scoring_rules_id=sr.id))
        db.session.commit()
        self.rules_id = sr.id

    # Execução sintética pela função REAL do estimador.
    CURVE = [("WR", 67, 56, "x1"), ("WR", 61, 51, "x2"), ("WR", 13, 11, "x3"),
             ("WR", 1, 0, "x4"), ("RB", 42, 35, "y1"), ("RB", 10, 8, "y2")]
    VALUES = {"j": 61.0, "o": 13.0, "h": 1.0, "c": 42.0, "d": 0.0, "i": 0.0}
    GAMES = {"c": 8, "d": 4}

    def make_run(self, base=2026, method=None, weeks=13, created=None):
        import cap_estimator as ce
        import cap_estimate
        from models import db, CapEstimateRun, Player
        contracts = cap_estimate._contracts()
        curve = ce.build_curve(self.CURVE)
        values = {sid: {"position": None, "rank": 1, "ppg": 1.0, "adj": adj, "raw": None}
                  for sid, adj in self.VALUES.items()}
        pos = {p.sleeper_player_id: p.position for p in Player.query.all()}
        for sid in values:
            values[sid]["position"] = pos[sid]
        production = {sid: (pos[sid], 100.0, self.GAMES.get(sid, 13)) for sid in values}
        years_exp = {"c": 0, "d": 0, "h": 1, "o": 2, "j": 5, "i": 1}
        rows = ce.estimate_contracts(contracts, values, production, curve, 2027, years_exp)
        wk = [[w, f"h{w}", 1] for w in range(1, weeks + 1)]
        run = CapEstimateRun(
            run_id=f"r{CapEstimateRun.query.count()}-{base}-{method}", base_season=base,
            target_season=base + 1, method_version=method or ce.METHOD_VERSION,
            weeks_json=json.dumps(wk), curve_source="t", curve_hash="c",
            contracts_hash=ce.contracts_hash(contracts),
            summary_json=json.dumps(ce.summarize(rows)),
            payload_json=json.dumps({"contracts": rows, "values": {}}))
        if created:
            run.created_at = created
        db.session.add(run)
        db.session.commit()
        return run, rows

    def get(self, q=""):
        r = self.client.get(URL + q)
        self.assertEqual(r.status_code, 200)
        return r.get_json()

    def budget(self, status=200, **extra):
        body = {"kept_ids": self.casa_ids, "rookie_sids": [], "projected": False, **extra}
        r = self.client.post(URL + "/budget", data=json.dumps(body),
                             content_type="application/json")
        self.assertEqual(r.status_code, status, r.get_data(as_text=True))
        return r.get_json()


class TestDisponibilidade(_Base):

    def pctx(self):
        import cap_projection
        return cap_projection.context()

    def test_sem_execucao(self):
        self.assertIsNone(self.pctx())

    def test_com_execucao(self):
        self.make_run()
        c = self.pctx()
        self.assertEqual((c["base_season"], c["target_season"], c["n_weeks"]), (2026, 2027, 13))

    def test_execucao_de_outra_base(self):
        self.make_run(base=2025)
        self.assertIsNone(self.pctx())

    def test_outra_versao_de_metodo(self):
        self.make_run(method="outro-metodo")
        self.assertIsNone(self.pctx())

    def test_doze_semanas(self):
        from models import db, ProductionWeekStatus
        self.make_run()
        ProductionWeekStatus.query.filter_by(week=13).delete()
        db.session.commit()
        self.assertIsNone(self.pctx())
        d = self.get("?projecao=1")
        self.assertEqual(d["projecao"], {"disponivel": False})
        self.assertNotIn("proj", d["players"][0])

    def test_import_espn_do_ano_seguinte_tira_o_modo(self):
        """Decisão 7: com import de 2027 a temporada-alvo vira 2027 e o modo some."""
        from models import db, ESPNImportLog, planning_target_season
        self.make_run()
        self.assertIsNotNone(self.pctx())
        db.session.add(ESPNImportLog(season=2027, status="provisional"))
        db.session.commit()
        self.assertEqual(planning_target_season(), 2027)
        self.assertIsNone(self.pctx())

    def test_execucao_nao_move_a_temporada_alvo(self):
        from models import planning_target_season
        antes = planning_target_season()
        self.make_run()
        self.pctx()
        self.assertEqual(planning_target_season(), antes)


class TestGet(_Base):

    def test_sem_parametro_identico(self):
        antes = self.get()
        self.make_run()
        self.assertEqual(self.get(), antes)
        self.assertNotIn("projecao", antes)

    def test_linhas(self):
        self.make_run()
        d = self.get("?projecao=1")
        self.assertTrue(d["projecao"]["disponivel"])
        self.assertIn("cerca de $9 por time (pior $21)", d["projecao"]["texto"])
        self.assertIn("semanas 1–13", d["projecao"]["texto"])
        self.assertIn("não é a tabela ESPN 2027", d["projecao"]["texto"])
        by = {p["name"]: p["proj"] for p in d["players"]}
        c = by["Jonah Coleman"]
        self.assertEqual((c["piso"], c["estimativa"], c["sobe"]), (1, 21, True))
        self.assertEqual(c["gatilho_texto"], "sobe se ESPN ≥ $4")
        self.assertEqual(c["sal_texto"], "$1 → $21 (est.)")
        self.assertEqual([a["texto"] for a in c["avisos"]],
                         ["2º ANO EM 2027", "POUCOS JOGOS · 8 de 13"])
        h = by["Marvin Harrison"]
        self.assertEqual((h["gatilho_texto"], h["sal_texto"], h["sobe"]),
                         ("sem alta possível", "$42", False))
        o = by["Rome Odunze"]
        self.assertEqual((o["gatilho_texto"], o["sal_texto"], o["piso"], o["estimativa"]),
                         ("sobe se ESPN ≥ $60", "$29", 29, 29))
        self.assertEqual(o["avisos"], [])
        self.assertEqual([a["texto"] for a in by["Demond Claiborne"]["avisos"]],
                         ["2º ANO EM 2027", "POUCOS JOGOS · 4 de 13"])
        self.assertEqual(by["Demond Claiborne"]["avisos"][1]["dica"],
                         "4 jogos em 13 semanas: a estimativa é menos confiável.")
        # MAN-C3-F2D (A1): estimado e gatilho lado a lado, na mesma célula.
        self.assertEqual(c["gatilho_celula"].replace("\u00a0", " "), "est. $42 · sobe se ≥ $4")
        self.assertEqual(h["gatilho_celula"].replace("\u00a0", " "), "est. $1 · sem alta possível")
        self.assertEqual(o["gatilho_celula"].replace("\u00a0", " "), "est. $13 · sobe se ≥ $60")
        self.assertTrue(by["Demond Claiborne"]["gatilho_celula"].startswith("abaixo\u00a0da\u00a0tabela · "))
        # Em 390 px a célula só quebra no separador: espaços inseparáveis dentro das partes.
        self.assertEqual(c["gatilho_celula"], "est.\u00a0$42 · sobe\u00a0se\u00a0≥\u00a0$4")
        # (C): a dica do 2º ano traz o fato medido.
        self.assertEqual(c["avisos"][0]["dica"],
                         "2º ano em 2027. Nas quatro temporadas medidas, a ESPN pagou a esses "
                         "jogadores, somados, cerca de 1,5 vez o estimado (de 1,2 a 1,7 conforme "
                         "o ano). Quando a estimativa erra, fica abaixo em 3 de cada 4 casos.")
        # (B1): unidade e rótulo da coluna de referência, só no modo de projeção.
        self.assertEqual(d["projecao"]["rotulo_espn"], "ESPN 2026 (aj.)")
        self.assertIn("tabela publicada × 1,2, arredondado para baixo", d["projecao"]["texto"])
        # Sem projeção pedida, nada disso aparece.
        self.assertNotIn("proj", self.get()["players"][0])

    def test_contrato_alterado_depois_da_execucao(self):
        from models import db
        self.make_run()
        self.coleman.salary = 3
        db.session.commit()
        c = {p["name"]: p["proj"] for p in self.get("?projecao=1")["players"]}["Jonah Coleman"]
        self.assertTrue(c["sem_estimativa"])
        self.assertEqual((c["piso"], c["estimativa"], c["sobe"], c["gatilho_texto"]),
                         (3, 3, False, "—"))
        self.assertEqual(c["gatilho_celula"], "—")
        self.assertIn("contrato mudou depois da execução", c["sem_estimativa_dica"])


class TestBudget(_Base):

    def test_faixa_base(self):
        self.make_run()
        d = self.budget(projecao=True)
        self.assertEqual(d["faixa"]["textos"]["folha"], "piso $80 · estimativa $100")
        self.assertEqual(d["faixa"]["textos"]["restante"], "piso $120 · estimativa $100")
        self.assertEqual(d["faixa"]["rotulo_folha"], "Folha 2027 (projeção)")
        self.assertEqual(d["faixa"]["barra"], {"piso_pct": 40.0, "extra_pct": 10.0})
        self.assertEqual(d["budget"]["keeper_salaries"], 100)   # extremo da estimativa
        self.assertEqual(d["avisos"], [])

    def test_corte_e_saida_nos_dois_extremos(self):
        self.make_run()
        sem = [i for i in self.casa_ids if i != self.coleman.id]
        corte = self.budget(projecao=True, kept_ids=sem)
        self.assertEqual(corte["faixa"]["textos"]["folha"], "piso $79 · estimativa $79")
        saida = self.budget(projecao=True, out_ids=[self.coleman.id])
        self.assertEqual(saida["faixa"]["piso"], corte["faixa"]["piso"])
        self.assertEqual(saida["faixa"]["estimativa"], corte["faixa"]["estimativa"])

    def test_chegada_soma_a_execucao(self):
        _run, rows = self.make_run()
        d = self.budget(projecao=True, incoming_ids=[self.chase.id])
        casa = [r for r in rows if r["team_id"] == self.casa.id]
        chase = [r for r in rows if r["player_id"] == self.chase.id][0]
        self.assertEqual(d["faixa"]["piso"]["keeper_salaries"],
                         sum(r["piso"] for r in casa) + chase["piso"])
        self.assertEqual(d["faixa"]["estimativa"]["keeper_salaries"],
                         sum(r["estimate"] for r in casa) + chase["estimate"])
        self.assertEqual(d["incoming"][0]["proj"]["gatilho_texto"], "sem alta possível")
        self.assertEqual(d["incoming"][0]["proj"]["sal_texto"], "$59")

    def test_rookies_fora_da_projecao(self):
        self.make_run()
        d = self.budget(projecao=True, rookie_sids=["qualquer"])
        self.assertEqual((d["scenario_count"], d["scenario_salary_total"]), (0, 0))

    def test_sem_flag_identico(self):
        antes = self.budget()
        self.make_run()
        self.assertEqual(self.budget(), antes)
        self.assertNotIn("faixa", antes)

    def test_indisponivel_devolve_a_fotografia(self):
        foto = self.budget()
        d = self.budget(projecao=True)
        self.assertEqual(d.pop("projecao"), {"disponivel": False})
        self.assertEqual(d, foto)

    def test_alternar_volta_aos_numeros_da_fotografia(self):
        self.make_run()
        foto = self.budget()
        self.budget(projecao=True)
        self.assertEqual(self.budget(), foto)

    def test_contrato_vencido_sai_dos_dois_extremos(self):
        """Ano 4 vence antes de 2027 (renovação fora, decisão 9; alcance zero hoje)."""
        from models import db
        self.odunze.contract_year = 4
        db.session.commit()
        self.make_run()
        d = self.budget(projecao=True)
        self.assertEqual(d["faixa"]["textos"]["folha"], "piso $51 · estimativa $71")
        o = {p["name"]: p["proj"] for p in self.get("?projecao=1")["players"]}["Rome Odunze"]
        self.assertEqual((o["piso"], o["sal_texto"]), (None, "vence"))
        self.assertEqual(o["gatilho_celula"], "—")


class TestAvisosDeEstouro(unittest.TestCase):

    def b(self, sal):
        from salary_engine import draft_budget
        return draft_budget([SimpleNamespace(salary=sal, is_dropped=False)] * 1)

    def test_duas_formas(self):
        from cap_projection import band_avisos
        from routes.salary import _budget_avisos
        a = band_avisos(self.b(188), self.b(208), 2027, _budget_avisos)
        self.assertEqual(a[0]["texto"], "⚠️ Projeção 2027 acima do cap de $200 na estimativa "
                                        "($208). No piso: $188.")
        a = band_avisos(self.b(205), self.b(215), 2027, _budget_avisos)
        self.assertEqual(a[0]["texto"],
                         "⚠️ Projeção 2027 acima do cap de $200 já no piso ($205).")
        self.assertEqual(band_avisos(self.b(100), self.b(120), 2027, _budget_avisos), [])

    def test_negativo_formatado(self):
        from cap_projection import band_payload
        p = band_payload(self.b(188), self.b(208), 2027)
        self.assertEqual(p["textos"]["restante"], "piso $12 · estimativa −$8")


class TestSimulacaoPura(_Base):

    def test_nenhuma_escrita(self):
        from sqlalchemy import event
        from models import db
        self.make_run()
        escritas = []

        def spy(session, ctx, inst):
            escritas.extend(list(session.new) + list(session.dirty) + list(session.deleted))
        event.listen(db.session, "before_flush", spy)
        try:
            self.get("?projecao=1")
            self.budget(projecao=True, incoming_ids=[self.chase.id],
                        out_ids=[self.harrison.id])
        finally:
            event.remove(db.session, "before_flush", spy)
        self.assertEqual(escritas, [])


class TestRetencao(_Base):
    """R1: uma execução por (base, conjunto de semanas, versão de método); a mais recente."""

    def _row(self, base, weeks, method="m1", rid=None):
        from models import db, CapEstimateRun
        r = CapEstimateRun(run_id=rid, base_season=base, target_season=base + 1,
                           method_version=method, weeks_json=json.dumps(weeks),
                           curve_source="t", curve_hash="c", contracts_hash=rid,
                           summary_json="{}", payload_json="{}")
        db.session.add(r)
        db.session.flush()
        return r

    def test_prune(self):
        import cap_estimate
        from models import db, CapEstimateRun
        w13 = [[w, f"h{w}", 1] for w in range(1, 14)]
        w14 = w13 + [[14, "h14", 1]]
        self._row(2026, w13, rid="a")
        self._row(2026, w14, rid="b")
        self._row(2025, w14, rid="outra-base")
        self._row(2026, w14, method="m0", rid="outro-metodo")
        db.session.commit()
        novo = self._row(2026, w14, rid="c")
        self.assertEqual(cap_estimate.prune_runs(novo), 1)
        db.session.commit()
        self.assertEqual(sorted(r.run_id for r in CapEstimateRun.query.all()),
                         ["a", "c", "outra-base", "outro-metodo"])


class TestEstimadoTexto(unittest.TestCase):
    """MAN-C3-F2D (A1/D): o texto do estimado, caso a caso, sem banco."""

    def t(self, **row):
        import cap_projection
        return cap_projection.estimado_texto(row)

    def test_ranqueado_arredonda_para_baixo(self):
        self.assertEqual(self.t(ranked=True, est_adj=21.0, games=10), "est. $21")
        # Para baixo: o gatilho é o primeiro inteiro que leva acima do piso.
        self.assertEqual(self.t(ranked=True, est_adj=25.8, games=10), "est. $25")
        self.assertEqual(self.t(ranked=True, est_adj=1.2, games=10), "est. $1")

    def test_abaixo_da_tabela(self):
        self.assertEqual(self.t(ranked=True, est_adj=0.0, games=13), "abaixo da tabela")
        self.assertEqual(self.t(ranked=True, est_adj=0.4, games=13), "abaixo da tabela")

    def test_fora_do_ranking(self):
        self.assertEqual(self.t(ranked=False, est_adj=0.0, games=2),
                         "fora do ranking: 2 jogos (mínimo 4)")
        self.assertEqual(self.t(ranked=False, est_adj=0.0, games=0),
                         "fora do ranking: 0 jogos (mínimo 4)")
        self.assertEqual(self.t(ranked=False, est_adj=0.0, games=1),
                         "fora do ranking: 1 jogo (mínimo 4)")
        # 4 jogos ou mais e fora: o estimador exige pontos > 0.
        self.assertEqual(self.t(ranked=False, est_adj=0.0, games=4), "fora do ranking: sem pontos")

    def test_minimo_e_o_do_estimador(self):
        import cap_estimator as ce
        import cap_projection
        src = (ROOT / "cap_projection.py").read_text(encoding="utf-8")
        self.assertIn("ce.MIN_GAMES", src)
        self.assertEqual(self.t(ranked=False, games=ce.MIN_GAMES - 1),
                         f"fora do ranking: {ce.MIN_GAMES - 1} jogos (mínimo {ce.MIN_GAMES})")
        self.assertTrue(callable(cap_projection.estimado_texto))


class TestTemplate(unittest.TestCase):
    def test_seletor_so_com_projecao(self):
        txt = (ROOT / "templates" / "cap_projector.html").read_text(encoding="utf-8")
        bloco = txt.split("{% if projecao %}")[1].split("{% endif %}")[0]
        self.assertIn('id="modo-projecao"', bloco)
        self.assertEqual(txt.count('id="modo-projecao"'), 1)
        self.assertIn("PROJ_META = {{ projecao | tojson }}", txt)

    def test_rotulo_e_celula_da_projecao(self):
        """MAN-C3-F2D (B1/A1): o rótulo novo só com a projeção; a fotografia segue "ESPN Ref"."""
        txt = (ROOT / "templates" / "cap_projector.html").read_text(encoding="utf-8")
        self.assertIn("${PROJ ? escapeHtml(PROJ_META.rotulo_espn) : 'ESPN Ref'}", txt)
        self.assertIn("escapeHtml(x.gatilho_celula || '—')", txt)


if __name__ == "__main__":
    unittest.main(verbosity=2)

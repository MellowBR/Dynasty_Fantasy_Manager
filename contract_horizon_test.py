"""
contract_horizon_test.py — horizonte de contratos do planejador de elenco (C2 fatia 1).

Decisões do owner protegidas aqui (MAN-C2-F2A, 11/12/2026):

1. **Fidelidade ao rollover real (D1-A).** O horizonte é a cadeia de
   `apply_season_rollover` sobre o estado gravado; a 1ª temporada é exatamente o que o
   rollover real gravaria. A cadeia para no SINAL de renovação do motor (ano 1), e o
   valor da renovação nunca sai do servidor.
2. **Piso = a mesma cadeia com a tabela ESPN zerada.**
3. **Folha comprometida pela régua única** (`roster_salary`): IR conta, cortado sai,
   vencido sai.
4. **Fora da resposta (C2 fase 1, MAN-C2-F2B, 14/12/2026):** o GET do planejador não traz
   horizonte e o `/budget` nunca calcula `horizon_totals`, com ou sem a flag antiga; as
   marcas (último ano, Δ) seguem vindo do servidor. A `/league` e o `/team` não chamam
   nada do horizonte. O núcleo puro acima fica, testado, para a fase 2.
5. **Nenhum cálculo no cliente.** A guarda proíbe aritmética sobre salário, comparação de
   ano de contrato e derivação de Δ no JS do planejador; **ordenar por valor numérico é
   liberado** (caso explícito abaixo). Controle positivo: os trechos do template anterior
   PRECISAM disparar a guarda.
"""

import json
import re
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import contract_horizon as ch
from salary_engine import apply_season_rollover, roster_salary

BASE_DIR = Path(__file__).resolve().parent


def P(salary, contract_year, espn=0.0, acq="auction_draft", **kw):
    return SimpleNamespace(salary=salary, contract_year=contract_year,
                           espn_ref_value=espn, acquisition_type=acq,
                           is_dropped=False, is_on_ir=kw.get("ir", False))


SEASONS = [2027, 2028, 2029]


def hz(p):
    return ch.player_horizon(p, ch.repeated_table(p, SEASONS))


def cadeia_independente(p, espn):
    """Rollover real aplicado temporada a temporada, escrito à mão no teste."""
    out, cur = [], SimpleNamespace(salary=p.salary, contract_year=p.contract_year,
                                   acquisition_type=p.acquisition_type,
                                   espn_ref_value=p.espn_ref_value)
    for _ in SEASONS:
        sal, yr, _r = apply_season_rollover(cur, new_espn_adj=espn)
        if yr == 1:
            break
        out.append((yr, int(sal)))
        cur.salary, cur.contract_year = sal, yr
    return out + [None] * (len(SEASONS) - len(out))


# ══════════════════════════════════════════════════════════════════════════════
# 1. Núcleo puro — fidelidade e piso
# ══════════════════════════════════════════════════════════════════════════════

class TestFidelidadeAoRollover(unittest.TestCase):

    CASOS = {
        "valorizacao_ano2": P(10, 2, espn=48.0),
        "waiver_ano1_para_2": P(1, 1, espn=20.0, acq="waiver"),
        "fa_ano1_para_2": P(1, 1, espn=20.0, acq="free_agent"),
        "ano3": P(29, 3, espn=8.0),
        "ano4_vence": P(30, 4, espn=36.0),
        "rookie_ano1": P(7, 1, espn=7.0, acq="rookie_draft"),
        "sem_espn_f16": P(5, 2, espn=None),
    }

    def test_hipotese_e_a_cadeia_do_rollover(self):
        for nome, p in self.CASOS.items():
            with self.subTest(nome):
                esperado = cadeia_independente(p, p.espn_ref_value or 0.0)
                obtido = [None if c["vencido"] else (c["contract_year"], c["hipotese"])
                          for c in hz(p)]
                self.assertEqual(obtido, esperado)

    def test_primeira_temporada_igual_ao_rollover_real(self):
        """O rollover real chama `apply_season_rollover(p)` SEM tabela: lê
        `espn_ref_value`. A 1ª coluna (hipótese) tem de ser o que ele gravaria."""
        for nome, p in self.CASOS.items():
            with self.subTest(nome):
                sal, yr, _ = apply_season_rollover(p)
                c = hz(p)[0]
                if yr == 1:
                    self.assertTrue(c["vencido"])
                else:
                    self.assertEqual((c["contract_year"], c["hipotese"]), (yr, int(sal)))

    def test_valores_a_mao(self):
        self.assertEqual([(c["piso"], c["hipotese"]) for c in hz(self.CASOS["valorizacao_ano2"])][:2],
                         [(10, 24), (10, 24)])
        w = hz(self.CASOS["waiver_ano1_para_2"])
        self.assertEqual([(c["contract_year"], c["piso"], c["hipotese"]) for c in w],
                         [(2, 1, 16), (3, 1, 16), (4, 1, 16)])
        a3 = hz(self.CASOS["ano3"])
        self.assertEqual((a3[0]["contract_year"], a3[0]["piso"]), (4, 29))
        self.assertTrue(a3[1]["vencido"] and a3[2]["vencido"])

    def test_piso_e_a_cadeia_com_tabela_zerada(self):
        for nome, p in self.CASOS.items():
            with self.subTest(nome):
                esperado = cadeia_independente(p, 0.0)
                obtido = [None if c["vencido"] else (c["contract_year"], c["piso"])
                          for c in hz(p)]
                self.assertEqual(obtido, esperado)

    def test_piso_nunca_acima_da_hipotese(self):
        for p in self.CASOS.values():
            for c in hz(p):
                if not c["vencido"]:
                    self.assertLessEqual(c["piso"], c["hipotese"])
                    self.assertEqual(c["igual"], c["piso"] == c["hipotese"])

    def test_sem_valor_de_renovacao_na_saida(self):
        """D1-A: vencido não carrega número nenhum — nem piso, nem hipótese, nem ano."""
        p = self.CASOS["ano4_vence"]
        cells = hz(p)
        self.assertTrue(all(c["vencido"] for c in cells))
        for c in cells:
            self.assertEqual((c["piso"], c["hipotese"], c["contract_year"]), (None, None, None))
        self.assertTrue(ch.is_last_year(cells))
        self.assertIsNone(ch.first_season_delta(p, cells))

    def test_delta_e_ultimo_ano(self):
        p = self.CASOS["valorizacao_ano2"]
        cells = hz(p)
        self.assertEqual(ch.first_season_delta(p, cells), 14)
        self.assertFalse(ch.is_last_year(cells))

    def test_sem_comparacao_de_ano_de_contrato_no_modulo(self):
        """D1-A: o vencimento é o SINAL do motor; comparar contract_year com o tamanho
        do contrato aqui seria uma 2ª definição de "vencido"."""
        src = (BASE_DIR / "contract_horizon.py").read_text(encoding="utf-8")
        codigo = "\n".join(l.split("#")[0] for l in src.splitlines())
        codigo = re.sub(r'"""(.*?)"""', "", codigo, flags=re.S)
        self.assertNotIn("CONTRACT_LENGTH", codigo)
        self.assertFalse(re.search(r"contract_year\s*(?:[<>]=?|==)", codigo))
        for proibido in ("full_contract_table", "compute_salary_for_year",
                         "project_next_salary"):
            self.assertNotIn(proibido, codigo)


class TestFolhaComprometida(unittest.TestCase):

    def test_totais_sao_a_regua_unica(self):
        ps = {1: P(10, 2, espn=48.0), 2: P(29, 3, espn=8.0),
              3: P(30, 4, espn=36.0), 4: P(3, 1, espn=2.0, ir=True)}
        cells = {pid: hz(p) for pid, p in ps.items()}
        tot = ch.horizon_totals(cells, kept_ids=[1, 2, 3, 4])
        for i, t in enumerate(tot):
            vivos = [cells[pid][i] for pid in ps if not cells[pid][i]["vencido"]]
            self.assertEqual(t["jogadores"], len(vivos))
            self.assertEqual(t["piso"], roster_salary(
                [SimpleNamespace(salary=c["piso"], is_dropped=False) for c in vivos]))
            self.assertEqual(t["hipotese"], sum(c["hipotese"] for c in vivos))
        # 2027: 1, 2 e 4 · 2028: 1 e 4 · 2029: só o 4. IR conta (OFF26-16): o jogador 4
        # (no IR) está em todas as temporadas.
        self.assertEqual([t["jogadores"] for t in tot], [3, 2, 1])

    def test_cortado_sai(self):
        ps = {1: P(10, 2, espn=48.0), 2: P(5, 1, espn=5.0)}
        cells = {pid: hz(p) for pid, p in ps.items()}
        todos = ch.horizon_totals(cells, kept_ids=[1, 2])
        so1 = ch.horizon_totals(cells, kept_ids=[1])
        self.assertEqual(so1[0]["jogadores"], todos[0]["jogadores"] - 1)
        self.assertLess(so1[0]["hipotese"], todos[0]["hipotese"])


# ══════════════════════════════════════════════════════════════════════════════
# 2. Rotas contra ORM em memória — horizonte fora da resposta e isolamento da /league e /team
# ══════════════════════════════════════════════════════════════════════════════

class TestRotas(unittest.TestCase):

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
        set_config("current_season", "2026")
        self.team = Team(name="Cangaceiros da Colina")
        db.session.add(self.team)
        db.session.commit()

        def add(name, sal, yr, espn, acq="auction_draft", ir=False):
            p = Player(name=name, position="WR", team_id=self.team.id, salary=sal,
                       contract_year=yr, espn_ref_value=espn, acquisition_type=acq,
                       is_on_ir=ir)
            db.session.add(p)
            return p
        self.a = add("A", 29, 3, 8.0)
        self.b = add("B", 7, 2, 7.0, acq="rookie_draft")
        self.c = add("C", 1, 1, 1.0, acq="waiver", ir=True)
        self.d = add("D", 30, 4, 36.0)
        db.session.commit()

    def _budget(self, body):
        r = self.client.post("/api/cap_projector/Cangaceiros%20da%20Colina/budget",
                             data=json.dumps(body), content_type="application/json")
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        return r.get_json()

    def test_get_sem_horizonte_na_resposta(self):
        """C2 fase 1 (MAN-C2-F2B, D2): o horizonte saiu da resposta ao cliente. Falha se
        `horizon` ou `horizon_meta` voltarem. As marcas continuam vindo do servidor."""
        r = self.client.get("/api/cap_projector/Cangaceiros%20da%20Colina")
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        d = r.get_json()
        self.assertNotIn("horizon_meta", d)
        self.assertNotIn("horizon", json.dumps(d))
        por_nome = {p["name"]: p for p in d["players"]}
        # último ano pelo sinal de renovação do motor (horizonte interno de 1 temporada)
        self.assertTrue(por_nome["D"]["last_year"])
        self.assertFalse(por_nome["A"]["last_year"])
        # D3: Δ calculado no servidor sobre a mesma fonte que a barra soma
        for p in d["players"]:
            self.assertEqual(p["delta"], p["next_salary"] - p["salary"], p["name"])

    def test_budget_nunca_calcula_horizonte(self):
        """C2 fase 1: com ou sem `horizon: true`, o /budget não calcula nem devolve a folha
        comprometida por temporada; o resto da resposta é idêntico."""
        ids = [self.a.id, self.b.id, self.c.id, self.d.id]
        respostas = []
        # espiões nos DOIS lugares: o módulo e o nome importado em routes.salary
        with mock.patch("contract_horizon.player_horizon", side_effect=AssertionError(
                "horizonte calculado no /budget")), \
             mock.patch("routes.salary.player_horizon", side_effect=AssertionError(
                "horizonte calculado no /budget")), \
             mock.patch("contract_horizon.horizon_totals", side_effect=AssertionError(
                "folha comprometida calculada no /budget")):
            for flag in ({}, {"horizon": True}):
                respostas.append(self._budget({"kept_ids": ids, "rookie_sids": [],
                                               "projected": True, **flag}))
        for d in respostas:
            self.assertNotIn("horizon_totals", d)
        self.assertEqual(respostas[0], respostas[1])
        src = (BASE_DIR / "routes" / "salary.py").read_text(encoding="utf-8")
        corpo = src.split("def cap_projector_budget")[1].split("\ndef ")[0]
        self.assertNotIn("horizon_totals(", corpo)
        self.assertNotIn("player_horizon(", corpo)

    def test_league_e_team_nao_tocam_o_horizonte(self):
        """D3: a /league e o /team usam `compose_budget` e não podem ganhar custo nem
        mudar de resposta — nenhuma função do horizonte roda ao montar card/breakdown."""
        from models import Player
        import routes.league as league
        chamadas = []
        espioes = {n: mock.patch.object(ch, n, side_effect=lambda *a, **k: chamadas.append(1))
                   for n in ("player_horizon", "horizon_totals", "repeated_table")}
        for e in espioes.values():
            e.start()
        try:
            players = Player.query.filter_by(team_id=self.team.id).all()
            card = league._build_team_card(self.team, None, 0, players, {},
                                           show_projection=True)
        finally:
            for e in espioes.values():
                e.stop()
        self.assertEqual(chamadas, [])
        self.assertNotIn("horizon", json.dumps(card, default=str))
        src = (BASE_DIR / "routes" / "league.py").read_text(encoding="utf-8")
        self.assertNotIn("contract_horizon", src)
        self.assertNotIn("horizon", (BASE_DIR / "routes" / "salary.py").read_text(
            encoding="utf-8").split("def compose_budget")[1].split("\ndef ")[0])


# ══════════════════════════════════════════════════════════════════════════════
# 3. Guarda de cliente — nenhuma regra de negócio no JS do planejador
# ══════════════════════════════════════════════════════════════════════════════

# C3 fatia 3 (MAN-C3-F2C): os campos do modo de projeção entram na guarda — piso,
# estimativa, gatilho, valor ESPN estimado e as larguras da faixa vêm prontos do servidor.
_CAMPOS_SAL = (r"(?:salary|next_salary|piso|hipotese|delta|estimativa|estimate|"
               r"trigger_adj|est_adj|piso_pct|extra_pct)")
_OP = r"[-+*/%]"
_CMP = r"(?:[<>]=?|[=!]==?)"


def _codigo_js(js: str) -> str:
    """Tira comentários e o TEXTO dos literais de string; dos template literals fica só
    o que está em ${...} (é código). Assim "hz-tot-piso-" num id não é aritmética."""
    out, i, n = [], 0, len(js)

    def template(i):
        # dentro de `...`: devolve (código das expressões, índice após o fecho)
        partes = []
        while i < n and js[i] != "`":
            if js[i] == "\\":
                i += 2
                continue
            if js.startswith("${", i):
                prof, j = 1, i + 2
                inicio = j
                while j < n and prof:
                    if js[j] == "{":
                        prof += 1
                    elif js[j] == "}":
                        prof -= 1
                    elif js[j] == "`":
                        sub, j = template(j + 1)
                        partes.append(sub)
                        continue
                    j += 1
                partes.append(_codigo_js(js[inicio:j - 1]))
                i = j
                continue
            i += 1
        return " S ".join(partes) + " ", i + 1

    while i < n:
        c = js[i]
        if js.startswith("//", i):
            while i < n and js[i] != "\n":
                i += 1
        elif js.startswith("/*", i):
            i = js.find("*/", i + 2) + 2 if js.find("*/", i + 2) >= 0 else n
        elif c in "'\"":
            j = i + 1
            while j < n and js[j] != c:
                j += 2 if js[j] == "\\" else 1
            out.append(" S ")
            i = j + 1
        elif c == "`":
            cod, i = template(i + 1)
            out.append(" S " + cod)
        else:
            out.append(c)
            i += 1
    return "".join(out)


def _sem_sort(code: str) -> str:
    """Ordenação por valor numérico é LIBERADA: some o corpo do callback de `.sort(`."""
    while True:
        k = code.find(".sort(")
        if k < 0:
            return code
        j, prof = k + len(".sort("), 1
        while j < len(code) and prof:
            prof += {"(": 1, ")": -1}.get(code[j], 0)
            j += 1
        code = code[:k] + ".SORTED()" + code[j:]


def violacoes_cliente(js: str) -> list:
    code = _sem_sort(_codigo_js(js))
    achados = []
    campo = r"(?:[\w$\]]+\.)*\b" + _CAMPOS_SAL + r"\b"
    for rx, motivo in (
        (campo + r"\s*" + _OP + r"(?!=)", "aritmética sobre salário/Δ"),
        (_OP + r"=?\s*" + campo, "aritmética sobre salário/Δ"),   # inclui `+=`
        # C3 fatia 3: comparar salário/estimativa no cliente é decidir estouro ou alta.
        (campo + r"\s*" + _CMP, "comparação sobre salário/Δ"),
        (_CMP + r"\s*" + campo, "comparação sobre salário/Δ"),
        (r"\bcontract_year\b\s*(?:" + _CMP + "|" + _OP + ")", "regra sobre ano de contrato"),
        ("(?:" + _CMP + "|" + _OP + r")\s*(?:[\w$\]]+\.)*contract_year\b",
         "regra sobre ano de contrato"),
    ):
        for m in re.finditer(rx, code):
            achados.append(f"{motivo}: {m.group(0).strip()}")
    return achados


def _script_planejador() -> str:
    txt = (BASE_DIR / "templates" / "cap_projector.html").read_text(encoding="utf-8")
    m = re.search(r"\{% block scripts %\}\s*<script>(.*?)</script>", txt, re.S)
    assert m, "bloco <script> do planejador não encontrado"
    return m.group(1)


class TestGuardaDeCliente(unittest.TestCase):

    def test_template_atual_sem_regra_no_cliente(self):
        v = violacoes_cliente(_script_planejador())
        self.assertEqual(v, [], "\n".join(v))

    def test_ordenacao_numerica_e_liberada(self):
        """Ajuste do owner ao item 7: ordenar por valor numérico NÃO dispara a guarda."""
        for trecho in ("arr.sort((a, b) => b.salary - a.salary);",
                       "const s = [...xs].sort((a, b) => { return salBase(b) - salBase(a); });",
                       "lista.sort((a, b) => a.hipotese - b.hipotese)"):
            with self.subTest(trecho):
                self.assertEqual(violacoes_cliente(trecho), [])

    def test_controle_positivo_trechos_do_template_anterior(self):
        """O que a fatia removeu do cliente PRECISA disparar — senão a guarda é cega."""
        for trecho in ("const delta = p.next_salary - p.salary;",
                       "const isRenewal = p.contract_year >= 4;",
                       "total += p.salary;",
                       "const x = c.piso * 2;",
                       "if (p.contract_year === 4) tag();",
                       "const d = `${p.hipotese - p.salary}`;"):
            with self.subTest(trecho):
                self.assertTrue(violacoes_cliente(trecho), trecho)

    def test_controle_positivo_campos_da_projecao(self):
        """C3 fatia 3: conta sobre os campos do modo de projeção PRECISA disparar."""
        for trecho in ("const sobe = p.proj.estimativa - p.proj.piso;",
                       "const t = 2 * (p.salary + 1);",
                       "if (x.estimativa > 200) alerta();",
                       "const g = p.proj.trigger_adj / 2;",
                       "w = fx.barra.piso_pct + fx.barra.extra_pct;",
                       "folha += row.estimate;",
                       "const v = r.est_adj * 0.5;",
                       "el.textContent = `${x.estimativa - x.piso}`;"):
            with self.subTest(trecho):
                self.assertTrue(violacoes_cliente(trecho), trecho)

    def test_exibicao_dos_campos_da_projecao_e_liberada(self):
        """Exibir o texto pronto e as larguras do servidor não é conta."""
        for trecho in ("bar.style.width = `${fx.barra.piso_pct}%`;",
                       "td.textContent = x.sal_texto; if (x.sobe) marca();",
                       "el.textContent = fx ? fx.textos.folha : y;"):
            with self.subTest(trecho):
                self.assertEqual(violacoes_cliente(trecho), [])

    def test_template_sem_horizonte(self):
        """C2 fase 1: a tela não referencia mais horizonte, legenda nem comprometido."""
        txt = (BASE_DIR / "templates" / "cap_projector.html").read_text(encoding="utf-8")
        codigo = _codigo_js(_script_planejador())
        for proibido in ("horizon_totals", "horizon_meta", "hz-legend", "hz-tot",
                         "hz-col", "hzCell", "renderHorizonLegend"):
            self.assertNotIn(proibido, txt, proibido)
        self.assertNotIn(".horizon", codigo)
        css = (BASE_DIR / "static" / "style.css").read_text(encoding="utf-8")
        self.assertNotIn(".hz-", css)
        self.assertIn(".table-scroll", css)

    def test_texto_e_id_nao_sao_codigo(self):
        """Strings e o texto de template literal não são aritmética."""
        self.assertEqual(violacoes_cliente(
            "set('hz-tot-piso-' + t.season, `mín $${t.piso}`); el.title = 'salary - x';"), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)

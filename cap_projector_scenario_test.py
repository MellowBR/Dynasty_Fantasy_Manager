"""
cap_projector_scenario_test.py — o cenário do cap projector é do TIME EXIBIDO (UX30).

Decisão do owner (11/12/2026, MAN-C2-REFINE, decisão 6 — fatia 0 do C2): trocar de time pelo
seletor começa de um cenário limpo, com o mesmo resultado de uma chegada direta àquele time.
O bug medido (F1 do UX28 e F1 do C2): `scenario` (rookies) e `keepState` (keep/corte) eram
estado de módulo que o `loadTeam` não limpava — o `/budget` do time B recebia os rookies
escolhidos para o A. A troca rápida A → B → A ainda podia terminar mostrando B, porque a carga
do time não tinha guarda de ordem.

Estratégia (nunca "passa calado"):
- **node disponível:** o `<script>` REAL do template roda no `vm` do node, com DOM falso e um
  `fetch` que registra cada pedido. Os casos conferem o corpo enviado ao `/budget` e os números
  da barra contra uma chegada direta (contexto novo). ⭐ **Controle positivo embutido:** o mesmo
  roteiro roda sobre uma cópia do template com o fix removido e PRECISA falhar — prova que o
  instrumento enxerga o defeito antes de o verde valer.
- **sempre:** camada estática — o `loadTeam` chama o reset, o reset zera os dois estados, e a
  carga tem guarda de ordem.

O servidor (`/budget`, `compose_budget`, `draft_budget`) não é exercitado aqui: o defeito era
QUAL cenário a tela enviava, não o cálculo.
"""

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE = BASE_DIR / "templates" / "cap_projector.html"
NODE = shutil.which("node")

_SCRIPT_RE = re.compile(r"\{% block scripts %\}\s*<script>(.*?)</script>", re.S)


# C3 fatia 3 (MAN-C3-F2C): metadados da projeção quando o modo é oferecido.
PROJ_META_JS = ('{"disponivel": true, "base_season": 2026, "target_season": 2027, '
                '"n_weeks": 13, "execucao": "14/12/2026", "texto": "TEXTO-ESTIMATIVA"}')


def _script_of(template_text: str, proj_meta: str = "null") -> str:
    m = _SCRIPT_RE.search(template_text)
    if not m:
        raise AssertionError("bloco <script> do cap_projector não encontrado")
    js = m.group(1)
    js = js.replace("{{ mode | tojson }}", '"projetado"')
    js = js.replace("{{ projecao | tojson }}", proj_meta)
    js = re.sub(r"\{\{.*?\}\}", "0", js)
    js = re.sub(r"\{%.*?%\}", "", js)
    return js


# Roteiro no node. Times de mentira: A = jogadores 1,2 ; B = 3,4,5. O /budget de mentira
# devolve números que dependem SÓ do corpo enviado — dois corpos iguais ⇒ barra igual.
_HARNESS = r"""
const vm = require('vm');
const fs = require('fs');
const SCRIPT = fs.readFileSync(process.argv[2], 'utf8');

const TEAMS = {
  A: [{id: 1, salary: 10}, {id: 2, salary: 20}],
  B: [{id: 3, salary: 5}, {id: 4, salary: 6}, {id: 5, salary: 7}],
};
const ROOKIES = [
  {sleeper_player_id: 'r1', name: 'R1', position: 'WR', espn_ref_value: 30, projected_salary: 36},
  {sleeper_player_id: 'r2', name: 'R2', position: 'RB', espn_ref_value: 10, projected_salary: 12},
];
const SAL = {r1: 36, r2: 12};
// C2 troca (MAN-C2-F2C): jogador de um 3º time que chega no cenário.
const FORA = {9: 40};

function player(p) {
  return {...p, name: 'P' + p.id, position: 'WR', nfl_team: 'X', contract_display: 'Ano 1/4',
          contract_year: 1, next_salary: p.salary, espn_ref_value: 0, espn_prov: false,
          acquisition_type: 'auction_draft', needs_review: false,
          // C2 fase 1 (MAN-C2-F2B): sem horizonte; marcas prontas do servidor
          last_year: false, delta: 0};
}

function makeEnv(initialTeam, rookies = ROOKIES) {
  const els = {};
  const el = (id) => els[id] || (els[id] = {
    id, innerHTML: '', textContent: '', className: '', style: {}, value: '',
    addEventListener() {}, dataset: {},
    classList: {toggle(c, on) { el(id)['cls_' + c] = on; }},
  });
  el('proj-team').value = initialTeam;
  const requests = [];
  const held = {};   // url -> [resolve fns] (cargas seguradas para o caso de corrida)
  const hold = new Set();
  function respond(url, opts) {
    if (url === '/api/cap_projector/rookies') return {rookies};
    const m = url.match(/^\/api\/cap_projector\/([^/?]+)(\/budget)?(\?projecao=1)?$/);
    const team = decodeURIComponent(m[1]);
    // C3 fatia 3: com `?projecao=1`, cada jogador vem com `proj` pronto do servidor.
    const projRow = (p) => m[3] ? {...p, proj: {piso: p.salary, estimativa: p.salary + 1,
      sobe: true, gatilho_texto: 'sobe se ESPN ≥ $4', sal_texto: 'TXT-SAL', avisos: [],
      sem_estimativa: false}} : p;
    if (!m[2]) return {team: {name: team}, players: TEAMS[team].map(player).map(projRow),
                       espn_status: null};
    const body = JSON.parse(opts.body);
    const inc = body.incoming_ids || [], out = body.out_ids || [];
    const sal = TEAMS[team].filter(p => body.kept_ids.includes(p.id) && !out.includes(p.id))
                           .reduce((s, p) => s + p.salary, 0)
              + body.rookie_sids.reduce((s, r) => s + SAL[r], 0)
              + inc.reduce((s, i) => s + FORA[i], 0);
    const n = body.kept_ids.filter(i => !out.includes(i)).length + body.rookie_sids.length + inc.length;
    const spots = Math.max(0, 22 - n);
    const extra = (inc.length || out.length) ? {
      incoming: inc.map(i => ({...player({id: i, salary: FORA[i]}), origin_team: 'C'})),
      out_ids: out, trade_links: [{team: 'C', url: '/trades?team_a=' + team + '&team_b=C'}]} : {};
    // UX15: os avisos vêm montados do servidor; o cliente só exibe.
    const avisos = sal > 200 ? [{tipo: 'over_cap', texto: 'estouro'}] : [];
    // C3 fatia 3: com `projecao: true`, a faixa vem pronta (textos e larguras).
    const proj = body.projecao ? {projecao: {disponivel: true, texto: 'TEXTO-ESTIMATIVA'},
      faixa: {textos: {folha: `piso $${sal} · estimativa $${sal + 5}`, restante: 'R', bid: 'B'},
              rotulo_folha: 'Folha 2027 (projeção)', barra: {piso_pct: 10, extra_pct: 3}}} : {};
    return {...extra, ...proj, avisos, team, cap_pct: sal / 2, shortfall: 0,
            scenario_count: body.rookie_sids.length,
            scenario_salary_total: body.rookie_sids.reduce((s, r) => s + SAL[r], 0),
            roster: {active: n, ir: 0, limit: 22, cut_needed: Math.max(0, n - 22)},
            budget: {keeper_salaries: sal, raw_budget: 200 - sal, empty_spots: spots,
                     usable_draft_budget: 200 - sal - Math.max(0, spots - 1),
                     min_required_for_spots: Math.max(0, spots - 1), salary_cap: 200,
                     over_cap: sal > 200, insufficient_budget: false,
                     cannot_fill_roster: false}};
  }
  const ctx = {
    console, Math, JSON, Set, Promise, parseInt, encodeURIComponent, decodeURIComponent,
    document: {getElementById: el, querySelector: () => null},
    renderPlayerPhoto: () => '', renderPlayerNameLink: (p) => p.name,
    escapeHtml: (v) => String(v), createPlayerSearch: () => null,
    formatLocalDT: () => '',
    fetch(url, opts) {
      requests.push({url, body: opts && opts.body ? JSON.parse(opts.body) : null});
      const data = respond(url, opts);
      const res = {json: () => Promise.resolve(data)};
      if (hold.has(url)) {
        return new Promise(r => { (held[url] = held[url] || []).push(() => r(res)); });
      }
      return Promise.resolve(res);
    },
  };
  vm.createContext(ctx);
  vm.runInContext(SCRIPT, ctx);
  const run = (code) => vm.runInContext(code, ctx);
  const budgets = (team) => requests.filter(q => q.url === `/api/cap_projector/${team}/budget`);
  const bar = () => ['proj-total', 'proj-remaining', 'proj-usable', 'proj-spots', 'proj-roster',
                     'rk-count', 'rk-cost'].map(k => el(k).textContent).join('|');
  return {run, requests, budgets, bar, el, hold, held};
}

const flush = async () => { for (let i = 0; i < 30; i++) await new Promise(r => setImmediate(r)); };
const lastBody = (env, team) => { const b = env.budgets(team); return b.length ? b[b.length - 1].body : null; };

(async () => {
  const out = {};

  // Referências: chegada direta (contexto novo) a A e a B.
  const directA = makeEnv('A'); await flush();
  const directB = makeEnv('B'); await flush();
  out.direct = {A: {body: lastBody(directA, 'A'), bar: directA.bar()},
                B: {body: lastBody(directB, 'B'), bar: directB.bar()}};

  // Caso 4 da validação — sem trocar de time o cenário funciona.
  const env = makeEnv('A'); await flush();
  env.run("toggleRookie('r1'); toggleRookie('r2'); toggleKeep(1);"); await flush();
  // C2 troca: um jogador de outro time chega e o P2 sai na troca.
  env.run("addIncoming({id: 9, name: 'P9'}); toggleOut(2);"); await flush();
  out.sameTeam = {body: lastBody(env, 'A'), bar: env.bar(),
                  incomingRows: env.el('incoming-rows').innerHTML.includes('SIMULAÇÃO'),
                  links: env.el('trade-links').innerHTML.includes('Montar troca com')};

  // Caso 1 — trocar para B.
  env.run("loadTeam('B')"); await flush();
  out.toB = {body: lastBody(env, 'B'), bar: env.bar(),
             boardHasRemove: env.el('rk-valued-wrap').innerHTML.includes('Remover'),
             scenarioSize: env.run('scenario.size')};

  // Casos 2 e 3 — voltar a A: sem rookies e sem o corte marcado antes.
  env.run("loadTeam('A')"); await flush();
  out.backToA = {body: lastBody(env, 'A'), bar: env.bar(),
                 rowCut: env.el('proj-table-wrap').innerHTML.includes('row-cut')};

  // Caso da corrida — A → B → A com a carga de B chegando por último.
  const race = makeEnv('A'); await flush();
  race.run("toggleRookie('r1');"); await flush();
  race.hold.add('/api/cap_projector/B');
  race.run("loadTeam('B')");
  race.run("loadTeam('A')"); await flush();
  (race.held['/api/cap_projector/B'] || []).forEach(f => f()); await flush();
  out.race = {team: race.run('teamData && teamData.team.name'), bar: race.bar(),
              lastBudgetUrl: race.requests.filter(q => q.url.endsWith('/budget')).pop().url};

  // C2 fase 1 (ajuste do owner): board de rookies nos dois estados.
  const vazio = makeEnv('A', []); await flush();
  out.boardEmpty = {board: vazio.el('rookie-board').style.display,
                    line: vazio.el('rookie-empty').style.display,
                    text: vazio.el('rookie-empty').textContent};
  out.boardFull = {board: directA.el('rookie-board').style.display,
                   line: directA.el('rookie-empty').style.display || 'none'};

  // C3 fatia 3 (MAN-C3-F2C): alternar o modo preserva o cenário; trocar de time zera.
  if (process.argv[3] === 'proj') {
    const pe = makeEnv('A'); await flush();
    pe.run("toggleRookie('r1'); toggleKeep(1);"); await flush();
    pe.run("addIncoming({id: 9, name: 'P9'}); toggleOut(2);"); await flush();
    const foto = {body: lastBody(pe, 'A'), bar: pe.bar()};
    pe.run("setModo(true)"); await flush();
    out.proj = {
      foto,
      body: lastBody(pe, 'A'), bar: pe.bar(),
      getUrl: pe.requests.filter(q => q.url.startsWith('/api/cap_projector/A?')).pop().url,
      table: pe.el('proj-table-wrap').innerHTML,
      label: pe.el('proj-total-label').textContent,
      nota: pe.el('proj-nota').textContent,
      zone: pe.el('rookie-zone').style.display,
      barra: [pe.el('proj-bar').style.width, pe.el('proj-bar-extra').style.width],
    };
    pe.run("setModo(false)"); await flush();
    out.proj.back = {body: lastBody(pe, 'A'), bar: pe.bar(),
                     zone: pe.el('rookie-zone').style.display,
                     table: pe.el('proj-table-wrap').innerHTML.includes('Gatilho')};
    pe.run("setModo(true)"); await flush();
    pe.run("loadTeam('B')"); await flush();
    out.proj.teamB = {body: lastBody(pe, 'B'),
                      url: pe.requests.filter(q => q.url.startsWith('/api/cap_projector/B') && !q.url.includes('/budget')).pop().url};
  }

  console.log(JSON.stringify(out));
})().catch(e => { console.error(e && e.stack || e); process.exit(3); });
"""


def _run(template_text: str, proj: bool = False) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        js = _script_of(template_text, PROJ_META_JS if proj else "null")
        (tmp / "script.js").write_text(js, encoding="utf-8")
        (tmp / "harness.js").write_text(_HARNESS, encoding="utf-8")
        r = subprocess.run([NODE, str(tmp / "harness.js"), str(tmp / "script.js")]
                           + (["proj"] if proj else []),
                           capture_output=True, text=True, encoding="utf-8", timeout=60)
    if r.returncode != 0:
        raise AssertionError(f"harness node falhou (rc={r.returncode}):\n{r.stderr}")
    return json.loads(r.stdout.strip().splitlines()[-1])


def _violations(out: dict) -> list:
    """Lista os critérios da validação que o resultado viola (vazia = comportamento correto)."""
    v = []
    d = out["direct"]
    if out["sameTeam"]["body"] != {"kept_ids": [2], "rookie_sids": ["r1", "r2"],
                                   "projected": True, "incoming_ids": [9], "out_ids": [2]}:
        v.append(f"sem troca: cenário não aplicado ({out['sameTeam']['body']})")
    if not (out["sameTeam"]["incomingRows"] and out["sameTeam"]["links"]):
        v.append("sem troca: grupo de chegadas ou link para /trades não apareceu")
    if out["toB"]["body"] != d["B"]["body"]:
        v.append(f"troca p/ B: corpo {out['toB']['body']} ≠ chegada direta {d['B']['body']}")
    if out["toB"]["bar"] != d["B"]["bar"]:
        v.append(f"troca p/ B: barra {out['toB']['bar']} ≠ chegada direta {d['B']['bar']}")
    if out["toB"]["scenarioSize"] != 0 or out["toB"]["boardHasRemove"]:
        v.append("troca p/ B: board ainda mostra rookies no cenário")
    if out["backToA"]["body"] != d["A"]["body"] or out["backToA"]["bar"] != d["A"]["bar"]:
        v.append(f"volta a A: {out['backToA']['body']} ≠ chegada direta {d['A']['body']}")
    if out["backToA"]["rowCut"]:
        v.append("volta a A: o corte marcado antes da troca sobreviveu")
    if out["race"]["team"] != "A" or out["race"]["bar"] != d["A"]["bar"]:
        v.append(f"corrida A→B→A: tela terminou em {out['race']['team']} "
                 f"({out['race']['bar']}) em vez de A ({d['A']['bar']})")
    return v


def _without_fix(text: str) -> str:
    """O template com o fix do UX30 removido — base do controle positivo."""
    mutated = text.replace("  resetScenario();\n  fetchTeam(name);", "  fetchTeam(name);")
    mutated = mutated.replace("      if (seq !== loadSeq) return;", "")
    assert mutated != text, "controle positivo não conseguiu remover o fix — o teste está cego"
    return mutated


class TestCenarioDoTime(unittest.TestCase):

    @unittest.skipUnless(NODE, "node ausente: camada comportamental NÃO rodou (só a estática)")
    def test_troca_de_time_comeca_limpa(self):
        v = _violations(_run(TEMPLATE.read_text(encoding="utf-8")))
        self.assertEqual(v, [], "\n".join(v))

    @unittest.skipUnless(NODE, "node ausente: controle positivo NÃO rodou")
    def test_controle_positivo_sem_fix_falha(self):
        v = _violations(_run(_without_fix(TEMPLATE.read_text(encoding="utf-8"))))
        joined = "\n".join(v)
        self.assertTrue(any("troca p/ B" in x for x in v), joined)
        self.assertTrue(any("volta a A" in x for x in v), joined)
        self.assertTrue(any("corrida" in x for x in v), joined)


class TestModoDeProjecao(unittest.TestCase):
    """C3 fatia 3 (MAN-C3-F2C, T1 e R-a): alternar fotografia ↔ projeção preserva corte,
    saída e chegada, esconde o board de rookies (estado guardado) e volta aos números da
    fotografia; trocar de time na projeção zera o cenário e mantém o modo."""

    @unittest.skipUnless(NODE, "node ausente: camada comportamental NÃO rodou")
    def test_alternar_preserva_o_cenario(self):
        out = _run(TEMPLATE.read_text(encoding="utf-8"), proj=True)["proj"]
        foto = out["foto"]["body"]
        self.assertNotIn("projecao", foto)              # fotografia: corpo de sempre
        self.assertEqual(foto["rookie_sids"], ["r1"])
        esperado = {**foto, "rookie_sids": [], "projecao": True}
        self.assertEqual(out["body"], esperado)
        self.assertTrue(out["getUrl"].endswith("?projecao=1"))
        self.assertIn("Gatilho de alta", out["table"])
        self.assertIn("TXT-SAL", out["table"])
        self.assertIn("SAI NA TROCA", out["table"])
        self.assertEqual(out["label"], "Folha 2027 (projeção)")
        self.assertEqual(out["nota"], "TEXTO-ESTIMATIVA")
        self.assertTrue(out["bar"].startswith("piso $"), out["bar"])
        self.assertEqual(out["zone"], "none")
        self.assertEqual(out["barra"], ["10%", "3%"])
        back = out["back"]
        self.assertEqual(back["body"], foto)
        self.assertEqual(back["bar"], out["foto"]["bar"])
        self.assertEqual(back["zone"], "")
        self.assertFalse(back["table"])
        self.assertEqual(out["teamB"]["body"]["kept_ids"], [3, 4, 5])
        self.assertEqual((out["teamB"]["body"]["incoming_ids"],
                          out["teamB"]["body"]["out_ids"]), ([], []))
        self.assertTrue(out["teamB"]["body"]["projecao"])
        self.assertTrue(out["teamB"]["url"].endswith("?projecao=1"))


class TestBoardDeRookies(unittest.TestCase):
    """C2 fase 1 (MAN-C2-F2B, ajuste do owner): sem classe capturada para o alvo, a seção
    de rookie draft encolhe para uma linha neutra, sem instrução de admin; com a classe,
    volta inteira."""

    @unittest.skipUnless(NODE, "node ausente: camada comportamental NÃO rodou")
    def test_dois_estados(self):
        out = _run(TEMPLATE.read_text(encoding="utf-8"))
        vazio, cheio = out["boardEmpty"], out["boardFull"]
        self.assertEqual((vazio["board"], vazio["line"]), ("none", "block"), vazio)
        self.assertIn("não capturada", vazio["text"])
        self.assertNotIn("Admin", vazio["text"])
        self.assertEqual((cheio["board"], cheio["line"]), ("block", "none"), cheio)

    def test_sem_instrucao_de_admin_no_template(self):
        self.assertNotIn("Capturar classe de rookies", TEMPLATE.read_text(encoding="utf-8"))


class TestGuardaEstatica(unittest.TestCase):
    """Roda sempre — a única camada quando o node falta."""

    def setUp(self):
        self.js = _script_of(TEMPLATE.read_text(encoding="utf-8"))

    def _body(self, name):
        m = re.search(r"function %s\(.*?\)\s*\{(.*?)\n\}" % name, self.js, re.S)
        self.assertIsNotNone(m, f"função {name} não encontrada")
        return m.group(1)

    def test_load_team_reinicia_o_cenario(self):
        self.assertIn("resetScenario();", self._body("loadTeam"))

    def test_reset_zera_rookies_e_keep_corte(self):
        body = self._body("resetScenario")
        self.assertIn("scenario.clear()", body)
        self.assertIn("keepState = {}", body)
        self.assertIn("scenarioSeq++", body)

    def test_carga_do_time_tem_guarda_de_ordem(self):
        # C3 fatia 3: a carga saiu para `fetchTeam` (reusada ao alternar o modo, sem
        # reiniciar o cenário); `loadTeam` = reinício + carga.
        self.assertIn("if (seq !== loadSeq) return;", self._body("fetchTeam"))
        self.assertIn("fetchTeam(name);", self._body("loadTeam"))

    def test_carga_inicial_depois_das_declaracoes(self):
        # o reset toca `scenario` de forma síncrona: chamar loadTeam antes do `const scenario`
        # cairia na zona morta temporal (ReferenceError na carga da página).
        decl = self.js.index("const scenario = new Set()")
        call = self.js.index("loadTeam(document.getElementById('proj-team').value)")
        self.assertGreater(call, decl)


if __name__ == "__main__":
    unittest.main(verbosity=2)

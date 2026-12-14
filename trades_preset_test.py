"""
trades_preset_test.py — jogadores pré-selecionados na tela de trades (UX15, MAN-UX15).

Decisões do owner protegidas aqui (14/12/2026):

- **D2:** `?player_a=<id>&player_b=<id>`, repetíveis por lado, validados no servidor pelo
  MESMO mecanismo das picks (M9-FIX): o jogador existe, não está dropado e pertence ao time
  pré-selecionado daquele lado (comparação por id). O que falhar é ignorado em silêncio —
  sem erro e sem seleção. Sem time no lado, nada é marcado.
- **Sem pré-seleção, a tela é a de hoje:** os atributos novos ficam vazios, e parâmetros de
  jogador inválidos dão HTML idêntico ao da página sem eles.
- **Simulação pura:** abrir a tela com pré-seleção não escreve nada.
- **Perfil do jogador:** o botão "Propor Trade" leva o jogador (`player_b`).
- **Cliente:** o `<script>` REAL do `trades.html` roda no node com DOM falso — os ids do
  atributo viram checkboxes marcados em `selected.players[lado]` e o atributo é consumido.
  ⭐ Controle positivo: sem o bloco do UX15 no template, o mesmo roteiro PRECISA falhar.
  Sem node, o caso do cliente é PULADO com aviso (a camada estática roda sempre).
"""

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE = BASE_DIR / "templates" / "trades.html"
NODE = shutil.which("node")

CASA = "Cangaceiros da Colina"
PIT = "Pitbull do Samba"


class _Base(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        from flask import Flask
        from flask_login import LoginManager
        from models import db, User
        cls.app = Flask(__name__, template_folder="templates", static_folder="static")
        cls.app.config.update(SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
                              SQLALCHEMY_TRACK_MODIFICATIONS=False, TESTING=True,
                              SECRET_KEY="t")
        db.init_app(cls.app)
        lm = LoginManager()
        lm.init_app(cls.app)
        lm.user_loader(lambda uid: db.session.get(User, int(uid)))
        from timeutil import utc_iso
        cls.app.jinja_env.filters["utc_iso"] = utc_iso
        # Logado, a navbar do base.html aponta para todos os blueprints: registra os do app.
        import importlib
        for mod, bp in (("routes.auth", "auth_bp"), ("routes.trades", "trades_bp"),
                        ("routes.roster", "roster_bp"), ("routes.salary", "salary_bp"),
                        ("routes.picks", "picks_bp"), ("routes.auction", "auction_bp"),
                        ("routes.admin", "admin_bp"), ("routes.offseason", "offseason_bp"),
                        ("routes.league", "league_bp"), ("routes.draft_import", "draft_import_bp"),
                        ("routes.cuts", "cuts_bp"), ("routes.late_drop", "late_drop_bp")):
            cls.app.register_blueprint(getattr(importlib.import_module(mod), bp))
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
        from models import db, Team, Player, User, set_config
        db.session.remove()
        db.drop_all()
        db.create_all()
        set_config("current_season", "2026")
        self.casa, self.pit = Team(name=CASA), Team(name=PIT)
        self.rafa = Team(name="rafaelferreirap")
        db.session.add_all([self.casa, self.pit, self.rafa])
        db.session.commit()

        def add(name, team, sal, dropped=False, ir=False):
            p = Player(name=name, position="WR", team_id=team.id, salary=sal,
                       contract_year=1, acquisition_type="auction_draft",
                       is_dropped=dropped, is_on_ir=ir)
            db.session.add(p)
            return p
        self.harrison = add("Marvin Harrison", self.casa, 42)
        self.outro = add("Outro Casa", self.casa, 10)
        self.chase = add("Ja'Marr Chase", self.pit, 59)
        self.pit_ir = add("IR Pit", self.pit, 5, ir=True)
        self.drop = add("Dropado Pit", self.pit, 3, dropped=True)
        self.bijan = add("Bijan Robinson", self.rafa, 63)
        self.user = User(email="owner@example.invalid", name="Owner", team_id=self.casa.id)
        db.session.add(self.user)
        db.session.commit()
        with self.client.session_transaction() as s:
            s["_user_id"] = str(self.user.id)
            s["_fresh"] = True

    def page(self, query=""):
        r = self.client.get("/trades" + query)
        self.assertEqual(r.status_code, 200)
        return r.get_data(as_text=True)

    @staticmethod
    def attrs(html):
        out = {}
        for lado in ("a", "b"):
            m = re.search(rf'data-preset-players-{lado}="([^"]*)"', html)
            out[lado] = m.group(1) if m else None
        return out


class TestServidor(_Base):

    def test_sem_parametro_de_jogador_atributos_vazios(self):
        html = self.page()
        self.assertEqual(self.attrs(html), {"a": "", "b": ""})
        html = self.page(f"?team_a={CASA}&team_b={PIT}")
        self.assertEqual(self.attrs(html), {"a": "", "b": ""})
        # M14 e M9-FIX intocados
        self.assertIn(f'data-preset="{CASA}"', html)
        self.assertIn('data-preset-pick-a=""', html)

    def test_jogadores_validos_nos_dois_lados(self):
        q = (f"?team_a={CASA}&team_b={PIT}&player_b={self.chase.id}&player_b={self.pit_ir.id}"
             f"&player_a={self.harrison.id}")
        self.assertEqual(self.attrs(self.page(q)),
                         {"a": str(self.harrison.id), "b": f"{self.chase.id},{self.pit_ir.id}"})

    def test_invalidos_sao_ignorados_em_silencio(self):
        casos = {
            "de outro time": f"&player_b={self.bijan.id}",
            "do lado errado": f"&player_b={self.harrison.id}",
            "dropado": f"&player_b={self.drop.id}",
            "inexistente": "&player_b=999999",
            "não numérico": "&player_b=abc",
        }
        base = self.page(f"?team_a={CASA}&team_b={PIT}")
        for nome, extra in casos.items():
            with self.subTest(nome):
                html = self.page(f"?team_a={CASA}&team_b={PIT}{extra}")
                self.assertEqual(self.attrs(html), {"a": "", "b": ""})
                self.assertEqual(html, base, "parâmetro inválido mudou a página")

    def test_lado_sem_time_nao_marca(self):
        self.assertEqual(self.attrs(self.page(f"?team_a={CASA}&player_b={self.chase.id}")),
                         {"a": "", "b": ""})

    def test_repetido_entra_uma_vez(self):
        q = f"?team_a={CASA}&team_b={PIT}&player_b={self.chase.id}&player_b={self.chase.id}"
        self.assertEqual(self.attrs(self.page(q))["b"], str(self.chase.id))

    def test_abrir_com_preselecao_nao_escreve(self):
        from sqlalchemy import event
        from models import db
        escritas = []

        def _flush(session, ctx, inst):
            if session.new or session.dirty or session.deleted:
                escritas.append(1)
        event.listen(db.session, "before_flush", _flush)
        try:
            with mock.patch.object(db.session, "commit",
                                   side_effect=AssertionError("commit ao abrir /trades")):
                self.page(f"?team_a={CASA}&team_b={PIT}&player_b={self.chase.id}"
                          f"&player_a={self.harrison.id}")
        finally:
            event.remove(db.session, "before_flush", _flush)
        self.assertEqual(escritas, [])


class TestPerfil(_Base):

    def test_botao_do_perfil_leva_o_jogador(self):
        r = self.client.get(f"/player/{self.chase.id}")
        self.assertEqual(r.status_code, 200)
        html = r.get_data(as_text=True)
        m = re.search(r'href="(/trades\?[^"]+)"', html)
        self.assertIsNotNone(m, "botão de trade ausente no perfil")
        from urllib.parse import parse_qs, urlparse
        q = parse_qs(urlparse(m.group(1).replace("&amp;", "&")).query)
        self.assertEqual(q, {"team_a": [CASA], "team_b": [PIT], "player_b": [str(self.chase.id)]})
        # e o link abre a tela com ele pré-marcado
        self.assertEqual(self.attrs(self.page("?" + urlparse(m.group(1).replace("&amp;", "&")).query)),
                         {"a": "", "b": str(self.chase.id)})


# ── Cliente: o <script> real no node ─────────────────────────────────────────

_SCRIPT_RE = re.compile(r"\{% block scripts %\}\s*<script>(.*?)</script>", re.S)

_HARNESS = r"""
const vm = require('vm');
const fs = require('fs');
const SCRIPT = fs.readFileSync(process.argv[2], 'utf8');
const PRESET = JSON.parse(process.argv[3]);
const ROSTERS = {CASA: [{id: 1}, {id: 2}], PIT: [{id: 3}, {id: 4}]};
const els = {}; const listeners = {};
const el = (id) => els[id] || (els[id] = {id, innerHTML: '', textContent: '', style: {},
  dataset: {}, options: [], selectedIndex: 0, value: '',
  querySelector(sel) {
    const m = sel.match(/data-(player|pick)-id="(\d+)"/);
    if (!m || !this.innerHTML.includes(`data-${m[1]}-id="${m[2]}"`)) return null;
    return (this._cb = this._cb || {})[sel] || (this._cb[sel] = {checked: false});
  }});
const layout = {dataset: {presetPickA: '', presetPickB: '',
                          presetPlayersA: PRESET.a, presetPlayersB: PRESET.b}};
el('sel-a').dataset.preset = 'CASA'; el('sel-b').dataset.preset = 'PIT';
const ctx = {
  console, Math, JSON, Set, Promise, parseInt, encodeURIComponent, setTimeout,
  document: {getElementById: el, querySelector: (s) => s === '.trade-layout' ? layout : null,
             addEventListener: (ev, fn) => { (listeners[ev] = listeners[ev] || []).push(fn); }},
  renderPlayerPhoto: () => '', escapeHtml: (v) => String(v), formatLocalDT: () => '',
  fetch(url) {
    let data = {};
    const m = url.match(/^\/api\/roster\/by_name\/(.+)$/);
    if (m) data = ROSTERS[decodeURIComponent(m[1])].map(p => ({...p, name: 'P' + p.id,
      position: 'WR', nfl_team: 'X', salary: 1, contract_display: 'Ano 1/4', sleeper_player_id: null}));
    else if (url.startsWith('/api/picks')) data = [];
    else if (url === '/api/teams') data = [];
    return Promise.resolve({ok: true, json: () => Promise.resolve(data)});
  },
};
vm.createContext(ctx);
vm.runInContext(SCRIPT, ctx);
(async () => {
  // sel.value = preset precisa "pegar": o select falso aceita qualquer valor
  (listeners['DOMContentLoaded'] || []).forEach(fn => fn());
  for (let i = 0; i < 40; i++) await new Promise(r => setImmediate(r));
  const sel = vm.runInContext('({a: [...selected.players.a], b: [...selected.players.b]})', ctx);
  console.log(JSON.stringify({sel, rest: {a: layout.dataset.presetPlayersA, b: layout.dataset.presetPlayersB}}));
})().catch(e => { console.log(JSON.stringify({erro: String(e && e.stack || e)})); });
"""


def _script_of(text):
    m = _SCRIPT_RE.search(text)
    if not m:
        raise AssertionError("bloco <script> do trades.html não encontrado")
    js = re.sub(r"\{\{.*?\}\}", "0", m.group(1))
    return re.sub(r"\{%.*?%\}", "", js)


def _rodar_no_node(template_text, preset):
    with tempfile.TemporaryDirectory() as d:
        s = Path(d) / "s.js"
        h = Path(d) / "h.js"
        s.write_text(_script_of(template_text), encoding="utf-8")
        h.write_text(_HARNESS, encoding="utf-8")
        r = subprocess.run([NODE, str(h), str(s), json.dumps(preset)], capture_output=True,
                           text=True, encoding="utf-8", timeout=60)
    linhas = [l for l in r.stdout.splitlines() if l.startswith("{")]
    if not linhas:
        raise AssertionError(f"harness sem saída: {r.stdout}\n{r.stderr}")
    return json.loads(linhas[-1])


class TestCliente(unittest.TestCase):

    def test_estatico_atributo_consumido_e_checkbox_identificavel(self):
        js = _script_of(TEMPLATE.read_text(encoding="utf-8"))
        self.assertIn('data-player-id="${p.id}"', js)
        self.assertIn("presetPlayers${side.toUpperCase()}", js)
        self.assertIn("layoutP.dataset[presetKey] = ''", js)

    @unittest.skipUnless(NODE, "node ausente — caso do cliente PULADO (camada estática roda)")
    def test_script_real_marca_os_presets(self):
        texto = TEMPLATE.read_text(encoding="utf-8")
        out = _rodar_no_node(texto, {"a": "1", "b": "3,4"})
        self.assertNotIn("erro", out, out.get("erro"))
        self.assertEqual(out["sel"], {"a": [1], "b": [3, 4]})
        self.assertEqual(out["rest"], {"a": "", "b": ""})
        # sem preset: nada marcado (a tela de hoje)
        vazio = _rodar_no_node(texto, {"a": "", "b": ""})
        self.assertEqual(vazio["sel"], {"a": [], "b": []})

    @unittest.skipUnless(NODE, "node ausente")
    def test_controle_positivo_sem_o_bloco_do_ux15_falha(self):
        texto = TEMPLATE.read_text(encoding="utf-8").replace("\r\n", "\n")
        ini = texto.index("      // UX15: se veio ?player_")
        fim = texto.index("      updateDynastyBar();", ini)
        sem_fix = texto[:ini] + texto[fim:]
        out = _rodar_no_node(sem_fix, {"a": "1", "b": "3,4"})
        self.assertNotIn("erro", out, out.get("erro"))
        self.assertNotEqual(out["sel"], {"a": [1], "b": [3, 4]},
                            "controle positivo: o harness não enxerga a falta do fix")


if __name__ == "__main__":
    unittest.main(verbosity=2)

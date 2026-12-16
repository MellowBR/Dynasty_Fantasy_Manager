"""
confrontos_tela_test.py — SEA26-3 fatia 2 (MAN-SEA26-3-F2B): rota, leitura e página da
tela de confrontos.

Sem rede: a "API do Sleeper" é a fixture congelada da fatia 1
(`sea26_confrontos_fixtures_2026.json`), servida por URL por `fonte_fixture`, que também
conta as chamadas (prova do cache). O banco é SQLite em memória.

  * acesso: sem login vai ao login; usuário comum logado abre;
  * semana 15: faixa na ordem (principal antes da consolação) e folgas pelo nome;
  * 10 titulares na ordem da escalação; posição vazia sem erro;
  * semana 14: totais reais visíveis;
  * total projetado = soma das projeções exibidas; a marca segue o maior número;
  * Sleeper fora do ar, lento ou parcial: página 200 com aviso;
  * cache: a segunda abertura não refaz chamadas; "Atualizar" refaz;
  * a página não escreve no banco; guardas da leitura única.

Uso: python confrontos_tela_test.py
"""
import ast
import copy
import json
import re
import unittest
from pathlib import Path
from unittest import mock

import requests

ROOT = Path(__file__).resolve().parent
FIX = json.loads((ROOT / "sea26_confrontos_fixtures_2026.json").read_text(encoding="utf-8"))
ESTADO = {"week": 15, "display_week": 15, "season": "2026", "season_type": "regular"}
SLOTS = ["QB", "RB", "RB", "WR", "WR", "WR", "TE", "FLEX", "K", "DEF"]


def fonte_fixture(fix=FIX, estado=ESTADO, matchups_extra=None):
    """Substituto de `confrontos_leitura._http_json`: responde pela URL com a fixture.
    Semana fora da fixture → lista vazia (não publicada). Conta as chamadas em `.urls`.
    Também usado pela sonda visual (preparo `confrontos_fixture`)."""
    semanas = {int(k): v for k, v in fix["semanas"].items()}
    extra = matchups_extra or {}

    def _http_json(url):
        fonte.urls.append(url)
        caminho = url.split("?", 1)[0]
        if caminho.endswith("/state/nfl"):
            return copy.deepcopy(estado)
        m = re.search(r"/matchups/(\d+)$", caminho)
        if m:
            w = int(m.group(1))
            return copy.deepcopy(extra.get(w) or semanas.get(w, {}).get("matchups") or [])
        m = re.search(r"/projections/nfl/\d+/(\d+)$", caminho)
        if m:
            return copy.deepcopy(semanas.get(int(m.group(1)), {}).get("projecoes") or [])
        if re.search(r"/stats/nfl/regular/\d+$", caminho):
            return copy.deepcopy(fix["temporada"])
        for fim, chave in (("/users", "users"), ("/rosters", "rosters"),
                           ("/winners_bracket", "winners_bracket"),
                           ("/losers_bracket", "losers_bracket")):
            if caminho.endswith(fim):
                return copy.deepcopy(fix[chave])
        if re.search(r"/league/\d+$", caminho):
            return copy.deepcopy(fix["league"])
        raise requests.HTTPError(f"404 {url}")

    fonte = _http_json
    fonte.urls = []
    return fonte


def semana15_com_roster12():
    """Semana 15 com o roster 12 (folga, sem K e sem DEF) pareado com o 7 (outra folga),
    para a posição vazia aparecer numa tabela."""
    ms = copy.deepcopy(FIX["semanas"]["15"]["matchups"])
    for m in ms:
        if m["roster_id"] in (12, 7):
            m["matchup_id"] = 50
    return ms


# ── extração do HTML ─────────────────────────────────────────────────────────

def _texto(html):
    return re.sub(r"<[^>]+>", "", html).strip()


def nomes_faixa(html):
    return [_texto(x) for x in re.findall(r'<span class="cf-item-nome">(.*?)</span>', html)]


def folgas(html):
    return [_texto(x) for x in re.findall(r'<span class="cf-folga">(.*?)</span>', html)]


def linhas_titulares(html):
    corpo = html.split('<tbody class="cf-reservas">')[0]
    return re.findall(r'<tr class="cf-linha">(.*?)</tr>', corpo, re.S)


def celulas(linha, classe):
    return [_texto(x) for x in re.findall(
        r'<td class="cf-num %s[^"]*">(.*?)</td>' % classe, linha, re.S)]


def destaques(html):
    """Número em destaque do cabeçalho (o total real), na ordem dos times."""
    return [_texto(x) for x in re.findall(r'<div class="cf-total-real"[^>]*>(.*?)</div>', html)]


def projetados(html):
    """Total projetado na posição menor do cabeçalho, na ordem dos times."""
    return [re.sub(r"^projetado\s+|\s*\(parcial\)$", "", _texto(x)) for x in
            re.findall(r'<div class="cf-total-proj"[^>]*>(.*?)</div>', html, re.S)]


def destaques_reservas(html):
    corpo = html.split('<tbody class="cf-reservas">')[1] if 'cf-reservas"' in html else ""
    return [_texto(x) for x in re.findall(r'<span class="cf-supera-txt"[^>]*>(.*?)</span>', corpo)]


def _f(x):
    if x in ("BYE", "IR"):
        return 0.0                                   # rótulo no lugar do número; conta zero
    return None if x == "—" else float(x)


class _Base(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        import importlib
        from flask import Flask
        from models import db
        from routes.auth import init_auth
        cls.app = Flask(__name__, template_folder="templates", static_folder="static")
        cls.app.config.update(SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
                              SQLALCHEMY_TRACK_MODIFICATIONS=False, TESTING=True,
                              SECRET_KEY="t")
        db.init_app(cls.app)
        init_auth(cls.app)
        from timeutil import utc_iso
        cls.app.jinja_env.filters["utc_iso"] = utc_iso
        for mod, bp in (("routes.auth", "auth_bp"), ("routes.trades", "trades_bp"),
                        ("routes.roster", "roster_bp"), ("routes.salary", "salary_bp"),
                        ("routes.picks", "picks_bp"), ("routes.auction", "auction_bp"),
                        ("routes.admin", "admin_bp"), ("routes.offseason", "offseason_bp"),
                        ("routes.league", "league_bp"), ("routes.draft_import", "draft_import_bp"),
                        ("routes.cuts", "cuts_bp"), ("routes.late_drop", "late_drop_bp"),
                        ("routes.confrontos", "confrontos_bp")):
            cls.app.register_blueprint(getattr(importlib.import_module(mod), bp))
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
        import confrontos_leitura
        from models import db, Team, User
        db.session.remove()
        db.drop_all()
        db.create_all()
        t = Team(name="Cangaceiros da Colina", sleeper_roster_id=5)
        db.session.add(t)
        db.session.flush()
        u = User(email="comum@example.com", name="Comum", team_id=t.id, is_admin=False)
        db.session.add(u)
        db.session.commit()
        self.uid = u.id
        confrontos_leitura.limpar_cache()
        from flask import g
        g.pop("_login_user", None)      # o contexto da classe guarda o usuário entre testes
        self.fonte = fonte_fixture()
        self.patches = [mock.patch.object(confrontos_leitura, "_http_json", self.fonte),
                        mock.patch.object(confrontos_leitura, "_pool",
                                          lambda: FIX["pool"])]
        for p in self.patches:
            p.start()
        self.client = self.app.test_client()

    def tearDown(self):
        for p in self.patches:
            p.stop()

    def logar(self):
        with self.client.session_transaction() as s:
            s["_user_id"] = str(self.uid)
            s["_fresh"] = True

    def abrir(self, qs=""):
        self.logar()
        r = self.client.get("/confrontos" + qs)
        self.assertEqual(r.status_code, 200, r.status_code)
        return r.get_data(as_text=True)

    def trocar_fonte(self, f):
        import confrontos_leitura
        self.patches[0].stop()
        self.patches[0] = mock.patch.object(confrontos_leitura, "_http_json", f)
        self.patches[0].start()


# ── acesso ───────────────────────────────────────────────────────────────────

class TestAcesso(_Base):
    def test_sem_login_vai_ao_login(self):
        self.abrir()                                   # alguém logado antes, no mesmo processo
        self.fonte.urls.clear()
        from flask import g
        g.pop("_login_user", None)
        anonimo = self.app.test_client()
        r = anonimo.get("/confrontos")
        self.assertEqual(r.status_code, 302)
        self.assertIn("/login", r.headers["Location"])
        self.assertEqual(self.fonte.urls, [])          # nem lê o Sleeper

    def test_usuario_comum_abre(self):
        html = self.abrir()
        self.assertIn('id="cf-confronto"', html)

    def test_menu_tem_a_entrada(self):
        html = self.abrir()
        self.assertIn('href="/confrontos"', html)


# ── semana 15 ────────────────────────────────────────────────────────────────

class TestSemana15(_Base):
    def test_padrao_e_a_semana_corrente(self):
        html = self.abrir()
        self.assertIn('<option value="15" selected>15 (atual)</option>', html)

    def test_faixa_principal_antes_da_consolacao(self):
        html = self.abrir()
        self.assertEqual(nomes_faixa(html), [
            "AlexTheDawg", "Trust The Process",
            "Amigos do Efton Chism III", "Vila Gugu Fc",
            "Julia Mendes", "Cangaceiros da Colina",
            "mongoloides a carreta", "rafaelferreirap"])
        rotulos = [_texto(x) for x in re.findall(r'cf-grupo-rotulo">(.*?)</div>', html)]
        self.assertEqual(rotulos, ["Chave principal", "Consolação"])

    def test_folgas_so_pelo_nome(self):
        html = self.abrir()
        self.assertEqual(folgas(html), ["Pitbull do Samba 🏆🥇", "Tropa da LIDERANÇA🏆",
                                        "Haliburton Time!", "ESPN FANTASY LEAGUE"])
        # sem escalação de quem folga
        for nome in ("Tropa da LIDERANÇA", "Pitbull do Samba"):
            self.assertNotIn(f'cf-time-nome">{nome}', html)

    def test_primeiro_confronto_selecionado_e_dez_titulares(self):
        html = self.abrir()
        nomes = re.findall(r'cf-time-nome">(.*?)</div>', html)
        self.assertEqual(nomes, ["AlexTheDawg", "Trust The Process"])
        linhas = linhas_titulares(html)
        self.assertEqual([_texto(re.search(r'cf-slot-nome">(.*?)</span>', l).group(1))
                          for l in linhas], SLOTS)
        # Ajuste do owner: real em destaque (traço antes dos jogos), projetado embaixo.
        self.assertEqual(destaques(html), ["—", "—"])
        self.assertEqual(projetados(html), ["127.29", "146.16"])

    def test_alternar_confronto(self):
        ms = FIX["semanas"]["15"]["matchups"]
        mid = next(m["matchup_id"] for m in ms if m["roster_id"] == 5)
        html = self.abrir(f"?semana=15&m={mid}")
        nomes = re.findall(r'cf-time-nome">(.*?)</div>', html)
        self.assertEqual(nomes, ["Julia Mendes", "Cangaceiros da Colina"])

    def test_posicao_vazia_sem_erro(self):
        self.trocar_fonte(fonte_fixture(matchups_extra={15: semana15_com_roster12()}))
        html = self.abrir("?semana=15&m=50")
        linhas = linhas_titulares(html)
        self.assertEqual(len(linhas), 10)
        vazios = [i for i, l in enumerate(linhas) if "Vazio" in l]
        self.assertEqual(vazios, [8, 9])               # K e DEF
        self.assertIn("(parcial)", html)

    def test_projecao_e_marca_por_linha(self):
        ids = sorted({m["matchup_id"] for m in FIX["semanas"]["15"]["matchups"]
                      if m["matchup_id"] is not None})
        self.assertEqual(len(ids), 4)
        for mid in ids:
            html = self.abrir(f"?semana=15&m={mid}")
            self.assertIn(f'data-matchup="{mid}"', html)
            self._confere_coerencia(html, real=False)

    def _confere_coerencia(self, html, real):
        linhas = linhas_titulares(html)
        classe = "cf-real" if real else "cf-proj"
        soma_a = soma_b = 0.0
        for l in linhas:
            a, b = (_f(x) for x in celulas(l, classe))
            soma_a += a or 0
            soma_b += b or 0
            slot = re.search(r'<td class="cf-slot">(.*?)</td>', l, re.S).group(1)
            if a is None or b is None:
                self.assertNotIn("cf-marca", slot)
            elif a > b:
                self.assertIn("◀", slot)
            elif b > a:
                self.assertIn("▶", slot)
            else:
                self.assertIn(">=<", slot)
        tot = re.search(r'<tr class="cf-totais">(.*?)</tr>', html, re.S).group(1)
        ta, tb = (_f(x) for x in celulas(tot, classe))
        self.assertAlmostEqual(ta, round(soma_a, 2), places=2)
        self.assertAlmostEqual(tb, round(soma_b, 2), places=2)
        self.assertGreater(len(linhas), 0)


class TestSemana14(_Base):
    def test_totais_reais_visiveis(self):
        html = self.abrir("?semana=14")
        texto = _texto(html)
        self.assertIn("152.34", texto)
        self.assertIn("179.88", texto)
        rotulos = [_texto(x) for x in re.findall(r'cf-grupo-rotulo">(.*?)</div>', html)]
        self.assertEqual(rotulos, ["Temporada regular"])
        self.assertEqual(len(nomes_faixa(html)), 12)
        self.assertEqual(folgas(html), [])

    def test_cabecalho_com_total_real_e_marca_pelo_real(self):
        ms = FIX["semanas"]["14"]["matchups"]
        mid = next(m["matchup_id"] for m in ms if m["roster_id"] == 1)
        html = self.abrir(f"?semana=14&m={mid}")
        self.assertEqual(sorted(destaques(html)), ["152.34", "179.88"])
        TestSemana15._confere_coerencia(self, html, real=True)
        for mid in sorted({m["matchup_id"] for m in ms}):
            TestSemana15._confere_coerencia(self, self.abrir(f"?semana=14&m={mid}"), real=True)


class TestAjusteOwner(_Base):
    """MAN-SEA26-3-F2B-AJUSTE: cabeçalho fixo (real em destaque, projetado embaixo) e
    reservas que superam titulares — a decisão vem do núcleo, o template só exibe."""

    def _mid(self, semana, roster_id):
        return next(m["matchup_id"] for m in FIX["semanas"][str(semana)]["matchups"]
                    if m["roster_id"] == roster_id)

    def test_semana14_cangaceiros_trust(self):
        html = self.abrir(f"?semana=14&m={self._mid(14, 5)}")
        nomes = re.findall(r'cf-time-nome">(.*?)</div>', html)
        self.assertEqual(nomes, ["Cangaceiros da Colina", "Trust The Process"])
        self.assertEqual(destaques(html), ["120.04", "146.84"])
        # a captura do owner (produção) mostrava 113.52; a fixture e a API hoje dão 113.53,
        # que é a soma exata das dez projeções exibidas.
        self.assertEqual(projetados(html), ["113.53", "132.62"])

    def test_mesmo_lugar_em_qualquer_semana(self):
        for qs in ("?semana=14", "?semana=15"):
            html = self.abrir(qs)
            self.assertEqual(len(destaques(html)), 2)
            self.assertEqual(len(projetados(html)), 2)
            self.assertNotIn("Real ", _texto(html.split('class="cf-cabecalho"')[1]
                                             .split('class="cf-tabela-wrap"')[0]))

    def test_reserva_destacado_nomeia_titular_e_vaga(self):
        html = self.abrir(f"?semana=15&m={self._mid(15, 9)}")
        txt = destaques_reservas(html)
        self.assertIn("≥ Tre Tucker · FLEX", txt)                 # Woody Marks (RB)
        self.assertIn("≥ Philadelphia Eagles · DEF", txt)         # Kansas City
        self.assertIn("≥ Adonai Mitchell · WR", txt)              # Caleb Douglas
        self.assertEqual(len(txt), 3)
        self.assertEqual(html.count("cf-supera-nome"), 3)

    def test_semana_jogada_compara_pelo_real(self):
        html = self.abrir(f"?semana=14&m={self._mid(14, 5)}")
        self.assertIn("≥ Marvin Harrison · WR", destaques_reservas(html))  # Ted Hurst 25.5

    def test_banco_exibido_por_posicao(self):
        ordem = ["QB", "RB", "WR", "TE", "K", "DEF"]
        html = self.abrir(f"?semana=14&m={self._mid(14, 5)}")
        corpo = html.split('<tbody class="cf-reservas">')[1]
        linhas = re.findall(r'<tr class="cf-linha cf-linha-reserva">(.*?)</tr>', corpo, re.S)
        for lado in (0, 1):                            # antes e depois da coluna central
            pos = [p for l in linhas for p in re.findall(
                r'pos-badge pos-(\w*)"', l.split('<td class="cf-slot">')[lado])]
            self.assertEqual(pos, sorted(pos, key=lambda p: ordem.index(p) if p in ordem else 6))
            self.assertGreater(len(pos), 5)
        nomes = [_texto(x) for x in re.findall(r'<span class="cf-nome">(.*?)</span>', corpo)]
        self.assertLess(nomes.index("Ted Hurst"), nomes.index("Germie Bernard"))
        self.assertLess(nomes.index("Drake Maye"), nomes.index("Tank Bigsby"))

    def test_semana14_bye_ir_no_html(self):
        html = self.abrir(f"?semana=14&m={self._mid(14, 5)}")
        self.assertEqual(destaques(html), ["120.04", "146.84"])     # totais não mudam
        linhas = linhas_titulares(html)
        k = linhas[8]                                 # vaga K: Trust The Process (lado b)
        lado_b = k.split('<td class="cf-slot">')[1]
        self.assertIn("Brandon Aubrey", lado_b)
        self.assertEqual(lado_b.count('<span class="cf-ausencia">BYE</span>'), 2)
        self.assertEqual(lado_b.count("cf-ausente"), 3)            # nome, real e projeção
        self.assertNotIn("0.00", re.sub(r"<td class=\"cf-num\">.*?</td>", "", lado_b))
        corpo = html.split('<tbody class="cf-reservas">')[1]
        self.assertGreater(corpo.count('<span class="cf-ausencia">IR</span>'), 0)
        # Maye (Out) e Lloyd (sem status) não são BYE nem IR: o NE e o GB jogam.
        for nome in ("Drake Maye", "MarShawn Lloyd"):
            linha = next(l for l in corpo.split("<tr ") if nome in l)
            lado = linha.split('<td class="cf-slot">')[0 if linha.index(nome) <
                                                       linha.index('cf-slot"') else 1]
            self.assertNotIn("cf-ausencia", lado)

    def test_projetado_com_numero_maior_no_mesmo_lugar(self):
        for qs in ("?semana=14", "?semana=15"):
            html = self.abrir(qs)
            self.assertEqual(len(re.findall(r'class="cf-total-proj-num"', html)), 2)
            cab = html.split('class="cf-cabecalho"')[1].split('class="cf-tabela-wrap"')[0]
            self.assertLess(cab.index("cf-total-real"), cab.index("cf-total-proj"))

    def test_destaque_em_negrito_sem_fundo(self):
        """AJUSTE4: reserva destacado em negrito (nome e números), filete só no nome, sem
        fundo; os demais reservas em peso normal; BYE/IR nunca em negrito."""
        html = self.abrir(f"?semana=14&m={self._mid(14, 5)}")
        corpo = html.split('<tbody class="cf-reservas">')[1]
        linhas = re.findall(r'<tr class="cf-linha cf-linha-reserva">(.*?)</tr>', corpo, re.S)
        negritos = []
        for l in linhas:
            for lado in l.split('<td class="cf-slot">'):
                nome = re.search(r'<span class="cf-nome">(.*?)</span>', lado)
                tds = re.findall(r'<td class="([^"]*)"', lado)
                sup = [c for c in tds if "cf-supera" in c.split()]
                if sup:
                    negritos.append(_texto(nome.group(1)))
                    self.assertEqual(len(sup), 6)                 # nome + 5 números
                    self.assertEqual(sum("cf-supera-nome" in c for c in tds), 1)
                if any("cf-ausente" in c.split() for c in tds):
                    self.assertEqual(sup, [])
        self.assertEqual(sorted(negritos), ["Caleb Douglas", "Ted Hurst"])
        css = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
        regras = re.findall(r"\.cf-linha-reserva td\.cf-supera[^{]*\{([^}]*)\}", css)
        self.assertTrue(regras)
        self.assertTrue(all("background" not in r for r in regras))
        self.assertIn("font-weight: 700", regras[0])
        self.assertRegex(css, r"\.cf-linha-reserva \.cf-nome \{ font-weight: 400; \}")

    # ── AJUSTE5: cores de posição no destaque ───────────────────────────────

    def _cores(self, html):
        """{nome do reserva destacado: (posição da barra, posição do texto)}."""
        corpo = html.split('<tbody class="cf-reservas">')[1]
        out = {}
        for td in re.findall(r'<td class="[^"]*cf-supera-nome[^"]*"([^>]*)>(.*?)</td>', corpo, re.S):
            barra = re.search(r'data-pos-barra="(\w*)"', td[0]).group(1)
            texto = re.search(r'data-pos-texto="(\w*)"', td[1]).group(1)
            nome = _texto(re.search(r'<span class="cf-nome">(.*?)</span>', td[1]).group(1))
            out[nome] = (barra, texto)
        return out

    def _celula(self, j, lado="a"):
        """Renderiza a célula de um reserva sintético pelas macros reais do template, com o
        contexto da página real da semana 15 (capturado no render)."""
        from flask import template_rendered
        from flask_login import login_user
        from models import User
        capt = []
        rec = lambda sender, template, context, **kw: capt.append(dict(context))
        template_rendered.connect(rec, self.app)
        try:
            self.abrir("?semana=15")
        finally:
            template_rendered.disconnect(rec, self.app)
        with self.app.test_request_context("/confrontos"):
            login_user(User.query.get(self.uid))
            mod = self.app.jinja_env.get_template("confrontos.html").make_module(capt[0])
            return str(getattr(mod, "lado_" + lado)(j, None))

    def _reserva(self, pos, supera):
        import routes.confrontos as rc
        j = {"nome": "R", "posicao": pos, "time_nfl": "KC", "projecao": 9.0,
             "pontos_reais": None, "ausencia": None, "lesao": None, "supera": supera,
             "adversario": "LV", "rank_posicao": 10, "media": 9.5}
        return rc._com_lesao(j)

    def test_semana15_barra_do_reserva_e_texto_do_titular(self):
        html = self.abrir(f"?semana=15&m={self._mid(15, 9)}")
        cores = self._cores(html)
        self.assertEqual(cores["Woody Marks"], ("RB", "WR"))      # RB entra na FLEX do WR
        self.assertEqual(cores["Caleb Douglas"], ("WR", "WR"))
        self.assertEqual(len(cores), 3)

    def test_cada_posicao_na_barra(self):
        sup = {"vaga": "FLEX", "indice": 7, "titular": "T", "numero_titular": 1.0,
               "numero_reserva": 9.0, "vazia": False, "motivo": None, "posicao_titular": "WR"}
        for pos in ("QB", "RB", "WR", "TE", "K", "DEF"):
            for lado in "ab":
                html = self._celula(self._reserva(pos, sup), lado)
                self.assertIn(f'data-pos-barra="{pos}"', html)
                self.assertIn('data-pos-texto="WR"', html)

    def test_texto_na_cor_do_titular_quando_as_posicoes_diferem(self):
        sup = {"vaga": "SUPER_FLEX", "indice": 9, "titular": "T", "numero_titular": 1.0,
               "numero_reserva": 9.0, "vazia": False, "motivo": None, "posicao_titular": "QB"}
        html = self._celula(self._reserva("TE", sup))
        self.assertIn('data-pos-barra="TE"', html)
        self.assertIn('data-pos-texto="QB"', html)

    def test_vaga_vazia_e_titular_ausente_com_texto_neutro(self):
        base = {"vaga": "K", "indice": 8, "numero_titular": None, "numero_reserva": 9.0,
                "vazia": True, "posicao_titular": None}
        for titular, motivo, texto in ((None, None, "vaga K vazia"),
                                       ("Aubrey", "BYE", "titular Aubrey em bye · K"),
                                       ("Aubrey", "IR", "titular Aubrey em IR · K")):
            html = self._celula(self._reserva("K", dict(base, titular=titular, motivo=motivo)))
            self.assertIn('data-pos-texto=""', html)
            self.assertIn('data-pos-barra="K"', html)
            self.assertIn(texto, html)

    def test_reserva_sem_posicao_com_barra_neutra(self):
        sup = {"vaga": "FLEX", "indice": 7, "titular": "T", "numero_titular": 1.0,
               "numero_reserva": 9.0, "vazia": False, "motivo": None, "posicao_titular": "RB"}
        html = self._celula(self._reserva(None, sup))
        self.assertIn('data-pos-barra=""', html)
        self.assertIn('data-pos-texto="RB"', html)

    def test_sem_destaque_sem_atributo_de_cor(self):
        html = self._celula(self._reserva("WR", None))
        self.assertNotIn("data-pos-barra", html)
        self.assertNotIn("data-pos-texto", html)

    def test_css_reusa_as_cores_canonicas(self):
        """Mapa posição → cor só por referência às --pos-color-* (UX4), nenhum literal; sem
        posição cai no neutro (--text)."""
        css = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
        for pos in ("QB", "RB", "WR", "TE", "K", "DEF"):
            for papel, var in (("barra", "--cf-barra"), ("texto", "--cf-texto")):
                self.assertRegex(css, r'\[data-pos-%s="%s"\]\s*\{ %s: var\(--pos-color-%s\); \}'
                                 % (papel, pos, var, pos.lower()))
        novas = re.findall(r'\[data-pos-(?:barra|texto)="\w+"\]\s*\{([^}]*)\}', css)
        self.assertEqual(len(novas), 12)
        self.assertFalse(any("#" in r for r in novas))
        self.assertIn("inset 3px 0 0 var(--cf-barra, var(--text))", css)
        self.assertIn("inset -3px 0 0 var(--cf-barra, var(--text))", css)
        self.assertRegex(css, r"\.cf-supera-txt \{[^}]*color: var\(--cf-texto, var\(--text\)\)")
        self.assertEqual(len(re.findall(r"--pos-color-qb:", css)), 1)   # uma só tabela

    def test_template_nao_ordena(self):
        src = (ROOT / "templates" / "confrontos.html").read_text(encoding="utf-8")
        self.assertNotIn("|sort", src.replace(" ", ""))
        self.assertNotIn("sort(", src)

    def test_template_nao_compara(self):
        src = (ROOT / "templates" / "confrontos.html").read_text(encoding="utf-8")
        trecho = src[src.index("macro jogador_celula"):src.index("endmacro", src.index("macro jogador_celula"))]
        for op in (">=", "<=", " > ", " < "):
            self.assertNotIn(op, trecho.replace("≥", ""))


# ── degradação ───────────────────────────────────────────────────────────────

class TestDegradacao(_Base):
    def _fora(self, exc):
        def f(url):
            f.urls.append(url)
            raise exc
        f.urls = []
        return f

    def test_sleeper_fora_do_ar(self):
        import confrontos_leitura as cl
        self.trocar_fonte(self._fora(requests.ConnectionError("fora")))
        html = self.abrir()
        self.assertIn(cl.AVISO_ESSENCIAL, html)
        self.assertNotIn('id="cf-confronto"', html)

    def test_sleeper_lento_estoura_o_limite(self):
        import confrontos_leitura as cl
        self.patches[0].stop()                         # usa o _http_json real
        chamadas = []

        def get(url, timeout=None):
            chamadas.append(timeout)
            raise requests.Timeout("lento")
        with mock.patch.object(cl.requests, "get", get):
            html = self.abrir()
        self.patches[0].start()
        self.assertIn(cl.AVISO_ESSENCIAL, html)
        self.assertTrue(chamadas)
        self.assertTrue(all(t == cl.TIMEOUT for t in chamadas))

    def test_projecao_indisponivel(self):
        import confrontos_leitura as cl
        base = fonte_fixture()

        def f(url):
            if "/projections/" in url:
                raise requests.HTTPError("500")
            return base(url)
        self.trocar_fonte(f)
        html = self.abrir()
        self.assertIn(cl.AVISO_PROJECAO, html)
        self.assertEqual(len(linhas_titulares(html)), 10)
        self.assertEqual(projetados(html), ["—", "—"])

    def test_temporada_e_chave_indisponiveis(self):
        import confrontos_leitura as cl
        base = fonte_fixture()

        def f(url):
            if "/stats/" in url or "bracket" in url:
                raise requests.HTTPError("500")
            return base(url)
        self.trocar_fonte(f)
        html = self.abrir()
        self.assertIn(cl.AVISO_TEMPORADA, html)
        self.assertIn(cl.AVISO_CHAVE, html)
        self.assertIn("Playoffs", html)

    def test_chave_seguinte_incompleta(self):
        estado = dict(ESTADO, week=16, display_week=16)
        base = {m["roster_id"]: m for m in FIX["semanas"]["15"]["matchups"]}
        ms = []
        for mid, (a, b) in enumerate(((9, 8), (1, 2), (12, 5), (6, 4)), 1):
            for rid in (a, b):
                m = copy.deepcopy(base[rid]); m["matchup_id"] = mid; ms.append(m)
        for rid in (7, 10, 3, 11):
            m = copy.deepcopy(base[rid]); m["matchup_id"] = 9; ms.append(m)
        self.trocar_fonte(fonte_fixture(estado=estado, matchups_extra={16: ms}))
        html = self.abrir()
        self.assertIn('<option value="16" selected>16 (atual)</option>', html)
        self.assertEqual(len(nomes_faixa(html)), 10)

    def test_semana_nao_publicada(self):
        import confrontos_leitura as cl
        html = self.abrir("?semana=17")
        self.assertIn(cl.AVISO_SEM_CONFRONTOS, html)

    def test_semana_invalida_vai_ao_padrao(self):
        for qs in ("?semana=abc", "?semana=99", "?semana=0"):
            html = self.abrir(qs)
            self.assertIn('<option value="15" selected>', html)

    def test_leitura_anterior_quando_o_sleeper_cai(self):
        import confrontos_leitura as cl
        self.abrir()
        self.trocar_fonte(self._fora(requests.ConnectionError("fora")))
        self.logar()
        r = self.client.get("/confrontos?atualizar=1")
        self.assertEqual(r.status_code, 302)
        html = self.abrir()
        self.assertIn(cl.AVISO_ANTERIOR, html)
        self.assertEqual(nomes_faixa(html)[0], "AlexTheDawg")

    def test_falha_interna_nao_vira_500(self):
        import routes.confrontos as rc
        with mock.patch.object(rc.confrontos_leitura, "carregar_semana",
                               side_effect=RuntimeError("x")):
            html = self.abrir()
        self.assertIn(rc.AVISO_INTERNO, html)


# ── cache ────────────────────────────────────────────────────────────────────

class TestCache(_Base):
    def test_segunda_abertura_nao_refaz_chamadas(self):
        self.abrir()
        n = len(self.fonte.urls)
        self.assertEqual(n, 9)                         # 6 da base + 3 da semana
        self.abrir()
        self.abrir("?semana=15&m=2")
        self.assertEqual(len(self.fonte.urls), n)

    def test_atualizar_refaz_e_redireciona(self):
        self.abrir()
        n = len(self.fonte.urls)
        self.logar()
        r = self.client.get("/confrontos?semana=15&m=2&atualizar=1")
        self.assertEqual(r.status_code, 302)
        self.assertNotIn("atualizar", r.headers["Location"])
        self.assertIn("m=2", r.headers["Location"])
        self.assertEqual(len(self.fonte.urls), 2 * n)
        self.abrir("?semana=15&m=2")
        self.assertEqual(len(self.fonte.urls), 2 * n)

    def test_janela_vencida_rele(self):
        import confrontos_leitura as cl
        self.abrir()
        n = len(self.fonte.urls)
        with mock.patch.object(cl.time, "monotonic", lambda: 10 ** 9):
            self.abrir()
        self.assertEqual(len(self.fonte.urls), 2 * n)

    def test_carimbo_da_leitura(self):
        html = self.abrir()
        self.assertRegex(html, r'Última leitura do Sleeper: <time class="js-localtime" '
                               r'datetime="\d{4}-\d\d-\d\dT[\d:.]+Z"')


# ── só leitura e guardas ─────────────────────────────────────────────────────

class TestSoLeitura(_Base):
    def test_pagina_nao_escreve_no_banco(self):
        from sqlalchemy import event
        from models import db
        flushes = []
        ouvinte = lambda s, c, i: flushes.append(1)      # noqa: E731
        event.listen(db.session, "before_flush", ouvinte)
        try:
            self.abrir()
            self.abrir("?semana=14")
            self.logar()
            self.client.get("/confrontos?atualizar=1")
        finally:
            event.remove(db.session, "before_flush", ouvinte)
        self.assertEqual(flushes, [])


class TestGuardas(unittest.TestCase):
    SRC_LEITURA = (ROOT / "confrontos_leitura.py").read_text(encoding="utf-8")
    SRC_ROTA = (ROOT / "routes" / "confrontos.py").read_text(encoding="utf-8")

    def test_leitura_reusa_base_e_liga(self):
        self.assertNotIn("api.sleeper", self.SRC_LEITURA)
        self.assertNotIn("api.sleeper", self.SRC_ROTA)
        self.assertNotIn("1316547584378048512", self.SRC_LEITURA + self.SRC_ROTA)
        self.assertIn("from sync_sleeper import BASE_URL", self.SRC_LEITURA)
        self.assertIn("from models import LEAGUE_ID", self.SRC_LEITURA)

    def test_uma_so_chamada_de_rede(self):
        tree = ast.parse(self.SRC_LEITURA)
        gets = [n for n in ast.walk(tree) if isinstance(n, ast.Call)
                and isinstance(n.func, ast.Attribute) and n.func.attr == "get"
                and isinstance(n.func.value, ast.Name) and n.func.value.id == "requests"]
        self.assertEqual(len(gets), 1)
        self.assertNotIn("requests", self.SRC_ROTA)

    def test_sem_escrita_nem_banco_na_rota_e_na_leitura(self):
        for src in (self.SRC_LEITURA, self.SRC_ROTA):
            for proibido in ("db.session", "commit(", "salary_engine", "run_sync"):
                self.assertNotIn(proibido, src)

    def test_sync_nao_depende_da_tela(self):
        sync = (ROOT / "sync_sleeper.py").read_text(encoding="utf-8")
        self.assertNotIn("confrontos", sync)

    def test_ultima_semana_e_padrao(self):
        import confrontos_leitura as cl
        ult = cl.ultima_semana(FIX["league"], FIX["winners_bracket"])
        self.assertEqual(ult, 17)
        self.assertEqual(cl.ultima_semana({}, []), 18)
        self.assertEqual(cl.semana_padrao(ESTADO, FIX["league"], ult), 15)
        self.assertEqual(cl.semana_padrao(dict(ESTADO, week=18, display_week=18),
                                          FIX["league"], ult), 17)
        self.assertEqual(cl.semana_padrao(dict(ESTADO, season="2027"), FIX["league"], ult), 17)
        self.assertEqual(cl.semana_padrao(dict(ESTADO, season_type="post"),
                                          FIX["league"], ult), 17)
        self.assertIsNone(cl.semana_padrao(None, FIX["league"], ult))

    def test_vantagem_exibida_segue_o_real_depois_do_inicio(self):
        from routes.confrontos import _vantagem_exibida
        l = {"vantagem_projecao": "a", "vantagem_real": "b"}
        self.assertEqual(_vantagem_exibida(l, False), "a")
        self.assertEqual(_vantagem_exibida(l, True), "b")
        self.assertEqual(_vantagem_exibida({"vantagem_projecao": "a",
                                            "vantagem_real": None}, True), "a")


if __name__ == "__main__":
    unittest.main(verbosity=1)

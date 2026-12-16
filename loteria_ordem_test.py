"""
loteria_ordem_test.py — M23/M24 (MAN-M23-M24-F2, 16/12/2026): loteria e escolhas fixas do
rookie draft. Até aqui nenhuma suíte cobria nenhuma das duas.

Regras vigentes (owner, 16/12/2026):
- escolhas fixas: campeão na 12, vice na 11, os outros quatro times de playoff nas 7 a 10
  pela posição na temporada regular, do pior para o melhor (M23);
- sem campeão e vice: ordem da temporada regular, do pior para o melhor, marcada provisória;
- pesos padrão 24/12/6/3/2/1, do 12º ao 7º colocado (M24).

Núcleo puro (standings em memória) + rotas em ORM de memória. O sorteio de 2026 gravado
no banco local é lido só para leitura (SKIP sem o banco).

Run: python loteria_ordem_test.py
"""
import ast
import itertools
import json
import os
import pathlib
import re
import sqlite3
import unittest
from types import SimpleNamespace as N

from routes.offseason import (
    DEFAULT_LOTTERY_WEIGHTS, _build_default_draft_order, _build_fixed_picks,
    _build_lottery_pool, _compute_result_hash, _draw_weighted_lottery,
    fixed_order_is_provisional,
)

ROOT = pathlib.Path(__file__).resolve().parent
FIX = json.loads((ROOT / "sea26_confrontos_fixtures_2026.json").read_text(encoding="utf-8"))


def classificacao_2026():
    """Temporada regular de 2026 pela fixture do SEA26-3: vitórias, depois pontos."""
    nomes = {u["user_id"]: ((u.get("metadata") or {}).get("team_name") or u["display_name"])
             for u in FIX["users"]}
    pts = lambda r: r["settings"]["fpts"] + r["settings"].get("fpts_decimal", 0) / 100
    rows = sorted(FIX["rosters"], key=lambda r: (-r["settings"]["wins"], -pts(r)))
    return [N(rank=i + 1, team_id=r["roster_id"],
              team_name=nomes[r["owner_id"]].replace("🏆", "").replace("🥇", "").strip(),
              is_champion=False, is_runner_up=False) for i, r in enumerate(rows)]


def com_finalistas(std, campeao, vice):
    return [N(**dict(vars(s), is_champion=s.team_name == campeao,
                     is_runner_up=s.team_name == vice)) for s in std]


def time(std, prefixo):
    return next(s.team_name for s in std if s.team_name.startswith(prefixo))


def fixos(std):
    return {f["pick_number"]: f["team_name"] for f in _build_fixed_picks(std, 6)}


def cenarios_2026(std):
    """Os 24 pares (campeão, vice) possíveis da chave de 2026 (byes 1º e 2º; 3º×6º e
    4º×5º na 1ª rodada), com e sem reclassificação na semifinal."""
    seed = {s.rank: s.team_name for s in std}
    finais = set()
    for w1 in (4, 5):
        for w2 in (3, 6):
            for a in (1, w1):
                for b in (2, w2):
                    finais.add(frozenset((a, b)))
            baixo, alto = max(w1, w2), min(w1, w2)
            for a in (1, baixo):
                for b in (2, alto):
                    finais.add(frozenset((a, b)))
    return [(seed[c], seed[v]) for f in finais for c, v in itertools.permutations(f)]


# Classificação de 2025 e escolhas fixas do sorteio oficial de 2026, como gravadas no
# banco (season_standings 2025 e draft_lottery_result 2026, lidos em 16/12/2026).
STD_2025 = [
    (1, 1, "Pitbull do Samba", True, False), (2, 9, "Tropa do Bicampeonato  🏆", False, True),
    (3, 10, "🕯️🕯️ achane 🕯️🕯️ ", False, False), (4, 5, "Cangaceiros da Colina", False, False),
    (5, 11, "rafaelferreirap", False, False), (6, 12, "ESPN FANTASY LEAGUE", False, False),
    (7, 7, "AlexTheDawg", False, False), (8, 3, "Fazenda Pederasta", False, False),
    (9, 8, "Trust The Process", False, False), (10, 2, "3 peat… of pain 🫠", False, False),
    (11, 4, "mongoloides", False, False), (12, 6, "Miller Time!", False, False),
]
FIXOS_GRAVADOS_2026 = {7: 12, 8: 11, 9: 5, 10: 10, 11: 9, 12: 1}     # pick → team_id


def classificacao_2025():
    return [N(rank=r, team_id=t, team_name=n, is_champion=c, is_runner_up=v)
            for r, t, n, c, v in STD_2025]


class TestEscolhasFixas(unittest.TestCase):

    def setUp(self):
        self.std = classificacao_2026()

    def test_classificacao_da_fixture(self):
        self.assertEqual(self.std[0].team_name, "Tropa da LIDERANÇA")
        self.assertEqual(self.std[11].team_name, "ESPN FANTASY LEAGUE")

    def test_24_cenarios_seis_times_distintos(self):
        cen = cenarios_2026(self.std)
        self.assertEqual(len(cen), 24)
        rank = {s.team_name: s.rank for s in self.std}
        playoff = {s.team_name for s in self.std if s.rank <= 6}
        for camp, vice in cen:
            f = _build_fixed_picks(com_finalistas(self.std, camp, vice), 6)
            times = [x["team_name"] for x in f]
            self.assertEqual(sorted(x["pick_number"] for x in f), [7, 8, 9, 10, 11, 12])
            self.assertEqual(len(set(times)), 6, (camp, vice, times))
            self.assertEqual(set(times), playoff)
            por_pick = {x["pick_number"]: x["team_name"] for x in f}
            self.assertEqual((por_pick[12], por_pick[11]), (camp, vice))
            outros = [por_pick[p] for p in (7, 8, 9, 10)]
            self.assertEqual(outros, sorted(outros, key=lambda t: -rank[t]))
            self.assertFalse(any(x["provisional"] for x in f))

    def test_cenario_amigos_campeao_tropa_vice(self):
        s = com_finalistas(self.std, time(self.std, "Amigos"), time(self.std, "Tropa"))
        self.assertEqual(fixos(s), {
            7: "Vila Gugu Fc", 8: "AlexTheDawg", 9: "Trust The Process",
            10: "Pitbull do Samba", 11: "Tropa da LIDERANÇA", 12: "Amigos do Efton Chism III"})

    def test_2025_reproduz_o_sorteio_gravado_em_2026(self):
        f = {x["pick_number"]: x["team_id"] for x in _build_fixed_picks(classificacao_2025(), 6)}
        self.assertEqual(f, FIXOS_GRAVADOS_2026)
        nomes = {x["pick_number"]: x["team_name"] for x in _build_fixed_picks(classificacao_2025(), 6)}
        self.assertEqual(nomes[7], "ESPN FANTASY LEAGUE")
        self.assertIn("achane", nomes[10])
        self.assertEqual(nomes[12], "Pitbull do Samba")

    def test_sem_finalistas_ordem_provisoria_pela_regular(self):
        f = _build_fixed_picks(self.std, 6)
        self.assertEqual([x["team_name"] for x in f],
                         [s.team_name for s in sorted(self.std[:6], key=lambda s: -s.rank)])
        self.assertEqual([x["pick_number"] for x in f], [7, 8, 9, 10, 11, 12])
        self.assertTrue(all(x["provisional"] for x in f))
        self.assertTrue(fixed_order_is_provisional(self.std))
        self.assertEqual(len({x["team_id"] for x in f}), 6)

    def test_casos_nao_cobertos_ficam_provisorios(self):
        """Regra de liga não decidida aqui: só um finalista, o mesmo time nos dois papéis
        ou finalista fora do playoff → ordem provisória, sem duplicata."""
        tropa, pit = time(self.std, "Tropa"), time(self.std, "Pitbull")
        casos = [com_finalistas(self.std, tropa, None), com_finalistas(self.std, None, pit),
                 com_finalistas(self.std, tropa, tropa),
                 com_finalistas(self.std, "ESPN FANTASY LEAGUE", pit)]
        dois_campeoes = [N(**dict(vars(s), is_champion=s.rank in (1, 2),
                                  is_runner_up=s.rank == 3)) for s in self.std]
        for s in casos + [dois_campeoes]:
            f = _build_fixed_picks(s, 6)
            self.assertTrue(all(x["provisional"] for x in f))
            self.assertEqual(len({x["team_id"] for x in f}), 6)
            self.assertTrue(fixed_order_is_provisional(s))

    def test_ordem_padrao_completa_sem_duplicata(self):
        s = com_finalistas(self.std, time(self.std, "Amigos"), time(self.std, "Tropa"))
        ordem = _build_default_draft_order(s)
        self.assertEqual([p for p, _, _ in ordem], list(range(1, 13)))
        self.assertEqual(len({t for _, t, _ in ordem}), 12)
        self.assertEqual([n for _, _, n in ordem[:6]],
                         [x.team_name for x in sorted(self.std[6:], key=lambda s: -s.rank)])
        com = _build_default_draft_order(s, with_status=True)
        self.assertEqual([x[:3] for x in com], ordem)
        self.assertFalse(any(x[3] for x in com))
        prov = _build_default_draft_order(self.std, with_status=True)
        self.assertEqual([x[3] for x in prov], [False] * 6 + [True] * 6)


class TestPesos(unittest.TestCase):

    def test_padrao_24_12_6_3_2_1(self):
        self.assertEqual(DEFAULT_LOTTERY_WEIGHTS, {1: 24, 2: 12, 3: 6, 4: 3, 5: 2, 6: 1})
        pool = _build_lottery_pool(classificacao_2026())
        self.assertEqual(sum(int(p["weight"]) for p in pool), 48)
        self.assertEqual([p["team_name"] for p in pool][0], "ESPN FANTASY LEAGUE")

    def test_legenda_do_padrao(self):
        from routes.picks import _build_lottery_odds
        odds = _build_lottery_odds(None)
        self.assertEqual([o["pct"] for o in odds.values()], [50.0, 25.0, 12.5, 6.3, 4.2, 2.1])
        self.assertEqual([o["label"] for o in odds.values()][0], "12º lugar")

    def test_sorteio_com_padrao_tira_seis_times_distintos(self):
        pool = _build_lottery_pool(classificacao_2026())
        r = _draw_weighted_lottery(pool, "abc123")
        self.assertEqual(len({x["team_id"] for x in r}), 6)
        self.assertEqual(r, _draw_weighted_lottery(pool, "abc123"))       # determinístico

    def test_pesos_seguem_editaveis(self):
        pool = _build_lottery_pool(classificacao_2026(), {"1": 50, "2": 25, "3": 12,
                                                          "4": 5, "5": 3, "6": 1})
        self.assertEqual(sum(int(p["weight"]) for p in pool), 96)

    def test_uma_so_definicao_dos_pesos(self):
        """Nenhum outro módulo, template ou JS escreve o conjunto de pesos."""
        alvos = [p for p in ROOT.rglob("*") if p.suffix in (".py", ".html", ".js")
                 and "phantom_board" not in p.parts and p.name != "loteria_ordem_test.py"
                 and ".git" not in p.parts and "__pycache__" not in p.parts]
        achados = []
        for p in alvos:
            t = p.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"\b24\s*,\s*2\s*:\s*12\b|\b50\s*,\s*2\s*:\s*25\b", t):
                achados.append(p.name)
        self.assertEqual(achados, ["offseason.py"])


class TestSorteio2026Gravado(unittest.TestCase):
    """O sorteio oficial de 2026 continua verificável com os pesos e o pool dele
    (leitura do banco local; nada é escrito)."""

    def setUp(self):
        db = os.environ.get("DYNASTY_DB") or str(ROOT / "dynasty.db")
        if not os.path.exists(db):
            self.skipTest("banco local ausente")
        self.c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        row = self.c.execute("select random_seed, weights_json, pool_json, result_hash from "
                             "lottery_audit where season=2026 and is_canonical=1").fetchone()
        if not row:
            self.skipTest("sem sorteio canônico de 2026 no banco local")
        self.seed, self.w, self.pool, self.hash = row[0], json.loads(row[1]), json.loads(row[2]), row[3]

    def tearDown(self):
        if getattr(self, "c", None):
            self.c.close()

    def test_verificacao_reproduz(self):
        self.assertEqual(self.w, {"1": 24, "2": 12, "3": 6, "4": 3, "5": 2, "6": 1})
        rep = _draw_weighted_lottery(self.pool, self.seed)
        self.assertEqual(_compute_result_hash(rep), self.hash)
        gravado = self.c.execute("select pick_number, team_name from draft_lottery_result "
                                 "where season=2026 and pick_number<=? order by pick_number",
                                 (len(self.pool),)).fetchall()
        self.assertEqual([(r["pick_number"], r["team_name"]) for r in rep], gravado)

    def test_classificacao_2025_do_banco_reproduz_os_fixos(self):
        std = [N(rank=r, team_id=t, team_name=n, is_champion=bool(c), is_runner_up=bool(v))
               for r, t, n, c, v in self.c.execute(
                   "select rank, team_id, team_name, is_champion, is_runner_up from "
                   "season_standings where season=2025 order by rank")]
        if len(std) != 12:
            self.skipTest("classificação de 2025 ausente")
        gravado = dict(self.c.execute("select pick_number, team_id from draft_lottery_result "
                                      "where season=2026 and pick_number>6"))
        self.assertEqual({x["pick_number"]: x["team_id"] for x in _build_fixed_picks(std, 6)},
                         gravado)


class _RotasBase(unittest.TestCase):
    """App em ORM de memória: classificação de 2026 sem finalistas, picks de 2027, admin."""

    @classmethod
    def setUpClass(cls):
        import importlib
        from flask import Flask
        from models import db
        from routes.auth import init_auth
        cls.app = Flask(__name__, root_path=str(ROOT), template_folder="templates",
                        static_folder="static")
        cls.app.config.update(SQLALCHEMY_DATABASE_URI="sqlite:///:memory:", TESTING=True,
                              SECRET_KEY="t", SQLALCHEMY_TRACK_MODIFICATIONS=False)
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

    def setUp(self):
        from flask import g
        from models import db, Team, User, SeasonStandings, Pick, set_config
        self.ctx = self.app.app_context()
        self.ctx.push()
        g.pop("_login_user", None)
        db.drop_all()
        db.create_all()
        set_config("current_season", "2026")
        set_config("season_locked", "true")           # flag obsoleta do ciclo anterior (M25)
        std = classificacao_2026()
        for s in std:
            db.session.add(Team(id=s.team_id, name=s.team_name, sleeper_roster_id=s.team_id))
        db.session.flush()
        for s in std:
            db.session.add(SeasonStandings(season=2026, team_id=s.team_id, team_name=s.team_name,
                                           rank=s.rank, wins=0, losses=0, points_for=0,
                                           is_champion=False, is_runner_up=False))
            for rnd in (1, 2, 3):
                db.session.add(Pick(season=2027, round=rnd, original_team_id=s.team_id,
                                    original_team_name=s.team_name, current_team_id=s.team_id,
                                    current_team_name=s.team_name))
        u = User(email="adm@example.com", name="Adm", team_id=std[0].team_id, is_admin=True)
        db.session.add(u)
        db.session.commit()
        self.cli = self.app.test_client()
        with self.cli.session_transaction() as s:
            s["_user_id"] = str(u.id)
            s["_fresh"] = True

    def tearDown(self):
        from models import db
        db.session.remove()
        self.ctx.pop()



class TestRotas(_RotasBase):
    """Sorteio oficial recusa ordem provisória; simulação a marca; projeção não a trava."""

    def _contagens(self):
        from models import db, LotteryAudit, DraftLotteryResult
        return (LotteryAudit.query.count(), DraftLotteryResult.query.count())

    def test_sorteio_oficial_recusa_ordem_provisoria(self):
        r = self.cli.post("/api/offseason/run_lottery", json={})
        self.assertEqual(r.status_code, 409)
        self.assertEqual(r.get_json()["blocked_by"], "ordem_fixa_provisoria")
        self.assertEqual(self._contagens(), (0, 0))

    def test_simulacao_marca_provisoria_sem_gravar(self):
        r = self.cli.post("/api/offseason/lottery/simulate", json={}).get_json()
        fixos_ = [x for x in r["results"] if x["source"] == "standings"]
        self.assertEqual([x["pick_number"] for x in fixos_], [7, 8, 9, 10, 11, 12])
        self.assertTrue(all(x["provisional"] for x in fixos_))
        self.assertEqual(len({x["team_id"] for x in r["results"]}), 12)
        self.assertEqual(self._contagens(), (0, 0))

    def test_com_finalistas_sorteio_grava_fixos_pela_regra(self):
        from models import db, SeasonStandings, DraftLotteryResult
        std = classificacao_2026()
        for s in SeasonStandings.query.all():
            s.is_champion = s.team_name.startswith("Amigos")
            s.is_runner_up = s.team_name.startswith("Tropa")
        db.session.commit()
        r = self.cli.post("/api/offseason/run_lottery", json={})
        self.assertEqual(r.status_code, 200)
        rows = {x.pick_number: x.team_name for x in DraftLotteryResult.query.all()}
        self.assertEqual(len(set(rows.values())), 12)
        self.assertEqual((rows[10], rows[11], rows[12]),
                         ("Pitbull do Samba", "Tropa da LIDERANÇA", "Amigos do Efton Chism III"))
        self.assertEqual(json.loads(
            __import__("models").LotteryAudit.query.first().weights_json),
            {"1": 24, "2": 12, "3": 6, "4": 3, "5": 2, "6": 1})

    def test_projecao_provisoria_nao_sai_travada(self):
        j = self.cli.get("/api/picks").get_json()
        r1 = {p["original_team_name"]: p for p in j if p["season"] == 2027 and p["round"] == 1}
        self.assertEqual(len(r1), 12)
        self.assertEqual(sorted(p["projected_pick"] for p in r1.values()), list(range(1, 13)))
        for p in r1.values():
            prov = p["projected_pick"] > 6
            self.assertEqual(p["projection_provisional"], prov)
            self.assertEqual(p["projection_locked"], not prov)

    def test_pagina_picks_marca_provisoria_e_diz_a_regra(self):
        h = self.cli.get("/picks").get_data(as_text=True)
        self.assertEqual(h.count('class="tag tag-prov"'), 18)            # 6 picks × 3 rodadas
        texto = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))
        self.assertIn("campeão na 12ª pick, vice na 11ª e os demais nas picks 7–10", texto)
        self.assertIn("as picks 1–6 via lottery", texto)
        self.assertIn("12º lugar 24 50.0%", texto)
        self.assertNotIn("picks 7–12 por classificação", texto)


class TestClassificacaoManualBloqueada(_RotasBase):
    """M26 (MAN-M26-F2A): o preenchimento manual da classificação está desativado na tela e
    no servidor até a correção completa (intertemporada); nada é gravado."""

    def _por_temporada(self):
        from models import db, SeasonStandings
        return dict(db.session.query(SeasonStandings.season, db.func.count())
                    .group_by(SeasonStandings.season).all())

    def _config(self):
        from models import AppConfig
        return {c.key: c.value for c in AppConfig.query.all()}

    def _sem_2026_com_2025(self):
        from models import db, SeasonStandings
        SeasonStandings.query.filter_by(season=2026).delete()
        for r, t, n, c, v in STD_2025:
            db.session.add(SeasonStandings(season=2025, team_id=t, team_name=n, rank=r, wins=0,
                                           losses=0, points_for=0, is_champion=c, is_runner_up=v))
        db.session.commit()

    def test_painel_mostra_aviso_e_nenhum_campo_manual(self):
        self._sem_2026_com_2025()
        h = self.cli.get("/offseason").get_data(as_text=True)
        self.assertIn('id="manual-standings-off"', h)
        self.assertIn("Preenchimento manual desativado", h)
        self.assertIn("será gravada na intertemporada", h)
        for proibido in ('id="manual-standings"', "manual-team", "manual-wins", "manual-pts",
                         "saveManualStandings", "/api/offseason/save_standings",
                         "preencha manualmente"):
            self.assertNotIn(proibido, h)

    def test_chamada_direta_recusada_sem_gravar(self):
        self._sem_2026_com_2025()
        antes, cfg = self._por_temporada(), self._config()
        self.assertEqual(antes, {2025: 12})
        linhas = [{"rank": i, "team_name": s.team_name, "team_id": s.team_id, "wins": 1,
                   "losses": 1, "points_for": 1.0} for i, s in enumerate(classificacao_2026(), 1)]
        for corpo in ({"standings": linhas}, {"standings": []}, {}):
            r = self.cli.post("/api/offseason/save_standings", json=corpo)
            self.assertEqual(r.status_code, 409)
            self.assertEqual(r.get_json()["blocked_by"], "classificacao_manual_desativada")
            self.assertIn("Nada foi gravado", r.get_json()["error"])
        self.assertEqual(self._por_temporada(), antes)
        self.assertEqual(self._config(), cfg)

    def test_lista_vazia_nao_apaga_classificacao_existente(self):
        """O salvamento antigo com lista vazia apagava a classificação da temporada."""
        antes = self._por_temporada()
        self.assertEqual(antes, {2026: 12})
        r = self.cli.post("/api/offseason/save_standings", json={"standings": []})
        self.assertEqual(r.status_code, 409)
        self.assertEqual(self._por_temporada(), antes)

    def test_importacao_segue_registrada(self):
        rotas = {r.rule for r in self.app.url_map.iter_rules()}
        self.assertIn("/api/offseason/import_standings", rotas)
        self.assertIn("/api/offseason/check_previous_league", rotas)


class TestTextos(unittest.TestCase):

    def test_offseason_js_marca_provisoria(self):
        src = (ROOT / "templates" / "offseason.html").read_text(encoding="utf-8")
        self.assertIn("r.provisional", src)

    def test_fixos_sem_literal_de_pick(self):
        """A montagem das fixas não escreve as picks 11/12 nem o limite do 3º no código."""
        src = (ROOT / "routes" / "offseason.py").read_text(encoding="utf-8")
        arvore = ast.parse(src)
        fn = next(n for n in arvore.body if isinstance(n, ast.FunctionDef)
                  and n.name == "_build_fixed_picks")
        nums = {n.value for n in ast.walk(fn) if isinstance(n, ast.Constant)
                and isinstance(n.value, int)}
        self.assertFalse(nums & {2, 3, 11, 12}, nums)


if __name__ == "__main__":
    unittest.main(verbosity=1)

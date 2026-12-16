"""
confrontos_test.py — SEA26-3 fatia 1 (MAN-SEA26-3-F2A): núcleo da tela de confrontos.

Roda sem rede e sem banco, sobre as respostas reais da liga Dynasty SB congeladas em
`sea26_confrontos_fixtures_2026.json` (semanas 14 e 15 de 2026; semana 15 capturada
antes dos jogos).

  * chaves: principal × consolação × folgas da semana 15; temporada regular da 14;
  * totais reais da semana 14 iguais aos do Sleeper;
  * 10 titulares na ordem da escalação; posição vazia sem erro;
  * projeção pontuada só por `league_scoring` (valores medidos na F1);
  * vantagem por posição e totais coerentes;
  * falta de dado (chave incompleta, projeção ausente, jogador fora do universo) não
    quebra a montagem;
  * adversário, média e ranking por posição (itens 3a, 3b e 3c da fatia);
  * guardas: núcleo sem rede, sem banco e sem pontuação própria.

Uso: python confrontos_test.py
"""
import ast
import copy
import json
import unittest
from pathlib import Path

import confrontos as c
import league_scoring

ROOT = Path(__file__).resolve().parent
FIX = json.loads((ROOT / "sea26_confrontos_fixtures_2026.json").read_text(encoding="utf-8"))
RULES = league_scoring.rules_from_league(FIX["league"])
ELENCO_15 = {p for m in FIX["semanas"]["15"]["matchups"] for p in m["players"]}
SLOTS = ["QB", "RB", "RB", "WR", "WR", "WR", "TE", "FLEX", "K", "DEF"]


def montar(semana, **kw):
    s = FIX["semanas"].get(str(semana), FIX["semanas"]["15"])   # 16/17: sintéticas
    args = dict(league=FIX["league"], users=FIX["users"], rosters=FIX["rosters"],
                matchups=s["matchups"], winners=FIX["winners_bracket"],
                losers=FIX["losers_bracket"], projecoes=s["projecoes"],
                pool=FIX["pool"], temporada=FIX["temporada"])
    args.update(kw)
    return c.montar_semana(semana, **args)


def montar_todos(semana, **kw):
    """Semana com os times de folga pareados entre si: todos os 12 aparecem nas linhas
    (a folga não traz escalação). Só para os testes que percorrem jogadores."""
    ms = copy.deepcopy(kw.pop("matchups", FIX["semanas"][str(semana)]["matchups"]))
    folga = sorted(m["roster_id"] for m in ms if m.get("matchup_id") is None)
    for i, rid in enumerate(folga):
        next(m for m in ms if m["roster_id"] == rid)["matchup_id"] = 100 + i // 2
    return montar(semana, matchups=ms, **kw)


def pares(r, chave):
    return [(x["times"][0]["nome"], x["times"][1]["nome"])
            for x in r["confrontos"] if x["chave"] == chave]


def folgas(r, chave):
    return sorted(f["time"]["nome"] for f in r["folgas"] if f["chave"] == chave)


def jogador(r, sid):
    for x in r["confrontos"]:
        for lado in [l["a"] for l in x["linhas"]] + [l["b"] for l in x["linhas"]] \
                + x["reservas"][0] + x["reservas"][1]:
            if lado and lado["sleeper_id"] == sid:
                return lado
    raise AssertionError(f"jogador {sid} ausente")


def sid_por_nome(nome):
    for sid, p in FIX["pool"].items():
        if f"{p.get('first_name', '')} {p.get('last_name', '')}".strip() == nome:
            return sid
    raise AssertionError(nome)


# ── chaves ───────────────────────────────────────────────────────────────────

class TestChavesSemana15(unittest.TestCase):
    def setUp(self):
        self.r = montar(15)

    def test_fase_e_rodada(self):
        self.assertEqual((self.r["fase"], self.r["rodada"]), ("playoffs", 1))

    def test_chave_principal(self):
        self.assertEqual(pares(self.r, "principal"), [
            ("AlexTheDawg", "Trust The Process"),
            ("Amigos do Efton Chism III", "Vila Gugu Fc")])

    def test_folgas_principal(self):
        self.assertEqual(folgas(self.r, "principal"),
                         sorted(["Tropa da LIDERANÇA🏆", "Pitbull do Samba 🏆🥇"]))

    def test_consolacao(self):
        self.assertEqual(pares(self.r, "consolacao"), [
            ("Julia Mendes", "Cangaceiros da Colina"),
            ("mongoloides a carreta", "rafaelferreirap")])

    def test_folgas_consolacao(self):
        self.assertEqual(folgas(self.r, "consolacao"),
                         sorted(["ESPN FANTASY LEAGUE", "Haliburton Time!"]))

    def test_principal_antes_da_consolacao(self):
        chaves = [x["chave"] for x in self.r["confrontos"]]
        self.assertEqual(chaves, ["principal", "principal", "consolacao", "consolacao"])
        self.assertEqual([f["chave"] for f in self.r["folgas"]],
                         ["principal", "principal", "consolacao", "consolacao"])

    def test_semana_nao_iniciada_sem_pontos_reais(self):
        self.assertFalse(self.r["semana_iniciada"])
        for x in self.r["confrontos"]:
            for t in x["times"]:
                self.assertIsNone(t["pontos_reais"])
            for l in x["linhas"]:
                for j in (l["a"], l["b"]):
                    if j:
                        self.assertIsNone(j["pontos_reais"])
            self.assertIsNone(x["vantagem_real"])

    def test_campanha_do_time(self):
        t = {x["times"][1]["nome"]: x["times"][1] for x in self.r["confrontos"]}
        self.assertEqual(t["Trust The Process"]["campanha"], "9-5")


class TestSemana14Regular(unittest.TestCase):
    def setUp(self):
        self.r = montar(14)

    def test_seis_confrontos_regulares_com_totais_reais(self):
        self.assertEqual(self.r["fase"], "regular")
        self.assertIsNone(self.r["rodada"])
        got = {(x["times"][0]["nome"], x["times"][1]["nome"]):
               (x["times"][0]["pontos_reais"], x["times"][1]["pontos_reais"])
               for x in self.r["confrontos"]}
        self.assertEqual(got, {
            ("Pitbull do Samba 🏆🥇", "Amigos do Efton Chism III"): (152.34, 179.88),
            ("Haliburton Time!", "AlexTheDawg"): (123.58, 118.1),
            ("Vila Gugu Fc", "rafaelferreirap"): (99.96, 87.1),
            ("Cangaceiros da Colina", "Trust The Process"): (120.04, 146.84),
            ("Tropa da LIDERANÇA🏆", "ESPN FANTASY LEAGUE"): (142.12, 114.94),
            ("Julia Mendes", "mongoloides a carreta"): (136.04, 112.36)})
        self.assertTrue(all(x["chave"] == "regular" for x in self.r["confrontos"]))
        self.assertEqual(self.r["folgas"], [])

    def test_soma_dos_titulares_bate_com_o_total(self):
        for x in self.r["confrontos"]:
            for i, lado in enumerate(("a", "b")):
                soma = round(sum(l[lado]["pontos_reais"] for l in x["linhas"] if l[lado]), 2)
                self.assertAlmostEqual(soma, x["times"][i]["pontos_reais"], places=2)

    def test_vantagem_real_por_posicao(self):
        for x in self.r["confrontos"]:
            for l in x["linhas"]:
                if l["a"] and l["b"]:
                    a, b = l["a"]["pontos_reais"], l["b"]["pontos_reais"]
                    self.assertEqual(l["vantagem_real"],
                                     "a" if a > b else "b" if b > a else "empate")

    def test_custom_points_prevalece(self):
        ms = copy.deepcopy(FIX["semanas"]["14"]["matchups"])
        alvo = next(m for m in ms if m["roster_id"] == 5)
        alvo["custom_points"] = 200.0
        r = montar(14, matchups=ms)
        t = next(t for x in r["confrontos"] for t in x["times"] if t["roster_id"] == 5)
        self.assertEqual(t["pontos_reais"], 200.0)


# ── escalação ────────────────────────────────────────────────────────────────

class TestEscalacao(unittest.TestCase):
    def test_slots_na_ordem_da_liga(self):
        self.assertEqual(c.slots_titulares(FIX["league"]), SLOTS)
        for semana in (14, 15):
            r = montar(semana)
            self.assertEqual(r["slots"], SLOTS)
            for x in r["confrontos"]:
                self.assertEqual([l["slot"] for l in x["linhas"]], SLOTS)

    def test_posicao_vazia_real(self):
        # Dado real: o roster 12 entrou na semana 15 (folga) sem K e sem DEF ("0").
        r = montar_todos(15)
        x = next(x for x in r["confrontos"] for t in x["times"] if t["roster_id"] == 12)
        lado = "a" if x["times"][0]["roster_id"] == 12 else "b"
        i = 0 if lado == "a" else 1
        self.assertEqual([l["slot"] for l in x["linhas"]][8:], ["K", "DEF"])
        self.assertIsNone(x["linhas"][8][lado])
        self.assertIsNone(x["linhas"][9][lado])
        self.assertIsNone(x["linhas"][8]["vantagem_projecao"])
        self.assertFalse(x["times"][i]["projecao_completa"])
        soma = round(sum(l[lado]["projecao"] for l in x["linhas"] if l[lado]), 2)
        self.assertEqual(x["times"][i]["pontos_projetados"], soma)

    def test_posicao_vazia_sem_erro(self):
        ms = copy.deepcopy(FIX["semanas"]["15"]["matchups"])
        alvo = next(m for m in ms if m["roster_id"] == 5)
        alvo["starters"][3] = "0"
        alvo["starters"] = alvo["starters"][:9]          # e falta o último slot
        r = montar(15, matchups=ms)
        x = next(x for x in r["confrontos"] if x["times"][1]["roster_id"] == 5)
        self.assertIsNone(x["linhas"][3]["b"])
        self.assertIsNone(x["linhas"][9]["b"])
        self.assertIsNone(x["linhas"][3]["vantagem_projecao"])
        self.assertEqual(len(x["linhas"]), 10)
        self.assertFalse(x["times"][1]["projecao_completa"])

    def test_reservas_sao_os_nao_titulares(self):
        r = montar(15)
        ms = {m["roster_id"]: m for m in FIX["semanas"]["15"]["matchups"]}
        for x in r["confrontos"]:
            for i, t in enumerate(x["times"]):
                m = ms[t["roster_id"]]
                esperado = set(m["players"]) - set(m["starters"])
                self.assertEqual({j["sleeper_id"] for j in x["reservas"][i]}, esperado)


# ── projeção ─────────────────────────────────────────────────────────────────

class TestProjecao(unittest.TestCase):
    # Casos medidos na F1 (liga × pts_ppr da fonte). O 12534 difere 0,06 porque a
    # fonte não desconta o fumble perdido no pts_ppr; a liga desconta (−2).
    F1 = {"3163": (15.3, 15.3), "7611": (12.88, 12.91),
          "12534": (8.16, 8.22), "8167": (17.92, 17.95)}

    def test_valores_medidos_na_f1(self):
        r = montar_todos(15)
        for sid, (liga, ppr) in self.F1.items():
            self.assertEqual(jogador(r, sid)["projecao"], liga)
            self.assertLessEqual(round(abs(liga - ppr), 2), 0.06)

    def test_pontuacao_e_a_do_league_scoring(self):
        r = montar_todos(15)
        for e in FIX["semanas"]["15"]["projecoes"][:60]:
            try:
                j = jogador(r, e["player_id"])
            except AssertionError:
                continue
            self.assertEqual(j["projecao"], league_scoring.score(e["stats"], RULES))

    def test_fora_do_kicker_fica_perto_do_ppr(self):
        r = montar_todos(15)
        for e in FIX["semanas"]["15"]["projecoes"]:
            if e["player"]["position"] in ("K",):
                continue          # a liga pontua kicker por jarda (fgm_yds): difere
            if e["player_id"] not in ELENCO_15:
                continue          # a fixture traz 290 projeções; 283 são de elenco
            j = jogador(r, e["player_id"])
            self.assertLessEqual(round(abs(j["projecao"] - e["stats"].get("pts_ppr", 0)), 2), 0.06,
                                 e["player_id"])

    def test_totais_e_vantagem_coerentes(self):
        r = montar(15)
        self.assertTrue(r["projecao_disponivel"])
        for x in r["confrontos"]:
            for i, lado in enumerate(("a", "b")):
                vals = [l[lado]["projecao"] for l in x["linhas"] if l[lado]]
                self.assertEqual(x["times"][i]["pontos_projetados"], round(sum(vals), 2))
                self.assertTrue(x["times"][i]["projecao_completa"])
            for l in x["linhas"]:
                a, b = l["a"]["projecao"], l["b"]["projecao"]
                self.assertEqual(l["vantagem_projecao"],
                                 "a" if a > b else "b" if b > a else "empate")
            pa, pb = (t["pontos_projetados"] for t in x["times"])
            self.assertEqual(x["vantagem_projecao"], "a" if pa > pb else "b")

    def test_projecao_ausente_estrutura_completa(self):
        for proj in (None, []):
            r = montar(15, projecoes=proj)
            self.assertFalse(r["projecao_disponivel"])
            self.assertEqual(len(r["confrontos"]), 4)
            for x in r["confrontos"]:
                self.assertEqual(len(x["linhas"]), 10)
                for t in x["times"]:
                    self.assertIsNone(t["pontos_projetados"])
                for l in x["linhas"]:
                    self.assertIsNone(l["vantagem_projecao"])
                    self.assertIsNotNone(l["a"]["nome"])
                    self.assertIsNone(l["a"]["projecao"])
                    self.assertIsNone(l["a"]["adversario"])

    def test_um_jogador_sem_projecao(self):
        alvo = FIX["semanas"]["15"]["matchups"][0]["starters"][0]
        proj = [e for e in FIX["semanas"]["15"]["projecoes"] if e["player_id"] != alvo]
        r = montar_todos(15, projecoes=proj)
        self.assertIsNone(jogador(r, alvo)["projecao"])
        x = next(x for x in r["confrontos"] for t in x["times"]
                 if t["roster_id"] == FIX["semanas"]["15"]["matchups"][0]["roster_id"])
        lado = 0 if x["times"][0]["roster_id"] == FIX["semanas"]["15"]["matchups"][0]["roster_id"] else 1
        self.assertFalse(x["times"][lado]["projecao_completa"])
        self.assertIsNotNone(x["times"][lado]["pontos_projetados"])

    def test_regras_ausentes_nao_quebram(self):
        lg = {k: v for k, v in FIX["league"].items() if k != "scoring_settings"}
        r = montar(15, league=lg)
        self.assertFalse(r["projecao_disponivel"])
        self.assertFalse(r["temporada_disponivel"])
        self.assertEqual(len(r["confrontos"]), 4)


# ── falta de dado ────────────────────────────────────────────────────────────

class TestFaltaDeDado(unittest.TestCase):
    def test_chave_da_rodada_seguinte_incompleta(self):
        # Semana 16 simulada: o Sleeper ainda não preencheu o t2 da rodada 2.
        base = {m["roster_id"]: m for m in FIX["semanas"]["15"]["matchups"]}
        ms = []
        for mid, (a, b) in enumerate(((9, 8), (1, 2), (12, 5), (6, 4)), 1):
            for rid in (a, b):
                m = copy.deepcopy(base[rid]); m["matchup_id"] = mid
                ms.append(m)
        for rid in (7, 10, 3, 11):
            m = copy.deepcopy(base[rid]); m["matchup_id"] = 9
            ms.append(m)
        r = montar(16, matchups=ms)
        self.assertEqual(r["rodada"], 2)
        self.assertEqual(len(r["confrontos"]), 5)
        por_par = {frozenset(t["roster_id"] for t in x["times"]): x for x in r["confrontos"]}
        self.assertEqual(por_par[frozenset({9, 8})]["chave"], "principal")
        self.assertEqual(por_par[frozenset({1, 2})]["chave"], "principal")
        self.assertEqual(por_par[frozenset({12, 5})]["chave"], "consolacao")
        self.assertEqual(por_par[frozenset({6, 4})]["chave"], "consolacao")
        for x in r["confrontos"]:
            self.assertEqual(len(x["linhas"]), 10)
            self.assertIsNone(x["colocacao"])

    def test_brackets_ausentes(self):
        r = montar(15, winners=None, losers=None)
        self.assertEqual({x["chave"] for x in r["confrontos"]}, {"indefinida"})
        self.assertEqual({f["chave"] for f in r["folgas"]}, {"indefinida"})

    def test_colocacao_do_bracket(self):
        w = [{"m": 9, "r": 3, "p": 1, "t1": 9, "t2": 2},
             {"m": 10, "r": 3, "p": 3, "t1": 1, "t2": 8}]
        ms = []
        for mid, (a, b) in enumerate(((1, 8), (9, 2)), 1):
            for rid in (a, b):
                ms.append({"roster_id": rid, "matchup_id": mid, "points": 0,
                           "starters": [], "players": [], "players_points": {}})
        r = montar(17, matchups=ms, winners=w, losers=[], projecoes=None)
        self.assertEqual([(x["chave"], x["colocacao"]) for x in r["confrontos"]],
                         [("principal", 1), ("principal", 3)])

    def test_jogador_fora_do_universo(self):
        ms = copy.deepcopy(FIX["semanas"]["15"]["matchups"])
        ms[0]["starters"][1] = "99999999"
        ms[0]["players"].append("99999999")
        r = montar_todos(15, matchups=ms)
        j = jogador(r, "99999999")
        self.assertEqual(j["nome"], "99999999")
        for k in ("posicao", "time_nfl", "adversario", "projecao", "media", "rank_posicao"):
            self.assertIsNone(j[k], k)

    def test_tudo_vazio(self):
        r = c.montar_semana(15, {}, [], [], [])
        self.assertEqual((r["confrontos"], r["folgas"], r["slots"]), ([], [], []))

    def test_time_sem_dono(self):
        rs = copy.deepcopy(FIX["rosters"])
        next(r for r in rs if r["roster_id"] == 7)["owner_id"] = None
        r = montar(15, rosters=rs)
        nomes = [t["nome"] for x in r["confrontos"] for t in x["times"]]
        self.assertIn("Time 7", nomes)


# ── itens 3a, 3b e 3c ────────────────────────────────────────────────────────

class TestAdversarioMediaRanking(unittest.TestCase):
    def setUp(self):
        self.r = montar_todos(15)

    def test_3a_adversario_da_rodada_para_todo_titular(self):
        for x in self.r["confrontos"]:
            for l in x["linhas"]:
                for j in (l["a"], l["b"]):
                    if j:
                        self.assertTrue(j["adversario"], j["nome"])
        self.assertEqual(jogador(self.r, sid_por_nome("Christian McCaffrey"))["adversario"], "LAC")

    def test_3b_media_pela_regra_da_liga(self):
        sid = sid_por_nome("Jared Goff")
        j = jogador(self.r, sid)
        st = FIX["temporada"][sid]
        self.assertEqual(j["jogos"], 13)
        self.assertEqual(j["media"], round(league_scoring.score(st, RULES) / 13, 2))
        self.assertEqual(j["media"], 19.24)

    def test_3c_ranking_calculado_difere_do_ppr_da_fonte(self):
        # O ranking pronto da fonte (pos_rank_ppr) é em PPR, não na regra da liga.
        difere = 0
        for x in self.r["confrontos"]:
            for l in x["linhas"]:
                for j in (l["a"], l["b"]):
                    if not j:
                        continue
                    self.assertIsNotNone(j["rank_posicao"], j["nome"])
                    if j["rank_posicao"] != FIX["temporada"][j["sleeper_id"]].get("pos_rank_ppr"):
                        difere += 1
        self.assertEqual(difere, 22)
        self.assertEqual(jogador(self.r, sid_por_nome("Justin Jefferson"))["rank_posicao"], 11)

    def test_3c_universo_e_desempate(self):
        pool = {"1": {"position": "WR"}, "2": {"position": "WR"}, "3": {"position": "RB"},
                "4": {"position": "WR"}, "5": {}}
        temp = {"1": {"gp": 2, "rec": 10}, "2": {"gp": 1, "rec": 10},
                "3": {"gp": 1, "rec": 50}, "4": {"gp": 0, "rec": 99},
                "5": {"gp": 1, "rec": 99}}
        out = c.resumo_temporada(temp, {"rec": 1.0}, pool)
        self.assertEqual(out["1"]["rank_posicao"], 1)     # empate 10 × 10 → sid
        self.assertEqual(out["2"]["rank_posicao"], 2)
        self.assertEqual(out["3"]["rank_posicao"], 1)     # RB não concorre com WR
        self.assertNotIn("4", out)                        # sem jogo na temporada
        self.assertIsNone(out["5"]["rank_posicao"])       # sem posição: fora do ranking
        self.assertEqual(out["5"]["media"], 99.0)
        self.assertEqual(out["1"]["media"], 5.0)

    def test_sem_temporada(self):
        r = montar(15, temporada=None)
        self.assertFalse(r["temporada_disponivel"])
        j = r["confrontos"][0]["linhas"][0]["a"]
        self.assertEqual((j["media"], j["jogos"], j["rank_posicao"]), (None, None, None))

    def test_lesao_vem_da_projecao(self):
        lesionados = [e for e in FIX["semanas"]["15"]["projecoes"] if e["player"].get("injury_status")]
        self.assertTrue(lesionados)
        e = lesionados[0]
        self.assertEqual(jogador(self.r, e["player_id"])["lesao"], e["player"]["injury_status"])


# ── reservas que superam titulares (MAN-SEA26-3-F2B-AJUSTE) ─────────────────

def _j(nome, pos, proj=None, real=None):
    return {"nome": nome, "posicao": pos, "projecao": proj, "pontos_reais": real}


def _escalacao(**por_vaga):
    """10 titulares na ordem da liga; por padrão todos com 10.0 de projeção e real."""
    tit = []
    for i, vaga in enumerate(SLOTS):
        chave = f"{vaga}{i}"
        tit.append(por_vaga.get(chave, _j(f"T{i}", "RB" if vaga == "FLEX" else vaga, 10.0, 10.0)))
    return tit


class TestReservaSupera(unittest.TestCase):
    def sup(self, reserva, titulares=None, iniciada=False):
        return c.titular_superado(reserva, titulares or _escalacao(), SLOTS, iniciada)

    def test_igual_ao_titular_da_mesma_posicao_e_destacado(self):
        s = self.sup(_j("R", "TE", 10.0))
        self.assertEqual((s["vaga"], s["titular"], s["vazia"]), ("TE", "T6", False))

    def test_abaixo_de_todos_os_comparaveis_nao(self):
        self.assertIsNone(self.sup(_j("R", "WR", 9.99)))

    def test_supera_o_titular_da_flex_e_cita_a_vaga(self):
        tit = _escalacao(FLEX7=_j("Flexivel", "WR", 4.0, 4.0))
        s = self.sup(_j("R", "TE", 6.0), tit)          # TE titular tem 10: só a FLEX cede
        self.assertEqual((s["vaga"], s["titular"], s["indice"]), ("FLEX", "Flexivel", 7))

    def test_escolhe_o_titular_de_menor_numero(self):
        tit = _escalacao(WR3=_j("W1", "WR", 9.0), WR4=_j("W2", "WR", 5.0),
                         FLEX7=_j("F", "RB", 7.0))
        s = self.sup(_j("R", "WR", 9.5), tit)
        self.assertEqual((s["titular"], s["vaga"]), ("W2", "WR"))

    def test_vaga_vazia_com_numero_positivo(self):
        tit = _escalacao(K8=None)
        s = self.sup(_j("R", "K", 0.5), tit)
        self.assertEqual((s["vaga"], s["titular"], s["vazia"]), ("K", None, True))
        self.assertIsNone(self.sup(_j("R", "K", 0.0), tit))       # zero não supera vazio

    def test_vaga_vazia_tem_preferencia(self):
        tit = _escalacao(RB1=None, FLEX7=_j("F", "WR", 1.0))
        s = self.sup(_j("R", "RB", 5.0), tit)
        self.assertTrue(s["vazia"])
        self.assertEqual(s["vaga"], "RB")

    def test_sem_numero_nao(self):
        self.assertIsNone(self.sup(_j("R", "WR", None)))
        self.assertIsNone(self.sup(_j("R", "WR", 50.0, None), iniciada=True))
        self.assertIsNone(self.sup(None))

    def test_titular_sem_numero_nao_e_comparavel(self):
        tit = _escalacao(QB0=_j("Q", "QB", None))
        self.assertIsNone(self.sup(_j("R", "QB", 30.0), tit))

    def test_kicker_e_defesa_so_na_propria_vaga(self):
        tit = _escalacao(FLEX7=_j("F", "RB", 0.5), K8=_j("K", "K", 20.0),
                         DEF9=_j("D", "DEF", 20.0))
        self.assertIsNone(self.sup(_j("RK", "K", 15.0), tit))
        self.assertIsNone(self.sup(_j("RD", "DEF", 15.0), tit))
        self.assertFalse(c.elegivel("K", "FLEX"))
        self.assertFalse(c.elegivel("DEF", "FLEX"))
        self.assertFalse(c.elegivel("QB", "FLEX"))
        self.assertTrue(c.elegivel("QB", "SUPER_FLEX"))
        self.assertTrue(all(c.elegivel(p, "FLEX") for p in ("RB", "WR", "TE")))

    def test_semana_jogada_usa_o_real(self):
        tit = _escalacao(WR3=_j("W", "WR", 20.0, 3.0))
        r = _j("R", "WR", 1.0, 12.0)
        self.assertEqual(self.sup(r, tit, iniciada=True)["titular"], "W")
        self.assertIsNone(self.sup(r, tit, iniciada=False))       # pela projeção, 1 < 10

    def test_igualdade_em_zero_nao_conta(self):
        tit = _escalacao(DEF9=_j("D", "DEF", 0.0, 0.0))
        self.assertIsNone(self.sup(_j("R", "DEF", 0.0, 0.0), tit, iniciada=True))
        neg = _escalacao(DEF9=_j("D", "DEF", -2.0, -2.0))
        self.assertEqual(self.sup(_j("R", "DEF", 0.0, 0.0), neg, iniciada=True)["titular"], "D")

    def test_montagem_marca_os_reservas(self):
        r = montar(15)
        for x in r["confrontos"]:
            for res in x["reservas"]:
                for j in res:
                    self.assertIn("supera", j)
        n14 = sum(1 for x in montar(14)["confrontos"] for res in x["reservas"]
                  for j in res if j["supera"])
        n15 = sum(1 for x in r["confrontos"] for res in x["reservas"] for j in res if j["supera"])
        self.assertEqual((n14, n15), (40, 14))

    def test_vantagem_exibida_no_nucleo(self):
        l = {"vantagem_projecao": "a", "vantagem_real": "b"}
        self.assertEqual(c.vantagem_exibida(l, False), "a")
        self.assertEqual(c.vantagem_exibida(l, True), "b")


# ── ordem do banco (MAN-SEA26-3-F2B-AJUSTE2) ─────────────────────────────────

class TestOrdemDoBanco(unittest.TestCase):
    def ordem(self, reservas, iniciada=False):
        return [j["nome"] for j in c.ordenar_reservas(reservas, iniciada)]

    def test_sequencia_de_posicoes(self):
        rs = [_j("d", "DEF", 9), _j("k", "K", 9), _j("t", "TE", 9), _j("w", "WR", 9),
              _j("r", "RB", 9), _j("q", "QB", 9)]
        self.assertEqual(self.ordem(rs), ["q", "r", "w", "t", "k", "d"])

    def test_dentro_da_posicao_maior_numero_primeiro(self):
        rs = [_j("w1", "WR", 3.0), _j("w2", "WR", 12.5), _j("w3", "WR", 7.0)]
        self.assertEqual(self.ordem(rs), ["w2", "w3", "w1"])

    def test_semana_jogada_ordena_pelo_real(self):
        rs = [_j("a", "RB", proj=15.0, real=2.0), _j("b", "RB", proj=4.0, real=20.0)]
        self.assertEqual(self.ordem(rs, iniciada=False), ["a", "b"])
        self.assertEqual(self.ordem(rs, iniciada=True), ["b", "a"])

    def test_sem_posicao_no_fim(self):
        rs = [_j("x", None, 50.0), _j("y", "LB", 40.0), _j("d", "DEF", 1.0)]
        self.assertEqual(self.ordem(rs), ["d", "x", "y"])

    def test_sem_numero_depois_dos_que_tem_na_mesma_posicao(self):
        rs = [_j("s", "TE", None), _j("z", "TE", 0.0), _j("n", "TE", -1.0)]
        self.assertEqual(self.ordem(rs), ["z", "n", "s"])
        self.assertEqual(self.ordem([_j("s", "QB", None), _j("w", "WR", 1.0)]), ["s", "w"])

    def test_banco_real_semana14_cangaceiros(self):
        r = montar(14)
        x = next(x for x in r["confrontos"] if 5 in [t["roster_id"] for t in x["times"]])
        i = [t["roster_id"] for t in x["times"]].index(5)
        banco = [(j["posicao"], j["nome"], j["pontos_reais"]) for j in x["reservas"][i]]
        self.assertEqual(banco, [
            ("QB", "Drake Maye", 0.0),
            ("RB", "Tank Bigsby", 0.5), ("RB", "Kaleb Johnson", 0.0),
            ("RB", "MarShawn Lloyd", 0.0),
            ("WR", "Ted Hurst", 25.5), ("WR", "Germie Bernard", 5.6),
            ("WR", "De'Zhaun Stribling", 0.0), ("WR", "Tre' Harris", 0.0),
            ("WR", "Xavier Worthy", 0.0),
            ("TE", "Brevyn Spann-Ford", 0.0), ("TE", "Eli Raridon", 0.0),
            ("TE", "Terrance Ferguson", 0.0),
            ("K", "Trey Smack", 5.3)])

    def test_toda_semana_real_segue_a_ordem(self):
        for w in (14, 15):
            r = montar(w)
            for x in r["confrontos"]:
                for res in x["reservas"]:
                    chaves = [(c.ORDEM_POSICAO_BANCO.index(j["posicao"])
                               if j["posicao"] in c.ORDEM_POSICAO_BANCO else 6,
                               -(c.numero_comparado(j, r["semana_iniciada"]) or 0))
                              for j in res]
                    self.assertEqual(chaves, sorted(chaves))

    def test_destaques_nos_mesmos_jogadores(self):
        """A ordem não muda quem é destacado: o destaque é por reserva, independente da
        posição dele na lista."""
        for w, esperado in ((14, 40), (15, 14)):
            r = montar(w)
            pelo_banco, recalculado = set(), set()
            for x in r["confrontos"]:
                for i, res in enumerate(x["reservas"]):
                    lado = "ab"[i]
                    tit = [l[lado] for l in x["linhas"]]
                    for j in res:
                        if j["supera"]:
                            pelo_banco.add(j["sleeper_id"])
                        if c.titular_superado(j, tit, r["slots"], r["semana_iniciada"]):
                            recalculado.add(j["sleeper_id"])
            self.assertEqual(len(pelo_banco), esperado)
            self.assertEqual(pelo_banco, recalculado)


# ── BYE e IR (MAN-SEA26-3-F2B-AJUSTE3) ───────────────────────────────────────

class TestByeIr(unittest.TestCase):
    JOGAM = {"NE", "GB", "PHI", "SEA"}

    def test_bye_com_evidencia(self):
        self.assertEqual(c.ausencia("DAL", None, None, self.JOGAM), "BYE")
        self.assertIsNone(c.ausencia("NE", None, None, self.JOGAM))

    def test_ir(self):
        self.assertEqual(c.ausencia("NE", "IR", None, self.JOGAM), "IR")
        self.assertIsNone(c.ausencia("NE", "Out", None, self.JOGAM))
        self.assertIsNone(c.ausencia("NE", "Questionable", 0.0, self.JOGAM))

    def test_os_dois_prevalece_ir(self):
        self.assertEqual(c.ausencia("DAL", "IR", None, self.JOGAM), "IR")

    def test_sem_evidencia_nunca_e_bye(self):
        self.assertIsNone(c.ausencia("DAL", None, None, None))
        self.assertIsNone(c.times_com_jogo(None))
        self.assertIsNone(c.times_com_jogo([]))
        self.assertIsNone(c.times_com_jogo([{"team": "DAL", "opponent": None}]))
        self.assertIsNone(c.ausencia(None, None, None, self.JOGAM))   # sem time (FA)

    def test_pontuou_nao_e_ausente(self):
        self.assertIsNone(c.ausencia("DAL", "IR", 7.5, self.JOGAM))
        self.assertEqual(c.ausencia("DAL", None, 0.0, self.JOGAM), "BYE")

    def test_entrada_sem_adversario_de_time_que_joga_nao_e_bye(self):
        proj = [{"team": "NE", "opponent": "BUF"}, {"team": "NE", "opponent": None},
                {"team": "DAL", "opponent": None}]
        self.assertEqual(c.times_com_jogo(proj), {"NE", "BUF"})

    def test_projecao_ausente_nao_vira_bye_na_montagem(self):
        r = montar(14, projecoes=None)
        for x in r["confrontos"]:
            for l in x["linhas"]:
                for j in (l["a"], l["b"]):
                    if j:
                        self.assertNotEqual(j["ausencia"], "BYE")

    def test_semana14_real(self):
        r = montar(14)
        x = next(x for x in r["confrontos"] if 5 in [t["roster_id"] for t in x["times"]])
        i = [t["roster_id"] for t in x["times"]].index(5)
        lado_trust = "ab"[1 - i]
        k = x["linhas"][8][lado_trust]
        self.assertEqual((k["nome"], k["time_nfl"], k["ausencia"]), ("Brandon Aubrey", "DAL", "BYE"))
        self.assertEqual([t["pontos_reais"] for t in x["times"]][i], 120.04)
        self.assertEqual([t["pontos_reais"] for t in x["times"]][1 - i], 146.84)
        banco = {j["nome"]: j for j in x["reservas"][i]}
        self.assertEqual((banco["Drake Maye"]["ausencia"], banco["Drake Maye"]["lesao"]),
                         (None, "Out"))
        self.assertIsNone(banco["MarShawn Lloyd"]["ausencia"])
        self.assertEqual(c.times_com_jogo(FIX["semanas"]["14"]["projecoes"]) ^ set(
            "ARI ATL BAL BUF CAR CHI CIN CLE DAL DEN DET GB HOU IND JAX KC LAC LAR LV MIA MIN "
            "NE NO NYG NYJ PHI PIT SEA SF TB TEN WAS".split()), {"ARI", "DAL"})

    def test_titular_em_bye_vira_vaga_vazia_com_motivo(self):
        tit = _escalacao(K8=dict(_j("Aubrey", "K", 0.0, 0.0), ausencia="BYE"))
        s = c.titular_superado(_j("R", "K", 6.0), tit, SLOTS, False)
        self.assertEqual((s["vazia"], s["motivo"], s["titular"], s["vaga"]),
                         (True, "BYE", "Aubrey", "K"))
        self.assertIsNone(c.titular_superado(_j("R", "K", 0.0), tit, SLOTS, False))
        tit = _escalacao(WR3=dict(_j("Lesionado", "WR", 0.0), ausencia="IR"))
        s = c.titular_superado(_j("R", "WR", 1.0), tit, SLOTS, False)
        self.assertEqual((s["motivo"], s["titular"]), ("IR", "Lesionado"))

    def test_reserva_em_bye_ou_ir_nunca_destacado(self):
        tit = _escalacao(K8=None)
        for motivo in ("BYE", "IR"):
            r = dict(_j("R", "K", 30.0, 30.0), ausencia=motivo)
            self.assertIsNone(c.titular_superado(r, tit, SLOTS, False))
            self.assertIsNone(c.titular_superado(r, tit, SLOTS, True))

    def test_posicao_do_titular_citado(self):
        """AJUSTE5: o destaque traz a posição do titular comparado (cor do texto); vaga
        vazia e titular em BYE ou IR trazem None (cor neutra)."""
        tit = _escalacao(FLEX7=_j("Tucker", "WR", 4.0, 4.0))
        s = c.titular_superado(_j("Marks", "RB", 6.0), tit, SLOTS, False)
        self.assertEqual((s["titular"], s["vaga"], s["posicao_titular"]), ("Tucker", "FLEX", "WR"))
        self.assertEqual(c.titular_superado(_j("R", "TE", 10.0), _escalacao(), SLOTS,
                                            False)["posicao_titular"], "TE")
        self.assertIsNone(c.titular_superado(_j("R", "K", 1.0), _escalacao(K8=None), SLOTS,
                                             False)["posicao_titular"])
        for motivo in ("BYE", "IR"):
            aus = _escalacao(K8=dict(_j("Aubrey", "K", 0.0, 0.0), ausencia=motivo))
            s = c.titular_superado(_j("R", "K", 6.0), aus, SLOTS, False)
            self.assertEqual((s["motivo"], s["posicao_titular"]), (motivo, None))

    def test_semana15_marks_e_douglas(self):
        """Exemplos reais do pedido do owner (semana 15)."""
        sup = {j["nome"]: j["supera"] for x in montar(15)["confrontos"]
               for res in x["reservas"] for j in res if j["supera"]}
        self.assertEqual((sup["Woody Marks"]["titular"], sup["Woody Marks"]["vaga"],
                          sup["Woody Marks"]["posicao_titular"]), ("Tre Tucker", "FLEX", "WR"))
        self.assertEqual((sup["Caleb Douglas"]["titular"], sup["Caleb Douglas"]["vaga"],
                          sup["Caleb Douglas"]["posicao_titular"]), ("Adonai Mitchell", "WR", "WR"))

    def test_totais_nao_mudam(self):
        r = montar(14)
        tot = {t["nome"]: t["pontos_reais"] for x in r["confrontos"] for t in x["times"]}
        self.assertEqual(tot["Trust The Process"], 146.84)
        for x in montar(15)["confrontos"]:
            for i, t in enumerate(x["times"]):
                vals = [l["ab"[i]]["projecao"] for l in x["linhas"] if l["ab"[i]]]
                self.assertEqual(t["pontos_projetados"], round(sum(vals), 2))

    def test_destaques_iguais_aos_de_antes(self):
        """Nas semanas reais, BYE/IR não muda quem é destacado (40 e 14): o único titular
        ausente (Aubrey, K) não tem kicker reserva no banco do Trust, e nenhum reserva em
        BYE/IR tinha destaque."""
        for w, n in ((14, 40), (15, 14)):
            r = montar(w)
            self.assertEqual(sum(1 for x in r["confrontos"] for res in x["reservas"]
                                 for j in res if j["supera"]), n)


# ── guardas ──────────────────────────────────────────────────────────────────

class TestGuardas(unittest.TestCase):
    SRC = (ROOT / "confrontos.py").read_text(encoding="utf-8")

    def test_nucleo_sem_rede_banco_ou_web(self):
        tree = ast.parse(self.SRC)
        mods = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                mods |= {a.name.split(".")[0] for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                mods.add((n.module or "").split(".")[0])
        self.assertEqual(mods, {"league_scoring"})
        for proibido in ("api.sleeper", "requests", "urlopen", "sqlite", "flask"):
            self.assertNotIn(proibido, self.SRC)

    def test_sem_pontuacao_propria(self):
        tree = ast.parse(self.SRC)
        chamadas = {n.func.attr for n in ast.walk(tree)
                    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                    and isinstance(n.func.value, ast.Name) and n.func.value.id == "league_scoring"}
        self.assertEqual(chamadas, {"score", "rules_from_league"})
        defs = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
        self.assertNotIn("score", defs)


if __name__ == "__main__":
    unittest.main(verbosity=1)

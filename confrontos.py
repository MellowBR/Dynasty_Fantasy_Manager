"""
confrontos.py — SEA26-3 fatia 1 (MAN-SEA26-3-F2A): núcleo da tela de confrontos.

Monta, a partir das respostas do Sleeper de UMA semana da liga, a estrutura que a tela
de confrontos exibe: confrontos classificados (chave principal, consolação, temporada
regular), folgas, titulares por posição da escalação, reservas, pontos reais, projeção,
vantagem por posição e totais.

Núcleo PURO: sem rede, sem banco, sem Flask. Quem chama busca os dados e os entrega
aqui (a rota é a fatia seguinte). Pontuação: só por `league_scoring` (dono único da
regra da liga); este módulo não conhece peso de pontuação nenhum.

Tolerância a falta de dado (requisito do recorte): projeção ausente, jogador fora do
universo, chave de playoff ainda não preenchida ou posição vazia deixam o campo vazio
(`None`) e a estrutura sai completa.
"""
import league_scoring

# Ordem de exibição das chaves.
CHAVE_PRINCIPAL = "principal"
CHAVE_CONSOLACAO = "consolacao"
CHAVE_REGULAR = "regular"
CHAVE_INDEFINIDA = "indefinida"
_ORDEM_CHAVE = {CHAVE_PRINCIPAL: 0, CHAVE_REGULAR: 1, CHAVE_CONSOLACAO: 2,
                CHAVE_INDEFINIDA: 3}

# Slot sem jogador escalado (o Sleeper devolve "0").
SLOT_VAZIO = "0"
# Posições que entram no ranking por posição.
POSICOES_RANKING = ("QB", "RB", "WR", "TE", "K", "DEF")

# Elegibilidade de vaga (SEA26-3, MAN-SEA26-3-F2B-AJUSTE): dono ÚNICO. Vagas flexíveis do
# Sleeper; vaga fora do mapa aceita só a própria posição (K e DEF, por exemplo).
ELEGIVEIS_POR_VAGA = {
    "FLEX": ("RB", "WR", "TE"),
    "SUPER_FLEX": ("QB", "RB", "WR", "TE"),
    "REC_FLEX": ("WR", "TE"),
    "WRRB_FLEX": ("RB", "WR"),
}

_AVATAR_CDN = "https://sleepercdn.com/avatars/thumbs/"


# ── utilitários ──────────────────────────────────────────────────────────────

def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _to_int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def slots_titulares(league: dict) -> list:
    """Posições da escalação titular, na ordem da liga (tudo que não é banco)."""
    pos = (league or {}).get("roster_positions") or []
    return [p for p in pos if p not in ("BN", "IR", "TAXI")]


def _regras(league: dict):
    try:
        return league_scoring.rules_from_league(league)
    except league_scoring.RulesError:
        return None


# ── chaves de playoff ────────────────────────────────────────────────────────

def rodada_playoff(league: dict, semana: int):
    """Rodada do playoff da semana (1, 2, 3…) ou None na temporada regular."""
    inicio = _to_int(((league or {}).get("settings") or {}).get("playoff_week_start"))
    if not inicio or semana < inicio:
        return None
    return semana - inicio + 1


def _membros(bracket) -> set:
    out = set()
    for e in bracket or []:
        for k in ("t1", "t2"):
            r = _to_int(e.get(k))
            if r is not None:
                out.add(r)
    return out


def _entrada(bracket, rodada, a, b):
    for e in bracket or []:
        if _to_int(e.get("r")) != rodada:
            continue
        if {_to_int(e.get("t1")), _to_int(e.get("t2"))} == {a, b}:
            return e
    return None


def classificar_confronto(rodada, a, b, winners, losers):
    """(chave, colocação) de um confronto entre os rosters `a` e `b`.

    Procura o par na rodada de cada chave; se a chave da rodada ainda não foi
    preenchida pelo Sleeper, cai para a pertença dos times às chaves. `colocação` é o
    `p` do Sleeper (1 = final, 3 = 3º lugar, 5 = 5º), ou None.
    """
    if rodada is None:
        return CHAVE_REGULAR, None
    e = _entrada(winners, rodada, a, b)
    if e is not None:
        return CHAVE_PRINCIPAL, _to_int(e.get("p"))
    e = _entrada(losers, rodada, a, b)
    if e is not None:
        return CHAVE_CONSOLACAO, _to_int(e.get("p"))
    return classificar_time(rodada, a, winners, losers, outro=b), None


def classificar_time(rodada, roster_id, winners, losers, outro=None):
    """Chave a que um time pertence (para folgas e para chave ainda incompleta)."""
    if rodada is None:
        return CHAVE_REGULAR
    ids = {roster_id} | ({outro} if outro is not None else set())
    if ids & _membros(winners):
        return CHAVE_PRINCIPAL
    if ids & _membros(losers):
        return CHAVE_CONSOLACAO
    return CHAVE_INDEFINIDA


# ── temporada: média e ranking por posição ───────────────────────────────────

def _posicao(sid, pool, proj_por_id):
    p = (pool or {}).get(sid) or {}
    if p.get("position"):
        return p["position"]
    pj = ((proj_por_id or {}).get(sid) or {}).get("player") or {}
    return pj.get("position")


def resumo_temporada(temporada, regras, pool=None, proj_por_id=None) -> dict:
    """{sid: {"pontos", "jogos", "media", "rank_posicao"}} pela regra da liga.

    `temporada` = estatísticas acumuladas da temporada por jogador (formato do
    Sleeper, com `gp`). Universo do ranking: todo jogador com jogo na temporada (gp >
    0) e posição conhecida, comparado só com os da mesma posição; maior pontuação
    primeiro, desempate pelo `sleeper_id`.
    """
    if not temporada or not regras:
        return {}
    out = {}
    por_pos = {}
    for sid, st in temporada.items():
        if not isinstance(st, dict):
            continue
        jogos = st.get("gp")
        if not _num(jogos) or jogos <= 0:
            continue
        pts = league_scoring.score(st, regras)
        out[sid] = {"pontos": pts, "jogos": int(jogos),
                    "media": round(pts / jogos, 2), "rank_posicao": None}
        pos = _posicao(sid, pool, proj_por_id)
        if pos in POSICOES_RANKING:
            por_pos.setdefault(pos, []).append((-pts, str(sid)))
    for lista in por_pos.values():
        for i, (_, sid) in enumerate(sorted(lista), 1):
            out[sid]["rank_posicao"] = i
    return out


# ── jogadores e times ────────────────────────────────────────────────────────

def _nome_jogador(sid, pool, pj):
    p = (pool or {}).get(sid) or {}
    nome = p.get("full_name") or " ".join(
        x for x in (p.get("first_name"), p.get("last_name")) if x)
    if not nome:
        pl = (pj or {}).get("player") or {}
        nome = " ".join(x for x in (pl.get("first_name"), pl.get("last_name")) if x)
    return nome or str(sid)


AUSENCIA_BYE = "BYE"
AUSENCIA_IR = "IR"


def times_com_jogo(projecoes):
    """Times da NFL com jogo na semana: todo `team` e `opponent` das entradas de projeção
    que têm adversário. É a evidência POSITIVA de bye: time fora deste conjunto não joga.
    Sem projeção, ou sem nenhuma entrada com adversário, devolve None — sem evidência,
    ninguém é BYE (projeção ausente nunca vira BYE). Entrada sem adversário de um time que
    joga (jogador fora, sem projeção) NÃO é evidência de bye: medido na semana 14 de 2026,
    64 entradas sem adversário e só 2 times sem jogo."""
    jogam = set()
    for e in projecoes or []:
        if isinstance(e, dict) and e.get("opponent") and e.get("team"):
            jogam.update((e["team"], e["opponent"]))
    return jogam or None


def ausencia(time_nfl, lesao, pontos_reais, com_jogo):
    """Por que o jogador não tem número na semana: "IR", "BYE" ou None.

    - IR: situação de lesão do jogador = "IR" (a mesma fonte do selo de lesão).
    - BYE: o time dele não está entre os times com jogo (`times_com_jogo`); sem essa
      evidência, nunca é BYE.
    - Os dois: prevalece IR (a condição do jogador, que segue depois do bye).
    - Pontuou na semana (real ≠ 0): jogou, não há ausência — a situação de lesão é a de
      hoje, não a da semana exibida.
    """
    if _num(pontos_reais) and pontos_reais != 0:
        return None
    if lesao == "IR":
        return AUSENCIA_IR
    if com_jogo is not None and time_nfl and time_nfl not in com_jogo:
        return AUSENCIA_BYE
    return None


def _jogador(sid, pontos_jogador, semana_iniciada, proj_por_id, regras, pool, temp,
             com_jogo=None):
    if sid in (None, SLOT_VAZIO, ""):
        return None
    pj = (proj_por_id or {}).get(sid)
    pl = (pj or {}).get("player") or {}
    pp = (pool or {}).get(sid) or {}
    projecao = None
    if pj is not None and regras and isinstance(pj.get("stats"), dict):
        projecao = league_scoring.score(pj["stats"], regras)
    real = None
    if semana_iniciada:
        v = (pontos_jogador or {}).get(sid)
        real = round(float(v), 2) if _num(v) else 0.0
    t = (temp or {}).get(sid) or {}
    time_nfl = (pj or {}).get("team") or pl.get("team") or pp.get("team")
    # lesão: a da projeção é a mais fresca (vem junto, a cada leitura); o pool é
    # o cache semanal.
    lesao = pl.get("injury_status") if pj is not None else pp.get("injury_status")
    return {
        "sleeper_id": str(sid),
        "nome": _nome_jogador(sid, pool, pj),
        "posicao": pp.get("position") or pl.get("position"),
        "time_nfl": time_nfl,
        "adversario": (pj or {}).get("opponent"),
        "lesao": lesao,
        # BYE/IR: rótulo no lugar dos números; os números seguem (os totais não mudam).
        "ausencia": ausencia(time_nfl, lesao, real, com_jogo),
        "pontos_reais": real,
        "projecao": projecao,
        "media": t.get("media"),
        "jogos": t.get("jogos"),
        "rank_posicao": t.get("rank_posicao"),
    }


def _time(roster_id, rosters_por_id, users_por_id):
    r = rosters_por_id.get(roster_id) or {}
    u = users_por_id.get(r.get("owner_id")) or {}
    meta = u.get("metadata") or {}
    nome = meta.get("team_name") or u.get("display_name") or f"Time {roster_id}"
    avatar = meta.get("avatar") or (
        _AVATAR_CDN + u["avatar"] if u.get("avatar") else None)
    s = r.get("settings") or {}
    v, d, e = (_to_int(s.get(k)) or 0 for k in ("wins", "losses", "ties"))
    campanha = f"{v}-{d}" + (f"-{e}" if e else "")
    return {"roster_id": roster_id, "nome": nome, "avatar_url": avatar,
            "vitorias": v, "derrotas": d, "empates": e, "campanha": campanha}


def _vantagem(x, y):
    if x is None or y is None:
        return None
    if x > y:
        return "a"
    if y > x:
        return "b"
    return "empate"


def elegivel(posicao, vaga) -> bool:
    """O jogador da `posicao` pode ocupar a `vaga` da escalação."""
    if not posicao or not vaga:
        return False
    return posicao in ELEGIVEIS_POR_VAGA.get(vaga, (vaga,))


def numero_comparado(jogador, semana_iniciada):
    """O número que compara jogadores: pontos reais depois que a semana começou,
    projeção antes. Dono único da escolha (vantagem por posição e reservas)."""
    if jogador is None:
        return None
    return jogador.get("pontos_reais") if semana_iniciada else jogador.get("projecao")


def vantagem_exibida(linha, semana_iniciada):
    """Vantagem de uma linha pelo número comparado; sem o real, a da projeção."""
    if semana_iniciada and linha.get("vantagem_real") is not None:
        return linha["vantagem_real"]
    return linha.get("vantagem_projecao")


def titular_superado(reserva, titulares, slots, semana_iniciada):
    """O titular (ou a vaga vazia) que o reserva poderia substituir com número maior ou
    igual — ou None.

    Comparáveis: as vagas em que a posição do reserva é elegível. Vaga vazia conta se o
    reserva tem número maior que zero (e é a preferida); titular em BYE ou IR conta como
    vaga vazia, com o motivo. Entre titulares, o de menor número. Reserva sem número, ou
    titular sem número, não entra; reserva em BYE ou IR nunca. Igualdade em zero não
    conta (os dois sem pontos não é "superar"). Devolve {vaga, indice, titular,
    numero_titular, numero_reserva, vazia, motivo, posicao_titular} — `motivo` é None,
    "BYE" ou "IR"; `posicao_titular` é a posição do titular comparado (AJUSTE5: cor do
    texto), None na vaga vazia e no titular em BYE ou IR (texto em cor neutra).
    """
    if reserva is None or reserva.get("ausencia"):
        return None
    r = numero_comparado(reserva, semana_iniciada)
    if r is None:
        return None
    melhor = None
    for i, (vaga, t) in enumerate(zip(slots, titulares)):
        if not elegivel(reserva.get("posicao"), vaga):
            continue
        if t is None or t.get("ausencia"):
            if r > 0:
                return {"vaga": vaga, "indice": i, "titular": t and t["nome"],
                        "numero_titular": None, "numero_reserva": r, "vazia": True,
                        "motivo": t and t["ausencia"], "posicao_titular": None}
            continue
        n = numero_comparado(t, semana_iniciada)
        if n is None or not (r > n or (r == n and r != 0)):
            continue
        if melhor is None or n < melhor["numero_titular"]:
            melhor = {"vaga": vaga, "indice": i, "titular": t["nome"],
                      "numero_titular": n, "numero_reserva": r, "vazia": False,
                      "motivo": None, "posicao_titular": t.get("posicao")}
    return melhor


ORDEM_POSICAO_BANCO = ("QB", "RB", "WR", "TE", "K", "DEF")


def ordenar_reservas(reservas, semana_iniciada):
    """Banco na ordem da tela (owner, 16/12/2026): posição QB, RB, WR, TE, K, DEF, sem
    posição conhecida no fim; dentro da posição, do maior para o menor número comparado
    (`numero_comparado`), sem número depois dos que têm; desempate pelo nome."""
    def chave(j):
        pos = j.get("posicao")
        ordem = (ORDEM_POSICAO_BANCO.index(pos) if pos in ORDEM_POSICAO_BANCO
                 else len(ORDEM_POSICAO_BANCO))
        n = numero_comparado(j, semana_iniciada)
        return (ordem, n is None, -(n or 0), j.get("nome") or "")
    return sorted(reservas, key=chave)


def _lado(m, slots, semana_iniciada, proj_por_id, regras, pool, temp, proj_ok,
          com_jogo=None):
    starters = list(m.get("starters") or [])
    starters += [SLOT_VAZIO] * (len(slots) - len(starters))
    pts = m.get("players_points") or {}
    titulares = [_jogador(sid, pts, semana_iniciada, proj_por_id, regras, pool, temp,
                          com_jogo) for sid in starters[:len(slots)]]
    em_campo = {s for s in starters if s not in (None, SLOT_VAZIO, "")}
    reservas = [_jogador(sid, pts, semana_iniciada, proj_por_id, regras, pool, temp,
                         com_jogo) for sid in (m.get("players") or []) if sid not in em_campo]
    reservas = ordenar_reservas(reservas, semana_iniciada)
    for j in reservas:
        j["supera"] = titular_superado(j, titulares, slots, semana_iniciada)
    total_proj = None
    completa = False
    if proj_ok:
        vals = [j["projecao"] for j in titulares if j is not None]
        total_proj = round(sum(v for v in vals if v is not None), 2)
        completa = all(v is not None for v in vals) and len(vals) == len(slots)
    real = None
    if semana_iniciada:
        cp = m.get("custom_points")
        real = round(float(cp if _num(cp) else (m.get("points") or 0)), 2)
    return titulares, reservas, total_proj, completa, real


# ── montagem da semana ───────────────────────────────────────────────────────

def montar_semana(semana, league, users, rosters, matchups, winners=None,
                  losers=None, projecoes=None, pool=None, temporada=None) -> dict:
    """Estrutura completa da tela de confrontos de uma semana.

    Entradas no formato do Sleeper: `league` (objeto da liga), `users`, `rosters`,
    `matchups` (da semana), `winners`/`losers` (brackets), `projecoes` (lista do
    endpoint de projeção, com `player_id`, `stats`, `team`, `opponent`, `player`),
    `pool` ({sid: jogador}) e `temporada` ({sid: estatística acumulada, com `gp`}).
    Qualquer um dos opcionais pode faltar.
    """
    semana = int(semana)
    slots = slots_titulares(league)
    regras = _regras(league)
    proj_por_id = {}
    for e in projecoes or []:
        if isinstance(e, dict) and e.get("player_id") is not None:
            proj_por_id[str(e["player_id"])] = e
    proj_ok = bool(proj_por_id) and regras is not None
    com_jogo = times_com_jogo(projecoes)
    temp = resumo_temporada(temporada, regras, pool, proj_por_id)

    rosters_por_id = {_to_int(r.get("roster_id")): r for r in rosters or []}
    users_por_id = {u.get("user_id"): u for u in users or []}
    rodada = rodada_playoff(league, semana)

    semana_iniciada = any(
        _num(m.get("points")) and m.get("points") > 0 for m in matchups or []) or any(
        _num(v) and v != 0
        for m in matchups or [] for v in (m.get("players_points") or {}).values())

    por_id, folgas_ids = {}, []
    for m in matchups or []:
        rid = _to_int(m.get("roster_id"))
        if m.get("matchup_id") is None:
            folgas_ids.append(rid)
        else:
            por_id.setdefault(m["matchup_id"], []).append(m)

    confrontos = []
    for mid, lados in por_id.items():
        lados = sorted(lados, key=lambda x: _to_int(x.get("roster_id")) or 0)[:2]
        a = lados[0]
        b = lados[1] if len(lados) > 1 else {"roster_id": None}
        ra, rb = _to_int(a.get("roster_id")), _to_int(b.get("roster_id"))
        chave, colocacao = classificar_confronto(rodada, ra, rb, winners, losers)
        la = _lado(a, slots, semana_iniciada, proj_por_id, regras, pool, temp, proj_ok,
                   com_jogo)
        lb = _lado(b, slots, semana_iniciada, proj_por_id, regras, pool, temp, proj_ok,
                   com_jogo)
        linhas = []
        for i, slot in enumerate(slots):
            ja, jb = la[0][i], lb[0][i]
            linhas.append({
                "slot": slot, "a": ja, "b": jb,
                "vantagem_projecao": _vantagem(ja and ja["projecao"],
                                               jb and jb["projecao"]),
                "vantagem_real": _vantagem(ja and ja["pontos_reais"],
                                           jb and jb["pontos_reais"]),
            })
        times = []
        for rid, lado in ((ra, la), (rb, lb)):
            t = _time(rid, rosters_por_id, users_por_id)
            t.update({"pontos_reais": lado[4], "pontos_projetados": lado[2],
                      "projecao_completa": lado[3]})
            times.append(t)
        confrontos.append({
            "matchup_id": mid, "chave": chave, "colocacao": colocacao,
            "times": times, "linhas": linhas, "reservas": [la[1], lb[1]],
            "vantagem_projecao": _vantagem(times[0]["pontos_projetados"],
                                           times[1]["pontos_projetados"]),
            "vantagem_real": _vantagem(times[0]["pontos_reais"],
                                       times[1]["pontos_reais"]),
        })

    # chave principal primeiro; dentro dela, eliminatória/final antes de colocação.
    confrontos.sort(key=lambda c: (_ORDEM_CHAVE.get(c["chave"], 9),
                                   c["colocacao"] or 0, c["matchup_id"]))
    folgas = [{"chave": classificar_time(rodada, rid, winners, losers),
               "time": _time(rid, rosters_por_id, users_por_id)}
              for rid in folgas_ids]
    folgas.sort(key=lambda f: (_ORDEM_CHAVE.get(f["chave"], 9), f["time"]["roster_id"]))

    return {
        "semana": semana,
        "fase": "regular" if rodada is None else "playoffs",
        "rodada": rodada,
        "slots": slots,
        "semana_iniciada": semana_iniciada,
        "projecao_disponivel": proj_ok,
        "temporada_disponivel": bool(temp),
        "confrontos": confrontos,
        "folgas": folgas,
    }

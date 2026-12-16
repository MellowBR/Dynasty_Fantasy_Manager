"""
confrontos_leitura.py — SEA26-3 fatia 2 (MAN-SEA26-3-F2B): ponto ÚNICO de leitura do
Sleeper para a tela de confrontos.

Lê, pela API pública do Sleeper e só em leitura, os insumos do núcleo puro
`confrontos.montar_semana` e devolve a semana montada com avisos. Não escreve em banco,
não depende do sync e não é usado por ele.

- **Sem nova definição** da URL base nem da liga: `sync_sleeper.BASE_URL` e
  `models.LEAGUE_ID`. As projeções moram no mesmo host, fora do `/v1` (`HOST` é derivado
  da base, não redefinido).
- **Cache curto por URL, no processo:** `TTL_CURTO` para liga, escalações e chaves;
  `TTL_LONGO` para projeções e estatísticas da temporada (os dois maiores, que mudam
  devagar antes dos jogos). `forcar=True` (botão "Atualizar") refaz todas as leituras.
- **Limite de tempo por chamada** (`TIMEOUT`) e leitura em paralelo, em duas rodadas
  (a semana e a temporada dependem do estado e da liga).
- **Degradação:** falha numa leitura usa a leitura anterior, se houver (com aviso);
  sem ela, o campo fica vazio e a montagem segue. Nada aqui levanta exceção para a rota.
- Pool de jogadores: o cache do F13 pelo índice memoizado do `nfl_context`, sem rede.

Exceção declarada no SEA26-3: esta é uma página que faz rede ao abrir. Ela se desfaz se os
confrontos passarem a ser ingeridos e guardados.
"""
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import requests

import confrontos
from models import LEAGUE_ID
from sync_sleeper import BASE_URL

HOST = BASE_URL.rsplit("/v1", 1)[0]        # projeções: mesmo host, fora do /v1
TIMEOUT = (3.05, 8)                        # (conexão, leitura) por chamada, em segundos
TTL_CURTO = 120
TTL_LONGO = 900
MAX_ENTRADAS = 40
SEMANA_FALLBACK = 1

AVISO_ESSENCIAL = ("Não foi possível ler o Sleeper agora (liga ou escalações). "
                   "Tente atualizar em instantes.")
AVISO_ANTERIOR = ("O Sleeper não respondeu a uma das leituras; a tela usa a leitura "
                  "anterior dessa parte.")
AVISO_PROJECAO = ("Projeções indisponíveis no momento: a tela mostra escalações e pontos, "
                  "sem projeção.")
AVISO_TEMPORADA = ("Estatísticas da temporada indisponíveis: média e ranking na posição "
                   "ficam em branco.")
AVISO_CHAVE = ("Chave dos playoffs indisponível: os confrontos aparecem sem separação "
               "entre principal e consolação.")
AVISO_CHAVE_INCOMPLETA = ("O Sleeper ainda não preencheu a chave desta rodada; "
                          "a classificação de alguns confrontos está pendente.")
AVISO_SEM_CONFRONTOS = "O Sleeper ainda não publicou os confrontos desta semana."
AVISO_ESTADO = "Não foi possível saber a semana corrente da NFL; mostrando a semana {s}."


# ── rede e cache ─────────────────────────────────────────────────────────────

def _http_json(url):
    """A única chamada de rede do módulo."""
    r = requests.get(url, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()


_cache = {}                 # url → (instante monotônico, lido_em UTC, dado, falhou)
_lock = threading.Lock()


def limpar_cache():
    with _lock:
        _cache.clear()


def _guardar(url, dado):
    agora = time.monotonic()
    with _lock:
        if len(_cache) >= MAX_ENTRADAS:
            for k in sorted(_cache, key=lambda k: _cache[k][0])[:len(_cache) - MAX_ENTRADAS + 1]:
                del _cache[k]
        _cache[url] = (agora, datetime.utcnow(), dado, False)
        return _cache[url]


def _marcar_falha(url):
    """A última tentativa falhou: a leitura guardada segue servindo, com aviso, até a
    próxima tentativa que der certo."""
    with _lock:
        e = _cache.get(url)
        if e:
            _cache[url] = (e[0], e[1], e[2], True)


def ler(url, ttl, forcar=False, enxugar=None):
    """(dado, lido_em, situacao). situacao: 'cache', 'rede', 'anterior' ou 'falha'."""
    with _lock:
        entrada = _cache.get(url)
    if entrada and not forcar and time.monotonic() - entrada[0] < ttl:
        return entrada[2], entrada[1], "anterior" if entrada[3] else "cache"
    try:
        dado = _http_json(url)
        if enxugar is not None:
            dado = enxugar(dado)
    except Exception:                       # rede, HTTP, JSON ou formato: degrada
        if entrada:
            _marcar_falha(url)
            return entrada[2], entrada[1], "anterior"
        return None, None, "falha"
    _, lido_em, dado, _ = _guardar(url, dado)
    return dado, lido_em, "rede"


# ── enxugamento (memória do cache) ───────────────────────────────────────────

_CAMPOS_JOGADOR_PROJ = ("first_name", "last_name", "position", "team", "injury_status")


def enxugar_projecoes(dado):
    """Só o que o núcleo lê: player_id, stats, team, opponent e o jogador reduzido."""
    if not isinstance(dado, list):
        raise ValueError("projeções em formato inesperado")
    out = []
    for e in dado:
        if not isinstance(e, dict) or e.get("player_id") is None:
            continue
        pl = e.get("player") or {}
        out.append({"player_id": e["player_id"], "stats": e.get("stats") or {},
                    "team": e.get("team"), "opponent": e.get("opponent"),
                    "player": {k: pl.get(k) for k in _CAMPOS_JOGADOR_PROJ}})
    return out


def enxugar_temporada(dado):
    """Só quem jogou: o universo do ranking e da média é `gp > 0`."""
    if not isinstance(dado, dict):
        raise ValueError("estatísticas da temporada em formato inesperado")
    return {sid: st for sid, st in dado.items()
            if isinstance(st, dict) and isinstance(st.get("gp"), (int, float))
            and st.get("gp") > 0}


def _lista(dado):
    if not isinstance(dado, list):
        raise ValueError("lista esperada")
    return dado


def _objeto(dado):
    if not isinstance(dado, dict):
        raise ValueError("objeto esperado")
    return dado


# ── URLs (base e liga reusadas) ──────────────────────────────────────────────

def _urls_base(liga_id):
    return {
        "estado": (f"{BASE_URL}/state/nfl", TTL_CURTO, _objeto),
        "liga": (f"{BASE_URL}/league/{liga_id}", TTL_CURTO, _objeto),
        "usuarios": (f"{BASE_URL}/league/{liga_id}/users", TTL_CURTO, _lista),
        "rosters": (f"{BASE_URL}/league/{liga_id}/rosters", TTL_CURTO, _lista),
        "chave_principal": (f"{BASE_URL}/league/{liga_id}/winners_bracket", TTL_CURTO, _lista),
        "chave_consolacao": (f"{BASE_URL}/league/{liga_id}/losers_bracket", TTL_CURTO, _lista),
    }


def _urls_semana(liga_id, temporada, semana):
    pos = "&".join(f"position[]={p}" for p in confrontos.POSICOES_RANKING)
    return {
        "matchups": (f"{BASE_URL}/league/{liga_id}/matchups/{semana}", TTL_CURTO, _lista),
        "projecoes": (f"{HOST}/projections/nfl/{temporada}/{semana}?season_type=regular&{pos}",
                      TTL_LONGO, enxugar_projecoes),
        "temporada": (f"{BASE_URL}/stats/nfl/regular/{temporada}", TTL_LONGO, enxugar_temporada),
    }


def _ler_varias(urls, forcar):
    with ThreadPoolExecutor(max_workers=len(urls)) as ex:
        futs = {nome: ex.submit(ler, u, ttl, forcar, enx) for nome, (u, ttl, enx) in urls.items()}
        return {nome: f.result() for nome, f in futs.items()}


def _pool():
    """Pool do F13 (sem rede), pelo índice memoizado do `nfl_context`."""
    try:
        import nfl_context
        return nfl_context._get_index()
    except Exception:
        return {}


# ── semanas ──────────────────────────────────────────────────────────────────

def _int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def ultima_semana(liga, chave_principal):
    """Última semana da temporada da liga: início dos playoffs + rodadas − 1."""
    inicio = _int(((liga or {}).get("settings") or {}).get("playoff_week_start"))
    if not inicio:
        return 18
    rodadas = max((_int(e.get("r")) or 0 for e in chave_principal or []
                   if isinstance(e, dict)), default=0)
    return inicio + (rodadas or 3) - 1


def semana_padrao(estado, liga, ultima):
    """A semana corrente da NFL, limitada à temporada da liga; sem estado, None."""
    if not isinstance(estado, dict):
        return None
    sem = _int(estado.get("display_week")) or _int(estado.get("week"))
    temp_estado, temp_liga = _int(estado.get("season")), _int((liga or {}).get("season"))
    if temp_estado and temp_liga and temp_estado > temp_liga:
        return ultima
    if estado.get("season_type") in ("post", "off"):
        return ultima
    if not sem:
        return None
    return max(1, min(sem, ultima))


# ── porta da rota ────────────────────────────────────────────────────────────

def carregar_semana(semana=None, forcar=False, liga_id=None):
    """Lê o Sleeper e monta a semana. Nunca levanta.

    Devolve {semana, semana_padrao, ultima_semana, dados (ou None), avisos, lido_em,
    leituras {nome: situacao}}.
    """
    liga_id = liga_id or LEAGUE_ID
    avisos, leituras = [], {}
    base = _ler_varias(_urls_base(liga_id), forcar)
    leituras.update({k: v[2] for k, v in base.items()})
    estado, liga = base["estado"][0], base["liga"][0]
    usuarios, rosters = base["usuarios"][0], base["rosters"][0]
    principal, consolacao = base["chave_principal"][0], base["chave_consolacao"][0]

    ultima = ultima_semana(liga, principal)
    padrao = semana_padrao(estado, liga, ultima)
    if padrao is None:
        padrao = SEMANA_FALLBACK
        if liga is not None:
            avisos.append(AVISO_ESTADO.format(s=padrao))
    sem = _int(semana)
    sem = padrao if sem is None or not 1 <= sem <= ultima else sem

    out = {"semana": sem, "semana_padrao": padrao, "ultima_semana": ultima, "dados": None,
           "avisos": avisos, "lido_em": None, "leituras": leituras}
    temporada = (liga or {}).get("season") or (estado or {}).get("season")
    if liga is None or usuarios is None or rosters is None or not temporada:
        avisos.append(AVISO_ESSENCIAL)
        return out

    sem_dados = _ler_varias(_urls_semana(liga_id, temporada, sem), forcar)
    leituras.update({k: v[2] for k, v in sem_dados.items()})
    matchups, lido_em = sem_dados["matchups"][0], sem_dados["matchups"][1]
    projecoes, temp = sem_dados["projecoes"][0], sem_dados["temporada"][0]
    if matchups is None:
        avisos.append(AVISO_ESSENCIAL)
        return out

    rodada = confrontos.rodada_playoff(liga, sem)
    if "anterior" in leituras.values():
        avisos.append(AVISO_ANTERIOR)
    if projecoes is None:
        avisos.append(AVISO_PROJECAO)
    if temp is None:
        avisos.append(AVISO_TEMPORADA)
    if rodada and (principal is None or consolacao is None):
        avisos.append(AVISO_CHAVE)

    dados = confrontos.montar_semana(
        sem, liga, usuarios, rosters, matchups, winners=principal, losers=consolacao,
        projecoes=projecoes, pool=_pool(), temporada=temp)
    if not dados["confrontos"] and not dados["folgas"]:
        avisos.append(AVISO_SEM_CONFRONTOS)
    if rodada and principal is not None and consolacao is not None and any(
            x["chave"] == confrontos.CHAVE_INDEFINIDA
            for x in dados["confrontos"] + dados["folgas"]):
        avisos.append(AVISO_CHAVE_INCOMPLETA)
    out.update(dados=dados, lido_em=lido_em)
    return out

"""Tela de confrontos para o podcast — SEA26-3 fatia 2 (MAN-SEA26-3-F2B).

Página para qualquer usuário logado, no modelo do box score de confronto da ESPN:
faixa com os confrontos da semana, cabeçalho do confronto, tabela espelhada por posição
da escalação, totais, reservas e carimbo da última leitura.

Os dados vêm de `confrontos_leitura.carregar_semana` (Sleeper ao vivo, cache curto) e do
núcleo puro `confrontos`. Esta rota só lê: nada em banco, nada no sync. O modelo da tela
(`montar_tela`) é puro, sem Flask, e é o que os testes exercem.
"""
from itertools import zip_longest

from flask import Blueprint, redirect, render_template, request, url_for
from flask_login import login_required

import confrontos
import confrontos_leitura

confrontos_bp = Blueprint("confrontos", __name__)

ROTULO_CHAVE = {
    confrontos.CHAVE_PRINCIPAL: "Chave principal",
    confrontos.CHAVE_CONSOLACAO: "Consolação",
    confrontos.CHAVE_REGULAR: "Temporada regular",
    confrontos.CHAVE_INDEFINIDA: "Playoffs",
}
ROTULO_COLOCACAO = {1: "Final", 3: "Disputa do 3º lugar", 5: "Disputa do 5º lugar"}
LESAO_SIGLA = {"Questionable": "Q", "Doubtful": "D", "Out": "O", "IR": "IR",
               "PUP": "PUP", "Sus": "SUS", "COV": "COV", "DNR": "DNR", "NA": None}
AVISO_INTERNO = "Algo falhou ao montar a tela; tente atualizar em instantes."


def _sigla_lesao(status):
    if not status:
        return None
    return LESAO_SIGLA.get(status, status[:3].upper())


def _vantagem_exibida(linha, iniciada):
    """Depois que a semana começou, a vantagem segue os pontos reais; antes, a projeção
    (regra no núcleo: `confrontos.vantagem_exibida`)."""
    return confrontos.vantagem_exibida(linha, iniciada)


def _texto_supera(s):
    """Texto do destaque do reserva; a decisão vem pronta do núcleo."""
    if not s:
        return None
    if s["vazia"]:
        if s.get("motivo") == confrontos.AUSENCIA_BYE:
            return f"titular {s['titular']} em bye · {s['vaga']}"
        if s.get("motivo") == confrontos.AUSENCIA_IR:
            return f"titular {s['titular']} em IR · {s['vaga']}"
        return f"vaga {s['vaga']} vazia"
    return f"≥ {s['titular']} · {s['vaga']}"


def _rotulo(confronto):
    rot = ROTULO_CHAVE.get(confronto["chave"], "")
    col = confronto.get("colocacao")
    if confronto["chave"] == confrontos.CHAVE_PRINCIPAL and col in ROTULO_COLOCACAO:
        rot = ROTULO_COLOCACAO[col]
    return rot


def _com_lesao(j):
    if j is None:
        return None
    return dict(j, lesao_sigla=_sigla_lesao(j.get("lesao")),
                supera_texto=_texto_supera(j.get("supera")))


def montar_tela(resultado, m=None):
    """Modelo da página a partir de `carregar_semana`. Puro; nunca levanta para dado
    faltante (campo vazio)."""
    dados = resultado.get("dados") or {}
    iniciada = bool(dados.get("semana_iniciada"))
    lista = dados.get("confrontos") or []

    faixa, grupos = [], []
    for x in lista:
        a, b = x["times"]
        item = {"matchup_id": x["matchup_id"], "chave": x["chave"], "rotulo": _rotulo(x),
                "a": a["nome"], "b": b["nome"],
                "pa": a["pontos_reais"] if iniciada else a["pontos_projetados"],
                "pb": b["pontos_reais"] if iniciada else b["pontos_projetados"]}
        faixa.append(item)
        if not grupos or grupos[-1]["chave"] != x["chave"]:
            grupos.append({"chave": x["chave"], "rotulo": ROTULO_CHAVE.get(x["chave"], ""),
                           "itens": [], "folgas": []})
        grupos[-1]["itens"].append(item)
    for f in dados.get("folgas") or []:
        g = next((g for g in grupos if g["chave"] == f["chave"]), None)
        if g is None:
            g = {"chave": f["chave"], "rotulo": ROTULO_CHAVE.get(f["chave"], ""),
                 "itens": [], "folgas": []}
            grupos.append(g)
        g["folgas"].append(f["time"]["nome"])

    sel = None
    if lista:
        alvo = confrontos._to_int(m)
        sel = next((x for x in lista if x["matchup_id"] == alvo), lista[0])

    confronto = None
    if sel is not None:
        linhas = [{"slot": l["slot"], "a": _com_lesao(l["a"]), "b": _com_lesao(l["b"]),
                   "vantagem": _vantagem_exibida(l, iniciada)} for l in sel["linhas"]]
        reservas = [{"a": _com_lesao(ja), "b": _com_lesao(jb)}
                    for ja, jb in zip_longest(*sel["reservas"])]
        vant = (sel["vantagem_real"] if iniciada and sel["vantagem_real"] is not None
                else sel["vantagem_projecao"])
        confronto = {"matchup_id": sel["matchup_id"], "rotulo": _rotulo(sel),
                     "times": sel["times"], "linhas": linhas, "reservas": reservas,
                     "vantagem": vant}

    return {
        "semana": resultado.get("semana"),
        "semana_padrao": resultado.get("semana_padrao"),
        "semanas": list(range(1, (resultado.get("ultima_semana") or 0) + 1)),
        "fase": dados.get("fase"),
        "rodada": dados.get("rodada"),
        "iniciada": iniciada,
        "projecao_disponivel": bool(dados.get("projecao_disponivel")),
        "grupos": grupos,
        "faixa": faixa,
        "confronto": confronto,
        "avisos": list(resultado.get("avisos") or []),
        "lido_em": resultado.get("lido_em"),
    }


@confrontos_bp.route("/confrontos")
@login_required
def confrontos_page():
    semana = request.args.get("semana")
    m = request.args.get("m")
    if request.args.get("atualizar"):
        try:
            confrontos_leitura.carregar_semana(semana, forcar=True)
        except Exception:
            pass
        args = {k: v for k, v in (("semana", semana), ("m", m)) if v}
        return redirect(url_for("confrontos.confrontos_page", **args))
    try:
        tela = montar_tela(confrontos_leitura.carregar_semana(semana), m)
    except Exception:
        tela = montar_tela({"avisos": [AVISO_INTERNO]})
    return render_template("confrontos.html", **tela)

"""
league_scoring.py — C3 fatia 1 (MAN-C3-F2A): a pontuação da liga, num lugar só.

A DEFINIÇÃO das regras é do Sleeper: o `scoring_settings` do objeto da liga (pesos
de chave × valor). Este módulo é o ÚNICO que as lê e o único que pontua; quem coleta
guarda um retrato com hash (`models.ScoringRules`). ⛔ Nenhum outro módulo do repo
escreve pesos de pontuação nem lê `scoring_settings` (guarda em
`production_collect_test.py`).

Fato medido (MAN-C3-F2A): as regras são lineares — os bônus (TD de 50+ jardas, faixas
de pontos sofridos da defesa) já chegam calculados como chaves da estatística. Pontuar
é a soma de peso × valor, sem faixa nem condição.

Núcleo puro (sem DB, sem rede): `validate_rules`, `rules_hash`, `score`,
`scorable_stats`. A leitura da liga é feita por quem chama (`rules_from_league`
só extrai e valida).
"""
import hashlib
import json

# Chaves de jogo guardadas junto das estatísticas pontuáveis (critério de jogo).
GAME_KEYS = ("gp", "gms_active")


class RulesError(ValueError):
    """Regras de pontuação ausentes ou em formato inesperado."""


def _is_number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate_rules(rules) -> dict:
    """Devolve as regras como {chave: float}; recusa vazio ou peso não numérico."""
    if not isinstance(rules, dict) or not rules:
        raise RulesError("scoring_settings ausente ou vazio")
    bad = [k for k, v in rules.items() if not isinstance(k, str) or not _is_number(v)]
    if bad:
        raise RulesError(f"scoring_settings com peso não numérico: {sorted(bad)[:5]}")
    return {k: float(v) for k, v in rules.items()}


def rules_from_league(league: dict) -> dict:
    """Extrai e valida o `scoring_settings` do objeto da liga do Sleeper."""
    if not isinstance(league, dict):
        raise RulesError("objeto da liga ausente")
    return validate_rules(league.get("scoring_settings"))


def rules_hash(rules: dict) -> str:
    canon = json.dumps({k: float(v) for k, v in rules.items()},
                       sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def score(stats: dict, rules: dict) -> float:
    """Pontos de uma linha de estatística (uma semana) pelas regras da liga."""
    total = 0.0
    for key, weight in rules.items():
        v = stats.get(key, 0)
        if _is_number(v):
            total += float(weight) * float(v)
    return round(total, 2)


def scorable_stats(stats: dict, rules: dict) -> dict:
    """Só as chaves que a liga pontua, mais as de jogo — o que se guarda por semana."""
    return {k: v for k, v in stats.items()
            if (k in rules or k in GAME_KEYS) and _is_number(v)}

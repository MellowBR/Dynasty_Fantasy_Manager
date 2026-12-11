"""
contract_horizon.py — horizonte de contratos do planejador de elenco (fatia 1 do C2).

Núcleo PURO: sem banco, sem rede, sem Flask. Quem monta os insumos e chama daqui é
`routes/salary.py`. Mesma separação do `salary_engine` e do `contract_regua`.

**A regra mora no motor, não aqui.** O horizonte é a cadeia do ROLLOVER REAL
(`salary_engine.apply_season_rollover`) aplicada temporada a temporada sobre o estado
gravado do jogador. Por decisão do owner (MAN-C2-F2A, 11/12/2026):

- **D1-A — vencimento pelo SINAL do motor.** A cadeia para quando o motor devolve ano de
  contrato 1, que é o sinal de renovação — o MESMO que o rollover real usa para contar
  renovações (`routes/offseason.py`, `if new_yr == 1`). O valor renovado é DESCARTADO aqui
  e nunca sai do servidor: a renovação é a fatia 3. ⛔ Nenhuma comparação de
  `contract_year` com o tamanho do contrato neste módulo — seria uma segunda definição de
  "vencido".
- **Piso = a MESMA cadeia com a tabela ESPN zerada.** Com ESPN 0, a valorização devolve o
  salário anterior e o ano 2 de waiver/FA devolve $1 — exatamente o piso certo, sem regra
  própria.
- **Folha comprometida pela régua única** (`salary_engine.roster_salary`, OFF26-16): IR
  conta, cortado no cenário sai, contrato vencido sai.

⛔ Proibido aqui (F1 do C2): `full_contract_table` / `compute_salary_for_year`
(reconstroem do ano 1 e erram para 195/282 rosterados) e encadear `project_next_salary`
(diverge do rollover sem ESPN — [[F16]]).
"""

from types import SimpleNamespace

from salary_engine import apply_season_rollover, roster_salary

HORIZON_LENGTH = 3          # temporadas à frente da base (cobre o fim de todo contrato vigente)
FLOOR_ESPN = 0.0            # tabela zerada → piso


def horizon_seasons(base_season: int, length: int = HORIZON_LENGTH) -> list:
    """As temporadas do horizonte: as `length` seguintes à base (= `current_season`, a
    temporada do salário GRAVADO — em qualquer fase do ciclo)."""
    return [base_season + i for i in range(1, length + 1)]


def _chain(player, espn_by_season: list) -> list:
    """Cadeia do rollover real. `espn_by_season` = [(season, espn_adj), ...] em ordem.
    Devolve, por temporada, `(contract_year, salary)` ou `None` (contrato vencido)."""
    stub = SimpleNamespace(
        salary=player.salary,
        contract_year=player.contract_year,
        acquisition_type=player.acquisition_type,
        espn_ref_value=player.espn_ref_value,
    )
    out, vencido = [], False
    for _season, espn in espn_by_season:
        if vencido:
            out.append(None)
            continue
        new_sal, new_yr, _rule = apply_season_rollover(stub, new_espn_adj=espn)
        if new_yr == 1:               # sinal de renovação do motor (D1-A) — valor descartado
            vencido = True
            out.append(None)
            continue
        out.append((new_yr, int(new_sal)))
        stub.salary, stub.contract_year = new_sal, new_yr
    return out


def player_horizon(player, espn_by_season: list) -> list:
    """Células do horizonte de um jogador.

    `espn_by_season`: [(season, espn_adj_da_hipotese), ...]. Cada célula:
    `{season, vencido, contract_year, piso, hipotese, igual}` — com `vencido=True` os
    demais campos são None (nenhum valor de renovação existe na saída)."""
    hip = _chain(player, espn_by_season)
    piso = _chain(player, [(s, FLOOR_ESPN) for s, _ in espn_by_season])
    cells = []
    for (season, _), h, f in zip(espn_by_season, hip, piso):
        # O vencimento não depende da ESPN; se as duas cadeias discordarem, é defeito.
        assert (h is None) == (f is None), "piso e hipótese discordam sobre o vencimento"
        if h is None:
            cells.append({"season": season, "vencido": True, "contract_year": None,
                          "piso": None, "hipotese": None, "igual": None})
            continue
        assert h[0] == f[0], "piso e hipótese discordam sobre o ano de contrato"
        cells.append({"season": season, "vencido": False, "contract_year": h[0],
                      "piso": f[1], "hipotese": h[1], "igual": f[1] == h[1]})
    return cells


def is_last_year(cells: list) -> bool:
    """Último ano de contrato na temporada base = o PRIMEIRO passo da cadeia já vence.
    Sai da mesma cadeia — a tag da tela não tem regra própria."""
    return bool(cells) and cells[0]["vencido"]


def first_season_delta(player, cells: list):
    """Δ exibido ao lado da 1ª temporada (D2-ii): hipótese da 1ª temporada − salário
    gravado. None quando o contrato vence na 1ª temporada."""
    if not cells or cells[0]["vencido"]:
        return None
    return cells[0]["hipotese"] - int(player.salary)


def horizon_totals(cells_by_player: dict, kept_ids) -> list:
    """Folha COMPROMETIDA SOB CONTRATO por temporada, nas duas leituras.

    `cells_by_player`: {player_id: [células]}. Só os `kept_ids` entram (cenário keep/corte
    da tela); contrato vencido sai da soma. A soma é a régua única (`roster_salary`).
    Rookies do cenário nunca entram (são aquisição — fatia 2)."""
    kept = set(kept_ids)
    if not cells_by_player:
        return []
    n_seasons = len(next(iter(cells_by_player.values())))
    totals = []
    for i in range(n_seasons):
        vivos = [cells[i] for pid, cells in cells_by_player.items()
                 if pid in kept and not cells[i]["vencido"]]
        season = next(iter(cells_by_player.values()))[i]["season"]
        totals.append({
            "season": season,
            "jogadores": len(vivos),
            "piso": int(roster_salary([SimpleNamespace(salary=c["piso"], is_dropped=False)
                                       for c in vivos])),
            "hipotese": int(roster_salary([SimpleNamespace(salary=c["hipotese"],
                                                           is_dropped=False)
                                           for c in vivos])),
        })
    return totals


def repeated_table(player, seasons: list) -> list:
    """A hipótese de hoje: a tabela ATUAL repetida em todas as temporadas. "Atual" é a
    coluna `espn_ref_value` — a mesma que o rollover real lê (decisão do owner sobre a
    premissa 2 da F2A). Quando houver tabela prevista (fatia 3), ela entra no lugar desta
    função, por temporada."""
    return [(s, player.espn_ref_value or 0.0) for s in seasons]

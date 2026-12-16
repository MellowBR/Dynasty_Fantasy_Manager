# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Dynasty SB is a Flask web app for managing a 12-team dynasty fantasy football league (Sleeper platform). It handles salary cap, contracts, trades, draft picks, and offseason workflows. The primary artifact is `dynasty.db`, consumed by the companion `fantasy_optimizer` and `predictor` projects. All projects live under `C:\Users\Erico Mello\Fantasy\`.

**League:** Dynasty SB | **My team:** Cangaceiros da Colina (MellowBR) | **Sleeper League ID:** 1316547584378048512

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run app (port 5000) — 1º boot semeia salary/contract de data/dynasty_rosters_clean.csv
# (bootstrap one-shot, F12: boots seguintes preservam edições in-app; flag csv_bootstrap_done)
python app.py

# Run salary engine unit tests (62)
python salary_engine_test.py

# Run keeper audit unit tests (OFF26-4 — núcleo puro, sem Flask/DB/rede)
python keeper_audit_test.py

# Run cap régua tests (OFF26-16 — folha única com IR; núcleo puro + ORM em memória)
python cap_regua_test.py

# Run cap projetado das telas de liga (L3 — 27 testes; composição única + guardas)
python cap_projetado_test.py

# Run urna do late drop + keeper sheet via sync (OFF26-10 — 64 testes)
python late_drop_test.py

# Run poka-yokes da ordem da intertemporada (OFF26-23 — 15 testes; gates + clear com backup)
python poka_yoke_test.py

# Run parse do JS inline de todos os templates (OFF26-23-FIX — 3 testes; node ou fallback)
python template_js_test.py

# Run gate mecânico da tabela ESPN definitiva no rollover (OFF26-25 — 38 testes)
python espn_gate_test.py

# Run núcleo do script de população do board da fantasma (OFF26-24 — 151 testes; sem browser)
python phantom_board_test.py

# Run auditor poka-yoke do backlog ativo (O5 — gate do checklist de fim de sessão; read-only)
python tools/backlog_audit.py

# Run núcleo puro da sonda de validação visual (O7 — 34 testes; sem browser)
python visual_probe_test.py

# Run sonda de validação visual (O7 — GATE de sessão que toca CSS/template; ~20s)
python tools/visual_probe/cli.py           # exit ≠ 0 em achado NOVO
python tools/visual_probe/cli.py --list    # cobertura, larguras e motivos

# Run janela selada / runner do ensaio (OFF26-1 — 22 testes)
python janela_ensaio_test.py

# Run lista de exclusão do importador (OFF26-11 — 36 testes; núcleo puro + ORM em memória)
python keeper_exclusion_test.py

# Run régua de contrato vivo × morto no sync + arbitragem (OFF26-42 — 38 testes;
# núcleo puro + ORM em memória + guardas AST)
python contract_regua_test.py

# Run re-add pelas transações no sync (MAN-OFF26-42 — 29 testes; McLaurin, cadeia, marcadores,
# corte, guarda (d), drop retroativo, modo B, chave de liberação; ORM em memória, sem rede)
python off26_42_tx_test.py

# Run ensaio do sync da régua numa CÓPIA do banco (nunca o vivo) / comparação backup × vivo
python tools/regua_sync_ensaio.py --sync --db <abs> --confirm-db <abs>
python tools/regua_sync_ensaio.py --compare --before <abs> --after <abs>   # só leitura

# Run backfill dos eventos de rollover 2026 (OFF26-36 Parte 4 — 8 testes)
python off26_36_backfill_test.py

# Run contexto NFL da página do jogador (O2 Batch 1 — 19 testes; núcleo puro, sem DB/rede/FS)
python nfl_context_test.py

# Run busca de jogador (M10 — 37 testes; núcleo puro + endpoint em ORM de memória + guardas;
# C2 troca: sem os filtros a resposta é idêntica à de antes)
python player_search_test.py

# Run simulação de troca no planejador (C2 fase 1, MAN-C2-F2C + UX15 — 26 testes; efeito na barra,
# recusas do /budget, linhas pelo helper do GET, links com jogadores, avisos do servidor,
# simulação pura sem escrita, guarda de cliente)
python trade_sim_test.py

# Run jogadores pré-selecionados na tela de trades (UX15 — 10 testes; validação no servidor,
# página idêntica sem parâmetro, perfil, JS real no node com controle positivo)
python trades_preset_test.py

# Run estágio da sheet na auditoria (OFF26-22 — 25 testes; camada de LEITURA, não o núcleo)
python keeper_audit_stage_test.py

# Run cenário do cap projector é do time exibido (UX30 — 9 testes; o <script> real roda no
# node com DOM/fetch falsos + controle positivo embutido; camada estática roda sem node;
# C2 fase 1: os dois estados do board de rookies; C3 fatia 3: alternar fotografia ↔ projeção
# preserva o cenário)
python cap_projector_scenario_test.py

# Run horizonte de contratos do planejador (C2 — 20 testes; núcleo puro: fidelidade à cadeia
# do rollover, piso, régua única; C2 fase 1: horizonte FORA da resposta do GET e do /budget,
# isolamento /league e /team, template sem horizonte, guarda de cliente — C3 fatia 3: também
# sobre os campos da projeção e sobre comparação)
python contract_horizon_test.py

# Run coleta da produção semanal (C3 fatia 1, MAN-C3-F2A — 31 testes; pontuação reproduz as 6
# referências de 2025, lotes de 3 semanas, falhas sem gravação, isolamento, endpoint de status,
# passo do sync com e sem COLETA_PRODUCAO; fonte simulada, ORM em memória)
python production_collect_test.py

# Run estimador de cap hit (C3 fatia 2, MAN-C3-F2B — 25 testes; método, cadeia, gatilho
# numérico, execuções congeladas, isolamento, endpoint, passo do sync; inclui a REFERÊNCIA LOCAL
# da medição F1B — 233/9/15/13 — que lê o PDF de 2025 e o CSV local e vira SKIP sem eles)
python cap_estimate_test.py

# Run modo de projeção do planejador (C3 fatia 3, MAN-C3-F2C + F2D + F2E — 39 testes; disponibilidade U1,
# GET/POST idênticos sem a flag, faixa pela composição única, corte/saída/chegada, contrato
# alterado (S1), limiar G2, textos aprovados, retenção R1, simulação pura, /league e /team;
# F2D: estimado ao lado do gatilho, casos sem número, rótulo e unidade, dica do 2º ano;
# F2E: unidade da tabela publicada — import idêntico, gatilho pela cadeia, decisão de cruzar,
# coluna, conversão em um lugar só com guarda AST)
python cap_projecao_test.py

# Estimador pela linha de comando (alternativa ao sync) / última execução (só leitura)
python tools/cap_estimate.py --db <abs>
python tools/cap_estimate.py --latest --db <abs> [--payload]

# Coleta pela linha de comando (alternativa ao sync) / estado da coleta (só leitura)
python tools/production_collect.py --db <abs> [--max-weeks 3]
python tools/production_collect.py --status --db <abs>

# Demais suítes do repo (MAN-C2-F2A, 11/12/2026: esta lista não as nomeava, e o UX30 rodou só
# 19 de 34). ⛔ O fechamento de sessão roda TODOS os `*_test.py` — 43 arquivos, 1246 testes:
#   for f in *_test.py; do python "$f"; done
python contract_year_correction_test.py   # OFF26-20-FIX: porta de correção de contract_year (20)
python espn_prov_badge_test.py            # UX26: badge PROV por jogador no projector (6)
python off26_32_fix_test.py               # runner OFF26-32 (40)
python off26_37_a_fix_test.py             # runner OFF26-37 grupo A (40)
python off26_37_b_fix_test.py             # runner OFF26-37 grupo B (40)
python off26_42_fix_test.py               # runner OFF26-42-FIX, reparo dos 5 contratos (31)
python pick_consumed_test.py              # OFF26-29: pick consumida some da leitura (13)
python picks_inventory_test.py            # UX22: inventário de picks sem ordem (5)
python planning_target_test.py            # season-alvo do planejador, regra do C2 fase 1 (12)
python roster_excess_test.py              # UX25: excesso de roster no card do Hub (9)
python confrontos_test.py                 # SEA26-3 fatia 1: núcleo da tela de confrontos (72)
python confrontos_tela_test.py            # SEA26-3 fatia 2: rota, leitura e página (49)
python loteria_ordem_test.py              # M23/M24: escolhas fixas pela regra vigente + pesos padrão;
                                          #   M26: salvamento manual da classificação bloqueado (25)
python sync_freeze_test.py                # OPS2: freeze administrativo do sync (6)
python sync_stub_season_test.py           # stub do sync lê a season canônica (6)
python trilha_fa_proj_test.py             # OFF26-20-CLOSE: fa_waiver + coluna PROJ (17)
python wv1_fix_coorte_test.py             # runner MAN-WV1-FIX-COORTE (23)
python wv1_fix_coorte_b_test.py           # runner MAN-WV1-FIX-COORTE-B (16)

# Seed users (after first deploy)
python seed_users.py --csv data/users.csv
python seed_users.py --email user@gmail.com --name "Name" --team-id 1 --admin
python seed_users.py --list
```

**Note on `seed_users.py` dual-seed behavior:** running the CLI imports `app.py`, which runs the full boot sequence (including auto-seed from `data/users.csv`) before the CLI flags are processed. If the target user is already in `users.csv`, the subsequent `--email` call fails with "já existe" (exit code 1) — expected. For production, edit `data/users.csv` + commit; next deploy auto-seeds on startup. The CLI is dev convenience for the local DB only.

## Architecture

### Core Principle: Salary Logic is Pure

`salary_engine.py` contains all salary/contract calculation logic with **zero DB dependencies** — pure functions only. This is the testable core. All ESPN values passed to the engine are **already adjusted** (raw × 1.2), as stored in `Player.espn_ref_value`. UI forms send raw values and multiply by 1.2 before passing to the engine.

### Data Authority Split

- **Sleeper API** is authoritative for: roster membership, player names/positions/NFL team, IR slots, traded picks
  - **IR é read-only no Manager** (IR-CLEANUP): `Player.is_on_ir` só é escrito pelo sync, a partir do array `reserve` de cada roster. Não existe toggle na UI — mudar IR se faz **no Sleeper**, e reflete aqui no sync seguinte
- **Local DB (`dynasty.db`)** is authoritative for: salaries, contract years, acquisition types, ESPN ref values
- **Sleeper sync never overwrites salary/contract data** — com UMA exceção canônica (OFF26-42):
  o **re-add** (add sem trade de jogador que já tinha contrato, detectado pelas **transações** do
  Sleeper desde 18/11/2026) passa pela régua vivo × morto e, no caso 3 (contrato morto),
  abre ano 1 novo **pela porta `record_acquisition`** (nunca escrita direta). Ver a subseção da
  régua abaixo.

#### Régua de contrato vivo × morto no sync (OFF26-42, 09/09/2026)

A régua canônica da liga (arco OFF26-37, archive): (1) leilão zera tudo; (2) add com contrato
**VIVO** (drop dentro da janela de waiver) mantém; (3) add com contrato **MORTO** abre ano 1.
O discriminante é o ESTADO do contrato, não o canal nem o time.

- **Decisão num helper ÚNICO:** `contract_regua.decide_readd` (núcleo puro; guarda AST na suíte).
  Janela = `settings.waiver_clear_days` da liga na API × 24h — ⛔ **nenhum literal de janela no
  código**. Timestamps: **`created` nos DOIS lados** (é o que reproduz o precedente arbitrado
  Jones×Goff; `status_updated` é processamento em lote e inverteria vereditos de prod).
- **Passo 8b do sync: detecção por TRANSAÇÃO, não por transição** (MAN-OFF26-42, 18/11/2026;
  liberado em prod em 19/11). O 8b roda em **todo** sync.
  - **Varredura:** COMPLETA das transações da season (legs 0–18, `status='complete'` obrigatório,
    trades excluídas). **Falha de API em qualquer leg = nenhum contrato muda**, e o SyncLog grava
    "Regua PULADA: <motivo>"; o sync seguinte decide.
  - **Candidatos:** todos os jogadores hoje em roster (passo 7). Para cada um, a cadeia de adds
    sem trade a partir do **corte `contract_regua.TX_FLOOR_DATE = "2026-09-09"`**. É uma virada
    única, não "por temporada"; o que é anterior ao corte foi tratado por outros caminhos.
    - Add em que o jogador nasce (add anterior ao `Player.created_at`) não entra: é a revisão do
      stub que cuida dele.
  - ⛔ **A detecção não depende de `is_dropped`.** Drop e add entre dois syncs (modo A) e 8b pulado
    (modo B) eram as duas portas abertas.
  - **Quais adds decidir:** `contract_regua.plan_chain` (puro). Contrato novo só no **último caso
    3** da cadeia pendente, e os ambíguos antes dele ficam superados. Depois dele, caso 2 vira
    evento de manter, e o 1º ambíguo vira pendência (e a cadeia para ali).
    - Uma pendência aberta só bloqueia quando nenhum caso 3 vem depois dela.
    - A decisão de cada add continua **só** em `decide_readd`, e a execução só em
      `_execute_decision`.
  - **Marcadores de "add já decidido"** (fonte: `_load_decision_markers`):
    - token `[ref:tx:<add>]` no `AuctionLog`;
    - marcador **`[regua:manter:tx:<id>]`** no início da nota do evento de manter. A frase legada
      "caso 2 da régua" também é lida, e as duas formas estão travadas por teste;
    - pendência ligada ao add;
    - **guarda (d):** existe aquisição registrada depois do drop que precede o add (protege o
      arremate do FA auction, cujo ref é `draft:`, de ser reescrito a $1).
    - ⛔ Uma ref `tx:` sozinha **não** marca nada, porque o rebuild F8 emite a mesma ref.
  - **Drop retroativo:** todo drop a partir do corte que antecede um add da cadeia ganha evento,
    com o time do roster que dropou. A deduplicação é por **(jogador, tipo, ref)**, sem
    `team_name`.
  - **ESPN:** o caso 3 restaura `(raw, adjusted, is_final)` do store depois da porta (armadilha 3
    do OFF26-39).
  - Sem drop na varredura = morto por dedução.
  - **Chave de liberação:** env **`REGUA_POR_TRANSACAO=1`** no Render (⛔ não fica no AppConfig,
    que é replicado ao Optimizer). Sem ela, só os re-adds observados viram candidatos. A retirada,
    que torna o comportamento padrão, é pendência do OFF26-42.
  - **Ensaio:** `tools/regua_sync_ensaio.py` (`--sync` numa cópia, recusando o banco vivo e o
    diretório dele; `--compare` backup × vivo, só leitura).
- **Transação de comissário NUNCA muda contrato no sync**: vira pendência em
  `ContractPendency` → fila `/admin/arbitragem` (molde M2, race guard 409), com veredito
  **sugerido** pela âncora do congelamento da lista de exclusão (OFF26-11; sem âncora → sem
  sugestão). Arbitragem é SEMPRE humana: real × manobra (comissário) / vivo × morto (sinais
  divergentes Δ×canal). Consequência executa só por `sync_sleeper.apply_regua_consequence`.
  Pendência aberta bloqueia **só o contrato daquele jogador**; badge no roster.
- **Timeline (OFF26-36):** as 3 portas gravam `PlayerHistory` ao vivo — rollover
  (`rollover:<season>`), drop do sync (FATO = data da transação na API + FASE derivada de
  `season_start_date` do `/state/nfl`; ⛔ `offseason_mode` não é fonte de fase) e
  `record_acquisition` (ref nunca-NULL: `event_ref` ou `acq:<id>`; `AuctionLog.entry_type`
  carrega o **canal real** para waiver/FA). Refs `tx:<id>` = formato do rebuild F8 (dedupe
  simétrico pela UNIQUE). Backfill retroativo dos 222 de 2026: `off26_36_backfill.py`
  (--check/--apply, backup obrigatório).

### App Startup Sequence (app.py)

Ordem real do boot (verificada contra o código — cada passo cita a âncora em `app.py`):

1. `load_dotenv()` → load `.env` (module top, line 4 — antes de `create_app()` rodar)
2. `create_app()` (linha 13) → Flask init; URI do SQLite vem da env **`DYNASTY_DB`** (fallback `BASE_DIR/dynasty.db`); `SECRET_KEY`; **ProxyFix só em produção** (`APP_ENV=production`); `db.init_app`
3. Registra o filtro Jinja **`utc_iso`** (M18 — fonte única do "marcar UTC" nos templates; linhas 30-31)
4. Dentro de `with app.app_context()` (linha 33), em ordem:
   1. `db.create_all()` → cria tabelas faltantes (linha 34)
   2. `_run_migrations()` → ALTER/CREATE para schema existente (incl. tabela `users`; 8 migrações idempotentes — linha 35)
   3. `_seed_app_config()` → semeia AppConfig default (linha 36)
   4. **Auto-seed users** → lê `data/users.csv` se existir, insere emails novos (pula existentes — linhas 37-57)
   5. `fresh_import = run_import()` → upsert de salary/contract de `data/dynasty_rosters_clean.csv`; **retorna flag** (linha 60). Em prod o CSV não está no git → skip com WARNING (`fresh_import` falsy)
   6. **CONDICIONAL — só `if fresh_import`** (linhas 61-82, tipicamente só no 1º boot/seed):
      - `run_sync()` → Sleeper API sync, atribui times (envolto em try/except — app sobe mesmo se a Sleeper cair)
      - `_backfill_player_history()` → **legacy**, e **só `if not f8_rebuilt`** (AppConfig); o F8 (rebuild canônico via chain do Sleeper) substituiu esse fluxo, então em DBs já migrados é pulado
5. Define 4 **context processors** (estado global de offseason, times da navbar, time do usuário logado `inject_user_team`/M17, badge de review — linhas 84-134)
6. `init_auth(app)` + registra `auth_bp` → Flask-Login + Google OAuth (linhas 137-139) — **perto do fim, depois dos context processors, não antes do sync**
7. Registra os blueprints (roster, salary, trades, picks, auction, admin, offseason, league, draft_import, cuts, late_drop, confrontos)
8. Error handlers 404/500 (linhas 163-173)
9. No nível do módulo: `app = create_app()` (linha 424); `app.run(host='localhost')` só sob `__main__` (dev)

**Nota de propagação (DOC1):** `run_sync` e `_backfill_player_history` **não** rodam em todo boot — só quando `run_import` semeia dados frescos. Não assumir "o sync roda no startup" ao diagnosticar dados stale em prod (onde o CSV ausente já zera o `fresh_import`).

### Route Blueprints (13)

| Blueprint | URL | Purpose |
|-----------|-----|---------|
| auth | `/login`, `/logout`, `/auth/callback` | Google OAuth authentication |
| roster | `/`, `/player/<id>`, `/api/player/search` | Team rosters, cap bar, página dedicada por jogador (M13; O2-B1: header com time NFL + idade, link p/ `/team/<id>`, card de depth chart via `nfl_context.py` — pool lido do cache F13 **sem rede no caminho de página**, degradação silenciosa p/ dado ausente), banner de cap estourado em offseason (M1), banner informativo de IR (OFF26-16 — leitura, não controle). **IR-CLEANUP: não há toggle de IR** — o Sleeper é autoridade sobre `is_on_ir` e o sync sobrescreve. **M10:** `/api/player/search` é o backend ÚNICO da busca (navbar desktop+mobile e autocomplete da calculadora), servido pelo componente `createPlayerSearch` de `base.html` — payload `to_search_dict()`, ordem prefixo-primeiro, curingas do LIKE escapados. **C2 troca (MAN-C2-F2C):** filtros OPCIONAIS `exclude_team_id` e `rostered_only=1` (tira dropados), usados só pelo planejador via `params` do `createPlayerSearch`; sem eles a resposta é idêntica à de antes (teste). **M21-A:** FAs da liga (dropados) ENTRAM no resultado com badge "FA" no lugar da franquia, rosterado antes de FA no desempate; perfil de dropado sem botão de trade, salário rotulado "Último salário (histórico)" e tag IR suprimida (`is_on_ir` stale — sync intocado) |
| salary | `/salary`, `/salary_history`, `/cap_projector` | **L3: `compose_budget` (fonte única da composição "salário-base → roster sintético → `draft_budget`") vive aqui** — era inline no POST `/budget`; hoje serve também `/league` e `/team/<id>`. Salary calculator **com autocomplete de jogador (M10 — preenche ESPN/ano/aquisição; ⛔ o campo ESPN é RAW e o banco é ajustado: o autofill divide por 1.2, e o valor do ano 1 NÃO é preenchido)**, cap projector, salary history com timeline clicável. **DP1/DP2/DP3:** board de planejamento de rookie draft no cap_projector — lista a **classe entrante capturada** (`RookieEspnValue.in_class=True`, snapshot da captura admin DP3, menos já-rosterados; valorados ESPN no topo, massa a $1 atrás de busca/filtro) via `/api/cap_projector/rookies`; cenário keep/corte + rookies num único POST ao `/budget` canônico (DP2 — o antigo `/simulate` foi removido), projeção pura sem escrever contrato. **A página se chama "Planejador de elenco"** (C2 fatia 1: título, `<title>`, navbar desktop e mobile, card do import ESPN; ⛔ as URLs `/cap_projector*` não mudam). **C2 fase 1, fotografia do cap (MAN-C2-F2B, 14/12/2026, ✅ smoke em prod 14/12):** a **temporada-alvo** é `models.planning_target_season()` (fonte única; consumidores só no planejador) — **pelo FATO:** existe import ESPN de `current+1` (provisório ou final, leitura estrita `latest_espn_import`) → `current+1`, modo projetado; senão → `current`, modo corrente (salários gravados, base D9). ⛔ Não lê `rollover_done`/`auction_done` nem evidência de leilão (a regra do UX23 e `AUCTION_EVIDENCE_MIN` saíram); reinicia sozinha porque o rollover avança `current_season`. **O horizonte saiu da tela e das respostas:** o GET não traz `horizon`/`horizon_meta` e o `/budget` ignora `horizon: true` (sem `horizon_totals`); o GET devolve por jogador `last_year` (sinal de renovação do motor por um horizonte **interno** de uma temporada) e `delta` = `next_salary − salary` calculado no servidor. Modo projetado: colunas "Sal `<alvo>`" (= `next_salary`, o mesmo valor que a barra soma) e Δ; modo corrente: só o salário gravado, texto neutro, **sem banner de ESPN**. Board de rookies sem classe capturada para o alvo → uma linha neutra (`#rookie-empty`), sem instrução de admin. **`contract_horizon.py` (núcleo puro) fica testado para a fase 2:** cadeia de `apply_season_rollover`, vencimento pelo sinal de renovação, piso com ESPN zero, régua única; `latest_espn_import_any_season()` fica **sem consumidor** até a fase 2 (⛔ a leitura por season é estrita e season nula falha fechada nela e no gate `espn_final_import` — MAN-C2-F2A-FIX). ⛔ Nenhuma conta de salário/contrato no cliente (guarda em `contract_horizon_test.py`; ordenar por valor é liberado). ⚠️ Nos casos do [[F16]] (ano 4 sem ESPN) a coluna e a barra repetem o salário enquanto o rollover renovaria a $1 — alcance zero hoje. **C2 fase 1, simulação de troca (MAN-C2-F2C, 14/12/2026, ✅ smoke em prod 14/12):** o `/budget` aceita `incoming_ids` (jogadores de outros times, com o contrato gravado) e `out_ids` ("sai na troca", distinto do corte), valida e recusa com 400 e motivo por id (repetido, inexistente, dropado, do próprio time, saída alheia), e devolve `incoming` (linhas pelo helper único `_player_row`, o mesmo do GET), `out_ids` e `trade_links` (um `/trades?team_a=&team_b=` por time de origem; os jogadores no link ficam para o UX15, feito: o link leva quem chega e, com uma única origem, quem sai; com mais de uma, `trade_links_nota`). **UX15 (✅ smoke em prod 14/12):** os avisos da barra vêm montados do servidor (`avisos`, via `_budget_avisos`: budget só com vaga, "Folha" × "Projeção"; motor intocado) e "Budget Draft Bruto" saiu da barra. A barra recalcula só o time exibido, pelo `compose_budget` de sempre; IR que chega conta como IR. ⛔ Simulação pura: nada é escrito (teste com listener de flush). **[[C2]] e [[C3]] ✅ encerrados 15/12/2026 (MAN-C3-CLOSE; seções no archive; desdobramentos pendentes: [[C4]] aviso de troca de time, [[C5]] erro contra as tabelas de 2027, [[C6]] nova medição da P3, [[C7]] renovação na projeção).** **C3 fatia 3, modo de projeção (MAN-C3-F2C, 14/12/2026, ✅ smoke em prod 14/12):** seletor "Fotografia `<corrente>` \| Projeção `<corrente+1>` (estimativa)" **só** quando `cap_projection.context()` existe (alvo = corrente, execução do estimador com base na corrente e versão de método atual, ≥ 13 semanas — U1; sem isso a tela é a de sempre). GET `?projecao=1` acrescenta `projecao` e `proj` por jogador; POST com `projecao: true` devolve `faixa` (piso × estimativa, os dois por `compose_budget(base=...)`, a mesma composição) — sem a flag, GET e POST idênticos (teste). Lê a **última execução gravada** casando por `player_id`; contrato alterado depois dela conta o piso nos dois extremos ("SEM ESTIMATIVA"). Textos prontos no servidor ("sobe se ESPN ≥ $X", "sem alta possível", "$1 → $21 (est.)", "2º ANO EM <ano>", "POUCOS JOGOS · n de N"); **MAN-C3-F2D (✅ smoke em prod 15/12):** a célula do gatilho mostra o estimado ao lado (`gatilho_celula`: "est. $21 · sobe se ≥ $26", arredondado para baixo só na exibição; "fora do ranking: N jogos (mínimo 4)", "fora do ranking: sem pontos", "abaixo da tabela"; espaços inseparáveis dentro das partes), a coluna de referência vira `rotulo_espn` e a nota ganha a unidade — só na projeção; **MAN-C3-F2E (✅ smoke em prod 15/12; decisão do owner 15/12):** coluna "ESPN <corrente> (tabela)" (`proj.espn_texto`), estimado e gatilho na **unidade da tabela publicada** pela ESPN, comparáveis direto com o PDF — publicado guardado (store da corrente / `est_raw_slot` da execução) ou, sem ele, recuperado pela conversão do import (maior publicado cuja conversão não passa do ajustado; ajustado 1 → 1); gatilho = menor publicado cuja conversão chega ao gatilho ajustado gravado; colocação listada sem valor = "est. $0". ⛔ Conversão só por `espn_pdf_parser.publicado_para_ajustado` (guarda AST); a dica do 2º ano traz o fato medido da F1D/F1E; nenhum número muda; rookies fora na projeção (board oculto, estado guardado). ⛔ `compose_budget(base=...)` nunca é passado por `/league` ou `/team` (teste) |
| trades | `/trades`, `/trades/proposta/<uuid>` | Trade simulador puro (T1), preview com dynasty + redraft delta-pointing bars (T2/T3), descrição "de/para" 2-colunas, query params pré-seleção (M14), propostas compartilháveis. **UX15 (✅ smoke em prod 14/12):** `player_a`/`player_b` repetíveis pré-marcam jogadores, validados no servidor pelo molde das picks (M9-FIX: existe, não dropado, do time do lado — senão ignorado em silêncio); usados pelo link do planejador e pelo botão do perfil; sem eles a tela é a de antes |
| picks | `/picks`, `/picks/lottery/<season>` | Grid navegável de picks (M9), auditoria pública do lottery (M8), legenda de odds audit-first — pesos do audit canônico, senão config (M15/M15-FIX), projeção do draft: R1 = lottery, R2/R3 = standings invertido (M16) |
| auction | `/auction` | FA auction & rookie draft registration |
| admin | `/admin`, `/admin/users`, `/admin/review`, `/admin/keeper_audit`, `/admin/arbitragem`, `/api/admin/production_status` (C3 fatia 1) e `/api/admin/cap_estimate` (C3 fatia 2) — só leitura, sem botão | Sleeper sync, ESPN import, season rollover, user↔team management (M12), trade backfill (S1), PlayerHistory canonical rebuild (F8), dynasty values refresh (T2), revisão admin auditável Cat A/B (M2), **auditoria de keepers pré-leilão (OFF26-4 — read-only, ver `keeper_audit.py`)**, **fila de arbitragem de contrato (OFF26-42 — comissário real×manobra e sinais divergentes vivo×morto; molde M2 c/ race guard 409; veredito sugerido nunca se aplica sozinho)** |
| offseason | `/offseason` | 7-step offseason workflow com lottery auditável (M8), 6 seeds via fonte única (M15), editor de pesos reativo com render single-source JS (M15-FIX) |
| draft_import | `/draft_import` | OFF26-3: importa drafts via API read-only — **rookie linear (roda na liga REAL)** / **FA auction (roda na liga fantasma permanente)**; preview→confirm, match por sleeper_player_id, idempotente, escreve só via `record_acquisition`. **OFF26-11 ⚠️ (modo auction SÓ):** a keeper sheet **congelada** é **lista de exclusão** — keeper do mesmo time do pick não é ingerido; keeper de **outro** time, pick sem id e roster não mapeado viram **pendência que bloqueia a confirmação**; sheet ausente/provisória/não-congelada **bloqueia o import** (⛔ nunca degradar para "ingerir tudo"). Congelamento: `POST /api/draft_import/exclusion/freeze` (ver `keeper_exclusion.py`). **Modo linear intocado.** Jogador dropado e recomprado resolve-se por *"Reativar (ano 1)"* — nunca "criar novo" |
| late_drop | `/late_drop` | **OFF26-10: a URNA do late drop (22/08) — única porta de declaração do Manager em 2026.** Um bilhete por time (um jogador do próprio roster **ou** passo), lista de **escolha única**; janela por **horário do admin** (`late_drop_opens_at`/`closes_at`); lock + hash + revelação simultânea reusando `compute_cut_snapshot_hash`; hierarquia owner > admin (recusa seca 409). **Sigilo: o selado é QUEM e O QUÊ** — a contagem agregada "N/12 depositaram" é pública e conta **drop e passo indistintamente** (nem inclinação vaza); `/api/late_drop/state` devolve **números, não times**. ⛔ **Bloqueio mútuo com o rollover** (bilhete é escopado por `current_season`): rollover recusado com urna viva e não revelada; agendamento recusado com `rollover_done` pendente — escape pelo banner de ensaio. A revelação produz a **lista de drops a executar**; ⛔ **a execução é MANUAL no Sleeper**. Flag admin "bloquear rookie de 1ª rodada" nasce **OFF**. ⛔ Nenhum `window.confirm()` no caminho de declaração (`confirmarInline`) |
| cuts | `/cuts`, `/cuts/keeper_sheet` | OFF26-1: mecanismo da janela selada — lock/revelação simultânea admin-manual com snapshot auditável molde M8 (`CutWindowAudit`), hash verificável, write-by-team do admin com **hierarquia owner > admin** (recusa seca 409), gate de abertura = `needs_review` zerado (D3). **⚠️ A PORTA DE DECLARAÇÃO DO OWNER FOI APOSENTADA (MAN-OFF26-1-ETAPA2, 07/08/2026):** os cortes de 20/08 acontecem **direto no Sleeper** e o Manager só fotografa por sync; a tela não renderiza mais roster/checkbox/botão de declarar — sobra a explicação do fluxo e, para admin, o **motor rotulado "legado"**. As **rotas** de declaração seguem vivas de propósito (são o mecanismo que a urna do OFF26-10 reusa e a rede de regressão da hierarquia). ⛔ **A urna não pode reusar a flag `cuts_window_open`** — reabriria a porta antiga. **OFF26-2 (origem reescrita em 07/08, U7 do OFF26-10): a keeper sheet nasce do SYNC** — `keepers = roster vivo`, sem gate de snapshot; **provisória × definitiva pelo carimbo do sync** (definitiva = sync POSTERIOR à revelação da urna); coluna **IR** na tabela e no CSV (OFF26-15); **@admin_required** (artefato de transcrição/auditoria, não consulta de owner). A chave `revealed` do payload permanece por ser o contrato que o núcleo puro do OFF26-4 lê |
| league | `/league`, `/team/<id>` | League Hub (L1): grid de 12 times com cap/picks/dynasty/record + detalhe por time (roster, picks, cap breakdown). **L3 + L3-FIX:** o card é **ferramenta de planejamento da auction**, em 3 zonas — (1) bloco de destaque com **bid máximo projetado `<ano>`** (maior número), **cap projetado** e **slots livres**; (2) linha discreta **"Atual: cap · bid"**; (3) rodapé picks/record/dynasty. Pós-rollover o gate fecha e **as grandezas correntes assumem o mesmo bloco** (macro Jinja `bloco_destaque`, dois usos — nenhuma condicional além do gate). Todo projetado vem de `routes.salary.compose_budget` (**zero query nova**: opera sobre os players já carregados); `slots` = `empty_spots` do mesmo `draft_budget` do bid. PROV nas **duas** grandezas projetadas (é o que explica os pares coincidentes sob ESPN provisória); over-cap projetado destacado. Gate = `_projection_open()`/`rollover_done` — pós-rollover a projeção significaria season+2; ⚠️ **nada regrava a flag para `"false"`**, a reabertura no ciclo seguinte é o item **L4**. `/team/<id>`: "Cap atual"/"Resto atual" × "Cap proj. `<ano>`"/"Resto proj.". ⛔ **O Bid Máximo ATUAL não muda de base** (corrente = o mesmo número da keeper sheet e o oficial da auction); o projetado é campo separado |
| confrontos | `/confrontos` | **SEA26-3 (fatia 2, MAN-SEA26-3-F2B):** tela de confrontos para o podcast, para qualquer logado, no modelo do box score da ESPN (faixa da semana com principal antes da consolação e folgas pelo nome, tabela espelhada por slot, reservas, carimbo, "Atualizar"). **Exceção declarada: página que faz rede ao abrir** — lê o Sleeper ao vivo por `confrontos_leitura.py` (ponto único da tela: reusa `sync_sleeper.BASE_URL` e `models.LEAGUE_ID`, cache por URL de 120 s/900 s, limite de tempo por chamada, leitura anterior com aviso). Núcleo puro em `confrontos.py` (pontuação só por `league_scoring`; dono único da classificação de chave, da elegibilidade de vaga `ELEGIVEIS_POR_VAGA` e da escolha real × projeção `numero_comparado`). **Ajuste do owner (16/12):** cabeçalho com o real em destaque e o projetado embaixo; reservas que superam um titular elegível destacados por `titular_superado` (zero × zero não conta, confirmado). **AJUSTE2:** banco ordenado por `ordenar_reservas` (posição QB→DEF, depois maior número); linhas alternadas só no CSS. **AJUSTE3:** BYE só com evidência positiva (`times_com_jogo`) e IR pelo status de lesão (`ausencia`; IR prevalece), rótulo no lugar dos números; titular ausente = vaga vazia para o banco. **AJUSTE5:** filete na cor da posição do reserva e texto na do titular citado (`posicao_titular` do núcleo; mapa só no CSS, pelas `--pos-color-*`). Só leitura: nada em banco; o sync não depende dela. ⛔ Falha do Sleeper vira aviso, nunca 500 |

### Models (models.py)

29 SQLAlchemy models (24 medidos no `models.py` em 21/09/2026 + 4 da produção semanal do C3, MAN-C3-F2A: `ScoringRules`, `PlayerWeekProduction`, `ProductionWeekStatus`, `ProductionCollectLog` + 1 do estimador, MAN-C3-F2B: `CapEstimateRun`). Key ones: **User** (email, team_id, is_admin), Team, Player, SalaryHistory, Pick, AuctionLog, Trade, ESPNValue, AppConfig (key-value global state), SeasonStandings, DraftLotteryResult, PlayerHistory, **TradeProposal** (T1 — UUID + assets JSON + TTL 7d), **LotteryAudit** (M8 — seed + weights_json + pool_json + result_hash + is_canonical + previous_audit_id), **F8PlayerBackup** (rollback do F8a), **RookieEspnValue** (E2/DP3 — valor ESPN de entrante não-Player + `in_class` = membership da classe entrante, ver seção própria), **EspnValueStore** (E4-c — store canônico de valor ESPN por `(sleeper_id, season)`), **CutDeclaration** (OFF26-1 — declaração privada/editável de cortes por `(season, team_id)`, `cut_ids_json`; keepers = complemento), **CutWindowAudit** (OFF26-1 — snapshot canônico molde M8: `declarations_json` + `is_canonical` + `previous_audit_id` + `reason` + `result_hash`), **LateDropDeclaration** (OFF26-10 — o bilhete da urna: `player_id` nullable, onde `None` + `declared` = passo explícito e ausência de row = silêncio; 1 por `(season, team_id)`), **LateDropAudit** (OFF26-10 — snapshot da urna, mesmo molde M8 e **mesmo `compute_cut_snapshot_hash`**), **ContractPendency** (OFF26-42 — pendência de contrato do sync, tabela `contract_pendencies`; alimenta a fila `/admin/arbitragem`).

### Salary Cap Rules

- **Cap:** $200 | **Roster max:** 22 | **Min salary:** $1 | **Contract:** 4 years
- **Year 1:** auction_draft = bid amount; rookie_draft = floor(ESPN×1.2); waiver/FA = $1 (F6: "keeper" foi removido do vocabulário canônico)
- **Year 2+ (VALORIZAÇÃO):** MAX(prev_salary, floor(0.5 × ESPN_adjusted)), min $1
- **Waiver/FA Year 2 exception:** floor(0.80 × ESPN_adjusted), min $1
- **Renewal (after Year 4):** new 4-year contract, Year 1 = floor(ESPN_adjusted), min $1
- **Draft budget:** $200 − Σ(keeper salaries), minimum $1 per empty slot

#### Régua única de folha — o IR conta no cap, sempre (OFF26-16)

**Decisão do owner (04/08/2026), explícita e final: jogador no IR conta no cap hit como qualquer
outro.** Existe **UMA** folha salarial — todos os jogadores do elenco, ativos e IR — e ela é a mesma
em toda tela, todo cálculo e todo contexto.

- **Fonte única:** `salary_engine.roster_salary(players)` — soma tudo, filtra só `is_dropped`.
  Pura, sem DB, testável (`cap_regua_test.py`).
- **Entrada ORM:** `Team.total_salary()` (delega ao helper) e `Team.cap_remaining()`.
  `to_dict()` expõe `salary_total`.
- É a mesma regra que `salary_engine.draft_budget` sempre aplicou — e que a keeper sheet (OFF26-2)
  e a auditoria (OFF26-4) já consumiam. **Agora as telas usam a mesma.**

⛔ **Não recriar uma soma que filtre `is_on_ir` para fins de folha.** Havia **seis** definições da
régua sem IR (`Team.active_salary()` + 5 somas inline em `roster.py`, `league.py` ×2, `admin.py` ×2)
e a F2 do OFF26-14 chegou a **rotulá-las na tela** ("cap ativo" × "folha total") antes da decisão do
owner tornar o número sem IR **sem significado**. `cap_regua_test.TestSemReplicaDeFolha` falha se a
réplica voltar ou se `active_salary` ressuscitar.

`is_on_ir` segue existindo para **composição de elenco** (contagem, lista de quem está no IR,
`MAX_IR = 2` no `toggle_ir`) — nunca para folha. O regulamento é explícito sobre **contagem** (item
1.3 — os 2 IR não entram no total de 22) e **silencioso sobre salário de IR no cap**; quem decidiu
foi o owner.

### Offseason Workflow (7 steps)

1. Close Season → import standings from Sleeper (pós-temporada; casa pelo id do dono). **M26 (16/12/2026): o preenchimento manual está DESATIVADO** — o passo 1 mostra um aviso e `POST /api/offseason/save_standings` recusa com 409 (`blocked_by="classificacao_manual_desativada"`), sem gravar. Volta com a correção completa do M26 + caminho próprio do M22 (intertemporada); não há flag
2. Lock Draft Order → weighted lottery for picks 1-6 (7th-12th place; M15: 7º com 1 bolinha; **M24: padrão 24/12/6/3/2/1, 48 bolinhas**, fonte única `DEFAULT_LOTTERY_WEIGHTS`, editável por execução). Fixos 7-12 pela **regra vigente (M23, owner 16/12/2026)**: campeão 12, vice 11, os outros quatro times de playoff 7-10 pela temporada regular, do pior para o melhor (`_build_fixed_picks`). Sem campeão e vice a ordem fixa é **provisória** (temporada regular, pior → melhor; `provisional` nas fixas, projeção não travada) e o sorteio oficial recusa com 409 (`blocked_by="ordem_fixa_provisoria"`). O sorteio define só o R1; R2/R3 seguem standings invertido (M16)
3. Update ESPN Values → bulk PDF import + player matching. **Inclui a captura da classe entrante
   (DP3):** botão na tela do import ESPN → `POST /api/admin/capture_rookie_class` materializa a
   membership da classe (`RookieEspnValue.in_class`) que o board do cap_projector lê;
   re-executável/idempotente. A contagem varia com o calendário NFL (~288 com rosters de 90 em
   julho; ~150 pós-corte de agosto) — comportamento esperado; recapturar após o corte se o board
   seguir em uso
4. Season Rollover → apply salary rules, increment contract years.
   **OFF26-25 (poka-yoke):** o passo 4 exige **DUPLA condição** — a flag manual
   `espn_values_updated` (passo 3, confirmação humana) **E** a mecânica: o import ESPN
   **mais recente** da season alvo (`current+1`, derivada) com `status='final'`. Fonte
   única em `models.espn_final_import` — ⛔ **não recriar a consulta inline** (era réplica
   em 2 sítios da `/league`; hoje 5 consumidores leem o helper). Recusa **dura**, sem
   `force` (409 `blocked_by="espn_nao_definitiva"`, citando status e data do que
   encontrou); o **once-only vem antes** na ordem das checagens. O preview do `/admin`
   exibe a tabela candidata. ⚠️ **Limite declarado:** prova o EVENTO (import da season),
   não o ESTADO da coluna — `set_espn_value` materializa `espn_ref_value` em qualquer
   import, inclusive de outra season
5-7. Informational: rookie draft, keepers/cuts, FA auction (manual via /auction).
   **OFF26-23 (poka-yoke):** a ordem rollover → import do draft é INVARIANTE DE CÓDIGO —
   o importador linear recusa classe de season futura (`rollover_order_gate`), o passo 5
   recusa sem import registrado (409 + `force` explícito; o clear zeraria os salários do
   próprio import) e `clear_rookie_espn_store` faz backup automático pré-delete
   (`rookie_espn_backup_*.json` em `dirname(DYNASTY_DB)`; `restore_rookie_espn_backup`
   reidrata pela porta única)

### Authentication & Permissions

- **Google OAuth** via `authlib` + `flask-login` (blueprint `routes/auth.py`)
- **User model**: email → team_id + is_admin. Auto-seeded from `data/users.csv` on startup (skip existing). Also available via CLI: `seed_users.py`
- **`@login_required`**: all routes except `/login`, `/logout`, `/auth/callback`
- **`@admin_required`**: POST/PATCH/DELETE that alter calculated data or are irreversible
- **Exception**: `POST /api/admin/sync` uses `@login_required` only (reflexive, never overwrites salary/contract data)
- **Unauthorized handler**: `/api/*` routes return 401/403 JSON; page routes redirect to `/login`
- **WSGI**: `wsgi.py` as entry point for PythonAnywhere; `ProxyFix` for reverse proxy headers (production only)
- **Local dev**: `app.run(host='localhost')` — matches Google OAuth redirect URI `http://localhost:5000/auth/callback`
- **Environment**: `.env` with `SECRET_KEY`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `APP_ENV`

### External Integrations

- **Sleeper API** (`sync_sleeper.py`): rosters, team info, winners bracket, previous league, **trades via `/transactions/{leg}`** (S1 — `_sync_trades(league_id)`, idempotente via `sleeper_transaction_id`, trata N-way como placeholder row). Player DB cached ~semanal (~15MB `.sleeper_players_cache.json`). **F13:** o cache vive em `dirname(DYNASTY_DB)` (volume persistente `/data` no Render — padrão E1), **fora do git** (gitignore + untracked); validade por carimbo `fetched_at` **dentro** do arquivo (não mtime do FS — imune ao mtime renovado por deploy). Formato antigo/sem carimbo/vencido → re-baixa. Startup sync wrapped in try/except for graceful degradation.
- **ESPN PDF** (`espn_pdf_parser.py`): parse draft value sheets, match to DB players with 3-tier matching (exact → case-insensitive → normalized). **A conversão publicado → ajustado do import é `publicado_para_ajustado`** (`max(1, int(bruto × 1,2))`, bruto 0 → 1; MAN-C3-F2E: extraída do `_make_entry` sem mudar a regra, para quem precisa exibir na unidade publicada — ⛔ não recriá-la; os imports em lote JSON/CSV de `routes/admin.py` e `routes/salary.py` seguem gravando `bruto × 1,2` sem arredondar, convenção conhecida desde a F1 do C3). Import (E1): **upload manual do PDF** (preferido) ou download por URL com **degradação graciosa** (guarda magic-bytes `%PDF` + try/except → flash, nunca 500; a ESPN bloqueia o download do IP do Render). Estado de review gravado em `dirname(DYNASTY_DB)` (FS gravável), não na raiz do app
- **Google OAuth**: OpenID Connect via Google's well-known endpoint

### Player Name Matching (player_lookup.py)

Strict full-name matching to prevent the "3 Browns" bug. Never falls back to partial/substring matching. Three tiers: exact → case-insensitive → normalized (strips accents, suffixes, punctuation).

⛔ **A busca do M10 (`/api/player/search`) não é um caminho de resolução** e não usa este módulo: o `ilike` substring de lá produz **sugestão exibida** (com posição + time NFL + franquia para desambiguar homônimos), e quem resolve é o clique do usuário — o destino sai do `id` da linha, nunca do nome. As duas coisas coexistem de propósito: reconciliação de import é estrita; autocomplete é permissivo **e não decide**.

### Produção semanal dos jogadores — C3 fatia 1 (MAN-C3-F2A, 14/12/2026) ✅ verificada em prod

Insumo do engine de previsão do [[C3]] (fatias 2 e 3). Hoje nenhuma tela o consome.

- **Fonte:** `GET /v1/stats/nfl/regular/<season>/<week>` do Sleeper, sem documentação pública,
  chaveada por `sleeper_id` (DEF = sigla do time).
- **Pontuação da liga:** `league_scoring.py` é o **único** lugar que lê o `scoring_settings` do
  objeto da liga e que pontua (`score` = soma de peso × valor; as regras são lineares).
  ⛔ Não escrever pesos em outro lugar (guarda na suíte).
- **Coleta:** `production_collect.collect`.
  - A semana é atômica: entra inteira ou não entra.
  - Só semanas encerradas: `last_scored_leg` da liga, ou as 18 quando a temporada da NFL acabou.
  - Lote de 3 semanas novas por execução, mais a reconsulta das 2 últimas encerradas.
  - Limiares: mínimo de 400 ativos; recusa abaixo de 90% da versão gravada.
  - Regra nova → repontua as semanas gravadas.
  - Execução sem mudança não grava nada, e falha vira linha no `production_collect_log`, nunca
    exceção.
- **Disparo:** passo `_production_step` ao fim do `run_sync`, **só com a env
  `COLETA_PRODUCAO=1`** (⛔ não no AppConfig). O resultado fica fora do retorno e do SyncLog, e o
  freeze do OPS2 o cobre. O CLI `tools/production_collect.py` é a alternativa.
- **Conferência:** `GET /api/admin/production_status` (admin, só banco, sem rede).
- ⛔ **Isolamento:** nada desse fluxo escreve em `players.espn_ref_value`, `espn_value_store`,
  `espn_import_log` ou `app_config`. Há listener de flush e guarda AST na suíte.

**Declaração para os projetos que leem o `dynasty.db` (Optimizer, Predictor):**
- **Tabelas novas, aditivas:**
  - `scoring_rules`: retrato das regras por hash;
  - `player_week_production`: (season, week, sleeper_player_id) único, com position, points,
    games e stats_json; sem FK para `players`, cobre a NFL inteira nas 6 posições;
  - `production_week_status`: uma linha por semana completa, com revisão e hash;
  - `production_collect_log`.
- **Semântica:** produção pela pontuação **da liga**, da fonte Sleeper. Não é a mesma origem do
  `season_ppr`/`fantasy_points` do Optimizer, que vêm do PFF.
- **Efeito no Optimizer:** o contrato do Optimizer (`dynasty_contract.py`) não as exige, e a
  réplica cresce cerca de 1,5–2 MB por temporada coletada.

### Estimador de cap hit — C3 fatia 2 (MAN-C3-F2B, 14/12/2026) ✅ verificada em prod

Estima o valor ESPN ajustado do ano seguinte e, daí, o cap hit de cada contrato em elenco.
O consumidor é o modo de projeção do planejador (fatia 3, `cap_projection.py`, só leitura da
última execução — ver a linha `salary` da tabela de blueprints).

- **Núcleo puro `cap_estimator.py`:** é a definição **única** de ranking por posição e de
  colocação → valor.
  - Produção por jogo, só quem tem ≥ 4 jogos; desempate por `sleeper_id`.
  - Valor = ajustado da colocação na curva; o bruto vai só como metadado.
  - O cap hit vem de `contract_horizon.player_horizon` → `apply_season_rollover`. ⛔ Nenhuma
    regra de salário nem conversão bruto → ajustado no módulo (guardas AST).
  - Gatilho numérico = o primeiro ajustado inteiro que a cadeia leva acima do piso (busca na
    função canônica, sem fórmula própria).
- **IO `cap_estimate.py`:**
  - curva = `espn_value_store` da temporada corrente + `players.espn_ref_value` de quem falta
    no store, só leitura;
  - disponível só com as semanas 1..N contínuas e N ≥ 13;
  - `years_exp` do pool em cache, sem rede.
- **Disparo:** ao fim do `_production_step` do sync, sob a mesma `COLETA_PRODUCAO=1`, com
  try/except próprio. O CLI `tools/cap_estimate.py` é a alternativa.
- **Conferência:** `GET /api/admin/cap_estimate` (admin, só banco, sem rede; `?payload=0`).
- **Retenção R1 (MAN-C3-F2C):** `cap_estimate.prune_runs`, na transação que grava uma execução
  nova, apaga as execuções da mesma temporada-base, do mesmo conjunto de semanas (`weeks_json`)
  e da mesma versão de método. Fica uma por conjunto de semanas — a mais recente.
- ⛔ **Isolamento:** a estimativa nunca escreve na coluna oficial, no store, no log de imports ou
  no `app_config`. Ela não satisfaz o gate de ESPN definitiva e não move a temporada-alvo do
  planejador (teste).

**Declaração para os projetos que leem o `dynasty.db`:** tabela nova e aditiva
**`cap_estimate_runs`**.
- Uma linha por execução, **imutável**; desde o MAN-C3-F2C, **uma por conjunto de semanas**
  (as substituídas são apagadas — retenção R1).
- `run_id` = sha256 dos insumos; colunas de temporada base e alvo, semanas, curva, contratos e
  versão do método; `summary_json` e `payload_json` (cerca de 150 KB por execução).
- **É estimativa, não valor ESPN.** ⛔ Não ler como `espn_ref_value` nem como tabela oficial.
- O contrato do Optimizer não a exige.

### Rookie ESPN value store (E2)

`RookieEspnValue` (models.py) é a **camada de dados** dos valores ESPN de rookies/entrantes
que ainda **não existem como Player** (caem em not_found/approximate no import ESPN, pois
entram só no rookie draft). Keyed por `sleeper_player_id` (resolvido contra o **pool global do
Sleeper** por nome+team, Brown-safe). **DP3 (31/07/2026):** a tabela também carrega a
**membership da classe entrante** (`in_class`), escrita SÓ pela captura admin
(`capture_rookie_class`, critério único `is_entering_class_member`: `years_exp==0` + skill +
`active`+`status='Active'`); `upsert_rookie_espn` é porta única com dois donos por campo
(import ESPN = valores; captura = membership; `None` = não tocar). Populado no confirm do
import ESPN (valores) + captura (membership); consumido pelo importador de draft (OFF26-3) —
que aplica `floor(ESPN×1.2)` via `year1_salary` ao criar o rookie — e pelo **board DP1/DP3**
(cap_projector: lê `in_class=True` menos rosterados; sem valor ESPN → $1 via `year1_salary`).
Transitório: `clear_rookie_espn_store()` no fim do rookie draft (esvazia o board — gate
preservado). Helpers: `upsert_rookie_espn` / `rookie_espn_adjusted` / `clear_rookie_espn_store`
/ `is_entering_class_member`.

### Acquisition (criação de contrato ano-1)

`models.record_acquisition(...)` é a **única porta canônica** de criação de contrato
de aquisição (Player upsert + SalaryHistory + AuctionLog atômicos; salário sempre via
`salary_engine.year1_salary`). Usado pelas **4 portas** do `/auction` (FA/rookie/bulk/excel)
e pelo importador OFF26-3. Idempotência por token `[ref:<event_ref>]` em `AuctionLog.notes`
via `acquisition_already_recorded()`. **Nenhuma porta escreve contrato inline** (F9, 16/06/2026:
`bulk_register` roteado pelo helper — última réplica inline fechada; ⚠️ aguardando smoke prod).
Não criar contrato fora desse helper.

### Keeper audit — gate de integridade do leilão (OFF26-4)

`keeper_audit.py` compara a **keeper sheet** (OFF26-2) com o **board da liga fantasma** lido ao
vivo pela API read-only, e devolve o relatório dos **12 times de uma vez**. **Não é conferência
de cap:** um keeper que não esteja designado no board é, para o Sleeper, **jogador disponível** —
qualquer owner pode arrematá-lo ao vivo. Mesma separação do `salary_engine`: **`audit(board,
sheet)` é puro** (sem DB, sem rede — é o que os testes exercem); `fetch_board`/`build_sheet`/
`run_audit` são a camada de IO. UI em `/admin/keeper_audit` (+ `/api/admin/keeper_audit`).

- **4 classes de divergência:** keeper ausente do board (**bloqueante** — é a exposição), salário
  divergente, keeper no time errado, jogador no board fora da sheet. **A classe "slot errado" não
  existe** (`pick_no`/`round` não indicam vaga; a atribuição é automática por posição) — há teste
  que falha se alguém a criar.
- **3 estados de time (estado ≠ divergência):** `ok`, `nao_populado` (coluna vazia — pode ser
  bloqueio legítimo pelo teto, OFF26-10), `sem_coluna` (owner não aceitou o convite). Coluna sem
  dono vai para um balde próprio (`orphan_columns`) — **não é divergência de time nenhum**.
- **Bloqueiam a abertura:** classe 1, time não populado, time sem coluna, coluna órfã e keeper sem
  `sleeper_player_id` (auditoria incompleta). **Zero divergências não libera.**
- **Parametrização (D1):** `AppConfig["phantom_league_id"]` — **só o `league_id`, que é estável**.
  O `draft_id` **muda a cada RESET DRAFT** e é **derivado a cada uso** (vem no próprio objeto da
  liga, 1 requisição). ⛔ **Nunca persistir `draft_id`** (constante, config, coluna ou cache).
- **Armadilhas medidas:** `player_id` de DEF é **sigla** (`"LAR"`) — nunca coagir a inteiro;
  `metadata.amount` é **string**; rodadas vêm do **draft** (`draft.settings.rounds`), não da liga.
- **Identidade:** jogador só por `sleeper_id`, time só por `sleeper_owner_id` — **nunca por nome**
  (`metadata.team_name` veio nulo em 8/8 dos owners da fantasma, e há dois Rafas entre eles).
- **Meta da liga é independente da sheet (F2-META):** o bloco com `draft_id` derivado, status,
  rodadas, designações e colunas com/sem dono é exibido **mesmo sob bloqueio por falta de sheet** —
  é a única prova de que **o ambiente onde o app roda alcança a API do Sleeper** (falhas de egress/
  DNS não aparecem em localhost) e a única forma de conferir que o `league_id` aponta para a liga
  certa antes de a sheet existir. Erro de leitura é **estado próprio do bloco**, nunca 500.
- **Fixtures:** `keeper_audit_fixtures.py` é **material de teste congelado — NÃO é a keeper sheet
  real** (essa nasce da revelação da janela de cortes e vive no banco). Nenhum caminho de produção
  o importa.
- **Estágio da sheet × autoridade do veredito (OFF26-22 ⚠️):** a auditoria **roda** sobre sheet
  PROVISÓRIA (a execução antecipada tem valor — divergências achadas cedo), mas o veredito
  **"ABERTURA LIBERADA" é impossível** nesse estado: sai `verdict="nao_qualificada"` com o motivo
  citando os dois carimbos (revelação da urna × último sync) e o que falta. **`gate_qualified`
  (bool) é o campo a ler**, não a string. Definitiva → comportamento idêntico ao de sempre;
  indisponível → bloqueio por falta de insumo. Tudo isso vive em `keeper_audit.qualify`, **fora**
  do núcleo puro.
- ⛔ **O carimbo NUNCA entra no núcleo:** `build_sheet` o entrega na chave `stage_meta` e
  `run_audit` a **remove** antes de chamar `audit()`. É o que mantém as fixtures congeladas válidas
  e os 34 testes sem edição. Teste espiona a chamada e falha se o carimbo vazar.
- ⛔ **Não recalcular "provisória × definitiva" aqui.** A regra (revelação da urna + sync posterior)
  é calculada **uma vez só**, em `routes/cuts._build_keeper_sheet`; todo o resto **consome**.

### Lista de exclusão do importador — a sheet CONGELADA (OFF26-11)

`keeper_exclusion.py` é o **discriminador único** de keeper × arremate no import do FA auction.
Mesma separação do `salary_engine`: **núcleo puro** (`build_index` / `classify_pick` /
`compute_exclusion_hash` — sem DB, sem rede) + IO. Regra única: **pick cujo jogador consta na lista
para o MESMO time do pick é keeper** — não ingerido, não gera contrato, não toca salário,
`contract_year` nem histórico.

- ⛔ **A lista é CONGELADA, não derivada ao vivo — é requisito de correção.** A keeper sheet nasce
  do **roster vivo** (U7), e depois do leilão cada owner adiciona seus arremates **na liga real**:
  um sync entre leilão e import faria o arremate aparecer como keeper e ele seria **excluído da
  ingestão** — o **dano invertido**. O snapshot (`AppConfig["keeper_exclusion_frozen"]`, com hash +
  `sync_timestamp` + `frozen_at`) é gravado por **ato explícito de admin** entre o sync final e o
  leilão. O que isso **não cobre**: congelar tarde (mitigação é operacional — runbook).
- **Fonte da lista:** os **dois** produtores já existentes — `keeper_audit.build_sheet` (keepers com
  `sleeper_player_id`) e `routes.cuts._build_keeper_sheet` (o selo `stage`). ⛔ Não criar uma
  terceira definição de "quem é keeper".
- **Bloqueios:** sheet indisponível · **PROVISÓRIA** · não congelada · congelada de outra season →
  import bloqueado, cada um com `exclusion_state` e mensagem própria. ⛔ **Nunca degradar para
  "ingerir tudo".** Congelar recusa sheet provisória e keeper sem `sleeper_player_id`.
- **Pendências que bloqueiam a confirmação e NÃO têm resolução** (`PENDING_KINDS`): keeper de
  **outro** time · pick sem `player_id` · roster não mapeado. Uma quarta classe seria arbitragem que
  o importador não tem autoridade para fazer — há teste que falha se alguém criá-la.
- ⛔ **`is_keeper` do Sleeper é registro, nunca insumo** (`false` em 24/24 designações; pós-draft
  **não observado**). Teste falha se a string aparecer no módulo.
- **Escopo:** **modo auction apenas.** O linear (rookie na liga real) é intocado.
- ⛔ **Sem reconciliação:** salário de keeper do board **não** é comparado com o Manager — isso é a
  auditoria OFF26-4, que roda **antes** do leilão, como gate (decisão A do owner, 06/08/2026).

### Audit Trails

Every action is logged: SalaryHistory (with `rule_applied` explanation), PlayerHistory (trades, corrections), SyncLog, Trade records, AuctionLog, ESPNImportLog.

## Gate visual (O7, 13/08/2026) — disparo MECÂNICO, não disciplina

**Se o diff da sessão tocar `static/*.css` ou `templates/*.html`, `python
tools/visual_probe/cli.py` roda ANTES do push e precisa sair com `exit 0`.** Achado novo
**bloqueia o fechamento** — mesmo peso do `backlog_audit.py`.

O disparo se decide pelo `git diff --name-only`, sem julgamento:

```bash
git diff --name-only | grep -qE '^(static/.*\.css|templates/.*\.html)$' && python tools/visual_probe/cli.py
```

⛔ **Não há mapa template→rota, de propósito:** o app tem **um único arquivo de CSS**, então
qualquer diff que o toque afeta **todas** as páginas — e a suíte inteira custa **~20s**, menos do
que manter (e errar) o mapa. Roda tudo.

- **Defeito conhecido não bloqueia:** `core.KNOWN_DEFECTS` registra dívida **já rastreada no
  backlog**. Achado que não casa uma entrada é regressão nova e derruba o gate; entrada que
  deixa de reproduzir é anunciada para sair do registro. **Hoje está vazio** — a única entrada
  (`UX16`) saiu com o fix da navbar, por indicação da própria sonda. ⛔ Entrada nova ali **exige
  item no backlog**.
- ⭐ **`--css` é o controle positivo** (mesma página, folha trocada): é o que prova que o
  instrumento enxerga o defeito antes de o verde valer. **Um detector que só sabe dizer "não"
  precisa de controle positivo** — no L3, um poller sem controle deu falso TIMEOUT de 10 min
  sobre deploy que já estava no ar.
- Não roda sem Playwright/Chromium: **aborta com `exit 2`, nunca "passa"**.
- **Cobertura (11/12/2026):** `/league`, `/team/<id>`, roster, `/picks` (HTML salvo em `file://`)
  e o **planejador de elenco** (`/cap_projector`, montado por `fetch`), medido num **servidor
  efêmero** sobre a mesma cópia do banco (`servidor: True` + seletor `espera` em `core.PAGES`;
  config sem `espera` é recusada; desde a fase 1 do C2 a espera é `#proj-cap-bar`). `/trades`
  segue fora. **C3 fatia 3:** o planejador **no modo de projeção** (`planejador_projecao`) entra
  com `preparo` (13 semanas sintéticas + o estimador real, **só na cópia temporária**, com recusa
  se o banco aberto não for ela) e `clique` no seletor depois de `antes`. **SEA26-3 fatia 2:**
  `/confrontos` entra com o preparo `confrontos_fixture`, que troca a leitura de rede pela fixture
  congelada (sem banco, sem rede).
- Detalhe de cobertura, larguras e limites: `tools/visual_probe/README.md`.

## Conventions

- UI and comments in Portuguese (PT-BR), code identifiers in English
- Positions: QB, RB, WR, TE, K, DEF
- IR slots: max 2 per team
- AppConfig stores global state flags (current_season, offseason_mode, offseason_step, etc.)
- Players added via Sleeper sync are marked `needs_review=True`
- K/DEF excluded from salary cap calculations in some contexts

## Project Structure

```
fantasy_manager/
  app.py, wsgi.py, models.py       # Core app
  salary_engine.py                  # Pure salary logic (no DB)
  keeper_audit.py                   # OFF26-4: auditoria pré-leilão (núcleo puro + IO read-only)
  keeper_audit_stage_test.py        # OFF26-22: camada de LEITURA — estágio × autoridade (25)
  keeper_exclusion.py               # OFF26-11: sheet CONGELADA = lista de exclusão do importador
  keeper_exclusion_test.py          # OFF26-11: discriminador keeper × arremate (36)
  contract_regua.py                 # OFF26-42: régua vivo × morto (decide_readd) + plan_chain,
                                    #   corte TX_FLOOR_DATE e marcador de manter (núcleo puro)
  off26_42_tx_test.py               # MAN-OFF26-42: re-add pelas transações no sync (29)
  tools/regua_sync_ensaio.py        # MAN-OFF26-42: ensaio do sync da régua em cópia + --compare
  nfl_context.py                    # O2 B1: idade + depth chart do POOL (núcleo puro + leitura
                                    #   do cache F13 SEM rede; página nunca baixa o pool)
  nfl_context_test.py               # O2 B1: núcleo puro do contexto NFL (19)
  confrontos.py                     # SEA26-3 fatia 1: núcleo puro da tela de confrontos
  confrontos_leitura.py             # SEA26-3 fatia 2: leitura única do Sleeper da tela (cache)
  confrontos_test.py                # SEA26-3: núcleo + fixture das semanas 14 e 15 (72)
  confrontos_tela_test.py           # SEA26-3 fatia 2: rota, leitura e página (49)
  loteria_ordem_test.py             # M23/M24: loteria e escolhas fixas — 24 cenários de 2026,
                                    #   reprodução de 2025 e do sorteio gravado, provisória;
                                    #   M26: classificação manual bloqueada (25)
  sea26_confrontos_fixtures_2026.json # SEA26-3: respostas do Sleeper congeladas (teste/sonda)
  player_search_test.py             # M10: busca de jogador — endpoint + guardas de identidade (37)
  trade_sim_test.py                 # C2 fase 1: simulação de troca no planejador (26)
  trades_preset_test.py             # UX15: jogadores pré-selecionados na tela de trades (10)
  cap_projector_scenario_test.py    # UX30: troca de time no projector começa de cenário limpo +
                                    #   board de rookies em dois estados + alternar o modo (9)
  contract_horizon.py               # C2: horizonte de contratos (núcleo puro; cadeia do rollover
                                    #   real, piso com ESPN zero, régua única) — fora da tela na
                                    #   fase 1, base da fase 2; só a marca de último ano é consumida
  league_scoring.py                 # C3 fatia 1: pontuação da liga — núcleo ÚNICO (lê o
                                    #   scoring_settings; pesos em nenhum outro lugar)
  production_collect.py             # C3 fatia 1: coleta da produção semanal (Sleeper stats)
  production_collect_test.py        # C3 fatia 1: coleta, falhas, isolamento, status, sync (31)
  production_fixtures_2025.json     # C3 fatia 1: estatísticas Sleeper dos 6 de referência (teste)
  cap_estimator.py                  # C3 fatia 2: núcleo puro do estimador (ranking e colocação →
                                    #   valor ÚNICOS; cap hit pela cadeia do contract_horizon)
  cap_estimate.py                   # C3 fatia 2: insumos do banco + execuções congeladas
  cap_estimate_test.py              # C3 fatia 2: método, cadeia, isolamento, referência local (25)
  cap_estimate_fixtures_2025.json   # C3 fatia 2: produção 2025 do Sleeper por jogador (teste)
  tools/cap_estimate.py             # C3 fatia 2: CLI alternativo + --latest (só leitura)
  cap_projection.py                 # C3 fatia 3: modo de projeção do planejador — leitura da
                                    #   última execução e textos prontos (sem regra de salário)
  cap_projecao_test.py              # C3 fatia 3: disponibilidade, faixa, textos, retenção,
                                    #   unidade da tabela publicada (39)
  tools/production_collect.py       # C3 fatia 1: CLI de recuperação + --status (só leitura)
  contract_horizon_test.py          # C2: núcleo puro, horizonte fora da resposta, isolamento,
                                    #   guarda de cliente (20)
  late_drop_test.py                 # OFF26-10: urna do late drop + keeper sheet via sync (64)
  poka_yoke_test.py                 # OFF26-23: gates da ordem rollover→import→passo 5 (15)
  template_js_test.py               # OFF26-23-FIX: JS inline de todo template parseia (3)
  espn_gate_test.py                 # OFF26-25: gate mecânico da tabela ESPN definitiva (38)
  phantom_board_test.py             # OFF26-24: núcleo do script de população do board (151)
  tools/phantom_board/              # OFF26-24: script standalone (Playwright; comando via DOM,
                                    #   verdade via API; guardas de nascença; ver README local)
  tools/backlog_audit.py            # O5: auditor poka-yoke do backlog ativo (stdlib, read-only;
                                    #   gate do checklist de fim de sessão — exit ≠ 0 aponta violações)
  tools/visual_probe/               # O7: sonda de validação visual (núcleo puro + driver Playwright;
                                    #   geometria + assinatura de anatomia; ⭐ `--css` = controle
                                    #   positivo; gate de CSS/template — ver README local)
  visual_probe_test.py              # O7: núcleo puro da sonda (34 testes, sem browser)
  janela_ensaio_test.py             # OFF26-1: runner do ensaio/reset da janela e da urna (22)
  ensaio_janela_selada.py           # OFF26-1/10: status · banner · reset (janela E urna)
  keeper_audit_fixtures.py          # material de TESTE congelado (NÃO é a keeper sheet real)
  cap_regua_test.py                 # OFF26-16: régua única de folha (IR conta) + guarda anti-réplica
  cap_projetado_test.py             # L3: cap projetado da /league e /team/<id> (27) —
                                    #   composição única + gate de fase + ⛔ Bid Máximo intocado
  import_csv.py                     # CSV → DB upsert (reads data/)
  sync_sleeper.py                   # Sleeper API sync
  seed_users.py                     # User seeding (reads data/)
  init_data.py                      # Copy dynasty.db seed to /data/ on Render
  startup_check.py                  # Verify DB exists before startup
  routes/                           # Flask blueprints
  templates/, static/               # UI
  dynasty.db                        # Seed DB (in git for Render deploy)
  Procfile, render.yaml             # Render deployment config
  data/                             # Data files (mostly not in git)
    users.csv                       # User seed (in git — auto-seed on startup)
    dynasty_rosters_clean.csv       # Salary source (not in git)
    *.csv                           # Stats brutos (not in git)
  manager_devplan.md                # Plano vivo + log de decisões
  manager_vision.md                 # Motivação e casos de uso
  improvements.md                   # Backlog ATIVO (🔲/⚠️) + Status Rápido completo
  improvements_archive.md           # Histórico de itens ✅ (detalhe movido verbatim — O3)
  improvements_sessions.md          # Cabeçalhos `Atualizado em` antigos (O3, 08/08) — changelog
  runbook_cowork_liga_fantasma.md   # OFF26-5: runbook operacional Cowork (montar/popular a liga fantasma na UI do Sleeper)
  runbook_urna_late_drop.md         # OFF26-10: smoke da urna + roteiro de 20, 22 e 24/08 (execução manual)
  runbook_ensaio_janela_selada.md   # OFF26-1: registro histórico do ensaio (fluxo principal mudou)
```

**Esquema de TRÊS arquivos do backlog (item O3, 11/06/2026; 3º arquivo em 08/08/2026 — Manager-only):**
`improvements.md` é o backlog **ativo** — cabeçalho + **Status Rápido completo** (todos os IDs,
inclusive ✅; é o namespace e a baseline de dedupe) + seções detalhadas **só de itens 🔲/⚠️**.
`improvements_archive.md` guarda as seções detalhadas dos itens **✅**, movidas **verbatim** (registro
de evidência para diagnoses futuras: incidente Brown, post-mortem T2-FIX, decisões M15…). **Diagnose
que precise do histórico de um item fechado deve ler o archive.** **Regra de migração (entra no
checklist de fim de sessão):** ao marcar um item ✅ (validado em prod), mover sua seção detalhada para
o archive no fechamento da sessão; **⚠️ nunca migra** (fica no ativo até ✅). **Gate O5 (13/08/2026 —
poka-yoke sobre disciplina):** `python tools/backlog_audit.py` valida o invariante estrutural do
ativo (nenhuma seção `###` ✅, toda seção com emoji de status, namespace seção × Status Rápido
fechado) e **deve retornar sucesso antes do commit de qualquer sessão que toque `improvements.md`**.
O auditor é read-only — aponta, não corrige.

**Leitura seletiva do backlog (O6, 13/08/2026 — economia de contexto):** o Status Rápido é o
índice; seções detalhadas se leem **sob demanda** (busca dirigida por ID/heading + offset), nunca
o arquivo inteiro. **Fora de trabalho na campanha da intertemporada, não carregar seções
OFF26-***. Para registrar item novo basta o Status Rápido + o ponto de inserção da seção.
Verificação estrutural do backlog é papel do `tools/backlog_audit.py` (custo zero de contexto),
não de leitura pelo Code.

`improvements_sessions.md` (08/08/2026) guarda as entradas `> Atualizado em:` antigas do cabeçalho.
**O ativo mantém só as 5 mais recentes** — o bloco havia chegado a **66 entradas / 114 KB = 22% do
arquivo**, duplicando o que o log de decisões do `manager_devplan.md` e o `git log` já registram.
**Regra (entra no mesmo checklist):** ao adicionar a entrada da sessão, empurrar a 6ª para o
`improvements_sessions.md` (verbatim, mais recente primeiro). ⛔ **Esse arquivo é changelog, não
backlog — não lê-lo em diagnose.**

## Version Control

Git initialized. Tag: `manager-v1.0` (hash `f2271ba`).
dynasty.db is the source of truth consumed by fantasy_optimizer and predictor.

## Deployment

### Render.com (primary)
- **URL:** https://dynasty-fantasy-manager.onrender.com
- **WSGI:** `wsgi.py` → calls `init_data()` (copies seed DB to `/data/`) then `create_app()`
- **Persistent disk:** mounted at `/data/`, holds `dynasty.db` in production
- **Env vars:** `APP_ENV=production`, `SECRET_KEY`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `DYNASTY_DB=/data/dynasty.db`
- **Seed DB:** `dynasty.db` is included in the repo. `init_data.py` copies it to `/data/` on first deploy only (never overwrites existing)
- **User seed:** `data/users.csv` is in git. Auto-seed on startup inserts new emails into `users` table
- `ProxyFix` enabled only when `APP_ENV=production`

#### Banco vivo de produção vs. seed — onde operar (confirmado 09/06/2026)

Há **dois** `dynasty.db` no servidor Render; operações em dados de prod (delete, backup,
auditoria) devem mirar o **vivo**, não o seed. A distinção é pela **env `DYNASTY_DB`**, não
pelo tamanho (as contagens podem coincidir por momento).

- **VIVO (produção):** `/data/dynasty.db` — disco persistente do Render. É o que o app usa
  em runtime: `render.yaml` define `DYNASTY_DB=/data/dynasty.db` e `app.py` lê
  `os.environ.get("DYNASTY_DB", ...)`. **Toda operação em dados de prod opera aqui.**
- **SEED (NÃO é produção):** `/opt/render/project/src/dynasty.db` — vem do git a cada deploy
  junto com o código. Não reflete o estado vivo; **editá-lo não tem efeito em produção**
  (`init_data.py` copia o seed p/ `/data/` só no 1º deploy, nunca sobrescreve).
- **Acesso:** Render Dashboard → serviço → **Shell**.
- **Backup seguro (com o app rodando):**
  `sqlite3 /data/dynasty.db ".backup '/data/<nome>.db'"` — usa a backup API do SQLite
  (consistente sob escrita concorrente). `/data` é persistente (sobrevive a restart),
  diferente do `/tmp`. Convenção de nome: `dynasty_prod_backup_<YYYY-MM-DD>_<motivo>.db`.

(Concretiza a regra "seed (git) ≠ produção (disco persistente)": o caminho vivo é
`/data/dynasty.db`.)

### PythonAnywhere (legacy)
- **URL:** https://mellowbr.pythonanywhere.com
- Same `wsgi.py` entry point
- DB and CSVs uploaded manually

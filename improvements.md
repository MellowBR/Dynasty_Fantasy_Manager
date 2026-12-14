# improvements.md — Fantasy Manager

> Backlog vivo de melhorias, bugs e features pendentes.
> Atualizado em: 14/12/2026-pt8 (sessão **MAN-C3-F1B**, **read-only + docs — zero código, template, CSS, schema e banco; banco local em `mode=ro`; API do Sleeper só em GET**). Medição do método de produção relativa do **[[C3]]** (proposta do owner): produção 2025 (pontuação da liga sobre o endpoint de estatísticas do Sleeper, 266/270 contratos cobertos) ordenada por posição e convertida pela tabela 2025, contra a tabela e os salários reais de 2026. O método puro acerta 224 dos 270 (piso 245; repetir a tabela 242) e erra a folha em $21,3 por time; nenhuma variação supera o piso em acertos; as médias com a tabela anterior acertam 234 e dão o melhor erro líquido do time ($5,8–8,6, pior $12–17, contra $28). Os seis de referência nomeados; falhas por causa (2º ano, poucos jogos, 29+, troca de time, QB); sinal parcial estável a partir da semana 13. 9 premissas checadas. Opções P0–P3 e 6 decisões do owner; ⛔ nada arbitrado. 198 rows; 92 seções; auditor exit 0.)
> Atualizado em: 14/12/2026-pt7 (sessão **MAN-C3-F1**, **read-only + docs — zero código, template, CSS, schema e banco; banco local em `mode=ro`**). Diagnose do **[[C3]]** (engine de previsão de cap hit, no Manager por decisão do owner): as cinco questões respondidas com evidência. Tabelas ESPN recuperáveis: 2025 (PDF 300, planilha 300) e 2026 (store 288 + um PDF de outra versão); nenhuma de 2024 ou antes; versões provisórias de 2026 perdidas (upsert). Backtest 2025→2026 (270 contratos, 97% do rollover real reproduzido): tabela anterior repetida acerta 242, piso 245 — o trabalho do engine são ~25 altas/ano. Liga 282 = 228 + 22 + 32; Cangaceiros 23 = 21 + 1 + 1. Hipótese rank + curva: curva estável ($1,55), erro no rank. Isolamento mapeado ponto a ponto; `latest_espn_import` sem filtro de status agrava o risco. 9 premissas checadas (inclui o `ESPNValue` não vazio do E4-c-2 e o M6 colidindo com o isolamento). Opções M/S/R/U/N/C, fatiamento A→E e 10 decisões do owner; ⛔ nada arbitrado. Cross-ref no [[M6]]. 198 rows; 92 seções; auditor exit 0.)
> Atualizado em: 14/12/2026-pt6 (sessão **MAN-UX15-CLOSE**, **docs-only — zero código, template, CSS, schema e banco**). Smoke de produção do owner em 14/12 sobre o deploy com o `277b33c` (Cangaceiros da Colina): link do planejador com o Chase chegando e o Harrison saindo abriu `/trades` com os dois marcados, cada um no seu lado; link só com a chegada marcou apenas o Chase; o botão de troca do perfil do Chase o trouxe marcado; planejador com o Chase: folha $209, restante −$9, um único aviso "Folha acima do cap de $200!", barra sem "Budget Draft Bruto", 23/22 ativos com "cortar ≥1"; salário de quem sai riscado; `/trades` pelo menu igual a antes, sem nada marcado. **[[UX15]] → ✅ 14/12/2026**, seção migrada para o archive. **[[C2]]:** as 4 pendências de acabamento da fase 1 ✅ validadas em produção; marcadores antigos de "aguardando smoke" dentro da seção (fatia 0, fatia 1, F2B) atualizados; a fase 2 ([[C3]]) é o único trabalho restante do item, que segue 🔲. 198 rows; seções 93 → 92; auditor exit 0.)
> Atualizado em: 14/12/2026-pt5 (sessão **MAN-UX15**, **código + testes + docs; banco local só lido, verificações em cópia**). **[[UX15]] → ⚠️ aguardando smoke:** `/trades` aceita `player_a`/`player_b` repetíveis, validados no servidor pelo mesmo mecanismo das picks ([[M9]]-FIX) e ignorados em silêncio quando não são do time do lado; o perfil do jogador e o planejador do **[[C2]]** passam a levar os jogadores. Decisões do parecer: **D1** M1 (quem sai só vai no link com um único time de origem; com mais de um, nota do servidor); **D2** parâmetros repetíveis; **D3** avisos da barra montados no servidor (budget só com vaga; "Folha" no modo corrente, "Projeção" no projetado; motor intocado; cross-ref [[UX18]]); **D4** "Budget Draft Bruto" sai da barra; **D5** amarelo de budget baixo fora do escopo. Pendência 4 confirmada pelo estilo calculado (risco presente, contraste) e corrigida só em CSS. As 4 pendências de acabamento do C2 ⚠️ aguardando smoke. Validação em cópia: links e perfil abrem com os jogadores marcados, jogador alheio ignorado, `/trades` sem parâmetro igual ao do HEAD salvo atributos vazios, estouro com zero vagas com um aviso só, md5 da cópia e do banco local inalterados. Suíte nova `trades_preset_test.py` (10); 37 suítes / 998 testes verdes; O7 exit 0 com controle positivo. 198 rows; 93 seções; auditor exit 0.)
> Atualizado em: 14/12/2026-pt4 (sessão **MAN-C2-FASE1-CLOSE**, **docs-only — zero código, template, CSS, schema e banco**). Smoke de produção do owner em 14/12 sobre o deploy com o `03a7659` (Cangaceiros da Colina): título "Planejador de elenco 2026" com a tag de folha corrente e sem colunas de temporadas futuras; base $150 / $50, 22/22 ativos +1 IR; Ja'Marr Chase acrescentado → $209 / −$9, estouro sinalizado, 23/22 ativos com "cortar ≥1", grupo de chegadas no topo e link para montar a troca com o Pitbull do Samba; Marvin Harrison saindo → $167 / $33, 22/22 ativos, linha marcada; troca de time e volta com cenário limpo; elenco do Pitbull do Samba inalterado. **[[UX30]] → ✅ 14/12/2026**, seção migrada para o archive. **[[C2]]:** fase 1 (fotografia do cap + simulação de troca) ✅ validada em produção; o item segue 🔲 pela fase 2 ([[C3]]), no formato de entrega parcial do [[M21]]. Quatro pendências de acabamento de texto registradas na seção do C2, sem correção agora. 198 rows; seções 94 → 93; auditor exit 0.)
> 📁 Entradas anteriores em **`improvements_sessions.md`** (123 fechamentos, movidos verbatim — MAN-UX10-UX11-REG, MAN-UX12-REG/F1/REFINE, MAN-O2-F2-B1/B1-DONE, MAN-M10-F2).
> Registro durável de decisões: log do `manager_devplan.md` + `git log`.
> Convenções: 🔲 pendente | ⚠️ parcial | ✅ concluído

---

## Status Rápido

| ID | Item | Prioridade | Status |
|----|------|------------|--------|
| X1 | Acesso multi-usuário (PythonAnywhere + OAuth + permissões) | Alta | ✅ 31/03/2026 |
| X1a | Preparar app para produção (wsgi.py, .env, ProxyFix, python-dotenv) | Alta | ✅ 31/03/2026 |
| X1b | Google OAuth + Flask-Login | Alta | ✅ 31/03/2026 |
| X1c | Tabela `users` no dynasty.db + seed_users.py | Alta | ✅ 31/03/2026 |
| X1d | Decorators `@login_required` / `@admin_required` nas rotas | Alta | ✅ 31/03/2026 |
| S1 | Sync detecta trades do Sleeper e move contratos automaticamente | Alta | ✅ 22/04/2026 |
| S2 | Sync ingere trocas administrativas de picks (as criadas no Sleeper só para montar a ordem do rookie draft) → dono de pick errado no Manager; recorrência anual a cada montagem de ordem — MAN-S2-REG/F1a/F1b/F2/DONE | Alta | ✅ 02/08/2026 (desconto determinístico `board_mirror.py`: π = S⁻¹∘L derivado das fontes canônicas, bijeção obrigatória, armado por **season** — o rollover desarma sozinho. Smoke prod sobre hash `9b4bcf1` (backup `/data/dynasty_pre_s2_smoke_2026-08-02.db`): as **4 posições convergiram para o alvo da F1b** — pos. 2 = Fazenda sem troca, pos. 5 = 3 peat → Cangaceiros (re-rótulo da trade de 29/07), pos. 3/4 corretas; cruzamento com o board do Sleeper confere (`1.05` via `fernandoxmf`); **2ª execução sem alteração** (idempotência em prod); verify do lottery conferindo; pos. 1 e 6–12 + R2/R3 + futuras intactas. Fatia F2-3 desmembrada como [[S5]]. Detalhe no archive) |
| S5 | Tela que **prescreve** a permutação do board ao co-admin (ex-fatia F2-3 do [[S2]]): hoje a montagem é conhecimento tácito e o desconto assume que ela seguiu π; a tela calcula π, emite a lista de permutações e arma o toggle no mesmo fluxo — **não bloqueia** (o desconto já exige bijeção e desliga em board meio-montado) — MAN-S2-DONE | Média | 🔲 |
| S4 | `PlayerHistory` e `Trade` identificam time **só por nome** (sem chave estável no schema); o nome está **dentro do índice UNIQUE de dedupe** do [[F8]]a → pós-rename o mesmo evento não colide e a **idempotência do histórico cai**; `Trade.team_a/team_b` string também quebra a contraparte no timeline (`roster.py:245-250`) — achado colateral da **S3-F1**. Ocorrência de 19/11/2026 (McLaurin): o drop retroativo mostra o nome atual do time 2 e a trade, o nome antigo; anexada sem diagnose — MAN-OFF26-42-CLOSE | Média | 🔲 |
| S3 | Rename de time no Sleeper quebra o match de picks (`Pick` casada por `original_team_name` string; `Team.name` é renomeado e não cascateia) → sync **criaria picks duplicadas**; classe "Brown" (identidade por string) — MAN-S2-F1a/F1b + MAN-S3-F1/F2/DONE | Alta | ✅ 02/08/2026 (match por **id** nos 2 sítios do sync + join da projeção por `team_id` + nome vira display refrescado no passo 11b + `_resolve_traded_pick_identity` como costura do [[S2]]-F2; **sem schema, sem migração**. Smoke prod sobre hash `89dc08d` (gate PROC1, backup `/data/dynasty_pre_s3_smoke_2026-08-02.db`): `/picks` 12 linhas/temporada e 108 picks, `/league` correto, verify do lottery conferindo, dynasty resolvendo no `/trades`. **Sync religado** e a 1ª execução real ingeriu o rename do time 9 **sem duplicação**, projeção #11 preservada. Detalhe no archive) |
| T1 | Redesign Trade Manager: simulador multi-owner + link compartilhável | Alta | ✅ 22/04/2026 |
| T2 | Integrar valores dynasty FantasyCalc no preview de trade | Média | ✅ 22/04/2026 |
| Q1 | Script de simulação de temporada (validar salary rollover) | Média | 🔲 |
| M1 | Alerta de cap estourado pós-S1 (preview escalonado + warnings de sync, banner gated por offseason) | Média | ✅ 27/04/2026 |
| M1-FOLLOWUP | Avaliar auto-desativação de offseason mode após FA auction concluído (banner M1 persiste como ruído se admin esquecer de desligar manualmente). **→ ABSORVIDO pelo [[OFF26-43]]** (09/09/2026): fecha por absorção quando a ação "encerrar intertemporada" de lá existir. **Repriorizado 21/09 (Baixa→Média)**: a réplica do Optimizer faz da flag insumo de valoração externo; premissa "admin desliga manualmente" refutada — não há interruptor (classe [[OFF26-44]]) | Média | 🔲 |
| MAN-S1-FIX | Backfill de previous_league_id reverte estado pós-trades da current league (idempotência cross-season + movimentação cega de Player.team_id em `_sync_trades`) | Alta | ✅ 28/04/2026 |
| M2 | Tela de aprovação em lote de jogadores `needs_review=True` | Média | ✅ 27/04/2026 |
| M3 | Exportar dynasty.db em formato legível para os outros owners | Baixa | 🔲 |
| M4 | Banner de sync desatualizada com timestamp e botão "Sincronizar agora" | Baixa | 🔲 |
| M8 | Auditoria do lottery (seed + página de verificação) + visualização de bolinhas + fluxo em 2 fases | Baixa | ✅ 23/04/2026 |
| M9 | Redesign tela de picks: grid navegável + atalho para trade | Média | ✅ 23/04/2026 |
| M10 | Busca de Jogador: Global + Calculadora (refinado 28/04/2026 — MAN-M10-REFINE; F2 10/08/2026 — MAN-M10-F2: navbar desktop+mobile e autocomplete da calculadora sobre `createPlayerSearch` único; 27→35 testes) | Média | ✅ 10/08/2026 (**smoke prod aprovado — MAN-ARC-BUSCA-DONE, hash `20b346b`; caso Mahomes morto, validação do Michel. Detalhe no archive**) |
| M11 | Teste de auto-containment documental | Média | ✅ 22/04/2026 |
| M12 | Vincular owners a times via tela de admin com lookup do Sleeper | Média | ✅ 22/04/2026 |
| M13 | Página de jogador + "Propor Trade" | Média | ✅ 23/04/2026 |
| M14 | /trades aceitar query params team_a/team_b (pré-requisito M9 + M13) | Média | ✅ 23/04/2026 |
| M15 | Lottery com 6 seeds (inclusão do 7º colocado com 1 bolinha; pool 96) — MAN-M15-REG | Média | ✅ 05/06/2026 |
| M15-FIX | Editor de pesos do lottery: pool/legenda não re-renderizam ao editar + legenda /picks pós-sorteio lê canônico, não o audit | Média | ✅ 05/06/2026 |
| M16 | Lottery aplica ordem sorteada a R2/R3 (deveria ser standings invertido) — corrompe ordem + valores dynasty de R2/R3 — MAN-M16-REG | Alta | ✅ 05/06/2026 |
| OFF26-1 | Janela de cortes selada no Manager (declaração privada + lock/revelação simultânea admin-manual, snapshot M8) — MAN-OFF26-REG/F1/REFINE/F2/SMOKE/ENSAIO/ETAPA2 | Alta | ✅ 07/08/2026 — mecanismo provado em produção **3×** (ensaio Etapa 1 10/10 · Etapa 2 com 12 declarações, hash `52274d01…` · **smoke da urna, que reusa o mesmo motor**); **porta de declaração APOSENTADA** (cortes de 20/08 vão para o Sleeper). Rotas legadas vivas de propósito = motor da urna + rede de regressão da hierarquia; bloco admin de `/cuts` virou [[OFF26-21]] 🔲 |
| OFF26-2 | Keeper sheet consolidada (12 times; keeper+salário+**IR**+Bid Máximo, tabela+CSV) — insumo do Cowork — MAN-OFF26-REG/F1/REFINE/F2/SMOKE/ETAPA2/MAN-OFF26-10(-SMOKE) | Alta | ✅ 07/08/2026 — **origem reescrita (U7): nasce do SYNC**, keepers = roster vivo, sem gate de snapshot; **provisória × definitiva pelo carimbo do sync** (o estado intermediário — revelado e não sincronizado — grita na tela, e foi conferido no smoke em produção) |
| OFF26-3 | Importador de drafts de liga fantasma (rookie linear + FA auction via API, match por sleeper_player_id, preview + helper atômico) — MAN-OFF26-REG | Alta | ✅ 05/06/2026 |
| OFF26-4 | Auditoria de keepers pré-leilão (diff keeper sheet × config real da liga fantasma via API read-only; **gate de integridade do leilão**) — MAN-OFF26-REG/F1/REFINE/PROBE/OWNERCHECK/F2/META | Média | ⚠️ F2 + 34/34 localhost (48/48 do salary_engine intactos) + board REAL atravessando o núcleo; **smoke PARCIAL prod 03/08** (`d83d2f8`: rota+card+seed do `phantom_league_id` OK; o 4º ponto era inalcançável → F2-META expôs a meta da liga sob bloqueio); **falta smoke com sheet real (só a partir de 20/08)**; cobertura do D6 aberta (2/12 sem coluna) |
| OFF26-5 | Runbook do procedimento Cowork (documentação da transcrição supervisionada da keeper sheet → liga fantasma) — MAN-OFF26-REG/MAN-OFF26-5 | Média | ✅ 17/06/2026 (doc — `runbook_cowork_liga_fantasma.md`; reconciliado c/ OFF26-6: roster espelha real 3WR obrigatório, liga permanente + mapa por `sleeper_owner_id`, setup único × trabalho anual, gatilho OFF26-4) |
| OFF26-6 | PoC de viabilidade do Cowork montando a liga fantasma no Sleeper (validação operacional NÃO-código: roteiro de experimento + registro do resultado; gate antes de confiar a FA auction real ao procedimento) — MAN-OFF26-6-7-REG/PoC | Alta | ✅ 17/06/2026 (op — GATE passou: Cowork cria liga + seta keeper/salário sozinho; decisões: liga PERMANENTE redraft, config espelha real 3WR, mapa por `sleeper_owner_id`; achados → OFF26-4 calcula budget/lê designações) |
| OFF26-7 | Dry run E2E da intertemporada: ensaio da cadeia inteira encadeada, foco nas costuras entre módulos (OFF26-6 ⊂ OFF26-7); depende de OFF26-1/2/4 existirem; decisão em aberto (gate único vs. por etapas) — MAN-OFF26-6-7-REG | Alta | 🔲 (op) |
| OFF26-8 | Agente Cowork aplica os cortes do OFF26-1 no roster real do Sleeper (capability operacional NÃO-código) — MAN-OFF26-8-REG | ~~Média~~ **Baixa** | 🔲 (op) **ESVAZIADO pelo redesenho de 06/08**: os cortes de 20/08 são feitos pelos owners direto no Sleeper (não há lista revelada a aplicar). Resíduo = execução **manual** dos drops revelados pela urna (≤1/time) + conferência do admin antes do sync final |
| OFF26-9 | Acoplamento das fases da intertemporada × dependência do ESPN definitivo: o rollover (e a abertura da janela de cortes OFF26-1) depende mesmo do E4-a (ESPN definitivo, deliberadamente tardio) ou só de rollover + `needs_review` zerado? Suspeita do owner: E4-a entrou nas pré-condições por arrasto, atrasando indevidamente o início da intertemporada — investigação (F1 read-only) + correção de redação/microcopy — MAN-OFF26-PHASE-REG/F1/FIX | Alta | ✅ 17/06/2026 (F1 confirmou: abertura só exige `needs_review` zerado, E4-a por arrasto; FIX separou timing × qualidade de dado na D8/pré-condições/microcopy; **smoke do microcopy do passo 6 em prod conferido** — texto lê bem + layout intacto; detalhe no archive) |
| OFF26-10 | **Late drop = a URNA** (`/late_drop`): um bilhete por time (drop **ou** passo), escolha única, janela por horário do admin, lock+hash+revelação reusando `compute_cut_snapshot_hash`, hierarquia owner>admin, contagem agregada sem individualizar, ⛔ flag de estado própria + **bloqueio mútuo com o rollover**, confirmação **inline** (sem `confirm()` nativo), flag de rookie de 1ª **OFF** por default. Revelação = lista de drops; **execução manual no Sleeper** — MAN-OFF26-10-11-REG/-SPEC/-ETAPA2/-F2/-AJUSTES/**-SMOKE** | Alta | ✅ 07/08/2026 — **smoke em prod aprovado** (owner + Rafa; backup 630.784 B): escape do banner exercitado, depósito **pelo celular** sem pop-up, fechamento automático pelo horário provado por acidente, sigilo cruzado, hierarquia, lock/revelação, sheet provisória com aviso, reset limpo. 64 testes + E2E 42/42 |
| OFF26-11 | Importador (OFF26-3) **não distingue keeper de arremate novo** → ingerir keeper **zera a idade do contrato** (dano silencioso, visível só na renovação). **✅ DECIDIDO pelo owner (06/08): opção A — Manager é fonte única**; keeper sheet definitiva como **lista de exclusão**, importador ingere só arremates; garantia board×sheet = auditoria OFF26-4 **antes** do leilão; **sem reconciliação pós-leilão** — MAN-OFF26-10-11-REG → **-SPEC** → **-F2** | Alta | ⚠️ **F2 08/08/2026: implementado, aguardando o smoke real do leilão de 24/08.** `keeper_exclusion.py` (núcleo puro + IO) é o discriminador único; a lista de exclusão é **CONGELADA** por ato de admin (`AppConfig`, com hash) — derivá-la ao vivo no import inverteria o dano (owner readiciona o arremate na liga real → sync → ele viraria "keeper" e seria **excluído**). Só modo **auction**; linear byte-a-byte idêntico ao HEAD (conferido contra o rookie 2025 real). Sheet ausente/provisória/não-congelada **bloqueia** o import; keeper de outro time, pick sem id e roster não mapeado viram **pendência que bloqueia a confirmação**. Alerta de budget passa a somar só arremates (corrige dupla contagem latente). **36 testes novos; 261 no total, verdes** |
| OFF26-12 | **Keeper em IR ocupa vaga de roster?** — ↩️ **REABERTO 20/08/2026: o encerramento da sessão `...-FECHA` foi PREMATURO e está revertido.** O owner havia instruído, **antes** daquela sessão, que **com a regra de IR em revisão os itens ficam EM ANÁLISE**; o prompt executado era anterior à instrução e a contrariou. ⛔ **Não há decisão de liga vigente** — as três leituras do dia (a: IR ocupa · b: IR não ocupa · refinamento pelo estado no momento do leilão) seguem **todas em aberto**. ⚠️ **A premissa que sustentava o encerramento é ela própria suspeita:** ele promoveu a medição do **draft fake** (colhida no **board do leilão**) a **régua universal** — e board do draft × limite de roster **na temporada** podem ser superfícies com réguas legitimamente distintas (**pergunta aberta** registrada no [[UX31]], regulamento 1.3; ⛔ hipótese, não conclusão). **Permanecem válidos:** a medição do draft fake como **fato de escopo BOARD** (J. Higgins), a folha salarial fora de disputa ([[OFF26-16]]) e o estado do código — **nenhuma das 3 sessões de IR desta data produziu código**. Histórico íntegro na seção: encerramento rotulado **REVERTIDO**, decisão intermediária e diagnose F1 dos 12 times **verbatim** — MAN-OFF26-4-LABELS/SLOTS/MAN-OFF26-12-REG-F1/MAN-OFF26-12-UX31-REG-FECHA/**MAN-OFF26-12-UX31-REG-REVERTE** | **Alta** | 🔲 (decisão de liga **em revisão**) |
| OFF26-13 | **Time com mais de 22 keepers não cabe no board** — F1 03/08: o time é o **achane** (24 = **22 ativos + 2 IR**, ambiguidade dissolvida), e **a hipótese "os cortes resolvem sozinhos" está REFUTADA** (ele está em **$195, abaixo do cap** — nada o obriga a cortar; os 2 times acima do cap **cabem** no board). +**5 times em 22 exatos** (folga zero). **T4: o teto de 22 não é validado em lugar nenhum** (`MAX_ROSTER` só divide no `draft_budget`, e o `max(0,…)` **apaga o excedente**), enquanto `MAX_IR` **é** enforçado — assimetria registrada: o regulamento permite **24** (22 + 2 IR, item 1.3) e o board da fantasma comporta **22 designações** (22 rodadas — slot de IR **não é** slot de draft). **1 time está em 24 hoje** (medido ao vivo); se chegar assim em 20/08, **2 keepers ficam EXPOSTOS ao leilão** pelo achado do [[OFF26-4]]. **Segunda causa de time não populável**, ao lado do teto de budget ([[OFF26-10]]) — e **não se resolve com o late drop** (1 drop não tira 2 excedentes). Decisão em aberto: corte adicional obrigatório × exceção administrativa — MAN-OFF26-4-LABELS/SLOTS | Alta | 🔲 |
| OFF26-14 | **Duas contagens de cap convivem — as telas de roster EXCLUEM o salário de IR.** Decisão do owner: **o IR CONTA no cap** → o grupo que exclui está desalinhado da regra, e é o que o owner olha para cortar em 20/08 (`$186/$14` na tela × `$195` na régua do leilão; **3 times, $14** de divergência). **T3 — a réplica está toda no lado errado:** o lado que INCLUI IR tem **1 fonte** (`draft_budget`, [[F10]] preservada); o que EXCLUI tem **6** (`active_salary` + **5 somas inline** em `roster.py:89`, `league.py:22/99`, `admin.py:159/160`). **T5 — keeper sheet e auditoria [[OFF26-4]] consomem o MESMO número (com IR), NÃO divergem** — a cadeia do leilão é coerente; o descompasso é **tela do owner × leilão**. **T2 — sem decisão registrada:** filtro explícito desde o commit inicial, **sem comentário e sem teste**, e o gap **já estava anotado na F1 do [[OFF26-1]]** como "decisão pendente". **T6 — regulamento SILENCIOSO** sobre salário de IR no cap (o 1.3 fala de **contagem**, não de folha; a única exclusão de folha é o 7.1.8, sobre FAAB) → não contradiz nem confirma o owner. ⛔ **T4 — a string "cabe até 24" NÃO existe no código**; não há terceiro teto de roster. Laterais: `Team.total_salary()` é **código morto**, a keeper sheet **não marca quem está em IR**, `reserve_slots` nunca é lido — MAN-OFF26-14-F1 | Alta | ⚠️ **F2 04/08: NÃO unificou — rotulou.** As 7 superfícies passam a exibir **"cap ativo" × "folha total"** quando o time tem IR (achane: **$186 × $195**); 9 times sem IR seguem com **um número só**. `active_salary`, as 5 somas inline e `draft_budget` **intocados** (nenhuma linha de cálculo removida). 48/48 + 34/34. ⚠️ **A F2 foi REVERTIDA pelo [[OFF26-16]]** (decisão do owner: régua única) — o item fecha ✅ pelo smoke de 04/08, com o racional preservado no registro |
| OFF26-15 | **Keeper sheet não marcava quem está em IR** — keeper em IR ocupa designação no board e omiti-lo o **expõe ao leilão** — MAN-OFF26-14-F2 → MAN-OFF26-10 | Alta | ✅ 07/08/2026 — coluna **IR** na tabela, no CSV e no cabeçalho do time (5 marcados no dry-run); coberto pelo smoke da sheet |
| OFF26-16 | **Régua ÚNICA de folha — o IR conta no cap, sempre.** Decisão do owner (04/08) **reverte a F2 do [[OFF26-14]]**: o número sem IR **não media nada**, então rotular as duas réguas deixou de fazer sentido. As **6 fontes** (`active_salary` + 5 somas inline) foram substituídas por **uma**: `salary_engine.roster_salary` (pura, sem DB) → `Team.total_salary()`. `active_salary` **removido** (o nome mentia); chave da API `active_salary` → `salary_total`. O rótulo duplo, o banner aditivo e a legenda da régua do leilão **saíram** das 7 superfícies. Banner de IR virou **informativo de escalação** (nomes, sem aritmética). **Pré-requisito cumprido:** cobertura escrita **antes** (`cap_regua_test.py`, **14 testes**, incl. **guarda anti-réplica** que falha se a soma filtrando IR ou o `active_salary` voltarem). Achane: **$195 usado, $5 restante**; os 9 sem IR **idênticos** — MAN-OFF26-16 | Alta | ✅ 04/08/2026 (smoke consolidado de prod PASSOU nos 6 pontos: roster do achane $195/$5 c/ banner de nomes e tabela sem coluna de acoes; time sem IR inalterado; Cap Projector com `min $3` em 4 spots e `min $0` em 1 spot (fencepost vivo); `/trades` OK com o rename da chave; League Hub coerente com o roster; **sync manual manteve os 5 em IR**) |
| OFF26-17 | `Team.total_salary()` era **código morto** (zero consumidores). A F2 o promoveu a fonte da folha; o [[OFF26-16]] o tornou **a única entrada ORM de salário do sistema** (delega a `salary_engine.roster_salary`), com `active_salary` **removido**. **Resíduo resolvido** — a régua abandonada virou a régua oficial. Fecha junto com o smoke do OFF26-16 — MAN-OFF26-14-F2/MAN-OFF26-16 | Baixa | ✅ 04/08/2026 (fecha junto com o OFF26-16 no smoke consolidado) |
| OFF26-18 | **Fencepost na reserva de $1 do `draft_budget`** — reservava-se $1 por vaga, inclusive **pela vaga que o próprio lance preenche**, deixando o último dólar **impossível de gastar** e o Manager **$1 mais restritivo que o Sleeper** em todo time com ≥1 vaga. Corrigido para `max(0, empty_spots − 1)`; o `max(0, …)` é obrigatório (com 0 vagas a subtração daria **−1** e inflaria o budget). **Fonte única → os 7 consumidores herdaram**, zero réplica criada. Efeito medido: **+$1 nos 6 times com vaga**, **$0 nos 6 sem vaga**. Distinção de leitura da **8.3.4** registrada (texto literal × leitura operacional, que é a que a plataforma implementa). ⚠️ **Conferência aritmética:** o prompt registrou o experimento como "$29 (não $28)"; as contas dão **$29 (antiga)** e **$30 (corrigida)** — as recusas de 02/08 limitavam o teto real a **[29, 31]**, que **não discriminava** as fórmulas. ✅ **FÓRMULA CONFIRMADA POR MEDIÇÃO DIRETA (04/08):** teste decisivo na fantasma — Team 5, **$60 gastos / 16 vagas** → antiga preveria **$124**, corrigida **$125**; **designação de $125 ACEITA** ⇒ **a fórmula rival está falsificada** (aceite acima do teto dela) e a corrigida **acerta o limiar exato**. Sustentação deixou de ser dedutiva. Board reconferido por leitura: 24 designações, coluna 5 com 6 e $60, Gibbs removido — MAN-OFF26-18/-CONF | Alta | ✅ 04/08/2026 (fórmula confirmada por medição direta em 04/08 + **smoke prod OK: `min $3` em 4 spots, `min $0` em 1 spot** — o fencepost está vivo na tela) |
| F9 | `bulk_register` (/auction) cria jogadores sem SalaryHistory — risco de dano silencioso já existente (achado de MAN-OFF26-3-F1; exige F1 de avaliação de dano antes do fix) | Alta | ⚠️ |
| F10 | `draft_budget` replicado em JS no cap_projector (viola "1 fonte por modo de render", T2-FIX-2; cliente deve consumir endpoint canônico) — achado de MAN-OFF26-3-F1 | Média | ✅ 12/06/2026 (réplica eliminada + smoke prod OK: $157/$43/$38/5 spots conferido) |
| M17 | Personalização por usuário logado: home + cap widget + 8 surfaces derivam de `current_user.team_rel` (fonte única `inject_user_team`; réplica JS do chip removida) — prompt MAN-M15-REG (ID remapeado: M15 ocupado) | Alta | ⚠️ |
| M18 | Timestamps no fuso do usuário: fonte única (`timeutil.utc_iso` + macro `local_dt` + JS `formatLocalDT`); ~11 sites migrados; armazenamento UTC mantido — prompt MAN-M16-REG (ID remapeado: M16 ocupado) | Média | ✅ 09/06/2026 (validado em prod: sync 11:47 BRT → "11:47", não 14:47 UTC) |
| E1 | Import ESPN robusto end-to-end no Render: upload manual do PDF + degradação graciosa (sem 500) + estado de review em FS gravável + parser 299→300 — MAN-E1-REG/F1/F2/FIX | Alta | ✅ 08/06/2026 (validado em prod: upload → review 300, sem 500) |
| E2 | Camada de dados: store de valores ESPN de rookie keyed por `sleeper_id` (resolve not_found+approx via pool global do Sleeper, nome+team) — consumido pelo salário do rookie draft (OFF26-3) + board DP1; rejeita Sleeper-sync e stub-$1 — MAN-E2 REG/F1/REFINE/F2 | Alta | ⚠️ store implementado + validado em localhost (12/12); store validável em prod via import; aplicação no draft só e2e no rookie draft real (~ago) |
| E3 | Import ESPN upload-only: remover a opção de URL (download inviável em prod — ESPN bloqueia IP do Render); remoção completa UI + fetch server-side + degradação graciosa associada — MAN-E3-REG/F2 (owner: opção a, remoção completa) | Baixa/Média | ⚠️ F2 localhost (48/48; UI/fetch/constante removidos, guard %PDF do upload preservado) — **aguarda smoke prod** (upload real → review → confirm; gate PROC1) |
| E2-RISK | Review do import ESPN oferece rookie como match fuzzy de veterano (falso-positivo "Carnell Tate"~"Darnell Mooney" 0.665) → confirm errado contamina `espn_ref_value` do veterano (classe "Brown"). **F2: default neutro no select + confirm gated (sem confirm-por-inércia); raiz do matcher → E4-a** — MAN-E2RISK-REG/F1/F1B/F2/DONE | Média | ✅ 23/06/2026 (smoke prod via E4-a: default neutro + gate confirmados, nenhuma escrita por inércia; detalhe no archive) |
| E4 | **Guarda-chuva** — redesenho da camada de valor ESPN (`espn_ref_value` por `sleeper_id`); F1 de design concluída → fatiado em E4-a/b/c — MAN-E4-F1 | — | 🔲 (fatiado) |
| E4-a | Matcher do import ESPN resolve entrada → `sleeper_id` (pool global, nome+team Brown-safe), não fuzzy contra roster; escreve via id; sem schema. Elimina o "Brown" na raiz + troca corrupção→miss. **Absorve o conserto do matcher ex-E2-RISK** — MAN-E4-F1/F2/PRODF1/F2-EixoA/DONE | Alta | ✅ 23/06/2026 (smoke prod do import real: filtro D/ST/K ativo, Eixo A fechado sem regressão skill; split 211/5/84/62; commit 97b90ed; detalhe no archive) |
| E4-b | Saneamento de `sleeper_id`: F1 refutou backfill — os 2 nulos (Hollywood Brown=dup de Marquise Brown; Cameron Ward=dup de Cam Ward) são **duplicatas órfãs → DELETE** (+ 1 PlayerHistory stray) via rota admin auditável em PROD; **guard** (dedup-por-sid + `needs_review` no import_csv) p/ a causa-raiz. Sem schema — MAN-E4-F1/E4-b-F1/F2 | Média | ✅ 09/06/2026 (limpeza executada em prod: 2 removidos, 278 players, 0 sid nulo, canônicos intactos) |
| E4-c | **Guarda-chuva** — store canônico de valor ESPN `(sleeper_id, season)`; F1 de migração concluída → sub-fatiado em E4-c-1/E4-c-2 — MAN-E4-c-F1 | — | 🔲 (sub-fatiado) |
| E4-c-1 | Fundação do store (aditivo/reversível): tabela `espn_value_store (sleeper_id,season)[raw,adjusted,is_final]` via `db.create_all()` + backfill da coluna (Migration 7, season 2026 prelim) + helper único `set_espn_value` nos 8 escritores + badge PROV repontada ao store. **Entrega o store ao DP1.** — MAN-E4-c-F1/F2 | Alta | ✅ 09/06/2026 (backfill em prod: 273 linhas, schema ok, store==coluna, coluna intocada) |
| E4-c-2 | Limpeza do store (destrutivo/isolado): DROP ESPNValue (vazio) + generalizar/migrar RookieEspnValue. Único passo irreversível-sem-backup; higiene após E4-c-1; **não bloqueia DP1** — MAN-E4-c-F1 | Baixa (higiene) | 🔲 |
| E5 | Microcopy stale da tela de review do import ESPN: cabeçalho "Não Encontrados — todos receberão $1" contradiz o pipeline pós-E2 (not_found com valor>0 resolvido a sleeper_id → store, salário `floor(ESPN×1.2)`; "$1" só vale p/ subclasses excluídas). Travou operação real de co-admin em prod. Alinhar comunicação da tela ao pipeline real (destino por classe) — ciclo F1 read-only → F2 — MAN-E5-REG/F1/F2 | Média | ⚠️ F2 localhost (48/48; split server-side de "Não Encontrados" via classificador único; textos stale corrigidos; JS pós-confirm lê `rookie_store`; **comportamento intacto**) — **aguarda smoke prod** (tela de review + confirm com PDF real; gate PROC1: hash live = commit) |
| DP1 | Board de planejamento de cap pré-draft: rookies entrantes com `espn_ref_value` + salário projetado `floor(ESPN×1.2)` + simulação de impacto no cap (projeção, não contrato) — lê o **store canônico** — MAN-DP1-REG | A definir | ⚠️ (F2 implementada 10/06; smoke em prod pendente) |
| DP2 | Cadeia única de planejamento no cap projector: board DP1 parte do cenário keep/corte (não mais roster integral) + summary sticky unificado refletindo cortes + rookies; estende o endpoint canônico do F10 com `rookie_sids` (1 fonte) — MAN-DP2-REG (revisão consciente da base do DP1-F2) | Média | ✅ 15/06/2026 (smoke de prod confirmado) |
| DP3 | Composição da lista do board de rookie draft: hoje lista `RookieEspnValue` (não-rosterados ESPN-valorados, Top-300) → mostra veteranos/rookies de classes antigas e omite rookies fora do Top-300; owner decidiu listar só rookies da classe entrante (D1) via pool global do Sleeper, ESPN quando houver e $1 quando não (D2), só status ativo NFL (D3), snapshot materializado (D4), tela alt. A (D5) — MAN-DP3-REG/F1/REFINE/F2/CLOSE | Alta | ✅ 31/07/2026 (smoke prod OK sobre hash `e12fdef`: captura idempotente 148→0, board ordenado, não-rookies fora, busca/filtro sem reload, cenário na barra fixa; **ressalva**: board mostra classe do snapshot de junho — completude depende do **F13**; detalhe no archive) |
| WV1 | Salário de aquisição via waiver sem drop tratado como FA (waiver de jogador nunca dropado → regra de salário de FA); toca `record_acquisition` + histórico — MAN-WV1-REG; **PROMOVIDO 19/08 (caso Cam Little — forense [[OFF26-31]])**: o re-add de dropado mantém o salário do contrato morto (o gerador de híbridos) e o rollover seguinte o achata pela régua do canal; a F2 abre contrato ano-1 pela **porta canônica** no re-add. Caronas da F2: (a) baseline de SalaryHistory p/ híbridos e jogadores sem NENHUMA linha; (b) revisar o default `is_final=False` do `record_acquisition` (nota do [[UX26]]); (c) conferir o lance real do Little na API do auction 2025 e alinhar a Timeline ($3 registrado × $2 lembrado). ⭐ **SUB-ARCO FIX-COORTE EXECUTADO EM PROD 19/08** (runner `wv1_fix_coorte.py`, commit `e7375a8`, pré-lock da janela de cortes): **14 contagens `cy 3→2` + 2 salários `$2→$1`** (Mitchell `11625`, Q. Johnston `9754`) pelas portas canônicas, 4 dropados pulados por decisão do owner, idempotência provada no re-check; **smoke visual do owner APROVADO** (página do Mitchell: Ano 2/4, $1, início 2025, 2 eventos na timeline) e **[[PROC1]] fechado por leitura direta** do hash no Shell (`e7375a8…deaca` = o commit do runner). ⭐ **DECISÃO DO OWNER 19/08: leitura ESTRITA** (fundamento anti-abuso: fora da janela do drop o jogador foi exposto à liga, logo quem o pega faz aquisição nova) — os **17 ambíguos** viram a **coorte B** (parecer entregue: 4 elegíveis, DET fora, Dike já correto; runner ⏳ **não executado**) e a **F2 fica DESTRAVADA** (a regra estrita é computável só com a API de transações). ⛔ **O item SEGUE 🔲**: faltam a F2, a coorte B e as caronas | ~~Média~~ **Alta** (agenda: semana pós-auction) | 🔲 |
| F6 | Remover "keeper" como acquisition_type (migrar → auction_draft) | Média | ✅ 22/04/2026 |
| F8-RESTORE-GAP | /restore deveria chamar backfill_trades automaticamente | Baixa | ✅ 22/04/2026 |
| M5 | Ordenação por posição em todas as telas de roster | Baixa | ✅ 02/04/2026 |
| M6 | Importar resultados de temporada para atualizar ESPN ref values automaticamente | Baixa | 🔲 |
| M7 | Trade Manager: layout mais compacto e janela maior | Baixa | ✅ 02/04/2026 |
| F4 | Fix OAuth callback local (ProxyFix, host, APP_ENV, secret) | Alta | ✅ 02/04/2026 |
| F5 | Auto-seed users no startup a partir de `data/users.csv` | Média | ✅ 02/04/2026 |
| F7 | Fix SalaryHistory duplicado + rewrite 3 Browns + redesign /salary_history narrativo | Alta | ✅ 22/04/2026 |
| F7b | Data migration automática para limpar DB de produção (Render) no próximo boot | Alta | ✅ 22/04/2026 |
| F8 | Reconstruir PlayerHistory a partir da Sleeper API (drafts + transactions chain) | Alta | ⚠️ F8a concluído 22/04/2026 |
| F8a | Core rebuild via Sleeper chain + migration (sleeper_event_ref + UNIQUE) | Alta | ✅ 22/04/2026 |
| F8b | Guard AppConfig.f8_rebuilt em import_csv.py | Alta | ✅ 22/04/2026 |
| F8c | Endpoint admin + UI + ajuste do boot | Alta | ✅ 22/04/2026 |
| F1 | Correção de salários por partial name match (3 Browns bug) | Alta | ✅ 28/03/2026 |
| F2 | Ordenação do Round 1 via `draft_lottery_result` + `season_standings` | Alta | ✅ 28/03/2026 |
| F3 | Histórico inline (accordion) na aba de histórico | Média | ✅ 28/03/2026 |
| O1 | Linkificar nomes de jogadores em todas as telas | Média | ✅ 23/04/2026 |
| O2 | Enriquecer página do jogador: contexto NFL (time + **link do time da liga** + **idade** + depth chart — 7 dimensões pós-roteamento (b) do [[UX12]]) + stats históricas + ECR/ADP + schedule — MAN-O2-F1/MAN-UX12-REFINE/MAN-O2-F2-B1/**MAN-O2-B1-DONE** | Média | ⚠️ **Batch 1 VALIDADO EM PROD 08/08/2026** (PROC1: hash `2ed0b4a` live; DJ Moore completo, link cruzado Gainwell → franquia dele, validação do Michel; `nfl_context.py` núcleo puro + 19 testes, página nunca faz rede, idade derivada. Ressalva: degradação fora-do-pool **não exercida em prod** — pool de prod mais fresco que o local; coberta por unit test) — **Batch 2 (stats + schedule) pendente** |
| L1 | League Hub: visão geral da liga + detalhe por time | Alta | ✅ 23/04/2026 |
| L2 | League Hub season mode: matchups, schedule, standings. **→ ABSORVIDO pelo [[SEA26-1]]** (09/09/2026): a ingestão de matchups da campanha [[SEA26]] é a mesma que este item previa — ⛔ não reabrir como item separado; fecha por absorção quando o SEA26-1 fechar | Baixa | 🔲 |
| L4 | **Qual evento reabre a exibição de projeção no ciclo seguinte?** O gate do [[L3]] fecha quando `rollover_done` vira `"true"` — e **nenhum sítio grava `"false"` de volta** (medido na MAN-L3-FIX-F1): `_seed_app_config` só insere chave ausente, o `--reset` do ensaio não toca a flag. Hoje a projeção some no rollover e **não volta sozinha** na intertemporada seguinte. Design pequeno, mas toca `app_config` — **contrato externo consumido pelo Optimizer** — então a decisão (que evento zera: fechar a season? abrir o passo 1? flag própria de exibição?) é do owner — MAN-L3-FIX | Baixa | 🔲 |
| L3 | Projeção de cap por time na `/league` **e no `/team/<id>`** (agregado da season seguinte via valorização × ESPN, antes só no cap_projector time a time) — MAN-L3-F1/MAN-L3/MAN-L3-FIX-F1/MAN-L3-FIX/MAN-L3-FIX-UX/**MAN-L3-FIX-UX2** | A definir | ✅ 13/08/2026 (**smoke visual do owner aprovado** na `/league` e no `/team/<id>`; prod no hash `7883cd9`, [[PROC1]] por artefato servido. Arco de 6 sessões num dia: composição extraída p/ helper único (`compose_budget`, refactor puro provado por medição) → card reorientado a planejamento (3 zonas) → 2 fixes de layout. **Detalhe no archive**, incl. as **3 gerações do instrumento de validação** e as lições que originaram o [[O7]]. Resíduos: [[L4]] · [[UX16]] · [[UX17]]) |
| N1 | Redesign navbar: estrutura com dropdowns + acesso rápido aos times | Média | ✅ 23/04/2026 |
| C1 | Cap projector: modo "drop programado" para simular liberações de cap | Média | ✅ 11/12/2026 (**ABSORVIDO no [[C2]]** — decisão do owner, MAN-C2-REFINE: cortes simulados já existem no keep/corte do [[F10]]/[[DP2]]; "receber jogador numa trade" é a fatia 2 do C2; sem escopo próprio remanescente; detalhe no archive) |
| C2 | **Planejador de elenco no cap projector: horizonte de contratos + simulação de aquisições** — pedido do owner (11/12): como folha e contratos evoluem nas temporadas seguintes (certo × hipotético separados na tela: ano de contrato, vencimento e piso são fato; valorização acima do piso e renovação dependem de ESPN futuro) e o que acontece com elenco e cap ao adquirir um jogador por trade, leilão ou waiver/FA, consumindo as decisões canônicas das portas reais. Decidido: evoluir o cap projector (sem página nova), só dados do Manager, simulação pura sem schema. 10 questões abertas para a F1 (hipótese de ESPN, renovação, reuso do simulador de trades, réplicas, fase, destino do [[C1]], [[UX30]] antes, fatiamento, nome) — ⛔ nenhuma arbitrada — MAN-PLANEJADOR-ELENCO-REG. **F1 feita (11/12, MAN-C2-F1):** horizonte deve encadear `apply_season_rollover` (⛔ não `full_contract_table`, que reconstrói do ano 1 e erra em 195/282); renovação pode REDUZIR salário; zero jogadores em ano 4 hoje; opções H1–H4/T/L/W e fatiamento 0→1→2 aguardam o owner. **REFINE (11/12, MAN-C2-REFINE) — especificação vigente no topo da seção:** fatias 0 [[UX30]] → 1 horizonte (piso certo + hipótese de ESPN lado a lado, tabela ESPN trocável com fonte na tela, contrato vencido sai da soma, folha = "comprometido sob contrato", nome passa a "Planejador de elenco", URLs mantidas) → 2 aquisições (trade com o contrato do jogador + link, leilão por slot com lance, waiver/FA sem contrato prévio; sem "cabe mais um?", herda o [[UX31]]) → 3 renovação (depende da previsão da tabela ESPN, **sem registro no ecossistema**); [[C1]] absorvido; divergência do motor → [[F16]]. **Fatia 0 ([[UX30]]) ⚠️ 11/12. Fatia 1 ⚠️ 11/12 (MAN-C2-F2A, aguardando smoke):** horizonte `current+1..+3` em módulo puro `contract_horizon.py` (cadeia do rollover real, vencimento pelo sinal de renovação do motor, piso = cadeia com ESPN zero, folha pela régua única); 1ª coluna substitui "Sal `<alvo>`", Δ e tag vêm do servidor; `horizon_totals` opt-in no `/budget`; "mín $X" sempre como piso; nome "Planejador de elenco" (URLs iguais); sonda O7 cobre a página (servidor efêmero). **REFINE2 (14/12, MAN-C2-REFINE2) — especificação vigente em duas fases:** feedback de campo de 11/12 (tela confusa: colunas repetem o número, vencido sem renovar, troca não entregue). **Fase 1, fotografia do cap (próxima F2):** horizonte fora da tela e das respostas, mas o código e os testes ficam; temporada corrente com salários gravados enquanto não houver tabela ESPN do ano seguinte (regra exata no parecer, ⛔ owner); troca com jogador de outro time e o contrato gravado, barra recalculada só no time exibido, quem sai marcado na lista, link para `/trades`; leilão e waiver depois. **Fase 2, projeção do ano seguinte:** sobre o engine [[C3]], com a opção de renovar. Decisões REFINE 1/2/4/7 e D2/D3/D4 da fatia 1 superadas, histórico preservado. Fatia 1 entregue, retirada da tela decidida. **Fase 1, fotografia do cap ⚠️ 14/12 (MAN-C2-F2B, aguardando smoke):** horizonte fora da tela e das respostas (núcleo puro e testes ficam); temporada-alvo pelo FATO — existe import ESPN de `current+1` (provisório ou final) → `current+1`, senão `current` — sem ler flag de ciclo; regra do [[UX23]] ✅ substituída (sai o ramo pós-leilão e `AUCTION_EVIDENCE_MIN`); último ano por horizonte interno de 1 temporada; no modo projetado "Sal `<alvo>`" = `next_salary` e Δ no servidor (divergência possível do [[F16]]); texto neutro e sem banner ESPN no modo corrente; CSS `.hz-*` removido; board de rookies sem classe vira uma linha neutra. **Troca ⚠️ 14/12 (MAN-C2-F2C, aguardando smoke):** busca do planejador com filtros opcionais no servidor (sem eles, a busca da navbar e da calculadora não muda); quem chega entra com o contrato gravado num grupo "Chegam na troca (simulação)" no topo da tabela, quem sai fica marcado ("sai na troca", distinto do corte); o `/budget` valida e recusa com motivo, e a barra recalcula só o time exibido; IR que chega conta como IR; um link para `/trades` por time de origem (os jogadores no link ficam para o [[UX15]]). Com a troca, a fase 1 está entregue; resta a fase 2 ([[C3]]). **Fase 1 ✅ 14/12/2026 (MAN-C2-FASE1-CLOSE, smoke de prod do owner sobre o `03a7659`):** fotografia e troca conferidas; 4 pendências de acabamento de texto registradas na seção. **Acabamento ✅ 14/12 (MAN-UX15 + MAN-UX15-CLOSE, smoke de prod sobre o `277b33c`):** avisos montados no servidor (budget só com vaga, "Folha" × "Projeção"), "Budget Draft Bruto" fora da barra, risco de quem sai visível; links levam os jogadores ([[UX15]]). Resta só a fase 2 ([[C3]]) | Média | 🔲 (fase 1 ✅ 14/12/2026, acabamento incluído · fase 2 pendente) |
| C3 | **Engine de previsão de cap hit para a fase 2 do [[C2]]** — estima o cap hit de cada jogador no ano seguinte simulando uma tabela ESPN provável quando a oficial não existir; insumo trocável do horizonte (`contract_horizon.py`). 5 questões em aberto para a diagnose (projeto de origem e transporte; previsto × oficial e a garantia de que o rollover real nunca o consome; tabelas históricas para backtest; quem muda de cap hit, já que a valorização só muda acima de um limiar; comportamento por estágio e chegada da tabela oficial) — ⛔ nenhuma arbitrada — MAN-C2-REFINE2 · **F1 feita 14/12 (MAN-C3-F1, read-only):** backtest 2025→2026 (único par histórico): ≈ 90% dos cap hits não mudam e repetir a tabela anterior não supera o piso — o engine existe para achar ~25 altas/ano; curva por posição estável, erro está no rank; liga 282 = 228 acima de limiar + 22 nunca + 32 no 2º ano de waiver/FA; isolamento mapeado (coluna, store, log de import, AppConfig, Optimizer); conversão ×1,2 em 8 sítios com 2 convenções; opções M/S/R/U/N/C e 10 decisões do owner · **F1B feita 14/12 (MAN-C3-F1B, read-only):** produção relativa medida nos mesmos 270 contratos — o método puro acerta 224 (piso 245) e erra a folha em $21,3/time; as médias com a tabela anterior acertam 234 e têm o melhor erro líquido ($5,8–8,6, pior $12–17); só em RB a produção ordena melhor que a tabela anterior; maior erro sistemático: 2º ano; sinal estável a partir da semana 13; fonte = endpoint de estatísticas do Sleeper (não documentado, não integrado); opções P0–P3 e 6 decisões do owner | Média | 🔲 |
| M8-PERM | Lottery: simulação aberta a owners + bloqueio server-side pós-oficial | Média | ✅ 23/04/2026 |
| T2-FIX | Picks Rd2+ sem dynasty value no preview/proposta de trade | Média | ✅ 24/04/2026 |
| T2-FIX-2 | Réplica JS pickFcSid em trades.html (fix estrutural — `/api/picks` pré-resolve dynasty_value) | Alta | ✅ 24/04/2026 |
| IR-CLEANUP | Remover seletor manual de IR no roster (sync Sleeper já é autoritativo) | Baixa | ⚠️ 04/08/2026 — **executado**. Argumento ficou mais forte com o [[OFF26-16]]: com o IR contando no cap, o toggle passou a **aparentar mexer na folha salarial** sem mexer em nada — de ruído inócuo a **controle enganoso**. Removidos endpoint, handler, os 2 botões e **a coluna `col-actions` inteira** (existia só p/ o toggle → `/` e `/team/<id>` agora têm a mesma forma de tabela) + CSS morto + import órfão de `MAX_IR`. **Preservados** `is_on_ir`, badge 🏥, `MAX_IR`, régua de cap e o banner de escalação (leitura, não controle). **Caveat de UX descartado** com motivo registrado. 5 em IR seguem em IR; 12 valores de cap idênticos. ✅ **smoke prod OK 04/08** — inclusive o **sync manual mantendo os 5 em IR**, que é a prova de que a autoridade do Sleeper funciona sem o toggle |
| OFF26-19 | **Jogador em IR no Ano 4 não aparece como candidato a renovação** — `renewal_candidates` deriva de `active_players` (herança do filtro de IR que o [[OFF26-16]] removeu das telas de cap; sobreviveu por ser pergunta de **contrato**, não de folha). O contrato expiraria **sem decisão registrada** e o salário seguinte sairia errado — dano silencioso, família do [[OFF26-11]]. Perfil de risco é justamente fim de contrato **+** lesão. **Dano hoje: ZERO, verificado** — a liga inteira está em ano 1 (50) e ano 2 (198), **nenhum no Ano 4**; o primeiro só existe depois de **2 rollovers**. Atemporal, porém: não caduca, está adormecido. **Correção exige F1 própria** (toca o fluxo de renovações; verificar se o filtro se repete em outras superfícies de contrato) — MAN-IR-CLEANUP | Baixa | 🔲 |
| OFF26-20 | ⛔ **`fa_waiver` está FORA de `_WAIVER_TYPES`** — os **37** jogadores cujo rótulo diz *"Waiver / Free Agent"* **nunca recebem a regra de waiver** (0,8 × ESPN no ano 2); caem sempre na valorização. **A hipótese "é cicatriz de importação" foi FALSIFICADA: há 5 em Ano 1** (Dike, Noel, Willis, Gadsden, Shough) com a bifurcação **pendente para o rollover de 18/08**. Dano hoje **zero por coincidência** (ESPN provisória = 1.0 ⇒ as duas regras dão $1) — mas **a ESPN definitiva entra em 18/08, o mesmo dia**, e com valor real o erro chega a −$6 em ESPN $20, **selado na sheet de 20/08**. ⚠️ **2º achado, independente e maior: a coluna PROJ do roster não é o que o rollover fará** — `Player.projected_next_salary()` usa `compute_salary_for_year`, que **reconstrói o contrato do zero e descarta o salário armazenado** (viola "o DB é autoridade sobre salário/ano"); diverge do rollover em **26 dos 248**, sempre superestimando, **+$62** no total e **+$18 num só jogador** (Omarion Hampton: tela $44, rollover $26). Os maiores erros são de **rookie**, não de waiver/FA. **Watson explicado:** $4 = `floor(0,8 × 6)` dentro da reconstrução; o rollover fará **$3**. **T5 — 3 funções de "próximo salário"**: as 2 do backend concordam, a da tela não. ⚠️ **F1B (05/08) INVERTEU a conclusão pela arbitragem contra o regulamento:** os **85** têm `drop` **e** reaquisição **REAIS** de 2025 no chain do Sleeper ⇒ pela **6.1** o contrato **recomeçou** (ano 1 em 2025, **ano 2 em 2026**), logo **`contract_start_season` está CERTO e `contract_year=2` está ERRADO**; a **6.8** só salvaria quem foi readquirido pelo **próprio** owner, e **73 foram por time DIFERENTE**. ⛔ **73 contratos receberão a REGRA ERRADA no rollover de 18/08** (valorização em vez de 0,8 × ESPN) e entram **selados** na sheet de 20/08 — e para esses **a TELA acerta e o ROLLOVER erra**; para os 21 rookies é o oposto. ⇒ **corrigir as TRÊS coisas: a tela, o DADO e o enum.** **Causa-raiz do vocabulário:** o rebuild **F8** grava `event_type` **dentro** de `acquisition_type` (`sync_sleeper.py:1217`) — **100%** dos `fa_waiver`/`fa_auction`/`free_agent` nasceram aí e **0%** dos `waiver`/`auction_draft`/`rookie_draft` ⇒ **acidente, não decisão** (e os 17 `waiver` que o owner validou são justamente os que o F8 não tocou). +A tela erra nos **dois sentidos** (Jeanty **−$12**), não "sempre para cima". ⚠️ **F1C (05/08) CORRIGE O CRITÉRIO da F1B: o discriminador é o CANAL de aquisição, não o time.** Regra do owner: **waiver (FAAB) CARREGA o contrato** para qualquer time; **FA (add grátis) entra SEM contrato** e vai a 0,8 × 1,2 × ESPN no ano seguinte. A distinção **nunca se perdeu** — vive em `sync_sleeper.py:911-915`, mapeando o `tx["type"]` da API (`waiver`→`fa_waiver`, `free_agent`→`free_agent`), e o `acquisition_type` bate com o último evento em **100%** dos 85. Censo pelo canal: **32 waiver = CERTOS** (carregam contrato legitimamente), **29 FA = ERRADOS** (é o grupo do prazo), **24 do leilão de 2025 = contagem errada mas SEM efeito em 2026** (valorização dá o mesmo número em qualquer ano ≥2; só pesa na renovação de 2029). ⛔ **"73 errados" CAI → são 29**; delta hoje **+$6**, a ESPN $10 **+$87**, a $20 **+$174** (o rollover **subcobra**). ⛔ **E o achado da F1 sobre `fa_waiver` INVERTE: estar fora de `_WAIVER_TYPES` está CERTO** (waiver carrega contrato ⇒ valorização), assim como `free_agent` estar dentro. Achado novo de sinal trocado: o enum **`waiver`** (17) está **dentro** e não deveria — **impacto 2026 zero** (todos em ano 2 ⇒ `next_yr=3`, a regra não dispara). **T4 — ambiguidade do 1,2 eliminada:** o fator é aplicado na **escrita** (`espn_pdf_parser.py:129`), então `0.80 × espn_ref_value` **já é** 0,8 × 1,2 × raw ✅. **Sobrevivem intactos:** os 21 rookies com tela errada, o Cap Projector × PROJ, e a `salary_history` vazia. **Indeterminado declarado:** os 5 `fa_waiver` em ano 1 (contrato nascido de claim — a 6.6 literal manda 0,8, a regra do owner sugere valorização). ✅ **VERIF (05/08) verificou os 34 nominalmente contra a API** (chain 2026→2025→2024, 1125 txs, 9 drafts; os 173 refs `tx:` resolvem todos): **34/34 abrem em 2025, ZERO em 2024** — a premissa da data **confirmada**. ⛔ **Mas o eixo do erro é OUTRO:** os **29 `free_agent`** têm o **dado** errado (`contract_year=2`→1) e os **5 `fa_waiver`** têm o **dado certo**, expostos pelo **enum** — **os 34 receberão valorização e os 34 deveriam receber 0,8 × ESPN REF, por causas opostas**. ✅ Pôr `fa_waiver` em `_WAIVER_TYPES` alcança **só os 5** (os 32 estão em `cy=2` ⇒ `next_yr=3`). ⛔ **O "+$6" é ilusão do ESPN provisório** (134/248 em ≤ 1.0; definitiva em 18/08): com ESPN real **32/34** divergem e o delta vai a **+$33** (ESPN 4) … **+$168** (20), **subcobrando**. **21 CORRIGIR** (com `tx:` + data), **3 CORRETO** (dado), **10 AMBÍGUO**. ⚠️ **Falsificação parcial: Kenny Gainwell** tem aquisição de **2024-11-27 pelo mesmo owner** que o readquiriu em 2025 — **6.8 literal**, e sob ela **o banco está CERTO**; **Jake Bates** é candidato mais fraco (dono intermediário). ⛔ **Jaylin Noel tinha contrato prévio** (leilão 2025, r2p17 $1, do próprio time) — refuta *"os 5 entraram sem contrato"*. **Aguardando aprovação nominal do owner; correção é prompt separado.** ✅ **CANAL (05/08-pt4) fecha a certeza: Gainwell resolvido pelo canal — `tx:1268069831555424256`, `type: "free_agent"`, sem bid, reconfirmado AO VIVO — e ENTRA: o grupo é 22.** A "6.8 literal" da VERIF cai (6.8 só existe no canal waiver); 21/21 reconfirmados `free_agent` um a um + invariante 225/225 waivers com bid × 661/661 FA sem. Correção = **`contract_year` 2→1, um campo só** ($28→$33 hoje, +$5); ⚠️ **vão canônico:** não há porta para `contract_year` fora do M2 — o prompt de correção a cria no molde M2 (escrita + `PlayerHistory`). **T4 (reconferência do vivo) bloqueada desta máquina — comando sqlite3 pronto no doc para o Render Shell.** — MAN-OFF26-20-F1/-F1B/-F1C/-VERIF/-CANAL | **Alta** | ⚠️ (implementado; resta smoke pós-deploy) |
| OFF26-21 | **Motor legado de `/cuts` perdeu a última função** — o bloco admin (abrir/lock/revelação/suprir) só sobrevivera por ser o **produtor de fallback da keeper sheet**, e o U7 tirou isso dele: virou motor sem consumidor, e é a única porta da UI capaz de abrir a janela grande por engano durante a urna (hoje mitigado por rótulo, não por trava). ⚠️ As **rotas** legadas continuam necessárias (motor da urna + rede de regressão) — o que se discute é a TELA — MAN-OFF26-10-SMOKE | Baixa | 🔲 |
| OFF26-22 | **A auditoria de keepers ([[OFF26-4]]) audita sheet PROVISÓRIA como se fosse definitiva** — `keeper_audit.build_sheet` ainda tem o gate `if not raw.get("revealed")`, mas desde o U7 `_build_keeper_sheet` devolve `revealed: True` **incondicionalmente**: o ramo virou **código morto** e o único bloqueio por falta de insumo morreu com ele. O estágio existe e está calculado — `build_sheet` só o **descarta** (junto com `stage_label`/`sync_timestamp`/`late_drop`). O veredito "liberada" sobre sheet provisória é liberação sobre dado que ainda vai mudar. ⚠️ O importador do [[OFF26-11]] **não** depende disso (lê o selo direto da fonte); o gap é da auditoria. Fix exige propagar `stage` sem mudar o formato que o núcleo puro + as 34 fixtures congeladas consomem — MAN-OFF26-11-F2 (Passo 0) → **MAN-OFF26-22** | Média | ⚠️ **CORRIGIDO 08/08/2026 — opção (b) do owner: roda e DESQUALIFICA o veredito.** Três estados: definitiva = idêntico a hoje · **provisória = `nao_qualificada`** (relatório completo, divergências listadas, **"ABERTURA LIBERADA" impossível**) · indisponível = bloqueio por falta de insumo **revivido** com condição que dispara. O carimbo viaja em `stage_meta` e `run_audit` o **remove antes** do núcleo — **34/34 sem editar teste nem fixture**. ⛔ Nenhuma segunda definição de "definitiva" (a fonte segue sendo `routes/cuts.py`). **Causa estrutural do bug achada:** a camada de leitura **não tinha teste nenhum** — agora tem 25. **286 verdes.** Falta a conferência em prod (PROC1) |
| UX1 | Redesign tabela de roster em /team/<id>: foto, badge acquisition PT-BR, dynasty inline | Média | ✅ 24/04/2026 |
| UX2 | Acquisition types PT-BR em telas restantes (admin, cap_projector, salary, salary_history) | Baixa | 🔲 (team_detail + roster ✅ via UX1+UX4) |
| UX3 | Fotos de jogadores em telas densas (team_detail, cap_projector) | Baixa | ✅ 24/04/2026 |
| UX4 | Macro compartilhada de linha de roster (HYBRID) — converge layout de /team/<id> e / com densidade estilo FantasyPros | Média | ✅ 24/04/2026 |
| UX4-b | Redesign de densidade e layout da página de detalhe de time (4 camadas + ESPN/Projeção em ambas telas) | Triagem | ✅ 24/04/2026 |
| UX4-c | Aperto visual final de /team/<id> e / (status bar + progress bar nova + espaçamento entre grupos + colgroup denso) | Média | ✅ 24/04/2026 |
| UX4-d | Tabela única de roster com pos inline (elimina cabeçalhos repetidos por posição) | Média | ✅ 24/04/2026 |
| UX4-e | Remover fundo pintado das rows por posição (preservar strip + cor no nome) | Média | ✅ 24/04/2026 |
| UX7 | Tema visual global mais claro (recalibragem da paleta dark) | Média | ✅ 24/04/2026 |
| UX6 | Revisão da largura máxima do container global da aplicação (~700px de ar lateral em monitor 1920px) | Média | 🔲 |
| UX5 | Redesign da seção Picks em detalhe de time (3 tabelas anuais com baixa densidade, coluna Notas vazia) | Média | 🔲 |
| UX8 | Densidade vertical do cap projector: foto **ao lado** do nome (não acima) — recupera densidade em telas 20+ jogadores (decisão owner: opção B, mock 15/06/2026). **F2 ✅ localhost:** flexada `.player-name-cell` (1 regra CSS, classe exclusiva → zero blast radius); "tag malformada" da F1 era falso positivo (artefato de Grep); 48/48 — MAN-UX8-REG/F1/F2 | Baixa/Média | ✅ 15/06/2026 (smoke de prod) |
| DATA-1 | Badges TRADE e REVISÃO removidos da macro de listagem (info pertence à timeline/admin, não à listagem) | Média | ✅ 24/04/2026 |
| T3 | Valores redraft do FantasyCalc no Trade Manager (modelo 3 — duas barras independentes dynasty + redraft) | Média | ✅ 27/04/2026 |
| T3-FIX-UX | Migrar barras dynasty + redraft de dual-fill (T2 pattern) para delta-pointing + corrigir overflow mobile + redraft no modal preview + descrição de trade em formato "de/para" 2-colunas + alinhamento vertical entre colunas (5 sub-iterações, owner-driven via screenshot mobile) | Média | ✅ 27-28/04/2026 |
| AUD1 | Auditoria estrutural read-only do codebase: 6 lentes de incidentes históricos (F1-only — achados viram itens próprios; Lente 6 = test drive do MAN-METH-REG) — MAN-AUD1-REG/F1 | Alta | ✅ 11/06/2026 (achados absorvidos: F11, F12, E4-d, M19, M20, DOC1) |
| PROC1 | Processo: gate de ✅ com smoke de prod exige confirmar que o hash deployado live é o commit validado (não basta commitado/pushado) — casos-âncora E1 + E4-a (927831a×97b90ed) — MAN-PROC1-REG/F1/DONE | Média | ✅ 23/06/2026 (Forma 1: regra afinada no bullet de gate da "Checklist de fim de sessão" do DEV_METHODOLOGY, transversal; robustez extra → PROC2; detalhe no archive) |
| PROC2 | Surfacear o commit deployado (`RENDER_GIT_COMMIT`) em superfície administrativa (provável `/admin`) — robustez além da disciplina do [[PROC1]] (follow-up da ressalva F1; é código). **Repriorizado Baixa → Média em 14/08/2026 (MAN-CLOSE-LOTE-14-08):** a sessão MAN-UX-BID0-F2 **não conseguiu provar o PROC1 por artefato servido** — o diff era só Python + templates autenticados, **nenhum arquivo público mudou** — e a confirmação degradou para **evidência circunstancial de restart**. Este item elimina a classe inteira de lacuna (prova direta, independente de o diff ter tocado arquivo público) — MAN-PROC2 | Média | 🔲 |
| OPS1 | Higiene do working tree local: `dynasty.db` aparece **modificado** a cada sessão (banco vivo de dev versionado como seed), **6 handoffs soltos** na raiz (1 modificado + 5 untracked) e **2 backups pré-[[O5]]** untracked. Decidir, item a item, o que vai para `.gitignore`, o que migra para pasta de archive e o que é **descartado** — o ruído hoje polui todo `git status` e todo diffstat de fim de sessão, que é o instrumento de conferência do push. ⚠️ **Registro apenas — nenhuma ação de limpeza executada** (`dynasty.db` é o artefato consumido pelo `fantasy_optimizer`/`predictor` **e** o seed do 1º deploy no Render: ignorá-lo tem consequência fora do repo e é decisão do owner) — MAN-CLOSE-LOTE-14-08 | Baixa | 🔲 |
| F11 | Rollover de season duplicado e divergente: `/api/admin/rollover/apply` (sem gate de etapas, sem check `rollover_done`, NÃO avança `current_season`) × `/api/offseason/rollover` (gated) — ambos vivos na UI; dupla execução incrementa contratos 2× — achado AUD1 Lente 2 | Alta | ✅ 12/06/2026 (prod LIMPO + fix Opção A + smoke prod OK) |
| F11-FIX-UX | Microcopy do card "Season Rollover (preview)" e do passo 2 do fluxo pré-temporada no /admin: linguagem de owner (prévia × aplicação real na Intertemporada), link p/ /offseason, sem nº de step e sem season hardcoded — carona da sessão F10 (padrão N1-FIX/T3-FIX-UX) | Baixa | ✅ 15/06/2026 (fecha junto com o [[UX9]] — sintoma do passo 2 eliminado pela raiz) |
| UX9 | Passo 2 do card "Ordem do Fluxo Pré-Temporada" (/admin) fragmenta em colunas. **F2 ✅ localhost:** body de cada passo envolto num `<span class="step-body">` (2 flex items: badge+body) → texto+link fluem inline em ordem; estrutural, não comprimento; local, zero blast radius; 48/48. Fecha o done do F11-FIX-UX quando passar em prod — MAN-UX9-REG/F1/F2 | Baixa | ✅ 15/06/2026 (smoke de prod) |
| F12 | `run_import` sobrescreve salary/contract_year a cada boot com CSV presente (dev local), sem SalaryHistory — reverte silenciosamente rollover/correções locais; coluna `salary_2025` hardcoded — achado AUD1 Lente 2 | Média | ✅ 15/06/2026 (bootstrap one-shot via flag `csv_bootstrap_done`; critério dev-local, sem smoke de prod) |
| F13 | Versionamento do cache do pool Sleeper (`.sleeper_players_cache.json`, ~15 MB, trackeado no git): mtime pós-deploy reinicia o TTL de 168h (frescor enganoso), cada refresh commitado incha a história, e em prod a raiz read-only (doutrina E1) faz a gravação do cache falhar silenciosamente → pós-TTL, todo load re-baixa ~15 MB da API. Cache em `dirname(DYNASTY_DB)` (volume, padrão E1) + gitignore + validade por carimbo `fetched_at` no conteúdo (não mtime) — achado colateral do smoke DP3-F2 — MAN-DP3-COMMIT/CLOSE/**F13-F1/F2/CLOSE** | **Alta** (janela: rookie draft ago) | ✅ 31/07/2026 (smoke prod OK sobre hash `2cd8de3`: recaptura = **287** (145 entraram, 142 atualizados, 6 saíram por corte), 2ª captura 0/0 sem novo download; board 287 c/ 12 do import ESPN, 6 valorados; busca/filtro no navegador; detalhe no archive; **pendência**: frescor sobreviver ao 2º deploy → próximo release) |
| F14 | Nomes do board de rookies (DP3) vêm do pool do Sleeper e perderam sufixos de geração (Jr./II/III) presentes na fonte ESPN — cosmético, **não** afeta identidade (resolvida por `sleeper_id`) — achado do smoke MAN-F13-CLOSE | Baixa (cosmético) | 🔲 |
| F15 | **Remover edição manual de picks** (obsoleta pós-[[S2]]) — o PATCH `/api/picks/<id>` e o modal ✎ do board nasceram quando o dono da pick podia divergir no Manager; desde o S2 o sync é autoridade. Achado MAN-UX20-F1: o ✎ aparece para TODOS (gate só server-side), falha silenciosa para não-admin (403 engolido). UI sai de carona no [[UX20]]; backend: conferir consumidores além do board antes de remover — **MAN-PICKEDIT-REG** | Média | 🔲 |
| F16 | **`project_next_salary` diverge do rollover quando não há ESPN** — sem `espn_ref_value`, a projeção devolve o salário atual e `apply_season_rollover` renova a $1 no ano 4 (medido: $29 × $1). Alcance hoje **zero** (nenhum ano 4; nenhum ano 3 sem ESPN acima de $1); primeira exposição possível no rollover de 2028. Pesa na coluna PROJ, no projector, no `/budget`, no cap projetado da `/league` e na fatia 1 do [[C2]], que não pode encadear a projeção sem herdá-la. ⛔ Regra correta e lugar do conserto não arbitrados — achado P3 da MAN-C2-F1, registrado por decisão do owner (MAN-C2-REFINE). **11/12 (MAN-C2-F2A):** o horizonte do C2 contorna o F16 (usa a cadeia do rollover, não a projeção); a barra fixa do planejador segue na projeção e pode divergir do horizonte nesses casos, documentado na seção do C2. **14/12 (MAN-C2-REFINE2):** a fase 1 do C2 tira o horizonte da tela; a fase 2 se apoia no engine [[C3]] | Baixa | 🔲 |
| E4-d | Matching frouxo nas portas do /auction: single-entry FA/rookie matcha player por nome exato sem resolver sid (guard E4-b ausente — classe órfão) + upload Excel matcha Team por substring `%name%` — achado AUD1 Lente 4 | Baixa/Média | 🔲 |
| M19 | Validação de pesos do lottery só existe no client (JS floor/mín-1); `_normalize_weights` aceita float/zero/negativo — POST direto exclui time do pool silenciosamente — achado AUD1 Lente 1 | Baixa | 🔲 |
| M20 | Descomissionar write-side da flag single-user: sync escreve `is_my_team` via `MY_OWNER_ID`; record_acquisition/bulk_register propagam; colunas + to_dict + check_team.py + mapeamento standings (offseason.py:312) — fora do escopo M17 (só consumidores); **bloqueado: depende de M17, hoje ⚠️ (aguardando smoke prod)** — achado AUD1 Lente 3 | Baixa | 🔲 (bloqueado) |
| DOC1 | CLAUDE.md "App Startup Sequence" desatualizada: `init_auth` listado antes de sync/backfill (código: depois, app.py:138) + sync/backfill são condicionais a `fresh_import` (app.py:61), não passos de todo boot — docs-only fix — achado AUD1 Lente 6 | Média (blast radius: doc carregada em toda sessão) | ✅ 12/06/2026 (seção reescrita contra o boot real, passo a passo com âncoras) |
| O3 | Split do improvements.md: ativo (cabeçalho + Status Rápido completo + seções 🔲/⚠️) + `improvements_archive.md` (seções ✅, movidas verbatim); migração no fim de sessão quando item → ✅ — MAN-O3-REG. **Estendido 08/08/2026 (3º arquivo):** o bloco `> Atualizado em:` do cabeçalho tinha chegado a **66 entradas / 114 KB = 22% do arquivo**, duplicando o log de decisões do devplan e o `git log` — o ativo passa a manter as **5 mais recentes** e o resto vive em `improvements_sessions.md` (verbatim). Junto, a **dívida de migração** foi quitada (3 seções ✅ que nunca saíram: OFF26-5, OFF26-6, F8). Ativo: **522 KB → 377 KB (-28%)**, Status Rápido **byte-idêntico**, zero conteúdo perdido — MAN-UX10-UX11-REG | Média | ✅ 11/06/2026 (esquema estendido 08/08/2026) |
| UX10 | **Fotos de jogadores desatualizadas** — alguns jogadores exibem a foto da temporada anterior (exemplo do owner: **David Montgomery**). Cosmético, **sem impacto em dados** (identidade segue por `sleeper_id`). F1 precisa **distinguir as hipóteses antes de qualquer fix**: (a) URL do CDN correta e **cache** (navegador ou CDN) servindo imagem velha; (b) URL **construída** com componente desatualizado (temporada, time) em algum ponto do Manager; (c) fonte da imagem **keyed por algo além do `sleeper_id`**. F1 pergunta também: **a construção da URL de foto existe em mais de um lugar** (templates, JS, Python)? — MAN-UX10-UX11-REG | Baixa | 🔲 |
| UX11 | **Quadro de trades não mostra o time atual do jogador** — F1 por transbordo da MAN-UX12-F1; F2 de carona 10/08 (MAN-UX11-F2): franquia NFL na linha dim do quadro, 1 linha de template, zero backend — MAN-UX10-UX11-REG/UX11-F2 | Média | ✅ 10/08/2026 (**primeira observação em prod no smoke do `20b346b` — MAN-ARC-BUSCA-DONE; ocorrência observation/provenance registrada: checks pré-push não valiam. Detalhe no archive**) |
| UX12 | **Busca de jogador + página de perfil enriquecida** (pedido do co-admin **Michel**) — registrado 08/08 (MAN-UX12-REG) com questão 0 explícita de sobreposição; **F1 08/08 (MAN-UX12-F1, read-only):** 3 dos 7 campos já existiam na página atual, spec do [[M10]] conferida viva, réplica de fonte refutada, F1 do [[UX11]] respondida de carona, [[UX10]] estreitado, depth chart/idade viáveis via pool — recomendação (b) **despachar**, confirmada pelo owner — MAN-UX12-REG/F1/REFINE | Média | ✅ 08/08/2026 (**ROTEADO — despachado em [[M10]] (busca) e [[O2]] (perfil, refinado in-place absorvendo campos 2+5 + F1 do MAN-O2-F1); sem escopo próprio remanescente. Registro + diagnose no archive**) |
| UX13 | **Timeline exibe `event_type` cru `contract_year_correction`** — os demais eventos têm label PT-BR + badge; este cai no fallback (`EVENT_LABELS[e.event_type] \|\| e.event_type`). Causa evidente, sem diagnose: a chave (escrita por `contract_year_correction.py`, OFF26-20-FIX) falta nos **dois** dicionários `EVENT_LABELS` copiados (`player_detail.html` + `salary_history.html` — réplica declarada no próprio comentário do template; o fix toca os dois). Display de 1 linha, **candidato a carona** — MAN-O2-B1-DONE. **CORRIGIDO DE CARONA 18/08/2026 (MAN-OFF26-32-F2, `96a2c46`)**: rótulo PT-BR + badge nos dois dicionários, cobrindo também `review_approved`; verificado em **render real** (badge "Correção de ano de contrato") e com teste que falha se as réplicas divergirem — aguardando conferência em prod | Baixa | ⚠️ |
| UX14 | **Time NFL de dropado com fallback no pool** — perfil do Waller exibe `—` porque `Player.nfl_team` está vazio (sync só atualiza rosterados). Hipótese registrada, NÃO arbitrada: fallback de LEITURA no pool ([[O2]] como precedente), sem persistir; pool sem time → `—` correto (FA real). F1 responde a réplica: entra na fonte única da Q1 da UX12-F1 ou vira 2ª fonte por tela? — MAN-ARC-BUSCA-DONE | Baixa/Média | 🔲 |
| UX16 | **Navbar transborda a viewport a ~860px** (`nav-right` / `btn-sync` / `nav-user-menu` / `nav-user-button`) — achado de carona da [[L3]]-FIX-UX, **pré-existente ao L3 e confirmado idêntico no controle** (mesmo transbordo com o CSS anterior ⇒ não é regressão). Só nessa faixa: a 390px e a partir de 1024px não ocorre. Corrigir **com validação pela sonda geométrica** — é o primeiro cliente natural do [[O7]] — MAN-L3-FIX-UX → MAN-L3-CLOSE-REG → MAN-UX16 → **MAN-CLOSE-LOTE-14-08** | Baixa | ✅ 14/08/2026 (**smoke visual do owner aprovado nas 3 faixas** — desktop, intermediária ~680–860 com hamburger + chip + Sync + avatar contidos, e mobile. Causa medida: a barra desktop precisa de **916px** e o hamburger só entrava em **≤768px** ⇒ **769–944px** transbordava; fix **CSS puro** — colapso passa a **1023px**, 1024+ intocado. ⭐ **1º cliente do gate [[O7]], que fechou o ciclo no sentido INVERSO:** a entrada saiu de `KNOWN_DEFECTS` **por indicação da sonda**, hoje vazio e com suíte **exit 0 sem máscara**. **Detalhe no archive**) |
| UX17 | **Paridade da barra de status: roster próprio × detalhe de time** — `/` mostra só salário usado/restante/% enquanto `/team/<id>` mostra cap atual, resto atual, **cap projetado + PROV**, resto projetado, dynasty, ativos, IR e quebra por posição. A tela que o owner mais abre é a mais pobre. Objetivo: mesma riqueza no roster próprio. **F1 mede antes de assumir** (a [[L3]]-FIX-UX já derrubou uma premissa dessa família — a macro do card **não** era compartilhada): (a) a barra do detalhe é macro compartilhável ou markup próprio? (b) o render de `/` já tem os dados ou precisa do `compose_budget` — e a que custo de query, já que hoje ele não consulta `ESPNImportLog` nem `rollover_done`? (c) gate de fase e tags PROV valem idênticos? Parente do [[UX4]] (tabela já convergida entre as duas telas) — **MAN-L3-CLOSE-REG** | Média | 🔲 |
| UX18 | **Bid Máximo inviável ($0 com vagas abertas) não acende alerta** — e a flag canônica **não captura o estado**. ⛔ **Premissa do prompt REFUTADA por medição:** `insufficient_budget` é `usable < 0`, e o caso do owner (folha 198 · 3 vagas · min $2 · **BID $0**) dá **`False` nas DUAS flags** — ler a flag canônica, como o prompt pedia, deixaria o caso **pior**. Predicado correto medido: `empty_spots > 0 and usable < MIN_SALARY`. **3 limiares divergentes** para a mesma grandeza (cap_projector JS `< 0`/`< 10` · `/league` template `<= 0` ×2 · keeper sheet e auditoria **sem alerta**), nenhum deles correto — e o `<= 0` da liga produz **falso positivo** em roster cheio a $200/0 vagas (caso Miller Time!). ⚠️ **Fix NÃO implementado de propósito:** a restrição do próprio prompt manda reportar antes de criar variação — a flag nova é decisão do owner (recomendação: `salary_engine.draft_budget`, onde `over_cap`/`insufficient_budget` já moram, 1 linha + teste, 7 consumidores herdam) — MAN-UX-BID0/MAN-UX-BID0-F2 → **MAN-CLOSE-LOTE-14-08** | Média | ✅ 14/08/2026 (**smoke do owner aprovado nas DUAS direções** — o alerta acende no cenário simulado do `/cap_projector`, com o banner explicativo, e o card do **Miller Time!** na `/league` deixou de pintar vermelho. Flag canônica `cannot_fill_roster` **aditiva** no `draft_budget` (`empty_spots > 0 and usable < MIN_SALARY`; 9 chaves antigas intactas; **engine 54→62 testes**, com as 3 fronteiras da diagnose); os 4 limiares inline saíram das telas, **amarelos informativos ficam**; auditoria ganha **aviso** no canal existente (⛔ nenhuma 5ª classe; 34 fixtures intactas) e keeper sheet só no **payload** (CSV byte-idêntico). Gate [[O7]] exit 0; **535 testes verdes**. **Detalhe no archive**) |
| UX19 | **Selo PROV falso nas grandezas CORRENTES da `/league` pós-rollover** — `bid_provisional = not espn_final` é calculado contra `season + 1` ([league.py:138](routes/league.py#L138)); assim que o rollover vira a season, a consulta passa a perguntar por uma tabela ESPN de **2027**, que não existe ⇒ `True` — e o ramo pós-rollover da macro recebe `prov=bid_provisional` ([league.html:82](templates/league.html#L82)), marcando **PROV** justamente nos números que acabaram de nascer da tabela DEFINITIVA. ⚠️ Só a `/league`: no `/team/<id>` os dois selos vivem **dentro** do `{% if show_projection %}` ([team_detail.html:52-65](templates/team_detail.html#L52-L65)) e somem junto com a projeção; o `/cap_projector` lê `espn_is_final` por jogador e degrada para `None` (sem selo). Achado de auditoria da MAN-DP-PREFLIGHT-1808 — aparece **em 18/08**, no dia em que o selo deveria sumir. Cosmético (nenhum número muda), mas contradiz o evento do dia na tela de planejamento. Parente do [[L4]] (o outro efeito colateral do gate que só fecha) — MAN-DP-PREFLIGHT-1808/**MAN-OFF26-25** | Baixa | ⚠️ **CORRIGIDO DE CARONA 14/08/2026** no [[OFF26-25]] (decisão do owner: o helper único passa nos 4 sítios, e o UX19 fecha junto). `bid_provisional` passou a ser `show_projection and not espn_final` nas **duas** rotas — o selo qualifica o número **projetado**, e pós-rollover não há projeção para qualificar. Coberto por `cap_projetado_test` (27) + o gate visual do [[O7]]. **Falta a observação em 18/08**, no dia em que a projeção fecha — é a mesma janela do OFF26-25 |
| O7 | **Sonda de validação visual como ferramenta permanente** (`tools/`, molde do [[O5]]): Playwright medindo **colisão / transbordo / overflow** + **assinatura de anatomia** para estruturas repetidas. Nasceu descartável na [[L3]] e pegou **dois** defeitos que suíte de unidade e leitura de HTML não pegam. **F1 decide:** cobertura inicial de páginas, larguras canônicas (incl. a **real de produção** e mobile), como servir as páginas (hoje é `file://` com HTML salvo do test client) e a ancoragem do gate (sessão que toca CSS/template roda a sonda antes do push — precedente do `backlog_audit.py`). Primeiro cliente: [[UX16]] — **MAN-L3-CLOSE-REG** | Média | ✅ 13/08/2026 (`tools/visual_probe/` + gate mecânico no CLAUDE.md; **demonstração bidirecional**: suíte verde `exit 0` em ~20s × controle `--css` pré-FIX-UX `exit 1` com **37 colisões @1280px**. 28 testes do núcleo puro. Mecanismo defeito conhecido × regressão nova se provou na estreia — corrigiu a lista de culpados do [[UX16]] de 4 p/ 5 **pela medição**. **Detalhe no archive**) |
| UX15 | **Jogador pré-selecionado na página de trade** — o botão do perfil ([[M14]]) já leva os dois times; falta o jogador chegar marcado. Refinamento do campo 3 do [[UX12]] (archive); provável F2 direta, a confirmar réplica (quantos caminhos de entrada têm pré-seleção?) — MAN-ARC-BUSCA-DONE · **14/12 (MAN-C2-F2C):** quando feito, os links "Montar troca com X" do planejador do [[C2]] passam a levar também os jogadores que chegam e os que saem · **⚠️ 14/12 (MAN-UX15):** `player_a`/`player_b` repetíveis, validados no servidor pelo molde das picks (jogador alheio ignorado em silêncio); entram pelo planejador (quem chega e, com uma única origem, quem sai) e pelo perfil do jogador  · **✅ 14/12 (MAN-UX15-CLOSE):** smoke de prod do owner sobre o `277b33c` | Baixa | ✅ 14/12/2026 (smoke de prod do owner — link do planejador com chegada e saída marcadas, só chegada, perfil do jogador, `/trades` pelo menu sem nada marcado; **detalhe no archive**) |
| UX20 | **Board global de picks ilegível quando a ordem do round difere da ordem das linhas** — as linhas são ancoradas por **owner** e as colunas por **round**, com a posição da pick só na badge `#N`; quando a ordem de um round não coincide com a ordem das linhas (caso real 2026: no Round 2 a segunda célula de baixo para cima é a pick **#5**, não a #2), a leitura vertical da coluna induz uma **sequência falsa** e o owner precisa varrer as 12 badges para reconstruir a ordem. **Direções candidatas registradas e NÃO arbitradas** (a escolha é entregável da F1): (a) inverter o eixo (coluna do round ordenada 1→12, célula mostra o dono atual) · (b) toggle "por time" × "por ordem de draft" · (c) visão linear complementar por round (1.01…N.12) sem remover o board · (d) o que a F1 achar superior. F1 pergunta de onde vem a ordem de cada round (projeção do lottery no R1 × critério dos demais — [[M16]]) e **se a marcação do board tem réplica** (outras telas que rendem picks, chips do trade manager, seção Picks do detalhe de time). ⛔ O redesenho **não pode criar leitura própria de ownership** — [[S2]]/`board_mirror` é a fonte canônica. Distinto do [[UX5]] (outra tela, problema de densidade e não de ordem). **F1 17/08 (MAN-UX20-F1, read-only):** ⛔ **premissa central REFUTADA** — as linhas **não** são ancoradas por owner, são ordenadas pelo **`pick_number` projetado do R1** ([picks.py:68](routes/picks.py#L68)) ⇒ o board **já é** a visão "por ordem de draft" **do R1**, e a causa é **R1 × R2/R3** ([[M16]]: sorteio × classificação invertida), divergindo só nas 6 posições do lottery — reprodução mecânica do board 2026 na seção (linha 2 = R2 **#5** ✅ confere; ⚠️ *"de baixo para cima"* estava errado, é de cima para baixo) e **R2 ≡ R3 por construção**. Ordem **já chega estruturada** na rota (re-key puro, zero query nova); ⚠️ **`board_mirror`/[[S2]] não é consumido pelo board** (é sync — a autoridade em render é a linha `Pick`). ⛔ **Janela de observação fecha em 18/08:** pós-rollover `proj` fica **vazio** e o board perde **todas** as badges. Réplica: só o `/trades` compartilha a fonte (e é **mais rico** — `~#` × `#`); `/team/<id>` e a proposta não têm projeção; **órfão já existente**: `/picks/lottery/<season>` é a linear do R1 **sem link a partir do board**. Achados fora da lista: **célula = link de trade** ([[M9]]-FIX), `✎` **sem gate de admin** no template (403 silencioso), "3 rounds" **triplicado** (py/JS/CSS), `resetPick()` morto. **Recomendação (d): (c) enxuta** — rotular a origem da ordem no cabeçalho de cada round (ataca a CAUSA, 1 linha) + bloco linear de 2 ordens + fechar o órfão de navegação; **(a) rejeitada** (o eixo já está invertido para o R1 e uma ordem de linhas não serve aos 3 rounds) — **decisão do owner** **F2 17/08 (MAN-UX20-F2) — direção (e) do owner CONSTRUÍDA:** o board virou **3 colunas lineares por round**, cada uma já na ordem das picks daquele round; célula = **`R.PP`** · **time atual** · **`via <original>`** quando trocada · **⇄** discreto (o link de trade do [[M9]]-FIX preservado, só migrou da célula inteira para o ícone). Cabeçalho **rotula a origem da ordem** (*Sorteio* × *Classificação invertida*) — a peça que ataca a causa. **Clique realça** as picks do time nas 3 colunas (toggle, cor de destaque); o **verde de "minha" continua visível por baixo** (arbitragem do owner: duas cores). Transformação `round_centered` é **re-key puro na rota**, ⛔ `_build_pick_projections` **intocada**. **Sem `✎`** — modal e handlers removidos do cliente (rota PATCH segue viva, é [[F15]]); `resetPick()` morto removido junto. Macro única para os 3 rounds + JS sem o passo fixo de 4 + CSS `.picks-matrix*` **deletado** ⇒ a triplicação do "3 rounds" **caiu para 1 sítio**. Sonda do [[O7]] **reapontada** (`.picks-matrix` não existe mais → `.picks-order-container`). ⚠️ **Um valor da validação do prompt estava errado** (`1.05` é *Trust The Process*, não *Cangaceiros* — banco confere). Smoke de **navegador real** verde (realce 6/6, verde preservado, toggle, filtro, ⇄ sem disparar realce, zero erro de JS); gate [[O7]] exit 0; 10 suítes OK. ⚠️ **Falta smoke de prod** — MAN-UX15-REG/MAN-UX20-F1/**MAN-UX20-F2** **FIX1 17/08 (MAN-UX20-F2-FIX1, CSS puro):** densidade e alinhamento, **medidos em 13 larguras antes de tocar o CSS**. Linha quebrava em 2 (alturas de 65 a 135px) por falta de `min-width: 0` no item flex — sem ele o ellipsis não age; com `nowrap` + ellipsis a altura virou **32px única** e a seção caiu de **953px → 492px** (12 × 3 numa viewport desktop). O **"via" cede espaço antes do nome do time** (`flex: 0 8 auto`) e o `title` da linha guarda o texto inteiro. ⭐ **A causa do desnível NÃO era o cabeçalho** (hipótese refutada: os 3 têm 36px em toda largura) — era o `flex-wrap` derrubando uma coluna inteira para a linha seguinte a partir de 900px; o container virou **grade `repeat(auto-fit, minmax(260px, 1fr))`**, que alinha topos por construção. ⛔ `auto-fit`, **não** `repeat(3, …)`: a triplicação que o F2 quitou não volta. Regressão zero no smoke de navegador, gate [[O7]] exit 0, suítes e auditor verdes **FIX2 17/08 (MAN-UX20-F2-FIX2, CSS puro):** ⚠️ **o drift do owner NÃO reproduz em headless** — medido em ponto flutuante (o FIX1 media arredondado): 31,750px idêntico nas 36 linhas, drift 0,00, em dpr 1/1,25/1,5, e altura **natural** uniforme mesmo nas linhas com emoji. ⇒ corrigido o **mecanismo**, não a instância: `min-height` é **piso, não trava** — quem decidia a altura era o conteúdo, que **difere por coluna** (a distribuição do `via`), e basta outra métrica de fonte para uma linha crescer e o erro **acumular até a 12ª**. Agora `height: 38px` + `box-sizing: border-box` + `overflow: hidden`: nem conteúdo nem estado mexem na altura (medido: normal, `is-mine` e `highlighted` **todas em 38,000px** — estado só muda COR, borda sempre 1px, realce por `box-shadow` que não ocupa layout). Densidade 32 → **38px** com tipografia um passo acima; seção termina em **813px** ⇒ 12 × 3 + cabeçalhos numa viewport de 900px sem rolagem interna. ⭐ **O gate do [[O7]] bloqueou o push com 81 transbordos a 390px** — item de grade tem `min-width: auto` (= min-content) e o `nowrap` virou piso da trilha (370,7px dentro de 358px); fix `min-width: 0` no `.draft-order-column` (o FIX1 pôs nos itens de texto e **faltou no item de grade** — o gate cobriu o vão). Drift 0,00 nas **14 larguras** varridas; regressão zero; suítes e auditor verdes **✅ FECHADO 17/08 (MAN-UX20-DONE): smoke de produção aprovado** sobre o hash live `70a73bf` **conferido antes do smoke** (gate [[PROC1]] cumprido — o diff toca `static/style.css`, artefato público servido). Aprovados: layout de colunas por round, densidade 38px, ⭐ **a linha `.12` das 3 colunas alinhada no navegador onde o drift era observado** (a prova que faltava — o FIX2 travou a altura por construção **sem conseguir reproduzir** o drift localmente), realce + verde de "minha", ⇄ com pré-seleção, filtro, e dados do R1 conferindo com a referência da liga. ⚠️ A divergência local × prod vista no smoke local **não é item aberto**: o `dynasty.db` do repo é **seed defasado**, não espelho do vivo — prod é a superfície canônica e confere. A parte de **UI** do [[F15]] fechou de carona (resta só a rota PATCH de backend); o órfão `/picks/lottery/<season>` **segue sem link** (a direção (e) substituiu a candidata (c) que o previa). Detalhe migrado para o archive ([[O3]]) | Média | ✅ |
| UX21 | **Página do lottery sem porta de entrada a partir do board de picks** — `/picks/lottery/<season>` existe e é **rica** (ordem do R1, pool de bolinhas, hash de auditoria, histórico de re-runs — a camada [[M8]]), mas **não é alcançável por link**: quem não sabe a URL não chega. ⚠️ A assimetria é medida: a tela de auditoria tem *"← Voltar ao Picks"*, então **o caminho de volta existe e o de ida não**. Achado da F1 do [[UX20]] (archive); ficou **deliberadamente fora do escopo** porque a direção (e) escolhida pelo owner substituiu a candidata (c), que o previa — registrado no fechamento MAN-UX20-DONE para não se perder. **Escopo candidato, NÃO arbitrado:** link a partir do board, sendo o candidato natural o **cabeçalho do Round 1** — que o F2 do UX20 já criou e que já rotula *"Sorteio (lottery)"*, ou seja, a infra do link **já existe** e o texto já nomeia o destino; a forma final é decisão de implementação. ⏳ **Timing (consideração do owner, 17/08):** implementar quando o link tiver **destino vivo** — o lottery de 2026 perde relevância no rollover e o de 2027 só nasce com o próximo sorteio. **Sem prazo** — MAN-LOTTERYLINK-REG | Baixa | 🔲 |
| UX22 | **Board de picks vazio quando a season não tem ordem — visão de INVENTÁRIO** — pós-ocultação das consumidas ([[OFF26-29]]), 2027/2028 mostravam só *"ordem ainda não definida"*: a POSSE existe inteira na tabela `Pick`, e na semana mais movimentada de trades a página não respondia *"quantas picks tenho, de quem, em que rodada"* (feedback do owner 18/08, com print). **F2 na mesma janela:** season com picks e SEM ordem renderiza **inventário por rodada** — célula reusa a anatomia do board [[UX20]] (dono atual, `via <original>` na trocada, `data-team-name` ⇒ **filtro e realce funcionam de graça**), **SEM número de posição** (ordem não se inventa; lista sai por nome do dono — alfabética é visivelmente não-draft), chips de **contagem por time** e o aviso antigo **encolhido** para uma linha dentro da visão; season COM ordem → render ordenado intacto (a visão sai de cena sozinha quando `round_centered` ganha as rodadas). Rota = transformação de leitura pura; lottery/classificação e Lottery Odds intocados; consumidas fora por herança do predicado. `picks_inventory_test.py` (5: posse+proveniência, gancho do filtro, contagem×tabela, consumida fora, **ordenado intacto** via fixture de standings); smoke real na cópia do ensaio: 72 células = 72 picks da tabela, chips 72/72, 2 seções de inventário; gate [[O7]] **exercido, exit 0** (diff toca template). ⚠️ **ID: o prompt pedia UX21, ocupado** (porta de entrada do lottery, 17/08) — nasceu UX22, colisão registrada (precedente UX15→UX20) — MAN-UX21-REG-F2 | Alta (semana de trades) | ✅ 19/08/2026 (smoke de prod do owner — inventário de 2027/2028 com as contagens da liga real; **detalhe no archive**) |
| UX23 | **Cap Projector mirava `current+1` sem consciência de fase — pulou para 2027 no meio da janela da auction 2026** — pós-rollover o título virou "2027", banner *"ESPN não importados"* (verdade para 2027, **pergunta errada**: 2026 está travada), Δ +$0 em toda linha (re-projeção do já-valorizado contra a MESMA tabela — não é erro de cálculo, é a pergunta errada), **board DP1 VAZIO** (pedia `in_class` de 2027; o store só tem 2026) e **cadeia DP2 ignorando rookie em silêncio** (`adj None` → `continue`). **F1 (18/08):** alvo derivado inline em **6 sítios** (3 rota + 3 template/JS), zero helper, zero gate de fase (a `/league` tem; o projector não); ⭐ a base correta **já existia** — modo D9 `compose_budget(projected=False)`. **F2 (mesma janela; decisões do owner: sinal = evidência AuctionLog, colunas saem, título explicita o modo):** helper único **`planning_target_season()`** em models — `current+1` pré-rollover · `current` pós-rollover com auction pendente · `current+1` com **≥3 `fa_auction`** da corrente (calibração do Code, documentada: leilão real entra em LOTE; 1-2 registros = teste avulso que não pode virar a chave na janela 20-24/08); os 6 sítios consumem o helper (títulos e `SEASON_PROJ` **vêm do servidor**); modo corrente: colunas Sal-próximo/Δ **saem**, POST `/budget` com `projected:false` (D9 — parâmetro que já existia), tag "FOLHA CORRENTE · AUCTION 2026" no título; banner/badges/DP1/DP2 **voltaram sozinhos** pela mudança do target (zero lógica nova). `planning_target_test.py` (12: 3 fases, limiar 2×3, rookie_draft não conta, outra season não conta, payload mode, board de fase, **guardas AST anti-réplica** rota+template). Smoke estado-de-prod: título 2026 + tag, `espn_status=final`, board 251 (287 in_class − 36 draftados), DP2 somando, budget corrente == GET; **fixture pós-24/08 (3 fa_auction): volta a 2027/projetado sozinho**. Gate [[O7]] exit 0; 9 suítes + `template_js_test` verdes — MAN-UX23-REG-F1/**MAN-UX23-F2** · **14/12 (MAN-C2-F2B):** o ramo "auction realizada → `current+1`" foi substituído pela regra do [[C2]] fase 1 (alvo pelo import ESPN do ano seguinte) | Alta (janela 20-24/08) | ✅ 19/08/2026 (smoke de prod do owner — título 2026 + FOLHA CORRENTE, banner verde, board DP1 populado, DP2 somando; **detalhe no archive**) |
| UX24 | **Colunas "Proj `current+1`" do roster e do detalhe de time pós-rollover** — carona da F1 do [[UX23]] (mesma família, superfície diferente): [roster.html:130](templates/roster.html#L130) e [team_detail.html:123](templates/team_detail.html#L123) exibem "Proj {{ g_current_season + 1 }}" = **Proj 2027** agora, com a mesma semântica de Δ≈0 (re-projeção do já-valorizado). Menos grave que o projector (coluna informativa, não ferramenta de decisão) e **fora do escopo do UX23-F2 por restrição do prompt**. Candidato natural: mesmas peças do UX23 (`planning_target_season` + esconder/rotular em modo corrente) — ⛔ não arbitrado — MAN-UX23-F2 (registro de carona) | Baixa | 🔲 |
| UX25 | **Hub: excesso de roster invisível — "Slots livres 0" igual para cheio-exato e ESTOURADO** — feedback do owner (19/08): com os rosters inflados pelos 36 rookies, times com jogadores demais não viam obrigação nenhuma de corte antes de 20/08. **F1-rápida (mesma sessão):** truncamento confirmado — `empty_spots = max(0, MAX_ROSTER − N)` em [salary_engine](salary_engine.py) engole o excesso; **limite canônico = `MAX_ROSTER=22` ATIVOS** (regulamento 1.3, IR até 2 **fora da conta** — mesma régua de composição do [[OFF26-16]]; fonte adotada: a constante do engine, zero literal novo; settings do Sleeper corroboram). **F2:** card ganha a faixa **"⚠️ Cortar ≥N jogador(es) até 20/08"** com a contagem visível **"X/22 ativos (+K IR)"** — `cut_needed = max(0, ativos − 22)` como campo NOVO do card ([league.py](routes/league.py)); ⛔ réguas de cap/bid **intocadas** (o `slots` truncado continua o mesmo — teste dedicado prova), cap negativo segue no alerta próprio, time no limite/abaixo = zero ruído. `roster_excess_test.py` (5 — a função de card é pura); smoke na cópia inflada: **3 cards com obrigação (24/22→≥2, 26/22→≥4, 27/22→≥5)** batendo 3/3 com a query; ⭐ **âncora Trust The Process conferida dos DOIS lados: 26 ativos → "cortar ≥4" — e o Sleeper AO VIVO diz os mesmos 26** (MellowBR 22, regular). Gate [[O7]] exit 0 (diff toca league.html + style.css). ⚠️ O literal "até 20/08" morre com a janela — remoção/generalização fica para o pós-cortes. **-b (19/08, MAN-UX25-b): a MESMA obrigação, VIVA no cap projector** — item "Roster" na barra sticky, recalculado **pelo POST `/budget` que já roda a cada toggle** (F10: o servidor conta — ele conhece `is_on_ir` — o JS só exibe; limite vem no payload, zero hardcode): `X/22 ativos (+K IR)` discreto quando regular (✓), **"· cortar ≥N" em alerta** quando o CENÁRIO excede, contando para baixo até regularizar; rookies do cenário **ocupam vaga de ativo**; "Spots vazios" mantido com o significado de auction (0 truncado é verdadeiro; o indicador novo ao lado desambigua — decisão de menor mudança, reportada). Campo `roster` **aditivo** no payload; D9/`budget` intocados (teste prova folha 125 com IR e `empty_spots` seguindo truncado). +4 testes (9 na suíte); smoke Trust na cópia: **26/22 cortar ≥4 → toggla 4 → ✓ → volta → reaparece**; rafaelferreirap `+1 IR` fora da conta; Pitbull 22/22 neutro — MAN-UX-NEXT-REG-F2/**MAN-UX25-b** | **Crítica** (prazo 20/08) | ✅ 19/08/2026 (smoke de prod do owner — Hub com as faixas de obrigação E o indicador vivo no projector; **detalhe no archive**) |
| UX26 | **Badge PROV em rookies já CONTRATADOS (salário real rotulado de provisório)** — print do owner (19/08): Cooper e Douglas, Ano 1/4, rookie_draft, com PROV no projector. **F1-rápida:** derivação **única** ([salary.py](routes/salary.py) `espn_is_final` do `EspnValueStore` → JS `=== false`), **sem réplica por-jogador** (os outros `tag-prov` são semânticas distintas: table-level da liga, estágio de sheet, "PROTEGIDO"); ⭐ **causa-raiz MEDIDA e é outra que a suspeita do prompt**: não é o clear do passo 5 (o badge lê `EspnValueStore`, não `RookieEspnValue`) — é o **`record_acquisition` → `set_espn_value` com default `is_final=False`** ([models.py:428](models.py#L428)): o reparo OFF26-26 gravou as rows do store carimbadas provisórias mesmo com o valor vindo da tabela definitiva. **F2:** critério semântico verdadeiro — `models.contracted_player_ids(season)` (evidência AuctionLog, família OFF26-29/UX23, fonte única com guarda anti-réplica): **contrato gravado na season corrente NUNCA exibe PROV**; decisão calculada no servidor (`espn_prov` no payload), JS só exibe; `espn_is_final` segue como dado CRU intocado; caso legítimo (provisório sem contrato) preservado. `espn_prov_badge_test.py` (6); smoke nos 12 times da cópia: **0 contratados-2026 com PROV, 241 legítimos preservados** (o 241 é artefato do boot local — em prod a definitiva carimbou os veteranos); âncoras Love/Cooper/Douglas/Price limpas. Gate [[O7]] exit 0; `template_js_test` verde — MAN-UX26-REG-F1F2 | Média | ✅ 19/08/2026 (smoke de prod do owner — Cooper/Douglas/Love sem PROV; **detalhe no archive**) |
| UX27 | **Renomear exibição "FA Auction" → "Auction Draft"** — ESCOPO ESTRITO DE DISPLAY: telas, banners, painel /offseason, runbooks/docs. ⛔ Identificadores de dado FICAM (`entry_type`/`acquisition_type` `fa_auction`, predicados [[UX23]]/[[OFF26-29]], `salary_engine`) — contratos internos intocados. F1-rápida (grep, 19/08): **~42 ocorrências de exibição** fora do backlog — auction.html (abas, cards, tooltips), admin.html, draft_import.html, offseason, runbooks. ⚠️ Colisão de vocabulário a rotular de forma inambígua: `auction_draft` é o **Startup Auction de 2025** — o nome novo do leilão anual não pode embaralhar os dois — MAN-SESSION-CLOSE-1908 | Média (idealmente antes de dom 24/08) | 🔲 |
| UX28 | **Arquitetura das superfícies de time: destino do clique no Hub + quantas telas de time precisam existir** — feedback do owner (19/08): ao clicar num time na `/league`, a página mais útil seria o **cap projector daquele time** (a ferramenta de decisão da janela), não o detalhe atual; da chegada, três saídas — voltar ao Hub, propor trade com o time, ver o roster completo. A conversa expôs a questão maior: **três superfícies exibem informação de time** (`/` com `?team=`, `/team/<id>`, `/cap_projector`) com sobreposição crescente entre as duas primeiras — o owner questiona se todas precisam existir e qual o papel de cada uma. ⚠️ **Duas premissas do enunciado já medidas no registro:** (a) `/` **não é** "roster próprio" — aceita `?team=` e renderiza qualquer time ([roster.py:56-73](routes/roster.py#L56-L73)), logo a sobreposição é entre **duas visões de roster por time** (a mesma imprecisão que a F1 do [[UX17]] já anotou); (b) o projector **não é deep-linkável por time** — a página ignora `request.args` e pré-seleciona só `current_user.team_rel` ([salary.py:59-70](routes/salary.py#L59-L70)), com troca por `<select>` ([cap_projector.html:23](templates/cap_projector.html#L23)); a **API** já é por time (`/api/cap_projector/<team_name>`), então falta um parâmetro de página — pequeno, mas é código, não troca de `href`. **F1 = inventário das três superfícies** (o que cada uma mostra, quem a usa, o que só existe nela); **desenho-alvo é decisão do owner pós-F1** (⛔ manter × aposentar não arbitrado aqui). ⚠️ **Gate de calendário: F2 só depois de 24/08** — janela de auction/trades em curso e o projector recebeu **três** mudanças em 19/08 ([[UX23]], [[UX25]]-b, [[UX26]]) — MAN-UX28-REG | Média | 🔲 |
| OFF26-23 | **Ano de contrato do rookie 2026 × rollover × passo 5** — pergunta do owner a 7 dias do draft: o rookie entra e PERMANECE Ano 1? **F1 10/08 (MAN-OFF26-23-REG-F1):** a ordem segura existe mas **não é imposta por código** — o `draft_import` não tem gate de `rollover_done`; importar o draft ANTES do rollover incrementaria todo rookie p/ Ano 2 (varredura cega, `offseason.py:686`). **Roteiro seguro da semana entregue na seção** (rollover 18/08 ANTES do import do draft; passo 5 só pós-24/08 — validado: nada o lê além da UI, e o clear precoce zeraria os salários do próprio import). Gainwell = mesma manifestação, raiz distinta (canal, não ordem) — MAN-OFF26-23-REG-F1/-F2/**-FIX** (SyntaxError no JS da /offseason pego pelo smoke do owner — string quebrada na edição gerada; fix de 1 linha + `template_js_test.py` como guarda permanente) | Alta (semana 17→24/08) | ⚠️ 10/08/2026 (**gates + fix no ar — smoke prod pendente**, gate [[PROC1]]) |
| OFF26-24 | **Script de população do board da liga fantasma** — decisão do owner 10/08 (reverte o adiamento p/ 2027): Playwright headed na máquina do owner, perfil dedicado logado, ⛔ guarda de nascença `league_id 1389725099556372481` + ⛔ API interna vetada (a descoberta do `draft_id` usa a API PÚBLICA da liga, a mesma do OFF26-4). **Cowork segue plano A** até o critério: 12/12 em ensaio + auditoria OFF26-4 zerada + zero intervenção + RESET exercido, **até 19/08** — sem isso, 2026 roda Cowork e o script vai a 2027. F1 10/08 (sheet JSON sem sid → export do `build_sheet`); **ensaio 11/08** (spec de seletores; achado: o cliente MENTE — comando via DOM, **verdade via API**); **F2a 11/08 (MAN-OFF26-24-F2a):** `tools/phantom_board/` — núcleo puro + guardas de nascença + `validate` read-only + `designate` ponta a ponta + endpoint `keeper_sheet_export`; 30→35 testes; **-F2a-FIX 11/08**: guarda de identidade refeita POR CONSTRUÇÃO (URL×draft_id derivado — a página do draft não exibe o nome da liga) + espera de login na 1ª vida do perfil (JOIN DRAFT proibido); `validate` já VERDE em execução real (18/18, $176) — MAN-OFF26-24-REG-F1/**-F2a (FECHADA: Cam Ward assentado via API; validate 19/19)/-F2b** (populate por time + --all retomável; idempotência PRIMEIRO — a lição da F2a; bloqueado_teto = resultado; auditoria OFF26-4 como juiz; **FIX8: assentamento ASSÍNCRONO** — lag real da API >5min (Josh Allen) matou o poll bloqueante; reconciliação por time c/ teto 300s + reload no meio (hipótese do cache por visita, telemetria decide) + `assentado_local_api_atrasada`; 87 testes) (**FIX9 12/08:** campanha real — abort de time deixava o MODAL aberto → TimeoutError cru no time seguinte; higiene de estado em TODO abort + verificação defensiva pré-clique + populate sem traceback cru (abort padrão de time E de campanha); anti-homônimo passou a exigir NOME — a busca do Sleeper é fuzzy: "Malik Willis" devolvia Malik Williams ×2 + Hajj-Malik Williams QB, FAs de sigla vazia = linhas REAIS, não artefato; critério 0/2+ intacto; 104 testes) (**FIX10 12/08:** campanha 12/12 — as DUAS caras do teto: além da recusa síncrona §B.3.2, o input CLAMPA silenciosamente ao max bid (digitou 6/4/3/2, gravou 5/1/1/1 = $196 sem aviso); modelo verificado ao dólar `max_bid = 200 − gasto − $1×vagas restantes`; fix = READ-BACK do input pré-SET → clampou = bloqueado_teto DO KEEPER, nada gravado, sheet canônica; conferência aponta divergentes por nome; telemetria: lag puro 8–121s, zero reload — contra a hipótese do cache; **Travis Hunter = único two-way (DB+WR) dos 237 da sheet** → pendência OFF26-24-HUNTER c/ micro-probe manual; 121 testes) (**FIX11 12/08:** probe do owner FECHOU a HUNTER — ele está no pool (rank 167, tabs All+WR, "+" habilitado), rótulo "DB,WR"; o abort real foi a eleição exigindo igualdade de posição; fix = pertencimento (`position_matches`, fonte única): "WR" ∈ "DB,WR", "QB" segue não casando; parse devolve o rótulo íntegro; anti-homônimo intacto; 134 testes) (**GO 12/08:** **critério de 19/08 CUMPRIDO com 7 dias de antecedência** — ciclo limpo: RESET → campanha oficial `185453Z` 12/12, 235 designados + 2 bloqueados declarados (AlexTheDawg; Croskey entrou a $4 de sheet pelo grão do FIX10), 0 falhas, zero intervenção, Hunter designado → auditoria = SÓ os 2 bloqueados, zero salário divergente → RESET final provado, validate 0 picks/237 sheet/3º draft_id derivado; **alocação de owners em Draft Settings→DRAFT ORDER é PERMANENTE** (sobrevive ao RESET; mapa via `draft_order`); ⛔ RANDOMIZE e RESET BUDGETS proibidos junto do START DRAFT; telemetria: 382 assentamentos, zero reload = lag puro; **script = PLANO A de 22/08, Cowork = plano B**) (âncora no #modal[role=alertdialog] real; header “Make Manual Pick for Team N” como identidade; fallback logado) (busca/linhas/preço escopados ao MODAL — a lista de fundo vazava; filtro conferido antes do matching) (parser do anti-homônimo lê o DOM real — newlines/sigla duplicada/injury; critério intacto) (célula por COLUNA do slot, nunca nth global; “Change Player” proibido; handler sem crash) (mapa slot↔owner: cadeia draft_order → slot_to_roster_id×rosters → picks; validate passou a conferir owner de verdade) (**FIX12 21/08 — MAN-OFF26-24-FIX-ANCORA:** a população de 21/08 abortou no 1º time — o draft ganhou `show_team_names: "0"` e a coluna passou a se chamar pelo **nome do owner** (`for rafadgil`), não `for Team {N}`; ⭐ a guarda ACERTOU ao recusar (coluna certa, reconhecimento errado). Âncora primária = **handle do owner**, que o mapa `draft_order` já carrega (⛔ zero chamada nova); `Team {N}` vira rede; casamento **EXATO** — ⛔ nunca substring; ambíguo/ilegível/coluna errada abortam com detalhe próprio; handle repetido desliga a âncora por nome; item de RESET de nominação (mesmo nome de owner) descartado antes da leitura. ⚠️ **Adendo medido:** o header do modal usa o MESMO rótulo (`Make Manual Pick for MellowBR`) — sem estendê-lo o fix só adiaria o bloqueio um passo. **Cascata dos slots 2-5:** ⛔ Escape NÃO fecha o menu do Sleeper — fecha o clique no `.context-menu-underlay`; abort agora limpa a página. Rótulo observado no relatório de toda designação. Ensaio real: Eli Raridon → slot 5 $1 assentado e conferido na API; 134→151 testes) (hCaptcha recusa o Chromium de teste → launch pelo Chrome real via channel; captcha é resolvido pelo HUMANO, nunca burlado) | Alta (uso real 22/08) | 🔲 (**critério de 19/08 ✅ CUMPRIDO 12/08 — script = PLANO A de 22/08, Cowork = plano B**; fecha ✅ e migra ao archive após a população real de 22/08) |
| OFF26-25 | ⛔ **O rollover não tem gate MECÂNICO de tabela ESPN definitiva** — o passo 4 destrava com `espn_values_updated`, flag **manual** escrita só por `confirm_espn` ([offseason.py:653](routes/offseason.py#L653)) e **agnóstica a QUAL tabela está no banco**; o import ESPN nunca a escreve. ⇒ o rollover **roda sobre a provisória sem recusa**, e como é **once-only** (`rollover_done`) a tabela definitiva que chegasse depois **não corrigiria** os 244 contratos — só a restauração do backup. Achado de auditoria da MAN-DP-PREFLIGHT-1808 (14/08); a **diagnose já existia** ([[OFF26-9]] ✅, archive: *"o rollover pode rodar sobre ESPN preliminar… o gate é satisfeito por um checkbox do admin"*) — o que **não** existe é o poka-yoke. Mesma família do [[OFF26-23]] e mesma diretriz do owner (*ponto de não-retorno não se protege com runbook*): hoje a defesa são **dois `confirm()`** ([offseason.html:735](templates/offseason.html#L735)), que é disciplina. Fix candidato: `_get_step_statuses` exigir `ESPNImportLog(season=current+1, status='final')` no passo 4 (a mesma verdade que a `/league` já lê para o selo PROV). ⚠️ **Não é bloqueador de 18/08** — backup + preview do rollover cobrem operacionalmente — MAN-DP-PREFLIGHT-1808/**MAN-OFF26-25** | Alta (18/08) | ⚠️ **IMPLEMENTADO 14/08/2026 — falta o ciclo real.** **Dupla condição** no passo 4: a flag manual (passo 3, intacta) **E** `models.espn_final_import(current+1)`. ⭐ **O predicado é o import MAIS RECENTE, não "existe algum final"** — reimportar provisória depois da definitiva devolve `espn_ref_value` ao estado provisório e a linha final antiga ficaria no log: *trava que mente é pior que trava nenhuma*. **Recusa dura server-side** (409 `blocked_by="espn_nao_definitiva"`, citando status + data **UTC** + o caminho: reimportar com o checkbox); **once-only tem precedência** na ordem das checagens. Preview do `/admin` passa a exibir a tabela candidata (season/status/data) — último ponto de detecção. **Fonte única**: a consulta saiu de 2 cópias inline da `/league` e serve 5 consumidores; guarda estática anti-réplica + anti-season-literal (por AST). **33 testes novos** (`espn_gate_test.py`) + fixture do `late_drop_test` ajustada (3 testes provavam a urna e passariam a provar o gate errado). ⭐ **Smoke em navegador REAL, bidirecional** (app servindo sobre cópia, sessão por cookie assinado): **17/17 recusando** (passo 4 bloqueado **com a flag true** — a célula exata do item) × **6/6 aceitando** com a definitiva no log. **588 testes verdes**; gate [[O7]] exit 0 |
| OFF26-26 | **Rookie draft 2026 realizado FORA do board do Sleeper (WhatsApp) — incidente, diagnose e reparo one-shot** — 17/08: ESPN definitiva → rollover → draft via WhatsApp, picks inseridas à mão nos rosters → sync criou a classe como **31 stubs** ($1, unknown, needs_review, **css=2025**); 5 nem existiam; draft real ficou `pre_draft` (importador [[OFF26-3]] sem insumo). **F1:** raiz = [sync_sleeper.py:304](sync_sleeper.py#L304) com a constante estagnada (irmão no `/auction` → [[OFF26-28]]); `record_acquisition` cura tudo MENOS `needs_review`; store 2026 íntegro. **FIX (`bcf8a5d`):** `wa_draft_2026_fix.py` one-shot pela porta canônica — preflight Brown-safe com âncoras + estados + guarda de fase, apply idempotente por `wa_draft:2026:<r>.<p>`, auditoria molde OFF26-4 + smoke de escopo. **FIX-b (`d77314b`):** estado "aprovado em review" (caso **Singleton** — aprovação Cat A prévia; ⭐ o preflight ABORTOU no estado imprevisto, validando o desenho). **PROD 18/08:** preflight 36/36 → apply → **AUDITORIA LIMPA 36/36**; backup `/data/dynasty_prod_backup_2026-08-18_wa_draft.db`. Decisões: **FA auction 24/08 VOLTA à fantasma** ([[OFF26-24]] plano A); draft real fica `pre_draft`; picks 2026 mortas por governança (→ [[OFF26-29]]). ⚠️ Trilha nomeada `MAN-OFF26-24-*` pela urgência; ID de backlog = 26 (24 e 25 ocupados — precedente UX15→UX20) — MAN-OFF26-24-REG/F1/FIX/FIX-b | Alta | ✅ 18/08/2026 (auditoria limpa em prod; **detalhe no archive**) |
| OFF26-27 | **Criação de stub no sync usava season ESTAGNADA** — [sync_sleeper.py:304](sync_sleeper.py#L304) carimbava `contract_start_season=CURRENT_SEASON` (constante fixa em 2025) e o rollover só avança o AppConfig ⇒ todo entrante pós-rollover nascia na season errada (a classe 2026 inteira — curada pelo [[OFF26-26]]). **Fix (`bdd3044`, mesma janela do registro):** `stub_season = get_current_season()` lido 1×/sync (hoisted), constante só como fallback DENTRO do helper; zero uso cru restante no módulo; players existentes intocados. `sync_stub_season_test.py` (6): guarda AST no construtor `Player(` + fallback sem AppConfig + pós-rollover acompanha. ⭐ Smoke com `run_sync` REAL contra cópia adaptada reproduziu o incidente como validação: os 36 rookies ausentes do seed recriados como stubs **todos em 2026**, zero existente alterado. Suítes 62+15+64+33 verdes. Fora do escopo (F1): `import_csv` dormente, `AuctionLog` default latente — prompt MAN-OFF26-25 (ID de backlog = 27, colisão com o gate ESPN) | **Crítica** (antes do sync pós-cortes de 20/08) | ✅ 19/08/2026 (fechado pela COMBINAÇÃO: fix deployado `bdd3044` + guarda AST + smoke com `run_sync` real recriando os 36 em 2026 + ausência de recorrência em prod; o caso natural — próximo add por sync — segue como observação de rotina, não gate; **detalhe no archive**) |
| OFF26-28 | **`/auction` carimba season 2025 HARDCODED no cliente** — achado irmão da F1 do [[OFF26-26]]: o backend tem default correto (`get_current_season()`), mas o cliente **sempre envia** a season explícita e os campos nascem 2025 — [auction.html:88](templates/auction.html#L88) (`value="2025"`), [:170](templates/auction.html#L170), [:190](templates/auction.html#L190), [:215](templates/auction.html#L215), e o campo FA ([:49](templates/auction.html#L49)) usa `now_year` que a rota **nunca passa** ([auction.py:18-20](routes/auction.py#L18-L20)) ⇒ registro manual hoje carimba `contract_start_season`, `SalaryHistory.season` e `AuctionLog.season` como 2025. ⛔ Relevante para o REGISTRO da FA auction de 24/08 (4 portas do `/auction`). Fix candidato (não arbitrado): rota passa `now_year=get_current_season()` + remover os 3 hardcoded do JS — prompt MAN-OFF26-24-REG (ID = 28; o "26" do prompt colidia). ⚠️ **O Painel de Intertemporada CONDUZ a esta tela** nos passos 5 e 7 e não oferece caminho ao `/draft_import` — [[UX32]] (24/08) | ~~Alta (antes de 24/08)~~ **Média, sem prazo** (decisão do owner 19/08: leilão confirmado na FANTASMA — o /auction saiu do caminho crítico) | 🔲 |
| OFF26-29 | **Picks 2026 consumidas seguem VIVAS como ativo tradável no Manager** — draft realizado fora do board ⇒ tabela `Pick` season 2026 intacta. **F1 18/08 (mesma janela, read-only):** 7 consumidores mapeados — o funcional é **`/api/picks` sem filtro** ([picks.py:127](routes/picks.py#L127)) alimentando o simulador/propostas ([trades.html:329](templates/trades.html#L329)); ⛔ **premissa "registrar trade" DESLOCADA** (o Manager não executa trade — só preview/proposta; ativo move via sync/S1) ⇒ exposição real = **planejamento enganoso**; ⛔ **delete REFUTADO como mecanismo**: o critério de deleção do sync é **ano-calendário** (`datetime.now().year`, [sync_sleeper.py:398](sync_sleeper.py#L398)) — as 2026 morreriam só em 01/01/2027 — e o Sleeper ainda lista **21 traded picks 2026** (medido ao vivo) ⇒ `_ensure_default_picks` **recriaria** as deletadas. **Recomendação (F2 ~1 sessão, zero schema/delete):** predicado data-driven `pick consumida = existe AuctionLog(rookie_draft, season da pick)` — mesma evidência do gate do passo 5 — em helper único + filtro no `/api/picks` + selo/ocultar no board e `/team/<id>` (selo × sumiço = decisão do owner); `_sync_trades` intocado (trade real segue espelhando). Governança no Sleeper já aplicada (aviso); ensaio opcional do draft room na fantasma — MAN-OFF26-24-REG/**MAN-OFF26-27-F1** (ID = 29) | Baixa (REG) — F1 sugeriu Média e a F2 saiu na janela | ✅ 19/08/2026 (F2 `bfcbd61` — predicado por AuctionLog em fonte única, funil `_fetch_picks`, ocultação em board/team/hub, row VIVA, `_sync_trades` intocado, 13 testes; **smoke de prod pelo print do board: só 2027/2028**; **detalhe no archive**) |
| OFF26-30 | **Draft replay no Sleeper — consumir as picks 2026 no board** — executado MANUALMENTE pelo co-admin em 18/08, sob o freeze [[OPS2]]: 36 picks registradas no board, draft `complete` (API conferida pick a pick nas 4 primeiras e por contagem), picks 2026 consumidas NO SLEEPER, futuras 2027+ intactas, `start_time` agendado eliminado pelo próprio complete. ⭐ O ensaio previsto na F1 nunca foi necessário — a execução real respondeu as perguntas. Sync pós-operação: contratos intocados (Love $54 conferido) — MAN-OFF26-30 | Alta | ✅ 18/08/2026 (**detalhe no archive**) |
| OFF26-31 | **Forense: Cam Little $3→$1 "sem trilha"** — ⛔ premissa REFUTADA: a mudança TEM trilha (linha do rollover, 17/08 21:34:17, ramo waiver-ano-2 — **regra CORRETA**, decisão do owner de 06/08) e **sem trilha estava o $3** (zero SalaryHistory pré-rollover — valor herdado da era do import). Híbrido = contrato morto de auction 2025 sobrevivendo a drop-readd (raiz = [[WV1]], pré-existente); fonte externa (transações Sleeper 2025) confirmou a cadeia: auction pelo Cangaceiros → drop 12/10 → re-add free_agent pelo Leo 29/10. **Coorte de afetados = 1** (só o Little — prevista pelo seed, confirmada pelos backups). **ZERO reparo** — $1 é o valor correto do canal. Desdobramentos: [[WV1]] promovido a Alta, [[REG1]], caronas — MAN-OFF26-31-REG-F1 | Alta | ✅ 19/08/2026 (forense concluída sem reparo; **detalhe no archive**) |
| OFF26-32 | **Contagem de contrato herdada do pré-drop nos 24 `fa_auction`** — readquiridos no leilão FA de 2025 após drop; pela **6.1** o leilão abre contrato NOVO (ano 1 = 2025), mas `contract_year` seguiu contando do contrato anterior. Caso âncora: **Caleb Williams** ("Ano 3/4" convivendo com "Início do contrato: 2025" na player page). Salário CERTO (valorização indiferente ao ano ≥ 2) e `contract_start_season` certo — não tocar; dano real = renovação um ano CEDO (2028 em vez de 2029) + display enganoso hoje. Grupo (c) do censo [[OFF26-20]] (F1C), adiado como "sem pressa" e nunca registrado como item próprio (⚠️ o "OFF26-25" do prompt de registro colidia com o gate ESPN; ID de backlog = **32**). F1 read-only → FIX via porta canônica `contract_year_correction.py` + molde do runner `off26_20_fix.py` — nunca patch direto | Média | 🔲 |
| REG1 | **Pauta de regulamento: FA add × waiver claim na renovação** — hoje `_WAIVER_TYPES` agrupa `waiver/free_agent/fa/fa_waiver` numa régua só (ano 2 = 0,8×ESPN); decidir se o regulamento DISTINGUE os canais (achado da forense [[OFF26-31]] — o achatamento do Little é a régua agrupada funcionando como escrita). **Registro de pauta, NÃO código** — decisão da liga — MAN-SESSION-CLOSE-1908 | A definir | 🔲 |
| M21 | **Busca cobre o universo Sleeper** — duas fatias: **A — FAs da liga** (**✅ 10/08/2026**, MAN-M21-A + smoke prod MAN-ARC-BUSCA-DONE: badge FA, ordenação rosterado-antes-de-FA, perfil de FA corrigido; âncora **Kamara**, 41 dropados medidos) e **B — universo não-Player** (Média, pós-intertemporada, 🔲; ⚠️ arbitragem importar×federar em aberto p/ F1b; **caso Helm migrado p/ cá** — nunca foi Player, medição Shell 10/08) — MAN-M21-REG/F1a/A/ARC-BUSCA-DONE | A: Alta · B: Média | 🔲 (fatia A ✅ 10/08/2026 · fatia B pendente) |
| MAN-METH-REG | Candidato a baseline do DEV_METHODOLOGY: F1 refuta premissas do prompt contra o código (**registro apenas** — candidato, não regra vigente; destino: consolidação em sessão de revisão de metodologia dedicada, transversal manager/optimizer/predictor) — row criada pelo [[O5]] (a seção detalhada existia sem entrada no namespace) | A definir | 🔲 |
| MAN-METH-2 | **Parecer pré-execução como FASE do fluxo** — formalizar no `DEV_METHODOLOGY.md`: quando o owner solicitar (recomendado para **F2 em caminho crítico**, mutação irreversível e itens que tocam `salary_engine`/schema/contratos), o Code analisa o prompt contra o **código real ANTES de executar** e **aguarda as decisões do owner** — reportando premissas refutadas com evidência, furos de desenho, réplicas que o escopo criaria, decisões em aberto e riscos de calendário. **Caso de referência: MAN-OFF26-25 (14/08/2026)**, onde o parecer pegou um erro factual (`is_final` não existe no `espn_import_log` — o campo é `status`), um **furo de correção** no predicado proposto (*"existe um final"* prova evento e daria **falso OK** no cenário final-seguido-de-provisória) e uma **réplica** que o escopo criaria (3ª cópia de "a definitiva entrou"); o prompt corrigido produziu o fix certo. ⚠️ **Não duplica o [[MAN-METH-REG]]**: aquele é regra de **entregável da F1** (seção de refutação dentro da diagnose); este é **fase que precede e bloqueia a execução**, e cobre o caso em que **não há F1** — o OFF26-25 foi de registro direto a F2. A F2 deste item edita o `DEV_METHODOLOGY.md` (**transversal** manager/optimizer/predictor) e define os critérios de quando a fase é recomendada — MAN-METH-REG-PARECER | Média | 🔲 |
| MAN-ESPN12 | Diagnose read-only: onde o fator ×1.2 do ESPN é aplicado — veredito da suspeita central (réplica ×1.2 no client) **negativo**; débito real (a/b/c) registrado na seção como F2 opcional (helper único `adjust_espn` + reponteirar 5 sítios), decisão aguarda o owner — row criada pelo [[O5]] (a seção detalhada existia sem entrada no namespace) | A definir | 🔲 |
| O5 | Quitação da dívida O3 + auditor poka-yoke do backlog: reancorar sub-seções `###` órfãs, migrar seções ✅ ao archive, `tools/backlog_audit.py` (stdlib, read-only, exit ≠ 0) como **gate do checklist de fim de sessão** — MAN-O5-REG/MAN-O5 | Média | ✅ 13/08/2026 (mesma sessão, precedente O3 de self-aplicação: reorg íntegra por asserts de máquina + auditor demonstrado nos dois sentidos — ativo pós-limpeza exit 0, backup pré-limpeza exit 1 com 83 violações; **zero seções ✅ de item existiam para migrar** — a baseline externa leu marcos ✅ internos de itens abertos; 42 headings reancorados sob o [[OFF26-20]]; detalhe no archive) |
| MAN-AUTH1 | **Login OAuth não oferece seletor de contas Google — usuário com sessão Google não-cadastrada cai em 403 sem saída** — relato do owner (Murilo, WhatsApp, 17/08): no PC do trabalho o clique em login **não pergunta qual conta**; o Google autentica direto com a sessão ativa do navegador (email corporativo, fora do `users.csv`) e a rota devolve **403**. O `/logout` do app **não muda nada** (encerra a sessão Flask, não a do Google), então o usuário fica **preso no loop**: reentrar reautentica a mesma conta errada. Workaround em uso: **aba anônima**. Bug de **UX de autenticação** na camada [[X1b]] (Google OpenID Connect via authlib) — não é permissão nem cadastro (a conta certa existe). ⛔ **Nenhuma direção arbitrada e nada verificado contra o código neste registro** (o parâmetro de autorização, a página do 403 e o alcance do `/logout` são perguntas da F1) — **F1 obrigatória antes de F2**. **F1 17/08 (MAN-AUTH1-F1, read-only):** hipótese **confirmada por medição** — a chamada de [auth.py:61](routes/auth.py#L61) não passa `prompt` nem `login_hint` (authlib só mescla `authorize_params` + kwargs, ambos vazios), e o redirect sai com `client_id·nonce·redirect_uri·response_type·scope·state`. **Sítio único, zero réplicas** (o único link em todo o app é [login.html:8](templates/login.html#L8)). O 403 media pior que o relatado: **sem o email**, sem link de login **e sem link de logout** (a navbar esconde o menu para anônimo), e a única frase acionável — *"fale com o administrador"* — **aponta o remédio errado** (a conta certa existe). **Ciclo de 3 saltos medido:** 403 → *Voltar ao Início* → `/` → 302 `/login` → botão → 403. `/logout` é **inerte por 3 motivos independentes** (o rejeitado **nunca foi logado** — o 403 retorna antes do `login_user`; não tocaria a sessão Google; e o link nem aparece). ⛔ **Premissa "11 owners entram com 1 clique" DESLOCADA:** `remember=True` + `REMEMBER_COOKIE_DURATION` default **365 dias** ⇒ o caminho diário é **zero clique no fluxo OAuth** — forçar o seletor só custa no caminho **frio**. ⛔ Armadilha registrada: **não** levar ao logout do Google (desconectaria a máquina inteira). **F2 17/08 (MAN-AUTH1-F2 — direção A+C do owner):** (**A**) `prompt="select_account"` no sítio único; (**C**) template próprio `login_denied.html` — nomeia **qual** email foi rejeitado, explica em 2 frases que a causa provável é a sessão do navegador, oferece **"Entrar com outra conta"** (que reentra no fluxo e agora abre o seletor) e rebaixa o *"fale com o administrador"* ao **caso residual** correto. ⛔ `error.html` genérico intacto (segue servindo 404/500 e `admin_required`); zero mudança em sessão/cookie/permissões. Smoke **sobre as rotas reais** (cópia do banco, sem rede): `prompt=select_account` na URL do `/login/google`; 403 exibindo email + explicação + botão, **sem** criar sessão para o rejeitado; caminho feliz logando e emitindo o `remember_token` como antes. ⭐ A medição ad-hoc da tela nova (o gate do [[O7]] **não a alcança** — não há rota sem OAuth) **pegou transbordo a 390px** com email corporativo longo, fechado no nascimento — MAN-AUTH1-REG/**MAN-AUTH1-F1**/**MAN-AUTH1-F2** | Média | ⚠️ **F2 no ar — smoke de prod pendente** (gate [[PROC1]]; o smoke real é o próprio Murilo, no PC do trabalho, vendo o seletor) |
| MAN-AUTH2 | **`next` morto no callback OAuth (cheiro de open redirect se populado) + deep link descartado no `unauthorized_handler`** — dois comportamentos da mesma cadeia: (1) [auth.py:36](routes/auth.py#L36) redireciona o anônimo a `/login` **sem preservar o destino** ⇒ quem abre um link profundo cai na home depois de logar (**medido na F1**: `GET /team/1` → `Location: /login`, sem `next`); (2) [auth.py:88](routes/auth.py#L88) lê `request.args.get("next", ...)` no callback, mas **o redirect do Google não carrega esse parâmetro** — o `next` **nunca chega populado** pelo fluxo real ⇒ **código morto**, e se algum dia passasse a chegar seria `next` **não validado** (destino externo aceito sem checagem — cheiro de **open redirect**). ⚠️ **Natureza dupla, e as duas metades são independentes:** limpeza de código morto **com validação defensiva** (higiene, não muda comportamento observável) × **decisão de produto opcional** — restaurar o deep link ponta a ponta **ou** assumir a home como destino fixo e apagar o resto. Achado de **carona da [[MAN-AUTH1]]-F1** (seção *achados fora do escopo*), não registrado na hora por restrição daquele prompt. ⛔ **Nenhuma direção arbitrada** — MAN-AUTH2-REG | Baixa | 🔲 |
| OPS2 | **Freeze administrativo de sync (janela de operação manual no Sleeper)** — durante operação manual nos rosters (caso de estreia: draft replay do OFF26-30, 18/08), um sync fotografaria o estado transitório (36 como dropados) — sujeira em folha/keeper sheet na semana de cortes. Lição [[OFF26-23]]: **o sistema recusa, não depende da disciplina dos 3 admins**. Flag `sync_frozen` (AppConfig, molde das season flags) + `POST /api/admin/sync_freeze` (admin, liga/desliga manual — **sem TTL, sem auto-destrave**, por decisão de escopo) + **guarda-helper única** `sync_freeze_reason()` consultada pelas DUAS entradas de motor: `run_sync` (recusa **antes de qualquer I/O** — zero rede, zero SyncLog) e `_sync_trades` (o backfill chama direto, sem passar pelo run_sync — mapeado e coberto pelo mesmo helper, nenhuma réplica por porta). Botão da navbar recebe **409 com mensagem acionável** (o banner existente a exibe); card do `/admin` ganha estado 🧊 + toggle. Boot do app degrada gracioso (payload com zeros). `sync_freeze_test.py` (6: recusa pré-I/O com sentinela de rede, 2ª entrada, destravado-passa, toggle, 409 da porta, 403 sem admin); smoke real: congelar → botão 409 + backfill frozen → destravar → sync roda. Gate [[O7]] exit 0 (diff toca admin.html). ⚠️ **ID: o prompt veio MAN-OPS1-*, mas OPS1 é a higiene do working tree (14/08)** — nasceu OPS2, colisão registrada — MAN-OPS1-REG-F2 | Alta | ⚠️ **no ar — smoke de prod = primeiro uso real no leilão de 24/08** (decisão 19/08; a operação de 18/08 correu sem expor janela de sync) |
| O6 | Split do backlog por campanha: `improvements_off26.md` receberia as seções OFF26-* verbatim (pertencimento por prefixo), Status Rápido segue ÚNICO no ativo, auditor valida a união — **rota CANDIDATA, não decidida**. F1 read-only 13/08: família OFF26 = **49,9% do ativo** (236,3 KB / 13 seções, 8🔲/5⚠️, zero ✅); partição por prefixo tem 3 classes de resíduo; ~97% da família tem fechamento previsto 18–24/08 → **recomendação: NÃO executar agora; re-medir pós-26/08** (sunset natural) e decidir com números; **decisões do owner 13/08 (MAN-O6-REFINE):** split adiado (gate = re-medição pós-26/08) · **B implementada** (leitura seletiva no CLAUDE.md — motivação: consumo de token do Code, não navegação humana) · **D aceita** (OFF27 nasce em arquivo de campanha próprio + retrofit do auditor, 1ª sessão pós-campanha) — MAN-O6-REG/MAN-O6-F1/MAN-O6-REFINE | Média | 🔲 (gate: re-medição pós-26/08) |
| UX29 | **Fusão do roster principal com o detalhe de time numa superfície única** (Opção 3 da F1 do [[UX28]]) — uma só tela de time, com "Meu Roster" virando o caso particular do time do usuário; o cap projector fica como **ferramenta separada** de chegada parametrizada. A Opção 1 (decidida no [[UX28]]) é **subconjunto aproveitado integralmente** por este item: a chegada por parâmetro e as três saídas continuam válidas — só o destino de "roster completo" muda, passando a ser a superfície fundida. **Absorção dos itens de paridade (medida, não assumida):** [[UX17]] **dissolve** (sem duas telas não há pergunta de paridade); [[UX24]] **NÃO desaparece** — o rótulo "Proj `current+1`" segue errado pós-rollover independentemente de quantas telas o exibem, e a fusão só reduz o trabalho de 2 sítios para 1 (⚠️ correção da própria F1, que dizia "absorvidos ou descartados" para os dois). **Questão aberta do item: id × nome na URL canônica** (o `/team/<id>` é por id, o `?team=` do roster é por nome — ver refutação 5 da F1). Custo **alto**: converge 7 entradas de uma superfície + 4 da outra, mexe em redirect de login, páginas de erro e navbar. Risco declarado: **perda de informação por silêncio** (lição do [[UX4]]-b) — a F1 lista o que é exclusivo de cada tela — MAN-UX28-REG-DECISOES | Baixa | 🔲 |
| UX30 | **Cenário de rookies do cap projector não é reiniciado ao trocar de time pelo seletor** — colateral medido na F1 do [[UX28]]: `scenario` (Set de sids) e `keepState` são estado de módulo e `loadTeam()` não os limpa ([cap_projector.html:111-131](templates/cap_projector.html#L111-L131)); o `refreshScenario` seguinte posta os `rookie_sids` do time ANTERIOR no `/budget` do time novo, inflando folha e "cortar ≥N" de um time que não escolheu aqueles rookies. O board é global (`/api/cap_projector/rookies` não tem parâmetro de time). ⭐ **Chegada por URL não sofre** (load limpo) — logo o fix é **independente** da F2 do [[UX28]] e não a bloqueia. Reachable hoje: **287 rookies `in_class` na season 2026** (contagem no banco local; o clear do passo 5 ainda não rodou). Fix candidato: limpar `scenario`/`keepState` no `loadTeam` — ⛔ não arbitrado (há leitura alternativa de que o cenário de cortes seja estado do usuário, não do time) — MAN-UX28-REG-DECISOES. **Decidido 11/12 (MAN-C2-REFINE):** o cenário é do time exibido e reinicia inteiro ao trocar de time; entra como **fatia 0 do [[C2]]**. **F2 11/12 (MAN-UX30):** `resetScenario()` no `loadTeam` (zera rookies e keep/corte, avança `scenarioSeq`, redesenha o board) + guarda de ordem da carga do time; suíte `cap_projector_scenario_test.py` (6, controle positivo embutido) e ponta a ponta Playwright verdes. **Correção 11/12 (MAN-C2-F2A):** só 19 de 34 suítes rodaram na sessão; as 15 restantes rodaram no parecer da F2A sobre `154b9be`, todas verdes  · **✅ 14/12 (MAN-C2-FASE1-CLOSE):** smoke de prod do owner sobre o deploy com o `03a7659` — troca de time e volta com cenário limpo | Baixa | ✅ 14/12/2026 (smoke de prod do owner — troca de time e volta com cenário limpo, inclusive com troca simulada; **detalhe no archive**) |
| OPS3 | **CSS morto do antigo layout de cap do detalhe de time** — colateral da F1 do [[UX28]]: `.team-detail-cap-layout` (+ media query + 2 regras descendentes), `.cap-breakdown-grid`, `.cap-breakdown-stat` (+ 2 overrides escopados) e `.cap-by-pos-table` **não têm consumidor em nenhum template** — foram substituídos pela status bar do [[UX4]]-c e sobreviveram só na citação de um comentário. Faixa medida: ~34 linhas em [style.css:2176-2209](static/style.css#L2176-L2209). ⛔ **Escopo estrito: só o que JÁ está morto hoje**; as ~150 linhas de `.team-detail-*`/`.team-status-bar`/`.pos-chip*`/`.team-cap-progress` estão **VIVAS** (a Opção 1 do [[UX28]] mantém o detalhe de time) e só órfãm sob o [[UX29]] — anotadas como dependentes dele, fora deste escopo. ⚠️ Toca `static/style.css` ⇒ o **gate visual do [[O7]]** se aplica (`tools/visual_probe/cli.py` exit 0 antes do push). Globais `.stat-num`/`.stat-label` **não** entram (usados em admin, espn_import, league, lottery_audit) — MAN-UX28-REG-DECISOES | Baixa | 🔲 |
| OFF26-33 | **Membros INVISÍVEIS do censo do [[OFF26-32]]** — jogador adquirido em `fa_auction` e depois **claimado por waiver** teve o canal **reescrito pelo passo 6 do rebuild [[F8]]** (último evento ativo vence: `fa_auction` → `fa_waiver`) e **saiu do filtro do censo** — logo o runner de 20/08 **não o corrige**. ⭐ **Caso provado: AD Mitchell (sid 11625)** — contrato do leilão FA de 31/08/2025 deveria dar `cy=2` em 2026, e a sonda **MAN-WV1-VERIFY-PROD confirmou `cy=3` no banco VIVO**; achado colateral da F1 do [[WV1]]. ⛔ **O defeito de contagem existe sob QUALQUER regra de janela** — é independente da decisão estrita × lock-aware. Escopo: **F1 própria** para dimensionar a subcoorte (varredura pelo **histórico de eventos**, ⛔ nunca por `acquisition_type`, que é justamente o campo reescrito) + correção pela **mesma porta canônica** do [[OFF26-32]]. Sem urgência de cap (o caso âncora está a $2; efeito é na renovação) — MAN-WV1-DOCS-F1 | Média (sugerida) | 🔲 |
| UX31 | **Contagem de vaga com IR: cap projector e League Hub usam réguas DIFERENTES lado a lado** — 🔲 **EM ANÁLISE, suspenso até a liga definir a regra de IR** ([[OFF26-12]] reaberto). ↩️ **Reescrita da sessão `...-FECHA` REVERTIDA:** o sintoma volta a ser **contradição entre dois indicadores** (e não "sinal invertido") e o **fork de desenho está restaurado — congelado, não morto** ((A) alinhamento × (B) simulador; ⛔ escolher exige saber qual régua vale). ⭐ **PERGUNTA ABERTA registrada:** *a régua do board do leilão e a régua do limite de roster na temporada podem ser legitimamente diferentes, e a medição disponível cobre apenas a primeira* — board **medido** (draft fake, J. Higgins: IR ocupa), temporada **sem medição** (Sleeper tem slots de IR próprios; regulamento 1.3 diz que não integram o total). Se confirmar, **a contagem de ativos NÃO está errada** — são duas superfícies, não uma régua invertida. **Via de verificação (owner):** a **configuração da liga real** informa se o slot de IR conta no limite em temporada — ⭐ **consulta, não experimento**; não toca board. ✅ **FORA da suspensão — achado do Hub FIRME:** para time com IR e sem obrigação de corte o card **não dá sinal algum de que há IR** (o `{% if cut_needed > 0 %}` esconde a linha inteira) — **defeito sob QUALQUER régua, pode avançar sem a decisão de liga**. ⭐ **Lição de método registrada** (reincidência do padrão de superfície, p/ o [[MAN-METH-REG]]): **compatível não é discriminante — testar contra a superfície real**; a generalização chegou **redigida como premissa no prompt** e o gate de refutação a aceitou sem testar a 2ª superfície. ⛔ Mantidos: gate de mockup, folha imóvel ([[OFF26-16]], ≠ [[IR-CLEANUP]]), keeper sheet fora de escopo — MAN-UX-IR-SLOTS-REG/MAN-OFF26-12-UX31-REG-FECHA/**MAN-OFF26-12-UX31-REG-REVERTE** | Média | 🔲 |
| UX32 | ⭐ **Painel de Intertemporada CONDUZ ao caminho defeituoso no passo que grava contrato** — observado pelo owner em **24/08/2026, horas antes do FA auction**, usando o painel na operação real da janela. O passo 7 (FA Auction) oferece **"📝 Ir para Auction Log" → `/auction`** ([offseason.html:320](templates/offseason.html#L320)) e **não oferece caminho nenhum** para `/draft_import`, que é a porta correta em 2026 (aplica a **lista de exclusão congelada** e grava contrato ano 1 pela porta canônica `record_acquisition`). ⛔ **Não é usabilidade — é consequência de DADO:** `/auction` carrega o defeito ABERTO do [[OFF26-28]] (season **2025 fixa no cliente**), então quem seguir o painel faz nascer contrato com `contract_start_season`, `SalaryHistory.season` e `AuctionLog.season` **errados**; e o `/auction` **não aplica a lista de exclusão nem o discriminador keeper × arremate**, então um keeper recomprado na pré-rodada viraria **contrato ano 1** (o dano que o [[OFF26-11]] existe para impedir). ⚠️ **Achado NÃO observado pelo owner:** o **passo 5 (Rookie Draft) aponta para a MESMA tela** ([offseason.html:278](templates/offseason.html#L278)) — mesma exposição, próxima temporada (em 2026 o rookie draft correu fora do board e foi reparado pelo one-shot do [[OFF26-26]]). ⚠️ **Segundo achado de navegação:** `/draft_import` **não tem porta em lugar nenhum da UI** além de `/cuts/keeper_sheet` — não está no dropdown Admin (8 itens, [base.html:60-69](templates/base.html#L60-L69)) nem no `/admin`. Contexto que tornou o achado visível: o FA auction **migrou da liga fantasma para a liga REAL** (23-24/08) e o import foi validado em campo aceitando draft de **qualquer** liga (deriva a liga do próprio `draft_id`, **sem validação de origem** — MAN-OFF26-IMPORT-LIGA-REAL-F1). ⛔ Registro apenas; desenho não arbitrado — MAN-UX-PAINEL-OFFSEASON-REG | **Alta** (consequência de dado num passo de escrita; a gravidade cai se o [[OFF26-28]] fechar antes) | 🔲 |
| UX33 | **Painel de Intertemporada: o modelo do fluxo divergiu do fluxo real de 2026** (dois achados de fidelidade, mesmo sítio de remédio — `_get_step_statuses`) — observado na mesma passada de 24/08/2026. **(a) Passo 6 (Definir Keepers / Cortes) exibido PENDENTE com tudo concluído na prática:** o fluxo de 2026 rodou inteiro (cortes no Sleeper → sync → sheet provisória → urna do late drop → execução manual → sync final → **sheet DEFINITIVA, 212 keepers** + **lista de exclusão congelada 22/08 09:02**), mas a conclusão do passo é **derivada** de `CutWindowAudit(season, is_canonical=True)` ([offseason.py:193-195](routes/offseason.py#L193-L195)) — o snapshot da **janela selada APOSENTADA** ([[OFF26-1]] ETAPA2). ⭐ **A detecção automática existe e está ligada ao artefato ERRADO:** a urna produz `LateDropAudit`, não `CutWindowAudit`. E o passo 6 é o único sem ação de conclusão manual (só links), enquanto 5 e 7 têm "✅ Marcar como concluído". **(b) Sequencialidade declarada que o processo não segue:** o painel se anuncia "**Checklist sequencial — complete cada etapa em ordem**" ([offseason.html:7](templates/offseason.html#L7)), mas hoje 3/4/5 estão ✅ com **1 pendente** (standings vazios) e **2 bloqueada por dependência da 1**; o mecanismo real tem só **duas** travas (2 ← 1; 4 ← 2+3) e `done` tem precedência sobre `locked`. ⚠️ **Modelo de conclusão MISTO, não uniforme:** 1/2/6 derivam de estado do sistema; 3/4/5/7 são flags de `AppConfig` — o painel não distingue os dois na tela. **Perguntas abertas, não arbitradas:** (1) o passo 6 deve concluir por **detecção automática** (religada ao artefato certo) ou por **ação manual** como o 7 — as duas têm precedente na própria tela? (2) a sequencialidade deve ser **afrouxada**, **reordenada**, ou o que está mal declarado são as **dependências entre etapas**? — MAN-UX-PAINEL-OFFSEASON-REG. **→ Achado (a) ABSORVIDO pelo [[OFF26-43]]** (09/09/2026, direção do owner: passo 6 deriva de `LateDropAudit`/lista congelada); o **(b)** segue aqui | Baixa (fidelidade do painel; zero consequência de dado — nenhum dos dois altera o que é gravado) | 🔲 |
| OFF26-34 | ⭐ **O import do FA auction 2026 gravou classificação e identidade erradas nos 52 arremates** — observado pelo owner em **24-25/08/2026** e **medido no banco vivo** na mesma sessão. ⛔ **Cap, salário e contrato ano 1 CORRETOS**; o defeito é de classificação e identidade. **Reconciliação medida (soma verificável):** o draft `1396615822058721280` tem **264 picks** = **212 keepers excluídos** + **52 arremates**, e os 52 foram ingeridos (`auction_log`, token `[ref:draft:…]`). ⭐ **Os 52 passaram pela via "sem match" — e isso é ESTRUTURAL, não acidente:** `find_player_by_sleeper_id` filtra `is_dropped=False` ([player_lookup.py](player_lookup.py)), e num **leilão de FA todo arrematado é, por definição, dropado** — logo **nenhum** arremate pode cair em `matched`, nunca. Dos 52: **37 resolvidos sobre `Player` existente** (o caso canônico "dropado e recomprado", `_dropped_by_sid`) e **15 criados novos** (ids **315-329** contíguos, `created_at 2026-08-25 02:05:36`) — **os 15 criados SÃO exatamente a fila de revisão Cat B** que o owner aprovou. Destes 15: **11 com sid numérico** (foto renderiza, posição vazia) e **4 defesas sem sid** (`CAR`/`LAC`/`KC`/`MIN`). ⚠️ **Premissa REFUTADA:** Trey Smack, Chig Okonkwo, Demond Claiborne e MarShawn Lloyd **não** eram anteriores ao leilão — os quatro têm `created_at 02:05:36`, nascidos **no próprio import**. Não há defeito anterior a 2026. **Três achados, um remédio (mesmo sítio de escrita):** **(1) tipo = DADO errado, não rótulo — ÚNICO ACHADO AINDA VIVO:** [draft_import.py:155](routes/draft_import.py#L155) grava `auction_draft` para qualquer leilão, mas o vocabulário canônico é o do rebuild [[F8]] ([sync_sleeper.py:867-882](sync_sleeper.py#L867-L882)): `rounds >= 20` **e** primeira liga da cadeia = `auction_draft` (**o Startup Auction de 2025**), **qualquer outro leilão = `fa_auction`**. O rótulo "Startup Auction" ([roster.py:374](routes/roster.py#L374)) está **correto para o valor gravado**. **Medido: 52 contratos ano 1 com `auction_draft`.** **(2) posição e time NFL nascem vazios — DADO FECHADO, CAUSA ABERTA:** `record_acquisition` aceita `position=` e **nenhum dos 6 sítios de chamada o passa**; `nfl_team` **nem parâmetro tem** ([models.py:382-412](models.py#L382-L412)). ⛔ **NÃO é defeito de exibição** — a coluna estava vazia (`created_at 02:05` × `updated_at 03:49`, e o sync é o único escritor do campo); a macro renderizou `?` com fidelidade ([_macros.html:51,59](templates/_macros.html#L51-L59)). **(3) 4 defesas sem sid — DADO FECHADO, CAUSA ABERTA:** o confirm só grava id numérico ([draft_import.py:410](routes/draft_import.py#L410)) e DEF é sigla ([[OFF26-4]]); enquanto durou, **travaria o congelamento da lista de exclusão de 2027** ([keeper_exclusion.py:239-245](keeper_exclusion.py#L239-L245)). ⭐ **O sync #119 (25/08 03:49:43) fechou os achados 2 e 3 sozinho** — casou as 4 defesas por nome normalizado, preencheu sid/posição/time NFL e criou **0** duplicatas; hoje o banco tem **0 sem posição, 0 sem sid, fila de revisão 0**. ⚠️ **As causas no código permanecem e reproduzem na próxima aquisição** — MAN-OFF26-IMPORT-CLASSIF-REG-F1 | **Média** (zero efeito em cap/salário/rollover — `_AUCTION_TYPES` do `salary_engine` é **código morto**; o efeito é em **censo por coorte**, [[OFF26-32]]/[[OFF26-33]]) | 🔲 |
| OFF26-35 | **Nada impede a segunda ingestão dos mesmos 52 arremates a partir do draft paralelo da liga oficial** — na madrugada de **25/08/2026** o co-admin replicou o resultado do leilão **na liga oficial**, forçando cada designação pelo valor exato do lance ("Commish forced winning offer"); os valores conferem com os do Manager (Garrett Wilson $42, Marvin Harrison $42, Chig Okonkwo $2, MarShawn Lloyd $2, Baltimore Ravens $3). Existe, portanto, um **segundo draft completo com os mesmos picks**. ⛔ **A idempotência do importador é por `draft:<draft_id>:<pick_no>`** ([draft_import.py:191](routes/draft_import.py#L191)) — **`draft_id` diferente ⇒ token diferente ⇒ ingestão nova** — e não há validação de origem da liga (provado em campo por **MAN-OFF26-IMPORT-LIGA-REAL-F1**, ver [[UX32]]: o import pede só o `draft_id` e **deriva** a liga dele). Nada foi importado do draft paralelo; o registro existe para que a armadilha **não dependa da memória de quem operou**. ⚠️ **Dano medido, não presumido:** os 52 hoje têm `sleeper_player_id` e estão em roster, então o re-import cairia de novo na via de resolução e o owner **teria de resolver pick a pick** — o dano não seria silencioso, mas um "reativar" repetido duplicaria `SalaryHistory` + `AuctionLog` da mesma season e reporia `contract_year=1`. ⭐ **Contrapartida a considerar antes de decidir:** o sync **#119** encontrou os 52 já nos rosters oficiais (`players_added=0`), isto é, **a replicação completou**; com o leilão de 2026 agora na cadeia da liga real, um rebuild [[F8]] futuro o classificaria como `fa_auction` — **o mesmo evento que cria o risco de dupla ingestão é o que faria o [[OFF26-34]] se auto-corrigir**. As duas coisas precisam ser decididas juntas. ⛔ Remédio **não arbitrado** (guarda de origem × guarda por conjunto × só runbook) — MAN-OFF26-IMPORT-CLASSIF-REG-F1 | **Média** (nada quebrado hoje; é armadilha armada) | 🔲 |
| OFF26-36 | ⭐ **O rollover NUNCA gravou evento na timeline — omissão de nascença, medida a 100%: 222/222 contratos avançados em 17/08/2026 sem evento de `PlayerHistory`** — observado pelo owner em 25/08 (Odunze/Caleb Williams "Ano 3/4" com último evento de renovação S2025; Fannin "Ano 2/4" **sem evento nenhum** de renovação) e medido no banco vivo. ⛔ **Não é regressão:** `do_rollover` grava **só `SalaryHistory`** desde a v1.0 (`git log -S "PlayerHistory" -- routes/offseason.py` = vazio; a rota admin aposentada pelo [[F11]] era idêntica — o "log history" da docstring sempre foi o SalaryHistory). **Os eventos S2025 que existem (219, todos `rollover:2025`) NÃO vieram de rollover nenhum:** todos com `created_at 2026-03-25 18:49` — são a **reconstrução one-shot** do backfill legacy ([admin.py:1329-1338](routes/admin.py#L1329-L1338), Entry 3: season = início + ano − 1), nota "Renovado (VALORIZAÇÃO)" da limpeza F7b, ref carimbada pela migração F8a. Nunca houve rollover ao vivo antes de 17/08/2026 (o app nasceu em março com `current_season=2025`). **O Fannin é o caso discriminante limpo:** em 25/03 estava em ano 1 → o loop `range(2, cy+1)` do backfill não gerava nada; o rollover de 17/08 o avançou ($1→$3, `VALORIZAÇÃO`, cy=2 no SalaryHistory) e não gravou timeline. **Reconciliação medida:** SalaryHistory season 2026 = **222 rollover** (190 valorização + 32 waiver ano 2 + **0 renovações pós-ano 4**) + 88 aquisições, tudo do rollover carimbado **17/08 21:34** num único minuto; lacuna por time soma 222 (12 times, 15–23 cada); dos 222, **194 ainda em roster** e 28 dropados depois (janela de 20/08). ⭐ **Achado de método — são TRÊS portas vivas que mutam contrato/estado sem gravar timeline:** o rollover (este item), `record_acquisition` (já registrado no [[OFF26-34]]) e o **passo 8 do sync** (marca `is_dropped=True` **sem evento** — os 258 `drop` do banco são todos do rebuild [[F8]], não do sync ao vivo). Quem grava: S1/trades ✅, aprovação de revisão ✅, `correct_player_salary` ✅, runners de correção ✅, F8 ✅ (mas **não produz** eventos de rollover — preserva os existentes via `LIKE 'rollover:%'` e **deleta** rows sem ref: evento futuro de rollover PRECISA nascer com ref para sobreviver a rebuild). **Consequência: só exibição** — nada calcula a partir de `PlayerHistory` (a reconciliação do F8 filtra por `_ACTIVE_ACQUISITION_TYPES`, que exclui `rollover`); as telas afetadas são `/player/<id>` e `/salary_history`. **Cada intertemporada sem conserto = +1 ano de lacuna**, e a reconstrução retroativa fica mais cara (⚠️ lateral medido: `salary_history` só tem rows de season **2026** — 294 jogadores; o salário histórico pré-2026 vive apenas nos 219 eventos do backfill). ⚠️ **Adendo material num caso de campo:** o "Ano 3/4" do **Caleb Williams está no censo CONGELADO dos 24 do [[OFF26-32]]** (sid 11560, timeline com drop 2025 + `fa_auction` 2025) — o rollover foi fiel a um insumo que aquele item já reconheceu errado (3→2 pendente); **não é achado novo, é o OFF26-32 visível em campo**. ⛔ Remédio não arbitrado (gravar na hora × reconstruir × ambos) — MAN-OFF26-ROLLOVER-HIST-REG-F1 → **MAN-OFF26-36 (F2, 09/09/2026)** | **Média** (nada quebra; a lacuna cresce +1 ano por intertemporada e o custo de reconstrução sobe) | ✅ 09/09/2026 (**MAN-OFF26-36-CLOSE** — smoke de PROD executado pelo owner: backup 761.856 B conferido → `--check` 222 → `--apply` 222 criados, pós-escrita 0→222, ref em todos → `off26_37_a_fix --check` 0 elegíveis; as 3 portas gravam AO VIVO desde `d115949`. ⚠️ Achado do fechamento: conta **17×7** da reconstrução de team_name fechada — 7 da F1 corretos + 8 trades de 05-06/09 + **2 falso-positivos (Hill/Mitchell)** por proxy `created_at` do sync ≠ hora da trade → 2 eventos com team_name anacrônico em prod, só exibição, SQL de correção opcional na seção. Detalhe no archive) |
| OFF26-37 | ⭐ **RÉGUA CANÔNICA de contrato vivo × morto (decisão de liga, 25/08/2026) + a única porta que a viola: o re-add do sync** — consolida três discussões da semana (regra do co-admin Michel sobre waiver, caso Aiyuk, lacuna do rollover [[OFF26-36]]) numa régua única, **fechada e não rediscutível**: **(1)** arrematado no FA auction → contrato **novo** do leilão (ano 1, salário do lance — o leilão zera tudo para quem passa por ele); **(2)** adquirido na temporada com contrato **VIVO** (drop dentro da janela de waiver) → **waiver mantém o contrato**; **(3)** adquirido **SEM** contrato vivo (drop de intertemporada não arrematado — não há waiver na intertemporada — ou janela vencida, regra 6.8) → contrato **novo**, ano 1. ⭐ **O discriminante é o estado do contrato no momento da aquisição — vivo ou morto — não a forma nem a data.** **A porta que a viola, medida:** o re-add do sync é UMA linha ([sync_sleeper.py:320](sync_sleeper.py#L320), `p.is_dropped = False`) que reativa **sem consultar contrato** — mantém para todos os casos, o que acerta o caso 2 **por acidente** e erra o caso 3; todas as demais portas de entrada (import do draft, 4 portas do `/auction`) passam por `record_acquisition`, que abre contrato novo — **a régua já vale em todas as portas menos uma**. Combinada com o rollover que **pula dropados** (`filter_by(is_dropped=False)`), a porta produz **contrato-fantasma**: congelado na contagem velha e reativado inteiro. **Classe medida no banco vivo (25/08): EXATAMENTE 2** — varredura dos 178 rosterados com `css<=2025` × keeper sheet congelada × arremates, controle inverso limpo (0 arrematados com css antigo): **Brandon Aiyuk** (sid 6803, AlexTheDawg — drop 12/08, não arrematado, re-add FA 25/08 04:21; em prod `cy=2 · css=2025 · fa_auction · $8`; devido caso 3: **ano 1 · 2026 · $1** — ⚠️ **único com efeito de CAP: $8 na folha quando o devido é $1**) e **Dontayvion Wicks** (sid 9486, Haliburton Time! — drop 20/08 na janela de cortes, não arrematado, re-add FA 25/08 13:12; em prod `cy=2 · css=2025 · free_agent · $1`; devido caso 3 — salário do morto **já é $1 = devido, zero efeito de cap**; o dano é só cy/css). **Os outros 7 adds de FA de 25/08 nasceram limpos** (não existiam no banco → stubs do sync, `cy=1 · css=2026 · unknown · $1 · needs_review`, criados 13:34 — a fila de revisão são exatamente eles; ⚠️ o prompt do arco listava 8 companheiros, a API mediu **9 adds**: o nono é Malik Davis 8800, também limpo). **Decisões do owner (25/08), que a F2 executa e não rediscute:** preencher retroativamente a lacuna de 2026 **e** gravar ao vivo; consertar as **três** portas omissas do [[OFF26-36]]; evento de drop registra **fato + fase** (intertemporada × temporada), sem interpretar consequência. **Computabilidade (veredito da F1):** a régua é computável **daqui para frente** com as três gravações; **não** retrospectivamente só com o banco — falta a **data do drop** (`is_dropped` é booleano sem carimbo; o insumo histórico vem da API de transações). Janela de waiver: **nada** no código/config — `waiver_clear_days=2` veio das settings da liga na API ([[WV1]]); fixar × ler ao vivo é decisão em aberto. ⚠️ **Caso que a régua não cobre, como pergunta:** o vaivém de **comissário** (equalização de 18-24/08 — 37 adds; JAX/Fairbairn/Loop dropados e devolvidos) — pela letra, drop de intertemporada mataria o contrato e rebaixaria rookie de floor(ESPN×1.2) para $1; o sistema manteve (intenção certa). Reparo da classe = **F2, com backup**; porta canônica = `record_acquisition` (caso 3 é aquisição nova; molde estrutural `wv1_fix_coorte_b`) — MAN-CONTRATO-VIVO-REG-F1/**-ARB**/**-F1**/**-F2B**/**-F2A**/**-CLOSE** | **Alta** | ✅ 26/08/2026 (**duas execuções em produção**: Grupo B `32e4cc0` — 11 contratos `cy 3→2`, trilha `fix:off26-37-b`, backup `/data/pre_off26_37_b_fix.db`; Grupo A `2374f4e` — 2 resetados ao caso 3 (`cy=1 · css=2026 · free_agent · $1`), trilha `fix:off26-37-a`, ESPN preservado, backup `/data/pre_off26_37_a_fix.db`; **−$7** de folha no AlexTheDawg. **Verificação independente por consulta** após ambas + **smoke web** confirmado pelo owner. ⭐ **O Goff (3163) ficou INTACTO em `cy=3`** — 48 jogadores tinham o mesmo estado no banco e só a cadeia da API o separou. Nasceram daqui [[OFF26-38]]/[[OFF26-39]]/[[OFF26-40]]/[[OFF26-41]]. Detalhe no archive) |
| OFF26-38 | **Passivo de salário do Stafford (sid 421, SAFIEL): `$2 → $3`** — raiz **distinta** da contagem corrigida no [[OFF26-37]], e por isso item próprio (decisão do owner, 26/08/2026). Com o contrato nascido em **2025**, o rollover de 17/08 levou o jogador a **ano 2** — e ano 2 de waiver/FA é **`floor(0,8 × ESPN)`**, não valorização. O rollover aplicou **valorização** (`MAX(prev, floor(0,5×ESPN))` = $2) porque o banco o contava a partir do contrato anterior. Com ESPN **4.0**, o devido é **`floor(0,8×4)` = $3**. ⭐ **Medido nos 11 do Grupo B: só ele se move** — os demais têm ESPN 1.0 e `floor(0,8×1)` = $1 = salário atual; **Jones foi verificado e NÃO se move** (limiar medido: move sse **`espn_adj ≥ 2,5`**). Porta: `models.correct_player_salary` (corrige salário com trilha — a mesma usada na coorte A do [[WV1]], `SALARY_FIXES`). ⚠️ **A correção de contagem já executada NÃO criou este passivo nem o agravou** — ele é anterior, e a régua do [[OFF26-37]] é o critério que o qualifica — MAN-CONTRATO-VIVO-CLOSE | Baixa (**$1** num único time; sem efeito em roster, board ou renovação) | 🔲 |
| OFF26-39 | ⭐ **Família de armadilhas de `record_acquisition` — a porta canônica de aquisição destrói dois dados quando o chamador não a conhece** (as duas medidas no arco [[OFF26-37]], uma delas por teste que a pegou em flagrante). **(1) O token de idempotência é DECEPADO por nota longa:** a porta monta `notes + " [ref:<event_ref>]"` e **só então** trunca em 200 ([models.py:445](models.py#L445)), enquanto `AuctionLog.notes` é `String(200)` — com nota de 178 chars o total dá **204** e o `[ref:]` some, de modo que `acquisition_already_recorded` deixa de reconhecer o alvo e **a reexecução escreve de novo**. ⛔ **Falha SILENCIOSA de idempotência numa porta que escreve salário.** **(2) O `espn_ref_value` é ZERADO:** `set_espn_value` atribui `player.espn_ref_value = adjusted` **antes** da guarda `if not adjusted: return` ([models.py:764](models.py#L764)) e o parâmetro da porta tem **default `0.0`** — chamar sem repassar o ESPN atual apaga o valor, e todo projetado futuro cai no piso. **Estado hoje:** ⛔ **a porta NÃO foi alterada**; os dois runners do arco a **contornam** (nota curta + `note_fits` que aborta antes de escrever; ESPN relido e repassado), e há **teste que demonstra cada armadilha viva** e teste que falha se o runner cair nela. **O que falta:** decidir se a correção é na porta (truncar preservando o token; exigir ESPN explícito ou não escrever quando ausente) ou se fica como contrato documentado dos chamadores — ⚠️ hoje **as 6 portas de produção** que chamam o helper estão sujeitas às duas. Vizinho do [[OFF26-34]] (o rótulo off-label do mesmo `AuctionLog`). **(3) acrescentada em 18/11/2026 (MAN-OFF26-42-FIX):** o `is_final` da linha do `espn_value_store` é **rebaixado para provisório** mesmo com o ESPN repassado (default `False` em `set_espn_value`); ⚠️ o **caso 3 do sync tem o mesmo efeito** (Bryce Young, `is_final=0` no horário do sync de 18/09); impacto baixo (o badge PROV ignora contratados); contornado no `off26_42_fix.py` com restauração pelo mesmo helper — MAN-CONTRATO-VIVO-F2A/CLOSE | **Alta** (silenciosa, em porta canônica de escrita de contrato) | 🔲 |
| OFF26-40 | **Caminho de banco RELATIVO no molde de runner cria banco vazio em `instance/` e a execução lê base sem tabela** — medido na F2A: `_db_path` devolvia o caminho como veio, e com `--db dynasty.db` o Flask-SQLAlchemy reescreve `sqlite:///dynasty.db` para dentro do `instance/` da app, **criando o arquivo lá**; o runner então falha com `sqlite3.OperationalError: no such table: players` — ou, pior, **leria um banco vazio como se fosse o alvo**. ⛔ **Em produção não dispara** (o caminho vem absoluto de `DYNASTY_DB`), o que manteve a armadilha **latente** desde o molde original. **Corrigido só no runner novo** (`.resolve()` em `off26_37_a_fix.py` e `off26_37_b_fix.py`, com o porquê no docstring e teste `test_db_path_e_sempre_absoluto`); ⛔ **`off26_32_fix.py`, `off26_20_fix.py`, `wv1_fix_coorte*.py` NÃO foram tocados — são artefatos já executados em produção**, e alterá-los criaria arquivo cujo comportamento não é mais o que foi executado (a mesma decisão que originou o `wv1_fix_coorte_b.py`). **O que falta:** decidir se o `.resolve()` entra nos runners antigos (contra a regra do artefato congelado) ou se vira só convenção do próximo molde — MAN-CONTRATO-VIVO-F2A/CLOSE | Baixa (só em ensaio local com `--db` relativo; produção imune) | 🔲 |
| OFF26-41 | **Deriva de documentação: o `CLAUDE.md` registra 54 testes do motor salarial e a suíte roda 62** — medido em 26/08/2026 (`python salary_engine_test.py` → `Ran 62 tests ... OK`). ⛔ **Registrado como item, não corrigido por conta própria**: a redação do `CLAUDE.md` é decisão do owner (restrição explícita da sessão MAN-CONTRATO-VIVO-CLOSE). ⚠️ **A classe importa mais que o número:** o bloco de comandos do `CLAUDE.md` fixa contagens de **14 suítes** e nada as verifica — cada uma pode ter derivado do mesmo jeito, silenciosamente, e a contagem citada é o que uma sessão futura usa para decidir se uma suíte "está verde na contagem vigente". Candidato natural a carona no [[O5]] (o auditor poka-yoke já existe e é read-only) — MAN-CONTRATO-VIVO-CLOSE | Baixa | 🔲 |
| OFF26-42 | ⭐ **Régua vivo × morto NO SYNC + arbitragem de comissário + fila de pendências** — fecha a porta que o [[OFF26-37]] mediu e deixou aberta (`is_dropped = False` sem consultar contrato): a transição dropado→rosterado agora passa por `contract_regua.decide_readd` (helper ÚNICO — janela `waiver_clear_days` da API ×24h, `created` nos DOIS lados; ⚠️ **refutação MEDIDA da decisão 8 do owner**: `status_updated` no add daria Goff Δ53,1h e INVERTERIA o veredito arbitrado em prod, e nos dois lados inverteria Jones Δ47,2h — só `created` reproduz o precedente canônico 69,2h/12,3h; **✅ `created` RATIFICADO pelo owner em 09/09/2026**). Caso 2 mantém + evento; caso 3 = ano 1 via `record_acquisition` com **canal real** (off-label [[OFF26-34]] fechado p/ chamadores novos); **comissário NUNCA muda contrato no sync** → pendência na fila `/admin/arbitragem` (tabela ADITIVA `ContractPendency`, molde M2 com race guard 409; veredito SUGERIDO pela âncora do congelamento [[OFF26-11]], degrada sem âncora; arbitragem SEMPRE humana: real×manobra / vivo×morto p/ sinais divergentes Δ×canal); pendência bloqueia SÓ o jogador dela, badge no roster. Decisão 7: varredura completa legs 0-18 (`status=complete` obrigatório; leg 0 medida VAZIA, intertemporada inteira na leg 1) — sem drop na varredura = morto por dedução; falha de API = nada muda + reporte. Fase pela DATA da tx × `season_start_date` do `/state/nfl` (offseason_mode NÃO é fonte, divergência só log). 38 testes novos (`contract_regua_test.py`, incl. guardas AST) — MAN-OFF26-36 (09/09/2026, decisão do owner sobre comissário do mesmo dia) | Alta | ⚠️ **implementado 09/09/2026; deploy `d115949` no ar e sync pós-deploy limpo (0 transições, fila vazia — CONFORME O DESENHO: a fila nasce de transições observadas, não de varredura retroativa). Pendência ÚNICA E NOMEADA: o primeiro caso REAL** — re-add pela régua (waiver de terça) e/ou transação de comissário na fila — a arbitragem só se prova com dado real. ⛔ **1º caso real com efeito de cap REPROVA (18/11/2026, MAN-MCLAURIN-SALARIO-REG-F1):** Terry McLaurin (5927, Trust The Process) exibido **$13 · cy3 · css2024** quando o devido é **$1 · ano 1 · 2026 · free_agent** (caso 3: drop 20/10 19:15 → add FA 23/10 00:50, Δ 53,6h > 48h) — a ressalva "drop+re-add inteiro entre dois syncs é invisível" materializou; coorte com cap = 2 (McLaurin −$12 confirmado; Keaton Mitchell −$6 presumido) + 11 só de contagem; reparo e conserto da porta = decisão do owner (seção). **Reparo construído e ensaiado na mecânica (18/11, MAN-OFF26-42-FIX):** `off26_42_fix.py` (5 alvos pela porta canônica, marca `tx:<add>`, ESPN e `is_final` restaurados, `--exclude 12495` p/ o Gordon, guardas de banco/pendência/régua ao vivo/`is_my_team`); 31 testes; prod pendente: ensaio na cópia dentro do Render → aprovação → execução pelo owner. **PRODUÇÃO (18/11, owner, MAN-OFF26-42-PROD-REG): 4 de 5 aplicados às 20:13 UTC** (McLaurin, K. Mitchell, Dell, K. Williams → $1·ano 1·2026·free_agent; folha t8 168→156, t4 245→239, liga 2332→2314; smoke OK: McLaurin $1, IR, proj. 2027 $16). **Abertos:** Gordon (aguarda aviso ao dono do time 12) e fechamento da porta no sync. **Porta fechada no código (18/11, MAN-OFF26-42):** o sync decide re-add pelas TRANSAÇÕES (corte D1 09/09, marcador D2, D3 amplo, regra da cadeia do owner, guarda (d) do arremate, ESPN restaurado, SyncLog), liberação pela env `REGUA_POR_TRANSACAO=1`; conjunto declarado do 1º sync = 0 contratos · 2 manter · 3 pendências · 14 drops; 29 testes novos, 33 suítes verdes. **LIBERADO EM PRODUÇÃO (19/11, owner, MAN-OFF26-42-CLOSE):** deploy `45774c4` conferido; ensaio na cópia às 15:03 UTC (0·2·3·14 CONFERE, 2º sync com zero escrita, vivo intacto); backup 950.272 B; chave ligada; sync às 15:10 UTC com o `--compare` reproduzindo o conjunto nas 4 classes; smoke OK (33 em arbitragem, Trust The Process $156, drop de 20/10 do McLaurin na timeline); guarda (d) e chave ratificadas. **Reparo 5 de 5:** Gordon (12495) aplicado às 18:42 UTC depois do aviso à liga (backup 958.464 B; `--check` 1/1, 4 já registrados, 0 bloqueados, 7/7 controles; time 12 mantido, ESPN idêntico, folha inalterada); verificação final com 5927/9511/9502/12547/12495 em $1·ano 1·2026·free_agent e folha da liga em 2314. **Aberto (único):** retirar a chave depois de um ciclo de waiver sem ocorrência. Registrados à parte: [[OFF26-45]], [[OFF26-46]], [[OFF26-47]] |
| OFF26-43 | **O painel de intertemporada não sabe que a temporada começou** — junta [[M1-FOLLOWUP]] e o achado (a) do [[UX33]] numa raiz só: `offseason_mode` é setada `"true"` SÓ no rollover e **nunca revertida por código** (F1 do [[OFF26-9]]; medido de novo em 09/09 — `true` com a temporada em curso, e o sync da régua [[OFF26-42]] loga a divergência a cada execução), e o **passo 6** exibe Pendente para sempre por derivar de `CutWindowAudit`, artefato **aposentado em 07/08** ([[OFF26-1]] ETAPA2). **Direção do owner (09/09/2026):** passo 6 passa a derivar do artefato que o fluxo de 2026 realmente produz (`LateDropAudit` da urna e/ou lista de exclusão congelada [[OFF26-11]]) e o painel ganha ação explícita **"encerrar intertemporada"** que desliga `offseason_mode`; [[M1-FOLLOWUP]] e [[UX33]](a) **fecham por absorção** quando este fechar; UX33(b) segue separado. Medida provisória (UPDATE manual no Render Shell) documentada na seção — MAN-OFF26-36-CLOSE. Flip re-medido em 21/09 pela F1 do [[OFF26-44]]: sem gate funcional interno | Média | 🔲 |
| OFF26-44 | **Flags de ciclo do AppConfig sem evento de reset (a classe)** — gravadas uma vez por ciclo, nada as devolve ao estado inicial do ciclo seguinte. F1 (21/09) mediu **seis** na classe: `offseason_mode` ([[OFF26-43]]), `rollover_done` ([[L4]]), `rookie_draft_done`, `auction_done`, `espn_values_updated`, `season_locked`; mais duas mortas (`season_closed`, `offseason_step`), `playoffs_started` sem evento e a agenda da urna. **Motivação nova:** `app_config` é **contrato externo** e a réplica do `dynasty.db` de prod pelo Optimizer faz das flags insumo de valoração (fase decidida por `offseason_mode`). Premissa "admin desliga manualmente" **refutada**: não há interruptor para `offseason_mode` nem `rollover_done`. Escopo: decidir e implementar o evento de reset de cada flag (ou derivá-la por evidência + season, molde [[OFF26-29]]); decisão do owner, flag a flag. [[M1-FOLLOWUP]] repriorizado Baixa→Média — MAN-FLAGS-CICLO-REG-F1 | Média | 🔲 |
| OFF26-45 | **A fila de arbitragem só cresce** — 33 pendências abertas em 19/11, nenhuma com veredito desde setembro; 4 já superadas por um caso 3 posterior (11539, 2505, 7839, 96); cada rodada de waiver acrescenta claims com Δ > 48h desde o drop, que caem em `sinal_divergente`. Questão de fundo = critério da janela (estrita × ciente do lock semanal), decisão de LIGA; a política da fila é do owner. Só registro, sem diagnose — MAN-OFF26-42-CLOSE | Média | 🔲 |
| OFF26-46 | **Timeline do McLaurin fora de ordem:** o evento de valorização do ano 3 (rollover de agosto) aparece depois do add de outubro. Observação de campo do owner no smoke de 19/11, só registro, sem diagnose. A metade "nome do time" da mesma observação foi anexada ao [[S4]] — MAN-OFF26-42-CLOSE | Baixa | 🔲 |
| OFF26-47 | **Verificação: 8 jogadores com aquisição `unknown` (18/11) × 0 em revisão pendente no painel (19/11)** — sids 12634, 12491, 13297, 13333, 7562, 12961, 5119, 11593; a consulta só de leitura para o owner está na seção. Só registro, sem diagnose — MAN-OFF26-42-CLOSE | Baixa | 🔲 |
| SEA26-1 | **Cadastro de ligas/participantes + ingestão de confrontos via Sleeper** — base da campanha [[SEA26]]: ligas configuráveis (id, plataforma, tipo **confrontos × guilhotina**, semanas de playoff e formato da chave), **mapa usuário↔time POR LIGA** (⚠️ os participantes diferem entre ligas, e o `User.team_id` de hoje é **um** time só — [[M12]]/[[M17]]), leitura de matchups por semana + resultado (quem venceu; quem foi eliminado). **Só Sleeper** (Dynasty e Chopp); ESPN entra pelo gate do [[SEA26-4]]. Tabelas **aditivas** — ⛔ zero efeito em cap/contrato/salário e no `dynasty.db` que o Optimizer lê. **Absorve [[L2]]** — MAN-SEA26-REG | Alta | 🔲 |
| SEA26-2 | **Pick'em semanal (as 3 ligas)** — regras **fechadas pelo owner em 09/09/2026** e transcritas na seção: palpite no vencedor de cada confronto (6/semana; playoffs 15–17 só chave de cima, 2+2+1) e, no Chopp, no **eliminado** (semanas 1–12); 1 ponto por confronto; Chopp vale nº de sobreviventes com **mínimo 3**; tetos **89/89/81**. ⭐ **Aritmética conferida nesta sessão — fecha, e DERIVA dois fatos que o enunciado não declarava**: temporada regular = **semanas 1–14** (único valor que dá 89) e **Chopp não tem palpite de confronto** (81 = só eliminações). Lock único no **kickoff do 1º jogo da semana** (molde da urna [[OFF26-10]]: lock por horário, sem revelação antes do lock); ranking por liga + geral (soma das 3, teto **259**, só quem joga as três, sem prêmio); desempate: acertos em playoffs → acertos na semana mais recente; backfill manual da semana 1 marcado como backfill. Depende do [[SEA26-1]] — MAN-SEA26-REG | Alta | 🔲 |
| SEA26-3 | **Tela de confrontos para o podcast** — escalações lado a lado por confronto, pontos reais e **projeção da própria plataforma** (Sleeper), legível em desktop; a MESMA tela alimenta o palpite do [[SEA26-2]] (uma superfície, dois usos). Depende do [[SEA26-1]] — MAN-SEA26-REG | Média | 🔲 |
| SEA26-4 | **Probe ESPN (op, read-only)** — a API de fantasy da ESPN responde **a partir do Render**? Via biblioteca `espn-api` (cwendt94), cookies **SWID/ESPN_S2** de liga privada em **variável de ambiente, ⛔ nunca no repo**. Veredito esperado: viável no servidor × exige coleta local + rota de ingestão. ⚠️ **[[E3]] é evidência ADJACENTE, não o mesmo caso**: lá o bloqueio é do **site/PDF** da ESPN ao IP de datacenter; aqui é **outro host e outra autenticação** — precedente de risco, não conclusão. **GATE** da inclusão da liga ESPN em [[SEA26-1]]/[[SEA26-2]]/[[SEA26-3]] — MAN-SEA26-REG | Média | 🔲 |
| SEA26-5 | **Cruzamento de fontes de projeção** (Sleeper × ESPN × externa) na tela do [[SEA26-3]] — ⛔ **explicitamente FORA do caminho crítico do pick'em**. Depende do [[SEA26-3]] e do [[SEA26-4]] — MAN-SEA26-REG | Baixa | 🔲 |

---

## Itens Pendentes

> **Itens ✅ (concluídos): o detalhe vive em `improvements_archive.md`** (movido verbatim; este arquivo mantém só 🔲/⚠️). O **Status Rápido acima é completo** (todos os IDs, inclusive ✅) — é o namespace e a baseline de dedupe. Regra O3: ao marcar ✅, mover a seção no fechamento da sessão.

---

### Q1 — Script de Simulação de Temporada Completa
🔲 **Pendente** — Prioridade **Média**

**Problema:** O season rollover (passo 4 do offseason, `routes/offseason.py`) aplica VALORIZAÇÃO, incrementa `contract_year`, e renova contratos expirados. Esse processo é irreversível e afeta todos os 278+ jogadores. Hoje não há como validar o resultado antes de rodar em produção.

**Proposta:**
1. Script CLI (`simulate_season.py`) que roda o rollover completo em memória (sem gravar no banco)
2. Input: estado atual do `dynasty.db` + ESPN ref values
3. Output: tabela comparativa por jogador: salary atual → salary projetado, contract_year atual → próximo, renovações, jogadores que seriam cortados por cap
4. Reusar `salary_engine.py` que já é puro (zero DB dependencies): `full_contract_table()`, `project_next_salary()`, `valorization_rule()`
5. Flags opcionais: `--team <nome>` (filtrar por time), `--over-cap-only` (só mostrar times que estouram)

**Uso:** Dev/comissário only. Rodar antes do passo 4 do offseason para validar que nenhum salário ficou absurdo.

**↔ Cross-ref (11/12/2026):** [[C2]] (horizonte de contratos por time no cap projector) usa as
mesmas funções puras do `salary_engine` para outra pergunta — vizinho, não duplicata.

---

### M3 — Exportar Estado da Liga para Visualização Externa
🔲 **Pendente** — Prioridade **Baixa**

**Problema:** Com X1 os owners passam a ter acesso ao Manager. Mas pode ser útil ter um endpoint `/api/estado` que retorne JSON com rosters, salários e picks — para uso futuro no Optimizer ou para owners que queiram consumir os dados.

**Proposta:** Endpoint GET `/api/estado` retornando JSON read-only. Sem autenticação especial além do `@login_required`. Não expor dados sensíveis (sem `is_admin`, sem emails).

---

### M4 — Banner de Sync Desatualizada
🔲 **Pendente** — Prioridade **Baixa**

**Problema:** Quando o Sleeper sync falha no startup (timeout ou API fora), o usuário não tem indicação visual de que os dados podem estar desatualizados.

**Proposta:** Banner visível em todas as páginas com timestamp da última sync e botão "Sincronizar agora". Só exibir quando a sync está desatualizada. Fonte de dados: `SyncLog.query.order_by(SyncLog.synced_at.desc()).first()`.

---

### M6 — Importar Resultados de Temporada para Atualizar ESPN Ref Values
🔲 **Pendente** — Prioridade **Baixa**

**Problema:** Hoje a atualização de ESPN ref values é feita manualmente via PDF (passo 3 do offseason workflow, `espn_pdf_parser.py`). O processo exige download manual do PDF, upload no Manager, e matching de nomes.

**Proposta:** Criar pipeline que leia CSVs de stats por temporada (já disponíveis em `data/`: receiving, rushing, passing) e atualize os ESPN ref values automaticamente. Dados brutos já existem — falta o pipeline de processamento.

**Nota:** Os CSVs em `data/` são sementes desse trabalho. Formato e fonte dos dados futuros a definir.

**↔ 14/12/2026 ([[C3]], MAN-C3-F1):** os CSVs são estatísticas PFF de 2025, locais e fora do git.
Como escrito, este item escreveria a coluna oficial `espn_ref_value` com um valor que não é a
tabela ESPN, o que colide com o isolamento da previsão do C3 e com o gate do [[OFF26-25]]. O
destino (insumo do C3 ou fechamento) é decisão do owner listada na F1 do C3.

---

### M17 — Personalização por usuário logado (default team + cap widget)
⚠️ **Implementado (F2) — pendente smoke em produção** — Prioridade **Alta** — prompt MAN-M15-REG (ID remapeado: M15 já era o Lottery)

**CONTEXTO**
Feedback de produção do Michel (owner do team_id=8, "Trust the Process") em
07/06/2026, via screenshots no WhatsApp. Com o multi-usuário (X1) ativo e os 12
owners acessando o Manager, surfaces que assumem um único usuário ficaram expostas.

**PROBLEMA / OPORTUNIDADE**
Duas surfaces ignoram o usuário logado e mostram dados do time do admin (Cangaceiros
da Colina): (1) ao abrir o site, o primeiro time exibido é o do Erico, não o do
usuário logado; (2) o widget de cap no topo mostra "$255/$200" — valores do
Cangaceiros — estático para todos os usuários, em vez de puxar o cap do time de quem
logou. Para um app multi-usuário, o estado padrão deve ser centrado no time do
próprio owner.

**DISCUSSÃO**
- O valor $255 do screenshot bate com o active_salary atual do Cangaceiros
  (confirmado pós MAN-S1-FIX), indicando que o widget renderiza o time errado, não
  um valor stale.
- Hipótese de causa raiz comum: resquício do conceito single-user "my team" (flag
  legada em vez de `current_user.team_rel`). M9/M13 já usam o padrão correto
  (`my_team_name = current_user.team_rel.name`), então existe precedente canônico.
- Possível que existam outras surfaces com o mesmo vício além das duas reportadas —
  F1 deve mapear o conjunto completo antes de fechar escopo.

**DECISÕES JÁ TOMADAS**
- Um único item para as duas surfaces (mesma família de causa raiz).
- Padrão alvo: derivar o time padrão de `current_user`, com fallback definido para
  admin/usuário sem time vinculado (comportamento exato a decidir na F1).

**ALTERNATIVAS DESCARTADAS**
- Dois itens separados (um por surface): rejeitado — fix fragmentado arriscaria
  corrigir uma surface e deixar a outra com a mesma raiz.

**QUESTÕES EM ABERTO** (F1)
- De onde vem hoje o "time padrão" da home e o time do cap widget? Mesma fonte?
- Quais outras surfaces assumem "my team" fixo?
- Qual o fallback para usuário sem time vinculado (team_id NULL) e para o admin?
- O cap widget tem réplica de lógica em JS/template além do backend?

**F1 — ACHADOS (diagnose read-only, concluída)**

Confirmada a hipótese de causa raiz: nenhuma surface reportada deriva de
`current_user.team_rel`; todas ancoram no conceito legado single-user
(`MY_TEAM_NAME` em `models.py:12` / flag `Team.is_my_team`), que resolve sempre
para o time do admin (Cangaceiros). O `$255` bate com `active_salary()` real do
Cangaceiros → time errado renderizado, não valor stale.

*Conjunto completo de surfaces com "my team" fixo:*

- **Funcionais** (renderizam dados/estado do time errado):
  1. Home — default do roster: `routes/roster.py:53` (`request.args.get("team", MY_TEAM_NAME)`).
  2. Home — fallback do roster: `routes/roster.py:63` (`Team.query.filter_by(is_my_team=True)`).
  3. Cap widget — chip JS: `templates/base.html:157-167` (`teams.find(t => t.is_my_team)` sobre `/api/teams`).
  4. Cap widget — título: `templates/base.html:71` (string `"Cangaceiros da Colina"` hardcoded).
  5. Cap Projector — pré-seleção: `routes/salary.py:22-25` (`Team.query.filter_by(is_my_team=True)`).
- **Cosméticas** (enfeite visual no time do admin para qualquer usuário):
  6. Tag "EU" no dropdown "Times ▾": `templates/base.html:51` e `:116` (mobile).
  7. League Hub — destaque do card `league-card-mine` + tag "EU": `templates/league.html:12,25`.
  8. Header do roster — prefixo 🏆: `templates/roster.html:15` (`summary.team.is_my_team`).

*Réplica, não fonte única:* a resolução do "meu time" existe em quatro lugares no
padrão legado — rota Python (home + cap projector), JS client-side (chip),
literal hardcoded (título do chip). O cap widget **re-resolve no cliente** (não
consome valor server-side); o server não envia "qual é o time do usuário" ao
template.

*Precedente canônico a replicar:* derivação por `current_user.team_rel` já
coexiste em `/team/<id>` (`routes/league.py:103-110`), banner M1
(`routes/roster.py:89-92`) e picks (`routes/picks.py:81`) — inclusive já tratam
`team_rel is None` como estado neutro.

*Fallback hoje:* as surfaces fixas não quebram com usuário sem time — mostram o
time do admin **por acidente**, não um estado neutro. As surfaces canônicas já
tratam `team_rel is None` (estado neutro / `my_team_name=None`).

*Observação:* `MY_TEAM_NAME` é importado em `routes/trades.py:9` mas **não** usado
para default (pré-seleção é só via query param M14) — import possivelmente morto.

**DECISÕES DE ESCOPO F2 (owner, pós-F1)**
1. **Fallback para usuário sem time vinculado (team_id NULL): estado neutro**
   (sem time, sem cap) — alinhado ao padrão canônico já existente
   (`team_rel is None` → neutro em `/team/<id>` e M1).
2. **Surfaces cosméticas entram na F2 junto com as funcionais** — mesma
   causa-raiz; corrigir num só passo (as 8 surfaces acima).
3. **Cap widget passa a resolução server-side, eliminando a réplica JS** —
   reaproveitar o padrão de context processor já usado na navbar
   (`inject_nav_teams` em `app.py:90-99`).

**F2 — IMPLEMENTAÇÃO (08/06/2026, ⚠️ validado em localhost)**

*Fonte única server-side:* novo context processor `inject_user_team` (`app.py`)
injeta `g_user_team` (= `current_user.team_rel` ou `None`) e `g_user_team_cap`
(= `active_salary()`) em todos os templates. É a única resolução do "time do
usuário" nas surfaces de exibição; replica o precedente canônico (`/team/<id>`,
M1, picks). Usuário sem time → `None` → estado neutro.

*8 surfaces unificadas:*
1. Home default — `roster.py:index` deriva de `current_user.team_rel.name`;
   `?team=` ainda permite ver outro time; fallback robusto cai no próprio time, não
   num time fixo; sem time → neutro (`summary=None`).
2. Home fallback — eliminado `filter_by(is_my_team=True) or teams[0]`.
3. Cap chip valor — renderizado server-side em `base.html` a partir de
   `g_user_team_cap` (réplica JS `loadCapChip` removida).
4. Cap chip título — `title="Cap: {{ g_user_team.name }}"` (literal "Cangaceiros
   da Colina" removido).
5. Cap projector — `salary.py` pré-seleciona `current_user.team_rel`.
6. Tag "EU" dropdown Times (desktop+mobile) — `t.id == g_user_team.id`.
7. League Hub `league-card-mine`+EU — `_build_team_card` recebe `my_team_id` do
   usuário logado; flag legada `team.is_my_team` não é mais lida.
8. Header roster 🏆 — `summary.team.id == g_user_team.id`.

*Limpezas:* import morto `MY_TEAM_NAME` removido de `routes/trades.py` e
`routes/roster.py`; projeção `Team.is_my_team` removida de `inject_nav_teams`
(`app.py`) — agora dado morto na navbar. A flag `is_my_team` permanece como
**dado** escrito pelo sync (schema/`sync_sleeper.py`/`record_acquisition`/
`/api/teams` to_dict) — apenas deixou de ser fonte de "time do usuário".

*Validação localhost (test_client, DB copiado, login via sessão):* 8/8 critérios.
Michel (team 8) → home + chip `$183/$200` "Trust The Process"; Erico (team 5) →
Cangaceiros; usuário sem time → neutro (200, "Sem dados", sem chip); cap projector
pré-seleciona o time certo; `league-card-mine`/🏆 no time do usuário; chip
server-side sem `teams.find`/`loadCapChip`. `salary_engine_test.py` 48/48.
**Pendente:** smoke em produção (login real dos owners).

**EMENDA (26/08/2026, MAN-CONTRATO-VIVO-CLOSE) — a coorte B mudou de tamanho efetivo sem ser
tocada.** O runner `wv1_fix_coorte_b.py` segue **pronto e NUNCA executado** (9 candidatos), mas
**três deles — `3451` Fairbairn, `8259` Dicker e `NE`** — foram corrigidos em produção pelo Grupo B
do [[OFF26-37]] (`cy 3→2`, trilha `fix:off26-37-b`, 26/08/2026), pela **mesma régua** e para o
**mesmo valor**.

⭐ **Sem risco de dupla aplicação, e isso foi medido antes de executar:** o `triage` de lá trata
`contract_year == new_year` como **`skipped`** ("já é 2 — nada a fazer"), **não** como abort — logo
a coorte B continua escrevendo normalmente os **outros 6**. ⚠️ **O custo é operacional:** o
`--check` sairá em **exit 1** por `elegíveis ≠ alvos`, e a execução exigirá **exclusão documentada**
no molde já usado no precedente do **Goedert** (`DROPPED_2026` do `off26_32_fix.py`, commit
`7eaa2aa`) — a exclusão é auditável, nunca silenciosa.

⛔ **Ordem, para quem retomar:** o [[OFF26-37]] rodou **primeiro** por decisão do owner; a coorte B
roda **depois**, com os 3 declarados fora por motivo. O inverso também seria seguro, mas o registro
do que aconteceu é este.

**DEPENDÊNCIAS**
- Depende de: nenhum item aberto (X1 concluído). Bloqueia: nenhum.

---

### WV1 — Salário de aquisição via waiver sem drop tratado como FA
🔲 **Pendente** — Prioridade ~~Média~~ **Alta** (agenda: semana pós-auction; promovido em
19/08/2026 pelo caso Cam Little — forense [[OFF26-31]]) — MAN-WV1-REG → **MAN-WV1-REG-JANELA**
(19/08/2026: emenda da **janela de waiver**, abaixo — o item passa a cobrir o predicado COMPLETO)

**CONTEXTO**
Regra de aquisição emergida em discussão de 08/06/2026 (durante o MAN-M18). A liga
distingue dois caminhos de aquisição fora de draft: **waiver** e **free agency (FA)**.
Um jogador é adquirido via waiver quando **nunca foi dropado por nenhum time**; caso
contrário, via FA. O salário atribuído ao contrato difere conforme o caminho.

Caso ilustrativo (Puka, rookie year): plausível que um rookie não seja draftado no
rookie draft e, após boa performance na semana 1, vire alvo de disputa via waiver.
Como nunca foi dropado por nenhum time, a aquisição se dá por **waiver** — mas o
salário deve ser tratado **como se viesse via FA**, justamente porque não houve drop
prévio.

**PROBLEMA / OPORTUNIDADE**
A lógica atual de criação de contrato (`record_acquisition` → `salary_engine`) resolve
salário por tipo de aquisição, mas a distinção **waiver-sem-drop → salário-como-FA**
ainda não está representada. Sem isso, uma aquisição via waiver de jogador nunca
dropado poderia receber tratamento de salário incorreto quando a regra for
implementada.

**DISCUSSÃO**
- O caminho (waiver vs. FA) depende do **histórico do jogador**: existência ou não de
  drop prévio por algum time.
- Quando não houve drop, o salário segue a regra de **FA** mesmo que o mecanismo de
  aquisição seja waiver.
- A regra toca o helper canônico (`record_acquisition`) e potencialmente o histórico
  (`PlayerHistory` / `AuctionLog`) — relevante para **não remover ainda** campos hoje
  "mortos" no payload (decisão do MAN-M18: preservar `created_at` de `AuctionLog` e do
  salary history, pois podem virar campos vivos aqui).
- Regulamento da liga a confrontar na F1 (cláusulas de waiver/FA e salário associado)
  antes de fechar escopo.

**DECISÕES JÁ TOMADAS**
- Waiver de jogador **nunca dropado** → salário tratado como **FA**.
- Registro agora, implementação adiada (depende do pacote offseason / lógica de
  aquisição).
- Campos de timestamp hoje não exibidos (`AuctionLog`, salary history) **preservados**
  — possíveis consumidores desta regra.

**ALTERNATIVAS DESCARTADAS**
- (a definir na F1)

**QUESTÕES EM ABERTO** (F1)
- Como a aplicação sabe hoje se um jogador foi dropado por algum time (fonte do sinal:
  Sleeper transactions, `PlayerHistory`, flag)?
- O regulamento define salários distintos para waiver vs. FA além do caso sem-drop?
  Quais valores/regras exatas?
- O `record_acquisition` já recebe o tipo de aquisição de uma fonte confiável, ou o
  tipo é inferido?
- Esta regra de salário tem ou terá réplica (JS do cap projector, preview de draft
  import)?

**EMENDA — A JANELA DE WAIVER COMO DISCRIMINADOR DO CANAL (19/08/2026, MAN-WV1-REG-JANELA)**

Discussão da liga em 19/08/2026 (owner + Rafa + Michel, co-admins) trouxe a **segunda face do
mesmo predicado**. O item nasceu cobrindo só um lado; passa a cobrir o critério completo:

| Face | Situação | Por que o contrato anterior não vale |
|---|---|---|
| **1 (já registrada)** | waiver de jogador **nunca dropado** (caso **Puka**) | não existe contrato anterior a carregar |
| **2 (nova)** | waiver **fora da janela** aberta pelo drop daquele jogador (caso **AD Mitchell**) | o contrato anterior **já morreu** quando a janela do drop fechou |

**Regra candidata (a F1 confirma, o owner decide):** o claim de waiver só carrega o contrato
anterior quando **VENCE O PRIMEIRO PROCESSAMENTO DE WAIVER APÓS O DROP daquele jogador**.
Qualquer claim posterior é **aquisição nova**.

**O regulamento já contém o discriminador — é texto, não invenção nossa:**
- **6.8** fecha dizendo que o jogador só segue a valorização/**6.6** se *"virar Free Agent (ou
  seja, passar pelos waivers sem nenhum bid)"*;
- **7.1.3** lista as três situações em que um jogador **volta** a ser waiver — incluindo *"quando
  seu time da NFL joga"*;
- **7.1.6**: após o processamento, os disponíveis viram Free Agents e **voltam a ser waiver na
  rodada seguinte**.
⇒ **Existem waivers que NÃO são o waiver do drop**, e o regulamento os trata como aquisição
nova. **O código nunca representou essa distinção temporal** (confirmado na análise abaixo).

⚠️ **Relação com a arbitragem de 05/08/2026 ([[OFF26-20]]-F1C) — refina, NÃO reabre.** A decisão
vigente é *"a identidade do time é irrelevante; o que decide é o CANAL"*, com o waiver descrito
como *"quem vence leva o jogador com o contrato que ele tinha, para qualquer time"*. Esta emenda
**não toca** a parte da identidade do time. Mas ⛔ **ela acrescenta uma condição que a
arbitragem não enunciou**: o "quem vence leva o contrato" passa a valer **só no primeiro
processamento após o drop**. Formulado em 05/08 de modo categórico, o enunciado agora ganha
recorte temporal — e o owner **confirmou no prompt completo de 19/08** que é
**refinamento, não reversão**: *"este registro acrescenta um qualificador TEMPORAL ao que
conta como canal waiver — não reabre aquela arbitragem"*. Ponto fechado; sai da pauta da F1.

**CASO ÂNCORA — AD Mitchell (WR, NYJ)**
⚠️ **Valores lidos da transaction history na TELA do Sleeper — a F1 deve reconferir contra a
API/banco antes de qualquer conclusão** (mesma ressalva de fonte da F1C-VERIFY do [[OFF26-20]]).

| Data | Evento | Time | Valor |
|---|---|---|---|
| 26/08/2024 | DRAFTED | rafaelferreirap | $3 |
| 04/08/2025 | DROPPED to waivers | rafaelferreirap | — |
| 31/08/2025 | DRAFTED (leilão FA 2025) | fernandomxf | $2 |
| 14/10/2025 | DROPPED to waivers | fernandomxf | — |
| **04/11/2025** | **ADDED from waivers** | **michelzela** | **bid $18** |

**Intervalo drop → add: 21 dias.** O claim de 04/11 é waiver de **virada de rodada** (7.1.3.c),
não o waiver do drop de 14/10. Observação a confirmar na F1: **14/10 e 04/11 caem os dois numa
terça-feira**, o que é consistente com processamento semanal de waiver renderizado em outro fuso
— reforço (não prova) de que são eventos de processamento, e não adds avulsos.

**SETTINGS DA LIGA NO SLEEPER** (print de 19/08/2026 — a F1 confirma contra a **API**, não
contra o print): tempo em waivers após drop = **2 dias**; processamento **quarta-feira, 3h**;
custom daily waivers **desligado**. ⚠️ Tensão a reconciliar na F1: as duas datas do caso âncora
renderizam como **terças** — processamento de quarta 3h só vira terça em fuso ≥3h atrás da
referência; dia e fuso precisam sair da API, não de inferência.

**HIERARQUIA DE CRITÉRIO — decisão de PREFERÊNCIA do owner (19/08/2026; não é decisão de
implementação):**
1. **(1º)** derivar do **calendário de processamento**: o claim carrega contrato apenas se
   venceu o **primeiro processamento após o drop** — o critério fiel à **6.8**; adotar **SE**
   a F1 confirmar viabilidade (dado disponível e cálculo confiável);
2. **(2º)** fallback: janela em horas lida da **SETTING DA LIGA via API** do Sleeper (tempo em
   waivers após drop) — ⛔ **nunca constante hardcoded**;
3. **(3º)** **72h fixas somente como último recurso**, se a API não expuser a setting.
Nota de coerência: 72h ≠ os 2 dias da setting lida em print — o degrau (3º) é paraquedas para
API opaca, não espelho do dado; se a setting for legível (degrau 2º), ela vence.

**REQUISITO DE DESENHO — decisão do owner (19/08/2026), não questão aberta:** o **veredito do
claim** (carrega contrato × aquisição nova) e/ou a **regra/janela vigente na época do add**
ficam **GRAVADOS no evento histórico** (snapshot), de modo que um rebuild futuro **respeite o
snapshot em vez de recalcular** com a regra do momento do rebuild. Interação medida que a F1
deve mapear: o passo 6 do rebuild canônico **[[F8]] re-deriva `acquisition_type` e
`contract_start_season` dos eventos crus** ([sync_sleeper.py:1200-1269](sync_sleeper.py#L1200))
— sem snapshot, um rebuild pós-mudança-de-regra reclassificaria claims antigos com a régua
nova. Relação com o MAN-M18: os timestamps hoje não exibidos (`AuctionLog.created_at`, salary
history) foram **preservados exatamente como possíveis consumidores desta regra** (ver
DECISÕES JÁ TOMADAS acima) — este requisito é o consumidor que aquela preservação antecipava.

**ANÁLISE PRÉ-EXECUÇÃO DESTE REGISTRO (19/08, read-only — evidência, não decisão):**

1. **Identificação de CANAL está correta hoje e vem da API → CONFIRMADO.**
   [sync_sleeper.py:946-950](sync_sleeper.py#L946-L950): `type_map` traduz `tx["type"]` —
   `waiver → fa_waiver`, `free_agent → free_agent`, `commissioner → commissioner` — e o rótulo
   sobrevive em `PlayerHistory.event_type`. É o achado T1 da F1C do [[OFF26-20]], reconferido.
   O `fa_waiver` **já entrou** em `_WAIVER_TYPES` ([salary_engine.py:51](salary_engine.py#L51)),
   que hoje agrupa `waiver / free_agent / fa / fa_waiver` — o agrupamento que o [[REG1]] põe em
   pauta.
2. **Nenhum qualificador temporal ligando claim → drop, em nenhuma superfície → CONFIRMADO**, e
   mais forte do que a premissa supunha: **`PlayerHistory` não tem coluna de instante do
   evento**. O `created_at` é a hora da **escrita da linha**; o `tx["created"]` da API é usado
   só para **ordenar** durante o rebuild e é **descartado** na gravação
   ([sync_sleeper.py:1186-1195](sync_sleeper.py#L1186-L1195)).
3. **O que sobra de temporal no banco** (insumo real da F1, medido):
   - a **leg (semana da NFL)** vive no texto de `notes` — `"fa_waiver (leg 12, tx <id>)"` — não
     estruturada, mas presente; e a leg é **granularidade semanal**, que é a cadência do
     processamento de waiver;
   - `sleeper_event_ref` = `tx:<transaction_id>` ⇒ o instante é **recuperável pela API** a
     qualquer momento.
   ⇒ a pergunta "há timestamp confiável?" tem resposta **medida**: **não no banco; sim na API**,
   com um proxy semanal já persistido em texto.
4. **FAAB:** não capturado pelo sync — mas ⛔ **"perdido" é falso**: a VERIFY do [[OFF26-20]] já
   leu bids reais na API (Dike $8, Gadsden $16, Shough $18, Tucker $66, Stafford $35). Aplicar o
   *"sem nenhum bid"* da **6.8** ao pé da letra é **viável**, ao custo de uma leitura de API —
   não é bloqueio de dado.

**QUESTÕES EM ABERTO DA EMENDA — a F1 instrui, o OWNER decide (⛔ nada arbitrado aqui):**

- **Q-A — Viabilidade do degrau (1º) da hierarquia.** A API do Sleeper **expõe** a setting de
  tempo em waivers pós-drop e o **calendário de processamento** (dia/hora)? Em **que
  endpoint/campos**? Confirmar contra a **API**, não contra o print — é o que decide entre os
  degraus (1º), (2º) e (3º) já ordenados pelo owner.
- **Q-B — Direção do impacto.** ⛔ **Não assumir que tratar como FA é sempre mais barato:** o ano
  2 de FA é **0,8 × ESPN ajustado**, que pode **superar** a valorização sobre o contrato
  carregado. O sinal do delta é **por jogador** e precisa ser medido, não presumido.
- **Q-C — Retroatividade.** O rollover de **17/08/2026** já escreveu os salários de 2026 da
  coorte afetada. Há reparo histórico? Com que prazo? (Precedentes de runner one-shot pela porta
  canônica: [[OFF26-32]], [[OFF26-20]]-FIX.)
- **Q-D — Dado disponível.** Ver itens 3 e 4 da análise acima: a F1 decide se opera por **leg**
  (já no banco, texto), por **re-leitura da API** (instante exato + FAAB) ou por **coluna nova**
  de timestamp — e o custo de cada caminho. Inclui: o **FAAB não capturado** impede aplicar o
  *"sem nenhum bid"* da 6.8 **literalmente**? (o item 4 da análise indica que não — está na API.)
- **Q-E — Réplicas.** Onde o critério, uma vez implementado, teria cópia além do motor de
  salário: JS do **cap projector**, **preview do import de draft**, **calculadora de aquisição**.
  Mesma disciplina do [[F10]] — se a régua nascer replicada, nasce errada.
- **Q-F — Divergência entre os degraus (1º) e (2º).** Os dois critérios divergem em **algum caso
  real da temporada 2025**? Se nunca divergem no dado real, a escolha é acadêmica; se divergem,
  o caso divergente é o teste de aceitação do degrau escolhido.
- **Q-G — Varredura 2025 (dimensionamento da coorte).** Quais claims de 2025 ocorreram **fora**
  da janela do drop e entraram **carregando contrato**? Tamanho da coorte e **delta salarial já
  selado pelo rollover de 17/08** — é o insumo da decisão de retroatividade (Q-C), no molde do
  censo do [[OFF26-20]].

**Terceira face já registrada na linha do Status Rápido (19/08, forense [[OFF26-31]]):** o
**re-add de dropado** mantém o salário do contrato morto — o gerador dos híbridos que o rollover
seguinte achata. As três faces são o **mesmo predicado**: *quando o waiver NÃO carrega o
contrato anterior*.

**⭐ EMENDA 09/09/2026 (MAN-OFF26-36) — o predicado GANHOU implementação canônica e este item
passa a CONSUMI-LA:** a decisão vivo × morto vive em **`contract_regua.decide_readd`** (helper
único do [[OFF26-42]]; janela = `waiver_clear_days` da API × 24h, timestamps `created` nos dois
lados — formalização fixada pela decisão 5 do owner sobre o precedente Jones×Goff). ⛔ **A F2
deste item NÃO cria régua própria** — consome o helper; o que resta aqui é a face 1 (waiver de
nunca-dropado → salário de FA em `record_acquisition`/`salary_engine`) e as questões Q-A…Q-G. A
Q-A está parcialmente respondida de tabela: `waiver_clear_days` **está** nas settings da liga na
API e o sync já a lê.

**SUB-ARCO FIX-COORTE — EXECUTADO EM PRODUÇÃO (19/08/2026, ~19h05 UTC, pelo owner)**

⛔ **O item WV1 SEGUE 🔲 Alta.** O que fechou foi o **reparo da coorte certa** — a regra da
janela no motor (F2), a decisão estrita × lock-aware dos 17 ambíguos e as caronas continuam
abertas. Este bloco registra a execução, não o encerramento.

**O que foi corrigido.** Os **18 "certos"** da F1 — claim de waiver **fora da janela do drop**
em 2025, logo **aquisição nova** sob QUALQUER leitura — carregavam a contagem do contrato
**morto** (`cy=3` em 2026, quando ano 1 = 2025 dá `cy=2`), e dois deles ainda o salário do
contrato morto. Motivo do prazo (⚠️ **revoga a agenda "pós-leilão" registrada nas respostas
acima**): a janela de cortes fechava em **20/08** e os owners decidiam keeper pela tela —
*"Ano 2/4 a $1"* (3 anos restantes) é ativo diferente de *"Ano 3/4 a $2"*. Caso reportado por
owner da liga (**Michel**, âncora AD Mitchell).

**Runner:** `wv1_fix_coorte.py` (+ `wv1_fix_coorte_test.py`, 23 testes), commit **`e7375a8`**,
no molde do `off26_32_fix.py`, **pelas duas portas canônicas** —
`contract_year_correction.apply_contract_year_correction` (contagem) e
`models.correct_player_salary` (salário). ⛔ Nenhum patch direto; nenhuma alteração em
`salary_engine`, schema, sync ou `record_acquisition`.

⭐ **O escopo ENCOLHEU no parecer pré-execução ([[MAN-METH-2]]):** `contract_start_season` **saiu**
— os 18 já estavam em **2025**, medido sid a sid. O passo 6 do rebuild [[F8]] reconcilia `css` e
`acquisition_type` pelo último evento; o que ele **não** toca é `contract_year`, e é só aí que
mora o erro. Isso eliminou a única mutação que **não teria porta canônica** (nenhuma porta
escreve `css`) — o parecer evitou, por medição, criar uma.

**Execução em prod (saída do Shell, reportada pelo owner):**

| Etapa | Resultado |
|---|---|
| backup | `/data/pre_wv1_fix.db` conferido — **700.416 bytes** |
| `--check` | **14 elegíveis + 4 dropados pulados**, invariante financeiro OK |
| `--apply` | **14 contagens** `cy 3→2` + **2 salários** `$2→$1` — Adonai Mitchell (sid `11625`) e Quentin Johnston (sid `9754`) |
| trilha | **14 + 2** linhas (`contract_year_correction` com `sleeper_event_ref=fix:wv1-coorte` + `salary_correction`) |
| re-`--check` | **0 elegíveis, 18 pulados** — idempotência provada em produção |
| verificação pós-commit | por conexão independente: só `contract_year` (+`salary` dos 2 aprovados, +`updated_at`) mudou |

**Ordem de execução — duas idas ao Shell (decisão do owner, sobre achado do parecer):** este
runner **PRÉ-lock** (a lista é congelada ⇒ o resultado não depende do estado dos rosters, e só
assim o dado chega a tempo da decisão de corte) e o [[OFF26-32]] **PÓS-lock** em 20/08 (a lista
dele é derivada ao vivo ⇒ corrigir quem está prestes a ser cortado seria escrever em contrato
morto). ⚠️ **Os dois runners exigem lados OPOSTOS do lock** — o parecer achou o conflito antes da
execução; a proposta original era rodá-los na mesma ida, o que teria feito este chegar tarde.
Coortes **disjuntas**, provado sid a sid contra o censo do runner do OFF26-32.

**TRÊS ANOTAÇÕES QUE FICAM ABERTAS:**

1. ⚠️ **Os 4 dropados NÃO foram corrigidos** — Emanuel Wilson (`11435`), Daniel Carlson (`5095`),
   Tyler Lockett (`2374`), Devin Singletary (`6130`). Decisão do owner, consistente com o
   `derive_targets` do [[OFF26-32]] (contrato morto; o re-add abre contrato novo pela porta
   canônica). **O dado histórico deles segue errado** e é corrigível na **F2** ou junto do
   [[OFF26-33]] — ⛔ pendência anotada, não arbitrada. Nota de leitura: o `cy=2` do **Wilson** é
   **coincidência**, não correção (é o valor de 2025 congelado — ele foi dropado ANTES do rollover
   de 17/08 e nunca foi incrementado).
2. ⚠️ **Os 2 corrigidos não tinham NENHUMA linha em `SalaryHistory`** (medido no ensaio: **281
   players** do banco estão nessa situação). A correção gravou `Player.salary` + `PlayerHistory`,
   mas **não teve o que propagar** — `correct_player_salary` atualiza a linha mais recente *"if
   exists"*. Reforça a **carona (a)** já registrada na row deste item (*baseline de SalaryHistory
   p/ híbridos e jogadores sem NENHUMA linha*): sem baseline, a trilha de salário fica só no
   `PlayerHistory`.
3. ⚠️ **Efeito de cap declarado, pré-leilão:** as duas correções de salário liberam **$1 de cap**
   para **Trust The Process** e **SAFIEL** (nomes de prod). É o comportamento correto pela regra
   (6.6 + 6.10), mas **muda o Bid Máximo desses dois times** no leilão de 24/08 — registrado para
   que a mudança não apareça como surpresa. ⛔ Contraste com o [[OFF26-32]], cujo invariante é
   *"mexe na contagem, nunca no dinheiro"*: **aqui o dinheiro mexe, de propósito e em 2 linhas**.

**Smoke visual — ✅ APROVADO pelo owner (19/08/2026).** Página do jogador do **Adonai Mitchell**
exibindo **"Ano 2/4"**, salário **$1**, início do contrato **2025** e os **dois eventos novos** na
timeline (correção de contagem + correção de salário). ⭐ É a superfície que motivou o prazo: era
exatamente esse número que os owners liam para decidir keeper antes do fechamento da janela.

**[[PROC1]] — ✅ FECHADO por leitura DIRETA, não por inferência.** `git log -1` no Render Shell
devolveu **`e7375a88f393c0c5e3caec97de87fb58e78deaca`** — o mesmo objeto do commit do runner
(`e7375a8`), conferido byte a byte. ⇒ **o código que rodou em produção é o código ensaiado e
revisado**, sem depender de convergência de evidência. (⚠️ A leitura foi manual porque o
[[PROC2]] — surfacear `RENDER_GIT_COMMIT` numa tela administrativa — segue 🔲; este caso é mais
uma ocorrência do custo de checar isso na mão.)

**SUB-ARCO FIX-COORTE-B — PARECER ENTREGUE 19/08/2026, ⏳ AGUARDANDO EXECUÇÃO**

⚠️ **Estado em 20/08/2026: o runner NÃO foi escrito nem executado.** Este bloco preserva o
**parecer pré-execução** ([[MAN-METH-2]]) para que os achados não se percam — foi exatamente
assim que o [[OFF26-33]] nasceu, de um achado que ninguém escreveu.

**O que a coorte B é:** os **17 claims ambíguos** (48-168h, batch de quarta, 1º evento pós-drop)
que a decisão estrita converteu em **aquisição nova**. Carregam o mesmo defeito reparado na
coorte A em 19/08 — `cy=3` onde o devido é `cy=2`.

**⛔ TRÊS DIVERGÊNCIAS MEDIDAS contra a lista de partida — uma delas impediria a execução:**

1. **DET (Detroit Lions) NÃO pertence à coorte — e incluí-lo ABORTA tudo.** Cadeia real na API:
   `free_agent DROP 21/09` → `waiver ADD 24/09 ($12)` → `free_agent DROP 22/10` → **`free_agent
   ADD 26/10`**. A aquisição que **governa** é o pickup `free_agent` posterior, não o claim; o
   banco concorda (`acquisition_type=free_agent`, `cy=1`, dropado). Como a guarda exige
   `acq=fa_waiver`, ele dispararia o **abort** da política de 19/08 e **nenhuma** das linhas
   necessárias seria escrita.
2. **Chimere Dike (`12540`) já está CORRETO — e por mérito, não por coincidência.** Cadeia:
   `waiver ADD 22/10 ($0, sem drop prévio = face 1)` → `free_agent DROP 13/11` → `waiver ADD
   19/11 ($8, o claim ambíguo)`. Sob a estrita, o de 19/11 é aquisição nova ⇒ ano 1 = 2025 ⇒
   **`cy=2` em 2026**, que é o que ele já marca. ⭐ **Contraste com o caso Wilson** da coorte A,
   cujo `cy=2` era o valor de 2025 **congelado pelo drop pré-rollover** (coincidência): aqui as
   **duas rotas possíveis** dão ano 1 em 2025. O `--check` deve reportá-lo como *"já é 2 — nada a
   fazer"*.
3. **São 6 churn sem row em `Player`**, não 5 — `9506`, `CAR`, `5955`, `8122`, `11789`, `8123`.
   Com 5, a conta fechava em 16 dos 17 claims.

**Composição final da coorte B (lista congelada de 9 sids + 2 exclusões documentadas):**

| sid | Jogador | Estado em prod (19/08) | Destino |
|---|---|---|---|
| `3451` | Ka'imi Fairbairn | cy=3, ativo | **ELEGÍVEL** |
| `8259` | Cameron Dicker | cy=3, ativo | **ELEGÍVEL** |
| `11626` | Xavier Legette | cy=3, ativo | **ELEGÍVEL** |
| `NE` | New England Patriots | cy=3, ativo | **ELEGÍVEL** |
| `12540` | Chimere Dike | cy=2, ativo | pulado — já correto (divergência 2) |
| `TB` | Tampa Bay Buccaneers | cy=3, DROPADO | pulado (decisão de 19/08) |
| `BAL` | Baltimore Ravens | cy=2, DROPADO, **$2** | pulado (decisão de 19/08) |
| `9504` | Kayshon Boutte | cy=3, DROPADO | pulado (decisão de 19/08) |
| `3678` | Wil Lutz | cy=3, DROPADO | pulado (decisão de 19/08) |
| `DET` | Detroit Lions | free_agent, cy=1 | ⛔ **EXCLUÍDO** — divergência 1 |
| `9228` | Bryce Young | reparado na coorte A | ⛔ **EXCLUÍDO** — duplicata |

⇒ **4 elegíveis**, 5 pulados, 2 exclusões (num mapa documentado, molde do `DROPPED_2026` do
[[OFF26-32]], impresso no `--check` — exclusão **auditável**, nunca silenciosa).

**⭐ Nenhum dinheiro se move:** os 4 elegíveis estão todos a **$1** ⇒ `SALARY_FIXES` vazio e o
invariante volta a ser o do [[OFF26-32]] (*"mexe na contagem, nunca no dinheiro"*), ao contrário
da coorte A. ⚠️ Ressalva: **BAL é o único da coorte B com salário $2** — está dropado, logo
pulado; se os dropados forem reabertos algum dia, ele tem componente de salário além da contagem.

**Verificações do gate, todas verdes:** interseção com o censo do [[OFF26-32]] **VAZIA**
(reconferida sid a sid contra o runner real); interseção com a coorte A = **só `9228`** (por isso
excluído); a **guarda de 19/08 serve sem alteração** (`cy=3`, `css=2025`, `acq=fa_waiver`,
`needs_review=False`, `is_dropped=False`).

**Forma recomendada (e o porquê):** arquivo novo **`wv1_fix_coorte_b.py` importando o núcleo de
`wv1_fix_coorte`** — ⛔ **não** estender o runner A por flag. O A **já rodou em produção**; alterá-lo
depois cria um arquivo cujo comportamento não é mais o que foi executado, o que corrói a auditoria
de um reparo de contrato. O núcleo puro **já é parametrizável** (`triage`, `select_salary_fixes` e
`expected_money_after` recebem cohort/expected/fixes por argumento), então o B reusa toda a lógica
e escreve só ~120 linhas de orquestração + a lista congelada: **zero réplica de regra, zero mutação
do executado.** `EVENT_REF = "fix:wv1-coorte-b"`, separando a trilha da de 19/08.

**⏰ CALENDÁRIO — decidido em 20/08: execução PÓS-LOCK, na MESMA ida do [[OFF26-32]].** O owner
preferiu esperar os cortes (é provável que parte da coorte seja dropada), abrindo mão da função de
informar a decisão de corte. O defeito de contagem continua real e o efeito é na renovação, então
nada se perde além disso.

⚠️ **CONSEQUÊNCIA DE DESENHO da mudança — o cruzamento ao vivo virou OBRIGATÓRIO.** Pós-lock os
cortes acontecem **direto no Sleeper** ([[OFF26-1]] ETAPA2) e pode haver **freeze de sync**
([[OPS2]]) ⇒ o `is_dropped` do banco está **desatualizado de propósito**. No runner A (pré-lock) o
cruzamento com os rosters era **advisório**; aqui ele **decide**: quem não estiver rosterado ao
vivo é tratado como dropado e pulado, mesmo que o banco o mostre vivo, e **sem API não há
escrita** — exatamente o critério do [[OFF26-32]], e pelo mesmo motivo.

**RUNNER ENTREGUE E ENSAIADO (20/08/2026):** `wv1_fix_coorte_b.py` + `wv1_fix_coorte_b_test.py`
(16 testes). ⛔ **Importa o núcleo de `wv1_fix_coorte` — não o altera** (o A já rodou em prod;
mudá-lo criaria arquivo cujo comportamento não é mais o executado). `EVENT_REF=fix:wv1-coorte-b`,
trilha separada da de 19/08. Ensaio em cópia espelhando prod: `--check` **4 elegíveis + 5
pulados**, `--apply` **4 contagens `cy 3→2`**, 4 linhas alteradas, 4 de trilha, **invariante
financeiro intacto (nada de dinheiro se move)**, re-`--check` **0 elegíveis / 9 pulados**
(idempotente) e a trilha da coorte A **não tocada**. ⏳ **Execução em prod pendente.**

⭐ **Sinal ao vivo colhido no ensaio (20/08):** a API devolveu **231 rosterados**, contra **242**
medidos em 19/08 — **11 cortes já feitos** na janela. Nenhum dos 4 elegíveis caiu (todos ainda
rosterados no momento do ensaio), mas isso pode mudar até a execução: o `--check` relê ao vivo.

**RESPOSTAS ÀS QUESTÕES (MAN-WV1-F1 + MAN-WV1-VERIFY-PROD, 19/08/2026 — read-only)**

Fontes: a **F1** (varredura da temporada 2025 pela API do Sleeper + banco local) e a
**VERIFY-PROD** (sonda no Render Shell contra `/data/dynasty.db`, `mode=ro`;
`current_season=2026`, `rollover_done=true`, 242 vivos). Nenhuma escrita nos dois.

- **Q-A — RESPONDIDA: a API expõe TUDO, e o degrau (3º) morreu.** `GET /v1/league/<id>` →
  `settings.waiver_type=2` (FAAB), **`waiver_clear_days=2`**, **`waiver_day_of_week=2`**,
  `daily_waivers=0`, `waiver_budget=200`, `waiver_bid_min=0` — idênticos nas ligas 2025 e 2026.
  A clearance por drop processa empiricamente em **~47,0-47,2h após a EXECUÇÃO do drop** (11
  casos, cluster estreito, em qualquer dia/hora); o **batch semanal** roda **quarta ~04-05h BRT**
  (= quarta 3h ET), 102 dos 113 claims. ⭐ **Tensão de fuso RESOLVIDA e não era fuso:** a tela
  mostra o `created` (submissão, terça à noite) e a execução é o `status_updated` (quarta de
  madrugada) — campos diferentes, nenhum lado errado. ⇒ **o degrau (3º) (72h fixas) é
  desnecessário**: a setting é legível.
- **Q-D — RESPONDIDA em três partes.** (i) **O instante que importa é `status_updated`, não
  `created`** — âncora medida: Jordan Love passou de 86,8h para **47,0h** ao trocar o campo, e
  **mudou de veredito**; qualquer implementação que use `created` como instante do drop erra
  exatamente os casos-fronteira. (ii) **Não há endpoint por transação** — recuperar o instante
  exige **re-varrer as 18 legs** da liga da season casando `transaction_id` (18 GETs; feito na
  F1). (iii) ⭐ **O *"sem nenhum bid"* da 6.8 é aplicável SEM capturar o valor do FAAB** — o
  **TIPO** da transação já discrimina: **113/113** waivers completos têm `waiver_bid` (incl. **42
  de $0**, que são vitórias de claim) contra **0/370** `free_agent`. O valor do bid é recuperável,
  mas **não é insumo** do discriminador.
- **Q-F — RESPONDIDA COM INVERSÃO DA PERGUNTA.** Sob a leitura estrita da clearance, os degraus
  **(1º) e (2º) COINCIDEM** — mesmo conjunto de carregadores, divergência **zero**; o (2º) é uma
  implementação do (1º) lida da API. **A divergência real é DENTRO do (1º)**: leitura *estrita*
  (a clearance corre sempre, às ~47h) × *lock-aware* (o lock de jogo, **7.1.3.c**, estende o
  período do drop até a quarta). **Os 17 claims ambíguos** (48-168h, batch de quarta, 1º evento
  pós-drop) **são o teste de aceitação**. A lock-aware exige **fonte de calendário de jogos NFL**
  — dado que **não está** no endpoint de liga; investigar na F2.
- **Q-G — RESPONDIDA (varredura completa de 2025).** **113 claims** de waiver completos (+95
  perdedores, legíveis). Deles: **28 sem drop prévio** = a **face 1 / caso Puka** (12 ainda
  rosterados no banco local); **85 com drop prévio**, que se repartem em **11 carrega-certo**
  (clearance ~47h), **57 nova-certo** (≥168h ou não-1º-evento) e **17 ambíguos**. A coorte
  fora-da-janela = **18 jogadores certos** + os 17 claims ambíguos, que resolvem para **~10-11
  jogadores reais** (1 duplicado na coorte A — sid 9228, cujo claim que governa é o mais recente
  — e **5 sids *churn*** sem row em `players`). ⭐ **Dos 28 resolvidos, 9 já foram DROPADOS** nos
  cortes de agosto: **a janela de 20/08 encolheu a coorte em um terço sozinha.**
- **Q-B — RESPONDIDA E MEDIDA EM PRODUÇÃO: o piso zera. ⛔ A previsão da F1 caiu no dado.**
  A F1 previu delta **positivo** ("a regra candidata torna a coorte mais cara"); a VERIFY mediu o
  contrário: **`espn_ref_value` entre 1.0 e 2.0 nos 28 resolvidos** ⇒ `floor(0,8×ESPN) < $1` ⇒ o
  **piso da 6.10** prende tudo em **$1**. Apenas **3 deltas ≠ 0, todos de −$1** — Adonai Mitchell
  (sid 11625), Quentin Johnston (sid 9754) e Baltimore Ravens (dropado) — dos quais **2 em roster
  ativo**, totalizando **−$2 na liga inteira** (SAFIEL −1, Trust The Process −1). **Direção
  OPOSTA à prevista:** os afetados estão hoje **$1 mais caros**, não mais baratos. **Por que a
  previsão caiu:** claims de FAAB alto (B. Young $115, Vidal $60, Iosivas $40) são **peças de
  momento sem valor de pré-temporada** — **bid não é proxy de ESPN**, coerente com a **7.1.8**.
  ⇒ **O efeito remanescente NÃO é de valor, é de CONTAGEM:** a coorte carrega `cy=3` em 2026
  quando a aquisição nova daria `cy=2` — **renovação um ano CEDO**, mesma família do
  [[OFF26-32]]. ⚠️ **Ressalva:** o zero depende do **valor** ESPN da coorte — com ESPN definitiva
  relevante o delta seria ≈ **+0,3 × ESPN por jogador**; e a suspeita **raw × ajustado** (valores
  **exatos** 1.0/2.0, quando o ajustado de raw $1 seria **1.2**) é matéria do [[MAN-ESPN12]],
  **não deste item** — âncora de verificação pendente com o owner (nota registrada lá).
- **Q-C — RESOLVIDA NO PRAZO (não no mérito).** **Sem impacto material no leilão de 24/08**,
  medido em prod: exposição máxima **$1 em dois rosters, contra o time que a carrega**. O reparo
  retroativo, **se** decidido, é de **contagem/registro** (não de dinheiro), vai pela **porta
  canônica com backup** (molde [[OFF26-32]]/[[OFF26-20]]-FIX) e cabe na agenda normal do WV1 —
  **semana pós-leilão**. ⛔ Nasce da **API**, não do banco (ver achado estrutural abaixo).
- **Q-E — RESPONDIDA: sem réplica hoje; a disciplina do [[F10]] aguentou.** A régua vive **só** no
  `salary_engine` (`_WAIVER_TYPES` em 5 sítios) — é onde o discriminador entra, como fonte única.
  Consumidores que **herdam de graça** (calculam no servidor): coluna Proj do roster e do detalhe,
  cap projector, `compose_budget` da `/league` e do `/team/<id>`, calculadora de aquisição, preview
  do import de draft. Precisarão do veredito: **rollover** (real e legado), **`record_acquisition`**
  / re-add e o **passo 6 do rebuild [[F8]]**. Restam **texto explicativo** (`salary.html`: "Ano 2 =
  floor(0.80×ESPN×1.2)") e o **display do veredito** (carregou × novo) — exibição, não régua.

**⚖️ DECISÃO CENTRAL EM ABERTO — leitura ESTRITA × LOCK-AWARE (owner; possivelmente liga, vizinha
do [[REG1]]).** É o que decide os **17 claims ambíguos** e, com eles, o tamanho da coorte (18 × 27):

| Leitura | Argumento a favor | Efeito |
|---|---|---|
| **Estrita** | o **texto da 6.8**: se a clearance passou vazia às ~47h, o jogador **virou Free Agent** e o contrato morreu; o claim de quarta é reentrada | os 17 viram **aquisição nova** (coorte 27) |
| **Lock-aware** | o **entendimento verbal da liga** (19/08): o período de waiver do drop é contínuo até o processamento de quarta quando o time da NFL joga no meio (**7.1.3.c**) | os 17 **carregam** (coorte 18) |

✅ **DECIDIDA PELO OWNER EM 19/08/2026 (noite): leitura ESTRITA.** A régua é o **tempo entre o
drop e o add** — o claim só carrega o contrato anterior se **vence a janela do próprio drop**
(clearance ~47h; `waiver_clear_days=2`); qualquer claim posterior é **aquisição nova**, mesmo que
o jogador tenha voltado a waivers por lock de jogo (7.1.3.c).

⭐ **Fundamento do owner — ANTI-ABUSO, e é ele que resolve o empate entre as duas leituras:** a
regra de carregar contrato existe para **impedir reset de contrato via drop-e-readd**. Limitá-la
à janela do próprio drop impede o movimento inverso — que alguém (tipicamente **o detentor do
maior FAAB**) **resgate um contrato antigo fora da janela**. Passada a clearance, o jogador foi
**exposto à liga inteira**; quem o pega faz aquisição nova. A leitura lock-aware premiaria quem
tem budget para esperar.

**Três consequências imediatas, todas registradas:**
1. os **17 claims ambíguos** resolvem-se como **aquisição nova** ⇒ nasce a **coorte B**
   (sub-arco abaixo);
2. a **F2 está DESTRAVADA** — a regra a implementar no motor é a estrita, e ela é **computável
   só com a API de transações**: cai a dependência de achar fonte de calendário de jogos NFL, que
   era o custo da leitura lock-aware;
3. o **degrau (1º) da hierarquia** fica com a leitura estrita da clearance — e, como a F1 já
   media, nesse recorte **(1º) e (2º) coincidem**.

**🧱 ACHADO ESTRUTURAL — o histórico do banco NÃO sustenta o snapshot retroativo.** O
`PlayerHistory` local cobre **66 dos 113 claims (58%)** e **156 das 410 transações com drop
(38%)** de 2025. **Causa medida, não suposta:** **100%** dos ausentes são jogadores **sem row em
`Player`** (*churn* — add+drop que nunca sobreviveu a um sync), e o rebuild [[F8]] **pula evento
de jogador irresolúvel**. ⇒ **Qualquer snapshot ou reparo retroativo nasce da API**, não do
`PlayerHistory`. Cross-refs: [[M21]] (fatia B — o universo não-`Player` é exatamente esse buraco),
[[S4]] (identidade de time por string no mesmo histórico) e o **requisito de snapshot** registrado
acima (que existe justamente para o rebuild não recalcular com a régua do momento).

**DEPENDÊNCIAS**
- Depende de: lógica de aquisição / pacote offseason (criação de contrato fora de
  draft).
- Relaciona-se com: **OFF26-3** (importador de drafts), **E2** (salário de rookie),
  **F9** (consolidação em `record_acquisition`).
- Bloqueia: nenhum item aberto hoje.

---

### E2 — Store de valores ESPN de rookie (camada de dados)
⚠️ **Store implementado + validado em localhost (08/06/2026) — aplicação no draft aguarda o rookie draft real** — Prioridade **Alta** — MAN-E2 REG/F1/REFINE/F2

**CONTEXTO**
No smoke test do E1 em produção, o owner notou que rookies da tabela ESPN não foram
"identificados" (ex.: **Carnell Tate** WR/TEN/$12 — citado como "Cornell Tate").

**PROBLEMA / OPORTUNIDADE**
**Não é bug de parse nem de matching** — o parser lê "Carnell Tate, TEN, $12"
corretamente; ele simplesmente **não existe no DB** (rookie 2026; rookies entram só no
rookie draft, passo 5, *depois* do import ESPN, passo 3). O ESPN PPR Top 300 inclui
rookies + FA fora do elenco → caem em **not_found** → o valor ESPN é **descartado**
(E1-VERIFY confirmou: not_found = skip puro). Quando o rookie é criado no rookie draft
(via OFF26-3 ou `/auction`), `salary = floor(ESPN×1.2)` **não tem o valor** → default
**$1** no importador (ou exige digitação manual no `/auction`). Resultado: salários de
rookie errados se a fonte não for resgatada.

**DIMENSIONAMENTO (contra o DB de produção, 08/06/2026):** dos 300 parseados, 71 são
not_found (28 K/DST + **43 skill**). Os skill são majoritariamente **rookies 2026** de
valor relevante — ex.: **Jeremiyah Love RB $46** (rank 12), **Carnell Tate WR $12**,
Makai Lemon, KC Concepcion, Kenyon Sadiq TE, Omar Cooper Jr. Parte são veteranos/FA com
**$0** (Rashod Bateman, Pat Freiermuth, Samaje Perine…) — esses são **inofensivos** (já
virariam $1). O dano concentra-se nos **rookies de alto valor**.

**PROPOSTA (F1 read-only decide a forma):**
- Opções a avaliar: (a) permitir **criar player** a partir de entradas not_found no review
  (stub + espn_ref_value antes do draft); (b) **persistir** os not_found num store de
  valores ESPN pendentes, aplicados quando o player for criado; (c) o importador OFF26-3 /
  `register_rookie` **buscar o valor** num snapshot ESPN ao criar o rookie; (d) manter
  digitação manual como fallback (`register_rookie` já aceita `espn_ref_value`).
- Não auto-criar players sem revisão; preservar os caminhos canônicos de escrita.

**DEPENDÊNCIAS**
- Relaciona-se a **OFF26-3** (importador de rookie precisa do `espn_ref_value` p/ o salário).
- Workaround atual: admin digita o ESPN value no `/auction` ao registrar o rookie.
- Bloqueia: salário correto no **rookie draft 2026** (passo 5).

#### Fase 1 Diagnose ✅ (08/06/2026) — MAN-E2-F1 (read-only, zero writes)

- **(a) Sync cria Player para roster novo? SIM.** `run_sync` (sync_sleeper.py:260-282)
  cria com estado **stub**: `salary=$1, contract_year=1, contract_start_season=CURRENT_SEASON,
  acquisition_type="unknown", espn_ref_value=0, needs_review=True`, linkado por
  `sleeper_player_id`. Em players **existentes nunca toca** salary/contract/acquisition_type
  (linha 242). Match: sleeper_id → nome normalizado (sem fallback de sobrenome — fix 3 Browns).
- **(b) Rookies já rosterados na liga? NÃO — premissa do owner refutada.** Carnell Tate
  (id 13279), Jeremiyah Love (13287), Makai Lemon (13294), KC Concepcion (13298) existem
  no **pool global** do Sleeper (têm id) mas **0 de 4 estão rosterados** (273 rosterados na
  liga, nenhum deles). Rookies só entram em roster **quando draftados** (passo 5). Logo um
  sync agora **NÃO** criaria a row do Carnell Tate.
- **(c) Rookie draft cria ou atribui? Idempotente por sleeper_id.** O importador OFF26-3
  (`draft_import.py`) resolve por `find_player_by_sleeper_id` → **atualiza** se existir,
  **cria** (`record_acquisition(player=None, sleeper_player_id=…)`) se não; idempotente por
  `event_ref`. **Pré-popular um player (stub) com o sleeper_id é SEGURO** — o importador o
  casa por id, sem colisão/duplicata. `register_rookie` (`/auction`) casa por **nome+team**
  → risco pequeno de duplicata se o nome divergir (caminho manual).
- **(d) `floor(ESPN×1.2)`: fonte única, sem réplica.** O **salário** rookie é só
  `salary_engine.year1_salary("rookie_draft",0,espn_adj)` → `_floor(espn_adj)`, consumido por
  `record_acquisition` (importador + `/auction`). O `×1.2` (raw→ajustado) é conversão de
  **boundary** em cada entrada (auction/admin/salary/parser), por design (CLAUDE.md). **Sem
  réplica do cálculo de salário em JS/templates** — só texto de display ("floor(ESPN×1.2)").
- **(e) Ordem sync → ESPN Final → rookie draft fecha o gap? NÃO.** Dois motivos: (1) rookies
  não estão rosterados pré-draft (b) → sync não os traz; (2) **o Sleeper não tem ESPN value**
  (é roster-only) — o valor existe **só no PDF**. A via Sleeper-sync **não fornece** o
  `espn_ref_value`. (Se os rookies estivessem rosterados, não haveria hazard de escrita: sync
  casa por sleeper_id, ESPN import faz upsert por player+season, importador casa por id — tudo
  idempotente. Mas é moot: eles não estão.)

**RECOMENDAÇÃO → solução ESPN-side (via Sleeper-sync NÃO é viável).** Insight aproveitável:
os rookies **existem no pool global do Sleeper com `sleeper_player_id`** (só não rosterados).
Então dá para, no review do import, **mapear cada not_found (nome) → pool global do Sleeper →
`sleeper_player_id`** e, por essa chave: (opção stub) criar um Player stub com `espn_ref_value`,
ou (opção pending-store) persistir o valor ESPN keyed por `sleeper_id`. Em qualquer das duas,
o **importador OFF26-3 casa por `sleeper_id` e aplica idempotentemente** ao criar o rookie no
draft — sem inventar dados (PDF dá nome+valor, pool do Sleeper dá o id canônico). **Disparar
REFINE do E2** para escolher entre *stub no review* × *pending-store* antes de qualquer F2.
Status E2 permanece 🔲.

#### REFINE ✅ (08/06/2026) — MAN-E2-REFINE: re-escopo como camada de dados
A discussão de produto revelou um **segundo consumidor** do valor ESPN de rookie além do
salário no draft: um **board de planejamento de cap pré-draft** ([[DP1]]). Com dois
consumidores, o armazenamento fica decidido.

**Escopo final (contratos fixados; mecânica fica p/ o F2):**
- No import ESPN, cada `not_found` é resolvido para um **`sleeper_player_id`** via o **pool
  global do Sleeper**, usando o **matcher canônico com nome+team** como desambiguador (sem
  substring/sobrenome isolado — risco "Brown").
- O `espn_ref_value` resolvido é persistido num **store de valores keyed por `sleeper_id`**
  (camada de dados; formato exato no F2).
- **Consumidor (a):** o caminho de criação de rookie (**OFF26-3**) lê o store ao materializar
  o rookie no draft e aplica `floor(ESPN×1.2)` **idempotentemente** (casa por `sleeper_id`).
- **Consumidor (b):** o **board de planejamento de cap** ([[DP1]]).
- **Limpeza:** o store é transitório do ciclo de draft — limpar/expirar pós-draft (o contrato
  vivo passa a ser a fonte). Entradas **$0** e **K/DST** são inócuas/fora do foco.

**Rejeitadas:**
- **Via Sleeper-sync** (E2-F1): inviável — rookies não rosterados pré-draft e o Sleeper é
  roster-only (não tem ESPN value).
- **Player stub de $1:** rejeitada — viola "rookie entra só pelo draft", polui roster/cap com
  meio-contratos de $1, e serve mal o board de planejamento.

Próximo: **MAN-E2-F2** (implementar o store + aplicação no draft). E2 permanece 🔲.

#### Fase 2 Implementação ⚠️ (08/06/2026) — MAN-E2-F2
Regulamento **8.2.7**: salário de rookie = ESPN ref × 1,2 — encapsulado no `salary_engine`.

**Camada de dados (`models.py`):** modelo **`RookieEspnValue`** (`uq(sleeper_id, season)`),
criado por `db.create_all()` (sem migration). Helpers: `upsert_rookie_espn` (idempotente),
`rookie_espn_adjusted(sid, season)`, `clear_rookie_espn_store(season=None)`. Guarda
`espn_adjusted` (= raw×1.2, ref value — **não** salário); NÃO é Player (não polui roster/cap).

**População (`routes/admin.py`, no confirm do import):** `_resolve_not_found_to_store`
resolve cada candidato (`not_found` **+ approximate não resolvido a player do DB**) contra o
**pool global do Sleeper** via `_norm_name` + **desambiguação por team** (nome único → ok;
múltiplos → exige team único, senão `ambiguous` e não chuta — **Brown-safe**, sem
substring/sobrenome). Exclui **$0** e **K/DST**. Upsert idempotente (provisório reimportável).
Achado: rookies podem cair em **approximate** por falso-positivo de fuzzy (ex.: "Carnell Tate"
~ "Darnell Mooney" 0.665) — por isso o approximate-skipped também entra no store.

**Consumo no draft (`routes/draft_import.py` / OFF26-3):** ao materializar o rookie (criar
por `sleeper_id`, ou matched sem espn), busca `rookie_espn_adjusted` e passa a
`record_acquisition`, que deriva `floor(ESPN×1.2)` via `year1_salary` — **sem replicar o
cálculo**. Idempotente por `event_ref`. O preview também exibe o salário projetado dos
unmatched a partir do store.

**Limpeza (`routes/offseason.py`):** `toggle_rookie_draft` (marcar concluído) chama
`clear_rookie_espn_store()` — store é transitório do ciclo de draft.

**Validação (08/06/2026) — 12/12** (test_client, temp DB; PDF real + pool read-only):
store populado (Jeremiyah Love sid 13287 → adj **55**; **Carnell Tate 13279 → adj 14**);
re-import upsert sem duplicar; $0/K-DST fora; **Brown-safe** (nome do store == nome do pool
p/ o sid); matched (Bijan 68) intocado e fora do store; rookie criado → salário **floor(55)=55**
via `record_acquisition` (SalaryHistory+AuctionLog); cleanup zera o store; `salary_engine` 48/48.

**Status ⚠️ (não ✅):** o store + resolução + população são **validáveis em prod agora** (rodar
um import e conferir o store); a **aplicação no draft** só tem e2e no **rookie draft real (~ago,
regra 8.2.2)**. Regra "✅ só após prod". **DP1 desbloqueado** — o store existe; F1/F2 do DP1 podem
seguir.

**⚠️ Risco residual conhecido (candidato a item — classe "Brown"):** a mitigação cobre o
approximate-**skipped**, mas se o admin **CONFIRMAR** um match falso de fuzzy (ex.: "Carnell Tate" →
"Darnell Mooney" 0.665), o valor ESPN do rookie **contamina o `espn_ref_value` de um veterano real**.
Fix limpo (próxima sessão): não oferecer como fuzzy-match contra veterano do DB uma entrada que já
resolve para o `sleeper_id` de um rookie (rebaixar/sinalizar esses candidatos no review).

**Arquivos:** `models.py` (modelo + helpers), `routes/admin.py` (resolver + confirm),
`routes/draft_import.py` (consumo), `routes/offseason.py` (limpeza), `CLAUDE.md`.

---

### E3 — Import ESPN upload-only: remover a opção de URL
⚠️ **F2 implementado — validado em localhost; aguarda smoke em prod** — Prioridade **Baixa/Média** — MAN-E3-REG (08/06/2026) / F2 (10/07/2026) — **REG → F2 direto (sem F1)**

**CONTEXTO**
O import ESPN (passo 3 do offseason workflow) oferece hoje dois caminhos de entrada:
**upload do PDF** (recomendado) e **download por URL** (alternativa, com degradação
graciosa). O **E1** estabeleceu que o download por URL é **estruturalmente inviável em
produção** — a ESPN bloqueia o IP de datacenter do Render (anti-bot). Como o import é
operação de **prod** (único contexto real de uso pelo admin), a URL nunca funciona lá
e só gera ruído/confusão na UI.

**PROBLEMA / OPORTUNIDADE**
A opção de URL é uma falsa escolha em produção: o owner pode tentá-la, ela falha (cai
na degradação graciosa → flash), e o caminho real continua sendo o upload. Remover a
URL simplifica a UI e elimina código (fetch server-side + a degradação graciosa que
existia **só** para cobrir esse fetch).

**DISCUSSÃO**
- **E1-F1 já isolou** download/parse/match num **único caminho server-side**
  (`routes/admin.py` + `espn_pdf_parser.py`), **sem réplica** em JS/templates. A
  isolação já está diagnosticada → o item pode ir **REG → F2 direto, sem F1**.
- **Nuance:** a URL **funciona em dev/localhost** (E1-F1), mas o import é operação de
  prod — o ganho de manter a URL para dev é **marginal** e não justifica o ruído em
  prod.
- UI atual: "UPLOAD DO PDF (RECOMENDADO)" + "...OU URL DO PDF ESPN PPR (ALTERNATIVA)".

**DECISÃO DE ESCOPO (a confirmar pelo owner na F2)**
- **(a) Remoção completa — RECOMENDADA:** input de URL na UI **+** caminho de download
  server-side **+** a degradação graciosa associada (que existia só para cobrir esse
  fetch). Resultado: import **upload-only**, menos código e superfície de erro.
- **(b) Esconder só a UI**, mantendo o backend de download: descarta menos código e
  preserva a URL para dev, mas deixa caminho morto em prod. Menos limpo.

**ALTERNATIVAS DESCARTADAS**
- Manter ambos como está: rejeitado — a URL é falsa escolha em prod (origem do item).

**F2 — IMPLEMENTAÇÃO (10/07/2026, ⚠️ validado em localhost) — decisão owner: opção (a), remoção completa**

*Escopo:* só a porta de entrada; parser/matching/store/confirm/salary_engine/schema intocados.

*`routes/admin.py` (`espn_import_page`):*
- Removido o branch `else` de download por URL (`requests.get` + `raise_for_status` + flash "Erro ao baixar" + flash anti-bot). O POST agora **exige upload**: sem arquivo → flash "Forneça um arquivo PDF (upload)".
- **Guard `%PDF` preservado** (protege upload corrompido → flash, nunca 500); mensagem reescrita p/ o contexto upload-only (sem menção a download por URL).
- Removida a constante morta `ESPN_DEFAULT_URL` e o `default_url` do render do GET.

*`templates/espn_import.html`:* removido o bloco do input de URL; label "Upload do PDF" (sem "recomendado" — não há mais alternativa); subtítulo/tooltip/botão sem menção a URL ("Processar PDF"). Card "Formato Esperado" intacto.

*Validação localhost:* `salary_engine_test` **48/48**; byte-compile de `admin.py` OK; `espn_import.html` parseia (Jinja); grep confirma **zero resquício** de `default_url`/`ESPN_DEFAULT_URL`/`name="url"`/fetch de download no fluxo de import (o `import requests` remanescente é do `offseason.py`, não relacionado). **Pendente:** smoke em prod (upload real → review → confirm; upload inválido → flash sem 500).

**DEPENDÊNCIAS**
- Depende de: **[[E1]]** (✅ — upload é o caminho funcional comprovado em prod).
- Relaciona-se com: **[[E5]]** (mesma UI de import, melhorada nesta sessão). Bloqueia: nenhum.

---

### E4 — Redesenho da camada de valor ESPN (`espn_ref_value` por `sleeper_id`)
🔲 **Pendente (guarda-chuva)** — origem **MAN-E2RISK-F1B**; F1 de design concluída (MAN-E4-F1, 09/06/2026) — **FATIADO em [[E4-a]] (agora) / [[E4-b]] (em seguida) / [[E4-c]] (atrelado a [[DP1]])**

**CONTEXTO**
Surgiu da diagnose **[[E2-RISK]]**-F1B. A proposta do owner: tratar `espn_ref_value`
como **atributo do jogador resolvido por `sleeper_id`** (chave canônica, à prova de
homônimo), com o **uso** variando por status de roster (veterano → referência de
contrato; rookie/FA fora da liga → projeção de salário de draft). Sob esse desenho, o
matcher do import ESPN teria **uma única tarefa — resolver entrada ESPN → `sleeper_id`**
— e os consumidores leriam por id, eliminando o falso-positivo "Brown" **na raiz** (o
valor pousa no jogador certo por id, não por similaridade de nome).

**PROBLEMA / OPORTUNIDADE**
Hoje há **três tabelas de valor ESPN** sob chaves distintas — `Player.espn_ref_value`
(por player), `ESPNValue` (player_id+season, exige Player), `RookieEspnValue`
(sleeper_id+season, transitório). O matcher resolve por **fuzzy contra o roster local**
(origem do hazard E2-RISK). Convergir matcher + armazenamento para a chave certa
(`sleeper_id`) de uma vez é mais limpo do que mexer no matcher sobre fundação ainda não
decidida.

**DISCUSSÃO / RESTRIÇÕES TÉCNICAS (da F1B)**
- **`salary_engine` é puro** (lê `.espn_ref_value` de um objeto, sem DB) → o valor
  precisa continuar **materializado no Player** de qualquer forma; "resolver por
  `sleeper_id`" não elimina a coluna, no máximo a torna um cache/derivado.
- **Unificar exige chave nova `sleeper_id+season`** e **inverter o store** de
  transitório → canônico (persistente), reconciliando com `ESPNValue` (que já é o
  registro por-season com `is_final`).
- **`sleeper_id` tem buracos** (ex.: `import_csv` cria Player sem ele) → a chave de
  junção precisa ser **saneada/garantida** antes de virar canônica.
- **Ganho de segurança:** resolução por id + nome+team Brown-safe troca "corrupção"
  por "miss" (ambíguo → não chuta); ressalva: pode sub-resolver se o team da entrada
  estiver stale.

**DECISÕES JÁ TOMADAS**
- É **item de design próprio** (não o fix de segurança — esse é o mínimo de tela do
  E2-RISK).
- **Recebe o conserto do matcher** (resolução por `sleeper_id`) que saiu do escopo do
  E2-RISK.
- O `salary_engine` **permanece puro** — qualquer desenho preserva o valor materializado
  no Player.

**QUESTÕES EM ABERTO** (F1 deste item)
- Qual a chave/tabela canônica final e como reconciliar as três existentes sem perder
  `is_final`/histórico por season?
- Como sanear `sleeper_id` em Players legados/CSV antes de virar chave de junção?
- O store deixa de ser transitório (persistente) ou continua transitório alimentando um
  Player materializado?

**F1 — ACHADOS (diagnose de design, read-only; snapshot prod 07/06, 280 players)**

Os três receios da F1B foram **desmontados pelos dados**:
- **Não há três fontes vivas disputando.** Só `Player.espn_ref_value` é viva (250/280
  `>0`). **`ESPNValue` está VAZIA em prod** (0 linhas; único leitor = badge PROV do
  cap_projector, que com 0 linhas nunca acende). `RookieEspnValue` é transitória e
  **complementar** (cobre o vão pré-roster que as outras não cobrem — ambas exigem
  `player_id`). Sobreposição ativa: só Player↔ESPNValue (mesmo `adjusted`, escritos
  juntos por `_save_espn_value`), latente porque ESPNValue está vazia.
- **`sleeper_id` já cobre 99,3%** (278/280; **0 duplicatas**). Só **2 nulos**
  ("Hollywood Brown" = apelido de Marquise Brown; "Cameron Ward"), ambos não-rosterados
  e com `nfl_team` vazio. Saneamento é mínimo, **incremental, não pré-requisito atômico**
  (nulos degradam graciosamente = sem valor, como hoje).
- **Pureza do `salary_engine` preservada SEM tocar a engine:** a materialização do valor
  no Player **já existe** (`_save_espn_value` seta `player.espn_ref_value`); muda só a
  **fonte** (store canônico) e o **join** (por `sleeper_id`, não por fuzzy). A engine
  continua lendo `.espn_ref_value` do objeto, nunca faz lookup.

*Modelo-alvo:* chave canônica **`(sleeper_id, season)`**; base = **`RookieEspnValue`
generalizado** (persistente, com `is_final`) que **subsume `ESPNValue`**;
`Player.espn_ref_value` vira **cache materializado**; **`ESPNValue` aposentada** (vazia
→ sem migração de linhas).

*Achado estrutural decisivo:* o **conserto do matcher** (resolver entrada ESPN →
`sleeper_id`) é **independente** da reconciliação e entrega **quase todo o ganho de
segurança sem tocar schema**. A fundação de dados (store canônico) só precisa vir quando
a **leitura pré-roster (DP1)** for priorizada.

*Regressão roster→pool:* a falha vira **miss** (seguro e visível em not_found/review),
**não corrupção**; concentra-se nos 2 nulos e em `team` stale raro.

**FATIAMENTO (priorização da F1)**
- **[[E4-a]] — matcher por id** *(agora; sem schema, reversível, maior retorno/risco)*:
  resolve entrada ESPN → `sleeper_id` contra o pool global, Brown-safe (reusa
  `_load_players_db`/`_norm_name`/desambiguação nome+team); escreve via
  `find_player_by_sleeper_id`; `approximate`/review só para ambiguidade genuína. Entrega
  a eliminação do "Brown" **na raiz** + troca corrupção→miss. **Absorve/substitui o
  conserto do matcher que saíra do [[E2-RISK]].**
- **[[E4-b]] — saneamento de `sleeper_id`** *(em seguida; incremental, sem schema)*:
  backfill dos 2 nulos (com tratamento de apelido) + guard para Players novos.
- **[[E4-c]] — store canônico** *(atrelado a [[DP1]]; único passo com migração,
  data-light)*: generalizar `RookieEspnValue` → store persistente
  `(sleeper_id, season)[raw, adjusted, is_final]`; confirm + rollover escrevem nele;
  materializar `Player.espn_ref_value` a partir dele; badge PROV passa a ler o store;
  **aposentar `ESPNValue`**. Habilita leitura pré-roster (DP1).

**DEPENDÊNCIAS**
- Origem: **[[E2-RISK]]**-F1B. Guarda-chuva dos sub-itens **[[E4-a]]/[[E4-b]]/[[E4-c]]**.
  Relaciona-se com **[[E2]]** (store), **[[E3]]** (UI de import), **[[DP1]]** (E4-c
  habilita a leitura pré-roster). Não bloqueia itens abertos hoje.

---

### E4-c — Store canônico de valor ESPN por `(sleeper_id, season)`
🔲 **Pendente (guarda-chuva)** — fatia de **[[E4]]**; F1 de migração concluída (MAN-E4-c-F1) — **SUB-FATIADO em [[E4-c-1]] (aditivo/reversível — agora) / [[E4-c-2]] (destrutivo/isolado — higiene)**

**ESCOPO**
Generalizar `RookieEspnValue` → **store persistente** keyed `(sleeper_id, season)` com
`raw + adjusted + is_final` (deixa de ser transitório). Confirm do import + rollover
escrevem nele; **materializar** `Player.espn_ref_value` a partir dele (engine intocada —
lê do objeto); badge PROV (cap_projector) passa a ler o store; **aposentar `ESPNValue`**
(vazia em prod → sem migração de linhas).

**POR QUÊ / QUANDO**
Realiza a visão "valor ESPN como atributo único por `sleeper_id`" e **habilita leitura
pré-roster** ([[DP1]]). É o **único passo com migração** (atômico), mas **data-light**
pelo estado vazio do `ESPNValue`. Só compensa atrelado a um consumidor (DP1) — priorizar
junto.

**INVARIANTES A PRESERVAR**
- `salary_engine` puro (valor materializado no Player, nunca lookup na engine);
  idempotência; `is_final`/semântica provisório-final preservada no store; sem perda de
  histórico por season.

**F1 — ACHADOS (diagnose de migração, read-only; prod pós-E4b)**
- **Estado-alvo confirmado:** **tabela canônica NOVA** `(sleeper_id, season)[raw, adjusted,
  is_final]` via `db.create_all()` (aditivo, **sem ALTER**) — **mais reversível** que
  generalizar o `RookieEspnValue` in-place (que exigiria ALTER p/ `is_final`).
  `Player.espn_ref_value` vira **cache materializado**; `ESPNValue` aposentado;
  `RookieEspnValue` migrado/generalizado **por último**.
- **Backfill seguro:** **248 value-bearing, 100% com sid** (os 2 sem-sid eram os órfãos
  279/280, já deletados no E4-b); **0 sids duplicados** → chave `(sid, season)` segura. A
  coluna é populada **a partir de si mesma** → pós-backfill **coluna == store** (sem
  backfill store→coluna separado).
- **Refactor central (o grosso do E4-c):** os **8 escritores** de `espn_ref_value` passam a
  um **helper único** `set_espn_value` (store upsert **+** materializa a coluna),
  substituindo os `player.espn_ref_value = X` espalhados.
- **Leitores:** **só a badge PROV do cap_projector** é repontada (`ESPNValue`→store, join
  `player_id`→`sleeper_id`); **todos os demais leem a coluna materializada, inalterados**;
  a **engine nunca vira lookup** (pureza de graça).
- **Ordem (1-5), irreversível isolado:** (1) criar tabela, (2) backfill, (3) rotear
  escritores ao helper, (4) repontar badge — **todos reversíveis, sem downtime**; (5) DROP
  `ESPNValue` + generalizar `RookieEspnValue` — **irreversível-sem-backup, isolado no fim**.

**SUB-FATIAMENTO (E4-c vira guarda-chuva)**
- **[[E4-c-1]] — fundação (aditivo/reversível, agora):** passos 1-4. **Já entrega o store ao
  [[DP1]].** Backup antes do backfill; nada destrutivo; a coluna serve os leitores o tempo
  todo.
- **[[E4-c-2]] — limpeza (destrutivo/isolado, higiene):** passo 5. Sem leitor após o
  repontamento → pode esperar.

**DECISÕES DE ESCOPO (owner, pós-F1)**
1. **Season do backfill = 2026**, marcado **preliminar** (a tabela ESPN atual é prévia;
   serve 2026; o import definitivo futuro re-materializa).
2. **Linhas backfilladas:** `adjusted` autoritativo, `raw` **vazio** (não recuperável sem
   perda pelo floor), `is_final=False` (preliminares; o import definitivo completa).
3. **DST incluídas** no store como qualquer jogador (**não filtrar**) — seguem a mesma regra
   de cap/valor da liga. **F2 deve validar** que a chave do store funciona com o **sid de
   texto** das DST (`"IND"`,`"BUF"`…).
4. **Sequência:** **E4-c-1 agora** (constrói a fundação com o contexto fresco); **DP1 logo
   depois**, perto do draft; **E4-c-2 quando convier** (higiene).

**DEPENDÊNCIAS**
- Guarda-chuva de **[[E4-c-1]]/[[E4-c-2]]**. Fatia de **[[E4]]**. **[[E4-c-1]] habilita
  [[DP1]]**. Beneficia-se de **[[E4-b]]** (chave saneada — ✅).

---

### E4-c-2 — Store canônico: limpeza (drop ESPNValue + generalizar RookieEspnValue)
🔲 **Pendente** — Prioridade **Baixa (higiene; quando convier)** — fatia de **[[E4-c]]** (MAN-E4-c-F1) — **único passo destrutivo (irreversível-sem-backup)**

**ESCOPO** (passo 5 da ordem da F1)
- **Dropar `ESPNValue`** (vazio em prod → sem migração de linhas; após confirmar 0 leitores
  pós-repontamento da badge no E4-c-1).
- **Generalizar/retirar `RookieEspnValue`** — migrar suas linhas transitórias p/ o store
  canônico e aposentar a tabela.

**POR QUÊ ISOLADO**
- É o **único ponto irreversível-sem-backup**; sem leitor após o E4-c-1 → **higiene pura**,
  pode esperar. **Backup `/data/dynasty_*.db` antes.**

**DEPENDÊNCIAS**
- Fatia de **[[E4-c]]**. Depende de **[[E4-c-1]]** (badge já repontada). **Não bloqueia
  [[DP1]].**
- **⚠️ NOTA DP3 (31/07/2026): reescopo agora desbloqueado (DP3 ✅).** A REFINE do [[DP3]] concluiu
  que a metade "generalizar/migrar `RookieEspnValue`" **colide** com a natureza nova da tabela
  pós-DP3 (membership da classe entrante via `in_class` + valor opcional — semântica sem casa no
  `EspnValueStore`, que é `(sid, season, valor)` puro). Sequenciamento decidido: reescopar **depois
  do DP3** — **o DP3 fechou ✅ em 31/07/2026, então a condição está satisfeita**. Ao reabrir este
  item: manter o DROP do `ESPNValue` legado; a metade RookieEspnValue é reenquadrada/cancelada em
  sessão própria (a tabela agora é membership+valor, não só valor órfão). Escopo acima ainda **não**
  foi reescrito.

---

### E5 — Microcopy do review do import ESPN contradiz o pipeline do store ("todos receberão $1")
⚠️ **F2 implementado — validado em localhost; aguarda smoke em prod** — Prioridade **Média** — MAN-E5-REG (09/07/2026) / F1 / F2 (10/07/2026)

**CONTEXTO**
O review do import ESPN exibe, no cabeçalho da seção "Não Encontrados", o texto
**"todos receberão $1"**. Esse texto é **anterior ao [[E2]]**: desde o **E2-F2**,
entradas `not_found` com valor > 0 resolvidas a `sleeper_id` vão para o store
(`RookieEspnValue`) no confirm, e o salário no rookie draft é **`floor(ESPN×1.2)`** via
fonte única (`year1_salary`), não $1. O caso de validação do E2-F2 foi o próprio
**Jeremiyah Love** (adj 55 → salário $55, não $1). O "$1" só permanece verdadeiro para
as subclasses **excluídas do store** ($0, K/DST, resolução ambígua). O texto stale
comunica falha no **caminho feliz** e **travou uma operação real de co-admin em prod**
(Rafa).

**PROBLEMA / OPORTUNIDADE**
A microcopy orienta a decisão do admin no **momento do confirm** — a superfície de maior
dano para uma divergência docs×código. Ao afirmar "todos receberão $1", contradiz o
pipeline real pós-E2 e faz o admin acreditar que rookies com valor ESPN serão zerados,
quando na verdade vão para o store e recebem `floor(ESPN×1.2)`. Escopo do item: alinhar
a comunicação da tela ao pipeline real — corrigir o microcopy stale e **comunicar o
destino real de cada classe** de "Não Encontrados" (com valor>0 → store; $0 / K-DST /
ambíguo → $1/excluído).

**EVIDÊNCIA**
- Screenshot de prod (09/07/2026, operação real do co-admin Rafa): cabeçalho
  "**Não Encontrados (85) — todos receberão $1**"; **Jeremiyah Love ARI $46** listado.
- Classe do problema: **divergência docs×código** (lente 6 do [[AUD1]]), na superfície
  de maior dano (microcopy que orienta decisão do admin no confirm).

**DISCUSSÃO / QUESTÕES EM ABERTO (F1)**
- Onde vive o texto ("todos receberão $1") — template do review do import ESPN? Há
  réplica?
- O texto deve enumerar o destino por classe (valor>0→store vs. $0/K-DST/ambíguo→$1)?
- A tela distingue hoje visualmente as subclasses de "Não Encontrados", ou lista tudo
  num bloco único?

**F1 — ACHADOS (diagnose read-only, 10/07/2026 — concluída)**

**VEREDITO: problema de TEXTO PURO.** Nenhum bug de comportamento. O pipeline pós-E2 está
correto no código; só a microcopy da tela mente. Escopo do F2 **não** muda.

*1) Inventário de microcopy (todos os textos de destino de valor do fluxo import ESPN):*

| # | Local | Texto | Veredito | Evidência (código) |
|---|-------|-------|----------|--------------------|
| 1 | `espn_review.html:84` | "Não Encontrados — **todos receberão $1**" | **STALE/FALSO** p/ skill valor>0 | `confirm` manda `not_found` p/ `_resolve_not_found_to_store` (admin.py:725,731); nenhum Player recebe $1 |
| 2 | `espn_review.html:70` | opção skip "**Nenhum (aplicar $1)**" | **STALE/FALSO** p/ approximate-skip resolvível | approximate não-resolvido também vai ao store (admin.py:726-729); só cai em $1 se excluído do store |
| 3 | `espn_review.html:190` (JS) | "`${total_notfound}` **com $1**" | **STALE** (superestima) | `total_notfound` = approx-unresolved + `len(not_found)` (admin.py:714,717); parte foi ao store |
| 4 | `espn_review.html:101` | "Ausentes no PDF — **receberão $1**" | **CORRETO** (classe distinta) | `absent` são Players do DB → `_save_espn_value(pid, 0.0, 1.0)` (admin.py:736-738) grava `espn_ref_value=1.0` de fato |
| 5 | `espn_import.html:93` | "Jogadores com **$0 recebem espn_adjusted=$1**" | **CORRETO** | parser: `espn_adjusted = max(1.0, int(raw*1.2))` (espn_pdf_parser.py:129) |
| — | `admin.py:716` | comentário "`# Not found + absent → $1`" | **STALE** (comentário de código, não UI) | contradiz o store logo abaixo; fora do escopo de UI, mas registra a mesma confusão |

*2) Destino REAL por subclasse de "Não Encontrados" (bucket é um MIX; o header achata tudo p/ $1):*

| Subclasse | Vai ao store? | Salário se materializada no draft | Claim "$1"? |
|-----------|---------------|-----------------------------------|-------------|
| Skill, valor>0, sid resolvível | **SIM** (`RookieEspnValue`) | `floor(ESPN×1.2)` via `year1_salary("rookie_draft",...)` = `max(1,int(adj))` | **FALSO** (>$1 p/ valor>0) |
| Valor $0 | Não (`espn_raw<=0` skip, admin.py:552) | $1 (`floor(0)`=max(1,0)) | Verdadeiro |
| K/DST | Não (skip explícito, admin.py:550) | $1 se criado (fora do cap de qualquer forma) | Verdadeiro |
| Ambíguo (sid não único) | Não (`_resolve_entry_sid`→None, admin.py:533,556) | $1 (sem valor no store) | Verdadeiro |
| Pool Sleeper indisponível | Não (resolução falha → todos ambíguos/exceção, admin.py:732) | $1 | Verdadeiro (degradação) |

**Jeremiyah Love (skill, ARI, raw $46, sid resolvível):** classificado **store** → adj `int(46×1.2)=55` → salário **$55** no draft, **NÃO $1**. Idem **Carnell Tate** (raw $12 → adj 14 → **$14**). Ambos sob o header "todos receberão $1" na evidência — exatamente o texto stale.

*3) Existe caminho que aplica $1 a entrada coberta pelo store?* **NÃO.** No confirm, `not_found`/approx-skip **não escrevem Player nenhum** — só `upsert_rookie_espn` no store; `total_notfound` é **contador de exibição**, não escrita. No draft, `draft_import.py:132-135` e `record_acquisition` leem o store (`rookie_espn_adjusted`) → `floor(ESPN×1.2)`. $1 só surge quando o store está vazio p/ o sid (subclasses excluídas) — comportamento correto, não bug.

*4) Réplicas (busca pelo padrão de saída "$1"/"receber"/"not_found"/"com $1" em templates+JS+routes):* a semântica de destino-de-valor do fluxo import ESPN vive em **4 pontos, todos em `espn_review.html`** (linhas 70, 84, 101, 190) — **sem réplica** em outro template, JS externo ou flash de rota. Demais hits de "$1" (salary.html, auction.html, admin_review.html) são regras de salário não relacionadas (waiver/FA ano1, min rookie, default unknown). O único eco fora da UI é o **comentário** `admin.py:716`.

*5) Sinal já pronto p/ o F2 comunicar destino por classe (sem backend novo obrigatório):*
- **Pós-confirm:** a resposta do `/confirm` **já retorna** `rookie_store: {resolved, ambiguous, skipped}` (admin.py:764) — o JS da linha 190 **ignora**. F2 pode mostrar o split real ("X → store de rookie, Y → $1") reusando o que já volta.
- **Pré-confirm (render do review):** o split **não** é computado hoje (a resolução só roda no confirm). As entradas de `not_found` já carregam `name/nfl_team/position/espn_raw`; o classificador é **derivável no render** reusando os helpers **read-only** existentes (`_build_pool_index`/`_resolve_entry_sid`/regra `_resolve_not_found_to_store`) — pequeno acréscimo de backend, decisão do F2.

*Observação (não infla o E5, não é item novo):* o texto #4 (absent→$1) é **CORRETO** mas revela que Players do DB **ausentes do Top-300 têm `espn_ref_value` sobrescrito p/ $1** a cada import (admin.py:738). É comportamento **pré-existente e plausivelmente intencional** (jogador saiu do ranking → valor ~$1); **não** é a classe "store recebe $1" do ponto 3. Registrado como observação p/ ciência do owner; sem criar item até ficar caracterizado como defeito.

*Premissas do prompt contradichas pelo código:* **nenhuma.** Todas as premissas (not_found skill valor>0 → store → `floor(ESPN×1.2)`; "$1" só p/ excluídas; Love como caso feliz) batem com o código.

**F2 — IMPLEMENTAÇÃO (10/07/2026, ⚠️ validado em localhost) — decisão owner: opção (b), tela auto-explicativa; só comunicação, comportamento intacto**

*Classificador único (fonte da decisão store×$1, read-only):* novo `_classify_not_found_entry(entry, idx)` (`routes/admin.py`) retorna `('store', sid)` ou `('excluded', motivo∈{kdst,zero,ambiguous})`. `_resolve_not_found_to_store` foi **refatorado p/ consumi-lo** (contagens `resolved/ambiguous/skipped` idênticas às de antes — predicado preservado byte-a-byte: K/DST→skip, $0→skip, sid None→ambíguo, senão upsert). O mesmo classificador alimenta o split do render → **o texto da tela não pode divergir do que o confirm faz**.

*Split server-side no render (`espn_review_page`):* computa `nf_store` (entrantes que resolvem a sid; cada um com `projected_salary` via **`salary_engine.year1_salary`** — fonte única, sem replicar a conta em template/JS) e `nf_excluded` ($0/K-DST/ambíguo/pool-indisponível). Sem novo caminho de escrita; pool indisponível → tudo em `nf_excluded` (mesma degradação do confirm).

*Textos corrigidos (`templates/espn_review.html`):*
1. Seção "Não Encontrados" agora **dividida por destino**: 🟢 "Entrantes → store de rookie (N)" com texto de salário projetado `floor(ESPN×1.2)` e tag `raw → $proj`; ⚪ "Sem valor aproveitável → $1 (N)" ($0/K-D-ST/ambíguo). Soma dos dois = total de não-encontrados.
2. Opção de skip dos aproximados: "Nenhum (aplicar $1)" → "**Nenhum destes (→ store de rookie, ou $1 se sem valor)**".
3. Resumo pós-confirm (JS): consome `d.rookie_store` → "`resolved` → store de rookie (salário projetado), `ambiguous+skipped` → $1" (era "`total_notfound` com $1", que superestimava).
4. "Ausentes no PDF": header + parágrafo explicitando **regra de liga** (veterano fora do Top-300 → referência $1); **comportamento intacto** (`_save_espn_value(pid, 0.0, 1.0)`).
5. Comentário stale `admin.py:716` reescrito (contador de exibição, não escrita de $1).

*Validação localhost:* `salary_engine_test` **48/48**; ambos os templates parseiam (Jinja); byte-compile de `admin.py` OK; teste sintético do classificador — Jeremiyah Love (adj 55)→store **$55**, Carnell Tate (adj 14)→store **$14**, D/ST→$1 (kdst), $0→$1 (zero), ambíguo→$1; **soma store+excluded = total** (partição correta). **Pendente:** smoke em prod (render do review + confirm com PDF real).

**DEPENDÊNCIAS**
- Relaciona-se com: **[[E2]]** (store — ⚠️), **[[E2-RISK]]** (✅), **[[E4-a]]** (✅ —
  split de referência 211/5/84/62), **[[E3]]** (limpeza da mesma UI de import — 🔲;
  relaciona-se, **não bloqueia**). Não bloqueia itens abertos.

---

### DP1 — Board de planejamento de cap pré-draft (rookies)
⚠️ **Implementado (F2) — validado em localhost; smoke em prod pendente** — Prioridade **a definir** — MAN-DP1-REG (08/06/2026) / F1 / F2 (10/06/2026) — **F1 ✅ diagnose read-only concluída** (achados absorvidos abaixo); **F2 ✅ board + simulação multi-pick no backend** (validado localhost: `salary_engine_test` 48/48 verde, smoke das rotas OK; ⚠️ → ✅ só após smoke em prod)

> **NOTA DE REVISÃO (12/06/2026, ver [[DP2]]):** a base da simulação do DP1-F2 — "roster integral
> com salário ATUAL; cenário vazio = budget atual" (decisão explícita da F2 abaixo) — foi
> **conscientemente revisada pelo DP2**. O fluxo virou uma cadeia só: a simulação de rookies passa a
> partir do **cenário keep/corte** (com salário projetado, base idêntica à do summary do F10), e os
> números de cap/budget/spots passam a viver numa **barra sticky única**. O endpoint `/simulate` do
> DP1-F2 foi **removido** (fundido no `/budget` canônico do F10 estendido com `rookie_sids`). O
> histórico do DP1 abaixo fica como está (registro da decisão original); o comportamento vivo é o do
> DP2.

**CONTEXTO**
Owners precisam planejar o rookie draft contra o cap: avaliar drops, valorização de contratos
e picks sabendo o valor de referência ESPN dos rookies e o salário que cada um custaria se
draftado. Hoje isso não existe — exige planilha manual; é o gap que o Manager quer preencher.

**DESCRIÇÃO**
Um board que lista os **rookies entrantes** com `espn_ref_value` e o **salário projetado**
(`floor(ESPN×1.2)`), e permite ao owner **simular** o impacto no cap de draftar um rookie numa
pick. **Projeção, não pré-contrato** — o cap real só muda no draft (a simulação não cria
contrato vivo).

**DOMÍNIO / LOCALIZAÇÃO**
Cap (não fantasy points) → mora no **Manager** (cap_projector), acessível a todos os owners —
**não** no Optimizer (estatística, acesso restrito).

**REUSO (sem réplica)**
`floor(ESPN×1.2)` é fonte única no `salary_engine` (`year1_salary`) — reusar, **não** replicar
em JS/template (mesmo princípio do T2-FIX-2 / F10).

**Exemplo de uso:** owner da pick 1.1 avalia Jeremiyah Love (ESPN $46 → projeção ~$55) contra
o próprio cap.

**DEPENDÊNCIAS / FONTE DE DADOS (corrigida na F1/F2 — premissa do REG estava errada)**
- O DP1 **lê `RookieEspnValue` filtrada pela season entrante** (`get_current_season()+1`),
  **não** o store canônico via `espn_store_adjusted`. Motivo empírico: o backfill do
  `EspnValueStore` veio de `SELECT FROM players` (`app.py:390`), ou seja **só rosterados** —
  os rookies não-rosterados nunca entram no canônico hoje; ler o canônico devolveria board
  **vazio** de entrantes. **[[E4-c-2]]** (que subsumiria `RookieEspnValue` no canônico) **não
  bloqueia nem é pré-requisito do DP1** — quando rodar, o read vira troca de 1 linha
  (`rookie_espn_adjusted` → `espn_store_adjusted`). A premissa do REG ("DP1 lê o canônico")
  ficou **corrigida** aqui e na F1 (CORREÇÃO DE PREMISSA, abaixo).

**F1 — ACHADOS (diagnose read-only, MAN-DP1-F1, 09/06/2026; sem alteração de código/schema/DB)**

*Snapshot:* seed local `dynasty.db` está defasado — **não tem** as tabelas `rookie_espn_value`
nem `espn_value_store` (criadas aditivamente no boot via `db.create_all()`; o backfill de 273
linhas vive em **prod**). Logo a validação de **conteúdo** de linha é por código (caminhos de
escrita), não por contagem local; a análise estrutural independe disso.

**VEREDITO Q1 — cabe no modelo atual? → SIM.** Nenhuma nova representação de jogador
não-rosterado é necessária. `RookieEspnValue` (`models.py:448`) **já é** essa representação:
keyed por `(sleeper_id, season)`, deliberadamente **não-Player** (não polui roster/cap), e o
próprio docstring nomeia o DP1 como consumidor. O **stub-$1 segue rejeitado** pelos mesmos
motivos do E2-REFINE — `RookieEspnValue` existe precisamente como a alternativa não-stub; a
conclusão se mantém, não há motivo novo para revisá-la. O board, a simulação e o salário
projetado operam **sem nenhuma row de `player`** (ver Q3/Q4).

**CORREÇÃO DE PREMISSA (decisiva).** A premissa do prompt e a linha de DEPENDÊNCIAS acima
("DP1 lê o store canônico `espn_store_adjusted`") está **empiricamente incorreta para listar
entrantes no estado de hoje (E4-c-2 pendente)**. Evidência de caminho de escrita:
- O **único** escritor de `EspnValueStore` é `set_espn_value` (`models.py:551`), que **exige um
  objeto `player`** (materializa `player.espn_ref_value`). Todos os 8 chamadores passam um
  `Player` existente → o store canônico (273 linhas) contém **só rosterados**.
- Os **entrantes não-rosterados** entram por `_resolve_not_found_to_store` (`admin.py:582`) →
  `upsert_rookie_espn` → **`RookieEspnValue`**, nunca em `EspnValueStore` (não há Player).
- Confirma o achado E4-F1 (linha ~1729): "`RookieEspnValue` é transitória e **complementar** —
  cobre o vão pré-roster que as outras não cobrem".
→ **DP1-F2 deve ler `RookieEspnValue` (`rookie_espn_adjusted` + query por season), NÃO
`espn_store_adjusted`.** Ler só o canônico hoje renderiza board **vazio** de entrantes. A frase
"lê o canônico" é **aspiracional (pós-E4-c-2)**, quando o `RookieEspnValue` for subsumido no
store. Isto é o que faz "E4-c-2 não bloqueia DP1" ser verdadeiro: o DP1 lê a fonte transitória
direto; quando E4-c-2 migrar as linhas, o read vira troca de 1 linha (`rookie_espn_adjusted` →
`espn_store_adjusted`, ambos `adjusted` por sid+season).

**Q2 — fonte da lista de entrantes.** Autoritativa = **`RookieEspnValue` filtrada por `season`**
(alvo = `get_current_season()+1`). O **critério que separa entrante de veterano/FA já está
embutido na construção da tabela**: ela só recebe entradas ESPN `not_found` (sem Player),
skill (K/DST excluídos), valor>0, resolvidas a um `sid` **único** (Brown-safe,
`_resolve_entry_sid` `admin.py:566`). O filtro de season é confiável (coluna + `uq(sid,season)`).
*Janela de dados:* import ESPN → **limpa no fim do rookie draft** (`clear_rookie_espn_store`,
`offseason.py:716`) — exatamente a janela de planejamento pré-draft que o DP1 serve; fora dela o
board é vazio por design. *Nuance:* semanticamente é "entrante ESPN-valorado não-rosterado" (a
classe de rookies + eventual FA não-rosterado no sheet), não estritamente "rookie".
*Gap menor (read-only, sem schema):* não há helper "listar todos os rookies da season" — só o
single `rookie_espn_adjusted`; F2 adiciona uma query `RookieEspnValue.query.filter_by(season=…)`
(leitura, não modelo).

**Q3 — salário projetado `floor(ESPN×1.2)`: fonte única confirmada, SEM réplica.** Canônico =
`salary_engine.year1_salary("rookie_draft", 0, espn_adj)` (`salary_engine.py:63`; rookie →
`_floor(espn_adj)`). O `×1.2` é aplicado na **escrita** do store (`espn_adjusted = raw×1.2`); o
`floor` no `year1_salary`. O board invoca **exatamente como o `draft_import.py:135` já faz**:
`year1_salary("rookie_draft", 0, rookie_espn_adjusted(sid, season))` — `rookie_espn_adjusted` lê
por sid, **sem row de Player**. Consumidores de `year1_salary`/`floor(ESPN×1.2)`: `draft_import`
(135/143/149/259), `record_acquisition` (`models.py:386`), `/api/salary/calculate`
(`full_contract_table`). **Nenhuma réplica JS/template do cálculo de salário** — as strings
`floor(ESPN×1.2)` em `salary.html`/`auction.html` são **texto de ajuda**, não cálculo; o `×1.2`
em `salary.py:46`/`admin.py:173` é a conversão raw→adjusted na entrada (padrão canônico), não
réplica do floor.

**Q4 — simulação de cap: infra reaproveitável + RÉPLICA JS confirmada (débito F10).** Canônico =
`salary_engine.draft_budget(team_players)` (puro: lista de players → dict de budget). O endpoint
`/api/cap_projector/<team>` (`salary.py:64`) já devolve `budget` + `next_salary` por jogador.
**Réplica JS confirmada:** `cap_projector.html` `updateSummary()` (linhas 142-176) **reimplementa
em JS** a agregação de budget (total, remaining, usable, spots, min $1/spot, avisos over-cap) —
duplica `draft_budget()`. É o débito que o F10/T2-FIX-2 sinaliza ("`draft_budget` já replicado em
JS no cap_projector"). A simulação "draftar este rookie → cap fica assim" = somar o
`projected_salary` do rookie ao total dos mantidos e recalcular budget; **se feita em JS encosta
nessa réplica**. Caminho limpo: estender o **backend** a aceitar um salário hipotético e
devolver `draft_budget` (evita ampliar a réplica) — decisão de F2. `draft_budget` lê só
`p.salary`/`p.is_dropped`; o rookie hipotético entra como "+salário", **sem precisar de Player**.

**Q5 — encaixe de tela + acesso.** Mora em **`cap_projector`** (`salary_bp`, rota `/cap_projector`
`salary.py:19`, template `cap_projector.html`) — nova seção/aba na página existente. Acesso:
`@login_required` **apenas**, **sem `@admin_required`** → todos os owners. Time do owner =
`current_user.team_rel` (precedente M17), **já cabeado** em `salary.py:25-27` (pré-seleciona
`my_team`). A simulação reusa o `teamData` já carregado (mantidos do owner) + salário do rookie.
*Pick é só contexto de UX:* a regra 8.2.7 (`year1_salary` rookie) **não depende da pick** — o cap
delta é o salário projetado independentemente do slot; mostrar "suas picks" (modelo `Pick`) é
enriquecimento opcional, não requisito do cálculo.

**ESCOPO PROPOSTO PARA O F2 (a confirmar antes de gerar prompt de IMPL):**
1. Read source = **`RookieEspnValue` por season** (NÃO `espn_store_adjusted`) — +1 query de lista.
2. Salário = `year1_salary("rookie_draft", 0, rookie_espn_adjusted(...))` — fonte única, reuso.
3. Simulação = estender backend p/ budget com salário hipotético (não ampliar a réplica JS).
4. Tela = nova seção em `cap_projector.html`; acesso `@login_required`; time via `current_user`.
5. Réplicas encontradas: **1** — agregação de budget em JS (`updateSummary`, débito F10).
   Salário: **0** réplicas. Decisão de modelo: **cabe no atual, sem nova representação**.

**F2 — IMPLEMENTADO (MAN-DP1-F2, 10/06/2026)** — ⚠️ validado em localhost; smoke em prod pendente.

Board entregue como **nova seção em `cap_projector.html`** ("🏈 Planejamento de Rookie Draft"),
abaixo do projetor existente. Dois endpoints novos em `routes/salary.py` (ambos `@login_required`,
sem admin gate):
- `GET /api/cap_projector/rookies` — lista os entrantes da season-alvo de **`RookieEspnValue`**
  (ordenado por valor), cada um com ESPN ref (raw) e `projected_salary` via
  `year1_salary("rookie_draft", 0, espn_adjusted)` — **fonte única, sem row de Player, sem réplica**
  (mesma invocação do `draft_import.py`).
- `POST /api/cap_projector/simulate` — recebe `{rookie_sids: [...]}`, calcula o budget do cenário
  **no backend** via `draft_budget()` canônico: roster ativo do `current_user.team_rel` (M17, cap
  atual) + os rookies do cenário como "+salário" (objeto transitório em memória — **sem
  materializar Player**, stub-$1 segue rejeitado). Cenário vazio → budget atual, idêntico ao
  `/api/cap_projector`.

**Simulação no backend (não amplia o F10):** a réplica JS de budget (`updateSummary`) ficou
**intocada**; a nova seção lê `keeper_salaries`/`usable_draft_budget` direto da resposta do
backend — **nenhuma agregação de cap em JS** e **0 réplica nova de `×1.2`** no template (grep
confirmado). O F10 (deduplicar `updateSummary`) segue sendo trabalho próprio, fora deste escopo.

**Fora de escopo (explícito):** **persistência de cenário** ("salvar meu plano de draft") — o
cenário vive só no cliente durante a sessão; nada é escrito (validado: `RookieEspnValue` e o cap
do time inalterados após simular). Seria item próprio se priorizado. **Pick é só contexto de UX**:
a regra 8.2.7 não depende do slot, então o board não modela picks (enriquecimento opcional futuro).

**Validação localhost (10/06/2026):** `salary_engine_test.py` 48/48 verde; smoke via test client
(usuário não-admin logado): `GET /cap_projector` 200; rookies de `RookieEspnValue` (canônico vazio
no DB — confirma fonte correta); spot-check `$46→$55` e `$3→$3`; cenário 2 picks → soma `+$58` no
backend; cenário vazio → budget atual sem alteração; nada escrito (store + cap intactos). **Falta:**
smoke em prod (depende de import ESPN da season popular `RookieEspnValue`) → manter ⚠️ até lá.

---

### F14 — Nomes do board de rookies sem sufixo de geração
🔲 **Registrado 31/07/2026** — MAN-F13-CLOSE (achado do smoke; **cosmético, não implementar agora**) — Prioridade **Baixa**

**PROBLEMA / OPORTUNIDADE**
Com o [[DP3]] a lista do board passou a vir do **pool do Sleeper** (via captura), e os nomes
exibidos perderam os **sufixos de geração** (Jr., II, III…) que a fonte ESPN carregava — o
`full_name` do Sleeper às vezes não os traz. **Não afeta identidade** — o board casa e projeta por
`sleeper_player_id` (resolvido no matcher E4-a / captura), não por string de nome; é só o rótulo na
tela. Puramente cosmético.

**CAMINHOS A AVALIAR (não decididos)**
- Preferir o nome da fonte ESPN quando houver (o `RookieEspnValue.name` do import pode ter o sufixo).
- Ou compor o sufixo a partir de outro campo do pool.

**DEPENDÊNCIAS**
- Relaciona-se com: [[DP3]] (board), [[E2]] (store de nome). Bloqueia: nada.

---

### F15 — Remover edição manual de picks (obsoleta pós-S2)
🔲 **Registrado 17/08/2026 (MAN-PICKEDIT-REG)** — Prioridade **Média** — **registro apenas; nenhuma
alteração de código**

**DECISÃO DO OWNER (17/08/2026)**
A funcionalidade de **editar picks manualmente** (via PATCH `/api/picks/<id>` + modal ✎ no board)
deve ser **removida, não escondida**. Ela nasceu na era em que a titularidade de uma pick podia
divergir entre o Sleeper (autoridade temporária) e o Manager (autoridade de projeção). Desde o
[[S2]] o sync é **determinístico**: a permutação administrativa é descontada ao ingerir
`/traded_picks`, e não há caso legítimo de divergência que justifique uma mutação manual paralela —
é risco de inconsistência, não conveniência.

**SINTOMA ORIGINAL (achado MAN-UX20-F1)**
O botão ✎ do board global de picks aparece para **todo usuário** (sem gate de admin no template); a
falha para não-admin é **silenciosa** (`savePick` não trata a resposta de permissão negada — 403 é
engolido). A decisão de remover é mais forte que a de esconder: fecha a questão de raiz.

**ESCOPO EM DUAS PARTES, COM DESTINOS DISTINTOS**

- **UI: ✅ FECHADA de carona na [[UX20]] (17/08/2026, MAN-UX20-F2, validada em prod no
  MAN-UX20-DONE).** O redesenho reconstituiu as células sem o botão, e o cliente perdeu o `✎`, o
  modal `#pick-modal` e os handlers `openPickEdit`/`closePick`/`savePick` — mais o `resetPick()`
  que já era **código morto**. Render medido: **0 ocorrências**. ⇒ o sintoma original (botão
  visível para todos, 403 silencioso) **não existe mais**.

  ⛔ **O que sobra deste item é SÓ o backend** — e o `🔲` no topo se refere a ele. A rota PATCH
  continua viva **de propósito**: removê-la sem a conferência abaixo é que seria o risco.

- **Backend: trabalho próprio** — antes de remover a rota `/api/picks/<id>` (PATCH) e o handler
  `update_pick`, conferir se existe consumidor **além do modal ✎ do board** que a chama:
  - ⏤ Scripts de seed ou migration?
  - ⏤ Testes unitários que a cobertura depende?
  - ⏤ Sync ou importador (draft_import, auction) que use a rota?
  - ⏤ Outro sítio da UI que não o board?

  **Conferência é pré-requisito:** se houver consumidor fora do board, reportar antes de remover —
  a decisão de remover também esse consumidor é do owner, não do item.

**RELAÇÕES**
- [[UX20]] ✅ (o redesenho **já absorveu** a remoção de UI — seção detalhada no
  `improvements_archive.md`; o pré-requisito de UI está **cumprido**).
- [[S2]] (a razão de a funcionalidade ser obsoleta — S2 tornou o sync determinístico).

---

### S5 — Tela que prescreve a permutação do board ao co-admin (ex-fatia F2-3 do S2)
🔲 **Registrado 02/08/2026** — MAN-S2-DONE (fatia **não iniciada**, desmembrada do [[S2]] no
fechamento para não se perder na migração O3) — Prioridade **Média** — família [[S1]] / [[S2]]

**CONTEXTO**
O [[S2]] ✅ entregou o **desconto** da permutação administrativa (`board_mirror.py`): dado que o
board do Sleeper foi montado, o Manager desfaz a ficção ao ler `/traded_picks`. A F1b recomendou
**três** fatias; as duas primeiras estão em produção, esta é a terceira.

**O QUE FALTA**
Hoje a montagem é **conhecimento tácito do co-admin**: ele decide quais picks permutar na UI do
Sleeper, e o owner arma o toggle depois. O desconto assume que a montagem seguiu exatamente
`π = S⁻¹∘L`. A tela fecharia o laço: o Manager **calcula π**, **emite a lista exata de permutações**
a executar no Sleeper, e só então oferece o armamento — passando de "torcer para que a montagem
tenha sido a esperada" para "o Manager prescreveu, logo sabe o que vai ler de volta".

**POR QUE NÃO É URGENTE**
O desconto **já se protege** do caso ruim: `build_permutation` exige **bijeção**, e board
meio-montado desliga o desconto em vez de corromper (ver F2 do S2, no archive). O risco residual é
uma montagem **completa mas diferente** da prevista — possível, mas exigiria o co-admin inventar
outra convenção. A tela elimina esse resíduo e, principalmente, **remove o conhecimento tácito**.

**ESCOPO PROVÁVEL (a refinar em F1)**
- Superfície na intertemporada (passo do lottery) ou no `/admin`, ao lado do toggle já existente.
- Lê π de `board_mirror.build_permutation` — **fonte única já implementada**, sem recomputar.
- Renderiza as permutações como instrução operacional ("mover a pick R1 de X para Y"), no espírito
  do [[OFF26-5]] (runbook do Cowork).
- Idealmente **arma o toggle no mesmo fluxo**, para que declarar "montei" e "está montado" sejam o
  mesmo ato.

**QUESTÕES EM ABERTO** (F1)
- A tela deve **verificar** a montagem depois de feita (comparar `/traded_picks` com π esperado e
  reportar divergência), ou só prescrever? Verificar é mais forte e é barato — a F1a já fez isso
  manualmente.
- Cabe no `/offseason` como sub-passo do lottery, ou é card do `/admin`?
- Vale gerar o runbook em texto copiável (padrão [[OFF26-5]]) para o co-admin seguir fora do app?

**DEPENDÊNCIAS**
- Depende de: [[S2]] ✅ (o `board_mirror.py` já expõe π). **Não bloqueia nada** — o desconto opera
  sem ela. Relaciona-se com [[M16]], [[M8]], [[OFF26-5]].

---

### S4 — Histórico (`PlayerHistory` / `Trade`) sem chave estável de time
🔲 **Registrado 02/08/2026** — MAN-S4-REG (**registro apenas** — nenhum código, nenhum dado do banco
tocado) — Prioridade **Média** — família [[S1]] / [[S3]]; achado colateral da **S3-F1**

**CONTEXTO**
A diagnose do [[S3]] (commit `be16de1`) fechou o match de picks por nome, mas ao varrer a classe
inteira encontrou **dois domínios sem chave estável nenhuma** — não é que a chave exista e não seja
usada (caso do S3), é que **ela não existe no schema**.

**MECANISMO — o nome está dentro da chave de dedupe**
`PlayerHistory` guarda o time só como **`team_name` string** (`models.py:780`); não há `team_id`. E
esse campo participa do **índice UNIQUE** que o [[F8]]a criou para garantir idempotência do rebuild
canônico do histórico (Migration 5, `app.py:361`):

```
UNIQUE (player_id, season, event_type, team_name, sleeper_event_ref)
```

O quinteto foi desenhado para que o mesmo evento, re-ingerido, **colida** e seja descartado. Como o
`team_name` é gravado a partir do nome vivo no momento da escrita
(`models.py:232,237` — `team_name = player.team_rel.name`), um rename de time faz o **mesmo evento**
passar a ser gravado com um valor diferente na quinta posição da chave.

**GATILHO E CONSEQUÊNCIA**
O sync renomeia `Team.name` a partir do Sleeper (`sync_sleeper.py:181-189`). A partir daí, qualquer
re-execução do rebuild/backfill do histórico grava as linhas do time renomeado com o nome **novo** —
que **não colide** com as linhas antigas. **A idempotência do histórico deixa de valer** e os eventos
duplicam silenciosamente. É a mesma família do [[F7]] (SalaryHistory duplicado), com a agravante de o
duplicado aqui ser *legítimo* aos olhos do índice.

**SEGUNDA SUPERFÍCIE — `Trade` também é name-only**
`Trade.team_a` / `Trade.team_b` são strings (sem FK). `routes/roster.py:245-250` resolve a
contraparte de uma trade **comparando strings** entre a linha de `Trade` e o `team_name` da
`PlayerHistory`. Trades antigas guardam o nome velho e o histórico novo guarda o novo → a comparação
falha, cai no ramo `else` e o **timeline do jogador perde a contraparte** da trade.

**DISTINÇÃO EM RELAÇÃO AO [[S3]] — por que não cabia lá**
| | [[S3]] (picks) | **S4** (histórico) |
|---|---|---|
| chave estável no schema | **já existe e já está correta** (`Pick.original_team_id`/`current_team_id`) | **não existe** — `PlayerHistory` e `Trade` só têm nome |
| mudança de schema | **nenhuma** | **inevitável** (coluna nova + FK) |
| migração de dado gravado | **nada a migrar** (ids já corretos) | **necessária** — 1.151 linhas de `PlayerHistory` + 53 de `Trade` a resolver por nome histórico, incluindo nomes que já não existem |
| toca índice/auditoria | não (o [[M8]] fica intacto por construção) | **sim** — mexer no UNIQUE do F8a é mexer na garantia de idempotência do rebuild |
| urgência | **bloqueia o retorno do sync** | não bloqueia — degrada o histórico, não o corrompe hoje |

**CASO CONCRETO PENDENTE**
O rename do time 9 (**"Tropa do Bicampeonato 🏆" → "Tropa do Jarra 🏆"**) já está feito no Sleeper e
**ainda não foi ingerido**. Ele é o gatilho tanto do S3 quanto desta classe: quando o sync voltar a
rodar (após o S3-F2), o nome novo passa a ser gravado no histórico. **Não é urgente como o S3** — o
dano só aparece se o rebuild/backfill do histórico for re-executado depois do rename — mas a partir
daí a proteção do F8a está furada.

**QUESTÕES EM ABERTO** (F1)
- **Desenho da chave estável:** adicionar `team_id` (FK) a `PlayerHistory` e `team_a_id`/`team_b_id`
  a `Trade`, mantendo o nome como snapshot histórico? Ou substituir o nome? *(o nome tem valor
  próprio: registra como o time se chamava à época — remover perderia informação)*
- **Índice UNIQUE do [[F8]]a:** trocar `team_name` por `team_id` no quinteto, ou remover o time da
  chave? Qual das duas preserva a intenção original (múltiplos eventos do mesmo tipo/season/time
  distinguíveis por `sleeper_event_ref`)? Recriar o índice exige migração e **revalidar o rebuild
  canônico** — o F8a é o dono dessa garantia.
- **Migração do histórico gravado:** resolver `team_name → team_id` por lookup em `Team.name`
  funciona para os nomes atuais; e para nomes que **já não existem** (times renomeados antes deste
  fix, ou grafias com espaço duplo/emoji)? Precisa de mapa manual? Quantas linhas ficam órfãs?
- **`Trade`:** a resolução de contraparte em `roster.py:245-250` some com a chave estável, ou exige
  fix próprio?
- **Alcance:** há outros índices, dedupes ou joins que usem `team_name` como chave funcional além
  destes dois? (a S3-F1 mapeou `AuctionLog`, `SeasonStandings` e `DraftLotteryResult` como
  **snapshot de display com `team_id` disponível** — fora do risco)

**Nota de ocorrência — o risco deixou de ser teórico (19/08/2026, fonte MAN-WV1-VERIFY-PROD):**
a sonda em `/data/dynasty.db` revelou **3 times renomeados** entre o seed local de 07/08 e o prod
de 19/08 — *Fazenda Pederasta* → **Julia Mendes**, *Miller Time!* → **Haliburton Time!**,
*🕯️🕯️ achane 🕯️🕯️* → **SAFIEL**. Três renames em **12 dias**, na janela mais movimentada do ano.
É exatamente o gatilho que este item descreve (o nome dentro do índice UNIQUE do [[F8]]a).
Consequência operacional imediata, já sentida: **toda releitura de tabela antiga precisa usar os
nomes de prod** — as agregações "por time" da F1 do [[WV1]] saíram com os nomes velhos e tiveram de
ser relidas. ⛔ Nenhuma correção feita; o item segue 🔲.

**Nota de ocorrência (19/11/2026, smoke do [[OFF26-42]]; registro MAN-OFF26-42-CLOSE, sem
diagnose):** na timeline do **McLaurin** (5927), o evento de **drop** mostra o nome **atual** do time
2, e o de **trade** mostra o nome **antigo**. Os dois eventos foram gravados em momentos diferentes:
o drop é um evento retroativo, gravado no sync de 19/11. Isso casa com a classe deste item (o nome do
time copiado no momento da gravação, sem chave estável). ⛔ Não diagnosticado nem corrigido; o item
segue 🔲. A outra metade da mesma observação (a ordem dos eventos) é o [[OFF26-46]].

**DEPENDÊNCIAS**
- Depende de: nada (independente). Relaciona-se com [[S3]] (mesma classe, chave estável ausente em
  vez de ignorada), [[F8]]/[[F8a]] (dono do índice UNIQUE), [[F7]] (precedente de histórico
  duplicado), [[E4-b]] (identidade por string). **Não bloqueia** o [[S2]] nem o [[S3]].

---

### MAN-METH-REG — Candidato a baseline do DEV_METHODOLOGY: F1 refuta premissas do prompt contra o código
🔲 **Registrado 10/06/2026** — MAN-METH-REG (**registro apenas** — não altera código nem o
`DEV_METHODOLOGY.md`) — **candidato a baseline, NÃO regra vigente** — destino: **consolidação no
`DEV_METHODOLOGY.md` em sessão de revisão de metodologia dedicada** (transversal manager / optimizer
/ predictor).

**Lição transversal de processo** que emergiu duas vezes: a **especificação positiva** de um prompt
(descrever só o que se quer que apareça/aconteça) **omite por silêncio** o que está errado ou vai se
perder. O gap "o que o prompt assume × o que o código diz" e "o que existe hoje × o que a proposta
descreve" só aparece se a F1 for **obrigada a olhá-lo** — não cai das perguntas da diagnose.

**REGRA CANDIDATA (forma a refinar na consolidação):**
> Toda **F1 de consumo/refatoração** (item que **lê** ou **reusa** infra existente) deve listar
> explicitamente, **com evidência do código atual**: (a) as **premissas embutidas no prompt que o
> código contradiz**, e (b) os **campos/comportamentos existentes hoje ausentes na especificação
> proposta** — cada item com **parecer**: `premissa falsa` / `remoção intencional` /
> `perda não-intencional` / `deslocamento`. Não basta responder às perguntas da diagnose; o gap
> assumido×real e existe×proposto é entregável próprio da F1.

**OCORRÊNCIAS QUE SUSTENTAM (mesma família — omissão por silêncio):**
- **[[DP1]]-F1 (09–10/06/2026) — premissa de fonte falsa.** O prompt partiu de "o board lê o store
  canônico via `espn_store_adjusted`", repetida em `improvements.md` e no handoff como fato
  assentado. A F1 **refutou contra o código**: o canônico só contém rosterados (backfill de
  `SELECT FROM players`, `app.py:390`); os entrantes vivem em `RookieEspnValue`. **Seguir a premissa
  teria entregue board vazio em produção.** Foi a refutação da premissa — não a resposta às
  perguntas — que salvou o item.
- **[[UX4-b]] (24/04/2026) — campo existente omitido.** Refatoração de UI especificou o design
  positivo (o que deveria aparecer) mas não listou os campos presentes hoje que **sumiriam** no
  design proposto (ESPN + Projeção no roster). Registrado na época como candidato a baseline; **esta
  entrada absorve e generaliza** aquela nota metodológica (origem em UX4-b, ver seção UX4-b).
- **AUD1-F1 pré-execução (11/06/2026) — premissas do próprio prompt refutadas antes do escopo.**
  O prompt MAN-AUD1-F1 afirmou "JS estático" (falso — `static/` só tem CSS; todo JS é inline nos
  templates) e citou "regra MAN-O2" (inexistente — a regra de absorção imediata é do
  DEV_METHODOLOGY; MAN-O2-REFINE é precedente de refinamento documental, outra coisa). Ambas
  refutadas contra código/docs na análise pré-implementação, **antes de aceitar o escopo** — o
  comportamento que esta regra quer tornar obrigatório, demonstrado espontaneamente e confirmado
  como barato (2 greps). Terceira ocorrência da família.

DP1 = premissa de leitura falsa; UX4-b = campo existente omitido. Ambos só visíveis ao olhar o gap
(assumido × real, existe × proposto) — daí a regra única.

**Relaciona-se a** [[validate_prompt_premises_empirically]] (checar empiricamente premissas críticas
do prompt antes do IMPL) e ao princípio de fonte única (T2-FIX-2 / [[F10]]): a refutação da premissa
na F1 é o momento barato de pegar o gap, antes de o IMPL nascer sobre uma base falsa.

⚠️ **Fronteira com o [[MAN-METH-2]] (registrada 14/08/2026):** as duas ocorrências abaixo que
acontecem **antes de executar** (AUD1-F1 pré-execução e MAN-O6-REFINE) são **precedente** do
MAN-METH-2, não deste item. A divisão: **aqui** a regra é sobre o **entregável da F1** — a seção
"REFUTAÇÃO DE PREMISSAS" que as diagnoses passaram a carregar; **lá**, sobre uma **fase que
precede e bloqueia a execução de um prompt de F2**, inclusive quando **não houve F1**. Mesma
lição de fundo (premissa de prompt é hipótese, não ordem), mecanismos distintos.

**Ocorrência adicional (MAN-O6-REFINE, 13/08/2026 — a pedido do owner):** a avaliação prévia do
prompt (antes de executar) refutou uma **restrição embutida** que produziria texto incoerente — a
Parte 4 mandava corrigir "restrito ao emoji divergente", o que geraria `⚠️ **Pendente**` (emoji ×
palavra se contradizendo) nos casos OFF26-4 e F9. Calibragem aprovada pelo owner ANTES da
execução: emoji + palavra de status imediatamente adjacente, nada além. Mesma família das
ocorrências F1: a premissa/restrição do prompt é hipótese a validar contra o efeito real, não
ordem literal.

**Ocorrência (19/08/2026, MAN-SESSION-CLOSE-1908 — registrada, NÃO consolidada):** **3 colisões de namespace na MESMA leva** (OFF26-24/25→26/27 · UX21→22 · OPS1→2) — os prompts do planejador nomearam IDs sem conferir o Status Rápido. Regra candidata: **todo prompt REG pede ao executor confirmar o próximo ID livre contra a tabela completa; nunca assumir o ID do enunciado** (já era baseline implícita — precedente UX15→UX20; três ocorrências numa leva a promovem a explícita).

---

### MAN-METH-2 — Parecer pré-execução como fase do fluxo (F2 em caminho crítico)
🔲 **Registrado 14/08/2026 (MAN-METH-REG-PARECER)** — Prioridade **Média** — **registro apenas:
o `DEV_METHODOLOGY.md` NÃO foi editado nesta sessão** — decisão do owner de adotar a prática como
padrão, tomada sobre o resultado da sessão MAN-OFF26-25 do mesmo dia

**A prática, numa linha:** antes de executar um prompt de **F2**, o Code analisa o prompt **contra
o código real** e **para**, esperando as decisões do owner — em vez de implementar o enunciado à
risca e descobrir os problemas depois, dentro do diff.

**O que o parecer entrega** (forma exercida no caso de referência, a refinar na F2):
1. **Premissas refutadas, com evidência** — arquivo:linha, não impressão.
2. **Furos de desenho** — casos em que o enunciado, implementado como está, produz resultado
   errado (distinto de "premissa falsa": o enunciado pode partir de fato correto e ainda assim
   especificar um mecanismo furado).
3. **Réplicas que o escopo criaria** — o que o item duplicaria de algo já existente.
4. **Decisões em aberto**, com recomendação — o que o prompt deixou para a implementação decidir
   e que na verdade é do owner.
5. **Riscos de calendário** — o que muda por estar perto de uma data crítica.

⭐ **Caso de referência — MAN-OFF26-25 (14/08/2026), o gate mecânico do rollover.** O parecer
produziu, antes de uma linha de código:
- **Erro factual:** o enunciado falava em *"import FINAL (`is_final`)"* no `espn_import_log` — a
  coluna **não existe** ali; o campo é `status` (`'provisional'|'final'`), e `is_final` é de
  `ESPNValue`. Consequência prática: um grep pelo nome errado.
- ⭐ **Furo de CORREÇÃO (o achado que pagou a fase):** o predicado pedido — *"existe um import
  final da season alvo"* — daria **falso OK**. `set_espn_value` sobrescreve `espn_ref_value` em
  toda importação, então reimportar uma provisória **depois** da definitiva devolve o banco ao
  estado provisório enquanto a linha `final` antiga permanece no log. **Uma trava que mente é
  pior que trava nenhuma.** O conserto custou um `order_by` — e teria custado um incidente em
  produção se descoberto depois.
- **Réplica:** o escopo criaria a **3ª e 4ª cópias** da definição *"a tabela definitiva entrou"*,
  contra a convenção do repo ([[OFF26-16]], [[L3]], `keeper_exclusion`). O helper único que saiu
  daí fechou o [[UX19]] **de carona**.
- **4 decisões em aberto** devolvidas ao owner (aposentar × manter a flag manual — respondida com
  grep, inclusive no `fantasy_optimizer`, que **não** a consome; recusa dura × `force`; código de
  status; consequência operacional de o checkbox esquecido virar bloqueio duro).
- **Risco de calendário:** mudança no caminho crítico a 4 dias do evento, no **mesmo arquivo** que
  já brickou uma vez ([[OFF26-23]]-FIX, 10/08) — do que saiu a condição de push "smoke em
  navegador real".

**Escopo da F2 (o que falta decidir e escrever):**
- **Gatilho:** hoje é *"quando o owner solicitar"*. A F2 define os **critérios de recomendação** —
  a lista de partida é F2 em caminho crítico · mutação irreversível · itens que tocam
  `salary_engine`, schema ou contratos. ⚠️ Decidir se algum caso vira **automático** (o Code
  emite o parecer sem pedido) ou se a fase permanece **sempre sob pedido** — é decisão do owner,
  não da implementação.
- **Custo × benefício:** registrar que a fase **gasta uma rodada** e que isso é o preço; e o
  contrapeso — quando o parecer não se justifica (fix mecânico, item pequeno, escopo já medido
  por uma F1 recente).
- **Forma de saída:** as 5 seções acima viram roteiro fixo ou lista de verificação?
- **Transversalidade:** o `DEV_METHODOLOGY.md` serve **manager / optimizer / predictor** — a F2 o
  trata como tal (o caso de referência é do manager, a regra não é).

⚠️ **Não duplica o [[MAN-METH-REG]]** — a fronteira está registrada nos dois itens. Lá, a regra é
sobre o **entregável da F1** (a seção "REFUTAÇÃO DE PREMISSAS" que as diagnoses carregam); aqui, é
uma **fase que precede e bloqueia a execução**, e que cobre o caso em que **não existe F1**: o
OFF26-25 foi de registro (pela auditoria PREFLIGHT) direto a F2, e a regra do MAN-METH-REG não
teria disparado.

**Cross-refs:** [[MAN-METH-REG]] (a regra irmã, com as 2 ocorrências pré-execução que são
precedente deste item), [[OFF26-25]] (o caso de referência), [[UX19]] (fechou de carona por causa
do parecer), [[OFF26-23]] (o precedente de risco de calendário e a diretriz de poka-yoke que o
parecer invocou).

---

### PROC2 — Surfacear o hash deployado (`RENDER_GIT_COMMIT`) no `/admin`
🔲 **Registrado 23/06/2026** — **repriorizado Baixa → Média em 14/08/2026 (MAN-CLOSE-LOTE-14-08)**
— follow-up do [[PROC1]] (ressalva da F1) — **robustez além de disciplina**

**Motivação nova (14/08/2026) — a lacuna que a disciplina sozinha não fecha:** a sessão
**MAN-UX-BID0-F2** ([[UX18]]) **não conseguiu cumprir o [[PROC1]] por artefato servido**. O padrão
que vinha funcionando — baixar o arquivo público e conferir que ele é **byte-idêntico** ao do
commit (foi assim no [[L3]] e no [[UX16]], com o `style.css`) — **não estava disponível**: o diff
daquela sessão era só **Python + templates autenticados**, e **nenhum arquivo público mudou**.
Sem artefato para comparar, a confirmação do deploy degradou para **evidência circunstancial de
restart** (transição de resposta do serviço), que é indício, não prova.

⇒ **A prova por artefato servido é acidental, não estrutural:** ela só existe quando o diff, por
acaso, tocou um arquivo público. Este item torna a prova **direta e independente do conteúdo do
diff** — o commit vivo é lido do próprio app. É por isso que a prioridade subiu.

**Por quê:** o [[PROC1]] ancorou o gate de hash deployado como **regra de disciplina** no
`DEV_METHODOLOGY` (checklist de fim de sessão). A F1 do PROC1 registrou que **gate de
disciplina não é à prova de falha** — o bullet "✅ só em prod" já existia e mesmo assim o
[[E1]] falhou. Este item reduz a fricção que contribuiu para o miss do [[E4-a]] ("abrir o
painel do Render para conferir o hash live").

**Escopo (a refinar em F1/F2):** expor `RENDER_GIT_COMMIT` (env injetada pelo Render) em uma
superfície já existente — provável `/admin` (`routes/admin.py:13`, espelhando o padrão de
`last_sync`/`f8_snapshot`), ~3 linhas — para o owner conferir o hash live **dentro do app**,
sem o painel do Render. Comparação automática live×esperado (bloqueio/alerta) é variante mais
pesada, provavelmente desproporcional ao fluxo solo/trunk — decidir na F1.

**Restrições:** é **código** (não cabia no docs-only do PROC1). Não criar CI/hook nesta fatia
sem decisão explícita.

**Dependências:** complementa o [[PROC1]] (não o bloqueia — a regra de disciplina já vale).

---

### E4-d — Matching frouxo nas portas do /auction (single-entry + Excel)
🔲 **Registrado 11/06/2026 (achado AUD1 Lente 4); F1 diagnose read-only executada 16/06/2026
(MAN-E4-d-F1 — nada alterado, item segue 🔲)** — Prioridade **Baixa/Média** — família [[E4]]

**Registro original (AUD1):** (1) single-entry FA/rookie matcha player por nome exato sem resolver
sid; (2) upload Excel matcha Team por substring `%name%`. A F1 abaixo confirma, quantifica e estende.

#### F1 — Mapa de identidade das 4 portas do `/auction` (read-only)

Helper canônico `record_acquisition` (models.py:340) aceita `player` OU `player_name`+`sleeper_player_id`,
mas **o matching/resolução de identidade é do CHAMADOR** (o helper só escreve). As 4 portas resolvem
identidade ANTES de chamar o helper, e nenhuma passa `sleeper_player_id`:

| Porta | JOGADOR (como resolve) | TIME (como resolve) | Falha de jogador hoje | Falha de time hoje |
|---|---|---|---|---|
| **FA individual** (`register_fa_auction`, auction.py:49-52) | `Player.name.ilike(player_name)` exato-ci, escopado a `team_id`. Sem normalização (acento/sufixo), **sem sid** | `Team.query.filter_by(name=...)` **exato** (l.42) | miss → `player=None` → helper **cria órfão silencioso sem sid** (parece sucesso) | not found → **404 visível** |
| **Rookie individual** (`register_rookie`, auction.py:90-93) | idêntico à FA (exato-ci, team-scoped, sem sid) | `filter_by(name=...)` **exato** (l.84) | igual → **órfão silencioso** | **404 visível** |
| **Bulk** (`bulk_register`, auction.py:141-143; pós-F9) | idêntico (exato-ci, team-scoped, sem sid) | `filter_by(name=...)` **exato** (l.127) | igual → **órfão silencioso** | erro na lista (visível) |
| **Excel** (`upload_excel`, auction.py:217-219) | `find_player_by_name()` (player_lookup — normalizado, **melhor**), mas **sem sid** e **sem escopo de time** | `Team.name.ilike(f"%{team_name}%")` **SUBSTRING** (l.219) | miss → skip + erro visível (**não** cria) | substring casa **time errado em silêncio** |

**Régua canônica existente (referência, não alvo):** resolver `_resolve_entry_sid` (admin.py:520,
Brown-safe: nome+**nfl_team**→sid, ambíguo→None) + `_build_pool_index` (admin.py:500) + lookup
`find_player_by_sleeper_id` (player_lookup.py:53) + guard E4-b (import_csv.py:78-158: nome não casou →
resolve sid → acha Player canônico por sid → atualiza em vez de inserir órfão; cria com sid ou marca
`needs_review`). **`draft_import` já é sid-first** (find_player_by_sleeper_id + passa `sleeper_player_id`
ao helper) — é o **modelo bom** a espelhar.

**A lógica frouxa está replicada em mais de um lugar? — RESPOSTA EXPLÍCITA:**
- **Jogador por nome-sem-sid:** replicado nas **3 portas individuais** (FA/rookie/bulk, `Player.name.ilike`
  cru, idêntico) + Excel (variante melhor via `find_player_by_name`, ainda sem sid). **Tudo dentro de
  `auction.py`** — não vaza para outras rotas de escrita: o único outro chamador de `record_acquisition`
  (`draft_import`) já resolve por sid. `roster.py:332` (`Player.name.ilike('%q%')`) é **busca de UI**, não
  porta de aquisição — fora de escopo.
- **Time por substring `%...%`:** **isolado em 1 linha** — `auction.py:219` (Excel). Grep em todo o
  codebase: nenhuma outra rota usa substring de time (todas as demais usam `filter_by(name=)` exato ou
  `sleeper_owner_id`). **Não há replicação do bug de time.**

**Régua canônica aplicável às portas como está, ou exige adaptação? — EXIGE ADAPTAÇÃO:**
O resolver E4-a desambigua por **NFL team** (`entry['nfl_team']`). Mas os forms do `/auction`
(auction.html) enviam apenas `player_name` (texto livre) + `team_name` = time **fantasy** (select);
o bulk é `nome, time_fantasy, valor, espn`. **Nenhuma porta tem o NFL team nem sleeper_id no input.**
Consequência ao aplicar o resolver name-only:
- Nome **único** no pool Sleeper → `len(cands)==1` resolve o sid com segurança (caminho já existe).
- Nome **ambíguo** (classe Brown) → resolver retorna None (sem NFL team p/ desambiguar) → a porta
  **deve degradar para miss visível / escolha explícita**, nunca criar órfão ou chutar.
  → **Decisão de escopo p/ o owner (ver abaixo):** adicionar campo NFL team ao form, ou aceitar
  resolução name-only (único→sid; ambíguo→needs_review/visível).

**Comportamento de falha — hoje × desejável:**
- FA/rookie/bulk: jogador miss = **órfão silencioso sem sid** (pior caso; semeia a duplicata que um
  sync futuro re-duplica). Desejável: resolver sid → atualizar canônico (guard E4-b); senão criar com
  `needs_review=True` (some no review M2) — nunca órfão invisível.
- Excel: jogador miss já é seguro (skip visível); **time substring = atribuição errada silenciosa** →
  desejável trocar por match exato + miss visível (mesma régua das outras 3 portas).

**Parecer de escopo p/ F2 (sem implementação):**
1. **Time (Excel):** trocar `Team.name.ilike('%...%')` por match exato (`filter_by(name=)`), miss →
   skip+erro visível. Mudança de 1 linha + tratamento de miss; risco baixo, alto retorno. Candidato a
   fatia mínima isolável.
2. **Jogador (4 portas):** unificar a resolução numa única régua sid-first espelhando `draft_import`:
   tentar local → resolver nome(+nfl_team se disponível)→sid → `find_player_by_sleeper_id` → atualizar
   canônico; passar `sleeper_player_id` resolvido ao helper; órfão só como `needs_review`. Reusa
   `_resolve_entry_sid`/`_build_pool_index`/`find_player_by_sleeper_id`/guard E4-b — **sem duplicar** a
   régua. Custo do pool (~15MB) é lazy como no E4-b.

**Decisões de escopo EM ABERTO p/ o owner (antes da F2):**
- **(A) NFL team no form?** Adicionar campo `nfl_team` às telas/bulk do `/auction` (resolução Brown-safe
  completa) **ou** aceitar name-only (mais simples, ambíguos caem em needs_review)?
- **(B) Fatiar?** F2 = só o time do Excel (mínima, 1 linha) + um item separado p/ a unificação sid-first
  das 4 portas, **ou** tudo num F2 só?
- **(C) Prioridade vs. calendário:** a FA auction 2026 é o 1º uso real do `/auction` (ver [[F9]]) — o
  fix de identidade idealmente entra antes do registro em massa real. Owner decide se promove a
  prioridade.

**Decisões do owner pós-F1 (registradas):** resolução name-only com degradação p/ revisão (sem campo
NFL team novo); jogador + time corrigidos juntos; **prioridade elevada a Alta**.

#### F1b — Infra de aliases (time + jogador) (read-only, 16/06/2026)

Pergunta: que infraestrutura de alias já existe antes de a F2 escolher mecanismo. **Veredito central:
não existe NENHUMA infra de alias no sistema** (grep `alias|nickname|abbrev|apelido|Hollywood` em todo
`*.py` → só um comentário em import_csv.py:111 e a docstring do E4-b; zero mapa de dados). O "Brown-safe"
do E4-a resolve o risco de **casar demais** (homônimos reais desambiguados por NFL team), **não** o de
alias/apelido (casar de menos). São problemas distintos.

**TIME — representações existentes (models.py:79-118 + sync_sleeper.py:107-176):**
- `Team.name` (= `metadata.team_name` do Sleeper, ex "Cangaceiros da Colina"), `Team.display_name`
  (**hoje idêntico a `name`** — o sync seta os dois com o mesmo `team_name`; não é alias distinto),
  `Team.owner_name` (= `display_name` do Sleeper = **handle do manager**, ex "MellowBR"),
  `Team.sleeper_owner_id` / `sleeper_roster_id` (IDs estáveis).
- **Não há** campo de abreviação/cidade/apelido, nem mapa de alias. O exemplo "Houston Texans / Houston
  / Texans / HOU" **não tem fonte no sistema**. (`team_abbr` existe no pool de *jogadores* do Sleeper —
  é NFL team, irrelevante p/ time fantasy.)
- **Fonte confiável p/ derivar:** os IDs estáveis (`sleeper_owner_id`/`roster_id`) são a verdade, mas
  **não chegam no input free-text** do `/auction`. Aliases textuais reais já disponíveis p/ reusar:
  `name` + `owner_name` (2 handles distintos). Além disso, um mapa cidade/apelido/abreviação seria
  **dado NOVO curado pelo owner** (não derivável do Sleeper).
- **Nota de escopo:** FA/rookie individuais usam `<select>` (valor canônico exato — sem problema de
  alias). O alias só afeta as portas **free-text**: bulk (textarea) e Excel.

**JOGADOR — o resolver lida com apelidos? NÃO (evidência direta no pool):**
- Inspeção do cache real (`.sleeper_players_cache.json`, 11.578 players) no registro de Marquise Brown
  (sid 5848): campos de nome = só `full_name`='Marquise Brown', `first/last_name`, e `search_full_name`
  ='marquisebrown' (+ search_first/last). **"Hollywood" não aparece em campo nenhum.** O objeto Sleeper
  **não tem campo de apelido/nome alternativo.**
- Logo `_resolve_entry_sid`/`_norm_name` (que casam `_norm_name(input)` contra `full_name` do pool)
  **cobrem:** acento, sufixo (Jr/Sr/II–V), pontuação ('`.-), caixa, espaço. **NÃO cobrem:** apelido /
  nome alternativo (Hollywood↔Marquise) — porque a **fonte (Sleeper) não contém o apelido**.
- **Como o E4-b tratou o Brown:** NÃO resolveu o apelido. `cleanup_orphan_players` (admin.py:356)
  simplesmente **DELETOU** o órfão "Hollywood Brown" (id 279, sem sid/team/SalaryHistory/AuctionLog =
  sem valor). Foi limpeza pós-fato de órfão sem valor, **não** resolução de alias. Nenhum mecanismo
  hoje mapeia apelido→sid.

**Risco de casar demais (mitigação no parecer):**
- TIME: abreviação curta (ex "HOU", ou 1 palavra) colidindo entre times que compartilham palavra =
  **exatamente o bug de substring atual, só relocado**. Mitigar: casar `name`/`owner_name` por
  exato→normalizado primeiro; alias curto só se **único**; ambíguo → escolha explícita.
- JOGADOR: o resolver já retorna None em ambiguidade (≥2 cands sem NFL team único). Adicionar apelido
  por fuzzy **reduziria** a segurança (o E2 já viu falso-positivo Carnell Tate~Darnell Mooney @0.665) →
  apelido só por mapa curado, nunca fuzzy/substring.

**Parecer de mecanismo p/ F2 (sem implementação):**
- **TIME:** resolver input contra handles reais existentes — `name` + `owner_name`, exato→normalizado
  (reusa `_norm_name`), **sem substring**. Aliases que não batem com nenhum dos dois (ex "Houston" p/
  "Houston Texans") → **só** via mapa pequeno curado pelo owner `{team_id: [aliases]}` (dado novo) **ou**
  exigir o `name` canônico no bulk/Excel. Ambíguo/desconhecido → miss visível / escolha, nunca time
  errado silencioso.
- **JOGADOR:** manter o resolver Brown-safe (nome+nfl_team→sid; fallback nome-único) como espinha.
  Apelido **não está no Sleeper** → não há auto-resolução possível; o único caminho robusto é um mapa
  pequeno curado `apelido→sid` (ou apelido→nome canônico) p/ os poucos casos conhecidos (Hollywood→
  Marquise), aplicado como **pré-normalização ANTES** da resolução no pool. Ambíguo → needs_review.

**Decisões de mecanismo EM ABERTO p/ o owner (antes da F2):**
- **(D) Aliases de TIME:** só `name`+`owner_name` (mais simples; "Houston" p/ "Houston Texans" ainda
  cai em miss/escolha) **ou** introduzir mapa curado de alias de time?
- **(E) Apelidos de JOGADOR:** mapa curado pequeno apelido→sid (cobre Hollywood↔Marquise) **ou** aceitar
  que apelido vá p/ needs_review (sem auto-merge)?
- **(F) Fonte de verdade dos mapas (se adotados):** onde vivem (dict estático no código vs. tabela no
  DB) e quem mantém. Implica schema só se for tabela — fora do "sem mudar schema" se for dict.

---

### M19 — Validação de pesos do lottery existe só no client
🔲 **Registrado 11/06/2026** — achado AUD1 Lente 1 — Prioridade **Baixa**

**Evidência:** JS valida peso (inteiro ≥1 via floor, offseason.html:391-405, M15-FIX); o backend
`_normalize_weights` (offseason.py:39-43) só faz `{int(k): float(v)}` — aceita 0, negativo e float
— e `_draw_weighted_lottery` faz `int(weight)` (offseason.py:72): peso ≤0 ou <1 → time
**silenciosamente excluído do pool**. POST direto em `/api/offseason/run_lottery` bypassa o JS.
Mitigantes: `@admin_required` + audit M8 grava weights/pool (detectável a posteriori).
**Parecer:** item novo — espelhar a validação no server (rejeitar peso inválido com 400), mantendo a
fórmula de render no client (decisão M15-FIX preservada).

---

### M20 — Descomissionar write-side da flag single-user (`is_my_team` + constantes)
🔲 **Registrado 11/06/2026** — achado AUD1 Lente 3 — Prioridade **Baixa** — **BLOQUEADO: depende de
[[M17]], que segue ⚠️ aguardando smoke em prod (import ESPN real). Só destrava quando M17 marcar ✅.**

**Evidência:** consumidores user-facing migrados pelo M17 (verificado: roster.html sem flag;
league/team_detail derivam de `current_user`; fonte única `inject_user_team` app.py:115-121), mas o
ciclo de vida da flag segue inteiro: sync **escreve** `team.is_my_team` via `MY_OWNER_ID`
(sync_sleeper.py:161,170) e propaga em moves/trades (254, 275, 593); `record_acquisition` propaga
(models.py:368,380); `bulk_register` propaga (auction.py:145); colunas Team/Player + `to_dict`
(models.py:89,115,137,191); `check_team.py:6` consulta a flag; mapeamento de standings usa
`MY_OWNER_ID`/`MY_TEAM_NAME` (offseason.py:312-313). **Risco:** superfície futura consumir a flag
"viva e correta" por engano, reintroduzindo a classe M17. Fora do escopo original do M17 (F1 mapeou
só consumidores) → ID próprio. **Parecer:** item novo — após M17 ✅ em prod: remover escrita/propagação,
deprecar colunas (manter no schema por compat até migração), migrar check_team.py e o mapeamento de
standings.

---


### MAN-ESPN12 — Onde o fator ×1.2 do ESPN é aplicado (diagnose read-only)
🔲 **F1 registrada 10/06/2026** — MAN-ESPN12-F1 (**diagnose read-only; nada alterado**) —
nenhum item marcado resolvido. Veredito da suspeita central (réplica ×1.2 no client): **negativo**.

**Pergunta-mãe:** o fator ×1.2 (reg. 8.2.7, `floor(ESPN_raw×1.2)`) está replicado fora do backend
(JS/template), violando "single source per render mode"?

**ACHADOS (evidência concreta):**

1. **Onde o ×1.2 é aplicado (backend).** É a conversão de fronteira **raw→adjusted**, aplicada no
   **momento da escrita/entrada**, sempre em Python. **5 sítios** fazem a multiplicação:
   - `espn_pdf_parser.py:129` — `max(1.0, float(int(espn_raw*1.2)))` (import PDF; **com floor**).
   - `routes/admin.py:173` — `set_espn_value(..., espn_raw*1.2, raw=...)` (CSV bulk `/api/admin/espn_bulk`).
   - `routes/auction.py:46,88,136` — `espn_adjusted = espn_raw*1.2` (registro FA/rookie no `/auction`).
   - `routes/salary.py:46` — `espn_adj = espn_raw*1.2` (calculadora `/api/salary/calculate`).
   - `routes/salary.py:280,285,288` — `espn_raw*1.2` (`/api/espn_values/update`, store + log legado).
   O **floor** (adjusted→salário) é separado e **fonte única** em `salary_engine.year1_salary`,
   invocado pela porta canônica `record_acquisition`.

2. **Réplica em JS/template? → NÃO (achado central).** O grep de multiplicação real (`* 1.2` /
   `1.2 *`) retorna **9 hits, todos Python; 0 em template/JS** (não há `.js` separado — todo JS é
   inline nos templates; `static/` só tem CSS). Os `×1.2`/`x1.2` em templates são **texto de ajuda**
   (`auction.html:92`, `salary.html:66/72/78/84`, `admin.html:117`, `espn_import.html:92`) ou
   **rótulo de exibição** (`salary.html:112`: `"$<raw> × 1.2 = $<adjusted>"`, onde **ambos** os
   números vêm do servidor — `espn_adjusted` é computado em `salary.py:46` e a tabela de contrato em
   `full_contract_table`). **Nenhum cálculo no client.**

3. **Origem do valor exibido.** Sempre o valor **computado em Python e servido**. Telas que mostram
   ESPN exibem colunas/campos já gravados (`Player.espn_ref_value`, `espn_raw`/`espn_adjusted` do
   parser/store) ou o retorno da API — **nunca recalculam** a partir do raw. Invariante **preservada**.

4. **Dupla aplicação / omissão.** **Nenhuma dupla aplicação** numa mesma cadeia: cada caminho de
   escrita aplica ×1.2 **uma vez**; o confirm do PDF (`admin.py` → `_save_espn_value`) grava o
   `espn_adjusted` **já produzido pelo parser** (não re-multiplica); a engine **espera adjusted e não
   re-multiplica** (regressão guardada por `salary_engine_test.py:275` — bug histórico de "double
   ×1.2" → $39, hoje $35). **Sem omissão** no caminho de salário (floor via `year1_salary`).

**ACHADOS SECUNDÁRIOS (não são a violação suspeitada, mas reais):**
- **(a) ×1.2 duplicado entre 5 sítios Python** — é débito de **fonte única _no backend_** (constante
  mágica `1.2` + conversão raw→adjusted espalhada por parser + 4 rotas; não há helper único tipo
  `adjust_espn(raw)`). **Distinto** da invariante de render-mode (essa está OK) — é o mesmo espírito
  do [[F10]] aplicado dentro do Python. Risco baixo hoje, mas qualquer mudança no fator toca 5 lugares.
- **(b) Definição divergente de "adjusted" entre caminhos de escrita.** O parser PDF **floora**
  (`int(raw×1.2)` → 55) enquanto os outros 4 sítios gravam o **produto não-floorado** (`raw×1.2` →
  55.2). Mesmo raw → `espn_adjusted`/`espn_ref_value` gravado **55 vs 55.2**. O **salário é idêntico**
  (year1 floora de novo), mas a **valorização** (`0.5×`, `0.8×`) pode divergir **$1** em borda, e a
  **exibição** do adjusted difere. Inconsistência de definição do canônico.
- **(c) Rótulo "ESPN" mistura raw e adjusted na mesma tela.** No `cap_projector`, a coluna "ESPN Ref"
  mostra `espn_ref_value` = **adjusted** para rosterados (`cap_projector.html:158`) e, no board DP1,
  `espn_raw` = **raw** para rookies (`:262`) — **mesmo rótulo, bases diferentes**. Mais amplo:
  formulários de input e o board tratam "ESPN" como raw; telas de roster mostram adjusted. Divergência
  de **exibição** (não de cálculo).

**Nota de ocorrência — suspeita NOVA, de outra natureza (19/08/2026, fonte
MAN-WV1-VERIFY-PROD):** a sonda em `/data/dynasty.db` leu `espn_ref_value` da coorte do [[WV1]] e
achou os valores **EXATOS `1.0` e `2.0`** nos 28 jogadores resolvidos. ⚠️ **Isso tem cara de RAW,
não de ajustado:** o ajustado de raw $1 seria **1.2** — e **1.2 era exatamente o que o banco local
de 07/08 mostrava para os mesmos jogadores**. Não é a suspeita original deste item (réplica no
client, refutada); é a **fronteira de escrita** — quem grava, com que fator, em qual caminho.
**Âncora de verificação proposta ao owner** (10 segundos na próxima ida ao Shell): ler o
`espn_ref_value` de um jogador de valor conhecido (ex.: Mahomes, Breece Hall) — **se vier alto**, os
$1 da coorte são **genuínos** (defesas, kickers e peças de profundidade fora do Top 300) e a
suspeita morre; **se vier baixo/raw**, o item **sobe de prioridade**, porque afetaria a **folha
inteira**, não uma coorte. ⛔ **Não resolvido aqui** — pendência do owner; o item segue 🔲.

**JUSTIFICA F2?** A suspeita original (réplica no client) **não se confirma** → não há correção
urgente de invariante. Há **débito real** (a/b/c) que pode virar F2 **opcional, baixa prioridade**:
- Escopo mínimo: **centralizar a conversão** num helper único (ex.: `salary_engine.adjust_espn(raw)` —
  com decisão explícita floor× não-floor, fechando (a)+(b)) e **reponteirar os 5 sítios** para ele.
- Escopo opcional: **uniformizar o rótulo "ESPN"** (raw vs adjusted) nas telas (c) — decisão de UX.
Decisão aguarda o owner; **nada implementado nesta fase**.

---

### M1-FOLLOWUP — Auto-desativação do offseason mode pós-FA auction
🔲 **Pendente** — Prioridade **Média** (era Baixa; repriorizado 21/09/2026 — ver abaixo) — *stub estrutural criado pelo [[O5]] (13/08/2026): o item
sempre viveu só como row do Status Rápido; a seção existe para fechar o invariante "todo 🔲/⚠️ tem
seção detalhada" do auditor.*

**Problema:** com o FA auction concluído, o `offseason_mode` segue ligado até o admin desligar
manualmente — e o banner de cap estourado do [[M1]] (gated por offseason) persiste como ruído.
Avaliar auto-desativação ao concluir o passo 7 (ou lembrete na tela do admin).

**→ ABSORVIDO pelo [[OFF26-43]] (09/09/2026, MAN-OFF26-36-CLOSE):** a direção do owner criou lá
a ação explícita "encerrar intertemporada" que desliga a flag — este item **fecha por absorção**
quando o OFF26-43 fechar. Até lá, a medida provisória (UPDATE manual) está documentada na seção
de lá.

**Repriorização (21/09/2026, MAN-FLAGS-CICLO-REG-F1): Baixa → Média.** Com a réplica do
`dynasty.db` de produção pelo Optimizer, a flag deixa de ser só ruído de banner e passa a ser
**insumo de valoração externo**: a fase do Optimizer é decidida por `offseason_mode`. Média é o
nível do [[OFF26-43]], que absorve este item. ⚠️ **Correção de premissa (F1 do [[OFF26-44]]):** a
redação "até o admin desligar manualmente" supõe um interruptor que **não existe**. O único
caminho é o UPDATE no Render Shell. Classe completa: [[OFF26-44]].

---

### F8 — Reconstruir PlayerHistory a partir da Sleeper API
⚠️ **F8a concluído 22/04/2026; item segue ⚠️** — *stub estrutural criado pelo [[O5]] (13/08/2026)*.
O detalhe (F8a/F8-NOTES/F8-GAP, rollback via `F8PlayerBackup`) vive no `improvements_archive.md`
(seção F8) — anomalia histórica à regra "⚠️ nunca migra" do [[O3]]; mantido lá para não duplicar.

---

### OFF26-14 — Duas contagens de cap convivem (telas de roster excluíam salário de IR)
⚠️ **Ver estado na row do Status Rápido** — *stub estrutural criado pelo [[O5]] (13/08/2026)*.
O detalhe vive no `improvements_archive.md` (seção OFF26-14, movida em 04/08/2026 com o arco do
IR no cap — anomalia histórica à regra "⚠️ nunca migra" do [[O3]]; mantida lá para não duplicar).
A régua única do [[OFF26-16]] absorveu o grosso do item (`cap_regua_test.TestSemReplicaDeFolha`
guarda a não-regressão).

---

### IR-CLEANUP — Remover seletor manual de IR no roster
⚠️ **Executado 04/08/2026 — resta o fechamento formal** — *stub estrutural criado pelo [[O5]]
(13/08/2026)*. O detalhe vive no `improvements_archive.md` (seção IR-CLEANUP, movida com o arco
do IR de 04/08 — anomalia histórica à regra "⚠️ nunca migra" do [[O3]]; mantida lá para não
duplicar). O Sleeper é autoridade sobre `is_on_ir`; não há toggle na UI (ver CLAUDE.md).

---

### O6 — Split do backlog por campanha (arquivo próprio para OFF26-*)
🔲 **Registrado 13/08/2026 — F1 read-only CONCLUÍDA na mesma sessão (parecer abaixo); decisões do
owner ABSORVIDAS 13/08 (bloco de decisões no fim da seção) — gate: re-medição da família OFF26
pós-26/08** — MAN-O6-REG/MAN-O6-F1/MAN-O6-REFINE — Prioridade **Média** — **escopo Manager-only**

**Rota candidata (do prompt do owner — NÃO decidida; esta F1 existe para avaliá-la):** novo
`improvements_off26.md` recebe as seções OFF26-* verbatim, pertencimento pelo prefixo do ID sem
julgamento caso a caso; Status Rápido permanece ÚNICO e completo no ativo (namespace + dedupe),
com ponteiro para o arquivo de campanha; `tools/backlog_audit.py` passa a validar a união dos
dois arquivos; regra de migração ao archive inalterada (✅ migra do arquivo onde vive; ⚠️ nunca
migra); sunset natural: campanha encerrada → arquivo esvazia e é aposentado; OFF27 nasceria em
arquivo próprio (promoção transversal fora deste escopo).

#### F1 (MAN-O6-F1, 13/08/2026) — parecer read-only sobre o estado pós-`fa13270`

**1. Medição autoritativa** (working tree; comandos reproduzíveis via script da sessão):
- Ativo: **485.076 bytes (473,7 KB) / 5.967 linhas**.
- Família OFF26-*: **13 seções `###`, 236,3 KB = 49,9% do ativo** — 8🔲 / 5⚠️ / **zero ✅**
  (não há dívida de migração; o peso é todo de item aberto). Por seção: OFF26-4 67,4 ·
  OFF26-20 **61,6** (11,1 do item + **50,5 da narrativa F1B..CLOSE reancorada pelo [[O5]]**) ·
  OFF26-24 40,9 · OFF26-11 17,3 · OFF26-23 17,0 · OFF26-13 11,5 · OFF26-22 8,3 · OFF26-7 3,0 ·
  OFF26-19 2,4 · OFF26-12 2,3 · OFF26-8 2,3 · OFF26-21 1,7 · OFF26-14 (stub) 0,5.
- Fora de seção: bloco de contexto **`## Offseason 2026`** (registro + emenda de premissa) =
  **9,1 KB** que o split por prefixo de `###` **não captura**.
- Status Rápido: 24 rows OFF26 (11 ✅ já com detalhe no archive · 5 ⚠️ · 8 🔲).
- Projeção do split (seções + bloco de contexto): sairiam **245,5 KB**; restariam **228,2 KB**
  no ativo evergreen. Maiores seções remanescentes: M21 30,2 · O2 14,5 · DP1 12,3 · E4-d 11,3 ·
  F9 10,6 KB.

**2. Refutação de premissas (regra candidata [[MAN-METH-REG]] — baseline externa é hipótese):**
| Premissa (prompt/baseline) | Parecer | Medido |
|---|---|---|
| Ativo "~474 KB" | **Confirmada** | 473,7 KB |
| "Sem dívida O3 a quitar" | **Confirmada** | auditor exit 0 em `fa13270`; zero seções ✅ |
| "~12 seções OFF26, ~186 KB pré-O5" | **Confirmada** | fixture pré-O5: 12 seções, 185,3 KB |
| "mais ~45 KB de narrativa reancorada" | **Imprecisa** | 50,4–50,5 KB medidos |
| "Família ≈ metade do ativo" | **Confirmada** | 49,9% |
| "Prefixo particiona sem julgamento caso a caso" | **Falsa como partição limpa** | 3 classes de resíduo (item 3) |
| (implícita) "o Code lê o arquivo inteiro e a campanha polui essa leitura" | **Imprecisa** | a leitura do Code já é seletiva (Status Rápido como índice + Grep por seção — foi assim no O5); o custo real é de leitura HUMANA e de Project Knowledge |
| (implícita) "sem split a campanha continua pesando" | **Falsa no médio prazo** | ~**229,3 dos 236,3 KB (97%)** estão em seções com fechamento amarrado às datas 18–24/08 → sunset natural via regra O3 |

**3. Partição limpa? NÃO — casos-limite (listados, ZERO arbitrados):**
- **(a)** Bloco de contexto `## Offseason 2026` (9,1 KB): é da campanha mas não é seção `###`
  com ID — o critério "prefixo do ID" não o alcança; destino exigiria regra própria.
- **(b)** **5 seções não-OFF26 fisicamente DENTRO do bloco da campanha** (F9 10,6 · M21 30,2 ·
  O2 14,5 · L2 0,6 · C1 0,7 = 56,6 KB, linhas 3262–3972): mover as OFF26 verbatim as deixaria
  órfãs sob um header de campanha esvaziado — o split "sem julgamento" ainda exige reorganização
  física do que fica.
- **(c)** OFF26 de conteúdo evergreen (não expiram com a campanha): [[OFF26-12]] (interpretação
  de regulamento), [[OFF26-19]] (bug de renovação com IR), [[OFF26-21]] (limpeza de motor
  legado) — iriam para um arquivo com sunset previsto sendo itens sem data.
- **(d)** Não-OFF26 de conteúdo de campanha/anual: [[DP1]]/[[F14]] (board do rookie draft),
  [[E5]]/[[E4]] (import ESPN = passo 3 do offseason), fatia B do [[M21]] ("pós-intertemporada");
  e o stub [[OFF26-14]]/[[IR-CLEANUP]] divide o mesmo arco IR entre prefixos distintos.
- **(e)** O stub OFF26-14 (0,5 KB, aponta ao archive): prefixo manda para a campanha, conteúdo
  é ponteiro estrutural do [[O5]].

**4. Referências cruzadas e consumidores:**
- **303 links `[[...]]`** no ativo; **45** apontam a itens OFF26 a partir de FORA dos blocos da
  família e **21** saem de dentro dela para itens de fora → **66 refs virariam cross-file**. Os
  links são convenção de texto (nada quebra mecanicamente), mas Grep/navegação local degradam.
- **Consumidor mecânico: só o auditor** (`tools/backlog_audit.py`, default `improvements.md` —
  nenhum outro script lê o arquivo). Docstrings de `nfl_context.py` e `salary_engine_test.py`
  citam seções como ponteiro de spec (ambas de itens não-OFF26).
- **Ponteiro vivo já stale HOJE:** `runbook_cowork_liga_fantasma.md:377` remete à "seção do
  [[OFF26-10]] em improvements.md" — que migrou ao archive quando o item fechou ✅. A classe
  "ponteiro documental stale" já existe sob o O3 puro; o split a amplia, não a cria.
- **Project Knowledge:** hoje o ciclo de re-upload é `improvements.md` + archive + CLAUDE.md;
  o split adiciona um 4º arquivo recorrente (e handoffs/prompts padrão citam `improvements.md`
  como endereço das seções).

**5. Impacto no auditor (dimensionado, não implementado):** aceitar conjunto de arquivos
(descoberta automática de `improvements_off26.md` se existir); parse de seções sobre a união;
V3/V4 resolvem contra a união; **invariante novo necessário: V7 — mesmo ID com seção em mais de
um arquivo**; opcional (decisão de produto): V8 — pertencimento por prefixo (seção OFF26-* fora
do arquivo de campanha e vice-versa). Rows continuam só no ativo. Ordem de ~30–50 linhas, zero
dependências novas — é o 2º retrofit do contrato do auditor em uma semana de vida.

**6. Timing:** executar AGORA colide com a semana mais crítica do ano (rollover 18/08 · cortes
20/08 · urna + população do board 22/08 · leilão 24/08): as sessões dessas datas são justamente
as que leem as seções OFF26, e o split muda o endereço do insumo delas + o Project Knowledge no
meio da janela — benefício imediato nulo (fora da campanha não há sessão prevista antes de
24/08). **Após 24–26/08** o sunset natural terá levado a maior parte da família ao archive pela
regra O3 vigente, e o split (se ainda fizer sentido) moveria uma fração dos bytes, fora de
qualquer janela crítica.

**7. Alternativas à rota proposta:**
- **A. Não fazer nada + sunset natural (custo zero):** ~229,3 KB dos 236,3 têm fechamento
  previsto na própria campanha; resíduo projetado sem data = **~7 KB** de seções (OFF26-12/19/21
  + stub) + 9,1 KB do bloco de contexto. Mesmo fechamento PARCIAL (só OFF26-4 + OFF26-24 +
  OFF26-20) já remove 169,9 KB (72% da família). Ressalva honesta: previsto ≠ garantido — ⚠️
  pendente de smoke pode se arrastar; por isso a re-medição pós-26/08, não a fé.
- **B. Instrução de leitura seletiva no CLAUDE.md** (1 parágrafo: "Status Rápido é o índice;
  fora da campanha, não ler seções OFF26"): ataca o incômodo de leitura do Code sem mover um
  byte — mas só resolve se o incômodo for do Code, não da leitura humana (questão Q5).
- **C. O split proposto:** mecânica provada (O3/O5, moves verbatim com verificação por máquina),
  porém com os resíduos do item 3, 66 refs cross-file, 4º arquivo no Project Knowledge e
  retrofit do auditor — partes móveis pagas para aliviar um peso que o calendário já está
  prestes a aliviar de graça.
- **D. Padrão só para o FUTURO:** OFF27 nasce em arquivo de campanha próprio (auditor ganha o
  suporte a união quando o arquivo nascer), e OFF26 termina a vida onde está — dá o benefício
  permanente sem retrofit na semana crítica.

**Recomendação (o parecer recomenda; NÃO decide): não executar o split agora.** Re-medir a
família pós-26/08 (fechamento + sync final da campanha) com o mesmo script; se o resíduo OFF26
ainda incomodar, executar aí — com uma fração dos bytes e fora da janela. Se o objetivo
dominante for o padrão de campanhas futuras, a alternativa D entrega isso sem mover OFF26.

**8. Questões em aberto para o owner (o parecer não arbitra):**
1. **Sequência:** aguardar o sunset e re-medir pós-26/08 antes de decidir (recomendado), ou
   valorar a leitura limpa JÁ na semana da campanha a ponto de pagar o risco de timing?
2. **Se split: destino dos casos-limite** — bloco de contexto `## Offseason 2026`, as 5 seções
   não-OFF26 encravadas, os OFF26 evergreen (12/19/21) e o stub OFF26-14: prefixo cego ou
   arbitragem caso a caso (contradizendo a premissa da rota)?
3. **Project Knowledge:** um 4º arquivo recorrente no ciclo de re-upload é aceitável?
4. **OFF27:** nasce em arquivo próprio independentemente do retrofit de OFF26 (alternativa D)?
5. **Natureza do incômodo:** leitura humana do arquivo ou leitura do Code? (Se for só o Code, a
   alternativa B — instrução de leitura seletiva — basta e custa um parágrafo.)

#### Decisões do owner (13/08/2026 — MAN-O6-REFINE; respondem as 5 questões do parecer)

- **(a) Split NÃO será executado agora.** A **re-medição da família OFF26 pós-26/08** decide se
  ele ainda se justifica — **mesmo instrumento da F1, persistido em `tools/off26_measure.py`**
  (comparabilidade exige o mesmo script, não uma reimplementação) — expectativa: sunset de
  ~229 KB via os fechamentos de 18–24/08. **Este é o gate do item; O6 segue 🔲 até lá.**
- **(b) Alternativa B aceita e implementada na mesma sessão:** orientação de leitura seletiva do
  backlog no `CLAUDE.md` (Status Rápido como índice; seções OFF26-* não se carregam fora da
  campanha; verificação estrutural é do `backlog_audit.py`, custo zero de contexto).
- **(c) Alternativa D aceita como decisão:** OFF27 nasce em **arquivo de campanha próprio**;
  execução na **primeira sessão pós-campanha 2026**, junto com o retrofit do auditor para
  múltiplos arquivos (invariante V7) — fora de janela crítica.

#### ⚠️ PENDÊNCIA DE RETROFIT — cobrada pela primeira vez em 09/09/2026 (MAN-SEA26-REG)

A decisão (c) chegou ao primeiro teste real **antes do previsto**: a campanha **[[SEA26]]**
(temporada 2026) nasceu em 09/09 e deveria, pela decisão D, morar em arquivo próprio. **Não pôde
— e a razão foi MEDIDA, não suposta:** o retrofit do auditor (V7 + descoberta de múltiplos
arquivos) **não existe**, e sem ele a **V4** derruba o gate — fixture temporária com a row no
ativo e a seção fora produziu `V4 ... row SEA26-1 do Status Rápido (🔲) sem seção detalhada no
ativo`, **exit 1**. Seriam 5 violações, uma por item.

**Consequência registrada:** a SEA26 ficou **no ativo**, sob um bloco `##` próprio e com prefixo
único — de propósito, para que o split, quando o retrofit existir, seja **mecânico** (move-se o
bloco inteiro; nenhum dos 5 resíduos que a F1 mediu na família OFF26 se aplica a ela).

⭐ **O que isto muda no gate deste item:** a decisão (a) amarrava o O6 à re-medição da família
OFF26 pós-26/08. Agora há um **segundo motivo, independente**, para o retrofit — uma campanha
nova já esbarrou nele. ⛔ Segue **não arbitrado** se o retrofit vem antes, junto ou depois do
split do OFF26: é decisão do owner.
- **(d) Motivação registrada:** o incômodo é **consumo silencioso de tokens pelo Code**, não
  navegação humana (resposta à Q5 — é o que seleciona a B como resposta imediata e esvazia a
  urgência do split).

**Observação da varredura de ponteiros (mesma sessão):** a classe "referência a seção de backlog
por arquivo" teve **1 única ocorrência viva** nos runbooks (`runbook_cowork_liga_fantasma.md:377`,
corrigida — referência por ID + nota de que ✅ vive no archive); classe **não recorrente** → a
regra candidata "runbooks referenciam por ID, não por arquivo" não foi registrada (critério do
prompt: só se recorrente).

---

## Offseason 2026 — pacote OFF26 (cuts selados + liga fantasma)
🔲 **Registrado 05/06/2026** — MAN-OFF26-REG (registro apenas; nenhuma implementação)

> **Emenda de premissa (02/08/2026 — MAN-OFF26-10-11-REG):** o parágrafo de contexto abaixo é
> o registro **da época** e carrega uma premissa **factualmente errada** — a de que o rookie
> draft também roda em liga fantasma. O texto original fica **preservado verbatim** (precedente
> de correção de premissa do [[DP1]], que manteve a frase e anexou a correção); a correção está
> no bloco **EMENDA** logo após o parágrafo. Único ajuste no texto histórico: o título da seção,
> que passou de "ligas fantasmas" para "liga fantasma" (ver consequência na emenda).

**Contexto do pacote (sessão com o comissário, 05/06/2026):** o formato da liga
(keeper + dynasty + salary cap) não cabe nativamente no Sleeper e a API do Sleeper
é **read-only** — não há como escrever salários/configuração via API. Decisão: o
Sleeper mantém o que faz bem (salas de lance ao vivo, via **ligas fantasmas** —
rookie draft em draft linear e FA Auction em draft auction), e o **Manager** assume
todo o ciclo de decisão e registro (declaração selada de keepers/cuts, keeper sheet,
auditoria da config da liga fantasma, import dos resultados dos drafts). A
transcrição da keeper sheet para o Sleeper é feita via **Cowork + Claude in Chrome**
(procedimento operacional supervisionado, fora do código do Manager).

**EMENDA — o rookie draft NÃO roda em liga fantasma (02/08/2026, MAN-OFF26-10-11-REG).**
A frase acima ("**ligas fantasmas** — rookie draft em draft linear e FA Auction em draft
auction") é falsa na metade do **rookie draft**, e essa metade **nunca foi justificada item a
item** — entrou por arrasto, colada no motivo real da FA auction. Evidência:
- o importador [[OFF26-3]] foi validado contra o **rookie draft real de 2025**, lido da **chain
  de ligas da liga real** — não de sala separada;
- todo o arco [[S2]]/[[S3]], fechado em 02/08/2026, trata do **board de R1 2026 da liga real**:
  a permutação administrativa de picks, o espelhamento do board e a tela prescritiva pendente
  ([[S5]]) **só fazem sentido ali**.

O motivo pelo qual a **FA auction** exige sala separada é **outro** e **permanece válido**: a
liga real é **dynasty com rosters cheios**, e o auction pressupõe **rosters vazios sendo
preenchidos por lance**, com o cap individual **emergindo** do budget global do auction
consumido pelos keepers designados no board (achado do [[OFF26-6]]).

→ **Consequência a propagar: existe UMA liga fantasma permanente — a da FA auction —, não
duas.** O rookie draft roda na **liga real**. Ajustados por esta emenda: o título desta seção
e a descrição do [[OFF26-7]]. **Ocorrências deixadas intactas de propósito** (registro
histórico / restrição do prompt de registro): a linha do [[OFF26-3]] no Status Rápido e sua
seção no `improvements_archive.md`, ambas rotulando o item como "importador de drafts de liga
fantasma" — o rótulo é artefato de nomeação do item fechado, não premissa viva.

**Dependências do pacote:** OFF26-1 → OFF26-2 → OFF26-4; OFF26-3 independente e
paralelizável; OFF26-5 é documentação (depende conceitualmente de 2 e 4).
**Gaps de intertemporada (REG 02/08/2026):** **OFF26-10** (late drop pós-lock) depende de
**OFF26-1** (é o snapshot que ele altera) e **afeta OFF26-2 e OFF26-4** (sheet e auditoria
derivam do snapshot); **OFF26-11** (keeper × arremate no importador) depende de **OFF26-3**
(✅, é a porta que ingere) e do **mesmo probe empírico que o OFF26-4 aguarda** (o que a API do
Sleeper expõe sobre designações de keeper). **Ambos entram como etapas do OFF26-7.**
**Liga fantasma CRIADA (02/08/2026) — identificadores registrados, board zerado
(MAN-OFF26-IDS-REG):** **Dynasty SB FA Auction** — permanente, Redraft, 12 times, draft
**Auction**, budget **$200**, **22 rodadas**, roster espelhando a real (**3 WR**).

| campo | valor | estabilidade |
|---|---|---|
| **`league_id`** | `1389725099556372481` | **estável** |
| **`draft_id`** (atual) | `1389755381567213568` | ⚠️ **MUDA A CADA RESET** |
| ~~`draft_id` (anterior)~~ | ~~`1389725100684611584`~~ | ☠️ **MORTO** — a URL trava em LOADING |

> ⚠️ **O `draft_id` NÃO é estável (achado MAN-OFF26-RUNBOOK-REG-PT2, 02/08/2026).** O **RESET DRAFT
> gerou um draft novo, com id novo** — o valor registrado poucas horas antes pelo
> `MAN-OFF26-IDS-REG` **morreu no mesmo dia**. E a morte é **silenciosa**: a URL antiga **trava
> indefinidamente em LOADING**, não dá erro. **Persistir `draft_id` é armadilha.** O que se guarda
> é o **`league_id`**; o `draft_id` se **deriva** dele a cada uso. Presumivelmente muda também na
> virada de season. Detalhe e incidência sobre a decisão 1 na seção do [[OFF26-4]].

**Os dois são distintos e NÃO deriváveis um do outro por inspeção** — o draft board vive sob id
próprio, a página da liga sob outro (confirmado empiricamente ao ler as duas URLs). Coerente com o
precedente do `draft_import.py`, que recebe o **`draft_id`** e **deriva** o `league_id` do objeto
do draft. **Registrados aqui como DADO, deliberadamente não persistidos** em constante, `AppConfig`
ou coluna: a parametrização do league/draft id é **decisão de produto ainda em aberto** no
[[OFF26-4]] (§1 da sua F1) e não deve ser antecipada por um registro.

**Estado do board (02/08/2026, após a 2ª execução do Cowork):** **populado com dados de teste** —
**Team 3 ($148, 10 keepers)**, **Team 4 ($95, 8)**, **Team 5 ($60, 6)**, totais conferindo. Team 1
e Team 2 foram limpos pelo reset. **Novo RESET DRAFT pendente antes do uso real** — e ele **gerará
novo `draft_id` outra vez**.

**Estado dos owners (03/08/2026):** **convites disparados**, mas os times **ainda são
placeholders** — **`owner_id` nulo**. Consequência registrada na spec do [[OFF26-4]] (**D6**):
enquanto for assim, **a ponte de owner não tem como casar coluna e time**, e a **F2 do OFF26-4 não
pode ser validada contra board de placeholders**.

Achados do experimento manual na sala (feito **antes** do 1º reset): refutação do §5 da F1 do
**OFF26-4**, teto de lance do **OFF26-10** e o indício `is_keeper:false` do **OFF26-11**. Método
de população em 2026: **Cowork** (decisão vigente) — ver [[OFF26-5]].

> ✅ **Janela aberta para os probes pendentes.** O board **está populado agora**, então serve de
> **alvo** ao probe pré-draft do [[OFF26-4]] e à verificação de designações — **desde que
> executados ANTES do próximo reset**. A confirmação **pós-draft** do `is_keeper:false`
> ([[OFF26-11]]) continua exigindo **rodar um draft de teste**.
**Validação operacional (REG 16/06/2026):** OFF26-6 (PoC do Cowork montando a liga) roda
**cedo e isolado** (mecânica pura com dados fake) e é **gate** de OFF26-5/FA auction real;
OFF26-6 é **subconjunto** de OFF26-7 (dry run E2E), que ensaia a cadeia inteira e depende
de OFF26-1/2/4 existirem. OFF26-8 (Cowork aplica os cortes do OFF26-1 no roster real) é
**irmão** de OFF26-6 e também **subconjunto** de OFF26-7 (etapa "aplicar cortes no Sleeper").
**Prioridades abaixo são triagem inicial — o comissário re-prioriza.**
**Próximos candidatos naturais de F1 (sessões separadas):** OFF26-1 e OFF26-3.

#### 📸 Prontidão da intertemporada 2026 — fotografia de 07/08 (MAN-OFF26-10-SMOKE)

**O código da intertemporada está COMPLETO. O que resta é operação.** Os itens do caminho
crítico estão ✅ e smokados em produção; nenhum deles espera desenvolvimento.

| Data | O quê | Onde | Estado |
|---|---|---|---|
| **17/08** | **Rookie draft** (roda na liga REAL) | Sleeper + importador [[OFF26-3]] | ✅ pronto |
| véspera | **Consulta 5/32** aos owners | fora do Manager | operação |
| **18/08** | **ESPN definitiva** + **Season Rollover** | `/offseason` passos 3 e 4 | ✅ pronto — **e é gate da urna** (o agendamento é recusado com `rollover_done` pendente) |
| **20/08** | **Cortes no Sleeper** → **sync** → **keeper sheet PROVISÓRIA** | Sleeper + `/cuts/keeper_sheet` | ✅ [[OFF26-2]] |
| **20→22/08** | **Urna aberta** (um bilhete por time) | `/late_drop` | ✅ [[OFF26-10]] |
| **22/08** | **Revelação** → **execução MANUAL no Sleeper** → **sync final** → **sheet DEFINITIVA** | `/late_drop` + Sleeper + sheet | ✅ — a janela de execução manual está no runbook |
| **22–24/08** | **Cowork transcreve** + **auditoria como GATE** do leilão | [[OFF26-5]] + `/admin/keeper_audit` | ✅ [[OFF26-4]] |
| **24/08** | **FA auction** | liga fantasma | ✅ importador [[OFF26-3]] / [[OFF26-11]] 🔲 na ingestão |

**As duas travas de sequência que agora são código, não instrução:** rollover ⇄ urna (bloqueio
mútuo, MAN-OFF26-10-AJUSTES) e **board 100% populado antes de 24/08** (a auditoria do [[OFF26-4]]
é gate — abrir o leilão com time não populado **expõe os keepers dele**).

**O que continua sendo risco de OPERAÇÃO, não de software:** owner que não executa o drop revelado
(a auditoria acusa — é a rede), sync esquecido antes de transcrever (a sheet mostra o carimbo e o
selo PROVISÓRIA), e a ingestão do leilão misturando keeper com arremate ([[OFF26-11]] 🔲, decidido
mas não implementado).

---

### OFF26-4 — Auditoria de keepers pré-leilão
⚠️ **Parcial** — Prioridade **Média**

**Descrição:** após a transcrição via Cowork, compara a keeper sheet (OFF26-2) com a
configuração **real** da liga fantasma lida via API read-only, reportando diffs
(keeper ausente, salário divergente, time errado) **antes** do início do leilão.

**Motivação:** a transcrição manual é o ponto de falha; a auditoria pega divergências
antes que o leilão comece sobre uma configuração errada.

**Escopo resumido:** ler config da liga fantasma via API read-only; diff contra a
keeper sheet; relatório de divergências como gate pré-leilão.

**Dependências:** depende de **OFF26-1** e **OFF26-2**.


#### Spec final — decisões de produto arbitradas (MAN-OFF26-4-REFINE, 03/08/2026)

Decisões do owner pós-F1, **sincronizadas com a evidência empírica de 02/08** (liga fantasma real).
**Esta spec é a verdade do item.** A F2 lê esta camada; a **F1** e a **ATUALIZAÇÃO EMPÍRICA**
continuam válidas **abaixo, como terreno** — não foram alteradas.

**Natureza do item — gate que roda MAIS DE UMA VEZ.** A auditoria é gate **pré-leilão**: roda
depois da transcrição do board pelo Cowork e antes de abrir o FA auction em **24/08**. Na prática
**roda 3× ou mais** numa janela apertada: após a **1ª leva de população (20/08)**, após o **remendo
do late drop (22/08)** e possivelmente **uma vez final** antes da abertura. Essa repetição sob
prazo é o que decide o **D1**.

> ⛔ **REQUALIFICAÇÃO DA NATUREZA (MAN-OFF26-4-REFINE-PT2, 03/08/2026): isto não é conferência de
> cap — é GATE DE INTEGRIDADE DO LEILÃO.** Ver o bloco **"ACHADO — keeper fora do board é jogador
> leiloável"**, logo abaixo desta spec. Um keeper ausente do board **não é divergência de
> transcrição**: é **um jogador com contrato vigente prestes a ser arrematado por outro time, ao
> vivo, sem forma limpa de desfazer**. Isso reclassifica a severidade da classe correspondente do
> **D5** e transforma a **população completa do board em pré-condição de abertura**, não em
> preparativo.

- **D1 — Parametrização: `AppConfig` para o `league_id`; `draft_id` DERIVADO.** *(arbitrada)*
  O identificador da liga fantasma mora em **`AppConfig`**, configurável pelo admin. **Descartadas:**
  **coluna em `Team`** (é atributo **de liga**, não de time) e **parâmetro por chamada** (molde
  [[OFF26-3]]) — esta última **por motivo operacional**: a auditoria roda **várias vezes numa janela
  de 48 h**, e recolar o id a cada execução é **oportunidade recorrente de colar o errado sob
  pressão de prazo**.
  - ⛔ **Restrição NÃO-NEGOCIÁVEL (evidência de 02/08): persiste-se APENAS o `league_id`.** O
    **`draft_id` muda a cada RESET DRAFT** — o valor registrado em 02/08 **morreu no mesmo dia** —
    e deve ser **derivado do `league_id` a cada uso**. **Nenhuma forma de persistência do
    `draft_id`** (constante, `AppConfig`, coluna, cache).
  - ⚠️ **Requisito de robustez decorrente do modo de falha:** a URL de um draft morto **trava em
    LOADING em vez de dar erro** — a falha é **indistinguível de lentidão**. A derivação precisa de
    **timeout explícito e mensagem própria**; **não pode ficar pendurada**. (Numa janela de 48 h,
    uma auditoria que pendura é pior que uma que falha.)
  - 🔲 **Pendência de terreno que a F2 HERDA:** o caminho **`league_id → draft_id`** existe no
    código (`/league/{lid}/drafts`, `sync_sleeper.py:762`) mas **NUNCA foi exercitado contra a
    fantasma** — e o precedente do `draft_import.py` é a derivação **inversa**. **Confirmar antes
    de construir sobre ele.**

  > **🔧 CORREÇÃO DE PREMISSA (MAN-OFF26-4-REFINE-PT2, 03/08/2026) — os dois sub-bullets acima
  > ficam preservados como registro do que se acreditava, e são corrigidos aqui:**
  >
  > **(1) A "falha silenciosa" NÃO existe pela porta da auditoria.** O probe mediu: um draft morto
  > responde **404 com corpo nulo em ~0,2 s**. **O travamento em LOADING é comportamento do app
  > WEB**, não da API. → O **timeout explícito é rebaixado de MITIGAÇÃO DE RISCO a BOA PRÁTICA** —
  > o modo de falha que o justificava **não existe nesta porta** (e o `_get` do projeto já traz
  > `timeout=15`).
  > **(2) A pendência de terreno está FECHADA:** a derivação **funciona**, e por caminho **mais
  > barato que o previsto** — **o `draft_id` vem no próprio objeto da liga** (`GET /league/{lid}`),
  > em **uma** requisição, sem precisar de `/drafts`.
  >
  > **O ESSENCIAL DO D1 PERMANECE INTACTO: `draft_id` NÃO é persistido.** A correção enfraquece o
  > *requisito acessório*, não a *restrição*.

- **D2 — Base de comparação de budget: `usable_draft_budget`.** *(**resolvida por evidência**, não
  arbitrada)* O **§5 da F1** afirmava que a reserva de **$1 por vaga** era regra interna do Manager,
  inexistente no Sleeper, e concluía pelo **`raw_budget`**. **Refutado por experimento:** o Sleeper
  aplica **a mesma reserva**, fórmula `teto = 200 − gasto − (vagas_restantes − 1)`, **confirmada nos
  dois sentidos**. A base correta é **`usable_draft_budget`** — o número que a **keeper sheet já
  entrega**. (Detalhe do experimento na ATUALIZAÇÃO EMPÍRICA, abaixo.)
  - ⚠️ **Ressalva que a F2 CARREGA — aritmética, não experimento:** o Sleeper reserva sobre as **22
    rodadas configuradas na sala**; a regra **8.3.4** conta slots pelo **regulamento**. **Se as
    contagens divergirem, os limites não coincidem apesar da fórmula idêntica.** **Conferência
    ainda NÃO FEITA** — não depende de novo acesso à plataforma, depende de conferir o regulamento
    contra a config da sala.
  - **📐 Estado da ressalva após o probe (03/08) — METADE FECHADA:**
    - ✅ **Lado da SALA: medido, são 22 slots** — `roster_positions` = `QB, RB, RB, WR, WR, WR, TE,
      FLEX, K, DEF` **+ 12 `BN`**. Não é mais suposição.
    - 🔲 **Lado do REGULAMENTO (8.3.4): SEGUE PENDENTE.**
    - ⚠️ **E agora com um caso CONCRETO, não hipotético:** a **liga real tem slot de IR** (máx. 2)
      e **a fantasma não tem nenhum** — ver o bloco **"Divergência de config real × fantasma (IR)"**
      abaixo. A divergência de contagem entre os dois lados **deixou de ser hipótese**.
    - **Aritmética adicional a conferir (mesma natureza, não é experimento):** a fantasma comporta
      **22 keepers por time**. **Confirmar que nenhum time da liga real pode exceder 22 keepers
      após os cortes.** Improvável dado o cap, **mas não verificado**.

  > **✅ PENDÊNCIA FECHADA (MAN-OFF26-4-LABELS, 03/08/2026) — decisão do D2 INTACTA, só o terreno
  > mudou de status.** A conferência foi feita contra o regulamento: **8.3.4 conta 22**, a sala
  > conta **22**, o Manager conta **22** — **as três coincidem**, e a fórmula da reserva é a mesma.
  > **A ressalva não se concretizou.** Restam duas coisas, ambas registradas em detalhe na seção da
  > F2 (bloco "D2 — CONFERÊNCIA ARITMÉTICA FEITA"): uma **diferença residual de até $2** para times
  > com IR (o regulamento tira o IR dos 22, Manager e Sleeper o mantêm dentro — mas **os dois lados
  > que a auditoria compara concordam entre si**, então **não há falso positivo**), e a
  > **ambiguidade da 8.3.4 devolvida ao owner**. **A aritmética adicional foi respondida: SIM, um
  > time pode exceder** — 24 legais (22+2 IR) contra 22 designações, e **há um time em 24 hoje**.

- **D3 — `sleeper_player_id` na ponte de jogador: DELEGADA à F2, com critério.** *(delegada com
  critério)* A keeper sheet **não expõe** `sleeper_player_id` (§3 da F1). A escolha entre
  **incluí-lo no payload** ou **re-consultar no Manager** fica com a F2, sob critério do owner:
  **preferir o caminho que NÃO TOQUE o [[OFF26-2]]**, que segue **⚠️ aguardando smoke de produção**.
  **Empate em robustez → vence quem não mexe em item pendente de validação.**
  - **Invariante que nenhuma das duas alternativas pode violar:** resolução de identidade **só por
    `sleeper_id`**, **nunca por nome** — precedente do incidente **"Brown"**.

- **D4 — Escopo do relatório: os 12 times de uma vez.** *(arbitrada)* A auditoria é gate da **sala
  inteira**, **não** consulta por time; o relatório cobre **os 12 numa execução**.
  - **Times ainda NÃO POPULADOS** (bloqueados pelo teto de budget, [[OFF26-10]]) aparecem como
    **ESTADO PRÓPRIO**, **distinto de "keeper ausente"**. **Não populado por regra não é divergência
    de transcrição** — confundir os dois produziria alarme falso justamente no cenário que o
    calendário torna **esperado** (times acima do cap aguardando o late drop de 22/08).

- **D5 — Classes de divergência a reportar.** *(arbitrada)*
  1. keeper **presente na sheet e ausente do board**;
  2. **salário divergente**;
  3. keeper **alocado ao time errado**;
  4. jogador **no board que não consta da sheet**;
  5. *(estado separado, não divergência)* **time não populado**.
  - A **severidade** de cada classe fica com a **F2**.

  > **🔧 AJUSTE DO D5 (MAN-OFF26-4-REFINE-PT2, 03/08/2026) — duas mudanças:**
  >
  > **(1) A classe "slot errado" NÃO EXISTE — e não precisa existir.** O probe mediu que
  > **`pick_no` e `round` não indicam vaga de roster** (as designações ocupam picks sequenciais na
  > **ordem de criação**). **Alocação de vaga não é auditável** — e **não faz falta**: a atribuição
  > é **automática por posição**, então não há erro de vaga a cometer. As 4 classes acima **já não
  > incluíam** essa classe; o registro é para que a F2 **não tente inventá-la**.
  >
  > **(2) A classe 1 deixa de ser divergência comum — é a mais grave da lista.** Pelo achado
  > "keeper fora do board é jogador leiloável" (bloco abaixo), **keeper ausente do board = jogador
  > com contrato vigente exposto ao leilão**. **A severidade da classe 1 não é decisão livre da
  > F2:** ela é **bloqueante de abertura**. A F2 decide a severidade **relativa das outras**, não a
  > desta.

- **D6 — Ponte de owner: `sleeper_owner_id`, com helper compartilhado.** *(arbitrada)* Casamento
  **só** por **`Team.sleeper_owner_id`** — **`Team.name` é mutado pelo sync** e **não serve de
  chave** (§4 da F1). **Reaproveitar** o helper de ponte de owner já existente
  (`_team_by_roster`, `draft_import.py:43`) em vez de recriar; **se a extração para local
  compartilhado for necessária, ela é da F2**.
  - ⛔ **Terreno NÃO VERIFICADO — restrição de validação:** a ponte **nunca foi exercitada com
    owners reais na fantasma**. Os **convites foram disparados em 03/08** e os times **ainda são
    placeholders**, cujo **`owner_id` é nulo**. Enquanto for assim, **a auditoria não tem como casar
    coluna e time**. → **A F2 NÃO PODE SER VALIDADA CONTRA BOARD DE PLACEHOLDERS.**

  > **🔧 AJUSTE DO D6 (MAN-OFF26-4-REFINE-PT2, 03/08/2026) — a restrição acima era ampla demais.**
  > O probe confirmou o fato (**`owner_id` nulo em 11 de 12**), mas **deslocou a consequência**: as
  > designações **já vêm chaveadas por `roster_id`**, então **casar designação e coluna NÃO exige
  > owner**. O `owner_id` é necessário **apenas** para a costura `roster_id` ↔ **time do Manager**.
  >
  > **Substituir "não validável contra placeholders" por esta distinção:**
  > - ✅ **CONSTRUÇÃO e validação parcial: LIBERADAS contra placeholders** — leitura de designações,
  >   soma de budget, comparação de salário e presença, todas as classes do D5 **por `roster_id`**.
  > - 🔲 **O que espera os aceites dos convites: só a COSTURA FINAL** `roster_id` ↔ time do Manager
  >   (via `Team.sleeper_owner_id`).
  >
  > **A F2 não está bloqueada — está com uma costura pendente.**

  > **✅ COSTURA CONFERIDA COM OWNERS REAIS (MAN-OFF26-4-OWNERCHECK, 03/08/2026) — leitura
  > read-only, zero escrita dos dois lados.** A "última incógnita do D6" foi **exercitada contra
  > owners de verdade** pela primeira vez.
  >
  > **Resultado: 8 de 8 casaram. Nenhum não-casamento.**
  >
  > | roster | `owner_id` | display (fantasma) | Team do Manager |
  > |---|---|---|---|
  > | 1 | `1130162144764506112` | MellowBR | #5 Cangaceiros da Colina |
  > | 2 | `695859519976210432` | rafadgil | #1 Pitbull do Samba |
  > | 3 | `695859970096328704` | TropadoJarra | #9 Tropa do Bicampeonato 🏆 |
  > | 4 | `205848303030505472` | icarocosta1 | #4 mongoloides |
  > | 5 | `1133812910268010496` | rafaelferreirap | #11 rafaelferreirap |
  > | 6 | `1129822349391470592` | fernandoxmf | #3 Fazenda Pederasta |
  > | 7 | `1131747074137272320` | murilofborges | #6 Miller Time! |
  > | 8 | `1133818177651224576` | LeoFBorges1 | #12 ESPN FANTASY LEAGUE |
  > | 9–12 | *(nulo)* | — | — |
  >
  > **⚠️ Divergência com o estado esperado — 8 owners, não 7.** O prompt esperava **7 aceites**
  > (`MellowBR`, `rafadgil`, `TropadoJarra`, `icarocosta1`, `rafaelferreirap`, `fernandoxmf`,
  > `murilofborges`). A API expôs **8**: `LeoFBorges1` (roster 8) entrou **depois** da leitura de
  > tela do owner. **Divergência benigna e na direção boa** (mais aceites, não menos), mas o
  > registro fica: **a contagem de aceites muda entre uma olhada e a seguinte** — a auditoria da F2
  > tem de **ler, não assumir**.
  >
  > **Robustez do casamento — não depende do banco local.** O conjunto dos 12 `sleeper_owner_id`
  > do Manager é **idêntico** ao conjunto dos 12 `user_id` da liga real lidos ao vivo da API
  > (`manager − real = ∅`, `real − manager = ∅`), e os 8 owners da fantasma são **subconjunto**
  > desse conjunto. Ou seja: o casamento se verifica **contra a API**, não contra o estado do
  > `dynasty.db` de dev — **eventual defasagem do seed não afeta o resultado**. Confirma a
  > propriedade que sustenta o D6: **`owner_id` é identidade de CONTA do Sleeper, não de time nem
  > de liga** — a mesma conta atravessa as duas ligas com o mesmo id.
  >
  > **🔲 D6 SEGUE ABERTO — o mecanismo está confirmado, a cobertura não.** Fecham-se a dúvida sobre
  > *se a chave casa* (casa, 8/8) e a *"última incógnita"* como risco de desenho. Continuam
  > pendentes: **4 rosters com `owner_id` nulo** (9–12), que **nenhuma leitura resolve** — dependem
  > de aceite. E há um caso que a F2 vai encontrar e que **não é achado de auditoria**: **coluna sem
  > owner não é atribuível a time nenhum** — distinto de "time não populado" (D4). Onde isso cai nas
  > classes do D5 é decisão da F2; aqui só fica registrado que **o caso existe e foi observado**.
  > Lembrando que, pelo achado "keeper fora do board é jogador leiloável", **os 4 placeholders já
  > são bloqueantes de abertura por outro motivo** — a costura não é o gargalo.

  > **📌 REFORÇO DA JUSTIFICATIVA (MAN-OFF26-4-OWNERCHECK, 03/08/2026) — não altera a regra.** A
  > regra "casar **só** por `sleeper_owner_id`, nunca por nome" **permanece exatamente como está**.
  > O que muda é a força do *porquê*: são **dois motivos independentes**, não um.
  >
  > **Motivo 1 (já registrado) — instabilidade no tempo:** `Team.name` é **mutado pelo sync**.
  > **Evidência nova de campo:** o Manager guarda `#9 Tropa do Bicampeonato 🏆` enquanto a liga real
  > **hoje** exibe `Tropa do Jarra 🏆`. O nome **já divergiu**, sozinho, sem ninguém tocar no
  > Manager.
  >
  > **Motivo 2 (novo, mais fundamental) — espaços de nome SEPARADOS:** nada vincula o nome que um
  > owner usa na fantasma ao que ele usa na liga real. O nome pode **nascer diferente e permanecer
  > diferente para sempre**, sem mutação nenhuma. Não é uma dessincronização a corrigir — **são dois
  > namespaces**, e casá-los seria erro de categoria, não de atualização.
  >
  > **Evidência de campo (medida, não suposta):**
  > - **`metadata.team_name` é `None` nos 8 owners da fantasma — 8 de 8.** Enquanto ninguém batiza o
  >   time, as colunas exibem **username** (`rafadgil`, `fernandoxmf`), **não nome de time**.
  >   Durante boa parte da preparação **não existe nome de time para casar**: um casamento por nome
  >   não erraria — **não teria com o que trabalhar**.
  > - **Dois Rafas entre os owners reais:** `rafadgil` e `rafaelferreirap`. Colisão por nome é risco
  >   **concreto**, não hipotético.
  > - **`rafaelferreirap` não tem `team_name` nem na liga real** → o Manager guarda o **username**
  >   como `Team.name` (#11). Ou seja: em pelo menos um caso, "nome do time" no Manager **já é um
  >   username**, e cruzá-lo com o username da fantasma daria um acerto **por coincidência de
  >   fallback**, não por identidade — o pior tipo de acerto, porque valida a técnica errada.
  >
  > **Para quem ler isto no futuro:** ver nomes coincidentes nas duas telas **não** autoriza
  > simplificar a regra. A coincidência é acidente do momento; a identidade é o `owner_id`.

- **D7 — Pré-condição de probe (NÃO é passo interno da F2).** *(pré-condição registrada)* Segue
  pendente a questão empírica do **§2 da F1**: **o que a API expõe pré-draft** sobre **designações de
  keeper e salário** — **nada no código lê estado pré-draft hoje**. O probe **exige board populado**.
  - ✅ **Janela ABERTA agora:** o board **está populado** com **Team 3 ($148)**, **Team 4 ($95)** e
    **Team 5 ($60)** — dados de teste, mas **alvo válido**.
  - ⏳ **A janela FECHA no próximo RESET DRAFT**, já **pendente antes do uso real** — e o reset
    **zera o board e troca o `draft_id`** (D1). **Rodar o probe antes.**

**O que esta spec NÃO decide:** severidade das classes do D5 (F2); forma de exposição do
`sleeper_player_id` (D3, F2); extração do helper de owner (D6, F2); e a conferência aritmética da
ressalva do D2. **Status do item permanece 🔲** — a spec não é implementação.

> **Ressalva ao parágrafo acima (PT2, 03/08):** "severidade das classes do D5" passa a valer **só
> para as classes 2-4**. A **severidade da classe 1** (keeper ausente do board) **foi determinada
> pelo achado abaixo** e é **bloqueante de abertura** — não é escolha da F2.

#### F2 — IMPLEMENTAÇÃO (MAN-OFF26-4, 03/08/2026) — ⚠️ código pronto, **aguardando smoke em prod**

**Status do item: 🔲 → ⚠️.** Validado em localhost (**29/29** testes novos + **48/48** do
`salary_engine` intactos) e **exercitado contra o board REAL**, mas **não fecha ✅ sem smoke em
produção** ([[PROC1]]) — e, mais que isso, **sem sheet real, que só existe a partir de 20/08**.

**O que foi construído**

| arquivo | papel |
|---|---|
| `keeper_audit.py` | **núcleo puro** `audit(board, sheet)` (sem DB, sem rede — molde `salary_engine`) + camada de leitura `fetch_board` / `build_sheet` / `run_audit` |
| `keeper_audit_fixtures.py` | **material de teste** congelado (⛔ **não é a sheet real** e nenhum caminho de produção o importa) |
| `keeper_audit_test.py` | 29 testes do núcleo, sem Flask e sem banco |
| `templates/keeper_audit.html` | relatório dos 12 de uma vez; veredito no topo |
| `routes/admin.py` | `/admin/keeper_audit` (página), `/api/admin/keeper_audit` (JSON), `POST /api/admin/phantom_league` (**só** o `league_id`) |
| `app.py` | seed do `phantom_league_id` no `AppConfig` (D1) |

**Decisões que a spec delegou, agora tomadas:**
- **D3 (ponte de jogador):** **re-query**, não payload. `build_sheet` consome
  `_build_keeper_sheet` (fonte única do [[OFF26-2]]) e enriquece com `sleeper_player_id`
  consultando `Player` — **o [[OFF26-2]] não foi tocado**, como o critério do owner mandava.
- **D5 (severidade relativa):** classe 1 **bloqueante** (não era escolha); `time_errado` e
  `salario_divergente` **alta**; `fora_da_sheet` **média**. **A classe "slot errado" não foi
  criada** — e há teste que falha se alguém a criar.
- **Ordenação:** pior primeiro. O gate se lê de cima sob prazo.

**Veredito, não lista.** A tela abre com **ABERTURA LIBERADA / BLOQUEADA** e os motivos. Bloqueiam:
keeper exposto (classe 1), **time não populado**, **time sem coluna**, **coluna órfã** e **keeper
sem identidade resolvível**. **Zero divergências não libera** — 9 times sem board é o cenário em que
todos os keepers deles estão expostos.

##### Divergências entre spec e terreno (relatadas, não resolvidas por conta própria)

1. **D6 mandou reusar `_team_by_roster` — e não há o que reusar.** Aquele helper **consulta o
   banco** por roster; o núcleo puro casa `owner_id` ↔ time **em memória**, com dado que os dois
   lados já carregam. **Não houve réplica nem extração** (a spec previa que a extração *poderia*
   ser da F2): `_team_by_roster` segue sendo a porta do importador, intocada. **A invariante do D6
   — casar só por `sleeper_owner_id` — foi cumprida; o meio previsto é que não se aplicava.**
2. **A spec previa UM estado ("time não populado"); o terreno tem DOIS.** Um time cujo owner **não
   está em coluna nenhuma** (convite não aceito) é caso distinto de coluna vazia: **não é
   auditável nem populável**. Criado o estado **`sem_coluna`** — é a cobertura do D6 aparecendo
   como estado de relatório, não como bug.
3. **"Coluna sem owner" (observada e não classificada) recebeu tratamento próprio, e é o inverso
   do (2).** Vai para um **balde separado** (`orphan_columns`), **nunca** para a conta de
   divergências de um time: **coluna não atribuível não é divergência de ninguém** — e o que
   estiver designado nela **não pode ser conferido contra sheet nenhuma**. Bloqueia a abertura.
   Mesmo balde recebe coluna **com** owner que não corresponda a time do Manager.
4. **A spec não previu keeper sem `sleeper_player_id`.** O Manager admite jogador sem id do
   Sleeper; a identidade **não é resolvível** e **cair para nome está proibido** ("Brown"). Não é
   divergência — é **limite de insumo**: vira aviso, entra na contagem `unresolved_keepers` e
   **bloqueia a abertura por auditoria incompleta**. Silenciar seria pior que acusar.
5. **D2 — `usable_draft_budget` é EXIBIDO, não diferenciado.** A base está correta e vem da sheet,
   mas **budget divergente NÃO virou classe**: qualquer diferença de soma é **consequência** das
   classes 1–4, e transformá-la em achado próprio produziria exatamente a **quarta divergência**
   que a fixture B existe para proibir. O relatório mostra `fa_budget`, Σ sheet e Σ board por time;
   a conferência aritmética do regulamento **segue pendente** (não é código).
6. **A ressalva das 22 rodadas virou verificação automática.** Se a sheet de um time trouxer mais
   keepers que `rounds` do draft, sai **aviso** ("não cabem na sala"). Fecha por medição, a cada
   execução, a aritmética que o D2 deixou pendente do lado da sala — **não** do lado do
   regulamento.
7. **D1 — o timeout já existia.** `ss._get` traz `timeout=15`; nada novo foi preciso. Medido de
   novo hoje: **id morto → erro em 0,21 s**, com mensagem própria citando o RESET DRAFT.

##### Fixtures — o que provam, e o que deliberadamente não provam

- **A (coerente):** board real (24 designações, **$148/$95/$60**, com os **dois DEF de id-sigla**)
  × sheet que o espelha → **zero divergências**, 3 populados, **9 não populados**. **Uma coerência
  extra teve de ser imposta na geração:** os 24 do board estavam **espalhados pelos elencos reais**
  dos outros times (o board veio de lista de teste), e sem removê-los de lá a fixture "coerente"
  acusava **18 falsos `time_errado`**. **O erro era da fixture, não da auditoria** — e a auditoria
  estava certa: aquele jogador **estava** em dois times.
- **B (divergente):** A + **três erros plantados** (salário, keeper removido da sheet, jogador no
  time errado) → **exatamente três achados, um por classe**. O caso do time errado é o que mais
  importa: um diff ingênuo o contaria **duas vezes** ("ausente lá" + "sobrando cá") e produziria
  a quarta divergência.
- **O que a B NÃO cobre:** os três erros pedidos são das classes **2, 3 e 4** — **a classe 1
  (bloqueante) não está entre eles**. Foi criada a fixture dirigida **C** para ela; sem isso a
  classe mais grave ficaria sem teste.
- Mais duas dirigidas: **coluna sem owner** (terreno real de hoje) e **keeper sem `sleeper_id`**
  (com dois Brown, exatamente o caso que um fallback por nome estragaria).
- **Enquadramento ao cap na geração:** artifício de fixture, **não regra de negócio** — e **não
  precisou disparar**: nenhum time excedia $200. Os cortes reais são declarados no [[OFF26-1]].

##### Validação executada (localhost + leitura real)

- **29/29** testes novos; **48/48** do `salary_engine` **intactos** (linha de base preservada).
- **Contra o board REAL, ao vivo:** `fetch_board` derivou o `draft_id` do `league_id`, leu **24
  designações** com `status=pre_draft`, `rounds=22` **lido do draft**, e as **3 colunas sem owner**.
  Cruzado com a fixture A: **0 divergências, 3 `sem_coluna`, 3 colunas órfãs** — o terreno real
  atravessando o núcleo inteiro.
- **Sem sheet real (janela não revelada em localhost): a auditoria diz isso** e devolve **0 times**
  — não acusa 12 times de keeper ausente por falta de insumo. É o caminho que a tela mostra hoje.
- **`draft_id` não é persistido em lugar nenhum** (grep): só existe em variável local, URL e tela.
- **Board intacto, draft não iniciado, nenhuma escrita na plataforma** — só `GET`.
- `git diff` **não toca** `salary_engine`, schema de cortes, `sync_sleeper` nem a keeper sheet.

##### ⚠️ O que fica pendente

- **Smoke em produção ([[PROC1]])** — o item **não fecha ✅** com localhost.
- **A auditoria só terá sheet real a partir de 20/08** (revelação da janela de cortes). Até lá
  **nunca rodou com os dois lados reais** — o lado Manager foi sempre fixture.
- **Cobertura do D6 segue aberta:** hoje **3 dos 12** times não têm coluna (convite não aceito).
  **Foram 4 de manhã e 3 à tarde** — `fertorquato` entrou entre as duas leituras da mesma sessão.
  **Terceira leitura, terceira contagem: a auditoria lê, nunca assume.**
- **Ressalva aritmética do D2 pelo lado do regulamento (8.3.4)** — segue pendente; o lado da sala
  agora é verificado a cada execução.
- **A tela é `@login_required`, não `@admin_required`** — leitura, e a sheet que ela cruza já é
  visível a todos **pós-revelação**. **Não há vazamento de sigilo**: sem snapshot canônico
  revelado, a auditoria não roda.

##### SMOKE PARCIAL em produção (03/08/2026, deploy `d83d2f8`) — 3 de 4 pontos, e o 4º virou correção

**⚠️ Antes de tudo, um achado de processo:** os **10 commits do dia ficaram locais**. O deploy vivo
era o de **02/08** — o smoke só foi possível depois do push. **O auto-deploy dispara no push, e não
havia push.** Sem tentar o smoke, isso teria sido descoberto **em 20/08**.

**Passaram:** a rota responde e renderiza; o card do `/admin` leva à página; o `phantom_league_id`
foi **semeado no `AppConfig` de produção** pelo boot e aparece preenchido.

**⛔ O 4º ponto NÃO ERA ALCANÇÁVEL — e era o único que só produção prova.** A auditoria bloqueia por
ausência de sheet **antes** de qualquer coisa ser exibida, então o bloco de meta (`draft_id`
derivado, `pre_draft`, rodadas) **não renderizava**. A ordem era coerente; a consequência, não:
ficava sem prova que **o Render alcança a API do Sleeper** e que a **derivação funciona de lá**.

> **São modos de falha de AMBIENTE — egress bloqueado, DNS, timeout de plano — e nenhum deles
> aparece em localhost.** Seriam descobertos **em 20/08**: no dia em que a auditoria precisa
> funcionar. **Um buraco de validação, não um bug.**

##### F2-META (MAN-OFF26-4-META, 03/08/2026) — a leitura da liga não depende mais da sheet

**Mudança de borda e apresentação. Núcleo, veredito e classes intocados** (fixtures A/B/C com o
mesmo resultado; **34/34** — 29 antigos + 5 novos — e **48/48** do `salary_engine`).

- **A meta da liga é lida e exibida SEMPRE**, inclusive sob bloqueio por falta de sheet. O
  `run_audit` já lia os dois lados de forma independente — **o que faltava era a meta carregar o
  suficiente e o template renderizá-la fora do `if report.ok`**.
- **Campos:** `draft_id` **com selo "derivado"** ao lado (não guardado), status, **rodadas lidas do
  draft**, **designações no board** e **colunas com dono × sem dono**.
- **Erro de leitura é ESTADO PRÓPRIO do bloco**, distinto do bloqueio por falta de insumo: o
  veredito segue dizendo o que falta de insumo e o bloco diz o que houve com a liga. `league_id`
  inválido → **erro limpo em 0,29 s, HTTP 200**, sem pendurar e sem 500. `run_audit` ganhou guarda
  contra exceção inesperada da rede/parse — **falha de liga nunca derruba a rota**.
- **Motivo de produto, independente do smoke:** antes de a sheet existir, o operador precisa
  conferir que está **apontando para a liga certa**. `league_id` errado no `AppConfig` era **falha
  silenciosa até 20/08**.

**Estado de referência p/ conferir o smoke completo:** liga `1389725099556372481`, draft
`pre_draft`, **22 rodadas**, **24 designações**.

##### ✅ SMOKE DE PRODUÇÃO COMPLETO (03/08/2026, deploy `aec8d8f`) — 4 de 4

O ponto que faltava **fechou**: o serviço no Render **alcança a API do Sleeper** e a **derivação do
`draft_id` funciona de produção** (22 rodadas, 24 designações, 10/12 colunas com dono, `pre_draft`).
**Os modos de falha de ambiente estão descartados** — não é mais coisa a descobrir em 20/08. **O
item segue ⚠️**: falta o smoke com **sheet real**.

##### F2-LABELS (MAN-OFF26-4-LABELS, 03/08/2026) — dois cards com o mesmo nome

O smoke expôs **títulos duplicados**: "Liga fantasma" nomeava tanto a **leitura ao vivo** quanto a
**configuração persistida**. Em 20/08, sob prazo, isso convida a procurar informação no card errado
ou a **salvar onde não se pretendia**. Renomeados para **"Estado da liga fantasma"** (leitura) e
**"ID da liga fantasma"** (configuração). **Só rótulo** — ordem, layout, lógica, rota e payload
intactos; verificado em **5 estados da página** (sem sheet, fixtures A/B/C, erro de liga): nenhum
título repetido em nenhum deles, ordem veredito → estado → configuração preservada.

##### ✅ D2 — CONFERÊNCIA ARITMÉTICA FEITA: as contagens COINCIDEM (a pendência fecha)

Lido do **regulamento** (`data/Regulamento - Dynasty - SB FANTASY FOOTBALL LEAGUE - 12-08-2025.pdf`,
item **8.3.4**, verbatim):

> *"Cada owner deverá draftar o número de jogadores necessários para completar as **22 posições do
> roster**. Para isso deverá ter PELO MENOS $1 disponível no CAP para cada jogador a ser draftado
> **(22 – número de keepers)**"*

| lado | contagem | origem |
|---|---|---|
| **Regulamento 8.3.4** | **22** | texto acima, explícito |
| **Sala fantasma** | **22** | `roster_positions` = 22 **e** `draft.settings.rounds` = 22 |
| **Manager** | **22** | `salary_engine.MAX_ROSTER`; `empty_spots = 22 − num_keepers` |

**Resposta: SIM, coincidem — 22 = 22 = 22, e a fórmula da reserva é a mesma nos três.** O medo do
D2 ("se as contagens divergirem, os limites não coincidem apesar da fórmula idêntica") **não se
concretiza**. **Metade pendente do D2: FECHADA.**

**⚠️ Mas há uma diferença residual, e ela não é de contagem — é de QUEM ENTRA NA CONTA.** O item
**1.3** do regulamento diz: *"2 IR (injuried reserves) – **não são considerados no total de 22**"*.

- **Regulamento:** jogador em IR **fica fora** dos 22 → um time com 20 não-IR + 2 IR ainda **deve
  reservar $2** (faltam 2 para completar as 22).
- **Manager:** conta o IR **dentro** dos 22 (`cuts._team_fa_budget` passa todos os não-dropados;
  `draft_budget` filtra só `is_dropped`) → vê roster **cheio** e reserva **$0**.
- **Sleeper:** o keeper em IR **é designado** e ocupa uma das 22 rodadas → conta **igual ao
  Manager**.

**Efeito prático sobre a auditoria: NENHUM falso positivo.** Os dois lados que a auditoria compara
— Manager e Sleeper — **concordam entre si**. A divergência é **de ambos com o regulamento**, e vale
**até $2** de `usable_draft_budget` a mais para time com IR. Hoje **3 times** têm IR preenchido na
liga real. **Nenhum cálculo foi alterado** — a conferência era de registro.

**🔲 AMBIGUIDADE DEVOLVIDA AO OWNER (é regra de liga, não decisão de implementação):** a **8.3.4 diz
"(22 − número de keepers)" sem dizer se keeper em IR entra nessa contagem.** Com o 1.3, a leitura
natural é que **não entra** — e é justamente essa leitura que produz a diferença de até $2 com o que
Manager e Sleeper fazem hoje. **Duas leituras possíveis:**
- **(a) IR conta como keeper** → o que Manager e Sleeper já fazem; nada muda, e o 1.3 vale só para
  limite de elenco, não para a reserva.
- **(b) IR não conta como keeper** → o Manager está **até $2 permissivo** e a fórmula precisaria
  descontar IR do `num_keepers`. **Isso mexeria no `salary_engine`** — fora do escopo desta sessão e
  **decisão do owner**.

##### ⚠️ ARITMÉTICA ADICIONAL DO D2 — a resposta é SIM, um time PODE exceder o board

O D2 pedia confirmar que "nenhum time da liga real pode exceder 22 keepers". **Pode:** o regulamento
permite **24** (22 + 2 IR, item 1.3) e o board comporta **22 designações** (22 rodadas).

**E não é hipótese: 1 time está em 24 hoje** (roster 10 — 22 não-IR + 2 IR), medido ao vivo na liga
real. Se chegar assim em 20/08, **2 keepers não cabem no board** — e pelo achado "keeper fora do
board é jogador leiloável", **ficam expostos ao leilão**. Os cortes de 20/08 podem resolver, mas
**nada no regulamento obriga** um time a descer de 24 para 22.

> **Encadeia com [[OFF26-10]] e [[OFF26-5]]:** é uma **segunda causa** de time não populável, ao lado
> do teto de budget — e esta **não se resolve com o late drop de 22/08** (1 drop não tira 2
> excedentes). **Registrado como risco, não como solução:** a decisão é do owner.

##### ⛔ PREMISSA REFUTADA — "a fantasma NÃO tem slot de IR" é FALSO (4ª da mesma família)

O probe de 03/08 registrou, como **divergência concreta de config**, que a liga real tem IR e **a
fantasma não** — lido de `roster_positions` (22 = 10 titulares + 12 BN, sem "IR").

**Medição de hoje, decisiva:** `settings.reserve_slots = **2** nas DUAS ligas`, e o campo `reserve`
existe nos rosters das duas. **O `roster_positions` da liga REAL também não lista "IR"** — e ela
tem, com **3 rosters usando** agora. **IR não mora em `roster_positions`; mora em
`settings.reserve_slots`.** A observação era verdadeira; a **procedência**, errada.

- **A "divergência de config real × fantasma" quanto a IR NÃO EXISTE.** As duas salas são
  idênticas nesse ponto.
- **A resolução operacional do owner PERMANECE CORRETA e necessária** — designar o keeper em IR
  normalmente no board —, mas **por outro motivo**: não é que a sala não tenha IR; é que **slot de
  IR não é slot de draft**. O draft tem **22 rodadas**, então **22 designações por time**,
  independentemente dos 2 IR do elenco.
- **Nada do que foi decidido muda. O que muda é o porquê** — e isso importa para quem for reabrir a
  decisão depois.

> **Quarta premissa da mesma família, no mesmo arco:** observação verdadeira, **procedência
> errada** — e de novo **o campo lido não era onde o dado mora**. O teste que a derrubou foi o
> mesmo das outras três: **ir à superfície certa** (aqui, comparar com a liga real, cujo IR ninguém
> duvida).

##### Limitação conhecida (fail-safe, registrada e NÃO corrigida nesta sessão)

Um **timeout parcial** — `/league` responde e `/draft/{id}/picks` não — ocorreu de fato durante os
testes. A leitura degrada para **"0 designações"**, indistinguível de board genuinamente vazio.
**Falha para o lado seguro:** board vazio deixa todos os times "não populados" e o veredito
**BLOQUEADO**; a auditoria **nunca libera** por falta de leitura. **Fica registrado como imprecisão
de rótulo, não risco de gate** — distinguir "0" de "desconhecido" é melhoria, não correção urgente.

**⚠️ E a contagem mudou pela QUARTA vez no mesmo dia:** **7 esperados → 8 → 9 → 10 colunas com
dono** (2 sem dono agora). Quatro leituras, quatro números. **É exatamente por isso que a contagem é
campo do relatório e não constante** — e é o que o bloco novo passa a mostrar ao vivo.

##### ⛔ ACHADO — keeper fora do board é JOGADOR LEILOÁVEL (MAN-OFF26-4-REFINE-PT2, 03/08/2026)

> **É o achado de maior peso de todo o arco OFF26 até aqui, e não existia em nenhum registro do
> pacote.** Emergiu da discussão da divergência de IR com o owner, na sequência do probe.

**O fato.** Um keeper que **não esteja designado no board** é, para o Sleeper, **jogador
disponível**. Qualquer owner pode **nomeá-lo**, e o leilão **processa o lance normalmente** — a
plataforma **não tem como saber** que ele já tem contrato vigente. O resultado é **um jogador com
dono sendo arrematado por outro time, AO VIVO**, e o importador [[OFF26-3]] ingerindo isso depois
**como aquisição legítima**.

**Por que isso muda a natureza do item:**

> **Não é erro de contabilidade que a auditoria corrige depois. É transação inválida em tempo real,
> sem forma limpa de desfazer sem interromper o leilão.**

Toda a modelagem anterior do OFF26-4 tratava divergências como **contabilidade a reconciliar** —
algo que se acha e se conserta. Esta classe **não se conserta**: quando ela se manifesta, o lance
já foi dado, o jogador já mudou de time na sala, e desfazer significa **parar o leilão com 12
owners ao vivo**. → **A auditoria deixa de ser conferência de cap e passa a ser GATE DE INTEGRIDADE
DO LEILÃO.**

**Consequências registradas (não são desenho de solução):**
1. **Severidade da classe 1 do D5** (keeper ausente do board) **não é decisão livre da F2** — é
   **bloqueante de abertura**.
2. **População completa do board é PRÉ-CONDIÇÃO DE ABERTURA do leilão**, não preparativo. **Abrir
   o leilão com qualquer time não populado expõe os keepers desse time.**
3. **Isto encadeia com o [[OFF26-10]]** e é onde o risco fica agudo — ver a propagação registrada
   lá: os times **bloqueados pelo teto** só entram no board **após o late drop (22/08)**, e **até
   lá seus keepers estão expostos**.
4. **Isto encadeia com o [[OFF26-5]]** — o runbook passa a registrar que **board incompleto não é
   estado aceitável** para iniciar o leilão.

**O que este bloco NÃO faz:** não decide *como* a auditoria bloqueia, nem *quem* aperta o botão,
nem se há override de admin. Isso é F2. Aqui está registrado **o risco e a sua força**.

##### Divergência de config real × fantasma — IR (RESOLVIDA pelo owner, 03/08/2026)

**O problema.** A **liga real tem slot de IR** (máx. 2); a **fantasma não tem nenhum**
(`roster_positions` = 22 = 10 titulares + 12 BN, medido no probe). Um keeper em IR na liga real
**não tem slot correspondente na sala** — e o **D5 do [[OFF26-2]]** manda **contar IR normalmente**
no budget de keeper.

**✅ Resolução (owner):** **designar o keeper em IR normalmente no board.** Os excedentes **caem no
banco** (12 vagas de `BN`), e a **atribuição de vaga é automática por posição** — não há o que
escolher. Três efeitos, todos desejáveis:
- o jogador **sai do pool disponível** → **fecha o risco do achado acima para este caso**;
- **consome budget corretamente**;
- **fica visível para a auditoria**.

**❌ Alternativa DESCARTADA:** descontar o valor do keeper em IR do **budget do time** na
configuração do auction. **Motivo do descarte — dois, e o primeiro é decisivo:**
1. **Não resolve o risco do achado acima.** **O problema não é o dinheiro, é a disponibilidade do
   jogador** — descontar budget deixa o keeper **no pool**, leiloável.
2. Tornaria o desconto **invisível para a auditoria** (o budget por time **não é legível pela API**
   — P5 do probe; a auditoria **deriva por soma das designações**, e um desconto fora do board não
   aparece em soma nenhuma).

**Fecha metade da ressalva do D2** (a contagem da sala é **22**); a metade do **regulamento 8.3.4**
segue pendente — ver o D2.

> **⛔ CORREÇÃO DE PREMISSA (MAN-OFF26-4-LABELS, 03/08/2026) — o texto acima fica preservado, mas
> "a fantasma não tem nenhum [slot de IR]" é FALSO.** Medido: `settings.reserve_slots = **2** nas
> duas ligas`. O `roster_positions` da **liga real** também não lista "IR" — e ela tem IR, com 3
> rosters usando. **IR não mora em `roster_positions`; mora em `settings.reserve_slots`.**
> → **A divergência de config real × fantasma quanto a IR NÃO EXISTE** — as salas são idênticas.
> **A resolução do owner (designar o keeper em IR normalmente) PERMANECE CORRETA e necessária**,
> por outro motivo: **slot de IR não é slot de draft**. O draft tem **22 rodadas** → **22
> designações por time**, tenha a sala IR ou não. **A decisão não muda; o porquê muda** — e é o
> porquê que alguém usaria para reabri-la. Detalhe na seção da F2.

##### Armadilhas de implementação para a F2 (medidas no probe)

- **⚠️ `player_id` de DEF é SIGLA, não número** — ex.: `"LAR"` para o L.A. Rams DEF. **Qualquer
  coerção a inteiro quebra em defesas.**
- **⚠️ Duas fontes de contagem de rodadas divergem:** a config **da liga** informa um número
  (`settings.draft_rounds = 3`) e a **do draft** informa outro (`settings.rounds = 22`). **Ler a do
  DRAFT.**

##### Nota de método — a TERCEIRA premissa da mesma família na mesma sessão

As três caíram pelo **mesmo mecanismo**: **observação verdadeira, procedência errada.**

| # | premissa | observação (verdadeira) | procedência (errada) |
|---|---|---|---|
| 1 | "a sigla NFL do Sleeper diverge da sheet" ([[OFF26-5]]) | a sigla **de fato** divergiu | os dados vinham de **lista de teste com temporadas velhas** |
| 2 | "a reserva de $1/vaga é regra só do Manager" (§5 da F1) | a regra **de fato** existe no Manager | concluiu-se sobre o **Sleeper** sem tocar o Sleeper |
| 3 | "a URL de draft morto trava em LOADING" (D1) | o travamento **de fato** ocorre | é comportamento do **app web**, generalizado para a **API** |

> **Padrão a vigiar: comportamento observado numa superfície NÃO vale como propriedade de outra.**
> Web ≠ API; lista de teste ≠ dado de produção; regra do Manager ≠ regra da plataforma. Nos três
> casos a evidência era real e a **inferência de escopo** é que falhou — e nos três a correção veio
> de **tocar a superfície certa**. Quarta família registrada do [[MAN-METH-REG]].

---


#### Diagnose F1 (MAN-OFF26-4-F1, 18/06/2026 — read-only, Opus) — terreno confirmado contra o código

**1. Como apontar para a liga fantasma (league ID).**
- Hoje o league ID é **constante hard-coded**: `models.py:15` `LEAGUE_ID = "1316547584378048512"` (+ `MY_OWNER_ID`, `MY_TEAM_NAME`, `CURRENT_SEASON`). `sync_sleeper.run_sync()` importa e usa `LEAGUE_ID` direto em **todas** as chamadas (`sync_sleeper.py:101,108,123,294,307`). **Assume uma só liga = a real.** Não é parametrizável e não há `AppConfig` de league.
- **Precedente já existente para ler outra liga:** `routes/draft_import.py` (OFF26-3) **não** usa `LEAGUE_ID` — recebe um **`draft_id`** do admin, lê `ss._get(.../draft/{draft_id})` e **deriva** `league_id = draft.get("league_id")` (`draft_import.py:36,101,106`). Ou seja, o caminho mais limpo já é codificado: **parâmetro de chamada (draft_id/league_id passado pelo admin), não constante global.** `ss._get(url)` (`sync_sleeper.py:35`) é o primitivo read-only que aceita URL arbitrária.
- **Opções de terreno (sem decidir — provável REFINE):** (a) parâmetro de chamada (admin cola o `league_id` ou `draft_id` da fantasma, molde OFF26-3); (b) `AppConfig` novo `phantom_league_id` (estado persistido, reusável ano a ano); (c) coluna em Team. Recomendação de terreno: (a)/(b) — a fantasma é **permanente** (OFF26-6), então (b) tem apelo de reuso anual.

**2. Leitura pré-draft da liga fantasma via API.**
- Já reusável: `ss._get` (URL arbitrária), `_team_by_roster(league_id)` (`draft_import.py:43` — lê `/league/{lid}/rosters`, casa por `sleeper_owner_id`), `/league/{lid}/drafts` + `/draft/{did}/picks` (`sync_sleeper.py:762,769`).
- **GAP crítico (designações de keeper pré-draft):** **todo** consumo de `/draft/{id}/picks` no código hoje exige `status == "complete"` (`draft_import.py:94-96`; `_classify_draft` em `sync_sleeper.py:733`). **Nada lê o estado PRÉ-draft.** As designações de keeper de board (SET KEEPERS, achado do OFF26-6) **não são lidas em lugar nenhum** — o código só conhece picks de draft completo. Se a API expõe keepers pré-draft (ex.: `is_keeper`/`metadata.amount` em `/draft/{id}/picks` antes de `complete`, ou no objeto `/draft/{id}`) é **questão empírica** — exige **probe na F2** contra a fantasma real; **não é assertável a partir do código** e não deve ser assumido. Este é o maior gap.
- **GAP de salário do keeper:** no código atual o salário/`amount` vem de `pk.metadata.amount` apenas em picks completos. Para o pré-draft, mesmo gap acima.

**3. Ponte de identidade de jogador — `/api/cuts/keeper_sheet` expõe id canônico? → NÃO.**
- `_build_keeper_sheet` (`routes/cuts.py:420-423`) emite por keeper apenas `{id (Player.id local), name, position, salary}`. **Grep confirma:** `sleeper_player_id` **não aparece** em `routes/cuts.py`. A sheet **não** expõe o id do Sleeper.
- **Caminho de resolução disponível:** `Player.sleeper_player_id` existe e é populado pelo sync (`sync_sleeper.py:238,263` — link por sleeper_id ou nome normalizado). A ponte canônica é `player_lookup.find_player_by_sleeper_id(sid)` (`player_lookup.py:53`, Brown-safe). A auditoria resolve via `Player.query.get(keeper["id"]).sleeper_player_id` ou re-derivando a sheet com o campo incluído. (Decisão de F2: incluir `sleeper_player_id` no payload da sheet vs. re-query.)

**4. Ponte de identidade de owner/time — `sleeper_owner_id` resolve? → SIM.**
- `Team.sleeper_owner_id` (`models.py:84`) é populado **a cada sync** (`sync_sleeper.py:157,167` — sempre setado de `roster.owner_id`, em update e create). O precedente de casamento já existe: `_team_by_roster` faz `Team.query.filter_by(sleeper_owner_id=oid)` (`draft_import.py:48`). Consumível diretamente para casar time do Manager ↔ time da fantasma.
- **Ressalva (nome mutável como chave):** o sync **ainda muta `Team.name`** de fontes do Sleeper (`sync_sleeper.py:148-156`, cascateando `Player.fantasy_team`). O nome **não** é usado como chave de identidade (a chave é `sleeper_owner_id`/`sleeper_roster_id`), mas a keeper sheet **exibe e ordena por `team_name`** (`cuts.py:405`) e a fantasma é uma sala separada — o `team_name` na fantasma **pode divergir** do real. A auditoria deve casar por `sleeper_owner_id`, **nunca** por nome.

**5. Origem do budget no diff — auditoria CALCULA os dois lados? → SIM, confirmado.**
- Lado Manager: a sheet **já entrega** `fa_budget` por time (`cuts.py:418`), fonte canônica `_team_fa_budget → salary_engine.draft_budget(roster)["usable_draft_budget"]` (`cuts.py:387-392`; `salary_engine.py:216-236`). `$200` = `SALARY_CAP` (`salary_engine.py:39`). Não há número pronto no Sleeper pré-draft (achado OFF26-6 confirmado: nada no código lê budget restante da API).
- **REFUTAÇÃO IMPORTANTE (descasamento de fórmula):** o `fa_budget` da sheet é `usable_draft_budget` = `$200 − Σ keeper_salaries − (slots_vazios × $1)` (`salary_engine.py:221-224,233`). O budget de auction que o Sleeper mostraria é `raw_budget` = `$200 − Σ keeper_salaries` (`salary_engine.py:223`), **sem** o desconto `$1/slot vazio` (regra interna do Manager, inexistente no Sleeper). **A auditoria NÃO pode comparar `fa_budget` da sheet contra o budget do Sleeper como like-for-like** — tem de comparar `raw_budget` × budget Sleeper, ou comparar **Σ salários de keeper** dos dois lados (mais robusto). Decisão de produto p/ F2/REFINE.

**6. RÉPLICA (consumo — diff/identidade/budget já replicados?).**
- **Aritmética de budget:** porta única `salary_engine.draft_budget` — consumida por `cuts._team_fa_budget` (`cuts.py:392`), `draft_import._budget_alerts` (`draft_import.py:77`), `salary.py:186`. **Nenhuma réplica client-side:** `keeper_sheet.html` só renderiza `t.fa_budget` server-side (`:39,52`); sem JS de budget. Invariante F10 respeitada — a auditoria **reusa** `draft_budget`, não recria.
- **Ponte de owner:** `_team_by_roster` (`draft_import.py:43`) é o padrão a reusar/extrair — risco de a auditoria **recriar** essa função em vez de fatorar. Recomendo extrair para helper compartilhado em F2.
- **Identidade de jogador:** porta única `player_lookup.find_player_by_sleeper_id`. Sem réplica.
- **Diff/comparação Manager × Sleeper:** **não existe em lugar nenhum** (grep `diff/divergen/audit` em templates só acha o lottery_audit, não-relacionado). Greenfield — nada a recriar por engano aqui.

**7. REFUTAÇÃO DE PREMISSAS (MAN-METH-REG).**
- *(a-falsa)* "o Manager conhece o league ID da liga real" — **verdade**, mas é **constante única hard-coded** (`models.py:15`), não config; ler outra liga é parâmetro novo, não toggle. → **premissa parcialmente falsa / gap de design**.
- *(a-falsa)* premissa implícita "ler a config = ler o roster" — **falsa**: o código só lê picks de draft **completo**; pré-draft (designações de keeper) **não é lido em lugar nenhum**. → **perda não-intencional / gap maior**.
- *(b-ausente)* a sheet **não expõe `sleeper_player_id`** apesar de o Player tê-lo — ausência no enquadramento da ponte de jogador. → **perda não-intencional** (corrigível em F2).
- *(b-ausente)* `fa_budget` (`usable_draft_budget`) ≠ budget de auction do Sleeper (`raw_budget`) — o enquadramento "budget = `$200 − Σ keepers`" bate com `raw_budget`, **não** com o que a sheet entrega. → **deslocamento** (a sheet entrega outro número; auditoria precisa escolher a base de comparação).
- *(b-ausente)* `Team.name` ainda é mutado pelo sync e exibido/ordenado na sheet — risco se a fantasma tiver nomes diferentes. → **premissa de robustez**: casar só por `sleeper_owner_id`.
- *(intencional)* "keeper" removido do vocabulário de aquisição (F6) mas vivo no `draft_budget` como "roster ativo pré-FA" — **remoção intencional**, sem impacto na auditoria.

**Resumo dos gaps p/ F2:** (1) como parametrizar o league/draft id da fantasma (REFINE provável); (2) **probe empírico** do que a API expõe pré-draft (designações + salário de keeper) — bloqueador; (3) incluir `sleeper_player_id` na sheet ou re-query; (4) escolher a base de comparação de budget (`raw_budget`/Σ salários, **não** `fa_budget`); (5) extrair helper de ponte de owner em vez de recriar.

**Modelo recomendado p/ próxima fase: Opus, modo REFINE** — a diagnose revela ≥2 decisões de produto pendentes (parametrização do league id + base de comparação do budget) e 1 bloqueador empírico (o que a API expõe pré-draft) que precisa de probe antes de F2 de implementação.

#### ATUALIZAÇÃO EMPÍRICA (02/08/2026 — MAN-OFF26-10-11-REG): §5 da F1 acima está REFUTADO

> A F1 de 18/06 **permanece preservada verbatim acima** como registro histórico (precedente de
> correção de premissa do [[DP1]]). O que segue **não a reescreve** — corrige-a com evidência
> obtida por **experimento manual na liga fantasma real**, criada em 02/08/2026.

**A premissa refutada.** O §5 afirma que a reserva de **$1 por slot vazio** é "regra interna do
Manager, **inexistente no Sleeper**", e conclui, em negrito, que a auditoria **NÃO** pode comparar
`fa_budget` e deve usar `raw_budget` ou Σ salários. **Falso: o Sleeper aplica a mesma reserva.**

**Fórmula do teto de lance, CONFIRMADA por experimento:**

```
teto = 200 − gasto − (vagas_restantes − 1)
```

Verificação (time com **$150 gastos** e **21 vagas livres** → teto **$29**):

| tentativa | resultado |
|---|---|
| $40 | **rejeitado** — *"The specified slot does not have enough budget."* |
| $33 | **rejeitado** — mesma mensagem |
| $32 | **rejeitado** — mesma mensagem |
| **$29** | **aceito** |

Confirmado **no sentido oposto** (ausência de falso positivo): outro time recebeu **10 keepers
somando $140** (folga de $49) **sem nenhum aviso**.

**Consequência para a auditoria: a base de comparação correta é `usable_draft_budget`** — o
`fa_budget` que a keeper sheet **já entrega** (`cuts.py`, via
`salary_engine.draft_budget(...)["usable_draft_budget"]`), e **não** `raw_budget`. A **decisão de
produto 2** listada no "Resumo dos gaps" ("escolher a base de comparação de budget") passa a
**RESOLVIDA POR EVIDÊNCIA**, não por arbitragem — não há o que decidir: as duas plataformas usam a
mesma fórmula.

**⚠️ Ressalva registrada (conferência aritmética PENDENTE, não é experimento):** o Sleeper reserva
sobre as **22 rodadas do draft** configuradas na sala; a regra **8.3.4** conta slots pelo
**regulamento da liga**. **Se as contagens divergirem, os limites não coincidem apesar de a fórmula
ser idêntica.** Isso é conferência de aritmética contra o regulamento — não precisa de novo
experimento, mas **não foi feita**.

**O que NÃO mudou da F1:** o gap de leitura pré-draft (§2 — nada no código lê o estado pré-draft)
segue de pé, e é o **mesmo probe** que o [[OFF26-11]] aguarda. As pontes de owner (§4) e de jogador
(§3) seguem como descritas.

**Terreno novo para a auditoria (achado do [[OFF26-10]]):** times **acima do teto não conseguem ser
populados no board** — a designação é recusada. Logo a auditoria não é só um diff pós-população:
o Manager pode **calcular antecipadamente quais times ficarão bloqueados**, antes de o Cowork
tentar.

#### Identificadores da liga fantasma (MAN-OFF26-IDS-REG, 02/08/2026) — o gap §1 da F1 tem os dados

O §1 acima levantou "como apontar para a liga fantasma" e listou 3 opções de terreno **sem
decidir**. Os **valores** agora existem — a decisão de **como parametrizá-los**, não:

| campo | valor | estabilidade |
|---|---|---|
| **`league_id`** | `1389725099556372481` | **estável** |
| **`draft_id`** (atual) | `1389755381567213568` | ⚠️ **muda a cada reset** |
| ~~`draft_id` (anterior)~~ | ~~`1389725100684611584`~~ | ☠️ **morto** |

- Liga **Dynasty SB FA Auction** (permanente, Redraft, 12 times, Auction, $200, 22 rodadas, 3 WR).
- **Os dois são distintos e NÃO deriváveis um do outro por inspeção** — lidos das URLs da página da
  liga e do draft board. Reforça o precedente do `draft_import.py` citado no §1: passa-se o
  **`draft_id`** e **deriva-se** o `league_id` do objeto do draft; o caminho inverso não é
  inspecionável.
- **Registrados como DADO, deliberadamente NÃO persistidos** em constante, `AppConfig` ou coluna.
  As **opções (a)/(b)/(c) do §1 seguem abertas** — ter o número não escolhe onde ele mora.

##### ⛔ RESTRIÇÃO DE DESENHO sobre a decisão 1 (MAN-OFF26-RUNBOOK-REG-PT2, 02/08/2026)

**O `draft_id` NÃO é estável — evidência direta.** O **RESET DRAFT de 02/08/2026 gerou um draft
novo, com id novo**: o `draft_id` registrado poucas horas antes (`1389725100684611584`) **morreu no
mesmo dia**, e a URL correspondente **trava indefinidamente em LOADING** — **falha silenciosa**,
não erro. Id atual: **`1389755381567213568`**. Presumivelmente muda também **a cada virada de
season**.

**A decisão 1 permanece EM ABERTO — mas o espaço de opções encolheu.** Não estou arbitrando entre
(a) parâmetro por chamada, (b) `AppConfig`, (c) coluna em Team. O que a evidência elimina é um
**atributo transversal a elas**:

> **Qualquer alternativa que PERSISTA `draft_id` está descartada por evidência.** O que se persiste
> (se algo for persistido) é o **`league_id`**, que é estável. O `draft_id` tem de ser **derivado
> do `league_id` a cada uso**.

**Consequência técnica a confirmar na F2/probe:** o precedente do `draft_import.py` é a derivação
no sentido **inverso** (recebe `draft_id` → deriva `league_id`). Aqui é preciso o caminho
`league_id → draft_id`, presumivelmente via `/league/{lid}/drafts` — endpoint **já usado no
código** (`sync_sleeper.py:762`), mas **nunca exercitado contra a fantasma**. **Confirmar
disponibilidade; não assumir.**

**Por que isso é grave além do OFF26-4:** um `draft_id` persistido que morre em silêncio produz
exatamente o pior modo de falha — a auditoria não erra, ela **pendura**. E o momento em que isso
aconteceria é o pior possível: logo após um reset, ou seja, **na virada da intertemporada**.

> ✅ **PRÉ-CONDIÇÃO DO PROBE — atualizada: a janela está ABERTA, mas fecha no próximo reset.** O
> board **está populado** (Team 3/4/5, dados de teste), então o probe bloqueador do §2 — *o que a
> API expõe **pré-draft** (designações + salário de keeper)* — **tem o que ler agora**. Rodar
> **antes do próximo RESET DRAFT**, que já está pendente. A confirmação **pós-draft** do
> `is_keeper:false` ([[OFF26-11]]) continua exigindo **rodar um draft de teste**, o que o board
> populado agora torna possível.


#### PROBE read-only do estado pré-draft (MAN-OFF26-4-PROBE, 03/08/2026) — ✅ o bloqueador do §2 CAIU

> **Probe empírico contra a liga fantasma real** (`Dynasty SB FA Auction`), executado por leitura da
> **API pública read-only** já usada pelo projeto (`api.sleeper.app/v1`, mesmo `BASE_URL` de
> `sync_sleeper._get`). **Zero escrita**; **draft NÃO iniciado**; **nenhum reset**; **board intacto**
> ao fim. Scripts transitórios no scratchpad, **não commitados**.
>
> **Resultado de uma frase: o §2 da F1 — "nada lê o estado pré-draft, e o que a API expõe é questão
> empírica" — está RESOLVIDO. A API expõe TUDO o que a auditoria precisa, com valor.**

**P1 — Derivação `league_id → draft_id`: ✅ FUNCIONA, e por DOIS caminhos.**
- **`GET /league/{lid}` já traz `draft_id` direto** (campo de topo): `"1389755381567213568"` —
  **igual ao vigente**. É **1 request**, não 2.
- **`GET /league/{lid}/drafts`** → lista com **exatamente 1 draft**, o vigente (`status:
  "pre_draft"`, `type: "auction"`, `season: "2026"`, `settings.rounds: 22`, `budget: 200`).
- **O draft morto NÃO aparece na lista** — a pergunta "como distinguir o vigente se vier mais de
  um" **não se coloca hoje**. Se um dia vier, os discriminadores disponíveis são `status` e
  `created`. **Não garantido por contrato** — tratar como `len==1` esperado, não assumido.
- **Pendência herdada do D1: FECHADA.** O caminho existe e responde contra esta liga.

**⛔ P1c — REFUTAÇÃO DE PREMISSA (relevante para o D1): o draft morto NÃO trava na API.**
`GET /draft/1389725100684611584` → **HTTP 404, corpo `null`, em 0,2 s**. Idem `/picks`.
**O "trava em LOADING" é comportamento do app WEB, não da API.** Pela API a distinção morto × vivo
é **limpa e imediata**. → O requisito do D1 de *"timeout explícito e mensagem própria"* **continua
sendo boa prática** (o `_get` do projeto já tem `timeout=15`), mas **não é o mitigador de um modo de
falha silenciosa** — pela porta que a auditoria vai usar, **esse modo de falha não existe**. O que
sobra do D1 é o essencial e **inalterado**: não persistir `draft_id`.

**P2 — Designações pré-draft: ✅ EXPOSTAS.**
- **Superfície:** `GET /draft/{did}/picks` — **a mesma** já usada pelo projeto, **com o draft em
  `status: "pre_draft"`**. Retornou **24 registros** = exatamente as 24 designações do board.
- **Não é preciso endpoint novo nem superfície exótica** — o que impedia era o **gate
  `status == "complete"`** nos consumidores (ver P6), não a API.
- **Shape da pick:** `draft_id`, `draft_slot`, `is_keeper`, `metadata{}`, `pick_no`, `picked_by`,
  `player_id`, `reactions`, `roster_id`, `round`.
- **`metadata`:** `amount`, `first_name`, `last_name`, `player_id`, `position`, `slot`, `sport`,
  `status`, `team`, `number`, `years_exp`, `injury_status`, `news_updated`, `team_abbr`,
  `team_changed_at`.

**P3 — Salário: ✅ LEGÍVEL pré-draft, em `metadata.amount` (STRING).**
**A auditoria pode comparar salário, não só presença.** `amount` vem como **string** (`"40"`) —
coerção é responsabilidade do leitor.

**✅ Caso concreto de verificação — os três totais RECONSTRUÍDOS do payload, exatos:**

| `roster_id` | designações | Σ `amount` | esperado | confere |
|---|---|---|---|---|
| 3 | 10 | **$148** | 10 / $148 | ✅ |
| 4 | 8 | **$95** | 8 / $95 | ✅ |
| 5 | 6 | **$60** | 6 / $60 | ✅ |

Conferência nominal do Team 3 bate 10/10 (L. Jackson QB BAL $40 · B. Robinson RB ATL $35 ·
K. Williams RB LAR $12 · J. Chase WR CIN $30 · D. London WR ATL $14 · **J. Waddle WR DEN $8** ·
B. Bowers TE LV $5 · C. Brown RB CIN $2 · B. Aubrey K DAL $1 · L. Rams DEF LAR $1).
*(O "Waddle = DEN" que a 2ª execução do Cowork estranhou vem **do próprio Sleeper** — reforça o
diagnóstico de que a divergência era **da lista de teste**, não da plataforma; ver [[OFF26-5]].)*

**P4 — Pontes de identidade.**
- **Jogador = `player_id`**, e **casa com `sleeper_player_id`** (ex.: Lamar Jackson `4881`, Bijan
  `9509`). Duplicado em `metadata.player_id`.
- **⚠️ Achado não previsto: DEF tem id NÃO-NUMÉRICO** — `L. Rams` vem com `player_id: "LAR"` (sigla
  do time). Qualquer coerção a `int` **quebra em DEF**. Vale para o D3 e para a F2.
- **Time = `roster_id`** (inteiro, 1-12), redundante em `draft_slot` e `metadata.slot`.
  **`picked_by` vem VAZIO (`""`) em todas as 24** — não serve de ponte.
- **⛔ `owner_id` NULO em 11 dos 12 rosters** — só o `roster_id=1` tem dono
  (`1130162144764506112`, `MellowBR`, o comissário). `/league/{lid}/users` retorna **1 usuário**.
  → **O D6 está CONFIRMADO na prática: a ponte de owner não é exercitável hoje**, e a F2 segue
  **não validável contra placeholders**. **Mas isto NÃO bloqueia a auditoria por `roster_id`** — a
  designação já vem chaveada por roster, e o `roster_id` é estável na liga permanente.

**P5 — Budget por time: ❌ NÃO EXISTE campo na API.**
- `draft.settings.budget = 200` é **global**, não por time.
- `roster.settings` traz só `fpts/wins/losses/ties/total_moves/waiver_budget_used/waiver_position`
  — **nenhum campo de budget de auction**. `roster.players`, `roster.keepers` e `roster.metadata`
  vêm **vazios/nulos** (confirma o achado do [[OFF26-6]]: designação **não** popula roster).
- → **O budget é derivável APENAS por soma das designações** — exatamente o que o §5 da F1 e o D2
  já mandavam. **A UI mostra um campo por time que a API não expõe.**

**P6 — Réplica: SIM, existe, e é dupla.**
- **Dois consumidores** de `/draft/{did}/picks`: `routes/draft_import.py:39` (OFF26-3) e
  `sync_sleeper.py:872` (rebuild do [[F8]]a).
- **A leitura de `metadata.amount` está REPLICADA** nos dois, **com coerções diferentes**:
  `draft_import.py:146` faz `float(amount)`; `sync_sleeper.py:888` faz `int(amount_raw)`. Ambos
  tratam `None`/`""`, mas por caminhos próprios.
- **Ambos gateiam em `status == "complete"`** (`draft_import.py:94`, `sync_sleeper.py:836`) — **é
  ESTE o motivo de "nada ler pré-draft"**, não uma limitação da API. **Confirma o §2 da F1 na
  causa, e o corrige no efeito.**
- **Sem réplica em template/JS:** `draft_import.html:89` só renderiza o que o servidor mandou.
- → **Recomendação de terreno para a F2 (não é desenho):** a auditoria é o **3º** leitor de picks.
  Se ela criar a própria coerção de `amount`, vira a **3ª réplica** — candidato natural a helper
  único, no espírito da invariante do [[F10]].

##### Refutação de premissas (DEV_METHODOLOGY)

**(a) Premissas deste prompt / da spec contraditas pelo observado:**
1. *"a URL de um draft morto trava em LOADING em vez de dar erro — modo de falha silenciosa"* →
   **premissa falsa PARA A API**: `404` + `null` em 0,2 s. Verdadeira só para o app web.
2. *"o caminho `league_id → draft_id` precisa ser confirmado como disponível"* → **disponível, e
   por dois caminhos** — inclusive um mais barato (`league.draft_id`, 1 request) que o previsto
   (`/drafts`).
3. *"a ponte de owner determina se a auditoria pode casar coluna e time"* → **deslocamento**: a
   auditoria **não precisa** de `owner_id` para casar — a designação **já vem com `roster_id`**. O
   `owner_id` é necessário para casar **`roster_id` ↔ time do Manager**, que é outra coisa (e é
   isso que o D6 trava).

**(b) Presentes e não previstos por este prompt:**
4. **`is_keeper: false` em TODAS as 24 designações** — o indício do [[OFF26-11]] **agora tem
   evidência de payload**, na superfície **pré-draft**. **Continua NÃO sendo a confirmação
   definitiva** (que é pós-draft, fora do escopo deste probe), mas o campo **está lá e vale
   `false`**.
5. **`player_id` de DEF é string de sigla (`"LAR"`)**, não numérico (item 4 do P4).
6. **`pick_no`/`round` NÃO indicam vaga de roster.** As 24 designações ocupam `pick_no` 1..24
   sequencialmente (rounds 1 e 2), na **ordem em que foram criadas** — as 10 do Team 3 são
   `pick_no` 1-10, todas `round=1`, apesar de o draft ter 12 times. **Não há informação de qual
   vaga (QB/RB/FLEX/BN) a designação ocupa** — só a **posição do jogador** (`metadata.position`).
   → **Consequência para o D5: não existe classe "slot errado" auditável.** A auditoria pode
   verificar **presença, valor e time**; **não** pode verificar alocação de vaga.
7. **`roster_positions` da fantasma tem 22 entradas:** `QB, RB, RB, WR, WR, WR, TE, FLEX, K, DEF`
   + **12× `BN`**. → **Insumo direto para a ressalva aritmética do D2**: o lado Sleeper da conta é
   **22 slots = 10 titulares + 12 banco**. **A ressalva NÃO está resolvida** — falta o outro lado
   (contagem pelo regulamento 8.3.4) —, mas o número do Sleeper agora está medido, não suposto.
8. **⚠️ A fantasma NÃO tem slot de IR**, enquanto a liga real tem (máx. 2). O runbook manda
   espelhar a liga real e o **D5 do [[OFF26-2]]** diz que **IR conta normalmente** no budget. Se a
   sheet contar IR e a sala não tiver a vaga, **as contagens de slot divergem** — **entra na mesma
   ressalva aritmética do D2**, e é um caso concreto de divergência, não hipotético.
9. **`league.settings.draft_rounds = 3`** enquanto **`draft.settings.rounds = 22`** — dois campos
   homônimos com valores diferentes em níveis diferentes. **A F2 deve ler `rounds` do objeto do
   DRAFT**, não `draft_rounds` da liga.
10. **`league.metadata.copy_from_league_id = "1316547584378048512"`** — a fantasma foi **criada por
    cópia da liga REAL**. Corrobora "config espelha a real" ([[OFF26-6]]) e explica o 3 WR.
11. `league.status = "pre_draft"`, `previous_league_id = null`, `keeper_deadline = "2"`.

##### O que este probe FECHA e o que segue ABERTO na spec D1–D7

| pendência | estado após o probe |
|---|---|
| **D7** — probe exige board populado | ✅ **EXECUTADO** na janela aberta; designações + valores lidos |
| **D1** — `league_id → draft_id` nunca exercitado | ✅ **FECHADA** — funciona, dois caminhos |
| **D1** — modo de falha "trava em LOADING" | ✅ **REFUTADO para a API** (404 limpo) |
| **§2 da F1** — o que a API expõe pré-draft | ✅ **RESOLVIDO** — designação, valor, jogador e roster |
| **D5** — classes de divergência | ⚠️ **AJUSTAR**: presença/valor/time auditáveis; **vaga NÃO** |
| **D2** — ressalva aritmética 22 × 8.3.4 | 🔲 **ABERTA** — lado Sleeper medido (22 = 10+12 BN, **sem IR**); falta o lado do regulamento |
| **D6** — ponte de owner | 🔲 **ABERTA e confirmada como bloqueio de validação** (11/12 `owner_id` nulos) |
| **D3** — `sleeper_player_id` na sheet | 🔲 **ABERTA** (decisão da F2) — mas o probe entrega o dado: id casa, **exceto DEF, que é sigla** |
| **[[OFF26-11]]** — `is_keeper` como discriminador | ⚠️ `false` **confirmado no payload pré-draft**; confirmação **pós-draft** segue pendente |

**Estado ao fim do probe:** board **intacto** (24 designações, 3 times), draft **não iniciado**
(`status: pre_draft`), **nenhuma escrita**, nenhum reset. **A janela do D7 continua aberta** — e
continua fechando no próximo RESET DRAFT.

**Modelo recomendado p/ a próxima fase:** a F2 do OFF26-4 está **desbloqueada do lado da leitura**.
O que ainda a limita é **validação** (D6, placeholders), não **construção**.

---


### OFF26-7 — Dry run end-to-end da intertemporada
🔲 **Registrado 16/06/2026** — MAN-OFF26-6-7-REG — Prioridade **Alta** — **ensaio geral
operacional (não-código)**

**Descrição:** ensaio geral do **processo inteiro encadeado** em ambiente de teste,
exercitando a cadeia completa: **rookie draft de teste → import (OFF26-3) → ESPN
parcial+definitivo (E4-a) → janela selada (OFF26-1) → late drop pós-lock (OFF26-10) →
keeper sheet (OFF26-2) → Cowork popula a liga fantasma permanente (OFF26-6) → auditoria
(OFF26-4) → FA auction de teste → import do resultado, separando keeper de arremate
(OFF26-3 + OFF26-11)**.

> **Emenda (02/08/2026 — MAN-OFF26-10-11-REG), dois ajustes na cadeia acima:**
> (1) **o rookie draft roda na liga real, não em liga fantasma** — a sala separada existe só
> para a **FA auction** (ver bloco EMENDA no registro do pacote); "Cowork monta a liga
> fantasma" virou "**popula**", porque a liga fantasma é **permanente** ([[OFF26-6]]) e o
> trabalho anual é só o board de keepers.
> (2) **duas etapas novas entraram na cadeia** — [[OFF26-10]] (late drop de 22/08, entre o lock
> e a sheet definitiva) e [[OFF26-11]] (importador separando keeper de arremate no import do
> resultado do auction). Ambas são **costuras**, exatamente o objeto deste dry run.

**Motivação:** cada item OFF26 tem validação própria, mas as **COSTURAS** entre eles nunca
foram exercitadas juntas: a keeper sheet sai num formato que o Cowork transcreve? a liga
montada bate com o que a auditoria espera ler? o import reconhece times/jogadores da liga de
teste? O ensaio valida o **formato de handoff entre etapas**, não a lógica interna de cada
peça (já coberta item a item).

**Escopo resumido:** exercitar a cadeia inteira em ambiente de teste com foco nas **interfaces
de handoff** entre módulos; registrar onde uma etapa produz algo que a seguinte não consome
como esperado.

**Relação OFF26-6 ⊂ OFF26-7:** OFF26-6 (Cowork monta) é **uma etapa** dentro do ensaio maior;
pode ser validada **antes e isolada**, mas também é exercitada **dentro** do dry run completo.

**Dependências:** só pode rodar **de verdade** depois que **OFF26-1, OFF26-2 e OFF26-4
existirem** (não se ensaia cadeia cujas peças centrais não foram construídas). OFF26-3 já está
✅; E4-a já existe.

**DECISÃO EM ABERTO (pendente do owner — não arbitrada):** OFF26-7 é um **gate único final**
antes da intertemporada real, **ou** roda **por etapas** conforme as peças (OFF26-1/2/4) ficam
prontas? Registrar a decisão antes de iniciar a F1 do item.

> **Nota registrada (06/08/2026, MAN-OFF26-10-SPEC) — transferência dos arremates para a liga
> real é MANUAL, por cada owner.** Os keepers **já estão** nos rosters reais; movem-se só as
> **adições novas** do leilão (~30–50 na liga toda — rotina de waiver). Linha no checklist
> pós-leilão da cadeia: **"cada owner adiciona seus arremates antes da semana 1; admin confere
> contra o import do Manager"**. Sem item novo — é passo operacional deste dry run/checklist.

---

### OFF26-8 — Cowork aplica os cortes no roster real do Sleeper
🔲 **Registrado 16/06/2026; ESVAZIADO PELO REDESENHO DE 06/08/2026 (MAN-OFF26-1-ETAPA2) —
Prioridade Média → BAIXA** — MAN-OFF26-8-REG — **capability operacional (NÃO é código do
Manager)**

> **Emenda (06–07/08/2026): este item perdeu quase todo o objeto.** Os cortes de 20/08 passam a
> ser feitos **pelos próprios owners, direto no Sleeper** — não existe mais "lista de cortes
> revelada pelo Manager" para o Cowork aplicar. **Sobra um resíduo, e ele é MANUAL por decisão
> do owner:** a **execução dos drops revelados pela urna** em 22/08 (U7 do [[OFF26-10]]) —
> poucos drops (**no máximo 1 por time**), feitos pelo owner/admin, com **conferência do admin**
> de que sumiram dos rosters antes do sync final. **Não há automação a construir aqui**; se
> algum dia voltar, é sobre a lista da urna, não sobre a janela grande.

**Descrição:** a partir da **lista de cortes** revelada pelo OFF26-1 (janela selada),
um agente **Cowork + Claude in Chrome** dirige a UI do Sleeper para **dropar os jogadores
cortados** do roster real de cada time. O OFF26-1 produz a lista auditável de cortes mas
**não os executa em lugar nenhum**; esta é a peça que efetiva esses cortes no Sleeper.

**Motivação:** a API do Sleeper é **read-only** — o Manager nunca escreve lá. Mexer no
roster real (dropar jogadores) só é possível **dirigindo a UI pelo navegador**, mesma
natureza operacional de OFF26-5 (runbook) e OFF26-6 (PoC) — itens `(op)` fora do código
do Manager. Sem esta capability, os cortes revelados pela janela selada ficariam órfãos
entre "decidido no Manager" e "aplicado no Sleeper".

**Escopo resumido:** a partir da lista de cortes do OFF26-1, roteiro operacional do
agente Cowork para dropar cada jogador cortado do roster real do time correspondente na
UI do Sleeper. Registro apenas — sem implementação.

**Dependências:** depende do **OFF26-1** (fonte da lista de cortes selada/revelada).
Conceitualmente próximo de **OFF26-5/OFF26-6** (mesmo procedimento Cowork supervisionado
pelo navegador).

**Relação OFF26-8 ⊂ OFF26-7:** é um **subconjunto operacional** do dry run E2E — entra como
a etapa "aplicar cortes no Sleeper" da cadeia. **Irmão de OFF26-6** (mesma natureza:
validação/procedimento operacional não-código que dirige a UI do Sleeper).

---

### OFF26-21 — Motor legado de `/cuts` perdeu a última função
🔲 **Registrado 07/08/2026 (MAN-OFF26-10-SMOKE)** — Prioridade **Baixa** — **resíduo virado item**,
no precedente do MAN-OFF26-4-SLOTS

**O que é.** O bloco **Admin** da tela `/cuts` (abrir/fechar janela · lock + revelação · suprir por
time) ficou vivo na aposentadoria da porta (MAN-OFF26-1-ETAPA2) por **uma razão explícita e
registrada na época**: era, naquele momento, **o único produtor de keeper sheet** —
`_build_keeper_sheet` exigia um snapshot canônico, e removê-lo antes da F2 deixaria a liga sem
sheet se a F2 escorregasse.

**Por que virou item.** O **U7 tirou essa função dele**: a sheet nasce do sync e não olha mais para
`CutWindowAudit`. O bloco admin passou a ser **motor sem consumidor** — e, pior, é a única porta na
UI capaz de abrir a janela grande por engano durante a urna (hoje mitigado por rótulo "legado" e
por aviso na tela, não por trava).

**O que NÃO muda com a remoção (e é por isso que a prioridade é Baixa):** as **rotas** de
declaração legadas continuam necessárias — são o **motor que a urna reusa** e a **rede de
regressão** da hierarquia owner > admin (7 testes). O que se discute aqui é **a tela**, não o
mecanismo.

**Escopo quando for feito:** remover o bloco admin de `templates/cuts.html` (mantendo a página como
explicação do fluxo), decidir o destino do `POST /api/cuts/admin/open` (a única porta que liga
`cuts_window_open`) e conferir que a suíte da janela segue verde sem tocar em lock/hash/reveal.

**Cross-refs:** [[OFF26-1]] (de onde veio, e por que ficou), [[OFF26-2]] (o U7 que o esvaziou),
[[OFF26-10]] (a urna, que é a porta única de verdade).

---

### OFF26-22 — A auditoria de keepers audita sheet PROVISÓRIA como se fosse definitiva
⚠️ **CORRIGIDO 08/08/2026 (MAN-OFF26-22) — aguardando conferência em produção.** Registrado no
mesmo dia pelo Passo 0 do MAN-OFF26-11-F2 — Prioridade **Média**

#### Correção (08/08/2026, MAN-OFF26-22)

**Decisão de produto do owner: opção (b) — rodar e DESQUALIFICAR o veredito.** A execução sobre
sheet provisória **tem valor** (a auditoria roda 3× ou mais na janela de 20–24/08, e divergências
achadas cedo são divergências corrigidas cedo); o que ela não pode é responder *"posso abrir o
leilão?"*. Três estados no lugar de dois:

| sheet | veredito | `gate_qualified` |
|---|---|---|
| **DEFINITIVA** | `liberada` / `bloqueada` — **idêntico ao de hoje** | `True` só em `liberada` |
| **PROVISÓRIA** | **`nao_qualificada`** — relatório completo, divergências listadas, *"ABERTURA LIBERADA" impossível* | sempre `False` |
| **indisponível** | `bloqueada` por falta de insumo, com a causa real prefixada | sempre `False` |

**Onde a mudança mora:** só na **camada de leitura** (`keeper_audit.build_sheet` + a nova
`keeper_audit.qualify`), que roda **em volta** do núcleo. O núcleo puro, o formato de sheet que ele
consome e as fixtures congeladas estão **intactos** — os 34 testes passam **sem uma edição**.

⛔ **O carimbo viaja por fora da estrutura que o núcleo lê:** `build_sheet` o entrega na chave
`stage_meta`, e `run_audit` **remove** essa chave antes de chamar `audit()`. Há teste que espiona a
chamada e falha se `stage_meta` chegar ao núcleo, e outro que falha se a string `stage` aparecer no
corpo de `audit()`.

⛔ **Nenhuma segunda definição de "definitiva":** `_stage_meta` **consome** o `stage` que a fonte já
emite. Há teste que passa um carimbo cujos timestamps "pareceriam" definitivos com `stage:
provisoria` e exige que valha o da fonte.

##### Passo 0 — verificação de terreno

1. ✅ **Gate morto, confirmado.** `routes/cuts._build_keeper_sheet` devolve `"revealed": True`
   **e** `"available": True` **hardcoded** (linhas 480-481) — o `if not raw.get("revealed")` de
   `build_sheet` nunca dispara desde o U7.
2. ✅ **Estágio descartado na montagem, confirmado.** O `build_sheet` antigo devolvia apenas
   `revealed`, `season`, `lock_timestamp` e `teams`: `stage`, `stage_label`, `sync_timestamp`,
   `late_drop`, `available` e `source` morriam ali.
3. ⚠️ **Premissa do prompt ajustada:** *"sheet ausente permanece com o comportamento atual"* — não
   havia comportamento atual a preservar, porque o ramo era **inalcançável** (`available`
   hardcoded). Ele foi **revivido com uma condição que de fato dispara**: `available` da fonte **E**
   pelo menos um time na sheet. Hoje isso significa "nenhum time cadastrado".
4. ⚠️ **Por que o código morto sobreviveu ao U7:** os 34 testes exercem `audit()` **diretamente**,
   com fixtures — **nenhum** deles chama `build_sheet` ou `run_audit`. A camada de leitura estava
   **inteiramente sem teste**. É a causa estrutural, e ela some agora: `keeper_audit_stage_test.py`
   é o primeiro teste dessa camada.
5. ⚠️ **Resíduo NÃO corrigido (restrição):** a mensagem do `_no_input`, dentro do núcleo puro, ainda
   diz *"A janela de cortes ainda não foi revelada"* — obsoleta desde o U7 (a sheet não vem mais de
   janela nenhuma). Corrigi-la exigiria editar o núcleo. `qualify` **prefixa** a causa real, então o
   operador lê primeiro a frase correta; a obsoleta fica abaixo. Fica registrado como o que é.

##### Passo 0 — a decisão "provisória × definitiva" está replicada?

**Não. Um produtor, N leitores** — e o fix entrou como leitor.

- **Calculada em um único lugar:** `routes/cuts.py:440-445` — `revelação da urna + sync posterior`.
  Grep confirma: nenhum outro sítio reimplementa a regra.
- **Consumida** comparando com o literal `"definitiva"` em 4 sítios: `keeper_exclusion.py` (freeze e
  gate do import), `templates/keeper_sheet.html` (2×) e agora `keeper_audit.STAGE_DEFINITIVA`.
- **`templates/draft_import.html` apenas exibe** `stage_label`/`source_stage` — não decide nada.
- ⚠️ **Colisão de vocabulário, não de lógica:** `routes/league.py:82` fala em "selo PROV" e
  "ESPN **DEFINITIVA**" — é a **tabela ESPN**, outro eixo, sem relação com o estágio da sheet. Não
  confundir ao caçar réplicas.
- **Resíduo menor:** o literal `"definitiva"` está repetido nos 4 leitores. Uma constante
  compartilhada teria de morar no produtor (`routes/cuts.py`) ou no módulo de exclusão — ambos sob
  restrição nesta sessão. Registrado, não feito.

##### Validação (08/08/2026) — 25 testes novos (`keeper_audit_stage_test.py`)

| # | Validação | Resultado |
|---|-----------|-----------|
| V1 | sheet **provisória** (urna revelada, sem sync posterior) | relatório completo, divergências listadas, veredito **`nao_qualificada`**; o motivo cita **os dois carimbos** (quando revelou × qual é o sync) e o que falta |
| V2 | sheet **definitiva**, mesmo insumo | relatório **idêntico campo a campo** ao de antes; as únicas chaves novas são `sheet_stage` e `gate_qualified` |
| V2b | contraste com o **núcleo real** (cenário coerente montado no teste — nenhuma fixture congelada produz `liberada`) | definitiva → **`liberada` + gate**; provisória → **`nao_qualificada`**, com **as mesmas 0 divergências**. Só a autoridade muda |
| V3 | sheet **ausente** (zero times) | bloqueio por falta de insumo **revivido**, com a causa real prefixada; **não** se confunde com provisória |
| V4 | suítes | núcleo da auditoria **34/34 sem editar teste nem fixture** · `salary_engine` **54/54** · exclusão **36/36** · `late_drop` 64 · `janela` 22 · `cap_regua` 14 · `contract_year` 20 · `trilha_fa_proj` 17 · **novos 25** → **286 verdes** |
| V5 | liga fantasma real, só `GET` | `/admin/keeper_audit` **200**, `draft_id` derivado (`1389755381567213568`, `pre_draft`, **24 designações**), sheet **PROVISÓRIA** (urna não revelada), veredito **`nao_qualificada`**, `gate_qualified: false`, "Abertura liberada" **ausente** do HTML. Board intacto |

> **Nota:** a suíte do `salary_engine` são **54** testes, não 48 (o número do prompt vinha
> desatualizado desde o OFF26-18).

⛔ **O que falta para ✅:** conferência em **produção** — abrir `/admin/keeper_audit` no ar e ver o
selo PROVISÓRIA + o veredito de conferência antecipada, e o owner confirmar o hash live (PROC1).
A conferência com sheet **DEFINITIVA** só é possível a partir de 22/08.

**Arquivos:** `keeper_audit.py` (camada de leitura), `keeper_audit_stage_test.py` (novo),
`templates/keeper_audit.html`, `improvements.md`, `manager_devplan.md`, `CLAUDE.md`.

---

##### Registro original (o achado)

**O que é.** `keeper_audit.build_sheet` ainda abre com o gate herdado da origem antiga:

```python
raw = _build_keeper_sheet(season)
if not raw.get("revealed"):
    return {"revealed": False, "season": season}
```

Desde o **U7** ([[OFF26-2]], 07/08/2026) `_build_keeper_sheet` devolve **`revealed: True`
incondicionalmente** — a chave passou a significar "há sheet utilizável", e foi preservada
justamente para não quebrar o contrato que o núcleo puro do [[OFF26-4]] lê. Consequência: **este
ramo nunca dispara**, e com ele morreu o único bloqueio da auditoria por falta de insumo.

**Por que importa.** A auditoria é o **gate de abertura do leilão**, e hoje ela roda igual sobre uma
sheet **PROVISÓRIA** (late drop não revelado, ou revelado e não sincronizado) e sobre a
**DEFINITIVA**. O veredito "liberada" sobre uma sheet provisória é uma **liberação sobre dado que
ainda vai mudar** — e o estágio existe, está calculado, e simplesmente não chega até ela
(`build_sheet` descarta `stage`/`stage_label`/`sync_timestamp`/`late_drop`).

**Nota:** o importador do [[OFF26-11]] **não** depende disso — ele lê o selo direto de
`_build_keeper_sheet` e recusa congelar lista provisória. O gap é **da auditoria**.

**Escopo quando for feito:** decidir se `stage` vira insumo do veredito (bloqueio duro, aviso, ou
só exibição no meta) e propagá-lo por `build_sheet` sem alterar o formato que o núcleo puro
consome — o núcleo e as **fixtures congeladas** (34 testes) não podem mudar de forma.

**Cross-refs:** [[OFF26-4]] (a auditoria), [[OFF26-2]] (o U7 que reescreveu a origem e deixou o
resíduo), [[OFF26-11]] (onde o achado apareceu).

---

### OFF26-11 — Importador distingue keeper de arremate novo
⚠️ **F2 IMPLEMENTADA (08/08/2026, MAN-OFF26-11-F2) — aguardando o smoke real do leilão de 24/08.**
Decisão de produto arbitrada em 06/08 (opção A — Manager é fonte única; sheet como lista de
exclusão) — MAN-OFF26-10-11-REG → **-SPEC** → **-F2** — Prioridade **Alta** (caminho crítico
**24/08**)

#### F2 — implementação (08/08/2026, MAN-OFF26-11-F2)

**Onde o discriminador nasceu:** módulo próprio **`keeper_exclusion.py`**, no molde do
`salary_engine`/`keeper_audit` — **núcleo puro** (`build_index` / `classify_pick` /
`compute_exclusion_hash`: sem DB, sem rede, sem Flask) + camada de IO. **Nenhuma segunda definição
de "quem é keeper"**: a lista vem de `keeper_audit.build_sheet` (o produtor que já enriquece a
sheet com `sleeper_player_id`) e o selo provisória × definitiva vem de
`routes.cuts._build_keeper_sheet` (a fonte única do estágio). O importador só **consulta**.

**Regra única:** pick cujo jogador consta na lista **para o mesmo time do pick** → keeper, não
ingerido. Consta para **outro** time → pendência. Não consta → arremate.

**O congelamento (a decisão dentro da margem que o prompt delegou).** Mecanismo escolhido:
**snapshot explícito com hash**, gravado em `AppConfig["keeper_exclusion_frozen"]` por ato de
admin (`POST /api/draft_import/exclusion/freeze`), recusado enquanto a sheet for PROVISÓRIA ou
houver keeper sem `sleeper_player_id`; re-congelar exige justificativa (molde M8). Descartadas:
**derivar ao vivo** (é o bug — contaminação), **gatear por carimbo de sync** (recusa o import
justamente quando ele é correto, e não distingue o sync do drop do sync que trouxe arremates) e
**snapshotar automático no 1º preview** (congela sem que ninguém tenha declarado o momento — se o
1º preview vier depois da contaminação, congela o erro).
**O que NÃO cobre (declarado, não mitigado):** congelar **tarde** (depois de owners já terem
readicionado arremates) produz lista contaminada — a mitigação é operacional (o snapshot carrega
`sync_timestamp` + `frozen_at`, a tela os exibe, o runbook fixa o momento); keeper que o board não
designou é matéria da auditoria [[OFF26-4]], que roda antes; e um sync tardio pode virar o selo
para DEFINITIVA sem que os drops tenham sido executados — quem prova isso é o operador.

**Bloqueios (nunca degradar para "ingerir tudo"):** sheet indisponível, PROVISÓRIA, não congelada
ou congelada de **outra season** bloqueiam o preview do modo auction, cada uma com mensagem e
`exclusion_state` próprios. **Pendências** (keeper de outro time · pick sem `player_id` · roster
não mapeado a time local) **bloqueiam a confirmação e não têm caminho de resolução** — de
propósito: são exatamente os casos em que o importador precisaria arbitrar de quem é o jogador.

**Escopo por modo:** tudo isso é **exclusivo do modo auction**. O linear (rookie draft na liga
real) não consulta a lista, não bloqueia e mantém "roster não mapeado" como `unmatched` resolvível.

##### Passo 0 — o que o terreno contradisse (premissas do prompt aferidas contra o código)

1. ⛔ **REFUTADA — "o caso canônico só precisa não ser tratado como continuidade".** Ele **não era
   ingerível pela UI**: `player_lookup.find_player_by_sleeper_id` filtra `is_dropped=False`, então
   o jogador dropado na janela cai em `unmatched` com causa "jogador dropado no banco" — e o
   `<select>` do template só oferecia **Pular** e **Criar novo**. A API já aceitava
   `resolutions[sid] = <player_id>`, mas nada na tela o expunha; "criar novo" **duplicaria** o
   Player com o mesmo `sleeper_id` e perderia o histórico. **Corrigido nesta F2:** o preview passa
   a devolver `suggested_player_id`/`suggested_contract_year` para essa causa e a tela oferece
   *"Reativar <nome> (ano 1)"*. Sem isso a validação do caso canônico ($50 → ano 1) era impossível.
2. ⚠️ **PARCIAL — "consumir o produtor já existente da sheet enriquecida".** `keeper_audit.
   build_sheet` produz os keepers com `sleeper_player_id` **mas descarta** `stage`, `stage_label`,
   `available`, `source` e `late_drop` — repassa só `revealed`, `season`, `lock_timestamp` e
   `teams`. Como está, o produtor **não permite** distinguir provisória × definitiva (requisito de
   bloqueio). Solução tomada **sem tocar em nada guardado por restrição**: `keeper_exclusion` lê os
   **dois** produtores (o enriquecido para os keepers, `_build_keeper_sheet` para o selo). Custo: a
   sheet é montada duas vezes num caminho de admin usado uma vez por temporada. A alternativa
   (passthrough aditivo em `build_sheet`) foi descartada por encostar na restrição "não alterar o
   payload consumido pelo núcleo da auditoria".
3. ⚠️ **ACHADO LATERAL — código morto com efeito de gate.** `keeper_audit.build_sheet` ainda tem
   `if not raw.get("revealed"): return {"revealed": False}`, mas desde o U7 `_build_keeper_sheet`
   **sempre** devolve `revealed: True`. Consequência: **a auditoria [[OFF26-4]] nunca mais bloqueia
   por "sem sheet", e o selo PROVISÓRIA não a bloqueia** — ela audita a sheet provisória como se
   fosse definitiva. Não tocado aqui (é superfície da auditoria, sob restrição); **registrado como
   resíduo** — ver [[OFF26-22]].
4. ✅ **CONFIRMADA — `is_keeper` não discrimina.** Leitura ao vivo de 07/08/2026 (só `GET`):
   `league_id 1389725099556372481` → `draft_id 1389755381567213568` derivado, **24 designações**,
   totais **$148 / $95 / $60**, **`is_keeper: false` em 24/24**. ⛔ **Mas o draft está em
   `pre_draft`** — a confirmação **pós-draft continua NÃO OBSERVADA**, e não foi forçada (rodar o
   draft é escrita na plataforma, ato do owner). O discriminador **não lê** o campo: há teste que
   falha se a string `is_keeper` aparecer no corpo do módulo.
5. ✅ **CONFIRMADAS:** `metadata.amount` é string (`"40"`); `record_acquisition` é porta de
   contrato ano 1 (`player.contract_year = 1`, `models.py:385`); identidade só por `sleeper_id` em
   todo o caminho do importador.
6. ℹ️ **`salary_engine_test` são 54 testes, não 48** — o número 48 no prompt e no `CLAUDE.md` estava
   desatualizado desde o OFF26-18.

##### Passo 0 — o que o importador já tinha e a spec não mencionava

- **`acquisition_type` é binário por `dtype == "linear"`**: qualquer draft **não-linear** (inclusive
  `snake`) cai em `auction_draft` e passa a consumir a lista de exclusão. Coincide com os dois modos
  reais da liga; registrado porque não é o mesmo que "gatear em `type == 'auction'`".
- **Store ESPN de rookie (E2)**: `store_espn_adjusted`/`projected_salary` no preview de unmatched —
  preservado intacto.
- **Idempotência por `event_ref`**: keeper excluído **nunca gera `event_ref`**, logo a idempotência
  não o alcança — se um keeper tivesse sido ingerido por engano antes, a exclusão **não desfaz**.
- **`_budget_alerts` somava tudo** — e no caminho novo isso seria **dupla contagem**: o keeper já
  está no roster corrente (base da simulação) e entraria de novo como pick adicionado. Com a
  exclusão, `matched` já vem sem keepers e o alerta passa a somar **só arremates**, sem mudança de
  fórmula. Medido: keeper $40 + arremate $30 no mesmo time → folha simulada **$73** (base $43 +
  arremate $30), bid máximo **$109**; a dupla contagem daria folha **$113**.
- **Resolução keyed por `sleeper_player_id`, não por `pick_no`** (template e `confirm`): dois picks
  do mesmo jogador colidiriam na mesma resolução. Latente, não alcançado por esta entrega.
- **`skip` com justificativa** continua sendo o único pulo — e é **declarado**, não silencioso.

##### Passo 0 — réplicas da lógica (a pergunta explícita do prompt)

Leitura de picks do Sleeper vive em **3 módulos**, com **coerções divergentes do lance**:

| sítio | papel | coerção de `metadata.amount` |
|---|---|---|
| `routes/draft_import.py` (`_read_draft`) | import (**escreve**) | `float(...)`, fallback **1.0** |
| `keeper_audit.py` (`fetch_board`) | board da fantasma (read-only) | string crua → `_to_int(...,0)` |
| `sync_sleeper.py` (`_collect_draft_events`) | backfill F8 de PlayerHistory | `int(...)`, fallback **None** |

**Três fallbacks diferentes para lance ausente (1.0 / 0 / None).** Não unificados: seria mudança de
comportamento em `sync` e na auditoria, ambos fora do escopo e sob restrição. Já era o achado P6 do
probe de 03/08 (candidato a helper único, espírito do [[F10]]) — **segue aberto**.

**Classificação de pick** (linear × auction) existe **só** no importador; `sync_sleeper.
_classify_draft` classifica *drafts*, não picks — vocabulário parecido, propósito distinto.
**Resolução de identidade**: `find_player_by_sleeper_id` no importador, `players_by_sid` inline no
sync (2 sítios), `board_by_sid` no núcleo da auditoria — **nenhum casa por nome** no caminho do
importador. **O fix NÃO precisa alcançar sync nem auditoria:** o sync não escreve salary/contract e
a auditoria é read-only; só o importador cria contrato.

##### Validação (08/08/2026) — 36 testes novos (`keeper_exclusion_test.py`), 261 no total

| # | Validação | Resultado |
|---|-----------|-----------|
| V1 | keeper do mesmo time nos picks | **0 escritas**; `salary`/`contract_year`/`contract_start_season`/`acquisition_type`/`is_dropped` + contagens de `SalaryHistory`/`AuctionLog` **idênticos** antes/depois |
| V2 | caso canônico **$50** (dropado → recomprado pelo mesmo time) | `contract_year` **3 → 1**, salário **$50**, `is_dropped` **True → False**, +1 `SalaryHistory` +1 `AuctionLog` pela porta canônica |
| V3 | keeper de **outro** time entre os picks | **pendência**, confirm **400**, motivo nomeado (`keeper_de_outro_time`, com o time da sheet); **nem o arremate válido do mesmo lote entrou** |
| V4 | DEF com **sigla** (`"LAR"` keeper / `"SEA"` arremate) | classificação correta, sem coerção, **sem falso keeper**; `"SEA"` cai em unmatched com a causa DST de sempre |
| V5 | sheet **provisória** × **ausente/não-congelada** | import bloqueado com **mensagens distintas** (`provisoria` / `nao_congelada` / `season_errada`); **0 escritas** |
| V6 | **contaminação** — arremate readicionado pelo owner e capturado por sync | a sheet **ao vivo** passa a listá-lo como keeper, **a congelada não**: o arremate **continua sendo ingerido**, contrato ano 1 |
| V7 | reimport do mesmo draft | **0 criados**, 1 já importado, contagens inalteradas |
| V8 | **regressão do modo linear** — rookie 2025 real (`1224848075617484800`), cópia temporária do DB | preview do código novo **idêntico ao do HEAD** em todos os campos (33 matched / 3 unmatched / causas / salários / alertas); **0 escritas** |
| V9 | preview não escreve | contagens de `Player`/`SalaryHistory`/`AuctionLog` iguais antes/depois, em 2 execuções |
| V10 | alerta de budget | soma de arremates **$30** × base (roster corrente) **$43** → folha **$73**, bid máximo **$109**; dupla contagem daria **$113** |
| V11 | suítes | `salary_engine` **54/54**, `keeper_audit` **34/34**, `late_drop` **64/64**, `janela_ensaio` **22/22**, `cap_regua` **14/14**, `keeper_exclusion` **36/36** (+ `contract_year` 20/20, `trilha_fa_proj` 17/17) |
| V12 | leitura real da fantasma (só `GET`) | `draft_id` derivado do `league_id`; **24 designações**, `is_keeper` **false** em 24/24; **draft em `pre_draft`** → **pós-draft NÃO OBSERVADO** |

⛔ **O que o smoke de 24/08 ainda precisa provar** (por isso ⚠️ e não ✅): que o board pós-leilão
real traz keepers e arremates na mesma lista de picks e que a exclusão os separa **com os 12 times
de verdade**; que o congelamento aconteceu **no momento certo** do calendário; e o que os picks
**pós-draft** de fato expõem sobre keeper.

**Arquivos:** `keeper_exclusion.py` (novo), `keeper_exclusion_test.py` (novo),
`routes/draft_import.py`, `templates/draft_import.html`, `templates/keeper_sheet.html`,
`runbook_urna_late_drop.md`, `CLAUDE.md`.

---

##### Registro original (antes da F2)

**Descrição:** os keepers **precisam** estar designados no board da liga fantasma — **não é
opcional**: o Sleeper não tem cap por time, e o cap individual **emerge** dos salários dos
keepers consumindo o budget global do auction ([[OFF26-6]]). Logo, quando o auction rodar, os
picks do draft conterão **keepers e arremates misturados**. O importador [[OFF26-3]] escreve
pela **porta canônica de aquisição** (`record_acquisition`), que é porta de **contrato ano 1**
— se ingerir um keeper, **zera a idade de contrato** de um jogador que **nunca saiu do time**.

**Motivação:** **dano silencioso**, com efeito visível só **anos depois**, na renovação (o
contrato de 4 anos reinicia a contagem). Nada no cap do ano corrente denuncia o erro.

**Caso canônico (owner):** jogador com contrato de **$50** é dropado na janela, vai a leilão e é
**recomprado pelo mesmo time por $50**. **Valor idêntico, natureza diferente** — o contrato
antigo **morreu** e nasceu um **contrato ano 1**. Tratar como continuidade é o erro simétrico:
perde-se a distinção nos dois sentidos (keeper tratado como aquisição **e** re-arremate tratado
como continuidade).

**Por que o cenário nunca foi exercitado:** o importador foi validado contra os **drafts reais
de 2025**, cujas salas **não tinham keeper designado no board**. O caminho
board-com-keepers é **novo** em 2026.

**Questão empírica pendente (destino de probe, NÃO suposição):** os picks pós-draft vêm marcados
de forma que permita **separar keeper de arremate** (ex.: flag `is_keeper` / `metadata` no
payload de `/draft/{id}/picks`), ou o discriminador terá de vir da **keeper sheet do próprio
Manager**, usada como **lista de exclusão**? Mesmo probe que o [[OFF26-4]] aguarda (§2 da sua
F1: **nada no código lê o estado pré-draft** hoje).

##### INDÍCIO FORTE — `is_keeper: false` na designação (02/08/2026, experimento manual)

> **Registrado como indício, NÃO como fato assentado.** A verificação definitiva é o que os picks
> expõem **pós-draft**, e isso **ainda não foi observado** — a liga fantasma está em estado de
> teste, com o draft não rodado.
>
> ⚠️ **PRÉ-CONDIÇÃO — atualizada em 02/08/2026 (MAN-OFF26-RUNBOOK-REG-PT2):** o board voltou a
> ficar **populado** (Team 3/4/5, dados de teste da 2ª execução do Cowork), então **existe alvo
> outra vez**. Mas confirmar este indício exige o estado **pós-draft**: é preciso **rodar um draft
> de teste sobre o board populado**, e fazê-lo **antes do próximo RESET DRAFT** (já pendente), que
> zeraria o alvo de novo **e trocaria o `draft_id`**. Pré-condição da diagnose, não passo interno
> dela. Identificadores da sala — e o aviso de que o **`draft_id` muda a cada reset** — no bloco do
> pacote OFF26 e na seção do [[OFF26-4]].

A operação interna disparada ao **designar keeper no board** carrega o campo **`is_keeper` com
valor `false`**: o Sleeper trata a designação como **pick forçado de leilão**, não como keeper.
**Indício corroborante:** a UI **toca o som de lance vencedor** ao designar.

**📈 Reforço de evidência (MAN-OFF26-4-PROBE / -REFINE-PT2, 03/08/2026):** o probe read-only leu as
**24 designações pré-draft pela API** e **todas trazem `is_keeper: false`**. O indício deixa de
apoiar-se só na operação interna observada na UI: **está no payload**. **Continua NÃO sendo a
confirmação definitiva** — essa é **pós-draft** e ficou **fora do escopo** do probe executado.

**Se o indício se confirmar pós-draft, a questão empírica acima já tem resposta:** o campo **não
serve de discriminador**, e o discriminador terá de vir da **keeper sheet do Manager como lista de
exclusão**. Isso **inclina** — sem decidir — a decisão em aberto abaixo para o ramo "Manager é
fonte única da verdade", porque o outro ramo (reconciliar os dois lados) pressupõe que o Sleeper
tenha algo próprio a dizer sobre quem é keeper. **Não arbitrar antes do probe pós-draft.**

**Escopo resumido:** registro apenas. Definir como o importador reconhece, no payload do draft
da liga fantasma, o que é arremate novo (contrato ano 1) e o que é keeper (contrato em
andamento, a **não** re-criar).

**✅ DECISÃO ARBITRADA PELO OWNER (06/08/2026, MAN-OFF26-10-SPEC): opção A — Manager é fonte
única da verdade.** No import pós-leilão, a **keeper sheet definitiva** (a reemitida pela urna,
U7 do [[OFF26-10]]) é **lista de exclusão**: o importador [[OFF26-3]] ingere **apenas os
arremates**. **Keeper encontrado nos picks é ignorado por definição** — a garantia de que o
board confere com a sheet é a **auditoria [[OFF26-4]], que roda ANTES do leilão**. **Sem
reconciliação pós-leilão** — o ramo "segunda auditoria" morre (pressupunha que o Sleeper tivesse
algo próprio a dizer sobre quem é keeper, e o indício `is_keeper:false` aponta que não tem).
A decisão está **fechada como decisão**; **nenhum código neste registro** — o discriminador é a
sheet, que o importador passa a **receber na F2 do item** (escopo separado, prompt próprio).

**Dependências:** depende do **[[OFF26-3]]** (✅ — é a porta que ingere) e da **keeper sheet
definitiva pós-urna** ([[OFF26-10]] U7). O probe pós-draft do `is_keeper` deixa de ser
**bloqueante da decisão** (já arbitrada) — permanece útil como confirmação na F2. Entra como
**etapa do [[OFF26-7]]** (import do resultado do auction). Toca `record_acquisition` **apenas na
leitura** (o que se decide ingerir), não na porta em si.

---

### OFF26-12 — Keeper em IR ocupa vaga de roster? (era: "conta na reserva de $1 da 8.3.4?")
🔲 **Pendente — DECISÃO DE LIGA EM REVISÃO** — Prioridade **Alta**

> ## ↩️ REABERTO em 20/08/2026 (`MAN-OFF26-12-UX31-REG-REVERTE`)
>
> **O encerramento da sessão anterior (`MAN-OFF26-12-UX31-REG-FECHA`) foi PREMATURO e está
> revertido.** O owner havia instruído, **antes** daquela sessão, que **com o entendimento da regra
> de IR ainda em revisão os dois itens ficam EM ANÁLISE** — não encerrar, não reescrever sob a
> leitura provisória. O prompt executado era **anterior a essa instrução e a contrariou**.
>
> ⛔ **Nada neste item está fechado.** Não há decisão de liga vigente sobre se o jogador em IR ocupa
> vaga de roster. As três leituras que o dia produziu seguem **todas em aberto**.
>
> ⚠️ **A premissa que sustentava o encerramento é ela própria suspeita.** O encerramento apoiou-se
> em promover a medição do **draft fake** (feita no **board do leilão**) a **régua universal**. A
> análise posterior levanta que **board do draft** e **limite de roster na temporada** são
> superfícies distintas, que podem ter réguas legitimamente diferentes — ver a **pergunta aberta**
> registrada no [[UX31]]. ⛔ **Isso é hipótese a verificar, não conclusão.**

**O que permanece válido e não está em disputa:**

- **A medição do draft fake é fato** (20/08/2026, jogador verificado **J. Higgins**): no **board do
  draft** o Sleeper conta o keeper em IR como ocupante de lugar de roster. ⚠️ **Escopo declarado:
  board.** Não houve medição sobre o limite de roster **na temporada**.
- **A folha salarial não está em disputa em nenhuma leitura**: o jogador em IR sempre contou e
  continua contando no cap ([[OFF26-16]]).
- **Nenhuma sessão de IR desta data produziu código, cálculo ou template** — as três foram
  docs-only. O sistema está exatamente onde estava.

---

⚠️ **TUDO O QUE SEGUE, ATÉ O FIM DA SEÇÃO, É REGISTRO HISTÓRICO PRESERVADO VERBATIM.** O bloco
imediatamente abaixo é o **encerramento de 20/08 — REVERTIDO por esta sessão**; o ✅ e a palavra
"final" que ele carrega **não valem**. Depois dele vem a decisão intermediária e a diagnose F1,
já rotuladas como superadas na época. ⛔ **Nada aqui é regra vigente — é trilha.**

*(Nota estrutural desta reintegração: o título `###` duplicado do registro arquivado foi suprimido
para não criar duas seções com o mesmo ID no ativo. O texto do registro começa intacto na linha
seguinte.)*

✅ **Encerrado 20/08/2026 (MAN-OFF26-12-UX31-REG-FECHA) — ZERO código** — Prioridade **Alta**
(a que o owner atribuiu em 20/08 antes do desfecho; preservada como registro do peso que o item teve)

> ## DECISÃO FINAL DA LIGA — 20/08/2026: **manter a régua atual. Não mudar nada.**
>
> **Jogador em IR ocupa vaga de roster normalmente**, exatamente como a plataforma opera. A régua
> vigente no cálculo de budget **já é essa** — logo o item **fecha sem produzir uma linha de código**.
>
> **Motivação declarada pelo owner:** simplicidade, e **facilitar a execução do script de população
> da liga fantasma** — o caminho de execução do leilão permanece a liga fantasma com o script
> ([[OFF26-24]]); a alternativa discutida em liga **não foi adotada**.

**O percurso do dia — três estados, fechando no ponto de partida.** Registrado porque **sem ele a
decisão parece arbitrária e volta como discussão na próxima intertemporada**:

| # | estado | conteúdo |
|---|---|---|
| 1 | **Decisão inicial** (20/08, manhã) | IR conta no cap mas **não** consome vaga — a leitura **(b)** que este item registrava como opção |
| 2 | **Refinamento** | o discriminante seria o **estado no momento do leilão**: já em IR ⇒ não ocupa; lesionado **arrematado** ⇒ ocupa normalmente |
| 3 | **Medição de plataforma** (draft fake do owner, 20/08) | o Sleeper **não** distingue o keeper em IR no board — ele ocupa lugar **normal** de roster durante o draft. Jogador verificado: **J. Higgins** |
| 4 | **Decisão final** | **não mudar nada** — manter a régua como a plataforma opera |

⭐ **O que encerrou a discussão foi a medição, não a deliberação:** a vaga extra que a leitura (b)
concederia **não é exercível**. O board da fantasma é onde o leilão acontece de fato, e nele o keeper
em IR ocupa lugar como qualquer outro — conceder a vaga no Manager produziria um número que o owner
não conseguiria gastar. ⛔ **A divergência regra × plataforma está RESOLVIDA por adoção da régua da
plataforma** — não é assunto reabrivel por este item.

**Inalterado, e registrado para não reabrir:** o jogador em IR **sempre contou e continua contando na
folha salarial** ([[OFF26-16]]). A régua única de folha **nunca foi objeto deste item**, em nenhuma das
três leituras.

**Resíduo que sobrevive ao fechamento:** [[UX31]] — reescrito na mesma sessão, porque a decisão final
**inverteu o sinal** do sintoma que ele registrava. ⚠️ Sob a régua confirmada, o indicador divergente
é a **contagem de ativos que desconta o IR** ([[UX25]]/-b), e **não** o contador de vagas.

---

⚠️ **TUDO O QUE SEGUE É REGISTRO SUPERADO PELA DECISÃO FINAL DE 20/08/2026** — preservado
**verbatim** (decisão intermediária + diagnose F1 completa). Vale como trilha de como se chegou aqui,
**não como estado**. ⛔ Não citar como regra vigente.

🔲 **Pendente — EXECUÇÃO com decisão fechada** — Prioridade **Alta**, prazo **24/08/2026**
(repriorizado **Baixa → Alta** pelo owner em 20/08 — a grandeza alimenta o budget do leilão)

> **DECISÃO DE LIGA — 20/08/2026 (fechada).** *Jogador em IR conta no cap salarial, mas **NÃO**
> consome vaga de roster.* Isto resolve a ambiguidade que este item registrava em aberto desde
> 03/08: **venceu a leitura (b)** — keeper em IR fica **fora** de `(22 − keepers)` da 8.3.4.
>
> **O item muda de natureza:** deixa de ser *decisão de regra de liga pendente* e passa a ser
> *execução com decisão fechada*. O que falta é implementação, não deliberação.
>
> ⛔ **Não toca a régua de folha.** A metade "IR conta no cap" já está **inteiramente resolvida**
> por [[OFF26-16]] (`salary_engine.roster_salary`, folha única com IR) — e a guarda anti-réplica
> `cap_regua_test.TestSemReplicaDeFolha` permanece **intocada**, inclusive em recomendação.
>
> ⭐ **A metade que falta já está meio-implementada.** A contagem do [[UX25]]/[[UX25]]-b **já aplica
> a regra decidida** (limite = `MAX_ROSTER` ATIVOS, IR fora da conta, derivada no servidor). Este
> item é o **fechamento da metade que faltou** — hoje `empty_spots` (leitura (a)) e o indicador de
> ocupação (leitura (b)) convivem **na mesma barra sticky do cap projector**, contando diferente.


**A conferência que originou o item já está feita e fechou o D2:** as contagens de slots
**coincidem** — regulamento **22** (8.3.4: *"completar as 22 posições do roster … (22 − número de
keepers)"*), sala **22** (`roster_positions` e `draft.settings.rounds`), Manager **22**
(`MAX_ROSTER`) — e a fórmula da reserva é a mesma nos três. **Isto aqui é o resíduo.**

**A pergunta que a regra não responde.** O item **1.3** diz que os **2 IR "não são considerados no
total de 22"**. A **8.3.4** manda reservar $1 para cada `(22 − número de keepers)` e **não diz se
keeper em IR entra em "keepers"**.

| leitura | reserva p/ time com 20 não-IR + 2 IR | quem faz assim hoje |
|---|---|---|
| **(a) IR conta como keeper** | $0 (roster cheio: 22) | **Manager e Sleeper** |
| **(b) IR não conta como keeper** | **$2** (faltam 2 p/ completar as 22) | leitura literal do 1.3 |

**Magnitude:** **até $2** por time com IR. Hoje **3 times** têm IR preenchido na liga real.

**Causa:** o Manager passa **todos os não-dropados** para `draft_budget`
(`cuts._team_fa_budget`; `draft_budget` filtra só `is_dropped`), e o Sleeper conta o keeper em IR
porque **ele é designado no board** e ocupa uma das 22 rodadas.

**Efeito prático sobre a auditoria [[OFF26-4]]: NENHUM — não é relevante para o veredito.** Os dois
lados que a auditoria compara **concordam entre si**; não há como isto virar divergência falsa nem
verdadeira no relatório. **É margem entre as plataformas e o regulamento**, não entre os lados
comparados. Por isso a prioridade é **Baixa** apesar de tocar dinheiro.

**Registro historico de 03/08 - SUPERADO pela decisao de 20/08 (preservado como trilha):**

> *"Decisao em aberto (owner): vale (a) ou (b)? Se (b), o ajuste e descontar os jogadores em IR do
> `num_keepers` - mexe em `salary_engine.draft_budget`, porta canonica consumida por 3 sites
> (`cuts`, `draft_import`, `salary`), e exigiria F1 propria. Se (a), basta registrar a interpretacao
> no regulamento para nao reabrir."*
>
> *"Nao fazer nada e uma opcao defensavel: a diferenca e de ate $2 num budget de $200, e o
> enforcement real do teto e do Sleeper, que ja faz (a)."*

⚠️ **A liga escolheu (b) em 20/08.** A F1 prevista naquele texto é a **MAN-OFF26-12-REG-F1**
registrada abaixo. ⚠️ **O "3 times com IR" e o time-âncora "20 não-IR + 2 IR" da tabela acima são
de 03/08 e NÃO valem mais** — a medição ao vivo de 20/08 encontrou **2 times, com 1 IR cada, e
nenhum time em 22+2** (os cortes de 20/08 mudaram a composição). A tabela fica como ilustração da
aritmética, não como estado.

#### Diagnose F1 (MAN-OFF26-12-REG-F1, 20/08/2026 — read-only) — inventário, réplicas e impacto

**Insumos e limite declarado.** Composição de elenco e IR vieram do **Sleeper AO VIVO**
(`/league/{id}/rosters`, leitura às **20/08/2026 13:07 UTC**) — é a autoridade sobre roster e
`reserve`, e é o que o próximo sync gravará. ⚠️ **Não houve leitura do banco de PRODUÇÃO**
(`/data/dynasty.db` exige Shell do Render): os **salários** foram reconstruídos do banco local
(último sync **06/08**) mais **35 jogadores** ausentes dele, reconstruídos por `year1_salary`
(rookies do draft de 18/08). Consequência metodológica, e ela é favorável: **os deltas entre (a) e
(b) são EXATOS e independentes de salário** — a folha é idêntica nas duas leituras e cancela na
subtração — enquanto os **níveis absolutos** de `usable_draft_budget` são **indicativos**.

**1. Inventário de ocupação — qual filtro cada superfície aplica hoje.**

| superfície | grandeza | filtro | origem |
|---|---|---|---|
| `salary_engine.draft_budget` | `num_keepers`, `empty_spots`, `min_required_for_spots` | **(a)** — só `is_dropped` | núcleo puro |
| `routes/cuts._team_budget` / `_team_fa_budget` | Bid Máximo da keeper sheet | **(a)** (herda) | servidor |
| `routes/salary.compose_budget` | budget do projector, `/league`, `/team/<id>` | **(a)** (herda) | servidor |
| `POST /budget` → `budget.empty_spots` | "Spots vazios" da barra sticky | **(a)** (herda) | servidor |
| `POST /budget` → `roster.*` ([[UX25]]-b) | "X/22 ativos (+K IR) · cortar ≥N" | **(b)** — `is_on_ir` fora | servidor |
| `routes/league._build_team_card` → `slots` | "Slots livres" do card do Hub | **(a)** (herda) | servidor |
| `routes/league._build_team_card` → `active_count`/`cut_needed` | faixa de obrigação de corte | **(b)** | servidor |
| `/team/<id>` → `active_count`/`ir_count` | contagem de escalação | **(b)** | servidor |
| `routes/roster` → `active_players`/`ir_players` | composição da tela de roster | **(b)** | servidor |
| `routes/cuts._build_keeper_sheet` → `num_keepers`/`num_ir` | sheet (transcrição do board) | **(a)** + IR exibido à parte | servidor |
| `keeper_audit` → `len(keepers) > rounds` | aviso "não cabem na sala" | **(a)** (herda da sheet) | servidor |
| `routes/draft_import`, `routes/late_drop` | — | **nenhuma** derivação de ocupação | — |

⭐ **`empty_spots` é a ÚNICA grandeza de ocupação ainda na leitura (a)** — e tudo que é (a) na
tabela **herda dela**, direta ou indiretamente. Premissa do enunciado **confirmada**.

**2. Réplicas — a pergunta obrigatória, respondida com evidência.** ⭐ **Não há réplica no
cliente.** `empty_spots` e `cut_needed` chegam **ambos prontos do servidor**; o JS de
`cap_projector.html` só imprime (`proj-spots` ← `b.empty_spots`; `proj-roster` ← `d.roster`), e o
card do Hub é Jinja puro sobre campos já calculados. O `MAX_ROSTER` **não é hardcoded em lugar
nenhum do cliente** — vem no payload (`roster.limit`) ou do contexto. Uma varredura por
`empty_spots|num_keepers|MAX_ROSTER|cut_needed` em `templates/` e `static/` devolve **só sítios de
exibição**. **Conclusão: um fix na porta canônica `draft_budget` fecha o problema inteiro** — não
sobra réplica a perseguir. É o invariante [[F10]] pagando dividendo.

**3. Impacto medido ao vivo (20/08/2026 13:07 UTC) — N = ativos, K = IR.**

| time | N | K | `empty_spots` (a) | reserva (a) | `empty_spots` (b) | reserva (b) | Δ vagas | Δ bid |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Pitbull do Samba | 22 | 0 | 0 | $0 | 0 | $0 | 0 | $0 |
| 3 peat… of pain | 16 | 0 | 6 | $5 | 6 | $5 | 0 | $0 |
| Fazenda Pederasta | 20 | 0 | 2 | $1 | 2 | $1 | 0 | $0 |
| mongoloides | 24 | 0 | 0 | $0 | 0 | $0 | 0 | $0 |
| Cangaceiros da Colina | 19 | 0 | 3 | $2 | 3 | $2 | 0 | $0 |
| **Miller Time!** | 17 | **1** | 4 | $3 | **5** | **$4** | **+1** | **−$1** |
| AlexTheDawg | 15 | 0 | 7 | $6 | 7 | $6 | 0 | $0 |
| Trust The Process | 25 | 0 | 0 | $0 | 0 | $0 | 0 | $0 |
| Tropa do Jarra | 19 | 0 | 3 | $2 | 3 | $2 | 0 | $0 |
| achane | 18 | 0 | 4 | $3 | 4 | $3 | 0 | $0 |
| **rafaelferreirap** | 15 | **1** | 6 | $5 | **7** | **$6** | **+1** | **−$1** |
| ESPN FANTASY LEAGUE | 19 | 0 | 3 | $2 | 3 | $2 | 0 | $0 |

**Impacto total da mudança: 2 times, −$1 de bid em cada.** Os 10 times sem IR são **idênticos** nas
duas leituras (validação 4 satisfeita). ⚠️ **A magnitude de "$2" registrada em 03/08 não se realiza
hoje** — dependia de um time com 2 IR, e não existe nenhum. O teto continua sendo $2 por time.

**4. Efeito de sinal candidato — `cannot_fill_roster` do Miller Time!.** Com a folha reconstruída em
**$196**, a flag `cannot_fill_roster` (`empty_spots > 0 and usable < $1`) sai de **False** sob (a)
(4 vagas, teto $1) para **True** sob (b) (5 vagas, teto $0). ⚠️ **Flip knife-edge:** ele só ocorre
com folha **exatamente $196** — sob (a) a flag exige folha > $196, sob (b) folha > $195. Como a
folha aqui é **reconstruída**, isto é **achado candidato, a confirmar contra o banco vivo**, não
fato medido. Se confirmado, produz alerta vermelho no Hub e no projector e um **aviso** (não uma
divergência) na auditoria [[OFF26-4]].

**5. Divergência com o Sleeper e risco de bloqueio em 24/08.** Sob (b) o Manager fica **mais
restritivo** que a plataforma: o keeper em IR **ocupa** uma das 22 rodadas do board, então o Sleeper
segue em (a). Divergência hoje: **$1 por time com IR** (2 times); zero nos demais. **A auditoria
[[OFF26-4]] NÃO compara ocupação:** suas 4 classes são de designação e salário (ausente do board,
salário divergente, time errado, extra no board), e a única leitura de contagem é o **aviso**
`len(keepers) > rounds` — que roda sobre a sheet (leitura (a), inalterada por esta decisão) e vive
em `warnings`, **fora** de `blocking_reasons`. **Veredito: a mudança NÃO produz divergência
reportada e NÃO é bloqueante de abertura em 24/08.**

**6. Coerência intra-tela — a contradição existe e é visível.** Na **mesma barra sticky** do cap
projector, para Miller Time!: *"Roster **17/22 ativos +1 IR**"* ao lado de *"Spots vazios: **4**"*
— 22 − 17 = 5, não 4. Para rafaelferreirap: *"15/22 ativos +1 IR"* ao lado de *"Spots vazios: 6"*.
São exatamente os 2 times com IR; nos outros 10 os dois indicadores concordam. No card do Hub a
contradição fica **latente**: a contagem "X/22 ativos" só renderiza quando `cut_needed > 0`, e
nenhum dos 2 times com IR está estourado hoje.

**7. Propagação ao [[OFF26-13]] (achado — remédio NÃO arbitrado).** Sob (b), **22 ativos + 2 IR
passa a ser um roster legal E COMPLETO** — o Manager deixaria de mostrar qualquer pressão de corte
sobre ele (`empty_spots = 0`, `cut_needed = 0`), enquanto o board da fantasma continua comportando
**22 designações** (`draft.settings.rounds`) e precisaria de **24**. A decisão de 20/08 portanto
**legitima** a composição que o [[OFF26-13]] identifica como impossível de transcrever, e remove o
último sinal indireto que o app dava contra ela. ⛔ Nenhum remédio é proposto aqui.

**8. Outros efeitos colaterais candidatos.** Mudam de valor ou de sinal sob (b), todos **derivados
de `empty_spots`** e portanto cobertos por um fix na porta canônica: `min_required_for_spots`
(reserva), `usable_draft_budget` (Bid Máximo — **inclusive o publicado na keeper sheet e o oficial
da auction**), `cannot_fill_roster` (alerta de inviabilidade, item 4), `insufficient_budget`, o
"Spots vazios" da barra sticky e o "Slots livres" do card. ⛔ **Não mudam:** folha/cap
([[OFF26-16]], intocada), `over_cap`, `cut_needed`/`active_count` (já em (b)), o aviso de sala da
auditoria e qualquer gate de salário, contrato ou aquisição.

**Decisões em aberto para o owner (F1 não escolhe nenhuma):** (i) **janela de aplicação — antes ou
depois do leilão de 24/08**, sabendo que o Bid Máximo publicado na keeper sheet mudaria para 2
times se entrar antes; (ii) se o fix vai na porta canônica `draft_budget` (a assinatura passa a
precisar distinguir ocupação de folha) ou numa camada acima; (iii) o que fazer com a divergência
permanente Manager × Sleeper de $1/time, que a decisão cria por desenho; (iv) confirmar o flip do
`cannot_fill_roster` do Miller Time! contra o banco vivo antes de qualquer F2; (v) o remédio do
[[OFF26-13]], agora que (b) legitima 22+2.

---

### OFF26-13 — Time com mais de 22 keepers não cabe no board da fantasma
🔲 **Pendente** — Prioridade **Alta** — mesma conferência (`MAN-OFF26-4-LABELS`, 03/08/2026)

**O fato, medido ao vivo.** O regulamento permite **24 jogadores** (22 de roster + 2 IR que "não são
considerados no total de 22", item 1.3). O board da fantasma comporta **22 designações por time** —
`draft.settings.rounds = 22`, e **slot de IR não é slot de draft** (ver a correção de premissa
abaixo). **Um time está em 24 hoje**: 22 não-IR + 2 IR.

**Consequência, pelo achado do [[OFF26-4]]:** se um time chegar a 20/08 com mais de 22 keepers,
**os excedentes não cabem no board** — e keeper fora do board é **jogador leiloável**. Não é
inconveniência de transcrição: são **contratos vigentes expostos a serem arrematados ao vivo**.

**Por que é item próprio e não emenda:**
- **É segunda causa de time não populável**, distinta do teto de budget ([[OFF26-10]]) — e as duas
  se manifestam do mesmo jeito no relatório da auditoria (`não populado`), mas têm **remédios
  diferentes**.
- **NÃO se resolve com o late drop de 22/08:** o late drop é **1 jogador por time**, e o excedente
  aqui pode ser **2**.
- **Nada no regulamento obriga** um time a descer de 24 para 22 nos cortes de 20/08 — pelo 1.3,
  24 é uma composição **legal**.

**Decisão em aberto (owner):** corte adicional obrigatório para quem exceder 22 antes da
transcrição × exceção administrativa (ex.: o excedente entra depois, com o board já fechado) ×
outra. **Nenhuma delas é de implementação** — todas mudam o que se pede aos owners.

**O que o Manager já pode fazer sem decisão nenhuma:** a auditoria **calcula e mostra** o número de
keepers por time, então **quem vai estourar é pré-calculável** antes de 20/08, do mesmo jeito que o
[[OFF26-10]] pré-calcula os bloqueados pelo teto.

**Cross-refs:** [[OFF26-4]] (achado que dá a gravidade), [[OFF26-10]] (a outra causa de não
populável), [[OFF26-5]] (o runbook registra que board incompleto não é estado aceitável),
[[OFF26-2]] (a sheet é onde a contagem de keepers aparece).

#### Diagnose F1 (MAN-OFF26-13-F1, 03/08/2026 — read-only) — a ocupação dos 12 times

**Instantâneo**, não estado estável: as contagens mudam entre leituras (quatro leituras de owner num
único dia nesta sessão). Zero escrita: só `GET` na API e `sqlite mode=ro`.

##### ✅ T2 — A AMBIGUIDADE ESTÁ DISSOLVIDA: são 22 ativos + 2 IR, não 24 no ativo

**Prova de estrutura, não interpretação:** `roster.reserve` é **subconjunto** de `roster.players`
— verificado nos 3 rosters com IR (`reserve ⊆ players` = True nos três). Logo **`players` já
inclui os de IR**, e "24" nunca foi 24 no ativo.

**O time é o `🕯️🕯️ achane 🕯️🕯️`** (roster 10, owner `gabrieldiinis`): **24 total = 22 ativos + 2
em IR** (Michael Penix $1 e Travis Hunter $8). O `is_on_ir` do Manager **bate exatamente** com o
`reserve` do Sleeper nos 3 times — **não há divergência de marcação**.

> **O alarme "24 no ativo" era falso. O risco, não.** Ver T3.

##### T1 — Distribuição dos 12 (leitura ao vivo da liga real)

| time | roster | total | ativo | IR | designações | cabe em 22? |
|---|---|---|---|---|---|---|
| Pitbull do Samba | 1 | 22 | 22 | 0 | 22 | ✅ (folga 0) |
| 3 peat… of pain 🫠 | 2 | 22 | 22 | 0 | 22 | ✅ (folga 0) |
| Fazenda Pederasta | 3 | 22 | 20 | **2** | 22 | ✅ (folga 0) |
| mongoloides | 4 | 22 | 22 | 0 | 22 | ✅ (folga 0) |
| Cangaceiros da Colina | 5 | 18 | 18 | 0 | 18 | ✅ |
| Miller Time! | 6 | 22 | 22 | 0 | 22 | ✅ (folga 0) |
| AlexTheDawg | 7 | 18 | 18 | 0 | 18 | ✅ |
| Trust The Process | 8 | 21 | 21 | 0 | 21 | ✅ |
| Tropa do Bicampeonato 🏆 | 9 | 19 | 19 | 0 | 19 | ✅ |
| **🕯️🕯️ achane 🕯️🕯️** | **10** | **24** | **22** | **2** | **24** | ⛔ **NÃO (+2)** |
| rafaelferreirap | 11 | 17 | 16 | **1** | 17 | ✅ |
| ESPN FANTASY LEAGUE | 12 | 21 | 21 | 0 | 21 | ✅ |

##### T3 — Designações necessárias: **1 time não cabe, e 5 estão com folga ZERO**

Critério: **toda a posse vira designação** — o IR ocupa vaga de **banco** na sala (o D5 do
[[OFF26-2]] manda contar IR, e o achado do [[OFF26-4]] exige que **todo** keeper esteja no board).

- ⛔ **Excede: 1 time** — `achane`, **24 designações num board de 22 (+2)**.
- ⚠️ **Folga zero: 5 times** (Pitbull, 3 peat, Fazenda, mongoloides, Miller Time) — **qualquer
  aquisição antes de 20/08 os põe na mesma situação**. É o dado que a contagem "só 1 excede"
  esconde.
- **No agregado sobra espaço e isso não ajuda:** 248 designações necessárias para 264 vagas — o
  limite é **por time**, e agregado não compensa.

> **Base do limite (inferência declarada, não teste):** `draft.settings.rounds = 22` dá **22 picks
> por time**. **Não foi testado** se a UI recusa a 23ª designação — testar exigiria tocar o board,
> que está proibido. O limite é lido da estrutura do draft, não observado em comportamento.

##### ⛔ A HIPÓTESE CENTRAL DO ITEM ESTÁ REFUTADA: os cortes de 20/08 NÃO resolvem sozinhos

A suposição registrada era que "quem está acima do teto de roster tende a estar acima do cap
também". **Falso no único caso que existe:**

| time | jogadores | salário total | acima do cap $200? |
|---|---|---|---|
| **achane (o das 24)** | **24** | **$195** | ❌ **NÃO — está abaixo** |
| mongoloides | 22 | $206 | ✅ sim (mas cabe no board) |
| Tropa do Bicampeonato | 19 | $201 | ✅ sim (mas cabe no board) |

**Os dois times acima do cap cabem no board; o time que não cabe está abaixo do cap.** As duas
condições são **independentes**, e no instantâneo de hoje elas estão **anticorrelacionadas**.

> **Consequência direta:** **nada obriga o `achane` a cortar ninguém em 20/08.** Ele fecha a janela
> legal, sob o cap, com 24 — e **2 keepers dele ficam fora do board, expostos ao leilão**. A
> "provável resolução automática" não acontece.

##### T4 — O teto de 22 NÃO é validado em lugar nenhum do código

| constante | onde é definida | onde é **enforçada** |
|---|---|---|
| `MAX_IR = 2` | `models.py:10` (**1 lugar**) | **`routes/roster.py:155`** — bloqueia com 400 "IR cheio" |
| `MAX_ROSTER = 22` | `models.py:9` **e** `salary_engine.py:40` (**2 lugares**) | ⛔ **NENHUM** |

**`MAX_ROSTER` só é usado como divisor**, em `salary_engine.draft_budget:221`
(`empty_spots = max(0, 22 − num_keepers)`) — é aritmética de reserva, **não validação**. E o
`max(0, …)` faz o excedente **desaparecer em silêncio**: com 24 keepers o resultado é 0, idêntico a
um roster exatamente cheio. **Nada distingue "cheio" de "estourado".**

**Caminhos que colocam jogador num time — nenhum confere contagem:**
- `models.record_acquisition:379` (`player.team_id = team.id`) — porta canônica das 4 entradas do
  `/auction` + importador [[OFF26-3]]: **sem checagem**;
- `sync_sleeper.py:285,300,687` — **e aqui é correto não checar**: o Sleeper é autoridade de
  posse, e um roster de 24 **entra no Manager legitimamente**;
- **trades não movem jogador** (`routes/trades.py` é simulador puro — só grava `TradeProposal`);
- `routes/offseason.py:611,617` **não é caminho de jogador** (é `DraftLotteryResult`).

**Achado lateral:** `routes/salary.py:4` **importa `MAX_ROSTER` e nunca o usa** — import morto,
resíduo de uma validação que nunca existiu.

> **A assimetria é a resposta da T4:** o teto **menor e menos consequente** (IR = 2) é enforçado; o
> teto **maior, que hoje expõe keepers ao leilão** (roster = 22), **não é**. E não é bug: o Manager
> foi desenhado para **espelhar** a posse do Sleeper, não para arbitrá-la. **Registrado como
> achado — implementar validação é decisão do owner**, e teria de decidir antes o que fazer quando
> o Sleeper legitimamente entrega 24.

##### T5 — Réplicas: uma constante duplicada e duas contagens de salário coexistindo

1. **`MAX_ROSTER` definido duas vezes** (`models.py:9`, `salary_engine.py:40`) com o mesmo valor.
   `routes/salary.py` importa a de **models**; `draft_budget` usa a de **salary_engine**. Hoje é
   inócuo (mesmo valor, e a de models nem é usada), mas **duas fontes para um número de regra** é
   exatamente o que a invariante [[F10]] evita. **Não corrigido nesta diagnose.**
2. **Duas contagens de "salário usado" convivem, e divergem em times com IR:**
   - **exclui IR** — `models.Team.active_salary:99`, `routes/league.py:22,25`, `routes/admin.py:159`
     (cap bar, League Hub, preview de rollover);
   - **inclui IR** — `salary_engine.draft_budget` via `cuts._team_fa_budget` (budget de keeper,
     por decisão do **D5 do [[OFF26-2]]**).

   **Medido hoje:** divergem em **3 times**, total **$14** — `achane` **$186 × $195 (+$9)**,
   rafaelferreirap +$3, Fazenda +$2.

   > **Não é bug — são perguntas diferentes** ("quanto do cap está comprometido em jogadores que
   > pontuam" × "quanto do cap está comprometido no total"). **É risco de leitura:** o mesmo time
   > exibe **$186 numa tela e $195 noutra**, sem nada explicando a diferença. Sob prazo, em 20/08,
   > é convite a achar que uma das duas está errada. **Registrado, não alterado.**
3. **Tratamento de IR não tem réplica de decisão** — `is_on_ir` é lido em ~15 sites, mas todos
   apenas **filtram/exibem**; a única escrita com regra é o `toggle_ir`, e o sync espelha o Sleeper.

##### Refutação de premissas (MAN-METH-REG)

**(a) Premissas deste prompt contraditas pelo observado:**
1. ⛔ **"O board da fantasma não tem slot de IR."** Já derrubada nesta sessão e **repetida no
   prompt**: `settings.reserve_slots = 2` **nas duas ligas**. **A conclusão do prompt continua
   correta** (24 designações num board de 22), mas **pelo motivo certo**: não é ausência de IR na
   sala — é que **slot de IR não é slot de draft** (o draft tem 22 rodadas). Quinta ocorrência da
   mesma família: observação verdadeira, procedência errada.
2. ⛔ **"A janela de 20/08 provavelmente resolve sozinha, já que quem excede o roster tende a
   exceder o cap."** **Refutado com o dado:** o time das 24 está em **$195, abaixo do cap**; os dois
   times acima do cap **cabem no board**. Anticorrelacionado, não correlacionado.
3. ⚠️ **"Um time em 23 importa tanto quanto um em 24."** Correto — e **não há nenhum em 23**. O que
   o prompt não previu é que **5 times estão em 22 exatos**, que é a mesma fragilidade **sem
   aparecer em contagem nenhuma de excedente**.

**(b) Comportamentos presentes que o prompt não previu:**
1. **`max(0, …)` no `draft_budget` apaga o excedente**: 24 keepers produzem `empty_spots = 0`,
   **indistinguível** de roster exatamente cheio — o Manager **não tem como saber** que estourou,
   nem para avisar.
2. **`MAX_ROSTER` é importado e não usado** em `routes/salary.py` — sinal de validação planejada e
   nunca escrita.
3. **O teto de IR É enforçado** (`MAX_IR`), o de roster não — a assimetria não estava no
   enquadramento.
4. **A marcação de IR do Manager bate 100% com a do Sleeper** hoje (3 times, 5 jogadores) — o
   pressuposto de que a contagem local pudesse estar defasada **não se confirmou**.

##### O que esta diagnose NÃO faz

Não corrige dado, não corta jogador, não implementa validação, não altera cálculo e **não muda o
status do item**. As duas decisões seguem do owner: **(1)** o que fazer com quem chegar em 20/08
acima de 22 (corte adicional obrigatório × exceção administrativa), e **(2)** se o Manager passa a
**avisar** — o que é barato, já que a auditoria [[OFF26-4]] **já conta keepers por time** e poderia
sinalizar antes de 20/08, sem depender da decisão (1).

---

### F9 — `bulk_register` cria jogadores sem SalaryHistory
⚠️ **Parcial** — Prioridade **Alta** — achado lateral de [[MAN-OFF26-3-F1]] (registrado 05/06/2026)

**Descrição:** o endpoint `POST /api/auction/bulk` (`routes/auction.py:187`
`bulk_register`) cria/atualiza `Player` + `AuctionLog` mas **não grava
`SalaryHistory`** — diferente dos demais caminhos de aquisição (`register_fa_auction`,
`register_rookie`, `upload_excel`), que sempre gravam o histórico. O código ainda
contém um hack inerte (`_noop` + `test_request_context`) sem efeito.

**Motivação:** jogadores registrados em massa ficam sem o registro de histórico
salarial correspondente — inconsistência silenciosa entre `Player.salary` e a
timeline de `SalaryHistory` (que alimenta `/salary_history` e auditorias). É **dano
potencial já existente**, não hipotético, daí prioridade Alta.

**Exige F1 próprio antes do fix** (avaliação de dano), respondendo:
- A rota `bulk_register` foi efetivamente usada em produção?
- Existem hoje jogadores sem `SalaryHistory` decorrentes dela (e quantos)?
- Qual o dano acumulado, se houver, e ele precisa de backfill corretivo?

**Escopo do fix (após o F1):** fazer `bulk_register` passar pelo mesmo caminho
atômico de aquisição dos demais (idealmente o helper canônico criado no F2 do
OFF26-3) + remover o hack `_noop`; eventual backfill dos órfãos conforme o F1.

**Ref. cruzada:** [[MAN-OFF26-3-F1]] (diagnose do importador OFF26-3, achado §3).

#### Fase 1 Diagnose ✅ (05/06/2026) — MAN-F9-F1 (avaliação de dano)
Read-only. Auditoria SQL direta do `dynasty.db` local (representante de produção;
sem subir o app, p/ não acionar `import_csv` no boot). **Achado que reformula o F9.**

**Estado do banco auditado:** `players`=280 (todos ativos), `player_history`=1132,
mas **`salary_history`=0 linhas** e **`auction_log`=0 linhas** (ambas VAZIAS).

- **§1 — Usado em produção? → NÃO há evidência.** `auction_log` está vazio → nenhum
  caminho do fluxo de auction (bulk_register OU os demais) deixou rastro neste DB.
  **Ressalva:** este é o *seed commitado*; o disco persistente do Render (não
  acessível daqui) é a fonte autoritativa de uso ao vivo. Se houver dúvida, **puxar
  o `dynasty.db` de produção** e re-rodar esta auditoria.
- **§2 — Órfãos:** atribuíveis ao bulk_register (fingerprint = `AuctionLog` sem
  `SalaryHistory` irmã por player+season) = **0** (auction_log vazio → lista nominal
  vazia). **Baseline:** 280 players ativos sem nenhuma `SalaryHistory` — mas isso é
  **condição global do DB** (tabela `salary_history` vazia), **não dano do
  bulk_register**: os 280 vêm de `import_csv.py:98` (import do CSV) + sync de roster
  (`sync_sleeper.py:262`), que setam `Player.salary` direto e **não escrevem
  salary_history** (por design — salary_history é camada de aquisição/auditoria).
  Lista completa reproduzível pela query de auditoria; origem = startup 2024 / draft
  2025 / FA, todos via CSV+sync.
- **§3 — Impacto a jusante: o rollover NÃO depende de salary_history.**
  `apply_season_rollover` (salary_engine.py:190-213) lê **`player.salary`** (prev) +
  **`player.espn_ref_value`** — não consulta `salary_history`. Logo os órfãos
  **rolam corretamente** (VALORIZAÇÃO usa Player.salary). **A premissa do prompt
  ("rollover calcula VALORIZAÇÃO a partir do histórico salarial") está refutada
  empiricamente.** Impacto real dos órfãos = **display/auditoria**: `/salary_history`
  mostra timeline vazia e a narrativa de contrato fica incompleta; cálculo de cap usa
  Player.salary (ok).
- **§4 — Réplicas (SIM):** criação de Player **sem** salary_history existe em mais
  de um lugar — `import_csv.py:98` (bulk do CSV) e `sync_sleeper.py:262` (sync de
  roster). Ambos **por design** (membership/seed; salary é Player.salary). O
  `bulk_register` (`routes/auction.py:141`) é o único que cria via **fluxo de
  aquisição** sem salary_history — inconsistente com os irmãos do `/auction`
  (que via `record_acquisition` gravam Player+SalaryHistory+AuctionLog). `admin
  espn_bulk` (admin.py:144) não cria player (atualiza ESPN). Fonte canônica de
  aquisição = `models.record_acquisition` (OFF26-3-F2).
- **§5 — Escopo recomendado do F2: REFATORAÇÃO APENAS** (no estado auditado).
  Como o dano atribuível = 0, F2 do F9 = rotear `bulk_register` pelo
  `record_acquisition` + remover o hack `_noop`/`test_request_context`. **Sem
  backfill** necessário aqui. **Condicional:** confirmar o `dynasty.db` de produção
  ao vivo; SE lá houver `auction_log` de bulk_register sem `SalaryHistory`, esses
  casos são **100% reconstruíveis** a partir do próprio `AuctionLog` (player_id +
  season + value_paid + espn_ref_value_at_time + entry_type → `year1_salary`
  recompõe a SalaryHistory). Nada se perde irrecuperavelmente, pois o bulk_register
  *grava* AuctionLog (só omite SalaryHistory).

**Observação fora do escopo do F9 (candidata a item próprio):** o seed `dynasty.db`
não tem **nenhuma** `salary_history` (0 linhas) — `/salary_history` ficaria vazio p/
todos. Pode ser esperado (seed reconstruído via CSV+chain, sem a camada de aquisição)
ou indicar que o backfill histórico de salary_history nunca foi semeado. Confirmar
contra o disco de prod; se prod também estiver vazio, avaliar um item de **backfill
de salary_history do roster** (separado do F9).

**Não iniciar F2.** Status do F9 permanece 🔲.

#### Fase 1B ✅ (07/06/2026) — MAN-F9-F1B (re-auditoria contra produção)
Cópia do `dynasty.db` de produção fornecida pelo comissário (`integrity_check: ok`).
**As conclusões condicionais da F1 viram definitivas:**

| Contagem | seed (git) | **produção** |
|---|---|---|
| players (total) | 280 | 280 |
| players ativos | 280 | **277** (3 dropados: Emari Demercado, Kareem Hunt, Nick Chubb) |
| player_history | 1132 | **1132** |
| salary_history | 0 | **0** |
| auction_log | 0 | **0** |

- **§1 — bulk_register usado em produção? → NÃO (definitivo).** `auction_log` de produção
  está **vazio** e **0 players ativos** têm qualquer AuctionLog. O fluxo `/auction`
  (bulk_register ou qualquer outro) **nunca foi usado em produção**. As sessões reais de
  FA auction de 2025 **existem**, mas em `PlayerHistory` (fa_auction=54, auction_draft=181,
  rookie_draft=34, trade=118, drop=258, rollover=220, …; 1132 eventos), reconstruídas pelo
  F8a a partir da chain do Sleeper — **não** via a tela do Manager. (A premissa do prompt
  "auction_log de produção deve refletir as FA auctions de 2025" está **refutada**: refletem-se
  em PlayerHistory, não em auction_log.)
- **§3 — Órfãos atribuíveis ao bulk_register: 0** (lista nominal: vazia). auction_log vazio
  → nenhum AuctionLog-sem-SalaryHistory possível.
- **§4 — salary_history em produção: VAZIA (0), confirmado — não era artefato do seed.** Mas
  é **inofensivo**: nada lê `salary_history`. O `/api/salary_history` (`routes/salary.py:122`)
  consome **PlayerHistory**; cap usa `Player.salary`; rollover usa `Player.salary`. A
  `salary_history` é **tabela legada superseded pelo PlayerHistory (F8a)**. **Nenhum backfill
  necessário.** (Se um dia se quisesse popular, PlayerHistory é a fonte — já tem season +
  salary + contract_year por evento.)
- **§5 — Veredito final do F9-F2: REFATORAÇÃO APENAS (sem condicional).** Dano = 0 em produção.
  F2 do F9 = rotear `bulk_register` por `record_acquisition` + remover o hack `_noop`. Sem
  backfill.

**Corroboração ao vivo (12/06/2026, forense do F11):** queries read-only no **banco vivo**
(`/data/dynasty.db`, Render Shell, executadas pelo owner) re-confirmaram `salary_history` = **0
linhas** — a F1B auditara uma **cópia** de 07/06; agora confirmado no disco vivo. Tradução:
**nenhuma aquisição jamais passou pela porta canônica `record_acquisition` em produção** (contratos
vivos = CSV bootstrap + sync). **Eleva a urgência do F9 antes da FA auction 2026:** a auction será
o primeiro uso real do `/auction` em prod e `bulk_register` é a única porta que ainda escreve
inline — fechar o F9 antes garante que o primeiro rastro de aquisição da liga nasça pela porta
única.

**Observações para planejamento (fora do escopo do F9 — candidatas a item próprio):**
1. **`salary_history` é tabela legada/morta** — superseded pelo PlayerHistory, escrita por
   `record_acquisition`/`/auction` mas lida por ninguém. Avaliar deprecar a escrita ou
   alinhar o helper canônico ao PlayerHistory (a tela de histórico lê PlayerHistory).
2. **Acquisitions feitas pelo Manager não aparecem no PlayerHistory** — `record_acquisition`
   grava SalaryHistory+AuctionLog, não PlayerHistory; em produção a história só se forma via
   sync/F8a (chain do Sleeper). Como o fluxo OFF26 (importador) e o `/auction` escrevem no
   Manager, vale avaliar se precisam emitir PlayerHistory para aparecer no `/salary_history`.
3. **Risco seed ≠ produção / sem backup automatizado** — confirmado (seed de abril ≠ disco
   vivo). A cópia recebida hoje serve de backup pontual; avaliar item de rotina de backup +
   refresh do seed.

#### Fase 2 ⚠️ localhost (16/06/2026) — MAN-F9 (refatoração, sem backfill)

`bulk_register` (`routes/auction.py`) deixou de criar contrato inline e passou a consumir a
porta canônica `record_acquisition` — mesma das outras 3 entradas do `/auction`. Cada item
agora gera **Player + SalaryHistory + AuctionLog** atômicos (antes: só Player + AuctionLog,
sem SalaryHistory). Salário nasce de `year1_salary("auction_draft", value_paid, …)` — que é
exatamente o `max(1, int(value_paid))` que o bloco inline calculava, logo **valor inalterado**.

- **Idempotência (nova):** `event_ref = f"bulk:{season}:{team_name}:{player_name}"` + guarda
  `acquisition_already_recorded(ev_ref)` antes de gravar (padrão do importador OFF26-3). O
  inline antigo **não** era idempotente — re-rodar duplicava AuctionLog. Agora a 2ª execução
  não cria nada.
- **Bloco vestigial removido:** classe `_noop` + `test_request_context()`/`app_context()` no-op.
  `grep _noop|test_request_context|app_context|set_espn_value` em `auction.py` → zero.
- **Contrato da rota estável:** resposta segue `{registered, results, errors}`.

**Validação localhost (smoke contra DB temp, test client com admin seedado):**
- BEFORE (0 SH, 0 AL) → RUN1 registra 2 → **(2 SH, 2 AL)**; `registered=2`, salaries `[7, 3]`.
- Paridade: `year1_salary("auction_draft", 7)=7`, `(3)=3` — igual ao gravado.
- RUN2 (mesmas entradas) → `registered=0`, counts **(2, 2)** inalterado (idempotência).
- `salary_engine_test.py` → 48/48.

**Critério de ✅:** smoke em produção (registrar via `/auction` em massa e conferir SalaryHistory).
**Sem push** — gatilho de deploy fica com o owner.

---


### M21 — Busca cobre o universo Sleeper (FAs da liga + não-rosterados)
🔲 **FATIA A ✅ CONCLUÍDA 10/08/2026 (MAN-M21-A → MAN-ARC-BUSCA-DONE; PROC1 cumprido — hash
`20b346b` live, smoke do owner com Kamara/Waller/Detroit); o item segue 🔲 pela fatia B
(Média, pós-intertemporada — F1b não iniciada)** — Registrado 10/08/2026 (MAN-M21-REG); F1a
no mesmo dia (MAN-M21-F1a), recomendação (a) decidida pelo owner

**Pedido do owner (10/08/2026, logo após o smoke do [[M10]]):** a busca deve encontrar **qualquer
jogador do universo Sleeper**, não só os que estão em roster. Dois casos concretos expuseram o gap,
e eles são **de naturezas diferentes** — daí o item nascer partido em duas fatias, com prioridade e
prazo próprios:

| Caso-âncora | Existe como `Player`? | Por que some da busca | Fatia |
|---|---|---|---|
| **Alvin Kamara** — FA da liga (âncora consagrado no fechamento da fatia; o registro original citava Gunnar Helm — ver correção abaixo) | **Sim** (contrato histórico no DB; `/player/<id>` funciona) | O filtro `is_dropped=False` do M10 o excluía — **resolvido pela fatia A** | **A ✅** |
| **Rookies não-drafteados** (classe 2026) e demais não-`Player` — **incluindo o caso Gunnar Helm** | **Não** | Não são linha da tabela `Player`; vivem no `RookieEspnValue` e no pool do Sleeper | **B** |

**Correção do caso Helm (medição do owner, Render Shell, 10/08/2026):** o Gunnar Helm **nunca foi
`Player`** — zero linhas em `players` (`%Helm%`), **zero menções em `player_history`** (nem em
notes) e **zero históricos órfãos** no banco vivo. A lembrança do owner ("existia com contrato
histórico") é de **outra superfície**, não do DB do Manager. O caso migra da fatia A para a
**fatia B**: encontrar o Helm é encontrar um **não-`Player`** do pool. **Achado positivo que fica
como evidência: a integridade do `player_history` está intacta (órfãos = 0, conferido em prod)** —
diagnoses futuras não precisam remedir. A medição completa: **41 dropados** em prod (Kamara $13
com `is_on_ir` stale, Waller sem `nfl_team`, Detroit Lions DEF entre eles).

**Mecanismo do sumiço na fatia A (fato de código, não hipótese):** o sync marca
`is_dropped=True` para jogador que está num time do DB mas **não** no roster do Sleeper daquele
time (`sync_sleeper.py:321-324`) — que é exatamente o estado de um FA da liga. O endpoint
`/api/player/search` filtra `Player.is_dropped == False`, então o jogador continua **existindo e
navegável** (a página de perfil abre por `id`), mas **não é alcançável pela busca**. ⚠️ Nenhuma
medição de produção foi feita neste registro: o `dynasty.db` do git é **seed, não produção** (nele,
37 de 281 Players estão dropados — ordem de grandeza, não o número de prod).

**Por que as duas fatias não são o mesmo item, e por que também não são dois itens:** a fatia A é
**um predicado de query** sobre dados que já existem; a fatia B é **uma decisão de arquitetura de
dados** que pode mudar o significado da tabela `Player`. Compartilham a superfície (a mesma busca,
a mesma lista de resultados, a mesma regra de identidade) — por isso um ID só —, mas ⛔ **a fatia A
não deve esperar a B**, e a B não deve ser resolvida "de carona" na A.

#### Fatia A — FAs da liga na busca (Alta, alvo pré-24/08)

##### F2a — entregue (MAN-M21-A, 10/08/2026; decisão do owner: opção (a) da F1a)

**Medição de produção que precedeu a decisão (owner, Render Shell, 10/08):** **41 dropados** no
banco vivo, incluindo **Alvin Kamara** (RB, $13, `is_on_ir=1` stale), **Darren Waller** (TE,
`nfl_team` vazio) e **Detroit Lions** (DEF, sid sigla). O caso-âncora original (Gunnar Helm)
**não existe em prod** — a investigação fechou no fechamento da fatia (ver correção no topo da
seção): **Helm nunca foi `Player`**, o caso é da fatia B. **O âncora da fatia A é Kamara.** Os
três casos existem também no seed, e foram o material do smoke local.

**O que entrou:**
- **Busca inclui FAs, marcados.** O filtro `is_dropped=False` caiu do endpoint (a F1a provou que
  era inércia da v1.0, sem consumidor a proteger). O payload `to_search_dict()` ganhou
  **`is_dropped`** (+1 campo — o custo previsto), e o `optionInner` da engrenagem única troca a
  franquia pelo **badge "FA"** quando dropado — nos **dois consumidores de graça**, sem fork. O
  badge substitui (não acompanha) a franquia: `fantasy_team_name` de dropado devolve o último time,
  e exibi-lo leria como posse atual.
- **Ordenação adotada (a opção da Q4):** `(prefixo, is_dropped, nome)` — rosterado antes de FA a
  empate de relevância. Mantém o pico pós-20/08 legível dentro do teto de 20.
- **Perfil de FA — os dois "enganosos" da Q2 corrigidos:** `can_propose_trade` agora exige
  `not player.is_dropped` (propor trade de jogador sem dono não tem significado; o `team_id`
  preservado pelo sync é histórico, não posse) e o rótulo do salário vira **"Último salário
  (histórico)"** quando dropado ("atual" prometia vigência de um número que não conta em folha
  nenhuma).
- **Carona do achado menor (coube trivial):** a tag **IR não renderiza para dropado**
  (`is_on_ir and not is_dropped` no template) — o campo fica stale porque o sync só reescreve quem
  está em roster; **o sync não foi tocado**, como a régua do prompt pedia.
- **Autocomplete da calculadora:** FA é selecionável e preenche os 3 campos (o uso pré-auction da
  F1a); o hint exibe "FA" e **"último salário"** no lugar de "salário atual".

**Smoke de PRODUÇÃO aprovado (owner, 10/08/2026, hash `20b346b` — fecha a fatia):** Kamara com
badge FA na busca → perfil com tag "Dropado", **rótulo "Último salário (histórico)"**, **sem**
botão de trade e **sem** tag IR (o stale suprimido); Waller e Detroit Lions sem quebra; rosterado
sem regressão; autocomplete com FA + hint. A fatia A está **✅**; o que resta do M21 é a fatia B.

**Guardas respeitadas:** sync/schema/salary_engine/folha intocados (a fatia **consome** o estado
`is_dropped`, não o redefine); fatia B e a arbitragem importar×federar não tocadas; identidade
segue por `sleeper_player_id` — badge é exibição; engrenagem única preservada (zero fork).

**Testes: `player_search_test.py` 27 → 35.** Os testes de exclusão de dropado viraram testes de
**inclusão marcada**; novos: flag no payload, homônimo rosterado×FA com o rosterado primeiro,
alfabética por bloco, e 6 guardas estáticas (badge substitui franquia, filtro não volta, botão de
trade checa dropado, rótulo histórico presente com o "atual" preservado, tag IR suprimida, hint da
calculadora). Suítes completas verdes (54 + 34 + 25 + 36 + 64 + 22 + 14 + 19 + 35).

**Smoke local (GET-only, cópia do seed — que contém os 3 casos de prod):** Kamara → aparece
`is_dropped=true`, perfil **sem** botão de trade, **com** "Último salário (histórico)", **sem** tag
IR (apesar de `is_on_ir=1` no banco); Waller → renderiza com `nfl_team` vazio (`—`); Detroit Lions
→ DEF dropada com sid sigla, sem erro; DJ Moore → **idêntico ao de antes** (busca sem badge, perfil
com botão de trade e "Salário atual"); mistura "con" → Falcons e McConkey (rosterados) antes de
James Conner (FA). ⚠️ **Não exercido:** interação em navegador (smoke do owner) e o pico real de
40+ FAs pós-20/08 (o comportamento sob pico está coberto por ordenação + teto, não por observação).



**Objetivo declarado:** jogador dropado que **já é `Player`** aparece na busca, **distinguível** de
quem está em roster.

**Valor operacional e prazo:** a **FA auction é 24/08** — consultar contrato/histórico de um FA é
parte da preparação do leilão, e hoje exige saber o `id` e digitar a URL. É a única razão de a
fatia A ser **Alta**; ela **não** está no caminho crítico de nenhum mecanismo (nada bloqueia se
não entrar).

**Questões abertas para a F1a (⛔ registrar, não responder aqui):**
1. **Por que o filtro `is_dropped=False` existe?** Ele veio do endpoint **pré-M10** (a busca o
   herdou junto com a assinatura, sem revisitar). As hipóteses a distinguir: (a) evitar poluir a
   busca padrão com quem saiu da liga; (b) evitar que um FA chegue a superfícies que pressupõem
   dono (o "Propor Trade" do perfil é a suspeita óbvia); (c) nenhuma razão viva — inércia. **A
   resposta condiciona o desenho**: incluir **marcado** ("FA") × incluir **sem distinção** ×
   **toggle**/filtro explícito. ⛔ Não arbitrar antes de responder.
2. **O que o perfil de um FA exibe/oferece que precisa de ajuste?** Concretamente o botão
   "⇄ Propor Trade" ([[M13]]/[[M14]]) — propor trade de jogador sem dono não tem significado. A F1a
   verifica **o que a página faz hoje** com um `Player` dropado antes de propor mudança.
3. **Staleness herdada do [[UX11]]:** um FA **mantém o último time NFL sincronizado** (o sync só
   sobrescreve `nfl_team` com valor truthy). Se a busca passa a listar FAs com time NFL, ela passa
   a exibir esse dado velho com mais frequência — a F1a decide se isso pede rótulo, e ⛔ **sem
   reabrir a decisão do UX11**.
4. **Outras superfícies que consomem o mesmo endpoint** (hoje: barra global e autocomplete da
   calculadora). Um FA faz sentido na calculadora? A F1a responde por consumidor, não em bloco.

#### F1a — diagnose read-only da fatia A (MAN-M21-F1a, 10/08/2026)

Toda evidência é do código no HEAD (`13c9c8c`) e do histórico git; **zero mutação, zero chamada
externa, zero query em produção** (a régua do prompt). O item segue **🔲** — a decisão de desenho
é do owner.

##### Q1 — Arqueologia do filtro: ele nunca protegeu fluxo nenhum

**O endpoint nasceu MORTO na v1.0, já com o filtro dentro.** `GET /api/player/search` existe desde
`f2271ba` (tag `manager-v1.0`) com `Player.is_dropped == False` no corpo — e uma busca por
`player/search` em **todos os commits** de `templates/` e `static/` (`git log --all -S`) encontra
**uma única referência: o próprio M10** (`5e3c403`). Entre a v1.0 e o M10 o endpoint não teve
**nenhum consumidor**; o M10 o adotou herdando a assinatura, como o registro suspeitava.

**Consequência que reordena a fatia:** das 3 hipóteses do registro, (a) "evitar poluir a busca
padrão" e (b) "evitar Propor Trade com FA" **caem por anacronismo** — quando o filtro foi escrito
não existia busca para poluir nem fluxo para proteger. Sobra a **(c) inércia/scaffolding**. Não há
fluxo legado a preservar: **a decisão de incluir FAs é uma decisão só sobre os 2 consumidores do
M10**, sem restrição herdada. Nada quebra se o filtro cair ou virar condicional — os demais sítios
com `is_dropped=False` (roster, league, cuts, urna…) têm **queries próprias** e não passam pelo
endpoint de busca.

##### Q2 — O perfil de um FA, campo a campo

O ponto de partida que o registro não citou: **o perfil já trata o caso pela metade** — a tag
**"Dropado"** existe no header desde o M13 (`player_detail.html:35`), porque o sync **preserva
`team_id`/`fantasy_team` ao dropar** (só liga o flag, `sync_sleeper.py:324`) e o bloco do time
renderiza com a última franquia.

| Campo | O que exibe para um FA hoje | Veredicto |
|---|---|---|
| Franquia no header | **Última franquia** (link p/ `/team/<id>`) + tag **"Dropado"** já existente | **Correto como está** — o par franquia+tag lê naturalmente como "último time" |
| Botão "⇄ Propor Trade" | **Aparece** para FA de outro time — `can_propose_trade` (`routes/roster.py:414-418`) checa `team is not None` e `team_id != meu`, **não checa `is_dropped`** | **Enganoso** — propor trade de jogador sem dono não tem significado; e é inconsistente (FA cujo último time é o meu esconde o botão) |
| "Salário atual" | O salário do **último contrato** — que não conta em folha nenhuma (`roster_salary` filtra `is_dropped`) | **Enganoso pela label** — o número é histórico; "atual" promete vigência |
| "Contrato Ano X/4" | Idem — estado congelado no drop | **Precisa badge-contexto** (histórico, não vigente) |
| Início do contrato · Aquisição · ESPN ref · Dynasty value | Fatos históricos/de mercado | **Corretos como estão** |
| `🏈 nfl_team` | Último time NFL sincronizado | **Correto com a ressalva conhecida** ([[UX11]] — sem tratamento novo) |
| Tag "IR" | `is_on_ir` **stale**: o sync só reescreve o campo de quem está em roster (`sync_sleeper.py:290`) — um dropado que estava no IR mantém a tag | **Precisa limpeza/contexto** (menor; IR de FA não significa nada) |
| Timeline | `PlayerHistory` completo | **Correto** — é histórica por natureza |
| Depth chart (O2) | Pool por sid; FA real da NFL sem time → sem card, sem erro | **Correto** (degradação já coberta) |

##### Q3 — Desenho da inclusão: recomendação (a), incluir sempre com badge

| Opção | Custo na busca global | Custo na calculadora | Parecer |
|---|---|---|---|
| **(a) incluir marcado** ✅ | 1 condicional no `optionInner` + **1 campo novo no payload** (`to_search_dict()` **não expõe `is_dropped`** hoje) — e a sub-linha do FA deve mostrar **"FA"** no lugar da franquia, senão ele **parece rosterado** (`fantasy_team_name` devolve a última franquia) | O mesmo badge no hint. **FA selecionável FAZ sentido**: a calculadora é simulador, e projetar o contrato de um alvo da auction é exatamente o uso pré-24/08 | Único desenho que atende o caso-âncora **e** não mente na lista |
| (b) sem distinção | Zero código a mais — e dano real: a lista exibiria a **franquia antiga como se fosse dono atual** | Idem | Recria no resultado da busca o problema que a tag "Dropado" já resolve no perfil |
| (c) toggle | Maior custo (estado de UI × 3 instâncias) | Idem | **Mata o caso-âncora por default**: quem procura o Helm não sabe que precisa ligar o toggle |

**Opção de ordenação para a F2a (registrar, não decidir):** rosterados antes de FAs dentro do
mesmo grupo de prefixo — 1 `case` a mais no `order_by`, endereça o pico da Q4.

##### Q4 — Interseção com o calendário 17→24/08

- **O pico é real e chega de uma vez:** os cortes de 20/08 acontecem **no Sleeper** e viram
  `is_dropped=True` **no sync seguinte** (a fotografia do OFF26-1) — dezenas de FAs novos entre
  20 e 22/08. Comportamento da busca: o **teto de 20 por query segue válido** (busca é por
  substring digitada, não listagem); o risco é FA acima de rosterado na ordem alfabética, mitigado
  pelo badge (a) e/ou pela ordenação opcional acima.
- **Urna ([[OFF26-10]]): zero interseção.** A urna monta a lista do próprio roster com query
  própria (`late_drop.py:153`) e valida o bilhete recusando dropado (`late_drop.py:176`) — a busca
  não alimenta nem contorna nada do caminho selado.
- **Preparação da auction: é o ganho, não o conflito.** Procurar um cortado e abrir o contrato
  histórico entre 20 e 24/08 é exatamente o valor operacional que fez a fatia ser Alta. E o mundo
  já trata dropado como entidade recomprável: o importador tem o fluxo **"Reativar (ano 1)"**
  (`draft_import.py:64-69`) — incluí-los na busca é coerente, não novidade conceitual.

##### Q5 — Medição em produção (query pronta; ⛔ NÃO executada nesta sessão)

No Render Shell, contra o banco **VIVO** (`/data/dynasty.db`, nunca o seed) — dois SELECTs
read-only:

```bash
sqlite3 /data/dynasty.db "SELECT COUNT(*) AS dropados FROM players WHERE is_dropped=1;"
sqlite3 /data/dynasty.db "SELECT id, name, position, nfl_team, fantasy_team, salary,
  contract_year, is_dropped FROM players WHERE name LIKE '%Helm%';"
```

Nota que reforça a régua "seed ≠ produção": **o seed local não contém Gunnar Helm** (conferido —
zero linhas). O caso-âncora só existe no banco vivo, criado por sync; a medição é do owner.

##### Listas da regra MAN-METH-REG

**(a) Premissas do registro que o código contradiz:**
1. O registro deixou 3 hipóteses vivas para a origem do filtro; a arqueologia **decide**: o filtro
   nasceu na v1.0 dentro de um endpoint **sem nenhum consumidor** — as hipóteses (a) e (b) caem
   por anacronismo, resta (c) inércia. Não há fluxo protegido.
2. O registro tratou "o que o perfil de um FA oferece" como campo aberto homogêneo — o código
   mostra **tratamento parcial existente** (tag "Dropado" no header desde o M13).

**(b) Comportamentos existentes que o escopo do registro omite:**
1. **O drop preserva `team_id`/`fantasy_team`** — na lista de busca um FA **pareceria rosterado**
   pela última franquia; o registro só citou o staleness de `nfl_team` (UX11). É o argumento
   decisivo contra a opção (b).
2. `to_search_dict()` **não expõe `is_dropped`** — qualquer desenho com badge exige +1 campo no
   payload (pequeno, mas é mudança de payload que o registro não previu).
3. `is_on_ir` **stale em dropados** (o sync só reescreve o campo de quem está em roster) — tag IR
   pode sobrar num FA no perfil.
4. O fluxo **"Reativar (ano 1)"** do importador já trata dropados como entidades de 1ª classe —
   precedente de coerência a favor da inclusão.

#### Fatia B — universo não-`Player` (Média, pós-intertemporada; F1b concluída 10/08/2026)

**Objetivo declarado (delimitado pelo owner na F1b):** qualquer jogador do universo Sleeper é
encontrável na busca, com o estado **"Disponível"** marcado e o **valor de referência na linha**
quando houver — mostrar e marcar; sem contrato, sem simulação. Decisão implementar × adiar é do
owner, posterior à diagnose.

**Caso-âncora herdado da fatia A (correção de 10/08):** **Gunnar Helm** — o jogador que o owner
procurou no smoke do M10. A medição no Shell provou que ele **nunca foi `Player`** (zero em
`players`, `player_history` e órfãos); encontrá-lo é exatamente o problema desta fatia.

##### F1b — diagnose read-only da fatia B (MAN-M21-F1b, 10/08/2026)

Produto delimitado pelo owner antes da diagnose: **preparação da FA auction** — encontrar
qualquer jogador do universo Sleeper, ver que está **disponível** e, quando houver, o **valor de
referência na linha**. Mostrar e marcar; sem contrato, sem simulação. Evidência do HEAD
(`500c089`) e do cache/seed locais; **zero mutação, zero chamada externa**. Números de tabela são
do **seed** (ordem de grandeza — conferíveis em prod pelo Shell). A decisão implementar × adiar
é do owner; a fatia segue **🔲**.

###### Q1 — A premissa "os rookies já estão no nosso sistema": meia-verdade com prazo de validade

| Fonte local de não-`Player` | Cobertura (seed) | Chave | Valor | Frescor |
|---|---|---|---|---|
| **`RookieEspnValue`** | **296 linhas** (2026): **287 `in_class`** (a classe capturada via DP3) + 9 fora da classe | `sleeper_player_id` + season (UNIQUE) | `espn_raw`/`espn_adjusted` — **só 15/296 têm valor > 0** hoje; o resto é membership a $1 (valor chega com o import ESPN da temporada) | ⚠️ **TRANSITÓRIO**: `clear_rookie_espn_store()` apaga TUDO quando o admin marca o **passo 5** ("Rookie Draft Done", `offseason.py:733-734`) |
| **`EspnValueStore`** (canônico E4-c) | **277 linhas** (2026) — **só rosterados** (o achado [[DP1]] confirmado por contagem) | `(sleeper_id, season)` | ESPN raw+adjusted | Persistente; escrito pelo confirm do import ESPN |
| **Pool do Sleeper** (cache F13) | ~12.2k entradas | `sid` | **Nenhum valor de mercado** — identidade/contexto (nome, posição, time, `birth_date`, depth chart) | TTL 168h, stale-while-usable ([[O2]]) |
| Board DP1 do cap_projector | Não é fonte própria — **lê** `RookieEspnValue.in_class` menos rosterados | — | — | Herda o transitório |
| `keeper_audit_fixtures` | ⛔ Material de teste congelado — **não é fonte** | — | — | — |

**A meia-verdade:** a **membership** da classe está local (287 sids), mas o **valor** quase não
está (15/296) e a fonte inteira **evapora no passo 5**. Detalhe que redime parte da premissa: o
store também guarda **veteranos não-rosterados do Top-300** (`in_class=False` com valor — caso
real no seed: Calvin Ridley) — o import ESPN já resolve not_found contra o pool e upserta lá
(`admin.py:_resolve_not_found_to_store`).

###### Q2 — Importar × federar: o mapa de consumidores decide sozinho

Efeito de ~12 mil linhas sem contrato na tabela `Player`, consumidor a consumidor:

| Consumidor | Efeito de importar o pool |
|---|---|
| `salary_engine`/folha ([[OFF26-16]]) | Neutro **se** toda linha nascer com `team_id=NULL` — as somas filtram por time. Risco residual em queries `filter_by(is_dropped=False)` sem filtro de time (`admin.py:17` conta "players", `offseason.py:686` roda rollover em **todos**) — **o rollover incrementaria contrato de 12 mil fantasmas** |
| **Import ESPN (3-tier matching)** | **QUEBRA ESTRUTURAL**: com o pool inteiro como Player, todo not_found passa a casar — o fluxo not_found → `RookieEspnValue` (E2/E5) morre por vacuidade |
| **`player_lookup` (Brown-safe)** | Homônimos multiplicam por ~40× o espaço de colisão — o matching estrito passaria a devolver ambiguidade onde hoje resolve |
| `needs_review`/M2 | Sync/criação marcaria **12 mil linhas para revisão** — a tela M2 morre |
| Sync (drop logic) | Neutro (itera só sids atribuídos a times) — mas o pool importado precisaria de manutenção própria (quem atualiza 12k linhas?) |
| Keeper exclusion/sheet ([[OFF26-11]]) | Neutro (partem do roster vivo) |
| Portas do `/auction` + `record_acquisition` | Matching por nome contra a tabela inteira — mesma explosão de homônimos |

**Recomendação: FEDERAR.** O custo real é pequeno e está medido: o `nfl_context` já monta o
índice enxuto do pool **com `full_name` dentro** (`_SLIM_FIELDS`, `nfl_context.py:37`) e
invalidação por `(mtime, size)`; falta (1) uma função de busca por nome sobre esse índice —
normalização de caso/acento já existe em `player_lookup._normalize`, reusável por import — e
(2) a fusão por sid com o resultado do DB no endpoint. Importar exigiria neutralizar
**cada linha** da tabela acima; federar não toca nenhuma. O precedente O2 (ler sem persistir) já
é o padrão da casa. **Decisão é do owner.**

###### Q3 — "Disponível" mora numa consulta única por request

O predicado é da liga: pool-sid ∉ sids de `Player`. **Uma query por request** (não por tecla — o
debounce do M10 já limita): `SELECT sleeper_player_id, is_dropped FROM players` (~280 linhas) vira
um dict em memória; a fusão suprime do resultado-pool quem já é Player (o DB é a linha dele) e
marca o resto **"Disponível"**. Os três estados na engrenagem única: o `optionInner` já bifurca
por `is_dropped` — vira um `switch` de 3 casos sobre um campo `origin`/badge no payload
(rosterado = franquia · FA da liga = badge "FA" · pool = badge "Disponível"). **Comporta sem
fork** — é a mesma extensão que o M21-A fez.

###### Q4 — Valor de referência na linha, por classe (sem fonte nova)

| Classe | Valor exibível | Fonte |
|---|---|---|
| Rookie da classe (287) | `espn_adjusted` quando > 0 (**15 hoje**; mais após o import ESPN da temporada); resto **sem valor** (massa $1 do board) | `RookieEspnValue` |
| Veterano fora da liga que veio no Top-300 | `espn_adjusted` (caso Ridley) | `RookieEspnValue` (`in_class=False`) |
| Veterano fora da liga fora do Top-300 (**caso Gunnar Helm**) | **Sem valor — e está correto assim** | Nenhuma (o canônico só tem rosterados — DP1) |

⚠️ **O prazo de validade contamina a Q4 inteira:** o clear do passo 5 roda **entre 17/08 (draft)
e 24/08 (auction)** — se o admin marcar "Rookie Draft Done" antes da auction, a camada de valor
da busca **evapora exatamente na semana do caso de uso**. Qualquer implementação precisa decidir
isso ANTES (adiar o clear × aceitar linhas sem valor × outra) — registrado como pendência de
desenho, ⛔ não arbitrado aqui.

###### Q5 — Destino do clique: sem navegação no corte mínimo

| Opção | Custo | Parecer |
|---|---|---|
| **(a) Sem clique** (linha informativa) ✅ p/ MVP | Zero — nenhuma rota/página nova | O produto delimitado ("ver que está disponível + valor") **é a própria linha**; navegação não acrescenta nada ao caso de uso |
| (b) Perfil reduzido do pool (`/pool/<sid>`) | Rota + template novos; o conteúdo (idade, depth chart) o `nfl_context` já monta por sid | Reusa muito, mas **cria superfície nova** para manter — e sem contrato/timeline, a página é o card do O2 solto. Fica como evolução SE o uso pedir |
| (c) Deep-link externo (Sleeper) | Baixo | Fora do produto; dependência de URL de terceiro |

Nota de mecânica: pool rows **não têm `Player.id`** — o modo navegação do componente exige
`origin` no payload antes de qualquer clique (hoje o href é `/player/${p.id}`; um pool-hit com
`id` ausente montaria link quebrado — a implementação DEVE tratar, qualquer que seja a opção).

###### Q6 — Fronteiras

**(a) Corte mínimo viável pré-24/08 (nomeado: "busca federada informativa"):** função de busca
por nome no índice do pool (normalização reusada) + fusão por sid com dedupe + badge
"Disponível" + valor do `RookieEspnValue` quando existir + **linha sem clique**. **Fora dele,
explicitamente:** navegação/perfil de pool (Q5b), valores de veterano fora do Top-300, qualquer
persistência, integração com calculadora/cap projector, resolução do timing do clear (pendência
de desenho que o corte precisa DECIDIR mas não resolve por código novo além de um `if`).
**Pré-requisito operacional do corte:** valor de rookie na linha só existe se o import ESPN da
temporada tiver rodado E o passo 5 não tiver sido marcado.

**(b) Fronteira com o redesenho do cap projector (item do owner, a registrar à parte):** a fatia
B **não produz modelo de dado novo** — consome pool + store existentes em leitura. O redesenho
(trades/rookies/drops/auction) pode nascer sem pressupor nada daqui, e nada daqui bloqueia o
redesenho; o único ponto de contato é o `RookieEspnValue`, que ambos leem e **nenhum dos dois
passa a possuir** (o dono segue sendo o ciclo E2/DP3). ⛔ Se o redesenho decidir mexer no timing
do clear, a pendência da Q4 é dele também — registrar o cross-ref quando o item nascer.

###### Listas da regra MAN-METH-REG

**(a) Premissas do pedido que o código contradiz:**
1. **"Os rookies já estão no nosso sistema"** — a membership sim (287), o **valor quase não**
   (15/296) e a fonte é **transitória** (clear no passo 5). Tratar o store como fonte permanente
   da busca seria construir sobre areia — parecer: federar tratando valor como **opcional por
   linha**, nunca como garantido.
2. Premissa implícita "veterano relevante tem valor em algum lugar" — só se veio no Top-300
   (`in_class=False` com valor); o canônico `EspnValueStore` tem **só rosterados** (277,
   contagem bate com o achado DP1). Fora disso, linha sem valor é o estado **correto**.

**(b) Comportamentos existentes que o escopo omite:**
1. ⚠️ **O clear do passo 5 (o maior achado da diagnose):** `clear_rookie_espn_store()` roda no
   toggle "Rookie Draft Done" — **entre o draft (17/08) e a auction (24/08)**. A camada de valor
   que o produto pede pode evaporar na semana do caso de uso. Parecer: pendência de desenho a
   decidir antes de implementar.
2. **Pool rows não têm `Player.id`** — o href do modo navegação quebraria; qualquer corte precisa
   do campo `origin` no payload (parecer: parte do corte mínimo).
3. O import ESPN já upserta **veteranos não-rosterados** no store (o caso Ridley) — a busca ganha
   valor de veterano "de graça" onde o Top-300 alcança; o escopo falava só de rookies.
4. `is_entering_class_member` (critério único da captura DP3) já define "quem é entrante" — a
   fatia B **reusa** a membership capturada, ⛔ sem segunda definição (a guarda do registro vale).

**Questões abertas para a F1b (⛔ registrar, não responder aqui):**

1. **A arbitragem central: importar o pool como `Player` × busca federada em duas fontes.** A
   hipótese do owner — *"deveriam estar na nossa base"* — é **premissa a testar, não spec**. A F1b
   deve mapear **os consumidores da tabela `Player`** e o que ~12 mil linhas sem contrato fariam
   com cada um: `salary_engine`/folha ([[OFF26-16]] — a régua soma o que não é `is_dropped`),
   `keeper_exclusion` e a keeper sheet ([[OFF26-11]]/[[OFF26-2]]), `needs_review` ([[M2]]),
   agregações do League Hub ([[L1]]) e do cap projector, `record_acquisition` e as portas do
   `/auction`. Contra isso, o custo e os limites da **federação** (duas fontes na mesma lista,
   sem persistir). **Precedente relevante:** o Batch 1 do [[O2]] **lê o pool sem persistir nada**
   (`nfl_context.py` — índice em memória, zero schema, zero cache novo) e o [[F13]] fixou onde o
   cache do pool vive e como sua validade é medida. ⛔ Nenhuma das duas opções está escolhida.
2. **Destino do clique num não-`Player`.** Perfil reduzido × board × **sem navegação** (resultado
   informativo). Hoje `/player/<id>` pressupõe linha no DB — o destino define se a fatia B é só
   busca ou também uma página nova.
3. **Identidade e colisão.** Resultados de **duas origens na mesma lista** (se federada); homônimo
   rookie × veterano; ⛔ resolução **sempre por `sleeper_player_id`** — a regra do M10 e o
   precedente Brown valem inteiros, e a lista precisa continuar distinguível (posição + time NFL).
4. **Relação com [[DP1]]/`RookieEspnValue`.** A **classe entrante já tem tratamento próprio** (a
   captura DP3 materializa `in_class`, e o board do cap projector a consome). A F1b decide se a
   fatia B **reusa** essa membership, a ignora, ou a torna redundante — ⛔ sem criar uma segunda
   definição de "quem é entrante".
5. **Escopo do "universo".** Pool inteiro × só skill positions × só ativos. O `is_entering_class_
   member` já tem critério registrado; a busca pode ou não querer o mesmo corte.

#### Notas de registro

- **A engrenagem do [[M10]] é a base — as fatias estendem, não reescrevem.** `createPlayerSearch`
  (componente único), o payload `to_search_dict()`, a ordenação prefixo-primeiro e as guardas de
  identidade continuam valendo; o que muda é **o universo consultado**.
- **A fatia A não bloqueia nem é bloqueada pelo smoke pendente do M10.** São coisas independentes:
  o smoke valida o que já está em produção (hash `5e3c403`); a fatia A é escopo novo. Se o smoke
  reprovar algo, o achado entra no M10 — não aqui.
- **Cross-refs:** [[M10]] (a busca que existe), [[UX11]] (staleness do time NFL), [[O2]]
  (precedente de ler o pool sem persistir), [[DP1]] (entrantes fora do `Player`), [[M13]]/[[M14]]
  (o perfil e o botão de trade que a fatia A precisa examinar), [[OFF26-16]]/[[OFF26-11]]
  (consumidores da tabela `Player` que a F1b tem de mapear).

---

### O2 — Enriquecer Página do Jogador: Contexto NFL + Valor de Campo
⚠️ **Batch 1 VALIDADO EM PRODUÇÃO 08/08/2026 (MAN-O2-F2-B1 → MAN-O2-B1-DONE; gate [[PROC1]]
cumprido — hash `2ed0b4a` live no Render confirmado pelo owner, validação do solicitante
Michel). O item NÃO fecha ✅: Batch 2 (stats históricas + schedule) segue pendente** —
Prioridade **Média** —
**refinado in-place 08/08/2026 (MAN-UX12-REFINE, roteamento (b) do [[UX12]] decidido pelo
owner):** absorve os campos 2 (link p/ página do time) e 5 (idade) vindos do UX12, incorpora a
**F1 consolidada do MAN-O2-F1 (28/04/2026)** — que vivia no
`handoff_code_manager_28_04_2026_pt2.md`, autodeclarado descartável; a regra é diagnose viver
aqui — e corrige a afirmação falsa sobre depth chart refutada pela Q2 da UX12-F1

#### F2 Batch 1 — entregue e VALIDADO EM PROD (MAN-O2-F2-B1 + MAN-O2-B1-DONE, 08/08/2026)

**Smoke de produção aprovado (owner + Michel, hash `2ed0b4a` live — PROC1):**
- **DJ Moore (âncora):** header `🏈 BUF · 29 anos`, chart WR do BUF com destaque por sid,
  franquia linkada — o caso que motivou o item em 27/04 fecha o ciclo.
- **Link cruzado:** Gainwell → página do **ESPN FANTASY LEAGUE** (a franquia *dele*), não a do
  usuário logado — a semântica do link conferida em prod com time ≠ do owner.
- **Validação do solicitante:** Michel (o pedido do [[UX12]] que virou os campos 2/5) conferiu
  e aprovou.

**⚠️ Ressalva — o caminho de degradação NÃO foi exercido em prod.** O smoke local listava
Gainwell entre os **3 rosterados fora do pool**; em produção ele renderizou **completo**
(`TB · 27 anos` + chart RB) — **o pool de prod estava mais fresco que a cópia local** (o cache
é por ambiente; o local era de 31/07). Ocorrência da família *"observação verdadeira,
procedência errada"*: a lista de 3 era fato **do cache local naquele instante**, não
propriedade dos jogadores. A degradação segue coberta pelos testes unitários
(`nfl_context_test.py`: fora do pool, sem birth_date, sem ordem, DEF); **em prod ela não foi
observada** — exercer oportunisticamente se algum rosterado sair do pool.

As 4 dimensões do Batch 1 estão na página (`/player/<id>`): **time NFL no header** (linha nova
`🏈 <time> · <idade> anos`, lendo `Player.nfl_team` — a fonte única da Q1 da UX12-F1), **idade**,
**link do time da liga** (o nome no header virou link p/ `/team/<id>`) e **depth chart do time
NFL** (card próprio, jogador destacado por **sid** — nunca por nome; há dois DJ Moore no pool).

- **`nfl_context.py` novo** — mesma separação do `salary_engine`: núcleo puro (`build_slim_index`
  / `compute_age` / `build_depth_chart` / `assemble_context` — sem DB, sem rede, sem FS;
  **19 testes em `nfl_context_test.py`**) + IO de leitura do pool.
- **Decisões de desenho registradas no módulo:** ⛔ **o caminho de página nunca faz rede** — lê o
  cache do pool no caminho único do F13 (`sync_sleeper._player_cache_path`) e **não dispara
  download**; pool ausente → contexto vazio, página renderiza sem os blocos. Pool **vencido ainda
  serve** (stale-while-usable — depth chart de 8 dias > bloco sumindo; o staleness é a ressalva
  já registrada). Quem renova o pool é o sync (TTL 168h). **Nenhum cache novo em disco** (a nota
  pós-F13 fica satisfeita por vacuidade): índice enxuto em memória de processo, invalidado por
  `(mtime, size)` — mtime só como chave de invalidação, nunca validade (a lição do F13).
- **Idade: derivada em leitura, não persistida** (a F1 deixara a escolha): zero schema, mesma
  freshness do pool; calculada de `birth_date` (não do campo `age`, que envelhece no cache).
- **Degradação conferida com dados reais (smoke local, GET-only):** DJ Moore (âncora) →
  `🏈 BUF · 29 anos` + chart WR do BUF com ele em #1 destacado + link p/ a franquia **dele**
  (`/team/4`), não a do usuário logado; DEF (Atlanta) → sem card, sem erro; **3 rosterados fora
  do pool** (Gainwell, Hollywood Brown, Cameron Ward) → página normal sem idade/chart, sem erro.
- **Guardas respeitadas:** zero coluna nova, zero mudança em folha/cap (54/54 do
  `salary_engine`), Timeline/`PlayerHistory` intocados, nenhuma rota alterada.
- **Suítes:** 19 novos + 54 + 34 + 25 + 36 + 64 + 22 + 14 — todas verdes (as 2 falhas do
  `janela_ensaio_test` em console cp1252 são artefato de encoding pré-existente, 22/22 com
  `PYTHONIOENCODING=utf-8`).

**Problema:** A página atual (`player_detail.html`, M13) mostra contrato, salary history e botão "Propor Trade". Faltam duas camadas de contexto: (a) **valor de campo** — pontuações históricas por temporada, posição no ranking/ADP, próximos jogos; e (b) **contexto NFL básico** — time NFL atual visível no header, e posição relativa do jogador entre os jogadores da mesma posição no time NFL (depth chart).

**Origem da observação (duas, independentes):**
- Caso real DJ Moore (WR) em 27/04/2026 — owner abriu a player page e percebeu ausência completa de contexto NFL: nem o time NFL aparecia no header (apesar de `Player.nfl_team` estar no banco), nem havia indicação de o jogador ser WR1/2/3 do Carolina. Decisão tomada na sessão de planejamento (27/04/2026, decisão A): refinar O2 in-place absorvendo as duas dimensões novas, em vez de abrir item separado (O3). Critérios para refinar e não fragmentar: mesma página alvo (`player_detail.html`), mesma fonte de dados (Sleeper), escopo natural de "enriquecer page do jogador" já existia no item — abrir O3 seria fragmentação artificial.
- **Pedido do co-admin Michel (08/2026, via [[UX12]])** — segundo usuário relatando o mesmo gap de contexto na página do jogador, de forma independente. O UX12 foi **despachado** (roteamento (b), decisão do owner): o perfil vive aqui, a busca vive no [[M10]]. **Requisitos originais e diagnose UX12-F1 no `improvements_archive.md`, seção UX12.**

**Objetivo (7 dimensões, agrupadas):**

*Contexto NFL — dependem só de campos já presentes no banco/cache (Batch 1 da F1):*
- **Time NFL no header:** exibir `Player.nfl_team` no cabeçalho da player page. Hoje o header mostra posição, nome do jogador e dono na liga, sem o time NFL. Trivial — apenas exibir.
- **Link p/ a página do time na liga (ex-campo 2 do UX12):** o nome do time da liga no header é `<strong>` puro (`player_detail.html:26`) — vira link para `/team/<id>` ([[L1]], rota existente). Trivial.
- **Idade (ex-campo 5 do UX12):** não existe em lugar nenhum do Manager hoje. `birth_date`/`age` estão no pool do Sleeper com **94%** de cobertura nos skill com time NFL (conferido no cache local, UX12-F1 Q2). `birth_date` é **imutável** — persistir no sync teria zero staleness; derivar em leitura do pool custa zero schema. Escolha fica para a F2.
- **Depth chart NFL embedded:** listar os jogadores da mesma `Player.position` e do mesmo `Player.nfl_team` ranqueados por `depth_chart_order` do pool do Sleeper. Permite ao owner avaliar em segundos se o jogador é WR1/2/3 do time NFL sem sair da página. **⚠️ Correção (UX12-F1 Q2, 08/08/2026):** este item afirmava que `depth_chart_order` era "campo já consumido pela aplicação" — **falso**, zero consumo em código de produção (grep). O achado real: o dado **está no pool** que o sync já baixa (`depth_chart_order` + `depth_chart_position` em **75%** dos skill com time NFL — QB 73% · RB 71% · WR 62% · TE 64% · K 74% · **DEF 0%**), e **persistir coluna no Player não bastaria** — o depth chart pede os rivais de posição, que em geral **não são Players do DB local** (~280 rosterados vs. 12.204 no pool). O caminho completo é **derivar em leitura do pool** (`_load_players_db()`, TTL 168h — stale conhecido em janela de trades NFL, out–nov). O verbo da F2 muda de "reusar consumo" para "criar o primeiro consumo".

*Valor de campo — dimensões originais do escopo:*
- **Stats históricas:** buscar da Sleeper API (`/stats/nfl/player/<sleeper_player_id>?season_type=regular&season=<year>`) — pontos totais e média por semana por temporada disponível.
- **ECR/ADP:** usar `search_rank` já presente no Sleeper players cache (`.sleeper_players_cache.json`) — zero request extra. **Não há campo ADP real** (F1 de 28/04); `search_rank` é proxy de popularidade de busca. Para ranking ESPN, usar ESPN ref value (`espn_ref_value`) já no banco como proxy de tier.
- **Schedule próximo (consolidado de UX4):** próximas semanas via Sleeper schedule (endpoint correto na F1 abaixo).

Apresentar de forma compacta, sem sobrecarregar a página. Referência: FantasyPros (abas Overview, Statistics, Schedule).

#### F1 consolidada (MAN-O2-F1, 28/04/2026 — absorvida do handoff em 08/08/2026, MAN-UX12-REFINE)

Diagnose read-only executada em 28/04/2026 sobre as 5 dimensões originais; transcrita aqui
verbatim-em-substância do `handoff_code_manager_28_04_2026_pt2.md` (o handoff é descartável; esta
seção passa a ser a fonte). A tabela de disponibilidade abaixo mantém as medições de 28/04 — a
Q2 da UX12-F1 (08/08) as re-conferiu no cache local e elas **batem** (depth chart 75%, idade 94%).

**Disponibilidade por dimensão:**

| Dimensão | Fonte | Cobertura (28/04) | Custo de fetch |
|---|---|---|---|
| Time NFL no header | `Player.nfl_team` (DB local) | 263/280 (94%); 17 sem nfl_team são FAs (Mixon, Allen, Diggs, Njoku, etc.) | Zero |
| Depth chart NFL | Sleeper players cache local (`team`, `position`, `depth_chart_order`) | Em players com time NFL: QB 73%, RB 71%, WR 62%, TE 64%, K 74%, **DEF 0%** | Zero |
| Stats históricas | `GET /stats/nfl/player/{sid}?season_type=regular&season={year}` (**SEM `/v1/`**) | Veteran: 7-8 seasons. Rookie: 1. `null payload` para seasons sem dados (graceful) | ~150-200ms por season, ~1.7KB |
| ECR/ADP | `search_rank` (Sleeper cache) + `Player.espn_ref_value` (DB). **Não há campo ADP real** | search_rank: 70,6% dos com time NFL; ESPN ref: ~100% | Zero |
| Schedule próximo | `GET /schedule/nfl/regular/{year}` (**SEM `/v1/`**) + `/v1/state/nfl` | 272 games/season; 2025: 100%; **2026: 0 games à época (NFL não publicara)** | ~140ms, ~27KB por season |

**Endpoints corretos (correção factual da F1 — premissa pré-refinamento referenciava paths errados):**
- Stats: `https://api.sleeper.app/stats/nfl/player/{sid}?season_type=regular&season={year}` — **sem `/v1/`**. O `/v1/stats/...` retorna `{}` ou 404.
- Schedule: `https://api.sleeper.app/schedule/nfl/regular/{year}` — **sem `/v1/`**. Playoffs: `/schedule/nfl/post/{year}`.
- State: `https://api.sleeper.app/v1/state/nfl` — **com `/v1/`** (dá `season_type`, que define se o schedule é exibível agora).

**Batching recomendado: 2 batches.**
- **Batch 1 (zero fetch externo):** Time NFL no header + link p/ time da liga + idade + depth chart embedded + ECR/ADP (`search_rank` + ESPN ref). Custo trivial; nenhum cache novo; entrega o contexto NFL inteiro (cobre o caso DJ Moore **e** os campos do Michel). Os dois campos ex-UX12 entram aqui — são da mesma classe "banco/cache local, custo zero".
- **Batch 2 (fetch + cache):** Stats históricas + Schedule próximo. Exige 2 helpers novos + 2 cache files; mesmo padrão T2/T3 (TTL 24h, fallback gracioso).

**Escopo das stats históricas:** 5 últimas seasons (rookie + 4 veteran), season-aggregated (o endpoint só dá agregado), tabela compacta (Year / Team / GP / Pts PPR / Rank Overall / Rank Pos). Mid-season trade: payload só tem o team final da season — aceitar com header "Team final". Seasons com `null payload`: pular silenciosamente (não exibir "0 pts"; caso McBride 2022 — o endpoint às vezes retorna `null` mesmo para season ativa, F2 não pode confiar em "se ativo → tem dados").

**Fonte do schedule:** Sleeper `/schedule/nfl/regular/{year}` é a única viável (`/v1/research/*` e `/projections/*` retornam 404/400). Offseason com schedule vazio: ocultar a dimensão ou texto "Schedule X ainda não publicado". Durante a temporada: próximas 3-4 semanas do `Player.nfl_team`.

**Cache strategy:** stats em `.player_stats_cache.json` (keys `"<sid>:<season>"`, TTL 24h; seasons fechadas são imutáveis — nunca refetch com cache válido); schedule em `.nfl_schedule_cache.json` (keys `"<year>:<season_type>"`, TTL 24h em regular/post, 168h para season completa). Padrão de fallback: `dynasty_values.py` (cache stale on API failure). ⚠️ Nota pós-F13 (31/07/2026): caches novos devem seguir o padrão F13 — viver em `dirname(DYNASTY_DB)` com carimbo `fetched_at` dentro do arquivo, não na raiz do app.

**Reuso mapeado:** `_get(url, timeout)` e `_load_players_db()` (TTL 168h) de `sync_sleeper.py` (leitor do pool para depth chart + idade); padrão TTL/fallback de `dynasty_values.py`; ponto de entrada dos dados novos = `routes/roster.py:player_detail()`. **Novo necessário:** `_load_player_stats(sid, seasons)`, `_load_nfl_schedule(year)`, `_get_depth_chart(team, position, players_db, exclude_sid)`; 2 arquivos JSON de cache.

**Observações tangenciais registradas (sem ação):** pool TTL 168h pode ficar stale na janela de trades NFL (out–nov) — afeta o depth chart embedded; `search_rank` não é ADP/ECR real (candidato futuro "ADP-FP", nunca registrado); schedule só dá home/away/date/status; 17 players com `nfl_team` vazio (FAs) — F2 deve testar "fantasy_team setado, nfl_team vazio" (caso Tank Dell).

#### Guardas herdadas do UX12 (invariantes que a F2 respeita)

- **Cap hit / folha ([[OFF26-16]]):** a página já lê as fontes canônicas — `Player.salary` para o hit individual (`player_detail.html:52`); qualquer contexto de folha do time só via `Team.total_salary()` → `salary_engine.roster_salary` (o IR conta). ⛔ Nenhuma soma nova, nenhum filtro de IR.
- **Histórico ([[S4]] 🔲):** a Timeline exibe `PlayerHistory` **como está** — nome de time como snapshot de exibição (mesmo endpoint `/api/player/<id>/history` e mesmo formatador já em produção). Zero acoplamento novo: o risco do S4 é de **escrita** (dedupe pós-rename no índice UNIQUE com `team_name`), não de leitura; o enriquecimento não o piora nem depende dele.
- **Página existente, não página nova (Q5 da UX12-F1):** enriquecer a `/player/<id>` atual — 2 helpers (`player_name_link` + `renderPlayerNameLink`) e 6 links inline apontam para ela; página nova exigiria redirect e re-apontamento sem ganho identificado.

**Notas para F1/F2:**
- Item UX4 da rodada de 23/04/2026 foi consolidado aqui em vez de duplicado — escopo virtualmente idêntico (mesma API Sleeper, mesma página alvo). Idem os campos 2/5 do [[UX12]] em 08/08/2026 (mesma página alvo, mesma classe de fonte).
- A F1 acima já decidiu o batching (2 batches); a densidade da página segue sendo critério da F2 — 7 dimensões numa página que hoje tem 3 cards.

---

### L2 — League Hub Season Mode: Matchups, Schedule, Standings
🔲 **Pendente** — Prioridade **Baixa**

**Problema:** Durante a temporada, a visão de liga precisa incluir resultados semanais, schedule e standings — dados que o Manager ainda não consome.

**Objetivo:**
- Sync de matchups via Sleeper API (`/league/<id>/matchups/<week>`).
- Na vista `/league`: adicionar coluna de record e pontos totais.
- Na vista `/team/<id>`: adicionar aba "Temporada" com schedule semanal e pontuações.
- **Pré-requisito:** L1 concluído. Implementar quando a temporada 2026 começar.

**→ ABSORVIDO pelo [[SEA26-1]] (09/09/2026, MAN-SEA26-REG):** a temporada começou, e a ingestão
de matchups que este item previa (mesmo endpoint) é exatamente a base da campanha [[SEA26]] —
que a exige para **três** ligas, não uma. ⛔ **Não reabrir como item separado:** este fecha por
absorção quando o [[SEA26-1]] fechar. O que era escopo próprio do L2 (as vistas `/league` e
`/team/<id>` ganharem record/schedule) segue registrado aqui como **superfície a servir** com o
dado que o SEA26-1 passará a ingerir.

---

### L4 — Qual evento reabre a exibição de projeção no ciclo seguinte?
🔲 **Pendente** — Prioridade **Baixa** — registrado 13/08/2026 (MAN-L3-FIX)

**Problema (medido, não suposto):** o gate do [[L3]] (`_projection_open`) abre enquanto
`rollover_done != "true"`. O rollover grava `"true"`
([routes/offseason.py:707](routes/offseason.py#L707)) e **nenhum sítio do código grava `"false"`
de volta** — `_seed_app_config` só insere chave **ausente**
([app.py:441](app.py#L441)) e o `ensaio_janela_selada --reset` não toca a flag. Logo, depois de
18/08 o bloco de planejamento da `/league` e do `/team/<id>` some e **não reaparece sozinho** na
intertemporada seguinte, quando volta a ser exatamente a informação mais útil da tela.

**Por que não foi decidido junto com o L3:** a flag vive no `app_config`, que é **contrato
externo** (consumido pelo `fantasy_optimizer`); mudar quem escreve `rollover_done` — ou quando —
tem alcance maior que a tela. É decisão do owner, não do implementador.

**Opções a considerar (nenhuma implementada):**
- zerar `rollover_done` no **fechamento da season** (passo 1 do `/offseason`), tratando-o como
  flag de ciclo — é o que o nome sugere, e alinharia o `rollover_blocks_urn` do [[OFF26-10]], que
  já lê a flag como se fosse por-ciclo ([routes/late_drop.py:127](routes/late_drop.py#L127));
- **flag de exibição própria**, deixando `rollover_done` intocado (menor risco para o contrato
  externo, mais uma chave para manter);
- derivar a fase de outro sinal já existente, sem chave nova.

⚠️ **Guarda ativa:** `cap_projetado_test.TestGateSemPromessaFalsa` falha se algum sítio passar a
gravar `rollover_done="false"` **ou** se a docstring do gate voltar a prometer reabertura
automática — quando o L4 for implementado, os dois pontos têm de ser atualizados juntos.

**Cross-ref (21/09/2026, MAN-FLAGS-CICLO-REG-F1):** `rollover_done` é um caso da classe
[[OFF26-44]] (flags de ciclo sem evento de reset). Este item continua próprio e a decisão continua
do owner. A F1 de lá mapeou **quatro leitores funcionais** além do gate do [[L3]]: o once-only do
rollover (a flag em `false` com os gates abertos permitiria rodar o rollover de novo sobre a mesma
season), `planning_target_season`, `rollover_blocks_urn` e o contrato externo do Optimizer.
Âncora do escritor hoje: [routes/offseason.py:790](routes/offseason.py#L790).

---

### C2 — Planejador de elenco: horizonte de contratos + simulação de aquisições no cap projector
🔲 **Registrado 11/12/2026 (MAN-PLANEJADOR-ELENCO-REG — docs-only, zero código)** — Prioridade
**Média** — F1 11/12 (MAN-C2-F1) · **especificação refinada 11/12 (MAN-C2-REFINE)** · fatia 0
([[UX30]]) ✅ 14/12 · fatia 1 entregue 11/12 (MAN-C2-F2A + MAN-C2-F2A-FIX) e retirada da tela na
F2B · **respecificado em duas fases 14/12 (MAN-C2-REFINE2)** · **fase 1: fotografia do cap 14/12
(MAN-C2-F2B)** · **troca entregue 14/12 (MAN-C2-F2C)** · **fase 1 ✅ validada em produção 14/12
(MAN-C2-FASE1-CLOSE)** · **acabamento da fase 1 ✅ validado em produção 14/12 (MAN-UX15 +
MAN-UX15-CLOSE)**. O item segue 🔲: **a fase 2 ([[C3]]) é o único trabalho restante.**

#### ⭐ ESPECIFICAÇÃO VIGENTE (MAN-C2-REFINE2, 14/12/2026): duas fases, fotografia agora e projeção depois

> Este bloco é a especificação. O bloco "Especificação anterior" (MAN-C2-REFINE, 11/12), o
> bloco da fatia 1, o registro original e a F1 ficam abaixo como **registro histórico**, sem
> edição de conteúdo. As decisões anteriores que este bloco substitui estão marcadas como
> superadas no próprio texto e na tabela de correspondência abaixo.

##### Feedback de campo (11/12/2026)

O owner usou a fatia 1 em produção (commits `8169237` e `a13b3eb`) e avaliou a tela como
**confusa**, por três motivos:

1. As três colunas de temporada repetem o mesmo número. Com a tabela atual repetida, a
   valorização já está no salário gravado, e piso e hipótese coincidem em toda célula dos 12
   times (D4 da fatia 1).
2. Contratos aparecem como vencidos sem opção de renovar, porque a renovação ficou para a fatia 3.
3. A simulação de troca, que era o pedido principal, não foi entregue. Ela estava na fatia 2.

##### Decisões do owner (11 e 14/12/2026)

1. **Duas fases.** A fase 1 é a **fotografia do cap** e a fase 2 é a **projeção para o ano
   seguinte**.
   *Motivo:* a fatia 1 entregou primeiro a parte que depende de um insumo que ainda não existe
   (a tabela ESPN futura) e deixou para depois o pedido principal, que não depende dele. As duas
   fases separam o que se responde hoje com dado gravado do que depende de previsão.
2. **Fase 1, tela:** sem colunas de temporadas futuras, sem as linhas de comprometido e sem a
   legenda do horizonte. O cálculo do horizonte (`contract_horizon.py` e a suíte dele) **fica no
   repositório, testado**, e sai da tela e das respostas ao cliente.
   *Motivo:* sem tabela prevista, o horizonte repete o salário gravado em toda coluna, o que é
   ruído (feedback 1). O cálculo é fiel ao rollover e é a base da fase 2, que só precisa trocar o
   insumo de ESPN. Por isso fica guardado, e não removido.
3. **Fase 1, temporada:** o planejador mostra a **temporada corrente, com os salários
   gravados**, enquanto não existir tabela ESPN do ano seguinte. A regra exata de quando ele passa
   a mirar o ano seguinte fica para o **parecer pré-execução da F2**, com opções. ⛔ A decisão é
   do owner.
   *Motivo:* sem a tabela do ano seguinte, projetar `current+1` é repetir a tabela atual. A
   fotografia do que está gravado é fato e é o que a troca precisa.
4. **Fase 1, troca:** o owner escolhe um **jogador de outro time da liga**, que entra no cenário
   **com o contrato gravado**. A barra recalcula **cap, restante, bid máximo e vagas do time
   exibido**. Quem sai na troca é **marcado na própria lista**. O efeito é calculado **só no time
   exibido**, e há link para a tela de trades (`/trades`).
   *Motivo:* era o pedido principal (feedback 3). A trade carrega o contrato (regulamento 6.7),
   então receber o jogador não pede regra nova, e o cenário já tem o molde dos rookies no mesmo
   POST `/budget`. O outro lado da troca e a proposta formal ficam na tela de trades.
5. **Leilão e waiver** ficam **para depois da troca**, fora desta rodada.
   *Motivo:* a troca é o pedido principal. Leilão e waiver são canais com regra de ano 1 própria
   e entram quando a troca estiver validada.
6. **Permanecem:** o nome **"Planejador de elenco"** (URLs iguais), a **rolagem em telas
   estreitas** (`.table-scroll`), o **reinício do cenário ao trocar de time** ([[UX30]]), a
   **correção do gate de ESPN** (MAN-C2-F2A-FIX) e as **marcações vindas do servidor** (tag de
   último ano de contrato e Δ; nenhuma conta de contrato no cliente).
   *Motivo:* nenhuma delas causou a confusão. Cada uma corrige um defeito medido: o nome
   desatualizado, o transbordo de 390 px, o vazamento de cenário entre times, o gate aberto com
   season nula e a réplica JS de `contract_year >= 4`.
7. **Fase 2:** projeção do ano seguinte, com **relevância variável conforme o estágio da
   temporada**, apoiada num **engine que estima o cap hit** de cada jogador simulando uma tabela
   ESPN provável quando a oficial não existir. Esse engine é o item **[[C3]]**. A **opção de
   renovar** contratos para os anos seguintes pertence a esta fase.
   *Motivo:* a renovação e a valorização só têm número útil com uma tabela ESPN do ano seguinte
   (feedback 2). Sem previsão, a renovação vai de $1 a $32 para o mesmo jogador (F1, §3). O engine
   é uma frente própria, com questões de ecossistema que a diagnose dele responde.

##### Fases

| Fase | Escopo | Depende de | Fica fora |
|---|---|---|---|
| **1 — Fotografia do cap** (próxima F2) | (a) Retirar da tela as colunas de temporadas futuras, as linhas de comprometido e a legenda do horizonte, e tirar o horizonte das respostas ao cliente. `contract_horizon.py` e a suíte ficam no repositório (decisão 2). (b) Temporada corrente com salários gravados enquanto não houver tabela ESPN do ano seguinte; a regra exata vai ao parecer (decisão 3). (c) Troca: jogador de outro time entra no cenário com o contrato gravado; a barra recalcula cap, restante, bid máximo e vagas do time exibido; quem sai é marcado na lista; link para `/trades` (decisão 4). (d) Mantém o que a decisão 6 lista | Fatia 0 ([[UX30]]) e fatia 1 entregues. Nenhum item bloqueia. [[UX31]] segue aberto: a barra recalcula as vagas pelas réguas que já mostra, como faz com os rookies, sem criar uma terceira leitura | Leilão e waiver/FA (decisão 5). Horizonte e renovação na tela (fase 2). Efeito no outro time da troca. Valor dynasty. Persistência de cenário |
| **2 — Projeção do ano seguinte** | Projeção do ano seguinte, com relevância conforme o estágio da temporada, sobre o cap hit estimado pelo engine [[C3]] quando a tabela oficial não existir. Opção de renovar contratos. Reaproveita `contract_horizon.py`, cuja tabela ESPN por temporada já é insumo trocável (D1 da fatia 1) | Fase 1. **[[C3]]** (engine de previsão). [[F16]] contornado pela cadeia do rollover, como na fatia 1 | O rollover real consumir o valor previsto (garantia que o [[C3]] precisa dar). Leilão e waiver/FA (decisão 5) |

##### Correspondência com as decisões anteriores

| Decisão anterior | Situação | Substituída por |
|---|---|---|
| REFINE 1: ESPN futura lado a lado (piso × hipótese), tabela trocável com fonte na tela | ⛔ **Superada** | Decisões 2 e 7: o horizonte sai da tela na fase 1. A tabela trocável continua no código, como insumo da fase 2 |
| REFINE 2: renovação fora da fatia 1, contrato vencido sai da soma, renovação vira fatia 3 | ⛔ **Superada** | Decisão 7: a renovação pertence à fase 2 |
| REFINE 3: divergência do motor vira o [[F16]] | Vigente | — |
| REFINE 4: canais da fatia 2 (trade com contrato + link, leilão por slot, waiver/FA sem contrato prévio) | ⛔ **Superada** | Decisão 4 (troca na fase 1) e decisão 5 (leilão e waiver depois da troca) |
| REFINE 5: [[C1]] absorvido | Vigente | A metade "receber jogador numa trade" do C1 passa a ser a troca da fase 1 |
| REFINE 6: [[UX30]] como fatia 0 | Vigente | Decisão 6 |
| REFINE 7: ordem fatia 0 → 1 → 2 → 3 | ⛔ **Superada** | Decisão 1: duas fases, com a troca na fase 1 |
| REFINE 8: nome "Planejador de elenco", URLs iguais | Vigente | Decisão 6 |
| REFINE 9: vagas, sem "cabe mais um?" e herdando o [[UX31]] | **Ajustada** | Decisão 4: a barra recalcula as vagas que já mostra. Continua sem terceira leitura de vaga, e o [[UX31]] segue sem arbitragem |
| Fatia 1, D1: cadeia do rollover, vencimento pelo sinal do motor, piso com ESPN zero | Vigente para o código guardado | Base da fase 2 |
| Fatia 1, D2: a 1ª coluna do horizonte substitui "Sal `<alvo>`" e o Δ vem do servidor | ⛔ **Superada na tela** | Decisões 2 e 3. Fica a parte do Δ vindo do servidor (decisão 6) |
| Fatia 1, D3: `horizon_totals` opt-in no `/budget` | ⛔ **Superada** | Decisão 2: o horizonte sai das respostas ao cliente |
| Fatia 1, D4: "mín $X" como piso | ⛔ **Superada** | Decisão 2 |
| Fatia 1, D5: página na sonda O7 | Vigente | A página continua na sonda, mas o seletor de espera muda (ver questões) |
| Fatia 1, D6: nome | Vigente | Decisão 6 |

**Fatia 1: entregue, com retirada da tela decidida.** O código está em produção (`8169237` +
`a13b3eb`). A retirada da tela e das respostas ao cliente é escopo da **próxima F2** (fase 1). O
módulo puro e a suíte ficam.

##### Questões para o parecer pré-execução da F2 da fase 1 (⛔ nenhuma arbitrada)

> **14/12 (MAN-C2-F2B):** as questões 1, 2 e 3 foram respondidas pelas decisões D1 a D3 do
> parecer (bloco "Fase 1, fotografia do cap" abaixo). As questões 4 e 5 seguem abertas para a
> F2 da troca.

1. **Regra da temporada (decisão 3), com opções para o owner.** Fatos medidos em 14/12:
   - A regra vigente é `models.planning_target_season`, do [[UX23]] (✅ 19/08, smoke do owner):
     - antes do rollover, mira `current+1`;
     - depois do rollover e antes do leilão, mira `current`;
     - depois do leilão, volta a `current+1`. É o estado de hoje: alvo 2027 com a tabela 2026.
   - A decisão 3 revê esse último trecho.
   - Os consumidores são **só** do planejador, em 3 sítios de `routes/salary.py`. A `/league` e o
     `/team` usam o gate próprio do [[L3]]/[[L4]] e não são tocados.
   - O gate do rollover ([[OFF26-25]]) exige o import `final` da tabela de `current+1` antes do
     rollover. Logo, a tabela do ano seguinte só existe entre o import de agosto e o rollover.
     Depois do rollover, ela passa a ser a tabela corrente.
   - Há imports `provisional` antes do `final`. O parecer precisa dizer se um import provisório
     conta como "existir tabela".
   - `planning_target_test.py` (12 testes) trava a regra atual.
2. **Marcações sem horizonte na resposta.** Hoje `last_year` e `delta` saem das células do
   horizonte (`is_last_year`, `first_season_delta`). A decisão 6 mantém as marcações no servidor
   e a decisão 2 tira o horizonte da resposta. O parecer diz como as marcações continuam vindo do
   servidor sem reabrir a réplica no cliente. No modo corrente, o Δ não aparece hoje.
3. **Testes e sonda que travam a fatia 1:**
   - Em `contract_horizon_test.py`, os testes do núcleo puro ficam. Os testes de payload
     precisam ser revistos: GET com horizonte, fonte exibida, opt-in do `/budget` e isolamento.
   - A guarda de cliente fica.
   - A página `planejador` da sonda O7 espera `#hz-legend`, que sai da tela, então o seletor
     de espera muda.
   - `cap_projector_scenario_test.py` espera `horizon: true` no corpo do `/budget`.
4. **Troca, quem sai × corte.** Quem sai na troca e quem é cortado têm o mesmo efeito na folha
   do time exibido, mas são marcas diferentes na lista. O parecer diz se reusa o toggle
   keep/corte ou cria uma marca própria, sem criar uma segunda regra de folha.
5. **Link para `/trades`:** com pré-seleção pelos parâmetros do M14 (time e jogador) ou link
   simples.

#### Fase 1, fotografia do cap (MAN-C2-F2B, 14/12/2026) — ✅ smoke em produção 14/12/2026

A fase 1 fica **parcialmente entregue**: a fotografia está pronta, e a troca é a próxima F2.

##### Decisões do owner no parecer

- **D1 — regra de temporada pelo fato (opção A).** O planejador mira `current+1` quando existe
  **qualquer** import ESPN desse ano, provisório ou final (`latest_espn_import(current+1)`, a
  leitura estrita do [[OFF26-25]]). Senão, mira `current`, com os salários gravados.
  *Motivo:* sem a tabela do ano seguinte, projetar é repetir a tabela atual. A regra não lê
  nenhuma flag de ciclo, porque `rollover_done` e `auction_done` nunca voltam a `"false"`
  ([[L4]], [[OFF26-44]]). Ela se reinicia sozinha porque o rollover avança `current_season`.
  Contar a tabela provisória preserva a projeção de junho a agosto e o board de rookies, que
  passa para a classe nova quando ela é capturada. Só com a final, a janela seria de horas (em
  2026, final e rollover foram no mesmo dia).
  ⛔ **Regra do [[UX23]] ✅ substituída:** saem o ramo "depois do leilão → `current+1`" e
  `AUCTION_EVIDENCE_MIN`, que só ele usava.
  - Os outros ramos do UX23 continuam dando o mesmo resultado. Antes do rollover, com a tabela
    do ano seguinte, o alvo é `current+1`. Entre o rollover e o leilão, o alvo é `current`.
  - *Motivo da substituição:* o ramo pós-leilão mirava o ano seguinte sem tabela desse ano. Foi
    o que o owner viu em campo: título 2027, banner "não importados" e números repetidos.
  - Os consumidores de `planning_target_season` são só do planejador. A `/league` e o `/team`
    têm gate próprio e não mudaram.
- **D2 — último ano pelo horizonte interno de uma temporada (opção 1).** `last_year` sai de
  `is_last_year(player_horizon(p, repeated_table(p, horizon_seasons(current, length=1))))`.
  Nada do horizonte vai para a resposta.
  *Motivo:* mantém uma única definição de "vence", o sinal de renovação do motor, com as
  funções que já existem. Comparar `contract_year >= 4` criaria a segunda definição; o
  [[OFF26-19]] mostra o dano.
- **D3 — coluna do alvo pela fonte da barra.** No modo projetado, "Sal `<alvo>`" é
  `next_salary` (`project_next_salary`), o mesmo valor que `compose_budget` soma na barra. O Δ é
  `next_salary − salary`, calculado no servidor.
  *Motivo:* a linha soma o que a barra soma.
  ⚠️ **Divergência possível do [[F16]]:** com um contrato no ano 4 sem ESPN, a coluna e a barra
  repetem o salário, mas o rollover renovaria a $1. O alcance hoje é zero: na liga não há ano 4.
  `first_season_delta`, a variação pela cadeia do rollover, continua no módulo para a fase 2.
- **D4 — texto neutro no modo corrente.** A tag passa a "FOLHA CORRENTE", e o subtítulo diz
  "Salários `<alvo>` gravados", sem citar o leilão.
  *Motivo:* o modo corrente agora vale durante a temporada, não só na janela do leilão.
- **D5 — banner de ESPN só no modo projetado.**
  *Motivo:* a fotografia usa salários gravados e não tem estimativa para qualificar.
- **D6 — `latest_espn_import_any_season` fica sem consumidor até a fase 2.** O
  `espn_gate_test` não foi tocado.
- **D7 — CSS `.hz-*` removido como morto** (10 regras, no precedente do [[OPS3]]).
  `.table-scroll` fica.
- **Ajuste do owner — board de rookies sem classe.** Sem classe capturada para o alvo, a seção
  encolhe para uma linha neutra ("Planejamento de rookie draft: classe de `<alvo>` não
  capturada"), sem instrução de admin e sem o card de cenário. Com a classe capturada, volta
  inteira.
- **Seções 4 e 5 do parecer:** os destinos dos testes e da sonda e as oito mudanças além do pedido
  foram aceitos como propostos.

##### O que mudou

- **[models.py](models.py):** `planning_target_season` segue a regra D1. Sai
  `AUCTION_EVIDENCE_MIN`. A docstring de `latest_espn_import_any_season` foi anotada (D6).
- **[routes/salary.py](routes/salary.py):**
  - o GET não traz mais `horizon` e `horizon_meta`; traz `last_year` (D2), `next_salary` e
    `delta` (D3);
  - `_horizon_meta` saiu;
  - o `/budget` ignora `horizon: true` e não devolve `horizon_totals`;
  - `compose_budget`, `draft_budget` e o campo `budget` não mudaram.
- **[cap_projector.html](templates/cap_projector.html):**
  - saem as colunas do horizonte, o rodapé de comprometido, a legenda, `hzCell`,
    `renderHorizonLegend` e `horizon: true` no corpo do `/budget`;
  - no modo projetado entram "Sal `<alvo>`" e Δ, vindos do servidor;
  - entram o texto neutro (D4), o banner só no modo projetado (D5) e a linha neutra do board de
    rookies.
- **[style.css](static/style.css):** saem as 10 regras `.hz-*`.
- **Sonda O7:** a espera passa a `#proj-cap-bar`, e `#hz-legend` sai da geometria.
- **Testes:**
  - `contract_horizon_test.py` (19 → 18): os testes do núcleo puro ficam. O GET e o `/budget`
    passam a falhar se o horizonte voltar, com os espiões nos dois nomes. Entra o teste do
    template sem horizonte.
  - `planning_target_test.py` (12): um caso por ramo da regra D1, mais as flags velhas, 54
    registros de leilão e o reinício no rollover.
  - `cap_projector_scenario_test.py` (6 → 8): mocks sem horizonte e os dois estados do board.

##### Validação (cópia do banco, sync e bootstrap do CSV neutralizados; `dynasty.db` com md5 inalterado)

| Caso | Esperado | Obtido |
|---|---|---|
| Título e barra, Cangaceiros | 2026, folha $129, restante $71 | "Planejador de elenco 2026 FOLHA CORRENTE", "Cap 2026 (corrente)" $129, restante $71 ✓ |
| Horizonte na tela | sem 2028/2029, "vencido", "mín", comprometido ou legenda | cabeçalho: Keep · Pos · Jogador · Equipe NFL · Contrato · Sal 2026 · ESPN Ref · Tipo; nada do horizonte ✓ |
| Horizonte nas respostas | nenhum, com ou sem `horizon: true` | GET e `/budget` sem dados do horizonte; o `/budget` é idêntico com e sem a flag ✓ |
| Banner ESPN no modo corrente | ausente | vazio ✓ |
| Corte de 1 jogador | a folha cai pelo salário gravado | Marvin Harrison $42: $129 → $87 ✓ |
| Troca de time e volta | cenário limpo | $129 e 0 linhas cortadas ✓ |
| Import **provisório** de 2027 na cópia | alvo 2027, modo projetado | título 2027; colunas "Sal 2027" e Δ; Σ `next_salary` = folha da barra ($129); banner "provisórios" ✓ |
| Import **final** de 2027 | alvo 2027 | banner "finais" ✓ |
| Board sem classe / com classe 2027 | linha neutra / board inteiro | "classe de 2026 não capturada", board oculto / board visível e linha oculta ✓ |
| Erros de JS | nenhum | 0 |

- Na cópia, os imports de 2027 inseridos não carregam valores. Por isso a coluna de 2027 repete o
  salário gravado. O que se valida é a regra de alvo, não a projeção.
- **35 suítes, 960 testes, todas verdes.**
- **Sonda O7:** exit 0 nas 5 páginas × 4 larguras. ⭐ Controle positivo: com a folha de estilo de
  `154b9be` (anterior à rolagem), 390 px acusa `overflow_documento` no planejador.

**Para ✅ da fase 1:** a troca (próxima F2) e o smoke do owner em produção, depois de confirmar
no painel do Render que o deploy live é o commit desta sessão. O C2 segue 🔲.

#### Fase 1, simulação de troca (MAN-C2-F2C, 14/12/2026) — ✅ smoke em produção 14/12/2026

Com a troca, a fase 1 fica **entregue por inteiro**. O C2 segue 🔲 até a fase 2 ([[C3]]).

##### Decisões do owner no parecer

- **D1 — busca existente com filtros no servidor, validação no `/budget` (opção a).** O campo
  "Trazer jogador de outro time" usa o `createPlayerSearch` de `base.html` e o mesmo
  `/api/player/search` ([[M10]]), com dois parâmetros opcionais: `exclude_team_id` (tira o time
  exibido) e `rostered_only=1` (tira os dropados). O `/budget` valida de novo e recusa com 400 e
  um motivo por id: repetido, inexistente, dropado (sem time), do próprio time, saída que não é
  do time exibido, id inválido. Qualquer recusa recusa o cenário inteiro.
  *Motivo:* uma só engrenagem de busca, e a regra fica no servidor, não no filtro do cliente.
  Condição do owner, cumprida: **sem os filtros, a busca devolve exatamente o mesmo de hoje para
  a navbar e a calculadora**, com teste que compara a resposta com uma ordenação independente.
  - ⚠️ **Guarda do [[M21]] (fatia A) ajustada:** `test_endpoint_nao_filtra_mais_dropado` aceitava zero
    filtros de `is_dropped` no endpoint. Agora aceita um, e só se a linha anterior for
    `if rostered_only:`. O filtro incondicional continua proibido.
  - "Sem time" = dropado: o sync preserva o `team_id` no drop (76 casos no banco local).
- **D2 — estado próprio "sai na troca" (opção b).** Botão `↔` na célula de keep de cada linha
  real; a linha fica esmaecida e riscada, com a tag "SAI NA TROCA" e o toggle de keep
  desabilitado. É distinto do corte e zera na troca de time.
  *Motivo:* corte e saída por troca são decisões diferentes, e o owner precisa ver qual é qual.
- **D3 — grupo "Chegam na troca (simulação)" no topo da mesma tabela (opção a).** As linhas vêm
  de `_player_row`, o **mesmo helper** das linhas do GET, com o time de origem na tag
  "SIMULAÇÃO · de X". O cabeçalho do grupo diz "não altera nenhum elenco real".
  *Motivo:* uma única forma de montar a linha; a distinção real × simulação fica na tela.
- **D4 — quem chega no IR conta como IR (sim).** A contagem sai do mesmo `active`/`ir` do
  `/budget` ([[UX31]]); não há alerta de limite de IR.
- **D5 — um link por time de origem (sim).** "Montar troca com X →" abre `/trades` com
  `team_a` = time exibido e `team_b` = origem ([[M14]]). Só os dois times.
  ⏭️ **Quando o [[UX15]] for feito, os jogadores que chegam e os que saem passam a ir no link.**
- **D6 — casos de validação (sim):** Bijan Robinson para o estouro, A.J. Brown para o IR, roster
  24 conferido no servidor e "22/22 ativos +2 IR" na barra.
- **Premissas 1–4:** cientes (contrato gravado, efeito só no time exibido, sem valor dynasty,
  sem persistência).

##### O que mudou

- **[routes/roster.py](routes/roster.py):** `search_players` aceita `exclude_team_id` e
  `rostered_only`. Sem eles, a query é a mesma.
- **[templates/base.html](templates/base.html):** `createPlayerSearch` aceita `params` (objeto
  ou função) e os acrescenta à URL. Navbar e calculadora não passam `params`.
- **[routes/salary.py](routes/salary.py):**
  - `_row_ctx` + `_player_row`: helper único da linha (o GET passou a usá-lo, mesmo payload);
  - o `/budget` aceita `incoming_ids` e `out_ids`, valida (`_ids_or_recusas` + motivos), soma
    quem chega e tira quem sai antes do `compose_budget` de sempre; com troca, a resposta ganha
    `incoming`, `out_ids` e `trade_links` (`_trade_payload`);
  - `compose_budget`, `draft_budget`, o motor e a contagem de vagas não mudaram (as vagas são o
    `empty_spots` do mesmo `draft_budget`; nenhuma terceira forma de contar).
- **[cap_projector.html](templates/cap_projector.html):** barra de busca da troca, mensagens,
  links, grupo de chegadas, botão `↔` e estado `outState`; `resetScenario` zera chegadas e
  saídas; o corpo do `/budget` leva `incoming_ids` e `out_ids`; recusa do servidor tira os ids
  recusados e mostra o motivo. Nenhuma conta de salário, folha, vaga ou cap no cliente (a guarda
  do `contract_horizon_test.py` segue verde).
- **[style.css](static/style.css):** `.row-out`, `.row-incoming`, `.incoming-head`,
  `.trade-out-btn`, `.tag-sim`, `.tag-out`, `.trade-toolbar`, `.trade-links`.
- **Testes:**
  - `player_search_test.py` (35 → 37): resposta sem filtros idêntica à de hoje; filtros do
    planejador; a engrenagem única cobre a 3ª chamada (a única com `params`); guarda do M21-A
    ajustada (acima).
  - `trade_sim_test.py` (novo, 17): efeito na barra (chegada, saída, estouro, IR, vagas), as
    recusas, linhas pelo helper do GET e links, **simulação pura** (listener `before_flush`,
    `commit` e `record_acquisition` espionados, snapshot das tabelas) e guarda de cliente.
  - `cap_projector_scenario_test.py` (8): o harness ganha os stubs da busca; o caso de troca de
    time agora também leva uma chegada e uma saída, e confere que o outro time começa sem elas.

##### Validação (cópia do banco, sync e bootstrap do CSV neutralizados; Cangaceiros da Colina)

| Caso | Esperado | Obtido |
|---|---|---|
| Base | $129 / $71 | $129 / $71, "21/22 ativos +2 IR" ✓ |
| Chega Ja'Marr Chase ($59) | $188 / $12, roster 24, "22/22 ativos +2 IR" | $188 / $12; servidor 22 ativos + 2 IR = 24; barra "22/22 ativos +2 IR" ✓ |
| Chase + Marvin Harrison sai | 129 + 59 − 42 = $146 | $146 / $54; Harrison riscado com "SAI NA TROCA" ✓ |
| Remover Chase | volta a $129 / $71 | $129 / $71, sem link ✓ |
| Chase + Bijan Robinson ($63) | $251, estouro pelo mesmo critério | $251 / −$51, `over_cap` true, `cut_needed` 1, dois links ✓ |
| A.J. Brown ($47, IR) | entra como IR | $176, "21/22 ativos +3 IR", tag IR na linha ✓ |
| Próprio time / dropado / repetido / saída alheia | recusa | 400 com "do próprio time", "dropado (sem time)", "repetido", "não é do time exibido"; na UI a busca não oferece próprio time nem dropado, e repetir mostra "já está no cenário." ✓ |
| Troca de time e volta | cenário limpo | outro time sem chegadas, saídas ou links; volta a $129 / $71 ✓ |
| Banco | nada escrito | md5 da cópia igual antes e depois; jogadores, `salary_history`, `auction_log`, `trades` e `player_history` idênticos por consulta independente; roster do Pitbull (24) intacto; `dynasty.db` local com md5 inalterado ✓ |
| Erros de JS | nenhum | 0 |

- **36 suítes, 979 testes, todas verdes.**
- **Sonda O7:** exit 0 nas 5 páginas × 4 larguras. ⭐ Controle positivo: com a folha de estilo de
  `154b9be`, 390 px acusa `overflow_documento` no planejador.

**Para ✅ da fase 1:** o smoke do owner em produção, depois de confirmar no painel do Render que o
deploy live é o commit desta sessão. O C2 segue 🔲 até a fase 2.

#### Fase 1 validada em produção (MAN-C2-FASE1-CLOSE, 14/12/2026) — ✅

Smoke do owner em produção, em 14/12/2026, sobre o deploy que contém o `03a7659` (a troca visível
só existe a partir desse commit; [[PROC1]] cumprido pelo owner). Time Cangaceiros da Colina:

| Caso | Obtido em produção |
|---|---|
| Título e tabela | "Planejador de elenco 2026" com a tag de folha corrente; sem colunas de temporadas futuras ✓ |
| Base | folha $150, restante $50, 22/22 ativos +1 IR ✓ |
| Chega Ja'Marr Chase | folha $209 (= 150 + 59), restante −$9, estouro sinalizado, 23/22 ativos com "cortar ≥1", grupo de chegadas no topo, link "Montar troca com Pitbull do Samba" ✓ |
| Marvin Harrison sai | folha $167 (= 209 − 42), restante $33, 22/22 ativos, linha marcada como saída na troca ✓ |
| Troca de time e volta | cenário limpo ✓ |
| Time de origem | elenco do Pitbull do Samba inalterado ✓ |

- Os números de produção diferem da validação em cópia local ($129 / $71, 21 ativos + 2 IR)
  porque o elenco vivo é outro; as variações (+$59 e −$42) são as mesmas.
- A fatia 1 (horizonte, MAN-C2-F2A) não tem smoke próprio a fazer: o horizonte saiu da tela na
  F2B, e o smoke confirma a ausência dele.

##### Pendências de acabamento (achados de texto do owner no smoke, ⛔ sem correção nesta sessão)

1. **Aviso de budget insuficiente com zero vagas.** Com o roster cheio, o aviso de budget
   insuficiente aparece mesmo sem vaga a preencher.
2. **"Projeção acima do cap" no modo corrente.** O aviso de estouro fala em "projeção" quando a
   tela mostra a folha corrente.
3. **"Budget Draft Bruto" duplica o "Restante".** Os dois campos da barra mostram o mesmo número.
4. **Salário de quem sai sem o risco.** Na linha marcada "sai na troca", a célula do salário fica
   esmaecida, mas não riscada como as outras (já notado no relatório da F2C).

**Estado:** fase 1 ✅. O C2 segue 🔲 pela fase 2 ([[C3]]) e por estas pendências de acabamento
(resolvidas e validadas em produção em 14/12 — bloco abaixo).

##### Pendências de acabamento resolvidas (MAN-UX15, 14/12/2026) — ✅ validadas em produção 14/12/2026

> ✅ **Smoke do owner em produção, 14/12/2026 (MAN-UX15-CLOSE),** sobre o deploy com o `277b33c`,
> Cangaceiros da Colina: com o Chase no cenário, folha $209, restante −$9, **um único aviso**
> "Folha acima do cap de $200!", barra sem "Budget Draft Bruto", 23/22 ativos com "cortar ≥1";
> salário de quem sai riscado; links do planejador levando os jogadores ([[UX15]]). As quatro
> pendências ficam fechadas. **A fase 2 ([[C3]]) é o único trabalho restante do C2.**

1. **Budget com zero vagas e 2. "projeção" no modo corrente (decisão D3).** Os avisos da barra
   passam a vir **montados do servidor** (`_budget_avisos` em `routes/salary.py`, campo `avisos`
   do `/budget`); o cliente só exibe a lista. O aviso de budget insuficiente só sai com vaga a
   preencher — com zero vagas o bid máximo é o próprio restante, e a flag acendia junto do
   estouro como duplicata ("faltam $X para preencher 0 spots"). O estouro diz "Folha" no modo
   corrente e "Projeção" no projetado. ⛔ O motor fica intocado: `insufficient_budget` também
   serve ao `/league` e ao `draft_import`. Cross-ref [[UX18]] (flags canônicas da barra).
3. **"Budget Draft Bruto" (decisão D4, opção a).** Saiu da barra: era o mesmo `raw_budget` do
   "Restante", idêntico por construção.
4. **Risco de quem sai.** Medido pelo estilo calculado antes da correção: o `line-through`
   **existia** no `$42`, mas em `rgba(59,130,246,.6)` sobre texto `rgb(226,232,240)` — e o
   `auction_draft` é ciano sob risco azul. Correção só em CSS: o risco usa a cor do próprio
   texto (`currentColor`) com 2px. Depois: `line-through`, cor = cor do texto, 2px, nas 7
   células.

- **Decisão D5:** o amarelo de budget baixo (`val < 10`, decidido no cliente desde o UX18)
  fica como está, fora do escopo.
- **Links do planejador:** passam a levar os jogadores (ver [[UX15]]): cada link leva quem chega
  daquela origem; quem sai só vai com um único time de origem; com mais de um (e alguém saindo),
  a nota do servidor aparece sob os links (decisão D1 = M1).

#### ESPECIFICAÇÃO ANTERIOR (MAN-C2-REFINE, 11/12/2026): ⛔ SUPERADA em 14/12/2026 (MAN-C2-REFINE2)

> ⛔ **Superada pela especificação em duas fases acima.** *Motivo:* feedback de campo de 11/12.
> A tela da fatia 1 ficou confusa e o pedido principal, a troca, ficou para depois. A
> correspondência decisão a decisão está na tabela do bloco vigente. O texto abaixo fica como
> registro histórico, com marcas de superação nas decisões substituídas.
>
> Título e nota originais do bloco, até 14/12: "⭐ ESPECIFICAÇÃO VIGENTE (MAN-C2-REFINE,
> 11/12/2026 — decisões do owner pós-F1)" e:
>
> > Este bloco é a especificação. Os blocos abaixo (registro original e F1) são **registro
> > histórico** e ficam como estão. Onde o registro original diz algo diferente (por exemplo, "o
> > piso é certo" ou "waiver depende da régua vivo × morto"), vale este bloco.

##### Decisões do owner (11/12/2026)

1. ⛔ *Superada (REFINE2, decisões 2 e 7).* **ESPN futura.** Dentro do contrato, a tela mostra
   **lado a lado** o piso certo e o valor pela
   hipótese de ESPN. A tabela ESPN de cada temporada é um **insumo trocável** do horizonte, e a
   tela identifica a fonte: hoje, a tabela atual repetida; depois, a tabela prevista.
   *Motivo:* separa por construção o certo do hipotético (P1 da F1). A tabela atual repetida já é
   o que o projector faz hoje para uma temporada. Deixar a tabela trocável evita refazer a fatia 1
   quando a previsão existir.
2. ⛔ *Superada (REFINE2, decisão 7).* **Renovação fora da fatia 1.** No ano seguinte ao vencimento o jogador aparece como **contrato
   vencido** e **sai da soma**. A folha de cada temporada significa **"comprometido sob
   contrato"**, e o rótulo diz isso. A previsão de renovação vira a **fatia 3**, dependente da
   previsão da tabela ESPN.
   *Motivo:* a renovação é toda hipótese (de $1 a $32 para o Odunze em 2028) e, pelo regulamento
   6.9, é escolha do owner. Somá-la com a tabela atual repetida produziria o número mais enganoso
   da tela.
3. **A divergência entre a projeção de uma temporada e o rollover sem ESPN** vira item próprio,
   prioridade Baixa: **[[F16]]**.
   *Motivo:* alcance zero hoje, mas é uma segunda resposta do motor para a mesma pergunta, e a
   fatia 1 não pode nascer sobre ela.
4. ⛔ *Superada (REFINE2, decisões 4 e 5).* **Canais de aquisição da fatia 2:** trade = receber o jogador no cenário **com o contrato
   dele**, mais link para `/trades`; leilão = **slot genérico com lance**; waiver e free agent =
   **só o caso sem contrato prévio**. ⛔ O re-add com régua vivo × morto fica **fora**.
   *Motivo:* são as opções T-b, L-a e W-a da F1. Todas são puras, sem rede e sem valor dynasty
   (decisão 3 do registro). O re-add exigiria a janela de waiver ao vivo no caminho de página.
5. **[[C1]] fecha por absorção no C2**, no precedente do [[UX12]].
   *Motivo:* o "drop programado" já é o keep/corte (F10/DP2), e o "receber jogador numa trade" é a
   fatia 2.
6. **[[UX30]]: o cenário pertence ao time exibido e reinicia ao trocar de time.** Entra como
   **fatia 0**.
   *Motivo:* o C2 acrescenta estado de cenário do mesmo tipo, e cada aquisição simulada herdaria o
   vazamento.
7. ⛔ *Superada (REFINE2, decisão 1).* **Ordem: fatia 0 (UX30) → 1 (horizonte) → 2 (aquisições) → 3 (renovação).** O [[UX28]] é
   recomendável antes da fatia 2 e **não a bloqueia**.
   *Motivo:* as aquisições precisam do horizonte para mostrar o efeito nas temporadas seguintes;
   a renovação depende de um insumo que ainda não existe.
8. **Nome:** a exibição passa a **"Planejador de elenco"** junto com a entrega da fatia 1, nos
   lugares visíveis que a F1 listou (navbar desktop e mobile, `<title>`, `<h1>`, card do import
   ESPN). **As URLs não mudam.**
   *Motivo:* a tela deixa de ser só projeção de cap quando o horizonte entra. Manter as URLs
   preserva links e o destino que o [[UX28]] vai usar.
9. *Ajustada (REFINE2, decisão 4: a barra recalcula as vagas que já mostra, sem terceira
   leitura).* **Vagas:** a fatia 2 mostra o **efeito na folha** e **não responde "cabe mais um?"**. Ela herda
   o que o [[UX31]] decidir, sem criar uma terceira leitura de vaga.
   *Motivo:* as duas réguas já discordam no próprio time do exemplo da F1 (0 × 1 vaga), e a
   decisão é de liga.

##### Fatias

> ⛔ *Superada (REFINE2, decisão 1):* as fatias 2 e 3 deram lugar às fases 1 e 2 do bloco
> vigente. As fatias 0 e 1 foram entregues.

| Fatia | Escopo | Depende de | Fica fora |
|---|---|---|---|
| **0 — [[UX30]]** ⚠️ implementada 11/12 (MAN-UX30), aguardando smoke em prod | Zerar o cenário inteiro (rookies e keep/corte) ao trocar de time no seletor. Na F2 entrou também a guarda de ordem da carga do time (troca rápida A → B → A), por decisão do owner | — | Persistência de cenário. Busca e filtro do board (navegação, não simulação) |
| **1 — Horizonte** ⚠️ implementada 11/12 (MAN-C2-F2A), aguardando smoke em prod — decisões do parecer no bloco abaixo | Por jogador e por temporada (`current+1` até o fim do contrato): ano de contrato, **piso certo** (o salário atual sob valorização; **$1** no ano 2 de waiver/FA, P1 da F1) e **valor pela hipótese de ESPN** lado a lado, encadeando `apply_season_rollover` (⛔ nunca `full_contract_table`/`compute_salary_for_year`, P2 da F1). Tabela ESPN por temporada como insumo trocável, com a fonte na tela. Contrato vencido aparece como tal e sai da soma. Folha por temporada rotulada "comprometido sob contrato". Tag de vencimento vinda do servidor (fim da réplica JS `contract_year >= 4`). Renomeação para "Planejador de elenco" | [[F16]] resolvido ou contornado sem criar segunda definição | Renovação (fatia 3), aquisições (fatia 2), tabela prevista, persistência |
| **2 — Aquisições** | No mesmo POST `/budget`, no molde dos `rookie_sids`: trade (jogador real de qualquer time com o contrato dele + link para `/trades`), leilão (slot genérico com lance, `year1_salary`), waiver/FA sem contrato prévio (`year1_salary` → ano 2 por `waiver_year2_salary`). Mostra o efeito na folha de cada temporada do horizonte | Fatias 0 e 1. [[UX28]] recomendável antes, não bloqueante | Re-add com régua vivo × morto. Resposta a "cabe mais um?" ([[UX31]]). Valor dynasty. Escolha de jogador real no leilão |
| **3 — Renovação** | Previsão da renovação no ano seguinte ao vencimento, consumindo a tabela ESPN **prevista** como insumo trocável da fatia 1 | Fatia 1. **Previsão da tabela ESPN — frente sem registro no ecossistema** (ver abaixo) | Uso da tabela prevista pelo rollover real |

**Dependência da fatia 3 — onde está a previsão da tabela ESPN (procurado em 11/12/2026):**
nenhum registro. Busca por "previsão/forecast/predict/projeção" próximos de "ESPN/tabela/valor"
nos docs do Manager (`improvements*.md`, `manager_devplan.md`, `manager_vision.md`, `AGENTS.md`),
do Optimizer (`optimizer_improvements.md`, `optimizer_devplan.md`, `optimizer_vision.md` e
handoffs de 09–10/12), do Predictor (`CLAUDE.md`, `predictor_devplan.md`, `README.md`, handoff),
da raiz (`ROADMAP.md`, `CONTEXT_FANTASY_PROJECTS.md`, `BRIEFING_TRADE_VALUES.md`) e nas memórias do
Claude Code. Vizinhos que **não** são esta frente: `P8` MVO do Predictor (trajetórias de valor,
`ROADMAP.md:38`) e o prior de draft que o Predictor publica no `optimizer.db`
(`handoff_code_optimizer_10_12_2026_s2.md:36`). ⛔ O registro da frente fica para decisão do owner;
quando existir, a dependência da fatia 3 aponta para ele. **14/12 (MAN-C2-REFINE2):** registrada
como **[[C3]]**, dependência da fase 2.

##### Questões em aberto (para o parecer pré-execução da F2 de cada fatia)

- ~~**Fatia 1:** como a cadeia para no vencimento sem criar uma segunda definição de contrato
  vencido, dado que `apply_season_rollover` renova sempre.~~ Respondida pela D1 da F2A (abaixo).
- ~~**Fatia 1:** o que acontece com as colunas "Sal `<alvo>`" e Δ que existem hoje, para que nada se
  perca por silêncio.~~ Respondida pela D2 da F2A (abaixo).
- **Fatia 3:** onde a previsão da tabela ESPN é produzida, como ela se distingue da tabela
  oficial e a garantia de que o rollover real não a consome. *Transferida para o [[C3]]
  (REFINE2).*

#### Fatia 1 — horizonte (MAN-C2-F2A, 11/12/2026) — retirada da tela na F2B; sem smoke próprio (a ausência foi confirmada no smoke de 14/12)

> **14/12 (MAN-C2-REFINE2):** a fatia está entregue e em produção, e a **retirada da tela e das
> respostas ao cliente foi decidida** (decisão 2 da especificação vigente). A retirada é escopo da
> próxima F2 (fase 1). O módulo puro e a suíte ficam. As decisões D2, D3 e D4 abaixo estão
> superadas na tela, e D1, D5 e D6 seguem vigentes (tabela de correspondência no bloco vigente).

##### Decisões do owner no parecer

- **D1 — opção A: o vencimento é o sinal do motor.** A cadeia encadeia `apply_season_rollover`
  e para quando o motor devolve ano 1, que é o sinal de renovação (o mesmo que o rollover real
  usa para contar renovações). O valor da renovação é descartado no servidor e nunca chega à
  tela. O piso é a mesma cadeia com a tabela ESPN zerada. A folha de cada temporada usa a régua
  única (`roster_salary`). O código novo fica num módulo puro próprio.
  *Motivo:* uma definição de "vencido" só, a do motor. Comparar `contract_year` com o tamanho do
  contrato no horizonte criaria a segunda. Com ESPN zero, a valorização devolve o salário
  anterior e o ano 2 de waiver/FA devolve $1, que é exatamente o piso (P1 da F1), sem regra
  própria.
- **D2 — opção ii: a 1ª coluna do horizonte substitui "Sal `<alvo>`", e o Δ vem do servidor.**
  *Motivo:* o Δ e a coluna antiga eram as duas contas que o cliente fazia
  (`next_salary − salary` e `contract_year >= 4`). Mantê-las ao lado do horizonte daria dois
  números para a mesma temporada.
  ⚠️ **A barra fixa do topo segue na projeção de uma temporada** (`compose_budget` →
  `project_next_salary`). Ela pode divergir do horizonte nos casos do [[F16]] (contrato no ano 4
  sem ESPN: a projeção repete o salário e o rollover renova a $1). O alcance hoje é zero. O
  horizonte usa a cadeia do rollover, por isso não herda o F16.
- **D3 — opção b: campo novo na resposta do `/budget`.** `horizon_totals` só é calculado quando
  o planejador manda `horizon: true`. A `/league` e o `/team` não ganham custo nem mudam de
  resposta, e um teste garante isso. Um aviso na tela diz que os rookies do cenário não entram no
  horizonte.
  *Motivo:* a folha comprometida respeita o keep/corte do cenário, e o `/budget` é a porta que já
  recebe esse cenário. O opt-in deixa os outros consumidores como estão.
- **D4 — opção b, com ajuste do owner.** Quando piso e hipótese são iguais, o número único
  aparece como **piso ("mín $X")**, nunca como valor certo nem como salário previsto. A hipótese
  aparece separada só quando difere. A legenda explica que ela coincide com o piso enquanto a
  fonte for a tabela atual repetida.
  *Motivo:* com a mesma tabela repetida, a valorização já está aplicada ao salário gravado. Na
  liga de hoje, nenhuma célula dos 12 times tem piso diferente da hipótese. Duas colunas iguais em toda
  célula seriam ruído, e um número sem rótulo seria lido como previsão.
- **D5 — sim: a página entra na sonda visual O7, com 390 px coberta.**
- **D6 — sim: o nome passa a "Planejador de elenco"** no título (`<h1>`), na navbar desktop e
  mobile, no `<title>` e no card do import ESPN. As URLs não mudam.
- **Premissa 2:** a hipótese lê a **mesma coluna que o rollover real lê** (`Player.espn_ref_value`).
  A fonte exibida descreve o **último import ESPN registrado, de qualquer season**, porque essa
  coluna é materializada por todo import (limite declarado do [[OFF26-25]]).
- **Premissa 3:** os rótulos deixam claro que a barra do topo e a folha comprometida são
  **grandezas diferentes**. A barra inclui os rookies do cenário e, para contrato no ano 4 antes
  do rollover, o salário estimado da renovação. O "comprometido sob contrato" não inclui nenhum
  dos dois.
- **Premissa 6:** o registro do [[UX30]] e a lista de suítes do `CLAUDE.md` foram corrigidos
  nesta fatia, com a contagem real de 34 arquivos de teste (35 com a suíte nova).
- **Ajustes do checklist:** (1) a guarda de cliente proíbe aritmética sobre salário, comparação
  de ano de contrato e derivação de Δ, e **libera explicitamente a ordenação por valor
  numérico**, com um caso no teste. (2) O transbordo do documento a 390 px, causado pela tabela
  do projector, foi corrigido pelo contêiner de rolagem desta fatia, com a medição de antes e de
  depois registrada abaixo.

##### O que mudou

- **[contract_horizon.py](contract_horizon.py) (novo, puro):** `horizon_seasons`,
  `player_horizon` (cadeias de hipótese e de piso, com asserção de que as duas concordam no
  vencimento e no ano), `is_last_year`, `first_season_delta`, `horizon_totals` (régua única) e
  `repeated_table` (o insumo trocável de hoje). ⛔ Sem `full_contract_table`,
  `compute_salary_for_year`, `project_next_salary` e sem comparar `contract_year`.
- **[routes/salary.py](routes/salary.py):** o GET do projector devolve, por jogador, `horizon`,
  `last_year` e `delta` (`next_salary` continua no payload), e `horizon_meta` (temporadas e fonte
  da tabela de cada uma). O POST `/budget` devolve `horizon_totals` só com `horizon: true`.
  `compose_budget`, `draft_budget` e o campo `budget` não mudaram.
- **[models.py](models.py):** `latest_espn_import(None)`, passado explicitamente, devolve o último
  import de qualquer season. A guarda do [[OFF26-25]] recusou a consulta inline que a 1ª versão
  fazia. Os consumidores atuais passam a season e não mudam. ⚠️ **Desfeito pelo sub-fix
  MAN-C2-F2A-FIX (abaixo):** o nulo como curinga abria o gate do rollover.
- **[cap_projector.html](templates/cap_projector.html):** colunas `current+1..+3` com "mín $X",
  "hip. $Y" (só quando difere), "ano N" e "vencido". O Δ fica logo após a 1ª coluna, só em modo
  projetado. A tag "ANO 4" vem de `last_year`. Rodapé com três linhas: comprometido (piso),
  comprometido (hipótese) e jogadores sob contrato, preenchidas pelo `/budget`. Legenda com a
  fonte de cada temporada. Tabela e board de rookies dentro de `.table-scroll`. Nome novo no
  título e no `<h1>`.
- **[style.css](static/style.css):** `.table-scroll` e as classes `hz-*`.
- **Nome:** [base.html](templates/base.html) (navbar desktop e mobile),
  [espn_import.html](templates/espn_import.html) (card) e, como 6º lugar, o tooltip "mesma conta
  do Planejador de elenco" no [team_detail.html](templates/team_detail.html). É só texto: o
  horizonte não aparece no `/team`.
- **Sonda O7:** página `planejador` servida por **servidor efêmero** (`servidor: True` +
  `espera`), com cookie de sessão e `--css` valendo por rota interceptada. Config sem `espera` é
  recusada.

##### Validação (cópia do banco, sync e bootstrap do CSV neutralizados; `dynasty.db` com md5 inalterado)

| Caso | Esperado | Obtido |
|---|---|---|
| Odunze | 2027 ano 4 piso $29; 2028/2029 vencido | ✓ (Δ $0) |
| Harvey | 2027 ano 3 e 2028 ano 4, piso $7; 2029 vencido | ✓ |
| Hibner | 2027 ano 2 / 2028 ano 3 / 2029 ano 4, piso $1, hip. $1 | ✓ |
| Jogadores sob contrato (Cangaceiros) | 23 / 21 / 16 | ✓ (API e tela) |
| Folha comprometida, piso e hipótese | $129 / $86 / $70 nas duas leituras, conferido por consulta independente (sqlite sem ORM + cadeia à mão) | ✓ |
| Coluna 2027 × rollover real | igual nos 12 times | 0 divergências |
| Valor de renovação na saída | nenhum | 0 células vencidas com número |
| Corte do Odunze | comprometido 2027 cai $29 | $129 → $100, 23 → 22 |
| `/budget` sem a flag | sem `horizon_totals`; `budget` idêntico | ✓ |
| Nome em 5 lugares + URL | presente; `/cap_projector` 200 | ✓; "Cap Projector" não aparece mais na página |
| Erros de JS na página | nenhum | 0 |

- **Suíte nova `contract_horizon_test.py` (19):** fidelidade à cadeia do rollover (valorização,
  waiver ano 1→2, FA, ano 3→4→vencido, ano 4, rookie, sem ESPN/F16), igualdade da 1ª coluna com
  `apply_season_rollover(p)`, piso pela tabela zerada, ausência de valor de renovação, totais pela
  régua única (IR conta, cortado sai), fonte = último import de qualquer season, opt-in do
  `/budget` (espião que falha se o horizonte for calculado sem pedido), isolamento da `/league` e
  do `/team` (espiões no card com zero chamadas) e guarda de cliente com o caso de ordenação
  liberada. ⭐ Controle positivo: os trechos removidos do template disparam a guarda, e o
  template do `154b9be` inteiro acusa 3 violações.
- **`cap_projector_scenario_test.py`:** mocks atualizados para o payload novo; o corpo esperado
  ganhou `horizon: true`. 6 OK.
- **35 suítes, 954 testes, todas verdes.** `template_js_test` incluída.
- **Sonda O7:** exit 0 em 5 páginas × 4 larguras. Antes, a 390 px o documento rolava na
  horizontal (scrollWidth 639 para 390 de viewport, só classes da tabela). Depois: 390/390, e a
  tabela rola dentro do próprio contêiner. ⭐ Controle positivo: `--css` com a folha do HEAD
  acusa `overflow_documento` a 390 px.

**Para ✅ da fatia:** smoke do owner em produção, depois de confirmar no painel do Render que o
deploy live é o commit desta sessão. O C2 segue 🔲.

##### Sub-fix MAN-C2-F2A-FIX (11/12/2026): leitura estrita por season restaurada

**Causa:** na fatia 1, `latest_espn_import(None)` passou a significar "último import de
qualquer season", para alimentar a fonte do horizonte. O gate do rollover
(`espn_final_import`, fonte única do [[OFF26-25]]) repassa a season a essa leitura sem tratar
nulo. Com season nula, ele devolveria o import `final` de qualquer ano e deixaria de falhar
fechado. Confirmado contra o código: no `8169237`, `espn_final_import(None)` devolve o `final`
de 2027 quando ele é o mais recente do log. O alcance era zero, porque todo chamador passa
`season + 1` ou `next_season`.

**Chamadores levantados:** `espn_final_import` em `routes/admin.py` (preview),
`routes/league.py` ×2 (selo PROV) e `routes/offseason.py` (passo 4). `latest_espn_import` no
próprio gate, em `routes/admin.py` (preview), `routes/offseason.py` (recusa do `do_rollover`) e
`routes/salary.py` (banner ESPN e fonte do horizonte, o único com `None`).

**O que mudou (aprovado pelo owner, itens 1 a 8):**
- `latest_espn_import(season)` volta a ser estrita: season nula devolve None.
- A leitura "último import de qualquer season" ganha identidade própria,
  `latest_espn_import_any_season()`, com um consumidor só: `routes/salary._horizon_meta`.
- `espn_final_import` checa season nula por conta própria. É redundante de propósito, para que
  o gate não dependa da leitura para ser estrito.
- Guardas novas: nenhum chamador em `routes/` passa `None` às leituras por season, e a leitura
  sem season não aparece no gate, no rollover, no preview nem no selo PROV. A guarda AST de
  season literal passou a cobrir a leitura nova.

*Motivo:* um nulo com significado de curinga numa leitura compartilhada pelo gate transforma um
erro de chamada em aprovação silenciosa. Pela decisão do owner de 14/08/2026, o gate prova o
import mais recente da season alvo e nada além disso.

**Validação:** 5 testes novos no `espn_gate_test.py` (33 → 38). Os 33 antigos passam sem edição,
logo o critério para seasons válidas não mudou. ⭐ Controle positivo: contra o `models.py` do
`8169237`, os dois testes de season nula falham. A fonte exibida no planejador, medida numa
cópia do banco, é idêntica à do `8169237` (2026 · final · 17/08/2026 21:24 UTC). 35 suítes /
959 testes verdes; `dynasty.db` com md5 inalterado. Sem schema, sem dados, sem template.

#### CONTEXTO
Pedido do owner em 11/12/2026, na sessão de planejamento: uma página de "planejador de elenco". O
owner fechou três decisões de escopo (abaixo) e nada foi diagnosticado contra o código ainda.

#### PROBLEMA / OPORTUNIDADE
O cap projector responde a uma temporada-alvo: keep/corte, rookies e bid. Duas perguntas de
planejamento ficam sem resposta: como a folha e os contratos do time evoluem nas temporadas
seguintes, e o que acontece com elenco e cap se o time adquirir um jogador. Hoje o owner faz essas
contas de cabeça ou fora do app.

#### DISCUSSÃO
- **Horizonte de contratos:** só parte dele é fato. São certos o ano de contrato de cada jogador em
  cada temporada, a temporada em que o contrato vence e o piso de salário, já que a valorização
  nunca reduz salário dentro do contrato. São hipótese a valorização acima do piso e o salário de
  renovação, porque dependem de tabelas ESPN que ainda não existem. A tela precisa separar
  visualmente o certo do hipotético, senão o número de 2028 é lido como previsão.
- **Simulação de aquisições:** os canais têm regras de contrato diferentes (trade traz o contrato
  do jogador; leilão abre ano 1 pelo lance; waiver/FA depende da régua de contrato vivo × morto). A
  simulação precisa consumir as mesmas decisões canônicas que as portas reais usam.
- O app já tem um simulador de trades puro e o cap projector já tem cenário keep/corte; o risco do
  item é criar uma segunda definição de qualquer um dos dois.

#### DECISÕES JÁ TOMADAS (owner, 11/12/2026)
- **Funções do planejador:** horizonte de contratos e simulação de aquisições. Cenários salvos e
  composição por posição ficaram fora.
- **Superfície:** evoluir o cap projector, sem página nova, para não criar uma quarta superfície de
  time enquanto [[UX28]]/[[UX29]] discutem reduzir as existentes.
- **Dados:** só contrato, salário, ESPN e cap do próprio Manager. Sem valor dynasty e sem dados do
  Optimizer/Predictor.
- **Consequência das decisões acima:** simulação pura, nada persiste, sem mudança de schema.

#### ALTERNATIVAS DESCARTADAS
- Página nova no Manager: rejeitada pelo owner em favor de evoluir o cap projector.
- Planejador no Optimizer: rejeitado porque o escopo escolhido é mecânica de contrato e cap,
  domínio do Manager.
- Persistência de cenários: não selecionada pelo owner nesta rodada.

#### QUESTÕES EM ABERTO (⛔ nenhuma arbitrada no registro)
Para a F1 responder antes de qualquer F2:
1. **Horizonte:** quantas temporadas o motor salarial consegue projetar hoje e com quais insumos?
   Qual hipótese de ESPN futuro é defensável (piso apenas; ESPN atual mantido constante; ambos lado
   a lado)? A decisão final é do owner.
2. **Renovação pós-ano 4:** no regulamento e no código ela é automática ou escolha do owner? Isso
   muda o que o horizonte mostra no ano de vencimento.
3. **Trade:** a simulação de aquisição por trade reusa o simulador de trades existente, encaminha
   para ele ou precisa de algo que ele não entrega (efeito no cap das temporadas seguintes)?
4. **Waiver/FA e leilão:** quais decisões canônicas (régua de contrato, regra de salário por canal)
   a simulação precisa consumir, e elas são chamáveis sem escrever no banco?
5. **Réplicas:** a lógica de projeção de salário, de contagem de vaga e de budget existe em mais de
   um lugar (Python, JS inline dos templates, outros módulos)? O item não pode nascer sobre uma
   réplica.
6. **Fase:** como o horizonte convive com a temporada-alvo por fase do cap projector, e o que ele
   mostra antes e depois do rollover?
7. **[[C1]]:** o modo "drop programado" já está coberto pelo cenário keep/corte atual? Se sim,
   propor o destino do C1.
8. **[[UX30]]:** o estado de cenário que não reinicia ao trocar de time precisa ser corrigido antes
   de este item acrescentar mais estado de cenário?
9. **Fatiamento:** horizonte e aquisições são uma F2 ou duas? Propor a ordem.
10. **Nome e porta de entrada:** a tela continua "Cap Projector" ou passa a "Planejador de
    elenco"? Decisão do owner, a F1 só mapeia onde o nome aparece.

#### DEPENDÊNCIAS
- **Depende de:** decisão do owner sobre a hipótese de ESPN futuro; estado de [[UX28]] (chegada por
  time no projector) e [[UX30]].
- **Relaciona-se a:** [[C1]], [[UX24]], [[UX29]], [[Q1]], régua de contrato vivo × morto (família
  [[OFF26-37]]/[[OFF26-42]]).
- **Bloqueia:** nada.

#### ANÁLISE PRÉVIA DO REGISTRO (11/12/2026 — o que se mediu no backlog antes de escrever)
Estado conferido no Status Rápido de hoje (o prompt foi escrito sobre o backlog de 19/11; nada
mudou nesses itens desde então): [[C1]] 🔲 Média · [[UX24]] 🔲 Baixa · [[UX28]] 🔲 Média (Opção 1
decidida em 19/08, F2 não executada — o projector **segue sem chegada por time**) · [[UX29]] 🔲
Baixa · [[UX30]] 🔲 Baixa · [[Q1]] 🔲 Média. **Nenhuma absorção nem duplicata:**
- **[[C1]] — sobreposição PARCIAL, já prevista pela questão 7.** O cenário keep/corte (F10/[[DP2]])
  cobre "planejar cortes"; o caso de uso do C1 "avaliar se há cap para receber um jogador numa
  trade" é parte da simulação de aquisições deste item. O destino do C1 fica para a F1.
- **[[Q1]] — vizinho, não duplicata.** Q1 é script CLI de comissário que roda **um** rollover da
  liga inteira em memória para validar antes do passo 4; este item é tela de owner, multi-temporada
  e por time. Compartilham as funções puras do `salary_engine` que a Q1 cita
  (`full_contract_table`, `project_next_salary`, `valorization_rule`) — candidatas a insumo da
  questão 1, ⛔ não verificadas no código neste registro.
- **[[UX24]] — vizinho.** Mesma família "projeção `current+1`" (rótulo pós-rollover); toca a
  questão 6.
- **Itens fora da lista do prompt que a F1 deve ler:** [[UX31]] 🔲 (contagem de vaga com IR
  diverge entre projector e Hub, suspenso por decisão de liga — toca a questão 5 e qualquer
  "vagas" da simulação de aquisição); [[OFF26-19]] 🔲 (IR no ano 4 fora de `renewal_candidates` —
  toca a questão 2); [[OFF26-20]] ⚠️ (`fa_waiver` fora de `_WAIVER_TYPES` — regra de ano 2 de
  waiver/FA, toca as questões 1 e 4); [[L4]] 🔲 (o gate de projeção não reabre no ciclo seguinte —
  toca a questão 6).
- **Namespace:** `C2` é o próximo livre da família **no Status Rápido** (só existia `C1`). ⚠️ O
  `manager_devplan.md:140` usa o rótulo `C2` para a subcamada histórica "init_data.py" da Camada C
  (deploy, 02/04/2026) — **mesma sombra que o `C1` do backlog já convive** (`devplan:139`); o
  Status Rápido é o namespace de referência.

#### F1 (MAN-C2-F1, 11/12/2026 — read-only; banco local em `mode=ro`, motor chamado direto, nada escrito)

**Veredito de escopo:** nada invalida as três decisões do owner. Cinco premissas caem ou ficam
parciais, e elas mudam o desenho: **qual função do motor serve de base para o horizonte**, o que
conta como "certo" e o que a simulação de waiver consegue decidir sem rede. ⛔ Nenhum desenho-alvo
foi arbitrado.

##### 1. Premissas do registro e do prompt contraditas pelo código

| # | Premissa | O que o código e o banco mostram | Parecer |
|---|---|---|---|
| P1 | "O piso do salário é certo, a valorização nunca reduz salário" | Vale **dentro** do contrato (`valorization_rule` = `MAX`, [salary_engine.py:84-91](salary_engine.py#L84-L91)). Na **renovação** o salário volta para `floor(ESPN_adj)` ([salary_engine.py:208-211](salary_engine.py#L208-L211)) e **pode cair**: Odunze $29 → $16 em 2028 com a ESPN de hoje. No ano de renovação, e no ano 2 de waiver/FA, o único piso certo é **$1** | **Premissa parcialmente falsa** |
| P2 | "O motor projeta várias temporadas" (questão 1) | A única função multi-temporada é `compute_salary_for_year`/`full_contract_table` ([salary_engine.py:104-173](salary_engine.py#L104-L173)), e ela **reconstrói a partir do valor do ano 1**, não do salário gravado. **195 de 282** jogadores rosterados não têm `SalaryHistory` de ano 1 no banco local. RJ Harvey: a reconstrução dá $1 no ano 2, mas o real é $7. É a mesma armadilha que o T4 do [[OFF26-20]] mediu na coluna PROJ (26/248 superestimados) | **Premissa falsa para o horizonte.** A base viável é encadear `apply_season_rollover` (pura, não muta, [salary_engine.py:197-220](salary_engine.py#L197-L220)), que **é a função do rollover real** |
| P3 | `project_next_salary` e o rollover são a mesma conta | **Divergem sem ESPN:** com `espn_ref_value` 0/None, `project_next_salary` devolve o salário atual ([salary_engine.py:185-186](salary_engine.py#L185-L186)), mas `apply_season_rollover` renova a **$1**. Medido: ano 4 a $29 sem ESPN dá projeção $29 e rollover $1. **Alcance hoje: 0** (não há ano 4, e nenhum ano 3 tem ESPN 0 com salário > $1). Para o horizonte, encadear `project_next_salary` herdaria a divergência na renovação | **Achado novo** (registro como item é decisão do owner) |
| P4 | Exemplo com "um jogador no ano 4" | **Zero jogadores em ano 4** no banco: ano 1 = 108, ano 2 = 82, ano 3 = 92. Os contratos mais antigos começaram em 2024, então os primeiros vencimentos são no fim de **2027** e as primeiras renovações em **2028** | **Premissa falsa.** O exemplo usa o ano 3 mais próximo do vencimento |
| P5 | "Waiver/FA depende da régua vivo × morto" | Só para o **re-add** de quem já teve contrato (76 `Player` dropados). Para quem nunca esteve rosterado, a régua não decide nada: é sempre ano 1 a $1 (`year1_salary`). E a régua **pura** (`decide_readd`) pede a janela `waiver_clear_days`, que **só existe ao vivo na API** (nenhum cache: [contract_regua.py:99-103](contract_regua.py#L99-L103), `off26_42_fix.py:260`) | **Premissa parcial.** Decidir vivo × morto numa simulação exige rede no caminho de página ou uma simplificação |
| P6 | "O app já tem um simulador de trades puro" | `_compute_cap_impact` ([trades.py:148-232](routes/trades.py#L148-L232)) lê ORM (`Team.total_salary`) e o cache de valor dynasty. Só calcula a **folha corrente** antes e depois. Não conta vagas, não projeta temporadas e traz valor dynasty, que a decisão 3 exclui | **Premissa parcial.** Ver questão 3 |

**Comportamentos que o cap projector já tem e o registro não menciona:**

| Comportamento | Onde | Parecer |
|---|---|---|
| **Board de rookies (DP1/DP2/DP3):** é a simulação de aquisição por **um canal** (rookie draft), com `rookie_sids` no mesmo POST `/budget` | [salary.py:219-240](routes/salary.py#L219-L240), [cap_projector.html:300-417](templates/cap_projector.html#L300-L417) | **Premissa falsa por omissão:** a simulação de aquisições **já existe** para um canal. O C2 a **estende**, e o rookie é o molde (estado no cliente, cálculo no `/budget`) |
| Modo corrente × projetado e alvo por fase (UX23/D9) | [models.py:552-575](models.py#L552-L575), [salary.py:50-56](routes/salary.py#L50-L56) | **Deslocamento:** o horizonte precisa se ancorar nisso (questão 6) |
| Banner de status ESPN + selo PROV (UX26) | [salary.py:118-156](routes/salary.py#L118-L156) | Já é um marcador "certo × hipotético" para **uma** temporada; candidato a ser reaproveitado |
| Contagem ativo/IR + "cortar ≥N" (UX25-b), Bid Máximo, vagas e alertas (UX18) | [salary.py:242-261](routes/salary.py#L242-L261) | Já é a contagem de vaga da simulação. Carrega a divergência do [[UX31]] |
| Colunas "Sal `<alvo>`" e Δ (só no modo projetado) | [cap_projector.html:147-178](templates/cap_projector.html#L147-L178) | **Risco de perda não intencional** se o horizonte as substituir sem dizer |
| Tag "ANO 4", "Manter/Cortar todos", ordenação por posição | [cap_projector.html:160](templates/cap_projector.html#L160) | Mantidos. A tag é réplica em JS (ver réplicas) |
| ⭐ **Hoje o projector já projeta 2027 com a ESPN de 2026** | Estado local: `rollover_done=true` + 54 `fa_auction` 2026 ⇒ alvo **2027** (projetado). O store só tem a season **2026** (288 linhas, 201 finais); `latest_espn_import(2027)` = nada, então o banner diz "Valores ESPN não importados — projeções baseadas em dados anteriores" | **A hipótese "ESPN atual constante" já está em produção** para uma temporada, com aviso. O C2 decide se a estende |
| `budget` do GET `/api/cap_projector/<time>` (base corrente) | [salary.py:144](routes/salary.py#L144) | Payload **morto**: o JS só usa o POST `/budget`. Fica como nota, não como achado |

##### 2. As 10 questões

1. **Horizonte: quantas temporadas e com quais insumos?** O encadeamento `apply_season_rollover`
   não tem limite. O insumo por temporada é **uma** tabela ESPN, a da temporada de destino (o
   rollover para `s+1` usa a ESPN importada em agosto de `s+1`, `new_espn_adj`). Hoje o store só
   tem 2026, então **toda** temporada ≥ 2027 é hipótese acima do piso. Três temporadas à frente
   cobrem o fim de **todo** contrato vigente (ano 1 em 2026 vence em 2029). **Certo:** ano de
   contrato por temporada, temporada de vencimento e piso = salário atual enquanto o contrato não
   vence. **Hipótese:** valor acima do piso, ano 2 de waiver/FA (`0,8×ESPN`) e a renovação inteira.
   Opções de ESPN futura: ver §5.
2. **Renovação pós-ano 4.** No **regulamento** é opção do owner: "6.9 … o owner em questão **pode**
   renovar o contrato automaticamente por mais 4 anos", com valor = ESPN do ano seguinte. No
   **código** é incondicional: o rollover renova todo não-dropado em ano 4
   ([offseason.py:757-767](routes/offseason.py#L757-L767)). A escolha existe **operacionalmente**:
   em 2026 o rollover rodou em 17/08 e os cortes em 20/08, então o owner "recusa" cortando depois
   de ver o salário renovado. Efeito no horizonte: no ano de vencimento o planejador pode mostrar
   a renovação como **cenário** (renovar a $X hipotético × liberar $Y), o que conversa com o
   keep/corte já existente.
3. **Trade.** O simulador entrega só a folha corrente dos dois lados. Faltam vagas, temporadas
   seguintes e o filtro sem valor dynasty. Como a trade **carrega o contrato** (regulamento 6.7),
   receber um jogador no planejador não precisa de regra nova: é pôr o `Player` real no cenário e
   encadear o contrato **dele**. O lado que sai já é o toggle keep/corte. Opções em §5.
4. **Canais e decisões canônicas (todas puras, nenhuma escreve):**

   | Canal | Decisão canônica | Chamável sem escrita? | Insumo que falta na simulação |
   |---|---|---|---|
   | Trade | Nenhuma: o contrato viaja (6.7) | Sim, é o estado gravado do `Player` | — |
   | Leilão | `year1_salary("auction_draft", lance, espn)` = lance ([salary_engine.py:70-81](salary_engine.py#L70-L81)) | Sim | Lance (input do owner). ESPN do jogador para o ano 2 em diante |
   | Rookie | `year1_salary("rookie_draft", 0, espn)` | Sim, já em uso no `/budget` | — |
   | Waiver/FA sem contrato prévio | `year1_salary` → $1. Ano 2 via `waiver_year2_salary` | Sim | ESPN do ano 2 (hipótese) |
   | Waiver/FA re-add (contrato prévio) | `contract_regua.decide_readd` (pura, sem banco) | Sim, **mas** pede `add`/`drop` com `ts` e `window_ms` | `waiver_clear_days` **só ao vivo na API**. A data do drop existe em `PlayerHistory` (275 eventos `drop`) |

   ⛔ `record_acquisition` é a porta de **escrita** ([models.py:382](models.py#L382)): a simulação
   não pode chamá-la. Ela compõe `year1_salary` com a escrita, então a simulação chama
   `year1_salary` direto, como o board de rookies já faz.
5. **Réplicas:** ver §4. Resumo: **a projeção de uma temporada é fonte única**
   (`project_next_salary`). **Há duas réguas de vaga** (a do [[UX31]]) e **duas funções de
   projeção que não concordam** (P2 e P3). O item **não pode nascer sobre `full_contract_table`**.
6. **Fase.** A base do horizonte é sempre o **salário gravado = `current_season`**. Pré-rollover,
   a primeira coluna projetada é `current+1`. Pós-rollover com o leilão pendente (modo corrente),
   o gravado já é a temporada-alvo e o horizonte começa em `current+1`. Pós-leilão (o estado de
   hoje), o alvo volta a `current+1`. O `planning_target_season` é **autossustentável** (evidência
   de `fa_auction`) e **não** sofre o [[L4]]. ⚠️ Mas o [[L4]] mantém **fechada** a projeção da
   `/league` e do `/team/<id>` (`rollover_done` nunca volta a `"false"`): hoje o projector mostra
   2027 e o Hub não mostra projeção nenhuma. Se o horizonte aparecer fora do projector, herda o L4.
7. **[[C1]].** O "drop programado" está **coberto** pelo keep/corte do F10/[[DP2]] (toggle por
   jogador, nada persiste, budget recalculado no backend). O segundo caso de uso do C1, "cap para
   receber um jogador numa trade", é exatamente a aquisição por trade do C2. Opções em §5.
8. **[[UX30]].** Confirmado no código: `scenario` (Set de rookies) é estado de módulo e o
   `loadTeam` não o limpa ([cap_projector.html:115-131](templates/cap_projector.html#L115-L131),
   [:305](templates/cap_projector.html#L305)). O `keepState` é por `player.id` e **não** vaza
   entre times (cada jogador é de um time só). O C2 acrescenta **mais** estado de cenário do mesmo
   tipo, então cada aquisição simulada herdaria o vazamento. **Parecer: o UX30 entra antes** (ou
   como fatia 0 da F2), e a pergunta em aberto dele (cenário do usuário ou do time) precisa de
   resposta antes, porque define a regra que o estado novo vai seguir.
9. **Fatiamento:** ver §6.
10. **Nome: onde "Cap Projector" aparece.** Navbar desktop ([base.html:33](templates/base.html#L33))
    e mobile ([base.html:135](templates/base.html#L135)), `<title>` e `<h1>`
    ([cap_projector.html:2](templates/cap_projector.html#L2), [:9](templates/cap_projector.html#L9)),
    card do import ESPN ([espn_import.html:80](templates/espn_import.html#L80)) e comentários
    ([cuts.html:43](templates/cuts.html#L43), [team_detail.html:50](templates/team_detail.html#L50)).
    URLs: `/cap_projector` e `/api/cap_projector/*`. Renomear o texto custa 5 sítios visíveis.
    Mudar a URL é outra decisão, porque o [[UX28]] vai apontar o Hub para ela.

##### 3. Exemplo trabalhado — Cangaceiros da Colina (team_id 5)

**Elenco no banco local:** 23 jogadores (2 em IR: Randall e Stribling), folha **$129**. Por ano de
contrato: **ano 1 = 16 · ano 2 = 5 · ano 3 = 2 · ano 4 = 0 → 23 = total do elenco ✓.** Valores
gerados pelo `salary_engine` chamado direto (script de leitura no scratchpad, não commitado),
encadeando `apply_season_rollover(p, new_espn_adj=E)`. ESPN = `espn_ref_value` gravado (tabela 2026,
já ajustada ×1,2).

| Jogador | Hoje (2026) | Vence | Hipótese | 2027 | 2028 | 2029 |
|---|---|---|---|---|---|---|
| **Rome Odunze** (WR, `auction_draft`, ESPN 16) | $29 · ano 3/4 | fim de 2027 | A — ESPN constante | $29 · ano 4 | **$16 · renov. ano 1** | $16 · ano 2 |
| | | | B — só piso (ESPN 0) | $29 · ano 4 | $1 · renov. ano 1 | $1 · ano 2 |
| | | | C — ESPN ×2 (sensibilidade) | $29 · ano 4 | $32 · renov. ano 1 | $32 · ano 2 |
| **Matt Hibner** (TE, `free_agent`, ESPN 0) | $1 · ano 1/4 | fim de 2029 | A = B = C | $1 · ano 2 (`0,8×ESPN`) | $1 · ano 3 | $1 · ano 4 |
| **RJ Harvey** (RB, `rookie_draft`, ESPN 1) | $7 · ano 2/4 | fim de 2028 | A — ESPN constante | $7 · ano 3 | $7 · ano 4 | $1 · renov. ano 1 |
| | | | B — só piso | $7 · ano 3 | $7 · ano 4 | $1 · renov. ano 1 |
| | | | C — ESPN ×2 | $7 · ano 3 | $7 · ano 4 | $2 · renov. ano 1 |

**Certo × hipotético nas três linhas:** são certos o ano de contrato de cada temporada, a temporada
de vencimento e o piso **dentro** do contrato (Odunze ≥ $29 em 2027; Harvey ≥ $7 em 2027 e 2028).
São hipótese todo valor de renovação (Odunze 2028: de $1 a $32 conforme a ESPN) e o ano 2 do Hibner
(`0,8 × ESPN 2027`, piso $1). Conferência: `project_next_salary` dá $29, $1 e $7, igual à coluna
2027 da hipótese A. `compute_salary_for_year` reconstruindo do ano 1 dá **$1** para Harvey no ano
2 (real: $7), o que demonstra a P2.

⚠️ **O [[UX31]] aparece no próprio exemplo:** o time tem 23 jogadores com 2 em IR. O `draft_budget`
dá `empty_spots = max(0, 22 − 23) = 0` e a contagem do `/budget` dá **21/22 ativos**, ou seja,
**1 vaga**. A pergunta "cabe mais um jogador?" tem duas respostas para este time hoje.

##### 4. Réplicas (busca pelo formato de saída)

Padrões buscados em `*.py` e `*.html` (sem testes, `tools/` nem runners one-shot): `0.5*`, `0.8*`,
`*1.2`, `/1.2`, `contract_year >=|== 4|CONTRACT_LENGTH`, `contract_year + 1`, `MAX_ROSTER`,
`SALARY_CAP -`, `200 -`, `/200`, `empty_spots`, `cut_needed`, `is_on_ir`.

| Lógica | Sítios | Classe |
|---|---|---|
| Salário da próxima temporada | `project_next_salary` (fonte única: projector, `/budget`, `compose_budget`, PROJ do roster via `Player.projected_next_salary`) | **Nenhuma réplica** |
| Salário de várias temporadas | `compute_salary_for_year`/`full_contract_table` (só a calculadora `/api/salary/calculate`, [salary.py:82-103](routes/salary.py#L82-L103), com ano 1 informado pelo usuário) × `apply_season_rollover` (rollover real + preview admin, [admin.py:218](routes/admin.py#L218)) | **Duas funções que discordam a partir do estado gravado** (P2) |
| Próxima temporada sem ESPN | `project_next_salary` × `apply_season_rollover` | **Divergência na renovação** (P3), alcance 0 hoje |
| Salário de ano 1 por canal | `year1_salary` (fonte única, inclusive em `record_acquisition`). `routes/auction.py:7` importa `_floor` sem usar | **Nenhuma réplica** |
| Vencimento/renovação ("ano 4") | `Player.is_renewal_candidate` ([models.py:175](models.py#L175)), `admin.py:229` (com a constante) e **JS** `p.contract_year >= 4` ([cap_projector.html:160](templates/cap_projector.html#L160), literal) | **Réplica em JS com literal** |
| Constantes de cap | `SALARY_CAP`/`MAX_ROSTER`/`CONTRACT_LENGTH` definidas em `salary_engine.py` **e** `models.py` (`models.py:12,19`). Literal `$200` em [base.html:89](templates/base.html#L89) e [trades.html:380](templates/trades.html#L380) | **Réplica de constante** (exibição) |
| Vagas (contagem) | `draft_budget.empty_spots` = 22 − **todos** (IR conta) × `cut_needed` = **ativos** − 22 (IR fora), escrito duas vezes: [league.py:70-72](routes/league.py#L70-L72) e [salary.py:246-259](routes/salary.py#L246-L259) | **Duas réguas** (o [[UX31]]) **+ réplica inline** da segunda |
| Budget / bid | `draft_budget` via `compose_budget` (fonte única, F10/L3) | **Nenhuma réplica** |
| Cap restante | `SALARY_CAP − folha` inline em `league.py` (×4), `roster.py:118`, `trades.py:212`, `Team.cap_remaining` | Subtração de exibição: réplica trivial, não regra |
| Cap depois da trade | `trades.py:165-213` (folha ± salários, `over_cap` inline) × `draft_budget.over_cap` | **Segunda definição de `over_cap`** (mesmo predicado `> 200`) |
| Contrato por canal (vivo × morto) | `decide_readd` (única, guarda AST na suíte) | **Nenhuma réplica** |

##### 5. Opções com trade-offs (⛔ decisão do owner)

**ESPN futura (questão 1):**

| Opção | Mostra | Prós | Contras |
|---|---|---|---|
| H1 Só piso | Mínimo garantido | 100% fato | Renovação e ano 2 de waiver viram **$1**, número sem sentido e otimista demais |
| H2 ESPN atual constante | Estimativa central | É o que o projector **já faz** para uma temporada. Uma coluna só | Engana nos extremos (veterano em queda, rookie em alta). Precisa de selo forte de hipótese |
| H3 Piso + constante lado a lado | Faixa [certo, estimativa] | Separa certo × hipotético por construção (pedido da DISCUSSÃO) | Dobra as colunas. A renovação mostra $1 ao lado de $16 |
| H4 ESPN editável por jogador | Cenário do owner | Mais fiel à intenção | Mais estado de cenário (o [[UX30]] piora). Sem persistência, perde-se no reload |

*Parecer:* **H3 com a renovação destacada**: certo na cor normal, estimativa com selo, e a
renovação marcada como "decisão do owner" (questão 2). H2 sozinha repete o que já existe sem
corrigir a leitura de previsão.

**Trade (questão 3):** (T-a) só um link para `/trades` com `team_a`/`team_b` pré-selecionados (M14):
custo mínimo, sem efeito futuro. (T-b) o planejador aceita "receber jogador X" de qualquer time como
membro do cenário, encadeando o contrato **dele**; o lado que sai é o keep/corte; zero valor
dynasty; link para `/trades` para propor. (T-c) estender o `_compute_cap_impact` com horizonte: mexe
no simulador e traz valor dynasty para o planejador, o que conflita com a decisão 3.
*Parecer:* T-b + link.

**Leilão:** (L-a) slot genérico "lance $X numa posição", sem jogador: horizonte só com piso (H1)
para o ano 2+. (L-b) escolher jogador entre os FAs da liga (76 dropados no banco) ou do pool do
cache F13 (leitura sem rede, padrão O2): dá ESPN para H2/H3. *Parecer:* L-a primeiro, L-b depois.

**Waiver/FA:** (W-a) só "sem contrato prévio" (ano 1 $1 → ano 2 `0,8×ESPN`). (W-b) para dropado com
contrato, mostrar **os dois desfechos** lado a lado ("vivo: mantém $X ano Y" × "morto: ano 1 $1")
sem decidir, sem rede e sem réplica da régua. (W-c) chamar `decide_readd` com o drop do
`PlayerHistory` e um add sintético "agora": exige ler `waiver_clear_days` **ao vivo** no caminho de
página (contra o padrão O2) ou criar um cache dessa setting (escrita nova). *Parecer:* W-a + W-b.

**Destino do [[C1]]:** (a) fechar por absorção (cortes = F10/DP2 ✅; receber jogador = C2). (b)
manter como item só da metade "trade" e fechar quando a fatia de trade do C2 entrar. (c) manter
como está. *Parecer:* (a). A redação do C1 é anterior ao F10 e descreve o que já existe.

##### 6. Fatiamento proposto (⛔ decisão do owner)

| Fatia | Conteúdo | Depende de |
|---|---|---|
| **0** | [[UX30]]: regra de reset de cenário ao trocar de time | Resposta à pergunta do UX30 (usuário × time) |
| **1 — Horizonte** | Tabela por jogador × 3 temporadas, encadeando `apply_season_rollover` no backend (nova função **pura** no motor ou helper ao lado; ⛔ nunca `full_contract_table`), certo × hipotético conforme a hipótese escolhida, renovação marcada, folha por temporada. A tag "ANO 4" passa a vir do servidor (fim da réplica JS) | Hipótese de ESPN (H1–H4). Decisão sobre a divergência P3 |
| **2 — Aquisições** | Trade (T-b), leilão (L-a), waiver/FA (W-a/W-b) no **mesmo** POST `/budget`, no molde dos `rookie_sids`, alimentando o horizonte da fatia 1 | Fatia 1. Fatia 0 |
| **Gate da contagem de vaga** | "Cabe mais um?" depende de qual régua vale | [[UX31]] / [[OFF26-12]] (decisão de liga). Sem ela, a fatia 2 exibe **as duas** contagens ou só a folha |
| [[UX28]] (chegada por time) | Independente; recomendável **antes** da fatia 2, porque simular aquisição para outro time só faz sentido com chegada por URL | — |

Horizonte primeiro, porque as aquisições precisam dele para mostrar o efeito nas temporadas
seguintes. Duas F2, não uma.

##### 7. Efeito dos itens de leitura obrigatória

- **[[UX31]] 🔲 (suspenso por decisão de liga):** bloqueia uma resposta única para "cabe mais um
  jogador?" na fatia 2. No time do exemplo as réguas já discordam (0 × 1 vaga).
- **[[OFF26-19]] 🔲:** `renewal_candidates` exclui IR ([roster.py:120](routes/roster.py#L120)), mas o
  rollover renova IR. O horizonte tem de marcar a renovação **pelo motor**, nunca por essa lista,
  senão o jogador em IR no ano 4 some do planejamento, que é o mesmo dano do item.
- **[[OFF26-20]] ⚠️:** `fa_waiver` já está em `_WAIVER_TYPES` ([salary_engine.py:51](salary_engine.py#L51)),
  então o ano 2 de waiver sai certo no horizonte (21 `fa_waiver` rosterados). O ⚠️ é do smoke,
  não do código. `fa_auction` (21) segue a valorização, o que está coerente.
- **[[L4]] 🔲:** não afeta o projector (`planning_target_season` não lê o gate do L3), mas afeta
  qualquer exibição do horizonte na `/league` ou no `/team/<id>`, que hoje estão com a projeção
  fechada.

##### 8. Decisões que dependem do owner

1. Hipótese de ESPN futura (H1–H4).
2. Como a renovação aparece: automática (o código) × cenário de decisão (o regulamento 6.9).
3. Registrar ou não a divergência P3 (`project_next_salary` × rollover sem ESPN) como item próprio.
4. Canal de trade (T-a/T-b/T-c), de leilão (L-a/L-b) e de waiver (W-a/W-b/W-c).
5. Destino do [[C1]].
6. Resposta do [[UX30]] (cenário do usuário × do time) e se ele entra como fatia 0.
7. Fatiamento e ordem, incluindo o [[UX28]] antes da fatia 2.
8. Nome da tela e se a URL muda.
9. Comportamento da fatia 2 enquanto o [[UX31]] estiver suspenso.

---

### C3 — Engine de previsão de cap hit (tabela ESPN provável) para a fase 2 do planejador
🔲 **Registrado 14/12/2026 (MAN-C2-REFINE2, decisão 7 do owner sobre o [[C2]] — docs-only)** —
Prioridade **Média** (a mesma do [[C2]], do qual é dependência) · **F1 feita 14/12/2026
(MAN-C3-F1, read-only):** as cinco questões respondidas, opções no bloco da F1; ⛔ nada arbitrado ·
**F1B feita 14/12/2026 (MAN-C3-F1B, read-only):** método de produção relativa medido; bloco
próprio; ⛔ nada arbitrado

#### CONTEXTO
A fase 2 do [[C2]] é a projeção do ano seguinte no planejador de elenco. Ela precisa de um número
de cap hit por jogador quando a tabela ESPN oficial do ano seguinte ainda não existe. Hoje a única
hipótese disponível é repetir a tabela atual, e a fatia 1 do C2 mostrou que isso não serve: a
valorização já está no salário gravado, então toda coluna repete o mesmo número. A F1 do C2
procurou essa previsão no ecossistema em 11/12/2026 e não achou registro (seção do C2,
"Dependência da fatia 3").

#### O ITEM
Um engine que estima o cap hit de cada jogador no ano seguinte simulando uma tabela ESPN
provável quando a oficial não existir. O insumo entra no horizonte de contratos do C2
(`contract_horizon.py`), cuja tabela ESPN por temporada já é insumo trocável (D1 da fatia 1). A
fase 2 também traz a opção de renovar contratos, que depende do mesmo insumo.

#### QUESTÕES EM ABERTO (⛔ nenhuma arbitrada; a diagnose deste item responde)
1. **Projeto e transporte:** em qual projeto do ecossistema (Manager, Optimizer, Predictor) a
   previsão é produzida e como ela chega ao Manager.
2. **Previsto × oficial:** como o valor previsto se distingue do oficial, e qual a garantia de que
   o rollover real nunca o consome. O gate do [[OFF26-25]] prova só o import `final` da season
   alvo, e `Player.espn_ref_value` é materializado por todo import (limite declarado do
   OFF26-25).
3. **Tabelas históricas:** quais tabelas ESPN de anos passados existem para testar o engine
   contra a realidade (backtest).
4. **Quem muda de cap hit:** para quais jogadores a previsão altera o cap hit. A valorização
   (`MAX(salário anterior, floor(0,5 × ESPN_adj))`) só muda o salário acima de um limiar, e o ano
   2 de waiver/FA e a renovação têm regras próprias.
5. **Estágios da temporada:** como a projeção se comporta em cada estágio da temporada e o que
   acontece quando a tabela oficial chega.

#### DEPENDÊNCIAS
- **Bloqueia:** a fase 2 do [[C2]].
- **Relaciona-se a:** [[F16]] (o motor sem ESPN), [[OFF26-25]] (gate da tabela definitiva), a
  família E (camada de valor ESPN: [[E4-c]], store por `(sleeper_id, season)`), e os vizinhos da
  F1 do C2 no ecossistema: o `P8` MVO do Predictor (trajetórias de valor) e o prior de draft que o
  Predictor publica no `optimizer.db`.

#### ANÁLISE PRÉVIA DO REGISTRO (14/12/2026)
- **Namespace:** `C3` é o próximo livre da família no Status Rápido (C1 ✅, C2 🔲). ⚠️ O
  `manager_devplan.md:141` usa `C3` para a subcamada histórica "Controle de acesso auditado" da
  Camada C (deploy, 02/04/2026). É a mesma sombra que `C1` e `C2` já têm (`devplan:139-140`); o
  Status Rápido é o namespace de referência. A família E (valor ESPN) foi considerada e preterida,
  porque o item nasce como dependência do planejador e o projeto de destino está em aberto
  (questão 1).
- **Nenhuma duplicata:** a busca da F1 do C2 (11/12) cobriu os docs do Manager, do Optimizer, do
  Predictor e da raiz, e não achou registro da previsão da tabela ESPN.


#### F1 (MAN-C3-F1, 14/12/2026) — diagnose read-only; ⛔ nada arbitrado

> Banco local em `mode=ro`; motor chamado direto; tabelas ESPN lidas pelo parser do próprio app
> (`espn_pdf_parser.parse_pdf_bytes`) sem gravar nada. Scripts de leitura no scratchpad, fora do
> commit. Decisão de partida do owner (14/12): **o engine vive no Manager**, e a previsão é
> substituída assim que existir uma versão da tabela ESPN do ano seguinte, ainda que preliminar.
> ⚠️ O banco local não é o de produção: o Cangaceiros local tem 23 jogadores e folha $129; em
> produção, no smoke de 14/12, eram 22 ativos + 1 IR e folha $150.

##### Premissas do prompt e da seção que não se sustentam (ou se sustentam só em parte)

1. **"Pontuação da temporada" como insumo do Manager — não existe em produção.** As únicas
   estatísticas são os CSVs PFF da temporada 2025 em `data/` (`passing/receiving/rushing_summary`),
   **fora do git**, só nesta máquina. O Manager não integra o endpoint de estatísticas do Sleeper
   (`sync_sleeper` usa o pool de jogadores, rosters e transações). Obter: integração nova
   (leitura da API do Sleeper por temporada) ou upload manual.
2. **"Valores de mercado já consumidos" — consumidos, mas sem histórico.** O FantasyCalc
   (`dynasty_values.py`, valores dynasty e redraft) vive num cache JSON com TTL de 24h,
   **sobrescrito a cada busca**. Não há série guardada, então não dá para testar contra o passado
   nem calibrar ao longo do tempo. Medido hoje (cache de 14/12/2026, 148 jogadores com ESPN 2026
   > 0): Spearman ESPN 2026 × FC redraft = **0,61**; × FC dynasty = **0,76**.
3. **Backtest "contra um ano já conhecido" — há um par só, e as versões preliminares se
   perderam.** Existem as tabelas de 2025 e 2026 (abaixo), mas **nenhuma de 2024 ou anterior**. As
   quatro versões provisórias de 2026 (08/06, 10/07, 28/07, 16/08) **não ficaram guardadas**: o
   store é upsert por `(sleeper_id, season)` e o `ESPNValue` também. Logo, o erro da previsão
   contra a **preliminar** (o momento da substituição decidida pelo owner) não é mensurável com o
   passado.
4. **"Opção de renovação" na projeção do ano seguinte — não alcança ninguém em 2027.** Hoje há
   **zero** contratos no ano 4 (anos: 108 no 1, 82 no 2, 92 no 3). Os 92 do ano 3 chegam ao ano 4
   em 2027 e **renovam no rollover de 2028**. A renovação só aparece num horizonte de **duas**
   temporadas, que pede prever a tabela de 2028.
5. **"A regra que transforma valor ESPN em salário" — a regra é única; a conversão ×1,2 não.** A
   regra (0,5 / 0,8 / renovação) só existe no `salary_engine`, mas a conversão bruto → ajustado
   está em **oito sítios com duas convenções** (detalhe em Réplicas). O limiar em dólar bruto do
   exemplo pode variar em $1 conforme a convenção.
6. **Limite do OFF26-25 (questão 2 da seção) — o risco é maior que o declarado.**
   `latest_espn_import` **não filtra status**: uma previsão registrada como linha de import viraria
   a temporada-alvo do planejador e o candidato do preview do rollover, além de materializar a
   coluna (detalhe em Isolamento).
7. **Contexto da seção ("toda coluna repete o mesmo número") — se sustenta.** Com a tabela de 2026
   repetida, **0 de 282** rosterados mudam de cap hit em 2027. O salário gravado já absorveu a
   valorização.
8. **E4-c-2 registra o `ESPNValue` como vazio — não está.** São 275 linhas de 2026, com dois
   escritores (`routes/admin.py:1034`, import; `routes/salary.py:546`, edição manual, que grava com
   a season corrente e não a seguinte) e **nenhum leitor**. Para o C3: não serve de insumo nem de
   armazenamento.
9. **Modelo:** o prompt recomenda Fable; a sessão rodou em Opus (política: não trocar de modelo no
   meio da sessão).

##### As cinco questões

**1. Projeto e transporte.** Decidido pelo owner: Manager. Não há transporte. O que o Manager tem
sem depender de outro projeto:

| Insumo | Onde está | Em produção? | Custo para obter o que falta |
|---|---|---|---|
| Tabela ESPN do ano corrente (bruto + ajustado) | `espn_value_store` (288 em 2026) e `players.espn_ref_value` | Sim | — |
| Posição, time NFL, contrato | `players` | Sim | — |
| Idade e depth chart | cache do pool do Sleeper (`nfl_context.py`, F13) | Sim | — |
| Valor de mercado dynasty e redraft | FantasyCalc (`dynasty_values.py`) | Sim, só o snapshot atual | Guardar snapshots periódicos (tabela ou arquivo); sem isso não há histórico |
| Estatísticas da temporada | CSVs PFF 2025 em `data/` | **Não** | Integração com a API de estatísticas do Sleeper ou upload manual |
| Classe de rookies entrante | `rookie_espn_value.in_class` (captura DP3) | Sim, quando capturada | — (sem valor ESPN até a tabela nova) |

O Predictor (`P8`, trajetórias) e o prior de draft no `optimizer.db` existem, mas a decisão do owner
exclui depender deles.

**2. Previsto × oficial.** O valor previsto se distingue do oficial **por onde mora**, não por uma
marca numa linha compartilhada. Todo armazenamento oficial tem leitor que não sabe ler uma marca
nova (lista completa em Isolamento). A garantia de que o rollover nunca o consome: o rollover lê só
`players.espn_ref_value` (`routes/offseason.py:762`, via `apply_season_rollover`), e a previsão
nunca é escrita nessa coluna nem passa por `set_espn_value`. Uma guarda estática no módulo do
engine prova isso, e um teste mostra que o rollover dá o mesmo resultado com e sem previsão
gravada.

**3. Tabelas históricas** (ver "Dados históricos").

**4. Quem muda de cap hit** (ver "Sensibilidade" e o exemplo do Cangaceiros).

**5. Estágios da temporada.** Calendário medido em 2026:

| Estágio | Datas (2026) | Planejador hoje | Papel da previsão |
|---|---|---|---|
| Rollover → início da NFL | 17/08 (final + rollover) → setembro | Fotografia de 2026 | Começa a janela; incerteza máxima (temporada nem começou) |
| Temporada NFL | set → jan | Fotografia | Desempenho acumula; FC redraft fala da temporada em curso |
| Intertemporada NFL | fev → mai (free agency, draft NFL, captura da classe) | Fotografia | Mercado já precifica o ano seguinte; classe de rookies conhecida |
| Primeira tabela preliminar | 08/06/2026 (1º import provisório) | **Vira o ano seguinte** (regra da F2B) | **Substituída**; a previsão deixa de ser exibida |
| Provisórias e final | 10/07, 28/07, 16/08, final 17/08 | Ano seguinte, banner PROV | Nenhum |

A janela da previsão é de **cerca de 10 meses** (do rollover ao primeiro import provisório). A
"relevância variável" da fase 2 se traduz em quanto da janela já passou e quanto o mercado já sabe.

##### Dados históricos para teste

| Temporada | Forma recuperável | Jogadores | Observação |
|---|---|---|---|
| 2024 e anteriores | **nenhuma** | — | As abas `Rosters 2024` / `Draft 2024` / `DRAFT_T` de `sleeper/Dynasty SB 2.xlsx` são preços de leilão, não tabela ESPN |
| 2025 | `sleeper/NFL25_CS_PPR300.pdf` | 300 | Fonte canônica do ano |
| 2025 | aba `ESPN` de `sleeper/Dynasty SB 2.xlsx` | 300 | 299/300 iguais ao PDF |
| 2025 | coluna `ESPN_V` da aba `roster_completo_corrigido` | 208 casados | 196/208 iguais ao PDF |
| 2025 (?) | `espn_ref_value` de `data/dynasty_rosters_clean.csv` | 278 linhas | ÷1,2 bate com o PDF 2025 em só 121/216 — não é uma tabela limpa; não usar |
| 2026 | `espn_value_store` (import final de 17/08) | 288 | O que o rollover usou |
| 2026 | `espn_values` (legado, upsert) | 275 | Mesmos valores do store; sem versões |
| 2026 | `NFL26_CS_PPR300.pdf` (raiz de `Fantasy/`) | 300 | **Outra versão** de 2026: 150/225 iguais ao store — provavelmente uma provisória; data desconhecida |
| 2026 | `dynasty_prod_26_08_2026.db` | 287 | Mesmo conteúdo do store |

**Backtest possível:** um par (2025 → 2026). Validação do montador: os contratos de 2025 do CSV
rolados com a tabela 2026 real reproduzem o `salary_history` de 2026 em **216/223 (97%)**.

##### Sensibilidade: quem pode mudar de cap hit em 2027

Regras (`salary_engine.apply_season_rollover`): valorização `max(sal, floor(0,5 × ESPN aj.))` →
muda só se `ESPN aj. ≥ 2 × (sal + 1)`; 2º ano de waiver/FA `floor(0,8 × ESPN aj.)` → sai de $1 com
`ESPN aj. ≥ 3`; renovação `floor(ESPN aj.)`. **Teto observado:** $57 bruto ($68 ajustado), o
maior valor das tabelas de 2025 e 2026. "Não muda em nenhum cenário" é relativo a esse teto.

| Grupo | Liga | Cangaceiros |
|---|---|---|
| Não muda em nenhum cenário (salário ≥ $34) | 22 | 1 |
| Muda acima de um limiar (valorização) | 228 | 21 |
| 2º ano de waiver/FA | 32 | 1 |
| Renovação (ano 4) | 0 | 0 |
| **Total** | **282** (= rosterados no banco) | **23** (= elenco) |

- **Limiar bruto da valorização na liga (250 jogadores, incluídos os 22 acima do teto):** 117 com
  limiar ≤ $4 (salário $1), 58 entre $5 e $14, 27 entre $15 e $30, 26 entre $31 e $57, 22 acima de
  $57.
- **Com a tabela de 2026 repetida:** 0/282 mudam. Os 32 do 2º ano de waiver/FA estão todos a $1, e
  só 10 têm ESPN > 0 (todos com ajustado ≤ 2).
- **[[F16]] hoje:** nenhum rosterado tem projeção (`project_next_salary`) diferente do rollover.
- **Backtest de cap hit (contratos de 2025 rolados para 2026, 270 casos, todos de valorização):**

| Hipótese para 2026 | Acerta | Erra | Erro médio de folha por time | Pior time |
|---|---|---|---|---|
| Tabela de 2025 repetida | 242 | 28 (25 altas não previstas + 3 altas previstas à toa) | $12,6 | $28 |
| Piso (ESPN zero) | 245 | 25 (as altas reais) | $10,6 | $28 |

  **Repetir a tabela anterior não supera o piso.** O trabalho real do engine é acertar **~25
  altas por ano** (≈ 9% dos contratos), 9 delas de rookies no ano 1 (ex.: Judkins e Skattebo
  $2 → $12, Egbuka $2 → $11) e o resto de contratos de leilão abaixo da metade do valor
  (Smith-Njigba $13 → $32, Cook $15 → $27, Rice $13 → $24).

##### Exemplo trabalhado: Cangaceiros da Colina (banco local, 23 jogadores)

Limiar = o valor ESPN de 2027 a partir do qual o cap hit de 2027 muda. Bruto pela convenção do
import por PDF (`floor(bruto × 1,2)`).

| Jogador | Pos | Sal 2026 | Ano | Aquisição | ESPN 2026 aj. | Grupo | Limiar aj. | Limiar bruto | Cap hit 2027 |
|---|---|---|---|---|---|---|---|---|---|
| Rome Odunze | WR | $29 | 3 | auction_draft | 16 | muda acima do limiar | 60 | 50 | floor(0,5 × ESPN aj.) passa de $29 |
| Xavier Worthy | WR | $14 | 3 | auction_draft | 2 | muda acima do limiar | 30 | 25 | floor(0,5 × ESPN aj.) passa de $14 |
| Carnell Tate | WR | $12 | 1 | rookie_draft | 12 | muda acima do limiar | 26 | 22 | floor(0,5 × ESPN aj.) passa de $12 |
| RJ Harvey | RB | $7 | 2 | rookie_draft | 1 | muda acima do limiar | 16 | 14 | floor(0,5 × ESPN aj.) passa de $7 |
| Caleb Williams | QB | $4 | 2 | fa_auction | 3 | muda acima do limiar | 10 | 9 | floor(0,5 × ESPN aj.) passa de $4 |
| Harold Fannin | TE | $3 | 2 | fa_auction | 7 | muda acima do limiar | 8 | 7 | floor(0,5 × ESPN aj.) passa de $3 |
| Chig Okonkwo | TE | $2 | 1 | auction_draft | 0 | muda acima do limiar | 6 | 5 | floor(0,5 × ESPN aj.) passa de $2 |
| MarShawn Lloyd | RB | $2 | 1 | auction_draft | 0 | muda acima do limiar | 6 | 5 | floor(0,5 × ESPN aj.) passa de $2 |
| Adam Randall | RB | $1 | 1 | rookie_draft · IR | 0 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Daniel Jones | QB | $1 | 2 | fa_waiver | 1 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| De'Zhaun Stribling | WR | $1 | 1 | rookie_draft · IR | 1 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Demond Claiborne | RB | $1 | 1 | auction_draft | 0 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Eli Raridon | TE | $1 | 1 | rookie_draft | 0 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Germie Bernard | WR | $1 | 1 | rookie_draft | 1 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Green Bay Packers | DEF | $1 | 1 | auction_draft | 1 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Jonah Coleman | RB | $1 | 1 | rookie_draft | 0 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Kaleb Johnson | RB | $1 | 1 | auction_draft | 1 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Ollie Gordon | RB | $1 | 2 | rookie_draft | 1 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Ted Hurst | WR | $1 | 1 | rookie_draft | 0 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Terrance Ferguson | TE | $1 | 1 | auction_draft | 0 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Trey Smack | K | $1 | 1 | auction_draft | 0 | muda acima do limiar | 4 | 4 | floor(0,5 × ESPN aj.) passa de $1 |
| Matt Hibner | TE | $1 | 1 | free_agent | 0 | 2º ano waiver/FA | 3 | 3 | floor(0,8 × ESPN aj.); sobe de $1 com ESPN bruto ≥ 3 |
| Marvin Harrison | WR | $42 | 1 | auction_draft | 7 | não muda | 86 (acima do teto 68) | 72 (acima do teto 57) | fica no salário atual |

Soma: 21 + 1 + 1 = 23. Nenhum jogador do Cangaceiros muda com a
tabela de 2026 repetida. Só três têm limiar acima de $5 bruto e abaixo do teto (Odunze $50,
Worthy $25, Tate $22); os 19 restantes sobem com qualquer ESPN bruto entre $4 e $14.

##### Hipótese do planejamento: prever a ordem por posição e aplicar a curva da tabela atual

Medido com os dois PDFs (2025 e a versão de 2026), 197 jogadores de QB/RB/WR/TE presentes nas duas
tabelas com a mesma posição:

| Componente | Erro médio absoluto (bruto) |
|---|---|
| Repetir o valor de 2025 | $5,25 |
| Rank de 2025 aplicado à curva **certa** de 2026 | $4,85 |
| Só a mudança da curva (rank fixo) | $1,55 |

- **A curva é estável** (top 40 por posição: erro médio $1,1 a $2,7 entre anos). O erro está em
  **quem muda de posição no ranking**, não na curva. A hipótese reduz o problema a prever ranks,
  mas só ajuda se houver um preditor de rank melhor que "o rank do ano passado" (que melhora
  pouco: $5,25 → $4,85).
- **74 jogadores (≈ 25%) saem e 74 entram na tabela de um ano para o outro** (rookies, estouros,
  aposentadorias). O método precisa de regra para entrante e para quem sai.
- Como o cap hit só muda acima do limiar, o erro relevante é **o de cruzar o limiar**, não o
  erro de valor. Um método com erro de valor grande pode acertar o cap hit e o contrário.

##### Isolamento: por onde uma previsão poderia vazar

| Ponto | Quem lê | Vazamento possível | Proteção proposta |
|---|---|---|---|
| `players.espn_ref_value` | rollover (`offseason.py:762`), preview (`admin.py:218`), `project_next_salary` (planejador, `/league`, `/team`, `to_dict`), **Optimizer** (`assets.py`, `cap_optimizer.py`) | Rollover real, cap projetado e o Optimizer consumiriam o previsto | ⛔ Nunca escrever. Guarda estática: o módulo do engine não chama `set_espn_value` nem atribui `espn_ref_value`. Teste: rollover idêntico com e sem previsão |
| `espn_value_store` `(sleeper_id, season)` | `espn_store_adjusted` (board de rookies, draft import), `espn_store_is_final` (PROV), `_row_ctx` do planejador, restauração do caso 3 do sync (`sync_sleeper.py:1759`) | Linha de `season+1` seria lida como import real; o upsert do import a sobrescreveria sem rastro | ⛔ Nunca usar, nem com flag. Armazenamento próprio |
| `espn_import_log` | `latest_espn_import` (**temporada-alvo** e preview do rollover), `espn_final_import` (**gate**) | Linha de previsão viraria o alvo do planejador (sem filtro de status) e travaria o gate se ficasse depois da final | ⛔ Nunca gravar. Metadado da previsão em lugar próprio. Teste: `planning_target_season` e `espn_final_import` iguais com e sem previsão |
| `espn_values` (legado) | nenhum leitor | — | Não usar |
| `app_config` | gates e flags; **replicado ao Optimizer** | Flag de previsão viraria estado do ciclo | ⛔ Não guardar estado da previsão; janela decidida pelo fato (sem import de `S+1`), como na F2B |
| `salary_history.espn_ref_value` | auditoria | Só se a coluna vazasse | Coberto pela primeira linha |
| `rookie_espn_value` | board DP1, draft import | Valor previsto de rookie viraria salário de ano 1 no import | Fora do escopo de previsão de rosterados; se entrar, armazenamento próprio |
| `dynasty.db` consumido por Optimizer e Predictor | leem tabelas nomeadas | Só se lerem a tabela nova | Tabela nova com nome próprio não é lida por eles; registrar no contrato de dados do ecossistema |

##### Substituição

- Quando entra o primeiro import provisório de `S+1`, a regra da F2B já leva o planejador a `S+1`
  com a tabela real. A previsão de `S+1` **deixa de ser exibida sem nenhuma ação**, desde que a
  fase 2 só mostre previsão quando o alvo é a temporada corrente.
- **Guardar para medir o erro:** só é possível se a previsão for persistida com data e método. A
  medida útil é por cap hit (cruzou o limiar ou não), contra a primeira provisória e contra a
  final. Sem isso, o backtest continuará com um par só.

##### Consumo pela fase 2

- **Reaproveitado:** `contract_horizon._chain` / `player_horizon` com `espn_by_season` vindo do
  engine em vez de `repeated_table` (que já é o ponto trocável, D1 da fatia 1). A cadeia usa
  `apply_season_rollover`, então o [[F16]] fica contornado na projeção prevista. O F16 continua
  valendo para `project_next_salary` (modo projetado com tabela real).
- **Renovação:** só aparece em 2028 (premissa 4). Precisa de previsão para duas temporadas ou de
  uma faixa (piso $1 → `floor(ESPN aj.)` previsto).
- **Tela:** ao lado da fotografia, com marca própria ("PREVISTA", distinta de "PROV"). Opções
  abaixo.

##### Réplicas

Padrões buscados: `0.5 *`, `* 0.5`, `0.8 *`, `* 0.8`, `* 1.2`, `1.2 *`, `/ 1.2` em `.py/.html/.js`,
e os nomes das funções do motor.

- **Regra salarial:** só no `salary_engine`, em **três funções** — `apply_season_rollover`
  (canônica), `project_next_salary` (diverge sem ESPN: [[F16]]) e `compute_salary_for_year` (refaz
  do ano 1; ⛔ para horizonte). Os demais sítios chamam essas funções (os `0.5 * d` dos scripts
  de ensaio/runner são outra conta).
- **Conversão ×1,2 — oito sítios, duas convenções:** `floor(bruto × 1,2)` em
  `espn_pdf_parser.py:129` (import por PDF); `bruto × 1,2` sem floor em `routes/admin.py:287`,
  `routes/salary.py:94/544/549/552`, `routes/auction.py:47/89/133`; inversa `/ 1,2` em
  `templates/salary.html:154`. O store de 2026 mistura: 132 linhas com floor, 16 iguais nas duas,
  125 de bruto 0 → $1 (piso do parser), 15 sem bruto. O engine não pode ser o nono sítio.
- **Fora do Manager:** o Optimizer replica a valorização e a projeção (`cap_optimizer.py:492`
  `_valorization` e `_project_salary_plus1`) e lê `espn_ref_value` do `dynasty.db`.

##### Itens relacionados

- **[[M6]]** (importar resultados de temporada para atualizar ESPN automaticamente): os CSVs que
  ele cita são **estatísticas PFF de 2025**, locais e fora do git. Como escrito, o M6 **escreveria
  a coluna oficial** com um valor que não é a tabela ESPN, o que colide com o isolamento acima e
  com o gate do [[OFF26-25]]. Ou vira insumo do C3, ou é fechado (decisão do owner).
- **[[F16]]:** contornado na projeção prevista pela cadeia do rollover; permanece no modo
  projetado com tabela real.
- **[[OFF26-25]]:** a previsão fora da coluna torna irrelevante o limite "evento × estado" para
  o C3.
- **[[E4-c]] / E4-c-2:** o store tem a chave certa `(sleeper_id, season)`, mas não serve para
  guardar a previsão (leitores). O "ESPNValue vazio" do E4-c-2 está desatualizado (premissa 8).
- **[[L4]] / [[OFF26-44]]:** flags de ciclo sem reset. A janela da previsão deve ser decidida pelo
  fato (ausência de import de `S+1`), como a temporada-alvo da F2B.
- **[[UX31]]:** sem efeito (o engine não conta vagas).
- **Optimizer:** réplica da valorização fora do Manager; registrar no contrato de dados.

##### Opções (⛔ nenhuma arbitrada)

**Método (M)**

| Opção | O que é | A favor | Contra |
|---|---|---|---|
| M0 | Sem número previsto: o servidor mostra, por jogador, o limiar ("sobe se ESPN ≥ $X") e o piso | Determinístico, sem risco de modelo; responde "quem pode mudar"; usa só o motor | Não dá uma folha projetada única (só piso + candidatos) |
| M1 | Rank por posição + curva da tabela atual; rank previsto por sinal de mercado (FC) e idade; entrantes pela classe | Curva estável (medido); sinal já consumido | Preditor de rank sem histórico para calibrar; 25% de entrantes/saídas |
| M2 | Valor direto: ajuste monotônico FC → ESPN na tabela atual (148 pares), aplicado ao FC do momento | Simples; um insumo | FC muda ao longo da janela; correlação 0,61–0,76; sem backtest até haver snapshots |
| M3 | Cenário do owner: ESPN editável por jogador (a H4 da F1 do C2) | Sem modelo; o owner sabe quem estoura | Trabalho manual; estado de cenário a persistir ou perder |

Combinações naturais: M0 como base + M1/M2 só para os candidatos (a fração que pode cruzar o limiar).

**Armazenamento (S)**

| Opção | O que é | A favor | Contra |
|---|---|---|---|
| S0 | Sem persistência: calcula a cada requisição | Nada a vazar; simples | Não reproduzível (FC muda); não mede erro depois |
| S1 | Tabelas próprias (ex.: `espn_forecast` por `(sleeper_id, season, run)` + metadados do run) | Versões; mede erro contra provisória e final | Schema novo; guardas de isolamento obrigatórias |
| S2 | Arquivo JSON por run em `dirname(DYNASTY_DB)` (padrão dos caches) | Fora do banco: invisível ao Optimizer e aos leitores | Consulta e auditoria mais pobres |

**Substituição (R)**

| Opção | O que é |
|---|---|
| R1 | Some quando entra o import de `S+1` (pela regra da F2B), sem guardar |
| R2 | Some da tela e fica congelada para medir o erro contra a provisória e a final (exige S1 ou S2) |

**Tela da fase 2 (U)**

| Opção | O que é |
|---|---|
| U1 | Coluna "Prevista `<S+1>`" + Δ ao lado da fotografia, só na janela |
| U2 | Modo alternável fotografia ↔ projeção, com a barra recalculada pelo modo |
| U3 | Sem barra projetada: só o limiar e o grupo por jogador (casa com M0) |

**Renovação (N)**

| Opção | O que é |
|---|---|
| N1 | Faixa: piso $1 até `floor(ESPN aj.)` previsto |
| N2 | Previsão para duas temporadas (2028), com a incerteza correspondente |
| N3 | Valor informado pelo owner no cenário |

**Conversão ×1,2 (C)**

| Opção | O que é |
|---|---|
| C1 | O engine prevê o valor **ajustado** e não converte nada |
| C2 | Helper único de conversão (exige escolher a convenção: com ou sem floor) — os oito sítios migram depois |

##### Parecer (não é decisão)

O backtest muda o problema: **≈ 90% dos cap hits não mudam**, e as hipóteses ingênuas não
superam o piso. O valor do engine está em achar as ~25 altas por ano. Uma ordem defensável:

1. **Fatia A — limiares (M0 + U3):** o servidor calcula grupo e limiar por jogador e o planejador
   mostra. Sem previsão gravada, sem risco de vazamento. Entrega já a pergunta "quem pode subir".
2. **Fatia B — começar a série histórica:** guardar snapshots periódicos do FantasyCalc (e, se o
   owner quiser, das tabelas preliminares, que hoje se perdem). Barata e é o que destrava qualquer
   backtest futuro.
3. **Fatia C — engine v1 (M1 ou M2) com armazenamento isolado (S1 ou S2) e as guardas de
   isolamento**, medido contra a primeira provisória de 2027 (≈ junho de 2027).
4. **Fatia D — fase 2 do C2 (U1 ou U2)**, consumindo `contract_horizon`.
5. **Fatia E — renovação (N1, N2 ou N3)**, que só tem alcance a partir da projeção de 2028.

##### Decisões que dependem do owner

1. Método (M0 / M1 / M2 / M3, ou combinação).
2. Armazenamento (S0 / S1 / S2).
3. Guardar previsões para medir erro (R1 / R2).
4. Tela da fase 2 (U1 / U2 / U3).
5. Renovação (N1 / N2 / N3) e se o horizonte da fase 2 vai a duas temporadas.
6. Conversão ×1,2 (C1 / C2) e, se C2, a convenção (com ou sem floor).
7. Guardar snapshots do FantasyCalc e das tabelas preliminares (fatia B): sim ou não.
8. Destino do [[M6]]: insumo do C3 ou fechamento.
9. Estatísticas de temporada como insumo: integrar a API do Sleeper, upload manual ou não usar.
10. Fatiamento e ordem (A → E ou outro).

#### F1B (MAN-C3-F1B, 14/12/2026) — medição do método de produção relativa; ⛔ nada arbitrado

> Read-only. Banco local em `mode=ro` (md5 conferido antes e depois); estatísticas lidas da API do
> Sleeper só em GET (cache no scratchpad, fora do repositório); nenhuma estimativa gravada.
> **Método medido** (proposta do owner, 14/12): ordenar os jogadores de cada posição pela produção
> da temporada, dar a cada colocação o valor que a tabela ESPN **daquele ano** paga para ela e usar o
> resultado como estimativa da tabela seguinte. Teste: produção 2025 + tabela 2025 → tabela 2026,
> sobre os **mesmos 270 contratos** da F1 (25 altas reais). Produção = pontuação **da liga**
> (`scoring_settings` da liga real, 45 chaves, com os bônus de TD de 50+ jardas) aplicada às
> estatísticas do Sleeper.

##### Premissas do prompt que não se sustentam (ou só em parte)

1. **"O que a API do Sleeper já usada pelo Manager entrega" — o Manager não lê estatística
   nenhuma.** O endpoint existe no mesmo host (`/v1/stats/nfl/regular/<season>` e
   `/<season>/<week>`), responde por `sleeper_id` (sem casamento por nome), traz `gp` e
   `pos_rank_ppr`, mas **não está na documentação pública** do Sleeper, então pode mudar sem aviso.
   Os pontos prontos dele (`pts_ppr`) são um PPR genérico; a liga tem bônus próprios. Conferência: a
   soma das 18 semanas bate com o endpoint da temporada em 627/628 jogadores.
2. **"A tabela real de 2026" no banco local não tem os rookies de 2026.** O store guarda 273
   veteranos com valor bruto; os rookies viviam no `rookie_espn_value`, esvaziado no fim do rookie
   draft (comportamento previsto do E2). Por isso, na variação que reserva vagas para os rookies, as
   colocações deles vieram do PDF de 2026 de outra versão (provável provisória). A comparação de
   valor por jogador exclui os rookies de 2026.
3. **"Inferir a ordem pela produção" — só na posição RB a produção prevê a ordem da tabela seguinte
   melhor que a própria tabela anterior** (Spearman abaixo). Em QB, WR e TE a tabela de 2025 ordena
   2026 melhor do que a produção de 2025.
4. **"Comparar com os salários reais de 2026"** — o rollover com a tabela real reproduz o salário
   gravado em 213/220 contratos casados por `sleeper_id` (a F1 contou 216/223 com outro
   casamento). A tabela abaixo traz as duas comparações; a principal é contra o rollover com a
   tabela real, que isola o erro da estimativa.
5. **Renovação nas duas direções — não mensurável com o par que existe.** Nenhum contrato renova em
   2027; as primeiras renovações (92 contratos hoje no ano 3) caem no rollover de 2028, cuja tabela
   seria estimada com a produção de 2027. O erro de valor nas duas direções (abaixo) é o melhor
   indicador disponível, mas é de um ano à frente, não de dois.
6. **"Semana atual do calendário":** a temporada 2026 está na semana 14 (`/state/nfl`, em curso).
   O corte equivalente em 2025 é a semana 13; a metade da temporada é a semana 9. A semana 4 foi
   medida também.
7. **"A mesma medida da F1" para a folha:** a F1 somou o erro absoluto de cada contrato dentro do
   time. Ela é reproduzida aqui ($12,6 e $10,6; pior $28). Como a barra do planejador mostra a soma
   do time, o erro **líquido** (erros que se compensam) vai ao lado.
8. **Entradas e saídas:** a F1 contou 74 + 74 comparando PDF com PDF. Contra o store (sem rookies),
   são 50 veteranos que entraram na tabela de 2026 e 70 que saíram.
9. **Modelo:** o prompt recomenda Fable; a sessão segue em Opus (política: não trocar de modelo no
   meio da sessão).

##### Fonte da produção e cobertura

| Fonte | O que entrega | Em produção? | Situação |
|---|---|---|---|
| API do Sleeper, endpoint de estatísticas | temporada e semana, por `sleeper_id`, todas as posições (inclui K e DEF) | Alcançável (mesmo host do sync) | Não integrada; não documentada |
| `data/*_summary.csv` (PFF) | 2025, só a temporada, sem semana, só QB/RB/WR/TE | Não (fora do git) | Semente do [[M6]] |
| `pff_data/player_stats_nflverse.csv` + `stats_player_week_2025.csv` | semanal 2022–2025, com time e PPR padrão, por `gsis_id` | Não (fora do Manager) | Lido pelo Optimizer e pelo Predictor |
| `fantasy_optimizer/data/stats_player_week_2026.csv` + `season_ppr` (C32) | semanal 2026; PPR da liga para 247 rosterados | Não (Optimizer) | Só 2026 |

Cobertura pela API do Sleeper:
- **Teste (2025):** 266 dos 270 contratos têm produção em 2025.
- **Uso real (hoje):** dos 282 rosterados, 238 têm produção em 2025 (faltam os 38 rookies de 2026 e
  quem não jogou) e **268 têm produção em 2026** até a semana 13.
- **Tabela 2025 ligada a `sleeper_id`:** 293/300 (7 sem casamento único por nome e posição: Hollywood Brown,
  Kyle Williams, Chigoziem Okonkwo, Cameron Ward, Kenneth Gainwell, Kyle Juszczyk, Alec Ingold).

##### Resultado sobre os 270 contratos (25 altas reais)

"Alta perdida" = subiu de verdade e a hipótese não subiu; "alarme falso" = a hipótese subiu e o real
não; "alta com valor errado" = as duas sobem, para valores diferentes. Folha: soma do erro absoluto
por time (medida da F1) e erro líquido do time.

| Hipótese | Acerta | Altas perdidas | Alarmes falsos | Alta com valor errado | Erro de folha por time (média) | Pior time | Erro líquido (média / pior) | Acerta o gravado (de 220) |
|---|---|---|---|---|---|---|---|---|
| Repetir a tabela 2025 (F1) | 242 | 25 | 3 | 0 | $12,6 | $28 | $9,8 / $28 | 190 |
| ESPN zero, o piso (F1) | 245 | 25 | 0 | 0 | $10,6 | $28 | $10,6 / $28 | 192 |
| **Produção total, temporada inteira (o método)** | 224 | 7 | 23 | 16 | $21,3 | $35 | $13 / $34 | 173 |
| Produção total, até a semana 13 | 226 | 12 | 20 | 12 | $18,6 | $46 | $11,2 / $30 | 175 |
| Produção total, até a semana 9 | 217 | 14 | 28 | 11 | $25,4 | $55 | $16,2 / $38 | 166 |
| Produção total, até a semana 4 | 216 | 16 | 30 | 8 | $26,2 | $62 | $15,3 / $50 | 165 |
| Por jogo, mín. 4 jogos (abaixo → fora) | 233 | 9 | 15 | 13 | $15,5 | $35 | $9,3 / $21 | 181 |
| Por jogo, mín. 8 jogos (abaixo → fora) | 231 | 9 | 15 | 15 | $16 | $39 | $9,7 / $21 | 180 |
| Por jogo, mín. 8 jogos (abaixo → valor 2025) | 229 | 9 | 17 | 15 | $17,9 | $39 | $10,8 / $29 | 179 |
| Por jogo, mín. 4 jogos, até a semana 9 | 221 | 17 | 25 | 7 | $20,6 | $50 | $10,8 / $28 | 170 |
| Por jogo, mín. 4 jogos, até a semana 13 | 227 | 12 | 19 | 12 | $15,7 | $40 | $9,5 / $24 | 175 |
| Média de colocação (produção + tabela 2025) | 234 | 13 | 11 | 12 | $14,8 | $35 | $8,6 / $17 | 181 |
| Média de colocação, até a semana 9 | 230 | 18 | 15 | 7 | $14,3 | $29 | $6,8 / $15 | 177 |
| Média de colocação, até a semana 13 | 234 | 14 | 11 | 11 | $11,6 | $28 | $5,9 / $12 | 181 |
| Média de valor (produção + tabela 2025) | 234 | 13 | 12 | 11 | $13,2 | $23 | $5,8 / $14 | 181 |
| Produção total + vagas dos rookies 2026 (pós-draft) | 224 | 8 | 21 | 17 | $21,1 | $35 | $12,6 / $33 | 172 |

- **O método puro é pior que as duas referências da F1** em acertos (224 × 245), em erro de folha
  ($21,3 × $10,6) e no pior time ($35 × $28). Ele aponta 18 das 25 altas, mas com 23 alarmes falsos.
- **Nenhuma variação supera o piso em acertos nem no erro de folha da F1.** As melhores (por jogo
  com mínimo de 4 jogos e as duas médias) ficam em 233–234 acertos e $13,2–15,5.
- **As médias com a tabela anterior ganham no erro líquido do time:** $5,8–8,6 de média e pior time
  de $12–17, contra $9,8–10,6 e $28 das referências. Os erros por jogador se compensam dentro do
  time.
- **Reservar as vagas dos rookies quase não muda** (224 acertos; 21 alarmes em vez de 23).

##### Os seis de referência

Gatilho = ESPN 2026 ajustado a partir do qual o cap hit sobe (`2 × (salário + 1)`). Cada célula:
valor bruto estimado → cap hit 2026 previsto; ✅ = apontou alta.

| Jogador | Salário 2025 | Gatilho (aj.) | Produção 2025 | ESPN bruto 2025 → 2026 | Cap hit real 2026 | Total | Total sem. 9 | Por jogo mín. 4 | Média colocação |
|---|---|---|---|---|---|---|---|---|---|
| Quinshon Judkins | $2 (ano 1) | 6 | 169,8 pts em 15 jogos | 1,0 → 20,0 | **$12** | 6,0 → $3 ✅ | 11,0 → $6 ✅ | 4,0 → $2 ❌ | 3,0 → $2 ❌ |
| Cam Skattebo | $2 (ano 1) | 6 | 127,7 pts em 8 jogos | 3,0 → 21,0 | **$12** | 2,0 → $2 ❌ | 32,0 → $19 ✅ | 36,0 → $21 ✅ | 3,0 → $2 ❌ |
| Emeka Egbuka | $2 (ano 1) | 6 | 196,7 pts em 17 jogos | 2,0 → 19,0 | **$11** | 13,0 → $7 ✅ | 31,0 → $18 ✅ | 7,0 → $4 ✅ | 6,0 → $3 ✅ |
| Jaxon Smith-Njigba | $13 (ano 2) | 28 | 361,9 pts em 17 jogos | 23,0 → 54,0 | **$32** | 55,0 → $33 ✅ | 55,0 → $33 ✅ | 55,0 → $33 ✅ | 51,0 → $30 ✅ |
| James Cook | $15 (ano 2) | 32 | 303,2 pts em 17 jogos | 24,0 → 46,0 | **$27** | 46,0 → $27 ✅ (exato) | 38,0 → $22 ✅ | 46,0 → $27 ✅ (exato) | 36,0 → $21 ✅ |
| Rashee Rice | $13 (ano 2) | 28 | 150,1 pts em 8 jogos | 13,0 → 40,0 | **$24** | 4,0 → $13 ❌ | 2,0 → $13 ❌ | 51,0 → $30 ✅ | 10,0 → $13 ❌ |

Repetir a tabela de 2025 não aponta nenhum dos seis. O total aponta quatro (Cook no valor exato,
Smith-Njigba a $1 do real; Judkins e Egbuka com valor baixo) e perde Rice e Skattebo, com 8 jogos
cada. Por jogo recupera Rice e Skattebo e perde Judkins. A média de colocação aponta Egbuka,
Smith-Njigba e Cook e perde os outros três.

##### Erro do valor estimado por jogador (ESPN bruto 2026)

343 jogadores nas tabelas de 2025 ou 2026, sem os rookies de 2026: 77 subiram,
93 caíram e 173 ficaram iguais (quase todos em 0 ou 1). Célula = erro médio
absoluto / viés (estimado − real; positivo = estimou alto).

| Hipótese | Geral | Quem subiu | Quem caiu |
|---|---|---|---|
| Repetir a tabela 2025 | 3,2 | 6,6 / -6,6 | 6,3 / +6,3 |
| Produção total | 3,6 | 8,7 / +0,9 | 5,2 / -0,6 |
| Produção total, até a semana 9 | 3,9 | 8,7 / +0,5 | 5,9 / -0,3 |
| Por jogo, mín. 4 jogos | 2,6 | 5,7 / +0,1 | 4,2 / +0,3 |
| Média de colocação | 2,7 | 5,7 / -2,6 | 4,8 / +2,7 |
| Média de valor | 2,6 | 5,9 / -2,9 | 4,2 / +2,8 |

Por posição (erro médio absoluto; K e DEF têm tabela plana e erro zero em todas):

| Hipótese | QB | RB | WR | TE |
|---|---|---|---|---|
| Repetir a tabela 2025 | 3,5 | 3,7 | 4,3 | 2,2 |
| Produção total | 4,1 | 3,4 | 5,2 | 3,4 |
| Produção total, até a semana 9 | 4,3 | 4,0 | 5,4 | 3,3 |
| Por jogo, mín. 4 jogos | 3,8 | 2,6 | 3,5 | 1,8 |
| Média de colocação | 3,8 | 2,5 | 3,6 | 2,5 |
| Média de valor | 2,3 | 2,9 | 3,6 | 2,3 |

Por faixa do valor real de 2026 (n: 0 = 195, 1–4 = 75, 5–14 = 27, 15–30 = 22, 31+ = 24):

| Hipótese | 0 | 1–4 | 5–14 | 15–30 | 31+ |
|---|---|---|---|---|---|
| Repetir a tabela 2025 | 0,7 / +0,7 | 3,1 / +1,6 | 7,8 / +0,2 | 14,2 / -3,0 | 8,9 / -4,6 |
| Produção total | 0,3 / +0,3 | 4,5 / +3,3 | 8,9 / +1,2 | 13,1 / -0,7 | 12,8 / -10,8 |
| Produção total, até a semana 9 | 0,5 / +0,5 | 4,6 / +3,3 | 8,5 / -0,4 | 13,9 / +1,1 | 13,9 / -12,6 |
| Por jogo, mín. 4 jogos | 0,3 / +0,3 | 3,5 / +2,5 | 5,6 / -2,0 | 9,9 / +1,3 | 8,5 / -5,8 |
| Média de colocação | 0,2 / +0,2 | 3,2 / +2,2 | 7,7 / +0,5 | 11,4 / -1,6 | 7,2 / -4,5 |
| Média de valor | 0,5 / +0,5 | 3,1 / +2,5 | 5,6 / +0,7 | 8,5 / -1,9 | 9,1 / -7,7 |

- Repetir a tabela erra **sempre no sentido da mudança** (viés −6,6 em quem subiu, +6,3 em quem
  caiu). Por jogo e as médias cortam o erro geral em ~20% (3,19 → 2,58–2,67) e reduzem o viés de
  direção, o que é o que a renovação precisaria.
- **Todas as hipóteses de produção subestimam o topo** (31+: viés de −4,5 a −10,8) e superestimam a
  faixa 1–4.

Ordem por posição (Spearman, mesmos jogadores):

| Posição | n | Produção 2025 × ESPN 2026 | ESPN 2025 × ESPN 2026 |
|---|---|---|---|
| QB | 36 | 0,6 | 0,8 |
| RB | 98 | 0,8 | 0,7 |
| WR | 121 | 0,7 | 0,8 |
| TE | 39 | 0,6 | 0,8 |

##### Onde o método falha (produção total, temporada inteira: 46 contratos errados)

- **Altas perdidas (7):**
  - poucos jogos (3): Rice e Skattebo (8 jogos), Christian Watson (10);
  - 2º ano, rookie em 2025 (5): Skattebo, Loveland, Burden, Tuten e Dart. A tabela de
    2026 pagou a esses jogadores bem mais do que a produção do ano de estreia indicava.
- **Alarmes falsos (23), veteranos que produziram e a ESPN não acompanhou:**
  - 29 anos ou mais (7): Sutton, Adams, Diggs, Henry, Meyers, Jennings, Juwan Johnson;
  - trocaram de time entre a temporada e a tabela (6): Wan'Dale Robinson, Dowdle, Etienne,
    Jennings, Doubs, Pittman;
  - QB (2): Trevor Lawrence e Caleb Williams. A curva de QB num formato de 1 QB é baixa fora do
    topo e a ordem da ESPN não segue a produção;
  - sem causa nas categorias acima (8): Pickens, Pitts, Jaylen Warren, Troy Franklin,
    Quentin Johnston, Swift, Tre Tucker e Shaheed.
- **Alta com valor errado (16):** rookies de 2025 subestimados (Judkins, Egbuka, Tyler Warren,
  Fannin, McMillan); QBs superestimados (Stafford, Maye, Nix, Prescott); demais com erro de valor
  (Michael Wilson, Flowers, Jameson Williams, Parker Washington, Pierce, Chase Brown, Smith-Njigba).
- **Entra e sai da tabela:**
  - dos 50 veteranos que entraram em 2026, o método pôs 19 com valor;
  - dos 70 que saíram, tirou 66;
  - rookies de 2026 ele não enxerga. Isso só desloca a curva, sem efeito nos contratos medidos.
- **Troca de time medida assim:** time da última semana de 2025 (nflverse, via `gsis_id` da identidade
  do MyPFF) contra o time do pool do Sleeper de 31/07/2026.

##### Quando o sinal fica útil

- **Semana 4:** pior que todas as referências (216 acertos; pior time $62).
- **Semana 9:** o total piora (217); a média de colocação fica em 230 acertos, com o melhor pior
  time líquido entre as variações de produção ($15).
- **Semana 13 (o equivalente a hoje):** já iguala a temporada inteira. A média de colocação dá
  234 acertos e erro líquido de $5,9 (pior $12); por jogo dá 227.
- Ou seja, a partir da semana 13 o sinal parcial vale o mesmo que o da temporada inteira, com o
  mesmo limite: não supera o piso em acertos.

##### Réplicas no ecossistema

- **Manager:** nenhuma ordenação por posição nem conversão de colocação em valor. O
  `dynasty_values.py` só repassa o `positionRank` do FantasyCalc.
- **Optimizer:**
  - `optimizer/explorer.py:65` `positional_rank` (A46) é a função única de rank posicional, sobre
    os rosterados, por jogo com `RANK_MIN_GAMES = 4`;
  - `season_ppr` (C32) calcula o PPR da liga a partir do nflverse, só 2026 e só rosterados;
  - nenhum converte rank em valor ESPN.
- **Predictor:** curvas de idade por posição (`age_model.py`) para breakout, sem conversão em
  valor.
- **Sleeper:** devolve `pos_rank_ppr` pronto, mas no PPR genérico.

##### Opções (⛔ nenhuma arbitrada)

| Opção | O que é | A favor | Contra |
|---|---|---|---|
| P0 | Não usar produção; manter as opções da F1 (M0 limiares, M2 FC, M3 manual) | Nenhuma integração nova; o piso já é a melhor previsão pontual medida | Não aponta nenhuma alta |
| P1 | Produção como **sinal**: marcar "candidato a alta" no grupo do limiar, sem número | Aponta 12–18 das 25 altas | 11–23 alarmes falsos por ano; não muda a barra |
| P2 | Produção como **estimativa**: média de colocação ou de valor com a tabela anterior | Melhor erro líquido por time ($5,8–8,6; pior $12–17) e menos viés de direção | Erra 36 contratos; não supera o piso em acertos; medido num par só |
| P3 | Faixa: piso até a estimativa P2 | Mostra a incerteza; o piso continua visível | Dois números por jogador e na barra |

Sobre a fonte, se P1–P3: integrar o endpoint de estatísticas do Sleeper (chave `sleeper_id`, pontuação
da liga calculada no Manager, sem documentação pública) ou upload manual. Os arquivos do nflverse
ficam fora da produção.

##### Parecer (não é decisão)

O método de produção relativa, **sozinho, não sustenta a fase 2** como número previsto por jogador:
ele é pior que o piso em todas as medidas da F1. As variações que o combinam com a tabela anterior
também não superam o piso em acertos, mas são **as únicas que melhoram a folha do time** que a barra
mostra (erro líquido ~$6 contra ~$10, pior time $12–17 contra $28) e as que tiram o viés de direção
do valor, que é o que a renovação usaria. A margem vem de **um par de temporadas e 25 altas**: algumas
dezenas de contratos de diferença não são robustas. O maior erro sistemático é o **2º ano** (rookies
de 2025 que a ESPN valorizou acima da produção), e nenhuma variação o corrige.

Se o owner quiser seguir, o caminho de menor risco é **P2 ou P3 com a semana 13 como ponto de
partida**, combinado com a fatia B da F1 (guardar a previsão e as tabelas preliminares) para medir
de novo contra a primeira provisória de 2027, por volta de junho de 2027, antes de pôr número na tela.

##### Decisões que dependem do owner (somam-se às 10 da F1)

1. Usar a produção: P0, P1, P2 ou P3.
2. Se usar, qual variação: por jogo com mínimo de jogos, média de colocação ou média de valor, e o
   mínimo de jogos.
3. Fonte da produção em produção: endpoint de estatísticas do Sleeper (não documentado) ou upload
   manual.
4. Regra própria para jogador de 2º ano (o maior erro sistemático), sabendo que ela não foi medida.
5. A partir de que semana a estimativa aparece (o sinal se estabiliza na semana 13).
6. Medir de novo em junho de 2027 antes de exibir número (depende de guardar a previsão: decisões
   S e R da F1).
---

### F16 — `project_next_salary` diverge do rollover quando não há ESPN (renovação)
🔲 **Registrado 11/12/2026 (MAN-C2-REFINE, decisão 3 do owner sobre a F1 do [[C2]] — docs-only)**
— Prioridade **Baixa**

**O que a F1 do C2 mediu (P3):** sem valor ESPN (`espn_ref_value` 0 ou None), as duas funções do
motor respondem diferente para a mesma pergunta, "qual o salário da próxima temporada":

- `project_next_salary` devolve o **salário atual** antes de olhar o ano de contrato
  (`if not espn: return int(player.salary)`, [salary_engine.py:185-186](salary_engine.py#L185-L186));
- `apply_season_rollover` (a função do rollover real) **renova a $1** no ano 4
  (`_floor(0)`, [salary_engine.py:208-211](salary_engine.py#L208-L211)) e aplica `0,8 × 0` → $1 no
  ano 2 de waiver/FA.

Medido com o motor chamado direto: ano 4 a $29 sem ESPN dá **projeção $29 × rollover $1**.

**Alcance hoje: zero.** Não há jogador em ano 4 no banco local, e nenhum ano 3 tem ESPN 0 com
salário acima de $1. No ano 2 de waiver/FA a divergência só aparece com salário de ano 1 acima de
$1, o que a regra de ano 1 ($1) não produz. A primeira exposição possível é o rollover de 2028
(primeiras renovações), se algum jogador chegar lá sem ESPN.

**Onde pesa:** `project_next_salary` é a fonte da coluna PROJ do roster, do cap projector, do
`/budget` e do cap projetado da `/league` (`compose_budget`). Pré-rollover, essas telas mostrariam
para esse jogador um número que o rollover não vai gravar. E o horizonte da fatia 1 do [[C2]] não
pode encadear `project_next_salary` sem herdar a divergência.

**⛔ Não arbitrado:** qual das duas respostas é a regra (a renovação a $1 sem ESPN é o regulamento
6.9 lido ao pé da letra, com "valor de referência ausente"; manter o salário é a leitura
conservadora da projeção), e se a correção vai para o motor ou para o chamador.

**Cross-refs:** [[C2]] (F1, P3; dependência da fatia 1), [[OFF26-20]] (o T4 que fez de
`project_next_salary` a fonte única da projeção), [[OFF26-25]] (gate de tabela ESPN definitiva no
rollover, que reduz mas não zera a chance de rollover sem ESPN).

---

### OFF26-23 — Ano de contrato do rookie 2026 × rollover × passo 5
⚠️ **POKA-YOKE IMPLEMENTADO 10/08/2026 (MAN-OFF26-23) — smoke de produção PENDENTE (gate
[[PROC1]])** — Prioridade **Alta (a semana 17→24/08)** — Registrado + F1 no mesmo dia
(MAN-OFF26-23-REG-F1); diretriz do owner: **o sistema recusa a ordem errada, não depende de
disciplina**

**PRE-FLIGHT 14/08 (MAN-DP-PREFLIGHT-1808, read-only) — o que exatamente falta para ✅:** os três
gates estão **no código deployado** (conferido no `HEAD`: `rollover_order_gate` em
[draft_import.py:113](routes/draft_import.py#L113) chamado no `build_preview` `:166`; 409 +
`requires_force` no `toggle_rookie_draft`; backup automático no `clear_rookie_espn_store`) e o
último commit de código — `c8b750f`, do [[UX18]] — teve **smoke do owner aprovado em produção em
14/08**, o que o coloca no ar por descendência. **Falta apenas o exercício in situ**, que a
própria semana produz e que o VERIFY já descreveu: (1) domingo 17/08, com o draft real
**completo** e o rollover ainda pendente, abrir o preview em `/draft_import` → esperar **400
`rollover_pendente`** (preview não escreve — custo zero); (2) segunda 18/08, pós-rollover, o mesmo
preview passar. ⛔ Nenhum outro artefato pendente: o item fecha com essas duas observações.

#### F2 — entregue (MAN-OFF26-23, 10/08/2026): os 3 pontos de não-retorno cercados

**Princípio registrado (diretriz de desenho do owner):** ponto de não-retorno não se protege com
runbook — se a ordem importa, **o sistema recusa a inversão** (poka-yoke). Candidato a baseline do
DEV_METHODOLOGY na próxima consolidação (família [[MAN-METH-REG]]) — registrado, não consolidado.

1. **Gate no importador do draft** (`rollover_order_gate`, `routes/draft_import.py` — núcleo
   puro + chamada no topo do `build_preview`, então **bloqueia preview E confirm**): modo linear
   com `draft_season > current_season` → recusa com mensagem que cita o dano ("todo rookie
   viraria Ano 2") e o que fazer (passo 4). A condição observável é a season — `current_season`
   só avança NO rollover. **Modo auction fora do gate de propósito** (transitivamente gateado:
   sheet congelada ← definitiva ← urna ← `rollover_done`); **import histórico segue permitido**
   (`draft_season <= current` — comportamento antigo).
2. **Gate no passo 5** (`toggle_rookie_draft`): marcar sem NENHUM registro `rookie_draft` na
   season corrente → **409** com `requires_force` e mensagem que explica o que seria apagado (a
   classe nasceria a $1 — o consumidor mais crítico do store é o próprio import, achado da F1).
   Cenário legítimo de pular o import (season sem draft) → **`force: true` explícito**; a UI do
   painel transforma o 409 em confirmação informada (o texto do erro no `confirm()`) — nunca
   silêncio. `undo` não passa pelo gate.
3. **Clear com rede** (`clear_rookie_espn_store`): antes de apagar, grava **backup automático**
   (`rookie_espn_backup_<UTC>.json` em `dirname(DYNASTY_DB)` — o volume persistente, padrão F13,
   carimbo dentro do arquivo) e devolve `(n, path)`; o endpoint reporta o caminho no payload.
   **`restore_rookie_espn_backup(path)` reidrata pela porta única** (`upsert_rookie_espn`,
   valores E membership) — "o clear não tem undo" deixou de ser verdade. ⛔ Camada ADICIONAL:
   não substitui o backup manual pré-operação dos runbooks.

**Guardas respeitadas:** rollover/varredura/salary_engine/fluxo de contrato intocados (há teste
estático de que a varredura não mudou); caminho feliz do import byte-idêntico (gate só dispara na
inversão); once-only do rollover não regrediu (teste).

**Runbooks atualizados:** `runbook_urna_late_drop.md` ganhou a seção **"17→18/08 — a ordem
crítica"** (ESPN → rollover → import → agendar urna; ⛔ dos 3 pontos; passo 5 como último ato
pós-24/08 em seção própria) e o `runbook_cowork_liga_fantasma.md` ganhou a nota cruzada. Os dois
mencionam que **o sistema recusa a inversão**.

**Testes: `poka_yoke_test.py` (15)** — gate do import (4: bloqueia futuro, passa ordem certa,
histórico permitido, auction fora), passo 5 (4: 409 informado sem mutação, caminho feliz, force,
undo livre), clear com rede (3: backup antes do delete com carimbo F13, restore pela porta única
com membership, vazio não cria arquivo), guardas estáticas (4: once-only, gate no preview,
varredura intocada, 409+force presentes). **Suítes completas verdes** (54+35+15+14+19+34+25+36+
64+22).

**Smoke local (app real, cópia do seed, `_read_draft` simulado):** ordem errada → preview e
confirm **400 `rollover_pendente`** com a mensagem acionável; current avançado p/ 2026 → preview
200 sem gate (caminho feliz); passo 5 sem import → **409 `requires_force`** citando o dano. ⚠️
Não exercido: navegador (confirm() do force na UI) e o fluxo real de 18/08 — é o smoke do owner
e a própria semana.

#### VERIFY — a ordem real do gate no preview (MAN-OFF26-23-VERIFY, 10/08/2026, read-only)

**O que o smoke do owner viu (hash `7cf1a23`):** preview com draft_id inexistente devolveu
"Draft não encontrado na API do Sleeper" — não a recusa do gate. Das três leituras possíveis, a
evidência fecha na **(1): ordem correta por necessidade; o relato da entrega ("no topo do
build_preview") era impreciso.**

**A ordem real, passo a passo (`routes/draft_import.py:146-169`):**
1. `_read_draft(draft_id)` — id inexistente → **"não encontrado"** e fim (`:147-149`). É o que o
   owner viu: **sem draft não há season nem tipo para o gate julgar** — a recusa de not-found
   ANTES do gate é o desenho correto, não furo.
2. `status != "complete"` → **"não está completo"** e fim (`:150-152`).
3. `is_rookie` (do `draft.type`) e `season` (do `draft.season`) são extraídos (`:154-161`) — **os
   dois insumos do gate nascem AQUI**, da leitura; por isso o gate não pode vir antes.
4. `_team_by_roster` (`:162` — 1 leitura de API extra antes do gate; custo, não risco — nota
   abaixo).
5. **O gate roda (`:166-169`)** — e o confirm reusa o `build_preview`, então a mesma recusa vale
   nos dois endpoints. **Nada é escrito antes do gate em caminho nenhum** (preview nunca escreve;
   as escritas do confirm vêm muito depois).

**A sequência de domingo (id válido de 2026, completo, rollover pendente):** passos 1-2 passam,
`is_rookie=True`/`season=2026` no 3, gate dispara no 5 → **400 `rollover_pendente`** em preview E
confirm. Nenhuma reordenação necessária. Nota menor registrada (não é fix): mover o gate para
antes do `_team_by_roster` pouparia 1 chamada de API na recusa — micro-otimização, sem efeito de
correção.

**Por que o gate NÃO é exercitável em prod HOJE com draft real:** o único draft linear de 2026 (o
da liga real, 17/08) está `pre_draft` — o check de status (`:150`) dispara **antes** do gate. O
draft de 2025 é `complete` mas `season <= current` → exercita o **bypass** (histórico permitido),
não o gate. **O teste que vale acontece naturalmente domingo à noite:** draft real completo +
rollover ainda pendente → abrir o preview no `/draft_import` → **esperar a recusa
`rollover_pendente`**. Zero efeito colateral (preview não escreve) — é o poka-yoke se provando in
situ, e entra como conferência do roteiro de 17/08. Opcional para hoje: **mock draft** no Sleeper
(linear, season 2026, completar) e usar o id no preview — mock vive fora da liga, preview não
escreve nada.

**Cobertura da suíte, respondida:** a DECISÃO de domingo é `test_classe_de_season_futura_bloqueia`
(exatamente `(True, 2026, 2025)` → recusa, contra o núcleo puro); a FIAÇÃO é
`test_gate_roda_no_preview_e_por_tabela_no_confirm` (estático). A sequência ponta-a-ponta (id
válido + season futura + rollover pendente → 400 nos DOIS endpoints) foi exercida no smoke da F2
contra o app real com `_read_draft` simulado — não vive na suíte porque exigiria mock de rede.
**Parecer opcional registrado (não implementado — sessão read-only):** um caso de endpoint com
`_read_draft` monkeypatchado no `poka_yoke_test` (~10 linhas) fecharia o vão.

#### FIX — SyntaxError no JS inline da /offseason (MAN-OFF26-23-FIX, 10/08/2026)

**O que o smoke do owner pegou (hash `6ecb90e`):** clicar no passo 5 não fazia nada. Console:
`Uncaught SyntaxError: Invalid or unexpected token` + `toggleFlag is not defined` — na edição
gerada do `6ecb90e`, o `\n\n` da mensagem do confirm virou **quebra de linha real** dentro da
string JS; o parse do bloco inteiro morreu e **nenhuma** função da página existia (inclusive os
botões dos passos 3 e 4, de que o 18/08 depende). O gate de servidor estava íntegro — o 409 nunca
chegou a ser requisitado; nada foi gravado. Era exatamente a parte declarada "não exercida em
navegador" na entrega.

- **Fix de 1 linha** (`offseason.html:763` — a string voltou a ter `\n` literal). Varredura dos
  irmãos: **todos os blocos `<script>` de todos os templates** parseados via node — só o
  offseason estava quebrado.
- **Exercido em DOM headless** (não há browser instalável nesta máquina — declarado): todas as
  13 funções de onclick da página definidas; clique no passo 5 sem import → confirmação informada
  **com o texto do dano e a pergunta na mesma caixa**; cancelar → zero segundo POST + feedback
  "Cancelado"; aceitar → repost com `force: true`. Passos 3/4 voltam a responder por construção
  (o bloco parseia inteiro).
- **Guarda permanente: `template_js_test.py` (3 testes)** — parseia o JS inline de TODO template
  (node quando disponível; fallback de heurística de string não terminada — a classe exata do
  incidente — quando não; **nunca silencioso**, o relatório diz qual camada rodou). Provado
  contra a regressão real: o teste **falha no `6ecb90e`** e passa no fix.

**Lição registrada (candidata [[MAN-METH-REG]]):** *poka-yoke silencioso é meio poka-yoke — a
mensagem é parte do mecanismo.* O gate de servidor existia e recusava, mas a camada que
transformava a recusa em decisão informada estava morta, e o conjunto degradou para "botão que
não faz nada". Corolário operacional: JS de template só entra com parse conferido
(`template_js_test.py` agora força isso no baseline) — e edição gerada de template com escapes é
ponto de atenção de revisão.

**Pergunta do owner (10/08, 7 dias do draft):** o rookie drafteado em 2026 entra e **permanece**
com contrato Ano 1? A dúvida é a interação de três mecanismos: aquisição via rookie draft
(`record_acquisition`, Ano 1 por `floor(ESPN×1,2)`), **rollover** (incrementa `contract_year`) e
**passo 5** ("Rookie Draft Done", que roda `clear_rookie_espn_store`). Cross-ref: [[OFF26-9]]
(acoplamento de fases — a família é real), OFF26-20-FIX (caso Gainwell), F1b do [[M21]] (o clear
do passo 5).

#### Q1 — A ordem canônica: existe no desenho, NÃO no código

- O painel implementa a ordem 1→7 com gates reais até o rollover: **passo 4 (rollover) exige
  passos 2+3** (lottery travado + ESPN atualizado) e é **once-only** — reexecução devolve 400
  "Rollover ja foi executado" (`offseason.py:674-675`). A urna exige `rollover_done`
  (`rollover_blocks_urn`, `late_drop.py:135` — escape só pelo banner de ensaio).
- ⛔ **Mas o importador do draft (OFF26-3) NÃO tem gate de `rollover_done`** — nada no código
  impede importar o rookie draft **antes** do rollover. A ordem *rollover → import do draft* é
  **disciplina operacional**, não invariante. O calendário do owner (17/08 draft no Sleeper ·
  18/08 ESPN definitiva + rollover) pressupõe exatamente essa disciplina: o draft ACONTECE dia 17,
  mas o **import para o Manager** é um ato separado — e é ele que cria os contratos.

#### Q2 — O rookie atravessa o rollover? Depende SÓ da ordem do import

**O filtro real da varredura, citado:** `Player.query.filter_by(is_dropped=False)`
(`offseason.py:686`) — **cega a contrato recém-aberto**; não há skip por `contract_start_season`
nem por data. Para cada um, `apply_season_rollover` faz `next_yr = contract_year + 1`
(`salary_engine.py:206`).

- **Import DEPOIS do rollover (a ordem segura):** o rookie nasce Ano 1 na season 2026 e **nada o
  toca até o rollover de 2027** — o once-only garante que o rollover 2026 não roda de novo. ✅
- **Import ANTES do rollover:** cada rookie importado entra na varredura e vira **Ano 2 com
  valorização** no dia seguinte — o Gainwell em massa, para a classe inteira. ⛔ Este é **o ponto
  de não-retorno da semana**.

#### Q3 — Estado de produção: o rollover 2026 ainda NÃO rodou (alta confiança; conferência pronta)

Dois indícios convergem: o seed local (working tree) tem `current_season=2025` +
`rollover_done=false`, e o **smoke da urna em prod (07/08) precisou do escape do banner de
ensaio** — que só existe para contornar o gate `rollover_done` pendente (`rollover_blocks_urn`).
Se o rollover tivesse rodado, o escape seria desnecessário. **Implicação: a janela de risco da Q2
está inteira à frente.** Conferência observável (Render Shell, read-only):

```bash
sqlite3 /data/dynasty.db "SELECT key, value FROM app_config WHERE key IN
  ('current_season','rollover_done','rookie_draft_done','offseason_step','auction_done');"
sqlite3 /data/dynasty.db "SELECT contract_year, COUNT(*) FROM players WHERE is_dropped=0
  GROUP BY contract_year;"
```

`current_season=2025` + `rollover_done=false` confirma; a distribuição de `contract_year` é a
foto de antes (compare depois do rollover: tudo deslocado +1, renovações em 1).

#### Q4 — O passo 5 não gateia NADA além de si mesmo (o plano de segurar o clique é seguro)

Leitores de `rookie_draft_done` no código: **só a UI do painel** (`offseason.py:182,198` — status
do passo) e o próprio toggle. **Nenhum mecanismo entre 17 e 24/08 depende dele marcado**: o
importador (linear e auction) não o lê, o congelamento da exclusão não o lê, a urna não o lê, a
auction não o lê. Efeitos do clique: (1) flag `rookie_draft_done=true`; (2) **o clear do store**
(`clear_rookie_espn_store`) — e reverter **não repopula** (`offseason.py:731-734`).
✅ **O plano "não marcar o passo 5 até pós-24/08" é validado** — custo zero, e evita o achado da
F1b do M21 (o clear evaporaria a camada de valor na semana do caso de uso).

#### Q5 — Gainwell como lente: mesma manifestação, raiz DISTINTA

A correção `2→1` do OFF26-20-FIX tratou **semântica de canal de aquisição**: contratos de
`free_agent` (add grátis) que deviam **recomeçar** e carregavam ano herdado — raiz no vocabulário
do rebuild F8, resolvida caso a caso pelo canal (`tx.type` da API) e reparada pela porta canônica
`contract_year_correction`. **Não era** incremento de rollover sobre contrato recém-aberto. O
risco daqui (ordem de fases) é **outra raiz com o mesmo sintoma** (`contract_year` um acima).
O fix de lá **cobriu a raiz de lá**; a raiz daqui **não tem guarda de código** — o que existe é o
roteiro abaixo. Se o pior acontecer, a porta `contract_year_correction` é o caminho de reparo já
construído (auditável, molde M2).

#### O ROTEIRO SEGURO DA SEMANA (17→24/08)

**Não há conflito entre os dois objetivos** (rookie Ano 1 · store vivo até a auction) — ambos
saem da mesma disciplina de ordem:

| Data | Ação | Guarda |
|---|---|---|
| 17/08 | Rookie draft **no Sleeper** (liga real). ⛔ **NÃO importar ainda** | O import antes do rollover é o ponto de não-retorno (Q2) |
| 18/08 | **Nesta ordem, no mesmo dia:** (1) import ESPN definitiva (passo 3) → (2) **rollover** (passo 4) → (3) **só então** importar o rookie draft (OFF26-3 linear) | O rollover exige passo 3; o import do draft usa o store (`rookie_espn_adjusted` → `floor(ESPN×1,2)`); rookies nascem **Ano 1/2026** e nada os toca até 2027 |
| 18/08+ | Agendar a urna (o gate `rollover_done` agora passa sem escape) | `rollover_blocks_urn` |
| 20/08 | Cortes no Sleeper → sync (sheet provisória) | Fluxo OFF26-1/2 inalterado |
| 22/08 | Urna fecha → revelação → sync (sheet definitiva) → **congelar exclusão** | Fluxo OFF26-10/11 inalterado |
| 24/08 | FA auction na fantasma → **import auction** (gate da sheet congelada) | ⛔ **Passo 5 AINDA não marcado** |
| pós-24/08 | Marcar **passo 5** (clear do store — agora inofensivo) → passo 7 (auction done) | Q4: nada dependia dele; o store já cumpriu os dois papéis (salário do draft + valor na busca, se a fatia B entrar) |

**Pontos de não-retorno marcados:** (1) importar o draft antes do rollover — reparável só via
porta de correção, um a um; (2) marcar o passo 5 antes do **import do draft** — zeraria os
salários da classe para $1 (o import lê o store), reparável só re-importando após repopular o
store; (3) o clear não tem undo (reverter o passo 5 não repopula).

#### Listas da regra MAN-METH-REG

**(a) Premissas do calendário/plano que o código contradiz:**
1. *"A ordem das fases está garantida pelo sistema"* — **não está**: o gate real acaba no passo 4;
   o import do draft roda a qualquer momento. Parecer: um gate `rollover_done` no import linear é
   candidato natural a item de código — **não arbitrado aqui**, decisão do owner.
2. *"Segurar o passo 5 pode travar algo da semana"* (a dúvida implícita do plano) — **refutada por
   grep**: nada lê a flag além da UI do painel.

**(b) Comportamentos existentes que o plano da semana omite:**
1. ⚠️ **O consumidor mais crítico do store é o PRÓPRIO import do draft** (`rookie_espn_adjusted` →
   salário), não a busca/auction que o plano queria proteger — segurar o passo 5 protege os dois,
   mas a ordem "import antes do clear" é ainda mais dura que o plano supunha.
2. O rollover é **once-only** (400 na reexecução) — a família "rollover roda de novo e incrementa
   o rookie" **não existe**; o risco é só de ordem, não de repetição.
3. A urna **exige** `rollover_done` — atrasar o rollover além de ~21/08 empurraria o agendamento
   da urna (o escape de ensaio não é para produção).
4. O passo 4 exige o passo 3 — a ESPN definitiva (18/08) **precede** o rollover por construção; a
   ordem interna do dia 18 (ESPN → rollover → import) sai do próprio painel.

---

### OFF26-24 — Script de população do board da liga fantasma
🔲 **CRITÉRIO DE 19/08 ✅ CUMPRIDO EM 12/08/2026 (MAN-OFF26-24-GO) — ciclo limpo 12/12 +
auditoria + RESET exercido, zero intervenção, 7 dias antes do prazo. Decisão do owner: o
script É O PLANO A da população real de 22/08; Cowork/runbook rebaixado a plano B
(contingência). O item fecha ✅ (e migra ao archive) após a população real de 22/08 — que é o
USO, não o critério.** — F2a/F2b 11/08 + FIX9/10/11 + GO 12/08 — Registrado + F1 em 10/08
(MAN-OFF26-24-REG-F1) — Prioridade **Alta (uso real 22/08)** — decisão do owner (10/08)
**revertendo o adiamento para 2027**: (a) rollback é
trivial e do próprio owner (RESET DRAFT / remoção manual; pior caso = recomeçar, sem dano
possível à liga real); (b) a variância do Cowork (~2h a ~5h; 2ª execução: **58min para 3 times**
por timeouts) ameaça a janela de 48h entre late drop (22/08) e auction (24/08)

**Condições de contorno (do prompt de 10/08 — RESOLVIDAS em 12/08, planos INVERTIDOS pelo GO):**
o Cowork permaneceu plano A até a validação do script, cumprida em 12/08 (antes do prazo de
19/08) — **agora o script é o plano A e o Cowork é a contingência**. As duas proibições seguem
PERMANENTES: ⛔ **API interna não documentada do Sleeper VETADA** (sem contrato, risco de ToS,
expõe a conta do comissário). ⛔ **Nada roda contra a liga real em hipótese alguma** — a guarda
de `league_id` é requisito de nascença.

#### Ensaio de 11/08 (Cowork) — a spec que faltava, e o achado que define a arquitetura

**Executado:** 18 keepers do MellowBR populados no board (draft `1392654933580353536` — fixture
de leitura, o id muda a cada reset), total **$176 conferido por API**; os picks permanecem no
board **de propósito** como fixture viva da validação read-only da F2a. Mapa dos 12 slots
anotado (Team 1=MellowBR … 12=freddupont) — derivado sempre, fixture só confere.

**A spec de seletores (respostas aos 7 itens da F1):** classes **BEM legíveis**; board no
**documento principal (sem iframe)**; **264 células no DOM, sem virtualização**; menu de contexto
= `div.item` com title "Set Player" / desc **"Manually set a player for Team {N}"** (o N confirma
o time); busca = `input[placeholder="Find player Ctrl + U"]` — **há 3 na página, usar o do
modal**; linha de resultado = `.player-rank-item2` com `.position`/`.team` (anti-homônimo pelo
DOM, nunca pixel); "+" = `.draft-button` (desabilitado = classe `disable`); confirmação nasce
**"Assign a player"** e vira **"SET PLAYER"** (`.linear_gradient`). Viewport oscila **1197↔1496,
DPR 0.8** — âncora por seletor/texto, nunca pixel. Interação: **eventos reais de teclado**
obrigatórios — setar `.value` programaticamente **não dispara o filtro** de busca. ⚠️ Único
seletor que o resumo não fixou: a **célula** do board — o comando `probe` do script anota.

**O achado que define a arquitetura — o cliente MENTE:** pós-SET PLAYER o board pode **não
atualizar**, e o toast vermelho **"This pick could not be processed" pode aparecer COM o pick
gravado**. Portanto: **comando via DOM, verdade via API** — assentamento confirmado em
`GET /v1/draft/{draft_id}/picks` (lag ~3s, retry de leitura), nunca pelo board/toast. Redes:
**o servidor rejeita pick duplicado** (re-comando é seguro) e o caso **Caleb** (staging
revertido) → re-comando. As 3 correções de runbook do ensaio (verificação por API · filtro
K/DEF relaxado a fallback · nota Diggs/D.Jones = dado fresco) entraram no
`runbook_cowork_liga_fantasma.md` — que segue plano A.

#### F2a — entregue (MAN-OFF26-24-F2a, 11/08/2026): esqueleto + guardas + 1 designação

**`tools/phantom_board/`** (standalone, fora do app Flask) — mesma separação da casa: **núcleo
puro** (`core.py`: guarda de liga, parse de picks com as armadilhas do OFF26-4 — sid de DEF é
sigla, amount é string —, mapa slot↔owner por `draft_order`, casamento sheet↔picks POR SID com
5 baldes, decisão de assentamento) + IO (`sleeper_api.py`: API pública read-only, o caminho D1;
`board.py`: Playwright) + `cli.py` (3 comandos) + README de execução para o owner.

- **Fundação Playwright:** headed, **perfil persistente dedicado** (`launch_persistent_context`;
  login manual 1×; zero credencial; ⛔ nunca o perfil principal); busca e preço por **teclas
  reais** (`press_sequentially`/`press` — o achado do `.value`); cliques por seletor/texto.
- **Guardas de nascença:** `LEAGUE_ID` hardcoded + `league_guard` roda **antes de abrir o
  browser** (teste estático garante a ordem) + conferência do nome "Dynasty SB FA Auction" na
  página antes do 1º clique + `assert_allowed_click` com a lista de proibições (**START DRAFT /
  RESET DRAFT nunca são clicados**). `draft_id` derivado a cada uso (D1).
- **Camada de verdade:** `fetch_picks`/`fetch_draft`/`fetch_users`; `validate` (read-only, zero
  browser) casa picks vivos × sheet e imprime contagem+total por time — a conferência da F2a é
  os **18 = $176** do MellowBR.
- **`designate` ponta a ponta:** célula→menu (verificação canônica pelo texto "for Team {N}";
  time errado → Escape e varre)→busca→anti-homônimo pelo DOM (posição obrigatória; divergência
  de sigla vira **aviso** — nota Diggs/D.Jones; 0 ou 2+ candidatos abortam)→"+" (nunca o
  nome)→preço (nasce $1; >$1 → Ctrl+A+dígitos)→SET PLAYER→**poll na API até assentar**
  (toast ignorado; duplicata = sucesso; timeout → 1 re-comando; 2º timeout → **aborta barulhento**
  com screenshot + trace + relatório JSON). Relatório JSON nos dois modos (`runs/`).
- **Manager: exposição mínima do parecer Q2** — `GET /api/admin/keeper_sheet_export`
  (`@admin_required`): o pacote do `build_sheet` (sid + owner_id) reshapeado por
  `_sheet_export_payload` (puro, testado). ⛔ `build_sheet`/núcleo da auditoria **intocados**;
  nenhuma segunda definição de keeper — o owner salva a resposta logado e passa o arquivo ao
  script.
- **Testes: `phantom_board_test.py` (30)** — guarda de liga (incl. o id hardcoded), parsing
  (amount string, DEF sigla, lixo não levanta), mapa de slots (fixture do ensaio confere
  formato), casamento (casado/salário divergente/owner divergente/fora da sheet/faltantes/DEF/
  totais), assentamento (4 estados), reshape do endpoint, e **guardas estáticas do driver**
  (proibições consultadas, guarda antes do browser, verdade via API, playwright lazy — o
  `validate` roda sem ele —, teclas reais, "+" nunca o nome). Suítes completas verdes
  (54+35+15+3+**30**+14+19+34+25+36+64+22).
- ⚠️ **Não exercido nesta sessão:** o driver em navegador real (sem browser logado na máquina do
  Code) — **a validação da F2a é do owner**, roteiro em 4 passos no README (`validate` read-only
  18=$176 → `probe` anota o seletor da célula → `designate` de 1 keeper de outro time →
  conferência do abort com league_id errado). De carona, a guarda de liga **já passou contra a
  fantasma real** (o `validate` derivou o draft ao vivo na sanidade de CLI).

##### FIX da guarda de identidade (MAN-OFF26-24-F2a-FIX, 11/08/2026)

**O 1º probe real do owner pegou:** a guarda abortou com "não exibe 'Dynasty SB FA Auction'" —
mas o board CERTO tinha carregado (URL com o draft_id derivado; picks do ensaio visíveis). Causa:
**a página do draft não exibe o nome da liga** (mostra "MellowBR's Draft", "12-team PPR
Auction") — a guarda procurava texto que não existe naquela superfície. E o **`validate` já
estava verde em execução real: 18/18, $176, zero divergências** — meia F2a validada antes do fix.

- **Guarda refeita POR CONSTRUÇÃO** (`core.url_guard`, puro+testado): derivação do `draft_id`
  pela API → navegação → **a URL contém o draft_id derivado** — mismatch/redirect → aborto
  barulhento. O título da página virou **conferência secundária informativa** (logada, não
  gate); teste estático garante que `LEAGUE_NAME` não volta a ser gate no driver. A exigência
  não relaxou — mudou a FONTE da prova.
- **1ª vida do perfil tratada:** janela deslogada renderiza o board como espectador com **"JOIN
  DRAFT" visível** — o script detecta, pausa e pede o login manual ("logue na janela e pressione
  Enter"; fallback sem stdin: espera o sinal sumir, até 120s) em vez de estourar em 20s. **JOIN
  DRAFT entrou na lista de cliques proibidos**; teste estático garante que o fluxo de login não
  contém `.click()`.
- **`designate` herda o fix por construção** — os dois comandos passam pelo mesmo `open_board`.
- README com o fluxo real da primeira execução. Testes 30 → **35**.

**FIX2 (MAN-OFF26-24-F2a-FIX2, 11/08):** a re-execução esbarrou no **hCaptcha do Sleeper, que
recusa verificar dentro do Chromium de teste** ("Failed to get captcha verification" — anti-bot
detecta o navegador de automação; o desafio nem renderiza). Bloqueio de **porta**, não de
operação (as designações do Cowork nunca exigiram captcha). Fix: launch pelo **Chrome real
instalado** (`channel="chrome"`, mesmo perfil dedicado) + as duas mitigações padrão do
Playwright para o widget renderizar o desafio **ao humano** (`AutomationControlled` off,
`--enable-automation` removido) — ⛔ **nada resolve nem burla captcha: o owner resolve na
janela**, e há teste de que nenhuma lib/serviço de resolução aparece no driver. Chrome ausente →
aborto com instrução (**nunca** fallback silencioso ao Chromium). Testes 35 → **36**; requisito
novo no README: Chrome instalado.

**FIX3 (MAN-OFF26-24-F2a-FIX3, 11/08):** o 1º `designate` real (Cam Ward → Trust The Process)
abortou correto e barulhento com **mapa slot↔owner VAZIO** — diagnóstico contra a API viva:
`draft_order` é **None** no draft `pre_draft` pós-RESET, **mas `slot_to_roster_id` está presente
e completo**, e `/league/rosters` dá roster→owner. **Cadeia de resolução implementada**
(`core.resolve_slot_map`, pura): (a) `draft_order` quando presente → (b)
**`slot_to_roster_id` × rosters** (API pura, sem ambiguidade — resolve o caso real) → (c) slots
observados nos picks; esgotou → **abort nomeando a fonte que faltou** + último recurso
`--team-slot N`. A confirmação final segue sendo **o menu do DOM ("for Team {N}")** dentro do
fluxo — confirmação, nunca fonte primária. A **fonte usada vai ao relatório JSON**
(`slot_map_source`). **De carona, um achado do diagnóstico: o check de owner do `validate`
estava INERTE** (mapa vazio → `slot_owner=""` → a comparação nunca disparava; os "18/18" valiam
para sid+salário, não para owner) — com a cadeia, o `validate` passa a conferir owner de
verdade. Testes 36 → **42** (cadeia com fixtures no formato real medido, incluindo o par
Cam Ward/michelzela do abort).

**FIX4 (MAN-OFF26-24-F2a-FIX4, 11/08):** o designate seguinte expôs, pelo call log, que a
**ordem do DOM das células não corresponde a colunas** — `[id^='draft-cell']` nth(1) caiu numa
célula **preenchida** do MellowBR, abriu **"Change Player"** e o underlay interceptou 30s de
retries até timeout (zero picks novos — nada alterado); e o handler crashou com
`UnboundLocalError: 'ok'` em vez do abort limpo. Três fixes: **(1) navegação POR COLUNA** — a
N-ésima `.team-column` (12 no DOM) → primeira `.cell` sem `.drafted`; a ordem é candidata e **o
menu segue decidindo** ("for Team {N}", agora julgado pelo núcleo puro `choose_menu_item`, com o
N casando por **fronteira** — "Team 1" não casa slot 10); qualquer outra coisa → Escape + abort
(nada de varrer células). **(2) "Change Player" virou proibição** (lista + decisão própria no
menu: célula preenchida = célula errada, nunca prosseguir). **(3) `ok` nasce antes do try e
QUALQUER exceção produz o abort padrão** (screenshot + relatório + evento no log) — o crash do
handler não engole mais o abort. Testes 42 → **50** (menu decidido com o call log real como
fixture; guardas estáticas: coluna-nunca-nth-global, CHANGE PLAYER na lista, handler sem
crash).

**FIX5 (MAN-OFF26-24-F2a-FIX5, 11/08):** a run seguinte avançou por TODO o caminho (mapa ✓
coluna ✓ célula ✓ menu "for Team 10" ✓ busca ✓) e abortou no anti-homônimo com **"0 candidatos
QB" — com o Cam Ward na própria lista do abort** (`'QB
TEN TEN'`). Bug de **parsing, não de
busca**: o innerText real vem **empilhado por newlines**, com **sigla duplicada** e **status de
injury concatenado** (`'RB
DET
QUES DET'`) — o matcher esperava o formato limpo do ensaio.
Fix: **`parse_result_row` + `select_candidate_rows` no núcleo puro** — tokenização por
whitespace, posição = vocabulário, sigla = 2-3 maiúsculas fora dele (QUES/OUT caem por
tamanho); **o critério NÃO relaxou** (posição exata; 0 ou 2+ candidatos abortam; sigla é logada
p/ conferência humana — a sheet não a carrega) e **o "+" clicado é o da linha ELEITA**
(`rows.nth(idx)`), nunca a primeira. Testes 50 → **60** — as linhas LITERAIS do abort são
fixture (Cam Ward acha exatamente 1 QB; 2 homônimos seguem abortando).

**FIX6 (MAN-OFF26-24-F2a-FIX6, 11/08):** o parser novo funcionou — sobre a lista ERRADA: as 57
linhas parseadas eram o **ranking de FUNDO da página** (todas as posições, 5 QBs), não o
resultado do modal ("5 candidatos QB" → abort correto, que recusou clicar QB aleatório). Fix:
**tudo escopado ao CONTAINER do modal** (`_modal` — o menor ancestral do botão "Assign a
player"/"SET PLAYER" que contém o input de busca, ancorado por estrutura): busca, linhas, "+" e
preço; ⛔ nenhum locator global sobrevive (guarda estática). E **o efeito da digitação é
conferido ANTES do matching** (`search_filter_check`, núcleo puro: dezenas de linhas = fundo/
busca não aplicada → abort "busca não filtrou" — o caso das 57 é fixture). Anti-homônimo
intacto. Testes 60 → **65**; README com a instrução do probe para o wrapper do modal.

**FIX7 (MAN-OFF26-24-F2a-FIX7, 11/08):** a heurística do FIX6 achou o trio **do fundo** — o
call log + screenshot provaram que o manual pick vive num **`<div id="modal"
role="alertdialog">`** (header **"Make Manual Pick for Team 10"** dentro dele, o sinal do
ensaio) e a página de fundo **duplica** input/lista/botão; o input resolvido ficou FORA do
dialog aberto, com o underlay interceptando 30s. Fix: **âncora no `#modal` quando presente**
(a heurística de ancestral vira FALLBACK, logada como `ancestral_fallback` no relatório);
**espera de ESTADO** pelo modal após o Set Player (não sleep; não abre → abort "modal do
manual pick não abriu"); e o **header vira verificação de identidade** (núcleo puro
`modal_header_check`: time errado → abort; dialog sem o header — residual/aviso → **Esc +
abort nomeando o conteúdo**). O caso do abort é impossível por construção: o escopo nasce do
próprio `#modal`. Testes 65 → **66**.

**F2a FECHADA (11/08, placar real):** 1 designação real **assentada e confirmada pela API** (Cam
Ward $1 → Trust The Process), `validate` **19/19 com zero divergências**, mapa vivo pela cadeia.
**A lição final, descoberta na própria pele:** o pick GRAVOU numa run intermediária que morreu
antes do poll (o desync do ensaio mordeu o script) e a run seguinte gastou um ciclo com "busca
vazia misteriosa" — jogador designado **some do pool designável**. Consequência de desenho:
**idempotência é a PRIMEIRA verificação, não a última.**

#### F2b — entregue (MAN-OFF26-24-F2b, 11/08/2026): loop completo + idempotência + auditoria como juiz

- **Idempotência pré-designação** (`core.idempotency_decision`, 4 casos + o de amount ausente):
  antes de QUALQUER clique, o sid é conferido nos picks da API — já assentado no time/preço certo
  → `ja_assentado` (sucesso, zero cliques); divergente → **conflito** (aborta o time, decisão
  humana); ausente → designa. E **"lista vazia após filtro" re-checa a API antes de abortar**
  (`EmptySearchResult` no driver — o desync corre; só vira abort se a API confirmar ausência).
- **Loop por time** (`populate --team-slot N`): designa os faltantes em sequência; ao fim,
  **conferência contagem+soma contra a sheet via API**; falha num keeper → **aborta O TIME** com
  o que assentou preservado (o modo de falha do runbook), sem contaminar os demais.
- **Campanha** (`populate --all`): 12 times em ordem de slot, pulando os completos —
  **retomável por construção**. `bloqueado_teto` ("does not have enough budget", §B.3.2 —
  casos reais: AlexTheDawg $203, Miller Time! $200) é **resultado esperado** pré-late-drop:
  registra e segue; o exit code o trata como não-falha.
- **O juiz independente:** o relatório instrui a **auditoria OFF26-4** (`/admin/keeper_audit`)
  sobre o board populado — o veredito é dela, não da contagem do script. Relatório JSON com o
  placar por time (designados/ja_assentados/bloqueados/falhas) + resumo da campanha.
- **Critério de 19/08 no README:** RESET (owner) → `populate --all` com sheet provisória
  (12/12 processados, zero intervenção) → auditoria coerente → RESET final (rollback provado).
- **Testes 66 → 86** (idempotência 5, plano/retomabilidade 3, teto 2, campanha 2, header do
  modal 3 — os do FIX7 que faltavam —, + 5 guardas estáticas: idempotência-antes-do-designate,
  recheck da busca vazia, teto não-erro, falha não contamina, populate sem RESET/START). Suítes
  verdes. ⚠️ O loop em navegador real é o ensaio do owner — o critério de 19/08.

**FIX8 (MAN-OFF26-24-FIX8, 11/08): o assentamento vira ASSÍNCRONO — o lag real matou o poll
bloqueante.** O teste morno provou o defeito da impaciência: o pick do Josh Allen ($30, preço
editado certo — o caminho >$1 provado de brinde) **gravou na hora** e a API pública levou
**>5 MINUTOS** para refleti-lo (validates 16:54→19 picks, 16:57→20, tudo casado); o poll de 15s
desistiu de um sucesso lento → retry → busca vazia (o board local, CERTO, já escondia o
designado) → abort falso. No ensaio o lag fora ~3s — **a variância é o fato central**. ⚠️
Hipótese do owner em teste (tarefa 7): a propagação pode depender de **visita de cliente**
(cache preguiçoso) — o validate que viu 20 rodou logo após abrir o board num navegador.

- **`command_pick`** — comanda (menu→busca→+→preço→SET PLAYER) e **segue sem poll**
  (`pendente_confirmacao`; o board local preenchendo a célula é o feedback); a recusa de TETO
  continua síncrona (o aviso é imediato).
- **`reconcile_team`** — reconciliação POR TIME: teto generoso (300s, poll 5s), **reload do
  board no MEIO do teto** com pendência viva (a visita do próprio script como possível gatilho
  do cache — tarefa 7) e **telemetria por keeper** (`segundos_apos_comando` + `apos_reload`):
  fila contínua = lag puro; rajada pós-reload = cache por visita. O achado redefine a espera
  de 22/08.
- **`post_teto_decision` (núcleo puro)** — pendente que não apareceu: board local o mostra
  designado → **`assentado_local_api_atrasada`** (aviso; ⛔ nunca re-comandar); disponível →
  **1 re-comando** + mini-reconciliação (60s); esgotou → falha **do keeper**, preservando o
  resto do time.
- **Idempotência em LOTE** (`classify_team_keepers`) antes do 1º clique; **busca vazia cruza
  run própria → API → board local** antes de abortar (tarefa 5 — `sumiu_da_busca_pos_comando`).
- **Testes 86 → 87** (simulador puro de reconciliação com lags 3s/40s/6min, decisão pós-teto,
  lote, + guarda estática do assíncrono: reload no meio, telemetria, poll bloqueante morto).
  Suítes verdes. Re-teste morno do owner: `populate --team-slot 10` → 2 no lote de
  ja_assentados + 19 comandados + reconciliação fechando o time — e a telemetria respondendo
  a hipótese do cache.

**FIX9 (MAN-OFF26-24-FIX9, 12/08): a campanha real expôs dois defeitos encadeados — o abort de
time deixava o MODAL aberto (crash cru no time seguinte) e o anti-homônimo contava OUTROS
jogadores como candidatos.** Run `populate_20260812T131804Z` (`--all`): idempotência em lote
funcionou (53 ja_assentados, zero cliques, board íntegro no validate) — e a falha no slot 3
derrubou o processo com traceback cru.

- **Diagnose do parser (screenshot `abort_slot3.png`): NÃO era artefato de DOM** (família FIX5
  descartada). A busca do Sleeper é **FUZZY**: "Malik Willis" devolveu 4 linhas REAIS — o alvo
  (QB·MIA) e três FAs de sigla vazia (Malik Williams WR, Malik Williams RB e **Hajj-Malik
  Williams QB** — o "segundo QB" do abort). O parse do FIX5 estava certo; faltava o **NOME** no
  critério de candidato. `select_candidate_rows_named` (núcleo puro): candidato REAL = posição
  exata (critério intacto) **E** nome buscado como sequência de tokens do texto da linha
  (`row_matches_name` — normaliza acentos/caixa/pontuação; hífen preservado: "Hajj-Malik" não
  casa "Malik"). ⛔ **Sigla vazia NÃO desqualifica** — FA real é linha legítima (filtrar por
  sigla excluiria keeper cortado da NFL). 0/2+ candidatos REAIS seguem abortando.
- **Higiene de estado (o crash):** o abort do anti-homônimo saía de `_pick_search_result` com o
  SET PLAYER aberto — o clique do time seguinte foi interceptado por `#modal[role=alertdialog]`
  por 30s até um TimeoutError que escapou **cru** (o loop de keepers só capturava
  BoardAbort/EmptySearchResult), violando a garantia do FIX4. Agora: `command_pick` fecha
  menu/modal em **QUALQUER** exceção (`_dismiss_modal`, melhor esforço, nunca levanta) e
  `_open_set_player_menu` **verifica estado sujo ANTES do 1º clique** (modal residual → Escape
  até limpar; não limpou → abort barulhento, nunca clicar através).
- **Cobertura do handler de crash:** exceção crua num keeper → **abort padrão do TIME**
  (screenshot `abort_slot{N}.png` + evento `falha_do_time`) e a campanha segue; crua fora do
  loop → **abort padrão da CAMPANHA** (`abort_campanha` no relatório + screenshot); falha do
  `open_board` → mensagem limpa via sys.exit. `settle_pendentes` idem (cru = falha DO KEEPER,
  resto do time preservado). O time entra no relatório ANTES de processar — falha não o apaga.
  Exit code: fatal → 1.
- **Réplica conferida (pergunta obrigatória da diagnose):** a lógica de parsing/contagem de
  candidatos vive SÓ em `core.py` — `board.py` é o único consumidor e os testes usam as funções
  reais (zero reimplementação em validate/helpers).
- **Testes 87 → 104** (fixture LITERAL do abort: 4 linhas → exatamente 1 candidato QB real;
  homônimos reais de mesmo nome+posição seguem dando 2; sigla vazia conta com o nome certo;
  textos ausentes não degradam para posição-só; + guardas estáticas: command_pick limpa em todo
  abort, estado sujo detectado pré-clique, eleição por nome, populate sem traceback cru, settle
  não derruba o time). Suítes verdes.

**FIX10 (MAN-OFF26-24-FIX10, 12/08): as DUAS caras do teto — o clamp silencioso do input,
detectado por read-back ANTES do SET PLAYER; conferência que aponta os picks; caso Travis
Hunter diagnosticado (two-way).** Run `populate_20260812T142940Z`: **12/12 times processados**,
147 designados + 74 já assentados; FIX9 validado em produção (Malik Willis designado entre 4
linhas; o abort do slot 11 não contaminou o slot 12 — higiene provada). Dois defeitos restantes:

- **Teto silencioso (slot 12, AlexTheDawg, sheet $203 > budget $200).** O Sleeper **CLAMPA o
  input de preço ao max bid sem aviso**: o script digitou $6/$4/$3/$2 e o board gravou
  $5/$1/$1/$1 ($196 no total) — detectado só na conferência de totais, tarde e sem apontar
  quais. Preço errado no board é divergência de severidade ALTA na doutrina OFF26-4 — pior que
  ausência, porque parece certo. **Modelo verificado ao dólar** contra os 4 clamps e o total:
  `max_bid = budget − gasto − $1 × (vagas vazias restantes do board de 22)` (`core.max_bid`;
  budget/slots derivados do próprio draft via `draft_budget_slots`, fallback $200/22).
- **Fix: read-back do input** (`parse_price_value` + `price_readback_decision`, puros) — após
  digitar, o valor EFETIVO é lido de volta (a **verdade operacional**; o max_bid do modelo é
  anotação de motivo no relatório): clampou → **SET PLAYER NÃO acionado**, modal fechado,
  keeper vira `bloqueado_teto` com os números (`clamp_do_input`: preco_sheet × preco_efetivo ×
  max_bid_modelo); read-back ilegível/maior → abort barulhento. ⛔ **A sheet é canônica — o
  script nunca grava preço diferente dela.** A recusa síncrona (§B.3.2) segue coberta, logada
  como `recusa_sincrona` — mesma classe, sem semântica paralela.
- **Grão do teto corrigido: pula O KEEPER, não o time** ($1 sempre cabe na reserva — o resto do
  time é alcançável). `bloqueados_teto` contado por keeper no resumo; os pulados saem da
  expectativa da conferência (campo `bloqueados_excluidos`).
- **Conferência aponta os picks** (`core.conference_report`, substitui a soma inline do CLI):
  divergente vira **nome + esperado + gravado** no relatório E no stdout; faltante nomeado.
- **Telemetria da run (tarefa 7):** 147 assentamentos, **todos `apos_reload: false`**, lag
  8–121s decrescendo linearmente dentro de cada time — **perfil de fila contínua (lag puro)**;
  evidência contra a hipótese do cache por visita (nenhum reload foi necessário).
- **Caso Travis Hunter (parecer read-only, slot 11):** o **único two-way entre os 237 keepers
  da sheet** — API viva e cache F13 concordam: `position: "WR"`, `fantasy_positions:
  ["DB","WR"]` (DB PRIMEIRO no array), Active/JAX. O modal devolveu 0 linhas (cross-check
  triplo run→API→board confirmou ausência real; os 6 comandados anteriores do mesmo time
  assentaram, lag 8–38s). A API prova a **classificação**, não o **mecanismo do pool da sala**
  → ⛔ sem tratamento cego: **pendência nomeada OFF26-24-HUNTER** com micro-probe manual (ver
  abaixo). Enquanto não tratado, a campanha volta a parar o time do achane nele (11 keepers
  depois dele ficam sem tentar).
- **Réplica conferida (pergunta obrigatória):** leitura/validação de preço só existe em
  `_set_price_and_confirm` (o read-back nasceu lá); interpretação de busca só em
  `_pick_search_result` → núcleo; a comparação sheet×board tinha DUAS implementações
  (`match_picks_to_sheet` no validate + soma inline do CLI) → a do CLI virou
  `conference_report` no core, e guarda estática recusa `def _team_conference` de volta.
- **Testes 104 → 121** (fixture aritmética REAL do AlexTheDawg: 4 clamps nos keepers certos e
  total $196; com detecção → 16 designados a preço de sheet + 2 bloqueados (Keenan $6, Kaleb
  $3) e ZERO preço errado no board; read-back decision; conference_report nomeando divergentes/
  faltantes/excluídos; bloqueados por keeper no resumo; guardas estáticas: read-back antes do
  confirm.click, teto pula o keeper, conferência exclui bloqueados). Suítes verdes.

**Pendência OFF26-24-HUNTER — ✅ FECHADA 12/08 pelo micro-probe do owner (screenshots) + FIX11.**
Resultado do probe: o Hunter **ESTÁ no pool da sala** — aparece na busca por "travis hunter" (1
linha) e por "hunter" (múltiplas, ele entre elas), **rank 167, tabs All E WR, "+" habilitado** —
designável manualmente; a classe `fora_do_pool_da_sala` **não se aplica**. O rótulo de posição
da linha é **"DB,WR"** (multi-posição, espelho de `fantasy_positions` da API). Mecanismo real do
abort: a busca devolveu a linha e a **eleição a descartou** — exigia posição EXATAMENTE igual à
da sheet ("WR" ≠ "DB,WR") → 0 candidatos → o caminho de lista-vazia cruzou a API (sem pick) e
abortou como "busca vazia sem rastro", **mascarando que o candidato existia**. Tratamento: FIX11
(abaixo).

**FIX11 (MAN-OFF26-24-FIX11, 12/08): matching de posição por PERTENCIMENTO — rótulo
multi-posição "DB,WR" casa a posição da sheet.** Fix inteiro no núcleo puro, board/CLI intocados:

- **`position_matches` (novo):** a posição da sheet casa se for **membro do conjunto** do rótulo
  da linha (separadores `,` e `/`), com igualdade cobrindo o caso comum ANTES do split (preserva
  "D/ST" como rótulo único). **Pertencimento não é afrouxamento:** "QB" segue não casando
  "DB,WR". `select_candidate_rows` (FIX5) passou a usar — fonte única do critério.
- **Parse (família FIX5) preservado e estendido:** token compound é reconhecido como rótulo de
  posição se 2+ partes e ao menos UMA no vocabulário ("DB" não precisa estar), e devolvido
  **ÍNTEGRO** ("DB,WR"), nunca quebrado em posição+sigla; a sigla (JAX) segue saindo ao lado.
- ⛔ **Critério do anti-homônimo intacto:** nome como sequência de tokens (FIX9) + posição da
  sheet pertencente à linha; 0 ou 2+ candidatos reais seguem abortando (dois "Travis Hunter"
  com rótulos contendo WR → 2 → abort, testado).
- **Réplica conferida (pergunta obrigatória):** a comparação de posição existia num único lugar
  (`core.select_candidate_rows`, o `pos == want` da linha 270) — `keeper_audit.py` só carrega
  posição como display (identidade por sid), o validate casa por sid, o CLI repassa, os testes
  usam as funções reais. O fix criou `position_matches` como fonte única.
- **Testes 121 → 134** (fixture literal do probe: "Travis Hunter"/"DB,WR"/JAX + sheet WR → 1
  candidato; sheet QB → 0; busca "hunter" multi-linha → só ele; homônimos verdadeiros → 2;
  parse do rótulo íntegro com sigla/injury; compound sem membro do vocabulário não vira rótulo;
  FIX5/FIX9 sem alteração de expectativa). Suítes verdes.

#### GO — critério de 19/08 CUMPRIDO (MAN-OFF26-24-GO, 12/08/2026): script promovido a PLANO A

**O ciclo limpo oficial rodou em 12/08 e cumpriu o critério integralmente, 7 dias antes do
prazo.** Arco do dia: campanha noturna interrompida por suspensão da máquina → diagnose via
validate (74 picks íntegros — a interrupção não corrompeu nada) → **FIX9 → FIX10 → FIX11**,
cada um nascido de falha REAL de campanha (commits `82f31bb` · `01c8e0b` · `c06b0c5`) → RESET →
**campanha oficial** (`populate_20260812T185453Z`) → auditoria OFF26-4 → alocação de owners →
RESET final.

- **Campanha oficial: 12/12 times processados, 235 designados + 2 `bloqueado_teto`, 0 falhas,
  zero intervenção manual.** Os 2 bloqueados são exatamente os declarados do AlexTheDawg
  (Keenan Allen $6 e Kaleb Johnson $3; sheet $203 > budget $200) — e o grão por keeper do FIX10
  fez o **Croskey-Merritt entrar a $4 DE SHEET** (pular o Keenan liberou teto, como o modelo
  previa). **Travis Hunter designado** (FIX11 em produção).
- **Auditoria OFF26-4 (o juiz independente): 2 divergências — exatamente os 2 bloqueados
  declarados; ZERO salário divergente; 12/12 populados**; banner de conferência antecipada
  correto (sheet provisória — OFF26-22).
- **RESET final exercido** (rollback provado, não presumido): validate pós-reset com **0 picks
  vivos, 237 keepers na sheet e draft_id NOVO derivado** — o **3º da sessão**, sem persistência
  em lugar nenhum (a doutrina D1 do OFF26-4 provada três vezes no mesmo dia).
- **Descoberta operacional — ALOCAÇÃO DE OWNERS (owner, 12/08):** feita em **Draft Settings →
  DRAFT ORDER** da liga fantasma (12 owners nos slots 1-12: MellowBR, rafadgil, TropadoJarra,
  icarocosta1, rafaelferreirap, fernandoxmf, murilofborges, LeoFBorges1, fertorquato,
  michelzela, gabrieldiinis, freddupont — conferida na tela E no validate). Efeitos
  verificados empiricamente: (a) o mapa slot↔owner do script passou a derivar de
  **`draft_order`** (a fonte (a) da cadeia FIX3, autoritativa) em vez de
  `slot_to_roster_id×rosters`; (b) a alocação **SOBREVIVE ao RESET DRAFT** — é configuração
  PERMANENTE da liga, não passo anual; (c) a tela contém **RANDOMIZE** (⛔ embaralharia os
  owners — sob board populado corromperia todas as colunas) e **RESET BUDGETS** — **ambos
  entram na lista de ações proibidas junto do START DRAFT** (registrados no runbook; a tela
  não é aberta pelo script — proibição HUMANA).
- **Telemetria consolidada (tarefa 7): 382 assentamentos em duas campanhas, ZERO reload,
  perfil de fila contínua (lag puro)** — a hipótese do cache por visita fica desfavorecida; a
  espera de 22/08 confia na reconciliação assíncrona do FIX8 como está.
- **Planos invertidos (decisão do owner):** `tools/phantom_board/` = **PLANO A** da população
  real de 22/08 — ordem no README: **conferir alocação → `populate --all` → auditoria OFF26-4
  → não tocar RANDOMIZE/RESET BUDGETS/START DRAFT**; `runbook_cowork_liga_fantasma.md` =
  **plano B/contingência** (cabeçalho atualizado com rebaixamento + conferência de alocação +
  proibições).

#### F1 — diagnose read-only (10/08/2026)

##### Q1 — Arquitetura: Playwright (Python) headed, na máquina do owner, perfil dedicado logado

**Recomendação: Python + Playwright**, rodando **headed** no PowerShell do owner. Racional:
- **Playwright > Selenium** para esta UI: auto-wait embutido (o board reescala e anima — a
  espera explícita do Selenium seria o grosso do código), seletores por role/texto de primeira
  classe e `trace viewer` para depurar falha do ensaio sem re-rodar.
- **Headed, não headless:** quem executa é o owner — ver a run acontecer é parte do modo de
  falha (parar barulhento + operador presente); e UI logada do Sleeper em headless é convite a
  detecção/comportamento divergente sem ganho nenhum (a run é 1× por ciclo, não um batch).
- **Login: perfil PERSISTENTE dedicado** (`launch_persistent_context(user_data_dir=<pasta
  própria>)`): o owner loga manualmente UMA vez nessa janela; a sessão persiste no perfil;
  **zero credencial no script, zero 2FA automatizado**. ⛔ Não usar o perfil principal do Chrome
  (Playwright não dirige um Chrome já aberto, e misturar perfis é fonte de sessão derrubada).

##### Q2 — Insumos do Manager: a sheet é legível, mas o payload JSON NÃO tem sid nem owner_id

- **`GET /api/cuts/keeper_sheet`** (`@admin_required`, `routes/cuts.py:513-516`) devolve por
  time: `team_id, team_name, fa_budget, num_keepers, num_ir` e `keepers[{id, name, position,
  salary, is_on_ir}]` + `stage`/`sync_timestamp`/`late_drop`. ⚠️ **Sem `sleeper_player_id` no
  keeper e sem `sleeper_owner_id` no time** — decisão **D3** registrada no próprio
  `keeper_audit.build_sheet` (`keeper_audit.py:488-495`): o enriquecimento é feito por
  **re-query**, não no payload da sheet.
- **A ponte owner↔coluna existe** (`Team.sleeper_owner_id`, M12 — `models.py:91`) e o
  `build_sheet` da auditoria já entrega **exatamente o pacote que o script precisa** (keepers
  com sid + `sleeper_owner_id` por time). **Parecer para a F2:** expor o `build_sheet` ao script
  (endpoint admin fino OU dump local) em vez de re-derivar — ⛔ **nenhuma segunda definição de
  "quem é keeper"** (a guarda do OFF26-11 vale aqui).
- **O que o script deriva sozinho:** o **`draft_id`** — redescoberto a cada uso pela **API
  PÚBLICA documentada da liga** (o objeto da liga o carrega; mesmo caminho D1 do OFF26-4, 1
  request read-only). ⛔ Isso NÃO é a API interna vetada — é a mesma chamada que a auditoria já
  faz em produção. E o **handle do owner na coluna** (estado com owners reais) casa com
  `Team.owner_name`/`sleeper_owner_id` do Manager.

##### Q3 — O mundo que o Code não vê: o que o runbook já fixou × o que SÓ o ensaio de 11/08 responde

**Já fixado pelo runbook OFF26-5 (2 execuções, correções contra a UI real):** `draft_id` muda a
cada RESET (URL velha trava em LOADING — redescoberta obrigatória); coluna identificada pelo
**owner** (estado real) ou pelo **menu de contexto** "Manually set a player for Team N" (estado
placeholder); fluxo célula → **Set Player** → busca → **"+" da linha, NUNCA o nome** (o nome
abre perfil e **cancela o fluxo inteiro**); **K/DEF abaixo da dobra**, revelados pela **seta ▼**
(scroll do mouse não move o board); o board **reescala após a 1ª interação** (referência
posicional quebra — mas **a vaga é atribuída POR POSIÇÃO**, então o que importa é a coluna);
**preço nasce $1 SEMPRE** (mesmo com $PROJ maior) e edita por **Ctrl+A + digitar**; K/DEF já
designados **somem do filtro**; anti-homônimo = **posição + sigla NFL** na linha do resultado
(o pool de designação só traz ofensivos elegíveis).

**O que SÓ o ensaio de 11/08 responde — a lista que vira spec (anotar TUDO):**
1. **Seletores/DOM reais** de cada elemento do fluxo: cabeçalho de coluna (onde vive o handle),
   itens do menu de contexto, campo "Find player Ctrl+U", linha de resultado (sub-elementos de
   nome/posição/sigla), o **"+"**, o preço "$ 1", o botão **SET PLAYER**, a seta **▼**, os
   filtros de posição.
2. **Atributos estáveis existem?** `data-*`/`aria-*`/testids × classes hasheadas × só texto
   visível — decide a estratégia da Q4.
3. **O board vive num iframe?** E as listas (colunas/resultados) são **virtualizadas**? (os dois
   mudam o código Playwright de cara).
4. **O que é "assentado"** depois do SET PLAYER: atualização síncrona da célula? toast?
   animação? — define o critério de espera pós-designação.
5. **Ofensivo já designado some da BUSCA** (como K/DEF somem do filtro)? — define o teste de
   idempotência/retomada.
6. **Menu de contexto no estado com owners reais:** o texto vira o nome do owner ou continua
   "Team N"? — define a âncora da verificação de coluna.
7. A **URL do board** navegável direto (`draft/<draft_id>`?) e o caminho liga → board pela UI.

##### Q4 — Robustez: texto visível como âncora, falha barulhenta, checkpoint por time

- **Seletores: texto visível primeiro** (getByRole/getByText nos rótulos de que a própria
  operação depende: "Manually set a player for", "Assign a player", "SET PLAYER"). Evidência a
  favor: entre junho e agosto a UI mudou **layout/posições** (reescala, dobra) — mas **os textos
  do fluxo sobreviveram** (as correções 🔧 do runbook são todas de posição/estado, nenhuma de
  rótulo). ⛔ **Posicional nunca** (o board reescala — documentado). Atributos só se o ensaio
  mostrar testids estáveis (classes hasheadas de SPA não contam).
- **Modo de falha: parar BARULHENTO no primeiro erro** — antes de cada ação, assert do estado
  esperado (o menu de contexto cita o time certo? a linha do resultado tem a posição+sigla
  esperadas?); qualquer mismatch → aborta com screenshot + trace. ⛔ Nunca "seguir tentando".
- **Relatório e retomada:** log JSON por designação (time, jogador, preço, timestamp); **a
  unidade verificável do runbook (o time) vira o checkpoint** — `--from-team` retoma do time N;
  ao fim de cada time, conferência local contra a sheet (contagem + soma) antes de seguir.

##### Q5 — Validação: a auditoria OFF26-4 é o verificador independente que já existe

- **Ensaio:** na fantasma, com a **sheet provisória** (dado real, zero escrita que importe — o
  board inteiro é descartável por RESET DRAFT).
- **Conferência automática em duas camadas:** (1) o próprio script, por time (contagem+soma vs
  sheet); (2) **a auditoria OFF26-4 rodada SOBRE o board populado** — ela compara o board lido
  ao vivo com a sheet, classe a classe, e **já existe** (⛔ nenhum verificador novo a escrever;
  sobre sheet provisória ela roda e desqualifica o veredito de gate — o que para o ENSAIO é
  irrelevante: o que se lê são as divergências, não o gate).
- **"Validado até 19/08" (proposta, endurecendo a do prompt):** 12/12 times populados em ensaio
  + **auditoria OFF26-4 sem NENHUMA divergência** (keeper ausente/salário/time errado zerados) +
  **zero intervenção manual** durante a run + **RESET DRAFT exercido ao final** (o rollback
  provado, não presumido). Qualquer item faltando em 19/08 → Cowork em 2026, script para 2027.

##### Q6 — Fronteiras

- **Auditoria pré-leilão: OFF26-4 segue dona** — o script a USA como verificador, não a replica.
- **Quando popular: runbook/calendário** — o script executa, não decide.
- ⛔ **Guarda de nascença:** `league_id 1389725099556372481` **hardcoded**; o script (1) resolve o
  draft SÓ a partir dessa liga e (2) confere o nome da liga na página antes do primeiro clique —
  qualquer outra coisa → recusa seca. **Nunca clicar START DRAFT** entra na lista de ações
  proibidas do código.
- **Zero escrita fora da liga fantasma**; o Manager não é tocado (o script só LÊ a sheet).

#### Plano de F2 (fases batendo em 19/08)

| Fase | Quando | Entrega | Gate |
|---|---|---|---|
| Insumo | **11/08** | Ensaio Cowork anota a lista da Q3 (seletores/DOM/iframe/virtualização/assentamento) | Sem a lista, F2a não começa |
| F2a | 12–13/08 | Esqueleto: lê a sheet (via `build_sheet` exposto), descobre o draft pela API pública, navega ao board, **guarda de league_id**, designa **1 keeper de $1** num time, RESET | 1 designação correta + rollback provado |
| F2b | 14–15/08 | Loop por time com checkpoint, preços editados (Ctrl+A), K/DEF via filtro, relatório JSON; **ensaio 12/12** + auditoria OFF26-4 zerada + RESET | O critério da Q5, primeira passagem |
| F2c | 16–19/08 | 2ª passagem limpa do ensaio ponta-a-ponta (repetibilidade) + correções | **19/08: go/no-go do owner** |

#### FIX12 (21/08/2026, MAN-OFF26-24-FIX-ANCORA) — a coluna deixou de se chamar "Team N"

**Bloqueio real, véspera do leilão de 24/08:** a corrida de população de 21/08 abortou no
**primeiro time**. O `metadata` do draft ganhou `show_team_names: "0"` entre duas leituras do
mesmo dia (sem toggle correspondente na UI — procurado em Draft/Team/League Settings) e o
Sleeper passou a exibir **nome do owner** no lugar do rótulo genérico. A guarda casava o texto
`for Team {N}`.

⭐ **A guarda acertou:** recusou designar em vez de arriscar coluna errada. A coluna **era** a
certa (slot 1 = `rafadgil`, alocação correta pelo `draft_order`); quem falhou foi o
**reconhecimento do rótulo**, não a correspondência.

**DOM real (probe read-only de 21/08, 3 slots + o mapa dos 12):** o rótulo é o **display_name
do owner**, idêntico ao que a API devolve, em 12/12 times — `'Set Player\nManually set a
player for rafadgil'` / `'Reset Nomination\nChange nominator to rafadgil'`. **Não há dois
formatos convivendo hoje**; o caminho por número é rede para uma temporada futura.

- **Âncora primária = handle do owner**, que o mapa slot↔owner (`draft_order`) **já carrega**
  — ⛔ zero chamada nova de API, mapa e derivação do `draft_id` intocados.
- **Casamento EXATO** (aparado, case-insensitive) do rótulo contra *handle do slot* **ou**
  `Team {N}` — ⛔ nunca substring: `rafadgil` não casa `rafadgil2`, em nenhuma direção.
  Ambiguidade (2+ itens nomeando a coluna esperada), rótulo ilegível (formato mudou de novo) e
  coluna errada abortam **barulhento**, cada um com detalhe próprio.
- ⛔ **Os dois itens do menu carregam o MESMO nome de owner:** o de reset (`Change nominator
  to …`) é descartado **antes** de qualquer leitura de rótulo — jamais é lido como designação.
- **Handle repetido em 2+ slots não prova coluna nenhuma** → a âncora por nome é **desligada**
  naquele time (sobra a prova por número, e o abort se ela falhar). Hoje: 12 handles distintos.
- ⚠️ **Adendo material, fora das premissas do prompt:** o **header do modal** nomeia a coluna
  do mesmo jeito — medido: `Make Manual Pick for MellowBR`. Sem estender `modal_header_check`
  com a mesma âncora dupla, o fix apenas **adiaria o bloqueio um passo** (o dialog cairia em
  `unexpected`). Estendido e medido nos três casos (handle certo → `ok`; sem handle e handle
  errado → `wrong_team`).

**Cascata (slots 2-5 com `TimeoutError` de 30s por uma causa que não era deles):** ⛔ **Escape
NÃO fecha o menu de contexto do Sleeper** — os 5 screenshots de abort mostram o **mesmo menu do
slot 1** aberto durante os slots seguintes, com o `.context-menu-underlay` interceptando cada
clique. Quem fecha é o **clique no próprio underlay**. O abort de time agora limpa a página;
a abertura do time seguinte re-confere o estado — e, se o underlay não fechar, **segue com
clique normal em vez de abortar** (falso positivo ali bloquearia os 12 times, e o Playwright
recusa clique interceptado por conta própria; ⛔ nada é clicado com `force` no caminho de
designação).

**Rótulo observado vai ao relatório em TODA designação** (evento `menu_rotulo`, com observado ×
esperados × âncora que reconheceu): mudança futura de formato vira **linha de log**, não abort
mudo.

**Ensaio real (21/08):** `designate` ponta a ponta — Eli Raridon → slot 5 (MellowBR) $1 —
**assentado e conferido na API** em 30,4s (`picks` = 1, `draft_slot` 5, `picked_by` do owner).
134→151 testes (17 novos: os dois formatos, ambíguo, ilegível, coluna errada, discriminação dos
dois itens do menu, header do modal, limpeza de estado).

**Cross-refs:** [[OFF26-5]] (o runbook Cowork — plano A e fonte da anatomia), [[OFF26-4]] (a
auditoria como verificador; D1 = o mesmo caminho de descoberta do draft), [[OFF26-11]] (⛔ nenhuma
segunda definição de keeper — a sheet/`build_sheet` é a fonte), [[OFF26-2]] (a sheet), M12 (a
ponte `sleeper_owner_id`).

---

### OFF26-19 — Jogador em IR no Ano 4 não aparece como candidato a renovação
🔲 **Pendente** — Prioridade **Baixa** — achado do [[OFF26-16]], registrado em `MAN-IR-CLEANUP` (04/08/2026)

**Mecanismo.** Em [routes/roster.py](routes/roster.py), `renewal_candidates` deriva de
`active_players` — a lista que **exclui quem está em IR**:

```python
active_players = [p for p in all_players if not p.is_on_ir]
...
"renewal_candidates": [p for p in active_players if p.is_renewal_candidate()],
```

É **herança do mesmo filtro de IR** que o [[OFF26-16]] removeu das telas de cap. Lá o filtro foi
eliminado porque falseava a folha; aqui ele sobreviveu porque **não é pergunta de folha, é de
contrato** — e por isso ficou fora daquele escopo, deliberadamente.

**Dano potencial.** Um jogador **em IR no Ano 4** não aparece no aviso *"N jogador(es) no Ano 4 —
renovar ou cortar"*. O contrato expiraria **sem decisão registrada**, e o salário seguinte sairia
errado. **Dano silencioso**, da mesma família do discriminador keeper × arremate ([[OFF26-11]]):
não há erro visível, há uma decisão que ninguém foi convidado a tomar.

**Por que o perfil de risco é justamente esse:** fim de contrato **+** lesão é exatamente o caso que
mais exige decisão de renovação — o owner precisa escolher entre renovar por 4 anos ao valor ESPN ou
cortar. É o cruzamento que o filtro esconde.

**Dano HOJE: zero — verificado.** Não há nenhum jogador no Ano 4 na liga. A distribuição inteira é:

| contract_year | jogadores |
|---|---|
| ano 1 | 50 |
| ano 2 | 198 |
| **ano 4+** | **0** |

⇒ com a liga toda em anos 1-2, o primeiro Ano 4 só pode existir depois de **dois** rollovers. **Há
folga real** — é o que sustenta a prioridade Baixa apesar de o bug tocar salário.

**Mas é atemporal:** em qualquer intertemporada futura, jogador machucado em fim de contrato some do
fluxo. O bug não caduca, só está adormecido.

**Não corrigido aqui, de propósito.** A correção toca o **fluxo de renovações** e merece **F1
própria** quando for priorizada — em particular: o `is_renewal_candidate()` deve valer para jogador
em IR (provavelmente sim), e o mesmo filtro pode existir em outras superfícies de contrato (o
[[OFF26-16]] só varreu as de folha).

**Cross-refs:** [[OFF26-16]] (removeu o filtro irmão das telas de cap e expôs este), [[IR-CLEANUP]]
(mesma sessão), [[OFF26-11]] (mesma família de dano silencioso em contrato).

---

### OFF26-20 — Contrato carregado indevidamente em 29 free agents + coluna PROJ divergente
⚠️ **DADO ✅ EM PROD (22/22) · ENUM + PROJ IMPLEMENTADOS · Bryant/censo resolvidos — resta smoke pós-deploy** — Prioridade **Alta (prazo 18/08)** — `MAN-OFF26-20-F1` (04/08) → **`-F1B`** (05/08, inverte) → **`-F1C`** (05/08, **corrige o critério: o discriminador é o CANAL, e o problema cai de 73 para 29**) → **`-VERIF`/`-CANAL`** (05/08, grupo fecha em 22, aprovação nominal do owner) → **`-FIX`** (06/08, porta canônica + ensaio + **execução em prod pelo owner: 22/22**) → **`-CLOSE`** (06/08, **enum `fa_waiver` + PROJ na fonte única + Bryant/censo fechados**)

⚠️ **A hipótese do owner foi FALSIFICADA, e o achado é maior que o rótulo.** O rótulo ambíguo não é
cicatriz de importação: são **jogadores em Ano 1 com a bifurcação de regra PENDENTE**. E, ao medir,
apareceu um segundo problema **independente e maior** — a coluna PROJ das telas de roster usa uma
função que **mais nada usa**, e que discorda do rollover em **26 dos 248 jogadores**.

#### T1 — Censo dos rótulos e sua procedência

**Procedência:** o valor vem do campo `Player.acquisition_type` (banco). O rótulo é traduzido por
`_ACQ_LABELS` — **dict único** em [routes/roster.py:343](routes/roster.py#L343), consumido em três
pontos (`roster.py:85`, `league.py:90`, `roster.py:394`). **Não há derivação em template nem
fallback do sync.** O truncamento *"Waiver / Free A…"* é **puro CSS** (`td.col-acq` com
`text-overflow: ellipsis`), com o texto completo no `title` — **não é problema de dado**.

| `acquisition_type` | rótulo exibido | total | ano 1 | ano 2 |
|---|---|---|---|---|
| `auction_draft` | Startup Auction | 96 | — | 96 |
| `free_agent` | **Free Agent** | 39 | 10 | 29 |
| `fa_waiver` | **Waiver / Free Agent** ← *o ambíguo* | 37 | **5** | 32 |
| `rookie_draft` | Rookie Draft | 31 | 31 | — |
| `fa_auction` | FA Auction | 28 | **4** | 24 |
| `waiver` | **Waiver** | 17 | — | 17 |

#### T2 — Hipótese do owner: ⛔ FALSIFICADA

A hipótese era que todo `Waiver / Free Agent` estivesse em **Ano 2+**, com a bifurcação já ocorrida
(cicatriz benigna). **Há 5 em Ano 1** — bifurcação **pendente**, a ser resolvida no rollover de
18/08:

| jogador | time | tipo | salário | ESPN (provisório) |
|---|---|---|---|---|
| Chimere Dike | mongoloides | `fa_waiver` | $1 | 1.0 |
| Jaylin Noel | Fazenda Pederasta | `fa_waiver` | $1 | 1.0 |
| Malik Willis | Tropa do Bicampeonato | `fa_waiver` | $1 | 1.0 |
| Oronde Gadsden | 🕯️🕯️ achane 🕯️🕯️ | `fa_waiver` | $1 | 1.0 |
| Tyler Shough | Trust The Process | `fa_waiver` | $1 | 1.0 |

*(+ 4 `fa_auction` em Ano 1: Brenton Strange $4, Harold Fannin $1, Isaiah Bond $4, Tyler Loop $1.)*

**Sobre a correlação com a importação de histórico:** não é o eixo que explica o rótulo. Os seis
tipos convivem em Ano 1 **e** em Ano 2, e `fa_waiver` é simplesmente o enum que o pipeline grava —
não um resíduo de reconstrução malsucedida.

#### T3 — Onde a bifurcação vive, e o buraco

A bifurcação é **uma linha**, e aparece em três funções ([salary_engine.py](salary_engine.py)):

```python
_WAIVER_TYPES = {"waiver", "free_agent", "fa"}
...
if acq in _WAIVER_TYPES and next_yr == 2:
    new_sal = waiver_year2_salary(espn)      # floor(0.80 × ESPN)
else:
    new_sal = valorization_rule(prev, espn)  # max(prev, floor(0.5 × ESPN))
```

⛔ **`fa_waiver` e `fa_auction` NÃO estão em `_WAIVER_TYPES`.** Os **37** `fa_waiver` — cujo rótulo
literalmente diz *"Waiver / Free Agent"* — **nunca recebem a regra de waiver**; caem sempre na
valorização. O conjunto ainda carrega `"fa"`, que **não existe no banco** (enum morto).

**O que o rollover de 18/08 fará com os 5 de Ano 1:** `next_yr = 2`, `fa_waiver ∉ _WAIVER_TYPES` ⇒
**valorização**, `max($1, floor(0.5 × ESPN))` — em vez de `floor(0.80 × ESPN)`, que é o que o
regulamento **6.6** manda para aquisição em waiver/FA no 2º ano.

✅ **Dano HOJE: zero — por coincidência, não por desenho.** Os 5 têm `espn_ref_value = 1.0`
(tabela **provisória**): as duas regras dão **$1**. ⚠️ **Mas a tabela ESPN definitiva entra em 18/08
— o mesmo dia do rollover.** Com valor real, as regras divergem rápido:

| ESPN ajustado | regra correta (0,8×) | o que o código fará (valorização) | erro |
|---|---|---|---|
| $5 | $4 | $2 | −$2 |
| $10 | $8 | $5 | −$3 |
| $20 | $16 | $10 | −$6 |

⇒ **é um item de prazo**: a decisão precisa ser tomada **antes** de 18/08, e o erro seria **selado**
na keeper sheet de 20/08.

**Pergunta de regra para o owner (não de implementação):** `fa_auction` deve entrar no conjunto? A
**7.1.1** diz que a aquisição em waiver é por *"Waiver Auction"*, o que sugere que sim; mas os 4 de
Ano 1 têm salários de $4/$1 (parecem lances), enquanto a **6.6** manda que o ano 1 de waiver/FA seja
*"sem valor"* ($1). **As duas leituras são defensáveis — é decisão de liga.**

#### T4 — O caso Watson: os $4 vêm de uma reconstrução, e o rollover fará $3

`Christian Watson` — GB, `free_agent`, **ano 2**, salário **$1**, `espn_ref_value` **6.0**.

A tela de roster mostra **PROJ 2026 = $4** porque `Player.projected_next_salary()`
([models.py:176](models.py#L176)) chama `compute_salary_for_year`, que **reconstrói o contrato do
zero** e **descarta o salário armazenado**:

1. `year1_salary('free_agent', …)` → `free_agent ∈ _WAIVER_TYPES` → **$1** (ignora o `$1` real, mas coincide)
2. ano 2 → `floor(0.80 × 6)` = `floor(4.8)` = **$4** ← *o palpite do owner estava certo*
3. ano 3 → `valorization_rule(4, 6)` = `max(4, 3)` = **$4**

**Mas o rollover não usa essa função.** [offseason.py:681](routes/offseason.py#L681) chama
`apply_season_rollover`, que parte do **salário armazenado**: `next_yr = 3` (≠ 2, então **sem** regra
de waiver) → `valorization_rule($1, 6)` = `max(1, floor(3.0))` = **$3**.

⇒ **A coluna PROJ mostra $4; o rollover escreverá $3.**

**Resposta direta à pergunta do prompt** (*"há jogadores em ano 2+ sendo tratados como aquisição
nova?"*): **na tela, sim — em todos**; `compute_salary_for_year` trata todo jogador como se estivesse
sendo readquirido. **No rollover, não** — ele respeita o contrato armazenado. ✅ **O dano está
confinado ao display; o que será escrito em 18/08 não é afetado por esta função.**

#### T5 — Réplica: SIM, três definições de "próximo salário"

| # | função | consumidores | veredito |
|---|---|---|---|
| 1 | `compute_salary_for_year` (reconstrói do ano 1) via `Player.projected_next_salary()` | **só** [_macros.html:73](templates/_macros.html#L73) — a coluna **PROJ** de **`/` e `/team/<id>`** | ⛔ **diverge** |
| 2 | `salary_engine.project_next_salary` (usa salário armazenado) | Cap Projector, porta `/budget`, `to_dict()` | ✅ |
| 3 | `salary_engine.apply_season_rollover` (mesma lógica da 2 + texto da regra) | preview do admin e **o rollover real de 18/08** | ✅ |

**(2) e (3) concordam; a (1) discorda em 26 de 248 jogadores, e é a que aparece na tela mais vista.**
Soma das diferenças: **+$62**, sempre **superestimando**.

**Os maiores desvios não são de waiver/FA — são de ROOKIE**, e o prompt não os previa:

| jogador | tipo | salário | PROJ na tela | rollover fará | erro |
|---|---|---|---|---|---|
| Omarion Hampton | `rookie_draft` | $26 | **$44** | **$26** | **+$18** |
| Tetairoa McMillan | `rookie_draft` | $8 | $30 | $15 | +$15 |
| Emeka Egbuka | `rookie_draft` | $2 | $26 | $13 | +$13 |
| Cam Skattebo | `rookie_draft` | $2 | $25 | $12 | +$13 |
| Quinshon Judkins | `rookie_draft` | $2 | $24 | $12 | +$12 |

**Mecanismo:** para rookie, `year1_salary` devolve `floor(ESPN)` — então a função **recalcula o ano
1 com o ESPN de HOJE**, descartando o salário real do draft. Um rookie comprado a $26 com ESPN que
subiu para $44 aparece projetado a $44. **Isso viola diretamente o princípio "o DB é autoridade
sobre salários e anos de contrato"** do `CLAUDE.md`.

**Por que importa agora:** é a coluna que cada owner olha para decidir **o que cortar em 20/08**,
e ela **superestima** o custo futuro de manter — em até **$18** num único jogador.

#### Refutação de premissas (MAN-METH-REG)

**(a) Premissas deste prompt contraditas pelo observado:**
1. ⛔ **"O rótulo ambíguo vem de jogadores de anos anteriores; é cicatriz, não bug."** **Falsificada
   por 5 casos em Ano 1** — a bifurcação está **pendente**, não passada. E o problema real não é o
   rótulo (que é um dict correto, truncado por CSS): é o **enum `fa_waiver` não existir para o
   motor de salário**.
2. ⛔ **"Se a regra de FA nova for aplicada em vez da renovação, há jogadores em ano 2+ sendo
   tratados como aquisição nova."** A inferência está certa, mas **no lugar errado**: quem trata
   todo mundo como aquisição nova é a **coluna PROJ**, não o rollover. O rollover está correto.
3. ⚠️ **"A distinção Waiver × FA tem regras salariais diferentes."** No **regulamento**, 6.6 trata
   **waiver e FA juntos** (mesma regra: ano 1 sem valor, ano 2 = 0,8 × ESPN). **No código**, `waiver`
   e `free_agent` estão **no mesmo conjunto** e recebem tratamento idêntico. A distinção que existe
   de fato é **outra**: `fa_waiver`/`fa_auction` **fora** do conjunto × os demais dentro.

**(b) Comportamentos presentes que o prompt não previu:**
1. **Três** funções de "próximo salário", com a da tela divergindo das outras duas em **26/248**.
2. Os maiores erros são de **rookie** (**+$18** em Hampton), não de waiver/FA.
3. `"fa"` em `_WAIVER_TYPES` é **enum morto** — não existe no banco.
4. O truncamento é **CSS**, não dado.
5. **85 jogadores com `contract_start_season = 2025` e `contract_year = 2`**, com
   `current_season = 2025` — aparente inconsistência (contrato que começa no ano corrente deveria
   estar em ano 1). ⚠️ **Observação, não veredito:** o campo é escrito em pontos distintos
   (`record_acquisition`, `import_csv`, renovação) e a diagnose **não** apurou qual é a semântica
   pretendida. Merece verificação própria antes de 18/08, já que `contract_year` alimenta a
   bifurcação.

#### O que esta diagnose NÃO faz

Não corrige rótulo, salário, enum nem função; não altera `salary_engine`, schema ou o caminho
canônico. Se o owner decidir corrigir salário, o caminho é `correct_player_salary` — **nunca patch
direto**.

**Decisões do owner, em ordem de prazo:**
1. **Antes de 18/08:** `fa_waiver` entra em `_WAIVER_TYPES`? (e `fa_auction`?) — **regra de liga**.
   Hoje o dano é zero só porque a ESPN provisória é 1.0.
2. **Antes de 20/08:** a coluna PROJ passa a usar a fonte (2)/(3)? É correção de **display**, não
   toca o rollover — mas é o número que guia os cortes.
3. **Verificação:** a inconsistência `contract_start_season` × `contract_year` nos 85.

**Cross-refs:** [[OFF26-19]] (mesma família — filtro/regra de contrato que não acompanha o caso),
[[WV1]] (salário de aquisição via waiver sem drop tratado como FA — vizinho direto do `fa_waiver`),
[[F10]] (a invariante de fonte única, violada aqui pela 3ª definição), [[OFF26-11]] (dano silencioso
em contrato).

---

#### F1B (MAN-OFF26-20-F1B, 05/08/2026) — a arbitragem pelo regulamento INVERTE a conclusão

⚠️ **A conclusão da F1 — *"o rollover está certo e a tela está errada"* — estava PARCIALMENTE
ERRADA, e o owner tinha razão ao recusá-la.** Ela foi inferida da arquitetura (uma função respeita o
banco, a outra não), não medida contra o regulamento. Ao aplicar a régua definitiva, caso a caso,
apareceu **exatamente o cenário que o prompt anterior antecipou**: para uma coorte grande **o banco
está errado**, a função que o respeita **propaga o erro com convicção**, e a que reconstrói
**acerta**.

**O achado central é maior que tudo que a F1 reportou:** **73 jogadores** vão receber a **regra
errada** no rollover de 18/08 — não 5.

##### T1 — Regulamento à mão, caso a caso

Árbitro implementado **sem chamar o `salary_engine`**: 6.2/6.3 (valorização), 6.6 (waiver/FA ano 2),
6.9 (renovação), 6.10 (floor, mín $1). ⚠️ Todos os números usam **ESPN provisória** — o veredito é
sobre a **regra aplicada**, não sobre o valor final, que só se fecha em 18/08.

**Grupo B — os 21 rookies (dado consistente: `start=2025`, `ano=1`).**

> **Omarion Hampton** — `rookie_draft`, salário $26 (ano 1/2025), ESPN 2026 = 44.
> Em 2026 é **ano 2**. Rookie **não** é aquisição de waiver/FA ⇒ a 6.6 **não se aplica**; vale a
> **6.2/6.3**: `MAX(salário anterior, 50% do ESPN)` = `max(26, floor(0,5 × 44) = 22)` = **$26**.
> **Rollover $26 ✅ · Tela $44 ❌** — a tela descarta o contrato e recalcula o ano 1 como
> `floor(ESPN de hoje)`, violando a 6.1 (o ano 1 é *"o valor utilizado no Auction"*, não o ESPN
> corrente). Idêntico para **McMillan** ($15 ✅ × $30), **Egbuka** ($13 ✅ × $26).

⚠️ **E a tela erra nos DOIS sentidos** — a F1 disse "sempre para cima", o que é **falso**:

> **Ashton Jeanty** — `rookie_draft`, $57, ESPN 45. 6.2/6.3: `max(57, 22)` = **$57**.
> **Rollover $57 ✅ · Tela $45 ❌ — subestima em $12.** Idem **TreVeyon Henderson** ($21 ✅ × $10,
> −$11). **9 dos 26 subestimam.** É a direção perigosa: leva a manter um contrato que não cabe.

**Grupo A — os 5 divergentes que também estão entre os 85** (todos `free_agent`):

> **Christian Watson** — o histórico do Sleeper (eventos com `sleeper_event_ref`, i.e. transações
> reais) é: `2024 auction_draft` → `2025 rollover` → **`2025 drop`** → **`2025 free_agent`**.
> Ou seja: **foi dropado e readquirido como free agent em 2025**.
> Pela **6.1** (*"o primeiro ano é o ano da aquisição no draft ou nos waivers"*) o contrato
> **recomeçou em 2025 como ano 1**, salário $1 — que é *"sem valor"*, exatamente como manda a
> **6.6**. Logo, em **2026 ele está no ANO 2**, e a 6.6 manda **80% do ESPN**:
> `floor(0,8 × 6)` = **$4**.
> ⇒ **Tela $4 ✅ · Rollover $3 ❌.** O `contract_year = 2` armazenado está **errado**: deveria ser 1.
> Idem **Pierce** ($5 ✅ × $3), **Parker Washington** ($4 ✅ × $3), **Stafford** ($3 ✅ × $2),
> **Michael Wilson** ($2 ✅ × $1).

**Veredito agregado — a resposta a "qual função corrigir":**

| população | quem acerta | o que corrigir |
|---|---|---|
| 21 rookies + demais com dado consistente | **rollover** | **a tela** |
| **73 readquiridos em 2025** (inclui os 5 acima) | **a tela**, por acidente | **o DADO** (`contract_year`) — e a regra que o motor escolhe |
| 5 `fa_waiver` em ano 1 | ambos, **hoje** | `_WAIVER_TYPES` (latente até a ESPN definitiva) |

⇒ **Corrigir as três coisas: a tela, o dado e o enum.** Nenhuma das duas funções é "a certa".

##### T2 — Censo semântico: o vocabulário de EVENTO vazou para o campo de AQUISIÇÃO

| tipo | n | de onde vem | regra que o código aplica | regra devida | diverge? |
|---|---|---|---|---|---|
| `auction_draft` | 96 | CSV (`_norm_acq`) — **0 tocados pelo F8** | ano 1 = lance; depois 6.2/6.3 | 6.1 + 6.2/6.3 | não |
| `rookie_draft` | 31 | CSV — **0 tocados pelo F8** | ano 1 = `floor(ESPN×1,2)`; depois 6.2/6.3 | 8.2.7 + 6.2/6.3 | não |
| `waiver` | 17 | CSV — **0 tocados pelo F8** | ∈ `_WAIVER_TYPES` ⇒ 6.6 | 6.6 (ou **6.8** se readquirido pelo próprio owner) | **6.8 não é implementável** — falta o dado |
| `free_agent` | 39 | **F8 — 39/39** | ∈ `_WAIVER_TYPES` ⇒ 6.6 | 6.6 | não |
| **`fa_waiver`** | 37 | **F8 — 37/37** | ⛔ **fora** de `_WAIVER_TYPES` ⇒ valorização | 6.6 | **SIM** |
| **`fa_auction`** | 28 | **F8 — 28/28** | ⛔ **fora** ⇒ valorização | 6.6/7.1.1 (a decidir) | **provável** |

⛔ **RESPOSTA À PERGUNTA CENTRAL: é ACIDENTE, não decisão.** O mecanismo está em
[sync_sleeper.py:1217-1218](sync_sleeper.py#L1217-L1218), no rebuild canônico do F8:

```python
if ev["season"] >= 2025:
    new_acq = ev["event_type"]     # ← vocabulário de EVENTO gravado no campo de AQUISIÇÃO
```

`_norm_acq` ([import_csv.py:30](import_csv.py#L30)) **nunca produz** `fa_waiver` nem `fa_auction` —
seu contradomínio é `{auction_draft, waiver, free_agent, rookie_draft, unknown}`, e `_WAIVER_TYPES`
foi escrito contra **esse** vocabulário. O F8 introduziu um **segundo vocabulário** (o de
`PlayerHistory.event_type`) no mesmo campo, e **os dois nunca foram reconciliados**.

**Prova empírica** (`F8PlayerBackup`, 127 linhas): **100%** dos `fa_waiver`, `fa_auction` e
`free_agent` foram escritos pelo F8; **0%** dos `auction_draft`, `rookie_draft` e `waiver`. As
transições incluem `rookie_draft → fa_waiver` (7) e `auction_draft → fa_auction` (25).

**A ironia registrada:** o comentário nas linhas 1215-1216 diz *"Only update acquisition_type if
last event is >= 2025 (protege year-1 rules do salary_engine para contratos vigentes)"* — o autor
**sabia** que o campo alimenta regra salarial e pôs um guard **de season**. O buraco é de
**vocabulário**, e está justamente no ramo que o guard considerou seguro.

##### T3 — Os 85: semântica apurada, e ela INVERTE a leitura anterior

**Os dois campos têm escritores e semânticas diferentes:**

- `contract_year` — vem do **CSV do owner** ([import_csv.py:103](import_csv.py#L103),
  `contract_year_2025`), sob o guard `csv_bootstrap_done`.
- `contract_start_season` — **derivado** (`CURRENT_SEASON − cyr + 1`,
  [import_csv.py:105](import_csv.py#L105)) sob o guard **independente** `f8_rebuilt`; e, após o F8,
  **sobrescrito** por `ev["season"]` = **a season do último evento real**
  ([sync_sleeper.py:1232](sync_sleeper.py#L1232)).

Não é "erro de importação" nem "convenção legítima": é **colisão semântica entre dois escritores com
guards independentes**. E a apuração mostra qual dos dois está certo:

✅ **Os 85 têm, TODOS, `drop` real E reaquisição real de 2025** no chain do Sleeper (eventos com
`sleeper_event_ref`). Não é artefato: são transações da API.

| evento de reaquisição (2025) | n | mesmo time | time diferente |
|---|---|---|---|
| `fa_waiver` | 32 | 4 | 28 |
| `free_agent` | 29 | 7 | 22 |
| `fa_auction` | 24 | 1 | 23 |

⇒ **`contract_start_season = 2025` está CERTO; `contract_year = 2` está ERRADO** para esses
jogadores. Pela **6.1**, a aquisição de 2025 abre contrato novo — **ano 1 em 2025, ano 2 em 2026**.

**A 6.8 é a única defesa possível do `contract_year = 2`** — mas ela exige *"adquiridos … **pelo
próprio owner**"*, e **73 dos 85 foram readquiridos por um time DIFERENTE**. Para esses 73 a 6.8
**não pode** ser invocada: o contrato novo é inequívoco.

⚠️ **Isso corrige o que a diagnose F1B preliminar (relatada ao owner antes deste prompt) havia dito**
— que `contract_year` seria o campo autoritativo. Com o histórico de eventos em mãos, é o contrário.

**Exposição no rollover de 18/08** — os 73 serão tratados como **ano 3** (valorização) quando são
**ano 2** (6.6, `0,8 × ESPN`):

| ESPN 2026 | correto (0,8×E) | rollover fará | erro |
|---|---|---|---|
| $1 (hoje) | $73 | $226 | **+$153 a mais** |
| $5 | $292 | $278 | −$14 |
| $10 | $584 | $453 | **−$131 a menos** |
| $20 | $1.168 | $775 | **−$393 a menos** |

**O erro troca de sinal com o nível do ESPN** — hoje o rollover *sobrecobra* $79 no agregado
(ESPN quase toda 1.0); com valores reais passa a *subcobrar*. Em qualquer cenário, **a regra
aplicada está errada**, e o resultado entra **selado** na keeper sheet de 20/08.

**Cruzamento com os 26:** **5 dos 26 estão entre os 85** (Watson, Pierce, Stafford, Wilson, Parker
Washington) — e **sim, a divergência deles se explica por aí**. Os outros **21 não estão**: são
rookies com dado consistente, onde a tela erra sozinha. **Os outros 80 dos 85 não aparecem entre os
26 porque as duas funções concordam — e ambas erram**, mascaradas pela ESPN de 1.0. Era exatamente o
ponto do owner: *concordância prova consistência, não correção*.

⚠️ **Caveat de método:** o corte "mesmo time × time diferente" usa `PlayerHistory.team_name`, que o
[[S4]] registra como **chave instável**. Os 73 são um piso confiável para o argumento (a maioria
larga), mas a contagem exata merece conferência por `roster_id` antes de qualquer correção.

##### T4 — Alcance da função da tela

| função | consumidores |
|---|---|
| `Player.projected_next_salary()` → `compute_salary_for_year` **(a que reconstrói)** | **um único**: [_macros.html:73](templates/_macros.html#L73), a coluna PROJ — que serve **`/` e `/team/<id>`** |
| `salary_engine.project_next_salary` | **Cap Projector** ([salary.py:87](routes/salary.py#L87)), porta canônica `/budget` ([salary.py:150](routes/salary.py#L150), modo `projected:true`), `Player.to_dict()` |
| `apply_season_rollover` | preview do admin + **o rollover real** ([offseason.py:681](routes/offseason.py#L681)) |

**O Cap Projector usa a conta do backend** — a mesma do rollover. ⇒ **Cap Projector e coluna PROJ
mostram números diferentes para o mesmo jogador**, e nenhuma tela avisa disso.

##### Refutação de premissas (MAN-METH-REG)

**(a) Contraditas pelo observado:**
1. ⛔ **"a tela diverge sempre para cima, +$62"** (premissa do prompt, herdada da F1). **Falso:**
   **9 dos 26 subestimam**, até **−$12** (Jeanty). O +$62 é **saldo líquido**, não direção.
2. ⛔ **"o problema pode ser só de classificação de tipo, não de contrato errado"** (informação do
   owner sobre os waivers validados). **Parcialmente falso:** há **as duas coisas**. E note que os
   **17 `waiver`** — o grupo que o owner validou — são **exatamente os que o F8 não tocou**; a
   validação não alcança os 37 `fa_waiver`, que **nasceram do F8**.
3. ⚠️ **"rookie entra a `floor(ESPN × 1,2)` conforme rodada"** (DADOS do prompt). O regulamento
   **8.2.7** manda ESPN × 1,2 **sem** modulação por rodada — **não há regra por rodada no texto**.
4. ⚠️ **"o regulamento trata waiver e FA juntos"** (afirmação da própria F1). A **6.6** trata; mas a
   **6.8** os separa: dropado readquirido **em waiver pelo próprio owner** carrega o contrato
   anterior. **A distinção do owner existia; a F1 a negou por leitura incompleta.**

**(b) Não previstos pelo prompt:**
1. **73 jogadores** com a regra errada no rollover — o prompt falava em 5.
2. O vocabulário de **evento** vazando para `acquisition_type` via F8 (100% dos 3 tipos novos).
3. `contract_start_season` ser **o campo certo** e `contract_year` o errado — inverso do intuitivo.
4. O erro dos 73 **troca de sinal** conforme o ESPN.
5. A **6.8 é hoje inimplementável**: não há campo que distinga "readquirido pelo próprio owner via
   waiver" de "virou FA" — é o [[WV1]], que esta diagnose **confirma e agrava**.
6. `salary_history` está **vazia** e o `EspnValueStore` só tem **2026** ⇒ não é possível verificar se
   a 6.6 foi aplicada nos anos anteriores. A trilha de auditoria do salário **não existe**.

##### O que esta diagnose NÃO faz

Não corrige salário, tipo, campo nem função. Correção de salário passa por `correct_player_salary` —
**nunca patch**.

**Decisões do owner, em ordem de prazo:** *(⚠️ SUPERADAS pela F1C — ver abaixo)*
1. ⛔ **ANTES DE 18/08 — o item mais grave:** os **73** readquiridos em 2025 estão em **ano 2** ou
   **ano 3** em 2026? Pela 6.1 é ano 2. Se o owner concordar, **`contract_year` precisa ser corrigido
   antes do rollover**, senão 73 contratos saem com a regra errada e são selados em 20/08.
2. **Antes de 18/08:** `fa_waiver` (e `fa_auction`?) entram em `_WAIVER_TYPES`? Sem isso, mesmo com
   o `contract_year` certo, os 37 `fa_waiver` **continuam** sem a 6.6.
3. **Antes de 20/08:** a coluna PROJ passa a consumir a fonte do backend. Hoje ela contradiz o Cap
   Projector na mesma tela.
4. **Estrutural (pós-leilão):** reconciliar os dois vocabulários de `acquisition_type` e criar o
   dado que a **6.8** exige ([[WV1]]).

---

#### F1C (MAN-OFF26-20-F1C, 05/08/2026) — o discriminador é o CANAL, e o problema encolhe de 73 para 29

⚠️ **A F1B usou o critério errado.** O corte *"readquirido pelo próprio owner × por time diferente"*
saiu de uma leitura da 6.8 que **não corresponde à regra real da liga**, esclarecida pelo owner em
05/08 (autoridade sobre qualquer leitura do texto):

> **Waiver = leilão de FAAB.** O dropado fica travado no período de waiver e vai a leilão. Quem
> vence **leva o jogador com o contrato que ele tinha** — salário e contagem de anos preservados —
> **para qualquer time**, inclusive um diferente do original.
> **Free agent = grátis pós-lock.** Ninguém deu bid; o jogador entra **sem contrato**: $0/$1 no ano
> corrente e, na temporada seguinte já como **ano 2**, **0,8 × 1,2 × ESPN**.

⇒ **A identidade do time é irrelevante. O que decide é o CANAL.**

##### T1 — A distinção nunca se perdeu: ela está no sync

Está em [sync_sleeper.py:911-915](sync_sleeper.py#L911-L915), em `_collect_transaction_events`:

```python
type_map = {
    "waiver":      "fa_waiver",     # ← claim de waiver (FAAB)
    "free_agent":  "free_agent",    # ← add de free agent (grátis)
    "commissioner": "commissioner",
}
```

O `tx["type"]` da API do Sleeper **já carrega o canal**, e o sync o **preserva** fielmente em
`PlayerHistory.event_type`. Os **117 `fa_waiver`** e **150 `free_agent`** do histórico, todos com
`sleeper_event_ref`, são **transações reais da API** — não reconstrução.

**O que se perdeu:** o **valor do bid FAAB** (`tx["settings"]["waiver_bid"]`) **não é capturado**.
Para efeito de salário isso é **inócuo** — a **7.1.8** diz que *"os valores pagos pelos waivers não
são considerados na folha salarial"*. Nada relevante foi descartado.

⇒ **Não era preciso refazer a identificação: ela já existe, é canônica e vem da API.**

##### T2 — Censo pelo canal (alta confiança)

Para cada um dos 85, o **último evento de aquisição** (trocas resolvidas para a aquisição anterior,
pela **6.7** — *"jogador trocado carrega o contrato"*):

| canal de origem | n | regra da liga | `contract_year = 2` está… |
|---|---|---|---|
| **`fa_waiver`** (waiver/FAAB) | **32** | carrega o contrato | ✅ **CERTO** — nada a corrigir |
| **`free_agent`** (add grátis) | **29** | contrato novo | ⛔ **ERRADO** — deveria ser ano 1 |
| **`fa_auction`** (leilão 2025) | **24** | contrato novo | ⚠️ contagem errada, **sem efeito em 2026** |

**Confiança: ALTA** para os três grupos — o canal vem do `tx["type"]` da API, e o
`acquisition_type` do `Player` **bate com o último evento em 100% dos casos** (32/32, 29/29, 24/24).
**Nenhum indeterminado** nesta população.

##### T3 — Os três grupos, e o impacto real de 18/08

**(a) 32 via waiver — CERTOS.** Carregam contrato legitimamente, mesmo tendo trocado de time. O
rollover aplicará valorização, que é o que a regra manda. **Nada a corrigir.**

**(c) 24 via `fa_auction` — contagem errada, salário CERTO.** Adquiridos no leilão de 2025 ⇒ ano 1
em 2025, não 2. **Mas o erro não tem efeito em 2026:** na trilha de valorização,
`max(salário, 0,5 × ESPN)` dá **o mesmo número em qualquer ano ≥ 2**. O off-by-one só se materializa
na **renovação (ano 5)** — em 2029.

**(b) 29 via free agent — ERRADOS, e é este o grupo do prazo.** Deveriam estar em ano 1 (2025) ⇒
**ano 2 em 2026** ⇒ `0,8 × 1,2 × ESPN`. O rollover os tratará como ano 3 ⇒ valorização.

| ESPN (ajustado) | correto (0,8×E) | rollover fará | delta |
|---|---|---|---|
| **provisória de hoje** | **$42** | **$36** | **+$6** |
| $5 | $116 | $58 | +$58 |
| $10 | $232 | $145 | **+$87** |
| $20 | $464 | $290 | **+$174** |

⇒ **o rollover vai SUBCOBRAR** esses 29. Hoje são $6; com a ESPN definitiva de 18/08 o número é
desconhecido e cresce linearmente com o valor dos jogadores.

##### T4 — O fator 1,2: ambiguidade eliminada

O ×1,2 é aplicado **na fronteira de escrita**, nunca no cálculo:

- [espn_pdf_parser.py:129](espn_pdf_parser.py#L129) — `max(1.0, float(int(espn_raw * 1.2)))` (import PDF)
- [routes/admin.py:173](routes/admin.py#L173) — `set_espn_value(..., espn_raw * 1.2, ...)` (CSV bulk)

`Player.espn_ref_value` guarda o valor **já ajustado**, e `salary_engine._adj()` é **apenas um
guard de `None`** — não multiplica nada. Logo:

```
waiver_year2_salary(espn) = floor(0.80 × espn_ref_value) = floor(0,8 × 1,2 × ESPN_raw)   ✅
valorization_rule       = max(prev, floor(0.50 × espn_ref_value)) = 0,5 × 1,2 × raw      ✅
year1_salary(rookie)    = floor(espn_ref_value)          = 1,2 × raw                     ✅
```

⇒ **O código já implementa `0,8 × 1,2 × ESPN`.** Não há fator faltando em regra nenhuma. Confirma a
diagnose [[MAN-ESPN12]], que já havia varrido o tema e descartado réplica no client.

##### T5 — Revisão item a item da F1B

| conclusão da F1B | veredito |
|---|---|
| **"73 contratos errados"** | ⛔ **CAI** — critério errado. São **29** (só o canal FA). |
| **"`fa_waiver` fora de `_WAIVER_TYPES` é bug"** (da F1) | ⛔ **CAI E INVERTE** — waiver **carrega contrato** ⇒ valorização ⇒ **estar fora está CERTO**. E `free_agent` **dentro** está **CERTO** (FA → 0,8 no ano 2). |
| **"5 `fa_waiver` em ano 1 expostos"** | ⛔ **CAI** — o histórico mostra que os 5 entraram por waiver em 2025 sem contrato prévio; ano 1 está certo, e a valorização que receberão é o comportamento devido. **Ressalva abaixo.** |
| **"`contract_start_season` certo, `contract_year` errado"** | ⚠️ **SOBREVIVE PARCIALMENTE** — vale para os 29 (b) e, na contagem, para os 24 (c); **não vale** para os 32 (a), onde `contract_year = 2` é o correto. |
| **21 rookies com divergência de tela** | ✅ **SOBREVIVE INTACTO** — não depende deste critério. Hampton **$26** (rollover ✅) × $44 (tela ❌); Jeanty **$57** ✅ × $45 ❌. |
| **"a tela erra nos dois sentidos"** | ✅ **SOBREVIVE** — 9 dos 26 subestimam, até −$12. |
| **"o F8 grava `event_type` em `acquisition_type`"** | ✅ **Fato sobrevive**, ⚠️ **a leitura muda:** não é acidente **danoso** — os valores gravados (`fa_waiver`/`free_agent`) **são exatamente o canal**, e o `_WAIVER_TYPES` os trata **corretamente**. É **acoplamento frágil** (duas vocabulários no mesmo campo), não bug ativo. |
| **"os 17 `waiver` validados são os que o F8 não tocou"** | ✅ fato sobrevive; ⛔ a **conclusão** (que os `fa_waiver` estariam errados) cai. |
| **Cap Projector × coluna PROJ divergem** | ✅ **SOBREVIVE**. |
| **`salary_history` vazia, sem trilha de auditoria** | ✅ **SOBREVIVE**. |

⚠️ **ACHADO NOVO, de sinal trocado:** o enum **`waiver`** (17 jogadores, vocabulário do CSV) está
**DENTRO** de `_WAIVER_TYPES` — e, pela regra do owner, waiver **carrega contrato** e **não** deve
receber o 0,8. **Impacto em 2026: ZERO** — todos os 17 estão em `contract_year = 2`, logo
`next_yr = 3` e a regra do ano 2 **não dispara**. É **latente**, não ativo.

⚠️ **INDETERMINADO, declarado como tal:** os **5 `fa_waiver` em ano 1** (Dike, Noel, Willis,
Gadsden, Shough) entraram por waiver **sem contrato prévio** — a regra do owner diz o que acontece
quando o jogador **tem** contrato (carrega), mas **não diz** qual é o ano 2 de um contrato que
*nasceu* de um claim de waiver. O texto da **6.6** ("Waivers **ou** Free Agents … no segundo ano,
80%") mandaria 0,8; a regra do owner, lida como "waiver ≠ FA", mandaria valorização. **Não infiro:
é decisão do owner.** Hoje as duas dão $1 (ESPN provisória 1.0); em 18/08 podem divergir.

##### Refutação de premissas

**(a) Contraditas:**
1. ⛔ *"a identificação waiver × FA já foi feita — encontrar onde ela vive"* — **certo, e melhor do
   que o prompt supunha**: não foi verificação manual perdida; é **código vivo** que roda a cada
   sync, alimentado pela própria API.
2. ⚠️ *"o corte da F1B fica anulado não por instabilidade da chave, mas por critério errado"* —
   **confirmado**, e o caveat do `team_name` também deixa de importar: o novo corte não usa time.
3. ⚠️ *"o erro real está só nos que vieram como FA"* — **quase**: há também os **24 do leilão de
   2025** com a contagem errada; a diferença é que neles o erro **não afeta o salário de 2026**.

**(b) Não previstos:**
1. **Valorização é indiferente ao número do ano** (≥2) ⇒ off-by-one em `contract_year` **só importa**
   para quem está na porta do 0,8 (ano 2 de FA) ou na renovação (ano 5). Isso é o que reduz o
   problema de 73 para 29.
2. O `acquisition_type` do `Player` **bate com o último evento em 100%** dos 85 — o F8 fez esse
   trabalho corretamente.
3. O **bid FAAB não é capturado** pelo sync — inócuo hoje (7.1.8), mas é a única perda real.
4. O enum `waiver` está no conjunto errado — **espelho invertido** do que a F1 acusou.

##### O que muda para o owner

**Prioridade rebaixada de CRÍTICA para ALTA:** o grupo com erro de salário é **29**, não 73, e o
delta com a ESPN de hoje é **$6**. O prazo, porém, é o mesmo — e o número cresce com a ESPN
definitiva.

1. ⛔ **Antes de 18/08:** confirmar que os **29 do canal FA** devem ir a `contract_year = 1` (⇒ ano 2
   em 2026 ⇒ 0,8 × 1,2 × ESPN). Correção passa por `correct_player_salary` + ajuste de contagem —
   **nunca patch**.
2. **Antes de 18/08:** decidir o **indeterminado** dos 5 `fa_waiver` em ano 1.
3. **Antes de 20/08:** a coluna PROJ passa a consumir a fonte do backend (os 21 rookies seguem
   errados na tela — achado intacto).
4. **Sem pressa:** os 24 do `fa_auction` (contagem, efeito só em 2029) e o enum `waiver` no conjunto
   errado (latente). **Nada a fazer nos 32 do waiver — estão certos.**

---

#### VERIF (MAN-OFF26-20-VERIF, 05/08/2026) — os 34 verificados nominalmente contra a API

**Read-only absoluto.** Banco aberto em `mode=ro`; API do Sleeper só com `GET`. Nenhuma escrita,
nenhuma correção. Draft 2026 conferido em `pre_draft` — **board intacto**.

##### A premissa da data: CONFIRMADA, não falsificada

O owner condicionou a correção a uma pergunta: **algum dos 34 foi adquirido em 2024?** Se sim,
já passou pela valorização de 2025 e "corrigi-lo" quebraria um contrato certo.

**Resposta medida: 34 de 34 abrem em 2025. Zero em 2024.** Baixado o chain inteiro
(`1316547584378048512` 2026 → `1224848075609100288` 2025 → `1107510813394341888` 2024),
**1125 transações** e **9 drafts**. Os **173 refs `tx:`** do `PlayerHistory` desses 34 resolvem
**todos** contra a API — nenhum evento órfão.

⚠️ **Mas há uma ressalva que o corte automático não pega, e ela é o achado do dia** (ver "as duas
aberturas de 2024 candidatas", abaixo).

##### O eixo do erro não é um só — e a F1C errou ao tratá-lo como um só

A F1C separou "29 errados" × "5 indeterminados". A verificação mostra que o eixo é outro:

| Grupo | `contract_year` no banco | O DADO está | O MOTOR faz | Deveria fazer |
|---|---|---|---|---|
| **29 `free_agent`** | 2 (⇒ 2026 = ano 3) | ⛔ **ERRADO** (2025 = ano 1 ⇒ 2026 = ano 2) | valorização | 0,8 × ESPN REF |
| **5 `fa_waiver`** | 1 (⇒ 2026 = ano 2) | ✅ **CERTO** | valorização | 0,8 × ESPN REF |

⛔ **Os 34 receberão VALORIZAÇÃO no rollover de 18/08, e os 34 deveriam receber 0,8 × ESPN REF —
por causas OPOSTAS.** Nos 29 o dado está errado; nos 5 o dado está certo e quem erra é o enum
(`fa_waiver` ∉ `_WAIVER_TYPES`, então o ramo `next_yr == 2` não dispara).

✅ **Consequência verificável, e ela simplifica a correção futura:** pôr `fa_waiver` dentro de
`_WAIVER_TYPES` afeta **exclusivamente os 5**. Os outros 32 `fa_waiver` estão **todos** em
`contract_year = 2` ⇒ `next_yr = 3` ⇒ o ramo do 0,8 **nunca** os alcança. A régua da F1C ("estar
fora está certo") é **verdadeira para os 32 e falsa para os 5** — e o enum consegue servir aos dois.

##### ⛔ O delta de "+$6" é ilusão do ESPN provisório

**134 dos 248** jogadores do elenco estão com `espn_ref_value ≤ 1.0` — provisório. A tabela
definitiva entra **18/08, o mesmo dia do rollover**. Com o ESPN de hoje só **5 dos 34** divergem;
com valor real, **32 dos 34**:

| ESPN REF hipotético (p/ os que hoje estão em 1.0) | Rollover fará | Regra manda | Delta | Divergentes |
|---|---|---|---|---|
| 1 (hoje) | $41 | $47 | **+$6** | 5/34 |
| 4 | $68 | $101 | **+$33** | 32/34 |
| 6 | $95 | $128 | **+$33** | 32/34 |
| 10 | $149 | $236 | **+$87** | 32/34 |
| 20 | $284 | $452 | **+$168** | 32/34 |

O rollover **subcobra** em todos os cenários. **Não usar o "+$6" para dimensionar a urgência** — ele
mede o ESPN provisório, não o erro.

##### Tabela nominal dos 34

`A` = o que o rollover fará com o dado como está · `B` = o que a regra do owner manda ·
ESPN REF = valor já ajustado (× 1,2), como armazenado.

| Jogador | Time | Canal | Data | Season | Banco | ESPN REF | A | B | Veredito | Motivo |
|---|---|---|---|---|---|---|---|---|---|---|
| Alec Pierce | Tropa do Bicampeonato | FA | 2025-10-02 | 2025 | ano 2, $1 | 7 | $3 | $5 | **CORRIGIR** | — |
| Christian Watson | achane | FA | 2025-09-20 | 2025 | ano 2, $1 | 6 | $3 | $4 | **CORRIGIR** | — |
| Parker Washington | mongoloides | FA | 2025-10-31 | 2025 | ano 2, $1 | 6 | $3 | $4 | **CORRIGIR** | — |
| Michael Wilson | Miller Time! | FA | 2025-11-13 | 2025 | ano 2, $1 | 3 | $1 | $2 | **CORRIGIR** | — |
| Jonathon Brooks | 3 peat… of pain | FA | 2025-09-01 | 2025 | ano 2, $1 | 2 | $1 | $1 | **CORRIGIR** | — |
| AJ Barner | Trust The Process | FA | 2025-10-12 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Colby Parkinson | ESPN FANTASY LEAGUE | FA | 2025-12-28 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Detroit Lions | 3 peat… of pain | FA | 2025-10-27 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Devaughn Vele | Trust The Process | FA | 2025-11-27 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Dontayvion Wicks | Trust The Process | FA | 2025-12-07 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Evan Engram | Cangaceiros da Colina | FA | 2025-11-26 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Greg Dortch | Fazenda Pederasta | FA | 2025-11-21 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Houston Texans | mongoloides | FA | 2025-10-22 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Indianapolis Colts | achane | FA | 2025-10-01 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Jason Myers | 3 peat… of pain | FA | 2025-11-05 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Los Angeles Rams | Fazenda Pederasta | FA | 2025-09-01 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Malik Washington | Cangaceiros da Colina | FA | 2025-09-17 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Michael Carter | Miller Time! | FA | 2025-11-23 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| New Orleans Saints | Tropa do Bicampeonato | FA | 2025-11-05 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Ray Davis | rafaelferreirap | FA | 2025-10-08 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Tyreek Hill | Trust The Process | FA | 2025-10-12 | 2025 | ano 2, $1 | 1 | $1 | $1 | **CORRIGIR** | — |
| Chimere Dike | mongoloides | waiver $8 | 2025-11-19 | 2025 | ano 1, $1 | 1 | $1 | $1 | **CORRETO** (dado) | motor expõe |
| Oronde Gadsden | achane | waiver $16 | 2025-09-24 | 2025 | ano 1, $1 | 1 | $1 | $1 | **CORRETO** (dado) | motor expõe |
| Tyler Shough | Trust The Process | waiver $18 | 2025-10-29 | 2025 | ano 1, $1 | 1 | $1 | $1 | **CORRETO** (dado) | motor expõe |
| Matthew Stafford | achane | FA | 2025-09-21 | 2025 | ano 2, $1 | 4 | $2 | $3 | **AMBÍGUO** | trade depois |
| Kenny Gainwell | ESPN FANTASY LEAGUE | FA | 2025-09-01 | 2025 | ano 2, $1 | 2 | $1 | $1 | **AMBÍGUO** | **6.8 pelo próprio owner desde 2024** |
| Brian Robinson | rafaelferreirap | FA | 2025-11-20 | 2025 | ano 2, $1 | 1 | $1 | $1 | **AMBÍGUO** | trade depois + trade 2026 |
| C.J. Stroud | mongoloides | FA | 2025-09-19 | 2025 | ano 2, $1 | 1 | $1 | $1 | **AMBÍGUO** | trade depois |
| Jake Bates | AlexTheDawg | FA | 2025-09-24 | 2025 | ano 2, $1 | 1 | $1 | $1 | **AMBÍGUO** | **6.8 pelo próprio owner desde 2024** (com dono intermediário) |
| Jaylin Noel | Fazenda Pederasta | waiver $0 | 2025-10-31 | 2025 | ano 1, $1 | 1 | $1 | $1 | **AMBÍGUO** | 6.8 mesmo owner + **tinha contrato prévio** |
| Kendre Miller | Fazenda Pederasta | FA | 2025-09-01 | 2025 | ano 2, $1 | 1 | $1 | $1 | **AMBÍGUO** | trade depois |
| Malik Willis | Tropa do Bicampeonato | waiver $0 | 2025-12-27 | 2025 | ano 1, $1 | 1 | $1 | $1 | **AMBÍGUO** | 6.8 mesmo owner (drop/re-add em 2 dias) |
| Tank Bigsby | mongoloides | FA | 2025-11-26 | 2025 | ano 2, $1 | 1 | $1 | $1 | **AMBÍGUO** | 6.8 mesmo owner + 2 trades + trade 2026 |
| Tre Tucker | Tropa do Bicampeonato | FA | 2025-12-27 | 2025 | ano 1 (de fato), $1 | 1 | $1 | $1 | **AMBÍGUO** | 6.8 mesmo owner |

**21 CORRIGIR · 3 CORRETO (dado) · 10 AMBÍGUO.**

##### Transações de 2025 que fundamentam cada CORRIGIR

Todas na liga `1224848075609100288` (season 2025), `type = free_agent`, `status = complete`:

| Jogador | Ref da API | Data | Leg |
|---|---|---|---|
| AJ Barner | `tx:1283117168791130112` | 2025-10-12 | 6 |
| Alec Pierce | `tx:1279587411055108096` | 2025-10-02 | 5 |
| Christian Watson | `tx:1275215928606334976` | 2025-09-20 | 3 |
| Colby Parkinson | `tx:1311053358693380096` | 2025-12-28 | 17 |
| Detroit Lions | `tx:1288363160729812992` | 2025-10-27 | 8 |
| Devaughn Vele | `tx:1299786723500240896` | 2025-11-27 | 13 |
| Dontayvion Wicks | `tx:1303406960007200768` | 2025-12-07 | 14 |
| Evan Engram | `tx:1299523578932232192` | 2025-11-26 | 13 |
| Greg Dortch | `tx:1297385147657629696` | 2025-11-21 | 12 |
| Houston Texans | `tx:1286667851960176640` | 2025-10-22 | 8 |
| Indianapolis Colts | `tx:1279012938920787968` | 2025-10-01 | 5 |
| Jason Myers | `tx:1291820787824590848` | 2025-11-05 | 10 |
| Jonathon Brooks | `tx:1268069192796491776` | 2025-09-01 | 1 |
| Los Angeles Rams | `tx:1268345620540690432` | 2025-09-01 | 1 |
| Malik Washington | `tx:1273989571889102848` | 2025-09-17 | 3 |
| Michael Carter | `tx:1298336961068560384` | 2025-11-23 | 12 |
| Michael Wilson | `tx:1294821049795350528` | 2025-11-13 | 11 |
| New Orleans Saints | `tx:1291869173902770176` | 2025-11-05 | 10 |
| Parker Washington | `tx:1290000525504294912` | 2025-10-31 | 9 |
| Ray Davis | `tx:1281611004031045632` | 2025-10-08 | 6 |
| Tyreek Hill | `tx:1283116823738322944` | 2025-10-12 | 6 |

Os 3 CORRETO, por waiver com bid FAAB real: Dike `tx:1296727996714975232` (19/11, $8),
Gadsden `tx:1276420291110653952` (24/09, $16), Shough `tx:1289076463496101888` (29/10, $18).

##### ⚠️ As duas aberturas de 2024 candidatas — a falsificação parcial que o owner pediu para destacar

Nenhum dos 34 tem **transação de aquisição** de 2024 como último evento. Mas **dois** têm uma
aquisição de 2024 **pelo mesmo owner que os readquiriu em 2025** — e, se a **6.8** valer, é ela que
abre o contrato vigente, **não** a de 2025:

1. ⛔ **Kenny Gainwell** — `ESPN FANTASY LEAGUE` o adicionou como FA em **2024-11-27**, dropou em
   **2025-08-26** (pré-temporada) e o **readquiriu em 2025-09-01**, seis dias depois. É a 6.8
   literal: *readquirido pelo próprio owner*. Sob essa leitura: 2024 = ano 1, 2025 = ano 2,
   **2026 = ano 3 ⇒ valorização ⇒ o banco está CERTO e o rollover acerta.** Sob a leitura
   "recomeçou", está errado. **As duas leituras dão respostas opostas — é decisão do owner.**
2. ⚠️ **Jake Bates** — `AlexTheDawg` o adicionou por waiver em **2024-10-08**, dropou em
   **2024-12-04**, e o readquiriu como FA em **2025-09-24**. Mas houve **dono intermediário**
   (Vila Gugu FC / achane, de 12/2024 a 09/2025), o que enfraquece muito a 6.8.

Os outros 8 ambíguos têm **abertura inequivocamente em 2025** — o flag é sobre *qual* evento de
2025 abre, não sobre o ano. Para eles a resposta de 2026 (ano 2) é a mesma nas duas leituras.

##### Premissas refutadas

1. ⛔ **"os 5 `fa_waiver` entraram por waiver SEM contrato prévio"** (premissa do prompt) — **falso
   para Jaylin Noel**: ele foi **draftado no leilão de 2025** (r2p17, $1) pelo próprio
   `Fazenda Pederasta`, dropado, passou por achane e **voltou por waiver ($0) ao time original**.
   É 6.8 pura, com contrato prévio real. Os outros 4 (Dike, Willis, Gadsden, Shough) confirmam a
   premissa. **Sem efeito prático:** em qualquer leitura, o contrato de Noel abre em 2025.
2. ⛔ **"o delta é +$6"** — é +$6 **só com o ESPN provisório de hoje**. Ver a tabela de
   sensibilidade: escala a +$168.
3. ⛔ **"o grupo do problema são os 29 e os 5 são indeterminados"** — os **34** recebem a regra
   errada; os 5 por causa do enum, não do dado, e o dado deles está **certo**.
4. ⛔ **"o bid FAAB não é capturado"** (F1C-T1) — verdade quanto ao **sync**, mas o dado **está na
   API** e foi lido aqui: Dike $8, Gadsden $16, Shough $18, Tucker $66, Stafford $35. É recuperável
   a qualquer momento; não se perdeu.
5. ✅ **`team_name` é instável entre ligas, confirmado** — `Vila Gugu FC` (2024) e `achane`
   (2025/26) são o **mesmo `owner_id`** (`867557566065045504`). Esta verificação resolveu times por
   `owner_id` por liga, não por nome. Reforça a lição da F1B.
6. ⚠️ **Ressalva de fonte (não refutação, limitação):** o banco lido é o **seed local**
   (`dynasty.db` do git, 01/08), **não** o `/data/dynasty.db` de produção. Ele **reflete as trades
   de 28-30/07/2026** (Robinson→rafaelferreirap, Bigsby→mongoloides), o que indica que está fresco
   — mas **a lista nominal deve ser reconferida contra o banco vivo antes da correção**.

##### O que o owner precisa decidir

1. ⛔ **Aprovar (ou não) os 21 CORRIGIR** — todos com transação de 2025 citada acima. A correção é
   `contract_year: 2 → 1`, e passa por `correct_player_salary`, **nunca patch**.
2. ⛔ **Decidir os 3 CORRETO** — o dado está certo; a exposição é do enum. Requer `fa_waiver` em
   `_WAIVER_TYPES` (que, verificado, **só** os alcança).
3. ⚠️ **Arbitrar a 6.8 em Gainwell e Bates** — é a única dúvida com resposta oposta nas duas
   leituras.
4. ⚠️ **Os outros 8 ambíguos** — sob a **6.7** (a trade carrega o contrato) os 4 de "trade depois"
   (Stafford, Robinson, Stroud, K. Miller) são **determinados** e entrariam em CORRIGIR; só
   Stafford tem delta vivo hoje ($2 → $3). **Não os incluí na lista** porque o prompt classificou
   "trade no meio" como dúvida — mas registro que a 6.7 os resolve.

---

#### CANAL (MAN-OFF26-20-CANAL, 05/08/2026) — Gainwell resolvido pelo canal, e o grupo fecha em 22

**Read-only absoluto.** O owner recusou aprovar sem resolver o Gainwell pelo **canal** — o
discriminador que ele próprio fixou — em vez do padrão (mesmo owner + 6 dias). Tinha razão.

##### T1 — Gainwell: o canal é `free_agent`. Ele ENTRA no grupo.

A reaquisição de 2025-09-01 é **`tx:1268069831555424256`** (liga 2025, leg 1, `created`
2025-09-01): **`type: "free_agent"`, `status: "complete"`, `settings: null`, `waiver_bid: null`**.
Reconfirmada **ao vivo** na API nesta sessão (não só do dump). O drop pelo mesmo owner fora 6 dias
antes (`tx:1266160615966134272`, 2025-08-26).

**Prova de contraste na própria história dele:** em 2024 houve um waiver claim **sobre o Gainwell**
(`tx:1159714113438957568`, status `failed`) — e esse veio com `type: "waiver"` e
`settings.waiver_bid: 0`. Quando é waiver, a API marca; o add de 2025 não tem nada disso.

**Veredito condicional aplicado:** canal FA ⇒ a 6.8 não se aplica (ela só existe no canal waiver)
⇒ o contrato **reabre em 2025** ⇒ `contract_year = 2` está **errado também para ele**.
⛔ **A leitura "6.8 literal" da VERIF cai.** A leitura do owner (6 dias atravessam o waiver period)
está **confirmada pelo dado**. **O grupo de correção fecha em 22.**

##### T2 — Auditoria de canal dos 21 + Bates: `free_agent` em 23 de 23

Os 21 CORRIGIR: **21/21 com `type: "free_agent"`, `status: "complete"`, sem bid** (refs e datas na
tabela da VERIF — tipos reconferidos um a um contra a transação da API). **Nenhum waiver
inesperado.** Bates: opener `tx:1276659069179924480` (2025-09-24) também **`free_agent`** —
veredito de ambiguidade mantido como o prompt pede, mas registrado: sob a mesma régua do T1
(canal FA ⇒ 6.8 n/a), a ambiguidade dele se dissolve e ele seria elegível (delta $0 hoje:
ESPN REF 1.0).

✅ **Invariante estrutural que blinda o discriminador, medido nas 1125 transações do chain:**
**225/225** waivers completos têm `settings.waiver_bid`; **661/661** `free_agent` completos não
têm. O canal não é convenção de rótulo — é estrutura da API.

##### T3 — A conta da correção, e o que ela toca

Os 22 são **homogêneos**: `contract_year = 2` · `contract_start_season = 2025` ·
`acquisition_type = free_agent` · `salary = $1` · `needs_review = 0`.

**Campo tocado: UM SÓ — `Player.contract_year`, 2 → 1.** Nada mais:
- `salary` **fica** ($1 é o ano-1 de FA correto);
- `contract_start_season` **fica** (2025 já está certo);
- `acquisition_type` **fica** (`free_agent` é o canal real, e `free_agent ∈ _WAIVER_TYPES` ⇒ com
  `contract_year = 1` o rollover aplica sozinho o `0,8 × ESPN REF` no `next_yr = 2` — **a correção
  de dado basta; não precisa mexer no motor para os 22**);
- `espn_ref_value` **fica** (dono: import ESPN).

| Jogador | cy antes→depois | Regra antes → depois | 2026 antes → depois (ESPN REF atual) |
|---|---|---|---|
| Alec Pierce | 2→1 | valorização → 0,8 | $3 → **$5** |
| Christian Watson | 2→1 | valorização → 0,8 | $3 → **$4** |
| Parker Washington | 2→1 | valorização → 0,8 | $3 → **$4** |
| Michael Wilson | 2→1 | valorização → 0,8 | $1 → **$2** |
| Kenny Gainwell | 2→1 | valorização → 0,8 | $1 → $1 |
| Jonathon Brooks | 2→1 | valorização → 0,8 | $1 → $1 |
| os outros 16 (ESPN REF 1.0) | 2→1 | valorização → 0,8 | $1 → $1 |

**Total hoje: $28 → $33 (+$5).** Com a ESPN definitiva de 18/08 o delta escala (tabela de
sensibilidade da VERIF). Os 16 com ESPN REF 1.0 têm delta $0 **hoje** — a correção deles é de
**contagem**, e o valor aparece quando a definitiva entrar.

⚠️ **Declaração de mecanismo — há um vão canônico, e o owner precisa saber antes de aprovar:**
- `correct_player_salary` (models.py:216) corrige **salário** — não toca `contract_year`.
- A única porta que edita `contract_year` com trilha é o **approve do M2**
  (`_REVIEW_ALLOWED_EDITS`, admin.py:1015) — mas exige `needs_review = True`, e os 22 estão em 0.
- ⇒ **Não existe hoje porta canônica para corrigir `contract_year` fora de revisão.** O prompt de
  correção deverá criá-la no molde do M2: escrita do campo + `PlayerHistory` de auditoria
  (old→new nas notes) na mesma transação. **Trilha resultante:** 1 linha de `PlayerHistory` por
  jogador; `SalaryHistory` intocada (não há mudança de salário — e ela está vazia, F1B).

##### T4 — Reconferência contra o vivo: BLOQUEADA desta máquina, comando pronto

`/data/dynasty.db` só é alcançável via Render Dashboard → Shell (sem CLI/API key local; rotas de
prod atrás de OAuth). A VERIF leu o **seed local** (git, 01/08), que reflete as trades de
28-30/07 — frescor indireto, não prova. **Antes da correção, colar no Render Shell:**

```
sqlite3 -header -column /data/dynasty.db "select id,name,contract_year,contract_start_season,acquisition_type,salary,espn_ref_value,needs_review,is_dropped from players where sleeper_player_id in ('11603','8142','8167','6865','DET','11834','9486','4066','5970','HOU','IND','2747','11583','7567','LAR','11610','7607','10232','NO','9487','11575','3321') order by name;"
```

Esperado: 22 linhas, todas `contract_year=2, contract_start_season=2025,
acquisition_type=free_agent, salary=1, needs_review=0, is_dropped=0`. Qualquer divergência
suspende a linha correspondente.

##### Premissas refutadas / confirmadas

1. ✅ **A leitura do owner confirmada pelo dado:** 6 dias bastaram para atravessar o waiver period
   — o add voltou como `free_agent`.
2. ⛔ **"Gainwell é 6.8 literal" (VERIF) cai** — classificação por padrão, não por canal; o canal
   decide, e é FA.
3. ⚠️ **A régua do T1 generaliza além do escopo pedido** (registrado, não decidido): os flags
   "6.8 mesmo owner" de **Tucker** e **Bigsby** também se dissolvem (openers `free_agent`), e o de
   **Bates**; já **Willis** e **Noel** entraram por **waiver** real (bid $0) — para eles o flag
   segue de pé, e o caso Noel (claim que carrega contrato de leilão 2025) segue sendo o
   indeterminado legítimo.
4. ✅ **`fa_auction` não contamina o grupo:** nenhum dos 22 tem evento de leilão FA em 2025 como
   opener — os 24 do `fa_auction` são população disjunta (F1C).

#### FIX (MAN-OFF26-20-FIX, 06/08/2026) — porta canônica criada + ensaio 22/22; prod aguarda o owner

**Aprovação nominal do owner (05/08/2026)** sobre o estado conferido no T4 (prod ≡ seed, 22/22).
O vão canônico declarado no CANAL foi preenchido e a correção foi ensaiada de ponta a ponta em
cópia do seed. **A escrita em produção é do owner, no Render Shell** (passo a passo abaixo).

##### O que nasceu

- **`contract_year_correction.py` — a porta canônica** (molde M2/`correct_player_salary`):
  núcleo **puro** (`guard_mismatches`/`plan_correction` — sem Flask/DB) + camada ORM
  (`apply_contract_year_correction`) que encena `Player.contract_year` novo + `PlayerHistory`
  (`event_type='contract_year_correction'`, old→new nas notes, `sleeper_event_ref`) **na mesma
  transação, SEM commit** — o chamador comita, ou rollback desfaz escrita e trilha juntas.
  Guarda pré-escrita inegociável: linha que não case o estado esperado é **pulada e reportada**
  (ausente e ambíguo — inclusive duplicata dropada — também pulam). IDs sempre string
  (DEFs por sigla).
- **`off26_20_fix.py` — runner one-shot** com os 22 travados por `sleeper_player_id`, guarda =
  estado aprovado no T4, `event_ref='fix:off26-20'`. `--check` (read-only: guarda + dry-run do
  rollover) e `--apply` (**recusa escrever sem `--backup` conferido**: existência + tamanho).
  Pós-commit, verificação por conexão independente: diff da tabela inteira (só os elegíveis
  mudaram, e só `contract_year`+`updated_at`), contagem de trilha, casos vivos do rollover.
  Não roda o boot do app.py (app Flask mínimo — zero efeito colateral de import/sync).
- **`contract_year_correction_test.py` — 20 testes** (núcleo puro / ORM em memória / config do
  runner): guarda campo a campo, normalização SQL↔ORM, atomicidade via rollback, idempotência
  (2ª passada pula tudo), DEF por sigla, fora-da-lista intocado, casos vivos pelo motor real.

##### Ensaio (06/08, cópia do seed — o seed do git NÃO foi tocado)

`--check`: 22/22 elegíveis. `--apply`: 22 corrigidos, **22 linhas alteradas na tabela inteira**
(só `contract_year`+`updated_at`), 22 linhas de trilha, dry-run com os 4 casos vivos conferindo
(**Pierce $5, Watson $4, P. Washington $4, Wilson $2**), exit 0. Segunda `--apply`: 22 pulados
pela guarda (`contract_year=1`), zero escrita, exit 1. Suítes: **54 + 34 + 14 + 20 verdes**.

##### Execução em produção (owner, Render Shell) — nesta ordem

```
sqlite3 /data/dynasty.db ".backup '/data/pre_off26_20_fix.db'"
ls -la /data/pre_off26_20_fix.db
python off26_20_fix.py --check
python off26_20_fix.py --apply --backup /data/pre_off26_20_fix.db
```

Esperado: `--check` termina em "OK — 22/22 elegíveis, casos vivos conferem"; `--apply` termina em
"✅ OK" com "22 corrigidos; 22 linhas alteradas; 22 linhas de trilha". Qualquer PULADO no relatório
= linha fora do estado aprovado, deixada intacta de propósito. (`DYNASTY_DB=/data/dynasty.db` já
está no ambiente do serviço; o deploy que leva o runner precisa estar no ar antes.)

##### ✅ EXECUTADO EM PRODUÇÃO (owner, Render Shell, 06/08/2026 ~12:55 UTC)

Sequência integral rodada pelo owner em `/data/dynasty.db` (transcript conferido nesta sessão):

- **Backup:** `/data/pre_off26_20_fix.db`, 606.208 bytes, `ls -la` conferido ANTES da escrita.
- **`--check`:** 22/22 elegíveis, guarda exata, casos vivos conferem — prod ainda ≡ estado T4.
- **`--apply`:** **22 corrigidos (`contract_year 2 -> 1`); 22 linhas alteradas na tabela inteira
  (só `contract_year`+`updated_at`); 22 linhas de trilha** em `player_history`
  (`event_type='contract_year_correction'`, `sleeper_event_ref='fix:off26-20'`); dry-run do
  rollover com **Pierce $5, Watson $4, P. Washington $4, Wilson $2** ✓ — terminou em "✅ OK".
- Salário, `contract_start_season`, `acquisition_type`, `espn_ref_value`, `needs_review`:
  intocados (verificação por diff de tabela inteira, conexão independente). `SalaryHistory`
  não tocada. Board intacto, draft não iniciado.
- Nota: os nomes de time na trilha refletem prod ("Tropa do Jarra 🏆" — renomeado vs. seed).
- **O seed do git segue PRÉ-correção nos 22** (inofensivo: `init_data.py` nunca sobrescreve o
  vivo; corrigir o seed é opcional e só faria diferença num redeploy do zero).

##### Pendências (após a execução)

1. ~~Enum dos 5 `fa_waiver`~~ → **✅ resolvido no CLOSE** (decisão do owner 06/08, ver abaixo).
2. ~~Coluna PROJ~~ → **✅ resolvido no CLOSE** (fonte única, ver abaixo).
3. **Smoke visual pós-deploy** (roster/salary_history dos corrigidos — "Ano 1/4" e trilha;
   + PROJ e enum, ver pendências do CLOSE).
4. (Opcional) Alinhar o seed do git ao pós-correção — rodar o runner no seed local, ou
   substituir o seed por um backup de prod, quando o owner quiser.

#### CLOSE (MAN-OFF26-20-CLOSE, 06/08/2026) — enum `fa_waiver` + PROJ na fonte única + Bryant/censo

##### T2 — `fa_waiver ∈ _WAIVER_TYPES` (decisão do owner, 06/08)

**Regra do owner:** quem entra por waiver **sem contrato prévio a carregar** segue a trilha de FA
(ano 1 = $1, ano 2 = 0,8 × ESPN REF) — a regra de carregar contrato existe para impedir
reestruturação via FAAB; sem contrato anterior, não há o que proteger. `fa_waiver` é justamente o
que o **sync grava** para waiver claims ([sync_sleeper.py:912](sync_sleeper.py#L912)) — o enum
alinha o motor ao vocabulário do sync.

- **Guarda de alcance revalidada NA HORA (06/08, seed):** `fa_waiver` vivos = **5 em ano 1**
  (Dike 12540, Noel 12536, Willis 8161, Gadsden 12493, Shough 12545 — todos $1, ESPN REF 1.0,
  css 2025) + **32 em ano 2** (contrato carregado; `next_yr = 3` ⇒ **nunca** entram no ramo 0,8 —
  VALORIZAÇÃO, inalterados). Contagem **idêntica à de 04/08** — nenhuma trade mudou o quadro.
  O efeito da mudança alcança **exatamente os 5**.
- Hoje os 5 dão $1 → $1 no rollover (0,8×1,0 trunca no piso) — o efeito aparece quando a ESPN
  definitiva de 18/08 entrar.
- **Nota Noel (registrada):** waiver $0 pelo próprio time que o draftou — padrão 6.8, efeito
  prático hoje nulo; incluído na trilha FA **por decisão explícita do owner**.
- `_WAIVER_TYPES` vive só no `salary_engine` (4 pontos, todos coerentes); testes em
  `trilha_fa_proj_test.py` fixam: ano 1 = $1, 1→2 = 0,8, contrato carregado inalterado,
  alcance do 0,8 restrito à transição 1→2, projeção ≡ rollover.

##### T3 — Pat Bryant: CORRETO fora dos 22; censo: zero casos novos

**Bryant (12492) resolvido pela API, mesmo método do arco:** rookie draft 2025 (liga
1224848075609100288, round 3 pick 28) → **drop 01/10/2025** (`tx:1279129013574451200`) →
**reaquisição 22/10/2025 pelo canal FA**: `tx:1286718252017258496`, `type='free_agent'`,
`status='complete'`, `settings=None`, `waiver_bid=None` (o invariante estrutural 225/661
confirma o canal). Contrato vigente abre em 2025 por FA ⇒ estado correto =
`free_agent/css 2025/**ano 1**` — **exatamente o que o banco já tem**. Os 22 estavam errados
em ano 2; Bryant sempre esteve em ano 1. **Nada a corrigir.**

**Censo `free_agent` + `css=2025` vivos (seed):** 39 = **22 corrigidos** + 17 fora:
- **10 em ano 1** (Borregales, Cam Little, Cam Ward, C. Rodriguez, J. Lane, Hollins, **Bryant**,
  Ewers, Shedeur, Tez Johnson) — mesma forma do Bryant, **já corretos**;
- **7 em ano 2** (B. Robinson, Stroud, Bates, K. Miller, Stafford, Bigsby, Tucker) — **os 7
  ambíguos/excluídos que a VERIF já tinha** (29 do F1C = 22 + estes 7). **Zero casos novos.**

**Premissas do prompt refutadas:** (a) *"se é FA de 2025, deveria ter entrado na correção"* —
⛔ só se estivesse em ano 2; ele está em ano 1 (o próprio prompt antecipou a hipótese, confirmada);
(b) *"FA de 2025 sem passagem anterior pela liga"* — ⛔ Bryant TEVE passagem (draftado e dropado
em 2025); e o censo mostra que **não há** o caso hipotético em estado errado.

##### T4 — Coluna PROJ na fonte única

`Player.projected_next_salary()` ([models.py](models.py#L176)) agora **delega** a
`salary_engine.project_next_salary` — a mesma fonte do Cap Projector, da porta `/budget` e do
rollover real. A reconstrução via `compute_salary_for_year` (descartava o salário armazenado;
26/248 divergentes, +$62 sempre superestimando) **morreu nesse método** — `compute_salary_for_year`
segue existindo **só** para a calculadora/`full_contract_table` (exibição de contrato completo,
uso legítimo). Consumidor único da coluna ([_macros.html:73](templates/_macros.html#L73))
inalterado — muda a fonte, não a tela. **Guarda anti-réplica** (molde OFF26-16):
`trilha_fa_proj_test.TestGuardaAntiReplica` falha se `compute_salary_for_year` reaparecer em
`models.py`.

Validação pelos casos conhecidos (dados do seed): **Hampton $26** (não $44), **Jeanty $57** (não
$45 — o caso que SOBE), **Egbuka $13** (não $26), **McMillan $15** (não $30), **Watson ano 2 → $3**
(não $4 — o caso que abriu a F1). Os 22 corrigidos passam a exibir o valor do dry-run (Pierce $5)
— **em prod**; no seed local seguem pré-correção.

##### Suítes (06/08): 54 + 34 + 14 + 20 + **17 novas** (`trilha_fa_proj_test.py`) — todas verdes

##### Pendências de smoke (prod, pós-deploy)

1. **PROJ nas telas:** `/` e `/team/<id>` — conferir Hampton $26, Jeanty $57, Egbuka $13 e um dos
   22 (Pierce $5).
2. **Enum no dry-run de prod:** os 5 `fa_waiver` de ano 1 com regra "Waiver Ano 2" no preview do
   rollover (hoje $1 → $1 pelo piso).
3. Revalidar a contagem 5/32 em prod na hora do rollover:
   `sqlite3 /data/dynasty.db "select contract_year, count(*) from players where acquisition_type='fa_waiver' and is_dropped=0 group by 1;"`

---

## Itens UX

### UX2 — Acquisition Types PT-BR em Todas as Telas
🔲 **Pendente** — Prioridade **Baixa**

**Problema:** Valores enum como `auction_draft`, `free_agent`, `fa_waiver`, `fa_auction`, `rookie_draft`, `unknown` aparecem em inglês cru em `team_detail.html`, `roster.html` (badge inline), `salary_history.html` (timeline). Termos técnicos do schema vazando para a UI.

**Objetivo:** mapa de tradução PT-BR centralizado, aplicado consistentemente:

| acquisition_type | Label PT-BR |
|------------------|-------------|
| auction_draft | Auction |
| rookie_draft | Rookie Draft |
| fa_waiver | Waiver |
| fa_auction | FA Auction |
| free_agent | Free Agent |
| unknown | — |

**Implementação proposta:**
- Macro Jinja `acquisition_label(acq_type)` em `templates/_macros.html` para contextos server-side.
- Helper JS `acquisitionLabel(t)` em `base.html` (junto com `renderPlayerNameLink`) para JS template strings.
- Aplicar em: `team_detail.html`, `roster.html` (badge inline), `salary_history.html`, `cap_projector.html`, `admin.html` (review_players).

**Pré-requisito:** nenhum.

---

### UX5 — Redesign da Seção Picks em Detalhe de Time
🔲 **Pendente** — Prioridade **Média**

**Problema:** A seção Picks em `/team/<id>` (introduzida em L1, 23/04/2026; intocada por UX1/UX4) renderiza **3 tabelas anuais idênticas** (2026, 2027, 2028) com headers repetidos a cada ano (Round / Origem / Notas). A coluna Origem mostra apenas emojis decorativos + nome do time de origem, a coluna **Notas aparece vazia em todas as ocorrências observadas**, e o layout ocupa espaço vertical significativo com baixa densidade informacional. Tipicamente 3 linhas por ano (Rd1, Rd2, Rd3), 3 anos → 9 linhas úteis espalhadas em 3 tabelas com 3 headers repetidos.

**Referências:** observação visual pós-UX4 (commit `a10fcb6`, 24/04/2026).

**Escopo candidato (a fechar na F1 de UX5):**

Várias direções possíveis, não mutuamente exclusivas:

- **(a) Reestruturação de colunas** — avaliar se Origem e Notas devem continuar como colunas separadas, ou consolidar (ex: "Rd1 via 2024 trade com X"), ou remover campos sem uso (Notas) e adicionar campos com utilidade real (dynasty value da pick, projected_pick, pick number absoluto).
- **(b) Consolidação visual das 3 tabelas** — 1 tabela única com coluna Season + agrupamento, ou grid compacto de cards por round, ou timeline horizontal por ano. Elimina header repetido.
- **(c) Avaliação do modelo de dados por trás** — a coluna Notas está vazia porque o campo nunca é populado na prática? Se sim, vira débito estrutural (remover da UI + avaliar no model). Se populado em casos específicos, documentar e usar.
- **(d) Mudança de paradigma** — tabela → cards ou grid estilo "pick chip" (reusar `.pick-chip` existente do Trade Manager), com seleção visual densa e clickability pra propor trade.

F1 de UX5 mapeia estado atual (frequência de uso de Notas, payload do handler, infra reusável) e decide escopo concreto.

**Infra relacionada reusável:**
- `dynasty_value` por pick já canonizada em **T2-FIX-2** (`/api/picks` pré-resolve via backend). Se UX5 exibir valor dynasty inline, caminho já limpo.
- Classe `.pick-chip` existente (usada em Trade Manager e em M9 grid de picks).
- Helper `pick_sleeper_id` + `resolve_asset_value` canônicos em `dynasty_values.py`.

**Relação com outros items:**
- **Independente de UX2** (PT-BR em outras telas) e **UX4-b** (restauração ESPN+Projeção em roster).
- **Pode impactar contrato do endpoint/handler** (`/team/<id>` em `routes/league.py`) se a F1 decidir adicionar `dynasty_value` ou outros campos derivados ao payload de picks.
- **Sem conflito com UX4** — UX4 redesenhou a seção Roster em `/team/<id>`; UX5 toca seção diferente (Picks) da mesma página.

**Pré-requisito:** nenhum bloqueante.

---

### UX6 — Revisão da Largura Máxima do Container Global da Aplicação
🔲 **Pendente** — Prioridade **Média**

**Problema (sintoma observado):** Análise visual das páginas do Fantasy Manager (24/04/2026, pós-UX4-b) identificou que o conteúdo principal (roster, cap breakdown, picks, trades, etc.) fica espremido no centro da viewport com **margens laterais significativas** — em monitor de ~1920px de largura, ~700px ficam como ar lateral (~350px em cada lado). Referências externas modernas (FantasyPros, apps de produtividade) aproveitam largura maior da viewport em monitores wide.

**Referências:** commits UX4 (`a10fcb6`), UX4-b (`e495453`).

**Escopo (a fechar na F1 de UX6 como investigação aberta):**

- **F1 — diagnose da causa real** (sem presumir): mapear qual conjunto de propriedades CSS do wrapper/container global (incluindo, mas não limitado a, `max-width`, `padding`, estrutura de grid, flexbox, ou wrappers aninhados) produz o comportamento observado. Identificar o(s) seletor(es) envolvidos em `base.html`, `static/style.css`, ou outros. Medir valores atuais. Não assumir qual é a causa antes de inspecionar.

- **F1 — mapeamento cross-tela:** percorrer as 12+ telas (roster, detalhe de time, trades, cap_projector, admin, league hub, picks, auction, offseason, player detail, salary history, salary) e avaliar por tela:
  - Qual largura útil atual ocupa e qual faria sentido
  - Se há componentes com largura fixa (ex: modais, cards centralizados) que poderiam quebrar com mais espaço horizontal
  - Se tabelas densas (cap_projector com 10 colunas, admin review) ganhariam com mais largura

- **F1 — opções com trade-offs:** após identificar a(s) causa(s) real(is), propor caminhos de correção com prós e contras. Não pré-selecionar solução — owner decide entre opções mapeadas.

**Impacto cross-tela:** afeta **todas as páginas do app**. Risco de regressão em layouts específicos que implicitamente assumem a largura atual. F1 precisa mapear amplamente.

**Relação com outros items:**
- **Independente de UX4-c** (densidade localizada em `/team/<id>` e `/`), **UX5** (Picks), **UX2** (PT-BR).
- **Pode reduzir ou eliminar** necessidade de alguns aperfeiçoamentos localizados se liberar largura horizontal suficiente — ex: pressão no colgroup (UX4-c frente 3) pode diminuir se a tabela ganhar mais espaço horizontal.
- **Ordem decidida pelo owner:** UX4-c primeiro, UX6 depois.

**Riscos:**
- Componentes com largura fixa (cards, modais, filtros centrados) podem ficar visualmente desbalanceados com container mais largo — precisa mapear na F1.
- Tabelas longas (cap_projector) podem ganhar com mais espaço mas também podem virar "parede de dados" difícil de scanear — validação visual empírica pós-implementação.
- Telas com poucas colunas (admin users, offseason standings) podem parecer vazias/ilhadas em container muito largo. Padding interno ou constraint de tabela específica resolve.

**Pré-requisito:** nenhum bloqueante.

**Observação estratégica:** este é um dos poucos items do backlog com **escopo cross-app verdadeiro**. Enquanto UX1-UX5 tocaram telas específicas, UX6 muda o framing visual de tudo. Por isso F1 merece cuidado extra — investigação aberta da causa antes de propor soluções, mapeamento amplo antes de qualquer F2, e possivelmente prototipagem em 1 tela específica antes de roll-out.

---

### UX10 — Fotos de jogadores desatualizadas
🔲 **Registrado 08/08/2026 (MAN-UX10-UX11-REG)** — Prioridade **Baixa** (cosmético, sem impacto em
dados) — **registro apenas; nenhuma diagnose feita**

**Sintoma reportado pelo owner (08/08/2026):** alguns jogadores exibem a **foto de temporada
anterior**. Exemplo concreto dado pelo owner: **David Montgomery**.

**Por que a prioridade é Baixa:** é cosmético. A **identidade** do jogador no Manager é resolvida
por `sleeper_id` (precedente do incidente "Brown"), então uma foto velha não contamina salário,
contrato, roster nem auditoria. O custo é de leitura: o owner reconhece jogador pela foto, e uma
foto de outro time induz erro de percepção — não de dado.

#### O que a F1 tem de responder ANTES de qualquer fix

⛔ **Não presumir a causa.** As três hipóteses abaixo levam a correções **diferentes e
incompatíveis**, e escolher errado produz um fix que não muda nada (ou que mascara o problema):

- **(a) cache** — a URL do CDN está **correta**, e o que serve imagem velha é cache (do navegador
  ou do próprio CDN). Fix seria de invalidação/cache-busting, **não** de construção de URL.
- **(b) URL construída com componente desatualizado** — algum ponto do Manager monta a URL com
  **temporada ou time** embutido, e esse componente ficou para trás. Fix seria na construção.
- **(c) fonte keyed por algo além do `sleeper_id`** — a imagem é buscada por uma chave que não é a
  identidade canônica. Fix seria de chave, e essa é a hipótese com maior chance de ter irmãos em
  outras telas.

**Pergunta de réplica (obrigatória, no molde das últimas sessões):** **a construção da URL de foto
existe em mais de um lugar — templates, JS, Python?** Se existir, o fix precisa nascer na fonte e
alcançar os outros sítios, ou vira a enésima réplica. A F1 responde antes de propor caminho.

**Método:** o exemplo do owner (David Montgomery) é o **caso-âncora** — a F1 deve começar por ele,
comparando o que a tela pede com o que o CDN devolve, e só então generalizar.

**Cross-refs:** [[UX1]] e [[UX3]] (✅ — foi por ali que as fotos entraram nas telas de roster e nas
telas densas; a construção de URL provavelmente nasceu numa dessas, ver `improvements_archive.md`),
[[UX11]] (mesmo registro, mesma família de "dado de jogador exibido sem fonte declarada").

**Transbordo da UX12-F1 (08/08/2026, MAN-UX12-REFINE): hipóteses (b) e (c) descartadas por
evidência.** A Q1 da diagnose do [[UX12]] (evidência no `improvements_archive.md`, seção UX12)
mapeou a construção da URL de foto de jogador: existem **exatamente 2 construtores,
deliberadamente espelhados** (macro server `player_photo` em `_macros.html:28-35` + helper JS
`renderPlayerPhoto` em `base.html:275-281`, cada um documentando o outro como contraparte), ambos
com a mesma URL `sleepercdn.com/content/nfl/players/thumb/<sleeper_player_id>.jpg` — **keyed só
por `sleeper_player_id`, sem componente de temporada nem de time**. Logo: **(b)** não tem
componente a estar desatualizado e **(c)** a chave é exatamente a identidade canônica — as duas
hipóteses ficam **sem mecanismo no lado do Manager**. Também responde a pergunta de réplica:
zero construção inline fora dos 2 helpers (os `sleepercdn.com/avatars/…` restantes são avatar de
**owner**, família distinta). **Sobra a hipótese (a)** — cache (navegador/CDN) ou o próprio CDN
do Sleeper servindo thumb velho — que não é corrigível por construção de URL; a F1 residual
deste item é confrontar o caso-âncora (David Montgomery) com o que o CDN devolve hoje.

---

### UX13 — Timeline exibe `event_type` cru `contract_year_correction`
⚠️ **CORRIGIDO DE CARONA 18/08/2026 (MAN-OFF26-32-F2, commit `96a2c46`) — aguardando
conferência em produção.** Registrado em 08/08/2026 (MAN-O2-B1-DONE) — Prioridade **Baixa** —
**display de 1 linha, causa evidente, sem diagnose; candidato a carona** em qualquer sessão que
toque os templates — e foi assim que fechou: a correção do [[OFF26-32]] grava esse `event_type`
~20 vezes, o que tornou o rótulo cru visível o bastante para pegar carona no mesmo diff.

#### Correção (18/08/2026, dentro da MAN-OFF26-32-F2)

Os **dois** dicionários (réplica declarada) ganharam a chave, em `EVENT_LABELS` **e** em
`EVENT_BADGES`: `contract_year_correction` → *"Correção de ano de contrato"* (`tag-review`).
**De carona da carona**, entrou também `review_approved` (escrito pelo approve do [[M2]],
[admin.py:1163](routes/admin.py#L1163)) → *"Revisão aprovada"* — era o **outro** `event_type` que
o código escreve e a timeline exibia cru; nenhum outro ficou de fora (varredura dos
`event_type=` do código contra as chaves dos dicionários).

**Verificação além do unit test:** a página do jogador foi **renderizada de verdade** (app servido
contra a cópia do ensaio, sessão injetada no molde da sonda [[O7]], Chromium) — a timeline do
Caleb Williams exibe o badge **"CORREÇÃO DE ANO DE CONTRATO"** no lugar da string crua. Gate
visual [[O7]] **exit 0**.

⛔ **A réplica continua sendo réplica** — unificar os dicionários segue sendo outro item. O que
mudou é que agora existe **teste que falha se os dois divergirem** (`off26_32_fix_test.py`,
`TestRotulosDaTimelineUX13`), incluindo a guarda de que `EVENT_LABELS` e `EVENT_BADGES` cobrem o
mesmo conjunto de chaves.

**Sintoma (visto pelo owner no smoke do Batch 1 do [[O2]]):** na Timeline do perfil do jogador,
eventos de correção de `contract_year` aparecem com a string crua `contract_year_correction`,
enquanto todos os demais eventos têm label PT-BR + badge.

**Causa (evidente — por isso sem F1):** o `event_type` é escrito por
`contract_year_correction.py` (porta canônica do OFF26-20-FIX, `EVENT_TYPE =
"contract_year_correction"`), e a chave **não existe** nos dicionários `EVENT_LABELS`/
`EVENT_BADGES` dos templates — o render cai no fallback `EVENT_LABELS[e.event_type] ||
e.event_type`.

**Superfície do fix (2 sítios, réplica declarada):** `templates/player_detail.html` e
`templates/salary_history.html` — o dicionário do primeiro é **cópia declarada** do segundo
("Labels e badges — copiados do salary_history", comentário no próprio template). O fix de uma
linha entra **nos dois**; se um dia os dicionários forem unificados, é outra conversa (e outro
item — não este).

**Cross-refs:** [[O2]] (onde o sintoma apareceu), OFF26-20-FIX (quem escreve o evento).

---

### UX14 — Time NFL de dropado com fallback no pool
🔲 **Registrado 10/08/2026 (MAN-ARC-BUSCA-DONE)** — Prioridade **Baixa/Média** — **registro
apenas; nenhuma diagnose feita**

**Sintoma (visto pelo owner no smoke do M21-A, 10/08):** o perfil do **Darren Waller** exibe
`🏈 —` — `Player.nfl_team` está **vazio** no banco, porque o sync só atualiza o campo de quem
está em roster (e só com valor truthy, a ressalva do [[UX11]]). Com FAs agora alcançáveis pela
busca (fatia A do [[M21]]), esse `—` aparece com mais frequência.

**Hipótese registrada (⛔ NÃO arbitrada):** **fallback de LEITURA no pool do Sleeper** quando o
campo local é vazio/dropado — o precedente é o [[O2]], que lê o pool **sem persistir nada**
(`nfl_context.py`, cache F13, sem rede no caminho de página). Se o pool também não tiver time,
`—` é **correto** (FA real na NFL — Waller pode ser exatamente esse caso).

**Questão de réplica OBRIGATÓRIA para a F1:** o fallback entra **na fonte única** mapeada pela
Q1 da UX12-F1 (`Player.nfl_team`, 8 sítios lendo a mesma coluna) ou vira **segunda fonte por
tela**? Se cada tela decidir seu fallback, a réplica que a Q1 refutou nasce aqui.

**Cross-refs:** [[M21]] (a fatia A tornou o sintoma visível), [[UX11]] (a mesma ressalva de
staleness, decidida — não reabrir), [[O2]] (o precedente de leitura do pool), [[F13]] (onde o
cache vive).

---

### UX17 — Paridade da barra de status: roster próprio × detalhe de time
🔲 **Pendente** — Prioridade **Média** — registrado 13/08/2026 (MAN-L3-CLOSE-REG),
**registro apenas; nenhuma diagnose feita**

**Problema:** depois do [[L3]], a `/team/<id>` passou a mostrar **cap atual, resto atual, cap
projetado (com PROV), resto projetado, dynasty, ativos, IR e quebra por posição**. A tela do
**próprio roster** (`/`) segue com **salário usado, restante e %** — mais pobre justamente na
tela que o owner mais abre, e sem a grandeza de planejamento que motivou o L3 inteiro.

**Objetivo:** a mesma riqueza no roster próprio, sem criar uma segunda definição de nada.

**Perguntas que a F1 tem de MEDIR (⛔ não herdar premissa):**
1. **A barra do detalhe é macro compartilhável ou markup próprio?** — a [[L3]]-FIX-UX derrubou
   exatamente essa classe de premissa: o prompt afirmava que a macro do card era compartilhada com
   o `/team/<id>`, e **não era** (os dois usos eram os dois ramos do gate). Medir antes.
2. **O render de `/` já dispõe dos dados ou precisa invocar `compose_budget`?** — e **a que custo
   de query**: hoje `/` **não** consulta `ESPNImportLog` (selo PROV) nem `rollover_done` (gate). No
   [[L3]] o gate custou **+2 queries** por render, e o mesmo preço se repetiria aqui.
3. **Gate de fase e tags de provisoriedade valem idênticos?** — a resposta esperada é sim (mesma
   grandeza, mesma semântica), mas é decisão a registrar, não a assumir.

---

**F1 (13/08/2026, MAN-UX17-F1 — read-only; nenhuma escrita em código):**

**1. Compartilhamento — veredicto: MARKUP PRÓPRIO, zero compartilhamento.** `team-status-bar`,
`status-item` e `status-label` aparecem **exclusivamente** em `templates/team_detail.html`;
`_macros.html` tem **8 macros e nenhuma** de barra de status. O `/` usa **outra família de
classes** (`cap-bar-wrap` / `cap-bar-labels` / `cap-bar`, em `roster.html`), que compartilha só o
`.cap-bar` com o `cap_projector`. ⇒ **a paridade exige CRIAR o compartilhamento** (macro nova, no
molde do que o [[UX4]] fez com a linha de roster) — copiar o markup seria a réplica que esta
família proíbe. (A premissa "é macro compartilhável" foi medida, não assumida: a saga [[L3]] já
derrubou exatamente essa suposição uma vez.)

**2. De onde vem cada grandeza — e o que o `/` já tem:**
| Grandeza | Fonte no `/team/<id>` | O `/` já dispõe? |
|---|---|---|
| cap atual | `salary_engine.roster_salary(players)` | ✅ `summary.total_cap` — **mesma fonte única** ([[OFF26-16]]) |
| resto atual | `SALARY_CAP − cap_used` | ✅ |
| cap/resto **projetado** | `routes.salary.compose_budget(players)` | ❌ — mas **0 query** (os players já estão carregados) |
| selo **PROV** | `ESPNImportLog(season+1, status="final")` | ❌ — **+1 query** |
| **gate** de fase | `_projection_open()` → `get_config("rollover_done")` | ❌ — **+2 queries** |
| dynasty | `resolve_asset_value` sobre `dv_map` | ✅ **já carregado** (`roster.py:82-86`, UX4) |
| ativos / IR | derivação de `is_on_ir` | ✅ `active_players` / `ir_players` |
| quebra por posição | laço sobre `players` | ✅ derivável, 0 query |

**Custo medido (não estimado):** `/` hoje = **15 queries**; com a paridade = **18** (`/team/<id>`
faz 20 e `/league` 19, para calibrar). **+3, todas O(1) — nada por jogador.** Produzir **todas** as
grandezas da barra rica sobre os dados já carregados custou **0 queries** na medição (time do
owner: cap atual $176/$200 · cap proj **$177** · resto proj **$23** · dynasty 31.304 · 18 ativos ·
0 IR · 6 posições).

⚠️ **Achado estrutural — o mais importante desta F1:** `compose_budget` vive em
`routes/salary.py`, que **não importa** roster nem league ⇒ import de topo em `roster.py` é
**seguro**. Mas `_projection_open` vive em `routes/league.py`, que **importa `routes.roster`**
([routes/league.py:15](routes/league.py#L15)) ⇒ `roster.py` importá-lo no topo **fecha um ciclo de
import**. Saídas: **(a)** import diferido dentro da view · **(b)** mover o gate para módulo neutro ·
**(c)** ⛔ reimplementar a regra (= 2ª definição da fase, o que o [[L3]] proíbe). **Escolha
estrutural — do owner/F2, não desta F1.**

**3. Gate e PROV no `/`:** aplicam-se **identicamente** — mesma grandeza, mesma semântica,
pós-rollover o bloco projetado some e as correntes permanecem (é o que o `/team/<id>` já faz).
⚠️ Detalhe que muda o enunciado: **`/` não é "a tela do próprio roster"** — é um **visualizador de
qualquer time** via `?team=` ([routes/roster.py:63-73](routes/roster.py#L63-L73)), com *fallback*
para o time do usuário. A projeção deve seguir **o time exibido** (coerente com o detalhe); só o
banner M1 de cap estourado é que permanece amarrado ao time **do usuário**, por desenho.

**4. O que existe hoje no `/` e a barra rica NÃO tem** (cada um com parecer):
- **`%` de $200 explícito** — no `/team/<id>` o percentual só existe no `title` da barra de
  progresso → **perda não-intencional** se a barra rica for copiada ao pé da letra. Parecer:
  **preservar**.
- **3º nível de alerta no "Restante"** (`text-warn` abaixo de $20; o detalhe só marca negativo) →
  **perda não-intencional**. Parecer: **preservar** — é sinal de planejamento, não decoração.
- **Barra de progresso colorida** — existe nas **duas** (o detalhe ganhou a sua no UX4-c) → **sem
  perda**.
- **Busca/troca de equipe** (`team-filter-input` + dropdown) → **não faz parte da barra**: vive no
  `page-header-right`, região irmã. **Sem perda** — só não confundir uma coisa com a outra.
- **Banners** (M1 cap estourado · Ano 4 · needs_review) e **alerta de IR com nomes** → ficam abaixo
  do header, independentes da barra → **sem perda**.

**5. Premissas × código.** (a) *"a barra do detalhe é macro compartilhável"* → **REFUTADA**
(markup próprio). (b) *"o `/` exibe apenas salary usado/restante/%"* → **confirmada**
([roster.html:24-45](templates/roster.html#L24-L45)), com o adendo de que a barra de progresso e os
**3 níveis de cor** também estão lá e não aparecem na lista do prompt. (c) *"precisaria invocar o
helper de composição"* → **confirmada, e é a parte barata** (0 query); o que custa são gate e PROV.
(d) *"custo de query adicional"* → **quantificado: 15 → 18**. (e) *"tela do próprio roster"* →
**imprecisa**, ver item 3.

**Cross-refs:** [[UX4]] (a **tabela** de roster já convergiu entre as duas telas — este item é o
mesmo movimento para a **barra**), [[L3]] (helper canônico, gate, PROV), [[OFF26-16]] (a régua
única de folha que ambas as telas consomem), [[M17]] (o `/` deriva do usuário logado).

---

### OPS1 — Higiene do working tree local (banco de dev, handoffs soltos, backups pré-O5)
🔲 **Registrado 14/08/2026 (MAN-CLOSE-LOTE-14-08)** — Prioridade **Baixa** —
⚠️ **registro apenas: nenhuma ação de limpeza executada nesta sessão** (nenhum arquivo movido,
apagado ou ignorado)

**Problema:** o `git status` local nunca está limpo. Isso corrói o instrumento de conferência do
fim de sessão — o **diffstat antes do push** — porque o ruído permanente compete com o sinal do
que a sessão de fato mudou.

**Inventário medido (14/08/2026, `git status --porcelain`):**

| estado | arquivo | natureza |
|---|---|---|
| `M` | `dynasty.db` | **banco vivo de dev** versionado; muda a cada boot/sync/teste |
| `M` | `handoff_code_manager_23_04_2026.md` | handoff antigo, editado |
| `??` | `handoff_code_manager_11_06_2026.md` · `_10_07_2026.md` · `_24_04_2026.md` · `_28_04_2026_pt2.md` | handoffs de sessões passadas, nunca commitados |
| `??` | `improvements_backup_pre_O5_2026-08-13.md` · `improvements_archive_backup_pre_O5_2026-08-13.md` | backups pré-[[O5]] (**serviram de controle** do auditor: exit 1 com 83 violações) |
| `??` | `.phantom_board_profile/` | perfil do Playwright do [[OFF26-24]] (dado de browser, não fonte) |
| `??` | `AGENTS.md` | arquivo de instruções não versionado |

**Decidir item a item — três destinos:** `.gitignore` · pasta de archive local · descarte.

⛔ **`dynasty.db` NÃO é caso trivial e não deve ser resolvido por reflexo:** ele é simultaneamente
(a) o artefato consumido pelo `fantasy_optimizer` e pelo `predictor`, (b) o **seed do 1º deploy**
no Render (`init_data.py` o copia para `/data/`) e (c) um banco de dev que muda sozinho. Ignorá-lo
tem consequência **fora deste repo** — é decisão do owner, não higiene.

**O que este item NÃO é:** não é limpeza do disco de produção (o `/data` do Render é outro assunto,
ver a seção de deployment do `CLAUDE.md`) nem revisão geral de `.gitignore`.

**Cross-refs:** [[O5]] (de onde vêm os dois backups), [[OFF26-24]] (o `.phantom_board_profile/`),
[[O3]] (a disciplina de arquivos do backlog, que é o precedente de organização).

**Adendo (21/09/2026, MAN-FLAGS-CICLO-REG-F1) — insumo do handoff cruzado do Optimizer
(OPT-C12-F1, 21/09):**

*Estado do item em 21/09:* **nenhuma F2 foi executada.** O commit `5707ddc` (`MAN-OPS1-REG-F2`) é
o [[OPS2]], colisão de ID de 18/08, e não a higiene. `.gitignore` sem mudança, nenhuma pasta de
archive, convenção não redigida até este adendo. O inventário cresceu: o `git status --porcelain`
de 21/09 soma aos itens de 14/08 `handoff_cruzado_optimizer_26_08_2026.md`, `medir_disputa.py` e
**26 JSONs soltos** (`sheet.json`, `sheet(2).json`, `shee_prelatedropt.json`, `t1/t2.json`,
`tw0`–`tw20.json`, 21-26/08). ⛔ Os JSONs **não foram abertos** pelo Optimizer (as chaves de topo
podem ser nomes de times), e o destino deles é decisão deste item.

*Lição do VACUUM (medida pelo Optimizer):* **`DELETE` não remove conteúdo do binário SQLite.** O
`ensaio_local.db` tem `cut_window_audit` **vazia** e `freelist_count = 0`, e mesmo assim os nomes
de campo do snapshot de corte continuam legíveis no arquivo: o conteúdo apagado fica como resíduo
**dentro das páginas**, fora da freelist. Só `VACUUM` / `VACUUM INTO` reconstrói o arquivo. Vale
para qualquer limpeza deste item que envolva banco (backups e ensaios soltos).

*Cópia de prod fora dos repositórios:* `Fantasy/dynasty_prod_26_08_2026.db` (741 KB, na raiz do
workspace) é adjacente ao inventário e fica fora do escopo formal deste item (não está em nenhum
repo), mas é uma cópia do estado de prod de 26/08.

*Fato positivo (medido pelo Optimizer, só por existência de linhas):* conteúdo de declaração
existe **só** no `dynasty.db` local e na cópia da raiz do workspace, e **todo ele é de janela já
revelada** (late drop 2026, revelado 22/08). O histórico git do `dynasty.db` **nos dois
repositórios está limpo** (16 blobs aqui, 2 lá).

*Convenção entre projetos para o `dynasty.db` local (aceita pelo planejamento em 21/09):* o
`dynasty.db` local passa a receber **cópias SANITIZADAS de produção** geradas pelo pipeline do
Optimizer (C12 de lá, Opção C). Restrições:
- sanitização **nunca sobre o banco vivo**: sempre sobre a cópia de backup (backup API do SQLite,
  `.backup`), no Render Shell, antes de o arquivo sair do servidor;
- depois do `VACUUM`, `PRAGMA integrity_check` e **contagem de tabelas** conferidas **antes** de
  substituir o local;
- substituição com **backup pré-restore nomeado** do local e **troca atômica** (arquivo temporário
  e rename);
- **evitar réplica com janela de urna aberta.**

⚠️ **Ressalva:** a sanitização remove **só conteúdo não revelado**. A decisão pendente sobre o
**seed versionado** (o `dynasty.db` do git, repositório **público**) **não fica resolvida** por
ela: o seed continua levando o que a sanitização preserva (tudo que já foi revelado, e `users`).
Essa decisão é deste item e do owner.

---

### OFF26-25 — O rollover não tem gate mecânico de tabela ESPN definitiva
⚠️ **IMPLEMENTADO 14/08/2026 (MAN-OFF26-25) — ✅ condicionado ao ciclo real** (recusa observada
no preflight de domingo + aceite na segunda, após o import final) — Registrado no mesmo dia
(MAN-DP-PREFLIGHT-1808, auditoria read-only de prontidão) — Prioridade **Alta (18/08)**

**O achado, numa linha:** o único gate do passo 4 é uma **flag manual que não sabe qual tabela
ESPN está no banco**.

```python
# routes/offseason.py:197
{"num": 4, "name": "Season Rollover", "key": "rollover_done",
 "done": rollover_done, "locked": not (lottery_locked and espn_updated)}
# routes/offseason.py:180
espn_updated = get_config("espn_values_updated", "false") == "true"
```

`espn_values_updated` é escrita **em um único lugar** — `confirm_espn`
([offseason.py:653](routes/offseason.py#L653)), o botão *"✅ Confirmar ESPN Atualizado"* do passo
3. O import ESPN **não a escreve** (zero ocorrências em `routes/admin.py`). ⇒ a flag pode estar
`true` desde um import **provisório** de junho, e o passo 4 aparece destravado.

**Por que dói justamente em 18/08:**
1. O rollover lê `player.espn_ref_value` ([salary_engine.py:204](salary_engine.py#L204)) — o que
   estiver na coluna. Com a provisória (≈1.0) a valorização degrada para
   `MAX(prev, floor(0.5×1)) = prev` e o waiver ano 2 vira `floor(0.8×1) = $1`: **roda sem erro e
   produz a folha inteira errada**.
2. É **once-only** (`if step4["done"]` → 400). A definitiva chegando depois **não reprocessa
   nada** — `rollover_done` já é `"true"`.
3. ⇒ o dano é **irreversível pelo app**. A única saída é restaurar o backup.

**A defesa que existe hoje é disciplina, não mecanismo:** dois `window.confirm()` em
[offseason.html:735-736](templates/offseason.html#L735-L736) — o primeiro pergunta literalmente
*"A tabela ESPN esta atualizada?"* e o segundo lembra do backup. É exatamente a classe que a
diretriz do owner no [[OFF26-23]] rejeita: **ponto de não-retorno não se protege com runbook**.

⛔ **A diagnose já existia e não é achado novo:** o [[OFF26-9]] (✅ 17/06/2026, archive) mediu isso
com todas as letras — *"o rollover **pode rodar sobre ESPN preliminar**… o gate do rollover é
satisfeito por um **checkbox do admin**, agnóstico a qual import (preliminar ou definitivo)
rodou"*. O que ele fez foi **corrigir a redação** (separar timing × qualidade de dado na D8 e no
microcopy). **O poka-yoke nunca foi construído** — e o [[OFF26-23]], que instituiu o princípio,
cercou os três pontos do *import do draft*, não este.

**Fix candidato (uma linha de condição, não um mecanismo novo):** o passo 4 passa a exigir
`ESPNImportLog.query.filter_by(season=current+1, status="final").first()` — **a mesma verdade que
a `/league` já consulta** para decidir o selo PROV ([league.py:138](routes/league.py#L138)). Sem
segunda definição de "definitiva"; o `espn_values_updated` pode continuar existindo como
confirmação humana **somada** ao dado.
⚠️ Decisões que são do owner e **não** foram tomadas aqui: se o gate é recusa dura ou 409 com
`force` explícito (molde do passo 5 do OFF26-23), e o que fazer com uma season sem tabela
definitiva.

**Por que NÃO é bloqueador de 18/08** (avaliado, não assumido): o roteiro do dia já põe o import
antes do rollover; o `--check` equivalente existe (**preview** do rollover em
[admin.py:177](routes/admin.py#L177), read-only, mostra `new_salary` de todos); e o **backup
manual** torna o pior caso reversível. O item é o que sobra **se as três falharem juntas**.

**Cross-refs:** [[OFF26-9]] (a diagnose, archive), [[OFF26-23]] (o princípio + os 3 poka-yokes do
import), [[MAN-METH-REG]] (candidato a baseline: *ponto de não-retorno recusa a inversão*).

---

#### FIX (MAN-OFF26-25, 14/08/2026) — a trava construída, e o furo que o parecer pegou antes

**Decisões do owner sobre o parecer pré-execução**, todas incorporadas: predicado sobre o import
**mais recente**, **helper único** nos 4 sítios (com o [[UX19]] de carona), **recusa dura** sem
`force`, flag manual **mantida** como dupla condição, runbook liberado.

⭐ **O ajuste que mudou a correção, não o estilo — predicado "mais recente" × "existe algum
final":** o enunciado original (*"existe no espn_import_log um import FINAL cuja season é a
alvo"*) tem um furo. `set_espn_value` sobrescreve `player.espn_ref_value` em **toda** importação
([models.py](models.py#L690)); reimportar uma **provisória** depois da definitiva — cenário real,
é o que se faz para corrigir um match na tela de review — devolve o banco ao estado provisório
**enquanto a linha `final` antiga continua no log**. Com o predicado do enunciado, o gate daria
**falso OK**: uma trava que mente é pior que trava nenhuma. Custo do ajuste: um `order_by`.
Coberto por `test_provisoria_DEPOIS_de_final_NAO_qualifica`.

⚠️ **Limite residual, declarado no docstring do helper e NÃO resolvido:** o predicado prova um
**EVENTO** (o import desta season), não o **ESTADO** da coluna que o rollover lê — um import
posterior para *outra* season sobrescreveria `espn_ref_value` sem tocar o predicado. Prova de
estado exigiria varrer `EspnValueStore`/`ESPNValue` da season alvo; decisão do owner foi ficar no
evento. O caso comum (reimport da mesma season) está coberto.

**O que nasceu:**
- **`models.espn_final_import(season)`** (+ `latest_espn_import`, a leitura que o preview usa
  para exibir o candidato mesmo quando ele **não** qualifica). ⛔ Fonte única: a consulta era
  **réplica inline em 2 sítios** da `/league` e teria virado 3ª e 4ª cópias; hoje **5
  consumidores** leem o helper (gate, `do_rollover`, preview, `/league`, `/team/<id>`) — mais o
  `/cap_projector`, cuja consulta inline era byte a byte a mesma leitura.
- **Dupla condição no passo 4** (`_get_step_statuses`): `lottery_locked and espn_updated and
  espn_final`. A flag manual segue sendo o passo 3 do painel, intacta.
- **`espn_gate_message(target_season, log)`** — núcleo **puro** (molde do `rollover_order_gate`),
  traduzindo a recusa em mensagem acionável: o que falta, o status e a data do que **viu**, e o
  caminho (*reimportar com o checkbox marcado*). ⚠️ **`UTC` explícito na data** — achado do
  próprio smoke: o servidor compõe a string e o preview formata o mesmo carimbo no fuso do
  device (M18), e perto da meia-noite as duas telas mostravam **dias diferentes** (28/07 UTC ×
  27/07 21:30 local).
- **Recusa DURA server-side**: 409 `blocked_by="espn_nao_definitiva"`, sem `force` — não há
  cenário legítimo de rodar sobre provisória (se a definitiva atrasa, adia-se o dia). O
  **once-only vem primeiro** na ordem das checagens: rollover já executado recusa por *"já
  executado"*, nunca pela condição nova (pós-rollover a season alvo vira a seguinte, que nunca
  tem definitiva — sem essa ordem a mensagem passaria a mentir).
- **Preview do `/admin`** exibe a tabela candidata (season · DEFINITIVA/PROVISÓRIA · data) e o
  veredito do gate — o último ponto de detecção antes do irreversível.

**Testes — `espn_gate_test.py` (33):** núcleo puro (6), predicado (6, incl. o furo acima e a
fronteira *final de OUTRA season não qualifica*), matriz de 4 células do destravamento (5),
endpoint (6, incl. *recusa não muta nada* e *não existe escape por force*), preview (4), guardas
estáticas (6: season literal por **AST** — não por texto, que dava falso positivo nas docstrings
—, anti-réplica da consulta, fiação do gate no POST, flag preservada, varredura do rollover
intocada). ⚠️ **`late_drop_test` teve a fixture ajustada** (+1 `ESPNImportLog` final): 3 testes
da urna passariam a recusar pelo gate novo e provariam o item errado.

⭐ **Smoke em NAVEGADOR REAL, bidirecional** (condição de push do owner; precedente 10/08, em que
DOM headless não pegou o JS quebrado). App servindo em localhost sobre **cópia** do banco, sessão
injetada por cookie assinado (sem OAuth, sem tocar código):
- **17/17 recusando** — as 3 funções de onclick definidas, zero erro de console, ⭐ **passo 4
  bloqueado COM a flag `true`** (a célula exata do item — o smoke clica o passo 3 **antes** de
  julgar, senão o "Bloqueado" poderia vir da flag velha), POST direto 409 com o payload certo,
  passos 3 e 5 respondendo, preview em PROVISÓRIA.
- **6/6 aceitando** — com a definitiva no log: passo 4 *Pendente*, botão de executar presente,
  preview **verde** com DEFINITIVA e sem menção a bloqueio. ⛔ O botão **não** foi clicado (a
  mutação é coberta pelo teste de endpoint).

**588 testes verdes.** Gate do [[O7]] exercido (o diff toca `admin.html`): **exit 0**.
**Runbook atualizado** (`runbook_urna_late_drop.md`, seção 17→18/08): o checkbox vira passo
explícito e a nota de que **não há tela para promover um import a final** — se esquecer, é
reimportar.

⚠️ **Consequência operacional consciente:** esquecer o checkbox deixou de produzir *folha errada
em silêncio* e passou a produzir *bloqueio duro com instrução*. É a troca desejada — e é por isso
que a mensagem carrega o caminho da solução.

**PROC1 — limitação declarada:** o diff é **Python + template autenticado + docs**; **nenhum
arquivo público mudou**, então a prova por artefato servido **não está disponível** (mesmo caso
da MAN-UX-BID0-F2 que motivou a repriorização do [[PROC2]]). A confirmação do deploy fica em
evidência circunstancial de restart até o [[PROC2]] existir.

---

### UX19 — Selo PROV falso nas grandezas correntes da `/league` pós-rollover
⚠️ **CORRIGIDO DE CARONA 14/08/2026 (MAN-OFF26-25) — ✅ condicionado à observação em 18/08** —
registrado no mesmo dia (MAN-DP-PREFLIGHT-1808) — Prioridade **Baixa** — cosmético, mas
aparece **no dia 18/08** e diz o contrário do que acabou de acontecer

**Mecânica:** o selo é decidido por season-alvo, não por estado do número.

```python
# routes/league.py:138 — idêntico no /team/<id> (:183)
espn_final = ESPNImportLog.query.filter_by(season=season + 1, status="final").first() is not None
... bid_provisional = not espn_final
```

Pré-rollover isso é exato: `season+1` = 2026 é a tabela que ainda vai entrar. **Depois do
rollover** `season` já é 2026, a consulta pergunta por uma tabela de **2027** — que não existe e
nem deveria — e `bid_provisional` volta a `True`.

**Onde isso vira pixel errado:** só na `/league`. O ramo pós-rollover da macro recebe o mesmo
`prov` ([league.html:81-83](templates/league.html#L81-L83)), então **"Bid máximo"** e **"Cap"** —
agora as grandezas **correntes**, derivadas da tabela definitiva importada horas antes — nascem
com a tag *"a tabela ESPN definitiva ainda não entrou"*.

**As duas superfícies vizinhas NÃO têm o defeito** (medido, não suposto):
- `/team/<id>`: os dois selos vivem **dentro** do `{% if show_projection %}`
  ([team_detail.html:52-65](templates/team_detail.html#L52-L65)) ⇒ somem junto com a projeção.
- `/cap_projector`: lê `espn_is_final` **por jogador** do store canônico
  ([salary.py:119](routes/salary.py#L119)); pós-rollover o store da season-alvo está vazio ⇒
  `None`, e o template só marca em `=== false` ⇒ **sem selo**.

⇒ o mesmo estado produz **três comportamentos diferentes** em três telas — e a que erra é a do
planejamento da auction.

**Fix candidato:** a `/league` já sabe se está pré ou pós-rollover (`show_projection`); passar
`prov=False` no ramo corrente resolve sem tocar o gate. Alternativa mais funda (e que também
serviria ao [[L4]]): o selo passar a perguntar *"o número que estou exibindo veio de tabela
definitiva?"* em vez de *"existe tabela definitiva para season+1?"*.

**Cross-refs:** [[L3]] (o card e o gate), [[L4]] (o outro efeito colateral do gate que só fecha),
[[OFF26-25]] (a mesma consulta `status='final'`, usada lá como gate que falta).

---

**FIX (14/08/2026, dentro da MAN-OFF26-25) — fechou de carona, por decisão do owner:**

O helper único do [[OFF26-25]] (`models.espn_final_import`) passou pelos **4 sítios**, e este
item estava exatamente num deles. A correção é a **primeira** das duas alternativas registradas
acima, aplicada na **rota** em vez do template:

```python
bid_provisional = show_projection and not espn_final     # routes/league.py, nos DOIS sítios
```

**Por que na rota e nas duas telas** (e não só o `prov=False` no ramo do `league.html`): o selo
qualifica o número **projetado** — quando a projeção fecha, não sobrou nada de provisório para
marcar. Pôr a regra na rota faz as duas telas responderem **a mesma coisa à mesma pergunta**; o
`/team/<id>` já se protegia por acidente de template (o `{% if show_projection %}` em volta), e
agora se protege por semântica.

⛔ **Não foi tocado** o predicado do selo (*"existe tabela definitiva para season+1?"*) — a
alternativa mais funda registrada acima, que perguntaria pela procedência do número exibido,
segue em aberto e é parente do [[L4]].

**Verificação:** `cap_projetado_test` (27) verde — inclusive as guardas de fase que já cobriam o
par pré/pós-rollover — e gate visual do [[O7]] exit 0. **Falta a observação em 18/08**, no dia em
que a projeção efetivamente fecha: mesma janela do [[OFF26-25]].

---

### UX21 — Página do lottery sem porta de entrada a partir do board de picks
🔲 **Registrado 17/08/2026 (MAN-LOTTERYLINK-REG)** — Prioridade **Baixa** — **registro apenas;
nenhuma direção arbitrada, nenhuma mudança de código**

**Problema:** `/picks/lottery/<season>` é uma tela **rica** — a ordem linear do Round 1, o pool de
bolinhas, o hash de auditoria e o histórico de re-runs (a camada do [[M8]], construída para que o
sorteio seja **verificável por qualquer owner**) — e **não tem link de entrada**. Os únicos acessos
são pelo `/offseason` (admin) e por quem já souber a URL. ⇒ a tela existe para dar **transparência
pública** e depende de conhecimento privado para ser alcançada.

⚠️ **A assimetria é medida, não suposta:** a tela de auditoria tem *"← Voltar ao Picks"*. **O
caminho de volta existe; o de ida, não.**

**Origem:** achado da **F1 do [[UX20]]** (relatório no `improvements_archive.md`), que o classificou
como *"órfão já existente"* — anterior ao redesenho, não criado por ele. Ficou **deliberadamente
fora do escopo**: a candidata **(c)** da F1 previa fechá-lo, e o owner escolheu a direção **(e)**,
que não o inclui. O fechamento **MAN-UX20-DONE** registrou a pendência explicitamente para que ela
não sumisse junto com o item concluído — este registro é o desdobramento disso.

**Escopo candidato — ⛔ NÃO arbitrado (a forma é decisão de implementação):**

- Candidato natural: o **cabeçalho do Round 1** do board. ⭐ A infra **já existe e já nomeia o
  destino** — o F2 do [[UX20]] criou o cabeçalho por round e o rotulou *"Round 1 · Sorteio
  (lottery)"*. Transformar esse rótulo (ou um ícone ao lado) em link para a auditoria **da season
  exibida** é o menor movimento possível.
- Outras formas não descartadas: atalho no rodapé do card de odds (que já fala do sorteio), ou
  entrada pelo menu. **A escolha não é feita aqui.**

⏳ **Timing — consideração do owner (17/08/2026), registrada:** implementar **quando o link tiver
destino vivo**. O lottery de **2026 perde relevância no rollover**, e o de **2027 só nasce com o
próximo sorteio** — um link agora apontaria para uma tela que a temporada acabou de tornar
histórica. **Sem prazo.** ⇒ o gatilho natural é o board voltar a exibir uma season **com lottery
travado** (a mesma janela em que o [[UX20]] tinha sintoma observável).

**Relações:**

- **[[UX20]]** ✅ — origem do achado (F1) e do registro (fechamento); ambos no
  `improvements_archive.md`. ⭐ O **cabeçalho por round** que o F2 criou é a **infra natural** deste
  link: o item nasceu mais barato do que era quando foi achado.
- **[[M8]]** — a página do lottery e a auditoria que ela expõe; **[[M15]]/[[M15-FIX]]** (os pesos e a
  legenda de odds que a mesma tela consome), **[[M16]]** (o lottery define só o R1 — que é
  exatamente o recorte da tela órfã).
- ⛔ **Não confundir com [[UX5]]** (densidade da seção Picks do `/team/<id>`) nem com o problema de
  **ordem** que o UX20 resolveu: aqui não há defeito de leitura nem de dado — é **alcançabilidade**.

---

### MAN-AUTH1 — Login OAuth não oferece seletor de contas Google (usuário com sessão Google não-cadastrada cai em 403 sem saída)
⚠️ **F2 implementada 17/08/2026 (MAN-AUTH1-F2, direção A+C do owner) — validada em localhost;
smoke de produção PENDENTE** (gate [[PROC1]]; o smoke real é o próprio Murilo, no PC do trabalho,
vendo o seletor). Registrado 17/08/2026 (MAN-AUTH1-REG) · F1 17/08 (MAN-AUTH1-F1, read-only) —
Prioridade **Média** — categoria **UX/auth**

> **Leitura desta seção:** o texto abaixo é o **registro original**, preservado como estava (a
> descrição do sintoma, que continua correta). O que a **F1 mediu** e o que a **F2 construiu** vêm
> **depois dele**, nas duas seções ao final — inclusive as premissas que a medição **refutou**.

**Sintoma (relato do owner da liga — Murilo, por WhatsApp, 17/08/2026):** no PC do trabalho, o
clique em login **não exibe o seletor de contas do Google**. O Google autentica **automaticamente**
com a conta ativa naquele navegador — o email **corporativo**, que não está cadastrado na liga — e
o app responde **403**. O usuário **nunca chega a escolher** a conta certa.

**O beco sem saída:** o `/logout` do app **não altera o comportamento** — ele encerra a **sessão
Flask**, não a **sessão Google do navegador**. Reentrar no login reautentica **a mesma conta
errada**, e o ciclo se repete. Não há, na tela do 403, caminho oferecido para trocar de conta.

**Workaround em uso hoje:** **aba anônima** (navegador sem sessão Google ativa ⇒ o Google volta a
pedir a conta). Funciona, é do usuário e não do app — não é solução.

**Natureza:** **bug de UX de autenticação**, não de permissão nem de cadastro. A conta correta
**existe** na tabela `users` e o `@login_required`/403 está fazendo exatamente o que deve fazer
com uma identidade desconhecida — o defeito é que o fluxo **não dá ao usuário a chance de se
identificar com a conta certa**, e depois **não oferece saída**. Fluxo afetado: autorização Google
OAuth (OpenID Connect via `authlib`), a camada do [[X1b]].

**⛔ Nada aqui foi conferido contra o código — é o trabalho da F1, que é obrigatória antes de
qualquer F2.** Perguntas que a F1 deve responder **medindo**, no espírito do [[MAN-METH-REG]]:

1. **Como o pedido de autorização é montado hoje** e o que ele diz (ou não diz) ao Google sobre
   escolha de conta — o comportamento observado é consistente com "o Google reusa a sessão única",
   mas a causa precisa ser lida no código, não suposta.
2. **O que a tela do 403 oferece** ao usuário não-cadastrado: existe alguma ação a partir dali, ou
   é folha morta? (O relato indica que é folha morta.)
3. **Qual é o alcance real do `/logout`** e se há algo que o app possa legitimamente fazer para
   encerrar/renegociar a sessão do provedor — separando o que é do app do que é do navegador.
4. **Réplica:** o login tem **um** ponto de entrada ou mais de um caminho chega ao provedor?
5. **Fronteira:** o remédio pertence ao pedido de autorização, à página de erro, ou aos dois? São
   consertos de custos e riscos diferentes, e a escolha é **do owner**.

**Relações:**

- **[[X1b]]** ✅ — a camada onde o fluxo vive (Google OAuth + Flask-Login).
- **[[X1c]]** / **[[M12]]** — cadastro email↔time: é o que torna a conta corporativa "desconhecida",
  e ⛔ **não é o defeito** (cadastrar o email do trabalho seria contornar, não corrigir).
- **[[F4]]** ✅ — precedente de mexida no fluxo OAuth (callback local); registro de evidência no
  `improvements_archive.md`.

#### F1 — 17/08/2026 (MAN-AUTH1-F1, read-only): o que a medição respondeu

**1. Construção do redirect** — sítio único, [auth.py:58-61](routes/auth.py#L58-L61). O registro do
cliente não passa `authorize_params`, e a chamada não passa kwargs; em authlib 1.6.9
`create_authorization_url` mescla **só esses dois**. Reproduzindo a chamada da linha 61 sem rede, a
URL sai com `client_id · nonce · redirect_uri · response_type=code · scope · state` — **`prompt`
ausente, `login_hint` ausente**. ⇒ hipótese do prompt **confirmada por medição**.

**2. Pontos de entrada** — o redirect é construído em **um** lugar, **zero réplicas**: o único link
do app é [login.html:8](templates/login.html#L8); a URL direta `/login/google` existe sem link; e
todo anônimo é funilado a `/login` pelo `unauthorized_handler` ([auth.py:36](routes/auth.py#L36)).
Nenhum JS inline monta a URL.

**3. O que o 403 exibia** — medido renderizando o template no contexto real: **nenhum email na
página**, **sem link de logout ou de login** (a navbar esconde o menu de usuário para anônimo —
[base.html:94](templates/base.html#L94), [base.html:115](templates/base.html#L115)), e **um** botão:
*"← Voltar ao Início"*. ⭐ **Ciclo de 3 saltos, medido:** 403 → `/` → 302 `/login` → botão →
reautenticação silenciosa → 403. ⚠️ **Achado além da hipótese:** a única frase acionável —
*"fale com o administrador"* — **aponta o remédio errado**, porque a conta do usuário **está**
cadastrada; ele autenticou com outra.

**4. O `/logout`** — `logout_user()` limpa a sessão Flask e marca o `remember_token`; **nada além**.
⭐ Para o rejeitado é **inerte por três motivos independentes**: (a) ele **nunca foi logado** — o
403 retorna antes do `login_user` ([auth.py:76-87](routes/auth.py#L76-L87)); (b) mesmo logado, não
tocaria a sessão Google; (c) **o link nem aparece** para anônimo.

**5. Premissas** — ⛔ **"os 11 owners entram hoje com 1 clique" está DESLOCADA:** `remember=True`
([auth.py:87](routes/auth.py#L87)) + `REMEMBER_COOKIE_DURATION` **default de 365 dias** (nenhum
override em `app.py`) ⇒ o caminho diário do owner recorrente é **zero clique no fluxo OAuth** — ele
entra pelo cookie e **não passa** por `/login/google`. Forçar o seletor só custa no caminho **frio**
(dispositivo novo, cookies limpos, pós-logout, pós-365 dias). ⛔ **Armadilha registrada:** não
encaminhar ao logout do Google — desconectaria **todos** os serviços Google daquela máquina; num PC
de trabalho é dano colateral fora da alçada do app. **A sessão do navegador não é nossa para
encerrar; o que está ao alcance é pedir a escolha.**

#### F2 — 17/08/2026 (MAN-AUTH1-F2): direção A+C do owner, construída

**(A) O pedido de autorização passa a forçar a escolha** — [auth.py:58-66](routes/auth.py#L58-L66),
o sítio único: `authorize_redirect(redirect_uri, prompt="select_account")`.

**(C) O 403 passou a ter nome e saída** — template **próprio** `templates/login_denied.html`
(⛔ o `error.html` genérico **não foi tocado**: segue servindo 404/500 e o `admin_required`). A tela
**nomeia o email rejeitado**, explica em 2 frases que a causa provável é a conta já logada no
navegador, oferece **"Entrar com outra conta"** — que reentra no fluxo e, pela metade A, **abre o
seletor** — e rebaixa o *"fale com o administrador"* ao **caso residual correto** (o email é mesmo o
seu e ainda não foi cadastrado), em nota discreta ao pé.

⛔ **Fora do escopo, por restrição do owner:** contratos de permissão, `unauthorized_handler`,
cookie/duração de sessão, seed de users, qualquer coisa que toque a sessão Google do navegador, e o
[[MAN-AUTH2]] (`next`/deep link — item separado).

**Verificação (localhost, cópia do banco, sem rede — só o que fala com o Google é substituído):**

- **(A)** `GET /login/google` → `302` com **`prompt=select_account`** na query, pela **rota real**.
- **(C)** callback com email não cadastrado → **403** exibindo o email, a explicação e o botão para
  `/login/google`; **nenhuma sessão criada** para o rejeitado; **nenhum** link para logout do Google
  nem para o `/logout` do app (que seria inerte).
- **Caminho feliz intacto:** callback com email cadastrado → `302` para `/`, sessão criada,
  **`remember_token` emitido como antes**; `GET /` autenticado → 200. `404` segue no `error.html`.
- `salary_engine_test` **62/62** ⚠️ (o prompt dizia 48 — a suíte está em 62 desde o [[UX18]]);
  `template_js_test` 3/3; **gate do [[O7]] exit 0** (22s, 4 páginas × 4 larguras).
- ⭐ **A tela nova o gate NÃO alcança** (não há rota que a renderize sem OAuth), então ela foi
  medida **ad-hoc com o mesmo instrumento** (`core.JS_OVERFLOW`, 4 larguras canônicas) — e a medição
  **pegou um defeito**: email corporativo longo **transbordava o documento a 390px** (culpado
  `strong`). Fechado no nascimento (`overflow-wrap:anywhere`); 8/8 medições limpas depois, e as duas
  capturas (390px e 1024px) conferidas a olho.

---

### MAN-AUTH2 — `next` morto no callback OAuth (cheiro de open redirect se populado) + deep link descartado no `unauthorized_handler`
🔲 **Registrado 17/08/2026 (MAN-AUTH2-REG)** — Prioridade **Baixa** — categoria **auth/robustez** —
**registro apenas; nenhuma direção arbitrada, nenhuma mudança de código**

**Origem:** achado de **carona da diagnose [[MAN-AUTH1]]-F1** (sessão read-only, 17/08), na seção
*"achados fora do escopo"*. Não foi registrado na hora porque aquele prompt restringia o escopo ao
item AUTH1 — este registro é o desdobramento, para o achado não se perder no relatório.

**Comportamento 1 — o destino original é descartado.** [auth.py:36](routes/auth.py#L36): o
`unauthorized_handler` manda o anônimo para `/login` **sem carregar o destino**:

```python
return redirect(url_for("auth.login_page"))     # ← sem next=
```

⇒ quem abre um **link profundo** (a página de um jogador, o detalhe de um time, uma proposta de
trade compartilhada) e ainda não tem sessão **perde o destino**: loga e chega na home. ⭐ **Medido
na F1, não deduzido:** `GET /team/1` como anônimo devolve `302` com `Location: /login` — **sem
`next`**.

**Comportamento 2 — o `next` do callback é código morto.** [auth.py:88](routes/auth.py#L88):

```python
next_page = request.args.get("next", url_for("roster.index"))
return redirect(next_page)
```

O parâmetro **nunca chega populado pelo fluxo real**: quem chama `/auth/callback` é o **redirect do
Google**, e ele carrega `code`/`state` — não um `next` nosso. ⇒ o `.get()` cai **sempre** no default
`roster.index`, e o ramo que lê a query string é **inalcançável**. ⚠️ **A parte que não é só
higiene:** se algum dia esse parâmetro passasse a chegar (alguém "consertando" o comportamento 1 da
forma óbvia), ele seria consumido **sem validação** — `redirect()` aceita destino **absoluto e
externo** ⇒ **cheiro de open redirect**. Hoje é inofensivo **porque está morto**; o risco nasce no
momento em que alguém o ressuscita sem guarda.

⭐ **Os dois comportamentos são a mesma cadeia partida ao meio:** o lado que **deveria produzir** o
destino não produz, e o lado que **consumiria** o destino existe, sem validação, sem consumidor.

**Natureza dupla — as metades são independentes e podem ser decididas separadamente:**

1. **Higiene (não muda comportamento observável):** ou o `next` do callback sai, ou ganha
   **validação defensiva** de destino relativo. Fecha o cheiro de open redirect **antes** de existir
   um consumidor — que é a única hora barata de fechar.
2. **Decisão de produto (opcional, é do owner):** restaurar o **deep link ponta a ponta** (o handler
   carrega o destino, o fluxo o preserva pelo `state`, o callback o consome **validado**) **×**
   assumir a **home como destino fixo** e apagar o resto. ⛔ **Não arbitrada aqui.** Nota de
   dimensionamento: o deep link só é sentido no caminho **frio** — a F1 mediu que o owner recorrente
   entra pelo `remember_token` (365 dias) e nem passa por essa cadeia.

**Relações:**

- **[[MAN-AUTH1]]** 🔲 — mesma diagnose de origem e **mesmo arquivo**, ⛔ **problema diferente**:
  lá é *quem* entra (conta errada, sem seletor, 403 sem saída); aqui é *para onde* vai quem entrou.
  Se as duas forem executadas juntas, o fluxo é tocado uma vez só — mas **nenhuma depende da outra**.
- **[[X1b]]** ✅ / **[[F4]]** ✅ — a camada e o precedente de mexida no callback (archive).
- **[[T1]]** — as **propostas de trade compartilháveis** (URL por UUID) são o caso de uso em que o
  descarte do destino mais aparece: link mandado ao outro owner, que loga e chega na home.

---


### OFF26-28 — `/auction` carimba season 2025 hardcoded no cliente (4 campos + `now_year` órfão)
🔲 **Registrado 18/08/2026 (MAN-OFF26-24-REG)** — Prioridade **Alta**, prazo **antes de 24/08**
(a FA auction será REGISTRADA pelas portas do `/auction`) — achado irmão da F1 do [[OFF26-26]]
(⚠️ o "OFF26-26" do prompt de registro colidia com este incidente; ID de backlog = **28**)

**Sintoma:** o backend das 4 portas do `/auction` tem o default correto
(`get_current_season()` — [auction.py:37](routes/auction.py#L37) etc.), mas **o cliente sempre
envia a season explícita**, e ela nasce 2025 em quatro sítios do template:
[auction.html:88](templates/auction.html#L88) (`value="2025"` no rookie), [:170](templates/auction.html#L170)
e [:190](templates/auction.html#L190) (fallbacks `|| 2025` no JS), [:215](templates/auction.html#L215)
(excel: `season: 2025` fixo) — e o campo FA ([:49](templates/auction.html#L49)) usa
`{{ now_year if now_year else 2025 }}` com **`now_year` nunca passado pela rota**
([auction.py:15-20](routes/auction.py#L15-L20)) ⇒ renderiza 2025 também. Como o valor do cliente
sempre chega, **o default correto do servidor nunca é usado**.

**Consequência se não corrigido até 24/08:** todo registro do leilão carimba
`contract_start_season`, `SalaryHistory.season` e `AuctionLog.season` como **2025** — a mesma
classe de dano do [[OFF26-27]], por outra porta, e em massa (todos os arremates).

**Fix candidato (⛔ não arbitrado):** a rota passar `now_year=get_current_season()` + os 4 sítios
do template lerem a variável (e o fallback JS cair para o valor do campo, não para literal).
Enquanto não sai o fix, mitigação operacional: **conferir o campo "Temporada" = 2026 antes de
cada registro** — mas é disciplina, a classe que os poka-yokes da semana rejeitam.

**Relações:** [[OFF26-27]] (mesma família — fonte de season estagnada; lá constante de módulo, cá
literal de template), [[OFF26-3]]/[[OFF26-11]] (o caminho alternativo de registro — importador da
fantasma — que NÃO tem este defeito e é o plano A de 22-24/08; o `/auction` é o fallback manual).

---




### UX24 — Colunas "Proj `current+1`" do roster e do detalhe de time pós-rollover
🔲 **Registrado 18/08/2026 (carona da F1 do [[UX23]], conforme instrução do prompt do F2)** —
Prioridade **Baixa**

**Sintoma:** [roster.html:130](templates/roster.html#L130) e
[team_detail.html:123](templates/team_detail.html#L123) exibem a coluna
`Proj {{ g_current_season + 1 }}` — pós-rollover, **"Proj 2027"**, com a mesma semântica vazia que
o [[UX23]] diagnosticou no projector (re-projeção do salário já valorizado contra a mesma tabela
ESPN ⇒ Δ≈0 na maioria das linhas). Mesma família, superfície diferente; **menos grave** — é coluna
informativa de tabela, não ferramenta de decisão de auction.

**Candidato natural (⛔ não arbitrado):** as mesmas peças do UX23 — `planning_target_season()` já
existe como fonte única; em modo corrente a coluna se esconde ou se rotula. Fica para depois da
janela (a coluna não bloqueia nada em 20-24/08).

**↔ Cross-ref (11/12/2026):** [[C2]] (horizonte de contratos no cap projector) — mesma família de
projeção por fase (questão 6 da F1 do C2).

---

### OPS2 — Freeze administrativo de sync (janela de operação manual no Sleeper)
⚠️ **Implementado 18/08/2026 (MAN-OPS1-REG-F2) — o smoke de prod é o PRÓPRIO uso de hoje**
(congelar antes de o co-admin iniciar a operação) — Prioridade **Alta** (uso imediato)

> ⚠️ **Nota de ID:** o prompt veio como `MAN-OPS1-*`, mas **OPS1 é a higiene do working tree**
> (registrado 14/08). Nasceu **OPS2** — mesma regra de dedupe de sempre ([[O3]]).

**Problema:** operação manual em curso nos rosters do Sleeper (draft replay do OFF26-30 para
consumir as picks 2026): entre os drops e o complete, os rosters ficam **transitórios** — um sync
nessa janela fotografaria os 36 como dropados, sujando folha e keeper sheet na semana de cortes.
O botão é restrito a 3 admins, mas a lição [[OFF26-23]] vale: **o sistema recusa; não se depende
de disciplina.**

**Mecanismo (escopo mínimo, decisões do prompt honradas — sem TTL, sem agendamento, sem
auto-destrave):**

- **Flag** `sync_frozen` em AppConfig (molde das season flags; zero schema).
- **Guarda-helper única** `sync_sleeper.sync_freeze_reason()` — consultada pelas **duas entradas
  de motor**: [run_sync](sync_sleeper.py) recusa **antes de qualquer I/O** (nenhuma chamada de
  rede, nenhum SyncLog — a recusa não fotografa nada) e [_sync_trades](sync_sleeper.py), porque o
  **backfill de trades chama essa função direto**, sem passar pelo `run_sync` — porta mapeada e
  coberta pelo MESMO helper. ⛔ Nenhuma rota replica a checagem.
- **Portas cobertas:** botão da navbar (`POST /api/admin/sync` → **409** com mensagem acionável —
  *"…Destrave no painel /admin (card Sleeper Sync)"* — que o banner existente já exibe),
  backfill de trades (payload `frozen`, nada executa) e o boot do `app.py` (dormente em prod;
  degrada gracioso com payload de zeros). Não existe sync agendado — mapeado, nada mais a cobrir.
- **Toggle:** `POST /api/admin/sync_freeze` (`@admin_required`) + card do `/admin` com estado 🧊
  visível e botão Congelar/Destravar (decisão de menor atrito: o card de sync que os admins já
  usam; a navbar recusa com a mensagem, sem indicador novo).
- **Zero efeito fora do sync:** trades, telas e APIs de leitura intocadas; destravado, o
  comportamento é byte-idêntico (provado por sentinela: a guarda deixa o sync alcançar a camada
  de rede).

**Verificação:** `sync_freeze_test.py` (6 — recusa pré-I/O com sentinela de rede na 1ª e na 2ª
entrada de motor; destravado-passa; toggle liga/desliga; 409 da porta do botão; 403 sem admin);
smoke com app real sobre cópia: **congelar → botão 409 + backfill frozen + card 🧊 → destravar →
sync roda** (`success=True`). Gate [[O7]] exit 0 (diff toca `admin.html`); `template_js_test` +
suítes verdes.

**Relações:** [[OFF26-23]] (o princípio poka-yoke e o molde flag+endpoint+UI), [[OFF26-30]] (a
operação que estreia o freeze), [[OFF26-2]]/[[OFF26-4]] (as folhas/sheets que o freeze protege de
fotografia suja), [[OPS1]] (colisão de ID — item distinto, higiene do working tree).

---

### REG1 — Pauta de regulamento: FA add × waiver claim na renovação
🔲 **Registrado 19/08/2026 (MAN-SESSION-CLOSE-1908)** — Prioridade **A definir** —
**registro de PAUTA, não de código: a decisão é da liga**

**Origem:** forense [[OFF26-31]]. Hoje `_WAIVER_TYPES` agrupa `waiver / free_agent / fa /
fa_waiver` numa régua só — ano 2 = 0,8×ESPN REF, sem carregar contrato (decisão do owner de
06/08, [[OFF26-20]]). O achatamento do Cam Little foi **essa régua agrupada funcionando como
escrita**.

**A pergunta para a liga:** o regulamento DISTINGUE FA add de waiver claim na renovação? Se
distinguir, a régua precisa de dois ramos (e vira item de código); se não, o agrupamento atual é
a regra e nada muda. ⛔ Nenhuma direção arbitrada — o registro existe para a pauta não se perder.

**Nota de ocorrência (19/08/2026, MAN-WV1-REG-JANELA):** a discussão da liga do mesmo dia
(owner + Rafa + Michel) traz **evidência de que a liga distingue os canais na renovação** — e a
**6.8** oferece o discriminador **em texto**, ao condicionar a valorização a *"virar Free Agent
(ou seja, passar pelos waivers sem nenhum bid)"*. O caso âncora registrado no [[WV1]] (AD
Mitchell, claim 21 dias depois do drop, bid $18) é matéria-prima desta pauta. ⛔ **Nada
arbitrado: o item segue 🔲 e segue sendo pauta da liga** — a nota existe para a discussão de
19/08 não se perder até a reunião.

**Relações:** [[OFF26-31]] (o caso), [[OFF26-20]] (a decisão vigente), [[WV1]] (o mecanismo que
gera os híbridos que a régua achata).

---

### UX27 — Renomear exibição "FA Auction" → "Auction Draft"
🔲 **Registrado 19/08/2026 (MAN-SESSION-CLOSE-1908, com F1-rápida de dimensionamento)** —
Prioridade **Média** (idealmente antes de dom **24/08** — telas do dia do leilão)

**Escopo ESTRITO DE DISPLAY:** telas, banners, painel `/offseason`, runbooks e docs.
⛔ **Identificadores de dado FICAM**: `entry_type`/`acquisition_type` `fa_auction`, os predicados
[[UX23]] (`planning_target_season`) e [[OFF26-29]], e o `salary_engine` — contratos internos
intocados; a mudança é o rótulo que o humano lê.

**F1-rápida (grep, 19/08):** **~42 ocorrências de exibição** fora do backlog — concentradas em
`auction.html` (abas, títulos de card, tooltips, upload Excel), `admin.html` (passo 3 do
offseason), `draft_import.html` (subtítulo), painel `/offseason` e runbooks.

⚠️ **Colisão de vocabulário a resolver no F2:** `auction_draft` é o **Startup Auction de 2025**
(o leilão inicial da liga) — o nome novo do leilão anual de FA não pode embaralhar os dois.
Rotular de forma inambígua é parte do escopo (ex.: "Auction Draft (FA anual)" × "Startup
Auction 2025" onde os dois coexistirem, como na calculadora de aquisição).

**Relações:** [[OFF26-28]] (a mesma tela `/auction` — se o F2 dele sair junto, um diff só),
[[F6]] (precedente de vocabulário canônico: "keeper" removido).

---

### OFF26-32 — Contagem de contrato herdada do pré-drop nos 24 `fa_auction`
🔲 **Registrado 18/08/2026 (MAN-OFF26-25-REG)** — Prioridade **Média** (sem prazo de campanha:
o efeito financeiro só chega na renovação; o display errado, porém, é visível hoje).
✅ **F1 + F2 entregues em 18/08/2026** (parecer + runner `off26_32_fix.py` ensaiado, commit
`96a2c46`) — **o item segue 🔲 porque a EXECUÇÃO é em prod**, quinta **20/08**, pelo owner no
Render Shell, pós-lock da janela de cortes.
⚠️ **ID:** o prompt de registro propunha "OFF26-25", ocupado pelo gate ESPN do rollover
([[OFF26-25]]); próximo livre da família = **32** (mesmo tratamento da colisão do [[OFF26-28]]).

**Problema:** os **24 jogadores do canal `fa_auction`** — dropados e readquiridos no **leilão FA
de 2025** — mantêm `contract_year` contando a partir do contrato PRÉ-drop. Pela regra **6.1** do
regulamento, a reaquisição via leilão abre **contrato novo** (ano 1 em 2025 ⇒ ano 2 em 2026).
É o grupo **(c)** do censo do [[OFF26-20]] (F1B/F1C — T2: canal confirmado 24/24 contra a API;
T3: "contagem errada, salário CERTO"), deliberadamente deixado sem correção quando o FIX de
06/08/2026 corrigiu os 22 do canal `free_agent` — ficou na narrativa como *"sem pressa… efeito
só em 2029"* e **nunca virou item próprio** até o relato do owner em 18/08/2026.

**Caso âncora — Caleb Williams** (startup auction 2024 → drop → readquirido no FA auction 2025):
a player page exibe **"Ano 3/4"** convivendo com **"Início do contrato: 2025"** — a própria tela
expõe a contradição. O timeline mostra *"Renovado pela valorização (Ano 2)"* em S2025: o rollover
de 2025 tratou o contrato como continuação do de 2024.

**O que está CERTO e não deve ser tocado:**
- **Salário** — na trilha de valorização, `max(prev, 0,5 × ESPN_adj)` dá o mesmo número em
  qualquer ano ≥ 2 (achado T3 do [[OFF26-20]]); a contagem errada nunca contaminou o valor.
- **`contract_start_season` = 2025** — correto; é exatamente o que denuncia a contradição na
  tela.

**Impacto real:**
1. **Renovação (pós-ano 4) um ano CEDO** — o contrato fecharia o ciclo em 2028 em vez de 2029,
   com o reset de salário da renovação (`floor(ESPN_adj)`) aplicado na season errada.
2. **Display enganoso HOJE** — "Ano N/4" errado na player page e no roster (é o que o owner
   reportou).

**Caminho previsto (⛔ nunca patch direto):**
- **F1 read-only:** confirmar o estado pós-rollover (a trilha forense do [[OFF26-31]] carimba o
  rollover em 17/08 21:34; o censo é PRÉ-rollover, então a contagem dos 24 deve ter
  incrementado), revalidar a lista dos 24 (drops/trades desde o censo de 05-06/08) e determinar
  o valor-alvo por jogador (abertura 2025 ⇒ ano 2 em 2026).
- **FIX:** reusar a **porta canônica** `contract_year_correction.py`
  (`apply_contract_year_correction` — `Player.contract_year` + `PlayerHistory` atômicos, criada
  no OFF26-20-FIX) e o **molde do runner** `off26_20_fix.py` (lista travada por
  `sleeper_player_id`, guarda campo a campo, idempotência, ensaio local antes de prod).

**Cross-refs:** [[OFF26-20]] (origem do censo, da decisão "sem pressa" e da infra de correção),
[[OFF26-11]] (a classe de dano: contrato errado silencioso), [[OFF26-31]] (carimbo do rollover).

#### F1 (MAN-OFF26-32-F1, 18/08/2026) — read-only: alvo 3→2, e a lista encolhe de 24 para 20

**Proveniência (declarada, porque muda o peso de cada número):** banco **local** aberto em
`mode=ro` — retrato de 06-07/08 (último `sync_log` 06/08 14:45), **pré-rollover**
(`rollover_done=false`) — mais a **API do Sleeper ao vivo** (GETs em `/rosters`, `/users`,
`/transactions/1`). ⛔ **A prod (`/data/dynasty.db`) NÃO foi medida** (exige Render Shell): o
estado pós-rollover lá é *inferido* de três evidências convergentes (o código do rollover, a
trilha do [[OFF26-31]] e o relato do owner). O runner **não foi executado**, nem em `--check`.

**Refutação de premissas ([[MAN-METH-REG]]):**

| premissa do prompt | veredito | medição |
|---|---|---|
| o rollover de 2026 já rodou | ✅ **confirmada em prod**, ⚠️ **falsa no local** | prod: `SalaryHistory` 2026 + `current_season=2026` (é a trilha que o OFF26-31 achou). Local: `rollover_done=false`, Caleb ainda em ano 2 — **todo ensaio parte de estado pré-rollover** |
| os 24 do censo seguem os mesmos | ⛔ **FALSA — a lista mudou** | 4 drops e 3 trades desde 05/08, confirmados transação a transação |
| salário imune ao off-by-one | ✅ confirmada, com evidência nova | `fa_auction` ∉ `_WAIVER_TYPES` ([salary_engine.py:51](salary_engine.py#L51)) ⇒ o ramo dependente de ano nunca dispara |
| a infra de correção serve | ✅ confirmada | porta genérica; o delta é só o runner |

**1. Estado pós-rollover e alvo.** O rollover itera **só `is_dropped=False`**
([offseason.py:757](routes/offseason.py#L757)) e faz `contract_year += 1`. Em prod: os **20
rosterados** estão em **ano 3** ⇒ alvo **3 → 2**. `contract_start_season = 2025` em 29/29 linhas
medidas — o campo **só** é regravado em renovação (`new_yr == 1`), e nenhum dos 24 renovou.
**Caso âncora — Caleb Williams** (id 71, sid `11560`): local `cy=2`, `css=2025`, `fa_auction`, $4,
`needs_review=0`; cadeia `startup 2024 → drop 2025 → fa_auction 2025`, exatamente o relato.

**2. Lista revalidada — 24 → 20.** Saíram por **drop** (API): **Joe Mixon** (05/08), **Keon
Coleman** (07/08), **Brandon Aiyuk** (12/08), **Cooper Kupp** (18/08 10:22 — *pós-rollover*).
Trocaram de time e **seguem no grupo** (6.7, o contrato viaja): Otton, Pittman, Hall, Etienne e
**Kyler Murray** (17/08 22:48 — 1h14 *após* o rollover). Zero `needs_review`, zero
`sleeper_player_id` ambíguo.

**3. Invariante salarial — nenhum salário muda**, hoje nem no próximo rollover. Quatro
verificações independentes: (a) a porta escreve **só** `contract_year` + trilha; (b) o ramo de
0,8×ESPN exige `acq ∈ _WAIVER_TYPES` **E** `next_yr == 2` — a primeira condição já falha para
todo o grupo; (c) 2026→2027 com ano 3 ou 4 cai na mesma `valorization_rule`, que **não lê o
ano**; (d) `project_next_salary` idem ⇒ a coluna PROJ não se move.

**4. Superfícies.** O rótulo "Ano X/4" tem **fonte única** (`Player.contract_display()`,
[models.py:172](models.py#L172)) — corrigido o dado, player page, macro de roster, cap projector,
trades e busca acompanham **sozinhos**. ⚠️ **Seguem enganosos por desenho (decisão do owner: não
reescrever histórico):** a linha 2026 do `SalaryHistory` (gravada pelo rollover com `contract_year=3`
e regra de valorização) e o evento `rollover@2025` rotulado *"Valorização (Ano 2)"* — este último
descreve o contrato **antigo**, anterior ao drop, então é ambíguo, não errado.

**5. Reuso da infra.** `apply_contract_year_correction` serve **sem uma linha alterada**. Delta =
runner novo com guarda **pós**-rollover (o do OFF26-20 esperava a **pré**), `NEW_YEAR=2` e
`event_ref` próprio.

**6. Janela 20-24/08 — nada muda.** `grep` de `contract_year` em `routes/cuts.py`,
`routes/late_drop.py`, `routes/league.py`, `keeper_audit.py` e `keeper_exclusion.py`: **zero
ocorrências**. Keeper sheet, urna, bid máximo e budget operam sobre **salário**. A **renovação**
dispara só no rollover (`next_yr > 4` ⇒ `floor(ESPN_adj)`, ano volta a 1) — sem correção, os 20
chegam a ano 4 em 2027 e **renovam em 2028**; o sintoma antecipado seria o banner "Ano 4 — renovar
ou cortar" um ano cedo.

#### F2 (MAN-OFF26-32-F2, 18/08/2026, commit `96a2c46`) — o runner, e a lista que NÃO congela

**Entregue:** `off26_32_fix.py` (runner one-shot, molde do OFF26-20-FIX) + `off26_32_fix_test.py`
(**34 testes**) + carona [[UX13]]. ⛔ **Zero alteração** na porta canônica, no `salary_engine`, no
schema, no sync ou no rollover.

⭐ **A decisão de desenho — a lista de alvos é DERIVADA AO VIVO, nunca congelada.** O congelado é
o **censo** (quem pertence ao grupo, 24 nomes do [[OFF26-20]]); quem está **rosterado** é decisão
do **Sleeper**, lida por GET no dia da execução.

> ⚠️ **Isto INVERTE, de propósito, o precedente do [[OFF26-11]]** — lá, congelar a lista é
> *requisito de correção* (a sheet viva contaminaria o import com os arremates do próprio leilão).
> **Aqui é o contrário, e pela mesma lógica de fundo: o insumo que envelhece mal é o BANCO.** Em
> 20/08 o `is_dropped` estará atrasado *de propósito* — os cortes acontecem direto no Sleeper
> ([[OFF26-1]] ETAPA2) e pode haver **freeze de sync** ([[OPS2]]). Corrigir contrato de quem
> acabou de ser cortado é escrever em contrato morto. ⛔ **Não "consertar" isto congelando a
> lista**: seria desfazer a proteção achando que se aplica a regra do OFF26-11.
>
> **Prova de que a proteção é real, e não teórica:** no ensaio, **Coleman, Aiyuk e Kupp têm
> `is_dropped=0` no banco** (dropados no Sleeper *depois* do último sync) — **a guarda os
> aprovaria**. Quem os barrou foi o cruzamento ao vivo.

**Segunda porta de exclusão (congelada, esta sim):** os **4 drops de 2026** ficam fora **mesmo se
reaparecerem rosterados** — um re-add abre contrato **NOVO**, e corrigir a contagem do contrato
**morto** produziria exatamente o híbrido que o [[OFF26-31]] documenta (raiz [[WV1]]).

**Os dois poka-yokes** (molde "o sistema recusa, não depende da disciplina", [[OFF26-23]]):
`--apply` **recusa sem backup conferido** (existência + tamanho plausível) e **recusa `--offline`**;
se a API do Sleeper falhar, **não há escrita** — a reação certa é reagendar (o efeito é em 2028).

**Ensaio** — cópia descartável cujo pós-rollover foi **encenado pela mesma função do route**
(`apply_season_rollover` sobre `is_dropped=False`); ⚠️ **proveniência declarada:** prod rolou com a
ESPN **definitiva** e a cópia tem a **local**, então os salários absolutos diferem — o que o ensaio
prova é que a correção **não muda salário nenhum**, o que vale sob qualquer tabela.

| verificação | resultado |
|---|---|
| `--check` | **20/20 elegíveis**, invariante intacto, exit 0 |
| `--apply` | 20 corrigidos; diff da tabela inteira: **20 linhas = exatamente os elegíveis**, só `contract_year` + `updated_at` |
| trilha | 20 linhas `contract_year_correction` com `fix:off26-32` |
| invariante | salário **e** projeção do ano seguinte idênticos em 20/20 |
| idempotência | 2ª passada pula 20/20 pela guarda, **hash do arquivo idêntico** (exit 1 = nada a fazer, não falha) |
| histórico | `salary_history` 244→244 **intacta**; `player_history` **+20** (só a trilha nova) |
| Caleb Williams | **"Ano 2/4"**, início 2025, **$4 igual**, evento novo na timeline |
| suítes | 34 novos + `salary_engine` (54), `contract_year_correction` (20), `cap_regua` (14), `template_js` (3) — verdes. Gate [[O7]] **exit 0** |

**Nota de ocorrência (19/08/2026, fonte MAN-WV1-VERIFY-PROD):** a coorte do [[WV1]] (claims de
waiver fora da janela do drop) e o censo destes 24 são **DISJUNTOS** — verificado **sid a sid**, no
banco local e **confirmado em produção** ⇒ **nenhuma restrição de ordem** entre este runner e um
eventual reparo do WV1; o de 20/08 roda como planejado. ⚠️ **Mas o censo tem membros INVISÍVEIS**:
quem entrou por `fa_auction` em 2025 e depois foi claimado teve o canal reescrito pelo passo 6 do
[[F8]] e **saiu do filtro** — caso provado AD Mitchell (sid 11625, `cy=3` medido em prod). Isso
**não invalida** o runner (o que ele corrige, corrige certo); é **cobertura faltante**, registrada
como [[OFF26-33]].

**⭐ Revalidação pré-execução (MAN-OFF26-32-F1B, 25/08/2026) — 5ª exclusão congelada, alvos 20 → 19.**
O runner ficou **pronto e nunca executado** (zero eventos `fix:off26-32` em prod; a execução de
20/08 ficou pelo caminho na janela de cortes). A revalidação contra prod + API confirmou o runner
**correto como estava, com uma exceção**: **Dallas Goedert (sid 5022)** foi **dropado em 20/08
22:38 UTC** (janela de cortes) e **arrematado no leilão de 24/08 por $3** — ausente da keeper sheet
congelada de 22/08, o que prova arremate e não keeper. Hoje em prod: `cy=1 · css=2026 ·
auction_draft · $3`, **contrato novo e correto**. Entrou no `DROPPED_2026` (**dado + teste, zero
lógica**; 34 → **40** testes). ⚠️ **O dano não se consumaria** — a derivação ao vivo o aprovaria
(está rosterado), mas a guarda da porta canônica o pularia (não satisfaz `cy=3`/`css=2025`/
`fa_auction`): defesa em profundidade. O custo era **execução suja** — `--check` em exit 1
("19 elegíveis ≠ 20 alvos"). ⛔ **O censo dos 24 NÃO mudou** (Goedert segue pertencendo ao grupo; o
que mudou é ser excluído da correção). **A tabela do ensaio acima é registro histórico de 18/08 e
fica intacta** — o esperado da execução em prod passa a ser **19/19**. Achado colateral que
**reforça** a segunda porta: os 4 já congelados **reapareceram todos rosterados** (Kupp/Mixon/
Coleman recomprados a $1 no leilão; Aiyuk por re-add em 25/08 04:21) — a regra "fora mesmo se
reaparecerem" foi exercida 5 vezes. ⚠️ **Dois vizinhos medidos na F1B, FORA deste artefato** (guardas
diferentes): o **contrato-fantasma do Aiyuk** (dropado 12/08 → rollover pulou dropados → voltou por
re-add pós-sync com `cy=2 · css=2025 · $8`, contrato morto) e a **coorte B do [[WV1]], que nunca
rodou** (só existem `fix:off26-20`=22 e `fix:wv1-coorte`=14 em prod). A subcoorte invisível do
[[OFF26-33]] foi dimensionada: **restam ZERO** (3 já corrigidos pelo runner A do WV1, incluindo o
caso âncora AD Mitchell, hoje `cy=2`).

**Runbook de prod (quinta 20/08, pós-lock):** `sqlite3 /data/dynasty.db ".backup
'/data/pre_off26_32_fix.db'"` → conferir o arquivo → `python off26_32_fix.py --check` → `--apply
--backup /data/pre_off26_32_fix.db`. ⚠️ O deploy precisa levar o runner ao servidor antes.

---

### UX28 — Arquitetura das superfícies de time: destino do clique no Hub + quantas telas precisam existir
🔲 **Registrado 19/08/2026 (MAN-UX28-REG — docs-only, zero código)** — Prioridade **Média** —
⚠️ **F2 SOMENTE APÓS 24/08** (gate de calendário, abaixo). Nasce como **investigação de
arquitetura de navegação**, não como troca de link.

**Motivação do owner (19/08/2026):** ao clicar num time no League Hub, a página mais útil de
destino seria o **cap projector daquele time** — a ferramenta onde a decisão da janela (cortes,
bid, cenário) é de fato simulada — e não o detalhe de time atual. Da página de chegada, o owner
quer **três saídas**: (1) voltar ao Hub, (2) propor trade com aquele time, (3) ver o roster
completo do time.

**A questão maior que a conversa expôs — e que é o item de verdade.** Hoje existem **três
superfícies** que exibem informação de time:

| Superfície | Rota | Papel declarado hoje |
|---|---|---|
| Roster | `/` (`?team=`) | tabela de elenco + barra de cap; **a tela que o owner mais abre** |
| Detalhe de time | `/team/<id>` | roster + picks + quebra de cap + projeção ([[L1]]) |
| Cap projector | `/cap_projector` | simulação keep/corte + board de rookies + bid |

O owner questiona **se todas precisam existir** e **qual o papel de cada uma** — inclusive a
possível **aposentadoria do detalhe de time**, cuja sobreposição com o roster vem crescendo a cada
item de paridade. ⛔ **Este registro não arbitra o desenho-alvo**: manter, fundir ou aposentar é
decisão do owner **depois** da F1 de inventário.

**⚠️ Premissas do enunciado × código (medidas no registro, não assumidas):**

1. *"roster principal = tela do próprio roster"* → **imprecisa.** O `/` já aceita `?team=` e
   renderiza **qualquer** time, com fallback para o time do usuário
   ([roster.py:56-73](routes/roster.py#L56-L73)). Logo a sobreposição não é "meu time × outros
   times": são **duas visões de roster por time**. A F1 do [[UX17]] já havia anotado exatamente
   essa imprecisão (item (e) do confronto premissas × código) — **ocorrência repetida, e é parte
   do sintoma que este item investiga**.
2. *"hub → cap projector daquele time"* pressupõe projector **deep-linkável por time** → **hoje
   não é.** `cap_projector_page` ignora `request.args` e pré-seleciona só `current_user.team_rel`
   ([salary.py:59-70](routes/salary.py#L59-L70)); a troca de time é um `<select id="proj-team">`
   client-side ([cap_projector.html:23](templates/cap_projector.html#L23)). A **camada de API já é
   por time** (`/api/cap_projector/<team_name>`, `/budget`, `/rookies`), então falta apenas o
   parâmetro de página + pré-seleção. Pequeno — mas é **código**, não troca de `href`, o que
   **confirma** a leitura do owner de que o item não é trivial (por um motivo diferente do
   enunciado).
3. *"o cap projector acabou de receber o fix de fase da janela"* → **verdadeiro e subdimensionado**:
   o projector recebeu **três** mudanças em 19/08 — [[UX23]] (fase/`planning_target_season`),
   [[UX25]]-b (obrigação de corte viva na barra sticky) e [[UX26]] (badge PROV por contrato
   gravado). É esse acúmulo, e não uma mudança só, que sustenta o gate de calendário.

**F1 — inventário (read-only, sem desenho):** para cada uma das três superfícies, medir
(a) **o que exibe** e quais grandezas são exclusivas dela; (b) **quem a usa** e por qual porta se
chega (Hub, navbar, perfil de jogador, `?team=`, dropdown do projector); (c) **o que se perderia**
se ela deixasse de existir; (d) o **custo de query** de cada uma (a F1 do [[UX17]] já mediu: `/`
= 15, `/team/<id>` = 20, `/league` = 19); (e) o que as **três saídas** pedidas custam em cada
destino candidato (voltar ao Hub · propor trade — precedente [[M14]]/[[UX15]] de pré-seleção por
query param · ver roster completo). Saída da F1 = **mapa + opções com trade-offs**, para o owner
escolher o desenho-alvo.

**⚠️ Conflito de fila a declarar (não resolvido aqui):** [[UX17]] 🔲 (paridade da barra de status
`/` × `/team/<id>`, **com F1 já feita**) e [[UX24]] 🔲 (paridade das colunas "Proj") são
**investimentos em duas superfícies cuja coexistência este item põe em questão**. Se a F1 do UX28
levar à aposentadoria de uma delas, o escopo do UX17/UX24 muda ou desaparece. **Parecer de
sequenciamento (não arbitragem):** rodar a F1 do UX28 **antes** de gastar F2 em UX17/UX24.

**⚠️ Gate de calendário — F2 somente após 24/08.** A janela de auction/trades está em curso
(cortes 20/08, urna 22/08, leilão 24/08) e as três telas envolvidas são exatamente as que os
owners estão usando para decidir. Mexer em navegação no meio disso troca o chão sob o pé de quem
está operando. **A F1 (read-only) pode rodar a qualquer momento.**

---

**F1 (19/08/2026, MAN-UX28-F1 — read-only; nenhuma escrita em código, template, CSS,
runbook ou banco). Inventário das três superfícies. ⛔ Nenhum desenho-alvo arbitrado.**

#### 0. REFUTAÇÃO DE PREMISSAS

**CONFIRMADAS (com adendo material em todas):**
- *"o cap projector pré-seleciona o time do usuário logado"* → **CONFIRMADA**
  ([salary.py:63-66](routes/salary.py#L63-L66): `my_team = current_user.team_rel`; a option
  recebe `selected` em [cap_projector.html:23-27](templates/cap_projector.html#L23-L27)).
  ⚠️ **Adendo não previsto:** com usuário **sem time vinculado** o servidor manda vazio,
  **nenhuma** option fica marcada, e a última linha do script
  (`loadTeam(document.getElementById('proj-team').value)`) carrega o **primeiro time da
  ordem alfabética**. O projector é a única das três telas **sem estado neutro** — o `/` cai
  em "Sem dados" e o `/team/<id>` exige id explícito. Divergência da convenção [[M17]],
  medida e **não corrigida** (fora do escopo read-only).
- *"o roster principal aceita visualizar qualquer time por parâmetro"* → **CONFIRMADA**
  ([roster.py:56-73](routes/roster.py#L56-L73), com fallback robusto e match por nome **ou**
  `owner_name`). ⚠️ **Adendo que muda o peso do achado:** **nenhum link do app emite
  `/?team=`**. O único produtor é o dropdown da própria página
  ([roster.html:153](templates/roster.html#L153)). A capacidade multi-time do `/` existe e é
  **inalcançável de fora da tela** — o que explica por que ela se lê como "meu roster".
- *"o cap projector não recebe time por URL"* → **CONFIRMADA por ausência**: `request.args`
  **não aparece** em `cap_projector_page`; as três ocorrências em `routes/salary.py`
  (linhas 321-323) pertencem ao `salary_history_data`.

**REFUTADA — a dicotomia da pergunta 3 do enunciado** (*"a seleção de time existe na UI ou
só como pré-seleção fixa?"*): **nem uma nem outra — as duas metades da alternativa são
falsas.** Existe seletor na UI (`select#proj-team` com os **12** times) **e** a pré-seleção
**não é fixa** — deriva do usuário logado desde o [[M17]]. O que falta é exclusivamente a
**porta de URL**.

**REFUTADA — a analogia com o `/trades` como padrão seguro** (o enunciado a propõe como
"padrão análogo ao de pré-seleção do `/trades`"): o [[M14]] pré-seleciona por **nome de
time** ([trades.py:71-72](routes/trades.py#L71-L72)) — e o projector inteiro também é
**keyed por nome** (`/api/cap_projector/<path:team_name>`; os `value` do select são nomes).
⚠️ Copiar o padrão literalmente cria um link **identidade-por-string** — exatamente a classe
que o [[S3]] eliminou das picks e que o [[S4]] ainda registra como dívida aberta. O Hub, em
contraste, já linka por **id** ([league.html:45](templates/league.html#L45)). **A escolha
id × nome é decisão de F2, e não é neutra.**

**QUALIFICADA (não refutada):** "três superfícies" está correto como contagem de **telas de
time**, mas não esgota os consumidores do dado de roster — ver item 4.

#### 1. Inventário campo a campo

`A` = `/` ([roster.py:52](routes/roster.py#L52) · `roster.html`) ·
`B` = `/team/<id>` ([league.py:171](routes/league.py#L171) · `team_detail.html`) ·
`C` = `/cap_projector` ([salary.py:59](routes/salary.py#L59) · `cap_projector.html` + 3 APIs)

| Informação exibida | A | B | C | Exclusivo de |
|---|:--:|:--:|:--:|---|
| Avatar + nome do owner | sim | sim | não | — |
| Nome do time no cabeçalho | sim | sim | só no select e no rótulo do board | — |
| Marcador "é o meu time" | 🏆 | tag EU | implícito na pré-seleção | — |
| Troféu campeão / vice | não | sim | não | **B** |
| Record W-L da temporada | não | sim | não | **B** (Hub também) |
| **Points for + Rank** | não | sim | não | **B — único no app** (fora do editor admin do `/offseason`) |
| Folha usada / cap | sim | sim | sim | — |
| Restante | sim | sim | sim | — |
| % do cap em texto + 3 níveis de cor | sim | só barra + tooltip | só barra | **A** (os 3 níveis) |
| Barra de progresso do cap | sim | sim | sim | — |
| Cap projetado + selo PROV | não | sim (gated) | sim (é a tela) | — |
| **Cap por posição (chips $)** | não | sim | não | **B** |
| **Dynasty total do time** | não | sim | não | **B** (Hub também) |
| Contagem Ativos / IR | por posição | sim | não | — |
| Nomes de quem está no IR | alerta | tooltip | não | — |
| **Bid máximo · budget bruto · spots vazios** | não | não | sim | **C** (Hub também) |
| **Roster X/22 + "cortar ≥N" vivo** | não | não | sim | **C** (Hub tem o estático) |
| **Banner de cap estourado do PRÓPRIO time** ([[M1]]) | sim | não | não | **A** |
| **Lista clicável de Ano 4 (renovar ou cortar)** | sim | não | não | **A** |
| **Lista clicável de `needs_review`** | sim | não | não | **A** |
| **Banner de status da tabela ESPN** | não | não | sim | **C** |
| **Avisos over-cap / budget insuficiente / cenário inviável** | não | não | sim | **C** |
| Tabela de roster (9 colunas, macro compartilhada) | sim | sim | tabela própria | — |
| — dynasty por jogador | sim | sim | não | — |
| — aquisição em PT-BR | sim | sim | tipo **cru** | — |
| — agrupamento e contagem por posição | sim | sim | só ordenação | — |
| **— toggle Keep/Cortar + "manter/cortar todos"** | não | não | sim | **C** |
| **— salário projetado por jogador + Δ** | coluna Proj | coluna Proj | sim + Δ | **C** (o Δ) |
| **— selo PROV por jogador** | não | não | sim | **C** |
| **Picks do time por season (origem + via trade)** | não | sim | não | **B** (⚠️ `/picks` já filtra por time — item 6) |
| **Botão "Propor Trade" pré-preenchido** | não | sim | não | **B** (o perfil do jogador também tem) |
| **Botão "← League Hub"** | não | sim | não | **B** |
| **Board de rookies (adicionar ao cenário, busca, filtro)** | não | não | sim | **C** |
| Trocar de time dentro da tela | busca por nome **ou owner** | não | select simples | — |
| Link para a página do jogador | sim | sim | sim | — |

**Leitura direta:** se **B** morresse hoje, sumiriam do app **points_for/rank**, **cap por
posição**, **dynasty total do time**, **picks do time com origem** e as **duas saídas**
(Propor Trade pré-preenchido · voltar ao Hub). Se **A** morresse, sumiriam os **três alertas
de ação** (cap estourado do próprio time, Ano 4, needs_review) e a busca de time **por
owner**. **C não substitui nenhuma das duas:** não tem dynasty, nem picks, nem standings,
nem aquisição em PT-BR.

#### 2. Pontos de entrada (contagem por superfície)

| Superfície | Entradas | Quais |
|---|:--:|---|
| **A** `/` | **7** | navbar desktop "Meu Roster" · navbar mobile · logo `nav-brand` · "← Voltar ao Roster" do perfil · redirect de login (2 sítios em `auth.py`) · páginas de erro 404/500/error · o próprio dropdown (`/?team=`) |
| **B** `/team/<id>` | **4** | navbar desktop "Times ▾" (12 itens) · navbar mobile seção "Times" (12 itens) · **card do Hub** · nome do time no perfil do jogador |
| **C** `/cap_projector` | **2** | navbar desktop "Ferramentas ▾" · navbar mobile |

- **Se B perder a porta do Hub, restam 3 entradas** — e as duas mais fortes (navbar desktop e
  mobile) continuam listando os 12 times, então a tela **não fica órfã**.
- **Nenhum `redirect()` do app aponta para B ou C** — só links.
- ⭐ **C é a superfície mais pobre em entradas do app** (2, ambas de navbar) e a única sem
  nenhum link vindo de contexto (Hub, perfil de jogador, time). É coerente com o pedido do
  owner: a ferramenta de decisão é a mais difícil de alcançar a partir de onde a decisão
  nasce.

#### 3. Chegada com time escolhido — **NÃO**

`cap_projector_page` ([salary.py:59-70](routes/salary.py#L59-L70)) **não lê `request.args`**;
devolve `teams` (nomes) + `my_team` + `target_season`/`mode`. O seletor **existe na UI** (12
opções) e a troca é **client-side** (`loadTeam(value)` → `fetch('/api/cap_projector/' +
nome)`). **Falta apenas** ler um parâmetro na rota de página e usá-lo no lugar de `my_team` —
a camada de dados **já é por time** e **já é acessível a qualquer usuário logado** (as 3 APIs
são `@login_required`, **sem checagem de posse**). ⚠️ A decisão embutida é **id × nome** (ver
refutação acima): o Hub tem `id`, o projector fala `nome`.

#### 4. Réplicas de render

- **Macro compartilhada A+B:** `player_roster_row` + `player_roster_colgroup`
  ([_macros.html](templates/_macros.html)) — **exatamente 2 consumidores**, com as **mesmas 9
  colunas**. O parâmetro `context` já é **quase vestigial** (o próprio comentário do macro diz
  que não afeta o colgroup e que só muda a classe de renewal). Aposentar B **não deixa render
  órfão** — deixa a macro com 1 consumidor.
- **C não é réplica:** monta a tabela em JS com **colunas diferentes**
  ([cap_projector.html:148-180](templates/cap_projector.html#L148-L180)). Não substitui A/B.
- **Gêmeos JS de peça de jogador:** `renderPlayerPhoto`/`renderPlayerNameLink` vivem em
  `base.html` e servem **5** telas (admin, cap_projector, salary_history, trades, busca da
  navbar/modal de trade). Fora do escopo de qualquer aposentadoria aqui.
- **Consumidores do roster que NÃO são telas de time:** `/api/roster/<id>` e
  `/api/roster/by_name` servem `trades.html`, `cuts.html` e `late_drop.html` — são **listas de
  escolha**, não visões de time; nenhum quebra se A, B ou C mudarem.
- **CSS que ficaria órfão se B fosse aposentada:** `.team-detail-*`, `.team-status-bar`,
  `.status-item/-label/-value`, `.pos-chip*`, `.team-cap-progress` — **usados só por
  `team_detail.html`** (verificado por grep em `templates/`), aproximadamente
  [style.css:2154-2300](static/style.css#L2154-L2300).
- ⭐ **Achado colateral — CSS já morto hoje:** `.team-detail-cap-layout`
  ([style.css:2177-2189](static/style.css#L2177-L2189)), `.cap-breakdown-grid`
  ([style.css:2191](static/style.css#L2191)) e `.cap-by-pos-table`
  ([style.css:2209](static/style.css#L2209)) **não são usados por nenhum template** — foram
  substituídos pela status bar do [[UX4]]-c e sobreviveram só na citação de um comentário.
  Registrado como observação; **nenhuma remoção feita**.

#### 5. Interação com a fase — nenhuma divergência por time

`planning_target_season()` (models.py) decide o modo a partir de `rollover_done` + evidência
de `AuctionLog` da season — **grandezas de LIGA, sem nenhum parâmetro de time**. Idem
`_projection_open()`, o gate de A/B. ⇒ **chegar com o time X não muda fase, modo, colunas nem
banner**; o mesmo vale para permissões (as 3 APIs do projector são `@login_required`, **sem
`@admin_required` e sem checagem de posse** — qualquer owner já pode simular qualquer time
hoje, só não tem link para isso).

⚠️ **Duas divergências medidas — comportamento, não fase:**
1. **O cenário de rookies NÃO é reiniciado ao trocar de time.** `scenario` (Set de sids) e
   `keepState` são estado de módulo; `loadTeam()` não os limpa
   ([cap_projector.html:111-131](templates/cap_projector.html#L111-L131)) e o
   `refreshScenario` seguinte posta os `rookie_sids` do time anterior no budget do time novo.
   O board de rookies é **global** (`/api/cap_projector/rookies` não tem parâmetro de time).
   Chegar por URL **não** sofre disso (load limpo); a **troca pelo seletor** sofre.
2. **Sem time vinculado, o projector abre no primeiro time alfabético** (item 0).

Ambas são **observação medida** — sem correção, sem item novo; a arbitragem é do owner.

#### 6. Desenhos-alvo possíveis (⛔ sem recomendação)

**Opção 1 — Hub aponta para o projector; detalhe permanece como parada secundária.**
O card do Hub passa a linkar o projector do time; o detalhe segue vivo pela navbar (2×) e pelo
perfil do jogador. *Custo:* **baixo** — parâmetro de chegada na rota de página do projector, o
`href` do card e as 3 saídas na tela de chegada (voltar ao Hub · Propor Trade, que hoje só
existe em B e no perfil · roster completo). *Prós:* entrega o pedido do owner sem perder
informação; reversível. *Contras:* as três superfícies continuam existindo e a sobreposição
A×B fica **intacta**; B perde sua entrada mais natural e passa a acumular informação exclusiva
(points_for/rank, cap por posição, picks) numa tela menos visitada.

**Opção 2 — Detalhe aposentado, com realocação explícita.**
Realocar: picks → `/picks` (**já tem filtro por time**, hoje só client-side, sem porta de
URL); standings → card do Hub ou `/league`; cap por posição + dynasty total → A ou C; Propor
Trade → A e/ou Hub (o perfil já tem). *Custo:* **médio-alto** — toca `league.html`,
`base.html` (24 links de navbar), `player_detail.html`, `/picks` (para ganhar porta de URL),
mais o CSS órfão (~150 linhas). *Prós:* elimina de vez a duplicidade A×B; **[[UX17]] e
[[UX24]] deixam de existir como trabalho**. *Contras:* é a opção que **perde informação por
silêncio** se a realocação não for completa — exatamente a lição do [[UX4]]-b; e exige decidir
onde vivem standings de time, que hoje não têm outra casa.

**Opção 3 — Fusão A+B numa superfície única de time; projector como ferramenta separada.**
Uma só tela de time (identidade única de URL), com "Meu Roster" virando o caso particular do
time do usuário; o projector ganha chegada por parâmetro e vira a ferramenta de decisão.
*Custo:* **alto** — converge 7 entradas de A + 4 de B, mexe em redirect de login, páginas de
erro e navbar; exige decidir **id × nome** na URL canônica. *Prós:* fecha a réplica na raiz
(uma definição de "tela de time"), absorve UX17/UX24 num trabalho só e resolve a anomalia de o
`/?team=` existir sem nenhum link que o produza. *Contras:* maior diff da família, e a tela
fundida precisa carregar os **três alertas de ação** de A **e** o conteúdo exclusivo de B sem
virar uma página longa demais.

**Sequenciamento que a F1 mediu (não é recomendação de desenho):** [[UX17]] e [[UX24]]
investem em paridade **entre A e B**. Nas opções 2 e 3 esse investimento é descartado ou
absorvido; só na opção 1 ele continua de pé como está.

---

#### 7. DECISÕES DO OWNER (19/08/2026, MAN-UX28-REG-DECISOES — docs-only)

⛔ **Decisões tomadas. Não se reabrem** — o que sobra é execução, sob os gates abaixo.

**D1 — Desenho escolhido: Opção 1 da F1.** O card do Hub passa a levar ao **cap projector
daquele time**; o **detalhe de time PERMANECE**, como parada secundária (navbar desktop,
navbar mobile e nome do time no perfil do jogador — as 3 entradas que a F1 mediu que sobram).
⛔ **Nenhuma superfície é aposentada nesta decisão.**

**Escopo da futura F2 (aditivo, com uma exceção declarada):**
1. **Chegada com time no projector** — parâmetro de URL na rota de página, usado no lugar da
   pré-seleção pelo usuário logado. A camada de dados já é por time e já é aberta a qualquer
   usuário logado (F1, item 3): o trabalho é a **porta**, não a permissão.
2. **Três saídas na tela de chegada** — voltar ao Hub · propor trade com o time (o padrão
   pré-preenchido que hoje só existe em `/team/<id>` e no perfil do jogador) · **roster
   completo apontando para o detalhe de time**, que segue vivo.
3. **`href` do card do Hub** → projector.
⚠️ **O item 3 NÃO é aditivo** — substitui o destino atual do card. Consequência já medida na
F1: o detalhe de time cai de **4 para 3 entradas**. Registrado para que a F2 não descubra isso
como surpresa; as duas entradas de navbar (12 times cada) permanecem intactas.

**D2 — A chave do vínculo Hub→projector é o `id` do time, nunca o nome.** Fundamento: a
**refutação 5** desta F1 — o projector inteiro é keyed por nome e o padrão do [[M14]] também,
mas copiar isso criaria um link **identidade-por-string**, a mesma classe que o [[S3]] eliminou
das picks (rename de time no Sleeper quebrava o match) e que o [[S4]] ainda registra como
dívida aberta. O Hub já tem o `id` em mãos ([league.html:45](templates/league.html#L45)).
⚠️ Consequência para a F2: ou a rota de página traduz `id → nome` antes de entregar ao JS
(mudança mínima, o `<select>` continua falando nomes), ou a camada de dados ganha uma porta por
id — **decisão de implementação, não de desenho**; o que está decidido é que **a URL carrega
id**.

**D3 — Gate TRIPLO da F2, todos obrigatórios:**
1. **Pós-24/08** — a janela de cortes (20/08), urna (22/08) e auction (24/08) está em curso, e
   as três telas são as que os owners estão usando para decidir;
2. **Mockup aprovado pelo owner** antes de qualquer código;
3. **Parecer pré-execução** ([[MAN-METH-2]] — F2 em superfície de caminho crítico).

**Derivados registrados na mesma sessão:** [[UX29]] (desenho-alvo futuro — a fusão da Opção 3,
que **aproveita integralmente** o que a Opção 1 entregar), [[UX30]] (colateral: cenário de
rookies não reinicia ao trocar de time — **não bloqueia** esta F2, porque chegada por URL tem
load limpo) e [[OPS3]] (colateral: CSS já morto hoje; ⛔ as ~150 linhas do detalhe seguem
**vivas** sob a Opção 1).

**Cross-refs:** [[L1]] (criou o League Hub **e** o detalhe de time — é a decisão de arquitetura
que este item reabre), [[L3]] (levou cap projetado e bid ao card do Hub e ao `/team/<id>`, o que
aproximou as superfícies), [[UX4]]/[[UX4-b]]…[[UX4-e]] (a **tabela** de roster já foi
deliberadamente convergida entre `/` e `/team/<id>` — precedente de que a sobreposição foi
construída, não acidental), [[UX17]] e [[UX24]] (paridade — ver conflito de fila acima),
[[UX23]]/[[UX25]]/[[UX26]] (as três mudanças de 19/08 no projector), [[M14]] e [[UX15]]
(pré-seleção por query param — o molde técnico das "saídas" pedidas), [[M17]] (a derivação
canônica do "time do usuário", que é o que o projector pré-seleciona hoje).

**↔ Cross-ref (11/12/2026):** [[C2]] evolui o cap projector em vez de criar página nova, por
causa deste item; depende do estado da chegada por time no projector.

---

### UX29 — Fusão do roster principal com o detalhe de time numa superfície única de time
🔲 **Registrado 19/08/2026 (MAN-UX28-REG-DECISOES — docs-only)** — Prioridade **Baixa** —
desenho-alvo **futuro**: é a **Opção 3** da F1 do [[UX28]], preservada como item próprio depois
que o owner escolheu a Opção 1 para agora.

**O desenho:** uma só tela de time (identidade única de URL), com **"Meu Roster" virando o caso
particular** do time do usuário; o **cap projector** permanece como ferramenta separada, com
chegada parametrizada. Hoje existem duas visões de roster por time — `/` (que aceita `?team=` e
renderiza qualquer time) e `/team/<id>` — e a sobreposição entre elas foi **construída de
propósito**, item a item ([[UX4]] convergiu a tabela; [[L3]] levou cap projetado às duas).

**Relação com a Opção 1 (decidida no [[UX28]]):** ⭐ **subconjunto aproveitado integralmente.**
A chegada por parâmetro no projector, as três saídas e a chave por `id` continuam válidas — o
único ajuste é o **destino da saída "roster completo"**, que passa a apontar para a superfície
fundida em vez do detalhe de time. Nada do trabalho da Opção 1 é jogado fora se este item
executar depois.

**Itens de paridade — o que acontece com cada um (medido, não assumido):**
- [[UX17]] (paridade da barra de status `/` × `/team/<id>`, 🔲 com F1 já feita) → **DISSOLVE.**
  Sem duas telas não existe pergunta de paridade; o trabalho vira "a tela fundida mostra as
  grandezas ricas", que é parte do próprio item.
- [[UX24]] (colunas "Proj `current+1`" pós-rollover, 🔲) → ⚠️ **NÃO desaparece.** O rótulo está
  errado independentemente de quantas telas o exibem; a fusão só reduz o conserto de **2 sítios
  para 1**. ⛔ **Correção da própria F1 do [[UX28]]**, que agrupou os dois como "absorvidos ou
  descartados" — vale para o UX17, não para o UX24.

**Questão aberta do item — `id` × nome na URL canônica.** `/team/<id>` fala **id**; o `?team=`
do roster e o projector inteiro falam **nome** (`/api/cap_projector/<path:team_name>`, valores
do `<select>`). A superfície fundida precisa de **uma** identidade, e a escolha não é neutra:
nome é identidade-por-string, a classe que o [[S3]] eliminou das picks e que o [[S4]] ainda
registra como dívida. A D2 do [[UX28]] já decidiu **id** para o vínculo Hub→projector; **este
item precisa decidir para a URL canônica da tela de time.**

**Custo: ALTO** (o maior da família). Converge **7 entradas** do `/` + **4** do `/team/<id>`
(contagem da F1), e toca redirect de login, páginas de erro 404/500, `nav-brand` e as duas
listas de navbar com 12 times cada.

**Riscos declarados:**
- **Perda de informação por silêncio** — a lição do [[UX4]]-b. A tela fundida precisa carregar
  os **três alertas de ação** exclusivos do `/` (cap estourado do próprio time · Ano 4 ·
  needs_review) **e** o conteúdo exclusivo do detalhe (points_for/rank — **único no app** —,
  cap por posição, dynasty total, picks com origem, botão Propor Trade). A tabela de inventário
  da F1 do [[UX28]] é a checklist.
- **Página longa demais** — o efeito colateral de somar as duas.
- Habilita o resto do [[OPS3]] (as ~150 linhas de CSS do detalhe só órfãm aqui).

**Cross-refs:** [[UX28]] (F1 e decisões), [[UX17]], [[UX24]], [[UX4]]/[[UX4-b]], [[L1]],
[[L3]], [[S3]], [[S4]], [[M17]], [[OPS3]], [[C2]] (planejador de elenco no projector — escolhido
para não criar uma quarta superfície de time).

---

### OPS3 — CSS morto do antigo layout de cap do detalhe de time
🔲 **Registrado 19/08/2026 (MAN-UX28-REG-DECISOES — docs-only)** — Prioridade **Baixa** —
higiene de codebase, **sem efeito de produto**; achado colateral da F1 do [[UX28]].

**O que está morto HOJE** (verificado por grep em `templates/` — zero consumidores):
`.team-detail-cap-layout` (+ sua media query + as 2 regras descendentes), `.cap-breakdown-grid`,
`.cap-breakdown-stat` (+ os 2 overrides escopados) e `.cap-by-pos-table`. Faixa medida: **~34
linhas**, [style.css:2176-2209](static/style.css#L2176-L2209). Foram substituídos pela status
bar do [[UX4]]-c e sobreviveram apenas na **citação de um comentário** dentro do
`team_detail.html` — o que explica por que buscas ingênuas os davam como "usados".

⛔ **Fora de escopo — e a distinção é o ponto do item:** `.team-detail-*`, `.team-status-bar`,
`.status-item/-label/-value`, `.pos-chip*` e `.team-cap-progress` (~150 linhas, aprox.
[style.css:2154-2300](static/style.css#L2154-L2300)) estão **VIVAS**: são o detalhe de time, que
a **D1 do [[UX28]] mantém**. Elas só órfãm sob o [[UX29]] (fusão) — ficam anotadas como
**dependentes dele**, não deste item.

⛔ **Também fora:** as globais `.stat-num` / `.stat-label` — usadas por admin, espn_import,
league e lottery_audit. Morrem só os **overrides escopados** dentro de `.cap-breakdown-stat`.

⚠️ **Gate:** o item toca `static/style.css` ⇒ o **gate visual do [[O7]]** se aplica
(`python tools/visual_probe/cli.py` com exit 0 antes do push). Remoção de CSS morto é
exatamente o caso em que a sonda paga por si: se algo estava vivo e a análise errou, o
diff de anatomia acusa.

**Cross-refs:** [[UX28]] (F1 que mediu), [[UX29]] (dono do resto), [[UX4]]-c (quem substituiu
os blocos), [[O7]] (gate), [[OPS1]] (mesma família de higiene).

---

### OFF26-33 — Membros invisíveis do censo do OFF26-32 (canal reescrito pelo rebuild F8)
🔲 **Registrado 19/08/2026 (MAN-WV1-DOCS-F1 — docs-only)** — Prioridade **Média (sugerida — a
final é do owner)** — achado colateral da F1 do [[WV1]], **confirmado em produção** pela sonda
MAN-WV1-VERIFY-PROD.

**O mecanismo.** O **passo 6 do rebuild canônico [[F8]]** reconcilia `acquisition_type` e
`contract_start_season` a partir dos eventos crus, adotando o **último evento ativo ≥ 2025**
([sync_sleeper.py:1200-1269](sync_sleeper.py#L1200)). Para quem foi adquirido no **leilão FA de
2025** (`fa_auction`) e **depois claimado por waiver** na mesma temporada, o último evento é o
claim ⇒ o canal é **reescrito para `fa_waiver`**. O censo do [[OFF26-32]] — congelado em
05-06/08/2026 — filtra **por `acquisition_type = fa_auction`**, exatamente o campo que a
reescrita apagou. ⇒ **esses jogadores são invisíveis ao censo e o runner de 20/08 não os toca.**

**Caso provado — AD Mitchell (WR, sid `11625`, Trust The Process):**

| Evento | Data | Consequência de contrato |
|---|---|---|
| DRAFTED por rafaelferreirap, $3 | 26/08/2024 | contrato 2024 |
| DROPPED to waivers | 04/08/2025 | contrato morre |
| **DRAFTED no leilão FA 2025 por fernandomxf, $2** | 31/08/2025 | **contrato NOVO — ano 1 em 2025** (regra 6.1, a mesma do [[OFF26-32]]) |
| DROPPED to waivers | 14/10/2025 | — |
| ADDED from waivers por michelzela, bid $18 | 05/11/2025 | canal reescrito p/ `fa_waiver` pelo [[F8]] |

⇒ deveria estar em **`cy=2` em 2026**; a sonda em `/data/dynasty.db` mediu **`cy=3`, salário $2,
`acquisition_type=fa_waiver`, roster ativo**. É **o mesmo defeito do [[OFF26-32]]** (contagem
herdada do pré-drop), num jogador que aquele censo não enxerga.

**⛔ Independente da decisão em aberto do [[WV1]].** O erro de contagem não depende de o claim de
05/11 carregar ou não o contrato: sob "carrega", ele carrega o contrato **do leilão de 2025**
(ano 1 em 2025 ⇒ ano 2 em 2026); sob "aquisição nova", abre ano 1 em 2025 ⇒ ano 2 em 2026. **As
duas leituras dão `cy=2`** — só a contagem herdada de 2024 dá 3.

**ESCOPO PROPOSTO (F1 própria, read-only):**
1. **Dimensionar a subcoorte invisível** — varrer o **histórico de eventos** (drafts do leilão FA
   2025 + claims posteriores, pela API, no molde da varredura do [[WV1]]); ⛔ **nunca filtrar por
   `acquisition_type`**, que é o campo reescrito e a causa da invisibilidade.
2. Medir `contract_year` vigente × devido em **prod** (a mesma sonda `mode=ro` já validada).
3. Correção pela **mesma porta canônica** do [[OFF26-32]] (`correct_player_salary` / runner
   one-shot com backup pré-execução), ⛔ nunca patch direto.

**Prazo:** sem urgência de cap — o efeito financeiro só chega na **renovação**, e o caso âncora
está a **$2**. O display errado ("Ano 3/4") é visível hoje. Agenda natural: junto da fila
pós-leilão do [[WV1]].

**Cross-refs:** [[OFF26-32]] (o irmão visível — censo congelado, runner de 20/08), [[WV1]] (a F1
que achou), [[F8]] (o passo 6 que reescreve o canal), [[OFF26-20]] (origem do censo e da régua de
canal), [[S4]] (mesma classe de erosão de identidade no histórico).

---
### UX31 — Contagem de vaga com IR: cap projector e League Hub usam réguas diferentes
🔲 **EM ANÁLISE — suspenso até a liga definir a regra de IR** — Prioridade **Média**
(inalterada) — registrado em 20/08/2026 (`MAN-UX-IR-SLOTS-REG`), **reescrito e depois REVERTIDO**
no mesmo dia (`MAN-OFF26-12-UX31-REG-FECHA` → `MAN-OFF26-12-UX31-REG-REVERTE`)

> ## ↩️ REVERSÃO em 20/08/2026 — o texto abaixo é o ORIGINAL, restaurado
>
> A sessão `...-FECHA` **reescreveu este item** afirmando que o sinal do defeito estava invertido
> (que o errado seria a contagem de ativos, e não o contador de vagas) e **removeu o fork de
> desenho**. **As duas coisas estão desfeitas.** O sintoma volta a ser descrito como **contradição
> entre dois indicadores**, e o **fork está restaurado — congelado**, não morto.
>
> ⛔ **O item está EM ANÁLISE, pendente da definição da regra pela liga** ([[OFF26-12]], reaberto).
> Enquanto isso, **nenhuma das opções do fork pode ser escolhida** — escolher exige saber qual
> régua vale.

⭐ **PERGUNTA ABERTA — duas superfícies, duas perguntas diferentes.** Registrada como pergunta,
**jamais como conclusão**:

> **A régua do board do leilão e a régua do limite de roster na temporada podem ser legitimamente
> diferentes, e a medição disponível cobre apenas a primeira.**

| superfície | pergunta que responde | evidência hoje |
|---|---|---|
| **Board do draft** | o keeper em IR ocupa lugar na **sala do leilão**? | ✅ **medido** (draft fake, 20/08, J. Higgins): **sim, ocupa** |
| **Limite de roster na temporada** | o slot de IR integra o total de 22 para efeito de **obrigação de corte**? | ❌ **sem medição.** O Sleeper mantém slots de IR próprios; o **regulamento 1.3** dispõe que os IR **não integram** o total |

⚠️ **Se a distinção se confirmar, a contagem de ativos NÃO está errada** — haveria **duas
superfícies com réguas legitimamente distintas**, e não uma régua invertida. ⛔ **Hipótese a
verificar. Este item não arbitra qual régua vale em qual superfície.**

**Via de verificação (apontada pelo owner):** a **configuração da liga real no Sleeper** informa se o
slot de IR conta no limite de roster durante a temporada. ⭐ **É CONSULTA, não experimento** — leitura
de configuração, **não exige tocar em board, draft ou roster**, e pode rodar a qualquer momento sem
risco de calendário.

✅ **FORA DA SUSPENSÃO — o achado de visibilidade do Hub segue FIRME.** Para time com IR e **sem**
obrigação de corte, **o card não exibe sinal algum de que há jogador em IR** (o
`{% if c.cut_needed > 0 %}` de [league.html:90](templates/league.html#L90) esconde a **linha
inteira**, contagem junto). ⭐ **É defeito sob QUALQUER régua** — seja qual for a decisão da liga, o
card continuará escondendo a existência do IR. **Esta parte do item pode avançar independentemente
da decisão de liga.**

⭐ **LIÇÃO DE MÉTODO — reincidência do padrão de superfície.** *Uma medição feita no **board** foi
promovida a **régua universal**, e a generalização entrou no prompt seguinte como **premissa, não
como pergunta** — fechando um item e invertendo outro sobre evidência que cobria só uma das duas
superfícies.* Formulação para consulta futura: **compatível não é discriminante — testar contra a
superfície real.** Uma evidência só vale para a superfície onde foi colhida; estendê-la exige
colher de novo, não argumentar. Registrado aqui para o [[MAN-METH-REG]] absorver quando a sessão de
metodologia acontecer. ⚠️ Registro também do **vetor**: a generalização não nasceu de uma análise —
chegou **redigida como premissa dentro do prompt**, e o gate de refutação daquela sessão **a aceitou
sem testá-la contra a segunda superfície**.

**Fronteiras mantidas (as três seguem valendo, e estão no texto restaurado abaixo):** ⛔ **gate de
mockup** (nenhuma F2 antes de mockup aprovado pelo owner) · ⛔ **a folha salarial NÃO se move**
([[OFF26-16]]; distinção nominal ao [[IR-CLEANUP]]) · ⛔ **keeper sheet FORA de escopo**.

**Estado ao vivo (20/08/2026):** 2 times com 1 jogador em IR cada, **ambos com elenco abaixo do
teto** — nenhuma das leituras produz erro visível hoje.

---

⬇️ **TEXTO ORIGINAL DO ITEM, RESTAURADO VERBATIM** (registro de 20/08, `MAN-UX-IR-SLOTS-REG` — é
este o sintoma e este o fork que valem enquanto a regra estiver em revisão). ⚠️ A única ressalva:
onde ele diz que a divergência regra × plataforma está "deferida", leia-se **em revisão pelo
[[OFF26-12]] reaberto** — a sessão de encerramento que a deu por resolvida foi revertida.

🔲 **Pendente** — Prioridade **Média** — pedido do owner em **20/08/2026**, após a discussão de
liga sobre IR (`MAN-UX-IR-SLOTS-REG`, docs-only — zero código nesta entrada)

**1. O sintoma, por tela.**

| tela | indicador | o que conta hoje | visibilidade |
|---|---|---|---|
| **Cap projector** (barra sticky) | "Spots vazios" | `empty_spots` — **IR ocupa vaga** | sempre |
| **Cap projector** (barra sticky) | "Roster X/22 ativos (+K IR)" | ativos, **IR fora** ([[UX25]]-b) | sempre |
| **League Hub** (card) | "Slots livres" | `empty_spots` — **IR ocupa vaga** | sempre |
| **League Hub** (card) | "X/22 ativos (+K IR)" | ativos, **IR fora** ([[UX25]]) | **só sob `cut_needed > 0`** |

- No **projector** a contradição é **direta e simultânea**: os dois números ficam lado a lado, sem
  condicional, e para time com IR eles **discordam** (ex.: 17 ativos +1 IR ao lado de "Spots vazios 4",
  quando 22 − 17 = 5).
- No **Hub** a contradição é **latente e pior**: para time com IR e **sem** excesso a contagem de ativos
  **não renderiza**, então o único número na tela é o "Slots livres" — que segue a régua **contrária à
  regra de liga** — e **nada sinaliza que há IR no elenco**. O usuário não tem como perceber.

**2. A regra de liga (20/08/2026).** Jogador **já em IR** no momento do leilão **não ocupa vaga**;
jogador **lesionado arrematado no leilão** ocupa vaga **normal** e só vai para o IR depois. ⭐ **O que
discrimina é o ESTADO NO MOMENTO DO LEILÃO, não a fase do calendário** — registrar assim importa: uma
implementação que gateasse por fase (pré/pós-leilão) daria o resultado certo por acidente e o errado no
primeiro caso de borda.

**3. Medição de plataforma (contexto, NÃO conclusão de desenho).** No **draft fake conduzido pelo owner
em 20/08/2026**, o Sleeper **não** trata o keeper em IR de forma diferente no board: ele ocupa lugar
**normal** de roster durante o draft. ⚠️ **O tratamento a dar a essa divergência entre a regra de liga e
a plataforma está DEFERIDO por decisão do owner e NÃO faz parte deste item** — está aqui como contexto
medido e datado, jamais como argumento de desenho.

⭐ **4. O FORK DE DESENHO — EM ABERTO, NÃO ARBITRADO.**

> **(A) Alinhamento.** As duas telas passam a descontar o IR da ocupação — **uma régua só**, coerente com
> a regra de liga. Elimina a contradição na origem.
>
> **(B) Simulador.** No **cap projector**, controle **por jogador em IR** que alterna **ocupa-vaga ×
> não-ocupa** dentro do cenário, **exibindo os dois resultados sem afirmar um como verdade**. Foi o
> desenho originalmente proposto pelo owner.

Registro adicional, **sem decidir**: o **League Hub é panorama de 12 times** e, por isso, candidato
natural a **alinhamento simples** mesmo que o projector receba o **simulador** — as duas telas podem
divergir de desenho-alvo sem incoerência. ⛔ Nenhuma das opções está escolhida, recomendada ou
preferida aqui; a posição **default** de qualquer controle e o **layout** também ficam em aberto.

**Item único × irmãos — decisão registrada:** nasce como **UM item** cobrindo as duas telas, porque o
que resolve o item é **uma única decisão de fork** que atravessa as duas. Dois IDs hoje **duplicariam o
fork** em ambas as rows e criariam risco de dedupe divergente. ⚠️ **Condição de split declarada:** se o
owner escolher **(B)** para o projector, os desenhos-alvo divergem e o item **deve** se dividir em dois
irmãos no momento da F2 — não antes, porque splitar agora já seria arbitrar o fork.

⛔ **5. Gate de mockup (pré-condição do item).** **Nenhuma F2 começa antes de mockup comparativo
aprovado pelo owner.** É decisão de leitura de tela, não de cálculo: as duas opções precisam ser vistas
lado a lado antes de qualquer linha de código.

⛔ **6. Fronteira dura — a folha salarial NÃO se move.** Nem no Hub, nem em cenário do projector, sob
nenhuma das duas opções. A régua única de folha ([[OFF26-16]], `roster_salary`, IR **incluso**) e sua
guarda anti-réplica seguem intocadas. **Distinção nominal, que é o motivo de este parágrafo existir:
este item NÃO é o [[IR-CLEANUP]]** — o seletor manual de IR removido em **04/08/2026** *aparentava*
mexer no cap (com o IR contando no cap, o toggle virava botão de mudar folha), e foi por isso que caiu.
Aqui não há nada disso: **ocupação é contagem de composição, e só isso muda**. Quem confundir os dois
itens vai propor exatamente a coisa que foi removida.

⛔ **7. Fronteira de escopo — a keeper sheet fica FORA.** O **Bid Máximo** publicado nela é **número
oficial que circula para os 12 owners** e **não pode depender do cenário de ninguém**. Qualquer
simulação vive na tela de quem simula; a sheet permanece com a régua que sempre teve.

**8. Estado de fato hoje (dimensiona a prioridade).** Ao vivo em 20/08/2026: **2 times com IR, 1
jogador cada, ambos com elenco abaixo do teto**. Como a contagem de ativos do Hub só aparece sob
obrigação de corte, **o desalinhamento não produz erro visível no Hub neste momento** — daí
**Média**, e não Alta. ⚠️ A invisibilidade é justamente o que torna o sintoma difícil de flagrar em
produção: ele reaparece sozinho no primeiro time que ganhar IR **e** excesso ao mesmo tempo.

**Cross-refs:** [[OFF26-12]] (a reserva de $1 com IR — decisão de liga de 20/08 registrada, **ainda sem
código**; é a mesma regra vista pelo lado do budget, e o fix de lá muda `empty_spots`, que é metade da
contradição daqui), [[UX25]]/[[UX25]]-b (introduziu a contagem de ativos nas **duas** telas — origem do
lado (b) do par), [[OFF26-16]] (régua única de folha, a fronteira que não se cruza), [[OFF26-13]]
(excesso de roster × board da fantasma — o outro lugar onde composição e plataforma discordam),
[[F10]] (invariante servidor-conta/cliente-exibe, honrado hoje pelas duas telas e que qualquer F2 deve
preservar), [[IR-CLEANUP]] (o que este item **não** é), [[UX28]] (arquitetura das superfícies de time —
se o Hub e o projector se reorganizarem, este item viaja junto).

---

### UX32 — Painel de Intertemporada conduz ao caminho defeituoso no passo do FA auction

🔲 **Registrado em 24/08/2026 (MAN-UX-PAINEL-OFFSEASON-REG) — docs-only, zero código.** Prioridade
**Alta**. ⛔ Desenho **não arbitrado**; F1/F2 não iniciadas.

**Origem: observação de campo do owner em 24/08/2026, horas antes do FA auction**, usando o Painel
de Intertemporada durante a operação real da janela — o único momento em que o painel é exercitado
de verdade. É por isso que o achado aparece agora e não numa revisão de tela.

#### O achado

O passo **7 (FA Auction)** oferece uma ação: **"📝 Ir para Auction Log" → `/auction`**
([offseason.html:320](templates/offseason.html#L320)) — a tela de **registro manual** de leilão. O
painel **não oferece caminho algum** para `/draft_import`, que é a porta correta do resultado do FA
auction em 2026.

⭐ **Este é o achado GRAVE dos três, e não é de usabilidade: é de DADO.** O passo 7 é um passo de
**escrita de contrato e salário**, e o painel aponta para a rota errada dele. O operador que seguir
o painel — que é o que um checklist existe para induzir — grava pelo caminho defeituoso.

#### O risco concreto, nomeado

1. **Temporada errada no contrato.** `/auction` carrega o defeito **ABERTO** do [[OFF26-28]]:
   season **2025 hardcoded no cliente** ([auction.html:88](templates/auction.html#L88) e mais três
   sítios; o campo de FA usa `now_year`, que a rota nunca passa). Registrar ali faz nascer
   `contract_start_season`, `SalaryHistory.season` e `AuctionLog.season` **em 2025** — com o
   Manager em 2026.
2. **Keeper ingerido como aquisição.** `/auction` **não aplica a lista de exclusão congelada** nem
   o discriminador keeper × arremate do [[OFF26-11]]. No arranjo de 2026 há uma **pré-rodada** em
   que 31 dropados de equalização são recomprados pelos próprios times: registrados à mão, cada um
   viraria **contrato ano 1**, zerando a idade de contrato de quem nunca saiu do time — exatamente
   o dano que a lista de exclusão existe para impedir.

O caminho correto (`/draft_import`) aplica a lista congelada, exige **preview antes da
confirmação**, é **idempotente** por `draft:<draft_id>:<pick_no>` e grava pela porta canônica
`models.record_acquisition`.

#### Dois achados de navegação que a observação do owner não alcançou

- ⚠️ **O passo 5 (Rookie Draft) aponta para a MESMA tela** ([offseason.html:278](templates/offseason.html#L278)),
  com o mesmo texto "Ir para Auction Log". A exposição é idêntica; só não doeu em 2026 porque o
  rookie draft correu fora do board e foi reparado pelo one-shot do [[OFF26-26]]. **Qualquer F2
  deste item precisa olhar os dois passos**, não só o 7.
- ⚠️ **`/draft_import` não tem porta em lugar nenhum da UI** exceto `/cuts/keeper_sheet`
  ([keeper_sheet.html:54](templates/keeper_sheet.html#L54)). Não está no dropdown **Admin** (8
  itens — [base.html:60-69](templates/base.html#L60-L69)), não está no `/admin`, não está no menu
  mobile. A tela que grava o resultado do leilão é alcançável por **um** link, numa terceira tela.

#### Contexto de 2026 que tornou o achado visível

O FA auction **migrou da liga fantasma para a liga REAL** por decisão de liga em 23-24/08 (drops de
equalização + budget ajustado + pré-rodada devolvendo os dropados). A diagnose
**MAN-OFF26-IMPORT-LIGA-REAL-F1** (24/08) provou em campo que `/draft_import` **aceita draft de
qualquer liga**: ele pede só o `draft_id`, **deriva a liga do próprio draft** e **não valida a
origem** em ponto nenhum. Ou seja: o caminho correto estava disponível e funcionando — o painel é
que não o conhece.

**Cross-refs:** [[OFF26-28]] (o defeito de season fixa da tela para onde o painel aponta — **se
fechar, a gravidade deste item cai**, mas o achado 2 do risco permanece), [[OFF26-3]] (o importador
e suas duas etapas), [[OFF26-11]] (a lista de exclusão que o `/auction` não aplica), [[OFF26-26]]
(o precedente do rookie draft registrado fora da porta canônica), [[UX33]] (os outros dois achados
da mesma passada — fidelidade do painel, sem consequência de dado).

---

### UX33 — Painel de Intertemporada: o modelo do fluxo divergiu do fluxo real de 2026

🔲 **Registrado em 24/08/2026 (MAN-UX-PAINEL-OFFSEASON-REG) — docs-only, zero código.** Prioridade
**Baixa**. ⛔ Desenho **não arbitrado**; F1/F2 não iniciadas.

Dois achados da **mesma passada de campo** do [[UX32]], separados dele de propósito: **gravidade e
urgência diferentes** (aqui nada altera o que é gravado) e **remédio diferente** — os dois vivem no
mesmo sítio, `_get_step_statuses` ([offseason.py:178-220](routes/offseason.py#L178-L220)) e a cópia
do cabeçalho do painel.

#### Achado (a) — passo concluído na prática, exibido como Pendente

O passo **6 (Definir Keepers / Cortes)** descreve o fluxo de 2026 e **todos os seus passos
ocorreram**: cortes direto no Sleeper → sync → keeper sheet provisória → **urna do late drop
(22/08)** → execução manual → sync final → **keeper sheet DEFINITIVA (212 keepers)**, com a **lista
de exclusão congelada em 22/08 09:02** (season 2026, hash `e0784e28…6b8072e`). O painel segue
marcando **Pendente**.

⭐ **A causa, medida:** a conclusão do passo 6 **é derivada** — vale
`CutWindowAudit(season, is_canonical=True)` ([offseason.py:193-195](routes/offseason.py#L193-L195)),
que é o snapshot da **janela selada de cortes**. Essa porta foi **APOSENTADA** em 07/08
([[OFF26-1]] ETAPA2): em 2026 os cortes acontecem no Sleeper e o Manager só fotografa. Quem produz
snapshot canônico hoje é a **urna**, e ela grava `LateDropAudit` — **outra tabela**. Logo, a
detecção automática **existe e está ligada ao artefato errado**; o passo 6 não tem como concluir.

O passo 6 é também o **único** sem ação manual de conclusão (só links `/cuts` e Keeper Sheet),
enquanto 5 e 7 têm **"✅ Marcar como concluído"**.

> **Pergunta aberta, não arbitrada:** *o passo 6 deve concluir por **detecção automática** —
> religada ao artefato que o fluxo de 2026 realmente produz (urna revelada / sheet definitiva /
> lista congelada, que o sistema já sabe) — ou por **ação manual**, como o passo 7? As duas têm
> precedente na própria tela.*

**→ Achado (a) ABSORVIDO pelo [[OFF26-43]] (09/09/2026, MAN-OFF26-36-CLOSE):** a pergunta acima
foi **respondida pela direção do owner** — o passo 6 deriva do artefato que existe
(`LateDropAudit` da urna e/ou lista de exclusão congelada), e o painel ganha a ação "encerrar
intertemporada" (que resolve também o [[M1-FOLLOWUP]]). Este achado fecha por absorção quando o
OFF26-43 fechar; **o achado (b), abaixo, segue vivo NESTE item.**

#### Achado (b) — a ordem declarada não corresponde ao fluxo real

O painel se anuncia **"Checklist sequencial — complete cada etapa em ordem"**
([offseason.html:7](templates/offseason.html#L7)). O estado real de 24/08 desmente a frase: **3, 4
e 5 ✅** enquanto **1 está Pendente** (standings vazios) e **2 Bloqueada por dependência da 1**.

O mecanismo real é bem menos rígido que a cópia: só existem **duas** travas declaradas —
passo 2 bloqueado por `not standings_exist` (dependência do passo 1, **confirmada**) e passo 4
bloqueado por `not (lottery_locked and espn_updated and espn_final)` (dependência de 2 + 3, com a
dupla condição do [[OFF26-25]]). Os passos 5, 6 e 7 **não têm trava nenhuma**, e `done` tem
**precedência sobre `locked`** na montagem do status. O fluxo de 2026 avançou sem fechar a
temporada anterior no painel — e o painel não tinha como impedir, nem deveria ter tentado.

⚠️ **Adendo estrutural:** o modelo de conclusão é **MISTO e a tela não o distingue** — passos
**1, 2 e 6** derivam de estado do sistema (standings, lottery travado, snapshot da janela);
**3, 4, 5 e 7** são flags persistidas em `AppConfig`. Duas naturezas convivendo sob a mesma
aparência de "checkbox".

> **Pergunta aberta, não arbitrada:** *a sequencialidade declarada deve ser **afrouxada** (o painel
> passa a se apresentar como lista de estados, não como ordem), **reordenada** (a ordem declarada
> passa a ser a que a liga segue), ou o que está mal declarado são as **dependências entre etapas**
> — e o texto do cabeçalho é que promete uma rigidez que o mecanismo nunca teve?*

**Cross-refs:** [[UX32]] (o achado GRAVE da mesma passada — o painel apontando para a rota
defeituosa do passo 7), [[OFF26-1]] (a janela selada aposentada, cujo artefato o passo 6 ainda
espera), [[OFF26-10]] (a urna e o `LateDropAudit` que o fluxo de 2026 realmente produz),
[[OFF26-25]] (a dupla condição que hoje trava o passo 4), [[OFF26-2]] (a keeper sheet e seu selo
provisória × definitiva).

---


### OFF26-34 — Import do FA auction 2026 grava classificação e identidade erradas nos 52 arremates

🔲 **Registrado em 25/08/2026 (MAN-OFF26-IMPORT-CLASSIF-REG-F1) — registro + diagnose F1
read-only, medida no banco VIVO, zero código.** Prioridade **Média**. ⛔ Remédio **não arbitrado**;
reparo dos registros afetados é **escopo próprio, com backup**.

⛔ **Nada aqui é bloqueante.** Cap, salário e **contrato ano 1 conferidos e corretos** em todos os
casos; o League Hub fecha nos 12 times. O defeito é de **classificação e identidade**.

⚠️ **Leia primeiro o estado:** dos três achados, **só o (1) segue vivo no dado**. Os achados (2) e
(3) foram **fechados no dado pelo sync #119** (25/08 03:49:43) — mas **as causas no código
permanecem intactas e reproduzem na próxima aquisição**. O item existe pelas causas, não pelos
sintomas.

**Possível ocorrência de campo (18/11/2026, smoke do [[OFF26-42]], SEM diagnose):** Keenan Allen no
roster do time 8 como **Ano 1/4** com aquisição **"Startup Auction", $5**. ⛔ Não medido nem corrigido.
O registro está na seção do OFF26-42 (MAN-OFF26-42-PROD-REG).

#### A operação e a reconciliação MEDIDA

FA auction de 2026, draft `1396615822058721280`, importado em **25/08/2026 02:05** (UTC) pela porta
correta (`/draft_import`, modo auction). Medição sobre `/data/dynasty.db` em modo somente-leitura:

| conjunto | n | evidência |
|----------|---|-----------|
| picks do draft | **264** | maior `pick_no` no token `[ref:draft:1396615822058721280:264]` |
| keepers excluídos pela lista congelada | **212** | resumo do import + keeper sheet de 22/08 |
| **arremates ingeridos** | **52** | `COUNT(auction_log)` com o token do draft |
| — resolvidos sobre `Player` **existente** (reativação) | **37** | 52 − 15 |
| — **criados novos** | **15** | ids **315-329** contíguos, `created_at 2026-08-25 02:05:36` |
| — — criados **com** `sleeper_player_id` numérico | **11** | 15 − 4 |
| — — criados **sem** `sleeper_player_id` (defesas) | **4** | `CAR`, `LAC`, `KC`, `MIN` |
| fila de revisão Cat B aprovada pelo owner | **15** | **= exatamente os 15 criados** |
| fila de revisão Cat A | **0** | — |
| roster vivo após o import | **264** | `212 + 52` ✓ |

Somas verificáveis: **37 + 15 = 52**; **11 + 4 = 15**; **212 + 52 = 264**.

⭐ **Por que os 52 passaram TODOS pela via "sem match" — é estrutural, não acidente.**
`find_player_by_sleeper_id` filtra `is_dropped=False`, e num **leilão de FA todo arrematado é, por
definição, um jogador dropado**. Logo **nenhum arremate de FA auction pode cair em `matched`,
jamais** — todos caem em `unmatched` e exigem resolução manual pick a pick. Para 37 deles o
importador ofereceu corretamente a reativação via `_dropped_by_sid`
([draft_import.py:60-68](routes/draft_import.py#L60-L68), o caso canônico "$50" do [[OFF26-3]]);
para 15 não havia registro anterior e a resolução foi "criar novo".

⚠️ **O resumo lido na tela ("48 com match · 4 sem match · 48 já importados") era um preview
RE-EXECUTADO depois do import**, num momento em que as 4 defesas ainda estavam sem sid: os 48
recém-reativados já apareciam como `matched`+`already_imported`, e as 4 defesas seguiam
irresolvíveis. Não são 48 + 4 = 52 por coincidência aritmética — são duas leituras do mesmo
conjunto em instantes diferentes.

⚠️ **Premissa do prompt REFUTADA com carimbo:** Trey Smack, Chig Okonkwo, Demond Claiborne e
MarShawn Lloyd **não** eram anteriores ao leilão. Os quatro têm `created_at = 2026-08-25 02:05:36`
e estão dentro da faixa 315-329 — nasceram **no próprio import**, junto de Jalen Nailor, Braelon
Allen, Cairo Santos e Terrance Ferguson. **Não existe defeito anterior a 2026**; o discriminante
proposto pelo owner resolve para **mesma causa e mesma ocasião**.

#### Achado 1 — o tipo de aquisição: **DADO errado, não rótulo** (ÚNICO AINDA VIVO)

O importador escolhe o tipo pelo formato do draft, e só por ele
([draft_import.py:155](routes/draft_import.py#L155)):

```python
acquisition_type = "rookie_draft" if dtype == "linear" else "auction_draft"
```

⭐ **Mas o sistema tem vocabulário canônico para isso, e ele é outro.** O rebuild [[F8]] reconstrói
`Player.acquisition_type` a partir da cadeia de ligas do Sleeper e classifica cada draft em
[sync_sleeper.py:867-882](sync_sleeper.py#L867-L882):

| draft | classificação canônica |
|-------|------------------------|
| `type == "linear"` | `rookie_draft` |
| `type == "auction"` **e** `rounds >= 20` **e** primeira liga da cadeia | `auction_draft` — **o Startup Auction de 2025** |
| `type == "auction"` — qualquer outro | **`fa_auction`** |

O rebuild grava esse valor em `Player.acquisition_type`
([sync_sleeper.py:1249-1269](sync_sleeper.py#L1249-L1269)) — é por isso que existem hoje **duas**
famílias de leilão no banco. O rótulo **"Startup Auction"** ([roster.py:374](routes/roster.py#L374))
está portanto **correto para o valor gravado**; errado é o valor. É exatamente a colisão que o
[[UX27]] havia nomeado ("`auction_draft` é o Startup Auction de 2025"), agora **materializada em
dado**.

**Medido:** `SELECT acquisition_type, COUNT(*) FROM players WHERE is_dropped=0 AND contract_year=1`
→ **`auction_draft` 52** · `rookie_draft` 34.

**Efeito de regra: NENHUM em salário, contrato ou rollover.** `_AUCTION_TYPES = {"auction_draft"}`
([salary_engine.py:52](salary_engine.py#L52)) é **código morto** — definido e **nunca referenciado**
(grep exaustivo). `year1_salary` decide por `_ROOKIE_TYPES` / `_WAIVER_TYPES` e cai no mesmo `else`
para os dois tipos de leilão; valorização e exceção waiver ano 2 olham só `_WAIVER_TYPES`.

⚠️ **O efeito real é em SELEÇÃO DE COORTE.** [[OFF26-32]] e [[OFF26-33]] são censos que selecionam
a safra do leilão FA **por `acquisition_type == "fa_auction"`** — um censo futuro da safra de 2026
**não encontraria nenhum dos 52**. O [[OFF26-33]] já registra a lição na forma inversa ("⛔ nunca
por `acquisition_type`, que é justamente o campo reescrito"); este item é a mesma armadilha pela
outra ponta.

⚠️ **Colateral do desenho da tela de revisão:** o `select` de `/admin/review`
([admin_review.html:90-95](templates/admin_review.html#L90-L95)) oferece `auction_draft`,
`rookie_draft`, `free_agent`, `trade`, `unknown` — **`fa_auction` não está na lista**. Mesmo
querendo, o admin **não consegue** corrigir o tipo por ali.

#### Achado 2 — posição e time da NFL nascem vazios (⛔ NÃO é defeito de exibição)

`record_acquisition` **aceita** `position=` ([models.py:382-412](models.py#L382-L412)) e **nenhum
dos 6 sítios de chamada o passa** — as 4 portas do `/auction`
([auction.py:56,97,147,227](routes/auction.py#L56)) e as 2 do importador
([draft_import.py:370,405](routes/draft_import.py#L370)). `nfl_team` **não é sequer parâmetro**.
Todo jogador criado pela porta canônica nasce com `position=""` e `nfl_team=""`, e assim permanece
até que um sync o encontre **em roster do Sleeper**
([sync_sleeper.py:307-310](sync_sleeper.py#L307-L310)).

⛔ **A leitura "a tela mostrou `?` para dado que estava certo no banco" está REFUTADA pelo
carimbo:** os 15 criados têm `created_at 02:05:36` e `updated_at 03:49:40`, e o **sync é o único
escritor** de `position`/`nfl_team`. Entre 02:05 e 03:49 — a janela em que o owner olhou — a coluna
estava **genuinamente vazia**, e a macro renderizou `?` com fidelidade
([_macros.html:51,59](templates/_macros.html#L51-L59): `player.position or '?'`,
`player.nfl_team or '—'`). Era **buraco de dado**, fechado sozinho quase duas horas depois.
⚠️ Registrar isto como defeito de exibição deixaria a causa aberta.

⭐ **O caso discriminante (Terrance Ferguson: foto renderizada, posição `?`) tem explicação exata:**
são **duas fontes independentes**, e a porta de aquisição preenche só uma. A foto sai de
`sleeper_player_id` e **só** dele ([base.html:302-308](templates/base.html#L302-L308)); Ferguson é
um dos **11 criados com sid numérico**, então a foto renderiza. A posição sai da coluna do banco,
que a porta nunca escreveu. As **4 defesas** — sem sid — não tinham nem foto nem posição.

⛔ **O dado estava disponível e foi descartado:** o metadata do pick do Sleeper traz `position` (o
próprio `keeper_audit` o lê em [keeper_audit.py:446](keeper_audit.py#L446)), e o preview do
importador monta o `base` do pick sem ele
([draft_import.py:191-199](routes/draft_import.py#L191-L199)).

**Evidência de que o buraco é da porta de aquisição, não do sync:** os três snapshots da keeper
sheet tirados do banco vivo (`shee_prelatedropt.json` 21/08, `sheet(2).json` / `sheet.json` 22/08)
trazem **219 e 212 keepers com posição e `sleeper_player_id` em 100% das linhas — zero lacunas**.
Quem está em roster tem o dado; quem nasce pela porta de aquisição, não.

#### Achado 3 — 4 defesas sem `sleeper_player_id`, com consequência de REGRA

O confirm só grava o id quando ele é numérico
([draft_import.py:410](routes/draft_import.py#L410)):

```python
sleeper_player_id=(sid if (player is None and str(sid).isdigit()) else None)
```

DEF no Sleeper tem `player_id` **sigla** (`"CAR"`, `"LAC"`, `"KC"`, `"MIN"`) — a armadilha que o
[[OFF26-4]] mediu e documentou ("`player_id` de DEF é sigla — **nunca coagir a inteiro**"). O
próprio `_classify_missing` **nomeia** a causa ("DST/defesa (id não-numérico)",
[draft_import.py:72-78](routes/draft_import.py#L72-L78)) — o importador **sabe** o que está
acontecendo e mesmo assim descarta o id. ⭐ **A coluna aceita sigla sem problema:** as 11 defesas já
rosteradas na sheet de 22/08 carregam `NE`, `DEN`, `CHI`, `LAR`, `CLE`, `PIT`, `NO`, `SEA`, `HOU`,
`JAX`, `PHI` como `sleeper_player_id`, gravadas pelo sync. A restrição é **só** do confirm.

⚠️ **Passivo enquanto durou:** `freeze_exclusion_list` **recusa congelar** a lista de exclusão
havendo keeper sem `sleeper_player_id`
([keeper_exclusion.py:239-245](keeper_exclusion.py#L239-L245), `state="sem_identidade"`), e o
congelamento é **pré-requisito duro** do import do leilão seguinte ([[OFF26-11]]). O congelamento
de **2027** teria ficado travado.

#### ⭐ O sync #119 fechou os achados 2 e 3 sozinho — e o mecanismo importa

Sync **#119, 25/08/2026 03:49:43**, `players_added = 0`. O que ele fez: para jogador **sem** sid, o
sync casa por **nome normalizado** ([sync_sleeper.py:239-248,289-296](sync_sleeper.py#L239-L248)) e
**vincula o id**. O pool do Sleeper deriva os nomes de DEF de `first_name + last_name` —
`"Carolina Panthers"`, `"Los Angeles Chargers"`, `"Kansas City Chiefs"`, `"Minnesota Vikings"` —
**exatamente** as strings que o importador gravou (ele monta `pname` da mesma forma,
[draft_import.py:191](routes/draft_import.py#L191)). O casamento era determinístico.

**Estado medido depois:** `0` jogadores sem posição (inclusive dropados), `0` sem
`sleeper_player_id`, fila de revisão `0`, roster vivo `264`, `sync_frozen=false`,
`current_season=2026`.

⚠️ **Achado lateral MEDIDO — o contador do sync sub-reporta.** O #119 exibiu *"0 jogadores
atualizados. 0 novos"* enquanto escrevia posição, time NFL e sid em pelo menos 12 linhas
(`updated_at 03:49:40`). A causa: `summary["players_updated"]` só incrementa em **troca de time**
([sync_sleeper.py:312-317](sync_sleeper.py#L312-L317)), nunca em atualização de campo — e a **lógica
de drop** (passo 8) **não tem contador nenhum**. Quem olha o painel do `/admin` conclui que o sync
não fez nada. ⛔ **Candidato a item próprio — NÃO arbitrado aqui**, registrado como decisão em
aberto para o owner.

#### Réplicas — resposta medida

- **Posição / time NFL:** **fonte única, exibição inline.** A pergunta já fora respondida pela Q1 da
  F1 do [[UX12]] (arquivo): `Player.nfl_team` é **1 coluna, 8 sítios de exibição**, e **nenhum
  deriva por conta própria**. O mesmo vale para `position`: a macro `player_roster_row` serve `/`
  **e** `/team/<id>`; os demais sítios (`admin_review.html`, `cap_projector.html`,
  `espn_review.html`, busca do [[M10]]) leem a mesma coluna via `to_dict()` / `to_search_dict()`.
  **Um fix na origem fecha todas as telas.**
- **Rótulo de aquisição:** **1 definição, 3 consumidores** — `_ACQ_LABELS`
  ([roster.py:373-386](routes/roster.py#L373-L386)), importado por
  [league.py:181](routes/league.py#L181) e usado em [roster.py:86,427](routes/roster.py#L86).
  ⚠️ **Sobra UMA réplica da string, em vocabulário vizinho:** o mapa de rótulos de **evento** de
  `PlayerHistory` ([roster.py:213-224](routes/roster.py#L213-L224)) traduz `auction_draft` para o
  mesmo "Startup Auction" na timeline do `/salary_history`. Um fix só no `_ACQ_LABELS` deixa a
  timeline dizendo o contrário do roster.
- ⚠️ **Terceira família, não um rótulo:** `cap_projector.html:179`, `admin_review.html:91-95` e
  `draft_import.html:199` renderizam o **enum cru**. É o escopo do [[UX2]].

#### Superfícies que estiveram afetadas na janela 02:05 → 03:49

`/` e `/team/<id>` (posição `?`, time `—`, e o jogador caindo no balde **"Outros"** do agrupamento
por posição — [roster.py:29-33](routes/roster.py#L29-L33)); `/team/<id>` também no **breakdown de
cap por posição**, onde `p.position or "OTHER"` ([league.py:205](routes/league.py#L205)) joga o
salário num bucket "OTHER"; `/player/<id>`; a **busca** do [[M10]] (a linha perde posição e time
NFL, que são justamente os desambiguadores de homônimo); `/admin/review`; a **keeper sheet** e seu
**CSV** ([cuts.py:481,544](routes/cuts.py#L481)); o `/cap_projector`; e a **auditoria [[OFF26-4]]**,
que compara posição do board com a da sheet. **Todas voltaram ao normal com o sync #119** — e todas
voltam a exibir o buraco na próxima aquisição enquanto a causa existir.

⚠️ **Buraco lateral, registrado sem arbitrar:** `record_acquisition` grava `SalaryHistory` +
`AuctionLog` e **não grava `PlayerHistory`** — a timeline do `/salary_history` não recebe o evento
de aquisição do leilão. Quem preenche `PlayerHistory` é o rebuild [[F8]] (ou o `/admin`), não a
porta canônica.

**Cross-refs:** [[OFF26-3]] (o importador e o caso canônico da reativação), [[OFF26-11]] (o
congelamento que o achado 3 travaria), [[OFF26-4]] (a armadilha do id de DEF, medida um ano antes),
[[F8]] (o classificador canônico de draft), [[UX27]] (a colisão de vocabulário, agora com dado),
[[UX2]] (enums crus na UI), [[OFF26-32]] / [[OFF26-33]] (censos por `acquisition_type` que não
encontrariam a safra de 2026), [[UX12]] (a Q1 que já respondera a pergunta de réplica),
[[OFF26-35]] (o draft paralelo), [[UX32]] (o import aceita draft de qualquer liga),
[[OPS2]] (o freeze de sync que cobriu a operação manual).

---

### OFF26-35 — Draft paralelo na liga oficial: nada impede a segunda ingestão dos mesmos 52

🔲 **Registrado em 25/08/2026 (MAN-OFF26-IMPORT-CLASSIF-REG-F1) — registro + diagnose F1
read-only, zero código.** Prioridade **Média**. ⛔ Remédio **não arbitrado**.

Separado do [[OFF26-34]] de propósito: **natureza distinta**. Lá há dado gravado errado a reparar;
aqui **nada está quebrado** — é armadilha armada, cujo remédio é **guarda ou runbook**, não reparo.

#### O fato

Na madrugada de **25/08/2026**, com esta sessão em curso, o co-admin passou a **replicar o resultado
do leilão na liga oficial**, com sala de draft aberta lá, forçando cada designação pelo valor exato
do lance (mecanismo "Commish forced winning offer"). Exemplos observados nas notificações: Garrett
Wilson $42 e Marvin Harrison $42 (MellowBR); Chig Okonkwo $2, MarShawn Lloyd $2, Baltimore Ravens
$3 (gabrieldiinis). **Os valores conferem com os do Manager.** Existe, portanto, um **segundo draft
completo, na liga oficial, com os mesmos picks**.

#### Por que o sistema não se defende

A idempotência do importador é por **token de evento** `draft:<draft_id>:<pick_no>`
([draft_import.py:191](routes/draft_import.py#L191), gravado em `AuctionLog.notes` e conferido por
`acquisition_already_recorded`). **`draft_id` diferente ⇒ token diferente ⇒ ingestão nova.** Não há,
em ponto nenhum, verificação de que o conjunto de jogadores já foi ingerido, nem validação da liga
de origem — fato **já provado em campo** pela diagnose **MAN-OFF26-IMPORT-LIGA-REAL-F1** e
registrado no [[UX32]]: o import pede só o `draft_id` e **deriva** a liga dele. A proteção efetiva
hoje é **disciplina do operador**.

#### Dano medido, não presumido

Os 52 hoje estão **em roster** (`is_dropped=0`) e **com sid**. Num re-import a partir do draft
paralelo, `find_player_by_sleeper_id` **os encontraria** e eles cairiam em `matched` — a via
silenciosa, que **não** pede resolução pick a pick. `record_acquisition` rodaria de novo sobre o
mesmo jogador: `SalaryHistory` e `AuctionLog` **duplicados** para a mesma season, `contract_year`
reposto em **1** e `contract_start_season` regravado. Com lances idênticos o salário não muda — o
dano é de **histórico e de idade de contrato**, não de cap. ⛔ **Não haveria alerta**: o gate de
"unmatched não resolvido" não dispara para quem casa.

#### ⭐ Contrapartida a considerar antes de decidir

O sync **#119** encontrou os 52 **já nos rosters oficiais** (`players_added = 0`) — isto é, a
replicação **completou**. Com o leilão de 2026 agora presente na cadeia da liga real, um rebuild
[[F8]] futuro passaria a **enxergá-lo** e o classificaria como `fa_auction`
([sync_sleeper.py:867-882](sync_sleeper.py#L867-L882): auction, `rounds < 20` ou fora da primeira
liga da cadeia), reescrevendo `Player.acquisition_type` dos 52
([sync_sleeper.py:1249-1269](sync_sleeper.py#L1249-L1269)). ⭐ **O mesmo evento que cria o risco de
dupla ingestão é o que faria o [[OFF26-34]] se auto-corrigir.** As duas coisas precisam ser
decididas juntas. ⚠️ O [[OFF26-33]] é o lembrete de que essa reescrita tem o outro gume: ela
**apaga** o canal anterior de quem tiver evento posterior.

#### Remédios possíveis — ⛔ NÃO arbitrados

1. **Guarda de origem:** o import de auction só aceita draft cuja liga seja a esperada
   (`phantom_league_id` do [[OFF26-4]] ou a liga real, conforme a decisão do [[UX32]]).
2. **Guarda por conjunto:** recusar (ou exigir `force` explícito) quando ≥ N dos picks já têm
   contrato ano 1 na mesma season pela porta canônica — independe de `draft_id`.
3. **Só runbook:** aceitar que a proteção é do operador e documentá-la no runbook do leilão.

⚠️ A lição do [[OFF26-23]] pesa contra a opção 3: *"o sistema RECUSA, não depende de disciplina dos
3 admins"*.

**Cross-refs:** [[OFF26-34]] (os 52 e sua classificação), [[UX32]] (o import aceita draft de
qualquer liga — provado em campo), [[OFF26-3]] (a idempotência por `event_ref`), [[OFF26-23]] (o
precedente de poka-yoke sobre disciplina), [[F8]] (o rebuild que reclassificaria), [[OPS2]] (o
freeze de sync que cobriu a operação manual).

---

### OFF26-38 — Passivo de salário do Stafford ($2 → $3): o rollover aplicou a regra errada

🔲 **Registrado em 26/08/2026 (MAN-CONTRATO-VIVO-CLOSE)** — Prioridade **Baixa** ($1 num único
time). Nasce do fechamento do [[OFF26-37]], como **raiz distinta** que o owner decidiu **não**
misturar com a correção de contagem (decisão 4 da F2B).

**O defeito.** Com o contrato do Stafford (sid `421`, SAFIEL) nascido em **2025** — caso 3 da régua
canônica —, o rollover de 17/08/2026 o levou a **ano 2**. E **ano 2 de waiver/FA é
`floor(0,8 × ESPN)`**, não valorização (`salary_engine.waiver_year2_salary`). O rollover aplicou
**valorização** (`MAX(prev, floor(0,5×ESPN))` = **$2**) porque o banco o contava a partir do
contrato **anterior** — ele estava marcado ano 2→3, não 1→2. Com **ESPN 4.0**, o devido é
`floor(0,8 × 4)` = **$3**.

**Medição (parecer F1 do arco, motor real, ESPN raw × ajustado — resultado idêntico nos dois):**

| alvo | ESPN | salário atual | devido `floor(0,8×ESPN)` | move? |
|---|---|---|---|---|
| **421 Stafford** | **4.0** | **$2** | **$3** | ⭐ **SIM — único dos 11** |
| os outros 9 medidos do Grupo B | 1.0 | $1 | $1 | não |
| **5870 Jones** | verificado | $1 | $1 | **não** — limiar medido: move sse **`espn_adj ≥ 2,5`** |

**Porta:** `models.correct_player_salary` (salário + trilha, sem commit — o chamador decide), a
mesma que a **coorte A do [[WV1]]** usou pelo mapa `SALARY_FIXES`. ⛔ **Não é
`record_acquisition`** (não há aquisição nova aqui) nem `contract_year_correction` (não é contagem).

⚠️ **A correção de contagem já executada NÃO criou nem agravou este passivo** — ele é anterior ao
reparo e independe dele. O que a régua do [[OFF26-37]] faz é **qualificá-lo**: é porque o contrato
nasceu em 2025 que 2026 era ano 2, e é por isso que a regra devida era a de waiver.

**Cross-refs:** [[OFF26-37]] (a régua e a execução que o isolou), [[WV1]] (a mesma porta e o mesmo
molde de mapa de salários), [[OFF26-20]] (`fa_waiver` fora de `_WAIVER_TYPES` — a família da regra
de ano 2).

---

### OFF26-39 — Família de armadilhas de `record_acquisition`: token truncado e ESPN zerado

🔲 **Registrado em 26/08/2026 (MAN-CONTRATO-VIVO-F2A/CLOSE)** — Prioridade **Alta**: as duas falham
**em silêncio**, dentro da **porta canônica** de criação de contrato de aquisição.

⭐ **As duas foram medidas no arco [[OFF26-37]]; a primeira foi pega por um teste, em flagrante**
(o `--apply` do ensaio passou, e a reexecução — que devia ser no-op — não reconheceu o alvo).

#### (1) O token de idempotência é DECEPADO por nota longa

`record_acquisition` monta `note_full = notes + " [ref:<event_ref>]"` e **só então** trunca em 200
([models.py:445](models.py#L445)); `AuctionLog.notes` é `String(200)`. O token vai no **fim** — logo
é ele que morre. Medido: `notes` de **178** chars + tag de **25** = **204** ⇒ `[ref:]` fora.

**Consequência:** `acquisition_already_recorded(event_ref)` passa a devolver `False` para um alvo
**já gravado**, e a reexecução **escreve de novo** — segundo `AuctionLog`, segunda `SalaryHistory`,
contrato reaberto. ⛔ **Falha silenciosa de idempotência numa porta que escreve salário.**

#### (2) O `espn_ref_value` é ZERADO quando o chamador não repassa o valor

`set_espn_value` faz `player.espn_ref_value = adjusted` na **primeira linha** — **antes** da guarda
`if not sid or not adjusted or adjusted <= 0: return` ([models.py:764](models.py#L764)) — e o
parâmetro `espn_adjusted` de `record_acquisition` tem **default `0.0`**. Chamar a porta sem passar o
ESPN atual **apaga** o valor do jogador, e todo projetado futuro cai no piso (a engine lê
`espn_ref_value` do objeto).

#### (3) A marca de DEFINITIVO do store é rebaixada mesmo com o ESPN repassado (18/11/2026)

Medida na análise pré-execução do MAN-OFF26-42-FIX. `record_acquisition` chama
`set_espn_value(player, season, espn_adjusted)` **sem** `is_final`, e o helper grava
`row.is_final = is_final` com **default `False`** ([models.py:808](models.py#L808)). Repassar o ESPN
correto (o contorno da armadilha 2) **não basta**: a linha `(sid, season)` do `espn_value_store` passa
de **definitiva para provisória**. O `espn_raw` sobrevive, porque `raw=None` não o toca.
- **Na réplica de 22/09:** McLaurin (2026: raw 17, adj 20, `is_final=1`), Dell e Gordon seriam
  rebaixados.
- ⚠️ **O caso 3 do SYNC (`_execute_decision`) tem o MESMO efeito.** Bryce Young (9228), reparado pelo
  sync, está com `is_final=0` e `updated_at` = 18/09 12:27:46, que é o horário exato daquele sync.
- **Impacto medido:** baixo. O único consumidor em tela, o badge PROV de
  [routes/salary.py:141](routes/salary.py#L141), ignora jogadores com contrato. O gate do rollover
  lê o *import log*, não o store.
- **Contorno no `off26_42_fix.py`** (decisão do owner, 18/11): ler `(raw, adjusted, is_final)` antes
  e restaurar pelo **mesmo helper** logo após a porta. A verificação pós-commit falha se a linha
  mudar.

**Nota de vizinhança, que não é armadilha:** a porta também grava
`player.is_my_team = team.is_my_team` ([models.py:430](models.py#L430)). Com a coluna atrasada em
relação ao time, ela altera uma coluna fora das devidas. O ensaio de mecânica do OFF26-42-FIX pegou
isso pela verificação pós-escrita (fixture com time trocado sem o sync), e o runner ganhou guarda
pré-escrita. Em produção o sync atualiza as duas juntas ([sync_sleeper.py:320](sync_sleeper.py#L320)).

#### Estado hoje — contornado nos runners, ABERTO na porta

⛔ **A porta canônica NÃO foi alterada** (restrição do arco). Os dois runners a contornam:

- nota **curta** no `AuctionLog` + função pura `note_fits` que **aborta antes de escrever** se o
  token não couber, com a explicação completa indo para o evento de `PlayerHistory` (coluna `Text`);
- ESPN **relido e repassado** explicitamente, com a verificação pós-escrita **falhando** se o valor
  mudar (`espn_ref_value` fica **fora** das colunas permitidas no diff).

Há **teste que demonstra cada armadilha viva** (`test_ARMADILHA_…`) e teste que falha se o runner
cair nela — a dupla é deliberada: sem o primeiro, o segundo viraria verde por acidente se a porta
mudasse.

**O que falta decidir:** corrigir na porta (truncar **preservando** o token; e ou exigir ESPN
explícito, ou não escrever `espn_ref_value` quando o argumento vier vazio) **ou** manter como
contrato documentado dos chamadores. ⚠️ Hoje **as 6 portas de produção** que chamam o helper (4 do
`/auction` + importador OFF26-3 + os runners) estão sujeitas às duas — as de nota curta escapam da
(1) por acidente, não por desenho.

**Cross-refs:** [[OFF26-34]] (o rótulo off-label do mesmo `AuctionLog` — mesma porta, mesma família),
[[OFF26-37]] (o arco que as mediu), [[F9]] (a consolidação que fez desta a porta única).

---

### OFF26-40 — Caminho de banco relativo no molde de runner cria banco vazio em `instance/`

🔲 **Registrado em 26/08/2026 (MAN-CONTRATO-VIVO-F2A/CLOSE)** — Prioridade **Baixa**: produção é
imune; o dano é em **ensaio local**, que é justamente onde um runner de correção é validado antes de
tocar o banco vivo.

**O defeito, medido.** O `_db_path` do molde devolvia o caminho **como veio**. Com `--db dynasty.db`
(relativo), o Flask-SQLAlchemy reescreve `sqlite:///dynasty.db` para dentro do `instance/` da app e
**cria o arquivo lá**. O runner então estoura com `sqlite3.OperationalError: no such table: players`
— e o modo pior é o silencioso: **ler um banco vazio como se fosse o alvo**, relatando "nenhum
elegível" sobre uma base que não é a pedida. Reproduzido nesta sessão; o `instance/dynasty.db`
(0 bytes) gerado foi removido.

⛔ **Em produção não dispara** — `DYNASTY_DB=/data/dynasty.db` é absoluto —, e é exatamente por isso
que a armadilha ficou **latente** desde o molde original.

**Corrigido só no runner novo:** `.resolve()` em `off26_37_b_fix.py` e `off26_37_a_fix.py`, com o
porquê no docstring e teste `test_db_path_e_sempre_absoluto`.

⛔ **`off26_32_fix.py`, `off26_20_fix.py`, `wv1_fix_coorte.py` e `wv1_fix_coorte_b.py` NÃO foram
tocados** — são **artefatos já executados em produção**, e alterá-los criaria arquivo cujo
comportamento não é mais o que foi executado, o que corrói a auditoria de um reparo de contrato.
É a mesma decisão que originou o `wv1_fix_coorte_b.py` como arquivo separado em vez de emenda ao A.

**O que falta decidir:** o `.resolve()` entra nos runners antigos (contra a regra do artefato
congelado) ou fica só como convenção do próximo molde?

**Cross-refs:** [[OFF26-37]] (onde foi medido), [[OFF26-32]]/[[WV1]] (os molde-irmãos congelados).

---

### OFF26-41 — Contagens de teste do `CLAUDE.md` derivaram e nada as verifica

🔲 **Registrado em 26/08/2026 (MAN-CONTRATO-VIVO-CLOSE)** — Prioridade **Baixa**.

**Medido em 26/08/2026:** o `CLAUDE.md` diz *"Run salary engine unit tests (54)"*; a suíte roda
**62** (`python salary_engine_test.py` → `Ran 62 tests in 0.007s / OK`).

⛔ **Registrado como item, não corrigido por conta própria:** a redação do `CLAUDE.md` é decisão do
owner — restrição explícita da sessão que abriu este item.

⚠️ **A classe importa mais que o número.** O bloco de comandos do `CLAUDE.md` fixa contagem para
**14 suítes** e **nada as verifica**: qualquer uma pode ter derivado do mesmo jeito, em silêncio. O
custo não é cosmético — a contagem citada é o que uma sessão futura usa para decidir se uma suíte
"está verde na contagem vigente", e uma contagem estagnada faz **teste apagado passar despercebido**
(um `Ran 54` continuaria "batendo" com o documento depois de 8 testes removidos).

**Carona natural:** o [[O5]] (`tools/backlog_audit.py`) já é um auditor poka-yoke read-only, sem
dependências fora da stdlib, e já roda como gate de fim de sessão — contar `def test_` por arquivo e
comparar com o número citado no `CLAUDE.md` é do mesmo feitio. ⚠️ Decisão do owner: verificar
(gate) × só corrigir os números uma vez × remover as contagens do documento.

**Cross-refs:** [[O5]] (o auditor onde isso pegaria carona), [[OFF26-37]] (o arco onde a deriva
apareceu).

---

### OFF26-42 — Régua vivo × morto no sync + arbitragem de comissário + fila de pendências

⚠️ **Estado em 19/11/2026:** a porta está fechada e **liberada em produção**. O sync decide o re-add
pelas transações, e o 1º sync às 15:10 UTC conferiu o conjunto declarado (subseção "Liberação em
PRODUÇÃO"). O **reparo de dados está completo (5 de 5)**, com o Gordon aplicado às 18:42 UTC.
**Aberto (único):** retirar a chave de ambiente. ⛔ O parágrafo "por que o sync
de 09/09 não gerou pendência" abaixo descreve o **desenho antigo** (transição observada), superado em
18/11; fica como registro.

⚠️ **Implementado em 09/09/2026 (MAN-OFF26-36; commits `b06cf36` + `38cccdb`); deploy `d115949`
confirmado no `/admin` e sync manual pós-deploy (11:28) limpo. Pendência ÚNICA E NOMEADA
(MAN-OFF26-36-CLOSE): o primeiro caso REAL** — um re-add decidido pela régua (waiver de terça
em diante) e/ou uma transação de comissário caindo na fila — **a arbitragem só se prova com dado
real.** Prioridade **Alta** (a temporada começou em 09/09 — cada add de FA passava pela porta
defeituosa toda semana). Nasce da **decisão do owner de 09/09/2026** que respondeu a pergunta
aberta do fechamento do [[OFF26-37]] (o vaivém de comissário) — item novo, ⛔ **não** reabertura
do arco ✅.

⭐ **Por que o sync de 09/09 (11:28) não gerou pendência — CONFORME O DESENHO, não achado:** a
fila nasce de **TRANSIÇÕES observadas no sync** (dropado→rosterado capturado no passo 7;
rosterado→dropado no passo 8), **não** de varredura retroativa das transações da season. A
varredura completa (legs 0–18) é **insumo de decisão** para os jogadores em transição — nunca
geradora autônoma de pendências. Por isso as **37 transações de comissário de 18/08** (equalização,
há muito refletidas no banco) corretamente **não** entram na fila: não há transição pendente
associada a elas. Um sync com "0 atualizados, 0 novos" não tem transição nenhuma → fila vazia é o
comportamento correto. A fila só receberá algo quando um drop/add/comissário **novo** produzir
transição observada entre dois syncs.

#### O que fecha

A porta única que o [[OFF26-37]] mediu: `p.is_dropped = False` sem consultar contrato. A
transição dropado→rosterado agora é capturada no passo 7 do sync e decidida no **passo 8b** por
`contract_regua.decide_readd` — **helper ÚNICO da decisão** (guarda AST em
`contract_regua_test.py`; [[WV1]] é consumidor futuro do mesmo helper).

#### As 8 decisões do owner (09/09/2026), como executadas

1. **Escopo**: Partes 1–4 do prompt original; Parte 5 (reparo Aiyuk/Wicks) virou verificação —
   `off26_37_a_fix.py --check` reporta **0 elegíveis** ("já registrado" nos 2) ✓ conferido.
2. **Backlog**: [[OFF26-36]] → ⚠️; este item novo; [[OFF26-37]] permanece ✅ intocado.
3. **Refs ao vivo = `tx:<tx_id>`** (formato do rebuild F8; dedupe simétrico pela UNIQUE).
   Ressalva [[S4]] (team_name na chave × rename) registrada, não resolvida aqui.
4. **Fila = tabela ADITIVA** `ContractPendency` (molde LateDropAudit via create_all) + tela
   `/admin/arbitragem` e endpoints no molde M2 (ação unificada, race guard 409).
5. **Janela canônica**: `Δ(add − drop) ≤ waiver_clear_days × 24h` (da API; **nenhum literal**).
   Canal = sinal de corroboração; combinação divergente (waiver fora / free_agent dentro) →
   pendência com os DOIS sinais, veredito vivo × morto do admin.
6. **Fase pela DATA da transação** × `season_start_date` do `/state/nfl` (medido: `2026-09-09`).
   `offseason_mode` NÃO é fonte — divergência vai a log (e ela EXISTE hoje: a flag está `true`
   com a temporada em curso, M1-FOLLOWUP).
7. **Sem drop na varredura completa** (legs 0–18, `status=complete`) → **morto por dedução**;
   falha de API em qualquer leg → o sync **não muda contrato nenhum** e reporta
   (`contract_regua.skipped` no summary). Medição de 09/09: **leg 0 vazia; a intertemporada
   inteira (208 txs, 08/06–08/09) vive na leg 1** — range 0–18 cobre tudo.
8. **Timestamp**: a redação original (`status_updated` p/ claim de waiver) foi **REFUTADA pela
   conferência que a própria decisão mandou fazer** — medido nos `tw*.json` reais:
   `status_updated` é o **processamento em lote** (difere do `created` em até ~51h) e
   **inverteria vereditos arbitrados em produção** — Goff Δ12,3h→53,1h (preservado viraria
   morto) com `status_updated` no add; Jones Δ69,2h→47,2h (morto viraria vivo) com
   `status_updated` nos dois lados. ⛔ **Só `created` nos DOIS lados reproduz o precedente
   canônico** que a decisão 5 fixa. ✅ **RATIFICADO pelo owner em 09/09/2026
   (MAN-OFF26-42-RATIFICA): `created` nos dois lados É a formalização canônica do Δ.** Vive no
   ponto único `contract_regua.tx_timestamp`; o teste do precedente Jones×Goff
   (`contract_regua_test.TestPrecedenteJonesGoff`) é a guarda que falha se alguém trocar.

#### Arbitragem de comissário (sempre humana)

Transação `commissioner` **nunca** muda contrato no sync: vira pendência com veredito **sugerido**
pela âncora (drop pós-congelamento da lista [[OFF26-11]] em jogador presente nela → "manobra";
pré-congelamento → "real"; sem âncora/limpa → sem sugestão — degrada, nunca bloqueia). Vereditos:
**real** = o drop conta (evento gravado; add seguinte segue a régua — se o re-add já ocorreu, a
consequência roda na arbitragem); **manobra** = contrato intacto, **sem evento de drop**.
Consequência executa SÓ por `sync_sleeper.apply_regua_consequence` (executor único; guarda AST
proíbe `record_acquisition` no admin). Pendência aberta bloqueia **só o jogador dela**; badge no
roster + stat-item no `/admin`.

#### Ressalvas registradas (não resolvidas aqui)

- **Rebuild F8 × manobra**: um rebuild futuro emitiria o evento `drop` da transação de comissário
  que o admin arbitrou "manobra" (o rebuild não conhece a arbitragem). Raro (rebuild é
  admin-gated); resolver quando o rebuild for revisitado ([[OFF26-35]] é o vizinho).
- **Vocabulário draft × leilão no dedupe**: o rebuild emite `fa_auction` para leilões anuais e a
  porta grava `event_type = acquisition_type` (`auction_draft` no importador) — refs `draft:` de
  leilão não dedupariam por event_type distinto. Mesmo peso do paralelo do [[OFF26-35]].
- **Drop+re-add INTEIRO entre dois syncs é invisível** (nenhuma transição observada; contrato
  fica implícito caso 2). Janela de 48h × cadência de sync manual — mitigação operacional
  (sync ≥ 2×/semana na temporada) ou detecção por transação em vez de transição (futuro).
- **Add sem transação na varredura** → `indeterminado`: contrato intocado + warning (conservador).
- `AuctionLog.entry_type` novo (`fa_waiver`/`free_agent`) para pickups semanais — consumidores
  medidos (gate do passo 5, `consumed_pick_seasons`, `planning_target_season`) filtram por
  `rookie_draft`/`fa_auction` e **não são afetados** (aliás, corrige a poluição latente do
  `planning_target_season` por pickups).

#### Ocorrência — Terry McLaurin $13 × $1 (18/11/2026, MAN-MCLAURIN-SALARIO-REG-F1, docs-only)

**Relato:** co-admin (WhatsApp, 18/11, print do roster) — McLaurin (WR, WAS) exibido **$13** com
selo IR; afirmado: devido **$1**. Time identificado por `sleeper_owner_id`, não por nome: o roster
do print (Bowers, Pierce, Barner, Aubrey, SEA, NYJ + McLaurin; McLaurin e Pierce em `reserve`) é o
**roster 8 da API**, owner `1126909140380569600` = **team id 8, Trust The Process**.

**Premissas do prompt × artefatos:**
- "É pra ser $1" → **CONFIRMADA** pela cadeia + régua (abaixo), não aceita por relato.
- "O backlog não cobre" → ⚠️ **REFUTADA em parte:** a ressalva *"Drop+re-add INTEIRO entre dois
  syncs é invisível"* (acima) previa a classe desde 09/09; faltava o caso real. Registrado como
  **ocorrência deste item**, ⛔ sem ID novo.
- "Fonte de estado: produção" → ⛔ **NÃO ATENDIDA:** sem Render Shell na sessão. Lidos: (1) **API do
  Sleeper ao vivo**, GET-only, em **2026-11-18 17:16 UTC** (liga `1316547584378048512`, legs 0–18,
  474 transações; `waiver_clear_days=2`; `season_start_date=2026-09-09`); (2) **`./dynasty.db`
  local em `mode=ro`** = réplica de prod restaurada em 22/09 (**último SyncLog id 130, 2026-09-18
  16:38:10 UTC**). O estado de prod **pós-23/10** só é conhecido pelo print.

**Cadeia do McLaurin (sid 5927, Player id 272):**

| Quando (UTC) | Evento | Fonte |
|---|---|---|
| 2024 | `auction_draft` r10p112 (draft `1107510815168729088`), Trust The Process, $13 | PlayerHistory 598 (rebuild F8) |
| 2025 | rollover cy2 $13 | PlayerHistory 485 (backfill legacy) |
| 17/08/2026 21:34 | rollover cy3 — `VALORIZAÇÃO: MAX($13, floor(0.5×20.0))=$13` | SalaryHistory 216 + PlayerHistory 1806 (backfill OFF26-36) |
| 06/09/2026 19:09:44 | **trade** tx `1402404443357470720`, roster 8 → roster 2 (com 5967 ↔ 8142), complete | API leg 1 + PlayerHistory 1582 (S1) |
| 20/10/2026 19:15:01 | **drop** `free_agent` tx `1418350840095260672`, roster 2 (creator fertorquato), sem add | API leg 6 |
| 23/10/2026 00:50:18 | **add** `free_agent` tx `1419159991641780224`, roster 8 (creator michelzela), dropando 2505 Waller | API leg 7 |
| 18/11/2026 | roster 8, em `reserve` | API rosters |

**Zero transação `commissioner`** na cadeia. michelzela é comissário na plataforma (`is_owner`), mas
o add é `free_agent`. Para a régua, o que define comissário é o `type` da transação, não quem a
fez. Movimento de IR não é transação no feed. É o slot `reserve` do roster.

**Contrato lido (réplica 18/09):** `$13 · cy 3 · css 2024 · auction_draft · espn_adj 20.0`, team 2,
`via_trade=1`. **Confere com os $13 do print**; nenhuma divergência tela × banco detectável. O
selo IR do print vs. `is_on_ir=0` na réplica é **tempo, não divergência**: prova que um sync
**posterior a 23/10** rodou em prod (escreveu team 8 + IR) **sem** aplicar a régua.

**Veredito: devido $1, CASO 3.** Δ(add − drop) = **53,6h > 48h** e canal `free_agent`. Os dois sinais
concordam, e por isso não há pendência: é contrato morto. Fase: temporada (os dois eventos são
pós-09/09). O helper real `contract_regua.decide_readd`, rodado sobre a cadeia, devolve
`contrato_novo · caso 3 · acq_type free_agent`. Devido: **ano 1 · css 2026 · free_agent · $1**.
Para repassar ao co-admin: *o 3 peat dropou em 20/10 às 16:15 (BRT); o Trust The Process o pegou
como free agent em 22/10 às 21:50 (BRT), 53h depois. A janela de waiver é 48h, então o contrato
morreu e o add abre um contrato novo de $1.*

**Porta por onde o morto sobreviveu:** o **passo 7 do sync** ([sync_sleeper.py:317-329](sync_sleeper.py#L317-L329)).
O re-add só vira candidato se `p.is_dropped` já for `True` no banco quando o sync vê o jogador num
roster. Dois modos possíveis, e só o banco de prod distingue um do outro:
- **Modo A (a ressalva):** nenhum sync entre 20/10 19:15 e 23/10 00:50. O jogador passa do time 2
  para o time 8 com `is_dropped=False`, via a **reatribuição de time das linhas 317-321**, que não
  se distingue de trade. Não há candidato, evento de drop nem pendência, e o contrato
  $13·cy3·css2024 segue inteiro. O sync é **só manual** (`POST /api/admin/sync`, fora o 1º boot),
  sem agendador, e a janela era de 53,6h.
- **Modo B (latente, medido no código):** um sync na janela viu o drop, mas o sync do re-add
  **pulou o 8b** (`_build_regua_context` com erro de varredura, `/state/nfl` ou settings). O passo 7
  já tinha zerado `is_dropped` e o commit da [linha 399](sync_sleeper.py#L399) persiste isso. A
  transição fica **consumida** e nenhum sync seguinte a reprocessa. ⚠️ O `skipped` vai **só na
  resposta HTTP**: `_log_sync` não grava o bloco `contract_regua`, então não sobra trilha.
- **Discriminador (SQL read-only para o Render Shell):**
  ```
  sqlite3 -readonly /data/dynasty.db "SELECT id,salary,contract_year,contract_start_season,acquisition_type,team_id,is_on_ir,is_dropped,updated_at FROM players WHERE sleeper_player_id IN ('5927','9511','7839');"
  sqlite3 -readonly /data/dynasty.db "SELECT id,synced_at,summary,had_errors FROM sync_log WHERE synced_at >= '2026-10-20 19:15:01' ORDER BY id;"
  sqlite3 -readonly /data/dynasty.db "SELECT event_type,season,team_name,salary,contract_year,sleeper_event_ref,created_at FROM player_history WHERE player_id=(SELECT id FROM players WHERE sleeper_player_id='5927') ORDER BY id;"
  sqlite3 -readonly /data/dynasty.db "SELECT id,player_id,kind,sleeper_transaction_id,status,verdict FROM contract_pendencies ORDER BY id;"
  ```
  Evento `drop` com ref `tx:1418350840095260672` presente indica **modo B**. Ausente, e sem
  `sync_log` entre 20/10 19:15 e 23/10 00:50 (`synced_at` é UTC naive), indica **modo A**.

**Réplicas da decisão vivo × morto: NENHUMA.** A decisão vive só em `contract_regua.decide_readd`,
com 3 chamadas: sync 8b ([sync_sleeper.py:1775](sync_sleeper.py#L1775)) e arbitragem
`apply_regua_consequence` ([1818](sync_sleeper.py#L1818), [1830](sync_sleeper.py#L1830)). O
`sinal_divergente` usa o veredito humano. Portas que reativam dropado: `record_acquisition`
([models.py:431](models.py#L431)), que **sempre** abre contrato novo (4 portas do `/auction` +
importador, inclusive "Reativar (ano 1)"), e o passo 7 do sync. Templates e JS só têm os botões de
veredito de `arbitragem.html` e o comentário do badge em `roster.html`. Os runners congelados
(`off26_37_a_fix`, `wv1_fix_coorte_b`) já foram executados e têm critério próprio. **Todos
concordam para este caso.** O defeito **não é discordância**: o helper **não foi chamado**.

**Coorte. Método:** todos os jogadores rosterados na API em 18/11 cujo **último add não-trade é ≥
26/08** (pós-reparo do [[OFF26-37]]), num total de **79**. Para cada um, `decide_readd` sobre a
cadeia, cruzado com o estado da réplica de 18/09 e com o token `[ref:tx:<add>]` no `auction_log`. O
resultado: 4 `manter`, 26 `pendência`, 49 `caso 3`. Dos 49 casos 3:
- **4 com token**, onde a régua foi aplicada pelo sync: Freiermuth, 49ers, Bryce Young, Raheim
  Sanders. ⭐ É a prova de que o mecanismo funciona quando enxerga a transição.
- 19 inexistentes na réplica (stubs posteriores, que nascem $1·cy1·css2026) e 13 já em estado de
  contrato novo (só o rótulo de canal difere). Sem dano de contrato.
- **13 com contrato não-novo:**
  - **Com efeito de cap: 2.**
    - **McLaurin**: $13→$1, **−$12 para Trust The Process**, ✅ confirmado pelo print.
    - **Keaton Mitchell** (sid 9511, hoje roster 4 = **mongoloides a carreta**): réplica
      $7·cy1·css2026·auction_draft. Comprado no leilão pelo time 1, foi para o time 6 por trade em
      03/11, dropado pelo roster 6 em 10/11 20:41 (tx `1425982771129511937`) e adicionado como FA
      pelo roster 4 em 15/11 11:51 (tx `1427661333444186112`), com Δ 111,2h. Caso 3, **−$6 se prod
      ainda mostrar $7**. ⚠️ **Presumido**: o estado de prod não foi lido.
  - **Só de contagem, com salário $1 = devido: 11.**
    - **3 certos**, re-adds pré-deploy `d115949` pela porta antiga: Tank Dell, Kyle Williams,
      Ollie Gordon. São vizinhos do [[OFF26-37]] que nasceram depois da medição dele, de 25/08.
    - **1 presumido**, com drop não visto em 18/09: Evan McPherson.
    - **7 prováveis já corrigidos em prod**, porque o drop já constava como `is_dropped=1` na
      réplica e o sync seguinte ao add obrigatoriamente os pegaria: Jake Bates, Ty Johnson,
      J.J. McCarthy, Chimere Dike, Konata Mumpfield, Mike Gesicki, Aaron Rodgers.
    - Efeito de cap 2026: $0. Em 2027, com ESPN 1.0, dá $1 em qualquer ramo.

**Horizonte do McLaurin (trade-off a repassar):** corrigido, 2027 = FA ano 2 = `floor(0,8×ESPN)`;
mantido, 2027 = ano 4 = `MAX(13, floor(0,5×ESPN))`. Com o ESPN atual (20): **2026 $1 × $13**,
**2027 $16 × $13**. A correção barateia 2026 em $12 e encarece 2027 em $3; o ponto de equilíbrio de
2027 é ESPN ≥ 16,25. Mitchell (ESPN 1.0): $1 × $7 nos dois anos.

**Achado lateral (sem rediscutir a régua):** das 26 pendências que a régua gera na coorte, **23
são `sinal_divergente` de waiver com Δ > 48h** (Δ de 68h a 1283h), 1 de FA dentro da janela
(Demarcus Robinson, Δ 0,0h) e 2 de `comissario_drop`. Na temporada, o Sleeper põe todo FA em waiver
no lock semanal, então o canal `waiver` aparece em quase todo add e deixa de corroborar vivo. A fila
de prod pode estar com dezenas de abertas, todas $1, cada uma bloqueando o contrato do seu jogador.
A réplica de 18/09 já tinha 1 (id 1, `sinal_divergente`, Δ 146,3h). Fica como insumo para a
decisão 5 do owner.

**Opções de correção (nenhuma executada):**
1. **Reparo pontual** do McLaurin (e do Mitchell, se o SQL confirmar) pela porta canônica
   `record_acquisition`, com `event_ref=tx:<add>`, ESPN relido e repassado e nota curta (armadilhas
   [[OFF26-39]]), num runner no molde `off26_37_a_fix` (`--check`/`--apply`, backup antes). Pró:
   pequeno, com precedente executado. Contra: não fecha a porta, e o próximo drop+add entre syncs
   repete o caso.
2. **Fechar a porta: detecção por TRANSAÇÃO em vez de transição.** No passo 7, troca de `team_id`
   sem trade correspondente no S1 também vira candidato a re-add. Variante mais geral: todo add
   não-trade da varredura sem token `[ref:tx:]` vira candidato. A idempotência já existe
   (`acquisition_already_recorded`). Pró: elimina os modos A e B e faz o reparo da coorte sair do
   próprio sync. Contra: código e testes, mais o risco de reabrir casos já arbitrados (precisa da
   guarda pelo token e pela fila).
3. **Mitigação operacional** (sync ≥ 2×/semana, como já está na ressalva). Pró: custo zero. Contra:
   não cobre drop+add dentro da cadência nem o modo B. É paliativo.
4. Complementos baratos de qualquer opção: gravar o bloco `contract_regua` no SyncLog e, no modo
   B, não consumir a transição quando o 8b é pulado.

**Decisões que cabem ao owner:**
- (a) Aplicar o caso 3 ao McLaurin (−$12 em 2026, ~+$3 em 2027 com ESPN 20) e comunicar ao
  co-admin.
- (b) Rodar o SQL acima para fixar o modo e o estado do Mitchell.
- (c) Escolher entre as opções 2 e 3 para a porta.
- (d) Decidir se os 11 de contagem são corrigidos (efeito de cap ≈ 0) ou só documentados.
- (e) Tratar a saturação do canal waiver na fila.

#### Reparo dos 5: `off26_42_fix.py`, construído e ensaiado na MECÂNICA (18/11/2026, MAN-OFF26-42-FIX)

**Leitura de prod do owner (18/11):**
- **Modo A confirmado:** nenhum sync entre 20/10 19:15 e 28/10 22:11 UTC, e a timeline do
  McLaurin não tem evento de drop.
- **Coorte fixada em 5:** McLaurin ($13·cy3·2024·auction_draft, IR), K. Mitchell
  ($7·cy1·2026·auction_draft), Dell ($1·cy2·2025·fa_auction), K. Williams
  ($1·cy1·2025·rookie_draft), Gordon ($1·cy2·2025·rookie_draft).
- **Já corretos em prod:** os 7 controles (Bates, Dike, Mumpfield, Gesicki, Ty Johnson, McPherson,
  Rodgers). McCarthy em fa_waiver.
- **Fila:** 30 pendências abertas.
- **Rota C12:** inviável hoje. O SSH do Render autentica e fecha a conexão (testado às 18:37 e
  19:27 UTC). Por isso o ensaio roda **dentro do Render**, numa cópia do backup
  `/data/pre_off26_42_18_11.db` (942.080 B, 18/11 18:16 UTC, ponto de rollback, ⛔ não alterar).

**Análise pré-execução (contra o código):**
- **(a) Apontamento do banco:** o mecanismo do app é `SQLALCHEMY_DATABASE_URI` a partir de
  `DYNASTY_DB` ([app.py:15](app.py#L15)).
  - ⚠️ `app.py` roda `create_app()` **no import** ([app.py:446](app.py#L446)), contra a env, e no
    Shell do Render a env é o banco **vivo**.
  - O molde `off26_37_a_fix` caía em `DYNASTY_DB` sem `--db`.
  - O runner novo **não importa `app.py`** (Flask mínimo com o mesmo URI) e **não tem fallback**.
- **(b) Helpers seguem o mesmo bind:** `record_acquisition`, `set_espn_value` e
  `acquisition_already_recorded` usam `db.session`. `models.py` só lê `DYNASTY_DB` na linha 705
  (diretório de backup do *clear*, fora do caminho).
- **(c) Push:** dispara redeploy (reinício do serviço), mas o runner é arquivo solto, sem import
  pelo app. Comportamento inalterado.

**O runner (`off26_42_fix.py`, SHA-256 com LF `3aec2d2df9b21f48addd5262956832a3b302068e457523ad1556c144c3e83236`):**
- **Banco:**
  - `--db` obrigatório e absoluto.
  - 1ª linha de toda execução = `Banco aberto: <caminho>`. A 2ª diz se o alvo é o `DYNASTY_DB` do
    ambiente (banco vivo).
  - `--apply` exige `--confirm-db` idêntico.
  - O arquivo aberto pelo engine é conferido por `PRAGMA database_list`.
  - `--check` abre em `mode=ro`.
  - `--backup` só por `stat`, e é recusado se for o próprio alvo.
- **Escrita** pela porta `record_acquisition`:
  - marca `tx:<add>`, o mesmo formato do caso 3 do sync, que portanto o reconhecerá como já
    registrado;
  - ESPN repassado, e **(raw, adjusted, is_final) restaurados pelo mesmo helper** (decisão 1;
    armadilha (3) do [[OFF26-39]]);
  - Gordon com o **time atual (12)** e a nota com o add do Cangaceiros (r5) e a trade de 15/10
    (decisão 2);
  - `--exclude 12495` aplica os 4 e o lista como **PENDENTE**.
- **Guardas por alvo:**
  - ⭐ **pendência ABERTA** na fila → pula (decisão 3);
  - régua **ao vivo** (`decide_readd` sobre a varredura completa) ≠ caso 3 free_agent → pula;
  - último add ≠ tx congelado → pula;
  - roster ao vivo ≠ owner esperado → pula;
  - time no banco ≠ esperado → pula;
  - estado ≠ congelado (cy, css, canal, salário) → pula;
  - ⭐ `is_my_team` do jogador ≠ do time → pula (nota do [[OFF26-39]]);
  - sem linha no store (a porta criaria uma) ou store ≠ coluna → pula.
- **Verificação pós-commit**, por conexão raw read-only:
  - só as linhas aplicadas mudam em `players`, só nas 4 colunas mais `updated_at`;
  - `espn_value_store` idêntico em (raw, adjusted, is_final);
  - `contract_pendencies` idêntica;
  - salary_history e auction_log com +N exatos;
  - evento de timeline com a marca;
  - delta de folha por time exatamente o devido.

**Ensaio LOCAL (só mecânica; a réplica de 22/09 não valida valores):** fixture no scratchpad levando a
cópia da réplica ao estado de DADOS.
- `--check`: 5/5, 7/7 controles, McCarthy confere (régua ao vivo fa_waiver = gravado), folha
  **−12 (t8) / −6 (t4) / −18 (liga)**, projeção 2027 do McLaurin **$13 → $16**.
- `--apply`: 5 ✅. 2ª aplicação: **5 já registrados, zero escrita** (SHA e mtime estáveis).
- Parcial `--exclude 12495`: **4 + Gordon PENDENTE**; depois, sem `--exclude`, **só o Gordon**.
- `--confirm-db` divergente: recusa.
- ⭐ **A verificação pós-escrita pegou um caso real na 1ª rodada:** `is_my_team` do Gordon,
  artefato da fixture. Virou guarda pré-escrita.
- `dynasty.db` local: SHA inalterado.

**Testes:** `off26_42_fix_test.py` 31 verdes. Regressão verde: salary_engine 62, contract_regua 38,
cap_regua 14, off26_37_a_fix 40.

#### Execução em PRODUÇÃO: 4 de 5 aplicados + smoke (18/11/2026, owner; registro MAN-OFF26-42-PROD-REG)

Executado pelo owner no Render Shell, **depois da aprovação do ensaio no chat de planejamento**.
- **Rota de ensaio:** o SSH do Render seguiu indisponível (autentica e fecha a conexão). Por isso o
  ensaio rodou **dentro do Render**, sobre cópia do backup, **sem saída de dados e sem sanitizador**.
- **Deploy conferido no Shell:** commit `d85e782867f835b2408e71eb393713bd08fc2151` e SHA-256 do runner
  `3aec2d2df9b21f48addd5262956832a3b302068e457523ad1556c144c3e83236` (os publicados).
- **Ensaio** em cópias do backup de 18:16 UTC (942.080 B):
  - conferência 5/5;
  - aplicação 5 no devido;
  - **2ª aplicação com zero escrita**;
  - parcial `--exclude 12495` com 4 corrigidos e o Gordon PENDENTE;
  - **ESPN idêntico nos 5**;
  - **banco vivo e backup inalterados**.
- **Produção:**
  - backup `/data/pre_off26_42_fix_apply.db` (**946.176 B**, 20:12 UTC);
  - `--check --exclude 12495`: **4/4, 0 bloqueados, 7/7 controles**;
  - `--apply` às **20:13 UTC**: **4 no devido** (McLaurin, Keaton Mitchell, Tank Dell, Kyle Williams).
- **Verificação independente em produção:**
  - os 4 em **$1 · ano 1 · início 2026 · free_agent**;
  - McLaurin **no time 8, em IR, ESPN 20.0**;
  - folha do **time 4: 245 → 239 (−6)**; **time 8: 168 → 156 (−12)**; **liga: 2332 → 2314 (−18)**;
    demais times iguais.
- **Smoke em tela (owner):** roster do Trust The Process com **McLaurin a $1, Ano 1/4, IR, projeção
  2027 $16, folha $156**.

**Pendências que mantêm o item ⚠️:**
1. ✔ **Resolvida em 19/11/2026, às 18:42 UTC:** ver "Reparo de dados completo: 5 de 5" na
   subseção da liberação. Texto original: **Gordon (sid 12495) NÃO aplicado.** Segue em `ano 2 · início 2025 · rookie_draft` e aguarda o
   aviso do owner ao dono do time 12.
   - Execução: backup novo, depois `--check --db /data/dynasty.db` (esperado
     `1/1 a corrigir; 4 ja registrado(s)`), depois o mesmo `--apply` **sem** `--exclude 12495`.
   - Efeito de cap: zero ($1 = devido).
2. **Fechamento da porta no sync.** O drop+re-add inteiro entre dois syncs segue invisível (modo A),
   e o modo B segue latente (transição consumida quando o 8b é pulado).
   - A direção registrada na ocorrência do McLaurin é a opção 2 (detecção por transação), mais os
     complementos (bloco `contract_regua` no SyncLog; não consumir a transição no 8b pulado).
   - É item de prompt próprio, ⛔ não executado aqui.
   - ➜ **Implementado em 18/11 (MAN-OFF26-42, subseção abaixo).** Prod pendente: ensaio na cópia e
     depois o smoke.

#### Porta fechada: o sync decide re-add pelas TRANSAÇÕES (18/11/2026, MAN-OFF26-42)

**Fluxo:** parecer pré-execução → decisões do owner D1–D3 → medição em prod (5 consultas
read-only) → implementação. ⛔ Zero mudança na régua, no `salary_engine`, no schema e nas portas de
aquisição.

**O que mudou:**
- **Passo 8b** (`sync_sleeper._process_contract_regua`): roda em **todo** sync. Os candidatos são
  **todos os jogadores hoje em roster** (passo 7), e não mais só a transição observada.
  - Para cada um, monta a cadeia de adds que não são trade, a partir do corte, de jogador que já
    existia antes do add (o nascimento é tratado pela revisão do stub).
  - A escolha é pura (`contract_regua.plan_chain`); a decisão de cada add continua sendo
    `decide_readd` (fonte única). O executor é o mesmo (`_execute_decision`).
  - **Modo A fechado** pela detecção por transação.
  - **Modo B fechado pelo desenho:** a detecção não depende mais de `is_dropped`. 8b pulado = nada
    muda, o motivo vai para o **SyncLog**, e o sync seguinte decide.
  - ⚠️ **A premissa "preservar a marca de dropado" foi refutada** (aceito pelo owner): manter
    `is_dropped=True` num jogador que está num roster o tiraria da folha (`roster_salary`) e o
    exibiria como FA.
- **D1, corte:** `contract_regua.TX_FLOOR_DATE = "2026-09-09"`, constante única com o motivo.
  - Antes do corte ficam os casos já tratados por outros caminhos (OFF26-37, runner de 18/11, refs
    `fix:`) e os 28 adds de comissário de agosto.
  - É uma virada única, não "por temporada": senão a intertemporada de 2027 ficaria descoberta.
  - **O Gordon (add em 30/08) não é alcançado** e segue manual.
- **Marcadores de "add já decidido":**
  - token `[ref:tx:<add>]` no `auction_log`;
  - evento de manter com o **marcador D2 `[regua:manter:tx:<id>]`** no início da nota, aceitando
    também a frase legada "caso 2 da régua" (teste trava as duas formas). ⛔ Um evento `tx:` sozinho
    não serve, porque o rebuild F8 emite a mesma ref;
  - pendência ligada ao add (ou ao drop de comissário, quando aberta);
  - ⭐ **guarda (d), acréscimo desta implementação, a ratificar:** existe aquisição registrada
    (AuctionLog de qualquer origem) **depois do drop** que precede o add, ou seja, o contrato vigente
    nasceu depois daquele drop.
    - **Por que existe:** sem ela, na intertemporada de 2027 o add de um arremate do FA auction (o
      contrato vem do importador, ref `draft:`) cairia no caso 3 e **sobrescreveria o contrato do
      leilão a $1**.
    - **Efeito no conjunto declarado de 2026:** nenhum.
- **Regra da cadeia** (owner, 18/11):
  - contrato novo só no **último caso 3**; ambíguo antes dele = superado, sem escrita;
  - depois dele: caso 2 → evento de manter; 1º ambíguo → pendência e para;
  - **pendência aberta só bloqueia quando nenhum caso 3 (aplicado ou a aplicar) vem depois dela** e
    há add pendente. Isso formaliza o que o sync já fazia (Bates, Waller, McPherson e Rodgers têm
    caso 3 posterior à pendência aberta).
- **Classe Gordon:** a porta recebe o **time atual** e a nota registra o roster que adicionou.
  Depois do corte: zero casos.
- **ESPN:** o caso 3 do executor (sync **e** arbitragem) restaura `(raw, adjusted, is_final)` do
  store pelo mesmo helper. Fecha a armadilha (3) do [[OFF26-39]] **no caminho da régua**; a porta
  segue como está.
- **D3:** evento de drop retroativo (fato + fase, com o time do drop) para todo drop a partir do
  corte que antecede um add da cadeia e não tem evento. A deduplicação passa a ser por **(jogador,
  tipo, ref)**, sem `team_name` e sem `season`, também no drop observado.
  - Um evento do rebuild sem marcador recebe o marcador, em vez de gerar duplicata.
- **SyncLog:** o `summary` ganha "Regua: N contrato(s) novo(s), M mantido(s), K pendencia(s), D
  drop(s), B bloqueado(s)" ou "Regua PULADA: <motivo>".
- ⭐ **Liberação controlada (acréscimo desta implementação):** o push para `main` já é deploy, e
  `POST /api/admin/sync` aceita qualquer usuário logado. Por isso os rosterados **só entram como
  candidatos com a env `REGUA_POR_TRANSACAO=1`** no Render. Não vai no `AppConfig`, que é contrato
  externo replicado ao Optimizer.
  - **Sem a chave:** o 8b decide só os re-adds observados, o mesmo universo de antes de 18/11. A
    diferença é que ele já usa o executor corrigido (ESPN, marcador D2, deduplicação) e roda a
    varredura em todo sync.
  - **Na ferramenta de ensaio:** liga a chave só no próprio processo.
  - **Liberação:** o owner define a env no painel do Render, o que reinicia o serviço.
  - **Reversão:** remover a env.

**Conjunto declarado do 1º sync em PRODUÇÃO** (5 consultas read-only do owner × cadeia do Sleeper de
18/11 17:50 UTC):
- **0 contratos.**
- **2 manter:** 12487 Ferguson (tx `1405911823215046656`) e 12504 Kaleb Johnson
  (`1406060433634332672`).
- **3 pendências** `sinal_divergente`: 11729 (`1420870628910600192`), 6130 Singletary
  (`1423523942504603648`) e TB (`1420519580320673792`). As três já estão em $1 · ano 1, então o
  efeito de cap é zero.
- **14 drops retroativos:**
  - 11729 (`1418306669443555328`), 12185 (`1424510738315096064`), 12487 (`1405685909285781504`);
  - 12499 (`1423786132486774784`), 12504 (`1405852279164141568`), 3286 (`1425148310028660736`);
  - 4663 (`1422875558378745856`), **5927 McLaurin** (`1418350840095260672`),
    6039 (`1403909705931169792`);
  - 6130 (`1422308083513720832`), **9511 Mitchell** (`1425982771129511937`),
    IND (`1416023426086223872`);
  - TB (`1413392517516324864`, `1419104628536078336`).
  - São 60 candidatos, dos quais 46 já tinham evento.
- **Fica de fora:** 5 das 30 pendências calculadas pela API ficam superadas pela regra revisada
  (efeito 0 no 1º sync).
- **Achado lateral (não tocado):** 4 das 30 abertas em prod já estão superadas por um caso 3
  aplicado (11539, 2505, 7839, 96).

**Ensaio LOCAL (mecânica)** com `tools/regua_sync_ensaio.py`, sobre uma cópia da réplica de 22/09,
com o sync real contra a API:
- **Guardas disparam:** banco vivo, mesmo diretório do vivo (o cache do Sleeper seria
  compartilhado), `--confirm-db` divergente, caminho relativo.
- **1º sync:** 22 casos 3 com **linha ESPN do store idêntica em todos**, e o SyncLog com o bloco da
  régua.
- **2º sync:** **zero escrita da régua.**
- O conjunto declarado **diverge na réplica**, como esperado: ela está 2 meses atrás de prod. Prova
  a mecânica, não os valores.

**Testes:** `off26_42_tx_test.py`, **29 testes**:
- McLaurin partindo do estado anterior ao drop → $1 · ano 1 · 2026 · free_agent, com marca, ESPN
  17/20/definitivo idêntico, drop retroativo e projeção 2027 $16;
- waiver em 48h; trade sem drop (régua não chamada); comissário vira pendência; classe Gordon;
- 2º sync sem escrita; modo B + SyncLog;
- regras da cadeia; marcador D2; corte; guarda (d); nascimento; deduplicação do D3.

Os **38 da régua passam sem alteração**, e **33 suítes verdes** (salary_engine 62).

**Pendente (em 18/11):** ensaio na cópia dentro do Render → aprovação → liberação → `--compare` →
smoke. **Executado em 19/11**, ver a subseção seguinte.

**Deriva de documentação (18/11):** o `CLAUDE.md` descrevia o passo 8b antigo e não listava a suíte
nova. **Corrigida em 19/11 (MAN-OFF26-42-CLOSE), a pedido do owner.**

**Observação de campo (18/11, smoke), SEM diagnose:** Keenan Allen aparece no roster do time 8 como
**Ano 1/4** com aquisição **"Startup Auction", $5**. Anotado como **possível ocorrência do
[[OFF26-34]]** (classificação errada do import do leilão de 2026, item 🔲). ⛔ Não diagnosticado nem
corrigido nesta sessão.

#### Liberação em PRODUÇÃO (19/11/2026, owner; registro MAN-OFF26-42-CLOSE)

Execução do owner no Render, com o ensaio e o smoke aprovados no chat de planejamento. ⛔ O Code não
executou nada em produção.

- **Deploy conferido:** commit `45774c4780a69b52afa1b5aaf058daa4b13103fc`. Os hashes de
  `sync_sleeper.py` e `tools/regua_sync_ensaio.py` batem com os do relatório.
- **Ensaio na cópia (19/11, 15:03 UTC):**
  - 1º sync com **contratos 0 · manter 2 · pendências 3 · drops 14**, todos `[CONFERE]`;
  - ESPN sem alteração; intocáveis sem alteração;
  - 2º sync com **zero escrita da régua**;
  - banco vivo inalterado.
- **Produção:**
  - backup `/data/pre_off26_42_regua_tx.db` (**950.272 bytes**, 15:04 UTC);
  - chave `REGUA_POR_TRANSACAO=1` ligada e conferida no Shell;
  - **um sync às 15:10 UTC**;
  - o `--compare` backup × vivo **reproduziu o conjunto declarado nas quatro classes**;
  - o SyncLog traz o resultado da régua.
- **Smoke em tela (owner):**
  - painel com **33 em arbitragem** (30 de antes + 3 novas);
  - folha do Trust The Process em **$156**;
  - timeline do McLaurin com o **drop de 20/10 entre a trade e o add**.
- **Ratificados pelo owner:** a **guarda (d)** (um add com aquisição registrada depois do drop fica
  ancorado) e a **liberação pela chave de ambiente**.

- **Rota de ensaio:** o SSH do Render está indisponível desde 18/11 (autentica e fecha a conexão).
  Os ensaios rodaram **dentro do Render, sobre cópia**, sem dados saírem do Render e sem sanitizador.

**Reparo de dados completo: 5 de 5 (19/11/2026, owner)**
- **Gordon (sid 12495)** aplicado em produção às **18:42 UTC**, depois do aviso à liga, pelo
  `off26_42_fix.py` sem `--exclude`.
  - **Backup:** `/data/pre_off26_42_gordon.db` (**958.464 bytes**).
  - **Conferência prévia** (`--check`): **1/1 a corrigir**, 4 já registrados, **0 bloqueados**,
    **7/7 controles**.
  - **Aplicação:** **1 no devido**; time 12 mantido; ESPN idêntico; folha inalterada.
- **Verificação independente final:** os sids **5927 (McLaurin), 9511 (K. Mitchell), 9502, 12547 e
  12495 (Gordon)** estão em **$1 · ano 1 · início 2026 · free_agent**. Folha da liga em **2314**.
- Isso fecha a pendência 1 da subseção "Execução em PRODUÇÃO" de 18/11 (Gordon não aplicado).

**O que mantém o OFF26-42 ⚠️ (pendência ÚNICA):**
- **Retirar a chave de ambiente**, para que a detecção por transações vire o comportamento
  padrão. Executar **depois de um ciclo completo de waiver sem ocorrência**.
  - ⛔ Não retirada nesta sessão.
  - A retirada é uma mudança de código: o `regua_por_transacao()` sai e o 8b passa `rostered`
    sempre. Junto saem a guarda de fonte que trava a chave e a menção dela na ferramenta de ensaio.

**Registrados à parte nesta sessão** (sem diagnose):
- [[OFF26-45]]: a fila de arbitragem só cresce;
- [[OFF26-46]]: ordem dos eventos na timeline do McLaurin (o nome do time foi anexado ao [[S4]]);
- [[OFF26-47]]: os 8 `unknown` × 0 em revisão pendente.
- **Keenan Allen** (time 8, Ano 1/4, "Startup Auction", $5): já está anexado como possível
  ocorrência do [[OFF26-34]] (classificação do import do leilão de 2026), na seção de lá. Não há
  item novo.

**Testes:** `contract_regua_test.py` — 38 (núcleo puro c/ precedente Jones×Goff em timestamps
reais + ORM em memória + guardas AST). 29 suítes pré-existentes verdes, incl.
`off26_37_a_fix_test` 40/40 (o evento novo da porta não quebra o runner congelado).

**Cross-refs:** [[OFF26-37]] (a régua, no archive), [[OFF26-36]] (as gravações, mesmo diff),
[[WV1]] (consumidor futuro do helper), [[OFF26-34]] (off-label fechado p/ chamadores novos),
[[OFF26-39]] (armadilhas contornadas nas chamadas novas), [[OFF26-11]] (a âncora do veredito),
[[M2]] (o molde da fila), [[S4]] (team_name na UNIQUE).

---

### OFF26-43 — O painel de intertemporada não sabe que a temporada começou

🔲 **Registrado em 09/09/2026 (MAN-OFF26-36-CLOSE) — docs-only; direção do owner dada, F1/F2 não
iniciadas.** Prioridade **Média**. Junta [[M1-FOLLOWUP]] e o achado **(a)** do [[UX33]] numa raiz
só — os dois **fecham por absorção** quando este fechar; o achado **(b)** do UX33 (ordem
declarada × fluxo real) segue separado, no item de lá.

#### As duas faces da mesma raiz

1. **`offseason_mode` não tem porta de desligar.** É setada `"true"` no rollover
   ([offseason.py:777](routes/offseason.py#L777)) e **nunca revertida por código** — medido na F1
   do [[OFF26-9]] e re-medido em 09/09/2026: a flag está `true` com a temporada em curso. Efeitos
   do ruído: banner de cap do [[M1]] persiste ([[M1-FOLLOWUP]]), e desde o [[OFF26-42]] **cada
   sync loga a divergência** fase-derivada × flag (a régua NÃO usa a flag — decisão 6 — mas o log
   é o lembrete de que ela mente).
2. **O passo 6 do painel exibe Pendente para sempre.** A conclusão deriva de
   `CutWindowAudit(is_canonical=True)` — o snapshot da janela selada, **aposentada em 07/08**
   ([[OFF26-1]] ETAPA2). Quem o fluxo de 2026 realmente produz é o `LateDropAudit` da urna
   ([[OFF26-10]]) e a lista de exclusão congelada ([[OFF26-11]]) — detecção ligada ao artefato
   errado (achado (a) do [[UX33]], medido lá).

#### Direção do owner (09/09/2026) — a F2 executa, não rediscute

- O **passo 6 deriva do artefato que existe**: `LateDropAudit` da urna e/ou
  `keeper_exclusion_frozen` (qual dos dois — ou ambos, em E/OU — é decisão de desenho da F1).
- O **painel ganha ação explícita "encerrar intertemporada"** que desliga `offseason_mode`
  (molde dos "✅ Marcar como concluído" dos passos 5/7; @admin_required).
- Absorções no fechamento: [[M1-FOLLOWUP]] e [[UX33]](a) → ✅ por absorção; UX33(b) intocado.

#### Medida provisória (até este item fechar) — comando manual no Render Shell

Conferido contra o schema real (`app_config(key VARCHAR(80) PK, value TEXT)`):

```bash
# leitura (estado atual)
sqlite3 /data/dynasty.db "SELECT key, value FROM app_config WHERE key='offseason_mode';"
# escrita (desliga a intertemporada)
sqlite3 /data/dynasty.db "UPDATE app_config SET value='false' WHERE key='offseason_mode';"
```

⛔ O UPDATE não religa nada sozinho no ciclo que vem: o rollover de 2027 volta a setar `"true"`
normalmente. O passo 6, porém, continua Pendente até a F2 religar a derivação.

**Cross-refs:** [[M1-FOLLOWUP]] (absorvido ao fechar), [[UX33]] (achado (a) absorvido; (b) segue
lá), [[OFF26-9]] (a F1 que mediu a flag sem porta), [[OFF26-1]]/[[OFF26-10]]/[[OFF26-11]] (o
artefato aposentado × os que existem), [[OFF26-42]] (o log de divergência a cada sync), [[M1]]
(o banner que vira ruído).

**Cross-ref (21/09/2026, MAN-FLAGS-CICLO-REG-F1):** a raiz daqui é **um caso** da classe
registrada no [[OFF26-44]] (flags de ciclo sem evento de reset). A F1 de lá **re-mediu o flip**
da medida provisória acima contra o código de 21/09: **nenhum gate funcional interno** — efeito só
em banner, alerta de cap, log do sync e no contrato externo (a réplica do Optimizer). Âncora
atualizada do escritor: [routes/offseason.py:789](routes/offseason.py#L789) (a 777 citada acima
andou).

---

### OFF26-44 — Flags de ciclo do AppConfig sem evento de reset (a classe)

🔲 **Registrado em 21/09/2026 (MAN-FLAGS-CICLO-REG-F1) — F1 read-only FEITA na mesma sessão;
decisão de desenho do owner pendente.** Prioridade **Média**.

**O que é:** as flags de ciclo/fase do `app_config` são gravadas **uma vez por ciclo** e **nada as
devolve** ao estado do início do ciclo seguinte. `offseason_mode` ([[OFF26-43]]) e
`rollover_done` ([[L4]]) são os dois casos já conhecidos — a F1 mostra que são **seis**. O escopo
deste item é **decidir e implementar qual evento devolve cada flag** ao estado inicial do ciclo
seguinte (ou substituí-la por derivação de evidência, no molde do [[OFF26-29]]/[[UX23]]). ⛔ A
decisão é do owner, flag a flag — o alcance difere em cada uma.

**Motivação nova (21/09/2026):** o `app_config` é **contrato externo**. O Optimizer lê sete chaves
(`offseason_mode, rollover_done, rookie_draft_done, auction_done, playoffs_started, season_week,
current_season`) direto do arquivo **e** via `GET /api/offseason/season_flags`, e com a réplica do
`dynasty.db` de produção (Opção C do C12 de lá) essas flags viram **insumo de valoração**. A fase
é decidida por `offseason_mode` primeiro, então hoje o Optimizer não detecta mais temporada
regular (C17 de lá). O custo do defeito deixou de ser ruído de banner.

#### F1 — inventário medido no código de 21/09/2026

Critério: flag cujo valor descreve **em que ponto do ciclo a liga está**. Ficam fora da classe
`current_season` (é o contador do ciclo e o rollover o incrementa corretamente), `cuts_window_open`
(tem abertura e fechamento: [cuts.py:203/214/292](routes/cuts.py#L203)) e as chaves de operação
avulsa (`sync_frozen`, `phantom_league_id`, `keeper_exclusion_frozen`…).

| Flag | Escritor (valor · evento) | Leitores (efeito) | Reset? | Interruptor manual? |
|---|---|---|---|---|
| `offseason_mode` | `true` · rollover ([offseason.py:789](routes/offseason.py#L789)); `false` só no seed ([app.py:424](app.py#L424), insere chave ausente) | banner de offseason ([base.html:172](templates/base.html#L172), via `g_offseason_mode` em [app.py:89](app.py#L89)) — **rótulo**; alerta de cap estourado ([roster.html:72](templates/roster.html#L72)) — **rótulo**; `/api/offseason/status` ([offseason.py:267](routes/offseason.py#L267)) — sem consumidor interno; log de divergência do sync ([sync_sleeper.py:1740](sync_sleeper.py#L1740)) — **log**; `/api/offseason/season_flags` + arquivo — **contrato externo** (fase do Optimizer) | **não** | **não** |
| `rollover_done` | `true` · rollover ([offseason.py:790](routes/offseason.py#L790)) | passo 4 `done` + **once-only do rollover** ([offseason.py:188](routes/offseason.py#L188), recusa 400 em [L737](routes/offseason.py#L737)) — **gate funcional**; `_projection_open` ([league.py:39](routes/league.py#L39)) — **gate de exibição**; `planning_target_season` ([models.py:567](models.py#L567)) — **funcional** (alvo do cap_projector); `rollover_blocks_urn` ([late_drop.py:135](routes/late_drop.py#L135)) — **gate funcional** (agenda da urna); runners one-shot `wa_draft_2026_fix.py`/`off26_37_b_fix.py` (pré-condição `true`); `season_flags` + arquivo — **contrato externo** | **não** | **não** |
| `rookie_draft_done` | `true`/`false` · toggle admin do passo 5 ([offseason.py:835](routes/offseason.py#L835), com `undo`) | passo 5 do painel ([offseason.py:189](routes/offseason.py#L189)) — **rótulo**; botões em [offseason.html:273/279](templates/offseason.html#L273) (JS inline `toggleFlag`); `season_flags` + arquivo — **contrato externo** | **não** | **sim** (undo) |
| `auction_done` | `true`/`false` · toggle admin do passo 7 ([offseason.py:861](routes/offseason.py#L861), com `undo`) | passo 7 do painel ([offseason.py:190](routes/offseason.py#L190)) — **rótulo**; botões em [offseason.html:315/321](templates/offseason.html#L315); `season_flags` + arquivo — **contrato externo** (⛔ **não** é insumo do `planning_target_season`, que usa evidência de `AuctionLog`) | **não** | **sim** (undo) |
| `espn_values_updated` | `true` · passo 3 ([offseason.py:661](routes/offseason.py#L661)) | passo 3 `done` e parte do lock do passo 4 ([offseason.py:181/201](routes/offseason.py#L181)) — **gate funcional atenuado**: o [[OFF26-25]] exige também o import `final` da season alvo, derivado por season; `season_flags` (o Optimizer não lê) | **não** | **não** |
| `season_locked` | `true` · lock do sorteio ([offseason.py:647](routes/offseason.py#L647)) | projeção do board de picks ([picks.py:256](routes/picks.py#L256), `locked` da ordem projetada) — **funcional de exibição**: no ciclo seguinte, sem sorteio da nova season, a ordem projetada por standings ([picks.py:270](routes/picks.py#L270)) sai marcada `locked` antes de o sorteio existir; `season_flags` | **não** | **não** |

**Casos de borda medidos (fora da tabela):**
- `season_closed`: gravada `true` ([offseason.py:377/406](routes/offseason.py#L377)) e **nunca lida**
  por lógica. O passo 1 deriva de `SeasonStandings` da season, e a chave só aparece como rótulo
  `key` e no `season_flags`. É **flag morta**: não tem efeito para resetar, mas vaza no contrato.
- `offseason_step`: **nenhum escritor em código** (só o seed `"0"`); é lida em
  [app.py:91](app.py#L91) e [offseason.py:176](routes/offseason.py#L176). Também é flag morta.
- `playoffs_started`: toggle admin com `undo` ([admin.py:1331](routes/admin.py#L1331)). Ela não fica
  presa por construção, mas **nenhum evento a liga ou desliga**; depende do admin. O Optimizer a
  lê (PRE_PLAYOFF).
- Agenda da urna (`late_drop_opens_at`/`closes_at`): global, sem season, nunca limpa por evento.
  Ela se autoinvalida por data (`_urn_state` → "encerrada"), mas **bloquearia o rollover do ciclo
  N+2** se o ciclo N+1 não usasse a urna (`urn_blocks_rollover` vê agenda setada sem revelação).
  Há escape documentado na própria mensagem de recusa ("limpe a agenda em /late_drop").
- Os passos 1 e 2 do painel **não pertencem à classe**: derivam de dados por season
  (`SeasonStandings`, `DraftLotteryResult` da season+1) e "resetam" sozinhos. É o desenho a
  imitar.

**Réplicas fora do Python de rotas/models (pergunta obrigatória):**
- **JS inline:** `toggleFlag(...)` em [offseason.html](templates/offseason.html) (passos 5/7) e o
  `fetch('/api/admin/playoffs_started')` em [admin.html:270](templates/admin.html#L270). **Nenhum
  JS lê** `offseason_mode`/`rollover_done` — só Jinja server-side (`base.html`, `roster.html`).
- **Scripts:** `wa_draft_2026_fix.py` e `off26_37_b_fix.py` (pré-condição `rollover_done=true`;
  runners one-shot já executados); `migration_add_season_flags.py` (seed histórico de três chaves);
  `ensaio_janela_selada.py` (não toca flag de ciclo).
- **Consumidores externos:** o Optimizer (arquivo + HTTP `season_flags`, sete chaves). Nenhum no
  Predictor (varrido).
- **Comentários sem efeito:** `contract_regua.py:48`, `sync_sleeper.py:1524`, `routes/roster.py:98`,
  `routes/draft_import.py:124`, `models.py:510/565`.

**Refutação de premissas (21/09/2026):**
1. *"`offseason_mode` gateia só cosmético"* (F1 do [[OFF26-9]], 17/06): **CONFIRMADA** no código
   atual, com um acréscimo. Os leitores internos são dois rótulos (banner e alerta de cap) e um log
   (sync, desde o [[OFF26-42]]), e não há gate funcional: `_get_step_statuses`, `do_rollover`, a
   urna e a régua do sync **não leem** a flag. O que mudou de categoria foi o **leitor externo**.
2. *"Nenhum código grava `false`"* (medição do Optimizer): **CONFIRMADA**. O único `false` vem do
   seed ([app.py:424](app.py#L424)), que só insere chave ausente.
3. *"Depende de admin desligar manualmente"* (redação do [[M1-FOLLOWUP]]): **REFUTADA**. **Não
   existe interruptor** de `offseason_mode` na UI nem em rota. O único caminho é o UPDATE manual no
   Render Shell (medida provisória do [[OFF26-43]]). `rookie_draft_done`, `auction_done` e
   `playoffs_started` têm `undo`; `offseason_mode` e `rollover_done`, não.
4. *"23 models, a 24ª tabela seria `contract_pendencies`"* (handoff): **o número está certo, a
   leitura precisa de ajuste**. Medido no `models.py` de 21/09: **24 classes `db.Model` ↔ 24
   `__tablename__`**. O `CLAUDE.md` dizia 23 e a lista dele não tinha o `ContractPendency`
   ([[OFF26-42]], 09/09), que era de fato a 24ª. O banco local tem 23 tabelas porque
   `contract_pendencies` nasce no boot (`db.create_all`) e o `dynasty.db` local é anterior a ela.
   `CLAUDE.md` corrigido nesta sessão.

**Opções de desenho (nenhuma decidida):**
- **Evento único de "abertura de ciclo"** (fechar a season / passo 1) que devolve todas as flags ao
  estado inicial. É simples, mas acopla flags com alcances diferentes.
- **Reset por flag no evento natural dela**, que é a direção do [[OFF26-43]] para `offseason_mode`
  ("encerrar intertemporada").
- **Derivação por evidência + season**, no molde dos passos 1-2 e do [[OFF26-29]]/[[UX23]]. Elimina
  a flag, mas quebra o contrato externo se as chaves sumirem: exige manter as chaves como
  **projeção derivada** ou coordenar com o Optimizer.
- ⛔ Toda opção que mexe em `rollover_done` tem de atualizar junto a guarda
  `cap_projetado_test.TestGateSemPromessaFalsa` ([[L4]]) e rever o once-only do rollover. Com a
  flag em `false` e os gates do passo 4 abertos, o rollover **rodaria de novo sobre a mesma
  season**.

**Cross-refs:** [[OFF26-43]] (caso `offseason_mode`, com direção do owner), [[L4]] (caso
`rollover_done` — segue item próprio), [[M1-FOLLOWUP]] (sintoma do banner — segue item próprio,
absorvido pelo OFF26-43; repriorizado nesta sessão), [[OFF26-9]] (a F1 de 17/06), [[OFF26-25]]
(gate mecânico que atenua `espn_values_updated`), [[OFF26-29]]/[[UX23]] (predicado por evidência,
o molde), [[M16]] (projeção de picks que lê `season_locked`).

**Fases:** F1 ✅ (21/09/2026, esta seção) → decisão de desenho do owner (flag a flag) → F2.

---

### OFF26-45 — A fila de arbitragem só cresce: claims depois de 48h viram sinal divergente

🔲 **Registrado em 19/11/2026 (MAN-OFF26-42-CLOSE), só registro: sem diagnose, sem decisão.**
Prioridade **Média**.
- Cada pendência aberta bloqueia só o contrato do seu jogador, e todas estão a $1.
- Mas a fila deixa de ser um instrumento de arbitragem quando ninguém consegue esvaziá-la.

**O que se observa (smoke de 19/11, owner):**
- **33 pendências abertas** em `/admin/arbitragem`, **nenhuma com veredito desde setembro**.
- **4 já superadas** por um caso 3 posterior aplicado: sids **11539, 2505, 7839, 96**. Seguem abertas,
  e o OFF26-42 deixou de propósito sem tocá-las (fora do escopo).
- **A fila cresce a cada rodada de waiver.** Na temporada, o Sleeper põe todo FA em waiver no lock
  semanal. Então um claim feito **mais de 48h depois do drop** chega pelo canal `waiver`, mas com
  Δ acima da janela, e cai em `sinal_divergente`.
- Insumo já medido: o achado lateral da ocorrência McLaurin no [[OFF26-42]] (23 de 26 da coorte eram
  `sinal_divergente` de waiver, com Δ de 68h a 1283h).

**A questão de fundo é uma decisão de LIGA, não de código:** o critério da janela.
- **Estrita:** Δ ≤ `waiver_clear_days` × 24h, a partir do drop. É a régua canônica do [[OFF26-37]].
- **Ciente do lock semanal:** o jogador dropado fica em waiver até o processamento seguinte, e o
  claim nesse processamento conta como "dentro da janela".

⛔ A régua do [[OFF26-37]] é fechada; mudar o critério exige uma decisão explícita da liga. A
política da fila (o que fazer com as superadas e as abertas por waiver tardio) é decisão do owner.

**Não fazer neste item sem decisão:** fechar, decidir ou reclassificar as pendências existentes;
alterar `decide_readd` ou a janela.

**Cross-refs:** [[OFF26-42]] (a fila e a régua no sync), [[OFF26-37]] (a régua canônica, no
archive), [[REG1]] (pauta de regulamento vizinha: FA add × waiver claim), [[M2]] (molde da fila).

---

### OFF26-46 — Timeline do McLaurin: valorização do ano 3 aparece depois do add de outubro

🔲 **Registrado em 19/11/2026 (MAN-OFF26-42-CLOSE), observação de campo do owner no smoke; só
registro, sem diagnose.** Prioridade **Baixa** (display; nenhum contrato ou folha muda).

**O que se observa:** na página do **McLaurin** (5927), o evento de **valorização do ano 3**, gravado
no rollover de **agosto**, aparece **depois** do add de **outubro** na ordem da timeline. A ordem
esperada é a cronológica: rollover (ago) → trade → drop (20/10) → add (23/10).

**Não presumir a causa.** Candidatos a medir na F1, sem preferência:
- o critério de ordenação da timeline;
- a data que o evento de rollover carrega: gravado ao vivo, pelo backfill do [[OFF26-36]] ou pelo
  rebuild do [[F8]];
- a interação com o evento retroativo de drop do [[OFF26-42]].

**Metade irmã da mesma observação:** o drop mostra o nome atual do time 2 e a trade mostra o nome
antigo. Está anexada ao [[S4]] (o nome do time copiado no momento da gravação), não a este item.

**Cross-refs:** [[OFF26-36]] (evento de rollover na timeline, no archive), [[OFF26-42]] (D3, drop
retroativo), [[S4]], [[UX13]] (outro achado de exibição da timeline).

---

### OFF26-47 — Verificação: 8 jogadores com aquisição `unknown` × 0 em revisão pendente

🔲 **Registrado em 19/11/2026 (MAN-OFF26-42-CLOSE), dúvida a verificar; só registro, sem
diagnose.** Prioridade **Baixa** até a leitura: pode ser só uma revisão concluída.

**A dúvida:**
- **Em 18/11**, produção tinha **8 jogadores com `acquisition_type = 'unknown'`**: sids **12634,
  12491, 13297, 13333, 7562, 12961, 5119, 11593**.
- **Em 19/11**, o painel mostra **0 em revisão pendente**.
- Não se sabe se os 8 foram revisados (o tipo continua `unknown`, com `needs_review` limpo), se foram
  reclassificados ou se saíram da contagem por outro motivo.
  - Exemplo de outro motivo: a fila do [[M2]] conta só `needs_review=1 AND is_dropped=0`.
- ⛔ O sync de 19/11 não escreve `acquisition_type` fora do caso 3 da régua, que deu 0 contratos.

**Consulta só de leitura para o owner** (Render Shell do Manager). Ela não escreve nada (`-readonly`):
```
sqlite3 -readonly -header -column /data/dynasty.db "SELECT p.sleeper_player_id AS sid, p.name, p.team_id, p.acquisition_type AS acq, p.needs_review AS rev, p.is_dropped AS dropado, p.salary, p.contract_year AS ano, p.contract_start_season AS css, p.updated_at FROM players p WHERE p.sleeper_player_id IN ('12634','12491','13297','13333','7562','12961','5119','11593') ORDER BY p.sleeper_player_id;"
sqlite3 -readonly -header -column /data/dynasty.db "SELECT p.sleeper_player_id AS sid, h.event_type, h.season, h.salary, h.created_at, substr(h.notes,1,80) AS notas FROM player_history h JOIN players p ON p.id = h.player_id WHERE p.sleeper_player_id IN ('12634','12491','13297','13333','7562','12961','5119','11593') AND (h.event_type = 'review_approved' OR h.created_at >= '2026-11-18') ORDER BY p.sleeper_player_id, h.created_at;"
```
**Leitura:**
- `rev = 1` e `dropado = 0` em algum deles → a contagem do painel diverge (item ganha diagnose);
- `rev = 0` com `review_approved` → foram revisados mantendo `unknown`;
- `acq` diferente de `unknown` → foram reclassificados (a 2ª consulta mostra por qual evento).

**Cross-refs:** [[M2]] (a fila de revisão), [[OFF26-42]] (o smoke onde a dúvida apareceu),
[[OFF26-26]] (a classe de stubs `unknown` criados pelo sync).

---

## Temporada 2026 — campanha SEA26 (pick'em multi-liga + confrontos)
🔲 **Registrada em 09/09/2026 — MAN-SEA26-REG (registro apenas; zero código, zero decisão de
implementação).** A temporada começou em **09/09/2026**; a aposta semanal de palpites do grupo
vive hoje **fora de qualquer sistema**, e a campanha a traz para o Manager — que já tem
**identidade** (OAuth, [[M12]]/[[M17]]) e **ingestão do Sleeper**. O mesmo dado serve a uma tela
de confrontos para o **podcast semanal**.

⛔ **Nada nesta campanha toca cap, contrato, salário, `salary_engine`, sync de rosters ou o
schema existente — só tabelas ADITIVAS.** O `dynasty.db` é contrato externo lido pelo
`fantasy_optimizer` e pelo `predictor`: a campanha acrescenta tabelas, não altera as que eles
leem.

**As três ligas, em duas plataformas:**

| liga | plataforma | times | tipo | pick'em |
|---|---|---|---|---|
| **Dynasty SB** | Sleeper | 12 | confrontos (playoffs 15–17) | vencedor de cada confronto |
| **Chopp** | Sleeper | 13 | **guilhotina** (12 eliminações, semanas 1–12) | **time eliminado** |
| **ESPN** | ESPN | 12 | confrontos (playoffs 15–17) | vencedor de cada confronto — **gated pelo [[SEA26-4]]** |

**Dependências:** [[SEA26-1]] → [[SEA26-2]]; [[SEA26-1]] → [[SEA26-3]]; [[SEA26-4]] é **gate**
da liga ESPN nos três; [[SEA26-5]] depende de [[SEA26-3]] + [[SEA26-4]] e está **fora do caminho
crítico**.

#### ⚠️ Onde esta campanha MORA — a decisão D do [[O6]] foi avaliada e NÃO pôde ser aplicada

A decisão (c) do [[O6]] (13/08/2026) diz que campanha nova nasce em **arquivo próprio**, mas
condiciona: *"junto com o retrofit do auditor para múltiplos arquivos (invariante V7)"*. **O
retrofit não foi feito** — e a consequência foi **medida nesta sessão, não suposta**: com a row
no Status Rápido do ativo e a seção em arquivo separado, `tools/backlog_audit.py` falha com
`V4 ... row SEA26-1 do Status Rápido (🔲) sem seção detalhada no ativo` (**exit 1**, reproduzido
em fixture temporária). Seriam **5 violações**, uma por item.

**Portanto: campanha registrada NO ATIVO**, com a pendência de retrofit anotada no [[O6]]. Este
bloco `##` existe para que o split futuro seja **mecânico** — move-se o bloco inteiro, sem
julgamento caso a caso (o resíduo que a F1 do O6 mediu na família OFF26 **não** se repete aqui:
nasceu tudo sob um header só, com prefixo único).

---

### SEA26-1 — Cadastro de ligas/participantes + ingestão de confrontos via Sleeper

🔲 **Registrado em 09/09/2026 (MAN-SEA26-REG)** — Prioridade **Alta** (é a base: [[SEA26-2]] e
[[SEA26-3]] dependem dela). **Absorve o [[L2]]** — ⛔ o L2 não é reaberto como item separado;
fecha por absorção quando este fechar.

**Escopo declarado pelo owner:**

- **Ligas configuráveis**, não constantes de código: `id` da liga, **plataforma**, **tipo**
  (`confrontos` × `guilhotina`), **semanas de playoff** e **formato da chave**. ⭐ O tipo é o
  discriminante que faz a mesma base servir a Dynasty/ESPN e ao Chopp — e é o que o [[SEA26-2]]
  lê para saber **o que** se palpita em cada liga.
- **Mapa usuário↔time POR LIGA.** ⚠️ **Observação estrutural (medida, e é a razão de a tabela ser
  nova):** o `User` de hoje tem **um** `team_id` — vínculo de liga única, montado no [[M12]] e
  consumido pelo [[M17]] (`inject_user_team`, time padrão do `/`). Os participantes **diferem
  entre as três ligas**, então o vínculo da campanha é **N:N (usuário × liga × time)** e não cabe
  em `User.team_id`. ⛔ **Não alterar `User.team_id`** — ele segue sendo o vínculo da Dynasty que
  as telas de cap usam.
- **Ingestão de matchups por semana e o resultado**: quem venceu (ligas de confronto) e **quem
  foi eliminado** (guilhotina). Fonte: `/league/<id>/matchups/<week>` do Sleeper — o endpoint que
  o [[L2]] já previa.
- **Só Sleeper nesta fatia** (Dynasty e Chopp). A liga ESPN entra **se e quando** o [[SEA26-4]]
  disser como.

**Questões em aberto (⛔ não arbitradas aqui):**

1. **Eliminação na guilhotina é derivada ou lida?** O Sleeper não tem conceito de "eliminado" —
   deriva-se do menor score da semana, ou lê-se do estado do roster? O critério precisa ser
   **único e auditável**, porque é o gabarito do palpite do Chopp.
2. **Empate de pontuação** — na guilhotina (quem cai) e no confronto (quem vence): o Sleeper
   permite empate. O gabarito precisa de regra; ver a mesma questão no [[SEA26-2]].
3. **Cadência da ingestão**: junto do sync de rosters existente (reflexivo e frequente) ou job
   próprio por semana? ⛔ O sync atual **não** pode ganhar dependência nova sem revisar o freeze
   administrativo e a régua de contrato ([[OFF26-42]]) que já vivem nele.

**Cross-refs:** [[L2]] (absorvido), [[M12]]/[[M17]] (identidade existente, que NÃO serve sozinha),
[[SEA26-2]]/[[SEA26-3]] (dependentes), [[SEA26-4]] (gate da ESPN).

---

### SEA26-2 — Pick'em semanal das três ligas

🔲 **Registrado em 09/09/2026 (MAN-SEA26-REG)** — Prioridade **Alta**. Depende do [[SEA26-1]].
⭐ **As regras abaixo foram FECHADAS pelo owner em 09/09/2026** — a F1/F2 executa, não rediscute.
Em aberto **só o prêmio**, que ⛔ **não bloqueia** a implementação.

#### O que se palpita

| liga | palpite | semanas | pontuação |
|---|---|---|---|
| Dynasty · ESPN | **vencedor de cada confronto** (6/semana) | 1–14 regulares + 15–17 playoffs | **1 ponto** por confronto acertado |
| Chopp | **time eliminado** | **1–12** | **nº de sobreviventes da semana, mínimo 3** |

**Playoffs (Dynasty/ESPN):** semanas 15–17, **só a chave de cima**, **2+2+1 = 5 confrontos**.

**Chopp, semana a semana:** 12 · 11 · 10 · 9 · 8 · 7 · 6 · 5 · 4 · **3 · 3 · 3** (o piso de 3
segura as semanas 10–12, quando sobram 3, 2 e 1).

#### ⭐ Conferência aritmética dos tetos (feita nesta sessão) — fecha, e DERIVA dois fatos

Os tetos declarados pelo owner (**89 / 89 / 81**) foram recalculados a partir das regras, e o
resultado **confirma as regras E fixa dois parâmetros que o enunciado não declarava**:

- **Dynasty/ESPN = 89** ⇒ `14 × 6 + 5`. ⭐ **A temporada regular do pick'em é de semanas 1–14** —
  é o **único** número de semanas que produz 89 (13 dariam 83; 15 dariam 95). Fica pinado aqui
  para a implementação não ter que adivinhar.
- **Chopp = 81** ⇒ soma exata das 12 eliminações com o piso de 3. ⭐ **Logo o Chopp NÃO tem
  palpite de confronto** — se tivesse, o teto seria maior que 81. (Coerente com a guilhotina: 13
  times é ímpar e não há confronto direto.)
- **Ranking geral = teto 259** (`89 + 89 + 81`).

⛔ Esta conferência **não altera regra nenhuma** — ela existe para que a spec seja
**auto-verificável** e para que qualquer divergência futura entre teto e regra apareça como
**erro**, não como interpretação.

#### Lock, ranking e desempate

- **Lock único no kickoff do primeiro jogo da semana.** Molde da **urna** ([[OFF26-10]]): lock por
  horário, **sem revelação antes do lock** — nenhum participante vê palpite alheio enquanto a
  janela está aberta. ⚠️ **Diferença do molde a decidir (aberta):** na urna o horário era **posto
  pelo admin**; aqui o kickoff é **fato do calendário da NFL** — derivar automaticamente ou manter
  o horário administrado? A urna prova que o mecanismo funciona nas duas formas; a escolha é de
  operação.
- **Ranking por liga** + **ranking geral** somando as três, **só para quem participa das três**.
  **Sem prêmio** definido (em aberto; não bloqueia).
- **Desempate:** (1) mais acertos em **playoffs**; (2) mais acertos na **semana mais recente**.
  ⚠️ **Vão aberto registrado:** o Chopp **não tem playoffs** (acaba na semana 12), então o
  critério (1) é **vazio** no ranking isolado dele — lá o desempate cai direto no (2). Não é
  objeção: é o caso que a implementação precisa tratar sem inventar regra.

#### Backfill da semana 1

Os palpites da semana 1 foram coletados **fora do sistema** (a temporada começou antes de a
campanha existir). Entram por **entrada manual do admin**, **marcados como backfill** — o marcador
é o que preserva a auditoria: distingue palpite selado pelo mecanismo de palpite transcrito por
humano, para sempre.

#### Questões em aberto (⛔ não arbitradas)

1. **Empate no confronto** (o Sleeper permite): o palpite vira acerto, erro ou anulado (ninguém
   pontua)? Mesma questão do gabarito no [[SEA26-1]].
2. **Ausência de palpite** no lock: zero pontos (silêncio = erro) ou o participante fica fora da
   semana? Afeta o ranking geral, não só a semana.
3. **Prêmio** — em aberto por decisão do owner; ⛔ não bloqueia.

**Cross-refs:** [[SEA26-1]] (a base e o gabarito), [[SEA26-3]] (a tela que alimenta o palpite),
[[OFF26-10]] (o molde de lock/revelação, já provado em produção), [[M17]] (identidade do
participante logado).

---

### SEA26-3 — Tela de confrontos para o podcast

🔲 **Registrado em 09/09/2026 (MAN-SEA26-REG)** — Prioridade **Média**. Depende do [[SEA26-1]].

**Escopo:** por confronto, **escalações lado a lado**, **pontos reais** e a **projeção da própria
plataforma** (Sleeper — não projeção nossa). Alvo de leitura: **desktop**, porque o uso é o
**podcast semanal** (tela compartilhada, lida ao vivo).

⭐ **A mesma tela alimenta o palpite do [[SEA26-2]]** — uma superfície, dois usos: quem vai
palpitar já está olhando exatamente a informação que fundamenta o palpite. É o que evita construir
duas telas com o mesmo dado.

**Questões em aberto (⛔ não arbitradas):** de onde vem a projeção por jogador na leitura semanal
(campo do matchup × endpoint separado) e o que a tela mostra **depois do lock** — os palpites de
todos (revelação, molde urna) ou só o próprio.

**Cross-refs:** [[SEA26-1]] (dependência), [[SEA26-2]] (o palpite que ela alimenta), [[SEA26-5]]
(o cruzamento de projeções que ela receberia depois), [[L1]]/[[L3]] (precedentes de tela de liga).

---

### SEA26-4 — Probe ESPN: a API de fantasy responde a partir do Render?

🔲 **Registrado em 09/09/2026 (MAN-SEA26-REG)** — Prioridade **Média**; natureza **operacional,
read-only**. É **GATE**: decide se a liga ESPN entra em [[SEA26-1]]/[[SEA26-2]]/[[SEA26-3]].

**O que medir:** se a **API de fantasy da ESPN** responde **a partir do ambiente do Render**,
usando a biblioteca **`espn-api`** (github.com/cwendt94/espn-api). Liga privada exige os cookies
**SWID** e **ESPN_S2** — ⛔ **em variável de ambiente, NUNCA no repo** (mesma disciplina de
`SECRET_KEY`/`GOOGLE_CLIENT_SECRET`, já estabelecida no deploy).

**Veredito esperado (binário, e é o que o gate consome):**
**(a) viável no servidor** → a ingestão da ESPN nasce como a do Sleeper; ou
**(b) exige coleta local + rota de ingestão** → o dado é colhido fora e entra por porta própria,
como já se faz com o PDF da ESPN no import de valores.

⚠️ **[[E3]] é evidência ADJACENTE, não o mesmo caso — e a distinção importa para não prometer nem
condenar cedo demais.** O que o [[E1]]/[[E3]] mediram é o **site da ESPN bloqueando o IP de
datacenter do Render** ao baixar o **PDF** de valores (anti-bot em página pública). Aqui a
superfície é **outra**: host de API de fantasy, autenticação por **cookie de sessão** e biblioteca
cliente. O precedente é **motivo para medir antes de prometer** — não é resultado já conhecido.
⛔ Nenhuma promessa de ESPN nos outros itens antes deste probe.

**Cross-refs:** [[E3]]/[[E1]] (o precedente adjacente, superfície distinta), [[SEA26-1]] (quem
consome o veredito), [[SEA26-5]] (que também depende dele).

---

### SEA26-5 — Cruzamento de fontes de projeção na tela de confrontos

🔲 **Registrado em 09/09/2026 (MAN-SEA26-REG)** — Prioridade **Baixa**. Depende do [[SEA26-3]]
(a tela) e do [[SEA26-4]] (o acesso à ESPN). ⛔ **Explicitamente FORA do caminho crítico do
pick'em** — registrado pelo owner como melhoria da tela, não como requisito do jogo.

**Escopo:** exibir, lado a lado na tela do [[SEA26-3]], a projeção de **Sleeper × ESPN × fonte
externa**, para leitura comparativa durante o podcast.

**Questão em aberto (⛔ não arbitrada):** qual é a **fonte externa** e sob que licença/limite de
uso — decisão do owner. Enquanto o [[SEA26-4]] não fechar, a coluna ESPN deste item é hipotética.

**Cross-refs:** [[SEA26-3]] (a tela hospedeira), [[SEA26-4]] (o gate do acesso ESPN),
[[T2]] (precedente de fonte externa cacheada — dynasty values do FantasyCalc).

---

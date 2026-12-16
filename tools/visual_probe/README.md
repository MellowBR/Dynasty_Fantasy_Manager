# visual_probe — sonda de validação visual (item O7)

Mede **layout renderizado** (Chromium via Playwright), que é o que nenhuma suíte de
unidade e nenhuma leitura de HTML alcançam.

```bash
python tools/visual_probe/cli.py            # suíte completa (~20s) — exit ≠ 0 em achado NOVO
python tools/visual_probe/cli.py --list     # cobertura, larguras e os motivos de cada uma
python tools/visual_probe/cli.py --page league --width 1280
python tools/visual_probe/cli.py --keep     # preserva HTML + screenshots do run
```

## Por que ela existe

Na saga do **L3** (13/08/2026) **três gerações de validação queimaram num dia**, cada uma
nascida de um defeito que a anterior **aprovou**:

| Geração | Mediu | Deixou passar |
|---|---|---|
| regex sobre HTML | valores, payloads, queries | **layout** — aprovou 12 cards com o texto **sobreposto** |
| geometria | colisão, transbordo, overflow | **uniformidade** — anatomias diferentes entre cards vizinhos |
| assinatura de anatomia | estrutura repetida entre N irmãos | — |

## As duas famílias de verificação

- **Geometria** — colisão entre caixas de texto **não-aninhadas**, transbordo para fora
  do container e overflow horizontal do documento (**com o elemento culpado nomeado**,
  que é o que distingue tabela larga pré-existente de defeito novo).
- **Anatomia** — assinatura `classe@topo` de cada linha, comparada entre irmãos.
  ⚠️ O `left` **não** entra na assinatura: ele varia com a largura do **texto**
  (`$5/$200` × `$180/$200`) — isso é dado, não anatomia. Alinhamento de coluna é
  verificação separada.

## Cobertura — o critério decide a lista

- **Anatomia** só onde houver **N irmãos gerados pelo MESMO loop de template, em layout
  LIVRE (flex/grid), que DEVEM parecer idênticos**.
  ⛔ Tabela não entra (`<table>` alinha por construção). ⛔ Irmão que pode divergir
  legitimamente não entra — é por isso que a matriz do `/picks` fica só na geometria
  (célula vazia × preenchida × trocada divergem de propósito).
- **Geometria** em superfície densa de instância única. A **navbar vive no `base.html`**,
  então é medida em toda página, de brinde.
- **Páginas montadas por `fetch`** não medem em `file://` (o HTML salvo não tem quem
  responda aos fetches). Elas entram com `servidor: True` + `espera: <seletor>`: o driver
  sobe um **servidor efêmero** (mesma cópia do banco, porta livre, só quando uma dessas
  páginas está na seleção), injeta o cookie de sessão e só mede depois que o seletor de
  espera fica visível. Sem `espera` a configuração é recusada (página vazia não
  transborda — seria verde sem prova). O `--css` também vale para elas (a folha é
  servida por rota interceptada).
  - **Coberta:** o **planejador de elenco** (`/cap_projector`, C2 fatia 1, 11/12/2026).
    Controle positivo medido: com o CSS anterior à fatia, 390px acusa
    `overflow_documento` (a tabela transbordava a página); com o atual, verde.
    Desde a fase 1 do C2 (MAN-C2-F2B, 14/12/2026) a espera é `#proj-cap-bar`, que fica
    visível quando o `/budget` responde (a legenda do horizonte saiu da tela).
  - **Coberta (C3 fatia 3, MAN-C3-F2C, 14/12/2026):** o planejador **no modo de projeção**
    (`planejador_projecao`). Duas chaves novas na config:
    - `preparo` — nome de uma preparação do driver (`cli.PREPAROS`; nome desconhecido é
      recusado pela validação). `projecao_sintetica` grava 13 semanas de produção sintética e
      roda o estimador real **só na cópia temporária**, e recusa se o banco aberto não for ela;
    - `clique` — seletor clicado depois de `antes` ficar visível (sem `antes` a config é
      recusada); a medição espera `espera` (`#proj-nota`, o texto da estimativa).
    Controle positivo medido: com o seletor forçado a 520px por `--css`, 390px acusa
    `overflow_documento` com culpado `div.modo-seletor`; com o CSS atual, verde.
  - **Coberta (SEA26-3 fatia 2, MAN-SEA26-3-F2B, 16/12/2026):** a tela de **confrontos**
    (`/confrontos`), que lê o Sleeper ao abrir. O preparo `confrontos_fixture` troca a leitura de
    rede pela fixture congelada da fatia 1 (semana 15, antes dos jogos) — sem rede e sem banco.
    Controle positivo medido: com a faixa rolando na horizontal (CSS anterior), 54 achados de
    transbordo e exit 1; com a faixa que quebra em linhas, verde.
    AJUSTE3 (16/12/2026): mais duas visões da mesma tela com a fixture —
    `confrontos_nome_longo` (nome de time mais longo no cabeçalho) e `confrontos_s14`
    (semana jogada, com titular em BYE e reservas em IR).
  - **Fora:** `/trades` (9 fetches) — não pedido; mesma receita quando for.

`--list` imprime a cobertura vigente e a justificativa de cada largura.

## ⭐ `--css` — o controle positivo (não é enfeite)

```bash
git show <rev>:static/style.css > /tmp/antigo.css
python tools/visual_probe/cli.py --css /tmp/antigo.css --page league
```

Troca **só a folha de estilo** e roda a **mesma página**. Serve para provar que o
instrumento **enxerga** o defeito antes de o verde dele valer alguma coisa.

> **A regra que pagou caro:** um detector que só sabe dizer "não" precisa de controle
> positivo. Durante o L3, um poller sem controle deu **falso TIMEOUT de 10 minutos**
> sobre um deploy que já estava no ar.

Demonstração registrada (13/08/2026), contra o CSS pré-FIX-UX (`478b915`):

| | exit | 1280px | 1024px |
|---|---|---|---|
| CSS atual | **0** | 0 achados | 0 achados |
| CSS pré-FIX-UX (controle) | **1** | **37 colisões** | **26 colisões** |

Entre elas, o sintoma literal do screenshot do owner: `"PROV" x "PROV"` (as duas tags
empilhadas) e o rótulo do bid sobre o item de cap.

## Defeito conhecido × regressão nova

`core.KNOWN_DEFECTS` registra dívida **já rastreada no backlog**:

- achado que **casa** uma entrada → **reportado, não bloqueia**;
- achado que **não casa** → **novo, bloqueia** (`exit 1`);
- entrada que **não reproduz** → avisada em voz alta (defeito corrigido: remover daqui).

O casamento exige tipo + página + largura **e** que os culpados sejam **subconjunto** dos
registrados: se um elemento novo entra na conta, deixou de ser o defeito conhecido e
volta a bloquear. ⛔ Entrada aqui **exige item no backlog** — é registro de dívida, não
tapete.

**Hoje o registro está VAZIO — e esse é o estado saudável.** Nasceu com uma entrada
(`UX16`, transbordo da navbar a ~860px) e ela saiu em 13/08/2026 **por indicação da
própria sonda**: com o defeito corrigido, o relatório passou a dizer
`ℹ️ conhecido(s) que NÃO reproduziram: ['UX16'] — remover de KNOWN_DEFECTS`.

O ciclo fechou nos dois sentidos em menos de um dia: na estreia a entrada **bloqueou**
(4 culpados registrados × 5 medidos), e no fix ela **avisou que era hora de sair**.

## Perfil de execução

**Sem app de pé** (test client) · **sem login real** (cookie de sessão injetado) ·
**sem rede** (`run_sync` neutralizado) · **sem estado** (o banco é **copiado** para um
diretório temporário e é essa cópia que o app abre via `DYNASTY_DB` — o `dynasty.db` real
nunca é aberto para escrita). Custo medido: **~20s** a suíte completa (4 páginas × 4
larguras).

⛔ **Sem Playwright/Chromium a sonda ABORTA (`exit 2`) — nunca "passa".** Instalar com
`pip install playwright && playwright install chromium`.

## Limites declarados

- Mede o **estado padrão** da página: estados revelados por `:hover` ficam fora (o filtro
  de `opacity: 0` / `visibility: hidden` existe porque o `.pick-edit-btn` invisível
  produzia 2 "colisões" a 390px que ninguém vê).
- Avatares e fotos remotas não carregam sob `file://` — têm `onerror` que os esconde, o
  mesmo caminho de um avatar ausente em produção.
- Anatomia com menos de 2 irmãos **não prova nada** e é reportada como `n/a` — ausência
  de cobertura, não aprovação.

## Testes

`python visual_probe_test.py` (28) exercita o **núcleo puro**: classificação
novo × conhecido, exit code, detecção de anatomia divergente, integridade da config e as
guardas do instrumento (o `--css` existe, a sonda não degrada para verde sem browser,
roda sobre cópia do banco, ignora pares aninhados, nomeia o culpado do overflow).

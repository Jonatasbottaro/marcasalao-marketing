# Auditoria de responsividade e acessibilidade do Video Studio — N-003 CP-04

Data: 2026-12-02. Branch: `codex/n003-operational-readiness` (empilhada sobre a base da
PR #40). Método: medição real no Chromium via Playwright contra o servidor
`tools/video_studio.py` com bundle compilado, com dados semeados pela própria UI (dois
trabalhos, um modelo e um lote enfileirado). Nenhuma conclusão aqui veio de inspeção de CSS.

## 1. Como a medição foi feita

Sonda transitória `.workspace/tmp/n003/probe_responsive.py` (fora do Git) percorreu as
larguras exigidas — **320, 360, 390, 430, 768, 1024 e 1440 px** — nas três abas React/Astryx
(Trabalhos & Projetos, Fila, Revisão & Entrega) e, nas duas primeiras, também com os diálogos
`#batch-export-dialog` e `#tpl-create-revision` abertos. Para cada combinação registrou:

- `docOverflow`: `documentElement.scrollWidth` contra a largura do viewport;
- `offenders`: elementos visíveis cujo retângulo cruza a borda do viewport sem estar dentro
  de um ancestral com `overflow-x` próprio;
- `clipped` / `scrollRegions`: regiões com `scrollWidth > clientWidth`, separadas por
  `overflow-x` rolável (`auto|scroll`) ou não;
- `smallTargets`: elementos interativos com lado menor que 24 px (WCAG 2.5.8);
- erros de JavaScript e respostas HTTP ≥ 400.

Evidência bruta: `.workspace/logs/n003/CP-04-responsive-sweep.json` (antes),
`.workspace/logs/n003/CP-04b-responsive-after.json` (depois),
`.workspace/logs/n003/CP-04-layout-detail.json` e capturas em
`.workspace/logs/n003/after-shots/`.

## 2. Defeito real encontrado e corrigido

### 2.1 Duplo contêiner de rolagem cortava a tabela do Astryx

O `Table` do `@astryxdesign/core` já provê sua própria região rolável
(`.astryx-table-scroll-wrapper`, `overflow-x: auto`) e sangra exatamente até a borda do
`Card`. O código do Studio embrulhava esse componente em `div.astryx-table-scroll`
(`width: 100%; overflow-x: auto`), criando um **segundo** contêiner de rolagem mais estreito
que o primeiro.

Medido em 320 px, antes da correção:

| Elemento | x | largura | `overflow-x` |
| --- | --- | --- | --- |
| wrapper do Studio (`.astryx-table-scroll`) | 40 | 240 | `auto` |
| wrapper do Astryx (`.astryx-table-scroll-wrapper`) | 24 | 272 | `auto` |
| `<table id="works-table">` | 24 | 1251 | — |

Ou seja: o wrapper do Studio tinha 240 px de área útil para exibir um filho de 272 px,
recortando 16 px de cada lado da tabela e oferecendo duas barras de rolagem concorrentes
para o mesmo conteúdo. O mesmo valia para `#projects-table` e para todas as larguras
(1440 px: wrapper 1040/1056 contra tabela de 1251).

Correção: remover o embrulho redundante em
`tools/studio/frontend/src/components/WorksAndProjectsTab.jsx` (dois pontos) e a regra morta
`.astryx-table-scroll` em `tools/studio/frontend/src/styles/studio-astryx.css`. A rolagem
horizontal passa a ser a do próprio componente, como o design system prevê.

Depois da correção, em 320 px: `card` x=24 w=272 (`overflow: clip`), `wrapper` x=24 w=272
(`overflow-x: auto`, `scrollWidth` 1251), tabela 1251 — uma única região rolável, alinhada
ao cartão. Em 1440 px: cartão e wrapper com 1072 px e a mesma tabela de 1251 px, ainda
rolável. Regiões roláveis no cenário `home`: 4 antes, 2 depois (as duas tabelas reais).

### 2.2 Painel fixo `Tenant (brand-kit)` sangrava para fora da tela

`#studio-tenant-bar` (`tools/video_studio.py`, CSS embutido no shell legado) é
`position: fixed; right: 12px; max-width: 360px`. Em viewport de 320 px a largura efetiva de
360 px excede a tela e a âncora à direita empurra a borda esquerda para fora do viewport: o
rótulo aparece literalmente cortado ("enant (brand-kit)") em
`.workspace/logs/n003/after-shots/works-after-320.png` (captura anterior à correção).

Correção: `max-width: min(360px, calc(100vw - 24px))`, mantendo a mesma aparência em telas
maiores.

Esse defeito não aparecia na primeira varredura porque o detector só olhava a borda
**direita**. A asserção nova no gate cobre os dois lados (`right > largura+1` **ou**
`left < -1`), então a matriz de larguras passa a detectar sangria em qualquer borda.

### 2.3 Checkbox da barra de trabalho ativo esticado e com alvo de toque de 13 px

Descoberto pela asserção nova do gate (Etapa 10), não pela sonda inicial. Em 320 px o
elemento interativo `#work-captions-clean` media **184 × 13 px**.

Causa: `tools/studio/style.css` trata `input, select, textarea` em uma única regra com
`min-width: 180px; padding: 7px 9px`. Checkbox e radio são controles de caixa, não campos
de texto: a largura mínima estica a caixa e o padding não se aplica a ela, restando ~13 px
de altura. Havia exceções pontuais para `label.inline-check` (linha 19) e
`#works-table` (linha 165), mas o `.work-clean-toggle` da barra de trabalho ativo não tinha
nenhuma — e o `label` base é `flex-direction: column`, empilhando o texto sob a caixa.

Correção: regra global `input[type="checkbox"], input[type="radio"]` com dimensão própria,
substituindo a lista de exceções que precisaria crescer a cada novo checkbox, mais
`.work-clean-toggle` em linha com `min-height: 24 px` para que o rótulo — que é área de
clique, pois envolve o input — atinja o alvo de toque mínimo.

### 2.4 Link de download do lote com alvo de toque de 21 px

Segundo defeito que só a Etapa 10 do gate encontrou (a sonda isolada não tinha lote na fila).
Em 320 px, na aba Fila, `a.astryx-queue-link` — "Baixar resumo JSON do lote" — media
**172 × 21 px**. É um link de ação próprio, não texto dentro de uma frase, então a exceção
"inline" da WCAG 2.5.8 não se aplica.

Correção em `tools/studio/frontend/src/styles/studio-astryx.css`: `display: inline-flex`,
`align-items: center`, `min-height: 24px` e `padding-block: 3px` na classe compartilhada pelos
dois pontos de uso (Fila de Produção e o `#btn-r-download-zip` de Revisão & Entrega), em vez
de ajustar um caso por vez.

### 2.5 Piso de grade em pixels fixos estourava a borda em 320 px

Terceiro defeito encontrado pela matriz, na aba Revisão: `documentElement.scrollWidth = 338`
contra viewport de 320 px, com 12 elementos a `left: 43 → right: 323` — os campos
`#r-brief-objective`, `#r-brief-audience`, `#r-brief-core`, `#r-brief-evidence`,
`#r-brief-hook`, `#r-brief-cta` e seus `label`.

Causa: `.review-grid` usa `repeat(auto-fit, minmax(280px, 1fr))`. O piso de uma trilha em
`auto-fit` **não encolhe**: com a área útil de 272 px dentro de `main`, a trilha de 280 px
empurra o conteúdo para fora da tela. O padrão correto é `minmax(min(280px, 100%), 1fr)`, que
preserva o comportamento em tela larga e deixa a trilha encolher até a largura do contêiner.

Corrigidos os cinco pisos do mesmo tipo no projeto, e não só o que quebrou:

| Arquivo | Regra |
| --- | --- |
| `tools/studio/style.css` | `.review-grid` (280), `.planning-analysis-grid` (260), `.planning-item-grid` (200), `.media-grid` (240) |
| `tools/studio/frontend/src/styles/studio-astryx.css` | `.astryx-form-grid` (220) |

Varredura complementar por larguras fixas (`width`/`min-width` ≥ 260 px) não encontrou outro
estouro: os demais valores são `max-width` (que cede) ou estão dentro de região rolável
(`.table-scroll table { min-width: 640px }`).

## 3. Comportamentos aceitos, com evidência

- **Tabelas largas em tela estreita.** `#works-table` tem 1251 px porque a coluna *Ações* é
  `pixel(310)` e as oito colunas somam mínimos de 100–140 px. Em 320 px o usuário rola a
  tabela; o conteúdo continua alcançável. Reduzir a largura fixa (ou enrolar os botões de
  ação) é melhoria de produto, não correção de defeito, e fica como decisão do titular.
- **Rótulos de botão elipsados em 320/360 px.** `Demonstração guiada — Marca Salão` mede
  267 px dentro de um span de 212 px com `overflow: hidden`. O `Button` do Astryx usa
  `white-space: nowrap` + `text-overflow: ellipsis` por desenho, e o nome acessível
  (`aria-label`) permanece completo. Encurtar o texto é alteração de rótulo de produto.
- **Sangria do rótulo do checkbox.** Em `#proj-profiles-boxes` o contêiner do input tem
  24 px e o conteúdo 102 px com `overflow: visible`; não há sobreposição nem corte
  (0 `offenders`, 0 `smallTargets`), apenas o desalinhamento visual do design system.

## 4. Resultado da matriz após as correções

Execução autoritativa: **gate completo** `tools/tests/ci_studio_astryx_browser.py`, log
`.workspace/logs/n003/CP-04-gate-run3.log`, terminando em

```
[ci_studio_astryx_browser] Etapa 10: matriz ok em 7x3 combinacoes
Regressao de navegador Astryx concluida com sucesso (0 excecoes JS).
```

Em **todas** as sete larguras e nas três abas: `docOverflow = false`, `offenders = 0`,
`smallTargets = 0` e zero erros de JavaScript. A sonda isolada
(`.workspace/logs/n003/CP-04b-responsive-after.json`) já dava o mesmo resultado, mas sem lote
na fila nem pacote em Revisão — foi exatamente essa diferença de estado que fez a §2.4 e a
§2.5 aparecerem só no gate. Os contadores de `clipped` que permanecem são as regiões roláveis
legítimas das tabelas e as elipses descritas em §3.

As rodadas anteriores do gate registraram, nesta ordem: 1 ocorrência (o checkbox de §2.3, com
a matriz parando na primeira combinação), depois 2 ocorrências (o piso de grade de §2.5, já no
formato agregado) e, então, zero. Nenhuma foi arquivada como "falha ambiental".

## 5. Reforço do gate (sem enfraquecer asserções existentes)

`tools/tests/ci_studio_astryx_browser.py` ganhou a **Etapa 10 — matriz de larguras**, com
`RESPONSIVE_WIDTHS = (320, 360, 390, 430, 768, 1024, 1440)` executada sobre as três abas
Astryx, depois de todo o fluxo funcional já coberto (trabalhos, modelos, pré-voo, fila,
pacote, conflitos, fallback). As asserções novas são quatro por largura/aba:

1. nenhum overflow horizontal do documento;
2. nenhum elemento visível fora do viewport fora de uma região rolável (dos dois lados);
3. nenhuma região rolável atravessando a borda do viewport;
4. nenhum alvo interativo abaixo de 24 px.

As quatro categorias não param no primeiro erro: cada ocorrência é acumulada em
`matrix_failures` e acusada em um único `assert` ao fim da matriz, com as ocorrências
idênticas agrupadas por `_compact_findings`. Antes disso a execução abortava na primeira
combinação, o que obrigou a duas rodadas completas de gate para revelar §2.3 e depois §2.4;
uma execução passa a listar todos os defeitos da matriz. Nenhuma asserção foi relaxada: o
critério continua zero ocorrências.

A checagem de 390 px que já existia foi preservada intacta. O gate também recebeu a
correção de limpeza da fila (`_cleanup_test_artifacts` apontava para a tabela inexistente
`queue_batches`; as tabelas reais são `batches`/`queue_items`/`queue_attempts`), agora com
`PRAGMA foreign_keys=ON` para não deixar tentativas órfãs entre execuções.

## 6. O que esta auditoria não cobre

Contraste de cor e navegação por teclado na matriz de larguras (o gate cobre teclado em
outros trechos), o modo Vídeo legado em 320 px, e leitores de tela reais. Esses pontos
ficam como pendência de homologação assistiva, não como verificação concluída.

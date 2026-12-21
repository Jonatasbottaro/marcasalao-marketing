# HF-FIRST-06E — Jornada operacional do Video Studio (21/12/2026)

Base original: `origin/main` @ `ad0afd96df9dd0366f1147f29e2cc724783a0974` (documentação
pós-merge da PR #77 — HF-FIRST-06D). Branch: `feat/hf-first-06e-studio-operational`
(worktree `.workspace/worktrees/hf06e`), **reconciliada por merge normal com a main
pós-PR #78** (`0f8fe0ac16da687aeec6d7d169ccaf325b6b34ee`, merge da branch
`1f5ab76acdf8439b2977ec8270930ae6ca09f453`). **Zero renders**, **zero chamadas reais
de IA**, nenhuma publicação, agendamento ou deploy.

## Resultado

Exploração real do painel em Chromium headless (1440×900, servidor local
`video_studio.py --port 9350`) com criação de trabalho pela própria UI e
percurso Planejamento → Mídias → Vídeos → salvar/recarregar/reabrir. Um defeito
operacional real foi encontrado e corrigido (F35); a jornada completa passa.

| Etapa | Resultado medido |
|---|---|
| Criar trabalho guiado Marca Salão pela UI | OK (`jornada06e-c`, tenant `marca-salao`, projeto e template reais) |
| Métrica da barra de trabalho ativo | barra **266 px → 140 px**; select **386×220 → 220×23**; `mode-video` subiu ~251 px (y 820 → 569) |
| Planejamento Etapa 1 | `ideaText` e `briefing.objective` salvos e relidos por `GET /api/works/planning` |
| Biblioteca de mídias | upload de PNG sintético (96×96) criou `synthetic-06e` com 1 versão; segundo upload na mesma mídia criou a 2ª versão (`1 → 2`) sem duplicar a mídia (total manteve 6) |
| Vídeo | 3 cenas do template, 3 botões na timeline (`#v-assembly-timeline`), seção de preview presente |
| Salvar/recarregar/reabrir | trabalho presente na lista após reload (5 trabalhos) |
| Elementos `hidden` (home sem trabalho) | 2 vazamentos encontrados (`#active-work-bar`, `#queue-nav-badge`) → 0 após correção |
| Console/página/rede | 0 `pageerror`, 0 erro de console, 0 resposta HTTP ≥ 400 |

## F35 (P1 de apresentação operacional) — barra de trabalho ativo inflada

**Sintoma:** com um trabalho aberto, a barra `#active-work-bar` ocupava 266 px
de altura; o `<select id="work-renderer-select">` (Motor) media **220 px de
altura** e o conteúdo principal (ex.: `#mode-video`) só começava em y≈820,
abaixo da dobra em 1440×900. Em 1366×768 o operador precisava rolar a página
antes de ver qualquer ação do modo.

**Causa:** o seletor global `label { display: flex; flex-direction: column }`
alcança `.work-renderer-toggle` e `.work-native-project-toggle`, que só
declaravam `display: flex; align-items: center` sem `flex-direction: row`.
O `flex: 1 1 220px` de `.renderer-select` era então aplicado no eixo principal
**vertical** (altura 220 px), esticando também o label/barra.

**Correção (`tools/studio/style.css`):**
- `.work-renderer-toggle`: `flex-direction: row` explícito;
- `.work-native-project-toggle`: `flex-direction: row` + `flex-wrap: wrap`;
- `.renderer-select`: `flex: 0 1 220px` (largura base 220 px, sem esticar).

## F36 (P2) — `hidden` sobrescrito por CSS: barra e badge visíveis sem trabalho

**Sintoma:** na home sem trabalho aberto, `#active-work-bar` (com "Nenhum
trabalho aberto" e botões) e `#queue-nav-badge` ("0") continuavam visíveis
mesmo com `hidden` definido pelo JS (`renderActiveWorkBar`,
`updateQueueNavBadge`). Auditoria de todo `[hidden]` visível em 1440×900
retornou exatamente esses 2 elementos.

**Causa:** regras de autor `.work-bar { display:flex }` e `.badge { display:inline-block }`
vencem o `display:none` do user-agent para `[hidden]`.

**Correção (`tools/studio/style.css`):** `.work-bar[hidden] { display: none; }`
e `.badge[hidden] { display: none; }`. Auditoria repetida: `[]` (zero
vazamentos).

**Regressão:** `tools/tests/test_studio_header_layout_06e.py` (6 testes
estáticos de contrato CSS/marcacao; rodam sem navegador, inclusive no CI Linux).
Classificado como leve em `tools/run_tests.py` (`fast` 45→46; `smoke` 41→42) com
expectativas atualizadas em `tools/tests/test_run_tests.py`. Suíte combinada com
`test_studio_astryx_frontend.py`: 9 testes OK. Contrato do
runner (`test_studio_readiness.py`, `test_studio_operations_05h.py`) somado ao
tema: **38 testes OK em 157,8 s** (log `.workspace/logs/hf-night-consolidation/06e-tests.log`).
Pós-merge com a main (`0f8fe0ac`): `test_run_tests` + `test_studio_header_layout_06e`
+ `test_studio_astryx_frontend` + `test_studio_zoom_proof_05h1r` = **114 testes OK**
(log `.workspace/logs/hf-night-consolidation/06e-tests-posmerge.log`).

**Evidência real:** `.workspace/logs/hf-night-consolidation/journey06e.json`,
capturas em `.workspace/logs/hf-night-consolidation/journey06e/` e medição
comparativa em `.workspace/logs/hf-night-consolidation/measure-antes-depois.json`.

## Escopo desta entrega

- Não altera o contrato de modos, a política VIDEO CLEAN, a fila nem o backend.
- A PR #78 (`fix/hf-first-05h1r-zoom-proof`) foi integrada à parte em `0f8fe0ac`;
  esta branch/worktree nasceu de `origin/main` antes desse merge e foi reconciliada
  por merge normal (`1f5ab76a`), preservando as duas frentes nos topos de
  `ESTADO-ATUAL.md`, `HANDOFF.md` e `PROXIMOS-PASSOS.md`.
- Permanece pendente, para a continuidade desta missão: revisão de biblioteca de
  mídias em lote, edição de timeline/preview quadro a quadro, 06F (Criativo IA),
  candidatas F/G, formatos e testes prolongados (ver `PROXIMOS-PASSOS.md`).

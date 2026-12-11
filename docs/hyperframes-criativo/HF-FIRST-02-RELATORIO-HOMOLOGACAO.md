# HF-FIRST-02 — Homologação audiovisual e funcional do Video Studio (11/12/2026)

Missão executada na branch `feat/hf-first-01-continuacao` (worktree
`.workspace/worktrees/hf02`), retomando de `5a9bc113` (HF-FIRST-01A/B). Nenhum
merge, publicação, agendamento ou chamada paga. Render sintético local executado
com autorização expressa do titular (gate §21 do prompt master).

## A. Base Git e HEAD final

- `main`/`origin/main` @ `b6b1110c` (inalterada); checkout principal limpo.
- Branch funcional: base `5a9bc113` + 10 commits desta missão — `ac36068b`
  (planning), `4544ad90` (guided modos), `a3446c27` (presets boundPath),
  `533680f7` (provas de navegador), `cbd6186a` (duração nativa),
  `a4cc140d` (narração+hash+render), `48d329cb` (foco+tenant UI),
  `bc2539af` (pin tenant), `e697b193` (captura passo 10), `7e219e67` (reuse
  premises), + este relatório.

## B. PR #64

Aberta, não-Draft, `mergeable: clean` (API, 11/12/2026): head
`docs/bk002-fechamento-2026-12-10` @ `7482c4c`, base `main` @ `b6b1110c`,
1 commit, 8 arquivos somente sob `docs/`. Checks no head: 6 `success`
(2× render real, 2× HyperFrames, 2× render real repetido na listagem) e
`CodeRabbit` **skipped** (bot externo; skipped não conta como aprovado).
**Parecer de integração: GO documental** — merge cabe ao titular; nada foi
mesclado por esta missão. Nesta estação o checkout principal está limpo (a
sujeira BK-002 paralela era da estação anterior e não existe aqui).

## C. Checkout principal

`main` @ `b6b1110c`, limpo, sem worktrees além de `hf02`. Nenhum reset/clean.

## D. Ambiente de homologação

Python 3.15.3 (sistema; núcleo stdlib), **Node 24.24.0 portátil** em
`<RAIZ>/.workspace/tools/node/node-v24.24.0-win-x64` (PATH só por processo),
Git Bash 5.3.20 portátil em `.workspace/tools/gitbash`, FFmpeg/FFprobe 9.1 em
`.workspace/tools/ffmpeg`, Chrome do sistema para o HyperFrames
(`HYPERFRAMES_BROWSER_PATH` via `env.sh`), HyperFrames **0.9.103**.
`--check`: `ready: true`, 6/6 itens, zero advisories com falha.

## E. Playwright

Infra existente reaproveitada (sem segunda infraestrutura):
`tools/tests/ci_studio_astryx_browser.py` (CI `studio-frontend-ci.yml`) e
`tools/ci_studio_preset_reopen_ui_proof.py`. Instalação local em venv isolado
`<RAIZ>/.workspace/tools/pyvenv-hf02` (**Python 3.14.11** — o CI usa 3.12;
3.15.3 não foi usado para o cliente Playwright por prudência de
compatibilidade), `playwright==1.66.0`, browsers em
`.workspace/tools/pw-browsers` (`PLAYWRIGHT_BROWSERS_PATH` confinado).
Chromium lançado e dirigido nos testes abaixo.

## F. Sessão desktop interativa

Render executado nesta sessão de trabalho (aplicativo desktop), com o servidor
do Studio em processo local filho da sessão — caminho validado pelo runbook
Windows. Nenhum contexto não-interativo foi usado para o render.

## G. Jornada guiada executada

Nova prova versionada `tools/ci_studio_guided_journey_proof.py` — **aprovada**
nas duas marcas (Marca Salão e Multitrack Hub): criar trabalho guiado pela UI,
briefing completo (ideia/produto/público/objetivo/mensagem/evidência/CTA/tom)
com ida/volta entre etapas, erro controlado (esvaziar ideia/objetivo →
recusa/pendente) e correção, estado de formato/preset e cenas, plano de
prévia sem FFmpeg, preparo de exportação com D5 conferido no plano da fila,
salvar/recarregar/reabrir com briefing e `productionMode` preservados.
Capturas em `.workspace/logs/hf02-guided/runs/shots/` (locais).

## H. Astryx

`ci_studio_astryx_browser.py` **aprovado** no HEAD final (0 exceções JS,
matriz 7 larguras × 3 visões, painel legado sem bundle e fallback isolado).

## I. Clássica

`ci_studio_preset_reopen_ui_proof.py` **aprovado** (ciclo completo de preset
com reinício real do servidor) e jornada guiada sobre o DOM clássico
(`guided.js`/`planning.js`), que é a superfície do painel passo a passo nas
duas interfaces.

## J. Responsividade

Painel guiado medido em 360/390/768/1024/1440/1920 px: sem overflow do painel
nem do documento, alvos ≥ 24 px. Matriz oficial 320–1440 × 3 visões do gate
Astryx verde. Captura 360 px em `.workspace/logs/hf02-render/guided-360.png`.

## K. Acessibilidade

Botões do roteiro ganharam `:focus-visible` (antes: `outline: none` sem
sombra ao focar por Tab) — provado na jornada por navegação de teclado.
Rótulos/nomes acessíveis presentes nos 8 botões. **Sem declaração de
conformidade WCAG integral** (avaliação parcial, escopo do painel guiado).

## L. Screenshots e traces

Shots locais (gitignored) em `.workspace/logs/hf02-guided/runs/shots/`,
`.workspace/logs/r42/runs/shots/` (reopen) e `.workspace/logs/hf02-render/`
(frames do MP4). Nenhum screenshot versionado.

## M. Defeitos encontrados

1. **P1 — `syncPlanningFromDOM` lançava `ReferenceError`** (`sync.*` em vez de
   `syncApi.*`): “Salvar Etapa 1/2/planejamento” nunca POSTava após a
   hidratação; o erro era engolido por `.catch(()=>{})`. Existia também na
   `main`. Corrigido em `ac36068b`.
2. **P1 — botões dos passos guiados não trocavam de modo**: rolar para seção
   em aba oculta não surtia efeito visível. Corrigido em `4544ad90`.
3. **P2 — painel guiado cego ao planejamento**: lia `planningOverview` global,
   mas ele é privado da closure do `planning.js`; o passo 2 nunca saía de
   “pendente”. Espelho em `window.planningOverview` + re-render em `ac36068b`.
4. **P2 — saves concorrentes colidiam (409 silencioso)**: auto-save de troca
   de etapa × Salvar explícito com o mesmo fingerprint. Serializado com fila
   em `ac36068b`.
5. **P2 — hidratação sobrescrevia digitação em voo**: re-render pós-save
   apagava texto digitado durante o POST. Guarda de divergência + linha de
   base pós-sync em `ac36068b`.
6. **P2 — preset nativo impossibilitado de renderizar pela fila**: duração
   do plano genérico (8 s) × host autoral (25 s); composição sem
   `narration-pt-br.txt`; hash fora da allowlist. Ver §P–S; corrigido em
   `cbd6186a`/`a4cc140d`.
7. **P3 — foco invisível** nos botões guiados. Corrigido em `48d329cb`.
8. **P3 — save de preset antes da biblioteca estabilizar** omitia mídia
   gravada. `boundPath` em `a3446c27`.

## N. Correções realizadas

Commits M1–M8 acima (§A), cada um com regressão executável: jornada guiada
nova, reopen UI com espera de estabilização, suítes dirigidas
(`test_studio_ui_sync`, `test_studio_guided_mode`,
`test_studio_preset_identity`, `test_tenant_contracts`) e gates completos §V.

## O. Homologação multimarca

Jornada repetida em Marca Salão e Multitrack Hub com isolamento conferido
(`tenantId` do trabalho = tenant selecionado na UI; trabalho da primeira
marca preservado após a segunda). Cabeçalho “Conta” sincroniza com o trabalho
aberto quando o tenant é selecionado pela UI (fluxo do operador).

## P. Render real

`tools/ci_studio_preset_render_proof.py` **aprovado**: instância sintética de
`pc-saas-product-showcase` (mídias sólidas geradas, projeto temporário),
enfileirada pela Fila com modalidade **HyperFrames**, item
`item-9c59bc5ab8` → `completed`. MP4 de 1,7 MB em
`deliveries/hyperframes/instagram-reels-video/…-primary-output.mp4`
(evidence copiada para `.workspace/logs/hf02-render/evidence.mp4`).

## Q. FFprobe

`video=h264 1080x1920 fps=30/1 duração=25.000000s streams_video=1
streams_audio=0` — VIDEO CLEAN (JSON completo em
`.workspace/logs/hf02-render/ffprobe.json`).

## R. Inspeção visual do MP4

Frames em 0,5 s (abertura “Rotina da equipe / Cada pessoa do time”), 12,5 s
(recursos “Dois pontos da tela” com marcadores sobre placeholders) e 24,5 s
(endcard “Conheça o Marca Salão”, CTA e domínio) inspecionados: textos
legíveis, sem cortes, áreas seguras respeitadas, sem frames em branco.
Aprovação **técnica**; aprovação comercial/editorial da peça é do titular.

## S. Narração TXT e manifesto

Narração da entrega (template da composição, 25 s com tempos por cena) e
`preset-narracao.txt` da instância presentes; `delivery-manifest.json` com
hashes recomputados e iguais aos registrados. Sem SRT (modo clean).

## T. Reabertura

Trabalho reaberto após o render sem novo enfileiramento (contagem da fila
estável); entregas acessíveis via `/api/works/open`.

## U. Resiliência e negativos

Cenários negativos cobertos pelas suítes existentes (preset inválido/
incompatível, formato inválido, asset ausente, credenciais ausentes, falha de
job, tenant trocado, escrita confinada) verdes em smoke/fast; erro controlado
de briefing exercitado na jornada (§G). O veto de symlink segue **skip por
ambiente** (abaixo), não substituído por teste mais permissivo.

## V. Testes completos e skips (HEAD `7e219e67` + docs)

| Gate | Resultado |
|---|---|
| `video_studio.py --check --json` | `ready: true` 6/6, 0 advisories |
| `workspace_doctor.py --check --json` | `ok: true`, 0 erros, 0 warnings |
| platform `npm run typecheck` + `npm test` | 1138 testes, **1131 pass, 0 fail, 7 skip** |
| `run_tests.py --smoke` | 496, **495 pass, 0 fail, 1 skip** |
| `run_tests.py --fast` | 565, **564 pass, 0 fail, 1 skip** |
| Astryx browser (Playwright) | aprovado (0 exceções JS) |
| Guided journey (Playwright, 2 tenants) | aprovado |
| Preset reopen UI (Playwright) | aprovado |
| Presets HTTP proof | aprovado |
| Preset render proof (HyperFrames real) | aprovado |
| Preset reuse proof | **bloqueado por desenho**: exige assets `r41-candidato-c` (PRs #58/#59, fora desta branch); premissas de hash atualizadas, execução não forçada (§32) |
| `git diff --check` | limpo nos commits da missão |

Skips: **7 da platform** — todos `EPERM` de symlink no Windows
(`collectSourceFiles` arquivo/diretório, resolvedor anti-escape, descoberta,
2× CLI output-dir externo, confinamento) — e **1 Python**
(`StudioNativeProjectTest.test_inventory_rejects_escape_absolute_and_symlink`,
WinError 1314). Skips não contados como aprovados; nenhuma elevação global
foi exigida.

## W. Commits e arquivos

10 commits funcionais/de teste (§A) + este relatório. Nenhum MP4, screenshot,
cache ou log versionado; evidências locais sob `.workspace/logs/hf02*`
(gitignored).

## X. Estado da branch e PR

Branch `feat/hf-first-01-continuacao` com os commits acima sobre `5a9bc113`
(20 commits HF-FIRST-01A/B + 10 desta missão, 0 atrás da `main`). **Push
normal concluído** (`5a9bc113..bfb73cd0`, com a credencial do GitHub Desktop
desta estação) e **PR #65 Draft** aberta contra a `main`:
https://github.com/Jonatasbottaro/marcasalao-marketing/pull/65 .
**Nenhum merge/auto-merge** foi feito ou será sem autorização do titular.

## Y. Bloqueios restantes

1. **Reuse proof** depende dos assets R4.1 das PRs #58/#59 (§32) — não
   importados de propósito.
2. **Skips de symlink** por privilégio Windows (1109/1138 platform; ídem Python).
3. **PR funcional** não aberta (sem `gh`/credencial nesta estação) e **merge**
   não executado (decisão do titular; PR #64 idem).
4. Modo **Criativo IA** continua não implementado (§Z).
5. `node_modules` da worktree do runtime HyperFrames mantém postinstalls de
   `esbuild`/`puppeteer` bloqueados pelo npm novo; o caminho homologado usa o
   Chrome do sistema (render real comprovado acima).

## Z. Handoff para HF-FIRST-03 (Criativo IA) — levantamento, sem implementação

Reutilizável já existente: contrato `productionMode`
(`guided|advanced|ai-creative`, default `advanced` legado; `ai-creative`
rejeitado na criação sem `STUDIO_LLM_ENABLED` via
`llm_adapter._env_override_defaults()` — `tools/video_studio.py:796-819`,
coberto por `test_studio_guided_mode` com mocks, sem chamada paga);
`tools/llm_adapter.py` (`TextModelAdapter`, `ImageProviderExtensionPoint`,
config de `STUDIO_LLM_ENDPOINT/MODEL/TEMPERATURE/TIMEOUT_SEC` ou
`llm-config.json`); Conexões por projeto (`tools/studio_connections.py`:
LLM local OpenAI-compatível e Gemini imagem/vídeo, com prova por servidor
local em `ci_studio_connections_proof.py`); Planejamento com sugestão
estaginada e aceite humano (`PlanningSuggestion` validado pelo núcleo,
`studio_planning.py`) — o fluxo de aprovação já é o desenho certo para o
criativo. **Primeira fatia sugerida:** liberar a opção `ai-creative` na UI
quando o LLM estiver habilitado e dirigir o passo 2 do guiado à sugestão
estaginada existente, sem novo provedor e sem remover o gate do servidor.
Variáveis necessárias **por nome**: `STUDIO_LLM_ENABLED`,
`STUDIO_LLM_ENDPOINT`, `STUDIO_LLM_MODEL`, `STUDIO_LLM_TEMPERATURE`,
`STUDIO_LLM_TIMEOUT_SEC` (legado) ou conexão cadastrada na aba Conexões.

## Pareceres

- **Técnico: GO COM RESSALVAS** — gates verdes nos dois tiers, jornada guiada
  aprovada em navegador nas duas marcas, defeitos P1/P2 corrigidos com
  regressão. Ressalvas: reuse proof bloqueado por assets R4.1 (§32) e skips
  de symlink por ambiente.
- **Visual: GO COM RESSALVAS** — Astryx e clássica aprovadas em navegador
  (matriz de larguras, foco por teclado); sem alegação de conformidade WCAG
  integral.
- **Audiovisual: GO (técnico)** — render real do preset sintético concluído
  com VIDEO CLEAN comprovado por ffprobe e inspeção de frames; aprovação
  comercial/editorial da peça é decisão do titular.
- **Integração: NO-GO para merge direto nesta estação** — branch pronta para
  push/PR Draft (§X); merge e PR #64 dependem de autorização específica.

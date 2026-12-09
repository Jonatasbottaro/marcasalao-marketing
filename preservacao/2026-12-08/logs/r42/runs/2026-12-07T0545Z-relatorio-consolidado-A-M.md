# R4.2 — Relatório consolidado das Fases A–M (fechado no fim da Fase M)

Produzido pela sessão vigia `6dc80e5d-2e38-8666-bdf1-fe3a54abf888`, **somente-leitura**: nenhum item da
fila foi reivindicado, nenhuma fase foi reexecutada, nenhuma trava de sessão ativa foi tocada, nenhum
arquivo do driver foi editado. Todo Git observacional usou `--no-optional-locks`. Executor principal
durante todo o período: o driver horário (job `5d018f81…`) sobre a fila `R4.2 —` T-041…T-062 do plano
`e059b26c…`, branch `feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`, contrato
`docs/planejamento/R42-DRIVER.md`.

## 0. Estado objetivo da missão nesta estação

| Item | Valor medido |
| --- | --- |
| Fila | 22 itens (T-041…T-062): **13 `completed`** (A–M), 1 `running` (T-054 — N), 8 `pending` |
| Branch | HEAD `0520453` == `origin/feat/r42-presets-comerciais`; `git status --short` vazio |
| Volume | 48 commits, **157 arquivos, +24 245 / −20** contra `origin/main` (merge-base `6568f5f`) |
| Gates locais (M) | `--fast` **555 · 0 falhas · 0 erros · 3 pulados · 36 módulos** (355,6 s, reexecutado); `npm test` (platform) **1138 · 1131 · 0 · 7**; typecheck exit 0; suíte nova da M 10/0 em 29,5 s |
| Guardrails | `platform/`, `presets/`, `renderers/`, `tenants/` **intactos** nos diffs de K, L e M; `guardrailsUnchanged: true` na prova; `c1efc9a4e426…` continua **fora** da allowlist e a preset se anuncia bloqueada |
| Proibições respeitadas | sem PR, sem merge, sem deploy, sem publicação, sem render pago, sem áudio (VIDEO CLEAN), sem força, sem squash, sem tocar `#51`/`#58`/`#59`, sem instalar globalmente |

## 1. A arquitetura que existe hoje (e por que ela não é uma segunda casa)

A R4.2 definiu em E/F um contrato de preset em **TypeScript versionado** (`platform/`), com schema,
validador, CLI e campos formais; em G materializou o primeiro preset real
(`pc-saas-product-showcase` v1.0.0 — cenas, parâmetros, slots, gates técnicos e limitações declaradas);
em H criou a camada de parametrização segura (valores como dados, verificação física de mídia, conferência
das declarações do projeto nativo); em I fixou o modelo de integridade — as cinco hashes da allowlist do
tenant por projeto e projeção, `rawSha256`/`contentSha256`, manifesto de nove origens com metadados
voláteis fora do digest e bloqueio seguro **sem** acrescentar hash. Em J o catálogo passou a ser projeção
de `presets/<id>/<versão>.json` via `content:presets`, **sem índice paralelo**.

Decisão estrutural verificável: **a autoridade é uma só** — a camada `platform/`. A **autoridade do
`contentSha256` mora na `platform/`** (registrada em `882eb0d`), e o Python é projeção. Em K, a ponte
Python → Node foi revisada linha a linha e classificada como **caso (a) — reuso do caminho da casa**:
`_node()` é `shutil.which('node')` (`tools/studio_presets.py:127`, igual a `studio_media.py:341`,
`studio_planning.py:991/1042`, `render_local.py:250`, `render_pipeline.py:78`), os alvos são as duas CLIs
**já commitadas** (`platform/dist/src/preset-catalog-cli.js` `:24`, `validate-preset-cli.js` `:25`), e
`_cli_path` (`:137`) **não baixa nem compila nada** — se falta o build, devolve
`PRESET_LAYER_BUILD_MISSING` (`:91`) mandando rodar `npm run build` em `platform/`, que já é o gate
`platformBuild` exigido no pré-voo da fila (`studio_queue.py:1984`, `has_bridge` `:2023`). Nenhum
mecanismo paralelo de invocação foi criado, nenhuma condição de voo nova foi aberta.

## 2. Integração com o Video Studio (Fase K)

A área **"Modelos comerciais"** foi montada **sobre o sistema visual existente**, não ao lado dele: cinco
rotas de projeção do Python sobre a CLI TypeScript (listar, detalhar, criar trabalho pelo diálogo,
validar, exportar pela Fila de Produção), com erros legíveis no painel. Superfície: `tools/studio_presets.py`
(+999), `tools/studio/presets.js` (+883), `index.html` (+36), `style.css` (+45), `tools/video_studio.py`
(+36) e a prova `tools/ci_studio_presets_proof.py` (408). O `video_studio.py` ficou fino: `import
studio_presets` (`:67`), **cinco delegações puras** (`:2365`–`:2377`) e dois `except
PresetLayerError` (`:3785`, `:4019`) — **nenhuma regra no handler**. Verificação em navegador real (4
capturas + log de console), com dois defeitos de leitura encontrados e corrigidos pelo próprio run antes
do fechamento.

Limite honesto deixado pela K: **instância persistida e validada; materialização inexistente.** Nada do que
a K grava alcançava o HTML renderizado — `grep` de `preset`/`data-variable-values`/`--variables` em
`studio_queue.py` e `render_hyperframes.py` devolvia 0. Isso é decisão declarada (D-E4 da Fase E), não
regressão, e é o que mantém o **R-1 aberto** com dono Fase P.

## 3. Persistência (Fase L)

A identidade do vínculo passou a viver **no próprio trabalho** (`work.json`): `preset.{state, revision,
savedAt, manifestSha256, lastValidation, history}` com `PRESET_HISTORY_LIMIT = 20`. O salvamento é
**transacional e conferido pela camada TypeScript** (`tools/studio_presets.py:1302`–`:1334` compara o
digest gravado com o do arquivo e devolve `actualSha256`/`matches`); edição parcial **não apaga** as cenas
fora da cobertura; e as quatro recusas (`PRESET_INSTANCE_STALE` 409, `PRESET_WORK_TENANT_CONFLICT`,
`PRESET_INSTANCE_INVALID`, `PRESET_INSTANCE_REJECTED`) **preservam o arquivo anterior byte a byte**.
Cobertura nova: `tools/tests/test_studio_preset_identity.py` (177 linhas, **15 testes/0 falhas**),
registrada em `FAST_MODULES` (`tools/run_tests.py`) com a contagem de bandas ajustada de propósito em
`tools/tests/test_run_tests.py` — o mecanismo da casa para travar listas de módulos, não afrouxamento.

## 4. Reabertura (Fase L)

Provada **com o servidor reiniciado de verdade** (porta 8846, 12 passos, revisão 3) e não só por chamada de
função: o ciclo fechar → reiniciar → reabrir restabelece estado, revisão e histórico. Duas provas
versionadas (`ci_studio_preset_reopen_proof.py` 308 linhas, `ci_studio_preset_reopen_ui_proof.py` 353).
Fato de descoberto no run e registrado (útil para as próximas): a prova de navegador escreve no `<RAIZ>`
**de onde é executada**, então as capturas caíram na worktree; o run **copiou** as 8 imagens do ciclo final
para o diretório de evidências do checkout principal **conferindo SHA-256**, e informou que 3 PNGs da
iteração de depuração (portas 8838–8844) foram substituídos pela versão do run fechado. Nada escondido,
nada fora da raiz.

## 5. Seleção do motor HyperFrames (Fase M)

A §17 pedia que o operador não selecionasse um preset HyperFrames e recebesse silenciosamente uma
composição simplificada de outro adaptador. Dos cinco pontos investigados, **quatro já eram corretos** —
preview (`video_studio.py:2400` `_tool_for`, com a rota separada `hyperframes_preview` `:2269` que só age
se `work.renderer.adapter == 'hyperframes'`), exportação direta (`:2541`–`:2620`, dirigida pelo motor do
trabalho), render local (`render_local.py:54` `local-proof-render`, não homologado) e criação
(`create_work` `:2061`–`:2068` com escolha explícita; `save_work_renderer` `:2233` é comutação, sem
fallback). **A fila era o buraco real**: o snapshot não carregava motor em `video`/`motion` e o executor
escolhia a ferramenta só pela modalidade.

A correção mede 167 linhas em um único arquivo de produção e quatro guardas encadeadas:

- `MODALITY_RENDERERS` / `MANIFEST_RENDERERS` explícitos, com `carousel` fora por decisão declarada;
- `snapshot['renderer'] = {'adapter': frozen_renderer}` gravado para **toda** modalidade que produz vídeo
  (a linha que fixava `'hyperframes'` só no ramo HyperFrames foi removida);
- `renderer_modality_conflict` bloqueia nos **dois sentidos**, com motivo visível no `plan_batch`
  (`available: false` + `unavailableReason`), **só** em trabalho preset-bound — em trabalho comum a
  modalidade define o motor, porque `create_work` dá `hyperframes` como padrão a todo trabalho novo de
  tenant preparado e bloquear por esse padrão derrubaria a exportação comum e a banda de render do CI;
- `RENDERER_MISMATCH` **antes** de invocar ferramenta qualquer, e promoção recusada quando o manifesto não
  declara o motor congelado (`_promotion_refusal_reason` separa essa recusa da genérica).

Conferi os mapeamentos contra os literais reais, porque um erro aqui quebraria toda entrega ffmpeg:
`render_pipeline.py:49` = `local-pipeline-render`, `render_hyperframes.py:42` = `hyperframes`, e
`produce_video.py:46/176` delega ao `render_pipeline` — os dois valores de `MANIFEST_RENDERERS` batem, e
`test_09` os trava. `local-proof-render` fica **fora** da tabela, então uma prova local não seria promovida
a entrega.

## 6. Pendências reais ao fim da M (nada disso foi escondido pelo driver)

1. **Item 0 do checklist da I — não eliminado em K, L nem M.** A duplicação permanece no eixo cru ×
   conteúdo: `native_project_inventory` (`tools/video_studio.py:924`) continua sendo o que a fila grava como
   `native_snapshot` (`studio_queue.py:439`, lido nos gates de deriva `:1176`/`:1278`/`:1302` e em
   `studio_review.py:1198`), ao lado do adapter (`native-project.mjs:212`, autoridade real de
   `NATIVE_PROJECT_HASH_NOT_ALLOWED` via `tenant.mjs:150` ← `hf_adapter.mjs:359`) e da camada
   (`nativeProjectDigest('raw'|'content')`, `preset-integrity.ts:230`). O que a série fez foi **conectar** o
   Studio à autoridade da camada sem somar uma quarta fonte de verdade — resultado legítimo do item 0, mas
   não sua eliminação.
2. **`hashlib` voltou a existir no Python** — porém em artefato legítimo: `_digest_of()`
   (`studio_presets.py:787`) resume **o arquivo de manifesto da instância** (`preset-instance.json`) para
   detectar edição externa ao editor, não o projeto nativo. Não reabre o item 0; é a primeira vez desde a
   regra "nenhuma regra duplicada no Python" que o Python tem hash próprio, e pede decisão consciente sobre
   usar um utilitário compartilhado.
3. **R-1 aberto** (dono Fase P): parâmetros e slots vivem nas sub-composições; nenhum hash de projeto
   derivado foi medido em K, L nem M; a prova da M vai **até a fila escolher a ferramenta, não até o pixel**.
4. **Provas de Studio fora do CI** — quatro fases acumulando verificação que só roda em estação: os três
   `ci_studio_*_proof.py` não estão listados em `.github/workflows/local-render-validation.yml` (que elenca 9
   e reserva as portas 8796–8810), e a K usou manualmente a 8807, já pertencente a
   `ci_studio_connections_proof.py`. Plugá-los exige porta livre (8811+).
5. **Disciplina de trava** (desvio de disciplina, nunca de segurança — a trava ficou exclusiva e nada foi
   reclaimado): heartbeats fora do teto de 10 min em J (22m21s), K (21m52s, 34m49s) e M (34m52s; 28m21s no
   instante da liberação); na L ficaram dentro. Liberação registrada sem horário na K; com horário
   arredondado ~1 min para frente na L; **com horário correto e corroborado por observação externa na M**.
   Um commit da L (`6c7b4f2`, 04:27:16Z) foi escrito **fora da trava**, já liberada às 04:25:33Z.
6. **Desvio de raiz na M, sanado**: dois arquivos de evidência caíram em `C:/Users/Usuario/.workspace/…`
   porque o destino usou `$OLDPWD` (vazio). Verificado nesta estação: a árvore da pasta pessoal **não existe
   mais**, os 6 arquivos de gate da M estão em `<RAIZ>/.workspace/logs/r42/runs/`, os `TEMP` redirecionados
   estão vazios e não sobrou resíduo de teste (0 `eng-*`; `works/` e `projects/` vazios nas duas árvores).
   A primeira versão da suíte nova deixava 42 trabalhos + 42 projetos por execução — lixo silencioso que a
   banda `--fast` não reporta — corrigido em `d9f2cf3`.
7. **Pendências de estação**: `pytest` ausente e runtime HyperFrames não instalado aqui, então a cobertura do
   caminho de render não é executável nesta máquina — o verde do `--fast` não prova render. O checkout
   principal segue **sem atualização** (decisão do titular: 230 commits atrás e 3 commits remotos tocam o
   arquivo sujo `tools/render_local.py`).
8. **Decisões do titular, não desta missão**: acrescentar `c1efc9a4…` à allowlist do tenant; o pin `-text` de
   `reel-v4/vendor/*.js`; aprovações visual, editorial e comercial (nunca declaradas por nenhuma fase).
9. Menores: `tools/studio_presets.py:934` mantém "o arquivo de log tecnica do servidor" (concordância, não
   acento — o módulo é ASCII proposital, não "corrigir" para formas acentuadas); e `docs/planejamento/`
   carrega uma remissão falsa — o doc da K aponta para "R42-FASE-L.md §10", onde o item não está escrito.

## 7. O que falta até o PR (proibido antes da Fase U)

T-054 N (homologação da reutilização) → T-055 O (testes automatizados) → T-056 P (renderizações reais — onde
R-1 e a equivalência visual se provam até o pixel) → T-057 Q (QA visual/criativo) → T-058 R (experiência do
operador) → T-059 S (entregas físicas) → T-060 T (documentação) → T-061 U (Git + PR Draft) → T-062 V
(relatório final e aceite). Nada disso foi antecipado por esta sessão.

## 8. Parecer consolidado

**GO técnico A–M.** A série entregou um contrato de preset com autoridade única na `platform/`, integração
real com o Video Studio sem segunda arquitetura paralela, persistência transacional no próprio trabalho,
reabertura provada com servidor reiniciado e fechamento do buraco de seleção de motor na fila — sempre com
guardrails, allowlist e `tenants/` intocados, commits temáticos, evidências e branch em dia com o remoto.
As ressalvas são de **completude**, não de dano: item 0 não eliminado, parametrização ainda não provada até
o pixel, provas fora do CI e disciplina de heartbeat. Os desvios encontrados foram confessados pelos
próprios runs e confirmados (ou corrigidos) contra o disco por esta sessão, incluindo o único desvio real de
raiz da série, já sanado.

---

- Host: Escritorio · `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Sessão deste relatório: `6dc80e5d-2e38-8666-bdf1-fe3a54abf888` (vigia somente-leitura).
- Este arquivo é evidência de estação em `.workspace/logs/r42/runs/` e **não** foi adicionado ao Git; se o
  titular quiser que ele integre a documentação permanente do projeto, o destino versionado correto é
  `docs/planejamento/`, com commit autorizado — decisão do titular, não desta sessão.
- **Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
  `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.**

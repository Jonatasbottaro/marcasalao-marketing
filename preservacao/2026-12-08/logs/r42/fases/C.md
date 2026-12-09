# Fase C — auditoria da arquitetura atual (R4.2)

- Execução: run `2026-12-06T18:10Z`, sessão `9c90e831-8e92-4171-ba36-02149a758c7f`,
  `runId` `4d19a099-115f-4d59-b401-57a9774b2a5a`, item `T-043`, attempt
  `82f1ac4a-988a-435b-9121-3b76efd3f308`.
- Fonte: §7 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md:412-459`).
- Árvore auditada: worktree `.workspace/worktrees/r42`, branch
  `feat/r42-presets-comerciais`, HEAD inicial `6f7d2ef` (= ponta de
  `origin/feat/r42-presets-comerciais`).
- Saída versionada: `docs/planejamento/R42-AUDITORIA-ARQUITETURA.md` (206 linhas), com
  índices em `docs/README.md` e `docs/governanca/MAPA-DOCUMENTAL.md`.

## Matriz (resumo local; versão integral no documento versionado)

| # | Componente | Caminho | Reutilizável? |
| --- | --- | --- | --- |
| 1 | Catálogos | `platform/src/output-profiles/catalog.ts`; `tools/tenant_validator.py:251`; `tools/factory_cli.py:1223` | sim |
| 2 | Presets existentes | `tools/preset_runner.py:63-65,1056-1058,1165`; enum `defaultPreset` em `schemas/brand-kit.schema.json` | **não como base** (congelado, legado, SRT, sem HyperFrames) |
| 3 | Templates de mídia | `tenants/<id>/brand-kit.json`; `schemas/brand-kit.schema.json` | sim |
| 4 | Templates de composição | `templates/{story_reel_vertical,youtube_horizontal,reel_link_overlay}`; `renderers/hyperframes/TEMPLATE.md`; `renderers/hyperframes/compositions/components/*.html` | parcial (variáveis existentes, não consumidas no render) |
| 5 | Tenants | `tenants/*`; `tools/tenant_validator.py:262`; `tools/tenant_scaffolder.py` | sim |
| 6 | Brand-kits | `tenants/<id>/brand-kit.json`; `platform/src/tenant-policy-contract.ts:109-128` | sim |
| 7 | VideoRequests | `platform/schemas/video-request.schema.json`; `platform/src/compile-video-request.ts` | sim (contrato de instância) |
| 8 | Projetos nativos | `renderers/hyperframes/compositions/marca-salao/{ns001-hf-v1,ns001-hf-v11,r41-candidato-c,reel-v4}`; `tools/video_studio.py:910,923` | sim |
| 9 | Allowlist | `tenants/marca-salao/guardrails.json` (`nativeProjectSha256Allowlist`, 5); `renderers/hyperframes/adapter/tenant.mjs:150`; `hyperframes.lock.json`; pino `tools/tests/test_tenant_contracts.py:174-184` | sim (é o gate) |
| 10 | Persistência de trabalhos | `.workspace/studio/works/<id>/work.json` (`tools/video_studio.py:848-853`); `.workspace/studio/templates/` (`tools/studio_templates.py:45-56`) | sim; local de estação |
| 11 | Rotas de API | `tools/video_studio.py:3591,3793`; `/api/templates*` `:3627,3838,3852,3854` | sim (`platform/` não tem servidor) |
| 12 | Video Studio | `tools/video_studio.py` (4 085); UI `tools/studio/` + `tools/studio/frontend/` | sim |
| 13 | Fila | `tools/studio_queue.py` (SQLite `:124`, fences `:125`, subprocess `:1726-1760`) | sim (zero `preset`/`template` no arquivo) |
| 14 | Adaptador HyperFrames | `renderers/hyperframes/adapter/*.mjs`; `tools/render_hyperframes.py` | sim |
| 15 | Adaptador local-pipeline | `tools/render_pipeline.py:49`; `tools/render_bridge.mjs`; `tools/render_local.py` | sim (fallback registrado) |
| 16 | Exportação | `tools/delivery_package.py`; `tools/delivery_verify.py`; `tools/publish_pack.py` | sim |
| 17 | Manifestos | `pacote-avaliacao/09-manifesto.json`; `assets/provenance.json`; `delivery-manifest.json`; `tools/preset_runner.py:1188,1269` | sim |
| 18 | Testes | `tools/tests/` (59); `platform/tests/` (42 + `contracts/`); `tests/e2e/` (1); `tools/run_tests.py:57,161-163` | sim (contagem é contrato) |
| 19 | Skills | `skills-lock.json` (9); `.agents/skills/` (31) | sim |
| 20 | Validação | `tools/tenant_validator.py:94,190,214`; `platform/src/validate-*.ts`; `renderers/hyperframes/tests/registry-consumption.mjs:353-371`; `tools/studio_preflight.py` | sim |

## Estendido vs criado

- **Estendido:** loja/ciclo de template (`tools/studio_templates.py`), catálogo de perfis
  (`platform/src/output-profiles/`), contrato de instância (`video-request`), gate de tenant
  (`tools/tenant_validator.py`), allowlist de projeto nativo, fila (`tools/studio_queue.py`),
  adaptador HyperFrames, empacotamento/verificação de entrega e os dois frontends já servidos.
- **Criado (classe de dado nova, não motor novo):** artefato de preset **versionado no Git**
  com o catálogo comercial — a loja de modelos hoje vive em `.workspace/` e não sincroniza — e
  a ligação do mecanismo `data-composition-variables` ao caminho de render, que ainda não tem
  consumidor.

## Decisão (regra vinculante da §7)

**Reutilizar e estender o sistema de templates existente; não criar um segundo sistema de
templates/presets.** Fundamentos verificados nesta fase:

1. `tools/preset_runner.py` é hoje o único dono do identificador `preset`
   (`SUPPORTED_PRESETS:65`, seleção `:1056`) e está **congelado** por decisão registrada;
   desenha quadros em PNG próprios, escreve `.srt`/`requireSrt` (política pré-VIDEO-CLEAN) e
   não conhece HyperFrames. Estendê-lo reescreveria o caminho comercial sobre motor legado.
2. `tools/studio_templates.py` já resolve captura com detecção de edição concorrente
   (`:148-152`), revisões imutáveis (`:219`), hashes por mídia (`:120-146`), instanciação
   transacional com staging/rollback (`:481`) e conflitos tipados (`:28`) — é a espinha certa.
3. O que falta é camada de dado e de parametrização, não motor: `capture_work_snapshot`
   (`:100-176`) não grava `renderer`/`nativeProject`; `_row_overrides` (`:387-408`) só troca
   `name`/`title`/`hook`/`cta`; e o modelo é preso ao projeto de origem.
4. A variação de conteúdo deve seguir `data-composition-variables` (formato já em uso em
   `renderers/hyperframes/compositions/components/push-in.html:30-33`), não um placeholder
   próprio: zero ocorrências em `templates/*/index.html` e nos 6 HTML de `r41-candidato-c`, e
   busca por `composition-variables`/`variables` em `renderers/hyperframes/adapter/*.mjs`,
   `tools/render_hyperframes.py` e `tools/studio_queue.py` retorna **nada**.

Risco nomeado para a Fase F: o enum `defaultPreset` do brand-kit pertence à fábrica legada —
os 5 tenants o preenchem e `tools/tests/test_tenant_contracts.py:116` exige que valor fora do
enum falhe. O identificador do preset comercial deve viver em namespace próprio.

## Comandos e verificações executadas

- `git rev-parse --show-toplevel` -> `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`;
  worktree auditada `.../.workspace/worktrees/r42`.
- `sha256sum .workspace/tmp/r42/missao-r42-original.txt` ->
  `0568c963e80d54547cf920bafce1f04a28ac9978575697bda990e342ee4c5376` (bate com o contrato).
- `git worktree list --porcelain` (28 worktrees; nenhuma alheia tocada);
  `git status --short --branch` na worktree: limpo e em paridade com o remoto.
- Leituras: `tools/preset_runner.py:60-70`, `tools/studio_templates.py:1-60,100-178,387-410,481-560`,
  `tools/video_studio.py:910-945`, `renderers/hyperframes/adapter/native-project.mjs:212-265`,
  `renderers/hyperframes/adapter/tenant.mjs:134-153`, `schemas/brand-kit.schema.json`,
  `renderers/hyperframes/TEMPLATE.md`, `templates/*/hyperframes.json|meta.json`,
  `tenants/*/guardrails.json` (loop Python: chaves, allowlists e `audioPolicy`).
- Buscas: `catalog`, `preset`, `local-pipeline`, `nativeProject`,
  `data-composition-variables`, `defaultPreset`, `composition-variables|variables` no adapter.
- Extração do grafo de imports dos módulos `tools/studio*` e `tools/video_studio.py`
  (sem ciclos; `video_studio.py` é a raiz de composição).
- Verificação de âncoras citadas: `preset_runner.py:1188,1269`; `types.ts:51`;
  `run_tests.py:57,161-163`; `studio_queue.py:1726-1730`; `studio_templates.py:152`;
  contagens `tools/tests` = 59, `platform/tests` = 42, `.agents/skills` = 31.
- Varredura de glifos CJK/cirílicos/fullwidth no documento gerado: **0 linhas**.

## Bloqueios e render

Nenhum render executado (fase de leitura). Nenhum MP4 ou mídia gerado. Nenhum servidor, Chrome
ou processo em segundo plano iniciado. Nenhum arquivo fora de `<RAIZ>` criado por esta fase
(só o cache de transporte do harness, declarado no handoff).

## Estado no TaskFlow

`completed` — critérios da T-043 atendidos: matriz preenchida por caminho real, conclusões
estendido vs criado e decisão explícita e fundamentada sobre reutilizar o sistema existente.

# R4.2 Fase C — auditoria da arquitetura atual

Registro da §7 da missão. Escopo: **apenas leitura** da árvore versionada da branch
`feat/r42-presets-comerciais` (worktree `.workspace/worktrees/r42`). Nenhum módulo foi
criado, movido ou alterado por esta fase; nenhuma decisão de design das Fases E/F foi
antecipada aqui — o produto é o mapa, a matriz e a decisão de reutilização.

Caminhos são relativos a `<RAIZ>` (`git rev-parse --show-toplevel` da estação). Números de
linha foram conferidos na árvore desta branch nesta estação e servem de âncora, não de
garantia em revisões futuras.

## 1. Método

1. Listagem direta de `tools/`, `platform/`, `schemas/`, `tenants/`, `templates/`,
   `renderers/hyperframes/`, `tests/`, `.agents/` e leitura dos arquivos citados na matriz.
2. Busca por `preset`, `template`, `catalog`, `allowlist`, `nativeProject`,
   `data-composition-variables` e `local-pipeline` em código, schema e docs.
3. Extração do grafo de importações dos módulos do Studio.
4. Confronto com o contexto verificado da Fase B
   (`docs/planejamento/R42-CONTEXTO-TECNICO.md`) e com as decisões vigentes
   `docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md`,
   `docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md` e
   `docs/decisoes/MKT-PIPELINE-001-pipeline-criativo-modular.md`.

## 2. Matriz de componentes (20 pontos da §7)

| # | Componente | Caminho | Responsabilidade | Reutilizável? | Alteração necessária |
| --- | --- | --- | --- | --- | --- |
| 1 | Catálogos existentes | `platform/src/output-profiles/catalog.ts` (+ `geometry.ts`, `rules.ts`, `types.ts`, `local-export.ts`); `tools/tenant_validator.py:251` (`list_tenants`); `tools/factory_cli.py:1223` (`list`) | Catálogo versionado de perfis de saída com revisão e geometria; listagem de tenants e de campanhas | Sim — é o catálogo canônico de formatos | Nenhuma no núcleo. A preset referencia `profileId` + `profileRevision` já publicados |
| 2 | Presets existentes | `tools/preset_runner.py:63-65` (`PRESET_SAAS_DEMO`, `PRESET_SHORTS_COMPLETO`, `SUPPORTED_PRESETS`); dispatch `:1165`; seleção `:1056`; `schemas/brand-kit.schema.json` (`defaultPreset`, enum fechado) | Motor legado multi-tenant de pacotes 1080x1920 desenhados em PNG, com `.srt` e `requireSrt` | **Não como base da R4.2.** Congelado por decisão registrada em `docs/contexto/ESTADO-ATUAL.md`, fora do VIDEO CLEAN e sem HyperFrames | Preservar o namespace `defaultPreset`. Não inserir `saas-product-showcase` nesse enum: `preset_runner.py:1057-1058` recusaria o valor e `factory_cli` o listaria como executável pela fábrica |
| 3 | Templates de mídia | `tenants/<id>/brand-kit.json` (`palette`, `typography`, `headerOverlay`, `subtitleStyle`, `uiLabels`); `schemas/brand-kit.schema.json`; `tenants/<id>/fixtures/` | Tokens de marca e defaults de legenda por tenant | Sim | Nenhuma. A preset lê o brand-kit do tenant; não transporta cores próprias |
| 4 | Templates de composição | `templates/story_reel_vertical/`, `templates/youtube_horizontal/`, `templates/reel_link_overlay/` (`index.html` + `hyperframes.json` + `meta.json` + `package.json` + `AGENTS.md`/`CLAUDE.md`); `templates/CAMPAIGN_TEMPLATE.md`; `renderers/hyperframes/TEMPLATE.md`; `renderers/hyperframes/compositions/components/*.html` | Esqueletos de projeto HyperFrames renderizável e contrato de edição de uma composição | Parcial — o mecanismo de parâmetros existe, mas não está ligado ao caminho de render | Declarar `data-composition-variables` no projeto nativo da preset (o formato já está em uso em `renderers/hyperframes/compositions/components/push-in.html:30-33`: `id`, `type`, `role`, `label`, `description`, `default`, `options`). Não inventar segunda linguagem de slots |
| 5 | Tenants | `tenants/{clinica-vital,estudio-flow,marca-salao,meu-salao,multitrack-hub}/`; `tools/tenant_validator.py:262` (`load_and_validate_tenant`); `tools/tenant_scaffolder.py` | Identidade, guardrails, fixture e campanhas por marca; onboarding com fail-closed | Sim | Nenhuma. A validação strict é o gate de tenant da preset |
| 6 | Brand-kits | `tenants/<id>/brand-kit.json`; espelho no núcleo `platform/src/tenant-policy-contract.ts:109-128` | Contrato de identidade consumido por render e por política | Sim | Nenhuma; se a Fase F precisar de um campo de preset no brand-kit, alterar schema + espelho TS + validador + testes na mesma entrega (`additionalProperties: false`) |
| 7 | VideoRequests | `platform/schemas/video-request.schema.json`; `platform/src/video-request-contract.ts`; `platform/src/compile-video-request.ts`; exemplo `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/pedido-r41-candidato-c.video-request.json` | Contrato de instância: perfis, mídias, cenas, estilos | Sim — é o documento que uma preset materializa | Nenhuma para instanciar. Campo novo = schema + TS + validador + testes juntos. O compilador é puro (sem I/O, relógio ou marca) e a preset não pode quebrar essa pureza |
| 8 | Projetos nativos | `renderers/hyperframes/compositions/marca-salao/{ns001-hf-v1,ns001-hf-v11,r41-candidato-c,reel-v4}/`; `tools/video_studio.py:910` (`validate_native_project`), `:923` (`native_project_inventory`) | Estrutura HTML + sidecars `.motion.json` + `assets/` + `vendor/` renderizável pelo adaptador | Sim | A preset referencia um projeto nativo; falta política declarada de **materialização de instância** (copiar e re-pinhar hash, ou manter bytes e variar por parâmetro) |
| 9 | Registro de allowlist | `tenants/marca-salao/guardrails.json` → `hyperframes.nativeProjectScope: "internal-draft"` + `nativeProjectSha256Allowlist` (5 hashes); `renderers/hyperframes/adapter/tenant.mjs:150` (`validateNativeProjectHash`); `native-project.mjs:212` (`hashNativeProject`); pino em `tools/tests/test_tenant_contracts.py:174-184`; `renderers/hyperframes/hyperframes.lock.json` | Bloqueio de projeto nativo e de asset fora do hash conhecido | Sim — é o gate de integridade | Atrito central: três camadas de hash por byte (allowlist do tenant, lock do registry, `provenance.json` da campanha). Só `marca-salao` tem allowlist; os outros quatro tenants não têm seção `hyperframes`. Nenhum hash desconhecido entra na allowlist global |
| 10 | Persistência de trabalhos | `.workspace/studio/works/<workId>/work.json` (`tools/video_studio.py:848-853`, layout `:1655-1658`, listagem `:1711-1735`); loja de modelos `.workspace/studio/templates/<id>/` (`tools/studio_templates.py:45-56`, `:49-50`) | Estado de trabalho e revisões imutáveis de modelo | Sim | Nada no formato. Limitação de classe: `.workspace/` não sincroniza, então o **catálogo de presets precisa ser versionado**, não pode nascer só nessa loja |
| 11 | Rotas da API | `tools/video_studio.py:3591` (`do_GET`), `:3793` (`do_POST`), `:3627` `/api/templates`, `:3631` `/api/templates/get`, `:3838` `/api/templates/save`, `:3852` `/api/templates/plan`, `:3854` `/api/templates/create`, `/api/queue*`, `/api/export` | HTTP do Studio (servidor único em `ThreadingHTTPServer`, `:4024`). `platform/` não tem servidor | Sim | Rotas de catálogo/instância de presets na Fase K, no mesmo servidor. Não abrir segundo serviço HTTP |
| 12 | Video Studio | `tools/video_studio.py` (4 085 linhas) + `tools/video_studio.py`/`studio_review.py`/`studio_media.py`/`studio_planning.py`/`studio_video_api.py`; UI vanilla `tools/studio/{index.html,app.js,planning.js,media.js,style.css}`; UI React 19 + Vite 8 `tools/studio/frontend/src/` | Painel de operação: obras, projetos, perfis, fila, revisão, modelos | Sim | A UI de presets entra no caminho que o Studio já serve. Sobreposição conhecida: `TemplateDialogs.jsx` e `app.js:4308-4494` chamam as mesmas rotas `/api/templates*` |
| 13 | Fila de produção | `tools/studio_queue.py` (2 555 linhas): SQLite `.workspace/studio/production-queue.sqlite` (`:124`), fences (`:125`, `:1714`), tabelas `:156-240`, staging `:1634`, `plan_batch:553`, `enqueue_batch:845`, `run_once:1873`, execução por subprocess `:1726-1760` | Fila persistente, executor único em série, snapshot com `snapshot_sha256`, retomada e cancelamento | Sim | Nenhuma mudança de contrato para aceitar uma instância de preset: hoje **não há nenhuma ocorrência** de `preset`/`template` no arquivo; o `snapshot` já congela `renderer.nativeProject` (`:437-439`, `:492-495`). Défeto I-22 (job preso em `running`, sem watchdog) segue aberto |
| 14 | Adaptador HyperFrames | `renderers/hyperframes/adapter/{hf_adapter,native-project,compose,tenant,paths,page-network-guard}.mjs`; `tools/render_hyperframes.py`; `renderers/hyperframes/scripts/hf-adapter.sh` | Motor principal de render (decisão MKT-VIDEO-003), validação de slots, geometria, GSAP pin, rede negada | Sim | Se a preset variar por parâmetro, é aqui que `data-composition-variables` precisa ser lido — hoje nenhum consumidor no pipeline (busca em adapter, `render_hyperframes.py` e `studio_queue.py` retorna zero). Substituir o motor é proibido |
| 15 | Adaptador local-pipeline | `tools/render_pipeline.py:49` (`ADAPTER_ID = 'local-pipeline-render'`), `tools/render_bridge.mjs`, `tools/render_local.py`; `tools/render/README.md` | Render local legado/fallback (ASS, `-an`, `--clean`), execução de `CreativeExecutionPackage` | Sim, como fallback explícito | Nenhuma. Fallback nunca silencioso (MKT-VIDEO-003); a preset registra o motor escolhido no manifesto |
| 16 | Exportação | `tools/delivery_package.py` (`package-manifest.json`, `:390-419`), `tools/delivery_verify.py` (`:171-247`), `tools/produce_video.py` (`--clean`), `tools/assemble_v3_delivery.py`, `tools/publish_pack.py` | Empacotamento, verificação por hash e cópias por rede | Sim | Reaproveitar o empacotador existente; padrão de exportação da preset = perfis do catálogo + `--clean`, sem terceiro empacotador |
| 17 | Manifestos | `02-reels-shorts/r4-agenda-por-profissional/pacote-avaliacao/09-manifesto.json` (manual); `renderers/hyperframes/compositions/marca-salao/*/assets/provenance.json` (canônico máquina-legível); `delivery-manifest.json` (gerado pela fila); `manifest.json` do motor legado (`tools/preset_runner.py:1188`, `:1269`) | Rastreabilidade de origem, licença, hashes e comandos | Sim | A instância de preset deve escrever nos formatos já existentes (`provenance.json` + `delivery-manifest.json`), não criar um terceiro manifesto |
| 18 | Testes | `tools/tests/` (59 `test_*.py`), `platform/tests/` (42 `*.test.ts` + `contracts/`), `tests/e2e/` (1), `renderers/hyperframes/tests/`, `tools/ci_*_proof.py` (12); runner `tools/run_tests.py:57` (grupos) e `:161-163` (partição) | Suítes Python/TS, provas HTTP de Studio, paridade de schemas | Sim | Entrar nos grupos `smoke`/`fast`/`render` do runner: a **contagem de módulos é contrato** travado por `tools/tests/test_run_tests.py` e por `docs/governanca/CI-E-PRS.md`; mudar contagem exige ajustar o pino na mesma entrega |
| 19 | Skills | `skills-lock.json` (9 skills fixadas de `heygen-com/hyperframes@commit cfaefdc5…` com `computedHash`); `.agents/skills/` (31 próprias, incluindo `brand-visual-compliance`, `campaign-factory`, `creative-director`, `motion-quality-reviewer`, `registry-scout`, `storyboard-motion-director`, `style-sampling`) | Conhecimento de operação HyperFrames e gates de revisão próprios do projeto | Sim | Nenhuma skill nova é pré-requisito da preset. Quem mantém o lock é `.agents/skills/registry-scout/scripts/update-lock.py:167-176` |
| 20 | Sistema de validação | `tools/tenant_validator.py` (`validate_against_schema:94`, `validate_text_against_guardrails:190`, `validate_fixture_data:214`); `platform/src/validate-*.ts` + paridade Ajv em `platform/tests/contracts/`; `renderers/hyperframes/tests/registry-consumption.mjs:353-371`; `tools/studio_preflight.py`; `tools/editorial_qa.py`; `marcas/marcasalao/comfyui/marcasalao_media_guard.py` | Gate de contrato, texto, mídia e proveniência | Sim | A preset reusa o gate existente (tenant strict + allowlist + QA editorial). `marcasalao_media_guard.py` é outro domínio (arte IA/Postiz) e não é o validador de vídeo |

## 3. Duplicações e sobreposições constatadas

1. **Dois significados para "preset".** `schemas/brand-kit.schema.json` define
   `defaultPreset` com enum `["saas-demo","shorts-completo"]` e todos os cinco tenants o
   preenchem; o único consumidor é o motor legado (`tools/preset_runner.py:1056`,
   `tools/factory_cli.py:244,528,1223`). Os valores são pinados por teste em
   `tools/tests/test_factory_cli.py:65-73` e `tools/tests/test_tenant_contracts.py:40-66`, e
   `test_tenant_contracts.py:116` exige que um valor fora do enum **falhe**. O namespace está
   ocupado por um sistema congelado.
2. **Duas UIs do Studio** mantendo as mesmas ações: `tools/studio/app.js:4308-4494` e
   `tools/studio/frontend/src/components/TemplateDialogs.jsx:32-315` chamam
   `/api/templates`, `/api/templates/save`, `/api/templates/plan`, `/api/templates/create`.
   O build React é gerado em runtime (`tools/video_studio.py:677`, `:730-768`, `:3418-3441`)
   e `dist/` não é versionado.
3. **Três camadas de integridade por hash** com mecanismos independentes: allowlist de
   projeto nativo no tenant, `hyperframes.lock.json` do registry e `provenance.json` da
   campanha. São gates complementares, não redundantes, e todos sensíveis a byte.
4. **Dois formatos de manifesto** para a mesma função de rastreabilidade: um escrito por
   sessão (`09-manifesto.json`, `generatedBy` textual) e um gerado por código
   (`delivery-manifest.json`). A fonte máquina-legível real é `assets/provenance.json`.
5. **`platform/` não expõe preset nem template.** Nos cinco schemas centrais
   (`video-request`, `composition`, `project`, `output-plan`, `visual-style`) não há campo de
   preset; a palavra "preset" ali designa geometria interna do catálogo
   (`output-plan.schema.json:97,120`, `platform/src/output-profiles/geometry.ts:24-40`) e o
   estado de exportação (`platform/src/output-profiles/types.ts:51`). `stylePack` não existe.

## 4. Módulos extensíveis

- `tools/studio_templates.py`: ciclo completo de template já resolvido (captura com
  detecção de edição concorrente `:148-152`, revisões imutáveis `:219`, plano de variações
  `:455`, instanciação transacional com staging e rollback `:481-…`, hashes por mídia
  `:120-146`, erros recuperáveis tipados `:28`).
- `renderers/hyperframes/adapter/native-project.mjs`: validação estrutural pronta
  (`prepareNativeProject:227` exige slots `data-composition-src`, sidecar do índice, GSAP
  pinado, geometria e duração batendo com o perfil).
- `platform/src/output-profiles/`: catálogo de perfis com revisão — entrada natural de
  "padrões de exportação" reutilizáveis.
- `platform/src/visual-style-contract.ts` + `serialize-visual-style.ts` +
  `platform/schemas/visual-style.schema.json`: estilo reutilizável determinístico, porém
  restrito a `title` (cinco campos).

## 5. Contratos que precisam ser preservados

1. `platform/schemas/video-request.schema.json` com `additionalProperties: false` em todos os
   níveis e cena exigindo `id`, `durationMs`, `mediaId`, `caption`, `narration`.
2. Pureza do compilador `platform/src/compile-video-request.ts` (sem disco, relógio, ambiente
   ou marca).
3. `audioPolicy` por tenant: os cinco têm `allowAudioTrack: false` exceto `multitrack-hub`
   (`true`); `requireSrt` é `false` apenas em `marca-salao`. VIDEO CLEAN vale no render.
4. `hyperframes.nativeProjectScope` e a allowlist de hashes como gate — nenhuma adição de
   hash desconhecido para obter verde.
5. Contagens de suíte em `tools/run_tests.py` (smoke/fast/render) pinadas por teste.
6. `docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md`: HyperFrames é o motor;
   fallback local é registrado, nunca silencioso.

## 6. Dependências circulares

Nenhuma no grafo dos módulos do Studio. Imports diretos de primeira camada:

```
video_studio      -> build_video render_hyperframes render_local delivery_package delivery_verify
                     studio_queue studio_media studio_planning studio_review studio_connections
                     studio_templates studio_video_api tenant_validator
studio_queue      -> render_hyperframes render_local studio_review
studio_media      -> render_local studio_connections studio_review
studio_planning   -> render_local studio_connections studio_review
studio_templates  -> render_local studio_review
studio_review     -> render_local
render_local      -> build_video
tenant_validator  -> render_local
```

`tools/video_studio.py` é a raiz de composição; as demais camadas não importam de volta.
Um catálogo de presets deve entrar como módulo de camada baixa (consumido por
`video_studio.py` e `studio_queue.py`) para não criar ciclo com a UI.

## 7. Pontos de integração

- Preset → VideoRequest instanciado → `platform/src/compile-video-request.ts` → fila
  (`tools/studio_queue.py:845`) → executor (`:1726-1760`) →
  `tools/produce_video.py`/`tools/render_hyperframes.py` → `tools/delivery_package.py` →
  `tools/delivery_verify.py`.
- Preset → projeto nativo escolhido por `renderer.nativeProject`
  (`tools/video_studio.py:2068-2069`, `:2209-2210`) → inventário e hash (`:923`,
  `native-project.mjs:212`) → allowlist (`tenant.mjs:150`).
- Preset → brand-kit/guardrails do tenant via `load_and_validate_tenant` → textos auditados
  por `validate_text_against_guardrails`.
- UI → `/api/templates*` (vanilla e Astryx) → a mesma superfície para o catálogo de presets.

## 8. Limitações

1. **A preset comercial não tem onde declarar conteúdo variável hoje.** Zero ocorrências de
   `data-composition-variables` em `templates/*/index.html` e nos seis arquivos HTML de
   `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/` (`index.html` +
   `compositions/c1-hook..c5-cta`). O mecanismo existe só em composições de arquivo único
   vindas do registry.
2. **Trocar texto em HTML muda byte e, portanto, hash de projeto nativo** — exige pino novo
   na allowlist do tenant a cada instância, o que conflita com a proibição de adicionar hash
   desconhecido e com a exigência de que o operador não toque em allowlist.
3. **A loja de modelos é local de estação** (`.workspace/studio/templates/`) e só captura
   documentos de trabalho; `capture_work_snapshot` (`tools/studio_templates.py:100-176`)
   **não** grava `renderer`/`nativeProject`, então a composição HyperFrames fica fora do
   modelo hoje.
4. **As variações só substituem quatro campos** — `name`, `title`, `hook`, `cta`
   (`tools/studio_templates.py:387-408`). Não há substituição por cena, por slot de mídia nem
   de narração, que são exigidos pela §2 da missão.
5. **Modelo preso ao projeto de origem** (`TEMPLATE_PROJECT_MISMATCH`, V1), contra o objetivo
   de reuso entre marcas.
6. Só `marca-salao` tem `hyperframes` no guardrails; as outras marcas não têm allowlist de
   projeto nativo para validar uma preset multi-tenant.
7. Défeto I-22 (fila presa em `running`, sem watchdog) documentado em
   `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md`.
8. Gates de CI: mexer em `tools/`, `schemas/`, `tenants/` ou `docs/` dispara render real
   (pior caso observado 73,5 min em Windows; teto 120 min com piso 90 travado por teste).
9. `docs/contexto/ESTADO-ATUAL.md`, `docs/README.md` e `docs/governanca/CI-E-PRS.md` têm as
   defasagens registradas na Fase B §7; nenhuma foi corrigida por esta fase.

## 9. Decisão de reutilização (fundamento da regra da §7)

**Estender; não criar um segundo sistema de templates/presets.** A decisão se decompõe em
quatro conclusões, cada uma ancorada nos fatos acima:

1. **Não estender `tools/preset_runner.py`.** Ele é o único dono atual do identificador
   `preset` (`SUPPORTED_PRESETS:65`), está congelado por decisão registrada, desenha quadros
   em PNG com a própria primitiva bitmap, escreve `.srt` e honra `requireSrt` — política
   anterior ao VIDEO CLEAN — e não conhece HyperFrames. Acoplar "SaaS Product Showcase v1" a
   esse motor significaria reescrever o caminho comercial sobre um motor legado, e ainda
   poluir o enum do brand-kit que hoje os testes exigem fechado.
2. **A espinha a estender é `tools/studio_templates.py`.** É o único lugar do repositório que
   já resolve o ciclo completo de reuso com segurança exigida pela missão: captura com
   detecção de edição concorrente, revisões imutáveis, hashes de mídia, instanciação
   transacional com rollback, erros de conflito tipados e rotas/HTTP já expostos no Studio. O
   trabalho da R4.2 é acrescentar o que falta nele (camada de catálogo versionada, snapshot de
   projeto nativo, substituição por cena/slot/narração, reuso entre projetos), não reimplementar
   essa máquina.
3. **A camada que falta é um artefato de catálogo versionado, não um segundo motor.** Como a
   loja de modelos é `.workspace/` (não sincroniza) e a preset precisa ser portátil e
   revisável, o preset comercial deve ser um documento **rastreado no Git**, lido e validado
   pelo mesmo par tenant strict + allowlist + QA, e entregue ao Studio pelas rotas existentes.
   Isso é extensão do sistema de templates com uma nova classe de dado, não um novo sistema de
   templates.
4. **A variação de conteúdo deve seguir o contrato de variáveis do HyperFrames**
   (`data-composition-variables`, já em uso nos componentes do registry) em vez de inventar
   placeholders próprios ou substituição textual de HTML. Consequência obrigatória a decidir na
   Fase E, registrada aqui como limitação e não como solução pronta: ligar esse mecanismo ao
   adaptador é o que preserva o hash do projeto nativo; sem isso, cada instância gera hash novo
   e esbarra na allowlist.

Contratos a não conflitar: o identificador de preset comercial deve viver em namespace próprio
(e não no enum `defaultPreset` do brand-kit, que pertence à fábrica legada), mantendo os dois
sistemas legíveis e separados enquanto a fábrica permanecer congelada.

## 10. Estado

Fase C concluída como auditoria de leitura. Nenhum render executado, nenhuma mídia gerada,
nenhum servidor ou Chrome iniciado por esta fase. A Fase D (inventário de skills) e a Fase E
(desenho) partem desta matriz; a Fase F decide o contrato do artefato.

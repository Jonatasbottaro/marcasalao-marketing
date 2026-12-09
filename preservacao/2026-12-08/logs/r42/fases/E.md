# Fase E — desenho da arquitetura de presets (R4.2)

- **Item:** T-045 · **§** 9 da missão (linhas 496–603) · **Complexidade:** high · **Depende:** T-043 (C), T-044 (D)
- **Execução:** sessão `d98e1571-30e9-4c4d-afe4-8d645f855df6` · `runId`
  `a66120c2-a997-4ca3-9b16-7fc0e5ddd931` · `attemptId` `252a6066-7bf2-4abe-82d6-b3825319f8d2`
  · iniciado em 2026-12-06T20:10Z
- **`<RAIZ>`:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (host `Escritorio`)
- **Worktree:** `.workspace/worktrees/r42`, branch `feat/r42-presets-comerciais`, HEAD `f69ce7f`
- **Versão canônica versionada:** `docs/planejamento/R42-ARQUITETURA-PRESETS.md` (esta fase promove o desenho ao Git)

Natureza: **desenho**. Nenhum código de produção foi criado ou alterado; nenhum render, servidor
ou Chrome foi usado. Fonte da missão conferida nesta estação: SHA-256 de
`.workspace/tmp/r42/missao-r42-original.txt` = `0568c963e80d54547cf920bafce1f04a28ac9978575697bda990e342ee4c5376`.

## 1. Diagrama da arquitetura proposta

```
                       [ versão rastreada no Git ]              [ dado de estação / efêmero ]

  E.1 DEFINIÇÃO              E.4 CATÁLOGO                 E.2 INSTÂNCIA            E.3 INSTANCIADOR
  presets/<id>/<v>.json  -->  tools/preset_catalog.py  -->  PresetInstance    -->   tools/preset_instantiate.py
  (referencia, não copia)     (leitura + validação          (valores por id +       (valida, monta request,
                              de presets instalados)         midias da campanha)     escreve variables.json FORA
       |                                                              |             do projeto, calcula hashes)
       |  referencia                                                 |  snapshot
       v                                                              v
  renderers/hyperframes/compositions/<tenant>/<projeto>/  ....  tools/studio_queue.py (fila EXISTENTE)
  + projeto nativo pinado por SHA-256 na allowlist do           |  _stage_frozen_native_project -> staging/frozen/...
    tenant (gate EXISTENTE)                                     |  cmd -> tools/render_hyperframes.py (+ --variables-file)
                                                                v
  platform/schemas/video-request.schema.json  ---->  platform/src/compile-video-request.ts (puro)
                                                                |
  E.5 STUDIO (rotas EXISTENTES, mesmo servidor)                 v
  /api/presets, /api/presets/get, /api/presets/instance ->  renderers/hyperframes/adapter/hf_adapter.mjs
  tools/video_studio.py + tools/studio (uma UI por caminho           |  prepareNativeProject + hash gate
  que o Studio ja serve)                                             v
                                                                E.6 MOTOR hyperframes render --variables-file
  E.1 identidade visual: tenants/<tenant>/brand-kit.json             |  (motor OFICIAL, nao substituido)
  E.1 exportacao: platform/src/output-profiles/catalog.ts            v
  (perfil + revisao ja publicados)                              MP4 VIDEO CLEAN + provenance.json
                                                                + delivery-manifest.json (empacotador EXISTENTE)
```

## 2. Mapa de responsabilidades

| Bloco | Responsabilidade | Reusa (não duplica) | Novidade real |
|---|---|---|---|
| E.1 Definição | Identificador, versão, nome comercial, descrição, categoria, formatos, motor, requisitos, cenas, slots de mídia, campos configuráveis, defaults, restrições, identidade, motion, preview, proveniência, compatibilidade | `output-profiles/catalog.ts` (formatos), `brand-kit.json` (identidade), allowlist do tenant + `hyperframes.lock.json` (integridade) | um artefato de catálogo **versionado** que referencia o que já existe |
| E.2 Instância | Dados de **uma** campanha: id da campanha, preset+versão, tenant, formato, títulos, subtítulos, mídias, CTA, narração, configurações autorizadas, estado de produção, proveniência | `VideoRequest` (campos verificados: `schemaVersion`,`id`,`project`,`title`,`profiles`,`media`,`scenes`) e `works/<workId>/work.json` | o objeto de **valores** por id; nenhum HTML por campanha |
| E.3 Instanciador | Validar parâmetros e slots, resolver identidade, preparar assets, gerar composição e sidecars, gerar/adaptar `VideoRequest`, preparar manifesto, calcular hashes, preservar rastreabilidade — **sem executar código arbitrário do operador** | `load_and_validate_tenant`, `validate_text_against_guardrails`, `prepareNativeProject`, `_stage_frozen_native_project`, `hashNativeProject`, `native_project_inventory`, `provenance.json`, `delivery-manifest.json` | módulo de camada baixa (sem HTTP, sem UI, sem fila) que traduz (preset, instância) → request + `variables.json` |
| E.4 Registro/catálogo | Presets instalados, versões, metadados, compatibilidade, categorias, status, preview | árvore `presets/`; disciplina de lock da skill `registry-scout` | nada — projeção de arquivo versionado, sem banco próprio |
| E.5 Integração com o Studio | Localizar, ler, escolher formato, preencher, escolher mídias, criar, reabrir, validar, preview, exportar | `video_studio.py` (mesmo `ThreadingHTTPServer`), `/api/queue*`, `/api/export`, reabertura por `work.json`, `--still` | rotas de preset **no servidor que já existe** |
| E.6 Motor | Renderizar | `hyperframes render` via `hf_adapter.mjs`; fallback local registrado | nenhuma — determinado pela §9 e por `MKT-VIDEO-003` |

## 3. Decisão → alternativa descartada → motivo

| # | Decisão | Alternativa descartada | Motivo |
|---|---|---|---|
| D-E1 | Variação por parâmetros no render (`--variables-file`), projeto nativo imutável | Copiar o projeto por campanha e pinar hash novo na allowlist | cada instância geraria hash desconhecido e o operador teria de tocar `guardrails.json` — contra a proibição de hash novo e contra a Fase I |
| D-E2 | Nenhuma substituição textual de HTML por campanha | sed/regex no `index.html` na instanciação | `verifyNativeProjectUnchanged` (`hf_adapter.mjs:203-214`) encerra com `NATIVE_PROJECT_MUTATED`; quebraria determinismo e proveniência |
| D-E3 | `variables.json` vive fora do projeto (staging da tentativa, irmão de `frozen/native-project`) | Escrever `variables.json` dentro do projeto nativo | entraria no hash: a única isenção de `listProjectFiles` é `.hyperframes` (`native-project.mjs:50`); usá-la acoplaria o catálogo a uma pasta privada do motor |
| D-E4 | Catálogo como artefato rastreado no Git (`presets/`) | Materializar presets em `.workspace/studio/templates/` | `.workspace/` não sincroniza e `capture_work_snapshot` (`studio_templates.py:100-176`) não grava `renderer`/`nativeProject` |
| D-E5 | Namespace próprio para preset comercial | Reaproveitar `defaultPreset`/`SUPPORTED_PRESETS` | o nome pertence à fábrica legada (`tools/preset_runner.py:63-65`), congelada, sem HyperFrames e pré-VIDEO CLEAN; enum fechado em `schemas/brand-kit.schema.json:152-155` com teste exigindo falha em `tools/tests/test_tenant_contracts.py:115-117` |
| D-E6 | A preset referencia perfil + revisão já publicados | A preset trazer geometria/duração próprias | o adaptador já casa geometria e duração com o perfil (`native-project.mjs:236-247`); duplicar criaria segunda fonte de verdade |
| D-E7 | Identidade sempre lida do brand-kit do tenant | Levar paletas/tipografia dentro da preset | a preset deixaria de ser multi-marca e o gate `brand-visual-compliance` perderia o ponto de controle |
| D-E8 | Executar sem código arbitrário do operador | Aceitar snippet JS/CSS por campanha | valores são declarativos; `validateLocalReferences` (`native-project.mjs:151-198`) só inspeciona bytes autorados, e código injetado seria execução não revisada |
| D-E9 | Estender `tools/studio_templates.py` como espinha de reuso | Estender `tools/preset_runner.py` | é o único ponto com ciclo de reuso já resolvido: captura `:100`, revisões imutáveis `:219`, plano de variações `:455`, instanciação transacional `:481` |
| D-E10 | Rotas de preset no mesmo servidor do Studio | Serviço HTTP paralelo para catálogo | `video_studio.py:4024` é um `ThreadingHTTPServer` único e `platform/` não expõe servidor |
| D-E11 | Fila, executor, empacotador e validadores permanecem os existentes | Nova fila / novo sistema de trabalhos / terceiro manifesto | proibição literal da §9 (E.6); `_stage_frozen_native_project` + `snapshot_sha256` já congelam `renderer.nativeProject` |
| D-E12 | Preview e exportação reusam `--still` e `delivery_package`/`delivery_verify` com `--clean` | Empacotador específico de preset | §9 veda duplicar; a preset define **quais** perfis exportar, não **como** |

## 4. Confirmação de que nenhum subsistema foi duplicado

| Proibição (§9) | Estado | Evidência conferida nesta estação |
|---|---|---|
| Não acoplar o catálogo à implementação interna do navegador | Confirmado — catálogo só conhece ids, hashes e nomes de arquivo | rotas do Studio já existentes (`video_studio.py:3627-3854`); build React gerado em runtime (`:677`, `:730-768`) |
| Não criar outra fila de renderização | Confirmado — instância entra na fila existente | `studio_queue.py:845` (`enqueue_batch`), `:1873` (`run_once`), executor `:1726-1760` |
| Não criar outro sistema de trabalhos persistentes | Confirmado — persistência segue `works/<workId>/work.json` | `video_studio.py:848-853`, layout `:1655-1658` |
| Não duplicar o sistema de manifestos | Confirmado — instância escreve `provenance.json` + `delivery-manifest.json` | Fase C matriz #17; `delivery_package.py:390-419` |
| Não criar outro motor | Confirmado — HyperFrames permanece o motor | `docs/decisoes/MKT-VIDEO-003-*.md`; `hf_adapter.mjs:485` |
| Não executar código arbitrário do operador | Confirmado — valores declarativos + `--strict-variables` | §2 do documento versionado |

## 5. Fatos verificados nesta estação (base do desenho)

1. `hashNativeProject` hash de todos os arquivos do projeto (`native-project.mjs:212-226`;
   `hashPayload` `:206-210`; `TEXT_FILE` `:204`) → byte de instância dentro do projeto = hash novo.
2. `listProjectFiles` exclui **só** `.hyperframes` (`native-project.mjs:48-59`, linha 50).
3. `verifyNativeProjectUnchanged` chamado em `hf_adapter.mjs:390`, `:462`, `:531` → projeto não
   pode ser mutado pela instância.
4. `NATIVE_WORKDIR_MISMATCH` (`hf_adapter.mjs:296-299`): com `--native-project`, workdir tem de
   ser o próprio diretório do projeto.
5. A fila já isola o projeto em `staging/frozen/native-project` e exige igualdade de hash
   (`studio_queue.py:1273-1305`) → existe destino efêmero para o dado de instância.
6. `grep` de `composition-variables|compositionVariables|--variables` em `tools/`,
   `renderers/hyperframes/adapter/`, `renderers/hyperframes/scripts/`, `platform/src/`:
   **zero consumidores**; os quatro projetos nativos de campanha têm **zero** declarações.
7. Motor pinado (`hyperframes@0.9.103`, inspecionado somente-leitura em
   `.workspace/worktrees/r41/renderers/hyperframes/node_modules/hyperframes`) suporta
   `--variables-file` (`dist/render-F5IRWJQH.js:775`, `dist/chunk-F6WIA74F.js:519`,
   `dist/chunk-CJVMN2WZ.js:107`), recusa valor não declarado
   (`dist/chunk-4FDXQOO6.js:7963`) e é mutuamente exclusivo entre `--batch` e
   `--variables*` (`dist/chunk-F6WIA74F.js:368-371`).
8. `tools/render_hyperframes.py` (400–419) não expõe `--variables-file`; `studio_queue.py:1734-1759`
   monta o `cmd` do render — pontos de ligação das Fases G–K.
9. `tenants/marca-salao/guardrails.json`: `nativeProjectScope: internal-draft`, allowlist com
   **5** hashes; os outros quatro tenants não têm seção `hyperframes`.
10. `schemas/video-request.schema.json`: `required = [schemaVersion, id, project, title,
    profiles, media, scenes]` — a instância se apresenta por esse contrato, sem campo de preset.

## 6. Riscos transferidos (registrados, não resolvidos)

| ID | Risco | Fase responsável |
|---|---|---|
| R-E1 | Mídia injetada por variável não passa por `validateLocalReferences` (varredura lê bytes autorados) — validação de origem de mídia tem de existir no instanciador | H |
| R-E2 | `--batch` é exclusivo com `--variables*` → lote de catálogo = um item de fila por instância | G, J |
| R-E3 | Runtime `hyperframes` ausente na worktree r42 | P |
| R-E4 | Os quatro projetos nativos existentes não declaram variáveis; cobrá-los exige uma passada de autoria com hash novo **revisado** na Fase I | G, J, I |
| R-E5 | Só `marca-salao` tem allowlist → catálogo multi-tenant bloqueado até revisão por marca | J |
| R-E6 | Défeto I-22 (fila presa em `running`) é herdado, não agravado nem resolvido | M |
| R-E7 | Nomes de campo e schema não foram fixados aqui | F |
| R-E8 | Sobreposição de duas UIs do Studio é preexistente | K–V |

## 7. Estado no TaskFlow

`completed` — critério atendido: diagrama (§1), mapa de responsabilidades (§2), tabela
decisão→alternativa descartada→motivo (§3) e confirmação de não duplicação (§4). Promoção
versionada em `docs/planejamento/R42-ARQUITETURA-PRESETS.md` com índice em `docs/README.md` e
`docs/governanca/MAPA-DOCUMENTAL.md`. Próximo candidato: **T-046 (Fase F)**.

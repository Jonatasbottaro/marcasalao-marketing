# R4.2 Fase E — arquitetura de presets comerciais

Registro da §9 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
496–603). Produto: **desenho**, não implementação. Nenhuma linha de produção foi criada ou
alterada por esta fase; os módulos abaixo são proposta, e o contrato formal de cada artefato
é decidido na Fase F (§10).

Base de referência: branch `feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`,
HEAD `f69ce7f`. Caminhos são relativos a `<RAIZ>` (`git rev-parse --show-toplevel` da estação).
Âncoras `caminho:linha` foram conferidas nesta revisão e servem de ponto de partida, não de
garantia futura. Fontes: Fase C (`R42-AUDITORIA-ARQUITETURA.md`) e Fase D
(`R42-SKILLS-E-USO.md`).

## 1. Princípio organizador

**A preset comercial é uma camada de dados versionada sobre os subsystems existentes; nunca um
segundo subsystem.** A variação entre campanhas acontece **por parâmetro resolvido em tempo de
render**, nunca por alteração de bytes do projeto nativo.

Esse princípio não é preferência estética: é consequência de quatro mecanismos já em vigor,
verificados nesta estação.

| Mecanismo verificado | Efeito | Âncora |
|---|---|---|
| `hashNativeProject` hash de **todos** os arquivos do projeto (caminho relativo + conteúdo), com normalização CRLF→LF em texto | qualquer arquivo novo ou texto editado dentro do projeto muda o hash | `renderers/hyperframes/adapter/native-project.mjs:212-226`, `hashPayload` `:206-210`, `TEXT_FILE` `:204` |
| `listProjectFiles` exclui **somente** `.hyperframes` do hash | não existe "subpasta de instância" gratuita dentro do projeto | `renderers/hyperframes/adapter/native-project.mjs:48-59` (linha 50) |
| `verifyNativeProjectUnchanged` re-hash após compose/render e sai com `NATIVE_PROJECT_MUTATED` | o pipeline **proíbe** mutar o projeto nativo durante a instância | `renderers/hyperframes/adapter/hf_adapter.mjs:203-214`, chamadas `:390`, `:462`, `:531` |
| `NATIVE_WORKDIR_MISMATCH`: com `--native-project`, o workdir tem de ser o próprio diretório do projeto | o render roda **sobre** a árvore do projeto, então nada pode ser escrito ali | `renderers/hyperframes/adapter/hf_adapter.mjs:296-299` |
| A fila isola o projeto em staging e exige hash igual ao do snapshot antes de executar | a instância já tem onde viver fora do projeto: o diretório de staging da tentativa | `tools/studio_queue.py:1273-1305` (`_stage_frozen_native_project`), alvo `staging/frozen/native-project` |

Conclusão operacional: **o lugar do dado variável é fora do projeto nativo**, e o mecanismo
oficial para levá-lo até o render é o par de flags do motor já pinado (§2).

## 2. Mecanismo de variação escolhido

O HyperFrames `0.9.103` (pin da estação) já resolve valores no render e no preview:

- `--variables` / `--variables-file` — objeto keyed por id (`{"title":"Q4"}`);
  evidência: `dist/render-F5IRWJQH.js:775` (ajuda do comando `render`), fiação em
  `dist/chunk-F6WIA74F.js:519`, resolução em `dist/chunk-CJVMN2WZ.js:107`.
- As declarações vivem no HTML em `data-composition-variables` (**array** de declarações com
  `id`, `type`, `label`, `default`); valores **não** — são objeto. A distinção é explícita na
  especificação da skill: `.agents/skills/hyperframes-core/references/variables-and-media.md:58-61`.
- Binding declarativo sem script: `data-var-text="id"`, `data-var-src="id"`, `var(--id)`; o
  atributo escrito é o fallback. Mesma fonte, linhas 18–33.
- `--strict-variables` transforma chave não declarada, erro de tipo e `enum` fora de `options`
  em erro — candidato natural ao gate de CI da Fase O. Mesma fonte, linha 54.
- Valor não declarado é recusado pelo motor: `Variable "X" is not declared in
  data-composition-variables` (`dist/chunk-4FDXQOO6.js:7963`).

O que falta **não é capacidade do motor**, e sim ligação: verificado nesta estação, `grep` de
`composition-variables|compositionVariables|--variables` em `tools/`,
`renderers/hyperframes/adapter/`, `renderers/hyperframes/scripts/` e `platform/src/` retorna
**zero consumidores**, e os quatro projetos nativos de campanha
(`renderers/hyperframes/compositions/marca-salao/{ns001-hf-v1,ns001-hf-v11,r41-candidato-c,reel-v4}`)
têm **zero** arquivos com `data-composition-variables`. As declarações existentes estão só em
composições de arquivo único de registry
(`renderers/hyperframes/compositions/components/*.html`, `compositions/marca-salao/*.html`).

Ligação é trabalho das Fases G–K; o desenho abaixo já a pressupõe.

## 3. Arquitetura proposta (E.1–E.6)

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

### Mapa de responsabilidades

| Bloco | Responsabilidade | Reusa (não duplica) | Novidade real |
|---|---|---|---|
| E.1 Definição | Descrever uma família de peças reutilizável: id, versão, nome comercial, descrição, categoria, formatos, motor, requisitos, estrutura de cenas, slots de mídia, campos configuráveis, defaults, restrições, identidade, recursos de movimento, preview, proveniência, compatibilidade de versão | `output-profiles/catalog.ts` para formatos; `brand-kit.json` para identidade; `hyperframes.lock.json` e allowlist do tenant para integridade do projeto | um artefato de catálogo **versionado** apontando para o que já existe |
| E.2 Instância | Guardar os dados de **uma** campanha: id da campanha, id+versão da preset, tenant, formato, títulos, subtítulos, mídias, CTA, narração, configurações autorizadas, estado de produção, referências de proveniência | o próprio `VideoRequest` (`schemaVersion`,`id`,`project`,`title`,`profiles`,`media`,`scenes` verificados no schema) e o `work.json` da loja do Studio | o objeto de **valores** por id (nada de HTML por campanha) |
| E.3 Instanciador | Validar parâmetros, validar slots, resolver identidade, preparar assets, gerar composição, gerar sidecars, gerar/adaptar `VideoRequest`, preparar manifesto, calcular hashes, preservar rastreabilidade | `load_and_validate_tenant`, `validate_text_against_guardrails`, `prepareNativeProject`, `_stage_frozen_native_project`, `hashNativeProject`, `native_project_inventory`, `provenance.json`, `delivery-manifest.json` | módulo de camada baixa **sem HTTP, sem UI e sem fila** que traduz (preset, instância) → request + `variables.json` |
| E.4 Registro/catálogo | Disponibilizar presets instalados, versões, metadados, compatibilidade, categorias, status e preview | leitura de `presets/` na árvore; mesma disciplina de lock/revisão de `registry-scout` | nada — é projeção de arquivo versionado, sem banco próprio |
| E.5 Integração com o Studio | Permitir ao operador localizar, ler, escolher formato, preencher, escolher mídias, criar, reabrir, validar, gerar preview e exportar | `tools/video_studio.py` (mesmo `ThreadingHTTPServer`), rotas `/api/queue*`, `/api/export`, reabertura por `works/<workId>/work.json`, `--still` para preview | rotas de leitura/instanciação de preset **no servidor que já existe** |
| E.6 Motor | Renderizar | `hyperframes render` via `hf_adapter.mjs`, fallback local registrado | nenhuma — por determinação da §9 e de `MKT-VIDEO-003` |

### Correspondência E.3 × incumbências da §9

| Incumbência (§9, E.3) | Dono na arquitetura proposta |
|---|---|
| Validar parâmetros | Fase F (schema) + `--strict-variables` no gate |
| Validar slots de mídia | `prepareNativeProject` (slots `data-composition-src`) + guardrails do tenant |
| Resolver identidade | `load_and_validate_tenant` (`tools/tenant_validator.py:262`) |
| Preparar assets | `_stage_frozen_native_project` / `stageAssets` (`compose.mjs:135`) |
| Gerar composição | `prepareNativeProject` (`native-project.mjs:227`) |
| Gerar sidecars | `.motion.json` já exigido pelo adaptador + `provenance.json` |
| Gerar/adaptar `VideoRequest` | `compile-video-request.ts` mantido puro |
| Preparar manifesto | `provenance.json` + `delivery-manifest.json` |
| Calcular hashes | `hashNativeProject` + `native_project_inventory` + `snapshot_sha256` |
| Preservar rastreabilidade | proveniência da instância (§13, Fase I) |

## 4. Confronto com a arquitetura atual (Fase C)

| constatação da Fase C | estado na proposta |
|---|---|
| §8.1 — preset não tem onde declarar conteúdo variável | **resolvido por projeto**: declaração `data-composition-variables` passa a fazer parte da definição E.1; ligação ao wrapper é a Fase G |
| §8.2 — trocar texto muda byte e hash, exigindo pino novo por instância | **neutralizado**: valores via `--variables-file` fora do projeto; **um** hash revisado atende N campanhas |
| §8.3 — loja de modelos é local e não grava `renderer`/`nativeProject` | **evitado**: o catálogo versionado é a fonte; a loja do Studio continua apenas estado de trabalho |
| §8.4 — variações substituem só `name`,`title`,`hook`,`cta` | **estendido**: variação por cena e por slot é o conjunto de variáveis declaradas, não um campo por linha de planilha |
| §8.5 — modelo preso ao projeto de origem (`TEMPLATE_PROJECT_MISMATCH`) | **preservado como contrato**: a preset referencia projeto + tenant; reuso entre marcas é escolha de catálogo, não violação de guardrail |
| §8.6 — só `marca-salao` tem `hyperframes` no guardrails | **aberto**: vira pré-condição da Fase J (catálogo multi-tenant), registrado como R-E5 |
| §3.1 — dois significados para "preset" | **separado**: namespace próprio (`presets/` + ids `pc-*`); o enum legado `defaultPreset` do brand-kit **não** é tocado |
| §3.5 — `platform/` não expõe preset nem template | **mantido**: a preset vive em catálogo próprio e se apresenta ao `platform/` só como `VideoRequest` válido |
| §6 — catálogo deve ser módulo de camada baixa | **aplicado**: `preset_catalog`/`preset_instantiate` sem importar `video_studio`, evitando ciclo com a UI |
| §9 — estender, não criar segundo sistema | **regra do desenho**, ver §6 abaixo |

## 5. Decisões técnicas (antes da implementação)

| # | Decisão | Alternativa descartada | Motivo |
|---|---|---|---|
| D-E1 | Variação por **parâmetros resolvidos no render** (`--variables-file`), projeto nativo imutável | Copiar o projeto por campanha e pinar hash novo na allowlist | cada instância geraria hash desconhecido; o operador teria de tocar `guardrails.json`, contra a proibição de hash novo e contra a Fase I |
| D-E2 | Idem, reforçado: **nenhuma** substituição textual de HTML por campanha | sed/regex de `index.html` na instanciação | `verifyNativeProjectUnchanged` (`hf_adapter.mjs:203-214`) encerra com `NATIVE_PROJECT_MUTATED`; quebraria determinismo e proveniência |
| D-E3 | `variables.json` da instância vive **fora** do projeto (staging da tentativa, irmão de `frozen/native-project`) | Escrever `variables.json` dentro do projeto nativo | entra no hash: a única isenção de `listProjectFiles` é `.hyperframes` (`native-project.mjs:50`); usar esse diretório seria acoplar o catálogo a uma pasta privada do motor |
| D-E4 | O catálogo é **artefato rastreado no Git** (`presets/`) | Materializar presets na loja do Studio (`.workspace/studio/templates/`) | `.workspace/` não sincroniza e `capture_work_snapshot` (`studio_templates.py:100-176`) não grava `renderer`/`nativeProject` — a preset perderia portabilidade e a própria composição |
| D-E5 | Identificador de preset comercial em **namespace próprio** | Reaproveitar `defaultPreset` do brand-kit e `SUPPORTED_PRESETS` | o nome já pertence à fábrica legada (`tools/preset_runner.py:63-65`), congelada, sem HyperFrames e anterior ao VIDEO CLEAN; o enum é fechado (`schemas/brand-kit.schema.json:152-155`) e `tools/tests/test_tenant_contracts.py:115-117` exige que valor fora dele **falhe** |
| D-E6 | A preset referencia **perfil + revisão já publicados** no catálogo de saída | A preset trazer geometria/duração próprias | `output-profiles` já tem revisão e o adaptador casa geometria e duração com o perfil (`prepareNativeProject`, `native-project.mjs:236-247`); duplicar criaria segunda fonte de verdade |
| D-E7 | Identidade visual sempre lida do **brand-kit do tenant** | Levar paletas e tipografia dentro da preset | a preset multi-marca deixaria de ser multi-marca e o gate `brand-visual-compliance` perderia o ponto de controle |
| D-E8 | Executar **sem código arbitrário do operador** | Aceitar snippet JS/CSS por campanha | o motor resolve valores declarados; `validateLocalReferences` inspeciona apenas bytes autorados, e qualquer código injetado seria execução não revisada no render |
| D-E9 | Reaproveitar **`studio_templates.py`** como espinha de reuso | Estender `tools/preset_runner.py` | é o único ponto do repositório com ciclo de reuso já resolvido (captura, revisões imutáveis, hashing de mídia, instanciação transacional com rollback — `:100`, `:219`, `:455`, `:481`) |
| D-E10 | Rotas de preset no **mesmo servidor** do Studio | Serviço HTTP paralelo para catálogo | `video_studio.py:4024` é um `ThreadingHTTPServer` único e `platform/` não expõe servidor; segunda porta duplicaria superfície e autenticação |
| D-E11 | Fila, executor, empacotador e validadores permanecem **os existentes** | Nova fila de render / novo sistema de trabalhos persistentes / terceiro manifesto | proibição literal da §9 (E.6); `_stage_frozen_native_project` + `snapshot_sha256` já congelam `renderer.nativeProject` |
| D-E12 | Preview e exportação da instância usam os caminhos do Studio (`--still`, `delivery_package`/`delivery_verify` com `--clean`) | Empacotador específico de preset | §9 pede "não duplicar"; a preset define **quais** perfis exportar, não **como** |

## 6. Não duplicação (confirmação por item da §9)

| Proibição (§9) | Estado nesta proposta | Evidência |
|---|---|---|
| Não acoplar o catálogo à implementação interna do navegador | O catálogo só conhece ids, hashes e nomes de arquivos; a UI consome as rotas do Studio como hoje | `tools/video_studio.py:3627-3854` (`/api/templates*`), build React gerado em runtime (`:677`, `:730-768`) |
| Não criar outra fila de renderização | Instância entra na fila existente | `tools/studio_queue.py:845` (`enqueue_batch`), `:1873` (`run_once`), executor `:1726-1760` |
| Não criar outro sistema de trabalhos persistentes | Persistência continua `works/<workId>/work.json` | `tools/video_studio.py:848-853`, layout `:1655-1658` |
| Não duplicar o sistema de manifestos | Instância escreve `provenance.json` + `delivery-manifest.json` | Fase C matriz #17; `tools/delivery_package.py:390-419` |
| Não criar outro motor | HyperFrames continua o motor, com fallback registrado | `docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md`; `hf_adapter.mjs:485` |
| Não executar código arbitrário do operador | Valores são declarativos, validados por schema + `--strict-variables` | §2 deste documento |

## 7. Limites e riscos transferidos para as próximas fases

1. **R-E1 (Fase H).** Mídia injetada por variável **não** passa por
   `validateLocalReferences`: essa varredura lê os bytes autorados do HTML
   (`native-project.mjs:151-198`), e o `src` resolvido em tempo de render escapa dela. A
   validação de origem de mídia (raízes permitidas, proibição de URL remota) tem de existir no
   instanciador, senão o gate de rede vira o único filtro.
2. **R-E2 (Fases G/J).** `--batch` é mutuamente exclusivo com `--variables`/`--variables-file`
   (`dist/chunk-F6WIA74F.js:368-371`): lote de catálogo significa **um item de fila por
   instância**, não uma chamada com `--batch`.
3. **R-E3 (Fases P).** O runtime `hyperframes` não está instalado na worktree r42
   (`renderers/hyperframes/node_modules` ausente; a prova de flags deste documento foi lida em
   `.workspace/worktrees/r41/.../node_modules/hyperframes`, somente leitura, versão `0.9.103`).
   Fase de render precisa de runtime próprio na estação.
4. **R-E4 (Fases G/J).** Os quatro projetos nativos existentes não declaram variáveis. Cobrá-los
   como preset exige **uma** passada de autoria (declarar `data-composition-variables` +
   bindings), que produz hash novo — hash esse submetido a revisão técnica na Fase I, nunca
   adicionado por conveniência. Campanhas novas podem nascer já declaradas.
5. **R-E5 (Fase J).** Só `marca-salao` tem seção `hyperframes` em `guardrails.json` (5 hashes,
   `nativeProjectScope: internal-draft`); `validateNativeProjectHash` devolve `false` para os
   outros quatro tenants. Catálogo multi-tenant depende de allowlists revisadas por marca.
6. **R-E6 (Fase M).** Leva-se o défaut I-22 (fila presa em `running`, sem watchdog,
   `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md`). A proposta não o agrava nem o
   resolve; resolver é decisão do titular fora da R4.2.
7. **R-E7 (Fase F).** Este documento **não** fixa nomes de campos nem schema: `PresetDefinition`,
   `PresetInstance` e a forma do registro de valores pertencem à Fase F (§10), adaptadas ao
   padrão real do projeto.
8. **R-E8 (Fases K–V).** A sobreposição de duas UIs do Studio (vanilla `app.js` e React) é
   preexistente. A preset entra no caminho que a estação usar; fechar a sobreposição não é
   escopo da R4.2.

## 9. Estado

Fase E concluída como desenho. Nenhum código de produção foi criado ou alterado; nenhum render
executado; nenhum servidor ou Chrome iniciado por esta fase. A Fase F define o contrato formal
do artefato E.1/E.2 sobre este desenho; a Fase G implementa o primeiro preset a partir dele.

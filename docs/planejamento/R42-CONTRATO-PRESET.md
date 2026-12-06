# R4.2 Fase F — contrato do preset comercial

Registro da §10 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
607–718). Produto: **contrato formal versionado** de `PresetDefinition` v1 e
`PresetInstance` v1 — schema declarativo, validador executável, CLI, testes de contrato e
esta documentação de campos. A fase **não** instancia presets no Studio, **não** renderiza e
**não** toca conteúdo publicado; nada foi mergeado.

Base de referência: branch `feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`,
HEAD anterior `a53c3ee` (Fase E). Caminhos relativos a `<RAIZ>`
(`git rev-parse --show-toplevel` da estação). Âncoras `caminho:linha` foram conferidas nesta
revisão. Fonte de arquitetura: `docs/planejamento/R42-ARQUITETURA-PRESETS.md` (Fase E).

## 1. Artefatos da fatia

| Artefato | Papel | Âncora |
|---|---|---|
| `platform/src/preset-contract.ts` | Vocabulário, limites, tipos e códigos do contrato (548 linhas, sem lógica) | `preset-contract.ts:21`–`:548` |
| `platform/src/validate-preset.ts` | Validador puro: `validatePresetDefinition`, `validatePresetInstance`, `reportPresetContract` | `:705`, `:851`, `:1040` |
| `platform/src/validate-preset-cli.ts` | CLI `content:validate-preset` (exit 0/1/2, saída JSON ou texto) | `:57`–`:93` |
| `platform/src/validation-report.ts` | Forma do relatório `PresetValidationReport` (campos fixos, determinístico) | `:204`–`:235` |
| `platform/schemas/preset-definition.schema.json` | Espelho declarativo draft-07 da **forma** da definição | 458 linhas |
| `platform/schemas/preset-instance.schema.json` | Espelho declarativo draft-07 da **forma** da instância | 111 linhas |
| `platform/examples/presets/pc-agenda-por-profissional.json` | Exemplo oficial de definição (v1, 3 perfis verticais) | — |
| `platform/examples/presets/pc-agenda-por-profissional.c001.instance.json` | Exemplo oficial de instância pinada (2 perfis) | — |
| `platform/package.json` | Script `content:validate-preset` | `:33` |
| `platform/tests/preset-validation.test.ts` | 19 testes da camada de dados pura | — |
| `platform/tests/contracts/preset-schema.test.ts` | 11 testes de paridade schema ↔ validador (ajv) | — |
| `platform/tests/preset-cli-process.test.ts` | 10 testes do processo da CLI (exit codes, sanitização) | — |

`preset-contract.ts` declara **69** códigos de falha de definição, **27** de instância e
**4** códigos de camada não provada (`preset-contract.ts:302`, `:374`, `:404`).

### 1.1 Nomes sugeridos pela missão → artefatos da v1

A §10 lista nove nomes "ilustrativos" e manda adaptá-los ao padrão real do projeto (linhas
611–627). A adaptação foi feita assim, e nada foi criado só para batizar:

| Nome da missão | Onde vive na v1 |
|---|---|
| `PresetDefinition` | mesmo nome — o documento de topo (`preset-contract.ts:176`) |
| `PresetVersion` | não virou tipo: é o campo `version` semver (`:31`) e o par `(id, version)` que a instância pinha (§8) |
| `PresetMetadata` | os campos de topo `id`/`version`/`name`/`category`/`description`/`status`; um subobjeto seria uma segunda fonte de verdade para o mesmo dado |
| `PresetParameter` | `PRESET_PARAMETER_FIELDS` (`:213`) |
| `PresetScene` | `PRESET_SCENE_FIELDS` (`:210`) |
| `PresetMediaSlot` | `PRESET_MEDIA_SLOT_FIELDS` (`:244`) |
| `PresetInstance` | mesmo nome — o documento de instância (`:279`) |
| `PresetValidationResult` | `PresetValidationReport` (`validation-report.ts:204`), no formato compartilhado pelas outras fatias do `platform/` |
| `PresetBuildResult` | **não criado**: resultado de build pertence à camada de render (Fases G/H), e a linha 627 da missão pede expressamente para não criar abstrações desnecessárias |

O `renderer` que a missão mostra entre os metadados (linha 642) foi movido para `compatibility`
(§3): ele só faz sentido junto da `revision` e das capacidades que o acompanham.

## 2. `PresetDefinition` v1 — metadados (F.1)

Campos de topo, ordem fixa, `additionalProperties: false` (`preset-contract.ts:176`):

| Campo | Tipo | Obrig. | Regra | Código de recusa |
|---|---|---|---|---|
| `schemaVersion` | inteiro | sim | único valor suportado: `1` | `PRESET_SCHEMA_VERSION_UNSUPPORTED` |
| `id` | string | sim | namespace próprio `pc-` + kebab-case (`preset-contract.ts:28`) | `PRESET_ID_INVALID` |
| `version` | string | sim | semver `MAJOR.MINOR.PATCH` (`preset-contract.ts:31`) | `PRESET_VERSION_INVALID` |
| `name` | string | sim | 2–120 caracteres | `PRESET_NAME_INVALID` |
| `category` | string | sim | kebab-case, 2–60 | `PRESET_CATEGORY_INVALID` |
| `description` | string | sim | 10–600 caracteres | `PRESET_DESCRIPTION_INVALID` |
| `status` | enum | sim | `active` \| `experimental` \| `discontinued` (`preset-contract.ts:41`) | `PRESET_STATUS_INVALID` |
| `compatibility` | objeto | sim | §3 | ver §3 |
| `composition` | objeto | sim | §4 | ver §4 |
| `scenes` | array | sim | 1–12 itens, ordem narrativa | §5 |
| `parameters` | array | sim | 1–60 itens | §6 |
| `mediaSlots` | array | sim | 0–24 itens — **lista vazia é legítima** (preset só de texto) | §7 |

Duas adaptações deliberadas à missão. **(a)** O JSON ilustrativo de F.1 coloca `renderer` no topo
da preset; aqui ele vive em `compatibility.renderer`, porque é fato de motor, não de identidade.
**(b)** Diferentemente da camada de composição da main, que mantém `renderer.adapter` como rótulo
livre e agnóstico justamente para não citar fornecedor
(`platform/schemas/composition.schema.json:83-92`), a preset **é** um artefato preso a um motor: F.2
pede a versão mínima do runtime e as capacidades de que depende, e MKT-VIDEO-003 homologa um só
motor. É por isso que a camada precisa da exceção de pureza registrada em §14 — e só ela.

O namespace `pc-` existe porque outros nomes de preset já estão em uso: `defaultPreset` é enum
fechado do brand-kit (`schemas/brand-kit.schema.json:152`) e o motor legado conhece somente
`saas-demo` e `shorts-completo` (`tools/preset_runner.py:63-65`). Sem prefixo, a camada nova da
R4.2 colidiria com os dois.

## 3. `compatibility` — compatibilidade (F.2)

Campos exatos (`preset-contract.ts:192`); nenhum outro é aceito.

| Requisito da missão | Campo que o expressa | Regra verificada |
|---|---|---|
| Versão mínima do runtime | `minEngineVersion` | semver e **nunca acima do pino do checkout** `0.9.103` (`preset-contract.ts:52`) → `PRESET_ENGINE_VERSION_ABOVE_PIN` |
| Formatos suportados | `outputProfiles[].profileId` | só perfis **existentes, de vídeo e homologados** (`preset-contract.ts:60`) → `PRESET_PROFILE_UNKNOWN`, `PRESET_PROFILE_NOT_VIDEO`, `PRESET_PROFILE_NOT_HOMOLOGATED` |
| Resolução / FPS | não são campos | vêm do catálogo (`findOutputProfile`), que é a única fonte; a preset não redeclara pixels |
| Duração | `duration.minMs`/`maxMs` | janela dentro do piso do contrato **e** abaixo do teto derivado das regras oficiais → `PRESET_DURATION_ABOVE_CEILING` (§9) |
| Capacidades necessárias | `capabilities` | subconjunto não vazio de `native-project-render`, `composition-variables`, `strict-variables`, `variables-file`, `still-preview` (`preset-contract.ts:71`) |
| Dependências | `composition` (§4) | a dependência real da preset é o projeto nativo, não uma lista de pacotes |
| Limitações | estrutura + `status` | expressas pelo que o contrato **recusa** (perfis fora da lista homologada, `color` vedado, `durationMs` só em vídeo) e por `experimental`; **não** existe campo livre de texto de limitação porque seria impossível de verificar |

`renderer` é constante `'hyperframes'` (`preset-contract.ts:45`, decisão MKT-VIDEO-003), com `revision` de cada
perfil conferida **exatamente** contra o catálogo: divergência é erro de pino
(`PRESET_PROFILE_REVISION_INVALID`), não aviso.

Ordem canônica exigida: `outputProfiles` e `capabilities` precisam vir em ordem léxica
(`PRESET_PROFILES_INVALID`, `PRESET_CAPABILITIES_INVALID`). É o que torna a comparação de duas
declarações semanticamente iguais trivialmente auditável.

## 4. `composition` — o projeto nativo (F.2 "dependências")

| Campo | Regra | Código |
|---|---|---|
| `tenant` | kebab-case (`validate-preset.ts:351`) | `PRESET_COMPOSITION_TENANT_INVALID` |
| `project` | caminho relativo, sem barra inicial, sem `..`, segmentos kebab, prefixado por `renderers/hyperframes/compositions/<tenant>/` (`preset-contract.ts:143`, `validate-preset.ts:358`) | `PRESET_COMPOSITION_PROJECT_INVALID`, `PRESET_COMPOSITION_PROJECT_SCOPE_INVALID` |

A allowlist `PRESET_ALLOWLISTED_HYPERFRAMES_TENANTS` (`preset-contract.ts:150`) **não é condição de
recusa**: ela decide quanto ao `tenant` apenas se a pendência da camada de guardrails continua
aberta. Um tenant dentro da lista sai do contrato sem esse aviso; um tenant fora dela — kebab
válido, caminho no escopo certo — **passa** e leva `TENANT_HYPERFRAMES_ALLOWLIST_NOT_CHECKED` em
`unverified` (`validate-preset.ts:813`). Verificado nesta estação com `tenant:
"multitrack-hub"` (aceito, aviso presente) e `tenant: "Marca Salao"` (recusado,
`PRESET_COMPOSITION_TENANT_INVALID`). Quem autoriza um tenant a renderizar continua sendo
`tenants/<tenant>/guardrails.json` e o pipeline, não esta camada (§16).

A definição **nunca contém HTML**: ela referencia o projeto nativo pelo caminho exatamente como
o adaptador recebe em `--native-project`
(`renderers/hyperframes/adapter/hf_adapter.mjs`). A igualdade de hash do projeto é camada não
provada aqui (§8).

## 5. `scenes` — a preset existe no tempo

Item: `id` (kebab), `name` (2–80), `narrativeFunction` (enum de 9: `hook`, `context`,
`problem`, `demonstration`, `explanation`, `proof`, `transition`, `cta`, `closing`),
`durationMs` (inteiro 500–60 000). `preset-contract.ts:210`, `preset-contract.ts:124`.

Regras cruzadas do validador: ids únicos (`PRESET_SCENE_ID_DUPLICATE`) e a **soma das cenas
dentro de `compatibility.duration`** (`validate-preset.ts:761-764` →
`PRESET_TOTAL_DURATION_INVALID`) — a janela declarada e a narrativa têm de bater, o que também
mantém a soma abaixo do teto do catálogo (§9).

## 6. `parameters` — campos configuráveis (F.3)

Campos conhecidos (`preset-contract.ts:213`): `id`, `label`, `type`, `required`, `default`, `maxLength`, `min`,
`max`, `options`, `errorMessage`, `scene`, `showForProfileIds`, `editable`. Obrigatórios
(`preset-contract.ts:230`): `id`, `label`, `type`, `required`, `errorMessage`, `scene`, `editable`.

| Requisito da missão | Campo | Regra verificada |
|---|---|---|
| Tipo | `type` | `string` \| `number` \| `boolean` \| `enum` (`preset-contract.ts:87`); **`color` é vedado na v1** (`preset-contract.ts:91`) — identidade visual vem do brand-kit do tenant |
| Obrigatoriedade | `required` | booleano; valor obrigatório ausente na instância → `PRESET_INSTANCE_REQUIRED_VALUE_MISSING` |
| Comprimento máximo | `maxLength` | 1–500 (`PRESET_LIMITS.maxLength`); só faz sentido em texto |
| Valores padrão | `default` | precisa bater com `type`; e é **obrigatório** quando `editable: false` |
| Restrições | `min`/`max`/`options` | `options` só para `enum` (2–12 itens `{value,label}`, `value` único) |
| Mensagem de erro | `errorMessage` | 8–240 caracteres, sempre presente — é o texto que o formulário mostra |
| Cena associada | `scene` | tem de existir em `scenes` (`PRESET_PARAMETER_SCENE_UNKNOWN`) |
| Regra de exibição | `showForProfileIds` | subconjunto não vazio (≤3) dos perfis declarados, em ordem léxica (`PRESET_PARAMETER_PROFILE_UNKNOWN`) |
| Possibilidade de edição | `editable` | `false` trava o valor no padrão: `required: true` com `editable: false` é contradição → `PRESET_PARAMETER_LOCK_CONFLICT` |

"Evitar valores arbitrários que quebrem a composição" é atacado por três mecanismo
concretos: `scene` obrigatório (todo campo pertence a uma cena real), `showForProfileIds`
restrito aos perfis homologados e `editable: false` para o que não deve variar (assinatura,
selo). Nenhum parâmetro abre texto livre de estilo.

## 7. `mediaSlots` — vagas de mídia (F.4)

Campos conhecidos (`preset-contract.ts:244`): `id`, `scene`, `purpose`, `acceptedTypes`, `recommended`,
`aspectRatio`, `durationMs`, `allowedOrigins`, `crop`, `onMissing`, `required`. Obrigatórios
(`preset-contract.ts:259`): todos menos `durationMs`.

| Requisito da missão | Campo | Regra verificada |
|---|---|---|
| Identificador | `id` | kebab, único na preset (`PRESET_MEDIA_SLOT_ID_DUPLICATE`) |
| Finalidade | `purpose` | 4–160 caracteres |
| Tipos aceitos | `acceptedTypes` | `image` \| `video`, 1–2 itens, únicos e em ordem léxica (`preset-contract.ts:94`) |
| Dimensões recomendadas | `recommended.width`/`height` | inteiros 64–7680 px |
| Proporção | `aspectRatio` | `\d{1,4}:\d{1,4}` **igual à proporção reduzida de `recommended`** → `PRESET_MEDIA_SLOT_ASPECT_RATIO_INVALID` (forma) / `PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH` (descompasso) |
| Duração, quando aplicável | `durationMs.minMs`/`maxMs` | **só pode existir em slot de vídeo** (`PRESET_MEDIA_SLOT_DURATION_NOT_APPLICABLE`); faixa 500–60 000 ms de piso e ≤900 000 ms de teto (`PRESET_MEDIA_SLOT_DURATION_INVALID`) |
| Requisitos de proveniência | `allowedOrigins` | 1–12 identificadores kebab, únicos, em ordem léxica (`PRESET_MEDIA_SLOT_ORIGINS_INVALID`). Rótulo **aberto** por desenho: a instância nunca expressa URL, só o `origin` declarado pelo cadastro |
| Estratégia de recorte | `crop` | `source-framing` \| `authored` (`preset-contract.ts:112`) |
| Comportamento na ausência | `onMissing` | `block` \| `authored-fallback` (`preset-contract.ts:120`) |
| Obrigatoriedade | `required` | `true` exige `onMissing: 'block'` — slot obrigatório não pode cair em fallback (`PRESET_MEDIA_SLOT_REQUIRED_CONFLICT`) |

"Não aceitar silenciosamente mídias incompatíveis" fica na instância (§10): tipo, extensão,
slot inexistente, mídia duplicada e origem fora da allowlist recusam com código próprio, e o
caminho é validado como caminho relativo de staging sem traversal.

## 8. `PresetInstance` v1 — a campanha pinada (F.5)

Campos de topo (`preset-contract.ts:279`): `schemaVersion`, `id`, `campaignId`, `presetId`, `presetVersion`,
`tenant`, `profileIds`, `values`, `media`.

| Regra | Código |
|---|---|
| `presetId`/`presetVersion`/`tenant` idênticos aos da definição (`validate-preset.ts:868-876`) | `PRESET_INSTANCE_PRESET_ID_INVALID`, `PRESET_INSTANCE_VERSION_MISMATCH`, `PRESET_INSTANCE_TENANT_MISMATCH` |
| `profileIds` ⊆ perfis da definição, ≤3, ordem léxica | `PRESET_INSTANCE_PROFILES_INVALID`, `PRESET_INSTANCE_PROFILE_NOT_DECLARED` |
| `values` só para ids declarados, tipo coerente, texto sem bordas e dentro de `maxLength`, número finito na faixa, enum ∈ `options` | `PRESET_INSTANCE_VALUE_UNKNOWN_PARAMETER`, `PRESET_INSTANCE_VALUE_TYPE_MISMATCH`, `PRESET_INSTANCE_VALUE_TOO_LONG`, `PRESET_INSTANCE_VALUE_OUT_OF_RANGE`, `PRESET_INSTANCE_VALUE_NOT_IN_OPTIONS` |
| parâmetro travado aceita **somente** o `default` | `PRESET_INSTANCE_LOCKED_PARAMETER_OVERRIDDEN` |
| `media`: uma entrada por slot, tipo ∈ `acceptedTypes`, extensão coerente com o tipo, caminho relativo de staging sem traversal, origem kebab ∈ `allowedOrigins` | `PRESET_INSTANCE_MEDIA_SLOT_UNKNOWN`, `PRESET_INSTANCE_MEDIA_SLOT_DUPLICATE`, `PRESET_INSTANCE_MEDIA_TYPE_NOT_ACCEPTED`, `PRESET_INSTANCE_MEDIA_EXTENSION_MISMATCH`, `PRESET_INSTANCE_MEDIA_PATH_INVALID`, `PRESET_INSTANCE_MEDIA_ORIGIN_INVALID`, `PRESET_INSTANCE_MEDIA_ORIGIN_NOT_ALLOWED` |
| slot obrigatório sem mídia | `PRESET_INSTANCE_MEDIA_SLOT_MISSING` (slot opcional sai em `fallbackSlotIds`) |

Versionamento (F.5): a versão é obrigatória na definição, a instância **pinha** `presetId` +
`presetVersion` e o validador recusa qualquer divergência. `status: 'discontinued'` não entra em
trabalho novo — e continua legítima para campanhas antigas, porque a instância antiga aponta para
a versão antiga. Uma preset pode ter N versões e cada campanha fica presa a uma. O `id` da
instância e o `campaignId` são kebab e nunca se reusam entre campanhas.

## 9. O teto de duração não é constante

`durationCeilingOf` (`validate-preset.ts:203`) deriva o teto das **regras oficiais** dos perfis
declarados, lendo o catálogo (`platform/src/output-profiles/*`), e o relatório ecoa as regras que
o produziram (`durationCeilingRuleIds`):

| Perfis declarados | Teto | Regras |
|---|---|---|
| `facebook-reels-video` + `instagram-reels-video` | 90 000 ms | R-FB-06 (90 s) ∧ R-IG-09 (900 s) |
| `youtube-shorts` sozinho | 180 000 ms | R-YT-01 (180 s) |
| os três homologados | 90 000 ms | interseção |

O teto **combinado** é o mínimo entre os perfis: a mesma preset não pode prometer 120 s a um
perfil de 90 s. Por isso `maxMs` acima do teto é recusa, não aviso. A v1 declara somente os
formatos 9:16 vertical homologados (1080×1920, 30 fps); feed quadrado, horizontal e Stories são
recusados com `PRESET_PROFILE_NOT_VIDEO` / `PRESET_PROFILE_NOT_HOMOLOGATED`, e `color` como tipo
de parâmetro é recusado em ambas as camadas.

## 10. Fronteira schema ↔ validador

O espelho draft-07 cobre **forma** (campos exatos, tipos, padrões, enums, limites); o core
TypeScript cobre **conformidade** — o que depende do catálogo, do pino do runtime, de aritmética
de duração, de unicidade/ordem entre ids, de referência cruzada ou da definição pinada.

A separação é provada por teste, não afirmada: os grupos estruturais de
`tests/contracts/preset-schema.test.ts` exigem veredito igual dos dois motores (~40 casos
negativos) e os grupos de **fronteira** registram 26 casos de definição e 11 de instância em que
**o schema aceita e o core recusa**, com o código esperado. Exemplos dessa faixa: `maxMs` acima do
teto, `aspectRatio` que não é a proporção reduzida, `required: true` com `onMissing:
'authored-fallback'`, parâmetro travado com valor alterado.

## 11. Camadas que ficam sem prova (honestidade do veredito)

`reportPresetContract` emite avisos e o campo `unverified` (ordem léxica) para o que a Fase F
**não** pode afirmar sozinha (`preset-contract.ts:404`):

| Código | O que falta | Dono |
|---|---|---|
| `MEDIA_FILE_NOT_CHECKED` | o arquivo de mídia não foi aberto: resolução, duração real, presença em staging | Fase G/H (preparo de mídia) |
| `VARIABLES_NOT_DECLARED_IN_COMPOSITION` | se os ids de parâmetro existem no HTML da composição | Fase G (instância real) |
| `NATIVE_PROJECT_HASH_NOT_CHECKED` | o hash do projeto nativo referenciado | pipeline de render |
| `TENANT_HYPERFRAMES_ALLOWLIST_NOT_CHECKED` | a seção `hyperframes` em `tenants/<tenant>/guardrails.json` — só aparece para tenant **fora** da allowlist do contrato (§4) | guardrails do tenant |

Soma-se a isso `PRESET_PENDING_SOURCE_RULE` (aviso por pendência nominal de fonte que alcança os
perfis — hoje `P-FB-03` no Facebook e `P-YT-03` no Shorts) e
`PRESET_INSTANCE_NOT_CHECKED`, quando a definição falha e `--instance` foi informado. Um veredito
`valid: true` **nunca** significa "renderiza": significa "o documento respeita o contrato e as
camadas não provadas estão declaradas".

## 12. CLI

```
npm run content:validate-preset -- --preset <caminho> [--instance <caminho>] [--json]
```

Definição em `platform/package.json:33`; implementação em `src/validate-preset-cli.ts`, que usa
exclusivamente o helper compartilhado `src/cli-input.ts` (flags, leitura de JSON, exit codes,
formatação de diagnóstico) — não reimplementa parsing, não acessa rede, não abre mídia, não
grava nada e não lê `.env`.

| Exit | Significado |
|---|---|
| 0 | definição aceita (e instância aceita contra ela, quando informada) |
| 1 | JSON legível com contrato inválido — relatório emitido com códigos estáveis |
| 2 | erro de uso, arquivo ausente ou JSON malformado — nada vai para `stdout` |

O relatório (`validation-report.ts:204`) tem 18 campos fixos e é determinístico: sem timestamp,
sem identificador aleatório e sem caminho absoluto — o caminho do arquivo de entrada nunca entra
no diagnóstico, que só ecoa ids e códigos. `tests/preset-cli-process.test.ts` cobre os três exit
codes, a paridade exata com `reportPresetContract`, o modo texto, a ausência de stack trace e o
fato de a CLI não criar nem mutar arquivo algum.

## 13. Exemplo oficial

`platform/examples/presets/pc-agenda-por-profissional.json`: 4 cenas somando 45 000 ms
(6 000 + 15 000 + 12 000 + 12 000), dentro da janela declarada de 40 000–50 000 ms e abaixo do
teto de 90 000 ms que sai das regras do catálogo para os perfis declarados. 6 parâmetros
(`titulo-abertura`, `servico` enum, `captura-legivel`, `numero-estilos`, `assinatura` travada,
`chamada-final`), 2 slots (`captura-agenda` vídeo 16:9 obrigatório com `block`; `selo-tenant`
imagem 1:1 opcional com `authored-fallback`). A instância
`pc-agenda-por-profissional-c001` pinha a versão 1.0.0, usa 2 dos 3 perfis, declara **5** chaves em
`values` e vincula 1 mídia, deixando `selo-tenant` em `fallbackSlotIds`. O relatório mostra
`valueCount: 6`: o validador injeta o padrão do parâmetro travado (`assinatura`) no conjunto
resolvido (`validate-preset.ts:947`), então o número é o conjunto efetivo, não a contagem de chaves
do arquivo. Os dois arquivos passam nas duas camadas (espelho ajv e core) — é o que
`tests/contracts/preset-schema.test.ts` e `tests/preset-cli-process.test.ts` conferem.

O slot de vídeo do exemplo é 16:9 porque a **fonte** (a captura de tela do sistema) é 16:9 e o
recorte é `source-framing`; o que sai em 9:16 é decidido pelo perfil de saída, não pela preset.

## 14. Guardrails de pureza: a exceção registrada

O repositório mantém três varreduras que proíbem `src/` e `schemas/` de citarem projetos e
ferramentas (`tests/beat-plan-validation.test.ts:1078`,
`tests/composition-validation.test.ts:596`, `tests/project-validation.test.ts:327`). A Fase F
precisa citar **duas** coisas: o nome do motor homologado (é isso que F.2 pede) e o identificador
do tenant dono do projeto nativo (é isso que a allowlist de `composition.tenant` é).

Decisão: **liberação por arquivo E por agulha**, seguindo o mecanismo que a própria camada
multi-tenant já usa (`tenantAwareBasenames` + `tenantIdentifierNeedles`). Somente os cinco
arquivos da camada de presets deixam de ser cobrados por `hyperframes` e `marca-salao`; nenhuma
ferramenta (`ffmpeg`, `elevenlabs`, `capcut`, `google flow`, `adobe`), nenhum `ns-001`, nenhum
domínio e nenhum outro tenant saem da lista estrita, em arquivo nenhum. O inventário fechado
(`tests/beat-plan-validation.test.ts:1188`) continua exigindo que a camada seja exatamente esses
cinco arquivos, o que impede a exceção de crescer por acréscimo silencioso de arquivo.

Controle compensatório em `tests/contracts/preset-schema.test.ts` (último teste): varre os cinco
arquivos e afirma que (a) nenhum cita ferramenta de fornecedor, `ns-001`, `salao02`, `multitrack`
ou `marcasalao.com.br`, e (b) a citação de `marca-salao` existe **somente** em
`src/preset-contract.ts` — as schemas continuam agnósticas de tenant, e a allowlist tem casa
única. A exceção documenta um acoplamento que a missão exige; não remove nenhuma verificação.

## 15. Verificação executada

| Comando | Resultado |
|---|---|
| `npm run build` (em `platform/`) | 0 erros |
| `npx tsc -p tsconfig.json --noEmit` | 0 erros |
| `npm run test:contracts` | **335/335** (334 anteriores + o teste de fronteira de pureza) |
| `node --test "dist/tests/**/*.test.js"` | **1050 passando, 0 falhas, 7 pulados** |
| `tests/preset-validation.test.ts` | 19/19 |
| `tests/contracts/preset-schema.test.ts` | 11/11 |
| `tests/preset-cli-process.test.ts` | 10/10 |
| `node dist/src/validate-preset-cli.js --preset examples/presets/pc-agenda-por-profissional.json --instance examples/presets/pc-agenda-por-profissional.c001.instance.json --json` | exit `0`, 18 chaves, `durationCeilingMs: 90000` (R-FB-06), `fallbackSlotIds: ["selo-tenant"]` |
| mesma CLI com `tenant: "multitrack-hub"` | exit `0` com `TENANT_HYPERFRAMES_ALLOWLIST_NOT_CHECKED` em `unverified` (§4) |

Nenhum render foi executado nesta fase (a Fase F não produz vídeo), portanto a política VIDEO
CLEAN não foi exercida — nada de áudio foi gerado.

## 16. O que a Fase F não decide

- Nome final do catálogo/registro de presets (E.4) e a UI do Studio (E.5): ficam nas fases
  seguintes; aqui só existe o contrato de dados.
- `origin` como vocabulário fechado: a v1 trata proveniência como rótulo kebab informado pelo
  cadastro, porque o `origin` do VideoRequest é hoje só texto não vazio
  (`platform/src/validate-video-request.ts:78`) e as procedências reais variam por campanha
  (`screen-capture`, `tenant-asset-library`, arquivo local). A preset já é **mais estrita** que o
  cadastro: o rótulo tem de ser kebab e tem de estar em `allowedOrigins` do slot. Fechar o
  vocabulário global é decisão de fase de mídia, não desta.
- Formato não vertical (feed quadrado, horizontal, Stories): **fora da v1** por
  não homologado; reabrir exige validar o perfil no catálogo, não editar o contrato.
- Instanciador (E.3): o contrato já fixa o que ele recebe (definição pinada) e o que devolve
  (`PresetInstance` válida), mas nenhuma função de instanciação foi escrita.
- Quais tenants podem renderizar: a camada de presets referencia um tenant kebab num caminho do
  escopo nativo e registra a pendência quando ele não está na sua allowlist (§4). A autorização
  efetiva mora em `tenants/<tenant>/guardrails.json` e no pipeline.

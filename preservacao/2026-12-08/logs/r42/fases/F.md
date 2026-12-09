# Fase F — contrato e schema do preset (R4.2)

- **Item:** T-046 · **§** 10 da missão (linhas 607–716 do arquivo da fonte) · **Complexidade:** high · **Depende:** T-045 (E)
- **Execução:** sessão `d992eb3f-c9d9-4251-ba9a-bfb55b68ecf6` · `runId`
  `b96660a4-c896-4597-b986-96dba6bbc27b` · `attemptId` `06f60b6f-940e-43cc-a0c6-801ffd632f32`
  · iniciado em 2026-12-06T21:10:36Z
- **`<RAIZ>`:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (host `Escritorio`)
- **Worktree:** `.workspace/worktrees/r42`, branch `feat/r42-presets-comerciais`, HEAD inicial `a53c3ee`
- **Versão canônica versionada:** `docs/planejamento/R42-CONTRATO-PRESET.md` (352 linhas, 16 seções + §1.1)
- **Commits desta fase:** `e7c2fe5` (contrato, validador, CLI, schemas, exemplos, testes, docs),
  `1e052f5` (âncoras), `fdf0388` (semântica real da allowlist de tenant e `valueCount`),
  `28563c1` (tradução dos nomes sugeridos pela missão) — ponta da branch `28563c10488af18e25dfd2035add914af2e75eaf`

Natureza: **implementação da camada de dados** na fatia interna do `platform/`. Nenhum render,
servidor, Chrome, API paga ou instalação global foi usado. Fonte da missão conferida nesta estação:
SHA-256 de `.workspace/tmp/r42/missao-r42-original.txt` =
`0568c963e80d54547cf920bafce1f04a28ac9978575697bda990e342ee4c5376`.

## Critério do item e como foi cumprido

| Exigência | Artefato | Prova |
|---|---|---|
| Schema versionado no repositório | `platform/schemas/preset-definition.schema.json` (458 linhas), `platform/schemas/preset-instance.schema.json` (111 linhas) | entram no inventário fechado de `schemas/` (`tests/beat-plan-validation.test.ts:1188`) |
| Validador executável | `platform/src/validate-preset.ts` (1 126 linhas) + CLI `content:validate-preset` (`platform/package.json:33`) | exit 0/1/2 cobertos por `tests/preset-cli-process.test.ts` (10/10) |
| Testes de contrato passando | `npm run test:contracts` | **335/335** no HEAD final `fdf0388` |
| Documentação de campos | `docs/planejamento/R42-CONTRATO-PRESET.md` §2–§8 | 54 âncoras `caminho:linha` verificadas por script: 0 ausente, 0 vazia, 0 fora do intervalo |
| `commit feat(presets)` na branch da missão | `e7c2fe5` | push normal `a53c3ee..28563c1`, sem force, sem PR, sem merge |

Suíte completa com o código de `1e052f5`: **1 050 passando, 0 falhas, 7 pulados** (`npm test`, 13,7 s
de testes).
`npx tsc -p tsconfig.json --noEmit`: 0 erros. Suítes da fatia: `preset-validation` 19/19,
`contracts/preset-schema` 11/11, `preset-cli-process` 10/10.

## F.1 — Metadados

`PresetDefinition` tem 12 campos de topo em ordem fixa, `additionalProperties: false`
(`preset-contract.ts:176`). O JSON ilustrativo da missão (§10, linhas 635–645) foi **confrontado**
com os contratos existentes antes de virar schema, como a própria missão exige na linha 649:

- `id` ganhou namespace próprio `pc-` (`preset-contract.ts:28`), porque `tools/preset_runner.py:63-65`
  já usa nomes soltos (`saas-demo`, `shorts-completo`) e `schemas/brand-kit.schema.json:152` tem o
  enum legado `defaultPreset`. Nada dos dois foi renomeado nem removido.
- `renderer` não ficou em metadados: é requisito de compatibilidade (`preset-contract.ts:192`), onde
  a constante `'hyperframes'` (`:45`) e a `revision` por perfil são verificadas juntas.
- `version` é semver estrito (`preset-contract.ts:31`); `status` é enum de três valores
  (`:41`) — exatamente os três que a missão lista em F.5, nenhum a mais.

## F.2 — Compatibilidade

Campos exatos em `preset-contract.ts:192`. Cada requisito de F.2 (linhas 653–662) tem um campo, uma
regra e um código:

| Requisito | Implementação |
|---|---|
| versão mínima do runtime | `minEngineVersion` semver e **nunca acima do pino do checkout** `0.9.103` (`:52`) → `PRESET_ENGINE_VERSION_ABOVE_PIN` |
| formatos suportados | `outputProfiles[].profileId` precisa existir, ser de vídeo e estar homologado (`:60`) → `PRESET_PROFILE_UNKNOWN` / `PRESET_PROFILE_NOT_VIDEO` / `PRESET_PROFILE_NOT_HOMOLOGATED` |
| resolução e FPS | **derivados do catálogo de saída**, nunca repetidos no preset (`findOutputProfile`) |
| duração | janela declarada `duration.minMs`/`maxMs`, confrontada com o teto derivado das regras oficiais (§9 do doc) |
| capacidades | subconjunto não vazio de 5 capacidades reais (`:71`) |
| dependências | `composition` (projeto nativo) + `renderer` |
| limitações | `revision` por perfil + `pendingRuleIds` do relatório |

A v1 declara **somente 9:16 vertical** (`instagram-reels-video` rev 2, `facebook-reels-video` rev 2,
`youtube-shorts` rev 3, todos 1080×1920@30). Feed quadrado, horizontal e Stories são recusados — a
missão pede exatamente isso nas linhas 664–666, e o teste de contrato garante que a lista homologada
é essa e não cresce por conveniência.

## F.3 — Campos configuráveis

Os nove itens de F.3 (linhas 670–680) viraram os 13 campos conhecidos de `preset-contract.ts:213`,
com 7 obrigatórios (`:230`). Dois pontos que a missão só insinua:

- **`color` é vedado** na v1 (`:87`/`:91`): identidade visual vem do `brand-kit.json` do tenant, e um
  parâmetro de cor seria o caminho para uma preset sobrescrever a marca.
- "evitar valores arbitrários que quebrem a composição" (linha 682) é atacado por três mecanismos:
  `scene` obrigatório, `showForProfileIds` restrito aos perfis declarados, e `editable: false`
  travando o que não deve variar — com a contradição `required: true` + `editable: false` recusada
  (`PRESET_PARAMETER_LOCK_CONFLICT`).

## F.4 — Slots de mídia

Onze campos por slot (`preset-contract.ts:244`), 10 obrigatórios (`:259`; `durationMs` só existe em
slot de vídeo → `PRESET_MEDIA_SLOT_DURATION_NOT_APPLICABLE`). "Não aceitar silenciosamente mídias
incompatíveis" (linha 699) virou um conjunto de recusas na instância: `acceptedTypes` × extensão ×
tipo (`PRESET_INSTANCE_MEDIA_TYPE_NOT_ACCEPTED`, `PRESET_INSTANCE_MEDIA_EXTENSION_MISMATCH`),
procedência fora de `allowedOrigins` (`PRESET_INSTANCE_MEDIA_ORIGIN_NOT_ALLOWED`), slot obrigatório
sem mídia (`PRESET_INSTANCE_MEDIA_SLOT_MISSING`) e `aspectRatio` que não é a proporção reduzida de
`recommended` (`PRESET_MEDIA_SLOT_ASPECT_RATIO_MISMATCH`).

`required: true` força `onMissing: 'block'`: slot obrigatório não cai em fallback autoral
(`PRESET_MEDIA_SLOT_REQUIRED_CONFLICT`).

A instância usa `slotId` e **não** replica o vocabulário de mídia do VideoRequest
(`video-request-contract.ts:49` exige `id/path/type/origin/license`): o preset declara a vaga, a
licença pertence ao registro de mídia da campanha, não ao contrato reutilizável.

## F.5 — Versionamento

- Versão explícita e semver na definição; `schemaVersion = 1` separado da versão do conteúdo.
- `PresetInstance` pinha `presetId` + `presetVersion` **e** repete o `tenant` da definição; qualquer
  divergência é recusada (`validate-preset.ts:868`–`876` → `PRESET_INSTANCE_PRESET_ID_INVALID`,
  `PRESET_INSTANCE_VERSION_MISMATCH`, `PRESET_INSTANCE_TENANT_MISMATCH`). A instância nunca herda:
  ela **confere**. Atualizar uma preset é publicar outra versão; campanhas antigas continuam
  apontando para a versão antiga porque a chave é o par (id, versão).
- Estados: `active`, `experimental`, `discontinued` — só os três pedidos, sem estado "necessário"
  inventado (linha 715).

## O que a Fase F **não** afirma

O relatório (`validation-report.ts:204`–`235`, 18 campos fixos) separa erro de aviso e lista em
`unverified` o que esta camada não pode provar: hash do projeto nativo, variáveis declaradas no HTML,
arquivo de mídia, allowlist de guardrails do tenant. `valid: true` significa "respeita o contrato",
nunca "renderiza". Exemplo oficial: exit 0 com `durationCeilingMs: 90000` vindo de **R-FB-06** e
`pendingRuleIds: [P-FB-03, P-YT-03]`.

## Guardrails: a única exceção pedida, e ela é estreita

A camada precisa citar o motor homologado (exigência F.2) e o dono do projeto nativo. As três
varreduras de pureza (`tests/beat-plan-validation.test.ts:1078`,
`tests/composition-validation.test.ts:596`, `tests/project-validation.test.ts:327`) proíbem isso em
`src/` e `schemas/`. A liberação usou o mecanismo que a própria camada multi-tenant já tem
(`tenantAwareBasenames` × `tenantIdentifierNeedles`): **por arquivo E por agulha** — só `hyperframes`
e só `marca-salao`, só nos 5 arquivos da camada, que continuam pinados pelo inventário fechado.
Nenhuma ferramenta foi liberada, nenhum threshold ou teste foi enfraquecido. O controle compensatório
(`tests/contracts/preset-schema.test.ts`, último teste) afirma que `marca-salao` aparece em **um**
arquivo só e que as schemas seguem agnósticas.

## Correções encontradas ao verificar o próprio texto

Três afirmações do documento não batiam com o código e foram corrigidas **antes** de fechar a fase:

1. `composition.tenant` **não** é recusado por estar fora de `PRESET_ALLOWLISTED_HYPERFRAMES_TENANTS`.
   O validador exige kebab-case (`validate-preset.ts:351`) e escopo do caminho (`:358`); a allowlist
   só decide se `TENANT_HYPERFRAMES_ALLOWLIST_NOT_CHECKED` continua em `unverified` (`:813`).
   Comprovado pela CLI com `tenant: "multitrack-hub"` → exit 0, aviso presente, e com
   `tenant: "Marca Salao"` → `PRESET_COMPOSITION_TENANT_INVALID`. Quem autoriza um tenant a
   renderizar é `tenants/<tenant>/guardrails.json` e o pipeline, não esta camada.
2. `valueCount` é o conjunto **resolvido**, não as chaves do arquivo: o exemplo declara 5 e o
   relatório mostra 6 porque o padrão do parâmetro travado é injetado (`validate-preset.ts:947`).
3. Contagens de vocabulário e âncoras deslocadas: **69** códigos de definição, **27** de instância,
   **4** de camada não provada (`preset-contract.ts:302`/`:374`/`:404`), recountados por parser de
   linhas — o arquivo não usa `;`, e um corte por `;` misturava as uniões vizinhas.

## Bloqueios e riscos transferidos

Nenhum bloqueio impeditivo. Riscos registrados para as próximas fases:

- R-F1: a allowlist de tenants da preset é nominal; a prova real está em `guardrails.json`
  (Fase G/H, junto do preparo de mídia).
- R-F2: nenhuma preset de produção foi criada — o exemplo `pc-agenda-por-profissional.json` é
  artefato de contrato, **não** campanha aprovada; aprovação visual, editorial e comercial do
  titular não foi pedida nem presumida.
- R-F3: o espelho draft-07 cobre forma; 26 casos de definição e 11 de instância ficam onde só o
  core recusa (§10 do doc). Quem precisar de validação fora do `platform/` tem de chamar o core.
- R-F4: a exceção de pureza é a primeira liberação conhecida dessas três varreduras para arquivos de
  contrato; cresce apenas com arquivo novo no inventário fechado, o que é detectável em revisão.

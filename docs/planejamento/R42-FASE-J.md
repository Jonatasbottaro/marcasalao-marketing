# R4.2 Fase J — catálogo de presets

> **Conferência AUD-01.1 (22/12/2026):** os artefatos desta fase (por exemplo,
> `platform/src/preset-catalog.ts`) estão presentes na `main` (os commits `30ae7f1f` e
> `dd8197d7` são ancestrais de `origin/main`), mas a branch
> `feat/r42-presets-comerciais` não foi integrada como um todo. As menções "sem PR e sem
> merge" valem para a data de escrita; este documento é registro de fase, não estado vigente
> nem autorização. Aderência integral ao código atual e a decisão comercial sobre presets
> seguem pendentes (P-09/P-10). Estado vigente:
> [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); missões:
> [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md).

Registro da §14 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
1038–1080: catálogo com nove aspectos, localização pela convenção arquitetural, proibição de
múltiplas fontes de verdade, e §14.1 com a expansão futura vedada como vitrine). Base: branch
`feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`, HEAD inicial `070e478`
(ponta da Fase I). `<RAIZ>` é o `git rev-parse --show-toplevel` da estação; os caminhos abaixo
são relativos a ela. Estado: **catálogo implementado como módulo de camada baixa mais CLI
`content:presets`**, listando a única preset com definição versionada no repositório, sem
integration com o Video Studio (Fase K), sem render, sem PR e sem merge.

## 1. A pergunta que a §14 abriu

"Implementar **ou estender** um catálogo" pressupunha um catálogo de presets. Não existia: o
repositório tinha um catálogo de **perfis de saída** (`platform/src/output-profiles/catalog.ts`,
R001-04) e três camadas de presets sem superfície de listagem — contrato (Fase F),
parametrização (Fase H) e integridade (Fase I). A decisão da fase não foi "escrever um índice",
e sim **de onde o catálogo lê**, porque qualquer lista própria de presets seria uma segunda
fonte de verdade, expressamente proibida pela §14.

| O que já existia | O que resolvia | O que faltava para a §14 |
|---|---|---|
| `platform/src/preset-contract.ts` + `validate-preset.ts` | a forma de uma `PresetDefinition` v1 | nada: o catálogo reusa o validador |
| `platform/src/output-profiles/catalog.ts` | geometria, revisão, pendências e estado de exportação de cada formato | projetar os perfis pinados pela definição como "formatos aceitos" |
| `platform/src/preset-integrity.ts` + `platform/registry/preset-templates.json` | identidade por template (`contentSha256`/`rawSha256`) e política do tenant | expor registro, autorização e evidência por preset |
| `platform/examples/presets/*.json` | material de teste das fases F/G/H | não é vitrine: inclui fixture de contrato |
| `tools/video_studio.py` | fila, templates e composições do Studio | nada — a §14 não pede integração nesta fase (é a Fase K) |

## 2. Onde o catálogo lê (decisão de localização)

A Fase E já tinha decidido isso: **E.4** define o catálogo como "projeção de `presets/` na
árvore" (`docs/planejamento/R42-ARQUITETURA-PRESETS.md:98`) e **D-E4** escolhe o artefato
rastreado no Git em vez da materialização na loja do Studio, porque `.workspace/` não sincroniza
e o snapshot de templates não grava `renderer`/`nativeProject`
(`docs/planejamento/R42-ARQUITETURA-PRESETS.md:139`). A Fase J executa essa decisão e nada mais.

**Convenção adotada:** `presets/<pc-id>/<MAJOR.MINOR.PATCH>.json` — um arquivo por par
(id, versão), com o padrão validado por `PRESET_CATALOG_PATH_PATTERN`. O caminho não é um
metadado: é parte da identidade, e o catálogo recusa arquivo cujo caminho contradiz o que a
definição declara (`PRESET_CATALOG_IDENTITY_MISMATCH`).

Três alternativas foram examinadas e descartadas:

| Alternativa | Por que ficou de fora |
|---|---|
| Escanear `platform/examples/presets/` | o diretório contém `pc-agenda-por-profissional.json`, fixture do contrato da Fase F (status `active`, projeto `ns001-hf-v11`). Listá-la apresentaria como catálogo comercial um material de teste, e a §14.1 veta exatamente isso ("apenas presets reais e utilizáveis") |
| Manter um índice `platform/registry/preset-catalog.json` com nome, categoria e formatos | segunda fonte de verdade: cada campo já vive na definição, e o índice inevitavelmente divergiria dela |
| Materializar presets na loja do Studio (`.workspace/studio/templates/`) | contraria D-E4: estado de estação, não sincroniza, e perderia a composição de origem |

**Deslocamento executado:** `git mv platform/examples/presets/pc-saas-product-showcase.json`
→ `presets/pc-saas-product-showcase/1.0.0.json`, com conteúdo byte a byte idêntico (renomeio
puro, zero linhas alteradas). A instância de exemplo
(`platform/examples/presets/pc-saas-product-showcase.c001.instance.json`) ficou onde estava: é
material de demonstração de contrato, não preset instalada. Os registros das Fases G, H e I
continuam citando o caminho da época — são registros históricos; o que vale hoje está no
`MAPA-DOCUMENTAL.md` e neste documento.

## 3. Os nove aspectos da §14 e de onde cada um sai

| Aspecto (§14) | Campo no catálogo | Fonte |
|---|---|---|
| Quais presets existem | `entries[].presetId`, `summary.installedDefinitions`, `summary.distinctPresetIds` | varredura de `presets/` |
| Qual versão está disponível | `entries[].version`, `entries[].latest` | nome do arquivo + `definition.version`; `latest` é a maior por semver, não um apelido |
| Qual categoria | `entries[].category`, `name`, `description`, `status` | definição (`PresetDefinition`) |
| Quais formatos são aceitos | `entries[].formats[]` (`profileId`, `revision`, geometria, `exportState`, `pendingRuleIds`) | `compatibility.outputProfiles` + `platform/src/output-profiles/catalog.ts` |
| Quais campos podem ser configurados | `entries[].fields[]` (tipo, obrigatório, editável, cena, default, limites) | `definition.parameters` |
| Quais mídias são necessárias | `entries[].media[]` (slot, cena, tipos, proporção, origens, `crop`, `onMissing`, obrigatoriedade) | `definition.mediaSlots` |
| Qual motor será utilizado | `entries[].engine` (renderer, `minEngineVersion`, pino, versão do registro, capacidades) | `definition.compatibility` + `PRESET_PINNED_ENGINE_VERSION` + registro da Fase I |
| Quais limitações existem | `entries[].limitations[]` com códigos de uma lista fechada | derivadas do que foi lido (nunca digitadas à mão) |
| Qual preview está disponível | `entries[].preview` | `capabilities` da definição + sondagem de árvore por caminho relativo |

Ordem determinística: preset por id e, dentro do id, versão ascendente. Nada no catálogo escreve,
acessa rede, abre mídia, renderiza ou lê `.env`; os caminhos exibidos são sempre relativos à raiz.

## 4. Fronteiras: falha, aviso e limitação

A distinção é a mesma das fases F e I: **falha** interrompe a listagem (o catálogo não pode
mostrar metade da verdade), **aviso** convive com a listagem e precisa aparecer na saída, e
**limitação** é propriedade da preset, derivada de um valor lido.

| Falha | Quando | Consequência |
|---|---|---|
| `PRESET_CATALOG_INPUT_INVALID` | entrada sem lista de arquivos ou caminho vazio | recusa (CLI: exit 2) |
| `PRESET_CATALOG_DIRECTORY_MISSING` | `presets/` ausente no checkout | recusa (CLI: exit 2 — erro de ambiente) |
| `PRESET_CATALOG_PATH_UNSAFE` | caminho absoluto, traversal, backslash, `presets/<id>/<x>` fora do padrão | recusa (exit 1) |
| `PRESET_CATALOG_FILE_UNREADABLE` | arquivo de definição ou registro ilegível/JSON inválido | recusa (CLI: exit 2) |
| `PRESET_CATALOG_IDENTITY_MISMATCH` | caminho anuncia um par e a definição declara outro | recusa (exit 1) |
| `PRESET_CATALOG_VERSION_DUPLICATE` | o mesmo `id@versão` em dois arquivos | recusa (exit 1) |
| `PRESET_CATALOG_DEFINITION_INVALID` | definição rejeitada pelo contrato da Fase F | recusa (exit 1) |
| `PRESET_CATALOG_REGISTRY_INVALID` | registro da Fase I malformado | recusa (exit 1) |
| `PRESET_CATALOG_REGISTRY_MISMATCH` | registro aponta projeto ou tenant diferente da definição | recusa (exit 1) |

| Aviso | Quando |
|---|---|
| `PRESET_CATALOG_UNRECOGNIZED_FILE` | arquivo dentro de `presets/` que não é definição versionada — listado, não silencioso |
| `PRESET_CATALOG_DEFINITION_WITHOUT_REGISTRY` | definição instalada sem entrada no registro de integridade: identidade do projeto nativo não provada |
| `PRESET_CATALOG_REGISTRY_WITHOUT_DEFINITION` | entrada registrada na Fase I sem arquivo em `presets/`: nada é listado no lugar dela |

Códigos de limitação (lista fechada, para a Fase K rotular sem inventar texto):
`DURATION_FIXED`, `STATUS_EXPERIMENTAL`, `STATUS_DISCONTINUED`, `TEMPLATE_NOT_REGISTERED`,
`TEMPLATE_NOT_ALLOWLISTED`, `TEMPLATE_AUTHORIZATION_UNCHECKED`, `NATIVE_PROJECT_ABSENT`,
`TREE_NOT_PROBED`, `FORMAT_SOURCE_PENDING`, `FORMAT_EXPORT_UNVERIFIED`, `PREVIEW_UNAVAILABLE`.

`TREE_NOT_PROBED` existe por um motivo específico: ausência de projeto nativo só é afirmada
quando a árvore foi realmente sondada. Sem a sonda, `projectDirectoryPresent` e
`compositionEntryPresent` valem `null` — o catálogo não declara "não existe" a partir de uma
hipótese.

## 5. Uma coluna de hash (pendência 1 da Fase I)

A Fase I deixou a pergunta: como mostrar `contentSha256` (identidade entre estações) e
`rawSha256` (derivação local) sem dar ao operador duas colunas de hash. Resolução adotada:

- saída humana: **uma** coluna — `integridade: registrada; identidade <contentSha256>`;
- `--json`: os dois campos, `integrity.templateSha256` e `integrity.localDerivationSha256`.

A coluna humana é a que se compara à allowlist do tenant, portanto a que decide se um render é
autorizável. O `authorization` da entrada (`allowlisted` / `not-allowlisted` / `not-checked`)
acompanha a política lida em `tenants/<tenant>/guardrails.json`, nunca uma presunção.

## 6. O que o catálogo explicitamente não é

- **Não conhece preset futura.** Os oito nomes da §14.1 não aparecem no módulo nem na saída; um
  teste lê o próprio fonte (`platform/src/preset-catalog.ts`) e falha se qualquer id instalado
  ou nome futuro for fixado ali. A expansão acontece acrescentando arquivo — comprovado pelo
  teste que monta um checkout falso com duas presets e as vê listadas sem alteração de código.
- **Não é fila nem loja.** Não materializa na store do Studio (D-E4), não cria recorrência e não
  dispara render; a integração é a Fase K.
- **Não promete preview que não existe.** `pregeneratedStillPath` é sempre `null`: não há still
  versionado; o preview é a capacidade declarada pela definição mais a entrada da composição
  conferida na árvore.
- **Não altera guardrails.** `tenants/` segue sem diff; o hash `c1efc9a4…` continua fora da
  allowlist, e por isso a preset real se anuncia bloqueada (`TEMPLATE_NOT_ALLOWLISTED`).

## 7. Arquivos da fase

| Arquivo | Conteúdo |
|---|---|
| `platform/src/preset-catalog.ts` | projeção pura (`buildPresetCatalog`), busca (`findPresetCatalogEntry`), leitura (`readPresetCatalogFiles`, `readPresetTemplateRegistry`, `loadPresetCatalog`) e as listas fechadas de códigos |
| `platform/src/preset-catalog-cli.ts` | CLI `content:presets` com `--preset`, `--version`, `--root`, `--json` sobre o helper compartilhado `cli-input.ts` |
| `platform/tests/preset-catalog.test.ts` | 17 testes: checkout real, nove aspectos, ordem/`latest`, cada falha, cada aviso, derivações por fonte e dois checkouts sintéticos |
| `platform/tests/preset-catalog-cli-process.test.ts` | 8 testes de processo: três exit codes, separação stdout/stderr, paridade com a função em memória, coluna única de hash |
| `presets/pc-saas-product-showcase/1.0.0.json` | a definição real, deslocada de `platform/examples/presets/` por `git mv` |
| `platform/package.json` | script `content:presets` |
| `platform/tests/beat-plan-validation.test.ts`, `composition-validation.test.ts`, `project-validation.test.ts`, `contracts/preset-schema.test.ts` | os dois arquivos novos entram nos quatro inventários fechados de `platform/src` e na exceção de pureza (o catálogo cita a chave `hyperframes` do guardrails, como já fazia `preset-integrity.ts`) |
| `platform/tests/preset-composition-verify.test.ts` | passa a ler a definição no caminho do catálogo |

## 8. Gates executados nesta estação

| Gate | Comando | Resultado |
|---|---|---|
| Tipos | `npm run typecheck` | limpo |
| Suíte da camada | `node --test dist/tests/preset-catalog.test.js` e `dist/tests/preset-catalog-cli-process.test.js` | 25/25 |
| Suíte completa | `npm test` | **1137 testes / 1130 passaram / 0 falhas / 7 pulados**, exit 0 (eram 1112/1105/0/7 na ponta da Fase I) |
| Catálogo | `npm run --silent content:presets` | exit 0 — uma entrada, nove aspectos, cinco limitações derivadas |
| Contrato (regressão) | `npm run --silent content:validate-preset -- --preset ../presets/pc-saas-product-showcase/1.0.0.json --instance examples/presets/pc-saas-product-showcase.c001.instance.json` | exit 0, mesmos cinco avisos de camada externa das Fases G/H/I |
| Guardrails | `git diff -- tenants/` | vazio |
| Python | `pytest` | não executado: ausente nesta estação (`No module named pytest`), mesma limitação declarada nas Fases G e I |

## 9. O que não foi provado

- O catálogo não foi medido em Linux nesta estação; a leitura é por `node:fs` e os testes usam
  caminhos relativos, mas a ordenação de `readdirSync` em sistemas case-sensitive fica de fora
  da evidência local.
- Um checkout com presets de tenants diferentes ainda não foi exercitado — a política é lida por
  tenant, mas só `marca-salao` tem definição instalada; a premissa multi-tenant é a R-E5 da
  auditoria e pertence à Fase K.
- O preview continua sendo declaração de capacidade + presença de arquivo de entrada, não um
  still gerado; gerar still é trabalho de motor (Fases K/P), não de catálogo.
- A preset real continua bloqueada no guardrail por decisão de projeto: o catálogo **reporta** o
  bloqueio, não o remove.

## 10. Como reproduzir

```bash
cd <RAIZ>/.workspace/worktrees/r42/platform
npm run typecheck
npm test
npm run --silent content:presets
npm run --silent content:presets -- --preset pc-saas-product-showcase --json
npm run --silent content:validate-preset -- \
  --preset ../presets/pc-saas-product-showcase/1.0.0.json \
  --instance examples/presets/pc-saas-product-showcase.c001.instance.json
```

## 11. Pendências levadas para as próximas fases

1. **Fase K (T-051):** ligar o catálogo ao Video Studio. A fronteira da Fase E vale: módulo de
   camada baixa que não importa `video_studio` — a integração tem de chamar `loadPresetCatalog`,
   não duplicar a projeção.
2. **Fase K/L:** decidir como uma entrada do catálogo vira template materializado na loja do
   Studio sem violar D-E4 (o catálogo é Git-tracked; a loja é estado de estação).
3. **Fase L (T-052):** `pregeneratedStillPath` continua `null`; se algum dia existir still
   versionado, o campo já está no formato e precisa passar a ser lido de um arquivo real.
4. **Fase N (T-054):** homologar a reutilização com uma segunda preset real exige só acrescentar
   `presets/<id>/<versão>.json` e, depois, a entrada no registro — o teste J.6 já cobre esse
   caminho com checkouts sintéticos.
5. **Allowlist:** `c1efc9a4…` permanece fora; cabe ao titular, não ao catálogo.

## 12. Nota de revisão de 07/12/2026 — risco R-1 para a Fase K (âmbito das variáveis)

Acréscimo da sessão de revisão `6dc80e5d-2e38-8666-bdf1-fe3a54abf888` (autorização do titular para
"tratamento do risco R-1 … durante a integração"), registrado aqui porque é a pendência imediata do
catálogo para a Fase K. Não altera o código nem os gates desta fase.

**Fato medido nesta estação.** O host `index.html` de
`renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase` declara **zero**
`data-composition-variables`; as 28 declarações (23 parâmetros + 5 slots) vivem uma por arquivo
nas cinco subcomposições (`compositions/s1-abertura.html` … `s5-encerramento.html`). O verificador
da Fase H (`preset-composition-verify.ts`) percorre **todos** os HTML do projeto e agrega as
declarações globalmente, por isso a preset passa em H sem que o host tenha variável alguma — a
verificação é de existência de declaração, não de âmbito de aplicação.

**Por que isso importa em K.** A documentação do motor coloca em dois planos diferentes:
`--variables` / `--variables-file` são overrides da **raiz** (o projeto passado a `render`), e o
override por instância de uma subcomposição é `data-variable-values` no **host**. O segundo
caminho reescreve bytes de `index.html` → muda o hash de conteúdo → cai no gate
`NATIVE_PROJECT_HASH_NOT_ALLOWED` (`hf_adapter.mjs:359`), porque o hash aprovado do projeto é o da
árvore tal como está. A cascata raiz → subcomposição **não é documentada** como comportamento do
`--variables-file`. Logo: entregar as variáveis da instância ao motor pode resultar em (a) render
sem as substituições pretendidas, silenciosamente, ou (b) bloqueio de hash se a árvore for
materializada.

**O que a Fase K deve fazer com isto.** Não declarar a parametrização como concluída antes de
uma prova de render. A camada já tem o instrumento certo para o bloqueio: `buildPresetVariables`
(Fase H) produz o objeto `{id: valor}` e o manifesto registra `derivedComposition` (Fase I), então
o fluxo seguro é instanciar → materializar **sem tocar no template** → verificar o hash da árvore
derivada → confessar em evidência se as substituições chegaram às subcomposições. Se não chegarem,
os caminhos legítimos são decisão do titular, não do instanciador: (i) autorizar uma composição
derivada e registrar seu hash, ou (ii) aprovar uma revisão do template que declare as variáveis no
host. Qualquer um dos dois muda identidade de projeto e por isso exige aprovação explícita. O
honesto nesta estação é a restrição estar escrita e o gate continuar fechando; a prova material é
da Fase P.

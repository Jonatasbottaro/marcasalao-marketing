# Auditoria de contratos, schemas e multimarca — N-003 CP-06

Data: 2026-12-02. Branch: `codex/n003-operational-readiness` (empilhada sobre a base da
PR #40). Escopo: quem valida o quê no pipeline de contratos (JSON Schema × validadores
TypeScript × ferramentas Python) e o estado real da configuração multimarca. Nada aqui é
conclusão de leitura de documento: cada número vem de comando executado nesta estação.

## 1. Inventário medido

| Item | Valor | Como foi medido |
| --- | --- | --- |
| Schemas versionados | 19 | `find platform/schemas schemas -name "*.schema.json"` — 17 em `platform/schemas/`, 2 em `schemas/` (`brand-kit`, `guardrails`) |
| Tenants válidos | 5, 0 erros cada | `python tools/tenant_validator.py --all` → `.workspace/logs/n003/CP-06-tenant-validator.txt`: clinica-vital, estudio-flow, marca-salao, meu-salao, multitrack-hub |
| Ajv | 8.20.0, **somente devDependency** | `platform/package.json`: `dependencies` sem ajv; `devDependencies.ajv = 8.20.0` |
| `ajv` importado em código de produção | 0 arquivos | `grep -rln ajv platform/src` → vazio |
| `ajv` importado em testes | 10+ arquivos | `platform/tests/contract-harness.ts:14`, `platform/tests/contracts/*-schema.test.ts`, `platform/tests/composition-schema.test.ts`, `platform/tests/simulated-execution-*.test.ts` |
| Schemas de `platform/schemas` exercitados por teste | 17 de 17 | busca de referência a cada nome de arquivo nos testes |
| Arquivos de teste com motor Ajv ou linguagem de paridade | 28 | varredura por `from 'ajv'`/`compileSchema` e pelas expressões "ajv e o validador", "paridade", "validador TypeScript" |

## 2. As três camadas de validação (e o que cada uma realmente consome)

| Camada | Componente | Lê o arquivo `.schema.json`? | Escopo |
| --- | --- | --- | --- |
| Python (ferramentas do repositório) | `tenant_validator.validate_against_schema` (`tools/tenant_validator.py:~95-160`) | **sim**, apenas para `schemas/brand-kit.schema.json` e `schemas/guardrails.schema.json` (`:157-166`) | contrato de tenant: brand-kit, guardrails, texto contra `forbiddenClaims`/UI proibida |
| TypeScript (runtime) | `platform/src/validate-video-request.ts`, `validate-project.ts`, `validate-composition.ts`, … | **não** — validação escrita à mão, com `failureCode` próprio (`VIDEO_REQUEST_MEDIA_ID_INVALID`, `VIDEO_REQUEST_SCENE_ID_INVALID`, …) | todo o pipeline de compilação chamado por `tools/produce_video.py:68-72` via `platform/dist/src/compile-video-request.js` |
| TypeScript (testes) | Ajv 8.20.0 sobre `platform/schemas/*.schema.json` | **sim** | prova de que o schema e o validador concordam |

Dois fatos que a leitura apressada do repositório esconde:

- O lado Python **não revalida** o VideoRequest. A checagem estrutural em Python se resume
  à versão do contrato — `tools/campaign_proof.py:261-262` compara `schemaVersion` e emite
  `SCHEMA_VERSION_UNSUPPORTED` — e delega o resto à ponte Node. Não há segunda implementação
  de regras de estrutura em Python, o que elimina a hipótese de divergência Python × TS nesse
  contrato.
- Os schemas não são carregados em tempo de execução em lugar nenhum. A equivalência
  schema × validador é garantida **por teste**, não por construção. Isso funciona enquanto os
  testes rodam; é a decisão de arquitetura declarada nos próprios cabeçalhos
  (`platform/src/validate-project.ts:4` — "Implementa as regras descritas em
  `platform/schemas/project.schema.json`"; `platform/src/tenant-policy-contract.ts:7-8` —
  "Espelha os campos relevantes de `schemas/brand-kit.schema.json`").

## 3. Paridade: verificada, não presumida

`platform/tests/contracts/video-request-schema.test.ts` importa o validador
(`:12`, `validateVideoRequest`) e compila o schema com Ajv sobre a instância fresca do motor
(`:15-20`). As duas asserções nomeadas são:

- linha 44 — "pedidos válidos são aceitos pelo schema e pelo validador";
- linha 88 — "defeitos de formato são rejeitados pelo schema e pelo validador", com casos que
  mutilam o documento (`:99-100`: `schemaVersion` ausente, `schemaVersion: 2`) e verificação
  explícita de rejeição dos dois lados (`:124-125`).

`platform/tests/contracts/structural-parity.test.ts:2-5` declara o mesmo princípio — "o MESMO
documento é avaliado pelo motor JSON Schema draft-07 (ajv) e pelo validador TypeScript, e os
dois veredictos precisam coincidir" — e ainda exige volume mínimo de corpus (≥10 casos válidos
e ≥20 inválidos de manifesto, ≥15 e ≥60 de composição), o que impede a paridade degenerar em
um teste com um caso só. A parte semântica (dependência de outro documento, aritmética de
durações, unicidade de ids) fica em `semantic-rules.test.ts`, separação declarada no cabeçalho.

Correção de uma hipótese minha durante esta auditoria: uma varredura inicial procurava
importação de `src/validate-*` nos testes de contrato e concluiu que `beat-plan-schema.test.ts`
e `output-plan-schema.test.ts` não comparavam validador e schema. Estava errado — o validador
do OutputPlan vive em `src/output-plan-contract.js` e o cabeçalho do teste diz "em ajv e o
validador TypeScript, sobre os mesmos objetos". A conclusão usa a varredura de §1 (28 arquivos
com Ajv ou linguagem de paridade), não o heurístico de nome de arquivo.

## 4. Descoberta nova: o interpretador Python tem vocabulário limitado e nada o protegia

`tenant_validator.validate_against_schema` implementa um subconjunto do JSON Schema:
`type`, `const`, `enum`, `minLength`, `maxLength`, `pattern`, `minimum`, `maximum`,
`minItems`, `maxItems`, `uniqueItems`, `items`, `required`, `properties`,
`additionalProperties` — mais anotações inofensivas. Palavras-chave fora dessa lista são
tratadas como nomes de propriedade e **ignoradas em silêncio**.

Medido com varredura recursiva dos schemas contra a lista de palavras-chave que o
interpretador trata, saída em `.workspace/logs/n003/CP-06-schema-keywords.txt` (a mesma
lógica foi versionada como teste, §5):

| Schema | Palavras-chave fora do interpretador |
| --- | --- |
| `schemas/brand-kit.schema.json` (7.528 bytes) | **nenhuma** |
| `schemas/guardrails.schema.json` (3.155 bytes) | **nenhuma** |
| `platform/schemas/video-request.schema.json` | `$ref` 2× (`$.properties.media.items`, `$.properties.scenes.items`), `definitions` 1× |
| `platform/schemas/beat-plan.schema.json` | `$ref` 1×, `definitions` 1× |
| `platform/schemas/asset-manifest.schema.json` | `$ref` 2×, `definitions` 1× |
| `platform/schemas/composition.schema.json` | `definitions` 1×, `oneOf` 1× |

Duas consequências, ambas reais:

1. **Hoje não há defeito.** Os únicos schemas consumidos por Python (`brand-kit`,
   `guardrails`) usam só o vocabulário implementado, então a aprovação dos 5 tenants é
   verificada por inteiro — não parcialmente.
2. **Não havia nada que garantisse isso.** Se alguém acrescentar `$ref`, `anyOf` ou `oneOf` a
   `schemas/brand-kit.schema.json` para modelar uma regra nova, `tenant_validator --all`
   continuaria imprimindo `0 erro(s)` sem executar essa regra. É o mesmo tipo de verde falso
   registrado em [AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md](AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md)
   §3: a ferramenta afirma mais do que mede.
3. Os 17 schemas de `platform/schemas` **não são reutilizáveis** do lado Python enquanto o
   interpretador não resolver `$ref`/`definitions`: apontar `validate_against_schema` para
   `video-request.schema.json` validaria as 9 propriedades de topo e deixaria `media`, `scene`
   e `framingByProfile` sem checagem alguma (as 4 `definitions` do arquivo concentram 18
   propriedades e 12 campos obrigatórios).

## 5. Correção aplicada

`tools/tests/test_tenant_contracts.py` ganhou
`test_10_root_schemas_stay_within_the_interpreted_keyword_subset`, com o andador
`_collect_unsupported_keywords` e o conjunto `INTERPRETED_KEYWORDS` declarados no próprio
teste. A assereção é zero-ocorrência: qualquer palavra-chave fora do vocabulário implementado
falha com o nome da palavra e o caminho no schema.

Verificação de que a assereção não é vacua (executado antes de fechar o item):

```
com $ref    -> ['$ref', 'definitions']
com anyOf   -> ['anyOf']
limpo       -> []
```

E do conjunto real:

```
Ran 11 tests in 0.164s
OK
```

Nenhum arquivo de schema ou de validador foi alterado; só se acrescentou a travessa que faltava.

## 6. Observação de QA: a contagem do gate `--fast` não é estável entre execuções

Baseline (`CP-02`) e reexecução após as correções desta missão, mesmo commit de 32 módulos:

| Execução | total | aprovado | falhas | erros | pulados | duração |
| --- | --- | --- | --- | --- | --- | --- |
| `baseline-fast.json` (00:34) | 490 | 488 | 0 | 0 | 2 | 246,2 s |
| `CP-02b-fast-after-fixes.json` (01:23) | 506 | 505 | 0 | 0 | 1 | 335,7 s |

O número de **módulos** bate (32, o contrato de `docs/governanca/CI-E-PRS.md`) e `ok=true` nas
duas execuções. A diferença está no total de testes: módulos como `tools/tests/test_publish_pack.py:144`
dizem "contagem dinâmica" no próprio comentário e iteram com `subTest` sobre campanhas e
pacotes **encontrados em disco** — o `unittest` conta cada subTest no total. Durante esta
janela foram criados trabalhos, modelos, um lote e artefatos de render sob `.workspace/` da
worktree, então subtestes a mais apareceram e um `skipTest` deixou de ocorrer. Implicação
prática: o contrato numérico é sobre **módulos e falhas**, não sobre o total; comparar
totais entre estações limpas e sujas gera falso alarme. Registrado aqui, não "corrigido":
tornar a contagem determinística exigiria isolar todo estado de disco nos testes, mudança maior
do que esta missão autoriza.

## 7. Multimarca

- Cinco tenants ativos, todos com `brand-kit.json` + `guardrails.json` validados contra schema
  real (§1). Os contratos clínicos restritos de clinica-vital são exercitados em memória
  (`test_tenant_contracts.py`, `test_08`) **e** em disco (`test_09`), com as 14 campanhas do
  calendário verificadas por `test_campaign_calendar.py` (56 slots, `totalCampaigns = 14`,
  `totalTenants = 5` — asserções de igualdade, não de mínimo).
- O compilador de VideoRequest é deliberadamente agnóstico de marca:
  `platform/src/compile-video-request.ts:11-13` — "Nenhuma regra por marca: perfis, geometria
  e tempos vem do catalogo e do pedido; nada aqui conhece um projeto consumidor especifico."
  A marca entra por `brand-kit`/`guardrails` (validados) e pelo manifesto do projeto.
- `tools/video_studio.py:96-109` mapeia exemplos por tenant (`TENANT_EXAMPLES`), e a
  reprodutibilidade desses exemplos fora desta estação é o bloqueio documentado na auditoria
  do pipeline HyperFrames §2 — é o ponto onde multimarca e onboarding se encontram.

## 8. O que esta auditoria não cobre

Não se executou a suíte TS do `platform/` nesta janela (o gate canônico em Python já cobre os
CLI que chamam a ponte); não se avaliou a equivalência entre os 17 schemas de
`platform/schemas` e as validações manuscritas de Python que **não existem** (item §2) — se um
dia Python precisar validar estrutura localmente, o pré-requisito é resolver `$ref` no
interpretador, não copiar regras. Migração de `tools/produce` para consumo direto dos schemas
fica como decisão do titular.

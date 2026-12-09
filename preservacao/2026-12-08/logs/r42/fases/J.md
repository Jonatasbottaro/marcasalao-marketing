# R4.2 Fase J — evidências da execução (T-050)

Execução de 06–07/12/2026. Sessão do driver (hook) `d9ace776-1402-4c49-b0b2-9275c4b14065`,
plano anexado pelo `rootSessionId` da estação `6e11acd0-79ab-443a-a81d-dc138aed588c`,
runId `d985135b-6310-42e6-a7ee-116bc14f0203`, attemptId
`5f27c957-c0fe-4053-9014-bc95bcfd5ae0`. Worktree `.workspace/worktrees/r42`, branch
`feat/r42-presets-comerciais`, HEAD inicial `070e478` (ponta da Fase I). Especificação e gates
completos no documento versionado `docs/planejamento/R42-FASE-J.md` (commits `adbae49` e
`17e04f9`, push `070e478..17e04f9` — sem PR, sem merge).

## O que foi descoberto

- A §14 dizia "implementar **ou estender** um catálogo". Não havia catálogo de presets: existia
  o catálogo de **perfis de saída** (`platform/src/output-profiles/catalog.ts`) e três camadas de
  presets sem superfície de listagem — contrato (F), parametrização (H), integridade (I). A
  decisão real da fase foi **de onde o catálogo lê**, porque qualquer lista própria seria segunda
  fonte de verdade, vedada pela própria §14.
- Ler `platform/examples/presets/` diretamente exibiria o fixture de contrato da Fase F
  (`pc-agenda-por-profissional`) ao lado da preset real, violando "apenas presets reais e
  utilizáveis". A convenção de localização já estava aprovada na decisão D-E4
  (`docs/planejamento/R42-ARQUITETURA-PRESETS.md:139`) e no ponto E.4 (`:98`): definições em
  `presets/<pc-id>/<MAJOR.MINOR.PATCH>.json`, rastreadas pelo Git, sem índice.
- Realocar **só** a definição real resolve o conflito sem inventar nada: a preset da Fase G passou
  a `presets/pc-saas-product-showcase/1.0.0.json` por `git mv` puro (renomeio detectado em 100%,
  byte a byte). O fixture e a instância de exemplo ficaram onde estão.
- Nome de arquivo ≠ identidade: a validação vem do `presetId`/`version` dentro do JSON, e o
  caminho só é aceito quando **confirma** o par declarado (`PRESET_CATALOG_IDENTITY_MISMATCH`
  quando mente). Versões duplicadas do mesmo `presetId` são falha, não aviso.
- O projeto nativo da preset real (`c1efc9a4e426…`) não está na allowlist do tenant (5 entradas),
  então o catálogo reporta `authorization: not-allowlisted` + limitação
  `TEMPLATE_NOT_ALLOWLISTED`. Reportar o bloqueio é o comportamento correto; nenhuma guardrail
  mudou e nenhum hash foi adicionado.
- Pendência 1 da Fase I resolvida: para humanos o catálogo imprime **uma** coluna de hash (a
  identidade estável entre estações, `templateSha256`); a deriva local (`localDerivationSha256`)
  sai apenas em `--json`. Nesta checkout os dois coincidem.

## O que foi implementado

- `platform/src/preset-catalog.ts` — projeção pura de camada baixa (`buildPresetCatalog` recebe
  bytes já lidos, sondagem de disco por `pathExists` injetado), com os parseres fechados que
  recusam campo desconhecido; `PresetCatalogEntry` com os nove aspectos da §14; ordenação
  determinística por `presetId` e, dentro do id, por versão decrescente com `latest` marcado;
  9 códigos de falha e 2 de aviso; 11 códigos de limitação derivados (nunca declarados);
  `readPresetCatalogFiles` / `readPresetTemplateRegistry` / `loadPresetCatalog` para o disco;
  varredura segura por segmento (`PRESET_CATALOG_PATH_PATTERN`, `TENANT_PATH_SEGMENT_PATTERN`) e
  nenhuma saída com caminho absoluto de máquina.
- `platform/src/preset-catalog-cli.ts` + script `npm run content:presets` — `--preset`,
  `--version`, `--root`, `--json`; exit 0 catálogo montado, 1 conteúdo recusado, 2 erro de uso.
  Reaproveita `cli-input.js` (flag, JSON, exit codes) em vez de reimplementar leitura.
- `presets/pc-saas-product-showcase/1.0.0.json` — a definição real, movida de
  `platform/examples/presets/pc-saas-product-showcase.json`.
- `platform/tests/preset-catalog.test.ts` — 17 testes: checkout real com exatamente uma entrada e
  nenhum nome fictício da §14.1; ordenação e `latest`; os 9 códigos de falha e os 2 avisos; as
  derivações de preview/integridade; varredura de disco com checkouts falsos sob `dist/`; e a
  prova de extensibilidade — duas presets × duas versões listadas sem mudar uma linha de código.
- `platform/tests/preset-catalog-cli-process.test.ts` — 8 testes de processo: paridade com
  `loadPresetCatalog` em memória (humano e `--json`), regra da coluna única de hash, filtros,
  todos os casos de exit 1 e 2, e as travas de reuso (`./cli-input.js`, nenhuma reimplementação
  de parser/escrita).
- Quatro inventários fechados atualizados com os dois arquivos novos
  (`beat-plan-validation.test.ts`, `composition-validation.test.ts`, `project-validation.test.ts`,
  `contracts/preset-schema.test.ts`) e `preset-composition-verify.test.ts`, que passou a montar o
  caminho da definição a partir de `PRESET_CATALOG_DIRECTORY` em vez de fixar o antigo.

## Gates

| Gate | Resultado |
|---|---|
| `npm run typecheck` | limpo (sem saída) |
| `node --test dist/tests/preset-catalog.test.js dist/tests/preset-catalog-cli-process.test.js dist/tests/preset-integrity.test.js` | 51/51 |
| `node --test` nas cinco suítes de inventário fechado e contrato de preset | 159/159 |
| `npm test` (suíte completa, executada no commit `adbae49`) | **1137 testes, 1130 passaram, 0 falhas, 7 pulados**, exit 0 (eram 1112/1105/0/7 na ponta da Fase I) |
| `npm run --silent content:presets` | exit 0 — 1 definição, 1 preset, 1 entrada no registro, 5 limitações |
| `content:validate-preset -- --preset ../presets/pc-saas-product-showcase/1.0.0.json --instance examples/presets/…c001.instance.json` | exit 0, 20 valores, mesmos 5 avisos de camada externa das Fases G/H/I |
| `git diff -- tenants/` | vazio — allowlist intocada |
| `python -m pytest tools/tests/test_tenant_contracts.py` | **não executado**: `pytest` ausente nesta estação (idem Fases G e I) |

## Correções encontradas durante a execução

- 9 falhas na primeira suíte completa: o fixture de teste declarava `capabilities` fora da ordem
  canônica e o validador da Fase F exige lista ordenada e única. Corrigido o fixture (não o
  validador) — 17/17.
- `latest` era atribuído mutando objeto já congelado na projeção; passou a ser derivado no
  `map` ordenado.
- Ausência de arquivo era afirmada sem sondar disco; virou `boolean | null` com a limitação
  `TREE_NOT_PROBED` quando a sondagem não foi fornecida.
- Removido aviso inalcançável de perfil não resolvido (`findOutputProfile` é total: o validador
  recusaria a definição inteira antes), e o `warnings` deixou de ser parâmetro morto de
  `projectFormats`.
- `unrecognized` saía na ordem do `readdirSync`; agora ordenado, para o relatório ser determinístico.
- Guard de path traversal no segmento de tenant (`TENANT_PATH_SEGMENT_PATTERN`), além do padrão
  já existente para os caminhos do catálogo.

## Decisões e não-provas

- Um catálogo que lê e projeta, não que declara: não há índice próprio, não há preset fictícia,
  não há escrita em disco.
- Nada foi enfraquecido para obter verde: nenhum teste relaxado, nenhum hash adicionado, nenhuma
  allowlist editada, nenhum threshold rebaixado.
- Não provado aqui: Linux, presets de tenants diferentes na mesma checkout, preview como still
  gerado, e a integração com o Video Studio (Fase K). Nenhuma aprovação visual, editorial ou
  comercial foi declarada — a preset continua `experimental` e bloqueada no guardrail até decisão
  do titular.

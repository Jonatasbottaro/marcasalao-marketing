# R4.2 Fase L — persistência e reabertura

Registro da §16 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
1226–1293: L.1 identidade persistente, L.2 ciclo de reabertura em doze passos, L.3 recuperação e
L.4 escopo reservado à R4.3), sobre o trabalho criado pela Fase K. Base: branch
`feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`, HEAD inicial `364f499` (ponta
da Fase K). `<RAIZ>` é o `git rev-parse --show-toplevel` da estação; os caminhos abaixo são
relativos a ela. Estado: **persistência e reabertura implementadas e verificadas em navegador
real com servidor reiniciado de verdade**, sem render, sem PR e sem merge; a preset continua
**bloqueada para exportação** porque o hash `c1efc9a4…` não está na allowlist do tenant — decisão
do titular, não contornada nesta fase.

## 1. As três decisões que definiram a fase

| Escolha | Motivo | Consequência no código |
|---|---|---|
| A identidade do vínculo vive **dentro do `work.json`** que já existe, e não em banco ou índice paralelo | L.1 manda "reutilizar o contrato de trabalho existente" e "não criar banco de dados paralelo"; o Studio já persiste `work.json` por trabalho | `preset` ganha `state`, `revision`, `savedAt`, `manifestSha256`, `lastValidation` e `history` (topo em `PRESET_HISTORY_LIMIT = 20`); nenhum arquivo novo de índice |
| **Nenhum campo derivado é persistido** | prontidão de cena, bloqueio de exportação e projeção do painel são lidos do disco a cada `work_preset_state`; gravá-los criaria a segunda fonte de verdade que a Fase I eliminou | `_stamp_identity` grava só o que aconteceu (ação, revisão, digest, validação, resumo); o painel recalcula o resto |
| O salvamento é uma **transação com conferência externa** | a autoridade do contrato é a camada TypeScript (Fase F); o Python não reimplementa regra nenhuma | escreve `preset-instance.next.json` → chama `validate-preset-cli` sobre o arquivo em staging → `os.replace` → regrava narração JSON+TXT → carimba identidade → grava `work.json`; em qualquer recusa, o stage é descartado e o arquivo anterior permanece **byte a byte** |

## 2. L.1 — o que fica registrado por trabalho

| Dado pedido em L.1 | Onde vive exatamente | Como se comprova |
|---|---|---|
| ID | `work.json` → `id` (e `preset.instanceFile` aponta o arquivo da instância) | cartão de identidade: `trabalho ui-preset-reopen` |
| Tenant | `work.json` → `tenantId` + `preset-instance.json` → `tenant` | "Tenant marca-salao · instância marca-salao" |
| Preset e versão | `work.json` → `preset.presetId` / `preset.version` | "modelo pc-saas-product-showcase v1.0.0" |
| Parâmetros | `preset-instance.json` → `values` (23 valores na revisão final) | painel reaberto traz `Agenda por pessoa` no campo |
| Mídias | `preset-instance.json` → `media[]` (`slotId`, `path`, `type`, `origin`) | seletor do slot volta com `…/principal.png` |
| Estado | `work.json` → `preset.state` (`instanciado` na criação, `regravado` após edição) | badge `estado regravado` |
| Referência da composição | `work.json` → `preset.compositionFile` + `preset-instance.json` → `composition` | "Composição: renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase" |
| Histórico necessário | `work.json` → `preset.history[]` com `at`, `action`, `revision`, `manifestSha256` e resumo (formatos, contagem de valores, mídias, cenas narradas) | "Histórico de gravações (2)": `criado` rev. 1 com 7 valores, `editado` rev. 2 com 21 valores |
| Manifesto | `work.json` → `preset.manifestSha256` **contra** o SHA-256 real do arquivo | badge `arquivo conforme o registro`; se divergir, `arquivo divergente do registro` + aviso |

O que **não** é persistido, de propósito: prontidão por cena, texto de bloqueio de exportação,
lista de formatos disponíveis — tudo recalculado a partir do catálogo e dos guardrails na leitura.

## 3. L.2 — os doze passos, um por um

A missão lista doze passos. Eles foram exercitados duas vezes: por HTTP
(`tools/ci_studio_preset_reopen_proof.py`, porta 8818) e em navegador real com Chromium dirigido
por Playwright (`tools/ci_studio_preset_reopen_ui_proof.py`, porta 8846, capturas em
`.workspace/logs/r42/runs/shots/`).

| # | Passo da §16 | Prova HTTP | Prova em navegador |
|---|---|---|---|
| 1 | criar trabalho pela interface | `passo 1`: `POST /api/presets/use` → identidade `instanciado`, rev. 1, `matches: true`, histórico `['criado']` | a criação pelo **diálogo** é a evidência da Fase K (§3, K.2); aqui o trabalho entra pela mesma rota oficial que o diálogo chama (`seed`), para que o ciclo de reabertura parta de estado conhecido |
| 2 | preencher campos | `passo 2`: valores, 5 mídias e narração enviados | `passo 3a`: `hook-titulo` e a narração de `s1-abertura` digitados nos campos reais |
| 3 | salvar | `passo 2`: `regravado`, rev. 2, TXT atualizado com o cabeçalho VIDEO CLEAN | `passo 3`: `POST /api/presets/save` → HTTP 200 e badge `estado regravado · revisão 2` |
| 4 | fechar o Studio | — (sem tela) | navegador fechado entre os passos 6 e 7 |
| 5 | reiniciar o servidor | `passo 8`: servidor novo na mesma porta | `passo 7`: `make_server` refeito na porta 8846, sem memória de tela |
| 6 | reabrir o Studio | `passo 8` | segunda página, `goto` e entrada na aba "Modelos comerciais" |
| 7 | localizar o trabalho | `GET /api/works/preset` | `passo 8`: o trabalho aparece no seletor e é escolhido |
| 8 | reabrir | painel lido do disco | `passo 8`: cartão `instância gravada` + `arquivo conforme o registro` |
| 9 | confirmar parâmetros | `reopened['instance']['values']` | `passo 8`: `hook-titulo == 'Agenda por pessoa'` no campo |
| 10 | confirmar mídias | `media[]` com os 5 slots | `passo 8`: `captura-principal` termina em `principal.png`; a narração volta no textarea |
| 11 | continuar a edição | `passo 2`/`passo 6`: edição sobre a instância reaberta, sem duplicar trabalho | `passo 9`: salva de novo → `revisão 3`, mesmo `workId`, histórico `['criado','editado','editado']` |
| 12 | validar exportação | `exportBlock: TENANT_ALLOWLIST` | `passo 10`: bloqueio declarado, saída continua pela Fila de Produção e **nenhum** botão de render na área |

Fim do ciclo no disco (`passo 11`/`passo 12`): revisão 3, três entradas de histórico, digest
`eb3fa8a3b51b…` batendo com o arquivo e **nenhum** `preset-instance.next.json` sobrando no trabalho.

## 4. As quatro recusas e o que cada uma preserva

| Código | Quando dispara | HTTP | O que a prova mostra |
|---|---|---|---|
| `PRESET_INSTANCE_INVALID` | o formulário viola limite ou obrigatório antes de qualquer escrita | 400 | bytes da instância idênticos, nada em staging; no navegador, a caixa `.preset-save-error` diz "A instância gravada continua a mesma e nada foi retirado do formulário" e o texto digitado permanece no campo |
| `PRESET_INSTANCE_STALE` | o `manifestSha256` registrado não bate com o arquivo (mexeram por fora) | 409 | "reabra o trabalho e refaca a edicao"; a edição vencida não é gravada |
| `PRESET_INSTANCE_REJECTED` | a camada TypeScript recusa o arquivo em staging (ex.: parâmetro travado do brand kit) | 400 | o stage é removido, a instância anterior permanece e a revisão não avança |
| `PRESET_WORK_TENANT_CONFLICT` | o trabalho pertence a outro tenant que o gravado na instância | 409 | leitura, salvamento e validação recusam o mesmo trabalho; nada é realocado nem aberto para edição |

Duas notas de honestidade sobre o navegador:

- O campo `hook-titulo` tem `maxlength=20`, e o Chromium **corta** o valor programaticamente:
  dos 40 caracteres digitados, o `input` devolve 20. Texto fora do limite, portanto, não é
  submetido por este formulário — a recusa por tamanho é real e está provada no proof HTTP, não
  na tela. A recusa alcançável pelo painel é o obrigatório vazio (`cta-encerramento`), e foi essa
  que o navegador exercitou.
- O console registra um único erro além do esperado: o `400` da recusa proposital. Nenhum
  `pageerror`.

## 5. Cobertura parcial: a edição não apaga o que não mostrou

`coveredScenes` declara quais cenas o formulário renderizou. Fora delas, valores, mídias **e
narração** continuam os do arquivo (`_merge_submission`, `_narration_texts`). Sem isso, salvar uma
aba que mostra só a cena 4 reescreveria as cenas 1, 2, 3 e 5 com vazio.

Foi um defeito encontrado e corrigido **dentro desta fase**, não um refinamento: a primeira versão
do salvamento parcial montava a narração apenas com o que a tela enviava, e apagaria texto
aprovado. O `passo 6` da prova HTTP grava uma edição que mostra só `s4-valor` e verifica que o
título, a chamada final, as cinco mídias e os outros quatro textos de narração seguem no arquivo;
o teste unitário `NarrationTextsTest` cobre o mesmo ramo sem servidor.

## 6. L.3 — recuperação quando o trabalho não está disponível

| Situação | Código e mensagem (trecho literal) | Garantias |
|---|---|---|
| trabalho inexistente na estação | `PRESET_WORK_UNLINKED` — "O trabalho `…` nao existe nesta estacao, entao nao ha modelo para mostrar. Crie-o na área …" | 404; nada é criado, copiado ou apagado |
| trabalho que não veio de modelo | `PRESET_WORK_UNLINKED` — "Este trabalho nao foi criado por um modelo comercial, entao nao ha edicao de instancia aqui." | o arquivo do trabalho permanece intacto |
| definição ausente do caminho versionado | `PRESET_DEFINITION_MISSING` — "O arquivo do modelo nao esta neste computador; a edicao nao pode ser conferida." | 404; a edição não prossegue sem a autoridade do contrato |
| instância ilegível | `PRESET_INSTANCE_UNREADABLE` — "A instancia gravada no trabalho esta ilegivel; nada foi sobrescrito." | 500; o arquivo é preservado para inspeção |
| instância ainda não gravada | `PRESET_INSTANCE_NOT_PERSISTED` — "A instancia do modelo nao esta gravada neste trabalho. Salve o trabalho pela área …" | 404; valida contra o arquivo, não contra a tela |
| tenant diferente | `PRESET_WORK_TENANT_CONFLICT` | não adota trabalho de outro tenant, não realoca arquivo |

Projeto nativo desconhecido continua fora de qualquer caminho desta fase: a instância referencia o
projeto pinado pelo catálogo, e a exportação passa pela Fila, que revalida allowlist e proveniência.

## 7. L.4 — o que a R4.2 não implementa, e fica registrado para a R4.3

Editor visual completo, importação arbitrária de projetos nativos, recuperação universal de
trabalhos antigos (órfãos do tempo da R4.1), editor gráfico de timelines, criação visual de novos
presets e marketplace de templates **não** foram feitos nem precisavam ser. O que esta fase deixa
como insumo para essa decisão:

- a identidade do vínculo cabe no `work.json` atual; não há motivo estrutural para banco paralelo;
- a recuperação de trabalho órfão **que não tem `preset` registrado** é o único caso que exigiria
  alteração estrutural (escolher modelo, versão e projeto nativo de um trabalho que não declara
  nada disso). Não foi implementado; a interface informa o estado e a causa;
- a conferência de contrato por arquivo em staging é reutilizável por qualquer editor futuro,
  inclusive um visual.

## 8. Gates executados nesta estação

| Gate | Resultado |
|---|---|
| `python tools/ci_studio_preset_reopen_proof.py` | `studio-preset-reopen CI HTTP proof ok` · 4 revisões, histórico `['criado','editado','editado','editado']`, recusas `PRESET_INSTANCE_INVALID`, `PRESET_INSTANCE_STALE`, `PRESET_INSTANCE_REJECTED`, `PRESET_WORK_TENANT_CONFLICT`, `exportBlock: TENANT_ALLOWLIST`, **`guardrailsUnchanged: true`** |
| `python tools/ci_studio_preset_reopen_ui_proof.py --port 8846` | `studio-preset-reopen UI proof ok` · 12 passos, 8 capturas com auto-guarda, chamadas `save 200 · save 400 · validate 200 · save 200`, console sem `pageerror` |
| `python tools/ci_studio_presets_proof.py` (regressão da Fase K) | `studio-presets CI HTTP proof ok` com `validateExitCode: 0` e `environment: ready` |
| `python -m unittest tools.tests.test_studio_preset_identity` (módulo novo) | 15 testes, 0 falhas (status/HTTP, carimbo e corte do histórico, guarda de tenant, mescla com cobertura, narração, caminhos, payload malformado) |
| `python tools/run_tests.py --fast` | **545 testes · 0 falhas · 0 erros · 3 pulados · 323,85 s · 35 módulos** — `APROVADO` |
| `npm run typecheck` e `npm test` (platform) | typecheck sem saída (0) · 1138 · 1131 pass · 0 fail · 7 skipped, idêntico às Fases I, J e K |
| `npm run --silent content:presets` | 1 preset, identidade `c1efc9a4…`, projeto nativo `not-allowlisted` |
| `git diff -- tenants/` | vazio |

A contagem do contrato de bandas mudou de propósito: `test_studio_preset_identity` entrou em
`FAST_MODULES` (funções puras, sem servidor nem CLI), então `test_run_tests.test_31` passa a
esperar **fast 35 / smoke 31**. É atualização de contrato com a razão datada no comentário, não
afrouxamento de gate.

## 9. Superfície tocada nesta fase

| Arquivo | Estado | Papel |
|---|---|---|
| `tools/studio_presets.py` | +420/−38 | `save_instance` transacional, `_stamp_identity`, `_read_instance`/`_read_narration`, `_narration_texts`, `_merge_submission` com cobertura, `_work_tenant_guard`, `http_status` com 409 |
| `tools/video_studio.py` | +6/−1 | rota `POST /api/presets/save` e o despacho de erro |
| `tools/studio/presets.js` | +220/−10 | bloco "Continuar edição da instância", `savePanel`, `panelSaveError`, cartão de identidade com histórico, revalidar |
| `tools/ci_studio_preset_reopen_proof.py` | novo (308 linhas) | prova HTTP do ciclo completo, inclusive os quatro códigos de recusa |
| `tools/ci_studio_preset_reopen_ui_proof.py` | novo (353 linhas) | prova em navegador real com servidor reiniciado e capturas autoguardadas |
| `tools/tests/test_studio_preset_identity.py` | novo (177 linhas) | unidade das funções puras da camada |
| `tools/run_tests.py`, `tools/tests/test_run_tests.py` | +1/−0 e +5/−3 | módulo novo na banda fast e contrato 35/31 |

Nenhum arquivo de `platform/`, `presets/`, `renderers/` ou `tenants/` foi alterado: a autoridade do
contrato e os guardrails permanecem exatamente onde a Fase I os deixou.

## 10. Pendências declaradas

| ID | Pendência | Dono da decisão |
|---|---|---|
| Allowlist | `c1efc9a4…` continua fora de `tenants/marca-salao/guardrails.json`; acrescentar hash é proibido a esta missão | titular |
| Aprovação visual, editorial e comercial | as capturas provam comportamento de interface, não qualidade do resultado | titular |
| Consistência fila ↔ exportação | §17, Fase M (`T-053`) | próxima fase |
| R-1 (Fase J §12) | parâmetros e slots vivem nas sub-composições; a parametrização completa só se declara com a prova de render da Fase P | Fase P |
| Recuperação universal de órfãos | §7 acima | R4.3 |
| Reescrita do `history` por fora | o histórico é o registro do editor; edições externas não são reconstruídas, apenas sinalizadas por `arquivo divergente do registro` | aceitável (L.3) |

## 11. Transporte e portabilidade

Nenhum arquivo do projeto foi escrito fora de `<RAIZ>`. As capturas, o log de console e
`l-navegador.json` ficaram em `<RAIZ>/.workspace/logs/r42/runs/`; o script de estação usado durante
o depurador viveu em `<RAIZ>/.workspace/tmp/r42-browser/` e foi substituído pela versão versionada
`tools/ci_studio_preset_reopen_ui_proof.py`, que resolve `<RAIZ>` a partir do próprio repositório e
não depende de caminho de máquina. `TEMP`/`TMP` dos runs foram redirecionados para
`<RAIZ>/.workspace/tmp/r42-fast/`, e o navegador Playwright usou `<RAIZ>/.workspace/tools/`.
Exceção de transporte do harness, declarada: arquivos de sessão e de saída de tarefa do próprio
harness permanecem onde ele os cria e não contêm material do projeto.

# R4.2 Fase M — consistência entre fila e exportação

Registro da §17 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
1295–1340: M.1 motor explícito, M.2 fallback não oculto e M.3 cinco confirmações), sobre o
motor de render que a Fase K criou em `tools/studio/presets.js` e que a Fase L passou a
persistir por trabalho. Base: branch `feat/r42-presets-comerciais`, worktree
`.workspace/worktrees/r42`, HEAD inicial `6c7b4f2` (ponta da Fase L). `<RAIZ>` é o
`git rev-parse --show-toplevel` da estação; os caminhos abaixo são relativos a ela. Estado:
**investigação concluída e guardrails de motor implementados na fila e na promoção, provados por
teste unitário**; sem render, sem PR e sem merge; a preset continua **bloqueada para exportação**
porque o hash `c1efc9a4…` não está na allowlist do tenant — decisão do titular, não contornada
nesta fase.

## 1. A investigação: onde o motor é escolhido hoje

A missão pede cinco pontos. O quadro abaixo é o estado **verificado nesta estação**, com a linha
que decide; a coluna "Fase M" diz o que mudou neste commit.

| Ponto | Como o motor é decidido hoje | Fase M |
|---|---|---|
| Preview | `video_studio.py:2400` `_tool_for(kind)` → `produce_carousel.py`/`produce_video.py` com `--plan-only`: a prévia do formulário é sempre o plano do adaptador local. A prévia do outro motor é **rota separada** (`hyperframes_preview`, `:2269`), que só age se `work.renderer.adapter == 'hyperframes'` e roda compor + `check`, sem render | nada: nenhuma das duas rotas troca de motor silenciosamente |
| Exportação | `video_studio.py:2541-2620`: lê `saved_work['renderer']`; `adapter == 'hyperframes'` ⇒ modalidade `hyperframes`, `renderer_snapshot` = cópia do renderer do trabalho e `render_tool = render_hyperframes.py`; `video`/`motion` ⇒ `renderer_snapshot = {'adapter': 'ffmpeg'}` e `_tool_for(kind)` | referência: a fila passa a congelar exatamente essa associação |
| Fila | `studio_queue.py::_build_frozen_snapshot` **não lia** o motor declarado pelo trabalho nem gravava `renderer` em snapshot de `video`/`motion`; o executor escolhia a ferramenta só pela modalidade | **correção desta fase** (§2, §3) |
| Render local | `render_local.py:54` `ADAPTER_ID = 'local-proof-render'`, escrito no próprio manifesto (`:844`, `:901`); não é rota de produção homologada | nada; a promoção passou a **reconhecer** o campo `adapter` quando ele existe (§4) |
| Processamento de trabalhos | `create_work` (`:2061-2068`): escolha explícita do operador prevalece; sem `renderer`, o padrão é `hyperframes` quando `tenant_hyperframes_ready` e `ffmpeg` caso contrário. `save_work_renderer` (`:2233`) é comutação explícita, sem fallback silencioso | nada: a criação já carimba o motor, inclusive o do preset (`studio_presets.py:899-919`) |

A falha concreta que a §17 descreve estava na terceira linha: um trabalho nascido de um preset
cuja composição é HyperFrames podia ser enfileirado como `video` e sair por
`local-pipeline-render` sem que nenhum registro dissesse isso — o resultado R4 (candidato A ≠
candidato B). O texto da missão, literal: *"O operador não deve selecionar um preset HyperFrames e
receber silenciosamente uma composição simplificada produzida por outro adaptador."*

## 2. M.1 — o motor fica explícito no snapshot

| O que a fila agora faz | Onde | Por quê |
|---|---|---|
| Mapeia modalidade → adaptador por nome: `video`/`motion` → `ffmpeg`, `hyperframes` → `hyperframes`; carrossel não está na tabela porque não produz composição de vídeo | `MODALITY_RENDERERS` | a escolha do motor deixa de ser consequência implícita do botão clicado |
| Congela `snapshot['renderer'] = {'adapter': …}` em **toda** modalidade que produz vídeo, e não só em `hyperframes` | `_build_frozen_snapshot` | o snapshot é a fonte de verdade da tentativa; se o motor não está nele, nada o fiscaliza |
| Em trabalho de modelo comercial o valor congelado é o do preset, não o da modalidade | `preset_bound(work)` + `declared_renderer(work)` | M.1 "preservar a identidade da composição": a associação nasceu no trabalho (Fase L) |
| Mantém o acréscimo já existente `mode: native` + `nativeProject` quando há projeto nativo | `_build_frozen_snapshot` | comportamento herdado, intocado |
| Deriva a ferramenta do snapshot por nomeação explícita (`export_tool_for_modality`) em vez de `if modality == 'carousel' …` solto no executor | `studio_queue.py` | a regra fica legível e testável |

Nada de novo é informado ao operador como promessa vazia: o painel da aba "Modelos comerciais"
passa a declarar o motor da composição (`presets.js`, bloco de exportação) com a frase
"Motor da composição: `hyperframes 0.1.1`. A fila só enfileira peças desse motor; uma modalidade de
outro motor aparece bloqueada com o motivo."

## 3. M.2 — o fallback deixa de ser silencioso, com a fronteira declarada

A missão dá duas saídas: *"bloquear essa modalidade para o preset **ou** exigir uma decisão
explícita conforme as regras existentes."* A opção implementada foi **bloquear com motivo visível**,
porque a fila já tem o canal para isso: `plan_batch` devolve `available: false` +
`unavailableReason`, e a interface (`app.js`) renderiza o motivo como etiqueta no próprio botão — a
modalidade continua visível, nunca some da tela. Não há decisão implícita a exigir, e introduzir um
diálogo novo seria alterar o fluxo de exportação fora do escopo pedido.

A fronteira é o ponto que precisa ficar registrado com honestidade, porque é uma **decisão de
escopo tomada nesta fase**:

| Tipo de trabalho | Quem decide o motor | Modalidade de outro motor |
|---|---|---|
| preset-bound (nasceu de modelo comercial — `work.preset.presetId` ou `work.preset.engine`) | o preset, carimbado na criação e persistido no `work.json` pela Fase L | **recusada** com `renderer_modality_conflict`, nos dois sentidos: pedir `video`/`motion` a um preset HyperFrames e pedir `hyperframes` a um preset de adaptador local |
| comum | a modalidade que o operador escolheu na fila | não há conflito: a modalidade **define** o motor congelado |

Motivo: `create_work` dá `hyperframes` como padrão a **todo** trabalho novo do tenant preparado
(`video_studio.py:2061-2068`), inclusive aos criados sem qualquer intenção de composição. Bloquear
`video` nesses trabalhos derrubaria a exportação comum e a própria banda de render de CI por um
padrão de criação, não por uma associação real de preset. Onde existe associação de modelo, a
identidade da composição manda; onde não existe, a escolha do operador é a decisão legítima — e ela
fica registrada no snapshot, o que já elimina a ambiguidade que a §17 aponta.

Quatro camadas de recusa, nenhuma delas fallback:

| Camada | Quando | Código |
|---|---|---|
| `plan_batch` | a disponibilidade da modalidade é calculada antes de enfileirar | item aparece bloqueado com o motivo |
| `_build_frozen_snapshot` | alguém contorna a UI e enfileira direto | `ValueError` → HTTP 400 |
| executor | o snapshot congelado diverge da ferramenta que a modalidade implica | `RENDERER_MISMATCH`, **nenhuma ferramenta alternativa invocada** |
| `_verify_attempt_promotion` / `_promotion_refusal_reason` | o manifesto de entrega não declara o motor do snapshot | `RENDERER_MISMATCH` em vez de `MANIFEST_VERIFICATION_FAILED` genérico |

## 4. As cinco confirmações de M.3, cada uma no seu teste

`tools/tests/test_studio_engine_consistency.py` (módulo novo, 10 testes, banda fast):

| # | Frase da missão | Teste | O que se vê |
|---|---|---|---|
| 1 | A seleção do preset resolve o motor correto | `test_02_o_plano_resolve_o_motor_do_modelo_e_expoe_o_bloqueio` | `plan_batch` de um trabalho `preset.engine.renderer = hyperframes` devolve `video` e `motion` bloqueados com o motivo, `hyperframes` disponível e o plano de imagem normal |
| 2 | O trabalho preserva essa associação | `test_04_o_trabalho_preserva_a_associacao_com_o_motor` | `work.json` reaberto mantém `renderer.adapter` e `preset.engine` idênticos ao criar |
| 3 | A reabertura não altera o motor | `test_05_a_reabertura_nao_altera_o_motor_nem_o_snapshot` | duas leituras + `plan_batch` repetido produzem **o mesmo** `canonical_sha256` do snapshot |
| 4 | A exportação produz a composição esperada | `test_06`/`test_07` | a fila recusa a modalidade de outro motor e, quando aceita, congela o motor e chama a ferramenta correspondente; a normalização não converte escolha explícita em outra (`test_01`), e em trabalho comum a modalidade define o motor sem bloqueio (`test_03`) |
| 5 | O manifesto informa o motor efetivamente utilizado | `test_08`/`test_09` | promoção com manifesto de outro motor ou sem motor é recusada; as **duas formas reais** de manifesto (`renderer.adapter` do `render_hyperframes.py` e `adapter` de topo do `render_pipeline.py`) são aceitas — nenhuma entrega válida atual passa a ser recusada |
| — | legibilidade da recusa | `test_10_as_mensagens_de_recusa_distinguem_os_dois_lados` | a mensagem diz se o problema é o trabalho pedir vídeo com motor HyperFrames ou o inverso, com a ação corretiva |

Limite honesto: **#4 é provado até o ponto em que a fila escolhe e invoca a ferramenta, não até o
pixel**. Nenhuma imagem foi renderizada nesta fase (o driver só autoriza render quando a fase pede,
e a §17 não pede). A equivalência visual entre as duas saídas pertence às fases de homologação
(N/P), onde o render real acontece.

## 5. Gates executados nesta estação

| Gate | Resultado |
|---|---|
| `python -m unittest tools.tests.test_studio_engine_consistency` | 10 testes, 0 falhas, 0 erros (~29 s) |
| `python tools/run_tests.py --fast` | **555 testes · 0 falhas · 0 erros · 3 pulados · 355,6 s · 36 módulos** — `APROVADO` (reexecutado após a correção de limpeza do §6, com o mesmo resultado) |
| `npm run typecheck` e `npm test` (platform) | typecheck sem saída (0) · 1138 · 1131 pass · 0 fail · 7 skipped, idêntico às Fases I, J, K e L |
| `python tools/ci_studio_presets_proof.py` (regressão K/L) | `studio-presets CI HTTP proof ok` · `validateExitCode: 0`, `exportBlock: TENANT_ALLOWLIST`, `environment: ready`, **`guardrailsUnchanged: true`** — o diff toca só fila, painel e testes |
| `npm run --silent content:presets` | 1 preset, identidade `c1efc9a4…`, projeto nativo `not-allowlisted` — inalterado |
| `git diff -- tenants/` | vazio |
| ASCII em `tools/*.py` | `tools/studio_queue.py` reescrito para prosa sem acento (0 linhas não-ASCII), conforme a regra do projeto |

A contagem do contrato de bandas mudou de propósito: o módulo novo entrou em `FAST_MODULES` (cria
Studio em disco e stuba a CLI da platform, sem servidor nem render), então
`test_run_tests.test_31` passa a esperar **fast 36 / smoke 32** e foi renomeado para
`test_31_fast_preserva_36_modulos_e_smoke_32`. É atualização de contrato com a razão datada no
comentário, não afrouxamento de gate.

## 6. Defeito encontrado e corrigido antes do fechamento

A primeira versão do módulo novo coletava `self.work_ids` **sem nunca limpar**. Como `_work` cria
projeto e trabalho pelo `Studio` real (que escreve em `.workspace/studio/works/` e
`.workspace/studio/projects/`, não no diretório temporário do teste), cada execução deixava
42 trabalhos e 42 projetos de teste para trás no runtime da estação — lixo silencioso que a banda
`--fast` não reporta. O `test_studio_queue.py` já fazia esse despejo em `tearDown`; o padrão foi
copiado para `_remove_works`, e a ordem de registro dos `addCleanup` foi ajustada para que o Studio
feche **antes** de a árvore ser removida (`addCleanup` roda em LIFO). Depois da correção: 10 testes
verdes, `--fast` 555/0/0/3 reexecutado, e zero entradas `eng-*` sobrando em `works/` nem em
`projects/`.

Nenhum asserter foi removido nem enfraquecido; a mudança é só limpeza de artefato de teste.

## 7. Superfície tocada nesta fase

| Arquivo | Estado | Papel |
|---|---|---|
| `tools/studio_queue.py` | +154/−13 | `MODALITY_RENDERERS`, `MANIFEST_RENDERERS`, `preset_bound`, `declared_renderer`, `renderer_modality_conflict`, `manifest_renderer`, `renderer_promotion_conflict`, `export_tool_for_modality`; snapshot com motor congelado; bloqueio em `plan_batch`; invariante no executor; recusa de promoção com código |
| `tools/tests/test_studio_engine_consistency.py` | novo (367 linhas, 10 testes) | as cinco confirmações de M.3 mais normalização, trabalho comum e clareza da mensagem |
| `tools/studio/presets.js` | +2 | o painel declara o motor da composição e o motivo do bloqueio |
| `tools/run_tests.py`, `tools/tests/test_run_tests.py` | +1/−0 e +6/−3 | módulo na banda fast e contrato 36/32 |
| `docs/planejamento/R42-FASE-M.md` | novo (174 linhas) | este registro |

Nenhum arquivo de `platform/`, `presets/`, `renderers/`, `tenants/`,
`studio_presets.py` ou `render_*.py` foi alterado: a autoridade do contrato, os guardrails e os
adaptadores de render permanecem exatamente onde as fases anteriores os deixaram. Nenhuma validação,
threshold ou teste existente foi enfraquecido — todas as mudanças adicionam recusa ou registro.

## 8. Pendências declaradas

| ID | Pendência | Dono da decisão |
|---|---|---|
| Allowlist | `c1efc9a4…` continua fora de `tenants/marca-salao/guardrails.json`; acrescentar hash é proibido a esta missão | titular |
| Equivalência visual (M.3 #4 até o pixel) | provado só até a fila escolher a ferramenta; exige render real das duas saídas | Fase N/P |
| Fallback declarado como tal | hoje não há fallback: há recusa. Se um dia se autorizar degradado, ele precisa entrar no snapshot como motor **efetivo** distinto do pedido, com diferença de capacidade no manifesto | R4.3 |
| Modalidade `hyperframes` sem runtime | bloqueio pré-existente por `hyperframes_runtime_ready` / `tenant_hyperframes_ready`, inalterado e ainda a primeira barreira | aceitável |
| R-1 (Fase J §12) | parâmetros e slots vivem nas sub-composições; a parametrização completa só se declara com a prova de render da Fase P | Fase P |
| Consistência com o caminho de exportação direta | a exportação direta (`video_studio.py:2541-2620`) já era dirigida pelo motor do trabalho; não foi unificada por função comum para não tocar a rota de entrega nesta fase | R4.3 |

## 9. Transporte e portabilidade

Nenhum arquivo do projeto **permanece** fora de `<RAIZ>`, mas houve um desvio corrigido durante o
run: um lote de evidências usou `$OLDPWD/../../../.workspace/logs/r42/runs/` como destino e o shell
não tinha `OLDPWD` definido, então os dois arquivos foram criados em
`C:/Users/Usuario/.workspace/logs/r42/runs/` (pasta pessoal do usuário). Ao constatar, os arquivos
foram **movidos** para `<RAIZ>/.workspace/logs/r42/runs/` e a árvore vazia `C:/Users/Usuario/.workspace/`
foi removida; continha apenas esses dois arquivos deste run. As evidências seguintes usaram caminho
absoluto.

Nenhuma captura existe nesta fase (nenhuma prova de navegador foi
executada); os logs de gate ficaram em `<RAIZ>/.workspace/logs/r42/runs/` como
`2026-12-07T0429Z-T-053-M-{unidade,k-regressao,platform-checks,npm-test,fast,fast-2}.txt`, com
`TEMP`/`TMP` dos runs redirecionados para `<RAIZ>/.workspace/tmp/r42-fast/` — o mesmo diretório que
o `mkdtemp` do módulo novo usa por `dir=` explícito, em vez do `%TEMP%` do sistema. O módulo de teste
usa o próprio arquivo para resolver a raiz do repositório e não depende de caminho de máquina.
Exceção de transporte do harness, declarada: arquivos de sessão e de saída de tarefa do próprio
harness permanecem onde ele os cria e não contêm material do projeto.

# Auditoria de QA audiovisual, exportação e resiliência — N-003 CP-07

Data: 2026-12-02. Branch: `codex/n003-operational-readiness` (empilhada sobre a base da
PR #40, head da #40 = `577f63ab`). Escopo: o que os tiers de teste cobrem **de fato** de
exportação de mídia e de comportamento sob falha, e uma cegueira real do gate
`release_audit` quanto à faixa de áudio — medida com arquivo em disco, corrigida e coberta
por teste. Cada número abaixo vem de comando executado nesta estação; evidências brutas em
`<RAIZ>/.workspace/logs/n003/` (fora do Git).

## 1. Inventário medido dos três tiers

`tools/run_tests.py` classifica módulos, não testes. As listas são contrato
(`tools/run_tests.py:61-121`): `FAST_MODULES` tem 32 nomes, `RENDER_MODULES` tem 24, e
`SMOKE_MODULES` é **derivada** — `FAST_MODULES` menos os 4 `HEAVY_CONTRACT_MODULES`
(`test_release_audit`, `test_studio_mcp`, `test_studio_connections`, `test_editorial_qa`),
ou seja 28. A derivação é a garantia de que smoke nunca diverge do fast por edição manual.

| Tier | Módulos | Testes | Falhas | Ignorados | Duração | Arquivo de evidência |
| --- | --- | --- | --- | --- | --- | --- |
| `--smoke` | 28 | 438 | 0 | 1 | 98,6 s | `baseline-smoke.json` |
| `--fast` (baseline, antes das correções N-003) | 32 | 490 | 0 | 2 | 246,2 s | `baseline-fast.json` |
| `--fast` (depois das correções CP-02/04/05) | 32 | 506 | 0 | 1 | 335,7 s | `CP-02b-fast-after-fixes.json` |
| `--fast` (estado final, mesmo código) | 32 | **508** | 0 | 1 | 336,0 s | `CP-07d-fast-final.json` |
| `--render` | 24 | 365 | **1** (§6: ambiental, causada pelo meu próprio probe no Studio) | 2 | 2.552,6 s | `CP-07-render-after-fixes.json` |

Três leituras honestas dessa tabela:

- **O total de testes não é contrato; a contagem de módulos é.** A variação 490 → 506 é
  soma de (a) travessas novas desta missão (`test_release_audit.test_07b`,
  `test_tenant_contracts.test_10`, asserções da matriz de responsividade) e (b) subTest
  dinâmico — `tools/tests/test_publish_pack.py:144` itera sobre os pacotes encontrados em
  disco. Duas execuções do mesmo SHA podem reportar totais diferentes; por isso o gate
  checa módulos e falhas, e o total é informativo.
- **`skipped` nunca é zero.** Um skip é estrutural (caminho que depende de estado de outra
  estação), não um defeito a esconder. Registrar o número é o que permite perceber se ele
  cresceu.
- **Nenhum workflow de CI chama `run_tests.py --render`.** A cobertura de render no CI vem
  de outro mecanismo: `.github/workflows/local-render-validation.yml:163-176` roda
  `python -m unittest` sobre **todos** os `tools/tests/test*.py` com `REQUIRE_RENDER=1`.
  O mesmo workflow ainda roda um conjunto nomeado de 24 módulos (`:139-152`) e
  `python tools/release_audit.py --strict --json` (`:153`).

## 2. O `REQUIRE_RENDER` e o risco de verde por omissão

Os testes de mídia tratam FFmpeg ausente como **skip** e só falham se
`REQUIRE_RENDER=1`: `tools/tests/test_produce_video.py:53` e
`tools/tests/test_multi_format.py:31` definem a flag a partir do ambiente e, nos pontos de
render, levantam `AssertionError('REQUIRE_RENDER=1 mas FFmpeg/FFprobe ausentes')`
(`test_produce_video.py:209,256`, `test_multi_format.py:242,343,515,626`,
`test_produce_carousel.py:124`, `test_campaign_proof.py:218`,
`test_campaign_studio_e2e.py:178`).

Fato medido: **`tools/run_tests.py` nunca define nem encaminha `REQUIRE_RENDER`** — a busca
por `REQUIRE_RENDER`/`environ` em `tools/run_tests.py` não retorna nenhuma ocorrência.
Consequência: `python tools/run_tests.py --render` numa estação sem FFmpeg acessível pode
terminar `ok: true` com a exportação real ignorada. O CI não tem esse problema porque fixa a
flag no passo; o gate local, sim.

Isso é um achado, não uma correção desta janela: mudar `--render` para impor
`REQUIRE_RENDER=1` faria o tier **falhar** (em vez de pular) em estações sem mídia, o que é
uma mudança de semântica do contrato de gate e afeta `test_run_tests.py`. Registrado em
[contexto/PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md). A mitigação prática imediata
é a que está documentada em `docs/governanca/CI-E-PRS.md`: evidência de exportação é da
estação, e o JSON do tier precisa ser lido com o campo `skipped` à vista — não só o
`ok: true`.

## 3. Cegueira medida: o `release_audit` não media o áudio do arquivo

Domínio 2 (`entregas_video`) conferia **a declaração do manifesto contra a política do
tenant**, não o MP4. Com `guardrails.allowAudioTrack` e
`artifacts.video.ffprobe.audioStreams` presentes e autoconsistentes, o gate aprovava — mesmo
se o arquivo em disco tivesse uma faixa de áudio. Reproduzido com mídia real
(`CP-07-audio-blindspot.txt`):

| Caso | Faixas de áudio reais no MP4 | `audioStreams` declarado | Problemas reportados (antes) |
| --- | --- | --- | --- |
| A | 0 | 0 | nenhum |
| B | **1** | 0 (hash do manifesto conferindo) | **nenhum** |

Conclusão registrada na evidência: *"o release_audit NAO detecta faixa de audio no arquivo"*.
O caso B é exatamente a regressão que a regra VIDEO CLEAN (MKT-VIDEO-002: exportar `-an`, sem
faixa) precisa impedir: um `preset_runner` ou um `--audio` mal usado produziria um MP4 com
trilha que continuaria "aprovado" pelo gate de release, porque a única fonte de verdade era o
campo escrito pelo próprio render.

## 4. Correção: medir no arquivo, avisar quando não dá para medir

`tools/release_audit.py` ganhou `_measured_audio_streams(path)` e o `_check_audio_policy`
passou a receber o caminho do MP4 da entrega (`VIDEO_NAME_TEMPLATE`/`DELIVERY_ROOT`,
`tools/release_audit.py:67-68`), resolver por `render_local.fs_path` (prefixo `\\?\` para
caminhos longos no Windows) e comparar:

| Situação | Resultado novo |
| --- | --- |
| MP4 mudo, declaração 0 | nenhum problema |
| MP4 com faixa, declaração divergente | **`error` `AUDIO_DECLARADO_DIVERGE_DO_ARQUIVO`** (com a contagem medida e o nome do arquivo na mensagem) |
| MP4 presente e ffprobe indisponível na estação | **`warning` `AUDIO_NAO_MEDIDO`** (motivo na mensagem; não reprova no modo normal) |
| MP4 ausente (caso do CI, que não versiona mídia) | nenhum problema — comportamento preservado |

Os três blocos originais (`FFPROBE_AUDIO_AUSENTE`, `POLITICA_AUDIO_DESCUMPRIDA` nas duas
direções) continuam intactos: a medição é **aditiva** à checagem de declaração. Verificado na
estação (`CP-07-audio-check-after-fix.txt`) com um MP4 de 1 faixa silenciosa e hash correto no
manifesto — o caso que antes passava agora reprova com erro.

Neutralidade no repositório real, antes e depois da mudança (mesma raiz, mesma passada):
`CP-07-release-audit-BEFORE.txt` e `CP-07-release-audit-after-audio-probe.txt` são
**idênticos** — `ok: false`, 8 erros `MIDIA_ORFA` e 84 avisos `MIDIA_AUSENTE`. A corrida do
fechamento sobre a árvore final (`CP-07h-release-audit.json`, §9) repete o mesmo SHA-256 dos
dois. Os MP4s das
entregas versionadas não estão em disco nesta estação, então o caminho novo não dispara, que é
o esperado: o gate continua sem fabricar problema por mídia local ausente
(`docs/arquitetura-fabrica.md`, §2.8, "Mídia local da estação não é defeito").

A fonte canônica foi atualizada na mesma entrega: `docs/arquitetura-fabrica.md:161` (domínio 2
agora declara a medição no arquivo e o erro novo) e `:168` (aviso `AUDIO_NAO_MEDIDO` listado
entre os que reprovam apenas com `--strict`).

## 5. Cobertura de teste da correção (determinística, sem depender de FFmpeg no CI)

`tools/tests/test_release_audit.py::test_07b_audio_declaration_is_measured_against_the_file`
 monkeypatcha `release_audit._measured_audio_streams` em vez de chamar `ffprobe`, para que o
 teste vala em qualquer estação e em qualquer sistema do matrix:

| Cenário forçado | Asserção |
| --- | --- |
| medição = 1, manifesto = 0, arquivo em disco, hash conferindo | exatamente `["AUDIO_DECLARADO_DIVERGE_DO_ARQUIVO"]`, severidade `error` |
| medição = 0, manifesto = 0 | `problems == []` |
| medição = texto ("ffprobe indisponível") | exatamente `["AUDIO_NAO_MEDIDO"]`, severidade `warning` |
| arquivo ausente | `problems == []` **e** o stub é um lambda que chama `self.fail("sondou arquivo ausente")` — prova de que o gate não sonda o que não existe |

Módulo isolado: `Ran 27 tests in 96,947 s / OK`. A asserção usa lista exata de códigos, então
um problema novo no domínio 2 do manifesto não passa despercebido por trás de um
`assertIn`.

## 6. Tier `--render` — resultado

`python tools/run_tests.py --render --json` nesta estação, após as correções da missão
(`CP-07-render-after-fixes.json`, 24 módulos — o contrato do tier):

| Campo | Valor |
| --- | --- |
| `ok` | **`false`** |
| total / aprovados | 365 / 362 |
| falhas / erros / ignorados | **1** / 0 / 2 |
| `durationSeconds` | 2.552,6 (≈ 42,5 min) |
| `returncode` do worker | 1 |
| `archivesGuard` | `filesBefore: 0`, `restored: []`, `discarded: []`, `ok: true` |

Os 24 módulos batem com o contrato de `docs/governanca/CI-E-PRS.md`; `archivesGuard`
`filesBefore: 0` confirma §8 — esta worktree não tem archives, então nada havia a preservar.

### A falha é ambiental, e a causa sou eu

`test_05_concurrent_edit_detection` (`tools/tests/test_studio_templates.py:375-399`). A última
asserção do teste é `assertEqual(studio.get_templates()['templates'], [])` (`:399`), e o
`AssertionError` devolve três registros que não pertencem ao teste — o primeiro é
`{"id": "modelo-probe-732b", "sourceWorkId": "probe-responsive-01",
"createdAt": "2026-12-02T03:50:26Z", …}`.

Esses três templates e o work `probe-responsive-01` foram criados **por mim** entre 00:40 e
00:50 desta estação, quando operei o Studio pelo Chromium para medir os quatro defeitos de
layout da auditoria de responsividade. O `tearDown` do módulo
(`tools/tests/test_studio_templates.py:66-80`) remove por ID listagem o que **ele** criou; não
remove nada de uma sessão manual anterior. Ou seja: produto inalterado, estado de disco
contaminado pelo operador.

O achado útil que sai daqui é estrutural e vale para além deste teste: o Video Studio usa
**uma loja por estação** (`<RAIZ>/.workspace/studio/{works,templates,template-creations}`), e
pelo menos uma assersção do gate depende dela vazia. Homologar uma campanha ou clicar no Studio
na mesma worktree entre duas execuções de `--render` pinta este módulo de vermelho sem que
haja regressão. É a mesma família do "estado em disco" registrado em
[AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md](AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md)
§6, aqui com prova em vermelho real em vez de contagem instável.

### Reexecução dirigida depois da limpeza

Removidos os quatro diretórios do probe (`works/probe-responsive-01` e os três
`templates/modelo-probe*` — nada versionado, tudo sob `<RAIZ>/.workspace/`), o módulo isolado foi
reexecutado com verbosidade (`CP-07b-templates-rerun.txt`):

```
test_01_capture_revisions_immutability_and_instantiation ... ok
test_02_plan_no_files_overrides_idempotency_and_resume ... ok
test_03_collisions_missing_media_allowlist_and_project_scope ... ok
test_04_duplicate_and_restart_recovery ... ok
test_05_concurrent_edit_detection ... ok
test_06_variation_queue_export_review_and_zip ... ok
Ran 6 tests in 69,451 s
OK
```

Seis testes, zero falha, **zero skip** neste módulo — o que também remove `test_studio_templates`
da lista de candidatos aos 2 ignorados do tier.

### Os dois ignorados

O formato do gate registra `skipped` por grupo, **sem nomes** — a reexecução dirigida é o que
permite atribuir. Os 13 pontos de `skipTest(` do tier estão em sete módulos
(`test_campaign_proof` 1, `test_campaign_studio_e2e` 1, `test_queue_process_restart` 2,
`test_studio_preflight` 3, `test_studio_queue` 4, `test_studio_templates` 1,
`test_video_studio` 1); o §6 acima **descarta** `test_studio_templates`, que reexecitou com zero
skip.

**Um dos dois está atribuído.** `test_video_studio.test_inventory_rejects_escape_absolute_and_symlink`
skipa na estação porque criar symlink exige privilégio no Windows:

```
... skipped "symlink indisponivel nesta estacao: [WinError 1314] O cliente não tem o
privilégio necessário: '…\.workspace\tmp\t_studio\native-test_inventory_rejects_escape_absolute_and_symlink-18248\outside.txt'
-> '…\native\escape.txt'"
```

É um skip legítimo de plataforma (a asserção de fuga por symlink precisa de dev mode ou admin no
Windows); não é o tipo de skip que esconde exportação, porque o teste **não** renderiza.

**O segundo não se reproduziu.** Reexecutei os seis módulos candidatos que restavam, já com os
artefatos do probe removidos (`CP-07c-skip-attribution.txt`: `test_campaign_proof`,
`test_campaign_studio_e2e`, `test_queue_process_restart`, `test_studio_preflight`,
`test_studio_queue`, `test_video_studio` → `Ran 82 tests in 762,6 s`, `OK (skipped=1)`), e
apareceu **um** skip, não dois. As hipóteses são duas, e nenhuma delas se decide sem nova execução
completa do tier: (a) o outro skip
era efeito da mesma contaminação que produziu a falha — um teste que pula quando encontra estado
inesperado na loja do Studio, condição que sumiu com a limpeza; (b) o skip depende do estado de
`archives`/mídia e oscilou entre as duas janelas. O que a evidência sustenta hoje é o número do
tier (2) e a atribuição de **um** deles; a reexecução limpa do tier completo fecha a conta.

Nenhum skip é guardado por `REQUIRE_RENDER` que explique os dois em silêncio: §2 mostra que
`tools/run_tests.py` não exporta a flag, então um skip aqui é decisão do teste (ferramenta ausente
ou estado de disco), não do runner. Não afirmei nomes antes de vê-los na saída verbosa.

## 7. Resiliência de exportação observada

A cadeia de exportação falha **alto e sem parcial** quando a entrada é inválida, o que foi
verificado por comando direto (não por leitura). Pedido de motion com um asset inexistente
(`CP-05-produce-missing-asset.json`):

```
"overallStatus": "partial"
"profiles": [{ "status": "failed", "failureCode": null, "errors": [],
               "error": "asset nao encontrado: .workspace/tmp/motion-demo/assets/multitrack-hub/agenda.png" }]
```

O comportamento é correto no essencial: o perfil falha, o índice é gravado como `partial`,
nenhum MP4 é emitido, e a mensagem diz qual arquivo faltou. A lacuna é a **representação
máquina**: `failureCode` vem `null` nesse caminho. `tools/produce_video.py:390-398`
(`failed_result`) copia `profile.get('failureCode')`, e no caminho de exceção
(`tools/produce_video.py:689-698`) o `profile` nunca recebeu um código — a razão da falha só
existe como string humana em `error`. O resumo do CLI já contorna (`:728` imprime
`failureCode or error`), mas um consumidor do JSON (portal de revisão, relatórios de release,
automação) que agrupe por `failureCode` vê nulo.

Nada no repositório trava esse `null`: as asserções existentes sobre `failureCode`
(`test_produce_video.py:345`, `test_multi_format.py:235,451`, `test_render_local.py:175-215`,
`test_video_studio.py:1821`) cobrem códigos vindos de validação de contrato, não deste caminho
de exceção. Corrigir é pequeno (mapear tipo de exceção → código estável) e **exigiria**
reexecutar o tier de render para manter a evidência desta seção válida; por isso ficou como
pendência registrada, não como mudança nesta janela.

## 8. Limites do que foi provado

- A correção do áudio prova **divergência declarada × arquivo** para o MP4 da entrega
  (`<slug>.mp4` sob `02-reels-shorts/deliveries/`). Derivados e mídias de archive continuam
  sem medição de faixa — o domínio 4 confere hash e presença, não `audioStreams`.
- A medição depende do ffprobe portátil (`build_video.probe_media`), com timeout de 20 s e
  dois motivos de indisponibilidade distintos no aviso (módulo não importável × sondagem
  falha). Uma estação sem ffprobe **não** é reprovada: recebe aviso e, em `--strict`, reprova.
- O gate local `--render` sem `REQUIRE_RENDER=1` não prova sozinho que houve exportação real;
  a prova é o JSON lido com `skipped` e os arquivos gerados (§2, §6).
- `tests/e2e` não tinham sido reexecutados quando este limite foi escrito; a reexecução saiu
  em §9. A evidência do workflow (`local-render-validation.yml:157-161`) continua sendo a
  fonte para o que roda no CI, e §9 é a prova desta estação.
- Claims editoriais, aprovação de conteúdo e publicação seguem fora de escopo: nada nesta
  auditoria autoriza publicar ou agendar.

## 9. Reexecução no estado final da árvore

Depois das correções e da limpeza do §6, os gates foram reexecutados sobre a mesma árvore de
trabalho. Os números abaixo substituem os transitórios do §1 quando divergirem.

| Comando | Resultado literal | Evidência |
| --- | --- | --- |
| `python tools/run_tests.py --fast --json` | 32 módulos, `total: 508`, `passed: 507`, `failed: 0`, `errors: 0`, `skipped: 1`, `durationSeconds: 336.014`, **`ok: true`** | `CP-07d-fast-final.json` |
| `python tools/release_check.py --skip-ts --json` | **`ok: false`**, `totalGates: 9`, `passedGates: 4` (higiene_git `ok` · typescript `skipped` · tenant_validator `ok` · editorial_qa `ok` · workspace_doctor **`fail`**) — a cadeia aborta no 5º gate e não executa 6–9 | `CP-07e-release-check-final.json` |
| `python tools/workspace_doctor.py --check --json` | `ok: false`, 8 erros / 86 avisos. Arquivos: `ffmpeg ok`, **`archives fail`** (8 × `MIDIA_ORFA` + 84 × `MIDIA_AUSENTE`), `worktrees warn` (`WORKTREE_ORFA` em `salao02-identidades`, `ARQUIVOS_NAO_RASTREADOS` = os dois documentos desta missão antes do commit), `tmp ok` | `CP-07g-workspace-doctor.json` |
| `python tools/release_audit.py --strict --json` | `ok: false`, domínios 6 `ok` / 1 `warn` / 1 `fail`; tenants 5/5 válidos; 14 campanhas com `deliveriesFailed: 0`, `packagesFailed: 0`, `derivativesFailed: 0`. Falha em `higiene_git` (8 × `MIDIA_ORFA`), aviso em `derivados_multiformato` (84 × `MIDIA_AUSENTE`); **`entregas_video` = `ok`, zero problemas** | `CP-07h-release-audit.json` |
| `python -m unittest discover -s tests/e2e -v` | `Ran 5 tests in 34.304s` / `OK` | `CP-07f-e2e.txt` |

Leituras que esses números sustentam:

- **O `release_audit --strict` da árvore final é byte-idêntico ao do baseline e ao do
  pós-correção de áudio.** Os três arquivos (`CP-07-release-audit-BEFORE.txt`,
  `CP-07-release-audit-after-audio-probe.txt`, `CP-07h-release-audit.json`) compartilham o
  SHA-256 `e14cb4a5598c937d07088a9c8626bbd156ec2162ac0cf534e2c81a9e4b88fab6`. A correção do
  §4 é neutra sobre o repositório real, e a única falha (`higiene_git` × `MIDIA_ORFA`) é o
  estado de `archives` desta estação — o mesmo achado auditado em
  [AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md](AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md),
  não uma regressão desta missão.
- **`workspace_doctor` é escopado à estação, não ao worktree.** O JSON traz `mainRoot` resolvendo
  para `<RAIZ>` da estação (o checkout principal) e `workspaceRoot` dentro dela: os 8 erros vêm de
  `.workspace/archives/operacao-resultado-23/...` da raiz principal,
  pasta que o checkout da missão não versiona nem altera. Por isso o `release_check --skip-ts`
  não pode terminar verde aqui **sem autorização para mexer nas mídias órfãs** — que a missão
  proíbe. É falha de ambiente/documentada em [contexto/ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md),
  e o gates 6–9 foram executados individualmente para não deixar o fechamento sem evidência.
- **Os gates 6–9, executados um a um porque a cadeia aborta no 5º.** Gate 6
  `release_audit --strict` (acima: `ok: false` só pelo `MIDIA_ORFA` de estação); gate 7
  `publish_bundler.py verify --all --json` → `{"ok": true, "autoPublish": false,
  "checkedCount": 0}` (`CP-07i-bundling.json`) — verde **vazio**, porque o domínio varre
  `.workspace/bundles/` da estação e o próprio código declara "estação sem bundles é
  considerada `ok`" (`tools/publish_bundler.py:594`, `:632-635`); gate 8 = o `--fast` acima;
  gate 9 = o comando exato do gate (`python -m unittest discover -s tests/e2e -v`), com
  `Ran 5 tests in 34.304s` / `OK`. No E2E a própria saída registra `release_audit:8/8 strict`
  com a mídia gerada em memória — o gate passa quando tem o que verificar; falha na estação
  porque falta mídia local, que é o caso esperado (§4, `docs/arquitetura-fabrica.md` §2.8).
- **`checkedCount: 0` é o mesmo tipo de verde por omissão do §2.** O gate 7 não provou nada
  sobre empacotamento nesta estação; provou apenas que não há bundle quebrado em disco. A
  cobertura real do empacotamento vem dos testes (`test_publish_pack.py`, dentro do `--fast`)
  e do CI. Registrar o zero é o que impede ler `ok: true` como "empacotamento verificado".

- **`--fast` subiu de 506 para 508 casos mantendo `ok: true` e um único skip** (o symlink do
  §6). O skip não cresceu, que é o que o §1 pedia para acompanhar.

## 10. Correção do falso positivo do tier `--render` e resposta sobre o gate 7

Depois do primeiro rascunho desta PR, o fechamento voltou aos dois pontos que o §9 deixou como
limitação: a falha do tier pesado e o `checkedCount: 0`. Um deles virou código; o outro não, e a
razão é registrada abaixo.

**A falha era acoplamento do teste ao estado da estação, não o probe.** O diff literal da asserção
em `CP-07-render-after-fixes.json` (`failureNames: ['test_05_concurrent_edit_detection (test_studio_templates…)']`)
mostra o entrypoint rejeitado: `{'id': 'modelo-probe-732b', 'project': 'platform/examples/projects/marca-salao-social.project.json', 'sourceWorkId': 'probe-responsive-01', …}` —
sobras do probe de responsividade do §CP-04. Limpar as sobras faz o teste voltar, mas deixa o
defeito de porta: `tools/tests/test_studio_templates.py:399` comparava **o depósito inteiro** da
estação com `[]`. Qualquer uso manual do Studio entre duas execuções reprovaria o gate sem
regressão de produto, e o `tearDown` (`:66-80`) só remove os IDs que o próprio teste registrou.

Correção aplicada na asserção, mantendo as duas propriedades que o teste existe para provar:

- `studio.get_templates(project=project)['templates'] == []` — o escopo em que a revisão promovida
  existiria: `capture_work_snapshot` grava `project` a partir de `work['project']`
  (`tools/studio_templates.py:104`) e `list_templates` filtra exatamente por esse campo
  (`tools/studio_templates.py:191`), exposto por `Studio.get_templates(project=None)`
  (`tools/video_studio.py:2325`).
- o conjunto ordenado de IDs do depósito **inalterado** do início do teste para o fim — pega
  promoção com projeto errado ou ausente, que o escopo por projeto não veria.

Nenhuma asserção foi removida nem relaxada: com o depósito limpo, as duas condições equivalem à
`== []` original, e a segunda cobre o caso em que a primeira não olha. Prova de que o acoplamento
sumiu, medida (não deduzida): plantei um template decoy `modelo-decoy-sonda` em
`.workspace/studio/templates/` — com ele presente a forma antiga reprovaria, porque
`list_templates` devolve `['modelo-decoy-sonda']` — e `test_05` passou mesmo assim
(`Ran 1 test in 7,300s / OK`). Depósito limpo, módulo inteiro: `Ran 6 tests in 71,648s / OK`, zero
skip. O decoy foi removido depois (`resta: []`), dentro de `<RAIZ>/.workspace/`.

**Efeito colateral investigado e descartado.** Como o FFmpeg desta estação não está no PATH
(`command -v ffmpeg` → ausente) e `build_video.get_ffmpeg()` resolve
`<raiz principal>/.workspace/tools/ffmpeg/ffmpeg.exe`, verifiquei se algum módulo do tier pulava
por usar só `shutil.which`. Não: `tools/tests/test_render_local.py:55-58` já aceita o diretório
portátil como alternativa, então a hipótese de "skip falso por PATH" não se confirmou. O skip de
symlink do §6 continua sendo o único attributable a privilégio de Windows.

**Gate 7: por que `checkedCount: 0` não virou código.** A causa é medida —
`.workspace/bundles/` não existe nem no checkout da missão nem na raiz principal (`ls` falha nos
dois caminhos), e o domínio varre só esse diretório. Não alterei o comportamento por três razões:

1. é contrato deliberado e testado: `tools/tests/test_publish_bundler.py:334`
   (`test_10_verify_all_estacao_vazia_ok`) asserta `ok: true`, `checkedCount: 0`, `bundles: []`
   **e `problems: []`**. Injetar um aviso no caso vazio contradiria um teste existente — o mesmo
   tipo de mudança de semântica de gate que o item 1 de
   [PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md) deixa para decisão do titular.
2. a correção do empacotamento **é** provada por teste, com mídia real em memória:
   `test_11_verify_all_bundle_valido_e_cli` confere `checkedCount: 1` e o `bundleSha256` batendo com
   o do `pack`, e `test_12_verify_all_bundle_adulterado_reprova_e_cli_exit_1` adultera o ZIP e exige
   `HASH_DIVERGENTE` com `returncode` 1 no CLI. Os dois rodam no tier `--fast`
   (`tools/run_tests.py:77` lista `test_publish_pack`, e `test_publish_bundler` está no mesmo tier).
3. o gate já expõe o zero onde ele aparece: `tools/release_check.py:313-314` copia `checkedCount`
   para o resumo do gate, então a evidência do PR mostra a cobertura em vez de escondê-la.

Conclusão honesta: `checkedCount: 0` **não** invalida a evidência desta PR, mas **não** é evidência
de empacotamento nesta estação. Quem ler o gate 7 verde precisa ler o zero junto. Falta ao
fechamento uma execução com bundle real em disco (o `pack` de uma campanha aprovada), o que depende
da aprovação humana das campanhas — ver
[NS-001](NS-001-PRONTIDAO-COMERCIAL.md) §10 — e não de código.

## 11. Tier `--render` reexecutado no head `86157c5`: verde, e a conta dos skips

A §6 deixou o tier com **uma falha** e a promessa de que "a reexecução limpa do tier completo fecha
a conta". Ela correu, do início ao fim, no head `86157c5` (o da asserção escopada), e o resultado é
este — lido do **JSON final**, não da existência do processo:

```
python tools/run_tests.py --render --json   (CP-07l-render-86157c5.json)
render: 365 testes · 0 falhas · 0 erros · 2 ignorados · 2596,383 s · 24 módulos
ok: true · archivesGuard: filesBefore 0, restored [], discarded []
```

`Ran 365 tests in 2595.509s` / `OK (skipped=2)` no stderr do worker. A falha de `test_studio_templates.test_05`
não reapareceu, o que confirma a leitura da §10: era **autocontaminação da loja do Studio**, não
regressão de produto. A duração subiu de 2.552,6 s para 2.596,4 s (+1,7%) na mesma estação, com o
`--smoke` e o `--fast` rodando em janelas sobrepostas — variação de CPU, não do suite.

**O que este número não cobre.** `6e8c125` (o teto do CI) é o head atual; ele não toca nenhum módulo
de `RENDER_MODULES` — `git diff --name-only 86157c5..6e8c125` devolve
`.github/workflows/local-render-validation.yml`, `tools/run_tests.py`,
`tools/tests/test_ci_workflows.py` e `tools/tests/test_run_tests.py`, nenhum dos 24 módulos do tier.
A medição acima vale para o tier render do head final; o tier **não** foi reexecutado depois de
`6e8c125`, e esta auditoria não afirma que foi.

**Os dois ignorados, fechados por nome.** O runner registra `skipped` por grupo sem nomes
(`tools/run_tests.py`: `_worker` só conta `result.skipped`), então a atribuição vem de reexecução
dirigida com stderr em arquivo. A reexecução dos sete módulos que chamam `skipTest(`
(`CP-07n-skip-attribution2.err`, os mesmos 7 do §6, agora com o depósito do Studio limpo) terminou
com:

```
Ran 88 tests in 833.469s
OK (skipped=1)
```

…e o skip impresso é o de sempre:

```
test_inventory_rejects_escape_absolute_and_symlink (test_video_studio.StudioNativeProjectTest...) ...
skipped "symlink indisponivel nesta estacao: [WinError 1314] O cliente não tem o privilégio necessário:
'.workspace/tmp/t_studio/native-...-18220/outside.txt' -> '.../native/escape.txt'"
```

Ou seja: **um** dos dois vem dos módulos de `skipTest(`. O outro **não** estava ali — veio dos
guards de **decorador**, que só existem em tempo de importação. Varrendo os 24 módulos do tier por
`skipIf|skipUnless|@unittest.skip|addSkip|skipTest`, os candidatos com decorador são quatro, e três
deles estão satisfeitos nesta estação (avaliados por importação direta, não por inferência):
`test_render_local` (`HAS_FFMPEG True`, `HAS_BRIDGE True`), `test_editorial_compose_render`
(`HAS_FFMPEG True`) e `test_studio_video_api` (`_tools_available() True`). O quarto é o caso:

```
python -m unittest -v test_factory_cli.FactoryCliTest.test_02_render_filtered_by_tenant_and_campaign_writes_report
skipped 'ffmpeg/ffprobe indisponiveis nesta estacao; render binario nao executavel'
Ran 1 test in 0.007s
```

**Causa, e ela é assimétrica.** `tools/tests/test_factory_cli.py:95-98` guarda o teste com
`shutil.which("ffmpeg") and shutil.which("ffprobe")` **apenas**. Os módulos vizinhos têm fallback
explícito para o FFmpeg portátil da raiz — `test_render_local.py:55` e
`test_editorial_compose_render.py:48` são
`bool(shutil.which(...)) or all(os.path.isfile(os.path.join(FFMPEG_DIR, nome)))`, com
`FFMPEG_DIR = <RAIZ>/.workspace/tools/ffmpeg`. Nesta estação o binário portátil existe
(`test_render_local.HAS_FFMPEG` é `True` por esse fallback), mas `ffmpeg` não está no `PATH` do
processo do runner — `shutil.which("ffmpeg")` devolve `None`. Logo o skip de `test_factory_cli.test_02`
é **falta de paridade entre guards de teste**, não ausência de ferramenta. Não apliquei a
paridade aqui porque ela faria o tier passar a **executar render binário** onde hoje não
executa: muda o que o gate cobre e o seu tempo, e exigiria reexecução do tier pesado para manter a
evidência desta seção válida. Está registrado como pendência técnica com a linha exata
([PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md) item 9).

Com isso o número 2 da tabela fica explicado por nome, duas vezes, com o motivo literal: um por
privilégio de symlink (estado da estação) e um por guard de PATH sem fallback de diretório portável
(assimetria de teste). Nenhum dos dois é ocultação de falha, e nenhum foi contado como aprovado.

## 12. O teto de 45 min que cancelava o próprio gate — defeito desta pilha

**Como apareceu.** Ao conferir os checks do head publicado, o tier pesado do CI não estava vermelho
por teste: estava **cancelado**. A API (rota e método em
[CI-E-PRS.md](../governanca/CI-E-PRS.md) §7.10) devolve, para `86157c5`, dois check runs
`conclusion: cancelled` com a annotation literal

```
The job has exceeded the maximum execution time of 45m0s
```

e, para `ebc07da`, o mesmo fim no Windows (45m13s) com o Ubuntu passando por **3 minutos** de folga
(41m38s). A base `577f63ab` — antes do teto — mede o mesmo job em **69m50s** (push) e **70m29s**
(pull_request), ambos `success`. Ou seja: o gate mais pesado do repositório leva ~70 min, e o teto
colocado nele pela `3002bca` desta PR era 45. Isso não é o sistema protegendo de job pendurado; é
vermelho programado, e a autoria é desta pilha.

**Cadeia do achado, sem presumir.** `git blame -L 48,52 .github/workflows/local-render-validation.yml`
→ `3002bca`; o comentário do mesmo bloco pede teto "acima do tempo medido", e o valor escolhido
contradiz o próprio comentário. A correção é `timeout-minutes: 90` (`6e8c125`), ≈ 20 min acima do
pior caso medido, com a evidência no comentário do arquivo. Os outros cinco tetos foram conferidos
contra a mesma tabela: HyperFrames 45 com 8m53s medidos, Astryx 20 com 4m17s, platform 30 com 0m54s,
Temporal 15 e `video-preview` 15 sem histórico de execução. Só o do render estava errado.

**Regressão, não só comentário.** `tools/tests/test_ci_workflows.py` (tier `--fast`) trava quatro
invariantes: todo job declara `timeout-minutes`, todo workflow declara `permissions:`, o teto do
render fica **acima do piso medido** e o valor é inteiro positivo. Parser textual do YAML, porque a
estação não tem PyYAML. Classificar o módulo em `FAST_MODULES` moveu a contagem travada de
`test_run_tests.py::test_31` para fast 33 / smoke 29, pelo mesmo motivo datado que já estava no
comentário do teste quando `test_studio_readiness` entrou.

**Prova de que a regressão pega.** Com o valor errado de volta (`45` no lugar de `90`), o módulo
fecha `FAILED (failures=1)` com `45 not greater than or equal to 90`; com `90`, `OK`. Sem essa
prova, um teste de teto é só um número espelhado em dois arquivos. `--smoke` reexecutado depois da
mudança: 443 casos, 442 aprovados, 0 falhas, 1 skip, 123,403 s, `ok: true`
(`CP-07m-smoke-after-ci-test.json`).

**Aprendizado registrado para a fila de CI.** Igualar `timeout-minutes` em todos os workflows, como
a `3002bca` fez, é uma mudança **de valor por arquivo**, não de política: o teto precisa vir da
duração medida daquele job, e um lote que aplica um número uniforme a gates de naturezas diferentes
vai cancelar o mais pesado deles. A varredura ficou travada por teste exatamente para não depender de
memória de quem editou o quê.

## 13. Tier leve reexecutado no head final `6e8c125`, e a cobertura que o CI não deu

O tier que cobre o conteúdo de `6e8c125` é o leve, e ele foi reexecutado **no próprio head**, com o
processo já encerrado e o número lido do JSON final (`CP-07o-fast-6e8c125.json`):

```
mode: fast · módulos: 33 · total: 512 · passed: 511 · failed: 0 · errors: 0 · skipped: 1
durationSeconds: 346.952 · ok: true
archivesGuard: filesBefore 0, restored [], discarded []
Ran 512 tests in 346.135s
OK (skipped=1)
```

A diferença de contagem em relação a `86157c5` (508 → 512) é o módulo `test_ci_workflows`, cujos 4
invariantes entraram no tier — não é teste de produto adicional. O skip continua **um só**, o mesmo
de `ebc07da` e `86157c5`: os três artefatos reportam `skipped: 1` com conjuntos de módulos
diferentes, então nada novo foi silenciado. **A identidade nominal desse skip não apurei**, e o
motivo é estrutural: `results[*]` do JSON tem `failureNames` mas não contraparte para skips, e o
`_worker` conta `len(result.skipped)`. É a pendência técnica nº 8 da fila
([PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md)).

**O tier pesado não foi reexecutado em `6e8c125`.** Os quatro arquivos que diferem de `86157c5` são
`.github/workflows/local-render-validation.yml`, `tools/run_tests.py` e dois testes que não pertencem
ao `RENDER_MODULES`; reexecutar ~45 minutos para cobrir um teste de workflow não geraria evidência
proporcional. A conta do tier pesado permanece a de `86157c5` (§11), e isso está declarado como
limite, não como aprovado.

**O que o CI desta estação não verificou nestes dois commits.** Na API, `86157c5` e `6e8c125` têm
**um** workflow run cada (`push`, render), enquanto `ebc07da` tem três (render + Astryx +
contratos de `platform/`). A causa é o filtro `on.push.paths` avaliado sobre os commits do push, não
falha nem skip: `platform-validation.yml` observa só `platform/**`, `studio-frontend-ci.yml` uma
lista estreita de arquivos do Studio, e `hyperframes-validation.yml` não tem `push`. Consequência
honesta para esta auditoria: **a validação de navegador e de contratos para os dois últimos commits
veio desta estação (tier leve), não do runner.** Detalhamento em
[CI-E-PRS.md](../governanca/CI-E-PRS.md) §7.11.

**Co-tenância da worktree no fechamento (limitação ambiental, não de produto).** Entre 09:11 e
09:14 (UTC−3) de 02/12/2026, outra sessão alterou sem commitar 11 arquivos de `tools/` nesta
worktree: `editorial_qa.py`, `factory_cli.py`, `preset_runner.py`, `publish_pack.py`,
`release_audit.py`, `tenant_validator.py`, `tests/test_editorial_qa.py`, `tests/test_factory_cli.py`,
`tests/test_preset_runner.py`, `tests/test_publish_pack.py` e `tests/test_release_audit.py` —
semântica de faixa de áudio, fora do escopo da N-003. Essas edições foram preservadas: nada entrou
no índice, nenhum `checkout`/`restore`/`stash` foi usado, e o commit de fechamento contém apenas os
8 arquivos de `docs/`. A atribuição das contagens acima sobrevive porque os totais são os da árvore
versionada — 512 no `--fast` (medido 09:00–09:06, antes das edições) e 443 no `--smoke`, sem os casos
que aquela sessão escrevia (`test_04b`/`test_04c` de `test_editorial_qa`, `test_03b` de
`test_factory_cli`, que somariam 3 casos ao tier leve) — mas a janela do `--smoke` foi sobreposta à
escrita de `tools/**`. Por isso a reexecução dos dois tiers leves em árvore limpa fica como verificação
devida (PROXIMOS-PASSOS §N-003, item **9b**), e não como dúvida sobre o resultado do head.

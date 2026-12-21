# HF-FIRST-05H.1R — B49.2 zoom real do navegador (16/12/2026)

Base: `origin/main` @ `1978852c` (merge da PR #76) · Branch:
`fix/hf-first-05h1r-zoom-proof` · **zero renders** · **zero chamadas reais de IA** ·
nenhuma publicação, agendamento ou deploy.

> ## Resultado vigente (21/12/2026) — B49.2 = **PASS** (Chromium, zoom de página real)
>
> A lacuna era de **mecanismo**: o gate só sabia acionar o zoom pelo acelerador
> `Ctrl+Plus` via `SendInput`, que esta sessão bloqueia. O zoom de página do
> Chromium também é controlável pela API oficial `chrome.tabs.setZoom`/`getZoom`
> (MV3), então o gate passou a tentar um **quarto mecanismo elegível**: uma
> extensão temporária mínima versionada em `tools/zoom-ext/` (`manifest_version: 3`,
> permissão apenas `tabs`, host apenas `http://127.0.0.1/*`, sem `content_scripts`,
> sem rede), carregada por `--load-extension` num perfil isolado sob
> `.workspace/tmp/zoom-ext-<pid>` e descartada ao fim. O navegador pessoal do
> titular não é tocado.
>
> Prova real (runId `20261221T000804-2488`, exit **0**):
>
> | Nível (API) | dpr | `innerWidth` | overflow nos 4 modos |
> |---|---|---|---|
> | 100% (1.0) | 1.0 | 1280 | 0 |
> | 125% (1.25) | 1.25 | 1024 | 0 |
> | 150% (1.5) | 1.5 | 853 | 0 |
> | 175% (1.75) | 1.75 | 731 | 0 |
> | 200% (2.0) | 2.0 | 640 | 0 |
>
> `dpr` e viewport CSS mudam juntos na proporção do nível (reflow real), atendendo
> ao critério da 05H.1R. O `SendInput` continua inelegível nesta sessão (foco não
> confirmado; entrada não enviada), o DSF e a preferência do Firefox continuam
> apenas diagnóstico. **Escopo da aprovação:** zoom de página em **Chromium**
> 160.0.8195.19 (o único motor com API de zoom de página disponível a este gate);
> Firefox 162.0 e WebKit 27.2 não têm mecanismo de zoom de página exposto ao gate
> e permanecem sem prova de zoom — o critério B49.2 não exige multi-navegador.
>
> Correções desta rodada (F32–F34): mecanismo via extensão (F32, P2 — a ausência
> dele era o que mantinha B49.2 BLOCKED); preservação por execução (F33, P2 —
> `runs/<runId>/zoom-proof.json` + `runs/<runId>/visual-zoom/` imutáveis, o
> canônico `.workspace/logs/hf05h1/zoom-proof.json` continua sendo limpo antes de
> medir, sem apagar a única cópia de uma execução anterior); testes da extensão e
> do arquivo por execução (F34, P3 — suíte do gate passa de 48 para **57**).
>
> Evidência: `.workspace/logs/hf05h1/zoom-proof.json` e cópia em
> `.workspace/logs/hf05h1/runs/20261221T000804-2488/zoom-proof.json`; log da
> rodada em `.workspace/logs/hf-night-consolidation/gate-run2.log`.
>
> Matriz atualizada: **138 PASS / 142 = 97,2%** (FAIL 1 histórico B06.3; BLOCKED 0;
> NOT RUN 3: B06.2, B24.3, B30.4). Nenhum outro critério foi reclassificado.

## Resultado (16/12/2026 — histórico)

**B49.2 = BLOCKED.** Nenhum mecanismo de zoom real de navegador é aplicável nesta
estação. A cobertura da matriz **não muda**: 137 PASS / 142 (96,5%). BLOCKED não
conta como aprovação; o critério deixou de ser "não exercitado" e passou a ter
causa medida e reproduzível.

Isto é bloqueio de ambiente, não defeito do Studio. Não houve reclassificação
para PASS e nenhuma emulação de viewport foi usada como substituto.

## Mecanismos testados e medidos

Cada tentativa foi medida por `window.devicePixelRatio` e `window.innerWidth`.
Zoom de página real exige que o dpr suba **e** o viewport CSS encolha na mesma
proporção; viewport emulado sozinho não conta, conforme a 05H.1R.

| Mecanismo | Resultado medido | Veredito |
|---|---|---|
| Chromium `--force-device-scale-factor` sob Playwright | dpr 1,0 em 100/125/150/175/200%; `innerWidth` 1280 fixo | não aplica: o Playwright fixa as métricas do dispositivo por CDP |
| Chromium Ctrl+Plus em headless | dpr 1,0 e `innerWidth` 1280 antes e depois de 3 acionamentos | não aplica: headless não tem camada de UI |
| Chromium `per_host_zoom_levels` no perfil + `connect_over_cdp` | dpr 1,0 e `innerWidth` 1424 em 100/150/200% | não aplica: a preferência é ignorada no primeiro arranque |
| Chromium `--force-device-scale-factor` fora do Playwright + CDP | dpr **1,5** e **2,0** corretos, `innerWidth` 1424 inalterado | escala de dispositivo (UI), **sem reflow de layout** — não é zoom de página |
| Chromium Ctrl+Plus via `SendInput` com foco forçado | foco confirmado (`match: true`), `SendInput` retorna **0**, nenhum caractere chega a um `<input>` focado | não aplica: injeção de entrada do sistema bloqueada nesta sessão |
| Firefox `layout.css.devPixelsPerPx` | `BrowserType.launch` falha (exit 1) e depois `Timeout 180000ms` | não aplica: Firefox não inicia nesta estação |
| WebKit | inicia, sem knob de zoom de página | não aplica |

A prova de que a entrada está bloqueada é direta: `SendInput` devolve 0 e o texto
enviado a um campo focado não aparece. Sem entrada de sistema não há acelerador
de zoom; sem acelerador, o zoom real do Chrome não é acionável por automação.

## Gate permanente

`tools/ci_studio_hf05h1_zoom_proof.py` transforma a lacuna em gate reproduzível:

- tenta os três mecanismos e **só prossegue** se a medição confirmar o zoom;
- com zoom aplicado, varre os modos do Studio (home, conexões, comparação, saúde)
  em 100–200% e exige overflow horizontal 0;
- sem zoom aplicável, grava `status: BLOCKED` com a causa medida e sai com
  **código 2** — nunca 0;
- saída em `.workspace/logs/hf05h1/zoom-proof.json` (local, não versionada).

Execução desta rodada (contra o checkout principal construído, via
`ZOOM_PROOF_ROOT`, porque a worktree não tem `platform/dist` nem `node_modules`):

```
python tools/ci_studio_hf05h1_zoom_proof.py
exit=2
[mecanismo] chromium Ctrl+Plus (SendInput): aplicado=False motivo=SendInput retornou 0 e o zoom nao mudou: injecao de entrada do sistema bloqueada nesta sessao
[mecanismo] chromium --force-device-scale-factor: aplicado=False motivo=Playwright fixa as metricas do dispositivo por CDP; o fator de escala nao altera dpr nem viewport CSS
[mecanismo] firefox layout.css.devPixelsPerPx: aplicado=False motivo=Firefox nao inicia nesta estacao: TimeoutError
[B49.2] BLOCKED: nenhum mecanismo de zoom real aplicavel nesta estacao
```

## Revisão profunda de 16/12/2026 (segunda rodada)

Revisão integral dos três commits e do gate. F1–F9 confirmados corrigidos; onze
defeitos novos encontrados e corrigidos no mesmo escopo (F10–F20).

| ID | Gravidade | Achado | Correção |
|---|---|---|---|
| F10 | P1 | `sweep_modes` capturava erro por modo e o agregado só olhava `overflowPx`: modo quebrado virava PASS | erros por modo entram na agregação e reprovam |
| F11 | P1 | overflow medido uma única vez, após o último modo, não por modo | medição por modo, com `max` agregado |
| F12 | P1 | `VISUAL` só era criado depois das tentativas: toda captura da varredura falhava | diretório criado antes das tentativas |
| F13 | P1 | `try_firefox_dppx` media a mesma página duas vezes e declarava "não iniciou" mesmo se iniciasse | baseline sem preferência + cada fator com ela, avaliado por medição |
| F14 | P1 | módulo importava `ctypes.WinDLL('user32')` no topo: quebrava em Linux (CI ubuntu) | carga condicional a `sys.platform == 'win32'` |
| F15 | P2 | FAIL e BLOCKED saíam ambos com código 2 | contrato 0/1/2/3 (PASS/FAIL/BLOCKED/ERROR) |
| F16 | P2 | `report` global acumulava entre execuções no mesmo processo | `reset_report()` por execução |
| F17 | P2 | porta CDP fixa 9451 colidia em execuções paralelas | `free_port()` |
| F18 | P2 | exceção antes da agregação deixava o resultado sem arquivo | `ERROR` gravado sempre, com `try/finally` |
| F19 | P2 | payload sem horário, versão de navegador nem mecanismo por estado | bloco `meta` com início/fim, navegadores e raiz |
| F20 | P1 | `from ctypes import wintypes` e as structs no topo: `wintypes` usa `_type_ = "v"`, que levanta `ValueError` fora do Windows — o módulo não importava em Linux, e o CI roda `ubuntu-latest` | import e structs sob guarda `sys.platform == 'win32'`, com fallback `None`; teste que simula Linux em subprocesso |

Além disso, o retry do acelerador passou a cobrir `connect_over_cdp` e
`CDP nao respondeu`, não apenas `TargetClosedError`.

### Testes do gate

`tools/tests/test_studio_zoom_proof_05h1r.py` — 28 testes, nenhum navegador
iniciado, mecanismos substituídos por dublês. Cobre baseline neutra, dpr sem
reflow, viewport sem dpr, baseline diferente de 1440, nível ausente, varredura
omitida, varredura repetida em 100%, erro de modo, overflow positivo e ausente,
exit codes, isolamento de caminhos, `SendInput` indisponível, retry, Firefox
sem início e importação fora do Windows. Classificado como leve em
`run_tests.py` (fast 45, smoke 41).

### Execução desta rodada

```
exit=2 · status BLOCKED
[mecanismo] Ctrl+Plus (SendInput): SendInput retornou 0 — entrada do sistema bloqueada
[mecanismo] --force-device-scale-factor: sob Playwright o dpr nao muda (CDP)
[mecanismo] firefox devPixelsPerPx: Firefox nao inicia nesta estacao
navegadores: chromium 160.0.8195.19 · webkit 27.2 · firefox indisponivel
```

### Suítes executadas nesta árvore

| Suíte | Comando | Resultado |
|---|---|---|
| Gate dirigido | `python -m unittest tools.tests.test_studio_zoom_proof_05h1r` | 28 testes, OK |
| Contrato de faixas | `python -m unittest tools.tests.test_run_tests` | 47 testes, OK |
| Smoke | `python tools/run_tests.py --smoke --json` | exit 0 · 599 testes · 596 passed · 0 failed · 0 errors · 3 skipped · 41 módulos |
| Fast | `python tools/run_tests.py --fast --json` | exit 0 · 668 testes · 665 passed · 0 failed · 0 errors · 3 skipped · 45 módulos · 956,8 s |

### CI no SHA exato

`3cbd7b0a3b76459be3c82324701af0a233a8ce97`,
`9b3b1fb1689eff8da09c8753639307d209567997` e
`807074378e251979f8881b32e522469ed932b3d2` (head da branch):

| Check | Estado |
|---|---|
| `ubuntu-latest · render real` | completed · **success** |
| `windows-latest · render real` | completed · **success** |

O check ubuntu é o que prova o F20: antes da correção o módulo não importava em
Linux. Nenhum check falhou e nenhum foi reexecutado. O workflow
`Validar render local de prova` (run 49737330001) levou ~53 min no
`9b3b1fb1` e ~65 min no `80707437`. Commits seguintes alteram apenas
documentação, com código byte-idêntico ao `80707437`.

`platform/dist` não existe na worktree; o build foi copiado do checkout principal
(artefato ignorado por `platform/.gitignore`, fora do Git) para que as suítes
pudessem exercitar o Studio. Sem essa cópia, 42 erros de ambiente aparecem em
`create_project` — não são regressão deste diff.

## O que destrava B49.2

1. Sessão desktop interativa com injeção de entrada permitida (o `SendInput`
   precisa retornar 1), ou
2. Firefox funcional nesta estação, ou
3. decisão explícita do titular aceitando a transformação de métricas
   equivalente ao zoom (viewport CSS dividido e dpr multiplicado pelo mesmo
   fator) como evidência de B49.2 — hoje isso é recusado pela própria 05H.1R.

Nenhuma dessas três condições foi satisfeita nesta rodada, e nenhuma foi
contornada por conta própria.

## Handoff

- Worktree: `.workspace/worktrees/hf05h1zoom` (branch `fix/hf-first-05h1r-zoom-proof`).
- Evidências brutas das sondas: `.workspace/tmp/hf05h1zoom/` (local, descartável).
- Sem push, sem PR, sem merge nesta etapa.

## Retomada e reconciliação (16/12/2026, sessão seguinte)

- A branch foi criada antes da integração da PR #77; a main avançou para
  `ad0afd96` (merge `32db50d0` + docs). A branch de zoom foi reconciliada com
  essa main por **merge normal** (conflito único em `ESTADO-ATUAL.md`,
  resolvido preservando o aviso de zoom BLOCKED e a etapa A–E da main).
  O diff resultante volta a conter somente a frente de zoom (9 arquivos).
- Correção de caminho: o acelerador resolvia o Chrome sob a worktree
  (`<wt>/.workspace/tools/pw-browsers`), inexistente em worktrees; agora cai
  para o Chrome da raiz principal. Sem isso, o mecanismo nem era tentado.
- Prova real reexecutada nesta sessão (Chromium via CDP/`SendInput`):
  `SendInput` retornou **0** e o zoom não mudou; DSF sob Playwright não altera
  dpr/viewport; Firefox pref não altera ambos. **B49.2 permanece BLOCKED**
  (exit 2), com a mesma causa medida da rodada anterior.
- Gate dirigido + contrato de faixas: 75 testes OK nesta árvore reconciliada.

## Revisão independente da PR #78 (16/12/2026)

Revisão integral do diff (`origin/main..HEAD`, 9 arquivos) e dos consumidores
do gate. A frente de zoom não remove nem altera a HF-FIRST-06D: relatório,
`tools/ci_studio_creative_lab_06d.py`, ponte `compose.mjs` e regressões da
PR #77 seguem idênticos à main. Sete defeitos procedentes foram corrigidos
nesta branch (F21–F27), todos com teste de regressão:

| ID | Gravidade | Achado | Correção |
|---|---|---|---|
| F21 | P1 | O estado **100%** era tratado como "zoom aplicado" (`zoom_applied` exige viewport encolhendo) e `aplicado = all(passos)`. Como 100% faz parte de todos os mecanismos, **nenhum mecanismo podia ser aplicado** e o gate ficava BLOCKED para sempre, mesmo onde o zoom funcionasse. O acelerador ainda pressionava 1× por nível e comparava contra o passo anterior (zoom é absoluto, não multiplicativo). | `neutral_ok`/`state_established`: 100% é estado neutro confirmado (sem encolhimento) e é varrido; acima disso exige dpr×fator e viewport encolhendo. `establish_zoom` faz Ctrl+0 antes de cada nível e Ctrl+Plus até a medição bater contra a baseline. Agregação cobra 100% varrido + 125–200% aplicados. |
| F22 | P2 | O fallback do Chrome em worktrees gravava `PLAYWRIGHT_BROWSERS_PATH` como `.../chromium-1259` em vez de `.../pw-browsers`; sem a variável externa, Playwright não encontrava Chromium/Firefox e o motivo virava "Firefox não inicia" (falso). | `BROWSERS` passa a ser a pasta que contém `chromium-1259/`. Prova real sem `PLAYWRIGHT_BROWSERS_PATH` externo: Chromium **160.0.8195.19**, Firefox **162.0** e WebKit 27.2 iniciam. |
| F23 | P2 | Sem foco confirmado no Chrome (`hwnd` ausente ou `match:false`), o `SendInput` era enviado mesmo assim e podia atingir a janela ativa do titular (ex.: Ctrl+Plus no editor/navegador). | `focus_ready`: sem `match:true` a entrada não é enviada; o motivo é gravado e o processo/perfil temporários são encerrados no `finally`. |
| F24 | P2 | `--force-device-scale-factor` podia, em tese, satisfazer `zoom_applied` se dpr e largura mudassem juntos, virando mecanismo aplicado — DSF não é zoom de página. | DSF fica apenas como diagnóstico (`elegivel:false`, `aplicado:false`); teste simula DSF perfeito (dpr e viewport mudando) e exige que o gate continue sem PASS. |
| F25 | P2 | `from playwright...`/`import video_studio` ocorriam antes do `try`: ausência virava exit 1 (FAIL) sem JSON, em vez de exit 3 (ERROR). | Importações movidas para dentro do `try`; teste com importação bloqueada e com `make_server` falhando exige exit 3 e `zoom-proof.json` com `status: ERROR`. |
| F26 | P3 | A matriz dizia "26 testes próprios" enquanto o relatório e a suíte já tinham 28. | Atualizada para o número real (40 após esta revisão). |
| F27 | P2 | Firefox usava `layout.css.devPixelsPerPx = fator` absoluto; em tela HiDPI (dpr padrão > 1) o alvo ficava errado. | `dppx_for = baseline.dpr × fator`; 100% usa o próprio dpr da baseline. |

### Prova real após as correções (mesma estação, sem `PLAYWRIGHT_BROWSERS_PATH` externo)

```
exit=2 · status BLOCKED
[mecanismo] chromium Ctrl+Plus (SendInput): aplicado=False — SendInput retornou 0
[mecanismo] chromium --force-device-scale-factor: aplicado=False — escala de dispositivo (UI) nao e zoom de pagina
[mecanismo] firefox layout.css.devPixelsPerPx: aplicado=False — a preferencia nao alterou dpr e viewport CSS juntos
[B49.2] BLOCKED: nenhum mecanismo de zoom real aplicavel nesta estacao
```

Medições gravadas em `.workspace/logs/hf05h1/zoom-proof.json`: Chromium com
foco confirmado (`match:true`) e `SendInput` retornando **0** em todos os
acionamentos; DSF sob Playwright com dpr ≈ 1.0 e largura 1280 fixa; Firefox
inicia e mantém dpr 1 / largura 1280 em 100–200%. **B49.2 permanece BLOCKED**
(exit 2); nenhum estado de zoom real foi comprovado nesta estação.

### Testes desta revisão

- `tools/tests/test_studio_zoom_proof_05h1r.py`: **40 testes** (28 + 12):
  estado neutro 100%, 125% com 2 acionamentos, `SendInput` bloqueado encerra
  cedo, 100% neutro varrido + 125–200% aplicados pode passar (dublê), 100%
  sem varredura não passa, DSF nunca concorre a PASS, foco não confirmado não
  envia entrada, `BROWSERS` termina em `pw-browsers`, falha de importação e de
  servidor saem ERROR (3) com JSON.
- `tools/tests/test_run_tests.py`: 47 testes OK (fast 45, smoke 41 módulos).
- Smoke: 613 testes · 610 passed · 0 failed · 0 errors · 3 skipped (41 módulos).
- Fast: 682 testes · 679 passed · 0 failed · 0 errors · 3 skipped (45 módulos, 822,5 s).
- `workspace_doctor.py --check`: OK (85 avisos preexistentes de mídia/arquivo
  não rastreado; 0 erros).
- Primeira rodada do smoke nesta revisão: 1 erro **ambiental** causado por
  `STUDIO_AI_POLICY=stub-only` imposto por engano no comando (o teste
  `test_17c_key_formats_and_google_headers` valida chave/headers de Google e
  bloqueia endpoint externo); reexecutado sem a variável, passa isolado e na
  suíte completa. Não é defeito do código da branch.

## Revisão final da PR #78 (16/12/2026)

Revalidação de F21–F27 no diff, investigação da hipótese Firefox e correção de
novos achados. Orçamento local desta rodada: **0 chamadas reais de IA** e **0
renders reais**; nenhum deploy ou publicação. A PR #78 permanece **Draft**, sem
merge.

### Firefox: `layout.css.devPixelsPerPx` é escala de DPI, não zoom de página

A hipótese era usar a preferência como mecanismo alternativo de zoom. A
documentação do Firefox separa os dois eixos: **DPI / scaling** (a preferência
`layout.css.devPixelsPerPx`, que afeta chrome e conteúdo) e **full-page zoom**
(aplicado pelo `ZoomManager.setZoomForBrowser` ao documento de conteúdo); o
suporte da Mozilla chama a preferência de "global zoom". Sonda controlada em
`.workspace/tmp/hf05h1zoom-final/ff_probe.py`:

| Configuração | `screen.width` | `devicePixelRatio` | `innerWidth` | caixa 50vw |
|---|---|---|---|---|
| baseline | 1366 | 1 | 1280 | 640 |
| pref `devPixelsPerPx=1.5` | **911** | **1** | **1280** | **640** |
| `device_scale_factor=1.5` | 1366 | **1.5** | 1280 | 640 |

A preferência muda a escala reportada da tela, mas **não** muda dpr nem viewport
CSS — não há reflow, que é o efeito que B49.2 exige. O `device_scale_factor` do
Playwright muda dpr sem reflow. Nenhum dos dois demonstra zoom de página; a
equivalência não foi comprovada e o critério não foi afrouxado. Por isso o
mecanismo Firefox passou a **diagnóstico** (`elegivel: false`), com
`medidoComoZoom` por nível apenas para registro, e o agregado ignora
estruturalmente mecanismo inelegível.

### Novos achados corrigidos (F28–F31)

| ID | Gravidade | Achado | Correção |
|---|---|---|---|
| F28 | P2 | `layout.css.devPixelsPerPx` podia declarar `aplicado=True` e concorrer a PASS se dpr e viewport mudassem juntos, embora seja escala de DPI global. | Mecanismo vira diagnóstico (`elegivel:False`, `aplicado:False`); `aggregate_status` exige `elegivel` e o `sweep` do Firefox foi removido. Teste com preferência "perfeita" (dpr+viewport mudando) exige que o gate continue sem PASS. |
| F29 | P2 | Entre a confirmação de foco e o `SendInput` outra janela podia assumir o primeiro plano; a entrada ia para a janela ativa do titular. | `foreground_matches(hwnd)` é rechecado antes de cada rajada (reset e Ctrl+Plus); ao perder o foco a entrada é interrompida e o motivo registrado. Teste cobre a rechecagem e o motivo. |
| F30 | P2 | Resultado de execução anterior (inclusive PASS) sobrevivia no caminho oficial se o processo fosse interrompido antes de regravar. | `clear_previous_result()` no início de `main`; `meta.runId` identifica a execução. Três testes: remoção antes de medir, execução interrompida sem PASS antigo e `runId` no payload. |
| F31 | P2 | Falha ao preparar o diretório de saída levantava exceção e saía com exit 1 (FAIL), sem JSON, em vez de ERROR (3). | `os.makedirs` dentro de `try`, com mensagem e retorno `EXIT['ERROR']`; teste com diretório inválido e teste de falha ao gravar a evidência. |

### Caminho positivo e negativos

- **Positivo controlado:** `MainPassTest` executa `main()` com dublês de
  Playwright/servidor e um acelerador que aplica 100% neutro varrido + 125–200%,
  exigindo `PASS` e exit 0 — prova de que a lógica consegue passar quando o zoom
  real existe; **não** é prova de zoom nesta estação.
- **Negativos cobertos:** apenas dpr; apenas viewport; 100% sem varredura; DSF
  perfeito; preferência Firefox perfeita; mecanismo inelegível declarando-se
  aplicado; `SendInput` retornando 0; foco não confirmado; foco perdido entre a
  confirmação e o envio; resultado antigo reutilizado; execução interrompida;
  diretório de saída inválido; falha ao gravar a evidência; falha de importação
  e de servidor (ERROR 3 com JSON).

### Prova real desta rodada

```
exit=2 · status BLOCKED · runId 20261220T161335-18132
[mecanismo] chromium Ctrl+Plus (SendInput): aplicado=False — foco saiu da janela do Chrome antes do envio; entrada interrompida para nao afetar outra janela
[mecanismo] chromium --force-device-scale-factor: aplicado=False — escala de dispositivo (UI) nao e zoom de pagina; nao concorre a PASS
[mecanismo] firefox layout.css.devPixelsPerPx: aplicado=False — a preferencia nao alterou dpr e viewport CSS juntos
[B49.2] BLOCKED: nenhum mecanismo de zoom real aplicavel nesta estacao
```

Chromium iniciou com foco confirmado (`match:true`), mas o `SendInput` retornou
**0** em 100–200% (a janela perdeu o primeiro plano durante a prova e a entrada
foi interrompida pela F29). Firefox 162.0 inicia com dpr 1 e `innerWidth` 1280
em todos os níveis; `screen.width` varia (1366→683) sem reflow. Evidência bruta
em `.workspace/logs/hf05h1/zoom-proof.json` e
`.workspace/logs/hf05h1zoom-final/prova-real-exato.log`. **B49.2 permanece
BLOCKED**; nenhum PASS foi declarado.

### Suítes desta rodada

- `tools/tests/test_studio_zoom_proof_05h1r.py`: **48 testes** (40 + 8).
- `tools/tests/test_run_tests.py`: 47 testes OK (fast 45, smoke 41 módulos).
- Smoke: **621 testes · 618 passed · 0 failed · 0 errors · 3 skipped ·
  41 módulos** (264,6 s, exit 0).
- Fast: **690 testes · 687 passed · 0 failed · 0 errors · 3 skipped ·
  45 módulos** (811,2 s, exit 0).
- `workspace_doctor.py --check`: OK (0 erros, 84 avisos preexistentes de
  mídia/arquivo não rastreado).
- `git diff --check` limpo; secret scan do diff sem segredos.

### Contabilidade local × CI

- **Local:** 0 chamadas reais de IA; 0 renders reais; 2 provas de navegador
  (exit 2/BLOCKED, sem render) e 1 sonda de DPI.
- **CI:** no SHA `c1810b4a` correram 3 runs — HyperFrames (`50652823909`, 2
  jobs) e `Validar render local de prova` (`50652824184` em PR e `50652820452`
  em push, 4 jobs), 6 jobs `success`. Esses jobs executam **renders sintéticos
  reais** por efeito do push; os workflows não usam `secrets.` e
  `campaign_proof.py` não tem referência de rede/API (cofre e Interactions API
  simulados). O conteúdo interno dos logs do CI não é legível pela API pública:
  chamadas de IA dentro do CI ficam **não verificadas**, não "zero".

### Limitações

- B49.2 continua **BLOCKED** por ambiente: `SendInput` retorna 0 nesta sessão,
  DSF e a preferência do Firefox não são zoom de página. Desbloqueio exige
  sessão interativa com `SendInput` permitido, Firefox aplicando zoom de página
  de verdade, ou decisão expressa do titular sobre métrica equivalente.
- Reviews formais da PR #78: 0 registradas — ausência não é aprovação.
- CI no SHA `862f9023`: **6/6 completed/success** (HyperFrames ubuntu/windows e
  render real ubuntu ×2/windows ×2), sem check falhado ou reexecutado. O
  conteúdo interno dos logs do CI não é legível pela API pública; chamadas de IA
  dentro dos jobs ficam não verificadas.

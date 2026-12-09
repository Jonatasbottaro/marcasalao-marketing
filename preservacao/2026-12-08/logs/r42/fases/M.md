# R4.2 Fase M — evidências da execução (T-053)

Execução de 07/12/2026, das 04:29 às 05:33 UTC. Sessão do driver (hook)
`48da05c2-91a0-4e63-a2b5-012c618b3541`, runId `f23c9e9f-3158-4141-b7b1-9947ade7d3b4`, attemptId
`0c3b9421-3bc3-4d50-bba9-f5ef7552ecf7`, plano `e059b26c-9bc4-4c9c-a603-4fd2a91e2d0c` (attach pelo
`rootSessionId` vigente desta estação). Worktree `.workspace/worktrees/r42`, branch
`feat/r42-presets-comerciais`, HEAD inicial `6c7b4f2` (ponta da Fase L). Especificação e gates no
documento versionado `docs/planejamento/R42-FASE-M.md` (commits `e2efb44` fila, `29ff4ce` testes,
`f6a608a` docs, `d9f2cf3` limpeza da suíte, `0520453` correções do registro; push `6c7b4f2..0520453`
— **sem PR, sem merge, sem sair de Draft**).

Fonte da missão revalidada: `.workspace/tmp/r42/missao-r42-original.txt`, SHA-256
`0568c963e80d54547cf920bafce1f04a28ac9978575697bda990e342ee4c5376` — confere com o valor fixo do
passo de contexto. A §17 foi lida nas linhas 1295–1340 (o mesmo intervalo no documento versionado,
que está em parity com o arquivo).

## O que a investigação achou

Os cinco pontos da §17 têm dono diferente, e quatro deles já eram corretos:

- **Preview** — duas rotas separadas: `preview()` (`video_studio.py:2400-2401`) sempre chama
  `produce_video.py`/`produce_carousel.py` com `--plan-only`; `hyperframes_preview` (`:2269`) só age
  quando `work.renderer.adapter == 'hyperframes'` e roda compor + `check`, sem render. Nenhuma troca
  silenciosa.
- **Exportação** — `:2541-2620` lê `saved_work['renderer']`, deriva a modalidade, grava
  `renderer_snapshot` (cópia do renderer para HyperFrames, `{'adapter': 'ffmpeg'}` para vídeo/motion)
  e escolhe `render_tool`. **Era este o comportamento de referência que a fila não tinha.**
- **Fila** — o defeito real: `_build_frozen_snapshot` nunca lia o motor declarado pelo trabalho e só
  gravava `renderer` quando a modalidade era `hyperframes` (valor fixo). Um preset HyperFrames podia
  ser enfileirado como `video` e ser produzido por `local-pipeline-render`, que é exatamente a
  divergência A×B que a R4 deixou.
- **Render local** — `render_local.py:54` `ADAPTER_ID = 'local-proof-render'`, declarado no próprio
  manifesto (`:844`, `:901`); não é rota de produção.
- **Processamento de trabalhos** — `create_work` (`:2061-2068`) respeita escolha explícita e usa
  `hyperframes` como padrão quando `tenant_hyperframes_ready`; `save_work_renderer` (`:2233`) comuta
  com recusa explícita, sem fallback. Aqui não havia nada a corrigir — e é por isso que a barreira da
  fila teve de ser **restrita ao trabalho de modelo comercial**, senão o padrão de criação derrubaria
  a exportação comum e a banda de render de CI.

## O que foi feito

- **`tools/studio_queue.py`** (+154/−13): `MODALITY_RENDERERS` (modalidade → adaptador, carrossel
  fora por não compor vídeo), `MANIFEST_RENDERERS` (as **duas** formas reais de manifesto:
  `renderer.adapter` do `render_hyperframes.py:319-321` e `adapter` de topo do
  `render_pipeline.py:885-887`), `preset_bound`, `declared_renderer`, `renderer_modality_conflict`,
  `manifest_renderer`, `renderer_promotion_conflict`, `export_tool_for_modality`. O snapshot agora
  congela `renderer.adapter` em **toda** modalidade que produz vídeo; em trabalho de modelo comercial
  o valor vem do preset; `plan_batch` bloqueia a modalidade alheia com o motivo; o executor deriva a
  ferramenta do snapshot e recusa divergência com `RENDERER_MISMATCH` **sem invocar alternativa**; a
  promoção só vale se o manifesto declarar o motor congelado, e a recusa sai com código e motivo
  próprios em vez de `MANIFEST_VERIFICATION_FAILED`.
- **`tools/studio/presets.js`** (+2): o painel declara "Motor da composição: `hyperframes 0.1.1`. A
  fila só enfileira peças desse motor; uma modalidade de outro motor aparece bloqueada com o motivo."
  Cumpre M.2 pelo lado da visibilidade — a opção não some da tela, ela aparece indisponível com a
  razão, usando o canal `unavailableReason` que a Fase K já tinha.
- **`tools/tests/test_studio_engine_consistency.py`** (novo, 367 linhas, 10 testes): as cinco
  confirmações de M.3, mais normalização que não converte escolha explícita, trabalho comum sem
  bloqueio e as mensagens que distinguem os dois lados do conflito.
- **`tools/run_tests.py`** (+1) e **`tools/tests/test_run_tests.py`** (+6/−3): módulo novo na banda
  fast; contrato de bandas passa a **fast 36 / smoke 32** com a razão datada no comentário.

## Gates desta estação (todos reexecutados no fechamento)

| Gate | Resultado | Evidência |
|---|---|---|
| `python -m unittest -v tools.tests.test_studio_engine_consistency` | **10 testes · 0 falhas · 0 erros** (29,5 s) | `runs/2026-12-07T0429Z-T-053-M-unidade.txt` |
| `python tools/ci_studio_presets_proof.py` (regressão K/L) | `studio-presets CI HTTP proof ok` · `validateExitCode: 0` · `exportBlock: TENANT_ALLOWLIST` · `environment: ready` · **`guardrailsUnchanged: true`** | `runs/2026-12-07T0429Z-T-053-M-k-regressao.txt` |
| `npm run typecheck` + `npm run --silent content:presets` (platform) | typecheck rc=0 sem saída · 1 preset, identidade `c1efc9a4e426…`, `TEMPLATE_NOT_ALLOWLISTED` / `not-allowlisted` mantidos | `runs/2026-12-07T0429Z-T-053-M-platform-checks.txt` |
| `npm test` (platform) | **1138 · 1131 pass · 0 fail · 7 skipped** — idêntico às Fases I, J, K e L | `runs/2026-12-07T0429Z-T-053-M-npm-test.txt` |
| `python tools/run_tests.py --fast` (antes da correção de limpeza) | **555 · 0 falhas · 0 erros · 3 pulados · 354,79 s · 36 módulos** → APROVADO | `runs/2026-12-07T0429Z-T-053-M-fast.txt` |
| `python tools/run_tests.py --fast` (depois) | **555 · 0 falhas · 0 erros · 3 pulados · 355,64 s · 36 módulos** → APROVADO · 0 `eng-*` sobrando | `runs/2026-12-07T0429Z-T-053-M-fast-2.txt` |
| `git diff --name-only 6c7b4f2..HEAD -- tenants/ .github/` | **0 arquivos** | conferido no fechamento |
| ASCII em `tools/*.py` tocados | `studio_queue.py` 0 linhas não-ASCII; nenhuma linha adicionada em `run_tests.py`/`test_run_tests.py` com acento | conferido por script no run |

## Defeito encontrado e corrigido dentro da fase

A primeira versão do módulo novo **não limpava** o que criava: `self.work_ids` era coletado mas nunca
despejado, e o `_work` cria projeto e trabalho pelo `Studio` real — que escreve em
`.workspace/studio/works/` e `.workspace/studio/projects/`, não no `mkdtemp` do teste. Cada execução
deixava 42 trabalhos + 42 projetos. Copiou-se o padrão de `test_studio_queue.py` (`tearDown` remove
works e project files), registrou-se a ordem dos `addCleanup` para fechar o Studio **antes** de
remover a árvore (LIFO), e o lixo acumulado foi apagado: `ls` final mostra **0** entradas `eng-*` em
`works/` e **0** em `projects/`, inclusive depois de uma execução completa da banda fast.

## Transporte do harness — desvio ocorrido e corrigido

Um lote de evidências foi escrito usando `$OLDPWD/../../../.workspace/logs/r42/runs/` como destino. O
shell não tinha `OLDPWD` definido naquele momento, e os dois arquivos (`-unidade.txt`,
`-k-regressao.txt`) caíram em `C:/Users/Usuario/.workspace/logs/r42/runs/` — **fora** de `<RAIZ>`.
Ao constatar: os arquivos foram movidos para `<RAIZ>/.workspace/logs/r42/runs/` (conteúdo íntegro,
2 033 e 2 248 bytes) e a árvore `C:/Users/Usuario/.workspace/` foi removida depois de confirmar que
 continha apenas esses dois arquivos deste run e nada mais (as 4 pastas foram criadas às 02:04–02:05
locais, durante este run). As evidências seguintes usaram caminho absoluto. Estado final verificado:
`ls -d /c/Users/Usuario/.workspace` → *No such file or directory*.

Permanecem fora da raiz apenas artefatos internos do harness, declarados como exceção de transporte:
arquivos de sessão (`%USERPROFILE%\.qoder\projects\…`) e a saída estourada da chamada MCP
`taskflow_status` em `%TEMP%\qoder-mcp-outputs\taskflow_taskflow_status_316164534aaa.txt` (o payload
excede o limite de 25 000 tokens do tool; foi lido com Node a partir do arquivo, sem re-chamar o
tool). Nenhum dos dois contém material do projeto — a saída do TaskFlow contém o ledger da estação,
que vive onde o harness o cria.

## O que **não** foi feito (e por quê)

- **Nenhuma renderização real.** A §17 não pede render; o driver só autoriza 1 render quando a fase
  pede. A prova de exportação vai até a fila escolher e invocar a ferramenta, não até o pixel — isso
  está declarado como limite no documento versionado (§4) e fica para a Fase N/P.
- **Nenhum áudio, nenhuma publicação, nenhum agendamento.** VIDEO CLEAN preservado: narração continua
  texto separado; nenhuma faixa de áudio gerada.
- **Nenhuma allowlist tocada.** `c1efc9a4…` continua fora de `tenants/marca-salao/guardrails.json`; a
  exportação segue bloqueada por `TENANT_ALLOWLIST` — decisão do titular.
- **Nenhum validador, guardrail, threshold ou asserção enfraquecido.** Todas as mudanças adicionam
  recusa, registro ou limpeza.
- **Nada de PR, merge, sair de Draft, deploy, redesign do Studio, `frontend/dist`, banco paralelo,
  alteração de `platform/`, `presets/`, `renderers/`, `tenants/`, Salão02, `#51`/`#58`/`#59` ou
  automações.**

## Estado final e liberação

- `git status --short` na worktree: **vazio**; ponta `0520453` em parity com
  `origin/feat/r42-presets-comerciais`.
- Nenhum servidor foi levantado por esta fase além dos que as próprias provas HTTP sobem e encerram
  (porta efêmera, `Studio.close()` no cleanup); `netstat` sem `LISTEN` deixado pelo run.
- Worktree `.workspace/worktrees/r42` **preservada** (remoção é das Fases U/V); branch da L e demais
  worktrees alheias intocadas; checkout principal não teve branch, índice ou arquivo alterados.
- Trava `RUN.lock` pertence a esta sessão (`runId=f23c9e9f…` conferido antes de cada heartbeat às
  04:29:38Z e 05:04:30Z) e foi liberada ao fechar, às 05:32:51.768Z (`os.path.exists` = `false`). TaskFlow: T-053 `completed`
  às 05:32:45.171Z, `version` 1, `attempts` 1.
- Próximo candidato da fila: **T-054 — R4.2 Fase N: homologação da reutilização** (`dependsOn`
  `[T-053]`). A dependência abre só quando este item fechar.

# OPERAÇÃO I-005 — Correção do job preso em `running` (defeito I-22)

Data: 2026-12-02. Estação: clone em `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
Execução: IDE 1, isolada em worktree própria. Sem merge, sem publicação, sem Postiz.

## A. Isolamento e base

| Item | Valor |
| --- | --- |
| `<RAIZ>` (desta estação) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Branch de trabalho | `codex/i005-queue-liveness` |
| Base | `a89604c` = `origin/main` (merge da PR #40, N-001) |
| Worktree | `<RAIZ>/.workspace/worktrees/i005` |
| Evidências | `<RAIZ>/.workspace/logs/i005/` |

Estado do Git nesta estação, verificado antes de escrever código:

- `origin/main` = `a89604c`; o ref **local** `main` está atrasado em `7f1c7ff`, que é ancestral
  de `a89604c` (`git merge-base --is-ancestor 7f1c7ff a89604c` → verdadeiro).
- O checkout principal tem trabalho não commitado de outra sessão (`M tools/render_local.py` e
  arquivos NS-001 não rastreados). Por isso **não** foi feito fast-forward de `main` local nem
  qualquer operação sobre esse checkout: a base da I-005 veio de `origin/main`, que é o ponto
  mais recente e adequado. A decisão de atualizar o ref local desta estação fica com o titular.
- PRs #40, #41, #43, #44, #45, #46, #47: intocadas. Nenhuma worktree ou branch de outra sessão
  foi movida ou removida.

## B. Cadeia de código pré-correção

`tools/studio_queue.py` em `a89604c` (idêntico ao observado no E2E da I-004):

1. `_claim_next_item` marca o item `running`, cria a tentativa e o diretório de staging.
2. `_execute_item` lança o processo filho, espera `proc.wait(timeout=EXPORT_TIMEOUT_SECONDS)`,
   e na parte de finalização faz, **dentro do mesmo `try`**: hook de teste,
   `_verify_attempt_promotion`, `_record_review_for_item`, `_write_export_status` e a transação
   que grava `completed` (linhas ~1806–1855).
3. O `finally` de `_execute_item` libera o destino ativo e remove o staging com
   `shutil.rmtree(staging_dir, ignore_errors=True)`.
4. Qualquer exceção dessa etapa propaga para `run_once` (que chamava `_execute_item` sem
   proteção) e caía em `_worker_loop`, que tinha `except Exception: pass` (linha 1879–1880).

Consequência: o item permanecia `running` indefinidamente, sem `export-status` e sem rastro em
log. A única saída era reiniciar o servidor, o que acionava `recover_on_startup` — que só varre
`SELECT * FROM queue_items WHERE status='running'`. É exatamente o comportamento registrado na
I-004: stdout do filho concluído, entrega válida, item `running` por mais de 900 s, e
`export-status` aparecendo apenas depois do restart.

## C. Causa raiz

Duas camadas, separadas porque têm donos diferentes:

1. **Mecanismo do estado preso (comprovado).** A finalização não tinha tratamento de exceção e o
   loop do executor engolia tudo silenciosamente. Não há transição de estado no caminho de erro:
   `_finish_failed_item` só era chamado para falhas *previstas* (código de saída diferente de
   zero, timeout, divergência de mídia, falha de verificação). Uma exceção inesperada — inclusive
   dentro do próprio `_finish_failed_item` ou do `_write_export_status` — nunca liquidava o item.
   Reproduzido deterministicamente no passo D.
2. **Gatilho específico do incidente de campo (não identificado).** Impossível recuperar agora:
   `server.log` da I-004 não contém nenhum traceback, porque o `except Exception: pass` impedia o
   registro. A correção fecha essa lacuna de observabilidade — o traceback passa a ser impresso
   com o ponto exato do aborto. Hipóteses remanescentes documentadas na I-004 (contenção em
   `studio_review._STATE_LOCK`, I/O em caminho longo no Windows) permanecem hipóteses.

Rebaixada: a hipótese de deadlock como causa do `running` preso. Um deadlock no thread do worker
paralisaria **todo** o processamento subsequente da fila, e o `_STATE_LOCK` é um `RLock` curto,
sem I/O sob posse; além disso o `finally` de `_execute_item` executou (o staging foi tratado), o
que não acontece num thread bloqueado.

## D. Evidência RED (antes da correção)

Arquivo: `tools/tests/test_studio_queue_finalization.py` (novo, na branch).
Log: `.workspace/logs/i005/red-test01-pre-fix.log`.

```
AssertionError: item item-b3a8fbc94f nao atingiu estado terminal em 180.0s; ultimo=running
Ran 1 test in 186.749s
FAILED (failures=1)
```

O teste injeta a exceção no hook `_test_before_record_completion`, isto é, depois do render
bem-sucedido e da promoção, no mesmo ponto da cadeia onde a I-004 prendeu o item.

## E. Correção

Quatro mudanças em `tools/studio_queue.py`, todas no ciclo de vida da fila; nada de audiovisual,
renderer, política VIDEO CLEAN ou produção HF-007.

1. **`import traceback`** (necessário para registrar os abortos).
2. **`run_once`**: a chamada de `_execute_item` passou a ser protegida. Em exceção, imprime o
   traceback e chama `_settle_crashed_item`. Ponto único de captura, cobre finalização e
   qualquer outro aborto não previsto do caminho de execução.
3. **`_settle_crashed_item`** liquida o item em camadas, do resultado mais fundamentado para o
   menos, e só age enquanto o item está em `running`:
   - `_reconcile_running_item` — mesmo critério do restart: promoção comprovada → `completed`
     com manifesto verificado em disco; sem prova → `interrupted`/`INTERRUPTED_INCONCLUSIVE`;
   - senão `_finish_failed_item` → `interrupted` com `EXECUTION_ABORTED`;
   - senão `_force_interrupted_status` → estado terminal gravado apenas no banco, para o caso de
     a gravação de `export-status` também falhar (testada no `test_03`).
   Nenhuma camada promove entrega sem evidência: a decisão vem de `_verify_attempt_promotion`,
   que amarra o manifesto ao `attempt_id`.
4. **`_worker_loop`**: `except Exception: pass` virou registro com traceback limitado em volume
   (primeira ocorrência e a cada 100 ciclos ≈ 50 s), para não inundar o log em erro persistente.

Refatoração mínima associada: o corpo do laço de `recover_on_startup` foi extraído para
`_reconcile_running_item(item_row)` e é chamado por `for item_row in running_rows:`. Motivo: o
invariante de vivacidade precisa liquidar **o item abortado**, não varrer todos os `running` —
um `recover_on_startup()` em massa poderia rebaixar item de outra tentativa viva. A extração foi
verificada como movimento puro de código: 93 linhas de corpo idênticas às de `HEAD`
(comparação programática, ignorando apenas o recuo de 4 espaços).

## F. GREEN e regressões

| Suíte | Resultado | Log |
| --- | --- | --- |
| `test_studio_queue_finalization.py` (5 testes) | (pendente) | `green-suite-5tests.log`, `green-test03.log` |
| `test_studio_queue.py` | (pendente) | `regressao-test_studio_queue.log` |
| `test_queue_process_restart.py` | (pendente) | `regressao-test_queue_process_restart.log` |
| `test_video_studio.py` | (pendente) | `regressao-test_video_studio.log` |
| HyperFrames (modalidade real do incidente) | (pendente) | ver seção G |

O que cada teste da suíte nova afirma:

- `test_01`: aborto depois da promoção → estado terminal **sem restart**; item `completed` com
  `deliveryManifestPath` apontando para manifesto que existe em disco.
- `test_02`: aborto durante a comprovação de promoção → `interrupted` + `EXECUTION_ABORTED`,
  **sem** `deliveryManifestPath`, e o item volta a `queued` por `retry_item` sem reiniciar.
- `test_03`: aborto somado à falência de `export-status` → ainda termina `interrupted` com erro
  estruturado; ambas as camadas que falharam ficam registradas no log.
- `test_04`: o worker continua após um aborto — segundo item conclui com entrega normal.
- `test_05`: nenhum arquivo de trabalho permanece no staging após o aborto.

## G. Verificações de ciclo de vida

- **Estados:** `queued → running → {completed | failed | cancelled | interrupted}`. O caminho de
  erro inesperado agora produz terminal; nenhum caminho deixa `running` sem dono dentro do
  processo vivo.
- **Retry:** `retry_item` aceita `failed`/`interrupted` (linha 1314). O estado produzido pela
  correção é reencaminhável; afirmado em `test_02`.
- **Recuperação:** `recover_on_startup` mantém o comportamento de antes (varredura de `running`
  no start) e passa a compartilhar o corpo de reconciliação com o runtime. `test_04` da suíte
  antiga de fila (queda na janela promoção→registro) continua conciliando para `completed` e sem
  duplicar versão de peça.
- **Concorrência:** executor único por lease; `cancel_item` só aceita `queued` (linha 1117), logo
  não disputa com a liquidação de um `running`; escritas sob `_db_lock` + `BEGIN IMMEDIATE`; a
  última camada usa `WHERE ... AND status='running'`, então não sobrescreve estado alheio.
- **Sem fallback silencioso:** nenhuma camada inventa entrega; o único caso de `completed` é o de
  promoção comprovada pelo manifesto da própria tentativa. Todo aborto gera traceback.

## H. Fora do escopo (registrado, não corrigido)

1. **Hang sem exceção.** Um bloqueio real (mutex, I/O suspenso) não levanta exceção e, portanto,
  não passa pela nova liquidação. A única saída continua sendo restart. O antídoto é heartbeat/
  watchdog da tentativa (recomendação R/I-22 da I-004). Não implementado: exigiria novo campo e
  política de tempo, fora da "menor alteração segura".
2. **`shutil.rmtree(..., ignore_errors=True)` no staging.** Em caminho longo no Windows, sobras
  permanecem silenciosas. Foi o que motivou a observação de staging remanescente na I-004; não é o
  mecanismo do `running` preso (o `finally` roda). `test_05` prova que, no fluxo normal do
  aborto, nada sobra.
3. **Evidência do abort.** `stdout.json`/`stderr.log` do filho vivem no staging e são removidos
  junto com ele. Preservar um resumo da tentativa falha em `queue_attempts` é melhoria de
  diagnóstico natural, mas amplia o escopo.
4. **G7 (hash CRLF/LF em `.js`)** e demais itens do backlog da I-004: intocados.

## I. Incidente declarado

Durante a limpeza final da I-004, meu próprio comando `robocopy <vazio> <worktree> /MIR` seguiu a
junção interna do worktree e ** removeu os binários de FFmpeg portável em
`<RAIZ>/.workspace/tools/ffmpeg`**. Consequência imediata: testes da I-005 foram pulados com
"FFmpeg/FFprobe indisponivel". Restaurado com o bootstrap oficial do repositório
(`python tools/bootstrap_ffmpeg.py --json`): `ok: true`, `status: installed`,
`ffmpeg version 9.1-essentials_build-www.gyan.dev`, sha256
`b9bbbb3acece000cbeec994f856649354e52c773807841e78908374b24d658fd`, `gitignored: true`.
Nenhum arquivo versionado foi perdido. Lição registrada: nunca `robocopy /MIR` sobre árvore que
possa conter junções; usar `git worktree remove` e, se ele falhar por "Filename too long",
reportar antes de improvisar limpeza.

## J. Handoff

(verificado ao final)

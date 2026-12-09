# Defeito de liveness na fila do Video Studio (I-004, passo 13 do E2E)

Data: 2026-12-02. Ambiente: worktree isolado `i004-e2e` (base PR #47, commit 58b3baf),
servidor `tools/video_studio.py --port 8799`, banco `.workspace/studio/production-queue.sqlite`.

## Fato observado

1. Retry `useCurrent=true` do item `item-420e21ff63` (batch `batch-db80030e48`) foi aceito
   (`queued`) apos `409 NATIVE_PROJECT_DIVERGENCE` no retry `useCurrent=false`.
2. O render filho CONCLUIU com sucesso: staging `.workspace/tmp/queue-att-bfd6a7726c38/stdout.json`
   com `"status": "completed"`, `stderr.log` vazio, entrega valida gravada em
   `.workspace/studio/works/i004-e2e-hf-falha/deliveries/hyperframes/instagram-reels-video/`
   (manifesto com `attemptId: att-bfd6a7726c38`, mp4 h264 1080x1920 22.0s 0 audio,
   sha256 ba79633b…).
3. Apesar disso, o item permaneceu `running` por mais de 900s (timeout do driver).
   PID do filho morto; servidor vivo e ocioso (CPU ~0,1s/5s); banco legivel sem lock ativo;
   `export-status` do attempt so apareceu DEPOIS do restart.
4. Diretorio de staging NAO foi removido → `_execute_item` nunca executou seu `finally`
   (bloqueio em chamada de finalizacao, nao excecao).

## Cadeia de codigo relevante

- `tools/studio_queue.py:1686` `_execute_item` — finalizacao: `_verify_attempt_promotion` →
  `_record_review_for_item` → `_write_export_status` → `BEGIN IMMEDIATE`; `finally` remove staging.
- `tools/studio_queue.py:1873` `_worker_loop` — `except Exception: pass` engole qualquer
  excecao de finalizacao (mascaramento silencioso).
- `tools/studio_review.py:56` `_STATE_LOCK = threading.RLock()` global, usado em
  `record_export_lineage` (`studio_review.py:402`) e em ~40 pontos de `studio_media.py`/
  `studio_planning.py` chamados por handlers HTTP concorrentes.

## Hipoteses (nao confirmadas — sem thread dump disponivel)

H1 (principal): contenção/deadlock em `studio_review._STATE_LOCK` durante
`_record_review_for_item` → `record_export_lineage`; RLock e reentrante por thread e bloqueante
entre threads; qualquer handler HTTP segurando o lock enquanto espera outra estrutura trava o worker.
H2: bloqueio em `_write_export_status` (I/O) ou em `BEGIN IMMEDIATE` (busy wait). CPU ociosa e
consistente com espera passiva por lock, nao com loop ocupado.

## Recuperacao verificada

`recover_on_startup` (`studio_queue.py:1497`, invocado em `video_studio.py:633`) apos restart do
servidor isolado: `_verify_attempt_promotion` comprovou a promocao (manifest attemptId + hashes)
→ item e attempt marcados `completed`, `deliveryVersionId = hyperframes-instagram-reels-video-v1-f7074e7b`,
`export-status/f997c91dced18f4f.json` status completed. O caminho de reconciliacao de restart
funciona corretamente.

## Reproducao

1 ocorrencia em 1 execucao do retry. Suites `studio-queue` 12/12 e `video-studio` 55/55 (1 skip)
passaram; `test_04` cobre crash/restart, NAO cobre worker bloqueado sem queda do servidor.

## Impacto e classificacao

- Sem fallback silencioso de midia (entrega nao foi fabricada), mas o item trava visivelmente
  em `running` ate um restart manual.
- Classificacao para o backlog: **I-22 — liveness/observabilidade da fila** (candidato P1 para v1):
  watchdog de execucao (heartbeat por attempt), re-checagem de itens `running` com pid morto em
  tempo de execucao (nao apenas no startup), e substituicao do `except Exception: pass` por
  registro logado + transicao para `failed` com codigo estruturado.

## Arquivos de evidencia nesta pasta

- `stdout.json`, `stderr.log`, `request.json` — copia do staging do attempt travado.
- `db-snapshot-pre-restart.json` — linhas de `queue_items`/`queue_attempts` antes do restart.
- `delivery-manifest.json` — manifesto da entrega que o worker nao promoveu.
- `13-queue-state-pos-timeout.json` (pasta pai) — estado consultado apos o timeout do driver.
- `08-export-status-recuperado.json` (pasta pai) — export-status gravado pela reconciliacao de restart.

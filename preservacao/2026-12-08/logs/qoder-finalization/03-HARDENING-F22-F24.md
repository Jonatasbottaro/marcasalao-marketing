# 03 — Hardening Q05-F24 e Q05-F22 (ONDA 1)

Missão QODER-06, etapas E e F. Escopo autorizado: §4 "Corrigir F22 e F24 no mecanismo auxiliar".
Nada aqui foi commitado, enviado, mesclado ou publicado (§4, G30).

Raiz usada nesta estação: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
(saída de `git rev-parse --show-toplevel`).

## 1. Fato medido antes da correção

| Item | Valor medido | Como |
| --- | --- | --- |
| Driver ativo | `.workspace/logs/qoder-foundation/continuity/qf.py` sha256 `6f06639afd5e…`, 1432 linhas | `sha256sum`, `wc -l` |
| `history-append` ativo | apenas `json.loads` + `setdefault("at")` + append — `qf.py:1255-1267` | leitura |
| Histórico real | 9 linhas, **9 conjuntos de chaves distintos**, 7 grafias de `result`, colisão `completed`/`COMPLETED`, `kind` ausente em 3 linhas | `RUN-HISTORY.jsonl` |
| Árvore duplicada | `.workspace/worktrees/r42/.workspace/` com **62 arquivos**, incluindo o log de N.4 `2026-12-07T2212Z-N4-fluxo-operacional-ui.md` | `find … -type f | wc -l` |
| Mecanismo gerador | `main()` do candidato fazia `os.makedirs(a.root, exist_ok=True)` **antes** de qualquer checagem de raiz | leitura |
| `lockReleased` | `CURRENT-STATE.json` dos runs 4 e 5 guarda `lockReleased:false` para sempre, apesar de `lock-release` ter devolvido `{"result":"RELEASED","verified":true}` | `state-read` + leitura do `.prev` |
| Divergência exec5 | a linha 9 autodeclara `result:"CIRCUIT_OPEN"` enquanto `breaker-status` do mecanismo permanece `CLOSED`/`opens 0` | `RUN-HISTORY.jsonl` vs `BLOCKERS.json` |

A QODER-05 registrou "4 formas em 8 linhas". **Correção factual:** medido agora são 9 linhas e 9
formas. O defeito é mais grave do que o relatório afirmava.

Correção factual adicional, ainda pendente de reflexão no backlog: QODER-05 e §14 da missão dizem
"19 itens `proposed`". Medido em `BACKLOG.json`: **32 `proposed`**, 8 `autonomous`,
3 `needs-holder-approval`.

## 2. F24 — contrato de histórico (validável, não costumeiro)

Implementado no candidato `.workspace/logs/qoder-context/staging/tools/qoder_continuity.py`:

- **§E.1 schema.** `SCHEMA_HISTORY = "qoder-foundation/history@2"`. Novos eventos exigem
  `schemaVersion: 2` + `eventId`, `eventType`, `runId`, `sessionId`, `at`. Ausência de
  `schemaVersion` → recusa antes de qualquer escrita.
- **§E.2 enum.** `HISTORY_RESULTS` fechado, 10 valores, **caixa parte do contrato**: `completed`
  é recusado, `COMPLETED` aceito. Os dois entraram porque foram medidos no histórico real, não por
  preferência estilística. Variante discriminada: `NO_ELIGIBLE_WORK`, `CIRCUIT_OPEN`, `NEEDS_HUMAN`,
  `BLOCKED`, `SKIPPED_BUSY` dispensam `taskId`; resultados produtivos o exigem.
- **§E.3 retrocompatibilidade.** Nenhum registro legado é reescrito. A normalização é de **leitura**:
  `history-read --contract` classifica cada linha (`contract` ∈ `qoder-foundation/history@2` |
  `legacy` | `corrompida`), lista `missingRequired`, marca `resultForaDoEnum` e `hashCapturado`.
  `history-append` recusa legado — legado é lido, nunca anexado às cegas.
- **§E.4 integridade da evidência.** `cmd_history_append` valida a existência de cada referência,
  recalcula o sha256 **pelo mecanismo** (o hash enviado pelo autor é confrontado, não copiado — H-09),
  grava `evidenceSha256` e `appendedAtUtc` do relógio do instrumento. `history-verify` reconfronta os
  hashes contra o disco agora e sai `EVIDENCE_DIVERGENT` (exit 2) com a referência divergente nomeada.
- **§E.5 ordem de fechamento.** `closure-status` nomeia o estado parcial em vez de deixá-lo implícito:
  `IN_PROGRESS` → `PARTIAL_CLOSURE` (estado escrito sem evento final) → `AWAITING_LOCK_RELEASE`
  (evento final, trava viva) → `CLOSED`. `lock-release` agora estampa `lockReleased:true` no
  `CURRENT-STATE.json` do próprio run (`stamp_state_released`), e não toca checkpoint de outro run.
- **Idempotência.** Mesmo `eventId` com payload autoral idêntico → `DUPLICATE_IGNORED` (exit 0).
  Mesmo `eventId` com payload diferente → `REFUSED evento-duplicado-divergente` (§E.3 proíbe
  reescrever evento de run encerrado).

## 3. F22 — raiz operacional como verificação

- `nested_operational_root()` inspeciona a assinatura `.workspace/worktrees/<x>/.workspace/…`
  no caminho **resolvido e normalizado**: `..`, separador misto e caixa não burlam (R-05).
- A guarda entra em `main()` **antes** de `os.makedirs(a.root, exist_ok=True)`, que era o mecanismo
  que materializava a árvore aninhada. Consequência verificada: recusar não cria o diretório (R-01).
- `root-audit` é o comando de diagnóstico do vigia: resolve raiz, `control-plane`, cwd e reporta
  `nestedOperationalTree` com `suggestedRoot`. Ele mesmo é isento da recusa prévia porque mede em vez
  de escrever — e **não** chama `makedirs`.
- Diretório legítimo não é bloqueado (R-02): `.workspace/logs/…` e `.workspace/tmp/…` continuam
  aceitando `lock-acquire`, conforme §10 "não bloquear diretórios legitimamente autorizados".
- Executar a partir de uma worktree real (`.git` arquivo) não desloca a raiz nem cria `.workspace`
  aninhada (R-03) — a evidência continua lida no checkout principal.

Limite declarado: `--root` fora do projeto continua sendo regra de política do AGENTS.md, não deste
código. As fixtures sintéticas moram legitimamente ao lado do checkout falso; o que o mecanismo
garante é a assinatura de árvore duplicada. Registro isso para ninguém ler R-05 como confinação total.

## 4. Red → Green (evidência gravada)

| Fase | Manifest | Resultado medido |
| --- | --- | --- |
| RED | `.workspace/logs/qoder-context/evidencias/q06-RED.json` | 42 casos, **19 falhas**, 0 erros, 1 omitido, alvo sha `29db5650de33…` |
| Verde intermediário | `evidencias/q06-GREEN-1.json` | 41/42, 1 erro em CTX-18 (reconciliação abaixo) |
| GREEN | `evidencias/q06-GREEN.json` | **42 casos, 0 falhas, 0 erros, 0 omitidos**, REAL 37 / SIMULACAO 4 / NAO_COMPROVADO 1 |

Comando real executado (suíte completa, linha de base = driver ativo):

```
QODER_CTX_BASE="<RAIZ>/.workspace/logs/qoder-foundation/continuity/qf.py" \
QODER_CTX_REPORT="<RAIZ>/.workspace/logs/qoder-context/evidencias/q06-GREEN.json" \
python tests/test_qoder_continuity.py     # cwd: <RAIZ>/.workspace/logs/qoder-context/staging/tools
```

**Reconciliação de suíte anterior (§E.6 "preservar as suítes anteriores").** CTX-18 anexava três
eventos `{"runId": "r-ctx18"}` — exatamente o formato que F24 passa a proibir. O teste foi
reconciliado, não enfraquecido: os três eventos ganharam `eventId` distinto, `taskId` e evidência, a
asserção "3 linhas, append-only" permanece, e o payload sem schema virou **asserção explícita de
recusa**. Registro aqui porque alterar teste próprio precisa ser declarado.

Casos que já passavam antes da implementação e por isso **não** contam como prova de defeito, apenas
como teste de restrição: H-06, R-02, R-03. H-17 falhou pelo defeito real (`AssertionError: False !=
True` com `lockReleased:false` no estado e `RELEASED verified:true` na liberação), não por comando
ausente — a correção é a do §E.5, não a do parser.

Mapeamento §E.6 (14 obrigatórios) → suíte: válido H-01, inválido H-02, campo ausente H-03, resultado
desconhecido H-04, legado H-12, `NO_ELIGIBLE_WORK` sem `taskId` H-06, evidência inexistente H-08,
evidência modificada H-14, hash incorreto H-09, interrupção no fechamento H-16, repetição idempotente
H-10, evento duplicado H-11, histórico parcialmente corrompido H-13, observador independente H-15.
Extras: H-05 (caixa), H-17 (`lockReleased`). Etapa F: R-01..R-05 mais CTX-01/02/13/14 (raiz, worktree,
cwd inesperado, espaços, symlink/junction, escape).

## 5. Defeitos corrigidos no meu próprio material de teste (Q05-F23)

`subprocess.run` sem `encoding=` em CTX-14 (`mklink`) e CTX-20 (`git`) — em estação com codepage
não-UTF-8 isso deita a suíte. Ambos agora usam `encoding="utf-8", errors="replace"`.

Também corrigi **o F22 em pessoa**: `QODER_CTX_REPORT` relativo ao cwd criou
`staging/evidencias/`. Movi o manifesto para `qoder-context/evidencias/`, removi a pasta criada e
endureci o harness — caminho relativo agora resolve na raiz do checkout e imprime o aviso
`QODER_CTX_REPORT-relativo-resolvido-na-raiz`. A correção é de mecanismo, não de atenção.

## 6. Estado: o que **não** foi feito e por quê (bloqueio declarado)

O `qf.py` ativo **não** foi substituído. Motivo medido, não prudência genérica: a linha 9 do
histórico vivo — produzida pela própria automação QODER-03 às 01:45:06Z — não tem `schemaVersion`,
nem `eventId`, nem `eventType`. Implantar o contrato estrito no driver ativo hoje faria o próximo
tick (≈03:40Z) receber `REFUSED` ao fechar o run, deixando trava e fechamento parcial. Isso é pior
que o defeito atual.

Pré-condições da implantação, nesta ordem:

1. Reconciliar o prompt recorrente da QODER-03 ao `history@2` (ou adicionar janela de transição
   explícita e datada, declarada como tal — não silentemente).
2. Pausar o job antes da troca. `mcp__builtin__qoder_cron` está **desconectado** nesta sessão; sem
   ele não há mecanismo suportado para pausar, e §11 proíbe inventar agendamento externo.
3. Troca atômica com backup `.pre-qoder06`, conferir sha256 depois, e `root-audit` + `closure-status`
   + `history-verify` como smoke imediato.
4. Rollback comprovado: restaurar o backup e reconferir o sha `6f06639afd5e…`.

Árvore aninhada existente (62 arquivos) foi **preservada**, conforme §10 "não remover diretórios
existentes sem autorização". A migração proposta é mover `logs/r42/runs/*` para
`<RAIZ>/.workspace/logs/r42-integracao/runs/` e manter o log de N.4 versionável — decisão do titular.

## 7. Arquivos desta entrega

- `.workspace/logs/qoder-context/staging/tools/qoder_continuity.py` — sha256 `86042acc8422…`,
  2019 linhas (+366 sobre a base QODER-05 `29db5650de33…`, 1653 linhas).
- `.workspace/logs/qoder-context/staging/tools/tests/test_qoder_continuity.py` — sha256
  `efb6a4fb6a73…`, 1099 linhas, 42 casos.
- `q06-RED.json`, `q06-GREEN-1.json`, `q06-GREEN.json` em `.workspace/logs/qoder-context/evidencias/`.
- Histórico vivo: 9 linhas, sha256 `bdf8a40a7694b3e8…`, mtime inalterado em 01:45:06Z → **preservado**
  (G09).

Nada deste trabalho está no Git. Tudo está sob `<RAIZ>/.workspace/`, fora do versionamento por regra
de estação, e exige autorização explícita do titular para virar commit (etapa Q).

# ETAPA J — Contabilidade operacional (finding Q06-F01)

Missão: MKT-FINAL-00. Data de execução: 08/12/2026. Estação: ESCRITORIO.
Raiz usada: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (valor de `git rev-parse --show-toplevel`).
Branch de trabalho: `integration/qoder-continuity` @ `6568f5f`, worktree `<RAIZ>/.workspace/worktrees/f00c`.

Rótulos de evidência: **[medido]** = executado nesta estação, com saída lida; **[lido]** = conteúdo de arquivo
lido, sem execução; **[declarado]** = afirmação de terceiro/artefato, não verificada aqui;
**[deduzido]** = inferência minha a partir de medições; **[não comprovado]** = sem mecanismo que prove.

---

## 1. Finding tratado

**[declarado]** `.workspace/logs/qoder-finalization/05-FINDINGS-CONSOLIDADOS.json`, Q06-F01, severidade P1,
cesta B, estado aberto: *"o histórico autodeclara CIRCUIT_OPEN enquanto a ferramenta registra circuito
CLOSED"*. O relatório anterior descreve ainda contagem 1 de 2, checkpoint `lockReleased: false` e trava
efetivamente liberada.

**[medido]** A metade do sintoma relativa ao *checkpoint* já estava corrigida no artefato de staging:
`stamp_state_released` (linhas 548–572 do staging) reescreve `CURRENT-STATE.json` com `lockReleased = True`
quando o dono do estado é o run que libera a trava, e o caso H-17 da suíte de 42 prova esse comportamento.
A metade que remained aberta é a **declaração autoral no histórico**: nada confrontava o `result` escrito
pelo autor com o estado que o próprio mecanismo mede.

## 2. Causa raiz

**[medido]** `validate_history_event` (staging, linhas 1680–1750) valida exclusivamente **forma**:
`schemaVersion == 2`, campos de `HISTORY_REQUIRED_ALWAYS`, `eventType` no enum, `result` no enum,
regra de `taskId`, `verdict` em evento final, existência da evidência e hash. Nenhuma linha do módulo
lia `BLOCKERS.json` ou `RUN.lock` no caminho de `history-append`. Consequência: o autor podia gravar
`result: "CIRCUIT_OPEN"` com o circuito `CLOSED`, ou `lockReleased: true` com a trava presente, e o
mecanismo anexava a linha como se fosse um fato medido.

**[deduzido]** Essa é a razão pela qual o relatório anterior divergiu do estado real: o relatório foi
derivado de uma declaração autoral, e não de uma medição do mecanismo.

## 3. Reprodução em fixture sintética

**[medido]** Fixture em `<RAIZ>/.workspace/tmp/mkt-final-00/homolog-corrigido/` e nos diretórios
`ctb-*` criados pela nova suíte. A reprodução usa o módulo de staging **sem** a correção:

| Cenário | Estado montado | Declaração autoral | Comportamento do staging (sem correção) |
| --- | --- | --- | --- |
| Q06-F01 metade 1 | `BLOCKERS.json` com `circuit.state = CLOSED`, um bloqueio registrado | `result = CIRCUIT_OPEN` | `APPENDED`, exit 0 — aceito sem confronto |
| Q06-F01 metade 2 | `RUN.lock` presente (`lock-acquire`) | `lockReleased = true` | `APPENDED`, exit 0 — resultado futuro gravado como realizado |
| Q06-F01 metade 2, inverso | `RUN.lock` ausente | `lockReleased = false` | `APPENDED`, exit 0 — posse inexistente affirmada |

**[medido]** Evidência: `.workspace/tmp/mkt-final-00/evidencia-contabilidade-RED-contra-staging.txt`
— `Ran 14 tests`, `FAILED (failures=6, errors=6)`, `EXIT_PYTHON=1`.

## 4. Camada corrigida

**[medido]** A correção foi aplicada **no módulo do driver**, na worktree isolada, em
`tools/qoder_continuity.py` — e não na suíte de 42 casos, que permanece byte-idêntica ao staging
(sha256 `efb6a4fb6a73225c849422667fc4af30345b5088dbf5743eee335b40f20d7c59`, confirmado nos dois caminhos).
O driver ativo `qf.py` e o artefato de staging **não foram tocados**.

Aditos ao módulo:

| Elemento | Papel |
| --- | --- |
| `MECHANISM_FIELDS` | campos que o mecanismo acrescenta; fora da visão autoral |
| `REASON_CIRCUITO_MEDIDO`, `REASON_TRAVA_MEDIDA`, `CIRCUIT_DESCONHECIDO` | vocabulário das recusas |
| `measured_snapshot(root)` | lê `BLOCKERS.json` e `RUN.lock`; `BLOCKERS.json` ausente → `DESCONHECIDO`, nunca `CLOSED` |
| `state_distinction(rec, measured)` | intenção / liberação efetiva / confirmação posterior / estado desconhecido |
| `confront_declared(rec, measured)` | devolve a contradição, ou `None` |
| `declared_unverified(rec, measured)` | afirmações que a medição não alcança |
| `measured_payload(rec, measured)` | `measuredState` gravado na linha, com `measuredAtUtc` |

Ordem deliberada em `cmd_history_append`: validação de forma → **checagem de duplicata por `eventId`** →
medição e confronto → append. A idempotência vem antes do confronto para que refazer o fechamento de um
evento já registrado não dependa do estado medido agora.

`author_view` passou a filtrar `MECHANISM_FIELDS` (antes filtrava três campos fixos), o que preserva
H-10/H-11 e é o que o caso J-10 verifica.

**[medido]** Diff contra o staging: **+99 linhas adicionadas, 2 removidas** (as duas linhas do filtro de
`author_view`). Tamanho 93.078 B → 97.994 B. sha256 do módulo corrigido:
`ef944e4b11eb061e38ccfd28e906ab2fcc9db87028d8ec47fa6d0462506cc495`.

## 5. Distinção dos quatro estados

**[medido]** `measuredState.distincao` é gravado em cada linha e devolvido em cada recusa:

| Chave | Origem | Semântica |
| --- | --- | --- |
| `intencaoDeLiberacao` | declaração autoral `lockReleased` | `true` / `false` / `null` quando o autor não se manifesta |
| `liberacaoEfetiva` | **medição** (`not RUN.lock presente`) | fato do mecanismo no instante do append |
| `confirmacaoPosterior` | estruturalmente `false` | o mecanismo não pode registrar como realizada uma confirmação que ainda não ocorreu |
| `estadoAindaDesconhecido` | `circuit.state == DESCONHECIDO` | `BLOCKERS.json` ausente |

**[deduzido]** `confirmacaoPosterior` ser sempre `false` é uma decisão de desenho, não uma medição: é a
forma de impedir que o mecanismo projete para o futuro. Se o titular quiser que esse campo passe a
refletir uma confirmação lida de outro artefato, isso é uma mudança de contrato, não um ajuste.

Regras de recusa (só quando a medição **contradiz** a declaração):

- `result == "CIRCUIT_OPEN"` com circuito medido diferente de `OPEN` e diferente de `DESCONHECIDO`
  → `REFUSED`, `reason = resultado-contradiz-circuito-medido`.
- `lockReleased` booleano com `lockReleased == trava presente` → `REFUSED`,
  `reason = liberacao-contradiz-trava-medida`. Cobre as duas direções: declarar liberação com a trava
  presente (resultado futuro como realizado) e declarar posse com a trava ausente (afirmação obsoleta).

Regra de aceitação marcada: `result == "CIRCUIT_OPEN"` com circuito `DESCONHECIDO` é **aceito** e a
linha recebe `declaredUnverified: ["circuit"]` — não é recusado, e não é tratado como comprovado.

## 6. Casos executados

Suíte nova: `tools/tests/test_qoder_continuity_contabilidade.py`, 23.695 B,
sha256 `ed51fcd2ecb5d359b7bb696def10d07ff21e7e3bd1b708b573e60618e4c28fa0`, `unittest`, 14 casos.
Todos os casos são **REAL**: o driver é executado como processo real contra fixture em disco.

| ID | Cenário exigido | Expectativa | Resultado medido | Classe |
| --- | --- | --- | --- | --- |
| J-01 | 1. Circuito fechado | append aceito; `measuredState.circuit.state = CLOSED`; `declaredUnverified = []` | APPENDED, exit 0, campos conferidos | REAL |
| J-02 | 2. Primeiro bloqueio | `BLOCK_RECORDED`, circuito CLOSED; `CIRCUIT_OPEN` recusado; `BLOCKED` aceito | recusa `resultado-contradiz-circuito-medido`, histórico vazio; depois APPENDED | REAL |
| J-03 | 3. Segundo bloqueio equivalente | `consecutive = 2` → `CIRCUIT_OPEN`; aí a declaração é coerente | exit 2 no breaker; APPENDED com `circuit.state = OPEN` | REAL |
| J-04 | 4. Circuito aberto | resultado que não afirma o circuito continua aceito; divergência **visível** na linha | APPENDED, `result = PROGRESSED`, `measuredState.circuit.state = OPEN` | REAL |
| J-05 | 5. Resolução autorizada | `breaker-close` com evidência fecha o circuito; a declaração volta a ser recusada; histórico anterior intacto | `CIRCUIT_CLOSED`; recusa; 1 linha preservada com `OPEN` | REAL |
| J-06 | 6. Trava ainda presente | `lockReleased = true` recusado; `lockReleased = false` aceito; trava não é tocada | recusa `liberacao-contradiz-trava-medida`; `RUN.lock` presente; depois APPENDED | REAL |
| J-07 | 7. Liberação confirmada | com trava ausente, `lockReleased = true` é aceito e a medição fica na linha | APPENDED, `lock.present = false` | REAL |
| J-08 | 8. Falha após liberação | `BLOCKED` + `lockReleased = true` aceito; `lockReleased = false` recusado | APPENDED; recusa; 1 linha no total | REAL |
| J-09 | 9. Encerramento parcial | `PARTIAL_CLOSURE` → `AWAITING_LOCK_RELEASE` → `CLOSED`, com `pending` nomeado | estágios medidos nessa sequência | REAL |
| J-10 | 10. Recuperação idempotente | reappend do mesmo evento segue `DUPLICATE_IGNORED` mesmo com o estado medido mudando; payload divergente segue recusado | `DUPLICATE_IGNORED`; `evento-duplicado-divergente`; 1 linha | REAL |
| J-11 | 11. NO_ELIGIBLE_WORK | aceito sem `taskId` e com `taskId` | 2 APPENDED, `taskId = null` na primeira | REAL |
| J-12 | 12. Ausência de taskId | `PROGRESSED`/`COMPLETED`/`VALIDATED` sem `taskId` recusados; `BLOCKED`/`NEEDS_HUMAN`/`SKIPPED_BUSY` aceitos | 3 recusas sem gravar, 3 APPENDED | REAL |
| J-13 | extra — estado ainda desconhecido | sem `BLOCKERS.json`: circuito `DESCONHECIDO`, `CIRCUIT_OPEN` aceito com `declaredUnverified = ["circuit"]` | APPENDED; `source = ausente`; `distincao.estadoAindaDesconhecido = true` | REAL |
| J-14 | extra — recusa não toca arquivos | hash de `BLOCKERS.json`, `RUN.lock` e `RUN-HISTORY.jsonl` idêntico antes e depois da recusa | hashes iguais; `RUN-HISTORY.jsonl` não criado | REAL |

J-13 e J-14 não estão na lista de 12 cenários; foram acrescentados porque a missão exige distinguir
explicitamente "estado ainda desconhecido" e porque uma recusa que escreve algo não é uma recusa.

## 7. Ciclo red → green

| Execução | Alvo | Comando | Resultado medido |
| --- | --- | --- | --- |
| RED | módulo de staging (sem correção) | `QODER_CTX_ALVO=<staging>/qoder_continuity.py python -m unittest test_qoder_continuity_contabilidade` | `Ran 14 tests`, `FAILED (failures=6, errors=6)`, `EXIT_PYTHON=1` |
| GREEN | módulo da worktree (corrigido) | `python -m unittest test_qoder_continuity_contabilidade -v` | `Ran 14 tests`, `OK`, `EXIT_PYTHON=0` |

**[medido]** As 2 exceções do RED são J-09 e J-12, que passam nos dois alvos por serem guardas de
comportamento que já existia — a correção não os criou nem os alterou.

**[medido]** Correção de defeito do próprio teste durante o ciclo, registrada por honestidade:
(i) J-14 indexava o dicionário de hashes por um caminho absoluto em vez do nome relativo — corrigido
antes do GREEN, para que a falha do RED fosse por ausência do mecanismo e não por erro do teste;
(ii) J-10 chamava `h2()` duas vezes, e `h2()` gera `at` novo a cada chamada, de modo que o "mesmo evento"
não era o mesmo — corrigido reutilizando o payload, para que a idempotência fosse testada de fato.

Evidências:
`.workspace/tmp/mkt-final-00/evidencia-contabilidade-RED-contra-staging.txt`,
`.workspace/tmp/mkt-final-00/evidencia-contabilidade-GREEN.txt`.

## 8. Ausência de regressão

Todas as execuções abaixo usaram o módulo **corrigido** como alvo.

| Suíte | Comando / origem | Resultado medido |
| --- | --- | --- |
| 42 casos (CTX + H + R) | `python -m unittest discover -s <staging>/tools/tests -p test_qoder_continuity.py`, com `QODER_CTX_ALVO` = módulo da worktree e `QODER_CTX_BASE` = driver ativo `qf.py` | `Ran 42 tests`, `OK`, `EXIT_PYTHON=0`, 42 linhas `[PASS]` |
| Sintética homologada (T01–T18) | `python synthetic_tests.py` em `homolog-corrigido/`, com `QODER_CONTROL_PLANE` | `18/18 PASS (REAL=17, SIM=1)`, `EXIT_SYNTH=0` |
| Regressão QA-AUTO (01–18) | `python regression_qoder04.py` em `homolog-corrigido/`, com `QODER_CONTROL_PLANE` | `18/18 PASS (REAL=16, SIM=2)`, `EXIT_REGR=0` |

Evidências: `.workspace/tmp/mkt-final-00/suite42-pos-correcao.txt`,
`evidencia-corrigido-synthetic.txt`, `evidencia-corrigido-regression.txt`.

**[medido]** A suíte de 42 casos não foi modificada: os dois arquivos (staging e worktree) têm o mesmo
sha256 `efb6a4fb…`. A correspondência com a evidência histórica de 42/42 fica preservada.

## 9. Limitações e decisões pendentes

1. **[medido]** A suíte de 42 casos **não roda dentro de uma worktree**: `find_repo_root` sobe até o
   `.git` da worktree e `TMPBASE` cai em `.workspace/worktrees/<x>/.workspace/`, que o próprio driver
   recusa com `raiz-operacional-duplicada` (medido antes desta etapa: 34 falhas, 2 omitidos). A validação
   de regressão foi feita a partir do checkout principal, apontando `QODER_CTX_ALVO` para o módulo da
   worktree. A suíte nova resolve `TMPBASE` por `git rev-parse --git-common-dir` e por isso roda nos
   dois lugares. **Decisão pendente para o titular:** corrigir `find_repo_root`/`TMPBASE` da suíte de 42
   casos é uma alteração da suíte homologada, fora do escopo desta etapa.
2. **[medido]** Nada foi commitado. A worktree `f00c` tem exatamente 3 arquivos não rastreados
   (`tools/qoder_continuity.py`, `tools/tests/test_qoder_continuity.py`,
   `tools/tests/test_qoder_continuity_contabilidade.py`) e nenhuma modificação rastreada. Commit local
   depende dos gates da ETAPA S.
3. **[não comprovado]** A correção não foi exercitada contra o estado vivo da automação (`.workspace/logs/qoder-foundation/continuity/`),
   por decisão de escopo: a missão não autoriza tocar o estado operacional nem a automação.
4. **[deduzido]** `confirmacaoPosterior` sempre `false` é estrutural, não medido. Se o titular quiser que o
   mecanismo leia uma confirmação posterior de outro artefato, isso muda o contrato e exige novo ciclo.
5. **[medido]** O autor pode enviar `measuredState`/`declaredUnverified` no próprio payload; o mecanismo
   os sobrescreve. O mesmo já ocorria com `evidenceSha256` (validado e depois sobrescrito). Não foi
   adicionada recusa para campos de mecanismo declarados pelo autor, por estar fora do escopo do finding.

## 10. Arquivos desta etapa

Permanentes candidatos (na worktree, ainda não versionados):

- `tools/qoder_continuity.py` — 97.994 B, sha256 `ef944e4b11eb061e38ccfd28e906ab2fcc9db87028d8ec47fa6d0462506cc495`
- `tools/tests/test_qoder_continuity_contabilidade.py` — 23.695 B, sha256 `ed51fcd2ecb5d359b7bb696def10d07ff21e7e3bd1b708b573e60618e4c28fa0`
- `tools/tests/test_qoder_continuity.py` — inalterado, sha256 `efb6a4fb…`

Descartáveis (em `.workspace/tmp/mkt-final-00/`): `homolog-corrigido/`, `homolog-staging/`,
`homolog-ativo/`, `homolog-candidato/`, `probe/`, `run_suite_verbose.py`, e os arquivos
`evidencia-*.txt` / `suite42-pos-correcao.txt`.

Limpeza pendente registrada: `__pycache__` criado sob
`.workspace/logs/qoder-context/staging/tools/tests/` (pela execução da suíte de 42 a partir do checkout
principal) e sob `.workspace/tmp/mkt-final-00/homolog-*/`.

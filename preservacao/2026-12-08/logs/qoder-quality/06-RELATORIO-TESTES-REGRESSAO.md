# 06 — Relatório de testes de regressão

Missão QODER-04 · Etapa I · 2026-12-07 (UTC).

## 1. Classificação usada

| Classe | Significado |
| --- | --- |
| **REAL** | o caso exercita o módulo `qf.py` de verdade, num sandbox dentro de `<RAIZ>`, com arquivos e processos reais |
| **SIM** | o caso modela uma condição externa (por exemplo, a presença de `qoder_cron`) e prova a **decisão do módulo**, não o ambiente |
| **Estática** | verificação por leitura de código, sem execução |

Simulação **não** é prova de execução real do Qoder. Os casos `SIM` estão marcados como tais e não
sustentam, sozinhos, nenhum gate de homologação.

## 2. Suíte homologada — `synthetic_tests.py`

Arquivo de resultados: `continuity/synthetic-results.json`
`executedAtUtc: 2026-12-07T20:10:39Z` · Python `3.15.2` · sandbox dentro de `<RAIZ>` [medido]

| Total | Pass | Fail | REAL | SIM |
| --- | --- | --- | --- | --- |
| 18 | 18 | 0 | 17 | 1 |

| ID | Classe | Veredito | Caso |
| --- | --- | --- | --- |
| T01 | REAL | PASS | aquisição em ambiente limpo |
| T02 | REAL | PASS | retomada idempotente do mesmo run |
| T03 | REAL | PASS | mudança de identidade de sessão |
| T04 | REAL | PASS | concorrência: dois runs + corrida de 8 processos |
| T05 | REAL | PASS | heartbeat indevido |
| T06 | REAL | PASS | liberação indevida e liberação legítima |
| T07 | REAL | PASS | reivindicação de trava órfã |
| T08 | REAL | PASS | checkpoint inválido ou incompleto |
| T09 | SIM | PASS | TaskFlow indisponível |
| T10 | REAL | PASS | dependência circular, ID duplicado, critério ausente |
| T11 | REAL | PASS | estagnação: duas execuções bloqueadas com a mesma causa |
| T12 | REAL | PASS | recuperação do circuito aberto |
| T13 | REAL | PASS | conclusão de tarefa e progressão da fila |
| T14 | REAL | PASS | nenhuma tarefa elegível e guarda de autorização |
| T15 | REAL | PASS | conflito com a automação antiga |
| T16 | REAL | PASS | corrida de reivindicação: 8 reivindicadores na mesma trava órfã |
| T17 | REAL | PASS | corrida release × reivindicação |
| T18 | REAL | PASS | corrida heartbeat × reivindicação |

## 3. Suíte da missão — `regression_qoder04.py` (QA-AUTO-01…18)

Arquivo de resultados: `continuity/regression-qoder04-results.json`
`executedAtUtc: 2026-12-07T20:10:26.747Z` · Python `3.15.2` [medido]
Alvo: `qf.py` com SHA-256 `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e`
[medido — o arquivo atual tem exatamente esse hash]

| Total | Pass | Fail | REAL | SIM |
| --- | --- | --- | --- | --- |
| 18 | 18 | 0 | 16 | 2 |

| ID | Classe | Veredito | Caso |
| --- | --- | --- | --- |
| QA-AUTO-01 | SIM | PASS | agendador disponível e antiga desativada; domínio limpo |
| QA-AUTO-02 | REAL | PASS | `qoder_cron` indisponível e sem comprovação alternativa |
| QA-AUTO-03 | REAL | PASS | atestação válida do supervisor libera o domínio |
| QA-AUTO-04 | REAL | PASS | atestação expirada ou com validade acima do teto de 24 h |
| QA-AUTO-05 | REAL | PASS | atestação de outro repositório ou de outra estação |
| QA-AUTO-06 | REAL | PASS | atestação corrompida ou ilegível |
| QA-AUTO-07 | REAL | PASS | atestação válida com trava antiga viva (< 90 min) |
| QA-AUTO-08 | REAL | PASS | atestação válida com sessão de execução ativa |
| QA-AUTO-09 | REAL | PASS | contradição entre atestação e observação do agendador |
| QA-AUTO-10 | REAL | PASS | circuito aberto sem `qoder_cron`: suspensão lógica |
| QA-AUTO-11 | REAL | PASS | checkpoint só é escrito pelo dono da trava |
| QA-AUTO-12 | REAL | PASS | resolução formal do bloqueio com evidência, preservando histórico |
| QA-AUTO-13 | REAL | PASS | executor reiniciado: posse é o par (`sessionId`, `runId`) |
| QA-AUTO-14 | REAL | PASS | escrita de controle do supervisor não toca o estado operacional |
| QA-AUTO-15 | REAL | PASS | revogação local da atestação |
| QA-AUTO-16 | REAL | PASS | disparo agendado com circuito aberto: nenhuma aquisição |
| QA-AUTO-17 | REAL | PASS | checkpoint corrompido por escrita interrompida |
| QA-AUTO-18 | SIM | PASS | atestação idempotente: uma única vigente, anterior preservada |

## 4. Prova de que os testes detectam regressão (red-green)

Foi gerada uma cópia do módulo com quatro proteções removidas:

| Remoção | Efeito esperado |
| --- | --- |
| `atestacao-cega` | atestação deixa de ser validada |
| `checkpoint-sem-posse` | `state-write` aceita gravação sem posse da trava |
| `retomada-sem-sessionid` | `REACQUIRED` aceita outro `sessionId` |
| `selecao-sem-circuito` | `backlog-next` elege tarefa com circuito aberto |

Resultado contra a cópia enfraquecida: **18 casos, 10 aprovados, 8 reprovados**, e o conjunto de
reprovados foi **exatamente** o esperado — QA-AUTO-04, 05, 06, 10, 11, 13, 15 e 16.
`esperadoNaoDetectado: []` · `redGreenOk: true`. [medido]

A cópia enfraquecida foi removida depois da medição; o módulo versionado nunca foi alterado para
obter verde.

## 5. O que não foi testado

- Comportamento sob disparo **recorrente** do agendador (o experimento usou `trigger: manual`).
- Concorrência real entre duas execuções agendadas simultâneas (coberta apenas por corrida de
  processos no sandbox, T04/T16/T17/T18).
- Integração com TaskFlow no ambiente agendado (não sondada nesta execução).

## 6. Onde os testes vivem

`.workspace/logs/qoder-foundation/continuity/` — `synthetic_tests.py`, `regression_qoder04.py`,
`qf.py` e os dois arquivos de resultado. Permanecem **fora do Git** (dentro de `.workspace/`), como
artefato de estação; a portabilidade está tratada em `14-INVENTARIO-PORTABILIDADE.md`.

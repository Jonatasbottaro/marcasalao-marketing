# QODER-04 — Etapa S · Gates G01–G17

- Avaliado por: sessão supervisora interativa `30051992-5fc6-4e1f-918b-e375f352f681`
- Momento da medição: 2026-12-07T20:50Z–20:56Z
- `<RAIZ>`: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
- Regra aplicada (§24): nenhum GO completo com gate obrigatório não atendido; falha impeditiva não pode coexistir com job recorrente habilitado.

## Medições desta rodada

| Item | Valor medido |
| --- | --- |
| Job QODER-03 `83157160-3b31-4121-8ed6-71270fcf8f30` | `enabled: false`, `pauseReason: manual`, `nextRunAt: null`, `runningAt: null`, `lastRunAt: 1796674713081` (20:18:33Z), `lastRunStatus: succeeded`, `lastDurationMs: 1703418` (28,4 min), `revision: 2`, `expiresAt: 1797270003000` (2026-12-14T17:40:03Z), `permissionMode: auto`, `outputMode: independent`, `everyMs: 7200000`, âncora 2026-12-07T19:40:03Z, `model: efficient`, `workspaceId: 0df45163-cebc-45cc-909b-660e4196bc94` |
| Job antigo `5d018f81-f900-4e98-92f3-77791a119f64` | `enabled: false`, `pauseReason: manual`, `nextRunAt: null`, `lastRunAt: 1796656200018` (15:10:00Z), `lastRunStatus: succeeded`, `revision: 3`, `expiresAt: null` |
| Diretório de trava `.workspace/tmp/qoder02` | apenas `RUN.lock.guard`; nenhum `RUN.lock`, nenhum órfão |
| Órfão preservado | `.workspace/tmp/r42/RUN.lock.orphan-2026-12-07T1111Z.txt` (evidência, não trava) |
| Portas de Studio (86xx–90xx) | nenhuma em escuta (`netstat -ano`) |
| Processos `python` | nenhum vivo |
| Atestação | `att-00bee9b9571f10bfe86a0f5c`, `validUntilUtc` 2026-12-08T20:11:41Z, fonte `qoder_cron list` |
| Disjuntor | `CLOSED`, `opens 0`, `closedAtUtc` 2026-12-07T20:14:27.827Z |
| Backlog | 43 itens; `Q03 — N.5 testes negativos de campo` = `awaiting_validation` (P0); `Q03 — N.4 fluxo operacional pelo Studio` = `pending` (P1) |
| Checkpoint | `outcome: completed`, `nextEligible: Q03 — N.4`, `lockReleased: true`, 16 chaves |
| Diff na worktree r42 | `+31 / −0` em 2 arquivos rastreados; 1 arquivo novo não rastreado (`tools/ci_studio_preset_negative_proof.py`, 617 linhas) |
| Testes do run | prova negativa 29 linhas / 27 recusas / 2 lacunas, exit 0; `npm test` 1139/1132/0/7; `run_tests.py --fast` 555/0/0/3 em 36 módulos |
| Suítes QODER-04 | sintética 18/18 (17 REAL / 1 SIM); regressão 18/18 (16 REAL / 2 SIM); `redGreenOk: true` |
| Findings | 14 (P0 0 · P1 1 · P2 8 · P3 5); 11 abertos |

## Avaliação

| Gate | Estado | Base da evidência | Ressalva |
| --- | --- | --- | --- |
| G01 — Automação antiga comprovadamente desativada | ATENDIDO | `qoder_cron list` medido agora: `enabled: false`, `pauseReason: manual`, `nextRunAt: null`, último disparo 15:10:00Z; atestação do supervisor confirma | A comprovação é do supervisor interativo; o ambiente agendado não tem `qoder_cron` (Q04-F09) |
| G02 — Ausência de concorrência impeditiva | ATENDIDO | Nenhuma trava viva; nenhuma porta de Studio; nenhum processo `python`; nenhum job com `runningAt` | — |
| G03 — Mecanismo de continuidade íntegro | ATENDIDO | `qf.py` (sha256 `6f06639a…`) executou gate-check, domain-check, lock-acquire/heartbeat/release, backlog-validate/next/transition, state-write, history-append, breaker-record no run 2 | `qf.py` e os estados não são versionados: não sobrevivem a troca de estação (14-INVENTARIO-PORTABILIDADE) |
| G04 — Backlog válido | ATENDIDO | `backlog-validate` = VALID antes e depois da transição, segundo o relatório do run | — |
| G05 — Domain-check corrigido | ATENDIDO | Run 2: `domain-check` CLEAR, `blockingCount 0`, com flags reais e uma única sondagem de capacidade | — |
| G06 — Ausência de regressão nas proteções | ATENDIDO | Diff medido: `+31 / −0`; a única mudança de produto é um novo código de recusa (`PRESET_MEDIA_SUBTYPE_MISMATCH`) com teste de três disfarces e um controle coerente; allowlist não alterada | O candidato Q04-F05 (fechamento do disjuntor com bloqueios alheios abertos) permanece não aplicado, por decisão |
| G07 — Testes do incidente aprovados | ATENDIDO | Suíte sintética QA-AUTO 18/18 e regressão 18/18, com ciclo vermelho-verde verificado | 1 caso sintético e 2 de regressão são SIM, não REAL (registrado em 08-QUALITY-GATES) |
| G08 — Comprovação operacional válida | ATENDIDO COM RESSALVA | Atestação válida até 2026-12-08T20:11:41Z + execução real supervisionada com evidência em disco | O run declarou desvio de `/tmp` (Q04-F12) e o checkpoint usa `outcome: completed` para item em `awaiting_validation` (Q04-F14) |
| G09 — Circuit breaker recuperado formalmente | ATENDIDO | `BLOCKERS.json`: circuito `CLOSED`, `opens 0`, bloqueio `08898f233f087057` fechado às 20:14:27.827Z com 5 evidências | — |
| G10 — Prompt recorrente revisado | ATENDIDO | Job em `revision 2`; texto entregue ao run (15067 caracteres, sha256 `87c9f17f…`) confere com `11-PROMPT-QODER03-REVISTO.txt` | — |
| G11 — Permissões não ampliadas | ATENDIDO | `permissionMode: auto`; o run operou em Auto Approval e não pediu elevação | — |
| G12 — Checkpoint recuperável | ATENDIDO | `CURRENT-STATE.json` com 16 chaves, `lockReleased: true`, escrita atômica com `.prev` | — |
| G13 — Travas liberadas corretamente | ATENDIDO | Diretório de trava contém apenas `RUN.lock.guard`; `lock-release` no caminho de saída; nenhuma escrita em trava de terceiro | — |
| G14 — Próxima tarefa elegível identificada | ATENDIDO COM RESSALVA | `nextEligible: Q03 — N.4 fluxo operacional pelo Studio` (P1, `pending`); N.5 está em `awaiting_validation` | A missão indicava N.5 como candidata P0; ela agora depende de validação humana. A escolha final é do backlog e precisa de confirmação do titular |
| G15 — Experimento controlado no ambiente efetivamente agendado | ATENDIDO | Run 2 executou em sessão agendada real (`04af0b22…`, 20:18:33Z–20:46Z), com resultado PROGRESSED e trava adquirida e liberada | O job estava desabilitado; o disparo foi supervisionado, conforme §24 |
| G16 — Plano de suspensão lógica operacional | ATENDIDO | O prompt define o caminho `LOGICAL_SUSPENSION`/`CIRCUIT_OPEN` com pedido de pausa ao supervisor; a pausa real está aplicada (`pauseReason: manual` nos dois jobs) | O plano é do prompt e do `qf.py`; não há runbook versionado de pausa e retomada |
| G17 — Expiração e período experimental preservados | ATENDIDO | `expiresAt` inalterado (2026-12-14T17:40:03Z); atestação ≤ 24 h; QODER-04 não criada nem ativada; janela experimental de três execuções preservada (2 de 3 realizadas) | — |

## Resultado

- Gates atendidos: 17 de 17, sendo 15 sem ressalva e 2 com ressalva (G08, G14).
- Nenhum gate obrigatório não atendido. Portanto não se aplica a proibição de GO completo do §24.
- Pendências que não são gates, mas condicionam a operação: Q04-F09 (P1, renovação da atestação a cada 24 h) e Q04-F12 (P2, desvio de `/tmp`).
- A ativação da QODER-04 continua proibida: §26 exige três execuções reais limpas da QODER-03 e aprovação específica do titular. Hoje há duas execuções (a primeira bloqueada por falta de atestação, a segunda com progresso).

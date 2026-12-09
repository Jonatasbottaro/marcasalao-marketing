# 04 — Hardening do `domain-check`

Missão QODER-04 · Etapa E (P0) · 2026-12-07 (UTC).

Módulo: `.workspace/logs/qoder-foundation/continuity/qf.py`
SHA-256 auditado: `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` [medido]

## 1. O que foi corrigido

Antes, o `domain-check` só aceitava duas formas de comprovar que a automação antiga estava desativada:
`--old-job-disabled` (afirmação do executor) ou nada — e a ausência bloqueava. Como o executor não
dispõe de `qoder_cron` [medido — ver 02], a proteção era **impossível de satisfazer** no ambiente
agendado.

Agora existe um terceiro caminho, **comprovado e verificável**: a atestação do supervisor.

## 2. Ordem de decisão

```
domain-check
├── --old-job-observed-enabled  → SEMPRE bloqueia (sinal contraditório observado)
├── --old-job-disabled          → sinal de job aceito (leitura real do agendador pelo executor)
├── --attestation <arquivo>     → verifica a atestação
│     ├── válida                → sinal não bloqueante, com attestationId/observedAt/validUntil
│     └── inválida              → sinal de job BLOQUEANTE, com attestationProblems
└── (nenhum dos três)           → sinal de job BLOQUEANTE (comportamento original preservado)
```

As verificações independentes permanecem inalteradas: trava de outra automação, porta do Studio em
escuta, sessões de execução ativas.

## 3. Regras de validação da atestação

| # | Regra | Falha ⇒ |
| --- | --- | --- |
| 1 | Todas as 18 chaves presentes | bloqueio |
| 2 | `schema` exatamente `qoder-foundation/attestation@1` | bloqueio |
| 3 | `integrityHash` recomposto igual ao corpo canônico | bloqueio |
| 4 | `source` ∈ `("qoder_cron list",)` | bloqueio |
| 5 | `oldAutomationId` == automação antiga esperada | bloqueio |
| 6 | `oldAutomationEnabled` é `false` | bloqueio |
| 7 | `oldAutomationRunningAt` é `null` | bloqueio |
| 8 | `authorizedScope` == escopo esperado | bloqueio |
| 9 | Não revogada (campo `revoked` ou arquivo `.revoked.json`) | bloqueio |
| 10 | `repositoryIdentity` == identidade observada em `.git/config` | bloqueio |
| 11 | `stationIdentity` == hostname do executor | bloqueio |
| 12 | `observedAtUtc ≤ agora ≤ validUntilUtc` | bloqueio |
| 13 | `validUntilUtc − observedAtUtc ≤ 24 h` | bloqueio |
| 14 | `validUntilUtc ≤ newAutomationExpiresAtUtc` | bloqueio |
| 15 | `evidenceReference` existe em disco | bloqueio |

O `sha256` do corpo canônico **detecta corrupção; não é assinatura digital** — a autenticidade vem
do canal pelo qual o supervisor escreveu o arquivo, não do hash.

## 4. Revogação

- `attest-revoke --reason … --by-session-id …` grava `CONTROL-PLANE-ATTESTATION.revoked.json` e
  **preserva** a atestação original (não apaga histórico).
- Enquanto houver revogação, `attest-write` recusa nova emissão, salvo `--clear-revocation`
  explícito do supervisor.
- A revogação é verificada **antes** da validação do conteúdo.

## 5. Gate de entrada (`gate-check`)

Executado antes de qualquer trava, leitura de backlog ou trabalho:

- circuito `OPEN` ⇒ `LOGICAL_SUSPENSION`, `realDeactivation: false`, instrução para o supervisor
  pausar o agendamento; o executor não adquire trava e não elege tarefa.
- circuito `CLOSED` ⇒ `CLEAR`, com o veredito da atestação anexado.

## 6. Endurecimentos adicionais aplicados (menor correção robusta)

1. `lock-acquire` em `REACQUIRED` exige **o mesmo par** (`sessionId`, `runId`); mesmo `runId` com
   outro `sessionId` ⇒ `HELD_BY_OTHER`.
2. `state-write --lock-root` só aceita o checkpoint quando `ownerSessionId`/`ownerRunId` batem com a
   trava viva; sem posse ⇒ `REFUSED` e o arquivo anterior fica intacto.
3. `backlog-next` com circuito `OPEN` devolve `CIRCUIT_OPEN` (sem `id`), mantendo a lista de
   elegíveis apenas como diagnóstico (`eligibleIsDiagnosticOnly: true`).

## 7. Endurecimentos candidatos **não** aplicados

Registrados como findings, sem alteração do mecanismo homologado:

- **F-05** — `breaker-close` fecha o circuito mesmo quando restam bloqueios abertos de outras tarefas;
  foi adicionada apenas a saída `remainingOpenBlockers`, sem mudar a semântica.
- **F-06** — travas com nome `RUN.lock.orphan-*` permanecem não bloqueantes no `domain-check`, por
  decisão de preservar evidência histórica sem criar um segundo domínio de trava.

## 8. Testes que sustentam a correção

Suíte `regression_qoder04.py`: **18/18 PASS** (16 REAL, 2 SIM) [medido —
`continuity/regression-qoder04-results.json`, `executedAtUtc 2026-12-07T20:10:26.747Z`].

Casos diretamente ligados a este hardening: QA-AUTO-01, 02, 03, 04, 05, 06, 07, 08, 09, 15, 18.

Prova de que os testes detectam a regressão: com quatro proteções removidas de uma cópia do módulo
(`atestacao-cega`, `checkpoint-sem-posse`, `retomada-sem-sessionid`, `selecao-sem-circuito`), a
suíte reprova **exatamente** QA-AUTO-04, 05, 06, 10, 11, 13, 15 e 16 — 8 falhas esperadas, 0 falhas
inesperadas. [medido — `redGreenOk: true`]

## 9. Comprovação no ambiente real

| Comando | Resultado | Rótulo |
| --- | --- | --- |
| `domain-check --attestation` (supervisor) | `CLEAR`, `blockingCount 0` | [medido] 20:11Z |
| `gate-check --attestation` (executor agendado) | `CLEAR`, `GATE_EXIT=0` | [medido] 20:18:58Z |
| `domain-check --attestation` (executor agendado) | `CLEAR`, `blockingCount 0` | [medido] 20:19:31Z |

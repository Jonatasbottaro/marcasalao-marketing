# 03 — Contrato supervisor × executor

Missão QODER-04 · Etapa D · 2026-12-07 (UTC).

Este contrato separa **quem governa** de **quem executa**. Ele existe porque, no ambiente agendado,
`qoder_cron` não está disponível [medido — ver 02]: o executor não consegue ler nem alterar o
agendador, e portanto não pode provar estado do agendador nem se autodesativar.

## 1. Papéis

| Papel | Quem é | Identidade |
| --- | --- | --- |
| **Supervisor** | sessão interativa do titular | sessão injetada pelo hook; nunca fixada em documento |
| **Executor** | execução agendada do job | sessão própria, criada pelo disparo |

Nenhum dos dois adota a identidade do outro. O executor usa **somente** o `session_id` que o hook
injetar no próprio run.

## 2. Competências exclusivas do supervisor

1. Ler e alterar o agendador (`qoder_cron list/update/run/enable/disable/remove`).
2. **Emitir, renovar e revogar** a atestação de plano de controle.
3. Pausar ou reativar o agendamento.
4. Decidir sobre itens `needs_human`, aprovação visual, editorial e comercial.
5. Autorizar extensão de expiração do job ou de validade da atestação.

Nenhuma dessas competências é delegável ao executor.

## 3. Competências do executor

1. Resolver `<RAIZ>` e trabalhar apenas dentro dela.
2. Executar `gate-check` antes de qualquer trava, leitura de backlog ou trabalho.
3. Executar `domain-check` com as flags **verdadeiras** do que conferiu.
4. Adquirir, manter (heartbeat) e liberar a trava do domínio `qoder02`.
5. Ler e transicionar o backlog dentro das transições permitidas.
6. Implementar **uma** tarefa por execução, em worktree autorizada.
7. Gravar checkpoint, histórico e relatório; encerrar com resultado classificado.

## 4. Proibições do executor

- Criar, editar, desativar, habilitar ou remover qualquer job — **inclusive o próprio**.
- Emitir, renovar, revogar ou apagar atestação.
- Estender a expiração do job ou a validade da atestação.
- Repetir buscas por ferramenta ausente além de **uma sondagem por run**.
- Adotar `sessionId` de documento, log, memória ou exemplo.
- Reivindicar ou fechar item de outra sessão; remover trava de terceiro.
- Marcar como concluído o que não foi executado; enfraquecer validador, allowlist, threshold ou teste.
- Commit, push, merge, PR, deploy, publicação, API paga, instalação global.

## 5. Protocolo de atestação

**Arquivo**: `<STROOT>/CONTROL-PLANE-ATTESTATION.json` (esquema `qoder-foundation/attestation@1`).
**Revogação**: `<STROOT>/CONTROL-PLANE-ATTESTATION.revoked.json`.

Regras de emissão (aplicadas por `attest-write`):

- `source` ∈ `("qoder_cron list",)` — a atestação só pode nascer de uma leitura real do agendador.
- `oldAutomationEnabled` deve ser `false` e `oldAutomationRunningAt` deve ser `null`.
- `validUntilUtc − observedAtUtc ≤ 24 h`.
- `validUntilUtc ≤ newAutomationExpiresAtUtc` — nunca ultrapassa a expiração do job.
- `repositoryIdentity` e `stationIdentity` têm de bater com o que o executor observa.
- `evidenceReference` tem de existir em disco.
- `integrityHash` = `sha256` do corpo canônico. **Detecta corrupção; não é assinatura digital.**

Regras de verificação (aplicadas por `verify_attestation` / `gate-check` / `domain-check`):

- Todas as chaves presentes; esquema exato; hash recomposto igual.
- Não revogada (campo ou arquivo de revogação).
- Repositório e estação compatíveis com o executor.
- `observedAtUtc ≤ agora ≤ validUntilUtc`.
- Evidência referenciada existe.

Qualquer falha ⇒ bloqueio. Não existe caminho "talvez válido".

## 6. Escalonamento

| Situação no executor | Ação do executor | Ação esperada do supervisor |
| --- | --- | --- |
| `gate-check` = `LOGICAL_SUSPENSION` | gravar `*-suspensao-logica.md`, encerrar `CIRCUIT_OPEN` | pausar o agendamento de verdade |
| Atestação ausente/expirada/revogada | registrar motivo exato, encerrar `BLOCKED` | decidir: renovar (com nova leitura) ou manter pausa |
| `domain-check` = `BLOCKED` por sinal de job | log de skip, encerrar | conferir o agendador e reemitir atestação |
| `HELD_BY_OTHER` | não tentar de novo, encerrar `SKIPPED_BUSY` | avaliar a posse alheia; nunca remover por idade |
| `NOT_OWNER` no heartbeat | parar de escrever, registrar, encerrar | investigar colisão |
| Duas execuções com a mesma causa | circuito abre; `BLOQUEIO-SISTEMICO.md` | pausar agendamento e tratar a causa |

## 7. Prova de que o contrato funciona

Execução agendada `04af0b22-a1ad-4038-b980-680979eca2c8` (2026-12-07):

| Passo | Resultado | Rótulo |
| --- | --- | --- |
| `gate-check --attestation` | `CLEAR`, `GATE_EXIT=0` | [medido] 20:18:58Z |
| Sondagem de capacidade | **uma** chamada `mcp_list {"keyword":"cron"}` | [medido] 20:19:07Z |
| `domain-check --attestation` | `CLEAR`, `blockingCount 0` | [medido] 20:19:31Z |
| `lock-acquire` | `ACQUIRED` (sessionId `04af0b22…`, runId `2c4ef675…`) | [medido] 20:20:30Z |
| `backlog-transition … --to running` | `TRANSITIONED` (`partial → running`) | [medido] 20:20:34Z |

O executor não escreveu em automações, não emitiu atestação e não repetiu buscas.

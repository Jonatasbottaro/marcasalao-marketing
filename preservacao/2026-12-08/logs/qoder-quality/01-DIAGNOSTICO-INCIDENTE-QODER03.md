# 01 — Diagnóstico do incidente da QODER-03

Missão QODER-04 · Etapa A/B/G · redigido em 2026-12-07 (UTC).

## 1. Fato observado

A primeira execução agendada da automação **"Marca Salão Marketing — QODER-03 Development"**
(job `83157160-3b31-4121-8ed6-71270fcf8f30`, disparo `2026-12-07T19:40:03Z`) terminou **bloqueada na
etapa de concorrência**, sem adquirir trava, sem transicionar o backlog e sem tocar em arquivo de
trabalho.

| Item | Valor | Rótulo |
| --- | --- | --- |
| `ownerSessionId` | `aacc613e-457d-4772-98c2-af30bbe14f83` | [medido] `state-read` |
| `ownerRunId` | `a4173387-bba0-491c-8f55-5969243ba352` | [medido] `state-read` |
| `outcome` do checkpoint | `blocked` | [medido] `CURRENT-STATE.json` |
| `lastRunStatus` do agendador | `succeeded` | [medido] `qoder_cron list` |
| `lastDurationMs` | `322957` | [medido] `qoder_cron list` |
| Resultado real do run | `BLOCKED` | [medido] run log |
| Evidência do run | `.workspace/logs/qoder-foundation/runs/2026-12-07T1940Z-skip-dominio-bloqueado.md` | [medido] |

O `succeeded` do agendador descreve apenas que o processo terminou sem erro de harness; **não** é
evidência de progresso. O checkpoint e o log do run são a evidência do resultado.

## 2. Causa raiz

O prompt então vigente exigia, para passar pelo `domain-check`, a flag `--old-job-disabled`, que só
pode ser afirmada depois de **ler o agendador** e confirmar que a automação antiga
(`5d018f81-f900-4e98-92f3-77791a119f64`) estava desativada. Essa leitura dependia da ferramenta
`qoder_cron`.

**A ferramenta não existe no ambiente de execução agendado.** Medição feita dentro da própria execução
agendada (sessão `04af0b22-a1ad-4038-b980-680979eca2c8`, `2026-12-07T20:19:07Z`):

```
mcp_list {"keyword": "cron"}  ->  6 ferramentas, nenhuma mcp__builtin__qoder_cron
  mcp__qoder-qmind__create_scheduled_task
  mcp__qoder-qmind__update_scheduled_task
  mcp__plugin_qoder-cloud-agents_qca__create_deployment
  mcp__qca__create_deployment
  mcp__plugin_qoder-cloud-agents_qca__update_deployment
  mcp__qca__update_deployment
```

[medido] No ambiente interativo (sessão supervisora `30051992-5fc6-4e1f-918b-e375f352f681`) a mesma
ferramenta está disponível. A diferença entre os dois ambientes é a causa; não é falha do módulo
`qf.py`, que se comportou corretamente ao recusar uma afirmação não comprovada.

Causa raiz em uma frase: **o prompt acoplava a comprovação de um estado externo a uma ferramenta
indisponível no ambiente onde a execução realmente ocorre, sem caminho alternativo de comprovação.**

## 3. Fatores agravantes do prompt anterior

1. **Autodesativação impossível** — o prompt previa desativar o próprio job pelo `qoder_cron`, o que
   não é possível no ambiente agendado. [medido: ferramenta ausente]
2. **Previsão apresentada como fato** — o texto afirmava que o segundo disparo abriria o circuito como
   se fosse observação. [declarado no prompt; corrigido]
3. **Repetição de buscas por ferramenta ausente** — o prompt induzia novas buscas a cada run.
4. **Sem tratamento de expiração ou revogação** — não havia conceito de validade da comprovação.
5. **Dependência de sessão fixa** — o texto citava identidades de sessão como se fossem estáveis.
6. **Checkpoint sem verificação de posse** — `state-write` aceitava gravação sem conferir a trava.

## 4. Correção aplicada

- **Atestação persistente do supervisor** (`CONTROL-PLANE-ATTESTATION.json`, esquema
  `qoder-foundation/attestation@1`), emitida só pelo supervisor interativo, com validade ≤ 24 h,
  limitada à expiração do job, revogável por arquivo, e verificável por integridade (`sha256` do corpo
  canônico — detecta corrupção, **não** é assinatura digital).
- **`gate-check`** como gate de entrada, antes de qualquer trava ou leitura de backlog.
- **Suspensão lógica** por circuito aberto, distinta de desativação real (`realDeactivation: false`).
- **Posse da trava** exigida no `state-write` e no `REACQUIRED` (par `sessionId` + `runId`).
- **Prompt revisado** e aplicado no mesmo job (`revision 2`), sem criar substituto duplicado.

## 5. Estado atual

| Verificação | Resultado | Rótulo |
| --- | --- | --- |
| `gate-check` | `CLEAR` (circuito `CLOSED`, atestação válida) | [medido] |
| `domain-check --attestation` | `CLEAR`, `blockingCount 0` | [medido] |
| Bloqueio `08898f233f087057` | `closed` em `2026-12-07T20:14:27.827Z` | [medido] |
| `remainingOpenBlockers` | `[]` | [medido] |

## 6. Limitação estrutural que permanece

Como `qoder_cron` não existe no ambiente agendado, **toda execução agendada depende de uma atestação
válida emitida pelo supervisor interativo**. A atestação atual expira em `2026-12-08T20:11:41Z`.
Sem renovação pelo supervisor, a próxima execução agendada volta a bloquear no `domain-check`
[deduzido a partir da regra do módulo; não observado].

Nenhuma execução agendada pode emitir, renovar ou revogar atestação, nem pausar a si mesma. A gestão
do agendamento é do supervisor interativo.

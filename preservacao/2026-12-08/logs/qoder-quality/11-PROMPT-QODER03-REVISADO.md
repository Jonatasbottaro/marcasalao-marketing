# 11 — Prompt recorrente da QODER-03 revisado (registro de proveniência)

Este documento é o **registro auditável** do prompt revisado. O texto exato que está no job
**não** é duplicado aqui: a fonte de bytes é
[`11-PROMPT-QODER03-REVISTO.txt`](11-PROMPT-QODER03-REVISTO.txt). Duplicar o conteúdo criaria
duas versões que podem divergir; o job recebe exatamente os bytes do `.txt`.

## 1. Proveniência

| Item | Valor |
| --- | --- |
| Arquivo da versão anterior (preservado) | `evidencias/prompt-qoder03-anterior-41fdc713.txt` |
| SHA-256 da versão anterior | `41fdc7135894db49ae029d2ac996f7da6872879608ccd5fe59a176923c4b73ff` |
| Tamanho da versão anterior | 12563 bytes, 166 linhas |
| Arquivo da versão revisada | `11-PROMPT-QODER03-REVISTO.txt` |
| SHA-256 da versão revisada | `28731a7451e00ecaeaed87f67082125fa09bae30e21c7311eb5f567c6168def6` |
| Tamanho da versão revisada | 15547 bytes, 199 linhas |
| Job alvo | `83157160-3b31-4121-8ed6-71270fcf8f30` |
| Revisão do job após a edição | `revision: 2` |
| Natureza do hash | detecção de corrupção, **não** assinatura digital |

O SHA-256 permite confirmar que o texto no job é o texto registrado aqui. Ele não comprova
autenticidade nem autorização: quem pode editar o prompt é decidido pelo `qoder_cron`, não pelo
hash.

### Hash do texto efetivamente entregue ao run

Medido na transcrição da sessão agendada `04af0b22-a1ad-4038-b980-680979eca2c8`: o prompt
recebido tem 15067 caracteres e SHA-256
`87c9f17ff7aed5fbacfe6c4c81426001688557c53c2a6f12a4ef1d21663dd6e5`. Esse valor é **igual** ao
SHA-256 do arquivo local com a única quebra de linha final removida. O arquivo local tem 15547
bytes porque termina com uma quebra de linha que o texto do job não tem; o conteúdo é o mesmo,
caractere a caractere, nas 199 linhas.

Consequência prática: para comparar o prompt do job com o arquivo, compare com o hash
`87c9f17f…` (texto sem quebra final), não com o hash do arquivo `28731a74…`.

## 2. O que foi preservado do job

| Campo | Valor após a edição |
| --- | --- |
| Identificador | `83157160-3b31-4121-8ed6-71270fcf8f30` (mesmo job; nenhum substituto criado) |
| Intervalo | 7200000 ms (2 h), `anchorAt` `2026-12-07T19:40:03Z` |
| `enabled` | `false` |
| `pauseReason` | `manual` |
| `permissionMode` | `auto` (Auto Approval; **sem** Full Access) |
| `outputMode` | `independent` |
| Modelo | `efficient` |
| `workspaceId` | `0df45163-cebc-45cc-909b-660e4196bc94` |
| `expiresAt` | `1797270003000` (2026-12-14T17:40:03Z) — **não** estendido |

O job antigo da R4.2 (`5d018f81-f900-4e98-92f3-77791a119f64`) permaneceu `enabled: false`,
`pauseReason: manual`, `revision: 3`. Nenhuma automação foi apagada.

## 3. As sete correções aplicadas

1. **§3, item 6** — `gate-check` passa a ser gate de entrada explícito, antes de qualquer
   aquisição de trava ou seleção de tarefa.
2. **§4.1** — `domain-check --attestation` passa a ser o caminho **padrão**; a sondagem de
   `qoder_cron` fica limitada a **uma** execução, sem repetição.
3. **§4.3** — posse passa a ser o par (`sessionId`, `runId`), não apenas `sessionId`.
4. **§8.1** — `state-write --lock-root "$LOCKROOT"` com verificação de propriedade antes de
   gravar.
5. **§9** — proibições estendidas: não estender a expiração do job nem a validade da atestação;
   não emitir, renovar ou revogar atestação (competência exclusiva do supervisor interativo);
   nenhuma escrita em automações — o executor não cria, edita, desativa, habilita nem remove
   job, nem o próprio.
6. **§10, item 4.1** — proibido apresentar previsão como fato.
7. **§11** — seção de estagnação reescrita para distinguir bloqueio real de ausência de
   trabalho elegível.

Cada item corresponde a um defeito identificado no incidente da QODER-03 (ver
`01-DIAGNOSTICO-INCIDENTE-QODER03.md`) ou a uma correção pedida na Etapa R da missão.

## 4. O que **não** foi feito

- Não se acrescenta uma flag textual do tipo `--old-job-disabled` ao prompt: declaração
  permanente não é comprovação operacional. A comprovação é a atestação do supervisor, com
  validade curta e revogável (`03-CONTRATO-SUPERVISOR-EXECUTOR.md`).
- Não se eliminou o `domain-check`, não se substituiu a proteção por variável sempre
  verdadeira, não se removeram verificações de propriedade.
- Não se alterou o escopo de desenvolvimento, não se ampliaram permissões e não se criou job
  substituto.
- Não se alterou nada em `AGENTS.md`.

## 5. Verificação

A revisão 2 do prompt foi exercitada por uma execução real no ambiente agendado
(`2c454311-2c35-46c5-bcca-29142e8f5568`, sessão `04af0b22-a1ad-4038-b980-680979eca2c8`):
`gate-check` CLEAR, **uma** sonda de capacidade, `domain-check --attestation` CLEAR com
`blockingCount 0`, `lock-acquire` ACQUIRED com o par correto, `lock-heartbeat` OK e
`backlog-transition` `partial → running`. Detalhes em `15-HANDOFF.md` e nas evidências da
Etapa J.

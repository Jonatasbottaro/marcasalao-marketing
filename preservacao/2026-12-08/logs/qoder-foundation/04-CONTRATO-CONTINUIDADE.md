# ETAPA F + H — Contrato de continuidade

Implementação de referência: `.workspace/logs/qoder-foundation/continuity/qf.py` (stdlib-only, 16
subcomandos, JSON no stdout, códigos de saída `0` OK / `2` recusado / `3` erro).
Instância viva: `.workspace/logs/qoder-foundation/state/`. Tudo **[medido]** por execução real nesta
missão, exceto onde rotulado.

## 1. Modelo de identidade (D03)

A identidade de posse é **conteúdo gravado**, não processo nem sessão:

```
possessão = (sessionId, runId)      // par, lido do arquivo, revalidado por releitura
```

- `sessionId` muda a cada execução do harness; nada na infraestrutura pode depender de ele repetir.
  Provado por **T03** **[medido]**: run com identidade diferente da anterior retoma o estado do disco
  e adquire a trava depois de o dono anterior liberar.
- `runId` é estável dentro de um mesmo run e é o que a trava carrega. Toda mutação de trava exige
  releitura e comparação do **próprio** `runId`.
- A identidade nunca é fabricada: o run usa o `sessionId` real injetado pelo hook.

## 2. BACKLOG.json — fila persistente (ETAPA F)

`schema: qoder-foundation/backlog@1`. Campos por item (todos os 13 exigidos + os que a auditoria
precisou):

`id` `sourceId` `title` `description` `goal` `priority` `status` `dependencies`
`acceptanceCriteria[]` `evidence[]` `requiredTests[]` `ownership` `authorization`
`authorizationNote` `attempts[]` `blocker` `risks` `files` `missionSection` `nextAction`
`lastUpdatedUtc` `lane`

Arquivo atual: **43 itens** — 11 da fila R4.2 (`lane=r42-fila`) + 32 do inventário técnico
(`lane=backlog-tecnico`). Distribuição medida por `backlog-validate`:
`partial 8 · pending 19 · needs_human 6 · completed 5 · validated 4 · blocked 1`.

### 2.1 Estados e transições

`pending → ready → running → partial → awaiting_validation → validated → completed`
e `blocked` / `needs_human` como estados de espera. `completed` é **terminal**.

Regra central (**T13 [medido]**): um item **não** passa de `pending` para `completed`; a transição
`pending → completed` e `ready → completed` sem cadeia de validação é `REFUSED` com rc 2.
`→ completed` exige (a) cadeia `running → awaiting_validation → validated` e (b) evidência apontando
para arquivo **existente em disco**, verificada no momento da transição.

Mapeamento semântico aplicado pela reconciliação: *corrigido só em branch* = `validated`, **nunca**
`completed` — `completed` exige evidência alcançável em `origin/main`.

### 2.2 Autorização como guarda de seleção

`authorization ∈ {autonomous, mission:qoder03, reopened-by-holder}` ⇒ selecionável. Qualquer outro
valor (ex.: `proposed`, `needs-holder-approval`) ⇒ o item **não** entra na eleição, mesmo com
prioridade P0 e dependências satisfeitas. **[medido — T14]**

### 2.3 Faixas (correção feita nesta missão)

Os 32 itens importados da auditoria técnica foram gravados com `authorization: "proposed"` e
`suggestedAuthorization` preservando a sugestão original. Motivo: a MISSÃO QODER-02 diz que eles são
**candidatos à investigação**, que "não se presume que permanecem abertos" e que **não se implementam
nesta missão**. Uma fila que os elege-se sozinha violaria a restrição na primeira tick da automação.
**[medido]** Antes da correção, `backlog-next` elegia `BK-14 A-04` (P0 técnico); depois, elege
exatamente `Q03 — N.0`.

### 2.4 Seleção determinística

Ordem: `priority` (P0<P1<P2<P3) → `sequence` (índice de geração) → `id` lexicográfico. Sem aleatoriedade,
sem timestamp, sem estado de conversa. Um item só é elegível se `status ∈ {pending, ready, partial}`
**e** todas as `dependencies` estiverem em `completed`.

Duas decisões de modelagem corrigidas nesta missão:
- `partial` voltou a ser elegível **[medido]**: é o caso real da fila herdada (8 itens `partial`) e o
  contrato de transições já permite `partial → running`; excluí-lo tornaria a fila morta.
- Itens `validated` **não** são reelegíveis: esperam integração, que é gate do titular.

Estado atual do seletor: `SELECTED "Q03 — N.0 revalidar reuse do preset"`, `eligibleCount 1` —
coerente com a conclusão da ETAPA D.

### 2.5 Detectores de corrupção de fila

`backlog-validate` recusa (rc 2) e lista problemas para: `id` duplicado, dependência inexistente,
dependência circular, critério de aceite ausente, item sem `evidence` quando `completed`, JSON
malformado. **[medido — T10]**

## 3. CURRENT-STATE.json — checkpoint (ETAPA H)

`schema: qoder-foundation/state@1`. Chaves obrigatórias
(`STATE_KEYS`, **[medido]** por `state-write`): `schema updatedAtUtc ownerSessionId ownerRunId branch
head worktree taskId attemptId outcome changedFiles testsRun evidence partialWork nextEligible
lockReleased`. `updatedAtUtc` é reescrito pelo módulo; `outcome` restrito a
`completed|blocked|failed|none|noop`; `changedFiles|testsRun|evidence` precisam ser listas.

As 10 perguntas exigidas pela missão e onde vivem:

| # | Pergunta | Campo |
| --- | --- | --- |
| 1 | Onde a execução parou | `q1_ondeParei` + `outcome` |
| 2 | Tarefa em execução | `q2_tarefaEmExecucao` + `taskId`/`attemptId` |
| 3 | Branch | `branch` / `q3_branch` |
| 4 | HEAD | `head` / `q4_head` |
| 5 | Arquivos alterados | `changedFiles`, `versionedFilesChanged` |
| 6 | Testes executados | `testsRun` |
| 7 | Evidências geradas | `evidence` |
| 8 | Trabalho parcial | `partialWork{exists,detail,remaining}` |
| 9 | Proprietário ativo | `ownerSessionId`/`ownerRunId`, `q9_proprietarioAtivo` |
| 10 | Próxima tarefa elegível | `nextEligible{taskId,why,eligibleCount}`, `q10_proximaElegivel` |

### 3.1 Escrita atômica e recuperação

`atomic_write()` = arquivo temporário no mesmo diretório + `flush` + `fsync` + `os.replace()`.
Leitura: se o JSON estiver corrompido, o módulo **quarentena** o arquivo para
`.invalid/<nome>.<stamp>.<monotônico>.quarantined` e usa a última versão válida; a quarentena ganhou
sufixo monotônico porque duas corrupções no mesmo segundo colidiam e destruíam a primeira evidência
(**defeito real achado por T08 e corrigido [medido]**). Escrita com `keep_prev` preserva `.prev`
quando já existia conteúdo anterior.

Validação pós-escrita: `state-write` relê o que gravou e revalida; se divergir, devolve
`VERIFY_FAILED` e rc 2 — nunca "escreveu então está bom".

## 4. RUN-HISTORY.jsonl

Append-only, uma linha JSON por run, `fsync` por gravação, e `history-read` reporta
`malformedLines` em vez de quebrar. Registro vivo desta missão: 1 linha, `malformedLines: []`
**[medido]**.

## 5. BLOCKERS.json e o circuit breaker

Ver `05-CONTRATO-CONCORRENCIA.md` §3 para o mecanismo e `06-RELATORIO-TESTES-SINTETICOS.md` T11/T12
para a prova. Decisão de projeto registrada aqui: **bloqueio herdado de auditoria não entra como
evento do breaker** — vive no BACKLOG como `needs_human`/`blocked` e já é excluído da eleição.
Registrar como evento contaria como tentativa e abriria o circuito na primeira falha real da
QODER-03, o que inflaria D06 (**[deduzido]**, derivado do modelo de janela implementado).

## 6. Que este contrato **não** garante

- Não é lock distribuído: vale por sistema de arquivos local. Duas estações sobre o mesmo repositório
  em nuvem sincronizada podem ambas "adquirir". Ver limitações em `05-CONTRATO-CONCORRENCIA.md` §4.
- Não impede um agente de ignorar o protocolo e editar os arquivos na mão. Ele só torna isso visível
  (`contractProblems`, `malformedLines`, `.invalid/`).
- Não prova comportamento do produto: prova continuidade de execução.
- `evidence-record` calcula SHA-256 de evidência; não assina, não impede edição posterior.

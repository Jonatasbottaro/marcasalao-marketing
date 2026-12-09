# 10 — Contrato de integração Development ↔ Quality

Define como a automação de desenvolvimento (QODER-03, job
`83157160-3b31-4121-8ed6-71270fcf8f30`) e a futura automação de qualidade (QODER-04, **não
ativada**) se relacionam sem que uma invada o escopo da outra. Este contrato é preparatório:
nenhuma alteração de schema foi aplicada e nenhuma tarefa foi promovida.

## 1. Papéis

| Papel | Automação | Competência |
| --- | --- | --- |
| Development | QODER-03 | Executar tarefas do backlog de desenvolvimento, escrever checkpoint, histórico e trava, dentro das autorizações do item |
| Quality | QODER-04 (futura) | Auditar, medir, relatar findings e propor tarefas; **não** implementa, **não** corrige, **não** publica |
| Supervisor | sessão interativa do titular | Emitir/renovar/revogar atestação, decidir sobre achados, autorizar correções, ativar ou pausar automações |

A separação é por **competência**, não por horário. A defasagem de agendamento entre as duas
automações é conveniência operacional e **não** constitui exclusão mútua: a exclusão mútua é a
trava de sete campos em `RUN.lock`.

## 2. O que a Quality pode fazer

- Ler estado, backlog, histórico, travas, diffs e transcripts.
- Executar verificações **não destrutivas**: contagem estática, `git show`, `git diff`,
  `partition_modules`, execução de testes somente leitura de resultado (sem alterar
  allowlists, sem render real dependente do titular, sem publicação).
- Escrever artefatos próprios em `.workspace/logs/qoder-quality/`.
- Registrar findings em `09-FINDINGS.json` e **propor** tarefas de correção.

## 3. O que a Quality não pode fazer

- Não escreve em `BACKLOG.json`, `CURRENT-STATE.json`, `RUN-HISTORY.jsonl` nem em `BLOCKERS.json`.
- Não adquire, renova nem libera `RUN.lock`.
- Não emite, renova nem revoga atestação.
- Não altera `AGENTS.md`, guardrails, allowlists, workflows de CI nem código do produto.
- Não faz commit, push, PR, merge, deploy ou publicação.
- Não promove tarefa proposta a `autonomous`.

## 4. Canal de integração: fila de propostas

Findings viram **propostas**, não tarefas autônomas.

| Campo | Regra |
| --- | --- |
| Origem | `09-FINDINGS.json` (`findingId`, `severity`, `evidence`, `reproduction`) |
| Destino | arquivo de propostas da Quality, ainda não criado em schema oficial |
| Estado inicial | `proposta`, `authorization: none` |
| Promoção | exige decisão do titular; a Quality nunca promove |
| Rastreabilidade | cada proposta carrega `findingId` e o caminho da evidência |

As 32 ocorrências apontadas pela auditoria de backlog (`.workspace/logs/qoder-quality/evidencias/auditoria-backlog.json`)
**não** foram promovidas a tarefa autônoma. Parte delas foi refutada (Q04-F08); o restante
permanece como material de revisão do titular.

## 5. Compatibilidade de schema

Nenhuma mudança de schema foi feita. Se o titular autorizar uma fila de propostas versionada,
a mudança deve satisfazer:

1. Campo novo é **aditivo**: nenhum consumidor existente quebra.
2. Teste de contrato novo cobrindo o campo.
3. `python tools/run_tests.py --fast` verde na mesma árvore.
4. Migração documentada na fonte canônica (`docs/governanca/MAPA-DOCUMENTAL.md`).

Sem esses quatro itens, a integração fica apenas em arquivo de `.workspace/`, sem efeito sobre
o mecanismo de continuidade.

## 6. Conflitos previstos e tratamento

| Conflito | Tratamento |
| --- | --- |
| Quality e Development escrevendo no mesmo backlog | Proibido: só o Development escreve no backlog; a Quality propõe |
| Duas execuções do Development | Trava de sete campos; a segunda recebe `HELD_BY_OTHER` e encerra |
| Quality lendo estado durante execução do Development | Permitido: leitura não interfere; o relatório deve declarar o instante da leitura |
| Finding que contradiz tarefa em execução | A Quality registra; o Development não é interrompido; o titular decide |
| Quality querendo corrigir | Proíbe-se: correção é do Development, sob autorização |

## 7. Estado atual

- Nenhuma fila de propostas foi criada.
- Nenhum schema foi alterado.
- Nenhuma tarefa foi promovida.
- A QODER-04 **não** está ativada; a preparação está em `12-CONFIGURACAO-QODER04.md` e
  `13-PROMPT-RECORRENTE-QODER04.md`.

# QODER-03 — §22: inventário de portabilidade (preparado, não executado)

Este documento **prepara** a portabilidade da fundação de continuidade. Nada foi migrado, nada foi
commitado, nada foi movido. É inventário e proposta, para decisão do titular.

## 1. Fato medido: a fundação não é versionada

| Medição | Valor |
|---|---|
| `.workspace/` ignorado por | `.git/info/exclude` linha 7 (`.workspace/`) |
| `git check-ignore -v .workspace/logs/qoder-foundation/continuity/qf.py` | ignorado por `.git/info/exclude:7` |
| Arquivos rastreados sob `.workspace/` | 19 (todos de `.workspace/devlogs/`, legados) |
| Arquivos rastreados da fundação QODER | **0** |
| Tamanho de `.workspace/logs/qoder-foundation/` | 540 KB |

Consequência **[deduzida]**: a automação QODER-03 executa em modo `local` com `cwd` nesta estação, onde
a fundação existe; em outra estação o prompt determina parar e declarar bloqueio no passo 3
("Se `QF` não existir nesta estação: PARE e declare bloqueio"). O comportamento é seguro por desenho,
mas a automação **não é portável** no estado atual.

## 2. Itens que precisariam ir para a árvore versionada

| Item | Caminho atual (local) | Destino proposto (versionado) | Natureza |
|---|---|---|---|
| Mecanismo de continuidade | `.workspace/logs/qoder-foundation/continuity/qf.py` | `tools/qoder_continuity.py` | código |
| Testes do mecanismo | `.workspace/logs/qoder-foundation/continuity/synthetic_tests.py` e `synthetic-results.json` | `tools/tests/qoder_continuity/` | teste |
| Contrato do driver | não existe | `docs/planejamento/QODER-03-DRIVER.md` | documentação |
| Contratos e relatórios | `01-…` a `10-ATIVACAO-QODER03.md`, `foundation-state.json` | `docs/planejamento/qoder-03/` | documentação |
| Esquemas de continuidade | `state/BACKLOG.json`, `state/CURRENT-STATE.json`, `state/RUN-HISTORY.jsonl`, `state/BLOCKERS.json` | `docs/planejamento/qoder-03/esquemas/` (cópia de referência) | esquema |
| Prompt efetivo | `09-PROMPT-QODER03-EFETIVO.txt` | `docs/planejamento/qoder-03/prompt-efetivo.txt` | documentação |

## 3. Itens que não devem ser versionados

- `state/*.prev` — backups de escrita atômica; ruído de estação.
- `.workspace/tmp/qoder02/RUN.lock` e `RUN.lock.guard` — trava de execução, por natureza efêmera.
- `.workspace/logs/r42/runs/*` — evidências de estação; podem ser preservadas localmente, mas não
  entram na árvore versionada sem decisão explícita (volume e conteúdo específico de máquina).
- `.workspace/tmp/*` — temporários de tarefa.

## 4. Decisões que cabem ao titular

1. **Estado operacional é dado de estação, não código.** Versionar `BACKLOG.json`, `CURRENT-STATE.json`
   e `RUN-HISTORY.jsonl` faria duas estações escreverem no mesmo arquivo e criaria conflito de conteúdo
   a cada tick. Alternativa: versionar apenas o **esquema** e o **backlog inicial**, deixando o estado
   vivo fora do Git.
2. **Caminho do mecanismo.** O prompt recorrente hoje fixa `QF=<RAIZ>/.workspace/logs/qoder-foundation/continuity/qf.py`.
   Se o mecanismo for versionado, o prompt precisa ser atualizado por `qoder_cron update` — e isso é
   escrita em automação, hoje proibida ao run.
3. **Execução local.** `cwd` e `workspaceId` são desta estação; a automação não acompanha o repositório
   para outro computador. Portabilidade real exigiria decidir entre reexecutar a implantação na outra
   estação ou migrar para execução em nuvem (que rejeita `model`, `cwd`, `workspaceId`,
   `executionAuthorization`, `deleteAfterRun` e `expiresAt`).

## 5. O que este documento não fez

- Nenhuma migração de arquivo, nenhuma cópia, nenhum `git add`, nenhum commit, nenhum push.
- Nenhuma alteração no prompt registrado, nenhuma alteração na automação criada.
- Nenhuma alteração em `.gitignore` ou `.git/info/exclude`.

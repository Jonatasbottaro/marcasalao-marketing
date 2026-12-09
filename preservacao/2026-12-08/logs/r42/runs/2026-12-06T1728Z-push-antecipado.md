# Run 2026-12-06T17:28Z — push antecipado da branch + reforço do protocolo da trava

- Sessão: `dbb94887-de43-4a0d-999c-05cb340554de`
- Autorização: pedido explícito do titular em 06/12/2026 — push da branch
  `feat/r42-presets-comerciais`, **sem PR** e **sem merge**.
- Trava: `RUN.lock` não existia no início deste turno (removido pelo run da Fase A); o novo
  protocolo do contrato passou a exigir aquisição atômica e posse por `runId`.

## Estado da worktree

- Caminho: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/r42`
- Branch: `feat/r42-presets-comerciais`
- `git status --short --branch` → `## feat/r42-presets-comerciais...origin/feat/r42-presets-comerciais`
  sem arquivos modificados: **limpa** antes e depois do push.

## Commits confirmados

```
1634bd6ae61b675c7fb8b6c9a796bd15c00611f2  docs(r42): reforca protocolo da RUN.lock e classes de evidencia   (neste turno, 17:28Z)
cee495a1fe4d6797e2c03b847c1ff34abdd06efa  docs(r42): registra re-semeadura portavel da fila no contrato do driver  (titular, 17:18Z)
fd35a183b2579c800239da69a177da6d1a5bf95d  docs(r42): promove missao e contrato do driver para docs/planejamento     (Fase A)
de128357cef1abe1258d091be3fda4f5bb6b4e45  (base = HEAD da PR #59)
```

`fd35a18` e `cee495a` confirmados presentes. `cee495a` **não foi criado por este run** — autor
Jonatasbottaro, 2026-12-06T14:18:32-03:00, filho direto de `fd35a18`. Conteúdo revisado linha a
linha antes do push: acrescenta apenas a seção "Re-semeadura da fila em outra estação".

## Gates do pré-push (itens 1–7)

| # | Gate | Resultado |
| --- | --- | --- |
| 1 | worktree limpa | `git status --short` vazio → **ok** |
| 2 | commits `fd35a18` e `cee495a` | ambos alcançáveis de HEAD → **ok** |
| 3 | base `de128357…` | `git merge-base --is-ancestor` = SIM; `git merge-base HEAD de128357` = `de128357cef1abe1258d091be3fda4f5bb6b4e45` → **ok** |
| 4 | diff vs base | 2 arquivos, +2471 −0, só `docs/planejamento/R42-*.md`; nenhum código, mídia ou arquivo de outra área |
| 5 | `git diff --check` | exit 0, sem whitespace errors → **ok** |
| 6 | credenciais/tokens/sensíveis/caminhos obrigatórios | varredura do diff por `ghp_`,`gho_`,`github_pat_`,`oauth`,`AKIA`,`Bearer`,`api_key=`,`secret=`,`password`,`token=`,`-----BEGIN`,`private_key`,`.env` → **0 ocorrências**. Caminhos absolutos: 2 ocorrências, ambas **não** dependências de execução — `R42-DRIVER.md:9` (fatto de estação, enquadrado pela nota de portabilidade da linha 16) e `R42-MISSAO-*.md:293` (cópia integral da fonte, §5 "raiz oficial conhecida"). Glifos CJK/cirílicos: nenhum. |
| 7 | branch remota homônima | `git ls-remote origin refs/heads/feat/r42-presets-comerciais` → vazio; sem upstream → criação limpa, **sem divergência** |

## Push executado

```
GIT_TERMINAL_PROMPT=0 git push -u origin feat/r42-presets-comerciais
 * [new branch]  feat/r42-presets-comerciais -> feat/r42-presets-comerciais
branch 'feat/r42-presets-comerciais' set up to track 'origin/feat/r42-presets-comerciais'
```

Sem `--force`, sem `--no-verify`. Nenhuma PR criada (o texto "Create a pull request … by visiting"
é sugestão do remote, não ação executada).

## Verificações pós-push

1. `git ls-remote origin refs/heads/feat/r42-presets-comerciais` →
   `1634bd6ae61b675c7fb8b6c9a796bd15c00611f2`
2. HEAD local `1634bd6ae61b675c7fb8b6c9a796bd15c00611f2` == remoto → **iguais**.
3. URLs:
   - clone: https://github.com/Jonatasbottaro/marcasalao-marketing.git
   - branch: https://github.com/Jonatasbottaro/marcasalao-marketing/tree/feat/r42-presets-comerciais
   - commits: https://github.com/Jonatasbottaro/marcasalao-marketing/commits/feat/r42-presets-comerciais
4. PRs preservadas (REST, somente leitura):
   - #51 open + draft, base `main`, head `docs/future-reanimate-001` @ `6f60874b88`
   - #58 open + draft, base `main`, head `feat/r4-primeira-campanha-piloto` @ `eb9c82640e`
   - #59 open + draft, base `feat/r4-primeira-campanha-piloto`, head
     `feat/r41-refinamento-motion-comercial` @ `de128357ce`
   Nenhuma alteração de estado, base ou head em relação ao pré-flight da Fase A.
5. Esta evidência registrada em `.workspace/logs/r42/runs/2026-12-06T1728Z-push-antecipado.md`.
6. PR **não** criada: `pulls?head=…:feat/r42-presets-comerciais&state=all` → 0 resultados. A
   criação continua reservada para a Fase U.

## Reforço do protocolo da trava (itens pedidos)

A versão anterior do contrato tratava a trava por idade (`> 90 min` ⇒ reivindicar por
sobrescrita). Isso não atendia aos requisitos. O commit `1634bd6` reescreve a seção
"Trava contra sobreposição" em `docs/planejamento/R42-DRIVER.md` cobrindo:

| Requisito | Onde |
| --- | --- |
| Identificação inequívoca da sessão proprietária | seção **Formato**: posse pelo par (`sessionId`, `runId`), com `attemptId` e `host` |
| Aquisição atômica | **Aquisição atômica**: criação exclusiva (`wx`/`noclobber`), sem ler-e-depois-escrever |
| Liberação ao finalizar normalmente | **Liberação**: em `completed`, `blocked` e `failed` |
| Liberação em erro tratado | **Liberação**: "também em todo caminho de erro tratado" |
| Recuperação segura de trava órfã | **Reivindicação segura**: idade é condição necessária, nunca suficiente; exige heartbeat congelado + ausência de attempt `running` + sessão inativa + mesma estação |
| Proteção contra duas execuções simultâneas | **Aquisição atômica** item 3 (read-back do próprio `runId`) e **Heartbeat** (perda de posse ⇒ parar de escrever) |
| Proibição de remover trava de sessão ativa | **Liberação** condicional a posse; "trava de `runId` diferente nunca é removida"; "nunca matar processo alheio" |

Também entram no contrato: a tabela de **classes de evidência** (versionada / local de estação /
estado do harness) com a regra de que documento de planejamento não é evidência de execução e de
que, sem prova revalidada na estação, o item permanece `pending`; e a seção **Autorizações
registradas do titular** com o push antecipado e a continuidade da fila sem nova autorização por
fase, mantendo as proibições permanentes.

## Honestidade sobre o próprio run da Fase A

O lock da Fase A foi escrito e removido pelo procedimento antigo (sem criação exclusiva nem
`runId`), **antes** de o protocolo existir. Naquele momento não havia concorrente: `RUN.lock` não
existia, `taskflow_status` não tinha item `running` e a trava foi criada por este mesmo run. Os
próximos runs passam a usar o protocolo novo.

## Pendências

- Nenhuma. Push verificado, trava descrita no contrato canônico e versionada, PR adiada para a
  Fase U por decisão do titular.

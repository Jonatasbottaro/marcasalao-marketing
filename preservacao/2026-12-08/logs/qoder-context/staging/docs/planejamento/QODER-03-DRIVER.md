# QODER-03 — Contrato do driver de continuidade

> **Arquivo permanente candidato** (QODER-05, §28). Destino autorizado:
> `docs/planejamento/QODER-03-DRIVER.md`. **Não commitado** — a QODER-05 proíbe commit, push, PR e
> merge. Escrito sem caminho de máquina: `<RAIZ>` = `git rev-parse --show-toplevel` do checkout
> principal **[regra do AGENTS.md, 12/11/2026]**.
>
> Complementa, não substitui: `docs/planejamento/R42-DRIVER.md` (contrato da missão R4.2, hoje só
> na branch `feat/r42-presets-comerciais`) e o texto do job `Marca Salão Marketing — QODER-03
> Development` (que vive no agendador desta estação). O §11 do inventário desta missão registra que
> **nenhum** documento de continuidade existe na `main` **[medido]**.

## 1. Caminhos de trabalho (dois roots diferentes — fato, não escolha)

| variável | caminho | observação |
| --- | --- | --- |
| `<RAIZ>` | saída de `git rev-parse --show-toplevel` no checkout principal | dentro de worktree, o comando devolve a **worktree**; o checkout principal é o primeiro item de `git worktree list --porcelain` |
| `QF` | `.workspace/logs/qoder-foundation/continuity/qf.py` | mecanismo ativo; ausente nesta estação ⇒ **bloqueio declarado**, nunca reimplementar em shell |
| `STROOT` | `.workspace/logs/qoder-foundation/state` | `BACKLOG.json`, `CURRENT-STATE.json`, `BLOCKERS.json`, `RUN-HISTORY.jsonl`, atestação |
| `LOCKROOT` | `.workspace/tmp/qoder02` | **a trava NÃO mora no `STROOT`** **[medido 07/12 21:42Z]** |
| runs | `.workspace/logs/qoder-foundation/runs/<UTC>-<tipo>.md` | um arquivo por execução |
| worktree da fila | `.workspace/worktrees/r42` (branch `feat/r42-presets-comerciais`) | conferir `git worktree list --porcelain` antes de usar |

**Regra derivada do achado Q05-F17:** ao auditar "há trava viva?", conferir `LOCKROOT`; concluir por
`STROOT` ou por `.workspace/tmp/r42/` produz falso "sem trava" **[medido: erro cometido e corrigido
nesta missão]**.

## 2. Ordem obrigatória de um run

```
resolver <RAIZ> -> git fetch origin --prune (somente leitura)
  -> gate-check (STROOT, atestação)         [LOGICAL_SUSPENSION => encerra CIRCUIT_OPEN, sem trava]
  -> domain-check (LOCKROOT)                 [BLOCKED => só log de skip]
  -> lock-acquire (LOCKROOT, 7 campos)       [HELD_BY_OTHER => não reinvindicar no mesmo run]
  -> state-read -> backlog-validate -> backlog-next -> conferir authorization
  -> breaker-status (OPEN => não começa trabalho novo)
  -> trabalho (1 tarefa) -> testes registrados -> state-write --lock-root LOCKROOT
  -> history-append -> (breaker-record|breaker-close) -> lock-release
```

Cada flecha é uma recusa possível e **barata**. A proibição do mecanismo é justamente o atalho:
nenhum passo acima é deduzível do anterior.

## 3. Contratos de dados **[medido em `qf.py`, replicado no candidato]**

| artefato | schema | pontos que já quebraram gente |
| --- | --- | --- |
| `RUN.lock` | `runlock@2` | **7 campos**: `sessionId`, `runId`, `taskId`, `attemptId`, `startedUtc`, `heartbeatUtc`, `host`. Escrever fora do formato (redirecionamento, sem `runId`/`host`) já aconteceu — o arquivo precisa ser gerado pelo `lock-acquire`, nunca por `>` **[histórico 07/12 10:10Z]** |
| `CURRENT-STATE.json` | `qoder-foundation/state@1` | 16 chaves; só aceito com **posse da trava** (`ownerSessionId`/`ownerRunId` = trava viva); `.prev` é a cópia anterior |
| transições | — | `running → awaiting_validation → validated → completed`; **`completed` é terminal** e a única entrada legal é `validated → completed` **[medido: matriz `TRANSITIONS`; CTX-06/CTX-18]** |
| `BACKLOG.json` | `qoder-foundation/backlog@1` | 43 itens `VALID (6/19/7/6/1/4)` **[medido]**; `authorization ∈ {autonomous, mission:qoder03, reopened-by-holder}`; prosseguir sem isso é `NEEDS_HUMAN` |
| `RUN-HISTORY.jsonl` | — | **append-only**; é a autoridade sobre "o que aconteceu", não o painel **[medido: 6 linhas]** |
| `BLOCKERS.json` | — | fingerprint por bloqueio + `circuit`; **Q05-F13**: `relevantState` volátil entra no fingerprint; **Q04-F05**: `breaker-close` com bloqueios alheios abertos segue não aplicado |
| atestação | `qoder-foundation/attestation@1` | 24 h, host-vinculada; emissor exclusivo: **supervisor interativo** |
| plano de controle | `qoder-foundation/control-plane@1` | **novo no candidato**: `oldAutomationId`, `newAutomationId`, `legacyLocks`. Fato de estação, não contrato versionado |

## 4. O que o driver nunca faz **[§permanentes do prompt]**

commit · push · merge · PR · sair de Draft · alterar `main` ou proteção do GitHub · deploy ·
publicar/agendar conteúdo · API paga · instalação global · alterar allowlist (`contentSha256` é a
autoridade) · remover branch/worktree alheia · tocar PRs #51/#58/#59 · criar arquivo fora de
`<RAIZ>` · editar ledger do TaskFlow · falsificar `sessionId` · reivindicar/fechar item de outra
sessão · marcar incompleto como concluído · remover trava de terceiro · matar processo alheio ·
iniciar QODER-04/05/06 · migrar `outputMode` para `merged` · ampliar permissão · estender expiração
do job ou da atestação · **escrever em qualquer automação**.

Render: no máximo 1 render real por run, só quando a tarefa pede, teto de 90 min, **em primeiro
plano** (janelas de segundo plano derrubaram o servidor da estação **[histórico]**). Política VIDEO
CLEAN: MP4 sem faixa de áudio (`-an`), conferido com `ffprobe`; narração em TXT separado; sem
música, efeitos ou narração gerada **[AGENTS.md]**.

## 5. Vereditos possíveis (exatamente um por run)

`PROGRESSED` · `VALIDATED` · `PARTIAL_PROGRESS` · `SKIPPED_BUSY` · `BLOCKED` · `NEEDS_HUMAN` ·
`CIRCUIT_OPEN` · `NO_ELIGIBLE_WORK`

**Rótulos obrigatórios:** [medido] / [deduzido] / [declarado]. `lastRunStatus: succeeded` do
agendador **nunca** é evidência de conclusão **[medido: um run de 28,4 min com `succeeded` pode ter
terminado em `BLOCKED`; outro produziu `PROGRESSED` real]**.

## 6. Estagnação e recuperação

- Duas execuções consecutivas com a **mesma** causa impeditiva e sem evidência nova ⇒
  `CIRCUIT_OPEN`, um único `BLOQUEIO-SISTEMICO.md`, e o **supervisor** pausa o agendamento (o run não
  desativa job nenhum) **[declarado no prompt; medido: 7 recusas em 07/12]**.
- Uma sondagem de capacidade por run; ausência de `qoder_cron` no ambiente agendado é registrada uma
  vez e o run segue pela atestação **[medido: Q04-F09 / Q05-F05]**.
- `taskflow_attach` está **proibido**; TaskFlow é auxiliar nunca obrigatório **[medido: os 4–7
  bloqueios de 07/12 vieram de posse de plano, não do repositório]**.

## 7. Migração para o mecanismo portável

Ver `docs/operacao/QODER-RUNBOOK.md` §5 e o relatório da QODER-05 `10-PLANO-MIGRACAO-ROLLBACK.md`.
Resumo: `tools/qoder_continuity.py` (candidato) preserva **todos** os schemas acima; muda só a
origem da identidade de estação (plano de controle) e adiciona confinamento de caminho. Rollback é
voltar a chamar `qf.py`, porque nenhum estado é convertido **[medido: CTX-19, 0 divergências]**.

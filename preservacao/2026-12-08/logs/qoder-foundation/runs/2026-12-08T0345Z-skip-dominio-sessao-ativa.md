# 2026-12-08T0345Z — SKIP: domínio ocupado por sessão de execução ativa

Resultado do run: **BLOCKED** (antes da aquisição de trava).

## 1. Identificação

| campo | valor |
| --- | --- |
| automação | Marca Salão Marketing — QODER-03 Development (job `83157160-3b31-4121-8ed6-71270fcf8f30`) |
| sessionId | `bc071fd1-e9a6-448f-8a91-d128c2e472a9` **[medido: hook deste run]** |
| runId | `0e5cb5d5-f006-4906-8de6-f1dc42c3a020` **[declarado: gerado neste run]** |
| execução | 6ª desta automação |
| estação | `Escritorio` \| `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` **[medido: `git rev-parse --show-toplevel`]** |
| intervalo efetivo | 03:38Z (primeira chamada) → 03:47Z (encerçamento) ≈ 9 min |
| trabalho de fila executado | **nenhum** |

## 2. Gate de entrada (§3.6) — CLEAR

`python "$QF" --root "$STROOT" gate-check --raiz "<RAIZ>" --attestation "$STROOT/CONTROL-PLANE-ATTESTATION.json"` **[medido 03:40:18Z]**

- `result: CLEAR`; `circuit.state: CLOSED`; `opens: 0`; `closedAtUtc: 2026-12-07T20:14:27.827Z`.
- Atestação `att-3c9179cc2dfb33e0ec22f62c`: `valid: true`, `problems: []`, observada
  `2026-12-07T21:11:58.189Z`, válida até `2026-12-08T21:11:58Z` → vigente neste tick.
- Divergência com a memória de projeto (run 5 rotulado `CIRCUIT_OPEN`) **[medido]**: o run 5
  escalou §11 como suspensão **lógica**, mas a ferramenta devolveu `BLOCK_RECORDED` com
  `consecutive 1` / `threshold 2`, deixando `circuit.state` em `CLOSED`. Por isso o gate deste run
  respondeu CLEAR e não LOGICAL_SUSPENSION. O bloqueio sistêmico continua **declarado** no run 5;
  o contador da ferramenta nunca chegou ao limiar.

## 3. Bloqueio de domínio (§4)

`python "$QF" --root "$LOCKROOT" domain-check --raiz "<RAIZ>" --attestation … --active-execution-sessions 30051992-5fc6-4e1f-918b-e375f352f681`
→ **`BLOCKED`, `blockingCount: 1`** **[medido 03:44:52Z]**, exit 2.
Evidência: `.workspace/tmp/qoder02/domain-check-run6.json`.

Sinais devolvidos:

- `lock` — trava órfã preservada da R4.2 (`RUN.lock.orphan-2026-12-07T1111Z.txt`), 753,1 min,
  `blocking: false` **[medido]**.
- `attestation` — comprovação do supervisor aceita, `blocking: false` **[medido]**.
- `session` — `sessões de execução ativas`, `blocking: true` **[medido]**.

### 3.1 Por que a flag foi passada (prova de ocupação do domínio)

`mcp__builtin__list_chat_sessions` (25 itens, `nextCursor: null`): uma única conversa em
`runtimeState: "running"` — `30051992-5fc6-4e1f-918b-e375f352f681`, "Como funcionam automações no
Qoder", `cwd` = `<RAIZ>`, `updatedAt` = `2026-12-08T03:01:23Z` **[medido]**. As demais 13 estão
`ready`/`cold` (25 h a 34 h de ociosidade).

A ocupação não depende de interpretar esse `runtimeState`: a escrita concorrente foi medida em disco,
com mtime local (UTC−3) **[medido]**:

| arquivo | mtime UTC |
| --- | --- |
| `.workspace/logs/qoder-finalization/evidencias/t-workspace-doctor.json` | 03:44:20Z |
| `.workspace/logs/qoder-finalization/05-FINDINGS-CONSOLIDADOS.json` | 03:42:18Z |
| `.workspace/tmp/qoder06/build_findings_consolidados.py` | 03:42:14Z |
| `.workspace/logs/qoder-finalization/evidencias/t-release-check.json` | 03:43:42Z |
| `.workspace/logs/qoder-finalization/06-QUALITY-AGENT-HOMOLOGACAO.md` | 03:34:05Z |
| `.workspace/logs/qoder-finalization/02-HOMOLOGACAO-N4-N5.md` | 03:32:26Z |

Fluxo contínuo de escrita 03:21Z → 03:44:20Z, isto é, **minutos antes desta chamada**, incluindo
saídas de suítes (`t-smoke-main.json`, `t-fast-main.json`, `t-video-studio-check.json`,
`t-release-check.json`) e um `evidencias/` com mtime de diretório 03:43Z. **[medido]**

**[deduzido]** A autoria dessas escritas é de uma sessão de finalização/QODER-06 em curso; a
atribuição ao id `30051992…` é inferida (o catálogo exclui conversas ocultas de execução, então o
gravador real pode não estar listado). O que é medido é a existência de escrita ativa no domínio, não
quem a faz — por isso a conservadora passagem de `--active-execution-sessions`, que o contrato trata
como bloqueante.

### 3.2 Sinais conferidos e NÃO afirmados

- Portas **[medido 03:44Z]**: nenhuma escuta em 8000–8999, 3000 ou 5173 → `--studio-port-listening`
  **não** foi passado.
- `qoder_cron` **[medido, sondagem única]**: não exposta nesta sessão (`mcp_list keyword=cron` devolve
  apenas `qoder-qmind` scheduled tasks e `qca` deployments, que não são o agendador de automações do
  Desktop). Ausência registrada uma vez; nenhuma `--old-job-*` passada; a comprovação da automação
  antiga `5d018f81…` é a atestação vigente, caminho autorizado pela §4.1.
- Trava alheia: `RUN.lock` ausente em `LOCKROOT` e em `logs/qoder-foundation/state` **[medido]** —
  logo, **não havia trava para liberar**; nenhum `rm` foi usado.

## 4. Consequências (§4.2)

- **Nenhuma trava adquirida** → nenhum `lock-heartbeat`, nenhum `lock-release`.
- **Nenhuma** leitura de `state-read` / `backlog-validate` / `backlog-next` / `breaker-status` neste
  run: o gate de domínio precede a seleção e bloqueou antes.
- **Nenhum** trabalho implementado, **nenhum** teste executado, **nenhuma** transição de backlog,
  **nenhum** commit/push/PR/merge, **nenhuma** escrita em automações.
- `state-write` **não foi tentado**: sem posse da trava o mecanismo responde `REFUSED` (§8.1) e uma
  tentativa só serviria para sobrescrever o checkpoint alheio. Limitação registrada aqui em vez de
  checkpoint novo.
- Worktree r42 **não reivindicada** nem tocada. `git status` da worktree **[medido 03:40Z]**: HEAD
  `1b2cdbef314bd4ec1b4a3ef93ff1e293a2f6a95d` inalterado, reflog sem commit desde 12/07 06:13Z, e as 4 alterações
  preexistentes preservadas sem commit (`M platform/src/preset-media-verify.ts`,
  `M platform/tests/preset-media-verify.test.ts`, `?? tools/ci_studio_preset_flow_ui_proof.py`,
  `?? tools/ci_studio_preset_negative_proof.py`).
- Checkout principal: `main` local **252 atrás** de `origin/main` **[medido: `rev-list --left-right --count`]**;
  `git fetch origin --prune` executado (exit 0); **nenhum** pull/reset/clean/stash/troca de branch.
- Backlog e disjuntor **intactos** quanto a transições de item: 43 itens, `da6f312d42dd0113` segue
  `open` com `consecutive 1` (estado do run 5, não alterado por mim antes deste registro).

## 5. Registro no disjuntor (§8.3)

`breaker-record --outcome blocked` com categoria **nova**
`sessao-de-execucao-ativa-no-dominio` (fingerprint distinto de `da6f312d42dd0113`) **[medido no output]**.

Leitura do mecanismo que fundamenta a escolha **[medido: qf.py:1173-1195]**: `consecutive` conta só
eventos do **mesmo fingerprint**, e o circuito abre em `consecutive >= threshold`. Uma causa inédita
resulta `consecutive 1` → `BLOCK_RECORDED`, circuito `CLOSED`. `blockedSinceResolution` sobe para 2,
mas esse campo não gatinga o circuito. **Nenhum** `--threshold` foi alterado e **nenhum** registro foi
duplicado — o efeito contrário (forçar OPEN por re-rótulo) seria adulteração do guardrail.

**[deduzido]** A janela do run 5 (`fila-sem-trabalho-elegivel-portao-do-titular`) permanece a condição
de fundo da fila: se este tick tivesse chegado à seleção, o mais provável era `NO_ELIGIBLE_WORK`
reincidente. Não afirmei isso como medido — a seleção não foi executada.

## 6. Ação exigida (do titular / supervisor)

1. Aguardar o término da sessão que opera em `<RAIZ>/.workspace/` agora (escrita ativa 03:21Z→03:44Z)
   e só então permitir novo tick da QODER-03; **ou**
2. Pausar o agendamento `83157160-3b31-4121-8ed6-71270fcf8f30` enquanto durar a finalização/QODER-06,
   para não consumir ticks em domínio ocupado. A pausa é competência do **supervisor interativo**;
   este run não desativa, edita nem remove job algum (§9).
3. O portão da fila em si continua o mesmo do run 5: validar N.4 e N.5 (`awaiting_validation`) ou
   promover itens `lane=backlog-tecnico` (`authorization: proposed`). Detalhe em
   `.workspace/logs/qoder-foundation/runs/BLOQUEIO-SISTEMICO.md` — documento único, não reescrito aqui.
4. A atestação vence `2026-12-08T21:11:58Z`. Renovar é competência exclusiva do supervisor; este run
   não a tocou.

## 7. Próximo passo recomendado para a execução seguinte

Repetir o protocolo: gate → domain-check. Se o domínio estiver livre (sem escrita ativa, sem sessão
`running`, sem porta do Studio), seguir para seleção. Não herdar deste log nenhuma conclusão sobre a
fila: a seleção não rodou neste tick.

## 8. Portabilidade (§10.5)

Nenhum arquivo do projeto foi criado ou mantido fora de
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`. Escrita deste run: este `.md`,
`domain-check-run6.json` em `.workspace/tmp/qoder02/`, e os apêndices de continuidade em
`.workspace/logs/qoder-foundation/state/` (todos sob `<RAIZ>/.workspace/`, fora do Git).
Exceções de transporte não controladas por este run: cache de saída do CLI em
`%TEMP%\qoder-cli\...\tasks\` (arquivo do task de fundo que eu mandei matar) e o ledger interno do
plugin TaskFlow (intocado).

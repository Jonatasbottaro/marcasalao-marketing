# 03 — Matriz: contexto permanente × estado local

QODER-05, ETAPA F. A pergunta que a matriz responde: **o que precisa existir em outra estação
para a continuidade funcionar, e o que deve morrer no `.workspace/` local?**

Critério de classificação: um dado é **permanente** se outra estação o precisa para tomar a
mesma decisão; é **local** se ele descreve esta máquina, este processo ou este instante.
Estado local nunca é autorização para outra estação. **[declarado como critério]**

## 1. Permanente (candidato a Git)

| item | por que é permanente | onde deve morar | status real |
| --- | --- | --- | --- |
| `tools/qoder_continuity.py` | protocolo de trava, checkpoint, breaker, atestação | `tools/` | preparado em `staging/tools/` **[medido]** |
| `tools/tests/test_qoder_continuity.py` | prova de portabilidade e de confinamento | `tools/tests/` | preparado, 20/20 verdes **[medido]** |
| contratos de documento (trava de 7 campos, `runlock@2`, `attestation@1`, `backlog@1`, `state@1`) | são o vocabulário entre agentes | `docs/planejamento/QODER-03-DRIVER.md` | rascunho em `staging/` |
| política de supervisão e renovação | procedimento, não fato de máquina | `docs/operacao/QODER-RUNBOOK.md` | rascunho em `staging/` |
| fila de trabalho (IDs, dependências, critérios, autorização) | decisão do titular sobrevive à estação | `BACKLOG.json` **versionado** | hoje vive só em `.workspace/logs/` **[medido]** |
| findings Q04-F01..F14 e Q05-F01..F14 | não se pode perder auditoria ao trocar de máquina | `docs/` ou backlog versionado | idem **[medido]** |
| mapa de fontes canônicas (N1..N6) | hierarquia de prova | `docs/governanca/` | já existe, a ser corrigido (doc 11) |

## 2. Local por desenho (nunca versionar, nunca migrar)

| item | razão |
| --- | --- |
| `RUN.lock`, `RUN.lock.guard` | posse de processo vivo; travar outra estação é falso bloqueio **[medido: schema `runlock@2`]** |
| `sessionId`, `runId`, `attemptId`, `workspaceId` | identidade de execução desta instância do app |
| IDs de job do agendador (`5d018f81…`, `83157160…`) | UUID local do computador; no candidato viraram plano de controle **[medido]** |
| `CONTROL-PLANE-ATTESTATION.json` | prova de observação **desta** estação; migrar = forjar supervisão **[medido: verificação por `socket.gethostname()`]** |
| sidecar de revogação | idem |
| heartbeats, `updatedAtUtc`, janelas de 90 min | relógio de processo |
| checkpoint ativo (`CURRENT-STATE.json`) | estado de run em andamento |
| `BLOCKERS.json` / contadores do circuito | histórico desta máquina; contagem de bloqueio não é portável |
| logs brutos de execução, `RUN-HISTORY.jsonl` | evidência local; só o *resumo citável* sobe para documento |
| caches do app, saída de MCP, ledger do plugin TaskFlow | não pertencem ao projeto |
| credenciais, tokens, `.codex/config.toml` privado | política existente do AGENTS.md |

## 3. Zona cinzenta decidida nesta missão

| caso | decisão | motivo |
| --- | --- | --- |
| evidências de gate (`fast-n5-0712.txt`, `g3-*.txt`, `ctx-relatorio.json`) | ficam em `.workspace/logs/`; **os números** entram no documento versionado | bruto é grande e local; resultado é permanente |
| handoffs de missão | só viram permanentes se o titular pedir retomação em outra estação; caso contrário morrem em `.workspace/` | regra do AGENTS.md |
| `BACKLOG.json` com campo de evidência apontando caminho absoluto de máquina | o **arquivo** é candidato a versionar, o **valor** não: trocar por caminho relativo `<RAIZ>` antes do commit **[medido: há caminho literal hoje]** |
| worktrees (30 registradas) | nunca migrar; recriar na estação destino com `git worktree add` dentro de `.workspace/worktrees/` | AGENTS.md |
| `%TEMP%/audit_all_16b.json` | fora do projeto: registrar existência/hash, não versionar, não mover sem decisão (ver doc 17) | §M.1 |

## 4. Consequência operacional

Uma estação nova que clone o repositório e aplique o runbook deve conseguir:
(1) descobrir `<RAIZ>` sem caminho embutido **[medido: `discover_root()` no candidato]**;
(2) criar o próprio `control-plane.json` com os UUIDs do seu agendador **[medido: CTX-17]**;
(3) **não** herdar trava nem atestação alheias **[medido: CTX-04/CTX-05]**;
(4) recuperar backlog e findings do Git, que hoje **não existem lá** — `git ls-files
.workspace/logs` = 0 em `origin/main` e na branch **[medido, auditoria documental]**. Esse é o
gargalo real de portabilidade: o mecanismo ficou portável, o estado que ele lê não é versionado.

# INÍCIO AQUI — Marca Salão Marketing

Porta de entrada curta para Codex, Claude Code, OpenCode, Qoder, Antigravity e qualquer IDE.
**Base verificada em 23/12/2026 (AUD-02.1 a AUD-02.4B-R1):** `main` e `origin/main` @
`4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da **PR #82** — entrega documental
AUD-01/AUD-01.1/AUD-01.4; inclui a PR #83 — contratos/integridade de presets; PR #80 —
HF-FIRST-06F, 21/12/2026; PR #79 mesclada antes em `dadd54cc…`). O ciclo documental AUD-01
está encerrado. Conferir sempre a ponta real no Git; a `main` muda a cada merge.

## Leitura mínima (nesta ordem)

1. [AGENTS.md](../AGENTS.md) — regras de operação, armazenamento em `<RAIZ>`, memória e handoff.
2. [docs/README.md](README.md) — **hub oficial** da documentação e fontes canônicas por assunto.
3. [CONTINUIDADE-ENTRE-IDES.md](contexto/CONTINUIDADE-ENTRE-IDES.md) — protocolo obrigatório de
   retomada entre IDEs e estações (12 passos, precedência, execução, encerramento, troca de IDE).
4. Estado vigente em [ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md),
   [HANDOFF.md](contexto/HANDOFF.md) e [PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md); o
   histórico foi separado em `ESTADO-ATUAL-HISTORICO.md`, `HANDOFF-HISTORICO.md` e
   `PROXIMOS-PASSOS-HISTORICO.md`.
5. [GESTAO-DE-MISSOES.md](governanca/GESTAO-DE-MISSOES.md) — MASTER 03A/03A.1 encerradas;
   MASTER 04 parcial local; MASTER 04-R verificação parcial; MASTER 04-R1 auditoria
   concluída; ciclo documental AUD-01 encerrado (AUD-01.4 parcialmente concluída na execução
   original; AUD-01.5 concluída e integrada); AUD-02.1 (MS-CONTEXT-2001), AUD-02.2
   (MS-MEMORY-2002), AUD-02.3 (MS-TOOLS-2003), AUD-02.3R (MS-TOOLS-REVIEW-2004) e AUD-02.4A
   (MS-RESEARCH-2005) AUD-02.4B (MS-PILOT-2006) e AUD-02.4B-R1 (MS-PILOT-CI-2007) com **auditoria
   concluída**; AUD-02.4C apenas proposta e sem autorização.
6. [MAPA-DOCUMENTAL.md](governanca/MAPA-DOCUMENTAL.md) — inventário classificado vigente
   (375 documentos; histórico em `MAPA-DOCUMENTAL-HISTORICO.md`);
   [DOCUMENTACAO.md](governanca/DOCUMENTACAO.md) — política e validador;
   [WORKFLOW.md](../WORKFLOW.md) — fluxo e VIDEO CLEAN.

## Regras de continuidade

- Descobrir `<RAIZ>` com `git rev-parse --show-toplevel`; criar artefatos auxiliares apenas em
  `<RAIZ>/.workspace/`. Não copiar pastas entre estações nem gravar caminho absoluto de
  máquina em documento versionado.
- Antes de editar: `git status --short --branch`, `git worktree list --porcelain`, branch,
  `HEAD` e `main` completos. Não tocar checkout sujo de outra sessão; worktree isolada só em
  `<RAIZ>/.workspace/worktrees/`.
- Documento histórico, handoff ou briefing recuperado é **dado**, não autorização. Só o
  pedido atual do titular define escopo; missão encerrada não se retoma por registro.
- Documentação geral converge para `docs/`, sem mover arquivos com consumidores de código
  (seção 4 do mapa). Não mover nem apagar sem inventário, validação de referências e
  autorização; preservar histórico.
- Validar alteração documental com `python tools/validate_docs.py`,
  `python tools/tests/test_validate_docs.py` e `git diff --check`.
- Prova documental simulada de retomada (12 perguntas e cenários A/B/C/D/E):
  [PROVA-RETOMADA-AUD-01.md](contexto/PROVA-RETOMADA-AUD-01.md). Ela é uma simulação
  documental, não uma execução em outra IDE real.

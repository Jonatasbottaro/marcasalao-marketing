# Handoff: retomar o projeto

## AUD-02.1 — handoff vigente (23/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. O handoff anterior
  (AUD-01.4) foi preservado em [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md).
- **Base verificada:** `main` e `origin/main` @
  `4c009a6401d2603ef3c2b832949571db3e004ac6` — **PR #82 mesclada** (entrega documental
  AUD-01/AUD-01.1/AUD-01.4), que inclui a **PR #83** (`4524f98a`), a PR #80 (`fd9d228d`) e a
  PR #79 (`dadd54cc`). O ciclo documental AUD-01 está **encerrado**; conferir sempre a ponta
  real no Git.
- **Entrega desta missão (AUD-02.1 / MS-CONTEXT-2001):** inventário preliminar da engenharia
  de contexto — relatório
  [../engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md](../engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md),
  criado na branch `docs/aud-02-1-context-inventory` (worktree
  `.workspace/worktrees/aud021-context`); conferir no Git o estado da PR correspondente (a
  missão autoriza PR Draft; nesta estação o `gh` não está disponível — se não for possível
  abrir por CLI, registrar o bloqueio e preservar commit e relatório). Reconciliação
  documental pós-merge aplicada em `docs/contexto/README.md`, `ESTADO-ATUAL.md`, `HANDOFF.md`,
  `PROXIMOS-PASSOS.md`, `docs/governanca/GESTAO-DE-MISSOES.md`, além do hub `docs/README.md`,
  `docs/INICIO-AQUI.md`, `docs/contexto/CONTINUIDADE-ENTRE-IDES.md` e
  `docs/governanca/MAPA-DOCUMENTAL.md`. Somente documentação: zero renders, zero IA externa,
  zero alteração funcional/preset/tenant/campanha/memória/skills/MCP, zero merge/publicação/
  deploy.
- **Estados:** AUD-01.4 parcialmente concluída na execução original; AUD-01.5 concluída e
  integrada (merge `4c009a64`); ciclo AUD-01 encerrado; AUD-02.1 autorizada pelo titular
  (esta missão); AUD-02.2 recomendada, **não iniciada e sem autorização**. MASTER 03A/03A.1
  `ENCERRADA`; MASTER 04 `PARCIAL_LOCAL`; MASTER 04-R `VERIFICACAO_PARCIAL`; MASTER 04-R1
  `AUDITORIA_CONCLUIDA`.
- **Achados principais do inventário:** o consumidor do ai-memory não existe nesta estação
  (o marcador `.ai-memory.toml` está operacionalmente inerte — nenhuma opção tem efeito
  comprovado aqui); "Elephant" é o Elephant-Goldfish Model (EGM,
  `google/elephant-goldfish-model` v0.1.1, bundle `.agents/plugins/egm/` verificado, plugin
  Antigravity instalado com dados vazios); o checkout principal está em branch anterior à
  integração documental (`fd9d228d`, 13 HTMLs) e o worktree `hf06f5` tem 11 HTMLs — nenhum
  foi tocado por esta missão.
- **Trabalho local preservado:** HTMLs do MASTER 04 (13 no checkout principal, 11 no worktree
  `hf06f5`), scripts em `.workspace/tmp/hf-master-04/` e `.workspace/tmp/hf-master-04r/`,
  diagnóstico em `.workspace/logs/hf-master-04/` e backup
  `.workspace/archives/aud-01/20261222-0902/` (manifesto e SHA-256). Evidências sanitizadas
  desta missão em `.workspace/logs/aud021-context/`. O checkout principal está sujo de
  propósito e não foi alterado. `.workspace/` é local, não sincroniza.
- **Pendências:** HTMLs não consolidados; ausência de F2/G2/H; defeitos audiovisuais
  conhecidos de F/G; investigação HyperFrames futura; auditoria de worktrees (20 registros na
  estação em 23/12/2026); AUD-02.2 (auditoria aprofundada de memória/Elephant/
  `.ai-memory.toml`); decisão do titular sobre o destino do ai-memory/PR #1; ausência de
  relatório dedicado 06F; consolidação de documentos históricos/planejamento (P-09);
  decisões comerciais/editoriais do titular (P-10). Ver
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validações executadas na entrega:** `python -B tools/validate_docs.py`,
  `python -B -m unittest tools.tests.test_validate_docs -v`,
  `python -B -m unittest tools.tests.test_run_tests -v` e `git diff --check`; sem suítes de
  render/audiovisual.
- **Próxima ação segura:** revisar a PR e o relatório da AUD-02.1; aguardar pedido explícito
  do titular para qualquer missão além desta. AUD-02.2 é apenas recomendada. Para retomar,
  seguir os 12 passos de [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md).
  **Não** retomar MASTER 03A nem missão encerrada por `.workspace/logs/.../execution-state.json`
  (registro operacional histórico; não é comando de retomada).
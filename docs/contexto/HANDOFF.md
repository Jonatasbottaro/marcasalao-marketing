# Handoff: retomar o projeto

## AUD-01.4 — handoff vigente (22/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. Esses arquivos de
  estado contêm só a zona vigente; o histórico foi preservado em
  [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md),
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md),
  [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md) e
  [MAPA-DOCUMENTAL-HISTORICO.md](../governanca/MAPA-DOCUMENTAL-HISTORICO.md).
- **Base verificada:** `main` e `origin/main` @
  `4524f98a7430e2751dd91ff09292fe00d9cebdee` — **PR #83 mesclada** (contratos/integridade de
  presets), que inclui a **PR #80 mesclada** em 21/12/2026 (PR #79 mesclada antes em
  `dadd54cc68bbe31b279943f46a3a7336ea1e4c67`).
- **Entrega AUD-01/AUD-01.1:** consolidação documental na branch
  `docs/aud-01-documentation-governance` (worktree `.workspace/worktrees/aud01-docs`),
  **PR #82 (Draft)** — https://github.com/Jonatasbottaro/marcasalao-marketing/pull/82 —
  aberta e **não mesclada**. Entrega: hub [docs/README.md](../README.md), protocolo
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md), registro
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md), inventário classificado
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md), validador
  `tools/validate_docs.py` com testes sintéticos `tools/tests/test_validate_docs.py` e prova
  [PROVA-RETOMADA-AUD-01.md](PROVA-RETOMADA-AUD-01.md). Somente documentação: zero renders,
  zero IA externa, zero alteração funcional/preset/tenant/campanha, zero
  merge/publicação/deploy.
- **Integração AUD-01.4:** a PR #83 (contratos/integridade de presets, AUD-01.2/AUD-01.3)
  foi integrada na `main` por merge commit `4524f98a`; a branch da PR #82 foi atualizada com
  essa main. A frente documental AUD-01/AUD-01.1 permanece somente documental.
- **Estados:** AUD-01.4 (MS-MERGE-1005) em fase de integração (integração controlada das PRs
  #83 e #82); AUD-01, AUD-01.1, AUD-01.2 e AUD-01.3 com `AUDITORIA_CONCLUIDA` (AUD-01.2/3
  integradas via PR #83); MASTER 03A e 03A.1 `ENCERRADA`; MASTER 04 `PARCIAL_LOCAL`; MASTER
  04-R `VERIFICACAO_PARCIAL`; MASTER 04-R1 `AUDITORIA_CONCLUIDA`; AUD-02 `RECOMENDADA`,
  **não iniciada e sem autorização**.
- **Trabalho local preservado:** HTMLs do MASTER 04 (13 no checkout principal, 11 no
  worktree `hf06f5`), scripts em `.workspace/tmp/hf-master-04/` e
  `.workspace/tmp/hf-master-04r/`, diagnóstico em `.workspace/logs/hf-master-04/` e backup
  `.workspace/archives/aud-01/20261222-0902/` (manifesto e SHA-256). O checkout principal
  está sujo de propósito e não foi alterado. `.workspace/` é local, não sincroniza.
- **Pendências:** HTMLs não consolidados; ausência de F2/G2/H; defeitos audiovisuais
  conhecidos de F/G; investigação HyperFrames futura; auditoria de worktrees; auditoria de
  engenharia de contexto (memória/skills/MCP/`.ai-memory.toml`, candidata a AUD-02);
  ausência de relatório dedicado 06F; consolidação de documentos históricos/planejamento
  (P-09); decisões comerciais/editoriais do titular (P-10). Ver
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validações executadas na entrega:** `python tools/validate_docs.py` (somente leitura),
  `python tools/tests/test_validate_docs.py` e `git diff --check`; sem suítes de
  render/audiovisual.
- **Próxima ação segura:** a AUD-01.4 conduz a integração controlada: a PR #83 já está
  integrada na `main`; a branch da PR #82 foi atualizada com a main e está em reconciliação
  documental. Revisar/decidir a PR #82 (Draft) sem merge automático. Aguardar pedido
  explícito do titular para qualquer missão além desta; para retomar, seguir os 12 passos de
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). **Não** retomar MASTER 03A ou
  outra missão encerrada por `.workspace/logs/.../execution-state.json` (é registro
  operacional histórico) e **não** iniciar AUD-02 sem autorização.

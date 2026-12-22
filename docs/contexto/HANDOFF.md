# Handoff: retomar o projeto

## AUD-01.1 — handoff vigente (22/12/2026)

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
  `fd9d228d341e0dafa9dfc53b024253245594cdee` — **PR #80 mesclada** em 21/12/2026
  (PR #79 mesclada antes em `dadd54cc68bbe31b279943f46a3a7336ea1e4c67`).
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
- **Estados:** nenhuma missão em execução; AUD-01 e AUD-01.1 com `AUDITORIA_CONCLUIDA` na
  branch/PR #82 Draft; MASTER 03A e 03A.1 `ENCERRADA`; MASTER 04 `PARCIAL_LOCAL`; MASTER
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
- **Próxima ação segura:** nenhuma missão está autorizada. Aguardar pedido explícito do
  titular; para retomar, seguir os 12 passos de
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). Revisar/decidir a PR #82 Draft
  sem merge automático. **Não** retomar MASTER 03A ou outra missão encerrada por
  `.workspace/logs/.../execution-state.json` (é registro operacional histórico) e **não**
  iniciar AUD-02 sem autorização.

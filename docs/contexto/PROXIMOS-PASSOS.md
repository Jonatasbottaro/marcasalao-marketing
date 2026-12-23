# Próximos passos

**Base verificada (AUD-02.1, 23/12/2026):** `main` e `origin/main` @
`4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da **PR #82** — entrega documental
AUD-01/AUD-01.1/AUD-01.4; inclui PR #83 — contratos/integridade de presets, `4524f98a`; PR
#80 — HF-FIRST-06F, 21/12/2026; PR #79 mesclada antes em `dadd54cc…`). O ciclo documental
AUD-01 está encerrado; conferir sempre a ponta real no Git.
**Este arquivo contém só a fila vigente**; o histórico das rodadas anteriores foi preservado
em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md).

## Fila vigente após AUD-02.1 (23/12/2026)

1. **Revisão da entrega AUD-02.1:** conferir o relatório
   `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md` e a PR da branch
   `docs/aud-02-1-context-inventory` (conferir o estado no Git); decidir as recomendações
   priorizadas. Não fazer merge automático nem push na `main`.
2. **AUD-01 encerrada como ciclo documental:** AUD-01.4 foi parcialmente concluída na
   execução original; AUD-01.5 concluída e integrada (merge `4c009a64`). MASTER 03A/03A.1
   estão encerradas e não se retomam por registro histórico.
3. **AUD-02.2 (recomendada, não iniciada, sem autorização):** auditoria aprofundada de
   memória/Elephant/`.ai-memory.toml` (consumidor real, efeito das opções, destino da árvore
   `memory/` e da PR #1), seguida de AUD-02.3 (MCPs em profundidade). O inventário
   preliminar está em `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md`; incluir a
   auditoria de worktrees (20 registros na estação em 23/12/2026; principal e `hf06f5` sujos)
   e a reconciliação das pendências em
   [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
4. **Decisão do titular sobre o ai-memory/PR #1:** o marcador `.ai-memory.toml` está sem
   consumidor comprovado nesta estação; decidir entre instalar (com credencial própria),
   manter apenas o marcador ou arquivar a PR #1 (`codex/ai-memory-integration`).
5. **MASTER 04 — `PARCIAL_LOCAL`, não consolidado:** preservar e, só com autorização
   explícita, decidir o destino dos 13 HTML no checkout principal e 11 no worktree
   `hf06f5`, dos 17 scripts em `.workspace/tmp/hf-master-04/` e do diagnóstico em
   `.workspace/logs/hf-master-04/diagnostico_falhas.md`. Backup AUD-01 disponível em
   `.workspace/archives/aud-01/20261222-0902/` (local).
6. **MASTER 04-R — `VERIFICACAO_PARCIAL`:** três scripts em
   `.workspace/tmp/hf-master-04r/`; não há homologação. Ausência de F2/G2 (e H) conforme
   auditoria anterior permanece pendência, assim como os defeitos audiovisuais conhecidos de
   F/G. Não corrigir nesta frente documental.
7. **Investigação HyperFrames futura:** não iniciada; escopo e decisão dependem do titular.
   Não há relatório dedicado da HF-FIRST-06F em `docs/hyperframes-criativo/`.
8. **Consolidação documental remanescente (P-09):** revisar aderência dos R42 (5),
   TEMPORAL-02, BACKLOG criativo, README criativo e plano de finalização; manter os avisos de
   documento histórico/desatualizado/pendente até decisão. Nenhum deles autoriza produção.
9. **Decisões comerciais e editoriais do titular (P-10):** D1–D3 do checklist de decisões
   (identidade visual externa, analytics oficial, checklist final), aderência funcional dos
   presets R4.2, aprovação de campanhas e teste em dispositivo físico. Nada disso autoriza
   produção, publicação ou agendamento.
10. **Itens humanos preservados de rodadas anteriores:** avaliação das candidatas do lab
   (A/B/C/D/E/F/G) sem campanha iniciada; B06.2/B24.3/B30.4 (NOT RUN) e B06.3 (FAIL
   histórico) permanecem registros datados.
11. **Validação para qualquer entrega documental futura:** `python tools/validate_docs.py`,
    `python tools/tests/test_validate_docs.py` e `git diff --check`.

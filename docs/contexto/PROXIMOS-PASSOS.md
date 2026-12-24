# Próximos passos

**Base verificada (AUD-01.4, 22/12/2026):** `main` e `origin/main` @
`4524f98a7430e2751dd91ff09292fe00d9cebdee` (merge da **PR #83** — contratos/integridade de
presets; inclui PR #80 — HF-FIRST-06F, 21/12/2026; PR #79 mesclada antes em `dadd54cc…`).
A entrega documental está na branch `docs/aud-01-documentation-governance` com a **PR #82**
(Draft) aberta e ainda não mesclada.
**Este arquivo contém só a fila vigente**; o histórico das rodadas anteriores foi preservado
em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md).

## Fila vigente após AUD-01.4 (22/12/2026)

1. **AUD-01.4 (MS-MERGE-1005) conduz a integração controlada.** A PR #83 já está integrada
   na `main` (merge `4524f98a`); a branch da PR #82 foi atualizada com a main e está em
   reconciliação documental. AUD-01, AUD-01.1, AUD-01.2 e AUD-01.3 têm auditoria concluída.
   MASTER 03A/03A.1 estão encerradas e não se retomam por registro histórico. AUD-02 é
   apenas **recomendada**; não iniciar sem pedido explícito.
2. **Revisão humana da PR #82 (Draft):** conferir diff documental, validador e testes;
   decidir integração futura. Não fazer merge automático nem push na `main`.
3. **AUD-02 (recomendada, não iniciada):** auditoria de engenharia de contexto — memória,
   skills, MCP e `.ai-memory.toml` (não alterados na AUD-01/AUD-01.1); incluir auditoria de
   worktrees (17 pré-existentes + `aud01-docs`; principal e `hf06f5` sujos) e reconciliação
   das pendências em [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
4. **MASTER 04 — `PARCIAL_LOCAL`, não consolidado:** preservar e, só com autorização
   explícita, decidir o destino dos 13 HTML no checkout principal e 11 no worktree
   `hf06f5`, dos 17 scripts em `.workspace/tmp/hf-master-04/` e do diagnóstico em
   `.workspace/logs/hf-master-04/diagnostico_falhas.md`. Backup AUD-01 disponível em
   `.workspace/archives/aud-01/20261222-0902/` (local).
5. **MASTER 04-R — `VERIFICACAO_PARCIAL`:** três scripts em
   `.workspace/tmp/hf-master-04r/`; não há homologação. Ausência de F2/G2 (e H) conforme
   auditoria anterior permanece pendência, assim como os defeitos audiovisuais conhecidos de
   F/G. Não corrigir nesta frente documental.
6. **Investigação HyperFrames futura:** não iniciada; escopo e decisão dependem do titular.
   Não há relatório dedicado da HF-FIRST-06F em `docs/hyperframes-criativo/`.
7. **Consolidação documental remanescente (P-09):** revisar aderência dos R42 (5),
   TEMPORAL-02, BACKLOG criativo, README criativo e plano de finalização; manter os avisos de
   documento histórico/desatualizado/pendente até decisão. Nenhum deles autoriza produção.
8. **Decisões comerciais e editoriais do titular (P-10):** D1–D3 do checklist de decisões
   (identidade visual externa, analytics oficial, checklist final), aderência funcional dos
   presets R4.2, aprovação de campanhas e teste em dispositivo físico. Nada disso autoriza
   produção, publicação ou agendamento.
9. **Itens humanos preservados de rodadas anteriores:** avaliação das candidatas do lab
   (A/B/C/D/E/F/G) sem campanha iniciada; B06.2/B24.3/B30.4 (NOT RUN) e B06.3 (FAIL
   histórico) permanecem registros datados.
10. **Validação para qualquer entrega documental futura:** `python tools/validate_docs.py`,
    `python tools/tests/test_validate_docs.py` e `git diff --check`.

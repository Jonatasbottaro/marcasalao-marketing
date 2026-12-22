# Estado atual do projeto

**Base verificada (AUD-01.1, 22/12/2026):** `main` e `origin/main` @
`fd9d228d341e0dafa9dfc53b024253245594cdee` — merge da **PR #80**
(`feat/hf-first-06f-creative-hyperframes`, 21/12/2026); a **PR #79**
(`feat/hf-first-06e-studio-operational`) foi mesclada antes em
`dadd54cc68bbe31b279943f46a3a7336ea1e4c67`. A entrega documental está na branch
`docs/aud-01-documentation-governance`, worktree `.workspace/worktrees/aud01-docs`, com a
**PR #82 (Draft)** aberta e **não mesclada**. Conferir sempre a ponta real no Git.

**Este arquivo contém somente o estado vigente.** O histórico das rodadas anteriores foi
preservado sem reescrita em [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md); menções
antigas a PRs em Draft, bases superadas ou missões encerradas pertencem àquele registro.

## Situação vigente (22/12/2026)

- **Missões:** nenhuma missão em execução. `AUD-01 (MS-DOC-1001)` e `AUD-01.1 (MS-DOC-1002)`
  têm `AUDITORIA_CONCLUIDA` na branch/PR #82 Draft, com integração pendente; MASTER 03A e
  MASTER 03A.1 estão `ENCERRADA`; MASTER 04 está `PARCIAL_LOCAL`; MASTER 04-R está
  `VERIFICACAO_PARCIAL`; MASTER 04-R1 tem `AUDITORIA_CONCLUIDA`; AUD-02 está `RECOMENDADA`,
  **não iniciada e sem autorização**. Fonte: [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3.
- **Já integrado na `main` (PR #80):** preset `pc-saas-product-showcase-v2` e variante
  `pc-saas-product-showcase-v2-compact` v1.0.0 em `platform/registry/preset-templates.json`;
  candidatas **F** (R2, V2, 23 s / 7 cenas) e **G** (R3, V2 Compact, 13 s / 4 cenas) em
  VIDEO CLEAN, sem áudio e sem legenda narrativa queimada, com artefatos locais em
  `.workspace/tmp/hf03a-cand-f/output/` e `.workspace/tmp/hf03a-cand-g/output/`. Não são
  campanhas aprovadas. A HF-FIRST-06F não tem relatório dedicado em
  `docs/hyperframes-criativo/`; o registro é o histórico da PR #80 e as rodadas anteriores.
- **Documentação centralizada (AUD-01/AUD-01.1):** hub oficial
  [docs/README.md](../README.md); protocolo
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md); inventário classificado
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19 e Apêndice A (367 documentos);
  validador somente leitura `tools/validate_docs.py` com testes sintéticos em
  `tools/tests/test_validate_docs.py`. Histórico separado em
  [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md),
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md),
  [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md) e
  [MAPA-DOCUMENTAL-HISTORICO.md](../governanca/MAPA-DOCUMENTAL-HISTORICO.md).
  Entrega somente documental: zero renders, zero IA externa, zero alteração funcional, de
  preset, tenant ou campanha, zero publicação/deploy/merge. Correções seguras aplicadas:
  templates alinhados ao VIDEO CLEAN (MKT-VIDEO-002), `CLAUDE.md` de templates convertidos
  em ponteiros e índices de campanhas dos tenants completados; decisões comerciais/editoriais
  restantes seguem registradas como pendentes.
- **Trabalho local parcial preservado (não consolidado):**
  - MASTER 04: 13 HTML modificados no checkout principal e 11 HTML modificados no worktree
    `hf06f5`; 17 scripts e evidências em `.workspace/tmp/hf-master-04/`; diagnóstico em
    `.workspace/logs/hf-master-04/diagnostico_falhas.md`. Sem branch, commit, PR, render novo
    ou relatório próprio.
  - MASTER 04-R: três scripts em `.workspace/tmp/hf-master-04r/`, sem homologação.
  - Backup AUD-01 em `.workspace/archives/aud-01/20261222-0902/` (47 itens verificados,
    `manifesto.json` SHA-256 `a5c70009f0725b0cf7476272c6ed61726a60ac4cc32705b98d899b6b05aececb`,
    `SHA256SUMS.txt`, `verificacao.json`); originais não tocados. Artefato **local**, não
    sincroniza por Git.
- **Pendências registradas:** HTMLs não consolidados do MASTER 04; ausência de F2/G2/H
  conforme auditoria anterior (`MS-AUDIT-7429`); defeitos audiovisuais conhecidos de F/G;
  investigação HyperFrames futura; auditoria de worktrees (17 pré-existentes + `aud01-docs`;
  checkout principal e `hf06f5` sujos); auditoria de engenharia de contexto (memória, skills,
  MCP, `.ai-memory.toml`), candidata a AUD-02; ausência de relatório dedicado HF-FIRST-06F;
  consolidação de documentos históricos/planejamento (P-09); decisões comerciais e
  editoriais do titular (P-10). Lista completa em
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validação da entrega:** `python tools/validate_docs.py` (somente leitura),
  `python tools/tests/test_validate_docs.py` e `git diff --check`, sem suítes de
  render/audiovisual. A prova documental simulada de retomada (12 perguntas e cenários
  A/B/C, sem execução em outra IDE real) está em
  [PROVA-RETOMADA-AUD-01.md](PROVA-RETOMADA-AUD-01.md).
- **Próxima ação segura:** nenhuma missão está autorizada; aguardar pedido explícito do
  titular. A PR #82 permanece **Draft** até decisão humana; não fazer merge sem autorização.

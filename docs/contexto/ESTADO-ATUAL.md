# Estado atual do projeto

**Base verificada (AUD-01.4, 22/12/2026):** `main` e `origin/main` @
`4524f98a7430e2751dd91ff09292fe00d9cebdee` — merge da **PR #83**
(contratos/integridade de presets, AUD-01.2/AUD-01.3), que inclui o merge da **PR #80**
(`feat/hf-first-06f-creative-hyperframes`, 21/12/2026) em
`fd9d228d341e0dafa9dfc53b024253245594cdee`; a **PR #79**
(`feat/hf-first-06e-studio-operational`) foi mesclada antes em
`dadd54cc68bbe31b279943f46a3a7336ea1e4c67`. A entrega documental está na branch
`docs/aud-01-documentation-governance`, worktree `.workspace/worktrees/aud01-docs`, com a
**PR #82** aberta (Draft) e ainda **não mesclada**. Conferir sempre a ponta real no Git.

**Este arquivo contém somente o estado vigente.** O histórico das rodadas anteriores foi
preservado sem reescrita em [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md); menções
antigas a PRs em Draft, bases superadas ou missões encerradas pertencem àquele registro.

## Situação vigente (22/12/2026)

- **Missões:** `AUD-01 (MS-DOC-1001)`, `AUD-01.1 (MS-DOC-1002)`, `AUD-01.2 (MS-CI-1003)` e
  `AUD-01.3 (MS-INTEGRITY-1004)` têm `AUDITORIA_CONCLUIDA` (AUD-01.2/AUD-01.3 integradas na
  `main` via PR #83); `AUD-01.4 (MS-MERGE-1005)` está em fase de integração (integração
  controlada das PRs #83 e #82); MASTER 03A e MASTER 03A.1 estão `ENCERRADA`; MASTER 04 está
  `PARCIAL_LOCAL`; MASTER 04-R está `VERIFICACAO_PARCIAL`; MASTER 04-R1 tem
  `AUDITORIA_CONCLUIDA`; AUD-02 está `RECOMENDADA`, **não iniciada e sem autorização**.
  Fonte: [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3.
- **Já integrado na `main` (PR #80):** preset `pc-saas-product-showcase-v2` e variante
  `pc-saas-product-showcase-v2-compact` v1.0.0 em `platform/registry/preset-templates.json`;
  candidatas **F** (R2, V2, 23 s / 7 cenas) e **G** (R3, V2 Compact, 13 s / 4 cenas) em
  VIDEO CLEAN, sem áudio e sem legenda narrativa queimada, com artefatos locais em
  `.workspace/tmp/hf03a-cand-f/output/` e `.workspace/tmp/hf03a-cand-g/output/`. Não são
  campanhas aprovadas. A HF-FIRST-06F não tem relatório dedicado em
  `docs/hyperframes-criativo/`; o registro é o histórico da PR #80 e as rodadas anteriores.
- **Integridade de presets (PR #83, AUD-01.2/AUD-01.3):** contratos de catálogo, integridade
  e allowlist reconciliados com o inventário real; EOL de V2/Compact fixado no
  `.gitattributes`; V2 Compact reconciliado com o hash `d4bf9ad9` (o hash histórico
  `37b3921c` permanece como `historical-compat`); o órfão `c7c020a0` segue retido como
  `blocked-orphan-retain`, pendente de decisão do titular; auditoria de `--skip-check`
  concluída (opt-in, sem fallback automático, sem ignorar controles obrigatórios); proposta
  de governança R42 em `docs/planejamento/R42-PROPOSTA-GOVERNANCA-PRESETS.md`. Os três
  presets (original, V2 e Compact) têm integridade positiva; integridade técnica não é
  aprovação audiovisual/comercial.
- **Documentação centralizada (AUD-01/AUD-01.1):** hub oficial
  [docs/README.md](../README.md); protocolo
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md); inventário classificado
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19 e Apêndice A (368 documentos);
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
  editoriais do titular (P-10); decisão do titular sobre o órfão `c7c020a0` (PEND-GIT-02);
  revisão da descrição de `--skip-check` (PEND-AV-01) e registro de uso efetivo (PEND-AV-02);
  reconciliação de afirmações WCAG históricas sem evidência (PEND-AV-03); avaliação de
  checks obrigatórios na `main` (PEND-GIT-01). Lista completa em
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validação da entrega:** `python tools/validate_docs.py` (somente leitura),
  `python tools/tests/test_validate_docs.py` e `git diff --check`, sem suítes de
  render/audiovisual. A prova documental simulada de retomada (12 perguntas e cenários
  A/B/C/D/E, sem execução em outra IDE real) está em
  [PROVA-RETOMADA-AUD-01.md](PROVA-RETOMADA-AUD-01.md).
- **Próxima ação segura:** a AUD-01.4 (MS-MERGE-1005) conduz a integração controlada: a PR
  #83 já está integrada na `main`; a branch da PR #82 foi atualizada com a main e está em
  reconciliação documental. A PR #82 permanece **Draft** até decisão humana; não fazer merge
  sem autorização. AUD-02 permanece recomendada, não iniciada e sem autorização.

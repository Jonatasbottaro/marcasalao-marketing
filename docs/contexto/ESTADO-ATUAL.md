# Estado atual do projeto

**Base verificada (AUD-02.1 a AUD-02.4B-R1, 23/12/2026):** `main` e `origin/main` @
`4c009a6401d2603ef3c2b832949571db3e004ac6` — merge da **PR #82** (entrega documental
AUD-01/AUD-01.1/AUD-01.4, 22/12/2026), que consolida a branch
`docs/aud-01-documentation-governance`; inclui a **PR #83** (contratos/integridade de
presets, AUD-01.2/AUD-01.3) em `4524f98a7430e2751dd91ff09292fe00d9cebdee`, o merge da
**PR #80** (`feat/hf-first-06f-creative-hyperframes`, 21/12/2026) em
`fd9d228d341e0dafa9dfc53b024253245594cdee` e a **PR #79**
(`feat/hf-first-06e-studio-operational`) mesclada antes em
`dadd54cc68bbe31b279943f46a3a7336ea1e4c67`. Conferir sempre a ponta real no Git: afirmações
absolutas sobre merges e PRs envelhecem a cada integração.

**Este arquivo contém somente o estado vigente.** O histórico das rodadas anteriores foi
preservado sem reescrita em [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md); menções
antigas a PRs em Draft, bases superadas ou missões encerradas pertencem àquele registro.

**Adendo AUD-02.4C (24/12/2026, `MS-ARCH-CONTEXT-2008`):** consolidação arquitetural concluída
**na branch experimental** `experiment/aud-02-4b-context-pilot` (worktree `.workspace/worktrees/aud024b-pilot`),
**não integrada à `main`** (`4c009a64`). Entregas:
[AUD-02-4C-ARQUITETURA.md](../engenharia-contexto/AUD-02-4C-ARQUITETURA.md),
[DECISOES-CONTEXTO.md](../engenharia-contexto/DECISOES-CONTEXTO.md) (D1–D41 → 20 itens) e
[CTX-ADR-001-ENGENHARIA-CONTEXTO.md](../decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md)
(`PROPOSTA_PARA_APROVACAO`). Resultados: FTS5 sob demanda com recall mediano 1,000 no mesmo
corpus, recuperação de continuidade TIPO A + TIPO B cobrindo 100% dos obrigatórios em B05/B08/B11,
tokens medidos com `tiktoken` local, concorrência S11/S12, regressão S21–S40, 4.100 consultas de
estabilidade sem falha e portabilidade determinística em segundo ambiente limpo na mesma estação.
PR Draft permanece bloqueada por ausência de cliente GitHub autenticado; nenhuma aprovação de
arquitetura, merge, instalação permanente ou início de AUD-03.

## Situação vigente (23/12/2026, AUD-02.3)

- **Missões:** o ciclo documental AUD-01 está **encerrado**: `AUD-01 (MS-DOC-1001)`,
  `AUD-01.1 (MS-DOC-1002)`, `AUD-01.2 (MS-CI-1003)` e `AUD-01.3 (MS-INTEGRITY-1004)` têm
  `AUDITORIA_CONCLUIDA` (AUD-01.2/AUD-01.3 integradas na `main` via PR #83); `AUD-01.4
  (MS-MERGE-1005)` foi parcialmente concluída na execução original (a integração da PR #83
  ocorreu nela; a PR #82 aguardou decisão humana); `AUD-01.5` foi concluída e integrada
  (merge `4c009a64`). MASTER 03A e MASTER 03A.1 estão `ENCERRADA`; MASTER 04 está
  `PARCIAL_LOCAL`; MASTER 04-R está `VERIFICACAO_PARCIAL`; MASTER 04-R1 tem
  `AUDITORIA_CONCLUIDA`; `AUD-02.1 (MS-CONTEXT-2001)` e `AUD-02.2 (MS-MEMORY-2002)` têm
  `AUDITORIA_CONCLUIDA`, com entrega documental na branch
  `docs/aud-02-1-context-inventory` (conferir no Git e no MAPA-DOCUMENTAL); `AUD-02.3
  (MS-TOOLS-2003)` também tem `AUDITORIA_CONCLUIDA` (23/12/2026), com relatório próprio na
  mesma branch, assim como sua revisão `AUD-02.3R (MS-TOOLS-REVIEW-2004)` e a pesquisa
  tecnológica `AUD-02.4A (MS-RESEARCH-2005)` do piloto `AUD-02.4B (MS-PILOT-2006)` e da correção `AUD-02.4B-R1 (MS-PILOT-CI-2007)`.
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
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19 e Apêndice A (375 documentos);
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
- **Engenharia de contexto (AUD-02.1, AUD-02.2 e AUD-02.3, 23/12/2026):** inventário
  preliminar em `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md`, auditoria de
  memória/AI Memory/EGM em `docs/engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md` e auditoria
  de MCPs/skills/agentes/compatibilidade em
  `docs/engenharia-contexto/AUD-02-3-MCPS-SKILLS-E-AGENTES.md`, na branch
  `docs/aud-02-1-context-inventory` (worktree `.workspace/worktrees/aud021-context`);
  conferir no Git o estado da PR correspondente. Achados da AUD-02.2: o AI Memory upstream é
  ativo (Rust, MIT, v3.8.x), mas não está instalado nem operacional nesta estação; o
  `.ai-memory.toml` está inerte e `server="central-marketing-marcasalao"` não tem perfil
  local registrado (fail-closed); a PR #1 segue aberta/Draft, com 24 arquivos, 918 commits
  atrás e seed de vídeo incompatível com VIDEO CLEAN, e não deve ser mesclada; o EGM é
  protocolo de engenharia (não memória), com bundle `0.1.1`/commit `70406c4d` verificado
  offline (87 arquivos), divergente do upstream v0.2.0 e sem uso recente comprovado; a
  recomendação preliminar é o cenário E com operação padrão A (não instalar agora), com
  decisões do titular listadas no relatório. Achados da AUD-02.3: um único MCP de projeto
  versionado (`tools/studio_mcp_server.py`, opcional, requer Studio local); MCP Postiz/Hermes
  é externo/documentado (Servidor02, loopback 4007, chave em variável privada, 4 canais sem
  barreira por canal); 31 skills de projeto (456.315 B/447.967 chars de `SKILL.md`), lock v2
  com 9 entradas cujos hashes divergem 9/9 do SHA-256 local (cânone não documentado) e 22
  skills fora do lock; bundle EGM versionado íntegro (87 arquivos/374.753 B, verificador OK)
  e bundle Antigravity divergente/`unmatched` (92 arquivos/601.140 B); achados
  `CTX-TOOLS-001+` e decisões D12–D19 no relatório. A revisão AUD-02.3R (23/12/2026,
  `docs/engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md`) reconferiu os achados:
  `skills-lock.json` íntegro (9/9 hashes conferem com o algoritmo oficial do gerador
  `vercel-labs/skills`), espelhos das skills próprias com blob Git idêntico e texto
  equivalente (diferença só de EOL), métricas corrigidas (bytes × caracteres), plugin EGM do
  Antigravity divergente/`unmatched` (7 skills, sem `egm-lite`) e causa da dificuldade de PR
  identificada (nenhum cliente GitHub autenticado nesta estação). O checkout principal está em branch
  anterior à integração documental, com 13 HTMLs preservados. Zero alteração de memória,
  skills, MCP, plugin EGM, preset, renderizador ou código funcional nesta frente.
- **Pesquisa tecnológica (AUD-02.4A, 23/12/2026):** pesquisa pública comparativa registrada em
  `docs/engenharia-contexto/AUD-02-4A-PESQUISA-TECNOLOGICA.md`. Conclusões preliminares (não
  autorização): manter o cenário documental; piloto de indexação local (Serena via MCP +
  SQLite FTS5/ripgrep); memória local (AI Memory) somente após decisão e piloto; não adotar
  gateway MCP, banco vetorial ou framework de orquestração no porte atual; Obsidian apenas
  como leitor opcional. Nada foi instalado, baixado ou executado; decisões D27–D34 no
  relatório. A AUD-02.4B (piloto de indexação FTS5, Serena e benchmarks) foi executada em 23/12/2026, com relatório próprio `docs/engenharia-contexto/AUD-02-4B-PILOTO-E-BENCHMARKS.md`; a AUD-02.4C está apenas proposta. A AUD-02.4B-R1 (23/12/2026) corrigiu a falha de CI do piloto (importação do teste sob o runner) e está em `docs/engenharia-contexto/AUD-02-4B-R1-CORRECAO-CI.md`.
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
  investigação HyperFrames futura; auditoria de worktrees (20 registros na estação em
  23/12/2026, incluindo `aud021-context`; checkout principal e `hf06f5` sujos); engenharia de
  contexto com inventário na AUD-02.1, memória/AI Memory/EGM na AUD-02.2 e MCPs/skills/
   agentes/compatibilidade na AUD-02.3
  (relatórios em `docs/engenharia-contexto/`); decisões do titular sobre AI Memory/PR #1/EGM
  (item 14 do relatório da AUD-02.2) e sobre os achados `CTX-TOOLS`/D12–D19 da AUD-02.3 e
  D20–D26 da AUD-02.3R e D27–D34 da AUD-02.4A e D35–D38 da AUD-02.4B e D39–D41 da AUD-02.4B-R1; ausência de relatório dedicado HF-FIRST-06F;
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
- **Próxima ação segura:** o ciclo documental AUD-01 está encerrado (PR #82 integrada na
  `main` em `4c009a64`). As entregas da AUD-02.1 a AUD-02.4A estão na branch documental e a da AUD-02.4B/AUD-02.4B-R1 na branch `experiment/aud-02-4b-context-pilot` (worktree `.workspace/worktrees/aud024b-pilot`);
  branch `docs/aud-02-1-context-inventory`; conferir o estado da PR no Git (criação de PR
  Draft bloqueada nesta estação por ausência de `gh`/credencial). A AUD-02.4B, sua correção AUD-02.4B-R1 e a AUD-02.4C foram concluídas na branch experimental; a proposta arquitetural aguarda aprovação do titular e não autoriza integração automática. Não
  retomar MASTER 03A nem outra missão encerrada por registro histórico ou
  `execution-state.json` (registro operacional histórico).

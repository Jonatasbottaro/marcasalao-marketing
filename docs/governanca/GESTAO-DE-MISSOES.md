# Gestão de missões

**Base:** `main` e `origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6` (23/12/2026,
merge da **PR #82** — entrega documental AUD-01/AUD-01.1/AUD-01.4), que inclui a PR #83 em
`4524f98a7430e2751dd91ff09292fe00d9cebdee` e o merge da PR #80 em
`fd9d228d341e0dafa9dfc53b024253245594cdee`. Conferir sempre a ponta real no Git.
**Escopo:** registrar estados de missão, distinguir o que está encerrado do que é parcial,
atual ou apenas recomendado, e impedir que registro histórico seja lido como ordem de
retomada. Complementa [DOCUMENTACAO.md](DOCUMENTACAO.md),
[MAPA-DOCUMENTAL.md](MAPA-DOCUMENTAL.md) e
[CONTINUIDADE-ENTRE-IDES.md](../contexto/CONTINUIDADE-ENTRE-IDES.md).

## 1. Regras

- **Nenhuma missão é declarada concluída** enquanto critérios obrigatórios não estiverem
  provados com evidência datada, SHA e validação executada. Pendência aberta não se
  transforma em conclusão por ausência de erro.
- **Registro histórico não é comando de retomada.** Seção datada, handoff antigo, estado em
  `.workspace/logs/<missao>/execution-state.json` ou documento recuperado descrevem o que
  foi feito; só nova autorização explícita do titular inicia ou retoma trabalho.
- **Estado operacional local pode ficar em `.workspace/logs/<missao>/`**, que não sincroniza
  entre estações. O resumo durável (estado, evidência versionada, pendências e próximo
  passo) vive neste arquivo e nos documentos de contexto versionados.
- **Auditoria não altera o estado de outra missão.** AUD-01/AUD-01.1 registram o que
  encontraram; não promovem MASTER 04, não encerram pendências de produto e não iniciam
  AUD-02.
- **Transição de estado** exige: data, SHA de referência, critério atendido, evidência e
  link para o documento que a comprova. Sem isso, o estado permanece o anterior.
- **Autorização** vem do pedido atual do titular; este arquivo não autoriza render, IA,
  publicação, agendamento, deploy, merge, push na `main` nem remoção de worktree, branch ou
  evidência.

## 2. Estados

| Estado | Significado | Não confundir com |
| --- | --- | --- |
| `EM_EXECUCAO` | Missão autorizada em andamento nesta entrega. | Concluída; outra missão ativa. |
| `PARCIAL_LOCAL` | Implementação ou trabalho existe apenas em artefatos locais/worktree/HTML modificado, sem integração, commit, PR, render ou relatório próprio conforme o caso. | Homologada; verificada; pronta para retomar automaticamente. |
| `VERIFICACAO_PARCIAL` | Há scripts ou evidências parciais de verificação, sem fechamento do critério nem homologação. | Auditoria concluída; aceite. |
| `AUDITORIA_CONCLUIDA` | Auditoria/leitura terminou e emitiu relatório/registro datado. | Missão de produto concluída; pendências resolvidas. |
| `ENCERRADA` | Critérios obrigatórios provados e registrados; arquivo histórico preservado. | Missão atual; autorização para repetir. |
| `RECOMENDADA` | Próxima missão sugerida; **não iniciada**, sem autorização. | Planejada; autorizada; em execução. |
| `BLOQUEADA` | Impedida por dependência, credencial, ambiente ou decisão do titular. | Encerrada; parcial. |
| `SUBSTITUIDA` | Registro preservado, superado por decisão ou missão posterior. | Encerrada com critérios provados. |

## 3. Registro vigente das missões (23/12/2026)

| Missão | Estado | Base / evidência | Próximo passo e limites |
| --- | --- | --- | --- |
| **MASTER 03A** | `ENCERRADA` | Rodada de 21/12/2026; estado operacional local em `.workspace/logs/hf-master-03a/` (inclui `execution-state.json` e `creative-comparison.json`). Candidatas F/G e preset V2 Compact registrados no histórico. | Registro histórico. **Não** retomar por `execution-state.json`; orçamento 3/5 pertencia a esse estado. |
| **MASTER 03A.1** | `ENCERRADA` | Registro histórico da rodada, sem artefato versionado próprio; evidências operacionais locais em `.workspace/logs/hf-master-03a/` quando presentes. | Registro histórico. Não há comando de retomada. |
| **MASTER 04** | `PARCIAL_LOCAL` | Implementação parcial local: 13 HTML modificados no checkout principal (V2 e V2 Compact, incluindo dois `index.html`) e 11 HTML modificados no worktree `hf06f5`; 17 scripts e evidências em `.workspace/tmp/hf-master-04/`; diagnóstico em `.workspace/logs/hf-master-04/diagnostico_falhas.md`; backup AUD-01. Sem branch, commit, PR, render novo ou relatório próprio. | Não consolidado. Qualquer continuação exige autorização explícita; preservar HTMLs e backup antes. |
| **MASTER 04-R** | `VERIFICACAO_PARCIAL` | Três scripts em `.workspace/tmp/hf-master-04r/` (`verificar_videos.py`, `verificar_videos_final.py`, `calcular_hashes.py`); auditoria anterior não encontrou vídeos F2/G2/H. | Verificação parcial, não homologação. Ausência de F2/G2 registrada como pendência. |
| **MASTER 04-R1** | `AUDITORIA_CONCLUIDA` | `MS-AUDIT-7429` em `.workspace/logs/hf-master-04r1/MS-AUDIT-7429.json`: 17 worktrees, checkout principal e `hf06f5` sujos, última auditoria somente leitura. | Registro concluído; pendências locais passaram para AUD-01/AUD-02. |
| **AUD-01 (MS-DOC-1001)** | `AUDITORIA_CONCLUIDA` | Consolidação documental na branch `docs/aud-01-documentation-governance`, worktree `.workspace/worktrees/aud01-docs`, integrada na `main` pelo merge `4c009a64` (PR #82): hub `docs/README.md`, protocolo de continuidade, registro de missões, inventário classificado e validador `tools/validate_docs.py`. | Ciclo encerrado na AUD-01.5; não altera checkout principal. |
| **AUD-01.1 (MS-DOC-1002)** | `AUDITORIA_CONCLUIDA` | Refinamento na mesma branch: histórico extraído para documentos versionados próprios, validador desacoplado de PR/SHA/missão fixos com testes sintéticos, 9 dos 19 documentos problemáticos corrigidos (2 `DUPLICADO` + 7 `CONFLITANTE`) e notas de verificação nos 10 restantes. | Entrega documental concluída e integrada na `main` (merge `4c009a64`). |
| **AUD-01.2 (MS-CI-1003)** | `AUDITORIA_CONCLUIDA` | Reconciliação dos contratos de catálogo, integridade e allowlist de presets com o inventário real da `main` pós-PR #80; fixação de EOL de V2/Compact no `.gitattributes`. Integrada na `main` via PR #83 (merge `4524f98a`). | Registro técnico concluído; a consolidação documental foi integrada na PR #82 (merge `4c009a64`). |
| **AUD-01.3 (MS-INTEGRITY-1004)** | `AUDITORIA_CONCLUIDA` | Reconciliação legítima do V2 Compact (`d4bf9ad9`), auditoria de `--skip-check`, proposta de governança R42 e ampliação dos testes de integridade. Integrada na `main` via PR #83 (merge `4524f98a`). | Registro técnico concluído; o órfão `c7c020a0` segue retido como pendência de decisão do titular. Não inicia AUD-02. |
| **AUD-01.4 (MS-MERGE-1005)** | `AUDITORIA_CONCLUIDA` | Integração controlada das PRs #83 e #82 e consolidação documental da `main`. **Parcialmente concluída na execução original** (22/12/2026): a PR #83 foi integrada (merge `4524f98a`); a integração da PR #82 aguardou decisão humana e não foi executada naquela sessão. | Registro concluído; o remanescente foi executado e integrado na AUD-01.5. |
| **AUD-01.5** | `ENCERRADA` | Remanescente da integração documental AUD-01: branch `docs/aud-01-documentation-governance` reconciliada com a main pós-PR #83 (merge `15c87e77`, `be2c9d09`), validador documental classificado nas faixas fast/smoke (`04514797`) e integração na `main` pelo merge `4c009a64` (22/12/2026). Identificador atribuído pelo titular no pedido MS-CONTEXT-2001; não há registro anterior no repositório. | Ciclo encerrado; não há próximo passo. Não retomar por registro histórico. |
| **AUD-02** | `SUBSTITUIDA` | Recomendação da AUD-01 concretizada nas missões filhas: AUD-02.1 (inventário de engenharia de contexto, MS-CONTEXT-2001), AUD-02.2 (aprofundamento de memória/AI Memory/EGM, MS-MEMORY-2002) e AUD-02.3 (MCPs, skills, agentes e compatibilidade entre IDEs, MS-TOOLS-2003). | Registro preservado; as três missões filhas estão com auditoria concluída (23/12/2026). |
| **AUD-02.1 (MS-CONTEXT-2001)** | `AUDITORIA_CONCLUIDA` | Inventário e diagnóstico da engenharia de contexto (documentos, skills, MCP, memória, `.ai-memory.toml`, Elephant/EGM e IDEs da estação), executado em 23/12/2026. Relatório `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md`; branch `docs/aud-02-1-context-inventory`; worktree `.workspace/worktrees/aud021-context`; evidências sanitizadas em `.workspace/logs/aud021-context/`; commits `9ac96a10` e `3fc74da6`; CI verde no SHA `3fc74da6`. | Entrega documental na branch compartilhada com a AUD-02.2; revisão humana e eventual PR pendentes (criação de PR Draft bloqueada nesta estação por ausência de `gh`/credencial). |
| **AUD-02.2 (MS-MEMORY-2002)** | `AUDITORIA_CONCLUIDA` | Auditoria aprofundada de memória, AI Memory/PR #1, `.ai-memory.toml`, EGM e cenários A–E, executada em 23/12/2026. Relatório `docs/engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md`; branch `docs/aud-02-1-context-inventory`; worktree `.workspace/worktrees/aud021-context`; evidências sanitizadas em `.workspace/logs/aud022-memory/`. | Revisão humana; AUD-02.3 concluída na mesma branch. PR #1 preservada como histórica e não integrada. |
| **AUD-02.3 (MS-TOOLS-2003)** | `AUDITORIA_CONCLUIDA` | Auditoria de MCPs, skills, agentes, plugins, integrações, custo de contexto e compatibilidade entre IDEs, executada em 23/12/2026. Relatório `docs/engenharia-contexto/AUD-02-3-MCPS-SKILLS-E-AGENTES.md`; branch `docs/aud-02-1-context-inventory`; worktree `.workspace/worktrees/aud021-context`; evidências sanitizadas em `.workspace/logs/aud023-tools/`; commit da AUD-02.3 no topo da branch (autorreferência exata impossível; conferir no Git). | Revisão humana; PR Draft segue bloqueada por ausência de `gh`/credencial; nenhuma instalação/ativação de MCP, plugin, skill ou hook foi feita. AUD-02.4 apenas proposta (seção 23.3 do relatório), sem autorização. |
| **AUD-02.3R (MS-TOOLS-REVIEW-2004)** | `AUDITORIA_CONCLUIDA` | Revisão independente da AUD-02.3, correções documentais, integridade das skills e compatibilidade das IDEs, executada em 23/12/2026. Relatório `docs/engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md`; branch `docs/aud-02-1-context-inventory`; worktree `.workspace/worktrees/aud021-context`; evidências sanitizadas em `.workspace/logs/aud023r-review/`; commit no topo da branch (conferir no Git). | Revisão humana; PR Draft segue bloqueada por ausência de `gh`/credencial. Integridade do `skills-lock.json` confirmada (9/9) com o algoritmo oficial do gerador. Decisões D20–D26 no relatório. |
| **AUD-02.4A (MS-RESEARCH-2005)** | `AUDITORIA_CONCLUIDA` | Pesquisa tecnológica de engenharia de contexto, memória persistente, indexação de código, MCPs, skills, agentes e continuidade entre IDEs, executada em 23/12/2026. Relatório `docs/engenharia-contexto/AUD-02-4A-PESQUISA-TECNOLOGICA.md`; branch `docs/aud-02-1-context-inventory`; worktree `.workspace/worktrees/aud021-context`; evidências em `.workspace/logs/aud024a-research/`. | Revisão humana; recomendações preliminares (não autorização). AUD-02.4B (piloto Serena + FTS5) apenas proposta, não iniciada; decisões D27–D34 no relatório. PR Draft segue bloqueada. |
| **AUD-02.4B (MS-PILOT-2006)** | `AUDITORIA_CONCLUIDA` | Piloto controlado de recuperação de contexto, indexação documental SQLite FTS5, inteligência de código Serena e benchmarks comparativos, executado em 23/12/2026. Relatório `docs/engenharia-contexto/AUD-02-4B-PILOTO-E-BENCHMARKS.md`; branch `experiment/aud-02-4b-context-pilot`; worktree `.workspace/worktrees/aud024b-pilot`; evidências em `.workspace/logs/aud024b-pilot/` e `.workspace/benchmarks/aud024b-pilot/`. | Revisão humana; instalações confinadas preservadas para reprodução; AUD-02.4C apenas proposta; PR Draft bloqueada por ausência de cliente GitHub autenticado. |
| **AUD-02.4B-R1 (MS-PILOT-CI-2007)** | `AUDITORIA_CONCLUIDA` | Diagnóstico e correção da falha de CI do piloto, revisão independente e prova de portabilidade, executados em 23/12/2026. Relatório `docs/engenharia-contexto/AUD-02-4B-R1-CORRECAO-CI.md`; branch `experiment/aud-02-4b-context-pilot`; worktree `.workspace/worktrees/aud024b-pilot`; evidências em `.workspace/logs/aud024b-r1/`. | Revisão humana; CI acompanhado no SHA final; PR Draft bloqueada; AUD-02.4C apenas proposta. |
| **AUD-02.4C (MS-ARCH-CONTEXT-2008)** | `AUDITORIA_CONCLUIDA` | Consolida??o arquitetural da engenharia de contexto, revis?o D1?D41, otimiza??o FTS5, continuidade TIPO A, concorr?ncia S11/S12, regress?o S21?S40, estabilidade, portabilidade e tokens medidos, executados em 24/12/2026 **na branch experimental** `experiment/aud-02-4b-context-pilot` (worktree `.workspace/worktrees/aud024b-pilot`), sem integra??o na `main` `4c009a64`. Relat?rio central `docs/engenharia-contexto/AUD-02-4C-ARQUITETURA.md`, matriz `DECISOES-CONTEXTO.md` e ADR `docs/decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md` (`PROPOSTA_PARA_APROVACAO`); evid?ncias locais em `.workspace/benchmarks/aud024c-architecture/` e `.workspace/logs/aud024c-architecture/`. | Revis?o e aprova??o do titular sobre a ADR e D1?D41; PR Draft bloqueada por aus?ncia de cliente GitHub autenticado; integra??o controlada somente em miss?o pr?pria ap?s aprova??o. N?o iniciar AUD-03. |

## 4. Pendências e decisões registradas (AUD-01 / AUD-01.1)

| ID | Pendência | Estado / observação | Onde está o registro |
| --- | --- | --- | --- |
| P-01 | HTMLs não consolidados do MASTER 04 | 13 HTML no checkout principal + 11 no worktree `hf06f5`, preservados por backup; nenhuma edição nesta missão. | Seção 3 (MASTER 04) e `.workspace/archives/aud-01/20261222-0902/` |
| P-02 | Ausência de F2/G2 (e H) conforme auditoria anterior | Auditoria anterior não localizou vídeos F2/G2/H; apenas candidatas F/G e derivados antigos. | `MS-AUDIT-7429` e `docs/contexto/ESTADO-ATUAL.md` |
| P-03 | Defeitos audiovisuais conhecidos de F/G | `diagnostico_falhas.md` registra problemas (ex.: corrupção de caracteres/F35, revisão audiovisual); não corrigidos aqui. | `.workspace/logs/hf-master-04/diagnostico_falhas.md` |
| P-04 | Investigação HyperFrames futura | Não iniciada; decisão e escopo dependem do titular. | `docs/contexto/PROXIMOS-PASSOS.md` |
| P-05 | Auditoria de worktrees | Registro da AUD-01: 17 worktrees pré-existentes + `aud01-docs`; checkout principal e `hf06f5` sujos; `pycache` não rastreado em `hf03`/`hf06e`/`hf06e2`. Contagem atualizada pela AUD-02.1: 20 registros na estação em 23/12/2026 (incluindo `aud012-ci` e `aud021-context`). Nenhuma removida. | `MS-AUDIT-7429`, `docs/contexto/HANDOFF.md` e relatório da AUD-02.1 |
| P-06 | Auditoria de engenharia de contexto | Inventário executado na AUD-02.1, aprofundamento de memória/AI Memory/EGM na AUD-02.2 e MCPs/skills/agentes/compatibilidade na AUD-02.3 (23/12/2026): relatórios `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md`, `AUD-02-2-MEMORIA-E-EGM.md` e `AUD-02-3-MCPS-SKILLS-E-AGENTES.md`. Memória, skills, MCP, `.ai-memory.toml` e EGM **não** foram alterados; PR #1 não foi mesclada. Achados `CTX-TOOLS-001+` e decisões D12–D19 registram pendências de correção/decisão do titular; a revisão AUD-02.3R (23/12/2026) reconferiu os achados e a pesquisa AUD-02.4A (23/12/2026) comparou soluções tecnológicas e propôs piloto controlado (AUD-02.4B), sem instalar nada. | Relatórios da AUD-02.1/AUD-02.2/AUD-02.3/AUD-02.3R/AUD-02.4A |
| P-07 | Conflito de instruções em templates e índices de campanha | **Resolvida na AUD-01.1 (22/12/2026):** os 4 arquivos de `templates/*/{AGENTS,CLAUDE}.md` foram alinhados ao VIDEO CLEAN (MKT-VIDEO-002), com `CLAUDE.md` convertido em ponteiro para o `AGENTS.md` da pasta; os 5 `tenants/*/campaigns/README.md` foram completados conforme os JSONs existentes. Restam classes `DUPLICADO`/`CONFLITANTE` em zero documentos. | `MAPA-DOCUMENTAL.md` §19 e Apêndice A |
| P-08 | Relatório próprio da HF-FIRST-06F | Não existe arquivo dedicado em `docs/hyperframes-criativo/`; estado de F/G e do preset está em `ESTADO-ATUAL.md` e no histórico da PR #80. | `MAPA-DOCUMENTAL.md` §19.3 e Apêndice A |
| P-09 | Documentos históricos/planejamento a consolidar | `docs/hyperframes-criativo/README.md` e `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` seguem `DESATUALIZADO` com aviso; `R42-*` (5), `TEMPORAL-02`, `BACKLOG.md` e `checklist-decisoes-titular.md` seguem `PENDENTE_DE_REVISAO` com nota de verificação. A aderência funcional completa e a decisão editorial continuam pendentes do titular. | `MAPA-DOCUMENTAL.md` §19 e Apêndice A |
| P-10 | Decisões comerciais e editoriais do titular | Checklist D1–D3 (identidade visual externa, analytics oficial, checklist final) e aprovação de campanhas/candidatas permanecem decisões humanas abertas; nenhuma foi tomada ou alterada pela auditoria. | `docs/checklist-decisoes-titular.md`, `docs/contexto/PROXIMOS-PASSOS.md` |
| PEND-AV-01 | Revisar a descrição do parâmetro `--skip-check` | O texto de ajuda menciona apenas “verificação do HyperFrames/rede”; deve explicar que a flag pula a bateria completa de check nativo (lint, runtime, layout, movimento, contraste WCAG, craft, áudio e HDR). Registrado na AUD-01.3; nenhuma mudança de código nesta missão, pois o controle é opt-in e não ignora controle obrigatório do produto. | `docs/planejamento/R42-PROPOSTA-GOVERNANCA-PRESETS.md` §7; `.workspace/logs/aud013/` |
| PEND-AV-02 | Registrar a utilização efetiva de `--skip-check` | Nas próximas tentativas de renderização, registrar se `--skip-check` foi usado e por quê; hoje os logs e o manifesto de entrega não embutem o argv. | Próximos renders; `.workspace/logs/hf-master-03a/` |
| PEND-AV-03 | Reconciliar afirmações históricas de conformidade WCAG | O relatório anterior de F/G afirmou “WCAG AA verificado no check”, mas aquelas execuções usaram `--skip-check`; adicionar nota de retifica/contextualização sem apagar os relatórios originais. | `docs/hyperframes-criativo/`; `.workspace/logs/hf-master-03a/` |
| PEND-AV-04 | Validação audiovisual independente do check nativo | Implementar futuramente validação audiovisual independente do `hyperframes check`; relacionada a P-03 (defeitos de F/G) e P-04 (investigação HyperFrames), mas é tarefa distinta. | Futura missão autorizada |
| PEND-GIT-01 | Avaliar checks obrigatórios na `main` | A proteção clássica da `main` tem `required_status_checks=null` e `required_pull_request_reviews=null`; avaliar configuração mínima de checks obrigatórios. Auditoria somente leitura registrada na AUD-01.3; nenhuma alteração de proteção nesta missão. | `.workspace/logs/aud013/github-protection-audit.json` |
| PEND-GIT-02 | Auditar worktrees, registros históricos e dependências dos hashes antigos | **Estende P-05** (auditoria de worktrees) com a verificação de dependências dos hashes antigos; o órfão `c7c020a0` segue retido como `blocked-orphan-retain` até decisão do titular. Mesma frente de P-05, sem tarefa paralela. | P-05; `.workspace/logs/aud013/` |
| PEND-CONTEXT-01 | Auditar mecanismos de memória, Elephant, MCPs, skills e contexto progressivo entre IDEs | **Equivalente a P-06**: mesma tarefa, sem duplicação; inventário na AUD-02.1, memória/AI Memory/EGM na AUD-02.2 e MCPs/skills/agentes/compatibilidade na AUD-02.3 (auditorias concluídas em 23/12/2026). Memória/skills/MCP/`.ai-memory.toml`/EGM não foram alterados nesta frente documental; achados e decisões seguem no relatório da AUD-02.3. A pesquisa AUD-02.4A (23/12/2026) comparou as soluções tecnológicas e propôs piloto controlado (AUD-02.4B), sem instalação. | P-06; relatórios da AUD-02.1/AUD-02.2/AUD-02.3/AUD-02.3R/AUD-02.4A |

## 5. Estado operacional local × resumo durável

- **Local (não versionado, por estação):** `.workspace/logs/<missao>/` (logs, JSONs, estados
  operacionais como `execution-state.json`), `.workspace/tmp/<missao>/` (scripts e
  temporários), `.workspace/archives/<missao>/<runId>/` (backup com manifesto e hashes),
  `.workspace/worktrees/<nome>/` (áreas isoladas). Não sincronizam por Git.
- **Durável (versionado):** este registro, `ESTADO-ATUAL.md`, os itens vigentes de
  `PROXIMOS-PASSOS.md`, o handoff em `HANDOFF.md`, os relatórios próprios de missão e a
  classificação em `MAPA-DOCUMENTAL.md`. O histórico das rodadas anteriores vive nos
  arquivos `*-HISTORICO.md` e não é estado vigente.
- Quando um estado local for necessário em outra estação, preservar evidência/manifesto em
  diretório versionado ou transferir explicitamente; nunca depender da cópia manual de
  `.workspace/`.

## 6. Como atualizar

1. Confirmar o pedido atual e os critérios de conclusão.
2. Alterar somente a linha da missão afetada e, quando houver, o estado operacional local.
3. Registrar data, SHA, evidência e o que **não** foi executado.
4. Se a missão for encerrada, atualizar também `ESTADO-ATUAL.md`, `HANDOFF.md` e
   `PROXIMOS-PASSOS.md`, rodar `python tools/validate_docs.py`,
   `python tools/tests/test_validate_docs.py` e `git diff --check`.
5. Nunca apagar o registro de missão encerrada; usar `SUBSTITUIDA` ou nota datada quando
   houver superação.

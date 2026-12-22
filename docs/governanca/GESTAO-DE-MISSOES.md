# Gestão de missões

**Base:** `main` @ `4524f98a7430e2751dd91ff09292fe00d9cebdee` (22/12/2026, merge da PR #83 —
contratos/integridade de presets), que inclui o merge da PR #80 em
`fd9d228d341e0dafa9dfc53b024253245594cdee`; com a entrega documental na branch
`docs/aud-01-documentation-governance` (**PR #82**, ainda Draft e não mesclada).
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

## 3. Registro vigente das missões (22/12/2026)

| Missão | Estado | Base / evidência | Próximo passo e limites |
| --- | --- | --- | --- |
| **MASTER 03A** | `ENCERRADA` | Rodada de 21/12/2026; estado operacional local em `.workspace/logs/hf-master-03a/` (inclui `execution-state.json` e `creative-comparison.json`). Candidatas F/G e preset V2 Compact registrados no histórico. | Registro histórico. **Não** retomar por `execution-state.json`; orçamento 3/5 pertencia a esse estado. |
| **MASTER 03A.1** | `ENCERRADA` | Registro histórico da rodada, sem artefato versionado próprio; evidências operacionais locais em `.workspace/logs/hf-master-03a/` quando presentes. | Registro histórico. Não há comando de retomada. |
| **MASTER 04** | `PARCIAL_LOCAL` | Implementação parcial local: 13 HTML modificados no checkout principal (V2 e V2 Compact, incluindo dois `index.html`) e 11 HTML modificados no worktree `hf06f5`; 17 scripts e evidências em `.workspace/tmp/hf-master-04/`; diagnóstico em `.workspace/logs/hf-master-04/diagnostico_falhas.md`; backup AUD-01. Sem branch, commit, PR, render novo ou relatório próprio. | Não consolidado. Qualquer continuação exige autorização explícita; preservar HTMLs e backup antes. |
| **MASTER 04-R** | `VERIFICACAO_PARCIAL` | Três scripts em `.workspace/tmp/hf-master-04r/` (`verificar_videos.py`, `verificar_videos_final.py`, `calcular_hashes.py`); auditoria anterior não encontrou vídeos F2/G2/H. | Verificação parcial, não homologação. Ausência de F2/G2 registrada como pendência. |
| **MASTER 04-R1** | `AUDITORIA_CONCLUIDA` | `MS-AUDIT-7429` em `.workspace/logs/hf-master-04r1/MS-AUDIT-7429.json`: 17 worktrees, checkout principal e `hf06f5` sujos, última auditoria somente leitura. | Registro concluído; pendências locais passaram para AUD-01/AUD-02. |
| **AUD-01 (MS-DOC-1001)** | `AUDITORIA_CONCLUIDA` | Consolidação documental na branch `docs/aud-01-documentation-governance`, worktree `.workspace/worktrees/aud01-docs`, **PR #82 (Draft)** aberta e não mesclada: hub `docs/README.md`, protocolo de continuidade, registro de missões, inventário classificado e validador `tools/validate_docs.py`. | Auditoria concluída; integração depende de revisão e decisão do titular. Não altera checkout principal nem inicia AUD-02. |
| **AUD-01.1 (MS-DOC-1002)** | `AUDITORIA_CONCLUIDA` | Refinamento na mesma branch/PR #82 Draft: histórico extraído para documentos versionados próprios, validador desacoplado de PR/SHA/missão fixos com testes sintéticos, 9 dos 19 documentos problemáticos corrigidos (2 `DUPLICADO` + 7 `CONFLITANTE`) e notas de verificação nos 10 restantes. | Entrega documental concluída na branch; PR #82 segue Draft até decisão humana. |
| **AUD-01.2 (MS-CI-1003)** | `AUDITORIA_CONCLUIDA` | Reconciliação dos contratos de catálogo, integridade e allowlist de presets com o inventário real da `main` pós-PR #80; fixação de EOL de V2/Compact no `.gitattributes`. Integrada na `main` via PR #83 (merge `4524f98a`). | Registro técnico concluído; a consolidação documental depende da PR #82. Não inicia AUD-02. |
| **AUD-01.3 (MS-INTEGRITY-1004)** | `AUDITORIA_CONCLUIDA` | Reconciliação legítima do V2 Compact (`d4bf9ad9`), auditoria de `--skip-check`, proposta de governança R42 e ampliação dos testes de integridade. Integrada na `main` via PR #83 (merge `4524f98a`). | Registro técnico concluído; o órfão `c7c020a0` segue retido como pendência de decisão do titular. Não inicia AUD-02. |
| **AUD-01.4 (MS-MERGE-1005)** | `EM_EXECUCAO` | Integração controlada das PRs #83 e #82 e consolidação documental da `main`. PR #83 integrada (merge `4524f98a`); branch da PR #82 atualizada com a main e em reconciliação documental. | Em fase de integração; a PR #82 segue Draft até decisão humana. Não inicia AUD-02. |
| **AUD-02** | `RECOMENDADA` | Próxima auditoria sugerida pela AUD-01; sem escopo fechado, sem branch e sem autorização. | Aguarda pedido explícito do titular. Escopo sugerido: engenharia de contexto (memória, skills, MCP, `.ai-memory.toml`), auditoria de worktrees e pendências documentais registradas. |

## 4. Pendências e decisões registradas (AUD-01 / AUD-01.1)

| ID | Pendência | Estado / observação | Onde está o registro |
| --- | --- | --- | --- |
| P-01 | HTMLs não consolidados do MASTER 04 | 13 HTML no checkout principal + 11 no worktree `hf06f5`, preservados por backup; nenhuma edição nesta missão. | Seção 3 (MASTER 04) e `.workspace/archives/aud-01/20261222-0902/` |
| P-02 | Ausência de F2/G2 (e H) conforme auditoria anterior | Auditoria anterior não localizou vídeos F2/G2/H; apenas candidatas F/G e derivados antigos. | `MS-AUDIT-7429` e `docs/contexto/ESTADO-ATUAL.md` |
| P-03 | Defeitos audiovisuais conhecidos de F/G | `diagnostico_falhas.md` registra problemas (ex.: corrupção de caracteres/F35, revisão audiovisual); não corrigidos aqui. | `.workspace/logs/hf-master-04/diagnostico_falhas.md` |
| P-04 | Investigação HyperFrames futura | Não iniciada; decisão e escopo dependem do titular. | `docs/contexto/PROXIMOS-PASSOS.md` |
| P-05 | Auditoria de worktrees | 17 worktrees pré-existentes + `aud01-docs`; checkout principal e `hf06f5` sujos; `pycache` não rastreado em `hf03`/`hf06e`/`hf06e2` conforme auditoria anterior. Nenhuma removida. | `MS-AUDIT-7429` e `docs/contexto/HANDOFF.md` |
| P-06 | Auditoria de engenharia de contexto | Memória, skills, MCP e `.ai-memory.toml` **não** foram alterados na AUD-01/AUD-01.1; candidata a AUD-02. | Candidata a AUD-02 |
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
| PEND-CONTEXT-01 | Auditar mecanismos de memória, Elephant, MCPs, skills e contexto progressivo entre IDEs | **Equivalente a P-06**: mesma tarefa, sem duplicação; candidata a AUD-02. Não alterar memória/skills/MCP/`.ai-memory.toml` nesta frente documental. | P-06 |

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

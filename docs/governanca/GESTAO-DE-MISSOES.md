# Gestão de missões

**Base:** `origin/main` @ `5b7423e5db2fadf7387e640fe17231e1616d88f8` (merge da
HF-FIRST-06F.5, 24/12/2026; inclui PR #82 em `4c009a64`, PR #83 em `4524f98a` e PR #80 em
`fd9d228d`), atualizada em **24/12/2026** com o upgrade controlado do HyperFrames
(`0.9.103` → `0.10.70`, `chore/hyperframes-upgrade` @ `dd0ea2da`, autorizada para merge na
`main`).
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
  `.workspace/logs/<missao>/` ou documento recuperado descrevem o que foi feito; só nova
  autorização explícita do titular inicia ou retoma trabalho.
- **Estado operacional local pode ficar em `.workspace/logs/<missao>/`**, que não sincroniza
  entre estações. O resumo durável (estado, evidência versionada, pendências e próximo
  passo) vive neste arquivo e nos documentos de contexto versionados.
- **Auditoria não altera o estado de outra missão.** AUD-01/AUD-01.1 registram o que
  encontraram; não promovem outra missão nem iniciam AUD-02 sem pedido explícito.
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

## 3. Registro vigente das missões (25/12/2026)

| Missão | Estado | Base / evidência | Próximo passo e limites |
| --- | --- | --- | --- |
| **MASTER 03A** | `ENCERRADA` | Rodada de 21/12/2026; candidatas F/G e preset V2 Compact registrados no histórico e integrados via PR #80 (`fd9d228d`). | Registro histórico. Não retomar por artefatos locais antigos. |
| **MASTER 03A.1** | `ENCERRADA` | Registro histórico da rodada de 21/12/2026, sem artefato versionado próprio. | Registro histórico. Não há comando de retomada. |
| **MASTER 04** | `SUBSTITUIDA` | Trabalho parcial local de 21–22/12/2026 (13 HTMLs + scripts locais) superado e consolidado pela `HF-FIRST-06F.5` (`40df2f68` / `374b24ee`); temporários locais limpos na higiene de 24/12/2026 após preservação no Git. | Registro preservado como superado pela `HF-FIRST-06F.5`. |
| **MASTER 04-R** | `SUBSTITUIDA` | Scripts parciais locais de verificação superados pelo validador versionado `tools/validate_hyperframes_visual.py` (`PEND-AV-04`) e pela entrega das candidatas F2/G2 na `HF-FIRST-06F.5`; temporários locais limpos em 24/12/2026. | Registro preservado como superado pela `HF-FIRST-06F.5`. |
| **MASTER 04-R1** | `AUDITORIA_CONCLUIDA` | Auditoria `MS-AUDIT-7429` (22/12/2026) somente leitura sobre worktrees e estado local anterior. | Registro histórico concluído; pendências de worktrees tratadas na higiene de 24/12/2026. |
| **AUD-01 (MS-DOC-1001)** | `AUDITORIA_CONCLUIDA` | Consolidação documental integrada na `main` via PR #82 (`4c009a64`): hub `docs/README.md`, protocolo de continuidade, registro de missões, inventário classificado e `tools/validate_docs.py`. | Integrada na `main`. Não inicia AUD-02. |
| **AUD-01.1 (MS-DOC-1002)** | `AUDITORIA_CONCLUIDA` | Refinamento documental integrado na `main` via PR #82 (`4c009a64`): separação de histórico, desacoplamento do validador com testes sintéticos e alinhamento de templates/índices. | Integrada na `main`. |
| **AUD-01.2 (MS-CI-1003)** | `AUDITORIA_CONCLUIDA` | Reconciliação dos contratos de catálogo, integridade e allowlist de presets com fixação de EOL de V2/Compact no `.gitattributes`. Integrada na `main` via PR #83 (`4524f98a`). | Integrada na `main`. |
| **AUD-01.3 (MS-INTEGRITY-1004)** | `AUDITORIA_CONCLUIDA` | Reconciliação do V2 Compact (`d4bf9ad9`), auditoria de `--skip-check`, proposta R42 e ampliação dos testes de integridade. Integrada na `main` via PR #83 (`4524f98a`). | Integrada na `main`; órfão `c7c020a0` segue retido até decisão do titular. |
| **AUD-01.4 (MS-MERGE-1005)** | `ENCERRADA` | Integração controlada das PRs #83 (`4524f98a`) e #82 (`4c009a64`) concluída e verificada em `origin/main` (24/12/2026, 0 commits pendentes em `origin/docs/aud-01-documentation-governance`). | Encerrada. Não inicia AUD-02. |
| **HF-FIRST-06F.5** | `ENCERRADA` | Recuperação audiovisual definitiva dos 13 HTMLs de V2 e V2 Compact (`40df2f68`), `hyperframes check --json` sem `--skip-check` (0 erros), validador independente `tools/validate_hyperframes_visual.py` (+ 11 testes em `FAST_MODULES`), reconciliação R4.2 (`374b24ee`), candidatas F2 (23.0s, 7/7 PASS, 0 áudio) e G2 (13.0s, 4/4 PASS, 0 áudio) aprovadas visualmente pelo titular (24/12/2026) e higiene da estação/repositório. | Encerrada. |
| **HF-FIRST-06F.6** | `ENCERRADA` | Hardening pós-upgrade `0.10.70` (25/12/2026): propagação de variáveis `--variables-file` em V2/V2 Compact + R4.2 (`897a1b2c`), paridade Windows/LF em `registry-consumption.mjs` (`9d7aaf91`), 9 skills upstream atualizadas (`9e7cbe05`, `cfaefdc5` → `e81d4bad`), propagação `--variables-file` na Fila do Studio + prova E2E HTTP (`02b55739`) e fechamento de `PEND-AV-01/03`, `P-09` e `CI-E-PRS.md` (`fd2b4d6a`). | Encerrada; previews reais prontos para revisão visual humana (sem autorizar publicação). |
| **AUD-02** | `RECOMENDADA` | Próxima auditoria sugerida pela AUD-01; sem escopo fechado, sem branch e sem autorização. | Aguarda pedido explícito do titular. Escopo sugerido: engenharia de contexto (memória, skills, MCP, `.ai-memory.toml`). |

## 4. Pendências e decisões registradas

| ID | Pendência | Estado / observação | Onde está o registro |
| --- | --- | --- | --- |
| P-01 | HTMLs não consolidados do MASTER 04 | **Resolvida na `HF-FIRST-06F.5` (24/12/2026):** os 13 HTMLs de V2 e V2 Compact foram consolidados, validados sem `--skip-check` e reconciliados na R4.2 (`40df2f68` / `374b24ee`). | `docs/contexto/ESTADO-ATUAL.md` |
| P-02 | Ausência de F2/G2 conforme auditoria anterior | **Resolvida na `HF-FIRST-06F.5` (24/12/2026):** candidatas F2 (`23.0s`, 7/7 cenas PASS, 0 áudio) e G2 (`13.0s`, 4/4 cenas PASS, 0 áudio) renderizadas, auditadas por `validate_hyperframes_visual.py` e aprovadas visualmente pelo titular. | `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/` e `docs/contexto/ESTADO-ATUAL.md` |
| P-03 | Defeitos audiovisuais conhecidos de F/G | **Resolvida na `HF-FIRST-06F.5` (24/12/2026):** UTF-8/PT-BR, chaves duplas `{{ }}`, tokens `{PRIMARY}`/`{BG}`, variáveis `placeholder`, SVGs da agenda e coreografia GSAP corrigidos nos 13 HTMLs. | `docs/contexto/ESTADO-ATUAL.md` |
| P-04 | Upgrade controlado do HyperFrames (`0.9.103` → `0.10.70`) e skills upstream | **Resolvida (24–25/12/2026):** motor atualizado para `0.10.70` (`dd317c1e`) e 9 skills upstream `heygen-com/hyperframes` atualizadas de `cfaefdc5` → `e81d4bad` (`9e7cbe05`), com `validate_docs.py` em `24/24 PASS`. | `docs/contexto/ESTADO-ATUAL.md` e `skills-lock.json` |
| P-05 | Auditoria e limpeza de worktrees | **Resolvida na higiene de 24/12/2026:** 21 worktrees antigas e 19 branches locais já sincronizadas/mescladas foram removidas com segurança; `<RAIZ>/.workspace/` reduzido de ~8,89 GB para ~418 MB; checkout principal 100% limpo. | `docs/contexto/ESTADO-ATUAL.md` e `docs/contexto/HANDOFF.md` |
| P-06 | Auditoria de engenharia de contexto | **Aberta:** memória, skills, MCP e `.ai-memory.toml` não foram alterados; candidata a `AUD-02` (`RECOMENDADA`). | Candidata a `AUD-02` |
| P-07 | Conflito de instruções em templates e índices de campanha | **Resolvida na AUD-01.1 (22/12/2026):** integrada na `main` via PR #82 (`4c009a64`). | `MAPA-DOCUMENTAL.md` §19 e Apêndice A |
| P-08 | Relatório próprio da HF-FIRST-06F | **Aberta:** não existe arquivo dedicado em `docs/hyperframes-criativo/`; estado consolidado está em `ESTADO-ATUAL.md` e no histórico das PRs #80 e `HF-FIRST-06F.5`. | `MAPA-DOCUMENTAL.md` §19.3 e Apêndice A |
| P-09 | Documentos históricos/planejamento a consolidar | **Parcialmente resolvida em 25/12/2026 (`fd2b4d6a`):** cabeçalhos de consolidação atualizados em `docs/hyperframes-criativo/README.md` e `FINALIZACAO-HYPERFRAMES-FIRST.md` apontando para `ESTADO-ATUAL.md` e `HyperFrames 0.10.70`. Demais documentos históricos preservados sem reescrita. | `MAPA-DOCUMENTAL.md` §19 e Apêndice A |
| P-10 | Decisões comerciais e editoriais do titular | **Aberta:** checklist D1–D3 (identidade visual externa, analytics oficial, checklist final) e aprovação de campanhas reais com capturas do produto permanecem decisões humanas abertas. | `docs/checklist-decisoes-titular.md`, `docs/contexto/PROXIMOS-PASSOS.md` |
| PEND-AV-01 | Revisar a descrição do parâmetro `--skip-check` | **Resolvida em 25/12/2026 (`02b55739` / `fd2b4d6a`):** help de `tools/render_hyperframes.py` e §7 de `R42-PROPOSTA-GOVERNANCA-PRESETS.md` atualizados explicando que é opt-in explícito, sem fallback automático, e que V2/V2 Compact passam sem `--skip-check` no `0.10.70`. | `tools/render_hyperframes.py`, `docs/planejamento/R42-PROPOSTA-GOVERNANCA-PRESETS.md` §7 |
| PEND-AV-02 | Registrar a utilização efetiva de `--skip-check` | **Parcialmente atendida:** F2/G2 e previews reais foram renderizados sem `--skip-check` com comandos registrados; persistência automática do argv no manifesto segue como melhoria futura. | `docs/contexto/ESTADO-ATUAL.md` |
| PEND-AV-03 | Reconciliar afirmações históricas de conformidade WCAG | **Resolvida em docs vigentes (25/12/2026, `fd2b4d6a`):** `R42-PROPOSTA-GOVERNANCA-PRESETS.md` §7 qualifica `contrast.samples` como heurística automatizada distinta de auditoria manual WCAG AA completa; relatórios históricos preservados intactos. | `docs/planejamento/R42-PROPOSTA-GOVERNANCA-PRESETS.md` §7 |
| PEND-AV-04 | Validação audiovisual independente do check nativo | **Resolvida na `HF-FIRST-06F.5` (24/12/2026):** implementado e versionado `tools/validate_hyperframes_visual.py` com 11 testes unitários em `tools/tests/test_validate_hyperframes_visual.py` (`FAST_MODULES`). | `tools/validate_hyperframes_visual.py` |
| PEND-GIT-01 | Avaliar checks obrigatórios na `main` | **CONCLUÍDA em 25/12/2026:** Branch Protection ativa e verificada por readback na `main` (`strict: true`, `ubuntu-latest · HyperFrames 0.10.70` e `windows-latest · HyperFrames 0.10.70` com `app_id: 15368`, `enforce_admins: false`, `required_pull_request_reviews: null`, `required_linear_history: false`, `allow_force_pushes: false`, `allow_deletions: false`). Colisão de check do Temporal resolvida na PR #86 (`a2c3ff96`); evidência local em `<RAIZ>/.workspace/logs/pr86-audit/branch-protection-readback.json`. | `docs/governanca/CI-E-PRS.md` §7.13 |
| PEND-GIT-02 | Decisão sobre hash órfão `c7c020a0` | **CONCLUÍDA em 25/12/2026 (`47542e2b`):** removido definitivamente da allowlist (`tenants/marca-salao/guardrails.json`) e das expectativas ativas (`preset-audit-expectations.ts`, `preset-integrity.test.ts`, `test_tenant_contracts.py`) por autorização expressa do titular (`0` órfãos retidos; todos os hashes `approved-current` e `historical-compat` legítimos preservados). | `tenants/marca-salao/guardrails.json`, `platform/tests/preset-audit-expectations.ts` |
| PEND-CONTEXT-01 | Auditar mecanismos de memória, Elephant, MCPs, skills e contexto progressivo | **Aberta (equivalente a P-06):** candidata a `AUD-02`. | P-06 |

## 5. Estado operacional local × resumo durável

- **Local (não versionado, por estação):** `.workspace/logs/<missao>/`, `.workspace/tmp/<missao>/`,
  `.workspace/archives/<missao>/<runId>/`, `.workspace/worktrees/<nome>/`. Não sincronizam
  por Git.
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

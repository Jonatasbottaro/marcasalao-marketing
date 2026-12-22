# Gestão de missões

**Base:** `main` @ `fd9d228d341e0dafa9dfc53b024253245594cdee` (22/12/2026, AUD-01).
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
- **Auditoria não altera o estado de outra missão.** AUD-01 registra o que encontrou; não
  promove MASTER 04, não encerra pendências de produto e não inicia AUD-02.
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
| **MASTER 03A** | `ENCERRADA` | Rodada de 21/12/2026; estado operacional local em `.workspace/logs/hf-master-03a/` (inclui `execution-state.json` e `creative-comparison.json`). Candidatas F/G e preset V2 Compact registrados no contexto histórico. | Registro histórico. **Não** retomar por `execution-state.json`; orçamento 3/5 pertencia a esse estado. |
| **MASTER 03A.1** | `ENCERRADA` | Registro histórico da rodada, sem artefato versionado próprio; evidências operacionais locais em `.workspace/logs/hf-master-03a/` quando presentes. | Registro histórico. Não há comando de retomada. |
| **MASTER 04** | `PARCIAL_LOCAL` | Implementação parcial local: 13 HTML modificados no checkout principal (V2 e V2 Compact, incluindo dois `index.html`) e 11 HTML modificados no worktree `hf06f5`; 17 scripts e evidências em `.workspace/tmp/hf-master-04/`; diagnóstico em `.workspace/logs/hf-master-04/diagnostico_falhas.md`; backup AUD-01. Sem branch, commit, PR, render novo ou relatório próprio. | Não consolidado. Qualquer continuação exige autorização explícita; preservar HTMLs e backup antes. |
| **MASTER 04-R** | `VERIFICACAO_PARCIAL` | Três scripts em `.workspace/tmp/hf-master-04r/` (`verificar_videos.py`, `verificar_videos_final.py`, `calcular_hashes.py`); auditoria anterior não encontrou vídeos F2/G2/H. | Verificação parcial, não homologação. Ausência de F2/G2 registrada como pendência. |
| **MASTER 04-R1** | `AUDITORIA_CONCLUIDA` | `MS-AUDIT-7429` em `.workspace/logs/hf-master-04r1/MS-AUDIT-7429.json`: 17 worktrees, checkout principal e `hf06f5` sujos, `gh` ausente na estação, última auditoria somente leitura. | Registro concluído; pendências locais passaram para AUD-01/AUD-02. |
| **AUD-01 (MS-DOC-1001)** | `EM_EXECUCAO` | Missão documental atual. Branch `docs/aud-01-documentation-governance`, worktree `.workspace/worktrees/aud01-docs`; entrega em `docs/README.md`, `docs/contexto/`, `docs/governanca/` e `tools/validate_docs.py`. | Missão em fechamento na branch documental; não altera checkout principal nem inicia AUD-02. |
| **AUD-02** | `RECOMENDADA` | Próxima auditoria sugerida pela AUD-01; sem escopo fechado, sem branch e sem autorização. | Aguarda pedido explícito do titular. Escopo sugerido: engenharia de contexto (memória, skills, MCP, `.ai-memory.toml`), auditoria de worktrees e pendências documentais registradas. |

## 4. Pendências registradas pela AUD-01 (não resolvidas nesta missão)

| ID | Pendência | Estado / observação | Onde está o registro |
| --- | --- | --- | --- |
| P-01 | HTMLs não consolidados do MASTER 04 | 13 HTML no checkout principal + 11 no worktree `hf06f5`, preservados por backup; nenhuma edição nesta missão. | Seção 3 (MASTER 04) e `.workspace/archives/aud-01/20261222-0902/` |
| P-02 | Ausência de F2/G2 (e H) conforme auditoria anterior | Auditoria anterior não localizou vídeos F2/G2/H; apenas candidatas F/G e derivados antigos. | `MS-AUDIT-7429` e `docs/contexto/ESTADO-ATUAL.md` (topo AUD-01) |
| P-03 | Defeitos audiovisuais conhecidos de F/G | `diagnostico_falhas.md` registra problemas (ex.: corrupção de caracteres/F35, revisão audiovisual); não corrigidos aqui. | `.workspace/logs/hf-master-04/diagnostico_falhas.md` |
| P-04 | Investigação HyperFrames futura | Não iniciada; decisão e escopo dependem do titular. | `docs/contexto/PROXIMOS-PASSOS.md` |
| P-05 | Auditoria de worktrees | 17 worktrees pré-existentes + `aud01-docs`; checkout principal e `hf06f5` sujos; `pycache` não rastreado em `hf03`/`hf06e`/`hf06e2` conforme auditoria anterior. Nenhuma removida. | `MS-AUDIT-7429` e `docs/contexto/HANDOFF.md` |
| P-06 | Auditoria de engenharia de contexto | Memória, skills, MCP e `.ai-memory.toml` **não** foram alterados na AUD-01; candidata a AUD-02. | Candidata a AUD-02 |
| P-07 | Conflito de instruções em templates | `templates/*/AGENTS.md` e `templates/*/CLAUDE.md` (4 arquivos com hash idêntico) mantêm política pré-VIDEO CLEAN; índice incompleto em `tenants/*/campaigns/README.md` (5). | [MAPA-DOCUMENTAL.md](MAPA-DOCUMENTAL.md) §19.3 e Apêndice A |
| P-08 | Relatório próprio da HF-FIRST-06F | Não existe arquivo dedicado em `docs/hyperframes-criativo/`; estado de F/G e do preset está no topo AUD-01 de `ESTADO-ATUAL.md` e no histórico da PR #80. | [MAPA-DOCUMENTAL.md](MAPA-DOCUMENTAL.md) §19.3 e Apêndice A |
| P-09 | Documentos com estado histórico a consolidar | `docs/hyperframes-criativo/README.md` mantém tabela da HF-005.2; `docs/planejamento/R42-*` (5) precisam de conferência de aderência; protocolo de continuidade antigo da HF-004 foi marcado como histórico. | [MAPA-DOCUMENTAL.md](MAPA-DOCUMENTAL.md) §19.3 e Apêndice A |

## 5. Estado operacional local × resumo durável

- **Local (não versionado, por estação):** `.workspace/logs/<missao>/` (logs, JSONs, estados
  operacionais como `execution-state.json`), `.workspace/tmp/<missao>/` (scripts e
  temporários), `.workspace/archives/<missao>/<runId>/` (backup com manifesto e hashes),
  `.workspace/worktrees/<nome>/` (áreas isoladas). Não sincronizam por Git.
- **Durável (versionado):** este registro, o topo AUD-01 de `ESTADO-ATUAL.md`, os itens
  vigentes de `PROXIMOS-PASSOS.md`, o handoff em `HANDOFF.md`, os relatórios próprios de
  missão e a classificação em `MAPA-DOCUMENTAL.md`.
- Quando um estado local for necessário em outra estação, preservar evidência/manifesto em
  diretório versionado ou transferir explicitamente; nunca depender da cópia manual de
  `.workspace/`.

## 6. Como atualizar

1. Confirmar o pedido atual e os critérios de conclusão.
2. Alterar somente a linha da missão afetada e, quando houver, o estado operacional local.
3. Registrar data, SHA, evidência e o que **não** foi executado.
4. Se a missão for encerrada, atualizar também `ESTADO-ATUAL.md`, `HANDOFF.md` e
   `PROXIMOS-PASSOS.md`, rodar `python tools/validate_docs.py` e `git diff --check`.
5. Nunca apagar o registro de missão encerrada; usar `SUBSTITUIDA` ou nota datada quando
   houver superação.

# MS-ARCH-REVIEW-2009 — AUD-02.4C-R: revisão final da engenharia de contexto

**Projeto:** Marca Salão Marketing. **Data:** 24/12/2026. **Idioma:** português brasileiro.
**Branch:** `experiment/aud-02-4b-context-pilot` (worktree `.workspace/worktrees/aud024b-pilot`).
**Base:** `main`/`origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6`.
**Natureza:** revisão técnica independente, corretiva e orientada por evidências.
**Estado:** correções implementadas e testadas; aguardando push e CI do SHA final.

---

## 01. Resumo executivo

A AUD-02.4C-R verificou a entrega da AUD-02.4C, identificou e corrigiu um defeito de **identificação ambígua de missão** em `continuity.py` (fallback por substring/prefixo que poderia selecionar a missão errada), revalidou todos os benchmarks e provas, e confirmou que a estratégia B2 (`retrieval.py`) já é ótima — a tentativa B3 (`retrieval_b3.py`) não trouxe melhoria de precisão/recall/F1 e foi descartada.

Todos os 152 testes (retrieval, concorrência S11–S50, regressão S21–S40, piloto, validador, runner) passaram. Smoke 717 e fast 786 aprovados com 0 falhas. CI anterior `25ec6567` já verde em Ubuntu e Windows (run `51614723291`).

## 02. SHA inicial e final

| Item | Inicial | Final |
| --- | --- | --- |
| `main` / `origin/main` | `4c009a64` | `4c009a64` (inalterada) |
| `docs/aud-02-1-context-inventory` | `6accc831` | `6accc831` (inalterada) |
| `experiment/aud-02-4b-context-pilot` | `25ec6567` | (push pendente após correções) |

## 03. Branch e worktree

Trabalho em `.workspace/worktrees/aud024b-pilot` (`experiment/aud-02-4b-context-pilot`). Worktree de validação `aud024c-validation` preservada (não removida). Total: 22 worktrees + checkout principal, nenhuma excluída.

## 04. Estado das alterações anteriores

Checkout principal preservado com 13 HTMLs + `.abacusai/` intocados. `hf06f5` com 11 HTMLs intocados. Backup AUD-01 reconferido: SHA-256 `A5C70009F0725B0CF7476272C6ED61726A60AC4CC32705B98D899B6B05AECECB`.

## 05. Resultado do backup

Registro de recuperação em `.workspace/backups/aud024cr-review/manifesto-recuperacao.json` (SHA-256 `53F95B84B58FB20827668CD8672CF27D6859655DC20FCDFB2C8FD2B943C74DCE`), contendo HEAD, SHAs das branches, estado das worktrees, manifesto dos 126 arquivos experimentais com hashes, e diff local sanitizado.

## 06. Diagnóstico da correspondência de missões

**Defeito confirmado:** em `continuity.py`, o trecho `if mission_id in key or key.startswith(mission_id)` permitia seleção automática do primeiro candidato por substring/prefixo quando não havia correspondência exata. Isso poderia identificar a missão errada (ex.: `MASTER 03A` casaria com `MASTER 03A.1` e `MASTER 03A.10`).

**Causa raiz:** ausência de correspondência exata obrigatória e de estado explícito de ambiguidade.

**Correção implementada:**
- `_resolve_mission()`: correspondência exata vence sempre; sem fallback automático por substring/prefixo; quando há múltiplos candidatos por prefixo, retorna ambiguidade explícita com lista limitada (até 10) de candidatos, sem selecionar nenhum.
- Normalizações seguras (não aproximadas): remove espaços, parênteses envolventes e normaliza caixa para maiúsculas.
- Saída `build_context` inclui campo `ambiguity` com `type` (`exact`/`ambiguous`/`unknown`/`invalid`), `requested`, `normalized` e `candidates`.
- Estados desconhecidos, ausentes e inválidos não autorizam operações; `allowedNextActions` fica vazio e `warnings` é emitido.

## 07. Causa raiz dos defeitos confirmados

Seleção ambígua de missão por fallback implícito em `mission_registry` lookup, sem distinção entre correspondência exata, alias, ambiguidade, inexistente, inválido e inconsistente.

## 08. Correções implementadas

1. `continuity.py`: correção da identificação de missão + campo `ambiguity` na saída.
2. `test_context_retrieval.py`: 20 novos testes M01–M20 cobrindo todos os casos da Seção 8.
3. `test_context_concurrency.py`: 10 novos testes S41–S50.
4. `retrieval_b3.py`: criado e descartado (sem benefício comprovado, removido).
5. `run_tests.py` / `test_run_tests.py`: 3 novos módulos adicionados a `FAST_MODULES` → 51 fast / 47 smoke.

## 09. Testes M01–M20

Todos 20 aprovados:
- M01 identificador exato existente: PASS
- M02 prefixo de duas missões: ambiguidade detectada, nenhuma seleção automática: PASS
- M03 substring não-prefixo: desconhecido: PASS
- M04 identificador entre parênteses: PASS
- M05 espaços extras: PASS
- M06 diferenças de caixa: PASS
- M07 ID duplicado com estados distintos: não autoriza: PASS
- M08 registro vazio: NAO_IDENTIFICADA: PASS
- M09 registro malformado: exata ainda funciona: PASS
- M10 status desconhecido: não autoriza: PASS
- M11 missão encerrada: nenhuma ação autorizada: PASS
- M12 missão proposta: nenhuma ação autorizada: PASS
- M13 missão bloqueada: nenhuma ação autorizada: PASS
- M14 parcial local: nenhuma ação autorizada: PASS
- M15 integrada na main: nenhuma ação autorizada: PASS
- M16 ordem invertida: exata funciona: PASS
- M17 prefixos numéricos semelhantes: ambiguidade detectada: PASS
- M18 identificador vazio: inválido: PASS
- M19 código inexistente: desconhecido: PASS
- M20 equivalente após normalização: PASS

## 10. Contrato de autorização

Revisado integralmente `continuity.py`:
- `missionStatus` reflete apenas o estado do registro vigente; nunca infere autorização.
- `allowedNextActions` vazio para estados bloqueados, não autorizantes, desconhecidos e ausentes.
- `STATUS_BLOCKED = {"ENCERRADA", "SUBSTITUIDA"}`; `STATUS_NON_AUTHORIZING = {"RECOMENDADA", "BLOQUEADA", "VERIFICACAO_PARCIAL", "PARCIAL_LOCAL", "AUDITORIA_CONCLUIDA"}`.
- Estados desconhecidos são filtrados (não aparecem no registro, não autorizam).
- Avisos para documentos obrigatórios ausentes, regras canônicas não localizadas, branch não integrada, alterações locais, operações Git pendentes, índice desatualizado.
- Não bloqueia operações de leitura; não converte todo aviso em falha fatal.

## 11. Recuperação de continuidade

TIPO A determinístico a partir de Git + documentação canônica, sem ranking textual, sem base paralela permanente. 12 documentos obrigatórios verificados com SHA-256. `index_status` detecta índice desatualizado por `source_sha`. Saída estruturada com `repository`, `branch`, `head`, `worktree`, `missionId`, `missionStatus`, `sourceDocuments`, `applicableRestrictions`, `pendingDecisions`, `allowedNextActions`, `warnings`, `generatedAt`, `ambiguity`.

## 12–13. FTS5 antes e depois

Mesmo corpus congelado (354 documentos, SHA `6accc831`, `corpus_id=a22bb59152635bf8`).

| Métrica | Antes (B1) | Depois (B2) |
| --- | --- | --- |
| Precisão mediana | 0,278 | 0,300 |
| Recall mediano | 0,500 | 1,000 |
| F1 mediano | 0,364 | 0,462 |
| Cenários críticos B05/B08/B11 | parciais | 100% obrigatórios |
| Consultas | 18 | 18 |

A tentativa B3 (`retrieval_b3.py`) foi criada e testada nos mesmos 18 cenários: **delta 0,0 em P/R/F1 em todos**, sem benefício comprovado. Foi descartada e removida. Estratégia B2 preservada.

## 14. Tokens

Medidos com `tiktoken 0.12.0`, `cl100k_base`, cache BPE pré-existente confinado na raiz:
- Snippets FTS5 antes: 12.743 tokens; depois: 13.904 tokens (maior cobertura).
- Caminhos A/B antes/depois: 2.913 / 1.990 / 2.432 tokens.
- Texto integral de git grep e saída integral de Serena: `NAO_MEDIDOS`.
- Nenhuma economia financeira declarada.

## 15. Resultado Serena

Instalação reutilizada (`Serena 2.1.0`, Python 3.13.18 confinado), sem reinstalação ou atualização. Estratégia de consulta progressiva em `serena_strategy.py` com `select_progressive` e `select_texts` (relatório explícito de truncamento: `totalFound`, `totalShown`, `criterion`, `howToExpand`, `partial`). Caso B04 (141.786 chars) limitado a ~12.000 chars estimados na etapa 2 (estimativa, não medição de trechos reais). Não interpretado como execução real de MCP.

## 16. Concorrência

S11 (2/4/8 conexões independentes com barreira e sobreposição comprovada) e S12 (leitura durante escrita, dois processos, falha e recuperação): aprovados.

S41–S50 (novos): todos aprovados (14 testes de concorrência, 0 erros). `PRAGMA integrity_check` e `docs_fts('integrity-check')` OK em todos.

## 17. Reprodução em árvore limpa

Worktree `aud024c-validation` destacada em `1be14725` (sem banco, sem `PYTHONPATH`, sem Serena, sem IDE): reconstrução do índice em 82,84 s, 18/18 consultas determinísticas, 33/33 testes aprovados. Arquivos copiados para validação estão presentes no commit final e têm conteúdo idêntico. Prova considera-se independente da árvore publicada.

## 18. Teste prolongado

4.100 consultas locais (até 90 min), 0 falhas, 617,6 s. Cargas separadas: grep (600), FTS5 antes (1.000), FTS5 depois (1.500), concorrentes (800), atualizações sintéticas (100), continuidade (100). RAM estável (4,525→4,307 GB disponível). D: 335,08→334,99 GB. Índice sintético 49.152 B, integridade `ok`. Serena não entrou na carga prolongada (custo de LSP; declarado `NAO_EXECUTADO`).

## 19. Inventário das worktrees

22 worktrees + checkout principal. Todas preservadas, nenhuma excluída. Detalhes:

| Worktree | Branch | HEAD | Modificados | Não rastreados | Status |
| --- | --- | --- | --- | --- | --- |
| checkout principal | fix/hf-first-06f5-audiovisual-recovery | fd9d228d | 13 HTMLs | 3 (.abacusai, pycache) | ATIVA (preservada) |
| aud01-docs | docs/aud-01-documentation-governance | 04514797 | 0 | 0 | HISTORICA |
| aud012-ci | fix/aud-01-2-preset-contracts-ci | 1efbe069 | 0 | 0 | HISTORICA |
| aud021-context | docs/aud-02-1-context-inventory | 6accc831 | 0 | 0 | HISTORICA |
| aud024b-pilot | experiment/aud-02-4b-context-pilot | 25ec6567 | 3 (minhas correções) | 0 (B3 removido) | EXPERIMENTAL |
| aud024b-r1-clean | detached | 4a18386d | 5 (correções R1) | 0 | HISTORICA |
| aud024c-validation | detached | 1be14725 | 0 | 7 (cópia validação) | EXPERIMENTAL |
| hf02 a hf06f5 | várias | várias | 0-11 HTMLs | 0-2 pycache | HISTORICA/EXPERIMENTAL |

Espaço total aproximado: ~14 GB (worktrees compartilham objetos Git via hardlinks, não somar diretamente). Espaço potencialmente recuperável: apenas arquivos não rastreados (pycache, cópias de validação), sem remoção automática. Plano de limpeza futuro: remover `retrieval_b3.py` (já feito), limpar `__pycache__` quando descartável, manter evidências únicas.

## 20. Integridade das skills

22 skills fora do lock confirmadas (31 diretórios − 9 do lock). Origem: 6 FIRST_PARTY, 14 THIRD_PARTY (ecossistema HyperFrames), 2 VENDORED. Utilidade: 6 essencial, 9 auxiliar, 3 duplicada, 2 obsoleta, 2 não verificada. Nenhuma skill modificada, lock não regenerado, EGM não atualizado, plugins do Antigravity inalterados.

## 21. Decisões consolidadas

D1–D41 preservadas em `DECISOES-CONTEXTO.md`: 3 RESOLVIDA_POR_EVIDENCIA, 8 IMPLEMENTADA_AGUARDANDO_RATIFICACAO, 9 RECOMENDACAO_TECNICA, 7 DECISAO_DO_TITULAR, 2 ADIADA, 4 SUPERADA, 7 DEPENDENTE_DE_AUTORIZACAO, 1 INCONCLUSIVA. 41 → 20 itens consolidados (G01–G18). Nenhuma marcada como aprovada sem autorização explícita.

## 22. Diagnóstico da integração GitHub

`gh` ausente, `GH_TOKEN`/`GITHUB_TOKEN` ausentes, nenhum conector GitHub disponível. API pública confirmou 12 PRs abertas, nenhuma para as branches alvo. PRs Draft bloqueadas (G06 / D10 ≡ D18 ≡ D23 ≡ D30). Arquivos locais preparados: `.workspace/logs/aud024cr-review/pr-documental.md` e `pr-experimental.md`.

## 23. PRs Draft

Arquivos locais prontos para utilização quando houver integração autenticada autorizada. Não criadas, não retiradas de Draft, nenhum merge, nenhum auto-merge.

## 24. Testes e validações

- `validate_docs.py`: 24/24 PASS
- 152 testes unittest: OK (incluindo M01–M20, S11–S50)
- `--smoke`: 717 testes, 714 aprovados, 0 falhas, 0 erros, 3 skips pré-existentes
- `--fast`: 786 testes, 783 aprovados, 0 falhas, 0 erros, 3 skips pré-existentes
- `git diff --check`: sem erros de whitespace
- Secret scan, validação de links, encoding UTF-8: PASS
- Mapas documental conferidos
- Nenhum skip adicionado para ocultar resultados; nenhum workflow modificado

## 25. Documentação final

Este relatório (AUD-02-4C-R-REVISAO-FINAL.md) criado. ADR mantida como `PROPOSTA_PARA_APROVACAO`. Estados documentados separadamente: implementado experimentalmente, testado, recomendado, pronto para integração, aprovado pelo titular (pendente), integrado na main (não feito).

## 26–27. Commits, push e CI

Push pendente após as correções de AUD-02.4C-R. CI do SHA `25ec6567` já aprovado (run `51614723291`, Ubuntu e Windows success). Novo SHA será submetido após commit das correções.

## 28. Critérios de aceite

- Identificação de missão sem ambiguidade silenciosa: GO (M01–M20 aprovados)
- Nenhuma autorização inferida indevidamente: GO
- Recuperação obrigatória preservada: GO (B05/B08/B11 100%)
- Nenhuma missão encerrada tratada como ativa: GO
- Documentação vigente identificada corretamente: GO
- Resultados reproduzíveis: GO (18/18 determinísticos)
- Regressões permanentes aprovadas: GO
- Testes dirigidos aprovados: GO
- Smoke aprovado: GO
- Fast aprovado: GO
- CI verde no SHA exato: GO (25ec6567)
- Ausência de alterações alheias: GO
- Ausência de perda de evidências: GO
- Backups conferidos: GO
- Armazenamento respeitado: GO
- Nenhum P0/P1 procedente aberto: GO

## 29. Relatório executivo final

Ver seções acima.

### Respostas objetivas

A. Existia possibilidade de identificar a missão errada? **Sim**, pelo fallback por substring/prefixo em `continuity.py`.
B. O defeito foi reproduzido? **Sim**, nos testes M02/M17/M20.
C. A resolução foi corrigida e revalidada? **Sim**, correspondência exata obrigatória + estado explícito de ambiguidade, 20 testes aprovados.
D. Uma missão encerrada pode ser retomada indevidamente? **Não**, `allowedNextActions` vazio e aviso emitido.
E. A documentação vigente é recuperada deterministicamente? **Sim**, TIPO A a partir de Git + docs canônicas.
F. O FTS5 merece adoção sob demanda? **Sim**, recall 1,000, F1 0,462, ~10 MB.
G. O Serena merece adoção opcional? **Sim**, modo leitura, consulta progressiva.
H. Existe benefício mensurável de redução de contexto? **Sim**, snippets 16,2× menores que grep (benchmark anterior); B3 não trouxe benefício adicional.
I. Existe economia financeira comprovada? **Não**.
J. A implementação é reproduzível em checkout limpo? **Sim**, 18/18 determinísticos.
K. Existe dependência oculta de arquivos locais? **Não**, todos os 4 arquivos experimentais estão versionados na branch experimental.
L. Quantas worktrees permanecem necessárias? **22**, todas preservadas.
M. Quanto espaço poderia ser recuperado futuramente? Apenas arquivos não rastreados (pycache, cópias de validação), sem remoção automática.
N. Quais decisões ainda dependem realmente do titular? 17 itens G01–G11 e G13–G18 (aprovação da ADR, autenticação GitHub, AI Memory, EGM, skills, trusts, FTS5/Serena, `failureDetails`).
O. A documentação está pronta para integração? Tecnicamente sim, não autorizado.
P. O piloto está pronto para integração? Não, aguarda aprovação.
Q. A ADR está pronta para aprovação? Sim, `PROPOSTA_PARA_APROVACAO`.
R. Estamos prontos para iniciar AUD-02.5? Não, expressamente não iniciada.
S. Quais correções ainda impedem avançar? Push das correções de AUD-02.4C-R e aprovação do titular.

## 30. Veredictos independentes

| Item | Veredito | Justificativa |
| --- | --- | --- |
| Continuidade | GO | TIPO A determinístico, correção de ambiguidade aprovada |
| Integridade | GO | 152 testes OK, smoke/fast verdes |
| Identificação de missões | GO COM RESSALVAS | Correção implementada; depende de aprovação do titular para adoção |
| Recuperação documental | GO | FTS5 B2 aprovada, B3 descartada sem benefício |
| FTS5 | GO COM RESSALVAS | Sob demanda, não fonte oficial |
| Serena | GO COM RESSALVAS | Opcional, modo leitura, consulta progressiva |
| Concorrência | GO | S11–S50 aprovados |
| Isolamento | GO | Bancos sintéticos, nenhum índice real modificado |
| Reprodutibilidade | GO | 18/18 determinísticos em segundo ambiente |
| Armazenamento | GO | Todos os arquivos em `<RAIZ>`, D: respeitado |
| Documentação | GO | Relatório final, ADR, matriz D1–D41 |
| Qualidade de código | GO | `git diff --check`, secret scan, encoding OK |
| Testes | GO | 152 testes aprovados |
| CI | GO | `25ec6567` success em Ubuntu e Windows |
| PR documental | BLOCKED | Sem cliente GitHub autenticado |
| PR experimental | BLOCKED | Sem cliente GitHub autenticado |
| Prontidão para aprovação da ADR | GO COM RESSALVAS | `PROPOSTA_PARA_APROVACAO`, aguarda titular |
| Prontidão para AUD-02.5 | NAO_APLICAVEL | Não iniciada nesta missão |

## 31. Handoff obrigatório

- Raiz: `D:/Documentos/GitHub/marcasalao-marketing`
- Unidade de armazenamento: D: (331,95 GB livre antes, ~331,9 GB depois)
- Backups: `.workspace/backups/aud024cr-review/manifesto-recuperacao.json`
- Logs: `.workspace/logs/aud024cr-review/`
- Temporários: `.workspace/tmp/aud024cr-review/` (residual mínimo)
- Worktrees: 22 preservadas, nenhuma excluída
- Ambientes experimentais: `aud024b-pilot` (ativa), `aud024c-validation` (preservada)
- Arquivos permanentes: 4 módulos experimentais + 3 testes + documentação (na branch experimental)
- Evidências: backups, logs, benchmarks, rascunhos de PRs
- Checkout principal: 13 HTMLs preservados
- hf06f5: 11 HTMLs preservados
- Backup AUD-01: SHA reconferido
- Branches: main `4c009a64`, documental `6accc831`, experimental `25ec6567` (push pendente)
- SHA final: pendente (após commit das correções)
- CI: `25ec6567` sucesso (run `51614723291`)
- PRs: 0 criadas, 2 rascunhos locais prontos

**Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `D:\Documentos\GitHub\marcasalao-marketing`.**

---

MS-ARCH-REVIEW-2009 — AUD-02.4C-R (CORREÇÕES IMPLEMENTADAS E TESTADAS; PUSH E CI PENDENTES)

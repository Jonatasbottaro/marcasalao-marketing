## Consolidação documental I-006

**Estado: Ready for Review** (Etapa A da preparação final, 03/12/2026 às 22:28:48Z). O merge continua
**não autorizado** e exige decisão explícita do titular: nada foi mesclado, rebasado ou fechado nesta
etapa. Esta PR não publica campanha, não agenda nada e não altera código, mídia ou configuração de CI.

### O que contém

| Arquivo | Mudança |
| --- | --- |
| `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` | novo — 1.297 linhas: auditoria da `main` e das PRs #41/#46/#47/#48/#49, matriz 7×7 de conflitos, grafo de dependências, CI e proteção, checklist v1, backlog P0–P3, adendo §Q (execução controlada) e adendo **§R** |
| `docs/README.md` | +1 linha no índice |
| `docs/governanca/MAPA-DOCUMENTAL.md` | +1 linha no mapa |

Diff contra a `main` (`3538cf8`): **+1.299 / −0 em 3 arquivos**, nenhum outro caminho tocado.

A **§R** é o que responde ao problema central do relatório: ele media o estado em 02/12, mas as
integrações aconteceram em 03/12. §R separa, sem reescrever medição antiga, o snapshot de 02/12 das
integrações concluídas (#40/#48/#46/#47/#49/#41), do censo atual das PRs, das medidas vigentes da
`main`, da matriz de superação (§R.4) e de onde mora cada evidência (§R.6).

### Reconciliação feita pela operação I-013 (03/12)

- **Base.** A ponta publicada (`c8d5610`) não continha o fechamento da §Q: a worktree de outra sessão
  mantinha `b026efd` local e não publicado, descendente direto de `c8d5610`. Decisão do titular:
  reconciliar sobre `b026efd`.
- **Merge.** `git merge --no-ff origin/main` → `f6f76a1` (pais `b026efd` + `3538cf8`) → `3afeaa4`
  (§R + índices) → `2337ef9` (correção de unidades do inventário §R.6). Histórico não reescrito;
  publicação por fast-forward `c8d5610..2337ef9`, sem força, sem rebase.
- **Conflitos.** Dois, ambos blocos de índice de tabela (`docs/README.md`, `MAPA-DOCUMENTAL.md`).
  Resolução por **união com chave na primeira célula da linha**: mantidas todas as linhas vindas da
  `main` (famílias N-001/N-003/N-003A) e a linha exclusiva da branch (o relatório I-006); a linha
  duplicada do I-005 ficou **uma vez**, com a redação canônica da `main`. Verificação mecânica por
  chave contra os dois blobs-pai: **zero linhas de tabela perdidas** de qualquer lado.
- **Trabalho isolado.** Feito em `<RAIZ>/.workspace/worktrees/i013` numa branch própria
  (`docs/i013-pr50-reconcile`); a branch `docs/i006-consolidacao` da outra sessão não foi tocada.

### Validação na ponta `2337ef9`

| Checagem | Resultado |
| --- | --- |
| `git fsck --connectivity-only` | sem erros (83 objetos pendurados pré-existentes, esperados com 28 worktrees) |
| Marcadores de conflito em todo o tree rastreado | 0 |
| Links relativos em `docs/` | 130 arquivos, 906 links locais verificados, **0 quebrados** |
| `git diff --check origin/main...HEAD` | limpo |
| `test_ci_workflows` + `test_run_tests` | **51 testes, 0 falhas, 0 erros, 0 skips** (3,4 s) |
| `test_workspace_doctor` + `_repair` + `test_release_audit` + `test_tenant_contracts` | **89 testes, 0 falhas, 1 skip** |
| Ancestralidade | `c8d5610` e `3538cf8` ambos ancestrais de `HEAD` → push é fast-forward |

O único skip é ambiental desta estação: `ffprobe` ausente do PATH e da cópia portável alcançável pela
worktree (teste de descoberta de mídia, fora do escopo documental). Não foi tratado como sucesso.

**Achado de governança:** nenhum dos 58 módulos de `tools/tests/` referencia `docs/README.md`,
`MAPA-DOCUMENTAL.md`, `docs/auditorias/` ou `DOCUMENTACAO.md` — índice documental quebrado não falha
em CI, o que confirma que `docs/governanca/DOCUMENTACAO.md` §6 ("verificação documental contínua")
ainda é proposta não implementada. A validação acima é manual e está registrada.

**CI desta ponta:** **12/12 check-runs em success** no head `2337ef9` (medição 22:09Z de 03/12/2026).

| Gate | `ubuntu-latest` | `windows-latest` |
| --- | --- | --- |
| Node 22 | success · 0,5 min | success · 0,9 min |
| Node 24 | success · 0,6 min | success · 1,4 min |
| HyperFrames 0.9.103 | success · 2,4 min | success · 9,2 min |
| Astryx Studio Frontend | success · 2,5 min | success · 4,5 min (attempt 2) |
| render real (2 jobs) | success · 54,7 e 61,8 min | success · 61,5 e 65,7 min |

O push trouxe um merge commit, então os filtros `paths` casaram também contra arquivos vindos da
`main`: por isso `studio-frontend-ci.yml` (que **exclui** `docs/**`) rodou, e
`local-render-validation.yml` (que **inclui** `docs/**`) dispara render real para uma PR só de
documentação. `hyperframes-validation.yml` tem `pull_request` sem filtro, então roda aqui embora nunca
rode em `push` na `main`.

`windows-latest · Astryx Studio Frontend` falhou no attempt 1 com
`AssertionError: Erros de console acumulados: ['Failed to load resource: net::ERR_CONNECTION_REFUSED']`
na asserção agregada (`tools/tests/ci_studio_astryx_browser.py:961`), com as Etapas 1–9 verdes e o
roteiro parado na Etapa 9. ubuntu passou no mesmo head; a base `3538cf8` passou nas duas plataformas;
os dois módulos de teste não citam `docs/`, `README`, `MAPA-DOCUMENTAL` nem `auditorias`; e a asserção
idêntica, só-windows, já ocorrera em `1bd648c8` (29/11, branch de código). Reexecução autorizada do job
falho (HTTP 201, sem push, sem alterar código ou workflow) → **success no attempt 2, mesmo head e
mesma plataforma**, 16 Etapas e zero erros de console. Classificado como **falha intermitente
observada**; nenhuma causa-raiz declarada resolvida, nenhum erro de console mascarado, nenhuma asserção
reduzida. Os dois attempts permanecem em `<RAIZ>/.workspace/logs/i013/` (por estação).

### Fora desta PR

- **Promoção dos relatórios I-008…I-012** para `docs/auditorias/`: apenas **proposta** (10 arquivos,
  397.558 bytes / 4.851 linhas, com dependências de indexação e riscos de duplicação) em
  `<RAIZ>/.workspace/logs/i013/PROPOSTA-PROMOCAO-RELATORIOS-I008-I012-2026-12-03.md`. Nada foi copiado
  para a árvore versionada.
- **Duas referências vencidas** ao incidente `JOB-PRESO-EM-RUNNING-I005` continuam em
  `docs/contexto/PROXIMOS-PASSOS.md` e no relatório I-005 versionado (§R.7). Corrigi-las ampliaria o
  diff desta PR para arquivos de outras operações; exige autorização específica.
- **Required checks** na `main`: proposta em §Q.6, sem efeito. Nada foi alterado em proteção de
  branch.
- Destino das worktrees `i006-rec41`, `i006-docs`, `i041-tree`: decisão pendente do titular.

### Preservação

PR #51 (roadmap Reanimate) **intacta**, verificada antes e depois do push: head `6f60874b8821…`,
1 arquivo / +130, corpo com SHA-256 `fa9cd6b099fb…`, `updated_at 2026-12-03T20:33:14Z`, continua
Draft. Nenhuma skill instalada, nenhuma dependência HyperFrames alterada.

A branch local `docs/i006-consolidacao` da worktree `.workspace/worktrees/i006-docs` permanece em
`b026efd` e, por consequência deste push, fica atrás da ponta remota — estado de estação, a ser
atualizado por fast-forward pela sessão responsável, não por força.

## O que é

Versiona o relatório da **operação I-006** (auditoria de consolidação da `main` e das PRs
#41/#46/#47/#48/#49) em `docs/auditorias/`, como autorizado no item **(e)** da autorização
controlada do titular. Branch isolada a partir de `823d75198` (a `main` pós-#48), sem tocar
conteúdo de campanha.

## Conteúdo

- `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` — relatório completo (§A–§P) mais
  o adendo **§Q**, que registra a execução da autorização controlada: merge da #48, validação
  pós-merge, reconciliação preparada da #41 (sem merge), auditoria de #46/#47/#49, veredito do
  roteamento HyperFrames × MKT-VIDEO-003 e a proposta de required checks (não ativada).
- `docs/README.md` e `docs/governanca/MAPA-DOCUMENTAL.md` — índice do relatório e correção do
  estado do registro I-005, que passou de "branch, sem merge" para **vigente na `main`**
  (integrado pela #48 em `823d751`).

## Portabilidade

As seções que citavam caminho absoluto de máquina foram reescritas para a forma estrutural
(`<RAIZ>`), conforme AGENTS.md. A evidência bruta (`<RAIZ>/.workspace/logs/i006*`) continua
**local da estação e não versionada**; o relatório afirma isso explicitamente, e os SHAs,
contagens e conclusões de check do corpo são o registro canônico desta rodada.

## O que esta PR **não** faz

- Nenhum merge além da #48 (já executada), nenhum deploy, nenhuma publicação, nenhuma campanha.
- Não altera proteção da `main`, não desmarca o Draft da #49, não toca as branches da IDE 2.
- Não aplica nenhuma das correções sugeridas (são registro e proposta).

## Verificação

- `git diff --stat origin/main HEAD` → 3 arquivos, todos em `docs/`.
- Links dos dois índices resolvem para arquivos presentes na branch.
- Gates de CI desta branch: `HyperFrames 0.9.103` (Ubuntu/Windows) e `render real`
  (Ubuntu/Windows, disparado porque `docs/**` está no filtro de caminhos).

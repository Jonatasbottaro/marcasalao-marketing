# 07 — Auditoria técnica da R4.2 (somente leitura)

Auditado em 2026-12-07, por sessão supervisora interativa, sem alterar a branch auditada.
Nenhum commit, push, merge, rebase, checkout de branch ou edição de arquivo rastreado foi
realizado nesta auditoria. Todas as medições vêm de `git` (leitura) e de arquivos de
evidência gravados em `.workspace/logs/qoder-quality/evidencias/`.

## 1. Escopo e método

| Item | Valor |
| --- | --- |
| Branch auditada | `feat/r42-presets-comerciais` |
| Método | `git rev-parse`, `git rev-list --left-right --count`, `git merge-base`, `git diff --stat`, `git diff --name-status`, `git show <ref>:<arquivo>`, `git status --porcelain` |
| Evidência bruta | `evidencias/auditoria-r42-git.json`, `evidencias/auditoria-testes-ci.json` |
| Natureza | estática e somente leitura; nenhuma execução de render, nenhuma suíte disparada nesta etapa |
| Contagem de casos de teste | aproximação estática por ocorrências de `def test_` — **não** é contagem de testes executados |

## 2. Topologia medida

| Relação | Medição |
| --- | --- |
| `origin/main` | `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` |
| `main` local | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` |
| `feat/r42-presets-comerciais` | `1b2cdbef314bd4ec1b4a3ef93ff1e293a2f6a95d` |
| `r42` vs `origin/main` | 50 à frente, 0 atrás |
| `merge-base(origin/main, r42)` | `6568f5fe…` — a base real da branch **é** `origin/main` |
| `main` local vs `origin/main` | 252 atrás, 0 à frente |
| `r42` vs `main` local | 302 à frente, 0 atrás |
| Diff `merge-base(main local, r42)` | 794 arquivos alterados, 795 linhas de `--stat` |
| `origin/feat/r42-presets-comerciais` | `1b2cdbe…` — igual à branch local |

Consequência para qualquer auditoria: **comparar a R4.2 com a `main` local produz um diff
inflado (302 commits) que inclui 252 commits que já estão em `origin/main`.** A comparação
correta é `origin/main...feat/r42-presets-comerciais` (50 commits). Esta sessão corrigiu o
enquadramento depois de medir o `merge-base`; a primeira leitura da auditoria usava a `main`
local como base.

## 3. Estado das árvores

**`main` local — suja, 8 entradas, todas pré-existentes a esta missão:**

```
 M tools/render_local.py
?? .qoder/
?? 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/
?? 04-legendas/ns001_roteiro_001_v21_studio_bella.srt
?? 04-legendas/ns001_roteiro_001_v21_studio_bella_narracao.txt
?? 04-legendas/ns001_roteiro_001_v2_studio_bella.srt
?? 04-legendas/ns001_roteiro_001_v2_studio_bella_narracao.txt
?? skills-lock.json
```

Nenhuma dessas entradas foi criada, editada ou removida por esta missão. `tools/render_local.py`
é o mesmo arquivo que, em 04/12, motivou a decisão do titular de **não** atualizar o checkout
principal (3 commits remotos tocam o arquivo sujo).

**Worktree `.workspace/worktrees/r42` — modificada durante esta auditoria.** No início da
auditoria estava limpa (0 entradas). Durante o experimento supervisionado da Etapa J passou a
apresentar 3 entradas, todas pertencentes à execução agendada `2c454311-…` (sessão
`04af0b22-…`), que estava executando a tarefa `Q03 — N.5 testes negativos de campo`:

```
 M platform/src/preset-media-verify.ts
 M platform/tests/preset-media-verify.test.ts
?? tools/ci_studio_preset_negative_proof.py
```

O arquivo novo corresponde exatamente ao `requiredTests` do item N.5 do backlog
(`novo tools/ci_studio_preset_negative_proof.py`). Nada disso foi tocado por esta sessão.

## 4. Guardrails do tenant marca-salao (A-05)

| Ref | Blob | `audioPolicy.requireSrt` | bloco `hyperframes` |
| --- | --- | --- | --- |
| `main` local | `7b55920cb8438ad24d01eef733ae1e4ed706b6aa` | `true` | ausente |
| `origin/main` | `7b829d7ff7e0c550adef1eaa0951eb313882d446` | `false` | presente (4 hashes) |
| `feat/r42-presets-comerciais` | `ed893013014633a1ce16bd9d40ad556b9299215e` | `false` | presente (5 hashes) |

Três blobs distintos, como já registrado em A-05. A decomposição correta é:

- `main` local → `origin/main`: o commit `f956631` ("HF-004.1: campanha v4, skills operacionais,
  registry e templates") **virou `requireSrt` para `false`** e criou o bloco `hyperframes`.
- `origin/main` → `r42`: apenas **um** hash novo na allowlist nativa
  (`5496f905ff6f03ff070732164fbc1bfe3aa3ce06a9733554990ef204fee924d9`), pelo commit `2b69d28`.

Portanto a R4.2 **não** afrouxou `requireSrt`; o afrouxamento já está em `origin/main`. A
divergência entre o guardrail do tenant e a regra VIDEO CLEAN do `AGENTS.md` (que exige
entrega de `.srt`) é finding próprio (Q04-F07) e **não** é atribuível à branch da R4.2.

## 5. Documentação de planejamento da R4.2

19 arquivos em `docs/planejamento/` existem na branch e **não** no checkout principal:
`R001-changelog.md`, `R001-formatos-sociais.md`, `R42-ARQUITETURA-PRESETS.md`,
`R42-AUDITORIA-ARQUITETURA.md`, `R42-CONTEXTO-TECNICO.md`, `R42-CONTRATO-PRESET.md`,
`R42-DRIVER.md`, `R42-FASE-G.md` … `R42-FASE-N.md`, `R42-MISSAO-presets-comerciais.md`,
`R42-SKILLS-E-USO.md`, `TEMPORAL-01-piloto-de-orquestracao.md`,
`TEMPORAL-02-validacao-de-composition.md`.

Consequência operacional: **evidências citadas no backlog que apontam para esses caminhos não
resolvem no checkout principal** — resolvem apenas na worktree da missão. A auditoria de
backlog desta missão chegou a marcar essas citações como "evidência ausente"; a marcação
estava errada por medir no diretório errado. A correção está em `09-FINDINGS.json` (Q04-F08,
estado `refutado`).

## 6. Faixas de teste por ref (estático)

| Ref | fast | smoke | render | união | contrato `test_31` |
| --- | --- | --- | --- | --- | --- |
| `main` local | 29 | 25 | 22 | 51 | `test_31_fast_preserva_28_modulos_e_smoke_24` (linha 451) |
| `origin/main` | 34 | 30 | 25 | 59 | `test_31_fast_preserva_34_modulos_e_smoke_30` (linha 481) |
| `feat/r42-presets-comerciais` | 36 | 32 | 25 | 61 | `test_31_fast_preserva_36_modulos_e_smoke_32` |

Casos estáticos em `fast`: 456 na `main` local, 555 na `r42`. Nenhum módulo não classificado
e nenhum módulo ausente em nenhuma das três refs. `HEAVY_CONTRACT_MODULES` tem os mesmos 4
módulos nas três refs.

## 7. O que esta auditoria **não** fez

- Não executou `run_tests.py`, `release_check.py`, `npm test` nem qualquer render.
- Não abriu, revisou nem aprovou PR.
- Não leu o conteúdo integral dos 794 arquivos do diff; a leitura foi por `--stat`,
  `--name-status` e por arquivos-alvo (guardrails, doc de CI, `test_run_tests.py`).
- Não avaliou correção funcional do pipeline de presets; apenas a integridade de base, a
  topologia de branches, o estado das árvores e a coerência das contagens contratuais.

## 8. Findings originados aqui

Q04-F01, Q04-F02, Q04-F07 e Q04-F08 em `09-FINDINGS.json` (o prefixo `Q04-` evita colisão
com os rótulos `F-05`/`F-06` de candidatos de hardening usados em
`04-HARDENING-DOMAIN-CHECK.md`). Nenhum deles foi corrigido: a missão proíbe alterar a `main`,
abrir PR e alterar allowlists.

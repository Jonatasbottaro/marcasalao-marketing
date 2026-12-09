# I-011 série · PR #41 (N-003) — parecer de prontidão re-medido contra a `main` pós-#49

**Data:** 2026-12-03 · **Estação:** Windows 10.0.26200, `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
**Modo:** somente leitura em estado compartilhado. Este documento **não** mexe na PR #41, **não** altera
o estado Draft, **não** faz push, **não** rebaseia e **não** mescla.
**Substitui a medição** de prontidão da I-003 e do §3 do I-008, que foram tiradas contra uma `main` mais antiga.

---

## U.0 Escopo, escritas e o que foi feito localmente

| Item | Valor |
| --- | --- |
| Chamadas de escrita no GitHub | **0** |
| Chamadas de leitura no GitHub | `GET /pulls/41`, `/pulls/41/files`, `/pulls/41/commits`, `/commits/<head>/check-runs`, `/pulls/41/reviews`, `/issues/41/timeline` |
| Git local | `git fetch origin --prune` (só refs remotas), medições `merge-base`/`merge-tree`/`diff`, `git cherry -v` |
| Worktree criada | `.workspace/worktrees/i041-tree` (detached em `origin/main`) |
| Dentro da worktree | `git merge --no-ff --no-commit 108a1146d` para medir conflitos reais e rodar a banda |
| Commit ou push | **nenhum** |
| Checkout principal | intocado |
| Estado da PR #41 depois disto | idêntico ao antes: `open`, Draft, head `108a1146d` |

A resolução de conflitos usada na simulação foi **`--ours` nos 4 documentos** — ou seja, a árvore
validada é *docs da `main` + código da #41*. Isso é válido porque verifiquei que **nenhum teste lê os
índices documentais** (`grep -rl "MAPA-DOCUMENTAL\|docs/README" tools/tests/` → vazio). A resolução
editorial real é união de linhas de tabela, não escolha de lado; ver §U.9.

---

## U.1 Identidade e estado na API (lido em 03/12, ~14:55Z)

| Campo | Valor |
| --- | --- |
| Número / título | #41 — *N-003: estabilização operacional, validações e preparação da v1* |
| `state` / `draft` | `open` / **`true`** |
| Base | `main`, `base.sha` = `a89604c5b5a8` (**o merge da #40**) |
| Head | `codex/n003-operational-readiness` = `108a1146d8d479025773c6b7628d37f9fefad2c5` |
| Ponta remota conferida | `git ls-remote`: branch = `108a1146d…`, `main` = `402670164d54…` ⇒ head **inalterado** e `base.sha` **atrasado** |
| `mergeable` / `mergeable_state` | **`false` / `dirty`** |
| `rebaseable` | `false` |
| Escopo | 17 commits, **31 arquivos, +2 955 / −65** |
| Criação / última atualização | 02/12 13:48:37Z / **02/12 18:26:16Z** |
| Revisões | **0** (nenhum approval, nenhum changes_requested) |
| Auto-merge / labels / milestone | `None` / `[]` / nenhum |
| Branch na pilha | `added_to_stack` em 02/12 13:48:59Z |

### Como a base virou `main` (não foi ação desta sessão)

A timeline registra `automatic_base_change_succeeded` em **02/12 18:05:12Z**: quando a
`codex/nightly-consolidation-20261130` (base original, `577f63ab`) foi mesclada — o merge da #40, às
18:05Z — o GitHub re-targetou a PR para `main` sozinho. Três segundos depois, **18:05:15Z, há um
`head_ref_force_pushed`** na branch: a base da #41 foi reescrita por cima do novo `main`. Por isso o
merge-base é exatamente `a89604c`. Consequência prática: **a #41 nunca foi re-sincronizada desde
02/12 18:26Z**, e desde então a `main` recebeu **#48, #46, #47 e #49** — 31 commits.

Ordem dos eventos: `commented` (CodeRabbit + Codex) 13:48Z → `convert_to_draft` 14:00:32Z →
`renamed` 14:01:02Z → 17 `committed` → `automatic_base_change_succeeded` 18:05:12Z →
`head_ref_force_pushed` 18:05:15Z → `updated_at` 18:26:16Z.

---

## U.2 Gates: verdes, mas medidos contra outra `main`

`GET /commits/108a1146d/check-runs` devolve **18 check-runs, 10 nomes distintos** (repetidos por
re-execução), **todos `completed`/`success`**:

| Gate | Ubuntu | Windows |
| --- | --- | --- |
| Node 22 | success | success |
| Node 24 | success | success |
| `render real` | success | success |
| HyperFrames 0.9.103 | success | success |
| Astryx Studio Frontend | success | success |

**O que isso não prova:** os gates rodaram no head `108a1146d` **contra a `main` de 02/12 18:05Z**.
Eles não dizem nada sobre a árvore integrada com #48/#46/#47/#49, que está 31 commits mais avançada em
HyperFrames (45 arquivos novos em `renderers/`, allowlist em 4 hashes, 22 arquivos `ns001-hf-v11`).
Tampouco provam aprovação de conteúdo: `reviews` é vazio e a PR está em Draft por decisão do titular
(`convert_to_draft` 14:00:32Z).

---

## U.3 O que a #41 entrega que **ainda não está** na `main`

Medido, não presumido:

| Entregável | Estado na `main` hoje |
| --- | --- |
| `timeout-minutes` nos workflows | **ausente** — `grep timeout-minutes` em `platform-validation.yml` da `main` não retorna nada. A PR declara 90 (render), 30 (platform), 20 (studio), 15 (video-preview) |
| `permissions:` no topo de `video-preview.yml` | **ausente** na `main` (0 ocorrências); presente na PR |
| `tools/tests/test_ci_workflows.py` (4 asserções de contrato de CI) | **não existe** na `main` |
| Correções de layout do Studio (duplo scroll, painel fixo, alvos de toque, piso de grade) + matriz 7×3 | **não estão** na `main` — `tools/video_studio.py`, `tools/studio/**`, `tools/tests/ci_studio_astryx_browser.py` não foram tocados por #48/#46/#47/#49 |
| 7 relatórios de auditoria N-003 em `docs/auditorias/` + edição de `NS-001-PRONTIDAO-COMERCIAL.md` | **não estão** na `main` (arquivos novos) |
| Vocabulário restrito de schemas (`test_10`, 42 linhas em `test_tenant_contracts.py`) e checagem de faixa de áudio no arquivo (`release_audit.py`) | **não estão** na `main` |

Ou seja: o valor da PR **não foi absorvido por outro caminho**. A frente continua necessária; o que
mudou é o custo de reconciliar.

---

## U.4 Superfície de divergência e de conflito

`merge-base(origin/main, 108a1146d) = a89604c5` → `main` +31 commits, PR +17 commits.
`git cherry -v origin/main 108a1146d` marca **17/17 como `+`**: nenhum patch da #41 chegou à `main` por
outro caminho.

Arquivos tocados pelos dois lados: **7**. Desses, **4 conflitam** de fato
(`git merge-tree --write-tree origin/main 108a1146d` → rc=1, 4 blocos `CONFLICT (content)`):

| Arquivo | #41 (+/−) | main (+/−) | commits PR | commits main | Resultado |
| --- | --- | --- | --- | --- | --- |
| `docs/README.md` | +7 / 0 | +1 / 0 | 4 | 1 | **CONFLITO** |
| `docs/contexto/ESTADO-ATUAL.md` | +145 / 3 | +22 / 0 | 5 | 2 | **CONFLITO** |
| `docs/governanca/CI-E-PRS.md` | +136 / 6 | +1 / 1 | 6 | 1 | **CONFLITO** |
| `docs/governanca/MAPA-DOCUMENTAL.md` | +8 / 1 | +1 / 0 | 2 | 1 | **CONFLITO** |
| `docs/contexto/PROXIMOS-PASSOS.md` | +129 / 3 | +14 / 0 | 5 | 1 | auto-merge limpo |
| `tools/run_tests.py` | +1 / 0 | +1 / 0 | 1 | 1 | auto-merge limpo |
| `tools/tests/test_tenant_contracts.py` | +42 / 0 | +3 / 0 | 1 | 2 | auto-merge limpo |

**Natureza dos 4 conflitos:** os dois lados inserem linhas na **mesma tabela** — `docs/README.md` e
`docs/governanca/MAPA-DOCUMENTAL.md` são índices, e `docs/contexto/ESTADO-ATUAL.md` /
`docs/governanca/CI-E-PRS.md` são registros de estado. O lado da `main` vem dos commits
`1457f7e`/`07b9462` (docs do I-005, 02/12 17:50–17:51Z); o lado da PR dos commits documentais do N-003.
**Nenhum conflito é semântico em código.** Do lado da #49, a interseção com a #41 é **um único
arquivo** — `tools/tests/test_tenant_contracts.py` — e ainda assim auto-funde limpo, porque a #41 escreve
a partir da linha 560 e o pino da allowlist da #49 está na linha 180.

---

## U.5 O contrato de contagem de banda continua de pé?

Sim, e este era o risco silencioso mais plausível. `tools/tests/test_run_tests.py` trata contagem de
módulos como contrato:

| Árvore | `FAST_MODULES` | smoke | `RENDER_MODULES` |
| --- | --- | --- | --- |
| merge-base `a89604c` | 32 | 28 | 24 |
| head da #41 `108a1146d` | **33** | **29** | 24 |
| `main` hoje `402670164` | **32** | **28** | **25** |
| integrada (main + #41) | **33** | **29** | **25** |

A #41 renomeou `test_31_fast_preserva_32_modulos_e_smoke_28` para asserir **33/29** (ela mesma adiciona
`test_ci_workflows` ao grupo leve). A `main` adicionou `test_studio_queue_finalization` — mas ao grupo
**pesado**, não ao leve. Logo a asserção da #41 permanece exata na árvore integrada, e a fusão dos dois
lado a lado é exatamente o que o teste espera. Também conferi que **não existe asserção numérica sobre
`RENDER_MODULES`**: há `assertIn`/`assertNotIn` e `smoke ∩ render = ∅`, então o render 24→25 da `main`
não quebra a #41. **As duas mudanças em `tools/run_tests.py` são aditivas e não colidem.**

---

## U.6 Deriva documental: o que a #41 afirma e hoje é falso

Este é o maior passivo real da PR. Amostra lida em `docs/contexto/ESTADO-ATUAL.md` do head:

| Afirmação na #41 | Realidade em 03/12 |
| --- | --- |
| “PR desta operação: **empilhada em Draft, ainda não criada**” | existe como #41 desde 02/12 13:48Z |
| “PRs **#36–#38 seguem Draft**; nenhum merge na `main`” | #36/#37/#38 foram mescladas (01/12) |
| “Integração: **NÃO CONCLUÍDA** … nenhum merge na main, rebase” | `main` recebeu #40, #48, #46, #47, #49 |
| “Runtime HyperFrames **0.9.103**” (várias ocorrências) | a `main` atual traz a cadeia HyperFrames com allowlist em 4 hashes e o projeto `ns001-hf-v11` |
| “proteção da `main` continua humana e pendente” | proteção continua sem required checks — **isto segue verdadeiro**, e é a mesma lacuna que a proposta de 4 gates não ativados endereça |
| Base/head no corpo: `577f63ab` / `66ce21b00` | base virou `main` sozinha; head virou `108a1146d` após force-push de 02/12 18:05Z |
| “`--fast`: 512 testes; 511 aprovados; 1 skip” | a banda da `main` hoje mede **507 / 505 / 2 skips** — os números da PR são da árvore antiga |

Ou seja: **o código da #41 está bom; a narrativa da #41 está vencida**. Como a regra do projeto trata
documento como fonte canônica, integrar as 2.476 linhas de `docs/` sem reescrever essas afirmações
poluiria o índice de estado. Essa é a ressalva estrutural do parecer.

---

## U.7 Banda na árvore integrada (simulação main + #41)

Montagem da simulação: `git worktree add --detach .workspace/worktrees/i041-tree origin/main`
(`402670164d54`) e `git merge --no-ff --no-commit 108a1146d`, com os 4 conflitos de documento
resolvidos por **`--ours`** (a `main` vence) — o objetivo é validar **código**; nenhum teste lê os
índices documentais, confirmado por `grep` em `tools/tests/`. Resultado do índice: 27 arquivos
staged, +2.659/−55. Nenhum commit, nenhum push, nenhuma escrita no GitHub.

### Banda 1 — 15:04:23Z → 15:09:57Z (`i041-band.out`)

| # | Suíte | Resultado |
| --- | --- | --- |
| 1 | `tools/run_tests.py --fast --json` | `rc=1` — **497 total, 489 pass, 0 fail, 5 err, 3 skip**, 217 s |
| 2 | `test_ci_workflows` | `rc=0` — Ran 4, OK |
| 2 | `test_run_tests` | `rc=0` — Ran 47, OK |
| 2 | `test_release_audit` | `rc=0` — Ran 27, OK (101 s) |
| 2 | `test_studio_templates` | **`rc=1`** — Ran 6, FAILED (errors=6) |
| 2 | `test_tenant_contracts` | `rc=0` — Ran 11, OK |
| 3 | `test_video_studio` | **`rc=1`** — Ran 7, FAILED (errors=5, skipped=11) |
| 3 | `test_studio_media` | `rc=0` — Ran 17, OK (skipped=2) |
| 3 | `test_studio_preflight` | **`rc=1`** — Ran 5, FAILED (errors=4) |
| 3 | `test_campaign_studio_e2e` | **`rc=1`** — Ran 2, FAILED (failures=1, skipped=1) |
| 4 | contrato de contagem | **`fast=33 smoke=29 render=25 heavy=4 ci_workflows_em_fast=True`** — exatamente a previsão de §U.5 |

Higiene: `sujos_depois=27` (igual ao antes — a banda não criou arquivo rastreado), `python_vivos=0`,
`ffmpeg_vivos=0`, `HEAD_final=402670164d54…`, `MERGE_HEAD` preservado. O contrato de contagem —
o risco silencioso que §U.5 apontava — **passou**.

### As falhas são do ambiente da worktree, não do conteúdo da #41

Investigado antes de concluir qualquer coisa, porque a banda da `main` (§T.5 da Etapa B) passou
inteira em outra worktree. Causa raiz única, lida do stack trace:

```
RuntimeError: build da platform ausente; execute npm run build em platform/
  tools/video_studio.py:1423  _validate_project_with_core
  cli = <root>/platform/dist/src/validate-project-cli.js
```

| Evidência | Observado |
| --- | --- |
| `platform/dist` em `i011-s47` (onde a banda da #49 passou) | **presente** |
| `platform/dist` em `i041-tree` (criada hoje) | **ausente** |
| `platform/dist` na raiz principal | presente (272 arquivos, 3 MB) |
| Arquivos byte-identicos entre o `dist` da raiz e o de `i011-s47` | `diff -rq` → **0 diferenças** |
| Commits em `platform/` desde 25/11 (data do build da raiz) | **0** |
| Arquivos de `platform/` tocados pela #41 | **0** dos 31 |
| Arquivos de `platform/` staged pelo merge da simulação | **0** |
| `platform/.gitignore:2` | `dist/` — por isso o build não suja `git status` |

Os 5 erros do `--fast` são todos em `test_studio_connections`; `test_studio_templates` (6),
`test_video_studio` (5) e `test_studio_preflight` (4) têm o mesmo erro de `create_project`; e a
falha do e2e (`assertEqual(proc.returncode, 0)` → `1 != 0` em
`tools/tests/test_campaign_studio_e2e.py:120`) é o readiness CLI reportando pré-requisito ausente.
O `dist` é gerado por `npm run build` e **não é versionado** — logo cada worktree nova precisa
construí-lo ou reaproveitá-lo. É a mesma classe de lacuna já registrada para a junção de FFmpeg em
worktrees.

### Banda 2 — controle com o build presente (15:13:16Z → 15:30:44Z)

`i041-band2.sh` copiou `platform/dist` da raiz (272 arquivos, ~3 MB) para `i041-tree` — arquivo
ignorado por `platform/.gitignore`, portanto o índice da worktree não muda — e reexecutou `--fast`
mais as 4 suítes que falharam. **Hipótese confirmada: todas as falhas eram do ambiente.**

| # | Suíte | Banda 1 (sem `dist`) | Banda 2 (com `dist`) |
| --- | --- | --- | --- |
| 1 | `run_tests.py --fast --json` | `rc=1` · 497 / 489 / 0 / **5 err** / 3 skip | **`rc=0` · 513 / 511 / 0 / 0 / 2** · `archives_ok=True` · 330 s |
| 2 | `test_studio_connections` | 5 erros | **Ran 7, OK** (33 s) |
| 2 | `test_studio_templates` | 6 erros | **Ran 6, OK** (70 s) |
| 3 | `test_video_studio` | Ran 7, errors=5, skipped=11 | **Ran 55, OK (skipped=1)** (365 s) |
| 3 | `test_studio_media` | Ran 17, skipped=2 | **Ran 44, OK** (147 s) |
| 3 | `test_studio_preflight` | 4 erros | **Ran 5, OK** (43 s) |
| 3 | `test_campaign_studio_e2e` | failures=1 | **Ran 2, OK** (57 s) |

Os números da banda 2 coincidem com a baseline da `main` na worktree `i011-s47` (Video Studio 55 com
1 skip, mídia 44, preflight 5, e2e 2). O crescimento de **507 → 513** fecha aritmeticamente com o que
a #41 muda nos módulos do grupo leve, medido por contagem estática de `def test_` entre as duas
árvores:

| Módulo (grupo leve) | `main` | head da #41 | Δ |
| --- | --- | --- | --- |
| `test_ci_workflows` | inexistente | 4 | **+4** |
| `test_release_audit` | 26 | 27 | **+1** |
| `test_tenant_contracts` | 10 | 11 | **+1** |
| `test_run_tests` | 47 | 47 | 0 |
| **soma** | | | **+6 → 507 + 6 = 513** ✅ |

Nenhum resíduo sem explicação: a contagem observada é exatamente a prevista. Zero falhas, zero erros,
2 skips — os mesmos 2 binds de estação da `main`.

Higiene: `sujos_depois=27` (idêntico ao antes), `python_vivos=0`, `ffmpeg_vivos=0`,
`HEAD_final=402670164d54…`, `MERGE_HEAD_final=108a1146d…` — a simulação continuou sem commit.

**Conclusão de atribuição: nenhuma das falhas da banda 1 é causável pela PR #41.** A causa é a
ausência de um artefato de build não versionado na worktree nova - a mesma classe da lacuna do
junction de FFmpeg, que já está registrada em memória de projeto.

### Banda 3 — paridade com o aceite da #49 (15:31:25Z → 15:46:56Z)

Blocos que a banda 2 não cobre, para que a árvore integrada seja medida na mesma superfície do aceite
da #49. **Todos verdes**, com as mesmas contagens da baseline da `main`:

| # | Suíte | Resultado | Baseline da `main` (§T.5 da Etapa B) |
| --- | --- | --- | --- |
| 1 | segurança do adaptador + allowlist (G7) | **`rc=0` — 18 testes, 18 pass, 0 fail** (1 s) | 18/18 |
| 2 | `test_studio_queue_finalization` | `rc=0` — Ran 9, OK (151 s) | Ran 9, OK |
| 2 | `test_queue_process_restart` | `rc=0` — Ran 3, OK (57 s) | Ran 3, OK |
| 2 | `test_studio_queue` | `rc=0` — Ran 12, OK (239 s) | Ran 12, OK |
| 3 | `test_produce_video` (contratos da #46) | `rc=0` — Ran 25, OK (231 s) | Ran 25, OK |
| 3 | `test_render_local` (contratos da #46, render real) | `rc=0` — Ran 33, OK (251 s) | Ran 33, OK |

Higiene: `sujos_depois=27` (inalterado), `python_vivos=0`, `ffmpeg_vivos=0`, `HEAD_final=402670164d54…`,
`MERGE_HEAD_final=108a1146d…` — nenhuma deriva, nenhum commit.

### Fechamento da banda de prontidão

| Bloco | Verificações | fal | err | skip |
| --- | --- | --- | --- | --- |
| [B3] segurança + allowlist (G7) | 18 | 0 | 0 | 0 |
| [B2] `--fast` na árvore integrada | 513 | 0 | 0 | 2 |
| [B3] trio I-22 | 24 | 0 | 0 | 0 |
| [B3] contratos da #46 | 58 | 0 | 0 | 0 |
| [B2] `test_studio_templates` (tocado pela #41) | 6 | 0 | 0 | 0 |
| [B2] Video Studio + e2e | 57 | 0 | 0 | 1 |
| [B2] mídia + preflight | 49 | 0 | 0 | 0 |
| **total** | **725** | **0** | **0** | **3** |

Contra os **713** do aceite da #49: **+12** = os 6 testes que a #41 acrescenta ao grupo leve (§U.7,
tabela de deltas) + os 6 de `test_studio_templates`, que a banda da #49 não rodava e a da #41 rodou
porque a PR altera esse arquivo. Mesmos 3 skips de estação, **zero falha, zero erro**. A janela total
das duas bandas foi 15:13:16Z → 15:46:56Z (33 min 40 s).

---

## U.8 Riscos e o que ainda falta medir

| # | Risco | Nível | Evidência / ação |
| --- | --- | --- | --- |
| P-1 | **Teto de 90 min fica com folga de ~16% no pior caso medido** (§U.8.1 abaixo) | P2 | Ajuste barato: declarar `timeout-minutes: 120` (a asserção `test_03` exige apenas `>= 90`, então continua verde) |
| P-2 | **Narrativa documental vencida** (§U.6) | P1 | Reescrever antes do merge; sem reescrita, a `main` passa a conter afirmações falsas sobre #36–#38 e sobre HyperFrames |
| P-3 | `head_ref_force_pushed` reescreveu a branch em 02/12 18:05Z | P3 | Conferido: ponta remota = `108a1146d` = head da API; histórico coerente, 17 commits lineares sobre `a89604c` |
| P-4 | Revisão humana inexistente (`reviews` = 0) | P3 | Não bloqueia merge técnico, mas a proteção efetiva da `main` não exige review — é a lacuna que a proposta de required checks endereça |
| P-5 | Os gates verdes são de outra `main` (§U.2) | P1 | Sanado pela banda local em `i041-tree` (§U.7); re-execução do CI só ocorre quando a base/head mudarem |

### U.8.1 P-1 medido: quanto tempo o `render real` realmente leva

A #41 declara `timeout-minutes: 90` no job `render-real` de `local-render-validation.yml`
(linha 54 do head `108a1146d`). A `main` atual **não declara teto nenhum** nesse job — `git show
402670164:.github/workflows/local-render-validation.yml` não tem a chave —, então hoje vale o default
do GitHub Actions (360 min). Ou seja: a PR **aperta** o teto, e a pergunta é se 90 cobre.

Durações reais do job, medidas nos commits de merge da `main` (API de check-runs, `started_at` →
`completed_at`):

| Commit de merge | `ubuntu-latest · render real` | `windows-latest · render real` |
| --- | --- | --- |
| `823d751` (merge da #48, 02/12) | 41,3 min | **72,2 min** |
| `40577294` (merge da #47, 03/12) | 61,7 min | 44,9 min |
| `402670164` (merge da #49, 03/12) | 51,3 min | **75,3 min** ← pior caso |

| Leitura | Conclusão |
| --- | --- |
| Pior caso observado (75,3 min) vs teto proposto (90 min) | coberto, com **14,7 min (16%)** de folga |
| Crescimento é monotônico? | **não** — o mesmo OS variou de 44,9 a 75,3 min; há variância de runner, não curva de crescimento |
| Corpo da PR alegava | 58m18s no Windows na criação → hoje 75,3 min (o número da narrativa está vencido, §U.6) |
| Risco remanescente | um dia ruim de runner acima de 90 min trava o gate **sem regressão de código** |
| Ajuste compatível | declarar **120** min: `test_03` só exige `timeout >= 90` (`JOB_TIMEOUT_FLOORS`), então subir o teto mantém o teste verde |

**P-1 rebaixado de ameaça a detalhe de calibração:** o teto não está errado, está apertado para o
pior caso medido. Vale ajustar na reconciliação documental (§U.9) porque é de graça e a margem atual
é de uma corrida ruim.

---

## U.9 Procedimento de reconciliação proposto (**não executado**)

Caminho recomendado, na ordem:

1. Na branch `codex/n003-operational-readiness`, `git merge origin/main` — resolve os 4 índices por
   **união** (linhas da `main` + linhas da #41, conferindo ordem e duplicidades), e reescreve o
   conteúdo factual vencido de `docs/contexto/ESTADO-ATUAL.md` / `docs/governanca/CI-E-PRS.md` §U.6.
2. Rodar a banda completa na árvore resultante e conferir que `--fast` fecha em 33 módulos.
3. Atualizar o corpo da PR (base/head reais e as contagens novas).
4. Manter Draft até revisão humana.

Autorização mínima necessária para isso — **escrita em estado compartilhado em branch da própria
sessão, não na `main`**:

```
push origin codex/n003-operational-readiness   (merge commit main -> branch, sem force)
PATCH /repos/.../pulls/41  { body: <corpo atualizado> }   (opcional)
```

Nada disto está autorizado agora. O merge em si exigiria, depois da reconciliação, o mesmo padrão da
#47/#49: `PUT /pulls/41/merge {"sha":"<head reconciliado>","merge_method":"merge"}` com gate de
pré-escrita e banda no commit de merge.

---

## U.10 Parecer

> ## **GO COM RESSALVAS — pronta em conteúdo, não pronta na forma**

A #41 **não deve ser mesclada como está**, e não por defeito do que ela muda: mesclá-la hoje é
impossível (`mergeable=false/dirty`) e o `dirty` são 4 índices documentais em conflito (§U.4). Mas o
conteúdo de engenharia dela é sólido, está provado verde sobre a `main` atual, e **endereça lacunas
que hoje continuam abertas na `main`**. A recomendação é reconciliar e mesclar depois, não refazer.

### O que está provado nesta sessão

| Asserção | Evidência |
| --- | --- |
| O código da #41 convive com a `main` de hoje sem regressão | **725 verificações, 0 falhas, 0 erros, 3 skips** na árvore integrada (§U.7), na mesma superfície dos 713 do aceite da #49 |
| O contrato de contagem de banda sobrevive à integração | `fast=33 smoke=29 render=25 heavy=4`, e 507 → 513 fecha aritmeticamente com `+4 +1 +1` (§U.5, §U.7) |
| A allowlist de 4 hashes da #49 continua de pé com a #41 por cima | segurança do adaptador **18/18** na árvore integrada |
| Os 4 documentos em conflito são união de linhas, não escolhas excludentes | interseção de 7 arquivos, 4 conflitos, **0** arquivos de código em conflito (§U.4) |
| Nada da #41 chegou à `main` por outro caminho | `git cherry -v` → **17/17** patches novos; `test_ci_workflows.py` e os tetos de `timeout-minutes` não existem na `main` (§U.3) |
| O valor dela é real, não cosmético | tetos de CI, `permissions:` do `video-preview.yml`, suíte que trava a regressão de CI, layout do Studio e 7 relatórios de auditoria — todos ausentes na `main` (§U.3) |

### O que **não** está provado

- **O CI da #41 não vale para a integração atual.** Os 10 gates verdes foram medidos contra outra
  `base` (§U.2); só re-executam quando base/head mudarem. A banda local substitui essa evidência, mas
  banda local não é gate de merge — quem decide é o Actions depois do push.
- **As falhas iniciais da banda 1 não eram da #41**, mas isso só se sabe porque a causa foi isolada
  (`platform/dist` ausente na worktree nova). Fica o alerta de processo: **worktree nova não é
  ambiente de execução completo** — falta build não versionado e falta ferramenta portátil.
- **Conteúdo de auditoria não é verdade por estar verde.** Os 7 relatórios que a PR traz descrevem o
  mundo de 02/12; a narrativa vencida de §U.6 é o passivo dela.

### Condições para transformar em GO

1. **Reescrever a narrativa vencida** (P-2) antes do merge — `ESTADO-ATUAL.md` e `CI-E-PRS.md`
   afirmam que #36–#38 seguem Draft, que não houve merge na `main`, e que a própria PR não existe.
   Sem isso, a `main` passa a conter falsidades canônicas.
2. **Resolver os 4 conflitos por união** e conferir ordem/duplicidade das linhas de índice (§U.9).
3. **Recalibrar o teto do `render real`** de 90 para ~120 min (P-1): o pior caso medido é 75,3 min, e
   `test_03` aceita qualquer valor `>= 90`. De graça agora, caro de descobrir num gate vermelho.
4. Depois do push reconciliado, **esperar os gates reexecutarem no head novo** antes de qualquer
   merge — e aplicar o mesmo protocolo da #47/#49: preflight com gate, pin do HEAD completo,
   `merge_method: merge`, banda no commit de merge real.

### O que este parecer **não** autoriza

Nada foi tocado: a #41 segue `open`/Draft com head `108a1146d`, sem re-target, sem comentário, sem
revisão, sem push, sem merge. Esta sessão fez **0 escritas** no GitHub e 0 commits. Reconciliar a base
(§U.9), retirar o Draft, mesclar, versionar estes relatórios em `docs/auditorias/` e ativar required
checks são autorizações separadas, que continuam não concedidas.

---

## U.11 Registro de estação e handoff

| Item | Valor |
| --- | --- |
| `<RAIZ>` desta máquina | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (`git rev-parse --show-toplevel`) |
| Escritas em estado compartilhado | **0** (só GETs na API + `git fetch`) |
| Estado da #41 antes → depois | idêntico: `open`, `draft=true`, head `108a1146d`, `updated_at 2026-12-02T18:26:16Z` — o `updated_at` inalterado é a prova de que nada foi escrito nela |
| Worktree criada | `.workspace/worktrees/i041-tree` (dentro de `<RAIZ>`), detached em `402670164d54`, `git merge --no-ff --no-commit 108a1146d`, 4 docs a `--ours` |
| Arquivos copiados para a worktree | `platform/dist` (272 arquivos, ~3 MB) — ignorado por `platform/.gitignore:2`, não entra no índice |
| Arquivos permanentes adicionados ao Git | **nenhum** |
| Mantido só em `.workspace/` | este relatório, `i041-*.log/.json/.out`, `i041-band*.sh`, `.workspace/tmp/i041/*` |
| Branches remotas após tudo | `main 402670164d54`, `codex/n003-operational-readiness 108a1146d`, `codex/ns001-hf-v11-visual-refinement fc98bb8fe`, `codex/hf006-hyperframes-production-consolidation 68761d8b4` — todas como antes |
| Checkout principal | **não modificado**; `M tools/render_local.py` e os não rastreados de outra sessão preservados; `main` local segue 201 commits atrás de `origin/main` (estado de estação, não desta tarefa) |
| Worktree nova observada no remoto | `codex/hf006-trilha-a @ fa015939` — de outra sessão, não tocada |
| Processos ao fechar | `python_vivos=0`, `ffmpeg_vivos=0`; monitores `bd8yungp9` e `b0axki3iu` encerraram sozinhos |
| Pendência de limpeza | `git merge --abort` + `git worktree remove .workspace/worktrees/i041-tree` quando a evidência não for mais necessária (nunca `rm -rf`) |

Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

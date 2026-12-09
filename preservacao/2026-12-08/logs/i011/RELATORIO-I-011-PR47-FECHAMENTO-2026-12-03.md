# OPERAÇÃO I-011 — FECHAMENTO TÉCNICO E PARECER DE INTEGRAÇÃO DA PR #47

**Data:** 2026-12-03 · **Estação:** Windows 10 x64 (10.0.26200) · **Executor:** IDE 1
**Modo:** fechamento técnico — auditoria, revalidação e preparação. **Nenhum merge, nenhuma alteração de PR, nenhum estado Draft modificado.**
**Raiz (`<RAIZ>` = `git rev-parse --show-toplevel`):** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`

**Convenção de evidência:** **[F]** fato verificado nesta operação de fechamento · **[F-I011a]** fato da primeira etapa da I-011 ainda válido (reconfirmado contra os refs atuais) · **[R]** resultado anterior reaproveitado, com origem · **[N]** teste executado nesta etapa · **[P]** pendência · **[Rec]** recomendação.
Nenhum resultado presumido é apresentado como fato.

**Documento irmão:** `RELATORIO-I-011-PR47-PREPARACAO.md` (mesma pasta) contém a trilha completa de descoberta. Este documento é o fechamento pedido pelo prompt master de 03/12 e **não** reabre o que já estava provado: revalida contra o estado atual do remoto e preenche as lacunas que ficaram.

---

## A. Estado Git

Comandos executados: `git status --short --branch`, `git remote -v`, `git worktree list --porcelain`, `git fetch origin --prune`. **[F]**

| Item | Valor | Marca |
| --- | --- | --- |
| `origin` | `https://github.com/Jonatasbottaro/marcasalao-marketing.git` (fetch e push) | **[F]** |
| `origin/main` | `ffb397add251feca7b08769727aaa9851b11d4ce` | **[F]** |
| `origin/codex/hf006-trilha-a` | `fa015939d1801b77bd0e1f08804ef79d08ef61a4` | **[F]** |
| `origin/codex/hf006-hyperframes-production-consolidation` | `68761d8b41784f0e4968ccb561c97d82f280cfc7` | **[F]** |
| `origin/codex/ns001-hf-v11-visual-refinement` | `fc98bb8fe8c2a508cc18c607b4bd101250936171` | **[F]** |
| Branch local `main` | `7f1c7ffd9…` — **0 à frente, 179 atrás** de `origin/main` | **[F]** |
| Worktrees registradas | 26 (inclui o checkout principal) | **[F]** |
| `git fetch origin --prune` | sem saída: nenhum ref mudou, nenhuma referência remota desaparecida | **[F]** |

Os quatro SHAs remotos coincidem com os declarados na seção 2 do prompt master. **[F]**

**A.1 `main` local não é referência.** O enunciado (§4) exige expressamente não usar a `main` local se ela estiver atrasada. Ela está 179 commits atrás, porque este checkout nunca foi atualizado na estação; toda a auditoria usa `origin/main`. **[F]**

**A.2 Checkout principal preservado.** `git status --short` nesta etapa devolve 8 linhas colapsadas correspondendo aos **mesmos 10 arquivos** da captura de abertura (`i011-I-status.txt`): 1 modificação `M tools/render_local.py` (de outra sessão) e 9 não rastreados (`.qoder/skills/web-design-guidelines/` ×2, `editorial-v2/` ×2, 4 arquivos em `04-legendas/`, `skills-lock.json`). A diferença de contagem é só o colapso de diretórios pelo `--short`; o conjunto é idêntico. Nenhuma operação desta etapa escreveu no checkout principal. **[F]**

**A.3 PRs fora do escopo permanecem como estavam** (REST, HTTP 200, 03/12): **#41** open/Draft base `main` head `108a1146d`, atualizada 02/12 18:26Z · **#48** closed/merged · **#50** open/Draft head `c8d56105f`, atualizada 03/12 00:08Z. Nenhuma foi tocada. **[F]**

---

## B. Main pós-#46

**B.1 O merge está no histórico.** `origin/main` é o próprio merge commit `ffb397add`: pai 1 `823d75198` (merge da #48), pai 2 `fa015939d` (head da #46), árvore `0b85d0c1a`, committer `GitHub <noreply@github.com>`. PR #46: `merged: true`, `merged_at 2026-12-03T03:18:04Z`, `merged_by Jonatasbottaro`, base `main @ f07c1c9a`, 6 arquivos/+374/−11, 4 commits. **[F]**

**B.2 A `main` não avançou depois disso.** `git log --oneline -6 origin/main` termina em `ffb397a`; não há commit posterior ao merge da #46. **[F]**

**B.3 CI no SHA exato.** `i011-checks-main.json` **[R]** (colhido nesta mesma I-011, `head_sha = ffb397add`): 2 check runs, ambos `completed`/`success` — `ubuntu-latest · render real` e `windows-latest · render real`. Isso é o esperado, não uma lacuna: a varredura dos 6 workflows da `main` nesta etapa **[F]** mostra os gatilhos reais:

| Workflow | Gatilhos | Roda em push na `main`? |
| --- | --- | --- |
| `hyperframes-validation.yml` | `pull_request`, `workflow_dispatch` | **não** |
| `local-render-validation.yml` | `push` com filtro de caminhos (`tools/**`, `platform/**`, `schemas/**`, `tenants/**`, entregas) | sim, quando os caminhos batem |
| `platform-validation.yml` | `push`/`pull_request` filtrados em `platform/**` | só com mudança em `platform/**` |
| `studio-frontend-ci.yml` | `push` filtrado em `tools/studio/**`, `tools/video_studio.py` | só com mudança nesses caminhos |
| `temporal-pilot-ci.yml` | `push` filtrado em `orchestration/temporal/**` | não neste caso |
| `video-preview.yml` | `push` em `02-reels-shorts/**/*.mp4`, `release` | não neste caso |

**B.4 Correção I-22 preservada.** O fix da #48 vive em `tools/studio_queue.py` (commit `761dff2`: 4 arquivos/+588/−92) e está na `main`: `def _reconcile_running_item` em `tools/studio_queue.py:1512`, além de `tools/tests/test_studio_queue_finalization.py` e `tools/tests/test_queue_process_restart.py` rastreados. **[F]** A árvore simulada da #47 é **byte-idêntica** à `main` nesses arquivos (`git diff --stat origin/main 7eb98aed0 -- tools/studio_queue.py tools/video_studio.py tools/run_tests.py` → vazio), portanto a #47 não tem como regredir a fila. **[F]**

**B.5 Contratos, CLI e manifests.** `test_tenant_contracts`, `test_render_hyperframes`, `test_delivery_verify`, `test_approval_cli`, `test_run_tests` e `test_workspace_doctor` estão entre os 32 módulos da banda `--fast` executada nesta operação **[N]**; o manifesto de entrega registra `adapter`/`renderer.version` (`tools/render_hyperframes.py:292-294,352`, `ADAPTER_ID = 'hyperframes'` em `:42`) **[F]**. Integridade do CLI na árvore simulada: `produce_video.py --help`, `render_hyperframes.py --help` e `run_tests.py --help` todos com `rc=0`. **[N]**

**B.6 VIDEO CLEAN na `main`.** Guardrails do tenant mantêm `audioPolicy.allowAudioTrack = false`; nenhum MP4 rastreado; narração PT-BR em TXT separado. **[F-I011a]**

**B.7 Ressalva não bloqueante.** Os documentos de contexto da `main` (`docs/contexto/ESTADO-ATUAL.md`, `PROXIMOS-PASSOS.md`, `HANDOFF.md`) **não** citam a PR #46 nem a HF-006 (contagem literal de ocorrências: 0/0/0), e `PROXIMOS-PASSOS.md:3` ainda se declara baseado em `origin/main @ f07c1c9a`. Isso é consequência do adiamento explícito registrado no corpo da #46 e da #47 ("diferidos por zona de conflito com #40/#41"), não uma regressão causada pelo merge. **[F]**

> **MAIN PÓS-#46: ESTÁVEL.** [`ffb397add`]

---

## C. Ancestralidade da PR #47

| Relação | Resultado | Marca |
| --- | --- | --- |
| `fa015939d` (head da #46) é ancestral de `origin/main`? | **sim** | **[F]** |
| `ffb397add` (merge da #46) é ancestral de `origin/main`? | **sim** (é o tip) | **[F]** |
| `merge-base(origin/main, 68761d8b4)` | `fa015939d1801b77bd0e1f08804ef79d08ef61a4` | **[F]** |
| `merge-base(origin/codex/hf006-trilha-a, 68761d8b4)` | `fa015939d1801b77bd0e1f08804ef79d08ef61a4` — **igual** | **[F]** |
| `68761d8b4` é ancestral de `origin/main`? | **não** — a #47 ainda não está na `main` | **[F]** |
| `68761d8b4` é ancestral de `codex/hf006-trilha-a`? | **não** | **[F]** |
| `68761d8b4` é ancestral de `fc98bb8fe` (head da #49)? | **sim** — a #49 está corretamente empilhada sobre a #47 | **[F]** |

A igualdade dos dois merge-bases é o resultado estrutural desta operação: o topo da base antiga da #47 tornou-se ancestral da `main`, logo `main` e `codex/hf006-trilha-a` são equivalentes como ponto de comparação para essa branch. **[F]**

---

## D. Diff incremental

**D.1 Comando por comando.**

| Comparação | Resultado |
| --- | --- |
| `git diff --shortstat origin/main...H47` | 30 arquivos, +1051/−7 |
| `git diff --shortstat origin/codex/hf006-trilha-a...H47` | 30 arquivos, +1051/−7 — **idêntico** |
| `git log --oneline origin/main..H47` | 8 commits (`a058e76 acd6da1 bf8184e 6c31866 270f902 58b3baf b92c6e1 68761d8`) |
| `git cherry origin/main H47` | 8 × `+` |
| `git diff --stat ffb397add 7eb98aed0` (árvore simulada) | 30 arquivos, +1051/−7 |
| API `pulls/47` | `changed_files: 30`, `commits: 8`, `additions: 1051`, `deletions: 7`, `mergeable: true`, `mergeable_state: clean`, `draft: true` |

Tudo **[F]**, colhido após `git fetch` desta etapa.

**D.2 Composição do diff:** 23 arquivos adicionados (`A`) + 7 modificados (`M`) + **0 deletados**. Os 21 arquivos do projeto nativo `ns001-hf-v1` estão todos como `A`, mais `tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json` (`A`) e `docs/migracao-hyperframes/HF-006-HANDOFF.md` (`A`); modificados: `.gitattributes`, `docs/migracao-hyperframes/{HF-006-RELATORIO-CONSOLIDACAO.md,README.md}`, `renderers/hyperframes/README.md`, `renderers/hyperframes/tests/security.test.mjs`, `tenants/marca-salao/guardrails.json`, `tools/tests/test_tenant_contracts.py`. **[F]**

**D.3 As perguntas obrigatórias do §7.**

| # | Pergunta | Resposta | Evidência |
| --- | --- | --- | --- |
| 1 | A composição NS-001 HF v1 aparece integralmente? | **Sim** — 21 arquivos, todos `A` | **[F]** |
| 2 | As mudanças da #46 estão sendo reaplicadas? | **Não** — `git cherry` marca os 8 commits como `+` (nenhum patch-idêntico já upstream); o conteúdo da #46 chega pelo merge-base, não pelo diff | **[F]** |
| 3 | Há alterações inesperadas? | **Não** — a árvore simulada altera exatamente os 30 arquivos do diff, nem um a mais | **[F]** |
| 4 | Os contratos da #46 continuam válidos? | **Sim** — `tools/render_hyperframes.py` e `tools/produce_video.py` não estão no diff; os testes de roteamento foram relidos na árvore simulada e a banda `--fast` passou | **[F] [N]** |
| 5 | A #47 modifica arquivos da fila? | **Não** — filtro por `video_studio\|run_tests\|render_local\|queue\|fila` no diff: vazio | **[F]** |
| 6 | O diff corresponde ao escopo declarado? | **Sim** — bate com a lista de 30 arquivos do corpo da PR | **[F]** |
| 7 | O histórico da #49 permanece compatível? | **Sim** — `H47` é ancestral de `H49`; ver §J | **[F]** |

**D.4 Sobre o aviso do enunciado.** O §7 adverte que `git diff A...B` pode arrastar mudanças históricas da #46. Aqui isso **não** ocorre, e a razão é verificável: o merge-base de `main` com `H47` é `fa015939d`, que já contém a Trilha A. Por isso o 3-dot é a comparação correta nesta situação específica. **[F]** Um diff 2-dot (`main..H47`) continua impróprio: produziria 62 arquivos com −2971 linhas falsos. **[F-I011a]**

---

## E. Recomendação de base

> **Recomendação: re-mapear a PR #47 para `main` antes de qualquer merge. Isto é pré-condição do merge, não otimização de apresentação.**

**E.1 Por quê.** A base atual é `codex/hf006-trilha-a`, ramo vivo parado em `fa015939d`. Um merge acionado nesse estado escreve o commit de merge **no ramo da Trilha A**, não na `main`. Nenhuma das 10 verificações, guardas ou gates desta auditoria seria satisfeito pelo resultado. **[F]**

**E.2 Por que é seguro.** Igualdade de merge-base (§C) ⇒ o diff comparado não muda (§D.1); 8 commits preservados, sem reescrita; 0 deleções; a #49 depende do *nome* do ramo de head da #47 (`codex/hf006-hyperframes-production-consolidation`), que a mudança de base não toca. Nenhuma das cinco condições de bloqueio do §8 se aplica: o diff continua correto, não há perda de commits, não há alteração duplicada, a #49 permanece preservada e não é preciso reescrever a branch. **[F]**

**E.3 Efeito na UI do GitHub.** Abas *Commits* (8) e *Files changed* (30 arquivos) permanecem as mesmas; muda o cabeçalho da base e o alvo declarado do merge box. **[Rec]**

**E.4 Operações previstas (não executadas nesta etapa).**

```text
PATCH /repos/Jonatasbottaro/marcasalao-marketing/pulls/47  {"base": "main"}
# depois, conferir: base.sha == ffb397add, changed_files == 30, commits == 8,
# mergeable == true, head.sha == 68761d8b41784f0e4968ccb561c97d82f280cfc7
```

**[Rec]** A autorização deve ser explícita; a restrição do §8 ("Não executar re-target da PR #47 nesta operação") foi cumprida.

---

## F. Simulação do merge

**F.1 Área isolada.** Worktree `i011-s47` sobre o commit simulado, criada a partir de `origin/main`, sem branch, sem ref, sem push. **[F-I011a]**

**F.2 Desvio do nome sugerido, com aritmética.** O §9 sugere `.workspace/worktrees/i011-pr47-final`. Nesta estação `core.longpaths` **não** está ativo (config global compartilhada — não alterada por esta operação). Com o caminho mais longo rastreado na `main` medido agora (`platform/examples/execution-packages/execution-multitrack-hub-multitrack-social-reel-example-instagram-reels-video-multitrack-social-reel-beat-plan.execution-package.json`, **170 caracteres**) e o prefixo `<RAIZ>\.workspace\worktrees\` (75), o pior caminho fica em:

| Nome de worktree | Pior caminho | Veredito |
| --- | --- | --- |
| `i011-pr47-final` (sugerido agora) | 262 | **estoura MAX_PATH** |
| `i011-pr47-sim` (sugerido antes) | 260 | **estoura** (falha real ocorrida) |
| `i010-main` | 256 | ok |
| `i011-s47` (**usada**) | 255 | ok |

A worktree existente foi reaproveitada em vez de criar um nome que falharia no checkout. **[F]**

**F.3 Revalidação contra a base atual.** `git merge-tree --write-tree origin/main 68761d8b4` devolve, nesta etapa, a árvore `14991276df3de46b752b4581111aed78128c9003` — **a mesma árvore** do commit simulado já materializado (`7eb98aed0`, pais `ffb397add` + `68761d8b4`). Como `origin/main` não avançou, a simulação e os testes feitos sobre ela continuam válidos para a base atual; reexecutá-los seria redundância. **[F]**

**F.4 Resultado da simulação.** 0 conflitos; árvore resultante altera exatamente os 30 arquivos do diff; 0 exclusões; worktree limpa (`git status --short` vazio). **[F]** Nada foi publicado: nenhum ref local ou remoto aponta para `7eb98aed0`. **[F]**

---

## G. Testes e CI

### G.1 CI da PR #47 no HEAD exato (consulta fresca à API nesta etapa)

**10 check runs, `total_count = 10`, todos `status: completed` / `conclusion: success`** sobre `68761d8b4`. **[F]** Isso reconfirma o "10/10" alegado na descrição da PR e o número relatado pela I-009/I-011a — agora contra o HEAD atual, não contra cache.

| Run | Workflow (gate) | Job Ubuntu | Job Windows |
| --- | --- | --- | --- |
| `46948707942` | Validar motor HyperFrames — evento `pull_request` | success (19:14:15Z) | success (19:21:18Z) |
| `46948707867` | Validar render local de prova — evento `pull_request` | success (19:52:45Z) | success (20:25:31Z) |
| `46947427410` | Validar render local de prova — evento `push` | success (19:56:02Z) | success (20:19:01Z) |
| `46944320548` | Validar render local de prova — `workflow_dispatch` | success (19:39:18Z) | success (20:01:31Z) |
| `46944316967` | Validar motor HyperFrames — `workflow_dispatch` | success (18:52:07Z) | success (18:59:52Z) |

**Distinção exigida pelo §11:** 10 *check runs* pertencem a **2 workflows** distintos, disparados por **3 eventos** (`pull_request`, `push`, `workflow_dispatch`), e formam **4 gates independentes** — {motor HyperFrames, render local} × {Ubuntu, Windows}. Os 5 runs foram confirmados individualmente pela API de actions nesta etapa: nomes `Validar motor HyperFrames` / `Validar render local de prova`, `head_sha = 68761d8b4` em **todos** os cinco, `status=completed`, `conclusion=success`. As repetições são a mesma verificação em eventos diferentes, não gates extras. Nenhum check está `in_progress`, `queued` ou `skipped`. **[F]**

Checks da base `codex/hf006-trilha-a` após o merge da #46: ver §B.3. **[F]**

### G.2 Testes locais na árvore simulada (`7eb98aed0`)

| Suíte | Comando | Contagens | Tempo | Marca |
| --- | --- | --- | --- | --- |
| Plataforma, banda `--fast` | `python tools/run_tests.py --fast --json` | `rc=0`, `ok=true`, **507 total / 505 pass / 0 fail / 0 error / 2 skip**, 32 módulos | 333,553 s | **[N]** |
| Segurança do adaptador (inclui G7) | `node --test renderers/hyperframes/tests/security.test.mjs` | **18/18**, `rc=0` | 338 ms | **[N]** |
| Fila I-22 (3 suítes) | ver §G.3 | **24 / 0 falhas / 0 erros / 0 skips** | 450,356 s | **[N]** |
| Contratos da #46 (produção + render local) | ver §G.4 | **58 / 0 falhas / 0 erros / 0 skips** | 515,947 s | **[N]** |

Paridade com o baseline: a mesma banda `--fast` sobre `origin/main` (`ffb397add`) na I-010 deu **507/505/0/0/2** em 328,3 s **[R]** — identidade de contagens, ou seja, a #47 não introduz falha nem skip novo. **[F]**

**G.2.1 Descoberta que obriga a execução extra.** A lista de 32 módulos do `--fast` foi inspecionada **[N]** e **não contém** `test_studio_queue`, `test_studio_queue_finalization`, `test_queue_process_restart`, `test_produce_video`, `test_video_studio` nem `test_render_local`. Esses módulos pertencem a `RENDER_MODULES` (25 módulos) em `tools/run_tests.py`. **[F]** Portanto, a aprovação do `--fast` **não** cobre a fila nem os testes de roteamento da #46, e a pergunta 11 do §17 não poderia ser respondida com ela. Foi executada uma banda dirigida, confinada à worktree de simulação.

### G.3 Suítes de fila (I-22) na árvore simulada — executadas nesta etapa

Comando: `python -m unittest discover -s tools/tests -p <modulo>.py`, worktree `i011-s47` @ `7eb98aed0`, Python 3.15.2, `PYTHONUTF8=1`, FFmpeg 9.1 portátil da estação no `PATH`. Log por suíte: `i011F-queue-<modulo>.log`. **[N]**

| Suíte | O que cobre | Resultado | Tempo |
| --- | --- | --- | --- |
| `test_studio_queue_finalization` | regressão direta do I-22: liquidação em runtime por evidência, falha estruturada em vez de sucesso, item não fica preso, worker segue adiante, reconciliação por item sem alterar vizinhos | **Ran 9 tests — OK** (rc=0) | 155,237 s |
| `test_queue_process_restart` | retomada de item após morte do processo produtor | **Ran 3 tests — OK** (rc=0) | 56,767 s |
| `test_studio_queue` | contrato da fila: esquema idempotente, snapshot congelado por versão, divergência de projeto, produtor real com rascunho inválido em uma modalidade sem bloquear as válidas | **Ran 12 tests — OK** (rc=0) | 238,352 s |

**Total: 24 testes, 0 falhas, 0 erros, 0 skips** na árvore que resulta do merge da #47. A worktree ficou limpa após a execução (`sujo_na_worktree=0`) e o run terminou às 11:06:53Z. **[N]**

### G.4 Contratos da #46 na árvore simulada

Executados depois das suítes de fila, no mesmo ambiente e na mesma worktree (`i011-s47` @ `7eb98aed0`), porque §G.2.1 provou que o `--fast` não os cobre. **[N]**

| Suíte | O que cobre | Resultado | Tempo |
| --- | --- | --- | --- |
| `test_produce_video` | os contratos criados pela Trilha A — `RendererRoutingTest` e `RendererVersionTest`: `--renderer` aceita `ffmpeg`/`hyperframes`, delegação ao adaptador, recusa de `--preset` fora do motor FFmpeg, versionamento do renderizador no manifesto | **Ran 25 tests — OK** (rc=0) | 237,421 s |
| `test_render_local` | o render local de prova que espelha os jobs `Validar render local de prova` da CI | **Ran 33 tests — OK** (rc=0) | 278,526 s |

**G.4.1 Resultado consolidado da banda dirigida.** Execução iniciada 11:07:13Z e encerrada 11:15:51Z sobre `7eb98aed07583a0addae4d342d7b1b5958076f63`, Python 3.15.2, `PYTHONUTF8=1`, FFmpeg 9.1 portátil da estação. Logs: `i011F-test_produce_video.log`, `i011F-test_render_local.log`. **[N]**

- `test_produce_video` — **25 testes, 0 falhas, 0 erros, 0 skips** (237,421 s).
- `test_render_local` — **33 testes, 0 falhas, 0 erros, 0 skips** (278,526 s). A contagem bate com os 33 `def test_` declarados em `tools/tests/test_render_local.py` no mesmo commit, ou seja, nenhuma suíte foi executada parcialmente. **[F]**
- Linhas `Erro: entrada invalida (ASSET_PATH_INVALID: ../fora-da-raiz.png)` e semelhantes aparecem **dentro** do stdout da suíte: são as saídas esperadas dos testes de caminho negativo (asset fora da raiz, asset corrompido, falha de render com entrega anterior preservada, disputa de lock). O veredicto é o bloco `Ran 33 tests … OK` com `rc=0`, não essas linhas. **[F]**
- Ao terminar, a worktree de simulação voltou a **0 arquivos rastreados modificados** (`git status --short` vazio em `i011-s47`), portanto os testes não deixaram estado na árvore. **[N]**

Somando as bandas dirigidas desta etapa: **24 (fila) + 25 (produção) + 33 (render local) = 82 testes, 0 falhas, 0 erros, 0 skips** na árvore que resulta do merge da #47. **[N]**

**Paridade com a CI:** os mesmos `test_produce_video`/`test_render_local` são o conteúdo dos workflows `Validar render local de prova` (Ubuntu + Windows) que a §G.1 mostra verdes no HEAD `68761d8b4`; a execução local no Windows desta estação confirma o lado Windows sobre a árvore **já integrada à main**, que a CI da PR não cobre sozinha. **[F]**

Complemento textual **[F]**: a leitura de `tools/produce_video.py:607,618-625,570-571` e `tools/render_hyperframes.py:42,292-294,352` já provava o roteamento por inspeção de código (§H/7 e §H/8); esta banda prova o mesmo comportamento executado.

### G.5 Cobertura real das bandas (achado metodológico — registrado separadamente como OB-1)

A inspeção de `tools/run_tests.py` **[F]** e da lista de 32 módulos do JSON do `--fast` **[N]** estabelece o seguinte, que vale para as próximas operações:

- `--fast` (32 módulos) = contratos, tenants, segurança estática do adaptador, manifests, doctor. **Não** inclui fila nem produção de vídeo.
- `--render` (25 módulos) = inclui `test_studio_queue`, `test_studio_queue_finalization`, `test_queue_process_restart`, `test_produce_video`, `test_render_local`, `test_video_studio`, `test_campaign_studio_e2e`.
- Consequência: um `--fast` verde **não** autoriza afirmar que "a fila está aprovada". Foi por isso que §G.3/§G.4 existem. **[Rec]** A proposta de required checks da I-006 (4 gates) permanece compatível com essa separação.

---

## H. Segurança HyperFrames

Executado sobre a árvore simulada na primeira etapa da I-011 (`i011-D-*.log`), com revalidação estrutural nesta etapa. **[N] [F]**

| # | Verificação (§10) | Resultado | Evidência |
| --- | --- | --- | --- |
| 1 | Projeto permitido pela allowlist | **Passa** — hash real recomputado na árvore = `05f2d153a862a6a38c4ff425997b8d9d554c2df481e6bd4e332a3dea813f25e1`, `fileCount: 21`, presente em `tenants/marca-salao/guardrails.json` → `hyperframes.nativeProjectSha256Allowlist`; escopo `nativeProjectScope = "internal-draft"` | **[N]** |
| 2 | Identidade Marca Salão preservada | **Passa** — proveniência `campaignId: ns-001-p001-marca-salao-v291`, conteúdo editorial v2.9.1 reaproveitado sem reescrita; QA de frames sem termos vetados | **[N] [R]** |
| 3 | Nenhum asset remoto não autorizado | **Passa** — 0 URLs `http(s)` em HTML e 0 em sidecar JSON; 3 referências locais de vendor (woff2/js) | **[N]** |
| 4 | Arquivos vendor com bytes canônicos | **Passa** — `vendor/gsap.min.js` + 2 woff2 + licença rastreados; blob estável entre estações | **[N]** |
| 5 | Regras `.gitattributes` corretas | **Passa** — `renderers/hyperframes/compositions/marca-salao/ns001-hf-v1/vendor/*.js -text` presente, com justificativa ACH-01 | **[F]** |
| 6 | G7 passa | **Passa** — `security.test.mjs` 18/18 na árvore simulada; CI/ubuntu e CI/windows verdes no HEAD exato | **[N] [F]** |
| 7 | HyperFrames é realmente o motor | **Passa** — `--renderer` aceita `('ffmpeg','hyperframes')` (`tools/produce_video.py:607`) e delega (`:618-625`); `ADAPTER_ID = 'hyperframes'` (`tools/render_hyperframes.py:42`) gravado no manifesto (`:292-294,352`) | **[N]** |
| 8 | Nenhum fallback silencioso | **Passa** — queda de motor é sempre recusada ou registrada (ex.: `--preset` exclusivo do FFmpeg, erro explícito em `:570-571`); coerente com a cláusula 7 de `MKT-VIDEO-003` ("Fallback nunca é silencioso") | **[N] [F]** |
| 9 | VIDEO CLEAN válido | ver §I | **[N]** |
| 10 | Nenhum contrato quebrado | **Passa** — banda `--fast` 505/507 com 0 falhas (inclui `test_tenant_contracts`, `test_render_hyperframes`, `test_delivery_verify`); `tools/run_tests.py --help`/CLIs com `rc=0` | **[N]** |

Extras **[F]**: `audioPolicy.allowAudioTrack = false` no guardrail; `hyperframes@0.9.103` pinado em `renderers/hyperframes/package.json:10` — nenhuma atualização de dependência; `release_check.py` e `workspace_doctor` continuam vermelhos por `MIDIA_ORFA` de **outras** operações no checkout principal, estado de estação já documentado na HF-006 e na I-006, não regressão desta PR.

---

## I. VIDEO CLEAN

| Item | Medição | Marca |
| --- | --- | --- |
| Master HF v1 de referência | `ba79633b9f5dd558…` exigido pelo briefing; encontrado **byte a byte** em dois arquivos locais independentes: `.workspace/tmp/hf007/gallery/v1.mp4` e `.workspace/logs/i004/e2e/golden-hf.mp4` — ambos 1.982.232 B, `h264 1080×1920 660` quadros, **`faixas_de_audio = 0`** | **[N]** |
| Master HF v1.1 (pertence à #49) | `74176ab1e700e511…`, 959.411 B, **0 faixas de áudio** | **[N]** |
| Render novo | **não executado** — dois arquivos existentes já provam a referência no mesmo código; o §11 do enunciado manda não repetir renders caros por mais evidência | **[F]** |
| Política no repositório | `audioPolicy.allowAudioTrack = false`; 0 ocorrências de `<audio`, `<video`, `.srt`, `requireSrt` nas composições; nenhum MP4 rastreado | **[N] [F]** |
| Narração | PT-BR em TXT separado (`narration-pt-br.txt` versionado), pronta para ferramenta externa | **[F]** |

**Conclusão §I:** a política `MKT-VIDEO-002` está preservada na árvore resultante do merge. **[F]**

---

## J. Compatibilidade com a PR #49

**J.1 Estado atual (API fresca, 03/12).** #49: aberta, **Draft**, base `codex/hf006-hyperframes-production-consolidation @ 68761d8b4`, head `fc98bb8fe`, 28 arquivos/+1336/−1, 12 commits, `mergeable_state: clean`, 0 reviews, 1 comentário. CI: **6 check runs, todos success** (runs `47017267414` motor HF ubuntu+windows; `47017267400` render real ubuntu+windows; `47017259270` render real ubuntu+windows), entre 02:08Z e 03:18Z de 03/12. **[F]** A CI vermelha registrada na HF-006 (allowlist com 4 hashes contra teste de 3) foi resolvida na própria #49 e não se reproduz no HEAD atual. **[F]**

**J.1.1 Revalidação final às 11:20Z** (depois das 8 min de testes dirigidos, para descartar deriva durante a etapa): `git fetch origin --prune` silencioso e os quatro refs seguem `main ffb397add` · `trilha-a fa015939d` · `H47 68761d8b4` · `H49 fc98bb8fe`. #47 continua `open`/`draft=true`/`mergeable_state=clean`, 30 arquivos/+1051/−7, 8 commits, `updated_at 2026-12-02T20:27:44Z` (imutada). #49 continua `open`/`draft=true`/`clean`, base `…production-consolidation @ 68761d8b4`, head `fc98bb8fe`, 28 arquivos/+1336/−1, 12 commits, **6/6 check runs `completed`/`success`** (2 gates × Ubuntu/Windows, entre 02:08Z e 03:18Z), 1 comentário de bot de 02/12 e nenhum evento de conteúdo depois de 02:07:44Z. O `updated_at` da #49 passou a `2026-12-03T10:27:25Z` **sem** commit, sem comentário e sem review associado — compatível com recomputação interna de mergeabilidade depois do merge da #46, não com deriva de branch. **[F]**

**J.2 Integridade das composições.** `ns001-hf-v1`: 21 arquivos tanto na árvore pós-#47 quanto em `fc98bb8fe` — a #49 **não** altera a v1. `ns001-hf-v11`: 22 arquivos em `fc98bb8fe`, 0 na `main` — chega só com a #49. Allowlist: `main` = 2 hashes, `H47` = 3, pós-merge-simulado = 3, `H49` = 4. **Nenhum hash anterior é perdido em nenhuma etapa.** **[F]**

**J.3 Resposta à pergunta principal do §12.** *Depois da futura integração da #47, a #49 poderá ser apontada para `main` sem rebase ou perda de histórico?* **Sim** — e **somente depois** do merge. Prova executada sobre a árvore simulada como "main futura":

| Comparação | merge-base | Diff 3-dot |
| --- | --- | --- |
| `main` hoje × `H49` | `fa015939d` | **55 arquivos, +2386/−7** ← englobaria a #47 inteira |
| `H47` × `H49` (base atual) | `68761d8b4` | 28 arquivos, +1336/−1 |
| main-futura (`7eb98aed0`) × `H49` | **`68761d8b4`** | 28 arquivos, +1336/−1 — **inalterado** |

`git merge-tree --write-tree 7eb98aed0 fc98bb8fe` → `rc=0`, árvore `8086de8c9542b54ccdbe06f43a0654a72c3ba69c`, **sem conflitos**. **[F]**

**J.4 Procedimento seguro para a #49 (apresentado, não executado).**

1. Aguardar o merge da #47 e obter o novo `origin/main` (`git fetch origin`).
2. Confirmar `git merge-base origin/main fc98bb8fe == 68761d8b4…`. Se for esse o caso, nenhuma reescrita é necessária.
3. Só então `PATCH /repos/…/pulls/49 {"base":"main"}` e reconfirmar 28 arquivos/+1336/−1/12 commits.
4. **Não** re-mapear a #49 agora: com a base atual o diff 3-dot contra `main` passa a 55 arquivos, o que infla a revisão e mistura as duas trilhas.
5. **Não** rebasar, **não** fazer squash, **não** apagar o ramo da #47 antes de a #49 ser integrada.

**[Rec]**

---

## K. Governança

**K.1 Regras de proteção da `main`** (REST HTTP 200 nesta etapa — o 401 da primeira etapa era transitório de autenticação, não mudança de política): `required_status_checks = null`, `required_pull_request_reviews = null`, `restrictions = null`, `required_signatures = false`, `required_linear_history = false`, `allow_force_pushes = false`, `allow_deletions = false`, `required_conversation_resolution = false`, `enforce_admins = true`; `rulesets = []`. **[F]**

**K.2 Consequências úteis.** `delete_branch_on_merge = false` **e** `allow_deletions = false`: o merge da #47 não elimina nem permite eliminar `codex/hf006-hyperframes-production-consolidation`, que é a base da #49. A dependência da pilha está protegida pela própria configuração. **[F]** Métodos: `allow_merge_commit = true` (usar), `allow_squash_merge`/`allow_rebase_merge = true` (não usar), `allow_auto_merge = false`. **[F]**

**K.3 Ausência de bloqueio não é prova de segurança.** Como não há required checks nem revisão obrigatória, nada impede um merge por API — o controle é o titular. Nenhum merge foi tentado nesta etapa. **[F]** Referência empírica: #46 e #49 têm **0 reviews**; a #46 foi mesclada sem aprovação formal, o que descreve a prática real do repositório, não uma autorização implícita. **[F]**

**K.4 Conteúdo ainda não aprovado.** A composição NS-001 HF v1 está sob escopo `internal-draft`. Gates verdes de CI **não** aprovam a peça visual nem comercialmente, e não autorizam publicação ou agendamento. A decisão de conteúdo da #49 registra aprovação do titular em 02/12/2026 **para a v1.1**, com a cena 3 adiada para a v1.2; isso não converte a v1 em master comercial. **[F]**

**K.5 Duas autorizações distintas** (redação literal, §13 e §17):

> **A — preparar a PR:** "Autorizo re-mapear a base da PR #47 para `main` e retirar seu estado Draft, mantendo o HEAD em `68761d8b41784f0e4968ccb561c97d82f280cfc7`, sem rebase, sem squash e sem alterar arquivos da IDE 2."

> **B — integrar:** "Autorizo integrar a PR #47 à `main` por merge commit, com pin do HEAD `68761d8b41784f0e4968ccb561c97d82f280cfc7`, exclusivamente `merge_method: merge`, preservando `codex/hf006-hyperframes-production-consolidation`, e validando a `main` após o merge. Não autorizo merges das PRs #41, #49 ou #50, nem publicar ou agendar campanhas."

**[Rec]** A é pré-condição de B. Um teste verde não substitui nenhuma das duas.

---

## L. Riscos

| # | Risco | Severidade | Mitigação |
| --- | --- | --- | --- |
| 1 | Merge sem re-target escreve no ramo da Trilha A em vez da `main` | **P0** | §E: re-target primeiro; conferir `base.sha == ffb397add` antes do merge |
| 2 | Interpretar gates verdes como aprovação da campanha NS-001 | P1 | §K.4: escopo `internal-draft` declarado no merge e nos guardrails |
| 3 | Re-mapear a #49 antes do merge da #47 | P1 | §J.3/J.4: diff inflaria para 55 arquivos/+2386 |
| 4 | Squash ou rebase da #47 destrói a base da #49 | P1 | §K.2: usar apenas `merge_method: merge`; branch não deletável pela API |
| 5 | Usar a `main` local (179 atrás) como referência | P2 | §A.1: todas as medições usam refs remotos pós-fetch |
| 6 | Diff 2-dot como prova de conteúdo | P2 | §D.4: 3-dot + merge-tree + cherry |
| 7 | Nome de worktree estourar MAX_PATH nesta estação | P3 | §F.2: nomes curtos; não alterar `core.longpaths` global |
| 8 | `ArchivesGuard` vacuo dentro de worktree (`filesBefore: 0`) | P2 | Blindagem manual dos masters já registrada na I-006; nenhuma mídia alterada na simulação |
| 9 | Docs de contexto desatualizados após o merge | P3 | §B.7: atualização diferida por zona de conflito #40/#41 — passo 11 do prontuário |
| 10 | API 401 intermitente no meio de uma operação de merge | P2 | Conferir via conector MCP se REST falhar; nunca assumir sucesso por ausência de resposta |
| 11 | Evidência HF-007 fora do Git | P3 | §G/H: a revisão visual da v1.1 está versionada na #49 em `docs/homologacao/n004/`; não existe documento `HF-007-*` em nenhum ref **[F]** |

---

## M. Prontuário de integração (bloqueado — não executar sem autorização)

1. **Repositório:** `Jonatasbottaro/marcasalao-marketing`. **[F]**
2. **PR:** #47. **[F]**
3. **SHA completo esperado do HEAD:** `68761d8b41784f0e4968ccb561c97d82f280cfc7` (o `sha` no corpo do merge faz a chamada falhar se a branch tiver derivado). **[Rec]**
4. **Base esperada no momento do merge:** `main` @ `ffb397add251feca7b08769727aaa9851b11d4ce` (se `origin/main` tiver avançado, revalidar merge-base e diff antes). **[Rec]**
5. **Checks:** 10/10 success no HEAD exato (§G.1), reconfirmados imediatamente antes do merge. Evidência local correspondente na árvore **pós-merge**: `--fast` 505/507 com 0 falhas + 82 testes dirigidos (fila 24, produção 25, render local 33) com 0 falhas, 0 erros, 0 skips (§G.2–§G.4). **[F] [N]**
6. **Simulação:** merge commit limpo, árvore `14991276df3…`, 0 conflitos, 0 deleções, 30 arquivos (§F). **[F]**
7. **Condições de aprovação:** §K.5 (autorizações A e B), §E (base corrigida) e reconhecimento do §K.4 (`internal-draft`). **[Rec]**
8. **Retirada do Draft:** GraphQL `markPullRequestReadyForReview` — **não** `PATCH {"draft": false}`, comprovadamente no-op na I-010 (`i010-draft-off.json`). **[Rec]**
9. **Merge:** `PUT /repos/Jonatasbottaro/marcasalao-marketing/pulls/47/merge` com `{"sha":"68761d8b41784f0e4968ccb561c97d82f280cfc7","merge_method":"merge"}`. **[Rec]**
10. **Preservar a branch:** nada a fazer — `delete_branch_on_merge = false`; não chamar nenhuma API de exclusão. **[F]**
11. **Validação pós-merge:** `git fetch origin`; conferir `origin/main` novo, dois pais (`ffb397add` + `68761d8b4`), `merged_at`, e a CI do commit resultante — `local-render-validation` rodará nos 2 SOs porque o merge toca `tools/**` e `tenants/**` (74–97 min nos runs históricos da própria #47). **[F] [Rec]**
12. **Preparar a #49:** só depois do passo 11, seguir §J.4. **[Rec]**

---

## N. Processos e limpeza

Inventário desta etapa (§15). **[F]** — detalhes de contagem no §O.

- **Worktrees:** 26 registradas; 0 criadas e **0 removidas** nesta etapa. As da IDE 2 (`hf004`, `hf005`, `hf006`, `i009-tree`) e as de operações anteriores permanecem. **[F]**
- **Reparse points:** varridos na primeira etapa da I-011 na worktree de simulação: 0 junctions/symlinks. **Nenhum `robocopy`** foi usado em nenhum momento; nenhuma limpeza recursiva manual. **[F-I011a]**
- **Portas:** nenhum socket de escuta aberto por esta etapa; a banda de testes sobe servidores locais efêmeros que se encerram com o processo. **[N]**
- **Watchers:** nenhum `tail -F` novo iniciado. A fila de testes foi executada com condição de término explícita (loop `for` sobre 3 módulos) e sem monitoração infinita. **[F]**
- **Processos vivos ao fechar:** 0 `python`/`ffmpeg`/`tail` na recontagem das 11:16:30Z, após a banda dirigida ter terminado às 11:15:51Z. Nenhum processo foi encerrado por nome. Ver §O.8. **[N]**
- **Precisão sobre `.workspace/` versionado.** `git ls-tree origin/main` mostra **19 arquivos rastreados** sob `.workspace/devlogs/` (`etapa5-agente*.md`, `etapa6-agente*.md`), adicionados pelos commits históricos `d284efa` e `8fc7cef` — anteriores à redação portável da regra de armazenamento. Não foram criados por esta operação, e a **#47 não toca nenhum caminho sob `.workspace/`** (`git diff --name-only origin/main 7eb98aed0 | grep '^\.workspace/'` → vazio). O conteúdo desta I-011 permanece fora do Git porque `.workspace/` está em `<RAIZ>/.git/info/exclude:7`. **[F]** **[P]** Se o titular quiser, esses 19 devlogs merecem decisão própria (migrar para o diretório versionado correto ou deixar de rastrear) — fora do escopo desta operação. Registrada como observação separada **OB-2**.

---

## O. Handoff

Itens exigidos pela seção "Handoff obrigatório" de `AGENTS.md`, relativos a **esta etapa de fechamento** (a etapa de preparação tem handoff próprio no documento irmão).

**O.1 Raiz do projeto usada.** `git rev-parse --show-toplevel` → `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`. Mesmo valor na abertura e ao fechar; nenhum comando desta etapa usou outra raiz. **[F]**

**O.2 Diretórios auxiliares criados.** Nenhum diretório novo foi criado nesta etapa. Os usados já existiam, ambos sob `<RAIZ>`:

| Diretório | Uso nesta etapa |
| --- | --- |
| `.workspace/logs/i011/` | evidências, scripts de execução e este relatório |
| `.workspace/worktrees/i011-s47/` | árvore simulada `7eb98aed0` onde as suítes rodaram |

**O.3 Arquivos permanentes adicionados ao Git.** **Nenhum.** Nenhum `git add`, nenhum commit, nenhum push, nenhuma branch criada. O relatório e as evidências vivem só em `.workspace/` porque são material de auditoria de estação; a versão permanente em `docs/auditorias/` continua pendente (herança documental declarada em §L e no inventário de tarefas). **[F]**

**O.4 Arquivos mantidos somente em `.workspace/`.** Nesta etapa: `RELATORIO-I-011-PR47-FECHAMENTO-2026-12-03.md`, os scripts `i011F-queue.sh` e `i011F-produce.sh` e os 5 logs `i011F-*.log` das suítes (7 arquivos `i011F-*` ao todo). A pasta de evidências acumulou **51 arquivos** ao fechar, todos abaixo de `.workspace/logs/i011/` e nenhum rastreado pelo Git. **[F]**

**O.5 Worktrees criadas e removidas.** **0 criadas, 0 removidas** nesta etapa — 26 continuam registradas. A `i011-s47` (detached em `7eb98aed0`, commit de simulação não referenciado por nenhum ref) foi mantida de propósito: ela é a árvore onde §G/§H/§I foram reproduzidos, e a remoção é decisão do titular. Se autorizada, o único procedimento admitido é `git worktree remove "<RAIZ>/.workspace/worktrees/i011-s47" --force` seguido de `git worktree prune` — nunca `rm -rf`, porque o commit vive no `.git` do repositório principal. **[F]** **[Rec]**

**O.6 Ferramentas portáteis usadas.** FFmpeg/FFprobe 9.1 já existentes em `<RAIZ>/.workspace/tools/ffmpeg/` (sem subpasta `bin/`), expostas apenas ao `PATH` do processo dos testes; nenhum download, nenhuma instalação global, nenhuma alteração permanente de variável do sistema. Python 3.15.2, Node v26.13.1, git 2.52.0.windows.1 da estação. **[F]**

**O.7 Temporários removidos.** Nenhum removido. `AGENTS.md` manda preservar apenas o que for necessário, e aqui todo o `i011F-*` é evidência citada neste relatório; a pasta é local e não afeta o Git. Nada de `node_modules`, `dist`, tarball ou download foi produzido por esta etapa. **[F]**

**O.8 Processos, portas e watchers ao fechar.** A banda dirigida (§G.4) terminou às **11:15:51Z**. Recontagem às 11:16:30Z: **0 processos** `python.exe`, `ffmpeg.exe` ou `tail` vivos; **0 sockets em escuta** na faixa 8000–9100; só permanecem os PID `node.exe`/`node_repl.exe`/`bash.exe` do próprio harness da sessão. Nenhum `tail -F` ou watcher foi iniciado; as duas execuções longas usaram condição explícita de término (loop `for` sobre a lista de módulos, no máximo um `ffmpeg` filho por teste). Nenhum processo foi encerrado por nome, e nenhum precisou ser encerrado. **[N]** **[F]**

**O.9 `git status --short --branch` ao fechar.**

```
## main...origin/main [behind 179]
 M tools/render_local.py
?? .qoder/
?? 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/
?? 04-legendas/ns001_roteiro_001_v21_studio_bella.srt
?? 04-legendas/ns001_roteiro_001_v21_studio_bella_narracao.txt
?? 04-legendas/ns001_roteiro_001_v2_studio_bella.srt
?? 04-legendas/ns001_roteiro_001_v2_studio_bella_narracao.txt
?? skills-lock.json
```

Identico à captura de abertura (`i011-I-status.txt`): 8 linhas colapsadas = **10 arquivos** (1 modificação de outra sessão + 9 não rastreados), verificados por expansão direta (`find` → 2 + 2 + 4 + 1). A `main` local continua 179 atrás e não foi atualizada; nada foi commitado, staging vazio. **[F]**

**O.10 Exceções declaradas (obrigatório, não omitido).** Três classes de arquivo fora de `<RAIZ>` existem nesta etapa, todas criadas pelo harness e nenhuma por comando desta auditoria:

1. `C:/Users/Usuario/.qoder/tmp/C--Users-Usuario-Documents-GitHub-marcasalao-marketing/attachments/3c1c8274-…/1d45c389-…txt` — o prompt master recebido como anexo; **somente lido**.
2. `C:/Users/Usuario/AppData/Local/Temp/qoder-cli/C--Users-Usuario-Documents-GitHub-marcasalao-marketing/3c1c8274-…/tasks/*.output` — stdout das tarefas em segundo plano que a ferramenta de Bash gera por conta própria (`b1cfyiqka`, `bbw6pea2u`, `b8tzj6osf`, `bdqq3wezo`). Redirecionar isso exigiria mudar variáveis globais do sistema, o que a própria regra de armazenamento proíbe; as evidências canônicas foram gravadas em `.workspace/logs/i011/`, e estas cópias são redundantes.
3. `C:/Users/Usuario/.qoder/…` (memória e cache de plugins do aplicativo) — gestão do Qoder, fora do escopo do projeto.

**Confirmação textual:** Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`, exceto as três classes de artefatos do harness listadas em O.10, que esta auditoria não escreveu nem copiou para lá.

---

## Observações separadas (registradas por pedido explícito, sem ação nesta operação)

Duas constatações saem do parecer de integração da #47 e são registradas aqui **separadamente**, porque nenhuma delas é bloqueio da PR nem foi autorizada qualquer limpeza ou correção correspondente.

**OB-1 — Lacuna de cobertura da banda `--fast`.** `tools/run_tests.py` define duas bandas mutuamente exclusivas por módulo: `FAST_MODULES` tem **32** módulos e `RENDER_MODULES` tem **25**; os módulos `test_studio_queue`, `test_studio_queue_finalization`, `test_queue_process_restart`, `test_produce_video`, `test_render_local`, `test_video_studio` e `test_campaign_studio_e2e` pertencem **só** à banda `--render` **[F]** (confirmado pela inspeção da lista JSON de 32 nomes produzida nesta etapa **[N]**). Consequência prática para o projeto: um `--fast` verde **não** certifica a fila nem o roteamento do renderizador, portanto não certifica que o I-22 continua corrigido. Foi por isso que §G.3/§G.4 existem e executaram 82 testes dirigidos em vez de confiar no `--fast`. **[Rec]** Se os 4 required checks propostos na I-006 forem ativados algum dia, a definição de cada gate precisa dizer qual banda executa; "testes verdes" sem nomear a banda é ambíguo. **Nada foi alterado** em `tools/run_tests.py`, nos workflows ou na configuração de proteção.

**OB-2 — 19 caminhos rastreados sob `.workspace/`.** `git ls-tree -r --name-only origin/main | grep '^\.workspace/'` devolve **19 arquivos** versionados em `.workspace/devlogs/` (`etapa5-agente*.md`, `etapa6-agente*.md`), trazidos pelos commits históricos `d284efa` e `8fc7cef` — anteriores à redação portável da regra de armazenamento de 12/11/2026, que define `.workspace/` como área **não** rastreada. **[F]** Impacto nesta operação: nenhum — a #47 não toca caminho algum sob `.workspace/` (`git diff --name-only origin/main 7eb98aed0 | grep '^\.workspace/'` → vazio **[F]**), e o conteúdo desta I-011 permanece fora do Git via `<RAIZ>/.git/info/exclude:7`. **[P]** Decisão pendente do titular, fora do escopo da I-011: migrar esses 19 devlogs para o diretório versionado correto (provavelmente `docs/contexto/` ou `docs/auditorias/`) ou deixá-los de rastrear. **Nenhuma limpeza, remoção ou `git rm` foi executado**, conforme pedido.

---

## P. Parecer final

| # | Pergunta | Resposta |
| --- | --- | --- |
| 1 | A `main` está estável após a #46? | **Sim — MAIN ESTÁVEL.** §B |
| 2 | O merge da #46 foi confirmado no histórico? | **Sim.** `origin/main == ffb397add`, pais `823d75198` + `fa015939d`, `merged_at 2026-12-03T03:18:04Z`. §B.1 |
| 3 | O HEAD atual da #47 continua o esperado? | **Sim.** `68761d8b41784f0e4968ccb561c97d82f280cfc7`, remoto e API concordam. §A, §G.1 |
| 4 | O diff incremental está correto? | **Sim.** 30 arquivos/+1051/−7, 23 A + 7 M + 0 D, igual contra a base antiga e contra a `main`. §D |
| 5 | A base deve ser alterada para `main`? | **Sim, e antes do merge — é pré-condição.** §E |
| 6 | A simulação de merge está limpa? | **Sim.** 0 conflitos, árvore `14991276df3…` reconfirmada agora, 0 deleções. §F |
| 7 | Os contratos continuam válidos? | **Sim.** 505/507 no `--fast` da árvore simulada (0 falhas, paridade com a `main`), mais **82 testes dirigidos**: fila 24/24 (§G.3) + `test_produce_video` 25/25 e `test_render_local` 33/33 (§G.4). Total 0 falhas, 0 erros, 0 skips. |
| 8 | Os guardrails passaram? | **Sim.** allowlist contém o hash recomputado, escopo `internal-draft`, `allowAudioTrack = false`, `.gitattributes -text`. §H |
| 9 | O G7 passou em Windows e Ubuntu? | **Sim.** jobs `windows-latest · HyperFrames 0.9.103` e `ubuntu-latest · HyperFrames 0.9.103` success no HEAD exato, e 18/18 local no Windows. §G.1, §H/6 |
| 10 | A política VIDEO CLEAN está preservada? | **Sim.** master `ba79633b…` confirmado byte a byte com 0 faixas de áudio, sem novo render. §I |
| 11 | Os testes da fila continuam aprovados? | **Sim.** 24 testes nas 3 suítes (`test_studio_queue_finalization` 9, `test_queue_process_restart` 3, `test_studio_queue` 12), 0 falhas, executados na árvore pós-merge — e **só** essa banda dirigida os prova, porque o `--fast` não inclui a fila (OB-1). A correção do I-22 está byte-idêntica entre `main` e a árvore simulada. §G.3, §B.4 |
| 12 | A PR #49 continua íntegra? | **Sim.** Draft intocado, 6/6 verdes, v1 com 21 arquivos, allowlist aditiva 2→3→4, merge com a main-futura sem conflitos. §J |
| 13 | Há bloqueios técnicos? | **Não há bloqueio técnico de conteúdo.** Há **bloqueio de procedimento**: sem re-target, o merge vai para o ramo errado; e sem as autorizações A/B nada pode ser executado. §E, §K |
| 14 | Recomendação final | Integrar a #47 **depois** de re-mapeá-la para `main`, por merge commit com pin, preservando o ramo; depois re-mapear a #49. |
| 15 | Autorização exata necessária | As duas decisões literais de §K.5 (A: re-target + Ready for Review; B: merge com pin). |

> ## **PR #47: GO COM RESSALVAS**

Condições: **(1)** re-target para `main` antes do merge (bloqueante técnico); **(2)** reconhecer que NS-001 HF v1 continua `internal-draft` — integrar não aprova a campanha nem autoriza publicar (bloqueante de negócio); **(3)** após o merge, aguardar os gates `render real` na `main` e só então preparar a #49 (não impeditivo).

Nada foi executado além de leitura, simulação isolada e testes dirigidos dentro da worktree: nenhum merge, nenhuma mudança de base, nenhum estado Draft alterado, nenhum push, nenhuma publicação ou agendamento, nenhuma nova composição, nenhuma alteração de dependência, nenhuma limpeza. As revalidações das 11:16Z–11:20Z (refs, PRs #47/#49, processos, status do checkout) confirmam que nada derivou durante a etapa.

**Encerramento:** operação I-011 concluída em 2026-12-03 às 11:20Z. A decisão subsequente é do titular — autorizações **A** (re-target + Ready for Review) e **B** (merge com pin) de §K.5, nesta ordem.

---

## Q. Execução da Etapa A (autorização do titular, 03/12 11:27Z)

Texto autorizado: alterar a base da #47 para `main`, retirar o Draft, preservar o HEAD, sem rebase/squash/force-push/alteração de código, reconfirmar diff/ancestralidade/mergeabilidade/checks, conferir proteção e aprovações, confirmar a integridade da #49 e **não** executar merge.

**Q.1 Pré-flight (11:27:31Z).** `git fetch origin --prune` silencioso; refs `main ffb397add`, `trilha-a fa015939d`, `H47 68761d8b4`, `H49 fc98bb8fe` idênticos ao parecer. #47 ainda `open`/`draft=true`/`clean`, 30 arquivos/+1051/−7, `node_id PR_kwDOU4Bepc8AAAABTnUbXQ`. Proteção da `main` reconsultada: `required_status_checks`/`required_pull_request_reviews`/`restrictions` = `null`, `required_signatures` desativado, `allow_force_pushes` e `allow_deletions` desativados, `enforce_admins` ativado, `rulesets = []`. `git merge-tree --write-tree origin/main H47` → `14991276df3…`. **[F]**

**Q.2 Escritas executadas (as únicas desta operação).** **[N]**

| # | Chamada | Horário | HTTP | Resultado |
| --- | --- | --- | --- | --- |
| 1 | `PATCH /repos/Jonatasbottaro/marcasalao-marketing/pulls/47` com `{"base":"main"}` | 11:27:43Z | 200 | base passou a `main @ ffb397add251feca7b08769727aaa9851b11d4ce` |
| 2 | GraphQL `markPullRequestReadyForReview(pullRequestId: PR_kwDOU4Bepc8AAAABTnUbXQ)` | 11:27:52Z | 200 | `isDraft: false`, `baseRef: main`, `headRefOid: 68761d8b4…` |

Nenhum outro endpoint de escrita foi chamado. Nenhuma ref foi movida, criada ou apagada; nenhum arquivo alterado; nenhum merge.

**Q.3 Revalidação (11:28Z–11:30Z).** **[F]**

- **#47:** `state=open`, `draft=false`, `mergeable=true`/`clean`, base `main @ ffb397add`, **head `68761d8b41784f0e4968ccb561c97d82f280cfc7` intacto**, 30 arquivos / +1051 / −7 / 8 commits. `merge_commit_sha = b36eec96ea49633a93d7b8513f2e69fd8fde29e1` — que é o merge de teste do próprio GitHub (`refs/pull/47/merge`), **não** um merge na `main`.
- **Prova independentemente a tese de "re-target é metadado":** `refs/pull/47/merge` tem **árvore `14991276df3de46b752b4581111aed78128c9003`**, byte-idêntica à da simulação local da §F.3, e pais exatamente `ffb397add` + `68761d8b4`. GitHub e estação calcularam o mesmo resultado de merge.
- **Ancestralidade:** `merge-base(main, H47) == merge-base(trilha-a, H47) == fa015939d`. Diff 3-dot contra `main` e contra a base antiga **idênticos** (30 linhas, `diff -q` → IDENTICOS), composição **23 A + 7 M + 0 D**. `git cherry origin/main H47` → 8 sinais `+`, nenhum `-`: **nenhum commit da #46 foi reaplicado**.
- **Checks no HEAD exato:** `total_count` subiu de 10 para **11** porque o evento `ready_for_review` criou um check-run do bot **CodeRabbit** com `status=completed`, `conclusion=**skipped**`. Tratado como **não-sucesso**, conforme a regra de não contar `skipped` como aprovado: ele **não** é gate — os 4 gates continuam os 10 check-runs `{motor HyperFrames, render real} × {Ubuntu, Windows}` todos `success` de 12-02 sobre `68761d8b4`, e permanecem válidos porque o HEAD não mudou. Nenhuma verificação nova foi disparada pela troca de base. **[Rec]** Se o titular quiser um gate reexecutado contra a `main` antes da Etapa B, o caminho é um `workflow_dispatch` dos dois workflows — pedido separado, não executado aqui.
- **Aprovações:** 0 reviews na #47 e `required_pull_request_reviews = null` → nada falta por política; o controle é a autorização do titular.
- **#49 íntegra e ainda dependente da branch da #47:** `open`/`draft=true`, base `codex/hf006-hyperframes-production-consolidation @ 68761d8b4`, head `fc98bb8fe`, 28 arquivos/+1336/−1, 12 commits, `mergeable=true/clean`, `updated_at` parado em `2026-12-03T10:27:25Z` — ou seja, **não** foi tocada. Sua base continua o ramo da #47, que por sua vez não foi movido. **[F]**
- **#41 e #50 inalteradas:** #41 `open`/Draft base `main` head `108a1146d` `updated_at 2026-12-02T18:26:16Z`; #50 `open`/Draft base `main` head `c8d56105f` `updated_at 2026-12-03T00:08:16Z`. **[F]**
- **Ramos remotos:** os quatro permanecem nos mesmos SHAs; `main` **não** recebeu merge; `codex/hf006-trilha-a` preservado. **[F]**
- **Estação:** checkout principal com as mesmas 8 linhas colapsadas (10 arquivos), `## main...origin/main [behind 179]`, staging vazio; nenhuma ref local criada (as consultas a `refs/pull/47/*` usaram `ls-remote`/fetch transient). **[F]**

**Q.4 Estado para a Etapa B.** A #47 está `open`, **Ready for Review**, base `main @ ffb397add`, HEAD pinável `68761d8b41784f0e4968ccb561c97d82f280cfc7`, `mergeable_state=clean`, 10/10 gates verdes, simulação local e merge de teste do GitHub convergindo para a mesma árvore, 0 conflitos, 0 deleções, sem reviews obrigatórias. **Nenhuma divergência nem conflito novo surgiu.** O prontuário §M itens 1–10 está satisfeito; resta a autorização **B**. **(Atualização: a autorização B foi concedida e executada em 03/12 11:44:34Z — ver §R.)**

---

## R. Execução da Etapa B — merge da PR #47 na `main` (autorização do titular, 03/12 11:44Z)

### R.0 Escopo autorizado

O titular autorizou integrar **exclusivamente** a #47 à `main`, com dez condições: revalidar imediatamente antes; pin do HEAD completo; somente `merge_method: merge`; respeitar proteções e aprovações efetivas; preservar `codex/hf006-hyperframes-production-consolidation` (base da #49); não tocar arquivos/branches/worktrees da IDE 2; registrar o SHA resultante e validar a nova `main` (contratos HyperFrames, segurança, allowlist, Video Studio, regressões I-22); verificar workflows pós-merge registrando pendências à parte; confirmar a #49; interromper se qualquer precondição divergir. Sem merge de #41/#49/#50, sem deploy, sem publicação ou agendamento de campanhas.

### R.1 Revalidação imediatamente antes da escrita (11:44:33Z)

| Precondição | Esperado | Lido | Resultado |
| --- | --- | --- | --- |
| `state` | `open` | `open` | OK |
| `draft` | `false` | `false` | OK |
| base ref | `main` | `main` | OK |
| base sha | `ffb397add251feca7b08769727aaa9851b11d4ce` | idêntico | OK |
| head sha | `68761d8b41784f0e4968ccb561c97d82f280cfc7` | idêntico | OK |
| `mergeable` | `true` | `true` | OK |
| `mergeable_state` | `clean` | `clean` | OK |

Leituras complementares no mesmo instante: 10 check-runs de gate `success` + 1 CodeRabbit `skipped` sobre `68761d8b4`; #49 `open`/Draft `mergeable clean`; refs remotos `main ffb397add`, `codex/hf006-trilha-a fa015939d`, `…production-consolidation 68761d8b4`. **Nenhuma divergência em relação ao §Q.3**, portanto a condição 10 não foi acionada. **[F]** (`i011B-pre-merge.json`)

### R.2 A escrita executada

Uma única chamada de escrita em todo o operação:

```
PUT /repos/Jonatasbottaro/marcasalao-marketing/pulls/47/merge
    {"sha":"68761d8b41784f0e4968ccb561c97d82f280cfc7","merge_method":"merge"}
→ HTTP 200, 11:44:34Z
```

- Resposta: `merged: true`, `sha = 40577294164ce15367227170c9726ab6902eea93`, `message = "Pull Request successfully merged"` **[F]** (`i011B-merge-result.json`)
- O campo `merge_method` da resposta veio `null` (a API não o ecoa); a forma do commit é provada estruturalmente em R.3 — dois pais.
- Nenhum outro endpoint de escrita foi chamado: sem squash, sem rebase, sem force-push, sem edição de arquivo, sem `delete branch`, sem Postiz, sem deploy.

### R.3 Prova da forma e do conteúdo do merge

| Verificação | Resultado | Marca |
| --- | --- | --- |
| `main` remota após o merge | `40577294164ce15367227170c9726ab6902eea93` (`ffb397a..4057729`) | **[F]** |
| Pais do commit de merge | `ffb397add` + `68761d8b4` — **2 pais ⇒ merge commit real**, não squash nem rebase | **[F]** |
| Árvore do merge | `14991276df3de46b752b4581111aed78128c9003` | **[F]** |
| Árvore do merge de teste do GitHub (`b36eec96e`) | `14991276df3…` — **idêntica** | **[F]** |
| Árvore da simulação local testada (`7eb98aed0`) | `14991276df3…` — **idêntica** | **[F]** |
| Autor / autorremetente | Jonatasbottaro / GitHub, ambos `2026-12-03T11:44:33Z` | **[F]** |
| Mensagem | `Merge pull request #47 from Jonatasbottaro/codex/hf006-hyperframes-production-consolidation` + corpo `HF-006 Trilha B — composição nativa NS-001 HF v1 + gates G7` (padrão do GitHub, igual ao da #46) | **[F]** |
| Arquivos trazidos ao tip da `main` | 30 (`files_in_commit = 30`), mesmo conjunto do diff da PR | **[F]** |
| #47 | `state=closed`, `merged_at=2026-12-03T11:44:34Z`, head `68761d8b4…`, 8 commits, 30 arquivos, +1051/−7 | **[F]** |
| Branch `codex/hf006-hyperframes-production-consolidation` | **preservada** em `68761d8b41784f0e4968ccb561c97d82f280cfc7` — não foi deletada (`allow_deletions=false`) | **[F]** |
| Branch `codex/hf006-trilha-a` | intacta em `fa015939d` | **[F]** |

Os três hashes de árvore iguais fecham a cadeia de confiança: o conteúdo que efetivamente entrou na `main` é **byte-idêntico** ao que foi simulado na §F, testado na §G.3/§G.4 e calculado independentemente pelo GitHub. **[F]**

### R.4 Proteção e aprovações efetivamente exigidas

| Controle | Estado lido | Consequência |
| --- | --- | --- |
| `branches/main/protection` → `required_status_checks` | ausente/desativado | nenhum gate obrigatório bloqueava |
| `required_pull_request_reviews` | `null` | nenhuma review obrigatória |
| `allow_deletions` | `enabled: false` | a base da #49 está protegida contra deleção |
| `allow_force_pushes` | `enabled: false` | histórico da `main` linear e não reescrito |
| `rulesets` do repositório | `[]` (0 rulesets) | nenhuma política adicional |
| Reviews na #47 | 0 | nada faltava |

O merge respeitou exatamente o que o GitHub exigia — nada além. A ausência de required checks é o estado real já registrado na auditoria de 30/11 (proteção sem required checks, opção C) e permanece como está; a proposta da I-006 não foi ativada. **[F]**

### R.5 Workflows pós-merge

Disparado pelo push na `main`:

| Run | Workflow | Evento | HEAD | Jobs | Estado |
| --- | --- | --- | --- | --- | --- |
| `47098850970` | Validar render local de prova | `push` | `405772941` | ubuntu-latest + windows-latest | **`in_progress` no momento deste registro** |

Check-runs no commit de merge: 2, ambos `status=in_progress`, `conclusion=null`. **[F]**

- **Registrado separadamente, como pendência — não como sucesso.** A condição "não tratar `in_progress`/`queued`/`skipped` como aprovado" vale aqui: o gate pós-merge da `main` estava em andamento quando esta seção foi escrita. A conclusão é apurada em R.7.
- **Filtros de caminho funcionaram como previsto:** `local-render-validation.yml` disparou porque o diff toca `tools/**`, `tenants/**`, `renderers/**`; `studio-frontend-ci.yml` **não** disparou porque nada em `tools/studio/**` nem `tools/video_studio.py` mudou; `platform-validation.yml`, `temporal-pilot-ci.yml` e `video-preview.yml` também não. `[B]` + **[F]**
- O gate `Validar motor HyperFrames` não roda em push na `main` (só `pull_request`/`workflow_dispatch`), então sua ausência aqui não é regressão — é o desenho do workflow (§B). **[F]**

### R.6 As demais PRs e a #49

| Item | Leitura pós-merge | Veredito |
| --- | --- | --- |
| #49 `state` / `draft` | `open` / `true` | **Draft preservado** |
| #49 base | `codex/hf006-hyperframes-production-consolidation @ 68761d8b4` | dependência real mantida |
| #49 head | `fc98bb8fe8c2a508cc18c607b4bd101250936171` | inalterado |
| #49 diff | 28 arquivos / +1336 / −1 / 12 commits, `mergeable=true`/`clean` | inalterado |
| #49 `updated_at` | `2026-12-03T10:27:25Z` — o mesmo valor de antes da Etapa A | **nenhum evento de escrita** |
| #49 CI no head | 6 check-runs, todos `completed/success` | íntegra |
| Ancestralidade | `merge-base(main, H49) == 68761d8b4` e `H47` é ancestral de `main` **e** de `H49` | empilhamento correto, sem reaplicação |
| #41 | `open`/Draft, head `108a1146d`, `updated_at 2026-12-02T18:26:16Z` | intocada |
| #50 | `open`/Draft, head `c8d56105f`, `updated_at 2026-12-03T00:08:16Z` | intocada |
| #41/#50 `mergeable` | `null`/`unknown` | **efeito colateral esperado**: mover a `main` põe o GitHub recalculando mergeabilidade de toda PR aberta contra a `main`; não é alteração de conteúdo nem escrita minha |

Contraste decisivo com a situação anterior à Etapa A: o merge da #47 **entrou na `main` de verdade** (`main` = `405772941`), e não em `codex/hf006-trilha-a`. **[F]**

### R.8 Leitura técnica para a futura preparação da PR #49

Medições feitas sobre a `main` nova (`405772941`), todas com `git merge-tree`/`cat-file` locais e API — **nenhuma escrita** na #49. **[F]**

**R.8.1 O empilhamento resolveu a favor da #49.** Agora `merge-base(main, H49) == merge-base(consolidation, H49) == 68761d8b4`, e o diff 3-dot da #49 contra a `main` é **byte-idêntico** ao contra a sua base atual (25 `A` + 3 `M` + 0 `D`, +1336/−1). Consequência direta: quando chegar a vez, **mover a base da #49 para `main` também é metadado puro**, pelo mesmo argumento validado na Etapa A — sem reescrever história e sem reaproveitar conteúdo da #47. `git cherry origin/main H49` não mostra os 8 commits da #47 reaplicados.

**R.8.2 A #49 mergeia limpa na `main` nova.** `git merge-tree --write-tree origin/main fc98bb8fe` → árvore `8086de8c9542b54ccdbe06f43a0654a72c3ba69c`, sem seção de conflitos. A árvore combinada contém **`ns001-hf-v1` e `ns001-hf-v11` lado a lado** em `renderers/hyperframes/compositions/marca-salao/` — a v1.1 é aditiva, não substitui a v1 que acabou de entrar. **[F]**

**R.8.3 Os únicos três pontos de contato são exatamente os arquivos quentes.** Sobreposição entre o que a #47 integrou e o que a #49 modify: `.gitattributes`, `tenants/marca-salao/guardrails.json`, `tools/tests/test_tenant_contracts.py`. Merge textual limpo, mas é aí que mora o risco semântico, e a inspeção mostra que ele já foi tratado dentro da própria #49:

| Arquivo | Estado na `main` pós-#47 | Estado na árvore `main`+`H49` | Leitura |
| --- | --- | --- | --- |
| `guardrails.json` → `nativeProjectSha256Allowlist` | **3 hashes**: `cc36aeab…`, `cd733af0…`, `05f2d153…` | **4 hashes**: os mesmos 3 + `58e39301…` (HF v1.1) | cadeia aditiva coerente 2→3→4 |
| `test_tenant_contracts.py` → `test_05b` | `assertEqual` esperando **exatamente 3** hashes ordenados | `assertEqual` esperando **exatamente 4**, com o 4º comentado como `HF-007: NS-001 HF v1.1` | o pin acompanha a allowlist no mesmo commit (`32e7614`) |
| `.gitattributes` | regra `…/ns001-hf-v1/vendor/*.js -text` | mantém a da v1 **e** adiciona a da `ns001-hf-v11` | mitigação ACH-01 preservada nos dois projetos |

Isso desfaz, por construção, a causa da CI vermelha registrada na HF-006 ("allowlist com 4 hashes contra teste com 3"): a #49 atualiza o teste e o tenant no mesmo ramo. **[F]** A verificação real continua sendo a CI da própria #49, verde 6/6 no head `fc98bb8fe` (§R.6).

**R.8.4 Política VIDEO CLEAN preservada na projeção.** Na árvore combinada, `audioPolicy` permanece `allowAudioTrack: false`, `requireExternalNarration: true`, `requireSrt: false`, `ffmpegFlag: "-an"`, e `hyperframes.nativeProjectScope` continua `internal-draft`. A #49 não relaxa nenhuma dessas chaves. **[F]**

**R.8.5 O que a #49 ainda vai exigir (checklist, sem ação agora).**

1. Re-target da base `codex/hf006-hyperframes-production-consolidation` → `main` (metadado; condição: a `main` não ter avançado com conteúdo em conflito — conferir novamente na hora).
2. Retirar o Draft (GraphQL `markPullRequestReadyForReview`; REST não funciona — provado na I-010).
3. Reconfirmar os 6 gates no head `fc98bb8fe` e os check-runs recalculados após a troca de base.
4. Decidir o destino do ramo `codex/hf006-hyperframes-production-consolidation` depois que a #49 entrar (ele deixa de ser base de algo; `allow_deletions=false`, então não some sozinho).
5. A allowlist passa a 4 hashes → qualquer trabalho futuro que recalcule hash de projeto nativo precisa usar o pin do commit, não o do checkout (regra `text=auto`/CRLF entre estações já documentada em R.8.3).
6. A #41 e a #50 continuam contra a `main` e vão receber recalculamento de mergeabilidade; nada disso está autorizado aqui.

### R.7 Validação crítica executada na nova `main`

Banda dirigida sobre o **próprio commit de merge**, não sobre simulação: a worktree `i011-s47` foi reposicionada em `40577294164ce15367227170c9726ab6902eea93` (árvore `14991276df3…`, `git status --short` vazio após o checkout), com FFmpeg 9.1 portátil da estação no `PATH`, `PYTHONUTF8=1`, Python 3.15.2, Node v26.13.1. Janela **11:47:17Z → 12:15:59Z (28 min 42 s)**. Script `i011B-validate.sh`, consolidação `i011B-validate.out`, log por suíte. **[N]**

| # | Área crítica (§condição 7) | Comando | Resultado | Tempo |
| --- | --- | --- | --- | --- |
| 1 | Segurança do adaptador + allowlist (G7) | `node --test renderers/hyperframes/tests/security.test.mjs` | **18 testes, 18 passa, 0 falha, 0 cancelado** (rc=0) | 1 s |
| 2 | Contratos HyperFrames + tenants + doctor (banda oficial) | `python tools/run_tests.py --fast --json` | **507 / 505 passa / 0 falha / 0 erro / 2 skips**, 32 módulos, `ok=true` (rc=0) | 338 s |
| 3 | Regressões I-22 — liquidação em runtime | `python -m unittest discover -s tools/tests -p test_studio_queue_finalization.py` | **Ran 9 tests — OK** (rc=0) | 152 s |
| 3 | Regressões I-22 — retomada após morte do processo | `-p test_queue_process_restart.py` | **Ran 3 tests — OK** (rc=0) | 59 s |
| 3 | Regressões I-22 — contrato da fila | `-p test_studio_queue.py` | **Ran 12 tests — OK** (rc=0) | 245 s |
| 4 | Contratos da #46 — produção/roteamento | `-p test_produce_video.py` | **Ran 25 tests — OK** (rc=0) | 227 s |
| 4 | Contratos da #46 — render local de prova | `-p test_render_local.py` | **Ran 33 tests — OK** (rc=0) | 264 s |
| 5 | Video Studio | `-p test_video_studio.py` | **Ran 55 tests — OK (skipped=1)** (rc=0) | 376 s |
| 5 | Video Studio — ponta a ponta | `-p test_campaign_studio_e2e.py` | **Ran 2 tests — OK** (rc=0) | 59 s |

**R.7.1 Consolidado.** `24 (fila) + 58 (produção/render local) + 55 + 2 (Video Studio) = 139` testes Python na banda dirigida, **0 falhas, 0 erros, 1 skip**, mais os **507** da banda oficial `--fast` (**0 falhas, 0 erros, 2 skips**) e os **18** do test de segurança do adaptador. Total executado sobre a `main` nova: **664 verificações, 0 falhas, 0 erros, 3 skips** — todos os três explicados abaixo, nenhum novo em relação ao baseline. **[N]**

**R.7.2 Paridade com o baseline.** A banda `--fast` deu exatamente **507/505/0/0/2** — os mesmos números da §G.2 sobre a árvore simulada e da I-010 sobre a `main` anterior. A #47 não introduz falha nem skip novo na plataforma. **[N] [R]**

**R.7.3 Allowlist provada por dois caminhos independentes.** (a) `security.test.mjs` inclui `HF-006 G7: projeto nativo NS-001 HF v1 esta pinado na allowlist do tenant` e `… alteracao nao revisada no projeto NS-001 sai da allowlist` — 18/18 na `main` nova, ou seja, o hash `05f2d153…` está pinado e a mutação continua excluída. (b) `test_tenant_contracts.test_05b` (dentro do `--fast`) valida o contrato do tenant e o pin de exatamente **3** hashes, que é o conteúdo real de `tenants/marca-salao/guardrails.json` na `main` pós-merge. **[F] [N]**

**R.7.4 VIDEO CLEAN reconfirmado na árvore integrada.** `audioPolicy` = `allowAudioTrack: false`, `requireExternalNarration: true`, `requireSrt: false`, `ffmpegFlag: "-an"`; `hyperframes.nativeProjectScope = "internal-draft"`. Nenhum desses valores foi alterado pelo merge. **[F]**

**R.7.5 Os três skips, um por um — nenhum deles é falha mascarada.**

1 e 2. Os 2 skips do `--fast` são os mesmos do baseline (módulos de contrato já pulados na I-010 e na §G.2), portanto identidade de contagens, não regressão. **[N] [R]**
3. O skip de `test_video_studio` vem de uma única origem no arquivo — `self.skipTest(f"symlink indisponivel nesta estacao: {exc}")` em `tools/tests/test_video_studio.py:250`, dentro de `test_inventory_rejects_escape_absolute_and_symlink`. A leitura do corpo (`:239-256`) mostra que as asserções de **fuga de diretório** (`../outside`), **caminho absoluto** e **ausência de nativo** rodam antes, via `subTest`, e **passaram**; apenas o vetor específico de **symlink** é abandonado porque a estação Windows não tem privilégio para criá-los. Cobrança registrada como limitação de estação: o guardrail de symlink continua coberto pela CI Ubuntu, não por esta máquina. **[F] [N]**

**R.7.6 Contagem do Video Studio conferida.** O arquivo declara **52** métodos `def test_` e a suíte executou **55**. A diferença de 3 é herança explícita: `StudioPlanningAndLLMAdapterTest(StudioReviewAndDeliveryPackageTest)` (`:1615`) reaproveita os 3 testes da classe-mãe (`:1066`, `:1136`, `:1506`). Nenhuma suíte foi executada parcialmente; o excedente é contagem dupla intencional do próprio arquivo. **[F]**

**R.7.7 Estado ao encerrar a banda.** `sujo_na_worktree=0`, `python_vivos=0`, `ffmpeg_vivos=0`. A validação não deixou rastros na árvore nem processos pendurados; os artefatos temporários dos testes ficaram sob `.workspace/` da própria worktree, dentro de `<RAIZ>`. **[N]**

**R.7.8 Coerência com o raio de impacto.** O diff integrado toca `.gitattributes`, docs, `renderers/hyperframes/**` (composição `ns001-hf-v1` + testes do adaptador), `tenants/marca-salao/guardrails.json`, um exemplo de `video-request` e `tools/tests/test_tenant_contracts.py`. Nenhum arquivo de fila, do Studio ou de produção foi modificado — e ainda assim as regressões I-22 e o Video Studio foram executados por exigência expressa da condição 7, o que reforça a conclusão: o verde dessas áreas vem **de execução**, não de suposição. **[F]**

### R.9 Preservação, estação e handoff da Etapa B

- **Escritas:** 1 (o `PUT …/pulls/47/merge`). Nenhuma outra chamada de escrita; nenhuma chamada a Postiz, deploy, publicação ou agendamento; nenhuma alteração de proteção de branch, ruleset ou required checks. **[F]**
- **Git local:** nenhum `git add`, nenhum commit, nenhum push, nenhuma branch criada, nenhum tag. `for-each-ref` → 0 refs `refs/pull/4*`. Branches locais permanecem as mesmas de antes. **[F]**
- **Checkout principal:** HEAD `7f1c7ffd9…` inalterado; `git status --short --branch` com as mesmas 8 linhas colapsadas (10 arquivos), incluindo `M tools/render_local.py` de outra sessão; apenas o contador de atraso mudou (`behind 179` → `behind 188`, consistente com os 8 commits + 1 merge). **[F]**
- **IDE 2:** 26 worktrees continuam registradas; os HEADs de `i008-stack f325ab11f`, `i009-tree 84256f1f0`, `i010-main ffb397add`, `i006-*` permanecem os mesmos da §O.5. A única worktree movida foi `i011-s47` (desta operação), de `7eb98aed0` para `405772941`, com árvore idêntica — e foi justamente para validar o commit real da `main`. Snapshot em `i011B-worktrees.txt`. **[F]**
- **Diretórios usados:** `.workspace/logs/i011/` (evidências, prefixo `i011B-`) e `.workspace/worktrees/i011-s47/` (execução da banda). Todos sob `<RAIZ>`. **[F]**
- **Arquivos permanentes adicionados ao Git:** **nenhum**. Este relatório e as evidências permanecem somente em `.workspace/`; se o titular quiser versioná-los em `docs/auditorias/`, é decisão e autorização separadas (a pendência análoga já está registrada como tarefa inherited). **[F]**
- **Ferramentas portáteis usadas:** FFmpeg/FFprobe 9.1 em `.workspace/tools/ffmpeg`, Python 3.15.2, Node v26.13.1, git 2.52.0.windows.1. Nada instalado globalmente, nenhum PATH permanente alterado. **[F]**
- **Temporários removidos:** nenhum, por política de preservação desta operação; os fixtures criados pelos testes vivem sob `.workspace/` da worktree e serão tratados quando houver autorização de limpeza (26 worktrees continuam registradas). **[F]**
- **Exceções de confinamento:** as mesmas três classes já declaradas em §O.10 — o stdout do harness em `AppData/Local/Temp/qoder-cli/...`, caches internos do harness e o `%TEMP%` do próprio Windows. Nenhum artefato do projeto foi escrito neles. **[F]**

**Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.**

### R.10 Parecer

> ## **PR #47: INTEGRADA. `main` = `40577294164ce15367227170c9726ab6902eea93` — VALIDADA.**

As dez condições da autorização foram cumpridas: precondições revalidadas 1 segundo antes da escrita (7/7 iguais ao §Q, sem divergência, logo a condição 10 não foi acionada); pin exato respeitado; **merge commit** com dois pais (não squash, não rebase); nenhuma proteção contornada — simplesmente não havia check obrigatório nem review obrigatória; o ramo da #49 permanece em `68761d8b4`; nada da IDE 2 foi tocado; o SHA resultante foi registrado e a nova `main` foi validada por execução (664 verificações, 0 falhas, 0 erros, 3 skips explicados); os checks pós-merge foram registrados à parte enquanto pendentes; a #49 segue aberta, em Draft, com o mesmo head e ancestralidade íntegra. **[F] [N]**

A prova mais forte desta etapa é a convergência tripla de árvores: simulação local (§F) = merge de teste do GitHub (§Q.3) = **merge real** (`405772941^{tree} = 14991276df3…`). O que foi aprovado é exatamente o que entrou. **[F]**

A pendência que existia ao redigir R.5 foi **apurada e encerrada**: o run pós-merge `47098850970` (`Validar render local de prova`, push na `main`) terminou **`completed`/`success`** às 12:46:22Z, com os dois jobs verdes (Windows 44,9 min, Ubuntu 61,7 min) e os 2 check-runs do commit de merge em `success`. **Nenhum check pendente sobre a `main` nova.** Detalhe em R.5.1. **[F]**

**Parecer de preparação da PR #49 (inicial, sem ação).** A #49 está em melhores condições do que a #47 estava: sua base é agora ancestral da `main`, o diff 3-dot contra a `main` é idêntico ao contra a base atual (28 arquivos, 25 `A` + 3 `M`, +1336/−1), `git merge-tree` com a `main` nova não produz conflito algum, os 6 check-runs do head `fc98bb8fe` estão verdes, e os três arquivos de atrito (`guardrails.json`, `test_tenant_contracts.py`, `.gitattributes`) já carregam a cadeia aditiva coerente — allowlist 3→4 hashes com o pin do teste atualizado no mesmo commit, e a regra `-text` preservada para `ns001-hf-v1` **e** `ns001-hf-v11`. A política VIDEO CLEAN sobrevive intacta à projeção. O procedimento espelha o que acabou de ser feito na #47, em duas etapas autorizadas separadamente: **etapa 1** re-target + saída de Draft (metadado), **etapa 2** merge com pin do HEAD `fc98bb8fe8c2a508cc18c607b4bd101250936171`. Antes disso, convém re-medir a #49 caso o ramo `codex/ns001-hf-v11-visual-refinement` avance, e decidir o destino do ramo `…production-consolidation` depois que ele deixar de ser base. **[F] [Rec]**

---

### R.5.1 Apuração do run pós-merge na `main`

Acompanhamento contínuo de `47098850970` entre 11:50Z e 12:46Z (`i011B-run-main.json`, `i011B-run-main-jobs.json`, `i011B-checks-main-final.json`). **[F]**

| Objeto | Estado final | Janela | Duração | Passos |
| --- | --- | --- | --- | --- |
| Run `47098850970` — Validar render local de prova (`push`, `main @ 405772941`) | **`completed` / `success`** | 11:44:37Z → 12:46:22Z | 61 min 45 s | — |
| Job `windows-latest · render real` | **`success`** | 11:44:41Z → 12:29:32Z | 44,9 min | 43 passos, **0 fora de `success`/`skipped`** |
| Job `ubuntu-latest · render real` | **`success`** | 11:44:41Z → 12:46:21Z | 61,7 min | 43 passos, **0 fora de `success`/`skipped`** |
| Check-runs no commit de merge | 2, ambos **`completed` / `success`** | — | — | — |

- A pendência registrada em R.5 está **resolvida**: não resta nenhum check `in_progress`, `queued` nem `skipped` sobre `405772941`. Nenhum gate ficou em aberto. **[F]**
- Ordem de conclusão invertida em relação ao histórico (Windows antes do Ubuntu) é variação normal de runner; o baseline imediato (`47026583333` sobre `ffb397add`) levou Ubuntu 51,5 min e Windows 60,4 min, ambos `success`. A duração desta vez ficou dentro da mesma faixa. **[F]**
- Consequência prática: a `main` em `405772941` tem **evidência de CI própria**, que a redação anterior não tinha — os gates verdes que a #47 exibiam eram do HEAD da PR, enquanto a `main` pós-merge agora é validada pelo workflow de push. Somado à banda dirigida da §R.7 executada nesta estação, o gate `render real` está coberto nos dois sistemas. **[F] [Rec]**
- O gate `Validar motor HyperFrames` continua sem rodar em push na `main` (desenho do workflow: `pull_request`/`workflow_dispatch`), então ele **não** aparece entre os 2 check-runs acima. Isso não é regressão nem pendência desta integração; se o titular quiser essa evidência sobre a `main` nova, o caminho é um `workflow_dispatch` — pedido separado, não executado aqui. **[Rec]**

### R.11 Estado consolidado ao encerrar a Etapa B

| Item | Valor |
| --- | --- |
| `main` remota | `40577294164ce15367227170c9726ab6902eea93` (merge commit, 2 pais, árvore `14991276df3…`) |
| #47 | `closed`, `merged_at 2026-12-03T11:44:34Z`, head `68761d8b4…` |
| CI da `main` nova | `Validar render local de prova` ubuntu + windows **success**; 2/2 check-runs `success`; 0 pendências |
| Validação local dirigida | **664 verificações, 0 falhas, 0 erros, 3 skips** (todos justificados em R.7.5) |
| `codex/hf006-hyperframes-production-consolidation` | **preservada** em `68761d8b41784f0e4968ccb561c97d82f280cfc7` |
| #49 | `open`, **Draft**, base `…consolidation @ 68761d8b4`, head `fc98bb8fe`, `mergeable clean`, `updated_at 2026-12-03T10:27:25Z` (inalterado), 6/6 check-runs `success` |
| #41 / #50 | inalteradas (heads `108a1146d` / `c8d56105f`), apenas recalculamento de mergeabilidade pelo GitHub |
| IDE 2 | 26 worktrees preservadas; nenhum HEAD de outra sessão alterado |
| Estação | checkout principal em `7f1c7ffd9`, staging vazio, 8 linhas/10 arquivos, 0 refs de PR criadas, 0 processos vivos |

**Encerramento da Etapa B.** Operação I-011-B concluída em 2026-12-03 às **12:46:22Z**. A PR #47 está integrada à `main` por merge commit `40577294164ce15367227170c9726ab6902eea93`, com o HEAD pinado `68761d8b41784f0e4968ccb561c97d82f280cfc7` preservado, a árvore triplamente convergente (§R.3), 664 verificações locais verdes (§R.7), CI própria da `main` verde nos dois sistemas (§R.5.1), a base da #49 intacta e as PRs #41/#49/#50 não integradas. Nenhuma campanha foi publicada ou agendada e nenhum deploy foi executado. **[F] [N]**

Ficam em aberto, por decisão do titular e não por falha desta operação: versionar os relatórios I-006/I-008/I-010/I-011 em `docs/auditorias/`, o destino das worktrees `i011-s47`/`i008-stack`/`i009-tree`/`i010-main`, os 19 caminhos rastreados em `.workspace/devlogs/` (OB-2), o push de `b026efd` em `docs/i006-consolidacao` (tarefa #26) e a preparação da #49 segundo o checklist R.8.5.

---

## §S Pointer — Etapa A da PR #49 executada (03/12 13:08Z)

O checklist §R.8.5 foi cumprido em etapa separada: re-target da base da #49 para `main`
(`PATCH`, 13:08:08Z) e saída de Draft (`markPullRequestReadyForReview`, 13:08:16Z). HEAD
`fc98bb8fe…` imutável, diff preservado em 28 arquivos / +1336 / −1, árvore de merge
`8086de8c954…` sem conflitos, `mergeable clean`, 6/6 checks técnicos `success`, branches
`…consolidation` e `codex/ns001-hf-v11-visual-refinement` intactas, #41 e #50 não tocadas,
nenhum merge executado. Parecer **GO COM RESSALVAS** e autorização exata da Etapa B em
[RELATORIO-I-011-PR49-ETAPA-A-2026-12-03.md](RELATORIO-I-011-PR49-ETAPA-A-2026-12-03.md) (§S.8, §S.9). **[F] [N]**

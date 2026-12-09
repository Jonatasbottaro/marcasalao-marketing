# I-012 — Reconciliação controlada da PR #41 (sem merge)

Data: 2026-12-03. Estação: `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
Autorização base: "autorizo preparar a PR #41 para integração, sem executar o merge", com os 10
objetivos e as restrições (não fundir, não tirar de Draft, sem force-push/rebase destrutivo, não
tocar #49/#50, preservar worktrees de outras sessões, sem deploy).

## 1. Estado reconfirmado antes de escrever

| Objeto | Valor lido |
| --- | --- |
| Head remoto da branch da #41 | `108a1146d8d479025773c6b7628d37f9fefad2c5` (`git ls-remote`) |
| Base da PR na API | `main` @ `402670164d54a7fdf81e485aa26862ce9080d04f` (merge da #49) |
| Commits da PR antes | 17 (`git rev-list --count a89604c..108a1146d`) |
| `mergeable_state` antes | `dirty` (4 conflitos documentais) |
| Checks no head `108a1146d` | 18/18 `completed` / `success` |
| Conflitos | `docs/README.md`, `docs/contexto/ESTADO-ATUAL.md`, `docs/governanca/CI-E-PRS.md`, `docs/governanca/MAPA-DOCUMENTAL.md` — nenhum arquivo de código ou teste |

Divergência aparente entre a branch local `codex/n003-operational-readiness` (17 commits sobre
`577f63ab`) e a ponta remota foi apurada antes de escrever: as duas pontas têm a **mesma árvore**
(`6a4a2ecc5b50764822dca354f2f74452a400c88d`) e diff vazio entre si — reescrita de SHA pela mudança
automática de base, não perda de conteúdo. O trabalho foi feito sobre a ponta remota, em branch e
worktree próprias, preservando a branch local e a worktree `n003` da outra sessão.

## 2. Isolamento

- Worktree: `<RAIZ>/.workspace/worktrees/i012` (branch local `i012-pr41`, nome curto por `MAX_PATH`
  nesta estação — `core.longpaths` segue desconfigurado).
- Nada foi alterado no checkout principal; nenhuma worktree de outra sessão foi tocada.
- `platform/dist` (272 arquivos) copiado do checkout principal para a worktree, porque é gerado e
  ignorado (`platform/.gitignore:2`). Provas: `git status --short` vazio na worktree depois da cópia.
- FFmpeg: nenhuma junção criada; `tools/render_local.py:224` resolve a raiz principal
  (`bootstrap_ffmpeg._resolve_main_root`), então a worktree acha o binário sem junction.

## 3. Merge e reconciliação semântica

Commit: **`6401bf394a37b189e50eb36d3651f0ca135bcd78`**
Pais: `HEAD^1 = 108a1146d…` (head remoto da PR) e `HEAD^2 = 402670164…` (`origin/main`). Nenhum
`--ours`/`--theirs` em bloco de conflito: os quatro arquivos foram resolvidos por união de
linhagens, com reescrita onde as duas narrativas estavam vencidas.

| Arquivo | Decisão |
| --- | --- |
| `docs/README.md` | União das seis linhas de índice N-003 (lado PR) com a linha I-005 (lado main); cabeçalho rebaseado em `402670164d54` com linhagem anterior preservada; lista de frases superadas ampliada; nova bala "Integrações de 02–03/12/2026 (#40, #48, #46, #47, #49)" |
| `docs/contexto/ESTADO-ATUAL.md` | União das seções N-003 e I-005; cabeçalho rebaseado; nova seção "Integrações da `main` entre 02 e 03/12/2026" com tabela PR/head/merge/hora UTC; linha "Reconciliação com a `main` (I-012)" na base da N-003; status da I-005 reescrito com "Superado" |
| `docs/governanca/CI-E-PRS.md` | Linha de gate do `run_tests.py` reescrita com medição própria (nem HEAD nem main verbatim); §1 atualizado para `timeout-minutes: 120`; §7.4/§7.10 com o teto e a tabela de durações medidas; §7.11 fechada com `40m21s`/`58m18s` |
| `docs/governanca/MAPA-DOCUMENTAL.md` | União das linhas de inventário; status do relatório I-005 → "vigente na `main`"; adendo de superação da linha HF-005.9 registrado com data |

Verificações da reconciliação: `git diff --name-only --diff-filter=U` = 0; varredura por
`<<<<<<<`/`=======`/`>>>>>>>` em todos os arquivos rastreados = 0; links relativos dos quatro
documentos = 0 quebrados; varredura de glifos CJK/cirílicos em texto pt-BR = 0.

Preservação: `git diff HEAD^2 HEAD` nos quatro documentos = +367 / −23, e as 23 linhas removidas
foram conferidas uma a uma — são exatamente linhas reescritas (cabeçalhos de base, linhas de índice
e de inventário, tabela de gates), não conteúdo perdido da main.

## 4. Referências obsoletas corrigidas (objetivo 4)

Integrações lidas de `git log --first-parent --merges origin/main` (merge commit de dois pais, sem
squash), com hora convertida de `-0300` para UTC:

| PR | Head | Merge na `main` | Hora (UTC) |
| --- | --- | --- | --- |
| #40 | `577f63ab` | `a89604c` | 02/12 18:05 |
| #48 | `07b9462` | `823d751` | 02/12 23:01 |
| #46 | `fa01593` | `ffb397a` | 03/12 03:18 |
| #47 | `68761d8b` | `4057729` | 03/12 11:44 |
| #49 | `fc98bb8f` | `402670164` | 03/12 14:25 |

Onde os documentos dizem "PR Draft", "não integrado à `main`", "nenhum merge" ou base
`f07c1c9a`/`a89604c`, isso agora está marcado como registro da rodada em que foi escrito. Ficaram
como registro histórico intencional: `docs/contexto/HANDOFF.md`, `docs/contexto/PROXIMOS-PASSOS.md`
e os relatórios de auditoria datados. Editar esses arquivos ampliaria o diff da PR para dentro do
registro de outra sessão sem necessidade documental.

Divergência registrada para decisão futura (não alterada aqui):
`docs/homologacao/n004/NS001-HF-V11-PR-DRAFT.md` ainda instrui abrir trabalho contra a branch da
#47, que já foi mesclada. É doc de trabalho da trilha NS-001, fora do escopo desta reconciliação.

## 5. Teto do job `render-real` (objetivo 5)

`.github/workflows/local-render-validation.yml:59` → `timeout-minutes: 120` (era 90 no head da PR,
45 até `3002bca`).

| Evidência | ubuntu · render real | windows · render real |
| --- | --- | --- |
| `577f63ab` (sem teto) | 59m39s | 69m50s / **70m29s** (`pull_request`) |
| `ebc07da`, `86157c5` (teto 45) | 41m38s / **cancelado** | **cancelado em 45m13s** |
| `6e8c125` (teto 90) | 40m21s | 58m18s |
| `823d751` (merge #48, main sem teto) | 41,3 min | **72,2 min** |
| `40577294` (merge #47) | 61,7 min | 44,9 min |
| `402670164` (merge #49) | 51,3 min | **75,3 min** ← pior caso |

Leitura: 90 min ficou a ~15 min do pior caso, e a variância é de runner (o mesmo OS oscilou
44,9 → 75,3 min sem mudança de suíte). 120 min mantém a regra "teto acima da maior duração medida",
limita pendura a 2 h (contra o default de 6 h) e continua verde no contrato: `JOB_TIMEOUT_FLOORS`
exige `>= 90` (`tools/tests/test_ci_workflows.py:35-37`, `assertGreaterEqual` em `:107-112`). O piso
**não** foi alterado — baixar para menos de 90 reprova.

## 6. Bandas medidas na árvore reconciliada

`partition_modules('.')` no commit `6401bf3`: **smoke 29 / fast 33 / render 25 (união 58)**, heavy
(fast − smoke) = 4. A contagem é contrato: `tools/tests/test_run_tests.py:481-490`
(`test_31_fast_preserva_33_modulos_e_smoke_29`).

Execução oficial `python tools/run_tests.py --fast --json` no commit `6401bf3`: **513 testes,
511 aprovados, 0 falhas, 0 erros, 2 skips, `ok: true`, 340,5 s** (`fast.json`), com
`archivesGuard.ok=true` e `partition` smoke 29 / fast 33 / render 25. Número idêntico ao do
aceite da prontidão (§U.7 da I-011: 513/511/0/0/2 em 330 s), inclusive os 2 skips de estação.
Os módulos que cobrem os contratos afetados pela reconciliação estão no grupo e passaram:
`test_ci_workflows` (teto dos workflows), `test_run_tests` (faixas), `test_tenant_contracts`
(allowlist de 4 hashes da #49) e `test_render_hyperframes`.
Execução dirigida dos módulos de fila/Studio que a main trouxe: ver §8.

## 7. Fast-forward, push e estado da PR

- `git merge-base --is-ancestor origin/codex/n003-operational-readiness HEAD` → **verdadeiro**;
  `HEAD^1` é exatamente a ponta remota `108a1146d`. Push é fast-forward, sem force.
- Ponta remota reconfirmada imediatamente antes do push por `git ls-remote origin`:
  `codex/n003-operational-readiness` = `108a1146d…`, `main` = `402670164…` (nenhuma outra sessão
  moveu a branch).
- Diff da PR após o push: `git diff --shortstat origin/main HEAD` = **31 arquivos, +3031 / −78**.
- Commits da PR após o push: `origin/main..HEAD` = 18 (17 não-merge + o merge commit) — a API
  confirmou os mesmos 18/31/+3031/−78.
- Push executado como `git push origin 6401bf3…:refs/heads/codex/n003-operational-readiness`:
  `108a114..6401bf3`, sem force. Ponta remota antes e depois conferidas por `git ls-remote`.
- `git show --check HEAD` sem saída e `git diff --check origin/main HEAD` sem saída: o que a PR entrega à `main` não tem erro de whitespace. Um `git diff --check HEAD^1 HEAD` aponta trailing whitespace em `renderers/hyperframes/compositions/marca-salao/ns001-hf-v1/vendor/gsap.min.js` — é conteúdo que a **main** trouxe (merge da #49), não contribuição desta PR.

## 8. Resultados

- [x] banda `--fast` oficial: **513 / 511 / 0 / 0 / 2, `ok: true`** (340,5 s, `fast.json`).
- [x] módulos dirigidos no commit `6401bf3` (mesmo contador do runner, via `--_worker`), fechados às
      14:43 local (17:43Z), em `banda-dirigida.txt` + `<bloco>.json`:

| Bloco | Módulos | total | falhas | erros | skips | duração | `ok` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| i22-trio | `test_studio_queue_finalization`, `test_queue_process_restart`, `test_studio_queue` | 24 | 0 | 0 | 0 | 470,3 s | true |
| contratos-46 | `test_produce_video`, `test_render_local` | 58 | 0 | 0 | 0 | 560,1 s | true |
| studio-leve | `test_studio_templates`, `test_studio_connections` | 13 | 0 | 0 | 0 | 104,4 s | true |
| video-studio | `test_video_studio`, `test_campaign_studio_e2e` | 57 | 0 | 0 | 1 | 425,5 s | true |
| media-preflight | `test_studio_media`, `test_studio_preflight` | 49 | 0 | 0 | 0 | 204,4 s | true |

- [x] soma da superfície: **714 testes Python executados**, mas a contagem **única** é 707 — o bloco
      `studio-leve` incluiu `test_studio_connections` (7 testes), que já pertence à banda `fast`
      (33 módulos, `fast.json` → `partition.fast`). Com os gates Node de allowlist/segurança
      (`security.test.mjs` = 18), a cobertura única fecha em **707 + 18 = 725 testes, 0 falhas,
      0 erros, 3 skips** — exatamente o aceite da árvore combinada medido na I-011. Os 3 skips são
      os de estação já conhecidos: 2 no `--fast` e 1 em `test_video_studio`.
- [x] gates Node de segurança/allowlist (`renderers/hyperframes/tests/*.test.mjs`): **22 executados,
      21 aprovados, 1 falha ambiental** — `RIP-02: preload cobre import() dinamico do engine e marca o
      puppeteer`, com `Error: Cannot find module 'puppeteer-core'`. Causa raiz confirmada por leitura,
      não por suposição: nem o checkout principal nem a worktree têm `node_modules` do renderizador
      nesta estação, e o gate que os instala é o próprio CI — `hyperframes-validation.yml:68` (`npm
      ci`) antes de `:89` (`node --test renderers/hyperframes/tests/network-guard.test.mjs`) e `:92`
      (`security.test.mjs`), ambos `success` nos dois OS. Os 18 de `security.test.mjs` que compõem o
      baseline G7 passaram, incluindo RIP-03, ACH-01 e os três `HF-006 G7` da allowlist de 4 hashes.
      Registro o `rc=1` do bloco `hf-seguranca` como ambiental, **não** como regressão.
- [x] CI do head `6401bf3`: **12/12 check-runs `completed` / `success`, 0 pendentes, 0 falhas** —
      leitura direta à API às 18:29Z (`checks-final.json`), depois do vigia ter fechado. Detalhe e
      contagem de gates em §13.
- [x] `mergeable_state` da #41 após o push: **`unstable`** — os conflitos sumiram (`dirty` →
  `unstable`, que é "mergeável, com check em andamento/falho"). `draft: true`, `merged: false`,
  head `6401bf394a37…`, base `402670164d54…`, 18 commits / 31 arquivos / +3031 / −78.

## 9. Parecer

**GO COM RESSALVAS** para retirar o Draft e integrar a PR #41 pela via descrita em §15. Nenhuma
ressalva é defeito do conteúdo da PR: todas são de entorno, governança ou escopo não tratado aqui.
Base do parecer: §3 (reconciliação sem perda), §6/§8 (725 testes únicos, 0 falhas, 0 erros, 3 skips
de estação), §12 (contrato do teto compatível, documentos íntegros), §13 (CI 12/12 `success` e
`mergeable_state: clean`) e §11 (nada de outra sessão foi tocado). As ressalvas e a autorização
exata estão em §15; a ressalva ambiental do `puppeteer-core` em §14.

## 10. Handoff de portabilidade

- `<RAIZ>` usado: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Criado sob a raiz: `.workspace/worktrees/i012`, `.workspace/logs/i012`,
  `.workspace/worktrees/i012/.workspace/tmp/i012` (TMPDIR do processo de teste).
- Arquivos permanentes no Git: os 5 desta reconciliação (4 docs + 1 workflow) já estavam no diff da
  PR; nenhum arquivo novo foi adicionado ao repositório por esta operação.
- Mantido só em `.workspace/`: este relatório e os logs `fast.json`/`fast.log`.
- Worktrees: criada `i012`; nenhuma removida — mantida até a decisão de integração. Preservadas:
  `n003`, `i041-tree` e as demais de outras sessões. `git worktree list --porcelain` fecha com 29
  áreas, todas sob `<RAIZ>`.
- Processos desta operação ao encerrar: nenhum (o bloco dirigido terminou às 14:43 local e não há
  `python`/`ffmpeg` vivos da sessão). Nenhum processo de outra sessão foi finalizado.
- Evidências preservadas em `.workspace/logs/i012/`: este relatório, `fast.json`, `banda-dirigida.txt`,
  `i22-trio.json`, `contratos-46.json`, `studio-leve.json`, `video-studio.json`,
  `media-preflight.json` (+ `.err` de cada), `hf-seguranca.log`, `checks-head.json`,
  `checks-live.json`, `checks-close.json`, `checks-final.json`, `pr41-now.json`, `pr41-final.json`,
  `protection.json`. Drivers em `.workspace/tmp/i012/` (`i012-band.sh`, `watch-ci.sh`,
  `watch-close.sh`). Nada disso é versionado — ver ressalva 2 de §15.
- Exceção declarada de confinamento: o harness do aplicativo grava saída de tarefas em segundo plano
  fora de `<RAIZ>` (ex.: `%LOCALAPPDATA%` + `Temp\qoder-cli\...` nas saídas de tarefas), caminho que a sessão
  não controla. Os arquivos de projeto desta operação estão todos sob `<RAIZ>`.
- Ferramentas portáteis baixadas: nenhuma.

## 11. Inventário de preservação (branches, worktrees, processos)

Recolhido às 17:24–17:26Z, com a banda e o CI ainda abertos, somente com comandos de leitura.

| Checagem | Resultado |
| --- | --- |
| `git worktree list --porcelain` | 29 áreas, **todas** sob `<RAIZ>/.workspace/worktrees/` ou o checkout principal. Nenhuma foi criada, movida ou removida por esta operação além de `i012`. `n003` segue em `66ce21b`, `i041-tree` em `402670164`, `ns001-hf-v11` em `fc98bb8f`. |
| Ponta remota da #41 | `git ls-remote origin` → `codex/n003-operational-readiness` = `6401bf394a37…`, `main` = `402670164d54…`. Só o push desta reconciliação moveu algo. |
| Branch local `codex/n003-operational-readiness` | `66ce21b`, **não** é ancestral de `6401bf3` — mas tem a **mesma árvore** do head antigo do remoto (`6a4a2ecc5b50…`, diff vazio entre `66ce21b` e `108a1146d`). É reescrita de SHA da estação, não conteúdo órfão. A branch local e a worktree `n003` não foram tocadas. |
| Branch criada por I-012 | `i012-pr41` @ `6401bf3` (única branch nova desta operação). |
| Checkout principal | `git status --short` mantém `M tools/render_local.py` e os arquivos não rastreados de outras sessões (`.qoder/`, `02-reels-shorts/.../editorial-v2/`, 4 arquivos em `04-legendas/`, `skills-lock.json`). `main` local atrás de `origin/main` (condição de estação pré-existente; nada foi atualizado aqui). |
| Worktree `i012` | `git status --short` vazio, `HEAD` = `6401bf3`, 0 marcadores de conflito. |
| Processos | `python` 19276 (14:21:27) e 13840 (14:24:13) + `ffmpeg` 5240 (14:24:31): o bloco dirigido desta sessão (`test_produce_video` executa renders). Node de 07:20, 07:23 e 10:11 são sessões/aplicativo anteriores — nenhum processo alheio foi finalizado. |

## 12. Verificações de encerramento (03/12, 17:44Z)

**Teto de 120 min e compatibilidade com os testes (objetivo 3).** `grep -rn timeout-minutes
.github/workflows/` no commit `6401bf3`:

| Workflow | Job | Teto |
| --- | --- | --- |
| `local-render-validation.yml:59` | `render-real` | **120** ← alterado nesta reconciliação |
| `hyperframes-validation.yml:24` | — | 45 (inalterado) |
| `platform-validation.yml:26` | — | 30 (inalterado) |
| `studio-frontend-ci.yml:31` | — | 20 (inalterado) |
| `temporal-pilot-ci.yml:44` | — | 15 (inalterado) |
| `video-preview.yml:19` | — | 15 (inalterado) |

Compatibilidade: `test_ci_workflows.py` compara com `assertGreaterEqual(timeout, 90)`
(`test_03_teto_do_render_cobre_a_duracao_medida`, `JOB_TIMEOUT_FLOORS` em `:35-37`), e `test_04` só
exige inteiro positivo. Nenhum teste exige igualdade a 90, então 120 passa. E não é inferência:
`test_ci_workflows` está na banda `smoke` **e** `fast` (`fast.json` → `partition`) dos 513 testes com
`ok: true` medidos no próprio `6401bf3`.

**Conflitos documentais (objetivo 4).** `origin/main` (`402670164…`) é ancestral de `6401bf3` — o merge
não tem nada a resolver. No head: 0 marcadores `<<<<<<<`/`=======`/`>>>>>>>`, 0 links relativos
quebrados, 0 glifos CJK/cirílicos nos quatro documentos, `git status --short` vazio na worktree,
`git diff --check origin/main HEAD` vazio. Pela API: `mergeable: true` e `mergeable_state:
"unstable"` (era `dirty` antes da reconciliação) — `unstable` significa mergeável com check ainda em
curso ou malsucedido, não conflito.

**CI (objetivos 1 e 2).** Ver §8 e §13.



## 13. CI final no head publicado (objetivos 1 e 2)

Leitura direta à API em 03/12/2026 às 18:29Z, sobre `6401bf394a37b189e50eb36d3651f0ca135bcd78`
(`checks-final.json`; o vigia `checks-live.json` registrou o mesmo fechamento às 18:28Z):

**12 check-runs, todos `completed` / `success`, nenhum `action_required`, nenhum retry
(`run_attempt = 1` em todos os 5 runs).**

| Gate semântico | Workflow | Run(s) | Evento(s) | Jobs | Duração |
| --- | --- | --- | --- | --- | --- |
| Contratos da platform | `platform-validation.yml` | `47160044235` | `pull_request` | 4 (Node 22/24 × Ubuntu/Windows) | 0,5–1,1 min |
| Motor HyperFrames | `hyperframes-validation.yml` | `47160044205` | `pull_request` | 2 (Ubuntu 2,7 / Windows 8,9 min) | ≤8,9 min |
| Interface Astryx do Studio | `studio-frontend-ci.yml` | `47160044389` | `pull_request` | 2 (4,6 min cada) | ≤4,6 min |
| Render local de prova | `local-render-validation.yml` | `47160034173` **e** `47160044215` | `push` **e** `pull_request` | 2 + 2 (`render real`) | **50,8 / 54,0 / 68,5 / 74,0 min** |

Contagem: **4 gates semânticos → 5 runs de workflow → 12 check-runs**. A duplicação é só do render,
que dispara em `push` (no branch head) e em `pull_request` — não é gate extra nem falha escondida. A
`push` de `6401bf3` também gerou run próprio do render; os demais gates rodam apenas em PR.

`render real` medido neste head: Ubuntu 50,8 / 54,0 min e Windows 68,5 / **74,0 min** (pior caso).
Fechou dentro dos 120 min declarados e também caberia nos 90 antigos, com folga de 16 min — o que
registra que **120 é margem para variância de runner, não exigência deste head**. O teto anterior de 45
min seguiu cancelando runs em outras rodadas, então manter margem é a decisão registrada em §5.

Estado da PR após o fechamento (API, `pr41-final.json`): `draft: true`, `merged: false`,
`mergeable: true`, **`mergeable_state: "clean"`** — saiu de `unstable` exatamente quando o último
check terminal chegou. Head `6401bf394a37…`, base `402670164d54…`, 18 commits, 31 arquivos,
+3.031/−78. Pontas remotas reconfirmadas por `git ls-remote`: `main` segue `402670164d54…` (nenhuma
sessão moveu a base) e `codex/n003-operational-readiness` = `6401bf394a37…`.

Proteção da `main` lida à API (`protection.json`, confirmado por segunda leitura `pos-protection2.json`): as chaves `required_status_checks` e `required_pull_request_reviews` **não existem na resposta** — as regras não estão configuradas (a leitura anterior registrou `null` porque foi feita com `.get()`).
`required_pull_request_reviews: null`, `required_linear_history: false`,
`allow_force_pushes: false`, `allow_deletions: false`, `enforce_admins: true`, e **nenhum ruleset**
(`rulesets` = lista vazia). Consequência para a integração: nada bloqueia um merge `--no-ff`, a
linear history não é exigida (merge commit de dois pais é aceito), force-push é proibido pelo
plataforma, e a ausência de required checks significa que **o verde é evidência, não gate automático**
— a verificação humana continua sendo o critério de integração.

## 14. Ressalva ambiental registrada (objetivo 5)

`renderers/hyperframes/tests/network-guard.test.mjs · RIP-02` reprova **nesta estação** com
`Error: Cannot find module 'puppeteer-core'`, porque o `npm ci` do renderizador nunca foi executado
aqui (não há `node_modules` em `renderers/hyperframes/` nem no checkout principal nem na worktree
`i012`). Não é consequência da reconciliação: os quatro documentos reconciliados e o workflow alterado
não tocam dependências JS. O mesmo teste é executado no CI depois de `npm ci`
(`hyperframes-validation.yml:68` → `:89`), e esse gate passou nos dois sistemas (2,7 / 8,9 min). Os
outros 4 testes do arquivo passaram localmente, e os 18 de `security.test.mjs` — que incluem RIP-03,
ACH-01 e os três `HF-006 G7` da allowlist de 4 hashes — passaram todos.

## 15. Ressalvas e autorização necessária para integrar

**Ressalvas (nenhuma bloqueia o merge, todas ficam registradas):**

1. **Verde não é gate.** A `main` não tem `required_status_checks` nem ruleset; o CI 12/12 é evidência
   consultada por humano. Quem autorizar está atestando a leitura, não um bloqueio automático.
2. **Evidência só local.** Este relatório, os JSONs da banda e as capturas de checks vivem em
   `.workspace/logs/i012/`, que o Git não sincroniza. Se a decisão precisar existir em outra estação,
   o texto tem de ser promovido a `docs/auditorias/` em commit próprio (pendência já aberta na tarefa
   #26, fora desta operação).
3. **`RIP-02` local** depende de `node_modules` do renderizador (§14). Prova válida é o CI, não a
   estação.
4. **Documento da trilha NS-001 vencido:** `docs/homologacao/n004/NS001-HF-V11-PR-DRAFT.md` ainda
   manda abrir trabalho contra a branch da #47, já mesclada. Não foi tocado aqui por estar fora do
   escopo; corrigir em PR própria.
5. **Registros de rodada preservados como histórico:** `docs/contexto/HANDOFF.md`,
   `docs/contexto/PROXIMOS-PASSOS.md` e os relatórios de auditoria datados continuam descrevendo o
   dia em que foram escritos. Isso é intencional, não pendência.
6. **Retorno da #41 à `main` não publica nem homologa campanha.** A política VIDEO CLEAN, o 404 da
   landing `/conheca-a-agenda`, as 8 mídias órfãs do baseline e o `publish_bundler verify --all` com
   `checkedCount: 0` permanecem como estão; nada nesta PR mexe em publicação.
7. **Corpo da PR desatualizado.** A descrição publicada ainda cita base `577f63ab`, head `66ce21b`,
   "integrar #40 antes da #41" e tetos de 90 min. A versão corrigida foi entregue ao titular na
   conversa e exige autorização separada (é escrita em estado compartilhado).

**Autorização A — retirar o Draft (uma escrita, reversível):**

- Escopo exato: mudar PR #41 de Draft para "Ready for review". Nada mais.
- REST não aceita `draft: false`; o caminho é GraphQL com o `node_id` lido agora:

```
mutation { markPullRequestReadyForReview(input: {
  pullRequestId: "PR_kwDOU4Bepc8AAAABTj9yDg" }) {
  pullRequest { isDraft } } }
```

- Pré-condições já satisfeitas: `mergeable_state: clean`, 12/12 `success`, head `6401bf3`.
- Reversível com `convertPullRequestToDraft` no mesmo `node_id`.

**Autorização B — integrar a #41 à `main` (segunda escrita, posterior):**

- Escopo exato: merge commit (não squash) da `6401bf394a37b189e50eb36d3651f0ca135bcd78` em `main`,
  com o SHA pinado, e nada em outras PRs, branches ou worktrees.
- Pela API:

```
POST /repos/Jonatasbottaro/marcasalao-marketing/pulls/41/merge
{"sha": "6401bf394a37b189e50eb36d3651f0ca135bcd78",
 "merge_method": "merge",
 "commit_message": "Merge PR #41 (N-003) com reconciliação documental I-012 (head 6401bf3)"}
```

- Rejeitar a chamada se o `head` tiver mudado ou se qualquer um dos 12 check-runs deixar de estar
  `success` — conferir `git ls-remote origin refs/heads/main refs/heads/codex/n003-operational-readiness`
  imediatamente antes.
- `required_linear_history: false` aceita o merge de dois pais; `allow_force_pushes: false` torna o
  force-impossível por plataforma; **squash está fora** porque os documentos citam SHAs como
  evidência da cadeia `#40 → #48 → #46 → #47 → #49 → #41`.
- Depois do merge, validar: novo SHA da `main` com pais `402670164…` e `6401bf3…`; banda dirigida nas
  suítes afetadas; os 4 gates no commit de merge; e só então remover a worktree `i012`.

**Autorização C (opcional) — atualizar o corpo da PR** com o texto entregue na conversa, antes ou junto
da Autorização A.

**Situação ao fim deste fechamento (redação original, 18:29Z):** nada havia sido executado destas
autorizações; a PR estava em Draft, sem merge, sem novo commit além de `6401bf3`, sem force-push e sem
tocar #49/#50.

**Atualização (18:40Z):** a **Autorização A** (retirar o Draft) e a **Autorização C** (atualizar o
corpo) foram autorizadas e executadas na Etapa A, com registro em §16. A **Autorização B** (merge)
**não** foi executada e continua pendente de pedido explícito. A ressalva 2 continua válida: o
promover o material de `.workspace/` para `docs/auditorias/` seria um commit novo, e esta operação não
criou commits.

## 16. Etapa A executada — corpo atualizado e Draft retirado (03/12/2026, UTC)

Escopo autorizado: reconfirmar head/base/checks, atualizar **somente o corpo** da #41, retirar o
Draft, reconfirmar integrabilidade, proteção, integridade da #50 e registrar. **Nenhum merge,
nenhum commit, nenhum push, nenhuma alteração em arquivo versionado.**

| Hora (UTC) | Ação | Resposta |
| --- | --- | --- |
| 18:39:40 | `git ls-remote origin` | `codex/n003-operational-readiness` = `6401bf394a37…`, `main` = `402670164d54…` — nada divergiu do parecer |
| 18:39:43–44 | GET `pulls/41`, `pulls/50`, `commits/6401bf3/check-runs` | #41 `draft: true`, `clean`, 18/31/+3031/−78, body 4.908; #50 `draft: true`, head `c8d56105`, base `823d7519`, `updated_at 00:08:16Z`; checks 12/12 `completed`/`success` |
| 18:40:29–30 | **PATCH `pulls/41`** com o corpo novo | **HTTP 200**, `updated_at 18:40:25Z`, body 4.908 → **8.297** caracteres, head/base/diff inalterados |
| 18:40:43–45 | **GraphQL `markPullRequestReadyForReview`** (`PR_kwDOU4Bepc8AAAABTj9yDg`) | `isDraft: false`, `updatedAt 18:40:40Z`, sem erros |
| 18:40:59 | GET `pulls/41`, `pulls/50`, `check-runs`, `pulls/41/reviews` | #41 `draft: false`, `merged: false`, `state: open`, `mergeable: true`, `mergeable_state: clean`, head `6401bf394a37…`, base `402670164d54…`, 18 commits / 31 arquivos / +3.031/−78, 0 revisores pedidos, **0 reviews**; #50 idêntica ao preflight |
| 18:41–18:42 | GET `branches/main/protection` + GraphQL `mergeStateStatus` | proteção sem `required_status_checks` nem `required_pull_request_reviews`; `required_conversation_resolution: false`, `required_signatures: false`, `required_linear_history: false`, `allow_force_pushes: false`, `allow_deletions: false`, `enforce_admins: true`; GraphQL: **`mergeStateStatus: CLEAN`**, `reviewDecision: null`, 0 threads de revisão |

**Detalhe do 13º check-run.** Depois de sair do Draft apareceu `CodeRabbit` (app `coderabbitai`) com
`completed` / **`skipped`**, iniciado e concluído em 18:40:50Z. É o app de revisão respondendo ao
evento "ready for review", não um gate: os 12 check-runs dos 4 gates continuam `success`. Contagem
final: **13 check-runs = 12 success + 1 skipped**, 0 pendentes, 0 falhas.

**Exigências de aprovação (objetivo 7).** A `main` não exige review nem checks obrigatórios, e não há
regra de resolução de conversa. Portanto a Etapa B depende apenas da decisão do titular; nada na
plataforma bloqueia o merge, e nada na plataforma o automatiza.

**Conteúdo do corpo novo** (`.workspace/tmp/i012/pr41-body-nova.md`): seção 2 com tabela "estado
original × estado atual", preservando base `577f63ab`, head `66ce21b`, 17/31/+2.955/−65, `dirty` e o
teto 45→90 como histórico; seção 4 com a reconciliação e a cadeia de integrações; seção 6 com as
medições de `6401bf3` (725 únicos, 0/0/3) e o CI 12/12; seção 7 dizendo explicitamente que relatório,
JSONs e capturas da I-012 ficam **só** em `.workspace/logs/i012/` e `.workspace/logs/n003/` e que
promovê-los para `docs/auditorias/` é decisão separada; seção 9 registrando "Ready for Review, nenhum
merge executado, #50 segue Draft e independente". Título da PR não foi alterado.


**Reconfirmação final para o parecer da Etapa B (18:43Z–18:44Z).** `GET /pulls/41` → `draft: false`,
`state: open`, `merged_at: null`, head `6401bf394a37b189e50eb36d3651f0ca135bcd78`, base `402670164d54`
(`main`), `mergeable: true` / `mergeable_state: clean`, 18 commits / 31 arquivos / +3.031 / −78, corpo de
8.297 caracteres, `updated_at 2026-12-03T18:43:02Z`. `GET /commits/6401bf3…/check-runs` → 13 runs =
12 `completed`/`success` + `CodeRabbit` `completed`/`skipped` (app `coderabbitai`, concluído 18:40:50Z).
`git ls-remote origin` → `codex/n003-operational-readiness` = `6401bf394a37…` e `main` = `402670164d54…`,
ou seja, nenhum push externo ocorreu depois da reconciliação. `GET /pulls/50` → `draft: true`,
`merged_at: null`, head `c8d56105fa`, base `823d75198e`, `updated_at 2026-12-03T00:08:16Z` (idêntico ao
preflight, prova de que a #50 não foi tocada). Evidências: `.workspace/tmp/i012/parecer-pr41.json`,
`parecer-checks.json`, `parecer-pr50.json`.

---

## 17. Etapa B executada — PR #41 integrada (03/12/2026 18:51:07Z)

A Autorização B foi executada. A PR #41 entrou na `main` como merge commit
`3538cf80303e4333f7e5b4a8812b244fc6eca5e1` (pais `402670164d54…` + `6401bf394a37…`, árvore
`e8264cd9f803…` = projeção aprovada). Detalhamento, recusas prévias da API (`POST` 404, `PUT` síncrono 403
por stack), diagnóstico da stack id 4476460, banda crítica no commit de merge e parecer da PR #50 estão em
[RELATORIO-POS-MERGE-PR41-2026-12-03.md](RELATORIO-POS-MERGE-PR41-2026-12-03.md). Autorizações A e C constam
de §16; a Autorização B está cumprida e nada da PR #50 foi alterado.

**Fecho da Etapa B (19:28Z–19:57Z).** Banda oficial `--fast` no commit de merge: **513 / 511 / 0 / 0 / 2**,
`ok=true`, 327,5 s, `archivesGuard.ok=true` (`filesBefore=0`, mesmo limite de worktree já documentado na
I-006) — paridade exata com a baseline de `6401bf3`. CI pós-merge fechou **8 check-runs = 8 success**
(run `47178459035` do render: ubuntu 61,3 min, windows 46,1 min; teto contratual de 120 min exercido com
folga). A worktree `.workspace/worktrees/i012` foi removida às 19:56–19:57Z após o gate da condição 13
(status limpo, nenhum processo vivo, `watch-ci.sh` resgatado com SHA conferido, commits todos no remoto);
`git worktree remove --force` desregistrou mas não apagou o diretório (`Filename too long`), e o resíduo de
2.335 arquivos caiu por script PowerShell com prefixo `\\?\`. Situação final: 27 worktrees, todas sob `<RAIZ>`,
`git status` do checkout principal igual ao de antes (` M tools/render_local.py` + os untracked de outras
sessões), `main` local ainda `behind 220` (estado de estação).


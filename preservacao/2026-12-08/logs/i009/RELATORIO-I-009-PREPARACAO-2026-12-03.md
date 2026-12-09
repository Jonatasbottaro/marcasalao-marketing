# RELATORIO I-009 — Preparacao da primeira integracao Hyperframes (2026-12-03)

Operacao: **I-009**. Modo: **preparacao e validacao. Nenhum merge executado, nenhum Draft alterado.**
Instrucao do titular: fechar a I-008 e preparar a integracao da PR #46 como primeira etapa, com
reconfirmação da deriva da #49, validacao da arvore combinada e parecer curto.

* `RAIZ` desta estacao: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
  (`git rev-parse --show-toplevel`).
* Janela de medicao: 03/12/2026 **02:29Z–02:41Z** (horas UTC proprias em cada sessao).
* Evidencias brutas: `<RAIZ>/.workspace/logs/i009/`.

## 1. Reconfirmacao dos ponteiros (02:29Z–02:30Z)

`git fetch origin --prune` + `git ls-remote origin` as 02:29:5xZ, e API as 02:30:29Z. Leitura direta,
sem herdar SHA de sessao anterior.

| Ref | SHA | Lido |
| --- | --- | --- |
| `refs/heads/main` | **`823d75198ee367ad5b0da4390677a54ff4daac1c`** | inalterado desde o merge da #48 (02/12 23:01:18Z) |
| #46 head `codex/hf006-trilha-a` | **`fa015939d`** | aberto, **Draft**, base **`main`** (`base.sha` `f07c1c9ac`, obsoleto), 4 commits, 6 arquivos +374/−11, `mergeable=True/clean`*, `updated_at` 02/12 20:27:54Z |
| #47 head `codex/hf006-hyperframes-production-consolidation` | `68761d8b4` | aberto, Draft, base = head da #46, 8 commits, 30 arquivos +1051/−7, `mergeable=True/clean`*, `updated_at` 02/12 20:27:44Z |
| #49 head `codex/ns001-hf-v11-visual-refinement` | **`fc98bb8fe8c2a508cc18c607b4bd101250936171`** | aberto, Draft, base = head da #47, **12 commits**, 28 arquivos +1336/−1, `mergeable=True/unstable`, `updated_at` 03/12 02:08:09Z |
| #41 head `codex/n003-operational-readiness` | `108a1146d` | aberto, Draft, base `main` (`a89604c5b`), `mergeable=False/dirty` — sem mudanca desde a I-008 |
| #50 head `docs/i006-consolidacao` | `c8d56105f` (remoto) | aberto, Draft, base `main` `823d75198`, 3 commits, `mergeable=True/clean` |

\* **Aviso de referencia desatualizada, registrado de proposito:** o `updated_at` da #46 e da #47
(02/12 20:27Z) e **anterior** ao merge da #48 na `main` (23:01Z). O `mergeable_state` que a API devolve
para essas duas foi portanto computado contra uma `main` mais velha, e o `base.sha` reportado (`f07c1c9ac`
para a #46, `a89604c5b` para a #41) e o merge-base, nao o topo atual da base. A decisao desta operacao
**nao** se apoia nesse campo: apoia-se na medicao local `git merge-tree --write-tree origin/main <head>`,
que usa o `origin/main` real de `823d75198` (secao 3).

## 2. Deriva da PR #49: `05bcb96d8` → `fc98bb8fe`

Confirmado `git ls-remote`: o head remoto da branch e `fc98bb8fe…`, o SHA informado pelo titular.
Reconfirmado as 02:44:37Z por API (`i009-headbranch49.json`): o ponteiro de
`refs/heads/codex/ns001-hf-v11-visual-refinement` **ainda e** `fc98bb8fe8c2a508cc18c607b4bd101250936171`
e `updated_at` da PR segue `2026-12-03T02:08:09Z` → **nenhuma deriva nova** desde o pin do titular. A base
`codex/hf006-hyperframes-production-consolidation` continua em `68761d8b4` = head da #47, ou seja a cadeia
#46 → #47 → #49 segue **linear e intacta**.

| Verificacao | Resultado |
| --- | --- |
| `05bcb96d8` e ancestral de `fc98bb8fe`? | **SIM** (`git merge-base --is-ancestor`) → avanco **aditivo, fast-forward**. Nao houve reescrita de branch publicada, nem force-push |
| Commits novos | 2: `4ccda1a` "docs(ns001): descreve o CI do PR #49 sem fixar head que ja avancou" (02/12 23:07) e `fc98bb8` "docs(ns001): remove contagem de commits do relatorio" (23:08), autor `zwork` (estacao da IDE 2) |
| Diff `05bcb96d8..fc98bb8fe` | **1 arquivo**: `M docs/homologacao/n004/NS001-HF-V11-REVISAO-VISUAL.md`, **+4/−3** |
| Diff excluindo `docs/` | **vazio** → nenhum codigo, asset, allowlist, workflow ou teste alterado |
| Classificacao da revisao (item 2 do briefing) | **somente documentacao narrativa de metadados** (paragrafo de CI e o item 5 do handoff). Nao toca codigo executavel, nao toca assets, nao toca a allowlist do tenant |
| Arvore do commit | `90ecc92cd…` → `e2e0eea33…` (muda só o blob daquele `.md`) |

**Consequencia para a evidencia de testes:** a I-008 mediu `05bcb96d8` e a arvore combinada `C3'`. Como
todos os blobs nao-`docs` sao identicos, a evidencia anterior **transferiu por identidade de blob**, e nao
por suposicao. Ainda assim a faixa `--fast` foi **reexecutada** na nova arvore combinada como confirmacao
de integridade (secao 4), porque custa ~6 min e nenhum render.

## 3. Arvore combinada revalidada no head novo

`git merge-tree --write-tree` (in-memory) + `git commit-tree` em objeto solto, sem criar ref e sem tocar
em nenhuma branch. Log: `i009-stack.log`.

| Degrau | Resultado | Arvore | Commit local |
| --- | --- | --- | --- |
| P1 `main 823d75198` × #46 `fa015939d` | **rc=0 limpo** | **`0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6`** | `c88737955` |
| P2 P1 × #47 `68761d8b4` | **rc=0 limpo** | `14991276df3d…` | `a28ce75e4` |
| P3 P2 × **#49 `fc98bb8fe`** | **rc=0 limpo** | `8086de8c9542…` | `909fef1a7` |
| P4 P3 × **#41 reconciliada `0899ac700` (T0)** | **rc=0 limpo** | **`80eb5893b4f72feac8fd4c45b9519dd8beaeddc7`** | `84256f1f0` |
|Controle Q3 P2 × #49 `05bcb96d8` (head da I-008) | rc=0 limpo | `7f3f4f0207ce…` | `d488f19ff` |
|Controle Q4 Q3 × T0 | rc=0 limpo | **`e3e3d94f4fd6…`** | `fa86d7985` |

* **Zero conflitos nos quatro degraus**, incluindo a reconciliacao dos documentos (T0 ja carrega a uniao
  dos 4 conflitados + a correcao factual no registro do I-005).
* **Controle de qualidade do metodo:** o caminho com o head antigo (Q4) reproduz exatamente a arvore
  `e3e3d94f4fd6…` da I-008 (`C3'`). A escada desta operacao esta, portanto, calibrada sobre a medicao
  anterior.
* **Arvore final I-009 (`80eb5893b4f7`) vs arvore final I-008 (`e3e3d94f4fd6`):** diferenca de **1
  arquivo** — `docs/homologacao/n004/NS001-HF-V11-REVISAO-VISUAL.md` — e **zero diferenca fora de
  `docs/`**. A arvore combinada **continua valida**.
* `merge-tree C4 × #41-publicado (108a114)` = **mesma arvore** `80eb5893b4f7` (rc=0): o conteudo da #41
  ja esta integralmente na pilha via T0, pois `108a114` e ancestral de `0899ac7` (confirmado por
  `merge-base --is-ancestor`). Nao ha conteudo da #41 por absorver depois do P4.

## 4. Testes na nova arvore combinada

* Worktree de teste: `<RAIZ>/.workspace/worktrees/i009-tree`, `HEAD=84256f1f0`,
  `tree=80eb5893b4f7`, `git status --porcelain --untracked-files=all` = **0** antes da corrida.
* `platform/dist` provisionado a partir da worktree da I-008 (**272 arquivos**) — etapa que a tentativa 1
  da I-008 omitiu e invalidou aquela corrida.
* Ambiente: Python **3.15.2**, Node **v26.13.1**, FFmpeg/FFprobe **9.1** portaveis em
  `<RAIZ>/.workspace/tools/ffmpeg/` (preflight passou, `ffmpeg` e `ffprobe` resolvidos em forma POSIX),
  `REQUIRE_RENDER=1`, `PYTHONUTF8=1`.
* **`python tools/run_tests.py --fast --json` → `total=513 passed=511 failed=0 errors=0 skipped=2
  ok=true dur=344.4s`, `exit_fast=0`** (02:34:03Z → 02:39:54Z). **Identico** ao previsto e medido na
  `C3'` da I-008 (`513/511/0/0/2`, 324,8 s).
* Skips **nomeados por re-execucao direta** do modulo, nesta arvore:
  `tools.tests.test_render_hyperframes.RendererVersionTest.test_versao_reflete_runtime_instalado`
  → `runtime HyperFrames nao instalado nesta estacao`;
  `tools.tests.test_render_hyperframes.HyperframesDiagnosticTest.test_rejects_symlink_escape`
  → `symlink nao permitido: [WinError 1314]`. Ambos sao condicao de estacao, nao defeito.
* Banda `--render` **nao reexecutada** (33,4 min de render real) por razao tecnica declarada: os blobs
  de codigo e teste sao byte-identicos aos da `C3'` (secao 2 e 3), e a I-008 ja fechou `229/228/0/0/1`
  com `masters_diff=0` nessa mesma arvore de codigo. `archivesGuard` nao se aplicou (raiz de archives da
  worktree vazia; a blindagem dos masters fica em `<RAIZ>/.workspace/archives`, fora da worktree, e a
  corrida `--fast` nao renderiza).
* **Nenhum teste referencia o arquivo de documentacao que mudou.** `git grep` na arvore `84256f1f0` por
  `NS001-HF-V11-REVISAO-VISUAL` so retorna outro `.md` (`NS001-HF-V11-PR-DRAFT.md`); `tools/` nao contem
  nenhuma ocorrencia de `docs/homologacao` nem de `MAPA-DOCUMENTAL`. A faixa `--fast` confirmou isso na
  pratica: 513 casos, mesmas contagens.

## 5. Gates remotos no head `fc98bb8fe`

Leitura as 02:30:29Z e re-leitura as 02:41:01Z (`i009-checks-49new.json`, `i009-checks-49new-2.json`):

| Gate | Situacao 02:30Z | Situacao 02:41Z |
| --- | --- | --- |
| `ubuntu-latest · HyperFrames 0.9.103` | **success** (2,8 min) | success |
| `windows-latest · HyperFrames 0.9.103` | **success** (8,5 min) | success |
| `ubuntu-latest · render real` (run 47017267400) | in_progress | in_progress, **32,8 min** |
| `windows-latest · render real` (run 47017267400) | in_progress | in_progress, **32,8 min** |
| `ubuntu-latest · render real` (run 47017259270) | in_progress | in_progress, **32,8 min** |
| `windows-latest · render real` (run 47017259270) | in_progress | in_progress, **32,8 min** |

* **6 check-runs = 2 execucoes de workflow neste head** (runs `47017267414` HyperFrames e os dois runs de
  render `47017267400`/`47017259270`), nos dois sistemas. A contagem em tres niveis da I-008 (§4.5)
  permanece a leitura correta: **check-runs ≠ execucoes ≠ gates semanticos**.
* `mergeable_state=unstable` da #49 e **por check pendente**, nao por conflito: `mergeable=True`.
* Prazo esperado: os quatro renders da I-008 fecharam entre **58,6 e 72,7 min**. Inicio 02:08Z → fecho
  previsto entre **03:06Z e 03:21Z**. Esta operacao aguarda o fechamento antes de qualquer recomendacao
  de merge na #49.
* O teto de 90 min do job `render-real` **so chega com a #41**; nos heads da #49 atuais o job nao declara
  teto (default 360 min). A vigilancia P2 registrada na I-008 permanece.

## 6. Gates das PRs #46 e #47 (primeira etapa)

`i009-checks-fa015939d.json`, `i009-checks-68761d8b4.json`, lidos as 02:36Z.

| PR | head | check-runs | Resultado |
| --- | --- | --- | --- |
| **#46** | `fa015939d` | **4** (2 gates × 2 sistemas) | **4/4 `success`** — HyperFrames ubuntu 2,1 min, windows 6,3 min; render real ubuntu 39,4 min, windows 41,8 min (run 46933100048) |
| #47 | `68761d8b4` | **10** | **10/10 `success`** — HyperFrames 1,9/2,4 min e 9,0/10,2 min; render real ubuntu 40,5/49,5/49,6 min, windows 73,2/72,5/71,8 min |

* #46 fecha em **um par de execucoes** (so `pull_request`): o diff da #46 toca `docs/migracao-hyperframes/`,
  que **nao** esta nos `paths:` de `push` de `local-render-validation.yml` da epoca — por isso 4 check-runs,
  nao 6. Nada esta pendente.
* Dado novo util para o risco da #41: na #47 o render do windows levou **73,2 min** — acima dos 72,7 min
  da I-008. Com o teto de 90 min que a #41 introduz, a folga cai para **~16,8 min (~19%)**.

## 7. PR #46 — dossie de integracao (item 4 do briefing)

| Campo | Valor medido |
| --- | --- |
| HEAD | **`fa015939d`** (`codex/hf006-trilha-a`), 4 commits, `updated_at` 02/12 20:27:54Z; **sem deriva** desde a I-008 |
| Diff | 6 arquivos, **+374/−11**: `tools/produce_video.py` (+29/−7), `tools/render_hyperframes.py` (+11/−2), `tools/tests/test_produce_video.py` (+86), `tools/tests/test_render_hyperframes.py` (+14), `docs/migracao-hyperframes/HF-006-RELATORIO-CONSOLIDACAO.md` (+191 novo), `docs/migracao-hyperframes/MATRIZ-DE-MIGRACAO.md` (+29/−7) |
| Conteudo | **Trilha A — roteamento explicito de motor no CLI e versao do renderer no manifesto** + testes. Exactly o item que a I-008 §7 classificou como entrada do debito P1 do `--renderer` blindada por teste |
| Base real | `base.ref = **main**`. `base.sha` `f07c1c9ac` (merge #38) esta **23 commits atras** do topo, mas e **ancestral linear** do proprio head da #46 (`f07c1c9ac..fa015939d` = os 4 commits da PR) |
| `mergeable` | API: `True/clean` (**computado antes** do merge da #48 — ver aviso da secao 1). Medicao autoritativa local: `merge-tree origin/main × fa015939d` = **rc=0, limpo** |
| Arvore pos-merge prevista | **`0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6`**. Metodo validado por precedente: o mesmo calculo para a #48 previu `920ce0b8f…`, que e exatamente a arvore do merge real `823d75198` |
| Checks | **4/4 `success`** no SHA exato (secao 6) |
| Protecao da `main` | `required_status_checks`: **desabilitado** (endpoint devolve 404 "Required status checks not enabled") → nenhum check bloqueia o merge. `required_pull_request_reviews`: **`required_approving_review_count: 1`**, `dismiss_stale_reviews: false`, `require_code_owner_reviews: false`, `require_last_push_approval: false`. `enforce_admins: true`. `allow_force_pushes`/`allow_deletions`/`lock_branch`/`block_creations`: nao bloqueantes no corpo lido |
| Revisoes da #46 | **0 revisoes** (`/pulls/46/reviews` vazio), mesma situacao de #47 e #49 |
| Precedente empirico | **#48 foi mesclada com 0 revisoes**: timeline `ready_for_review` 23:01:05Z → `merged` 23:01:19Z, 14 s depois, autor `Jonatasbottaro`, `committer=GitHub <noreply@github.com>`. Ou seja: o merge da primeira etapa **nao fica bloqueado** pela regra de aprovacao, e foi feito **pelo GitHub** (merge commit), nao por push local |
| Estado Draft | **`draft: true`** → o GitHub **nao** permite merge de PR Draft. A sequencia empirica da #48 e o caminho: `ready_for_review` e entao merge. **Isto e alterar estado de Draft, o que o briefing desta instrucao proibe sem autorizacao especifica** |
| Configuracao do repo | `allow_merge_commit: true`, `allow_squash_merge: true`, `allow_rebase_merge: true`, **`delete_branch_on_merge: false`**, `allow_update_branch: false` |
| Preservacao dos ramos | `delete_branch_on_merge=false` no repo, entao o merge **nao** apaga `codex/hf006-trilha-a`. Isto e essencial: **#47 tem base em `codex/hf006-trilha-a`** e **#49 tem base em `codex/hf006-hyperframes-production-consolidation`**. Excluir ramo da cadeia quebra as PRs filhas |
| Metodo exigido | `merge_method: "merge"` (merge commit, `--no-ff` equivalente), **sem squash e sem rebase**, com **pin do SHA** `fa015939d` no corpo da chamada |
| `merge_commit_sha` atual na API | `77a30d491` — objeto de test-merge do GitHub, **ausente neste clone** (`git cat-file -t` falha). Nao usar como referencia de resultado esperado; o esperado e a arvore `0b85d0c1a` |

## 8. Estado da PR #50 e do relatorio I-008 (item 7 do briefing)

* O que a PR #50 publicada (`c8d56105f`) contem, contra `823d75198`:
  `A docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md`,
  `M docs/README.md`, `M docs/governanca/MAPA-DOCUMENTAL.md` (3 arquivos, +979/−2).
* **Nao contem o relatorio I-008.** `git log --all --diff-filter=A -- docs/auditorias/RELATORIO-I-008*`
  esta **vazio**: o I-008 existe **somente** em `<RAIZ>/.workspace/logs/i008/`, fora do Git, porque a
  autorizacao (v) ainda nao foi dada.
* **O commit local pendente nao foi publicado.** `git log c8d56105f..b026efd` = `b026efd docs(i006):
  fecha a banda --render da arvore reconciliada com a tabela por suite` (1 commit ahead). Ele altera
  apenas `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` e **nao** altera os dois indices
  (`delta de indice entre #50 remota e local = 0`). **Permanece exclusivamente nesta estacao.**
* Consequencia pratica: enquanto `b026efd` nao for enviado, a PR #50 mostra 3 commits e a tabela por
  suite da banda `--render` de T0 nao existe em nenhum ref versionado. Cada push nessa branch dispara
  **4 execucoes de render real** (§4.5 da I-008), entao o envio deve ser **um**, deliberado.

## 9. Conflitos documentais restantes (item 8 do briefing)

Comparacao `C4 × #50` (as duas variantes, remota `c8d56105f` e local `b026efd` — **comportamento
identico**), com os estagios `merge-tree` byte-identicos aos da I-008:

| Arquivo | Estagios (base/ours/theirs) | Natureza |
| --- | --- | --- |
| `docs/README.md` | `43c72e2e2` / `4092e05e3` / `248957f38` | **1 conflito real de linha** + acrescimos lado a lado |
| `docs/governanca/MAPA-DOCUMENTAL.md` | `b4b4ddd96` / `f90807a74` / `4c6bb5405` | **0 conflito real de linha**; so acrescimos concorrentes na mesma posicao |

Analise por chave de linha (diff `i009-conflitos-real.txt`):

* **Acréscimo so da pilha (7 linhas em cada arquivo):** as 6 auditorias N-003, o parecer da PR #40 e o
  relatorio final N-003. Vem com a #41/T0.
* **Acréscimo so da #50 (1 linha em cada arquivo):** a linha do
  `RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md`.
* **Conflito real (so em `docs/README.md`, 1 linha):** a linha do I-005, que os dois lados reescreveram
  com **o mesmo fato e palavras diferentes** —
  pilha: `… incidente de limpeza com juncao; corrigido na branch e **integrado pela PR #48** (merge 823d751, 02/12/2026)`;
  #50: `… incidente de limpeza com juncao; **integrado pela PR #48** (merge 823d751, 02/12/2026) |`.
  Diferenca **cosmetica** (a pilha acrescenta "corrigido na branch e"; a #50 e mais curta). Resolucao =
  escolher uma das duas; nenhuma informa se perde.
* **Nenhum conteudo se perde por uniao**, e o conflito **nao mudou** com a deriva da #49: os blobs em
  estagio sao os mesmos que a I-008 registrou, porque `T4` e `C3'` tem `docs/README.md` e
  `MAPA-DOCUMENTAL.md` identicos (`4092e05e3`, `f90807a74`).
* Rascunhos de resolucao gerados nesta operacao: `.workspace/logs/i009/resolvido-README.md`
  (164 linhas) e `resolvido-MAPA-DOCUMENTAL.md` (289 linhas), produzidos por
  `i009-resolve-docs.py` com **0 marcadores de conflito** e o acrescimo da #50 inserido apos a ancora
  `JOB-PRESO-EM-RUNNING-I005`. A variante de texto da linha do I-005 neles e a da **pilha**; e uma
  escolha cosmetica, nao uma decisao de conteudo.

## 10. Preservacao e coordenacao com a IDE 2

| Item | Resultado |
| --- | --- |
| Branches da IDE 2 | **nenhuma escrita**. `codex/ns001-hf-v11-visual-refinement` (#49), `codex/hf006-trilha-a` (#46), `codex/hf006-hyperframes-production-consolidation` (#47), `codex/n004-campaign-readiness`, `codex/ns001-v29*` intactas. Nenhum rebase, squash, force-push ou exclusao |
| Naturaleza do avanco da #49 | aditiva (fast-forward), por push da propria estacao da IDE 2 (`zwork`, 02/12 23:07–23:08). Esta operacao apenas **leu** o objeto ja baixado pelo `git fetch --prune` |
| `origin/main` | nenhuma escrita; `git fetch` foi a unica operacao de rede no Git |
| Checkout principal | `## main...origin/main [behind 174]`, `M tools/render_local.py` (de outra sessao) **intacto**, untracked preservados; nenhuma troca de branch |
| Worktrees | **24** registradas (23 no fecho da I-008 + `i009-tree`, criada por esta operacao). Nenhuma worktree alheia movida ou removida |
| Simbolicos/juncoes | nenhum reparse point na raiz (varredura da I-008, nenhuma criacao nova) |
| `robocopy /MIR` | nao usado |
| Caches compartilhados | nenhum removido; `<RAIZ>/.workspace/archives` apenas lido |
| Campanhas | nenhuma publicacao, agendamento ou alteracao |

## 11. Pendencia

* **RESOLVIDA na I-010 (03:26:37Z):** os 4 jobs de render real do head `fc98bb8fe` **fecharam todos
  `success`** — ubuntu 40,1 min e 61,6 min; windows 57,7 min e **70,4 min**. Placar final da #49:
  **6/6 `success`, 0 pendentes, 0 falhas, 0 skips** (`i010/re-fc98bb8fe.json`). A secao 5 fica como
  registro da medicao intermediaria (02:30Z e 02:41Z).

## 12. Parecer curto (item 8 do briefing)

Medido nesta estacao, lido direto do GitHub e do Git, sem herdar SHA de sessao anterior.

**1. SHA atual da PR #46.** `fa015939d` — branch `codex/hf006-trilha-a`, 4 commits, 6 arquivos
+374/−11, base **`main`**. **Sem deriva** desde a I-008 (`updated_at` 02/12 20:27:54Z). Pin para o merge:
`fa015939d…` exato.

**2. Resultado dos checks.** #46: **4/4 `success`** no SHA exato (HyperFrames ubuntu 2,1 min / windows
6,3 min; render real ubuntu 39,4 min / windows 41,8 min). #47: **10/10 `success`**. #49: 2/6 `success`
(gates HyperFrames) e **4 renders ainda `in_progress`** as 02:44Z — ver condicao no item 7. Nenhum
`failure` e nenhum `skipped` em nenhuma das tres.

**3. Estado da PR #49.** Aberta, **`draft: true`**, head `fc98bb8fe` confirmado tambem pelo ponteiro da
branch as 02:44:37Z (sem deriva nova apos o pin do titular). `mergeable=True`, `mergeable_state=unstable`
**so por check pendente**. A revisao nova e **1 arquivo de `docs/`** (+4/−3), zero codigo, zero asset,
zero allowlist, zero workflow. Avanco **aditivo/fast-forward** (`05bcb96d8` e ancestral) — nenhuma reescrita
de branch publicada.

**4. Validade da arvore combinada.** **Valida.** Escada `main 823d75198` × #46 × #47 × #49(novo) × #41(T0)
= **4 degraus, 0 conflitos**, arvore final `80eb5893b4f7`. Contra a `C3'` da I-008 a diferenca e **1
arquivo de `docs/`** e **nada fora de `docs/`**. Testes: **513/511/0/0/2, `ok=true`** na arvore nova, com
os 2 skips nomeados por condicao de estacao. O metodo esta calibrado: o caminho com o head antigo
reproduz `e3e3d94f4fd6` (a arvore da I-008), e o mesmo calculo para a #48 previu exatamente a arvore do
merge real `823d75198`.

**5. Conflitos documentais restantes.** **1 linha**, em `docs/README.md`: a celula do I-005, reescrita
pelos dois lados com o mesmo fato (a pilha acrescenta "corrigido na branch e"). `MAPA-DOCUMENTAL.md`:
**0 conflito real**, so acrescimos concorrentes na mesma posicao. Nada se perde por uniao; rascunhos
resolvidos ja gerados e verificados sem marcadores (`resolvido-README.md`, `resolvido-MAPA-DOCUMENTAL.md`).
**Importante:** esse conflito **so existe na etapa #50/T0** — ele **nao toca** a PR #46 nem as etapas #47/#49.

**6. Risco de integracao.** **Baixo para a primeira etapa.** `merge-tree origin/main × fa015939d` = rc=0
limpo, arvore pos-merge prevista `0b85d0c1a3a8…`, checks 4/4, base `main`, `delete_branch_on_merge=false`
(ramo da cadeia preservado), nenhum arquivo compartilhado com a #47/#49 alem de `MATRIZ-DE-MIGRACAO.md` ja
reconciliado na escada. Riscos residuais declarados: (i) a protecao exige 1 aprovacao mas **a #48 foi
mesclada com 0 revisoes** — a regra nao bloqueia de fato, entao a governanca depende da decisao do titular,
nao do GitHub; (ii) o `mergeable_state` da API para #46/#47 esta **obsoleto** (computado antes do merge da
#48) — a decisao apoia-se no merge-tree local; (iii) `allow_update_branch: false` + `allow_squash_merge:
true` = os botoes da UI podem **squashar** e reescrever a cadeia — o merge deve ser **API com
`merge_method: "merge"`** e pin de SHA, como na #48.

**7. Autorizacao exata necessaria para iniciar o primeiro merge.** Duas coisas, explicitas e separadas:

* **(A) Sair do estado Draft da PR #46** — `ready_for_review` em `Jonatasbottaro/marcasalao-marketing#46`.
  Esta instrucao probe: *"Nao desmarque Draft sem autorizacao especifica."* Sem isto o GitHub recusa o merge.
* **(B) Executar o merge** de #46 em `main` por API, com `merge_method: "merge"` (merge commit, sem squash,
  sem rebase), `sha: "fa015939d…"` como pin condicional, **sem** `delete_branch` (a base da #47 e este ramo),
  seguido de `git fetch` + validacao da `main` (SHA, arvore == `0b85d0c1a3a8…`, 1 parent de cada lado,
  `git status --short`).

Formulacao minima suficiente: **"Autorizo retirar o estado Draft da PR #46 e mescla-la na main com
merge commit, pin `fa015939d`, sem squash, sem rebase e sem excluir o ramo."** Nada nessa autorizacao
alcansa #47, #49, #41 ou #50.

Prontuario preparado (item 4 do briefing): `PRONTUARIO-46.sh` nesta pasta. Ele documenta os dois passos,
re-pina o head antes de qualquer escrita, exige `merge_method: "merge"`, compara a arvore pos-merge com
`0b85d0c1a3a8…` e roda a validacao da `main`. **Nao foi executado**: testado apenas no caminho de bloqueio,
que sai com `rc=65` e `0` chamadas de rede sem os dois marcadores de autorizacao explicitos
(`I009_DRAFT_OK`, `I009_MERGE_OK`).

**Condicao de contorno.** Esta operacao **nao** recomenda abrir a #46 antes do fecho dos 4 renders da #49,
porque o item 1 do briefing manda aguarda-los e o veredito da cadeia depende deles. A recomendacao e:
**fechar a banda da #49, reportar o placar, e entao pedir (A)+(B) para a #46** — a etapa #46 em si ja esta
verde e pronta independentemente desse resultado.

## 13. Fecho

**Pos-scrito (03:18Z):** as autorizacoes (A)+(B) desta secao foram concedidas pelo titular as 03:13Z e
executadas na operacao **I-010**. Merge `ffb397add251feca7b08769727aaa9851b11d4ce`, arvore real
`0b85d0c1a3a8…` **igual a prevista acima**. Ver
`<RAIZ>/.workspace/logs/i010/RELATORIO-I-010-INTEGRACAO-46-2026-12-03.md`. O passo 1 do prontuario
(`PATCH {"draft":false}`) mostrou-se **no-op** e foi substituido pelo GraphQL usado na #48; corrigido em
I-010 secao 2.1.

* **Nenhum merge executado. Nenhum estado Draft alterado. Nenhum push, rebase, squash, force-push, deploy
  ou publicacao. Nenhuma campana tocada. Nenhuma branch da IDE 2 escrita. Nenhuma nova frente aberta.**
* Unicas escritas desta operacao: arquivos sob `<RAIZ>/.workspace/logs/i009/` (fora do Git) e a worktree
  `i009-tree`. `git fetch origin --prune` foi a unica operacao de rede no Git; as chamadas de API foram
  somente leitura (`GET`).


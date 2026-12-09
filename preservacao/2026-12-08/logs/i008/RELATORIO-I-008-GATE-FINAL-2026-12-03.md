# RELATORIO I-008 — Gate final da integracao Hyperframes (2026-12-03)

Operacao: **I-008**. Modo: **auditoria e testes**. Nenhuma integracao remota, nenhuma mudanca de
estado de Draft, nenhum push, nenhum squash, nenhum force-push, nenhuma publicacao de campanha.

* `RAIZ` desta estacao: `git rev-parse --show-toplevel` = checkout principal deste repositorio.
* Janela de medicao: 02/12/2026 23:40Z ate 03/12/2026 (consultas marcadas com hora UTC propria).
* Executor: IDE 1. Todas as evidencias brutas em `<RAIZ>/.workspace/logs/i008/`.
* Convencao de datas nos titulos: UTC. `2026-12-03` aqui = 03/12 UTC (madrugada de 02/12 local,
  UTC-3). Os relatorios I-005/I-006 usam data local; a diferenca e de horas, nao de fato.

## 1. Escopo e o que esta proibido

Validar a integracao **conjunta** das PRs #41, #46, #47 e #49 sobre a `main` ja integrada pela #48.
Esta operacao nao implementa funcionalidade, nao refatora, nao altera campanhas e nao modifica
branches da IDE 2. As tres medacoes de teste existentes (banda `--fast`, banda `--render` por suite,
gate G7) foram preservadas e reaproveitadas por identidade de blob, nao por suposicao.

## 2. Estado confirmado na API e no Git (03/12, 00:45Z–01:34Z)

| Ref | SHA | O que e | Estado lido |
| --- | --- | --- | --- |
| `origin/main` | **`823d75198ee367ad5b0da4390677a54ff4daac1c`** | merge da PR #48 (I-005) | inalterado desde 23:01:18Z; `git fetch origin --prune` as 00:46Z e `git ls-remote` as 01:02Z confirmaram **0 commits novos** |
| #41 head | `108a1146d8d479025773c6b7628d37f9fefad2c5` | `codex/n003-operational-readiness` | aberta, **Draft**, `updated_at` 2026-12-02T18:26:16Z, 17 commits, 31 arquivos +2955/-65 |
| #41 base | `a89604c5b5a861e9a2e80a74135e1a876ec038e8` | merge da PR #40 | **ancestral** de `origin/main` (SIM) |
| T0 | `0899ac7007c05b8731a4b3d0ed6b519da2300121` | reconciliacao local da #41 (pais `823d751` + `108a114`) | local, **nao enviada**, sem PR |
| #46 head | `fa015939d` | Trilha A — roteamento/auditoria | aberta, Draft, base `f07c1c9ac`, 6 arquivos +374/-11 |
| #47 head | `68761d8b4` | Trilha B — composicao nativa NS-001 HF v1 | aberta, Draft, **base = head da #46**, 30 arquivos +1051/-7 |
| #49 head | `79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f` → **`05bcb96d86d70e4f54b56b1926fa3c8a405cdbad`** (deriva detectada as 01:02Z; so-leitura, ver §4.1) | HF v1.1 — refinamento visual nativo | aberta, Draft, **base = head da #47**, 28 arquivos +1335/-1 |
| #50 head | `c8d5610` (**remoto**; local `b026efd`, ahead 1 — ver §8) | `docs/i006-consolidacao` (relatorio I-006) | aberta, Draft, base `823d75198`, 3 arquivos +979/-2 no remoto (+1090/-2 com o commit local) |

### 2.1 Correcao de registro desta operacao

A nota de sessao anterior desta operacao afirmou que a protecao da `main` **nao** continha
`required_pull_request_reviews`. **Afirmacao incorreta, corrigida aqui.** O erro foi de leitura: o
corpo de `GET /branches/main/protection` desta estacao nao traz a chave
`required_pull_request_reviews`; o sub-endpoint dedicado `GET
/branches/main/protection/required_pull_request_reviews` responde **HTTP 200** com configuracao
ativa. O texto do relatorio I-006 (secao J, linha de protecao) estava **certo** e nao houve mudanca
concorrente na protecao. Evidencia: `i008-protection-raw.json` e `i008-req-reviews.json`.

Protecao atual da `main`, lida as 00:45:31Z:

| Regra | Valor |
| --- | --- |
| `required_status_checks` | ausente/404 — **nenhum check obrigatorio** |
| `required_pull_request_reviews` | **ativo**: `required_approving_review_count: 1`, `dismiss_stale_reviews: false`, `require_code_owner_reviews: false`, `require_last_push_approval: false` |
| `enforce_admins` | `true` |
| `required_signatures` / `required_linear_history` / `allow_force_pushes` / `allow_deletions` / `lock_branch` / `block_creations` / `required_conversation_resolution` / `allow_fork_syncing` | todos `false` |
| rulesets | `GET /branches/restricted` = 404 (recurso indisponivel em repositorio pessoal); nenhum ruleset aplicado |

**Por que a exigiencia de revisao nao travou os merges de hoje.** O repositorio e **publico**
(`private: false`, `visibility: "public"`, `permissions.admin: true`) e as duas PRs mescladas hoje
foram fechadas pelo proprio titular **sem nenhuma revisao registrada**:

| PR | `merged` | `merged_by` | `merged_at` | reviews |
| --- | --- | --- | --- | --- |
| #40 | true | Jonatasbottaro | 2026-12-02T18:05:10Z | **0** |
| #48 | true | Jonatasbottaro | 2026-12-02T23:01:18Z | **0** |
| #41, #46, #47, #49, #50 | — | — | — | **0** cada |

Ou seja: `required_approving_review_count: 1` esta **declarado mas nao em forcado** neste
repositorio publico para quem tem acesso de escrita. Consequencia pratica para I-008: a revisao
obrigatoria **nao** e bloqueio para a pilha; o bloqueio real e apenas conteudistico (secao 3). Isso
nao autoriza remover a regra — registra-se que a protecao de revisao hoje nao produz efeito, o que e
uma descoberta de governanca relevante para a proposta de required checks do I-006 (secao J).

### 2.2 Terceira passada de reconfirmacao (01:28Z) — nenhum head da #41/#46/#47/#50 mudou

`i008-pr{41,46,47,50}-3.json` + `i008-pr49-2.json`, mesma API, apos o fecho da banda oficial em T0:

| PR | head | base | `mergeable` / state | `draft` | `updated_at` |
| --- | --- | --- | --- | --- | --- |
| #41 | `108a1146d` (inalterado) | `main` @ `a89604c5b` | **false / dirty** | **true** | 2026-12-02T18:26:16Z (inalterado) |
| #46 | `fa015939d` (inalterado) | `main` @ `f07c1c9ac` | true / **clean** | **true** | 2026-12-02T20:27:54Z |
| #47 | `68761d8b4` (inalterado) | **`codex/hf006-trilha-a`** @ `fa015939d` | true / **clean** | **true** | 2026-12-02T20:27:44Z |
| #49 | `05bcb96d8` (sem nova deriva) | **`codex/hf006-hyperframes-production-consolidation`** @ `68761d8b4` | true / unstable | **true** | 2026-12-03T00:50:26Z |
| #50 | `c8d56105f` (remoto inalterado) | `main` @ `823d75198` | true / **clean** | **true** | 2026-12-03T00:08:16Z |

Tres leituras desta tabela importam para o parecer:

1. **Nenhuma deriva nova** desde 01:02Z: os unicos campos que se moveram foram os de #49 (ja cobertos
   em §4.1/§4.2). `origin/main` segue `823d75198` — o ponteiro local `main` esta 174 atras e **0 a
   frente**, e nao foi tocado (§9).
2. **Os cinco continuam `draft=true`**, exceto a #41 que segue Draft tambem: nenhuma autorizacao de
   sair de Draft foi executada nesta operacao.
3. O `mergeable_state` de **#47 e #49 nao descreve a `main`** — a base dessas PRs e o ramo da PR
   anterior da cadeia. A afirmacao de que a cadeia entra na `main` sem conflito vem da escada local de
   `merge-tree` (§5.6), nao da API.

A **unica escrita local** desta operacao na linha documental foi o commit `b026efd` em
`docs/i006-consolidacao` (worktree `i006-docs`, fechando I-006 Q.3.1-A/B). **Nao enviado**: a
operacao I-008 e "sem merge, deploy ou publicacao", entao o push fica como autorizacao pendente no
parecer (item 15). Enquanto nao for enviado, o head remoto da #50 permanece `c8d56105f`.

### 2.3 Quarta passada de reconfirmacao (01:57:30Z) — zero deriva, fechando o item 2 do brief

Ultima conferencia antes do parecer, com as cinco PRs na mesma consulta e `git ls-remote` ao lado.
**Nenhum valor mudou desde a §2.2:**

| PR | head | base | `mergeable`/state | `draft` | `updated_at` |
| --- | --- | --- | --- | --- | --- |
| #41 | `108a1146d` | `a89604c5b` | false / **dirty** | true | 2026-12-02T18:26:16Z |
| #46 | `fa015939d` | `f07c1c9ac` | true / clean | true | 2026-12-02T20:27:54Z |
| #47 | `68761d8b4` | `fa015939d` | true / clean | true | 2026-12-02T20:27:44Z |
| #49 | `05bcb96d8` | `68761d8b4` | true / unstable | true | 2026-12-03T00:50:26Z |
| #50 | `c8d56105f` (remoto) | `823d75198` | true / clean | true | 2026-12-03T00:08:16Z |

`git ls-remote origin` na mesma hora: `refs/heads/main` = **`823d75198…`** (inalterado desde o merge da
#48) e `refs/heads/codex/ns001-hf-v11-visual-refinement` = **`05bcb96d8…`** — a branch da IDE 2 **nao
voltou a se mover** depois do push documental de 00:50Z, entao o head pinado em §4.5 e o head real no
momento desta reconfirmacao. Vale ainda a ressalva do item 12(f): entre esta consulta e o ato do merge a
branch pode andar de novo, entao **re-pin no momento do merge**, nao reuso deste SHA.

## 3. PR #41 — diagnostico de `mergeable = false`

Consulta individual as 00:41Z e repetida as 00:46:21Z, mesmo resultado:

```
mergeable = False    mergeable_state = "dirty"    merge_commit_sha = None
state = open         draft = true                 updated_at = 2026-12-02T18:26:16Z
base = a89604c5b (main)   head = 108a1146d (codex/n003-operational-readiness)
```

Classificacao exigida pela secao 3 do brief:

| Hipotese | Veredito | Evidencia |
| --- | --- | --- |
| **Conflito real** | **SIM** | `git merge-tree --write-tree --name-only 823d75198 108a1146d` → `CONFLICT (content)` em `docs/README.md`, `docs/contexto/ESTADO-ATUAL.md`, `docs/governanca/CI-E-PRS.md`, `docs/governanca/MAPA-DOCUMENTAL.md`. Reproduzido localmente, sem GitHub. |
| **Base modificado** | **SIM, e a causa do surgimento** | base da #41 = `a89604c5b` (merge #40); `origin/main` = `823d75198` (merge #48), que e **descendente direto** do base. 4 commits separam: `761dff2` (fix I-005), `1457f7e`, `07b9462` (docs I-005) e o merge `823d751`. Os tres documents I-005 tocam exatamente as linhas de indice/conteudo que a #41 reescreveu. |
| **Condicao transitoria do GitHub** | **NAO** | `mergeable_state` esta `dirty`, nao `unknown`/`behind`; o campo nao oscilou entre as duas consultas; e o conflito e reproduzido mecanicamente por Git local, independentemente do GitHub. |
| **Mudanca concorrente** | **NAO** | head da #41 parado desde 18:26:16Z; `origin/main` sem commits novos desde 23:01:18Z; nenhuma ref da pilha se moveu na janela (exceto a #49, que avancou antes da janela desta operacao e ja foi remediada no I-006 Q.4.3). |
| **Outra restricao (protecao, checks, Draft)** | **NAO** | nenhum `required_status_checks`; `enforce_admins: true` nao gera `dirty`; o estado `dirty` e anterior a qualquer avaliacao de review. `merge_commit_sha = None` e **consequencia** do conflito: enquanto dirty, o GitHub nao produz o teste de merge. |

Escopo do conflito: **exclusivamente documental**. `git merge-tree` marca `Auto-merging` sem
conflito em `docs/contexto/PROXIMOS-PASSOS.md` e em `tools/run_tests.py`; nenhum arquivo de codigo
ou teste conflita. Por isso a reconciliacao foi feita por **uniao de conteudo** (I-006 Q.3), nao por
decisao de engenharia.

Estado da remediacao ja preparada: **T0 = `0899ac700...`** elimina os quatro conflitos (merge-tree
`823d75198 x T0` → rc=0, zero conflitos, arvore `06e0638cb`). A branch publicada **nao** foi
reescrevida — nenhum push, nenhum rebase, nenhum force-push.

**Reconfirmacao as 01:02:20Z** (`i008-refresh.sh`): terceira leitura individual da #41 com o mesmo
resultado — `mergeable=False`, `mergeable_state=dirty`, `rebaseable=False`, `merge_commit_sha=None`,
`draft=true`, `updated_at=2026-12-02T18:26:16Z` **inalterado** e head ainda `108a1146d`. Como
`updated_at` nao mudou, a PR **nao** recebeu push: o `dirty` persiste pela mesma causa (base atrasado
em relacao a `823d75198`), e nao por muda de conteudo na branch. A #41 e a **unica** das cinco PRs
abertas em estado `dirty`; #46/#47 estao `clean` e #49/#50 `unstable` (checks em andamento), o que
separa os dois fenomenos.

## 4. PR #49 — gates distintos no head `79fe146c6`

Leitura as 00:47:03Z por `GET /actions/runs?head_sha=...` (a API `/commits/{sha}/check-suites`
deste endpoint devolve stubs sem `event`/`workflow` e **nao** serve para esta distincao; registrada
como limitacao).

**3 execucoes = 2 workflows distintos.** Quantidade de execucao nao e quantidade de gate.

| # | `event` | workflow | jobs | status |
| --- | --- | --- | --- | --- |
| run `46996165629` | `pull_request` | `.github/workflows/hyperframes-validation.yml` | `ubuntu · HyperFrames 0.9.103` **success** (1m55s), `windows · HyperFrames 0.9.103` **success** (7m03s) | concluido |
| run `46996165658` | `pull_request` | `.github/workflows/local-render-validation.yml` | `ubuntu · render real` **success** (23:36:35Z→00:25:45Z), `windows · render real` **success** (23:36:35Z→00:34:38Z) | concluido |
| run `46996156480` | `push` | `.github/workflows/local-render-validation.yml` | `ubuntu · render real` **success** (23:36:31Z→00:25:39Z), `windows · render real` **in_progress** (23:36:31Z→) | **pendente** |

Agregado de check-runs no head: **6 check-runs, 5 `success`, 1 `in_progress`, 0 falha, 0 `skipped`**
na matriz de jobs. O unico nao concluido esta no contexto `push` do gate de render — o gate
equivalente no contexto `pull_request` ja fechou `success` nos dois sistemas. Nenhum resultado foi
tratado como sucesso por estar `in_progress`.

Gates que **nao** executaram neste head, com o motivo estrutural (e nao como falha):

| workflow | gatilho declarado | por que nao rodou na #49 |
| --- | --- | --- |
| `platform-validation.yml` | `push`/`pull_request` em `platform/**` ou no proprio arquivo | o diff da #49 (28 arquivos) nao toca `platform/`. A pilha inteira toca `platform/` em **0 arquivos** (medido em `C3` vs `main`) |
| `studio-frontend-ci.yml` | `tools/studio/frontend/**`, `tools/studio/index.html`, `tools/studio/app.js`, `tools/video_studio.py`, 2 arquivos de teste, ou o proprio arquivo | a #49 nao toca nenhum desses caminhos |
| `temporal-pilot-ci.yml` | `orchestration/temporal/**`, `docs/planejamento/TEMPORAL-01...`, ou o proprio arquivo | fora do escopo das quatro PRs |
| `video-preview.yml` | `push` de `02-reels-shorts/*.mp4` / `*/*.mp4`, e `release` | a #49 versiona PNG/MP4? nao: sao 6 PNGs + woff2 + js; nenhum `.mp4` em `02-reels-shorts/` |

Seguranca do adaptador, G7 e bytes canonicos do vendor (o que o brief pede como gate da #49): o
arquivo `renderers/hyperframes/tests/security.test.mjs` contem os 4 testes (ACH-01 + 3 G7:
`vendor JS do NS-001 tem bytes canonicos no Git (sem conversao de EOL)`, `projeto nativo NS-001 HF
v1 esta pinado na allowlist do tenant`, `alteracao nao revisada no projeto NS-001 sai da
allowlist`). Rodou **verde nos dois sistemas** no contexto `pull_request` (run `46996165629`). A
secao 5 demonstra que o **blob desse arquivo e identico na arvore combinada**, entao a evidencia
remota vale para a pilha, nao so para a #49 isolada.

Duplicidade estrutural confirmada: `local-render-validation.yml` declara os mesmos `paths:` em
`push` e em `pull_request` e inclui o proprio arquivo — cada push em branch com diff em `docs/**`
ou `tools/**` gera **dois** pares de renders reais. E a razao do par `push`/`pull_request` acima e o
motivo pelo qual a contagem de execucoes nao pode ser lida como contagem de gates.

### 4.1 Deriva do head da #49 detectada as 01:02Z — o head **mudou durante esta operacao**

A reconfirmacao exigida pelo item 2 do brief (`i008-refresh.sh`) pegou a branch avancando:

| campo | valor anterior | valor agora |
| --- | --- | --- |
| head da #49 | `79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f` | **`05bcb96d86d70e4f54b56b1926fa3c8a405cdbad`** |
| commits | 9 | **10** |
| `updated_at` | 2026-12-02T23:3xZ | **2026-12-03T00:50:26Z** |
| `mergeable` / `mergeable_state` | true / (anterior) | **true / `unstable`** |
| diff | — | 28 arquivos, +1335/−1 |

O commit novo (`05bcb96`, *"docs(ns001): fecha a verificacao de CI do PR #49 no relatorio e no corpo
da PR"*) e **exclusivamente documental**: `git diff --stat 79fe146..05bcb96` =
`docs/homologacao/n004/NS001-HF-V11-PR-DRAFT.md` (+9/−3) e
`docs/homologacao/n004/NS001-HF-V11-REVISAO-VISUAL.md` (+29/−11). Nenhum arquivo de `tools/`,
`tests/`, `renderers/`, `tenants/` ou `.github/` muda. Os SHAs pinados de #41, #46 e #47 continuam
**identicos** aos da pilha (`i008-refresh.sh`: "#41 head IGUAL", "#46 head IGUAL", "#47 head IGUAL").

**Origem do push (atribuida, nao inferida):** `git branch -r --contains 05bcb96` devolve
`origin/codex/ns001-hf-v11-visual-refinement` — o ramo da **IDE 2** de onde a #49 parte. A worktree
local `ns001-hf-v11` esta em `05bcb96` exatamente. Portanto a deriva e trabalho concorrente de outra
estacao/sessao na propria branch da PR, e e o caso que o item 2 do brief mandou distinguir ("mudanca
concorrente"). Esta operacao **nao** escreveu nessa branch: nenhuma leitura da §4 teve contra-
escrita, e o `git fetch --prune` e os `git show <ref>:<arquivo>` sao so-leitura de objetos.

`mergeable_state=unstable` **nao** e conflito: o mesmo valor aparece na #50, e a chave `mergeable`
continua `true`. A API marca `unstable` quando ha checks em andamento ou nao obrigatorios ainda sem
resultado — exatamente o caso abaixo. A distincao importa porque `dirty` (#41) e bloqueio real e
`unstable` (#49, #50) e transitario.

Gates re-medidos no **head novo** as 01:03Z (`i008-new49-checkruns.json`,
`i008-new49-runs.json`, `i008-new49-status.json`):

| # | `event` | workflow | jobs | status |
| --- | --- | --- | --- | --- |
| 1 | `pull_request` | `hyperframes-validation.yml` | `ubuntu · HyperFrames 0.9.103` **success**, `windows · HyperFrames 0.9.103` **success** | concluido |
| 2 | `pull_request` | `local-render-validation.yml` | `ubuntu · render real`, `windows · render real` | **in_progress** |
| 3 | `push` | `local-render-validation.yml` | `ubuntu · render real`, `windows · render real` | **in_progress** |

Agregado: **6 check-runs — 2 `success` (HyperFrames nos dois sistemas) e 4 `in_progress` (render
real, dois por evento)**. `combined/status` = `pending` com **0 contexts** (nenhum check de status
externo). Nenhum dos 4 foi tratado como verde por estar em andamento.

O par `push`/`pull_request` do render real voltou a rodar por um motivo estrutural agora provado por
leitura do arquivo: `local-render-validation.yml` lista **`docs/**` nos `paths:` de `push` e de
`pull_request`**, entao um commit só de documentacao re-dispara os dois. Ja
`hyperframes-validation.yml` declara `on: pull_request` + `workflow_dispatch` — **sem `push`** — e por
isso o push documental nao gerou execucao dele. Consequencia direta para a proposta de required
checks (item (d) do I-006): exigir `* · render real` significa esperar ~8 minutos de matriz toda vez
que um PR receber *qualquer* edicao de documentacao, enquanto exigir `* · HyperFrames 0.9.103` so roda
em PR. Isso e argumento tecnico a favor de pinar o gate de motor por nome de job e nao o de render
por evento de push.

A arvore combinada foi **reconstruida sobre o head novo** e a equivalencia foi provada, nao
suposta — ver §5.4.

### 4.2 Remedicao as 01:21Z — mesmo head, gates ainda abertos, `mergeable=true` confirmado

Segunda passada de API (`i008-pr49-2.json`, `i008-new49-checkruns-2.json`), exigida pelo item 4 do
brief para nao tratar `in_progress` como sucesso:

| campo | valor 01:21Z | leitura |
| --- | --- | --- |
| head | `05bcb96d8` | **sem nova deriva** desde 01:02Z (branch parou de andar durante a operacao) |
| `mergeable` / `mergeable_state` | **true / `unstable`** | a #49 **nao tem conflito** com `origin/main`; o estado e so os checks em aberto |
| `draft` | **true** | estado Draft **intacto** — esta operacao nunca escreveu na PR |
| check-runs | **6 — 2 `success` + 4 `in_progress`** | identico a 01:03Z; nenhum dos 4 virou verde por leitura |
| workflows distintos | 3 execucoes: `pull_request` HyperFrames (concluido), `pull_request` render (aberto), `push` render (aberto) | **2 gates logicos** (motor, render) x 2 eventos, nao 4 gates |
| tempo decorrido dos 4 jobs de render | **33,2–33,3 min** desde 00:50:3xZ | ~~`timeout-minutes: 45` no workflow~~ — **alegacao retratada em §4.3**: o teto de 45 min pertence a outro workflow |

**Risco registrado e depois RETRATADO (ver §4.3):** escrevi que os quatro jobs de `render real`
estavam acima de 30 min com teto de 45 min, o que faria o gate poder morrer por timeout. **A
premissa estava errada** — conferi o YAML do head `4fda0a806` arquivo por arquivo, e
`local-render-validation.yml` **nao declara `timeout-minutes` nenhum** (0 ocorrencias). O
`timeout-minutes: 45` que medi existe em `hyperframes-validation.yml:24`, cujo job ja fechou
`success`; o outro workflow com teto explicito e `temporal-pilot-ci.yml:44` (15 min). Sem teto
declarado, o padrao do GitHub (360 min por job) vale, entao **nao ha risco de timeout iminente** nesta
faixa de duracao. O que permanece valido do paragrafo: enquanto os quatro jobs tiverem
`conclusion = null`, o julgamento e **inconclusivo para o gate de render**, conforme a regra do item 6
do brief ("nao declarar verde se houver teste obrigatorio inconclusivo"). A reconfirmacao final fica a
cargo do monitor dedicado e deve ser transcrita para o item 8 do parecer antes de qualquer GO.

O que a re-medicao **ja** resolve: a derivacao da #49 nao alterou a avaliacao de integridade da pilha
(§5.4, blobs identicos), e a #49 **nao** e candidato a bloqueio de merge por conflito — o unico
`dirty` da cadeia continua sendo a #41 (§3).

### 4.3 Terceira passada as 01:45:38Z — retracao do "risco de timeout" e duracao real do gate

Medida nova (`i008-new49-checkruns-3.json`, jobs de `47006588482` em
`i008-run49-pr-jobs.json`, historico em `i008-render-runs-history.json`). Continua **6 check-runs**:
2 `success` (motor HyperFrames: ubuntu 2,3 min, windows 7,7 min) e **4 `in_progress`** (render real,
2 por evento) com **55,0–55,1 min** decorridos desde `00:50:3xZ`.

**Retracao fundamentada (2 erros na §4.2, um atrasando o outro).**

1. **O teto de 45 min nao existe neste workflow — neste head.** Conferido arquivo por arquivo no head
   `4fda0a806`: `local-render-validation.yml` = **0** ocorrencias de `timeout-minutes`;
   `platform-validation.yml` = 0; `studio-frontend-ci.yml` = 0; `video-preview.yml` = 0. As
   ocorrencias estao em `hyperframes-validation.yml:24` (45 min, job que **ja** fechou `success`) e
   `temporal-pilot-ci.yml:44` (15 min). Sem teto declarado, o padrao do GitHub e 360 min por job.
   **Atencao: essa conclusao e especifica do head da #49; a #41 introduz `timeout-minutes: 90` no job
   `render-real`, e a pilha `C3'` carrega esse teto — ver §4.4, que retifica a generalizacao.**
2. **A baseline de 33 min era tempo decorrido, nao duracao esperada.** Os "33,2–33,3 min" de §4.2
   eram `agora − inicio` no instante da leitura. O historico do proprio workflow (12 execucoes mais
   recentes, todas `completed/success`) mostra duracao total de **58 a 74 min**:

| head | evento | duracao | conclusao |
| --- | --- | --- | --- |
| `1e242e5` | push / pull_request | 60,2 / 61,4 min | success |
| `32e7614` | push / pull_request | 58,1 / 71,0 min | success |
| `79fe146` | push / pull_request | 70,9 / 58,1 min | success |
| `12e1f9e` | push / pull_request | 61,3 / 73,7 min | success |
| `c8d5610` (branch da #50) | push / pull_request | 59,7 / 73,3 min | success |
| **`05bcb96`** | push / pull_request | **55,3 min ate agora** | **in_progress** |

Logo os 55 min atuais estao **dentro da distribuicao normal** desse gate, e nao ha motivo tecnico para
esperar `cancelled`. O veredito permanece **inconclusivo** apenas porque `conclusion` ainda e `null`
(regra do item 6 do brief) — **nao** porque o job ameaca estourar teto. Correcao de metodo registrada:
uma alegacao de risco de timeout so vale se o teto for lido **no arquivo do job medido**; citar um
numero de outro workflow e o que transformou leitura correta em conclusao errada.

**Subproduto util para a proposta (d) de required checks.** O gate de render custa **~1 h por evento**,
e o disparo em `push` de documentacao e redundante (o mesmo conteudo renderiza duas vezes: `push` +
`pull_request`, porque `paths:` inclui `docs/**`). Tornar "render real" um check obrigatorio na main
impoe ~60–74 min de latencia de merge por PR que toque as paths, o que reforca a recomendacao de
(a) nao exigir o par de render para PRs documentais e (b) tirar `docs/**` das `paths:` de
`local-render-validation.yml` — ambos ja propostos, agora com o custo medido que os justifica.

### 4.4 Retificacao da propria retracao — o teto de render **existe, mas so a partir da #41**

A frase "o workflow de render nao declara teto" da secao acima e **verdadeira apenas para alguns
heads**, e eu a generalizei indevidamente. Contagem de `timeout-minutes` por ref (medida, nao
lembrada):

| ref | `local-render-validation.yml` | `hyperframes-validation.yml` | `tools/tests/test_ci_workflows.py` |
| --- | --- | --- | --- |
| `823d75198` main | **0** (sem teto → default 360 min) | 1 (45 min) | **NAO existe** |
| `fa015939d` #46 / `4fda0a806` #49 | **0** | 1 (45 min) | NAO existe |
| `108a1146d` #41 / `0899ac7` T0 | **1 → `timeout-minutes: 90`** | 1 (45 min) | **SIM** |
| `f325ab1` **`C3'`** | **1 → 90** | 1 (45 min) | **SIM** |

Ou seja: o teto de 90 min do job `render-real` **e da #41** (commit `3c8add2`,
`local-render-validation.yml:54`), e por isso os quatro jobs que rodam **agora** no head `05bcb96` da
#49 nao tem teto algum — o que explica a duracao de 58–74 min sem `cancelled`. O proprio YAML registra
a historia que a §4.2 confundiu:

> `# Teto acima da duracao medida do proprio job, que e' o maior do repositorio: sem teto,
> windows-latest · render real levou ~70 min em 577f63ab. O teto de 45 min cancelou o mesmo job em
> ebc07da ("The job has exceeded the maximum execution time of 45m0s"). Teto abaixo da duracao real
> e' vermelho programado.` — `local-render-validation.yml:50-53` em `C3'`

**A higiene nao e' so um YAML: e' um invariante executavel.** `tools/tests/test_ci_workflows.py` (da
#41, 4 casos, **verdes na faixa `fast` de `C3'`**) fixa: `test_01` todo job declara
`timeout-minutes`; `test_02` todo workflow declara `permissions:`; `test_03` o teto de
`render-real` >= `JOB_TIMEOUT_FLOORS = {"local-render-validation.yml": {"render-real": 90}}`;
`test_04` o teto declarado e inteiro positivo. O parsing e textual (job em indentacao 2, chave em 4),
porque a fabrica nao tem PyYAML — entao o guardiao enxerga **somente** o nivel de job.

**Tres consequencias para a decisao de integracao (vale para o item 13 do parecer):**

1. **Ordem importa para a higiene, nao para o conflito.** Se a cadeia **#46 → #47 → #49 entrar antes
   da #41** (a ordem recomendada em §5.6), a `main` continua com o gate de render **sem teto** —
   consumo possivel de 360 min por job pendurado — ate a #41 lands. Nao e bloqueio: e o estado atual,
   ja convivendo com ele. Mas nenhuma das tres PRs de motor melhora esse ponto; **so a #41 traz o
   teto e o teste que o impede de regredir**.
2. **Depois da #41, o teto vira 90 min contra uma distribuicao medida de 58,1–73,7 min.** Folga de
   **16,3 min (~22%)** acima do pior caso observado nos 10 runs recentes. E folga intencional e
   derivada de medicao — mas se um run futuro passar de ~85 min, o gate passa a poder **cancelar por
   teto**, que e exatamente a falha de `ebc07da`. Item de vigilancia P2: o primeiro run de render
   pos-#41 deve ser conferido; se encostar no teto, o piso de `JOB_TIMEOUT_FLOORS` e o YAML sobem
   **juntos**, no mesmo change (o `test_03` garante que nao da para subir um sem o outro).
3. **O `test_ci_workflows` so pode ficar verde na arvore combinada** — ele exige `timeout-minutes` em
   *todos* os jobs, inclusive os de `platform-validation.yml`/`studio-frontend-ci.yml`/
   `video-preview.yml`. Medido em `C3'`: faixa `fast` com 0 `failed`/0 `errors`, entao a igualizacao de
   `permissions:` + tetos que a #41 fez esta **inteira** na pilha, mesmo com `test_ci_workflows`
   aparecendo em `FAST_MODULES` pela primeira vez aqui.

Metodo, para nao repetir o erro: **contar a string no arquivo do job medido, por ref, antes de
afirmar qualquer teto** — `git show <ref>:.github/workflows/<arquivo> | grep -c timeout-minutes`.
Citar o numero de um workflow vizinho, como a §4.2 fez, transformou uma leitura correta em conclusao
errada duas vezes (primeiro "45 min de teto", depois "nenhum teto").

ETA observada pela distribuicao: fechamento por volta de **01:50Z–02:05Z**. O monitor dedicado
(`b59sqd253`) transcreve a conclusao real assim que `conclusion` deixar de ser `null`.

### 4.5 Fechamento dos gates no head `05bcb96` (01:54Z) — 3 execucoes, 2 workflows, 6 check-runs

A distincao que o item 4 do brief exigiu ("diferenciar `push` de `pull_request`" e "nao confundir
quantidade de execucoes com quantidade de gates distintos") so fecha resolviendo os **tres niveis** de
contagem, e para isso o `external_id` do check-run nao basta: ele devolve UUID, e o identificador
numeric do run esta embutido em `details_url`. Script `.workspace/tmp/i008/gate_detail.py`, saida em
`i008-gates-final-49.json`.

| run | `event` | workflow | job | status | duracao | janela |
| --- | --- | --- | --- | --- | --- | --- |
| `47006588254` | `pull_request` | Validar motor HyperFrames | `ubuntu · HyperFrames 0.9.103` | **success** | 2,3 min | 00:50:36→00:52:55 |
| `47006588254` | `pull_request` | Validar motor HyperFrames | `windows · HyperFrames 0.9.103` | **success** | 7,7 min | 00:50:36→00:58:15 |
| `47006578172` | **`push`** | Validar render local de prova | `ubuntu · render real` | **success** | 62,0 min | 00:50:32→01:52:30 |
| `47006578172` | **`push`** | Validar render local de prova | `windows · render real` | **success** | 58,6 min | 00:50:32→01:49:09 |
| `47006588482` | **`pull_request`** | Validar render local de prova | `ubuntu · render real` | **success** | 59,5 min | 00:50:36→01:50:05 |
| `47006588482` | **`pull_request`** | Validar render local de prova | `windows · render real` | **success** | 72,7 min | 00:50:36→02:03:19 |

**A contagem correta, nos tres niveis:** 6 check-runs = **3 execucoes** = **2 workflows** = **2 gates
semanticos distintos** (motor HyperFrames; render real), sendo o de render medido em **dois contextos
de evento**. Ler "6" como seis gates, ou "4 renders" como quatro gates de render, superestima a
cobertura: os dois pares de render real sao o **mesmo** plano de testes rodando duas vezes porque
`local-render-validation.yml` declara `docs/**` em `push` **e** em `pull_request` (§4.1).

Placar as 01:54Z: **5 de 6 `success`, 0 falha, 0 `skipped`, 1 `in_progress`**. O pendente esta no
contexto `pull_request` do render, e **nao** esta sendo contado como verde. Os tres ja concluidos
ficam em 58,6–62,0 min — dentro da distribuicao de 58,1–73,7 min da §4.3, ou seja: **nada sugere que
o quarto job va ultrapassar o historico**, e ele nao corre risco de cancelamento porque o head `05bcb96`
**nao contem a #41** e, portanto, nao tem `timeout-minutes` no job (default de 360 min, §4.4).

**Fechamento confirmado as 02:03:38Z (`i008-new49-checkruns-6.json`): 6 de 6 `success`, 0 falha, 0
`cancelled`, 0 `skipped`.** O ultimo job a fechar foi `windows-latest · render real` no contexto
`pull_request`: 00:50:36Z → **02:03:19Z = 72,7 min**. Duracoes finais dos quatro renders: **58,6 / 59,5
/ 62,0 / 72,7 min**.

Esse `72,7 min` e um dado novo que **endurece** a consequencia 2 da §4.4, e nao a suaviza: o teto de 90
min que vem com a #41 fica a **17,3 min (~19%)** do pior caso ja observado, e o historico completo do
gate (58,1–73,7 min) mostra que ~73 min **acontece de fato**, nao em teoria. Se um run encostar em
85–90 min, o gate passa a poder **cancelar por teto** — entao a vigilancia P2 proposta (conferir o
primeiro render pos-#41 e, se encostar, subir YAML e `JOB_TIMEOUT_FLOORS` juntos no mesmo change) deixa
de ser hipotetica e passa a ter um numero de referencia concreto: **72,7 min em janela de producao**.

Consequencia para o parecer: **a §4 inteira fecha verde por evidencia propria** — o gate de motor
(`hyperframes-validation.yml`, `pull_request`, ACH-01 + os 3 casos G7 nos dois sistemas) e o gate de
render nos **dois** contextos de evento. Com isso, o unico bloqueio que resta para um GO pleno e a
banda `--render` local da arvore combinada, que e o criterio de encerramento desta operacao (§6.3).

## 5. Arvore integrada descartavel (sem merge remoto)

Metodo: `git merge-tree --write-tree` + `git commit-tree` apenas. **Nenhuma ref criada, nenhum
branch de simulacao publicado, nenhum merge remoto.** Evidencia: `i008-stack-table.txt`,
`i008-final-commit.txt`, `i008-final-tree.txt`.

| passo | base | head | `rc` | arvore | conflitos |
| --- | --- | --- | --- | --- | --- |
| `main` x #41 **sem** reconciliar | `823d75198` | `108a1146d` | **1** | `d3e76dba7` | 4 documentos (secao 3) |
| `main` x #41 **T0 reconciliada** | `823d75198` | `0899ac700` | 0 | `06e0638cb` | nenhum |
| T0 x #46 | `0899ac700` | `fa015939d` | 0 | `321d5eb71` | nenhum |
| C1 x #47 | `636e80481` | `68761d8b4` | 0 | `a9ad74ee5` | nenhum |
| C2 x #49 | `46d89f6e7` | `79fe146c6` | 0 | **`f33d2d0d6`** | nenhum |
| T0 x #49 (atalho) | `0899ac700` | `79fe146c6` | 0 | **`f33d2d0d6`** | nenhum |

* Commit sintetico final da pilha: **`943476f795787967c14e2c8033c803980a35eac5`** (pais
  `46d89f6` + `79fe146`), arvore **`f33d2d0d6f87ba620a54cf780a3c14945beff9c8`**.
* Area de trabalho materializada para teste: `<RAIZ>/.workspace/worktrees/i008-stack` em HEAD
  detached `943476f`, `git status --short` vazio (checkout limpo). Criada por `git worktree add
  --detach` dentro da raiz, conforme AGENTS.md.
* **A pilha inteira nao tem um unico conflito** a partir da #41 reconciliada. O unico conflito do
  conjunto esta na #41 **nao** reconciliada.

### 5.1 A cadeia #46 → #47 → #49 e linear, nao tres mudancas independentes

`fa015939d` (head #46) **e** base da #47; `68761d8b4` (head #47) **e** base da #49; os tres sao
ancestrais de `79fe146c6`. Prova de equivalencia: a pilha sequencial e o atalho `T0 x #49` produzem
**a mesma arvore `f33d2d0d6`**. Consequencia: a ordem #46 → #47 → #49 e uma exigencia **formal** do
grafo de PRs (cada PR tem a anterior como base, e fechar a #49 sozinha traria o conteudo das duas
anteriores sem o registro delas), **nao** uma dependencia tecnica de merges. Nao ha risco de ordem
entre as tres; ha risco de **registro**, se a #49 for integrada sem as anteriores estarem fechadas.

Ancestralidade contra a `main`: `f07c1c9ac` (base da #46) **ja esta** na `main`; os heads #46, #47 e
#49 **nao** estao; `a89604c5b` (base da #41) **ja esta** na `main`. Entre `origin/main` e o head da
#49 ha 21 commits proprios da branch.

### 5.2 Arquivos sobrepostos entre as PRs (razao pela qual a pilha precisava ser testada junta)

| arquivo | tocado por | desfecho no merge |
| --- | --- | --- |
| `tools/tests/test_tenant_contracts.py` | #41, #47 e #49 | merge automatico limpo; **#41 acrescenta 42 linhas** sobre o blob da #49 → blob da pilha difere do blob testado em CI. **Exige execucao local na arvore combinada.** |
| `tools/run_tests.py` | #41 (e transitivamente a pilha) | merge limpo; **+3 linhas** sobre o blob da #49 → runner da pilha difere do CI- medido. |
| `docs/migracao-hyperframes/HF-006-RELATORIO-CONSOLIDACAO.md` | #46 e #47 | limpo (a #47 continua o documento da #46) |
| `.gitattributes`, `tenants/marca-salao/guardrails.json` | #47 e #49 | limpo; blob da pilha **identico** ao do head da #49 → evidencia de CI aproveitavel |

### 5.3 Choque ainda nao mapeado: PR #50 (relatorio I-006) x pilha

* `git merge-tree 823d75198 c8d5610` → **limpo** (a #50 entra na `main` de hoje sem conflito).
* `git merge-tree C3 c8d5610` → **2 conflitos**, um hunk em cada arquivo:
  `docs/README.md` e `docs/governanca/MAPA-DOCUMENTAL.md`.
* Mecanismo: os dois lados acrescentam **linhas novas na mesma posicao** das tabelas de indice.
  O lado da pilha traz as linhas documentais da #41 (N-003); o lado da #50 traz a linha do
  relatorio I-006. Nenhum dos dois remove conteudo do outro.
* Resolucao proposta (aditiva, sem reescrever documentacao de terceiros): manter o bloco da pilha
  **e** inserir a linha do I-006 na sequencia cronologica da tabela. Diff exato e hunks em
  `i008/merged-README.md` e `i008/merged-MAPA-DOCUMENTAL.md`.
* Impacto na ordem de integracao: a **#50 vai depois** da #41, nao antes.

### 5.4 Reconstrucao da pilha sobre o head novo da #49 (derivacao provada)

Depois de `05bcb96` entrar na #49, a pilha foi refeita pelo mesmo metodo
(`git merge-tree --write-tree` + `git commit-tree`, sem ref e sem push):

| degrau | commit | resultado |
| --- | --- | --- |
| base | `823d75198` (`origin/main` pos-#48, sem deriva) | — |
| + #41 reconciliada | `0899ac7` (T0) | — |
| + #46 (`fa015939d`) | `636e804` | rc=0, sem conflito |
| + #47 (`68761d8b4`) | `46d89f6` | rc=0, sem conflito |
| + #49 (`79fe146c6`) | `943476f` = **C3** | rc=0, sem conflito |
| + #49 (`05bcb96d8`) | **`f325ab11f8b538d365a3fc92e089e00a4a8010b9` = C3'** | rc=0, sem conflito |

`git diff --stat C3 C3'` = **exactamente os 2 arquivos de documentacao** do §4.1 (27 insercoes, 11
remocoes). Os 11 blobs relevantes para teste foram comparados por SHA de objeto entre `C3` e `C3'` e
 sao **todos identicos**: `tools/produce_video.py`, `tools/render_hyperframes.py`,
`tools/tests/test_produce_video.py`, `tools/tests/test_render_hyperframes.py`,
`tools/tests/test_tenant_contracts.py`, `tools/run_tests.py`, `tools/video_studio.py`,
`tools/studio_queue.py`, `.gitattributes`, `tenants/marca-salao/guardrails.json`,
`renderers/hyperframes/tests/security.test.mjs`.

Decisao registrada: o plano de testes e a transferencia de evidencia por identidade de blob **nao
mudam**. A worktree `i008-stack` foi movida de `943476f` para `f325ab1` (detached, arvore limpa antes
e depois, `git status --porcelain` = 0 linhas) para que a medicao da §6 seja registrada contra o head
efetivo atual da cadeia. Todo numero desta secao passa a citar **C3' = `f325ab1`** como SHA medido,
com `C3` documentado como degrau intermediario equivalente em codigo.

### 5.5 Ancestralidade real da pilha (exigida pelo item 5 do brief)

`git merge-base --is-ancestor <ref> f325ab1` — nao "acha-se que contem", e teste de grafo:

| ref | o que e | ancestral de C3'? |
| --- | --- | --- |
| `823d75198` | `origin/main` pos-#48 | **SIM** |
| `0899ac7` | T0 — #41 reconciliada | **SIM** |
| `108a1146d` | head publicado da #41 | **SIM** (via T0) |
| `fa015939d` | head da #46 | **SIM** |
| `68761d8b4` | head da #47 | **SIM** |
| `79fe146c6` | head anterior da #49 | **SIM** |
| `05bcb96d8` | head **atual** da #49 | **SIM** |
| `c8d56105f` | head da #50 (relatorio I-006) | **NAO** — confirma §5.3: a #50 entra depois da pilha |

Pais de `C3'`: `46d89f6` (degrau #47) + `05bcb96` (head da #49). Commits acima da `main`: **43**.
Diff contra `origin/main`: **91 arquivos, +5727/−86**, distribuidos em `renderers/` 45, `docs/` 22,
`tools/` 18, `.github/` 4, `tenants/` 1, `.gitattributes` 1. Por extensao: 23 `.md`, 15 `.json`,
13 `.py`, **11 `.png`**, 10 `.html`, 4 `.yml`, 4 `.woff2`, 4 `.txt`, 2 `.js`, 2 `.css`, 1 `.mjs`,
1 `.jsx`, 1 `.gitattributes`. **Nenhum `.mp4`/`.mov`/`.webm`/audio** entra pela pilha — as unicas
midias novas sao 11 PNG de `renderers/hyperframes/compositions/marca-salao/ns001-hf-v1{,1}/assets/` e
4 `woff2` de `vendor/`, e nenhuma pasta `02-reels-shorts/` ou `04-legendas/` e tocada. A politica
VIDEO CLEAN (MKT-VIDEO-002) e a proibicao de alterar campanhas permanecem satisfeitas por construcao.

### 5.6 A ordem e escolha, nao obrigacao — a pilha sem a #41 converge para a mesma arvore

A re-medicao de 01:28Z (`i008-pr{41,46,47,49,50}-*.json`) mostrou que a cadeia **nao** e bloqueada pela
#41 — mas cuidado com a leitura do `mergeable_state` aqui, porque as bases nao sao todas a `main`:

| PR | `base.ref` | o que `mergeable_state` mede | valor |
| --- | --- | --- | --- |
| #41 | **`main`** | contra a `main` real (re-avaliado apos o merge da #48) | `false` / **`dirty`** |
| #46 | **`main`**, `base.sha=f07c1c9ac` (rotulo atrasado; `f07c1c9ac` e ancestor de `823d751`) | contra a `main`, com carimbo velho | `true` / `clean` |
| #47 | `codex/hf006-trilha-a` (= head da #46) | **contra o ramo da #46, nao contra a `main`** | `true` / `clean` |
| #49 | `codex/hf006-hyperframes-production-consolidation` (= head da #47) | **contra o ramo da #47** | `true` / `unstable` |
| #50 | **`main`** | contra a `main` | `true` / `clean` |

**Armadilha registrada:** o `clean` de #47 e #49 **nao** diz nada sobre a `main` — as duas PRs sao
encadeadas por base (`#49` sobre `#47` sobre `#46`). A prova de que a cadeia entra na `main` atual sem
conflito e local, pela escada `merge-tree`/`commit-tree` (`i008-b3.sha`), e nao pelo campo da API:

| degrau | operacao | `rc` | arvore → commit sintetico |
| --- | --- | --- | --- |
| B1 | `823d751` × #46 `fa015939d` | **0** | `0b85d0c1a…` → `ff6ca5d1b` |
| B2 | B1 × #47 `68761d8b4` | **0** | `14991276d…` → `108c3ef46` |
| B3 | B2 × #49 `05bcb96d8` | **0** | `7f3f4f020…` → **`4fda0a806`** |

**Zero conflito em todos os degraus.** B3 contra a `main`: 60 arquivos, +2754/−13. B3 contra C3':
**32 arquivos** de diferenca, todos da #41 — 4 `.github/workflows/*.yml`, 14 documentos (os 5
`AUDITORIA-*-N003-*`, `RELATORIO-FINAL-N003`, `PARECER-INTEGRACAO-PR-40`, os 3 de `docs/contexto/`,
`CI-E-PRS.md`, `MAPA-DOCUMENTAL.md`, `docs/README.md`, `arquitetura-fabrica.md` e 2 de homologacao),
1 JSX, 2 CSS e 8 arquivos de `tools/` (`run_tests.py`, `video_studio.py`, `release_audit.py`,
`ci_studio_astryx_browser.py` e 4 suítes, com `tools/tests/test_ci_workflows.py` **novo**). Nenhuma
midia entra so pela #41.

Duas perguntas que a ordem alternativa levanta, ambas respondidas por medicao:

1. **A ordem alternativa chega ao mesmo estado final?** `git merge-tree B3 × T0` → arvore
   **`e3e3d94f4fd6cf69b08d675a6fc7bcd79f248448`**, **identica** a arvore de `C3'` (`f325ab1`).
   **#46 → #47 → #49 → #41(T0)** e **#41(T0) → #46 → #47 → #49** dao o mesmo conteudo final, entao a
   medicao desta operacao vale para as duas ordens.
2. **Integrar a cadeia antes da #41 dispensa a reconciliacao?** **Nao.** `git merge-tree B3 ×
   108a114` (head **publicado** da #41) devolve `rc=1` com conflito nos **mesmos 4 arquivos**
   (`docs/README.md`, `docs/contexto/ESTADO-ATUAL.md`, `docs/governanca/CI-E-PRS.md`,
   `docs/governanca/MAPA-DOCUMENTAL.md`). O `dirty` da #41 e conteudo dela contra a `main` atual, nao
   efeito da ordem — **T0 continua obrigatoria em qualquer sequencia**.

Consequencia pratica, e a razao de medir em `C3'` e nao em B3: a superficie de testes de B3 esta
**contida** na de C3'. Previa estatica do `TestLoader` na worktree descartavel
`.workspace/worktrees/i008-b3` (checkout de B3, `git status --porcelain` = 0, criada so para esta
conferencia e removida na limpeza) contra a mesma previa em `i008-stack`:

| banda | B3 (sem #41) | C3' (com #41) | diferenca |
| --- | --- | --- | --- |
| `smoke` | 28 modulos / 439 casos | 29 / 444 | so em C3': `test_ci_workflows` (4 casos); `test_tenant_contracts` 10→11 |
| `fast` | 32 / 507 | 33 / 513 | so em C3': `test_ci_workflows`; `test_tenant_contracts` 10→11, `test_release_audit` 26→27 |
| `render` | 25 / 381 | 25 / 381 | **conjunto de modulos identico, zero divergencia de contagem** |

**B3 e subconjunto estrito de C3' nas tres faixas** — nenhum modulo ou caso existe em B3 que nao exista
em C3'. Uma faixa verde em C3' cobre por identidade de superficie o conteudo de teste que B3 teria,
com o acrescimo dos casos que so a #41 traz. Ressalva honesta: isso e prova de **cobertura de casos**,
nao de execucao de B3 como arvore isolada. Se a integracao parar em B3 (adiando a #41), o estado
publicado nao sera o estado medido — cada teste dele estara medido, mas a arvore em si nao.

## 6. Testes obrigatorios na arvore combinada (item 6 do brief)

### 6.1 O que pode ser reaproveitado, com a razao tecnica

A banda `--render` oficial esta em execucao na arvore **T0** (`0899ac7`, worktree `i006-rec41`,
inicio 00:40:53Z, `REQUIRE_RENDER=1`, FFmpeg portavel 9.1-essentials, Python 3.15.2, Node v26.13.1).
A pilha altera, sobre T0, apenas **2 modulos de producao** (`tools/produce_video.py`,
`tools/render_hyperframes.py`) e **3 arquivos de teste** (`test_produce_video.py`,
`test_render_hyperframes.py`, `test_tenant_contracts.py`). Identidade de blob entre a arvore
combinada `C3` e as cabecas ja medidas:

| arquivo | `C3` vs #46 | vs #47 | vs #49 |
| --- | --- | --- | --- |
| `renderers/hyperframes/tests/security.test.mjs` | difere | **IGUAL** | **IGUAL** |
| `tenants/marca-salao/guardrails.json` | difere | difere | **IGUAL** |
| `tools/produce_video.py` | **IGUAL** | **IGUAL** | **IGUAL** |
| `tools/render_hyperframes.py` | **IGUAL** | **IGUAL** | **IGUAL** |
| `tools/tests/test_produce_video.py` | **IGUAL** | **IGUAL** | **IGUAL** |
| `tools/tests/test_render_hyperframes.py` | **IGUAL** | **IGUAL** | **IGUAL** |
| `.gitattributes` | difere | difere | **IGUAL** |
| `tools/tests/test_tenant_contracts.py` | difere | difere | **difere** (+42) |
| `tools/run_tests.py` | difere | difere | **difere** (+3) |
| `tools/video_studio.py`, `tools/studio_queue.py` | difere | difere | difere — **mas identicos a T0**: a diferenca vem da #41, ja coberta pela banda em execucao |

Fecho transitivo das suítes alcancadas por `produce_video`/`render_hyperframes` (medido em `C3'`):

* **Reexecutar na arvore combinada — 14 suítes, 229 casos** (a previsao anterior dizia 222; a
  diferenca de **+7** esta explicada em §6.1-C) **custo previsto ~1824 s (30,4 min)** a partir das
  duracoes medidas em T0: `test_campaign_proof` (8,7s), `test_campaign_studio_e2e`
  (49,0s), `test_produce_video` (236,4s), `test_queue_process_restart` (57,7s),
  `test_recording_cuts` (175,1s), `test_scene_framing_preview` (132,1s), `test_studio_media`
  (192,3s), `test_studio_preflight` (42,4s), `test_studio_queue` (244,4s),
  `test_studio_queue_finalization` (154,4s), `test_studio_templates` (75,0s),
  `test_studio_video_api` (46,4s), `test_studio_work_backup` (15,2s), `test_video_studio` (387,4s).
  O tempo de `test_produce_video` e o unico subestimado: foi medido com 18 casos em T0 e roda com 25
  em `C3'`.
* **Transferir de T0 — 11 suítes, 152 casos, 995 s (16,6 min) evitados**: `test_audio_tts`,
  `test_derivative_formats`, `test_editorial_compose_render`, `test_factory_cli`,
  `test_multi_format`, `test_preset_runner`, `test_produce_carousel`, `test_produce_v3`, `test_r002_pilot`,
  `test_render_local`, `test_render_pipeline`.
* `--fast` completo na arvore combinada: obrigatorio, porque `test_tenant_contracts.py` e
  `run_tests.py` diferem do que a CI mediu no head da #49. Cobriu contratos multi-tenant,
  seguranca do adaptador no lado Python, manifestos, VIDEO CLEAN e selecao de motor/CLI.

### 6.1-A Previa estatica das faixas em `C3` (medida antes de executar)

`partition_modules` e `unittest.TestLoader` rodados na worktree `i008-stack` (sem executar teste
algum), gravados em `i008-loader-fast.json` e `i008-loader-fast-compare.json`. A previa foi colhida
com a worktree em `C3` (`943476f`) e vale para **`C3'` (`f325ab1`)** porque os blobs de
`tools/tests/**` e `tools/run_tests.py` sao identicos entre as duas arvores (§5.4); os drivers de
medição gravam o `HEAD` real de cada execucao no proprio JSON, entao nenhum numero aqui depende de
suposicao sobre o SHA.

| faixa | T0 `0899ac7` | `C3` `943476f` | delta |
| --- | --- | --- | --- |
| smoke / fast / render (modulos) | 29 / 33 / 25 | 29 / 33 / 25 | **0** — nenhuma suíte nova entrou nem saiu das faixas |
| `unclassified` / `absent` | 0 / 0 | 0 / 0 | 0 |
| casos da banda `fast` (TestLoader) | **512** | **513** | **+1** |
| erros de import na faixa `fast` | — | `{}` | — |

O **+1 esta explicado e nao e anomalia**: `test_render_hyperframes` passa de 5 para 6 casos com o
commit **`a856e275f0e746156fb7605fb89dd734887939e2`** — *"HF-006-B: testes do roteamento de motor e
da versao do renderer"*, ancestral de `fa015939d` (**PR #46**). O caso novo e
`test_versao_reflete_runtime_instalado`. Verificacao por `git show <ref>:tools/tests/…`: ausente em
`origin/main`, `823d751` e `0899ac7`; presente a partir do primeiro degrau da pilha (`636e804`) e em
todo o resto da cadeia. Nenhum outro modulo da faixa `fast` mudou de contagem.

Consequencia operacional: a banda `--fast` em `C3` **deve** reportar `total=513`. Se reportar 512, o
runner nao esta enxergando o arquivo da arvore combinada (problema de ambiente), nao "um teste a
menos". A mesma conferência esta gravada para a banda `render`: previsao de **374 casos** em `C3`,
dos quais 222 nas 14 suítes reexecutadas e 152 transferidos de T0.

**Previsao falsificavel do veredito do `--fast` em `C3'`** (antes de executar):

| campo | previsao | por que |
| --- | --- | --- |
| `total` | **513** | contagem estatica do TestLoader em `f325ab1` (`i008-loader-c3p-fast.json`) |
| `failed` / `errors` | **0 / 0** | nenhum modulo da faixa muda de comportamento por SO; a differença de conteudo e de assercoes ja verdes nas cabecas |
| `skipped` | **2** | o 1 skip ja medido em T0 **+** o caso novo `test_versao_reflete_runtime_instalado`, que faz `raise unittest.SkipTest('runtime HyperFrames nao instalado nesta estacao')` quando falta `renderers/hyperframes/node_modules/hyperframes/package.json` — **confirmado ausente** nesta worktree (`node_modules? NAO`) |
| `passed` | **511** | 513 − 2 |

Leitura correta dessa previsao: o caso novo **nao executa** nesta estacao. Ele so conta como evidencia
de CI (o `pull_request` da #49 roda `npm install` e a matriz ubuntu/windows). Um `skipped=1` em vez de
`2` significa que o skip de T0 deixou de acontecer (mudanca de ambiente), e um `skipped=0` com
`total=513` significaria que o runtime foi instalado entretanto — as tres leituras sao distintas e o
relatorio nao vai disfarca-las.

Os outros unicos pontos de skip condicional da faixa `fast` em `C3'` foram mapeados estaticamente:
`test_bootstrap_ffmpeg:212` (`ffmpeg real ausente` — **nao** dispara, o FFmpeg portavel esta no
`PATH`), `test_render_hyperframes:49`/`:56` (`symlink indisponivel` / `symlink nao permitido`) e os
pontos em `test_studio_mcp:202`, `test_tenant_contracts:493` e `test_workspace_doctor:517`. O
`run_tests.py --json` **nao enumera por modulo** quem pulou; a atribuição acima e por leitura de
codigo, e por isso a banda por suíte é o metodo que produz granularidade real.
**Correcao registrada apos a medicao (01:39Z) e a sonda (01:44Z):** a frase "o Windows desta estacao
ja foi a origem do skip em T0" era **conjectura nao verificada** e foi removida do texto. A previsao
acertou as contagens, e a **identidade** dos dois pulos hoje vem de sonda direta de ambiente
(`os.symlink` → WinError 1314; runtime HyperFrames ausente), com os demais sitios de skip
**descartados por inspecao da propria condicao** — tabela em §6.2.

### 6.1-B O contrato multi-tenant que so a arvore combinada exercita

`test_tenant_contracts.py` tem **11 casos em T0 e 11 em C3'** — a diferenca nao e de quantidade, e de
assercao. Comparacao por objeto Git (`i008-transfer.sh` + `git diff --stat`):

| arvore | hashes na allowlist de `tenants/marca-salao/guardrails.json` | lista esperada dentro do teste | consistentes? |
| --- | --- | --- | --- |
| T0 `0899ac7` | 2 | 2 | **sim** |
| #46 `fa015939d` | 2 | 2 | sim |
| #47 `68761d8b4` | 3 | 3 | sim |
| #49 `05bcb96d8` | 4 | 4 | sim |
| **C3' `f325ab1`** | **4** | **4** | **sim** |

A pilha nao cria um pin divergente: a allowlist de `C3'` e a da #49 (blob identico), e o `test_05b`
da arvore combinada espera exatamente as mesmas 4 entradas — incluindo
`58e3930171ed67c1565552fa29352fc61ccfe65ab816754f216e7015ae57afd7`, anotada no proprio codigo como
*"HF-007: NS-001 HF v1.1 (vendor com regra -text, hash unico por estacao)"*. Somado a isso, `C3'`
mantem **42 linhas que nenhum head da #49 tem** (`_collect_unsupported_keywords` e
`test_10_root_schemas_stay_within_the_interpreted_keyword_subset`), herdadas da #41. Essa e a razao
pela qual a §6 exige rodar os contratos na arvore combinada: a CI da #49 mede o arquivo **sem** o
conteudo da #41, e a CI da #41 **sem** os pins da #47/#49.

### 6.1-C Porque a banda `render` de `C3'` tem 381 casos e a de T0 tinha 374

A previa estatica do TestLoader (`i008-loader-t0-render.json` vs `i008-loader-c3p-render.json`)
mostra 25 modulos nas duas arvores e **um unico modulo com delta**:

| suíte | T0 `0899ac7` | `C3'` `f325ab1` | delta |
| --- | --- | --- | --- |
| `test_produce_video` | 18 | **25** | **+7** |
| demais 24 suítes da faixa | 356 | 356 | 0 |
| **total da faixa** | **374** | **381** | **+7** |

Os 7 casos novos — todos do commit `a856e27` da **PR #46**, sobre CLI e selecao de motor:

| caso | o que fixa |
| --- | --- |
| `test_hyperframes_delega_ao_adaptador_oficial` | `--renderer hyperframes` delega a `tools/render_hyperframes.py` |
| `test_hyperframes_plan_only_vira_skip_render` | `--plan-only` com motor HyperFrames nao renderiza |
| `test_hyperframes_rejeita_motion_plan_sem_delegar` | motion plan invalido e barrado **antes** da delegacao |
| `test_hyperframes_rejeita_preset_ffmpeg_sem_delegar` | preset do motor legado nao vaza para o HyperFrames |
| **`test_padrao_permanece_legado_sem_tocar_hyperframes`** | **o default `ffmpeg` do CLI cru esta pinned por teste** |
| `test_renderer_desconhecido_saida_2` | valor invalido de `--renderer` sai com codigo 2 |
| `test_falha_do_adaptador_e_propagada_sem_fallback` | **sem fallback silencioso**: falha do adaptador se propaga |

Duas consequencias. (1) O plano de reexecucao passa de 222 para **229** casos e o custo de
`test_produce_video` fica subestimado pela duracao medida em T0 (18 casos). (2) O penultimo caso
transforma a **divergencia de politica** da §7 em contrato executavel: inverter o default do CLI para
`hyperframes` **quebra `test_padrao_permanece_legado_sem_tocar_hyperframes`**, entao a divida P1 nao e
uma escolha de implementacao esquecida — e uma decisao blindada por teste na propria PR #46. Isso
altera o custo da remedicao (mudar default = mudar teste) e e o dado que faltava para o item (vi) do
parecer.

### 6.1-D Falsa suspeita resolvida: a pilha **não** perdeu remoções de `run_tests.py`

Durante a leitura do censo de arquivos, um `git diff main -> #46` de **duas pontas** mostrou a #46
como se ela **removesse** `"test_studio_readiness"` de `FAST_MODULES` e
`"test_studio_queue_finalization"` de `RENDER_MODULES`. Se isso fosse intenção real da PR, o fato de
os dois nomes continuarem presentes em `C3'` constituiria uma regressao silenciosa da particao de
testes — e o §6 nao poderia ser declarado conclusivo. Foi investigado antes
de fechar a faixa, com tres verificacoes independentes.

**(1) Identidade de blob** (`git rev-parse <ref>:tools/run_tests.py`):

| ref | papel | blob de `tools/run_tests.py` |
| --- | --- | --- |
| `f07c1c9a` | merge-base da #46 com a linha da main | `70ee8a9eeed4…` |
| `fa015939d` | head da **#46** | `70ee8a9eeed4…` — **igual ao seu proprio base** |
| `823d75198` | main (pos-#48) | `bf697d304968…` |
| `108c3ef46` | head da **#47** | `bf697d304968…` — **igual ao da main** |
| `4fda0a806` | head da **#49** | `bf697d304968…` — **igual ao da main** |
| `0899ac7` | T0 (#41 reconciliada) | `f2e251e16081…` |
| `f325ab1` | **`C3'`** | `f2e251e16081…` — **igual ao de T0** |

A #46 nunca tocou nesse arquivo: o blob do head dela e bit-a-bit o blob do base dela. #47 e #49
tambem nao (identicos a main). A diferenca que o diff de duas pontas mostrou e a da main ter
**acrescentado** linhas depois do fork da #46: `test_studio_queue_finalization` entrou por
`761dff2` (*fix(fila): liquida item em runtime quando a finalizacao aborta* — I-005) e
`test_studio_readiness` por `afaafa1` (*feat(studio): diagnostico de ambiente em camadas* — A-08/N-001),
ambos posteriores ao fork `f07c1c9a`. Comparar um head atrasado com a main atual **sem passar pelo
merge-base** faz um acresceno de terceiros aparecer como remocao do lado observado.

**(2) Diff no sentido da PR** (tres pontas, o que a aba *Files changed* do GitHub usa):

```
git diff --numstat 823d75198...fa015939d -- tools/run_tests.py  ->  (vazio: a PR nao toca o arquivo)
git diff --numstat 823d75198 f325ab1     -- tools/run_tests.py  ->  1  0
git diff --numstat 823d75198...f325ab1   -- tools/run_tests.py  ->  1  0
```

Ou seja: a #46 acrescenta **zero** linhas a esse arquivo, e a arvore combinada difere da main em
**exatamente 1 acresceno e 0 remocoes** — a linha `"test_ci_workflows"`, introduzida por `3c8add2` da
#41 dentro de `FAST_MODULES`. Contagem direta das tuplas (script `.workspace/tmp/i008/count_tuples.py`):

| ref | `FAST_MODULES` | `RENDER_MODULES` | `SMOKE_MODULES` (= FAST − 4 pesadas) |
| --- | --- | --- | --- |
| `823d75198` main | 32 | 25 | 28 |
| `fa015939d` #46 | 31 | 24 | 27 |
| `0899ac7` T0 | **33** | 25 | 29 |
| `f325ab1` `C3'` | **33** | 25 | 29 |

A linha extra em `#46` e so o fork antigo: a ramificacao nao ve `test_studio_readiness` (afaafa1) nem
`test_studio_queue_finalization` (761dff2) porque nasceu antes deles. `C3'` = main + `test_ci_workflows`,
sem nada a menos; os 29/33/25 conferem com a previa estatica do TestLoader (§6.1-A) e com a banda
`smoke 29` / `fast 33` / `render 25` medida em §5.6.

**(3) Mecanica do merge de tres vias**: com base `f07c1c9a`, o lado da #46 esta inalterado para esse
arquivo, entao o resolvedor toma o lado oposto por inteiro — que em `T0 x #46` e a versao de T0
(`636e804:tools/run_tests.py` = `f2e251e1…`). Nao houve "escolha" do merge; houve ausencia de muda
num dos lados. Um merge real da #46 na main **tambem nao** reverteria essas linhas, pela mesma razao.

**Consequencia para o parecer.** Nada muda em `C3'`: as duas tuplas continuam com os membros que a
main pos-#48 tem, `test_studio_queue_finalization` segue na faixa `render` (e por isso as 14 suítes de
`i008_render_suites.py` o incluem), e `test_studio_readiness` segue na `fast`. A suspeita esta
**encerrada como artefato de metodologia de diff**, registrada aqui porque o criterio do brief e
"nao declarar a arvore verde se algum teste obrigatorio estiver inconclusivo" — e ela teria tornado o
§6 inconclusivo se ficasse no cheiro. Licao operacional para as proximas auditorias: **censo de
conteudo de PR se faz com `A...B` (merge-base) ou com `git merge-tree`, nunca com `A B`**, salvo
quando o objetivo e justamente medir distancia bruta entre arvores.

### 6.2 Mapa de cada item obrigatório do brief → suíte e caso real em `C3'`

Extraído dos nomes de função em `f325ab1` (não de suposição sobre o que "cobriria" o quê). A
atribuicao de autoria foi conferida por **presenca por ref** (01:58Z, `git show <ref>:<arquivo> |
grep -c <nome>`): `test_07b_audio_declaration_is_measured_against_the_file` = **0** em `823d75198`
(main), **1** em `108a1146d` (#41), **1** em `f325ab1`; `test_10_root_schemas_stay_within_the_interpreted_keyword_subset`
= **0** na main, **1** em `C3'`. Os dois casos cited como "da #41" **so existem a partir da #41** — o
que e exatamente o argumento de que a faixa VIDEO CLEAN e a de contratos ganham cobertura com a pilha.
Tambem confirmados presentes em `C3'`: `test_05b_hyperframes_native_project_policy_is_validated`,
`test_09_ultimo_recurso_no_banco_mantem_invariantes` (I-22) e
`test_hyperframes_export_never_falls_back_when_tenant_is_not_ready`.

| item obrigatório do §6 | suíte em `C3'` | casos que provam o item | faixa |
| --- | --- | --- | --- |
| contratos multi-tenant | `test_tenant_contracts` (11), `test_tenant_scaffolder` (15) | `test_01_core_tenants_pass_contract_validation` … `test_09_clinica_vital_contracts_and_campaigns_on_disk`, **+ `test_10_root_schemas_stay_within_the_interpreted_keyword_subset`** (só existe na pilha, via #41) e **`test_05b_hyperframes_native_project_policy_is_validated`** (allowlist de 4 pins) | fast |
| segurança do adaptador HyperFrames (lado Python) | `test_render_hyperframes` (6) | `test_rejects_symlink_escape`, `test_run_adapter_rejects_unsafe_diagnostic_before_spawn`, `test_rejects_relative_outside_and_non_file_paths`, `test_checkpoints_do_not_duplicate_paths_or_adapter_stdout` | fast |
| segurança do adaptador (lado Node: ACH-01 + G7) | `renderers/hyperframes/tests/security.test.mjs` (4) | exige `npm install` em `renderers/hyperframes/` — **ausente nesta estação**; evidência vem da CI (`pull_request` da #49, ubuntu+windows, `success`), com blob idêntico em `C3'` | CI |
| regressões do I-22 | `test_studio_queue_finalization` (9) | `test_01_excecao_na_finalizacao_leva_a_estado_terminal` … `test_09_ultimo_recurso_no_banco_mantem_invariantes` — exatamente o conjunto do defeito de liveness/job preso | render |
| recuperação da fila | `test_queue_process_restart` (3), `test_studio_queue` (12) | `test_01_kill_midrender_preserves_delivery_and_resumes_pending`, `test_02_orphan_promotion_reconciles_single_review_version`, `test_03_native_project_snapshot_survives_process_restart`; `test_04_crash_recovery_fence_and_media_divergence_retry`, `test_08_native_project_snapshot_staging_divergence_retry_and_restart` | render |
| G7 e integridade do vendor | `test_tenant_contracts` (`test_05b`) + `security.test.mjs` | allowlist de `nativeProjectSha256Allowlist` confere **4 hashes** contra `tenants/marca-salao/guardrails.json` (consistência verificada estaticamente em §6.1-B); o par `-text`/bytes canônicos do vendor é o que o caso G7 do Node cobre | fast + CI |
| verificação dos manifestos | `test_bundle_attribution`, `test_publish_bundler`, `test_delivery_verify`, `test_studio_queue` | `test_07_sha256_integrity_and_manifest_v2` e os testes de manifesto das suítes de empacotamento | fast + render |
| VIDEO CLEAN | `test_release_audit` (27), `test_build_video` (13), `test_derivative_formats` (13), `test_render_pipeline` (39) | `test_07_audio_policy_violation_fails`, **`test_07b_audio_declaration_is_measured_against_the_file`** (da #41), `test_no_audio_injection`, `test_audio_input_rejected`, `test_comando_clean_sem_audio_e_sem_legenda`, `test_cli_produce_video_aceita_clean`, `test_06_fonte_sem_audio_rejected` | fast + render |
| CLI / seleção de motor | `test_produce_video` (18), `test_render_hyperframes`, `test_factory_cli` (8), `test_studio_queue` (`test_10_generic_hyperframes_review_selects_current_draft`) | roteamento `--renderer ffmpeg|hyperframes` e a delegação a `render_hyperframes.main`; a exceção do default `ffmpeg` no CLI cru fica registrada como dívida P1 (§7), não como falha de teste | fast + render |

**Nenhum item obrigatório fica sem execução própria nesta estação**, com **uma única exceção**: a
suíte Node de segurança do adaptador (`security.test.mjs`), que depende de `npm install` autorizado
(item **(iv)** do parecer). Para ela a operação usa evidencia transferível por identidade de blob +
CI verde, e declara isso como **evidencia de CI**, não como medição local.

**Pertinencia de faixa medida no proprio `f325ab1` (01:57Z), nao lembrada da doc:** a coluna "faixa"
acima foi conferida contra as tuplas de `tools/run_tests.py` (blob extraido para
`.workspace/tmp/i008/run_tests_c3p.py`). `FAST_MODULES` = linhas 61–94 (33), `RENDER_MODULES` = 97–122
(25), `HEAVY_CONTRACT_MODULES` = 133–137 (4), e `SMOKE_MODULES` e **derivada** (`:141`,
`FAST_MODULES` menos as pesadas) — o que prova pelos numeros a igualizacao 29/33/25 de §6.1-D. Os casos
de VIDEO CLEAN estao **distribuidos nas duas faixas**: `test_release_audit` e `test_build_video` sao de
`FAST` (ja medidos, `513/511/0/0/2`), `test_derivative_formats` e `test_render_pipeline` sao de
`RENDER`. `test_release_audit` aparece **nas duas listas** (`FAST_MODULES` e
`HEAVY_CONTRACT_MODULES`): as pesadas apenas **subtraem** do `smoke`, nao da `fast` — comentario em
`:130-132` ("Ficam em `fast` (gate oficial) mas fora de `smoke` (loop de dev)"). Como esta operacao
executou `--fast` e **nao** `--smoke`, os quatro modulos pesados estao cobertos pela banda ja medida.

**Composicao do `skipped` — corrigida por medicao (01:39Z), nao por previsao.** A faixa `fast` de
`T0` veio `512 = 511 passed + 1 skipped`; a de `C3'` veio `513 = 511 passed + 2 skipped`. O acrescimo
de +1 caso **e** +1 skip tem nome e autoria provados por codigo: o unico arquivo da faixa `fast` que
difere entre as duas arvores e `tools/tests/test_render_hyperframes.py` (+14/−0, blob `2b331a1` →
`909ab0e`), e o caso novo e `RendererVersionTest.test_versao_reflete_runtime_instalado` (HF-006 G4,
introduzido pela **#46** e presente identico nos heads da #47 e da #49), que langa
`SkipTest('runtime HyperFrames nao instalado nesta estacao')`. Os sitios de skip disponiveis na faixa
sao seis: `test_render_hyperframes` tem tres (`@skipUnless(hasattr(os,'symlink'))`:49,
`skipTest('symlink nao permitido')`:56 e o caso de runtime:95) e `test_bootstrap_ffmpeg`:212,
`test_studio_mcp`:202, `test_tenant_contracts`:493, `test_workspace_doctor`:517 tem um cada. A
atribuicao escrita antes desta medicao ("2 casos de symlink + o caso de runtime") **equivocou-se em
parte**: dos tres sitios de `test_render_hyperframes`, **so um** dispara nesta estacao. A identidade
dos dois pulos foi fechada por **sonda direta de ambiente** (01:44Z), nao por inferencia:

| sonda | resultado | consequencia |
| --- | --- | --- |
| `os.symlink(...)` em Python nativo (`.workspace/tmp/i008/oslnk_probe.txt`) | **`OSError [WinError 1314] O cliente nao tem o privilegio necessario`** | `test_rejects_symlink_escape` pula pelo `skipTest` da linha 56; o `@skipUnless(hasattr(os,'symlink'))` da 49 **nao** pula (o atributo existe) |
| `renderers/hyperframes/node_modules/hyperframes/package.json` | **ausente** (medido 01:25Z) | `test_versao_reflete_runtime_instalado` pula pela linha 95 |
| `HAS_BRIDGE` (`test_studio_mcp:35` = `node` + `platform/dist/src/compile-video-request.js`) | node v26.13.1 + `platform/dist` copiado de T0 | **nao** pula |
| `bootstrap_ffmpeg._resolve_main_root` (usa `git rev-parse --git-common-dir`; doc em `tools/bootstrap_ffmpeg.py:53-54`) | `<RAIZ>/.workspace/tools/ffmpeg` existe mesmo a partir da worktree | `test_08_deteccao_real_no_ambiente` **nao** pula |
| `tenants/clinica-vital` na worktree | **presente** (`ls tenants/`: clinica-vital, estudio-flow, marca-salao, meu-salao, multitrack-hub) | `test_09_clinica_vital_contracts_and_campaigns_on_disk` **nao** pula |

Os dois skips tem entao nome: **`test_rejects_symlink_escape`** (o unico skip de T0) e
**`test_versao_reflete_runtime_instalado`** (o acrescimo da #46). A aritmetica fecha nos tres campos:
T0 `512 = 511 + 1`, `C3'` `513 = 511 + 2`, mesmo `passed`. Nenhuma alteracao de codigo produziu esse
resultado — a diferenca e 1 caso novo + 1 privilégio de Windows ausente.

**Condicao de ambiente confirmada por medicao direta as 01:25Z** (e nao por suposicao):
`renderers/hyperframes/node_modules/hyperframes/package.json` esta **AUSENTE** nas tres arvores —
checkout principal, `i006-rec41` (T0) e `i008-stack` (`C3'`), e o diretorio `node_modules` nem existe
na pilha. Logo o `SkipTest` de `test_versao_reflete_runtime_instalado` **vai** disparar, a premissa da
previsao `skipped=2` esta de pe, e `security.test.mjs` continua sem execucao local possivel nesta
estacao (a linha de CI da tabela acima e a unica evidencia disponivel sem a autorizacao **(iv)**).
Se a faixa `fast` de `C3'` vier com `skipped` diferente de 2, a diferenca e anomalia a investigar, nao
ajuste de previsao.

### 6.3 Resultado

**Tentativa 1 invalidada por ambiente — registrada, nao escondida.** O primeiro run
(`STAGE=all`, 01:28:49Z → 01:32:50Z) veio **vermelho**: faixa `fast` com `total=497 passed=489
failed=0 errors=5 skipped=3`, `ok: false`, `returncode 1`; e as 14 suítes de render com
`total=121 passed=46 failed=3 errors=48 skipped=24` em **28 s** — duracao incompativel com render real,
o que ja indica que os casos morreram antes de exercitar FFmpeg.

**Causa raiz (investigada antes de qualquer correcao, nao chutada):** o traceback do `fast` e
unanime —

```
File "<RAIZ>/.workspace/worktrees/i008-stack/tools/video_studio.py", line 1423, in _validate_project_with_core
    raise RuntimeError('build da platform ausente; execute npm run build em platform/')
```

`_validate_project_with_core` exige `platform/dist/src/validate-project-cli.js` (lido em
`tools/video_studio.py:1421-1424`). O **build** de `platform/` e gerado (nao versionado:
`platform/.gitignore:2` tem `dist/`), e uma worktree recem-criada por `git worktree add` nasce **sem
ele**. Comparacao direta entre as duas arvores:

| artefato | T0 (`i006-rec41`) | `C3'` (`i008-stack`) |
| --- | --- | --- |
| `platform/dist` | **presente** (136 `.js`, 2,2 MB) | **ausente** |
| `platform/node_modules` | ausente | ausente |
| `tools/studio/frontend/{node_modules,dist}` | ausente | ausente |
| `renderers/hyperframes/node_modules` | ausente | ausente |
| qualquer outro diretorio de build nivel 1–2 | — | **nenhuma outra diferenca** (`diff` de `ls -1A` nivel 1 e de `tools/` nivel 2: vazio) |

Ou seja: **a arvore combinada nao tinha um defeito de codigo — ela tinha um artefato de build a menos
que a arvore de referencia.** Isso explica os numeros: `err=5` no `fast` vem dos casos de projeto do
Studio, e nos grupos de render os `setUpClass` estouram no mesmo ponto, o que **encolhe** o total
medido (`test_video_studio`: 7 executados contra 55 esperados, `err=5` + `skip=11`) — comportamento
conhecido do unittest quando a configuracao da classe falha. O `test_tenant_contracts.py` e o
`run_tests.py` da pilha nao tem culpa, e a diferenca de contagem nao era perda de teste por merge.

**Correcao de ambiente aplicada:** `cp -r <RAIZ>/.workspace/worktrees/i006-rec41/platform/dist
<RAIZ>/.workspace/worktrees/i008-stack/platform/dist`. Legitimidade da transferencia, medida e nao
presumida: `git diff --name-only 0899ac7 f325ab1 -- platform/` = **0 arquivos** — as **fontes** de
`platform/` sao byte a byte as mesmas nas duas arvores, entao o build de T0 e o build correto para
`C3'`; o CLI nao depende de `node_modules` (o proprio T0 nao o tem) e responde a `--help` com rc=0
depois de copiado. `git status --porcelain` na worktree permanece **0** (o artefato e ignorado), e
nenhum arquivo versionado foi tocado — nao e mudanca de codigo, e provisionamento de teste.

**Tentativa 2 — faixa `fast` fechada e exatamente igual à previsão.** Run `b42j68ohq`
(`STAGE=all`) iniciado 01:34:01Z; a etapa `fast` terminou 01:39:26Z com `exit_fast=0` e

```
fast agregado: {"ok": true, "total": 513, "passed": 511, "failed": 0, "errors": 0,
                "skipped": 2, "durationSeconds": 324.823}
```

Acertaram os **cinco** campos previstos em §6.1-A/§6.2, inclusive o `skipped=2`. Comparado a T0
(`512 = 511 passed + 1 skip`), `C3'` traz **+1 caso e +1 skip** — e sao o **mesmo** caso:
`RendererVersionTest.test_versao_reflete_runtime_instalado` (HF-006 G4, introduzido pela **#46**), que
e o unico acrescento da faixa (`test_render_hyperframes.py` +14/−0 e o unico arquivo `fast` que difere
entre as arvores, §6.2) e o unico que langa `SkipTest` por ausencia de runtime. O `test_ci_workflows`
da #41 ja estava nos 33 modulos de T0 (§6.1-D) e passou nas duas arvores. A atribuicao escrita antes
da medicao ("2 casos de symlink + runtime") estava errada em parte e foi corrigida em §6.2, onde a
**sonda de ambiente** nomeia os dois pulos: `test_rejects_symlink_escape` (WinError 1314) e
`test_versao_reflete_runtime_instalado` (runtime ausente).

O `ArchivesGuard` desta etapa registrou `archivesRoot` dentro da **propria worktree** com
`filesBefore: 0` — o mesmo vazio ja documentado em I-006 Q.3.1: em worktree o guard nao ve a
`.workspace/archives` da raiz. A blindagem real dos masters e a do script (`snapshot_media` aponta
para `<RAIZ>/.workspace/archives`, os 22 arquivos), e o par SHA-256 antes/depois fecha a etapa de
render. Consequentemente `guard.ok` **nao** e evidencia nesta arvore; a evidencia e `masters_diff`.

**Banda `render` (14 suítes) — FECHADA 02:12:5xZ, `ok: true`.** Estado final de cada criterio:

| campo | previsao | status | criterio |
| --- | --- | --- | --- |
| faixa `fast` | 513 / 511 / 0 / 0 / 2 | **FECHADO 01:39:26Z — identico a previsao, `ok: true`, `exit_fast=0`, 324,8 s** | cinco campos + `skipped=2`; composicao corrigida em §6.2 |
| 14 suítes de render | **229 casos** (§6.1/§6.1-C) | **FECHADO — `total=229 passed=228 failed=0 errors=0 skipped=1 ok=True`, 2005,6 s** | `loaderExpected` bateu com o executado em **14/14** suítes (`divergencias_loader: []` no JSON) |
| masters de mídia | **0 divergentes** | **FECHADO — `antes=22 depois=22 diferados=[]`** | snapshot SHA-256 antes/depois em `<RAIZ>/.workspace/archives` |
| nome dos `skipped` | — | **FECHADO — 2 na `fast` + 1 na `render`, todos por condição de estação** | `test_rejects_symlink_escape`, `test_versao_reflete_runtime_instalado` e `test_inventory_rejects_escape_absolute_and_symlink` (WinError 1314 / runtime ausente) |

**Tabela por suíte (linha `AGREGADO-I008` de 02:12Z + `i008-render-suites.json`, head `f325ab1`):**

| suíte | total | esperado | fail | err | skip | duracao |
| --- | --- | --- | --- | --- | --- | --- |
| `test_campaign_proof` | 5 | 5 | 0 | 0 | 0 | 9,0 s |
| `test_campaign_studio_e2e` | 2 | 2 | 0 | 0 | 0 | 49,6 s |
| `test_produce_video` | **25** | **25** | 0 | 0 | 0 | 229,9 s |
| `test_queue_process_restart` | 3 | 3 | 0 | 0 | 0 | 71,9 s |
| `test_recording_cuts` | 15 | 15 | 0 | 0 | 0 | 240,7 s |
| `test_scene_framing_preview` | 4 | 4 | 0 | 0 | 0 | 198,3 s |
| `test_studio_media` | 44 | 44 | 0 | 0 | 0 | 166,5 s |
| `test_studio_preflight` | 5 | 5 | 0 | 0 | 0 | 44,5 s |
| `test_studio_queue` | 12 | 12 | 0 | 0 | 0 | 280,4 s |
| `test_studio_queue_finalization` (I-22) | 9 | 9 | 0 | 0 | 0 | 211,2 s |
| `test_studio_templates` | 6 | 6 | 0 | 0 | 0 | 70,3 s |
| `test_studio_video_api` | 8 | 8 | 0 | 0 | 0 | 44,1 s |
| `test_studio_work_backup` | 36 | 36 | 0 | 0 | 0 | 16,9 s |
| `test_video_studio` | 55 | 55 | 0 | 0 | **1** | 367,5 s |
| **total** | **229** | **229** | **0** | **0** | **1** | **2005,6 s (33,4 min)** |

Tres leituras que fecham criterios do brief, cada uma com o seu numero:

1. **A previsao falsificavel de §6.1-C cumpriu-se por inteiro.** O plano era **229** casos (222 + os
   **+7** de `test_produce_video` trazidos pela #46), e o executado foi **229**, com `loaderExpected`
   conferido **suíte por suíte** (zero divergencias). Os 7 casos novos de CLI/selecao de motor —
   incluindo `test_padrao_permanece_legado_sem_tocar_hyperframes` e
   `test_falha_do_adaptador_e_propagada_sem_fallback` — **rodaram e passaram** na arvore combinada, o
   que converte a politica da §7 em contrato **executado**, nao apenas escrito.
2. **Os dois criterios de nao-regressao de midia fecharam zero.** `masters_diff = 0` sobre os 22
   arquivos de `.workspace/archives` (SHA-256 antes/depois) e nenhum `.mp4`/`.png` versionado
   alterado: a banda de 33,4 min renderizou **sem tocar** nos masters, como exige a politica VIDEO
   CLEAN. Somam-se a isso os 10 `.mp4` novos inspecionados abaixo (1 faixa h264, 0 faixas de audio).
3. **O unico skip da banda tem nome e causa de estacao, provada por re-execucao direta (02:14Z):**
   `StudioNativeProjectTest.test_inventory_rejects_escape_absolute_and_symlink`, com
   `skipped "symlink indisponivel nesta estacao: [WinError 1314] O cliente não tem o privilégio
   necessário"`. Nao e skip de funcionalidade: so 1 caso pulou, o que **descarta** os dez sitios de
   `setUpClass`/FFmpeg da mesma tabela de pulos do arquivo (linhas 263/426/471/515/604/885/1140/1510/2081
   de `tools/tests/test_video_studio.py`), porque um `setUpClass` gating pularia uma classe inteira.
   E o **mesmo** privilegio que ja motivou `test_rejects_symlink_escape` na faixa `fast` (§6.2). No
   total da operacao, `C3'` executa **742 casos** (`513 fast + 229 render`) com **3 skips nomeados, 0
   falhas e 0 erros**.

O `ArchivesGuard` reportou `archivesRoot` = `<worktree>/.workspace/archives` com `filesBefore: 0`, o
que confirma a limitacao ja registrada: em worktree o guard nao ve os masters da raiz. A blindagem
efetiva e a do script, e ela veio `antes=22 depois=22 diferados=[]`.

Se a banda de render viesse com `total` menor que **229** sem traceback de `platform`, a hipotese de
ambiente estaria refutada e o caso passaria a ser defeito real da pilha — nesse cenário a arvore **nao**
seria verde. **Isso nao ocorreu:** `total=229` exato, 14/14 suítes batendo o `loaderExpected`, `ok:
true`. Para a faixa `fast` a mesma condicao ja havia sido testada e
**refutada no sentido positivo**: o total medido bateu o previsto, entao o provisionamento de
`platform/dist` restaurou o ambiente sem mascarar perda de teste. Um defeito do proprio driver foi
corrigido **depois** desta corrida (01:52Z): `i008_render_suites.py:153` tinha um `NameError` na linha
de conferencia final (`for m, r in ((x["module"], x) for x in rows) if x["total"] != x["loaderExpected"]`
usava `x` fora do alcance). Como o `json.dump` de `i008-render-suites.json` ocorre antes, em 141, **a
evidencia desta corrida esta integra** — agregado impresso, JSON gravado, 14 linhas por suíte — e o
traceback que aparece no log depois do `AGREGADO-I008` e do codigo antigo ja carregado no processo. A
conferencia de consistencia que aquela linha faria foi refeita a mao sobre o JSON e deu
`divergencias_loader: []`. **Caveat derivado:** enquanto o bug existia, o
`exit_render` do script valia **1 sempre**, independentemente do veredito dos testes — o criterio de
veracidade e a linha `AGREGADO-I008 ... ok=True/False` e o campo `ok` do JSON, **nunca** o codigo de
saida da etapa de render. Nada foi alterado entre as duas tentativas alem do `platform/dist`.

**Evidencia de que a banda esta renderizando de verdade (e nao virando stub), medida as 02:00Z.** A
conferencia nao depende do veredito dos testes: `find` na worktree conta **407 arquivos modificados em
12 min** e **10 `.mp4` novos**, todos sob `<worktree>/.workspace/studio/works/` (o `.workspace` **da
worktree**, continua dentro de `<RAIZ>`, e permanece ignorado pelo Git — por isso `git status
--porcelain --untracked-files=all` segue **0**). O `ffprobe` portavel num dos entregaveis,
`.workspace/studio/works/demo-marca-salao-27/deliveries/video/instagram-reels-video/execution-v1-…-primary-output.mp4`:

```
index=0  codec_name=h264  codec_type=video      ( unica faixa )
duration=8.000000
```

**Uma faixa de video, zero faixas de audio** — a politica VIDEO CLEAN (MKT-VIDEO-002) esta confirmada
aqui por inspecao de arquivo, alem das assercoes de teste (`test_07_audio_policy_violation_fails` etc.,
§6.2). Duracoes de suíte coerentes com render real (166–241 s para 15–44 casos), ao contrario dos 0,3–5 s
da tentativa 1 invalida.

Fontes de evidencia:

* `i008-run.log` — cabecalho das duas tentativas, `exit_fast`, `exit_render`
* `i008-fast.json` / `i008-fast.err` — banda `--fast` em `C3'` (a tentativa 1 ficou sobrescrita; o
  resumo dela esta nesta secao e em `i008-run.log`)
* `i008-render-suites.json` / `i008-render-suites.log` — 14 suítes em `C3'`
* `rec41-render.json` — banda `--render` oficial em T0, **concluida 01:28:34Z: 374 testes, 373
  `passed`, 0 `failed`, 0 `errors`, 1 `skipped`, `ok: true`, 2860 s** (fonte da evidencia transferida;
  tabela em I-006 Q.3.1-B)

### 6.4 Runner local x CI: as duas maquinas medem conjuntos diferentes

Achado de governanca desta operacao, obtido por busca e nao por impressao:
`git grep -n run_tests <ref> -- .github/` retorna **nada** em `823d75198` (main) e em `f325ab1`
(`C3'`). **Nenhum workflow executa `tools/run_tests.py`.** O que a CI executa, lido no YAML do head da
#49:

| passo | comando | o que cobre |
| --- | --- | --- |
| `Validar contratos multi-tenant e suites da fabrica (Etapas 2 a 6)` | `tenant_validator --all`, `factory_cli list/pipeline --skip-render`, `utm_simulator`, **lista hardcoded de 26** `tools/tests/*.py` em `python -m unittest`, `release_audit --strict` | subconjunto fixo |
| `Suíte E2E da fabrica` | `python -m unittest discover -s tests/e2e` | `tests/e2e/` (`test_factory_e2e.py`) |
| `Suite Python com render obrigatorio (sem skips permitidos)` | glob `tools/tests/test*.py` com `REQUIRE_RENDER=1`, **um unico processo** `unittest -v`, cortado antes de `test_studio_work_backup.py` | **os 58 arquivos**, mas juntos |
| inspecoes de midia | `Inspecao FFprobe dos videos promovidos`, `Previa do plano (--plan-only)`, `Prova dos dois pacotes versionados` | saidas, nao entradas |
| `hyperframes-validation.yml` | `python -m unittest tools.tests.test_tenant_contracts`, `node --test network-guard.test.mjs`, `node --test security.test.mjs`, smoke/proof do motor | contratos + adaptador Node, teto de 45 min |

**Nenhuma divergencia de conteudo hoje** — medido: as 26 mencoes hardcoded estao **todas** dentro das
tuplas (0 fora), os 58 arquivos de `tools/tests/` estao **todos** classificados exatamente uma vez
(`test_run_tests.test_01_every_test_module_is_classified_exactly_once`, que asserts `present ==
classified`, **verde** na faixa `fast` de `C3'`), e `test_run_tests.test_05_unclassified_module_fails_closed`
garante que um modulo novo sem grupo **estoura** o runner local. A cobertura esta certa; a **camada**
que falta e outra.

**Tres consequencias praticas.**

1. **O contrato do runner nao tem gate.** Particoes `smoke`/`fast`/`render`, o relatorio JSON
   (`generatedBy: tools/run_tests.py`), o fail-closed de classificacao e o `ArchivesGuard` so rodam
   quando alguem invoca o runner — como esta operacao fez. Uma regressao em `run_tests.py` quebra as
   bandas locais de todo mundo e **passa verde na CI**. O oposto tambem vale: CI verde nao prova o
   contrato das faixas.
2. **Os numeros nao sao intercambiaveis.** A CI executa os 58 modulos em **um processo compartilhado**
   (estado global, portos HTTP, caches de modulo entre suítes); o runner executa **por grupo, em
   subprocess** (`_run_group`). Esta operacao mediu `513` (fast) e `374`/`229` (render) pelo runner; o
   job de CI nao reporta totais comparaveis. **Comparar "CI passou" com "banda passou" e comparar
   experimentos diferentes** — e a distincao que o item 6 do brief exige quando se fala em reaproveitar
   evidencia.
3. **A blindagem de midias-mestre nao tem equivalente na CI.** O `ArchivesGuard` protege as entradas
   (`.workspace/archives`, 22 masters) e detecta escrita indevida; os passos de CI conferem **saidas**
   (`ffprobe` dos videos promovidos). Em worktree o guard ainda por cima e vacuo (`filesBefore: 0`,
   §6.3), entao a unica blindagem real dos masters nestas operacoes e o par de snapshots SHA-256
   antes/depois (I-006 Q.3.1-B: 22×22, 0 divergentes).

**Proposta minima (sem merge, sem tocar CI nesta operacao).** Um passo em
`platform-validation.yml` invocando `python tools/run_tests.py --fast --json` (custo medido aqui:
**324,8 s** em Windows local; na runner Linux tende a ser menor) fecha (1). Um caso novo em
`test_run_tests.py` comparando a lista hardcoded de `local-render-validation.yml` com as tuplas — o
parsing textual ja existe em `test_ci_workflows.py`, entao a receita esta na casa — fecha (2) e o risco
de deriva da lista de 26, sem mudar comportamento de CI. Nenhuma das duas exige autorizacao agora;
ficam como itens de backlog P2 do parecer.

## 7. Revalidacao da politica MKT-VIDEO-003 (motor principal HyperFrames, fallback legado explicito)

Medido na arvore combinada `943476f` (blobs iguais aos das cabecas testadas):

| fluxo | codigo | comportamento | politica |
| --- | --- | --- | --- |
| Studio (trabalho novo) | `tools/video_studio.py:782-784` | `VALID_RENDERER_ADAPTERS = ('ffmpeg','hyperframes')`, `DEFAULT_RENDERER_ADAPTER = 'ffmpeg'`, `PREFERRED_RENDERER_ADAPTER = 'hyperframes'` | — |
| Studio (decisao) | `tools/video_studio.py:2044-2050` | se o payload **nao** traz `renderer`: `ready, _ = tenant_hyperframes_ready(...)`; `default_adapter = PREFERRED if ready else DEFAULT`. Escolha explicita do operador prevalece (`_normalize_renderer_config`) | **conforme**: HyperFrames e o motor preferido quando o tenant esta pronto |
| Fila | `tools/studio_queue.py:436-437`, `791-792` | o executor so roteia para HyperFrames quando `work['renderer']['adapter'] == 'hyperframes'`; `nativeProject` exige snapshot do projeto nativo | **conforme** |
| Fila (runtime ausente) | `tools/studio_queue.py:55-62` | retorna `(False, 'Runtime HyperFrames ausente: rode npm install em renderers/hyperframes.')` e `action` correspondente no preflight (`:2042`, `:2048`) | **conforme**: falha explicita, sem fallback silencioso |
| **CLI cru** | `tools/produce_video.py:607` | `parser.add_argument('--renderer', default='ffmpeg', choices=('ffmpeg','hyperframes'))` — ajuda diz `ffmpeg (legado, padrao) ou hyperframes (MKT-VIDEO-003; delega a tools/render_hyperframes.py)`; `:618-625` delega quando `hyperframes` | **divergencia documentada** |

**A excecao do CLI cru e um debito P1, e a pilha e quem a introduce.** Verificado por blob:
`tools/produce_video.py` na `main` (`823d75198`) e no head da #41 (`108a1146d`) **nao tem** o
argumento `--renderer`; o argumento com `default='ffmpeg'` aparece a partir do head da **#46**
(`fa015939d`) e permanece identico em #47, #49 e na arvore combinada. Registro exato:

> **P1 ( debito de politica, criado pela PR #46):** `produce_video.py --renderer` tem padrao
> `ffmpeg`, enquanto Studio e fila tem HyperFrames como motor preferencial quando o tenant esta
> pronto. Um operador que invoke o CLI sem `--renderer hyperframes` obtem o motor legado sem ser
> avisado. **Nao corrigido nesta operacao** — inverter o padrao e mudanca global de comportamento,
> fora do escopo autorizado de I-008, e exige decisao do titular com testagem de todos os
> chamadores do CLI.

Compatibilidade Windows/Linux deste item: a decisao de motor e Python puro e identica nos dois
sistemas; o que difere e a disponibilidade do runtime (`node_modules`/`.mjs`), coberta pelos jobs
ubuntu/windows do gate HyperFrames e do gate de render real (secao 4).

**Peso adicional do debito, descoberto na previa estatica ( §6.1-C ): o default `ffmpeg` esta pinned
por teste na propria PR #46.** `tools/tests/test_produce_video.py` em `C3'` contem
`test_padrao_permanece_legado_sem_tocar_hyperframes` (commit `a856e27`), que **asser ta** que rodar o
CLI sem `--renderer` continua no motor legado. Junto com
`test_falha_do_adaptador_e_propagada_sem_fallback`, o par fixa os dois lados da politica: o CLI nao
promove HyperFrames sozinho **e** nao faz fallback silencioso. Implicacao pratica para a decisao
pendente do titular (item (vi) do parecer): reverter o default **nao e** uma linha em
`add_argument(default=...)` — e uma mudanca de contrato que exige editar esse teste e revalidar os
chamadores do CLI. Esta operacao **nao** faz nenhuma das duas coisas, conforme o item 7 do brief
("sem introduzir mudanca global nesta operacao").

## 8. Documentacao — I-006 versionado e proposta de indexacao

* **O relatorio I-006 esta versionado?** Sim, mas **ainda nao na `main`**: vive na branch
  `docs/i006-consolidacao`, PR **#50 (Draft)**, 4 commits `1e242e5` → `12e1f9e` → `c8d5610` →
  **`b026efd`** ("fecha a banda --render da arvore reconciliada com a tabela por suite"), 3 arquivos,
  **+1090/-2** contra `origin/main`. Acesso: `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md`
  no head da PR.
* Estado reconfirmado as 01:55Z (a redacao anterior estava desatualizada): a worktree `i006-docs` esta
  **limpa** (`git status --porcelain` = 0) — as edicoes de Q.2.1 e da tabela de Q.3.1 **ja foram
  commitadas** em `b026efd`, e nao continuam pendentes. O que falta **e so o push**: o remoto
  `origin/docs/i006-consolidacao` esta em `c8d5610`, a branch local esta **ahead 1**. O modo desta
  operacao ("sem merge, deploy ou publicacao") **nao** autoriza push, entao o commit fica local e a
  PR #50 segue mostrando tres commits ate que se autorize o envio (autorizacao **(i-bis)** no item 15).
  Cada push nesta PR dispara 4 execucoes de render real (§4.5), entao enviar em bloco, uma unica vez,
  e deliberado.
* **Indexacao:** a PR #50 **ja** propoe as duas linhas de indice (`docs/README.md` tabela de
  auditorias; `docs/governanca/MAPA-DOCUMENTAL.md` tabela de fontes). Ela entra limpa na `main`
  atual, mas **conflita com a pilha** (secao 5.3). Proposta concreta:
  1. Integrar #41 (reconciliada) → #46 → #47 → #49.
  2. Reconciliar a #50 contra o resultado, mantendo **ambos** os blocos de linhas (a resolucao e
     aditiva; hunks prontos em `merged-README.md`/`merged-MAPA-DOCUMENTAL.md`).
  3. So então indexar o relatorio I-008 com uma linha em cada tabela, no mesmo padrao das linhas
     N-003/I-005: titulo, o que prova, estado (`novo/vigente na branch`, base `X`), arquivos
     cobertos e a ressalva de que **nao** executa merge nem altera Draft.
* **Nao incluído deliberadamente:** o ajuste adiado da cena 3 nao entra na HF v1.1 (mantem-se fora
  desta operacao, conforme o brief).
* **Nao reescrito:** nenhuma documentacao de terceiros foi alterada nesta operacao. A unica
  edicao documental em andamento e o relatorio I-006, que e desta linha de trabalho.

## 9. Preservacao do estado existente

| Item | Resultado |
| --- | --- |
| `git status --short --branch` no checkout principal | `## main...origin/main [behind 174]`; **`M tools/render_local.py`** — alteracao de **outra sessao**, preservada intacta, nao staged, nao stash, nao revertida |
| Untracked no checkout principal | `.qoder/`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, `04-legendas/ns001_roteiro_001_v21_studio_bella.srt`, `..._v21_..._narracao.txt`, `..._v2_..._srt`, `..._v2_..._narracao.txt`, `skills-lock.json` — **todos preservados**. Reconfirmado as 01:55Z com data de modificacao: `04-legendas/...v21....srt` = 25/11 12:11, `skills-lock.json` e `.qoder/` = 27/11 11:21 — **anteriores a esta operacao** (que comecou em 02/12), entao nada foi criado, movido ou apagado pelo I-008 no checkout principal |
| Worktrees | **23** registradas (22 preexistentes + `i008-stack`, criada por esta operacao). Nenhuma worktree alheia movida, realocada ou removida. Remocao das proprias fica para a limpeza final, com `git worktree remove` + `git worktree prune` |
| Simbolicos/juncoes | varredura `Get-ChildItem -Recurse -Force -Depth 3` por `ReparsePoint` na raiz: **zero** entradas. Reconfirmado as 01:20:55Z em dois escopos — nivel 1 da raiz e `.workspace` com `-Depth 1` — **zero** reparse points. Nenhuma juncao a ser respeitada ou a ser seguida por engano |
| Ponteiro `main` local | `main` = `7f1c7ffd9`, **174 atras** de `origin/main` e **0 na frente** (`git rev-list --count origin/main..main` = 0). O checkout principal **nao foi atualizado nem trocado**: `origin/main` segue `823d75198` (merge da #48, 02/12 23:01Z UTC) e nenhuma das pilhas depende do ponteiro local — todas sao construidas sobre `origin/*` via `merge-tree`/`commit-tree` |
| `robocopy /MIR` | **nao usado** em nenhum momento, em nenhum diretorio |
| Caches compartilhados | nenhum removido; `.workspace/archives` apenas **lido** (snapshot SHA-256 dos 22 arquivos de midia antes/depois da banda, diff = 0) |
| Branches da IDE 2 | nenhuma leitura com escrita: `codex/ns001-hf-v11-visual-refinement` (worktree local em `05bcb96`, publicado em `79fe146c6`), `codex/n004-campaign-readiness`, `codex/ns001-v29*` — **intactas**; a analise usou somente objetos ja baixados por `git fetch --prune` |
| `origin/main` | nenhuma escrita. `git fetch` = unica operacao de rede no Git |
| Producao HF-007 | nao tocada |

## 10. Parecer

| # | Item | Resultado |
| --- | --- | --- |
| 1 | SHA atual da `main` | `823d75198ee367ad5b0da4390677a54ff4daac1c` (merge #48), estavel, 0 commits novos |
| 2 | Estado final da #41 | aberta, **Draft**, head `108a1146d`, base obsoleto (`a89604c5b`), `mergeable=False`/`dirty`, `merge_commit_sha=None`, 31 arquivos +2955/-65 |
| 3 | Explicacao de `mergeable=false` | **conflito real** de conteudo, de origem **documental**, provocado por **base modificado** (merge da #48 sobre o base da #41). Nao e transitorio, nao e mudanca concorrente, nao e restricao de protecao. Reproduzido por Git local |
| 4 | Checks da #49 | head **mudou durante a operacao** (`79fe146c6` → `05bcb96d8`, 00:50:26Z, push **de documentacao** da branch da IDE 2). No head novo: **6 check-runs = 2 `success` (HyperFrames ubuntu+windows) + 4 `in_progress` (render real, 2 por evento)**; `mergeable_state` passou a `unstable` por isso, **nao** por conflito. **Re-medido as 01:21Z (§4.2), 01:45Z (§4.3) e 01:54Z (§4.5): mesmo head, mesmos 6 check-runs, `mergeable=true`/`unstable`/`draft=true`. Placar as 01:54Z: 5 `success` + 1 `in_progress`; **fechado as 02:03:38Z — 6 de 6 `success`, 0 falha, 0 `cancelled`, 0 `skipped` (§4.5)**, com os quatro renders em 58,6/59,5/62,0/**72,7** min. Gate de render **conclusivo** no head `05bcb96`, e **nao** por risco de timeout (a alegacao de "33 min de 45 min de teto" foi retratada em §4.3 e retificada em §4.4: no head `05bcb96` o job nao declara teto algum (default 360 min) e o teto de 90 min so chega com a #41 — o que passa a ser vigilancia P2 concreta, pois 72,7 min fica a 17,3 min do teto).** No head anterior estavam 5 `success` + 1 `in_progress`. Contagem nos tres niveis (§4.5): **6 check-runs = 3 execucoes = 2 workflows = 2 gates semanticos**, o de render duplicado em `push` + `pull_request` porque `local-render-validation.yml` lista `docs/**` nos `paths:` de ambos; `hyperframes-validation.yml` **nao tem gatilho `push`** |
| 5 | SHA da arvore integrada | **`f325ab11f8b538d365a3fc92e089e00a4a8010b9` = C3'** (arvore **`e3e3d94f4fd6cf69b08d675a6fc7bcd79f248448`**), reconstruida sobre o head novo. Degrau intermediario `943476f` (arvore `f33d2d0d6f87ba620a54cf780a3c14945beff9c8`) permanece **equivalente em codigo**: `git diff C3 C3'` = 2 arquivos de `docs/homologacao/n004/` e os 11 blobs de teste/producao sao identicos. Worktree descartavel `.workspace/worktrees/i008-stack`, `git status --porcelain` = 0 |
| 6 | Resultado do merge-tree | **zero conflitos** em #46, #47 e #49 sobre a #41 reconciliada. Pilha sequencial e atalho dao **a mesma arvore** — reconfirmado no head novo: `merge-tree 0899ac7 × 05bcb96d8` → `e3e3d94f…`, **identica** a `C3'` (rc=0, nenhum conflito) |
| 7 | Banda `--fast` | T0: **512 testes / 511 passed / 0 failed / 0 errors / 1 skipped**, `ok: true` (medido em `rec41-run.sh`). **`C3'`: 513 / 511 / 0 / 0 / 2, `ok: true`, `exit_fast=0`, 324,8 s — fechado 01:39:26Z, identico a previsao falsificavel de §6.1-A.** Os 2 skips nomeados por sonda de ambiente: `test_rejects_symlink_escape` (WinError 1314) e `test_versao_reflete_runtime_instalado` (caso novo da #46, runtime ausente) — §6.2/§6.3 |
| 8 | Testes de fila | T0: `test_studio_queue_finalization` 9 OK, `test_queue_process_restart` 3 OK, `test_studio_queue` 12 OK, `test_studio_templates` 6 OK, `test_studio_work_backup` 36 OK, `test_studio_video_api` 8 OK. **`C3'` re-executado e FECHADO (02:12Z): os seis conjuntos vieram OK na arvore combinada — 9/3/12/6/36/8, `fail=0 err=0 skip=0` — alem de `test_studio_media` 44, `test_studio_preflight` 5, `test_recording_cuts` 15, `test_scene_framing_preview` 4, `test_campaign_proof` 5, `test_campaign_studio_e2e` 2 e `test_video_studio` 55 (1 skip). Banda de render: 229/229, `ok: true`, 33,4 min (§6.3)** |
| 9 | Testes HyperFrames | CI no head `05bcb96`: HyperFrames validation **success** nos dois sistemas (2,3/7,7 min) e render real **success** nos quatro jobs (§4.5). `security.test.mjs` (4 testes, incl. G7) verde nos dois sistemas, **blob identico** em main/#46/#47/#49/`C3'` (`b38c34ae…`) e `network-guard.test.mjs` (`ea2ff26b…`) — a transferencia da evidencia remota para a pilha esta provada por hash, nao suposta. Local em `C3'`: lado Python da seguranca do adaptador **verde** na `fast` (`test_render_hyperframes` 6) e os fluxos Studio/HF **verdes** na banda de render (`test_video_studio` 55 com 1 skip de symlink). **Sem execucao local da suíte Node** (exige `npm install`, item **(iv)**) — declarada como evidencia de CI |
| 10 | Compatibilidade Windows/Linux | gates de maior valor rodam nos dois sistemas (matriz `ubuntu-latest`/`windows-latest` nos workflows HyperFrames e render real); banda local desta estacao e **Windows** com FFmpeg portavel; nenhuma divergencia de codigo por SO encontrada na decisao de motor |
| 11 | Pendencias de CI | **nenhuma pendencia remota as 02:03Z**: no head novo da #49 os **6 check-runs fecharam `success`** (HyperFrames 2,3/7,7 min; render real 58,6/59,5/62,0/72,7 min — §4.5). Local: banda `--render` oficial em T0 **concluida** (374 testes, `ok: true`); arvore combinada `C3'` com `--fast` **fechada** (`513/511/0/0/2`) e as 14 suítes de render **em execucao** (9/14 e 115/229 casos as 02:00Z, 0 falha) |
| 12 | Riscos remanescentes | **(a) RESOLVIDO pela medicao de 01:39Z:** `test_tenant_contracts` e `test_run_tests` rodaram **na mesma faixa `fast` da arvore combinada**, os 33 modulos juntos, `0 failed / 0 errors` — a comboacao "pins da allowlist multi-tenant + particoes do runner" nunca havia sido exercitada e agora esta exercitada (§6.1-B estatico + §6.3 medido); `test_run_tests` verde confirma que as tuplas de `C3'` sao internamente consistentes. (b) **#50 conflita com a pilha** nos dois indices; (c) `required_approving_review_count: 1` esta **declarado porem nao em forcado** em repositorio publico — a protecao da `main` da menos garantia do que parece; (d) duplicidade `push`/`pull_request` no gate de render dobra custo de CI (**58,6–72,7 min por job**, medido em §4.3 e reconfirmado em §4.5) e polui a leitura de "quantos gates"; a **mesma** medicao de 72,7 min deixa o teto de 90 min da #41 a **17,3 min (~19%)** do pior caso observado, entao o risco de **cancelamento por teto** pos-#41 e real e nao teorico — vigilancia P2 com YAML e `JOB_TIMEOUT_FLOORS` subindo juntos; (e) debito P1 do CLI (`--renderer` default `ffmpeg`) entra na `main` com a #46 — e **blindado por teste** na propria #46 (`test_padrao_permanece_legado_sem_tocar_hyperframes`, §6.1-C), entao invertedo exige mudar teste, nao so codigo; **(f) a branch da #49 esta viva** — avancou de `79fe146c6` para `05bcb96d8` no meio desta auditoria, por push da estacao da IDE 2. O conteudo medido nao mudou (deriva documental), mas **qualquer autorizacao de merge precisa de re-pin do head no ato do merge**, nao com o SHA desta auditoria; **(g) novo, achado de governanza:** nenhum workflow executa `tools/run_tests.py` — a CI mantem lista propria de `tools/tests/*.py`, entao as faixas smoke/fast/render e o ArchivesGuard **nao tem gate de CI** (§6.4) |
| 13 | Ordem definitiva de integracao | **A ordem nao e imposta pelo Git** (§5.6): a escada local `merge-tree` prova que **#46 → #47 → #49 entram na `main` `823d751` sem conflito** (`rc=0` nos tres degraus) e que **so a #41 conflita** — o `mergeable_state` da API **nao** prova isso, porque #47 e #49 tem base em ramo de feature, nao na `main`. As duas ordens convergem: `merge-tree(B3, T0)` = arvore **`e3e3d94f…`** = a mesma de `C3'`. **Recomendado:** **1)** #46 → **2)** #47 → **3)** #49 → **4)** #41 **a partir de T0** (reconciliada, `--no-ff`) → **5)** #50 (reconciliando os 2 indices); entrega a cadeia HyperFrames sem esperar a decisao documental da #41 e termina no **mesmo estado medido**. A ordem antiga (#41 primeiro) permanece valida e e a que o §5 construiu. **Em qualquer ordem a #41 so entra reconciliada:** `merge-tree(B3, 108a114)` = `rc=1`, os mesmos 4 conflitos |
| 14 | Recomendacao | **GO para a integracao da cadeia `#46 → #47 → #49 → #41(T0) → #50`, com condicoes de execucao — nao de evidencia.** Nenhum teste obrigatorio do §6 ficou inconclusivo: `fast` `513/511/0/0/2`, render `229/228/0/0/1`, `masters_diff=0`, `loaderExpected` 14/14, e os **tres** skips nomeados por condicao de estacao (WinError 1314 ×2, runtime HyperFrames ausente ×1). CI da #49 no head atual: **6/6 `success`**. A arvore `f325ab1` foi reproduzida por dois caminhos independentes (§5.4/§5.6) e nao tem conflitos. O que separa este parecer do merge e **autorizacao e procedimento**: (i) a #41 so entra reconciliada (T0) e o push/merge local dela precisa de ordem explicita; (ii) a #50 conflita com a pilha nos 2 indices e tem de ser reconciliada depois; (iii) re-pin do head da #49 no ato do merge (branch viva); (iv) os merges continuam **nao executados** nesta operacao e nenhum Draft foi alterado. A unica ressalva de metodo que permanece e a suíte Node de seguranca, atestada por CI + identidade de blob em vez de execucao local — deliberada e declarada, nao uma lacuna oculta |
| 15 | Autorizacoes especificas necesarias | **(i)** autorizar **push** do commit de reconciliacao T0 para a branch da #41 (aditivo, sem force) **ou** o merge local na `main` a partir de T0 — sem um dos dois, a #41 permanece `dirty`; **(i-bis)** autorizar **push** de `b026efd` para `origin/docs/i006-consolidacao` (a branch esta ahead 1; a PR #50 e Draft e o push dispara 4 renders, §4.5) — sem isso o fechamento de Q.3.1 existe so nesta estacao; **(ii)** autorizar os 3 merges #46 → #47 → #49; **(iii)** autorizar sair de Draft nas tres (ou ao menos na #49, se a integracao for por merge local); **(iv)** autorizar `npm install` em `renderers/hyperframes/` na worktree de teste, se a seguranca do adaptador precisar de execucao local em vez de evidencia de CI; **(v)** autorizar versionar o relatorio I-008 em `docs/auditorias/` e as linhas de indice; **(vi)** decisao do titular sobre o debito P1 do `--renderer` do CLI |

## 11. Como reproduzir

```bash
# pilha simulada (não cria refs, não faz push)
git fetch origin --prune
git merge-tree --write-tree --name-only 823d75198 108a1146d          # 4 conflitos (base #41 obsoleto)
git merge-tree --write-tree --name-only 823d75198 0899ac700          # limpo
# degraus da pilha: cada um é merge-tree sobre o commit sintético anterior + commit-tree
T=$(git merge-tree --write-tree 0899ac7 fa015939d | head -1); S1=$(git commit-tree "$T" -p 0899ac7 -p fa015939d -m "pilha #46")
T=$(git merge-tree --write-tree "$S1" 68761d8b4 | head -1); S2=$(git commit-tree "$T" -p "$S1" -p 68761d8b4 -m "pilha #47")
T=$(git merge-tree --write-tree "$S2" 05bcb96d8 | head -1); C3P=$(git commit-tree "$T" -p "$S2" -p 05bcb96d8 -m "pilha #49")
echo "$C3P"   # f325ab11f8b538d365a3fc92e089e00a4a8010b9

git worktree add --detach .workspace/worktrees/i008-stack "$C3P"     # árvore combinada

# PROVISIONAMENTO OBRIGATÓRIO: worktree nova nasce sem o build de platform/ (gitignored),
# e tools/video_studio.py::_validate_project_with_core exige
# platform/dist/src/validate-project-cli.js. Sem isso a faixa fast dá errors=5 e as
# suítes de render estouram no setUpClass (ver §6.3, tentativa 1).
cp -r .workspace/worktrees/i006-rec41/platform/dist .workspace/worktrees/i008-stack/platform/dist

# faixa da árvore combinada (dentro da worktree, com o FFmpeg portável em PATH na forma POSIX)
export PATH="$PWD/.workspace/tools/ffmpeg:$PATH" REQUIRE_RENDER=1 PYTHONUTF8=1
python tools/run_tests.py --fast --json > .workspace/logs/i008/i008-fast.json
python .workspace/logs/i008/i008_render_suites.py   # 14 suítes de render, por suíte

# prévia estática usada para conferir as faixas (não executa teste nenhum)
python .workspace/logs/i008/i008-loader-counts.py "<RAIZ>/.workspace/worktrees/i008-stack"
```

Scripts desta operacao: `i008-gates.sh`, `i008-gates2.sh`, `i008-gates3.sh`, `i008-stack.sh`,
`i008-stack-table.sh`, `i008-transfer.sh`, `i008-plano.py`, `i008_render_suites.py`,
`i008-loader-counts.py` (todos em `<RAIZ>/.workspace/logs/i008/`); auxiliares `count_tuples.py`,
`gate_detail.py`, `run_tests_c3p.py`, `tvs.py` em `<RAIZ>/.workspace/tmp/i008/`.

## 12. Fecho da operacao (02:15Z)

Linha do tempo das medacoes, para que qualquer releitor saiba **o que foi medido quando**:

| hora (UTC) | evento |
| --- | --- |
| 02/12 23:40 | inicio da I-008: inventario de branches, PRs e worktrees |
| 03/12 00:41–00:47 | #41 (conflito) e #49 (gates) medidos; distincao `push`/`pull_request` |
| 01:02 | deriva do head da #49 detectada (`79fe146c6` → `05bcb96d8`, push documental da IDE 2) |
| 01:28 | banda oficial `--render` em T0 concluida (**374 testes, `ok: true`**) + terceira passada das PRs |
| 01:32 | **tentativa 1 invalida** em `C3'` (sem `platform/dist`): `fast` `497/489/0/5/3`, render `121` em 28 s |
| 01:33 | provisionamento `platform/dist` copiado de T0 (0 arquivos de `platform/` diferem entre as arvores) |
| 01:39:26 | `fast` em `C3'` **fechada**: `513/511/0/0/2`, `ok: true`, 324,8 s |
| 01:45:38 | terceira passada dos gates da #49 + retratacao do "risco de timeout" |
| 01:52 | retificacao da retratacao (o teto de 90 min vem com a #41) + correcao do `NameError` do driver |
| 01:54 | gates da #49: 5/6 `success`; contagem em 3 niveis (6 check-runs = 3 execucoes = 2 workflows) |
| 01:57:30 | quarta passada das PRs: **zero deriva**; `docs/i006-consolidacao` ahead 1 (sem push) |
| 02:03:38 | **gates da #49: 6/6 `success`** (renders 58,6 / 59,5 / 62,0 / **72,7** min) |
| 02:12 | **banda `render` de `C3'` fechada**: `229/228/0/0/1`, `ok: true`, 2005,6 s, `masters_diff=0` |
| 02:14 | skip da banda de render nomeado por re-execucao direta (`test_inventory_rejects_…symlink`, WinError 1314) |
| 02:15:33 | re-verificacao final de preservacao (abaixo) |

**Preservacao no fecho (02:15:33Z, reexecucao da §9):** checkout principal com `## main...origin/main
[behind 174]`, `M tools/render_local.py` (de outra sessao) **intacto**, os mesmos 7 itens untracked de
25–27/11 **preservados**; worktree `i008-stack` com `git status --porcelain --untracked-files=all` =
**0** e HEAD ainda `f325ab1`; **23** worktrees registradas (nenhuma alheia movida ou removida);
nenhum processo `python` remanescente da corrida.

**Veredito consolidado.** A integracao conjunta de #41 + #46 + #47 + #49 sobre a `main` `823d75198` e
**validada**: zero conflitos, arvore reproduzivel por dois caminhos, `742` casos executados na arvore
combinada (`513 fast` + `229 render`) com **0 falhas, 0 erros e 3 skips nomeados**, masters de midia
inalterados e gates remotos da #49 todos verdes. **Nenhum merge foi executado, nenhum Draft foi
alterado, nao houve push, squash, force-push, deploy nem publicacao** — o que falta para a integracao e
lista de autorizacoes do item 15, comeca por (i)/(i-bis)/(ii) e exige re-pin do head da #49 no ato.

## 13. Portabilidade e localizacao das evidencias

* `RAIZ` desta estacao, resolvida por `git rev-parse --show-toplevel`:
  `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`. **Nenhum arquivo ou diretorio relacionado ao
  projeto foi criado ou mantido fora de `RAIZ`.**
* Evidencias desta operacao: `<RAIZ>/.workspace/logs/i008/` (relatorio, JSONs de API, logs das
  corridas, scripts `i008-*.sh`, `i008_render_suites.py`, `i008-loader-counts.py`, `i008-plano.py`).
* Rascunhos e auxiliares: `<RAIZ>/.workspace/tmp/i008/` (`count_tuples.py`, `gate_detail.py`,
  `run_tests_c3p.py`, `tvs.py`). Area de teste: `<RAIZ>/.workspace/worktrees/i008-stack` (descartavel;
  os artefatos de teste da corrida ficaram em `.workspace/worktrees/i008-stack/.workspace/`, tambem sob
  `RAIZ`). Ferramenta portavel usada: FFmpeg/FFprobe 9.1 em `<RAIZ>/.workspace/tools/ffmpeg/`.
* **Excecao declarada (fora do controle desta operacao):** o proprio harness do aplicativo grava
  saidas de tarefas em `%TEMP%\qoder-cli\...` (ex.: os `.output` dos monitores). Nenhum arquivo do
  projeto foi escrito la por decisao desta operacao; as evidencias relevantes foram reescritas em
  `.workspace/logs/i008/`.
* Nada desta operacao esta versionado: o relatorio vive **somente** em `.workspace/logs/i008/` porque a
  autorizacao (v) de versionar o I-008 em `docs/auditorias/` ainda nao foi dada. Se for autorizado, o
  arquivo deve ser movido para o diretorio versionado correto e incluido em commit — nao pode
  permanecer so em `.workspace/`.

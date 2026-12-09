# RELATORIO I-010 — Integracao da PR #46 na main (2026-12-03)

Operacao: **I-010**. Modo: **execucao da primeira integracao autorizada**, com validacao pos-merge.
Instrucao do titular (03:13Z): *"Autorizo retirar o estado Draft da PR #46 e integra-la a `main` por merge
commit, com pin do HEAD `fa015939d1801b77bd0e1f08804ef79d08ef61a4`."*

* `RAIZ` desta estacao: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
  (`git rev-parse --show-toplevel`).
* Janela de execucao: 03/12/2026 **03:13Z–** (UTC proprio em cada sessao).
* Evidencias brutas: `<RAIZ>/.workspace/logs/i010/`.
* Continuacao direta da I-009 (parecer GO + authorization formula na secao 12.7 la).

## 1. Resultado

| Campo | Valor |
| --- | --- |
| PR | **#46 — fechada e mesclada** (`state=closed`, `merged=True`, `draft=False`) |
| **merge commit na `main`** | **`ffb397add251feca7b08769727aaa9851b11d4ce`** |
| Parents | **`823d75198ee367ad5b0da4390677a54ff4daac1c`** (main antes) **+ `fa015939d1801b77bd0e1f08804ef79d08ef61a4`** (head da PR) → merge commit real, **sem squash, sem rebase** |
| Arvore do merge | **`0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6`** — **identica a prevista na I-009** |
| Autor / committer | `Jonatasbottaro` / `GitHub <noreply@github.com>`, 03/12 03:18:04Z (mesmo padrao da #48) |
| Msg | `Merge pull request #46 from Jonatasbottaro/codex/hf006-trilha-a` |
| Efeito na `main` | **6 arquivos, +374/−11, zero arquivos removidos** (`--diff-filter=D` vazio) |
| `codex/hf006-trilha-a` | **preservada** em `fa015939d` (HTTP 200 no `GET /branches/...`; `delete_branch_on_merge=false` no repo; nenhum `delete_branch` enviado) |
| Duracao da operacao | Draft→ready 03:17:58Z → merge 03:18:04Z (6 s), apos pre-flight de 03:14Z |

Antes do merge, a I-009 previu a arvore `0b85d0c1a3a8…` por `git merge-tree`. O merge real produziu
exatamente essa arvore. **Terceira previsao confirmada na sequencia** (#48, #46, e o degrau #47 abaixo),
o que sustenta o metodo de validacao usado em todas as operacoes.

## 2. Pre-flight (condicoes obrigatorias do briefing)

Medicao em `i010-preflight.sh` / `i010-preflight2.sh` / `i010-reviewgate.sh`, toda ela **somente leitura**.

| Condicao | Evidencia |
| --- | --- |
| HEAD | `refs/heads/codex/hf006-trilha-a` = `fa015939d1801b77bd0e1f08804ef79d08ef61a4` = **pin exato do titular** (40 hex, nao prefixo) |
| Base | `base.ref = main`; `base.sha` `f07c1c9ac` = merge-base, 23 commits atras do topo — **ancestral linear** do proprio head |
| `main` antes | `823d75198ee367ad5b0da4390677a54ff4daac1c`, inalterada desde o merge da #48 |
| Checks no pin | **4/4 `success`** — HyperFrames ubuntu 2,1 min / windows 6,3 min; render real ubuntu 39,4 min / windows 41,8 min. Zero `failure`, zero `skipped`, zero pendente |
| `mergeable` | API `True/clean`; **fonte autoritativa local** `git merge-tree origin/main × pin` = **rc=0 limpo**, arvore `0b85d0c1a…` |
| Protecao da `main` | `GET /branches/main/protection` → `required_status_checks` **ausente/404** (desabilitado); `required_linear_history=false`, `allow_force_pushes=false`, `allow_deletions=false`, `lock_branch=false`, `block_creations=false`, `required_conversation_resolution=false`, `required_signatures=false`; **`enforce_admins=true`** |
| Exigencia de revisao | **Correcao factual** registrada abaixo. Regras **nao bloquearam** nenhuma integracao anterior: #38, #40 e **#48** (todas por este mesmo account, admin) mesclaram com **0 revisoes**. `GET /rulesets` = `[]` (nenhum ruleset novo). Nenhum reviewer solicitado, sem CODEOWNERS |
| Config do repo | `allow_merge_commit=true`, `allow_squash_merge=true`, `allow_rebase_merge=true`, **`delete_branch_on_merge=false`**, `allow_update_branch=false`, `allow_auto_merge=false` |
| Metodo | `merge_method: "merge"` **exclusivo**; sem `sha` alternativo; sem `rebase`/`squash` em nenhum passo |

### 2.1 Correcao de metodo (achado operacional, nao de conteudo)

* **`PATCH /pulls/46 {"draft": false}` devolve HTTP 200 mas nao sai de Draft.** Response: objeto da PR
  inteiro, `draft=true`, `updated_at` inalterado (`2026-12-02T20:27:54Z`). Ironicamente o mesmo corpo do
  "Update a pull request" documenta o campo. Isto **ja havia acontecido na I-006** com a #48
  (`logs/i006/merge48-undraft.txt`: *"PATCH draft=False -> HTTP 200 … depois: draft= True"*); o caminho que
  funciona e o GraphQL `markPullRequestReadyForReview` (`logs/i006/merge48-undraft2.txt`). A I-009 nao
  recuperou esse achado e o prontuario herdou o verbo errado — assuncao minha, corrigida aqui.
* Primeiro script abortou sozinho (`rc=1`, `ABORTA: PR continua Draft apos PATCH`) **sem tocar em nada**:
  nenhuma escrita pendente, PR seguiu Draft. Nenhum merge parcial existe.
* Execucado entao o caminho validado por precedente: GraphQL com `node_id`
  `PR_kwDOU4Bepc8AAAABTnT49Q` → HTTP 200 `{"isDraft": false}`; confirmacao por `GET /pulls/46`
  (`draft=False`, `mergeable=True/clean`) **antes** de chamar o merge.

### 2.2 Exigencia de revisao: o que os dados dizem

* O endpoint agregado **nao traz** a chave `required_pull_request_reviews` (protecao efetiva sem regra de
  revisao ativa), enquanto o sub-endpoint devolve `{"required_approving_review_count": 1, …}`.
  Os dois corpos coexistem; **a pratica do repo resolve a ambiguidade**: tres PRs mescladas com zero
  revisoes por este account, e `enforce_admins=true` nao as impediu.
* A instrucao pedia para **interromper se houvesse bloqueio**. Nao houve bloqueio: `PUT /merge`
  respondeu **HTTP 200** com `merged: true`. Nenhuma protecao foi alterada, removida ou contornada, e
  nenhuma aprovacao foi forjada — o account e o autor da PR, e o proprio GitHub **recusaria** auto-aprovacao.
* Risco de governanca residual (a regra declarada no sub-endpoint) permanece **nao resolvido** e segue
  listado como pendencia propria na secao 6.

## 3. Testes pos-integracao na `main` `ffb397add`

* Worktree: `<RAIZ>/.workspace/worktrees/i010-main`, `HEAD=ffb397add`, `tree=0b85d0c1a3a8…`,
  0 entradas sujas antes da corrida; `platform/dist` provisionado (272 arquivos).
* Ambiente: Python 3.15.2, Node v26.13.1, FFmpeg/FFprobe 9.1 portaveis
  (`<RAIZ>/.workspace/tools/ffmpeg/`), `REQUIRE_RENDER=1`, `PYTHONUTF8=1`, `TMPDIR` dentro de `<RAIZ>`.

* Faixa executada das **03:19:39Z as 03:25:09Z** (`i010-run-fast.sh`, log `i010-run-fast.log`):

| Campo | Valor |
| --- | --- |
| comando | `python tools/run_tests.py --fast --json` |
| **rc** | **0** |
| **ok** | **True** |
| **total / passed / failed / errors / skipped** | **507 / 505 / 0 / 0 / 2** |
| duracao | 328,33 s (suite interna: 325,95 s) |
| modulos | **32** (`totalModules=32`, grupo agregado `fast`) |
| `failureNames` | `[]` |
| `archivesGuard` | `ok=True` (raiz de archives da worktree vazia — mesma condicao de I-008/I-009) |
| residuos | `git status --porcelain --untracked-files=all` = **0** antes e depois |

* **Skips nomeados por re-execucao direta** do modulo na worktree (`python -m unittest
  tools.tests.test_render_hyperframes -v` → `Ran 6 tests ... OK (skipped=2)`):
  * `RendererVersionTest.test_versao_reflete_runtime_instalado` → *"runtime HyperFrames nao instalado
    nesta estacao"*;
  * `HyperframesDiagnosticTest.test_rejects_symlink_escape` → *"symlink nao permitido:
    [WinError 1314]"* (estacao sem privilegio de simbologico).
  Ambos sao **condicao desta estacao**, identicos aos registrados na I-008 e I-009.
* **Cobertura real do codigo que entrou (verificado, nao assumido):** o skip relevante para a Trilha A e
  apenas local. No CI, `local-render-validation.yml` faz `npm ci` em `renderers/hyperframes` (step
  "Instalar runtime HyperFrames para os testes de integracao") e depois roda
  `python -m unittest -v tools/tests/test*.py` com `REQUIRE_RENDER=1` — com o `package.json` do runtime
  presente, `test_versao_reflete_runtime_instalado` **executa** (nao pula) e o `REQUIRE_RENDER` transforma
  skip de render em falha. Esse job fechou **`success` nos dois sistemas** no head `fa015939d`. O caminho
  de `export_delivery` que chama `renderer_version()` tambem e exercitado por
  `renderers/hyperframes/tests/adapter-smoke.sh` (chamada real a `tools/render_hyperframes.py`), dentro do
  gate HyperFrames — igualmente `success` nos dois sistemas.
* **Conferencia de conteudo na main `ffb397add`:** `tools/produce_video.py` contem o roteamento
  (`--renderer` com escolhas `ffmpeg`/`hyperframes` + mensagens de guard) e `tools/render_hyperframes.py`
  contem `renderer_version()` usado no manifesto (`'renderer': {'adapter':…, 'engine':'hyperframes',
  'version': renderer_version(root)}`); `docs/migracao-hyperframes/HF-006-RELATORIO-CONSOLIDACAO.md`
  presente (14.445 bytes). Alcance pela main: `823d75198..ffb397add` = **5 commits** (4 da PR + merge).

## 4. CI disparado pela integracao

* O push de merge na `main` disparou **2 check-runs** (`ubuntu-latest · render real`,
  `windows-latest · render real`), ambos `in_progress` as 03:18:37Z. Sao os jobs de `push` de
  `local-render-validation.yml` (`docs/**` e `tools/**` estao em `paths:`). `hyperframes-validation.yml`
  so tem `pull_request`/`workflow_dispatch`, por isso nao corre na main.
* Monitor `i010/watch-main.sh` armado; duracao historica dessa banda na main: ~40–60 min. Re-medido as
  03:26:37Z: **2/2 ainda `in_progress` (8,4 min)**. Re-medido as **03:29:36Z: 2/2 ainda `in_progress`
  (11,4 min)**, `started_at` 03:18:11Z/03:18:12Z, run `47026583333`. A `main` so deve ser tratada como
  verde depois do fecho; pelo historico da #49 (job windows ate 70,4 min), a expectativa de conclusao e
  entre ~04:00Z e ~04:30Z. `i010-MAINCHECKS-final.json` guarda a medicao.
* **FECHOU VERDE as 04:18:42Z** (`i010-MAINCHECKS-closed.json`): **2/2 `completed` / `success`**, zero
  `failure` e zero `skipped` — ubuntu render **51,5 min** (03:18:11Z→04:09:42Z) e windows render
  **60,4 min** (03:18:12Z→04:18:38Z), run `47026583333`. A `main` `ffb397add` esta, portanto, **validada
  pelo CI da propria plataforma**, e nao apenas pela faixa local.
* **PR #49 fechou verde nesta janela** (`i010/re-fc98bb8fe.json`, 03:26:37Z): **6/6 `success`**,
  0 pendentes — ubuntu render 40,1 e 61,6 min; windows render 57,7 e **70,4 min**; HyperFrames 2,8/8,5 min.
  Isso encerra a unica pendencia de evidencia da I-009 e libera a cadeia #47/#49 para decisao.

## 5. Situacao da PR #47 para a proxima decisao

Medido em `i010-irmao47.sh` as 03:20Z, somente leitura.

| Item | Valor |
| --- | --- |
| Estado | **aberta, `draft=True`**, `merged=False`, `updated_at` 02/12 20:27:44Z (intacta) |
| HEAD | `68761d8b41784f0e4968ccb561c97d82f280cfc7` — **sem deriva** desde a I-008/I-009 |
| Base atual | **`codex/hf006-trilha-a`** (= head da #46 ja mesclada), **nao `main`** |
| Diff vs a base | 30 arquivos, **+1051/−7**, 8 commits |
| Ancestralidade | `fa015939d` agora **e ancestral da main** `ffb397add`; `merge-base(main, #47) = fa015939d` |
| merge-tree(`ffb397add` × `68761d8b4`) | **rc=0 limpo**, arvore **`14991276df3de46b752b4581111aed78128c9003`** |
| Comparacao com a I-009 | **identica ao degrau P2 previsto na escada da I-009** (`14991276df3d…`) — a integracao da #46 **reproduziu** a premissa daquele calculo |
| Checks | **10/10 `success`** no head `68761d8b4`, zero pendentes (`i010-checks-47.json`) |

**Ponto de atencao estrutural.** A #47 esta encadeada com **base no ramo da #46**, e nao na `main`.
Mescla-la **como esta** escreve no ramo `codex/hf006-trilha-a`, **nao na `main`** — o conteudo nao chega a
onde se quer. Duas saidas, ambas sem rebase/force-push:

1. **Reapontar a base da #47 para `main`** (`PATCH /pulls/47 {"base": "main"}`): acao de metadado, nao toca
   nenhum ramo. O diff continua os mesmos 30 arquivos +1051/−7, porque `fa015939d` (antiga base) e
   ancestral da `main` atual. **Recomendado**, e e o mesmo padrao que a cadeia #46 → main ja seguiu.
2. Mesclar na base atual e depois abrir PR nova do ramo para a `main`: cria um commit de merge num ramo da
   IDE 2 e uma PR extra — mais superficie, nenhum ganho.

Nota: mudanca de base dispara acao `edited` do evento `pull_request`, que **nao** esta nos tipos padrao
(`opened`, `synchronize`, `reopened`) dos workflows, e os check-runs sao indexados pelo SHA do head — logo
os 10 gates verdes **permanecem** apos o retarget. Re-conferir a lista de checks no head antes de mesclar.

## 6. Pendencias e authorization pendente

* **Render da main (`ffb397add`)**: **RESOLVIDO** — 2/2 `success` as 04:18:42Z (secao 4). Nenhuma
  pendencia de CI aberta nesta integracao.
* **PR #49**: **6/6 `success`** confirmado as 03:26:37Z (`re-fc98bb8fe.json`). Head `fc98bb8fe` sem deriva,
  base = head da #47, continua **Draft** — nada foi mesclado nela.
* **Retarget da base da #47 para `main`** — **nao autorizado** nesta instrucao; e escrita de metadado em
  PR de outro operario. Precisao explicita na proxima decisao.
* **Regra de revisao da `main`**: o sub-endpoint declara `required_approving_review_count: 1` e o agregado
  nao traz a regra; nenhuma das 3 integracoes anteriores foi bloqueada. Deixar a protecao coerente **exige
  decisao do titular** (e a ativacao de required checks continua apenas proposta, nao autorizada).
* **PR #50**: `b026efd` continua **exclusivamente nesta estacao** (ahead 1); nenhum push foi feito.
* Nenhuma alteracao em #41, #49, #50; nenhuma branch da IDE 2 escrita; nenhum deploy; nenhuma campana.

## 7. Preservacao

| Item | Resultado |
| --- | --- |
| Escrita no Git | **somente via API do GitHub** (1 GraphQL + 1 PUT merge). Nenhum `git push`, `commit`, `rebase`, `reset`, `clean`, `stash` |
| Ramo da #46 | preservado (`fa015939d`), confirmado por API e por `ls-remote` |
| Ramos da IDE 2 | `codex/hf006-hyperframes-production-consolidation` `68761d8b4`, `codex/ns001-hf-v11-visual-refinement` `fc98bb8fe`, `codex/n003-operational-readiness` `108a1146d`, `docs/i006-consolidacao` `c8d56105f` — **inalterados** |
| Checkout principal | `## main...origin/main [behind 179]` (era 174; +4 commits da PR +1 merge), `M tools/render_local.py` de outra sessao **intacto**, untracked preservados, nenhuma troca de branch |
| Worktrees | **25** (24 no inicio + `i010-main`, criada por esta operacao). Nenhuma worktree alheia movida ou removida |
| Campanhas / publicacao | nenhuma |
| Servicos pagos | nenhum |

## 8. Veredito e proxima decisao

* **Primeira integracao HyperFrames concluida.** A `main` esta em `ffb397add` e contem a Trilha A da HF-006
  (roteamento explicito de motor no CLI + versao do renderer no manifesto) com a arvore exatamente prevista.
* **Sem regressao local nem remota:** faixa `--fast` verde na main pos-merge (505/507, 0 falhas, 2 skips de
  estacao nomeados) **e** o CI de `push` na propria `main` fechou **2/2 `success`** as 04:18:42Z (ubuntu
  51,5 min / windows 60,4 min). O codigo novo tem cobertura positiva no CI (secao 3).
* **Cadeia preservada:** `codex/hf006-trilha-a` intacta, entao a base da #47 continua resolvendo; a #49
  fechou **6/6 `success`** as 03:26:37Z, o que elimina a ultima pendencia de evidencia da I-009.
* **Duas authorizationes para a proxima etapa**, distintas e nomeadas:
  1. **Reapontar a base da #47 para `main`** (`PATCH /pulls/47 {"base":"main"}`) — sem isto, mesclar a #47
     escreve no ramo `codex/hf006-trilha-a` e o conteudo **nao** chega a `main`.
  2. **Sair de Draft da #47 + mesclar** (`markPullRequestReadyForReview` + `PUT /merge` com
     `merge_method: "merge"` e pin `68761d8b41784f0e4968ccb561c97d82f280cfc7`), com arvore prevista e ja
     validada `14991276df3de46b752b4581111aed78128c9003`.
* **Condicao de contorno: satisfeita.** Os 2 renders de `push` na `main` `ffb397add` fecharam **2/2
  `success`** as 04:18:42Z, entao nao ha CI acumulado sobre uma main nao validada quando a segunda etapa
  for autorizada. Nada foi mesclado nem aberto alem do que esta instrucao permitia.
* Persiste como debito de governanca (nao de evidencia): a divergencia entre o agregado da protecao (sem
  regra de revisao) e o sub-endpoint (`required_approving_review_count: 1`), mais a ausencia de required
  status checks. Nenhuma mudanca foi feita aqui; a ativacao continua **somente proposta**.

## 9. Handoff de portabilidade

* `RAIZ` usada nesta estacao: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
* Diretorios auxiliares criados (todos sob a `RAIZ`):
  `<RAIZ>/.workspace/logs/i010/` (relatorio + 85 arquivos de evidencia e script, **86 itens ao fecho**) e
  `<RAIZ>/.workspace/worktrees/i010-main/` (worktree de teste pos-merge);
  `<RAIZ>/.workspace/tmp/i010-tests/` e `<RAIZ>/.workspace/tmp/mon-main.json`.
* **Arquivos permanentes adicionados ao Git: nenhum.** Esta operacao nao comitou nem enviou nada ao
  repositorio local; a unica escrita no repositorio foi o merge da #46 **feito pela API do GitHub**.
* Arquivos mantidos somente em `.workspace/`: este relatorio e todas as evidencias brutas
  (`i010-*.json`, `i010-*.log`, `raw-*.json`, `i010-posmerge-files.txt`). Se o titular quiser o I-010
  versionado, o destino correto e `docs/auditorias/` — o que exige autorizacao propria (mesma natureza da
  (v) que ainda nao foi dada para o I-008).
* Worktrees: criadas **1** (`i010-main`); removidas **0**; total registrado `git worktree list` = **25**
  (24 no inicio da operacao). Nenhuma worktree alheia foi movida, realocada ou apagada.
* Ferramentas portateis usadas: FFmpeg/FFprobe 9.1 ja instalados em `<RAIZ>/.workspace/tools/ffmpeg/`
  (nenhum download novo, nenhuma instalacao global, nenhum PATH permanente alterado).
* Temporarios removidos: nenhum ainda — a `i010-main` e sua arvore de teste ficam preservadas ate a
  proxima decisao; `platform/dist` copiado para a worktree e `TMPDIR` de teste permanecem la dentro.
* `git status --short --branch`: `## main...origin/main [behind 179]`, `M tools/render_local.py`
  (de outra sessao, intocado), untracked: `.qoder/`,
  `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, 4 arquivos em `04-legendas/`
  (`ns001_roteiro_001_v21_studio_bella.srt`, `..._narracao.txt`, `ns001_roteiro_001_v2_studio_bella.srt`,
  `..._narracao.txt`) e `skills-lock.json`.
* Nenhum `reset --hard`, `clean`, `stash`, `push`, `rebase`, squash, force-push, `robocopy /MIR`, deploy,
  publicacao de campana, alteracao de protecao de ramo, exclusao de midia orfa ou uso de servico pago.

**Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`** — unica excecao declarada: o cache do proprio harness em `%TEMP%\qoder-cli\` (fora do controle desta operacao).

## 10. Fecho (04:18Z–04:30Z)

* **CI da `main` fechado e confirmado por dois observadores independentes**: `b300hf5pi` reportou
  `2026-12-03T04:18:42Z MAIN FECHOU 2 check-runs {'success': 2}` e o monitor `b2bd8rgg3` reportou o mesmo
  estado as `04:19:36Z`. Medicao gravada em `i010-MAINCHECKS-closed.json`: ubuntu render **51,5 min**
  (03:18:11Z→04:09:42Z) e windows render **60,4 min** (03:18:12Z→04:18:38Z), ambos `completed`/`success`,
  run `47026583333`. **A `main` `ffb397add` esta validada.**
* Re-confirmacao de somente leitura apos o fecho (`i010-FINAL-pr-{41,46,47,49,50}.json` + `ls-remote`):
  `refs/heads/main` = `ffb397add`; **#46 closed/merged**; **#41, #47, #49, #50 seguem open/Draft, `merged=False`,
  com os mesmos heads** (`108a1146d`, `68761d8b4`, `fc98bb8fe`, `c8d56105f`) e as mesmas bases de antes.
  Ramos `codex/hf006-trilha-a` (`fa015939d`) e os quatro ramos da IDE 2 **inalterados**.
* Deriva detectada: **nenhuma**. Nenhum check `failure`, `queued` ou `skipped` pendente em nenhuma das
  cinco PRs nesta janela.
* Nada foi mesclado, aberto, fechado, agendado ou publicado alem do escopo da instrucao I-010. A segunda
  etapa (retarget da base da #47 + sair de Draft + mesclar) permanece **sem autorizacao** e nao foi iniciada.

### 10.1 Correcao de registro (09:39Z) — watcher orfao da I-006

Ao fechar a operacao foi encontrado **um processo residual vivo** que os itens anteriores deste relatorio
davam por encerrado: `tail.exe -n 0 -F <RAIZ>/.workspace/logs/i006/rec41-render3.log`, PID 17984, criado as
21:04:33 locais (00:04Z) pelo monitor `bdqnfob8c` da sessao `3c1c8274` (operacao I-006). O bash pai ja estava
morto, entao o `tail -F` ficou orfao e nunca saiu, porque `tail -F` nao tem condicao de termino.

* **Nenhum dado em risco:** a banda vigiada fechou as 01:28:34Z com `exit_render=0`, `total=374 passed=373
  failed=0 errors=0 skipped=1 ok=True guard_ok=True`. O log esta intacto em
  `<RAIZ>/.workspace/logs/i006/rec41-render3.log` (4 286 bytes, 74 linhas, confirmado apos o encerramento).
* **Acao:** `taskkill /PID 17984 /F` (rc=0). A arvore bash da sessao antiga (22844/10664/11468) se desfez com
  ela e ja nao existia ao tentar matar. Nenhuma sessao ativa foi tocada; nenhum arquivo foi apagado.
* **Verificacao pos-acao:** zero `tail.exe`/`sleep.exe` vivos; restam apenas os shells bash do proprio
  ferramenta; todos os `.output` da sessao antiga com idade >= 540 min. O monitor `bdqnfob8c` encerrou na hora.
* **Licao de metodo:** monitores `tail -F` precisam de saida por condicao (o script `watch-main.sh` da I-010
  ja sai quando o estado fecha), e o inventario de encerramento deve conferir **processos vivos**, nao so
  worktrees e `git status`. Os relatorios I-006 a I-010 afirmaram "nenhuma operacao Git pendente" sem medir
  processos; a afirmacao passa a incluir esse item.

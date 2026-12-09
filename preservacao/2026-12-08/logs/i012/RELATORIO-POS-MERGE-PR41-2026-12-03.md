# Pós-merge da PR #41 (N-003) — I-012 Etapa B

Data: 03/12/2026 · Estação: `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
Autorização: "IDE 1 — Autorização da Etapa B da PR #41 — N-003", 13 condições, sem merge da #50, sem deploy.
Dossiê de origem: `RELATORIO-I-012-RECONCILIACAO-PR41-2026-12-03.md` (§16 = Etapa A).

## 1. Resultado em uma linha

A PR #41 foi **mesclada na `main` às 18:51:07Z** como merge commit `3538cf80303e4333f7e5b4a8812b244fc6eca5e1`,
com dois pais (`402670164` + `6401bf3`) e **árvore idêntica à projeção aprovada** (`e8264cd9f803…`).
Validação fechou inteira: **8/8 check-runs `success`** em `push` até 19:52:34Z, 201 testes críticos + banda
oficial `--fast` **513/511/0/0/2** no próprio commit de merge, nada de outra sessão alterado, e a worktree da
tarefa removida após o gate da condição 13. **Sem deploy, sem publicação de campanha, sem merge da #50.**

## 2. Pré-flight (18:48:10Z–18:48:40Z, somente leitura)

| Condição | Exigido | Medido |
| --- | --- | --- |
| 1 · PR aberta e Ready for Review | `state=open`, `draft=false` | `open`, `draft=False` |
| 1 · Base | `main` | `base.ref=main`, `base.sha=402670164d54…` |
| 1 · Integrável | `mergeable=true`, `clean` | `True` / `clean` |
| 2 · HEAD pinado | `6401bf394a37b189e50eb36d3651f0ca135bcd78` | idêntico na API e no `git ls-remote` |
| 3 · `main` sem avanço | `402670164d54a7fdf81e485aa26862ce9080d04f` | idêntico no `ls-remote` (18:48:10Z e 18:48:40Z) |
| 4 · Gates técnicos | 12 aprovados, CodeRabbit fora da contagem | 13 check-runs = **12 `completed`/`success`** + `CodeRabbit` `skipped` (app `coderabbitai`), 0 pendentes |
| Diff | 18 commits / 31 arquivos / +3.031 / −78 | confirmado |
| Projeção aprovada | árvore de `6401bf3` | `e8264cd9f803149f64ee2fb0d70bf8a131453850` |

Conteúdo do HEAD antes do merge: `local-render-validation.yml:59` com `timeout-minutes: 120`; documentos
reconciliados com 495 / 2.338 / 175 / 295 linhas (`CI-E-PRS`, `ESTADO-ATUAL`, `README`, `MAPA-DOCUMENTAL`);
`git status` da worktree vazio.

## 3. Execução do merge e as duas recusas da API

| # | Hora (UTC) | Chamada | Resposta | Interpretação |
| --- | --- | --- | --- | --- |
| 1 | 18:48:42Z | `POST /pulls/41/merge` | **HTTP 404** `{message:"Not Found"}` | verbo errado: o endpoint de merge é `PUT`. Escrita nenhuma ocorreu (PR seguiu `open`, `main` inalterada, verificado 18:48:51Z) |
| 2 | 18:48:59Z | `PUT /pulls/41/merge` com `sha` + `merge_method=merge` | **HTTP 403** `"Merging stacked PRs via this endpoint is not supported. Use the asynchronous merge endpoint instead."` | o endpoint síncrono não suporta PRs em stack (a própria documentação o afirma) |
| 3 | 18:51:09Z | `PUT /pulls/41/merge-async` com `sha` + `merge_method=merge` + `merge_action=direct_merge` | **HTTP 202** `status=pending`, `uuid=d6206efa-e47a-4502-a449-de55c6769929`, `expected_head_sha=6401bf3…`, `bypass_rules=false` | aceito; pino do SHA transportado como `expected_head_sha` |
| 4 | 18:51:17Z | `GET /pulls/41/merge-async/{uuid}` | `status=merged`, `sha=3538cf80303e…` | concluído em ~8 s |

**Diagnóstico da stack antes de aceitar a via assíncrona.** A documentação do `merge-async` adverte que, para
PR em stack, "a operação inclui todas as PRs abertas *downstack*" — o que violaria a condição 8. A API devolve
o objeto `stack` na PR:

```
#41 stack = {"id":4476460, "number":42, "base":{"ref":"main","sha":"402670164d54…"}, "size":2, "position":2}
#40 stack = {"id":4476460, "number":42, "base":{"ref":"main","sha":"402670164d54…"}, "size":2, "position":1}
```

A stack tem exatamente dois membros, e o membro *downstack* (`position 1`) é a **PR #40, já mesclada em
02/12/2026 18:05:10Z (`state=closed`)**. Nenhuma PR aberta ocupa posição abaixo da #41, então a operação
assíncrona não poderia arrastar outra PR. Reforço: `GET /pulls/42` devolve 404 (o `number` é o identificador
interno da stack, não uma PR viva), e nenhuma PR aberta tem base ou head em
`codex/n003-operational-readiness`.

Também verifiquei por ascendência quais heads abertos já estavam dentro de `6401bf3`: `2bb1414` (head da #34)
e `3cf2fdc` (head da #35) são ancestrais, mas as duas têm base em outros branches (`feat/ns001-studio-bella-v2`
e `codex/operacao-resultado-24`), que não mudaram — por isso permanecem `open`, `draft=true`, com o mesmo
`updated_at` de antes do merge. Conteúdo desses commits entrou na `main` porque é o conteúdo aprovado da #41
(árvore `e8264cd`), não porque a stack os mesclou.

Trocar o endpoint **não** alterou a semântica autorizada: continua merge commit (`merge_method=merge`), com
pino do HEAD, sem squash, sem rebase, sem `bypass_rules`, sem tocar proteção. O `merge-async` é hoje a via
recomendada pela própria GitHub inclusive para merges diretos.

## 4. Validação do commit resultante (condição 9)

```
sha     = 3538cf80303e4333f7e5b4a8812b244fc6eca5e1
parents = 402670164d54a7fdf81e485aa26862ce9080d04f 6401bf394a37b189e50eb36d3651f0ca135bcd78
tree    = e8264cd9f803149f64ee2fb0d70bf8a131453850
committer = GitHub · author = Jonatasbottaro · data = 2026-12-03T15:51:07-03:00
subject = Merge PR #41 (N-003): estabilizacao operacional
```

| Verificação | Resultado |
| --- | --- |
| Pais | exatamente 2: pai 1 = `main` antiga, pai 2 = HEAD pinado da #41 |
| Árvore vs projeção aprovada | **idêntica** (`e8264cd9f803…`); `git diff 3538cf8 6401bf3` = vazio |
| Diff `main` antiga → merge | 31 arquivos, +3.031 / −78 = mesmo diff anunciado pela PR |
| Ascendência | `6401bf3` ancestral do merge: sim · `402670164` ancestral: sim |
| Ponta da `main` | `3538cf80303e4333f7e5b4a8812b244fc6eca5e1` (`ls-remote`) |
| PR #41 | `state=closed`, `merged_at=2026-12-03T18:51:07Z`, `merge_commit_sha=3538cf8…`, `merged_by=Jonatasbottaro` |

## 5. Integridade do conteúdo integrado (condição 6)

Na árvore do commit de merge: `.github/workflows/local-render-validation.yml:59` = `timeout-minutes: 120`;
`docs/governanca/CI-E-PRS.md` 495 linhas com 6 ocorrências de "120"; `docs/contexto/ESTADO-ATUAL.md` 2.338
linhas; `docs/README.md` 175 linhas; `docs/governanca/MAPA-DOCUMENTAL.md` 295 linhas. A igualdade de hash de
árvore com `6401bf3` é prova mais forte que a leitura amostral: **todos** os 31 arquivos chegaram byte a byte.

Diretórios tocados pela integração: `docs/auditorias` (8), `tools/tests` (6), `.github/workflows` (4),
`tools` (3), `docs/contexto` (3), `docs/governanca` (2), `docs` (2), `tools/studio/frontend/src/styles` (1),
`tools/studio/frontend/src/components` (1), `tools/studio` (1).

## 6. Proteção e demais PRs (condições 7, 8 e 12)

- Proteção da `main` pós-merge: mesmas chaves da leitura anterior — `required_status_checks` e
  `required_pull_request_reviews` **ausentes** (regras não configuradas); `enforce_admins: true`,
  `allow_force_pushes: false`, `allow_deletions: false`, `required_linear_history: false`,
  `required_signatures: false`, `required_conversation_resolution: false`, `block_creations: false`,
  `lock_branch: false`. Nenhuma escrita de proteção foi feita.
- Diferença entre o snapshot de todas as PRs antes do merge (18:49Z) e depois (18:54Z): **apenas a #41**
  mudou (`open`→`closed`, `merged_at`, `updated_at`). #46, #47, #49 seguem `closed`/mescladas com os mesmos
  heads e `updated_at`; #50 segue `open`, `draft=true`, head `c8d56105fa`, `updated_at 2026-12-03T00:08:16Z`;
  #34, #35, #43, #44, #45 intactas.
- Checkout principal e worktrees: ver §10.

## 7. Suítes críticas de regressão na `main` integrada (condição 10)

Executadas **no commit de merge `3538cf8`**, na worktree `.workspace/worktrees/i012` (detached no SHA,
`git status` vazio), com `python tools/run_tests.py --_worker …` — mesma superfície dos blocos dirigidos da
baseline pré-merge em `6401bf3`. Janela local 15:52:43 → 16:22:19 (29 min 36 s).

| Bloco | Testes | Falhas | Erros | Skips | `ok` | Duração pós-merge | Duração baseline (`6401bf3`) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `i22-trio` — fila (`test_studio_queue_finalization`, `test_queue_process_restart`, `test_studio_queue`) | 24 | 0 | 0 | 0 | true | 490,3 s | 470,3 s |
| `contratos-46` — produção (`test_produce_video`, `test_render_local`) | 58 | 0 | 0 | 0 | true | 553,6 s | 560,1 s |
| `studio-leve` (`test_studio_templates`, `test_studio_connections`) | 13 | 0 | 0 | 0 | true | 105,1 s | 104,4 s |
| `video-studio` (`test_video_studio`, `test_campaign_studio_e2e`) | 57 | 0 | 0 | 1 | true | 419,3 s | 425,5 s |
| `media-preflight` (`test_studio_media`, `test_studio_preflight`) | 49 | 0 | 0 | 0 | true | 204,0 s | 204,4 s |
| **Somatório dos 5 blocos** | **201** | **0** | **0** | **1** | **todos `ok`** | 1.772 s | 1.765 s |

Paridade exata com a baseline: mesmas contagens por bloco, inclusive o mesmo 1 skip em `test_video_studio`
(já catalogado como limite de estação, não regressão). Diferenças de duração dentro do ruído (±4 %).

Gates Node `network-guard` + `security`: `rc=1` com **1 ocorrência de `Cannot find module 'puppeteer-core'`**,
idêntica à baseline pré-merge (`../i012/hf-seguranca.log` também com 1 ocorrência). Causa ambiental da estação,
não do conteúdo; a autoridade dessa cobertura continua sendo o CI (`npm ci` antes do teste).

**Banda oficial `--fast` no mesmo commit (fechou às 16:28 local / 19:28Z):**

| Campo | `3538cf8` (pós-merge) | `6401bf3` (baseline pré-merge) |
| --- | --- | --- |
| total / passed / failed / errors / skipped | **513 / 511 / 0 / 0 / 2** | 513 / 511 / 0 / 0 / 2 |
| `ok` | **true** | true |
| duração | 327,5 s | 340,5 s |
| módulos da faixa `fast` | 33 | 33 |
| `archivesGuard` | `ok=true`, `filesBefore=0`, restored/descartados vazios | idêntico |

Paridade exata. A janela foi 16:22:46 → 16:28:23 local, iniciada **depois** do término da banda dirigida
(o `ArchivesGuard` serializa o acesso ao arquivo). Nota honesta sobre `filesBefore=0`: o guard aponta para
`.workspace/archives` **da própria worktree**, que está vazio — o mesmo limite já registrado na I-006
(guard vacuo em worktree; a blindagem real dos masters é manual). Não é mudança introduzida pela #41.
Como a árvore do merge é byte-idêntica à do HEAD (`e8264cd9f803…`), a re-medição é redundância deliberada,
não uma dúvida sobre o conteúdo.

## 8. Workflows pós-merge, gate por gate (condição 11)

Medido em `3538cf8`, janela 18:51:12Z → **19:52:34Z**. Snapshot inicial às 19:25Z (`posmerge-final-checks.json`),
fecho em `posmerge-jobs-render-final.json`, `posmerge-checks-8-8.json` e `CI-POS-MERGE.txt`. O push do merge
produz **8 check-runs** (não 12: no HEAD da PR havia 5 runs porque o `render real` corria em `push` **e** em
`pull_request`; na `main` só existe o `push`):

| Gate (workflow) | Job / check-run | Evento | Resultado final | Duração |
| --- | --- | --- | --- | --- |
| `platform-validation.yml` | ubuntu-latest · Node 24 | push | **success** | 0,4 min |
| `platform-validation.yml` | ubuntu-latest · Node 22 | push | **success** | 0,7 min |
| `platform-validation.yml` | windows-latest · Node 24 | push | **success** | 0,9 min |
| `platform-validation.yml` | windows-latest · Node 22 | push | **success** | 1,0 min |
| `studio-frontend-ci.yml` | ubuntu-latest · Astryx Studio Frontend | push | **success** | 3,4 min |
| `studio-frontend-ci.yml` | windows-latest · Astryx Studio Frontend | push | **success** | 5,2 min |
| `local-render-validation.yml` | ubuntu-latest · render real | push | **success** | 61,3 min |
| `local-render-validation.yml` | windows-latest · render real | push | **success** | 46,1 min |

Contas finais: **8 check-runs = 8 `completed`/`success`, 0 falha, 0 pendente** (`Counter` confirmado por
releitura da API às 19:54Z, não por extrapolação do vigia). Runs: platform `47178459021`, Astryx
`47178459083`, render `47178459035` — todos `completed`/`success`. Nenhum `queued`, `in_progress` ou
`skipped` foi contado como sucesso.

O teto contratuado pela #41 foi exercido de verdade e sobrou folga: o pior caso pós-merge foi **61,3 min**
contra `timeout-minutes: 120` e o piso de teste 90 min. O Windows caiu para 46,1 min aqui contra 74,0 min no
HEAD da PR — variância de runner, que é exatamente o que motivou o teto de 120.

Gates que **não** disparam em `push`, e por quê:

| Gate | Motivo | Consequência |
| --- | --- | --- |
| HyperFrames (`hyperframes-validation.yml`) | o arquivo só declara `pull_request` + `workflow_dispatch`; não há `push:` | a cobertura dos 18 testes Node **não existe na `main`** por desenho — só na PR. Rodar agora exigiria `workflow_dispatch`, fora desta autorização |
| CodeRabbit | app de revisão ligado ao evento de PR; sem PR no push | ausente aqui é esperado; e, onde aparece `skipped`, **não** é sucesso |
| `temporal-pilot-ci.yml` | filtro de caminhos `orchestration/temporal/**` não tocado pela #41 | verde herdado da `main`, não re-medido |
| `video-preview.yml` | filtro por `02-reels-shorts/*.mp4`; o diff não contém mp4 | idem |

Paridade com a banda local: o único ponto que o CI cobre e a estação não cobre é o `network-guard.test.mjs`
(`puppeteer-core`), e ele **só roda no gate HyperFrames**, que não dispara em push. A prova válida continua
sendo o verde do `pull_request` no HEAD `6401bf3` (12/12), registrado na §2 e no dossiê I-012.

Gatilhos declarados nos workflows (lidos da árvore mesclada), que explicam o que dispara ou não em `push`:

| Workflow | Gatilhos | Em `push` na `main` |
| --- | --- | --- |
| `platform-validation.yml` | push + PR, filtrado por `platform/**` e o próprio arquivo | disparou (o workflow mudou pela #41) |
| `local-render-validation.yml` | push + PR + dispatch, matriz ubuntu/windows | disparou, 2 jobs `render real` |
| `studio-frontend-ci.yml` | push + PR, filtrado por `tools/studio/**` | disparou, 2 jobs Astryx |
| `hyperframes-validation.yml` | **apenas** `pull_request` + `workflow_dispatch` | **não pode disparar em push** |
| `temporal-pilot-ci.yml` | push + PR, filtrado por `orchestration/temporal/**` | não disparou (caminhos não tocados) |
| `video-preview.yml` | push, filtrado por `02-reels-shorts/*.mp4` | não disparou (nenhum mp4 no diff) |

## 9. Ressalvas registradas

1. **`puppeteer-core`**: a execução local de `renderers/hyperframes/tests/network-guard.test.mjs` voltou a
   falhar com `Cannot find module 'puppeteer-core'` — 1 ocorrência, idêntica à baseline pré-merge
   (`.workspace/logs/i012/hf-seguranca.log`). Causa ambiental da estação (ausência de
   `renderers/hyperframes/node_modules`), coberta em CI por `npm ci` antes do teste.
2. **HyperFrames fora do pós-merge**: por não ter gatilho `push`, o gate do motor não corre na `main` após o
   merge; ele correu no HEAD `6401bf3` enquanto PR (ubuntu + windows, `success`). Rodar agora exigiria
   `workflow_dispatch`, o que não está autorizado nesta etapa.
3. **`main` local da estação**: o checkout principal continua 201 commits atrás do remoto antes do fetch —
   alinhamento das estações é por Git e fica para quando o titular decidir.
4. **Endpoint**: o merge usou `merge-async` por imposição da plataforma (PR em stack). Registrado aqui para
   que a discrepância com a redação literal "endpoint de merge" não pareça uma mudança de método.

## 10. Worktrees, áreas de trabalho e a condição 13

- `git worktree list`: **28 entradas durante a etapa, todas sob `<RAIZ>`** (1 checkout principal + 27 em
  `.workspace/worktrees/`) → **27 após a remoção descrita abaixo**; nenhuma jamais fora da raiz, nenhuma
  criada ou removida além do necessário desta tarefa.
- Worktree da tarefa: `.workspace/worktrees/i012` passou de `6401bf3` para **detached em `3538cf8`**
  (`git checkout --detach`, `git status` vazio antes e depois). A branch local `i012-pr41` continua apontando
  para `6401bf3`, que agora está contido em `origin/main` — `git branch -a --contains 6401bf3` devolve
  `i012-pr41`, `remotes/origin/main`, `remotes/origin/HEAD` e `remotes/origin/codex/n003-operational-readiness`,
  prova de que a worktree **não guarda commit exclusivo**.
- Evidências: relatório, JSONs de banda, `runs-live.json` e capturas da API vivem em
  `.workspace/logs/i012/` e `.workspace/logs/i012-posmerge/`, fora da worktree. Dentro dela só há material
  regenerável (`node_modules`, `platform/dist`, `.workspace/tmp/` local).
- Checkout principal: intacto — ` M tools/render_local.py` e os mesmos untracked de outras sessões
  (`.qoder/`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, 4 arquivos em `04-legendas/`,
  `skills-lock.json`). `main` local ainda atrás do remoto (estado de estação, não da integração).
- **Remoção da worktree (condição 13): EXECUTADA às 16:56–16:57 local (19:56–19:57Z)**, depois de fechada a
  última evidência (CI 8/8 às 19:52:34Z e `--fast` às 19:28Z). Gate de segurança antes de apagar:
  `git status --porcelain` **vazio**; **nenhum processo vivo** com `*worktrees*i012*` na linha de comando
  (varredura `Win32_Process` → 0); `devlogs` da worktree idênticos por nome e tamanho aos da raiz
  (19 arquivos, 0 nomes exclusivos); `.workspace/tmp/i012/` interno continha só `ws-pr.txt` (vazio) e
  `watch-ci.sh` — este **copiado para `<RAIZ>/.workspace/tmp/i012/watch-ci.sh` antes** (SHA-256 `e2d699ec…`
  igual nas duas pontas); commits todos em `origin/main`/na branch remota. `git worktree remove --force` +
  `git worktree prune` e **nunca** `rm -rf` sobre worktree registrada.
- **Fato novo de estação:** `git worktree remove --force` **desregistrou** a worktree mas falhou ao apagar o
  diretório com `error: failed to delete '…i012': Filename too long` (MAX_PATH), deixando 2.335 arquivos
  órfãos de checkout (sem `.git`, portanto já fora do registro — não é worktree fantasma). O remanescente foi
  removido por script PowerShell usando o prefixo de caminho longo `\\?\` num `-File` (as tentativas diretas
  pela bash mangavam o prefixo mesmo com `MSYS_NO_PATHCONV=1`/`MSYS2_ARG_CONV_EXCL='*'`). Resultado:
  `REMOVIDO_OK arquivos_antes=2335`, `git worktree list` = **27 entradas** (1 principal + 26), todas sob
  `<RAIZ>`, `git worktree prune -v` sem saída (nenhum registro órfão). As worktrees de outras sessões
  (`hf001`…`salao02-identidades`, incluindo a `i041-tree` em decisão pendente) seguem intactas.

## 11. Parecer preliminar sobre a preparação da PR #50

Estado lido às 18:54Z, **somente leitura** (merge da #50 não autorizado nesta etapa):

| Item | Medido |
| --- | --- |
| Estado | `open`, `draft=true`, `merged_at=null`, `updated_at 2026-12-03T00:08:16Z` |
| Head | `c8d56105fa56` em `docs/i006-consolidacao` · 3 commits (`1e242e5`, `12e1f9e`, `c8d5610`) |
| Base | `main`, com `base.sha` ainda registrado em `823d75198ee3` |
| Conteúdo | 3 arquivos: **novo** `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` (+975), `docs/README.md` (+2 −1), `docs/governanca/MAPA-DOCUMENTAL.md` (+2 −1) |
| Mergeabilidade | `mergeable=null` / `mergeable_state=unknown` — o GitHub ainda recalculou após o avanço da `main` |

**Distância e conflito provado.** `merge-base(3538cf8, c8d5610)` = `823d751` (02/12 20:01). A `main` está
**46 commits** à frente; a #50, 3. `git merge-tree --write-tree 3538cf8 c8d5610` (simulação sem escrita)
produz **2 conflitos de conteúdo**: `docs/README.md` e `docs/governanca/MAPA-DOCUMENTAL.md`. São exatamente as
duas tabelas de índice que a #41 acabou de alterar (+32 e +18 linhas desde o merge-base) e que a I-012 já tinha
reconciliado uma vez. O arquivo principal da PR — o relatório I-006 — não colide: `RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md`
não existe na `main` (os 15 arquivos de `docs/auditorias` já integrados são outros).

**Preparo sugerido (espelho do procedimento da I-012, sem nada executado):**

1. Worktree isolada em `.workspace/worktrees/<tarefa>` na ponta `c8d5610`, `merge --no-ff` da `main`
   `3538cf8`, reconciliando as duas linhas de índice por fusão manual (manter a linha do I-006 **e** as linhas
   N-003 que a #41 trouxe), sem rebase e sem force-push.
2. Atualizar a narrativa do próprio relatório I-006 e dos índices: a #41 está **integrada** em `3538cf8`
   (18:51:07Z), o teto do render é 120 min com piso contratual de 90, e a cadeia real de merges é
   #40 → #48 → #46 → #47 → #49 → #41. É o mesmo tipo de obsolescência que a I-012 corrigiu na #41.
3. Conferir se as linhas de `MAPA-DOCUMENTAL` que a #50 escreve sobre `JOB-PRESO-EM-RUNNING-I005` já foram
   substituídas pelas versões da #41, para não reintroduzir texto antigo ("novo/vigente na branch").
4. Rodar a banda dirigida afetada (documentos entram nos gates de contrato de CI: `test_ci_workflows`,
   contagem de bandas) e conferir 4 gates no novo head antes de retirar o Draft.
5. Só então: un-Draft por `markPullRequestReadyForReview`, com `mergeable_state=clean` reconfirmado. Atenção:
   a #50 **não** tem `stack` no payload, então o endpoint síncrono `PUT /merge` deverá servir para ela.
   Verificado em todas as 34 PRs do repositório (`posmerge-all-prs-after.json`): as duas únicas empilhadas
   eram #40 e #41 (stack `42`) e **ambas estão fechadas**; as 10 PRs abertas (#1, #30, #31, #34, #35, #39,
   #43, #44, #45, #50) não têm stack — ou seja, o 403 "stacked PRs" da Etapa B não se repete aqui.

Risco a citar na decisão: o relatório I-006 descreve o estado da `main` e das PRs em 02/12; versioná-lo como
está, logo depois de a #41 ter mudado esse mesmo estado, cria duas narrativas canônicas sobre os mesmos
objetos. A reconciliação no item 2 não é opcional se a PR for integrada.

## 12. Handoff de portabilidade

- **Raiz usada (`git rev-parse --show-toplevel` nesta estação):** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- **Diretórios auxiliares criados/empregados nesta etapa**, todos sob a raiz:
  `.workspace/logs/i012-posmerge/` (banda dirigida, `runs-live.json`, log do `--fast`);
  `.workspace/tmp/i012/` (capturas da API, scripts `i012-postmerge-band.sh` e `watch-postmerge-ci.sh`,
  `TMPDIR` de execução); `.workspace/worktrees/i012/` (árvore detached em `3538cf8` onde os testes rodaram);
  `.workspace/logs/i012/` (este relatório e o dossiê da Etapa A).
- **Trabalho da tarefa fora do diretório temporário do projeto:** nenhum artefato de projeto foi movido para
  fora de `.workspace/` e nada temporário virou canônico. O `TMPDIR` do runner foi fixado em
  `.workspace/tmp/i012` justamente para evitar `%TEMP%`.
- **Arquivos permanentes adicionados ao Git nesta etapa:** nenhum. A única escrita foi na plataforma (API:
  merge da #41) e o conteúdo versionado chegou à `main` pelo próprio merge commit `3538cf8` — nenhum commit
  local foi criado, conforme a autorização.
- **Arquivos mantidos somente em `.workspace/` (não sincronizam):** este relatório, o dossiê
  `RELATORIO-I-012-RECONCILIACAO-PR41-2026-12-03.md`, os JSONs/log das bandas e as capturas da API.
  **Bloqueio declarado:** versioná-los em `docs/auditorias/` exigiria um commit, e criação de commit não está
  nesta autorização; a pendência continua na tarefa #26.
- **Worktrees:** criadas nesta etapa = 0; **removidas = 1** (`.workspace/worktrees/i012`, após o gate da
  condição 13 — ver §10). Total final `git worktree list` = **27 entradas** (1 checkout principal + 26 em
  `.workspace/worktrees/`), **todas sob a raiz**, `git worktree prune -v` sem saída. As 26 worktrees das
  demais sessões seguem registradas e intactas. Branch local `i012-pr41` (`6401bf3`) mantida: está contida em
  `origin/main`; deletar branch não foi autorizado.
- **Ferramentas portáteis usadas:** nenhuma baixada ou instalada (Python 3.15, Node e git já presentes; o
  token do GitHub veio de `git credential`, sem arquivo de credencial no projeto).
- **Temporários removidos:** a árvore inteira da worktree (2.335 arquivos) e, nela, os staging de render e os
  `devlogs` duplicados. Preservados deliberadamente em `<RAIZ>/.workspace/`: os relatórios, os JSONs/log das
  bandas, as capturas da API, o `watch-ci.sh` resgatado e o `remove-i012-worktree.ps1` (registra o remédio de
  MAX_PATH). Nada de outra sessão foi descartado.
- **`git status --short` no checkout principal ao fechar:** ` M tools/render_local.py` + untracked
  `.qoder/`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, 4 arquivos em `04-legendas/`
  (`ns001_roteiro_001_v2*_studio_bella*.srt/.txt`) e `skills-lock.json`. Nenhum arquivo rastreado inesperado;
  nenhuma operação Git pendente; nenhuma alteração de outras sessões tocada. `main` local
  `behind origin/main 220` (estado de estação — alinhamento fica para decisão do titular).
- **Exceção declarada — saídas internas do aplicativo (2 árvores, não controláveis pela tarefa):** o harness
  do Qoder grava captura de stdout e saída de ferramenta **fora** da raiz, em
  `C:/Users/Usuario/.qoder/tmp/C--Users-Usuario-Documents-GitHub-marcasalao-marketing/tool-outputs/`
  (11 sessões, 163 arquivos, sendo 5 desta sessão) e em
  `C:/Users/Usuario/AppData/Local/Temp/qoder-cli/C--Users-Usuario-Documents-GitHub-marcasalao-marketing/`
  (93 diretórios de sessão, 474 arquivos, 2,3 MB — inclui os `.output` das tarefas em background desta etapa,
  `b51chijrs` e `bdbh4urs0`). São cópias de transcrição do aplicativo, criadas pelo runtime e não por decisão
  desta tarefa; o caminho é fixo e não há como redirecioná-lo sem mudar configuração global do aplicativo.
  **Nenhuma evidência necessária à tarefa existe somente lá:** a banda, os JSONs, os relatórios e as capturas da
  API foram escritos em `<RAIZ>/.workspace/logs/i012{,-posmerge}/` e `<RAIZ>/.workspace/tmp/i012/`. A varredura
  inicial que fiz deste item estava errada (procurou o marcador só no primeiro nível de `%TEMP%`); a redação
  acima reflete a verificação completa e está declarada como exceção em vez de omitida.
- **Caminhos que ficaram limpos:** nenhum arquivo do projeto em `C:/Temp`, `D:/Temp`, `/tmp`, `%TMP%` ou na
  pasta pessoal fora das duas árvores do aplicativo acima. O `TMPDIR` dos runners foi fixado em
  `<RAIZ>/.workspace/tmp/i012`, portanto nem os temporários de teste vazaram para fora.
- **Confirmação textual exigida pela regra:** nenhum arquivo ou diretório relacionado ao projeto foi criado
  ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`, com a única exceção já
  declarada no item anterior (saída interna do aplicativo, não do projeto).

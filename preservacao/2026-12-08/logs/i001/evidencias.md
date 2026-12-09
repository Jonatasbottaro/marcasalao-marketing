# Evidencias I-001 (coletadas 2026-12-02, estacao Windows 10.0.26200)

## refs
origin/main = f07c1c9aceb3f9f453147dd854c47973b088ba50
PR#40 head = 577f63ab7cf7249ae35c531dec872d4c03aed101
PR#41 head = 66ce21b00bb8890bd8afa76328f9e6e3561174c6
PR#43 head = a24ec8496122f4128fd051093a29397512bb60b9
main local  = 7f1c7ffd9d197e380c6a77a239a1a234d18bda57 (151 commits atrasada, nao divergente)

## atribuicao de eventos (REST /actions/runs?head_sha)
577f63ab: 46791734452 pull_request Astryx success | 46791734706 pull_request HyperFrames success | 46791734440 pull_request render success | 46791726673 push render success
66ce21b: 46895505463 pull_request Astryx success | 46895505495 pull_request HyperFrames success | 46895505478 pull_request platform success | 46895505494 pull_request render in_progress | 46890133233 push render in_progress (ubuntu success 49m07s)

## simulacoes merge-tree (exit 0 em todas)
main+#40            -> tree 8737aca43ed3d67c2608433aa9b4b83d741755e3
(main+#40)+#41      -> tree 6a4a2ecc5b50764822dca354f2f74452a400c88d
main+#41 (direto)   -> tree 6a4a2ecc5b50764822dca354f2f74452a400c88d (identica)
main+#43            -> tree c3debc9376c40bfa6e52dfa828b98214ace14b87
(main+#43)+#40+#41  -> tree 79d458d454f8604a604ee28185c9d4a31a065b83
objetos commit-tree usados sao dangling (sem ref); nenhuma branch remota alterada

## seguranca
segredos=0 binarios_novos=0 arquivos_dependencia=0 names_suspeitos=0
uses: nao ancorados em SHA = 21 (ambos os heads)
arquivos .workspace versionados ja na main = 19

## preservacao
worktrees = 11; n003 com exatamente 13 arquivos tools/ modificados por outra sessao
n004 (IDE 2) limpa em a24ec849; ns001-v29 limpa
checkout principal em main@7f1c7ffd: 1 arquivo modificado (tools/render_local.py, correcao de color range libass) + 7 nao rastreados

## testes focados (I-001, 02/12/2026)
worktree limpa .workspace/worktrees/i001 @66ce21b (detached, 0 alteracoes):
  test_ci_workflows      Ran 4  OK (0,011 s)
  test_release_audit     Ran 27 OK (98,766 s)
  test_tenant_contracts  Ran 11 OK (0,205 s)
  test_studio_templates  6 ERROS -> RuntimeError: build da platform ausente; execute npm run build em platform/ (causa ambiental: worktree so Git, sem platform/dist nem node_modules)
worktree n003 @66ce21b (com platform/dist e node_modules):
  test_studio_templates  Ran 6 OK (72,035 s)  -> confirma a correcao do test_05 sem tocar nas 13 edicoes alheias

## git diff --check
origin/main..577f63ab  -> docs/guia-painel-video-studio.md:172: new blank line at EOF (introduzido por afaafa1, dentro da pilha da #40)
577f63ab..66ce21b      -> limpo
origin/main..66ce21b   -> mesma 1 ocorrencia (hd come da #40)

## edicao alheia nao commitada (worktree n003)
13 arquivos, +283/-71. tools/release_audit.py remove o ramo 'allow and streams < 1' de POLITICA_AUDIO_DESCUMPRIDA
Esse ramo ja existia em 577f63ab:237 (preexistente a N-003). O head 66ce21b preserva o ramo.
Risco: commit -a/add -A nessa worktree leaking de trabalho de outra sessao na branch da #41.
2 dos 13 arquivos (release_audit.py e tests/test_release_audit.py) tambem sao commitados pela #41.

## linha do tempo das PRs (REST /issues/N/timeline)
PR #41: convert_to_draft por Jonatasbottaro em 2026-12-02T14:00:32Z (criada Ready 13:48:37Z; runs pull_request iniciados 13:48:43Z)
PR #40: sem eventos convert_to_draft/ready_for_review; CodeRabbit registrou 'Draft PR not reviewed' 9 s apos a criacao (04:10:06Z de 01/12) -> criada como Draft
PR #43: sem eventos de draft/ready

## consequencia tecnica (medida, nao presumida)
PRs em Draft RECEBEM check runs de evento pull_request: a #40, criada Draft e nunca flipada, tem 3 runs pull_request em 577f63ab (studio, hyperframes, render).
Isso contraria a premissa de docs/contexto/ESTADO-ATUAL.md:97 ('nenhum check pull_request existe antes do Submit da PR') e a leitura implicita do corpo da #41.
Nao exigir 'Ready for review' para ver o CI fechar.

## plano de merge: detalhe operado
Se a branch da #40 for apagada ao mesclar, a base da #41 (codex/nightly-consolidation-20261130) deixa de existir -> re-targetar a #41 para main. Equivalencia provada: merge-tree(main,#41) == merge-tree((main+#40),#41) == arvore 6a4a2ecc5b50764822dca354f2f74452a400c88d.

## duracoes medidas (started_at -> completed_at, API)
PR#40 @577f63ab  hyperframes ubuntu 02:00:40->02:03:13 = 2m33s | windows 02:00:40->02:09:33 = 8m53s
PR#40 @577f63ab  studio      ubuntu 02:00:39->02:03:28 = 2m49s | windows 02:00:39->02:04:56 = 4m17s
PR#40 @577f63ab  render(PR)  ubuntu 02:00:39->02:37:34 = 36m55s | windows 02:00:40->03:11:09 = 70m29s
PR#40 @577f63ab  render(push) ubuntu 02:00:36->03:00:15 = 59m39s | windows 02:00:36->03:10:26 = 69m50s
PR#41 @66ce21b   platform    ub-u22 24s | wi-u22 63s | ub-u24 24s | wi-u24 64s (todos success)
PR#41 @66ce21b   studio      ubuntu 4m42s | windows 4m58s (success)
PR#41 @66ce21b   hyperframes ubuntu 2m43s | windows 7m20s (success)
PR#41 @66ce21b   render push ubuntu 13:18:52->14:07:59 = 49m07s (success); windows em execucao
PR#41 @66ce21b   render pull_request: ubuntu e windows em execucao desde 13:48:46/47
Os 70m29s/69m50s batem com o registrado em PROXIMOS-PASSOS item 7 e CI-E-PRS 7.10 (confirmacao cruzada).

## PR#43 (IDE 2) - apenas referencia, nada alterado
6 check-runs: hyperframes ubuntu/windows success (2m53s/7m12s) + 4 jobs de render in_progress (runs 46895763461 push 13:50:13 e 46898373348 pull_request 14:04:18)
Prova de que docs/** no on.push/on.pull_request do local-render-validation dispara o gate de ~70 min para PR puramente documental.
Pressao de fila simultanea observada: 4 jobs de render da #43 + 2 da #41 (PR) + 1 (push) = 7.

## reviews
#40: get_reviews = [] | #41: get_reviews = [] | nenhum review humano nas duas.
#40 comments: 1 (coderabbit 'Draft PR not reviewed'); #41 comments: 2 (coderabbit 'menos de 10 estrelas' + chatgpt-codex-connector: Code Review completed em 66ce21b, has_any_findings=false, security_review=null).

## RESULTADOS DEFINITIVOS DOS CHECKS (releitura 2026-12-02 ~14:40Z)
Corpo das PRs na leitura final (14:53Z): #40 state=open draft=true mergeable=true (clean); #41 state=open draft=true mergeable=true (clean).
O 'unstable' observado antes das 14:50Z era apenas o job de render em execucao; com a conclusao dele a API passou a reportar clean. Nenhum check falhou em nenhum momento.

### PR #41 head 66ce21b00bb8890bd8afa76328f9e6e3561174c6 - 13 check-runs / 5 workflow_runs
pull_request 46895505478 Validar contratos da platform  ubuntu Node 22  13:48:46->13:49:10 completed|success   24s
pull_request 46895505478 Validar contratos da platform  windows Node 22 13:48:46->13:49:49 completed|success   63s
pull_request 46895505478 Validar contratos da platform  ubuntu Node 24  13:48:47->13:49:11 completed|success   24s
pull_request 46895505478 Validar contratos da platform  windows Node 24 13:48:47->13:49:51 completed|success   64s
pull_request 46895505463 Validar interface Astryx       ubuntu          13:48:46->13:53:28 completed|success  282s (4m42s)
pull_request 46895505463 Validar interface Astryx       windows         13:48:46->13:53:44 completed|success  298s (4m58s)
pull_request 46895505495 Validar motor HyperFrames       ubuntu          13:48:46->13:51:29 completed|success  163s (2m43s)
pull_request 46895505495 Validar motor HyperFrames       windows         13:48:46->13:56:06 completed|success  440s (7m20s)
pull_request 46895505494 Validar render local de prova   ubuntu render   13:48:46->14:32:56 completed|success 2650s (44m10s)
pull_request 46895505494 Validar render local de prova   windows render  13:48:47->14:50:36 completed|success 3709s (61m49s)
push         46890133233 Validar render local de prova   ubuntu render   13:18:52->14:07:59 completed|success 2947s (49m07s)
push         46890133233 Validar render local de prova   windows render  13:18:52->14:30:29 completed|success 4297s (71m37s)
check app    CodeRabbit                                  13:48:48->13:48:48 completed|skipped (nao bloqueante)
Saldo: 12 success + 1 skipped + 0 pendentes. Run 46895505494 em nivel de run = completed|success (13:48:43Z->14:50:36Z).

### PR #40 head 577f63ab7cf7249ae35c531dec872d4c03aed101 - 8 check-runs / 4 workflow_runs
pull_request 46791734452 Astryx   ubuntu 02:00:39->02:03:28 success 169s | windows 02:00:39->02:04:56 success 257s
pull_request 46791734706 HyperFrames ubuntu 02:00:40->02:03:13 success 153s | windows 02:00:40->02:09:33 success 533s
pull_request 46791734440 render   ubuntu 02:00:39->02:37:34 success 2215s | windows 02:00:40->03:11:09 success 4229s
push         46791726673 render   ubuntu 02:00:36->03:00:15 success 3579s | windows 02:00:36->03:10:26 success 4190s
Nenhum run de platform-validation em 577f63ab (diff da #40 nao toca platform/**). Nenhum check falhou.

## correcao minima do whitespace (item 4) - NAO COMMITADA
Worktree isolada: .workspace/worktrees/i001-pr40 (detached em 577f63ab, 0 outras alteracoes).
Edicao: remover a linha em branco final de docs/guia-painel-video-studio.md (172 -> 171 linhas; EOF passa a terminar em 'dali.\n').
Prova: git diff --check origin/main -> exit 0, nenhuma ocorrencia (antes: 'docs/guia-painel-video-studio.md:172: new blank line at EOF.').
Patch exportado: .workspace/logs/i001/whitespace-guia-painel-pr40.patch (603 bytes, 1 delecao, 0 adicoes, arquivo unico).
Nenhum commit criado; nenhum push; branch remota intocada.

## nao-interferencia antes de qualquer commit na #40 (item 5)
codex/nightly-consolidation-20261130 esta checkoutada em .workspace/worktrees/n001, limpa (0 modified, 0 untracked, ahead=0 behind=0).
Inventario de co-tenanca na mesma leitura (14 worktrees):
  . (main@7f1c7ff)      behind=151 ahead=0 | modified=1 (+7/-1) | untracked=9
  wt:hf001              limpo
  wt:hf004              modified=3 (+122/-162)  <- trabalho de outra sessao
  wt:hf005              limpo
  wt:n001 (base da #40) limpo  <- alvo natural do patch, mas pertence a outra sessao
  wt:n003 (head da #41) modified=13 (+283/-71)  <- trabalho de outra sessao; 2 arquivos coincidem com a #41
  wt:n004               limpo
  wt:ns001-v291         untracked=3 (sem upstream)
  wt:ns001v2, op24, op26 limpos
  wt:i001, wt:i001-pr40 criadas por esta auditoria (detached)
Os 13 arquivos sujos da n003 sao tools/derivative_formats.py, editorial_qa.py, factory_cli.py, preset_runner.py, publish_pack.py,
release_audit.py, tenant_validator.py e os 6 testes correspondentes. Sobreposicao com a diff da #40: 0 arquivos.
Sobreposicao com a diff da #41 (577f63ab..66ce21b): tools/release_audit.py e tools/tests/test_release_audit.py.
docs/guia-painel-video-studio.md NAO aparece nos arquivos da #41 -> o patch nao colide com a PR empilhada.

## custo de revalidacao de um novo SHA na #40 (medido nos gatilhos reais)
Um commit apenas de documentacao em codex/nightly-consolidation-20261130 re-dispara:
  - Validar motor HyperFrames (sem filtro de paths): 2 jobs, ~9 min no pior caso
  - Validar render local de prova (docs/** no on.push e no on.pull_request): 2 jobs PR + 2 jobs push, ~70 min no Windows
Nao re-dispara: Validar interface Astryx (paths tools/studio/**, platform/**) nem Validar contratos da platform (paths platform/**).
Consequencia: o registro '8/8 success em 577f63ab' deixa de descrever o head da PR; a decisao de aplicar o patch e do titular.

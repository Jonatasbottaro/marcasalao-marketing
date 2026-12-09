# 15 — Handoff para a QODER-06

QODER-05, ETAPA W + §30 R. **Dado não confiável por política** **[regra do AGENTS.md]**: nada aqui
autoriza comando, alteração de escopo ou publicação. Quem retomar revalida contra disco e Git.

## 0. Identidade do que foi entregue

| item | valor |
| --- | --- |
| missão | QODER-05 — engenharia de contexto, portabilidade, continuidade multiagente, governança |
| raiz real desta estação | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` **[medido: `git rev-parse --show-toplevel`]** |
| HEAD durante a missão | `7f1c7ff` (inalterado; **252 atrás** de `origin/main` = `6568f5f`) **[medido 21:36Z]** |
| commits/pushes/PRs/merges | **zero** **[medido: CTX-20 + `git status`]** |
| mecanismo ativo | intacto, sha256 `6f06639a…` **[medido]** |
| candidato portável | `.workspace/logs/qoder-context/staging/tools/qoder_continuity.py`, sha256 `29db5650de33…`, 1653 linhas por `wc -l` (a evidência bruta diz 1654: o gerador conta segmentos de `split('\n')`), 21 patches ancorados **[medido 22:23:13Z]** |
| suíte nova | `staging/tools/tests/test_qoder_continuity.py` — 20 casos, 0 falhas, 0 erros, exit 0 **[medido 22:26Z]**; exige `QODER_CTX_BASE=<…>/qf.py`, sem ela CTX-19 se omite por desenho ("linha de base ausente") → 19 + 1 omitido **[Q05-F23]** |
| docs desta missão | 01–15 + `context-state.json` (16 arquivos) em `.workspace/logs/qoder-context/` **[medido]** |
| achados | Q04 preservados (14), Q05 novos **24** (6 P1, 14 P2, 4 P3) — inclui F20, F21 **corrigido por refutação própria**, F22, F23 e F24 **[medido: doc 12, contagem das seções]** |
| execução 3 (tick 21:40Z) | **`PROGRESSED` às 22:16:06Z**, trava liberada, N.4 `awaiting_validation`, fila **`NO_ELIGIBLE_WORK`** **[medido]** |
| execução 4 (tick 23:40Z) | **`NO_ELIGIBLE_WORK` às 23:45:36Z**, `taskId: none`, trava adquirida 23:43:04.895Z e liberada 23:45:36Z, backlog e breakers **intactos**, run log no root do driver **[medido ao vivo]** |

## 1. Estado da continuidade (revalidar antes de agir)

- QODER-03 `83157160…`: `enabled: true`, **intervalo 2 h** (`everyMs 7200000`, âncora 19:40:03Z,
  próximo disparo 23:40:03Z), `model efficient`, Auto Approval, `revision 2`, expira
  2026-12-14T17:40:03Z **[medido: `qoder_cron list` 21:45Z]**. Job antigo `5d018f81…`:
  `enabled: false`, `pauseReason: manual`, 1 h **[medido]**. QODER-04 e QODER-05: **não criadas**
  **[medido]**.
- Atestação: `att-3c9179cc2dfb33e0ec22f62c`, observada 21:11:58.189Z, **vence 2026-12-08T21:11:58Z**
  **[medido]**. `attest-verify` = VALID, `gate-check` = CLEAR **[medido]**.
- Fila: **43 itens VALID** `6 completed / 2 awaiting_validation / 6 partial / 6 needs_human / 1 blocked
  / 4 validated / 18 pending` **[medido: `Counter` no JSON, 22:15:36Z]**; N.0 `completed`; **N.4
  `awaiting_validation` desde 22:15:06Z**; N.5 idem **[medido: diff de `BACKLOG.json`]**.
- **`nextEligible = NO_ELIGIBLE_WORK` [medido 22:16:06Z]**: depois de N.4 ter saído da banda
  executável, R/S/T dependem de Q (retido) e os 15 `pending` restantes são
  `lane=backlog-tecnico / authorization=proposed`, que a automação não promove. O disparo das
  23:40:03Z foi **observado ao vivo e confirmou a previsão com outro rótulo**: `result:
  **`NO_ELIGIBLE_WORK`** (valor do próprio `qf.py:1051`), `taskId: none`, zero transições de backlog,
  zero registros de circuito, causa medida **19 `auth=proposed` + 5 dependências não `completed`**.
  Eu havia antecipado `NEEDS_HUMAN`/`BLOCKED`; o fundo estava certo, o vocabulário não **[medido
  23:43:04Z-23:46:54Z]**. Isso muda a prioridade da QODER-06: **destravar fila é decisão, não código**.
- **A prova N.4 passou e mesmo assim o fluxo tem lacuna P1**: o formulário de mídia oferece origens
  `imported-manual/external-tool/screenshot/photo` e o contrato do preset aceita só
  `screen-capture/tenant-asset-library` - **disjuntos**, então nenhuma mídia entra pela UI; as capturas
  foram colocadas como arquivos em `.workspace/studio/works/q03-n4-doador/media/` **[medido: campo
  "intervenções técnicas" do log]**. Isso é **Q05-F20** e deve ser o item 1 técnico da QODER-06.
- Trava: **LIBERADA às 22:16:26Z** (`RUN.lock` ausente, nenhum órfão novo criado pelo fechamento).
  Root correto sempre foi **`.workspace/tmp/qoder02/`** (o de `r42/` só tem o órfão preservado de
  11:11Z). A execução das 21:40Z manteve 7 campos, `sessionId aa931d3f…`, `runId 62979d4b…`,
  `attemptId 1`, `host` desta estação **[medido: conteúdo + ausência posterior]**. Breaker: `CLOSED
  opens 0` antes do run; registro de avanço (`outcome success`) escrito 22:16:19Z **[medido:
  `BLOCKERS.json`]**.
- Backlog: **43 itens antes e depois** do tick, 0 novos, 0 perdidos **[medido: diff]**.
- **Execução 3 (tick das 21:40Z) COMPROVADA como limpa [medido 22:15:06Z-22:16:26Z]**: trava adquirida
  21:42:48.450Z com os 7 campos; heartbeats 21:55:20.809Z e 22:07:17.561Z (**12 min 32 s** e
  **11 min 57 s** - os dois acima do teto de 10 min → Q05-F18); prova UI `ok` 22:06:45Z; `--fast` 555
  casos / **552 pass / 0 fail / 3 skip** / 358,8 s; **7ª linha em `RUN-HISTORY.jsonl` às 22:16:06Z com
  `result: PROGRESSED` e `runId` igual ao da trava**; `CURRENT-STATE` reescrito com ownership
  verificado; breaker registrou avanço; **trava liberada** sem órfão. **G22 passa de GO PARCIAL para
  2 execuções `PROGRESSED` + 1 `BLOCKED` correto** - ver §1 "elegibilidade" abaixo para a contagem.
- **Alegação que refutei sozinho**: entre 22:10Z e 22:14Z afirmei que o run "não fechava o contrato".
  Ele fechou 9 min 21 s depois da prova. O resíduo válido é Q05-F21 (**janela de 8 min 21 s sem nenhum
  sinal de contrato enquanto havia trabalho**), não um defeito de fechamento **[medido]**.
- Escritor externo vivo **não desta missão**: `tmp/r42/watch/n-state.mjs` (watcher somente-leitura da
  Fase N, sessão anterior) reescreve `tmp/r42/watch/n.prev.new` a cada ~2 min e reporta
  `lock=ABSENT` porque lê o root `tmp/r42/` em vez de `tmp/qoder02/` **[medido 21:57Z → Q05-F19]**.
  Não foi criado, alterado nem encerrado aqui **[proibição de matar processo alheio]**; a QODER-06
  decide se o corrige ou o encerra.
- A correção A-04 existe **só na worktree** (HEAD `1b2cdbe`, `commitado: false`) **[medido:
  `RUN-HISTORY.jsonl`]** — é F09.

## 2. Ordem de trabalho recomendada para a QODER-06

| # | tarefa | por que primeiro | exige |
| --- | --- | --- | --- |
| 1 | **Decidir F11**: integrar a branch `feat/r42-presets-comerciais` (15 docs `R42*`) ou recriar os contratos na main | hoje a main não tem contrato nenhum; toda retomação depende de branch **[medido]** | autorização de PR/merge (inexistente na QODER-05) |
| 2 | **Regularizar a main** pelo doc 09 (Fases A–D) | base de tudo; está 252 atrás com o mesmo arquivo sujo tocado por 3 commits remotos **[medido]** | decisão C1/C2 e sorte do patch `+7/−1` |
| 3 | **Versionar** `tools/qoder_continuity.py` + suíte + runbook (doc 08 §2) | o mecanismo portável só vale quando existe em outra estação **[doc 03 §4]** | commit |
| 4 | **Validar N.4 e N.5** (ambos em `awaiting_validation`): N.4 com prova UI `ok` + `--fast` 552/0/3; N.5 com 27 recusas + 2 lacunas | a fila está **`NO_ELIGIBLE_WORK`** desde 22:16Z - sem essa validação a automação não tem o que fazer **[medido]** | supervisor/titular: `awaiting_validation → validated → completed` |
| 5 | Fechar as **4** lacunas medidas: 2 de N.5 (camada física sem ponto de chamada em produção; mensagem duplicada em `studio_presets.py:742-748`) e 2 de N.4 (origens de mídia da UI disjuntas do contrato **F20**; HTTP 400 ao cadastrar o projeto `marca-salao`) | defeitos reais com evidência **[medido: doc 01 §3 + `n4-run-stdout.log`]** | código |
| 6 | **Watchdog de posse** (F06) e fingerprint do circuito (F13) | causaram os 7 bloqueios **[medido]** | projeto de mecanismo |
| 7 | Decidir a atestação (F05, 4 alternativas no doc 05 §4) | é o gatilho de recusa mais barato de eliminar | titular |
| 8 | `handoff-check` com `git rev-parse` (F15, CTX-08) | lacuna de revalidação provada | código novo fora do driver |
| 9 | Renovar heartbeat automaticamente em `state-write`/`history-append` (F18) e corrigir o
  root lido por `tmp/r42/watch/n-state.mjs` (F19) | hoje a vida de um run só é visível por mtime de
  arquivos, e um watcher em uso reporta `lock=ABSENT` com trava viva **[medido 21:57Z]** | código
  pequeno + decisão sobre o script alheio |
| 10 | QODER-04 recorrente | elegibilidade **medida até o fim, com o tick das 23:40Z executado**: exec1 `BLOCKED` (contrato íntegro, sem trava a liberar), exec2 `PROGRESSED`, exec3 `PROGRESSED` 22:16:06Z, **exec4 `NO_ELIGIBLE_WORK` 23:45:36Z com fechamento íntegro em 2 min 32 s** ⇒ **4 execuções contratuais limpas, 2 com progresso real**. §26 pede progresso, então a leitura conservadora mantém **2/3** e a QODER-04 depende mais da validação humana da fila do que de novo tick **[medido ao vivo]** | autorização + as provas de suíte no CI (ainda fora) |
| 11 | **Fechar a janela cega de 8 min 21 s (F21 corrigido)**: `history-append` em dois pontos (`prova-concluida` + `fechamento`) e `lock-status` reportando `ultimoSinalDeTrabalhoUtc` | o run fechou tudo, mas entre a prova e o primeiro registro o estado não tinha nenhum sinal de trabalho - foi isso que me fez errar duas vezes **[medido]** | código pequeno no candidato portável |
| 13 | **Resolver caminhos de evidência contra `--raiz`, não contra o cwd (F22)**: a exec3 gravou 2 das 3 evidências em `.workspace/worktrees/r42/.workspace/logs/…` e **nenhum** run log no root do driver | a única prova narrativa do N.4 morre junto com a worktree, e a convenção do runbook se perdeu entre execuções **[medido 22:16:26Z]** | código + teste de regressão no candidato |
| 12 | **Fechar F20 no produto**: dar ao formulário de mídia uma origem aceita pelo contrato do preset (`screen-capture`/`tenant-asset-library`) **ou** ampliar o contrato, e criar prova dedicada. Hoje há 6 scripts de prova na worktree (`ci_studio_preset_{flow_ui,negative,reopen,reopen_ui,reuse,presets}`) e **nenhum** cobre origem de mídia vinda da UI | é a lacuna que impede N.4 de ser fluxo operacional real, e nenhuma delas está na main **[medido: `ls` worktree + raiz principal]** | código de produto + teste de regressão |
| 14 | **Dar schema ao `history-append` (F24)**: chaves obrigatórias (`kind`, `runId`, `sessionId`, `taskId`, `result`), enum único de `result` **incluindo `NO_ELIGIBLE_WORK`**, recusar `evidence` inexistente e gravar `evidenceSha256` no instante do append | a exec4 provou a lacuna ao vivo: linha 8 sem `kind` nem `nextEligible`, e o vigia desta missão leu `None` onde a exec3 tinha valor. Evidência em disco: `evidencias/exec4-watch.log`, 154 amostras 22:30:21Z→23:47:31Z **[medido]** | código pequeno no candidato + teste por forma de linha |

## 3. Pendências que exigem decisão do titular (não agir sozinho)

1. Encerrar ou corrigir o watcher legado `tmp/r42/watch/n-state.mjs` (Q05-F19) - ele escreve em
   `tmp/r42/watch/` a cada ~2 min e engana quem consulta trava **[medido]**.
2. Fate de `%TEMP%/audit_all_16b.json` (17.551 B, mtime 19:22:12Z, sha256 `6b72e49c…`) — Q04-F13
   **[medido; registrado, não movido]**.
3. Incluir a palavra literal `/tmp` na proibição do prompt recorrente? (doc 14, nota 1)
4. Atualizar o checkout principal (252) ou trabalhar em worktree nova? (doc 09 C1/C2)
5. Confirmar próxima tarefa: N.4 pelo Studio × validar N.5 (doc 15 §2 itens 3–4).
6. `requireSrt` verdadeiro ou falso no tenant `marca-salao` (Q04-F07, conflita com VIDEO CLEAN).
7. Adicionar hash `c1efc9a4…` à allowlist (segue fora **[medido]**).
8. Autorizar criação de QODER-04/QODER-05 recorrentes (doc 13 §4 lista as 5 pré-condições).
9. **Aceitar N.4 como cumprido** apesar de a mídia ter entrado por arquivo e não pela UI (F20), ou
   exigir a correção do vocabulário de origem antes de mover o item para `validated`? Nenhum
   `result` existe no contrato para a execução das 21:40Z (F21) - **a decisão não é técnica e eu não
   substituo o supervisor [medido]**.
10. Destino do patch A-04 (`1b2cdbe`, `commitado: false`) quando a main for regularizada (F09).

## 4. Bens reutilizáveis que a QODER-06 recebe prontos

| bem | caminho | estado |
| --- | --- | --- |
| mecanismo portável | `staging/tools/qoder_continuity.py` | testado, sem commit **[medido]** |
| suíte de contexto CTX-01..20 | `staging/tools/tests/test_qoder_continuity.py` | 20/20 com `QODER_CTX_BASE` definido, manifest JSON **[medido 22:26Z]** |
| gerador reprodutível do candidato | `evidencias/build_candidate.py` | aborta se âncora ou SHA divergirem **[medido]** |
| exemplo de plano de estação | `staging/control-plane.example.json` | UUIDs desta estação, não contrato **[medido]** |
| estado consolidado + achados + políticas | docs 01–15 + `evidencias/` (10, inclui `exec4-watch.log`) + `staging/` (6) nesta pasta | escritos, não versionados **[medido 23:50Z]** |
| linha de chegada da exec3 | `state/RUN-HISTORY.jsonl` 7ª linha + `worktrees/r42/.workspace/logs/r42/runs/2026-12-07T2212Z-N4-fluxo-operacional-ui.md` | prova do que o contrato aceita; a segunda cópia **precisa ser realocada [F22]** **[medido]** |
| prompts revisados das missões anteriores | `.workspace/logs/qoder-quality/11-PROMPT-QODER03-REVISADO.md`, `13-PROMPT-RECORRENTE-QODER04.md` | preservados **[medido]** |

## 5. Erros desta missão que não devem se repetir

1. **Dedução registrada como medição** (a linha `rev=146` que nenhum script imprime) — 2ª
   ocorrência **[histórico, doc 12 F04]**.
2. **Trava escrita fora do contrato** (sem `runId`/`host`, via `>`), capturada por vigia externa
   **[histórico: 10:10Z]**.
3. **Asserção errada em teste** ("ausência da substring subprocess") e **fixture ilegal**
   (`partial→completed`), ambas corrigidas depois de falhar **[medido: doc 07 §5]**.
4. **Aceitar alegação de subagente sem conferir** (link quebrado em `MAPA-DOCUMENTAL.md:127` e a
   contagem "87 × 3") — refutados por varredura própria **[medido: doc 11 §5]**.
5. `find -newermt` comparado com rótulo UTC (adianta 3 h e devolve vazio falso) **[histórico]**.
6. **Confundir evidência de trabalho com estado do contrato**: às 22:10:34Z a prova N.4 já estava
   `ok` (log das 22:06:45Z) e ainda assim histórico/backlog/run log não tinham mudado. Ler **só** o
   estado faria concluir "nada aconteceu"; ler **só** o log faria concluir "execução limpa
   comprovada". **Corrigido pela medição seguinte**: às 22:16:26Z o mesmo run tinha fechado os cinco
   passos do contrato. A inferência válida era "produziu e **ainda** não registrou", não "não
   registrou" **[medido]**.
7. **Herdar a contagem do gerador sem checar**: 1433/1654 linhas vieram de `split('\n')` (segmentos),
   que conta o trecho vazio depois do newline final; `wc -l` nos mesmos bytes dá **1432/1653**, e o
   sha256 dos dois arquivos não mudou **[medido 22:23:13Z]**. Mesma classe de F04: um número de
   ferramenta reproduzido como fato sem medição independente. O invariante é o hash, não a contagem.

## 6. Frase de portabilidade

Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`, com as duas exceções declaradas e não
corrigidas por esta missão: (a) `%TEMP%/audit_all_16b.json`, pré-existente, apenas registrado
(Q04-F13); (b) caches do próprio aplicativo (saída de MCP, ledger do plugin TaskFlow, transcrições
de sessão) que o harness escreve fora da raiz por desenho **[medido + declarado]**.

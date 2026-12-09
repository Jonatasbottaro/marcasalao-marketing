# 01 — Estado atual consolidado (QODER-05)

Gerado em 2026-12-07T21:35Z · sessão supervisor `30051992-5fc6-4e1f-918b-e375f352f681` ·
`<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (medido por
`git rev-parse --show-toplevel`).

Este arquivo consolida o que estava espalhado em `qoder-transition/`, `qoder-foundation/`,
`qoder-quality/` e `r42/`. Não substitui a evidência bruta: cada linha aponta a fonte.
Regra de leitura: **[medido]** = observado nesta execução; **[deduzido]** = conclusão a partir
de medição citada; **[declarado]** = asserção do autor sem medição própria; **[histórico]** =
registrado por missão anterior, não reconfirmado aqui.

## 1. Automações reais

| job | identidade | estado | evidência |
| --- | --- | --- | --- |
| R4.2 (antiga) | `5d018f81-f900-4e98-92f3-77791a119f64` | **`enabled: false`**, `pauseReason: manual`, `everyMs 3600000` (1 h), `revision 3`, `nextRunAt null`, `lastRunAt 2026-12-07T15:10:00Z` **[medido: `qoder_cron list` 21:45Z]** | `qoder-context/evidencias/observacao-renovacao-2026-12-07T2107Z.json` |
| QODER-03 | `83157160-3b31-4121-8ed6-71270fcf8f30` | **`enabled: true`**, `pauseReason: null`, **`everyMs 7200000` = 2 h** (não 1 h), âncora `19:40:03Z`, `model efficient`, `permissionMode auto` (Auto Approval), `outputMode independent`, `revision 2`, expira **2026-12-14T17:40:03Z**, `lastRunAt 20:18:33Z` com duração 28,4 min, `consecutiveFailures 0` **[medido: `qoder_cron list` 21:45Z]** | atestação vigente abaixo |
| QODER-04 | não criada **[medido]** | - | §22 da QODER-04; nenhuma criação autorizada aqui |
| QODER-05 | não criada **[medido]** | — | proibição explícita da própria missão (§5) |

**Tick em execução (Etapa U).** `runningAt = 2026-12-07T21:40:03.013Z`, `nextRunAt = 23:40:03Z`
**[medido]**. Aos 21:42:35.233Z a sessão agendada `aa931d3f-d919-4055-a855-520e3f8d11ad` moveu
`Q03 — N.4 fluxo operacional pelo Studio` de `ready → running` e às **21:42:48.450Z adquiriu a
trava** em `.workspace/tmp/qoder02/RUN.lock` **[medido: diff de `BACKLOG.json` × `.prev` +
conteúdo da trava]**. No momento desta medição o run **não terminou** - resultado ainda **não
observado**; a conclusão da atestação (que expirava 20:11Z e foi renovada 21:11Z) é o que permitiu
a entrada, mas **não** prova progresso **[medido + deduzido, rotulado]**.

Re-verificação às **21:51Z e 21:57Z [medido: `qoder_cron list`, `cat`/`stat` da trava, `find
-newermt`, `git status` na worktree]**: o job permanece `enabled: true`, `revision 2`,
`permissionMode auto`, `everyMs 7200000`, `outputMode independent`, `expiresAt
2026-12-14T17:40:03Z`, `lastDurationMs 1703418` (28,4 min da execução anterior) e `runningAt
21:40:03.013Z` **ainda em curso**; a job antiga `5d018f81` segue `enabled: false` /
`pauseReason: manual` (último disparo 15:10:00Z) - **nenhuma derivação de configuração causada
por esta missão [G24]**. A trava mantém `runId 62979d4b-72d3-48c0-bdb4-6a40564a261b` e
`heartbeatUtc` **renovado às 21:55:20.809Z** - 12 min 32 s depois da aquisição, acima do teto
contratual de 10 min **[medido]**; entre 21:42:48Z e 21:55:20Z não houve **nenhum** sinal de vida
na trava, e o run estava produtivo (`tools/ci_studio_preset_flow_ui_proof.py` escrito às
21:54:43Z; `platform/src/preset-media-verify.ts` e seu teste alterados na branch). Às 21:52Z não
havia processo python/Chrome nem porta 88xx em escuta **[medido]** - a fase de navegador ainda não
começou. `RUN-HISTORY.jsonl` segue em 6 linhas e nenhum log novo apareceu em `runs/` **[medido
21:57Z]**. Registrado como **Q05-F18**.

Escritor externo vivo (não desta missão): `tmp/r42/watch/n-state.mjs`, watcher somente-leitura da
Fase N deixado por sessão anterior, reescreve `tmp/r42/watch/n.prev.new` a cada ~2 min e reporta
`lock=ABSENT` porque lê `.workspace/tmp/r42/RUN.lock`, não o root do driver **[medido
21:57Z]**. Não foi criado, alterado nem encerrado por mim; declarado no handoff e registrado como
**Q05-F19**.

### 1.1 Re-medição às 22:09:55Z e 22:10:34Z - a prova N.4 terminou, o estado não fechou

A mesma trava (`aa931d3f…` / `runId 62979d4b…`) continua viva. O `heartbeatUtc` foi renovado
**22:07:17.561Z**, ou seja, **11 min 57 s** depois do anterior (21:55:20.809Z) - **segundo intervalo
acima do teto contratual de 10 min**, o que confirma que a cadência observada é sistemática e não
escorregão isolado **[medido: `cat` da trava 22:09:55Z]**. Total da janela sem sinal positivo de
vida: 21:42:48Z→21:55:20Z (12 min 32 s) e 21:55:20Z→22:07:17Z (11 min 57 s) **[medido]**.

O que o run fazia nesse intervalo é agora verificável por três fontes independentes, como manda o
runbook: `tools/ci_studio_preset_flow_ui_proof.py` reescrito às **22:05:58Z** (31.123 B) **[medido:
`ls` na worktree]**; `RUN.lock.guard` do root do estado tocado às **21:54:53Z** **[medido]**; e o
desfecho da prova em `.workspace/logs/r42/runs/n4-run-stdout.log` (12.008 B, 127 linhas, mtime
**22:06:45Z**), que termina com **`studio-preset-flow N.4 UI proof ok`** - 17 passos, sem `.next`
sobrando, sem vídeo nem áudio gerados, narração em TXT separado (VIDEO CLEAN preservado) e
`console-errors` limitado a um HTTP 400 esperado **[medido: leitura do log escrito por terceiro]**.
Às **22:10:34Z**, porém, `RUN-HISTORY.jsonl` segue em **6 linhas** (sem `result`), `BACKLOG.json`
segue com mtime 21:42:35Z (N.4 ainda `running`) e nenhum log novo apareceu em
`logs/qoder-foundation/runs/` **[medido]**. Conclusão honesta: **a execução produz trabalho real e
não registra o resultado no contrato** - o fechamento do run (run log, `state-write`,
`history-append`, `lock-release`) ainda não existe quando esta missão encerra, e pode não existir
nunca se a sessão agendada terminar sem cumprir essas etapas. **A terceira execução limpa continua
não comprovada [G22/L]**.

Achados novos derivados dessa medição, com base em log de terceiro (não em execução própria):
**Q05-F20** (lacuna de produto: nenhum vocabulário de origem de mídia do formulário é aceito pelo
contrato do preset) e **Q05-F21** (run produtivo que não fecha o próprio contrato).

Última medição desta missão, **22:14:23Z [medido]**: trava ainda viva (`startedUtc 21:42:48.450Z`,
`heartbeatUtc 22:07:17.561Z` - **7 min 06 s** antes do relógio, dentro do teto), histórico ainda em
**6 linhas**, `BACKLOG.json` ainda com mtime 21:42:35Z, nenhum run log novo em
`logs/qoder-foundation/runs/` e o log da prova parado em 22:06:45Z. Ou seja, **7 min 38 s depois de a
prova terminar `ok`, nenhum passo do contrato foi escrito**.

**CORREÇÃO DESTA SEÇÃO - o run fechou o contrato 2 min depois [medido 22:15:06Z-22:16:26Z]**. A
redação acima ficou verdadeira apenas como fotografia das 22:14Z; a sequência completa, medida arquivo
por arquivo, é:

| hora UTC | artefato | o que mudou |
| --- | --- | --- |
| 22:06:45Z | `r42/runs/n4-run-stdout.log` | prova termina `studio-preset-flow N.4 UI proof ok` |
| 22:07:17Z | `tmp/qoder02/RUN.lock` | heartbeat (2º, 11 min 57 s após o anterior) |
| 22:13:09Z | `r42/runs/n4-fast-suite.json.log` | suíte `--fast` gravada: 555 casos, **552 pass, 0 fail, 3 skip**, 358,8 s |
| 22:14:46Z | `worktrees/r42/.workspace/logs/r42/runs/2026-12-07T2212Z-N4-fluxo-operacional-ui.md` | log narrativo do run (9.642 B) - **gravado dentro da worktree [Q05-F22]** |
| 22:15:06Z | `state/BACKLOG.json` | **N.4 `running → awaiting_validation`**; 43 itens, 0 novos, 0 perdidos |
| 22:15:49Z | `state/CURRENT-STATE.json` | checkpoint reescrito (`state-write ACCEPTED com ownership verified`) |
| 22:16:06Z | `state/RUN-HISTORY.jsonl` | **7ª linha: `kind agendada-qoder03-exec3`, `result PROGRESSED`**, `runId 62979d4b…` igual ao da trava |
| 22:16:19Z | `state/BLOCKERS.json` | registro de avanço (`outcome success`) |
| 22:16:26Z | `tmp/qoder02/RUN.lock` | **arquivo ausente = trava liberada**, sem órfão novo |

Atraso total entre o fim da prova e o registro no contrato: **9 min 21 s** **[medido]**. Entre 22:06Z e
22:16Z a trava não recebeu heartbeat nenhum (8 min 43 s no momento da liberação, dentro do teto de
10 min mas sem nenhum sinal positivo) - é essa janela que me fez afirmar, às 22:10Z e 22:14Z, que o run
"não registrava nada". **A alegação central de Q05-F21 foi refutada pela medição seguinte**; o que
sobra dela é a fragilidade observacional, não um defeito de fechamento **[doc 12 §2, F21 corrigido]**.

Resultado material da execução (fonte: 7ª linha do histórico, escrita pela sessão agendada
`aa931d3f…`, **não** por esta missão): N.4 executado por clique nos 14 passos, 0 `pageerror`, item movo
a `awaiting_validation` por ser artefato local sem commit/PR; `nextEligible = **NO_ELIGIBLE_WORK**` -
R/S/T dependem de Q (retido) e os 15 `pending` restantes são `lane=backlog-tecnico` com
`authorization=proposed`, não promovíveis pela automação **[medido: conteúdo da linha]**. A fila
autônoma está, portanto, **seca**: o gargalo passou a ser decisão humana, não mecanismo.

## 1.2 Execução 4 — tick das 23:40:03Z observado ao vivo (a fila seca confirmada por run, não por inferência)

**[medido 23:43:04Z → 23:47:31Z, vigia em eventos + 154 amostras em disco]** A predição da §6
aconteceu, mas com vocabulário próprio do driver: o run **não** devolveu `NEEDS_HUMAN` nem `BLOCKED`,
devolveu **`NO_ELIGIBLE_WORK`**, que é valor legítimo impresso pelo próprio `qf.py:1051`
**[medido: grep no mecanismo]**. Sequência completa:

| hora UTC | artefato | o que mudou |
| --- | --- | --- |
| 23:41:48Z | `tmp/qoder02/domain-check-run3.json` | gate de entrada, 792 B |
| 23:43:04.895Z | `tmp/qoder02/RUN.lock` | **adquirida**, 7 campos, `sessionId 72295eb3…`, `runId 73a28b93…`, **`taskId: none`** **[medido: `cat`]** |
| 23:45:29.037Z | heartbeat + `state/CURRENT-STATE.json` | única renovação do run, 2 min 24 s após a aquisição (dentro do teto de 10 min) |
| 23:45:36.528Z | `state/RUN-HISTORY.jsonl` | **8ª linha: `result: NO_ELIGIBLE_WORK`**, `runId` igual ao da trava |
| 23:45:36Z | `tmp/qoder02/lock-release-run4.json` + trava | **liberada**, `existsSyncAfter=false`, sem `rm`; ausente na amostra de 23:45:51Z |
| 23:46:17Z | `logs/qoder-foundation/runs/2026-12-07T2343Z-nada-a-fazer.md` | run log **no root do driver** (9.871 B) |

O que **não** mudou, e era esperado que não mudasse **[medido: mtime + `Counter` no JSON]**:
`BACKLOG.json` parado em 22:15:06Z (43 itens, 6 `completed` / 2 `awaiting_validation` / 6 `partial` /
6 `needs_human` / 1 `blocked` / 4 `validated` / 18 `pending`; N.4 continua `awaiting_validation`) e
`BLOCKERS.json` parado em 22:16:19Z — **nenhuma transição e nenhum registro de circuito**, coerente com
um run sem tarefa. A causa medida pelo próprio run: **19 itens `authorization=proposed` + 5
dependências não `completed`**.

Duas coisas boas e uma lacuna nova:

- **F22 não se repetiu**: os 4 caminhos citados na linha existem, o log narrativo está no root do
  driver, e **nenhum** arquivo em `worktrees/r42/.workspace/…` foi tocado depois das 23:40Z
  **[medido: `os.path.isfile` + mtime por arquivo]**. A convenção que a exec3 perdeu foi respeitada na
  exec4 sem alteração de código — ou seja, F22 é **disciplina de sessão**, não invariante do
  mecanismo: precisa virar checagem, não costume.
- **`qoder_cron` ausente no harness agendado de novo**, sondado **uma única vez** e registrado como
  limitação (exec1 bloqueou exatamente por isso). A atestação vigente foi o caminho de prova da
  desativação da automação antiga **[medido: conteúdo do run log]**.
- **Q05-F24 (novo)**: a linha 8 **não tem `kind`, nem `verdict`, nem `nextEligible`**, e introduz
  `note`; a linha 7 tinha os quatro. Consequência imediata e medida: **o meu próprio vigia imprimiu
  `kind= None` / `nextEligible= None`** e só deixou de errar porque reli a linha bruta. Ver §F24 no
  doc 12.

## 2. Atestação do plano de controle

- `attestationId` vigente: `att-3c9179cc2dfb33e0ec22f62c` **[medido]**
- observada 2026-12-07T21:11:58.189Z, válida até 2026-12-08T21:11:58Z (teto de 24 h do
  contrato, nunca além da expiração do job) **[medido]**
- arquivo: `qoder-foundation/state/CONTROL-PLANE-ATTESTATION.json`,
  sha256 `c45285000d26d98873b20db10d33c4e6db4fb1baa71595ed4e75d89d96c2dd00` **[medido]**
- `attest-verify` = válida; `gate-check` = CLEAR **[medido, nesta execução]**
- Limitação estrutural não resolvida: o ambiente agendado **não expõe `qoder_cron`**, então o
  executor não renova a própria atestação — depende do supervisor interativo. Achado Q04-F09
  (P1) continua aberto; o que mudou é que o procedimento de renovação está provado de ponta a
  ponta (E.2), não que a dependência acabou. **[medido + declarado]**

## 3. R4.2 — estado real (não confundir com "integrado")

| frente | estado | base |
| --- | --- | --- |
| N.0 reuso de instâncias | `completed` (validado) | Q04 **[histórico]** |
| N.4 fluxo pelo Studio | **`awaiting_validation`** desde 22:15:06Z; prova UI `ok`, `result: PROGRESSED` na 7ª linha do histórico, trava liberada às 22:16:26Z | `BACKLOG.json` + `RUN-HISTORY.jsonl` + `RUN.lock` ausente **[medido 22:16:26Z]** |
| N.5 matriz negativa | `awaiting_validation` | run 2 da QODER-03, 20:45Z **[medido]** |
| A-04 subtype×extensão | corrigido **na worktree, sem commit** | `2026-12-07T2043Z-n5-matriz-negativa.md` §2 **[medido]** |
| 27 recusas / 2 aceitações | contagem da matriz (29 linhas) | evidência acima §3 **[medido]** |
| Lacuna 1 | cenário 5 aceito pela rota oficial e pela CLI; recusa por bytes só existe na camada física, que não tem chamada em produção | §4.1 **[medido]** |
| Lacuna 2 | mensagem duplicada/contraditória no campo longo (`studio_presets.py:742-748`) | §4.2 **[medido por leitura + resposta]** |
| Lacuna 3 | **nenhuma mídia cadastrável pela UI do preset**: o formulário oferece origens `imported-manual / external-tool / screenshot / photo`, e o contrato aceita só `screen-capture / tenant-asset-library` - conjuntos disjuntos | `n4-run-stdout.log`, campo "intervenções técnicas" **[medido: log escrito por terceiro 22:06:45Z]** |
| Lacuna 4 | cadastro do projeto `marca-salao` recusado pela interface: HTTP 400 "id `marca-salao` pertence a um projeto de exemplo versionado; escolha outro id" | mesmo log **[medido]** |

O checkpoint registra `outcome: completed` para `Q03 — N.5` enquanto o backlog mantém o item em
`awaiting_validation` **[medido nas duas fontes]**. Isso é a Q04-F14, reconfirmada — não é
aprovação do trabalho.

## 4. Git

- `main` local: HEAD `7f1c7ff`, **252 commits atrás** de `origin/main`, suja em
  `tools/render_local.py`; não rastreados: `.qoder/`, `skills-lock.json`, `04-legendas/ns001_*`,
  `02-reels-shorts/ns-001-.../editorial-v2/` **[medido]**
- 30 worktrees registradas sob `.workspace/worktrees/` **[medido]** — a da R4.2 está em
  `1b2cdbe` (`feat/r42-presets-comerciais`).
- Nada foi commitado, enviado, mesclado ou aberto como PR nesta missão **[medido: HEAD e
  `git status --porcelain -uno` invariantes antes/depois da suíte CTX-20]**.

## 5. Continuidade

- trava: o root vivo da trava do driver é **`.workspace/tmp/qoder02/`**, não
  `.workspace/tmp/r42/` **[medido 21:42Z]**. Em `r42/` só existe o órfão preservado
  `RUN.lock.orphan-2026-12-07T1111Z.txt` (evidência, não trava viva). Em `qoder02/` havia apenas
  `RUN.lock.guard` (1 byte, 17:18Z) até o tick das 21:42Z, que **adquiriu a trava**:
  `sessionId aa931d3f…`, `taskId "Q03 — N.4 fluxo operacional pelo Studio"`, `attemptId 1`,
  `startedUtc 2026-12-07T21:42:48.450Z`, `host ESCRITORIO | <RAIZ>` — 7 campos, contrato
  respeitado **[medido: conteúdo do arquivo]**. Em 21:42:35.233Z o mesmo session moveu N.4 de
  `ready → running` no backlog **[medido: diff `BACKLOG.json` × `.prev`]**.
- breaker: CLOSED, `opens: 0`, um bloqueio fechado (Q04) **[medido]**.
- backlog: 43 itens — 19 `pending`, 6 `completed`, 6 `partial`, 6 `needs_human`, 4 `validated`,
  1 `awaiting_validation`, 1 `blocked`; faixas 32 `backlog-tecnico` + 11 `r42-fila` **[medido]**.
- findings QODER-04: 14 (11 `aberto`, 1 `resolvido-a-montante`, 1 `aceito-como-decisao`,
  1 `refutado`) **[medido]**; QODER-05 acrescenta 14 novos sem duplicar (ver 12-RELATORIO).

## 6. Próxima tarefa elegível da QODER-03

**`NO_ELIGIBLE_WORK` [medido 22:16:06Z: campo `nextEligible` da 7ª linha de `RUN-HISTORY.jsonl`]**.
Depois de N.4 ter ido a `awaiting_validation` (22:15:06Z), restam na fila `r42-fila` apenas
R/S/T - todos dependentes de Q, que está retida - e os 15 `pending` de `lane=backlog-tecnico` têm
`authorization=proposed`, que a automação não promove **[política no próprio topo de
`BACKLOG.json`]**. Antes deste tick a elegível era `Q03 — N.4 fluxo operacional pelo Studio`
**[histórico da própria seção, 21:35Z]**. Consequência operacional: **o próximo disparo
(23:40:03Z) só produzirá `NEEDS_HUMAN`/`BLOCKED` até que o titular valide N.4/N.5 ou autorize
promover itens de `backlog-tecnico`** - a fila autônoma secou por decisão pendente, não por falha de
mecanismo.

**Predição testada e corrigida no rótulo [medido 23:45:36Z, §1.2]**: o disparo das 23:40:03Z abriu a
trava **sem tarefa** (`taskId: none`) e fechou o contrato com `result: NO_ELIGIBLE_WORK`, não com
`NEEDS_HUMAN`/`BLOCKED` como antecipei aqui. O fundo está certo — **nenhum trabalho elegível foi
executado e nada no backlog mudou** — mas o vocabulário do driver para "fila sem trabalho" é
`NO_ELIGIBLE_WORK`, valor que o próprio `qf.py:1051` imprime. Erro de rótulo meu, não do mecanismo, e
ele teria feito um auditor descartar um run legítimo por não reconhecê-lo.

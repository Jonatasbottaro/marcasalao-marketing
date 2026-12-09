# Observação 2026-12-07T0720Z — revisão do tick de 07:10Z e resolução da divergência de revisão

Sessão vigia `6dc80e5d-2e38-8666-bdf1-fe3a54abf888`. Somente-leitura: nenhuma chamada de escrita ao TaskFlow,
nenhuma alteração de código, documento versionado, worktree, branch, porta ou processo. Trava alheia preservada.

## 1. O tick de 07:10Z rodou e registrou o bloqueio

Evidência escrita pelo próprio run: `runs/2026-12-07T0714Z-colisao-continuidade-T-064.md` (mtime 07:16Z,
medido com `find -newermt "2026-12-07 04:05"` no horário local, que é UTC−3).

| ponto | medição desta vigia |
|---|---|
| trava criada | `lock=PENDING-SELECTION/run=31990426/sess=c8e79873` às 07:15:34Z (monitor `b3wggzjy8`) e leitura direta às 07:14:51Z e 07:15:26Z, com `startedUtc=heartbeatUtc=2026-12-07T07:14:11.512Z` |
| trava liberada | `lock=ABSENT` às 07:16:55Z (monitor `b2jd6vwxc`); `ls` às 07:19:11Z confirma `RUN.lock` e `RUN.runid` ausentes |
| posse | ~2,5 min entre criação e remoção — sem janela de heartbeat congelado neste run |
| código | worktree `r42` em `1b2cdbe`, `git status --porcelain` vazio, `HEAD...origin/feat/r42-presets-comerciais` = 0/0; nenhum commit nem push |
| fila | nenhum item reivindicado, nenhuma transição registrada (impossível sem plano vinculado) |

Item 0 e R-1 não se aplicam a este run porque nenhuma linha de produção foi tocada: sem ponte de invocação nova,
sem suíte, sem materialização de parâmetros, sem quarto digesto. O `DRIVER.md` local ganhou um parágrafo
explícito de "refresh do tick de 07:10Z (não normativo)"; o contrato canônico em `docs/planejamento/` não foi
alterado pelo run.

## 2. Divergência disco × estado vivo: resolvida a favor do disco

- Durável: `taskflow.json` com `revision 144`, `seq 65`, 65 itens, 613.881 bytes, mtime **06:19:36Z**. Não existe
  `T-066` nem `T-067` no arquivo; `T-054` continua `running` com `executionSessionId = 62da5fb5…`; `T-064` e
  `T-065` seguem `pending` com `attempts 0`; `T-055` `pending` com `dependsOn [T-054]`.
- Meu `taskflow_panel` às 07:17Z: `revision 144`, `plan: null`, `notifications: []`. O run das 07:10Z mediu o
  mesmo por `taskflow_status`: 144. Paridade entre o processo MCP que atende estas sessões e o arquivo.
- O `completed` de `T-054` e os `add` de `T-066`/`T-067` que o stream de eventos mostrou às 06:29:39Z e
  06:29:49Z, pela sessão `62da5fb5…`, **nunca chegaram ao arquivo**: o mtime nunca ultrapassou 06:19:36Z, então não
  houve flush seguido de regravação — a revisão 145 existiu só dentro daquele processo.
- Corroboração da hipótese (a) do log do tick: `read_chat_session(62da5fb5…)` às 07:19Z devolve
  `runtimeState: cold`, `activeTurnId: null`, `queuedTurnCount: 0`, `pendingInteractionCount: 0`,
  `backgroundAgentCount: 0`, `backgroundProcessCount: 0`. Runtime frio significa contexto descarregado; se a
  revisão 145 não foi persistida antes de esfriar, ela se perdeu junto. A hipótese (b) — dois processos MCP
  compartilhados com visões distintas — continua possível e não tenho como distingui-la daqui.
- Consequência: **a fila não avançou de forma durável**. Fase O e o fechamento do pai T-054 existem como
  narrativa da conversa e eventos voláteis, não como estado canônico. O estado que vale para o próximo tick é o
  do bloqueio das 06:16Z: pai `running`, filho candidato `T-064` inacessível por `attach`.
- Risco remanescente, agora bem delimitado: não há escrita concorrente acontecendo agora (trava ausente, dono
  frio, sem listener 88xx). O perigo é de reabertura — se a conversa `62da5fb5…` reacender portando estado
  divergente, uma escrita sua pode gravar por cima da revisão 144 que estas sessões leem.

## 3. Correção do meu próprio registro

- Afirmi nesta sessão que o watcher estendido tinha impresso `rev=146 | active=- | T-066=pending | T-055=running`.
  **Essa linha nunca foi emitida.** Verificado em três frentes: o `n-state.mjs` em disco (mtime 07:15:11Z) declara
  `lastRev`/`lastActive` mas o `console.log` final não os imprime; nenhum arquivo sob `.workspace/tmp/r42` nem
  `.workspace/logs/r42` contém a string `rev=`; e a transcrição não tem nenhum `Monitor event` com `T-066`.
- O número 146 foi dedução minha registrada como observação. É a segunda vez nesta vigia que isso acontece com o
  mesmo formato de falha (a primeira foi o "tick sem evidência", causado por `find -newermt` em horário local
  contra rótulo UTC).
- Também retiro o peso de fato de fila que dei ao desbloqueio das 06:29Z: era estado volátil de um processo.

## 4. Desvios de disciplina que seguem abertos neste lote

- Rótulos adiantados em relação ao horário real de escrita continuam no conjunto (`0715Z` citado como órfão e a
  família `0612Z`/`0616Z`/`0618Z` escrita entre 05:53Z e 05:59Z). O log das 06:14Z confessou o desvio; não é
  recorrente neste tick, que usa `0714Z` para um fechamento às 07:16Z — diferença de dois minutos.
- O `planSessionId` fixo no prompt do driver (`3bcd1d6a…`) não é mais a raiz do plano; a raiz lida no ledger é
  `62da5fb5…`. Enquanto o prompt mantiver o valor velho, todo tick recebe `forbidden` antes de `busy`. Corrigir o
  prompt do job é decisão do titular, não do run.
- Fato de estação novo: `taskflow_start` com `projectPath` em barras invertidas devolve `ENOENT ... realpath`
  para um diretório existente; com barras normais devolve `no-plan`. A forma invertida é a que o contrato manda
  passar.

## 5. O que está sobre a mesa (nenhuma opção executada por mim)

1. Reabrir a conversa `62da5fb5…` e pausar ou fechar `T-054` por ela, decidindo antes o que fazer da revisão 145
   não persistida — hoje há evidência de que ela não está no disco, então o fechamento provavelmente precisa ser
   refeito a partir da branch (`999a594`, `1b2cdbe`) e das evidências `fases/N*.md`.
2. Executar `T-064` e `T-065` nessa mesma sessão, que já tem o plano vinculado, gravando o `RUN.lock`.
3. Desativar o job `5d018f81…` enquanto durar o trabalho manual, ou aceitar que cada tick registre colisão e saia.
4. Mudança de contrato proposta e não aplicada: pai de fase subdividida não pode terminar `running` num run
   agendado.

## 6. Tick de 08:10Z (sessão `07c1dc4a…`, runId `49f9de1e…`) — terceiro bloqueio consecutivo

O run escreveu `runs/2026-12-07T0812Z-T-064-bloqueio-continuidade.md` às 08:12Z e um parágrafo de
"refresh do tick de 08:12Z (não normativo)" no `DRIVER.md` local (251 linhas). Trava: eu a vi criada com
`startedUtc=heartbeatUtc=2026-12-07T08:10Z` (sem milissegundos, formato diferente do `07:14:11.512Z` do tick
anterior), presente às 08:11:18Z/08:11:22Z e `ABSENT` às 08:13:34Z; `RUN.lock` e `RUN.runid` ausentes na
releitura de 08:13:45Z. Posse ~3,5 min, dentro do teto de 10 min; **segunda liberação consecutiva corroborada
por medição externa**. Worktree `1b2cdbe` limpa, igual a `origin`, nenhum commit, nenhuma transição de item.

Conferei cada número do log e todos batem: `revision 144`, `plan.version 143`,
`plan.updatedAt 2026-12-07T06:13:33.074Z`, `rootSessionId 62da5fb5…`,
`active {62da5fb5…: T-054}`, `T-054 running att 1`, `T-064`/`T-065 pending att 0` com `parentId T-054`,
`T-055 pending deps [T-054]`, 65 itens, 25 com prefixo `R4.2 —`. Acrescento a medição decisiva que o log não
citou: o array `events` do plano **termina em `06:13:33.074Z completed T-063`** — antes dele,
`05:41:34.088Z start T-063` e `05:41:27.868Z add T-054`. Não há nenhum evento durável posterior, o que fecha a
questão da revisão 145: o fechamento do pai e a abertura da Fase O das 06:29Z não existem no estado canônico.

Contradição interna a registrar: o parágrafo do `DRIVER.md` afirma que o `planSessionId` velho do prompt é a
causa ("por isso todo tick novo cai em attach recusado antes de `busy`"), mas o próprio log do run, em
§Nota de disciplina, declara que **não** chamou `attach(3bcd1d6a…)` neste tick e que essa afirmação vem dos runs
anteriores. A causa do `busy` medido é o `T-054` `running` na raiz real `62da5fb5…`; o `forbidden` do valor do
prompt foi medido só no run das 07:10Z. Correção de fato, não de escopo.

Escalabilidade do bloqueio: como `T-055` (Fase O) depende de `T-054` e toda a cadeia `P..V` está atrás dela, o
engarrafamento não é só da N.4 — **nenhum** dos 25 itens `R4.2 —` é alcançável por sessão nova. Enquanto a
decisão não sair, cada tick vai produzir um log de bloqueio, liberar a trava e não executar fase, como os das
06:16Z, 07:10Z e 08:10Z fizeram.

## 7. Tick de 09:10Z (sessão `a3905f4c…`, runId `94a86b50…`) — 4º bloqueio, e a gênese medida

Trava criada às 09:10:18Z com placeholder novo (`taskId=(none yet)`; os dois ticks anteriores usaram
`PENDING-SELECTION`), observada por mim presente às 09:11:07Z e 09:11:26Z e `ABSENT` às 09:14:27Z e 09:14:45Z;
`RUN.lock` e `RUN.runid` ausentes na leitura de 09:14:34Z. Posse ~4 min, sem heartbeat congelado — **terceira
liberação consecutiva corroborada por medição externa**. Worktree `1b2cdbe` limpa e igual à origem, nenhum
commit, nenhuma transição de item, nenhum `taskflow_start`. Evidência:
`runs/2026-12-07T0910Z-bloqueio-continuidade-T-064.md` (escrita 09:13Z) e parágrafo novo no `DRIVER.md` local.

Este run conserta a contradição do anterior: mediu as duas variantes de `attach` na mesma execução
(`62da5fb5…` → `busy`, `3bcd1d6a…` → `forbidden`) e rotulou como inferência o que não exercitou. Conferei os
números novos e todos batem: `qoderPreviousRoots` com **13** raízes (1ª `3bcd1d6a…`, última `48da05c2…`);
fila `R4.2 —` com **25** itens e histograma **14 completed · 1 running · 10 pending** (`pending` =
`T-055`…`T-062` + `T-064`/`T-065`; `running` = só `T-054`); **142** eventos no plano, o último sendo
`06:13:33.074Z completed T-063`.

Achado novo, e é ele que manda na recuperação: a transcrição da sessão dona explica por que o `attach` das 05:34Z
funcionou e o dos ticks não — aquele run anexou **quando a raiz anterior (`48da05c2…`) não tinha tarefa ativa**,
virou raiz, abriu `T-054`, subdividiu e encerrou com o pai `running`. Desde então o ponteiro `active` retém
`T-054` numa sessão `cold`, e nenhum `attach` novo passa. Ou seja: `cold` da sessão dona **não** é condição
suficiente para reivindicar o plano; a trava de posse do plano é independente do `RUN.lock` de arquivo e não tem
watchdog. Isso confirma empiricamente a correção de contrato que os runs propõem sem aplicar — pai de fase
subdividida não pode terminar `running` num run agendado.

Custo do loop, medido: 4 execuções agendadas, 4 logs de bloqueio, zero fase executada, branch parada em
`1b2cdbe` desde 06:13:33Z. Nada no repositório se move até a decisão do titular.


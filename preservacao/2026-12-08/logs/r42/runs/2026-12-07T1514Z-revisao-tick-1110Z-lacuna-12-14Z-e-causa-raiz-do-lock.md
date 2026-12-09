# Observação 2026-12-07T1514Z — tick de 11:10Z em conformidade, lacuna 12:10Z–14:10Z e a causa-raiz da regressão de `>`

Sessão vigia `6dc80e5d-2e38-8666-bdf1-fe3a54abf888`. Somente-leitura: nenhuma chamada de escrita ao TaskFlow,
nenhuma alteração de código ou documento versionado, nenhuma worktree/porta/processo tocado, **nenhuma mudança em
automação** — o job `5d018f81…` foi só lido pela ferramenta de listagem. Trava alheia preservada.

## 1. Tick de 11:10Z (sessão `786555bd…`, runId `73d99f27…`) — trava correta desde a criação

Medido às 11:13:30Z em `.workspace/tmp/r42/RUN.lock` (268 bytes, mtime local 08:11:34.998 =
`startedUtc=2026-12-07T11:11:34Z`; os três contadores `grep -c` de `^runId=`, `^heartbeatUtc=`, `^host=` = 1):

```
sessionId=786555bd-…  runId=73d99f27-…  taskId=(none yet)  attemptId=(none yet)
startedUtc=2026-12-07T11:11:34Z  heartbeatUtc=2026-12-07T11:11:34Z
host=ESCRITORIO | C:/Users/Usuario/Documents/GitHub/marcasalao-marketing
```

Os sete campos normativos presentes **na primeira gravação**, e o `mtime` coincide com `startedUtc`: nenhum
reescrita posterior deixou rastro de timestamp. Sem sidecar `RUN.runid` — o que não é violação: o sidecar era
auxiliar de runs anteriores, declarado como tal no log do tick 07:10Z, e não consta do contrato.

O log do próprio run (`runs/2026-12-07T1110Z-bloqueio-continuidade-6o-tick.md`, escrito 11:14Z) afirma criação
"por via atômica `fs.writeFileSync(..., {flag:"wx"})` com os sete campos normativos" e liberação condicionada ao
`runId` **lido** (`73d99f27…`). A liberação em si ainda não tinha corroboração externa na minha amostra de
11:13:30Z (trava presente). É o **6º bloqueio consecutivo** de continuidade (06:16Z, 07:10Z, 08:12Z, 09:10Z,
10:10Z, 11:10Z).

Este run também registrou um fato novo de ambiente: havia **outro processo concorrente** observando a mesma trava,
que capturou `runId`/`sessionId` corretamente e não a alterou — coerente com os meus dois watchers; não interfiro
neles nem em processo alheio.

**Correção (15:16Z): a trava deste run nunca foi liberada.** A frase do log dele ("liberada ao fim deste run,
condicionada à releitura do `runId`") descreveu intenção, não operação. Ver §6 — a posse durou ~3 h 59 min e o
heartbeat ficou congelado no valor de criação.

## 2. Lacuna 12:10Z → 14:10Z: ticks falharam sem produzir artefato

Medido na ferramenta `qoder_cron` (ação `list`, somente-leitura) às 15:12Z, job `5d018f81…`:

| campo | valor | convertido |
|---|---|---|
| `enabled` | `true` | — |
| `lastRunAt` | 1796652600015 | **2026-12-07T14:10:00.015Z** |
| `lastDurationMs` | 920724 | 15,3 min (término ~14:25:18Z) |
| `lastRunStatus` | **`failed`** | — |
| `lastError` | `{"type":"execution-failure","reason":"temporary"}` | — |
| `consecutiveFailures` | **4** | — |
| `runningAt` | 1796656200018 | 2026-12-07T15:10:00.018Z (tick em curso) |
| `nextRunAt` | 1796659800000 | 2026-12-07T16:10:00Z |

Nenhum arquivo sob `logs/r42` ou `tmp/r42` com mtime entre 12:15Z e 15:06Z (`find -newermt` na janela, vazio), e o
meu watcher não emitiu evento algum nesse intervalo. **Inferência rotulada**: os ticks de 12:10Z e 13:10Z também
não gravaram trava nem nota. A ausência do arquivo não prova que nenhuma trava foi criada e removida dentro da
janela — mas combinando o `find` vazio, o silêncio do comparador de assinatura e o `failed` com duração de 15,3
min do tick de 14:10Z, o retrato mais econômico é: execução iniciada, falha transitória no harness, zero escrita.

Consequência operacional: o custo do loop mudou de natureza. Até 11:10Z cada tick gerava uma nota de bloqueio; de
12:10Z a 14:10Z não gerou nem isso, e o contador de falhas consecutivas do agendador subiu a 4.

## 3. Causa-raiz da regressão de 10:10Z: o prompt do job contradiz o contrato da trava

Corrijo o que afirmei no turno anterior. Eu disse que a exigência de criar com `wx` precisava ser versionada, e
que enquanto não fosse o próximo tick poderia repetir o `>`. **A regra já está versionada**: commit
`1634bd6` ("docs(r42): reforca protocolo da RUN.lock e classes de evidencia"), `2026-12-06T14:28:54-03:00` =
**17:28:54Z de 06/12**, em `docs/planejamento/R42-DRIVER.md`, linhas 147–150:

> ### Aquisição atômica
> 1. Escrever com criação exclusiva — flag `wx` em Node (`fs.writeFileSync(p, corpo, {flag:"wx"})`),
>    `set -C` / `noclobber` em Bash, ou `open(..., "x")` em Python. **Nunca `>` simples**, nunca …

Ou seja, o desvio das 10:10Z foi descumprimento de regra existente, não lacuna de texto. A causa do descumprimento
aparece na instrução salva do próprio job `5d018f81…` ( Passo 0, item 2 ), lida agora:

> Trava anti-sobreposição: leia `.workspace/tmp/r42/RUN.lock`. Se existir com **modified time de menos de 90
> minutos** … Dono inativo … ou lock com mais de 90 minutos = **reivindique sobrescrevendo o arquivo com seu
> sessionId e taskId**, registrando a reivindicação no log. … Sem trava, **crie-a agora**.

e no Passo 2, item 6:

> Libere a trava: … remova `.workspace/tmp/r42/RUN.lock` **somente se o sessionId gravado nele for o seu**.

Quatro contradições diretas com o contrato, todas na direção de uma trava mais fraca:

| ponto | contrato (`R42-DRIVER.md`) | prompt do job (`5d018f81…`) |
|---|---|---|
| criação | criação exclusiva `wx`/`noclobber`, "nunca `>` simples" (l. 147–150) | "reivindique **sobrescrevendo**"; "Sem trava, crie-a agora" sem primitiva nem campos |
| identidade da posse | par (`sessionId`, **`runId`**); "`sessionId` sozinho não identifica a posse" (l. 144–145) | só `sessionId` e `taskId` |
| liberação | comparar o **`runId`** lido | comparar o **`sessionId`** |
| abandono | "Idade **nunca** é, sozinha, prova de abandono" (l. 128) + quatro corroborações (l. 250 ss.) | idade < 90 min como gatilho, dono "inativo" basta |

O casamento é exato demais para coincidência: a trava de 10:10:34Z tinha justamente `sessionId`, `taskId`,
`claimed_at` e `note` — o vocabulário do prompt ("sobrescrevendo com seu sessionId e taskId", `modified time` →
`claimed_at`), não o do contrato. O run seguiu o texto que tinha à mão, que é a instrução do agendador. A cópia
local `.workspace/logs/r42/DRIVER.md` — que o próprio prompt manda ler antes de qualquer ação — contém a seção
normativa (linhas 219–220 com o `wx`), o que confirma que o conflito é de **precedência praticada**, não de
disponibilidade do texto.

Fato de estação que agrava: `docs/planejamento/R42-DRIVER.md` **não existe no checkout principal** (main em
`7f1c7ff`, `behind 252`; `git ls-files --error-unmatch` → "did not match any file(s)"). O caminho canônico só é
resolvido na worktree `feat/r42-presets-comerciais`. Um run que parta do cwd padrão do job
(`C:\Users\Usuario\Documents\GitHub\marcasalao-marketing`) não encontra o contrato pelo caminho do prompt e fica
só com a redação fraca da própria instrução.

## 4. Por que isso importa para a segurança, e o que não fiz

A regra de posse não é burocracia: é o único mecanismo que impede dois runs agendados de escreverem a mesma
worktree no mesmo horário, e a regra do `runId` é o que torna a liberação condicional auditável. Com o prompt como
está, a conformidade depende de o run abrir a cópia local do contrato — os ticks de 06:16Z a 09:10Z e o de 11:10Z
acertaram, o de 10:10Z errou. Não é um protocolo, é um hábito.

Não alterei o job, o prompt, o contrato nem a fila (o próprio prompt veda a um run mexer em automações, e a mim
cabe a vigia somente-leitura). Deixo como decisão do titular, com o remédio mínimo já redigido:

1. Reescrever o Passo 0.2 e o Passo 2.6 do prompt do job `5d018f81…` nos termos do contrato: criar com
   `fs.writeFileSync(..., {flag:"wx"})` os sete campos com `runId` próprio **antes** de qualquer outra escrita;
   reivindicar órfão só com as quatro corroborações do §Reivindicação segura; liberar comparando o `runId` lido.
2. Corrigir o `planSessionId` do prompt (`3bcd1d6a…` → raiz real `62da5fb5…`) e passar a citar a worktree no
   caminho do contrato, ou levar `R42-DRIVER.md` para a main para que o caminho canônico exista no cwd do job.
3. As rotas de destravamento da fila seguem as mesmas das notas anteriores (reabrir `62da5fb5…` e fechar/pausar
   `T-054` por ela; ou rodar `T-064`/`T-065` ali sob trava válida; ou suspender o cron enquanto durar o bloqueio),
   agora com um dado novo: o agendador já acumula 4 falhas consecutivas, então o loop não está nem mais produzindo
   evidência.

## 5. Estado medido às 15:12Z

Ledger `taskflow.json` (mtime 06:19:36Z, sem avanço): `revision 144`, `plan.version 143`,
`plan.updatedAt 2026-12-07T06:13:33.074Z`, `rootSessionId 62da5fb5…`,
`active {"62da5fb5…":"T-054"}`, **142 eventos**, último `06:13:33.074Z completed T-063`. Fila `R4.2 —`: 25 itens
= 14 `completed` / 1 `running` / 10 `pending`; `T-054` `running` att 1 (dono `62da5fb5…`); `T-064`/`T-065`
`pending` att 0; `T-066`/`T-067` **ausentes do arquivo**. Worktree `r42`: HEAD `1b2cdbe`, `git status --porcelain`
vazio, nenhum commit após 06:13:34Z. Trava do tick 15:10Z (sessão `f5b10429…`, runId `16a37166…`) presente às
15:12:17Z com os sete campos e `mtime == startedUtc` (15:11:47Z) — mesma conformidade do tick de 11:10Z.

## 6. Tick de 15:10Z (sessão `f5b10429…`, runId `16a37166…`) — 7º bloqueio e a trava órfã bem tratada

Evidência do próprio run: `runs/2026-12-07T1510Z-nada-a-fazer-bloqueio-7o-tick.md` (9.136 bytes, 15:15Z).

### A posse do tick de 11:10Z nunca foi liberada — e eu preciso corrigir o que escrevi acima

Medições independentes desta vigia:

- `RUN.lock` com o conteúdo do run `73d99f27…` (runId do tick 11:10Z) presente às **11:13:30Z**; os meus dois
  watchers não emitiram **nenhum** evento de mudança de dono entre 11:11:48Z e 15:11:54Z, quando a assinatura passou
  a mostrar `f5b10429…`. Ou seja, nenhum portador assumiu a trava nesse intervalo (observação limitada ao
  intervalo de varredura do comparador).
- Às 15:15:53Z, `tmp/r42/` não tem mais `RUN.lock` e tem um resíduo novo:
  `RUN.lock.orphan-2026-12-07T1111Z.txt`, 268 bytes, mtime **15:11:47Z**, conteúdo byte a byte igual à trava do
  tick 11:10Z (`startedUtc=heartbeatUtc=2026-12-07T11:11:34Z`). O mtime do resíduo é o momento da cópia, não o da
  criação original — por isso ele prova que o arquivo ainda estava no disco às 15:11:47Z.

Portanto a trava do 6º tick ficou ~**3 h 59 min** no disco com `heartbeatUtc` congelado no instante de criação, e a
frase do log dele ("liberada ao fim deste run") era intenção, não operação. O run das 15:10Z chegou à mesma
conclusão por outro caminho: a última ferramenta daquela conversa é um `Bash` com `status: "failed"`, casando com o
`{"type":"execution-failure","reason":"temporary"}` e `consecutiveFailures: 4` do agendador. **É a primeira vez na
série que um run reivindicou e não liberou** — as quatro liberações anteriores (07:10Z, 08:12Z, 09:10Z, 10:10Z) eu
corroborei por leitura externa; a de 11:10Z agora está **desmentida** por leitura externa. Corolário correto, que
retiro da sugestão que dei no turno anterior: não basta "liberar condicionado ao `runId`" — a verificação precisa
ser a primeira do passo final e o log só pode alegar liberação depois de `fs.existsSync` devolver falso. A trava
como estado do disco é a autoridade; o handoff do run, não.

### Como o tick de 15:10Z fez a reivindicação (alinhada ao contrato, não ao prompt)

Reuniu as quatro corroborações do §Reivindicação segura antes de tocar na trava: heartbeat parado 3 h 59 min ≫ 3
intervalos; nenhum item `R4.2 —` `running` daquele `sessionId` (único `running` = `T-054`, dono `62da5fb5…`; a
string `786555bd` não aparece no ledger); `read_chat_session(786555bd…)` → `cold`, `activeTurnId: null`, contagens
de fila/interação/agente/processo todas 0, turno `failed`; `host`/`<RAIZ>` idênticos aos desta máquina. Preservou
a doação anterior por cópia exclusiva (`wx`) antes de substituir, e criou a própria trava com `wx` + `renameSync`,
sem `>` e sem janela de ausência, com releitura `VERIFY_RUNID_MATCHES=yes`.

Liberação deste tick: **corroborada por mim externamente** — assinatura `lock=ABSENT` às 15:15:41Z, `ls` às
15:15:53Z confirma o arquivo ausente; posse ~3 min 54 s, dentro do teto de 10 min. Quinta liberação verificada por
leitura externa, e a primeira precedida de reivindicação de órfão documentada.

Fila inalterada (revisão 144, `T-054 running`, `T-064`/`T-065 pending`, `T-066`/`T-067` ausentes), branch parada em
`1b2cdbe`. O `RUN.lock.orphan-2026-12-07T1111Z.txt` fica como evidência em `.workspace/` (não versionada) e deve
entrar na limpeza final apenas depois de decidido o bloqueio.

# DRIVER R4.2 — automação local de seleção de trabalho

Contrato da automação Qoder "R4.2 — driver de presets comerciais" (execução local, intervalo fixo, uma fase por execução). Este arquivo é estado de execução em `.workspace/`; ao fechar a Fase A o run deve promover a versão canônica para `docs/planejamento/` na branch da missão.

## Identidade (não reinventar em cada run)

| Campo | Valor |
| --- | --- |
| `projectPath` | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| `planSessionId` (dono do plano TaskFlow) | `3bcd1d6a-5b2b-4295-8d13-96604025ee63` |
| Prefixo dos itens da fila | `R4.2 —` |
| Missão (fonte integral) | `.workspace/tmp/r42/missao-r42-original.txt` (SHA-256 `0568c963e80d54547cf920bafce1f04a28ac9978575697bda990e342ee4c5376`, 2268 linhas) |
| Relatório final | `.workspace/logs/r42/RELATORIO-R42-PRESETS-COMERCIAIS.md` |
| Entregas físicas | `.workspace/entregas/r42/` |

**Portabilidade (regra de 12/11/2026 do `AGENTS.md`).** O `projectPath` acima é o valor observado em uma estação, não uma exigência. Em cada execução, `<RAIZ>` é o resultado de `git rev-parse --show-toplevel` no checkout principal daquela estação, e todos os caminhos `.workspace/...` são relativos a ela. Se um documento ou esta automação indicar uma raiz que não existe na máquina atual, ou proibir o diretório onde o checkout realmente está, interromper e pedir decisão ao titular; não realocar o repositório.

## Versão canônica

A partir da Fase A, a versão canônica deste contrato e da missão integral vive em `docs/planejamento/R42-DRIVER.md` e `docs/planejamento/R42-MISSAO-presets-comerciais.md` na branch `feat/r42-presets-comerciais`. A cópia em `.workspace/logs/r42/DRIVER.md` é o estado de execução local e não é versionada; ao alterar o contrato, atualizar as duas.

## Álgoritmo de seleção (obrigatório, nesta ordem)

1. `taskflow_attach` com `planSessionId` acima e `projectPath` acima. Nunca criar plano novo se o plano já existir; `taskflow_plan` é proibido neste driver.
2. `taskflow_status` e filtrar itens cujo título comece por `R4.2 —`.
3. Candidato = item `pending` cujas `dependsOn` estejam todas `completed`. Escolher o de menor `seq`. Empate: menor `seq`.
4. Se não existir candidato: registrar "nada a fazer" no log do run, **não inventar trabalho**, não abrir nova fase, não reabrir item concluído. Terminar o run.
5. Se o item escolhido já tiver `attempt` em `running` de outra sessão: não reivindicar; registrar colisão e terminar.
6. Verificar idempotência antes de executar: se os artefatos exigidos pela fase já existirem e forem válidos, fechar o item com a evidência existente em vez de refazer o trabalho.
7. `taskflow_start` (ou `taskflow_claim` quando a fase for delegada) → executar → `taskflow_progress` → `taskflow_complete` com resultado real (`completed`/`blocked`/`failed`), evidências e caminhos. Bloqueio nunca é reportado como conclusão.

## Re-semeadura da fila em outra estação

O ledger do TaskFlow é estado de estação, não arquivo do projeto: vive em `<HOME>/.qoder/plugins/data/qoder-taskflow-qoder-marketplace/projects/<hash-do-projeto>/taskflow.json`, e o hash deriva do caminho local do checkout. Como `<RAIZ>` muda de máquina para máquina, a fila criada em uma estação não existe em outra. Isso não viola a regra de armazenamento do `AGENTS.md`: nenhum artefato do projeto é gravado ali — é o estado interno do plugin, já declarado como exceção de transporte no handoff.

**Sintoma na estação nova:** `taskflow_attach` não resolve o plano `e059b26c-9bc4-4c9c-a603-4fd2a91e2d0c`, ou `taskflow_status` não lista nenhum item com prefixo `R4.2 —`.

**O que um run agendado faz nesse caso:** registra o bloqueio no log com referência a esta seção e encerra. Re-semeadura **não é automática**, porque exige criar plano — o único caso em que `taskflow_plan` é permitido neste driver — e portanto precisa de uma sessão autorizada pelo titular.

**Procedimento (uma vez por estação):**

1. Resolver `<RAIZ>` pelo checkout principal e abrir a branch `feat/r42-presets-comerciais` em worktree própria `.workspace/worktrees/r42`; a missão integral está versionada em `docs/planejamento/R42-MISSAO-presets-comerciais.md` e é a fonte das `instructions`.
2. `taskflow_plan` criando um único plano para a missão, com o prefixo `R4.2 —` nos títulos.
3. `taskflow_add` com `parentId: null`, um item por linha da tabela abaixo, na ordem. O ledger da estação atribui IDs sequenciais próprios; **o vínculo é por letra de fase**, então traduza cada `dependsOn` pelo ID que aquela fase recebeu ali.
4. Campos por item: `status: pending`, `mode: inline`, `instructions` citando a § da missão, `criteria` medível e `complexity` conforme a tabela. `independent: true` apenas nas fases D e R.
5. Recuperar estado, não copiá-lo: uma fase só pode ser fechada como `completed` na estação nova com evidência real na branch (commits, arquivos versionados, sidecars, testes, log de fase). Sem evidência, permanece `pending` — inclusive a Fase A, que precisa ao menos confirmar raiz, branch e worktree daquela máquina.
6. Registrar nesta seção o `planSessionId` e o ID do plano criados na estação, e atualizar a cópia local `<RAIZ>/.workspace/logs/r42/DRIVER.md`.

| ID (estação de origem) | Fase | Título | Depende de | Complexidade | § missão |
| --- | --- | --- | --- | --- | --- |
| T-041 | A | R4.2 — Fase A: preflight e isolamento | — | medium | §5 |
| T-042 | B | R4.2 — Fase B: recuperação do contexto técnico | A | medium | §6 |
| T-043 | C | R4.2 — Fase C: auditoria da arquitetura atual | B | high | §7 |
| T-044 | D | R4.2 — Fase D: inventário e uso de skills existentes | C | low | §8 |
| T-045 | E | R4.2 — Fase E: desenho da arquitetura de presets | C, D | high | §9 |
| T-046 | F | R4.2 — Fase F: contrato e schema do preset | E | high | §10 |
| T-047 | G | R4.2 — Fase G: implementação do primeiro preset | F | high | §11 |
| T-048 | H | R4.2 — Fase H: parametrização segura | G | high | §12 |
| T-049 | I | R4.2 — Fase I: hashes, allowlist e integridade | F, H | high | §13 |
| T-050 | J | R4.2 — Fase J: catálogo de presets | I | medium | §14, §14.1 |
| T-051 | K | R4.2 — Fase K: integração com o Video Studio | J | high | §15 |
| T-052 | L | R4.2 — Fase L: persistência e reabertura | K | high | §16, §16.4 |
| T-053 | M | R4.2 — Fase M: consistência entre fila e exportação | L | medium | §17 |
| T-054 | N | R4.2 — Fase N: homologação da reutilização | M | high | §18 |
| T-055 | O | R4.2 — Fase O: testes automatizados | N | high | §19 |
| T-056 | P | R4.2 — Fase P: renderizações reais | O | high | §20 |
| T-057 | Q | R4.2 — Fase Q: QA visual e criativo | P | medium | §21 |
| T-058 | R | R4.2 — Fase R: experiência do operador | Q | medium | §22 |
| T-059 | S | R4.2 — Fase S: entregas físicas | R | medium | §23 |
| T-060 | T | R4.2 — Fase T: documentação | S | medium | §24 |
| T-061 | U | R4.2 — Fase U: Git, commits e PR Draft | T | medium | §25 |
| T-062 | V | R4.2 — Fase V: relatório final, aceite e parecer | U | medium | §26–§29 |

A fila é contrato, não memória: ao criar, subdividir ou fechar item fora dessa lista, atualizar a tabela no mesmo commit que documenta a mudança.

### Sub-itens da Fase N (T-054)

A §18 tem cinco verificações (N.1–N.5) e um único teto de render por execução não cabe em
uma delas. A fase foi decomposta em três itens filhos com `parentId` no T-054 da estação, e o
pai só fecha quando os três fecham:

| ID (estação de origem) | Etapa | Título | Depende de | Complexidade | § missão |
| --- | --- | --- | --- | --- | --- |
| T-063 | N.1–N.3 | R4.2 — Fase N.1-N.3: duas instâncias do mesmo preset | — (pai T-054) | high | §18 N.1–N.3 |
| T-064 | N.4 | R4.2 — Fase N.4: fluxo operacional pelo Studio | T-063 | medium | §18 N.4 |
| T-065 | N.5 | R4.2 — Fase N.5: testes negativos de campo | T-063 | medium | §18 N.5 |

A linha anterior desta tabela registrou apenas "T-054 · §18" enquanto os filhos já existiam no
ledger; a correção veio no commit da Fase N.1–N.3, e é essa a regra que a frase acima protege —
quem consultar a fila entre estações precisa ver a decomposição, não só o pai.

### Classes de evidência na re-semeadura

Nem tudo que existe na estação de origem existe na nova. Antes de fechar qualquer item, classificar:

| Classe | Onde vive | Viaja entre estações | Valor como prova |
| --- | --- | --- | --- |
| **Versionada** | árvore do Git (`docs/`, `platform/`, `tools/`, `04-legendas/`, etc.) | sim, por `git push`/`pull` | prova executável na nova estação |
| **Local de estação** | `<RAIZ>/.workspace/**` (logs, runs, fases, tmp, entregas, worktrees) | **não** — `.workspace/` é ignorada e não sincroniza | legível só na estação onde foi escrita |
| **Estado do harness** | `<HOME>/.qoder/**` (ledger do TaskFlow, cache MCP, sessões) | não | nada; reconstruir ou declarar bloqueio |

Regras decorrentes:

1. Documento de planejamento **não** é evidência de execução. A existência de
   `docs/planejamento/R42-MISSAO-*.md` ou de um contrato de driver não autoriza fechar fase alguma.
2. Um item pode ser fechado como `completed` na estação nova **somente** com evidência versionada
   verificável ali (commit alcançável na branch, arquivo rastreado, teste executado naquela
   estação) **mais** o revalidamento das condições específicas da fase naquela máquina
   (existência da worktree, ferramentas portáteis, mídia em `.workspace/entregas/`, estado de PR).
3. Evidência só local (`fases/<letra>.md`, `runs/*.md`, MP4 em `entregas/`) não comprova nada para
   outra estação. Se ela for necessária em outro computador, promover para o diretório versionado
   correto no mesmo commit da fase; senão, declarar explicitamente que é local.
4. Na dúvida entre "já feito" e "não comprovável aqui", o estado é `pending`. Nunca fechar por
   presunção a partir de um log local alheio.

## Autorizações registradas do titular

| Data | Autorização | Alcance |
| --- | --- | --- |
| 06/12/2026 | Push antecipado de `feat/r42-presets-comerciais` | persistência remota do planejamento e portabilidade do driver; **sem** PR, **sem** merge, force-push proibido |
| 06/12/2026 | Continuidade da fila | o driver pode executar as fases previstas na missão R4.2 original, na ordem e dependências da fila, **sem** nova autorização por fase, enquanto permanecer no escopo autorizado |

Limites que a continuidade não altera: uma fase por run, no máximo 1 render por run, PR Draft só
na Fase U, e as proibições permanentes abaixo continuam absolutas.

## Estado de execução — aviso de continuidade (07/12 06:20Z, não normativo)

Desde que o run da Fase N abriu o pai `T-054` e terminou com os filhos abertos, **nenhuma sessão nova
consegue `taskflow_attach` neste plano**: o attach devolve `busy` ("pause na sessão responsável original"),
e `start`/`pause` devolvem `no-plan` porque o vínculo é pré-requisito deles. A sessão dona da tentativa
órfã (`62da5fb5…`) não existe mais no catálogo de conversas da estação. Todo run agendado a partir de
07/12 06:16Z encerra em bloqueio até decisão do titular; evidência completa e opções de recuperação em
`runs/2026-12-07T0620Z-bloqueio-continuidade-T-064.md`. Este aviso é estado de execução local e **não**
altera nenhuma regra do contrato canônico em `docs/planejamento/R42-DRIVER.md`.

**Refresh do tick de 07/12 07:10Z (não normativo).** O bloqueio persiste, com três correções de fato:
(a) o `planSessionId` fixo deste arquivo (`3bcd1d6a…`) **não é mais a raiz do plano** — a raiz lida no ledger é
`62da5fb5…`, e o `attach` com o valor do prompt devolve `forbidden` antes mesmo do `busy`; (b) a frase "não existe
mais no catálogo" acima está errada — `read_chat_session(62da5fb5…)` resolve a conversa, agora `runtimeState: cold`,
sem turno ativo nem processo em background; (c) o fechamento do pai `T-054` feito às 06:29Z **não está no disco**:
revisão durable `144`, sem T-066/T-067, `T-054` ainda `running`. Medições, o artefato `ENOENT ... realpath` que o
`taskflow_start` devolve com `projectPath` em barras invertidas (a forma com barras normais devolve `no-plan`) e as
opções de recuperação em `runs/2026-12-07T0714Z-colisao-continuidade-T-064.md`.

**Refresh do tick de 07/12 08:12Z (não normativo).** Bloqueio confirmado vivo por uma sessão nova
(`07c1dc4a…`, runId `49f9de1e…`): ledger em revisão `144` / `plan.version 143` / `updatedAt 06:13:33Z`;
`plan.rootSessionId = 62da5fb5…` (o `planSessionId` fixo do prompt, `3bcd1d6a…`, **não é** a raiz — por isso todo
tick novo cai em attach recusado antes de `busy`); `plan.active = {62da5fb5…: T-054}`; `taskflow_attach(62da5fb5…)`
→ `busy`; `read_chat_session(62da5fb5…)` → `cold`, sem turno/background. Pai `T-054` segue `running`, os filhos
`T-064`/`T-065` seguem `pending` (inacessíveis sem attach), e a cadeia `O..V` está atrás de `T-054`. A "revisão 145"
(fecho do pai + T-066/T-067 das 06:29Z) continua fora do disco. worktree `r42` limpa em `1b2cdbe`, sem escrita
concorrente. Nenhum candidato alcançável; o run não reivindicou item e liberou a própria trava. Recuperação segue
exclusivamente decisão do titular (reabrir `62da5fb5…` e fechar `T-054` ali, ou rodar os filhos naquela sessão sob
`RUN.lock`; ou desativar o job `5d018f81…`; ou corrigir o prompt/contrato). Detalhe em
`runs/2026-12-07T0812Z-T-064-bloqueio-continuidade.md`. Este contrato canônico em `docs/planejamento/` segue
inalterado.

**Refresh do tick de 07/12 09:10Z (não normativo — 4º bloqueio consecutivo).** Confirmado por uma sessão nova
(`a3905f4c…`, runId `94a86b50…`), desta vez com **ambas** as variantes de `attach` coletadas ao vivo:
`taskflow_status` → revision 144 / `plan: null` (não attached); `attach(62da5fb5…)` (raiz real) → `busy`;
`attach(3bcd1d6a…)` (raiz do prompt) → `forbidden` ("请使用旧计划的根会话 ID" — `3bcd1d6a…` é a 1ª de 13
`qoderPreviousRoots`, já não é a raiz). `read_chat_session(62da5fb5…)` → `cold`, sem turno/background, mas retém
`plan.active = {62da5fb5…: T-054}`; a transcrição mostra que essa sessão anexou quando a raiz anterior estava ociosa,
abriu **T-054** e encerrou com ele ainda `running` — gênese do deadlock. Fila medida: 25 itens (14 completed / 1
running / 10 pending); candidatos teóricos T-064 (N.4) e T-065 (N.5), ambos filhos do pai running; T-055..T-062 atrás
de T-054. **Nenhum candidato alcançável.** Este run **não** chamou `start` (para não criar mais uma tentativa órfã) e
não reivindicou item; worktree `r42` limpa em `1b2cdbe`; trava `94a86b50…` liberada ao fim. Detalhe em
`runs/2026-12-07T0910Z-bloqueio-continuidade-T-064.md`. Recuperação segue exclusivamente decisão do titular (reabrir
`62da5fb5…` e fechar `T-054` ali, ou rodar os filhos sob `RUN.lock`; ou desativar o job `5d018f81…`; ou corrigir o
prompt/contrato). Este contrato canônico em `docs/planejamento/` segue inalterado.

**Refresh do tick de 07/12 10:10Z (não normativo — 5º bloqueio consecutivo).** Sessão nova `80fbf08c…`, runId
`09c37f79…`. Estado durável **idêntico** ao do tick 09:10Z: ledger em revisão `144`, `plan.version 143`,
`updatedAt 06:13:33.074Z`, `rootSessionId = 62da5fb5…`, `plan.active = {62da5fb5…: T-054}`, 142 eventos com último
`completed T-063`; `attach(62da5fb5…)` → `busy`, `attach(3bcd1d6a…)` → `forbidden`; `taskflow_status` da sessão nova
→ `plan: null`; `read_chat_session(62da5fb5…)` → `cold`, sem turno nem background. Nenhum `start`/`pause` foi chamado.

Duas informações novas: (a) o fecho narrado das 06:29Z não deixou rastro **em nenhum** registro — além do ledger em
144, a branch `feat/r42-presets-comerciais` não tem nenhum commit depois de 06:13:34Z (ponta `1b2cdbe`, worktree
limpa) e não há artefato de fase nova em `logs/r42/`; (b) `3bcd1d6a…`, o `planSessionId` obsoleto fixado no prompt do
cron, aparece agora no catálogo de chats como conversa `ready` com outro título ("Diagnóstico Chrome HyperFrames") —
o valor não é só antigo, aponta para uma conversa viva não relacionada.

Desvio de execução **deste** run, confessado: a trava foi criada às 10:10:34Z por redirecionamento `>` e com quatro
campos, omitindo `runId`/`attemptId`/`startedUtc`/`heartbeatUtc`/`host` — contra o §Formato e o §Aquisição atômica
acima. A sessão vigia `6dc80e5d…` capturou a regressão, somente-leitura, em
`runs/2026-12-07T1011Z-regressao-formato-RUN.lock-tick-1010Z.md`; este run regravou a trava nos sete campos normativos
por `wx` + `rename` às 10:13:11Z (`runId=09c37f79…`, releitura confirmada) e liberou ao fim comparando o `runId`
lido, não o caminho. Detalhe em `runs/2026-12-07T1010Z-bloqueio-continuidade-5o-tick.md`. Cinco ticks consecutivos
(06:16Z, 07:10Z, 08:12Z, 09:10Z, 10:10Z) encerram no mesmo bloqueio e nenhum item `R4.2 —` é alcançável por sessão
nova enquanto `plan.active` retiver `T-054`: a recuperação segue exclusivamente decisão do titular — reabrir a
conversa `62da5fb5…` ("Execução fase R4.2") e fechar/pausar `T-054` **por ela**, ou desativar o job `5d018f81…`, ou
corrigir o prompt/contrato. Este contrato canônico em `docs/planejamento/` segue inalterado.

**Refresh do tick de 07/12 11:10Z (não normativo — 6º bloqueio consecutivo).** Sessão nova `786555bd…`, runId
`73d99f27…`. Estado durável **idêntico** ao dos ticks 09:10Z e 10:10Z (mtime do ledger parado em 06:19:36Z):
revisão `144`, `plan.version 143`, `updatedAt 06:13:33.074Z`, `rootSessionId 62da5fb5…`,
`plan.active = {62da5fb5…: T-054}`, 142 eventos com último `completed T-063`, fila `R4.2 —` em
14 completed / 1 running / 10 pending, 14 sessões registradas no plano sem esta. MCP: `status` → `plan: null`;
`attach(62da5fb5…)` → `busy`; `attach(3bcd1d6a…)` → `forbidden`; `read_chat_session(62da5fb5…)` → `cold`, sem turno
nem background. Nenhum `start`/`pause`/`complete`/`add`/`plan` foi chamado. Trava criada por `wx` nos sete campos e
reivindicada só depois de constar **ausente**.

Duas medições novas: (a) a **forma exata** do `T-054` — `mode: "inline"`, `attempts: 1`,
`attempt = {02d716b3…, number 1}`, `executionSessionId = 62da5fb5…`, `history: []`, `report: ""`, start em
**05:36:15.451Z** — logo o ponteiro é a própria conversa cold, não uma tentativa delegada reaproveitável, e o
bloqueio completava **5 h 34 min** sem um único evento durável; (b) o catálogo real das 18 ferramentas
`taskflow_*` **não tem** primitiva de reaver tentativa órfã nem watchdog de `running` (mesma lacuna do defeito
I-22), e `taskflow_pause` exige o `sessionId` do dono — veto lido no schema, **inferência rotulada**, a chamada não
foi exercitada. Registrado também que o watcher somente-leitura da vigia `6dc80e5d…` segue vivo nesta estação e
amostrou este run a cada ~45 s (`n.prev` 11:11:49Z, `n.prev.new` 11:12:34Z), capturando o `runId` correto sem tocar
na trava: o `taskId=(none yet)` que ele imprime é o valor correto do campo quando nada é reivindicado, não regressão
de formato. Git sem deriva: branch, remoto e worktree em `1b2cdbe`, worktree limpa, nenhum commit após 06:13:34Z.
Detalhe em `runs/2026-12-07T1110Z-bloqueio-continuidade-6o-tick.md`. Seis ticks (06:16Z, 07:10Z, 08:12Z, 09:10Z,
10:10Z, 11:10Z) encerram no mesmo ponto e **nenhum** item `R4.2 —` é alcançável por sessão nova; a recuperação segue
exclusivamente decisão do titular — reabrir `62da5fb5…` e fechar/pausar `T-054` **por ela**, desativar o job
`5d018f81…`, ou corrigir o `planSessionId` obsoleto do prompt. Este contrato canônico em `docs/planejamento/` segue
inalterado.

**Refresh do tick de 07/12 15:10Z (não normativo — 7º bloqueio consecutivo e causa lida no código do plugin).**
Sessão nova `f5b10429…`, runId `16a37166…`. Ledger **idêntico** aos ticks 09:10Z/10:10Z/11:10Z: revisão `144`,
`plan.version 143`, `updatedAt 06:13:33.074Z`, raiz `62da5fb5…`, `plan.active = {62da5fb5…: T-054}`, 142 eventos,
fila em 14 completed / 1 running / 10 pending. MCP: `status` → `plan: null`; `attach(62da5fb5…)` → `busy`;
`attach(3bcd1d6a…)` → `forbidden`.

A trava das 11:11Z **não havia sido liberada** pelo dono (última ferramenta daquele run é um `Bash` com
`status: "failed"`, e o log dele alegava liberação). Reivindicada depois de reunidas as quatro corroborações do §
abaixo — heartbeat parado 3 h 59 min, nenhum item `running` sob `786555bd…`, sessão `cold` sem background, mesmo
host — e o conteúdo velho foi preservado em `.workspace/tmp/r42/RUN.lock.orphan-2026-12-07T1111Z.txt` antes da
substituição por `wx` + `rename`. **Corolário para todo run deste driver:** a liberação é a primeira verificação do
passo final e só pode ser alegada depois de `existsSync` devolver falso; a trava das 11:11Z é o contraexemplo.

O que muda a recuperação, lido em
`~/.qoder/plugins/cache/qoder-marketplace/qoder-taskflow/0.1.0/runtime/server.cjs` (bundle minificado, citado por
offset): (a) `taskflow_pause` **não** pede `attemptId` — o caminho oficial é `pause → start` (`SKILL.md:32`), então a
frase do 6º tick sobre "tentativa delegada a reencontrar" está refutada; (b) ainda assim `pause` é inacessível a uma
sessão nova, porque a guarda exige `sessionId ∈ {plan.rootSessionId, task.executionSessionId, Ke(task)}` e `T-054` é
raiz com as três apontando para `62da5fb5…` — além de `scope()` primeiro exigir que a sessão esteja em
`store.sessions` (14 chaves, esta ausente); (c) `attach` recusa se **qualquer** tarefa estiver em
`running/queued/awaiting_children`, logo o ciclo "anexar precisa de zero execução / zerar execução precisa ser a
dona" é o desenho da v0.1.0, não um uso errado; (d) existe `recover()`, que passaria `running`→`paused` em todos os
planos, e ele **não tem nenhum ponto de chamada** — por isso reiniciar o servidor do plugin não destrava, e a lacuna
I-22 fica explicada na origem. Detalhe em `runs/2026-12-07T1510Z-nada-a-fazer-bloqueio-7o-tick.md`.

Rotas de recuperação, agora determinísticas: **`taskflow_pause({taskId:"T-054", version:1, reason:"…interruptada…"})`
chamado pela própria conversa `62da5fb5…`** (única identidade aceita), depois `start` de `T-054` na sessão que anexar
e seguir `T-064` → `T-065`; ou desativar/espaçar o cron `5d018f81…`; ou corrigir o `planSessionId` do prompt; ou
reportar o `recover()` órfão ao fabricante. Este contrato canônico em `docs/planejamento/` segue inalterado.

## Trava contra sobreposição


A trava é um protocolo de posse, não um arquivo com timestamp. Idade **nunca** é, sozinha, prova de abandono.

### Formato

Arquivo `<RAIZ>/.workspace/tmp/r42/RUN.lock`, chave `valor` por linha:

| Campo | Conteúdo |
| --- | --- |
| `sessionId` | o `session_id` real injetado pelo hook desta execução |
| `runId` | UUID gerado por este run (a identidade de posse efetiva) |
| `taskId` | item reivindicado no TaskFlow |
| `attemptId` | attempt devolvido por `taskflow_start`/`taskflow_claim` |
| `startedUtc` | início do run |
| `heartbeatUtc` | renovado durante a execução (ver heartbeat) |
| `host` | nome da máquina + `<RAIZ>` resolvido |

`sessionId` sozinho não identifica a posse: a mesma sessão pode rerodar. A posse é o par
(`sessionId`, `runId`), e só o `runId` distingue duas execuções da mesma sessão.

### Aquisição atômica

1. Escrever com criação exclusiva — flag `wx` em Node (`fs.writeFileSync(p, corpo, {flag:"wx"})`),
   `set -C` / `noclobber` em Bash, ou `open(..., "x")` em Python. Nunca `>` simples, nunca
   `Write`/overwrite de arquivo existente.
2. Se a criação exclusiva falhar porque o arquivo já existe → a trava está tomada; tratar como
   conteúdo vivo e aplicar a seção de reivindicação. Não tentar "ver e escrever depois": há janela
   de corrida entre ler e escrever.
3. Após criar, **reler o arquivo** e confirmar que o `runId` lido é o próprio. Se não for, outra
   execução venceu a corrida: registrar em `<UTC>-skip-lock.md` e encerrar. Isso é o que impede
   duas execuções simultâneas de avançarem juntas.

### Heartbeat

Renovar `heartbeatUtc` a cada passo relevante e, no mínimo, a cada 10 min, **somente se a releitura
ainda mostrar o próprio `runId`**. Se mostrar outro, a posse foi perdida: interromper escrita de
artefatos, registrar a perda no log do run e encerrar sem remover a trava alheia.

### Liberação

- Ao finalizar normalmente (`completed`, `blocked` ou `failed`) e também em todo caminho de erro
  tratado: liberar no passo final, antes do handoff.
- Liberação é condicional a posse: ler o arquivo; remover apenas se `runId` == o próprio.
  Usar o `runId` lido como guarda, não o caminho — duas execuções compartilham o mesmo caminho.
- Trava de `runId` diferente **nunca** é removida, mesmo que antiga, mesmo que o dono pareça morto.
- Em crash sem liberação, a trava fica e é tratada pela reivindicação segura abaixo; o próximo run
  registra que houve interrupção anormal (`heartbeatUtc` congelado) no log.

### Reivindicação segura de trava órfã

Idade > 90 min é **condição necessária, não suficiente**. Antes de reivindicar, reunir todas as
corroborações disponíveis:

1. `heartbeatUtc` parado há mais de 3 intervalos de heartbeat.
2. `taskflow_status` não mostra nenhum item da fila `R4.2 —` em `running` para aquele
   `sessionId`/`attemptId`.
3. Nenhuma sessão ativa do harness com aquele `sessionId` (catálogo de sessões de chat; estado
   `ready`/ocupado conta como ativa).
4. O `host`/`<RAIZ>` da trava coincide com esta máquina. Trava de outra estação **não** é
   reivindicada: `.workspace/` não sincroniza, então ela é resíduo local daquela estação — e,
   se persistir, registrar e seguir sem tocar no trabalho remoto.

Faltando qualquer corroboração, **não reivindicar**: gravar `<UTC>-skip-lock.md` com o que falta e
encerrar. Nunca matar processo alheio; nunca editar o lock de outro dono "para destravar".

Reivindicada com sucesso: registrar no log do run o `runId` anterior, os campos lidos e quais
corroborações sustentaram a decisão — e só então criar o novo lock por via atômica.

## Isolamento de estação e Git

- Worktree exclusiva `.workspace/worktrees/r42`, branch `feat/r42-presets-comerciais`, base = HEAD confirmado da PR #59 enquanto ela permanecer aberta (verificar ancestralidade real; não pressupor).
- Não executar `pull`, `reset`, `clean`, `stash` nem troca de branch no checkout principal.
- Não tocar worktrees/branches de outras sessões nem as PRs #51, #58, #59.
- Commits temáticos na branch da missão; push normal; PR Draft criada na Fase U.

## Proibições permanentes (valem em todo run)

Merge · deploy · publicação de campanha · agendamento em rede social · contratação de serviços · API paga · instalação global · desativar sandbox do Chrome · reescrita completa do Video Studio · substituir HyperFrames · alterar a aplicação Salão02 · enfraquecer validadores, guardrails, allowlist ou testes para obter verde · excluir candidatos A/B ou campanhas anteriores · remover branches/worktrees alheias · criar arquivo fora de `<RAIZ>`.

## Limites por execução

- Uma fase por run. Se a fase exigir mais de um contexto, subdividir com `taskflow_add` (`parentId` do item da fase) e concluir o pai só quando os filhos terminarem.
- No máximo 1 renderização real por run, sempre justificada; render não concluído por bloqueio de Chrome = evidência preservada e item `blocked`, sem repetir tentativa equivalente.
- Nunca deixar servidor, Chrome ou processo em segundo plano ativo ao fim do run; encerrar apenas o que o próprio run iniciou.

## Evidência por execução

Cada run escreve `.workspace/logs/r42/runs/<AAAA-MM-DDTHHMMZ>-<id>-<fase>.md` com: fase escolhida, critério de aceite verificado, comandos e saída relevante, arquivos alterados, commits, hash do MP4 quando houver, bloqueios reais e o estado declarado no TaskFlow.

## Handoff obrigatório

Todo run termina com: `<RAIZ>` resolvido no checkout principal, worktrees/áreas auxiliares usadas, arquivos versionados vs. só em `.workspace/`, temporários removidos, `git status --short --branch`, e a frase literal "Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `<RAIZ>`" — com as exceções de transporte do harness declaradas (cache de MCP/stdout de tarefa em `%TEMP%` e o ledger do plugin TaskFlow).

# K.12 — Runbook verificado contra o módulo real

Missão MKT-FINAL-00B, tarefa T-013. Estação Windows (`os.name = nt`), Python 3.15.2, branch
`integration/qoder-continuity`, base `6568f5f`, worktree `<RAIZ>/.workspace/worktrees/f00c`.
Execução em 08/12/2026, sandbox `<RAIZ>/.workspace/tmp/k12/state/`. **Nada commitado, nada
enviado; o estado vivo do projeto não foi tocado** (todos os comandos apontaram `--root` para o
sandbox).

## 1. Critério × resultado

| critério da tarefa | resultado |
| --- | --- |
| runbook versionável com os 15 itens | **cumprido** — §P0 do runbook agora mapeia os 15 procedimentos pedidos; os 9 que não tinham seção receberam §P16–§P24 (399 linhas, 25 seções sequenciais P0–P24) |
| comandos documentados verificados contra o módulo real | **cumprido com 2 correções** — todo subcomando citado foi conferido no `--help` **e** executado; `state-write ACCEPTED` era inexistente (§3) |
| nenhum identificador operacional real publicado | **cumprido** — varredura de `docs/operacao/QODER-RUNBOOK.md` e `docs/continuidade/`: 0 ocorrências de hostname, usuário, token `gh*` ou caminho absoluto de máquina **[medido]**. Ressalva de escopo: `docs/contexto/ESTADO-ATUAL.md` contém 46 ocorrências do nome do titular, todas em URLs pré-existentes `github.com/<org>/marcasalao-marketing/...` de runs/PRs; `git diff` desta sessão sobre o arquivo: **0** ocorrências adicionadas **[medido]** |
| placeholders identificados | **cumprido** — `<RAIZ>`, `$ST`, `<dir-de-estado>`, `<tarefa>`, `<sessao>`, `<run>`, `<tarefa>`/`<taskId>`, `<classe>`, `<estado>`, `<ref>`, `<payload.json>`, `<mod>`; nenhum caminho de estação fixo em documento versionado |

## 2. O que foi **executado** (não apenas lido)

| procedimento | comando | saída medida |
| --- | --- | --- |
| resolução da raiz a partir de worktree | `root-audit --raiz <RAIZ>` | `raiz` = checkout principal, `nestedOperationalTree: false`, `rootCreated: true`, `controlPlane: null`, exit 0 |
| estação sem plano de controle | `domain-check` / `gate-check` | `REFUSED` + `plano-de-controle-incompleto` + `identificador-nao-resolvido: old_automation_id` + `hint`, **exit 2** |
| trava ausente | `lock-status` | `present: false`, exit 0 |
| ciclo da trava | `lock-acquire` → `lock-status` → `lock-heartbeat` → `lock-release` | `ACQUIRED` (7 campos + `heartbeatAgeMin` + `sha256`) → `HEARTBEATED` → `RELEASED` com `existsSyncAfter: false, verified: true` |
| checkpoint vazio | `state-read` | `NO_STATE`, **exit 2** |
| payload incompleto | `state-write --json` | `REFUSED` listando 14 `chave-ausente`, `note: arquivo anterior permanece intacto` |
| payload válido | `state-write --json` | `result: WRITTEN`, `sha256` do documento, `ownership.verified: false, lockRoot: null` |
| histórico | `history-append` inválido → válido | inválido: `REFUSED`, `schema-version-incompativel: 1`, `contract: qoder-foundation/history@2`; válido: `APPENDED` com `evidenceSha256` por arquivo e `measuredState` |
| leitura do histórico | `history-read --tail 1 --contract` | `total: 1`, `legacyRows: 0`, `contractRows: 1`, `naoConfrontadas: 0` |
| consistência | `history-verify` | `OK`, `comparados: 0`, `divergentes/ausentes/malformedLines: []` |
| fechamento | `closure-status` antes/depois do release | `AWAITING_LOCK_RELEASE` com `pending: ["lock-release"]` → `CLOSED` com `pending: []` |
| backlog inválido | `backlog-validate` / `backlog-next` | `INVALID` com 14 problemas; `next` → `BLOCKED`/`backlog-invalido`, exit 2 |
| backlog válido | `backlog-validate` / `backlog-next` | `VALID`, `counts.ready: 1`; `next` → **`NO_ELIGIBLE_WORK`** (item com autorização fora do conjunto aceito) |
| circuito | `breaker-record` → `breaker-status` → `breaker-close` | `BLOCK_RECORDED` (`fingerprint`, `consecutive: 1`, limiar **2**) → `openBlockers[1]` → `CIRCUIT_CLOSED` por escopo de tarefa |
| interface do runner de continuidade | `continuity_runner.py --help` | flags reais: `--suite`, `--report` (absoluto), `--required`, `--mode {regressao,comparativa,homologacao,diagnostico}`, `--baseline`, `--target`, `--plugin` |
| comparação entre drivers | `--help` dos dois | legado **20** subcomandos × portável **23**; diferença `root-audit`, `history-verify`, `closure-status`; nenhum exclusivo do legado |
| suítes após a mudança de código | 12 módulos `python -m unittest tools/tests/<m>.py` | **236 casos, 0 falhas, 0 erros, 4 pulados, 68,9 s** |

## 3. Achei dois defeitos reais e corrigi

**F1 — documento afirmava um marcador inexistente (correção de veracidade).** §P6 dizia
"`CURRENT-STATE.json` (`state-write ACCEPTED`, ownership verified)" marcado como **[medido]**.
Busca por `ACCEPTED` em `tools/qoder_continuity.py`: **zero ocorrências**; o comando responde
`result: WRITTEN`, e a posse **não** é verificada por padrão (`ownership.verified: false,
lockRoot: null`) — só com `--lock-root <dir-da-trava>`, que exige `ownerSessionId`/`ownerRunId`
iguais aos da trava. Reescrito com as saídas medidas e a correção registrada no próprio item.

**F2 — os dois drivers se apresentavam com o mesmo nome (defeito de interface).**
`tools/qoder_continuity.py:2033` declarava `prog="qf.py"`, o mesmo `prog` do mecanismo legado, então
a linha `usage:` das duas respostas era idêntica e um log não permitia dizer **qual** driver tinha
respondido — exatamente a confusão que o runbook P3/P20 existe para evitar. Corrigido para
`prog="qoder_continuity.py"`; nenhuma suíte asserta a string do prog (busca por `qf.py` em
`tools/tests/`: 0 ocorrências **[medido]**) e as 12 suítes passaram depois da mudança.

## 4. Schema × validador: conferidos lado a lado, **sem divergência**

A primeira sondagem parecia mostrar divergência (`state-write` recusando chaves que o schema não
exige, `history-append` recusando `schemaVersion: 1`). Medindo os dois lados: o driver usa
`SCHEMA_STATE = "qoder-foundation/state@1"` e `SCHEMA_HISTORY = "qoder-foundation/history@2"`
(`tools/qoder_continuity.py:56,65`), e o schema tem exatamente `const: "qoder-foundation/state@1"`,
`schemaVersion: {"const": 2}`, `outcome ∈ {completed, blocked, failed, none, noop, null}` e
`type: array` para `changedFiles`/`testsRun`/`evidence`. **Eram sondagens minhas inválidas, não
defeito do mecanismo** — a recusa estrita é o contrato funcionando. Registrado porque a hipótese
existiu.

## 5. Fatos de interface novos no runbook

- `closure-status` **não** aceita `--run-id` (argparse error, exit 2); o portador vem da trava.
- `state-read` sem estado devolve **exit 2**, não 0.
- Evento `final` do histórico exige `verdict` não vazio, `evidence` não vazia com arquivos que
  existem sob `--raiz` e `taskId`, salvo nos 5 resultados que dispensam tarefa.
- `breaker-record` tem **duas** flags obrigatórias além do tripé óbvio: `--relevant-state` e
  `--evidence-class`.
- `backlog-next`: elegibilidade = `status ∈ {ready, pending, partial}` + dependências concluídas +
  autorização no conjunto fechado (`tools/qoder_continuity.py:175`) + nenhum bloqueador aberto; sem
  elegível → `NO_ELIGIBLE_WORK` **exit 2**. Com circuito aberto → `CIRCUIT_OPEN` e a lista `eligible`
  é **diagnóstico, não autorização**.
- Códigos de saída do driver: 0 OK, 2 REFUSED, 3 ERROR — **exit 2 não significa erro de uso**; ler o
  JSON.

## 6. Não verificado (limite honesto desta etapa)

- `attest-write`, `attest-verify`, `attest-revoke`: **interface conferida no `--help`**, execução não
  tentada — renovação é competência exclusiva do supervisor interativo (P11) e escrever atestação
  exigiria o job real desta estação. `attest-revoke` exige `--reason` e `--by-session-id` **[lido]**.
- `backlog-transition`, `evidence-record`, `history-append` em modo legado: subcomandos **existem**
  no módulo e **não** são documentados pelo runbook; os 15 procedimentos da missão não os pedem.
- Migração (§P14) e rollback: **lidos**, não executados — M0 pede 3 runs limpos e há 1.
- `--render` do runner oficial: não reexecutado nesta etapa (~43 min, 25 módulos inalterados).

## 7. Defeitos cosméticos encontrados e **não** corrigidos

- Saídas JSON misturam separadores (`.../state\\RUN.lock`) quando `--root` usa barras normais em
  Windows, e o array `searched` da recusa contém dois `null` antes do caminho real **[medido]**.
  Não atrapalham a leitura por chave, mas trocar formato de saída tem consumidores; fica como
  recomendação, não como mudança desta etapa.

## 8. Ressalvas

- **R1** — nada commitado: 28 arquivos `??` + 8 ` M` na worktree; commit local aguarda o titular.
- **R2** — as durações e contagens são desta estação; `--fast` segue com 5 erros de ambiente em
  `test_studio_connections` (banda de estação, não de código).
- **R3** — o sandbox `.workspace/tmp/k12/` e os benches de K.11 ficam para a limpeza final da missão;
  as **conclusões** deste relatório são o que se versiona, o log bruto continua fora do Git
  (INVENTÁRIO §1).
- **R4** — o runbook cresceu 168 linhas mantendo P1–P15 intactos; a renumeração não foi necessária
  (as seções novas são P16–P24 e o mapa é P0).

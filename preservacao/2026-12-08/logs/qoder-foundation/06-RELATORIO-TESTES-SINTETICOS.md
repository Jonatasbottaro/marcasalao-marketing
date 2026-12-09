# ETAPA J — Homologação sintética dos mecanismos auxiliares

Suite: `continuity/synthetic_tests.py` → `continuity/synthetic-results.json`.
Execução **[medido]**: 2026-12-07T16:50:12Z, Python 3.15.2, sandbox
`.workspace/logs/qoder-foundation/continuity/sandbox` (dentro de `<RAIZ>`).

**Resultado: 15/15 PASS — 14 casos REAL, 1 caso SIM.** Repetida a partir de dois diretórios de
trabalho diferentes (`<RAIZ>` e `<RAIZ>/tools`) com o mesmo resultado.

Cada caso invoca `python qf.py --root <sandbox> <comando>` como **subprocesso real** e verifica o JSON
de saída **e** o estado em disco. `rc` = código de saída medido. Classe `REAL` = comportamento do
mecanismo observado em processo; `SIM` = premissa do harness reproduzida por outro meio.

| # | Caso | Classe | Comandos | Observado | rc |
| --- | --- | --- | --- | --- | --- |
| T01 | aquisição em ambiente limpo | REAL | `lock-status`, `lock-acquire`, `lock-status` | `present:false` → `ACQUIRED` com os 7 campos | 0 |
| T02 | retomada idempotente do mesmo run | REAL | `lock-acquire` repetido (mesmo `sessionId`+`runId`) | `REACQUIRED`, `runId` preservado | 0 |
| T03 | mudança de identidade de sessão (**D03**) | REAL | `lock-release`, `state-write`, `state-read`, `backlog-next` | `WRITTEN`/`VALID`, dono lido `sess-NOVA`, seleção `A1` | 0,0,0 |
| T04 | concorrência: 2 runs + corrida de 8 | REAL | 2 acquisições + 8 `Popen` simultâneos | sequencial `ACQUIRED`/`HELD_BY_OTHER`; corrida: **1 vencedor, 7 recusados**, rcs `[0,2,2,2,2,2,2,2]` | 0/2 |
| T05 | heartbeat indevido | REAL | `lock-heartbeat --run-id` alheio | `NOT_OWNER`, dono `run-A` intacto | 2 |
| T06 | liberação indevida e legítima | REAL | `lock-release` intruso, depois do dono | `NOT_OWNER` + `present:true`; depois `RELEASED` + `exists:false` | 2/0 |
| T07 | trava órfã (**interrupção/anomalia**) | REAL | trava envelhecida 240 min; acquisições com 0/1/3/4 corroborações | idade sozinha ⇒ `HELD_BY_OTHER`; sem `c3` ⇒ recusa nomeada; host divergente ⇒ `c4`; completo ⇒ `CLAIMED` preservando `RUN.lock.orphan-…old-run` | 2→0 |
| T08 | checkpoint inválido/incompleto | REAL | 2 escritas, JSON truncado, `state-read`, nova corrupção sem `.prev` | `RECOVERED_FROM_PREV` (v1); sem prev ⇒ `UNRECOVERABLE`; 2 quarentenas com sufixos distintos | 0/2 |
| T09 | **TaskFlow indisponível** | **SIM** | varredura estática de imports/refs + `backlog-next` sem variáveis de harness | `dependenciasExternas: []`, seleção `SELECTED A1` | 0 |
| T10 | ciclo, ID duplicado, critério ausente | REAL | `backlog-validate` × 3 + `backlog-next` | `dependencia-circular: A1 -> C3 -> B2 -> A1`; `ids-duplicados: A1`; `B2: sem-criterio-de-aceite`; seleção `BLOCKED` | 2 |
| T11 | estagnação **2×** mesma causa (**D06**) | REAL | linha de base, 2 bloqueios com a mesma digital, sub-teste de alternância | `BLOCK_RECORDED` → **`CIRCUIT_OPEN`** (`consecutive:2`, `digitaisIguais:true`); item bloqueado sai da eleição (`["D4"]`); alternar 3 causas distintas em D4 também abre o circuito | 0/2 |
| T12 | recuperação do circuito aberto | REAL | close sem evidência, com evidência falsa, com evidência real, `--outcome success` | `REFUSED`; `REFUSED`; `CIRCUIT_CLOSED` → eleição volta a `B2`; `SUCCESS_RECORDED` fecha 2 bloqueios e reabre `D4` | 2/2/0 |
| T13 | conclusão e progressão da fila | REAL | atalhos ilegais + cadeia completa com evidência em disco | `pending→completed` `REFUSED`; `ready→completed` `REFUSED`; `running→awaiting_validation→validated→completed` `TRANSITIONED`; `completed→blocked` `REFUSED` (terminal) | 2/0 |
| T14 | sem trabalho elegível + guarda de autorização | REAL | tudo `completed`; autorização negada em todos; negada só no menor `sequence` | `NO_ELIGIBLE_WORK` (rc 2) nos dois primeiros; no terceiro elege o item autorizado restante (`D4`) | 2/2/0 |
| T15 | conflito com a automação antiga | REAL | cópia da **trava órfã real** (formato `=`) para o sandbox; `lock-status`, `lock-acquire`, `domain-check` × 3 | 7 campos lidos, `problemasContrato: []`, idade 338,6 min; aquisições compatíveis; porta em escuta ⇒ `BLOCKED`, sem flags ⇒ `BLOCKED`, job desativado ⇒ `CLEAR` | 0/2 |

## 1. Déficits reais encontrados e corrigidos por esta suite

| # | Defeito | Onde | Como a suite achou | Correção |
| --- | --- | --- | --- | --- |
| 1 | Colisão de quarentena: duas corrupões no mesmo segundo escreviam no mesmo caminho `.invalid/…<stamp>.quarantined` e a **primeira evidência era destruída** | `atomic_write`/`read_json` | T08 | sufixo monotônico sobre 1000 candidatos; T08 agora vê 2 arquivos distintos |
| 2 | **O circuit breaker nunca abria**: `consecutive` reiniciava para 1 sempre que `--evidence-ref` mudava — e cada run escreve um log novo, então o contador reiniciava sempre | `cmd_breaker_record` | T11 | modelo de **eventos append-only**: só `--outcome success` ou `breaker-close` com evidência reabrem a janela; contagem por digital **dentro** da janela, o que também fecha a evasão por alternância de causas (sub-teste de 3 passos) |
| 3 | O runner de testes resolvia o caminho da trava órfã a partir do **cwd**, então falhava fora de `<RAIZ>` | `synthetic_tests.t15` | segunda execução a partir de `tools/` | `find_raiz()` sobe a partir do arquivo do teste; ausência de evidência vira falha registrada, não exceção que derruba a suite |

Os dois primeiros eram **defeitos do mecanismo**, não do teste; sem a suite teriam ido para produção na
QODER-03 — em particular o nº 2, que tornava o D06 inoperante (o circuito jamais abria).

## 2. Erros de autoria de teste (meus, não do mecanismo)

Registrados para não se repetirem: T07 esperava faltar `c2` quando faltava `c3`; T09 partia de um
`BACKLOG.json` inexistente; T11/T12 não tinham linha de base de elegibilidade real (B2 era inelegível
por dependência, o que mascarava a asserção); T13 esperava recusa em `pending→ready`, que é legal por
desenho; T14 só retirava autorização de um item. Todos corrigidos **com a asserção certa**, não
relaxada para passar.

## 3. O que **não** está provado

- **T09 é SIM.** A independência do TaskFlow foi provada por varredura estática (o módulo não importa
  nada de harness) e por rodar sem variáveis de ambiente — **não** pelo harness com o MCP desligado.
  O comportamento real do Qoder com `taskflow_*` indisponível segue não verificado.
- Nenhuma simulação comprova comportamento interno real do Qoder: nem agendamento, nem injeção de
  `sessionId`, nem `permissionMode`, nem expiração de job. Isso é ETAPA L + validação humana.
- A exclusividade medida vale **no disco local desta estação** (ver limitações §4 de
  `05-CONTRATO-CONCORRENCIA.md`).
- A suite não exerce render, Chrome, rede nem API paga — proibidos nesta missão.
- `qf.py` não foi executado dentro de um tick agendado; a integração com o job é proposta, ainda não
  realizada (por decisão da missão).

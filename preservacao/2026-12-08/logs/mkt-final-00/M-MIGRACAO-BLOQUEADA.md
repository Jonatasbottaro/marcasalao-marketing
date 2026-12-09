# Etapa M — migração do driver ativo: precondições medidas e bloqueio

Missão: MKT-FINAL-00B · item T-015 · tentativa `16d703c3-f611-4e18-9c5d-d20178cdc114` · sessão
`30051992-5fc6-4e1f-918b-e375f352f681` · executado em 2026-12-08, das 22:03Z às 22:22Z.

**Resultado: a migração NÃO foi executada.** Duas das cinco precondições do próprio item falham por
fato medido, e o gate M0 do plano versionado continua aberto. Nada no ambiente operacional foi
alterado; o que esta etapa entrega é o bloqueio com motivo exato, a linha de base verificável, o
ensaio de migração+rollback em sandbox e o plano de controle pronto para a fase M2.

## 1. Precondições do item T-015, cada uma conferida

| # | precondição | veredito | fato medido |
| --- | --- | --- | --- |
| P1 | QODER-03 pausada | **confirmada** | job `83157160-3b31-4121-8ed6-71270fcf8f30`: `enabled:false`, `pauseReason:"manual"`, `nextRunAt:null`, `runningAt:null`, `revision:2` **[medido: `qoder_cron list` 22:03:28Z e reexecutado ~22:15Z; `revision:2` e `updatedAt` idênticos nas duas leituras]** |
| P2 | sem execução concorrente | **confirmada com ressalva** | nenhum `python.exe` vivo; nenhuma porta em escuta em 8800-8899/5173/3000; única sessão `running` no catálogo é esta (`30051992`); última escrita em área operacional: `.workspace/tmp/qoder02` às 07:49:25Z, `.workspace/logs/qoder-finalization` 04:32:56Z, `.workspace/tmp/qoder06` 04:29:52Z, `.workspace/logs/r42/runs` 07/12 22:13Z **[medido: `tasklist`, `netstat`, `list_chat_sessions`, mtime por varredura]**. Ressalva: `list_chat_sessions` não lista conversas ocultas de execução, então a corroboração real é a ausência de processo e de escrita há ≥14 h **[deduzido]** |
| P3 | sem trava viva | **confirmada** | `lock-status` no estado operacional → `present:false`; nenhum `RUN.lock` em `.workspace/tmp/qoder02/` nem em `.workspace/logs/qoder-foundation/state/`; ficam só os `RUN.lock.guard` de 1 byte (07/12 21:54:53Z e 14:18Z), que são o mutex persistente, não uma trava **[medido]** |
| P4 | schemas compatíveis | **confirmada** | o candidato lê o estado vivo sem conversão (ver §3) **[medido]** |
| P5 | plano de controle válido | **NÃO confirmada** | (a) não existe `control-plane.json` no diretório operacional; (b) a atestação que fundamenta o plano está vencida: `att-3c9179cc2dfb33e0ec22f62c`, `validUntilUtc:2026-12-08T21:11:58Z`, lida às 22:05:28Z → **53 min 30 s após a expiração**. `attest-verify` → `INVALID {"problems":["expirada"]}` exit 2; `domain-check` → `BLOCKED`, `blockingCount:1`, sinal `job` "automação antiga não confirmada como desativada" **[medido]** |

P5 não é contornável por mim: o próprio item proíbe "não alterar validade de atestação", e emitir,
renovar ou revogar atestação é competência exclusiva do supervisor interativo **[lido: prompt da
QODER-03 §3.6 e §9]**. As proibições da missão (§3) mantêm "não ativar novas automações" e
"reativar QODER-03" fora do escopo.

## 2. Gate M0 do plano versionado, re-medido

`docs/continuidade/MIGRACAO-E-ROLLBACK.md` §3 exige, para M0, "suítes verdes **e** 3 runs limpos
consecutivos do driver em produção". As suítes verdes estão homologadas (Etapa L). Os runs limpos:

`RUN-HISTORY.jsonl` tem **12 linhas** [medido]: 2 da fundação QODER-02 e 10 da QODER-03. Classificando
por `result`: `completed` 1 run (N.0, duas linhas do mesmo `runId`), `PROGRESSED` 2 (exec2 N.5 às
20:45:31Z, exec3 N.4 às 22:16:06Z), `NO_ELIGIBLE_WORK` 2, `BLOCKED` 2, `CIRCUIT_OPEN` 2. A maior
sequência de runs limpos **consecutivos** observada é **2** (exec2+exec3); os cinco últimos são
`NO_ELIGIBLE_WORK → CIRCUIT_OPEN → BLOCKED → NO_ELIGIBLE_WORK → CIRCUIT_OPEN`, e o registro vigente é
`.workspace/logs/qoder-foundation/runs/BLOQUEIO-SISTEMICO.md`, com a fila presa ao portão do titular
(Q03-O depende de N.5; R/S/T/Q dependem de O) **[medido]**. Portanto M0 = **não fechado**.

A redação anterior (07/12) dizia "1 run, 7 recusas". Com o histórico de hoje são 3 runs com progresso
(N.0, N.5, N.4) e 6 recusas; o que faltou foi **consecutividade**, não volume. Registrado aqui porque a
exigência do gate é "consecutivos" e a contagem isolada de runs bons induziría a lê-la como cumprida.

A definição de "limpo" muda a contagem, então as duas são registradas aqui em vez de se afirmar só
uma, sem ruído **[medido: campo `at` e `result` de cada linha]**:

| definição de "run limpo" | maior sequência | onde |
| --- | --- | --- |
| só `completed`/`PROGRESSED` | **2** | exec2 N.5 (20:45:31Z) + exec3 N.4 (`at 2026-12-07T22:16:06.047Z`) |
| incluindo `NO_ELIGIBLE_WORK` (ciclo completo, trava liberada, sem progresso) | **3** | as duas acima + `at 2026-12-07T23:45:36.528Z` |

Sob qualquer das duas definições o gate **não** está cumprido agora: a última linha do histórico é
`CIRCUIT_OPEN` em `at 2026-12-08T07:49:12.716Z`, precedida de `NO_ELIGIBLE_WORK`. A sequência generosa
de 3 terminou **cinco linhas** antes da ponta e foi seguida de 2 `CIRCUIT_OPEN` e 1 `BLOCKED` **[medido]**.
Quem ler este documento depois não deve fechar M0 citando essa sequência histórica: o gate pede três runs
limpos **consecutivos até o estado atual da fila**, e a fila está presa ao portão do titular
(`BLOQUEIO-SISTEMICO.md` vigente).

## 3. Paridade de formato medida sobre o estado vivo (cópia, nunca o original)

Cópia byte a byte de `CURRENT-STATE.json(.prev)`, `BACKLOG.json`, `BLOCKERS.json`,
`RUN-HISTORY.jsonl` e `CONTROL-PLANE-ATTESTATION.json` para `.workspace/tmp/m/estado-copia/`, lida pelo
candidato `.workspace/worktrees/f00c/tools/qoder_continuity.py` (`501bd88259dfae33d9c506797fc4998255b81311d5f298438a9527533cf69669`, 102.237 bytes, 23 subcomandos contra 20 do legado — acrescenta `history-verify`, `closure-status`, `root-audit`; **nenhum** removido) **[medido]**:

| comando | exit | veredito |
| --- | --- | --- |
| `lock-status` | 0 | `present:false` (mesmo resultado do legado) |
| `state-read` | 0 | `VALID`, fonte `current`, **16 chaves**, dono `d8804254…`, `outcome:blocked` |
| `backlog-validate` | 0 | `VALID`, `problems:[]`, counts 6 completed / 2 awaiting_validation / 6 partial / 6 needs_human / 1 blocked / 18 pending / 4 validated — **idênticos** aos do legado |
| `breaker-status` | 0 | `CLOSED`, `opens:0`, 4 `openBlockers` — idêntico ao legado |
| `history-read` | 0 | 12 linhas recuperadas |
| `history-verify` | 0 | `OK`, **`comparados:0`** (ver §6, achado M-F-03) |
| `closure-status` | 0 | `NO_LOCK`, `lockPresent:false`, `estadoSemCarimbo:true`, `pending:["carimbo-de-liberacao"]`, último evento `CIRCUIT_OPEN` |
| `root-audit` | 0 | `OK`, `nestedOperationalTree:false`, `controlPlane:null` |
| `evidence-record` / escrita | — | **não executados**: nada foi escrito no sandbox a partir do estado vivo |

Os **8** comandos somente-leitura da tabela terminaram com exit 0 contra o formato vivo → **nenhum
diretório de estado precisa ser convertido**, corroborando a §2 do plano versionado com dados de produção
e não com fixtures. Reexecutados às 22:2xZ sobre a mesma cópia para conferir a tabela, com exit 0 nos 8 e
sha12 da saída: `lock-status 36eda257770e`, `state-read 22e092115067`, `backlog-validate bfa2ea1dedb7`,
`breaker-status c20f392107cb`, `history-read 6dfddfd7932f`, `history-verify 66f3882bfab8`,
`closure-status 0b6a48b4424e`, `root-audit e210f49e984e` **[medido]**. `evidence-record` **existe** no
portável e não foi executado: nada foi escrito a partir do estado vivo.

## 4. Backup verificável (linha de base antes de qualquer corte)

`<RAIZ>/.workspace/archives/mkt-final-00/M0-backup-2026-12-08T221116Z/` — 47 arquivos copiados de
`continuity/`, `state/` e `.workspace/tmp/qoder02/` com `copy2` (mtime preservado), sem
`__pycache__`/`*.pyc`. Manifesto `MANIFEST.json` (`mkt-final-00/backup@1`) com `path`, `bytes`,
`mtimeUtc`, `sha256` e `backup` de cada arquivo. Verificação independente logo depois: re-hash do
destino + `filecmp` byte a byte com a origem → **47 verificados, 0 falhas** **[medido:
`python .workspace/tmp/m/backup_m0.py]`**.

Driver legado preservado: `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e`, 63.667
bytes — igual ao hash registrado desde a Etapa K **[medido]**.

## 5. Ensaio de migração e rollback, só em sandbox

Roteiro `.workspace/tmp/m/rollback_m0.py`, evidência `.workspace/tmp/m/rollback-evidencia.jsonl`
(5 fases), sobre `.workspace/tmp/m/rollback/` montado **a partir do backup**, nunca sobre o original:

1. `sandbox-montado`: driver do backup com sha `6f06639a…` == sha do vivo → `igual_ao_vivo:true`.
2. `baseline-pre` (legado): `lock-status` exit 0, `state-read VALID`, `backlog-validate VALID`,
   `breaker-status CLOSED`, `gate-check CLEAR`.
3. `migrado` (candidato `501bd882…` + `control-plane.json`): **mesmo dígesto** dos 4 comandos;
   `gate-check CLEAR`, `domain-check BLOCKED`, `closure-status NO_LOCK`, `root-audit OK`,
   `history-verify OK`.
4. `rollback`: restaurar o `qf.py` do backup e apagar o plano criado → sha volta a `6f06639a…`
   (`igual_ao_vivo:true`) e `paridade_com_baseline:true`; `gate-check CLEAR`, `domain-check BLOCKED`
   — comportamento idêntico ao do ambiente vivo.
5. `vivo-intacto`: os 47 arquivos do manifesto re-hashed contra o disco real → **0 divergências**. O
   mtimes do estado operacional também não mudaram: `CURRENT-STATE.json` 07:48:39Z,
   `RUN-HISTORY.jsonl` 07:49:12Z, `BLOCKERS.json` 07:49:20Z, `CONTROL-PLANE-ATTESTATION.json`
   07/12 21:11:58Z **[medido]**.

Conclusão operacional: o rollback de M3/M4 é mesmo uma chamada (ou uma cópia do backup), e o candidato
não diverge do legado nos dados reais. O ensaio **não** autoriza cortar a migração; o que falta são as
condições de P5 e M0, não a mecânica.

## 6. Plano de controle preparado (fase M2) e achados

Arquivo `.workspace/tmp/m/estado-copia/control-plane.json` (schema
`qoder-foundation/control-plane@1`), com `oldAutomationId:5d018f81-f900-4e98-92f3-77791a119f64` e
`newAutomationId:83157160-3b31-4121-8ed6-71270fcf8f30` lidos de `qoder_cron list`, e `legacyLocks` com
a trava órfã da R4.2. Antes dele, o candidato **recusa**: `gate-check`, `domain-check` e
`attest-verify` devolvem `REFUSED` exit 2 com `reason:"plano-de-controle-incompleto"`,
`problems:["identificador-nao-resolvido: old_automation_id"]`, `searched` e `hint` **[medido]**; com
ele, os três devolvem exatamente os vereditos do legado sobre o mesmo dado **[medido]**. **Não**
copiei esse arquivo para o diretório operacional: escrevê-lo lá é a fase M2, que só abre depois de M0
fechado, e o plano de controle operacional é privado por contrato.

Achados novos desta etapa (registrados, não corrigidos — corrigir o driver agora invalidaria os hashes
e as bandas medidos na Etapa L):

- **M-F-01 (reconfirmado).** `gate-check` devolve `CLEAR` com a atestação expirada
  (`attestation.valid:false`, `problems:["expirada"]`, `realDeactivation:false`), enquanto
  `domain-check` bloqueia no mesmo dado — nos **dois** drivers. Consequência: um run só é barrado
  depois de o gate liberar o trabalho. Já documentado em `MIGRACAO-E-ROLLBACK.md` §6; aqui medido de
  novo com dado real de vencimento.
- **M-F-02.** O agendador registrou um disparo às **16:04:36Z** que terminou `failed` em **607 ms**
  (`lastError: {"type":"execution-failure","reason":"unknown"}`, `consecutiveFailures:1`), e o
  `RUN-HISTORY.jsonl` do mecanismo **não** tem nenhuma linha depois das 07:49:12Z **[medido]**. Ou
  seja: `lastRunAt` do job não implica que o ciclo de continuidade tenha rodado — a falha foi anterior
  a qualquer comando do driver. A ordenação exata entre esse disparo e a desativação manual é
  **[deduzido]**; os campos lidos não a provam.
- **M-F-03.** `history-verify` sobre o histórico vivo dá `OK` com `comparados:0`, porque o laço só
  processa linhas com `schemaVersion == 2` e `evidenceSha256` **[lido:
  `tools/qoder_continuity.py:1554-1563]`**, e as 12 linhas existentes são v1. Um `OK` assim **não**
  significa "histórico confrontado": migrar deixa o passado verificável apenas para runs futuros. Vale
  decidir em M3 se se reemitem hashes do histórico ou se se declara a lacuna.
- **M-F-04.** `breaker-status` reporta `CLOSED` com `opens:0` e, na mesma resposta, **4** bloqueios
  `state:open` com `recordedAtUtc` ausente **[medido]**. É a lacuna do `fingerprint()` que digere o
  `relevantState` (já relatada nos runs 7 e 8 da QODER-03); o circuito fecha por outro caminho e os
  bloqueios ficam abertos sem data.
- **M-F-05.** `closure-status` do candidato sobre o checkpoint vivo: `estadoSemCarimbo:true`,
  `pending:["carimbo-de-liberacao"]` — o legado nunca escreveu o carimbo de liberação que o portável
  espera. Não é incidente, é diferença de contrato que a migração precisa expor em M3.

## 7. Ação exigida do titular para destravar M

1. Renovar (ou reemitir) a atestação do plano de controle, que expirou em 2026-12-08T21:11:58Z —
   competência exclusiva do supervisor interativo.
2. Decidir o portão que prende a fila da QODER-03 (N.5 em `awaiting_validation`; Q03-O e a cadeia
   R/S/T/Q atrás dele), ou autorizar expressamente work na fila. Sem isso não há 3 runs limpos
   consecutivos, que é o gate M0.
3. Autorizar o commit da M1 (`tools/qoder_continuity.py`, `tools/continuity_runner.py`, as 13 suítes e
   os 5 documentos) — hoje **não rastreados** na worktree `integration/qoder-continuity` em
   `6568f5fe`, com 30 `??` + 8 ` M` **[medido: `git ls-files --error-unmatch` → exit 1]**.
4. Só então: M2 (criar `control-plane.json` no diretório operacional daquela estação), M3, M4, e M5
   depois de 3 ticks limpos pelo caminho novo.

## 8. Estado final desta etapa

- Driver ativo: **inalterado** (`6f06639a…`, mtime 07/12 17:05:55 local) **[medido]**.
- Estado operacional: **inalterado** (47/47 hashes do manifesto batem; mtimes do §5) **[medido]**.
- QODER-03: **continua pausada** **[medido: `qoder_cron list` reexecutado ~22:15Z — `enabled:false`,
  `pauseReason:"manual"`, `nextRunAt:null`, `runningAt:null`, `revision:2`, `updatedAt` 16:31:07.595Z e
  `lastRunAt` 16:04:36.705Z inalterados desde a leitura das 22:03Z]**; nada foi reativado, editado ou
  removido neste ambiente. O job R4.2 `5d018f81…` segue `enabled:false`, `pauseReason:"manual"`
  **[mesma medição]**.
- `.github/`, allowlists, automações, branches e worktrees preexistentes: **intocados** **[medido]**.
- Criado nesta etapa: `.workspace/archives/mkt-final-00/M0-backup-2026-12-08T221116Z/` (47 arquivos +
  manifesto) e os sanitários `.workspace/tmp/m/` (`backup_m0.py`, `rollback_m0.py`, `estado-copia/`,
  `rollback/`, `live-*.json`, `cand-*.json`, `rollback-evidencia.jsonl`) — todos sob `<RAIZ>`, nenhum
  em Git, todos descartáveis ao fim da missão, salvo o backup, que é linha de base.

## 9. Hashes depois da etapa (22:20Z)

| arquivo | bytes | sha256 (16) | mtime UTC |
| --- | --- | --- | --- |
| `.workspace/logs/qoder-foundation/continuity/qf.py` (driver ativo) | 63.667 | `6f06639afd5e83a0` | 2026-12-07T20:05:55Z |
| `.workspace/worktrees/f00c/tools/qoder_continuity.py` (candidato) | 102.237 | `501bd88259dfae33` | 2026-12-08T20:46:26Z |
| `.workspace/worktrees/f00c/tools/continuity_runner.py` | 16.430 | `96050355ba721631` | 2026-12-08T17:51:32Z |
| `docs/continuidade/CONTRATO-CONTINUIDADE.md` | 28.177 | `435db0dd8b7648c6` | inalterado desde a Etapa L |
| `docs/continuidade/INVENTARIO-VERSIONAVEL.md` | 13.563 | `87d3e8ca2e59ad64` | inalterado desde a Etapa L |
| `docs/operacao/QODER-RUNBOOK.md` | 24.460 | `99e6d93e8aa06278` | inalterado desde a Etapa L |
| `docs/continuidade/MIGRACAO-E-ROLLBACK.md` | 13.184 | `baf408f5a7d54638` | **reeditado** nesta etapa; a tabela da Etapa L não registrava hash deste arquivo |
| `docs/contexto/ESTADO-ATUAL.md` | 330.078 | `3004295554aad416` | **reeditado** (era `b49eca7c57949e62` na Etapa L) **[lido: tabela da Etapa L]** |

O candidato **não foi editado** nesta etapa: os achados M-F-01…M-F-05 são registrados para M3, e mexer no
módulo agora invalidaria as bandas e as suítes homologadas na Etapa L **[declarado]**. A tabela de hashes
da Etapa L permanece como registro histórico da rodada em que foi escrita; esta é a linha de base depois
de M. Lista completa em `.workspace/tmp/m/hashes-pos-m.txt` (formato `caminho|bytes|sha16|mtime`)
**[medido]**.

## Errata do relatório do item

O resumo enviado ao TaskFlow para T-015 abre com "**Pré-condições (1/1 conferidas)**" —
refugo de digitação: o corpo do mesmo parágrafo lista **as cinco** (P1–P5), e a tabela §1 deste
arquivo é a fonte correta. O ledger interno do plugin não é editável por mim, então a correção fica
registrada aqui **[declarado]**.

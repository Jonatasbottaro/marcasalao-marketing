# K.7 — Hardening final do Q06-F01 (T-008)

Missão: MKT-FINAL-00B. Etapa K.7. Sessão `30051992-5fc6-4e1f-918b-e375f352f681`.
AttemptId TaskFlow: `0c4714d6-e135-4570-9390-7876a3482041`.

Rótulos de evidência usados neste documento: **[medido]** = executado nesta sessão e lido no
resultado; **[lido]** = verificado no código-fonte; **[declarado]** = afirmação do autor do
artefato ou do driver; **[deduzido]** = inferência a partir de medições; **[não comprovado]** =
cenário não exercitado, nunca aprovado.

---

## 1. Escopo e autorização

Instrução da etapa: preservar `measured_snapshot`, `confront_declared`, `measuredState`,
`declaredUnverified`, `stamp_state_released` e a idempotência por `eventId`; auditar os dez
pontos; garantir que `declaredUnverified` nunca conte como fato medido nem como aprovação
contratual; verificar e corrigir consumidores do histórico; não alterar retrospectivamente o
histórico bruto.

Autorização aplicada: §3, itens 1, 2, 3, 6 e 9 da MKT-FINAL-00B (correção do harness de testes,
correção de classificação, correção de códigos de saída, criação de testes de regressão do
próprio runner, e correções delimitadas do mecanismo portátil quando necessárias para resolver
defeitos provados). Nenhuma proteção existente foi enfraquecida: as cinco correções aplicadas
só acrescentam recusas, sinais e campos.

Fora do escopo autorizado e por isso **não** executado: push, merge na main, abertura de PR,
alteração da main, exclusão de branches/worktrees, novas automações, deploy, publicação,
alteração de allowlists, render comercial, consumo de APIs pagas.

---

## 2. O que foi preservado

Todos os mecanismos nomeados pela instrução continuam presentes e funcionando no driver D
**[medido]**:

| Mecanismo | Onde | Estado após K.7 |
| --- | --- | --- |
| `measured_snapshot` | `qoder_continuity.py` | preservado; **corrigido** para não fabricar estado medido |
| `confront_declared` | `qoder_continuity.py` | preservado, sem alteração |
| `measuredState` | `cmd_history_append` | preservado; agora também exposto na leitura |
| `declaredUnverified` | `cmd_history_append` | preservado; agora também exposto na leitura |
| `stamp_state_released` | `cmd_lock_release` | preservado, sem alteração |
| Idempotência por `eventId` | `cmd_history_append` | preservada (k7_17 verde) |

Histórico bruto: **[medido]** `test_k7_18_leituras_nao_alteram_historico_bruto` prova que
`history-read`, `history-read --contract`, `history-verify`, `closure-status`, `state-read` e
`lock-status` não alteram o sha256 de `RUN-HISTORY.jsonl`. Nenhuma correção escreve no
histórico: a única escrita continua sendo o append de `cmd_history_append`.

---

## 3. Método

1. Leitura do código de D (blocos de `measured_snapshot`, `confront_declared`,
   `declared_unverified`, `measured_payload`, `state_distinction`, `cmd_history_append`,
   `cmd_history_verify`, `cmd_history_read`, `cmd_closure_status`, `classify_history_row`,
   `validate_history_event`, `cmd_lock_release`, `stamp_state_released`, `cmd_state_write`,
   `validate_state`, `atomic_write`, `read_lock`, `read_json`, `main`, `guarded`).
2. Medição de **84 cenários** contra o driver D pré-correção, cobrindo os dez pontos, os
   consumidores do histórico e uma linha de base do driver ativo A
   (`.workspace/logs/mkt-final-00/k7-medicao.json`).
3. Medição complementar de **3 cenários** que a primeira montagem não exercitou corretamente
   (`.workspace/logs/mkt-final-00/k7-medicao-complementar.json`).
4. TDD: suíte permanente escrita **antes** de qualquer correção, executada contra o D
   pré-correção (12 falhas em 18 testes), depois corrigida, depois verde.
5. Prova de mutação de **7 mutações**, uma por correção.
6. Não regressão das 8 suítes do worktree `f00c`.
7. Reexecução dos 84 cenários contra o D corrigido e diff campo a campo.

Total de medições distintas desta etapa: **87 cenários** + 18 testes × 4 execuções (vermelha
D, verde D, vermelha A, mutação) + 8 suítes de não regressão.

---

## 4. Os dez pontos auditados

| # | Ponto | Resultado | Veredito |
| --- | --- | --- | --- |
| P1 | Contradição declarado × medido | 2 de N afirmações confrontadas | **parcial — defeito de cobertura registrado** |
| P2 | Estado desconhecido | fabricava estado medido a partir de arquivo ilegível | **defeito provado — corrigido** |
| P3 | Mudança de estado entre medição e append | janela existe; corrida não reproduzida | **não comprovado** |
| P4 | Evento duplicado | idempotente; divergência de evidência detectável | **conforme** |
| P5 | Reuso de `eventId` com payload diferente | recusado em todos os casos | **conforme** |
| P6 | Evento final sem evidência válida | 11 de 13 recusados; 1 derruba o driver | **defeito provado — corrigido** |
| P7 | Liberação por proprietário incorreto | recusada; posse comparada só por `runId` | **conforme com limitação** |
| P8 | Checkpoint persistido antes da liberação | carimbo pode ser apagado por checkpoint posterior | **defeito provado — não corrigido** |
| P9 | Falha após liberação | liberação não atômica; carimbo irreparável | **defeito provado — não corrigido (sinalizado)** |
| P10 | Recuperação após interrupção | 1 estágio contraditório; 1 fechamento sem sinal | **defeito provado — corrigido** |

### P1 — contradição declarado × medido

**[medido]** A contradição funciona nas duas afirmações que o mecanismo escolheu confrontar:

| Cenário | Declaração | Medição | Resultado |
| --- | --- | --- | --- |
| p1a | `result=CIRCUIT_OPEN` | circuito `CLOSED` | recusado, `resultado-contradiz-circuito-medido`, 0 linhas |
| p1b | `result=CIRCUIT_OPEN` | circuito `OPEN` | anexado, `declaredUnverified=[]` |
| p1c | `result=CIRCUIT_OPEN` | `BLOCKERS.json` ausente | anexado, `declaredUnverified=["circuit"]` |
| p1d | `lockReleased=true` | trava presente | recusado, `liberacao-contradiz-trava-medida`, 0 linhas |
| p1e | `lockReleased=false` | trava ausente | recusado, `liberacao-contradiz-trava-medida`, 0 linhas |
| p1f | `lockReleased=false` | trava presente | anexado |
| p1g | `lockReleased=true` | trava ausente | anexado |

**[medido]** Cobertura do confronto é parcial, e isso é registrado como defeito de cobertura,
não como conformidade:

- p1h (`lockReleased` ausente) e p1i (`lockReleased="false"`, string): **anexados sem confronto
  e sem marcação**. `measuredState.distincao.intencaoDeLiberacao` fica `None`; `declaredUnverified`
  fica `[]`.
- p1j (`result=COMPLETED` com circuito `OPEN` e bloqueio aberto), p1k (`result=BLOCKED` sem
  nenhum bloqueio no disco), p1l (`result=VALIDATED` com circuito `OPEN`), p1m
  (`result=NO_ELIGIBLE_WORK` com circuito `OPEN`): **todos anexados**. Nenhum resultado além de
  `CIRCUIT_OPEN` é confrontado com o circuito ou com os bloqueios.

**[lido]** `confront_declared` só trata `result == "CIRCUIT_OPEN"` e `lockReleased` booleano.
Não existe lista declarada de quais afirmações são confrontáveis, nem recusa para as demais.

### P2 — estado desconhecido

**[medido]** Este é o defeito mais grave da etapa. Antes da correção, `measured_snapshot` usava
`load_blockers`, que devolve `CLOSED` por omissão para não travar quem só quer ler. O próprio
docstring de `measured_snapshot` afirmava que a ausência do arquivo era preservada como
desconhecimento — mas só a ausência era:

| Cenário | `BLOCKERS.json` | `measuredState.circuit` medido (antes) | Consequência (antes) |
| --- | --- | --- | --- |
| p2a | corrompido | `CLOSED` / `BLOCKERS.json` | `CIRCUIT_OPEN` **recusado** por "contradição" contra uma medição inventada |
| p2b | corrompido | `CLOSED` / `BLOCKERS.json` | fato falso `CLOSED` gravado no histórico |
| p2c | válido, sem chave `circuit` | `CLOSED` / `BLOCKERS.json` | fato falso `CLOSED` gravado no histórico |
| p2d | `circuit.state="BANANA"` | `BANANA` / `BLOCKERS.json` | estado fora do enum gravado como medição |
| p2e | `circuit.state="BANANA"` | `BANANA` / `BLOCKERS.json` | `CIRCUIT_OPEN` **recusado** por "contradição" |

**[medido]** A trava, ao contrário, é sempre determinável: p2f (trava malformada +
`lockReleased=true`) e p2h (`RUN.lock` sendo um diretório, ilegível) foram **recusados**; p2g
(trava malformada + `lockReleased=false`) foi anexado, coerente com `present=true`.

**Correção aplicada** (ver §6, C-1). Depois dela: p2a e p2e passam a ser anexados com
`declaredUnverified=["circuit"]`; p2b, p2c, p2d, p2e passam a medir `DESCONHECIDO` com
`source` `corrompido`, `sem-circuit` e `estado-fora-do-enum`.

### P3 — mudança de estado entre medição e append

**[lido]** `cmd_history_append` lê as linhas, mede, confronta e só então escreve. `history-append`
**não** está sob `@guarded`: apenas `lock-acquire`, `lock-heartbeat` e `lock-release` tomam o
guard (medido: p3a). Entre `measured_snapshot` e o `open(..., "a")` existe janela sem exclusão
mútua, e `measuredAtUtc` é carimbado na montagem do payload, não no instante da medição.

**[não comprovado]** A corrida **não** foi reproduzida: 20 pares concorrentes com o mesmo
`eventId` e payload idêntico → 0 casos com duas linhas, 0 casos com ambos anexados; 20 pares com
o mesmo `eventId` e payload divergente → 0 casos com duas linhas. A janela existe por leitura de
código; a exploração prática não foi demonstrada, e por isso **não** é declarada segura nem
declarada vulnerável.

### P4 — evento duplicado

**[medido]** Idempotência conforme:

- p4a: mesmo `eventId` + mesmo payload autoral → segundo retorna `DUPLICATE_IGNORED`, rc 0,
  1 linha.
- p4c: duplicado de evento `intermediate` → `DUPLICATE_IGNORED`, 1 linha.
- p4d: mesmo `eventId`, `runId` diferente → recusado, `evento-duplicado-divergente`, 1 linha.
- p4b: duplicado **depois que a evidência mudou no disco** → `DUPLICATE_IGNORED` (o mecanismo
  não reverifica), mas `history-verify` devolve `EVIDENCE_DIVERGENT` rc 2, com o hash registrado
  `103c1beef608` e o atual `244d79f6a958`. A divergência não fica escondida pela idempotência.

**[lido]** `author_view` compara só o que o autor escreveu: os campos de `MECHANISM_FIELDS`
(`contract`, `appendedAtUtc`, `evidenceSha256`, `measuredState`, `declaredUnverified`) ficam fora
da comparação.

### P5 — reuso de `eventId` com payload diferente

**[medido]** Recusado em todos os casos, com o histórico intacto (1 linha em todos):

| Cenário | Diferença | Resultado |
| --- | --- | --- |
| p5a | `result` diferente | recusado, `evento-duplicado-divergente` |
| p5b (complementar) | lista de evidência diferente, ambos os arquivos existem | recusado, `evento-duplicado-divergente` |
| p5c | difere só em campo do mecanismo (`appendedAtUtc`) | `DUPLICATE_IGNORED` — correto: o mecanismo sobrescreve esse campo |
| p5d | ordem de chaves invertida | `DUPLICATE_IGNORED` — correto: `author_view` ordena as chaves |
| p5e | `eventId` já usado por linha **legada** (sem `schemaVersion`) | recusado, `evento-duplicado-divergente` |
| p5f | `eventId` reutilizado com payload inválido | recusado antes, `campo-obrigatorio-ausente` |

**[medido]** Correção da minha própria medição: a primeira versão de p5b usava um segundo arquivo
de evidência inexistente e por isso era recusada por `evidencia-ausente-no-disco`, sem nunca
chegar à checagem de idempotência. A medição complementar refez o cenário com os dois arquivos
existindo; o resultado é o da tabela.

### P6 — evento final sem evidência válida

**[medido]** 11 de 13 cenários recusados corretamente, com 0 linhas gravadas:

| Cenário | Resultado |
| --- | --- |
| p6a final sem a chave `evidence` | recusado, `evidencia-ausente-em-evento-final` |
| p6b final com `evidence=[]` | recusado, `evidencia-ausente-em-evento-final` |
| p6c evidência ausente no disco | recusado, `evidencia-ausente-no-disco` |
| p6d evidência absoluta fora da raiz | recusado, `evidencia-ausente-no-disco` |
| p6e evidência com `..` | recusado, `evidencia-ausente-no-disco` |
| p6i final sem `taskId` com `result=COMPLETED` | recusado, `taskId-obrigatorio-para: COMPLETED` |
| p6j final sem `verdict` | recusado, `verdict-ausente-em-evento-final` |
| p6k `result` minúsculo `completed` | recusado, `resultado-desconhecido: 'completed' (a grafia maiúscula é a canônica)` |
| p6l `evidenceSha256` declarado divergente | recusado, `evidencia-hash-divergente` |
| p6m final sem `result` | recusado, `resultado-ausente-em-evento-final` |
| p6f `intermediate` sem evidência | **anexado** — por desenho: só eventos finais exigem evidência |
| p6g evidência de arquivo vazio | **anexado** — limitação: o mecanismo não julga conteúdo |
| p6h evidência apontando para um **diretório** | **rc 3, `ERROR`, `PermissionError`** — defeito, corrigido |

**[medido]** p6h era o único caso em que o driver não produzia recusa estruturada: o
`sha256_file` de um diretório levantava `PermissionError`, capturada por `main` e devolvida como
`{"result": "ERROR", "error": "PermissionError"}`. Fail-closed (0 linhas), mas sem motivo
auditável. **Corrigido** (§6, C-2).

### P7 — liberação por proprietário incorreto

**[medido]** A posse é respeitada em todos os casos em que há trava:

| Cenário | Resultado | Trava depois |
| --- | --- | --- |
| p7a dono `RUN-A`, `RUN-B` libera | recusado, `NOT_OWNER`, rc 2 | presente |
| p7b dono `RUN-A`, `RUN-B` faz heartbeat | recusado, `NOT_OWNER`, rc 2 | presente |
| p7c trava malformada, `RUN-B` libera | recusado, `NOT_OWNER`, rc 2 | presente (fail-closed) |
| p7d sem trava, `RUN-B` chama `lock-release` | `NO_LOCK`, rc 0, `verified: true` | ausente — nada foi liberado |
| p7e dono `RUN-A`/`SES-A`, sessão diferente com o mesmo `runId` | **liberado**, rc 0 | ausente |
| p7f dono legítimo, estado do mesmo run | `RELEASED`, `stateStamp.performed: true`, estado `lockReleased: true` | ausente |
| p7g dono legítimo, estado de outro run | `RELEASED`, rc 0, `stateStamp.performed: false`, `reason: estado-de-outro-run` | ausente |

**[medido]** Limitação: p7e mostra que `lock-release` compara apenas `runId`, embora a posse seja
declarada como o par `(sessionId, runId)` — `lock-acquire` recusa o mesmo `runId` com `sessionId`
divergente, mas `lock-release` não recebe `--session-id`. Registrado em §7, F-13.

**[medido]** p7g: quando o estado pertence a outro run, o carimbo não é aplicado, mas o comando
retorna `RELEASED` com rc 0 sem nenhum sinal no `result` — o operador só descobre lendo
`stateStamp`.

### P8 — checkpoint persistido antes da liberação

**[medido]** `state-write` não confronta `lockReleased` com a trava:

| Cenário | Resultado | Estado depois | Trava |
| --- | --- | --- | --- |
| p8a `state-write lockReleased=false` com trava presente, com posse | `WRITTEN` | `false` | presente |
| p8b `state-write lockReleased=false` **depois** da liberação, sem `--lock-root` | `WRITTEN` | `true` → **`false`** | ausente |
| p8c `state-write lockReleased=true` com a trava **presente** | `WRITTEN` | `true` | presente |
| p8d `state-write --lock-root` depois da liberação | recusado, `sem-posse-da-trava` | — | ausente |
| p8e `state-write lockReleased="true"` (string) | `WRITTEN` | `"true"` | presente |

**[medido]** p8b é um defeito provado: **o carimbo de liberação é apagado por um checkpoint
posterior**, e o `CURRENT-STATE.json` volta a afirmar posse que não existe mais — exatamente o
defeito Q05-F24 que `stamp_state_released` foi criado para corrigir. p8c grava uma afirmação
falsa de liberação com a trava presente; p8e mostra que `validate_state` não checa o tipo de
`lockReleased`.

**Não corrigido** (§7, F-2), com mitigação entregue: `closure-status` passou a expor
`estadoSemCarimbo` e o pendente `carimbo-de-liberacao`, de modo que o apagamento deixa de ser
invisível.

### P9 — falha após liberação

**[medido]** A liberação não é atômica e o carimbo pode falhar depois de a trava já ter sido
removida:

| Cenário | Resultado | Carimbo | Trava depois |
| --- | --- | --- | --- |
| p9a liberação sem `CURRENT-STATE.json` | `RELEASED`, rc 0 | `performed: false`, `reason: absent` | ausente |
| p9b liberação com `CURRENT-STATE.json` inválido | `RELEASED`, rc 0 | `performed: false`, `reason: estado-invalido`, 13 chaves ausentes | ausente |
| p9c liberação com estado de outro run | `RELEASED`, rc 0 | `performed: false`, `reason: estado-de-outro-run` | ausente |
| p9d injeção: `CURRENT-STATE.json.prev` é um diretório | **rc 3, `ERROR`, `PermissionError`** | — | **ausente** |
| p9e retentativa de `lock-release` | `NO_LOCK`, rc 0, **sem chave `stateStamp`** | — | ausente |

**[medido]** p9d é a prova mais forte: `atomic_write` copia o `.prev` **fora** do bloco `try`, de
modo que a exceção escapa; `cmd_lock_release` já tinha feito `os.unlink(lock_path)`; o resultado
é uma trava removida, um estado que ainda afirma posse e um `ERROR` genérico.

**[medido]** p9e prova que **não existe caminho de reparo**: o ramo `NO_LOCK` de
`cmd_lock_release` retorna antes de chamar `stamp_state_released`, e `stamp_state_released` tem
um único ponto de chamada (medido: 1 ocorrência em todo o driver). Um carimbo que falhou nunca
mais é aplicado por comando algum.

**Não corrigido** (§7, F-3), com mitigação entregue: `closure-status` nomeia o pendente.

### P10 — recuperação após interrupção

**[medido]** Os estágios nomeados funcionam:

| Cenário | Situação | Resultado | `pending` |
| --- | --- | --- | --- |
| p10a | trava, sem estado, sem evento final | `IN_PROGRESS` | `checkpoint-de-estado`, `evento-final-no-historico`, `lock-release` |
| p10b | trava + estado, sem evento final | `PARTIAL_CLOSURE`, stage `estado-escrito-sem-evento-final` | `evento-final-no-historico`, `lock-release` |
| p10c | trava + estado + evento final do mesmo run | `AWAITING_LOCK_RELEASE` | `lock-release` |
| p10d | sem trava, sem evento final | `NO_LOCK` | `[]` |
| p10e | sem trava + evento final | `CLOSED` | `[]` |
| p10f | trava + evento final do `RUN-A` + estado do `RUN-Z` | `PARTIAL_CLOSURE`, stage **`estado-escrito-sem-evento-final`** | `evento-final-no-historico`, `lock-release` |
| p10g | interrupção entre `unlink` e carimbo | `CLOSED` | `[]`, com estado `lockReleased: false` |
| p10h | tentativa de reparo por `lock-release` | `NO_LOCK`, sem `stateStamp` | estado segue `false` |
| p10i | estado corrompido com `.prev` válido | `UNRECOVERABLE`, rc 2 | — |

**[medido]** Dois defeitos provados:

- p10f: o próprio `closure-status` informava `finalEvent: true` e, na mesma resposta, o stage
  `estado-escrito-sem-evento-final` com `evento-final-no-historico` no `pending`. O estágio
  contradizia o campo ao lado. **Corrigido** (§6, C-4).
- p10g: o estado sem carimbo ficava invisível — `CLOSED` com `pending: []`. **Corrigido** (§6,
  C-5).

**[medido]** p10i revelou que o **primeiro** `state-write` não cria `.prev` (`atomic_write` só
copia quando o arquivo já existe), então a corrupção do primeiro estado é irrecoverável.
Registrado em §7, F-10.

**[medido]** A recuperação do evento final é idempotente: reappend do mesmo `eventId` devolve
`DUPLICATE_IGNORED` (k7_17), então um run interrompido pode refazer o fechamento sem duplicar.

---

## 5. Consumidores do histórico

**[medido]** Inventário de quem lê o histórico no driver D: `cmd_history_append` (idempotência),
`cmd_history_verify`, `cmd_closure_status`, `cmd_history_read` (bruto e `--contract` via
`classify_history_row`), `validate_history_event`. O runner `tools/continuity_runner.py` tem
**0 ocorrências** de `history`, `HISTORY`, `eventId`, `declaredUnverified` ou `measuredState`
(medido, c6): **não é consumidor**.

| # | Consumidor | Comportamento medido antes da correção | Veredito |
| --- | --- | --- | --- |
| c1 | `classify_history_row` / `history-read --contract` | linha classificada **sem** `declaredUnverified` e **sem** `measuredState`; `missingRequired: []` | **defeito — corrigido** |
| c2 | `history-read` bruto | preserva `declaredUnverified` e `measuredState` | conforme |
| c3 | `history-verify` | `OK`, `naoVerificaveis: []`, `comparados: 1`; `naoVerificaveis` só cobre hash ausente, não declaração não confrontada | conforme no seu escopo; limitação registrada |
| c4 | `closure-status` | `CLOSED`, `pending: []`, **nenhuma menção** a `declaredUnverified` | **defeito — corrigido** |
| c5 | contagem no driver | `declaredUnverified` aparece 5×, nenhuma em `classify_history_row`, `cmd_closure_status` ou `cmd_history_verify` | confirmado |
| c6 | runner | 0 ocorrências | não é consumidor |

**[medido]** c1 é o caso de aprovação falsa por omissão: uma linha com `result=CIRCUIT_OPEN` cuja
declaração o mecanismo **não** conseguiu confrontar (`declaredUnverified: ["circuit"]`) era
apresentada pelo adaptador oficial de leitura como `contract: qoder-foundation/history@2` com
`missingRequired: []`, indistinguível de uma linha plenamente confrontada. O adaptador existe
justamente para que o legado não vire `None` silencioso, e apagava o campo que diz "isto não foi
medido".

**[medido]** c4 é o segundo caso: o veredito de fechamento `CLOSED` não carregava nenhuma
informação sobre a declaração não confrontada do último evento.

---

## 6. Defeitos provados e corrigidos

Cinco correções, todas delimitadas, todas sem enfraquecer proteção. Ciclo TDD em cada uma:
teste escrito antes, vermelho medido, correção mínima, verde medido, mutação detectada.

### C-1 — `measured_snapshot` não fabrica estado medido

Defeito provado por p2a–p2e (§4, P2). Correção: `measured_snapshot` passou a classificar o
`BLOCKERS.json` em vez de aceitar os omissos de `load_blockers`:

| Situação | `state` | `source` |
| --- | --- | --- |
| arquivo ausente | `DESCONHECIDO` | `ausente` |
| ilegível, ou JSON que não é objeto | `DESCONHECIDO` | `corrompido` |
| JSON válido sem `circuit` objeto | `DESCONHECIDO` | `sem-circuit` |
| `circuit.state` fora de `CIRCUIT_STATES` | `DESCONHECIDO` | `estado-fora-do-enum`, com `registrado` preservado |
| `circuit.state` em `("OPEN", "CLOSED")` | o valor | `BLOCKERS.json` |

`confront_declared` já tratava `DESCONHECIDO` como não contraditório e `declared_unverified` já
marcava `circuit`; por isso a correção só precisou tornar a medição honesta. Nova constante
`CIRCUIT_STATES = ("OPEN", "CLOSED")`.

Efeito medido: p2a e p2e deixam de ser recusados por uma medição inventada e passam a ser
anexados com `declaredUnverified: ["circuit"]`; p2b, p2c, p2d, p2e deixam de gravar `CLOSED` ou
`BANANA` como fato.

### C-2 — evidência que não é arquivo regular é recusada

Defeito provado por p6h. Correção: em `validate_history_event`, depois de resolvido o caminho, a
referência só é hasheada se `os.path.isfile`; caso contrário entra em `naoArquivo` e produz o
problema `evidencia-nao-e-arquivo`. O veredito passou a devolver também `naoArquivo`.

Efeito medido: p6h passa de `rc 3 ERROR PermissionError` para `rc 2 REFUSED` com
`reasons: ["evidencia-nao-e-arquivo"]`, 0 linhas.

### C-3 — `classify_history_row` expõe os campos do mecanismo

Defeito provado por c1. Correção: o adaptador passou a devolver `declaredUnverified` e
`measuredState`; `history-read --contract` passou a devolver o agregado `naoConfrontadas`
(linhas com `declaredUnverified` não vazio).

Efeito medido: c1 passa de `expoeDeclaredUnverified: false` / `expoeMeasuredState: false` para
`true` / `true`.

### C-4 — `closure-status` não afirma evento final inexistente

Defeito provado por p10f. Correção: novo ramo `elif last_final` — quando o evento final existe e
o estado pertence a outro run, o estágio é `estado-de-outro-run` e o `pending` é apenas
`["lock-release"]`.

Efeito medido: p10f passa de `stage: estado-escrito-sem-evento-final` /
`pending: ["evento-final-no-historico", "lock-release"]` para `stage: estado-de-outro-run` /
`pending: ["lock-release"]`, com `finalEvent: true` nos dois casos.

### C-5 — `closure-status` sinaliza estado sem carimbo e expõe `declaredUnverified`

Defeitos provados por p10g e c4. Correção: a saída passou a incluir `declaredUnverified` e
`naoConfrontado` do último evento, e `estadoSemCarimbo` — verdadeiro apenas quando **não** há
trava e o estado existe com `lockReleased` diferente de `true`. Nesse caso o `pending` do ramo
sem trava ganha `carimbo-de-liberacao`.

`estadoSemCarimbo` só é sinalizado sem trava: com a trava presente, `lockReleased: false` é o
estado normal e sinalizar seria ruído.

Efeito medido: p10g e p9f passam de `pending: []` para `pending: ["carimbo-de-liberacao"]`;
c4 passa a mencionar `declaredUnverified`.

### Ciclo vermelho → verde

**[medido]** Suíte `tools/tests/test_qoder_continuity_q06f01.py` (18 testes, 13.119 B). Hash no
momento do ciclo vermelho→verde: sha256 `a315c1b717378e0f9b0ee0c6778a7fafd688410ea295cda5823ec3316b46c939`.
Hash atual, após a correção de docstring registrada na §12.1:
`354d8bdd335cc5857c9e1563a4e0e018aeb848227daa6941adae275c13252833` (mesmo tamanho, 13.119 B):

- Contra o D pré-correção: `Ran 18 tests`, `FAILED (failures=12)`
  (`.workspace/logs/mkt-final-00/evidencia-k7-suite-vermelha.txt`).
  Falhas: k7_01, k7_02, k7_03, k7_04 (medição), k7_08 (evidência diretório), k7_10, k7_11, k7_12,
  k7_13 (consumidores), k7_14, k7_15, k7_16 (closure-status).
  Passaram desde o início: k7_05, k7_06, k7_07, k7_09, k7_17, k7_18 — as não regressões.
- Contra o D corrigido: `Ran 18 tests`, `OK`
  (`.workspace/logs/mkt-final-00/evidencia-k7-suite-D.txt`).

### Prova de mutação

**[medido]** 7 mutações, uma por ramo corrigido (`.workspace/logs/mkt-final-00/k7-mutacao.json`):

| Mutação | Falhas na suíte | Detectada |
| --- | --- | --- |
| M1 `measured_snapshot` aceita estado fora do enum | 1 | sim |
| M1b `measured_snapshot` mede arquivo ilegível como fato | 4 | sim |
| M1c `measured_snapshot` mede JSON sem `circuit` como fato | 1 | sim |
| M2 evidência sem checagem `isfile` | 1 | sim |
| M3 `classify_history_row` sem os campos do mecanismo | 2 | sim |
| M4 `closure-status` sem o ramo `estado-de-outro-run` | 1 | sim |
| M5 `closure-status` sem `estadoSemCarimbo` | 1 | sim |

`todasDetectadas: true`, `todasRestauradas: true` (sha256 do driver idêntico após cada
restauração), `suiteVerdeDepois: true`.

**[medido]** Um mutante equivalente foi encontrado e tratado: a primeira versão de M1b removia
`not r.get("ok") or` e produzia **0 falhas**, porque `read_json` que falha não devolve `data` e o
`isinstance` seguinte já cobria o caso. A guarda redundante foi **removida** do driver (o código
ficou mais simples e a prova passou a ser significativa), e M1b foi reancorada para remover o
`isinstance`. Esta é uma correção de código, não apenas de teste.

---

## 7. Defeitos provados e não corrigidos

Todos medidos nesta etapa. Nenhum foi corrigido porque a correção muda contrato fora do escopo
autorizado, ou porque depende de decisão do titular. Cada um tem mitigação ou registro.

| # | Defeito | Evidência | Por que não foi corrigido |
| --- | --- | --- | --- |
| F-2 | `state-write` não confronta `lockReleased` com a trava: p8b apaga o carimbo de liberação, p8c declara liberação com trava presente, p8e aceita string | p8b, p8c, p8e | `state-write` é contrato de checkpoint usado pelas suítes homologadas (42 casos, contabilidade J-09) com `lockReleased` fixado pelo autor. Confrontar exige decidir se um checkpoint pode declarar posse que o mecanismo não mede. **Mitigação entregue**: `closure-status` sinaliza `estadoSemCarimbo`. |
| F-3 | `lock-release` não é atômico: `os.unlink` precede o carimbo; `atomic_write` copia o `.prev` fora do `try`; falha devolve `ERROR` rc 3 com a trava já removida; o ramo `NO_LOCK` não tenta o carimbo, logo **não há reparo** | p9d, p9e, p9f | Tornar a liberação transacional ou reordenar `unlink`/carimbo muda o contrato de `lock-release` e o significado de `stateStamp`. **Mitigação entregue**: `closure-status` nomeia o pendente `carimbo-de-liberacao`. |
| F-8 | `lockReleased` ausente (p1h) ou não booleano (p1i) escapa do confronto e **não** entra em `declaredUnverified` | p1h, p1i | Testes homologados (contabilidade J-01, J-13) afirmam `declaredUnverified == []` para eventos sem `lockReleased`; marcar ausências mudaria o contrato. **Mitigação entregue**: `measuredState.distincao.intencaoDeLiberacao = None` agora é visível em `classify_history_row`. |
| F-9 | As outras cinco chamadas de `root_file_exists` (`evidence-record`, `attest-write`, `breaker-close`, `backlog-transition`, `verify_attestation`) continuam aceitando diretório e podem derrubar o driver em `ERROR PermissionError` no `sha256_file` | [lido] + p6h como caso equivalente no histórico | Fora do escopo do K.7: não são consumidores do histórico. Registrado para backlog. |
| F-10 | O primeiro `state-write` não cria `.prev` (`atomic_write` só copia quando o arquivo já existe), então a corrupção do primeiro estado é `UNRECOVERABLE` | p10i | Mudar `atomic_write` para sempre criar `.prev` altera o comportamento de todos os comandos que o usam. |
| F-11 | `measuredState.lock` registra apenas `present`; descarta `contractProblems` e `error` de `read_lock`. Uma linha anexada com a trava corrompida é indistinguível de uma com trava saudável | p2f, p2g, p2h + [lido] | Mudar o shape de `measuredState.lock` afeta asserções homologadas (`ms["lock"]["present"]` em J-01 e J-13). |
| F-12 | Só duas afirmações autorais são confrontadas. `COMPLETED`, `VALIDATED`, `BLOCKED` e `NO_ELIGIBLE_WORK` nunca são confrontados com circuito ou bloqueios | p1j, p1k, p1l, p1m | Confrontar esses resultados exige definir qual medição os sustenta — decisão de contrato do titular. |
| F-13 | `lock-release` compara apenas `runId`, embora a posse seja declarada como `(sessionId, runId)` | p7e | `lock-release` não tem `--session-id`; adicionar o argumento muda a CLI. |
| F-14 | Evidência de arquivo vazio é aceita como prova de evento final | p6g | O mecanismo não pode julgar conteúdo; exigir tamanho mínimo é decisão de contrato. |
| F-15 | Evento `intermediate` não exige evidência | p6f | Por desenho: só eventos finais exigem evidência. |

---

## 8. Não regressão

**[medido]** 8 suítes do worktree `f00c` contra o driver D corrigido:

| Suíte | Testes | Resultado |
| --- | --- | --- |
| `test_qoder_continuity.py` | 42 | OK (skipped=1) |
| `test_qoder_continuity_plano_de_controle.py` | 30 | OK |
| `test_qoder_continuity_confinamento.py` | 18 | OK (skipped=2) |
| `test_qoder_continuity_contabilidade.py` | 14 | OK |
| `test_qoder_continuity_worktree.py` | 11 | OK (skipped=1) |
| `test_qoder_continuity_q06f01.py` | 18 | OK |
| `test_continuity_runner.py` | 10 | OK |
| `test_continuity_runner_modos.py` | 11 | OK |

**Total: 154 testes, 0 falhas, 0 erros, 4 skips.** Os 4 skips são os mesmos de K.6: CTX-19
(baseline ausente, 1), W09 (symlink, 1) e os dois cenários de symlink do confinamento (2). A
contagem subiu de 136 para 154 exatamente pelos 18 testes novos.

**[medido]** Não regressão no nível da medição, não apenas da suíte: os 84 cenários de
`k7-medicao.json` foram reexecutados contra o D corrigido e comparados campo a campo
(`k7-medicao-antes.json` × `k7-medicao-depois.json`). **74 cenários idênticos** nos campos
comparados (`rc`, `result`, `reason`, `reasons`, `problems`, `error`, `linhas`, `circuitoMedido`,
`circuitoFonte`, `declaredUnverified`, `intencao`, `pending`, `stage`, `estadoLockReleased`,
`temStateStamp`, `stateStamp`, `expoeDeclaredUnverified`, `expoeMeasuredState`,
`linhaClassificada`, `mencadoDeclaredUnverified`). **10 cenários mudaram**, e todos são
consequência direta de uma das cinco correções:

| Cenário | Mudança | Correção |
| --- | --- | --- |
| p2a | recusado → anexado; `CLOSED` → `DESCONHECIDO`; `declaredUnverified: ["circuit"]` | C-1 |
| p2b | `CLOSED`/`BLOCKERS.json` → `DESCONHECIDO`/`corrompido` | C-1 |
| p2c | `CLOSED`/`BLOCKERS.json` → `DESCONHECIDO`/`sem-circuit` | C-1 |
| p2d | `BANANA`/`BLOCKERS.json` → `DESCONHECIDO`/`estado-fora-do-enum` | C-1 |
| p2e | recusado → anexado; `BANANA` → `DESCONHECIDO` | C-1 |
| p6h | `rc 3 ERROR PermissionError` → `rc 2 REFUSED evidencia-nao-e-arquivo` | C-2 |
| c1 | `expoeDeclaredUnverified` e `expoeMeasuredState`: `false` → `true` | C-3 |
| p10f | stage `estado-escrito-sem-evento-final` → `estado-de-outro-run`; `pending` sem `evento-final-no-historico` | C-4 |
| p9f | `pending: []` → `["carimbo-de-liberacao"]` | C-5 |
| p10g | `pending: []` → `["carimbo-de-liberacao"]` | C-5 |

---

## 9. Prova vermelha contra o driver ativo A

**[medido]** A suíte K.7 rodada com `QODER_CTX_ALVO` apontando para o driver de produção
`.workspace/logs/qoder-foundation/continuity/qf.py`: `Ran 18 tests`, `FAILED (failures=9,
errors=7)` (`.workspace/logs/mkt-final-00/evidencia-k7-suite-A.txt`).

- 7 erros em k7_01 a k7_07: A não produz `measuredState`, `declaredUnverified` nem
  `evidenceSha256` — não tem nenhum dos mecanismos do Q06-F01.
- 9 falhas em k7_08 e k7_10 a k7_17.
- Passam apenas k7_09 (evidência de arquivo comum é aceita) e k7_18 (leituras não alteram o
  histórico) — trivialmente verdadeiros em A.

**[medido]** Linha de base de A medida diretamente (cenários a1–a4):

| Cenário | A |
| --- | --- |
| a1 `CIRCUIT_OPEN` sem circuito aberto | **anexado**, 1 linha — sem confronto |
| a2 mesmo `eventId` anexado de novo | **anexado**, 2 linhas — sem idempotência |
| a3 JSON arbitrário sem `schemaVersion` | **anexado**, 3 linhas — sem validação |
| a4 `lock-release` com estado do mesmo run | `RELEASED`, estado segue `lockReleased: false`, **sem `stateStamp`** |

Conclusão: **a produção continua sem nenhuma das proteções do Q06-F01**. As correções desta
etapa só passam a valer depois da Etapa M (migração controlada do driver ativo), que é decisão
do titular.

---

## 10. Não comprovado

Nenhum item abaixo foi aprovado; todos permanecem abertos.

1. **[não comprovado]** Corrida de `history-append` (P3): a janela existe por leitura de código,
   mas não foi reproduzida em 40 pares concorrentes. Não é declarada segura.
2. **[não comprovado]** `measuredState.circuit.registrado` com valor JSON que não é string
   (objeto, lista, número): medido apenas com a string `"BANANA"`.
3. **[não comprovado]** Efeito das correções em uma estação sem privilégio de symlink: a estação
   `ESCRITORIO` não consegue criar symlink (`WinError 1314`), então os dois cenários de symlink
   do confinamento seguem pulados (herdado de K.6).
4. **[não comprovado]** Comportamento de `atomic_write` com `.prev` ilegível por outro motivo que
   não um diretório (permissão de arquivo, disco cheio): apenas a injeção por diretório foi
   medida.
5. **[não comprovado]** CTX-19 (baseline ausente na suíte de 42 casos): segue omitido, 1 skip.

---

## 11. Ressalvas

- **R1** — `history-append` não toma o guard de exclusão mútua. A janela entre medição e append
  existe e não foi reproduzida. Se uma etapa futura quiser fechá-la, o caminho é incluir
  `history-append` no `@guarded` — o que muda o comportamento sob concorrência de `lock-*` e
  precisa de medição própria.
- **R2** — A estação de produção usa A, não D. Nenhuma das cinco correções está em vigor na
  automação. A Etapa M é decisão do titular.
- **R3** — `k7-medicao.json` (84 cenários) foi medido contra o D pré-correção e está preservado
  como `k7-medicao-antes.json`; a reexecução está em `k7-medicao-depois.json`. O arquivo
  `k7-medicao.json` foi sobrescrito pela última execução.
- **R4** — O driver D mudou de sha256 nesta etapa: de
  `96181999300c0e7cc4b0768a921f055ac4d03e1d6e63f94c0078adcd329993c9` para
  `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` (101.477 B). Os
  artefatos de K.3 e K.4 citam shas anteriores a K.5 — a ressalva R5 de K.5 agora cobre também
  K.7.
- **R5** — `declaredUnverified` continua sendo `[]` para eventos sem `lockReleased` (F-8). Um
  evento que omite a declaração de liberação não é confrontado nem marcado; a única evidência é
  `measuredState.distincao.intencaoDeLiberacao = None`, que só passou a ser visível na leitura
  por causa de C-3.
- **R6** — A medição dos 84 cenários usa fixtures sintéticas dentro de
  `<RAIZ>/.workspace/tmp/mkt-final-00/k7/`. Nenhum arquivo do projeto real foi tocado; a
  medição complementar usa `k7b/`.
- **R7** — F-9 (as outras cinco chamadas de `root_file_exists`) é um defeito latente do mesmo
  tipo do corrigido em C-2, fora do escopo do histórico. Não foi medido individualmente.

---

## 12. Artefatos

Todos sob `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

| Arquivo | Bytes | sha256 (16 hex) | Papel |
| --- | --- | --- | --- |
| `.workspace/logs/mkt-final-00/K7-HARDENING-Q06-F01.md` | este | — | artefato da etapa |
| `.workspace/logs/mkt-final-00/k7-medicao-antes.json` | 42.781 | `d0e7be33cfdd8887` | 84 cenários contra o D pré-correção |
| `.workspace/logs/mkt-final-00/k7-medicao-depois.json` | — | — | 84 cenários contra o D corrigido |
| `.workspace/logs/mkt-final-00/k7-medicao-complementar.json` | 1.267 | `a2d250b3fae31b96` | 3 cenários complementares |
| `.workspace/logs/mkt-final-00/k7-mutacao.json` | 3.203 | `70b120aecc28f224` | 7 mutações |
| `.workspace/logs/mkt-final-00/evidencia-k7-suite-vermelha.txt` | 18.017 | `0587db832f745307` | suíte contra D pré-correção: 12 falhas |
| `.workspace/logs/mkt-final-00/evidencia-k7-suite-D.txt` | 3.429 | `fdecad1f7dcc84ce` | suíte contra D corrigido: OK |
| `.workspace/logs/mkt-final-00/evidencia-k7-suite-A.txt` | 15.294 | `0eebeb255679c3d9` | suíte contra A: 9 falhas + 7 erros |
| `.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_q06f01.py` | 13.119 | `a315c1b717378e0f9b0ee0c6778a7fafd688410ea295cda5823ec3316b46c939` → `354d8bdd335cc5857c9e1563a4e0e018aeb848227daa6941adae275c13252833` | suíte permanente, 18 testes |
| `.workspace/worktrees/f00c/tools/qoder_continuity.py` | 101.477 | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` | driver D corrigido |
| `.workspace/tmp/mkt-final-00/k7-medicao.py` | — | — | descartável |
| `.workspace/tmp/mkt-final-00/k7-medicao-complementar.py` | — | — | descartável |
| `.workspace/tmp/mkt-final-00/k7-mutacao.py` | — | — | descartável |

### 12.1 Correção posterior do docstring da suíte

**[medido]** Na abertura da Etapa K.8, a leitura da suíte mostrou que o docstring afirmava
"`k7_15` prova que todas as leituras são somente-leitura", mas o teste que prova isso é
`test_k7_18_leituras_nao_alteram_historico_bruto`; `k7_15` é
`test_k7_15_closure_status_sinaliza_estado_sem_carimbo`. O docstring foi corrigido para `k7_18`
antes de a matriz K.8 ser executada. A correção tem o mesmo comprimento em bytes, então o
arquivo continua com 13.119 B e nenhum teste mudou: o hash passou de
`a315c1b7…` para `354d8bdd…`. A suíte foi reexecutada dentro da matriz K.8 (grupo D) e o
resultado está registrado lá.

Nenhum arquivo foi criado fora de `<RAIZ>`.

---

## 13. Parecer

**GO COM RESSALVAS** para o encerramento da Etapa K.7.

Critérios da etapa, um a um:

1. **Os 10 pontos auditados com evidência** — cumprido. Cada ponto tem cenário medido, resultado
   e veredito na tabela da §4; 87 medições distintas, todas preservadas em JSON.
2. **Consumidores do histórico respeitam `declaredUnverified`** — cumprido. c1 e c4 foram
   corrigidos (C-3 e C-5) e testados; c2 e c6 já eram conformes; c3 é conforme no seu escopo,
   com limitação registrada. A suíte permanente `k7_10` a `k7_13` fixa o comportamento.
3. **Histórico bruto intacto** — cumprido. `k7_18` prova por sha256 que nenhuma leitura altera
   `RUN-HISTORY.jsonl`; nenhuma correção escreve no histórico; as recusas de P5 e P6 foram
   medidas com contagem de linhas inalterada.
4. **Nenhum caso de aprovação falsa por `declaredUnverified`** — cumprido para os consumidores
   do histórico. Os dois casos medidos (c1 e c4) foram corrigidos. O caso residual é F-8: um
   evento que **omite** `lockReleased` não é confrontado nem marcado — mas isso não é
   `declaredUnverified` contando como fato, e a evidência (`intencaoDeLiberacao: None`) passou a
   ser visível.

Ressalvas que impedem um GO limpo: R1 (janela TOCTOU não reproduzida), R2 (produção ainda em A),
R4 (sha do driver mudou; artefatos anteriores citam shas velhos), R5 (F-8), R7 (F-9 latente).
Os defeitos F-2 e F-3 — os dois mais graves fora do escopo do histórico, ambos com mitigação
entregue — permanecem abertos e são decisão do titular.

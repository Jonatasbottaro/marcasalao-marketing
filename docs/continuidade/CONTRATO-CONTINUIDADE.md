# Contrato de continuidade

> Fonte canônica do comportamento do mecanismo: `tools/qoder_continuity.py` e
> `tools/continuity_runner.py`. Este documento **descreve** o contrato e aponta onde ele nasce no
> código; quando divergir, o código e os schemas vencem e este arquivo é corrigido.
> Nenhum caminho absoluto de máquina, UUID de job, session ID, workspace ID ou credencial aqui —
> ver [INVENTARIO-VERSIONAVEL.md](INVENTARIO-VERSIONAVEL.md).

## 0. Como ler as marcas

- **[lido]** — verificado no texto do módulo versionado, com linha.
- **[medido]** — verificado por execução nesta estação (comando Rodado, saída lida).
- **[declarado]** — asserção do próprio mecanismo ou de documento anterior, não reconfirmada aqui.
- **[deduzido]** — conclusão minha a partir de fatos lidos; nunca usar como prova.

## 1. Escopo e camada

Infraestrutura **auxiliar** da automação de marketing (missões QODER-02/03/04/05). O módulo é
100% stdlib Python, sem subprocess no caminho de resolução de raiz, e roda em Windows e POSIX
**[lido: docstring `tools/qoder_continuity.py:28-42]`**. Consequência prática: o mecanismo funciona
sem o executável `git` no PATH e sem biblioteca de terceiros — inclusive sem `jsonschema`, que
**não** está instalado na estação **[medido: `ModuleNotFoundError`]**.

O driver **não** implementa produto, **não** toca no ledger do plugin TaskFlow, **não** publica,
**não** agenda, **não** consome API paga **[lido: `:22-26]`**.

## 2. Identidade: o que é contrato e o que é estado de estação

| conceito | onde vive | por quê |
| --- | --- | --- |
| nome do repositório remoto | `.git/config` do checkout | portável entre estações |
| raiz do projeto | resolvida em tempo de execução (§3) | o caminho muda de estação, o conteúdo não |
| `sessionId`, `runId`, `attemptId`, `taskId` | arquivos de estado/trava | nascem de uma execução concreta |
| UUID de job do agendador | `control-plane.json` local | o UUID é **daquela** estação **[lido: `:104-107]`** |
| `host` da trava | `RUN.lock` | contém hostname e caminho absoluto **[medido: `host: <hostname> | <caminho>\<checkout>`]** |

Constantes `OLD_AUTOMATION_ID` e `NEW_AUTOMATION_ID` valem `None` no módulo versionado
**[lido: `:106-107]`**. Este é o ponto central da portabilidade: quem precisa de identificador de
automação resolve pelo plano de controle (§4), e **o comando recusa** quando não consegue
**[lido: `:1980-1982]`**. Não existe default embutido para herdar de outra máquina.

## 3. Raiz e confinamento

### 3.1 Resolução da raiz **[lido: `discover_root` `:1704-1749`, `prepare_runtime` `:1994-2021]`**

Precedência:

1. `--raiz <checkout principal>` → `raizSource: "explicito"`, normalizado por `realpath`;
2. omitido → descoberta subindo a partir do CWD procurando `.git`; worktree tem `.git` **arquivo**
   com `gitdir:` e por isso **sobe até o repositório comum** → `raizSource: "git-descoberto"`;
3. `--raiz ""` (vazio explícito) → `ap.error` (argparse, saída não-JSON);
4. nenhum `.git` encontrado → recusa `raiz-nao-resolvida` com `detail` + `hint`, exit 2;
5. raiz resolvida mas inexistente como diretório → recusa `raiz-inexistente`, exit 2.

Contrato importante: a raiz **nunca** é o diretório de trabalho cru. Foi exatamente essa a falha
que produziu estado dentro de worktree (assinatura `WORKTREE_MARKER = "worktrees"` +
`WORKSPACE_MARKER = ".workspace"` em `:89-90`, e `nested_operational_root` em `:1772`).

### 3.2 Confinamento de referência **[lido: `root_file_exists` `:1751-1770]`**

Toda referência a arquivo do projeto é validada dentro de `<raiz>` (ou de um dos roots extras,
tipicamente `--root` de estado). Caminho absoluto externo e `..` em referência relativa são
recusados. Exemplo medido de recusa: `evidence-record` com referência fora da raiz devolve
`evidencia-fora-da-raiz-ou-ausente`, exit 2 **[:1686-1691]**.

### 3.3 `root-audit`

Diagnóstico de caminho: devolve `raiz`, `raizSource`, `root`, `cwd`,
`nestedOperationalTree`, `rootCreated`, `lockPresent`, `controlPlane`. Veredito `REFUSED` quando a
árvore de estado está aninhada dentro da própria worktree, `OK` caso contrário **[:1626-1640]**.
É a checagem a fazer antes de gravar qualquer evidência a partir de uma worktree.

## 4. Plano de controle (contrato de configuração da estação)

### 4.1 Precedência de resolução **[lido: `load_control_plane` `:1939-1954]`**

```
--control-plane  >  $QODER_CONTROL_PLANE  >  <root>/control-plane.json
```

Percorre as candidatas nessa ordem e usa a **primeira que existe**. Arquivo existente mas ilegível
→ `plano-ilegivel: <caminho>` (recusa, não fallback silencioso) **[:1950-1953]**.

### 4.2 Campos obrigatórios por comando **[lido: `CP_REQUIRED` `:111-116]`**

| comando | precisa resolver |
| --- | --- |
| `attest-write` | `old_automation_id` **e** `new_automation_id` |
| `attest-verify` | `old_automation_id` |
| `domain-check` | `old_automation_id` |
| `gate-check` | `old_automation_id` |

Demais comandos funcionam sem plano de controle. A recusa tem forma estável **[lido:
`:2016-2025]`**:

```json
{"result": "REFUSED", "reason": "plano-de-controle-incompleto",
 "problems": ["identificador-nao-resolvido: old_automation_id"],
 "searched": ["<flag>", "$QODER_CONTROL_PLANE", "<root>/control-plane.json"],
 "hint": "Declare o plano da estação em <root>/control-plane.json ou por --control-plane."}
```

`searched` é o que torna a recusa auditável: dá para conferir que o mecanismo olhou nos três
lugares desta estação, em vez de presumir que um UUID de outra máquina fosse válido aqui.

### 4.3 `legacyLocks`

`apply_control_plane` **[:1957-1985]** aceita entradas como par `[path, label]` ou como objeto
`{path, label?}`. Lista ausente → vazio. Lista malformada → `legacyLocks-deveria-ser-lista`;
entrada inválida → `legacyLocks-entrada-invalida: <índice>`. Descartar em silêncio faria o
`domain-check` reportar `CLEAR` sem nunca ter visto a trava do domínio anterior, então plano
malformado **recusa** em vez de degradar.

### 4.4 Schema

`schemas/qoder-foundation-control-plane.schema.json`. Fixture sintética versionada, com
identificadores prefixados `SINTETICO-`: `tools/tests/fixtures/control-plane.sintetico.json`.

## 5. Documentos de estado

Cada documento tem schema JSON (draft-07) na raiz `schemas/` e é validado por
`tools/tests/test_continuity_schemas.py` **contra um sub-validador embutido na própria suíte**
— sem `jsonschema` **[medido: 14/14 OK na estação]**.

| arquivo de estado | schema | escrito por |
| --- | --- | --- |
| `CURRENT-STATE.json` | `qoder-foundation-state.schema.json` | `state-write` |
| `BACKLOG.json` | `qoder-foundation-backlog.schema.json` | `backlog-validate` / transição |
| `BLOCKERS.json` | `qoder-foundation-blockers.schema.json` | `breaker-record` / `breaker-close` |
| `CONTROL-PLANE-ATTESTATION.json` | `qoder-foundation-attestation.schema.json` | `attest-write` |
| `CONTROL-PLANE-ATTESTATION.revoked.json` | `qoder-foundation-attestation-revocation.schema.json` | `attest-revoke` |
| `RUN-HISTORY.jsonl` | `qoder-foundation-history.schema.json` | `history-append` |
| `RUN.lock` (texto, não JSON) | `qoder-foundation-runlock.schema.json` | `lock-acquire` / `lock-heartbeat` |
| `control-plane.json` | `qoder-foundation-control-plane.schema.json` | humano/estação, nunca o driver |

Marcas de schema **[lido: `:56-59`, `:65`, `:96-97]`**:
`qoder-foundation/state@1`, `/backlog@1`, `/blockers@1`, `/runlock@2`, `/history@2`,
`/attestation@1`, `/attestation-revocation@1`.

### 5.1 Timestamps — duas formas, não uma

`utcnow()` **[:180-182]** emite fração de segundo; o `validUntilUtc` da atestação é calculado com
`"%Y-%m-%dT%H:%M:%SZ"` e **não** tem fração **[lido: `:815-819`, medido no exemplar emitido]**. O
contrato portanto distingue:

- `UTC_MS` — `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$` para carimbos que o driver escreve;
- `UTC_PATTERN` — fração opcional, para campos que um autor pode preencher à mão.

Assumir um padrão único produz schema que recusa documento legítimo do próprio driver — defeito
real encontrado e corrigido durante a escrita das schemas **[medido: falha `s09` com
`$.validUntilUtc: '…T19:45:19Z' não casa com o padrão do contrato`]**.

### 5.2 Confinamento de horário

`mtime` local é UTC−3 nesta estação e `find -newermt` compara em horário **local** — confrontar um
rótulo UTC adianta 3 h e devolve vazio falso. Comparar hora como string é ainda pior
(`"22:29:41" > "00:35:00"` é verdadeiro em ordem lexicográfica). Contrato de leitura: **epoch
 sempre**, via `date -u -d … +%s`.

## 6. Backlog

- `STATUSES` **[lido: `:149-160]`**: `pending`, `ready`, `running`, `partial`,
  `awaiting_validation`, `validated`, `blocked`, `needs_human`, `completed`.
- `TRANSITIONS` **[lido: `:162-172]`**:

| de | para |
| --- | --- |
| pending | ready, blocked, needs_human |
| ready | running, blocked, needs_human |
| running | partial, awaiting_validation, blocked, needs_human |
| partial | running, awaiting_validation, blocked, needs_human |
| awaiting_validation | validated, running, blocked, needs_human |
| validated | **completed**, running, blocked |
| blocked | ready, running, needs_human |
| needs_human | ready, blocked |
| completed | *(conjunto vazio — estado terminal)* |

Nenhuma passagem direta `pending → completed`: validação é obrigatória no caminho **[lido:
comentário `:161]`**.

- `AUTH_OK` **[lido: `:174-175]`**: item só é revendável por automação com autorização
  `autonomous`, `mission:qoder03` ou `reopened-by-holder`.
- `backlog-validate` recusa: ID duplicado, dependência ausente, ciclo, item sem critério de aceite,
  item fora de escopo; `backlog-next` é determinístico **[lido: docstring `:19-21]`**.

## 7. Trava de execução (`RUN.lock`)

Sete campos fixos **[lido: `LOCK_FIELDS` `:138-146]`**: `sessionId`, `runId`, `taskId`,
`attemptId`, `startedUtc`, `heartbeatUtc`, `host`. Formato em texto `chave: valor` (não JSON); o
schema correspondente modela exatamente essas sete chaves **[medido: suíte `s12`]**.

- Posse = par `(sessionId, runId)`. `heartbeat` e `release` são condicionados à posse.
  **Implementado em 08/12/2026 (Etapa L):** até aqui os dois comandos comparavam só o `runId`, e
  nenhum dos dois aceitava `--session-id` — como `lock-status` publica o `runId` do dono, qualquer
  sessão conseguia renovar ou apagar a trava de um run vivo (medido: `HEARTBEATED` e `RELEASED`,
  exit 0). A regra estava escrita e não estava no código; agora os dois subcomandos exigem o par e
  recusa sem tocar no arquivo (`tools/tests/test_qoder_continuity_posse.py`, 6 casos; a mesma regra sob
  corrida de processos em `test_qoder_continuity_mutua.py`, MU-05).
- **Divergência conhecida com o mecanismo A:** o driver legado em produção aceita apenas `--run-id` em
  `lock-heartbeat`/`lock-release` **[medido: `qf.py:1334` e `:1336`]** e não foi alterado por esta missão
  — a autorização cobre o mecanismo portável, e mexer no caminho ativo é decisão do titular. Enquanto os
  dois coexistirem, a posse pelo par só é exigida no portável; é a migração (§ver
  [MIGRACAO-E-ROLLBACK.md](MIGRACAO-E-ROLLBACK.md)) que fecha a lacuna no caminho ativo.
- Seções críticas de acquire/heartbeat/release são serializadas por bloqueio de arquivo do SO
  (`RUN.lock.guard`, `GUARD_TIMEOUT_S = 5.0` **[lido: `:297-298]`**). Motivo: cada comando é um
  processo separado; sem exclusão mútua, um heartbeat poderia intercalar com uma reivindicação e
  produzir **dois donos** **[lido: docstring `:21-24]`**. A afirmação deixou de ser só lida:
  8 processos simultâneos sobre a mesma trava dão 1 `ACQUIRED` + 7 `HELD_BY_OTHER`, e o arquivo fica
  com as sete chaves, cada uma uma vez **[medido 08/12, Etapa L]**. Contra um mutante do driver com
  `@guarded` removido de `cmd_lock_acquire` e uma janela de 0,5 s entre avaliar e substituir, dois
  reivindicantes da mesma trava órfã retornam **`['CLAIMED','CLAIMED']`**, o disco fica com **um** dono
  (`runId: RUN-X1`) e a trava do primeiro reivindicante é **substituída sem arquivamento** — a única
  `RUN.lock.orphan-*` carrega o dono anterior (`RUN-ANT`) — e o `RUN.lock.guard` não chega a existir. No
  candidato real, a mesma corrida dá `['CLAIMED','HELD_BY_OTHER']`, dono `RUN-X0`, a órfã de `RUN-ANT`
  preservada e o `RUN.lock.guard` presente **[medido 08/12, `logs/mkt-final-00/l/mutantes-evidencia.log`
  + listagem do diretório de estado]**. É o modo de falha que a suíte
  `test_qoder_continuity_mutua.py` acusa: MU-04 fica **vermelha** contra o mutante
  (`AssertionError: 2 != 1 : {'vereditos': ['CLAIMED', 'CLAIMED']}`, `Ran 5 tests … FAILED (failures=1)`)
  e **verde** contra o candidato (5/5, 4,073 s, exit 0). MU-01/02/03/05 permanecem verdes contra esse
  mutante, porque nelas quem segura o invariante é `O_CREAT|O_EXCL` e a checagem do par, não o guard do
  SO. Contra um segundo mutante — posse revertida ao critério de `runId` sozinho, nas duas pontas
  corrigidas — MU-05 fica vermelha com `['HEARTBEATED']×4` e POS-06 com `'HEARTBEATED' != 'NOT_OWNER'`
  **[medido]**; os dois arquivos voltam a verde com o candidato.
- Reivindicação órfã exige corroborações **[lido: `:20-21]`**; a idade da trava **não** é prova de
  abandono por si só (ver runbook §2).
- `host` embute hostname + caminho absoluto → trava é por construção **estado de estação**, nunca
  documento versionável.

## 8. Checkpoint

- `STATE_KEYS` **[lido: `:958-959]`**: `schema`, `updatedAtUtc`, `ownerSessionId`, `ownerRunId`,
  `branch`, `head`, e demais campos do estado operacional (lista completa no schema).
- Escrita atômica, schema validado, quarentena de arquivo corrompido e preservação da última
  versão válida **[lido: docstring `:25-26]`**.
- `state-write --lock-root <dir>` exige que o payload tenha posse `(sessionId, runId)` da trava
  naquele root **[lido: `:2106]`**. **Sem trava o driver recusa por posse, não por formato** —
  detalhe que já foi confundido com documento inválido **[medido]**.
- `outcome` é enum fechado: `completed | blocked | failed | none | noop` (ou ausente/nulo).
  `in_progress` **não** existe nesse enum **[medido: recusa `outcome-invalido: in_progress`]**.

## 9. Circuit breaker

- `breaker-record --category --task-id --cause --relevant-state --evidence-class
  [--blocking-dep]` **[lido: `:1234-1246]`**.
- Impressão digital (`fingerprint`) é estável: **não** inclui timestamp nem mensagem, senão o
  histórico nunca agregaria **[lido: docstring `:27]`**.
- Limiar padrão `--threshold 2` **[lido: `:2126]`**; ao atingir, `circuit.state` passa a `OPEN` e
  `opens` incrementa **[lido: `:1307-1310]`**.
- Janela de estagnação = bloqueios desde a **última resolução daquela tarefa**. Um novo arquivo de
  log **não** reinicia a contagem: é mais uma tentativa, não evidência de resolução. Só `success`
  (fase realmente avançou) ou `breaker-close` com evidência reabrem elegibilidade **[lido:
  `:1235-1241]`**.
- `--classification prevista` **[lido: patch P4, `:16-17]`**: registra vencimento programado de
  atestação **sem** alimentar o limiar, preservando o fail-closed nos demais casos.
- `CIRCUIT_STATES = ("OPEN", "CLOSED")`; qualquer outra grafia é `DESCONHECIDO`, nunca fato **[lido:
  `:84-87]`**.

## 10. Histórico de execuções (`RUN-HISTORY.jsonl`, v2)

Fecha o defeito em que `history-append` aceitava JSON arbitrário: as linhas reais acumulavam
conjuntos de chaves diferentes e grafias de resultado colidentes (`completed` vs `COMPLETED`)
**[lido: `:61-64]`**.

- `HISTORY_RESULTS` **[lido: `:69-70]`**: `PROGRESSED`, `VALIDATED`, `PARTIAL_PROGRESS`, `BLOCKED`,
  `NEEDS_HUMAN`, `SKIPPED_BUSY`, `CIRCUIT_OPEN`, `NO_ELIGIBLE_WORK`, `IN_PROGRESS`, `COMPLETED`.
  Caixa é parte do contrato — a grafia minúscula é recusada para a colisão não se repetir.
- `HISTORY_TYPES` **[lido: `:71]`**: `final`, `intermediate`.
- `HISTORY_REQUIRED_ALWAYS` **[lido: `:72]`**: `schemaVersion`, `eventId`, `eventType`, `runId`,
  `sessionId`, `at`.
- `HISTORY_NO_TASK_OK` **[lido: `:74]`**: `NO_ELIGIBLE_WORK`, `CIRCUIT_OPEN`, `NEEDS_HUMAN`,
  `BLOCKED`, `SKIPPED_BUSY` — resultados sem trabalho elegível não têm tarefa. Qualquer outro
  resultado sem `taskId` é recusado com `taskId-obrigatorio-para:` **[lido: `:1846-1858]`**.
- Evento final sem `verdict` é recusado com `verdict-ausente-em-evento-final` **[lido: idem;
  medido na primeira tentativa de emissão]**.
- `MECHANISM_FIELDS` **[lido: `:77-78]`**: `contract`, `appendedAtUtc`, `evidenceSha256`,
  `measuredState`, `declaredUnverified` são acrescentados **pelo mecanismo** no append. Nenhum
  deles pode entrar na visão autoral: a idempotência por `eventId` compara só o que o autor
  escreveu.
- Coerência com o que o mecanismo mede **[lido: `:79-83]`**: a declaração autoral é confrontada com
  o estado medido no instante do append. Assinar `CIRCUIT_OPEN` com circuito medido `CLOSED` →
  `resultado-contradiz-circuito-medido`; afirmar `lockReleased: false` com a trava já ausente →
  `liberacao-contradiz-trava-medida`.
- **Leitura por `get`, nunca por posição**: um observador que leia a linha 8 com os acessores da
  linha 7 recebe `None` em silêncio. Campo ausente **não** é prova de run morto **[medido]**.

## 11. Atestação de plano de controle

Produzida **somente** pelo supervisor interativo depois de consulta real ao agendador, e consumida
pelo executor quando `qoder_cron` não existe no ambiente agendado **[lido: `:91-95]`**. É evidência
**histórica** — pode ficar desatualizada; por isso tem validade curta, revogação local e verificações
independentes que continuam obrigatórias.

- Validade `ATTESTATION_MAX_HOURS = 24` **[lido: `:101]`**; escopo
  `qoder03-continuity` **[lido: `:100]`**; fonte única aceita `qoder_cron list` **[lido: `:102]`**.
- `attest-write` exige `--supervisor-session-id`, `--workspace-id`, `--evidence-ref`,
  `--old-automation-revision`; `--old-automation-enabled` presente ⇒ **recusa** (automação antiga
  ativa) **[lido: `:2069-2088]`**.
- Host-vinculado: **não copiar atestação de outra estação** **[medido em missões anteriores]**.
- `attest-revoke` **não apaga** a atestação; escreve o documento de revogação ao lado
  **[medido: suíte `s09` confirma a presença pós-revogação]**.
- **`gate-check` pode devolver `CLEAR` com atestação inválida** **[medido]**: o gate que realmente
  bloqueia é `domain-check` (exit 2). Contrato de operação: conferir `domain-check`, não só
  `gate-check`.

## 12. Verificação de domínio (`domain-check`)

Sinais coletados **[lido: `:881-925]`**: travas legadas (idade < 90 min ⇒ bloqueante; referência com
`..` ⇒ bloqueante), automação antiga observada ativa ⇒ bloqueante; sem `--old-job-disabled` e sem
atestação válida ⇒ bloqueante (`automação antiga não confirmada como desativada`, com
`attestationProblems`); porta do Studio em escuta ⇒ bloqueante; sessões de execução ativas ⇒
bloqueante.

`gate-check` com circuito `OPEN` ⇒ `LOGICAL_SUSPENSION`, exit 2, com instruções explícitas de
"nenhuma tarefa nova / nenhuma implementação / nenhum teste pesado" e `realDeactivation: false` —
**suspensão lógica não é desativação** **[lido: `:930-951]`**.

## 13. Fechamento

- `closure-status` **[lido: `:1576-1600]`**: nomeia o estágio do fechamento (trava, estado, última
  linha do histórico, `eventType == final`, `declaredUnverified`) para que um run interrompido seja
  recuperável.
- `evidence-record --path <ref>` **[lido: `:1686-1700]`**: hash de arquivo versionado ou log para
  anexar ao checkpoint; a referência passa pelo confinamento de raiz (§3.2).
- Assinatura de fechamento completo de um run (ordem medida): `BACKLOG.json` (transição) →
  `CURRENT-STATE.json` → linha de `RUN-HISTORY.jsonl` com `result` → `BLOCKERS.json` → `RUN.lock`
  ausente. Veredito `PROGRESSED` sem liberação de trava **não** é contrato cumprido.

## 14. Códigos de saída

### 14.1 Driver **[lido: `EXIT_OK, EXIT_REFUSED, EXIT_ERROR = 0, 2, 3` em `:177]`**

| código | meaning |
| --- | --- |
| 0 | operação aceita |
| 2 | recusa de negócio (posse, schema, plano de controle, circuito aberto) |
| 3 | erro |

**Duas armadilhas medidas de CLI**:

1. `--raiz`, `--attestation` e demais flags **não** são globais: cada subcomando recebe o seu
   `common(p)`. `--root X --raiz Y domain-check` falha com `argument cmd: invalid choice`; a ordem
   correta é `--root X domain-check --raiz Y` **[medido]**.
2. Erro de uso do argparse **também** sai com código 2, o mesmo de recusa de negócio. Distinguir por
   código é impossível: o que separa é a **stdout vazia** (argparse escreve em stderr) contra o JSON
   `{"result": "REFUSED", ...}` **[medido]**.

### 14.2 Runner de suítes **[lido: `tools/continuity_runner.py:49-62]`**

| código | verdict |
| --- | --- |
| 0 | `APROVADO` / `DIAGNOSTICO` |
| 1 | `REPROVADO` |
| 2 | `INCOMPLETO` |
| 3 | `CONFIGURACAO_AUSENTE` |
| 4 | `INTERROMPIDO` |
| 5 | `INCONSISTENTE` |

Invariantes **[medido na suíte do runner]**:

- `passed == total - failed - errors - skipped`; violação ⇒ `INCONSISTENTE` (exit 5), nunca
  relatório "aprovado" com aritmética errada.
- `requiredSkipped + optionalSkipped == skipped`.
- O relatório escrito pelo runner valida contra
  `schemas/qoder-continuity-runner-report.schema.json` **[medido: suíte `s11`]**.
- `verdict: DIAGNOSTICO` é saída legítima de modo diagnóstico e **não** afirma aprovação de suíte.

## 15. Equivalência entre drivers

Quatro versões coexistiram durante a consolidação. A tabela é **histórico de proveniência**, não
menu de escolha: o único artefato canônico para uso futuro é a coluna D.

| id | caminho | SHA-256 (16 primeiros) | status |
| --- | --- | --- | --- |
| A | `.workspace/logs/qoder-foundation/continuity/qf.py` | `6f06639afd5e83a0` | produção ativa da missão (não versionado; hash **inalterado** pela Etapa L — nada foi mudado no driver vivo) |
| B | cópia de homologação | `29db5650…` | referência histórica **[declarado]** |
| C | `.workspace/logs/qoder-context/staging/tools/qoder_continuity.py` | `86042acc…` | staging da derivação **[declarado]** |
| **D** | **`tools/qoder_continuity.py` (versionado)** | `501bd88259dfae33` | **candidato consolidado** (re-hash na Etapa L: `503b102bf3644606` → `501bd88259dfae33` pela correção de posse) |

D é derivação literal de A com **quatro** patches mínimas, cada uma ancorada em texto único do
arquivo-fonte **[lido: `:5-17]`**: P1 raiz, P2 plano de controle, P3 confinamento, P4 classificação.
Comportamento homologado das missões QODER-02/03/04 preservado **[declarado no cabeçalho; o que foi
reconfirmado por execução está nas suítes de contrato]**. Equivalência A↔D é verificada pelo conjunto
de suítes, não por comparação de hash — os hashes **diferem por construção** porque as patches foram
aplicadas.

## 16. Como verificar este contrato

```bash
RAIZ=$(git rev-parse --show-toplevel)
python "<RAIZ>/tools/continuity_runner.py" --suite <modo>   # modos: ver --help do runner
```

Suítes que ancoram o contrato (todas stdlib, sem `jsonschema`, sem rede):

| suíte | o que prova |
| --- | --- |
| `tools/tests/test_qoder_continuity.py` | núcleo do driver (raiz, trava, backlog, estado, histórico, atestação) |
| `tools/tests/test_qoder_continuity_confinamento.py` | §3 — raiz e confinamento |
| `tools/tests/test_qoder_continuity_worktree.py` | §3 — worktree não vira raiz |
| `tools/tests/test_qoder_continuity_plano_de_controle.py` | §4 — precedência e recusa |
| `tools/tests/test_qoder_continuity_contabilidade.py` | §9 — circuit breaker |
| `tools/tests/test_qoder_continuity_q06f01.py` | §10 — contradição declaração × medição |
| `tools/tests/test_qoder_continuity_higiene.py` | nenhum resíduo por caso das suítes-alvo |
| `tools/tests/test_continuity_schemas.py` | §5, §10, §14.2 — documentos conformes + validador não-vazio |
| `tools/tests/test_continuity_runner.py` / `_modos.py` | §14.2 — exit codes, invariantes, modos |
| `tools/tests/test_qoder_continuity_clone_limpo.py` | §2–§4 — mecanismo inicializa em clone sem herdar identidade |
| `tools/tests/test_qoder_continuity_posse.py` | §7 — posse da trava é o par `(sessionId, runId)`; intruso não renova nem remove |
| `tools/tests/test_qoder_continuity_mutua.py` | §7 — exclusão mútua sob processos concorrentes: um dono por vez, trava nunca intercalada, reivindicação órfã com evidência preservada |

### 16.1 Registro no runner oficial da fábrica (K.11, 08/12/2026)

As 13 suítes acima estão classificadas em `FAST_MODULES` de `tools/run_tests.py`, o runner oficial
da fábrica — gate 8 de `tools/release_check.py`. A partição daquele runner é **fechada**: um
`tools/tests/test_*.py` fora de `FAST_MODULES`/`RENDER_MODULES` faz `run_tests.py` terminar com
**exit 2** e stdout vazio, antes de executar qualquer teste **[medido 08/12 (K.11): 11 módulos órfãos
listados na recusa; na Etapa L a 12ª (`posse`) já entrou classificada e a recusa da 13ª foi medida antes
do registro — `run_tests.py --fast` → exit 2, stdout 0 bytes, stderr `modulos sem classificacao em
FAST_MODULES/RENDER_MODULES: test_qoder_continuity_mutua`]**. Ou seja, registrar não é conveniência editorial — sem registro o contrato
fica invisível ao gate, e com registro ele passa a rodar também na CI pelo passo
"Verificacao unica de release" e pelo laço `for test_file in tools/tests/test*.py` de
`local-render-validation.yml`, **sem alterar nenhum workflow** **[medido: `git status --short -- .github` vazio]**.

Nenhuma suíte de continuidade entrou em `HEAVY_CONTRACT_MODULES`. A lista é definida por
**mecanismo** (sandbox Git completo, ponte Node/MCP, servidor HTTP local), não por duração: varredura
dos 13 módulos não achou FFmpeg/FFprobe, `http.server`/`socketserver` nem Node, e as chamadas a `git`
são só de leitura (`rev-parse`, `cat-file -t`, `status --porcelain`) **[lido]**. Custo medido nesta
estação (Etapa L, 08/12, reexecutado depois de entrar `test_qoder_continuity_mutua`): 200 casos em
74,2 s de parede somando as execuções individuais dos 13 módulos (70,3 s dentro do unittest), ou
67,5 s em processo único; maior módulo 20,0 s (`test_qoder_continuity`), contra 121,0 s de
`test_release_audit` medidos na K.11 **[medido]**. A soma anterior era 195 casos em 76,2 s: a faixa caiu
porque `test_qoder_continuity` respondeu 21,8 s na medição da K.11 e 20,0 s agora, diferença de estação,
não de classificação.

Bandas reais após o registro **[medido 08/12/2026, `partition_modules()` + `run_tests.py`]**:

| faixa | módulos | casos | duracao | saida |
| --- | --- | --- | --- | --- |
| `--fast` | 47 | 714 (701 ok, 0 falhas, 5 erros, 8 pulados) | 307,8 s | exit 1 |
| `--smoke` | 43 | 661 (654 ok, 0 falhas, 0 erros, 7 pulados) | 160,8 s | exit 0 |
| suítes de continuidade (13, isoladas) | 13 | 200 (196 ok, 0 falhas, 0 erros, 4 pulados) | 67,5 s | exit 0 |

Os 5 erros de `--fast` são todos em `test_studio_connections` e se reproduzem quando o módulo roda
isolado, sem qualquer relação com a classificação — é estado da estação (`platform/dist` e
dependências de Node ausentes) **[medido]**. A contagem travada por contrato está em
`test_run_tests.py::test_31_fast_preserva_47_modulos_e_smoke_43`, com a causa datada.

Disciplina de fixture usada por todas elas: `tempfile.mkdtemp(prefix=…, dir=TMPBASE)` no `setUp` +
`shutil.rmtree(..., ignore_errors=True)` no `tearDown`, com `TMPBASE` apontando para
`<RAIZ>/.workspace/tmp/qoder-continuity-tests`. Suíte que se esquece do `tearDown` é pega pela
suíte de higiene — a asserção "sem resíduo" só vale depois de confirmar que o caso **passou** até o
`tearDown`, porque caso que aborta antes também não deixa rastro e não prova nada **[medido]**.

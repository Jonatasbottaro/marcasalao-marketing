# Migração do mecanismo e rollback

Substituição do mecanismo **legado** (vivo por estação, fora do Git) pelo **portável** (versionado
em `tools/qoder_continuity.py`). Este documento é **plano preparado**, não autorização executada:
nenhuma fase foi cortada nesta missão, e cortar fase qualquer exige autorização própria do titular.

Proveniência: consolidação do plano que vivia só em `.workspace/logs/` (não versionado). O conteúdo
aqui é a versão canônica a partir deste commit; o arquivo de bancada permanece como evidência
histórica e **não** é fonte de verdade.

## 1. Os dois lados

| | legado | portável |
| --- | --- | --- |
| caminho | `.workspace/logs/qoder-foundation/continuity/qf.py` | `tools/qoder_continuity.py` |
| no Git | não | sim |
| identidade de estação | constantes embutidas no código | `control-plane.json` (§4 do contrato) |
| travas do domínio anterior | lista hardcoded | `legacyLocks` do plano de controle |
| `--raiz` | defaultava para o CWD | resolve o checkout principal, recusa se não resolvível |
| confinamento de referência | ausente | `root_file_exists` (§3.2 do contrato) |
| classificação de expiração | não existia | `breaker-record --classification prevista` |

As quatro diferenças de comportamento são exatamente os patches P1–P4 **[lido: cabeçalho do
módulo versionado `:5-17]`**. Não são refactorings: cada uma fecha um defeito medido em produção.

## 2. Compatibilidade de formato (o que **não** muda)

| contrato | muda? | como se confere |
| --- | --- | --- |
| `CURRENT-STATE.json` (`state@1`) | **não** | mesmo arquivo lido/escrito pelos dois módulos |
| `CURRENT-STATE.json.prev` | não | mesmo nome, preservado em cada escrita |
| `RUN.lock` (`runlock@2`, 7 campos) | não | adquirir e liberar nos dois módulos |
| `RUN-HISTORY.jsonl` (append-only) | não | mesma forma; v2 **acrescenta** validação, não campo obrigatório novo ao autor |
| `BLOCKERS.json` + `circuit` | **só acrescenta** `plannedExpiry` | chave ausente = comportamento antigo |
| atestação (`attestation@1`, 24 h, host-vinculada) | não | mesmo schema |
| imports do driver | não | varredura da allowlist de dependências |
| identidade de estação no código | **muda** | constantes → plano de controle |
| `OLD_LOCKS` hardcoded | **muda** | `()` → `legacyLocks` do plano |

Consequência: **migração é troca de arquivo + um arquivo de configuração novo**. Nenhum diretório de
estado precisa ser convertido, e nenhum run em andamento fica ilegível para o módulo antigo. A paridade
de forma foi verificada de duas maneiras: pelas suítes de contrato, que rodam contra um alvo
parametrizável **[medido: as mesmas suítes passam contra o candidato]**, e **sobre cópia do estado vivo
de produção** em 08/12/2026: os **8** comandos somente-leitura — `lock-status`, `state-read`,
`backlog-validate`, `breaker-status`, `history-read`, `history-verify`, `closure-status`, `root-audit`
— terminaram com exit 0 contra `CURRENT-STATE.json`, `BACKLOG.json`, `BLOCKERS.json` e
`RUN-HISTORY.jsonl` reais copiados byte a byte, com counts de backlog e vereditos **idênticos** aos do
legado no mesmo dado; `evidence-record` não foi executado (nenhuma escrita a partir do estado vivo) **[medido: §3 do registro de bancada `.workspace/logs/mkt-final-00/`]**.

## 3. Sequência (cada fase = autorização própria)

| fase | o que é | condição de entrada | status nesta missão |
| --- | --- | --- | --- |
| **M0** | gate de preparação (somente leitura) | suítes verdes **e** 3 runs limpos consecutivos do driver em produção | **não fechado** (re-medido 08/12): as suítes estão homologadas; o histórico tem 12 linhas e a maior sequência limpa é 2 (3 se `NO_ELIGIBLE_WORK` contar), terminada 5 linhas antes da ponta, cuja cauda é `CIRCUIT_OPEN` em 08/12 07:49:12Z **[medido: §2 e §7]** |
| **M1** | versionar sem cortar: `tools/qoder_continuity.py` + testes + fixture de `control-plane` | M0 | **preparado, não aplicado** — os arquivos existem na worktree de integração e **ainda não são rastreados** (`git ls-files --error-unmatch` → exit 1); commit só com autorização do titular **[medido 08/12]** |
| **M2** | criar `control-plane.json` local em cada estação (UUIDs **dela**) | M1 aplicado | **não executado** — o arquivo está pronto como exemplo em sandbox e **deliberadamente não instalado** no diretório operacional: além de M1 não aplicado, a atestação do plano venceu em 08/12 21:11:58Z, e renová-la é competência exclusiva do supervisor interativo **[medido: §7]** |
| **M3** | trocar o alvo das suítes para o módulo versionado | sha do arquivo == sha homologado; diff de saída registrado | não executado |
| **M4** | atualizar prompt/agente para chamar o caminho novo | M2 + M3 | não executado |
| **M5** | congelar o legado: renomear `.deprecated`, mover para `.workspace/archives/` | 3 ticks limpos pelo caminho novo | não executado |
| **M6** | limpar temporários; conferir `git status --short` e `git worktree list` | fim de tarefa | obrigatório |

Bloqueio estrutural de M0: os runs limpos dependem da **própria automação** que hoje está presa a um
plano de outra conversa (§6 do runbook). Isso não é defeito do mecanismo; é condição de estação.
Enquanto M0 não fechar, a migração **não deve começar** — o plano é entregável, a execução é de outra
missão. As suítes verdes já estão homologadas; falta a condição de runs limpos **e** o plano de controle
da estação, cuja atestação venceu (re-medido em 08/12/2026, §7).

## 4. Rollback

Enquanto M5 não acontecer, o rollback é uma chamada: apontar de novo para o módulo legado. Nenhum
estado foi convertido, então não há o que reverter. Essa afirmação foi **ensaiada** em 08/12/2026 sobre
um sandbox montado a partir do backup verificado, nunca sobre o original: aplicar o candidato
(`501bd882…`) + `control-plane.json`, reconferir os mesmos comandos, restaurar o legado do backup e
reconferir → `paridade_com_baseline:true`, sha de volta a `6f06639a…` e os 47 arquivos do manifesto do
backup com **0 divergências** contra o disco real **[medido: `rollback-evidencia.jsonl`, 5 fases]**.

| cenário | ação | verificação |
| --- | --- | --- |
| candidato divergente em produção | chamar o legado; registrar fingerprint em `BLOCKERS.json` | `git diff --no-index` entre os dois arquivos + `lock-status` |
| trava escrita pela versão nova, lida pela antiga | nenhuma ação — **não há mudança de formato** | `lock-status` nos dois lados |
| `control-plane.json` ausente na estação | **não é incidente**: o portável recusa com `plano-de-controle-incompleto` + `searched` + `hint` | exit 2 esperado; ver §4.2 do contrato |
| `plannedExpiry` presente e se volta ao legado | chave extra é ignorada pelo legado | **[deduzido: leitura por `data.get`]** — conferir em M3 antes de cortar |
| estado corrompido no meio de um run | usar `CURRENT-STATE.json.prev` | existir e ser preservado é o que a fase H prova |
| perda de `.workspace/` em estação nova | nada versionado se perde além do run em curso | ver §5 |
| restaurar uma estação depois de M3/M4 | copiar `qf.py` do backup verificado (`MANIFEST.json` com `sha256` + `mtimeUtc` por arquivo) | re-hash dos 47 itens e `filecmp` byte a byte **[medido 08/12]** |

O legado **nunca é apagado** antes de M5, e mesmo em M5 é renomeado e arquivado: é a única linha de
base comparável.

## 5. Janela de risco e o que ainda se perde

Risco real único: **M4→M5**. Se o registro do agendador apontar para o caminho novo e o arquivo não
estiver no checkout daquela estação, o tick falha por import em vez de recusar educadamente.
Mitigação estrutural: M1 (arquivo versionado e puxado) precede M4, e M5 só depois de 3 ticks limpos
pelo caminho novo **[declarado]**.

Perdas reais enquanto o mecanismo não está versionado: backlog, findings e handoffs vivem só em
`.workspace/logs/`, que **não sincroniza** entre estações. Em estação nova, isso não existe. É a
razão de ser deste diretório `docs/continuidade/` e do
[INVENTARIO-VERSIONAVEL.md](INVENTARIO-VERSIONAVEL.md) — a conclusão vira documento versionado; o
log bruto continua local.

## 6. Como conferir sem executar migração alguma

```bash
RAIZ=$(git rev-parse --show-toplevel)   # dentro de worktree isto é a WORKTREE: corrija para o projeto
python "<RAIZ>/tools/continuity_runner.py" --help
python "<RAIZ>/tools/qoder_continuity.py" --root <sandbox> root-audit --raiz "$RAIZ"
python "<RAIZ>/tools/qoder_continuity.py" --root <sandbox> domain-check \
  --raiz "$RAIZ" --attestation "<RAIZ>/.workspace/logs/qoder-foundation/state/CONTROL-PLANE-ATTESTATION.json"
```

Flag vem **depois** do subcomando: `--raiz` não é global **[medido]**. Apontar o sandbox para dentro
de uma worktree faz o próprio mecanismo denunciar a armadilha, com
`reason: raiz-operacional-duplicada`, `signature: .workspace/worktrees/<x>/.workspace/` e
`suggestedRoot` **[medido 08/12]** — que é exatamente o comportamento que o patch P1/Q05-F22
introduziu.

`domain-check` é o gate que bloqueia de verdade; `gate-check` pode devolver `CLEAR` com atestação
inválida **[medido]**. O caso real foi medido em 08/12/2026 com atestação vencida há ~53 min (limite
21:11:58Z): `gate-check` → `CLEAR` com `attestation.valid:false` e `realDeactivation:false`,
`domain-check` → `BLOCKED` com `blockingCount:1` e `attest-verify` → `INVALID` exit 2, **nos dois
drivers**. Consequência prática: um run só é barrado depois de o gate liberar o trabalho — lacuna de
projeto conhecida, não defeito introduzido pelo portável. Rodar `root-audit` a partir de uma worktree
antes de gravar qualquer evidência evita a assinatura clássica de estado aninhado dentro da worktree.

## 7. Corte não executado — re-medida de 08/12/2026 (MKT-FINAL-00B, Etapa M)

A migração **não começou** nesta missão. Dois fatos medidos, independentes entre si, barram o corte:

| condição | estado medido |
| --- | --- |
| gate M0 (3 runs limpos **consecutivos**) | **aberto**: `RUN-HISTORY.jsonl` com 12 linhas; maior sequência limpa 2 (3 se `NO_ELIGIBLE_WORK` contar como limpo), encerrada 5 linhas antes da ponta; cauda `NO_ELIGIBLE_WORK → CIRCUIT_OPEN` com o último registro `at 2026-12-08T07:49:12.716Z` e `BLOQUEIO-SISTEMICO.md` vigente na fila **[medido]** |
| plano de controle da estação (M2) | **inexistente**: não há `control-plane.json` no diretório operacional, e a atestação que fundamenta o domínio venceu em `2026-12-08T21:11:58Z` → `attest-verify INVALID`, `domain-check BLOCKED` **[medido]** |
| M1 aplicada | **não**: `tools/qoder_continuity.py` e as suítes continuam fora do índice (`git ls-files --error-unmatch` → exit 1); commit é decisão do titular **[medido]** |

Nada disso se resolve pela missão: renovar/revogar atestação é competência exclusiva do supervisor
interativo, reativar automação e alterar o registro do job são proibidos, e commits dependem de
autorização. **Ação exigida do titular:** (1) reemitir a atestação; (2) destravar o portão que prende a
fila da QODER-03 (N.5 em `awaiting_validation`) ou autorizar trabalho nela; (3) autorizar o commit da
M1; só então M2 → M3 → M4, com M5 depois de 3 ticks limpos pelo caminho novo.

### 7.1 Lacunas que M3 precisa tratar antes do corte

Medidas sobre o estado real de produção, não sobre fixture. Cada uma é diferença de contrato entre os
dois mecanismos, não incidente:

1. **`history-verify` é vazio sobre o passado**: `OK` com `comparados:0`, porque o laço só processa
   linhas com `schemaVersion == 2` e `evidenceSha256`, e as 12 linhas existentes são v1 **[lido:
   `tools/qoder_continuity.py:1554-1563]`**. Migrar deixa o histórico legível mas não verificável; decidir
   em M3 se se reemitem hashes ou se se declara a lacuna.
2. **`closure-status` exige carimbo que o legado nunca escreveu**: sobre o checkpoint vivo devolve
   `estadoSemCarimbo:true`, `pending:["carimbo-de-liberacao"]`, `NO_LOCK` **[medido]**.
3. **`breaker-status` reporta `CLOSED` com `opens:0` e 4 bloqueios `state:open` sem `recordedAtUtc`**
   **[medido]** — mesma lacuna de `fingerprint()` que já aparecia nos runs 7 e 8 da QODER-03.
4. **`lastRunAt` do agendador não é evidência de continuidade**: o disparo de 08/12 16:04:36Z terminou
   `failed` em 607 ms e não acrescentou nenhuma linha ao histórico (última: 07:49:12Z) **[medido]**; a
   ordenação entre esse disparo e a desativação manual é **[deduzido]**.
5. **`gate-check` não barra atestação vencida** — ver §6; o `domain-check` barra **[medido 08/12]**.

O registro de bancada desta etapa (`M-MIGRACAO-BLOQUEADA.md`, precondições P1–P5, as 5 fases do ensaio de
rollback e os arquivos de evidência) vive em `.workspace/logs/mkt-final-00/`, que **não sincroniza**
entre estações: por isso as conclusões acima estão versionadas aqui, e a §4 do contrato continua sendo a
fonte das regras. A prova de integridade da linha de base são 47 arquivos com `sha256`+`mtimeUtc` no
`MANIFEST.json` do backup.

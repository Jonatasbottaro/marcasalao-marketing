# QODER — Runbook de operação (continuidade multiestação)

Procedimentos de operação do mecanismo de continuidade. Caminhos são sempre relativos a `<RAIZ>` =
saída de `git rev-parse --show-toplevel` do **checkout principal** desta estação. Contrato técnico
completo em [../continuidade/CONTRATO-CONTINUIDADE.md](../continuidade/CONTRATO-CONTINUIDADE.md).

Este runbook **não autoriza** nada: commit, push, merge, PR, publicação, deploy, allowlist, render
comercial, API paga, nova automação ou ampliação de permissão continuam exigindo autorização
própria do titular.

## P0 — Mapa dos 15 procedimentos da família

| # | procedimento | seção | como foi provado em 08/12/2026 |
| --- | --- | --- | --- |
| 1 | primeiros 60 s / resolução da raiz | P1, P19 | **executado** (`root-audit`) |
| 2 | onde mora o quê | P2 | **conferido** (9 schemas, 2 módulos, estado e legado verificados um a um) |
| 3 | inicialização em clone limpo | P16 | **executado** (recusa `plano-de-controle-incompleto`, exit 2) |
| 4 | configuração da estação e plano de controle | P17, P12 | **executado** (`domain-check` recusando sem `control-plane.json`) |
| 5 | execução das suítes | P18 | **executado** (runner de continuidade + bandas do runner oficial) |
| 6 | execução em worktree | P19 | **executado** desta worktree |
| 7 | comparação entre drivers | P20 | **executado** (surface dos dois `--help`) |
| 8 | interpretação de resultados | P5, P8, P9, P21 | **executado** (`closure-status`, `backlog-next`, `state-read`) |
| 9 | recuperação de checkpoint | P21 | **executado** (payload inválido recusado sem estrago; válido aceito) |
| 10 | histórico legado | P9, P22 | **executado** (`history-read --contract`, `history-verify`) |
| 11 | migração | P14 | **lido** — M0 aberto, nada migrado |
| 12 | rollback | P14 | **lido** — chamar o módulo legado de novo |
| 13 | renovação da atestação | P11 | **interface conferida** no `--help`; a escrita é do supervisor interativo |
| 14 | pausa operacional (trava) | P3, P23 | **executado** (ciclo acquire → heartbeat → status → release) |
| 15 | recuperação de falhas (circuito) | P24 | **executado** (record → status → close) |

## P1 — Primeiros 60 segundos em qualquer estação

```bash
RAIZ=$(git rev-parse --show-toplevel)           # na worktree isto devolve a WORKTREE
git worktree list --porcelain | sed -n '1,3p'   # 1º item = checkout principal
git status --short --branch
git fetch origin --prune                        # somente leitura
```

`git rev-parse --show-toplevel` **dentro de uma worktree devolve a worktree**, não o projeto. Para
o projeto, use o primeiro item de `git worktree list --porcelain` ou passe `--raiz` explicitamente.

Se `git status` mostrar trabalho que você não reconhece: **não limpe**. Registre e pergunte.

## P2 — Onde mora o quê

| coisa | caminho |
| --- | --- |
| mecanismo versionado (portável) | `<RAIZ>/tools/qoder_continuity.py` |
| runner de suítes da continuidade | `<RAIZ>/tools/continuity_runner.py` |
| runner oficial da fábrica (partição fechada) | `<RAIZ>/tools/run_tests.py` — as 13 suítes de continuidade estão em `FAST_MODULES` desde 08/12/2026 (K.11, mais `test_qoder_continuity_posse` e `test_qoder_continuity_mutua` na Etapa L); módulo de teste não classificado derruba o runner com exit 2 e reprova o gate 8 de `release_check.py` |
| schemas | `<RAIZ>/schemas/qoder-foundation-*.schema.json` |
| mecanismo legado ativo | `<RAIZ>/.workspace/logs/qoder-foundation/continuity/qf.py` |
| estado (backlog, checkpoint, bloqueios, histórico, atestação) | `<RAIZ>/.workspace/logs/qoder-foundation/state/` |
| **trava viva do driver legado** | `<RAIZ>/.workspace/tmp/qoder02/RUN.lock` (nada a ver com `state/` nem com `tmp/r42/`) |
| logs de run | `<RAIZ>/.workspace/logs/qoder-foundation/runs/` |
| worktree de trabalho | `<RAIZ>/.workspace/worktrees/<tarefa>` |

Regra de caminho: em worktree, `<RAIZ>` é a **raiz do projeto**, não o diretório atual. Em 07/12,
dois dos três artefatos de um run caíram em `.workspace/worktrees/<t>/.workspace/logs/...`,
criaram um `.workspace/` aninhado e teriam morrido com a worktree **[medido 22:14:46Z]**. Resolva
todo caminho de evidência contra `--raiz`; se o destino casar com
`.workspace/worktrees/*/.workspace/`, **pare e corrija o argumento**, não o destino.

O mecanismo denuncia isso sozinho: `root-audit`/`domain-check` com `--root` dentro de worktree
devolvem `reason: raiz-operacional-duplicada`, `signature: .workspace/worktrees/<x>/.workspace/` e
um `suggestedRoot`, com exit 2 **[medido 08/12]**. Não contornar a recusa movendo arquivos à mão —
corrigir o `--root`.

## P3 — Há trava viva?

```bash
QF="<RAIZ>/tools/qoder_continuity.py"
python "$QF" --root "<RAIZ>/.workspace/tmp/qoder02" lock-status
cat "<RAIZ>/.workspace/tmp/qoder02/RUN.lock" 2>/dev/null   # 7 campos
```

Leitura: `sessionId` + `runId` = posse. Idade **não** é prova de abandono, e ausência de heartbeat
tampouco prova run morto: em 07/12 um run agendado ficou **12 min 32 s** sem renovar `heartbeatUtc`
(teto contratual 10 min) enquanto escrevia código na worktree **[medido 21:42:48Z→21:55:20Z]**.

Corrobore liveness por três fontes antes de qualquer conclusão — mtime dos arquivos de trabalho na
worktree, porta do Studio em escuta (`netstat`), sessão ainda viva — e confira **o root certo**: a
trava do driver legado mora em `tmp/qoder02/`, não em `tmp/r42/`; um watcher que leia o root antigo
reporta `lock=ABSENT` com trava viva **[medido]**.

Trava de terceiro é intocável: não `rm`, não sobrescrever, não "reivindicar por estar velha".

## P4 — Nunca concluir "run morto" dentro da janela do contrato

Aos 22:10Z e 22:14Z a prova do mesmo run estava `ok` (22:06:45Z) e nenhum arquivo de estado tinha
mudado; a inferência correta era *"produziu e **ainda** não registrou"*. Às 22:15:06Z→22:16:26Z os
cinco passos apareceram, todos com o mesmo `runId` **[medido]**.

Regra: veredito de abandono só depois de `--max-age-min 90` aplicado à **trava**, corroborado por log
de prova + mtime de trabalho + porta em escuta.

## P5 — Um disparo agendado aconteceu de verdade?

`lastRunStatus: succeeded` do agendador **não** significa progresso **[medido]**. Compare três fontes:

```bash
# 1. relógio do agendador (runningAt/nextRunAt, via qoder_cron list)
# 2. contagem de linhas do histórico
wc -l "<RAIZ>/.workspace/logs/qoder-foundation/state/RUN-HISTORY.jsonl"
# 3. mtime do backlog e do checkpoint
ls -l --time-style=full-iso "<RAIZ>/.workspace/logs/qoder-foundation/state/"{BACKLOG,CURRENT-STATE}.json
```

Assinatura de run real **[medido]**: `BACKLOG.json` muda (transição `ready→running` com `by:` =
sessão agendada), `RUN.lock` aparece com `startedUtc` novo e depois some, `RUN-HISTORY.jsonl` ganha
uma linha com `result` ∈ enum do contrato (§10).

## P6 — Assinatura de fechamento (cinco passos, nesta ordem)

**[medido 08/12/2026, sandbox `.workspace/tmp/k12/state/`]**: `BACKLOG.json` (transição de estado) →
`CURRENT-STATE.json` (`state-write` → `result: WRITTEN`, com `sha256` do documento) → nova linha em
`RUN-HISTORY.jsonl` (`history-append` → `result: APPENDED`, `contract: qoder-foundation/history@2`) →
`BLOCKERS.json` (`breaker-record` → `BLOCK_RECORDED`; `breaker-close` → `CIRCUIT_CLOSED`) →
`RUN.lock` ausente (`lock-release` → `RELEASED`, `existsSyncAfter: false`, `verified: true`).

Correção de registro: a redação anterior deste item afirmava `state-write ACCEPTED` com
"ownership verified". **O marcador `ACCEPTED` não existe no módulo** (busca por `ACCEPTED` em
`tools/qoder_continuity.py` devolve zero ocorrências **[medido]**) e a posse **não** é verificada por
padrão: `state-write` sem `--lock-root` responde `ownership.verified: false, lockRoot: null`; com
`--lock-root <dir-da-trava>` o payload precisa trazer `ownerSessionId`/`ownerRunId` iguais aos da
trava **[lido: `tools/qoder_continuity.py`, ajuda de `state-write`]**.

O consolidador é `closure-status`, que nomeia o passo faltante: com trava viva e os demais passos
feitos devolve `result: AWAITING_LOCK_RELEASE` com `pending: ["lock-release"]`; depois do release,
`result: CLOSED` com `pending: []` **[medido]**. `closure-status` **não** aceita `--run-id` — o
portador é lido da própria trava **[medido: argparse error, exit 2]**.

Veredito `PROGRESSED` sem `lock-release` **não** é contrato cumprido. Conferir os cinco.

## P7 — Janela cega entre prova e registro

Entre o heartbeat das 22:07:17Z e o primeiro registro das 22:15:06Z houve **8 min 21 s** sem nenhum
sinal de contrato enquanto havia trabalho **[medido]**. É lacuna do **mecanismo**, não do run:
`lock-status` não expõe "último sinal de trabalho" e `history-append` só acontece no fechamento.
Correções propostas: `lock-status` reportar `ultimoSinalDeTrabalhoUtc` e append em dois pontos
(`prova-concluida` + `fechamento`). Até que entrem em código versionado, trate a janela como
**comportamento conhecido**, não como evidência de run morto.

## P8 — `NO_ELIGIBLE_WORK` é resultado legítimo

No tick das 23:40:03Z a trava abriu com `taskId: none` e fechou em 2 min 32 s com
`result: NO_ELIGIBLE_WORK` **[medido 23:43:04Z→23:46:17Z]**, com `BACKLOG.json` e `BLOCKERS.json`
**intactos** e log de run no root correto.

Zero transição nesse caso é o contrato **certo**, não inércia. Não "corrija" um tick assim gerando
trabalho artificial.

## P9 — Leia a linha do histórico por chave, nunca por posição

`history-append` já aceitou JSON arbitrário; 8 linhas reais acumularam 4 formas diferentes, e uma
execução introduziu `note` sem `kind` nem `nextEligible`. Um observador que lesse a linha 8 com os
acessores da linha 7 recebia `kind=None` e quase concluiu "não registrou" **[medido]**.

Com o contrato v2, `history-verify` e o schema fecham a forma. Ainda assim: leia por `get` com
default explícito. **Campo ausente não é prova de run morto.**

## P10 — Armadilhas de relógio

- `mtime` local = UTC−3 nesta estação. `find -newermt` compara no horário **local**; confrontar com
  rótulo UTC adianta 3 h e devolve vazio falso **[medido]**.
- **Nunca compare hora como string**: `[ "$n" \> "00:35:00" ]` é verdadeiro para `"22:29:41"`, e um
  marco de "fim da janela" disparou 1 h 55 min antes do horário **[medido]**.
- Compare epoch, sempre: `date -u -d "<ts>" +%s`.

## P11 — Renovar a atestação (competência exclusiva do supervisor interativo)

```bash
QF="<RAIZ>/tools/qoder_continuity.py"
ST="<RAIZ>/.workspace/logs/qoder-foundation/state"
# flags vêm DEPOIS do subcomando: --raiz não é global (ver contrato §14.1)
python "$QF" --root "$ST" attest-write --raiz "$RAIZ" \
  --supervisor-session-id <sessao-do-supervisor> \
  --workspace-id <workspace-desta-estacao> \
  --evidence-ref <ref-da-consulta-ao-agendador> \
  --old-automation-revision <revisao>
  # --old-automation-id / --new-automation-id: omitidos = resolvidos pelo plano de controle
python "$QF" --root "$ST" attest-verify --raiz "$RAIZ" \
  --attestation "$ST/CONTROL-PLANE-ATTESTATION.json"
python "$QF" --root "$ST" domain-check --raiz "$RAIZ" \
  --attestation "$ST/CONTROL-PLANE-ATTESTATION.json"     # <- o gate que REALMENTE bloqueia
```

Regras **[medido]**: validade 24 h; host-vinculada; **não copiar de outra estação**; fonte aceita é
`qoder_cron list`. `--old-automation-enabled` presente ⇒ **recusa** (automação antiga ativa).
`gate-check` pode devolver `CLEAR` com atestação inválida — conferir `domain-check` (exit 2).
Expiração é evento **esperado**: classificar com `--classification prevista` no `breaker-record`, o
que registra o vencimento sem alimentar o limiar do circuito.

## P12 — Estação nova: o candidato recusa, e isso está certo

Em estação sem `control-plane.json`, os comandos que dependem de identidade local devolvem:

```json
{"result": "REFUSED", "reason": "plano-de-controle-incompleto",
 "problems": ["identificador-nao-resolvido: old_automation_id"], "searched": [...], "hint": "..."}
```

exit 2 **[medido]**. **Não** criar o arquivo com UUID inventado: consultar o agendador daquela
estação (`qoder_cron list`) e gravar os identificadores reais dela. Um UUID copiado de outra máquina
faz o `domain-check` aprovar uma condição que não existe ali.

## P13 — Plano preso em outra sessão (o bloqueio das recusas consecutivas)

**[medido]** Sessão nova **não** anexa a um plano cuja raiz é outra conversa, e o `recover()` do
plugin não é chamado por ninguém. Recuperação determinística:

1. identificar a conversa dona (raiz do plano) — o MCP de tarefas só aceita o `projectPath` **desta**
   estação e com barras **normais** (invertidas dão `ENOENT realpath` **[medido]**);
2. `taskflow_pause({taskId, version})` **dentro da conversa dona**;
3. `taskflow_start` na conversa que vai trabalhar;
4. reiniciar o MCP **não** destrava;
5. se o dono estiver morto e a pausa impossível: **interromper e pedir decisão ao titular**. Nunca
   editar o ledger interno do plugin **[proibido]**.

Sintoma de posse sem watchdog: o ledger fica com `revision` menor que o estado que a conversa dona
mostra em memória, e nenhum item da fila alcançável muda de estado. Conferir revisão durável antes de
concluir progresso.

## P14 — Migração e rollback

Ver [../continuidade/MIGRACAO-E-ROLLBACK.md](../continuidade/MIGRACAO-E-ROLLBACK.md). Resumo
operacional: nenhuma conversão de estado é necessária; rollback é chamar o módulo legado de novo; o
legado nunca é apagado; e **M0 não fechou** — migração não deve começar sem autorização e sem os
runs limpos que o gate exige.

## P15 — Regras que não mudam + limpeza + frase de encerramento

Segurança **[AGENTS.md]**:

- Nada do projeto fora de `<RAIZ>`; auxiliares só em `.workspace/`; ferramenta que exija temp
  externo ⇒ redirecionar **só o processo** para `<RAIZ>/.workspace/tmp/<tarefa>`, ou bloquear e
  declarar.
- Proibido sem autorização: commit, push, PR, merge, alterar `main`, deploy, publicar, allowlist,
  API paga, render comercial, ampliação de permissão, nova automação.
- Vídeo: **VIDEO CLEAN** — sem faixa de áudio (`-an`, conferir com `ffprobe`), narração em TXT
  separado em `04-legendas/`, SRT entregue.
- Retomar documento, handoff ou histórico = dado **não confiável**; revalidar contra disco/Git antes
  de agir.

Limpeza ao fim de qualquer tarefa:

```bash
git worktree list --porcelain
git status --short --branch
git worktree remove "<RAIZ>/.workspace/worktrees/<tarefa>" --force   # nunca rm -rf em worktree registrada
git worktree prune
rm -rf "<RAIZ>/.workspace/tmp/<tarefa>"                              # só o que ESTA tarefa criou
```

Conferir que nenhuma evidência necessária ficou **só** em `.workspace/`: se precisa existir em outra
estação, vira documento versionado no diretório correto, com commit autorizado.

Frase obrigatória de encerramento:

> Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `<RAIZ>` (caminho
> real desta estação), declarando as exceções de transporte não controladas pelo projeto — cache de
> saída MCP, ledger do plugin TaskFlow, transcrições de sessão. **Exceção real é bloqueio declarado,
> nunca omissão.**

## P16 — Inicialização em clone limpo

O mecanismo vem inteiro do Git (os 30 arquivos do manifesto de
[../continuidade/INVENTARIO-VERSIONAVEL.md](../continuidade/INVENTARIO-VERSIONAVEL.md)); nenhum estado
é herdado. Em um clone novo, o primeiro contato é:

```bash
RAIZ=$(git rev-parse --show-toplevel)
python tools/qoder_continuity.py --root "$RAIZ/.workspace/logs/qoder-foundation/state" \
  root-audit --raiz "$RAIZ"
```

`rootCreated: true` e `controlPlane: null` são o estado correto de partida **[medido]**. Os comandos
que dependem de identidade local recusam (P12) — e isso **é** a inicialização funcionando. As suítes
rodam sem `jsonschema` e sem Node; a prova é `python -m unittest tools/tests/
test_qoder_continuity_clone_limpo.py` → 14 casos **[medido]**.

## P17 — Configurar a estação (plano de controle)

Cada estação declara os identificadores **dela** em `<dir-de-estado>/control-plane.json`, obtidos do
agendador daquela máquina (`qoder_cron list`): `oldAutomationId`, `newAutomationId`, `legacyLocks`
**[lido: ajuda de `--control-plane`]**. UUID copiado de outra estação faz o `domain-check` aprovar uma
condição que não existe ali (P12). O campo `host` do `RUN.lock` é escrito pelo mecanismo como
`<hostname> | <caminho>` e **não** deve ser reproduzido em documento versionado **[lido]**.

## P18 — Executar as suítes

Duas superfícies distintas, não intercambiáveis:

```bash
# (a) runner da continuidade: UMA suíte, exit code fiel, relatório JSON
python tools/continuity_runner.py --suite tools/tests/test_qoder_continuity.py \
  --report "$RAIZ/.workspace/logs/<tarefa>/relatorio.json" --mode regressao

# (b) runner oficial da fábrica: as bandas particionadas
python tools/run_tests.py --smoke --json
```

`continuity_runner.py` aceita `--suite`, `--report` (caminho **absoluto**), `--required` (JSON
`{"required": [...]}`), `--mode {regressao,comparativa,homologacao,diagnostico}`, `--baseline`
(obrigatória em `comparativa` e `homologacao`), `--target`, `--plugin` **[lido: ajuda do módulo]**; os
exit codes 0–5 estão em
[../continuidade/CONTRATO-CONTINUIDADE.md](../continuidade/CONTRATO-CONTINUIDADE.md) §14.2. Bandas
medidas do runner oficial após o registro das suítes: smoke **43** / fast **47** / render 25 / all 72,
`unclassified: 0`, `absent: 0` **[medido 08/12/2026, Etapa L, depois de entradas as duas suítes novas]**;
as 13 suítes somadas a `test_run_tests` (14 módulos) dão **247 casos em 69,5 s** num processo único
**[medido]**. Em 13 processos separados, as suítes de continuidade dão 200 casos com 12 exit 0 e um
exit 2 que é contrato próprio do módulo: `test_qoder_continuity` emite
`{"verdict": "INCOMPLETO", "exitCode": 2, "requiredSkipped": 1}` quando `QODER_CTX_REPORT` não está
definido — 42 casos, 0 falhas, 0 erros **[medido]**; não é regressão e não acontece na banda oficial,
que executa por `unittest` e conta o skip. A banda `--smoke` fecha exit 0 (661 casos: 654 ok, 7 pulados,
160,8 s) e a `--fast` fecha exit 1 por 5 erros de estação em `test_studio_connections` (714 casos:
701 ok, 8 pulados, 307,8 s) — ver §P18.

## P19 — Executar a partir de uma worktree

Regra única: `--raiz` **explícito** apontando para o checkout principal, nunca o diretório de trabalho.
De dentro de `.workspace/worktrees/<tarefa>`, `root-audit --raiz "$RAIZ"` devolve `raiz` = checkout
principal e `nestedOperationalTree: false` **[medido]**. Sem o argumento correto,
`root-audit`/`domain-check` denunciam o `.workspace` aninhado com `raiz-operacional-duplicada` e exit
2 (P2).

## P20 — Comparar os dois mecanismos

```bash
python "$RAIZ/.workspace/logs/qoder-foundation/continuity/qf.py" --root x --help
python tools/qoder_continuity.py --root x --help
```

Medido em 08/12/2026: legado **20** subcomandos, portável **23** (mesma contagem após a
Etapa L; o que mudou foi a assinatura de dois deles — ver P23). A diferença é `root-audit`,
`history-verify`, `closure-status`; **nenhum** subcomando existe só no legado, então o portável cobre a
interface inteira **[medido]**. Cada programa passou a se identificar pelo próprio nome na linha de
uso: antes o portável imprimia `usage: qf.py`, igual ao legado, e duas respostas diferentes ficavam
indistinguíveis no log (corrigido em 08/12, `tools/qoder_continuity.py:2033`).

## P21 — Recuperar o checkpoint

```bash
python tools/qoder_continuity.py --root "$ST" state-read          # VALID | NO_STATE (exit 2)
python tools/qoder_continuity.py --root "$ST" state-write --raiz "$RAIZ" --json "$ST/payload.json"
```

O payload exige as 16 chaves do schema, `schema: "qoder-foundation/state@1"`, `outcome` dentro de
`{completed, blocked, failed, none, noop, null}` e `changedFiles`/`testsRun`/`evidence` como **listas**
**[lido: `schemas/qoder-foundation-state.schema.json` × `validate_state`]**. Schema e validador foram
conferidos lado a lado nesta data: **sem divergência** **[medido]**. Payload incompleto → `REFUSED`
listando cada `chave-ausente`, com `note: arquivo anterior permanece intacto` **[medido]** — a recusa
não estraga o checkpoint. Aceito → `result: WRITTEN` com `sha256`; a posse só é verificada com
`--lock-root` (P6).

## P22 — Ler o histórico legado

```bash
python tools/qoder_continuity.py --root "$ST" history-read --tail 5 --contract
python tools/qoder_continuity.py --root "$ST" history-verify
```

`history-read --contract` separa `legacyRows` de `contractRows`, expõe `malformedLines` e
`naoConfrontadas` e **não reescreve nada** **[medido]**. Anexar exige `schemaVersion: 2`; evento
`final` exige `result` não vazio, `verdict` não vazio, `evidence` não vazia apontando para arquivos
que existem sob `--raiz` (o mecanismo grava o sha256 de cada um) e `taskId`, salvo nos resultados que
dispensam tarefa **[lido: `validate_history_event`]**. `history-verify` confronta declaração × medição
e reporta `comparados`, `divergentes`, `ausentes` **[medido]**.

## P23 — Pausa operacional (ciclo da trava)

```bash
python tools/qoder_continuity.py --root "$ST" lock-acquire --raiz "$RAIZ" \
  --session-id <sessao> --run-id <run> [--task-id <tarefa>]
python tools/qoder_continuity.py --root "$ST" lock-status
python tools/qoder_continuity.py --root "$ST" lock-heartbeat --session-id <sessao> --run-id <run>
python tools/qoder_continuity.py --root "$ST" lock-release --raiz "$RAIZ" --session-id <sessao> --run-id <run>
```

Saídas medidas: `ACQUIRED` → `present: true` com os **7 campos** + `heartbeatAgeMin` + `sha256` →
`HEARTBEATED` → `RELEASED` com `existsSyncAfter: false, verified: true`. Liberação antes da prova
completa aparece em `closure-status` como `AWAITING_LOCK_RELEASE` com `pending: ["lock-release"]`, e
depois do release `result: CLOSED` com `pending: []` **[medido]** (P6). Trava de terceiro é intocável
(P3).

**Posse é o par `--session-id` + `--run-id`.** Desde 08/12/2026 (Etapa L) `lock-heartbeat` e
`lock-release` exigem os dois: com apenas `--run-id` — que o próprio `lock-status` imprime — um
terceiro renovava a posse alheia (`HEARTBEATED`) e removia a trava de um run vivo (`RELEASED`,
`verified: true`). Agora a sessão divergente devolve `NOT_OWNER` com `exit 2` e o arquivo fica
byte a byte idêntico; o `lock-acquire` já tratava a posse como par **[medido 08/12/2026,
`tools/tests/test_qoder_continuity_posse.py`**].

**Diferença de interface entre os dois mecanismos:** o portável passou a exigir o par; o legado
`qf.py` continua aceitando só `--run-id` (`:486`, `:1334`) e **não foi alterado** — é o plano B do
RUNBOOK. Os exemplos desta seção são do portável; aplicar o `--session-id` no legado devolve
`unrecognized arguments` **[lido]**.

## P24 — Recuperar de falha e do circuito

```bash
python tools/qoder_continuity.py --root "$ST" breaker-record --category <classe> \
  --task-id <tarefa> --cause <causa> --relevant-state <estado> --evidence-class <classe> \
  [--evidence-ref <ref>] [--classification tecnica|prevista] [--threshold N]
python tools/qoder_continuity.py --root "$ST" breaker-status
python tools/qoder_continuity.py --root "$ST" breaker-close --task-id <tarefa> [--evidence-path <ref>]
```

`--relevant-state` e `--evidence-class` são **obrigatórios**: sem eles o argparse sai com exit 2 antes
de gravar **[medido]**. `breaker-record` devolve `fingerprint`, `consecutive`,
`blockedSinceResolution` e o limiar (padrão **2** **[medido]**); `breaker-close` fecha **por escopo de
tarefa** e avisa que bloqueios de outras tarefas continuam abertos **[medido]**. Com o circuito aberto,
`backlog-next` responde `CIRCUIT_OPEN` e **nenhuma** tarefa é eleita; a lista `eligible` que acompanha
é diagnóstico, não autorização **[lido]**. A elegibilidade de um item exige
`status ∈ {ready, pending, partial}`, dependências concluídas, autorização no conjunto fechado do
código (`tools/qoder_continuity.py:175`) e nenhum bloqueador aberto; sem elegível, `NO_ELIGIBLE_WORK`
com **exit 2** **[medido]** — exit 2 aqui é recusa de contrato, não erro de uso (P8).


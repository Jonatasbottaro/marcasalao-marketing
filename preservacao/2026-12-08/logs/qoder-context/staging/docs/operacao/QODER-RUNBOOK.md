# QODER — Runbook de operação (continuidade multiestação)

> **Arquivo permanente candidato** (QODER-05, §28). Destino: `docs/operacao/QODER-RUNBOOK.md`
> (`docs/operacao/` **não existe** no HEAD local **[medido]**). **Não commitado.**
> Nenhum caminho absoluto de máquina neste arquivo: `<RAIZ>` = saída de
> `git rev-parse --show-toplevel` do checkout principal.

## 0. Primeiros 60 segundos em qualquer estação

```bash
RAIZ=$(git rev-parse --show-toplevel)          # na worktree isto devolve a WORKTREE
git worktree list --porcelain | sed -n '1,3p'  # 1º item = checkout principal
git status --short --branch
git fetch origin --prune                        # somente leitura
```

Se `git status` mostrar trabalho que você não reconhece: **não limpe** (proibido por política).
Registre e pergunte.

## 1. Onde mora o quê **[medido 07/12]**

| coisa | caminho |
| --- | --- |
| mecanismo ativo | `<RAIZ>/.workspace/logs/qoder-foundation/continuity/qf.py` |
| estado (backlog, checkpoint, bloqueios, histórico, atestação) | `<RAIZ>/.workspace/logs/qoder-foundation/state/` |
| **trava viva** | `<RAIZ>/.workspace/tmp/qoder02/RUN.lock` (nada a ver com `state/` nem com `tmp/r42/`) |
| logs de run | `<RAIZ>/.workspace/logs/qoder-foundation/runs/` |
| worktree da fila | `<RAIZ>/.workspace/worktrees/r42` (branch `feat/r42-presets-comerciais`) |
| mecânica do contrato | `docs/planejamento/QODER-03-DRIVER.md` (quando versionado) |

**Regra de caminho:** em worktree, `<RAIZ>` é a **raiz do projeto**, não o diretório atual — em
07/12 dois dos três artefatos do run caíram em
`.workspace/worktrees/r42/.workspace/logs/r42/runs/`, criaram um `.workspace/` aninhado e teriam
morrido com a worktree **[Q05-F22, medido 22:14:46Z]**. Resolva todo caminho de evidência contra
`--raiz`; se o destino casar com `.workspace/worktrees/*/.workspace/`, **pare e corrija o argumento**,
não o destino.

## 2. Há trava viva? (a pergunta que eu errei duas vezes)

```bash
python "<RAIZ>/.workspace/logs/qoder-foundation/continuity/qf.py" \
  --root "<RAIZ>/.workspace/tmp/qoder02" lock-status
cat "<RAIZ>/.workspace/tmp/qoder02/RUN.lock" 2>/dev/null   # 7 campos
```

Leitura: `sessionId` + `runId` = posse. Idade **não** é prova de abandono, e a ausência de heartbeat
tampouco prova run morto: em 07/12 o run agendado das 21:40Z ficou **12 min 32 s** sem renovar
`heartbeatUtc` (teto contratual: 10 min) enquanto escrevia código na worktree **[Q05-F18, medido
21:42:48Z→21:55:20Z]**. Corrobore liveness por três fontes - mtime dos arquivos de trabalho na
worktree, porta do Studio em escuta (`netstat`) e sessão ainda viva - antes de concluir qualquer
coisa, e confira **o root certo**: a trava do driver mora em `tmp/qoder02/`, não em `tmp/r42/`; o
watcher legado `tmp/r42/watch/n-state.mjs` reporta `lock=ABSENT` com trava viva justamente por ler o
root antigo **[Q05-F17, Q05-F19, medido]**. Trava de terceiro é
intocável: não `rm`, não sobrescrever, não "reivindicar por estar velha".

**Nunca concluir "run morto" dentro da janela do contrato.** Aos 22:10Z e 22:14Z a prova do mesmo run
estava `ok` (22:06:45Z) e nenhum arquivo de estado tinha mudado; a inferência correta era *"produziu e
**ainda** não registrou"*. Às 22:15:06Z→22:16:26Z os cinco passos apareceram, todos com o mesmo
`runId`. Regra: o veredito de abandono só depois de `--max-age-min 90` na **trava**, corroborado por
log de prova + mtime de trabalho + porta em escuta **[Q05-F21, medido]**.

## 3. Um disparo agendado aconteceu de verdade?

O `lastRunStatus: succeeded` do agendador **não** significa progresso **[medido]**. Compare três
fontes:

```bash
# 1. relógio do agendador (runningAt/nextRunAt, via qoder_cron list)
# 2. contagem de linhas do histórico
wc -l "<RAIZ>/.workspace/logs/qoder-foundation/state/RUN-HISTORY.jsonl"
# 3. mtime do backlog e do checkpoint
ls -l --time-style=full-iso "<RAIZ>/.workspace/logs/qoder-foundation/state/"{BACKLOG,CURRENT-STATE}.json
```

Assinatura de run real **[medido no tick 21:40Z]**: `BACKLOG.json` muda (transição `ready→running`
com `by: <sessionId agendado>`), `RUN.lock` aparece com `startedUtc` novo, depois some, e
`RUN-HISTORY.jsonl` ganha uma linha com `result` ∈ {PROGRESSED, BLOCKED, …}.

Assinatura de **fechamento** (exec3, 9 min 21 s depois de a prova terminar) **[medido 22:15:06Z →
22:16:26Z]**, na ordem: `BACKLOG.json` (transição de estado) → `CURRENT-STATE.json`
(`state-write ACCEPTED`, ownership verified) → 7ª linha de `RUN-HISTORY.jsonl` (`result`) →
`BLOCKERS.json` (`outcome success`) → `RUN.lock` ausente. Veredito `PROGRESSED` sem `lock-release`
não é contrato cumprido; conferir os cinco.

**Janela cega (lacuna do mecanismo, não do run):** entre o heartbeat das 22:07:17Z e o primeiro
registro das 22:15:06Z houve **8 min 21 s** sem nenhum sinal de contrato enquanto havia trabalho.
Correções propostas no candidato: `lock-status` reportar `ultimoSinalDeTrabalhoUtc` e
`history-append` em dois pontos (`prova-concluida` + `fechamento`) **[Q05-F21 residual, doc 15 §2
item 11]**.

**`NO_ELIGIBLE_WORK` é resultado legítimo, não recusa.** No tick das 23:40:03Z a trava abriu com
`taskId: none` e fechou em 2 min 32 s com `result: NO_ELIGIBLE_WORK` — valor que o próprio `qf.py`
imprime (:1051) — com `BACKLOG.json` e `BLOCKERS.json` **intactos** e run log no root do driver. Zero
transição nesse caso é o contrato **certo**, não inércia **[medido 23:43:04Z→23:46:17Z]**.

**Leia a linha do histórico com `get`, nunca por posição de contrato anterior [Q05-F24].** O
`history-append` aceita JSON arbitrário: 8 linhas acumulam 4 formas, a exec4 não tinha `kind` nem
`nextEligible` e introduziu `note`. Campo ausente **não** é prova de run morto — foi exatamente assim
que um vigia desta missão reportou `kind=None` e quase concluiu "não registrou".


**Armadilha de relógio:** `mtime` local = UTC−3. `find -newermt` compara no horário **local**; um
rótulo UTC adianta 3 h e devolve vazio falso **[medido]**. E **nunca compare hora como string**: um
vigia desta missão usou `[ "$n" \> "00:35:00" ]` e `"22:29:41" > "00:35:00"` é verdadeiro em ordem
lexicográfica — o marco de "fim da janela" disparou 1 h 55 min antes do horário **[medido, corrigido
para `date -u -d … +%s`]**. Compare epoch, sempre.

## 4. Renovar a atestação (competência exclusiva do supervisor interativo)

```bash
QF="<RAIZ>/.workspace/logs/qoder-foundation/continuity/qf.py"
ST="<RAIZ>/.workspace/logs/qoder-foundation/state"
python "$QF" --root "$ST" attest-write --raiz "<RAIZ>" \
  --old-automation-id <id-do-job-antigo> --new-automation-id <id-do-job-novo>
python "$QF" --root "$ST" attest-verify --raiz "<RAIZ>" \
  --attestation "$ST/CONTROL-PLANE-ATTESTATION.json"
python "$QF" --root "$ST" domain-check --raiz "<RAIZ>" \
  --attestation "$ST/CONTROL-PLANE-ATTESTATION.json"     # <- o gate que REALMENTE bloqueia
```

Regras **[medido, doc 05]**: validade 24 h; host-vinculado; **não copiar de outra estação**; o
`gate-check` pode devolver `CLEAR` com atestação inválida — conferir `domain-check` (exit 2)**
**[Q05-F07]**. Expiração é evento **esperado**: classificar como `prevista` quando o mecanismo
portável estiver ativo (patch P4) **[doc 06]**.

## 5. Migração do mecanismo (só com M0 do plano fechada)

```bash
# estado? nenhuma conversão é necessária: schemas idênticos (CTX-19, 0 divergências)
python "<RAIZ>/tools/qoder_continuity.py" --root "$ST" --control-plane "<RAIZ>/control-plane.json" \
  domain-check --raiz "<RAIZ>" --attestation "$ST/CONTROL-PLANE-ATTESTATION.json"
```

Recusa `plano-de-controle-incompleto` = **comportamento correto** em estação nova sem
`control-plane.json` **[medido: CTX-17]**. Não criar o arquivo com UUID inventado: consultar o
agendador daquela estação.

**Rollback:** chamar `qf.py` de novo. Nenhum estado foi convertido; `qf.py` não é apagado, no máximo
renomeado para `.deprecated` na fase M5 **[doc 10 §4]**.

## 6. Plano preso em outra sessão (o bloqueio das 7 recusas)

**[medido + histórico]** Sessão nova **não** anexa ao plano de outra conversa, e `recover()` não é
chamado por ninguém. Recuperação determinística:

1. identificar a conversa dona (raiz do plano) — `taskflow` MCP só com o `projectPath` desta
   estação e barras **normais** (invertidas dão `ENOENT realpath` **[medido]**);
2. `taskflow_pause({taskId, version})` **dentro da conversa dona**;
3. `taskflow_start` na conversa que vai trabalhar;
4. reiniciar o MCP **não** destrava.
5. Se o dono estiver morto e a pausa impossível: **interromper e pedir decisão**. Nunca editar o
   ledger interno do plugin **[proibido]**.

## 7. Regras de segurança que não mudam (resumo)

- Nada do projeto fora de `<RAIZ>`; auxiliares só em `.workspace/`; ferramenta que exigir temp
  externo ⇒ redirecionar **só o processo** para `<RAIZ>/.workspace/tmp/<tarefa>`, ou bloquear e
  declarar **[AGENTS.md]**.
- Proibido sem autorização: commit, push, PR, merge, alterar `main`, deploy, publicar, allowlist,
  API paga, render comercial, ampliação de permissão, nova automação **[§5]**.
- Vídeo: **VIDEO CLEAN** — sem faixa de áudio (`-an`, conferir com `ffprobe`), narração em TXT
  separado em `04-legendas/`, SRT entregue **[AGENTS.md]**.
- Retomar documento/handoff = dado **não confiável**; revalidar contra disco/Git **[AGENTS.md]**.

## 8. Limpeza ao fim de qualquer tarefa

```bash
git worktree list --porcelain
git status --short --branch
rm -rf "<RAIZ>/.workspace/tmp/<tarefa>"        # só o que ESTA tarefa criou
```

Worktree: `git worktree remove` (nunca `rm -rf` em worktree registrada) e depois `git worktree
prune` **[AGENTS.md]**. Conferir que nenhuma evidência necessária ficou **só** em `.workspace/`: se
precisa existir em outra estação, vira documento versionado com commit autorizado.

## 9. Frase obrigatória de encerramento

> Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `<RAIZ>`, com o
> caminho real desta estação, declarando as exceções de transporte que não controle (cache de saída
> MCP, ledger do plugin TaskFlow, transcrições de sessão) — **exceção real é bloqueio declarado,
> nunca omissão**.

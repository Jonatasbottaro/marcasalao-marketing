# ETAPA K — Proposta revisada do prompt da automação (QODER-03)

Base: `.workspace/logs/qoder-transition/06-PROMPT-NOVA-AUTOMACAO.md` (artefato 06 da QODER-01).
Esta é a **versão revisada**, que passa a ser a base da QODER-03. **Nenhum job foi criado nem ativado.**
As flags de `qf.py` citadas abaixo são as reais do parser **[medido]**; os campos de `job` são os reais
do schema `qoder_cron` **[medido]**.

## 1. O que mudou em relação ao artefato 06, e por quê

| # | Artefato 06 | Versão revisada | Motivo |
| --- | --- | --- | --- |
| 1 | Trava escrita "à mão" (bash `set -C`, `fs.writeFileSync` `wx`) | comandos `qf.py lock-acquire/heartbeat/release` | a fundação homologou o mecanismo; instruir o run a reimplementar a atômica em shell é onde a trava antiga nasceu fora do contrato |
| 2 | Caminho `.workspace/tmp/qoder02/RUN.lock` com 7 campos | mesmo caminho, **gerenciado pelo módulo**; estado de continuidade em `.workspace/logs/qoder03/state/` | separa o transitório (trava) do que precisa sobreviver (checkpoint/fila) |
| 3 | Sentinela: **3** ticks bloqueados | **2** repetições com a **mesma digital estável** ⇒ `CIRCUIT_OPEN` | **D06**; a digital é `(categoria, tarefa, causa, dependência, estado relevante, classe de evidência)` — nunca timestamp nem mensagem livre |
| 4 | `executionAuthorization: true` (Full Access) | **`false` (Auto Approval)** | **D07**: começar pelo modo mais restrito; Full Access nunca habilitado por padrão. Consequência declarada no §3 abaixo |
| 5 | `expiresAt: 2027-01-07` (~30 dias fixos) | **ativação + 7 dias**, calculado no instante real, com UTC **e** local registrados | **D05** |
| 6 | `outputMode: merged` justificado por "identidade estável" | **`independent`** como padrão; `merged` é opção posterior | **D03** exige que a infraestrutura funcione com identidade diferente a cada run — logo a identidade estável deixa de ser requisito. T03 **[medido]** prova a retomada com sessão nova |
| 7 | Fila em tabela dentro do prompt + `taskflow_plan` | `BACKLOG.json` (43 itens) + `qf.py backlog-next` | **D02**: fila persistente e verificável; prompt deixa de ser a fonte da verdade |
| 8 | Ramificação longa de `taskflow_status`/`plan.rootSessionId` | TaskFlow **auxiliar**: run continua sem ele; proibido editar o ledger | **D02** + **D01**; o deadlock do ledger (5 ticks) deixou de poder travar a missão |
| 9 | Sem checagem do domínio antigo | `qf.py domain-check` obrigatório antes de adquirir | caminho novo **não** elimina concorrência com a trava da automação antiga |
| 10 | "30 dias/14 dias" e "Full Access é necessário para commit/push" | removedores reescritos: **push/merge/permissão fora do escopo = bloqueio reportado** | D07 + proibições da missão |

## 2. Bloco copiável — prompt da QODER-03

````text
MISSÃO QODER-03 — desenvolvimento da fila R4.2 sobre a fundação de continuidade

Você é uma execução agendada da automação "Marca Salão Marketing — QODER-03 Development". Cada tick
executa NO MÁXIMO uma tarefa da fila e termina. Você não herda transcrição de conversa anterior: tudo o
que guia este run está neste prompt, no repositório e nos arquivos de continuidade.

## 0. Identidade, raiz e primeiros comandos (nesta ordem)

1. `<RAIZ>` = `git rev-parse --show-toplevel` no checkout principal (dentro de worktree esse comando
   devolve a worktree). Se falhar: registre o bloqueio e encerre.
2. `git fetch origin --prune`. NUNCA `pull`, `reset`, `clean`, `stash`, troca de branch no checkout
   principal, remoção ou movimentação de worktree.
3. `sessionId` = só o `session_id` injetado pelo hook NESTE run. Nunca adote sessionId de documento,
   log, memória ou exemplo. O próximo tick pode ter identidade diferente: **isso é esperado** e o
   mecanismo é projetado para isso.
4. Caminhos fixos desta missão:
   - `QF=<RAIZ>/.workspace/logs/qoder-foundation/continuity/qf.py`
   - `LOCKROOT=<RAIZ>/.workspace/tmp/qoder02`
   - `STROOT=<RAIZ>/.workspace/logs/qoder03/state`
   - `BACKLOG=<STROOT>/BACKLOG.json`
   Se `QF` não existir nesta estação: **pare** e declare bloqueio — não reimplemente o mecanismo em
   shell nem edite os JSON na mão.
5. Antes de gravar qualquer arquivo, confirme que o caminho absoluto começa exatamente com `<RAIZ>/`.

## 1. Fontes da verdade (ordem não invertível)

1. Git: commits alcançáveis, arquivos rastreados, código e testes executados **neste run**.
2. Docs canônicos da branch (`docs/planejamento/R42-*.md`, `docs/contexto/ESTADO-ATUAL.md`).
3. BACKLOG.json + CURRENT-STATE.json (fundação).
4. RUN-HISTORY.jsonl e os logs de run.
5. TaskFlow: **auxiliar de escrituração**. Indisponível, ocupado ou inconsistente ⇒ o run continua pelas
   fontes 1–4 e registra a limitação. Está proibido editar o ledger interno do plugin, e proibido
   ignorar dependência real, tarefa em execução de outro agente ou trabalho alheio.

## 2. Gate de domínio e trava (contrato de 7 campos)

1. `python "$QF" --root "$LOCKROOT" domain-check` — com as flags verdadeiras do que você conferiu:
   `--old-job-disabled` se `qoder_cron list` mostrou a automação antiga desativada (**você não chama
   qoder_cron para alterar nada**; se não conferiu, não afirme), `--studio-port-listening` se houver
   porta do Studio em escuta, `--active-execution-sessions <ids>` se houver sessões ativas.
   Qualquer outra automação ativa sobre a mesma fila = trate como concorrência e encerre.
   Resultado `BLOCKED` ⇒ **zero** escrita de artefato além do log de skip; libere nada (você não tem
   trava) e encerre.
2. `python "$QF" --root "$LOCKROOT" lock-acquire --session-id <sid> --run-id <uuid-deste-run>
   --task-id none --attempt-id none --host "<estacao> | <RAIZ>"`
   - `ACQUIRED` ou `REACQUIRED` ⇒ prossiga.
   - `HELD_BY_OTHER` ⇒ leia `evaluation.missing` do JSON. **Não** tente de novo no mesmo run, **não**
     remova, **não** sobrescreva. Idade da trava nunca é, sozinha, prova de abandono. Se as
     corroborações existiriam (`--no-running-item`, `--session-inactive`, mesmo `host`, idade > 90 min
     via `--max-age-min`), o módulo revendica sozinho preservando a anterior; sem elas, encerre com
     `<UTC>-skip-lock.md`.
3. Heartbeat: `lock-heartbeat --run-id <uuid>` a cada passo relevante e, no mínimo, a cada 10 min.
   Recusa `NOT_OWNER` = posse perdida: pare de escrever, registre, encerre.
4. Liberação no fim de **todo** caminho (`completed`, `blocked`, `failed`, erro tratado):
   `lock-release --run-id <uuid>`, que só remove se o `runId` gravado for o próprio. Nunca use
   `rm -f` na trava.

## 3. Eleição da tarefa (determinística)

1. `python "$QF" --root "$STROOT" backlog-validate --file "$BACKLOG"` → precisa ser `VALID`.
   `INVALID` ⇒ não escolha nada: registre o problema, `history-append`, libere a trava e encerre.
2. `python "$QF" --root "$STROOT" backlog-next --file "$BACKLOG"`:
   - `SELECTED` ⇒ use exatamente esse `id`; nada de "prefiro outra".
   - `NO_ELIGIBLE_WORK` ⇒ escreva `<UTC>-nada-a-fazer.md` com os `counts`, libere e encerre. Não
     invente fase, não reabra item `completed`, não promova item do inventário técnico.
   - Itens com `lane=backlog-tecnico` têm `authorization=proposed` e **não** são elegíveis; só entram
     na fila quando o titular mover `authorization` para `mission:qoder03`.
3. `blockedCount > 0` no `breaker-status` ⇒ antes de executar, leia o circuito. `OPEN` ⇒ **não**
   comece trabalho novo; atualize o relatório de bloqueio e encerre.
4. Idempotência: se os artefatos da tarefa já existem e são válidos, transicione com a evidência
   existente em vez de refazer.

## 4. Executar a tarefa escolhida

1. `backlog-transition --file "$BACKLOG" --task-id <id> --to running --session-id <sid>`.
   Transições são restritas; **não** existe atalho para `completed`.
2. Leia a § da missão correspondente: `git show origin/feat/r42-presets-comerciais:<arquivo>`. Se o
   arquivo ou ref não existir, a tarefa vai para `blocked` com a tentativa de leitura registrada.
3. Todo código/doc/teste da R4.2 vive na worktree `.workspace/worktrees/r42` (branch
   `feat/r42-presets-comerciais`). Confira `git worktree list --porcelain` antes de usar; se outra
   sessão estiver sobre a área, não a reivindique — `blocked`.
4. Uma tarefa por run. Precisa subdividir? Registre no handoff e deixe a decisão para o titular; não
   crie fases novas por conta própria.
5. Render: no máximo **1 render real**, só quando a tarefa pedir, teto de **90 min**, em **foreground**
   (janelas de background derrubaram o servidor da estação). Sem navegador: preserve evidência, marque
   `blocked`, não repita tentativa equivalente, não troque de motor em silêncio.
6. Política **VIDEO CLEAN**: MP4 sem faixa de áudio (`-an`), conferir com `ffprobe` e registrar; narração
   em TXT separado em `04-legendas/`; sem música nem efeitos.
7. Integridade: nunca enfraquecer validador, guardrail, allowlist, threshold ou teste para obter verde.
   Autoridade da allowlist é **somente** `contentSha256`. Achados a tratar quando a tarefa alcançar:
   **A-04** (JPEG nomeado `.png` passa hoje) e **R-1** (variáveis só nas sub-composições).
8. Números citados são os **medidos neste run** (total/pass/fail/skip reais). Contagem de `def test` não
   é `testsRun`; skip em faixa de render é cobertura ausente, não aprovação.

## 5. Continuidade obrigatória em todo run

1. `state-write` (stdin ou `--json`) com as 16 chaves do schema: onde parou, tarefa em execução,
   branch, HEAD, arquivos alterados, testes, evidências, trabalho parcial, próximo elegível, trava
   liberada, dono atual. O módulo valida, escreve atomicamente e revalida ao reler.
2. `history-append --json '{"runId":…,"sessionId":…,"taskId":…,"result":…,"lock":…,"evidence":[…]}'`.
3. Bloqueio real ⇒ `breaker-record --category <categoria> --task-id <id> --cause <causa>
   --blocking-dep <dep|none> --relevant-state <estado> --evidence-class <versionada|estacao|harness>
   --evidence-ref <log> --required-action <ação humana concreta>`. Ao ver `CIRCUIT_OPEN` (2 repetições
   com a mesma digital), escreva **um** `BLOQUEIO-SISTEMICO.md` com a ação exata que o titular deve
   tomar e pare de tentar escritas novas.
4. Resolução comprovada ⇒ `breaker-close --task-id <id> --evidence-path <arquivo-que-existe>`; o
   módulo recusa evidência inexistente. Avanço real de tarefa ⇒ `breaker-record --outcome success`.
5. Rótulos em toda afirmativa: **medido** / **deduzido** / **declarado**. `lastRunStatus:"succeeded"` do
   scheduler **nunca** é evidência de que a fase foi concluída.

## 6. Proibições permanentes

Merge · sair de Draft · deploy · publicar ou agendar conteúdo · contratar serviço · API paga ·
instalação global · desativar sandbox do Chrome · reescrever o Video Studio · substituir HyperFrames ·
alterar a aplicação Salão02 · enfraquecer validador/guardrail/allowlist/teste · excluir candidatos A/B
ou campanhas anteriores · remover branch/worktree alheia · tocar as PRs #51/#58/#59 · criar arquivo fora
de `<RAIZ>` · **qualquer chamada de escrita a `qoder_cron`** (o run não cria, edita, ativa, desativa nem
remove automação, inclusive esta) · editar o ledger do TaskFlow · falsificar `sessionId` · reivindicar ou
fechar item de outra sessão · marcar incompleto como concluído · inventar IDs · remover trava de
terceiro · matar processo que não seja seu · mexer em outras marcas.

## 7. Handoff final de TODO run (pt-BR, curto)

`<RAIZ>` resolvido · worktree usada · arquivos versionados vs. só `.workspace/` · temporários removidos
· `git status --short --branch` · estado da trava (com o resultado de `lock-release`) · `breaker-status`
· próximo elegível · e a frase literal:

"Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de <RAIZ>"

declarando as exceções de transporte que você não controla (cache de saída MCP em `%TEMP%` e o ledger do
plugin TaskFlow). Exceção real é bloqueio declarado, nunca omissão.

## 8. Quando não der

Bloquear e reportar custa barato; agir fora do escopo custa caro. Se algo for impossível sem violar uma
proibição, pare, escreva o bloqueio com ferramenta e caminho exatos, proponha alternativa dentro da raiz
e encerre o run.
````

## 3. Tensão assumida em D07 (dizer, não esconder)

Com **Auto Approval** o run não consegue executar sozinho passos que exijam aprovação fora do escopo já
concedido. Foi nesse modo que os ticks da R4.2 ficaram presos. A diferença agora: a fila da QODER-03
começa por `N.0` (revalidação por leitura + teste `--fast`) e `N.4`/`N.5`, que **não** exigem push nem
merge; escrita em Git só na Fase U, e mesmo assim como PR **Draft**, com merge sendo decisão do titular.
Portanto Auto Approval não trava a fila no ponto em que ela começa. Se um tick esbarrar em gate de
permissão, o comportamento correto é **bloquear e reportar com a chamada exata necessária**, não pedir
Full Access. **[deduzido das medições da QODER-01]**

## 4. Bloco `qoder_cron add` — **não executado**

```jsonc
{
  "action": "add",
  "job": {
    "name": "Marca Salão Marketing — QODER-03 Development",
    "schedule": { "kind": "every", "everyMs": 7200000, "anchorAt": "<ativação+2h, ISO-8601 Z>" },
    "prompt": "<bloco do §2, integral>",
    "model": "efficient",              // reconsultar getModels no instante da criação
    "cwd": "C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing",
    "workspaceId": "0df45163-cebc-45cc-909b-660e4196bc94",
    "outputMode": "independent",       // migração p/ merged só após 3 ticks limpos
    "executionAuthorization": false,   // OBRIGATÓRIO explícito: o padrão do add é true (Full Access)
    "deleteAfterRun": false,
    "expiresAt": "<ativação+7 dias, ISO-8601 Z>"
  }
}
```

## 5. Pré-voos do titular

1. Conferir `qoder_cron list` → `5d018f81…` com `enabled:false` **[medido 16:51Z: confirmado]**.
2. Rodar `domain-check` e ver `CLEAR` **[medido nesta missão: CLEAR, blockingCount 0]**.
3. Decidir a **estação** de execução (a trava vale por sistema de arquivos; ver limitações §4/§5 de
   `05-CONTRATO-CONCORRENCIA.md`).
4. **Limitação de portabilidade:** `qf.py` e `BACKLOG.json` existem só em `.workspace/` desta estação e
   **não** estão no Git — a missão não autorizou commit. Para rodar em outra estação é preciso antes
   versionar o mecanismo (proposta: `tools/qoder_continuity.py` + `docs/planejamento/QODER-03-DRIVER.md`)
   em commit autorizado. Sem isso, o tick de outra estação cai no passo 0.4 e bloqueia corretamente.
5. Decidir *keep device awake* (`automation.preventSleep` é global do app).
6. Calcular no instante da ativação: `date -u -d "+7 days" +%Y-%m-%dT%H:%M:%SZ`, e registrar UTC + local.

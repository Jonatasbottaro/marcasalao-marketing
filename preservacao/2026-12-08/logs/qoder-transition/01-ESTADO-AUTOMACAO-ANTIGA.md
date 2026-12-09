# 01 — Estado da automação anterior (MISSÃO QODER-01, ETAPA A)

Medições desta sessão (`30051992-5fc6-4e1f-918b-e375f352f681`), em UTC. Raiz oficial resolvida por
`git rev-parse --show-toplevel` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

## 1. Inventário completo das automações da estação

Ferramenta: `mcp__builtin__qoder_cron`, ação `list` (somente-leitura). Chamada às **15:45:00Z** (antes da
desativação) e às **15:45:2xZ** (resposta do `disable`), reconfirmada às **15:46:5xZ** com novo `list`.

**Resultado: existe exatamente UMA automação cadastrada nesta estação, e ela pertence a este projeto.**
Não há automação de outros projetos a preservar nem a desativar, e não existe segunda automação R4.2 duplicada.

| campo | valor medido |
|---|---|
| Nome | `R4.2 — driver de presets comerciais (a cada 1h)` |
| ID | `5d018f81-f900-4e98-92f3-77791a119f64` |
| `productMode` | `coding` |
| `agentId` | `agent:default` |
| Frequência | `schedule.kind = every`, `everyMs = 3600000` (1 h), `anchorAt = 2026-12-06T17:10:00Z` |
| Diretório de trabalho | `executionScope.cwd = C:\Users\Usuario\Documents\GitHub\marcasalao-marketing` |
| Escopo | `kind = workspace`, `workspaceId = 0df45163-cebc-45cc-909b-660e4196bc94` |
| Modo de execução | local (implícito: `cwd`/`workspaceId` presentes e `permissionMode` salvo); `outputMode = independent` |
| Autorização | `executionPolicy.permissionMode = "auto"` → Auto Approval (**não** Full Access) |
| Modelo | `model = "efficient"` (pino da criação) |
| Expiração | `expiresAt = null` (sem data limite) |
| `deleteAfterRun` | `false` |
| `revision` | 3 |
| Criada em | `createdAt = 1796576964947` → **2026-12-06T17:09:24.947Z** |
| Anexos / Skills / Plugins / Conectores / Agentes | todos **listas vazias** (`attachments: []`, `selectedSkillNames: []`, `selectedPluginIds: []`, `selectedConnectorIds: []`, `selectedAgentNames: []`) |
| Prompt configurado | acessível e íntegro — texto completo retornado pelo `list` (≈ 6,6 kB), preservado sem alteração |

Observação relevante para a próxima fase: a automação **não fixa Skill, conector nem agente** — todo o contexto
normativo dela vem do texto do prompt e dos arquivos que o prompt manda ler. Isso é uma fragilidade registrada
na §5 abaixo.

## 2. Estado antes da desativação (medição 15:45:00Z)

```
enabled: true
pauseReason: null
nextRunAt: 2026-12-07T16:10:00Z
runningAt: null
lastRunAt: 2026-12-07T15:10:00.018Z
lastRunStatus: "succeeded"
lastDurationMs: 395850  (6 min 35 s → término ~15:16:35Z)
consecutiveFailures: 0
```

**Execução ativa: nenhuma.** `runningAt = null` antes e depois da operação, portanto não houve tick em curso a
preservar nem a encerrar — o requisito do §5 da missão ("se houver execução ativa, preserve-a até um ponto
seguro") estava satisfeito por ausência de execução, não por intervenção minha.

## 3. Operação executada e estado depois

- Mecanismo oficial usado: `mcp__builtin__qoder_cron` com `{action:"disable", jobId:"5d018f81-f900-4e98-92f3-77791a119f64"}`.
- **Não** usei `remove`. **Não** editei o prompt (`update`). **Não** desativei nada de outro projeto (não existe).
- Estado retornado pela ferramenta e reconfirmado por `list` independente às 15:46:5xZ:

```
enabled: false
pauseReason: "manual"
nextRunAt: null
runningAt: null
updatedAt: 1796658100712 → 2026-12-07T15:41:40.712Z
revision: 3 → (incrementado pela própria operação de disable)
```

`nextRunAt` passou de `16:10:00Z` para `null`: o disparo das 16:10Z **não vai acontecer**. Dois ticks teriam
queimado antes desta nota produzir efeito (16:10Z e 17:10Z).

Preservação: definição, prompt, modelo, escopo, histórico de execuções e os três campos de resultado do último
tick continuam no registro da automação. A operação é reversível com `{action:"enable", jobId:…}` — **não
executada aqui**, porque §12 da missão proíbe reativar.

## 4. Contraste entre "sucesso do agendador" e progresso real

O campo `lastRunStatus` do tick das 15:10Z é **`succeeded`**, com 6 min 35 s de duração. O artefato que esse run
produziu é `.workspace/logs/r42/runs/2026-12-07T1510Z-nada-a-fazer-bloqueio-7o-tick.md`, cujo título é
"7º bloqueio consecutivo" e que declara **zero transições de TaskFlow, zero commits, zero push**. É a
confirmação empírica da regra do §7/§13 da missão: o status do agendador mede "a conversa terminou sem erro",
não "a fase foi executada". Classifiquei o trabalho real na ETAPA C a partir de ledger + Git + arquivos, não do
`lastRunStatus`.

## 5. Historico de execuções: o que se consegue ver e o que não se consegue

- **Não verificável pelo agente**: a interface de Run history da automação. `manage_app_setting` expose os campos
  `automation.peerRead.listRuns` com `available: false` / `agent.executable: true→false` — a listagem de execuções
  é da interface gráfica, e a mim cabe documentar a limitação (missão §5: "informe exatamente qual operação o
  titular deverá executar pela interface gráfica"). O caminho humano: **Home → Automations → "R4.2 — driver de
  presets comerciais" → Run history**.
- **Verificável por evidência em disco** (e foi): 80 arquivos em `.workspace/logs/r42/runs/`, que registram a
  série de ticks de 07/12 — 06:16Z (bloqueio), 07:10Z, 07:14Z (colisão), 08:12Z, 09:10Z, 10:10Z, 10:11Z (nota da
  vigia), 11:10Z, 15:10Z, 15:14Z. Os ticks de **12:10Z, 13:10Z e 14:10Z não produziram arquivo** (medido por
  `find` vazio na janela 12:15Z–15:06Z pela sessão vigia às 15:12Z; o contador do agendador mostrava
  `consecutiveFailures: 4` com `lastRunStatus: failed` e `lastError {"type":"execution-failure","reason":"temporary"}`).
- Contradição aparente resolvida: às 15:12Z o agendador registrava 4 falhas consecutivas (ticks 12:10Z–15:10Z);
  às 15:45Z o registro final do mesmo dia é `succeeded` com `consecutiveFailures: 0`. Ou seja, o tick de 15:10Z
  foi o que voltou a completar — e completou sem avançar a fila.

## 6. Falhas de projeto encontradas na própria definição do job (diagnóstico, não alteradas)

O prompt salvo contradiz o contrato versionado `docs/planejamento/R42-DRIVER.md` (commit `1634bd6`,
06/12 17:28:54Z) em quatro pontos, todos na direção de uma trava mais fraca:

| ponto | contrato | prompt do job |
|---|---|---|
| criação da trava | criação exclusiva `wx`/`noclobber`, "**Nunca `>` simples**" | "reivindique **sobrescrevendo**"; "Sem trava, crie-a agora" sem primitiva nem campos |
| identidade da posse | par (`sessionId`, **`runId`**) | só `sessionId` e `taskId` |
| liberação | comparar o **`runId`** lido | comparar o **`sessionId`** |
| abandono | "idade nunca é, sozinha, prova de abandono" + 4 corroborações | idade < 90 min como gatilho |

Consequência material medida: no tick de 10:10Z a trava foi criada por `>` com 4 campos (regresso registrada em
`runs/2026-12-07T1011Z-regressao-formato-RUN.lock-tick-1010Z.md`) e corrigida pelo próprio run às 10:13:11Z; no
tick de 11:10Z a liberação nunca aconteceu e a posse ficou **3 h 59 min** no disco com heartbeat congelado.

Duas lacunas de apontamento no prompt, ambas medidas nesta estação:
1. `planSessionId = 3bcd1d6a-5b2b-4295-8d13-96604025ee63` **não é** a raiz atual do plano (a raiz real é
   `62da5fb5-…`; `3bcd1d6a…` está em `qoderPreviousRoots`). Reproduce `forbidden` — verifiquei por mim.
2. O caminho canônico do contrato, `docs/planejamento/R42-DRIVER.md`, **não existe no checkout principal**
   (main local em `7f1c7ff`, 252 atrás) — só na branch `feat/r42-presets-comerciais`. Como o `cwd` do job é o
   checkout principal, um run que abra o caminho literal do prompt não encontra o contrato e fica apenas com a
   redação fraca da instrução do agendador.

Nada disso foi corrigido por mim: alterar o prompt do job está fora das autorizações da QODER-01.

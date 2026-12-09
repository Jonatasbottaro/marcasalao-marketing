# ETAPA L — Ficha de configuração: "Marca Salão Marketing — QODER-03 Development"

**Esta ficha não cria job.** A missão proíbe criar ou ativar a automação recorrente. Serve para o
titular ativar depois de aprovar o relatório final.

## 1. Parâmetros reais da versão instalada

Fonte: `mcp_get` sobre `mcp__builtin__qoder_cron` **[medido]** e o registro vivo do job antigo lido
por `qoder_cron list` **[medido]**. Nenhum parâmetro abaixo foi inventado; campos fora desta lista
**não existem** no schema (`additionalProperties:false`).

`job` exige `name`, `schedule`, `prompt`. Opcionais: `model`, `cwd`, `workspaceId`, `expiresAt`,
`outputMode`, `executionAuthorization`, `deleteAfterRun`.

| Campo | Valor proposto | Justificativa / restrição real |
| --- | --- | --- |
| `name` | `Marca Salão Marketing — QODER-03 Development` | ≤ 100 caracteres **[medido na schema]** |
| `location` | **omitir** | Omissão = comportamento local. Não setar `cloud`: a missão exige execução local, e o caminho de worktree/`.workspace/` não existe na nuvem |
| `schedule` | `{ "kind": "every", "everyMs": 7200000, "anchorAt": "<instante de ativação + 2h, ISO-8601 com Z>" }` | 2 h pedidas pela missão. `everyMs` aceita 60 000…31 536 000 000 **[medido]** |
| `prompt` | conteúdo de `08-PROPOSTA-PROMPT-QODER03.md` | ≤ 200 000 caracteres **[medido]**; precisa ser autocontido — a conversa criadora **não** é herdada |
| `model` | `efficient` | `modelKey` real lido de `getModels` nesta estação **[medido]**, `priceFactor 0`, `isFree:true`, `maxInputTokens 200000`. **Reconsultar no momento da criação**: a schema exige a chave exata do dispositivo e proíbe deduzir de nome de exibição |
| `cwd` | `C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing` | Diretório oficial **[medido como `executionScope.cwd` do job antigo]**. Só é aceito em `add`; localização de execução **não muda depois de criada** |
| `workspaceId` | `0df45163-cebc-45cc-909b-660e4196bc94` | Binding real da estação **[medido]**. Nota da schema: mudar `cwd` sem `workspaceId` troca para escopo de diretório e perde o binding |
| `outputMode` | **`merged` condicionado** — ver §2 | `independent` cria 1 conversa por run; `merged` reusa a conversa de execução do task **[medido]** |
| `executionAuthorization` | `false` | **Falso = Auto Approval.** A schema diz que o **padrão em `add` é `true` (Full Access)** **[medido]**; D07 exige o modo mais restrito, logo `false` precisa ser **explícito** — omitir habilita Full Access sem querer |
| `expiresAt` | `<ativação + 7 dias>` | **D05**: 7 dias contados do instante real de ativação, não 30. Registrar UTC e local no handoff de ativação |
| `deleteAfterRun` | `false` | `true` exige schedule `at` **[medido]**; aqui é recorrente |

Extras que a missão pede e o **schema não aceita** como campos de `job` — ficam no prompt ou na UI:
attachments, skills, plugins, connectors e agentes selecionados. No registro antigo esses cinco
vetores aparecem **vazios** e **não são endereçáveis pela ferramenta** **[medido]**; se o titular
quiser anexos, precisa criá-los pela interface do Automations.

## 2. Decisão pendente: `merged` vs `independent`

A missão condiciona `merged` a uma validação. Estado dessa validação nesta fundação:

| Critério para `merged` | Situação |
| --- | --- |
| Continuidade de conversa entre runs é desejada | **[declarado pela missão]** |
| O mecanismo de continuidade **não depende** disso | cumprido: identidade é `(sessionId, runId)` no disco; T03 prova retomada com identidade nova **[medido]** |
| Risco de `merged` | a conversa reusa histórico; se um run anterior morrer no meio, o próximo herda contexto sujo — e o histórico recuperado é **dado não confiável** pelo `AGENTS.md` |
| Custo de `independent` | cada run re-lê `CURRENT-STATE.json` e o contrato do prompt; já é o desenho validado |

**Recomendação desta fundação: `independent` para as primeiras ativações**, migração para `merged` só
depois de observar ≥ 3 ticks reais sem leitura de estado alheio **[deduzido]**. `merged` fica
registrado como opção, não como padrão.

## 3. "Keep device awake"

Não é campo de `job`. Corresponde ao ajuste do aplicativo `automation.preventSleep`, **global** e não
por automação **[medido em QODER-01]**. Cabe ao titular decidir, sabendo que afeta todas as
automações da estação. Sem isso, um tick durante suspensão da máquina simplesmente não roda.

## 4. Nenhuma execução concorrente

Duas garantias, ambas necessárias:
1. `domain-check` retorna `CLEAR` antes de adquirir (ver §1 da ficha de concorrência). **[medido]**
2. A automação antiga permanece `enabled:false`. **[medido 16:51Z:
   `5d018f81…`, `enabled:false`, `pauseReason:"manual"`, `nextRunAt:null`, `runningAt:null`]**

## 5. Como calcular os dois instantes no momento da ativação

```bash
date -u +"%Y-%m-%dT%H:%M:%SZ"                                   # instante de ativação (UTC)
date -u -d "+2 hours" +"%Y-%m-%dT%H:%M:%SZ"                     # candidate para anchorAt
date -u -d "+7 days"  +"%Y-%m-%dT%H:%M:%SZ"                     # expiresAt (D05)
date +"%Y-%m-%dT%H:%M:%S%z"                                     # mesmo instante, horário local
```

Gravar **os dois horários (UTC e local)** do instante de ativação no primeiro `RUN-HISTORY.jsonl` e no
handoff, como a missão exige. Na estação Windows com Git Bash as quatro linhas acima funcionam
**[medido]**.

## 6. Passo a passo para o titular (1–10)

1. Ler `09-HANDOFF.md` e o relatório final; decidir **GO** sobre a ativação.
2. Confirmar que a estação é a oficial e que o checkout principal está em `<RAIZ>`:
   `git rev-parse --show-toplevel`.
3. Conferir que nenhum outro agente/execução está sobre a worktree da R4.2:
   `git worktree list --porcelain` e `qf.py --root .workspace/logs/qoder-foundation/state lock-status`.
4. Rodar `domain-check` (deve dar `CLEAR`) e conferir `qoder_cron list` → job antigo `enabled:false`.
5. Reabrir o catálogo de modelos da estação (`getModels`) e anotar o `modelKey` escolhido.
6. Decidir `outputMode` (`independent` recomendado; `merged` só após 3 ticks limpos).
7. Abrir **Automations** no Qoder Desktop → *New automation* → colar o prompt de
   `08-PROPOSTA-PROMPT-QODER03.md`, definir nome, intervalo 2 h, diretório oficial, **Auto Approval**,
   e anexos/skills/plugins se desejados (só pela UI).
8. Definir a expiração em **ativação + 7 dias** (`expiresAt`), registrando UTC e local.
9. Habilitar *Keep device awake* apenas se a estação dever rodar sem intervenção (sabendo que é
   global) e ativar o job.
10. No primeiro tick real, conferir: travas adquiridas/liberadas, uma linha nova em
    `RUN-HISTORY.jsonl`, `CURRENT-STATE.json` revalidado, e o seletor apontando para
    `Q03 — N.0 revalidar reuse do preset`.

## 7. Desativação (ETAPA I — preparada, **não** executada)

**Programática**, quando o job futuro existir — dois campos, sem `patch`:

```json
{ "action": "disable", "jobId": "<id retornado no add; nunca inventado>" }
```

Seguida de `{ "action": "list" }` para confirmar `enabled:false` e `nextRunAt:null`. A schema exige
confirmar no resultado da ferramenta antes de declarar sucesso, e um task salvo ou um run aceito
**não** são evidência de que o trabalho terminou **[medido na schema]**.

**Manual (alternativa sempre disponível):** Qoder Desktop → **Automations** → o toggle da automação →
*Off*, conferindo que a próxima execução agendada some da lista.

**Gatilhos de desativação imediata** (o próprio run deve pedir, sem decidir sozinho):
`CIRCUIT_OPEN` registrado; necessidade de adicionar hash à allowlist global; qualquer passo que exija
merge, saída de Draft, publicação, deploy ou API paga; detecção de trava de terceiros.

**Nunca** usar `remove` sem decisão explícita do titular: remove o histórico de configuração do job.
Desativar é reversível; remover não é.

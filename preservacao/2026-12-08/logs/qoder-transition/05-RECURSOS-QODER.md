# 05 — Matriz de recursos do Qoder (MISSÃO QODER-01, ETAPA G)

Medido nesta estação em 2026-12-07T15:30Z–15:56Z, sessão `30051992…`. Nada foi inventado: cada linha cita a
ferramenta ou o schema de onde o fato saiu. Legenda —
**T** = disponível e testado por mim · **I** = disponível apenas pela interface · **D** = disponível, não testado
· **X** = indisponível · **N** = não comprovado.

## 1. Automations

| recurso | estado | base da medição |
|---|---|---|
| Criar automação (agência local) | **T** (schema lido; **não executado** — §12 proíbe) | `mcp_get` de `mcp__builtin__qoder_cron`: `action: list/add/update/remove/run/enable/disable`; `job` exige `name`+`schedule`+`prompt` |
| Criar pela interface (Home → Automations) | **I** | documentação oficial + existente nesta estação (a job atual foi criada assim) |
| Listar automações | **T** | `qoder_cron {action:"list"}` → 1 registro (o do projeto), chamado 3× |
| **Run locally** | **T** | o job ativo tinha `cwd` + `workspaceId` salvos e foi executado localmente 7+ vezes hoje (evidência: logs em `.workspace/logs/r42/runs/` dentro desta máquina) |
| **Run in cloud** | **N** | `location:"cloud"` existe no schema do `add`, mas **nenhum job cloud nesta estação** e a elegibilidade da conta não foi testada (testar criaria automação → vedado) |
| **Independent task** | **T** (como configuração) | `outputMode:"independent"` salvo no job; 12 sessões diferentes produzidas (medido no ledger: 12 `executionSessionId` distintos) |
| **Merged task** | **D** | `outputMode:"merged"` aceito pelo schema; nunca usado nesta estação |
| **Execution authorization** | **T** (como configuração) | `executionPolicy.permissionMode:"auto"` no job = Auto Approval; `true` = Full Access (texto do schema). Rodou de fato sem aprovação humana (commits `1b2cdbe` etc. provam) |
| **Schedule** — `at` | **D** | schema: `kind:"at"` + `at` ISO-8601 futuro |
| **Schedule** — `every` | **T** | job usava `everyMs:3600000`, `anchorAt:2026-12-06T17:10:00Z`; 7 ticks observados |
| **Custom cron** (`kind:"cron"`) | **D** | schema: `expression` (5 campos), `timeZone` IANA, `weekInterval` **const 2** com `weekAnchor`; `weekdays` 0–6 exigindo `timeZone` |
| Intervalo mínimo | **T** (limite conhecido) | local: `everyMs ≥ 60000`; cloud: ≥ 60 min (descrição da ferramenta) |
| **Run now** | **D** | `action:"run"` — "requests immediate execution; it does not wait for the work to finish" |
| **Run history** | **X** para o agente / **I** para o titular | `manage_app_setting`: `automation.peerRead.listRuns` → `available:false`/`agent.executable:false`. Caminho humano: Home → Automations → job → Run history |
| **Pause / disable** | **T** | `disable` executado às 15:41:40Z → `enabled:false`, `pauseReason:"manual"`, `nextRunAt:null`; `enable` disponível no schema (não chamado) |
| **Expiration date** | **D** | `expiresAt` no `job` e no `patch`; `patch.expiresAt:null` limpa. O job não usava — razão do loop infinito |
| **Keep device awake** | **T** (lido) | `automation.preventSleep` = **`true`** (default `false`, `writable:true`, escopo **do app**, não por automação) |
| Anexos/Skills/Plugins/Conectores/Agentes via MCP | **X** pela agência | o schema do `add` tem `additionalProperties:false` e **não expõe** `attachments`, `selectedSkillNames`, `selectedPluginIds`, `selectedConnectorIds`, `selectedAgentNames` — mas o **registro salvo** tem esses campos (vieram vazios). Logo: só a interface os preenche |
| Modelo | **T** (lido) | `model:"efficient"` salvo; catálogo obtido por `manage_app_setting {action:"invoke", key:"chat.sessions", operation:"getModels", params:{}}` (sem `params:{}` devolve `CONFIG_INPUT_INVALID`) |
| Alterar local de execução depois | **X** | "An automation's execution location cannot be changed after creation" |

## 2. TaskFlow (plugin `qoder-taskflow` v0.1.0)

| recurso | estado | base |
|---|---|---|
| 18 ferramentas MCP (`status`, `panel`, `plan`, `attach`, `add`, `update`, `cancel`, `focus`, `reorder`, `start`, `claim`, `assess`, `progress`, `complete`, `wait`, `resume`, `pause`, `notifications`) | **T** (listagem) / **D** (a maioria) | `mcp_list {server:"taskflow"}`; eu exercitei `status` e `attach` por chamada real |
| Ledger durável em JSON | **T** | lido: `revision 144`, 1 plano, 65 itens, 142 eventos, `sessions` 14, `outbox` 54 |
| Painel visual | **D** | `capabilities.panel = "mcp-apps"` (`taskflow_panel` exposto) |
| Delegação para sub-conversa | **D** | `capabilities.delegation = "qoder-native-chat-session"`; exige `create_chat_session` + `claim` pela sub-sessão |
| **Recovery de item órfão** | **X** | **não há `taskflow_recover`** entre as 18 ferramentas; no bundle, `recover()` tem **0 pontos de chamada** (busca `recover` = 3 ocorrências: 1 mensagem de erro, 2 = definição+fim do corpo; `hook.cjs` = 0) |
| Watchdog / retomada automática | **X** | `automaticWake: false` (medido no `taskflow_status`) + nenhum call site de recuperação |
| Sidebar nativa / registro nativo de sessões | **X** | `capabilities.nativeSidebar:false`, `nativeRecordSessions:false` |
| Concorrência | **T** (lido) | `limits {maxDepth:2, maxConcurrent:2, maxTasks:200}` |
| `projectPath` obrigatório por chamada | **T** | com barras invertidas → `ENOENT realpath`; com barras normais → ok |

## 3. Continuidade e execução

| recurso | estado | base |
|---|---|---|
| Conversas: `create_chat_session`, `fork_chat_session`, `read_chat_session`, `list_chat_sessions`, `wait_chat_sessions`, `stop_chat_session` | **T** (leitura) / **D** (escrita) | `read_chat_session(62da5fb5…)` → `cold`, contagens 0. **Nota medida**: `list_chat_sessions` **oculta** conversas de execução — ausência na listagem não prova ausência da conversa |
| Subagentes (`Agent`) | **D** nesta missão | tipos disponíveis no harness (Explore, Plan, general-purpose, revisores de PR, etc.); **não** dispatchei nenhum neste turno — a missão é de diagnóstico e as evidências exigiam leitura direta pelos meus próprios instrumentos |
| Skills | **T** | `superpowers:using-superpowers` injetado no start; `qoder-helper:skills` usado no turno 1; listagem viva no prompt de sistema |
| Hooks | **T** | o `UserPromptSubmit` injeta `sessionId` e `projectPath` reais do TaskFlow (foi assim que obtive `30051992…`) |
| Colaboração/Issues (CLI de collaboration) | **D** | ferramentas `collaboration-cli` expostas; não exercitadas (fora do escopo) |
| Git / GitHub | **T** | `git` (fetch, log, worktree, diff) e MCP `GitHub` (search) + REST com token do credential helper — o token nunca foi impresso |

## 4. Implicações objetivas para a QODER-02

1. **Criar a automação por MCP não permite fixar Skill, conector nem anexo** — só a interface permite. Se a nova
   estratégia depender de skill específica, ela precisa ser citada **dentro do texto do prompt** (≤ 200.000 chars)
   ou o job tem de ser criado pela UI.
2. **Sem `expiresAt`, um loop local é infinito.** A estação prova o custo: 7 ticks, 0 progresso, 4 falhas
   consecutivas não produzindo nem artefato.
3. **`merged` é o único mecanismo nativo que estabiliza a posse do plano** sem depender de `attach` a cada hora
   (ver relatório 04 §5.1) — mas nunca foi testado aqui: classifico como **D**, não **T**.
4. **Não existe recuperação de item órfão no plugin v0.1.0.** Qualquer automação que dependa do TaskFlow precisa
   de uma convenção própria de destravamento (por exemplo: o tick verifica se o dono do item `running` está
   `cold` e **para de rodar e notifica**, em vez de tentar reivindicar) — e convém reportar o `recover()` não
   ligado ao fabricante.
5. `preventSleep` é **global do app** e já está `true`: não é uma alavanca por automação, e não explica nem
   resolve as janelas de background que derrubaram o servidor MCP.

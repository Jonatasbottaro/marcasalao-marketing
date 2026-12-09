# 04 — Handoff para a próxima fase (MISSÃO QODER-01, ETAPA F)

Destinatário: MISSÃO QODER-02 — Fundação da Nova Automação. Este documento é **estado real medido em
2026-12-07T15:42Z–15:52Z**, não plano de trabalho. Fontes: relatórios 01–03 desta pasta, Git, ledger do TaskFlow
e GitHub API.

## 1. Onde o projeto está

| item | valor |
|---|---|
| Raiz oficial (`git rev-parse --show-toplevel`) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Branch do trabalho R4.2 | `feat/r42-presets-comerciais` |
| HEAD da branch (local == origin) | **`1b2cdbe`** |
| Diferença vs `origin/main` | 50 commits · 159 arquivos · **+25.016 / −20** |
| PR da branch | **inexistente** (nenhum PR aberto com esse head) |
| Worktree | `.workspace/worktrees/r42` — limpa (`status --porcelain` vazio), em dia com o remoto |
| CI na branch | 32 runs de push, **todos success** (24 local-render, 6 contratos platform, 2 Astryx UI) |
| Checkout principal | `main` @ `7f1c7ff`, **252 atrás** do remoto, sujo em 8 entradas — **decisão do titular, não tocada** |
| Automação antiga | `5d018f81-f900-4e98-92f3-77791a119f64` → `enabled: false`, `pauseReason: "manual"`, `nextRunAt: null` |

## 2. Trabalho preservado (nada foi descartado)

- **37 commits R4.2** (27 `presets` + 7 `r42` + 3 `queue`) com 14 fases fechadas: A–M e N.1–N.3.
- **Código**: `platform/src/` (validate-preset 1.127 linhas, studio_presets em `tools/` 1.381,
  preset-media-verify 302, preset-variables 177, validate-preset-cli 102, validation-report 47) e
  `tools/studio_queue.py` (+167), `tools/video_studio.py` (+41).
- **Testes**: 14 arquivos novos em `platform/tests/` (≈4.3k linhas) + `tools/tests/test_studio_engine_consistency.py`
  (367/10 testes) + `test_studio_preset_identity.py` (177/15) + 4 scripts de prova (1.639 linhas somadas).
  Os dois testes unitários **estão** ligados em `tools/run_tests.py:88,90`; os 4 scripts de prova **não** estão em
  workflow nenhum.
- **Documentação versionada**: 15 arquivos `docs/planejamento/R42-*.md` (missão, contrato do driver, contrato de
  preset, arquitetura, auditoria, skills e Fases G–N).
- **Evidência de execução**: 80 arquivos em `.workspace/logs/r42/runs/` + 14 docs em `fases/` + o resíduo
  preservado `RUN.lock.orphan-2026-12-07T1111Z.txt`.
- **Preset comercial**: `presets/pc-saas-product-showcase/1.0.0.json` + instância de exemplo em
  `platform/examples/presets/`; allowlist com 5 hashes sha256 em `tenants/marca-salao/guardrails.json`.
- **Da mesma branch, de missões anteriores**: 13 commits R4/R4.1 (pacote de avaliação, candidato C, narrativa
  PT-BR) com PRs #58 e #59 em Draft esperando aceite do titular.

## 3. O que falta na R4.2 (nada disso é ambiguidade: está no ledger)

1. **N.4** `T-064` — fluxo operacional pelo Studio (navegador + janela de render).
2. **N.5** `T-065` — testes negativos de campo; carrega o **defeito A-04** (JPEG nomeado `.png` passa hoje em
   `platform/src/preset-media-verify.ts`).
3. **O…V** `T-055`…`T-062` — testes automatizados, renderizações reais, QA visual, experiência do operador,
   entregas físicas, documentação, PR Draft, relatório final/parecer. **Nenhum MP4 de campanha R4.2 existe.**
4. Dívidas registradas: **R-1** (variáveis só nas sub-composições, `R42-FASE-J.md` §12), **item 0 da Fase K não
   eliminado** (módulo sem primitiva de hash própria; `native_project_inventory` e `studio_queue.py` seguem
   conectados), e as 3–4 provas de fase **fora do gate de CI**.
5. Aprovação **visual, editorial e comercial** continua pendente do titular — nunca foi declarada por run algum
   (isso está certo).

## 4. Pré-requisito absoluto antes de qualquer nova automação

**A fila está morta para sessão nova.** `plan.active = {"62da5fb5…": "T-054"}` com a sessão dona `cold` há 10 h.
Sem a intervenção do §4 de `03-ESTADO-TASKFLOW.md`, a nova automação repetirá os 7 ticks de bloqueio. Ordem
correta:

1. Titular abre a conversa `62da5fb5…` no app e chama `taskflow_pause(T-054, version=1, …)` **por ela**.
2. Só então se decide o modelo de posse da nova automação (§5.1).
3. Só então se cria o job (§5.2). Criar antes = herdar o deadlock.

Recomendo também, antes de religar qualquer loop: **abrir PR Draft da branch** (ou decidir explicitamente manter
37 commits sem PR), porque hoje o trabalho existe só na branch e `R42-DRIVER.md` nem sequer é resolvível a partir
do checkout principal.

## 5. O que a QODER-02 precisa decidir (com os fatos que sustentam cada escolha)

### 5.1 Posse do plano — a causa-raiz do colapso anterior

A automação antiga usava `outputMode: "independent"`: **cada tick era uma conversa nova**, que precisava
`attach` para reivindicar o plano. Medido: **13 eventos `qoder-attach`** e **12 sessões diferentes** donas de
fases sucessivas, num plano cujo título é de outra missão (`I-016F`) e que tem 65 itens. Quando a sessão `62da5fb5…`
morreu no meio de `T-054`, ninguém mais pôde pausar: a guarda de posse aceita **somente** a raiz, e a raiz estava
morta. `recover()` existe no plugin e **nunca é chamada** (zero call sites; sem watchdog; `automaticWake: false`).

Escolhas possíveis, todas válidas no schema:

| opção | mecanismo | efeito | risco |
|---|---|---|---|
| **A. Uma conversa por tarefa (recomendada)** | `outputMode: "merged"` | a mesma conversa raiz atravessa os ticks → posse estável, sem `attach` repetido | contexto cresce; se ela morrer no meio de um item, o mesmo `busy` ocorre (porém a mesma sessão pode retomar) |
| **B. Execução manual por passo** | sem `schedule`; `qoder_cron {action:"run", jobId}` sob pedido | zero ticks queimados, controle total do titular | exige intervenção humana a cada fase |
| **C. Continuidade fora do TaskFlow** | fila em `docs/planejamento/` versionada, TaskFlow só como espelho | imune ao defeito I-22 | duplica fonte de verdade se não escolher uma só como canônica |

Qualquer que seja a opção: **plano novo para a automação nova**, com título da própria missão. Reaproveitar o
plano `e059b26c…` (da I-016F) foi o que produziu raiz instável e 65 itens de três missões misturados. E criar o
plano **dentro da conversa que será a raiz**, não por `attach` posterior.

### 5.2 Parâmetros do job (`qoder_cron` action `add`) — schema conferido nesta estação

| campo | constraint real | valor que a antiga usou | nota |
|---|---|---|---|
| `name` | ≤ 100 chars | "R4.2 — driver de presets comerciais (a cada 1h)" | — |
| `schedule` | `at` \| `every` (`everyMs` 60.000–31.536.000.000, `weekdays` exige `timeZone`, `anchorAt` estável) \| `cron` (5 campos + IANA; `weekInterval` só aceita **2**) | `every` 3.600.000 ms | local aceita ≥ 1 min; **cloud exige ≥ 60 min** |
| `prompt` | ≤ 200.000 chars, autocontido (a conversa criadora **não** é herdada) | ≈ 6,6 kB | é onde o contrato da trava precisa entrar literalmente, não só por referência |
| `model` | key exata do catálogo da máquina | `"efficient"` | obter com `manage_app_setting {action:"invoke", key:"chat.sessions", operation:"getModels", params:{}}`; **não** deduzir de nome de exibição |
| `cwd` / `workspaceId` | só em `add`; mudar `cwd` sem `workspaceId` troca o escopo | raiz do projeto / `0df45163…` | execução local; **a localização não muda depois de criada** — para outro escopo, criar outro job |
| `executionAuthorization` | `true` = Full Access, `false` = Auto Approval | `false` (auto) | a antiga rodava em Auto Approval e mesmo assim executou commits |
| `outputMode` | `independent` \| `merged` | `independent` | ver §5.1 |
| `expiresAt` | ISO-8601 futuro; `patch.expiresAt: null` limpa | ausente | uma fila com 25 itens deveria ter data-limite — loop sem expiração é o que produziu 7 ticks inúteis |
| `deleteAfterRun` | só com `at` | `false` | — |
| `location` | omitir = local; `cloud` = API de nuvem | local | **cloud não serve**: não herda workspace, arquivos, plugins, MCP nem permissões locais, e este trabalho exige worktree, Git e MCP do TaskFlow |

Gerência suportada: `list`, `update` (patch não vazio; campo omitido preserva), `remove`, `run`, `enable`,
`disable`. **`run` dispara e não espera terminar.** IDs só os retornados por `list`. Um `update` na `schedule`
substitui o objeto inteiro, não faz merge.

### 5.3 Regras que a nova automação deve carregar no prompt (hoje só existem no contrato versionado)

A trava de 7 campos, `wx`/`noclobber` na criação (**nunca `>`**), posse = par (`sessionId`, `runId`), liberação
comparando o **`runId` lido**, verificação de ausência com `existsSync` antes de afirmar liberação no log, e
reivindicação de órfão exigindo **as quatro corroborações** (idade nunca basta). Estatisticamente: dos 7 ticks,
1 gravou a trava errada (10:10Z), 1 reivindicou e **não** liberou (11:10Z → 3 h 59 min de posse órfã), 1 não
produziu artefato (12:10Z–14:10Z, `execution-failure: temporary`, 4 falhas consecutivas) e os demais acertaram
por leitura do contrato local, não por regra no prompt. Conformidade por hábito não é protocolo.

Outras correções a incorporar: (i) resolver `<RAIZ>` via `git rev-parse --show-toplevel` (na worktree o comando
devolve a worktree — já confundiu runs); (ii) apontar o contrato para um caminho **resolúvel no `cwd` do job**,
ou promover `R42-DRIVER.md` para a `main`; (iii) proibir explicitamente reabrir item `completed` e re-semeiar
plano; (iv) teto de duração por tick com liberação de trava em `finally`; (v) um item por tick, sem render
implícito (o teto histórico do render real é 73–75 min em Windows contra 90 min de guarda).

## 6. Limitações conhecidas da estação (afetam a medição de progresso)

- **Run history da automação não é legível pelo agente** (`automation.peerRead.listRuns` → `agent.executable:
  false`). Caminho humano: Home → Automations → job → Run history.
- **Janelas de execução em background derrubaram o servidor MCP** nesta estação em 07/12 (registrado na memória
  do projeto); o TaskFlow compartilhado é um processo só. Automação que dependa de MCP persistente precisa
  assumir esse modo de falha — foi exatamente assim que `T-054` ficou viúva.
- Bash desta estação usa POSIX (`/c/...`), `find -newermt` interpreta no horário local (UTC−3) e o git local força
  `core.autocrlf=true` → hashes de arquivo divergem entre estações.
- `tools/render_local.py` está sujo no checkout principal e é tocado por outros agentes; a branch da R4.2 não o
  inclui no seu diff.

## 7. Próxima ação recomendada (uma linha)

**Titular pausa `T-054` pela conversa `62da5fb5…`** → decide §5.1 (posse) e §5.3 (contrato no prompt) → então a
QODER-02 cria a automação nova. Nada nesta estação deve ser destruído para viabilizar isso: a branch está
publicada, os relatórios existem, e a fila está intacta em revisão 144.

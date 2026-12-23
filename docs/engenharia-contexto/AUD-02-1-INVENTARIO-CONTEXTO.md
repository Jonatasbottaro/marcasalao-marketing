# AUD-02.1 — Inventário e diagnóstico da engenharia de contexto

**Missão:** MS-CONTEXT-2001 (AUD-02.1), autorizada pelo pedido do titular de 23/12/2026.
**Base:** `origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da PR #82),
conferida por `git fetch origin --prune` nesta estação em 23/12/2026.
**Entrega:** branch `docs/aud-02-1-context-inventory`, worktree
`.workspace/worktrees/aud021-context`. Este documento é registro datado de auditoria; o
aprofundamento de memória/Elephant/`.ai-memory.toml` está designado para AUD-02.2, que
permanece **recomendada** e sem autorização de execução.

> Leitura dinâmica: PRs mescladas, SHAs, contagens de worktrees e estados de missão mudam a
> cada integração. Sempre conferir a ponta real no Git (`git fetch origin --prune`,
> `git log origin/main`, `git worktree list --porcelain`) em vez de fixar afirmações
> absolutas neste documento.

## 1. Visão geral

A missão investigou como o projeto recupera, organiza, armazena e transmite contexto entre
agentes e IDEs. Resultado resumido:

- O contexto é transmitido principalmente por **documentação versionada** (AGENTS.md,
  docs/contexto/, docs/governanca/, docs/README.md) + **Git** como meio de alinhamento entre
  estações. Esse caminho está **comprovadamente funcionando** nesta estação.
- O projeto declara um sistema de memória persistente (`ai-memory`, perfil
  `central-marketing-marcasalao`, marcador `.ai-memory.toml`), mas **nenhum componente
  consumidor foi encontrado nesta estação**: não há binário `ai-memory` no PATH, nem servidor
  MCP correspondente em `.codex/config.toml`, Antigravity ou OpenCode. O marcador existe, mas
  está **operacionalmente inativo aqui** (risco de "aparentemente ativo, inativo na
  prática" confirmado).
- "Elephant" neste ambiente é o **Elephant-Goldfish Model (EGM)** (`google/elephant-goldfish-model`
  v0.1.1), presente em três formas: bundle versionado no repositório (canônico, verificado),
  plugin `egm` 0.1.1 instalado no Antigravity (dados vazios, "unmatched" no catálogo remoto)
  e registro histórico de gates Elephant–Goldfish executados em TEMPORAL-01/02 (outra
  estação/rodada). Não é uma ferramenta de memória; é um framework de revisão com subagentes.
- O checkout principal está em branch **anterior** à integração documental (`fd9d228d`, PR
  #80), com 13 HTML modificados; o worktree `hf06f5` tem 11 HTML modificados. Nenhum foi
  tocado. Uma IDE aberta no checkout principal recebe instruções e documentos desatualizados
  (seção 12).
- Skills: 31 skills de projeto em `.agents/skills/` + 9 pins de lock em `skills-lock.json`
  + 8 skills EGM no bundle. Todas as 31 + 9 skills de usuário do OpenCode estão disponíveis
  nesta sessão; as skills EGM **não** estão registradas nesta sessão OpenCode.
- MCPs: nesta sessão, apenas o servidor `rune` (OpenCode desktop) e namespaces embutidos. O
  MCP do Video Studio (`tools/studio_mcp_server.py`) existe no código e está documentado, mas
  não está cadastrado em nenhuma IDE desta estação.
- Volume do protocolo de entrada: ~240 KB/235 mil caracteres de documentos "obrigatórios" se
  tudo for lido integralmente; o mapa documental de 369 documentos **pode** ser consultado
  seletivamente (é índice, não narrativa) — seção 10.

## 2. Estado Git

### 2.1 Inicial (23/12/2026, antes de qualquer alteração)

| Item | Estado |
| --- | --- |
| `<RAIZ>` | checkout principal retornado por `git rev-parse --show-toplevel` nesta estação |
| Branch do checkout principal | `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d` (merge da PR #80) — **anterior** à integração documental |
| Alterações locais do checkout principal | 13 HTML modificados (MASTER 04, preservados) + untracked `.abacusai/` |
| `origin/main` | `4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da PR #82, 22/12/2026) |
| PR #83 integrada | `4524f98a7430e2751dd91ff09292fe00d9cebdee` |
| PR #82 integrada | `4c009a6401d2603ef3c2b832949571db3e004ac6` |
| Worktrees | 19 registros (checkout principal + 18 linked), incluindo `hf06f5` (11 HTML modificados) e `aud01-docs` |
| Branch remota `codex/ai-memory-integration` | ainda existe (`ed43716f`), PR #1 |

Nenhuma branch foi trocada, nenhum stash/reset executado, nenhum HTML ou worktree pré-existente
alterado. `git fetch origin --prune` foi autorizado e executado.

### 2.2 Área de trabalho desta missão

- Worktree criada: `.workspace/worktrees/aud021-context`, branch
  `docs/aud-02-1-context-inventory` a partir de `origin/main` (4c009a64).
- Evidências sanitizadas: `.workspace/logs/aud021-context/` (estado Git inicial/final,
  medições, metadados de IDE, validações). Locais, fora do Git por desenho.
- Final: ver handoff da missão (seção 16) e `git status --short` no relatório de encerramento.

## 3. Reconciliação documental pós-merge

Fatos consolidados (fonte: Git desta estação, 23/12/2026):

1. **PR #83 integrada** na `main` em `4524f98a` (contratos/integridade de presets; AUD-01.2
   e AUD-01.3). Inclui o merge da PR #80 (`fd9d228d`, HF-FIRST-06F) e a PR #79 anterior
   (`dadd54cc`).
2. **PR #82 integrada** na `main` em `4c009a64` (22/12/2026, 23:21 -0300) — entrega
   documental AUD-01/AUD-01.1/AUD-01.4. Os documentos vigentes ainda a descreviam como
   "Draft, não mesclada" porque foram redigidos antes do merge; esta missão corrigiu as
   referências operacionais em `docs/contexto/README.md`, `ESTADO-ATUAL.md`, `HANDOFF.md`,
   `PROXIMOS-PASSOS.md`, `docs/governanca/GESTAO-DE-MISSOES.md`, além de `docs/README.md`,
   `docs/INICIO-AQUI.md`, `docs/contexto/CONTINUIDADE-ENTRE-IDES.md` e
   `docs/governanca/MAPA-DOCUMENTAL.md`.
3. **AUD-01.4 (MS-MERGE-1005) parcialmente concluída na execução original**: a integração da
   PR #83 ocorreu dentro dela; a integração da PR #82 dependeu de decisão humana e não foi
   executada naquela sessão.
4. **AUD-01.5 concluída e integrada**: o remanescente da integração documental foi concluído e
   integrado na `main` pelo merge `4c009a64` (commits de fechamento da branch documental:
   `15c87e77`, `be2c9d09`, `04514797`). O identificador "AUD-01.5" foi atribuído pelo titular
   no pedido MS-CONTEXT-2001; não há registro anterior dele no repositório.
5. **AUD-01 encerrada como ciclo documental** (AUD-01, AUD-01.1, AUD-01.2, AUD-01.3, AUD-01.4,
   AUD-01.5).
6. **AUD-02.1 autorizada** por esta solicitação (MS-CONTEXT-2001); este documento é a entrega.
7. **AUD-02.2 recomendada como próxima missão** (auditoria aprofundada de memória/Elephant/
   `.ai-memory.toml`); não iniciada e sem autorização.

Histórico preservado: o handoff anterior (AUD-01.4) foi movido para
`docs/contexto/HANDOFF-HISTORICO.md` com nota datada, e os demais `*-HISTORICO.md` permanecem
intactos. A futura PR desta missão **não** é declarada integrada em nenhum documento.

## 4. Arquitetura efetivamente identificada

Componentes **comprovados** (linha cheia) versus **configurados/documentados** (linha
tracejada). Medida `A` = verificado nesta estação por execução/leitura direta; `C` = apenas
configurado ou documentado, sem execução comprovada aqui.

```mermaid
flowchart TD
  subgraph GIT[Git — meio de alinhamento entre estações]
    MAIN[origin/main 4c009a64]
    WTS[19 worktrees locais]
  end

  subgraph RAIZ["RAIZ — checkout principal + worktrees"]
    AGENTS[AGENTS.md — contrato operacional]
    CLAUDEM[CLAUDE.md — espelho de IDE]
    WORKFLOW[WORKFLOW.md — fluxo + VIDEO CLEAN]
    HUB[docs/README.md — hub oficial]
    CONT[docs/contexto/CONTINUIDADE-ENTRE-IDES.md — protocolo 12 passos]
    ESTADO[docs/contexto ESTADO/HANDOFF/PROXIMOS-PASSOS]
    GESTAO[docs/governanca GESTAO-DE-MISSOES + MAPA + DOCUMENTACAO + CI-E-PRS]
    VALID[tools/validate_docs.py + verify_egm_install.py]
    MEMRULE[memory/common/_rules — regras versionadas]
    AIMT[".ai-memory.toml — marcador (493 B)"]
    SKILLS[".agents/skills — 31 skills + skills-lock.json"]
    EGMBUNDLE[".agents/plugins/egm — bundle EGM v0.1.1"]
    STUDIOMCP["tools/studio_mcp_server.py — MCP do Studio"]
  end

  subgraph IDES[IDEs da estação]
    OPENCODE["OpenCode/Rune v2.5.1 (esta sessão)"]
    ANTIG["Antigravity agy 1.5.28"]
    CODEX["Codex app 26.1218"]
  end

  subgraph EXTERNOS[Externos — não verificados nesta estação]
    AIMEM["ai-memory 3.3.0 + MCP central-marketing-marcasalao"]
    POSTIZ[Postiz / Hermes / ComfyUI]
  end

  AGENTS --> OPENCODE
  AGENTS --> ANTIG
  CLAUDEM -.->|Claude Code ausente| OPENCODE
  HUB --> OPENCODE
  CONT --> OPENCODE
  ESTADO --> OPENCODE
  GESTAO --> OPENCODE
  OPENCODE -->|lê e valida| VALID
  SKILLS --> OPENCODE
  EGMBUNDLE -->|plugin instalado 11/12| ANTIG
  EGMBUNDLE -.->|adapter opencode não instalado| OPENCODE
  STUDIOMCP -.->|não cadastrado em nenhuma IDE| OPENCODE
  AIMT -.->|sem consumidor encontrado| AIMEM
  AIMEM -.->|binário e MCP ausentes nesta estação| CODEX
  MEMRULE -->|regra de publicação| AGENTS
  GIT --> RAIZ
  POSTIZ -.->|serviços remotos, outra estação| AGENTS
```

## 5. Inventário dos mecanismos de contexto

Classificações: `ACTIVE_VERIFIED` (comprovado em uso nesta estação), `CONFIGURED_UNVERIFIED`
(configurado, sem execução comprovada aqui), `INSTALLED_INACTIVE` (instalado, inativo),
`DOCUMENTED_ONLY` (apenas documentado), `NOT_FOUND` (não encontrado), `BLOCKED`, `UNKNOWN`.

### 5.1 Documentos de entrada (versionados)

| Mecanismo | Finalidade | Caminho | Classificação | Evidência / observações |
| --- | --- | --- | --- | --- |
| AGENTS.md | Contrato operacional: armazenamento `<RAIZ>`, portabilidade, VIDEO CLEAN, memória, handoff | raiz | ACTIVE_VERIFIED | Injetado nesta sessão OpenCode; 26.035 B; validador o trata como fonte |
| CLAUDE.md | Entrada de IDE espelhando AGENTS.md | raiz | CONFIGURED_UNVERIFIED | Claude Code ausente nesta estação; OpenCode não o carrega automaticamente |
| README.md | Apresentação curta do repositório | raiz | ACTIVE_VERIFIED | Aponta para o hub |
| WORKFLOW.md | Fluxo editorial + política VIDEO CLEAN | raiz | ACTIVE_VERIFIED | Cita Antigravity e HyperFrames 0.9.103 |
| contexto_projeto.md | Devlog acumulativo (histórico) | raiz | DOCUMENTED_ONLY (histórico) | 258.949 B; classificado desatualizado no próprio topo; consumidor de caminho fixado pelo validador |
| contexto_projeto_6.md | Snapshot histórico v6 | raiz | DOCUMENTED_ONLY (histórico) | 32.275 B; aviso de classificação no topo |
| docs/README.md | Hub oficial da documentação | docs/ | ACTIVE_VERIFIED | 16.884 B; fonte canônica por assunto |
| docs/INICIO-AQUI.md | Entrada curta multi-IDE | docs/ | ACTIVE_VERIFIED | 3.248 B |
| docs/contexto/CONTINUIDADE-ENTRE-IDES.md | Protocolo obrigatório de retomada (12 passos) | docs/contexto/ | ACTIVE_VERIFIED | 11.810 B; lido integralmente nesta missão |
| docs/contexto/ESTADO-ATUAL.md | Estado vigente | docs/contexto/ | ACTIVE_VERIFIED | Reconciliado nesta missão |
| docs/contexto/HANDOFF.md | Próxima ação segura | docs/contexto/ | ACTIVE_VERIFIED | Substituído por handoff AUD-02.1; anterior preservado no histórico |
| docs/contexto/PROXIMOS-PASSOS.md | Fila vigente | docs/contexto/ | ACTIVE_VERIFIED | Reconciliado nesta missão |
| docs/contexto/PROVA-RETOMADA-AUD-01.md | Prova documental de retomada (12 perguntas + cenários) | docs/contexto/ | ACTIVE_VERIFIED | 16.090 B; simulação, não execução real em outra IDE |
| docs/governanca/GESTAO-DE-MISSOES.md | Registro de missões e estados | docs/governanca/ | ACTIVE_VERIFIED | Atualizado nesta missão |
| docs/governanca/MAPA-DOCUMENTAL.md | Inventário classificado (369 docs) | docs/governanca/ | ACTIVE_VERIFIED | 75.943 B; consultável seletivamente (seção 10) |
| docs/governanca/DOCUMENTACAO.md | Política de manutenção documental | docs/governanca/ | ACTIVE_VERIFIED | Grafo fonte→derivado verificado pelo validador |
| docs/governanca/CI-E-PRS.md | Mapa de CI, gates e padrão de PRs | docs/governanca/ | ACTIVE_VERIFIED | 38.142 B |
| docs/contexto/*-HISTORICO.md | Histórico preservado | docs/contexto/ | ACTIVE_VERIFIED (como registro) | Classes HISTORICO; isentas de checagens de zona viva |
| memory/common/_rules/referencias-publicadas-recentes.md | Regra de referência de qualidade por marca | memory/ | ACTIVE_VERIFIED | 736 B; único arquivo de `memory/` na main; espelha regra do AGENTS.md |

### 5.2 Mecanismos de memória e continuidade

| Mecanismo | Finalidade | Origem | Classificação | Evidência / observações |
| --- | --- | --- | --- | --- |
| `.ai-memory.toml` | Marcador de escopo para hooks/MCP de memória | raiz (versionado) | CONFIGURED_UNVERIFIED | 493 B; sem consumidor nesta estação (seção 8) |
| ai-memory (ferramenta) | Memória persistente por workspace/project + briefing + recall + capture + handoff | github.com/akitaonrails/ai-memory 3.3.0 (commit 62d1c90d, conforme branch PR #1) | NOT_FOUND nesta estação | Binário ausente do PATH; MCP ausente de `.codex/config.toml`, Antigravity e OpenCode; instalado fora do repositório por design |
| Branch `codex/ai-memory-integration` (PR #1) | Integração de ai-memory: `tools/memory_sync.py`, seeds de memória, `memory-check.yml` | remoto (`ed43716f`) | DOCUMENTED_ONLY | 19 arquivos ausentes da main; conflita em `.ai-memory.toml`/`.gitignore`/`AGENTS.md`; 82 commits atrás; decisão do titular pendente |
| EGM (Elephant-Goldfish Model) | Framework de ideação/revisão com subagentes isolados | `google/elephant-goldfish-model` v0.1.1, upstream `70406c4d`, Apache-2.0; instalado 17/11/2026 | ACTIVE_VERIFIED (como artefato) | `python tools/verify_egm_install.py` OK nesta missão (8 skills, 10 agents, 5 standards); uso histórico comprovado em gates TEMPORAL-01/02 (outra estação) |
| Plugin `egm` no Antigravity | Mesma produto via marketplace oficial | `antigravity-plugins-official/plugin/egm` 0.1.1, instalado 11/12/2026 | INSTALLED_INACTIVE | `plugin_data/egm` vazio; "unmatched" no `remote_plugin_sync_state.json` (21/12) |
| Codex `memories_1.sqlite` | Memória interna do Codex (global, não do projeto) | app Codex | UNKNOWN (não inspecionado) | 45 KB; conteúdo não lido (pode ser privado); não é memória do projeto |
| Antigravity `brain/` + `conversation_summaries.db` | Artefatos/summaries de conversa do Antigravity | app Antigravity | UNKNOWN (não inspecionado) | 4,7 MB de summaries; conteúdo não lido; não é memória declarada do projeto |
| `tools/devlog_sync.py` | Consolida devlogs de `.workspace/devlogs/` em `contexto_projeto.md` | repositório | ACTIVE_VERIFIED (código) | Idempotente por marcadores; 19 devlogs versionados |
| `tools/handoff_bundler.py` | Empacotamento diário pós-aprovação para operação humana | repositório | ACTIVE_VERIFIED (código) | Etapa 5B; gera fichas de postagem manual |
| `.workspace/devlogs/` | Devlogs por etapa **versionados** (exceção à regra `.workspace/`) | repositório | ACTIVE_VERIFIED | 19 arquivos rastreados; ignorados de outras checagens do validador, exceto contagem |
| `.workspace/logs|tmp|archives|tools/` | Evidência/equipamento local por estação | local | ACTIVE_VERIFIED | Não sincroniza por Git; 20 worktrees, ffmpeg/node/pw-browsers/pyvenv em `.workspace/tools/` |

### 5.3 Configurações de IDE/estação (metadados; sem credenciais)

| IDE/Config | Escopo | Estado nesta estação | Classificação |
| --- | --- | --- | --- |
| OpenCode/Rune v2.5.1 | global (`~/.config/opencode`) + sessão | Ativa; 9 skills de usuário; MCP `rune` + namespaces embutidos; sem `opencode.json` de projeto ou usuário | ACTIVE_VERIFIED |
| Antigravity agy 1.5.28 | global (`~/.gemini`) | Instalado; projeto registrado e confiável; 6 plugins (incl. egm); `mcp_config.json` vazio | ACTIVE_VERIFIED (instalado/registro) |
| Codex app 26.1218 | global (`~/.codex`) | Instalado; modelo gpt-6-luna; projeto confiado é **outro** (Salao02); só MCP `node_repl` | INSTALLED_INACTIVE para este projeto |
| Claude Code | — | Ausente | NOT_FOUND |
| Cursor / Windsurf / Copilot | — | Ausentes | NOT_FOUND |
| Obsidian | — | Nenhuma integração (repositório nem estação) | NOT_FOUND |
| `.github/copilot-instructions.md`, `.cursor/rules/`, `.windsurf/rules/`, `GEMINI.md`, `opencode.json(c)` de projeto | — | Ausentes do repositório | NOT_FOUND |

## 6. Fluxo de entrada de contexto (como o contexto chega à sessão)

1. **Injeção automática da IDE**: OpenCode carrega `AGENTS.md` da raiz (comprovado nesta
   sessão — o harness injetou o conteúdo do arquivo do checkout principal e o da worktree).
   Antigravity/Codex têm mecanismos equivalentes documentados, mas não comprovados por esta
   missão.
2. **Protocolo de retomada**: `CONTINUIDADE-ENTRE-IDES.md` ordena a leitura de AGENTS.md →
   hub → protocolo → estado → missões → fila → handoff → fonte canônica do assunto → Git.
3. **Git como fatos**: branch/HEAD/PRs/worktrees são conferidos no Git antes de agir;
   documentos dinâmicos devem ser reconfirmados no Git (regra já vigente e reforçada nesta
   missão).
4. **Skills sob demanda**: as 31 skills de projeto + 9 de usuário são descobertas pela sessão
   OpenCode; gatilho por descrição (não carregam conteúdo até invocação).
5. **Memória**: inativa nesta estação (seção 8). Briefing automático, capture e handoff
   automáticos do ai-memory não ocorrem aqui.
6. **`.workspace/`**: evidência local por estação; não sincroniza; ausências não contradiam
   documentos (regra do protocolo).

## 7. Identificação real do "Elephant"

O titular informou uso anterior do "Elephant". Investigação sem presumir produto pelo nome:

1. **Nome real**: Elephant-Goldfish Model (EGM).
2. **Origem**: `https://github.com/google/elephant-goldfish-model`, v0.1.1, Apache-2.0,
   upstream commit fixado `70406c4d22cc7ea8299637c1213ec90f3daaed5` (ver `GUIA-EGM.md`).
3. **Versão instalada**: 0.1.1 nas duas formas (bundle do repositório e plugin Antigravity).
4. **Diretórios**: `.agents/plugins/egm/` (repositório, canônico) e
   `~/.gemini/antigravity/plugin_data/egm` (Antigravity, vazio).
5. **Integração utilizada**: Antigravity descobre o bundle do workspace via `plugin.json`
   (GUIA-EGM); o plugin de marketplace foi instalado em 11/12/2026.
6. **Serviço local**: nenhum. EGM não roda serviço; usa subagentes do harness.
7. **MCP associado**: nenhum.
8. **Armazenamento**: arquivos versionados + relatórios em `.workspace/tmp/egm/` (vazio nesta
   estação) e `docs/designs/` (especificações aprovadas).
9. **Identificação do projeto**: não se aplica (não é sistema de memória por projeto).
10. **Recuperação**: leitura de arquivos do bundle; sem banco.
11. **Automático ou manual**: manual (comandos/skills explícitos).
12. **Última utilização comprovada**: gates Elephant–Goldfish de TEMPORAL-01/02
    (`orchestration/temporal/docs/TEMPORAL-02-ELEPHANT-GOLDFISH.md`, 12/11/2026) e rodada
    noturna registrada no histórico (outra estação). Nesta estação, nenhum artefato em
    `.workspace/tmp/egm/`.
13. **Integração com Git**: o bundle é versionado; especificações aprovadas em `docs/designs/`.
14. **Entre IDEs**: bundle portátil com manifestos por host (`.codex-plugin`,
    `.claude-plugin`, `.cursor-plugin`, `adapters/opencode/install.py` experimental para
    OpenCode V1 `opencode-ai@1.18.29` — não instalado).
15. **Dependência de serviços externos**: nenhuma para funcionar offline
    (`verify_egm_install.py` é offline); revisões Goldfish exigem subagentes isolados do
    harness.

**Conclusão**: o "Elephant" do ambiente é o EGM, não um sistema de memória. A memória
persistente declarada do projeto é o `ai-memory` (seção 8). Não foram encontrados outros
produtos chamados "Elephant" no repositório nem na estação. Não foi instalado, iniciado,
reiniciado nem atualizado nenhum componente.

## 8. Estado da memória persistente e leitura do `.ai-memory.toml`

### 8.1 Configuração real (conferida em 23/12/2026)

`workspace = "marketing"`, `project = "marcasalao"`, `server = "central-marketing-marcasalao"`;
`[profile] contribute=false, consume=false`; `[briefing] inject_on_session_start=true,
max_chars=4000`; `[recall] default_global=false`; `[capture] ignore_paths` (envs, private/**,
scratch/**, .agents/**, memory/**); `[handoff] deliver_on_session_start=false`.

### 8.2 Componente responsável por interpretar o arquivo

Descoberto na branch PR #1 (`codex/ai-memory-integration`, `memory/README.md`): a ferramenta é
**ai-memory 3.3.0** (commit 62d1c90dd040d472dfec4e5a2144ba24db878e7d, projeto
`akitaonrails/ai-memory`), com binário/servidor e wiki privada instalados **fora do
repositório**, Python 3.11+, sem dependências pip. O interpretador efetivo são os **hooks e o
servidor MCP** dessa instalação, por computador; o `.ai-memory.toml` é marcador de escopo
(workspace/project/server), não configuração do servidor.

**Nesta estação não há esse componente**: `Get-Command ai-memory` falha; `.codex/config.toml`
não lista servidor `central-marketing-marcasalao` (só `node_repl`); Antigravity tem
`mcp_config.json` vazio; OpenCode não tem MCP de memória. Logo, **nenhuma opção do marcador
tem efeito comprovado aqui**.

### 8.3 Tabela opção a opção

| Opção | Valor | Consumidor | Efeito comprovado nesta estação | Limitação / risco |
| --- | --- | --- | --- | --- |
| `workspace` | `marketing` | ai-memory (hooks/MCP) + AGENTS.md | Nenhum (sem consumidor) | Escopo só vale com a ferramenta instalada; AGENTS.md exige passar workspace/project explicitamente |
| `project` | `marcasalao` | idem | Nenhum (idem) | Idem; risco de fallback para outro tenant se a regra do AGENTS.md não for seguida |
| `server` | `central-marketing-marcasalao` | MCP cadastrado em `.codex/config.toml` privado de cada estação | Nenhum (MCP ausente em todas as IDEs da estação) | Marcador "não redireciona um MCP já cadastrado" (AGENTS.md); cadastro é por computador, fora do Git |
| `profile.contribute` | `false` | ai-memory | Nenhum (idem) | Regra do titular: deve permanecer desativado; sem consumidor, não há gravação — nem bloqueada nem ativa |
| `profile.consume` | `false` | ai-memory | Nenhum (idem) | Idem; leitura também inativa |
| `briefing.inject_on_session_start` | `true` | hooks do ai-memory | Nenhum (hooks não instalados) | "Aparentemente ativo, operacionalmente inativo": o nome sugere injeção automática, mas sem hooks não há injeção |
| `briefing.max_chars` | `4000` | idem | Nenhum | Só tem efeito com briefing gerado |
| `recall.default_global` | `false` | servidor/MCP ai-memory | Nenhum | Protege contra recall global; inócuo sem servidor |
| `capture.ignore_paths` | lista de 8 padrões | hooks de capture | Nenhum | Evita capturar segredos; irrelevante sem capture |
| `handoff.deliver_on_session_start` | `false` | hooks de handoff | Nenhum | Impede retomada automática por handoff (coerente com "handoffs não são aceitos automaticamente") |

Dependências entre opções: `server`+`workspace`+`project` identificam o perfil do MCP;
`inject_on_session_start` depende de hooks instalados; `contribute`/`consume` dependem do
servidor estar acessível. Comportamento documentado (AGENTS.md + PR #1) ≠ comportamento
implementado (ai-memory 3.3.0, não inspecionado aqui) ≠ comportamento observado (nenhum, nesta
estação). A auditoria aprofundada (código do interpretador, efeito real de cada opção) está
designada para AUD-02.2.

### 8.4 Riscos confirmados

- **Configuração aparentemente ativa, operacionalmente inativa**: confirmado para todas as
  opções nesta estação. Uma sessão que confia no marcador pode supor briefing/recall/handoff
  automáticos que não ocorrem.
- **Duplicidade de memória**: regras de marca existem em três lugares (AGENTS.md,
  `memory/common/_rules/`, e — na PR #1 — seeds de memória). Risco de divergência.
- **Memória de outros projetos**: o design (workspace `marketing`) abriga também `multitrackhub`
  na PR #1; sem servidor local, não há risco de vazamento **nesta** estação, mas a regra do
  AGENTS.md de nunca cair em fallback é a defesa principal.
- **Credenciais**: existem fora do Git por design (`.codex/config.toml` privado); não foram
  lidas nem impressas nesta missão.

## 9. Inventário preliminar de skills

### 9.1 Skills do projeto (`.agents/skills/`, 31)

Origem: 9 com pin verificável em `skills-lock.json` (fonte `heygen-com/hyperframes`, commit
`cfaefdc5`, hash SHA-256 por skill); as demais são do próprio repositório (especializadas em
Marca Salão, em português) ou upstream não pinado. Gatilho: descrição da skill na sessão.
Disponibilidade nesta sessão: **todas as 31 registradas** (evidência: catálogo de skills da
sessão OpenCode). Sobreposições mapeadas: roteamento `hyperframes` ↔ `general-video` ↔
`motion-graphics` ↔ `slideshow`; reconstrução `reverse-any-video` ↔ `remotion-to-hyperframes`
↔ `style-sampling`; mídia `media-use` ↔ `video-use`; registry `hyperframes-registry` ↔
`registry-scout`. Evidência de uso efetivo nesta estação: nenhuma registrada (disponibilidade
≠ uso).

| Skill | Objetivo (resumo) |
| --- | --- |
| brand-visual-compliance | Valida tokens de marca, guardrails e VIDEO CLEAN de composições |
| campaign-factory | Produção técnica de campanhas do VideoRequest à entrega |
| creative-director | Direção criativa, arco narrativo, intenção de movimento |
| storyboard-motion-director | Converte VideoRequest em beatPlan contínuo |
| registry-scout | Seleciona componentes do registry e mantém lock |
| motion-quality-reviewer | Revisa sidecars `.motion.json`, timing e seekability |
| embedded-captions | Legendas embutidas (catálogo 35 estilos) |
| faceless-explainer | Explainer sem rosto a partir de texto |
| figma | Traz Figma para vídeo HyperFrames |
| general-video | Composição HyperFrames sob medida |
| hyperframes | Contrato de render HTML→vídeo (ler primeiro) |
| hyperframes-animation | Conhecimento de animação + 7 adaptadores de runtime |
| hyperframes-audio | Mixagem de áudio já colocado (não se aplica ao VIDEO CLEAN) |
| hyperframes-cli | CLI do HyperFrames |
| hyperframes-core | Estrutura de composição e timing |
| hyperframes-creative | Direção criativa não-animática |
| hyperframes-keyframes | Keyframes seek-safe |
| hyperframes-registry | ~450 blocos prontos |
| hyperframes-studio | Projeto no Studio |
| media-use | Obter/criar mídia |
| microsoft-foundry | Agentes Foundry/azd (fora do escopo do projeto) |
| motion-graphics | Motion gráfico curto design-led |
| music-to-video | Vídeo sincronizado a música |
| pr-to-video | PR → explainer de mudança de código |
| product-launch-video | Promo/lançamento de produto |
| remotion-to-hyperframes | Portar vídeo de outra ferramenta |
| reverse-any-video | Reconstruir vídeo como projeto editável |
| slideshow | Slides ao vivo |
| style-sampling | Episódio em estilo comprovado |
| talking-head-recut | Overlays gráficos em talking head |
| video-use | Editar vídeo por conversa |

### 9.2 Skills EGM (`.agents/plugins/egm/skills/`, 8)

`egm-bootstrap`, `egm-brainstorm`, `egm-draft`, `egm-drift-report`, `egm-lite`, `egm-resolve`,
`egm-review`, `egm-review-loop`. **Não registradas nesta sessão OpenCode** (o adapter
experimental `adapters/opencode/install.py` não foi executado). Comprovadamente utilizáveis no
Antigravity (descoberta por workspace, comandos `/egm:*`) e no Codex via manifesto
`.codex-plugin`.

### 9.3 Skills de usuário do OpenCode (`~/.config/opencode/skills/`, 9)

`composition-patterns`, `deploy-to-vercel`, `react-best-practices`, `react-native-skills`,
`react-view-transitions`, `vercel-cli-with-tokens`, `vercel-optimize`,
`web-design-guidelines`, `writing-guidelines`. Escopo global da estação (não do projeto);
registradas nesta sessão. Sobreposição com o projeto: nenhuma direta; `writing-guidelines` e
`web-design-guidelines` podem influenciar revisão de docs/UI.

## 10. Inventário preliminar de MCPs

| MCP/Servidor | Função | Escopo | Transporte | Estado configurado | Estado acessível comprovado | Credenciais | Isolamento |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `rune` (OpenCode desktop) | UI/sessões OpenCode | estação | stdio (harness) | Sim (harness) | **Sim — esta sessão** | nenhuma do projeto | por sessão |
| namespaces `opencode`/`browser`/`automation` | gestão OpenCode, browser, agendamento | estação | embutido | Sim (harness) | Declarados; não exercitados nesta missão | nenhuma | por estação |
| `node_repl` (Codex) | REPL/emulação do app Codex | estação | stdio | Sim (app Codex) | Não verificado (fora deste projeto) | env do app | global Codex |
| `gemini-api` docs (Antigravity) | busca de docs Gemini | estação | plugin | Sim (plugin 2.13.0) | Não verificado | conta Google | global |
| `video-studio-planejamento` (`tools/studio_mcp_server.py`) | consultar/enviar propostas de planejamento do Studio | projeto | stdio JSON-RPC + HTTP loopback `127.0.0.1` | **Não cadastrado** em nenhuma IDE da estação | Não (requer Studio em execução) | nenhuma própria; usaHost/Origin do Studio | por projeto (exemplo documentado) |
| `central-marketing-marcasalao` (ai-memory) | memória/briefing/recall/capture/handoff | projeto+estação | MCP (stdio) | **Ausente** nesta estação | Não | credencial por dispositivo (fora do Git) | por perfil |

Não foram conectados servidores novos; nenhuma chamada externa de teste foi feita; permissões
não foram modificadas. A análise aprofundada de MCPs está designada para AUD-02.3.

## 11. Hooks e ferramentas de continuidade

- **Hooks de projeto**: nenhum hook versionado encontrado (sem `.claude/settings.json`, sem
  hooks de repositório). O AGENTS.md descreve hooks do ai-memory ("ignorar sugestões
  automáticas; briefing só após primeiro prompt humano") — estes pertencem à instalação
  externa, ausente nesta estação.
- **Hook do Codex**: `notify` → `codex-computer-use.exe turn-ended` (embutido do app; não é do
  projeto).
- **Ferramentas de continuidade no repositório**: `tools/devlog_sync.py` (consolidação de
  devlogs), `tools/handoff_bundler.py` (handoff diário pós-aprovação),
  `tools/validate_docs.py` (validador documental, PASS 24 checks nesta missão),
  `tools/verify_egm_install.py` (OK nesta missão), `tools/workspace_doctor.py` (referenciado
  pelo CI).
- **Scripts de sessão**: `.codex/start20b*-pilot-*.log` no diretório do usuário são logs de
  pilotos do app Codex (não do projeto; não inspecionados).

## 12. Volume de contexto

Medição em 23/12/2026 na worktree (bytes | caracteres | linhas; sem tokenizador local —
`tiktoken` ausente, não instalado nesta missão; valores em tokens **não** são estimativas de
consumo real).

### 12.1 Categoria A — contexto obrigatório de inicialização (protocolo completo)

| Arquivo | Bytes | Caracteres | Linhas |
| --- | ---: | ---: | ---: |
| AGENTS.md | 26.035 | 25.289 | 207 |
| CLAUDE.md | 2.992 | 2.923 | 42 |
| README.md | 9.411 | 9.134 | 143 |
| WORKFLOW.md | 8.908 | 8.664 | 133 |
| .ai-memory.toml | 493 | 493 | 22 |
| memory/common/_rules/referencias-publicadas-recentes.md | 736 | 717 | 10 |
| docs/README.md | 16.884 | 16.441 | 176 |
| docs/INICIO-AQUI.md | 3.248 | 3.159 | 49 |
| docs/contexto/CONTINUIDADE-ENTRE-IDES.md | 11.810 | 11.494 | 155 |
| docs/contexto/ESTADO-ATUAL.md | 6.528 | 6.397 | 87 |
| docs/contexto/HANDOFF.md | 4.265 | 4.189 | 59 |
| docs/contexto/PROXIMOS-PASSOS.md | 3.445 | 3.349 | 47 |
| docs/governanca/GESTAO-DE-MISSOES.md | 14.279 | 13.921 | 108 |
| docs/governanca/MAPA-DOCUMENTAL.md | 75.943 | 74.418 | 513 |
| docs/governanca/DOCUMENTACAO.md | 10.567 | 10.271 | 151 |
| docs/governanca/CI-E-PRS.md | 38.142 | 37.310 | 499 |
| docs/designs/GUIA-EGM.md | 5.337 | 5.241 | 80 |
| docs/designs/SITEMAP.md | 1.674 | 1.643 | 19 |
| **Total** | **240.697** | **235.500** | **2.500** |

### 12.2 Categorias demais

| Categoria | Arquivos-chave | Bytes aproximados | Observação |
| --- | --- | ---: | --- |
| B — desenvolvimento específico | `platform/README.md`, `tools/produce/README.md`, `renderers/hyperframes/README.md`, guias de operação | por tarefa | Carregar só o guia do assunto (tabela docs/README §3) |
| C — marketing | `WORKFLOW.md`, decisões MKT-BRAND/VIDEO, documentos da campanha | por campanha | Conteúdo editorial fica na própria campanha |
| D — produção audiovisual | `docs/migracao-hyperframes/`, `docs/hyperframes-criativo/`, `docs/planejamento/R42-*` | grande | Históricos datados; só o vigente do topo |
| E — histórico | ESTADO-ATUAL-HISTORICO (367.256), HANDOFF-HISTORICO (91.532), PROXIMOS-PASSOS-HISTORICO (136.718), MAPA-DOCUMENTAL-HISTORICO (51.899), contexto_projeto.md (258.949), contexto_projeto_6.md (32.275), 19 devlogs | ~970 KB+ | **Não** devem ser carregados na inicialização; classe HISTORICO |
| F — auditoria | este relatório + `docs/auditorias/` + `.workspace/logs/aud021-context/` | por missão | Evidência local não sincroniza |
| G — continuidade entre IDEs | CONTINUIDADE-ENTRE-IDES + PROVA-RETOMADA-AUD-01 (16.090) | 27.900 | Núcleo do protocolo |

### 12.3 Carregamento integral é necessário?

- **Não integralmente.** O protocolo exige *ler* o núcleo, mas três arquivos dominam o volume:
  `MAPA-DOCUMENTAL.md` (75,9 KB), `CI-E-PRS.md` (38,1 KB) e `DOCUMENTACAO.md` (10,6 KB) —
  juntos 51% da categoria A. Os dois primeiros são **índices/mapas**: o Apêndice A do mapa é
  uma tabela path→classe→nota e a seção 19 um resumo por diretório; podem ser consultados
  **seletivamente** (busca por assunto no índice, sem leitura integral). O validador garante a
  integridade do mapa independentemente de a leitura ser completa.
- Leitura mínima razoável para retomar trabalho: AGENTS.md + hub + CONTINUIDADE + ESTADO +
  HANDOFF + PROXIMOS-PASSOS + GESTAO-DE-MISSOES ≈ **75 KB** (~74 mil caracteres), com mapa/CI
  consultados sob demanda. A arquitetura de carregamento **não foi alterada** nesta missão
  (proibição expressa); a medição fica registrada para decisão futura.
- A injeção automática da IDE (AGENTS.md, 25 mil caracteres) é fixa e não pode ser reduzida
  por este projeto sem alterar o contrato do AGENTS.md.

## 13. Simulação de recuperação seletiva (cinco cenários)

Volume = bytes dos documentos essenciais identificados; comparação com o protocolo atual
(categoria A integral ≈ 240 KB + guias do assunto).

### Cenário A — corrigir um componente do Video Studio

- **Essencial:** `tools/produce/README.md` (contrato e limites), `docs/guia-painel-video-studio.md`,
  topo de `ESTADO-ATUAL.md`, `docs/governanca/CI-E-PRS.md` §1 (workflow `studio-frontend-ci.yml`).
- **Complementar:** `platform/README.md` (contratos do núcleo), testes em `tools/tests/`.
- **Dispensável:** mapa documental completo, históricos, docs HyperFrames, marketing.
- **Skills:** nenhuma específica do Video Studio; `writing-guidelines` para docs.
- **Ferramentas:** `python tools/run_tests.py --fast`, `tools/release_check.py`.
- **Volume:** ~35–50 KB seletivo vs ~240 KB+ do protocolo integral.
- **Conflitos:** README do Studio é extenso (contract + operação); risco de ler parte legado.
- **Risco de retomada incorreta:** médio — o Studio tem caminho legado (`preset_runner`) e
  limpo (`--clean`); sem ler MKT-VIDEO-002 pode-se renderizar com áudio.

### Cenário B — corrigir um preset do HyperFrames

- **Essencial:** `renderers/hyperframes/README.md`, `platform/registry/preset-templates.json`,
  decisões MKT-VIDEO-003/004, `docs/planejamento/R42-PROPOSTA-GOVERNANCA-PRESETS.md`, topo de
  `ESTADO-ATUAL.md`.
- **Complementar:** `docs/hyperframes-criativo/` (matrizes, contrato V2 Compact), CI
  `hyperframes-validation.yml`.
- **Dispensável:** memória, EGM, marketing editorial, históricos.
- **Skills:** `hyperframes`, `hyperframes-core`, `hyperframes-cli`, `hyperframes-registry`,
  `registry-scout`, `motion-quality-reviewer`, `brand-visual-compliance`.
- **Ferramentas:** wrappers `hf.sh`/`hf-project.sh`, runtime pinado 0.9.103, `validate_docs.py`.
- **Volume:** ~40–60 KB seletivo.
- **Conflitos:** presets têm três versões (original, V2, Compact) com hashes históricos
  (`37b3921c` vs `d4bf9ad9`); `--skip-check` opt-in já auditado.
- **Risco:** alto se ler documentos históricos de 06F sem o topo vigente; integridade de
  preset exige reconciliação com o inventário real.

### Cenário C — revisar uma campanha do Marca Salão

- **Essencial:** documentos da própria campanha (`00-briefings/` a `06-validacao-destinos/`),
  `WORKFLOW.md` (VIDEO CLEAN), decisões MKT-BRAND-001/MKT-VIDEO-002, regra de
  `memory/common/_rules/`, AGENTS.md (chamadas por rede, proveniência, autorização).
- **Complementar:** `docs/decisoes/`, estado remoto Postiz (consulta autorizada no momento),
  `docs/analytics-utm-playbook.md`.
- **Dispensável:** código de render, platform, Temporal, históricos de missão.
- **Skills:** `campaign-factory`, `brand-visual-compliance`, `creative-director`,
  `storyboard-motion-director`.
- **Ferramentas:** Postiz/Hermes (estação remota), `marcas/marcasalao/comfyui/marcasalao_media_guard.py`.
- **Volume:** ~30–45 KB + documentos da campanha.
- **Conflitos:** identidade Marca Salão vs Meu Salão vs Studio Bella (decisão MKT-BRAND-001);
  chamadas diferentes por rede; rascunhos não são referência de qualidade.
- **Risco:** alto se tratar rascunho antigo como modelo ou prometer link clicável em imagem.

### Cenário D — investigar uma falha de CI

- **Essencial:** `docs/governanca/CI-E-PRS.md` (mapa completo de workflows/gates),
  `.github/workflows/*.yml` (6), logs do run identificado por SHA.
- **Complementar:** `docs/hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md`,
  `tools/run_tests.py` (faixas smoke/fast/render), `tools/release_check.py`.
- **Dispensável:** memória, EGM, campanhas, docs de marketing.
- **Skills:** nenhuma específica.
- **Ferramentas:** GitHub Actions (run por SHA), `python tools/run_tests.py --fast`.
- **Volume:** ~40 KB + workflow específico.
- **Conflitos:** `video-preview.yml` efetivamente morto em push; gates com timeouts diferentes;
  contagens de testes mudam por merge (contrato em `test_run_tests.py`).
- **Risco:** médio — atribuir falha a mudança errada sem ler o mapa de gates; checks
  obrigatórios na main ainda não avaliados (PEND-GIT-01).

### Cenário E — retomar o projeto em outra IDE sem histórico

- **Essencial:** exatamente o protocolo: AGENTS.md → docs/README.md →
  CONTINUIDADE-ENTRE-IDES.md → GESTAO-DE-MISSOES.md → topo de ESTADO/HANDOFF/PROXIMOS-PASSOS
  → Git (fetch, status, worktree list) → fonte canônica do assunto.
- **Complementar:** MAPA-DOCUMENTAL (seletivo), DOCUMENTACAO.md, CI-E-PRS (se a tarefa for de
  CI), PROVA-RETOMADA-AUD-01 (comparação de respostas).
- **Dispensável:** históricos, devlogs, contexto_projeto*.md, este relatório (salvo tarefa de
  engenharia de contexto).
- **Skills:** conforme assunto; nenhuma de memória (inativa).
- **Ferramentas:** Git; validador documental para entregas.
- **Volume:** ~75 KB (leitura mínima) a ~240 KB (protocolo integral).
- **Conflitos:** IDEs diferentes carregam entradas diferentes (AGENTS.md vs CLAUDE.md);
  checkout principal pode estar em branch antiga (seção 14); `.workspace/` local não sincroniza.
- **Risco:** o maior de todos — é o cenário que o protocolo existe para cobrir; a prova
  documental (PROVA-RETOMADA) simulou, mas não executou em IDE real.

**Comparação:** a seleção por cenário reduz a leitura típica de ~240 KB para ~30–75 KB
(70–87% de redução), sem perda de informação essencial, desde que o índice (docs/README §3) e
o mapa seletivo sejam respeitados. Nenhuma tarefa foi executada nas simulações.

## 14. Conflitos e dependências identificados

1. **Checkout principal antigo (confirmado):** branch
   `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d` — anterior aos merges das PRs #82/#83.
   Uma IDE aberta nesse checkout lê o `AGENTS.md` e os `docs/contexto/` **daquela branch**,
   que ainda descrevem a PR #82 como Draft e não conhecem o protocolo revisado. Como a
   atualização documental só chega à main (e ao checkout principal) por merge/pull, e a regra
   do AGENTS.md proíbe trocar a branch do checkout principal com trabalho alheio, a estação
   fica com duas verdades: main remota atualizada e checkout desatualizado.
   **Soluções recomendadas:** (a) trabalho documental/auditoria em worktree criada de
   `origin/main` (prática desta missão); (b) quando o titular autorizar, atualizar o checkout
   principal por fast-forward ou alinhar a branch de trabalho com a main; (c) em qualquer IDE,
   seguir CONTINUIDADE passo 4 (conferir Git antes de agir) — já obrigatório e comprovadamente
   eficaz; (d) não tratar documentos do checkout antigo como vigentes.
2. **Documentos desatualizados como referência vigente (corrigido nesta missão):** PR #82
   declarada Draft em cinco documentos vigentes; agora reconciliados.
3. **Missões antigas apresentadas como atuais:** mitigadas por GESTAO-DE-MISSOES + classes
   HISTORICO + marcadores; risco residual em `contexto_projeto*.md` (raiz, 291 KB somados),
   que qualquer IDE pode encontrar por listagem de diretório.
4. **Configurações concorrentes:** três formas de EGM (bundle repo, plugin Antigravity,
   registro AGENTS.md "instalado 17/11") com estados diferentes; plugin Antigravity com dados
   vazios e "unmatched" no catálogo.
5. **Mesma responsabilidade em ferramentas múltiplas:** memória em quatro lugares (regras
   versionadas, ai-memory, Codex `memories_1.sqlite`, Antigravity `brain/`); skills com
   sobreposição de roteamento (seção 9).
6. **Referências a arquivos exclusivamente locais:** `.workspace/logs/*`, `.workspace/tmp/*`,
   backups AUD-01 — citados em documentos vigentes mas inexistentes em outras estações; o
   protocolo já trata ausência como não-contradição.
7. **Dependências não disponíveis em outra estação:** `gh` ausente nesta estação (impede abrir
   PR por CLI — registrado como limitação); ffmpeg/node portáteis em `.workspace/tools/`;
   Postiz/Hermes/ComfyUI em estação própria.
8. **Mistura memória global × projeto:** Codex `memories_1.sqlite` é global; ai-memory é por
   perfil; sem servidor local, risco de outro tenant é teórico nesta estação, real por design.
9. **Dependência excessiva do histórico da conversa:** o protocolo existe para eliminá-la;
   limitação restante: PROVA-RETOMADA é simulação documental, não execução real em IDE
   distinta.
10. **`.workspace/devlogs/` versionado** dentro de `.workspace/` ignorado — exceção documentada
    no mapa; confunde regras de armazenamento (arquivos rastreados ali persistem mesmo com a
    exclusão).
11. **`video-preview.yml` morto em push** (workflow sem gatilho real) — registrado em CI-E-PRS.
12. **AGENTS.md manda configurar MCP em `.codex/config.toml`**, mas o Codex desta estação não
    tem este projeto como confiado — a instrução pressupõe outra estação/configuração.

## 15. Redundâncias

| Redundância | Estado | Recomendação |
| --- | --- | --- |
| EGM em três formas | bundle canônico + plugin marketplace + registro | Manter bundle do repositório como fonte; decidir se o plugin Antigravity permanece (dados vazios, unmatched) |
| `CLAUDE.md` espelho de AGENTS.md | intencional, enxuto | Manter (baixo risco; validador exige) |
| `docs/README` + `INICIO-AQUI` + `contexto/README` | hub/entrada/índice em três camadas | Manter; papéis distintos documentados |
| `contexto_projeto*.md` vs ESTADO-ATUAL | devlogs históricos na raiz | Manter como histórico; não usar como estado |
| Regras de marca em AGENTS.md + `memory/_rules` | duplicação deliberada (regra replicada nos escopos) | Sincronizar quando mudarem; AUD-02.2 decide o destino da árvore `memory/` completa |
| Skills com roteamento sobreposto | várias rotas para o mesmo tipo de tarefa | Manter; descrições já fazem roteamento explícito |

## 16. Recomendações priorizadas

1. **P1 — Decidir o destino do `ai-memory`/PR #1** (decisão do titular): instalar nesta
   estação (com credencial própria), manter apenas o marcador, ou arquivar a PR #1. Enquanto
   não houver decisão, `.ai-memory.toml` é inerte e nenhum briefing/recall/capture/handoff
   automático ocorre — registrar isso no AGENTS.md ou em decisão própria para eliminar a
   ambiguidade "aparente atividade".
2. **P1 — Manter a prática de worktree a partir de `origin/main`** para trabalho documental
   enquanto o checkout principal permanecer em branch antiga com HTMLs pendentes; alinhar o
   checkout principal somente com autorização do titular.
3. **P2 — Definir uma "leitura mínima de inicialização"** (~75 KB: AGENTS + hub +
   continuidade + estado/handoff/fila + missões) e documentar que mapa/CI/DOCUMENTACAO são
   consulta seletiva; não alterar a arquitetura nesta missão.
4. **P2 — AUD-02.2** (recomendada): auditoria aprofundada de memória/Elephant/`.ai-memory.toml`
   (consumidor real, efeito das opções, árvore `memory/` da PR #1), seguida de AUD-02.3
   (MCPs em profundidade).
5. **P2 — Auditoria de worktrees (P-05/PEND-GIT-02):** 20 registros atuais; nenhuma remoção
   sem autorização.
6. **P3 — EGM:** padronizar uma forma por estação; remover ou registrar o plugin Antigravity
   "unmatched"; manter `verify_egm_install.py` no gate local.
7. **P3 — Registrar o Studio MCP** por projeto nas IDEs que o usarem (exemplo já documentado
   em `tools/produce/README.md`).
8. **P3 — `video-preview.yml`:** decidir entre corrigir gatilhos ou marcar como inativo no
   mapa de CI (já registrado em CI-E-PRS).
9. **P3 — Instalar `gh` portável em `<RAIZ>/.workspace/tools/`** quando houver autorização,
   para destravar criação de PR por CLI nesta estação (hoje: bloqueio registrado).

## 17. Limitações de acesso

- `gh` (GitHub CLI) ausente: PR não pode ser aberto por CLI nesta estação; push normal foi
  executado e a criação da PR Draft fica registrada como pendência de ferramenta (ou exige a
  interface web do titular).
- Nenhum tokenizador local (`tiktoken` ausente); medições em bytes/caracteres/linhas; nenhum
  valor de token apresentado como consumo real.
- Bancos de memória/estado interno de IDE (Codex `memories_1.sqlite`, `thread_history_1.sqlite`;
  Antigravity `brain/`, `conversation_summaries.db`) **não inspecionados** (podem conter dados
  privados; a missão proíbe ler conteúdo de memórias).
- Credenciais (`.codex/auth.json`, `~/.config/opencode/service.json`) não lidas nem impressas.
- Postiz, Hermes e ComfyUI são serviços de estação própria; não verificáveis a partir daqui.
- Antigravity/Codex não foram iniciados; sua capacidade de carregar AGENTS.md/skills é
  inferida de configuração e documentação, não comprovada por execução nesta missão.
- AUD-02.2/AUD-02.3 não iniciadas (escopo designado pelo titular).

## 18. Tabela final de componentes

| Componente | Instalado | Configurado | Funcionando | Evidência | Recomendação |
| --- | --- | --- | --- | --- | --- |
| OpenCode/Rune + AGENTS.md | Sim | Sim | Sim (esta sessão) | Harness injetou AGENTS.md; v2.5.1 | Manter |
| Documentação de contexto (docs/) | Sim | Sim | Sim | Validador PASS 24; leitura integral nesta missão | Manter; leitura mínima documentada |
| Git como alinhamento | Sim | Sim | Sim | fetch/log/worktree list executados | Manter |
| Skills de projeto (31) | Sim | Sim | Sim (disponíveis) | Catálogo da sessão | Manter; AUD-02.3 para uso efetivo |
| Skills EGM (8) | Sim (bundle) | Sim (manifestos) | Não nesta sessão OpenCode | Adapter não instalado; registradas no Antigravity/Codex | Decidir forma por estação |
| EGM bundle | Sim | Sim | Verificação OK | `verify_egm_install.py` | Manter no gate |
| Plugin egm Antigravity | Sim | Parcial | Sem evidência de uso | `plugin_data` vazio; unmatched | Registrar/remover (P3) |
| ai-memory + MCP | Não | Sim (marcador) | Não nesta estação | Sem binário/MCP; PR #1 aberta | Decidir (P1) |
| `.ai-memory.toml` | Sim (versionado) | Sim | Inerte | Sem consumidor | Acompanhar decisão P1 |
| Studio MCP | Sim (código) | Não (não cadastrado) | Não | Documentado; sem registro em IDE | Cadastrar se for usado (P3) |
| Codex para este projeto | Sim (app) | Não (projeto não confiado) | Não verificado | config.toml; trust = Salao02 | Não usar para este projeto sem configuração |
| Antigravity | Sim | Sim (projeto confiável) | Parcial (não executado aqui) | projects/trustedFolders; history | Manter |
| Claude Code/Cursor/Windsurf/Copilot | Não | Não | Não | Ausentes | N/A |
| Obsidian | Não | Não | Não | Sem integração | N/A |
| `gh` CLI | Não | Não | Não | Ausente do PATH | Portable install autorizado (P3) |

**Resumo separado:**

- **Comprovadamente funcionando:** OpenCode+AGENTS.md nesta sessão; documentação de contexto +
  validador; Git; skills de projeto disponíveis; EGM como artefato verificado.
- **Apenas configurado:** CLAUDE.md (sem Claude Code); Studio MCP (não cadastrado);
  `.ai-memory.toml` (sem consumidor); plugin egm Antigravity (dados vazios).
- **Instalado e inativo:** Codex para este projeto; plugin egm Antigravity; MCP `node_repl`
  (escopo do app).
- **Não encontrado:** ai-memory/binário/MCP; `gh`; tokenizador; Claude Code; Cursor; Windsurf;
  Copilot; Obsidian; `opencode.json` de projeto; copilot-instructions; GEMINI.md; hooks de
  projeto.
- **Investigação adicional necessária:** AUD-02.2 (memória/Elephant em profundidade, árvore
  `memory/` da PR #1, efeito real das opções), AUD-02.3 (MCPs), uso efetivo de skills,
  comportamento real de Antigravity/Codex ao abrir este projeto.
- **Pode ser simplificado:** leitura de inicialização (seção 12.3); forma do EGM por estação;
  devlogs da raiz (manter como histórico, não como entrada).

## 19. Validações executadas nesta missão

- `python -B tools/validate_docs.py` → PASS (contagem final registrada no handoff).
- `python -B -m unittest tools.tests.test_validate_docs -v` e
  `python -B -m unittest tools.tests.test_run_tests -v` → registradas no handoff.
- `git diff --check` → sem erros de espaço em branco.
- `python -B tools/verify_egm_install.py` → OK (8 skills, 10 agents, 5 standards).
- Varredura de segredos: nenhum padrão de token de plataforma (GitHub/OpenAI/AWS) nem chave
  privada presente nos arquivos versionados desta entrega (checagem do validador
  `live-no-secrets` + inspeção manual); nenhuma credencial foi lida, impressa ou
  versionada.
- Nenhum teste de render/áudio executado (proibição da missão); nenhum preset, renderizador ou
  Video Studio alterado; nenhuma campanha ou vídeo criado.

## 20. Handoff de armazenamento

- `<RAIZ>`: checkout principal retornado por `git rev-parse --show-toplevel` nesta estação.
- Diretórios auxiliares criados: `.workspace/worktrees/aud021-context` (worktree Git) e
  `.workspace/logs/aud021-context/` (evidências sanitizadas) — ambos sob `<RAIZ>`.
- Worktree criada por esta missão: `aud021-context` (não removida; contém a entrega).
- Ferramentas portáteis: nenhuma instalada/baixada.
- Temporários: nenhum criado fora de `.workspace/`.
- Arquivos permanentes: este documento + reconciliações documentais, commitados na branch
  `docs/aud-02-1-context-inventory`.
- Confirmação: nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora
  de `<RAIZ>`.
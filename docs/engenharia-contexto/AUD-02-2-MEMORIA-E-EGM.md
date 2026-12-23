# MS-MEMORY-2002 — RESULTADO AUD-02.2

**Missão:** MS-MEMORY-2002 / AUD-02.2 — auditoria aprofundada dos mecanismos de memória, do AI Memory (incluindo a PR #1) e do Elephant-Goldfish Model (EGM).

**Data da auditoria:** 23/12/2026.

**Base Git da auditoria:** `origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da PR #82), com o trabalho documental na branch `docs/aud-02-1-context-inventory`, worktree `.workspace/worktrees/aud021-context`.

**Natureza e limites:** auditoria documental e estática, somente leitura, sem instalar, atualizar, ativar ou conectar serviços de memória; sem chamar IA; sem executar scripts externos ou da PR #1; sem ler bancos privados de memória, credenciais ou conteúdo de outros repositórios; sem fechar, mesclar ou alterar a PR #1; sem render; sem remover arquivos, branches ou worktrees. As únicas execuções de código do projeto nesta entrega foram as validações documentais locais (`tools/validate_docs.py`, testes unitários do próprio validador, `tools/verify_egm_install.py` e verificações Git de leitura).

**Classes de evidência usadas neste relatório:**

- `SUPORTADO_OFICIALMENTE` — documentação oficial do upstream consultada (com URL/commit).
- `ENCONTRADO_NO_CODIGO` — lido estaticamente no código versionado (deste repositório ou do upstream, sem executar).
- `CONFIGURADO_LOCALMENTE` — arquivo/versionamento presente, sem efeito operacional comprovado nesta estação.
- `OPERACIONAL_COMPROVADO` — evidência de execução real nesta estação nesta ou em auditoria anterior.
- `APENAS_PROPOSTO` — existe somente em proposta/branch/PR não integrada ou em documentação.
- `NAO_CONFIRMADO` — afirmação sem evidência acessível nesta estação.

---

## 1. Identidade Git inicial e final

### 1.1 Identidade inicial (23/12/2026, antes de qualquer alteração da AUD-02.2)

| Item | Valor |
| --- | --- |
| `<RAIZ>` | checkout principal do repositório nesta estação (valor resolvido localmente por `git rev-parse --show-toplevel`; não fixado em documento versionado) |
| Checkout principal | branch `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d341e0dafa9dfc53b024253245594cdee`; 13 HTML modificados e `.abacusai/` não rastreado; intocado nesta missão |
| Worktree de trabalho | `.workspace/worktrees/aud021-context` (reutilizada da AUD-02.1) |
| Branch de trabalho | `docs/aud-02-1-context-inventory`, rastreando `origin/docs/aud-02-1-context-inventory` |
| HEAD inicial da worktree | `3fc74da680af9dd3ef168cf76d12b787b4f199d6` (segundo commit da AUD-02.1) |
| Base comum com `origin/main` | `4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da PR #82) |
| Commits à frente de `origin/main` | 2 (`9ac96a10`, `3fc74da6`) — entrega da AUD-02.1 |
| Worktrees registradas | 20 (nenhuma criada, movida ou removida nesta missão) |
| Alterações versionadas no início da AUD-02.2 | nenhuma (worktree limpa) |

### 1.2 Identidade final

O fechamento desta missão adiciona um commit documental na mesma branch e worktree, sem trocar a branch do checkout principal, sem criar branch nova e sem remover worktrees. Os valores finais de HEAD, commits, push, PR e CI estão registrados no item 17 e no handoff final da resposta da missão.

---

## 2. Estado da PR documental

| Verificação | Resultado |
| --- | --- |
| PR da branch `docs/aud-02-1-context-inventory` antes da AUD-02.2 | **inexistente**; consulta pública à API do GitHub retornou 0 PRs para o head da branch |
| PR #82 (`docs/aud-01-documentation-governance`) | mesclada em `4c009a64` (22/12/2026) |
| PR #83 (AUD-01.2/AUD-01.3) | mesclada em `4524f98a` |
| PR #1 (`codex/ai-memory-integration`) | `open`, `draft=true`, `merged=false`; título “Configurar ai-memory e memória de regras, decisões, procedimentos e campanhas”; criada em 01/11/2026, atualizada em 03/11/2026; não tocada nesta missão |
| Ferramentas de criação de PR | `gh` ausente no PATH; `GH_TOKEN`/`GITHUB_TOKEN` ausentes no ambiente; nenhum conector GitHub ou automação de browser exposto no catálogo desta sessão; API pública do GitHub é somente leitura |
| Ação da AUD-02.2 | push normal na branch existente; tentativa registrada de abertura de PR Draft pelos mecanismos legítimos disponíveis; se bloqueada por ausência de autenticação/ferramenta, o bloqueio é técnico e declarado, sem uso de credenciais de terceiros ou extração de tokens |

---

## 3. Auditoria da PR #1

### 3.1 Identidade e alcance da PR #1

| Item | Valor |
| --- | --- |
| Branch | `origin/codex/ai-memory-integration` |
| Head auditado | `ed43716fef011b3a16341ee2625e78dd6f5c1694` (31/10/2026, `docs(memory): record permanent Codex and Hermes activation`) |
| Merge-base com a `main` | `62a54a585488d02e49afba3c0b293e493f7bc29e` |
| Atraso em relação à `main` atual | 918 commits atrás (base de 31/10/2026; a `main` evoluiu até 22/12/2026) |
| Commits próprios | 4: `34c9c76f` (feat seeds/escopos), `8da491f4`, `a0902f64` (normalização), `ed43716f` (registro de ativação) |
| Arquivos alterados | 24: 20 adicionados, 4 modificados |
| Método | `git show`, `git diff`, `git log` e leitura estática; nenhum script da PR foi executado; nenhum segredo foi lido |
| Situação de integração | não integrada; tratada como proposta/histórico, não como estado vigente |

### 3.2 Diferenças materiais entre a PR #1 e a `main` atual

- A `main` já tem um `.ai-memory.toml` próprio (commit `1184cf02`, 02/11/2026), posterior à PR #1, com `workspace="marketing"`, `project="marcasalao"`, `server="central-marketing-marcasalao"`, `[profile] contribute=false/consume=false`, `[briefing] inject_on_session_start=true/max_chars=4000`, `[recall] default_global=false`, `[handoff] deliver_on_session_start=false` e oito padrões em `capture.ignore_paths` incluindo `.agents/**` e `memory/**`. A versão da PR #1 usava `project="marcasalao-marketing"`, não tinha `server`, `[recall]` nem `[handoff]`, e tinha `ignore_paths` sem `.agents/**`/`memory/**`.
- A `main` tem apenas uma árvore mínima de memória: `memory/common/_rules/referencias-publicadas-recentes.md` (commit `27e9eb5e`, 01/11/2026), ausente na PR #1. Não existem na `main` os demais 15 arquivos de `memory/`, `docs/AI-MEMORY-OPERACAO.md`, `tools/memory_sync.py`, `tools/tests/test_memory_sync.py` nem `.github/workflows/memory-check.yml`.
- A `main` mantém `AGENTS.md`, `CLAUDE.md` e `README.md` já reconciliados com a política VIDEO CLEAN (MKT-VIDEO-002, 26/11/2026) e com a seção de memória atualizada; os diffs antigos da PR #1 preservam redação anterior e criariam duplicação/conflito se aplicados diretamente.
- A `main` tem 59 READMEs de posts de campanha (Marca Salão e Multitrack Hub), 31 skills de projeto em `.agents/skills/` e um catálogo `.agents/plugins/marketplace.json` com único plugin `egm`; a PR #1 não tem relação com EGM.
- O commit de código fixado como referência pela PR #1 (`62d1c90d`) não é a tag `v3.3.0` do AI Memory: está 101 commits à frente de `4d4d9ca3` (commit da tag anotada `v3.3.0`, de 30/10/2026). A alegação “conferida contra ai-memory 3.3.0” é, portanto, imprecisa quanto ao ponto exato do código.

### 3.3 Inventário classificado dos 24 arquivos da PR #1

Categorias de aproveitamento: `REUTILIZAVEL`, `REUTILIZAVEL_COM_ADAPTACAO`, `SUBSTITUIDO`, `DUPLICADO`, `OBSOLETO`, `INCOMPATIVEL`, `PENDENTE_DE_DECISAO`.

| Arquivo | Finalidade | Situação atual | Aproveitamento | Dependências | Risco | Recomendação |
| --- | --- | --- | --- | --- | --- | --- |
| `.ai-memory.toml` (raiz, PR #1) | Marcador raiz: workspace `marketing`, projeto `marcasalao-marketing`, briefing 4000, perfil `false/false`, `ignore_paths` | Substituído pelo marcador atual da `main` (`project="marcasalao"`, `server="central-marketing-marcasalao"`, recall/handoff), sem diff aplicável | `SUBSTITUIDO` | Consumidores ai-memory/hooks/CLI; perfil de servidor | Baixa se não aplicado; média se sobrescrevesse o marker atual (perderia server/recall/handoff/ignore) | Não aplicar; manter o marker da `main` e decidir o nome canônico do projeto |
| `.github/workflows/memory-check.yml` | CI de `unittest` discover e `memory_sync.py --scope all --plan` em ubuntu-latest/Python 3.11 | Ausente na `main`; workflow da PR #1 não passou por CI atual nem por revisão de segurança de actions | `REUTILIZAVEL_COM_ADAPTACAO` | `tools/memory_sync.py`, `tools/tests/test_memory_sync.py`, Python 3.11+ | Médio: actions sem pin por SHA e caminho de importação podem derivar sem gate de manutenção | Se a memória for aprovada, reavaliar workflow, fixar actions por SHA e limitar permissões a `contents: read` |
| `docs/AI-MEMORY-OPERACAO.md` | Alega instalação/ativação no Servidor02 em 31/10/2026, 42 páginas/24 campanhas, systemd, túnel SSH, hooks Codex/Hermes e health check | Ausente na `main`; alegações não verificáveis nesta estação; desatualizado frente ao código atual (3.8.x) | `OBSOLETO` | Servidor02, Hermes, Windows, systemd, ai-memory | Alto: se publicado como estado vivo, induz a erro e expõe operação de máquina sem prova | Não mergear; preservar apenas como histórico da PR, com data e ressalvas, se houver decisão de recuperação |
| `marcas/marcasalao/.ai-memory.toml` | Marcador de marca Marca Salão para escopo próprio | Ausente na `main`; proposta de memória por marca | `PENDENTE_DE_DECISAO` | Resolução de marker por ancestral mais próximo; projeto/escopo por marca | Médio: fragmenta escopos se criado sem desenho; `contribute/consume` precisam ser definidos | Não criar agora; decidir se marcas são projetos separados ou tags dentro do projeto `marcasalao` |
| `marcas/multitrackhub/.ai-memory.toml` | Marcador de marca Multitrack Hub | Ausente na `main`; proposta análoga | `PENDENTE_DE_DECISAO` | Resolução de marker; escopo por marca | Médio: mistura de identidade Marca Salão/Multitrack Hub e captura cruzada | Não criar agora; decidir junto com o marker da marca Marca Salão |
| `memory/README.md` | Documenta escopos, instalação, importação, sincronização e referência fixada em ai-memory 3.3.0/`62d1c90d` | Ausente na `main`; referência de versão imprecisa (commit 101 à frente da tag v3.3.0) | `REUTILIZAVEL_COM_ADAPTACAO` | ai-memory 3.3.0+, Python 3.11+ para importador, Git | Médio: documentação de instalação pode induzir a setup automático proibido por `AGENTS.md` | Se aprovada memória, reescrever para versão atual, separar “proposta” de “operacional” e remover instruções que contrariem `AGENTS.md` |
| `memory/common/_rules/fontes-e-autorizacoes.md` | Regras comuns de hierarquia de fontes e autorização | Ausente na `main`; conteúdo geral ainda aplicável | `REUTILIZAVEL_COM_ADAPTACAO` | Validação contra `AGENTS.md`, docs vivos e política de segurança | Baixo/Médio: duplicar regras canônicas sem sincronização gera drift | Se houver camada de memória, transformar em ponte curta para fontes canônicas e exigir revisão periódica |
| `memory/common/_rules/video-sem-audio.md` | Regra antiga exigindo legendas visíveis, SRT sincronizado e narração separada | Ausente na `main`; contradiz frontalmente MKT-VIDEO-002 (VIDEO CLEAN, 26/11/2026) | `INCOMPATIVEL` | Política de vídeo; `AGENTS.md` | Alto: corromperia decisões e campanhas se importado a qualquer agente | Não aproveitar; se houver memória, substituir por regra derivada do VIDEO CLEAN |
| `memory/common/decisions/memoria-operacional.md` | Fixa workspace `marketing`, projetos e regra de busca global apenas sob pedido | Ausente na `main`; alinhado à intenção do marker atual, mas com nomes de projeto a decidir | `REUTILIZAVEL_COM_ADAPTACAO` | Marker atual; `AGENTS.md`; configuração de projeto | Médio: conflito de nomenclatura `marcasalao` × `marcasalao-marketing` | Reconciliar nomes e converter em decisão versionada única se a memória for adotada |
| `memory/common/procedures/consultar-e-encerrar.md` | Procedimento de consulta, leitura de página e handoff | Ausente na `main`; descreve ferramentas que não estão ativas nesta estação | `REUTILIZAVEL_COM_ADAPTACAO` | MCP ai-memory; hooks; perfil do projeto | Médio: procedimento inexecutável vira promessa falsa | Manter como proposta condicionada à ativação real e a teste de retomada por estação |
| `memory/config/server.toml.example` | Exemplo de configuração do servidor com embeddings `none`, captura de assistente off, sweep 0, auto_improve com aprovação e dream off | Ausente na `main`; defaults precisam ser reconferidos contra 3.8.x | `REUTILIZAVEL_COM_ADAPTACAO` | ai-memory server; schema de `config-properties` | Baixo/Médio: chaves/defaults podem ter mudado entre 3.3.0 e 3.8.x | Se servidor for aprovado, gerar de uma versão fixada e revisar toda chave contra `config-properties` |
| `memory/marcasalao/_rules/identidade-e-publicacao.md` | Regras de identidade e publicação Marca Salão | Ausente na `main`; parte do conteúdo já vive em `AGENTS.md` e docs de marca | `REUTILIZAVEL_COM_ADAPTACAO` | `AGENTS.md`; CTA por rede; regras de publicação | Médio: duplicação com fonte canônica e risco de drift | Não duplicar; se adotada, manter resumo com link para fonte canônica |
| `memory/marcasalao/decisions/quadrado-compartilhado.md` | Decisão de arte quadrada compartilhada e CTA neutra | Ausente na `main`; compatível com regra vigente de 22/10/2026 | `REUTILIZAVEL_COM_ADAPTACAO` | `AGENTS.md`; fluxo de campanha | Baixo/Médio: decisão antiga pode ser lida fora de contexto | Reaproveitar como referência datada com link para a regra viva |
| `memory/marcasalao/procedures/nova-campanha.md` | Procedimento de nova campanha Marca Salão | Ausente na `main`; precisa conferir aderência ao VIDEO CLEAN e ao fluxo atual | `REUTILIZAVEL_COM_ADAPTACAO` | `AGENTS.md`, `WORKFLOW.md`, ferramentas atuais | Médio/Alto: procedimento antigo pode reintroduzir áudio/SRT | Revisar integralmente contra `AGENTS.md` e `WORKFLOW.md` antes de qualquer uso |
| `memory/multitrackhub/_rules/identidade-e-publicacao.md` | Regras de identidade e publicação Multitrack Hub | Ausente na `main`; conteúdo parcialmente duplicado em `AGENTS.md` | `REUTILIZAVEL_COM_ADAPTACAO` | `AGENTS.md`; site/rateios; CTA por rede | Médio: duplicação e drift | Se adotada, resumir e apontar para fonte canônica |
| `memory/multitrackhub/decisions/fluxo-exclusivo.md` | Decisão de fluxo exclusivo Multitrack Hub | Ausente na `main`; precisa validação de vigência | `REUTILIZAVEL_COM_ADAPTACAO` | Regras da marca; `AGENTS.md` | Baixo/Médio: decisão pragmática sem data de revisão | Confirmar vigência antes de promover a memória |
| `memory/multitrackhub/procedures/nova-campanha.md` | Procedimento de nova campanha Multitrack Hub | Ausente na `main`; precisa conferência contra fluxo atual | `REUTILIZAVEL_COM_ADAPTACAO` | `AGENTS.md`, `WORKFLOW.md`, ferramentas | Médio: possível legado de produção | Revisar antes de qualquer uso |
| `memory/templates/campanha.md` | Template de página de campanha | Ausente na `main`; estrutura útil como ponto de partida | `REUTILIZAVEL_COM_ADAPTACAO` | Formato aceito pelo ai-memory; dados de campanha | Baixo: pode induzir cópia de dados sensíveis | Adaptar com campos mínimos, proveniência e nenhuma informação privada |
| `tools/memory_sync.py` | Importador offline/online (`--plan`/`--apply`), cliente MCP HTTP JSON/SSE, seed de regras e campanhas via Git, idempotência `create_only` e conflito | Ausente na `main`; auditado estaticamente (206 linhas, stdlib, Python 3.11+ por `tomllib`) | `REUTILIZAVEL_COM_ADAPTACAO` | Python 3.11+, `tomllib`, Git, servidor ai-memory compatível com MCP stateless | Médio: protocolo `2024-11-05`, rejeita `Mcp-Session-Id` stateful, limites e caminhos precisam teste atual; não executado | Bom candidato a reaproveitamento seletivo após revisão e testes em ambiente descartável; não executar nesta missão |
| `tools/tests/test_memory_sync.py` | Testes unitários com fixture SSE: escopos, plan, erros, segurança de URL, roundtrip idempotente/conflito | Ausente na `main`; lido estaticamente, não executado | `REUTILIZAVEL_COM_ADAPTACAO` | `unittest`, `tools/memory_sync.py`, fixture HTTP local | Médio: cobertura de protocolo atual e integração real não comprovada | Reaproveitar junto com `memory_sync.py`, ampliando para versão atual e Windows/Linux |
| `.gitignore` (diff) | Adiciona `__pycache__/`, `*.pyc`, `.ai-memory/`, `memory/private/` | A `main` não tem essas linhas; parte útil independe de ai-memory | `REUTILIZAVEL_COM_ADAPTACAO` | Política de arquivos ignorados | Baixo: baixo risco; revisar se `.ai-memory/` local deve mesmo ser ignorado | Considerar em mudança própria apenas se houver importador/estado local a proteger |
| `AGENTS.md` (diff) | Adiciona seção de memória operacional da PR #1 | A `main` já tem seção “Memória do projeto ai-memory” mais recente e alinhada a workspace/projeto/perfil; diff antigo é redundante | `SUBSTITUIDO` | Nenhuma; fonte canônica atual prevalece | Alto se aplicado por conflito de regras e versão antiga | Não aplicar; preservar a seção atual da `main` |
| `CLAUDE.md` (diff) | Adiciona seção de memória ao arquivo de IDE | A `main` converteu `CLAUDE.md` em resumo/ponte para `AGENTS.md` com VIDEO CLEAN; seção duplicada criaria segunda fonte | `SUBSTITUIDO` | `AGENTS.md` canônico | Médio/Alto: duplicação e drift | Não aplicar; qualquer referência futura deve ser ponte para `AGENTS.md` |
| `README.md` (diff) | Adiciona seção de memória operacional com redação anterior à política VIDEO CLEAN | `README.md` atual já foi reescrito para VIDEO CLEAN e links vigentes; trecho antigo não se encaixa | `OBSOLETO` | `AGENTS.md`, `docs/README.md` | Médio: texto desatualizado e chamada operacional sem consumidor | Não aplicar; se necessário, apenas uma linha com link para o relatório/hub |

### 3.4 Leitura crítica da PR #1

- **O que há de bom:** o importador `tools/memory_sync.py` é conservador em segurança (rejeita credenciais embutidas, query/fragment, HTTP remoto sem TLS, redirects, respostas acima de 2 MB, sessão MCP stateful e corpo de erro não sanitizado), usa `--plan` offline por padrão, separa escopos (`general`, `marcasalao`, `multitrackhub`), compara conteúdo/metadados para relatar `created`/`unchanged`/`conflict` e tem testes com fixture HTTP SSE. O exemplo de servidor desliga recursos de maior risco (embeddings externos, captura de assistente, esquecimento automático, scheduler/dream).
- **O que impede a integração direta:** base de 31/10/2026, 918 commits atrás; alegação de ativação no Servidor02/Hermes não verificável; `docs/AI-MEMORY-OPERACAO.md` descreve 42 páginas iniciais e 24 campanhas, enquanto a PR versiona 11 seeds próprios e as campanhas só seriam geradas dinamicamente pelo importador; `memory/common/_rules/video-sem-audio.md` contradiz MKT-VIDEO-002; há sobreposição com `AGENTS.md`/`CLAUDE.md`/`README.md` atuais; o marker raiz foi superado pelo da `main`; os markers de marca e a subárvore `memory/` nunca foram aprovados.
- **O que é histórico, não estado:** `docs/AI-MEMORY-OPERACAO.md` e `memory/README.md` devem ser lidos como registro datado de uma tentativa de operação em outra estação/servidor, não como prova de que o AI Memory funciona hoje.

### 3.5 Síntese de aproveitamento da PR #1

| Classe | Arquivos | Leitura |
| --- | --- | --- |
| `REUTILIZAVEL` | 0 | Nenhum arquivo pode ser copiado sem revisão |
| `REUTILIZAVEL_COM_ADAPTACAO` | 16 | Importador, testes, workflow, exemplo de servidor, README de memória, seeds e template — úteis somente depois de decisão e revisão |
| `SUBSTITUIDO` | 3 | Marker raiz, `AGENTS.md` e `CLAUDE.md` já têm versão mais nova na `main` |
| `DUPLICADO` | 0 | Não classificado como duplicado literal; há sobreposição funcional com regras canônicas |
| `OBSOLETO` | 2 | `docs/AI-MEMORY-OPERACAO.md` e diff de `README.md` |
| `INCOMPATIVEL` | 1 | `memory/common/_rules/video-sem-audio.md` |
| `PENDENTE_DE_DECISAO` | 2 | Markers de marca Marca Salão e Multitrack Hub |
| **Total** | **24** | PR #1 não deve ser mesclada; recuperação, se houver, é seletiva e nasce de nova proposta |

## 4. Arquivos reutilizáveis (fora da PR #1)

- **Versionados e úteis sem alteração:** `.ai-memory.toml` atual (como configuração a interpretar, não como prova de operação), `memory/common/_rules/referencias-publicadas-recentes.md` (regra de referência recente, já canônica em `AGENTS.md`), `docs/designs/GUIA-EGM.md`, `.agents/plugins/egm/` (bundle EGM íntegro), `tools/verify_egm_install.py`, `.agents/plugins/marketplace.json`, `.agents/skills/` e `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md`.
- **Reaproveitáveis com adaptação:** `tools/memory_sync.py`, `tools/tests/test_memory_sync.py`, `.github/workflows/memory-check.yml`, `memory/config/server.toml.example`, `memory/templates/campanha.md`, `memory/README.md` e os seeds temáticos da PR #1 que não contrariem regras vigentes (ver item 3.3).
- **Ferramentas locais do repositório que já sustentam continuidade sem memória externa:** `tools/validate_docs.py`, `tools/run_tests.py`, `tools/verify_egm_install.py`, `tools/context_budget.py` (quando aplicável ao inventário), `tools/devlog_sync.py`, `tools/handoff_bundler.py`, `docs/contexto/CONTINUIDADE-ENTRE-IDES.md`, o protocolo de retomada e o próprio Git.
- **Não reutilizável:** a alegação operacional da PR #1 como estado atual, o seed de vídeo antigo, markers de marca não decididos e qualquer instrução de setup/upgrade automático contrariando `AGENTS.md`.

---

## 5. Estado real do AI Memory

### 5.1 O que existe nesta estação e no repositório

| Camada | Evidência | Classificação |
| --- | --- | --- |
| Projeto upstream | `https://github.com/akitaonrails/ai-memory`, Rust, licença MIT, repositório ativo (≈17,2 mil estrelas e ≈1,37 mil forks na consulta de 23/12/2026), releases recentes em 12/2026 | `SUPORTADO_OFICIALMENTE` (público) |
| Binário/serviço local | `ai-memory` ausente do PATH; nenhum serviço `ai-memory` em execução observado; nenhuma instalação feita nesta missão | `NAO_CONFIRMADO` para operação; ausência comprovada de binário no PATH |
| MCP na estação | OpenCode expõe apenas o servidor de UI `rune`/namespaces embutidos; Antigravity com `mcp_config.json` vazio; Codex privado sem servidor `central-marketing-marcasalao` (metadados sanitizados da AUD-02.1); nenhum MCP de memória nesta sessão | `OPERACIONAL_COMPROVADO` (ausência) |
| Hooks | Nenhum hook de memória comprovado nesta estação; a PR #1 menciona 7 hooks Codex e 6 hooks Hermes no Servidor02, não verificáveis aqui | `NAO_CONFIRMADO` |
| Marcador | `.ai-memory.toml` versionado na raiz, herdado da `main`, sem consumidor comprovado localmente | `CONFIGURADO_LOCALMENTE` |
| Conteúdo de memória | Apenas `memory/common/_rules/referencias-publicadas-recentes.md` na `main`; árvore completa existe apenas na branch da PR #1 | `APENAS_PROPOSTO` / histórico |
| PR #1 | Aberta e em Draft; 24 arquivos; base de 31/10/2026; não integrada | `APENAS_PROPOSTO` |
| Funcionamento nesta estação | Não há instalação, serviço, hook, MCP ou dado local de memória que permita comprovar briefing, captura, busca ou handoff | `NAO_CONFIRMADO` / não operacional |

**Conclusão do estado real:** o AI Memory está **documentado e projetado**, com upstream ativo e bem avaliado, mas **não está instalado nem operacional nesta estação**, e a alegação de ativação histórica no Servidor02/Hermes contida na PR #1 não tem evidência acessível aqui. O projeto continua funcional sem ele (ver item 12 e respostas objetivas).

### 5.2 Os 30 pontos do AI Memory

| # | Ponto | Resposta auditada | Evidência / classificação |
| --- | --- | --- | --- |
| 1 | Finalidade | Memória operacional persistente para agentes de código: wiki Markdown versionada em Git como fonte de verdade, com índice SQLite derivado, busca, briefing, sessões, handoffs e captura de eventos via hooks/MCP/CLI. Não substitui Git/documentação canônica do projeto. | `SUPORTADO_OFICIALMENTE` (`README`, `ARCHITECTURE.md`, `features`) |
| 2 | Manutenção | Upstream público ativo em 12/2026, com releases frequentes (v3.8.0 em 22/12/2026, tag v3.8.1 identificada), dezenas de assets multiplataforma e histórico recente de commits. | `SUPORTADO_OFICIALMENTE` (API do GitHub/releases, consulta 23/12/2026) |
| 3 | Versão atual | Última release observada: v3.8.1 (tag `bf6e470d`); documentação funcional consultada em v3.8.0 (tag `32fb41b1`, 22/12/2026); HEAD upstream observado `0bf95254` (22/12/2026). A PR #1 fixa código em `62d1c90d` (3.3.0 + 101 commits). | `SUPORTADO_OFICIALMENTE` + `ENCONTRADO_NO_CODIGO` |
| 4 | Compatibilidade com 3.3.0 | Compatibilidade parcial e não exaustivamente confirmada. O schema do marker em 3.3.0/`62d1c90` já tem `server`, `[profile]`, `find_server_selection`; a PR #1 usa esse schema. Entre 3.3.0 e 3.8.x houve evolução de configuração, ferramentas MCP (25→27), defaults e recursos; upgrade exige revisão de `config-properties` e backup. | `ENCONTRADO_NO_CODIGO` (marker/Cargo em v3.3.0 e `62d1c90`) + `NAO_CONFIRMADO` para upgrade completo |
| 5 | Licença | MIT. | `SUPORTADO_OFICIALMENTE` (repositório/Cargo) |
| 6 | Arquitetura | Workspace Rust com crates `core`, `store`, `wiki`, `mcp`, `hooks`, `llm`, `consolidate`, `web`, `cli`, `workstream`; wiki Markdown versionada em Git + índice SQLite derivado (WAL, FTS5, entidades lexicais, links vizinhos, embeddings opcionais); servidor HTTP local/remoto, endpoint MCP `/mcp`, hooks e CLI. | `SUPORTADO_OFICIALMENTE` (`ARCHITECTURE.md`) + `ENCONTRADO_NO_CODIGO` (`Cargo.toml`) |
| 7 | Linguagem | Rust (núcleo/servidor/CLI). Python aparece apenas em scripts auxiliares/importador da PR #1 (3.11+ por causa de `tomllib`), não como runtime do produto. | `SUPORTADO_OFICIALMENTE` + `ENCONTRADO_NO_CODIGO` |
| 8 | Dependências | Binários pré-compilados ou build Rust; sem banco externo obrigatório (SQLite embutido no fluxo); Git para wiki; embeddings locais em processo (Candle) opcionais; LLM externo opcional; Docker opcional. O importador da PR #1 usa somente stdlib + Git + servidor MCP. | `SUPORTADO_OFICIALMENTE` + `ENCONTRADO_NO_CODIGO` (`memory_sync.py`) |
| 9 | Suporte a Windows | **Experimental nativo** (zip `ai-memory-windows-x86_64.zip`, Scoop a partir de 3.4.0, source, Docker Desktop wrapper com checagens de checksum/self-upgrade); **WSL2 é o caminho suportado oficialmente** no Windows. Não há evidência de operação nativa nesta estação. | `SUPORTADO_OFICIALMENTE` (`support-matrix`, `windows`) |
| 10 | Suporte a Linux | Suportado oficialmente (Linux e NixOS; `install.sh` com verificação SHA-256; systemd de usuário; pacotes rpm/deb/tar.zst; Docker amd64/arm64). | `SUPORTADO_OFICIALMENTE` (`support-matrix`, `install`, `deploy`) |
| 11 | Armazenamento local | Diretório de dados local do operador (por plataforma), contendo wiki Git, índice SQLite derivado, configuração, tokens, logs e spool de hooks; permissões restritivas (`0700`/`0600` em Unix, ACLs no Windows). Sem criptografia em repouso na v1. | `SUPORTADO_OFICIALMENTE` (`DATA_HANDLING`, `SECURITY`) |
| 12 | Armazenamento remoto | Não há SaaS hospedado. O servidor pode rodar em máquina remota via HTTP com bearer; a wiki pode ser espelhada para remoto Git e há backup tarball. `db/` é derivado. | `SUPORTADO_OFICIALMENTE` (`deploy`, `backup`, `security-boundaries`) |
| 13 | Servidor MCP | HTTP Streamable em `/mcp`; padrão stateless, com `--http-stateful` opcional; Bearer via `AI_MEMORY_AUTH_TOKEN`; 27 ferramentas na v3.8.0 (25 em `62d1c90`), incluindo `memory_query`, `memory_read_page`, `memory_write_page`; CLI e hooks consomem o mesmo núcleo. | `SUPORTADO_OFICIALMENTE` (`ARCHITECTURE`, `programmatic-memory`, `mcp-install`) |
| 14 | Codex | Suportado oficialmente: MCP + hooks, `SessionEnd` a partir de Codex CLI 0.145.0; captura de respostas do assistente é opt-in duplo (`--capture-assistant` e `capture_assistant=true`). Nesta estação, Codex existe, mas sem MCP de memória e com `AGENTS.md`/workspace não confiado no projeto. | `SUPORTADO_OFICIALMENTE` (`support-matrix`, `desktop/codex-desktop`) + configuração local `NAO_CONFIRMADO` |
| 15 | OpenCode | Suportado oficialmente (auto-detect V1/V2, MCP + hooks; captura de assistente opt-in). Nesta estação OpenCode v2.5.1 não tem MCP/hook de memória configurado. | `SUPORTADO_OFICIALMENTE` (`support-matrix`, `mcp-install`) + `OPERACIONAL_COMPROVADO` (ausência local) |
| 16 | Claude (Code e Desktop) | Claude Code suportado oficialmente (12 eventos, plugin marketplace, hooks, captura de assistente opt-in); Claude Desktop Chat é MCP-only (sem hooks) e Claude Code/Desktop Code tab é suportado. Claude Code/Desktop ausentes nesta estação. | `SUPORTADO_OFICIALMENTE` (`support-matrix`, `desktop/claude-desktop`) |
| 17 | Antigravity | Antigravity CLI suportado (`serverUrl` + hooks `agy`, hooks globais em `~/.gemini/config/hooks.json`, `SessionStart` injeta handoff); não há evidência de Antigravity IDE standalone suportado no mesmo nível. Nesta estação `agy` v1.5.28 existe sem MCP de memória (`mcp_config.json` vazio). | `SUPORTADO_OFICIALMENTE` (`support-matrix`, `desktop/antigravity`) + `OPERACIONAL_COMPROVADO` (ausência) |
| 18 | Busca textual | FTS5 no SQLite, índice lexical, entidades/links vizinhos e ferramentas de consulta; funciona sem embeddings. | `SUPORTADO_OFICIALMENTE` (`ARCHITECTURE`, `vector-backend-policy`) |
| 19 | Busca semântica | Híbrida via embeddings armazenados no vetor/índice SQLite; desligável com `embedding_provider="none"` (nesse caso opera FTS-only com aviso). No código fixado pela PR #1, a configuração de exemplo desliga embeddings. | `SUPORTADO_OFICIALMENTE` (`local-embeddings`, `config-properties`) + `ENCONTRADO_NO_CODIGO` (exemplo PR #1) |
| 20 | Modelos de embedding | Local em processo com Candle: `all-MiniLM-L6-v2` (default, ≈87 MB), `intfloat/multilingual-e5-small` (≈470 MB) ou `BAAI/bge-small-en-v1.5` (≈128 MB); sem provider definido, o default é local e o download ocorre best-effort em background. Providers remotos opcionais: OpenAI, Voyage, Google Gemini, Copilot e OpenAI-compatible. | `SUPORTADO_OFICIALMENTE` (`local-embeddings`, `DATA_HANDLING`) |
| 21 | Modelos externos | LLM é opcional para consolidação, dream, auto-improve e síntese; default é zero-LLM. Se configurado, o conteúdo pode sair para o provedor; `DATA_HANDLING` identifica o provider de embedding/LLM como principal caminho de saída. Configuração da PR #1 evita esses caminhos ao máximo. | `SUPORTADO_OFICIALMENTE` (`DATA_HANDLING`, `config-properties`) |
| 22 | Operação offline | Núcleo e busca FTS funcionam offline; embeddings locais exigem download inicial dos pesos (ou instalação airgapped com artefatos preparados); `embedding_provider="none"` permite operação sem modelos; não há telemetria/analytics/crash reporting/update check. | `SUPORTADO_OFICIALMENTE` (`airgapped-install`, `DATA_HANDLING`) |
| 23 | Recursos principais | Wiki, busca híbrida, briefing de sessão, captura por hooks, sessões, handoffs, workstreams, mensagens entre agentes, management UI, usuários/SSO/self-service keys, backup, lifecycle externo, auto-scope, OKF, decay/consolidação/dedup opt-in. | `SUPORTADO_OFICIALMENTE` (`features`, `docs/*`) |
| 24 | Sincronização entre computadores | A wiki é um repositório Git real com checkpoints e pode ser espelhada para remoto Git; há backup/restore tarball e modelo de servidor remoto. Sync multiestação com resolução de conflitos e convergência não foi testado nesta estação; não é garantido automaticamente. | `SUPORTADO_OFICIALMENTE` (`backup`, `deploy`) + `NAO_CONFIRMADO` para operação real |
| 25 | Backup e restauração | `ai-memory backup` gera tarball com wiki + snapshot SQLite + `config.toml` interno; exclui tokens/credenciais/config externa/raw/logs/models. `db/` é derivado e reconstruível; `raw/` é ledger imutável opcional; tokens nunca devem ser versionados. | `SUPORTADO_OFICIALMENTE` (`backup`) |
| 26 | Acesso e autenticação | CLI, MCP/HTTP, UI de gerenciamento e hooks; Bearer root em `[auth]`, arquivo de token owner-only; HTTP não-loopback sem auth falha fechado; instalações antigas em loopback podiam operar sem auth; single-tenant. | `SUPORTADO_OFICIALMENTE` (`SECURITY`, `config-properties`, `programmatic-memory`) |
| 27 | Isolamento entre projetos/workspaces | Escopos `workspace`/`project`, marker por ancestral mais próximo, `profile.contribute/consume`, `capture.ignore_paths`, busca global apenas explícita, projetos abertos por default ou restritos por root/creator/grants; isolamento estrito entre usuários exige servidores separados. Isolamento operacional nesta estação não comprovado. | `SUPORTADO_OFICIALMENTE` (`marker-file`, `security-boundaries`, `users`, `cross-project-profile`) |
| 28 | Retenção e esquecimento | Manutenção/decay configuráveis; na v3.8.0, `forget_sweep_interval_secs` default 86400 (0 desliga), `maintenance.enabled=true`, `cold_threshold=0.20`, `hard_delete_after_days=180`, half-lives por tier; `dream.enabled=false` e `dedup_cold_clusters=false` por default. A PR #1 desliga sweep/dream/scheduler e exige aprovação para auto-improve. | `SUPORTADO_OFICIALMENTE` (`config-properties`) + `ENCONTRADO_NO_CODIGO` (exemplo PR #1) |
| 29 | Deduplicação e idempotência | O importador da PR #1 usa `memory_write_page` com `create_only=True`, compara corpo/metadados e distingue `created`/`unchanged`/`conflict`; no servidor, dedup de clusters frios (`DBSCAN`) é opt-in e desligado por default. A qualidade da deduplicação real não foi testada. | `ENCONTRADO_NO_CODIGO` (`memory_sync.py`, testes) + `SUPORTADO_OFICIALMENTE` (`capture-and-dedup`) |
| 30 | Informações desatualizadas | Risco real: a wiki captura o que o agente viu, não a verdade do repositório; seeds antigos podem contradizer decisões novas (exemplo concreto: seed de vídeo da PR #1 vs MKT-VIDEO-002). Não há invalidação automática garantida contra a fonte canônica; é necessário proveniência, data, revisão e preferência pelas fontes versionadas vigentes. | `SUPORTADO_OFICIALMENTE` (`temporal`, `ARCHITECTURE`) + achado direto na PR #1 |

---

## 6. Versões de referência

| Componente | Versão / ponto | Data | Observação |
| --- | --- | --- | --- |
| Repositório local (`origin/main`) | `4c009a6401d2603ef3c2b832949571db3e004ac6` | 22/12/2026 | Base documental da AUD-02.2 |
| Branch documental antes da AUD-02.2 | `3fc74da680af9dd3ef168cf76d12b787b4f199d6` | 23/12/2026 | Dois commits da AUD-02.1 |
| PR #1 | head `ed43716fef011b3a16341ee2625e78dd6f5c1694`; merge-base `62a54a585488d02e49afba3c0b293e493f7bc29e` | 31/10/2026 | 4 commits, 24 arquivos; 918 commits atrás da `main` |
| AI Memory fixado pela PR #1 | `62d1c90dd040d472dfec4e5a2144ba24db878e7d` (Cargo 3.3.0) | 31/10/2026 | 101 commits à frente da tag v3.3.0 |
| AI Memory tag v3.3.0 | tag anotada `218b4c657e3f4f1536dc277b243602be8e492ecb` → commit `4d4d9ca389145bf16dcb56122626162833335ec8` | 30/10/2026 | 30 assets |
| AI Memory v3.8.0 | tag `32fb41b1` | 22/12/2026 | 30 assets; documentação funcional consultada |
| AI Memory v3.8.1 | tag `bf6e470d` | 12/2026 | Release mais recente observada na consulta |
| AI Memory HEAD upstream | `0bf95254243a3a9062599f4ea02f093fc03332e6` | 22/12/2026 | Estado observado do repositório público |
| EGM no repositório | bundle `0.1.1` (manifesto), 87 arquivos; upstream `70406c4d22cc7ea8299637c2c5b44625c48b3f08` | instalado 17/11/2026 | Ver item 8; não coincide com a tag v0.1.1 |
| EGM upstream v0.1.1 | tag `dea7761de06ce5b51c177ebb9bba0469f24af5a4` | 06/11/2026 | 7 skills, 9 arquivos diferentes do bundle local |
| EGM upstream v0.2.0 | `95a088f4348798a1e0053d026d27d9b4b81ec613` | 04/12/2026 | 24 arquivos diferentes do local; adiciona `openai/` com `egm-in-chat` |
| EGM upstream HEAD | `b60338cdfbccfd2783ada25473513f3b2a20ac5f` | 22/12/2026 | Observado na consulta |
| Ferramentas da estação | Python 3.15.3; Node 26.15.0; OpenCode v2.5.1; Codex 26.1218.5643.0; Antigravity `agy` v1.5.28 | 23/12/2026 | Metadados da AUD-02.1; `gh` e `ai-memory` ausentes |

---

## 7. Funcionamento comprovado das configurações (`.ai-memory.toml`)

### 7.1 Quem lê o arquivo e qual é o efeito real

O marker é lido por hooks e comandos do AI Memory (CLI a partir de v1.20; documentação `marker-file.md` em 3.3.0 e 3.8.0), que resolvem o ancestral mais próximo declarando chaves. O plugin Hermes lê campos de roteamento, mas ignora `[capture]`. **O marker não instala hooks, não configura MCP e não redireciona um MCP já cadastrado** (como já registra `AGENTS.md`). Nesta estação não há binário, hook, servidor ou MCP de AI Memory consumindo o arquivo: portanto, o efeito operacional comprovado de **todas** as opções é **nenhum**; o que se descreve abaixo é o efeito documentado se houver um consumidor ativo.

### 7.2 Opção por opção do `.ai-memory.toml` atual (sem alteração)

| Opção atual | Consumidor / efeito quando ativo | Evidência | Situação nesta estação |
| --- | --- | --- | --- |
| `workspace = "marketing"` | Agrupa a memória no workspace lógico `marketing`; escopo de busca e roteamento | `marker-file.md`; `AGENTS.md` fixa `workspace="marketing"` | `CONFIGURADO_LOCALMENTE`, sem consumidor |
| `project = "marcasalao"` | Nome do projeto dentro do workspace; define escopo de recuperação/captura e identidade de projeto | `marker-file.md`; diverge do `project="marcasalao-marketing"` da PR #1 | `CONFIGURADO_LOCALMENTE`; nomenclatura a decidir |
| `server = "central-marketing-marcasalao"` | Seleciona perfil nomeado em `<data_dir>/servers.toml` e token em `<data_dir>/auth-tokens/<nome>`; nunca contém URL/token; se o perfil não existir, falha fechado | `marker-file.md` (“Routing capture to another server”), `find_server_selection` em 3.3.0/`62d1c90` e 3.8.0 | Perfil não registrado localmente; **fail-closed** se ativado sem configuração; não comprova servidor remoto |
| `[profile] contribute = false` | O projeto nunca aprende/contribui com a memória compartilhada | `marker-file.md` v3.8.0 | Conservador e coerente; sem consumidor |
| `[profile] consume = false` | Recusa digest/perfil de projeto em consultas e `apply` | `marker-file.md` v3.8.0 | Conservador; evita contaminação por perfil alheio |
| `[briefing] inject_on_session_start = true` | Hooks de início de sessão podem injetar briefing do projeto | `marker-file.md`; `support-matrix` | **Não operacional** sem hooks; se ativado, exige revisão do conteúdo injetado |
| `[briefing] max_chars = 4000` | Limita briefing a 4000 caracteres (clamp oficial 1500–20000, default 4000) | `marker-file.md` | Configuração válida; sem consumidor |
| `[recall] default_global = false` | Busca padrão restrita ao workspace/projeto; busca global só sob pedido | `marker-file.md`; `AGENTS.md` | Conservador; sem consumidor |
| `[capture] ignore_paths = [...]` (8 padrões) | Evita captura de eventos em `.env`, `.env.*`, `**/.env`, `**/.env.*`, `private/**`, `scratch/**`, `.agents/**`, `memory/**` | `marker-file.md`; `capture.ignore_paths` | Cobertura razoável, mas não inclui `.workspace/**`, `.codex/**` ou configurações privadas; sem consumidor |
| `[handoff] deliver_on_session_start = false` | Não entrega handoff pendente automaticamente no início da sessão | `marker-file.md` | Conservador; alinhado a `AGENTS.md` (handoff não é autorização); sem consumidor |
| Comentário sobre handoff | Texto inerte; apenas explica a escolha | YAML/TOML | Não funcional |

### 7.3 Configuração futura recomendada (proposta, **não aplicada**)

Se o titular autorizar uma ativação futura, a configuração recomendada é:

- **Manter** `workspace="marketing"`, `[profile] contribute=false/consume=false`, `[recall] default_global=false`, `[briefing] max_chars=4000`, `[handoff] deliver_on_session_start=false` e a lista conservadora de `capture.ignore_paths`, **acrescentando** `.workspace/**`, `.codex/**` e `.git/**` (e revisando se `marcas/*/posts/**` deve ficar fora da captura).
- **Decidir antes de ativar:** `project` canônico (`marcasalao` ou `marcasalao-marketing`) e se o projeto será único para Marca Salão Marketing/Multitrack Hub ou separado por marca. Não usar markers de marca por conta própria.
- **`server`:** remover `server` até existir perfil explicitamente provisionado e testado em `<data_dir>/servers.toml`, ou registrar o perfil com token próprio da estação; nunca embutir URL/token no marker. Sem isso, a ativação falhará fechado.
- **`briefing.inject_on_session_start`:** manter `false` até existir conteúdo curado e um teste de injeção que prove que apenas regras/datas/proveniência são injetadas, sem dados privados nem handoff automático; se aprovado, `true` com `max_chars` entre 4000 e 6000.
- **Servidor, se houver:** `bind` em loopback, auth bearer obrigatório, `capture_assistant=false`, `embedding_provider="none"` (ou `local` explicitamente após avaliar CPU/disco/privacidade), `auto_improve.require_approval=true`, `auto_improve.scheduler.enabled=false`, `dream.enabled=false`, `forget_sweep_interval_secs=0` ou política de retenção aprovada, `maintenance.enabled` conforme decisão e backup dos tokens fora do Git. Revalidar cada chave contra a versão fixada — o exemplo da PR #1 é referência, não verdade atual.
- **Guardrails:** continuar proibindo auto-setup/upgrade genérico e importação automática de históricos; `--plan` antes de `--apply`; nenhuma captura de credenciais; conferir `capture.ignore_paths` e `security-boundaries`.

---

## 8. Estado real do Elephant-Goldfish Model (EGM)

### 8.1 O que é e o que não é

O **Elephant-Goldfish Model (EGM)** é um protocolo de raciocínio e revisão de engenharia (descoberta/design “Elephant” + crítica adversarial em contexto limpo “Goldfish”), empacotado como plugin com skills, agentes/personas e padrões de documento. **Não é ferramenta de memória:** não mantém banco, wiki, MCP server, hook de aprovação, analytics, conta ou serviço hospedado; seus artefatos são arquivos de workspace/design que não têm retenção automática. A documentação oficial o recomenda para mudanças importantes, não para tudo, e afirma que ele não é memória (`faq.md`, `privacy.md`).

### 8.2 Arquitetura, papéis e critérios

- **Bundle versionado:** `.agents/plugins/egm/` com 87 arquivos versionados (368.275 bytes versionados; 374.753 bytes em disco por detalhes de checkout/EOL), licença Apache-2.0 preservada, 8 skills (`egm-bootstrap`, `egm-brainstorm`, `egm-draft`, `egm-drift-report`, `egm-lite`, `egm-resolve`, `egm-review`, `egm-review-loop`), 10 personas/orquestradores em `agents/` e 5 padrões em `resources/document_standards/`.
- **Papéis:** Elephant amplia o problema (contexto, alternativas, riscos, design); Goldfish revisa em **contexto fresco** e procura falhas, premissas, riscos de simplicidade/removibilidade. `egm-review` e `egm-brainstorm` exigem esse isolamento; `egm-lite` é o protocolo rápido; `egm-bootstrap` prepara descoberta local; `egm-draft` e `egm-resolve` estruturam especificação e decisão; `egm-drift-report` mede divergência entre código e documento.
- **Critérios e artefatos:** entrega “artifact-first”, perguntas uma por vez conforme `execution_instructions.md`, gates de consenso/qualidade, sem resumos que substituam o artefato. `execution_instructions.md` menciona scratchpad fora da árvore do projeto — isso conflita com a regra de armazenamento `<RAIZ>/.workspace/` e exige adaptação antes de uso.

### 8.3 Independência, subagentes e IDEs

- O isolamento Goldfish é lógico/contextual, **não** isolamento de filesystem ou de instruções. Em harnesses que só oferecem `fork_context:false`/`fork_turns:"none"`, os turnos são isolados, mas arquivos e instruções compartilhados continuam visíveis. Se o harness não tiver subagente com contexto limpo, a revisão deve ser interrompida e reportada, nunca simulada na conversa principal.
- Suporte documentado: Antigravity CLI/App/extensão (IDE standalone não listada como suportada), Codex, Claude Code, OpenCode, Cursor, Copilot e outros, com instruções próprias por harness. Nesta estação: OpenCode v2.5.1 tem a ferramenta de subagente no harness, mas **não** tem as 8 skills EGM registradas na sessão (31 skills de projeto + 9 de usuário) nem o adapter OpenCode instalado; Antigravity `agy` v1.5.28 tem plugin `egm 0.1.1` instalado em 11/12/2026, porém `plugin_data/egm` vazio e estado “unmatched” no catálogo remoto; Codex não tem plugin EGM comprovado.
- Nesta missão, subagentes foram proibidos pelo pedido; portanto o EGM **não foi executado**.

### 8.4 Persistência e histórico real

O EGM não persiste memória própria: grava artefatos onde o operador mandar. No repositório, `.workspace/tmp/egm/` está vazio nesta estação; não há banco, serviço, MCP ou sincronização EGM. O guia versionado (`docs/designs/GUIA-EGM.md`) registra instalação em 17/11/2026 e instruções offline. O uso histórico comprovado por documentos é o gate **TEMPORAL-01/TEMPORAL-02**: `TEMPORAL-02-ELEPHANT-GOLDFISH.md` (12/11/2026) contém 16 pontos adversariais e Goldfish de simplicidade/removibilidade, com veredito aprovado apenas para execução local; também há referência a rodada noturna em `ESTADO-ATUAL-HISTORICO.md` e `2026-11-18_DRIFT_REPORT.md`. Não há evidência local de execução recente nem de que o plugin instalado no Antigravity corresponda exatamente ao bundle versionado.

### 8.5 Versão versionada versus instalada versus upstream

| Instância | Identidade e conteúdo | Igualdade / diferença | Uso comprovado |
| --- | --- | --- | --- |
| Bundle versionado em `<RAIZ>/.agents/plugins/egm/` | Manifesto e guia dizem `0.1.1`; 87 arquivos; 8 skills; Apache-2.0; commit upstream fixado `70406c4d` (18/11/2026) | Todos os 87 blobs idênticos a `70406c4d`. **Não** é idêntico à tag upstream v0.1.1 (`dea7761d`, 7 skills, 9 arquivos diferentes): o bundle contém `egm-lite` e equivale a um ponto posterior ao tag | Verificado offline por `verify_egm_install.py`; sem execução de skill nesta estação |
| Plugin instalado no Antigravity (perfil de usuário fora do repositório versionado) | `egm 0.1.1`, origem `antigravity-plugins-official`, instalado em 11/12/2026 | Cópia separada; não há prova de que seja o mesmo commit do bundle; `plugin_data` vazio e “unmatched” no sync remoto | Instalado, sem evidência de uso |
| Adapter OpenCode | `adapters/opencode/install.py` experimental (alvo upstream `opencode-ai@1.18.29`) | Não instalado; OpenCode local é v2.5.1 e não lista skills EGM | Nenhum |
| Upstream v0.1.1 (tag `dea7761d`) | 7 skills, sem `egm-lite` | 9 arquivos diferentes do bundle local | Referência de versão |
| Upstream v0.2.0 (`95a088f4`, 04/12/2026) | 24 arquivos diferentes do local, 0 ausentes; adiciona `openai/` com 9 skills, incluindo `egm-in-chat` (só no pacote OpenAI); mantém 8 skills nos harnesses repo-based | `egm-bootstrap` encolheu 432→99 linhas (24.090→12.970 bytes) e `egm-review` 426→104 linhas (24.257→13.490 bytes) pelo commit `ef27af6b` (“Trim... and share common execution rules”); `egm-lite` 428→437 linhas; 35 commits/77 arquivos entre `70406c4d` e v0.2.0 | Não instalada; atualização exige decisão do titular e nova verificação |
| Upstream HEAD observado | `b60338cd` (22/12/2026) | Evolução posterior à v0.2.0 | Não usada |

### 8.6 Custo de contexto do EGM local

| Skill (`SKILL.md`) | Bytes | Linhas |
| --- | ---: | ---: |
| `egm-bootstrap` | 24.090 | 432 |
| `egm-brainstorm` | 15.205 | 271 |
| `egm-draft` | 17.479 | 321 |
| `egm-drift-report` | 3.169 | 67 |
| `egm-lite` | 23.868 | 428 |
| `egm-resolve` | 8.541 | 187 |
| `egm-review` | 24.257 | 426 |
| `egm-review-loop` | 10.325 | 199 |
| **Total das 8 skills** | **126.934** | **2.331** |

Sem tokenizador local (`tiktoken` ausente), a medição é em bytes/linhas. O bundle inteiro tem 87 arquivos e 368.275 bytes versionados. Carregar todas as skills de uma vez seria caro; o desenho pressupõe carga sob demanda da skill pertinente. A v0.2.0 reduziria quase pela metade as duas skills mais pesadas (`egm-bootstrap` e `egm-review`), mas isso é uma possibilidade futura, não estado atual.

> **Adendo AUD-02.3R (23/12/2026):** a coluna “Bytes” acima mistura bytes armazenados e caracteres (com e sem LF normalizado) e o total não é reproduzível. Valores corrigidos e método definido estão em [AUD-02-3R-REVISAO-E-INTEGRIDADE.md](AUD-02-3R-REVISAO-E-INTEGRIDADE.md) §7 (ex.: `egm-bootstrap` 24.522 B / 24.090 chars LF; `egm-review` 24.683 B / 24.216 chars LF; bundle 87 arquivos / 374.753 B em disco). Tabela original preservada sem reescrita.

### 8.7 Conclusão do estado real do EGM

O EGM está **presente, versionado, íntegro e verificável offline**, com uso histórico documentado em gates de design, mas **não está operacionalizado em todos os harnesses** e não substitui memória. Deve ser mantido como ferramenta de engenharia sob demanda, com versão fixada e decisão explícita antes de atualizar; o bundle não deve ser confundido com o plugin instalado no Antigravity nem com o upstream v0.2.0/HEAD.

---

## 9. Duplicidades e sobreposições

| Par / grupo | É duplicidade literal? | Sobreposição real | Avaliação e destino |
| --- | --- | --- | --- |
| Bundle EGM `.agents/plugins/egm/` × `.agents/plugins/marketplace.json` | Não | O marketplace é catálogo com um único plugin `egm`; aponta para o bundle, não copia skills | Manter ambos; fonte única é o bundle |
| Bundle EGM × guia `docs/designs/GUIA-EGM.md` | Não | Guia descreve estrutura/uso; não replica o texto das skills | Manter separação; guia precisa ser atualizado só se o bundle mudar |
| Bundle EGM × plugin instalado no Antigravity (perfil de usuário) | Cópia de runtime fora do Git, não literalmente comparada | Duas instâncias do mesmo plugin (uma versionada, outra instalada por usuário) | Não é duplicidade no repositório; registrar que a instalada não é fonte portátil e não tem uso comprovado |
| Bundle EGM × upstream v0.2.0/HEAD | Não (local é pin mais antigo) | Evolução upstream divergente | Não atualizar sem decisão; evitar fork manual dentro do repo |
| Skills EGM × `.agents/skills/` (31 skills de projeto) | Não | Propósitos distintos: EGM é protocolo de revisão; skills de projeto são capacidades operacionais (HyperFrames, etc.) | Sem duplicação a remover |
| `.ai-memory.toml` atual da `main` × `.ai-memory.toml` da PR #1 | Sim em finalidade, conteúdo diferente | Mesmo arquivo raiz com projetos/opções divergentes | PR #1 substituída pelo marker atual; não reintroduzir o antigo |
| Markers de marca propostos na PR #1 × marker raiz | Potencial | Escopos por marca dentro do mesmo monorepo | Decisão do titular; enquanto não houver, não criar |
| `AGENTS.md`/`CLAUDE.md`/`README.md` atuais × diffs da PR #1 | Sim em intenção | Seções de memória concorrentes com redações antigas | Rejeitar diffs; manter fonte canônica única (`AGENTS.md`) |
| `memory/` da PR #1 × documentação canônica (`AGENTS.md`, `WORKFLOW.md`, `docs/`) | Parcial | Seeds de regras/decisões/procedimentos repetem regras já canônicas | Se a memória existir, seeds devem ser resumos com proveniência e links, não segunda fonte |
| `memory/common/_rules/video-sem-audio.md` × `AGENTS.md` (VIDEO CLEAN) | Conflito, não duplicate | Regra antiga e regra vigente incompatíveis | Descartar o seed antigo |
| `memory/README.md` × `docs/AI-MEMORY-OPERACAO.md` | Parcial | Dois níveis de explicação da mesma instalação histórica, com alegações e versão desalinhadas | Não publicar como estado; no máximo histórico datado |
| `memory/common/_rules/referencias-publicadas-recentes.md` × `AGENTS.md` (regra das duas campanhas mais recentes) | Parcial | A regra da `main` repete resumo de parte da regra operacional | Aceitável como conteúdo de memória derivado; manter fonte canônica em `AGENTS.md` e data de revisão |
| `tools/memory_sync.py` × 59 READMEs de posts | Não | O importador gera páginas de campanha sob demanda via Git; não duplica conteúdo no repositório | Manter se aprovado; não copiar READMEs para `memory/` |
| Memória nativa de Codex/Antigravity × documentação do projeto | Não verificável (bancos privados não lidos) | Histórico de sessão/conversa pode reter informação do projeto fora do Git | Não é fonte portátil nem auditável; não integrar como verdade |
| `.workspace/logs/aud022-memory/` × documentos versionados | Não | Evidências sanitizadas estão fora do Git por desenho | Não versionar; relatório guarda a síntese |

Não foram encontradas duas cópias literais do mesmo arquivo versionado de memória/EGM na `main`; as duplicidades relevantes são de **intenção** (markers e seções de memória da PR #1) e sobreposição funcional de regras.

---

## 10. Compatibilidade

| Dimensão | Situação | Risco / condição |
| --- | --- | --- |
| AI Memory 3.3.0/`62d1c90` → 3.8.x | Schema de marker com `server`/`[profile]` já existia em 3.3.0/`62d1c90`; v3.8.0 tem 27 ferramentas MCP (25 em `62d1c90`) e novos recursos/defaults; `config-properties` tem 223 chaves na v3.8.0 | Upgrade não validado; exige congelar versão, ler changelog, testar backup/restore e revisar `config.toml`; **não** assumir compatibilidade total |
| Protocolo MCP do importador da PR #1 | Usa JSON-RPC/MCP `2024-11-05` via HTTP, `initialize` + notificação, parser SSE, rejeita `Mcp-Session-Id` stateful; servidor v3.8.0 opera `/mcp` stateless por default (stateful opcional) | Provável compatibilidade básica, mas **não testada** contra 3.8.x; validar em ambiente descartável antes de `--apply` |
| Python do importador | `tools/memory_sync.py` exige Python 3.11+ (`tomllib`); workflow usa 3.11; estação tem Python 3.15.3 | Necessário `python -B` para não gerar `__pycache__` no checkout; não executar nesta missão |
| Windows / Linux | AI Memory: Linux suportado, Windows via WSL2 suportado, Windows nativo experimental; PR #1 alega ativação Windows/Hermes, não verificável; EGM roda em Antigravity/Codex/OpenCode conforme harness | Não prometer paridade Windows nativo; testar em WSL2/Linux antes de produção |
| Regra de armazenamento `<RAIZ>` | AI Memory usa por default diretório de dados local do usuário/plataforma (fora do checkout) e hooks/configuração privada; `AGENTS.md` exige que arquivos do projeto fiquem dentro de `<RAIZ>`/`.workspace/` | **Bloqueio de compatibilidade importante:** qualquer ativação deve configurar `data_dir` explicitamente dentro de `<RAIZ>/.workspace/` (ou política aprovada), além de revisar MCP/hooks privados; o default violaria a regra de portabilidade |
| Marker atual × ausência de perfil | `server="central-marketing-marcasalao"` sem `<data_dir>/servers.toml` registrado localmente | Fail-closed ao ativar; não induzir a erro achando que o servidor existe |
| EGM × harnesses atuais | Bundle verificado offline; OpenCode 2.5.1 sem skills EGM registradas e adapter experimental aponta para `opencode-ai@1.18.29`; Antigravity com plugin 0.1.1 instalado, sem dados e “unmatched”; Codex sem plugin EGM | Não afirmar operação multi-IDE; testar cada harness antes de prometer suporte; EGM exige subagente em contexto limpo |
| EGM × atualização v0.2.0 | 24 arquivos diferentes, `egm-bootstrap`/`egm-review` muito menores, `egm-in-chat` só no pacote OpenAI | Atualização pode reduzir custo de contexto, mas muda contrato e exige revisão/decisão; não atualizar automaticamente |
| EGM × armazenamento | `execution_instructions.md` menciona scratchpad fora da árvore; regra local exige `<RAIZ>/.workspace/` | Adaptar instrução/artefatos para `.workspace/tmp/egm/` antes de uso |
| VIDEO CLEAN × seeds PR #1 | `video-sem-audio.md` exige SRT/legendas queimadas; MKT-VIDEO-002 vigente proíbe | Incompatível; descartar/reescrever |
| Atualização de docs/contagens | Novo relatório muda o total documental de 369 para 370 e o estado das missões | Reconciliar MAPA-DOCUMENTAL, GESTAO-DE-MISSOES e docs vivos na mesma entrega |

---

## 11. Comparação dos cinco cenários arquiteturais (A–E)

> **Reconstrução explícita:** o pedido original não preservou, nos arquivos lidos, a definição literal dos cenários A–E. Os cinco cenários abaixo são **cenários arquiteturais de memória** reconstruídos pela AUD-02.2 para comparar as alternativas possíveis. Eles **não** são os cenários A–E de `docs/contexto/PROVA-RETOMADA-AUD-01.md`, que tratam de retomada documental em situações simuladas. Qualquer decisão do titular deve usar estas definições ou substituí-las explicitamente.

| Cenário | Definição | Como funcionaria | Vantagens | Desvantagens / riscos | Custo e portabilidade |
| --- | --- | --- | --- | --- | --- |
| **A. Status quo governado** | Manter Git + documentação versionada + `.workspace/` + EGM sob demanda; AI Memory permanece apenas como marker inerte e PR #1 arquivada/histórica; memória nativa de IDE não é fonte oficial | Continuidade pelo protocolo entre IDEs, `AGENTS.md`, docs vivos, Git/PR/CI; EGM em gates pontuais; nenhum serviço de memória | Zero instalação, zero dado fora do Git, menor superfície de segurança, funciona em qualquer harness com filesystem/Git; já comprovado nesta estação | Recuperação depende de leitura disciplinada e curadoria manual; histórico de conversa não é pesquisável; mais esforço humano de contexto | Custo atual; portátil via Git; nenhuma dependência nova |
| **B. AI Memory local single-user** | Instalar AI Memory em uma estação (preferencialmente WSL2/Linux, ou Windows experimental) com wiki Git local, data dir dentro de `<RAIZ>/.workspace/`, embeddings `none` ou local, sem LLM externo; hooks em um único harness primeiro; EGM separado | Captura controlada + briefing/consulta local; importador `--plan` e `--apply` para seeds curados; backup tarball; documentação continua canônica | Busca mais rica, briefing entre sessões, baixo risco de nuvem se offline e sem LLM; testa valor real sem multiestação | Instalação/serviço local, manutenção de versão, risco de capturar dados sensíveis, data dir fora do padrão se não configurado, memória pode ficar obsoleta; Windows nativo experimental | Média; portabilidade parcial (wiki pode ir ao Git; banco/config/tokens são locais); requer decisão e política de retenção |
| **C. AI Memory remoto compartilhado** | Um servidor AI Memory por workspace/perfil (ex.: `central-marketing-marcasalao`), várias estações autenticadas por bearer, sincronização via Git remoto/backup, possivelmente WSL2/Linux | Briefing/handoff/busca centralizados; múltiplos computadores e IDEs consumindo o mesmo servidor; perfis de servidor no marker | Colaboração e continuidade entre estações; um só lugar para consolidated memory | Servidor é single-tenant e exige auth/TLS/rede; precisa decidir onde hospedar sem violar armazenamento; sincronização multi-máquina não é automática nem comprovada; exposição de dados sensíveis e credenciais; complexidade operacional | Alta; portabilidade depende de infraestrutura e backup; só se houver real necessidade multiestação |
| **D. Memória nativa das IDEs como camada principal** | Usar apenas históricos/memórias internas de Codex, Antigravity, OpenCode etc. como “memória”, mantendo docs/Git como anexos | Cada IDE recupera sessões anteriores com seus próprios mecanismos | Zero esforço de infraestrutura local | Bancos proprietários/opacos, não versionados, não portáteis entre IDEs/estações, sem proveniência ou controle de retenção; risco de vazamento; não auditável; já há dados internos não lidos nesta estação | Baixo custo imediato, mas alto risco de lock-in e perda de continuidade; incompatível com a regra de portabilidade |
| **E. Híbrido federado controlado (recomendado preliminar)** | Núcleo canônico no Git/docs (`A`) como fonte de verdade + EGM sob demanda + `.workspace/` local para rascunho/evidência; AI Memory **opcional e derivado** (cenário B, depois eventualmente C se houver necessidade comprovada), sem captura automática inicial, sem LLM/embedding externo, com data dir dentro de `<RAIZ>/.workspace/`, escopos separados por marca e aprovação explícita; memória nativa de IDE nunca é fonte oficial | Documentação e decisões mandam; memória externa só acelera recuperação e nunca decide; EGM revisa, não memoriza; cada camada tem contrato e limite; seeds curados com data/proveniência e VIDEO CLEAN | Combina portabilidade e baixo risco com possibilidade de ganho futuro; preserva EGM e aproveita o que há de bom na PR #1 sem mesclá-la; permite evolução por gates | Exige disciplina de curadoria e decisões do titular (nomenclatura, marca, retenção, data dir); não implementado nesta missão; pode adicionar complexidade se usada antes de haver dor real | Médio no início; começa no custo de A e só cresce com decisão explícita; portabilidade mantida pelo Git |

**Leitura comparativa:** A e E são os únicos cenários compatíveis com o estado atual e com a regra de armazenamento; D é rejeitável como fonte oficial; B é o experimento mínimo seguro se o titular quiser testar AI Memory; C só se justifica após B provar valor e houver requisito multiestação real. A recomendação preliminar é **E com default operacional A** (não instalar nada agora).

---

## 12. Recomendação de arquitetura

### 12.1 Comparação dos mecanismos A–H

| Mecanismo | É fonte de verdade? | Persistência / formato | Portabilidade | Estado comprovado nesta estação | Papel recomendado | Limites / riscos |
| --- | --- | --- | --- | --- | --- | --- |
| **A. Documentação versionada** (`docs/`, `AGENTS.md`, `CLAUDE.md`, `WORKFLOW.md`, decisões) | **Sim** | Markdown no Git | Total entre estações/IDEs | `OPERACIONAL_COMPROVADO`: carregada nesta sessão, validada e versionada | Fonte primária de regras, estado, decisões e procedimentos | Volume alto; exige índice, curadoria e leitura disciplinada; pode ficar desatualizada se não reconciliada |
| **B. Git / PR / CI** | **Sim** para histórico e proveniência | Commits, branches, PRs, checks | Total, com remoto | `OPERACIONAL_COMPROVADO`: branch, commits, CI da AUD-02.1 verdes | Versionamento, alinhamento entre estações, revisão e gate de integração | Não é mecanismo de recuperação semântica; PRs Draft dependem de acesso/ferramenta; branch suja no checkout principal exige cuidado |
| **C. AI Memory** | Não (camada derivada) | Wiki Git + SQLite derivado + config/tokens locais | Condicional (wiki via Git; banco/config/tokens locais; remoto só com servidor) | **Não operacional** nesta estação; marker inerte; PR #1 histórica | **Opcional** futura camada de briefing/consulta/índice, nunca autoridade; cenário B/E | Instalação, segurança, data dir fora de `<RAIZ>`, conteúdo desatualizado, captura indevida, complexidade; Windows experimental; exige decisão |
| **D. EGM (Elephant-Goldfish)** | Não; protocolo de engenharia | Arquivos de design/artefatos sob demanda | Total via bundle versionado (quando o harness suportar) | Bundle verificado offline; uso histórico documentado; não executado nesta missão | Gate de descoberta/design/revisão em mudanças importantes; complementa A/B | Isolamento Goldfish exige subagente limpo; custo de contexto (~127 KB das 8 skills); versão antiga vs upstream 0.2.0; conflito de scratchpad; não é memória |
| **E. Skills** (`.agents/skills/`, 31 de projeto + 9 de usuário) | Não; procedimentos carregados sob demanda | `SKILL.md` versionados ou de usuário | Boa via Git; skills de usuário são locais | `CONFIGURADO_LOCALMENTE`/presentes; 31 de projeto carregadas na sessão | Execução de fluxos especializados (HyperFrames, etc.) sob demanda | Não guardam estado nem decisões; skills de usuário não sincronizam; sobreposição conceitual com EGM só se mal usadas |
| **F. MCPs / conectores** | Não; canal de ferramentas | Configuração local/servidor | Depende do conector | Nesta estação: `rune` (UI) e namespaces embutidos; nenhum MCP de memória; Antigravity sem MCP | Acesso controlado a ferramentas e dados externos; não confundir com memória | Superfície de segurança/credenciais; estado e permissões fora do Git; AUD-02.3 é a auditoria própria |
| **G. Memória nativa das IDEs** | **Não** | Bancos proprietários locais (não lidos nesta auditoria) | Nula entre IDEs/estações | Existência conhecida (Codex/Antigravity), conteúdo não inspecionado por política | Apenas conveniência local transitória; nunca fonte oficial | Opacidade, retenção desconhecida, sem proveniência, risco de vazamento/lock-in, não auditável |
| **H. `.workspace/`** | Não; área local descartável/evidência | Arquivos/diretórios locais ignorados pelo Git | Nula por desenho; só artefatos promovidos ao Git ficam portáteis | `OPERACIONAL_COMPROVADO`: logs da AUD-02.1/AUD-02.2, worktree de trabalho | Rascunhos, logs, evidências, worktrees e ferramentas portáteis; nunca fonte de regra nem retomada obrigatória | Não aparece em `git status`; pode ser perdido; não sincroniza; exige limpeza e não pode guardar segredo |

### 12.2 Distribuição recomendada de responsabilidades

| Responsabilidade | Dono primário | Camadas de apoio | Observação |
| --- | --- | --- | --- |
| Regras do projeto, autorizações e identidade | `AGENTS.md` (com `CLAUDE.md` como ponte) | `docs/` e decisões | Fonte única; seeds de memória não podem virar segunda fonte |
| Estado vigente, missões, pendências e próximo passo | `docs/contexto/` e `docs/governanca/` | Git/PR | Atualizado por missão; não depender de memória externa |
| Histórico de decisões e evidências datadas | `docs/decisoes/`, `docs/auditorias/`, docs `HISTORICO` | Git e `.workspace/logs/` local | Datas e escopo explícitos; histórico não autoriza ação |
| Mudança, revisão, rastreabilidade e CI | Git + PR + validações locais | GitHub Actions | Sempre conferir branch/commit/PR; não presumir merge |
| Revisão crítica de arquitetura/design | EGM sob demanda | Documentos de design/artefatos | Requer subagente em contexto fresco; não é obrigatório para tarefas simples |
| Procedimentos operacionais especializados | Skills de projeto | EGM/guia de fluxo | Carregar apenas a skill pertinente; não confundir com memória |
| Recuperação rápida entre sessões (futuro opcional) | AI Memory (se aprovada) | Git/docs como verdade; briefing curto | Derivada, reversível, com data/proveniência, sem captura automática inicial |
| Rascunho, logs, worktrees e evidência local | `.workspace/` | — | Nunca única cópia de conteúdo permanente; nunca segredo |
| Ferramentas externas e credenciais | Configuração privada por estação | MCP/conectores sob allowlist | Fora do Git; AUD-02.3 aprofunda MCPs; nunca reutilizar token entre projetos |

### 12.3 Isolamento conceitual entre projetos e marcas

- **Marca Salão Marketing (este repositório):** workspace lógico proposto `marketing`, projeto atual `marcasalao`; se AI Memory for adotada, um único projeto/workspace com escopos de marca decididos explicitamente (tag/escopo `marcasalao` e `multitrackhub`) ou projetos separados — decisão do titular. Nunca habilitar busca global por default (`default_global=false`), nem `contribute/consume=true` sem desenho de escopo.
- **Multitrack Hub:** compartilha o monorepo e o Git, mas tem identidade, site, regras de CTA e campanhas próprios em `marcas/multitrackhub/`, `tenants/multitrack-hub/` e `AGENTS.md`. Se houver memória, seus seeds e capturas não podem vazar para a Marca Salão nem vice-versa; markers de marca só existem na PR #1 (não aprovados).
- **Salao02:** repositório/produto distinto, fora deste checkout; não foi acessado nesta missão (apenas metadados da estação indicam confiança do Codex nesse caminho). Deve ter workspace, projeto, data dir, perfil de servidor e token próprios; nenhum compartilhamento de memória, MCP, credencial ou captura de histórico. A simples existência de um token/canal local não autoriza uso cruzado.
- **Living Notebook:** não há integração encontrada neste repositório nem nesta estação; deve ser tratado como produto/tenant independente, com contrato e memória próprios se algum dia integrar. Nenhuma referência cruzada deve ser criada por inferência.

**Regras de isolamento default-deny propostas:** um workspace/projeto por domínio; data dir e credenciais distintos; sem busca/global recall automática; sem importação de históricos de outra marca/projeto; `capture.ignore_paths` mínimo; nenhuma captura de segredos; revisão de qualquer seed com proveniência; testes de não vazamento entre escopos antes de ativar multi-marca; nunca usar memória nativa de IDE de outro projeto como contexto. Nenhuma dessas regras foi ativada ou testada operacionalmente nesta missão.

### 12.4 Arquitetura preliminar recomendada

```mermaid
flowchart TD
  G["Git + PR/CI<br/>(branch, revisão, rastreabilidade)"] --> D["Documentos canônicos<br/>AGENTS, docs/, decisões, estado"]
  D --> R["Retomada entre IDEs<br/>protocolo + validação"]
  D --> E["EGM sob demanda<br/>gate de engenharia (não memória)"]
  W[".workspace/<br/>logs, rascunhos, worktrees, evidências"] -. "artefato promovido por commit" .-> G
  D -. "se autorizado: seeds curados<br/>data/proveniência" .-> M["AI Memory local opcional<br/>(camada derivada, cenário B/E)"]
  M -. "briefing/consulta auxiliar<br/>nunca fonte de verdade" .-> R
  IDE["Memória nativa de IDE<br/>(apenas conveniência local)"] -. "não é fonte oficial" .-> R
  MCP["MCPs / ferramentas<br/>AUD-02.3"] -. "acesso controlado" .-> R
```

**Decisão preliminar:** adotar o **cenário E com operação padrão A**. Em termos práticos: (1) não instalar nem ativar AI Memory agora; (2) não mesclar a PR #1; (3) manter o `.ai-memory.toml` atual sem alteração até decisão; (4) manter o bundle EGM versionado como está, verificável offline, sem atualização automática; (5) só autorizar um piloto local do cenário B (uma estação, um harness, `data_dir` dentro de `<RAIZ>/.workspace/`, embeddings locais ou `none`, sem captura automática) se o titular reconhecer a dor de recuperação e aceitar o custo operacional; (6) qualquer uso remoto (cenário C) fica condicionado a revisão de segurança e política de armazenamento.

---

## 13. Riscos priorizados

| Prioridade | Risco | Probabilidade / impacto | Mitigação recomendada |
| --- | --- | --- | --- |
| P1 | Tratar a PR #1 ou `docs/AI-MEMORY-OPERACAO.md` como estado operacional atual, quando a ativação não é comprovada nesta estação | Alta / Alto | Não mesclar; rotular como histórico/proposta; manter estado real “não operacional” nos docs vivos |
| P1 | Seed antigo de vídeo (`video-sem-audio.md`) contradizer MKT-VIDEO-002 e induzir produção com SRT/legenda queimada | Alta se importado / Alto | Descartar o seed; qualquer memória futura deriva de `AGENTS.md`/VIDEO CLEAN com data e validação |
| P1 | Ativar AI Memory com `data_dir` default fora de `<RAIZ>`, violando a regra de armazenamento/portabilidade | Alta se instalação padrão / Alto | Antes de qualquer instalação, decidir e testar `data_dir` dentro de `<RAIZ>/.workspace/` ou política específica; não usar setup automático |
| P1 | Vazamento de dados sensíveis/credenciais por captura, hooks, embeddings/LLM externos ou spool não sanitizado | Média / Alto | `capture_assistant=false`, embeddings locais/`none`, sem provedores externos, `ignore_paths` ampliado, revisão de permissões/ACL, nenhum token em Git, `--plan` antes de `--apply` |
| P1 | Contaminação cruzada entre Marca Salão, Multitrack Hub, Salao02 e Living Notebook | Média / Alto | Escopos, data dir, perfis, tokens e servidores separados; `default_global=false`; `contribute/consume=false`; proibição de importação cruzada |
| P1 | Marker atual `server="central-marketing-marcasalao"` apontar para perfil inexistente e falhar fechado quando ativado | Média / Médio | Provisionar perfil explicitamente ou remover `server` na futura configuração; testar antes de ativação |
| P2 | Bundle EGM local (0.1.1 + commit `70406c4d`) divergir do upstream v0.2.0 e do plugin instalado no Antigravity, com atualização manual gerando fork | Média / Médio | Manter versão fixada e verificador offline; decidir atualização em missão própria; nunca editar bundle à mão |
| P2 | Custo de contexto do EGM (~127 KB nas 8 skills) e carga desnecessária em tarefas simples | Média / Médio | Usar apenas em mudanças importantes e carregar sob demanda; avaliar v0.2.0 (redução das skills pesadas) com decisão |
| P2 | Simular Goldfish na conversa principal ou rodar EGM sem subagente limpo, invalidando a revisão independente | Média / Alto | Interromper e reportar quando o harness não garantir contexto fresco; registrar limitação |
| P2 | `execution_instructions.md` do EGM pedir scratchpad fora da árvore, conflitando com `<RAIZ>/.workspace/` | Alta se executado sem adaptação / Médio | Adaptar instruções/artefatos para `.workspace/tmp/egm/` antes de qualquer execução |
| P2 | Memória nativa das IDEs ser usada como verdade não auditável entre estações | Média / Alto | Não ler bancos privados sem autorização; classificar como conveniência local, nunca fonte oficial |
| P2 | `tools/memory_sync.py` ser executado contra versão atual sem validação de protocolo/fixture real | Média / Médio | Manter não executado até decisão; revisar protocolo MCP e testar em ambiente descartável com `--plan` |
| P3 | Workflow `memory-check.yml` usar actions sem pin por SHA ou permissões amplas | Baixa / Médio | Se adotado, fixar SHAs e `permissions: contents: read` |
| P3 | Docs vivos e contagens divergirem (369→370, referências a auditoria não iniciada, link quebrado) | Média / Baixo | Reconciliar na mesma entrega e rodar `validate_docs.py` + testes |
| P3 | `AI_MEMORY_AUTH_TOKEN`/tokens de estação vazarem em logs ou prints | Baixa / Alto | Nunca imprimir ambiente/credenciais; logs sanitizados; revisar comandos antes de rodar |
| P3 | PR documental sem Draft/CI visível por falta de `gh`/token | Alta / Médio | Registrar bloqueio técnico; push normal; tentar mecanismo legítimo disponível; acompanhar CI pelo SHA quando possível |

---

## 14. Decisões necessárias do titular

| # | Decisão | Opções | Recomendação da auditoria |
| --- | --- | --- | --- |
| D1 | Destino da PR #1 | (a) manter aberta como histórico; (b) fechá-la futuramente; (c) autorizar recuperação seletiva em nova branch | (a) agora; não mesclar; só (c) depois de decisão sobre AI Memory |
| D2 | Instalar AI Memory nesta estação | (a) não instalar (cenário A); (b) autorizar piloto local B; (c) autorizar servidor remoto C | (a) agora; (b) apenas se houver dor real e aceitação das condições de `data_dir`/isolamento |
| D3 | Identidade canônica do projeto | `project="marcasalao"` (atual) × `"marcasalao-marketing"` (PR #1) × projeto por marca | Manter `marcasalao` até decisão explícita; documentar nomenclatura |
| D4 | Marker por marca | Criar markers `marcas/marcasalao` e `marcas/multitrackhub` × projeto único com tags/escopos | Não criar agora; se AI Memory for aprovada, começar com projeto único e escopos documentados |
| D5 | Perfil `central-marketing-marcasalao` | Provisionar perfil real × remover `server` × manter inerte | Não provisionar sem desenho de servidor; remover na futura configuração ativa se não houver perfil |
| D6 | Embeddings e LLM | `none` (FTS) × `local` in-process × provider externo | `none` ou `local` somente; nunca provider externo sem avaliação de dados |
| D7 | Retenção/captura | Automática × manual/curada × desligada | Manual/curada; `capture_assistant=false`, sweep/dream/scheduler off, aprovação humana |
| D8 | EGM: manter/atualizar | Manter bundle 0.1.1/`70406c4d` × avaliar v0.2.0 × instalar adapter OpenCode | Manter e verificar offline; atualização e adapter em missão própria |
| D9 | EGM no Antigravity | Investigar plugin “unmatched” × remover/ignorar × reinstalar | Apenas registrar; nenhuma alteração de plugin sem autorização |
| D10 | Acesso para criar PR Draft | Fornecer `gh`/token/conector × delegar ao titular × aceitar branch sem PR | Titular decide; não instalar ferramenta nem extrair credencial; branch e push já bastam para revisão |
| D11 | Escopo da próxima auditoria | AUD-02.3 (MCPs) × AUD-02.4 (memória nativa/desenho do piloto) | Priorizar AUD-02.3; AUD-02.4 somente após decisão sobre D2/D6/D7 |

---

## 15. Documentos criados e atualizados

| Documento | Ação | Conteúdo |
| --- | --- | --- |
| `docs/engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md` | Criado | Este relatório (AUD-02.2 / MS-MEMORY-2002) |
| `docs/README.md` | Atualizado | Contagem 370, links para AUD-02.2, estado das missões e fontes |
| `docs/INICIO-AQUI.md` | Atualizado | Estado das missões e contagem documental |
| `docs/contexto/README.md` | Atualizado | Índice de contexto, missões, pendências e links |
| `docs/contexto/ESTADO-ATUAL.md` | Atualizado | Estado vigente das missões, contagem 370, achados AUD-02.2 |
| `docs/contexto/HANDOFF.md` | Atualizado | Handoff vigente da AUD-02.2 e próximo passo |
| `docs/contexto/PROXIMOS-PASSOS.md` | Atualizado | Fila vigente pós-AUD-02.2, AUD-02.3 |
| `docs/governanca/GESTAO-DE-MISSOES.md` | Atualizado | AUD-02.1 e AUD-02.2 como auditorias concluídas; P-06/PEND-CONTEXT-01 com estado real |
| `docs/governanca/MAPA-DOCUMENTAL.md` | Atualizado | 370 documentos, classe HISTORICO 203, Apêndice A e notas das linhas afetadas |
| `.workspace/logs/aud022-memory/*` | Criado (local, fora do Git) | Evidências sanitizadas, síntese e validações; não versionado |

Nenhum arquivo de configuração de memória, MCP, IDE, plugin EGM, credencial ou workflow foi alterado em conteúdo funcional; os documentos acima são registro de auditoria/governança.

---

## 16. Testes e validações

As validações obrigatórias serão executadas após a reconciliação documental; os resultados exatos são registrados abaixo e em `.workspace/logs/aud022-memory/validacoes.txt` (local, não versionado).

| Verificação | Comando | Resultado |
| --- | --- | --- |
| Validador documental | `python -B tools/validate_docs.py` | **PASS** — 24/24 verificações; 370 `.md` próprios, 370 linhas de mapa, 1.520 links, 165 docs vivos; classes válidas |
| Testes do validador | `python -B -m unittest tools.tests.test_validate_docs -v` | **OK** — 10 testes, 3,727 s |
| Testes de execução | `python -B -m unittest tools.tests.test_run_tests -v` | **OK** — 48 testes, 3,461 s |
| Verificador EGM offline | `python -B tools/verify_egm_install.py` | **OK** — `EGM verification OK: 8 skills, 10 agents, 5 standards, manifests and workspace wiring verified.` |
| Espaços em branco/diff | `git diff --check` e checagem de espaços/tabs no relatório novo | **OK** — exit 0; 0 problemas de espaço em branco (inclusive no arquivo não rastreado) |
| Varredura de segredos | busca de padrões de token/chave (`ghp_`, `github_pat_`, `sk-`, `AKIA`, chave privada, `token=`/`senha=`/`api_key=`, `AI_MEMORY_AUTH_TOKEN=`) nos 9 arquivos alterados | **OK** — 0 achados (nenhum valor sensível impresso) |
| Contagem documental | `validate_docs.py` comparando `own-markdown-files` × mapa × Apêndice A | **OK** — 370 documentos (HISTORICO 203; nova linha `AUD-02-2-MEMORIA-E-EGM.md`) |
| Estado Git | `git status --short --branch` e `git worktree list --porcelain` | Conferido antes do commit: branch `docs/aud-02-1-context-inventory` alinhada a `origin/...`; 8 docs modificados + relatório novo; checkout principal e 20 worktrees preservados (ver item 18) |

Não foram executados: scripts da PR #1 (`memory_sync.py`, testes, workflow), instalação/execução de AI Memory, hooks, chamadas de IA, renderizações, subagentes/EGM, acesso a outros repositórios ou bancos privados.

---

## 17. Commits, push, PR e CI

| Etapa | Resultado |
| --- | --- |
| Commits da AUD-02.2 | Commit principal `013c0d1ddd3e2226c87aa35716b027efd853acc6` (`docs(aud-02.2): audita memoria, AI Memory/PR #1 e EGM e reconcilia estado documental`) na branch `docs/aud-02-1-context-inventory`; um commit de fechamento posterior atualiza apenas este relatório com os resultados finais (por isso o SHA final é o do topo da branch, conferível no Git; autorreferência exata é impossível). |
| Push | **Concluído** — `git push origin HEAD:docs/aud-02-1-context-inventory` (`3fc74da6..013c0d1d`), seguido do push do commit de fechamento. |
| PR documental (Draft) | **Bloqueada tecnicamente nesta estação; nenhuma PR foi criada.** Consulta pública `GET /pulls?head=Jonatasbottaro:docs/aud-02-1-context-inventory&state=all` retornou 200 com lista vazia (não existe PR para a branch). Mecanismos tentados/verificados: `gh` ausente no PATH; `GH_TOKEN` e `GITHUB_TOKEN` ausentes; `POST /pulls` sem autenticação retornou **401**; página de comparação do GitHub aberta no browser do app mostrou “Sign in” e nenhum formulário de criação (sessão não autenticada); nenhum conector/MCP GitHub disponível. Nenhuma credencial foi extraída, impressa ou armazenada; o browser foi fechado depois. A branch está no remoto para o titular abrir a PR Draft manualmente. |
| CI no SHA final | Verificado no GitHub Actions para o commit principal `013c0d1d`: 2 checks (`0/2` inicialmente pendentes); estado final e SHA de fechamento registrados no handoff da resposta e em `.workspace/logs/aud022-memory/ci-final-status.txt`. |
| PR #1 | Preservada sem alteração; segue `open`, `draft=true`, não mesclada |

---

## 18. Handoff de armazenamento

- **`<RAIZ>` real nesta estação:** valor resolvido localmente por `git rev-parse --show-toplevel`, registrado no handoff da resposta final (não fixado neste documento versionado para manter portabilidade); o worktree de trabalho fica em `<RAIZ>/.workspace/worktrees/aud021-context`.
- **Diretórios auxiliares:** `.workspace/worktrees/aud021-context` (reutilizada, não criada nesta missão), `.workspace/logs/aud022-memory/` (novo, evidências sanitizadas) e `.workspace/logs/aud021-context/` (já existente). Todos sob `<RAIZ>`.
- **Arquivos permanentes no Git:** relatório AUD-02.2 e documentos de governança/contexto listados no item 15, na branch `docs/aud-02-1-context-inventory`. Os arquivos necessários em outras estações ficam versionados no Git; nenhum documento permanente fica só em `.workspace/`.
- **Arquivos mantidos somente em `.workspace/`:** evidências sanitizadas da pesquisa e validações (`estado-inicial.txt`, `pr1-arquivos.txt`, `pr1-commits.txt`, `upstream/`, síntese, validações, `ci-final-status.txt`), logs transitórios e worktree. Não sincronizam e não são fonte de verdade.
- **Worktrees:** nenhuma criada, movida ou removida nesta missão; 20 registros permanecem; checkout principal intocado.
- **Ferramentas portáteis:** nenhuma nova; ferramentas existentes (`gh` ausente, `ai-memory` ausente) não foram instaladas/atualizadas.
- **Temporários:** nenhum arquivo de projeto criado fora de `<RAIZ>`; os auxiliares desta missão estão em `.workspace/`.
- **`git status --short` e worktrees:** após o commit de fechamento, `git status --short` fica vazio (árvore de trabalho limpa na branch `docs/aud-02-1-context-inventory`); o checkout principal permanece na branch `fix/hf-first-06f5-audiovisual-recovery` com alterações locais preservadas; 20 worktrees registradas, nenhuma criada/movida/removida nesta missão. `git worktree list --porcelain` foi conferido antes e depois.

**Confirmação:** Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `<RAIZ>` (valor real informado no handoff da resposta final).

---

## Respostas objetivas

1. **Vale recuperar a PR #1?** Não como integração direta. Ela está 918 commits atrasada, tem seed incompatível com o VIDEO CLEAN, alega operação não comprovada e sobrepõe arquivos já evoluídos na `main`. Vale preservá-la como histórica e, se o titular aprovar AI Memory, recuperar seletivamente apenas componentes revisados em nova proposta.
2. **Quais partes reaproveitar?** Prioridade: `tools/memory_sync.py` e `tools/tests/test_memory_sync.py` (com adaptação e testes); depois `.github/workflows/memory-check.yml`, `memory/config/server.toml.example`, `memory/README.md`, `memory/templates/campanha.md` e seeds compatíveis (fontes/autorizações, memória operacional, consulta/encerramento, identidades, quadrado compartilhado, fluxo Multitrack Hub, procedimentos após revisão). Descartar `video-sem-audio.md`, os diffs antigos de `AGENTS.md`/`CLAUDE.md`/`README.md` e o marker raiz superado; markers de marca ficam pendentes de decisão.
3. **Vale instalar o AI Memory?** Não agora. O cenário recomendado é A/E (docs/Git como verdade, EGM sob demanda, sem serviço). Se houver autorização, começar por um piloto local B, uma estação/um harness, `data_dir` dentro de `<RAIZ>/.workspace/`, embeddings `none` ou locais, sem LLM externo, sem captura automática e com `--plan` antes de `--apply`. Servidor remoto C só depois de prova de valor e revisão de segurança/política de armazenamento.
4. **Manter o Elephant?** Sim, como protocolo de engenharia em mudanças importantes, não como memória. Manter o bundle versionado `0.1.1`/`70406c4d` íntegro e verificado offline; não atualizar para v0.2.0 nem instalar adapters sem decisão; corrigir/adaptar o ponto de scratchpad para `.workspace/tmp/egm/`; não simular Goldfish sem subagente limpo.
5. **Há sobreposição relevante?** Sim, funcional: os seeds da PR #1 repetem regras de `AGENTS.md`/docs e competem com o marker atual; a PR #1 tem seções duplicadas de memória; memória nativa de IDE compete com a continuidade documental. Não há duplicação literal do bundle EGM no repositório: `.agents/plugins/egm/`, o catálogo `marketplace.json` e o guia têm papéis distintos; o plugin instalado no Antigravity é cópia de runtime externa ao Git e sem uso comprovado. EGM não se sobrepõe ao AI Memory em função (um revisa, o outro memoriza).
6. **Qual arquitetura preliminar?** Cenário E com operação padrão A: Git + documentação canônica como fonte de verdade, `.workspace/` para evidência local, EGM sob demanda, memória nativa de IDE apenas como conveniência descartável, AI Memory opcional e derivado (nunca autoridade), isolamento default-deny por workspace/projeto/marca/token. Nada disso é instalado nesta missão.
7. **O projeto funciona sem memória externa?** Sim. A AUD-02.1, esta AUD-02.2, a validação documental e a continuidade entre IDEs funcionam com Git, documentos canônicos, protocolo de retomada e `.workspace/`, sem AI Memory, MCP de memória, hook ou serviço ativo. A limitação é o custo manual de recuperação/curadoria; a memória externa seria conveniência derivada, não requisito de operação.
8. **O que pesquisar na AUD-02.4?** Não há definição oficial de AUD-02.4 nos arquivos lidos; a fila documentada tem AUD-02.3 (MCPs em profundidade). Se a fila avançar para AUD-02.4, recomenda-se pesquisar: (a) memórias nativas das IDEs e dados locais de sessão (inventário de controles, retenção e riscos, sem leitura de conteúdo privado); (b) desenho detalhado de um piloto local do AI Memory (data dir dentro de `<RAIZ>`, versão fixada 3.8.x, protocolo MCP, backup/restore, retenção, isolamento por marca/projeto e testes de não vazamento); (c) viabilidade de autenticação/PR Draft e sincronização segura entre estações; (d) promoção ou arquivamento da PR #1 conforme decisão do titular.

---

## Fontes e limitações

**Fontes públicas oficiais consultadas (somente leitura, sem executar conteúdo obtido):**

- AI Memory: `https://github.com/akitaonrails/ai-memory` (README, DATA_HANDLING, SECURITY, ARCHITECTURE, `marker-file.md`, `config-properties.md`, `support-matrix.md`, `backup.md`, `local-embeddings.md`, `vector-backend-policy.md`, `security-boundaries.md`, `deploy.md`, `airgapped-install.md`, `programmatic-memory.md`, `desktop/*` e demais docs baixados em `.workspace/logs/aud022-memory/upstream/v380/`; código/versões e releases via API do GitHub).
- Elephant-Goldfish Model: `https://github.com/google/elephant-goldfish-model` (README, docs de harnesses, privacidade, FAQ, releases e comparação de commits/tags via API do GitHub; bundle local em `.agents/plugins/egm/`).
- Repositório local: Git (`origin/main`, branch documental, branch da PR #1), `AGENTS.md`, `.ai-memory.toml`, `memory/common/_rules/referencias-publicadas-recentes.md`, `docs/designs/GUIA-EGM.md`, `tools/verify_egm_install.py`, `docs/contexto/*`, `docs/governanca/*` e artefatos históricos do EGM.

**Limitações explícitas:**

- Auditoria estática/somente leitura: AI Memory não foi instalado, executado, conectado ou testado em runtime; os testes e o importador da PR #1 não foram executados.
- Bancos internos de memória/histórico das IDEs não foram abertos; credenciais, tokens e arquivos privados não foram lidos nem reproduzidos.
- Outros repositórios (Salao02, Living Notebook) e serviços remotos (Postiz, Hermes, ComfyUI, Servidor02) não foram acessados; alegações históricas da PR #1 não foram verificadas.
- Não houve subagentes nem execução do EGM; o isolamento Goldfish não foi testado.
- A documentação oficial do AI Memory foi extraída majoritariamente na v3.8.0; a tag v3.8.1 foi identificada, mas não teve todo o conteúdo funcional relido.
- Os cenários A–E de arquitetura de memória foram reconstruídos nesta auditoria porque a definição literal do pedido original não estava preservada nos arquivos; não substituem os cenários de retomada de `PROVA-RETOMADA-AUD-01.md`.

MS-MEMORY-2002 — AUD-02.2 ENCERRADA

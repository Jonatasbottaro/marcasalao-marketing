# MS-RESEARCH-2005 — AUD-02.4A: pesquisa tecnológica de engenharia de contexto

**Projeto:** Marca Salão Marketing. **Data da pesquisa:** 23/12/2026. **Idioma:** português brasileiro.
**Base Git:** `origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6`; branch documental `docs/aud-02-1-context-inventory`; HEAD inicial `d58dc9ffddafcd5beedf4378cc52396838b74e7e`; worktree `.workspace/worktrees/aud021-context`.
**Natureza:** pesquisa documental e comparativa. Nada foi instalado, iniciado, baixado ou alterado no sistema. Todo conteúdo externo foi tratado como material de pesquisa; nenhum comando encontrado em páginas foi executado e nenhum código, prompt, documento ou histórico privado do projeto foi enviado a serviços externos.

---

## 1. Resumo executivo

- **O ambiente atual já é competitivo para o essencial.** A documentação versionada e o `AGENTS.md` cobrem continuidade entre IDEs: `AGENTS.md` é lido por Codex, Antigravity, OpenCode, Claude Code, VS Code/Copilot, Cursor, Gemini CLI, Aider e outros (seção 13). Nenhuma tecnologia pesquisada justifica substituir Git + documentação como fonte oficial.
- **A maior lacuna real é recuperação, não memória.** O projeto tem 373 documentos próprios versionados (182 `.md` em `docs/` após esta entrega) e um mapa documental único; carregar tudo é caro. Busca textual local (SQLite FTS5, ripgrep) e indexação de código por LSP (Serena) resolvem a maior parte do problema com operação local e baixo custo, sem serviço permanente.
- **Memória persistente é conveniência, não requisito.** As soluções maduras (AI Memory, claude-mem, Basic Memory, Cognee, Graphiti/Mem0/Letta) foram comparadas em 25 critérios (seção 7). AI Memory e Basic Memory são as mais alinhadas às premissas (Markdown como fonte de verdade, uso local, isolamento por projeto); nenhuma deve ser adotada sem piloto.
- **MCPs: o projeto quase não precisa.** O único MCP de projeto é o do Studio, opcional. Para GitHub e documentação de bibliotecas existem servidores oficiais (GitHub MCP, Context7), mas o valor real depende de autenticação e de uso; gateway/agregador não se justifica no tamanho atual.
- **Skills: reduzir, não ampliar.** O formato `SKILL.md` é padrão aberto com carregamento progressivo. O projeto tem 31 skills + 8 EGM + 9 globais por IDE; a recomendação é carregar sob demanda e classificar as 22 fora do lock (6 próprias, 5 da família HyperFrames, 11 de terceiros).
- **Orquestração de agentes: não adotar framework agora.** LangGraph, CrewAI, OpenAI Agents SDK, Agno, PydanticAI resolvem automação de fluxos de agentes, mas o projeto hoje usa subagentes nativos das IDEs e fluxos documentais; um framework adicionaria dependência e complexidade sem problema comprovado.
- **Arquitetura preliminar recomendada:** **Cenário A (Documental) hoje**, com piloto do **Cenário B (Documental com indexação)** usando Serena + SQLite FTS5; **Cenário C (memória local)** somente depois de decisão do titular e piloto de AI Memory. Cenários D–F não se justificam agora.
- **Nada foi homologado.** Toda avaliação é documental; notas são qualitativas e há itens `NAO_VERIFICADO` explícitos.

## 2. Objetivos

Responder, com evidência pública e documentação oficial, se existem soluções tecnológicas que melhorem o desenvolvimento assistido por IA neste projeto em: continuidade entre IDEs, redução de desperdício de contexto e de créditos, recuperação de decisões anteriores, entendimento de código, evitar retomada de missões encerradas, autonomia em missões longas, confiabilidade, isolamento entre projetos/tenants, organização de ferramentas, independência de soluções proprietárias e desenvolvimento modular sustentável.

A missão é exclusivamente investigativa: não instala, não ativa serviços e não altera o funcionamento do projeto. A conclusão indica o que é `RECOMENDADA_PARA_ESTUDO`, `RECOMENDADA_PARA_PILOTO`, `PROMISSORA`, `MANTER_COMO_REFERENCIA`, `REDUNDANTE`, `COMPLEXIDADE_EXCESSIVA`, `INCOMPATIVEL` ou `EVIDENCIA_INSUFICIENTE`.

## 3. Metodologia

1. **Identidade e estado Git** reconfirmados antes de qualquer leitura (branch `docs/aud-02-1-context-inventory` @ `d58dc9ff`, alinhada ao remoto; `origin/main` @ `4c009a64`; 20 worktrees; checkout principal preservado).
2. **Leitura do estado do projeto:** relatórios AUD-02.1, AUD-02.2, AUD-02.3 e AUD-02.3R (via mapa documental), `ESTADO-ATUAL.md`, `HANDOFF.md`, `PROXIMOS-PASSOS.md`, `GESTAO-DE-MISSOES.md`, `MAPA-DOCUMENTAL.md`, `AGENTS.md`, `CONTINUIDADE-ENTRE-IDES.md`.
3. **Coleta pública:** documentação oficial e repositórios oficiais (GitHub) para identidade, mantenedor, licença, atividade e versão; API pública do GitHub para metadados de repositório e última release; páginas oficiais para funcionamento. Datas e commits registrados na seção 6.
4. **Filtragem por categoria:** a lista ampla foi separada em memória, indexação, engenharia de contexto, MCP, skills, orquestração, IDEs, documentação, armazenamento/busca e modelos locais; finalistas selecionados por adequação às premissas (seção 4).
5. **Avaliação ponderada:** notas 0–5 com os pesos definidos pela missão (seção 18), `NAO_VERIFICADO` quando não havia evidência, e cobertura de evidência declarada.
6. **Cenários arquiteturais** A–F desta missão (não confundir com os cenários A–E da AUD-02.2 nem com os C01–C10 da AUD-02.3).
7. **Limite:** não houve benchmark, instalação, execução de modelo ou teste de ferramenta; nenhuma nota prova desempenho real.

## 4. Estado atual do projeto

Fonte: documentos canônicos e relatórios das auditorias anteriores (23/12/2026), sem reabrir investigações encerradas.

- **Fonte de verdade:** Git versionado + documentação em `docs/` (373 `.md` próprios após esta entrega), com `AGENTS.md` na raiz como contrato operacional e `CLAUDE.md` como ponte.
- **Continuidade:** protocolo de 12 passos em `docs/contexto/CONTINUIDADE-ENTRE-IDES.md`; estados de missão em `GESTAO-DE-MISSOES.md`; zona vigente separada do histórico (`*-HISTORICO.md`).
- **Ferramentas de agente instaladas:** 31 skills de projeto em `.agents/skills/` (1.233 arquivos, 20.000.946 B), 8 skills EGM em `.agents/plugins/egm/` (87 arquivos, 374.753 B), 9 skills globais no OpenCode e 8 + `.system` no Codex.
- **MCP de projeto:** apenas `tools/studio_mcp_server.py` (`video-studio-planejamento` 1.0.0, stdio, 2 ferramentas, requer Studio local), opcional.
- **Memória:** `.ai-memory.toml` inerte; AI Memory **não instalado**; PR #1 preservada e não integrada (AUD-02.2).
- **EGM:** bundle versionado 0.1.1 íntegro; plugin do Antigravity divergente/`unmatched` (AUD-02.3R). Upstream atual v0.2.0 (seção 6).
- **GitHub:** `git push` funciona; criação de PR bloqueada por ausência de cliente autenticado (AUD-02.3R).
- **Código:** núcleo `platform/` (TypeScript), `tools/` (Python), `renderers/hyperframes/`, `tenants/`, `templates/`, `orchestration/temporal/`; 2.936 arquivos rastreados antes desta missão.

## 5. Problemas que precisam ser resolvidos

Derivados do estado atual e do pedido do titular, com evidência já registrada:

| # | Problema | Evidência atual | Você realmente precisa de tecnologia nova? |
| --- | --- | --- | --- |
| 1 | Continuidade entre IDEs | `AGENTS.md` + protocolo já funcionam; assimetrias de configuração local (trusts, plugins) | Parcialmente: padronização documental resolve a maior parte; MCP de memória é opcional |
| 2 | Desperdício de contexto | 31 skills + 8 EGM + 9 globais; docs de 3,1 MB; carga mínima simulada 41.136 B | Parcialmente: disciplina de carga e busca local resolvem; sem necessidade de infraestrutura |
| 3 | Consumo de créditos | Contexto grande e repetição de leituras | Parcialmente: menos contexto e subagentes reduzem; ganho exato só com benchmark |
| 4 | Recuperar decisões anteriores | Registros datados + mapa documental; busca manual | Sim, levemente: busca textual local e índice por assunto |
| 5 | Entender o código | O agente lê arquivos por busca/glob/grep | Sim: um indexador simbólico (LSP) ajuda em monorepo/worktrees |
| 6 | Evitar retomada de missões encerradas | Regras explícitas em `GESTAO-DE-MISSOES.md` e no protocolo; validador impede conflito | Não: já resolvido documentalmente; manter |
| 7 | Autonomia em missões longas | Subagentes nativos das IDEs | Não: framework de orquestração não é necessário hoje |
| 8 | Confiabilidade | Validador documental + testes; gates de CI | Não: já há mecanismos; melhorias são incrementais |
| 9 | Isolamento entre projetos/tenants | `<RAIZ>`, `.workspace/`, tenants separados, Studio por instância | Não: já resolvido; memória externa exigiria cuidado extra |
| 10 | Organização das ferramentas | Skills dispersas; lock parcial | Sim, levemente: classificação e pin de procedência |
| 11 | Dependência de proprietários | IDEs são proprietárias; documentação é aberta | Não totalmente: a camada de conhecimento já é aberta; IDEs são escolha do titular |
| 12 | Modularidade | Núcleo `platform/` separado, docs por assunto | Não: arquitetura já modular |

**Conclusão da seção:** 7 dos 12 problemas são resolvidos ou mitigados por organização documental e uso disciplinado das capacidades nativas; 3 pedem ferramenta local leve (busca/indexação); 2 não exigem nada novo. Nenhum exige gateway, banco vetorial ou framework de agentes.

## 6. Fontes consultadas

Todas consultadas em **23/12/2026**, somente leitura. Metadados de repositório obtidos pela API pública do GitHub; versões pela endpoint de última release.

| # | Fonte | URL | Versão/commit | Uso |
| --- | --- | --- | --- | --- |
| 1 | ai-memory (akitaonrails) | https://github.com/akitaonrails/ai-memory | v3.8.0 (22/12/2026) | memória persistente |
| 2 | AI Memory site | https://aimemory.sh/ | — | instalação, integrações |
| 3 | mem0 | https://github.com/mem0ai/mem0 | repo ativo (16/12/2026) | memória |
| 4 | Letta | https://github.com/letta-ai/letta-code | v0.34.117 (23/12/2026) | memória/harness |
| 5 | Cognee | https://github.com/topoteretes/cognee | v1.6.18 (22/12/2026) | memória |
| 6 | Graphiti/Zep | https://github.com/getzep/graphiti | v1.0.1 (17/12/2026) | memória temporal |
| 7 | MCP memory server | https://github.com/modelcontextprotocol/servers/tree/main/src/memory | main | memória mínima |
| 8 | Basic Memory | https://github.com/basicmachines-co/basic-memory | v1.1.0 (06/12/2026) | memória Markdown |
| 9 | claude-mem | https://github.com/thedotmack/claude-mem | v17.19.0 (23/12/2026) | memória multi-harness |
| 10 | Serena | https://github.com/oraios/serena | v2.1.0 (19/10/2026) | indexação de código |
| 11 | Aider repo map | https://aider.chat/docs/repomap.html | doc | técnica de mapa |
| 12 | Tree-sitter | https://github.com/tree-sitter/tree-sitter | repo ativo | parser incremental |
| 13 | Universal Ctags | https://github.com/universal-ctags/ctags | repo ativo | símbolos |
| 14 | GitNexus | https://github.com/abhigyanpatwari/GitNexus | repo ativo | grafo de código |
| 15 | codebase-memory-mcp | https://github.com/DeusData/codebase-memory-mcp | repo ativo | memória de código MCP |
| 16 | CodeGraph (lzehrung) | https://github.com/lzehrung/codegraph | repo ativo | grafo de código |
| 17 | Anthropic — context engineering | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | publicada 29/09/2025 | técnicas de contexto |
| 18 | MCP spec | https://modelcontextprotocol.io/ | docs 2026-07-28 | protocolo |
| 19 | GitHub MCP Server | https://github.com/github/github-mcp-server | v2.4.2 (22/12/2026) | MCP GitHub |
| 20 | MCP Inspector | https://github.com/modelcontextprotocol/inspector | repo ativo | depuração MCP |
| 21 | MCP Registry | https://github.com/modelcontextprotocol/registry | registry.modelcontextprotocol.io | catálogo MCP |
| 22 | Context7 | https://github.com/upstash/context7 | MCP 4.9.19 (22/12/2026) | documentação de libs |
| 23 | Agent Skills | https://agentskills.io | spec | formato de skills |
| 24 | AGENTS.md | https://agents.md/ | formato aberto | instruções entre IDEs |
| 25 | vercel-labs/skills | https://github.com/vercel-labs/skills | v1.12.2 (22/12/2026) | instalador/lock |
| 26 | EGM upstream | https://github.com/google/elephant-goldfish-model | v0.2.0 (04/12/2026) | protocolo de revisão |
| 27 | Superpowers | https://github.com/obra/superpowers | repo ativo | biblioteca de skills |
| 28 | LangGraph | https://github.com/langchain-ai/langgraph | repo ativo | orquestração |
| 29 | CrewAI | https://github.com/crewAIInc/crewAI | repo ativo | orquestração |
| 30 | OpenAI Agents SDK | https://github.com/openai/openai-agents-python | repo ativo | orquestração |
| 31 | Agno | https://github.com/agno-agi/agno | repo ativo | orquestração |
| 32 | PydanticAI | https://github.com/pydantic/pydantic-ai | repo ativo | orquestração |
| 33 | AutoGen | https://github.com/microsoft/autogen | **arquivado** (API 23/12/2026) | orquestração |
| 34 | OpenCode rules | https://opencode.ai/docs/rules/ | doc | IDE |
| 35 | Claude Code memory | https://code.claude.com/docs/en/memory | doc | IDE |
| 36 | Antigravity rules/skills | https://antigravity.google/docs/rules/ | doc | IDE |
| 37 | Codex AGENTS.md | https://developers.openai.com/codex/guides/agents-md | doc | IDE |
| 38 | SQLite FTS5 | https://sqlite.org/fts5.html | doc (atualizada 28/11/2026) | busca textual |
| 39 | sqlite-vec | https://github.com/asg017/sqlite-vec | repo (último push 18/05/2026) | busca vetorial embutida |
| 40 | Obsidian | https://obsidian.md/ | app | interface de leitura |
| 41 | MkDocs Material | https://github.com/squidfunk/mkdocs-material | repo ativo | site documental |
| 42 | Docusaurus | https://github.com/meta/docusaurus | repo ativo | site documental |
| 43 | VitePress | https://github.com/vuejs/vitepress | repo ativo | site documental |
| 44 | Ollama | https://github.com/ollama/ollama | repo ativo | modelos locais |
| 45 | llama.cpp | https://github.com/ggml-org/llama.cpp | repo ativo | modelos locais |
| 46 | DawnLoop — Mem0 vs Zep vs Letta | https://dawnloop.ai/blog/mem0-vs-zep-vs-letta | publicado 12/10/2026 | avaliação independente |
| 47 | Mnemoverse — memory solutions | https://mnemoverse.com/docs/library/ai-memory-solutions-2026-q3 | publicado 21/07/2026 | avaliação independente (publicador é fornecedor) |
| 48 | arXiv 2612.15556 — entity resolution | https://arxiv.org/html/2612.15556 | publicado 02/09/2026 | estudo comparativo |

**Uso das avaliações independentes:** quando um comparativo é escrito por fornecedor (por exemplo, um fabricante de sistema de memória), isso está declarado e a informação é usada apenas para descrever mecanismos, não para declarar vencedor.

## 7. Memória persistente

### 7.1 Candidatas e identidade verificada

Identidade conferida em repositório oficial e API pública do GitHub em 23/12/2026. “Estrelas” é apenas indicador secundário de atividade, nunca critério de qualidade.

| Candidata | Repositório oficial | Licença | Versão/atividade | O que é |
| --- | --- | --- | --- | --- |
| AI Memory | `akitaonrails/ai-memory` | MIT | v3.8.0 (22/12/2026) | Binário Rust: wiki Markdown em Git + índice SQLite (FTS5/entidades/embeddings opcionais) + MCP/HTTP + hooks |
| Basic Memory | `basicmachines-co/basic-memory` | AGPL-3.0 | v1.1.0 (06/12/2026) | MCP sobre Markdown com grafo de observações/relações + índice SQLite; busca semântica opcional |
| claude-mem | `thedotmack/claude-mem` | Apache-2.0 | v17.19.0 (23/12/2026) | Worker local (Bun) + hooks + SQLite/FTS5 + MCP de busca; multi-harness |
| MCP memory server | `modelcontextprotocol/servers/src/memory` | MIT→Apache-2.0 em transição | main | Grafo de conhecimento simples em JSONL + ferramentas MCP |
| Cognee | `topoteretes/cognee` | Apache-2.0 | v1.6.18 (22/12/2026) | Plataforma de memória em grafo (Python), modelos locais opcionais |
| Graphiti/Zep | `getzep/graphiti` / `getzep/zep` | Apache-2.0 | v1.0.1 (17/12/2026) | Grafo temporal bi-temporal; Zep é o serviço gerenciado |
| Mem0/OpenMemory | `mem0ai/mem0` / `mem0ai/openmemory` | Apache-2.0 / MIT | repo ativo; OpenMemory local com último push em 29/07/2026 | Camada de memória com extração por LLM; plataforma comercial separada |
| Letta | `letta-ai/letta-code` | Apache-2.0 | v0.34.117 (23/12/2026) | Harness de agente com memória própria (blocos/MemFS) |
| Serena (memória) | `oraios/serena` | GPL-3.0-or-later (app) + MIT (SolidLSP) | v2.1.0 (19/10/2026) | Toolkit MCP de código com sistema de memória por projeto |
| Documentação versionada | Este repositório (`docs/`) | própria | 373 documentos | Markdown em Git, curadoria humana |
| Auto memory das IDEs | Claude Code | proprietário (app) | doc atual | `MEMORY.md` por projeto em `~/.claude/projects/<projeto>/memory/` |

### 7.2 Avaliação por critério

Legenda: **S** suportado/documentado; **P** parcial ou condicional; **N** não suportado; **NV** `NAO_VERIFICADO` sem evidência suficiente nesta pesquisa. Fontes: seção 6 (docs oficiais e READMEs dos projetos).

**Tabela 7.2.1 — natureza e recuperação (critérios 1–9)**

| Solução | 1 Objetivo | 2 Curto prazo | 3 Longo prazo | 4 Episódica | 5 Semântica | 6 Recuperação seletiva | 7 Deduplicação | 8 Atualização | 9 Contradição |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AI Memory | Memória de agentes de código | S (sessão) | S (wiki) | S | S | S (busca FTS/entidade/vetor opcional) | S (near-duplicates; desligado por padrão) | S (supersession) | S (sinaliza provável contradição) |
| Basic Memory | Memória/knowledge base | P (por conversa) | S | P | S (grafo) | S (tools) | P | S (bm_edit) | P (revisão humana) |
| claude-mem | Contexto entre sessões | S | S | S | P (índice+embeddings) | S (3 passos) | P | P | NV |
| MCP memory | Grafo simples | N | S | P | S (grafo) | S (search/open) | N | S (add/delete) | N (manual) |
| Cognee | Plataforma de memória | P | S | S | S | S | P | P | P (Enterprise bi-temporal) |
| Graphiti/Zep | Grafo temporal | N | S | S | S | S (híbrida) | P | S (invalidação) | S (valid/invalid time) |
| Mem0 | Camada de memória | P | S | P | S | S | P | P (ADD-only OSS) | P (Dream na plataforma) |
| Letta | Harness com memória | S | S | P | P | S (ferramentas) | P | S (reescrita pelo agente) | P |
| Serena | Toolkit de código | N | P (notas) | N | P | S | N | S (edição) | N |
| Docs versionados | Registro do projeto | N | S | S | S | S (grep/mapa) | P (adendos) | S (adendo datado) | S (adendo datado) |
| Auto memory (Claude) | Conveniência da IDE | S | S | P | P | P | P | P | P |

**Tabela 7.2.2 — isolamento, armazenamento e integração (critérios 10–18)**

| Solução | 10 Projeto | 11 Usuário | 12 Tenant | 13 Local | 14 Offline | 15 Banco | 16 Embeddings | 17 LLM | 18 MCP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AI Memory | S (`workspace`,`project`) | S | P (multiusuário no servidor) | S | S (padrão sem LLM) | SQLite (embutido) | P (locais opcionais) | N (padrão) | S |
| Basic Memory | S (projetos) | P | P | S | S | SQLite | P (FastEmbed opcional) | P | S |
| claude-mem | S (por projeto) | P | N | S | P (modelo observador local ou provedor) | SQLite | S (locais) | P (observador) | S |
| MCP memory | P (arquivo por config) | N | N | S | S | nenhum (JSONL) | N | N | S |
| Cognee | S (datasets) | P | P | S | S (com modelos locais) | SQLite/LanceDB/Ladybug (padrão) | P | P | P (API/CLI; MCP via integração) |
| Graphiti/Zep | P (group_id) | P | P | S (com banco de grafo) | P | Neo4j/FalkorDB/Neptune | S | S (extração) | P |
| Mem0 | S (app/user/agent/run) | S | P | P | P | Qdrant/Postgres+pgvector | S | S (extração) | S |
| Letta | P (por agente) | P | P | S | P | própria do harness | P | S | P |
| Serena | S (projeto) | N | N | S | S | arquivos do projeto | N | N | S |
| Docs versionados | S (repo) | N | N (por checkout) | S | S | nenhum | N | N | N |
| Auto memory (Claude) | S (por repo/worktree) | S (usuário) | N | P (fora do repo) | S | arquivos | N | N | N |

**Tabela 7.2.3 — ciclo de vida e operação (critérios 19–25)**

| Solução | 19 Exportação | 20 Exclusão | 21 Backup | 22 Restauração | 23 Retenção | 24 Auditoria | 25 Custo operacional |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AI Memory | S (Markdown/Git) | S (purge com semântica explícita) | S (dir + Git) | S | S (curvas por tier) | S (log de mutações) | Baixo (1 binário, sem LLM por padrão) |
| Basic Memory | S (Markdown) | S | S (arquivos) | S | P | P | Baixo a médio (Python/uv) |
| claude-mem | P | S | P | P | P | P | Médio (worker Bun, modelo observador) |
| MCP memory | S (JSONL) | S | S (arquivo) | S | N | N | Muito baixo |
| Cognee | P | S (forget) | P | P | P | P | Médio a alto (Python + modelos) |
| Graphiti/Zep | P | S | P | P | P | P | Médio a alto (grafo + LLM) |
| Mem0 | P | S | P | P | P | P | Médio (vector store + LLM) |
| Letta | P | S | P | P | P | P | Alto (adotar harness) |
| Serena | S (arquivos) | S | S (Git) | S | P | N | Baixo |
| Docs versionados | S | S (Git) | S (Git + remoto) | S | S (adendos) | S (histórico Git) | Muito baixo |
| Auto memory (Claude) | P | S (`/memory`) | P | P | P | P | Zero (incluso na IDE) |

### 7.3 Leitura dos resultados

- **Melhor alinhamento às premissas do projeto:** AI Memory (Markdown em Git como fonte de verdade, SQLite embutido, LLM opcional, escopo por `workspace`/`project`, MCP) e Basic Memory (Markdown + grafo + MCP, AGPL-3.0). Ambas mantêm a documentação como autoridade se usadas como memória **derivada**.
- **Risco de memória antiga prevalecer sobre decisão vigente:** maior em sistemas que acumulam fatos sem invalidação (Mem0 OSS é ADD-only; MCP memory não tem contradição) e menor em sistemas com supersessão/invalidação (AI Memory, Graphiti/Zep). Em todos, o risco existe se a memória for tratada como fonte de verdade em vez de índice: mitigação é regra de precedência (pedido atual > docs > memória) e revisão humana.
- **Custo de contexto:** sistemas que injetam blocos grandes automaticamente (Letta, claude-mem) consomem mais; sistemas com busca sob demanda (MCP memory, Serena, AI Memory via tools) consomem menos.
- **Windows:** AI Memory declara WSL2 suportado e Windows nativo **experimental** (README); Basic Memory tem notas específicas para Windows/Smart App Control; claude-mem documenta notas de Windows; Serena roda via `uv` (Python) e é multiplataforma. Cognee, Graphiti e Mem0 são Python, potencialmente pesados no Windows nativo.
- **Telemetria:** Cognee envia telemetria anônima por padrão (`TELEMETRY_DISABLED=true` desativa); claude-mem tem analytics anônimo ligado por padrão (`claude-mem telemetry disable`); Basic Memory tem telemetria mínima de funil de nuvem, desativável (`BASIC_MEMORY_NO_PROMOS=1`). AI Memory e MCP memory não têm telemetria documentada nas páginas lidas (`NAO_VERIFICADO` para o binário completo).
- **Serviços externos:** Basic Memory, claude-mem, Mem0, Zep e Letta oferecem produtos comerciais em nuvem; todos têm caminho local documentado, mas a fronteira entre grátis e pago precisa ser verificada antes de qualquer adoção.
- **Banco de dados:** somente Mem0 (vetor), Graphiti/Zep (grafo) e Cognee (grafo+vetor) exigem banco dedicado em algum modo. AI Memory, Basic Memory, claude-mem e MCP memory usam SQLite/arquivos embutidos.
- **Embeddings/LLM:** obrigatórios na extração de Mem0, Zep/Graphiti e Cognee; opcionais em AI Memory, Basic Memory e claude-mem (com observador local). MCP memory e Serena não usam.
- **Documentação como fonte de verdade:** compatível em todas; a condição é operar memória como derivada e incluir precedência documental. Em Mem0/Letta/Graphiti, o risco aumenta porque a memória é a camada primária de trabalho do agente.
- **Ferramentas de terceiros que gravam fora do repo:** auto memory do Claude Code fica em diretório do usuário, fora de `<RAIZ>`; usar apenas como conveniência e nunca como fonte de decisão.

## 8. Indexação e compreensão de código

### 8.1 Candidatas verificadas

| Candidata | Identidade | Licença | Atividade (23/12/2026) | Abordagem |
| --- | --- | --- | --- | --- |
| Serena | `oraios/serena` v2.1.0 | GPL-3.0+ / MIT (SolidLSP) | ativa | LSP + ferramentas simbólicas via MCP |
| codebase-memory-mcp | `DeusData/codebase-memory-mcp` | MIT | ativa | grafo de conhecimento local + MCP |
| GitNexus | `abhigyanpatwari/GitNexus` | NOASSERTION (não confirmada) | ativa | grafo de conhecimento “zero-server” |
| CodeGraph (lzehrung) | `lzehrung/codegraph` | MIT | ativa, 13 estrelas | tree-sitter → grafo, CLI/MCP |
| Aider repo map | `Aider-AI/aider` | Apache-2.0 | último push 22/05/2026 | tree-sitter + PageRank, orçamento de tokens |
| Tree-sitter | `tree-sitter/tree-sitter` | MIT | ativa | parser incremental |
| Universal Ctags | `universal-ctags/ctags` | GPL-2.0 | ativa | tags de símbolos |
| LSP | `microsoft/language-server-protocol` | padrão aberto | ativo | protocolo de servidores de linguagem |
| Sourcegraph / Zoekt | `sourcegraph/zoekt` | Apache-2.0 | Sourcegraph comercial, Cody em EOL (2027) | busca de código em escala |

**Ambiguidade de nome registrada:** existem vários projetos chamados “CodeGraph” (por exemplo `lzehrung/codegraph`, `colbymchenry/codegraph`, `CodeGraphContext`). Não há um “CodeGraph” canônico único; qualquer adoção deve citar o repositório exato. O mesmo vale para “codebase memory” (o verificado é `DeusData/codebase-memory-mcp`).

### 8.2 Avaliação por critério

Legenda: **S** suportado; **P** parcial; **N** não; **NV** não verificado.

| Critério | Serena | codebase-memory-mcp | GitNexus | CodeGraph (lzehrung) | Aider map | Tree-sitter | Ctags | LSP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Python | S | NV | NV | P (via grammars) | S (tree-sitter) | S (grammars) | S | S |
| JavaScript/TypeScript | S | NV | S (projeto TS) | P | S | S | S | S |
| HTML/CSS | S | NV | NV | P | P | S | P | S |
| JSON | S | NV | NV | P | P | S | P | S |
| Markdown | S | NV | NV | P | P | S | P | P |
| Monorepos | S (projeto por subdiretório) | NV | NV | P | P | S | S | S |
| Worktrees Git | S (projeto independente) | NV | NV | P | P | N/A | N/A | S |
| Dependências entre módulos | S (referências LSP) | S (grafo) | S (grafo) | S (deps) | P | N (blocos) | P | S |
| Símbolos | S | S | S | S | S | S (AST) | S | S |
| Referências entre arquivos | S | S | S | S | P | N | P | S |
| Código não utilizado | P | S | NV | NV | N | N | P | P |
| Mapeamento de chamadas | S | S | S | P | P | N | P | S |
| Pontos de entrada | S | S | NV | P | P | N | P | P |
| Busca incremental | S | S | NV | S | P | S (incremental) | P | S |
| Atualização após commits | S (LSP reanalisa) | S | NV | S | P | N/A | P | S |
| Custo de indexação | Baixo/médio (LSP por língua) | Médio | NV | Baixo | Baixo | Muito baixo | Muito baixo | Baixo |
| RAM | Média | NV | NV | Baixa | Baixa | Baixa | Baixa | Média |
| Offline | S | S | S | S | S | S | S | S |
| Windows | S (uv; docs citam VSCode/JetBrains) | NV | NV | NV | S | S | S | S |
| MCP | S | S | P/NV | S | N | N | N | N |

### 8.3 Capacidade de responder às perguntas de engenharia

| Pergunta | Serena | Grafo de código (codebase-memory-mcp/GitNexus) | Tree-sitter/Ctags | Busca textual (grep) |
| --- | --- | --- | --- | --- |
| Onde uma funcionalidade está implementada? | S (símbolos/referências) | S | P | P |
| Quais módulos dependem dela? | S | S | P | P |
| Quais testes rodar após uma mudança? | P (encontra referências; não decide a suíte) | P | N | P |
| Quais arquivos mudam juntos? | P (via histórico Git, fora das ferramentas) | P | N | P |
| Existem duas implementações com a mesma finalidade? | P (agente compara) | P | P | P |
| Qual o impacto de uma refatoração? | S (rename/references) | S | P | P |

Nenhuma ferramenta decide sozinha a suíte de testes: isso continua dependendo do mapa de CI do projeto (`docs/governanca/CI-E-PRS.md`) e dos testes existentes.

## 9. Engenharia de contexto

### 9.1 Técnicas documentadas

Fonte principal: Anthropic, “Effective context engineering for AI agents” (29/09/2025) e a especificação de Agent Skills (`agentskills.io`), mais as regras de IDE consultadas (seção 6). O princípio comum é tratar contexto como recurso finito (“menor conjunto de tokens de alto sinal”), não como espaço a preencher.

| Técnica | O que é | Evidência | Aplicável sem infraestrutura nova? |
| --- | --- | --- | --- |
| Compaction | Resumir o histórico ao se aproximar do limite e reiniciar com o resumo | Anthropic (29/09/2025) | Sim, nas capacidades nativas das IDEs (compactação de sessão) |
| Structured note-taking | Gravar notas persistentes fora da janela e relê-las depois | Anthropic | Sim: documentos versionados e `*.md` de sessão |
| Subagentes | Contexto isolado por tarefa; só o resumo volta | Anthropic; regras EGM | Sim, nas IDEs com subagentes nativos |
| Just-in-time retrieval | Manter identificadores leves e carregar dados sob demanda | Anthropic | Sim: glob/grep/leitura de arquivos |
| Progressive disclosure | Descobrir → ativar → executar skills | agentskills.io | Sim: já é o desenho do `SKILL.md` |
| AGENTS.md aninhado | Instruções mais próximas do código prevalecem | agents.md | Sim: já usado |
| Path-scoped rules | Regras só para certos caminhos | Claude Code memory | Sim: `.claude/rules/` onde houver Claude Code |
| Instruções configuradas | Arquivos adicionais/globs | OpenCode rules | Sim |
| Repo map | Mapa de símbolos com orçamento de tokens | Aider repomap | Sim como técnica; ferramenta exige instalação |
| Prompt caching | Reaproveitar prefixo estável entre chamadas | docs das plataformas | Depende do provedor; não é infraestrutura do projeto |
| Context routing | Escolher qual contexto carregar por tipo de tarefa | prática geral | Sim, por convenção documental |
| Recuperação após interrupção | Estado operacional local + handoff versionado | `GESTAO-DE-MISSOES.md`; Anthropic | Sim: já feito |

### 9.2 Como reduzir o que é carregado automaticamente

- **Manter a carga inicial mínima:** `AGENTS.md` enxuto (hoje 26.035 B) + hub + estado + handoff + missões; o mapa e os relatórios entram só quando a tarefa exige (P06 da AUD-02.3 mediu `CORE_MIN` 41.136 B contra `CORE20` 418.832 B).
- **Documentação por assunto:** o hub `docs/README.md` já aponta a fonte canônica por assunto; manter uma linha por assunto e não repetir conteúdo nos índices.
- **Obrigatório × opcional:** regras de operação em `AGENTS.md`; contexto histórico somente sob demanda; relatórios datados nunca como estado vigente.
- **Preservar decisões arquiteturais:** decisões vigentes em `docs/decisoes/` e no topo de `ESTADO-ATUAL.md`; adendos datados no histórico.
- **Evitar sobreposição de instruções:** o validador não detecta contradição semântica; a revisão humana (como a AUD-02.3R fez) e a regra “AGENTS.md prevalece” reduzem o risco.
- **Reduzir repetição de relatórios:** índices resumem e apontam; não copiar relatório para índice.
- **Limitar histórico obsoleto:** `*-HISTORICO.md` fora da zona viva.
- **Instruções por diretório:** `AGENTS.md` aninhado (OpenCode e outros carregam o mais próximo por último).
- **Controlar worktrees:** cada worktree é um checkout independente; instruções e evidências devem existir no trabalho versionado, não só em `.workspace/` de uma estação.

### 9.3 Comparação com o mecanismo documental existente

O mecanismo atual (docs + mapa + validador + protocolo) já implementa as técnicas de maior impacto e custo zero: progressive disclosure, just-in-time retrieval, notas estruturadas, instruções hierárquicas e recuperação após interrupção. O que falta é **busca** sobre esse acervo (FTS5/grep já disponível) e **indexação de código** (Serena). Nenhuma técnica pesquisada demonstrou vantagem concreta que justifique substituir o mecanismo existente; a recomendação é complementá-lo, não trocá-lo.

## 10. MCPs

### 10.1 Protocolo e ferramentas verificadas

| Item | Identidade/estado | Licença | Papel |
| --- | --- | --- | --- |
| MCP spec | `modelcontextprotocol/modelcontextprotocol`; docs 2026-07-28 | aberta | Protocolo cliente↔servidor |
| GitHub MCP Server | `github/github-mcp-server` v2.4.2 (22/12/2026) | MIT | Repos, issues, PRs, CI, leitura e escrita |
| MCP Inspector | `modelcontextprotocol/inspector` | licença própria (transição MIT→Apache-2.0) | Depurar servidores MCP (web/CLI/TUI) |
| MCP Registry | `modelcontextprotocol/registry`; `registry.modelcontextprotocol.io` | aberta | Catálogo público de servidores |
| Context7 | `upstash/context7`; MCP 4.9.19 | MIT | Documentação atualizada de bibliotecas |
| Filesystem/git servers | `modelcontextprotocol/servers` | open source | Acesso a arquivos e Git |
| Memory server | `modelcontextprotocol/servers/src/memory` | open source | Grafo de memória simples |
| Gateways/agregadores | Docker MCP Gateway, Bifrost, IBM ContextForge, MintMCP (comercial) | variadas | Proxy/gestão de vários MCPs |

### 10.2 Avaliação para este projeto

| Critério | Studio MCP (existente) | GitHub MCP | Context7 | MCP memory | Gateway |
| --- | --- | --- | --- | --- | --- |
| Registro por projeto | Exemplo no README (config do cliente) | Config por cliente | Config por cliente | Config por cliente | Config do gateway |
| Inicialização sob demanda | S (stdio) | S/D (localhost ou remoto) | S | S | S |
| Controle de permissões | Limitado ao loopback e ao Studio | Toolsets e `--read-only` | Somente leitura de docs | Nenhuma | Depende |
| Leitura × escrita | Leitura + proposta (não aplica) | Separadas por toolset | Leitura | Leitura/escrita | Depende |
| Escopo de diretório | Nenhum (HTTP ao Studio) | Nenhum (API) | Nenhum | Configurável | Depende |
| Ferramentas selecionáveis | Duas | Toolsets | Duas | Nove | Sim |
| Autenticação | Nenhuma | OAuth/PAT | Opcional (API key) | Nenhuma | Depende |
| Registros de execução | stderr | API/auditoria GitHub | Nenhum | Nenhum | Depende |
| Consumo de contexto | Baixo (2 ferramentas) | Médio (muitas ferramentas; toolsets reduzem) | Baixo | Baixo | Alto se agregar demais |
| Offline | S (com Studio local) | N | N | S | Depende |
| Windows | S | S | S | S | Depende |
| Compatível entre IDEs | S (MCP padrão) | S | S | S | S |
| Dependência externa | Studio local | GitHub | Context7 (serviço) | Nenhuma | Gateway |
| Facilidade de remoção | S | S | S | S | Média |

### 10.3 O projeto precisa de gateway?

**Não hoje.** Um gateway adiciona um processo, configuração própria e um ponto único de falha para gerenciar poucos servidores. O projeto tem um MCP próprio e, no máximo, precisaria de GitHub e Context7. Configuração simples por projeto (quando autorizada) é suficiente. Gateway passa a fazer sentido em escala de vários servidores/credenciais por equipe (Cenário F), não neste porte.

## 11. Skills

### 11.1 Padrões verificados

- **Agent Skills (`agentskills.io`):** formato aberto de pasta com `SKILL.md` (nome + descrição no mínimo), carregamento em 3 estágios (descoberta → ativação → execução), originado na Anthropic e aberto ao ecossistema. Esse é exatamente o formato usado em `.agents/skills/`.
- **AGENTS.md (`agents.md`):** formato aberto para instruções de agentes, adotado por Codex, Antigravity, OpenCode, Claude Code, VS Code/Copilot, Cursor, Gemini CLI, Aider e outros; agora sob a Agentic AI Foundation (Linux Foundation).
- **vercel-labs/skills v1.12.2:** CLI de instalação/atualização com `skills-lock.json` v2 (verificação de integridade com o algoritmo documentado no README), suporte declarado a dezenas de harnesses.
- **EGM upstream v0.2.0 (04/12/2026):** protocolo de revisão independente (Elephant/Goldfish), Apache-2.0; o projeto mantém o bundle 0.1.1.
- **Superpowers (`obra/superpowers`, MIT):** biblioteca de skills/metodologia para coding agents, ativa; é referência de padrão, não dependência.
- **Sistemas de plugin nativos:** Claude Code (plugins, skills, subagents), Codex (skills), Antigravity (skills, custom agents), OpenCode (catálogo de skills).

### 11.2 Avaliação do uso no projeto

- **Compatibilidade do formato:** alta; `SKILL.md` é o padrão comum a todas as IDEs usadas.
- **Descoberta automática:** depende do harness; no OpenCode o catálogo da sessão é montado a partir dos diretórios de skills; no Antigravity/Codex depende da configuração do plugin/harness.
- **Carregamento progressivo:** garantido pelo desenho do formato (só nome+descrição no catálogo).
- **Versionamento/procedência/integridade:** o lock cobre 9 de 31; integridade dessas 9 confirmada (AUD-02.3R); as 22 restantes não têm pin.
- **Permissões:** skills são instruções; scripts embutidos herdam as permissões do processo do agente.
- **Dependências:** algumas skills trazem scripts (Node/Python) e podem puxar pacotes próprios.
- **Atualização:** própria por skill; o lock só via CLI `skills`.
- **Isolamento de subagentes:** depende do harness (EGM exige contexto limpo).
- **Revisão independente:** EGM fornece o protocolo; a conversa principal nunca deve simular Goldfish.
- **Custo adicional de contexto/execução:** alto se muitas skills forem carregadas; baixo no carregamento progressivo.

### 11.3 Classificação das 22 skills fora do lock

| Grupo | Quantidade | Exemplos | Procedência | Tratamento recomendado |
| --- | ---: | --- | --- | --- |
| Próprias do projeto | 6 | `brand-visual-compliance`, `campaign-factory`, `creative-director`, `motion-quality-reviewer`, `registry-scout`, `storyboard-motion-director` | primeira parte, versionadas neste repo | Não precisam de lock externo; versionar com o projeto e manter os espelhos documentais |
| Família HyperFrames não pinada | 5 | `hyperframes-core`, `hyperframes-animation`, `hyperframes-keyframes`, `hyperframes-creative`, `hyperframes-studio` | terceiros, mesma origem `heygen-com/hyperframes` | Pin futuro pelo mesmo CLI/commit quando o titular autorizar atualização |
| Terceiros diversos | 11 | `hyperframes-audio`, `microsoft-foundry`, `motion-graphics`, `music-to-video`, `pr-to-video`, `product-launch-video`, `talking-head-recut`, `video-use`, `embedded-captions`, `faceless-explainer`, `general-video` | terceiros, origens variadas (algumas com LICENSE/NOTICE próprios) | Classificar por origem/licença e decidir pin individual; não é urgente |
| **Total** | **22** | | | |

### 11.4 Reduzir ferramentas instaladas usando capacidades nativas

Sim, em parte: as IDEs já oferecem leitura de arquivos, glob/grep, subagentes, web search (quando configurado), MCP e skills nativas. Uma skill só deve existir se acrescentar procedimento (workflow) que o modelo não executa bem sem ela. Recomenda-se revisar as 31 skills pelo critério “o que esta skill me dá além do nativo?” antes de instalar novas; nenhuma foi removida nesta missão.

## 12. Orquestração de agentes

### 12.1 Candidatos e estado

| Framework | Licença | Estado em 23/12/2026 | Modelo |
| --- | --- | --- | --- |
| LangGraph | MIT | ativo (push 22/12/2026) | grafo de estado durável |
| CrewAI | MIT | ativo (23/12/2026) | papéis/tarefas em equipe |
| OpenAI Agents SDK | MIT | ativo (23/12/2026) | agentes/handoffs/guards |
| Agno | Apache-2.0 | ativo (23/12/2026) | agentes com equipe |
| PydanticAI | MIT | ativo (23/12/2026) | agente tipado |
| AutoGen | CC-BY-4.0 no metadado da API; **repositório arquivado** | arquivado | multiagente |

AutoGen arquivado é fato do repositório; o sucessor oficial não foi afirmado nesta pesquisa (`NAO_VERIFICADO`), portanto não se recomenda seguir uma indicação não verificada.

### 12.2 Classificação das categorias (não misturar)

- **A. Agentes que desenvolvem o sistema:** as IDEs/CLIs usadas (Codex, Antigravity, OpenCode, Claude Code). Orquestração nativa + documentação bastam.
- **B. Agentes do produto de marketing:** o produto pode ter automação própria (por exemplo, o bot Marca Salão/Postiz) com regras de marca e guards; não é a mesma coisa que agentes de desenvolvimento.
- **C. Agentes para conteúdo audiovisual:** as skills de vídeo/HyperFrames e o pipeline de render; agentes de desenvolvimento não devem ser misturados a eles.
- **D. Agentes para pesquisar referências:** pesquisa pública (como esta missão) sob demanda.
- **E. Agentes para revisar código:** subagentes de revisão (EGM/Superpowers) e revisão humana.

### 12.3 O projeto precisa de framework?

**Não agora.** Critérios: os frameworks resolvem estado durável, paralelismo, retries e orquestração de muitos agentes em produção. O projeto tem um workflow documental e subagentes nativos por IDE; adotar LangGraph/CrewAI/etc. adicionaria dependência Python, modelo mental novo e manutenção, sem problema comprovado que o Git + docs não resolvam. Reavaliar apenas se houver um fluxo automatizado recorrente (por exemplo, geração em lote de conteúdo com aprovação humana) que justifique estado durável.

## 13. Compatibilidade entre IDEs

### 13.1 Matriz comparativa

Legenda: **S** documentado como suportado; **P** parcial/condicional; **N** não documentado; **NV** não verificado nesta pesquisa; **E** confirmado nesta estação (configuração/inventário das auditorias). Fontes: seção 6.

| Capacidade | Codex | Antigravity | OpenCode | Claude Code | VS Code/Copilot | Qoder |
| --- | --- | --- | --- | --- | --- | --- |
| `AGENTS.md` | S | S (workspace rules) | S (aninhado) | S (plugin embutido; padrão alterna com `CLAUDE.md`) | S (padrão aberto) | NV |
| `CLAUDE.md` | N | N (usa `GEMINI.md`) | P (fallback) | S | N | NV |
| Regras de projeto | S | S (`AGENTS.md`, `GEMINI.md`, `.agents/rules/*.md`) | S (`instructions` array) | S (`.claude/rules/`) | S (instructions files) | NV |
| Skills | S | S | S | S | P | NV |
| Plugins | S (E: 12 plugins) | S (E: 5 plugins) | S (plugin system) | S | S (extensions) | NV |
| MCP | S | S (E: 2 MCPs de plugin) | S | S | S | NV |
| Memória | P (AGENTS.md) | P (regras) | P (AGENTS.md) | S (auto memory) | P | NV |
| Subagentes | S | S (custom agents) | S (subagent tool) | S | S (agent mode) | NV |
| Contexto independente | S (subagent) | S | S | S | P | NV |
| Worktrees | S (Git) | S (Git) | S (Git) | S (suporte próprio) | S (Git) | NV |
| Permissões | S (sandbox/approval) | S | S | S | S | NV |
| Integração GitHub | S (MCP) | S (MCP) | S (MCP) | S (gh/MCP) | S (nativo) | NV |
| Criação de PR | S (com auth) | P (com auth) | P (com auth) | S (com `gh`) | S | NV |
| Execução autônoma | S | S | S | S | P | NV |
| Recuperação de sessão | S | S | S | S | P | NV |
| Windows | S | S | S | S | S | NV |
| Configuração por workspace | S | S | S | S | S | NV |

**Confirmado na estação (E):** Codex, Antigravity, OpenCode e apps instalados; ausência de VS Code, Cursor e Claude Code (AUD-02.3). Qoder está instalado como app, mas a CLI não está no PATH e não houve acesso à sua documentação nesta pesquisa (`NV`).

### 13.2 Menor conjunto comum de padrões

1. **`AGENTS.md` na raiz** como contrato único (lido por todas as IDEs relevantes, exceto onde `CLAUDE.md` tem precedência no Claude Code).
2. **`CLAUDE.md` curto como ponte** para `AGENTS.md` (não duplicar regra).
3. **Documentos de contexto em Markdown** referenciados pelo `AGENTS.md`, carregados sob demanda.
4. **`SKILL.md`** para procedimentos, em diretório padrão de skills.
5. **MCP padrão** (JSON-RPC/stdio ou HTTP) para ferramentas, sem depender de formato proprietário.
6. **Git como transporte** entre IDEs/estações (worktrees e branches), com `docs/` versionado.

Esse conjunto já é o que o projeto pratica na maior parte; a lacuna é a ausência de `AGENTS.md` nas IDEs que não o leem automaticamente (depende da implementação de cada harness) e de configuração MCP por estação.

## 14. Documentação e Obsidian

### 14.1 Soluções avaliadas

| Solução | Identidade | Licença | Natureza | Adequação |
| --- | --- | --- | --- | --- |
| Markdown em Git (atual) | este repositório | própria | fonte de verdade | base |
| Obsidian | `obsidian.md` | app proprietário, uso pessoal gratuito | editor local de vault Markdown, grafo, backlinks, milhares de plugins | boa interface de leitura, mas não deve ser fonte paralela |
| MkDocs + Material | `squidfunk/mkdocs-material` | MIT | gerador estático de site docs | adequado se publicar site interno; não necessário para consulta |
| Docusaurus | `meta/docusaurus` | MIT | site docs React | complexidade alta para este acervo |
| VitePress | `vuejs/vitepress` | MIT | site rápido em Markdown | adequado, mas ainda exige build/servidor |
| ADRs | convenção | — | registro de decisão | já praticado em `docs/decisoes/` |
| Backlinks/grafo | Obsidian | app | navegação por ligações | útil como interface |
| Busca local | ripgrep/SQLite FTS5 | MIT/domínio público | busca textual | melhor custo-benefício |

### 14.2 Recomendação

- **Manter Git + Markdown como fonte oficial.**
- **Obsidian como interface complementar de leitura**, apontando para o próprio checkout (vault = repositório), sem sincronizar cofres externos e sem copiar documentos para dentro dele. Ele lê os mesmos arquivos; não cria segunda versão.
- **Não criar site publicado agora:** os geradores (Material, Docusaurus, VitePress) são úteis apenas se houver leitor externo; exigem build e servidor, contrariando a preferência por baixo custo.
- **Busca local** (FTS5/ripgrep) atende à consulta sem depender da IDE.
- **Evitar duas versões concorrentes da mesma regra:** índices resumem e apontam; nunca duplicam o texto da regra.

## 15. Armazenamento e busca local

### 15.1 Distinção de camadas (não comparar categorias diferentes)

| Camada | Função | Exemplos | Evidência |
| --- | --- | --- | --- |
| Memória de agentes | Lembrar entre sessões | AI Memory, Basic Memory, claude-mem | seção 7 |
| Banco vetorial | Guardar embeddings e busca por similaridade | sqlite-vec, pgvector, Qdrant, Chroma, LanceDB | abaixo |
| Pesquisa textual | BM25/termos | SQLite FTS5, ripgrep | abaixo |
| Indexação sintática | Símbolos/estrutura | tree-sitter, LSP, ctags | seção 8 |
| Grafo de dependências | Relações entre módulos | codebase-memory-mcp, GitNexus | seção 8 |
| Documentação | Conhecimento curado | `docs/` | seção 14 |
| RAG | Pipeline de recuperação + geração | combinação das camadas | conceito |

### 15.2 Opções

| Opção | Licença | Atividade (23/12/2026) | Prós | Contras | Adequação a este repo |
| --- | --- | --- | --- | --- | --- |
| SQLite FTS5 | domínio público (SQLite) | estável, doc em 28/11/2026 | embutido, zero servidor, BM25 (`ORDER BY rank`) | sem semântica | **Alta** |
| ripgrep | MIT | estável | instantâneo em texto | sem ranking semântico | **Alta** |
| sqlite-vec | Apache-2.0 | último push 18/05/2026 | vetor dentro do SQLite | manutenção menos ativa | Média |
| pgvector/PostgreSQL | PostgreSQL/aberta | ativo | robusto em escala | servidor de banco | Baixa |
| Qdrant | Apache-2.0 | ativo | vetorial maduro | serviço separado | Baixa |
| Chroma | Apache-2.0 | ativo | fácil para RAG | dependência extra | Baixa |
| LanceDB | Apache-2.0 | ativo | embutido em arquivo | ecossistema menor | Média |
| Bancos de grafos (Neo4j etc.) | variadas | ativos | relações ricas | operação pesada | Baixa |
| Índice invertido próprio | — | — | controle | reinventar FTS5 | Desnecessária |
| BM25 | conceito | — | ranking clássico | só textual | Adequado via FTS5 |
| Busca híbrida | conceito | — | combina texto + vetor | exige embeddings | Apenas se houver necessidade semântica comprovada |

### 15.3 Conclusão

Para o tamanho atual (373 documentos, repositório de 2.936 arquivos), **SQLite FTS5 + ripgrep é a solução mais simples e suficiente**. Banco vetorial e busca híbrida só se um problema real de recall semântico for demonstrado; nenhum banco foi instalado, nenhum embedding gerado e nenhum benchmark executado.

## 16. Modelos locais

| Solução | Identidade | Licença | Papel | Windows | Privacidade | Observações |
| --- | --- | --- | --- | --- | --- | --- |
| Ollama | `ollama/ollama` | MIT | runtime de modelos locais | S | local | catálogo inclui embeddings (`nomic-embed-text`, `bge-m3`, etc.) |
| LM Studio | app proprietário (gratuito) | proprietário | runtime GUI | S | local | interface amigável; não aberto |
| llama.cpp | `ggml-org/llama.cpp` | MIT | motor CPU/GPU | S | local | base técnica para GGUF |
| Modelos de embeddings locais | famílias multilíngues (ex.: multilingual-e5, bge-m3, nomic-embed) | variadas | busca semântica | S | local | qualidade em PT-BR varia por modelo; **não medida** aqui |
| Modelos pequenos de classificação | ex.: GLiNER (extração de entidades) | variadas | classificar documentos | S | local | AI Memory e Cognee usam modelos pequenos |

**Avaliação:** memória necessária, espaço em disco, qualidade e custo dependem do hardware e do modelo; o hardware desta estação não foi inventariado para inferência nesta missão (`NAO_VERIFICADO`). Não se afirma que qualquer modelo funcionará adequadamente aqui. Para o objetivo atual, **embeddings não são necessários**: busca textual cobre o acervo. Ollama/llama.cpp são `PROMISSORA`/`MANTER_COMO_REFERENCIA`, não piloto imediato. Nenhum modelo foi baixado e nenhum runtime foi instalado.

## 17. Privacidade e procedência

| Solução finalista | Origem/mantenedor | Licença | Atualização | Integridade | Dependências | Comunicação externa | Telemetria | Permissões | Dados | Exportação/exclusão | Backup | Isolamento | Reversibilidade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Serena | OraiOS (empresa) | GPL-3.0+ app, MIT SolidLSP | releases periódicas | Pacote Python via uv/PyPI | Python, LSPs | Nenhuma por padrão | NV | Processo do usuário | Projeto local | Arquivos | Git | Por projeto | Alta (desinstalar) |
| AI Memory | akitaonrails (mantenedor) | MIT | v3.8.0 recente | checksums de release documentados | binário Rust | Nenhuma por padrão (servidor local) | NV | Processo do usuário | `data_dir` | Git/Markdown | Dir + Git | Por workspace/projeto | Alta |
| Basic Memory | Basic Machines | AGPL-3.0 | v1.1.0 | PyPI/uv | Python | Nuvem opcional | Mínima (desativável) | Processo do usuário | Markdown + SQLite | Sim | Arquivos | Por projeto | Alta |
| claude-mem | thedotmack | Apache-2.0 | v17.19.0 | npm | Node/Bun | Cloud sync opcional | Analytics ligado por padrão | Hooks do harness | `~/.claude-mem` | Exportação Markdown parcial | Limitado | Por projeto | Média |
| GitHub MCP | GitHub | MIT | v2.4.2 | Go module/releases | Docker ou remoto | API GitHub | Da plataforma | Token OAuth/PAT | Repositório | Via GitHub | GitHub | Por token/conta | Alta |
| Context7 | Upstash | MIT | 4.9.19 | npm | Nenhuma | Serviço Context7 | NV | API key opcional | Consultas | NV | NV | Por chave | Alta |
| SQLite FTS5 | SQLite | domínio público | estável | embutido | Nenhuma | Nenhuma | Nenhuma | Processo | Arquivo local | Arquivo | Arquivo | Por arquivo | Alta |

**Princípios:** código aberto não equivale a seguro (auditar permissões e dependências); telemetria deve ser desligada ou aceita explicitamente antes de qualquer adoção; nada deve gravar fora de `<RAIZ>/.workspace/` sem decisão; toda adoção deve ser reversível por desinstalação e preservação dos dados originais.

## 18. Comparação ponderada

**Pesos da missão:** adequação ao projeto 20%; continuidade entre IDEs 15%; privacidade e isolamento 15%; operação local 10%; custo de contexto 10%; manutenção 10%; maturidade 10%; facilidade de integração 5%; reversibilidade 5%.

**Método:** notas 0–5 atribuídas qualitativamente com base na seção 7 a 17; `NAO_VERIFICADO` não recebe nota positiva (foi tratado como 0 no cálculo apenas para não inflar, e a ausência está declarada). O escore é indicativo, **não medido**. Vetor = (adequação, continuidade, privacidade, local, contexto, manutenção, maturidade, integração, reversibilidade).

| Solução | Categoria | Vetor | Escore ponderado | Cobertura de evidência | Classificação |
| --- | --- | --- | ---: | --- | --- |
| AI Memory | Memória | 5/5/4/5/4/4/3/5/5 | 4,45 | Média (docs oficiais; runtime não testado) | `RECOMENDADA_PARA_PILOTO` |
| Basic Memory | Memória | 4/4/5/5/4/4/4/4/5 | 4,30 | Média | `RECOMENDADA_PARA_ESTUDO` |
| MCP memory server | Memória | 3/4/5/5/5/4/3/4/5 | 4,10 | Alta (código simples) | `PROMISSORA` |
| claude-mem | Memória | 4/5/3/4/3/4/4/5/4 | 3,95 | Média | `PROMISSORA` (telemetria/captura a rever) |
| Mem0 | Memória | 4/4/3/3/3/3/4/4/3 | 3,50 | Média | `MANTER_COMO_REFERENCIA` |
| Graphiti/Zep | Memória | 3/3/4/3/2/3/4/3/3 | 3,15 | Média | `COMPLEXIDADE_EXCESSIVA` hoje |
| Cognee | Memória | 3/3/3/4/2/3/4/3/3 | 3,10 | Média | `COMPLEXIDADE_EXCESSIVA` hoje |
| Letta | Memória | 3/3/3/4/2/3/4/3/2 | 3,05 | Média | `INCOMPATIVEL` com a premissa “não substituir harness” |
| Serena | Indexação | 5/4/5/5/4/4/4/5/5 | 4,55 | Alta (docs oficiais; licença lida) | `RECOMENDADA_PARA_PILOTO` |
| Aider repo map | Indexação | 3/3/5/5/4/3/4/3/5 | 3,80 | Média | `MANTER_COMO_REFERENCIA` |
| codebase-memory-mcp | Indexação | 4/4/4/4/4/3/3/4/4 | 3,80 | Baixa (detalhes não lidos a fundo) | `RECOMENDADA_PARA_ESTUDO` |
| GitNexus | Indexação | 4/3/4/4/3/3/3/3/3 | 3,45 | Baixa (licença não confirmada) | `EVIDENCIA_INSUFICIENTE` |
| CodeGraph (lzehrung) | Indexação | 3/2/4/5/3/2/2/3/4 | 3,05 | Baixa | `PROMISSORA` de nicho |
| MCP Inspector | MCP | 4/4/5/5/4/4/4/5/5 | 4,35 | Alta | `RECOMENDADA_PARA_ESTUDO` |
| Studio MCP | MCP | 4/4/4/5/5/4/4/4/5 | 4,25 | Alta (código próprio) | `MANTER` (já existe) |
| GitHub MCP | MCP | 5/4/4/3/3/4/5/5/5 | 4,20 | Alta | `RECOMENDADA_PARA_PILOTO` (se autenticação for decidida) |
| Context7 | MCP | 4/4/4/3/4/4/5/4/5 | 4,05 | Média | `PROMISSORA` |
| MCP Registry | MCP | 3/3/4/5/3/4/4/4/5 | 3,70 | Média | `MANTER_COMO_REFERENCIA` |
| Gateway MCP | MCP | 3/3/3/3/2/3/4/3/3 | 2,90 | Média | `REDUNDANTE` neste porte |
| SQLite FTS5 | Busca | 5/5/5/5/5/5/5/5/5 | 5,00 | Alta (doc oficial) | `RECOMENDADA_PARA_PILOTO` |
| Obsidian | Documentação | 4/4/4/5/3/4/5/4/5 | 4,15 | Média | `RECOMENDADA_PARA_ESTUDO` |
| vercel-labs/skills | Skills | 4/4/4/4/3/4/5/4/4 | 4,00 | Alta | `MANTER` (já usado) |
| MkDocs Material | Documentação | 3/3/5/4/3/4/5/4/5 | 3,85 | Média | `PROMISSORA` |
| EGM | Skills | 3/3/5/5/3/3/4/3/5 | 3,70 | Alta | `MANTER_COMO_REFERENCIA` |
| Superpowers | Skills | 3/3/4/5/2/3/4/3/5 | 3,45 | Média | `MANTER_COMO_REFERENCIA` |

**Advertência:** a nota 5,00 do FTS5 não significa que ele substitua sistemas de memória; é uma primitiva de busca que atende perfeitamente à sua categoria. Comparações entre categorias diferentes são inválidas.

**Lista ampla pesquisada:** 62 entradas catalogadas nas seções 7–17 (incluindo padrões e categorias, com sobreposições), das quais 25 receberam escore. As demais foram citadas como categoria, referência ou descartadas sem escore por falta de evidência suficiente.

## 19. Cenários arquiteturais

Identificadores desta missão: **CEN-A-24A** a **CEN-F-24A** (não confundir com A–E da AUD-02.2 nem C01–C10 da AUD-02.3).

| Aspecto | CEN-A-24A Documental | CEN-B-24A Documental + indexação | CEN-C-24A Memória local | CEN-D-24A MCP controlado | CEN-E-24A Agentes especializados | CEN-F-24A Infra centralizada |
| --- | --- | --- | --- | --- | --- | --- |
| Benefícios | custo zero, portátil, já funciona | localiza código e docs sem carregar tudo | continua entre sessões automaticamente | ferramentas sob demanda | tarefas paralelas e revisão independente | várias estações compartilham estado |
| Requisitos | nenhum | Serena + FTS5/ripgrep | + AI Memory/Basic Memory local | + MCPs selecionados e autenticação | + subagentes nativos | servidor, autenticação, backup, admin |
| Limitações | recuperação manual | indexação por língua consome RAM; sem semântica | memória pode envelhecer; exige curadoria | contexto de ferramentas cresce | isolamento depende do harness | complexidade e custo altos |
| Custos | zero | baixo (software livre; tempo) | baixo a médio | baixo a médio | baixo (incluso nas IDEs) | médio a alto |
| Riscos | contexto caro, repetição | LSP instável em alguma língua | memória antiga prevalecer | permissões amplas | subagente sem contexto limpo | ponto único de falha, privacidade |
| Complexidade | muito baixa | baixa | média | média | baixa/média | alta |
| Dependências | Git, IDEs | + uv, LSPs | + binário, data_dir | + MCPs, tokens | IDEs atuais | + servidor/SO |
| Reversibilidade | total | alta | alta | alta | alta | baixa |
| Aplicabilidade | **agora** | **piloto** | após decisão do titular | depois de B/C | sob demanda | futura |

**Comparação com “manter o ambiente atual sem novas instalações”:** CEN-A-24A é exatamente isso e permanece viável; nenhuma descoberta o invalida. CEN-B-24A é o único acréscimo com benefício claro e baixo custo. CEN-C-24A depende de decisão e piloto. D–F são desproporcionais ao porte atual.

## 20. Ferramentas finalistas

| Categoria | Finalista | Classificação | Motivo |
| --- | --- | --- | --- |
| Memória | AI Memory | `RECOMENDADA_PARA_PILOTO` | Markdown em Git, SQLite/FTS5, LLM opcional, isolamento por projeto, MCP; Windows nativo experimental (usar WSL2 ou aceitar risco) |
| Memória | Basic Memory | `RECOMENDADA_PARA_ESTUDO` | Markdown + grafo + MCP, local-first; AGPL-3.0 e telemetria mínima a avaliar |
| Memória | MCP memory server | `PROMISSORA` | mínimo viável, sem dependências; sem semântica/atualização automática |
| Memória | claude-mem | `PROMISSORA` | multi-harness maduro; captura automática e analytics por padrão exigem configuração |
| Indexação | Serena | `RECOMENDADA_PARA_PILOTO` | LSP simbólico via MCP, 40+ línguas, local; GPL-3.0+ |
| Indexação | codebase-memory-mcp | `RECOMENDADA_PARA_ESTUDO` | grafo local MCP; detalhes a auditar |
| Indexação | Aider repo map | `MANTER_COMO_REFERENCIA` | técnica de repo map com orçamento de tokens |
| MCP | GitHub MCP Server | `RECOMENDADA_PARA_PILOTO` | oficial, toolsets, read-only, lockdown; exige autenticação |
| MCP | MCP Inspector | `RECOMENDADA_PARA_ESTUDO` | depuração de servidores MCP antes de registrar qualquer um |
| MCP | Context7 | `PROMISSORA` | documentação atualizada de bibliotecas; serviço externo |
| Skills | vercel-labs/skills + Agent Skills | `MANTER` | já em uso; integridade confirmada |
| Documentação | Obsidian | `RECOMENDADA_PARA_ESTUDO` | leitura/backlinks sobre o mesmo checkout, sem segunda fonte |
| Busca | SQLite FTS5 + ripgrep | `RECOMENDADA_PARA_PILOTO` | embutido, sem servidor, suficiente para o acervo |

## 21. Ferramentas descartadas e justificativas

| Solução | Classificação | Justificativa |
| --- | --- | --- |
| Letta | `INCOMPATIVEL` | Exige adotar o harness do Letta; o projeto usa IDEs variadas e não quer trocar de harness por memória |
| Graphiti/Zep | `COMPLEXIDADE_EXCESSIVA` | Requer banco de grafo e extração por LLM para o ganho temporal, que o projeto não demonstrou precisar |
| Cognee | `COMPLEXIDADE_EXCESSIVA` | Plataforma ampla com grafos e modelos; telemetria padrão; mais superfície que o problema atual |
| Mem0 (OSS) | `MANTER_COMO_REFERENCIA` | Extração por LLM e vetor; funções avançadas na plataforma comercial; OpenMemory local descontinuado do monorepo segundo fontes de 2026 |
| Gateway MCP | `REDUNDANTE` | Poucos servidores; configuração por projeto basta |
| LangGraph/CrewAI/AutoGen/Agno/PydanticAI | `REDUNDANTE` hoje | Não há fluxo de produção multiagente que exija estado durável; subagentes nativos bastam |
| AutoGen | `MANTER_COMO_REFERENCIA` | Repositório arquivado |
| Docusaurus | `COMPLEXIDADE_EXCESSIVA` | Site React pesado para acervo interno |
| Qdrant/Chroma/pgvector/Neo4j | `COMPLEXIDADE_EXCESSIVA` | Banco dedicado sem problema semântico comprovado |
| Sourcegraph | `INCOMPATIVEL` com a premissa de baixo custo | Produto comercial de escala corporativa; Zoekt é a alternativa livre se busca em escala for necessária |

## 22. Lacunas de evidência

| Lacuna | Por que não foi resolvida | Efeito |
| --- | --- | --- |
| Desempenho real de Serena nas línguas do projeto | Não se executa indexação nesta missão | `NAO_VERIFICADO` |
| Funcionamento do AI Memory no Windows nativo | Requer instalação; não autorizado | Recomendação condicionada a WSL2 ou piloto |
| Hardware da estação para modelos locais | Fora do escopo desta missão | Nenhuma afirmação de viabilidade |
| Qualidade de embeddings em PT-BR | Sem benchmark local; não baixar modelos | `NAO_VERIFICADO` |
| Detalhes internos de GitNexus/codebase-memory-mcp | Apenas metadados e páginas públicas | Classificação conservadora |
| Licença do GitNexus | API retorna NOASSERTION; não lida a fundo | `EVIDENCIA_INSUFICIENTE` |
| Custo de tokens real de cada ferramenta | Sem tokenizador/harness | Nenhum percentual de economia é afirmado |
| Qoder (capabilities) | Sem acesso à documentação oficial nesta pesquisa | Coluna NV na matriz |

## 23. Recomendações

1. **Manter CEN-A-24A (documental) como base** e não desmontar nada do que existe.
2. **Piloto CEN-B-24A:** Serena via MCP em um worktree isolado + SQLite FTS5/ripgrep sobre `docs/`, medindo tempo de retomada e tokens gastos em 3 tarefas reais, com dados em `.workspace/`.
3. **Decidir memória depois:** se o piloto B mostrar que a recuperação manual ainda dói, avaliar AI Memory local (CEN-C-24A) com `data_dir` em `<RAIZ>/.workspace/`, sem captura automática, embeddings desligados, backup e isolamento por projeto.
4. **Não adotar** gateway, banco vetorial, framework de orquestração ou harness novo sem problema comprovado.
5. **Documentação:** manter Markdown em Git; Obsidian apenas como leitor opcional; não publicar site.
6. **Skills:** revisar as 31 pelo critério “além do nativo”; classificar as 22 fora do lock conforme a tabela 11.3; não instalar novas sem necessidade.
7. **GitHub:** regularizar uma via autenticada por estação (decisão D23 da AUD-02.3R) para destravar PR Draft e consulta de CI.
8. **EGM:** manter sob demanda; não atualizar o plugin do Antigravity nem o bundle para v0.2.0 sem decisão.

## 24. Decisões pendentes do titular

| # | Decisão | Opções | Recomendação |
| --- | --- | --- | --- |
| D27 | Autorizar o piloto CEN-B-24A (Serena + FTS5) | sim/não | Sim, em worktree isolado e com métricas registradas |
| D28 | Adotar memória local | não agora / AI Memory / Basic Memory / outra | Não agora; reavaliar após o piloto B |
| D29 | Destino das 22 skills fora do lock | classificar / pinar / remover | Classificar (tabela 11.3) e decidir pin caso a caso |
| D30 | Autenticação GitHub | `gh` / conector MCP / interface web | Uma via por estação (D23 da AUD-02.3R) |
| D31 | Banco vetorial/embeddings | não / SQLite-vec / outro | Não; só com necessidade semântica demonstrada |
| D32 | Framework de orquestração | não / LangGraph / outro | Não agora |
| D33 | Interface de documentação | nenhuma / Obsidian / site | Obsidian opcional; sem site |
| D34 | Escopo da AUD-02.4B | ver seção 25 | Aprovar o piloto descrito |

## 25. Escopo proposto para AUD-02.4B

Missão de **piloto controlado e mensuração**, não de adoção:

1. Criar worktree isolada em `.workspace/worktrees/aud024b-pilot` a partir da branch documental.
2. Instalar Serena apenas nessa worktree (via `uv`, com autorização), configurá-la como MCP local em uma IDE por vez e indexar o repositório.
3. Criar índice SQLite FTS5 dos documentos versionados em `.workspace/logs/aud024b-pilot/` com script versionado no próprio repo.
4. Executar 3 tarefas reais pré-definidas (por exemplo: localizar a implementação do MCP do Studio; encontrar todos os documentos que citam `skills-lock`; avaliar impacto de renomear uma função no `platform/`), registrando tempo, número de arquivos lidos e tokens aproximados por ferramenta.
5. Comparar com a linha de base (busca textual/glob apenas) nas mesmas três tarefas.
6. Registrar resultados em relatório datado, com limitações e nenhuma conclusão além da medição.
7. Não instalar memória, gateway, banco vetorial ou framework nesta missão.
8. Ao final, remover a worktree e as ferramentas instaladas nela, salvo autorização para preservar.

**Critério de sucesso:** evidência medida de redução de contexto/tempo sem perda de precisão. **Critério de parada:** qualquer operação fora de `<RAIZ>`, qualquer falha de isolamento ou qualquer necessidade de credencial não autorizada.

A AUD-02.4B **não** foi iniciada nesta missão.

---

## Fontes

As 48 fontes com links diretos, versões/commits e data de consulta estão na seção 6. Fontes adicionais citadas no texto, também consultadas em 23/12/2026: `https://sqlite.org/fts5.html` (seção 15), `https://aider.chat/docs/repomap.html` (seção 8), `https://obsidian.md/` (seção 14), `https://antigravity.google/docs/rules/` e `https://opencode.ai/docs/rules/` (seção 13), `https://agents.md/` e `https://agentskills.io` (seções 9 e 11), `https://modelcontextprotocol.io/` (seção 10). Documentação externa não foi copiada integralmente; foram extraídos apenas os fatos usados.

**Limitações gerais:** pesquisa documental sem execução; notas qualitativas; versões conferidas na data e sujeitas a mudança; nenhuma homologação operacional declarada.

MS-RESEARCH-2005 — AUD-02.4A ENCERRADA
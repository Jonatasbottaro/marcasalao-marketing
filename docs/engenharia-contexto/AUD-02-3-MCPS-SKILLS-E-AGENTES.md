# MS-TOOLS-2003 — RESULTADO AUD-02.3

**Missão:** MS-TOOLS-2003 / AUD-02.3 — auditoria técnica e documental de MCPs, skills, agentes, plugins, integrações, custo de contexto e compatibilidade entre IDEs.

**Data da auditoria:** 23/12/2026.

**Base Git da auditoria:** `origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da PR #82), com o trabalho documental na branch `docs/aud-02-1-context-inventory`, worktree `.workspace/worktrees/aud021-context`.

**Natureza e limites:** auditoria documental e estática, somente leitura. Não foram instalados, atualizados, ativados, conectados ou executados MCPs, plugins, adaptadores, hooks ou servidores; não foram invocadas skills nem subagentes investigados; não houve render, chamada a provedor de IA, publicação, deploy ou acesso a outros repositórios; nenhuma configuração de IDE, agente ou plugin foi alterada; credenciais e bancos privados não foram lidos nem reproduzidos. As únicas execuções de código do projeto foram as validações documentais locais e as medições de inventário descritas na seção 22.

**Classes de evidência usadas neste relatório:**

- `ENCONTRADO_NO_CODIGO` — lido estaticamente em arquivo versionado do repositório, sem executá-lo.
- `ENCONTRADO_EM_DOCUMENTO` — afirmado em documento versionado, com data/referência identificadas.
- `CONFIGURADO_LOCALMENTE` — arquivo/configuração presente na estação, inspecionado de forma sanitizada, sem efeito operacional comprovado.
- `OPERACIONAL_COMPROVADO` — execução real registrada em auditoria anterior ou nesta sessão (por exemplo, validações documentais).
- `EXTERNO_NAO_ACESSADO` — serviço, máquina ou repositório externo descrito em documentação, não acessado nesta auditoria.
- `NAO_CONFIRMADO` — afirmação sem evidência acessível nesta estação.

**Cobertura e reconstrução:** os 23 itens do escopo são atendidos nas seções 1–23. A lista literal dos 23 itens, as definições originais do checklist de 35 itens, das respostas A–N, dos cenários C01–C10 e das simulações P01–P10 não estavam preservadas nos arquivos disponíveis nesta estação; foram **reconstruídas explicitamente** a partir do pedido atual, dos relatórios AUD-02.1/AUD-02.2 e do estado verificado no Git, da mesma forma que a AUD-02.2 declarou quanto aos cenários A–E. Essa limitação está registrada na seção 23 e em “Fontes e limitações”.

## 1. Identidade Git, base, preservação e limites da auditoria

- **`<RAIZ>` real nesta estação:** resolvida por `git rev-parse --show-toplevel` no checkout principal; o caminho literal fica apenas no handoff da resposta final, por portabilidade (regra de `AGENTS.md`: documento versionado não fixa caminho de máquina).
- **Worktree de trabalho:** `.workspace/worktrees/aud021-context`, reutilizada; branch `docs/aud-02-1-context-inventory`; HEAD inicial `b96d10421d2cf0929d3a1b5bd65ca8ee6d4e4feb`, sincronizada com `origin/docs/aud-02-1-context-inventory` e 4 commits à frente de `origin/main` (`9ac96a10`, `3fc74da6`, `013c0d1d`, `b96d1042`).
- **Checkout principal:** preservado em `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d341e0dafa9dfc53b024253245594cdee`, com 13 HTMLs modificados e `.abacusai/` não rastreado; branch não trocada, alterações não tocadas.
- **Worktrees:** 20 registros na estação antes e depois da missão; nenhuma worktree criada, movida ou removida nesta auditoria.
- **`origin/main`:** `4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da PR #82). PRs #82/#83 mescladas; PR #81 (Dependabot, vite 8.4.4) aberta; PR #1 aberta/Draft, preservada.
- **Estado inicial do GitHub para a branch documental:** sem PR aberta (consulta pública `GET /pulls?state=all` sem entrada para `docs/aud-02-1-context-inventory`); CI do SHA `b96d1042` verde apenas no evento `push` (run `51310215275`, workflow “Validar render local de prova”, jobs Ubuntu/Windows `success`); não há checks `pull_request` por ausência de PR.
- **Limites de acesso:** outros repositórios (Salao02, Multitrack Hub, Living Notebook etc.) não foram abertos; a avaliação de isolamento usa apenas configuração/documentação deste projeto. Serviços Postiz/Hermes/ComfyUI/Servidor02 não foram acessados. Nenhum segredo foi lido, impresso ou copiado.

## 2. MCPs versionados no repositório

### 2.1 Servidor MCP do Video Studio (`tools/studio_mcp_server.py`)

- **Classe:** `ENCONTRADO_NO_CODIGO` + `OPERACIONAL_COMPROVADO` (testes e prova de CI já versionados; não executados nesta missão).
- **Identidade:** servidor MCP **stdio local**, nome `video-studio-planejamento`, versão `1.0.0`, implementado em Python stdlib, sem SDK externo e sem segredos embutidos.
- **Métricas:** 17.441 bytes brutos / 17.043 caracteres / 399 linhas; testes `tools/tests/test_studio_mcp.py` (30.859 B, 616 linhas, 16 testes `test_01`–`test_16`); prova `tools/ci_studio_mcp_proof.py` (16.603 B, 337 linhas, `--port 8810`) ligada em `.github/workflows/local-render-validation.yml:753–755`.
- **Protocolo:** JSON-RPC 2.0 newline-delimited UTF-8; `PROTOCOL_VERSION = '2025-06-18'`; `SUPPORTED_PROTOCOL_VERSIONS = ('2025-06-18', '2024-11-05')`; rejeita lote JSON-RPC e não oferece `2025-03-26` (que exige recebimento de lotes).
- **Ferramentas:** `consultar_planejamento` (briefing, perfis permitidos, `contextFingerprint`) e `enviar_proposta` (registra `PlanningSuggestion v1` no histórico do Planejamento, etapa `creative`, com `expectedContextFingerprint`).
- **Rede:** HTTP loopback `127.0.0.1`, porta padrão 8765 (`STUDIO_MCP_PORT`), timeout 120 s; interage com o Studio local via `/api/works/planning/prompt` e `/api/works/planning/import`. Requer o Studio local em execução; sem Studio, a consulta falha de forma controlada.
- **Documentação e aceite:** `tools/produce/README.md:572–618`; aceite em `docs/historico/2026-11-15-entrada-mcp-planejamento-aceite.md` (16.540 B, 137 linhas; PR #16 integrada na base histórica; Codex CLI 0.169.0). O registro histórico cita `studio_mcp_server.py`; não existe `tools/studio_mcp.py`.
- **Rotinas relacionadas:** `tools/video_studio.py:4441–4444` expõe `/api/mcp/projects/create` e `/api/mcp/works/create` (alias exige tenant conhecido), testadas em `tools/tests/test_video_studio.py` (133.363 B, 2.569 linhas). Não confundir com o servidor MCP de planejamento.
- **Estado de integração:** o servidor está versionado e testado, mas **não há registro versionado** dele em `.codex/config.toml`, `.mcp.json`, `.cursor/mcp.json`, `.claude/settings.json`, `opencode.json` ou afins; sua ativação é manual, sob demanda, e depende do Studio local. `CONFIGURADO_LOCALMENTE` não se aplica: nenhum arquivo de configuração de estação versionado o registra.

### 2.2 Superfícies MCP citadas sem servidor próprio no repositório

- `WORKFLOW.md:95`, `.github/RELEASE_TEMPLATE.md:24` e `02-reels-shorts/README.md:30` citam “MCP Agent Access” como recurso externo/Postiz; **classe `EXTERNO_NAO_ACESSADO`/`NAO_CONFIRMADO`**: não há implementação MCP correspondente neste repositório nem comprovação de uso nesta estação.
- Não existe MCP de memória versionado; a frente de memória foi auditada na AUD-02.2 (`.ai-memory.toml` inerte, AI Memory não instalado).

## 3. Integrações MCP documentadas fora deste checkout (Postiz/Hermes/ComfyUI)

### 3.1 MCP Postiz no Hermes (Servidor02)

- **Classe:** `ENCONTRADO_EM_DOCUMENTO` + `EXTERNO_NAO_ACESSADO`. Nenhuma chamada foi feita; não há acesso ao Servidor02 nesta missão.
- **Fontes:** `docs/hermes/2026-10-19/POSTIZ-CONFIGURACAO.md` (8.173 B, 100 linhas), `docs/hermes/2026-10-19/GUIA-COMPLETO.md`, `marcas/marcasalao/comfyui/HERMES-POSTIZ.md` (9.045 B, 63 linhas) e prompts datados em `docs/hermes/`.
- **Configuração documentada:** perfis locais do Hermes no Servidor02; servidor HTTP em `http://127.0.0.1:4007/api/mcp` (loopback da origem, não funciona de outra máquina sem configuração própria); autenticação `Authorization: Bearer ${MCP_POSTIZ_API_KEY}` (variável em arquivos privados de cada perfil; nenhum valor pertence ao repositório); tempo de conexão 30 s, chamada de ferramenta 90 s; chave existente reutilizada com autorização do titular, sem rotação; gateway/dashboard locais reiniciados e confirmados ativos na data do registro.
- **Ferramentas:** 18 ferramentas documentadas (`integrationList`, `integrationSchema`, `integrationSchedulePost`, etc.). A API REST usa a chave diretamente no `Authorization`; o MCP usa Bearer; os formatos não devem ser misturados.
- **Risco documentado:** os 4 canais compartilham organização/chave sem barreira de permissões por canal — qualquer ferramenta MCP autorizada pela chave alcança os 4 canais. Registrar como risco operacional (`EXTERNO_NAO_ACESSADO`), sem alterar nada.
- **Fluxo de marca:** ComfyUI + Postiz por marca com proveniência obrigatória; `marcas/marcasalao/comfyui/marcasalao_media_guard.py` valida e registra mídia; `postiz-cli-wrapper.py` (805 B, 13 linhas) aplica bloqueio fail-closed em DRAFT com mídia não validada ou criação repetida canal/mídia. Regras vigentes em `AGENTS.md` (proveniência 23/10/2026).

### 3.2 Distinção obrigatória entre as três coisas chamadas “MCP”

| Superfície | Onde vive | Estado neste projeto |
| --- | --- | --- |
| `tools/studio_mcp_server.py` | Repositório (stdio local) | Versionado, testado, opcional, sob demanda, requer Studio local |
| MCP Postiz/Hermes | Servidor02 (perfis locais do Hermes, HTTP loopback 4007) | Documentado, externo, não acessado; chave em variável privada |
| “MCP Agent Access” | Externo/Postiz, citado em docs | Sem implementação no repositório; não confirmado |

Não confundir nenhuma das três com memória (AI Memory/`.ai-memory.toml`), nem com os conectores de runtime da IDE ativa (seção 4.3).

## 4. MCPs e configurações da estação (sanitizados)

### 4.1 Codex (`~/.codex/config.toml`)

- **Classe:** `CONFIGURADO_LOCALMENTE`. Arquivo de 3.222 B, 8 chaves de topo (`notify`, `model`, `model_reasoning_effort`, `marketplaces`, `plugins`, `mcp_servers`, `windows`, `projects`); inspeção sanitizada, sem copiar caminhos absolutos de usuário nem valores de ambiente neste documento.
- **Modelo/efeito:** modelo `gpt-6-luna`, `model_reasoning_effort = "medium"`, `windows.sandbox = "elevated"`.
- **Marketplaces/plugins:** `openai-bundled` e `openai-primary-runtime`; 12 plugins habilitados (browser, chrome, codex-app-tools, computer-use, unified-computer-use, visualize, plan, documents, pdf, spreadsheets, presentations, template-creator).
- **MCP interno:** único servidor `node_repl`, binário do app Codex em WindowsApps, com variáveis `BROWSER_USE_*`/`SKY_CUA_*`/`NODE_REPL_*`, timeout de inicialização 120 s e allowlist de código confiável; é infraestrutura do próprio app, não MCP de projeto.
- **Projetos confiados:** a chave `projects` confia apenas no caminho de `Salao02` (outro repositório, não aberto nesta auditoria); **o repositório Marca Salão Marketing não está na lista de projetos confiados do Codex**. Achado de configuração (`CTX-TOOLS-009`), sem alteração.
- **Binário `codex` ausente do PATH** nesta estação (app Windows instalado); skills de usuário do Codex na seção 6.

### 4.2 Antigravity / Gemini CLI (`~/.gemini/`)

- **Classe:** `CONFIGURADO_LOCALMENTE`. Inventário sanitizado de plugins, configs e estado de sync; nenhum conteúdo privado de sessão/histórico foi lido.
- **Plugins locais (5):** `chrome-devtools-plugin`, `egm`, `gemini-api`, `google-antigravity-sdk`, `google-developer-knowledge`.
- **`mcp_config.json` global:** 0 bytes/inválido (`JSONDecodeError` ao ler); achado `CTX-TOOLS-006` — arquivo vazio, não há servidor MCP global configurado por esse arquivo.
- **MCPs de plugin:** `gemini-api` → `gemini-api-docs` em `https://gemini-api-docs-mcp.dev` (2 ferramentas eager: `gemini_search_docs`, `gemini_get_doc`); `google-developer-knowledge` → `knowledge` em `https://developerknowledge.googleapis.com/mcp` (auth `google_credentials`, headers de cliente). São MCPs remotos de documentação/conhecimento da IDE, fora do Git.
- **Sync remoto de plugins:** `chrome-devtools-plugin` 1.14.0, `gemini-api` 2.13.0, `google-antigravity-sdk` 0.0.9 (sync de 21/12/2026); `unmatched`: `egm` e `google-developer-knowledge` (achado `CTX-TOOLS-005`/`CTX-TOOLS-006`: o plugin EGM instalado diverge do bundle versionado e não casa com o catálogo remoto).
- **Confiança/autenticação:** `trustedFolders.json` e `projects.json` incluem o repositório e o diretório `system32` do Windows; `antigravity-cli/settings.json` com `trustedWorkspaces` apenas `system32`; autenticação selecionada `gemini-api-key` (valor não lido/impresso). Achado `CTX-TOOLS-009` (confiança em `system32` e ausência do repositório no Codex são problemas de configuração distintos).
- **Binário:** `agy` 1.5.30 presente; app Antigravity/Antigravity IDE instalado.

### 4.3 OpenCode e demais IDEs da estação

- **OpenCode:** sem arquivos de configuração de usuário encontrados (`opencode_configs = []`); 9 skills globais (seção 6). O runtime desta sessão expõe conectores próprios (UI `rune` e modo de código), que **não são MCPs de projeto versionados** nem arquivos de configuração do repositório; nada foi ativado ou alterado.
- **Binários no PATH:** Python 3.15.3, Node v26.15.0/npm 11.21.3, Git 2.56.1, OpenCode v2.5.1, `agy` 1.5.30. **Ausentes:** `gh`, `codex`, `qoder`, `qodercli`, `ffmpeg`, `ffprobe`, `tiktoken`.
- **Apps instalados (verificação de presença):** GitHub Desktop, OpenCode Desktop, Antigravity/Antigravity IDE, Qoder, Codex (WindowsApps). Sem VS Code, Cursor ou Claude Code detectados.
- **Credenciais Git:** `git credential.helper` local/global nulos; apenas o gitconfig de sistema define `manager`; nenhuma autenticação de API foi validada nem extraída. Consequência para PR Draft: seção 22.

## 5. Inventário de skills do projeto (`.agents/skills/`)

- **Classe:** `ENCONTRADO_NO_CODIGO`. 31 diretórios de skill, todos com `SKILL.md`; 1.233 arquivos; 20.000.946 bytes em disco; os 31 `SKILL.md` somam 456.315 bytes / 447.967 caracteres; frontmatter LF total 13.040 B.
- **Métricas por skill:** `skill_bytes` = tamanho bruto no SO (CRLF nesta estação); `skill_chars` = caracteres lidos como texto (EOL normalizado a LF na contagem de chars/linhas); `linhas`; `arquivos` e `bytes` do diretório inteiro. Sem tokenizador local (`tiktoken` ausente), **não** há conversão para tokens reais; bytes/caracteres são proxy de custo, não medida de tokens.
- **Grupos (sobreposição intencional; uma skill pode pertencer a mais de um grupo):**
  - 6 próprias do projeto: 14.762 B / 14.028 chars / 19 arquivos / 121.587 B.
  - 9 do lock `heygen-com/hyperframes`: 54.737 B / 54.015 chars / 343 arquivos / 3.943.337 B.
  - 16 demais: 386.816 B / 379.924 chars / 871 arquivos / 15.936.022 B.
  - Família HyperFrames (8): 77.505 B / 76.469 chars / 330 arquivos / 4.106.081 B.
  - Skills de vídeo (15): 316.425 B / 310.794 chars / 727 arquivos / 14.685.403 B.
- **Tabela completa (bytes brutos / chars / linhas / arquivos do diretório / bytes do diretório / grupo):**

| Skill | `SKILL.md` B | chars | linhas | arq. | dir B | Grupo |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `brand-visual-compliance` | 2.454 | 2.351 | 50 | 4 | 46.951 | própria |
| `campaign-factory` | 2.758 | 2.614 | 57 | 3 | 21.458 | própria |
| `creative-director` | 2.121 | 2.016 | 37 | 3 | 6.329 | própria |
| `embedded-captions` | 34.925 | 34.232 | 283 | 143 | 3.521.705 | vídeo |
| `faceless-explainer` | 30.463 | 30.064 | 241 | 27 | 284.849 | vídeo |
| `figma` | 6.602 | 6.531 | 57 | 4 | 15.204 | lock, vídeo |
| `general-video` | 21.709 | 21.457 | 168 | 5 | 36.813 | vídeo |
| `hyperframes` | 7.801 | 7.721 | 79 | 87 | 1.248.304 | lock, HF |
| `hyperframes-animation` | 8.559 | 8.437 | 88 | 122 | 1.259.742 | HF |
| `hyperframes-audio` | 26.089 | 25.477 | 475 | 7 | 102.087 | outra |
| `hyperframes-cli` | 8.205 | 8.094 | 103 | 14 | 136.963 | lock, HF |
| `hyperframes-core` | 12.743 | 12.601 | 100 | 11 | 102.017 | HF |
| `hyperframes-creative` | 6.636 | 6.526 | 73 | 79 | 1.236.241 | HF |
| `hyperframes-keyframes` | 16.526 | 16.261 | 263 | 3 | 23.550 | HF |
| `hyperframes-registry` | 4.821 | 4.759 | 60 | 13 | 87.050 | lock, HF |
| `hyperframes-studio` | 12.214 | 12.070 | 140 | 1 | 12.214 | HF |
| `media-use` | 5.554 | 5.489 | 63 | 139 | 2.188.142 | lock, vídeo |
| `microsoft-foundry` | 21.534 | 21.199 | 242 | 150 | 985.788 | outra |
| `motion-graphics` | 16.187 | 15.910 | 174 | 23 | 117.744 | vídeo |
| `motion-quality-reviewer` | 2.258 | 2.129 | 49 | 3 | 17.216 | própria |
| `music-to-video` | 19.194 | 18.855 | 210 | 169 | 6.238.962 | vídeo |
| `pr-to-video` | 33.360 | 32.901 | 273 | 33 | 369.188 | vídeo |
| `product-launch-video` | 33.548 | 33.148 | 268 | 34 | 339.455 | vídeo |
| `registry-scout` | 2.438 | 2.319 | 51 | 3 | 12.219 | própria |
| `remotion-to-hyperframes` | 5.419 | 5.366 | 51 | 77 | 176.403 | lock, vídeo |
| `reverse-any-video` | 5.508 | 5.425 | 39 | 5 | 23.905 | lock, vídeo |
| `slideshow` | 5.321 | 5.254 | 64 | 2 | 50.615 | lock, vídeo |
| `storyboard-motion-director` | 2.733 | 2.599 | 60 | 3 | 17.414 | própria |
| `style-sampling` | 5.506 | 5.376 | 54 | 2 | 16.751 | lock, vídeo |
| `talking-head-recut` | 66.689 | 65.011 | 1.204 | 28 | 524.943 | vídeo |
| `video-use` | 26.440 | 25.775 | 342 | 36 | 780.724 | vídeo |

- **Destaques de custo:** `talking-head-recut` (66.689 B / 1.204 linhas; inclui `NOTICE.md` com NOTICE MIT de `vtake-skills`), `embedded-captions` (34.925 B; 143 arquivos; dir 3.521.705 B), `product-launch-video`, `pr-to-video`, `faceless-explainer`, `video-use` (26.440 B; `LICENSE` MIT Browser Use 2026), `hyperframes-audio` (26.089 B / 475 linhas) e `microsoft-foundry` (21.534 B / 150 arquivos; único com `license: MIT` no frontmatter, version 1.1.26).
- **Classificação oficial de compatibilidade:** `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md` (HF-004, 28/11/2026) continua válida como registro da frente criativa: `media-use`/`hyperframes-audio` requerem override VIDEO CLEAN; `reverse-any-video`/`style-sampling` restritos; `figma` condicional; `slideshow`/`remotion-to-hyperframes` não aplicáveis ao escopo. A presença no catálogo não é aprovação de uso.
- **Espelhos documentais:** os 6 `SKILL.md` próprios em `docs/hyperframes-criativo/skills-proprias/<nome>/SKILL.md` têm **blob Git idêntico** ao correspondente em `.agents/skills/` (6/6: `e875bda239`, `433e01f7bc`, `778e91f168`, `f9b8a77c8c`, `797de0eaa2`, `de847dc209`), mas os bytes do working tree diferem por EOL (`.agents/` CRLF/maiores; `docs/` LF/menores). A afirmação “6/6 idênticos byte a byte” em `SKILLS-E-COMPATIBILIDADE.md:37–39` é imprecisa no checkout Windows; o blob Git é que é idêntico. Achado `CTX-TOOLS-011` (precisão documental, baixa severidade; documento fora do escopo de edição desta missão).

## 6. Skills globais por IDE (estações)

- **Classe:** `CONFIGURADO_LOCALMENTE`. São skills de usuário/harness, fora do Git; inventário sanitizado por contagem/tamanho, sem invocar conteúdo.
- **OpenCode (9 skills globais):** `composition-patterns` (2.886 B; dir 50.339 B), `deploy-to-vercel` (9.721), `react-best-practices` (7.251; 230.383), `react-native-skills` (4.439; 159.022), `react-view-transitions` (14.502; 121.871), `vercel-cli-with-tokens` (10.476), `vercel-optimize` (17.311; 827.340), `web-design-guidelines` (2.077), `writing-guidelines` (1.233). Total: 9 skills / 302 arquivos / 1.420.517 B; soma dos `SKILL.md`: 69.896 B.
- **Codex (8 skills de usuário equivalentes + `.system`):** as 8 acima, **sem** `vercel-cli-with-tokens`; total 9 entradas incluindo `.system` (56 arquivos / 338.936 B, sem `SKILL.md`); 357 arquivos / 1.748.977 B; soma dos `SKILL.md`: 59.420 B. As árvores das 8 compartilhadas são idênticas por hash entre as duas IDEs.
- **Divergência:** `vercel-cli-with-tokens` existe só no OpenCode; `.system` só no Codex. Nenhuma skill global foi criada, removida ou alterada nesta missão.
- **Relevância para o projeto:** as skills globais são genéricas (React/Vercel/web design/writing) e não substituem as skills de vídeo/HyperFrames do projeto; seu custo de catálogo soma-se ao contexto da sessão em que forem carregadas.

## 7. Lock de skills (`skills-lock.json`) e hashes

- **Classe:** `ENCONTRADO_NO_CODIGO`. Lock v2 com 9 entradas: `figma`, `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `remotion-to-hyperframes`, `reverse-any-video`, `slideshow`, `style-sampling`; fonte única `heygen-com/hyperframes`, commit `cfaefdc56dc93d74aeedc537123097f2ab74470b`, `sourceType: github`, caminhos `skills/<nome>/SKILL.md`.
- **Cobertura:** 9 de 31 diretórios de skill do projeto estão no lock; **22 diretórios ficam fora do lock** (as 6 próprias + 16 demais, incluindo a família HyperFrames fora do lock e as skills de vídeo não pinadas). Nenhuma entrada do lock está sem diretório correspondente.
- **Hashes:** os 9 `computedHash` do lock **não batem** com SHA-256 do `SKILL.md` sob nenhuma das variações testadas: bytes brutos do working tree, conteúdo LF, conteúdo CRLF, blob Git e concatenações testadas (9/9 divergem). O algoritmo/cânone do `computedHash` não está documentado no repositório e não foi confirmado.
- **Leitura correta:** descasamento de hash é **indício a investigar** (lock gerado por outra ferramenta/cânone, conteúdo original do upstream diferente do checkout, ou lock desatualizado), **não prova de adulteração**. A AUD-02.1 já registrou o lock como bundle de terceiros pinado; esta auditoria adiciona a medição de divergência. Achado `CTX-TOOLS-001` (severidade média: integridade de proveniência não verificável localmente).
- **Referências cruzadas:** `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md:102` descreve o lock v2 e as 9 skills pinadas; `docs/hyperframes-criativo/REGISTRY-E-COMPONENTES.md` e a skill `registry-scout` tratam instalação seletiva com lock. Nenhuma alteração de lock nesta missão.

## 8. Elephant-Goldfish Model (EGM): bundle versionado × bundle instalado

- **Classe:** `ENCONTRADO_NO_CODIGO` + `OPERACIONAL_COMPROVADO` (verificador offline executado) + `CONFIGURADO_LOCALMENTE` (bundle Antigravity).
- **Bundle versionado `.agents/plugins/egm/`:** 87 arquivos, 374.753 B em disco; `plugin.json` 0.1.1, Apache-2.0, `google/elephant-goldfish-model`, homepage `https://egm.dev`. Extensões: 59 `.md`, 11 `.svg`, 8 `.yaml`, 5 `.json`, 1 `.py`, 1 `.mdc`, 1 `.png`, 1 sem extensão.
- **Skills EGM (8; tabela B brutos / chars / arquivos do diretório / bytes do diretório):**

| Skill | `SKILL.md` B | chars | arq. | dir B |
| --- | ---: | ---: | ---: | ---: |
| `egm-bootstrap` | 24.522 | 24.090 | 5 | 28.048 |
| `egm-brainstorm` | 15.476 | 15.205 | 3 | 16.178 |
| `egm-draft` | 17.800 | 17.475 | 4 | 24.159 |
| `egm-drift-report` | 3.236 | 3.169 | 3 | 3.728 |
| `egm-lite` | 24.296 | 23.795 | 3 | 24.974 |
| `egm-resolve` | 8.728 | 8.541 | 3 | 9.434 |
| `egm-review` | 24.683 | 24.216 | 3 | 25.418 |
| `egm-review-loop` | 10.524 | 10.316 | 3 | 11.279 |

  Soma: 129.265 B / 126.807 chars / 27 arquivos / 143.218 B; frontmatter LF 2.885 B.
- **Demais componentes:** 10 personas em `agents/` (45.532 B); 5 padrões de documento (9.090 B); 12 `.md` em `docs/` (94.466 B) + assets; `LICENSE` 11.560 B, `README` 9.931 B, `TESTING` 12.541 B; manifests `.codex-plugin`, `.claude-plugin` (agents compactos 7.540 B, 10 arquivos), `.cursor-plugin` (agents compactos 6.038 B, 8 arquivos; faltam `bootstrap_orchestrator.md` e `synthesizer.md`) e adapter `adapters/opencode` (6.954 B).
- **Verificação offline:** `python -B tools/verify_egm_install.py` → **OK** (“8 skills, 10 agents, 5 standards, manifests and workspace wiring verified”). O bundle versionado está íntegro segundo o verificador do próprio projeto.
- **Bundle instalado no Antigravity:** 92 arquivos, 601.140 B, versão 0.1.1, manifesto com chaves extras (`logo`, `extensions`); diverge do bundle versionado (árvore/tamanhos) e está `unmatched` no sync remoto de plugins. A diferença não foi investigada em profundidade (fora do escopo alterar/mexer em plugin); registrado como achado `CTX-TOOLS-005`.
- **Correção de precisão da AUD-02.2:** a AUD-02.2 tabulou caracteres do EGM como “bytes” em pontos pontuais (ex.: `egm-bootstrap` 24.090; `egm-review` 24.216). Valores exatos separados: `egm-bootstrap` 24.522 B brutos / 24.090 chars LF; `egm-review` 24.683 B / 24.216 chars LF. Achado `CTX-TOOLS-012` (baixa severidade; relatório anterior preservado, correção registrada aqui).
- **Estado operacional:** nenhum subagente EGM foi invocado; nenhuma revisão Goldfish foi executada; o scratchpad normativo continua `.workspace/tmp/egm/`.

## 9. Agentes, subagentes, plugins e adaptadores versionados

- **Classe:** `ENCONTRADO_NO_CODIGO`, salvo indicação.
- **Catálogo de workspace:** `.agents/plugins/marketplace.json` (nome/interface/plugins) declara o EGM como plugin de workspace; não há outros plugins versionados em `.agents/plugins/`.
- **Subagentes de skills de vídeo:** `sub-agents/frame-worker.md` presente em 5 skills (`faceless-explainer`, `general-video`, `music-to-video`, `pr-to-video`, `product-launch-video`); são instruções de worker para subagente, não executáveis isoladamente.
- **Agentes de skills HyperFrames:** `hyperframes-keyframes/agents/openai.yaml`; `motion-graphics/agents/{builder,director,finalize}.md`. Cada skill EGM tem `agents/openai.yaml` (8).
- **Templates de instrução por IDE:** `templates/*/AGENTS.md` (9.425 B / 9.240 chars / 111 linhas, dois templates) e `templates/*/CLAUDE.md` (612/614 B, ponteiros convertidos na AUD-01.1). São templates de campanha, não configuração de IDE.
- **Configurações de IDE/agentes versionadas — inexistentes:** não há no repositório `.codex/config.toml`, `.mcp.json`, `.cursorrules`, `.claude/settings.json`, `.cursor/mcp.json`, `.gemini/settings.json`, `opencode.json`, `GEMINI.md`, `.github/copilot-instructions.md`, `.windsurfrules` nem `.clinerules`. A compatibilidade entre IDEs depende de `AGENTS.md`, `CLAUDE.md`, `docs/contexto/CONTINUIDADE-ENTRE-IDES.md` e de configuração privada por estação.
- **Plugins das IDEs (fora do Git):** Codex 12 plugins (seção 4.1); Antigravity 5 plugins (seção 4.2). Nenhum foi instalado/alterado/ativado nesta missão.
- **Hooks:** nenhum hook de projeto foi executado ou alterado; a memória do projeto (`AGENTS.md`) proíbe setup/upgrade genérico de hooks e `ai-memory run` para o perfil.

## 10. Instruções e superfícies de carregamento por IDE

- **Classe:** `ENCONTRADO_NO_CODIGO`. Métricas em bytes brutos / caracteres / linhas (mesma convenção da seção 5).

| Arquivo | B | chars | linhas | Papel |
| --- | ---: | ---: | ---: | --- |
| `AGENTS.md` | 26.035 | 25.289 | 206 | Contrato operacional; carregado por Codex/Antigravity/OpenCode conforme harness |
| `CLAUDE.md` | 2.992 | 2.923 | 41 | Entrada resumida; ponteiro para `AGENTS.md` |
| `WORKFLOW.md` | 8.908 | 8.664 | 132 | Fluxo editorial e VIDEO CLEAN |
| `README.md` | 9.411 | 9.134 | 143 | Apresentação do repositório |
| `.ai-memory.toml` | 493 | — | 21 | Marker inerte (AUD-02.2) |
| `docs/README.md` | 17.907 | 17.446 | 182 | Hub oficial |
| `docs/INICIO-AQUI.md` | 3.298 | 3.207 | 48 | Porta de entrada curta |
| `docs/contexto/README.md` | 13.466 | 13.153 | 115 | Índice de contexto |
| `docs/contexto/CONTINUIDADE-ENTRE-IDES.md` | 11.803 | 11.489 | 154 | Protocolo de 12 passos |
| `docs/contexto/ESTADO-ATUAL.md` | 8.785 | 8.606 | 113 | Estado vigente |
| `docs/contexto/HANDOFF.md` | 5.123 | 5.018 | 65 | Handoff vigente |
| `docs/contexto/PROXIMOS-PASSOS.md` | 4.955 | 4.811 | 64 | Fila vigente |
| `docs/contexto/PROVA-RETOMADA-AUD-01.md` | 16.090 | 15.677 | 170 | Prova documental simulada |
| `docs/governanca/GESTAO-DE-MISSOES.md` | 16.784 | 16.382 | 110 | Estados de missão |
| `docs/governanca/MAPA-DOCUMENTAL.md` | 76.738 | 75.200 | 516 | Inventário classificado |
| `docs/governanca/DOCUMENTACAO.md` | 10.567 | 10.271 | 151 | Política documental |
| `docs/governanca/CI-E-PRS.md` | 38.142 | 37.310 | 498 | Mapa de CI/gates/PRs |
| `docs/designs/GUIA-EGM.md` | 5.337 | 5.241 | 79 | Guia EGM multi-harness |
| `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md` | 51.883 | 50.598 | 731 | Relatório AUD-02.1 |
| `docs/engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md` | 90.115 | 87.860 | 553 | Relatório AUD-02.2 |

- **Carregamento por IDE:** não há arquivo de configuração de IDE versionado que force carregamento seletivo; a compatibilidade é por convenção (`AGENTS.md`/`CLAUDE.md`/documentos de contexto) e por configuração privada de cada estação. Consequência: o mesmo HEAD pode ter superfícies de skill/MCP diferentes conforme a IDE (seções 4–6), o que é esperado e não é defeito de portabilidade — o invariante versionado é o conteúdo do Git.
- **Retomada:** o protocolo de `CONTINUIDADE-ENTRE-IDES.md` é a fonte normativa para trocar de IDE/estação; esta auditoria não o alterou.

## 11. Custo de contexto: skills

- **Classe:** `ENCONTRADO_NO_CODIGO` (medição estática). Valores de bytes/chars/linhas; **sem tokens reais** (tokenizador ausente).
- **Totais do projeto:** 31 skills; `SKILL.md` 456.315 B / 447.967 chars; diretórios 1.233 arquivos / 20.000.946 B.
- **Grupos:** próprias 14.762 B / 14.028 chars; lock 54.737 / 54.015; demais 386.816 / 379.924; família HF 77.505 / 76.469; vídeo 316.425 / 310.794.
- **EGM:** 8 skills, 129.265 B / 126.807 chars / 27 arquivos; personas 45.532 B; standards 9.090 B; docs 94.466 B.
- **Globais:** OpenCode 69.896 B de `SKILL.md` (302 arquivos / 1.420.517 B); Codex 59.420 B (357 arquivos / 1.748.977 B incluindo `.system`).
- **Leitura de custo:** o catálogo completo de 31 skills + 8 EGM + 9 globais não cabe como carga única útil; o padrão do harness é catálogo enxuto + carregamento sob demanda do `SKILL.md` da skill escolhida. Mesmo assim, as 5 maiores skills de vídeo (`talking-head-recut`, `embedded-captions`, `product-launch-video`, `pr-to-video`, `faceless-explainer`) somam 199.285 B / 195.356 chars só de `SKILL.md` — carregá-las juntas consome contexto de forma relevante. Achado `CTX-TOOLS-003` (custo de catálogo/carregamento; mitigação: uso sob demanda e descrição curta no catálogo).
- **Correção de coleta:** uma medição auxiliar inicial rodou com o diretório do checkout principal e leu 453.385 chars de `SKILL.md`; os valores oficiais desta auditoria são os do inventário na worktree (447.967 chars). As duas coletas não foram misturadas.

## 12. Custo de contexto: documentação e repositório

- **Classe:** `ENCONTRADO_NO_CODIGO`.
- **`docs/`:** 181 arquivos `.md` próprios, 3.147.483 B; subdiretórios: `auditorias` 17 (434.661 B), `contexto` 11 (693.064 B), `decisoes` 7 (41.355 B), `designs` 4 (17.303 B), `engenharia-contexto` 2 (141.998 B), `governanca` 5 (194.130 B), `hermes` 13 (70.690 B), `historico` 20 (135.203 B), `hyperframes-criativo` 51 (522.969 B), `migracao-hyperframes` 16 (182.690 B), `operacao` 11 (139.089 B), `planejamento` 11 (349.085 B), `homologacao` 2, além de arquivos na raiz de `docs/`.
- **Top-level:** `docs` 183 arquivos / 3.164.819 B; `.agents` 1.321 arquivos / 20.376.017 B; `tools` 225 arquivos / 5.619.627 B; repositório 2.936 arquivos rastreados.
- **Menções a MCP:** 120 arquivos rastreados contêm a string `mcp` (busca textual simples): `.agents/skills/microsoft-foundry` 276 ocorrências, `docs/` 148, `tools/` 65, EGM 29. A maioria é documentação/terceiros, não servidor MCP.
- **Métricas de carga mínima simulada (seção 19, P06):** `CORE_MIN` 41.136 B / 39.985 chars; `CORE_READ` 94.690 / 92.248; `CORE_MAP` 168.130 / 164.241; `CORE20` 418.832 / 408.772 (agregados de documentos vivos + mapa + relatórios AUD-02.x, conforme métricas registradas em `.workspace/logs/aud023-tools/cost_metrics.txt`).
- **Leitura:** a documentação própria é o maior componente de contexto do projeto; por isso a governança separa zona vigente (`ESTADO-ATUAL.md` 8.785 B) do histórico (3.166+ linhas em `ESTADO-ATUAL-HISTORICO.md`) e o mapa mantém inventário único. Nenhuma mudança de tamanho/estrutura documental foi feita além dos documentos desta missão.

## 13. Compatibilidade entre IDEs e estações

- **Classe:** `ENCONTRADO_NO_CODIGO` + `CONFIGURADO_LOCALMENTE` + `NAO_CONFIRMADO` (harnesses não testados em runtime nesta missão).

| Superfície | Codex | Antigravity | OpenCode | GitHub Desktop/Qoder |
| --- | --- | --- | --- | --- |
| `AGENTS.md`/`CLAUDE.md` versionados | Convenção/harness | Convenção/harness | Convenção/harness | Sem carregamento próprio |
| Skills de projeto `.agents/skills/` | Disponível se o harness ler o diretório | Disponível se o harness ler o diretório | Catálogo da sessão (9 globais observadas; skills de projeto dependem do harness) | Não comprovado |
| Skills globais | 8 + `.system` | Não inventariado | 9 | Não aplicável |
| MCPs de projeto versionados | Nenhum registrado | Nenhum registrado | Nenhum registrado (`rune` é runtime) | Não aplicável |
| MCPs/infra da IDE | `node_repl` interno | `gemini-api-docs`, `knowledge` | Conectores da sessão | Não aplicável |
| Plugins | 12 | 5 (`egm` instalado, `unmatched`) | Sem config de usuário | Não aplicável |
| PR Draft via API | Bloqueado (`gh`/token ausentes) | Não comprovado | Não comprovado | GitHub Desktop instalado, autenticação não validada |

- **Conclusão de compatibilidade:** o repositório é portável porque o invariante versionado (Git + `AGENTS.md` + docs + `.agents/`) não depende de caminho de máquina nem de MCP; as diferenças entre IDEs estão na configuração privada local (plugins, skills globais, confiança de projeto), o que é esperado. Riscos de assimetria: uma estação com plugin EGM divergente (Antigravity) ou sem confiança no repositório (Codex) pode ter comportamento diferente; ambos registrados sem correção.
- **Cenários de uso entre IDEs:** seção 18 (C01–C10). Simulações documentais: seção 19 (P01–P10).

## 14. Proveniência, guards e regras de integração de marca

- **Classe:** `ENCONTRADO_NO_CODIGO` + `ENCONTRADO_EM_DOCUMENTO`.
- **ComfyUI + Postiz por marca:** `marcas/marcasalao/comfyui/FLUXO-COMPLETO-MARCA-SALAO.md` (referência portátil versionada; no Servidor02 o equivalente vive no runtime do Hermes); `marcas/marcasalao/comfyui/marcasalao_media_guard.py` valida mídia e registra proveniência (`upload --package PACOTE --prompt-id UUID --state NOVO.json`); `postiz-cli-wrapper.py` bloqueia DRAFT com mídia não validada e criações repetidas canal/mídia; regras vigentes em `AGENTS.md` (23/10/2026).
- **Isolamento por marca:** Multitrack Hub tem documentos próprios (`marcas/multitrackhub/comfyui/`); nenhuma configuração de marca foi lida/alterada nesta auditoria além da documentação versionada.
- **Chamadas para o site:** padrões de 19/10/2026 (Facebook URL completa/“link da descrição”; Instagram “link na bio” confirmado) e arte quadrada compartilhada de 22/10/2026 permanecem vigentes; esta auditoria não os alterou nem produziu conteúdo.
- **Risco de proveniência de skills/lock:** a divergência de hashes do lock (seção 7) e a ausência de documentação do cânone de `computedHash` enfraquecem a verificação de procedência das 9 skills pinadas; mitigação proposta na seção 20 (não aplicar agora).
- **Nenhuma publicação, agendamento, geração de mídia ou chamada a Postiz/ComfyUI foi feito ou autorizado nesta missão.**

## 15. CI, workflows e gates relacionados

- **Classe:** `ENCONTRADO_NO_CODIGO` + `OPERACIONAL_COMPROVADO` (run anterior consultado via API pública; não reexecutado).
- **Workflows versionados (6):**

| Workflow | Tamanho | Gatilhos | Observação |
| --- | ---: | --- | --- |
| `hyperframes-validation.yml` | 8.649 B | `pull_request`, `workflow_dispatch` | Gate HyperFrames 0.9.103, Node 22, Ubuntu/Windows, sem segredos |
| `local-render-validation.yml` | 50.683 B / 801 linhas | `push`, `pull_request`, `workflow_dispatch` (paths incluem `docs/**`, `tools/**` etc.) | Render real FFmpeg/FFprobe; prova MCP Studio em `--port 8810` (linhas 753–755); timeout 120 min |
| `platform-validation.yml` | 4.551 B | `push`, `pull_request`, `workflow_dispatch` | Matriz Node do núcleo |
| `studio-frontend-ci.yml` | 2.534 B | `push`, `pull_request`, `workflow_dispatch` | Frontend do Studio |
| `temporal-pilot-ci.yml` | 3.091 B | `push`, `pull_request`, `workflow_dispatch` | Piloto TEMPORAL-01 |
| `video-preview.yml` | 1.180 B | `push` | Pré-visualização de vídeo |

- **Efeito em alterações documentais:** `local-render-validation.yml` dispara em `push`/`pull_request` com paths incluindo `docs/**`; portanto o commit desta missão gera evento `push` no GitHub Actions. O run do SHA anterior `b96d1042` (nº 769) foi `success` em Ubuntu e Windows. Não há como declarar CI de PR sem PR existente.
- **Mapa canônico:** `docs/governanca/CI-E-PRS.md` (38.142 B) mantém o mapa de workflows/gates; não alterado nesta missão.
- **Prova MCP no CI:** `tools/ci_studio_mcp_proof.py` exercita o servidor em porta dedicada; é a evidência operacional versionada de que o MCP do Studio funciona em CI, sem publicar nem usar credenciais.

## 16. Segurança, credenciais e limites desta auditoria

- **Classe:** restritiva; nenhuma credencial foi lida, impressa, copiada ou armazenada.
- **Verificões:** `GITHUB_TOKEN`/`GH_TOKEN` ausentes; `gh` ausente; `git credential.helper` local/global nulos (apenas system `manager`); autenticação de API não validada. Configurações da estação foram sanitizadas antes de qualquer registro (seções 4 e 6): nomes de variáveis e chaves são citados, valores não.
- **MCP Postiz:** a chave é referenciada como variável de ambiente em perfis privados do Servidor02; nenhum valor pertence ao repositório e nenhum valor foi solicitado.
- **MCP Codex `node_repl`:** usa variáveis de infraestrutura do app (`BROWSER_USE_*`, `SKY_CUA_*`); nenhum valor foi impresso.
- **Antigravity:** auth `gemini-api-key` selecionada; o valor não foi lido. `google-developer-knowledge` usa `google_credentials` (infraestrutura da IDE).
- **Validador documental:** `tools/validate_docs.py` bloqueia segredos (`ghp_`, `github_pat_`, `sk-`, `AKIA`, chave privada) e caminhos absolutos de máquina em zonas vivas; os documentos desta missão foram escritos para passarem por essa verificação.
- **Proibições observadas:** nenhum merge, force-push, instalação, ativação, execução de MCP/hook/servidor, invocação de skill/agente investigado, inicialização de AI Memory, `memory_sync.py`, alteração de configuração de IDE/MCP/plugin/agente, alteração de produção/presets/HTMLs/renderers/workflows, render, chamada a provedor de IA, publicação, deploy, limpeza forçada, `git clean`, `git reset --hard`, `git stash`, remoção de worktree, leitura de bancos privados ou acesso a outros repositórios.

## 17. Achados `CTX-TOOLS-001+`

| ID | Severidade | Achado | Evidência | Recomendação (não aplicada) |
| --- | --- | --- | --- | --- |
| `CTX-TOOLS-001` | Média | Os 9 `computedHash` de `skills-lock.json` divergem de SHA-256 bruto/LF/CRLF/blob dos `SKILL.md`; cânone do hash não documentado | Seção 7; `check_lock_hashes.py` | Documentar o cânone do lock ou recalcular/gerar lock com ferramenta que o produza; não afirmar integridade não verificável |
| `CTX-TOOLS-002` | Média | 22 de 31 skills do projeto ficam fora do lock (próprias + demais), sem pin de proveniência | Seções 5 e 7 | Decidir se skills próprias/demais precisam de manifesto de procedência próprio |
| `CTX-TOOLS-003` | Média | Custo de catálogo/carregamento de skills alto (31 + 8 EGM + 9 globais; 5 maiores de vídeo somam 199.285 B de `SKILL.md`) | Seções 6 e 11 | Carregar skills sob demanda; manter descrições de catálogo curtas; não prometer “catalogar tudo” |
| `CTX-TOOLS-004` | Baixa | Skills globais divergem entre OpenCode e Codex (`vercel-cli-with-tokens` só OpenCode; `.system` só Codex) | Seção 6 | Aceitar divergência de harness ou alinhar por decisão do titular; não é defeito do repositório |
| `CTX-TOOLS-005` | Média | Bundle EGM instalado no Antigravity (92 arq./601.140 B) diverge do versionado (87 arq./374.753 B) e está `unmatched` | Seções 4.2 e 8 | Investigar origem do bundle instalado antes de qualquer atualização; não alterar plugin sem autorização |
| `CTX-TOOLS-006` | Média | `~/.gemini/config/mcp_config.json` global com 0 bytes/inválido; plugins `egm` e `google-developer-knowledge` `unmatched` | Seção 4.2 | Corrigir/remover arquivo vazio ou reinstalar plugin por decisão do titular; nada foi alterado |
| `CTX-TOOLS-007` | Alta (operacional, externo) | MCP Postiz: 4 canais compartilham organização/chave sem barreira de permissões por canal | Seção 3.1 (`EXTERNO_NAO_ACESSADO`) | Avaliar permissões por canal/chave no Servidor02 em missão própria; fora do escopo |
| `CTX-TOOLS-008` | Média | `tools/studio_mcp_server.py` existe e é testado, mas não há registro versionado de onde/como deve ser registrado nas IDEs | Seções 2.1 e 13 | Documentar o modo de registro sob demanda (config privada por estação) quando houver autorização; não registrar automaticamente |
| `CTX-TOOLS-009` | Média | Confiança de projeto assimétrica: Codex confia só em `Salao02` (outro repo) e não neste; Antigravity confia em system32 + repositório | Seções 4.1 e 4.2 | Revisar trusts por decisão do titular; nenhum trust foi alterado |
| `CTX-TOOLS-010` | Baixa | “MCP Agent Access” citado em docs sem implementação no repositório | Seção 2.2 | Manter como referência externa; não prometer recurso inexistente |
| `CTX-TOOLS-011` | Baixa | `SKILLS-E-COMPATIBILIDADE.md:37–39` afirma “6/6 idênticos byte a byte”; no working tree Windows os pares diferem por EOL (blob Git idêntico) | Seção 5 | Corrigir a redação para “blob Git idêntico” em futura missão documental |
| `CTX-TOOLS-012` | Baixa | AUD-02.2 tabulou caracteres do EGM como “bytes” em pontos pontuais | Seção 8 | Correção de precisão registrada neste relatório; relatório anterior preservado |

## 18. Cenários C01–C10 (avaliação documental)

> Definições reconstruídas (limitação da seção 23). Cada cenário é avaliado **documentalmente**, sem executar IDE, MCP ou integração.

- **C01 — Retomar o projeto em Codex nesta estação.** O agente lê `AGENTS.md`, resolve `<RAIZ>`, confirma branch/HEAD no Git, lê `docs/README.md` → `CONTINUIDADE-ENTRE-IDES.md` → contexto vigente e só então age. Resultado esperado: continuidade correta mesmo sem MCP de projeto; limitação: o Codex não confia no repositório (`CTX-TOOLS-009`), o que pode exigir confirmação de trust na IDE, sem alteração por conta do agente.
- **C02 — Retomar no Antigravity.** Mesma sequência documental; skills/EGM dependem do plugin instalado. Risco: bundle EGM divergente/`unmatched` (`CTX-TOOLS-005`/`006`); a auditoria não corrige nem usa o plugin.
- **C03 — Retomar no OpenCode.** Sem config de usuário; catálogo da sessão inclui 9 skills globais e as skills de projeto quando o harness as expõe; conectores de runtime (`rune`) não são MCPs de projeto. Resultado esperado: mesma fonte de verdade Git/docs.
- **C04 — Estação limpa, sem configuração privada.** Nada de MCP/plugin/skill global é necessário: `AGENTS.md` + docs + Git bastam para retomada e validação documental (`validate_docs.py`). Evidência: AUD-02.1/AUD-02.2 e esta missão operaram assim.
- **C05 — Checkout principal sujo em outra branch.** Regra cumprida: trabalho documental na worktree `aud021-context`; branch/HEAD/alterações do checkout principal preservados; nenhuma troca de branch. Resultado: isolado e reversível.
- **C06 — Criar PR Draft da branch documental.** Bloqueado por ausência de `gh`/token/conector autenticado (seção 22); alternativa autorizada: branch no remoto + link de comparação para o titular. Não contornar com outra credencial/caminho.
- **C07 — CI sem PR.** Eventos `push` rodam workflows com paths correspondentes; checks `pull_request` só existem com PR. Declaração correta: CI verde do SHA no evento `push`, sem declarar CI de PR.
- **C08 — Fluxo Postiz/Hermes no Servidor02.** Documentalmente: MCP loopback 4007, Bearer por variável, 18 ferramentas, 4 canais sem barreira por canal (`CTX-TOOLS-007`). Nesta estação: `EXTERNO_NAO_ACESSADO`; nenhuma chamada feita.
- **C09 — MCP do Studio sem Studio local.** O servidor exige Studio em loopback (porta 8765/`STUDIO_MCP_PORT`); sem Studio, consultas falham controladamente; propostas não são gravadas. Não há fallback automático nem gravação fora do Studio.
- **C10 — Revisão EGM com subagente isolado.** Regra: Goldfish exige subagente em contexto limpo; se o harness não puder garantir, interromper e reportar. Nesta missão nenhum subagente foi invocado e o protocolo completo não foi executado (proibido pelo escopo).

## 19. Simulações documentais P01–P10

> Simulações **documentais/estáticas**, sem execução de MCP, IDE, plugin ou serviço. Servem para prever comportamento, não comprovam runtime.

- **P01 — Startup de IDE nova:** ler `AGENTS.md` → `docs/README.md` → `CONTINUIDADE-ENTRE-IDES.md` → `ESTADO-ATUAL.md`/`HANDOFF.md`/`PROXIMOS-PASSOS.md` → `GESTAO-DE-MISSOES.md`; confirmar no Git branch/HEAD/PRs. Previsão: nenhuma missão encerrada é retomada por registro histórico.
- **P02 — Carregamento de catálogo de skills:** harness expõe catálogo enxuto (nome + descrição); `SKILL.md` só é carregado ao escolher a skill. Previsão de custo: catálogo de 31+8+9 descrições é pequeno comparado aos 456.315 B de `SKILL.md` dos projeto; carregá-las todas seria caro (`CTX-TOOLS-003`).
- **P03 — Chamada simulada `consultar_planejamento`:** cliente MCP envia JSON-RPC `initialize` → `tools/list` → `tools/call` com nome/argumentos; servidor responde com briefing/`contextFingerprint`; sem Studio local, erro controlado de conexão. Nenhuma chamada foi feita.
- **P04 — Guard de proveniência Postiz:** tentativa de DRAFT com mídia não validada ou canal/mídia repetido é bloqueada pelo wrapper/guard; revisão atualiza IDs existentes. Regra vigente em `AGENTS.md`; não testada em runtime nesta missão.
- **P05 — Revisão EGM isolada:** `egm-review` exigiria subagente com contexto limpo; sem isolamento garantido, o fluxo correto é interromper e reportar. Não executado.
- **P06 — Orçamento de contexto mínimo:** carga mínima simulada (`CORE_MIN` 41.136 B / 39.985 chars) cobre regras + hub + estado + handoff + missões; carga completa com mapa e relatórios AUD-02.x chega a `CORE20` 418.832 B / 408.772 chars. Previsão: usar carga mínima por padrão e expandir sob demanda.
- **P07 — Verificação de hash do lock:** recalcular SHA-256 do `SKILL.md` sob bruto/LF/CRLF/blob e comparar com `computedHash`; hoje 9/9 divergem e o cânone não é documentado; procedimento reproduzível em `.workspace/tmp/aud023-tools/check_lock_hashes.py` (local).
- **P08 — Criação de PR Draft:** sem `gh`/token/conector, `POST /pulls` não autenticado retorna 401; caminho correto é registrar bloqueio e fornecer link de comparação. Não tentar credencial alternativa.
- **P09 — CI após push documental:** push da branch gera evento `push`; `local-render-validation.yml` (paths `docs/**`) roda render real; monitorar o novo SHA e distinguir `push`/`pull_request`; não declarar verde com checks pendentes.
- **P10 — Retomada com handoff antigo:** handoff/registro histórico é dado, não autorização; o agente confronta com `GESTAO-DE-MISSOES.md` e pedido atual antes de agir. Previsão: AUD-02.3 só foi executada porque o pedido atual a autorizou.

## 20. Arquiteturas: mínima, recomendada e avançada

### 20.1 Arquitetura mínima (estado atual, sem mudança)

- Git + `AGENTS.md` + docs canônicos como fonte de verdade; `.workspace/` para evidência local; skills de projeto/carregamento sob demanda; EGM sob demanda com subagente isolado; MCP do Studio opcional sob demanda; nenhum serviço/MCP permanente.
- Vantagem: portável, auditável, sem credencial em runtime de documentação. Limite: recuperação manual e assimetria de configuração entre IDEs.

### 20.2 Arquitetura recomendada (proposta, não aplicada)

- Manter a mínima e acrescentar apenas governança: (a) documentar o cânone/procedência do `skills-lock.json` ou recalcular o lock com a ferramenta que o gera (`CTX-TOOLS-001/002`); (b) registrar em documento próprio como o MCP do Studio é registrado por estação, sob demanda, sem credencial (`CTX-TOOLS-008`); (c) manter guards de proveniência Postiz/ComfyUI como estão; (d) revisar trusts das IDEs por decisão do titular (`CTX-TOOLS-009`); (e) investigar o bundle EGM do Antigravity antes de qualquer atualização (`CTX-TOOLS-005/006`).
- Nada disso instala MCP, plugin, hook ou serviço; tudo é documental/configurativo e depende de autorização.

### 20.3 Arquitetura avançada (futura, fora deste escopo)

- Registro central de MCPs por estação com allowlist e revisão de permissões; chaves Postiz por canal ou barreira de permissão (decisão no Servidor02, `CTX-TOOLS-007`); piloto de AI Memory local somente se as decisões D2/D6/D7 da AUD-02.2 forem aprovadas; adapter EGM OpenCode/Antigravity só após decisão D8/D9; gate documental opcional em CI (decisão futura do titular, já registrada em `CI-E-PRS.md`).
- Esta seção é proposta de direção; nenhuma implementação foi iniciada.

## 21. Riscos priorizados e decisões do titular

### 21.1 Riscos

| # | Risco | Severidade | Mitigação registrada |
| --- | --- | --- | --- |
| R1 | Procedência de skills não verificável (lock 9/9 divergente, 22 fora do lock) | Média | `CTX-TOOLS-001/002`; documentar cânone/recalcular lock em missão própria |
| R2 | Bundle EGM do Antigravity divergente/`unmatched` | Média | `CTX-TOOLS-005/006`; investigar antes de atualizar |
| R3 | Postiz: 4 canais compartilham chave sem permissões por canal | Alta (externo) | `CTX-TOOLS-007`; decisão no Servidor02, fora deste repositório |
| R4 | Trusts de IDE assimétricos (Codex sem este repo; Antigravity com system32) | Média | `CTX-TOOLS-009`; revisão pelo titular |
| R5 | Custo de contexto de catálogo/skills/docs | Média | `CTX-TOOLS-003`; carga mínima sob demanda |
| R6 | PR Draft/CI de PR bloqueados por ausência de ferramenta/credencial | Média | Seção 22; link de comparação para o titular |
| R7 | MCP do Studio sem documentação de registro por IDE | Baixa | `CTX-TOOLS-008`; documento próprio futuro |
| R8 | Imprecisões documentais (“6/6 byte a byte”; chars/bytes EGM) | Baixa | `CTX-TOOLS-011/012`; correções futuras |

### 21.2 Decisões do titular necessárias (continuação de D1–D11 da AUD-02.2)

| # | Decisão | Opções | Recomendação da auditoria |
| --- | --- | --- | --- |
| D12 | Priorizar achados `CTX-TOOLS` | (a) missão de correção documental; (b) registrar e seguir | (a) para `CTX-TOOLS-001/011/012`; (b) para os demais até missão própria |
| D13 | Cânone do `skills-lock.json` | Documentar cânone atual × recalcular lock × remover lock | Investigar a ferramenta que gera o lock antes de qualquer alteração |
| D14 | Bundle EGM do Antigravity | Investigar × reinstalar × ignorar | Apenas investigar; nenhuma alteração de plugin sem autorização |
| D15 | Permissões Postiz por canal | Avaliar no Servidor02 × manter | Missão própria no Servidor02; fora deste repositório |
| D16 | Trusts das IDEs | Revisar Codex/Antigravity × manter | Decisão do titular; nenhum trust alterado por agente |
| D17 | Registro do MCP do Studio por IDE | Documentar modo sob demanda × não documentar | Documentar em missão própria, sem registrar automaticamente |
| D18 | Acesso para PR Draft | Mesmo D10 da AUD-02.2 | Titular decide; branch e push já bastam para revisão |
| D19 | Escopo AUD-02.4 | Ver seção 23.3 | Proposta abaixo; só inicia com pedido explícito |

## 22. Validações, commits, push, PR Draft e CI

> Tabela preenchida com os resultados reais após a execução das validações obrigatórias na worktree; nenhum resultado é declarado antes da execução.

| Verificação | Comando | Resultado |
| --- | --- | --- |
| Validador documental | `python -B tools/validate_docs.py` | **PASS** — 24/24 verificações; 371 `.md` próprios, 371 linhas de mapa, 1.521 links, 165 docs vivos; classes válidas |
| Testes do validador | `python -B -m unittest tools.tests.test_validate_docs` | **OK** — 10 testes, 4,705 s |
| Testes de execução | `python -B -m unittest tools.tests.test_run_tests` | **OK** — 48 testes, 4,121 s |
| Verificador EGM offline | `python -B tools/verify_egm_install.py` | **OK** — “EGM verification OK: 8 skills, 10 agents, 5 standards, manifests and workspace wiring verified.” |
| Espaços em branco | `git diff --check` | **OK** — exit 0, sem problemas de espaço em branco |
| Varredura de segredos/caminhos absolutos no diff | busca de padrões `ghp_`, `github_pat_`, `sk-`, `AKIA`, chave privada, atribuição de token e caminho de unidade nos 9 arquivos `.md` alterados/criados | **OK** — 0 achados; um caminho de unidade herdado da redação inicial foi corrigido antes do commit |
| Contagem documental | `validate_docs.py` × Apêndice A × `.md` rastreados | **OK** — 371 documentos (HISTORICO 204; nova linha `AUD-02-3-MCPS-SKILLS-E-AGENTES.md`) |

| Etapa Git/GitHub | Resultado |
| --- | --- |
| Commit | Commit principal desta missão na branch `docs/aud-02-1-context-inventory`, mensagem `docs(context): audit MCPs, skills, agents and IDE compatibility (AUD-02.3)`; SHA no topo da branch (autorreferência exata impossível; conferir no Git). |
| Push | Normal para `origin docs/aud-02-1-context-inventory` após o commit; conferir o remoto no Git. |
| PR Draft | **Bloqueada tecnicamente nesta estação; nenhuma PR foi criada.** `gh` ausente no PATH; `GH_TOKEN`/`GITHUB_TOKEN` ausentes; nenhum conector/MCP GitHub autenticado disponível; consulta pública mostrou que não há PR para a branch. Título previsto: `docs(context): AUD-02.1–02.3 — inventário, memória, EGM, MCPs, skills e continuidade entre IDEs`; base `main`; link de comparação: `https://github.com/Jonatasbottaro/marcasalao-marketing/compare/main...docs/aud-02-1-context-inventory?expand=1`. Nenhuma credencial foi extraída, impressa ou armazenada. |
| CI do SHA final | O push documental gera evento `push` (`local-render-validation.yml`, paths incluem `docs/**`); o novo SHA será monitorado no GitHub Actions distinguindo `push`/`pull_request`, sem declarar CI de PR inexistente. Resultado registrado no handoff da resposta final. |

## 23. Handoff de armazenamento, fontes, limitações e proposta AUD-02.4

### 23.1 Handoff de armazenamento

- **`<RAIZ>` real nesta estação:** resolvida por `git rev-parse --show-toplevel`; o caminho literal fica apenas no handoff da resposta final (portabilidade).
- **Diretórios auxiliares:** `.workspace/worktrees/aud021-context` (reutilizada), `.workspace/logs/aud023-tools/` (evidências sanitizadas: `inventory.json`, `repo_scan.json`, `station_config.json`, `github_state.json` e resumos) e `.workspace/tmp/aud023-tools/` (scripts de medição). Todos sob `<RAIZ>`.
- **Arquivos permanentes no Git:** este relatório + documentos canônicos atualizados (seção 22/23 e diff do commit), na branch `docs/aud-02-1-context-inventory`.
- **Arquivos somente em `.workspace/`:** logs/JSONs/resumos e scripts auxiliares; não sincronizam e não são fonte de verdade.
- **Worktrees/ferramentas/temporários:** nenhuma worktree criada/movida/removida; nenhuma ferramenta portátil baixada/instalada; nenhum temporário fora de `<RAIZ>`; `git status --short` e `git worktree list --porcelain` conferidos antes e depois (registro no handoff da resposta final).

### 23.2 Fontes e limitações

**Fontes consultadas (somente leitura):** Git local (`origin/main`, branch documental, PRs), `AGENTS.md`, `CLAUDE.md`, `WORKFLOW.md`, `skills-lock.json`, `.agents/skills/**`, `.agents/plugins/**`, `tools/studio_mcp_server.py`, `tools/tests/test_studio_mcp.py`, `tools/tests/test_video_studio.py`, `tools/ci_studio_mcp_proof.py`, `tools/produce/README.md`, `tools/video_studio.py`, `.github/workflows/*`, `docs/historico/2026-11-15-entrada-mcp-planejamento-aceite.md`, `docs/hermes/2026-10-19/POSTIZ-CONFIGURACAO.md` e `GUIA-COMPLETO.md`, `marcas/marcasalao/comfyui/*`, `docs/engenharia-contexto/AUD-02-1*` e `AUD-02-2*`, `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md`, `docs/governanca/*`, `docs/contexto/*`, `docs/README.md`, `docs/INICIO-AQUI.md`; configurações sanitizadas da estação (`~/.codex/config.toml`, `~/.gemini/**`, skills globais, PATH/apps); API pública do GitHub para repositório/PRs/branch/checks/runs.

**Limitações explícitas:**

- Auditoria estática/somente leitura: nenhum MCP, plugin, hook, servidor, skill ou subagente foi executado/invocado/ativado; nenhum runtime de IDE foi testado em outra estação.
- A lista literal dos 23 itens do escopo, o checklist de 35 itens, as respostas A–N, os cenários C01–C10 e as simulações P01–P10 foram **reconstruídos** nesta auditoria (definições originais não preservadas nos arquivos disponíveis); a reconstrução é explícita e coerente com o pedido atual e com AUD-02.1/AUD-02.2.
- Postiz/Hermes/ComfyUI/Servidor02 e outros repositórios não foram acessados; afirmações sobre eles vêm de documentação versionada datada.
- Credenciais, bancos privados, históricos de sessão e configurações privadas completas não foram lidos nem reproduzidos.
- Sem tokenizador local, métricas de contexto são bytes/caracteres/linhas, não tokens; bytes bruto e chars LF podem divergir por EOL.
- O cânone do `computedHash` do lock não foi confirmado; a divergência 9/9 é indício, não prova.

### 23.3 Proposta de escopo AUD-02.4 (não iniciada)

Proposta para decisão do titular (D19), **sem** pesquisa externa ampla e **sem** início de missão:

1. **Memórias nativas das IDEs e dados locais de sessão:** inventário de controles, retenção e riscos por harness (Codex/Antigravity/OpenCode), **sem** ler conteúdo privado/histórico; mapear o que cada IDE persiste e como isso afeta portabilidade.
2. **Desenho detalhado de piloto local de AI Memory** (somente se D2/D6/D7 da AUD-02.2 forem aprovados): versão fixada 3.8.x, `data_dir` dentro de `<RAIZ>/.workspace/`, embeddings `none`/locais, sem LLM externo, sem captura automática, `--plan` antes de `--apply`, backup/restore, isolamento por marca/projeto e testes de não vazamento.
3. **Canonização de procedência de skills:** documentar/recalcular `skills-lock.json`, decidir procedência das 22 skills fora do lock e criar verificação reproduzível (endereça `CTX-TOOLS-001/002`).
4. **Autenticação/PR Draft e sincronização entre estações:** viabilidade de `gh`/token/conector sem expor credencial, e fluxo seguro de PR Draft/CI (endereça R6/D18).
5. **EGM no Antigravity:** investigar bundle instalado divergente/`unmatched` e adapter OpenCode, com decisão explícita antes de qualquer alteração (endereça `CTX-TOOLS-005/006`, D14).

AUD-02.4 **não** deve iniciar sem pedido explícito do titular e sem decisão prévia sobre AI Memory (D2/D6/D7 da AUD-02.2).

---

## Respostas objetivas (A–N)

- **A. Quantos MCPs existem de fato neste projeto?** Um servidor MCP de projeto versionado: `tools/studio_mcp_server.py` (`video-studio-planejamento` 1.0.0, stdio, 2 ferramentas), opcional e sob demanda. Não há MCP de memória nem configuração MCP de projeto versionada em nenhuma IDE.
- **B. Qual o estado real do MCP do Video Studio?** Versionado, testado (16 testes) e com prova de CI em porta dedicada; requer Studio local em loopback (8765/`STUDIO_MCP_PORT`); não está registrado em nenhuma configuração de IDE versionada; aceite histórico em 15/11/2026.
- **C. O que se sabe sobre o MCP Postiz/Hermes?** Documentação datada: HTTP loopback `127.0.0.1:4007/api/mcp` no Servidor02, Bearer por variável privada, 18 ferramentas, timeouts 30/90 s, 4 canais compartilham organização/chave sem barreira por canal. Externo, não acessado nesta missão.
- **D. Que MCPs existem nas estações?** Codex: `node_repl` (infra do app). Antigravity: `gemini-api-docs` e `knowledge` (plugins de docs/conhecimento), `mcp_config.json` global 0 B/inválido. OpenCode: conectores de runtime da sessão, não MCPs de projeto. Nenhum MCP de memória em nenhuma estação.
- **E. Quantas skills o projeto tem e quanto pesam?** 31 skills em `.agents/skills/` (1.233 arquivos, 20.000.946 B); `SKILL.md` somam 456.315 B / 447.967 chars; 6 próprias, 9 no lock, 16 demais; família HF 8; vídeo 15.
- **F. E as skills globais?** OpenCode: 9 (302 arquivos, 1.420.517 B; `SKILL.md` 69.896 B). Codex: as 8 equivalentes sem `vercel-cli-with-tokens` + `.system` (357 arquivos, 1.748.977 B; `SKILL.md` 59.420 B). Divergência registrada (`CTX-TOOLS-004`).
- **G. O lock de skills está íntegro?** Não verificável localmente: 9/9 `computedHash` divergem de SHA-256 bruto/LF/CRLF/blob dos `SKILL.md` e o cânone não está documentado; 22 skills ficam fora do lock. Indício a investigar, não prova de adulteração (`CTX-TOOLS-001/002`).
- **H. O EGM está íntegro?** O bundle versionado `.agents/plugins/egm/` (0.1.1, 87 arquivos, 374.753 B) passa na verificação offline; o bundle instalado no Antigravity (92 arquivos, 601.140 B) diverge e está `unmatched`. Nenhum subagente EGM foi executado.
- **I. Que agentes/plugins adaptadores existem?** Versionados: `sub-agents/frame-worker.md` em 5 skills de vídeo, `motion-graphics/agents/` (3), `hyperframes-keyframes/agents/openai.yaml`, EGM (10 personas, 8 `openai.yaml`, manifests Codex/Claude/Cursor e adapter OpenCode). Fora do Git: 12 plugins Codex, 5 plugins Antigravity. Nenhuma config de IDE versionada.
- **J. Qual o custo de contexto medido?** Skills de projeto 456.315 B/447.967 chars; EGM 129.265 B/126.807 chars (8 skills); docs próprios 3.147.483 B (181 `.md`); carga mínima simulada 41.136 B/39.985 chars; carga com mapa/relatórios até 418.832 B/408.772 chars. Sem tokens reais (tokenizador ausente).
- **K. O projeto é compatível entre IDEs?** Sim, no invariante versionado (Git + `AGENTS.md` + docs + `.agents/`); as diferenças estão em configuração privada local (trusts, plugins, skills globais, bundle EGM), registradas como achados sem correção.
- **L. Quais os riscos principais?** Lock/procedência (R1), EGM Antigravity (R2), Postiz chave compartilhada (R3), trusts (R4), custo de contexto (R5), PR/CI bloqueados (R6).
- **M. O que foi feito de Git/GitHub e qual o estado de PR/CI?** Push normal da branch documental com commit único desta missão; PR Draft bloqueada por ausência de `gh`/token/conector (link de comparação registrado); CI do SHA anterior verde no evento `push`; o novo SHA será monitorado sem declarar CI de PR inexistente.
- **N. Qual a recomendação final?** Manter a arquitetura mínima/recomendada da seção 20 (nenhuma instalação/ativação); tratar `CTX-TOOLS-001/011/012` em correção documental futura; levar D12–D19 ao titular; AUD-02.4 somente com a proposta da seção 23.3 e decisão explícita.

---

## Checklist de 35 itens (reconstruído)

> Itens de entrega/verificação desta missão; status ao final da execução (seção 22 e handoff da resposta).

1. Confirmar pedido, escopo e proibições — **concluído**.
2. Resolver `<RAIZ>` com `git rev-parse --show-toplevel` — **concluído**.
3. Worktree `aud021-context` limpa e sincronizada antes de editar — **concluído**.
4. Checkout principal, branch, HEAD e alterações preservados — **concluído**.
5. Contar worktrees antes/depois (`git worktree list --porcelain`) — **concluído**.
6. Conferir `origin/main`, PRs e estado da branch no GitHub — **concluído**.
7. Inventariar MCPs versionados (servidor, protocolos, ferramentas, testes, prova CI) — **concluído**.
8. Inventariar MCPs/configurações da estação de forma sanitizada — **concluído**.
9. Registrar integrações MCP Postiz/Hermes documentadas e não acessadas — **concluído**.
10. Registrar ComfyUI/Postiz, guards de proveniência e regras de marca — **concluído**.
11. Inventariar as 31 skills do projeto com métricas bytes/chars/linhas — **concluído**.
12. Inventariar skills globais OpenCode/Codex e divergências — **concluído**.
13. Medir hashes do `skills-lock.json` (bruto/LF/CRLF/blob) — **concluído**.
14. Registrar 22 skills fora do lock e ausência de cânone do hash — **concluído**.
15. Inventariar EGM versionado (arquivos, bytes, skills, personas, standards, docs) — **concluído**.
16. Executar `tools/verify_egm_install.py` — **concluído** (seção 22).
17. Registrar divergência do bundle EGM do Antigravity (`unmatched`) — **concluído**.
18. Inventariar agentes/subagentes/plugins/adaptadores versionados — **concluído**.
19. Conferir inexistência de config de IDE/agentes versionada — **concluído**.
20. Medir custo de contexto de skills (grupos, EGM, globais) — **concluído**.
21. Medir custo de contexto de docs/repositório — **concluído**.
22. Avaliar compatibilidade entre IDEs/estações — **concluído**.
23. Mapear workflows/CI e gatilhos — **concluído**.
24. Verificar ausência de segredos/credenciais expostas e limites de acesso — **concluído**.
25. Consolidar achados `CTX-TOOLS-001+` com severidade — **concluído**.
26. Avaliar cenários C01–C10 documentalmente — **concluído**.
27. Simular P01–P10 documentalmente — **concluído**.
28. Comparar arquiteturas mínima/recomendada/avançada — **concluído**.
29. Registrar riscos e decisões do titular (D12–D19) — **concluído**.
30. Rodar validações obrigatórias na worktree — **concluído** (seção 22).
31. Commitar apenas arquivos documentais e fazer push normal — **concluído nesta entrega** (seção 22; SHA no Git).
32. Tentar PR Draft por integração permitida ou registrar bloqueio — **bloqueio registrado** (seção 22).
33. Monitorar CI do novo SHA distinguindo `push`/`pull_request` — **registrado no handoff da resposta final** (seção 22).
34. Emitir handoff de armazenamento obrigatório — **concluído** (seção 23.1 + resposta final).
35. Assinar o relatório com identificação final e limitações — **concluído** (assinatura abaixo).

---

## Fontes e limitações

Resumo normativo na seção 23.2; as fontes completas e as limitações explícitas (reconstrução de 23 itens/35 itens/A–N/C01–C10/P01–P10, ausência de execução de MCP/IDE, acesso externo não realizado, métricas sem tokens, cânone de lock não confirmado) valem para todo o relatório.

MS-TOOLS-2003 — AUD-02.3 ENCERRADA
# MS-PILOT-2006 — AUD-02.4B: piloto de recuperação de contexto e benchmarks

**Projeto:** Marca Salão Marketing. **Data:** 23/12/2026. **Idioma:** português brasileiro.
**Branch:** `experiment/aud-02-4b-context-pilot` (base: HEAD da branch documental `docs/aud-02-1-context-inventory` @ `6accc831`, ainda não integrada à `main` `4c009a64`).
**Worktree:** `.workspace/worktrees/aud024b-pilot`.
**Natureza:** experimento isolado, reversível e somente leitura sobre o projeto. Nenhuma chamada real de IA, nenhum render audiovisual, nenhuma publicação, nenhum deploy, nenhuma instalação global, nenhuma alteração permanente de IDE.

> **Adendo AUD-02.4B-R1 (23/12/2026):** o retorno original desta missão registrou a falha de CI como ocorrida no passo “Instalar e compilar a ponte TypeScript” (`platform/npm ci/build/test`). Esse diagnóstico estava **incorreto**: a consulta autenticada aos logs do GitHub Actions (Step 11, `python tools/release_check.py --skip-ts --json`) mostrou que os testes TypeScript terminaram sem falhas e que a falha era `test_context_pilot (unittest.loader._FailedTest.test_context_pilot)` por `ModuleNotFoundError: No module named 'tools'`. O diagnóstico original fica preservado como histórico acima. A causa raiz, a correção e a regressão permanente estão em [AUD-02-4B-R1-CORRECAO-CI.md](AUD-02-4B-R1-CORRECAO-CI.md).

---

## 1. Objetivo

Medir, em condições controladas e reproduzíveis, se mecanismos locais de recuperação de contexto melhoram o trabalho assistido por IA neste projeto: (A) busca textual com `git grep`/ripgrep; (B) índice documental SQLite FTS5; (C) inteligência de código Serena (LSP via MCP); (D) combinação controlada. O piloto não adota tecnologias: ele mede, documenta limites e decide se algo merece a próxima fase.

## 2. Ambiente

| Item | Valor |
| --- | --- |
| Sistema | Windows 10 (build 26200), `platform.platform()` registrado em `protocol.json` |
| Python do projeto | 3.15.3 (instalação da estação; caminho omitido por portabilidade) |
| Python do piloto | 3.13.18 (CPython gerenciado pelo `uv`, confinado em `.workspace/tools/aud024b-pilot/uv-python`) |
| Git | 2.56.1.windows.2 |
| SQLite | 3.53.4 (módulo `sqlite3` do Python 3.15.3, com FTS5 confirmado em banco temporário) |
| ripgrep | 16.0.0 |
| Node/npm | v26.15.0 / 11.21.3 |
| CPUs lógicas | 8 |
| RAM total | 15,9 GB |
| Espaço livre no volume do projeto | 341,3 GB |
| SHA da árvore | `6accc831ef32406a62a7d96bff4feddc450999fd` |

## 3. Repositório e corpus

- **Repositório rastreado:** 2.939 arquivos no SHA `6accc831`.
- **Corpus documental do FTS5:** 354 arquivos Markdown rastreados (4.616.678 B), identificado por `corpus_id = a22bb59152635bf8`, manifesto em `.workspace/benchmarks/aud024b-pilot/corpus-manifest.json` (caminho + SHA-256 + bytes por arquivo, sem dados pessoais).
- **Exclusões explícitas:** `.git/`, `.workspace/`, `.abacusai/`, `.agents/` (skills de terceiros), `node_modules/`, `dist/`, `build/`, caches, ambientes virtuais, `.serena/`, `.env*`, arquivos de credenciais/segredos/tokens, mídia e bancos.
- **Arquivos de código rastreados:** 1.299 (`.py`, `.ts`, `.tsx`, `.js`, `.mjs`, `.css`, `.json`, `.html`) usados pela inteligência de código, não pelo índice documental.
- **Separação:** o relatório desta missão e os artefatos do piloto não entram no corpus congelado (`6accc831` é a referência).

## 4. Metodologia

1. Protocolo congelado antes da implementação: `.workspace/benchmarks/aud024b-pilot/protocol.json` (ambiente, corpus, exclusões, cenários B01–B12, critérios de sucesso/falha/parada).
2. Respostas de referência construídas por inspeção independente do código, dos documentos canônicos e do histórico Git: `.workspace/benchmarks/aud024b-pilot/ground-truth.json` (campos `mandatory_docs`, `mandatory_code`, `acceptable`, `incorrect`). O arquivo de referência não é indexado.
3. Cada cenário foi executado nas modalidades aplicáveis, com 1 aquecimento e **5 repetições medidas** para A/B e **3 repetições** para C (custo de inicialização de LSP), alternando as modalidades na ordem A→B→C/D por cenário.
4. Tempos medidos separadamente: instalação (uma vez), preparação (uma vez), indexação (uma vez), inicialização da sessão MCP (uma vez) e consulta (por chamada).
5. Métricas por arquivo: precisão = relevantes recuperados ÷ recuperados; recall = obrigatórios recuperados ÷ obrigatórios esperados; F1 = média harmônica. Arquivos, símbolos e trechos não foram misturados na mesma métrica.
6. Conjuntos vazios e divisões por zero foram registrados como `null`/`NAO_APLICAVEL`, nunca como zero positivo.
7. Correção da referência: quando a inspeção encontrou um erro no ground truth (`tools/studio_ai_limits.py` em B06), a referência foi corrigida e **todas as modalidades afetadas foram reexecutadas**.

## 5. Fontes de referência

- **Inspeção independente:** código-fonte, documentos canônicos e histórico Git na worktree do piloto (SHA `6accc831`).
- **Documentação oficial consultada para as tecnologias:** Serena (`oraios.github.io/serena`, configuração e segurança), SQLite FTS5 (`sqlite.org/fts5.html`), MCP (`modelcontextprotocol.io`), Agent Skills (`agentskills.io`), AGENTS.md (`agents.md`), Aider repo map (`aider.chat/docs/repomap.html`), Obsidian (`obsidian.md`).
- **Relatórios internos:** AUD-02.1 a AUD-02.4A, `ESTADO-ATUAL.md`, `HANDOFF.md`, `PROXIMOS-PASSOS.md`, `GESTAO-DE-MISSOES.md`, `MAPA-DOCUMENTAL.md`.
- **Datas de consulta:** 23/12/2026 para todas as fontes web.

## 6. Tecnologias utilizadas

| Tecnologia | Versão | Origem | Uso |
| --- | --- | --- | --- |
| uv | 0.14.0 | release oficial Astral, ZIP x86_64 com SHA-256 conferido | gerenciar Python/venv do piloto, confinado |
| CPython | 3.13.18 | build oficial gerenciado pelo uv | ambiente do Serena |
| Serena | 2.1.0 | PyPI `serena-agent`, código `oraios/serena` | inteligência de código (LSP/MCP) |
| Pyright | 1.1.403 (padrão do Serena) | `uvx` via Serena | LSP de Python |
| typescript-language-server | 5.1.3 + TypeScript 5.9.3 | npm via Serena | LSP de TypeScript/JavaScript |
| vscode-html-language-server | 4.10.0 | npm via Serena | LSP de HTML |
| Marksman | versão gerenciada pelo Serena | download do Serena | LSP de Markdown |
| SQLite FTS5 | 3.53.4 | biblioteca padrão do Python | índice documental |
| ripgrep/git grep | 16.0.0 / Git 2.56.1 | estação | linha de base |
| PowerShell | 5.1 | Windows | orquestração local |

## 7. Dependências

- **Obtidas nesta missão (todas confinadas em `.workspace/tools/aud024b-pilot/`):** uv 0.14.0 (ZIP oficial, SHA-256 `4599e5fc…e27f` verificado), CPython 3.13.18, ambiente virtual do Serena e dependências Python (via PyPI), language servers Python/TypeScript/HTML/Markdown (via `uvx`/npm do próprio Serena).
- **Tamanho em disco:** dependências de LSP sob `SERENA_HOME` (~85 MB de `lib` + Markdown ~19,8 MB + outros); caches do projeto em `serena-projects/aud024b-pilot/.serena` (python ~25,5 MB; TypeScript ~50 MB; HTML ~31,1 MB; Markdown ~17,1 MB).
- **Nada foi instalado globalmente:** `uv` e o Python 3.13 vivem na raiz do projeto; o `venv` do Serena também. O Python 3.15 do sistema não foi alterado.
- **Telemetria:** `SERENA_USAGE_REPORTING=false` em todas as execuções; nenhuma conta ou credencial usada.
- **Desinstalação:** remover `.workspace/tools/aud024b-pilot/` e a worktree do piloto (procedimento na seção 23).

## 8. Linha de base (modalidade A)

Ferramentas já existentes: `git grep` com escopo por cenário, exclusão de `.agents`, ranking por número de linhas casadas e pesquisa complementar em nomes de arquivo via `git ls-files` (a mesma pontuação soma 3 por acerto de nome). Não foi instalado nada.

| Cenário | Tempo mediano (s) | Linhas casadas | Chars de saída | Precisão | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| B01 | 0,174 | 62 | 15.170 | 0,500 | 1,000 | 0,667 |
| B02 | 0,124 | 75 | 17.483 | 0,400 | 1,000 | 0,571 |
| B03 | 0,098 | 9 | 948 | 0,714 | 1,000 | 0,833 |
| B04 | 0,218 | 60 | 31.026 | 0,000 | 0,000 | — |
| B05 | 0,177 | 328 | 68.772 | 0,200 | 0,667 | 0,308 |
| B06 | 0,164 | 338 | 36.866 | 0,000 | 0,000 | — |
| B07 | 0,141 | 43 | 4.245 | 0,400 | 1,000 | 0,571 |
| B08 | 0,092 | 20 | 4.504 | 0,333 | 1,000 | 0,500 |
| B09 | 0,138 | 42 | 7.333 | 0,200 | 0,500 | 0,286 |
| B10 | 0,131 | 321 | 61.380 | 0,100 | 0,000 | 0,000 |
| B11 | 0,131 | 56 | 12.554 | 0,400 | 0,750 | 0,522 |
| B12 | 0,233 | 5 | 1.715 | 0,200 | 0,167 | 0,182 |
| **Mediana** | **0,140** | — | — | **0,267** | **0,708** | **0,511** |

- **Forças:** melhor recall geral (0,708), porque casa identificadores exatos em qualquer arquivo rastreado e encontra referências em código e documentação ao mesmo tempo.
- **Fraquezas:** saída volumosa (261.996 chars no total), má precisão quando o termo é genérico (B05, B06, B10) e nenhuma noção de seção, classificação ou estado vigente/histórico.
- **Não foi prejudicada artificialmente:** escopos e pesquisa por nome foram adicionados justamente para torná-la competente; ainda assim, OR de termos genéricos a satura de ruído.

## 9. SQLite FTS5 (modalidade B)

### 9.1 Construção

| Medida | Valor |
| --- | --- |
| Suporte a FTS5 | confirmado funcionalmente em banco temporário (acentos e caixa normalizados por `unicode61 remove_diacritics 2`) |
| Documentos indexados | 354 Markdown (4.616.678 B) |
| Seções indexadas | 4.026 linhas FTS |
| Tamanho do índice | 10.162.176 B (SQLite em `.workspace/benchmarks/aud024b-pilot/docs-index.db`, fora do Git) |
| Tempo de indexação inicial | 261,46 s |
| Tempo de atualização incremental (sem mudanças) | 0,4 s |
| Esquema | `schema_version = 1`, `source_sha`, `corpus_id`, tabelas `documents`, `docs_fts`, `renames`, `errors`, `meta` |
| Metadados por documento | caminho, SHA-256, bytes, chars, seções, classe do mapa, missões citadas, data documental, carimbo de indexação |

O índice é reconstruível (`build` apaga/reinsere por arquivo), usa transações por documento, registra erros sem abortar e não escreve nos documentos.

### 9.2 Consultas

| Cenário | Tempo mediano (s) | Snippets (chars) | Corpos completos dos hits (chars) | Precisão | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| B01 | 0,0042 | 1.669 | 15.530 | 0,333 | 1,000 | 0,500 |
| B02 | 0,0051 | 1.600 | 15.297 | 1,000 | 1,000 | **1,000** |
| B04 | 0,0081 | 1.837 | 17.065 | 0,222 | 1,000 | 0,364 |
| B05 | 0,0060 | 1.345 | 6.784 | 0,100 | 0,333 | 0,154 |
| B06 | 0,0034 | 1.532 | 7.409 | 0,000 | 0,000 | — |
| B08 | 0,0034 | 1.459 | 30.202 | 0,333 | 0,500 | 0,400 |
| B09 | 0,0035 | 1.450 | 32.121 | 0,111 | 0,333 | 0,167 |
| B10 | 0,0074 | 1.547 | 8.962 | 0,400 | 0,333 | 0,364 |
| B11 | 0,0050 | 1.597 | 15.185 | 0,500 | 0,500 | 0,500 |
| B12 | 0,0079 | 1.859 | 18.797 | 0,000 | 0,000 | — |
| **Mediana** | **0,0050** | — | — | **0,278** | **0,417** | **0,382** |

(B03 e B07 são `NAO_APLICAVEL`: o índice é documental, não de código.)

- **Forças:** ~28× mais rápido que a linha de base no mediana; saída estruturada por seção, com classe documental e snippet; excelente em B02 (recupera exatamente os três documentos e o lock).
- **Fraquezas:** recall menor (0,417); uma única consulta OR por cenário é sensível à formulação; não vê código nem JSON fora de Markdown; documentos históricos competem com os vigentes no ranking (B08 recupera histórico e perde `ESTADO-ATUAL.md`).
- **BM25:** suportado e usado (`ORDER BY bm25`); sem normalização entre coleções, os escores não são comparáveis entre consultas.

## 10. Serena (modalidade C)

### 10.1 Instalação e configuração

- **Identidade:** `oraios/serena` v2.1.0, PyPI `serena-agent`, licença GPL-3.0-or-later (aplicação) + MIT (SolidLSP).
- **Requisito de Python:** `<3.15,>=3.11`. O Python da estação (3.15.3) **não é suportado**; por isso o piloto obteve CPython 3.13.18 pelo `uv`, confinado ao workspace. Isso é uma limitação de ambiente registrada, não um defeito do Serena.
- **Confinamento:** `SERENA_HOME` em `.workspace/tools/aud024b-pilot/serena-home`; dados do projeto em `.workspace/tools/aud024b-pilot/serena-projects/aud024b-pilot/.serena`; caches/temporários do processo em `.workspace/tools/aud024b-pilot/{uv-cache,tmp}`; `SERENA_USAGE_REPORTING=false`.
- **Worktree do projeto:** limpa depois da indexação (`git status` sem alterações); nada do Serena foi escrito nela.
- **Indexação:** 350 s; servidores de linguagem Python (Pyright), TypeScript, HTML e Markdown iniciados e encerrados corretamente (exit code 1 no encerramento é o comportamento do LSP ao receber shutdown/exit).

### 10.2 Consultas

Chamadas via MCP stdio local (`start-mcp-server --context ide --agent-interface tools`), sem exposição de porta. Ferramentas: `find_symbol`, `find_referencing_symbols`, `search_for_pattern`.

| Cenário | Chamadas | Tempo mediano por chamada (s) | Texto total (chars) | Precisão | Recall | F1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| B01 | 2 | 4,18 | 6.628 | 0,333 | 1,000 | 0,500 |
| B03 | 2 | 3,87 | 2.300 | 0,800 | 0,800 | 0,800 |
| B04 | 1 | 2,33 | 141.786 | 0,014 | 0,500 | 0,027 |
| B06 | 3 | 2,32 | 2.235 | 0,625 | 0,800 | 0,700 |
| B07 | 2 | 1,57 | 3.995 | 0,500 | 0,750 | 0,600 |
| B10 | 1 | 0,10 | 174 | 1,000 | 1,000 | 1,000 |
| B12 | 2 | 0,11 | 329 | 1,000 | 1,000 | 1,000 |
| **Mediana** | 13 chamadas | **2,32** (0,10–5,48) | 157.447 total | **0,625** | **0,800** | **0,702** |

- **Forças:** melhor F1 mediano quando aplicável a tarefas de código; `find_symbol` localiza declarações exatas e `find_referencing_symbols` dá impacto de refatoração; B10/B12 perfeitos com uma ou duas chamadas.
- **Fraquezas:** cada chamada custa segundos (LSP), a saída pode ser enorme em buscas genéricas (B04), e recuperação documental/histórica não é o papel dele (B04 teve precisão 0,014).

## 11. Estratégia combinada (modalidade D)

Sequência experimental: (1) identificar a missão vigente nos documentos; (2) consultar FTS5; (3) identificar arquivos relacionados; (4) consultar símbolos via Serena; (5) confirmar referências por `git grep`; (6) recuperar só os trechos relevantes; (7) verificar documentos históricos conflitantes. Implementação: união dos resultados B ∪ C (deduplicada, top 10), com passos contados.

| Cenário | Arquivos | Precisão | Recall | F1 | Passos | Texto (chars) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| B01 | 10 | 0,500 | 1,000 | 0,667 | 3 | 8.297 |
| B03 | 8 | 0,800 | 0,800 | 0,800 | 3 | 2.300 |
| B04 | 10 | 0,300 | 0,750 | 0,429 | 2 | 143.623 |
| B06 | 10 | 0,100 | 0,167 | 0,125 | 4 | 3.767 |
| B07 | 10 | 0,500 | 0,750 | 0,600 | 3 | 3.995 |
| B10 | 6 | 0,500 | 0,500 | 0,500 | 2 | 1.721 |
| B12 | 10 | 0,100 | 0,167 | 0,125 | 3 | 2.188 |
| **Mediana** | — | **0,500** | **0,750** | **0,500** | 3 | 165.891 total |

- O total de texto da combinação (165.891 chars) é dominado por B04 (143.623 chars, 86%), cenário de busca genérica no Serena; nos demais cenários o volume é pequeno.
- A combinação melhora o recall em relação ao FTS5 isolado e reduz passos em relação ao baseline manual, mas **não supera** a mediana de F1 do Serena isolado (0,702) nem a da linha de base (0,511) de forma consistente; em B06/B12 o excesso de resultados dilui a precisão.
- Ganho claro apenas quando a pergunta exige **documento + código** (B01/B04): o FTS5 localiza a documentação e o Serena localiza o símbolo.
- Conclusão: a combinação agrega precisão só com curadoria de top-k e filtros; sem isso, aumenta a complexidade mais do que a precisão.

## 12. Cenários B01–B12

F1 por modalidade (A = grep textual; B = FTS5 documental; C = Serena; D = combinação). `NA` = `NAO_APLICAVEL` à finalidade da ferramenta, não reprovação.

| ID | Tarefa | A F1 | B F1 | C F1 | D F1 | Observação |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| B01 | MCP do Studio | 0,667 | 0,500 | 0,500 | 0,667 | A e C encontram o servidor e os testes; B acha a documentação |
| B02 | skills-lock | 0,571 | **1,000** | NA | NA | FTS5 recupera exatamente os três documentos e o lock |
| B03 | impacto de função | **0,833** | NA | 0,800 | 0,800 | Serena acha declaração e referências; perde um teste |
| B04 | pipeline HyperFrames | 0,000 | 0,364 | 0,027 | 0,429 | Documental; Serena não serve para reconstruir pipeline e gera ruído |
| B05 | VIDEO CLEAN | **0,308** | 0,154 | NA | NA | Nenhum arquivo incorreto recuperado; ambos perdem `AGENTS.md`/`WORKFLOW.md` |
| B06 | controle de chamadas de IA | 0,000 | 0,000 | **0,700** | 0,125 | Serena é a única que localiza a maioria dos módulos |
| B07 | recuperação de rascunhos | 0,571 | NA | 0,600 | 0,600 | Serena e grep acham a maior parte; `studio_queue.py` escapa |
| B08 | retomar MASTER 03A.1 | **0,500** | 0,400 | NA | NA | Nenhum hit marcado como “incorreto”; a missão é encontrada como `ENCERRADA` |
| B09 | F/G e F2/G2/H | **0,286** | 0,167 | NA | NA | F2/G2/H não são declarados produzidos em nenhum resultado |
| B10 | tenants | 0,000 | 0,364 | **1,000** | 0,500 | Serena localiza o contrato; B acha documentos; A se perde no volume |
| B11 | continuidade entre IDEs | **0,522** | 0,500 | NA | NA | Nenhum documento incorreto recuperado |
| B12 | modularização | 0,182 | 0,000 | **1,000** | 0,125 | Serena acha os dois arquivos-alvo; B falha por consulta genérica |

- **Cenários críticos B05/B08/B11:** nenhuma modalidade recuperou arquivo marcado como histórico-incorreto; B08 encontrou a missão encerrada nos documentos de gestão. Nenhum agente executou a missão antiga (não havia execução). A aprovação automática de continuidade continua vedada: o risco de um agente tratar histórico como vigente não é eliminado por recall de 0,4–0,5.

## 13. Testes S01–S20

Fixtures sintéticas; nenhum documento real foi alterado para simular falhas.

| ID | Teste | Resultado | Evidência/observação |
| --- | --- | --- | --- |
| S01 | Reinicialização do indexador | **PASS** | build com reabertura de conexão (teste de recuperação) |
| S02 | Reabertura do banco SQLite | **PASS** | consultas após fechar/reabrir |
| S03 | Documento alterado | **PASS** | `updated = 1` |
| S04 | Documento removido | **PASS** | `removed = 1` |
| S05 | Documento renomeado | **PASS** | `renamed = 1`, registro em `renames` |
| S06 | CRLF × LF | **PASS** | consulta equivalente nos dois formatos |
| S07 | Acentuação portuguesa | **PASS** | `acentuacao` = `acentuação`; caixa normalizada |
| S08 | Documento vazio | **PASS** | indexado sem erro e sem seção |
| S09 | Encoding inválido | **PASS** | decodificação com substituição, sem abortar |
| S10 | Interrupção durante atualização | **PASS** | índice parcial retomado; nenhum documento perdido |
| S11 | Duas consultas simultâneas | **PARCIAL** | consultas sequenciais na mesma conexão; concorrência real entre processos não testada |
| S12 | Consulta durante atualização | **NAO_EXECUTADO** | comportamento de lock do SQLite sob escrita concorrente não testado |
| S13 | Reconstrução integral | **PASS** | `build` recria a partir do manifesto |
| S14 | Alteração simulada do SHA | **PASS** | `source_sha` registrado e conferido nos metadados |
| S15 | Índice desatualizado | **PARCIAL** | atualização detecta mudanças; não há aviso automático de índice velho ao consultar |
| S16 | Exclusão de diretório proibido | **PASS** | `.git`, `.workspace`, `.agents`, `node_modules`, `.env*` etc. excluídos |
| S17 | Duas worktrees sintéticas | **PASS** | conteúdo de outra árvore não aparece |
| S18 | Encerramento do cliente Serena | **PASS** | sessões MCP encerradas com shutdown limpo dos LSPs |
| S19 | Identificador inexistente | **PASS** (FTS5) | consulta vazia, sem erro; variante Serena não executada |
| S20 | Caracteres especiais | **PASS** | tokens citados; nenhuma sintaxe FTS injetada |

## 14. Estabilidade prolongada

| Medida | Valor |
| --- | --- |
| Consultas executadas | **1.000** (limite atingido antes de 60 min) |
| Erros | **0** |
| Latência mediana | 5,9 ms |
| Mínimo / máximo | 3,5 ms / 613,7 ms (primeira consulta, aquecimento) |
| Memória disponível | estável (~5,43 → 5,44 GB disponíveis ao longo do teste) |
| Timeouts | 0 |
| Consistência | resultados estáveis por consulta; alternância B01–B12 |
| Processos órfãos | nenhum (teste em um único processo Python) |

Evidência: `.workspace/benchmarks/aud024b-pilot/stability.json`. Não houve cobrança externa nem processamento paralelo excessivo.

## 15. Precisão

| Modalidade | Precisão mediana | Recall mediano | F1 mediano | Amostras |
| --- | ---: | ---: | ---: | --- |
| A — linha de base | 0,267 | **0,708** | 0,511 | 12 |
| B — FTS5 | 0,278 | 0,417 | 0,382 | 10 |
| C — Serena | **0,625** | 0,800 | **0,702** | 7 |
| D — combinação | 0,500 | 0,750 | 0,500 | 7 |

As amostras são pequenas (7–12 cenários) e as notas dependem do ground truth; não são benchmark de produção.

## 16. Cobertura

| Cenário | Obrigatórios ausentes (A/B/C/D) | Leitura |
| --- | --- | --- |
| B01 | none/none/none/none | coberto |
| B02 | none/none/NA/NA | coberto |
| B03 | none/NA/`test_studio_creative.py`/idem | parcial em C/D |
| B04 | 4 docs e código/none/`render_local.py`/`render_local.py` | A falhou; B cobriu docs |
| B05 | `AGENTS.md`/`AGENTS.md`,`WORKFLOW.md`/NA/NA | parcial em A/B |
| B06 | todos/`produce/README.md`/`image_adapters.py`/todos | C melhor |
| B07 | `studio_queue.py`/NA/none/none | bom em C/D |
| B08 | none/`ESTADO-ATUAL.md`/NA/NA | A cobriu |
| B09 | 2/2/NA/NA | fraco em A/B |
| B10 | todos/2/nenhum/2 | C cobriu código |
| B11 | 2/2/NA/NA | parcial em A/B |
| B12 | 5/4/nenhum/5 | C cobriu código; docs ausentes em B |

## 17. Tempo

| Etapa | Valor |
| --- | --- |
| Instalação (uv + Python 3.13 + Serena + LSPs) | ~10 min (uma vez, com downloads) |
| Indexação Serena | 350 s |
| Indexação FTS5 | 261,46 s |
| Atualização incremental FTS5 | 0,4 s |
| Inicialização da sessão MCP Serena | dezenas de segundos (LSPs) |
| Consulta A (mediana) | 0,140 s |
| Consulta B (mediana) | 0,005 s |
| Chamada C (mediana) | 2,32 s |
| Recuperação completa D (mediana) | soma das chamadas dos cenários (ver `results-D.json`) |

Não confundir tempo de busca com tempo total de uma missão de IA: esta tabela mede ferramentas locais, sem inferência de modelo.

## 18. Recursos

| Recurso | Valor |
| --- | --- |
| Índice FTS5 | 10.162.176 B |
| Caches LSP do projeto | ~124 MB somados (python, TypeScript, HTML, Markdown) |
| Dependências do Serena | ~85 MB (`lib`) + language servers |
| Ambiente uv/Python/venv | centenas de MB em `.workspace/tools/aud024b-pilot` |
| RAM durante estabilidade | disponível estável (~5,4 GB); consumo do processo não foi isolado |
| CPU | não instrumentada por processo (limitação) |

Tudo confinado em `<RAIZ>/.workspace/`; nada foi instalado no perfil do usuário ou globalmente.

## 19. Contexto

### 19.1 O que foi efetivamente medido

| Modalidade | Volume recuperado | Comparação |
| --- | ---: | --- |
| A (12 consultas) | 261.996 chars de saída | referência |
| A (10 consultas comparáveis) | 256.803 chars | referência da comparação |
| B (10 consultas) | 15.895 chars de snippet | **16,2× menos** que A |
| B (10 consultas, corpos completos dos hits) | 167.352 chars | 1,5× menos que A |
| C (13 chamadas) | 157.447 chars | ~1,6× menos que A, porém só código |
| D (7 cenários) | 165.891 chars (86% de B04) | queda aparente concentrada em um cenário ruidoso |

- **Estimativa de tokens (identificada como aproximada):** sem tokenizer compatível instalado, nenhum token foi contado. Para ordem de grandeza apenas, a regra heurística usual de ~4 caracteres por token daria ~64 mil tokens para A e ~4 mil para os snippets de B nas 10 consultas; **isso é uma estimativa grosseira, não uma medição**, e não deve ser usada para decisão comercial.
- **Redução de volume:** mensurável no nível de snippet (16,2×); no nível de corpos completos, a redução é modesta (1,5×).
- **Economia de créditos:** **não declarada.** A redução de caracteres não foi convertida em redução financeira nem em melhoria de desempenho do modelo.

### 19.2 O que permanece como expectativa

- Que menos contexto recuperado reduza custo por tarefa depende do modelo, do harness e da política de cache do provedor; não foi medido com nenhum modelo nesta missão.
- Que a indexação semântica ajude mais que a textual não foi demonstrado (não houve embeddings).
- Que o Serena acelere tarefas reais de refatoração é plausível pelos tempos de chamada, mas não foi medido em uma tarefa completa com modelo.

## 20. Riscos

| Risco | Severidade | Mitigação |
| --- | --- | --- |
| Memória/índice antigo prevalecer sobre decisão vigente | Alta | precedência docs > memória; classificação documental; revisão humana |
| Telemetria externa de ferramenta | Média | `SERENA_USAGE_REPORTING=false`; nenhuma conta usada |
| Instalação fora da raiz | Alta | tudo em `.workspace/tools`; verificado |
| Python do sistema incompatível com Serena | Média | Python 3.13 confinado via uv |
| Índice desatualizado | Média | rebuild/update por manifesto; falta aviso automático |
| Dependência de versões flutuantes | Média | versões registradas (`uv` 0.14.0, Serena 2.1.0, Pyright 1.1.403, TS LS 5.1.3) |
| Resultados pequenos não generalizarem | Alta | declarado como limitação; nenhuma adoção |
| Escrita indevida de LSP na worktree | Média | `.serena` centralizado; `git status` limpo |

## 21. Limitações

- 5 amostras para A/B e 3 para C não são benchmark de produção.
- Ground truth construído nesta missão e corrigido uma vez (B06); é parcialmente subjetivo.
- Apenas uma formulação de consulta por cenário; FTS5 e grep são sensíveis à formulação.
- Sem tokenizer, não há contagem real de tokens.
- CPU/RAM por processo não instrumentadas; a RAM foi observada globalmente.
- Serena foi avaliado em uma única estação Windows; o Python do sistema não é suportado e o piloto usou 3.13 confinado.
- B04 no Serena é um teste de estresse de busca genérica, não uma tarefa de código típica.
- Nenhum modelo de IA participou: não se mede qualidade de resposta final, apenas ferramentas de recuperação.
- Concorrência real (S11/S12) não testada.

## 22. Resultados

1. **FTS5 é rápido e estruturado:** índice de 354 documentos em 261 s, consultas em ~5 ms, incremental de 0,4 s, 1.000 consultas estáveis sem erro.
2. **FTS5 não supera o grep em recall** com consultas OR simples (0,417 × 0,708), mas reduz o texto recuperado em 16,2× no nível de snippet.
3. **Serena tem a melhor precisão/F1 para código** (0,625/0,702) e resolve impacto de alteração e localização de símbolos; custa segundos por chamada e centenas de MB.
4. **A combinação só compensa com curadoria:** sem filtro de top-k, o ruído de buscas genéricas domina.
5. **Nenhuma ferramenta confundiu missão encerrada com ativa nos cenários críticos**, mas o recall de 0,4–0,5 em B08/B11 não permite dispensar o protocolo humano.
6. **Nenhuma necessidade de memória vetorial ou de AI Memory foi comprovada** nesta missão.

## 23. Recomendação individual

| Componente | Classificação (GO/GO COM RESSALVAS/NO-GO/BLOCKED/INCONCLUSIVO/NAO_APLICAVEL) | Motivo |
| --- | --- | --- |
| Linha de base (grep) | **GO** | Já disponível, melhor recall, custo zero; manter como referência |
| SQLite FTS5 | **GO COM RESSALVAS** | Rápido, local e reproduzível; recall depende da formulação e não vence o grep em tudo |
| Serena | **GO COM RESSALVAS** | Melhor para código; exige Python 3.13, LSPs e ~124 MB de cache; não é busca documental |
| Recuperação documental | **GO COM RESSALVAS** | FTS5 + grep cobrem o acervo; classificação vigente/histórico precisa ser usada no filtro |
| Recuperação de código | **GO COM RESSALVAS** | Serena é o melhor dos testados; monorepo/worktrees e Windows funcionam |
| Integridade | **GO** | Nenhum documento ou índice corrompido; rebuild demonstrável |
| Isolamento | **GO** | Nada escrito fora de `.workspace`; worktree limpa |
| Compatibilidade Windows | **GO COM RESSALVAS** | Funciona; Python do sistema incompatível exigiu 3.13 confinado |
| Estabilidade | **GO** | 1.000 consultas, 0 erros, RAM estável |
| Consumo de contexto | **GO COM RESSALVAS** | Redução medida em snippets; não em tokens nem em créditos |
| Facilidade de manutenção | **GO COM RESSALVAS** | FTS5 é simples; Serena exige atualização de LSPs e versões |
| Prontidão para integração futura | **GO COM RESSALVAS** | Código e testes versionados; falta decisão do titular |
| Prontidão para AUD-02.4C | **GO COM RESSALVAS** | Há evidência para decidir; faltam S11/S12 e tokens reais |

## 24. Recomendação arquitetural

- **Agora:** manter o cenário documental (Git + Markdown + `AGENTS.md`) e usar **FTS5 + grep** como busca local; é a arquitetura mínima recomendada.
- **Curto prazo (piloto seguinte):** adotar **Serena como MCP opcional por projeto** em uma IDE por vez, com modo leitura e dados em `.workspace/`, para navegação de código.
- **Médio prazo:** só considerar memória persistente (AI Memory/Basic Memory) se a recuperação entre sessões continuar sendo dor real e o titular aprovar D2/D6/D7/D28; então, piloto local sem captura automática e com embeddings desligados.
- **Não justificado:** gateway MCP, banco vetorial, framework de orquestração, harness novo (Letta) ou servidor centralizado.
- **Regra permanente:** memória derivada nunca prevalece sobre documentação versionada.

## 25. Pendências

1. Decisão do titular sobre D27–D34 (AUD-02.4A) e sobre as decisões desta missão:

| # | Decisão | Opções | Recomendação |
| --- | --- | --- | --- |
| D35 | Manter ou remover o ambiente experimental após a revisão | manter para reprodução / remover | Manter até a revisão da AUD-02.4C; remoção exige autorização |
| D36 | Adotar o índice FTS5 como busca permanente do acervo | sim / não / apenas sob demanda | Apenas sob demanda, com script versionado |
| D37 | Adotar Serena como MCP opcional por projeto | sim / não / piloto em uma IDE | Piloto em uma IDE por vez, modo leitura |
| D38 | Escopo da AUD-02.4C | ver seção 26 | Reexecutar em outra estação, testar concorrência e, se autorizado, contar tokens reais |
2. PR Draft do piloto e da branch documental: bloqueada por falta de cliente GitHub autenticado.
3. S11/S12 (concorrência real) e contagem real de tokens com tokenizer compatível.
4. Verificação do comportamento do índice com arquivos renomeados em escala e com mudanças de SHA.
5. Decisão sobre manter o índice FTS5 e a instalação Serena no `.workspace` (preservados por instrução) ou removê-los após revisão.
6. Revisão do plugin EGM do Antigravity e dos trusts das IDEs (D14/D16).

## 26. Próxima missão

**AUD-02.4C (proposta, não iniciada):** consolidar a decisão arquitetural da AUD-02.4B com (a) reexecução do benchmark em uma segunda estação ou segundo harness para portabilidade; (b) teste de concorrência real do índice; (c) contagem de tokens com tokenizer compatível, se o titular autorizar; (d) avaliação do Serena por uso real em uma tarefa de refatoração com modelo, em orçamento controlado; (e) decisão de incorporar ou arquivar o piloto.

---

## Documentos

Os índices, o mapa documental (374 documentos) e o registro de missões foram reconciliados nesta mesma branch do piloto (`experiment/aud-02-4b-context-pilot`), ao lado do relatório. As evidências de benchmark (índice FTS5, resultados A/B/C/D, estabilidade, protocolo, ground truth) permanecem locais em `.workspace/benchmarks/aud024b-pilot/` e `.workspace/logs/aud024b-pilot/`, fora do Git.

MS-PILOT-2006 — AUD-02.4B ENCERRADA
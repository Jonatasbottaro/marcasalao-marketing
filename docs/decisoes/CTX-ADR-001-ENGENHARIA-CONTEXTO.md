# CTX-ADR-001 — Arquitetura de engenharia de contexto e continuidade entre IDEs

**Projeto:** Marca Salão Marketing. **Data:** 24/12/2026. **Idioma:** português brasileiro.
**Missão:** `MS-ARCH-CONTEXT-2008 / AUD-02.4C`. **Estado:** `PROPOSTA_PARA_APROVACAO`.
**Branch:** `experiment/aud-02-4b-context-pilot` (não integrada à `main`; nenhuma aprovação definitiva).

> Esta ADR consolida AUD-01, AUD-01.5, AUD-02.1, AUD-02.2, AUD-02.3, AUD-02.3R, AUD-02.4A,
> AUD-02.4B, AUD-02.4B-R1 e as provas complementares da AUD-02.4C. **Não altera produção,
> presets, HTMLs, tenants, credenciais nem configurações permanentes de IDEs.**
> Matriz de decisões: [DECISOES-CONTEXTO.md](../engenharia-contexto/DECISOES-CONTEXTO.md);
> relatório central: [AUD-02-4C-ARQUITETURA.md](../engenharia-contexto/AUD-02-4C-ARQUITETURA.md).

## 1. Contexto e problema

O projeto opera em múltiplas estações, IDEs e worktrees, com documentação extensa (375 documentos classificados na base AUD-02.4B-R1) e trabalho local não integrado. Sem uma arquitetura mínima explícita, cada sessão tende a (a) reler documentação demais, (b) confundir histórico com regra vigente, (c) reabrir missões encerradas, (d) duplicar ferramentas opcionais ou (e) instalar infraestrutura sem necessidade comprovada.

As auditorias AUD-02.1 a AUD-02.4B-R1 demonstraram que Git + documentação canônica resolvem a continuidade essencial, que o acesso autenticado ao GitHub é o único bloqueio operacional recorrente para PR Draft/CI e que nenhuma necessidade de AI Memory, banco vetorial, modelos locais ou framework de múltiplos agentes foi comprovada.

## 2. Decisão proposta

Adotar como **arquitetura mínima recomendada (sujeita à aprovação do titular)**:

1. **Fonte oficial única:** Git + documentação versionada (`AGENTS.md`, `WORKFLOW.md`, `docs/README.md`, protocolo de continuidade, estado atual, handoff, próximos passos, gestão de missões, mapa documental).
2. **Recuperação TIPO A determinística** a partir de Git + documentos obrigatórios, sem ranking textual e sem base paralela permanente (`tools/experiments/context_pilot/continuity.py`).
3. **Recuperação TIPO B sob demanda**, com `git grep`/ripgrep + SQLite FTS5 local (`tools/experiments/context_pilot/{indexer,retrieval}.py`), índice reconstruível fora do Git e nunca fonte de verdade.
4. **Serena opcional por projeto**, modo leitura, consulta progressiva com limites explícitos; **não** requisito de inicialização.
5. **Orçamento por perfil S/M/L/XL** medido em caracteres/bytes/tokens `cl100k_base`, sem alterar limites de IDE ou modelo e sem reduzir contexto obrigatório.
6. **Nenhuma instalação adicional** de AI Memory, banco vetorial, embeddings/tokenizers externos, gateway MCP, framework de agentes ou site documental.

### Rejeições explícitas (NO-GO por evidência)

| Componente | Classificação | Base |
| --- | --- | --- |
| AI Memory / Basic Memory | ADIADA / NO-GO agora | D2/D28; nenhuma dor de recuperação não resolvida por Git + FTS5 |
| Banco vetorial / embeddings | NO-GO | D6/D31; nenhum problema semântico demonstrado; risco de download/modelo externo |
| Gateway MCP centralizado | NO-GO | AUD-02.4A CEN-F; complexidade sem benefício |
| Framework de orquestração | NO-GO agora | D32; subagentes nativos + Git + docs bastam |
| Modelos locais / tokenizers novos | NO-GO | Nenhum download autorizado; `tiktoken` pré-existente reutilizado offline |
| Integração automática em IDEs | NO-GO nesta missão | D24/D37; nenhuma configuração de IDE alterada |

## 3. Camadas arquiteturais

Para cada camada: responsabilidade, fonte oficial, entradas, saídas, dependências, limites, alternativa mínima, funcionamento degradado, recuperação e reversibilidade.

### Camada 1 — Identidade
- **Responsabilidade:** fixar projeto, repositório, tenant, branch, worktree, SHA, missão e identificador de execução.
- **Fonte oficial:** `git rev-parse`, `git worktree list`, `AGENTS.md`, `GESTAO-DE-MISSOES.md`.
- **Entradas:** checkout da estação, pedido atual do titular, `<RAIZ>` resolvido.
- **Saídas:** `git` estruturado de `continuity.build_context` (`repository`, `branch`, `head`, `worktree`, `missionId`).
- **Dependências:** nenhuma externa; Git instalado.
- **Limites:** não gravar caminho absoluto de máquina em documento versionado; não presumir `origin/main` atualizado sem `fetch`.
- **Alternativa mínima:** comandos Git manuais do protocolo de 12 passos.
- **Funcionamento degradado:** sem remote ou sem `fetch`, declarar base local e não afirmar estado remoto.
- **Recuperação:** reexecutar resolução de `<RAIZ>` e conferir HEAD/branch/worktree.
- **Reversibilidade:** total (somente leitura).

### Camada 2 — Governança
- **Responsabilidade:** precedência da informação, protocolo de retomada, gestão de missões, ADRs e decisões.
- **Fonte oficial:** `AGENTS.md`, `WORKFLOW.md`, `docs/contexto/CONTINUIDADE-ENTRE-IDES.md`, `docs/governanca/{DOCUMENTACAO,MAPA-DOCUMENTAL,GESTAO-DE-MISSOES,CI-E-PRS}.md`, `docs/decisoes/`, `docs/engenharia-contexto/DECISOES-CONTEXTO.md`.
- **Entradas:** documentos canônicos, pedido atual, registro de missões.
- **Saídas:** `missionStatus`, `applicableRestrictions`, `pendingDecisions`, `allowedNextActions`, `warnings`.
- **Dependências:** Camada 1.
- **Limites:** nenhum documento recuperado amplia escopo; histórico nunca autoriza; proposta nunca é aprovação.
- **Alternativa mínima:** leitura sequencial dos documentos obrigatórios e validador `tools/validate_docs.py`.
- **Funcionamento degradado:** documento obrigatório ausente ou contraditório → `warnings` explícito e nenhuma ação autorizada inferida.
- **Recuperação:** corrigir documento canônico na mesma entrega ou registrar divergência em `PROXIMOS-PASSOS.md`.
- **Reversibilidade:** alta (documentação versionada).

### Camada 3 — Recuperação documental
- **Responsabilidade:** localizar documentos, seções e decisões pertinentes com precedência de fontes vigentes.
- **Fonte oficial:** corpus versionado; classificação do Apêndice A do `MAPA-DOCUMENTAL.md`.
- **Entradas:** consulta em linguagem natural ou identificadores; perfil de orçamento.
- **Saídas:** até N documentos distintos, com snippet, seção, classe, `doc_date`, `sha256`, pontuação e explicação (`stages`, `truncated`, `how_to_expand`).
- **Dependências:** Camadas 1 e 2; SQLite 3 com FTS5.
- **Limites:** índice fora do Git, reconstruível, somente consulta `mode=ro`; não indexa `.git`, `.workspace`, `.abacusai`, `.agents`, credenciais nem mídia; não é fonte oficial; índice velho detectado por `source_sha`.
- **Alternativa mínima:** `git grep`/ripgrep com escopo e `git ls-files`.
- **Funcionamento degradado:** sem índice ou com `source_sha` divergente → avisar e usar grep direto; histórico continua recuperável em consultas explícitas de histórico.
- **Recuperação:** `build_cmd` com manifesto congelado; `PRAGMA integrity_check` e `docs_fts('integrity-check')`.
- **Reversibilidade:** total (remover `.db` local; nenhum documento modificado).

### Camada 4 — Inteligência de código
- **Responsabilidade:** localizar símbolos, declarações, referências e impacto de alteração em Python/TS/JS/HTML.
- **Fonte oficial:** código-fonte versionado; `tools/studio_mcp_server.py` (MCP opcional do Studio, finalidade distinta).
- **Entradas:** símbolo, padrão com filtro de caminho, perfil S/M/L/XL.
- **Saídas:** assinaturas, referências e trechos limitados com relatório de truncamento.
- **Dependências:** Camada 1; opcionalmente Serena 2.1.0 + Python 3.13 confinado + LSPs.
- **Limites:** modo leitura; consulta progressiva obrigatória (etapa 1 símbolos/assinaturas, etapa 2 trechos limitados, etapa 3 expansão justificada); nunca `search_for_pattern` amplo sem filtro; `SERENA_USAGE_REPORTING=false`.
- **Alternativa mínima:** `git grep`, `rg`, leitura direta e testes dirigidos.
- **Funcionamento degradado:** sem Serena, Git + leitura direta resolvem a maioria das tarefas; declarar limitação.
- **Recuperação:** encerrar cliente MCP e LSPs limpo; reconstruir caches apenas em `.workspace/`.
- **Reversibilidade:** total (nada escrito na worktree; desinstalação local).

### Camada 5 — Execução de agentes
- **Responsabilidade:** selecionar skills, ferramentas nativas, MCPs e subagentes conforme a tarefa.
- **Fonte oficial:** `skills-lock.json` (9 entradas íntegras), inventário classificado de skills, `AGENTS.md`, EGM versionado `0.1.1`.
- **Entradas:** tipo de tarefa, permissões do pedido atual, matriz de roteamento (§4).
- **Saídas:** plano de execução, evidências e relatório.
- **Dependências:** Camadas 1–4; subagentes nativos da IDE.
- **Limites:** nenhuma skill ou lock alterado nesta proposta; nenhum MCP ativado permanentemente; EGM opcional e isolado por subagente quando usado; plugin `unmatched` do Antigravity sem decisão.
- **Alternativa mínima:** ferramentas nativas (ler/editar/grep/testes) sem skills externas.
- **Funcionamento degradado:** ausência de skills ou EGM não impede execução.
- **Recuperação:** registrar bloqueio e continuar por via nativa.
- **Reversibilidade:** alta (nenhuma alteração permanente).

### Camada 6 — Controle operacional
- **Responsabilidade:** permissionamento, isolamento por raiz/worktree/tenant, orçamentos, controle de chamadas e recuperação pós-falha.
- **Fonte oficial:** `AGENTS.md` (armazenamento na raiz, portabilidade, VIDEO CLEAN, isolamento), `tools/run_tests.py`, `tools/release_check.py`.
- **Entradas:** escopo autorizado, espaço em disco, perfil S/M/L/XL, `failureDetails`.
- **Saídas:** verificações de raiz, limites de saída, sanitização, diagnóstico estruturado, evidências em `.workspace/`.
- **Dependências:** Camada 1.
- **Limites:** nenhuma escrita fora de `<RAIZ>`; variáveis temporárias somente por processo; sem merge, force-push, deploy, publicação, IA externa ou credenciais.
- **Alternativa mínima:** checklist manual de `CONTINUIDADE-ENTRE-IDES.md` §2.
- **Funcionamento degradado:** ferramenta que exige caminho externo → registrar `BLOCKED` e prosseguir independentemente.
- **Recuperação:** `failureDetails` sanitizado, replay do comando, reconstrução de índice sintético.
- **Reversibilidade:** alta; arquivos temporários removidos ao final.

### Camada 7 — Qualidade
- **Responsabilidade:** testes, revisão independente, CI, integridade e handoff.
- **Fonte oficial:** `tools/validate_docs.py`, `tools/run_tests.py`, `tools/release_check.py`, `.github/workflows/`, `docs/governanca/CI-E-PRS.md`.
- **Entradas:** diff, documentação, índices sintéticos, suítes dirigidas/smoke/fast.
- **Saídas:** relatórios JSON, `git diff --check`, verificação de classificação `FAST_MODULES`, CI por SHA exato.
- **Dependências:** Camadas 1–6; build da `platform` para suítes amplas locais (vide G20).
- **Limites:** não remover testes, não criar skips para ocultar falha, não alterar workflows nem proteções; não confundir `push` com `pull_request`.
- **Alternativa mínima:** `validate_docs.py` + `unittest` dirigido + `git diff --check`.
- **Funcionamento degradado:** sem build da platform, executar apenas testes puros e declarar suítes amplas `NAO_EXECUTADO`.
- **Recuperação:** reproduzir falha local, corrigir com regressão, revalidar e monitorar novo SHA.
- **Reversibilidade:** alta.

## 4. Matriz operacional de roteamento de contexto (proposta, não ativada em IDEs)

| Tarefa | Obrigatório | Opcional | Desnecessário | Documentos mínimos | Permissões | Critério de conclusão | Fallback |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Atualização documental | Retomada TIPO A; FTS5/grep; `validate_docs.py` | Perfil S | Serena, vetores, IA externa | `AGENTS.md`, `docs/README.md`, `MAPA-DOCUMENTAL.md`, `ESTADO-ATUAL.md`, `HANDOFF.md`, `PROXIMOS-PASSOS.md`, `GESTAO-DE-MISSOES.md` | Leitura + edição documental | Links e classificação válidos; `git diff --check` | Leitura sequencial + validador |
| Correção Python | Retomada TIPO A; `git grep`; `unittest` dirigido | Serena (símbolos/referências) | Vetores, gateway MCP, TTS | `AGENTS.md`, `CONTINUIDADE-ENTRE-IDES.md`, arquivo-alvo e teste | Leitura + edição local + teste | Teste dirigido verde; diff revisado | `rg`/`git grep` + leitura direta |
| Correção TypeScript | Retomada TIPO A; `git grep`; testes; build quando aplicável | Serena/TS LS | Vetores, IA externa | `AGENTS.md`, `CI-E-PRS.md`, arquivo-alvo | Leitura + edição local + build se necessário | Build/testes verdes | Leitura direta + `npm run build` |
| Auditoria de arquitetura | Retomada TIPO A; mapa de módulos; FTS5; análise independente | Serena progressivo; EGM isolado | Vetores, framework de agentes | Relatórios AUD-02.x, `DECISOES-CONTEXTO.md`, ADR | Somente leitura + documentação | Evidências pareadas e limitações declaradas | Git + docs + grep |
| Revisão de PR | `git diff`; `git log`; testes; CI | EGM quando pertinente | Instalação de CLI sem autorização | `CI-E-PRS.md`, `GESTAO-DE-MISSOES.md` | Leitura; PR Draft se via autenticada | SHA/CI conferidos; sem merge | Branch + push + revisão humana |
| Produção audiovisual | Retomada TIPO A; docs da marca; tenant; preset; pipeline | FTS5 | Serena para mídia; render local se não autorizado | `AGENTS.md`, `WORKFLOW.md`, `MKT-VIDEO-002`, `frame.md`, briefing | Conforme autorização; VIDEO CLEAN | Vídeo sem áudio + narração TXT + verificações | Documentar bloqueio; não renderizar |

## 5. Padrão mínimo para futuras IDEs (proposta)

Ao abrir o projeto, uma IDE nova deverá executar, em ordem:

1. `git rev-parse --show-toplevel` e adotar o retorno como `<RAIZ>`; recusar qualquer caminho fora dela.
2. Verificar `git status --short --branch`, `git rev-parse HEAD`, `main`, `origin/main`, `git worktree list --porcelain` e operações pendentes.
3. Identificar missão vigente e Estado da missão em `GESTAO-DE-MISSOES.md`; **não** inferir autorização de histórico, briefing ou handoff recuperado.
4. Ler núcleo obrigatório: `AGENTS.md` → `WORKFLOW.md` → `docs/README.md` → `CONTINUIDADE-ENTRE-IDES.md` → topo de `ESTADO-ATUAL.md`, `HANDOFF.md`, `PROXIMOS-PASSOS.md` (parar em `<!-- FIM-DO-ESTADO-VIGENTE -->` quando presente).
5. Recuperar TIPO A determinístico (`continuity.build_context`), com `sourceDocuments`, `applicableRestrictions`, `pendingDecisions`, `allowedNextActions`, `warnings`.
6. Selecionar perfil S/M/L/XL conforme a tarefa e recuperar TIPO B somente o necessário; sinalizar truncamento e índice obsoleto.
7. Confirmar escopo com o pedido atual do titular; executar somente o autorizado; validar; atualizar handoff e documentação canônica na mesma entrega.

**Redução de leitura inicial:** o núcleo obrigatório é fixo e pequeno (12 documentos verificados por `continuity.py`, com `sourceDocuments` e SHA por documento), em vez de carregar centenas de relatórios. Documentação técnica, histórico e código entram por recuperação TIPO B sob demanda. **Fallback manual:** se o módulo experimental não estiver disponível, executar os 12 passos de `CONTINUIDADE-ENTRE-IDES.md` §2 integralmente.

## 6. Orçamentos experimentais S/M/L/XL

Derivados de medições locais (`cl100k_base`, 100.277 vocab):
- Mediana FTS5 antes: ~1.950 chars / ~700 tokens (10 linhas de seção, com 53 linhas duplicadas em 18 consultas).
- Mediana FTS5 depois: ~2.100 chars / ~740 tokens (10 documentos distintos, 0 duplicatas, recall mediano 1,000).
- Linha de base A: 585.146 chars em 20 consultas (snippets/texto integral de grep); 2.913 tokens apenas nos caminhos recuperados.
- Pior caso documentado: B04/Serena sem filtro = 141.786 chars em 142 arquivos; estratégia progressiva limita a 12 arquivos / ~12.000 chars estimados, com `partial=true`.

| Perfil | Documentos | Arquivos de código | Seções | Caracteres | Tokens (alerta) | Uso típico |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| S | 6 | 3 | 12 | 12.000 | ~4.500 | atualização documental, consulta de missão |
| M | 10 | 8 | 24 | 32.000 | ~11.000 | correção localizada, diagnóstico de CI |
| L | 20 | 20 | 48 | 80.000 | ~26.000 | auditoria de arquitetura, refatoração modular |
| XL | 40 | 40 | 96 | 160.000 | ~52.000 | auditoria integral (dividir por camada) |

Os valores de tokens são limites de **alerta derivados da densidade medida** (~0,34 token/char nos snippets medidos), não medição de cada tarefa; a contagem exata é feita por `measure_tokens.py` quando necessária. Nenhum limite reduz contexto obrigatório nem configura IDE/modelo.

## 7. Consequências, riscos e critérios de aceite

- **Benefício:** continuidade IDE-agnóstica, baixo desperdício de contexto, 20 itens consolidados em vez de 41, nenhuma dependência de ferramenta opcional para iniciar.
- **Risco residual:** via GitHub autenticada ausente (G06); plugin EGM divergente (G05); trusts de IDE (G10); índice exige reconstrução por SHA; amostra de benchmark pequena.
- **Custo:** documentação consolidada e scripts experimentais leves; ~10 MB de índice sob demanda; nenhuma licença ou assinatura nova.
- **Alternativa:** manter regime atual sem scripts experimentais, aceitando leitura manual e maior risco de confusão histórico/vigente.
- **Consequência de não adotar:** decisões seguem dispersas e continuidade permanece dependente de leitura integral e memória de sessão.
- **Critério futuro de aceite:** aprovação explícita do titular; validação documental, testes dirigidos/smoke/fast e CI verdes na branch autorizada; nenhuma alteração de produção antes de missão própria de integração.

## 8. Reversibilidade

Todos os componentes experimentais vivem em `tools/experiments/context_pilot/` e `.workspace/` na branch experimental. A remoção dos arquivos versionados e de `.workspace/benchmarks/aud024c-architecture/` restaura o estado anterior sem tocar `main`, HTMLs, presets, tenants ou bancos reais. Nenhuma configuração de IDE, skill ou credencial foi alterada.

MS-ARCH-CONTEXT-2008 — ADR PROPOSTA_PARA_APROVACAO

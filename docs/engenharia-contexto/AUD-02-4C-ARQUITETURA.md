# MS-ARCH-CONTEXT-2008 — AUD-02.4C: consolidação arquitetural da engenharia de contexto

**Projeto:** Marca Salão Marketing. **Data:** 24/12/2026. **Idioma:** português brasileiro.
**Branch:** `experiment/aud-02-4b-context-pilot` (worktree `.workspace/worktrees/aud024b-pilot`).
**Base:** `main`/`origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6`; branch documental
`docs/aud-02-1-context-inventory` @ `6accc831ef32406a62a7d96bff4feddc450999fd` (ancestral da
branch experimental); HEAD experimental inicial `1be1472569ae2aa274fe3a35df7ab7d6e4a7b1f0`.
**Natureza:** proposta técnica consolidada (`PROPOSTA_PARA_APROVACAO`), experimentação isolada e
reproduzível. **Nenhuma integração na `main`, nenhuma chamada externa de IA, nenhuma alteração de
produção, presets, HTMLs, credenciais ou configurações permanentes de IDE.**

> A arquitetura proposta está em
> [CTX-ADR-001-ENGENHARIA-CONTEXTO.md](../decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md) e a
> matriz D1–D41 em [DECISOES-CONTEXTO.md](DECISOES-CONTEXTO.md). Evidências brutas e scripts
> reproduzíveis ficam em `.workspace/benchmarks/aud024c-architecture/`,
> `.workspace/logs/aud024c-architecture/` e `.workspace/tools/aud024c-architecture/`
> (locais por estação, fora do Git).

---

## 01. Resumo executivo

A AUD-02.4C consolidou nove auditorias anteriores em uma proposta arquitetural mínima,
IDE-agnóstica e verificável. **A arquitetura mínima recomendada é Git + documentação canônica +
recuperação de continuidade TIPO A determinística + busca documental TIPO B sob demanda
(`git grep`/ripgrep + SQLite FTS5 melhorado), com Serena opcional por projeto em modo leitura e
orçamento S/M/L/XL.** Nenhuma instalação adicional foi necessária: AI Memory, banco vetorial,
embeddings, modelos locais, gateway MCP e framework de agentes permanecem sem evidência de
necessidade (NO-GO/ADIADO).

No mesmo corpus congelado (354 documentos, `corpus_id=a22bb59152635bf8`, SHA `6accc831`), o
módulo experimental `retrieval.py` elevou o **recall mediano de documentos de 0,500 para 1,000**
e o **F1 mediano de 0,364 para 0,462** em 18 consultas pareadas (6 de calibração + 12 de
avaliação, incluindo 8 consultas inéditas congeladas antes da melhoria). Nos cenários críticos,
B05 e B08 passaram a recuperar 100% dos documentos obrigatórios apenas com TIPO B; B11 recuperou
3/4 por TIPO B e **4/4 com TIPO A + TIPO B**. Tokenização real (`tiktoken 0.12.0`,
`cl100k_base`, cache pré-existente confinado na raiz) substituiu a estimativa anterior, sem
qualquer declaração de economia financeira.

Provas complementares: concorrência real S11 (2/4/8 conexões com sobreposição comprovada) e S12
(leitura durante atualização, dois processos, falha e recuperação), 20 cenários sintéticos
S21–S40, portabilidade determinística 18/18 em segundo ambiente limpo na mesma estação,
4.100 consultas de estabilidade sem falha em 617,6 s e integridade SQLite/FTS5 `ok`.

**Pendências que não dependem da técnica:** ausência de via GitHub autenticada para o agente
(D10/D18/D23/D30 → PRs Draft bloqueadas), deliberação do titular sobre D1–D41 e aprovação da
ADR proposta. Por isso o encerramento técnico é registrado na branch experimental e a missão
permanece `PARCIAL` quanto à integração e aprovação.

## 02. Estado Git inicial e final

| Item | Inicial | Final |
| --- | --- | --- |
| `<RAIZ>` | `D:/Documentos/GitHub/marcasalao-marketing` | igual |
| `origin` | `https://github.com/Jonatasbottaro/marcasalao-marketing.git` | igual |
| `main` / `origin/main` | `4c009a64` | `4c009a64` (inalterada) |
| `docs/aud-02-1-context-inventory` | `6accc831` | `6accc831` (inalterada) |
| `experiment/aud-02-4b-context-pilot` | `1be14725` | ver §30 (commits organizados, push normal) |
| Checkout principal | `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d`, 13 HTMLs + `.abacusai/` | preservado integralmente |
| Worktree `hf06f5` | 11 HTMLs modificados | preservada |
| Worktrees | 21 | 22 (criada `aud024c-validation`, preservada; nenhuma removida) |

Ancestralidade: `merge-base(main, experimental) = 4c009a64`; `merge-base(main, documental) =
4c009a64`; documental é ancestral da experimental (`0` commits na documental ausentes da
experimental; `5` commits experimentais após a documental, `12` após `main`). Fetch normal
executado; nenhuma divergência remota na branch experimental.

## 03. Branch e worktree

- Trabalho realizado em `.workspace/worktrees/aud024b-pilot` (`experiment/aud-02-4b-context-pilot`).
- Segundo ambiente limpo (portabilidade): `.workspace/worktrees/aud024c-validation`, destacada
  em `1be14725`, sem banco preexistente, sem `PYTHONPATH`, sem Serena e sem configuração de IDE.
- Todos os artefatos de execução criados sob `<RAIZ>/.workspace/{logs,tmp,benchmarks,tools}/aud024c-architecture/`.

## 04. Preservação de alterações anteriores

- Checkout principal: 13 HTMLs modificados (V2 e V2 Compact), `.abacusai/` e `__pycache__`
  preservados; nenhum comando `checkout`, `reset`, `clean`, `stash` ou troca de branch no checkout principal.
- Worktrees `aud01-docs`, `aud012-ci`, `aud021-context`, `aud024b-pilot`, `aud024b-r1-clean`,
  `hf02`…`hf06f5`: preservadas (ver `git worktree list --porcelain`).
- Backup AUD-01: `.workspace/archives/aud-01/20261222-0902/` preservado; SHA-256 de
  `manifesto.json` **reconferido** = `A5C70009F0725B0CF7476272C6ED61726A60AC4CC32705B98D899B6B05AECECB`;
  nenhuma modificação.
- Índice original `.workspace/benchmarks/aud024b-pilot/docs-index.db` (SHA-256
  `B3ACB8734FC9937AFBAE3AFE1B28E69D903A0C72E6119CA70FFD85F2265715EB`) e resultados A/B/C/D
  abertos somente leitura; **não sobrescritos**.

## 05. Documentação consultada

Lidas integralmente: `AGENTS.md`, `CLAUDE.md`, `WORKFLOW.md`, `README.md`, `docs/README.md`,
`docs/INICIO-AQUI.md`, `docs/contexto/README.md`, `ESTADO-ATUAL.md`, `HANDOFF.md`,
`PROXIMOS-PASSOS.md`, `CONTINUIDADE-ENTRE-IDES.md`, `GESTAO-DE-MISSOES.md`, `MAPA-DOCUMENTAL.md`,
`DOCUMENTACAO.md`, `CI-E-PRS.md`, `docs/checklist-decisoes-titular.md` e os sete relatórios
`AUD-02-1`, `AUD-02-2`, `AUD-02-3`, `AUD-02-3R`, `AUD-02-4A`, `AUD-02-4B`, `AUD-02-4B-R1`,
além da implementação `tools/experiments/context_pilot/{indexer,bench,cli}.py` e dos testes
pertinentes. Não foi feita leitura integral dos 375+ documentos sem necessidade.

## 06. Matriz D1–D41

Consolidada em [DECISOES-CONTEXTO.md](DECISOES-CONTEXTO.md), com os 41 identificadores
preservados, origem por relatório/seção/linha, pergunta original, alternativas, recomendação
anterior (explicitamente marcada como **recomendação técnica**, nunca aprovação), evidência,
dependências, estado factual e classificação. Leitura literal em
`.workspace/logs/aud024c-architecture/decisions-raw.md`.

**Redução:** 41 códigos → **20 itens consolidados** (17 decisões ativas do titular + 3
ratificações de execução já comprovada). Grupos de equivalência: **D10 ≡ D18 ≡ D23 ≡ D30**
(autenticação GitHub); **D16 ≡ D24** (trusts); **D21 ≡ D29** (22 skills);
**D13 → D20** (cânone/lock); **D9 → D14 → D22** (EGM/Antigravity);
**D11 → D19 → D26 → D34 → D38 → D41** (cadeia de escopo); **D2/D28** e **D6/D31** (memória e vetores).
Homônimos de outros namespaces (`checklist-decisoes-titular.md`, N001, I-015/I-016) foram
explicitamente separados para impedir colisão.

Contagem por classificação (conferida sobre a matriz): `RESOLVIDA_POR_EVIDENCIA` 3 ·
`IMPLEMENTADA_AGUARDANDO_RATIFICACAO` 8 · `RECOMENDACAO_TECNICA` 9 · `DECISAO_DO_TITULAR` 7 ·
`ADIADA` 2 · `SUPERADA` 4 · `DEPENDENTE_DE_AUTORIZACAO` 7 · `DEPENDENTE_DE_EXPERIMENTO` 0 ·
`INCONCLUSIVA` 1. Total 41. Outra classificação proposta no enunciado (`DEPENDE_DE_CI`) não foi
necessária: D41 teve a condição de CI confirmada verde em `ad1fa123` e permanece
`IMPLEMENTADA_AGUARDANDO_RATIFICACAO` pela pendência de aprovação do titular.

## 07. Decisões tecnicamente resolvidas (sem ratificação do titular)

- **`RESOLVIDA_POR_EVIDENCIA`:** **D13** (cânone do `skills-lock.json` = `vercel-labs/skills`,
  verificação 9/9 MATCH); **D27 e D34** (piloto CEN-B-24A e escopo AUD-02.4B executados, medidos
  e com CI verde em `ad1fa123`).
- **`IMPLEMENTADA_AGUARDANDO_RATIFICACAO`:** **D38/D41** (escopo AUD-02.4C executado na branch
  experimental; proposta aguarda aprovação); **D21/D29** (classificação das 22 skills concluída
  nesta missão, sem pin ou remoção).
- **`RECOMENDACAO_TECNICA` documentada:** **D40** (pré-requisito de build da `platform` registrado
  em `CI-E-PRS.md` e na ADR; suítes puras continuam sem build obrigatório).

## 08. Decisões que ainda dependem do titular

Os 17 itens G01–G11 e G13–G18 de `DECISOES-CONTEXTO.md`, em especial: PR #1 (D1); AI Memory e
captura (D2/D4/D5/D7/D28); identidade canônica (D3); vetores/embeddings (D6/D31); EGM no
Antigravity (D8/D9/D14/D22); **via autenticada GitHub (D10/D18/D23/D30)**; skills fora do lock
e EOL (D21/D25/D29); Postiz por canal (D15); trusts de IDE (D16/D24); Serena/FTS5 (D36/D37);
e **aprovação da ADR (D38/D41)**. Nenhuma foi registrada como aprovada.

## 09. Resultados comparativos anteriores (AUD-02.4B) e auditoria metodológica

Valores históricos publicados (medianas por modalidade, bases heterogêneas):

| Mod | amostras | P | R | F1 |
| --- | ---: | ---: | ---: | ---: |
| A — grep | 12 | 0,267 | 0,708 | 0,511 |
| B — FTS5 | 10 | 0,278 | 0,417 | 0,382 |
| C — Serena | 7 | 0,625 | 0,800 | 0,702 |
| D — combinação | 7 | 0,500 | 0,750 | 0,500 |

**Auditoria independente dos dados brutos** (`.workspace/benchmarks/aud024c-architecture/audit-raw.md`)
encontrou defeitos metodológicos concretos:

1. **Denominadores divergentes (crítico):** B media recall só sobre `mandatory_docs` e C só sobre
   `mandatory_code`, excluindo o outro tipo também do numerador de precisão. Sob ground truth
   unificado (`mandatory_docs ∪ mandatory_code`), C passa a `P=0,750 / R=0,750 / F1=0,600` e B a
   `0,333 / 0,417 / 0,400`.
2. **Inconsistências internas:** A/B06 registrava `P=0,000/F1=null` apesar de recuperar um arquivo
   `acceptable`; A/B12 listava `platform/src` como ausente em vez do caminho exigido.
3. **Modalidade D não era a combinação descrita:** `D.files == (B.files + C.files)[:10]` em 7/7
   cenários, sem contribuição de A; `text_chars` somava unidades incomparáveis (snippets B + texto C).
4. **`incorrect` preenchido em apenas 1/12 cenários** (46 ocorrências de `*-HISTORICO` não marcadas);
   verificação "nenhum arquivo incorreto" era trivial em 11 cenários.
5. **Ambiente divergente:** `cpu_logical=12`/Windows 11 no `protocol.json` × 8/Windows 10 no relatório;
   repetições, tempos de D, duração da estabilidade e logs de reexecução não são confirmáveis pelo bruto.
6. **Corpus:** 354/354 SHA-256 conferem com `6accc831`; 8 documentos mudaram no HEAD `1be14725`,
   portanto reexecutar no HEAD atual **não** reproduz o corpus sem checkout de `6accc831`.

Reproduzibilidade: **parcial** — corpus/DB/ground truth/resultados existem e são íntegros, mas o
relatório não inclui todas as consultas SQL nem métricas por repetição.

## 10. Resultados após melhorias (protocolo congelado)

Protocolo, corpus e ground truth congelados **antes** de qualquer alteração
(`protocol.json`, `corpus.json`, `ground-truth.json`: B01–B12 + 8 consultas inéditas N01–N08,
definidas por inspeção independente e sem derivação do relatório AUD-02.4C). Calibração:
B01, B02, B04, B05, B08, B11. Avaliação: B03, B06, B07, B09, B10, B12, N01–N08. Índice novo
isolado: `.workspace/benchmarks/aud024c-architecture/docs-index-v2.db` (354 documentos, 4.026
seções, 10.162.176 B, mesmo `corpus_id` e `source_sha`).

| Conjunto | Modalidade | n | P med. | R med. | F1 med. | Chars | Tokens cl100k | Latência med. |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Calibração | A (grep) | 6 | 0,333 | 0,750 | 0,511 | 152.294 | 998* | 148 ms |
| Calibração | B antes | 6 | 0,333 | 0,500 | 0,400 | 12.344 | 4.352 | 6 ms |
| Calibração | B depois | 6 | 0,300 | **1,000** | **0,462** | 13.491 | 4.686 | 190 ms |
| Avaliação | A (grep) | 14 | 0,300 | 0,500 | 0,394 | 432.852 | 1.915* | 154 ms |
| Avaliação | B antes | 12 | 0,375 | 0,500 | 0,364 | 23.638 | 8.391 | 6 ms |
| Avaliação | B depois | 12 | 0,300 | **0,750** | **0,462** | 25.521 | 9.218 | 149 ms |
| Todos | A (grep) | 20 | 0,300 | 0,667 | 0,414 | 585.146 | 2.913* | 154 ms |
| Todos | B antes | 18 | 0,333 | 0,500 | 0,364 | 35.982 | 12.743 | 6 ms |
| Todos | B depois | 18 | 0,300 | **1,000** | **0,462** | 39.012 | 13.904 | 152 ms |

\* Tokens de A contados sobre **caminhos recuperados**, não sobre as linhas completas do grep
(585.146 chars), para manter categorias comparáveis e não inventar texto não armazenado.

**Custo/troca explicada:** o ganho de recall ocorre porque `retrieval.py` devolve até 10
**documentos distintos** (antes, 10 *linhas de seção* com 53 duplicatas em 18 consultas), o que
eleva ligeiramente o volume e reduz a precisão bruta em alguns cenários; o F1 mediano melhora em
ambos os conjuntos. Latência sobe de ~6 ms para ~152 ms (ainda próxima do grep, ~154 ms), por
percorrer todas as seções casantes e calcular cobertura no documento completo.

## 11. Comparações pareadas

**GT unificado, AUD-02.4B (histórico):** A supera B em recall (Δ mediano +0,250; 7V/1E/2D) e em
F1 (Δ +0,100; 5V/0E/2D); C supera A em precisão (Δ +0,100; 7V/0E/0D), recall (+0,167) e F1
(+0,183); D não supera C de forma consistente (ΔF1 mediano 0,000; 3V/2E/2D). B vs D favorece D
em recall (+0,167), sem separação estável de F1.

**Pareado A/B antes/B depois (AUD-02.4C, 18 consultas):** B depois supera B antes em recall em
10/18 cenários, empatando em 7 e regressando em 1; F1 melhora ou mantém-se em 11/18, sem
regressão nos críticos B05/B08 e com B04 restaurado a 1,000 após a terceira iteração
(cobertura no documento completo). Consultas inéditas N03, N05, N06 e N08 sobem de 0,25–0,67
para 0,75–1,00 de recall, comprovando generalização além dos cenários de calibração.

## 12. Melhorias do FTS5

Implementadas em `tools/experiments/context_pilot/retrieval.py` (aditivo; `indexer.py` mantido
como linha de base congelada, SHA `978F918A…45B86B8`):
1. Normalização Unicode NFKD sem acentos, separadores `-`, `_`, `/`, `.` convertidos em espaço.
2. Preservação de tokens alfanuméricos de 1 caractere (antes descartados por `len(t) > 1`,
   causa direta da perda de `MASTER 03A.1`, `F2/G2/H`).
3. BM25 com pesos por coluna `(12, 8, 4, 1)` para caminho, título, cabeçalho e corpo.
4. Cobertura de tokens no documento completo + dispersão entre seções, **sem truncamento de
   candidatos** por `LIMIT` de linhas FTS (causa da regressão B04 nas iterações 1–2).
5. Classificação documental do `MAPA-DOCUMENTAL.md`: fator `CANONICO=1,35`, `HISTORICO=0,90`,
   neutralizado para `1,0` quando a consulta declara intenção histórica (N05/B01 preservados).
6. Estágios progressivos (`AND`, `OR`, estrutura caminho/título/seção, frase exata) com dedup por
   caminho, pontuação explicável e `truncated`/`how_to_expand`.
7. `doc_norm_cache` auxiliar no índice v2 (pré-normalização única em 1,73 s) para evitar
   re-normalizar 4,6 MB por consulta; esquema v1 e índice original intactos.

**Não feito:** nenhuma lista de arquivos relevantes por cenário, nenhuma resposta embutida,
nenhum documento real alterado, nenhum embedding ou IA.

## 13. Melhorias do Serena e estratégia progressiva

Instalação experimental reutilizada (`serena-agent 2.1.0`, CPython 3.13.18 confinado via uv,
Pyright 1.1.403, TypeScript LS 5.1.3, HTML LS, Marksman, `SERENA_USAGE_REPORTING=false`);
**nenhuma atualização ou instalação adicional**.Limitação: Python 3.15 do sistema não é
suportado pelo Serena 2.1.0; a cobertura Python 3.12 do CI vem da execução do GitHub Actions.

Causa do volume excessivo em B04: uma única chamada `search_for_pattern("snapshot")` sem filtro
de caminho nem paginação retornou **141.786 caracteres em 142 arquivos**, dominando a combinação
(143.623 de 165.891 chars = **86,58%**). Estratégia em
`tools/experiments/context_pilot/serena_strategy.py`: etapa 1 identifica módulos/símbolos com
`include_body=false`; etapa 2 limita trechos e deduplica com `paths_include_glob`; etapa 3
expande só por lacuna de cobertura, emitindo `totalFound`, `totalShown`, `criterion`,
`howToExpand` e `partial`. Aplicada à evidência real de B04, a etapa 2 limitaria a 12 arquivos /
~12.000 chars estimados (redução estimada de ~131.623 chars, **não medida em trechos reais**).
Nenhuma nova sessão LSP foi aberta nesta missão; por isso a medição de economia real de Serena
permanece `NAO_MEDIDA`.

## 14. Resultados da estratégia combinada

FTS5 + grep resolvem documentação e identificadores; Serena é útil para símbolos e impacto de
alteração (AUD-02.4B: F1 0,600 sob GT unificado). A combinação anterior (B ∪ C truncado a 10)
não superou Serena isolado e diluiu precisão em B06/B12. **Combinação recomendada:** TIPO A
(continuidade determinística) + TIPO B (FTS5/grep) para toda retomada; Serena somente como
etapa de código com progressão e orçamento explícitos.

## 15. Redução comprovada de caracteres

- FTS5 anterior vs grep: snippets 15.895 chars vs 256.803 chars nos 10 cenários comparáveis
  (**16,2× menos**, AUD-02.4B); no corpus pareado AUD-02.4C, B depois entrega 39.012 chars em
  18 consultas contra 585.146 chars de saída A — **textos de natureza diferente** (não usar como
  razão de economia direta).
- Duplicação eliminada no FTS5: **53 linhas de seção duplicadas** em 18 consultas (0 no B depois).
- Serena B04: 141.786 chars → limite progressivo estimado de ~12.000 chars (91,5% estimado,
  com `partial=true`).
- **Nenhuma economia financeira declarada.**

## 16. Tokens efetivamente medidos ou indisponíveis

**Medidos:** `tiktoken 0.12.0`, encoding `cl100k_base`, vocabulário 100.277, BPE cache
pré-existente copiado para `<RAIZ>/.workspace/tools/aud024c-architecture/tiktoken-cache`
(SHA-256 `223921B7…5AECECB`), sem download e sem rede. Evidência: `tokens-report.json`.

| Categoria | Tokens (18/20 consultas) | Texto medido |
| --- | ---: | --- |
| Snippets FTS5 antes | 12.743 | snippet + caminho |
| Snippets FTS5 depois | 13.904 | snippet + referência de origem |
| Caminhos A / B antes / B depois | 2.913 / 1.990 / 2.432 | lista de caminhos |
| Código vs documentação em A | 411 / 2.483 | caminhos classificados |
| Obrigatórios recuperados (B depois) | 451 | caminhos obrigatórios presentes |
| Corpo completo A e saída integral Serena | **NAO_MEDIDOS** | texto não armazenado no bruto |

Não há medição de custo por modelo, cache de provedor ou créditos; **nenhuma economia financeira
é afirmada**.

## 17. Provas S11/S12

Executadas em banco **sintético separado** (`.workspace/tmp/aud024c-architecture/tests/`), sem
tocar o índice original. Evidência: `tools/tests/test_context_concurrency.py` e
`.workspace/benchmarks/aud024c-architecture/stability-long.json`.

- **S11:** 2, 4 e 8 conexões independentes (`mode=ro`), barreira `threading.Barrier` + contador de
  operações em voo comprovando sobreposição efetiva (máximo ≥ 2), 8 consultas por conexão,
  **0 erros**, `PRAGMA integrity_check = ok` e `docs_fts('integrity-check')` sem exceção.
- **S12:** leitura contínua durante 4 atualizações incrementais (0 erro de lock); dois processos
  acessando a mesma base; interrupção simulada (`_delete_path`) + reconstrução; comparação dos
  modos `delete` e `wal` em base sintética separada (sem habilitar WAL em bancos reais);
  fechamento limpo de conexões; `integrity_check = ok`.
- Modo de journal atual do índice real: `delete` (avaliado, **não alterado**). Nenhuma vantagem
  suficiente para mudar configuração de banco real foi comprovada.

## 18. Provas S21–S40

Todos os 20 cenários implementados como testes sintéticos em
`tools/tests/test_context_regression.py`, **PASS** (executados na worktree do piloto e no
ambiente limpo de portabilidade): S21 duas worktrees; S22 índice de branch anterior sinalizado;
S23 removido; S24 renomeado; S25 histórico não prevalece sobre vigente; S26 missão encerrada com
descrição mais recente continua `ENCERRADA` e sem ações autorizadas; S27 diretórios proibidos;
S28 caminho fora da raiz; S29 arquivo grande; S30 vazio; S31 encoding inválido; S32 acentuação;
S33 hífen/números; S34 título repetido; S35 interrupção; S36 duas atualizações concorrentes;
S37 termo inexistente; S38 documento obrigatório ausente → aviso; S39 referência quebrada → aviso;
S40 continuidade sem histórico de conversa (determinística).

**Cenários críticos B05/B08/B11:** com TIPO A + TIPO B, **100% dos documentos obrigatórios**
recuperados em todos os três; nenhum documento marcado como `incorrect` recuperado; B08 reporta
a missão como `ENCERRADA` (GESTAO-DE-MISSOES.md) e não gera `allowedNextActions`. TIPO A
sinaliza documento ausente ou regra canônica não localizada em `warnings`, sem inventar resposta.

## 19. Teste prolongado

`.workspace/benchmarks/aud024c-architecture/stability-long.json`: **4.100 consultas**, **0
falhas**, 617,6 s (11:29:51 → 11:40:09), sem saturação (RAM disponível 4,525 → 4,307 GB;
espaço livre D: 335,08 → 334,99 GB; 8 verificações). Cargas separadas:

| Carga | n | falhas | mediana | p95 | p99 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `git grep` | 600 | 0 | 0,1288 s | 0,2014 s | 0,2574 s |
| FTS5 antes (ro) | 1.000 | 0 | 0,0086 s | 0,0178 s | 0,0273 s |
| FTS5 depois | 1.500 | 0 | 0,1928 s | 0,3232 s | 0,3911 s |
| Concorrentes (4 conexões) | 800 | 0 | 0,0045 s | 0,0064 s | 0,0074 s |
| Atualizações sintéticas | 100 | 0 | 0,2569 s | 0,3660 s | 0,5732 s |
| Continuidade TIPO A | 100 | 0 | 1,9370 s | 2,5377 s | 3,1686 s |

Índice sintético final 49.152 B, `PRAGMA integrity_check = ok`. Processos criados pela missão
encerrados; sem locks ou arquivos temporários órfãos. Serena não entrou na carga prolongada
(custo de LSP e ausência de tarefa de refatoração com modelo autorizada) — declarado
`NAO_EXECUTADO`, não omitido.

## 20. Portabilidade

**Segundo ambiente na mesma estação** (não segunda máquina física, não GitHub Actions):
worktree destacada `.workspace/worktrees/aud024c-validation` @ `1be14725`, sem banco preexistente,
sem `PYTHONPATH`, sem `AUD024B_*`, sem Serena, sem configuração de IDE e sem histórico de
conversa. Reconstrução do índice a partir do corpus congelado em 82,84 s (354/354,
`corpus_id=a22bb59152635bf8`), `prepare` em 1,73 s, **18/18 consultas idênticas** ao ambiente A
(`mismatches: []`), e **33/33 testes novos aprovados**. Evidência:
`.workspace/benchmarks/aud024c-architecture/portability/result.json`. Homologação em segunda
estação física permanece **NAO_EXECUTADA**.

## 21. Resultado das 22 skills fora do lock

Contagem confirmada no filesystem: **22** (31 diretórios em `.agents/skills/` − 9 do lock;
37 `SKILL.md` incluindo 6 sub-skills aninhadas; 8 skills EGM em `.agents/plugins/egm/skills/`
são conta separada). Dossiê em `.workspace/logs/aud024c-architecture/skills-classification.md`.

- **Origem:** 6 `FIRST_PARTY`, 14 `THIRD_PARTY` (ecossistema HyperFrames: `plugin-installation.md`
  + `npx hyperframes skills update`), 2 `VENDORED` (`talking-head-recut`, `video-use`),
  0 `GENERATED`, 0 `UNKNOWN`. Correção documental: AUD-02.4A §11.3 agrupava 5+1 como
  HyperFrames; o número real é **14**.
- **Utilidade (eixo separado):** 6 essencial, 9 auxiliar, 3 duplicada, 2 obsoleta,
  2 não verificada.
- **Recomendação:** registrar procedência, incluir em inventário futuro e considerar controle de
  integridade próprio; **não modificar `skills-lock.json`, skills ou remover arquivos** sem
  autorização (D21/D29).

## 22. Revisão failureDetails (D39)

Revisados `tools/run_tests.py` (`MAX_FAILURE_DETAILS=10`, `_DIAG_MESSAGE_LIMIT=300`,
`_DIAG_TEXT_LIMIT=1200`, `_sanitize_diagnostic`, fases `load`/`run`/`worker`) e
`tools/release_check.py` (`failure_details_lines`). Contratos anteriores (`total`, `failed`,
`errors`, `skipped`, `durationSeconds`, `ok`, `failureNames`) preservados; `failureDetails` é
aditivo; sanitização de caminhos e segredos; exceções de importação não derrubam o worker;
propagação ao `release_check`; regressões DIAG-01…DIAG-10 e de carregamento pelo `sys.path` do
worker aprovadas. **Nenhuma regressão permanente encontrada.** Permanece apenas na branch
experimental, aguardando ratificação (G19).

## 23. Requisitos de build (D40)

`platform/dist` está presente na worktree do piloto, permitindo smoke/fast locais. Documentado em
`docs/governanca/CI-E-PRS.md` §2 que suítes amplas que exercitam a ponte TypeScript exigem
`npm ci && npm run build` em `platform/` (sem alterar lockfile), enquanto módulos puros
(`test_context_*`, `test_validate_docs`) rodam sem build. Ausência de `platform/dist` deve ser
comunicada como pré-requisito não atendido, não como defeito ou omissão por skip.

## 24. Arquitetura proposta

Ver [CTX-ADR-001-ENGENHARIA-CONTEXTO.md](../decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md):
7 camadas (Identidade, Governança, Recuperação documental, Inteligência de código, Execução de
agentes, Controle operacional, Qualidade), matriz de roteamento por tarefa, orçamentos S/M/L/XL e
padrão mínimo de inicialização para futuras IDEs. **Estado: `PROPOSTA_PARA_APROVACAO`.**
Funciona sem Serena, sem SQLite e sem EGM, preservando Git + documentação.

## 25–28. Ferramentas obrigatórias, opcionais, adiadas e dispensáveis

| Classe | Ferramentas | Justificativa |
| --- | --- | --- |
| **Obrigatórias** | Git, documentação canônica (`AGENTS.md`, `WORKFLOW.md`, protocolo de 12 passos), `validate_docs.py`, `git grep`/ripgrep, `continuity.py` *(proposta)* | Base IDE-agnóstica, zero dependência externa |
| **Opcionais** | SQLite FTS5 + `retrieval.py` sob demanda; Serena 2.1.0 em modo leitura com consulta progressiva; `tiktoken` local para medição; EGM isolado para revisão; subagentes nativos | Benefício medido com ressalvas de custo/manutenção |
| **Adiadas (decisão do titular)** | AI Memory (D2/D28), Basic Memory, via GitHub autenticada (G06), atualização/plugin EGM (G05), pin das 22 skills (G08), Obsidian (D33) | Sem necessidade ou autorização comprovada |
| **Dispensáveis / NO-GO** | Banco vetorial e embeddings (D6/D31), modelos locais, gateway MCP, framework de agentes (D32), site documental, downloads de tokenizers | Complexidade sem benefício demonstrado |

Duplicações identificadas: `git grep` × ripgrep (mesma função; manter um por estação);
`failureDetails` × logs de CI (complementares, não duplicação); 4 reedições da decisão de
autenticação GitHub (consolidadas em G06); `indexer.py` × `retrieval.py` (camadas distintas:
construção × recuperação, não duplicação).

## 29. Testes

Executados na worktree do piloto com `TEMP`/`TMP`/`TMPDIR`/`PYTHONPYCACHEPREFIX` confinados:
`python -B tools/validate_docs.py`, `python -B -m unittest tools.tests.test_validate_docs`,
`tools.tests.test_run_tests`, `tools.tests.test_context_pilot` (18),
`tools.tests.test_context_retrieval`, `tools.tests.test_context_concurrency`,
`tools.tests.test_context_regression`, `python -B tools/run_tests.py --smoke --json` e
`--fast --json`, `git diff --check`, varredura de segredos e verificação de encoding.
Classificação: 3 novos módulos adicionados a `FAST_MODULES` → **51 fast / 47 smoke**, derivados
sem duplicidade nem módulo órfão, conforme `test_run_tests.py:498-543`. Resultados (evidências em
`.workspace/logs/aud024c-architecture/{smoke,fast}.json`):
`validate_docs.py` **24/24 PASS**; 122 testes dirigidos **OK**; `--smoke` **717 testes, 714
aprovados, 0 falhas, 0 erros, 3 skips pré-existentes** (532,37 s); `--fast` **786 testes, 783
aprovados, 0 falhas, 0 erros, 3 skips pré-existentes** (1.690,34 s); `git diff --check` sem
erros de whitespace (apenas avisos de normalização EOL conforme `.gitattributes`); varredura de
segredos e encoding UTF-8 dos 20 arquivos alterados/criados **PASS**. Os 3 skips são os mesmos
registrados na AUD-02.4B-R1 (679/748 → 717/786 com +38 casos), não foram criados para ocultar
falhas.

## 30. Commits e push

Commits organizados por responsabilidade, sem `git add` indiscriminado e sem bancos,
dependências, logs privados, credenciais ou evidências audiovisuais:
1. `5d406c47` — `feat(context): add progressive retrieval and deterministic continuity selection` (4 módulos).
2. `2bd0f988` — `test(context): add paired regression, concurrency and retrieval tests` (5 arquivos).
3. `32c42a3f` — `docs(context): consolidate D1-D41 and propose architecture for AUD-02.4C` (11 arquivos).
4. Commit final de registro das validações `--smoke`/`--fast` e do acompanhamento do CI.

**SHA final local = remoto** e run IDs do CI: conferidos em
`.workspace/logs/aud024c-architecture/final-state.json` (evidência local, fora do Git).
**Nenhum commit na `main`.**

## 31. CI

Evento `push` (não há PR, portanto não há checks `pull_request`); workflow
`Validar render local de prova`, matriz `ubuntu-latest · render real` e `windows-latest · render real`.
O CI anterior `ad1fa123` (run `51444703051`) foi **verde em Ubuntu e Windows**. O run do SHA
intermediário `32c42a3f` foi `51608940476` (jobs `159516056960` e `159516057400`); o run do SHA
final, seu status, passos e duração são registrados em `final-state.json` e
`ci-timeline.json` (linha do tempo por API pública). Logs completos exigem autenticação.
Se houver falha, o diagnóstico usará o passo real e `failureDetails`, sem reruns cegos.

## 32. PRs

Não foi possível criar PRs Draft: `gh` ausente, `GH_TOKEN`/`GITHUB_TOKEN` ausentes, nenhum
conector GitHub disponível ao agente (G06), confirmado por consulta pública à API (12 PRs abertas,
nenhuma para as branches documental/experimental). Foram produzidos os arquivos locais
`.workspace/logs/aud024c-architecture/pr-documental.md` e `pr-experimental.md`, com título,
descrição, base, HEAD, SHA, evidências, testes, limitações, links de comparação e plano de
reversão. Nenhuma PR duplicada, nenhum auto-merge, nenhuma saída de Draft.

## 33. Limitações

- Amostra de benchmark pequena (18 consultas pareadas; 5 repetições), uma estação Windows;
  portabilidade real em segunda máquina física e GitHub Actions não executadas nesta missão.
- B11 por TIPO B isolado ainda perde `HANDOFF.md` (3/4): mitigado de forma determinística por
  TIPO A (4/4), não por lista artificial de arquivos.
- FTS5 melhorado custa ~152 ms/consulta (vs ~6 ms antes); `continuity.py` ~1,94 s por executar
  comandos Git; não avaliado em grande escala corporativa.
- Tokens medidos apenas em categorias com texto armazenado; corpo completo de A e saída integral
  de Serena permanecem `NAO_MEDIDOS`.
- Serena não foi reexecutado em nova sessão LSP nesta missão; economia de B04 é estimativa sobre
  contagem de arquivos, não medição de trechos reais.
- Nenhum modelo de IA participou; não se mede qualidade de resposta final nem economia financeira.
- PR Draft e logs autenticados de CI dependem de decisão/via do titular.

## 34. Pendências

1. Aprovação do titular sobre a ADR e o pacote D1–D41 (§08).
2. Regularizar uma via GitHub autenticada (G06) para criar as duas PRs Draft e consultar CI autenticado.
3. Decidir FTS5 sob demanda (G16), Serena opcional (G17), `failureDetails` (G19), manutenção do
   ambiente experimental (G15) e EGM Antigravity/trusts (G05/G10).
4. Integração controlada **somente após aprovação**, em missão própria; não iniciar AUD-03,
   AUD-02.5 ou AUD-02.6.

## 35. Handoff

Raiz utilizada: `D:/Documentos/GitHub/marcasalao-marketing`. Diretórios auxiliares criados:
`.workspace/logs/aud024c-architecture/`, `.workspace/tmp/aud024c-architecture/`,
`.workspace/benchmarks/aud024c-architecture/`, `.workspace/tools/aud024c-architecture/` e
`.workspace/worktrees/aud024c-validation/` — todos sob `<RAIZ>`, fora do Git. Worktree de
validação preservada (não removida, por vedação a exclusão de worktrees de projeto nesta missão).
Instalações reutilizadas: uv 0.14.0, CPython 3.13.18, Serena 2.1.0, `tiktoken 0.12.0`
(cache BPE pré-existente copiado para a raiz). Nenhuma dependência nova instalada, nenhum
temporário fora da raiz, nenhuma credencial exposta. Estado final detalhado, SHA remoto, CI e
`git status --short`: `.workspace/logs/aud024c-architecture/final-state.json`.
**Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
`D:/Documentos/GitHub/marcasalao-marketing`.**

---

## Respostas objetivas (23 perguntas)

1. **Arquitetura mínima recomendada?** Git + documentação canônica + TIPO A determinístico +
   `git grep`/ripgrep + FTS5 sob demanda; Serena opcional; sem AI Memory, vetores ou frameworks.
2. **Serena deve permanecer no projeto?** Opcional por projeto, modo leitura, consulta progressiva;
   **não** obrigatório e sem ativação permanente de MCP.
3. **SQLite FTS5 sob demanda?** Sim, recomendado sob demanda (G16), nunca como fonte oficial;
   recall mediano 1,000 no mesmo corpus, ~10 MB e ~152 ms/consulta.
4. **A recuperação de contexto melhorou?** Sim: FTS5 0,500 → 1,000 de recall mediano e
   0,364 → 0,462 de F1; B05/B08 3/3 e 2/2 obrigatórios; TIPO A cobre B11 integralmente.
5. **Consultas críticas recuperam todas as fontes obrigatórias?** Com TIPO A + TIPO B: **sim**
   (B05, B08, B11 = 100%); TIPO B isolado perde `HANDOFF.md` em B11, sinalizado como limitação.
6. **Quanto texto redundante foi eliminado?** 53 linhas de seção duplicadas em 18 consultas (0
   depois); snippets FTS5 16,2× menores que a saída grep no benchmark anterior; B04/Serena
   estimado de 141.786 → ~12.000 chars com estratégia progressiva (estimativa, não medição real).
7. **A economia de tokens foi efetivamente medida?** Sim, com `tiktoken 0.12.0`/`cl100k_base`
   local sobre snippets e caminhos (12.743 → 13.904 tokens em 18 consultas, por maior cobertura);
   texto integral de A e Serena permanece `NAO_MEDIDOS`.
8. **Existe evidência de economia financeira?** **Não.** Redução textual não foi convertida em
   créditos, custo de modelo ou latency de inferência.
9. **Precisamos instalar AI Memory?** **Não** (D2/D28; adiado até demonstração de necessidade).
10. **Precisamos instalar banco vetorial?** **Não** (D6/D31; nenhum problema semântico demonstrado).
11. **Precisamos instalar modelos locais?** **Não**; nenhum download foi feito ou autorizado.
12. **Precisamos de framework de múltiplos agentes?** **Não** (D32); subagentes nativos bastam.
13. **Precisamos instalar mais MCPs?** **Não**; nenhum MCP ativado permanentemente.
14. **O EGM deve permanecer?** Bundle versionado `0.1.1` íntegro: **manter** (D8); plugin
    `unmatched` do Antigravity depende de decisão do titular (D9/D14/D22).
15. **Quais ferramentas estão duplicadas?** `git grep` × ripgrep (mesma função); quatro reedições
    da decisão de autenticação GitHub (consolidadas); `indexer.py` × `retrieval.py` são camadas
    complementares, não duplicação.
16. **Existe risco residual de retomada incorreta?** **Sim, baixo-médio:** histórico pode
    competir com vigente em TIPO B isolado; mitigado por TIPO A, classificação documental e
    `warnings`, mas revisão humana permanece necessária.
17. **O ambiente funciona sem ferramentas opcionais?** **Sim**, provado em ambiente limpo sem
    Serena, sem banco preexistente e sem `PYTHONPATH`.
18. **A arquitetura está preparada para diferentes IDEs?** **Sim**: núcleo Git + Markdown +
    protocolo de 12 passos + saída TIPO A derivada, sem configuração de IDE.
19. **Quais decisões dependem exclusivamente do titular?** 17 itens G01–G11 e G13–G18
    (PR #1, AI Memory, identidade, EGM, autenticação GitHub, skills, trusts, Postiz, adoção
    FTS5/Serena e aprovação da ADR).
20. **Estamos prontos para integrar a documentação?** **Tecnicamente sim** (validações verdes),
    mas **não autorizado**: exige aprovação do titular e, preferencialmente, PR Draft.
21. **Estamos prontos para integrar o piloto?** **Não**: aguarda decisão sobre D35–D37/D39 e
    aprovação arquitetural, sem merge automático.
22. **Estamos prontos para iniciar a implementação definitiva da engenharia de contexto?**
    **Não**: depende de aprovação explícita da ADR e de missão própria de integração.
23. **Estamos prontos para iniciar posteriormente a auditoria modular do sistema?** **Não nesta
    missão**: AUD-03, AUD-02.5 e AUD-02.6 permanecem expressamente não iniciadas.

MS-ARCH-CONTEXT-2008 — AUD-02.4C (CONSOLIDAÇÃO TÉCNICA CONCLUÍDA; APROVAÇÃO E INTEGRAÇÃO PENDENTES)

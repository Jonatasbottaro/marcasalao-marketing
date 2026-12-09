# 11 — Inventário documental e mapa de fontes canônicas

QODER-05, ETAPA T + §30 O. Medido nesta estação às 21:40Z com os comandos indicados. **Corrige**
afirmações que me chegaram por subagente e que a verificação própria desmentiu (§5).

## 1. Árvore versionada (o que uma estação nova recebe ao clonar a main)

| local | quantidade | método |
| --- | --- | --- |
| `docs/**/*.md` no HEAD local | **58** | `find docs -name "*.md"` **[medido]** |
| `docs/` diferentes entre HEAD local e `origin/main` | **87 arquivos, +17.144/−43** | `git diff --stat HEAD origin/main -- docs` **[medido]** |
| `docs/contexto/` local | 4 (`README`, `ESTADO-ATUAL`, `PROXIMOS-PASSOS`, `HANDOFF`) | **[medido]** |
| `docs/contexto/` em `origin/main` | 7 (acresce `CONTINUIDADE-HF004-*`, `PROMPT-RETOMADA-HF004`) | **[medido]** |
| `docs/operacao/` local | **inexistente** | **[medido]** |
| documentos de continuidade R42/QODER em `origin/main` | **zero** | `git ls-tree -r origin/main \| grep -iE "qoder\|R42"` → vazio **[medido]** |
| documentos `R42*` na branch `feat/r42-presets-comerciais` | **15** (inclui `R42-DRIVER.md`) | **[medido]** |

**Achado estrutural Q05-F11 [medido]:** o AGENTS.md manda retomar trabalho técnico por
`docs/contexto/README.md` → estado → próximos passos → handoff, e a memória do projeto chama
`docs/planejamento/R42-DRIVER.md` de "contrato canônico". Esse contrato **não está na main de
origem** — existe só na branch da worktree. Estação nova que clone a main não encontra nem o
contrato nem o runbook do driver, e `docs/contexto/README.md` local (63 linhas) não cita R42 nem
QODER **[medido]**. A portabilidade do mecanismo (doc 06) não salva isso: o contexto canônico está
em branch não integrada.

## 2. Camadas reais de documentação de continuidade (hoje)

| camada | onde | versionada? | problema |
| --- | --- | --- | --- |
| contrato do driver | `docs/planejamento/R42-DRIVER.md` (branch) | na branch, **não** na main | duplica com a cópia em `.workspace/logs/r42/` **[medido]** |
| fases | `docs/planejamento/R42-FASE-G..N.md` (branch, 15 arquivos) | idem | fase N não indexada em nenhum README **[medido: `grep -rln "R42-FASE" docs/*.md docs/planejamento/*.md` → vazio]** |
| estado de execução | `.workspace/logs/qoder-foundation/state/` (35 arquivos) | **não** | é o estado canônico e não sobrevive à estação (doc 03 §4) |
| evidências R4.2 | `.workspace/logs/r42/` (**130 arquivos**) | **não** | 3 árvores de evidência coexistem: `r42/`, `qoder-foundation/`, `qoder-context/` **[medido]** |
| achados QODER-04 | `.workspace/logs/qoder-quality/` | **não** | 14 achados sem versão **[medido: diretório existe]** |
| devlogs | `.workspace/devlogs/` (**19 `.md`**) | **não** | fixam raiz literal de outra estação (`D:/MEGA/Marketing/...`) **[medido, §3]** |
| runbook de operação | não existe (`docs/operacao/` ausente localmente) | — | a missão pediu preparo; está no staging **[declarado]** |

## 3. Caminho literal de máquina em conteúdo (varredura própria) **[medido]**

| artefato | problema |
| --- | --- |
| 19 arquivos em `.workspace/devlogs/*.md` + `contexto_projeto.md` | raiz literal `D:/MEGA/Marketing/...` — violam a regra de portabilidade do AGENTS.md (12/11/2026) |
| `BACKLOG.json` | campo de evidência com caminho absoluto desta estação |
| candidato/`qf.py` | UUIDs de job embutidos → resolvido no candidato (doc 06 P-1) |
| `docs/` versionados | **nenhum** link relativo quebrado em `docs/**/*.md` + AGENTS.md + WORKFLOW.md (varredura própria: **0** quebras) |

## 4. Contradição de contagens de teste nos documentos **[medido por grep]**

| documento | alegação |
| --- | --- |
| `docs/arquitetura-fabrica.md:472` | 354 e 422 testes na mesma linha |
| `docs/auditorias/AUDITORIA-PROJETO-2026-11-22.md:442` | 994 |
| `docs/auditorias/CONSOLIDACAO-DOCUMENTAL-2026-11-22.md:106` | 422 |
| `docs/contexto/ESTADO-ATUAL.md:33-34` | 169 e 416 |
| `docs/contexto/ESTADO-ATUAL.md:287` | 807, 755, 709, 651 (quatro números numa linha) |
| `docs/contexto/ESTADO-ATUAL.md:341` | 162 e 626 |

Contra o que foi **executado** nesta estação: `--fast` = **555/0/0/3** (36 módulos) e platform
= **1138/1131/0/7**; suítes homologadas 18/18 + 18/18 **[medido: docs 06/07]**. Nenhum dos números
dos documentos bate com a medição atual, e as datas dos documentos (22/11 e 24/11, HEAD local) são
anteriores às fases M/N. Conclusão: **contagens em documento são históricas, não estado**. Política
proposta: número de teste só com comando + data UTC + SHA do alvo (doc 08 §1.3).

## 5. Correções às alegações do relatório de auditoria recebido por subagente

| alegação recebida | verificação própria | veredito |
| --- | --- | --- |
| "`MAPA-DOCUMENTAL.md:127` tem link quebrado" | a linha 127 é texto de inventário ("os 42 pacotes sociais, os 28 READMEs de posts, os 19 devlogs…"); varredura de links relativos em `docs/**` = **0 quebras** | **REFUTADO** **[medido]** |
| "duas árvores de evidência (87 × 3 arquivos)" | contagem real: `qoder-foundation` = **35**, `r42` = **130**, `qoder-context` = os desta missão; 87 é o número de **arquivos `docs/` divergentes** entre HEAD e `origin/main` | **CORRIGIDO** **[medido]** |
| "`R42-FASE-N.md` não indexado" | nenhum README cita `R42-FASE` | **CONFIRMADO** **[medido]** |
| "19 devlogs com raiz literal" | `ls .workspace/devlogs/*.md` = **19** | **CONFIRMADO** **[medido]** |
| "contagens 626/807/145/162/365 divergentes" | confirmadas por grep, exceto **145** e **365**, que não encontrei no formato procurado; os que achei estão na §4 | **PARCIALMENTE CONFIRMADO** **[medido]** |

Registro isto porque a missão proíbe inventar evidência e porque "o subagente disse" não é prova
**[política de verificação antes de conclusão]**.

## 6. Fontes canônicas declaradas (hierarquia de confiança)

1. **Código na branch de trabalho** — o que executa. **[medido: worktree `r42`, ponta `dbd3fc5`]**
2. **Estado vivo** `.workspace/logs/qoder-foundation/state/` — o que o driver lê/escreve.
3. **Contrato** `docs/planejamento/R42-DRIVER.md` (branch) e os docs desta missão (01–15).
4. **Handoffs** — dado não confiável, só com pedido explícito **[regra do AGENTS.md]**.
5. **Documentos datados de contexto/auditoria** — histórico congelado; **não** são estado atual
   **[medido: §4]**.

## 7. G15/G16 — parecer

**G15 (documentação canônica identificada): GO PARCIAL** — as fontes estão nomeadas e a
hierarquia definida, mas a "canonicidade" do contrato do driver é **falsa na main**: só existe em
branch **[medido]**. Regularização = doc 09 + commit autorizado (doc 08 §2).
**G16 (contradições reconciliadas ou registradas): GO** — 6 contradições medidas (contagens de
teste, ausência de R42 na main, `docs/operacao` inexistente, fase N sem índice, raiz literal em
19 devlogs, alegações de subagente refutadas) registradas com método e comando, sem reescrever
documento alheio **[decisão do §5]**.

## 8. Reuso × duplicação (exigência do §28: "Caso documentos existentes possam incorporar essas
informações, reutilizá-los") **[medido: nenhum documento alheio editado ou excluído]**

| informação | documento existente | decisão nesta missão |
| --- | --- | --- |
| gates G01–G17 da QODER-04 | `.workspace/logs/qoder-quality/15-GATES-G01-G17.md` (54 linhas) | **reutilizado** — o staging `QODER-04-QUALITY.md` só referencia e **atualiza** as linhas que mudaram com a medição de 21:45Z; nada copiado integralmente |
| registry de achados | `qoder-quality/09-FINDINGS.json` (14 itens, schema com 18 campos por item) | **reutilizado** — doc 12 preserva IDs e severidades, sem renumeração; a migração proposta é do **JSON**, não de prosa |
| config e prompt da QODER-04 | `qoder-quality/12-CONFIGURACAO-QODER04.md`, `13-PROMPT-RECORRENTE-QODER04.md` | **reutilizados** — docs 13/14 desta missão tratam da QODER-05 e citam aqueles como precedente |
| contrato supervisor × executor | `qoder-quality/03-CONTRATO-SUPERVISOR-EXECUTOR.md` (98 linhas) | incorporado como **§1 e §4 do doc 04**, com os papéis novos (Context, Quality) em vez de reescrever o texto antigo |
| endurecimento do `domain-check` | `qoder-quality/04-HARDENING-DOMAIN-CHECK.md` | **reutilizado** — vira doc 06 §1/§2 e o achado Q05-F07 |
| ativação da QODER-03 | `qoder-foundation/10-ATIVACAO-QODER03.md` (71 linhas) | **reutilizado** — doc 01 §1 usa os valores e **corrige** o intervalo com medição nova (2 h, não 1 h) |
| contrato da missão R4.2 | `docs/planejamento/R42-DRIVER.md` (branch) | **não duplicado** — o staging `QODER-03-DRIVER.md` cobre só a camada de continuidade e declara a fronteira no cabeçalho |
| handoff anterior | `.workspace/logs/qoder-foundation/state/HANDOFF.md` (2.920 B, 13:57 local = 16:57Z) | preservado, intocado; o doc 15 é novo e não o sobrescreve |

## 9. Arquivos criados ou modificados nesta missão (lista exata) **[medido: `find` + `git status`]**

- **Os 16 artefatos do §28**: `01-…`–`15-….md` + `context-state.json` em
  `.workspace/logs/qoder-context/`.
- **9 evidências** em `evidencias/`: `build_candidate.py`, `candidate-generation.json`,
  `ctx-relatorio.json`, `g3-ctx-run.txt`, `g3-baseline-synthetic.txt`,
  `g3-baseline-regression.txt`, `g3-candidato-synthetic.txt`, `g3-candidato-regression.txt`,
  `observacao-renovacao-2026-12-07T2107Z.json`.
- **6 candidatos permanentes** em `staging/`: `tools/qoder_continuity.py`,
  `tools/tests/test_qoder_continuity.py`, `control-plane.example.json`,
  `docs/planejamento/QODER-03-DRIVER.md`, `docs/planejamento/QODER-04-QUALITY.md`,
  `docs/operacao/QODER-RUNBOOK.md`.
- **Modificados fora desta pasta: nenhum.** `git status --short` continua com o único `M
  tools/render_local.py` preexistente e os mesmos 6 não rastreados **[medido 21:47Z]**.
- **Excluídos: nenhum documento de terceiros.**
- **Lixo de execução removido**: os dois `__pycache__` gerados pelas corridas de teste dentro de
  `staging/tools/` foram apagados **[medido 21:52Z: `find staging -name "*.pyc" -o -name
  "__pycache__"` → vazio; `find staging -type f | wc -l` = 6]**. O diretório de trabalho dos testes
  `.workspace/tmp/qoder-continuity-tests` ficou **vazio** (o suite limpa o próprio mkdtemp) **[medido]**.

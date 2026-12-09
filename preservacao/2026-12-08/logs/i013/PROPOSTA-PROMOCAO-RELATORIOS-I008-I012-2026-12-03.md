# Proposta I-013 §4 — promoção dos relatórios I-008…I-012 para `docs/auditorias/`

**Data:** 03/12/2026 · **Operação:** I-013 (reconciliação e preparação da PR #50)
**Status:** **proposta apenas.** Nenhum destes arquivos foi copiado, movido ou indexado nesta
operação. A autorização da I-013 diz expressamente: "Nesta operação, apenas elaborar a proposta.
Não incorporar automaticamente relatórios volumosos à PR #50."
**Raiz desta estação:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`

---

## 1. Por que a proposta existe

Hoje `docs/auditorias/` contém 16 arquivos versionados. Os relatórios das operações I-008 a I-012
existem **somente** em `<RAIZ>/.workspace/logs/`, que é ignorado pelo Git e não sincroniza entre
estações (`AGENTS.md`, §"Alinhamento entre estações"; `docs/governanca/DOCUMENTACAO.md` §7). Um
relatório que só existe ali não prova nada em outro computador — o §R.6 do relatório I-006 registra
essa limitação e inventaria os diretórios.

A promoção é desejável para o registro canônico, mas o fazê-la dentro da PR #50 o diff passaria de
3 arquivos / 1.286 linhas para ~13 arquivos / ~6.100 linhas, misturando dois escopos. Daí a
separação.

## 2. Candidatos, tamanhos reais e estado

Medidos em 03/12/2026 com `os.path.getsize` e contagem de linhas (não `du`, que infla por blocos).

| # | Arquivo em `.workspace/logs/` | Bytes | Linhas | Natureza |
| --- | --- | --- | --- | --- |
| 1 | `i008/RELATORIO-I-008-GATE-FINAL-2026-12-03.md` | 108.141 | 1.298 | gate final da cadeia #41→#46→#47→#49 + proposta de indexação documental |
| 2 | `i009/RELATORIO-I-009-PREPARACAO-2026-12-03.md` | 25.071 | 315 | preparação da #46, deriva da #49, revalidação de árvore |
| 3 | `i010/RELATORIO-I-010-INTEGRACAO-46-2026-12-03.md` | 21.454 | 274 | execução do merge da #46 com pin de SHA |
| 4 | `i011/RELATORIO-I-011-PR47-FECHAMENTO-2026-12-03.md` | 80.643 | 722 | fechamento da #47 (merge na `main`) |
| 5 | `i011/RELATORIO-I-011-PR47-PREPARACAO.md` | 37.138 | 371 | preparação da #47 — **sem data no nome** |
| 6 | `i011/RELATORIO-PR41-PONTIDAO-2026-12-03.md` | 27.785 | 440 | parecer de prontidão da #41 |
| 7 | `i011/RELATORIO-I-011-PR49-ETAPA-A-2026-12-03.md` | 20.058 | 340 | Etapa A da #49 (re-target + sair de Draft) |
| 8 | `i011/RELATORIO-I-011-PR49-ETAPA-B-2026-12-03.md` | 18.816 | 322 | Etapa B da #49 (merge com pin + banda crítica) |
| 9 | `i012/RELATORIO-I-012-RECONCILIACAO-PR41-2026-12-03.md` | 31.737 | 431 | reconciliação documental da #41 |
| 10 | `i012/RELATORIO-POS-MERGE-PR41-2026-12-03.md` | 26.715 | 338 | validação pós-merge da #41 |
| | **Total (10 relatórios)** | **397.558** | **4.851** | ≈ 388 KiB |

Apoio não-promovível (evidência bruta, JSON/logs de check-runs, cópias de workflows, árvores
resolvidas): `i008/` tem 93 arquivos / 2.188 KiB alocados, `i011/` 196 / 4.232 KiB, `i010/` 86 /
1.546 KiB, `i009/` 46 / 667 KiB, `i012/` 35 / 809 KiB, `i012-posmerge/` 17 / 192 KiB. Estes ficam em
`.workspace/` por natureza; a política os trata como evidência de estação.

## 3. O que já está versionado e cobriria parte do conteúdo

| Fonte versionada | Já diz |
| --- | --- |
| `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` + **§R** (PR #50) | a cadeia de merges 03/12 (#40/#48/#46/#47/#49/#41) com SHA de cada merge, estado atual da `main`, censo das 11 PRs abertas, matriz de superação do snapshot de 02/12 e o inventário de `.workspace/` |
| `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` (PR #48) | causa raiz do I-22, RED→GREEN, regressões |
| `docs/auditorias/RELATORIO-FINAL-N003-2026-12-02.md` e as 6 auditorias N-003 (PR #41) | matriz de prontidão das 23 áreas |
| `docs/auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md` (PR #41) | decisão de merge da #40 |

Ou seja: **a linha do tempo e os números agregados já têm dono canônico** (§R do I-006). O que os
relatórios I-008…I-012 acrescentam de exclusivo é o *protocolo* de cada ato — pré-condições
reconfirmadas antes do pin, o pin em si, a banda de testes no commit de merge, o gate-a-gate do CI,
e os prontuários de preservação. É isso que tem valor histórico, não as tabelas de contagem que se
repetem.

## 4. Dependências de indexação (o que precisa mudar junto)

1. **`docs/README.md`** — índice central: hoje **nenhuma linha** menciona I-008…I-013 (verificado
   por `grep -nE "I-00[89]|I-01[012]"` em `docs/README.md` e `docs/governanca/MAPA-DOCUMENTAL.md`:
   zero ocorrências). Cada documento promovido exige uma linha (padrão atual: operação + resumo +
   cláusula de "não aprova campanha / não publica").
2. **`docs/governanca/MAPA-DOCUMENTAL.md`** §3 — tabela com colunas
   `documento | conteúdo | fonte | estado | dependências | criação`. Promover exige 1–10 linhas novas
   com **estado datado** ("snapshot de 03/12 sobre o SHA X") e dependências apontando a evidência
   local em `.workspace/`.
3. **`docs/contexto/ESTADO-ATUAL.md`** e **`docs/contexto/PROXIMOS-PASSOS.md`** — já citam
   `.workspace/logs/` para estas operações; se os relatórios forem versionados, as referências devem
   passar a apontar o caminho versionado (senão o documento de estado continua dependente de arquivo
   que não sincroniza).
4. **Convenção de nome** — os arquivos de `docs/auditorias/` usam `TIPO-TEMA-OPERACAO-AAAA-MM-DD.md`.
   O item 5 (`RELATORIO-I-011-PR47-PREPARACAO.md`) não tem data; promoveria como
   `RELATORIO-I-011-PR47-PREPARACAO-2026-12-03.md`.
5. **Gate automatizado** — **não existe**. Nenhum módulo em `tools/tests/` referencia
   `docs/README`, `MAPA-DOCUMENTAL`, `docs/auditorias` ou `DOCUMENTACAO` (busca em 58 módulos; a única
   citação a `docs/` é `tools/tests/test_tenant_contracts.py:91`, que hasheia o fixture
   `docs/fixtures/fixture-editorial-marca-salao.json`). Portanto índice quebrado não falha em CI; a
   verificação é a manual de `DOCUMENTACAO.md` §4.4. Isso agrava o risco de promover 10 arquivos e
   indexar 3.

## 5. Riscos concretos

| Risco | Detalhe | Severidade |
| --- | --- | --- |
| Duplicação | §R.2/§R.3 do I-006 e os relatórios I-010/I-011/I-012 afirmam as mesmas integrações, SHAs e bandas. `DOCUMENTACAO.md` §5 manda duplicação virar **resumo + link**, não cópia. | alta |
| Volume | +4.851 linhas / 388 KiB de uma vez, contra 1.286 linhas da própria PR #50; revisor humano não consegue diff de 5 mil linhas de prosa. | alta |
| Obsolescência | Cada relatório é snapshot de um SHA específico. Promovidos crus, passam a ler-se como estado atual — exatamente o defeito que a §R corrigiu no I-006. | alta |
| Âncora em `.workspace/` | Todos citam caminhos locais de estação (`<RAIZ>/.workspace/logs/...`), que não sincronizam. Promovidos, precisam declarar a limitação (§7). | média |
| Ampliação de escopo da #50 | A #50 é "consolidação documental I-006". Anexar I-008…I-012 mudaria o objeto da PR e reacenderia os conflitos de índice com as branches N-003. | alta |
| Conflito de índice | As duas linhas de trabalho (I-006 e N-003) já colidiram duas vezes: I-012 resolveu 4 conflitos, I-013 resolveu 2. Mais arquivos = mais linhas nos mesmos dois tabelões. | média |
| Ruído de hash/licença | Nada aqui toca `tools/tests/test_tenant_contracts.py` (allowlist de 4 SHAs nativos HyperFrames) nem guardrails de mídia, então a promoção não aciona gates de contrato — mas também **não é protegida** por nenhum. | baixa |

## 6. Quatro caminhos possíveis

- **A — Não promover agora (mínimo).** Deixar §R.6 do I-006 como registro público de que a evidência
  existe e onde mora. Custo zero, risco zero, mas outra estação continua sem acesso ao protocolo.
- **B — Promover só os documentos de decisão.** Itens 1 (I-008 gate final) e 4 (I-011 fechamento #47),
  renomeados com data, com nota de época no cabeçalho e 2 linhas em cada índice. ~2.020 linhas.
- **C — Promover os 10 em PR própria.** Registro completo, porém ~4.851 linhas e 10 linhas de índice;
  exige reescrever as sobreposições para não contradisser §R.
- **D — (recomendado) Um documento-consolidação do ciclo 03/12.** Um novo
  `docs/auditorias/RELATORIO-CADEIA-INTEGRACAO-2026-12-03.md` (~350–500 linhas) que **resume** o
  protocolo das seis operações (pré-condições, pin, banda, CI gate-a-gate, preservação), aponta cada
  SHA de merge, e referencia os originais em `.workspace/logs/` declarando que são locais da estação.
  Os 10 relatórios permanecem onde estão. É a forma que `DOCUMENTACAO.md` §5 prescreve
  ("duplicação desnecessária vira resumo + link para a fonte canônica") e mantém a #50 no escopo.

### Recomendação

**D**, precedida do merge da #50 (para não somar mais um documento ao mesmo par de índices em
conflito). Se o titular preferir registro integral, **C** é defensável desde que (i) saia da #50,
(ii) cada arquivo promovido receba cabeçalho de época com o SHA medido, e (iii) as tabelas de
contagem repetidas sejam cortadas em favor do link para §R.

## 7. Pré-requisitos para QUALQUER promoção

1. Cabeçalho de época em cada arquivo: "medido sobre `<SHA>` em `<data UTC>`; não é estado atual".
2. Nota de superação quando um número posterior contradisser o relatório (padrão §R.4).
3. Linhas novas em `docs/README.md` e `docs/governanca/MAPA-DOCUMENTAL.md`, com estado datado.
4. Referências a `.workspace/` sempre acompanhadas da cláusula "por estação, não sincroniza".
5. Varredura manual de links relativos e de glifos estranhos (`DOCUMENTACAO.md` §4.4), já que não há
   gate automatizado.
6. Decisão pendente do titular sobre `DOCUMENTACAO.md` §6 (gate documental de CI): se implementado,
   a promoção passa a ter verificação mecânica e o risco da opção C cai bastante.

## 8. O que a I-013 efetivamente alterou quanto a isto

Nada além desta proposta. Nenhum relatório I-008…I-012 entrou na PR #50; nenhum índice foi editado
para citá-los; nenhum arquivo foi movido de `.workspace/logs/`.

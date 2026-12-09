# K.9 — Validação independente do harness (T-010)

Missão: MKT-FINAL-00B. Etapa K.9. Sessão `30051992-5fc6-4e1f-918b-e375f352f681`.
AttemptId TaskFlow: `80e63614-93ad-4553-bbe6-4189d133faaa`.
Gerado a partir de `k9-observador.json` em 2026-12-08T19:31:14.903Z.

Rótulos: **[medido]** = lido da execução · **[lido]** = verificado no código · **[declarado]** = afirmação de terceiro · **[deduzido]** = inferência · **[não comprovado]** = não exercitado.

## 1. O que esta etapa tinha de provar

A K.8 mediu o harness, mas sempre pelo mesmo caminho: o relatório que o próprio `continuity_runner.py` escreve. Se esse relatório mentisse — por exemplo, declarando `APROVADO` com testes falhando — a matriz da K.8 registraria a mentira como se fosse fato. A K.9 fecha essa porta com dois mecanismos que não compartilham código.

Critérios da tarefa: comparação registrada com os dois mecanismos; fixture deliberadamente falha, fora da suíte de produção, demonstrando que o processo chamador recebe `exit != 0`; nenhuma divergência não explicada entre runner e chamador.

A etapa acrescenta um requisito próprio que o critério não pede: provar que o detector de divergências dispara. Sem isso, "zero divergências" é compatível com "a comparação não comparou nada" — ver §6 e §7.

## 2. Os dois mecanismos

| Mecanismo | O que é | Como é obtido |
| --- | --- | --- |
| **A — runner** | o que o próprio `continuity_runner.py` declara | subprocesso `continuity_runner.py --suite … --mode … --report …`; leitura da última linha JSON do stdout **e** do relatório gravado em disco |
| **B1 — chamador (exit)** | o código de saída que o sistema operacional devolveu ao processo chamador | `subprocess.run(...).returncode`; não pode ser forjado por impressão do runner |
| **B2 — chamador (unittest)** | a mesma suíte carregada e executada por este processo | `importlib` + `unittest.defaultTestLoader` + subclasse própria de `unittest.TestResult`; contadores e conjunto de ids com desfecho são deste processo |
| **B3 — chamador (regra)** | o veredito recalculado a partir dos contadores do relatório | regra do contrato reescrita em `k9-observador.py`, sem importar o runner |

**Independência [lido]:** `k9-observador.py` não importa `continuity_runner` em nenhum ponto. Se importasse, um erro de contagem do runner seria reproduzido no chamador em vez de detectado, e os dois mecanismos deixariam de ser dois.

**B3 não é um terceiro mecanismo.** É uma conferência aritmética do contrato aplicada ao relatório do runner; está listada à parte para que não seja contada como evidência independente de execução.

## 3. Fixtures deliberadamente falhas

As três fixtures vivem em `.workspace/tmp/mkt-final-00/k9-fixture/`, fora de `tools/tests/`. Nenhuma delas é coletada por qualquer suíte de produção, e `tools/tests/` não foi tocado nesta etapa.

| Arquivo | sha256 |
| --- | --- |
| `k9-fixture/suite_so_passa.py` | `efdc8f8f8972b2e34a0d8fc45c348ab0564f59864a456fab725d10fb65d0ee90` |
| `k9-fixture/suite_so_skip.py` | `97a13942a47d0955e7454512b58da132280892791fa0477d30e14abb9f6b278f` |
| `k9-fixture/suite_todos.py` | `6e21e3a4b964b7bbf63b608d34c30f9e039073ab1aacaef72cbceac6812245dd` |

| Fixture | Papel | Composição | Exit esperado |
| --- | --- | --- | --- |
| `suite_todos.py` | prova de falha | 1 aprovado + 1 falha de asserção + 1 erro não tratado + 1 skip obrigatório | 1 (`REPROVADO`) |
| `suite_so_skip.py` | prova de skip obrigatório | 1 aprovado + 1 skip obrigatório | 2 (`INCOMPLETO`) |
| `suite_so_passa.py` | **controle** | 2 aprovados, nada mais | 0 (`APROVADO`) |

O controle existe por uma razão específica: sem ele, um chamador que devolvesse sempre `exit != 0` — por defeito próprio, não por causa da suíte — passaria pela prova de falha sem provar nada. Com `suite_so_passa.py` retornando 0, a diferença entre os três resultados é atribuível às suítes, não ao observador.

## 4. Comparação por execução

Colunas do mecanismo A: o que o runner escreveu. Colunas do mecanismo B: o que este processo mediu.

| ID | Papel | Suíte | Modo | Exit runner | Exit chamador | Total A/B | Falhas A/B | Erros A/B | Skips A/B | Veredito runner | Veredito recalculado | Exit esperado | Atendido |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `F1-fixture-todos` | fixture falha | `suite_todos.py` | regressao | 1 | 1 | 4/4 | 1/1 | 1/1 | 1/1 | REPROVADO | REPROVADO | 1 | True |
| `F2-fixture-so-skip` | fixture skip obrigatório | `suite_so_skip.py` | regressao | 2 | 2 | 2/2 | 0/0 | 0/0 | 1/1 | INCOMPLETO | INCOMPLETO | 2 | True |
| `F3-fixture-so-passa` | fixture controle verde | `suite_so_passa.py` | regressao | 0 | 0 | 2/2 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |
| `R1-runner` | suíte real | `test_continuity_runner.py` | regressao | 0 | 0 | 10/10 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |
| `R2-runner-modos` | suíte real | `test_continuity_runner_modos.py` | regressao | 0 | 0 | 11/11 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |
| `R3-q06f01` | suíte real | `test_qoder_continuity_q06f01.py` | regressao | 0 | 0 | 18/18 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |
| `R4-contabilidade` | suíte real | `test_qoder_continuity_contabilidade.py` | regressao | 0 | 0 | 14/14 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |
| `R5-worktree` | suíte real | `test_qoder_continuity_worktree.py` | regressao | 2 | 2 | 11/11 | 0/0 | 0/0 | 1/1 | INCOMPLETO | INCOMPLETO | 2 | True |
| `R6-confinamento` | suíte real | `test_qoder_continuity_confinamento.py` | regressao | 2 | 2 | 18/18 | 0/0 | 0/0 | 2/2 | INCOMPLETO | INCOMPLETO | 2 | True |
| `R7-plano-de-controle` | suíte real | `test_qoder_continuity_plano_de_controle.py` | regressao | 0 | 0 | 30/30 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |
| `R8-42casos-regressao` | suíte real | `test_qoder_continuity.py` | regressao | 2 | 2 | 42/42 | 0/0 | 0/0 | 1/1 | INCOMPLETO | INCOMPLETO | 2 | True |
| `R9-42casos-homologacao` | suíte real | `test_qoder_continuity.py` | homologacao | 0 | 0 | 42/42 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |
| `R10-q06f01-worktree` | suíte real | `test_qoder_continuity_q06f01.py` | regressao | 0 | 0 | 18/18 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |
| `R11-42casos-homologacao-worktree` | suíte real | `test_qoder_continuity.py` | homologacao | 0 | 0 | 42/42 | 0/0 | 0/0 | 0/0 | APROVADO | APROVADO | 0 | True |

## 5. Divergências entre runner e chamador

Total de divergências registradas: **0**.

Nenhuma execução apresentou diferença entre o que o runner declarou e o que o chamador mediu, em nenhum dos campos comparados.

## 6. Não-vacuidade da comparação

"Nenhuma divergência" também é o que sai quando a comparação não compara nada. A tabela abaixo registra, por execução, quantos pontos foram efetivamente confrontados e quantos casos cada lado realmente produziu.

| ID | Pontos confrontados | Casos no relatório do runner | Casos coletados pelo chamador | Ids e desfechos idênticos | Amostra de ids |
| --- | --- | --- | --- | --- | --- |
| `F1-fixture-todos` | 15 | 4 | 4 | True | `test_k9_01_passa`, `test_k9_02_falha_de_assercao`, `test_k9_03_erro_nao_tratado` |
| `F2-fixture-so-skip` | 15 | 2 | 2 | True | `test_k9_01_passa`, `test_k9_02_skip_obrigatorio` |
| `F3-fixture-so-passa` | 15 | 2 | 2 | True | `test_k9_01_passa`, `test_k9_02_passa` |
| `R1-runner` | 15 | 10 | 10 | True | `test_01_suite_verde_aprova`, `test_02_uma_assertion_falhando_reprova`, `test_03_excecao_nao_tratada_reprova` |
| `R2-runner-modos` | 15 | 11 | 11 | True | `test_M01_diagnostico_verde_nao_e_aprovacao`, `test_M02_diagnostico_com_falha_nao_e_aprovacao`, `test_M03_diagnostico_com_obrigatorio_omitido_nao_e_aprovacao` |
| `R3-q06f01` | 15 | 18 | 18 | True | `test_k7_01_blockers_corrompido_nao_vira_circuito_fechado`, `test_k7_02_blockers_corrompido_com_resultado_comum`, `test_k7_03_blockers_sem_chave_circuit` |
| `R4-contabilidade` | 15 | 14 | 14 | True | `test_j01_circuito_fechado`, `test_j02_primeiro_bloqueio`, `test_j03_segundo_bloqueio_equivalente` |
| `R5-worktree` | 15 | 11 | 11 | True | `test_w01_checkout_principal`, `test_w02_worktree`, `test_w03_subdiretorio` |
| `R6-confinamento` | 15 | 18 | 18 | True | `test_k6_01_junction_legitima_dentro_da_raiz`, `test_k6_02_junction_para_fora_da_raiz`, `test_k6_03_symlink_legitimo_dentro_da_raiz` |
| `R7-plano-de-controle` | 15 | 30 | 30 | True | `test_P01_fixture_propria_e_bem_formada_e_sem_identidade_real`, `test_P02_ausencia_recusa_comando_obrigatorio_com_searched_e_hint`, `test_P03_ausencia_nao_bloqueia_comando_nao_obrigatorio` |
| `R8-42casos-regressao` | 15 | 42 | 42 | True | `test_ctx01_cwd_diferente`, `test_ctx02_raiz_com_espacos`, `test_ctx03_caminho_absoluto_historico` |
| `R9-42casos-homologacao` | 15 | 42 | 42 | True | `test_ctx01_cwd_diferente`, `test_ctx02_raiz_com_espacos`, `test_ctx03_caminho_absoluto_historico` |
| `R10-q06f01-worktree` | 15 | 18 | 18 | True | `test_k7_01_blockers_corrompido_nao_vira_circuito_fechado`, `test_k7_02_blockers_corrompido_com_resultado_comum`, `test_k7_03_blockers_sem_chave_circuit` |
| `R11-42casos-homologacao-worktree` | 15 | 42 | 42 | True | `test_ctx01_cwd_diferente`, `test_ctx02_raiz_com_espacos`, `test_ctx03_caminho_absoluto_historico` |

[medido] Pontos confrontados por execução: 15 em todas as 14 execuções — nenhuma execução comparou menos.

[medido] Carga das suítes pelo próprio chamador (B2): nenhuma execução falhou ao importar ou coletar a suíte.

## 7. Auto-prova do detector (controle negativo da própria K.9)

Antes de confiar em "zero divergências", a função `confrontar()` do observador foi exercitada contra a mesma entrada real, corrompida campo por campo. A função comparadora não foi reimplementada para este teste — é a mesma do fluxo real; só a entrada muda.

Linha de base (entrada íntegra, `suite_todos.py`): `exitCode` do relatório = **1**, `returncode` observado = **1**, veredito = **REPROVADO**, 15 pontos confrontados, **0** divergências. Ou seja: com a entrada correta o detector fica calado.

| Corrupção aplicada | Esperava detectar | Detectou | Faltou | Resultado |
| --- | --- | --- | --- | --- |
| (nenhuma) entrada real íntegra | 0 campo(s) | 0 campo(s) | (nenhum) | **silencioso, como devia** |
| exitCode do relatório forjado 1 -> 0 | 1 campo(s) | 3 campo(s) | (nenhum) | **detectada** |
| veredito do relatório forjado REPROVADO -> APROVADO | 1 campo(s) | 2 campo(s) | (nenhum) | **detectada** |
| uma falha apagada do relatório (failed 1 -> 0) | 1 campo(s) | 2 campo(s) | (nenhum) | **detectada** |
| um erro apagado do relatório (errors 1 -> 0) | 1 campo(s) | 2 campo(s) | (nenhum) | **detectada** |
| um skip apagado do relatório | 2 campo(s) | 3 campo(s) | (nenhum) | **detectada** |
| o total reduzido em 1 | 1 campo(s) | 2 campo(s) | (nenhum) | **detectada** |
| os aprovados inflados em 1 | 2 campo(s) | 2 campo(s) | (nenhum) | **detectada** |
| um caso removido da lista de casos | 1 campo(s) | 1 campo(s) | (nenhum) | **detectada** |
| desfecho de uma falha reescrito para pass | 1 campo(s) | 1 campo(s) | (nenhum) | **detectada** |
| o relatório em disco simplesmente ausente | 1 campo(s) | 3 campo(s) | (nenhum) | **detectada** |
| stdout divergindo do relatório em disco (exitCode) | 2 campo(s) | 2 campo(s) | (nenhum) | **detectada** |
| stdout divergindo do relatório em disco (verdict) | 1 campo(s) | 1 campo(s) | (nenhum) | **detectada** |
| o chamador vendo todos os casos como pass | 1 campo(s) | 1 campo(s) | (nenhum) | **detectada** |
| o chamador contando 99 testes | 1 campo(s) | 1 campo(s) | (nenhum) | **detectada** |
| o veredito recalculado pelo chamador forjado | 2 campo(s) | 2 campo(s) | (nenhum) | **detectada** |

[medido] 16 casos: a entrada íntegra não disparou e as 15 corrupções dispararam. Reprovados: **0**.

Que uma única corrupção dispare mais de um campo é esperado e desejável: as asserções não são independentes entre si — `exitCode` entra no confronto com o `returncode`, com o veredito recalculado e com a linha do stdout, então uma mentira sobre ele aparece em três lugares. Isso aumenta a chance de pegada, não o número de verificações independentes.

## 8. Prova de que o chamador recebe a falha

| Fixture | Exit que o chamador recebeu | Veredito do runner | Contadores do chamador (aprovados/falhas/erros/skips) |
| --- | --- | --- | --- |
| `suite_todos.py` | **1** | REPROVADO | 1/1/1/1 |
| `suite_so_skip.py` | **2** | INCOMPLETO | 1/0/0/1 |
| `suite_so_passa.py` | **0** | APROVADO | 2/0/0/0 |

[medido] A fixture deliberadamente falha devolveu `exit = 1` ao processo chamador. A fixture só com skip obrigatório devolveu `exit = 2`. A fixture de controle devolveu `exit = 0`. Os três valores são distintos e cada um corresponde ao desfecho real da sua suíte, o que exclui tanto um chamador que sempre falha quanto um chamador que sempre aprova.

## 9. O que esta etapa não comparou

- **[não comprovado]** `simulated` e `unproven`: o observador não recalcula essas classificações. Elas dependem de marcação própria dos testes, não de contagem do `unittest`, e a K.8 já as mediu pela via do runner.

- **[não comprovado]** `durationS`, `startedUtc`, `finishedUtc` e os hashes `target`/`baseline`/`suite` do relatório: são metadados de proveniência, não resultado de teste, e não fazem parte do critério da tarefa.

- **[não comprovado]** os modos `comparativa` e `diagnostico`: a K.9 exercitou `regressao` e `homologacao`. Os outros dois modos têm cobertura própria em `test_continuity_runner_modos.py`, que foi executada aqui como suíte, não como alvo de comparação.

- **[não comprovado]** as suítes de 18 casos (`synthetic_tests.py`, `regression_qoder04.py`): não são `unittest` e escrevem o próprio JSON, portanto não passam pelo runner. Estão fora do escopo dos dois mecanismos.

## 10. Ambiente e artefatos

| Item | Caminho | sha256 |
| --- | --- | --- |
| Runner oficial | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py` | `96050355ba721631b9e60ea8f14273148abfcb7d41157f420ce4cf1568083d93` |
| Candidato D | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Driver ativo A | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-foundation/continuity/qf.py` | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |

Ambiente: python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO.

Artefatos desta etapa:

- `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k9-observador.json` — medições brutas das 14 execuções.
- `.workspace/logs/mkt-final-00/k9-auto-prova.json` — controle negativo do detector.
- `.workspace/tmp/mkt-final-00/k9-auto-prova.py` — o script do controle negativo.
- `.workspace/logs/mkt-final-00/k9/` — um relatório do runner por execução, mais o relatório `auto-prova-baseline.json` usado no §7.
- `.workspace/tmp/mkt-final-00/k9-temp/` — TEMP/TMP/TMPDIR redirecionados.

## 11. Concordância com a matriz da K.8

A K.9 reexecutou as mesmas suítes de produção por um caminho diferente do da K.8 — cada suíte
foi rodada pelo runner **e** dentro do processo do observador, cerca de vinte minutos depois da
matriz. Os números bateram campo por campo, sem exceção.

| Suíte | K.8 (total, skips, opcionais pulados, exit) | K.9 |
| --- | --- | --- |
| `test_continuity_runner.py` | 10, 0, 0, 0 (raiz) · 10, 0, 0, 0 (worktree) | 10, 0, 0, 0 |
| `test_continuity_runner_modos.py` | 11, 0, 0, 0 · 11, 0, 0, 0 | 11, 0, 0, 0 |
| `test_qoder_continuity.py` (regressão) | 42, 1, 0, 2 · 42, 1, 0, 2 | 42, 1, 0, 2 |
| `test_qoder_continuity.py` (homologação) | 42, 0, 0, 0 · 42, 0, 0, 0 | 42, 0, 0, 0 · 42, 0, 0, 0 |
| `test_qoder_continuity_confinamento.py` | 18, 2, 0, 2 · 18, 2, 0, 2 | 18, 2, 0, 2 |
| `test_qoder_continuity_contabilidade.py` | 14, 0, 0, 0 · 14, 0, 0, 0 | 14, 0, 0, 0 |
| `test_qoder_continuity_plano_de_controle.py` | 30, 0, 0, 0 · 30, 0, 0, 0 | 30, 0, 0, 0 |
| `test_qoder_continuity_q06f01.py` | 18, 0, 0, 0 · 18, 0, 0, 0 | 18, 0, 0, 0 · 18, 0, 0, 0 |
| `test_qoder_continuity_worktree.py` | 11, 1, 0, 2 · 11, 1, 0, 2 | 11, 1, 0, 2 |

**[medido]** Nenhuma divergência entre as duas etapas em nenhum dos quatro campos, para nenhuma
suíte. Isso fortalece retroativamente a K.8: a matriz dela não era apenas autodeclaração do
runner, porque um mecanismo independente chegou aos mesmos números.

## 12. Ressalvas

**R1 — o resíduo é idempotente, não acumulativo.** A K.8 registrou 347 arquivos órfãos em
`.workspace/tmp/qoder-continuity-tests/` (115 em `confinamento`, 232 em `plano-de-controle`) e
atribuiu isso à ausência de `tearDown`. A K.9 reexecutou as mesmas suítes e a contagem ficou
**exatamente 347**, com todos os arquivos reescritos entre `19:28:35Z` e `19:28:51Z` — ou seja, o
conjunto é função do conjunto de testes, não do número de execuções, porque o `setUp` remove a
base do teste antes de recriá-la. A ressalva R1 da K.8 permanece como dívida de higiene e como
correção devida na K.10, mas deixa de ser risco de crescimento. **[medido]**

**R2 — os dois mecanismos são duas execuções, não duas leituras de uma execução.** O chamador
executa a suíte uma segunda vez, dentro do próprio processo. A concordância é, portanto,
concordância entre duas execuções independentes — o que é mais forte do que duas leituras de uma
mesma execução, mas também significa que uma suíte sensível a ordem ou a estado poderia divergir
por motivo alheio ao runner. Nenhuma divergiu. Consequência colateral medida: os subprocessos do
driver disparados dentro dos casos CTX rodaram em dobro nesta etapa. **[medido]**

**R3 — reuso de módulo entre execuções do observador.** As suítes são carregadas com nome derivado
do hash do caminho, então `test_qoder_continuity.py` é reexecutado sobre o mesmo nome em
`R8`/`R9`/`R11`, com `exec_module` recompilando o módulo. Constante de módulo mutável que guardasse
estado entre execuções poderia vazar de uma para a seguinte. Não é o caso observado: `R9` e `R11`
concordam entre si e com o runner. **[lido]** para o mecanismo, **[medido]** para o resultado.

**R4 — a auto-prova testa o detector, não o runner.** O §7 demonstra que `confrontar()` dispara
diante de divergência. Não demonstra que o runner esteja correto em geral; demonstra que a
concordância medida no §5 tem conteúdo. **[lido]**

**R5 — a classificação de skip opcional não foi exercitada por suíte de produção.** Em todas as 14
execuções `optionalSkipped = 0`. **[lido]**: `grep` em `tools/tests/` só encontra `OPTIONAL_TESTS`
atribuído dentro de uma *string* de suíte sintética (`test_continuity_runner.py:100`), nunca no
nível de módulo de uma suíte real. O caminho "skip opcional não derruba o veredito" continua coberto
apenas pelas suítes sintéticas internas do `test_continuity_runner.py`, não por uma suíte de
produção — lacuna que a K.10/K.11 precisam endereçar se a matriz de modos tiver de valer para as
suítes reais.

**R6 — homologação de D continua não declarada.** A K.9 não muda isso. Permanecem os skips
obrigatórios por privilégio de estação: 1 em `test_qoder_continuity_worktree.py`, 2 em
`test_qoder_continuity_confinamento.py`, 1 em `test_qoder_continuity.py` modo regressão. **[medido]**

**R7 — temporários.** `k9-temp/` terminou vazio (0 arquivos): as suítes reais usam o próprio
`TMPBASE` validado, não o `TEMP` herdado. O redirecionamento estava ativo e foi registrado por
execução. **[medido]**

## 13. Parecer

**Critério 1 — comparação registrada com os dois mecanismos.** Atendido. 14 execuções × 15 pontos
de confronto = 210 comparações efetivas, gravadas com os valores dos dois lados em
`k9-observador.json`. O mecanismo A (runner: stdout + relatório em disco) e o mecanismo B
(`returncode` do sistema operacional + `TestResult` próprio do chamador) não compartilham código:
o observador não importa `continuity_runner`. **[medido]**

**Critério 2 — fixture deliberadamente falha, fora da suíte de produção, demonstrando que o
processo chamador recebe `exit != 0`.** Atendido. `suite_todos.py` devolveu `exit = 1` ao chamador,
com 1 falha de asserção e 1 erro não tratado; vive em `.workspace/tmp/mkt-final-00/k9-fixture/`,
fora de `tools/tests/`, e `tools/tests/` não foi modificado nesta etapa. A fixture de controle
`suite_so_passa.py` devolveu `exit = 0`, o que exclui a hipótese de um chamador que falha sempre.
**[medido]**

**Critério 3 — nenhuma divergência não explicada entre runner e chamador.** Atendido com folga:
zero divergências em absoluto, e a capacidade de detectar foi provada por 15 corrupções que todas
dispararam, com a entrada íntegra ficando calada. **[medido]**

**Veredito da K.9: aprovado, com as ressalvas R1–R7.** O harness de continuidade é confiável: o
que o `continuity_runner.py` declara é o que o processo chamador observa, em exit code, falhas,
erros, skips, resultado do unittest e relatório estruturado. As correções de exit code feitas na
K.2 valem sob observação independente, e a matriz da K.8 deixa de ser autodeclaração.

Nada aqui autoriza homologar o candidato D (R6) nem altera as proibições da missão: sem push, sem
merge, sem PR, sem deploy, sem publicação, sem automação nova, sem allowlist, sem API paga.



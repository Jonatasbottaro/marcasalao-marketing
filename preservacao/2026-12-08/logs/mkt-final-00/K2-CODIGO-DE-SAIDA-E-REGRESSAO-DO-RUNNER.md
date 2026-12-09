# K.2 — Semântica do código de saída e regressão do próprio runner

Missão: MKT-FINAL-00B. Etapa K.2 (T-003). Prioridade P1.
Worktree: `.workspace/worktrees/f00c`. Data: 2026-12-08.

## 1. Defeito medido (linha de base RED)

A suíte de 42 casos era executada com `python <arquivo>`. Nesse modo o bloco `__main__`
não chamava `sys.exit`, então o processo devolvia 0 mesmo com falhas.

| Invocação | Resultado do unittest | Código de saída | Leitura |
| --- | --- | --- | --- |
| `python test_qoder_continuity.py` | `FAILED (failures=26, skipped=2)` | `EXIT_DIRETO=0` | **[medido]** aprovação falsa |
| `python -m unittest test_qoder_continuity` | `FAILED (failures=26, skipped=2)` | `EXIT_UNITTEST=1` | **[medido]** correto |

A convenção do repositório (`python -m unittest`) já devolvia o código certo. O defeito era
específico da invocação direta do arquivo.

Segundo vetor de aprovação falsa, encontrado na mesma leitura: `Base.record()` gravava
`"verdict": "PASS"` e imprimia `[PASS]` **no momento do registro**, isto é, antes de o teste
terminar. Os três pontos de skip da suíte (linhas 303, 317 e 587) chamam `record()` e em
seguida `skipTest()`. O manifesto escrito em `QODER_CTX_REPORT` apresentava, portanto, casos
que nunca rodaram como `PASS`.

## 2. Mecanismo criado

`tools/continuity_runner.py` — ponto de entrada canônico das suítes de continuidade.

| Código | Veredito | Condição |
| --- | --- | --- |
| 0 | `APROVADO` | sem falha, sem erro, sem skip obrigatório |
| 1 | `REPROVADO` | falha de assertion ou erro não tratado |
| 2 | `INCOMPLETO` | teste obrigatório omitido ou pulado |
| 3 | `CONFIGURACAO_AUSENTE` | falta insumo obrigatório (suíte, linha de base) |
| 4 | `INTERROMPIDO` | execução interrompida antes do fim |
| 5 | `INCONSISTENTE` | o relatório gravado contradiz o veredito calculado |

Propriedades que o runner garante:

- o veredito vem do resultado do `unittest`, nunca da autodeclaração da suíte (`RESULTS[].verdict`
  é "PASS" por construção e por isso não é usado como sinal);
- `passed = total - failed - errors - skipped` — **SKIP nunca é contabilizado como PASS**;
- a gravação do relatório não decide o código de saída: falha de escrita vira `reportError` e o
  `exitCode` continua sendo o da suíte;
- depois de gravar, o runner relê o arquivo e compara `exitCode` e `verdict`; divergência vira
  `INCONSISTENTE` em vez de deixar um relatório mentiroso no disco;
- o manifesto é sempre impresso em JSON na última linha do stdout, inclusive nos casos de erro.

## 3. Regressão do próprio runner (10 casos obrigatórios)

`tools/tests/test_continuity_runner.py` — suítes sintéticas mínimas, uma por caso.

| # | Caso | Veredito esperado | Resultado |
| --- | --- | --- | --- |
| 1 | suíte inteiramente verde | `APROVADO`, exit 0 | **[medido]** ok |
| 2 | uma assertion falhando | `REPROVADO`, exit ≠ 0 | **[medido]** ok |
| 3 | uma exceção não tratada | `REPROVADO`, exit ≠ 0 | **[medido]** ok |
| 4 | um teste obrigatório omitido | `INCOMPLETO`, exit ≠ 0 | **[medido]** ok |
| 5 | um teste opcional omitido | `APROVADO` + ressalva, exit 0 | **[medido]** ok |
| 6 | vários testes falhando | `REPROVADO`, contagem exata | **[medido]** ok |
| 7 | erro na geração do relatório | exit 0 preservado + `reportError` | **[medido]** ok |
| 8 | interrupção antes do término | `INTERROMPIDO`, exit ≠ 0 | **[medido]** ok |
| 9 | configuração obrigatória ausente | `CONFIGURACAO_AUSENTE`, exit ≠ 0 | **[medido]** ok |
| 10 | relatório incompatível com o código de saída | `INCONSISTENTE`, exit ≠ 0 | **[medido]** ok |

Ciclo red-green:

- **RED** (antes de o runner existir): `Ran 10 tests in 0.790s` / `FAILED (failures=10)` / `EXIT=1`.
  Falha pelo motivo esperado — `nenhum JSON no stdout do runner` —, não por erro de digitação.
- **GREEN**: `Ran 10 tests in 3.126s` / `OK` / `EXIT=0`.

### Prova de que os testes pegam regressão

Mutação deliberada aplicada ao runner: `_veredito()` passou a devolver sempre
`(EXIT_APROVADO, VERDICT_APROVADO)` — a aprovação falsa clássica.

Resultado com o runner mutado: `Ran 10 tests` / `FAILED (failures=6)` / `EXIT_MUTADO=1`.
O caso mais grave capturado foi o 9: `configError` presente, `verdict: APROVADO`, `exitCode: 0`.

Restauração verificada por hash:

- `SHA_ORIGINAL   = d97eb874a4e73ec500710258673ca1d6ef8b6dd8c88373b1f5ba94fc7cd0a1b4`
- `SHA_RESTAURADO = d97eb874a4e73ec500710258673ca1d6ef8b6dd8c88373b1f5ba94fc7cd0a1b4`
- `RESTAURACAO_IDENTICA=SIM`; suíte volta a `Ran 10 tests` / `OK` / `EXIT=0`.

## 4. Correção do harness da suíte de 42 casos

Alterações em `tools/tests/test_qoder_continuity.py`:

1. `record()` passa a gravar `"verdict": "PENDENTE"` e `"test": self._testMethodName`, e imprime
   `[registrado]` em vez de `[PASS]`. O veredito deixa de ser fixado no momento do registro.
2. O bloco `__main__` reconcilia cada caso com o desfecho real do teste que o registrou
   (`PASS` / `SKIP` / `FALHA` / `ERRO`).
3. O manifesto passa a registrar separadamente `total`, `testes`, `testesExecutados`, `passed`,
   `failed`, `errors`, `skipped`, `requiredSkipped`, `optionalSkipped`, `simulated`, `unproven`,
   `exitCode` e `verdict`.
4. `sys.exit(exit_code)` no fim do bloco. A suíte não declara testes opcionais, então todo skip é
   omissão de teste obrigatório: `verdict` é `REPROVADO` (1) com falha ou erro, `INCOMPLETO` (2)
   com qualquer skip, `APROVADO` (0) apenas sem falha, erro ou skip.

O conjunto de métodos é lido **antes** de `run()`: `TestSuite.run()` neutraliza as entradas
consumidas e uma leitura posterior devolveria conjunto vazio (medido: `testes: 0` na primeira
tentativa, `testes: 42` depois da correção).

Nenhum teste de comportamento foi alterado. Nenhuma assertion foi afrouxada.

## 5. Medição após a correção

Execução direta a partir da worktree `f00c`:

```
EXIT_DIRETO=1
{"total": 8, "testes": 42, "passed": 6, "failed": 34, "errors": 0, "skipped": 2,
 "requiredSkipped": 2, "optionalSkipped": 0, "simulated": 1, "unproven": 2,
 "exitCode": 1, "verdict": "REPROVADO"}
```

Reconciliação de vereditos no manifesto gravado:

| Caso | Classe | Veredito reconciliado |
| --- | --- | --- |
| R-01 | REAL | PASS |
| R-05 | REAL | PASS |
| CTX-10 | SIMULACAO | PASS |
| CTX-12 | REAL | PASS |
| CTX-19 | NAO_COMPROVADO | **SKIP** (antes: PASS) |
| CTX-20 | REAL | PASS |
| H-09 | REAL | PASS |
| CTX-14 | NAO_COMPROVADO | **SKIP** (antes: PASS) |

## 6. Limitação em aberto — não é resultado da K.2

As 34 falhas desta execução **não** são regressão da correção. São a validação F22 do candidato D
recusando estado criado dentro da worktree:

```
{'result': 'REFUSED', 'reason': 'raiz-operacional-duplicada',
 'signature': '.workspace/worktrees/<x>/.workspace/',
 'detected': '.../.workspace/worktrees/f00c/.workspace/tmp/qoder-continuity-tests/ctx-tymeixev/state'}
```

A suíte deriva `TMPBASE` de `REPO`, e `find_repo_root()` resolve para a raiz da **worktree**
quando `.git` é um arquivo. O estado temporário passa a viver sob `.workspace/worktrees/f00c/`,
que o F22 reconhece como árvore operacional duplicada e recusa.

Isto é exatamente o objeto da Etapa K.4 ("Corrigir a execução em worktrees autorizadas"), com a
proibição expressa de resolver removendo a validação de F22. O conserto pertence ao harness
(onde os temporários são criados), não ao F22.

**Consequência para a K.2:** está medido que a suíte devolve código não-zero quando há falha.
**Não** está medido que ela devolve 0 quando tudo passa, porque a suíte ainda não consegue
executar verde a partir da worktree. O ramo `APROVADO`/`exit_code = 0` está **[lido]** no
código, não medido. Fechar essa medição é pré-requisito da K.4.

## 7. Artefatos

| Arquivo | Bytes | Linhas | sha256 |
| --- | --- | --- | --- |
| `tools/continuity_runner.py` | 15260 | 389 | `d97eb874a4e73ec500710258673ca1d6ef8b6dd8c88373b1f5ba94fc7cd0a1b4` |
| `tools/tests/test_continuity_runner.py` | 11414 | 294 | `b9f744827aa58d80c7e76e5f344b409cc56671cc061abf10e93724a51d00d3a4` |
| `tools/tests/test_qoder_continuity.py` | 68979 | 1158 | `322a1cac18c71efc5462717b760b090f5cb7d43e22221af47066737aae5584c6` |

`test_qoder_continuity.py` mudou de `efb6a4fb6a73225c849422667fc4af30345b5088dbf5743eee335b40f20d7c59`
(66233 B, 1099 linhas) para o hash acima. A diferença é o harness de relatório e o código de
saída; os 42 casos de comportamento e suas assertions estão preservados.

Evidências brutas em `.workspace/tmp/mkt-final-00/`:

- `k2-red-runner.txt` — RED dos 10 testes
- `k2-red-direto.txt` / `k2-red-unittest.txt` — linha de base do defeito
- `k2-green/suite42-corrigida.txt` — execução da suíte após a correção
- `k2-green/suite42-corrigida.json` — manifesto reconciliado
- `k2-green/continuity_runner.py.bak` — cópia usada na prova de mutação

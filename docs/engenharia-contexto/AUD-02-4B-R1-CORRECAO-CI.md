# MS-PILOT-CI-2007 — AUD-02.4B-R1: correção do CI do piloto

**Projeto:** Marca Salão Marketing. **Data:** 23/12/2026. **Idioma:** português brasileiro.
**Branch:** `experiment/aud-02-4b-context-pilot` (worktree `.workspace/worktrees/aud024b-pilot`).
**SHA inicial:** `4a18386d238c1416884268dfedd70f59cbdcc763`. **SHA final:** no topo da branch após esta correção (conferir no Git).
**Base documental:** `docs/aud-02-1-context-inventory` @ `6accc831`; `main`/`origin/main` @ `4c009a64`.

---

## 1. Resumo executivo

O CI do piloto falhou nos dois jobs (Ubuntu e Windows) não por causa da compilação TypeScript, como o diagnóstico anterior feito na IDE supôs, e sim no Step 11 (`python tools/release_check.py --skip-ts --json`), ao carregar o módulo de testes experimental `test_context_pilot`. O worker do runner central monta `sys.path` com `tools/` e `tools/tests/`, mas **não** com a raiz do repositório; o teste importava `tools.experiments.context_pilot.indexer`, o que exige a raiz. Resultado: `unittest.loader._FailedTest` com `ModuleNotFoundError: No module named 'tools'`.

A correção segue a convenção dominante do projeto: o teste insere `tools/` no `sys.path` e importa `experiments.context_pilot.indexer` como módulo de topo. Foi adicionada regressão permanente que reproduz exatamente o `sys.path` do worker, e o runner passou a emitir diagnóstico sanitizado (fase, tipo, mensagem, cauda do traceback) para falhas de carregamento e de execução, além de um fallback detalhado quando o worker cai. As validações locais e o CI pós-correção são registrados nas seções 15–17.

## 2. Estado inicial

| Item | Valor |
| --- | --- |
| `<RAIZ>` | resolvida nesta estação (caminho literal apenas no handoff) |
| Worktree do piloto | `.workspace/worktrees/aud024b-pilot`, branch `experiment/aud-02-4b-context-pilot` |
| HEAD local = remoto | `4a18386d238c1416884268dfedd70f59cbdcc763` |
| Branch documental | `docs/aud-02-1-context-inventory` @ `6accc831` (não integrada) |
| `main` / `origin/main` | `4c009a6401d2603ef3c2b832949571db3e004ac6` |
| Checkout principal | `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d`, 13 HTMLs e `.abacusai/` preservados |
| Worktrees | 21 (20 anteriores + `aud024b-pilot`) |
| Alterações locais | nenhuma na worktree do piloto antes desta missão |
| Operações Git pendentes | nenhuma |
| Espaço livre em D: | 348,8 GB no início |

## 3. Falha original

- **SHA:** `4a18386d…`; **run:** `51430803003`; **evento:** `push`.
- **Jobs:** `ubuntu-latest · render real` (`158922937201`) e `windows-latest · render real` (`158922936744`), ambos `failure`.
- **Duração:** job Windows 6m01s; muito abaixo dos ~70 min de um render completo, o que já indicava falha antes dos testes audiovisuais.
- **Anotação pública disponível na época:** `failure` no arquivo do workflow, linha 123/121, `Process completed with exit code 1`. A linha apontava para o início do passo “Instalar e compilar a ponte TypeScript”.

## 4. Evidência obtida nos logs autenticados

O titular consultou os logs completos por uma integração autenticada do GitHub e informou:

- Nos dois jobs, o passo que falhou foi o **Step 11 — “Verificacao unica de release (tools/release_check.py)”**.
- Os testes TypeScript da platform terminaram com **zero falhas** nos dois ambientes.
- Nos dois logs consta `test_context_pilot (unittest.loader._FailedTest.test_context_pilot)`.

Os logs completos não são acessíveis anonimamente nesta estação (a página exige autenticação); a evidência acima é a fornecida pelo titular. O traceback completo foi reproduzido localmente (seção 7).

## 5. Divergência em relação ao diagnóstico anterior

| Aspecto | Diagnóstico anterior (IDE) | Evidência autenticada |
| --- | --- | --- |
| Passo | “Instalar e compilar a ponte TypeScript” | Step 11, `release_check.py` |
| Causa | falha genérica de `npm ci/build/test` | `_FailedTest` de `test_context_pilot` |
| Testes TypeScript | suspeitos | zero falhas |
| Natureza | ambiental/indefinida | falha de importação do módulo de teste |

A linha da anotação do workflow não identifica o comando que falhou; inferir o passo pela linha foi o erro do diagnóstico anterior.

## 6. Reprodução

Reproduzido no SHA original `4a18386d`, antes de qualquer correção, pelo mesmo mecanismo do CI (worker interno do runner):

```text
python tools/run_tests.py --_worker test_context_pilot
→ {"total": 1, "failed": 0, "errors": 1, "skipped": 0, "ok": false,
   "failureNames": ["test_context_pilot (unittest.loader._FailedTest.test_context_pilot)"]}
rc=1
```

O comando `python -B -m unittest tools.tests.test_context_pilot` **passava**, porque ao usar `-m` o diretório atual (raiz) entra em `sys.path`. O worker do runner, porém, executa `python tools/run_tests.py --_worker …`: o `sys.path` recebe `tools/` (linha `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`) e `tools/tests/` (em `_worker`), sem a raiz. Essa diferença explica por que os testes locais anteriores passaram e o CI falhou.

## 7. Traceback original sanitizado

Obtido na reprodução local (stderr do worker), sem caminhos completos:

```text
ERROR: test_context_pilot (unittest.loader._FailedTest.test_context_pilot)
----------------------------------------------------------------------
ImportError: Failed to import test module: test_context_pilot
Traceback (most recent call last):
  File ".../unittest/loader.py", line 141, in loadTestsFromName
    module = __import__(module_name)
  File "<root>/tools/tests/test_context_pilot.py", line 17, in <module>
    from tools.experiments.context_pilot.indexer import (
    ...<6 lines>...
    )
ModuleNotFoundError: No module named 'tools'
```

Evidência local: `.workspace/logs/aud024b-r1/repro-worker-stderr.txt`.

## 8. Causa raiz

**Confirmada:** o módulo de teste experimental importava o pacote `tools`, mas o processo do runner não tem a raiz do repositório em `sys.path` (apenas `tools/` e `tools/tests/`). Como o carregador do `unittest` transforma falha de importação em `_FailedTest`, o erro apareceu como um único teste com erro, sem detalhes no resumo do CI.

Não era: problema de `PYTHONPATH` (nenhum era definido), arquivo ausente no Git (todos os arquivos estavam versionados no SHA), versão do Python (a causa é a montagem de `sys.path`, igual em 3.12/3.13/3.15), ou instabilidade do runner.

## 9. Correções aplicadas

1. **`tools/tests/test_context_pilot.py`:** segue a convenção do projeto (`TOOLS_DIR = parents[1]`, inserção em `sys.path`, `from experiments.context_pilot.indexer import …`). Funciona tanto sob o runner quanto sob `python -m unittest`.
2. **`tools/run_tests.py`:** payload do worker ganhou `failureDetails` (fase `load`/`run`/`worker`, tipo, mensagem sanitizada, cauda do traceback, limite de 10 detalhes); exceções não-`ImportError` durante o carregamento passaram a ser capturadas e reportadas em JSON em vez de derrubar o worker; o fallback de worker sem resultado agora inclui detalhe sanitizado.
3. **`tools/release_check.py`:** nova `failure_details_lines(payload)`, incluída nas mensagens de `TESTES_FALHARAM` para que o CI mostre tipo e mensagem, não só o nome do teste.
4. **`tools/tests/test_run_tests.py`:** regressão de carregamento pelo `sys.path` do worker e testes DIAG-01 a DIAG-10; contagens de fast/smoke atualizadas para 48/44 com comentário datado, após confirmar o inventário real.

## 10. Regressões permanentes

- `ExperimentalModuleLoadingTest.test_context_pilot_loads_with_runner_sys_path`: monta exatamente `tools/tests` e `tools/` no `sys.path`, sem a raiz, carrega `test_context_pilot` e exige **zero** `loader.errors` e casos > 0.
- `WorkerDiagnosticsTest` (DIAG-01…DIAG-10): cobre `ModuleNotFoundError`, `ImportError`, erro de asserção, erro de inicialização, múltiplas falhas, mensagem longa truncada, sanitização de token e caminho fictícios, contrato JSON, propagação ao `release_check` e execução bem-sucedida sem detalhes.
- A prova de carregamento é feita por subprocesso isolado, sem `PYTHONPATH`, sem variáveis `AUD024B_*`, sem Serena, sem índice e sem rede.

## 11. Melhorias de diagnóstico

Antes:

```json
{"ok": false, "failureNames": ["test_context_pilot (unittest.loader._FailedTest.test_context_pilot)"]}
```

Depois (novos campos, compatíveis):

```json
{"ok": false, "failureNames": ["..."],
 "failureDetails": [{"test": "...", "phase": "load", "type": "ModuleNotFoundError",
                     "message": "No module named 'tools'", "tracebackTail": "…"}]}
```

Contratos preservados: `total`, `failed`, `errors`, `skipped`, `durationSeconds`, `ok`, `failureNames` continuam iguais; `failureDetails` é aditivo. Caminhos absolutos e segredos evidentes são removidos. O `release_check.py --json` passa a expor esses detalhes na falha.

## 12. Revisão do indexador

| Verificação | Resultado | Evidência/observação |
| --- | --- | --- |
| Compatibilidade com Python 3.12 | **PASS (estática)** | Usa apenas `dataclasses`, `sqlite3`, `pathlib`, `re`, anotações com `from __future__`; nenhum recurso exclusivo de 3.13+. Prova em runtime 3.12 depende do CI (a estação tem 3.15 e o piloto usou 3.13). |
| FTS5 disponível | **PASS** | Confirmado funcionalmente em banco temporário (SQLite 3.53.4). |
| Dependências externas obrigatórias | **NENHUMA** | Biblioteca padrão apenas. |
| Inicialização do banco | **PASS** | `_schema` com `IF NOT EXISTS`; versão de esquema em `meta`. |
| Fechamento de conexões | **PASS** | `ContextIndex.close`/`__exit__`; correção da AUD-02.4B manteve a conexão do chamador. |
| Transações | **PASS** | Uma transação por arquivo; `commit` ao final do build. |
| Recuperação após erro | **PASS** | Interrupção simulada retomada; erro por arquivo registrado sem abortar. |
| Atualização incremental | **PASS** | 354 inalterados em 0,4 s. |
| Arquivos removidos | **PASS** | Teste sintético (`removed = 1`). |
| Arquivos renomeados | **PASS** | Teste sintético (`renamed = 1`, registro em `renames`). |
| Encoding | **PASS** | UTF-8 com substituição controlada; arquivo inválido indexado sem abortar. |
| Acentuação | **PASS** | `unicode61 remove_diacritics 2`. |
| CRLF/LF | **PASS** | Consultas equivalentes; normalização só na contagem de linhas. |
| Separação de worktrees | **PASS** | Fixture de duas árvores; conteúdo externo não recuperado. |
| Identificação do corpus/SHA | **PASS** | `corpus_id`, `source_sha` em `meta`. |
| Diretórios excluídos | **PASS** | `.git`, `.workspace`, `.abacusai`, `.agents`, `node_modules`, `.env*` etc.; novo teste recusa manifesto com caminho excluído. |
| Índices obsoletos | **PARCIAL** | Atualização detecta mudanças; não há alerta automático de índice velho na consulta. |
| Escrita nos documentos indexados | **NENHUMA** | Teste compara bytes antes/depois. |
| Caminho fora da raiz | **PASS** | Novo guard `commonpath` + teste com manifesto `../outside-aud024b.md` (erro registrado, nada indexado). |
| Hash adulterado no manifesto | **PASS** | Novo teste recusa hash divergente. |

Defeitos corrigidos nesta missão: caminho não confinado e caminho excluído aceitos via manifesto; hash do manifesto não reconferido contra o arquivo (este último já existia e ganhou teste explícito). O índice não foi integrado ao sistema de produção.

## 13. Revisão do Serena

| Item | Evidência (AUD-02.4B, revalidada em 23/12/2026) |
| --- | --- |
| Instalado | Sim, `serena-agent` 2.1.0 em `.workspace/tools/aud024b-pilot/serena-venv` (PyPI) |
| Versão em execução | `Serena 2.1.0` (`serena --version`; o sufixo de build reflete o checkout Git ambiente, não uma versão diferente) |
| Origem | `oraios/serena`, licença GPL-3.0-or-later + MIT (SolidLSP) |
| Iniciou | Sim; sessões MCP stdio encerraram com shutdown limpo dos LSPs |
| Indexação real | Sim, 350 s; Pyright, TypeScript LS, HTML LS e Marksman |
| Linguagens exercitadas | Python, TypeScript, HTML, Markdown |
| MCP efetivamente usado | Sim: `find_symbol`, `find_referencing_symbols`, `search_for_pattern` (13 chamadas medidas) |
| Dependências | Python 3.13.18 confinado via uv; language servers via uvx/npm do próprio Serena |
| Limitações | Python do sistema não suportado; ~125,2 MB de cache do projeto (medição R1); custo de segundos por chamada; busca genérica muito ruidosa |
| Evidências | `.workspace/benchmarks/aud024b-pilot/results-C.json`, `.workspace/tools/aud024b-pilot/serena-projects/` |

Nenhuma reinstalação, atualização ou ampliação de permissão foi feita nesta missão.

## 14. Revisão das métricas

### 14.1 Cenários S01–S20 (AUD-02.4B)

| ID | Estado | ID | Estado |
| --- | --- | --- | --- |
| S01 | COMPROVADO | S11 | PARCIAL |
| S02 | COMPROVADO | S12 | NAO_EXECUTADO |
| S03 | COMPROVADO | S13 | COMPROVADO |
| S04 | COMPROVADO | S14 | COMPROVADO |
| S05 | COMPROVADO | S15 | PARCIAL |
| S06 | COMPROVADO | S16 | COMPROVADO |
| S07 | COMPROVADO | S17 | COMPROVADO |
| S08 | COMPROVADO | S18 | COMPROVADO |
| S09 | COMPROVADO | S19 | COMPROVADO (FTS5) |
| S10 | COMPROVADO | S20 | COMPROVADO |

### 14.2 Benchmarks B01–B12

- Linha de base, corpus congelado (`a22bb59152635bf8`), SHA `6accc831`, manifesto, ground truth e resultados A/B/C/D existem em `.workspace/benchmarks/aud024b-pilot/`.
- Calibração e avaliação: o ground truth foi feito antes dos benchmarks; a única correção (B06) está registrada e as modalidades afetadas foram reexecutadas.
- Repetições: 5 para A/B, 3 para C (declarado).
- Resultados permanecem válidos: nenhum defeito do indexador afetou as medições (os guards acrescentados não mudam arquivos válidos do corpus e não havia renomeações no corpus real).
- Continuam como **ESTIMATIVA**: tokens (não medidos); redução de créditos (não demonstrada).
- Continuam **BLOQUEADOS/INCONCLUSIVOS**: concorrência real (S11/S12) e contagem real de tokens.

## 15. Prova de portabilidade

Executada em dois ambientes: (1) worktree do piloto, com ambiente já existente; (2) **árvore limpa** `aud024b-r1-clean`, criada como worktree destacada no SHA da falha (`4a18386d`), sem Serena, sem banco, sem `.workspace` da missão anterior e sem `PYTHONPATH`; nela a falha foi primeiro reproduzida e depois o patch **apenas de código** foi aplicado (`git apply --include='tools/*'`), sem tocar nos documentos.

| Cenário | Ambiente do piloto | Árvore limpa | Observação |
| --- | --- | --- | --- |
| C01 Importação direta | **PASS** (0,45 s) | **PASS** | `import experiments.context_pilot.indexer` |
| C02 `unittest` por módulo | **PASS** (13,22 s) | **PASS** (10,93 s) | 18 testes |
| C03 Carregamento pelo runner | **PASS** (11,36 s) | **FALHOU antes do patch** (`_FailedTest`); **PASS** depois (18 testes, 13,19 s) | mesma prova do CI |
| C04 Sem `PYTHONPATH` | **PASS** | **PASS** | ambiente filtrado |
| C05 Sem variáveis `AUD024B_*` | **PASS** | **PASS** | ambiente filtrado |
| C06 Sem banco preexistente | **PASS** (70,42 s, corpus completo) | **PASS** (1,95 s, corpus reduzido de 8 documentos, declarado) | índice novo e consulta |
| C07 Sem Serena instalado | **PASS** | **PASS** | nenhum caminho do Serena no ambiente |
| C08 Sem configurações privadas | **PASS** | **PASS** | sem `SERENA_HOME`/configs de IDE |
| C09 Diretório temporário isolado | **PASS** (11,49 s) | **PASS** (10,10 s) | `TEMP`/`TMP` próprios |
| C10 Smoke pelo runner | **PASS** (679 testes, 676 aprovados, 3 skips, 419 s) | NÃO_EXECUTADO | exige build da platform; feito no ambiente do piloto |
| C11 Fast pelo runner | **PASS** (748 testes, 745 aprovados, 3 skips, 1.346,5 s) | NÃO_EXECUTADO | idem |
| C12 Ubuntu e Windows no GitHub Actions | **PASS** | — | run `51444703051`, ambos `success` (Ubuntu 22:34:55Z; Windows 22:45:14Z de 23/12/2026) |

- O tempo de indexação do corpus completo variou entre 261,46 s (AUD-02.4B) e 70,42 s (reconstrução R1), ambos reais; a diferença é ambiental (cache de disco/CPU), não uma correção de medida.
- Evidências: `.workspace/logs/aud024b-r1/portability.json` e `clean-proof.json`.

## 16. Testes

| Comando | Ambiente | SHA/árvore | Duração | Total | Aprovados | Falhas | Erros | Skips |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `unittest tools.tests.test_run_tests` | piloto | working tree sobre `4a18386d` | 5,6 s | 59 | 59 | 0 | 0 | 0 |
| `unittest tools.tests.test_context_pilot` | piloto | idem | ~45 s | 18 | 18 | 0 | 0 | 0 |
| `run_tests.py --smoke --json` | piloto | idem | 419,0 s | 679 | 676 | 0 | 0 | 3 |
| `run_tests.py --fast --json` | piloto | idem | 1.346,5 s | 748 | 745 | 0 | 0 | 3 |
| `validate_docs.py` | piloto | idem | < 5 s | 24 checks | 24 | 0 | 0 | 0 |
| `unittest tools.tests.test_validate_docs` | piloto | idem | ~4 s | 10 | 10 | 0 | 0 | 0 |
| DIAG-01…DIAG-10 | piloto | idem | dentro de `test_run_tests` | 10 | 10 | 0 | 0 | 0 |
| Regressão de carregamento | piloto + limpo | idem | ~0,5 s | 1 | 1 | 0 | 0 | 0 |

O smoke/fast foram executados após `npm ci` e `npm run build` na platform, o procedimento oficial do CI (nenhum lockfile alterado). O `release_check` específico é coberto pelos `ReleaseCheckGateTest` dentro de `test_run_tests`.

## 17. CI

- **SHA anterior (`4a18386d`):** run `51430803003`, ambos os jobs `failure` no Step 11 (`release_check.py`), por `_FailedTest` de `test_context_pilot`.
- **SHA final (`ad1fa123`):** run `51444703051`, evento `push` — `ubuntu-latest · render real` **success** (21:41:29Z → 22:34:55Z) e `windows-latest · render real` **success** (21:41:26Z → 22:45:14Z). O `release_check.py` (Step 11) executou a suíte fast sem a falha anterior; nenhum gate foi desativado.
- **Distinção:** evento `push` (não há PR, portanto não há checks `pull_request`).
- **Evidência local:** `.workspace/logs/aud024b-r1/ci-final-status.json` e `github-state-final.json` (não versionados).

## 18. Limitações

- A execução local do Python 3.12 (versão do CI) não foi feita nesta missão; a compatibilidade é estática (o código não usa recurso exclusivo de 3.13+) e será confirmada pelo CI. O Python da estação é 3.15 e o piloto usou 3.13.
- A árvore limpa recebeu o patch de código por `git apply`; ela é diagnóstica, não um commit.
- Smoke/fast só puderam rodar no ambiente do piloto porque a platform precisa ser compilada; a árvore limpa não tem esse build.
- O CI pode demorar mais de uma hora; o resultado depende dos runners do GitHub.
- O tempo de indexação varia com cache de disco.
- Acessos aos logs autenticados dependem do titular.
- Uma amostra de 5 execuções (A/B) e 3 (C) continua não sendo benchmark de produção.

## 19. Pendências

| ID | Pendência | Estado |
| --- | --- | --- |
| D39 | Manter `failureDetails` como contrato aditivo padrão do runner | recomendado; decisão do titular |
| D40 | Tornar o build local da platform pré-requisito documentado das suítes amplas na estação | recomendado; decisão do titular |
| D41 | Escopo da AUD-02.4C após a correção | depende do CI e do titular |
| P1 | PR Draft das branches documental e experimental | bloqueada (sem cliente GitHub autenticado) |
| P2 | Concorrência real do índice (S11/S12) | não executado |
| P3 | Contagem real de tokens | não executado (sem tokenizer) |
| P4 | Plugin EGM do Antigravity e trusts das IDEs | decisão do titular |
| P5 | Execução local em Python 3.12 | coberta pelo CI |

## 20. Parecer final

- **Causa raiz:** identificada e reproduzida (`ModuleNotFoundError: No module named 'tools'` no worker do runner).
- **Correção:** mínima, na convenção do projeto, sem desabilitar testes ou gates.
- **Regressões:** permanentes, incluindo a reprodução exata do `sys.path` do worker.
- **Diagnóstico:** melhorado de forma aditiva e sanitizada, com propagação ao `release_check`.
- **Validações locais:** validador documental, testes dirigidos, smoke e fast aprovados.
- **CI:** **verde nos dois jobs** no SHA final `ad1fa123` (run `51444703051`, evento `push`), com o mesmo mecanismo que reproduziu a falha anterior.
- **PR:** bloqueada por autenticação, registrada separadamente do resultado técnico.

MS-PILOT-CI-2007 — AUD-02.4B-R1 ENCERRADA
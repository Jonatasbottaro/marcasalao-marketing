# Etapa L — Revalidação do candidato portável (MKT-FINAL-00B, T-014)

Data: 08/12/2026. Branch local `integration/qoder-continuity`, checkout isolado em
`<RAIZ>/.workspace/worktrees/f00c` (`<RAIZ>` = `git rev-parse --show-toplevel` desta estação).
**Nada foi commitado nem enviado** — a autorização de commit é do titular.

Marcas: **[medido]** = saída de comando executado nesta sessão; **[lido]** = texto do arquivo citado;
**[declarado]** = afirmação herdada de documento, não reconfirmada aqui; **[deduzido]** = conclusão
minha a partir de fatos medidos.

## 1. Ambiente medido

| fato | valor |
| --- | --- |
| Python | 3.15.2 **[medido: `platform.python_version()`]** |
| SO | Windows, `os.name = nt`, host lido de `socket.gethostname()` (não publicado) **[medido]** |
| `jsonschema` instalado | **não** (`ModuleNotFoundError`) — por isso as schemas usam validador embutido **[medido]** |
| `platform/dist` | **ausente** — origem dos 5 erros de estação em `test_studio_connections` **[medido]** |
| worktree do candidato | `.workspace/worktrees/f00c` (não é raiz: estado resolve no checkout principal) **[medido]** |
| estado sujo | 30 arquivos `??` + 8 ` M` = **38 linhas** com `git status --porcelain --untracked-files=all`; 27 + 8 = 35 linhas com o colapso padrão (`docs/continuidade/` conta como uma) **[medido 08/12/2026, reexecutado na sub-etapa L.2]**; `git status --short -- .github` = **0 linhas** **[medido]** |

## 2. As 17 dimensões da missão × evidência

Fonte da contagem por módulo: AST estático (`logs/mkt-final-00/l/inventario-estatico.json`) e execução
real. Depois de acrescentada a suíte de exclusão mútua, o conjunto versionado de suítes de continuidade
é **13 arquivos** **[medido: `ls tools/tests/test_*continuity*.py | wc -l` = 13]** e somam **200 casos
(196 ok, 0 falhas, 0 erros, 4 pulados) em 68,878 s** num único processo `unittest`, exit 0
**[medido: `logs/mkt-final-00/l/suites-reload.jsonl`]**. Com `test_run_tests`: 14 módulos, **247 casos,
68,375 s**, exit 0 **[medido]**.

A redação anterior desta seção citava "13 suítes = 242" e "12 suítes = 195". Eram o **mesmo**
conjunto medido antes da exclusão mútua, contado com duas taxonomias (12 de continuidade + posse =
195; essas 13 + `test_run_tests` = 242). A ambiguidade era defeito do relatório, não do código; a
taxonomia fica explícita daqui em diante: **13 suítes de continuidade = 200 casos**, **14 módulos com
`test_run_tests` = 247**.

| # | dimensão | âncora real (suíte :: casos) | resultado medido |
| --- | --- | --- | --- |
| 1 | testes originais (A–J) | `test_qoder_continuity` 42, `_clone_limpo` 14, `_confinamento` 18, `_contabilidade` 14, `_higiene` 7, `_plano_de_controle` 30, `_q06f01` 18, `_worktree` 11, `test_continuity_runner` 10, `test_continuity_runner_modos` 11, `test_continuity_schemas` 14 | 189 casos antes da Etapa L; com posse + mutua são os 200 acima; todos exit 0 **[medido]** |
| 2 | QA-AUTO | **sem âncora com esse nome no repositório** — varredura `grep -rniI "qa-auto\|qa_auto\|qaauto"` em `*.md`, `*.py`, `*.json`, `*.yml`: **0 ocorrências** **[medido]**. O ativo mais próximo é `tools/editorial_qa.py` + `tools/tests/test_editorial_qa.py` | **bloqueio declarado**, não cumprida como dimensão nomeada; ver §9 |
| 3 | testes de contexto | `test_qoder_continuity` → `test_ctx01`…`test_ctx20` (20 casos) | 20/20 OK **[medido]**; repartição real × simulação no §5 |
| 4 | F22 (estado não pode virar worktree / duplicar `.workspace`) | `_worktree::test_w07_workspace_duplicada`, `test_w08_junction`, `test_w09_symlink`, `_confinamento` (18) | OK **[medido]**; a correção de posse não tocou esse caminho |
| 5 | F24 (`history-append` sem `schema`) | `test_qoder_continuity::test_h02_evento_sem_schema_version_recusado`, `test_h01_evento_valido_grava_hash_medido`, `test_h05_caixa_de_resultado_importa`, `test_h10/h11` (idempotência e duplicado divergente) | OK **[medido]** |
| 6 | Q06-F01 (declaração × medição) | `test_qoder_continuity_q06f01` (18 casos, K7-01…K7-18) | OK **[medido]** |
| 7 | portabilidade | `test_qoder_continuity_clone_limpo` (14 casos, C-l01…C-l14) | OK **[medido]**; recusa `plano-de-controle-incompleto` sem inventar identidade (C-l09/C-l10) |
| 8 | escrita atômica | `test_continuity_runner::test_07_erro_de_relatorio_nao_altera_exit_code`, `test_qoder_continuity::test_h13_historico_parcialmente_corrompido`, `_plano_de_controle::test_P11/P12` (corrupção não faz fallback) | OK **[medido]** |
| 9 | exclusão mútua (trava) | **`test_qoder_continuity_mutua` (5 casos de concorrência real entre processos)** + `test_qoder_continuity_posse` (6 de posse) + `test_run_tests` (47, contrato de classificação) | **gap fechado**: 5/5 OK em 4,073 s, exit 0, e **vermelhas contra os mutantescorrespondentes** (§4.1); banda mínima dos 3 módulos: 58 casos, 10,548 s, exit 0 **[medido]** |
| 10 | checkpoint | `_contabilidade::test_j09_encerramento_parcial`, `test_qoder_continuity::test_ctx04_checkpoint_de_outra_estacao`, `test_continuity_schemas::test_s06_state_valida`, `closure-status` em `_q06f01::test_k7_15/k7_16` | OK **[medido]** |
| 11 | circuit breaker | `test_qoder_continuity_contabilidade` (14 casos, J-01…J-14) + `_q06f01::test_k7_01…k7_07` | OK **[medido]**; `breaker-close` exercitado por `_contabilidade::test_j05` **[medido: grep]** |
| 12 | validação de domínio | `domain-check` aparece em `test_qoder_continuity`, `_clone_limpo::test_cl09`, `_plano_de_controle` **[medido: grep por subcomando]** | OK **[medido]** |
| 13 | histórico legado | `test_qoder_continuity::test_h01…test_h17` (17 casos de `RUN-HISTORY.jsonl` v2), `test_h12_leitura_normaliza_linhas_legadas` | OK **[medido]** |
| 14 | recuperação após interrupção | `test_continuity_runner::test_08_interrupcao_nao_aprova`, `_q06f01::test_k7_15_closure_status_sinaliza_estado_sem_carimbo`, `_contabilidade::test_j10_recuperacao_idempotente`, `ctx09` | OK **[medido]** |
| 15 | autorização | `test_qoder_continuity::test_ctx07_conclusao_sem_evidencia`, `test_ctx11_prova_inventada`, `test_ctx20_nenhuma_publicacao`, enum `AUTH_OK` coberto por `test_continuity_schemas::test_s14_recusa_enum_e_const_em_outros_contratos` | OK **[medido]** |
| 16 | revogação | **só `test_continuity_schemas::test_s09_attestation_e_revogacao_validam`** **[medido: grep `attest-revoke` → único módulo]** | **gap G-L-02** (§3): o *subcomando* `attest-revoke` não é executado por nenhuma suíte |
| 17 | validação de caminhos | `_confinamento` 18 casos (K6-01…K6-09c) + `_worktree` 11 casos + `test_ctx13_temp_fora_da_raiz` | OK **[medido]** |

Dimensões de procedimento exigidas pela tarefa:

- **testes negativos** — presentes em todas as 17 dimensões acima; os módulos mais densos são
  `test_qoder_continuity_plano_de_controle` (recusas P02/P11–P20/P28/P29) e `_confinamento`
  (K6-02/04/05a-c/06/07/08*/09b/09c) **[lido: docstrings extraídas por AST]**.
- **red-green para defeitos novos** — feito, um defeito (§4).
- **comando, contagens, exit code e ambiente** — §2, §6, §1.

## 3. Cobertura por subcomando (o que motivou a Etapa L)

Varredura `[medido]` dos 23 subcomandos do driver × menção nas 13 suítes:

| subcomando | cobertura | veredito |
| --- | --- | --- |
| `lock-heartbeat` | **0 menções antes da Etapa L**; hoje `test_qoder_continuity_posse` (POS-01/03/06) **e** `test_qoder_continuity_mutua` (MU-05, em corrida) | lacuna **fechada** nesta etapa |
| `lock-release` | `test_qoder_continuity_posse` (POS-02/03) + **MU-03 em corrida com intrusos** | coberto, inclusive o agendamento `RELEASED`→`NO_LOCK` (§4.1) |
| `lock-acquire` | 4 módulos de contrato + **MU-01 (8 processos) e MU-04 (reivindicação órfã)** | coberto com concorrência real |
| `attest-revoke` | só `test_continuity_schemas` (validação de *schema*, não do comando) | **G-L-02 aberto** |
| `lock-status` | 4 módulos | coberto |
| `domain-check` | 3 módulos | coberto |
| `closure-status` | 3 módulos | coberto |
| `history-verify` | 2 módulos | coberto |
| `breaker-close` | 1 módulo (`_contabilidade::test_j05`) | coberto, fino |

`G-L-01` (heartbeat sem teste) virou os casos POS-01…POS-06 e, na sub-etapa L.2, MU-05. `G-L-02` (revogação só em schema) fica
**registrado como trabalho**, não como cumprido: executar `attest-revoke` de verdade exige atestação
viva, e escrita de atestação é competência do supervisor (§ §11 da missão) — não vou fabricar
atestação real em estado versionado nem no estado vivo desta estação.

## 4. Defeito novo e ciclo red-green (posse da trava)

**Fato lido.** `cmd_lock_heartbeat` e `cmd_lock_release` comparavam **apenas** `runId` com o campo
`runId` da trava, e os dois parsers só aceitavam `--run-id`. O §7 do contrato sempre afirmou que
**posse é o par `(sessionId, runId)`**. Como `lock-status` publica o `runId` do dono, qualquer sessão
que lesse a trava podia renová-la ou apagá-la.

**RED [medido]** — sonda com duas sessões distintas no sandbox `l/posse/`:

| passo | comando | saída antes da correção |
| --- | --- | --- |
| intruso renova | `lock-heartbeat --run-id RUN-A` | `exit=0`, `"result": "HEARTBEATED"` |
| intruso remove | `lock-release --run-id RUN-A` | `exit=0`, `"result": "RELEASED"`, `existsSyncAfter: false` |

Depois da sonda, a suíte nova foi escrita **e executada vermelha** antes de mexer no driver:
POS-01 `0 != 2 … 'HEARTBEATED'`, POS-02 `'RELEASED'`, POS-03/05/06 `unrecognized argument
--session-id`. (A primeira execução vermelha foi por erro de interface do meu próprio *harness* —
`--root` é flag global e `--raiz` é do subcomando; corrigida a ordem, as falhas passaram a ser as do
defeito.) **[medido: `logs/mkt-final-00/l/posse-probe.log`]**

**GREEN [medido]** — correção mínima em `tools/qoder_continuity.py`: `--session-id` obrigatório nos
dois parsers, guarda `fields_cur["runId"] != a.run_id or fields_cur["sessionId"] != a.session_id` →
`NOT_OWNER` + exit 2 + motivo + `ownerSessionId`/`ownerRunId`, sem escrever nada. Resultado:
`Ran 6 tests ... OK`; suíte: POS-01 recusa com sha256 do arquivo intacto, POS-02 trava preservada,
POS-03 dono legítimo renova e libera, POS-04 ausência de `--session-id` impede até a execução
(usage, exit 2), POS-05/06 cada metade isolada do par é `NOT_OWNER`.

**Raio de impacto [medido]:** dois chamadores de `lock-release` nas suítes foram atualizados
(`test_qoder_continuity.py:1056`, `test_qoder_continuity_contabilidade.py:202-203`); a nova suíte foi
classificada em `FAST_MODULES` de `tools/run_tests.py` (partição **fechada**: módulo sem classificação
dá exit 2 com stdout vazio) e `test_run_tests.py::test_31_fast_preserva_46_modulos_e_smoke_42` foi
atualizada com a causa datada (na sub-etapa L.2 o mesmo teste foi renomeado para
`test_31_fast_preserva_47_modulos_e_smoke_43` quando a 13ª suíte entrou). `test_run_tests` = 47/47 OK **[medido]**. A matriz de equivalência
CTX-19 não foi tocada porque o `MATRIX` contém só comandos de leitura **[lido]**.

**Reexecução do procedimento documentado (§P23 do runbook) [medido]:** o bloco corrigido roda em
sandbox e o intruso recebe `NOT_OWNER` com o `RUN.lock` byte a byte igual.

### 4.1 Segundo ciclo red-green: a exclusão mútua medida (sub-etapa L.2)

**Fato lido.** O §7 do contrato afirma que acquire/heartbeat/release são serializados por
`RUN.lock.guard` e que, sem isso, "um heartbeat poderia intercalar com uma reivindicação e produzir
**dois donos**" **[lido: `tools/qoder_continuity.py:21-24`, `:297-298]`**. Antes desta sub-etapa
**nenhum teste citava `RUN.lock.guard`** **[medido: grep em `tools/tests/` = 0 ocorrências]** — a
afirmação era documental e nunca tinha sido medida.

**GREEN [medido]** — `tools/tests/test_qoder_continuity_mutua.py` executa os comandos como processos
separados (`Popen` em lote, depois `communicate`), com o mesmo `cwd` por cenário porque `host_tag()`
embute caminho — sem isso a corroboração `c4_host_coincide` é falsa e a reivindicação é recusada:

| caso | asserção | resultado |
| --- | --- | --- |
| MU-01 | 8 `lock-acquire` simultâneos → exatamente 1 sucesso + 7 `HELD_BY_OTHER` exit 2, stderr vazio, dono em disco == contemplado, `lock-status` concorda | OK |
| MU-02 | `RUN.lock` com **as 7 chaves, cada uma uma vez**, sem JSON vazado | OK |
| MU-03 | dono libera e intrusos tentam: `RELEASED` exit 0, intrusos em {`NOT_OWNER` exit 2, `NO_LOCK` exit 0} | OK |
| MU-04 | 2 reivindicantes de trava órfã → 1 sucesso, 1 recusa, **exatamente 1** `RUN.lock.orphan-*` com o sha256 da trava derrubada e dono novo diferente | OK |
| MU-05 | 4 heartbeats de intruso em corrida com o dono → 4 `NOT_OWNER` exit 2, dono `HEARTBEATED` exit 0, `heartbeatUtc` avançado, posse inalterada | OK |

`Ran 5 tests in 4.073s`, `OK`, exit 0 **[medido]**. Duas correções de projeto de teste saíram daqui,
ambas registradas no arquivo: MU-03 não pode exigir 2× `NOT_OWNER` (o release idempotente devolve
`NO_LOCK`/exit 0 quando a trava já sumiu **[lido: `:594-597]`**), e MU-04 precisa de `sleep(2.0)`
porque a idade é arredondada a minutos **[lido: `:430]`** — sem a espera os dois reivindicantes chegam
com `heartbeatAgeMin = 0,00`, `c0` não dispara e o cenário não é de reivindicação órfã.

**RED contra mutantes [medido: `logs/mkt-final-00/l/mutantes-evidencia.log`]:**

| mutante | o que muda | rodado contra | resultado |
| --- | --- | --- | --- |
| A — `@guarded` removido de `cmd_lock_acquire` + `sleep(0.5)` entre avaliar e substituir | tira a exclusão mútua do SO da seção crítica | `test_qoder_continuity_mutua.py` via `QODER_CTX_ALVO` | **vermelho**: `FAIL test_mu04_...`, `AssertionError: 2 != 1 : {'vereditos': ['CLAIMED', 'CLAIMED']}`, `Ran 5 tests in 4.561s`, `FAILED (failures=1)` |
| B — posse revertida ao critério de `runId` sozinho (2 pontos do driver) | quem lê a trava pode renová-la | `test_qoder_continuity_mutua.py` e `test_qoder_continuity_posse.py` | **vermelho nos dois**: MU-05 com `['HEARTBEATED']×4 != ['NOT_OWNER']×4` (3,984 s) e POS-06 com `'HEARTBEATED' != 'NOT_OWNER'` (2,759 s); exit 1 em ambos |

**Perícia de disco do mutante A [medido: listagem de `tmp/l/mutante-guard/state`]:** ficam
`RUN.lock` com `runId: RUN-X1` e **uma** `RUN.lock.orphan-…RUN-ANT`; **não** existe `RUN.lock.guard`.
Ou seja: dois processos voltam acreditando-se donos, o disco mostra só o último, e a trava do primeiro
reivindicante é **substituída sem arquivamento** — a evidência que o §7 promete preservar se perde.
No candidato real, a mesma corrida dá `['CLAIMED','HELD_BY_OTHER']`, dono `RUN-X0`, a órfã de
`RUN-ANT` preservada e o `RUN.lock.guard` presente **[medido: `tmp/l/mutante-real/state`]**.

**O que a suíte NÃO segura (registrado, não escondido):** contra o mutante A, MU-01/02/03/05 ficam
**verdes** — nesses casos quem mantém o invariante é `O_CREAT|O_EXCL` e a checagem do par
`(sessionId, runId)`, não o guard do SO. A cobertura do guard é exatamente MU-04.

## 5. Mecanismo real × simulação (separação exigida)

- Suítes de contrato: 200 casos (247 com `test_run_tests`), **todos executados de verdade** contra
  `tools/qoder_continuity.py` e `tools/continuity_runner.py` do worktree, nas duas formas: um processo
  `unittest` e 13 processos separados **[medido: `logs/mkt-final-00/l/suites-reload.jsonl`]**.
- Dentro dos 20 casos de contexto **[lido das docstrings + medido na execução]**:
  **14 REAL**, **4 SIMULAÇÃO** (CTX-04, CTX-05, CTX-09, CTX-10 — trocam identidade de sessão/estação
  para verificar recusa, sem duas estações reais), e **2 NAO_COMPROVADO** (CTX-08 handoff com HEAD
  obsoleto, CTX-19 matriz de equivalência — comportamento documentado, não aprovação). A redação
  anterior chamava CTX-14 (junção) de "sem etiqueta": o auto-relatório do próprio módulo rotula
  CTX-14 como **REAL** e deixa sem veredito positivo CTX-08 e CTX-19 **[medido: stdout da
  reexecução]**.
- Nada do **mecanismo de simulações do Qoder** (`regression_qoder04.py`, `synthetic_tests.py` e seus
  JSON em `.workspace/logs/qoder-foundation/continuity/`) foi usado como evidência desta etapa, e
  nenhum resultado de simulação foi contado nos 200 **[medido: os 13 módulos acima são os arquivos
  versionados em `tools/tests/`]**.
- **Etiqueta de proveniência própria do módulo-base** (auto-relatório impresso na execução, campo
  `QODER_CTX_REPORT`): dos 42 casos de `test_qoder_continuity.py`, **36 REAL**, **4 SIMULAÇÃO**
  (CTX-04/05/09/10) e **2 NAO_COMPROVADO** (CTX-08 handoff com HEAD obsoleto, CTX-19 matriz de
  equivalência) **[medido: stdout de `suites-reload.jsonl` modo `unico`]**. O módulo `_worktree`
  rotula os 11 casos `k4` W01–W11 com W09 (symlink) como **NAO_COMPROVADO** **[medido]**. As duas
  suítes novas (`_posse`, `_mutua`) são `unittest` puro, **sem** auto-relatório etiquetado — a
  separação real × simulada delas é a do §4.1: todos os casos invocam o binário do driver como
  processo, sem mock e sem estações falsas **[lido: docstrings e `subprocess.Popen` nos dois
  arquivos]**.
- Sandboxes usados: `l/posse/`, `l/p23/`, `l/mutua/`, `l/mutante-real/`, `l/mutante-guard/` e
  `l/mutante-posse/`, sempre sob `<RAIZ>/.workspace/tmp/`; os mutantes são cópias do candidato em
  `.workspace/tmp/`, nunca no worktree nem no estado vivo **[medido]**.

## 6. Bandas oficiais re-medidas depois da correção

| faixa | módulos | casos | duração | exit |
| --- | --- | --- | --- | --- |
| `run_tests.py --smoke` | 43 | 661 (654 ok, 0 falhas, 0 erros, 7 pulados) | 160,828 s | **0** |
| `run_tests.py --fast` | 47 | 714 (701 ok, 0 falhas, **5 erros**, 8 pulados) | 307,815 s | **1** |
| 13 suítes em processo único | 13 | 200 (196 ok, 0 falhas, 0 erros, 4 pulados) | 68,878 s | **0** |
| 13 suítes em 13 processos | 13 | 200 (`Ran` por módulo somado) | 71,955 s somados | 12 × exit 0 + **1 × exit 2** |
| 14 módulos (13 + `test_run_tests`) | 14 | 247 (243 ok, 4 pulados) | 68,375 s | **0** |
| banda mínima desta etapa (`test_run_tests` + `_mutua` + `_posse`) | 3 | 58 (58 ok, 0 pulados) | 10,548 s | **0** |

O **exit 2** da linha "13 processos" não é falha: é o auto-relatório do módulo-base fora do runner
(`{"verdict": "INCOMPLETO", "exitCode": 2, "requiredSkipped": 1}`), que dispara quando
`QODER_CTX_REPORT` não está definido **[lido: `test_qoder_continuity.py:1193]`** e **[medido:
`falhou: [["test_qoder_continuity", 2]]` com 0 `FAIL:`/0 `ERROR:` no stderr]**. A alegação anterior
de "exit 0 em todos os 13 processos" era falsa e foi substituída por esta medição.

Partição real [medido 08/12, `tmp/l/smoke.json` e `tmp/l/fast.json`]: `smoke` 43, `fast` 47, `render`
25, `all` 72, `unclassified` **0**, `absent` **0**. As durações acima são de corridas distintas do mesmo
código e variam (a medição anterior da sub-etapa L deu 67,5 s para as 13 suítes e 69,5 s para os 14
módulos); o que se mantém é a contagem de casos e o exit code.
Os 5 erros da `--fast` são todos em `test_studio_connections` (`test_02`, `test_03`, `test_05`,
`test_06`, `test_07`) e se reproduzem com o módulo isolado — causa é estação (`platform/dist` e
dependências de Node ausentes), não a classificação **[medido]**. `archivesGuard` ativo em ambas as
bandas (`filesBefore: 0`, restauração sem diferença) **[medido]**.

## 7. Varredura de identidade re-medida (30 arquivos)

Com o manifesto acrescido de `test_qoder_continuity_posse.py` **e** `test_qoder_continuity_mutua.py`, a
varredura do §4 de `INVENTARIO-VERSIONAVEL.md` cobre **30 arquivos** — 17 não-teste + 13 suítes, nenhum
ausente **[medido 08/12, `logs/mkt-final-00/l/varredura-30.log`: `arquivos=30 ... ausentes=[]`]**:

- classes de **identidade** (UUID, caminho de casa, prefixo de token) + hostname real: **5 linhas
  acusadas**, todas dentro dos dois arquivos que *implementam* o detector
  (`test_qoder_continuity.py:326,329,750`; `test_qoder_continuity_clone_limpo.py:164,165`);
  **0** ocorrências do hostname real; `test_qoder_continuity_posse.py` e
  `test_qoder_continuity_mutua.py` = **0** em todas as cinco classes. Os outros **28 arquivos**
  retornam zero nas classes de identidade **[medido: `arquivos limpos=28 de 30 existentes`]**.
- classe mais larga `password|secret|token`: **21 linhas em 3 arquivos** na união das duas taxonomias
  (16 só nessa classe), incluindo a prosa do próprio `INVENTARIO-VERSIONAVEL.md` (linhas 15, 130, 135,
  141, 147–150, 152, 154, 159, 171) que *fala* do padrão. Nenhuma credencial real. Rotulada à parte no
  documento para não inflar nem esconder contagem **[medido: `tmp/l/varredura_final.py`]**. Os números
  de linha do inventário não são fixados no documento versionado porque mudam a cada edição do próprio
  arquivo.
- A contagem anterior do documento era "6 linhas em 28 arquivos" com taxonomia diferente; o número
  foi substituído pela medição desta etapa e a diferença de taxonomia está registrada no próprio §4.

## 8. Proveniência e hashes

| artefato | SHA-256 (16 primeiros) | estado |
| --- | --- | --- |
| `tools/qoder_continuity.py` (candidato D) | `501bd88259dfae33` | **re-hash pela Etapa L** (era `503b102bf3644606` antes da correção de posse) **[medido]** |
| `.workspace/logs/qoder-foundation/continuity/qf.py` (mecanismo A) | `6f06639afd5e83a0` | **inalterado** — nenhuma linha do driver vivo foi mudada **[medido]** |
| `tools/tests/test_qoder_continuity_posse.py` | `b23455a52e616a20` | novo na sub-etapa L.1 **[medido]** |
| `tools/tests/test_qoder_continuity_mutua.py` | `01fe903b9c39813a` | novo na sub-etapa L.2 **[medido]** |
| `tools/run_tests.py` | `870fc97bcb60b044` | classificação da 13ª suíte (sub-etapa L.2) **[medido]** |
| `tools/tests/test_run_tests.py` | `e27c23099eaee2ec` | `test_31_fast_preserva_47_modulos_e_smoke_43` **[medido]** |
| `tools/continuity_runner.py` | `96050355ba721631` | **inalterado** na L.2 **[medido]** |
| docs `CONTRATO-CONTINUIDADE.md` / `INVENTARIO-VERSIONAVEL.md` / `QODER-RUNBOOK.md` / `contexto/ESTADO-ATUAL.md` / `arquitetura-fabrica.md` | `435db0dd8b7648c6` / `87d3e8ca2e59ad64` / `99e6d93e8aa06278` / `b49eca7c57949e62` / `edae5296d1b3333b` | atualizados com as medições de L.2 **[medido]** |

## 9. Ressalvas, lacunas e bloqueios declarados

- **R-L-1 — dimensão "QA-AUTO" não cumprida como nomeada.** Zero ocorrências no repositório
  **[medido]**. Não existe gate com esse nome aqui; o candidato mais próximo é o QA editorial
  (`tools/editorial_qa.py` + `tools/tests/test_editorial_qa.py`), que está dentro da banda `--fast`
  desta sessão e **não** contribuiu com falha alguma (banda fechou 0 falhas; os 5 erros são todos de
  `test_studio_connections`) **[medido: `logs/mkt-final-00/l/fast.stdout.json`]**. Preciso do
  referente exato do titular para fechar essa dimensão.
- **R-L-2 — `attest-revoke` sem teste de execução (G-L-02).** Cobertura só de schema. Escrita de
  atestação é competência do supervisor; não fabriquei atestação. Fica como trabalho conhecido.
- **R-L-3 — o driver legado tem a mesma lacuna.** `qf.py:1334` e `:1336` aceitam só `--run-id`, então
  o mecanismo **A** (produção ativa) continua permitindo que um leitor da trava a renove ou remova.
  **Não alterei** o driver vivo: a autorização da Etapa L cobre o mecanismo portável, e intervir no
  caminho ativo é decisão do titular. Registrado em `CONTRATO-CONTINUIDADE.md` §7 e §15.
- **R-L-4 — banda de `--fast` termina com exit 1** por causa de estação, não de código **[medido]**.
  Não há como fechar exit 0 sem `platform/dist` (build não versionado).
- **R-L-5 — exceção de transporte fora de `<RAIZ>`.** `taskflow_status` estoura o limite de tokens e o
  app grava o transbordo em `%TEMP%\qoder-mcp-outputs\` (arquivo do cliente, não do projeto). Nada do
  projeto foi escrito ali. Declarado por ser exceção real.
- **R-L-7 — `suggestedRoot` duplica `.workspace/` (declarado, NÃO corrigido de propósito).** Na recusa
  `raiz-operacional-duplicada`, o caminho sugerido troca apenas a primeira ocorrência e devolve
  `…/.workspace/.workspace/…`. A recusa em si está correta e é o gate F22; o defeito é cosmético do
  texto de ajuda. Corrigi-lo exigiria editar o driver, o que invalidaria os hashes e as bandas medidos
  nesta mesma etapa — fica como trabalho conhecido para a Etapa M.
- **R-L-8 — a alegação anterior "13 processos → exit 0 em todos" era falsa.** Reexecutada, a corrida
  devolve um exit 2 contratual do módulo-base (§6). Registrada aqui porque o relatório é o lugar onde a
  correção tem de ficar visível **[medido]**.
- **R-L-6 — números que não consegui corroborar.** A duração "63,6 s" para as 12 suítes, que estava no
  §16.1 do contrato, não tinha artefato sobrevivente; foi reexecutado (72,382 s) e o valor antigo foi
  substituído **[medido]**. A reexecução da L.2 deu 68,878 s (13 suítes num processo) e 71,955 s (13
  processos) para os mesmos 200 casos; duração é propriedade de corrida, contagem e exit code são o
  contrato **[medido: `logs/mkt-final-00/l/suites-reload.jsonl`]**.

## 10. O que a Etapa L **não** fez

Nenhum push, merge, PR, deploy, publicação, alteração de `.github/`, alteração de allowlist, render,
consumo de API paga, ativação de automação, exclusão de branch/worktree preexistente, nem
`git add`/`commit`. Nenhum arquivo do driver vivo, do estado vivo
(`.workspace/logs/qoder-foundation/state/`) ou das tarefas QODER-03/04 foi tocado **[medido:
`git status --short -- .github` vazio; estado vivo fora do diff]**.

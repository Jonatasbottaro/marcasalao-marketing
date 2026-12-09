# K.8 — Matriz final de testes (T-009)

Missão: MKT-FINAL-00B. Etapa K.8. Sessão `30051992-5fc6-4e1f-918b-e375f352f681`.
AttemptId TaskFlow: `28778ad4-6dec-4a99-8504-892cc071eceb`.
Gerado a partir de `k8-matriz.json` em 2026-12-08T19:12:03.885Z.

Rótulos: **[medido]** = campo lido do relatório desta execução · **[lido]** = verificado no código · **[declarado]** = afirmação de terceiro · **[deduzido]** = inferência · **[não comprovado]** = não exercitado.

## 1. Candidato e linha de base

| Item | Caminho | sha256 |
| --- | --- | --- |
| Candidato D (alvo de todas as execuções) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Driver ativo A (linha de base) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-foundation/continuity/qf.py` | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |
| Runner oficial | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py` | `96050355ba721631b9e60ea8f14273148abfcb7d41157f420ce4cf1568083d93` |
| Plano de controle de exemplo | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-context/staging/control-plane.example.json` | `9b68c0a762653717c693a3804494347b24da8bbcf25981b5e536306b4cf92dde` |

Worktree autorizada: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c`. `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

Cópia descartável das suítes de 18 casos, com o candidato D renomeado para `qf.py` (exigência de `import qf` da regressão QA-AUTO):

| Arquivo | sha256 |
| --- | --- |
| `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` | `12508df0143bfc6088a60afe988010ef1664eb9d0b787f6ea12468b60069a1fb` |
| `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` | `4192ce36c348a7d2544a598a2223596246abf56e4f74ff1279989b4a211bad02` |
| `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/qf.py` | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |

## 2. Suítes e quantidade real de testes

| Suíte | Testes medidos | Execuções | IDs |
| --- | --- | --- | --- |
| `synthetic_tests.py` | 18 | 4 | `A-homolog`, `A-homolog-plano`, `A-worktree`, `A-worktree-plano` |
| `regression_qoder04.py` | 18 | 4 | `B-homolog`, `B-homolog-plano`, `B-worktree`, `B-worktree-plano` |
| `test_qoder_continuity.py` | 42 | 4 | `C-qoder_continuity-raiz`, `C-qoder_continuity-worktree`, `C-homologacao-AxD-raiz`, `C-homologacao-AxD-worktree` |
| `test_qoder_continuity_q06f01.py` | 18 | 2 | `D-qoder_continuity_q06f01-raiz`, `D-qoder_continuity_q06f01-worktree` |
| `test_continuity_runner.py` | 10 | 2 | `E-continuity_runner-raiz`, `E-continuity_runner-worktree` |
| `test_continuity_runner_modos.py` | 11 | 2 | `E-continuity_runner_modos-raiz`, `E-continuity_runner_modos-worktree` |
| `test_qoder_continuity_worktree.py` | 11 | 2 | `F-qoder_continuity_worktree-raiz`, `F-qoder_continuity_worktree-worktree` |
| `test_qoder_continuity_plano_de_controle.py` | 30 | 2 | `G-qoder_continuity_plano_de_controle-raiz`, `G-qoder_continuity_plano_de_controle-worktree` |
| `test_qoder_continuity_confinamento.py` | 18 | 2 | `H-qoder_continuity_confinamento-raiz`, `H-qoder_continuity_confinamento-worktree` |
| `test_qoder_continuity_contabilidade.py` | 14 | 2 | `I-qoder_continuity_contabilidade-raiz`, `I-qoder_continuity_contabilidade-worktree` |
| **soma das 10 suítes (testes distintos)** | **190** | **26** | — |

## 3. Matriz resumo

| ID | Grupo | Suíte | Modo | Diretório | Total | Aprov | Falh | Erros | Skips | Não compr. | Exit | Veredito |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `A-homolog` | A | `synthetic_tests.py` | script próprio | cópia homolog | 18 | 17 | 1 | n/a | n/a | 0 | 1 | REPROVADO |
| `A-homolog-plano` | A | `synthetic_tests.py` | script próprio | cópia homolog | 18 | 18 | 0 | n/a | n/a | 0 | 0 | APROVADO |
| `A-worktree` | A | `synthetic_tests.py` | script próprio | worktree | 18 | 17 | 1 | n/a | n/a | 0 | 1 | REPROVADO |
| `A-worktree-plano` | A | `synthetic_tests.py` | script próprio | worktree | 18 | 18 | 0 | n/a | n/a | 0 | 0 | APROVADO |
| `B-homolog` | B | `regression_qoder04.py` | script próprio | cópia homolog | 18 | 4 | 14 | n/a | n/a | 0 | 1 | REPROVADO |
| `B-homolog-plano` | B | `regression_qoder04.py` | script próprio | cópia homolog | 18 | 18 | 0 | n/a | n/a | 0 | 0 | APROVADO |
| `B-worktree` | B | `regression_qoder04.py` | script próprio | worktree | 18 | 4 | 14 | n/a | n/a | 0 | 1 | REPROVADO |
| `B-worktree-plano` | B | `regression_qoder04.py` | script próprio | worktree | 18 | 18 | 0 | n/a | n/a | 0 | 0 | APROVADO |
| `C-qoder_continuity-raiz` | C | `test_qoder_continuity.py` | regressao | raiz | 42 | 41 | 0 | 0 | 1 | 2 | 2 | INCOMPLETO |
| `C-qoder_continuity-worktree` | C | `test_qoder_continuity.py` | regressao | worktree | 42 | 41 | 0 | 0 | 1 | 2 | 2 | INCOMPLETO |
| `D-qoder_continuity_q06f01-raiz` | D | `test_qoder_continuity_q06f01.py` | regressao | raiz | 18 | 18 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `D-qoder_continuity_q06f01-worktree` | D | `test_qoder_continuity_q06f01.py` | regressao | worktree | 18 | 18 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `E-continuity_runner-raiz` | E | `test_continuity_runner.py` | regressao | raiz | 10 | 10 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `E-continuity_runner-worktree` | E | `test_continuity_runner.py` | regressao | worktree | 10 | 10 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `E-continuity_runner_modos-raiz` | E | `test_continuity_runner_modos.py` | regressao | raiz | 11 | 11 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `E-continuity_runner_modos-worktree` | E | `test_continuity_runner_modos.py` | regressao | worktree | 11 | 11 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `F-qoder_continuity_worktree-raiz` | F | `test_qoder_continuity_worktree.py` | regressao | raiz | 11 | 10 | 0 | 0 | 1 | 1 | 2 | INCOMPLETO |
| `F-qoder_continuity_worktree-worktree` | F | `test_qoder_continuity_worktree.py` | regressao | worktree | 11 | 10 | 0 | 0 | 1 | 1 | 2 | INCOMPLETO |
| `G-qoder_continuity_plano_de_controle-raiz` | G | `test_qoder_continuity_plano_de_controle.py` | regressao | raiz | 30 | 30 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `G-qoder_continuity_plano_de_controle-worktree` | G | `test_qoder_continuity_plano_de_controle.py` | regressao | worktree | 30 | 30 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `H-qoder_continuity_confinamento-raiz` | H | `test_qoder_continuity_confinamento.py` | regressao | raiz | 18 | 16 | 0 | 0 | 2 | 0 | 2 | INCOMPLETO |
| `H-qoder_continuity_confinamento-worktree` | H | `test_qoder_continuity_confinamento.py` | regressao | worktree | 18 | 16 | 0 | 0 | 2 | 0 | 2 | INCOMPLETO |
| `I-qoder_continuity_contabilidade-raiz` | I | `test_qoder_continuity_contabilidade.py` | regressao | raiz | 14 | 14 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `I-qoder_continuity_contabilidade-worktree` | I | `test_qoder_continuity_contabilidade.py` | regressao | worktree | 14 | 14 | 0 | 0 | 0 | 0 | 0 | APROVADO |
| `C-homologacao-AxD-raiz` | C | `test_qoder_continuity.py` | homologacao | raiz | 42 | 42 | 0 | 0 | 0 | 1 | 0 | APROVADO |
| `C-homologacao-AxD-worktree` | C | `test_qoder_continuity.py` | homologacao | worktree | 42 | 42 | 0 | 0 | 0 | 1 | 0 | APROVADO |

## 4. Campos completos por execução

### A-homolog

| Campo | Valor |
| --- | --- |
| Grupo | A |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` |
| Hash da suíte | `12508df0143bfc6088a60afe988010ef1664eb9d0b787f6ea12468b60069a1fb` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog` |
| Configuração | 18 casos contra D (qf.py na cópia); sem QODER_CONTROL_PLANE no ambiente |
| Modo do runner | não aplicável (script próprio) |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=(ausente); QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:07:46.062Z |
| Fim (UTC) | 2026-12-08T19:07:59.259Z |
| Duração (s) | 13.197 |
| Total | 18 |
| Aprovados | 17 |
| Falhas | 1 |
| Erros | n/a (script próprio) |
| Skips | n/a (script próprio) |
| Skips obrigatórios | n/a |
| Skips opcionais | n/a |
| Obrigatórios faltantes | n/a |
| Simulados | 1 |
| Não comprovados | 0 |
| Reais (18 casos) | 17 |
| Hash do alvo registrado pela suíte | `n/a` |
| Código de saída | 1 |
| Veredito | REPROVADO |
| Falhas detalhadas | `T15` conflito com a automação antiga (REAL) |

### A-homolog-plano

| Campo | Valor |
| --- | --- |
| Grupo | A |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` |
| Hash da suíte | `12508df0143bfc6088a60afe988010ef1664eb9d0b787f6ea12468b60069a1fb` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog` |
| Configuração | 18 casos contra D (qf.py na cópia); plano de controle por QODER_CONTROL_PLANE |
| Modo do runner | não aplicável (script próprio) |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=(ausente); QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\logs\qoder-context\staging\control-plane.example.json |
| Início (UTC) | 2026-12-08T19:07:59.492Z |
| Fim (UTC) | 2026-12-08T19:08:12.641Z |
| Duração (s) | 13.149 |
| Total | 18 |
| Aprovados | 18 |
| Falhas | 0 |
| Erros | n/a (script próprio) |
| Skips | n/a (script próprio) |
| Skips obrigatórios | n/a |
| Skips opcionais | n/a |
| Obrigatórios faltantes | n/a |
| Simulados | 1 |
| Não comprovados | 0 |
| Reais (18 casos) | 17 |
| Hash do alvo registrado pela suíte | `n/a` |
| Código de saída | 0 |
| Veredito | APROVADO |

### A-worktree

| Campo | Valor |
| --- | --- |
| Grupo | A |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` |
| Hash da suíte | `12508df0143bfc6088a60afe988010ef1664eb9d0b787f6ea12468b60069a1fb` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | 18 casos contra D (qf.py na cópia); sem QODER_CONTROL_PLANE no ambiente |
| Modo do runner | não aplicável (script próprio) |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=(ausente); QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:08:12.644Z |
| Fim (UTC) | 2026-12-08T19:08:25.156Z |
| Duração (s) | 12.513 |
| Total | 18 |
| Aprovados | 17 |
| Falhas | 1 |
| Erros | n/a (script próprio) |
| Skips | n/a (script próprio) |
| Skips obrigatórios | n/a |
| Skips opcionais | n/a |
| Obrigatórios faltantes | n/a |
| Simulados | 1 |
| Não comprovados | 0 |
| Reais (18 casos) | 17 |
| Hash do alvo registrado pela suíte | `n/a` |
| Código de saída | 1 |
| Veredito | REPROVADO |
| Falhas detalhadas | `T15` conflito com a automação antiga (REAL) |

### A-worktree-plano

| Campo | Valor |
| --- | --- |
| Grupo | A |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` |
| Hash da suíte | `12508df0143bfc6088a60afe988010ef1664eb9d0b787f6ea12468b60069a1fb` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/synthetic_tests.py` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | 18 casos contra D (qf.py na cópia); plano de controle por QODER_CONTROL_PLANE |
| Modo do runner | não aplicável (script próprio) |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=(ausente); QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\logs\qoder-context\staging\control-plane.example.json |
| Início (UTC) | 2026-12-08T19:08:25.160Z |
| Fim (UTC) | 2026-12-08T19:08:37.743Z |
| Duração (s) | 12.583 |
| Total | 18 |
| Aprovados | 18 |
| Falhas | 0 |
| Erros | n/a (script próprio) |
| Skips | n/a (script próprio) |
| Skips obrigatórios | n/a |
| Skips opcionais | n/a |
| Obrigatórios faltantes | n/a |
| Simulados | 1 |
| Não comprovados | 0 |
| Reais (18 casos) | 17 |
| Hash do alvo registrado pela suíte | `n/a` |
| Código de saída | 0 |
| Veredito | APROVADO |

### B-homolog

| Campo | Valor |
| --- | --- |
| Grupo | B |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` |
| Hash da suíte | `4192ce36c348a7d2544a598a2223596246abf56e4f74ff1279989b4a211bad02` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog` |
| Configuração | 18 casos contra D (qf.py na cópia); sem QODER_CONTROL_PLANE no ambiente |
| Modo do runner | não aplicável (script próprio) |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=(ausente); QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:08:37.749Z |
| Fim (UTC) | 2026-12-08T19:08:49.191Z |
| Duração (s) | 11.442 |
| Total | 18 |
| Aprovados | 4 |
| Falhas | 14 |
| Erros | n/a (script próprio) |
| Skips | n/a (script próprio) |
| Skips obrigatórios | n/a |
| Skips opcionais | n/a |
| Obrigatórios faltantes | n/a |
| Simulados | 2 |
| Não comprovados | 0 |
| Reais (18 casos) | 16 |
| Hash do alvo registrado pela suíte | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Código de saída | 1 |
| Veredito | REPROVADO |
| Falhas detalhadas | `QA-AUTO-01` agendador disponível e antiga desativada; domínio limpo (SIM); `QA-AUTO-02` qoder_cron indisponível e sem comprovação alternativa (REAL); `QA-AUTO-03` atestação válida do supervisor libera o domínio (REAL); `QA04`  (REAL); `QA05`  (REAL); `QA06`  (REAL); `QA-AUTO-07` atestação válida com trava antiga viva (< 90 min) (REAL); `QA-AUTO-08` atestação válida com sessão de execução ativa (REAL); `QA-AUTO-09` contradição entre atestação e observação do agendador (REAL); `QA-AUTO-10` circuito aberto sem qoder_cron: suspensão lógica (REAL); `QA-AUTO-14` escrita de controle do supervisor não toca o estado operacional (REAL); `QA-AUTO-15` revogação local da atestação (REAL); `QA-AUTO-16` disparo agendado com circuito aberto: nenhuma aquisição (REAL); `QA-AUTO-18` atestação idempotente: uma única vigente, anterior preservada (SIM) |

### B-homolog-plano

| Campo | Valor |
| --- | --- |
| Grupo | B |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` |
| Hash da suíte | `4192ce36c348a7d2544a598a2223596246abf56e4f74ff1279989b4a211bad02` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog` |
| Configuração | 18 casos contra D (qf.py na cópia); plano de controle por QODER_CONTROL_PLANE |
| Modo do runner | não aplicável (script próprio) |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=(ausente); QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\logs\qoder-context\staging\control-plane.example.json |
| Início (UTC) | 2026-12-08T19:08:49.195Z |
| Fim (UTC) | 2026-12-08T19:09:03.361Z |
| Duração (s) | 14.166 |
| Total | 18 |
| Aprovados | 18 |
| Falhas | 0 |
| Erros | n/a (script próprio) |
| Skips | n/a (script próprio) |
| Skips obrigatórios | n/a |
| Skips opcionais | n/a |
| Obrigatórios faltantes | n/a |
| Simulados | 2 |
| Não comprovados | 0 |
| Reais (18 casos) | 16 |
| Hash do alvo registrado pela suíte | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Código de saída | 0 |
| Veredito | APROVADO |

### B-worktree

| Campo | Valor |
| --- | --- |
| Grupo | B |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` |
| Hash da suíte | `4192ce36c348a7d2544a598a2223596246abf56e4f74ff1279989b4a211bad02` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | 18 casos contra D (qf.py na cópia); sem QODER_CONTROL_PLANE no ambiente |
| Modo do runner | não aplicável (script próprio) |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=(ausente); QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:09:03.365Z |
| Fim (UTC) | 2026-12-08T19:09:12.790Z |
| Duração (s) | 9.425 |
| Total | 18 |
| Aprovados | 4 |
| Falhas | 14 |
| Erros | n/a (script próprio) |
| Skips | n/a (script próprio) |
| Skips obrigatórios | n/a |
| Skips opcionais | n/a |
| Obrigatórios faltantes | n/a |
| Simulados | 2 |
| Não comprovados | 0 |
| Reais (18 casos) | 16 |
| Hash do alvo registrado pela suíte | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Código de saída | 1 |
| Veredito | REPROVADO |
| Falhas detalhadas | `QA-AUTO-01` agendador disponível e antiga desativada; domínio limpo (SIM); `QA-AUTO-02` qoder_cron indisponível e sem comprovação alternativa (REAL); `QA-AUTO-03` atestação válida do supervisor libera o domínio (REAL); `QA04`  (REAL); `QA05`  (REAL); `QA06`  (REAL); `QA-AUTO-07` atestação válida com trava antiga viva (< 90 min) (REAL); `QA-AUTO-08` atestação válida com sessão de execução ativa (REAL); `QA-AUTO-09` contradição entre atestação e observação do agendador (REAL); `QA-AUTO-10` circuito aberto sem qoder_cron: suspensão lógica (REAL); `QA-AUTO-14` escrita de controle do supervisor não toca o estado operacional (REAL); `QA-AUTO-15` revogação local da atestação (REAL); `QA-AUTO-16` disparo agendado com circuito aberto: nenhuma aquisição (REAL); `QA-AUTO-18` atestação idempotente: uma única vigente, anterior preservada (SIM) |

### B-worktree-plano

| Campo | Valor |
| --- | --- |
| Grupo | B |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` |
| Hash da suíte | `4192ce36c348a7d2544a598a2223596246abf56e4f74ff1279989b4a211bad02` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-homolog/regression_qoder04.py` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | 18 casos contra D (qf.py na cópia); plano de controle por QODER_CONTROL_PLANE |
| Modo do runner | não aplicável (script próprio) |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=(ausente); QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\logs\qoder-context\staging\control-plane.example.json |
| Início (UTC) | 2026-12-08T19:09:12.793Z |
| Fim (UTC) | 2026-12-08T19:09:24.502Z |
| Duração (s) | 11.709 |
| Total | 18 |
| Aprovados | 18 |
| Falhas | 0 |
| Erros | n/a (script próprio) |
| Skips | n/a (script próprio) |
| Skips obrigatórios | n/a |
| Skips opcionais | n/a |
| Obrigatórios faltantes | n/a |
| Simulados | 2 |
| Não comprovados | 0 |
| Reais (18 casos) | 16 |
| Hash do alvo registrado pela suíte | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Código de saída | 0 |
| Veredito | APROVADO |

### C-qoder_continuity-raiz

| Campo | Valor |
| --- | --- |
| Grupo | C |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity.py` |
| Hash da suíte | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/C-qoder_continuity-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | 42 casos: contexto, histórico, recuperação; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:09:24.506Z |
| Fim (UTC) | 2026-12-08T19:09:54.420Z |
| Duração (s) | 29.914 |
| Total | 42 |
| Aprovados | 41 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 1 |
| Skips obrigatórios | 1 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 4 |
| Não comprovados | 2 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| Código de saída | 2 |
| Veredito | INCOMPLETO |
| Skips detalhados | `test_ctx19_equivalencia` — linha de base ausente (obrigatório=True) |

### C-qoder_continuity-worktree

| Campo | Valor |
| --- | --- |
| Grupo | C |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity.py` |
| Hash da suíte | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/C-qoder_continuity-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | 42 casos: contexto, histórico, recuperação; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:09:54.423Z |
| Fim (UTC) | 2026-12-08T19:10:15.549Z |
| Duração (s) | 21.126 |
| Total | 42 |
| Aprovados | 41 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 1 |
| Skips obrigatórios | 1 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 4 |
| Não comprovados | 2 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| Código de saída | 2 |
| Veredito | INCOMPLETO |
| Skips detalhados | `test_ctx19_equivalencia` — linha de base ausente (obrigatório=True) |

### D-qoder_continuity_q06f01-raiz

| Campo | Valor |
| --- | --- |
| Grupo | D |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_q06f01.py` |
| Hash da suíte | `354d8bdd335cc5857c9e1563a4e0e018aeb848227daa6941adae275c13252833` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_q06f01.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/D-qoder_continuity_q06f01-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | Q06-F01: 10 pontos + consumidores; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:15.551Z |
| Fim (UTC) | 2026-12-08T19:10:24.327Z |
| Duração (s) | 8.776 |
| Total | 18 |
| Aprovados | 18 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `354d8bdd335cc5857c9e1563a4e0e018aeb848227daa6941adae275c13252833` |
| Código de saída | 0 |
| Veredito | APROVADO |

### D-qoder_continuity_q06f01-worktree

| Campo | Valor |
| --- | --- |
| Grupo | D |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_q06f01.py` |
| Hash da suíte | `354d8bdd335cc5857c9e1563a4e0e018aeb848227daa6941adae275c13252833` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_q06f01.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/D-qoder_continuity_q06f01-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | Q06-F01: 10 pontos + consumidores; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:24.329Z |
| Fim (UTC) | 2026-12-08T19:10:32.087Z |
| Duração (s) | 7.758 |
| Total | 18 |
| Aprovados | 18 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `354d8bdd335cc5857c9e1563a4e0e018aeb848227daa6941adae275c13252833` |
| Código de saída | 0 |
| Veredito | APROVADO |

### E-continuity_runner-raiz

| Campo | Valor |
| --- | --- |
| Grupo | E |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_continuity_runner.py` |
| Hash da suíte | `b9f744827aa58d80c7e76e5f344b409cc56671cc061abf10e93724a51d00d3a4` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_continuity_runner.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/E-continuity_runner-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | runner: regressão do próprio runner; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:32.089Z |
| Fim (UTC) | 2026-12-08T19:10:34.859Z |
| Duração (s) | 2.77 |
| Total | 10 |
| Aprovados | 10 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `b9f744827aa58d80c7e76e5f344b409cc56671cc061abf10e93724a51d00d3a4` |
| Código de saída | 0 |
| Veredito | APROVADO |

### E-continuity_runner-worktree

| Campo | Valor |
| --- | --- |
| Grupo | E |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_continuity_runner.py` |
| Hash da suíte | `b9f744827aa58d80c7e76e5f344b409cc56671cc061abf10e93724a51d00d3a4` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_continuity_runner.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/E-continuity_runner-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | runner: regressão do próprio runner; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:34.860Z |
| Fim (UTC) | 2026-12-08T19:10:37.863Z |
| Duração (s) | 3.002 |
| Total | 10 |
| Aprovados | 10 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `b9f744827aa58d80c7e76e5f344b409cc56671cc061abf10e93724a51d00d3a4` |
| Código de saída | 0 |
| Veredito | APROVADO |

### E-continuity_runner_modos-raiz

| Campo | Valor |
| --- | --- |
| Grupo | E |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_continuity_runner_modos.py` |
| Hash da suíte | `9af0d694696f0e8f427786a517acadf6754d3095f6dbf8176de37d106895f445` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_continuity_runner_modos.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/E-continuity_runner_modos-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | runner: modos; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:37.864Z |
| Fim (UTC) | 2026-12-08T19:10:40.719Z |
| Duração (s) | 2.855 |
| Total | 11 |
| Aprovados | 11 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `9af0d694696f0e8f427786a517acadf6754d3095f6dbf8176de37d106895f445` |
| Código de saída | 0 |
| Veredito | APROVADO |

### E-continuity_runner_modos-worktree

| Campo | Valor |
| --- | --- |
| Grupo | E |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_continuity_runner_modos.py` |
| Hash da suíte | `9af0d694696f0e8f427786a517acadf6754d3095f6dbf8176de37d106895f445` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_continuity_runner_modos.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/E-continuity_runner_modos-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | runner: modos; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:40.721Z |
| Fim (UTC) | 2026-12-08T19:10:43.574Z |
| Duração (s) | 2.853 |
| Total | 11 |
| Aprovados | 11 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `9af0d694696f0e8f427786a517acadf6754d3095f6dbf8176de37d106895f445` |
| Código de saída | 0 |
| Veredito | APROVADO |

### F-qoder_continuity_worktree-raiz

| Campo | Valor |
| --- | --- |
| Grupo | F |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_worktree.py` |
| Hash da suíte | `ca18eded5de05138a5114098e1e947cbd85872cfa6d9a37f42c2cbbf82da4d5a` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_worktree.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/F-qoder_continuity_worktree-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | execução em worktree; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:43.575Z |
| Fim (UTC) | 2026-12-08T19:10:45.299Z |
| Duração (s) | 1.724 |
| Total | 11 |
| Aprovados | 10 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 1 |
| Skips obrigatórios | 1 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 1 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `ca18eded5de05138a5114098e1e947cbd85872cfa6d9a37f42c2cbbf82da4d5a` |
| Código de saída | 2 |
| Veredito | INCOMPLETO |
| Skips detalhados | `test_w09_symlink` — symlink indisponível na estação (obrigatório=True) |

### F-qoder_continuity_worktree-worktree

| Campo | Valor |
| --- | --- |
| Grupo | F |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_worktree.py` |
| Hash da suíte | `ca18eded5de05138a5114098e1e947cbd85872cfa6d9a37f42c2cbbf82da4d5a` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_worktree.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/F-qoder_continuity_worktree-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | execução em worktree; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:45.301Z |
| Fim (UTC) | 2026-12-08T19:10:47.043Z |
| Duração (s) | 1.742 |
| Total | 11 |
| Aprovados | 10 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 1 |
| Skips obrigatórios | 1 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 1 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `ca18eded5de05138a5114098e1e947cbd85872cfa6d9a37f42c2cbbf82da4d5a` |
| Código de saída | 2 |
| Veredito | INCOMPLETO |
| Skips detalhados | `test_w09_symlink` — symlink indisponível na estação (obrigatório=True) |

### G-qoder_continuity_plano_de_controle-raiz

| Campo | Valor |
| --- | --- |
| Grupo | G |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_plano_de_controle.py` |
| Hash da suíte | `deb23ae36b4d4d0e72f4b0095e948b922e8ae2a2060def909533579d5326422a` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_plano_de_controle.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/G-qoder_continuity_plano_de_controle-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | configuração; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:47.044Z |
| Fim (UTC) | 2026-12-08T19:10:53.024Z |
| Duração (s) | 5.98 |
| Total | 30 |
| Aprovados | 30 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `deb23ae36b4d4d0e72f4b0095e948b922e8ae2a2060def909533579d5326422a` |
| Código de saída | 0 |
| Veredito | APROVADO |

### G-qoder_continuity_plano_de_controle-worktree

| Campo | Valor |
| --- | --- |
| Grupo | G |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_plano_de_controle.py` |
| Hash da suíte | `deb23ae36b4d4d0e72f4b0095e948b922e8ae2a2060def909533579d5326422a` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_plano_de_controle.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/G-qoder_continuity_plano_de_controle-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | configuração; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:53.026Z |
| Fim (UTC) | 2026-12-08T19:10:59.349Z |
| Duração (s) | 6.323 |
| Total | 30 |
| Aprovados | 30 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `deb23ae36b4d4d0e72f4b0095e948b922e8ae2a2060def909533579d5326422a` |
| Código de saída | 0 |
| Veredito | APROVADO |

### H-qoder_continuity_confinamento-raiz

| Campo | Valor |
| --- | --- |
| Grupo | H |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_confinamento.py` |
| Hash da suíte | `5d95573cf541103524ac29cbc5232a73dee14c1a6ec00de3ec8bb5e1099ac9e9` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_confinamento.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/H-qoder_continuity_confinamento-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | confinamento; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:10:59.350Z |
| Fim (UTC) | 2026-12-08T19:11:02.769Z |
| Duração (s) | 3.419 |
| Total | 18 |
| Aprovados | 16 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 2 |
| Skips obrigatórios | 2 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `5d95573cf541103524ac29cbc5232a73dee14c1a6ec00de3ec8bb5e1099ac9e9` |
| Código de saída | 2 |
| Veredito | INCOMPLETO |
| Skips detalhados | `test_k6_03_symlink_legitimo_dentro_da_raiz` — symlink indisponível nesta estação: OSError: [WinError 1314] O cliente não tem o privilégio necessário: 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_03_symlink_legitimo_dentro_da_raiz\\checkout\\real-interno' -> 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_03_symlink_legitimo_dentro_da_raiz\\checkout\\link-sym' (obrigatório=True); `test_k6_04_symlink_para_fora_da_raiz` — symlink indisponível nesta estação: OSError: [WinError 1314] O cliente não tem o privilégio necessário: 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_04_symlink_para_fora_da_raiz\\fora-do-checkout' -> 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_04_symlink_para_fora_da_raiz\\checkout\\fuga-sym' (obrigatório=True) |

### H-qoder_continuity_confinamento-worktree

| Campo | Valor |
| --- | --- |
| Grupo | H |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_confinamento.py` |
| Hash da suíte | `5d95573cf541103524ac29cbc5232a73dee14c1a6ec00de3ec8bb5e1099ac9e9` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_confinamento.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/H-qoder_continuity_confinamento-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | confinamento; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:11:02.771Z |
| Fim (UTC) | 2026-12-08T19:11:06.031Z |
| Duração (s) | 3.26 |
| Total | 18 |
| Aprovados | 16 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 2 |
| Skips obrigatórios | 2 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `5d95573cf541103524ac29cbc5232a73dee14c1a6ec00de3ec8bb5e1099ac9e9` |
| Código de saída | 2 |
| Veredito | INCOMPLETO |
| Skips detalhados | `test_k6_03_symlink_legitimo_dentro_da_raiz` — symlink indisponível nesta estação: OSError: [WinError 1314] O cliente não tem o privilégio necessário: 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_03_symlink_legitimo_dentro_da_raiz\\checkout\\real-interno' -> 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_03_symlink_legitimo_dentro_da_raiz\\checkout\\link-sym' (obrigatório=True); `test_k6_04_symlink_para_fora_da_raiz` — symlink indisponível nesta estação: OSError: [WinError 1314] O cliente não tem o privilégio necessário: 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_04_symlink_para_fora_da_raiz\\fora-do-checkout' -> 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_04_symlink_para_fora_da_raiz\\checkout\\fuga-sym' (obrigatório=True) |

### I-qoder_continuity_contabilidade-raiz

| Campo | Valor |
| --- | --- |
| Grupo | I |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_contabilidade.py` |
| Hash da suíte | `ed51fcd2ecb5d359b7bb696def10d07ff21e7e3bd1b708b573e60618e4c28fa0` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_contabilidade.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/I-qoder_continuity_contabilidade-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | contabilidade operacional; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:11:06.033Z |
| Fim (UTC) | 2026-12-08T19:11:14.156Z |
| Duração (s) | 8.123 |
| Total | 14 |
| Aprovados | 14 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `ed51fcd2ecb5d359b7bb696def10d07ff21e7e3bd1b708b573e60618e4c28fa0` |
| Código de saída | 0 |
| Veredito | APROVADO |

### I-qoder_continuity_contabilidade-worktree

| Campo | Valor |
| --- | --- |
| Grupo | I |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_contabilidade.py` |
| Hash da suíte | `ed51fcd2ecb5d359b7bb696def10d07ff21e7e3bd1b708b573e60618e4c28fa0` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | (nenhuma) |
| Hash da linha de base | (nenhuma) |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity_contabilidade.py --mode regressao --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/I-qoder_continuity_contabilidade-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | contabilidade operacional; alvo=QODER_CTX_ALVO=D; sem linha de base |
| Modo do runner | regressao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=(ausente); QODER_CTX_MODO=(ausente); QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:11:14.157Z |
| Fim (UTC) | 2026-12-08T19:11:22.284Z |
| Duração (s) | 8.126 |
| Total | 14 |
| Aprovados | 14 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 0 |
| Não comprovados | 0 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `ed51fcd2ecb5d359b7bb696def10d07ff21e7e3bd1b708b573e60618e4c28fa0` |
| Código de saída | 0 |
| Veredito | APROVADO |

### C-homologacao-AxD-raiz

| Campo | Valor |
| --- | --- |
| Grupo | C |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity.py` |
| Hash da suíte | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-foundation/continuity/qf.py` |
| Hash da linha de base | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity.py --mode homologacao --baseline C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-foundation/continuity/qf.py --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/C-homologacao-AxD-raiz.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Configuração | 42 casos em homologação: linha de base = driver ativo A, alvo = candidato D |
| Modo do runner | homologacao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\logs\qoder-foundation\continuity\qf.py; QODER_CTX_MODO=homologacao; QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:11:22.285Z |
| Fim (UTC) | 2026-12-08T19:11:42.922Z |
| Duração (s) | 20.637 |
| Total | 42 |
| Aprovados | 42 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 4 |
| Não comprovados | 1 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| Hash da base registrado pelo runner | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |
| Código de saída | 0 |
| Veredito | APROVADO |

### C-homologacao-AxD-worktree

| Campo | Valor |
| --- | --- |
| Grupo | C |
| Suíte | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity.py` |
| Hash da suíte | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| Módulo (alvo) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py` |
| Hash do módulo | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Linha de base | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-foundation/continuity/qf.py` |
| Hash da linha de base | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |
| Comando | `C:/Python315/python.exe C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/continuity_runner.py --suite C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/tests/test_qoder_continuity.py --mode homologacao --baseline C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/qoder-foundation/continuity/qf.py --target C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c/tools/qoder_continuity.py --report C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/mkt-final-00/k8/C-homologacao-AxD-worktree.json` |
| Diretório | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/f00c` |
| Configuração | 42 casos em homologação: linha de base = driver ativo A, alvo = candidato D |
| Modo do runner | homologacao |
| Ambiente | python 3.15.2; os nt; Windows-11-10.0.26200-SP0; host ESCRITORIO |
| Temporários | TEMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMP=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp; TMPDIR=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mkt-final-00/k8-temp |
| Env de continuidade | QODER_CTX_ALVO=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c\tools\qoder_continuity.py; QODER_CTX_BASE=C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\logs\qoder-foundation\continuity\qf.py; QODER_CTX_MODO=homologacao; QODER_CONTROL_PLANE=(ausente) |
| Início (UTC) | 2026-12-08T19:11:42.925Z |
| Fim (UTC) | 2026-12-08T19:12:03.884Z |
| Duração (s) | 20.959 |
| Total | 42 |
| Aprovados | 42 |
| Falhas | 0 |
| Erros | 0 |
| Skips | 0 |
| Skips obrigatórios | 0 |
| Skips opcionais | 0 |
| Obrigatórios faltantes | (nenhum) |
| Simulados | 4 |
| Não comprovados | 1 |
| Hash do alvo registrado pelo runner | `503b102bf3644606c4ef5c35ad0b64036f48b6e620e34ee366f8d011330ffcbc` |
| Hash da suíte registrado pelo runner | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| Hash da base registrado pelo runner | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |
| Código de saída | 0 |
| Veredito | APROVADO |

## 5. Execuções a partir da worktree autorizada

13 execuções tiveram o diretório de trabalho dentro de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing\.workspace\worktrees\f00c`:

- `A-worktree`
- `A-worktree-plano`
- `B-worktree`
- `B-worktree-plano`
- `C-qoder_continuity-worktree`
- `D-qoder_continuity_q06f01-worktree`
- `E-continuity_runner-worktree`
- `E-continuity_runner_modos-worktree`
- `F-qoder_continuity_worktree-worktree`
- `G-qoder_continuity_plano_de_controle-worktree`
- `H-qoder_continuity_confinamento-worktree`
- `I-qoder_continuity_contabilidade-worktree`
- `C-homologacao-AxD-worktree`

## 6. Skips e casos não comprovados agregados

| ID | Skips | Motivos | Não comprovados |
| --- | --- | --- | --- |
| `A-homolog` | n/a | (nenhum) | 0 |
| `A-homolog-plano` | n/a | (nenhum) | 0 |
| `A-worktree` | n/a | (nenhum) | 0 |
| `A-worktree-plano` | n/a | (nenhum) | 0 |
| `B-homolog` | n/a | (nenhum) | 0 |
| `B-homolog-plano` | n/a | (nenhum) | 0 |
| `B-worktree` | n/a | (nenhum) | 0 |
| `B-worktree-plano` | n/a | (nenhum) | 0 |
| `C-qoder_continuity-raiz` | 1 | `test_ctx19_equivalencia`: linha de base ausente | 2 |
| `C-qoder_continuity-worktree` | 1 | `test_ctx19_equivalencia`: linha de base ausente | 2 |
| `D-qoder_continuity_q06f01-raiz` | 0 | (nenhum) | 0 |
| `D-qoder_continuity_q06f01-worktree` | 0 | (nenhum) | 0 |
| `E-continuity_runner-raiz` | 0 | (nenhum) | 0 |
| `E-continuity_runner-worktree` | 0 | (nenhum) | 0 |
| `E-continuity_runner_modos-raiz` | 0 | (nenhum) | 0 |
| `E-continuity_runner_modos-worktree` | 0 | (nenhum) | 0 |
| `F-qoder_continuity_worktree-raiz` | 1 | `test_w09_symlink`: symlink indisponível na estação | 1 |
| `F-qoder_continuity_worktree-worktree` | 1 | `test_w09_symlink`: symlink indisponível na estação | 1 |
| `G-qoder_continuity_plano_de_controle-raiz` | 0 | (nenhum) | 0 |
| `G-qoder_continuity_plano_de_controle-worktree` | 0 | (nenhum) | 0 |
| `H-qoder_continuity_confinamento-raiz` | 2 | `test_k6_03_symlink_legitimo_dentro_da_raiz`: symlink indisponível nesta estação: OSError: [WinError 1314] O cliente não tem o privilégio necessário: 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_03_symlink_legitimo_dentro_da_raiz\\checkout\\real-interno' -> 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_03_symlink_legitimo_dentro_da_raiz\\checkout\\link-sym'; `test_k6_04_symlink_para_fora_da_raiz`: symlink indisponível nesta estação: OSError: [WinError 1314] O cliente não tem o privilégio necessário: 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_04_symlink_para_fora_da_raiz\\fora-do-checkout' -> 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_04_symlink_para_fora_da_raiz\\checkout\\fuga-sym' | 0 |
| `H-qoder_continuity_confinamento-worktree` | 2 | `test_k6_03_symlink_legitimo_dentro_da_raiz`: symlink indisponível nesta estação: OSError: [WinError 1314] O cliente não tem o privilégio necessário: 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_03_symlink_legitimo_dentro_da_raiz\\checkout\\real-interno' -> 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_03_symlink_legitimo_dentro_da_raiz\\checkout\\link-sym'; `test_k6_04_symlink_para_fora_da_raiz`: symlink indisponível nesta estação: OSError: [WinError 1314] O cliente não tem o privilégio necessário: 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_04_symlink_para_fora_da_raiz\\fora-do-checkout' -> 'C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\tmp\\qoder-continuity-tests\\confinamento\\test_k6_04_symlink_para_fora_da_raiz\\checkout\\fuga-sym' | 0 |
| `I-qoder_continuity_contabilidade-raiz` | 0 | (nenhum) | 0 |
| `I-qoder_continuity_contabilidade-worktree` | 0 | (nenhum) | 0 |
| `C-homologacao-AxD-raiz` | 0 | (nenhum) | 1 |
| `C-homologacao-AxD-worktree` | 0 | (nenhum) | 1 |

## 7. Mapeamento dos grupos A–I

**[deduzido]** O prompt nomeia nove grupos por descrição, não por arquivo. O mapeamento abaixo é
inferência minha, não uma correspondência declarada em lugar nenhum.

| Grupo | Descrição no prompt | Suíte executada | Testes | Natureza |
| --- | --- | --- | --- | --- |
| A | sintética original | `synthetic_tests.py` | 18 | script próprio |
| B | QA-AUTO | `regression_qoder04.py` | 18 | script próprio |
| C | contexto/histórico/recuperação | `test_qoder_continuity.py` | 42 | unittest via runner |
| D | Q06-F01 | `test_qoder_continuity_q06f01.py` | 18 | unittest via runner |
| E | testes novos do runner | `test_continuity_runner.py` + `test_continuity_runner_modos.py` | 10 + 11 | unittest via runner |
| F | execução em worktree | `test_qoder_continuity_worktree.py` | 11 | unittest via runner |
| G | configuração | `test_qoder_continuity_plano_de_controle.py` | 30 | unittest via runner |
| H | confinamento | `test_qoder_continuity_confinamento.py` | 18 | unittest via runner |
| I | compatibilidade/equivalência aplicáveis | `test_qoder_continuity_contabilidade.py` | 14 | unittest via runner |

**Ressalva de mapeamento.** Não existe no repositório uma suíte dedicada de compatibilidade ou
equivalência. O grupo I foi preenchido com a suíte de contabilidade operacional, que é a única
das nove cujo assunto é contábil e não de caminho, trava ou plano. A evidência de equivalência
propriamente dita é **CTX-19**, exercitada nas duas execuções `C-homologacao-AxD-*`. Se o titular
quiser outro preenchimento para I, a matriz precisa ser refeita para esse grupo.

## 8. Totais agregados

**[medido]** Soma das 26 execuções:

| Métrica | Valor |
| --- | --- |
| Execuções | 26 |
| Testes executados (soma das 26) | 536 |
| Aprovados | 498 |
| Falhas | 30 |
| Erros (suítes unittest) | 0 |
| Skips | 8 |
| Skips obrigatórios | 8 |
| Skips opcionais | 0 |
| Casos simulados | 28 |
| Casos não comprovados | 8 |
| Vereditos | 16 APROVADO · 6 INCOMPLETO · 4 REPROVADO |
| Códigos de saída | 16×0 · 6×2 · 4×1 |
| Diretórios de trabalho | 13 worktree · 9 raiz · 4 cópia homolog |

`erroDeParse`, `reportError`, `inconsistencia` e `configError` estão vazios nas 26 execuções
**[medido]**.

Por grupo:

| Grupo | Execuções | Testes | Aprovados | Falhas | Skips |
| --- | --- | --- | --- | --- | --- |
| A | 4 | 72 | 70 | 2 | 0 |
| B | 4 | 72 | 44 | 28 | 0 |
| C | 4 | 168 | 166 | 0 | 2 |
| D | 2 | 36 | 36 | 0 | 0 |
| E | 4 | 42 | 42 | 0 | 0 |
| F | 2 | 22 | 20 | 0 | 2 |
| G | 2 | 60 | 60 | 0 | 0 |
| H | 2 | 36 | 32 | 0 | 4 |
| I | 2 | 28 | 28 | 0 | 0 |

## 9. As 30 falhas: todas em configuração sem plano de controle

**[medido]** As 30 falhas estão inteiramente nas 4 execuções sem `QODER_CONTROL_PLANE` (A e B,
dois diretórios cada). Nenhuma execução com plano e nenhuma execução via runner teve falha.

### 9.1 Decomposição das 14 falhas de B

| Natureza | Casos | Detalhe medido |
| --- | --- | --- |
| Recusa do driver | 11 | `REFUSED`, `CIRCUIT_OPEN`, `plano-de-controle-incompleto` |
| Exceção no helper da suíte | 3 | `QA04`, `QA05`, `QA06`: `FileNotFoundError: ... 'sandbox/CONTROL-PLANE-ATTESTATION.json'` |

**[lido]** A causa das 3 exceções está no harness, não em D: `write_attestation()`
(`regression_qoder04.py:60`) devolve `(rc, out, _)` e **ignora o rc**; `tamper()` (`:73`) abre
`ATT` em leitura logo em seguida. Sem plano, `attest-write` é recusado, `ATT` nunca é criado e
`open(ATT)` estoura. A expectativa que o próprio `main()` registra para esses casos é
"sem exceção", então eles são contados como falha — mas a falha é da suíte, que pressupõe um
plano de controle.

### 9.2 A falha única de A

`T15` — "conflito com a automação antiga". Sem plano: `domainPorta`, `domainJobDisabled` e
`domainSemFlags` devolvem `REFUSED`, e `blockingCount` é `None`. Com plano: `BLOCKED`, `CLEAR`,
`BLOCKED`, `blockingCount: 0` **[medido]**. Sem plano o driver recusa a verificação de domínio
em vez de inventar um domínio — comportamento contratual da K.5.

### 9.3 Consequência

**[medido]** As suítes de 18 casos **presupõem** um plano de controle. Sem ele o resultado não é
evidência contra D: é a demonstração de que o driver não opera sem configuração. As execuções
informativas de A e B são as quatro com plano — **18/18 e 18/18, nos dois diretórios**.

### 9.4 Ausência de contaminação entre execuções

**[lido]** `fresh()` (`synthetic_tests.py:55`) remove e recria `SANDBOX` no início de **cada
caso**, e `main()` remove `SANDBOX` ao fim do run quando `QF_KEEP` não está definido.
**[medido]** `k8-homolog/sandbox` não existe após a matriz. As 8 execuções de A e B são
independentes entre si.

## 10. Veredito de homologação — não declarada

Critério da etapa: "homologação completa não declarada enquanto houver teste obrigatório omitido".

**[medido]** Há 8 skips na matriz e **todos são obrigatórios** — `opcionaisPulados = 0` nas 26
execuções. Três testes distintos permanecem omitidos e não podem ser exercitados nesta estação:

| Teste | Suíte | Motivo medido |
| --- | --- | --- |
| `test_w09_symlink` | F | `symlink indisponível na estação` |
| `test_k6_03_symlink_legitimo_dentro_da_raiz` | H | `OSError: [WinError 1314] O cliente não tem o privilégio necessário` |
| `test_k6_04_symlink_para_fora_da_raiz` | H | idem |

Um quarto skip, `test_ctx19_equivalencia`, é omitido **apenas** em modo `regressao`
("linha de base ausente") e é executado e aprovado nas duas execuções `C-homologacao-AxD-*`
**[medido]**. Não é lacuna da estação: é o contrato introduzido na K.3.

**A homologação completa do candidato D NÃO é declarada nesta etapa.** O que a matriz estabelece:
190 testes distintos, 536 execuções de teste, 0 falhas fora da configuração sem plano, 0 erros,
e 3 cenários de symlink não exercitados por privilégio do sistema.

## 11. Não comprovado

1. **Symlink (3 testes)** — privação de privilégio da estação, medida de duas formas na K.4 e
   reconfirmada aqui pelo motivo que o próprio unittest registrou. A equivalência entre symlink
   e junction é **[deduzido]**, não medição.
2. **Identidade do módulo nas execuções de A** — `synthetic_tests.py` **não** grava
   `qfTarget`/`qfSha256` no seu JSON; só `regression_qoder04.py` grava **[medido]**. Para as 4
   execuções de A o hash do módulo vem do executor da matriz, que calculou sha256 de D e da
   cópia `k8-homolog/qf.py`; os dois são idênticos (`503b102b…`) **[medido]**. Não há
   autodeclaração da suíte para A.
3. **Skips e erros nas suítes de 18 casos** — esses scripts não têm conceito de skip nem de erro
   de teste. O executor gravou `skips: 0` e `erros: null` **por construção**, não por medição.
   A §3 mostra `n/a` nesses campos.
4. **`suítesHomologadas` dentro de CTX-19** — o artefato declara
   `"18/18 sintética + 18/18 regressão nos dois módulos (execução separada, evidências g3-*.txt)"`.
   Isso é **[declarado]** e a K.8 **não** corrobora: as suítes de 18 casos rodaram aqui **só contra
   D**, não "nos dois módulos", e as evidências `g3-*.txt` são de outra missão. CTX-19 compara
   **5 comandos**, não a interface inteira.
5. **Portabilidade entre computadores** — o próprio manifesto declara: "Fixtures sintéticas dentro
   de uma única estação NÃO comprovam portabilidade operacional entre computadores reais"
   **[lido]**. Toda a matriz rodou em uma estação, `ESCRITORIO`.
6. **CTX-08** — `NAO_COMPROVADO` nos dois modos **[medido]**: o driver aceita `head`/`branch` como
   texto livre e não chama Git. Lacuna já conhecida, não introduzida aqui.
7. **Confinamento de `--root`/`--file` fora do projeto** — não é objeto desta etapa; a K.6 mediu
   que o driver não confina.

## 12. Ressalvas

- **R1 — higiene de fixtures (nova, medida nesta etapa).** As suítes G e H **não limpam** suas
  fixtures. **[medido]** ficaram 347 arquivos em
  `<RAIZ>/.workspace/tmp/qoder-continuity-tests/` — `plano-de-controle` 232, `confinamento` 115 —
  todos com mtime local 16:10–16:11, dentro da janela desta matriz. **[lido]**
  `test_qoder_continuity_plano_de_controle.py` não tem `tearDown`;
  `test_qoder_continuity_confinamento.py:104` tem um `tearDown` que remove apenas os links, não
  `self.base`. Isso **corrige** a afirmação da K.4 §9 de que a base "terminou vazia": ela terminou
  vazia para as suítes medidas lá, não para G e H. **[lido]** O `setUp` de ambas remove a base por
  teste antes de recriar, então o resíduo não contamina execuções posteriores — é ocupação de
  disco. A correção do `tearDown` é trabalho da K.10.
- **R2 — plano de controle não versionável.** Os 18/18 de A e B dependem de
  `QODER_CONTROL_PLANE` apontando para um plano com os IDs reais das automações e com
  `legacyLocks` cujo **conteúdo** corresponde ao caminho da fixture. Esse plano não pode ser
  versionado (K.5 R2). A matriz registra o hash do plano de exemplo usado (`9b68c0a7…`), mas a
  estação de destino precisa do seu próprio.
- **R3 — A não autodeclara o alvo.** Ver §11.2.
- **R4 — grupo I por inferência.** Ver §7.
- **R5 — skips de A e B não medidos.** Ver §11.3.
- **R6 — estado de D.** D permanece **não homologada**. A K.8 mede; não aprova.
- **R7 — ressalvas herdadas.** K.5 R1–R4, K.6 R1–R5 e K.7 R1–R7 continuam abertas e não foram
  reavaliadas nesta etapa.

## 13. Artefatos

| Arquivo | Bytes | sha256 |
| --- | --- | --- |
| `k8-matriz.json` | 97830 | `4aee926976d6b5f6e7c5332839ff7a151d03f452df9d8982e350def2fda6c210` |
| `k8/manifesto-regressao.json` | 29004 | `936ccc197f234cb7f6326ed36429db5c9adc4b7252cf0a8771145c7cc07377a4` |
| `k8/manifesto-homologacao.json` | 29188 | `a2eba7be1865c7899dfe30cfb02d47141df246829dff21f92fd6c603de145c72` |
| `k8/*.json` (26 relatórios por execução) | — | ver §4 |
| `.workspace/tmp/mkt-final-00/k8-matriz.py` | 13147 | `37b20debae4627c6254bd8b1b7841ce3f211bfff38cbeee5253c12740d9426f9` |
| `.workspace/tmp/mkt-final-00/k8-relatorio.py` | 10635 | `76cc83768f3efefeba6cd94bc80d449bf0891ee5055b8a452a82b537060af70f` |
| `.workspace/tmp/mkt-final-00/k8-manifest-regressao.txt` | 3380 | `74899ff21c5fcbd122060332d279d99a8d67cd706e62a9ed4d92bef951424dbd` |
| `.workspace/tmp/mkt-final-00/k8-manifest-homologacao.txt` | 3358 | `162871a324938563d69abc832e4130578b877de020f146e038cd6be0c983eeb4` |

O hash de `K8-MATRIZ-TESTES.md` não é registrado aqui: ele muda ao anexar estas seções. Os hashes
de todos os insumos estão na §1 e na §4. A cópia descartável `k8-homolog/` e o diretório
`k8-temp/` são temporários e estão na lista de limpeza da missão.

## 14. Parecer

**A matriz está completa e registrada; a homologação integral não é declarada.**

- "Matriz completa registrada em `K8-MATRIZ-TESTES.md` com todos os campos por execução":
  **cumprido com ressalva** — os 16 campos exigidos estão presentes nas 26 execuções, mas em 8
  delas (A e B) `erros` e `skips` são `n/a`, porque os scripts próprios não os produzem (§11.3).
- "Execução a partir da worktree autorizada incluída": **cumprido** — 13 das 26 execuções tiveram
  o diretório de trabalho dentro de `.workspace/worktrees/f00c`.
- "Homologação completa não declarada enquanto houver teste obrigatório omitido": **cumprido pela
  negativa** — 3 testes de symlink permanecem omitidos e são obrigatórios.

**[medido]** Nenhum arquivo fora de `<RAIZ>` foi criado nesta etapa. O estado do checkout
principal é o mesmo registrado na K.0: 3 arquivos rastreados modificados e 7 entradas não
rastreadas.



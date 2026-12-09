# Continuidade de automação — família de documentos

Documenta o mecanismo de continuidade usado pelas missões QODER-02/03/04/05: como um run
interrompido é retomado, como o estado é persistido e validado, e o que precisa existir em
qualquer estação para o mecanismo funcionar **sem herdar identidade de outra máquina**.

Escopo: infraestrutura auxiliar da automação. Nada aqui implementa funcionalidade do produto
Marca Salão, toca no ledger do plugin TaskFlow, publica, agenda ou consome API paga.

## Índice

| documento | o que responde |
| --- | --- |
| [CONTRATO-CONTINUIDADE.md](CONTRATO-CONTINUIDADE.md) | comandos, schemas, enums, transições, códigos de saída, precedência de resolução, travas, atestação, circuit breaker |
| [INVENTARIO-VERSIONAVEL.md](INVENTARIO-VERSIONAVEL.md) | o que é versionável, o que é estado de estação, e por quê |
| [MIGRACAO-E-ROLLBACK.md](MIGRACAO-E-ROLLBACK.md) | migrar do mecanismo legado para o versionado; reverter |
| [../operacao/QODER-RUNBOOK.md](../operacao/QODER-RUNBOOK.md) | operação: primeiros 60 segundos, trava viva, disparo agendado, renovação de atestação, plano preso |

## Peças do mecanismo

| peça | caminho versionado |
| --- | --- |
| driver de continuidade | `tools/qoder_continuity.py` |
| runner de suítes (modes, exit codes, relatório) | `tools/continuity_runner.py` |
| schemas JSON (draft-07, subset autovalidável) | `schemas/qoder-foundation-*.schema.json`, `schemas/qoder-continuity-runner-report.schema.json` |
| fixture sintética do plano de controle | `tools/tests/fixtures/control-plane.sintetico.json` |
| suítes de contrato | `tools/tests/test_qoder_continuity*.py`, `tools/tests/test_continuity_*.py` |
| runner oficial da fábrica (as suítes estão em `FAST_MODULES`) | `tools/run_tests.py` — ver [CONTRATO-CONTINUIDADE.md](CONTRATO-CONTINUIDADE.md) §16.1 |

## Condição de leitura

Este é documento **descritivo do mecanismo**, não autorização. Retomar trabalho técnico a partir
dele não autoriza commit, push, merge, PR, publicação, alteração de allowlist, render comercial
nem ativação de automação. Credenciais, UUIDs de job, session IDs e caminhos absolutos de máquina
**não pertencem** a nenhum arquivo desta pasta — ver
[INVENTARIO-VERSIONAVEL.md](INVENTARIO-VERSIONAVEL.md).

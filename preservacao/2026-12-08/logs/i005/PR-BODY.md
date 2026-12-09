# Pull Request — marcasalao-marketing

## 1. Resumo e objetivo

- **O que muda e por quê:** o item da fila do Video Studio ficava preso em `running` para
  sempre quando uma exceção não prevista ocorria na fase de **finalização** do render:
  `run_once` não protegia essa fase e `_worker_loop` descartava a exceção com
  `except Exception: pass`, de modo que nenhum caminho registrava estado terminal sem um
  reinício do servidor (I-22, observado no E2E da I-004). A finalização passa a liquidar o
  item em runtime pelo **mesmo critério de evidência** já usado no restart.
- Frente afetada: [x] Video Studio · [x] Fábrica/Tools · [x] Documentação/Governança
- Issue/autorização: OPERAÇÃO I-005 do titular (2026-12-02), continuidade da I-004. **Sem
  autorização de merge** — PR em rascunho.

## 2. Conformidade com regras permanentes

- [x] Nenhum arquivo criado ou mantido fora de `<RAIZ>`; worktree em
      `<RAIZ>/.workspace/worktrees/i005`, logs e evidências em `<RAIZ>/.workspace/logs/i005`,
      temporários de teste em `<RAIZ>/.workspace/tmp`.
- [x] **VIDEO CLEAN** (MKT-VIDEO-002) inalterado: nada nesta PR toca render, motor ou
      política de mídia. A promoção continua exigindo manifesto com `attemptId`/`profileId`
      e SHA-256 conferido por arquivo. Prova da modalidade real continua 0 faixas de áudio
      (ffprobe no lote positivo da prova HTTP abaixo).
- [x] `autoPublish: false` preservado; nada publicado, agendado ou criado em rascunho remoto
      de campanha. Nenhuma alteração em campanhas, `02-reels-shorts/` ou `tenants/`.
- [x] Isolamento multi-tenant respeitado (nenhum dado de marca tocado).
- [x] Nenhum caminho absoluto de estação introduzido em arquivo versionado (docs usam
      `<RAIZ>`).
- [x] Nenhuma credencial, token ou dado pessoal adicionado.
- [x] Conteúdo editorial e registros históricos não reescritos.

## 3. Sincronização documental

- [x] `docs/contexto/ESTADO-ATUAL.md` — nova seção "I-005 — Vivacidade da fila do Video
      Studio (02/12/2026)" com estado **em branch, não integrado**.
- [x] `docs/contexto/PROXIMOS-PASSOS.md` — nova seção com as 3 pendências decorrentes
      (autorizar integração, watchdog de ausência de progresso, guarda de limpeza).
- [x] `docs/governanca/MAPA-DOCUMENTAL.md` — registro do novo documento de auditoria.
- [x] Guias afetados: `docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md` (recuperação da
      fila em runtime + códigos de erro) e `docs/governanca/CI-E-PRS.md` (**contagens de
      faixa são contrato**: render 24 → 25, união 56 → 57).
- [x] `docs/README.md` — linha de índice.
- [ ] Schemas/fixtures: não aplicável (nenhum contrato de dados alterado).

## 4. Verificações executadas (evidência literal)

Base testada: `origin/main` @ `a89604c5b5a861e9a2e80a74135e1a876ec038e8`; código final
congelado antes da corrida autoritativa. Ambiente: Windows 10.0.26200 x64, Python 3.15.2,
FFmpeg/FFprobe portáveis 9.1-essentials.

Corrida autoritativa **única e sequencial sobre o commit congelado
`761dff25c3760fceba1681c98a87d79df78be64b`**, lançada com `git status` limpo e conferida no
fim: `tools/studio_queue.py` = `d976a8983dcd44b0bdddb3aa7218ee84713e468ff6648e0645c4e9213efb7b1b`
e o arquivo de teste = `7f9af109f1f5dbfeec45140be80ba16ad67fbc42be82f413d8f0d1c51acf5f56`,
**idênticos antes e depois** (janela 17:32:05 → 17:49:36 UTC-3, 2026-12-02).

| Comando | Resultado |
| --- | --- |
| `python tools/tests/test_studio_queue_finalization.py` | **9 testes, 0 falhas, 0 erros, 0 skips** — 160,082 s |
| `python tools/tests/test_queue_process_restart.py` | 3 testes OK — 58,118 s |
| `python tools/tests/test_studio_queue.py` | 12 testes OK — 250,433 s |
| `python tools/tests/test_video_studio.py` | 55 testes OK, **1 skip** — 400,717 s |
| `python tools/ci_hyperframes_queue_proof.py --port 8815` | `exit=0` — `hyperframes-queue CI HTTP proof ok`; positivo `batch-43e0964dd7`, guardrails `batch-a61365ca85`, recuperação `batch-35dac692a5`; ZIP `7a0023fa6639c170d2013027de1160d7b67430fd295d96d264de590d143ec3b8` |
| `python tools/tests/test_run_tests.py` | 47 testes OK — 3,809 s |
| `partition_modules('.')` | smoke **28** / fast **32** / render **25** (união 57), `unclassified 0`, `absent 0` |
| `python tools/verify_egm_install.py` | OK — 8 skills, 10 agents, 5 standards |
| `python tools/tenant_validator.py --all --json` | `ok: true`, 5 tenants |
| `python tools/workspace_doctor.py --check --json` | `ffmpeg` **ok**, `tmp` ok, `worktrees` warn (2), `archives` **fail** (92) |

- **RED antes do GREEN** (a89604c + só o teste novo):
  `AssertionError: item item-b3a8fbc94f nao atingiu estado terminal em 180.0s; ultimo=running`
  — `Ran 1 test in 186.749s / FAILED (failures=1)`. O log inteiro tem **uma** ocorrência de
  `Traceback` (a do `unittest`) e **nenhuma** da exceção injetada: prova do `except Exception:
  pass` que escondia o aborto.
- Skip único: `test_inventory_rejects_escape_absolute_and_symlink`
  (`tools/tests/test_video_studio.py:250`, symlink indisponível em Windows nesta estação).
- `archives` fail é estado preexistente da estação: 8 mídias sem manifesto ativo (as mesmas da
  N-001) + 84 declaradas e ausentes (mídia não versionada). **0** das 92 linhas mencionam a
  I-005; nada foi apagado ou movido.
- **Não executado:** `tools/release_check.py` completo — o gate pesado roda na CI a partir do
  SHA deste PR.
- Evidências literais (logs): `<RAIZ>/.workspace/logs/i005/frozen-sumario.txt` e `frozen-*.log`
  (diretório local de estação, fora do Git por desenho; os trechos citados estão neste corpo).

## 5. Riscos e limitações

- **A exceção original da I-004 não foi recuperada** — ela foi justamente descartada pelo
  `except Exception: pass` que esta PR remove. O que está provado é o **mecanismo** de
  travamento e sua correção, por injeção de falha nos pontos reais de finalização.
- **Não cobre hang sem exceção**: vivacidade garantida para exceção capturada, não para
  ausência de progresso. Sem watchdog nesta PR (decisão pendente do titular).
- `EXECUTION_ABORTED` é um `error_code` novo. O painel exibe `errorMessage` como texto e não
  enumera códigos, então **não** exige mudança de UI; quem filtrar histórico por código passa
  a ter mais um valor.
- A suíte grava em `<RAIZ>/.workspace/` e exige FFmpeg: por isso entrou em `RENDER_MODULES`,
  não em `FAST_MODULES` (a faixa `--fast` é o gate oficial leve).
- **Não autoriza**: merge, publicação de campanhas, alteração da produção HF-007, limpeza de
  diretórios de terceiros.

## 6. Handoff

- Base: `main` @ `a89604c5b5a861e9a2e80a74135e1a876ec038e8` · Branch:
  `codex/i005-queue-liveness`
- Worktree: `<RAIZ>/.workspace/worktrees/i005` (removível com `git worktree remove`, nunca
  `robocopy /MIR` — ver §8 do relatório)
- Arquivos alterados:
  - `tools/studio_queue.py` (186+/92−)
  - `tools/tests/test_studio_queue_finalization.py` (novo, 395 linhas, 9 testes)
  - `tools/run_tests.py` (registro da suíte em `RENDER_MODULES`)
  - `docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md`
  - `docs/governanca/CI-E-PRS.md`
  - `docs/governanca/MAPA-DOCUMENTAL.md`
  - `docs/README.md`
  - `docs/contexto/ESTADO-ATUAL.md`, `docs/contexto/PROXIMOS-PASSOS.md`
  - `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` (novo)
- Próxima ação segura: revisão humana + autorização de merge pelo titular; depois `git fetch`
  nas outras estações (alinhar por Git, não por cópia).

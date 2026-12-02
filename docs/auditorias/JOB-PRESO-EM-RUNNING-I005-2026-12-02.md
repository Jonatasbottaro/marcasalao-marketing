# I-005 — Job preso em `running` após exceção na finalização do render

Operação: **I-005** (correção do defeito **I-22**, observado durante o E2E da I-004).
Base técnica: `origin/main` @ `a89604c5b5a861e9a2e80a74135e1a876ec038e8` (merge da PR #40).
Branch: `codex/i005-queue-liveness` · **PR Draft #48** ·
Worktree: `<RAIZ>/.workspace/worktrees/i005`.
Data: 2026-12-02. Estado: **implementado e testado em branch; não integrado** (sem merge).
Código testado: `761dff25c3760fceba1681c98a87d79df78be64b` (a documentação deste relatório é
posterior e não altera comportamento — ver §6.1).

Este documento é a fonte canônica do defeito I-22 e de sua correção. A I-004 não deixou
registro versionado do achado — a menção anterior vivia só em handoffs de sessão.

## 1. Sintoma

No teste ponta a ponta da I-004, um item da fila do Video Studio ficou **`running` para
sempre** depois que o processo filho de render concluiu. A única forma de destravar era
reiniciar o servidor, que então aplicava `recover_on_startup`. Nada no runtime sinalizava
a anomalia: o erro era descartado silenciosamente.

## 2. Cadeia de código antes da correção

| Etapa | Local (pré-correção) | O que fazia |
| --- | --- | --- |
| Reserva do item | `tools/studio_queue.py::_claim_next_item` | grava `running`, cria tentativa, staging e cerca |
| Execução + finalização | `tools/studio_queue.py::_execute_item` | espera o filho, verifica promoção, registra revisão, grava `export-status`, commita a transação terminal, limpa staging no `finally` |
| Chamada do item | `tools/studio_queue.py::run_once` (1867–1880) | **sem** qualquer proteção em torno de `_execute_item` |
| Laço do executor | `tools/studio_queue.py::_worker_loop` | `except Exception: pass` |
| Reconciliação | `tools/studio_queue.py::recover_on_startup` (1498) | varre `WHERE status='running'` **somente no boot** |

## 3. Causa raiz (comprovada)

Duas camadas independentes, ambas necessárias para o travamento:

1. **`run_once` não protegia a finalização.** Depois que o filho terminava, qualquer
   exceção não prevista — verificação de promoção, registro de revisão, gravação do
   artefato de status, transação no banco — escapava de `run_once`. O item já estava em
   `running` com tentativa aberta, e o `finally` de `_execute_item` só limpa arquivos: ele
   nunca escreve estado terminal.
2. **`_worker_loop` engolia a exceção.** `except Exception: pass` removia o traceback, de
   modo que o operador não via nem o erro nem a consequência. O resultado líquido: estado
   terminal nunca registrado, e a única via de saída (`recover_on_startup`) dependia de
   reiniciar o processo.

**Hipótese rebaixada:** deadlock de bloqueio (`_db_lock`/`_active_lock`) foi considerada e
descartada — a evidência mostra conclusão do filho seguida de exceção propagada, não
espera indefinida; e `cancel_item` aceita apenas item `queued`, então não havia corrida com
a liquidação. Um hang real continuaria preso, e isso segue **fora do escopo** desta
operação (§7).

## 4. Evidência RED (antes da correção)

Comando: `python tools/tests/test_studio_queue_finalization.py TestQueueFinalizationLiveness.test_01_excecao_na_finalizacao_leva_a_estado_terminal`
Árvore: `a89604c` + teste novo, sem correção. Log: `<RAIZ>/.workspace/logs/i005/red-test01-pre-fix.log`.

```
FAIL: test_01_excecao_na_finalizacao_leva_a_estado_terminal
AssertionError: item item-b3a8fbc94f nao atingiu estado terminal em 180.0s; ultimo=running
Ran 1 test in 186.749s

FAILED (failures=1)
```

O render do filho concluiu; a exceção do hook de teste foi levantada na finalização; o item
permaneceu `running` até o timeout do teste. Reproduz o mecanismo do incidente da I-004.

O log inteiro tem **uma** ocorrência de `Traceback` (a do próprio `unittest`) e **nenhuma**
do texto da exceção injetada (`falha simulada`). A exceção que causou o travamento nunca
chegou a nenhum destino observável — é a prova direta da camada 2 da causa raiz, e o mesmo
silêncio que tornou a causa imediata do incidente da I-004 irrecuperável.

## 5. Correção

Quatro mudanças, mais uma refatoração mínima de suporte — nenhuma alteração de arquitetura
audiovisual, de contrato de entrega ou da política VIDEO CLEAN.

| # | Mudança | Local (pós-correção) |
| --- | --- | --- |
| 0 | Extrair o corpo do laço de reconciliação em método por item, **movimento puro** (mesma SQL, mesma ordem, sem mudança de semântica), para reuso em runtime sem varrer itens alheios | [`tools/studio_queue.py#L1512`](../../tools/studio_queue.py) `_reconcile_running_item` |
| 1 | `run_once` passa a capturar exceção não prevista da execução/finalização, registrá-la com traceback e liquidar o item | `run_once` (L1872) |
| 2 | Liquidação em três camadas, cada uma condicionada a `status == 'running'`: reconciliação pelo critério de promoção → falha estruturada `EXECUTION_ABORTED` → gravação direta no banco | `_settle_crashed_item` (L1927), `_force_interrupted_status` (L1896), `_item_is_running` (L1889) |
| 3 | `_worker_loop` registra o aborto (primeira ocorrência e a cada 100 seguidas) em vez de descartar | `_worker_loop` (L1958) |
| — | Suíte de regressão registrada em `RENDER_MODULES` de `tools/run_tests.py`; sem isso o gate de CI nunca a executaria | `tools/run_tests.py` |

Contrato preservado: um item só vira `completed` quando a **promoção é comprovada** —
manifesto verificado em disco pelo mesmo caminho usado no restart. Sem prova, o resultado é
`interrupted` com erro estruturado, e nenhuma entrega é reivindicada.

## 6. Verificação

### 6.1 Corrida autoritativa (árvore congelada)

Toda a evidência abaixo vem de **uma única corrida sequential sobre o commit
`761dff25c3760fceba1681c98a87d79df78be64b`**, lançada com `git status` limpo e conferida ao
terminar: `tools/studio_queue.py` = `d976a8983dcd44b0bdddb3aa7218ee84713e468ff6648e0645c4e9213efb7b1b`
e `tools/tests/test_studio_queue_finalization.py` =
`7f9af109f1f5dbfeec45140be80ba16ad67fbc42be82f413d8f0d1c51acf5f56`, **idênticos antes e depois**
(janela 17:32:05 → 17:49:36, UTC-3). Sumário: `<RAIZ>/.workspace/logs/i005/frozen-sumario.txt`;
logs completos `frozen-*.log` no mesmo diretório.

| Verificação | Comando | Resultado |
| --- | --- | --- |
| Vivacidade da finalização (nova) | `python tools/tests/test_studio_queue_finalization.py` | **9 testes, 0 falhas, 0 erros, 0 skips** — 160,082 s |
| Reinício com item em `running` | `python tools/tests/test_queue_process_restart.py` | 3 testes OK — 58,118 s |
| Contratos existentes da fila | `python tools/tests/test_studio_queue.py` | 12 testes OK — 250,433 s |
| Painel/Studio | `python tools/tests/test_video_studio.py` | 55 testes OK, **1 skip** — 400,717 s |
| HyperFrames em HTTP (modalidade real) | `python tools/ci_hyperframes_queue_proof.py --port 8815` | `exit=0` — `hyperframes-queue CI HTTP proof ok`; lote positivo `batch-43e0964dd7`, guardrails `batch-a61365ca85`, recuperação `batch-35dac692a5`; ZIP `7a0023fa6639c170d2013027de1160d7b67430fd295d96d264de590d143ec3b8` |
| Contrato das faixas de teste | `python tools/tests/test_run_tests.py` | 47 testes OK — 3,809 s |
| Contagens de partição | `partition_modules('.')` | smoke **28** / fast **32** / render **25** (união 57), `unclassified: 0`, `absent: 0` |
| Bundle EGM | `python tools/verify_egm_install.py` | OK — 8 skills, 10 agents, 5 standards |
| Contratos de tenant | `python tools/tenant_validator.py --all --json` | `ok: true`, 5 tenants |
| Saúde do ambiente | `python tools/workspace_doctor.py --check --json` | `ffmpeg` **ok** (confirma a restauração do §8), `tmp` ok, `worktrees` warn (2), `archives` **fail** (92) |

Detalhes que precisam ficar explícitos:

- O único skip é `test_inventory_rejects_escape_absolute_and_symlink`
  (`tools/tests/test_video_studio.py:250`): criação de symlink indisponível nesta estação
  Windows. As partes de escape/caminho absoluto rodam antes, por `subTest`. É limitação de
  estação, não desta mudança.
- `test_run_tests.py`, EGM, tenants e `workspace_doctor` rodaram **dentro da mesma janela**,
  sobre o mesmo HEAD. A única alteração concorrente foi documental (os cinco arquivos de
  `docs/` deste relatório), e nenhuma das suítes nem o `release_check` leem esses documentos
  — conferido por `grep` por `docs`, `CI-E-PRS`, `ESTADO-ATUAL`, `RUNBOOK-OPERACIONAL` e
  `MAPA-DOCUMENTAL` nos quatro módulos de teste e na prova HTTP: **zero ocorrências**. Por
  isso a corrida permanece autoritativa.
- O fail de `archives` é estado preexistente desta estação: **8** mídias em
  `.workspace/archives/` sem manifesto ativo (as mesmas já classificadas em
  [MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md](MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md)) e **84**
  mídias declaradas em manifesto mas ausentes em disco (mídia não versionada). Nenhuma das 92
  linhas menciona a I-005, e nada foi apagado ou movido nesta operação.
- **Não executado:** `python tools/release_check.py` completo (o gate pesado corre na CI a
  partir do SHA deste PR). Nada nesta PR depende de resultado que não esteja listado acima.
- **CI no SHA do PR:** a leitura do fechamento da operação registrou 6 check-runs em `1457f7ec`
  ainda `in_progress`. **Estado final apurado em 02/12/2026:** no head definitivo
  `07b9462d409e7c46c0d721c76261c38f2adcdd23` os **6 check-runs fecharam `success`** (`ubuntu-latest`
  e `windows-latest` · `render real`, duplicados por gatilho, e `ubuntu-latest` e `windows-latest` ·
  `HyperFrames 0.9.103`). A PR #48 foi **integrada** à `main` no mesmo dia pelo merge commit
  `823d75198ee367ad5b0da4390677a54ff4daac1c` (`--no-ff`, base `a89604c5b5a861e9a2e80a74135e1a876ec038e8`,
  branch `codex/i005-queue-liveness` preservada). Evidência em `<RAIZ>/.workspace/logs/i006/`.


### 6.2 Mapeamento das garantias pedidas

| Garantia | Evidência |
| --- | --- |
| Sucesso real termina `completed` com manifesto existente | `test_01` (hook falha **depois** da promoção → `completed`, `deliveryManifestPath` aponta para arquivo que existe em disco) |
| Exceção registrada com traceback | `test_01`, `test_02`, `test_03` (stderr contém o traceback e a linha `RuntimeError: falha simulada na finalizacao (I-005)`) |
| Falha estruturada, sem entrega indevida | `test_02` (`interrupted` + `EXECUTION_ABORTED` + `deliveryManifestPath is None`) |
| Vivacidade quando até o artefato de status falha | `test_03` e `test_09` (`_write_export_status` lança `OSError`; item ainda liquida pelo banco) |
| Executor continua após aborto | `test_04` (segundo item do mesmo worker conclui `completed`) |
| Limpeza de staging sem reter arquivos de trabalho | `test_05` captura o `staging_dir` da tentativa no momento do aborto e a asserção de ausência de arquivos só é vacuante se a limpeza falhar: até o hook, `_execute_item` já escreveu `request.json`, `stdout.json`/`stderr.log` e a árvore do filho (`tools/studio_queue.py:1711-1760`) |
| Item já terminal não é rebaixado | `test_06` (execução marca `completed` e depois aborta → permanece `completed`, sem `errorCode`) |
| Sem promoção sem evidência | `test_07` (claim sem render → `interrupted`/`INTERRUPTED_INCONCLUSIVE`, sem `deliveryVersionId`, tentativa coerente com o item) |
| Recuperação atua só sobre o item afetado | `test_08` (vizinho forjado em `running` permanece `running`) |
| Invariantes do último recurso no banco | `test_09` (item + tentativa + batch consistentes, `finishedAt` presente, reencaminhável sem restart) |
| Reencaminhamento sem reiniciar | `test_02` e `test_09` (`retry_item(use_current=False)` → `queued`) |
| Modalidade real HyperFrames e HTTP do painel | `tools/ci_hyperframes_queue_proof.py` — lote positivo, negativo de guardrails e lote de recuperação |
| Contratos das faixas de teste | `tools/tests/test_run_tests.py` (47 testes) + `partition_modules('.')` |

### 6.3 Limites do que foi provado

A suíte injeta a exceção em pontos de finalização reais (hook pós-promoção, verificação de
promoção, gravação do artefato de status) e usa render verdadeiro de um clipe de 2 s com
FFmpeg. Ela **não** reproduz a exceção original da I-004 — a causa imediata do incidente
não ficou registrada em log (era exatamente o buraco que a camada 2 desta correção fecha) —
nem cobre hang sem exceção (§7).

## 7. Fora do escopo (registrado, não corrigido)

- **Hang sem exceção.** Se o filho não responder, o `proc.wait(EXPORT_TIMEOUT_SECONDS)` já
  limita; mas um travamento dentro do próprio processo do executor não tem watchdog por
  item. A correção cobre exceção, não ausência de progresso.
- **`shutil.rmtree(..., ignore_errors=True)` no `finally`.** Falha de limpeza continua
  silenciosa; o item já está liquidado, então não afeta vivacidade.
- **Cerca recriada como marcador.** No aborto em runtime, o `finally` de `_execute_item` já
  removeu o arquivo de cerca; `_reconcile_running_item` então escreve de novo um marcador
  `{"revoked": true}` em `queue-fences/<attempt_id>.fence`. É intencional e inerte para a
  fila: o único leitor é o filho (`tools/render_hyperframes.py::verify_attempt_fence`, que
  recusa promover quando `revoked`), então um processo atrasado também fica bloqueado.
  Resíduo de arquivo por aborto — herdado do caminho de restart, não corrigido aqui.
- **Evidência do aborto dentro do staging.** O staging é removido na liquidação; o rastro
  fica no traceback e no banco, não em arquivo dentro do staging.
- **Normalização CRLF/LF (G7).** Intencionalmente não tocada.

## 8. Incidente de limpeza da I-004 (FFmpeg compartilhado)

**O que houve.** Durante a limpeza de áreas da I-004, um `robocopy <origem vazia> <worktree> /MIR`
foi executado sobre um diretório que continha **junção** (reparse point) apontando para o
FFmpeg portável compartilhado do checkout principal. O `/MIR` seguiu a junção e removeu os
binários de terceiros, que vivem fora da worktree.

**Restauração (feita nesta operação).** `python tools/bootstrap_ffmpeg.py --json` devolveu
`ok: true, status: installed, gitignored: true`. Conferência real dos arquivos em
`<RAIZ>/.workspace/tools/ffmpeg/`:

| Arquivo | Tamanho | Versão (`-version`) | SHA-256 |
| --- | --- | --- | --- |
| `ffmpeg.exe` | 110 590 976 | `9.1-essentials_build-www.gyan.dev` | `ed8f66cb877087a96f5bbb40a2944f0e764f2ad8870d5cb647360d912e62bc07` |
| `ffprobe.exe` | 110 374 912 | `9.1-essentials_build-www.gyan.dev` | `df0199f606faa88e9ad192732a7c3987acfb647663534c297772e17730611a08` |

O `sha256` que `bootstrap_ffmpeg.py` imprime no JSON é o do **pacote zip baixado**
(calculado em `_download`, antes da extração) — não o dos executáveis. Registro desta
estação: `b9bbbb3acece000cbeec994f856649354e52c773807841e78908374b24d658fd`. Como o zip é
apagado pelo `_cleanup` da própria ferramenta, a conferência autoritativa dos binários é a
tabela acima. `build_video.get_ffmpeg()` / `get_ffprobe()`, chamados a partir da worktree,
resolvem para exatamente esses caminhos, e as suítes desta operação rodaram com eles.

A worktree desta operação **não tem junção**: `dir /AL <worktree>/.workspace` não lista
reparse points, e a resolução dos binários cai no diretório do checkout principal porque a
N-001 fez `ensure_video_tools()` consultar o `.workspace/tools/ffmpeg` do repositório
principal. A junção que o `/MIR` seguiu era resíduo do layout anterior à N-001 — hoje uma
junção em `.workspace/tools/` de worktree é anomalia a investigar, não pré-requisito.

**Guarda de limpeza proposta (não implementada — exige decisão do titular).**

1. **Proibir `robocopy /MIR` e qualquer espelhamento com exclusão** dentro de
   `<RAIZ>/.workspace/`. Remoção de área de trabalho é `git worktree remove` +
   `git worktree prune`; nada mais.
2. **Verificação antes de apagar árvore:** resolver o destino com `os.path.realpath`, exigir
   prefixo `<RAIZ>/.workspace/` (ou o diretório versionado declarado), e **recusar** se o
   caminho ou qualquer ancestral abaixo da raiz for reparse point:

   ```python
   import os, stat
   FILE_ATTRIBUTE_REPARSE_POINT = 0x400  # stat.FILE_ATTRIBUTE_REPARSE_POINT no Windows
   def _reparse_inside(root, path):
       bad = []
       for dirpath, dirnames, _files in os.walk(path):
           for d in dirnames:
               st = os.lstat(os.path.join(dirpath, d))
               if getattr(st, 'st_file_attributes', 0) & FILE_ATTRIBUTE_REPARSE_POINT:
                   bad.append(os.path.join(dirpath, d))
       return bad
   ```

   `os.path.islink()` **não** detecta junção do Windows (confirmado nesta estação:
   `islink(juncao) == False`, `isdir == True`, `st_file_attributes & REPARSE == True`), então
   a guarda precisa ler o atributo de reparse explicitamente.
3. **Não depender do comportamento da biblioteca para a segurança.** Teste local nesta
   estação (Python 3.15.2): `shutil.rmtree` removeu a junção e **não** atravessou — o
   arquivo do alvo sobreviveu. Isso é comportamento observado, não contrato garantido entre
   versões; a política de limpeza não deve descansar sobre ele.
4. **Nunca limpar diretório de terceiros.** Ferramenta portável fora do controle do Git só é
   removida por sua própria rotina de bootstrap, com autorização explícita.

## 9. Arquivos alterados

| Arquivo | Tipo | Conteúdo |
| --- | --- | --- |
| `tools/studio_queue.py` | código | `import traceback`; `_reconcile_running_item`; `run_once` protegido; `_item_is_running`, `_force_interrupted_status`, `_settle_crashed_item`; log limitado no `_worker_loop` (186+/92−) |
| `tools/tests/test_studio_queue_finalization.py` | **novo** | 9 testes de vivacidade e de evidência |
| `tools/run_tests.py` | gate | suíte registrada em `RENDER_MODULES` (faixas: smoke 28 / fast 32 / render 25, união 57) |
| `docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md` | operação | novos itens em "Recuperação da fila": liquidação em runtime, critérios e códigos `EXECUTION_ABORTED` / `INTERRUPTED_INCONCLUSIVE` |
| `docs/governanca/CI-E-PRS.md` | contrato | contagens das faixas atualizadas para a base desta branch |
| `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` | este relatório | — |
| `docs/README.md`, `docs/governanca/MAPA-DOCUMENTAL.md`, `docs/contexto/ESTADO-ATUAL.md` | índice/estado | registro do documento e do estado técnico |

## 10. Riscos restantes

- A exceção original da I-004 permanece **desconhecida em conteúdo** (só o mecanismo é
  provado). O log agora a revela na primeira ocorrência futura.
- `EXECUTION_ABORTED` é um `error_code` novo. O painel não precisa de alteração: a aba da
  fila exibe `errorMessage` como texto
  ([`tools/studio/frontend/src/components/ProductionQueueTab.jsx:388-392`](../../tools/studio/frontend/src/components/ProductionQueueTab.jsx#L388-L392))
  e nenhum consumidor enumera códigos — a única comparação literal existente no frontend é
  `FRAMING_MEDIA_METADATA_UNSUPPORTED` no painel legado (`tools/studio/app.js:1608`). Quem
  filtrar histórico por código passa a ter mais um valor. Descrito em
  [../migracao-hyperframes/RUNBOOK-OPERACIONAL.md](../migracao-hyperframes/RUNBOOK-OPERACIONAL.md).
- Sem watchdog para ausência de progresso (§7): vivacidade garantida para **exceção**, não
  para travamento.
- A liquidação em runtime roda no thread do executor; se o processo inteiro morrer, o
  reinício continua sendo o caminho (`recover_on_startup`), inalterado.

## 11. Recomendação de integração

Integrar como correção pontual de fila, na sequência: rebase/merge da branch sobre a
`main` vigente, com o gate `local-render-validation.yml` verde no SHA do PR e revisão humana.
Nada nesta mudança autoriza publicação de campanhas, alteração de produção HF-007 ou
integração de outras PRs. Esta operação **não executou merge**.

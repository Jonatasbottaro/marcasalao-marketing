# Pull Request — marcasalao-marketing

Missão **N-003 — Consolidação e Preparação Operacional** (PROMPT MASTER N-003, modo
autônomo/progressivo/modular/auditável). PR **Draft**, empilhada sobre a base da PR #40
(`codex/nightly-consolidation-20261130` @ `577f63ab`), exatamente como autorizado. Nada nesta
PR altera o estado da #40 nem efetua merge.

## 1. Resumo e objetivo

- O que muda e por quê: fecha-se o trabalho técnico da N-003 em torno de **verificação medida,
  não de funcionalidade nova** — cinco defeitos de layout do Video Studio corrigidos com prova
  em Chromium nas 7 larguras pedidas (o assunto do commit `e1944a9` diz "quatro" porque os
  **pisos de grade em px fixo** entraram no mesmo commit como quinta correção), uma
  **cegueira real do gate `release_audit`** quanto à
  faixa de áudio (o manifesto era conferido contra si mesmo; agora o MP4 é medido), os schemas
  restringidos ao vocabulário que o interpretador executa, `permissions:`/`timeout-minutes`
  equalizados nos workflows, o falso positivo do tier `--render` corrigido na asserção, **o teto de
  tempo do próprio gate de render corrigido** (45 min **cancelava** o job, cuja duração medida é
  ~70 min → 90, com regressão em `tools/tests/test_ci_workflows.py`), e os documentos de auditoria
  que registram o que foi medido, o que falhou e por quê — incluindo o parecer de integração da
  #40, o pacote de decisões humanas (NS-001) e o **relatório final A–T com a matriz de prontidão
  operacional de 23 áreas**.
- Frente afetada: [ ] Editorial (00–06) · [x] Fábrica/Tools · [x] Video Studio ·
  [ ] Platform (núcleo TS) · [ ] Temporal · [x] Documentação/Governança ·
  [ ] Integrações de marca
- Issue/autorização do titular relacionada: PROMPT MASTER N-003 (janela de 01–02/12/2026).
  **A integração da PR #40 não está autorizada por esta missão** — o parecer é insumo de
  decisão, não pedido de merge.

## 2. Conformidade com regras permanentes

- [x] Nenhum arquivo criado ou mantido fora de `<RAIZ>` (`git rev-parse --show-toplevel` =
      `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`); worktree em
      `<RAIZ>/.workspace/worktrees/n003`, logs e probes em `<RAIZ>/.workspace/logs/n003/` e
      `<RAIZ>/.workspace/tmp/n003/`.
- [x] Vídeo **VIDEO CLEAN** (MKT-VIDEO-002): **nenhuma mídia é entregue nesta PR** — não há MP4,
      SRT ou narração no diff (`git diff --name-only 577f63ab..HEAD | grep -E '\.(mp4|srt|txt)$'`
      = vazio). A mudança vai na direção contrária do descumprimento: o gate de release passa a
      **medir a faixa de áudio no arquivo** e reprova divergência declarada × real
      (`AUDIO_DECLARADO_DIVERGE_DO_ARQUIVO`), com aviso não bloqueante quando a estação não tem
      ffprobe (`AUDIO_NAO_MEDIDO`).
- [x] `autoPublish: false` em toda a cadeia: nenhuma rota de publicação foi tocada; a evidência
      do gate de empacotamento corre nesta base devolve `{"ok": true, "autoPublish": false,
      "checkedCount": 0}`. **Este `checkedCount: 0` significa zero pacotes conferidos, não um
      pacote validado** — ver §5. Nada publica, agenda ou cria rascunho remoto.
- [x] Isolamento multi-tenant: `tenant_validator --all --json` → `ok: true` (5 tenants, 0
      inválidos); `release_audit --strict` reporta `tenants: {total: 5, valid: 5, invalid: 0}` e
      `campaigns: {total: 14, deliveriesFailed: 0, packagesFailed: 0, derivativesFailed: 0}`.
      Nenhuma comparação entre nichos foi introduzida.
- [x] Nenhum caminho absoluto de estação em arquivo versionado. Varredura **só das linhas
      adicionadas** por este diff (`git diff -U0 577f63ab..HEAD | grep '^+'`): **0 ocorrências** de
      `C:\`/`C:/`, `D:/`, `/home/`, `/dados/`, `%TEMP%`; os documentos usam `<RAIZ>` ou caminho
      relativo. As ocorrências que ainda existem na árvore são anteriores a esta base e descritivas
      (`docs/contexto/ESTADO-ATUAL.md:2249`, `docs/contexto/HANDOFF.md:330`,
      `docs/governanca/CI-E-PRS.md:133`) ou são o fixture falso que o próprio detector reprova
      (`tools/tests/test_release_audit.py:526`, `test_14_absolute_path_leak_fails`). O `mainRoot`
      absoluto aparece só no JSON de evidência local, fora do Git.
- [x] Nenhuma credencial, token, cookie ou dado pessoal adicionado.
- [x] Conteúdo editorial não alterado: nada em `00–06`, nenhuma aprovação reescrita, nenhum
      registro histórico alterado retroativamente. As campanhas continuam **não aprovadas**;
      claims e publicação seguem pendentes de decisão humana (NS-001).
- [x] Mídias órfãs e arquivos históricos **preservados**: nenhuma das 8 mídias órfãs em
      `.workspace/archives/operacao-resultado-23/` e `…-24/` foi removida, e nenhuma mídia de
      sessão anterior foi tocada. A limpeza exige autorização explícita e segue pendente.

## 3. Sincronização documental obrigatória

- [x] `docs/contexto/ESTADO-ATUAL.md`: tabela de base com o head final (`6e8c125`, 10 commits /
      30 arquivos / +1.895 / −64) e a linha da PR empilhada ainda **dependente do Submit humano**;
      parágrafo de gates reescrito com os números finais (smoke **29/443/1 skip/123,4 s**, fast
      **32/508/1 skip/459,2 s** no `86157c5`, render **365/0 falhas/2 skips/2.596,4 s `ok: true`**),
      os dois commits de código/teste que faltavam (`86157c5`, `6e8c125`) e o registro explícito de
      que **nenhum CI verde é declarado** com os jobs de `6e8c125` em execução; a cadeia
      `release_check` continua **abortando no 5º gate por estado de disco da estação**, e os
      achados abertos seguem listados (incluindo o gate de empacotamento com `checkedCount: 0`).
- [x] `docs/contexto/PROXIMOS-PASSOS.md`: item técnico **6** criado e depois **reescrito com a
      forma aplicada** — a asserção de `test_studio_templates.test_05` foi escopada ao projeto do
      teste (forma (c)), deixando as formas (a) raiz sintética e (b) loja em tmp como
      endurecimento opcional. Itens técnicos novos: **7** (teto de tempo × duração medida, com o que
      ficou aberto), **8** (`skipReasons` no payload do runner) e **9** (paridade do guard de
      FFmpeg do `test_factory_cli`, que é um dos dois skips do tier pesado). Item 1
      (`REQUIRE_RENDER`), 2 (`failureCode`), 3 (paridade Python×Ajv), 4 (pin de 21 `uses:`) e 5
      (19 arquivos versionados dentro de `.workspace/`) permanecem; fila humana renumerada **10–13**
      e o item 12 agora aponta para o plano de homologação da campanha no relatório final.
- [x] `docs/auditorias/RELATORIO-FINAL-N003-2026-12-02.md` (**novo nesta rodagem**): relatório A–T
      da missão + **matriz de prontidão operacional de 23 áreas** (estado, testada?, bloqueio,
      próximo passo), com o plano de 9 etapas da primeira campanha real (§R) e o parecer de
      integração (§C). Indexado em `docs/README.md` §3 e em `docs/governanca/MAPA-DOCUMENTAL.md`.
- [x] `docs/governanca/MAPA-DOCUMENTAL.md`: as seis auditorias novas indexadas e classificadas, a
      linha da QA atualizada (§9–§12: o falso positivo do tier foi **corrigido**, o teto de 45 min
      também) e a entrada do relatório final criada.
- [x] READMEs e guias afetados: `docs/README.md` (índice), `docs/arquitetura-fabrica.md` §2.8
      (domínio 2 agora declara a medição no arquivo e o erro novo; `AUDIO_NAO_MEDIDO` listado
      entre os que reprovam só com `--strict`), `docs/governanca/CI-E-PRS.md` §4 e §7.6
      (correção datada: 6/6 workflows com `permissions:` e `timeout-minutes` após `3002bca`;
      21 `uses:` ainda sem pin). `tools/produce/README.md`, `tools/render/README.md`,
      `platform/README.md` e `orchestration/temporal/README.md` não têm contrato alterado por
      este diff.
- [x] Schemas, exemplos e fixtures: `cb4f1c5` restringe **testes** ao vocabulário que o
      interpretador executa (`tools/tests/test_tenant_contracts.py`, `test_10`) — nenhum arquivo
      em `schemas/` mudou, então não há contrato pendente de espelho.
- [x] Links relativos conferidos: verificação scriptada nos documentos tocados →
      **0 links relativos quebrados**; `git diff --check` limpo; 0 caracteres CJK/fullwidth
      introduzidos.

## 4. Verificações executadas (evidência literal)

Base da comparação: `577f63ab` (head da #40). Ambiente: Windows 10.0.26200 x64, Python 3.15.2,
Node 26.13.1 (`platform/` **não** compilado nesta estação — ver nota), FFmpeg/FFprobe 9.1
portáteis da raiz principal. Data: 2026-12-02 (02:00–09:00Z). Evidências brutas em
`<RAIZ>/.workspace/logs/n003/` (fora do Git, por regra).

- [x] `python tools/run_tests.py --smoke --json` → 28 módulos, 438 testes, 0 falhas, 1 ignorado,
      98,6 s, `ok: true` (`baseline-smoke.json`).
- [x] `python tools/run_tests.py --fast --json` no head `ebc07da` → 32 módulos, `total: 508`,
      `passed: 507`, `failed: 0`, `errors: 0`, `skipped: 1`, `durationSeconds: 336.014`,
      **`ok: true`** (`CP-07d-fast-final.json`). Baseline antes das correções: 32/490/2 skips
      (`ok: true`).
- [x] `python tools/run_tests.py --fast --json` **reexecutado no head `86157c5`** após a
      correção da asserção → `total: 508`, `passed: 507`, `failed: 0`, `errors: 0`, `skipped: 1`,
      `durationSeconds: 459.182`, **`ok: true`** (`CP-07k-fast-after-test05-fix.json`). A duração
      maior é concorrência de CPU na mesma estação, não regressão.
- [x] `python tools/run_tests.py --render --json` (rodada anterior, head `ebc07da`) → 24 módulos,
      365 testes, **1 falha**, 2 ignorados, 2.552,6 s, **`ok: false`**
      (`CP-07-render-after-fixes.json`). A falha foi **investigada e corrigida nesta PR**
      (`86157c5`): `test_studio_templates.test_05` (`tools/tests/test_studio_templates.py:399`)
      comparava **o depósito inteiro de modelos da estação** com `[]`, então qualquer template
      criado fora do teste — no episódio, os três do meu probe `probe-responsive-01` — pintava o
      gate de vermelho sem regressão de produto. A asserção passou a conferir (i) `get_templates`
      **vazio no projeto do teste** e (ii) o **conjunto de IDs do depósito inalterado**; nenhuma
      asserção foi removida e o teste continua detectando promoção com projeto errado ou ausente.
      Prova medida com um template decoy plantado: a forma antiga reprovaria (`list_templates` →
      `['modelo-decoy-sonda']`) e a nova passou (`Ran 1 test in 7,300 s / OK`); com o depósito
      limpo, o módulo inteiro fechou `Ran 6 tests in 71,648 s / OK`, **zero skip**.
- [x] `python tools/run_tests.py --render --json` **no head `86157c5`**: **concluído e verde**,
      lido do **JSON final** (`CP-07l-render-86157c5.json`), não da existência do processo →
      24 módulos, **365 testes**, `passed: 363`, **`failed: 0`**, `errors: 0`, **`skipped: 2`**,
      `durationSeconds: 2596.383`, **`ok: true`**; stderr `Ran 365 tests in 2595.509s` /
      `OK (skipped=2)`; `archivesGuard` com `filesBefore: 0, restored: [], discarded: []`. A
      rodada anterior (head `ebc07da`) tinha **1 falha**: 24 módulos, 365 testes, **1 falha**,
      2 ignorados, 2.552,6 s, **`ok: false`** (`CP-07-render-after-fixes.json`). A falha foi
      **investigada e corrigida nesta PR** (`86157c5`): `test_studio_templates.test_05`
      (`tools/tests/test_studio_templates.py:399`) comparava **o depósito inteiro de modelos da
      estação** com `[]`, então qualquer template criado fora do teste — no episódio, os três do
      meu probe `probe-responsive-01` — pintava o gate de vermelho sem regressão de produto. A
      asserção passou a conferir (i) `get_templates` **vazio no projeto do teste** e (ii) o
      **conjunto de IDs do depósito inalterado**; nenhuma asserção foi removida e o teste continua
      detectando promoção com projeto errado ou ausente. Prova medida com um template decoy
      plantado: a forma antiga reprovaria (`list_templates` → `['modelo-decoy-sonda']`) e a nova
      passou (`Ran 1 test in 7,300 s / OK`); com o depósito limpo, o módulo inteiro fechou
      `Ran 6 tests in 71,648 s / OK`, **zero skip**.
- [x] **Os 2 skips do tier pesado, atribuídos por nome** (`CP-07n-skip-attribution2.err`,
      reexecução dirigida: `Ran 88 tests in 833.469s` / `OK (skipped=1)`):
      (1) `test_video_studio.StudioNativeProjectTest.test_inventory_rejects_escape_absolute_and_symlink`
      — `symlink indisponivel nesta estacao: [WinError 1314]` (criar symlink pede privilégio:
      **estado da estação**); (2) `test_factory_cli.FactoryCliTest.test_02_render_filtered_by_tenant_and_campaign_writes_report`
      — `ffmpeg/ffprobe indisponiveis nesta estacao; render binario nao executavel`, reproduzido em
      `0,007 s`. O segundo **não é ausência de ferramenta**: o guard em
      `tools/tests/test_factory_cli.py:95-98` usa só `shutil.which`, enquanto
      `test_render_local.py:55` e `test_editorial_compose_render.py:48` aceitam também o FFmpeg
      portátil da raiz (`test_render_local.HAS_FFMPEG` é `True` por esse fallback nesta estação).
      É **assimetria de guard entre testes**; equalizar mudaria a cobertura do tier (passaria a
      executar render binário onde não executa), então ficou como pendência técnica nº 9 com a
      linha exata, não como correção avulsa.
- [x] **Checks reais por SHA, pela API REST** (rota e método em `docs/governanca/CI-E-PRS.md`
      §7.10; evidência `checks-by-sha.json`, `checks-annotations.json`, `checks-6e8c125.json`):
      `577f63ab` → **8/8 `success`**, com o render Windows levando **69m50s** (push) e **70m29s**
      (pull_request) **sem teto declarado**; `ebc07da` → 7 `success` + render Windows
      **`cancelled`** (45m13s); `86157c5` → render Ubuntu **`cancelled`** (45m17s) e Windows
      **`cancelled`** (45m13s), com a annotation literal *"The job has exceeded the maximum
      execution time of 45m0s"*; `6e8c125` → **ambos `in_progress`** desde 11:39:18Z no fechamento.
      Isto é o que tornou o teto um **defeito desta pilha** (introduzido em `3002bca`) e não uma
      regressão alheia. **Nenhum CI verde é declarado nesta PR enquanto os jobs do head publicado
      não concluírem**, e resultado de SHA anterior (`577f63ab`) não aprova head novo.
- [x] Correção do teto com regressão: `.github/workflows/local-render-validation.yml` →
      `timeout-minutes: 90` no job de render, e `tools/tests/test_ci_workflows.py` (**novo**) com 4
      invariantes textuais (todo job declara teto, todo workflow declara `permissions:`, teto do
      render ≥ duração medida, teto inteiro positivo). Prova de que a asserção não é vacua: com o
      teto devolvido a 45 → `FAILED (failures=1)` com `45 not greater than or equal to 90`; com 90
      → `OK`. Consequência na partição contratual: `test_ci_workflows` entrou leve, então
      **fast 32→33 e smoke 28→29**, travado em `tools/tests/test_run_tests.py:481`; reexecução
      `python tools/run_tests.py --smoke --json` → **29 módulos, 443 testes, 442 aprovados, 0
      falhas, 1 skip, 123,403 s, `ok: true`** (`CP-07m-smoke-after-ci-test.json`).
- [x] Reexecução do tier leve **no head final `6e8c125`** depois da correção de teto:
      `python tools/run_tests.py --fast --json` → **33 módulos, 512 testes, 511 aprovados,
      `failed: 0`, `errors: 0`, 1 skip, 346,952 s, `ok: true`** e
      `archivesGuard: filesBefore 0, restored [], discarded []` (`CP-07o-fast-6e8c125.json`, lido
      do JSON final com o processo já encerrado). O salto de contagem em relação a `86157c5`
      (508 → 512) é o módulo novo, não teste adicional de produto. **O 1 skip é o mesmo de antes**
      (32→33 módulos mantiveram `skipped: 1` em `ebc07da`, `86157c5` e `6e8c125`), e **sua
      identidade nominal não foi apurada**: o runner reporta só a quantidade, porque o campo
      `skipReasons` não existe no JSON (`results[*]` tem `failureNames`, mas não contraparte para
      skips). É exatamente a lacuna que a pendência técnica nº 8 propõe fechar.
- [x] `python tools/release_check.py --skip-ts --json` → **`ok: false`**, `totalGates: 9`,
      `passedGates: 4`: higiene_git `ok` · typescript `skipped` · tenant_validator `ok` ·
      editorial_qa `ok` · **workspace_doctor `fail`** — a cadeia aborta no 5º gate e os gates 6–9
      não rodam pelo comando canônico (`CP-07e-release-check-final.json`). **Motivo: estado de
      disco da estação, não regressão desta base** — as mídias órfãs que reprovam o doctor vivem
      em `.workspace/archives/` da **raiz principal** e o `archivesGuard` do próprio tier render
      mede `filesBefore: 0` no worktree. Para não fechar sem evidência, os gates 6–9 foram
      corridos individualmente (abaixo).
- [x] `python tools/workspace_doctor.py --check --json` → `ok: false`, 8 erros / 86 avisos.
      Seções: ffmpeg `ok` · **archives `fail`** (8 × `MIDIA_ORFA` + 84 × `MIDIA_AUSENTE` em
      `.workspace/archives/operacao-resultado-23/…` da **raiz principal**) · worktrees `warn` ·
      tmp `ok` (`CP-07g-workspace-doctor.json`). As 8 mídias estão **preservadas**; a remoção é o
      que a missão proíbe sem autorização explícita.
- [x] `python tools/release_audit.py --strict --json` → `ok: false`; domínios 6 `ok` / 1 `warn`
      (`derivados_multiformato`, 84 × `MIDIA_AUSENTE`) / 1 `fail` (`higiene_git`, 8 ×
      `MIDIA_ORFA`); **`entregas_video` = `ok`, zero problemas** (`CP-07h-release-audit.json`).
      O JSON é **byte-idêntico** (SHA-256 `e14cb4a5598c937d07088a9c8626bbd156ec2162ac0cf534e2c81a9e4b88fab6`)
      ao do baseline pré-correção e ao do pós-`fix`: a medição de áudio é aditiva e neutra sobre o
      repositório real, onde os MP4s não estão em disco.
- [x] `python tools/publish_bundler.py verify --all --json` → `{"ok": true, "autoPublish":
      false, "checkedCount": 0}` (`CP-07i-bundling.json`). Verde **vazio**, declarado pelo próprio
      código (`tools/publish_bundler.py:594`: estação sem bundles é `ok`) e **contratado por
      teste** (`tools/tests/test_publish_bundler.py:334` exige `checkedCount: 0` **com
      `problems: []`**). Por isso o gate não foi alterado. A cobertura real de empacotamento vem
      do tier `--fast`: `test_11` confere bundle válido com hash batendo com o `pack` e `exit 0`;
      `test_12` adultera o ZIP e exige `HASH_DIVERGENTE` com `exit 1`. **Leitura honesta do
      número: `checkedCount: 0` prova que nenhum bundle nesta estação está corrompido — não prova
      que um bundle real foi validado nesta estação.** Falta a execução com bundle em disco, que
      depende da aprovação humana das campanhas.
- [x] `python -m unittest discover -s tests/e2e -v` (comando exato do gate 9) →
      **`Ran 5 tests in 34.304s` / `OK`**, incluindo `release_audit:8/8 strict` com a mídia gerada
      em memória (`CP-07f-e2e.txt`).
- [x] `python tools/tenant_validator.py --all --json` → `ok: true` (`CP-07j-tenants.json`).
- [x] `python tools/verify_egm_install.py` → `EGM verification OK: 8 skills, 10 agents, 5
      standards, manifests and workspace wiring verified.` (`CP-07j-egm.txt`).
- [x] Testes específicos da mudança:
      `tools/tests/test_release_audit.py` isolado → `Ran 27 tests in 96,947 s / OK`, com
      `test_07b_audio_declaration_is_measured_against_the_file` cobrindo os quatro casos da
      medição por monkeypatch (não depende de FFmpeg no CI);
      `tools/tests/test_tenant_contracts.py` (`test_10`) dentro do `--fast` verde;
      matriz de responsividade 7 larguras × 3 abas em `tools/tests/ci_studio_astryx_browser.py`
      executada em Chromium real nas larguras **320/360/390/430/768/1024/1440 px** com capturas e
      diagnóstico `document.scrollWidth` (antes: 4 estouros medidos; depois: zero).
- [x] **Checks reais do head `6e8c125`**: **1 workflow run, evento `push`** —
      `Validar render local de prova` (run `46873317521`), aberto 11:39:14Z. Última leitura
      (09:23Z, `checks-6e8c125-final.json`): **`ubuntu-latest · render real` completed/`success`** e
      **`windows-latest · render real` ainda `in_progress`** — ou seja, o teto de 90 min corrigido
      em `6e8c125` já sustentou o job do Ubuntu, que foi cancelado aos 45 min em `ebc07da` e
      `86157c5`; **ainda assim nenhum CI verde é declarado**, porque o job Windows não concluiu e o
      head publicado (`b685e37`) e o `pull_request` ainda não têm checks lidos.
      **Nenhum check de `pull_request` existe para este SHA**: o gatilho depende da PR,
      que ainda não foi criada.
      **Limitação medida:** a cota REST não autenticada desta estação esgotou na mesma janela
      (`API rate limit exceeded for <ip>`), então **a cobertura de push dos commits só-documentais
      (`1e03673`, `07ff395`, `ccc91cd`, `44e140b`, `b685e37`) não foi medida**. Eles tocam apenas
      `docs/**`, que
      **está** na lista de caminhos de `local-render-validation.yml`, portanto a expectativa é um run
      de render por push — mas expectativa declarada no workflow não é check concluído, e a leitura
      ficou para a próxima janela. Ver `checks-measurement-notes.md`.
      Cobertura por SHA conferida na API (`checks-6e8c125.json`,
      `checks-by-sha.json`) — e a lacuna é de **filtro de caminhos**, não de falha: `
      platform-validation` só casa com `platform/**` e o próprio arquivo, `studio-frontend-ci` com
      uma lista estreita de arquivos do Studio, e **`hyperframes-validation` não tem gatilho `push`
      nenhum** (`on: pull_request` + `workflow_dispatch`). Por isso `ebc07da` — push com vários
      commits, incluindo os que tocaram o Studio — disparou os três, enquanto `86157c5` e `6e8c125`,
      pushes de commit único em `tools/tests/**` e `.github/**`, dispararam apenas o gate de render.
      Consequência registrada: **não há evidência CI de HyperFrames/Astryx/contratos para os dois
      últimos commits**, e o `--fast`/`--smoke` locais cobrem os módulos em estações, não no runner.
      Nenhuma declaração de CI verde é feita aqui; resultado de SHA anterior (`577f63ab` = 8/8 na
      #40) **não aprova** este head.
- [x] Tier leve reexecutado **depois** do fechamento documental:
      `python tools/run_tests.py --smoke --json` sobre a árvore com os 8 documentos → **29 módulos,
      443 casos, 442 aprovados, 0 falhas, 0 erros, 1 skip, 128,596 s, `ok: true`**
      (`CP-07p-smoke-after-docs.json`), cobrindo `test_devlog_sync`, `test_handoff_bundler` e
      `test_run_tests` — os gates que uma mudança exclusivamente documental desta pilha poderia
      quebrar. Os quatro commits só-documentais tocam apenas `docs/**`; a `--fast` de 512 casos foi
      medida na head técnica `6e8c125`.
- [ ] `platform/` compilado / TypeScript: **não executado** nesta estação — o Node local é
      26.13.1, fora do `engines >=22.12.0 <25.0.0`, e o gate `typescript` saiu `skipped`
      (`--skip-ts`). Cobertura de TS vem do CI.

## 5. Riscos e limitações

- O que esta mudança **não** verifica: (1) o tier `--render` foi **verde no head `86157c5`**
  (números em §4) e **não foi reexecutado no head `6e8c125`** — o único conteúdo novo ali é o teto
  de CI em `.github/**` e `tools/run_tests.py`, coberto pelo tier leve reexecutado no head final;
  no fechamento os dois jobs de `6e8c125` ainda estão `in_progress`, então **nenhum CI verde é
  declarado para o head publicado**; (1b) os gates de **HyperFrames, Astryx e contratos de
  `platform/` não têm run de push para `86157c5` nem `6e8c125`** (filtros de caminhos estreitos;
  `hyperframes-validation` só roda em `pull_request`/`workflow_dispatch`), e os equivalentes de
  `pull_request` **dependem do Submit desta PR** para existir; (2) o gate de áudio novo **não foi
  exercitado com um MP4 presente** na árvore versionada — a prova é o teste determinístico
  `test_07b` (§4) com medição forçada por monkeypatch e o probe manual registrado em CP-07 §3–§4;
  (3) derivados e mídias de archive continuam sem medição de faixa (só presença/hash); (4) `
  tools/run_tests.py` segue sem definir `REQUIRE_RENDER`, então `--render` numa estação sem FFmpeg
  pode aprovar por omissão; (5) o gate de empacotamento aprova com `checkedCount: 0` — comportamento
  **mantido por contrato de teste**, e **não** deve ser lido como validação de um pacote real; (6)
  `failureCode: null` no caminho de exceção de `tools/produce_video.py:689-698` permanece; (7) a
  loja do Video Studio continua **por estação** — o que foi isolado é a asserção do teste, não o
  armazenamento; (8) o JSON do runner não nomeia skips, então o 1 skip do tier leve e os 2 do
  pesado ficaram sem atribuição nominal no próprio artefato (§4); (9) `python tools/release_check.py
  --skip-ts --json` **continua bloqueando no gate 1 (`workspace_doctor`) por estado de
  armazenamento da estação** — o mesmo bloqueio medido antes desta pilha, documentado como
  **condição da máquina e não regressão da N-003**; os gates alcançáveis foram executados
  individualmente (§4), e o `--skip-ts` reflete o Node 26.13.1 local fora do `engines` da
  `platform/`; (10) **a worktree teve co-tenância no fechamento** (edições alheias sem commit em
  `tools/**`, preservadas): os totais dos tiers leves são os da árvore versionada, mas a reexecução
  em árvore limpa é verificação devida, registrada como pendência técnica 9b. O head publicado é
  documental (`b685e37`), e o job de CI correspondente — `docs/**` casa com o filtro do gate de
  render, mas a leitura ficou bloqueada pela cota REST — também está pendente; nada disso é
  declarado verde.
- Pendências deixadas para o titular: **merge da #40** (parecer com método e rollback em
  `docs/auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md`; nada foi feito no estado da
  PR); **remoção das 8 mídias órfãs** em `archives` (só com autorização explícita);
  **aprovação editorial das campanhas** e claims de desconto/parcelamento/resultado
  (NS-001 §10, 5 decisões); `pin` de 21 `uses:` por SHA; required checks na `main`;
  Node 26 × `engines` da `platform/`.
- Uma imprecisão minha, registrada: a mensagem do commit `3002bca` diz "`write`" para o
  `permissions:` do `video-preview.yml`, enquanto a evidência HF-005.9 registra padrão `read`.
  O **conteúdo** do arquivo é o que foi conferido (6/6 com `permissions:`); nenhum documento
  versionado repete a afirmação incorreta, e nada foi reescrito no histórico por regra.

## 6. Handoff

- Base (branch + SHA completo): `codex/nightly-consolidation-20261130` @
  `577f63ab7cf7249ae35c531dec872d4c03aed101` (head da PR #40).
- Head desta PR: `codex/n003-operational-readiness` @ `b685e3719c92a869af0ec47d3ec516ec8e58a4ea`
  (15 commits empilhados: `e1944a9`, `59c3319`, `3002bca`, `df7283e`, `cb4f1c5`, `768cb2b`,
  `0c15373`, `ebc07da`, `86157c5`, `6e8c125`, `1e03673`, `07ff395`, `ccc91cd`, `44e140b`,
  `b685e37`). **Head técnica = `6e8c125`**; os cinco commits depois dela são exclusivamente
  `docs/**` (o relatório A–T,
  a auditoria de QA, a sincronia dos documentos de contexto/governança e o estado dos checks).
  `git rev-parse HEAD` e
  `origin/codex/n003-operational-readiness` batem no mesmo SHA nesta janela; nenhum push na `main`.
  Se este corpo for lido depois de novos pushes, o head efetivo é o da branch no momento do Submit.
- Co-tenância da worktree, registrada porque afeta a leitura das evidências: entre 09:11 e 09:14
  (UTC−3) **outra sessão** alterou sem commitar 11 arquivos de `tools/` nesta worktree
  (`editorial_qa.py`, `factory_cli.py`, `preset_runner.py`, `publish_pack.py`, `release_audit.py`,
  `tenant_validator.py` e cinco `tools/tests/*`), de semântica de faixa de áudio e **fora do escopo
  da N-003**. Nada disso foi staged, commitado, revertido ou sobrescrito por esta sessão — os
  commits documentais usaram pathspec explícito (`git commit -- docs/...`) e `git show --stat`
  confirma apenas arquivos de `docs/` (8 em `1e03673`, 1 em `07ff395`, 5 em `ccc91cd`, 1 em
  `44e140b` e 1 em `b685e37`). As contagens dos tiers leves são as da árvore versionada
  (512 no `--fast`, medido 09:00–09:06, e 443 no `--smoke`, sem os casos que a outra sessão
  escrevia), mas a janela do `--smoke` foi sobreposta à escrita alheia: a reexecução em árvore limpa
  ficou como verificação devida (pendência técnica 9b), não como dúvida sobre o head.
- Worktree/isolamento: `git worktree add --detach` → `<RAIZ>/.workspace/worktrees/n003`; o
  checkout principal **não** teve branch trocada; nenhuma worktree ou branch de outra sessão foi
  movida ou removida.
- Arquivos alterados: **31 arquivos, +2.889 / −65** contra `577f63ab` no head publicado —
  4 `.github/workflows/*.yml`; 6 de produto (`release_audit.py`, `run_tests.py`, `video_studio.py`,
  `studio/frontend/src/components/WorksAndProjectsTab.jsx`,
  `studio/frontend/src/styles/studio-astryx.css`, `studio/style.css`); 6 de teste
  (`test_ci_workflows.py` novo, `test_run_tests.py`, `test_studio_templates.py`,
  `test_release_audit.py`, `test_tenant_contracts.py`, `ci_studio_astryx_browser.py`); e 15
  documentos — as 7 auditorias novas (CI-e-governança, contratos/schemas,
  pipeline/HyperFrames/onboarding, QA audiovisual, responsividade/acessibilidade, parecer da #40 e
  o relatório final A–T), `NS-001-PRONTIDAO-COMERCIAL.md`, os quatro de contexto/governança e os
  dois índices. Até a head técnica `6e8c125` eram 30 arquivos, +1.895 / −64; os commits seguintes
  só acrescentaram `docs/**`.
- Próxima ação segura após o merge: (1) acompanhar os dois jobs de `6e8c125` pela API e registrar
  o resultado em `ESTADO-ATUAL.md` — **sem declarar verde antes da conclusão**; (2) decidir o
  `REQUIRE_RENDER` do runner (item 1) e o `failureCode` estável (item 2), cada um com reexecução do
  tier pesado; (3) dar o `skipReasons` ao JSON do runner (item 8) e equalizar o guard de FFmpeg do
  `test_factory_cli` (item 9) — os dois mudam o que o tier pesado executa/reporta, então pedem
  reexecução juntos; (4) endurecer o isolamento da loja do Studio (formas (a)/(b) do item 6) se o
  time quiser independência de estado da estação; (5) nada de publicação/agendamento — segue
  proibido sem autorização específica.
- Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
  `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

# CI, gates locais e padrão de Pull Requests

Fonte canônica do mapa de verificação contínua e do fluxo de PRs deste repositório.
Base verificada: `main` @ `05ca7fa` e branch documental `7e3d710` (22/11/2026), por leitura
dos workflows e do código; **nada foi executado para produzir este mapa**. Política de
manutenção: [DOCUMENTACAO.md](DOCUMENTACAO.md). Índice: [../README.md](../README.md).

**Atualização HF-005.9 (30/11/2026):** o gate HyperFrames agora tem `pull_request` sem
paths + `workflow_dispatch`, `contents: read`, concorrência por workflow/ref com
`cancel-in-progress: true` e timeout de 45 min, com matriz Ubuntu/Windows. A descrição
HF-005.5 de “somente dispatch/sem timeout” é histórica. Runs dos SHAs finais e pendências
estão em [../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md).

**Atualização N-001 (01/12/2026, base `origin/main` @ `f07c1c9a`):** as PRs #36–#38 foram
mescladas e a integração está confirmada. As seções 1–5 descrevem a base `05ca7fa`/`7e3d710`
e permanecem como registro histórico; contagens reconfirmadas na nova base estão corrigidas
onde eram alegações de estado presente (§2), e o estado de proteção, checks e supply chain
após o merge está em §7 deste arquivo.

## 1. Workflows reais em `.github/workflows/`

| Workflow | Gatilhos (paths) | Jobs e comandos principais | Observações verificadas |
| --- | --- | --- | --- |
| `hyperframes-validation.yml` | `pull_request` sem filtro de paths + `workflow_dispatch` | 1 job (`${{ matrix.os }} · HyperFrames 0.10.70`), matriz Ubuntu+Windows, Node 22, Python 3.12, HyperFrames `0.10.70` (`puppeteer-core 25.19.0`), FFmpeg; `npm ci` no renderer e na platform; smoke, adaptador, determinismo, stills, fila do Studio e invariante de mídia; `permissions: contents: read` | Timeout 45 min; concorrência por workflow/ref com `cancel-in-progress: true`; sem timeout por passo. Actions usam tags mutáveis. Atualizado para `0.10.70` em 24/12/2026 |
| `platform-validation.yml` | push/PR em `platform/**` e no próprio arquivo; `workflow_dispatch` | 1 job, matriz Ubuntu+Windows × Node 22/24, `fail-fast:false`, `timeout-minutes: 30`, `permissions: contents: read`; `npm ci` → `clean` → `typecheck` → `npm test` via `platform/scripts/gate-step.sh` (preserva exit code), com auto-prova de falha (exit 7) e artifact em falha | Gate do núcleo TS; não toca fábrica Python |
| `local-render-validation.yml` | push/PR em `tools/**`, `platform/**`, `schemas/**`, `tenants/**`, deliveries, pacotes, calendário, matriz UTM, portal, `docs/**`, `tests/e2e/**` e no próprio arquivo; dispatch | Ubuntu+Windows, Node 22 + Python 3.12 + FFmpeg (ação oficial), `timeout-minutes: 120` (era 45 até `3002bca`, que **cancelou** o job no head `ebc07da`; `6e8c125`
declarou 90 e a reconciliação I-012 elevou a 120 porque o pior caso medido passou a 75,3 min — ver §7.10); `npm ci && build && test`; **`python tools/release_check.py --skip-ts --json`**; `tenant_validator --all`; `factory_cli list/pipeline --skip-render`; `utm_simulator`; lista explícita de módulos unittest; `release_audit --strict`; `discover -s tests/e2e`; laço `REQUIRE_RENDER=1` sobre **todos** `tools/tests/test*.py` em lotes (split antes de `test_studio_work_backup.py`); ~15 provas reais de render/HTTP (`ci_*_proof.py`, Studio, carrossel, Motion, cortes, multiformato, ZIP); invariante final: nenhum `.mp4`/`.wav` fora de `.workspace/` | É o gate mais pesado (44,9–75,3 min no Windows, §7.10); o laço com `REQUIRE_RENDER=1` ignora as faixas do runner e roda a união das bandas |
| `studio-frontend-ci.yml` | push/PR em `tools/studio/frontend/**`, `tools/studio/index.html`, `tools/studio/style.css`, `app.js`, `video_studio.py`, testes de frontend e no próprio arquivo; dispatch | Ubuntu+Windows, `timeout-minutes: 20`; build da `platform`; `npm ci && npm run build` do frontend + presença de `dist/.vite/manifest.json`; `PYTHONPATH=tools python -m unittest tools/tests/test_studio_astryx_frontend.py`; Playwright + `tools/tests/ci_studio_astryx_browser.py` | Prova de navegador do painel; a Etapa 10 cobre 7 larguras × 3 abas. `tools/studio/style.css` adicionado em 25/12/2026 (PR #87, `85bc2417`) |
| `temporal-pilot-ci.yml` | push/PR em `orchestration/temporal/**`, `docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md` e no próprio arquivo; dispatch | 1 job (`${{ matrix.os }} · Temporal Pilot Node ${{ matrix.node-version }}`), Ubuntu+Windows × Node 22, `timeout-minutes: 15`; build da `platform`; `npm ci/clean/build/typecheck/test` do pacote Temporal | Piloto local; não implica produção. Job renomeado na PR #86 (`a2c3ff96`, 25/12/2026) para eliminar colisão com `platform-validation.yml` |
| `video-preview.yml` | push em `02-reels-shorts/*.mp4` e `02-reels-shorts/*/*.mp4`; `release: [created]` | Ubuntu, `timeout-minutes: 15`; `permissions: contents: read` + `actions: write` (mínimo para checkout e artifact); miniaturas FFmpeg em `previews/` + artifact | **Efetivamente morto em push**: o gate de higiene proíbe `.mp4` rastreado, então o filtro de path nunca casa; só dispara em release. Era o único workflow sem `permissions:`; recebeu o bloco e o teto de tempo em 02/12/2026 (N-003), sem mudar gatilhos nem passos |

## 2. Gates locais (antes de abrir PR)

| Comando | O que verifica | Custo/observação |
| --- | --- | --- |
| `python tools/release_check.py [--skip-ts] [--smoke-tests \| --full-tests] --json` | 9 gates em ordem: higiene Git + `autoPublish`, TypeScript, contratos (5 tenants), editorial `--strict` (14 campanhas/7 lentes), `workspace_doctor --check`, `release_audit --strict` (8 domínios), empacotamento, suíte particionada (`--fast` padrão) e E2E | Falha no primeiro gate com erro (não continua). `--skip-ts` quando `platform/` já compilado |
| `python tools/run_tests.py --smoke \| --fast \| --render \| --all --json` | Faixas mutuamente exclusivas. Na `main` `f07c1c9a`: smoke 27 / fast 31 / render 24 (união 55), reconfirmado por `partition_modules()`. Com `test_studio_readiness` (mesclado): **28 / 32 / 24 (união 56)**. Com `test_studio_queue_finalization` da I-005, mesclado pela PR #48 (`823d751`): render 24 → 25. Com `test_ci_workflows` desta branch (N-003): **smoke 29 / fast 33 / render 25 (união 58)** — medição desta árvore reconciliada em 03/12/2026 por `partition_modules('.')`. A contagem é contrato: `test_run_tests.py:481-490` (`test_31_fast_preserva_33_modulos_e_smoke_29`) fixa fast 33 e smoke 29. Sempre sob `ArchivesGuard` | `--fast` é o gate oficial; `--render` exige FFmpeg portátil e **não** deve rodar junto de outros gates |
| `python tools/verify_egm_install.py` | Integridade offline do bundle EGM em `.agents/plugins/egm/` e o wiring em `AGENTS.md`/`CLAUDE.md`/`docs/designs/` | Inclui a diretiva `EGM artifact directory: .workspace/tmp/egm` |
| `python tools/tenant_validator.py --all --json` | Contratos dos 5 tenants (brand-kit, guardrails, fixture) | Fonte da lista de tenants |
| `python tools/workspace_doctor.py --check` | Saúde do checkout: FFmpeg, integridade SHA-256/FFprobe de `.workspace/archives`, worktrees, higiene de tmp | `--repair` é dry-run por padrão |
| `python tools/release_audit.py --strict --json` | 8 domínios de prontidão | Domínio 8 sem bundles = `ok` (informativo) |

## 3. Padrão de Pull Requests

1. **Toda mudança abre PR a partir de branch técnica isolada** (worktree em
   `<RAIZ>/.workspace/worktrees/<tarefa>`), com base sincronizada por
   `git fetch origin --prune` + fast-forward quando autorizado.
2. **O PR usa [.github/PULL_REQUEST_TEMPLATE.md](../../.github/PULL_REQUEST_TEMPLATE.md)**:
   frente afetada, conformidade com regras permanentes (`<RAIZ>`, `-an`, `autoPublish:false`,
   isolamento de tenant, sem caminhos de máquina, sem credenciais), sincronização documental,
   evidências literais de verificação e handoff.
3. **Documentação acompanha código no mesmo PR**: qualquer alteração de contrato, CLI,
   schema, workflow, contagem ou comando atualiza a fonte canônica correspondente
   ([docs/README.md](../README.md) e [MAPA-DOCUMENTAL.md](MAPA-DOCUMENTAL.md) §19/Apêndice A)
   e o `docs/contexto/ESTADO-ATUAL.md` quando o estado técnico muda.
4. **CI verde no SHA do PR não substitui revisão humana** de regras editoriais e de
   autorização; e revisão humana não substitui os gates.
5. **Merge somente com autorização do titular** para frentes que a exigem (produção de
   mídia, integrações, Temporal de produção, deploy). Integração por merge commit que
   preserva os commits originais é o precedente do repositório.
6. **Resultados de teste citados em PR carregam SHA, ambiente, comando e data**; contagem de
   funções `def test` não é `testsRun`, e skip em faixa de render significa cobertura
   ausente, não aprovação.

## 4. Lacunas conhecidas do mapa

### Resolvidas em 24/11/2026 (branch `fix/release-check-portabilidade`, commits `7615c63` e `6b81d33`)

- **Step 10 do CI (lista unittest multi-tenant) reprovava após o fix do gate 8**
  (runs `45257399186`/`45257382687` e `45257991157`/`45257977431`, Ubuntu + Windows):
  `tools/tests/test_derivative_formats.py::test_09_workspace_resolution_and_probe`
  exigia que `<ws>/archives` fosse diretório — estado local não versionado, ausente
  em checkout limpo. **Correção (`7615c63`):** asserção de resolução determinística
  (`resolve_workspace_root` → `<RAIZ>/.workspace`), sem depender de acervo local;
  cobertura de resolução/probe preservada.
- **Suite com render obrigatório reprovava no E2E do Video Studio** (runs
  `45273869915`/`45273855748`, SHA `7615c63`, Ubuntu + Windows):
  `test_campaign_studio_e2e.test_02` bloqueava com
  `PREVIEW_EXECUTION_ERROR: nenhum tenant disponivel para o preflight`.
  **Causa comprovada:** a fixture `_prepare_isolated_workspace` copiava só `tools/`
  e `platform/`; o Studio (raiz=ws1) lê `<root>/tenants/` em `tenant_ids()` → vazio
  → `_resolve_tenant_id` → `None` (`tools/video_studio.py:850`). Reproduzido
  localmente com o erro exato. **Correção (`6b81d33`, +12 linhas, só fixture):**
  copiar também `tenants/`, `schemas/`, `02-reels-shorts/`, `01-insta-stories/`,
  `04-legendas/` — contrato de `test_studio_work_backup._copy_repo_subdirs`.
  Produção intacta; tenant ausente/inválido continua bloqueando.
- **Desfecho:** CI verde nos dois sistemas sobre `6b81d33` — runs
  [45387139303](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/45387139303)
  e
  [45387127507](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/45387127507)
  (Ubuntu e Windows `success`, 41 steps cada, render obrigatório + provas E2E).
  Release local completo **com TypeScript** (`release_check.py --json`, sem
  `--skip-ts`): 9/9 gates `ok`, exit 0. PR #29 permanece em rascunho.

### Resolvidas em 23/11/2026 (branch `fix/release-check-portabilidade`, commit `de91076`)

- **Gate 8 (`unit_tests`) reprovava no CI (Ubuntu + Windows, run `45242091211`, SHA `1149a03`):**
  `tools/tests/test_workspace_doctor.py::test_09_ffmpeg_ausente` removia do PATH as entradas
  cujo nome continha "ffmpeg". Na estação isso isolava o binário portátil
  (`.workspace/tools/ffmpeg/`), mas no runner o FFmpeg é instalado por ação oficial
  (`FedericoCarboni/setup-ffmpeg`) num diretório de cache cujo basename é `bin` — o filtro
  não removia nada, o `workspace_doctor` enxergava o ffmpeg real do PATH e o teste falhava
  (`AssertionError: True is not false`). **Correção:** o teste passa a remover do PATH
  **somente a entrada que expõe o ffmpeg real** (`shutil.which`), preservando as demais
  entradas (git etc.); funciona no runner e na estação. Medido: `release_check.py
  --skip-ts --json` 9/9 gates, exit 0, `unit_tests` 456/456, 0 skips (Windows, PATH estilo
  runner). CI sobre `de91076` (runs `45257399186` e `45257382687`) — resultado pendente de
  consulta ao vivo.
- **Testes condicionados a acervo local convertidos em fixtures sintéticas:** `test_25`/`26`
  de `test_release_audit` e `test_17` de `test_run_tests` agora criam archives sintéticos em
  sandbox; `test_executive_summary.test_23` usa sandbox próprio em vez de apagar
  `.workspace/reports/<tenant>/` compartilhado. `test_25` do `workspace_doctor` usa a
  descoberta efetiva (PATH/portátil) e falha com `REQUIRE_RENDER=1` quando não há ffprobe.

### Resolvidas em 22/11/2026 (branch `fix/release-gates-p1-2026-11-22`, commit de código `7572c77`)

- **Gate 7 (`bundling`) do `release_check`:** `tools/release_check.py:229-234` invocava
  `publish_bundler.py verify` sem o `--bundle` obrigatório (erro de uso, exit 2), reprovando
  em qualquer estação e interrompendo os gates 8 e 9. Corrigido com
  `publish_bundler.verify_all_bundles()` + CLI `verify --all` (padrão) / `--bundle`
  (retrocompatível); o gate expõe `checkedCount`. Medido: gate `bundling` ok e
  `release_check --json` **exit 0, 9/9 gates** na worktree `fix-p1` (estação Windows).
- **E2E com 7 domínios:** `tests/e2e/test_factory_e2e.py:185,367` esperava
  `{"ok": 7, ...}` contra os 8 emitidos desde `cd2f8ed`. Atualizado para 8 com
  `strict=True`; medido `unittest discover -s tests/e2e` 5/5 com
  `release_audit:8/8 strict`. O sandbox passou a viver no `.workspace/tmp` do checkout
  principal (`tests/e2e/_support.py`), porque worktrees estouram MAX_PATH do Windows.
- **Acoplamentos de estação que derrubavam o gate 8 fora do CI** (corrigidos como
  isolamento de teste, sem mudar produto): workspace do aceite de backup sem
  `tenants/`/acervo (preflight editorial reprovava); snapshot do `test_video_studio`
  sensível a `-wal`/`-shm` do SQLite; `test_executive_summary` assumia relatórios na
  raiz própria em vez do `.workspace` compartilhado (invariante 5); `test_review_dashboard`
  proibia `..` sem distinguir referência interna ao workspace compartilhado de vazamento
  real; `test_tenant_scaffolder` usava `%TEMP%` e `os.chdir("/")`, contaminando módulos
  seguintes no mesmo processo; `build_video` não resolvia o FFmpeg portátil fora do PATH.

### Ainda abertas (registradas, não corrigidas aqui)

- Os testes de `marcas/marcasalao/comfyui/{guard_tests,tests}/` não são cobertos por nenhum
  workflow nem por nenhuma faixa do runner.
- ~~`video-preview.yml` não dispara em push (seção 1) e não declara `permissions:`.~~
  **Parcialmente resolvido em 02/12/2026 (N-003, commit `3002bca`):** recebeu
  `permissions:` explícito (`contents: read` + `actions: write`) e `timeout-minutes: 15`. O gatilho
  continua só em `release` e em `.mp4` rastreado — que o gate de higiene proíbe —, então o "não
  dispara em push" é **intencional**, não lacuna; ver seção 1.
- **Nota AUD-01/AUD-01.1 (22/12/2026):** existe o validador documental local somente leitura
  `tools/validate_docs.py` ([DOCUMENTACAO.md](DOCUMENTACAO.md) §6), desacoplado na AUD-01.1
  de PR/SHA/data/missão/contagem fixos e acompanhado pelos testes sintéticos em
  `tools/tests/test_validate_docs.py`; executado manualmente, **não** há workflow de CI que
  o execute (integração futura depende de decisão do titular).
- `.workspace/devlogs/*.md` são **versionados de propósito** (consolidação via
  `tools/devlog_sync.py`), exceção documentada à regra de que `.workspace/` não sincroniza;
  o restante de `.workspace/` é ignorado por `.git/info/exclude`, local por estação.

## 5. HF-005.5 — auditoria do gate HyperFrames (29/11/2026)

O workflow `hyperframes-validation.yml` está na branch
`codex/hyperframes-hardening-hf005`, **não** em `origin/main`. A única forma de executá-lo
hoje seria `workflow_dispatch`, mas o GitHub só oferece dispatch para workflow presente na
branch padrão. Não há `gh`, token ou PR autorizada nesta estação; **nenhum run Windows ou
Ubuntu foi produzido**.

A inspeção estrutural confirma Node 22, Python 3.12, HyperFrames 0.9.103, FFmpeg, os
smokes, o adaptador, o determinismo, os stills, a fila do Studio e `permissions: contents:
read`. Não há parser YAML/Actions local; portanto a sintaxe não foi validada por
ferramenta. O workflow **não** roda a matriz dedicada
`renderers/hyperframes/tests/network-guard.test.mjs` como passo próprio, não declara
`timeout-minutes` e o comentário do invariante de mídia fala `.mp4/.png` enquanto o código
verifica `.mp4/.wav`.

Menor alteração proposta, **não aplicada**:

```yaml
on:
  pull_request:
  workflow_dispatch:
```

Sem filtro de `paths` na primeira versão, para não criar falso verde em arquivos
consumidos pelo gate. Recomenda-se `timeout-minutes: 45`, um passo dedicado da guarda e a
correção do comentário. A ativação depende de autorização específica; a estratégia de PR e
o rollback estão em
[../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md](../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md).
O relatório completo é
[../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md](../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md).

**Limite:** a matriz Windows foi validada localmente (guarda 5/5, Chrome 158.0.8127.89 com
sandbox, wrapper 0.9.103), mas isso não substitui Ubuntu/Actions nem o Node 22/Python 3.12
do runner. A integração **não está concluída**.

- Escopo misto de `capacityStatus` em `tools/executive_summary.py` (bloco `current` por
  tenant × `simulated` global) permanece como P2 no backlog da consolidação documental.

## 6. HF-005.9 — estado observado e lacunas remanescentes (30/11/2026)

- Nenhum dos seis workflows usa `pull_request_target`.
- `platform-validation.yml`, `studio-frontend-ci.yml` e `local-render-validation.yml`
  não declaram timeout/concorrência; `temporal-pilot-ci.yml` tem timeout de 15 min, mas
  não concorrência; `video-preview.yml` não declara permissões, timeout ou concorrência.
- Nenhum workflow declara timeout por passo. A permissão efetiva de `video-preview.yml`
  depende do padrão do repositório, observado na HF-005.9 como `read`
  (`github-actions-workflow-permissions.json`); a `main` não tem branch protection nem
  rulesets (`github-main-branch-protection.json`, `github-rulesets.json`).
- Actions são referenciadas por tags mutáveis; Playwright/Chromium e o download do Chrome
  headless não têm pin/checksum explícito. Não há lock Python versionado para Studio/
  adaptador nem `THIRD_PARTY_NOTICES` consolidado.
- O workflow HyperFrames já executa em PR; a alegação de bloqueio estrutural da HF-005.5
  está superada. A prontidão depende do resultado dos SHAs finais, não da existência do
  gatilho. A regressão local e o CI são evidências distintas.

> **Errata (01/12/2026, N-001).** Dois itens desta seção refletiam o estado real da branch em
> 30/11/2026 e deixaram de descrever a `main`: (a) “a `main` não tem branch protection nem
> rulesets” — após a mesclagem das PRs #36–#38 a `main` **tem** proteção ativa (opção C do
> titular: bloqueio de force-push e de exclusão, `enforce_admins: true`, **sem** required
> checks), reconsultada pela API em 01/12/2026; (b) os rungs finais pendentes — os três SHAs
> finais fecharam verdes e o push de `f07c1c9a` teve 4/4 checks bem-sucedidos. As contagens de
> faixas de teste desta base (25/29/22/51) também foram reconfirmadas como 27/31/24, com união
> de 55 módulos (§2). Nada foi apagado acima; as correções vivem em §7 deste arquivo.

## 7. N-001 — governança após a integração da pilha (01/12/2026)

Base verificada: `origin/main` @ `f07c1c9a`. Fatos de Git/GitHub consultados por `git fetch` e
pela API REST em 01/12/2026; fatos de workflow por leitura de `.github/` nesta base. Nada aqui
alterou configuração remota.

### 7.1 Integração confirmada

| PR | Branch | Merge commit | Integrado em (UTC) |
| --- | --- | --- | --- |
| #36 | `codex/hyperframes-core-migration` | `3235d838` | 2026-11-30 23:18:36 |
| #37 | `codex/hyperframes-creative-hf004` | `a9b49a43` | 2026-12-01 00:30:40 |
| #38 | `codex/hyperframes-hardening-hf005` | `f07c1c9a` | 2026-12-01 01:41:47 |

Os seis workflows da seção 1 estão versionados na `main`, incluindo
`hyperframes-validation.yml`: a §5 (29/11/2026) o descrevia como ausente de `origin/main`, sem
`timeout-minutes` e com a integração "não concluída"; os quatro pontos foram superados pelo merge
da PR #38 e pela configuração final do workflow (45 min de timeout, `pull_request` sem filtro de
caminhos).

### 7.2 CI do push na `main`

- `3235d838`: 3 runs de push verdes — render real, Astryx e contratos da platform.
- `a9b49a43`: 2 runs verdes — render real e Astryx.
- `f07c1c9a`: **4/4 checks `success`**. Run `46555396266` (Astryx, Ubuntu 01:45:01Z e Windows
  01:45:57Z) e run `46555396315` (render real, Ubuntu 02:41:26Z e Windows 02:45:16Z; ~63 min).
  Nenhum check falhou; nenhuma correção foi necessária na `main`.
- Persistem os casos de **não-disparo por filtro de caminhos**: `Validar contratos da platform`
  só roda em `platform/**` e `Validar piloto Temporal` só em `orchestration/temporal/**`.
  Ausência de um check não é falha nem gate ignorado.

### 7.3 Proteção da `main` — opção C em vigor

Consultada em `branches/main/protection` e `rulesets` (01/12/2026):

| Controle | Estado |
| --- | --- |
| Force-push | **bloqueado** (`allow_force_pushes.enabled: false`) |
| Exclusão da branch | **bloqueado** (`allow_deletions.enabled: false`) |
| `enforce_admins` | **ativo** — necessário porque todas as estações operam com PAT do titular, que é admin |
| Required status checks | **ausente** (`required_status_checks: null`) |
| Revisão de PR obrigatória | **ausente** (`required_pull_request_reviews: null`) |
| Histórico linear, bloqueio de criação, lock | desativados |
| Rulesets | **nenhum** (`GET /rulesets` → lista vazia) |

**Proteção ≠ gate obrigatório.** Hoje qualquer PR pode ser mesclada sem check verde e sem
revisão; a proteção impede apenas reescrita e destruição da `main`. A opção A (required checks)
foi aprovada apenas como direção futura e segue sem implementação.

### 7.4 Conjunto esperado de checks por evento

Derivado dos gatilhos e filtros reais, para não confundir "não disparou" com "falhou":

| Evento | Checks que podem aparecer |
| --- | --- |
| `pull_request` (qualquer diff) | `ubuntu-latest · HyperFrames 0.9.103` e `windows-latest · HyperFrames 0.9.103` — **sempre**, é o único gatilho sem filtro de caminhos |
| PR tocando `docs/**` ou `tests/e2e/**` | os 2 acima **+** `ubuntu-latest · render real` e `windows-latest · render real` |
| PR tocando `platform/**` | **+** 4 contexts `… · Node 22/24` (matriz OS × Node) |
| PR tocando `tools/studio/frontend/**` ou `tools/video_studio.py` | **+** 2 `… · Astryx Studio Frontend` |
| PR tocando `orchestration/temporal/**` | **+** 2 `… · Node 22` (Temporal) |
| `push` na `main` | apenas os workflows cujo filtro casa com o diff; **push só em `README.md` ou `marcas/**` não dispara nada** |
| `release: created` | `generate-previews` |

Consequência prática para esta operação: um PR documental dispara **quatro** checks (2
HyperFrames + 2 render real) e o render real custa ~60 min por estação.

### 7.5 Riscos para configurar required checks no futuro

1. Todo context relevante é gerado por matriz e contém espaço + `·` (U+00B7):
   `local-render-validation.yml:48`, `hyperframes-validation.yml:22`,
   `studio-frontend-ci.yml:29`, `platform-validation.yml:24`, `temporal-pilot-ci.yml:27`.
2. O nome embute o eixo de Node (`platform-validation.yml:24,32`): retirar Node 24 **apaga**
   dois contexts silenciosamente.
3. O nome embute a versão do motor (`hyperframes-validation.yml:22` hardcodesa
   `HyperFrames 0.9.103`, duplicando o pin de `renderers/hyperframes/package.json:10`): bump de
   runtime renomeia o check.
4. Required check em workflow com filtro de caminhos trava PR que não toca aquele caminho — é o
   motivo pelo qual a opção A ainda não é viável.
5. `video-preview.yml` não declara `job name:`; seu context é o id do job (`generate-previews`).

Direção técnica para a opção A, **proposta e não implementada**: um job agregador sempre
executado num workflow sem filtro, ou um contexto de nome fixo que apenas leia os resultados dos
gates, mantendo os nomes atuais estáveis antes de exigir qualquer um deles.

### 7.6 Supply chain e permissões

> **Atualização de 02/12/2026 (N-003, commits `3002bca` e `6e8c125`):** os dois bullets abaixo sobre
> `permissions` e `timeout-minutes` descrevem a base de 01/12 e **não são mais o estado vigente**.
> Hoje os **seis** workflows têm `permissions:` explícito no topo e **todos os seis** têm
> `timeout-minutes` no job que executa (45/**90**/30/20/15/15 — conferido por varredura em
> `.github/workflows/`; o teto do render subiu de 45 para 90 porque 45 **cancelava** o próprio
> job, §7.10). As 21 referências `uses:` continuam **0 pinadas por SHA**. Detalhe e
> motivação na seção 1 e em
> [AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md](../auditorias/AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md).

- **21 referências `uses:`** nos workflows: **0 pinadas por SHA**, 21 por tag maior mutável
  (`actions/checkout@v4` ×6, `setup-node@v4` ×5, `setup-python@v5` ×3, `upload-artifact@v4` ×3,
  `FedericoCarboni/setup-ffmpeg@v2` ×4). Nenhuma referência a branch.
- **Nenhum** `pull_request_target`, `workflow_run`, `workflow_call`,
  `repository_dispatch`, `issue_comment`, `actions/github-script` ou chamada autenticada a
  `gh`/curl. Nenhum `secrets.` aparece em workflow.
- `permissions: contents: read` explícito em cinco workflows; **ausente** em
  `video-preview.yml`, que depende do padrão do repositório.
- **Sem `timeout-minutes`** em `local-render-validation.yml`, `platform-validation.yml` e
  `studio-frontend-ci.yml` (o default do GitHub é 360 min). `temporal-pilot-ci.yml` usa 15 e
  `hyperframes-validation.yml` 45.
- Playwright é instalado sem pin (`studio-frontend-ci.yml:79-81`) e `bootstrap_ffmpeg.py:36`
  baixa binário de `gyan.dev` sem checksum (CI usa BtbN). Inventário consolidado de licenças de
  terceiros é a pendência **A-07** da fila N-001 em
  [../contexto/PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md); ainda não há
  `THIRD_PARTY_NOTICES` no repositório.
- Não existe gate de verificação documental (links, contagens, caminhos de máquina) — permanece
  apenas a proposta de [DOCUMENTACAO.md](DOCUMENTACAO.md) §6, confirmada por inspeção dos
  workflows nesta base.

### 7.7 Área de trabalho e `MAX_PATH` no Windows

Reproduzido nesta operação: `git worktree add` em
`<RAIZ>/.workspace/worktrees/nightly-consolidation-20261130` falhou com
`Filename too long` e `Could not reset index file to revision 'HEAD'`. Causa: o caminho
versionado mais longo tem 170 caracteres
(`platform/examples/execution-packages/execution-multitrack-hub-multitrack-social-reel-example-instagram-reels-video-multitrack-social-reel-beat-plan.execution-package.json`);
somado ao prefixo do worktree ultrapassou os 260 do `MAX_PATH`. `core.longpaths` não está
configurado no repositório, e o `tests/e2e/_support.py` já documenta sandbox no `.workspace` do
checkout principal pelo mesmo motivo.

Regra prática adotada: **nomes de worktree curtos** (esta operação usou `n001`, 81 caracteres de
prefixo, folga de 9). A alternativa — `core.longpaths=true` — exige decisão do titular porque é
configuração persistente do repositório e não resolve clones em caminho mais fundo.

### 7.8 Reproduzibilidade dos gates locais

`tools/release_audit.py` varre `.workspace/archives/` (`tools/workspace_doctor.py:581`), que é
**local por estação** e resolvido para o `.workspace` do checkout principal mesmo a partir de uma
worktree. Em 01/12/2026, `python tools/release_audit.py` na worktree `n001` terminou
**REPROVADO** (exit 1) com 8 `MIDIA_ORFA` **originários de arquivos de outras sessões**
(`.workspace/archives/operacao-resultado-{23,24}/…`) e 84 avisos `MIDIA_AUSENTE`. Portanto:

- o veredito desse gate **não é reproduzível** num checkout limpo — depende do estado local não
  versionado;
- a política de "nenhum arquivo removido para obter verde" foi mantida;
- o gate segue vermelho enquanto as oito mídias aguardarem decisão do titular, e isso **não deve
  ser lido como regressão da pilha integrada**.

### 7.9 Recomendações sem autorização de execução

Ordem sugerida, cada uma exigindo decisão do titular: (1) pin por SHA das 21 actions, em PR só
disso; (2) `timeout-minutes` nos três workflows sem timeout; (3) `permissions:` explícito em
`video-preview.yml`; (4) pin do Playwright; (5) job agregador para viabilizar a opção A;
(6) gate de verificação documental. Nenhuma foi aplicada nesta operação.

### 7.10 Teto de tempo × duração medida (02/12/2026, N-003)

**Como os checks foram lidos sem PR.** O repositório é público, então a rota REST dispensa
credencial e funciona **independentemente de existir pull request**:

- `GET /repos/Jonatasbottaro/marcasalao-marketing/commits/<sha>/check-runs` → um registro por job,
  com `status`, `conclusion`, `started_at`, `completed_at` e `output.annotations_url`;
- `GET /repos/…/check-runs/<id>/annotations` → o **texto** do que reprovou (nível `failure`, caminho
  `.github`, linha do log);
- `GET /repos/…/actions/workflows/<arquivo>/runs` → o campo `event`, que **não existe** no check run.

O discriminador de evento é `event` do workflow run (ou o `check_suite.id`), não `pull_requests`:
em `577f63ab` as **duas** suítes — a de `push` (`46791726673`) e a de `pull_request`
(`46791734440`) — listam a PR #40 em `pull_requests`, porque o commit é head da PR. Nos SHAs da
branch da N-003, que não têm PR, `pull_requests` é vazio e só existe o evento `push`. Corolário
que evita falso alarme: `hyperframes-validation.yml` não tem `push` no `on:`, então a **ausência**
dos dois checks HyperFrames num SHA de branch é filtro de gatilho, não gate ignorado (§7.4).

**Duração medida de `Validar render local de prova`, job a job (API, 02/12/2026):**

| SHA | estado do teto | evento | ubuntu · render real | windows · render real |
| --- | --- | --- | --- | --- |
| `577f63ab` (base da #40) | **sem teto** (default 360) | `push` | 59m39s `success` | 69m50s `success` |
| `577f63ab` | sem teto | `pull_request` | 36m55s `success` | **70m29s** `success` |
| `ebc07da` | 45 min | `push` | 41m38s `success` | 45m13s **`cancelled`** |
| `86157c5` | 45 min | `push` | 45m17s **`cancelled`** | 45m13s **`cancelled`** |
| `6e8c125` | **90 min** | `push` | 40m21s `success` | 58m18s `success` |
| `823d751` (merge da #48) | **sem teto** (default 360) | `push` | 41,3 min `success` | **72,2 min** `success` |
| `40577294` (merge da #47) | **sem teto** | `push` | 61,7 min `success` | 44,9 min `success` |
| `402670164` (merge da #49) | **sem teto** | `push` | 51,3 min `success` | **75,3 min** `success` ← pior caso |
| `108a1146d` (head da #41) | **90 min** | `push` + `pull_request` | 18/18 `success` (duração individual não apurada) | 18/18 `success` |

A linha de `6e8c125` foi fechada depois com a duração do próprio run (`40m21s` / `58m18s`, §7.11);
as quatro linhas seguintes são medição direta de `started_at` → `completed_at` (API de check-runs,
apurado em 03/12/2026). A `main` não declarava teto nesse job até a #41, então os três merges mediram contra
o default de 360 min do GitHub — o teto de 90 declarado pela PR nunca foi o limite que os produziu.

Annotation literal nos dois jobs cancelados (`level: failure`, `.github`, linha 1):

```
The job has exceeded the maximum execution time of 45m0s
```

acompanhada de `The operation was canceled.` na linha 1066 do log. Não há falha de teste nos jobs
cancelados: o teto matou o job antes de ele terminar. Em `ebc07da` o Ubuntu passou com **3 minutos
de folga**; no head seguinte o mesmo job estourou. Um teto abaixo da duração real do próprio job não
é proteção contra job pendurado — é **vermelho programado**, e a segunda linha da tabela prova que o
`45` de `3002bca` foi um defeito introduzido por esta pilha, corrigido em `6e8c125`.

**Regra adotada:** todo `timeout-minutes` fica **acima da maior duração medida daquele job**, não de
uma média. O teto declarado do render é **120** (`6e8c125` declarou 90, que cobria o pior caso então
conhecido de 70m29s com ~16% de folga). A medição da `main` em 02–03/12 — 41,3 / 61,7 / 51,3 min no
Ubuntu e **44,9 / 72,2 / 75,3 min no Windows** — deixou o pior caso a ~15 min do teto, e a variância é
do runner, não crescimento da suíte: o mesmo OS variou 30 min entre execuções do mesmo código. 120
mantém a regra (acima da maior duração medida) e ainda limita pendura: 2 h em vez do default de 6 h.
**O piso travado por teste continua 90** — `JOB_TIMEOUT_FLOORS` em `tools/tests/test_ci_workflows.py`
exige `timeout >= 90` no render, então declarar 120 passa e um teto menor que 90 reprova. Os outros
cinco tetos foram conferidos contra a mesma tabela de evidência: HyperFrames 45 com 8m53s medidos,
Astryx 20 com 4m17s, platform 30 com 0m54s, Temporal 15 e `video-preview` 15 sem histórico de execução
(o gatilho de push nunca casa — §1). O contrato é executado por `tools/tests/test_ci_workflows.py`
(tier `--fast`): todo job declara `timeout-minutes`, todo workflow declara `permissions:`, o teto do
render não cai abaixo do piso medido e o valor é inteiro positivo.

**Efeito colateral medido na mesma varredura:** todos os jobs carregam o aviso
`Node.js 20 is deprecated. The following actions target Node.js 20 but are being forced to run on
Node.js 24: actions/checkout@v4, actions/setup-node@v4, actions/setup-python@v5,
actions/upload-artifact@v4, FedericoCarboni/setup-ffmpeg@v2.` São exatamente as cinco famílias das
21 `uses:` sem pin (§7.6). O aviso não reprova nada hoje e **não** é argumento para mudar tag sem
decisão do titular — é mais uma razão para o pin por SHA, que fixa a versão executada e torna o aviso
auditable.


### 7.11 Cobertura de `push` não é uniforme ao longo de uma pilha (02/12/2026, N-003)

Constatação da última varredura da API (`checks-6e8c125.json`, `checks-suites-6e8c125.json`):

| SHA | workflow runs de `push` |
| --- | --- |
| `ebc07da` | `Validar render local de prova` (46819393617, `cancelled`), `Validar interface Astryx do Video Studio` (46819393451, `success`), `Validar contratos da platform` (46819393557, `success`) |
| `86157c5` | **só** `Validar render local de prova` (46866574824, `cancelled`) |
| `6e8c125` | **só** `Validar render local de prova` (46873317521) — **2/2 `success`**: `ubuntu-latest · render real` `11:39:18Z → 12:19:39Z` e `windows-latest · render real` `11:39:18Z → 12:37:36Z`. O teto de 90 min (valor daquele head) sustentou o job que os 45 min cancelavam; a reconciliação I-012 declarou 120 — §7.10 |

Os três runs de `ebc07da` não significam que aquele SHA tem mais gates: o **push** que o trouxe
carregava também os commits que tocaram `tools/video_studio.py`, o frontend do Studio e
`platform/**`, e o filtro de caminhos de um `push` é avaliado sobre **todos os commits do push**.
`86157c5` e `6e8c125` foram pushes de commit único em `tools/tests/**`, `tools/run_tests.py` e
`.github/workflows/local-render-validation.yml`, que não casam com `platform/**` nem com a lista
estreita do gate Astryx — e `hyperframes-validation.yml` não tem `push` (§7.4).

Leitura operacional: **contar checks por SHA engana se a pergunta for "este commit foi validado".**
Um commit de teste pode ficar sem nenhum gate de navegador/plataforma justamente por não tocar os
caminhos observados por eles. Para uma pilha, some a evidência por SHA e declare o que **não** foi
executado — foi o que a N-003 fez no §B do relatório final. Se a intenção for cobertura por
cabeçalho de PR (não por caminho), falta decidir o gatilho: `on: pull_request:` sem `paths:` nos
três workflows, ou um `workflow_dispatch` manual no head antes do merge. Nenhuma dessas mudanças foi
feita nem está autorizada aqui.

### 7.12 A cota não autenticada limita quantas vezes a pilha pode ser consultada (02/12/2026, N-003)

As rotas de §7.10 funcionam sem token porque o repositório é público, mas o orçamento é por IP e é
pequeno (~60 requisições/h). Na janela de fechamento da N-003, as leituras de `577f63ab`,
`ebc07da`, `86157c5` e `6e8c125` — `check-runs`, `check-suites` e `actions/runs` — esgotaram a cota
antes de `1e03673` e `07ff395` serem consultados:

```
API rate limit exceeded for <ip da estação>. (But here's the good news: Authenticated requests get a higher rate limit.)
```

Armadilha concreta: um parser que lê `total_count` recebe **`None`** nesse caso, que é visualmente
próximo de "zero checks" e completamente diferente de significado. **`total None` é ausência de
medição, nunca evidência de ausência de gates.** Regras que a N-003 adotou:

1. Guardar o corpo de cada resposta em `.workspace/logs/<tarefa>/` (`checks-<sha>.json`) antes de
   interpretar, para distinguir lista vazia de erro de cota.
2. Consultar no máximo o head publicado e mais um SHA por janela; um monitor que faz `poll` a cada
   3 min consome a cota e passa a reportar erro — foi o que encerrou o monitor desta operação.
3. Preferir uma sessão autenticada quando a pergunta exigir vários SHAs. Medido nesta estação: o
   MCP GitHub autenticado expõe 45 ferramentas e **nenhuma** de check runs ou de workflow runs, e
   `gh` não está instalado; restou a REST não autenticada sob orçamento pequeno. Nenhuma
   credencial deve ser copiada para o projeto só para isso.
4. Registrar a lacuna como pendência de leitura na fila, não como resultado.

A lacuna foi fechada na janela seguinte (12:54Z em diante, `X-RateLimit-Remaining` de 59 a 53):
cada um dos cinco commits só-documentais (`1e03673`, `07ff395`, `ccc91cd`, `44e140b`, `b685e37`)
**tem** dois runs de `push` do gate de render, um por sistema, todos `in_progress` na leitura. O
número de requisições da janela anterior não foi azar: ele foi consumido por `poll` de monitor.
Cinco SHAs lidos uma única vez custaram cinco requisições e devolveram o que a hora anterior não
devolveu. Consulta pontual por SHA é barata; laço de espera é caro.

### 7.13 Branch Protection ativa na `main` e higiene de CI/PRs (`PEND-GIT-01`, 25/12/2026)

Em 25/12/2026, após a prova viva da PR `#86` (`a2c3ff961ddd67d3856c7e7637478f7577c1caf5`,
`run 51803055988` verde em Ubuntu e Windows; runs anteriores `cancelled` apenas por
`concurrency: cancel-in-progress: true`), a proteção da branch `main` (`PEND-GIT-01`) foi
ativada e verificada por readback literal da API (evidência local não versionada em
`<RAIZ>/.workspace/logs/pr86-audit/branch-protection-readback.json`):

- `required_status_checks.strict`: `true`
- `required_status_checks.checks` (`app_id: 15368`, único workflow sem filtro `paths:`):
  - `ubuntu-latest · HyperFrames 0.10.70`
  - `windows-latest · HyperFrames 0.10.70`
- `enforce_admins`: `false` (operação individual; não trava emergência do titular)
- `required_pull_request_reviews`: `null` (repositório individual)
- `required_linear_history`: `false` (preserva merges `--no-ff`)
- `allow_force_pushes`: `false` · `allow_deletions`: `false`

Workflows com filtro `paths:` (`local-render-validation.yml`, `platform-validation.yml`,
`studio-frontend-ci.yml`, `temporal-pilot-ci.yml`) **não** entram em `required_status_checks`
para não travar PRs que não tocam aquelas pastas. Na mesma janela: PR `#86` (`a2c3ff96`)
renomeou o job do piloto Temporal para `${{ matrix.os }} · Temporal Pilot Node ${{ matrix.node-version }}`;
PR `#87` (`85bc2417`) corrigiu o alvo de toque `#work-renderer-select` / `.native-project-input`
(`min-height: 28px`) e incluiu `tools/studio/style.css` no `studio-frontend-ci.yml`; PR `#81`
(`feb39f19`) atualizou `vite` `8.3.8 → 8.4.4`; PR `#30` (`eeeb4363`) atualizou
`@astryxdesign/{core,theme-neutral}` `0.7.16 → 0.7.29` (após rerun do `run 51815266883`, que
havia apresentado corrida transitória `ERR_CONNECTION_REFUSED` no servidor local Windows —
monitorar caso recorra); 11 PRs obsoletas foram fechadas preservando branches remotas (`0` PRs
abertas).

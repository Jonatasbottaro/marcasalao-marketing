# RELATÓRIO FINAL — OPERAÇÃO I-001
Revisão final de CI, auditoria de integração e preparação de merge — PR #40 e PR #41
Estação: Windows 10.0.26200 / harness Qoder Desktop (IDE 1)
Leitura final: 2026-12-02 14:53Z (todos os checks concluídos)
Natureza: somente-leitura. Nenhum merge executado, nenhuma branch remota alterada, nenhuma campanha publicada.

---

## A — Estado atual das PRs

| PR | URL | Estado | Draft | Base | Head SHA | Mergeability |
| --- | --- | --- | --- | --- | --- | --- |
| #40 | https://github.com/Jonatasbottaro/marcasalao-marketing/pull/40 | open | true | main | `577f63ab7cf7249ae35c531dec872d4c03aed101` | true / **clean** |
| #41 | https://github.com/Jonatasbottaro/marcasalao-marketing/pull/41 | open | true | codex/nightly-consolidation-20261130 | `66ce21b00bb8890bd8afa76328f9e6e3561174c6` | true / **clean** |
| #43 | https://github.com/Jonatasbottaro/marcasalao-marketing/pull/43 | open (referência) | — | main | `a24ec8496122f4128fd051093a29397512bb60b9` | não auditada (intocável) |

- A #41 apareceu `unstable` enquanto o job `windows-latest · render real` esteve em execução (até 14:50:36Z). Concluído o job, a API passou a reportar `clean`. Nenhum check falhou em nenhum momento, em nenhum dos dois heads.
- Pilha confirmada por ancestridade: `577f63ab` é ancestral de `66ce21b` (`git merge-base --is-ancestor` exit 0). A #41 é empilhada sobre a #40.
- #40 criada como Draft (nenhum evento `convert_to_draft`/`ready_for_review` na timeline); #41 criada **Ready** às 13:48:37Z e flipada para Draft pelo titular às 14:00:32Z.
- #41 voltou a Draft depois de os checks `pull_request` já terem sido disparados — o CI não foi interrompido pelo flip.
- Contagem de commits: #40 = 18 (2 code + 16 docs); #41 = 17 (7 code/CI/teste + 10 docs).
- Reviews humanos: **zero** nas duas PRs (`get_reviews = []`).

## B — CI (matriz completa de workflows e jobs)

### PR #40 head `577f63ab` — 4 workflow_runs, 8 jobs, 8 success, 0 falha

| Evento | Run | Workflow | Job | Duração | Conclusão |
| --- | --- | --- | --- | --- | --- |
| pull_request | 46791734452 | Validar interface Astryx do Video Studio | ubuntu-latest | 2m49s | success |
| pull_request | 46791734452 | Validar interface Astryx do Video Studio | windows-latest | 4m17s | success |
| pull_request | 46791734706 | Validar motor HyperFrames | ubuntu-latest | 2m33s | success |
| pull_request | 46791734706 | Validar motor HyperFrames | windows-latest | 8m53s | success |
| pull_request | 46791734440 | Validar render local de prova | ubuntu render real | 36m55s | success |
| pull_request | 46791734440 | Validar render local de prova | windows render real | 70m29s | success |
| push | 46791726673 | Validar render local de prova | ubuntu render real | 59m39s | success |
| push | 46791726673 | Validar render local de prova | windows render real | 69m50s | success |

### PR #41 head `66ce21b` — 5 workflow_runs, 12 jobs + CodeRabbit

| Evento | Run | Workflow | Job | Duração | Conclusão |
| --- | --- | --- | --- | --- | --- |
| pull_request | 46895505478 | Validar contratos da platform | ubuntu · Node 22 | 24s | success |
| pull_request | 46895505478 | Validar contratos da platform | windows · Node 22 | 63s | success |
| pull_request | 46895505478 | Validar contratos da platform | ubuntu · Node 24 | 24s | success |
| pull_request | 46895505478 | Validar contratos da platform | windows · Node 24 | 64s | success |
| pull_request | 46895505463 | Validar interface Astryx | ubuntu | 4m42s | success |
| pull_request | 46895505463 | Validar interface Astryx | windows | 4m58s | success |
| pull_request | 46895505495 | Validar motor HyperFrames | ubuntu | 2m43s | success |
| pull_request | 46895505495 | Validar motor HyperFrames | windows | 7m20s | success |
| pull_request | 46895505494 | Validar render local de prova | ubuntu render real | 44m10s (13:48:46→14:32:56Z) | success |
| pull_request | 46895505494 | Validar render local de prova | windows render real | 61m49s (13:48:47→14:50:36Z) | success |
| push | 46890133233 | Validar render local de prova | ubuntu render real | 49m07s (13:18:52→14:07:59Z) | success |
| push | 46890133233 | Validar render local de prova | windows render real | 71m37s (13:18:52→14:30:29Z) | success |
| check app | — | CodeRabbit | — | 0s | skipped (não bloqueante) |

Saldo final da #41: **12 jobs success + 1 CodeRabbit skipped + 0 pendentes**; o run `46895505494` fechou `completed|success` (13:48:43→14:50:36Z). Job: https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/46895505494/job/143510665370

Atribuição de eventos obtida por `GET /actions/runs?head_sha=...` (campo `event`), nunca por inferência de nome de workflow. Jobs de `push` e de `pull_request` permanecem em linhas separadas.

## C — Cobertura real dos gates

| Área | Workflow | Comando efetivo | Evidência | Cobertura | Lacuna |
| --- | --- | --- | --- | --- | --- |
| Motor HyperFrames | `hyperframes-validation.yml` (sem filtro de paths, só `pull_request` + `workflow_dispatch`) | `npm ci` no runtime pinado 0.9.103; `python -m unittest tools.tests.test_tenant_contracts`; `node --test renderers/hyperframes/tests/{network-guard,security}.test.mjs`; build da ponte TS; `npm run test:contracts`; smoke init→check→render draft→ffprobe | success nos dois heads (8m53s / 7m20s no pior caso) | contratos Python↔schemas, guarda de rede RIP-02, confinamento de caminhos RIP-01/RIP-03, corpus de contratos Node, VIDEO CLEAN no smoke | **não roda em push**: após o merge na main este gate fica mudo. Não cobre o `platform/` completo nem a fábrica Python |
| Platform / contratos TS | `platform-validation.yml` (paths `platform/**` + o próprio YAML) | `npm ci` → `npm run clean` → `npm run typecheck` → `npm test`, todos em `working-directory: platform`, matriz ubuntu×{22,24} + windows×{22,24}, mais prova do ramo de falha (exit 7) | 4/4 success na #41; **zero runs na #40** | build type-checked + suíte completa do pacote `platform` (inclui corpus de contratos) nas duas OS e dois Node | **não roda na #40** (diff não toca `platform/**` nem o YAML); não executa fábrica Python, render nem publicadores; a aprovação na #41 veio do auto-gatilho pelo próprio YAML, não de mudança em `platform/**` |
| Interface do Video Studio | `studio-frontend-ci.yml` (paths `tools/studio/frontend/**`, `index.html`, `app.js`, `video_studio.py`, 2 testes, o próprio YAML) | build `platform` + build React/Astryx, `python -m unittest tools/tests/test_studio_astryx_frontend.py`, `playwright install chromium`, `python tools/tests/ci_studio_astryx_browser.py` (matriz 7 larguras × 3 abas, alvo tátil 24 px) | success nos dois heads | regressão HTTP da entrega estática + fallback e regressão de navegador real | não cobre API de produção, Postiz nem publicação |
| Render local de prova | `local-render-validation.yml` (paths incluem `docs/**`) | build/teste TS da ponte; `python tools/release_check.py --skip-ts --json`; `tenant_validator --all`; `factory_cli list/pipeline --all --skip-render`; `utm_simulator`; 25 módulos de `unittest`; `release_audit --strict`; E2E `tests/e2e`; **suíte inteira com `REQUIRE_RENDER=1`**; dois pacotes versionados renderizados; ffprobe | success nos dois heads, nos dois eventos | render real com FFmpeg/FFprobe nos dois sistemas, contratos multi-tenant, auditoria de release estrita, E2E da fábrica | é o gate caro (~70 min Windows) e dispara até para PR só de documentação; o comment em `:130` ainda diz "7/7 dominios" quando o `release_audit` declara 8 |
| Orquestração Temporal | `temporal-pilot-ci.yml` (paths `orchestration/temporal/**` + doc TEMPORAL-01 + o próprio YAML) | — | **nunca executado** em #40/#41 | — | nenhum arquivo dessas rotas aparece nos dois diffs: cobertura zero, sem evidência de que o pilot roda em CI |
| Preview de vídeo | `video-preview.yml` (paths `02-reels-shorts/*.mp4`, `*/*.mp4`, `release`) | — | **nunca executado** em #40/#41 | — | efetivamente morto para push destas PRs (nenhum `.mp4` no diff); ganhou apenas `permissions` e teto de 15 min na N-003 |

### Correção da afirmação sobre platform-validation (item 2 do pedido)

O corpo da PR #41, linha 36, afirma: *"`platform-validation` foi acionado também por alteração no próprio workflow; sua aprovação, isoladamente, **não comprova build/typecheck de todo `platform/`**."*

Estado corrigido, pelo texto do workflow no próprio head `66ce21b`: o gate **executa `npm ci`, `npm run clean`, `npm run typecheck` e `npm test`** dentro de `platform/`, na matriz ubuntu/windows × Node 22/24, com `checkout` padrão do evento. Portanto a aprovação dele **comprova sim** typecheck (`tsc --noEmit`) e a suíte completa do pacote `platform` naquela árvore. O que continua fora de cobertura, sem exagero: (i) não roda fábrica Python, render nem publicadores; (ii) não validou a #40 (paths não casaram); (iii) na #41 foi auto-disparado pela mudança do YAML, e não por mudança em `platform/**`; (iv) a árvore do evento `pull_request` é o merge ref — como `577f63ab` é ancestral de `66ce21b`, essa árvore coincide com o conteúdo do head, então a evidência vale para a integração.

### REQUIRE_RENDER: CI × runner local (item 3 do pedido)

- **No CI** (`local-render-validation.yml:169`) o passo "Suite Python com render obrigatorio (sem skips permitidos)" exporta `REQUIRE_RENDER: '1'` e roda `python -m unittest -v tools/tests/test*.py`. **17 módulos de teste** leem essa variável (90 ocorrências em `tools/tests/`), por exemplo `test_video_studio.py` (18), `test_render_pipeline.py` (11), `test_multi_format.py` (9), `test_produce_video.py` (9). Nesses módulos a variável converte o caminho de skip em asserção dura — ex.: `raise AssertionError("REQUIRE_RENDER=1 mas FFmpeg/FFprobe ausentes")`. Logo, no CI ferramenta ausente ou skip obrigatório = falha.
- **No runner local** (`tools/run_tests.py`) a variável **não aparece em nenhuma linha**: `--smoke|--fast|--render|--all` apenas **seleciona o grupo de módulos** (`partition_modules` → `fast`/`render`); ela não define `REQUIRE_RENDER` nem exige que testes de render tenham executado. Um FFmpeg ausente cai no ramo de skip do próprio teste, o resumo reporta `skipped` como contagem (`run_tests.py:188`, `:280`, `:299` — "N pulados") e o payload JSON não traz motivos de skip (`skipReasons` inexistente).
- **Consequência**: `--render` verde localmente **não** equivale ao verde do gate de CI. A asserção do parecer registrado (`docs/auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md:95`, "(REQUIRE_RENDER nunca definido pelo runner)") é verdadeira no literal e enganosa na leitura: o runner realmente nunca a define, mas o workflow a define e os testes a exigem. Redação correta: *"o runner local não propaga o endurecimento do CI: `REQUIRE_RENDER` é configurado no workflow (`local-render-validation.yml:169`) e lido por 17 módulos de teste; localmente os mesmos testes podem pular e o runner só reporta a contagem de pulados"*.

## D — Auditoria da PR #40

Escopo: 28 arquivos. 21 documentos (`docs/**`, README, `00-briefings/`, `02-reels-shorts/README.md`), 2 templates (`.github/PULL_REQUEST_TEMPLATE.md`, `.github/RELEASE_TEMPLATE.md`), 5 de código/teste Python-JS: `tools/render_local.py`, `tools/run_tests.py`, `tools/studio/app.js`, `tools/studio/style.css`, `tools/tests/test_run_tests.py`, `tools/tests/test_studio_readiness.py`, `tools/video_studio.py`.

Pontos fortes verificados:
- Consistência de contrato com #41: `test_run_tests.py` sobe o contrato de contagem (fast 32→33, smoke 28→29) na mesma pilha que adiciona o módulo, com precedente N-001 documentado.
- Zero binários, zero segredos, zero arquivos de dependência no diff.
- Não toca `.github/workflows/**` → a pilha documenta o estado do CI sem reescrever gates.

Riscos:
1. **Whitespace (único defeito objetivo):** `git diff --check origin/main..577f63ab` → `docs/guia-painel-video-studio.md:172: new blank line at EOF.` Introduzido por `afaafa1` dentro da própria #40 (não herdado da main). Correção mínima preparada, não aplicada (seção K.0).
2. **Documentos de contexto como estado:** `docs/contexto/*` e `docs/auditorias/*` da #40 descrevem a main em SHA anterior; ao mesclar antes da #41, a #41 reescreve vários deles (`ESTADO-ATUAL.md`, `PROXIMOS-PASSOS.md`, `CI-E-PRS.md`, `MAPA-DOCUMENTAL.md`, `NS-001-PRONTIDAO-COMERCIAL.md`, `README.md`, `arquitetura-fabrica.md`) — sobreposição esperada de 7 arquivos, resolvida por ancestry, sem conflito.
3. **Custo do gate:** como `docs/**` está no filtro do `local-render-validation`, esta PR só de documentação custou ~70 min de Windows. Não é defeito da PR; é configuração do gate (mencionada em `b685e37` da #41).
4. **Branch da #40 é a base da #41**: apagar `codex/nightly-consolidation-20261130` ao mesclar órfã a base da #41 → re-target obrigatório (seção K).

## E — Auditoria da PR #41

Escopo: 31 arquivos — 4 YAML de workflow, 14 documentos (8 auditorias N-003 + `PARECER-INTEGRACAO-PR-40-N003`), 7 testes Python (`test_ci_workflows.py` novo, `test_release_audit.py`, `test_run_tests.py`, `test_studio_templates.py`, `test_tenant_contracts.py`, `ci_studio_astryx_browser.py`), `tools/release_audit.py`, `tools/run_tests.py`, `tools/video_studio.py`, 3 arquivos de interface, `docs/**`.

Correções verificadas por teste, não por descrição:
- **Teto de render 45→90 min**: `local-render-validation.yml` declara `timeout-minutes: 90` no job `render-real` (commit `6e8c125`), com comentário citando o cancelamento em `ebc07da` aos 45 min. Regressão `tools/tests/test_ci_workflows.py::test_03` compara o teto com a duração medida (`JOB_TIMEOUT_FLOORS = {"local-render-validation.yml": {"render-real": 90}}`). Rodada local: `test_ci_workflows` Ran 4 OK.
- **Duração real confirmada no mesmo head**: push Windows **71m37s** (4297s) — acima do teto antigo de 45 min e dentro dos 90. Ubuntu 49m07s. PR-side: Ubuntu 44m10s, Windows 61m49s (14:50:36Z) — o teto de 90 min cobre as três.
- **Política de áudio medida no arquivo**: `release_audit` (schemaVersion 2, 8 domínios) ganhou `_measured_audio_streams()` via ffprobe (`build_video.probe_media`) e os códigos `AUDIO_DECLARADO_DIVERGE_DO_ARQUIVO` (erro) / `AUDIO_NAO_MEDIDO` (aviso). Rodada local na worktree limpa: `test_release_audit` Ran 27 OK (98,8s).
- **Gate de contrato de workflows** (`test_ci_workflows.py`, 129 linhas): todo job declara timeout, todo workflow declara `permissions`, teto cobre duração medida, valores inteiros positivos. `test_tenant_contracts` Ran 11 OK.
- **Matriz responsiva 7×3** em `ci_studio_astryx_browser.py` (+153 linhas) com alvo tátil mínimo de 24 px (WCAG 2.5.8) e asserção agregada; executada no CI (Astryx ubuntu/windows success) e a limpeza da fila foi endurecida com FK ON e aviso não-fatal.
- **Causa ambiental isolada**: `test_studio_templates` falhou 6 erros na worktree só-Git (sem `platform/dist`), verde 6/6 na worktree com build → não é defeito da PR.

Riscos e lacunas:
1. **Co-tenancia na própria worktree do head**: `.workspace/worktrees/n003` tem **13 arquivos `tools/` modificados, +283/−71, não commitados**, dos quais 2 (`tools/release_audit.py`, `tools/tests/test_release_audit.py`) também são commitados pela #41. A edição remove o ramo `if allow and streams < 1:` de `POLITICA_AUDIO_DESCUMPRIDA` (ramo pré-existente desde `577f63ab:237`, preservado no head `66ce21b`). Um `git commit -a`/`add -A` nessa worktree publicaria trabalho de outra sessão dentro da #41. Risco operacional, não conteúdo do head.
2. **Afirmação de cobertura no corpo da PR está errada** (linha 36) — corrigida na seção C; não altera o conteúdo versionado.
3. **Comentário defasado**: `local-render-validation.yml:130` diz "7/7 dominios"; `tools/release_audit.py` tem 5 referências textuais a "7 dominios" (linhas 1, 4, 701, 716, 834) contra 8 `DOMAIN_NAMES` (linhas 84–93). Só comentário/docstring — o `--strict` opera com os 8.
4. `docs/guia-painel-video-studio.md` **não** está nos arquivos da #41: o patch de whitespace da #40 não colide com a PR empilhada.

## F — Simulação de integração (sem tocar refs)

`git merge-tree --write-tree --name-only A B` (exit 0 = sem conflito), encadeado por objetos `git commit-tree` **dangling** — nenhuma branch criada, renomeada ou movida:

| Cenário | Árvore resultante | Conflito |
| --- | --- | --- |
| main + #40 | `8737aca43ed3d67c2608433aa9b4b83d741755e3` | nenhum |
| (main + #40) + #41 | `6a4a2ecc5b50764822dca354f2f74452a400c88d` | nenhum |
| main + #41 direto | `6a4a2ecc5b50764822dca354f2f74452a400c88d` | **idêntica** |
| main + #43 | `c3debc9376c40bfa6e52dfa828b98214ace14b87` | nenhum |
| (main + #43) + #40 + #41 | `79d458d454f8604a604ee28185c9d4a31a065b83` | nenhum |

Leitura: a ordem #40→#41 produz exatamente a mesma árvore que a #41 sozinha, o que prova que a pilha é aditiva e que o re-target da #41 para `main` após mesclar a #40 é seguro e não muda o resultado. Zero overlap de arquivos entre #43 e a pilha #40/#41.

## G — Segurança

- Segredos no diff (#40 + #41): **0**. Binários novos: **0**. Arquivos de dependência (`package-lock`, `requirements`, etc.) alterados: **0**. Nomes suspeitos: **0**.
- Nenhum workflow usa `pull_request_target`, `id-token: write` ou `contents: write`. Todos os 6 workflows declaram `permissions` de topo; `video-preview.yml` é o único com `actions: write` (necessário para `cancel-in-progress`), e continua sem gatilho efetivo.
- Nenhum `continue-on-error` em nenhum job; `fail-fast: false` apenas nas matrizes, o que preserva as duas plataformas.
- **21 chamadas `uses:` sem âncora de SHA** (tags flutuantes, ex.: `actions/checkout@v4`, `actions/setup-node@v4`, `actions/setup-python@v5`) nos dois heads. Mitigação recomendada: pin por SHA em operação futura (item 4 de `docs/contexto/PROXIMOS-PASSOS.md`), não nesta operação.
- Caminhos de estação: a classe foi tratada em `66ce21b` ("remove caminhos de estacao dos documentos"). Defeito residual pré-existente e fora do escopo das duas PRs: `tools/edit_link_reel.py:12` cai num `ffmpeg.exe` absoluto de outro usuário (`C:\Users\Administrador\...`), idêntico em `origin/main` e `66ce21b`.
- Testes invasivos: nenhum. Nenhuma API paga, nenhuma credencial lida, nenhum token extraído ou exibido.

## H — Governança

- `main` protegida: `list_branches` devolve `protected: true`. **Limitação declarada**: as ferramentas expostas não retornam a lista de required checks nem as regras de branch protection; não foi possível confirmar se há checks obrigatórios nomeados. Recomenda-se conferir em Settings → Branches antes de contar com bloqueio automático.
- Nenhum dos gates é *required* pelo que se pode observar: a #40 está `mergeable: clean` e a #41 `unstable` com job pendente, e nenhuma das duas foi bloqueada por isso. Merge manual continua dependente da decisão do titular.
- Convenção de merge em uso no histórico da main: merge commits (`3235d838`, `a9b49a43`, `f07c1c9a`) — não squash. Registrar o SHA integrado é prática da casa.
- 19 arquivos `.workspace/**` já versionados na main — a regra de portabilidade convive com conteúdo versionado dentro de `.workspace/`; nada foi movido por esta auditoria.
- Documentação de branch não é estado da main: `docs/contexto/*` das duas PRs descrevem a main anterior; divergência registrada aqui em vez de editar arquivos alheios.
- Docs da #41 afirmam, na linha 33 do corpo, que o gate `platform-validation` estava 4/4 `success` na consulta das 13:52Z — fato verdadeiro à época; agora os 12 jobs dos dois eventos estão concluídos, todos `success`.

## I — Pendências (classificadas)

**Bloqueantes para merge:** nenhuma técnica. Duas dependem de decisão humana:
- I-01 Marcar #40 e #41 como Ready (estado atual: Draft) — titular.
- I-02 Autorizar explicitamente o merge — esta operação não autoriza executar.

**Condição de conclusão da evidência:** resolvida.
- I-03 **FECHADO**: job `windows-latest · render real` do run `46895505494` (evento `pull_request`, #41) concluiu `completed|success` às 14:50:36Z, 61m49s. Com isso não resta nenhum check pendente em nenhum dos dois heads, em nenhum evento.

**Não bloqueantes, qualidade de integração:**
- I-04 Whitespace `docs/guia-painel-video-studio.md:172` (origem #40). Patch pronto, não aplicado — I-05 manda.
- I-05 Decisão do titular: aplicar ou não o patch na #40 sabendo que **invalida o registro "8/8 no SHA `577f63ab`"** e re-dispara HyperFrames (~9 min) + render (2 jobs PR + 2 push, ~70 min Windows). Não re-dispara Astryx nem platform.
- I-06 Corpo da #41: substituir a ressalva da linha 36 pela redação corrigida da seção C (edição de texto de PR, decisão do titular; nada alterado aqui).
- I-07 Co-tenancia: `n003` (head da #41) com 13 arquivos sujos de outra sessão e `hf004` com 3 (+122/−162). Nenhuma dessas edições deve entrar na #41 sem decisão. Preservadas.
- I-08 `main` local 151 commits atrás de `origin/main` (`7f1c7ff` vs `f07c1c9a`) — exige `git fetch origin --prune` + `git pull --ff-only` antes de integrar, na estação que for mesclar.
- I-09 Proteção de branch: confirmar required checks na UI antes do merge (limitação G/H).

**Melhorias futuras (fora do escopo I-001, sem alterar workflows agora):**
- I-10 `temporal-pilot-ci` e `video-preview` nunca executaram em nenhum dos dois heads — cobertura zero real.
- I-11 `docs/**` no filtro do `local-render-validation` faz PR documental custar ~70 min (provado ao vivo pela #43).
- I-12 21 `uses:` sem pin de SHA.
- I-13 Comentários "7 dominios" vs 8 `DOMAIN_NAMES`.
- I-14 Runner local não nomeia os skips (falta `skipReasons`/propagação de `REQUIRE_RENDER`).
- I-15 `tools/edit_link_reel.py:12` com caminho absoluto de outra estação.

**Resolvidas durante a operação:** Windows 45→90 min (arquivo, linha, SHA, teste de regressão e três durações medidas); I-03 (último job de render da #41 fechou success); plataforma da #41 (4/4 green com os 4 comandos reais); afirmação sobre `REQUIRE_RENDER`; atribuição de eventos de check; prova de que PR Draft recebe checks `pull_request`.

**Separação obrigatória:** nenhuma destas pendências trata de publicação de campanha. Prontidão de código ≠ prontidão de publicação (NS-001 segue com decisões comerciais próprias, inclusive os 2 objetos registrados em `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md`).

## J — Parecer

- **PR #40 → APROVAR COM RESSALVAS.** Integração tecnicamente segura: 8/8 checks success nos dois eventos, merge limpo, sem segredos, sem binários, sem dependências. Ressalvas: (1) marcação Ready + autorização do titular; (2) whitespace de `guia-painel-video-studio.md:172` — correção trivial, mas aplicá-la troca o SHA validado; (3) 16 dos 18 commits são documentação que a #41 reescreve em parte, o que torna o histórico da pilha dependente da ordem.
- **PR #41 → APROVAR COM RESSALVAS, sem condição de CI.** Os 12 jobs dos dois eventos fecharam `success` (inclusive `windows-latest · render real` do `pull_request`, 61m49s, às 14:50:36Z) e o único check não-aprovado é o CodeRabbit `skipped`, que não bloqueia. Todo o conteúdo de código/CI está validado por teste local reproduzido e por gates verdes nos dois sistemas; a correção Windows está provada por arquivo, config, SHA, teste de regressão e **três** durações medidas no próprio head (71m37s push-Windows, 61m49s PR-Windows, 49m07s push-Ubuntu). Ressalvas remanescentes: (1) marcação Ready + autorização do titular; (2) a ressalva de cobertura do corpo da PR (linha 36) está errada e merece correção textual — não de código; (3) 13 arquivos `tools/` de outra sessão estão sujos **na worktree do head**, não no head, e precisam de decisão antes de qualquer commit ali; (4) dois workflows (`temporal-pilot-ci`, `video-preview`) continuam sem nenhuma execução, então "CI verde" não cobre orquestração Temporal nem preview de vídeo.
- Nenhuma das duas é aprovada para **publicação de campanha** — fora do escopo.

## K — Sequência de integração (preparada, não executada)

Ordem recomendada: **#40 → #41** (confirmada pela simulação F: a árvore final é a mesma, e a #41 só existe porque a #40 é sua ancestral).

K.0 (opcional, antes de qualquer merge) — aplicar o patch de whitespace na #40:
```bash
# exigir decisão do titular; a base da #41 nao contem este arquivo, entao nao ha colisao
git -C .workspace/worktrees/n001 status --short          # deve estar limpo antes
git -C .workspace/worktrees/n001 apply --check ../../.workspace/logs/i001/whitespace-guia-painel-pr40.patch
git -C .workspace/worktrees/n001 commit -am "docs(studio): remove a linha em branco final do guia do painel"
git -C .workspace/worktrees/n001 push origin HEAD:codex/nightly-consolidation-20261130
# depois: releitura obrigatoria dos checks do NOVO SHA antes de mesclar
```
Se optar por não aplicar: o warning de `git diff --check` permanece cosmético e pode ir junto na próxima PR de documentação.

1. `git fetch origin --prune` e capturar o estado anterior: `git rev-parse origin/main` (hoje `f07c1c9aceb3f9f453147dd854c47973b088ba50`), `git status --short --branch`, `git worktree list --porcelain`.
2. Verificação final da #40: `pull_request_read get_check_runs` + `/actions/runs?head_sha=577f63ab` — confirmar 8/8 e que ninguém moveu a branch (`head.sha` inalterado).
3. Autorização humana: titular marca #40 Ready e autoriza o merge por escrito.
4. Merge da #40 com **merge commit** (não squash — preserva a trilha `3235d838/a9b49a43/f07c1c9a`), via UI ou `gh pr merge 40 --merge`, **sem** delete-branch (a base da #41 é essa branch).
5. Verificar a main pós-merge: `git fetch`, `git rev-parse origin/main`, conferir se o merge disparou `local-render-validation` na main e aguardar a leitura dos jobs; registrar SHA do merge commit.
6. Reavaliar a #41: `pull_request_read get` → confirmar `base.sha` == novo `origin/main` e que `577f63ab..66ce21b` segue sendo o diff (agora "main..#41"); re-executar `git merge-tree --write-tree origin/main 66ce21b` e comparar com a árvore esperada `6a4a2ecc…`.
7. Verificar os checks aplicáveis da #41 no novo contexto: os 12 jobs já fecharam `success`; basta reler que nenhum gate re-disparou com a base movida e que nenhum check novo apareceu entre o merge da #40 e o da #41.
8. Autorização humana: titular marca #41 Ready e autoriza o merge.
9. Merge da #41 com merge commit; só então apagar `codex/nightly-consolidation-20261130` — se já não for apagada aqui, apagar a branch da #41 depois.
   - Alternativa se a branch da #40 tiver sido apagada no passo 4: antes do passo 9, re-target da #41 para `main` via REST (`base`) e releitura dos checks; a equivalência de árvore já está provada em F.
10. Verificar a main final: `git rev-parse origin/main`, `/actions/runs?head_sha=<novo main>` e leitura dos jobs de push; confirmar que o estado verde da pilha se reproduz na main.
11. Registrar os SHAs e resultados em `docs/contexto/ESTADO-ATUAL.md` / `HANDOFF.md` (na branch de trabalho, não na main por push direto) — um único commit documental, não um por resultado de CI.
12. Handoff para N-004 (`codex/n004-campaign-readiness` @ `a24ec849`) e para as pendências I-10..I-15; conferir que #43 continua intocada.

Rollback de qualquer passo: `git revert -m 1 <merge-sha>` na main (sem reescrever histórico). Nenhum `reset --hard`, nenhum force-push, nenhum `git clean`.

## L — Handoff

Próxima ação segura (nesta ordem): (1) decidir I-05 (aplicar ou não o patch de whitespace na #40, aceitando o custo de revalidação do novo SHA); (2) `git fetch origin --prune` + `git pull --ff-only` na estação que for integrar (I-08: main local 151 atrás); (3) conferir required checks da proteção da main na UI (I-09); (4) marcar #40 Ready e autorizar o merge; (5) executar K.1–K.5; (6) revalidar base/diff/checks da #41 antes do segundo merge; (7) opcional: corrigir a ressalva da linha 36 do corpo da #41 (I-06). Nada disso foi executado por esta operação.

CI: **nenhum check pendente** em `577f63ab` nem em `66ce21b`, nos eventos `pull_request` e `push`. A evidência está completa para decisão.

### Bloco de handoff (regra AGENTS.md)

- **Raiz usada (`git rev-parse --show-toplevel`):** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
- **Diretórios auxiliares criados nesta operação (todos sob a raiz):** `.workspace/worktrees/i001`, `.workspace/worktrees/i001-pr40`, `.workspace/logs/i001`, `.workspace/tmp/i001`
- **Arquivos permanentes adicionados ao Git:** nenhum. Nenhum commit, nenhum push, nenhuma branch remota alterada, nenhum estado Draft modificado.
- **Arquivos mantidos somente em `.workspace/`:** `.workspace/logs/i001/evidencias.md`, `.workspace/logs/i001/RELATORIO-I001-FINAL.md`, `.workspace/logs/i001/whitespace-guia-painel-pr40.patch`, `.workspace/tmp/i001/{final_checks.mjs,runs_by_event.mjs,wt_inventory.py,wait_render.sh,diff.txt,n003_dirty.txt,pr40_files.txt,pr41_files.txt,run-46890133233.json,run-46895505494.json}`
- **Worktrees criadas:** 2 (`i001` detached em `66ce21b`, `i001-pr40` detached em `577f63ab` com o patch aplicado somente na árvore de trabalho). **Worktrees removidas: 0** — I-001 §3 proíbe apagar worktrees; total segue 14, todas sob `.workspace/worktrees/`.
- **Ferramentas portáteis usadas:** nenhuma instalada ou baixada (Node 24.22.1, Python 3.15 e Git já presentes no sistema).
- **Temporários removidos:** nenhum, para preservar a trilha de evidência da auditoria; nada foi escrito fora de `.workspace/`.
- **Trabalho de terceiros preservado:** `n003` 13 arquivos modificados (+283/−71) intactos; `hf004` 3 (+122/−162); `ns001-v291` 3 não rastreados; checkout principal `M tools/render_local.py` (+7/−1) e 9 não rastreados — nenhum staging, commit, stash, clean ou reset foi executado.
- **Exceção declarada (harness, não projeto):** o Qoder Desktop grava saída de tarefas de fundo e anexos em `%LOCALAPPDATA%\Temp\qoder-cli\...` e `C:\Users\Usuario\.qoder\tmp\...`. Esses caminhos são do aplicativo, contêm o PROMPT MASTER anexado e o log do monitor `b6drdjbd7`, e não foram usados como área de trabalho do projeto; a cópia canônica das evidências está em `.workspace/`.
- **`git status --short --branch` final (checkout principal):**
  ```
  ## main...origin/main [behind 151]
   M tools/render_local.py
  ?? .qoder/
  ?? 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/
  ?? 04-legendas/ns001_roteiro_001_v21_studio_bella.srt
  ?? 04-legendas/ns001_roteiro_001_v21_studio_bella_narracao.txt
  ?? 04-legendas/ns001_roteiro_001_v2_studio_bella.srt
  ?? 04-legendas/ns001_roteiro_001_v2_studio_bella_narracao.txt
  ?? skills-lock.json
  ```
- **Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.**

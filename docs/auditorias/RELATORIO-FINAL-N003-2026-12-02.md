# Relatório final N-003 — Consolidação e preparação operacional (02/12/2026)

Missão: **N-003 — Consolidação e Preparação Operacional**. Branch de trabalho:
`codex/n003-operational-readiness`, empilhada sobre a head da PR #40 (`577f63ab`). Head desta
operação: `6e8c125`. Executada em worktree isolada sob `<RAIZ>/.workspace/worktrees/n003`, em
Windows, sem API paga, sem publicação, sem merge e sem push na `main`.

Escopo do documento: fechar o que foi **medido** nesta missão, separando fato de produto,
estado de estação e decisão humana. Cada número abaixo tem um comando e um arquivo de evidência
em `<RAIZ>/.workspace/logs/n003/` (fora do Git por regra). Onde algo não foi verificado, está
escrito como não verificado — não como aprovado.

Fontes detalhadas (versionadas):
[AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md](AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md),
[AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md](AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md),
[AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md](AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md),
[AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md](AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md),
[AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md](AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md),
[NS-001-PRONTIDAO-COMERCIAL.md](NS-001-PRONTIDAO-COMERCIAL.md),
[PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md](PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md).

---

## A — Resumo executivo

A N-003 não acrescentou funcionalidade. Ela **fechou** trabalho aberto e **quebrou** quatro
falsos verdes que faziam o projeto parecer mais pronto do que estava.

1. **Dez commits, 30 arquivos, +1.895 / −64** sobre `577f63ab` (`git diff --shortstat
   577f63ab..HEAD`). Cinco commits de código/teste, cinco documentais.
2. **Cinco defeitos de layout reais** do Video Studio foram medidos em Chromium e corrigidos, e o
   gate de navegador passou a **detectar** essa classe de defeito (matriz 7 larguras × 3 abas,
   ocorrências agregadas em vez de abortar na primeira).
3. **Três "verdes por omissão" documentados e um deles travado por teste**: o gate de exemplos do
   Studio **sintetiza** a mídia que deveria atestar; o `release_audit` não media a faixa de áudio
   do arquivo entregue; o `publish_bundler verify` devolve `ok: true` com `checkedCount: 0`.
4. **Um defeito introduzido pela própria pilha foi encontrado e corrigido**: o
   `timeout-minutes: 45` aplicado em `3002bca` era **menor que a duração medida do job que ele
   protegia**, e por isso **cancelou** o gate de render nos heads `ebc07da` e `86157c5`. Virou 90
   em `6e8c125`, com piso travado por `tools/tests/test_ci_workflows.py`.
5. **Tier pesado verde na estação**: `--render` fechou com 365 testes, 0 falhas, 0 erros,
   2 ignorados, 2.596,4 s, `ok: true` (`CP-07l-render-86157c5.json`). A falha que havia no tier
   era acoplamento do teste ao estado da estação, não do produto — corrigido em `86157c5` com a
   asserção **reforçada**, não relaxada.
6. **Nenhuma campanha foi homologada, publicada ou agendada.** O bloqueio da v1 comercial não é
   técnico: é a PR #40 (decisão de merge), a NS-001 (destino/CTA e conteúdo da landing) e as
   mídias órfãs/licenças (higiene e jurídico).

Veredito técnico: o **pipeline audiovisual está verificável de ponta a ponta nesta estação**
(planejamento → HyperFrames → FFmpeg mudo → SRT → entrega → gates), com lacunas conhecidas e
listadas. O que falta para a "primeira versão operacional" é, em maioria esmagadora, **decisão do
titular**, não código.

---

## B — Estado do GitHub (lido na API, não de memória)

| Objeto | Valor |
| --- | --- |
| Repositório | `Jonatasbottaro/marcasalao-marketing` (público) |
| `main` | CI do push `f07c1c9a` confirmada verde na CP-01 (4/4) |
| PR #40 | `open`, **`draft: true`**, base `main`, head `codex/nightly-consolidation-20261130` @ `577f63a`, `mergeable: true`, `mergeable_state: clean` |
| Branch da missão | `codex/n003-operational-readiness`; head técnica **`6e8c125`**, head publicada **documental** a partir dela (`1e03673` + os commits deste fechamento) — nivelada com `origin`, sem push na `main` |
| Base da pilha | a branch da PR #40 — a N-003 **depende** da #40 |
| PRs abertas neste repositório | #40 (draft), #39 (ready, dependabot vite), #35 (draft), #34 (draft), #31 (draft), #30 (ready, dependabot astryx), #1 (draft) |
| PR da N-003 | **ainda não criada** — o formulário ficou preparado e depende do Submit do titular (§S) |

Checks por SHA, consultados pela rota REST `GET /repos/<dono>/<repo>/commits/<sha>/check-runs`
(sem credencial, repositório público), em `checks-by-sha.json` e `checks-annotations.json`:

| SHA | evento | resultado |
| --- | --- | --- |
| `577f63ab` | push e pull_request | **8/8 `success`** — render Windows 69m50s (push) e 70m29s (pull_request), sem teto declarado |
| `ebc07da` | push | 7 `success` + render Windows **`cancelled`** (45m13s) |
| `86157c5` | push | render Ubuntu **`cancelled`** (45m17s) e Windows **`cancelled`** (45m13s) |
| `6e8c125` | push | **ambos `success`** — Ubuntu 40m21s, Windows 58m18s (teto de 90 min) |

Consequência operacional: **o head técnico `6e8c125` tem o gate de render verde nos dois sistemas,
mas nenhum CI verde é declarado para o head publicado da pilha** — os commits documentais seguintes
e todos os eventos `pull_request` seguiam sem conclusão na última medição. A anotação literal
do cancelamento ("The job has exceeded the maximum execution time of 45m0s") está transcrita em
[CI-E-PRS.md](../governanca/CI-E-PRS.md) §7.10. Também fica registrado que a ausência de checks
HyperFrames em push de branch **não é falha**: o workflow não tem gatilho `push`, e o array
`pull_requests` do check-run **não** discrimina evento — as duas suítes de `577f63ab` apontavam
para a #40.

**Lacuna de cobertura de push nos dois últimos commits (medida nesta janela).** Para `86157c5` e
`6e8c125` existe **um único** workflow run, o de render (`6e8c125` = run `46873317521`, `push`, **ambos os jobs `success`**), enquanto `ebc07da` teve três
(`Validar render local de prova`,
`Validar interface Astryx do Video Studio` e `Validar contratos da platform`, estes dois
`success`). Não é instabilidade: os filtros `on.push.paths` são estreitos —
`platform-validation.yml` casa apenas `platform/**` e o próprio arquivo, `studio-frontend-ci.yml`
uma lista de arquivos do Studio, e **`hyperframes-validation.yml` não declara `push` nenhum**. O
push de `ebc07da` carregava junto os commits que tocaram esses caminhos; os dois seguintes foram
pushes de commit único em `tools/tests/**` e `.github/**`. Portanto: **não há evidência CI
(hiperframes, Astryx ou contratos de plataforma) para os dois últimos commits**, e os equivalentes
`pull_request` só passarão a existir depois do Submit da PR — outro motivo para não tratar esta
pilha como "CI validado" antes dessa leitura.

**Estado da leitura no fechamento (medição de 12:54Z–12:58Z).** A janela que havia esgotado a cota
REST não autenticada foi reaberta e a lacuna fechada com leituras pontuais. Para `6e8c125`, os
**dois** jobs do run `46873317521` terminaram `success`: Ubuntu `11:39:18Z → 12:19:39Z` (40m21s) e
Windows `11:39:18Z → 12:37:36Z` (58m18s). O teto de 90 min foi confirmado pela duração real do job
que os 45 min cancelavam em `ebc07da` e `86157c5` — a correção está validada em CI, nos dois
sistemas. Para cada um dos cinco commits só-documentais (`1e03673`, `07ff395`, `ccc91cd`, `44e140b`,
`b685e37`) existem **dois runs de `push` do gate de render**, um por sistema, todos `in_progress` na
leitura: `docs/**` casa com o filtro de caminhos e o gate dispara de fato, o que a janela anterior
só podia esperar. Isso **não** é CI verde da pilha: os runs documentais não concluíram, o head
final ganhou mais um commit documental com dois runs em aberto, e nenhum check `pull_request` existe
antes do Submit. O achado novo para a governança é o **custo medido**: cinco edições de texto
consumiram dez jobs de render de ~40–60 min, evidência operacional para a decisão (do titular) de
retirar `docs/**` do filtro de `push` do gate caro.


---

## C — Integração da PR #40 e dependências

Parecer versionado: **APROVAR COM RESSALVAS**
([PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md](PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md) §8),
revalidado nesta estação contra a API: 8/8 checks no SHA exato da head, base em dia com a `main`,
`mergeable_state: clean`, conteúdo predominantemente documental (21 de 28 arquivos) e os 7
arquivos de `tools/` com teste próprio.

A ressalva é de **escopo**: a #40 prepara o projeto para uma v1 verificável, mas não torna
nenhuma campanha publicável. O que a #40 **não** resolve (§7 do parecer): P0 comercial da NS-001,
campanha alguma homologada, A-09, `failureCode: null` do `produce_video`, `REQUIRE_RENDER`,
oito mídias órfãs e `renderers/hyperframes/node_modules` ausente nesta estação.

Dependência da pilha: `main` ← `577f63ab` (#40) ← `6e8c125` (N-003). Integrar a N-003 isoladamente
não é possível sem decidir antes a #40 — a PR da N-003 foi aberta **contra a branch da #40**, e não
contra a `main`, exatamente para não esconder isso. Nada nesta missão mudou o estado Draft da #40,
fez merge, reboteou ou force-pusheu.

---

## D — Arquitetura

O mapa de módulos e os três motores de render convivendo (HyperFrames, `build_video`/FFmpeg,
caminho legado com legenda queimada) foram inventariados em N-001
([AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md](AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md))
e não foram alterados pela N-003. O que a N-003 acrescentou à arquitetura foi **contração de
vocabulário**, não topologia:

- A partição de tiers em `tools/run_tests.py` é contrato explícito e travado por teste
  (`test_run_tests.py:481`): com `test_ci_workflows` (N-003), **smoke 29 / fast 33 / render 24**,
  união 57. Smoke é derivado de fast menos os 4 módulos pesados de contrato, então não pode
  divergir por edição manual.
- O `timeout-minutes` deixou de ser um número arbitrário igual em todos os workflows: virou
  invariant por job, com piso testado contra a duração medida (§E, §O).
- A validação de contratos passou a declarar seu próprio limite: os schemas versionados só podem
  usar o vocabulário que o interpretador Python executa (§H).

Nenhuma duplicação apontada em N-001 foi removida nesta janela; as que tinham correção segura e
localizada foram tratadas como bug (layout do Studio), não como refatoração.

---

## E — Correções aplicadas (bug → commit → arquivos → teste)

| # | Defeito | Commit | Arquivos | Cobertura de regressão |
| --- | --- | --- | --- | --- |
| 1 | Duplo contêiner de rolagem cortando 16 px de cada lado das tabelas do Astryx | `e1944a9` | `tools/studio/frontend/src/components/WorksAndProjectsTab.jsx`, `tools/studio/frontend/src/styles/studio-astryx.css` | gate de navegador Etapa 10 |
| 2 | `#studio-tenant-bar` com `max-width: 360px` sangrando para fora do viewport em 320 px | `e1944a9` | `tools/video_studio.py` (CSS do shell) → `min(360px, calc(100vw - 24px))` | detector de ambos os lados, no gate |
| 3 | Checkbox com alvo de toque de 13 px (`input` herdando `min-width: 180px`) | `e1944a9` | `tools/studio/style.css` | asserção `smallTargets = 0` |
| 4 | Link de download do lote com alvo de 21 px | `e1944a9` | `tools/studio/frontend/src/styles/studio-astryx.css` | asserção `smallTargets = 0` |
| 5 | Pisos de grade em px fixos estourando `scrollWidth` (338 × 320) | `e1944a9` | `tools/studio/style.css` (4 regras), `studio-astryx.css` (1) | varredura das 7 larguras × 3 abas |
| 6 | Gate de navegador parava na 1ª ocorrência e **limpeza da fila** apontava para tabela inexistente | `59c3319` | `tools/tests/ci_studio_astryx_browser.py` | o próprio gate (`CP-04-gate-run3.log`) |
| 7 | Workflows sem teto de tempo; `video-preview.yml` sem `permissions:` | `3002bca` | 5 arquivos em `.github/workflows/` | `grep -H timeout-minutes` + contagem de blocos (6/6) |
| 8 | `tenant_validator` ignorava em silêncio palavras-chave fora do vocabulário implementado | `cb4f1c5` | `tools/tests/test_tenant_contracts.py::test_10` | prova de não-vacuidade: `$ref`/`anyOf` detectados, schema limpo → `[]` |
| 9 | `release_audit` atestava "sem áudio" lendo o **manifesto**, não o arquivo | `768cb2b` | `tools/release_audit.py`, `tools/tests/test_release_audit.py::test_07b` | teste sintético com ffprobe simulado (não depende de FFmpeg no CI) |
| 10 | `test_05_concurrent_edit_detection` lia a loja real da estação e falhava por estado | `86157c5` | `tools/tests/test_studio_templates.py` | asserção **escopada ao projeto** + reexecução dirigida; tier `--render` 0 falhas |
| 11 | `timeout-minutes: 45` **cancelava** o job de render, cuja duração medida é ~70 min | `6e8c125` | `.github/workflows/local-render-validation.yml` → 90 | `tools/tests/test_ci_workflows.py` (4 testes), com prova por isca: com 45 → `FAILED`, com 90 → `OK` |

Nenhum arquivo de teste foi enfraquecido e nenhum dado de teste foi alterado para ocultar
regressão. As duas asserções novas (itens 8 e 11) tiveram não-vacuidade demonstrada por execução.

Nota de contagem: o assunto de `e1944a9` diz "quatro defeitos" e o corpo enumera os quatro; os
**pisos de grade em px fixo** (item 5) entraram no mesmo commit como quinta correção, e são os
cinco pontos que a auditoria de responsividade descreve em §2.1–§2.5.

---

## F — Studio

- Loja do Video Studio é **por estação**, em `<RAIZ>/.workspace/studio/{works,templates,template-creations}`,
  derivada de `Studio.root`. É a causa do acoplamento corrigido em `86157c5` e do motivo pelo qual
  o gate de exemplos não prova nada fora da máquina onde os exemplos foram semeados.
- Gate de navegador (`tools/tests/ci_studio_astryx_browser.py`): fluxo funcional completo +
  **Etapa 10** com `RESPONSIVE_WIDTHS = (320, 360, 390, 430, 768, 1024, 1440)` nas três abas.
  Resultado literal: `Etapa 10: matriz ok em 7x3 combinacoes` e `0 excecoes JS`; em todas as
  combinações `docOverflow = false`, `offenders = 0`, `smallTargets = 0`.
- Rodadas do gate nesta missão: 1 ocorrência (item 3) → 2 ocorrências (itens 4 e 5) → **zero**.
  Nenhuma foi arquivada como "falha ambiental".
- O que **não** foi coberto: contraste de cor e navegação por teclado na matriz de larguras, o modo
  Vídeo legado em 320 px, e leitores de tela reais.
- Gate 7 do `release_check` (`publish_bundler.py verify --all`) devolve
  `{"ok": true, "autoPublish": false, "checkedCount": 0}`. **`checkedCount: 0` não é validação de
  um pacote real**: o domínio varre `.workspace/bundles/` da estação e o próprio código declara que
  estação sem bundles é `ok` (`tools/publish_bundler.py:594,632-635`). A cobertura de empacotamento
  vem de `test_publish_pack.py` (tier `--fast`) e do CI. O comportamento foi **mantido** por decisão
  desta janela; o que mudou foi a leitura registrada.

---

## G — HyperFrames

Medido nesta estação, com o motor real (`CP03-still-F10.png`, `CP03-draft.mp4`,
`CP-03-hf-mp4.log`, `CP-04-gate-run2.log`):

- Quadro estático F10 (HF-001): PNG 1080×1920, 52.456 bytes, SHA-256 `2d30f9be6571f569…`.
- MP4 de rascunho (`--quality draft`): H.264 1080×1920, **4,000 s**, 120 quadros, 135.260 bytes;
  `durationSeconds=4` contra `expectedDurationSeconds=4` (sem deriva).
- **`audioStreams=0`, `videoStreams=1`**, confirmado de forma independente por `ffprobe` — política
  MKT-VIDEO-002 (VIDEO CLEAN) satisfeita pelo motor, com narração em `narracao.txt` separada e sem
  legenda queimada.
- A hipótese de que o `postinstall` bloqueado do Puppeteer travaria o render foi **refutada por
  execução**: sem `PUPPETEER_EXECUTABLE_PATH` o quadro renderizou igual e
  `PUPPETEER_CACHE_DIR` (apontado para dentro da raiz) permaneceu vazio.
- Fila real (SQLite): `item-fbbeee9d20` completou de verdade `queued → running → completed`.
- Bloqueios de onboarding (§I/§J): `ASSET_MISSING` nos exemplos; a classificação é desigual entre
  motores — o adaptador HF devolve `failureCode: ASSET_MISSING`, o `produce_video.py` devolve texto
  livre com `failureCode: null` e `errors: []`.

---

## H — Contratos e schemas

Inventário medido: **19 schemas** versionados (17 em `platform/schemas/`, 2 em `schemas/`),
**5 tenants** válidos com 0 erros, **Ajv 8.20.0 apenas como devDependency** (0 importações em
`platform/src`), 17 de 17 schemas de `platform/schemas` exercitados por teste, 28 arquivos de teste
com motor Ajv ou linguagem de paridade.

As três camadas: Python (`tenant_validator`, lê **só** `brand-kit` e `guardrails`), TypeScript de
runtime (validação **manuscrita**, com `failureCode` próprio, **não lê** `.schema.json`) e
TypeScript de teste (Ajv sobre os schemas). Dois fatos que a leitura apressada esconde: o lado
Python **não revalida** o VideoRequest (só compara `schemaVersion` → `SCHEMA_VERSION_UNSUPPORTED`),
e os schemas **não são carregados em tempo de execução em lugar nenhum** — a equivalência
schema × validador é garantida por teste.

Paridade verificada, não presumida: `platform/tests/contracts/video-request-schema.test.ts:44,88` e
`structural-parity.test.ts:2-5`, com volume mínimo de corpus (≥10 válidos e ≥20 inválidos de
manifesto, ≥15 e ≥60 de composição).

Correção da N-003 (item 8 da §E): `test_10_root_schemas_stay_within_the_interpreted_keyword_subset`
trava os schemas de raiz ao vocabulário que o interpretador executa. Consequência prática: os 17
schemas de `platform/schemas` **não são reutilizáveis** do lado Python enquanto `$ref`/`definitions`
não forem resolvidos. A-09 (paridade **Python** × Ajv) segue aberto.

---

## I — Portabilidade

- Toda a operação viveu sob `<RAIZ>` (a raiz real desta estação), com worktree em
  `<RAIZ>/.workspace/worktrees/n003`, evidências em `<RAIZ>/.workspace/logs/n003/` e FFmpeg
  portátil em `<RAIZ>/.workspace/tools/ffmpeg`. Documento algum desta missão fixa caminho absoluto
  de máquina: onde o conceito é "a raiz", está escrito `<RAIZ>`.
- **Violação estrutural encontrada e não decidida:** `git ls-files .workspace` devolve **19
  arquivos versionados dentro de `.workspace/`** (2.261 linhas), todos em `.workspace/devlogs/`.
  Isso contradiz a regra permanente do AGENTS.md (`.workspace/` é local e não sincroniza), e
  `docs/README.md:132` ainda apresenta o diretório como histórico. Duas saídas consistentes
  (mover para `docs/historico/devlogs/` ou deixar de rastrear); **exige decisão do titular**.
- Invariantes conferidos: **0** arquivos `.mp4`/`.wav` rastreados.
- Ambiente desta estação: Python 3.15.2 (CI declara 3.12) e Node v26.13.1 (fora do `engines`
  `>=22.12.0 <25.0.0` de `orchestration/temporal`, `platform` e `tools/studio/frontend`). Advisory,
  não bloqueio local — mas é diferença entre a estação e o runner.
- `renderers/hyperframes/node_modules` ausente nesta estação (advisory; o render funcionou).

---

## J — Onboarding

- `check_readiness` → `ready=True`, `frontendBuild.ok=True` (manifesto Vite presente), com
  advisories listados (Python, Node, `node_modules` do HyperFrames).
- **O bloqueio duro de uma estação nova é a mídia dos exemplos**: os seis pedidos versionados em
  `tools/produce/examples/*.video-request.json` apontam `media[].path` para
  `.workspace/tmp/...`, que nunca sincroniza. Reproduzido em clone de trabalho: adaptador HF →
  `failureCode: ASSET_MISSING`; `produce_video.py` → status `partial`, exit **1**. O repositório tem
  308 arquivos de mídia versionados, inclusive artes do Marca Salão, e **nenhum exemplo aponta para
  eles**.
- O gate de exemplos **dá verde falso**: `tools/video_studio.py:740-745` chama
  `campaign_proof.cmd_prepare`, que sintetiza a mídia ausente (`tools/campaign_proof.py:338`,
  `write_scene_png`). Um verificador que conserta o estado que atesta não pode provar que o estado
  está bom — os três pedidos testados retornaram `ok=True` no prepare no mesmo instante em que o
  caminho de produção falhava, e os PNGs faltantes apareceram em disco.
- Decisão de onboarding pendente do titular: onde vive a mídia dos exemplos (versionar / referenciar
  mídia já versionada / declarar os exemplos não reproduzíveis), e se o gate para de sintetizar.

---

## K — Multimarca

- Cinco tenants ativos (`clinica-vital`, `estudio-flow`, `marca-salao`, `meu-salao`,
  `multitrack-hub`), todos com `brand-kit.json` + `guardrails.json` validados contra schema real;
  os contratos clínicos restritos exercitados em memória (`test_08`) **e** em disco (`test_09`).
- Calendário: 14 campanhas, 56 slots, 5 tenants, com asserções de **igualdade**
  (`test_campaign_calendar.py`).
- O compilador de VideoRequest é deliberadamente agnóstico de marca
  (`platform/src/compile-video-request.ts:11-13`); a marca entra por `brand-kit`/`guardrails` e pelo
  manifesto do projeto.
- `tools/video_studio.py:96-109` (`TENANT_EXAMPLES`) é o ponto onde multimarca e onboarding se
  encontram — e onde está o bloqueio de §J.

---

## L — Campanhas (NS-001 e piloto técnico)

**NS-001 (A-03) — P0 comercial, re-verificado na API às 01:25Z desta sessão:**
PR [#74 do `Salao02`](https://github.com/Jonatasbottaro/Salao02/pull/74) `open`, **`draft: true`**,
head `41dd4a08`, base `main` @ `91bb5e0c` (branch em dia, sem rebase), `mergeable_state: clean`,
16 commits / 78 arquivos / +4.743 / −461, **0 check-runs** na head (commit documental com
`[skip actions]`), sem movimento desde 26/11 22:53Z. `/conheca-a-agenda` continua 404 em produção.
A landing servida tem 20 ocorrências de "Meu Salão" e 0 de "Marca Salão" (decisão B2), e as claims
"5.000+ salões ativos" / "100 mil agendamentos/mês" / `contato@melhorsalao.com.br` seguem no ar
(M1/M3). Os três commits recentes da `main` do `Salao02` também terminam com `[skip actions]`, então
"merge limpo" ali **não** significa "CI validada no SHA de destino".

**Piloto técnico:** o que existe de vídeo gerado nesta estação é prova de motor (HF-001 draft,
4 s), não campanha. Os pilotos versionados (`test_r002_pilot`, `test_ns002_pilot`) correm nos tiers
`--fast`/`--render` e passaram. **Nenhum vídeo de demonstração/teste deve ser apresentado como
campanha final aprovada**, e nenhuma peça foi publicada ou agendada.

---

## M — Segurança

- Escopos de permissão: **6/6 workflows** com bloco `permissions:` explícito; o único acréscimo de
  escrita foi `actions: write` em `video-preview.yml`, mínimo real do job (upload de artefato).
- **Cadeia de suprimentos é a maior superfície aberta**: **21 chamadas `uses:` por tag mutável, 0
  pinadas por SHA** — `actions/checkout@v4` 6×, `actions/setup-node@v4` 5×,
  `FedericoCarboni/setup-ffmpeg@v2` 4×, `actions/upload-artifact@v4` 3×, `actions/setup-python@v5`
  3×. Uma tag `@v4` resolve para commit diferente a cada lançamento: o gate pode executar código
  novo sem alteração rastreável no repositório. Pinar é decisão de manutenção do titular.
- `tools/bootstrap_ffmpeg.py` calcula o SHA-256 do download e o registra no manifesto, mas
  `_download` **nunca compara** o digest com valor pinado e `_verify_zip` confere só o CRC: protege
  contra corrupção local, não contra troca do binário na origem.
- Avisos do runner: a deprecação de Node 20 enumera exatamente as cinco famílias acima.
- Nada foi tocado: segredos, credenciais, branch protection (`enforce_admins` permanece conforme
  [CI-E-PRS.md](../governanca/CI-E-PRS.md)), cobrança ou banco de produção.
- Superfície local protegida por teste: rejeição de escape/absoluto/symlink no inventário do Studio
  (um dos skips estruturais do tier `--render` é exatamente esse caso, por `WinError 1314` —
  política de volume da estação, não defeito).

---

## N — Licenças e terceiros

O inventário é de N-001
([INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md](INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md))
e a N-003 **não reabriu** análise de dependências além dele. Permanecem **6 decisões do titular**,
sem nenhuma clarificação feita por esta missão:

- ativos vendorados que entram no frame renderizado (a licença que importa é a do pixel publicado);
- **Arial declarado × Arimo servido** (A-07) — normativa vs exceção humana explícita;
- árvores npm (build/runtime, não embutidas na mídia) vs binários portáteis fora do Git;
- `vtake-skills` e componentes LGPL/MPL sem parecer;
- o ferramental de agente versionado no repositório (EGM está versionado em
  `.agents/plugins/egm/`, verificado por `tools/verify_egm_install.py`);
- pinagem de ações por SHA (também item de licenciamento de cadeia de suprimentos).

---

## O — QA: o que foi executado nesta estação

| Comando | Resultado literal | Evidência |
| --- | --- | --- |
| `python tools/run_tests.py --smoke --json` | 29 módulos, total **443**, passed **442**, failed 0, errors 0, skipped 1, 123,403 s, **`ok: true`** | `CP-07m-smoke-after-ci-test.json` |
| `python tools/run_tests.py --fast --json` (head `86157c5`) | 32 módulos, total **508**, passed **507**, failed 0, errors 0, skipped 1, 459,182 s, **`ok: true`** | `CP-07k-fast-after-test05-fix.json` |
| `python tools/run_tests.py --fast --json` (head **`6e8c125`**) | **33** módulos, total **512**, passed **511**, failed **0**, errors **0**, skipped **1**, 346,952 s, **`ok: true`**; `Ran 512 tests in 346.135s` / `OK (skipped=1)`; `archivesGuard` `filesBefore 0, restored [], discarded []` | `CP-07o-fast-6e8c125.json` |
| `python tools/run_tests.py --render --json` (head `86157c5`) | 24 módulos, total **365**, passed **363**, failed **0**, errors 0, skipped **2**, 2.596,383 s, **`ok: true`**; `Ran 365 tests in 2595.509s` / `OK (skipped=2)`; `archivesGuard` `filesBefore 0, restored [], discarded []` | `CP-07l-render-86157c5.json` |
| `python -m unittest discover -s tests/e2e -v` | `Ran 5 tests in 34.304s` / `OK` | `CP-07f-e2e.txt` |
| `python tools/tenant_validator.py --all --json` | 5 tenants, 0 erros | `CP-07j-tenants.json` |
| `python tools/workspace_doctor.py --check --json` | `ok: false` — 8 erros / 86 avisos; `archives fail` (8 × `MIDIA_ORFA` + 84 × `MIDIA_AUSENTE`), `worktrees warn`, `tmp ok`, `ffmpeg ok` | `CP-07g-workspace-doctor.json` |
| `python tools/release_audit.py --strict --json` | `ok: false` — 6 domínios `ok`, 1 `warn`, 1 `fail`; 14 campanhas com `deliveriesFailed: 0`, `packagesFailed: 0`, `derivativesFailed: 0`; **`entregas_video = ok`**; falha só em `higiene_git` (`MIDIA_ORFA`) | `CP-07h-release-audit.json` |
| `python tools/release_check.py --skip-ts --json` | **`ok: false`** — 4 de 9 gates; aborta no 5º (`workspace_doctor`) e não executa 6–9 | `CP-07e-release-check-final.json` |
| `python tools/publish_bundler.py verify --all --json` | `{"ok": true, "autoPublish": false, "checkedCount": 0}` — **verde vazio**, ver §F | `CP-07i-bundling.json` |
| gate de navegador do Studio | matriz 7×3 ok, 0 exceções JS | `CP-04-gate-run3.log` |
| `python tools/verify_egm_install.py` | instalado, verificado | `CP-07j-egm.txt` |

Quatro leituras que esses números sustentam:

1. **O `release_check` continua vermelho nesta estação, e isso não é regressão da N-003.** O
   `workspace_doctor` é escopado à estação (`mainRoot` = a raiz principal), e os 8 erros vêm de
   `.workspace/archives/operacao-resultado-23/...` — pasta que o checkout da missão não versiona nem
   altera. Sem autorização para mexer nas mídias órfãs (a missão proíbe), a cadeia não pode fechar
   verde aqui. Por isso os gates 6–9 foram executados individualmente.
2. **A contagem de testes não é contrato; a de módulos é.** 490 → 506 → 508 no mesmo conjunto de 32
   módulos, porque `test_publish_pack.py:144` soma `subTest` sobre pacotes encontrados em disco.
   Comparar totais entre estação limpa e suja gera falso alarme. A série fecha em **512 com 33
   módulos** no head `6e8c125`: os 4 casos a mais são exatamente os 4 invariantes de
   `test_ci_workflows.py`, não teste de produto novo.
3. **A suíte de render não cobre o `6e8c125` no tier pesado.** `6e8c125` muda só CI e testes; os 4
   arquivos que diferem de `86157c5` não pertencem ao tier `--render`. Reexecutar o tier por 45
   minutos para cobrir um teste de workflow seria gastar a janela sem ganhar evidência proporcional —
   a cobertura do `6e8c125` é **`--fast` reexecutado no próprio head (verde, 33/512/511/0/0/1)** +
   `--smoke` (verde, com o módulo novo) + o job de CI em execução. Registrado como limite, não como
   aprovado: o tier pesado continua com o número medido em `86157c5`.
4. **Os 2 skips do tier `--render` estão atribuídos por nome, com o motivo literal.** O runner
   reporta `skipped` como contagem (`_worker` só faz `len(result.skipped)`), então a atribuição veio
   de reexecução dirigida (`Ran 88 tests in 833.469s` / `OK (skipped=1)` em
   `CP-07n-skip-attribution2.err`) mais da varredura dos guards de decorador dos 24 módulos:

   | Skip | Origem | Motivo literal |
   | --- | --- | --- |
   | 1 | `test_video_studio.StudioNativeProjectTest.test_inventory_rejects_escape_absolute_and_symlink` | `symlink indisponivel nesta estacao: [WinError 1314]` — estado da estação |
   | 2 | `test_factory_cli.FactoryCliTest.test_02_render_filtered_by_tenant_and_campaign_writes_report` | `ffmpeg/ffprobe indisponiveis nesta estacao; render binario nao executavel` — guard **só de `PATH`**, sem o fallback para o FFmpeg portátil que `test_render_local.py:55` e `test_editorial_compose_render.py:48` têm |

   O segundo não é ausência de ferramenta (o binário portátil existe e os módulos vizinhos o
   encontram): é assimetria de guard entre testes. **Não equalizado nesta janela** porque a
   equalização faria o tier executar render binário onde hoje não executa — muda a cobertura e o
   tempo do gate, e a evidência desta seção deixaria de valer sem reexecução do tier. Virou
   pendência técnica nº 9 em [PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md); a proposta de
   tornar isso automático (`skipReasons: [{case, reason}]` no payload) continua no item 8.

5. **A worktree teve co-tenância no fechamento.** Entre 09:11 e 09:14 (UTC−3) outra sessão alterou,
   **sem commitar**, `tools/editorial_qa.py`, `tools/factory_cli.py`, `tools/preset_runner.py`,
   `tools/publish_pack.py`, `tools/release_audit.py`, `tools/tenant_validator.py` e cinco
   `tools/tests/*` nesta mesma worktree — trabalho de semântica de faixa de áudio, **fora desta
   missão**, preservado intacto: nada dessas edições foi staged, commitado, revertido ou sobrescrito
   por esta sessão, e o commit de fechamento leva **só** os 8 arquivos de `docs/` (conferido em
   `git show --stat`). As contagens mostram que os tiers mediram a árvore versionada: `--fast`
   fechou **512 = 508 + 4** (os 4 invariantes de `test_ci_workflows`) às 09:06, **antes** das
   edições alheias, e `--smoke` **443**, idêntico ao valor medido antes delas — os casos que a outra
   sessão estava escrevendo (`test_04b`/`test_04c` de `test_editorial_qa`, `test_03b` de
   `test_factory_cli`) **não** entraram em nenhum dos dois totais. Mesmo assim, o `--smoke` rodou em
   janela sobreposta à escrita de `tools/**`, então **reconfirmar os dois tiers leves numa árvore
   limpa é verificação devida** (pendência **9b**), não favor.

### O.1 — Revalidação em árvore limpa (a pendência 9b, encerrada aqui)

A reconfirmacão rodou em worktree `detached` só com o que está commitado, fora da worktree
co-tenantada: `<RAIZ>/.workspace/worktrees/n003-clean` em `5eb105c6`, `git status --short` vazio
antes e depois, `TMPDIR` dentro de `<RAIZ>/.workspace/tmp/`. Os 13 arquivos `tools/**` da outra
sessão **não entraram nessa árvore** — ela só contém o head publicado.

| Suíte | Executados | Aprovados | Falhas | Skips | Evidência |
| --- | --- | --- | --- | --- | --- |
| `run_tests.py --smoke --json` | 443 | **442** | **0** | 1 | `clean-smoke.out` — `ok: true`, 89,508 s |
| `run_tests.py --fast --json` | 496 | 489 | 0 falhas / **5 erros** | 2 | `clean-fast.out` — `ok: false`, 212,945 s |
| `python -m unittest discover -s tools/tests -p test_ci_workflows.py` | 4 | 4 | 0 | 0 | `clean-ciworkflows.out` — `Ran 4 tests in 0.010s` / `OK` |
| `python -m unittest discover -s tests/e2e -v` | 5 | 5 | 0 | 0 | `clean-e2e.err` — `Ran 5 tests in 38.079s` / `OK` |
| `release_audit.py --strict --json` | 8 domínios | 6 `ok` + 1 `warn` | 1 `fail` (`higiene_git`) | — | `clean-audit.out` — 8 erros / 84 avisos |
| `publish_bundler.py verify --all --json` | — | `ok: true`, `checkedCount: 0` | 0 | — | `clean-bundler.out` — verde vazio, ver §F |
| `workspace_doctor.py --check --json` | — | `ok: false` | 8 erros | — | `clean-doctor.out` — 8 `MIDIA_ORFA`, 84 `MIDIA_AUSENTE`, 1 `WORKTREE_ORFA` |
| `tenant_validator.py --all --json` | 5 tenants | 5 válidos | 0 | — | `clean-tenants.out` — `ok: true` |

Quatro leituras dessa revalidação:

1. **Os 5 erros do `--fast` são ambiente, não produto.** Origem literal idêntica nos cinco casos
   (`test_studio_connections` 02, 03, 05, 06 e 07): `RuntimeError: build da platform ausente;
   execute npm run build em platform/`, em `tools/video_studio.py:1423` via `create_project`. Uma
   worktree de validação é só Git: não tem `platform/` compilado nem `node_modules`. No checkout
   co-tenantado, onde o build existe, o mesmo módulo correu verde — os 33 módulos dos dois runs são
   **idênticos por nome** (`test_studio_connections` presente em ambos) e o `--fast` de `6e8c125`
   fechou 512/511/0 falhas/0 erros. Não executei `npm run build` ali de propósito: instalar
   dependências na árvore de validação mudaria o que a evidência representa e abriria uma frente
   fora do fechamento.
2. **A contagem menor é o mesmo efeito já documentado (leitura 2 acima), agora medido.** 33 módulos
   nos dois runs, 512 → 496 casos. Por coleta direta: `test_publish_pack` 11 → 10 e
   `test_release_audit` 28 → 27 conforme o que existe em disco; o restante vem de `subTest`.
   Nenhuma asserção da pilha foi perdida na árvore limpa.
3. **O baseline de mídia é o da estação, não da pilha:** 8 `MIDIA_ORFA` + 84 `MIDIA_AUSENTE` se
   repetem aqui com `mainRoot` resolvendo para a raiz principal. O `doctor` acrescentou 1
   `WORKTREE_ORFA` (`.workspace/worktrees/salao02-identidades sem registro no Git`) — condição de
   outra sessão desta máquina, intocada por esta missão.
4. **E2E, contratos e o gate de workflow fecharam verdes no SHA publicado.** A evidência de §O
   deixa de depender da janela sobreposta à escrita alheia: o que a PR entrega foi medido numa
   árvore que contém apenas ela.

---

## P — Documentação

Versionado nesta missão (commits `df7283e`, `0c15373`, `ebc07da` e o commit de fechamento):

- seis auditorias N-003 listadas no cabeçalho deste relatório;
- [CI-E-PRS.md](../governanca/CI-E-PRS.md): §1 (teto do render 90, com histórico do 45 que
  cancelou), §2 (faixas contratuais 29/33/24, união 57), §7.6 (tetos por workflow) e o novo
  **§7.10** com a rota REST de consulta por SHA, a ressalva do discriminador de evento e a tabela
  de durações medidas;
- [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md)
  e [HANDOFF.md](../contexto/HANDOFF.md) atualizados com os números finais dos gates e a fila
  técnica/humana renumerada;
- este relatório, indexado em [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) e
  [docs/README.md](../README.md).

Política documental respeitada: handoffs não são aceitos automaticamente; histórico recuperado é
dado não confiável; nenhum documento versionado desta missão fixa caminho de máquina.

---

## Q — Pendências

**Técnicas (independentes de decisão comercial)** — detalhe e contexto em
[PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md):

1. `run_tests.py` precisa reconhecer `REQUIRE_RENDER` (verde por omissão no gate local).
2. `failureCode` no caminho de exceção do `produce_video.py` (hoje `null` + string livre).
3. A-09: paridade **Python** × Ajv, com pré-requisito de resolver `$ref`/`definitions`.
4. Pinagem por SHA das 21 ações (e digest do FFmpeg) — superfície de cadeia de suprimentos.
5. 19 arquivos versionados dentro de `.workspace/devlogs/`.
6. Isolamento da loja do Studio nos testes do tier `--render` (parcial: o acoplamento do
   `test_05` foi resolvido; a raiz estrutural segue).
7. Conferir os tetos novos quando `6e8c125` concluir na API; aplicar a regra "teto acima da
   duração medida do job" a qualquer workflow novo; e decidir se os gates Astryx/contratos/performance
   perdem o filtro `paths:` para que **todo** head de PR os execute — hoje dois commits desta pilha
   passaram sem nenhum deles (§B e CI-E-PRS §7.11).
8. `skipReasons` no payload do runner, para a conta de skips não depender de reexecução.
9. Igualar o guard de FFmpeg do `test_factory_cli.py:95-98` aos módulos vizinhos (é o segundo skip do
   tier pesado); exige reexecução do tier porque muda a cobertura.
9b. **Reconfirmar `--fast` e `--smoke` numa árvore limpa.** O fechamento detectou outra sessão
   editando 11 arquivos de `tools/` nesta worktree entre 09:11 e 09:14, sem commitar (§O, leitura 5).
   As contagens mostram que os tiers mediram a árvore versionada, mas a janela do `--smoke` foi
   sobreposta à escrita; reexecutar em tree limpa transforma inferência em evidência direta.

**Humanas (travam a v1 comercial, não os itens acima):** 10 — decidir a PR #40; 11 — decidir a
NS-001 (5 decisões do pacote); 12 — homologar a primeira campanha ponta a ponta; 13 — oito mídias
órfãs e as 6 decisões de licenciamento.

**Preservação (nada foi tocado):** as **8 mídias órfãs** permanecem como foram classificadas em
N-001, os 84 `MIDIA_AUSENTE` seguem intocados, os arquivos históricos das operações anteriores
(operacao-resultado-23/24/26 e afins) permanecem, e nenhuma worktree, branch ou conteúdo de outra
sessão foi removido, movido ou reescrito.

---

## R — Plano de homologação da primeira campanha Marca Salão real

O objetivo é uma campanha **verificada**, não a maior campanha. Nenhuma etapa abaixo foi executada,
e nenhuma delas está autorizada por este documento; publicar, agendar e aprovar editorialmente são
atos do titular.

1. **Congelar a base de produção.** Decidir a PR #40 (§Q-9). A campanha piloto roda sobre o que foi
   integrado, não sobre uma branch empilhada. Sem isso, o verde do piloto não pertence a nenhum
   commit navegável.
2. **Fechar o tier pesado no head final.** Executar `--render` (ou aceitar o job de CI do mesmo
   SHA) e conferir `ok: true` **no SHA publicado** — resultado de SHA anterior não aprova head novo.
3. **Resolver o caminho da mídia do pedido.** A peça piloto precisa apontar mídia versionada
   (`marcas/marcasalao/**`) em vez de `.workspace/tmp/`. Sem isso a campanha só existe na estação
   que a gerou.
4. **Executar o pipeline real com gate de vídeo.** `tools/produce_video.py` com o pedido da
   campanha → conferir no MP4 (não no manifesto): `audioStreams = 0`, duração batendo com o
   planejado, dimensões do perfil, SRT correspondente e `narracao.txt` separado em `04-legendas/`.
   Rodar `release_audit --strict` e ler o domínio `entregas_video` (hoje `ok`, zero problemas).
5. **QA audiovisual assistivo.** Um humano assiste à peça em 1080×1920 e em 4:5, confere
   legibilidade em 320–430 px, marca/rejeita. O motor prova geometria e mudez; não prova gosto nem
   veracidade de claim.
6. **Decisão editorial e de claims.** Antes de publicar: as claims da peça precisam de evidência
   própria — o mesmo problema que mantém M1/M3 da NS-001 no ar. Sem prova, remove-se.
7. **Destino da chamada.** Conferir o link real cadastrado (bio do Instagram / link da descrição do
   Facebook) e o destino `https://marcasalao.com.br`. Se a chamada apontar para uma página que
   depende do PR #74, esse PR precisa estar integrado e a URL respondendo 200 — ou a campanha usa a
   raiz (alternativa C do inventário de pipeline).
8. **Publicação assistida e rastreável.** Uma campanha, dois posts (Facebook + Instagram), com
   proveniência validada pelo guard versionado (`marcas/marcasalao/comfyui/marcasalao_media_guard.py`,
   `--prompt-id`/`--state`) antes do DRAFT; registrar IDs de campanha e de post no histórico da
   marca; conferir o post publicado nas redes em vez de presumir sincronização do Postiz.
9. **Medição.** Anotar a peça como referência recente (a regra das DUAS campanhas aprovadas mais
   recentes), e o `utm_report_importer` para fechar o ciclo pedido → publicação → métrica.

Critério de pronto: existir **uma** campanha cuja peça, texto, destino e publicação estejam
rastreáveis a um SHA e a um humano que aprovou — não um lote de peças bonitas sem procedência.

---

## S — Pull Request da N-003

| Campo | Valor |
| --- | --- |
| Tipo | PR **empilhada em Draft** |
| Base | `codex/nightly-consolidation-20261130` (a branch da PR #40) |
| Head | `codex/n003-operational-readiness` — a PR é criada **por branch**, então o Submit pega o último SHA publicado desta branch. Pilha lida com `git log --oneline 577f63ab..HEAD` e `git diff --shortstat 577f63ab..HEAD`; o número exato publicado fica no corpo da PR |
| Conteúdo | commits técnicos de correção/CI + os commits só-documentais deste fechamento, contra `577f63ab`. Nada de `tools/**` de outra sessão: todos os commits usaram pathspec explícito `-- docs/...` ou `-- tools/<arquivo próprio>` |
| Corpo | `<RAIZ>/.workspace/logs/n003/pr-body-n003-v2.md`, atualizado após o Submit com o head e a tabela de árvore limpa de §O.1 |
| Estado | **ainda não criada** — conferido na API no fechamento: `list_pull_requests` (estado `all`, mais recente = #40) não traz nenhum head `codex/n003-operational-readiness`. O formulário renderizado aguarda o Submit do titular |

O commit de documentação não altera código; ainda assim o tier leve foi reexecutado sobre a árvore
documentada: `python tools/run_tests.py --smoke --json` → **29 módulos, 443 casos, 442 aprovados,
0 falhas, 0 erros, 1 skip, 128,596 s, `ok: true`** (`CP-07p-smoke-after-docs.json`). Ele inclui
`test_devlog_sync`, `test_handoff_bundler` e `test_run_tests`, que são os gates que uma mudança
documental desta pilha poderia quebrar.

A PR **não foi criada** por esta sessão: o mecanismo disponível renderiza um formulário cujo Submit
é humano, e a instrução foi explícita — "Se a ferramenta exigir confirmação humana, deixe o
formulário preparado e informe explicitamente que depende do meu Submit. Não reabra o mesmo
formulário repetidamente." O corpo está pronto e versionado nas evidências, com o checklist real
(render verde no `86157c5`, checks por SHA, CI do `6e8c125` em andamento e, portanto, **sem**
declaração de CI verde).

Consequência operacional: os checks do **evento `pull_request`** do head final só existirão depois
do Submit. Até lá, a evidência de CI desta pilha é a de push, consultada por SHA.

---

## T — Handoff

**Raiz usada nesta estação:** `<RAIZ>`, isto é, o valor de `git rev-parse --show-toplevel` do
checkout principal desta máquina (o caminho literal vive só na evidência local: documento
versionado não fixa caminho de estação). **Worktree da missão:**
`<RAIZ>/.workspace/worktrees/n003`, branch `codex/n003-operational-readiness`.

**Evidências (em `.workspace/`, fora do Git por desenho):** `<RAIZ>/.workspace/logs/n003/` —
`baseline-smoke.json`, `baseline-fast.json`, `CP-02b-fast-after-fixes.json`,
`CP-04-responsive-sweep.json`, `CP-04b-responsive-after.json`, `CP-04-gate-run3.log`,
`CP03-still-F10.png`, `CP03-draft.mp4`, `CP-05-produce-missing-asset.json`,
`CP-07{e,f,g,h,i,j,k,l,m}-*`, `CP-07n-skip-attribution2.{err,json}` (arredondamento fechado em
`Ran 88 tests in 833.469s` / `OK (skipped=1)`; o `.json` não é parseável — stdout do worker
poluiu o arquivo, e a evidência autoritativa é o stderr), `CP-07o-fast-6e8c125.json`,
`checks-by-sha.json`, `checks-annotations.json`, `checks-577f63ab-suites.json`,
`checks-6e8c125.json`, `checks-6e8c125-latest.json`, `checks-6e8c125-final.json`,
`checks-suites-6e8c125.json`, `checks-measurement-notes.md` (a cota esgotada e o que cada arquivo
prova), `monitor-6e8c125-checks.output`,
`pr40-now.json`, `prs-open.json`, `prs-list-final.json` (a lista que prova que a PR ainda não
existe), `pr-body-n003.md`, `clean-validate.{sh,log}`, `clean-run-meta.txt` e os resultados de
§O.1 (`clean-{smoke,fast,ciworkflows,e2e,audit,bundler,doctor,tenants}.{out,err}`). Se alguma delas
precisar existir em outra estação, deve ser movida para o diretório versionado correto e commitada —
`.workspace/` não sincroniza.

**Para retomar:** `git fetch origin --prune`; conferir `git log --oneline 577f63ab..HEAD`; ler
este relatório, depois [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md) e
[PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md) (itens técnicos 1–9, fila humana 10–13).

**Pendências desta sessão que não devem ser dadas como feitas:** Submit da PR em Draft e, depois
dele, a leitura dos checks do evento `pull_request` do head efetivo. **Já medidas nesta janela:** o
head técnico `6e8c125` fechou **2/2 jobs `success`** no evento `push` (Ubuntu `11:39:18Z →
12:19:39Z`, Windows `11:39:18Z → 12:37:36Z`), ou seja, o teto de 90 min sustentou a duração real do
job que era cancelado aos 45 min; os cinco pushes documentais seguintes **foram medidos** e cada um
disparou **dois jobs de render** (`ubuntu-latest` e `windows-latest`), confirmando que `docs/**` casa
com o filtro de caminhos do gate — custo de runner por edição de texto, não falha; reexecução do
`--fast` no head `6e8c125` (33 módulos / 512 / 511 / 0 falhas / 1 skip) e os dois skips do tier
pesado atribuídos por nome (§O); a **revalidação em árvore limpa do head publicado** ( §O.1), que
encerra a pendência **9b**; e a equalização do guard que eliminaria um dos skips do tier pesado, que
segue como pendência técnica nº 9.

**Nada foi feito nesta janela:** merge, push na `main`, alteração da PR #40, remoção de mídia
órfã, publicação ou agendamento de campanha, alteração de segredos, billing ou branch protection, e
nenhuma API paga foi usada. **Cuidado para quem retomar:** a worktree `.workspace/worktrees/n003`
teve **edições concorrentes de outra sessão** (`tools/**`, sem commit) no fechamento — conferir
`git status` antes de qualquer operação de índice, e não assumir que a árvore é sua (§O, leitura 5).

Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `<RAIZ>` (a
redação com o caminho real desta estação é exigida no **retorno da operação**, não neste arquivo).

---

## Matriz de prontidão operacional (23 áreas)

Estados: **Concluído** / **Parcial** / **Pendente** / **Bloqueado** / **Não verificado**.
"Testada?" refere-se a evidência executada nesta pilha (local ou CI no SHA), não a leitura de código.

| Área | Estado | Testada? | Bloqueio | Próximo passo |
| --- | --- | --- | --- | --- |
| Arquitetura | Parcial | sim (partição de tiers travada por teste; três motores inventariados) | decisão de consolidação dos motores, não técnica | manter as 3 travessas de contrato; decidir se `tools/produce` consome schemas direto |
| Contratos | Parcial | sim (19 schemas, 5 tenants, paridade Ajv × validador; guarda de vocabulário nova) | A-09 (Python × Ajv) aberto; `$ref`/`definitions` não resolvidos em Python | resolver `$ref` no interpretador antes de reusar os 17 schemas em Python |
| Planejamento | Concluído | sim (`test_campaign_calendar`: 14 campanhas, 56 slots, 5 tenants, igualdade) | nenhum | nada técnico pendente nesta área |
| Roteiros | Parcial | sim (storyboards/beatPlan cobertos por testes do tier pesado) | aprovação editorial é humana | revisar roteiro da peça piloto com humano |
| Assets | Parcial | sim (308 arquivos de mídia versionados; 0 `.mp4`/`.wav` rastreados) | exemplos apontam para `.workspace/tmp/`; 8 mídias órfãs | mover/referenciar mídia de exemplo versionada; decidir as órfãs |
| Composição | Parcial | sim (composição validada e compilada nos tiers; geometria medida) | `failureCode: null` no caminho de exceção do `produce_video` | dar código estável a "mídia ausente" e reexecutar o tier de render |
| HyperFrames | Concluído | sim (PNG 1080×1920 + MP4 4,000 s/120 quadros com `audioStreams=0`; CI HyperFrames verde em `577f63ab`) | `renderers/hyperframes/node_modules` ausente nesta estação (advisory) | conferir render em qualidade de entrega (só rascunho foi medido) |
| FFmpeg | Parcial | sim (exportações reais com FFmpeg portátil; `-an` verificado por `ffprobe`) | download sem comparação de digest com valor pinado | pinar digest por release (decisão do titular) |
| VIDEO CLEAN | Concluído | sim (motor emite vídeo mudo + `narracao.txt` + SRT; `release_audit` agora mede o arquivo) | nenhum | nada; a correção de medição tem teste próprio (`test_07b`) |
| Studio | Parcial | sim (gate de navegador completo, matriz 7×3, 0 ocorrências; loja por estação) | gate de exemplos sintetiza mídia; cobertura de assistiva incompleta | separar "preparar mídia" de "verificar pedido"; contraste/teclado/leitores |
| Responsividade | Concluído | sim (320/360/390/430/768/1024/1440 × 3 abas, `docOverflow=false`, `offenders=0`, `smallTargets=0`) | nenhum | manter a asserção; cobrir o modo Vídeo legado |
| Fila | Parcial | sim (item real `queued → running → completed` na SQLite; limpeza das tabelas corrigida) | reinício de fila coberto por teste, não por observação longa | rodar um lote real de piloto com retomada |
| Exportação | Parcial | sim (falha alta e sem parcial com índice `partial`; nenhum MP4 emitido em entrada inválida) | representação de máquina (`failureCode: null`) | mapear exceção → código e travar por teste |
| Portal | Não verificado | não (nenhuma execução de portal/revisão nesta janela) | fora do escopo medido | abrir verificação específica antes de usar como consumidor do JSON |
| Multimarca | Concluído | sim (5 tenants válidos, compilador agnóstico de marca, `TENANT_EXAMPLES`) | reprodutibilidade dos exemplos fora da estação | vincular exemplos a mídia versionada |
| Segurança | Parcial | sim (6/6 workflows com `permissions`; guardas de path/symlink testados) | 21 ações por tag mutável, 0 por SHA; FFmpeg sem digest | pinar por SHA (decisão de manutenção) |
| Licenças | Pendente | não reaberto nesta missão (inventário N-001) | 6 decisões do titular, incl. Arial × Arimo e LGPL/MPL | parecer humano; nada trocado sem verificação de licença |
| CI/CD | Parcial | sim (checks por SHA via REST; teto do render corrigido com teste de regressão e **validado em CI**: no head técnico `6e8c125` os dois jobs do gate fecharam `success` — Ubuntu 40m21s, Windows 58m18s) | head publicado com runs de `push` **em andamento** (cada push só-documental dispara 2 jobs de render, medido); **nenhum** check `pull_request` antes do Submit; `86157c5`/`6e8c125` **sem** gates Astryx/contratos por filtro de caminhos (§B, CI-E-PRS §7.11); sem required checks na `main` | reler a conclusão dos runs documentais e do head final, e o evento `pull_request` após o Submit; decidir se os gates perdem o `paths:` (custo medido: 5 pushes de texto = 10 jobs de render) |
| Portabilidade | Parcial | sim (worktree, logs, FFmpeg e caches dentro de `<RAIZ>`; `<RAIZ>` nos docs) | 19 arquivos versionados em `.workspace/devlogs/`; Python/Node fora do declarado | decidir devlogs; alinhar `engines` × estação ou a estação |
| Onboarding | Bloqueado | sim (readiness `ready=True` com advisories; bloqueio reproduzido em clone) | mídia dos exemplos fora do Git → nenhuma estação nova produz vídeo | executar a decisão da pendência 5/J |
| Documentação | Concluído | sim (6 auditorias + §7.10 + contexto atualizado + este relatório indexado) | nenhum | manter a política de governança documental |
| NS-001 | Bloqueado | sim (estado lido na API: `draft`, clean, 0 check-runs, 404 em produção) | 5 decisões humanas (ler #74, CI no SHA, B2, M1/M3, ready→merge→deploy) | rodar o pacote de decisão §10 da auditoria NS-001 |
| Campanha piloto | Pendente | não (nenhuma campanha homologada; o que existe é prova de motor) | depende das etapas R-1 a R-8 | executar o plano da §R a partir da decisão da #40 |

Nenhum percentual de prontidão é afirmado: as áreas acima têm estado e evidência, não peso
numérico.

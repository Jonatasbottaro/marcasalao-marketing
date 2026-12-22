# Estado atual do projeto

**Base verificada deste cabeçalho (AUD-01, 22/12/2026):** `main` e `origin/main` @
`fd9d228d341e0dafa9dfc53b024253245594cdee` — merge da **PR #80**
(`feat/hf-first-06f-creative-hyperframes`, 21/12/2026 13:31:07 -03:00), conferido por
`git fetch origin` nesta estação. A **PR #79** (`feat/hf-first-06e-studio-operational`) foi
mesclada antes, em `dadd54cc68bbe31b279943f46a3a7336ea1e4c67`. As PRs #79 e #80 **não** estão
mais em Draft nem aguardando revisão. O restante abaixo do marcador
`AUD-01: FIM-DO-ESTADO-VIGENTE` é registro histórico preservado; menções antigas a “PR #80
Draft”, “base `dadd54cc`” ou “seção vigente” descrevem a rodada em que foram escritas.

## AUD-01 — consolidação documental e estado vigente (22/12/2026)

- **Missão atual:** `MS-DOC-1001 / AUD-01` — auditoria e governança documental, **somente
  documental** (zero renders, zero chamadas reais de IA, zero alteração funcional/preset,
  zero publicação/deploy/merge). Branch `docs/aud-01-documentation-governance`, worktree
  `<RAIZ>/.workspace/worktrees/aud01-docs`; o checkout principal não foi alterado.
- **Hub oficial:** [docs/README.md](../README.md). Protocolo de retomada:
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). Estados de missão:
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md). Inventário classificado:
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19 e Apêndice A.
- **Já integrado na `main` (PR #80):** preset `pc-saas-product-showcase-v2` e variante
  `pc-saas-product-showcase-v2-compact` v1.0.0 registrada em
  `platform/registry/preset-templates.json`; candidatas **F** (R2, V2, 23 s / 7 cenas) e
  **G** (R3, V2 Compact, 13 s / 4 cenas) produzidas em VIDEO CLEAN, sem áudio e sem legenda
  narrativa queimada, com artefatos locais em `.workspace/tmp/hf03a-cand-f/output/` e
  `.workspace/tmp/hf03a-cand-g/output/`. Não são campanhas aprovadas. A HF-FIRST-06F **não**
  tem relatório dedicado em `docs/hyperframes-criativo/`; o registro é o histórico da PR #80
  e a antiga seção 06F.4 abaixo.
- **Estados das missões:** MASTER 03A — `ENCERRADA`; MASTER 03A.1 — `ENCERRADA`;
  MASTER 04 — `PARCIAL_LOCAL`; MASTER 04-R — `VERIFICACAO_PARCIAL`; MASTER 04-R1 —
  `AUDITORIA_CONCLUIDA`; AUD-01 — missão documental atual; AUD-02 — `RECOMENDADA`, **não
  iniciada e sem autorização**. Detalhes e critérios em
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3.
- **Trabalho local parcial preservado (não consolidado):**
  - MASTER 04: 13 HTML modificados no checkout principal (4 cenas + `index.html` de
    `pc-saas-product-showcase-v2-compact`; 7 cenas + `index.html` de
    `pc-saas-product-showcase-v2`) e 11 HTML modificados no worktree `hf06f5`; 17 scripts e
    evidências em `.workspace/tmp/hf-master-04/`; diagnóstico em
    `.workspace/logs/hf-master-04/diagnostico_falhas.md`. Sem branch, commit, PR, render novo
    ou relatório próprio.
  - MASTER 04-R: três scripts em `.workspace/tmp/hf-master-04r/` (`verificar_videos.py`,
    `verificar_videos_final.py`, `calcular_hashes.py`), sem homologação.
  - Backup AUD-01 em `.workspace/archives/aud-01/20261222-0902/` (47 itens verificados,
    `manifesto.json` SHA-256 `a5c70009f0725b0cf7476272c6ed61726a60ac4cc32705b98d899b6b05aececb`,
    `SHA256SUMS.txt`, `verificacao.json`); originais não tocados. É artefato **local**, não
    sincroniza por Git.
- **Pendências registradas (não resolvidas na AUD-01):** HTMLs não consolidados do MASTER 04;
  ausência de F2/G2/H conforme auditoria anterior (`MS-AUDIT-7429`); defeitos audiovisuais
  conhecidos de F/G; investigação HyperFrames futura; auditoria de worktrees (17 worktrees
  pré-existentes + `aud01-docs`, checkouts principal e `hf06f5` sujos); auditoria de
  engenharia de contexto (memória, skills, MCP, `.ai-memory.toml`), candidata a AUD-02;
  conflito de política em `templates/*/AGENTS.md|CLAUDE.md`; índices incompletos em
  `tenants/*/campaigns/README.md`; ausência de relatório dedicado HF-FIRST-06F. Lista
  completa em [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validação da AUD-01:** `python tools/validate_docs.py` (somente leitura) e
  `git diff --check`; sem suítes de render/audiovisual. A prova documental simulada de
  retomada está em [PROVA-RETOMADA-AUD-01.md](PROVA-RETOMADA-AUD-01.md).

<!-- AUD-01: FIM-DO-ESTADO-VIGENTE -->

**Registro histórico preservado (abaixo).** As seções seguintes foram escritas nas rodadas
anteriores (bases indicadas no topo antigo: `dadd54cc…` PR #79 e anteriores) e não descrevem
necessariamente o estado atual. “PR #80 (Draft)”, “PR Draft #79” e “próxima ação em
`execution-state.json`” valem apenas para aquelas datas.

## Registro histórico — cabeçalho anterior (base `dadd54cc`, PR #79)

Base verificada deste cabeçalho: `origin/main` @ `dadd54cc68bbe31b279943f46a3a7336ea1e4c67`
(merge da PR #79 — HF-FIRST-06E, barra de trabalho ativa F35/F36, 21/12/2026), reconferida por `git fetch origin` nesta estação.
Bases anteriores deste cabeçalho: `ad0afd96…` (documentação pós-merge da PR #77 — HF-FIRST-06D, 16/12/2026), `32db50d0…` (merge da PR #77, 16/12/2026), `4986ae1b…` (merge da PR #76 — HF-FIRST-06C, 15/12/2026),
`09fda641…` (merge da PR #75, 15/12/2026), `e8924f6a…` (merge da PR #73, 14/12/2026),
`9cc023a1e756b8abe4b45e3dd6fc5f3a5ba40bcd` (documentação pós-merge da PR #72, 14/12/2026),
`ef5b62378690cb37613220ed5b3ef4c197281d58` (documentação pós-merge da PR #71, 14/12/2026),
`b6b1110c82cc4fc2b43fb3e71e127b6e08afc7d2` (merge da PR #63, 2026-12-09),
`b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61, 2026-12-09T03:50:59Z),
`6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (merge da PR #57, 2026-12-05T23:52:14Z),
`8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466` (merge da PR #56, 2026-12-05T20:58:58Z),
`f8f12093a49cd02a463b8c8500ceb77bb446ed74` (merge da PR #55, 2026-12-05T02:05:11Z),
`b30e76604f4d03a3e7f11a684b3f258eccc90071` (merge da PR #53, 2026-12-04T19:20:22Z),
`1e8ef73a2cffad170df147023f4e6bf19f409e2b` (merge da PR #52, 2026-12-04) e
`402670164d54a7fdf81e485aa26862ce9080d04f` (merge da PR #49, 2026-12-03). Seções abaixo disto
são o estado vigente; seções anteriores permanecem como registro histórico da rodada em que
foram escritas.

## HF-FIRST-06E — jornada operacional do Video Studio (21/12/2026)

Relatório: [HF-FIRST-06E-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06E-RELATORIO.md).
Branch `feat/hf-first-06e-studio-operational` (worktree `.workspace/worktrees/hf06e`),
criada de `origin/main` @ `ad0afd96df9dd0366f1147f29e2cc724783a0974`. Zero renders,
zero chamadas reais de IA, sem publicação/deploy.

- **F35 (corrigido):** a barra `#active-work-bar` ficava com 266 px porque o
  `flex: 1 1 220px` do select do motor era aplicado no eixo vertical (labels
  herdavam `flex-direction: column`). `.work-renderer-toggle` e
  `.work-native-project-toggle` agora declaram `flex-direction: row`;
  `.renderer-select` usa `flex: 0 1 220px`. Medido: barra 266→140 px, select
  386×220→220×23 px, conteúdo do modo Vídeos 251 px mais acima.
- **F36 (corrigido):** `.work-bar` e `.badge` sobrescreviam o atributo `hidden`;
  sem trabalho aberto a barra "Nenhum trabalho aberto" e o badge "0" da fila
  apareciam. Regras `.work-bar[hidden]`/`.badge[hidden] { display: none; }`;
  auditoria de `[hidden]` visível: 2 → 0.
- **Jornada real (Chromium 1440×900):** criar trabalho guiado Marca Salão pela
  UI → Etapa 1 do planejamento persistida e relida → upload de PNG sintético
  (1ª versão) e nova versão da mesma mídia (1→2, sem duplicar) → 3 cenas e
  timeline com 3 botões → salvar, recarregar e reabrir pela lista; 0 erro de
  console, 0 `pageerror`, 0 HTTP ≥ 400.
- **Teste de regressão:** `tools/tests/test_studio_header_layout_06e.py`
  (6 testes estáticos, rodam no CI Linux). Evidência local em
  `.workspace/logs/hf-night-consolidation/`.

## HF-FIRST-06F.4 — Produção audiovisual e homologação do Showcase V2 (21/12/2026)

Relatório: PR #80 (Draft), branch `feat/hf-first-06f-creative-hyperframes` (worktree `.workspace/worktrees/hf06e2`), commits `0459f258` + `6cad7bb2` + `e245a08d` + `2bf02e7d` + `51968a06` + `ae44bc21`.

Zero chamadas reais de IA. Zero geração externa de imagem. Zero publicação/deploy.
Orçamento de render: 3/5 usados (R1 falhou na verificação, R2 produziu F, R3 produziu G), 2 restantes (R4, R5).

- **Candidata F (06F.4B):** `hf06f-cand-f-ms`, preset `pc-saas-product-showcase-v2`, 7 cenas / 23.0s / 9:16 (1080x1920), H.264, 1 vídeo / 0 áudio, duração 23s. Narrativa: gancho → problema → transformação → demonstração → destaque → benefício → encerramento. Artefatos em `.workspace/tmp/hf03a-cand-f/output/`.
- **Candidata G (06F.4C):** `hf06f-cand-g-ms`, preset `pc-saas-product-showcase-v2-compact` (variante criada), 4 cenas / 13.0s / 9:16 (1080x1920), H.264, 1 vídeo / 0 áudio, duração 13s. Narrativa: impacto → demonstração rápida → benefício → CTA. Estruturalmente distinta de F (menos cenas, duração menor, foco em impacto). Artefatos em `.workspace/tmp/hf03a-cand-g/output/`.
- **Variante de preset:** `pc-saas-product-showcase-v2-compact` v1.0.0, 4 cenas / 13s, registrado em `platform/registry/preset-templates.json` (contentSha256 `37b3921c...`, 18 arquivos) e allowlist do tenant atualizada. Validado pelo CLI do catálogo de presets.
- **Galeria atualizada:** `.workspace/creative-lab/hf06a/index.html` (inclui F e G) e `.workspace/creative-lab/hf06f/comparison/index.html` (comparação E × F × G).
- **Comparação:** `.workspace/logs/hf-master-03a/creative-comparison.json`.

Ambas as candidatas estão em modo VIDEO CLEAN (sem faixa de áudio, sem legenda queimada, narração TXT separada). Não são campanhas aprovadas.

## HF-FIRST-05H.1R — B49.2 zoom real PASS e PR #78 integrada (21/12/2026)

Relatório: [HF-FIRST-05H1R-ZOOM-B49.2.md](../hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md).
Branch `fix/hf-first-05h1r-zoom-proof` (worktree `.workspace/worktrees/hf05h1zoom`),
PR #78 **mergeada** (merge `0f8fe0ac16da687aeec6d7d169ccaf325b6b34ee`, 21/12/2026, CI 6/6 success no SHA final `112ff584`); branch/worktree preservadas.

- **B49.2 passa de BLOCKED a PASS** com zoom de página real: `chrome.tabs.setZoom`
  via extensão temporária mínima em `tools/zoom-ext/` (MV3, permissão só `tabs`,
  host `http://127.0.0.1/*`, sem `content_scripts`, sem rede) em perfil isolado
  sob `.workspace/tmp`. Prova: 100/125/150/175/200% × 4 modos do Studio, overflow
  0; dpr 1→1,25→1,5→1,75→2 e `innerWidth` 1280→1024→853→731→640 (reflow real).
  Escopo: **Chromium** 160.0.8195.19; Firefox 162.0 e WebKit 27.2 não expõem zoom
  de página ao gate e permanecem sem prova de zoom (o critério não exige
  multi-navegador). `SendInput` segue inaplicável nesta sessão; DSF e
  `layout.css.devPixelsPerPx` seguem diagnóstico.
- **Correções F32–F34:** mecanismo elegível independente de `SendInput` (F32);
  preservação por execução em `.workspace/logs/hf05h1/runs/<runId>/` sem manter
  o canônico de uma execução anterior (F33); testes da extensão, do manifesto
  mínimo e do arquivo por execução (F34) — **57 testes** no gate.
- **Cobertura: 138 PASS / 142 = 97,2%** (FAIL 1 histórico B06.3, BLOCKED 0,
  NOT RUN 3: B06.2, B24.3, B30.4). Nenhum outro critério foi reclassificado.

## HF-FIRST-05H.1R — B49.2 zoom real BLOCKED (16/12/2026)

Relatório: [HF-FIRST-05H1R-ZOOM-B49.2.md](../hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md).
Branch `fix/hf-first-05h1r-zoom-proof` (worktree `.workspace/worktrees/hf05h1zoom`),
reconciliada com a main pós-PR #77 (`ad0afd96`) por merge normal; PR em Draft
sem merge nesta etapa.

- **B49.2 passa de NOT RUN a BLOCKED** com causa medida: `SendInput` retorna 0
  (injeção de entrada bloqueada), `--force-device-scale-factor` muda o dpr mas
  não reflui o layout, a preferência `per_host_zoom_levels` é ignorada e o
  Firefox não inicia nesta estação. Nenhuma emulação de viewport foi usada como
  substituto.
- **Revisão de 16/12/2026 (segunda rodada):** F1–F9 confirmados corrigidos e onze
  defeitos novos (F10–F20) corrigidos no mesmo escopo — varredura por modo com
  overflow medido em cada um, erros de modo reprovando o agregado, diretório de
  captura criado antes das tentativas, Firefox medido de verdade, importação
  condicional a Windows, contrato de exit codes 0/1/2/3, `reset_report`, porta
  CDP livre, gravação garantida em `ERROR` e bloco `meta` no payload.
- **Testes do gate:** `tools/tests/test_studio_zoom_proof_05h1r.py`, 48 testes
  sem navegador (28 na segunda rodada + 12 na revisão independente da PR #78 + 8
  na revisão final); classificado leve em `run_tests.py` (fast 45, smoke 41).
- **Revisão final da PR #78 (16/12/2026):** `layout.css.devPixelsPerPx` rebaixado
  a diagnóstico — a documentação do Firefox o classifica como escala de DPI
  global, não zoom de página, e a preferência não demonstrou equivalência ao
  critério B49.2 (nesta estação nem altera dpr/viewport). O agregado passou a
  ignorar estruturalmente mecanismo `elegivel: false`; resultado anterior é
  apagado antes de medir (execução interrompida não deixa PASS antigo); testes
  cobrem o caminho positivo completo (PASS/exit 0 por dublês), resultado antigo,
  foco perdido e falha ao gravar a evidência. Commit `862f9023` fechou com CI
  6/6 success. **B49.2 segue BLOCKED.**
- **Revisão independente da PR #78 (16/12/2026):** corrigidos F21–F27 — 100%
  como estado neutro varrido (antes o gate nunca podia aplicar mecanismo algum),
  `PLAYWRIGHT_BROWSERS_PATH` apontando para `pw-browsers`, `SendInput` não
  enviado sem foco confirmado (evita atingir janela do titular), DSF
  explicitamente inelegível para PASS, falha de importação/servidor como ERROR
  (exit 3) com JSON, dppx do Firefox relativo à baseline. Prova real reexecutada:
  Chromium e Firefox iniciam; `SendInput` retorna 0; **B49.2 segue BLOCKED**.
- **Gate permanente:** `tools/ci_studio_hf05h1_zoom_proof.py` — só prossegue com
  zoom medido; sem zoom aplicável grava `BLOCKED` e sai com código 2.
- **Cobertura inalterada: 137 PASS / 142 = 96,5%** (FAIL 1 histórico, BLOCKED 1:
  B49.2, NOT RUN 3: B06.2, B24.3, B30.4). BLOCKED não conta como aprovação.

## HF-FIRST-05H + 06A e HF-FIRST-05H.1 integradas (14/12/2026)

Relatórios: [HF-FIRST-05H-RELATORIO-CONSOLIDACAO-OPERACIONAL.md](../hyperframes-criativo/HF-FIRST-05H-RELATORIO-CONSOLIDACAO-OPERACIONAL.md),
[HF-FIRST-06A-LABORATORIO-CRIATIVO.md](../hyperframes-criativo/HF-FIRST-06A-LABORATORIO-CRIATIVO.md),
matriz 3.0 em [HF-FIRST-05H-MATRIZ-DE-ACEITE.md](../hyperframes-criativo/HF-FIRST-05H-MATRIZ-DE-ACEITE.md) e
fechamento da revisão em [HF-FIRST-05H1-RELATORIO.md](../hyperframes-criativo/HF-FIRST-05H1-RELATORIO.md).

- **PR #71 integrada** (merge `2b447fde`, base funcional `7761a334`, docs pós-merge
  `ef5b6237`): limites persistentes de IA, fila idempotente vinculada à chave,
  recuperação de rascunho, versões/restauração, biblioteca, comparação (API),
  checklist pré-render, centro de saúde, launcher endurecido e reconciliação
  do doctor. Zero chamadas reais de IA; lab 06A com candidatas A/B
  renderizadas (hashes 2/2) e C planejada, evidências **locais não
  versionadas** em `.workspace/creative-lab/hf06a/`.
- **HF-FIRST-05H.1 integrada pela PR #72** (merge `c95f5394`, base funcional
  `9610a16c`): corrige a recuperação de rascunho (oferta por
  conteúdo, registros por aba, conflito de servidor explícito), adiciona a
  tela de comparação de candidatas no Studio e homologa em navegador
  (Chromium/Firefox/WebKit) recuperação R01–R11, comparação, pré-render e
  varredura visual em 9 viewports. A revisão pré-merge (F-01–F-08) foi corrigida
  na 05H.1R sobre a mesma PR. Matriz recalculada: **137/142 = 96,5%**
  (FAIL 1 histórico B06.3; BLOCKED 1: zoom B49.2; NOT RUN 3: aceite real, B24.3, dispositivo físico).
  *Atualização 16/12/2026:* o zoom B49.2 saiu de NOT RUN para **BLOCKED** com causa
  medida — ver a seção 05H.1R no topo deste arquivo. A cobertura permanece 137/142.
- Próxima etapa: avaliação humana dos candidatos A/B/C/D/E do lab; campanha comercial
  (HF-FIRST-06) depende de aprovação expressa do titular.
- **HF-FIRST-06D integrada pela PR #77** (merge commit `32db50d0`, 16/12/2026,
  base `1978852c`, head `ebe27e49`): transições sobrepostas na ponte
  HyperFrames (sem quadro só-cabeçalho em 0s/viradas) e candidata E sintética — ver
  [HF-FIRST-06D-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06D-RELATORIO.md).
  **CI:** todos os quatro jobs de render real concluídos com sucesso
  (`ubuntu-latest · render real` ×2 e `windows-latest · render real` ×2, SHA `ebe27e49`);
  PR #77 fechada como mesclada no GitHub. Branch `feat/hf-first-06d-hyperframes-refinement`
  preservada no remoto; worktree `hf06d` preservada localmente sob
  `.workspace/worktrees/hf06d`.
- **HF-FIRST-06C:** ver [HF-FIRST-06C-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06C-RELATORIO.md).
  Agenda HD 1080×1920 por estado (sem corte/pixelização da C), lockup
  `MARCA SALÃO` corrigido na fonte e candidata D sintética renderizada
  (1/3 renders, hashes 2/2) na galeria local — sem aprovação comercial.
- **HF-FIRST-06B** (diagnóstico 06A.1 + candidata C, **integrada pela PR #75**,
  merge `09fda641`): ver
  [HF-FIRST-06B-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06B-RELATORIO.md).
  A/B eram quase iguais por desenho (duplicação + só textos); fundo listrado é
  fixture sintética do exemplo; acentos faltavam na autoria, não no pipeline
  (regressões adicionadas). Candidata C renderizada (1/3 do orçamento, hashes
  2/2, VIDEO CLEAN) na galeria local ao lado de A/B — pronta para avaliação
  humana, sem aprovação comercial.

## HF-FIRST-05G — Finalização técnica definitiva (13/12/2026)

Relatórios: [HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md](../hyperframes-criativo/HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md)
e [HF-FIRST-05G-MATRIZ-DE-ACEITE.md](../hyperframes-criativo/HF-FIRST-05G-MATRIZ-DE-ACEITE.md)
(cobertura **94/98 = 95,9%**; sem FAIL de funcionalidade).

- **Política central de IA:** `external|offline|stub-only` + orçamento
  atômico persistente no transporte; testes/provas com orçamento zero e
  stores temporários exclusivos — **zero chamadas reais** na missão.
- **Multitrack HyperFrames:** `frame.md` do tenant criado dos tokens reais;
  prontidão validada por conteúdo; R1 homologada (hashes 2/2, manifesto×fila).
- **12/12 transições**, concorrência entre sessões com guarda de versão
  otimista, Firefox/WebKit automatizados, baseline de desempenho medida e
  launcher Windows (`INICIAR-MARCA-SALAO.cmd`) validado ponta a ponta.
- Pendência histórica B06.3 (7 chamadas extras da 05F) permanece registrada
  como FAIL de processo na matriz — não apagada.

## HF-FIRST-05F — Homologação operacional definitiva (13/12/2026)

Relatórios: [HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md](../hyperframes-criativo/HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md)
e [HF-FIRST-05F-MATRIZ-DE-ACEITE.md](../hyperframes-criativo/HF-FIRST-05F-MATRIZ-DE-ACEITE.md)
(cobertura comprovada **54/63 = 85,7%**; nenhum FAIL de funcionalidade).

- **Planejamento pendente protegido:** trocar de modo com edições de
  planejamento não salvas é bloqueado com instrução explícita (sem perda
  silenciosa nem save implícito).
- **Regeneração real PASS** na 1ª chamada autorizada (só o gancho mudou,
  aceite na cópia isolada; original intacto). Desvio de processo registrado:
  7 chamadas extras das jornadas integradas via precedência da Conexão
  restaurada no store local — seleções removidas, nenhuma após a limpeza.
- **Renders:** R1 Marca Salão PASS integral (hashes 2/2, manifesto×fila);
  R2 Multitrack HyperFrames **BLOCKED** (tenant sem `frame.md`, por contrato);
  entregáveis legados conferidos 2/2. Orçamento: 2/3 renders, 1 reserva livre.
- **PR #69 mergeada** (`8e53933e`, HEAD `20a490c5` com CI verde; Codex sem
  findings novos no HEAD final — threads antigas mitigadas no código).
  Pós-merge local verde (readiness/doctor/smoke/guiado/IA-stub/avançado/modos).
- **PR #70 (HF-FIRST-05G) mergeada** (`1e841678`): política/budget de IA,
  `frame.md` do Multitrack homologado, concorrência entre sessões e launcher
  Windows. Pós-merge verde; a jornada de IA foi ajustada à guarda de versão
  otimista (recarrega a base antes de salvar).

## HF-FIRST-05 — Integração dos três modos em PR Draft (12/12/2026)

Relatório: [HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md](../hyperframes-criativo/HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md).

- **Barra de modo** no Planejamento: um mesmo trabalho transita entre guiado,
  Criativo IA e avançado salvando o draft atual e trocando só o
  `productionMode` (servidor valida, inclusive o gate de IA). Briefing,
  cenas, preset e histórico são preservados; proposta estagiada permanece no
  histórico e edição não salva do Criativo IA nunca é aplicada pela troca.
- Prova de navegador do ciclo completo (stub, sem render/chamadas externas)
  verde nas duas marcas; gates: platform 1131+7skip · smoke 534+1skip ·
  fast 603+1skip · jornadas guiada/criativo/Astryx/avançada verdes.
- **PR #68 mergeada** (`beb57f26`, HEAD `f1100145` com CI verde; Codex sem
  conclusão por cota de revisões esgotada — nenhum finding). Pós-merge local
  verde. **Regeneração real:** a única chamada autorizada retornou HTTP 503
  do provedor (sem retry); trabalho real preservado, pendência segue aberta.

## HF-FIRST-04 — Modo avançado formal em PR Draft (12/12/2026)

Relatório: [HF-FIRST-04-RELATORIO-MODO-AVANCADO.md](../hyperframes-criativo/HF-FIRST-04-RELATORIO-MODO-AVANCADO.md)
e inventário [HF-FIRST-04-INVENTARIO.md](../hyperframes-criativo/HF-FIRST-04-INVENTARIO.md).

- **Workspace avançado** (`sec-advanced`): identificação do modo, cenas por ID
  estável, timeline proporcional do draft real, propriedades suportadas
  (duração/função/movimento/mídia/títulos/narração), camadas derivadas e
  estado honesto de preview — tudo sobre os editores/fila existentes.
- **Integridade durável do aceite:** par do Criativo IA agora em **gravação
  única atômica** com replay idempotente e recuperação de parcial legado.
- **Homologação audiovisual autorizada executada:** render local do trabalho
  editado no avançado (1080×1920, 12,5 s, 1 vídeo/0 áudio, narração editada
  no TXT, frame inspecionado; hashes do manifesto com ressalva documentada).
- Gates: platform 1131+7skip · smoke 532+1skip · fast 601+1skip (HEAD 04F) ·
  jornadas guiada/criativo/Astryx/avançada verdes.
- **04F:** findings P1/P2 do Codex corrigidos (parcial legado sem overwrite;
  sincronia do editor). **Merge bloqueado:** evidência audiovisual da 04 sem
  manifesto/hash conferível (limpeza da prova apagou `deliveries/`) —
  parecer NO-GO de integridade daquela entrega; nova renderização depende de
  autorização específica. Prova endurecida com preservação + negativas.
- **04F.1:** nova homologação audiovisual bem-sucedida (autorizada): hashes
  **2/2 conferidos** (vídeo+narração), manifesto confere com a fila
  (`f6a865ae…`), ffprobe limpo, evidência original da 04 preservada intacta
  em backup local. Parecer audiovisual **GO** pela nova produção independente;
  registro histórico da falha de preservação mantido no relatório.
  **Merge da PR #67 executado** (`52ddfe16` sobre `c3b96910`, SHA pinado
  `722d06e3`, CI verde no exato); pós-merge local verde (readiness/doctor/
  smoke/guiado/IA-stub/avançado sem render).

## HF-FIRST-03G — fechamento do Criativo IA e integração da PR #66 (11/12/2026)

Relatório: [HF-FIRST-03G-RELATORIO-FECHAMENTO.md](../hyperframes-criativo/HF-FIRST-03G-RELATORIO-FECHAMENTO.md).

- **Aceite atômico:** par briefing+creative incorporado sob um único lock
  com `pairId` e fingerprint pré-conferidos; falha na 2ª incorporação vira
  `CREATIVE_PAIR_PARTIAL` nomeado (briefing preservado, roteiro recuperável).
- **Transporte:** redirect cross-origin recusado sem contatar o destino;
  credenciais removidas em redirect same-host; `reasoning_effort` opt-in
  para provedores thinking; chave normalizada sem whitespace.
- **Reais (2 chamadas, orçamento da missão):** regeneração do gancho
  **rejeitada pelo guardrail** (claim proibida “whatsapp” — nada aplicado,
  proposta original preservada); Multitrack Hub **válida** (87,8 s, tokens
  1073/866/2475, zero vazamento Marca Salão, sem preset allowlisted).
- **Render da 03F preservado** (código audiovisual inalterado).
- **Merge executado:** PR #66 mergeada (`4e0bd4f2`) com CI verde no SHA
  exato `ca847adf` (rerun aprovou o único job com flake de infraestrutura);
  pós-merge na `main` verde (readiness/doctor/smoke/guiado/IA-stub).
  Revisões do Codex com findings P2 foram corrigidas e revalidadas; as
  tentativas sobre o SHA final falharam por infraestrutura do bot sem
  findings emitidos (compensação: revisão integral local + jornada).

## HF-FIRST-03F — Criativo IA finalizado com provedor real (11/12/2026)

Relatório: [HF-FIRST-03F-RELATORIO-HOMOLOGACAO-REAL.md](../hyperframes-criativo/HF-FIRST-03F-RELATORIO-HOMOLOGACAO-REAL.md).
Branch `feat/hf-first-03-criativo-ia`, PR **#66 Draft** atualizada; sem merge.

- **Aceite seguro:** par briefing+creative incorporado por
  `POST /api/works/creative/accept` sob um único lock, com `pairId` mútuo e
  fingerprint conferido antes de aplicar (edição concorrente → conflito sem
  escrita; outro trabalho → not-found; replay → conflito).
- **Editor + regeneração parcial:** proposta editável campo/cena com
  revalidação no servidor e reestagiamento (histórico preservado);
  regeneração de gancho/CTA/narração/caption por campo; storyboard temporal
  proporcional na UI.
- **Transporte:** secret sem whitespace, recusa de credencial na URL, teto
  de resposta de 2 MB, `x-goog-api-key` só no host oficial ao lado do Bearer.
- **Provedor real (Gemini `gemini-3.8-flash`, conexão no cofre):** 3 chamadas
  no total — 503 transitório do modelo, 1 proposta rejeitada por enum livre
  (prompt reforçado), **1 proposta válida aceita** (tokens 1350/788/3947,
  100,6 s). Regeneração real e Multitrack real fora do orçamento realocado.
- **Render originado da proposta real:** item `item-89286b84bc` completed —
  H.264 1080×1920@30 25,0 s, **1 stream de vídeo / 0 de áudio**, narração e
  manifesto conferidos, reabertura sem novo render.
- **Gates:** smoke 516 (515+1), fast 585 (584+1), platform 1131+7 skip de
  symlink; guiado/Astryx sem regressão.

## HF-FIRST-03 — Criativo IA implementado em branch (11/12/2026)

Relatório: [HF-FIRST-03-RELATORIO-CRIATIVO-IA.md](../hyperframes-criativo/HF-FIRST-03-RELATORIO-CRIATIVO-IA.md).
Branch `feat/hf-first-03-criativo-ia` sobre a `main` pós-#65 (`86a330fa`),
worktree `.workspace/worktrees/hf03`, **não integrada** (PR Draft na entrega).

- **Reuso:** `llm_adapter` + Conexões (seleção por projeto) + fluxo de
  sugestões estaginadas do planejamento; proposta vira duas
  `PlanningSuggestion` (briefing+creative) validadas pela platform e aceitas
  pelo humano no fluxo existente. Sem segundo Studio/motor/fila/provedor.
- **Disponibilidade:** estado real sem chamada externa (Conexão →
  LEGADO `STUDIO_LLM_*` → disabled/invalid); gate `ai-creative` aceita
  Conexão além do env. Guiado/avançado intactos sem IA.
- **Contexto:** camadas marca/catálogo/trabalho/mídia/solicitação como dado
  delimitado, limites explícitos (instrução ≤2000, contexto ≤14000), hash e
  versão registrados no estagio (sem prompt bruto nem segredos).
- **Validação:** preset/perfil/mídia só do catálogo autorizado, duração
  autoral do preset exigida, `forbiddenClaims` do tenant rejeitam, campos
  fechados. Aceite do par com `allowOutdated` explícito na 2ª incorporação.
- **Evidência:** jornada em navegador (stub `/v1/chat/completions` local,
  zero chamada externa) nas duas marcas + erro JSON preservando a ideia;
  suítes smoke 508/fast 577 verdes. **Provedor real NÃO homologado**: roteiro
  curto na §U do relatório, aguardando autorização específica.

## HF-FIRST-02F — revisão e integração das PRs #64/#65 (11/12/2026)

Relatório: [HF-FIRST-02F-RELATORIO-INTEGRACAO.md](../hyperframes-criativo/HF-FIRST-02F-RELATORIO-INTEGRACAO.md).
**PR #64 mesclada** (merge commit `2e4c9fdc`, só docs, sem findings; CodeRabbit
`skipped` = repo <10 estrelas). Branch funcional reconciliada com a nova
`main` por merge commit (delta só docs; conflitos apenas em
ESTADO-ATUAL/HANDOFF, preservando BK-002 + HF-FIRST-02). Revisão do diff da
PR #65 (91 arquivos, sem campanhas R4/R4.1, scan de segredos limpo) sem
findings impeditivos remanescentes; GO COM RESSALVAS condicionado aos checks
no SHA exato. HEADs finais e merge da #65 registrados na conversa de entrega.

## HF-FIRST-02 — homologação funcional e audiovisual na branch de continuidade (11/12/2026)

Relatório completo: [HF-FIRST-02-RELATORIO-HOMOLOGACAO.md](../hyperframes-criativo/HF-FIRST-02-RELATORIO-HOMOLOGACAO.md).
Branch `feat/hf-first-01-continuacao` sobre `5a9bc113` (+10 commits até
`7e219e67` + docs), **não integrada**; PR #64 segue aberta (`mergeable: clean`,
6 success + CodeRabbit skipped, parecer GO documental §B do relatório).

- **Ambiente (worktree `hf02`):** Node portátil **24.24.0**, Git Bash portátil,
  FFmpeg 9.1, Playwright em venv Python 3.14 (`pyvenv-hf02`, browsers
  confinados em `.workspace/tools/pw-browsers`). `--check` `ready: true` 6/6.
- **Browser real:** Astryx aprovada (0 exceções JS), clássica aprovada,
  **jornada guiada aprovada nas duas marcas** (`tools/ci_studio_guided_journey_proof.py`).
- **Defeitos corrigidos com regressão:** `sync.*` ReferenceError que impedia
  salvar o planejamento pela UI (também na `main`), botões guiados que não
  trocavam de modo, painel guiado cego ao planejamento, saves concorrentes
  409 silenciosos, hidratação que apagava digitação, foco invisível.
- **Render real:** preset `pc-saas-product-showcase` renderizado pela fila
  (item `item-9c59bc5ab8`, HyperFrames 0.9.103): H.264 1080×1920@30, 25,0 s,
  **1 stream de vídeo, 0 de áudio**, frames inspecionados, narração TXT e
  manifesto conferidos. Para isso: duração autoral do host prevalece sobre o
  plano genérico, `narration-pt-br.txt` adicionado à composição e hash
  revisado `d0f3e286…` allowlisted **com autorização expressa do titular**
  (escopo segue `internal-draft`).
- **Gates no HEAD:** platform 1138 (1131 pass, 7 skip symlink/EPERM), smoke
  496 (495+1 skip), fast 565 (564+1 skip), doctor 0/0. Reuse proof bloqueado
  por desenho (assets R4.1 das PRs #58/#59, §32 do prompt).
- **Pareceres:** técnico/visual GO COM RESSALVAS; audiovisual (técnico) GO;
  integração NO-GO para merge direto (push/PR dependem de credencial e
  autorização do titular).

## HF-FIRST-01A/B — presets integrados e modo guiado na branch de continuidade (10/12/2026)

Base: `origin/main` @ `b6b1110c` (merge da PR #63). Trabalho na branch
`feat/hf-first-01-continuacao` (worktree isolada), **não integrado à `main`** e sem
PR aberta nesta rodada. A PR #64 (fechamento BK-002, head `7482c4c`, somente docs,
6 checks `success` + `CodeRabbit` **skipped** — bot externo, não é gate de workflow)
segue aberta aguardando decisão do titular; o checkout principal sujo com o mesmo
conteúdo BK-002 foi preservado sem alterações.

**Rastreabilidade da recuperação (Fase A):** `feat/hf-first-01-studio-functional`
contém integralmente `feat/r42-presets-comerciais` (merge-base = ponta da R4.2).
Integração seletiva por cherry-pick de 14 commits funcionais da R4.2 + `9843e06f` da
HF-FIRST-01, preservando autoria: contrato de preset e esquemas, preset
`pc-saas-product-showcase` (composição-fixture e `.gitattributes`), parametrização,
integridade, catálogo, integração ao Studio, persistência/reabertura, congelamento
do motor na fila e testes/provas correspondentes. **Deliberadamente excluídos:** os
13 commits de campanha R4/R4.1 (pacote `r4-agenda-por-profissional`, composição
`r41-candidato-c`, hash correspondente no guardrails do tenant) — trilha própria nas
PRs #58/#59 — e os commits só de documentação de fases R42 não absorvidos como
contrato (permanecem nas branches de origem, preservadas). Ajustes próprios da
integração: classificação de `test_studio_hyperframes_ui` nas faixas (nunca registrada
na origem) e alinhamento do teste de integridade ao escopo sem a campanha R4.1
(allowlist do tenant volta às 4 aprovações da `main`; o pin do `pc-saas` permanece
integral). Diff da branch contra a `main`: nenhum caminho `r4-agenda*`/`r41-candidato-c`.

**Modo guiado (Fase B):** campo `productionMode` no trabalho (`guided`/`advanced`/
`ai-creative`), default `advanced` para compatibilidade (trabalhos antigos sem o
campo leem como avançado, sem migração). `ai-creative` só é aceito com
`STUDIO_LLM_ENABLED` habilitado via `llm_adapter`; a UI oferece Guiado e Avançado e
mostra Criativo IA como indisponível sem `STUDIO_LLM_*`. O painel guiado
(`tools/studio/guided.js`) é uma sequência sobre as seções/ações existentes
(projeto → briefing → formato/preset → cenas → preview → validação → exportar →
salvar/reabrir), sem motor, persistência ou preview paralelos; preview indisponível
é dito como indisponível. **Correção D5:** o plano de lote normaliza
`selectedByDefault` para no máximo um destino por (trabalho, perfil), com
`hyperframes` prevalecendo; escolha explícita do usuário não é afetada.

**Evidência medida nesta estação (por commit; suítes completas no SHA final da
branch):** platform `npm test` 1131 aprovados/0 falhas/7 skipped (nomes dos skips não
exportados pelo runner do Node); suítes Python dirigidas de presets/fila/contratos/
readiness e do modo guiado verdes; provas `ci_studio_presets_proof` e
`ci_studio_preset_reopen_proof` OK via HTTP. A prova `ci_studio_preset_reuse_proof`
depende dos assets da campanha R4.1 (excluída) e não foi executada neste escopo —
permanece na branch de origem. **Skip identificado do smoke:** `StudioNativeProjectTest.test_inventory_rejects_escape_absolute_and_symlink`
(`tools/tests/test_video_studio.py`), `WinError 1314` — esta estação não tem o
privilégio de symlink; o ramo de escape por symlink não é exercitado aqui (não conta
como aprovado). **Render real não executado** nesta missão (exige autorização
específica e sessão desktop interativa): gate audiovisual pendente. Homologação
visual em navegador não executada (Playwright Python ausente nesta estação);
verificação foi build do frontend + `node --check` + testes de UI existentes.
## BK-002 — fechamento: destino do pacote, conferência e cadeia provada (10/12/2026)

Base: `origin/main` @ `b6b1110c82cc4fc2b43fb3e71e127b6e08afc7d2`, lida por `git ls-remote` e
idêntica à `main` local. Relatório da rodada:
[../operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md](../operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md).

1. **Destino autorizado pelo titular:** o segundo disco fixo interno desta estação (unidade `E:`
   nesta estação; WDC WD5000AAKX-08U6AA0, SATA, 465,8 GB), que guarda uma cópia completa da
   estação anterior, incluindo `.workspace/`. É **outro disco da mesma máquina**, não um destino
   externo: sobrevive à formatação do disco do checkout, não à da máquina inteira.
2. **Pacote externo conferido no destino:** 4.992/4.992 entradas recomputadas por SHA-256,
   0 divergentes, 0 ausentes, 0 tamanhos divergentes; 440.675.339 bytes declarados; manifesto
   `c09a21faa0c6fc3a148600e8bf41ec6f51e549f6ac876e23a91dcb52b4f48000`, igual a
   `inventario-pacote.json` (dentro do pacote) e ao recibo `95-PACOTE-EXTERNO-POS-MERGE.json`
   (fora dele). Os 2 arquivos fora do manifesto são o próprio manifesto e o inventário.
3. **Bundles:** três, com SHA-256 idêntico ao `LEIA-ME.md` do pacote e `git bundle verify` = okay
   em todos. O terceiro bundle — o delta de fechamento — **existe**, ao contrário do que a seção
   BK-002 abaixo registra.
4. **Cadeia offline provada em repositório novo:** B1 → B2 → B3 restauram 135 refs (51 heads,
   83 remotes, 1 tag), `git fsck --connectivity-only` rc 0, `refs/heads/main` restaurada igual à
   ponta viva do remoto, e cobertura de **87 de 87 heads vivas** do remoto, 0 divergentes,
   0 ausentes.
5. **Nada existe só no disco de destino:** as 49 pontas de branch locais daquele clone são todas
   alcançáveis por refs remotas vivas.
6. **Divergência registrada (nota aditiva, sem reescrita):** o relatório final publicado mede o
   pacote com 4.947 entradas / 439.211.398 bytes / manifesto `f0187961d896…`; o pacote encontrado é
   o selo **pós-merge**, com 4.992 / 440.675.339 / `c09a21fa…`. O `LEIA-ME.md` do próprio pacote
   explica a sucessão e informa que o manifesto antigo não foi regravado.
7. **Estação no momento do fechamento:** o checkout era um clone novo — `main` no SHA do remoto,
   árvore limpa, sem branches locais além da `main`, sem worktrees adicionais, sem `node_modules`,
   sem FFmpeg/ffprobe e sem `gh`; `.workspace/` continha apenas os 19 devlogs versionados.
   Python 3.15.3 e Node 26.15.0.
8. **Ambiente reconstruído depois do fechamento (10/12/2026):** por autorização do titular, foram
   instalados Node portátil v24.24.0 em `<RAIZ>/.workspace/tools/node/` (o Node 26 do sistema está
   fora do `engines` `>=22 <25`), `npm ci` + build da `platform` (145 módulos) e do frontend do
   Studio, `npm install` do runtime HyperFrames `0.9.103` e FFmpeg/FFprobe portáteis em
   `<RAIZ>/.workspace/tools/ffmpeg/`. `python tools/video_studio.py --check --json` devolve
   **`ready: true`**, sem itens com falha e sem avisos. Origem e versão das ferramentas portáteis
   em `<RAIZ>/.workspace/tools/ORIGEM.md`. Continuam não restaurados: variáveis `STUDIO_*` e
   credenciais, trabalhos do Video Studio e `gh`.
9. **Itens da fila BK-002 que permanecem abertos:** dados pessoais publicados, deploy key com
   escrita, proteção de `main`, PRs #34/#35 com CI vermelho e PRs em rascunho. Nenhum teste de
   fumaça, gate, render ou CI foi executado nesta sessão: a prova de recuperação do guia de
   restauração continua pendente.

## BK-002 — MKT-BACKUP-01B: consolidação final, pacote externo e decisão de formatação (09/12/2026)

Continuação da BK-001. **Nenhuma funcionalidade nova, nenhuma automação reativada, nenhuma
publicação de campanha, nenhuma formatação.** O que mudou nesta rodada: a documentação de
restauração e a direção HF-FIRST-01 entraram na `main` (PR #61), o pacote externo foi montado e
medido, e a decisão de formatação foi reavaliada com evidência.

1. **Main no início desta rodada (base desta PR): `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99`** —
   merge da PR #61 em 2026-12-09T03:50:59Z, 2 pais, **árvore do merge idêntica à da head**
   `eafbf7eb…`. Diff `6568f5fe..b8156c7b`: 9 arquivos, +750/−16, **exclusivamente
   documentação**. Conferido no clone de recuperação (`.workspace/clones/recuperacao-w`), não no
   checkout original. **Esta PR (#62) também é exclusivamente documental** (somente arquivos
   sob `docs/`, nenhum código): depois do merge dela, a ponta da `main` passa a ser o commit de merge da #62 e
   **deve ser lida por `git ls-remote origin refs/heads/main`**, nunca por suposição.
2. **Branches de preservação: 14 refs `backup/*`** (correção: o checkpoint informava 12 e uma
   medição intermediária registrou 13, antes da publicação de `backup/studio-restante-2026-12-08`).
   Todas lidas por `git ls-remote` e idênticas às locais: `hf004-dirty` `10a905d`,
   `i001-pr40-dirty` `8e49eec`, `i006-rec41` `0899ac7`, `i041-index` `faa5732`,
   `main-dirty` `3e07a26`, `n003-dirty` `73ee588`, `n003-head` `66ce21b`, `orphan-i008` `f325ab1`,
   `orphan-i009` `84256f1`, `pre-format` `09f1038`, `qoder-continuity` `fef4875`,
   `r42-dirty` `635467f`, `sim-i006-compat` `7c07539`, `studio-restante` `4061ba6`.
3. **Trabalho integrado nesta rodada:** apenas documentação — `docs/INICIO-AQUI.md`,
   `docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md`,
   `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md`,
   `docs/operacao/RESTAURACAO-POS-FORMATACAO.md`, `docs/README.md`, `docs/contexto/*` e
   `docs/governanca/MAPA-DOCUMENTAL.md`. **Nenhum código foi integrado.** Os três documentos da
   HF-FIRST-01 têm blob **idêntico** ao da branch `feat/hf-first-01-studio-functional`: não há
   segunda integração a fazer.
4. **Trabalho preservado sem merge** (`PRESERVADO_BRANCH_REMOTA`), medido por blob contra a
   `main`: `feat/hf-first-01-studio-functional` `f60a960` (170 arquivos exclusivos, 65 commits),
   `feat/r42-presets-comerciais` `1b2cdbe` (162 arquivos, 50 commits),
   `feat/r4-primeira-campanha-piloto` `eb9c826` (41 arquivos, PR #58 Draft),
   `feat/r41-refinamento-motion-comercial` `de12835` (83 arquivos, PR #59 Draft),
   `codex/n004-campaign-readiness` `a24ec84` (72), `codex/ns001-v29-controlled-production`
   `4482124` (78), `codex/ns001-v291-visual-refinement` `ea9e226` (84),
   `codex/operacao-resultado-24` `2bb1414` (214, PR #34 com CI vermelho),
   `codex/operacao-resultado-26` `3cf2fdc` (214, PR #35 com CI vermelho),
   `docs/future-reanimate-001` `6f60874` (22), `docs/handoff-pos-merge-pr29` `675e2c4` (215) e
   `codex/ai-memory-integration` `ed43716` (177, PR #1 Draft).
5. **Estado das funcionalidades:** Video Studio `ready: true` **depois** de `npm ci && npm run
   build` em `platform/` e `tools/studio/frontend/` e de FFmpeg no PATH (sem isso, `ready: false`
   e 3 erros nomeados). Runtime HyperFrames **ausente** na estação. R4 e R4.1 seguem em avaliação
   humana. R4.2 (Fases A–M e N.1–N.3 concluídas; N.4 e N.5 em `awaiting_validation`) **não**
   integrada. PRs #34 e #35 com CI vermelho, não mescladas. Nenhuma campanha foi publicada.
6. **Procedimento de recuperação:** `git clone` com `core.longpaths=true` e `core.autocrlf=true`
   (ambos obrigatórios por medição), `git fetch origin '+refs/heads/*:refs/remotes/origin/*'`,
   builds de `platform/` e `tools/studio/frontend/`, FFmpeg no PATH, sobreposição de
   `preservacao/2026-12-08/studio-restante/` sobre `.workspace/studio/`, e conferência por
   `MANIFESTO.sha256`. Guia completo: [../operacao/RESTAURACAO-POS-FORMATACAO.md](../operacao/RESTAURACAO-POS-FORMATACAO.md).
7. **Dependências e variáveis:** Node (declarado `>=22 <25`; a estação usou 26.13.1), Python
   3.15.2, FFmpeg/FFprobe, HyperFrames `0.9.103`. Variáveis por nome, **sem valores**:
   `STUDIO_CREDENTIAL_BACKEND`, `STUDIO_CREDENTIAL_STORE_PATH`, `STUDIO_LLM_ENABLED`,
   `STUDIO_LLM_ENDPOINT`, `STUDIO_LLM_MODEL`, `STUDIO_LLM_TEMPERATURE`, `STUDIO_LLM_TIMEOUT_SEC`,
   `STUDIO_MCP_PORT`, `STUDIO_QUEUE_DB_PATH`.
8. **Pacote externo:** `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/`, definido por
   `PACOTE.sha256` e `inventario-pacote.json`. Conteúdo: 2 bundles Git, 3 manifestos publicados,
   originais com fim de linha misto (7 de logs + 2 do Studio), `tmp` essencial, logs e archives
   não publicados, evidências e scripts. **Nenhum destino externo foi autorizado pelo titular**:
   enquanto o pacote não for copiado e conferido fora desta máquina, o veredito permanece
   **GO PARCIAL — BACKUP INCOMPLETO**.
9. **Decisões que dependem do titular:** (a) destino externo do pacote; (b) endereços de e-mail
   pessoais publicados em `origin/main` (5 endereços, 14 ocorrências, 9 arquivos) e o e-mail do
   próprio titular nas duas branches de preservação (500 ocorrências); (c) deploy key com
   permissão de escrita (`Hermes vps 02`); (d) ausência de *required status checks* e de
   *required reviews* em `main` — a disciplina de CI hoje é manual.
10. **Próxima missão de desenvolvimento:** HF-FIRST-01, Fase 1 (primeiro fluxo utilizável no
    Studio), conforme [../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md](../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md).
    Não reativar automações como prioridade.

### Fechamento da rodada (09/12/2026, após o merge da PR #62)

- **Integração:** a PR #62 foi mesclada com merge de 2 pais (sem squash, sem force) e a ponta
  vigente da `main` passou a ser `0823ce354c931b76d0d71d12efedb78da9d27562` — lida por `git ls-remote origin refs/heads/main`,
  com pais `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99, cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7` e árvore idêntica à da head `cc8dc7ae…`. Diff confinado a `docs/`.
- **Relatório final:** [../operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md](../operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md)
  e o estado legível por máquina `backup-state.json`, ambos na branch
  `docs/mkt-backup-01b-fechamento` (PR #63).
- **Medição nova:** as 9 pontas locais divergentes do remoto são **todas** alcançáveis por pelo
  menos uma `refs/heads/*` remota (`56-ALCANCALEBILIDADE-REMOTA.json`), e o pacote externo foi
  reconferido entrada a entrada: **4,947/4,947 entradas recomputadas, 439,211,398 bytes, 0 divergentes, 0 ausentes** (`59-VERIFICACAO-PACOTE-EXTERNO.json`; manifesto
  `f0187961d896`). A cadeia offline B1 → B2 cobre **83 de 86 pontas vivas do remoto cobertas por B1 e B2, 3 fora** dos `refs/heads/*` publicados —
  o bundle 3 é o que fecha essa lacuna (`64-CADEIA-BUNDLES.json`).
- **Veredito inalterado:** **GO PARCIAL — BACKUP INCOMPLETO**. Falta a cópia externa do pacote
  (decisão do titular) e o bundle 3, que só pode ser gerado depois desta publicação porque é
  esta ponta que ele cobre.
## BK-001 — MKT-BACKUP-01: preservação pré-formatação e prova de recuperação (08/12/2026)

Missão de preservação, integração e preparação da estação para formatação. **Nenhuma
funcionalidade nova foi criada nesta rodada** e **nenhuma automação foi expandida**. Veredito
da missão: **GO PARCIAL — BACKUP INCOMPLETO**, porque os dados locais essenciais enumerados em
§K ainda não têm destino independente nomeado pelo titular. O procedimento canônico de
restauração está em [../operacao/RESTAURACAO-POS-FORMATACAO.md](../operacao/RESTAURACAO-POS-FORMATACAO.md).

1. **Preservação remota comprovada.** Treze refs `backup/*-2026-12-08` foram criadas por
   plumbing (sem mover HEAD, sem tocar índice do checkout principal) e estão no remoto, lidas
   por `git ls-remote origin 'refs/heads/backup/*'` em 08/12/2026: `hf004-dirty` `10a905d`,
   `i001-pr40-dirty` `8e49eec`, `i006-rec41` `0899ac7`, `i041-index` `faa5732`,
   `main-dirty` `3e07a26`, `n003-dirty` `73ee588`, `n003-head` `66ce21b`, `orphan-i008`
   `f325ab1`, `orphan-i009` `84256f1`, `pre-format` `09f1038` (2.572 arquivos de evidência +
   dangling), `qoder-continuity` `fef4875`, `r42-dirty` `635467f`, `sim-i006-compat`
   `7c07539`. A integridade do repositório foi reconfirmada nesta rodada com
   `git fsck --connectivity-only --dangling` (rc **0**, 0 links quebrados, 0 objetos
   faltando, 71 dangling) e a presença local de cada tip publicado conferida por
   `git cat-file -e <sha>^{commit}` — **0 ausentes**. Manifesto legível por máquina com esses
   dados:
   `<RAIZ>/.workspace/logs/pre-format-backup/05-MANIFESTO-PRESERVACAO.json`.
2. **Auditoria de branches locais (resposta à Etapa Z).** **47** branches locais classificadas
   contra `git ls-remote --refs origin refs/heads/*`: **37 em sincronia**; **2 com remoto à
   frente** (`docs/i006-consolidacao`,
   `main` — local ancestral, nada a preservar); **1 divergente** (`codex/n003-operational-readiness`
   local `66ce21b` vs remoto `6401bf3` — o tip local está publicado como
   `backup/n003-head-2026-12-08`); **4 locais-only ancestrais da `main`**; **3 locais-only com
   commits exclusivos** (`integration/i006-pr41-reconcile` `0899ac7`,
   `integration/r42-consolidation` `1b2cdbe`, `sim/i006-compat` `7c07539`) cujos **tips são
   byte-idênticos a refs já publicadas no remoto** (verificadas por igualdade de SHA, não por
   nome) — conteúdo preservado, nomes não.
   **Nenhum commit relevante existe exclusivamente nesta estação.**
3. **Automação parada antes da captura.** Os dois jobs agendados do projeto estão
   `enabled: false` com `pauseReason: manual`, e nenhuma porta de Studio estava em escuta no
   momento da medição (Gate G01). Portanto nenhuma automação escreve arquivos do projeto depois
   da captura.
4. **Prova de recuperação a partir do remoto (clone limpo, área isolada).** Em
   `<RAIZ>/.workspace/clones/recuperacao-w` (clone novo da `main`, HEAD `6568f5fe…`):
   - `python tools/run_tests.py --smoke --json` **sem FFmpeg** → exit **1**: 461 testes, 453
     aprovados, 0 falhas, **3 erros**, 5 pulados, 99,96 s. Os três erros nomeados são
     `test_no_audio_injection`, `test_overlay_fade_window` e
     `test_comando_clean_sem_audio_e_sem_legenda` (todos em `test_build_video`), com
     `build_video.DeliveryError: ffmpeg nao encontrado no PATH` em
     `tools/build_video.py:46` chamado por `tools/render_local.py:660` — defeito de ambiente,
     não de código.
   - FFmpeg/ffprobe portátil instalado em `<RAIZ>/.workspace/tools/ffmpeg` (gyan.dev
     9.1-essentials) → `python tools/video_studio.py --check --json` continua `ready: false`
     por falta dos builds (`platformBuild`, `frontendBuild`).
   - `npm ci && npm run build` em `platform/` e em `tools/studio/frontend/` (exit 0, 145
     arquivos em `platform/dist/src` ~11 s; `dist/assets` ~16 s) → `--check` **`ready: true`**
     e smoke **exit 0**: 461 testes, **458 aprovados, 0 falhas, 0 erros, 3 pulados**, 107,149 s.
   - Partição medida do runner nesta base: **smoke 30 / fast 34 / render 25** módulos. O runner
     devolve código ≠ 0 quando há erro (confirmado no passo A) — requisito §24 atendido com
     medição, não com presunção.
5. **Integração documental (Etapa R item 1).** Extraiu-se da branch experimental
   `feat/hf-first-01-studio-functional` (`f60a960`, **sem PR aberta**) apenas três documentos
   de direção, um arquivo por vez (`git checkout <ref> -- <path>`):
   [../INICIO-AQUI.md](../INICIO-AQUI.md),
   [../decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md](../decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md)
   e [../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md](../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md).
   Os 13 `planejamento/R42-*.md` dessa branch **não** foram integrados: descrevem código que
   ainda não está na `main`. Os arquivos de código da branch permanecem preservados na própria
   ref remota, sem merge.
6. **Trabalho não integrado, preservado e pendente de decisão.** `feat/r42-presets-comerciais`
   (`1b2cdbe`, +50 commits sobre a `main`, 0 atrás — conferido por `git rev-list --count`),
   `feat/hf-first-01-studio-functional` (`f60a960`), as PRs Draft abertas **#58** (R4 primeira
   campanha) e **#59** (R4.1 candidato C, empilhada na #58), além de #51, #43, #44, #45, #34,
   #35, #31 e #1. Nada disso é homologado; nada foi mesclado por esta missão além do que cumpriu
   os gates documentais.
7. **Pendência formal (não omitir).** O bundle `git bundle create` de 2026-12-08
   (117.120.269 B, sha256 `982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96`,
   175 refs, `git bundle verify` = ok) e os volumes locais abaixo existem **somente neste
   computador**:

   | Item | Tamanho | Estado |
   | --- | --- | --- |
   | Bundle de preservação | 117.120.269 B | `PENDENTE DE BACKUP EXTERNO` |
   | Logs `.log`/`.err`/`.dmp` de rodadas anteriores | 51.840.547 / 321.073 / 1.013.632 B | descartável com autorização; não versionado |
   | `.workspace/tools/` (ferramentas portáteis) | ~1,86 GB | reinstalável (procedimento publicado) |
   | `.workspace/clones/salao02` | ~2,61 GB | reobtenível do remoto de origem |
   | `.workspace/tmp/` | ~2,10 GB | transitório |

   O titular não nomeou destino externo; por regra da missão, **não se declara a estação pronta
   para formatação** enquanto isso permanecer assim.
8. **Correções de registro feitas nesta rodada.** Afirmativas herdadas de rodadas anteriores
   estavam erradas e foram corrigidas por medição: (a) `scripts/hf.sh` e
   `scripts/hf-project.sh` **existem** em `renderers/hyperframes/scripts/`; (b)
   `tools/station_snapshot.py`, `restore-station.py`, `migrate-station.py` e um
   `requirements.txt` da raiz **não existem** em disco nem em nenhuma ref; (c) o artefato
   `.workspace/tmp/mktbackup/clone-smoke.json` é de **procedência desconhecida** (schema
   `by_category`, stack de pytest, interprete `.workbuddy`, linha `video_studio.py:4132` que não
   corresponde ao arquivo desta base) e foi **desclassificado** como evidência — a prova
   atribuível desta estação é `prova-w/` e `prova-x/` no mesmo diretório.
9. **Limites desta medição.** Os 4 passos de setup foram executados no clone isolado; a `main`
   local do checkout principal continua **atrasada** e **suja** por decisão de estação
   (registrado em rodadas anteriores), e não foi atualizada nem limpa por esta missão. Render
   real de campanha não foi executado aqui; o gate de render continua o runbook Windows.

## I-016F — integração da PR #56 e encerramento de ambiente (05/12/2026)

1. **PR #56 mesclada** pelo titular (autorização específica) em 2026-12-05T20:58:58Z como
   merge commit `8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466` (pais `f8f12093` + `3a454b12`;
   **árvore do merge == árvore da head**; diff head..main: 0 arquivos). Un-Draft via GraphQL
   `markPullRequestReadyForReview` com pré-flight: drift zero, head inalterado, 6/6 checks
   verdes. Branch remota `docs/i016f-fechamento-homologacao` preservada.
2. **CI da rodada, todo verde com `attempt=1` e zero reruns:** pré-merge no head `3a454b12`
   — 6 checks (HyperFrames ubuntu 2,0 min / windows 8,1 min; render real ubuntu 51,0 e 51,5
   min / windows 72,9 e 55,1 min; suítes PR `47561123549`, push `47561082755`, HF
   `47561123542`). Pós-merge na `main` — run `47568523502` (push): render real ubuntu
   61,6 min / windows 73,0 min, 2/2 success. O flake intermitente só-Windows não se
   reproduziu em nenhum dos 12 jobs observados.
3. **Ambiente encerrado com autorização:** worktree `i016f` removida (preflight de 4
   condições, `git worktree remove` sem `--force`); worktree `i015` encerrada em seguida —
   o patch não commitado do `env.sh` foi **preservado antes** em
   `<RAIZ>/.workspace/archives/i015/` (diff +25 linhas, snapshot, manifesto com sha256;
   `git apply --check` validou que continua re-aplicável) e a branch local
   `codex/i015-homologacao-operacional` permanece em `cdd8663`, ancestral da `main`.
   Dumps Crashpad e logs `i015/`, `i016/`, `i016d1/`, `i016d2/`, `i016f/` intocados;
   checkout principal não modificado.
4. **R3 encerrado por decisão do titular: preservar sem promover** — coerente com a
   auditoria T1–T5 (patch redundante na cadeia produtiva). Pendências humanas remanescentes
   desta frente: R1 (contexto não interativo — hipótese), R4 (aprovação comercial do
   NS-001), R5 (required checks da `main`), R7 (D5 + vetor junction).

## I-016F — fechamento técnico das homologações I-015/I-016 (05/12/2026)

> **Nota aditiva (05/12/2026, fechamento):** a restrição "PR Draft própria; sem merge"
> desta seção descreve o escopo da fase de entrega. O titular autorizou un-Draft e merge
> após a revisão, e a PR #56 foi **integrada** como `8cfaea8a` — ver a seção "I-016F —
> integração da PR #56" acima. O texto original permanece como registro da rodada.

Missão documental de consolidação sobre a branch `docs/i016f-fechamento-homologacao`
(worktree `<RAIZ>/.workspace/worktrees/i016f`, base `f8f12093`). PR Draft própria;
**sem merge, deploy, publicação ou agendamento**. Relatório canônico:
[../auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md](../auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md);
procedimento Windows:
[../operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md](../operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md).

**O que ficou comprovado e registrado:**

1. **Render real HyperFrames concluído** na investigação D2 (05/12): job `e9dbea10e478`,
   trabalho `demo-marca-salao`, perfil `instagram-reels-video`, `completed` em ~40 s em
   **sessão desktop interativa normal, sandbox ativo**. Check `90202ea9` `ok=true`,
   `browserSkipped=false`; MP4 h264 1080×1920 30 fps 14 s **sem faixa de áudio**
   (VIDEO CLEAN reverificado por ffprobe independente nesta missão); narração TXT e
   manifesto com hashes conferidos (sha256 recomputados). Studio
   `overallStatus=completed`, `completedCount=1`. A pendência "render real não
   executado" da seção I-016 abaixo está **superada** por essa execução.
2. **Diagnóstico Chrome em três camadas** (preservada a distinção): comprovado = render
   concluído na sessão interativa; fortemente indicado = o contexto de execução do
   processo servidor influencia a falha (`Target closed`, exit `0x80000003`
   STATUS_BREAKPOINT nas 4 tentativas anteriores); **não comprovado** = o mecanismo
   exato do contexto não interativo. Contextos não interativos **não homologados**.
3. **Patch temporário do `env.sh` (worktree i015) auditado: REDUNDANTE** no caminho de
   produção — o MSYS2 converte TEMP/TMP/TMPDIR automaticamente ao spawnar o node nativo
   (testes controlados T1–T5). A afirmação "necessário" do complemento D2 foi retificada
   por nota aditiva. Não promovido, não removido da i015; teste de regressão
   `EnvShNativeTempTest` adicionado a `tools/tests/test_render_hyperframes.py`
   (11 casos: 10 ok + 1 skip habitual).
4. **Contagens reconciliadas sem contradição:** smoke 444 (baseline I-015) → 447
   (pós C1–C3) → 458 → 459 (final I-016, `cb1f97f`); contratos pinam módulos, não casos.
5. **Riscos R1–R7 registrados** no relatório final (Chrome não interativo; execução
   Windows limitada; destino do patch; campanha comercial não aprovada; `main` sem
   required checks; evidências locais não portáteis; D5 + vetor junction da I-015).
6. **Correções documentais simples:** cabeçalho de `PROXIMOS-PASSOS` dizia "PR própria
   ainda não aberta" (superado pelo merge da #53); nota datada no runbook HF-001
   corrigindo a afirmação de que o `env.sh` sobrescreve HOME/USERPROFILE (o commitado
   não redireciona).

**Testes executados nesta missão (05/12, worktree i016f):** `test_render_hyperframes`
11 casos (10 ok, 1 skip), `test_run_tests` 47 ok, probes T1–T5 da Fase B, recomputação
de hashes e ffprobe. **Não executados:** tiers `--fast`/`--render` completos e qualquer
novo render (proporcionalidade; render real já comprovado). Resultados de I-015/I-016
citados acima são históricos, com seus SHAs próprios.

**Pendências desta frente:** revisão/merge da PR Draft (autorização do titular); R3
(destino do patch), R4 (aprovação comercial), R5 (required checks), R7 (D5/junction) —
detalhes e responsáveis no relatório final §8–§9. Evidências brutas em
`.workspace/logs/i015|i016d1|i016d2|i016f/` — locais, não sincronizam.

## I-016 — correção dos P3 da homologação I-015 (D2, D3, D4) — 04/12/2026

> **Nota aditiva (05/12/2026, I-016F):** as frases desta seção de que o render real
> "segue não executado nesta estação" descrevem o estado de 04/12 e foram **superadas**
> pela investigação D2 de 05/12 (job `e9dbea10e478` completed em sessão interativa) —
> ver a seção I-016F acima e o relatório final. O texto original é preservado como
> registro da rodada.

Missão técnica sobre a branch `codex/i015-homologacao-operacional` (worktree
`<RAIZ>/.workspace/worktrees/i015`), nascida sobre `origin/main` `1e8ef73`. A PR própria é a
**#53** (base `main`), criada em 04/12/2026 após autorização do titular, com o CI apurado e
corrigido (abaixo); o titular autorizou a retirada do Draft e o merge, concluídos às
2026-12-04T19:20:22Z. Nada foi publicado, agendado ou implantado.

| Objeto | Valor |
| --- | --- |
| Branch / worktree | `codex/i015-homologacao-operacional` / `<RAIZ>/.workspace/worktrees/i015` |
| Base | `origin/main` `1e8ef73a` (merge da PR #52), ancestralidade conferida |
| PR | **#53**, `state: MERGED`, `isDraft: false`, base `main` |
| Merge commit | `b30e76604f4d03a3e7f11a684b3f258eccc90071`, 2026-12-04T19:20:22Z, merge commit (precedente do repositório) |
| Correção dos P3 | `cb1f97f` — `fix(studio): corrige D2, D3 e D4 pendentes da I-015` (10 arquivos, +317 / −27) |
| Correções de CI | `bcdffdd` (testes de bash independentes de plataforma) e `14375ba` (item `bash` aceito no readiness do E2E de campanha) |
| Commits da branch | `bf100e2`, `674f701`, `e2a4077` (I-015) + `cb1f97f` (correção) + `bb43f84`, `5688e49`, `9ce825f`, `bcdffdd`, `14375ba`, `cdd8663` (registro documental e CI), preservados pelo merge |

**D2 — salvar a partir da Etapa 3 apagava `ideaText` e briefing (corrigido).** Causa confirmada
em código: os botões do stepper chamam `savePlanning({nextStage})`, e `syncPlanningFromDOM()`
lia o DOM sem saber se o painel já estava hidratado nem se o campo existia. Correção: flag
`planningDomHydrated`, guarda `canSyncFields()` e escrita restrita a campos presentes
(`applyText`/`applyFields`) em `tools/studio/ui-sync.js` novo; estado de outro trabalho é
invalidado em `loadPlanningOverview()` e `savePlanning()` recusa gravar sem planejamento
carregado. Verificado no painel: abrir `demo-marca-salao` e clicar "3. Aplicação aos editores"
no mesmo tick do "Reabrir" mantém `ideaText` e `briefing.objective`; editar e salvar persiste.

**D3 — cabeçalho "Conta"/selo HyperFrames com o tenant errado (corrigido).** `syncHeaderTenant()`
lia `#studio-tenant` (id inexistente; o correto é `#studio-tenant-select`) e desistia quando a
lista de tenants ainda não tinha chegado. Agora acerta o elemento e re-tenta por até ~5 s.
Verificado: com "Clínica Vital" selecionada e `demo-marca-salao` aberto, a Conta passa a
"Marca Salão" e o selo a "Motor HyperFrames: pronto para este tenant".

**D4 — `--check` dizia "Ambiente pronto" sem bash (corrigido).** `check_readiness()` ganhou o
item `bash` quando `renderers/hyperframes/node_modules/hyperframes` existe, usando
`render_hyperframes.bash_check()`. Sem `BASH` configurado, o resultado nesta estação é `ready: false`
com ids `['python','node','platformBuild','ffmpeg','ffprobe','bash']` e resumo "Ambiente incompleto:
faltam Git Bash (motor HyperFrames)." — a incompletude aparece antes da fila, não no job. Com
`BASH` apontando para o bash portável descrito em D1, o mesmo comando devolve `ready: true`.

**Testes executados nesta estação (04/12/2026, HEAD `cb1f97f`).** `python tools/run_tests.py
--smoke --json` → **459 total / 458 aprovados / 0 falhas / 0 erros / 1 skip / 125,7 s** (antes
da correção dos P3: 447). Faixas contratuais: `fast` 34, `smoke` 30. Módulos isolados:
`test_studio_ui_sync` 9, `test_studio_readiness` 15, `test_run_tests` 47 — todos OK.
`python tools/video_studio.py --check` executado (reprova por bash sem `BASH`, como esperado).
`node --check` limpo em `app.js`, `planning.js` e `ui-sync.js`; `git diff --check` limpo.
**Não executados nesta estação:** tiers `--fast` e `--render` — o tier de render não foi rodado
aqui porque a rodada não incluía produção de mídia (D1), embora o bash portátil já exista em
`<RAIZ>/.workspace/tools/gitbash` — e, à época, o CI do push não foi conferido por falta de
`gh` e de sessão de GitHub; foi apurado depois, na seção de CI abaixo.

**CI — o que reprovou e como ficou.** O primeiro run da branch já estava vermelho desde a I-015,
embora a `main` em `1e8ef73` passasse. Foram três correções, todas de teste, nenhuma de produção:
(1) `test_candidates_derivam_do_git_do_path` assumia Windows — a derivação a partir do `git` do
PATH só existe no ramo `os.name == 'nt'`; passa a forçar esse ramo e ganhou um caso POSIX;
(2) `test_sem_runtime_hyperframes_nao_exige_bash` assumia que
`renderers/hyperframes/node_modules/hyperframes` não existe, mas o job instala o runtime — o
predicado passou a normalizar separadores nos dois lados;
(3) `test_campaign_studio_e2e.test_01_readiness_check_cli_json_and_utm_localhost_preservation`
exigia exatamente os cinco ids centrais — no tier de render o CI tem o runtime instalado e o
`--check` devolve seis. Resultado medido no head `14375ba`: run de push `47380373890` com
**ubuntu `render real` aprovado em 38m11s e windows `render real` aprovado em 1h0m42s**; no run
do evento `pull_request` (`47380387346`) o ubuntu aprovou em 1h1m0s e o windows ainda estava
pendente no fechamento desta seção. Os demais checks (Astryx, HyperFrames) passaram nos dois
sistemas. Localmente, `--fast` no head `bcdffdd`: 529 total / 528 aprovados / 1 skip / 0 falhas.

**Pendências.** (1) A PR #53 foi **mesclada** pelo titular em 2026-12-04T19:20:22Z (merge commit
`b30e766`), com o CI da `main` verde no mesmo SHA; a branch remota e o worktree `i015` foram
preservados, sem force-push e sem apagar histórico. (2) **D1 reavaliado — não é mais bloqueio de
ambiente.** A frase anterior ("sem bash nesta estação não há render HyperFrames") estava errada:
existe um Git Bash portátil em `<RAIZ>/.workspace/tools/gitbash` (`bash.exe` 5.2.37, MINGW64,
criado em 02/12/2026), só não registrado no `PATH` nem no registro do Windows. Conferido em
04/12/2026: com `BASH` apontando para ele, `python tools/video_studio.py --check --json` devolve
`ready: true` e o item `bash` fica `ok: true`. O que segue **não executado** nesta estação é um
render HyperFrames real — produção de mídia, que depende de autorização do titular. (3) **D5
segue aberto** (lote de exportação vem todo pré-marcado; P3 registrado na I-015, não alterado aqui).

**CI da `main` após o merge (`b30e766`).** Run de push `47407260555` (`render real`): ubuntu
`success` em 1h1m51s (19:20:28Z→20:22:19Z) e windows `success` em 46m13s (19:20:28Z→20:06:41Z).
Run `47407260496` (Astryx): `success` nos dois sistemas. O workflow `HyperFrames 0.9.103` **não
roda em push** — o gatilho é só `pull_request` e `workflow_dispatch` — e passou nos dois
sistemas na PR; `Validar contratos da platform` e `Validar piloto Temporal` são filtrados por
caminho e não foram acionados. Ausência de check não é falha.

## Integrações da `main` entre 02 e 03/12/2026 (#40, #48, #46, #47, #49)

Cinco PRs saíram de "branch" e entraram na base canônica. Todas como **merge commit** (dois
pais, sem squash), com o SHA do head pinado na escrita e o ancestralidade conferida no Git.
HEADs e datas dos merge commits lidos de `git log --first-parent --merges origin/main`:

| PR | Conteúdo integrado | Head | Merge na `main` | Hora (UTC) |
| --- | --- | --- | --- | --- |
| #40 | Consolidação noturna N-001 (era a base desta PR #41) | `577f63ab` | `a89604c` | 02/12 18:05 |
| #48 | I-005 — vivacidade da fila do Video Studio (defeito I-22) | `07b9462` | `823d751` | 02/12 23:01 |
| #46 | HF-006 trilha A | `fa01593` | `ffb397a` | 03/12 03:18 |
| #47 | HF-006 — consolidação de produção HyperFrames | `68761d8b` | `4057729` | 03/12 11:44 |
| #49 | NS-001 HF v1.1 — refinamento visual controlado | `fc98bb8f` | `402670164` | 03/12 14:25 |

**O que isso muda na leitura das seções abaixo:** afirmações como "PR Draft #48", "não
integrado à `main`", "nada foi mesclado", "base `f07c1c9a`/`a89604c`" e "empilhada sobre
`577f63ab`" descrevem a rodada em que foram escritas. A base real desta PR passou a ser a
`main` em `402670164d54`. **Integração de código não é aprovação de conteúdo:** NS-001 HF v1
segue `internal-draft`, nada foi publicado ou agendado, e nenhuma proteção da `main` foi
ativada (opção C, sem required checks).

## N-003 — Consolidação e preparação operacional (02/12/2026)

Missão autônoma de **finalização** (não de feature), autorizada pelo titular sobre a base da
PR #40. Nada foi mesclado, publicado, agendado ou implantado; nenhuma proteção de branch,
secret ou cobrança foi tocada; o estado Draft da #40 não foi alterado.

**Base de trabalho (lida em Git/API nesta estação):**

| Objeto | Valor |
| --- | --- |
| `origin/main` | `f07c1c9a` — inalterada durante a operação (reconfirmado por `git fetch --prune`) |
| PR #40 | `open`, **`draft: true`**, `merged: false`, head `577f63ab`, base `f07c1c9a`, `mergeable_state: clean`, 18 commits / 28 arquivos / +2062 / −74 |
| Branch desta operação | `codex/n003-operational-readiness`, empilhada sobre `577f63ab` (ancestralidade conferida) e nivelada com `origin`; pilha lida com `git log --oneline 577f63ab..HEAD` e `git diff --shortstat 577f63ab..HEAD` |
| PR desta operação | **empilhada em Draft, ainda não criada**: base `codex/nightly-consolidation-20261130`, head `codex/n003-operational-readiness`; conferido na API no fechamento (a lista de PRs mais recentes para em #40). O corpo está pronto e o Submit é do titular (a ferramenta de criação exige confirmação humana) |
| Reconciliação com a `main` (I-012, 03/12/2026) | A PR foi criada (**#41**, Draft) e a branch recebeu `origin/main` `402670164d54` por *merge commit*. Base efetiva da PR: `main`. Os quatro conflitos eram só documentais (`docs/README.md`, `docs/contexto/ESTADO-ATUAL.md`, `docs/governanca/CI-E-PRS.md`, `docs/governanca/MAPA-DOCUMENTAL.md`) e foram resolvidos por análise semântica, preservando o conteúdo das duas linhagens. Faixas medidas na árvore reconciliada: **smoke 29 / fast 33 / render 25 (união 58)**. Teto do job `render real` elevado de 90 para **120 min** |
| Worktree | `.workspace/worktrees/n003` (nome curto: `core.longpaths` segue desconfigurado nesta estação) |

**Entregas de código/teste/CI (commits próprios, todos por push normal):**

- `e1944a9` — quatro defeitos de layout do Studio **medidos em Chromium** corrigidos (duplo
  contêiner de scroll, painel de detalhes fixo, checkbox de 13 px e link de 21 px contra o piso
  de 24 px da WCAG 2.5.8), mais o piso de grade que estourava 320 px:
  `tools/studio/frontend/src/components/WorksAndProjectsTab.jsx`,
  `tools/studio/frontend/src/styles/studio-astryx.css`, `tools/studio/style.css`,
  `tools/video_studio.py`.
- `59c3319` — a **matriz de 7 larguras (320/360/390/430/768/1024/1440) × 3 abas** virou
  assersção do gate de navegador (`tools/tests/ci_studio_astryx_browser.py`, +147/−6). As
  larguras são as exigidas nominalmente pelo briefing, não uma amostra escolhida depois.
- `3002bca` — `timeout-minutes` nos workflows que não tinham e `permissions: contents: read`
  no `video-preview.yml`; `docs/governanca/CI-E-PRS.md` atualizado na mesma entrega. As 21
  referências `uses:` por tag mutável **não** foram pinadas por SHA: mudança de supply chain
  exige decisão do titular.
- `768cb2b` — `tools/release_audit.py` passou a **medir a faixa de áudio no MP4** e comparar com
  a declaração do manifesto (`error AUDIO_DECLARADO_DIVERGE_DO_ARQUIVO`,
  `warning AUDIO_NAO_MEDIDO` quando o ffprobe não mede), com teste determinístico por
  monkeypatch. Antes, um MP4 com trilha AAC sob `allowAudioTrack: false` passava enquanto o
  hash conferisse. Neutralidade verificada no repositório real: saída idêntica antes/depois
  (8 erros `MIDIA_ORFA`, 84 avisos `MIDIA_AUSENTE`).
- `cb4f1c5` — `test_tenant_contracts.test_10` restringe os dois schemas interpretados pelo
  Python (`schemas/brand-kit`, `schemas/guardrails`) ao vocabulário de keywords que
  `tenant_validator` executa de fato; um `$ref`/`anyOf` acrescentado seria ignorado em silêncio.
- `86157c5` — `test_studio_templates.test_05` deixou de comparar a loja inteira da estação com
  `[]` e passou a conferir o projeto do teste mais o conjunto de IDs do depósito; o gate 7
  (`publish_bundler verify --all`) foi reexecutado e registrado como **verde vazio**
  (`checkedCount: 0` não é validação de um pacote real).
- `6e8c125` — `.github/workflows/local-render-validation.yml`: teto do render **45 → 90**,
  porque 45 cancelava o próprio job; `tools/tests/test_ci_workflows.py` (4 testes) trava o teto do
  render, o `timeout` de todo job declarado e as `permissions` de todo workflow, e as faixas
  contratuais subiram para smoke 29 / fast 33.

**Auditorias escritas nesta operação (fontes novas, indexadas em
[../README.md](../README.md) §3):**
[AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md](../auditorias/AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md),
[AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md](../auditorias/AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md),
[AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md](../auditorias/AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md),
[AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md](../auditorias/AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md),
[AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md](../auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md).
A NS-001 recebeu uma seção aditiva com o estado re-lido na API em
[../auditorias/NS-001-PRONTIDAO-COMERCIAL.md](../auditorias/NS-001-PRONTIDAO-COMERCIAL.md) §10, e
a **N-003A** virou pacote de decisão versionado em
[PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md](../auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md)
(estado na API, **8/8 checks `success` no SHA exato `577f63ab`**, procedimento de merge com método e
rollback, plano pós-merge, riscos e o que o merge não resolve). Nenhuma dessas ações foi executada.

**Gates executados nesta estação (evidência em `<RAIZ>/.workspace/logs/n003/`, fora do Git):**
`--smoke` **29** módulos / **443** testes / **442** aprovados / 0 falhas / 1 ignorado / **123,4 s**
(`CP-07m-smoke-after-ci-test.json`); `--fast` baseline 32 / 490 / 0 / 2, após as correções 32 / 506 /
505 / 1, **no head `86157c5` 32 / 508 / 507 aprovados / 1 ignorado / 459,2 s**
(`CP-07k-fast-after-test05-fix.json`) e **reexecutado no head final `6e8c125`: 33 módulos / 512
testes / 511 aprovados / 0 falhas / 0 erros / 1 ignorado / 346,95 s / `ok: true`**
(`CP-07o-fast-6e8c125.json`) — os 4 casos a mais são o módulo `test_ci_workflows`, não teste de
produto novo; o skip é o mesmo de `ebc07da` e `86157c5` e **não tem nome no JSON**, porque o runner
só reporta a quantidade; `--render` **24 / 365 / 363 aprovados / 0
falhas / 0 erros / 2 ignorados / 2.596,4 s / `ok: true`** (`CP-07l-render-86157c5.json`,
`Ran 365 tests in 2595.509s` / `OK (skipped=2)`). A falha que o tier tinha antes
(`test_studio_templates.test_05`) era **ambiental e causada por esta própria sessão**: templates e um
work criados ao operar o Studio no Chromium ficaram em `<RAIZ>/.workspace/studio/` e quebraram a
asserção de lista vazia. Foi corrigida por escopo, não por relaxamento: a asserção agora confere
vazio **no projeto do teste** e conjunto de IDs inalterado, e o `archivesGuard` do JSON fecha com
`filesBefore: 0, restored: [], discarded: []`. As faixas contratuais são **29/33/24 (união 57)**
desde `6e8c125` (tabela de gates em [../governanca/CI-E-PRS.md](../governanca/CI-E-PRS.md)).

**Defeito de CI encontrado e corrigido nesta pilha:** o `timeout-minutes: 45` introduzido em
`3002bca` era menor que a duração medida do próprio job de render (70m29s Windows em `577f63ab`), e
por isso **cancelou** o gate nos heads `ebc07da` e `86157c5` — anotado como "The job has exceeded the
maximum execution time of 45m0s". Elevado para **90** em `6e8c125`, com piso travado por
`tools/tests/test_ci_workflows.py` e a tabela de durações em §7.10 do documento de CI. **Medido na
janela de fechamento (12:54Z): os dois jobs de `6e8c125` fecharam `success`** — Ubuntu 40m21s e
Windows 58m18s. Isso valida a correção em CI nos dois sistemas, mas **não declara CI verde da
pilha**: os pushes dos commits só-documentais (também medidos — cada um dispara dois jobs de render,
todos `in_progress` na leitura) não concluíram e nenhum check `pull_request` existe antes do Submit
da PR (§7.12).

A cadeia canônica **não fecha verde nesta estação por estado de disco**: `release_check.py
--skip-ts --json` devolve `ok: false` com 4 de 9 gates e aborta em `workspace_doctor`, cujos 8
erros `MIDIA_ORFA` apontam para `.workspace/archives/operacao-resultado-23/…` da **raiz principal**
(o doctor é escopado à estação, não ao worktree). Remover essas mídias não é autorizado, então os
gates 6–9 foram corridos individualmente: `release_audit --strict` reprovando pelos mesmos 8
`MIDIA_ORFA` e 84 `MIDIA_AUSENTE` do baseline (as três corridas compartilham o SHA-256
`e14cb4a5…`), `publish_bundler verify --all` `ok: true` com `checkedCount: 0` (estação sem bundles
é ok por desenho), `--fast` acima e `python -m unittest discover -s tests/e2e -v` com
`Ran 5 tests in 34.304s / OK`. Nada disso autoriza concluir que o gate de áudio foi exercitado com
mídia real na estação: a prova da correção é o teste do §5 da auditoria de QA, que mede divergência
declarada × arquivo sem depender de FFmpeg.


**Achados que permanecem abertos (registrados, não corrigidos nesta janela):**

- `tools/run_tests.py` **não** define nem encaminha `REQUIRE_RENDER`: `--render` pode terminar
  `ok: true` sem exportação real numa estação sem FFmpeg. O CI não tem essa brecha porque fixa
  a flag no passo de suíte completa.
- `tools/produce_video.py:390-398` emite `failureCode: null` no caminho de exceção do perfil
  (`:689-698`): a razão da falha só existe como texto humano em `error`.
- **Loja do Studio compartilhada por estação — asserção corrigida em 02/12/2026.** O Video Studio
  tem uma loja por estação (`<RAIZ>/.workspace/studio/`), e uma asserção do tier `--render` lia esse
  estado real: operar o Studio à mão na mesma worktree entre execuções do gate gerava vermelho sem
  regressão (provado nesta janela, §6 da auditoria de QA). `test_studio_templates.test_05` não
  compara mais o depósito inteiro com `[]`: confere vazio **no projeto do teste** (o campo `project`
  que a captura grava) e o conjunto de IDs do depósito inalterado. A porta continua aberta para uso manual — a loja é da
  estação — mas o gate parou de ficar vermelho sem regressão. Prova: com um template decoy plantado
  em `.workspace/studio/templates/`, a forma antiga reprovaria e a nova passou
  (`Ran 1 test in 7,300s / OK`); depósito limpo, módulo `Ran 6 tests in 71,648s / OK`, zero skip.
  Ver §10 da [auditoria de QA audiovisual](../auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md).
- O gate 7 da cadeia (`publish_bundler.py verify --all`) **aprova sem verificar nada** numa
  estação sem bundles: `{"ok": true, "checkedCount": 0}`. É o comportamento declarado pelo próprio
  código (`tools/publish_bundler.py:594`), **e é contrato com teste próprio** —
  `test_publish_bundler.py:334` asserta `checkedCount: 0` com `problems: []`. Por isso não foi
  alterado nesta janela: injetar aviso no caso vazio é mudança de semântica de gate, na mesma família
  do item 1. O que cobre o empacotamento são `test_11` (bundle real verificado, hash batendo com o
  `pack`) e `test_12` (ZIP adulterado reprova com `HASH_DIVERGENTE` e `exit 1`), ambos no tier
  `--fast`; `tools/release_check.py:313-314` já expõe `checkedCount` no resumo do gate. Falta ao
  fechamento uma execução com bundle em disco, que depende da aprovação humana das campanhas.

- Nenhum `.mp4` das entregas está versionado (`git ls-files "*.mp4"` = 0) e esta worktree não
  tem mídia em disco (`find 02-reels-shorts/deliveries -name "*.mp4"` = 0): a estação que
  renderizou é a única detentora da prova audiovisual, e o `release_audit --strict` não a
  substitui num clone limpo.
- A `main` segue sem required checks (opção C decidida pelo titular), e os workflows do
  `Salao02` usam `[skip actions]` no histórico recente — "merge limpo" não é "CI validada no
  SHA de destino".
## I-005 — Vivacidade da fila do Video Studio (02/12/2026)

Base verificada desta seção: `origin/main` @ `a89604c5b5a861e9a2e80a74135e1a876ec038e8`
(merge da PR #40, 02/12/2026). Branch: `codex/i005-queue-liveness` · **PR #48** · Estado à época: **implementado e testado na
branch; não integrado à `main`.** **Superado:** a #48 foi mesclada na `main` em `823d751`
(02/12 23:01Z), então `tools/tests/test_studio_queue_finalization.py` já é código da base — é
por isso que a banda `--render` desta árvore tem 25 módulos e não 24.

- **Defeito I-22 corrigido:** exceção não prevista na fase de finalização de um render não
  deixa mais o item preso em `running`. `run_once` captura, registra o traceback e liquida o
  item pelo critério de evidência já usado no restart — promoção comprovada → `completed`;
  sem prova → `interrupted` com `EXECUTION_ABORTED` (ou `INTERRUPTED_INCONCLUSIVE` na
  reconciliação), inclusive quando a gravação do artefato de status também falha.
- **Escopo da liquidação é por item:** um `running` de outra tentativa viva não é rebaixado,
  e item já terminal não é reescrito por erro posterior.
- **Nova suíte:** `tools/tests/test_studio_queue_finalization.py` (9 testes), registrada em
  `RENDER_MODULES` — faixas passam a **smoke 28 / fast 32 / render 25 (união 57)**.
- **Não alterado:** arquitetura audiovisual, motor HyperFrames, contrato de entrega, política
  VIDEO CLEAN, `autoPublish`, produção de outras frentes. `recover_on_startup` continua a via
  para o processo inteiro morto.
- **Persiste fora do escopo:** watchdog para ausência de progresso (hang sem exceção).
- Evidência, causa raiz, RED/GREEN e o incidente de limpeza com junção (FFmpeg) em
  [../auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md](../auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md).

## N-001 — Consolidação pós-integração da pilha HyperFrames (01/12/2026)

A pilha documentada nas seções HF-001 → HF-005.9 **foi integrada**. Os relatos anteriores a
este ponto descrevem o mundo pré-merge e não devem ser lidos como estado atual.

**Integração confirmada por ancestralidade no Git e pela API (merge commit, não squash):**

| PR | Branch | SHA publicado | Merge commit na `main` | Integrado em |
| --- | --- | --- | --- | --- |
| #36 | `codex/hyperframes-core-migration` | `fc6e7078` | `3235d838` | 2026-11-30T23:18:36Z |
| #37 | `codex/hyperframes-creative-hf004` | `42555049` | `a9b49a43` | 2026-12-01T00:30:40Z |
| #38 | `codex/hyperframes-hardening-hf005` | `d9182ce8` | `f07c1c9a` | 2026-12-01T01:41:47Z |

- **Motor audiovisual:** `renderers/hyperframes/` está na `main`, com `hyperframes` e
  `@hyperframes/producer` fixados em `0.9.103` (`renderers/hyperframes/package.json:10-11`) e
  `renderers/hyperframes/hyperframes.lock.json`. Decisão vigente: MKT-VIDEO-003.
- **CI:** os seis workflows de `.github/workflows/` estão versionados na `main`, incluindo
  `hyperframes-validation.yml` — que as seções HF-005.5/HF-005.9 descreviam como ausente da
  branch padrão e indisparável. Esse bloqueio estrutural está **superado**.
- **Contagens reconfirmadas por leitura de código nesta base (01/12/2026, sem execução de
  testes):** 5 tenants, 14 campanhas (`tenants/*/campaigns/*.json`), 9 gates
  (`tools/release_check.py:321-331`), 8 domínios (`tools/release_audit.py:82-91`), 7 lentes
  (`tools/editorial_qa.py`), faixas da suíte Python **smoke 27 / fast 31 / render 24**, união
  das faixas **55 módulos** (`tools/run_tests.py::partition_modules`). Os números 25/29/22/51
  citados em `README.md` e `docs/governanca/CI-E-PRS.md` são da base `05ca7fa` (22/11) e estão
  defasados; foram corrigidos nesta operação.
- **Proteção da `main` (consultada na API em 01/12/2026):** force-push bloqueado, exclusão da
  branch bloqueada, `enforce_admins: true`; **sem required status checks e sem revisão
  obrigatória** — é a **opção C** decidida pelo titular. Proteção não equivale a gate
  obrigatório: nenhum check é exigido para mesclar.
- **CI pós-merge na `main`: VERDE, 4/4 checks em `f07c1c9a`** (consultado na API às
  02:48Z de 2026-12-01): `ubuntu-latest · Astryx Studio Frontend` e
  `windows-latest · Astryx Studio Frontend` (run `46555396266`, success 01:45Z) e
  `ubuntu-latest · render real` (02:41:26Z) + `windows-latest · render real` (02:45:16Z)
  (run `46555396315`, ~63 min). Nos merges anteriores: `3235d838` com 3 runs de push verdes
  (render real, Astryx e contratos da platform) e `a9b49a43` com 2 runs verdes. Nenhum check
  falhou; não houve necessidade de correção na `main`.
- **Atraso das estações:** na abertura desta operação o checkout principal desta máquina
  estava em `7f1c7ff`, **151 commits atrás** de `origin/main`. Documento antigo ≠ integrado:
  conferir `git fetch` antes de afirmar estado.
- **Portabilidade descoberta (Windows):** a criação de um worktree em
  `<RAIZ>/.workspace/worktrees/<nome>` falhou com `Filename too long` até que o nome do
  diretório foi encurtado. O caminho versionado mais longo tem 170 caracteres
  (`platform/examples/execution-packages/execution-multitrack-hub-...beat-plan.execution-package.json`);
  somado ao prefixo do worktree, estourou o `MAX_PATH` de 260. `core.longpaths` **não** está
  configurado no repositório. Consequência prática: nomes de worktree precisam ser curtos, ou
  `core.longpaths=true` precisa constar do onboarding. Registro em
  [../governanca/CI-E-PRS.md](../governanca/CI-E-PRS.md) §7.
- **Preservado, não corrigido:** `tools/render_local.py` modificado e arquivos não rastreados
  de NS-001/Op-24 no checkout principal, além das worktrees `hf001`, `hf004`, `hf005`,
  `ns001v2`, `op24`, `op26`. Nenhuma dessas alterações foi sincronizada, integrada ou descartada
  por esta operação.
- **Fora do escopo desta operação:** merge na `main`, push na `main`, force-push, rebase,
  exclusão de branches/worktrees/mídias, alteração de proteção, secrets, publicação,
  agendamento, aprovação editorial e geração de mídia paga.

### Políticas vigentes conferidas contra código (N-001, 01/12/2026)

- **MKT-VIDEO-002 (VIDEO CLEAN) — alegações confirmadas.** A flag `--clean` existe em
  `tools/produce_video.py`, `tools/render_pipeline.py`, `tools/render_local.py`,
  `tools/render_hyperframes.py`, `tools/studio_queue.py` e `tools/video_studio.py`; os testes
  citados pela decisão existem (`tools/tests/test_build_video.py:140`
  `CleanModeContractTest`, `tools/tests/test_render_pipeline.py:1170`
  `test_20_clean_render_sem_srt_e_sem_legendas_queimadas`); o primeiro caso
  `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v28/` está versionado.
  `WORKFLOW.md` e `AGENTS.md` da `main` já descreviam a política vigente.
- **MKT-VIDEO-003 — alegações confirmadas**, com o estado de integração atualizado na própria
  decisão (pins `0.9.103`, adaptador `tools/render_hyperframes.py`, gate `hyperframes-validation.yml`).
- **MKT-BRAND-001 — referência dangling corrigida:** o "documento espelho"
  `docs/contexto/IDENTIDADES-MARCA-SALAO-MEU-SALAO.md` não existe em nenhum ref remoto; errata
  aditiva declara a decisão como fonte canônica. **Nenhuma identidade, nome de PWA ou copy foi
  alterado** por esta operação.
- **Instruções defasadas que induziriam mídia incompatível — corrigidas nesta base:**
  `02-reels-shorts/README.md` (pedia "legendas visíveis sincronizadas (.srt)" como padrão de
  entrega), `00-briefings/TEMPLATE-BRIEFING.md` (campo "Legendas: visíveis no vídeo e `.srt`"),
  `.github/PULL_REQUEST_TEMPLATE.md` e `.github/RELEASE_TEMPLATE.md` (checklist exigindo
  `.srt` sincronizado). Todos passaram a enunciar VIDEO CLEAN com o caminho legado explícito para
  campanhas antigas. As skills do projeto (`.agents/skills/{campaign-factory,brand-visual-compliance,creative-director,storyboard-motion-director}`)
  já estavam alinhadas — conferido, sem edição.
- **Divergências registradas, não corrigidas (exigem decisão do titular):**
  (a) `tools/edit_link_reel.py` queima legenda (`:84`) e injeta faixa muda `-map 2:a -c:a aac`
  (`:91-96`), violando VIDEO CLEAN; está marcado **LEGADO — não editar** em
  `docs/migracao-hyperframes/INVENTARIO-FUNCIONAL.md:51` e `INVENTARIO-DOCUMENTAL.md:53`, com
  entrada no backlog desde `docs/auditorias/AUDITORIA-PROJETO-2026-11-22.md`;
  (b) os artefatos do mesmo experimento (`templates/reel_link_overlay/`,
  `04-legendas/roteiro_enviar_link.srt`) são produto da política anterior e permanecem válidos
  como histórico; (c) padrão `requireSrt` de tenants novos (**A-15**), abaixo; (d) estações
  atrasadas carregam um `AGENTS.md` da política antiga — o checkout principal desta máquina em
  `7f1c7ff` instruía legenda queimada + SRT obrigatório, exatamente o texto que a `main` já
  superou. Sincronizar por Git resolve; nada foi feito no checkout principal.

### Auditorias próprias desta operação (N-001)

- **Arquitetura e duplicações (A-10):**
  [../auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md](../auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md)
  traz o mapa de módulos com tamanhos medidos, as direções reais de dependência
  (`render_local` importado por 48 módulos, `build_video` por 27; fronteira `platform/` ↔ `tools/`
  é de **processo**, não de import) e a resposta às quatro duplicações históricas. Conclusões que
  mudam a leitura anterior: **os três motores de render convivem por decisão** (o problema são seis
  entry points ad-hoc sem portão, não a coexistência); **a verificação de VIDEO CLEAN não é tripla,
  é um leque de sete fronteiras** e deve permanecer; a duplicação com risco real é
  `build_video.transactional_export` (**`:222`**) não ter backup/rollback/lock onde
  `render_local.promote_with_backup` (`:695`, lock em `:487`/`:60`) tem; e o mini-validador Python
  **não duplica** o Ajv — valida objetos diferentes, com 15 keywords JSON Schema ausentes do corpo
  (`tenant_validator.py:94-153`) que hoje nenhum dos dois schemas do repositório usa.
- **Mídias órfãs e gates (A-06):**
  [../auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md](../auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md)
  prova por ffprobe e por leitura do gate que as oito mídias são artefatos locais de estação cuja
  classificação é efeito do desenho do doctor (varre só `02-reels-shorts/deliveries/<tenant>/<slug>/`,
  `workspace_doctor.py:69,:455`), com ponto cego de extensões (`:77`). Nenhum arquivo foi movido ou
  apagado.
- **Terceiros, licenças e portabilidade (A-07/A-11/A-12):**
  [../auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md](../auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md)
  mede localmente, sem rede, o que está versionado: GSAP **3.15.0** sob Standard License em 4 cópias
  idênticas (`4408f4ab…`) mais uma 5ª divergente fora da árvore de render; Arimo OFL 1.1 com
  `ARIMO-LICENSE.txt` repetido em 3 pastas; histogramas dos 4 `package-lock.json` — LGPL apenas nos
  binários opcionais `@img/sharp-libvips-*` e MPL apenas em `lightningcss`; `hyperframes 0.9.103` é
  **Apache-2.0** no lock, mas **`@hyperframes/producer` não tem campo `license`** → UNCONFIRMED; FFmpeg
  9.1 self-reportado GPL-3.0+ com **checksum não pinado** no bootstrap; e **22 dos 31** diretórios de
  skills sem entrada no `skills-lock.json`. Achado novo de nomenclatura: `compose.mjs:372,378` registra
  o Arimo sob o nome `"Arial"`, enquanto `compositions/marca-salao/card-1.html:9,15` usa
  `"Marca Salão Sans"` — os 5 brand-kits declaram `"Arial"` em `brand-kit.json:34`. Nada foi alterado:
  é decisão de marca, não técnica.
- **Pipeline operacional, multi-marca e NS-001 (CP-08):**
  [../auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md](../auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md)
  executa `factory_cli list`/`pipeline --all --skip-render` e `release_audit` nesta estação: 5 tenants e
  14 campanhas passam nos 9 stages, com **10 entregas de 0 faixas de áudio e 4 com faixa silenciosa
  `anullsrc`** (Multitrack Hub declara `allowAudioTrack: true`) — todos os 14 manifestos ainda exigem
  `.srt`, a pendência **A-15**. O `release-gate` reprova **só por estado de estação**: 8 × `MIDIA_ORFA`
  (as mídias de `operacao-resultado-23/24` do item A-06 acima) e 84 × `MIDIA_AUSENTE` (as cópias de
  `.workspace/archives/` das campanhas não existem nesta máquina); o CI com o mesmo `--strict` passa
  porque `_check_manifest_integrity` retorna vazio sem archives (`release_audit.py:602-607`). Achados
  novos: existem **dois objetos NS-001** — a campanha da fábrica (6 cenas/30,0 s) e a peça de revisão
  Studio Bella (7 cenas/47,0 s, que é a aprovada em 24/11) — e **`tools/script_to_subtitles.py` não tem
  nenhum importador** no repositório. Estado do app re-medido pela API: **PR #74 em rascunho** com
  landing + UTMs + `registration_completed`, **sem check-runs na head** (a head `41dd4a08` é um commit
  documental com `[skip actions]`; a CI do repositório rodou 5× na branch, todas `success`, inclusive no
  último commit técnico `d328883f`) e **não mesclado**; produção
  ainda com `/conheca-a-agenda` **404** e a home sem nenhuma ocorrência visível de "Marca Salão".

### Estado da estação e do ambiente (N-001, 01/12/2026)

Medido por execução nesta máquina, não presumido:

- **O checkout principal está 151 commits atrás de `origin/main`** (`main` local em `7f1c7ff`,
  remoto em `f07c1c9a`). Consequência prática: a árvore de trabalho do principal **não contém
  `renderers/`**, então o runtime HyperFrames não existe em nenhum checkout desta estação — nem no
  principal, nem na worktree desta operação (falta `npm install` em `renderers/hyperframes/`).
- **A atualização do principal foi deliberadamente não executada.** A árvore guarda trabalho alheio não
  publicado: `tools/render_local.py` modificado e arquivos não rastreados
  (`02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, quatro entregáveis em `04-legendas/`,
  `skills-lock.json`, `.qoder/`). Um fast-forward aqui poderia sobrescrever isso, e a operação não tem
  autorização para tocar estado de outra sessão. A modificação em `render_local.py` é uma cadeia de
  legendas que acrescenta `scale=out_range=limited,format=yuv420p` depois do `subtitles` (observação de
  outra sessão sobre o FFmpeg 9 remarcar o quadro como full-range). **Correção de 01/12/2026:** a cadeia
  **já está integrada em `origin/main`** (`tools/render_local.py:638` e `:641`, com o mesmo comentário),
  em forma mais geral — o remoto tem o ramo `if burn_captions:` e um `else` que aplica a mesma conversão
  sem legenda. A edição local acrescenta linhas idênticas às do remoto sobre uma base 151 commits mais
  antiga, ou seja: é **redundante em relação ao remoto**, não trabalho perdido. Esta operação não a
  executou nem moveu nada. Decisão pendente do titular: ao atualizar o principal, descartar a edição
  local conferindo antes se o diff da sessão restante não contém mais nada (hoje contém só isto).
- **Ferramentas locais:** FFmpeg/FFprobe 9.1-essentials_build (gyan.dev) em
  `<RAIZ>/.workspace/tools/ffmpeg/`, compartilhados com as worktrees pela consulta à raiz principal;
  Python 3.15.2 e Node 26.13.1 ativos, enquanto o CI declara 3.12 e Node 22/24.
- **Áreas de trabalho:** `git worktree list` mostra o principal mais sete worktrees (`hf001`, `hf004`,
  `hf005`, `n001`, `ns001v2`, `op24`, `op26`). Esta operação só criou e só operou `n001`.
- **Arquivos auxiliares:** `<RAIZ>/.workspace/archives/` tem 34 arquivos no principal; a worktree `n001`
  não tem `.workspace/archives/` próprio — por isso o `archivesGuard` do runner fotografou 0 masters
  quando executado dali.

**Pendências humanas vigentes (não resolvidas por esta operação):** A-03 destino/CTA da NS-001;
A-07 Arial × Arimo e licenças; A-15 padrão `requireSrt` de tenant novo × VIDEO CLEAN;
A-06 destino das oito mídias órfãs (reintegrar #1–#2, arquivar #3–#8 — só com autorização);
aprovações estética/editorial/comercial das peças; decisão 7 da
NS-001; configuração definitiva de required checks (opção A); remoção de caches legados (B29).

## HF-005.9 — diagnóstico, regressão ampliada e pilha de PRs (30/11/2026)

> **Errata (01/12/2026).** Esta seção é o registro da rodada de 30/11 e foi preservada como
> escrita. Três afirmações dela não descrevem mais a `main`: (a) "`main` permanece em
> `7f1c7ff` e intocada" — a pilha foi integrada em `3235d838`, `a9b49a43` e `f07c1c9a`;
> (b) "**Integração:** NÃO CONCLUÍDA. PRs #36–#38 seguem Draft; nenhum merge na main" — as três
> PRs foram mescladas por merge commit; (c) "`main` sem branch protection/rulesets" — a
> proteção da opção C está ativa (force-push e exclusão bloqueados, `enforce_admins: true`,
> sem required checks). O estado vigente está na seção N-001 acima.

Fonte canônica: [../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md).
Trabalho em worktrees existentes sob `<RAIZ>/.workspace/worktrees/`. `main` permanece em
`7f1c7ff` e intocada.

- **Run causal:** `46344488611`, SHA `8b3557d8`, `completed/failure`; passo 27 de revisão/ZIP
  falhou com `IndentationError` no Windows e Ubuntu; passos 28–37 pulados.
- **PR #36:** SHA publicado `fc6e7078ef2fac6329cf57b6ba6203a9c204785a`, Draft. FFmpeg
  explícito nas fixtures, FFprobe canônico e raiz explícita nas provas HTTP; sete provas
  legadas verdes. **CI do SHA final verde:** 10/10 check-runs success (frontend, platform e
  render real Windows/Ubuntu).
- **PR #37:** SHA publicado `42555049cd21e732e6817d465eddb35576370981`, Draft. `uniqueItems`
  efetivo, fixtures portáteis, persistência de renderer isolada e #36 incorporada por merge
  normal. Sete provas legadas verdes; **CI do SHA final verde:** 6/6 check-runs success
  (frontend e render real Windows/Ubuntu).
- **PR #38:** Draft; merge de fechamento `fa6413b0c2b4b38600d83a1097602082e8b9e6d9`
  (incorpora `4255504`) seguido de commits documentais; push normal concluído
  (`5929b27..950da95`). Sete provas HTTP legadas revalidadas no merge `fa6413b`, todas
  exit 0. **CI do SHA final verde:** 8/8 check-runs success (HyperFrames, frontend e render
  real Windows/Ubuntu, incluindo a prova de cortes). O SHA anterior falhou no CI Windows na prova de cortes (`color_signature`); a
  divergência de pixel não foi reproduzida localmente e não autoriza enfraquecer a
  asserção.
- **Regressões locais no fechamento:** render completa **PASSOU**: 365 testes, 364
  aprovados, 1 skip, zero falhas/erros, exit 0 em 2948,205 s. Fast mesclada **PASSOU**:
  494 testes, 493 aprovados, 1 skip, exit 0 em 385,355 s. A primeira tentativa de render
  havia sido interrompida por timeout do runner, sem veredito.
- **Studio responsivo:** nove páginas × seis larguras (320/360/390/414/768/1440), zero
  overflow documental e zero erros de console/página; capturas críticas inspecionadas.
- **H.264 sintético:** **BLOQUEADO** após duas tentativas com o Chromium fechando em
  `Target.setDiscoverTargets`; MP4, FFprobe, duração e detector de frames não executados.
- **Auditoria estrita de mídia:** reprovada por oito `MIDIA_ORFA` preexistentes; 84 warnings
  `MIDIA_AUSENTE`. Nenhum arquivo removido.
- **Supply chain:** nenhum `pull_request_target`; permissões padrão de workflow em leitura;
  `main` sem branch protection/rulesets; actions por tags mutáveis, Playwright sem pin e
  ausência de lock Python/notices consolidados.
- **Integração:** **NÃO CONCLUÍDA**. PRs #36–#38 seguem Draft; nenhum merge na main, rebase,
  force push, deploy ou publicação. Aprovações visual/editorial/comercial, decisão
  Arial/Arimo e proteção da `main` continuam humanas e pendentes.

## HF-005.5 — CI readiness e preparação de integração (29/11/2026)

Branch `codex/hyperframes-hardening-hf005`, worktree
`<RAIZ>/.workspace/worktrees/hf005`; HEAD de auditoria
`16e62214bd09cd84b81a994c6ea18f60c2ff2919`; `main` `7f1c7ff` intocada. **Sem merge,
deploy, publicação, agendamento, PR, force push ou ativação de gatilho.**

- **Git:** HEAD local = `origin`; árvore limpa; `main` é ancestral (0 atrás); 69 commits
  à frente no HEAD de auditoria (HF-001 38, HF-004 8, HF-005 23, mais os commits
  documentais); 540 arquivos, 75.101 inserções, 3.911 remoções na auditoria; `git
  merge-tree` sem conflitos. Worktrees preservadas.
- **Workflow:** `.github/workflows/hyperframes-validation.yml` só tem
  `workflow_dispatch`, está ausente de `origin/main` e **não pode ser disparado** nesta
  configuração. Estrutura, Node 22, Python 3.12, HyperFrames 0.9.103, FFmpeg e permissões
  `contents: read` conferidos por inspeção; parser/Actions não executado.
- **Lacunas de CI:** sem `pull_request`, sem `timeout-minutes`, sem passo dedicado da
  matriz `network-guard.test.mjs`; comentário do invariante fala `.mp4/.png`, código
  verifica `.mp4/.wav`. Proposta mínima: `pull_request:` + `workflow_dispatch:`, sem
  filtro inicial de paths; não aplicada.
- **Linux:** **NÃO EXECUTADO**. WSL não instalado, sem distro, Docker ou Podman; Node 22 e
  Python 3.12 ausentes. Nada foi instalado; o teste de ramo Linux simulado não é validação
  Ubuntu.
- **Windows:** guarda 5/5, Chrome completo 158.0.8127.89 com sandbox, wrapper 0.9.103 e
  precedência de `HYPERFRAMES_BROWSER_PATH` confirmados. Logs em
  `.workspace/logs/hf005/hf0055-*.log`.
- **Baseline:** 486/486 preservado por evidência da HF-005.4 (398,024 s); sem alteração de
  código, a suíte completa não foi reexecutada.
- **Segurança:** guarda cobre wrapper/adaptador; CLI direta continua sem guarda; loopback
  por porta registrada; sem segredos e com permissão de leitura. Nenhuma cobertura universal
  ou paridade Linux declarada.
- **PR:** proposta em
  [HF-005-5-PROPOSTA-PR.md](../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md); três PRs
  staged A/B/C recomendados, com alternativa cumulativa e rollback por revert do merge.
  **Nenhuma PR aberta.**
- **Cache:** 324.418.224 + 750.651.223 bytes, sem escrita nova; **B29** segue bloqueado.
- **Push:** normal, sem force, após o commit documental; HEAD local = `origin` (conferir
  `git log -1`). O push inicial foi bloqueado pelo sandbox no credential helper e repetido
  com acesso amplo; nada foi enviado na primeira tentativa.
- **Aprovações visual/editorial/comercial e decisão Arial/Arimo continuam PENDENTES.**
- **Integração NÃO CONCLUÍDA.**

## HF-005.4 — desbloqueio final e prontidão de integração (29/11/2026)

Branch `codex/hyperframes-hardening-hf005`, worktree
`<RAIZ>/.workspace/worktrees/hf005`; runtime 0.9.103; `main` intocada. **Sem merge,
deploy, publicação, agendamento, PR ou force push.**

- **B28 corrigido:** o `chrome-headless-shell` 158.0.8127.88 aborta no Windows com
  `2147483651` (`0x80000003`) quando o sandbox está ativo. O Chrome completo instalado
  158.0.8127.89 funciona com os mesmos argumentos. `config/env.sh` passou a preferir o
  Chrome do sistema no Windows, preservando `HYPERFRAMES_BROWSER_PATH` explícito e sem
  desativar o sandbox. Detalhe: [HF-005-4-RELATORIO-DESBLOQUEIO.md](../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md).
- **Studio:** exportação única `completed`; o teste que falhava passou em **150,252 s**
  (1 teste, `OK`). Log: `.workspace/logs/hf005/hf0054-studio-fixed.log`.
- **Guarda:** 5/5 testes; novas asserções de registro, isolamento, exposição e teardown.
  Laboratório real manteve B com **zero** requisições. Log:
  `.workspace/logs/hf005/hf0054-loopback-lab.log`.
- **Regressão `--fast`:** **486 testes, 0 falhas, 0 erros, 0 skips**, 486/486 em
  **398,024 s**, exit 0. Log: `.workspace/logs/hf005/hf0054-suite-full.log`.
- **CI:** workflow só `workflow_dispatch` e ainda ausente da branch padrão; sem `gh`,
  token ou PR autorizado. Windows/Ubuntu **NÃO EXECUTADOS**; não há paridade declarada.
- **Cache externo:** legado de 324.418.224 bytes (`hyperframes`) e 750.651.223 bytes
  (`puppeteer`) permanece fora da raiz; **BLOQUEIO B29** declarado. Nenhuma escrita nova
  foi observada após as execuções desta rodada; o cache novo fica em `.workspace`.
- **Push:** normal, sem force, após os commits seletivos; HEAD local = origin
  (`git log -1`).
- **Preservados:** MP4 `0f006ef5…f9b0a6` (5.286.851 bytes), ZIP `8e11253f…bcd3`
  (5.753.733 bytes) e composição nativa `cc36aeab…c9c3` (23 arquivos).
- **Aprovações visual, editorial e comercial continuam PENDENTES.**
- **CLI direta:** `npx hyperframes` fora do wrapper/adaptador continua sem guarda;
  cobertura universal **BLOQUEADA**, sem nova alegação.

## HF-005.3 — endurecimento residual RIP-02 e auditoria noturna (29/11/2026)

Branch `codex/hyperframes-hardening-hf005`, worktree
`<RAIZ>/.workspace/worktrees/hf005`; HEAD de partida
`3ee5f40c8939c0ef0220b77f78f0c22edc88f38b`; `main` intocada. **Sem merge, deploy,
publicação, agendamento, serviço pago ou alteração de credencial.** Runtime 0.9.103.

- **RIP-02 residual:** cada `puppeteer.launch` agora tem proxy e allowlist próprios;
  `page.goto` associa o guard ao navegador correto; só HTTP loopback na porta exata é
  encaminhado; `CONNECT`/WebSocket/HTTP externo e portas não registradas continuam 403.
  Testes `network-guard.test.mjs`: **5/5, 0 fail**, exit 0.
- **Prova real A/B:** Chromium real com A autorizado e B não autorizado; IPv4, `localhost`,
  `[::1]`, portas alternativas, redirect, fetch/img/CSS/script/import/WS/iframe e
  subcomposição. B recebeu **zero** requisições (`bHitCount: 0`); C e D não entregaram
  conteúdo A/B. Log: `.workspace/logs/hf005/hf0053-loopback-lab.log`.
- **Adaptador:** `check` real no projeto nativo passou com `ok=true` e hash
  `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3` (23 arquivos);
  `check` do projeto gerado carregou A e negou B, com exit 1 apenas pelos probes 403.
- **Ambiente:** `config/env.sh` deixou de redirecionar `HOME`/`USERPROFILE` (Chrome 158
  travava) e confinou `HYPERFRAMES_CACHE_DIR` em `.workspace`. `scripts/hf.sh` executa o
  binário local com o preload da guarda; `--version` = `0.9.103`, exit 0.
- **Resíduo:** chamada arbitrária a `npx hyperframes` fora do wrapper/adaptador continua
  sem guarda; registrado como **BLOQUEADO**, não como cobertura universal.
- **Video Studio:** suíte com FFmpeg **54 testes, 1 falha, 1 skip**; o ciclo completo
  falhava com `Chrome exited with code 2147483651`. O mesmo projeto gerado falhou **com e
  sem** guarda, então não era regressão da guarda. **RESOLVIDO na HF-005.4** pela
  preferência pelo Chrome completo do sistema; ver a seção superior.
- **MP4/ZIP:** HF-005.2 preservados sem novo render; composição nativa não editada.
- **GitHub Actions:** workflow só `workflow_dispatch`; dispatch **BLOQUEADO** por ausência
  de `gh`, token e senha, e por o workflow ainda não existir na branch padrão.
  Windows/Ubuntu **NÃO EXECUTADOS** nesta estação.
- **Regressão completa:** **486 testes, 0 falhas, 0 erros, 0 skips**, 486/486 em
  396,352 s, exit 0 (`.workspace/logs/hf005/hf0053-suite-full2.log`). A referência HF-005.2
  foi 486/0/0/1; o skip de symlink passou com acesso amplo nesta execução.
- **Cache externo:** `%USERPROFILE%\.cache\hyperframes` (324 MB) e
  `%USERPROFILE%\.cache\puppeteer` (751 MB) são legados fora da raiz; **BLOQUEIO** de
  armazenamento declarado, não removidos por serem compartilhados. O cache novo fica em
  `.workspace` via `HYPERFRAMES_CACHE_DIR`.
- **Push:** tentado sem force após os commits `c9c27ef`, `690f0df` e `b11d41c`; ficou
  **BLOQUEADO** por credencial (`SEC_E_NO_CREDENTIALS`, exit 128) naquela rodada.
  **RESOLVIDO na HF-005.4**: push normal com backend OpenSSL, sem force; HEAD local =
  origin (`git log -1`). Log histórico: `.workspace/logs/hf005/hf0053-push.log`.
- **Aprovações visual, editorial e comercial continuam PENDENTES.**

## HF-005.2 — correção visual, rede e regressão final (29/11/2026)

Branch `codex/hyperframes-hardening-hf005`, worktree
`<RAIZ>/.workspace/worktrees/hf005`; base `845b7b5`; `main` `7f1c7ff` é ancestral.
**Não integrada à main; sem merge, deploy ou publicação.** Runtime HyperFrames 0.9.103.

- **Cena 4 corrigida:** o mockup de agendamentos voltou a exibir Cliente, Serviço,
  Profissional/Mariana Silva e horário; faixa e chips foram reposicionados dentro da área
  segura. **Cena 1 corrigida:** o sublinhado amarelo fica abaixo dos descendentes.
- **RIP-02 provado em execução:** proxy de negação + preload Node; projeto nativo e gerado
  com controle positivo 200 e fetch/XHR/CSS/img/script/import/redirect/WS/iframe/beacon
  bloqueados, `forbiddenHits=[]`. O CLI direto não instala a guarda; o adaptador, sim.
- **Hash nativo atual:** `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3`
  (23 arquivos), revisado tecnicamente nesta rodada; a aprovação anterior não foi herdada.
- **Artefato final:** `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4`, 5.286.851 bytes,
  SHA-256 `0f006ef5…f9b0a6`, H.264 1080×1920/30 fps/24 s/0 áudio. O MP4 HF-004.1 foi
  preservado, não substituído. ZIP interno de 6 entradas: 5.753.733 bytes,
  SHA-256 `8e11253f…bcd3`.
- **B25 corrigido:** calendário, portal e dashboard usam fixtures em `.workspace/tmp`;
  a suíte não altera `tenants/`, `schemas/`, `04-legendas/` nem `05-review-portal/`.
- **Regressão:** 486 testes, 0 falhas, 0 erros, 1 skip (symlink Windows), exit 0; 485/486 em 399,9 s. Ubuntu/Actions **não executado** nesta estação.
- **Push:** commits seletivos e documentais enviados sem force; HEAD local = remoto (conferir `git log -1`).
- **Aprovações visual, editorial e comercial continuam PENDENTES.**

## HF-005 (histórico) — hardening do adaptador, correções finais e regressão (28/11/2026)

Branch `codex/hyperframes-hardening-hf005`, worktree
`<RAIZ>/.workspace/worktrees/hf005`, base `845b7b5` (mesma de
`origin/codex/hyperframes-creative-hf004`), `main` `7f1c7ff` como ancestral. **Não
integrada à `main`; sem merge, publicação ou deploy.** Runtime HyperFrames 0.9.103.

Entregue nesta rodada: correção completa do RIP-01 (contenção por caminho físico,
incluindo junction no Windows), correção completa do RIP-03 (política de `data:`/`blob:`/
protocolos), guarda fail-closed de rede no adaptador (RIP-02) e correção do hash nativo
instável entre LF/CRLF (ACH-01), preservando a allowlist `db2ffe0a…`. A suíte de segurança
tem 15 testes, 15 aprovados. No sandbox padrão, `check`/`snapshot`/`render` continuam
bloqueados (`spawn EPERM`); com **aprovação de acesso amplo por operação** o `check` passou e
o Reel v4 foi renderizado de verdade (H.264, 1080×1920, 30 fps, 24 s, zero áudio), com P1
visual na cena 4 (§15.8 do relatório). A prova de execução de RIP-02 segue não obtida. O push
chegou a ser bloqueado por credencial (HTTP 401; Schannel isolado com OpenSSL, sem desligar
TLS) e foi **concluído após reautenticação**: a branch rastreia a origin e o SHA local é igual
ao remoto. Na continuação HF-005.1 a suíte `--fast` rodou com 433 testes, 0 falhas de
asserção, 226 erros ambientais de `tempfile`/chmod e 1 skip; o validador de schema passou a
respeitar `uniqueItems` (falha pré-existente, §15.4 do relatório).

Fonte completa: [../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md](../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md).

## HF-004.1 — HyperFrames Creative Engine e campanha v4 (28/11/2026)

Branch `codex/hyperframes-creative-hf004`, worktree
`<RAIZ>/.workspace/worktrees/hf004`, base desta rodada
`75f8ca9add3c9f41703f9444610514c3939efef0`; **não integrada à main**. Runtime
mantido em HyperFrames/`@hyperframes/producer` 0.9.103. Fonte completa:
[../hyperframes-criativo/README.md](../hyperframes-criativo/README.md).

- Reel v4 editável em
  `renderers/hyperframes/compositions/marca-salao/reel-v4/`: hash nativo
  `db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4`, 23 arquivos.
- MP4 canônico técnico `058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff`:
  H.264, 1080×1920, 30 fps, 24 s, zero áudio. Comparação entre renders v4: PSNR médio
  64,576685 dB, SSIM All 0,999800; dez pares inspecionados.
- Cinco stills finais offline: post 1080×1350 e quatro cards 1080×1080. A oclusão de
  número/barra e o fetch externo provocado pelo fallback Arial foram corrigidos;
  `check` e `snapshot` passaram e os PNGs foram inspecionados. Hashes canônicos no
  [handoff HF-004.1](../hyperframes-criativo/HANDOFF.md).
- Studio nativo: inventário SHA-256, snapshot congelado, staging, divergência,
  persistência, linhagem e retry implementados. E2E `studio-native-e2e-05.json`
  aprovado: render, narração 200, SRT 400/404, ZIP sem SRT, reinício e invalidação
  de revisão após mutação.
- Regressão ampla final: **75 testes, 0 falhas, 1 skip** de symlink por privilégio
  Windows, exit code 0 (`regression-native-08.log`, `OK (skipped=1)`). B11 resolvido:
  leitura de subprocesso com `encoding="utf-8", errors="replace"`; nenhum
  `UnicodeDecodeError` no log final.
- Seis skills operacionais, prova registry executável/renderizada e consumo real de
  `typewriter`/`inline-highlight` concluídos. Arimo local permanece desvio temporário
  da fonte normativa Arial.
- ZIP preliminar com 153 entradas passou em CRC, 15 itens obrigatórios, hashes,
  manifesto, geometria PNG, zero áudio e check offline após extração isolada. O ZIP
  final `hyperframes-hf004-1-campaign-v4-final.zip` foi gerado do HEAD commitado com
  árvore limpa: 12.157.887 bytes, 153 entradas, SHA-256
  `8e62383e5365865bad452468f415be8cc02cff2b5ae53c1200dd7d61e526a61d`. Hash e veredito
  ficam fora do ZIP em `package-hf004-1-final-verification.json` (`ok=true`, 15 checagens,
  `source.head=296c130`, `source.treeDirty=false`).
- **Classificação: PARCIAL — rascunho interno.** Aprovações visual, editorial e
  comercial continuam `false`. Interface visual interativa do Studio permanece sem
  clique/captura por `NATIVE_BROWSER_VIEWPORT_UNAVAILABLE`; estrutura, console e rede
  foram verificados. Nada foi publicado, agendado, implantado ou mesclado.

## HF-004.2 — fechamento documental da estação (28/11/2026)

Rodada **exclusivamente documental** na mesma branch
(`codex/hyperframes-creative-hf004`, worktree `<RAIZ>/.workspace/worktrees/hf004`),
aberta em HEAD `296c130aa0d227b18926d332eae6685a6e7fa7f0` com árvore limpa e upstream em
sincronia. Nenhum render, suíte longa, alteração de código, merge, publicação ou deploy
foi executado.

- **Cronologia consolidada** das operações HF-001 → HF-004.2 em
  [../migracao-hyperframes/CRONOLOGIA-OPERACOES.md](../migracao-hyperframes/CRONOLOGIA-OPERACOES.md),
  por referência aos documentos canônicos; a HF-004 não produziu commit próprio — o
  trabalho foi commitado na HF-004.1 (`f956631`, `2c15f57`, `296c130`).
- **Revisão independente (somente estática, de leitura)** registrou três achados **não
  reproduzidos e não corrigidos**: RIP-01 (alta, `assertInsideRoot()` sem `realpath` em
  `renderers/hyperframes/adapter/hf_adapter.mjs:90-98`), RIP-02 (média, varredura estática
  de `native-project.mjs:79-120`) e RIP-03 (baixa, `data:`/`blob:` em
  `native-project.mjs:62-76`). Fonte canônica:
  [../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md);
  no backlog entraram como B17/B18/B19.
- **Pendências novas** registradas como B20 (licença por item do registry — ausência de
  licença declarada não é autorização comercial), B21 (a regressão de 75 testes foi
  executada **no Windows**; não há evidência Ubuntu/GitHub Actions) e B22 (estratégia de
  integração das branches; nenhuma PR, rebase ou merge foi feito).
- **Portabilidade:** inventário dos artefatos locais (ZIPs, MP4s, logs, evidências) com
  SHA-256 recomputado e recomendação de transferência em
  [CONTINUIDADE-HF004-OUTRA-IDE.md](CONTINUIDADE-HF004-OUTRA-IDE.md) §J — `.workspace/`
  não vai ao Git nem sincroniza. Prompt pronto para a próxima estação em
  [PROMPT-RETOMADA-HF004.md](PROMPT-RETOMADA-HF004.md).
- **Dependência de branch confirmada:** `git merge-base` com
  `codex/hyperframes-core-migration` = `75f8ca9`; a branch criativa depende da branch de
  migração e esta rodada não resolve essa dependência.

## HF-003.6/HF-003.7 — fechamento técnico e pacote visual revalidado (28/11/2026)

Branch `codex/hyperframes-core-migration`, worktree `<RAIZ>/.workspace/worktrees/hf001`,
commit técnico `b7b86f6e21bcaa1d8fbc79bd107e56968039ac81`; **não integrada à main**.
HyperFrames é preferencial para trabalho novo sem escolha explícita somente com
tenant pronto (`frame.md` + `brand-kit.json` + `guardrails.json`); FFmpeg permanece
default legado e fallback explícito. Nenhum tenant foi promovido ou alterado.

- Prova complementar `tools/ci_hyperframes_concurrency_proof2.py` verde, exit 0:
  dois lotes independentes com chaves diferentes, executor serial, 1 tentativa por
  item, destinos/snapshots isolados, falha e cancelamento isolados.
- Recuperação: tentativa combinada interrompida descartada como evidência; suítes
  reexecutadas em primeiro plano com TEMP interno — fila **9/9**, mídia **44/44**,
  templates **6/6**, todas exit 0.
- ZIP definitivo em
  `<RAIZ>/.workspace/worktrees/hf001/.workspace/archives/hyperframes-hf001/hf-piloto-001-revisao-visual-hf0036.zip`,
  **6.380.951 bytes**, SHA-256
  `b7b8d7102f21570a4ba041737df7447f98804ad7c8d661055d9ada82b4cc63d3`.
  Revalidação: 29 entradas, 28 hashes, 23 referências internas, HTML aberto com
  quatro vídeos carregados e sem rede externa; quatro MP4 h264 1080×1920 30 fps sem
  áudio (24/47/24/19 s). Sem captura visual por viewport nativo indisponível e sem
  aprovação estética.
- Incidente de portabilidade: log externo de 69 bytes preservado internamente e
  removido; dez saídas concluídas da sessão também preservadas/removidas. Sete
  placeholders vazios e 255 temporários operacionais do harness Bash foram
  inventariados e não removidos por propriedade/estado incertos. Exceção registrada
  em `.workspace/logs/hf0036/incidente-portabilidade/resumo.json`; nenhuma
  configuração global alterada.
- Evidência canônica em
  [../migracao-hyperframes/EVIDENCIAS.md](../migracao-hyperframes/EVIDENCIAS.md#hf-0036hf-0037--fechamento-técnico-pacote-visual-e-recuperação-segura-28112026).
  Nada publicado, agendado ou enviado à `main`.

## Operação Master HF-001 — HyperFrames como motor audiovisual principal (27/11/2026)

Seção aditiva (branch `codex/hyperframes-core-migration`, worktree
`.workspace/worktrees/hf001`; **não integrada à main**). Decisão canônica:
[MKT-VIDEO-003](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md) — o
HyperFrames passa a ser o motor principal de composição/renderização audiovisual;
a fábrica existente permanece como orquestração + inteligência editorial + governança;
o render FFmpeg local permanece como fallback operacional; fábrica legada
(`preset_runner`/`factory_cli`) congelada. Documentação completa em
[../migracao-hyperframes/README.md](../migracao-hyperframes/README.md).

- **Instalado e verificado:** runtime HyperFrames **0.9.103 pinado** em
  `renderers/hyperframes/` (commit `89ef85f`), com env de confinamento
  (`config/env.sh` + wrappers `scripts/hf.sh`/`hf-project.sh`) que mantém caches
  npm/Chrome/TEMP dentro de `<RAIZ>/.workspace/tmp/hf001/`. Smoke end-to-end verde:
  init → check → render draft → `ffprobe` (h264, 1080×1920, ~10 s, **0 streams de
  áudio** — VIDEO CLEAN). Chrome pinado (`chrome-headless-shell` 158.0.8127.88)
  em cache local; FFmpeg portável do projeto no PATH via env; telemetry desabilitada.
- **Skills:** 25 skills HyperFrames em `.agents/skills/` atualizadas ao upstream
  `cfaefdc` pelo procedimento oficial (commit `5d4465c`), com `skills-lock.json` v2
  (hashes por skill).
- **Documentação:** inventários documental/funcional, matriz de migração (20
  recursos com decisão/risco), arquitetura-alvo, contratos-e-adaptadores,
  decisões-e-conflitos, plano, critérios de aceite, runbook, atualizações/rollback,
  evidências e relatório master A–AD — 12 documentos em
  `docs/migracao-hyperframes/`.
- **Adaptador (F6, commit `d2442bc`):** `renderers/hyperframes/adapter/` +
  `scripts/hf-adapter.sh` + `tools/render_hyperframes.py`; smoke verde com
  pedido real → composição → check → render draft → ffprobe (1080×1920,
  14,0 s, **0 streams de áudio**); guardrails negativo aborta antes do render.
- **Studio e fila (F7/F8, commit `8ceb8d5`):** modalidade `hyperframes` aditiva na fila SQLite
  (estados/recovery preservados), seleção explícita de motor por trabalho
  (`renderer.adapter`), entrega em `deliveries/hyperframes/<perfil>/` com o
  mesmo contrato de manifesto (`captionsMode: clean`), revisão/ZIP reutilizados,
  prova HTTP `tools/ci_hyperframes_queue_proof.py` verde (positivo VIDEO CLEAN +
  guardrails negativo sem fallback + recuperação `running`→`interrupted`→retry).
  Sem fallback silencioso (MKT-VIDEO-003); trabalhos sem `renderer` seguem no
  caminho FFmpeg legado.
- **Templates nativos e stills (F9/F10):** biblioteca de templates dentro do
  compositor (`adapter/compose.mjs`) selecionada pelo campo neutro do contrato
  `narrativeFunction` (`hook`→card de marca centrado, `demonstration`→captura
  como estrela com texto na base sobre scrim de legibilidade quase sólido
  (WCAG AA no gate `check`), `cta`→convite centrado sem botão), com layout
  genérico por geometria (1:1/4:5/9:16/16:9; `data-resolution` corrigido para
  `square` no 1:1). Stills de post/card/carrossel via captura oficial
  `hyperframes snapshot` (`hf_adapter.mjs --still` + ferramenta
  `tools/render_hyperframes_still.py` sobre `CarouselRequest v1`, entrega
  transacional no contrato do `produce_carousel`); função narrativa do still
  decidida pela presença de captura (com mídia → `demonstration`; sem mídia →
  card de marca `hook`/`cta`); PNGs 1080×1350 e 1080×1080
  verificados por ffprobe; guardrails abortam card com claim proibida antes da
  captura. `produce_carousel.py` (fallback) e ComfyUI08 (arte de feed) intactos.
- **Campanha piloto HF-PILOTO-001 (F12, 27/11/2026):** primeira produção
  completa pelo novo motor, tema organização da agenda e dos atendimentos, em
  [02-reels-shorts/hf-piloto-001-organizacao-agenda/](../../02-reels-shorts/hf-piloto-001-organizacao-agenda/README.md)
  (pedidos versionados + capturas Studio Bella em `fontes/` + direção de cenas;
  narração em `04-legendas/hf-piloto-001-narracao-reel.txt`). Entregas reais
  verificadas: post 4:5 (PNG 1080×1350), carrossel 1:1 de 4 cards (PNGs
  1080×1080), reel 9:16 de 24 s (**h264 1080×1920, 0 streams de áudio**,
  qualidade delivery, 6 beats hook/4×demonstration/cta). VIDEO CLEAN mantido;
  guardrails verdes; **nada publicado ou aprovado** — material de revisão F13.
- **Pacote de revisão F13 (27/11/2026):** montado em
  `<RAIZ>/.workspace/tmp/hf-piloto-001/revisao/` (não versionado): `review.html`
  portátil (post, carrossel, storyboard de 6 frames, player do reel, comparação
  NS-001 v2 × HyperFrames (corrigido em HF-002: 47 s é Resultado 08, não Op24),
  relatórios técnico/editorial/comparativo), peças
  renderizadas, frames, MP4 v2 (47,0 s) × MP4 HF (24,0 s) e re-render
  cronometrado (40,7 s, **byte-idêntico** — SHA-256 `572d1390…dcc74`, prova real
  de determinismo). **Aprovação estética não declarada** (o agente não visualiza
  as mídias): tipografia, qualidade de imagem, movimento, composição,
  legibilidade mobile, contraste percebido, áreas seguras, fidelidade,
  identidade e coerência seguem pendentes da revisão humana do titular.
- **Testes e CI do motor (F14, 27/11/2026):** suítes HyperFrames verdes com
  saída real — `smoke.sh` (h264 1080×1920, 10,0 s, 0 áudio), `adapter-smoke.sh`
  (render 14,0 s + guardrails negativo) e **teste dedicado de determinismo**
  `determinism.sh` (dois renders independentes byte-idênticos + frames-chave
  2,0/7,0/13,0 s com hashes iguais; fecha a pendência do critério F6).
  `run_tests.py --smoke` **415/416** e `npm test` platform **1009/1017**: as
  duas únicas falhas são **pré-existentes/ambientais**, provadas (arquivos
  byte-idênticos à base `3cf2fdc`; falha do platform introduzida pelo Op 24
  `f01ed60`, ancestral do ponto de ramificação) — não são regressões do HF-001;
  correção pertence à linha Op 24–26 (PR #35) e é dependência para CI verde dos
  PRs C/D. **Novo gate proposto como rascunho:**
  `.github/workflows/hyperframes-validation.yml` (somente `workflow_dispatch`;
  nenhum workflow ativo alterado; três smokes + stills com pedidos versionados
  do piloto + prova da fila + invariante de mídia; YAML validado por parse
  real). Promoção do trigger é decisão do titular na integração.
- **Segurança (F17, 27/11/2026):** varreduras com saída real — nenhum padrão de
  segredo no código novo do HF-001, nos arquivos versionados do piloto nem nos
  artefatos de entrega; nenhum comando/endpoint de nuvem no código novo (única
  correspondência é a declaração `$schema` em `adapter/compose.mjs`); ZIPs de
  entrega contêm somente MP4 + narração TXT; confinamento de caminhos
  (`ASSET_PATH_ESCAPE`/`PATH_ESCAPE`) provado no F6; telemetria desabilitada.
- **Entrega (F18, 27/11/2026):** operação encerrada na branch — 9 commits de
  fase + commit de fechamento enviados ao remoto, **sem merge**. PRs A/B/C/D
  mapeados por faixa de commits (A docs `3fca35a`; B fundação `89ef85f`+`5d4465c`;
  C integração `d2442bc`+`8ceb8d5`; D produção `f06c355`+`eabb13c`+`19d8430`+
  `51679c6`+fechamento); **bloqueio:** `gh` ausente (exit 127) — link manual
  registrado no EVIDENCIAS F18. Relatório master A–AD versionado em
  [../migracao-hyperframes/RELATORIO-MASTER.md](../migracao-hyperframes/RELATORIO-MASTER.md)
  (30 seções, status por fase, evidências; pendências do titular na seção AC).
- **Não implementado (decisão do titular, não da branch):** revisão humana do
  pacote F13 (aceite/ajuste estético), criação formal dos PRs A/B/C/D em
  rascunho, promoção do gate rascunho a push/PR e eventual merge.
  A main não mudou; nada publicado.
- **Pendências de integração:** reconciliar `skills-lock.json` v2 (branch) com o v1
  não rastreado do checkout principal; atualizar `platform/README.md`
  ("nenhum renderizador implementado") quando o adaptador existir.

- **Continuidade HF-003.5 (28/11/2026):** três frentes entregues na mesma
  branch, **sem merge**. (1) **Fila/concorrência:** nova prova
  `tools/ci_hyperframes_concurrency_proof.py` verde — dois trabalhos submetidos
  simultaneamente (mesma `idempotencyKey`) convergiram em um único lote
  (`batch-b8d4644130`, 2/2 completed), lease de executor negada a rival, 1
  tentativa por item, isolamento de destinos, cancelamento de pendente
  (`CANCELLED_BY_USER`) e recusa de cancelamento de item `running`, manifesto
  `hyperframes` sem SRT, snapshot com `renderer.adapter=hyperframes` e
  `tenantId=marca-salao`; regressão `ci_hyperframes_queue_proof.py` e
  `ci_studio_queue_proof.py` verdes (5/5); fila de produção preservada
  (51 itens, 0 interrupted). (2) **Seletor visual:** controle **Motor**
  (HyperFrames / FFmpeg (legado)) na barra do trabalho ativo do `tools/studio/`,
  gravando por `/api/works/renderer/save`; nenhum trabalho antigo troca de motor
  automaticamente. (3) **Exportação pela interface:** `Studio.start_export` passou
  a honrar `renderer.adapter`; trabalho novo `hf005-interface-proof-v2` criado,
  pré-visualizado, enfileirado, renderizado, aprovado e empacotado por controles
  visuais — manifesto `hyperframes`, `captionsMode: clean`, MP4 **h264 1080×1920
  30 fps 14,0 s, 0 streams de áudio** (ffprobe independente), sha
  `c562d4668098ab0f…9573fd3`, ZIP de entrega gerado. Persistência conferida após
  reinício do backend (PID 12332 → 14380). **Limitação:** navegador interno sem
  viewport visível — teste estrutural por DOM/snapshot, **sem captura visual e sem
  aprovação estética**. Evidência em
  [../migracao-hyperframes/EVIDENCIAS.md](../migracao-hyperframes/EVIDENCIAS.md).
## Operação Resultado 22 — correção do pipeline audiovisual (FFmpeg/CI Ubuntu) (27/11/2026)

Seção aditiva. Os três testes de composição editorial
(`tools/tests/test_editorial_compose_render.py`) falhavam no CI Ubuntu com
"Filter not found" durante `-filter_complex`.

- **Causa raiz comprovada:** o `FedericoCarboni/setup-ffmpeg@v2` instala no
  Ubuntu o build `6.1-static` do johnvansickle, que **não inclui o filtro
  `drawtext`** (regressão do build 6.1; o 6.0.1 do mesmo autor inclui,
  verificado por inspeção do binário). O job Windows do CI usa `6.1-full`
  (gyan) e o ambiente local usa `9.1-essentials` (gyan), ambos com drawtext —
  por isso a falha só aparecia no Ubuntu. A mensagem do CI estava truncada pelo
  limite de 400 caracteres de stderr no `run_ffmpeg`.
- **Correção mínima (`tools/editorial_compose.py`):** detecção do filtro em
  tempo de execução (`has_filter`, cache por binário) e construção compatível —
  `drawtext` quando disponível (caminho Windows inalterado, saída byte-idêntica);
  fallback por ASS/libass (`subtitles` + `fontsdir` com a fonte resolvida) em
  builds sem drawtext, preservando tipografia, cor, posição e fade (diferenças
  residuais: ~7 px no topo do texto pela âncora do libass e roundtrip RGB do
  filtro). Diagnóstico do `run_ffmpeg` ampliado de 400 para 4000 caracteres.
- **Testes:** `test_editorial_compose_render` 4/4 (inclui o novo
  `test_fallback_ass_sem_drawtext`, que força o fallback em qualquer sistema);
  suítes `test_editorial_compose`/`test_render_pipeline`/`test_render_local`/
  `test_produce_video`: **112/112 OK, 0 falhas, 0 skips** (926 s,
  REQUIRE_RENDER=1, ffmpeg local gyan 9.1).
- **VIDEO CLEAN preservado:** MP4 sem faixa de áudio, h264/yuv420p, geometria e
  duração corretas nos dois caminhos; manifesto, textos editoriais e NS-001
  v2.8 intactos; renderização legada inalterada.
- **Workflow:** `.github/workflows/local-render-validation.yml` inalterado —
  gates preservados (REQUIRE_RENDER=1, sem skips); a falha era do build, não do
  workflow.
- **Pendente:** CI Ubuntu e Windows no novo SHA do PR #33; aprovação editorial
  da v2.8; merge e publicação não autorizados.

## Operação VIDEO CLEAN — padrão audiovisual + NS-001 v2.8 (26/11/2026)

Seção aditiva. Decisão do titular de 26/11/2026 registrada em
[../decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md](../decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md):
**VIDEO CLEAN / narração separada** — sem legendas narrativas queimadas, sem SRT por
padrão (somente por pedido expresso), narração TXT separada obrigatória, textos
editoriais preservados, sem faixa reservada para legendas nas novas composições.
Substitui a política "vídeo sem áudio" (legendas + SRT); campanhas antigas permanecem
válidas e nada anterior foi excluído. Regras atualizadas em `AGENTS.md`, `WORKFLOW.md`
e `docs/governanca/MAPA-DOCUMENTAL.md`.

- **Implementação retrocompatível (branch `feat/ns001-studio-bella-v2`, PR #33 em
  rascunho, sem merge):** opção `--clean` em `tools/render_local.py`,
  `tools/render_pipeline.py` e `tools/produce_video.py` (default `False`). Contrato
  TS VideoRequest v1 inalterado; caminho legado da fábrica
  (`preset_runner`/`factory_cli`) inalterado; sem a flag, comportamento legado
  idêntico. Manifesto/relatório ganham `captionsMode: "clean"`; `-an` preservado.
- **NS-001 v2.8 (primeira aplicação):** `editorial-v28/campanha-v28.editorial.json`
  sem `captionBand`, tipografia ampliada (hora 200 px, status 144 px), conteúdo até
  y ≈ 1204 dentro das áreas seguras; fontes reutilizadas de `editorial-v27/fontes/`
  (sem recaptura); cenas 3/4 byte-idênticas às artes aprovadas v2.4. Narração
  versionada em `04-legendas/ns001_roteiro_001_v28_studio_bella_narracao.txt`;
  **nenhum SRT v2.8 gerado**. Relatório em `editorial-v28/RELATORIO-FINAL.md`.
- **Verificação objetiva:** 22 s, 1080×1920@30, yuv420p, 0 faixas de áudio; antiga
  banda y 1500–1700 com 100% cor única de fundo nas 4 cenas; correlação conteúdo×fonte
  ≥ 0,9977; OCR pt-BR recuperou os destaques; 0 violações de áreas seguras; 3 MP4
  byte-idênticos (SHA-256 `8e2406f7…`).
- **Testes:** CleanModeContractTest 6/6; E2E clean `test_20` OK (legado do mesmo caso
  continua com SRT válido); TestVideoCleanV28 3/3; smoke 415/416 (única falha
  ambiental pré-existente `test_publish_pack.test_08_resolve_workspace_root`).
  Suíte render completa (test_render_pipeline, test_render_local, test_produce_video,
  test_editorial_compose_render): **93/93 OK, 0 falhas, 0 skips** (960 s); evidência
  local em `<RAIZ>/.workspace/tmp/ns001-studio-bella-v28/qc/testes-render.json`.
- **Entrega local (não versionada):** `<RAIZ>/.workspace/tmp/ns001-studio-bella-v28/entrega/`
  (3 MP4, narração TXT, review.html, qc/, ZIP). v2.7 preservada em
  `<RAIZ>/.workspace/tmp/ns001-studio-bella-v27/entrega/`.
- **Pendente:** aprovação editorial do titular; publicação e merge não autorizados.

## Operação Finalização do PR #29 — CI verde nos dois sistemas (24/11/2026)

Seção aditiva; a estabilização do release está **concluída e verificada no CI**.
Branch `fix/release-check-portabilidade` @ **`6b81d33`** (push em `origin`); base
`main` @ `423f720`. **PR #29 permanece em rascunho; nenhum merge, deploy ou
publicação foi feito.** Homologação técnica da fábrica ≠ homologação de campanha
real ≠ aprovação editorial ≠ publicação — a Etapa 2 (NS-001) segue pendente.

- **Falhas resolvidas nesta rodada (após o fix do gate 8 de 23/11):**
  1. **Step 10 do CI** (lista unittest multi-tenant, runs `45257399186`/`45257382687`
     e `45257991157`/`45257977431`): `test_derivative_formats.test_09` exigia que
     `<ws>/archives` existisse — estado local não versionado, ausente em checkout
     limpo. Corrigido em **`7615c63`**: asserção de resolução determinística
     (`resolve_workspace_root` → `<RAIZ>/.workspace`), sem remover cobertura.
  2. **Suite com render obrigatório** (runs `45273869915`/`45273855748`, SHA
     `7615c63`, Ubuntu + Windows): E2E do Video Studio
     (`test_campaign_studio_e2e.test_02`) bloqueava com
     `PREVIEW_EXECUTION_ERROR: nenhum tenant disponivel para o preflight`.
     **Causa comprovada:** a fixture `_prepare_isolated_workspace` copiava só
     `tools/` e `platform/`; o Studio (raiz=ws1) lê `<root>/tenants/` em
     `tenant_ids()` → vazio → `_resolve_tenant_id` → `None`
     (`tools/video_studio.py:850`). Reproduzido localmente com o erro exato.
     Corrigido em **`6b81d33`** (+12 linhas, só na fixture): copiar também
     `tenants/`, `schemas/`, `02-reels-shorts/`, `01-insta-stories/`,
     `04-legendas/` — mesmo contrato de `test_studio_work_backup._copy_repo_subdirs`.
     **Nenhum código de produção alterado; guardrails multi-tenant intactos**
     (tenant ausente/inválido continua bloqueando de forma controlada).
- **Verificação local (Windows, Python 3.13.15):** E2E do Studio com
  `REQUIRE_RENDER=1` → 2 testes OK (96,6 s; render real, ZIP, invalidação,
  backup/restauração, segunda restauração recusada); demais módulos render com
  `REQUIRE_RENDER=1` → 169 testes OK + 36 do `studio_work_backup` em processo
  separado OK; lista combinada do step 10 → 416 testes OK;
  **`release_check.py --json` completo (COM TypeScript, sem `--skip-ts`) → 9/9
  gates `ok`, exit 0**. `git diff --check` limpo.
- **CI verde (SHA `6b81d33`):** runs
  [45387139303](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/45387139303)
  e
  [45387127507](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/45387127507)
  — **Ubuntu e Windows `success`, 41 steps cada, nenhuma falha**, incluindo
  render obrigatório e provas E2E.
- **Auditoria do diff vs `main`:** 12 arquivos, +440/−31; sem segredos, sem
  caminhos absolutos de máquina, `autoPublish: false` preservado, política sem
  áudio preservada; único `skipTest` é contratual (vira `self.fail` sob
  `REQUIRE_RENDER=1`).
- **Próxima etapa:** Etapa 2 — homologação operacional e editorial da campanha
  NS-001 (diagnóstico de prontidão em `.workspace/logs/pr29-finalizacao/`);
  aprovação explícita do titular antes de qualquer publicação.

## Estabilização final do PR #29 — 23/11/2026 (branch `fix/release-check-portabilidade`)

Seção aditiva da rodada de estabilização do PR #29. **Base:** `main` @ `423f720`; branch
`fix/release-check-portabilidade`; commit de correção `de91076` (posterior a `1149a03`).
**Nenhum merge na `main` foi feito; o PR permanece em rascunho.** As seções abaixo
permanecem como registro histórico.

- **Diagnóstico original (run `45242091211`, SHA `1149a03`, Ubuntu + Windows):** gate 8
  (`unit_tests`) reprovava nos dois sistemas com **uma única falha**:
  `test_09_ffmpeg_ausente` (`tools/tests/test_workspace_doctor.py`). Causa: o teste
  removia do PATH as entradas cujo nome continha "ffmpeg"; na estação isso isolava o
  binário portátil (pasta `.workspace/tools/ffmpeg/`), mas no runner o FFmpeg é instalado
  por ação oficial (`FedericoCarboni/setup-ffmpeg`) num diretório de cache cujo basename
  é `bin` — o filtro não removia nada, o `workspace_doctor` enxergava o ffmpeg real do
  PATH e o teste falhava com `AssertionError: True is not false`. Os 7 gates anteriores
  passaram; gate 9 e as provas seguintes não foram alcançados.
- **Correções (commit `de91076`):**
  1. `test_09_ffmpeg_ausente`: passa a isolar o PATH removendo **somente a entrada que
     expõe o ffmpeg real** (via `shutil.which`), preservando as demais entradas (git etc.)
     — funciona no runner e na estação, sem quebrar o doutor.
  2. `test_25_ffprobe_metadata_encontra_ffprobe_real`: usa a descoberta efetiva
     (PATH primeiro, cópia portátil depois) sem mock de `shutil.which`; com
     `REQUIRE_RENDER=1` e nenhum ffprobe disponível, **falha** em vez de skipar; sem
     render obrigatório e sem ferramenta, registra skip de cobertura ausente.
  3. `test_executive_summary.test_23`: gera relatórios e portal em **sandbox próprio**
     (patch de `review_dashboard.resolve_workspace_dir`), sem apagar
     `.workspace/reports/<tenant>/` compartilhado.
  4. `test_release_audit` (25/26): fixture **sintética** de archives no sandbox, sem
     depender de acervo real não versionado da estação.
  5. `test_run_tests.test_17`: roda em **sandbox sintético** com archives de brinquedo,
     sem depender de `.workspace/archives` real.
- **Verificação local (estação Windows, PATH estilo runner com ffmpeg real em diretório
  `bin`, Python 3.13.15):** `release_check.py --skip-ts --json` **9/9 gates, exit 0**
  (higiene_git, typescript skipped, tenant_validator, editorial_qa, workspace_doctor,
  release_audit, bundling, unit_tests **456/456 passed / 0 failed / 0 errors / 0 skipped**,
  e2e). `workspace_doctor --check` ok (ffmpeg/ffprobe origem `PATH`, 0 erros);
  `test_workspace_doctor` + `test_workspace_doctor_repair` 51/51; `tenant_validator`,
  `factory_cli list/pipeline`, `utm_simulator`, `release_audit --strict` (8/8) e
  `unittest discover -s tests/e2e` aprovados; `git diff --check` limpo.
- **CI (desfecho registrado em 24/11/2026):** os runs `45257399186`/`45257382687`
  (SHA `de91076`) falharam no **step 10** (lista unittest multi-tenant) por
  `test_derivative_formats.test_09` dependente de `.workspace/archives` local —
  corrigido em `7615c63`; o gate 8 (step 9) passou. Ver seção de 24/11/2026 no topo
  para o desfecho completo (CI verde em `6b81d33`).
- **Pendências (resolvidas em 24/11/2026):** CI confirmado verde nos dois sistemas
  (runs `45387139303`/`45387127507`); PR #29 segue em rascunho aguardando
  revisão/integração do titular.

## Base verificada em 22/11/2026 — consolidação documental

Seção aditiva da consolidação documental de 22/11/2026. **Método:** leitura de código,
schemas, testes e blobs Git; nenhum teste, gate, render ou CLI foi executado nesta
verificação. As seções abaixo desta permanecem como registro histórico de cada marco, com
suas datas e SHAs originais.

- **Base verificada:** branch `main`, commit `05ca7fa10209c648c5ea9cfb5d8a358214c8c396`.
  `origin/main` disponível localmente: `276ee415a171f3bac11687343265a5c704dce067`
  (**referência local possivelmente desatualizada**; fetch/pull não autorizados nesta
  tarefa). A base verificada está 4 commits à frente dessa referência local.
- **Worktrees na estação:** checkout principal (`main`), `.workspace/worktrees/consol-doc`
  (branch `docs/consolidacao-documental-2026-11-22`, base `05ca7fa`, contém esta
  consolidação **não commitada**) e `.workspace/worktrees/utm-ab-recommendations`
  (`codex/utm-ab-recommendations`, `533cc4c`, já integrada em `origin/main`).
- **Portfólio (confirmado por código e disco):** 5 tenants (`marca-salao`, `multitrack-hub`,
  `meu-salao`, `estudio-flow`, `clinica-vital`), **14 campanhas**
  (`tenants/*/campaigns/*.json`: 2/4/3/2/3). Calendário versionado: 7 semanas, 56 slots,
  `autoPublish:false`, `statusEditorial:"aguardando_aprovacao_titular"`.
- **Suíte Python (confirmado por tuplas em `tools/run_tests.py:61-134`):** 4 faixas mutually
  exclusivas — `smoke` 25 módulos, `fast` 29 (gate oficial), `render` 22, `all` 51.
  `HEAVY_CONTRACT_MODULES` = 4. Partição fechada: módulo novo não classificado reprova.
  Contagens de *funções* de teste não foram medidas por execução; números de testes
  aprovados citados adiante são históricos.
- **Gates e auditorias (confirmado por código):** `tools/release_check.py:302-312` =
  **9 gates**; `tools/release_audit.py:82-91` = **8 domínios**;
  `tools/editorial_qa.py:76-82` = **7 lentes**.
- **Implementado e integrado na base verificada:** fábrica multi-tenant (Etapas 2–6),
  acabamento 5/5B, operação do titular 6, fadiga/benchmarks 9, promote-hook 10,
  publish_bundler 11, atribuição closed-loop 12, runner particionado + reparo + relatório
  executivo 13/13.1, e **Etapa 14** (`tenant_scaffolder.py`,
  `campaign_calendar.py --simulate-capacity`, bloco `capacityStatus` no
  `executive_summary.py`) — commits `6d9cd18`, `01074c8`, `5058a94`, `05ca7fa`.
- **Implementado com defeitos conhecidos (pendências de código, não corrigidos nesta
  tarefa):** ver backlog em [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md) e
  [../auditorias/AUDITORIA-PROJETO-2026-11-22.md](../auditorias/AUDITORIA-PROJETO-2026-11-22.md).
  Principais: E2E espera 7 domínios (`tests/e2e/test_factory_e2e.py:185,367`) contra 8
  emitidos; scaffolder grava antes de validar e retorna `ok:true` fixo
  (`tools/tenant_scaffolder.py:636,642,677`); `capacityStatus` mistura escopo por tenant e
  global (`tools/executive_summary.py:529-546`); `WEEKS_DEFAULT=4` insuficiente para 14
  campanhas (`tools/campaign_calendar.py:100,924-931`); teste do scaffolder usa `%TEMP%` e
  `os.chdir("/")` (`tools/tests/test_tenant_scaffolder.py:40,62,65`).
- **Somente em branch / não integrado:** nada novo além da própria consolidação documental
  (branch `docs/consolidacao-documental-2026-11-22`, sem commit). PR #1
  (`codex/ai-memory-integration`) segue registrada como aberta em leitura anterior;
  **não verificado ao vivo** nesta tarefa.
- **Proposta, não implementação:** gate de CI em três níveis; `-bitexact`/`-threads 1` para
  determinismo de render; snapshot obrigatório pré-release; exclude portável completo;
  `--list` no runner; verificação documental no CI; produção Temporal; `AudioPlan` e
  `RenderPlan`.
- **Métricas:** nenhum dado real de analytics no repositório. `impressions`/`clicks`/`ctr`
  em `bundleAttribution` são sessões web renomeadas
  (`tools/utm_report_importer.py:1268-1273`); simulador UTM é sintético (seed fixa).
  `abWinRatePct` do importer é fração 0..1 (:862); o relatório executivo expõe fração e
  percentual lado a lado.
- **Armazenamento e aprovações por estação:** `.workspace/archives/` com 84 mídias locais
  nesta estação; `aprovacoes-titular.json` e `.workspace/bundles/` **ausentes** aqui, logo
  todas as campanhas `aguardando` e domínio 8 sem itens. Nada disso sincroniza entre
  estações.
- **Evidências disponíveis:** manifests versionados com SHA-256/ffprobe/comando;
  aceites em `docs/historico/`; runs de CI citados nas seções históricas (mais recente
  confirmado documentalmente: `9a800d1`, run 44904714554, 21/11/2026 — **anterior** à
  introdução do 8º domínio e do E2E; CI dos commits posteriores não conferido).
- **Limitações desta verificação:** sem execução de testes/gates; sem consulta ao GitHub
  ao vivo; sem consulta a Postiz/ComfyUI/Hermes/Gemini; mídia local ausente noutras
  estações; estação compartilhada com sessões concorrentes (HEAD moveu de `6d9cd18` para
  `01074c8` e depois para `05ca7fa` durante o dia).
## Fechamento dos bloqueios P1 de código — 22/11/2026 (branch `fix/release-gates-p1-2026-11-22`)

Seção aditiva da rodada P1 autorizada em 22/11/2026. **Base:** `main` @
`05ca7fa10209c648c5ea9cfb5d8a358214c8c396`; trabalho em worktree
`<RAIZ>/.workspace/worktrees/fix-p1`; commit de código+testes `7572c77`
(+ commits de teste/documentação subsequentes da mesma branch). **Nenhum merge
na `main` foi feito.** As seções abaixo permanecem como registro histórico de
cada marco.

- **Gate 7 (`bundling`):** `tools/publish_bundler.py` ganhou `verify_all_bundles()`
  e a CLI `verify` aceita `--all` (padrão) ou `--bundle` (retrocompatível);
  `tools/release_check.py:gate_bundling` invoca `verify --all --json` e expõe
  `checkedCount`. Antes, `verify` sem `--bundle` era erro de uso e o gate falhava
  em qualquer estação, interrompendo os gates 8 e 9.
- **E2E 8 domínios:** `tests/e2e/test_factory_e2e.py` valida
  `{"ok": 8, "warn": 0, "fail": 0}` com `strict=True`; `tests/e2e/_support.py`
  documenta o 8º domínio e monta os sandboxes no `.workspace/tmp` do checkout
  principal (worktrees estouram MAX_PATH do Windows nos arquivos mais longos do
  acervo copiado).
- **Scaffolder fail-closed:** `tools/tenant_scaffolder.py` valida após gravar e,
  em qualquer falha (contrato strict, violação de guardrails ou validador
  indisponível), executa rollback do que gravou (sem tocar tenants preexistentes)
  e levanta `SCAFFOLD_VALIDACAO_FALHOU` (CLI exit 1, `ok: false`). `--dry-run`
  pré-valida em staging descartável sob
  `<RAIZ>/.workspace/tmp/tenant-scaffolder-preview/` e reporta `validation` fiel.
  Corrigido também o `start` da cena 6 (somava 34 s contra `duration` 30).
- **`campaign_calendar.simulate_calendar_capacity`:** o bloco `current` passou a
  usar totais atuais em `totalSlotsEstimate`/`slotsPerWeekAvg` (antes usava os
  simulados). O escopo misto de `capacityStatus` em `executive_summary`
  (tenant × global) **permanece aberto** como P2 no backlog da consolidação
  documental (branch `docs/alinhamento-doc-2026-11-22`).
- **Isolamento de testes (necessário para os gates passarem fora do CI):**
  `test_studio_work_backup` copia `tenants/`, `schemas/` e acervo versionado para
  o workspace do aceite (o preflight editorial auditava root sem entregas);
  `test_video_studio` ignora artefatos transientes SQLite (`-wal`/`-shm`) no
  snapshot; `test_executive_summary` lê relatórios no `.workspace` compartilhado
  (invariante 5) em vez de assumir a raiz própria; `test_review_dashboard`
  aceita `..` somente quando resolve dentro de `<RAIZ>` (referência legítima ao
  workspace compartilhado), mantendo a proteção contra vazamento;
  `test_tenant_scaffolder` restaura o CWD original e usa
  `<RAIZ>/.workspace/tmp` (antes `tempfile.mkdtemp()` sem `dir=` e
  `os.chdir("/")`, que contaminavam módulos seguintes no mesmo processo);
  `tools/build_video.py` passou a resolver o FFmpeg portátil de
  `<checkout principal>/.workspace/tools/ffmpeg` quando ausente do PATH.

**Resultado literal dos gates (estação Windows, worktree `fix-p1`, 22/11/2026):**
`python tools/release_check.py --json` → **exit 0, `ok: true`, 9/9 gates ok**
(`higiene_git`, `typescript` — com `npm ci` local de 8 pacotes na worktree —,
`tenant_validator`, `editorial_qa`, `workspace_doctor`, `release_audit`,
`bundling`, `unit_tests`, `e2e`). Suítes de apoio executadas na mesma base:
`run_tests.py --fast` 448/448 (exit 0, `archivesGuard.ok: true`, 84 mídias
fotografadas/restauradas); `unittest discover -s tests/e2e` 5/5 com
`release_audit:8/8 strict`; `test_publish_bundler` 14/14; `test_tenant_scaffolder`
15/15; `test_review_dashboard` 26/26; `test_executive_summary` 30/30;
`test_studio_work_backup` 36/36; `test_video_studio` 47/47; `test_run_tests`
45/45; `verify_egm_install.py` OK (8 skills, 10 agents, 5 standards);
`tenant_validator --all` 5/5; `workspace_doctor --check` 0 erros.

**Limitações:** resultados valem para esta estação e esta base; o CI remoto não
foi consultado após o push; a faixa `--render` não foi executada nesta rodada
(exige FFmpeg e não concorre com gates); nenhum dado de analytics real foi
produzido; nada foi publicado, agendado ou criado em rascunhos remotos.

## Portabilidade da descoberta de ferramentas no workspace_doctor — 23/11/2026

**Correção de portabilidade** (branch `fix/release-check-portabilidade`, worktree
`<RAIZ>/.workspace/worktrees/fix-release-check-portabilidade`, base `main` @ `423f720`).

**Problema:** `tools/workspace_doctor.py` resolvia `ffmpeg`/`ffprobe` somente na cópia
portátil de `<RAIZ>/.workspace/tools/ffmpeg/` (seção 1 do doutor e leitura de metadados
`_ffprobe_metadata`). Em checkouts limpos ou estações onde o FFmpeg vive apenas no PATH
(CI `local-render-validation.yml` provê via `setup-ffmpeg@v2`), a gate 5
(`workspace_doctor --check --json`) reportava `FFMPEG_AUSENTE`/`FFPROBE_AUSENCE` e saía com
código 1, bloqueando os gates subsequentes.

**Mudança:** a descoberta passou a consultar o PATH do processo primeiro e, na falta, a cópia
portátil (mesmo padrão de `tools/build_video.py:get_ffmpeg`/`get_ffprobe`), aplicada também ao
`_ffprobe_metadata`, com a origem do binário reportada no resumo JSON (`"PATH"` | `"portatil"`).
CLI, códigos de erro (`FFMPEG_AUSENTE`, `FFPROBE_AUSENTE`, `FFMPEG_INVALIDO`) e contrato JSON
mantidos.

**Testes:** `tools/tests/test_workspace_doctor.py` 24/24 (novos testes 19–24: PATH, portátil,
precedência PATH, ausência, doutor com PATH-only e doutor com portátil-only) e
`tools/tests/test_workspace_doctor_repair.py` 25/25.

**Reprodução controlada:** com ffmpeg/ffprobe apenas no PATH, antes do fix saía
`FFMPEG_AUSENTE`+`FFPROBE_AUSENCE` (exit 1); depois do fix, encontrados via `origin: "PATH"` e sem
erros de ausência. Quando o binário está realmente ausente (estação sem FFmpeg instalado), a gate 5
continua reportando `FFMPEG_AUSENTE`/`FFPROBE_AUSENCE` — comportamento intencional.

**Evidence:** `.workspace/tmp/evidencia-fix-portabilidade.md` (transitório, não versionado).

Nenhum caminho de máquina fixo foi introduzido; todos os artefatos de execução permanecem sob
`<RAIZ>/.workspace/`.

## Validação da Etapa 6 na main — 21/11/2026

O GitHub Actions aprovou o commit `9a800d1` no Windows e no Ubuntu, com a suíte Python de render obrigatório, a prova de `TextOverlayPlan` (`--text-overlays`) e a prova HTTP de clipes na porta `8808`. Consulte o [run 44904714554](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/44904714554).

A Etapa 6 foi consolidada em `08555ad`. O commit `2439fb0` estabilizou os gates de render e isolou a geração dos testes de cards. O commit `9a800d1` corrigiu os nomes dos binários nas fixtures do `workspace_doctor` para as duas plataformas. As entregas versionadas da Etapa 6 foram preservadas.

## Referência

- Data da atualização: 2026-11-18
- Branch de referência: main
- Commit da main consultada: [2c409676e58e4e118d865821b9a0cbdd93a22364](https://github.com/Jonatasbottaro/marcasalao-marketing/commit/2c409676e58e4e118d865821b9a0cbdd93a22364) — revisão de `AGENTS.md` que fixou a raiz oficial como o próprio checkout com `.workspace/` dentro dele; base sobre a qual a integração do R002 foi commitada. A redação portável de 12/11/2026 substituiu o caminho literal por `<RAIZ>` = `git rev-parse --show-toplevel`
- Merge de integração do piloto local R002: `b7ed1d9bbf397f5e9f14bfddc62c67aa0d4f5cf9`, a partir da branch técnica `codex/r002-video-local-agenda` (HEAD `b59076918eea6a2eaecda90bf2ec3c8cb4ac6c60`), com commit corretivo único `0ac4bde8e5096ecdf4913a48ad453e066346b213`
- Merge de integração da execução local de TEMPORAL-02: `5376890974d4baf49b341297a9b7b0071a680dc6`, a partir da branch `codex/temporal-02-execucao-local` (HEAD `63d04d5e4476e13a34f4636b19a08e642627b70b`), por pedido explícito do titular em 12/11/2026 de atualização completa do remoto
- Merge de integração da validação consolidada do pipeline criativo: `c461a3ca11e51ffe7082f7b11661632c0024def0`, a partir da branch técnica `codex/content-pipeline-validation` (HEAD `2fa8f04`), por autorização explícita do titular em 12/11/2026, com os três commits originais preservados (`3931993`, `3527a19`, `2fa8f04`)
- Integração do segundo consumidor real (Multitrack Hub) e dos casos de pipeline: fast-forward `f8ad1ea..36551ded3e34520a4e7da3c07ee413b19020956b`, a partir da branch técnica `codex/multitrack-pipeline-consumer`, por autorização explícita do titular em 12/11/2026 (entrega multiprojeto), com os três commits originais preservados (`54bfd6f`, `8d1b131`, `36551de`)
- Merge de integração do CreativeExecutionPackage v1: `dbf4d31c9f0882827f9fdf9bb79f18f00b3d092d` (merge commit, sem squash/rebase), a partir da branch técnica `codex/creative-execution-package-v1` (HEAD `d016218a52acbff33c50542e5f17fadd0a3910f9`), por autorização explícita do titular em 12/11/2026 (pacote técnico de execução v1), com os quatro commits originais preservados (`d43a9ec`, `b5bc7a0`, `df7fe90`, `d016218`)
- Merge de integração do executor local simulado v1: `2824728300f20c89fe02717e29130895996ae85b` (merge commit, sem squash/rebase), a partir da branch técnica `codex/simulated-execution-runner-v1` (HEAD `842322ff51f7fadf3d2702770f4bfb6b48800f88`), por autorização explícita do titular em 12/11/2026 (executor local simulado v1), com os quatro commits originais preservados (`87b1a33`, `1e17a71`, `d8cb07f`, `842322f`)
- Commit técnico da fatia Workflow: `f5842107a0f307b4cc208c15fc4509c6d7d31f72`
- Ratificação da fatia Workflow: registrada pelo titular em 2026-11-11, restrita ao escopo homologado de `f584210`
- Merge de integração do BeatPlan v1: `d5761b1f37d1a5b5e55e2f1b7422c969e6194957`
- HEAD técnico reconciliado do BeatPlan: `7d919fc208ac4dfeebe5b0b65a959171e5f093f2`, da branch `codex/reconcilia-beat-plan-v1`
- Regra permanente de armazenamento na raiz do projeto: [AGENTS.md](../../AGENTS.md), com a raiz vigente registrada em `2c409676e58e4e118d865821b9a0cbdd93a22364`
- Orientação de segurança de worktrees sob a convenção `.workspace/`: `79fd5dae1db5450960d4cebe922ea26b71d8b6c5`
- Limpeza de branches remotas: 14 branches excluídas em 11/11/2026 por autorização explícita do titular; 7 branches remotas restantes. Detalhe na seção Limpeza de branches remotas
- Fonte: Git e documentos da main consultada; evidências da homologação técnica e do GitHub Actions vinculadas aos respectivos commits, sem nova execução de gates nesta atualização documental

O último commit técnico da main e do núcleo `platform/` é o merge `2824728` do executor local simulado v1 (contratos `SimulatedExecutionPlan`/`SimulatedExecutionReport`, compilador puro, runner com falha/cancelamento/retomada, artefatos textuais simulados, hashes SHA-256, writer transacional, multicase, CLI `content:simulate-execution`, fixtures dos dois consumidores e suíte de 807 testes); o anterior é o merge `dbf4d31` do CreativeExecutionPackage v1 (contrato, schema draft-07, gerador puro, validador puro, serialização canônica, packageId determinístico, geração multicase, CLI transacional `content:build-execution-packages`, fixtures dos dois consumidores e suíte de 755 testes); o anterior a esse é o fast-forward `36551de` do segundo consumidor real (Multitrack Hub) e dos casos de pipeline (`ContentPipelineCaseManifest`, resolvedor seguro, CLI `content:validate-cases`, fixtures da Multitrack Hub e suíte de 709 testes); e o anterior a esse é o merge `c461a3c` da validação consolidada do pipeline criativo (`validateContentPipeline`, CLI `content:validate-pipeline`, fixtures e suíte de 651 testes); a execução local de TEMPORAL-02 permanece integrada pelo merge `5376890` e o piloto local R002 pelo merge `b7ed1d9`. A validação consolidada do pipeline é uma capacidade estritamente local e determinística interna à `platform`, sem alterar a API pública mínima (`composition-validation-api.ts`), sem subpaths públicos, sem entrar no Temporal e sem envolver renderização, mídia ou deploy. A Activity `validateCompositionActivity` permanece integrada e ratificada no escopo de **TEMPORAL-02-03**; o Workflow `validateCompositionWorkflow`, seu contrato de resultado, o classificador de falhas e a Retry Policy estão integrados e homologados tecnicamente em `f584210` e **ratificados pelo titular em 2026-11-11**, com escopo estrito detalhado na seção TEMPORAL-02 — Fatia Workflow. A ratificação não aprova o PRD completo nem autoriza qualquer fatia posterior. O cliente de validação, `workflow.start` da aplicação, Workflow ID determinístico, políticas de reuso e conflito, colisão sanitizada, Worker local, replay formal e o gate Elephant–Goldfish de TEMPORAL-02 estão **integrados em escopo estritamente local** pelo merge `5376890` (12/11/2026); Worker de produção, servidor Temporal remoto, namespace de produção, `contentHash` e deploy continuam ausentes e bloqueados. O R001 está integrado no núcleo e o **BeatPlan v1 está integrado tecnicamente como fatia interna da `platform`**, sem ampliar a API pública. A **regra permanente de armazenamento** é normativa em [AGENTS.md](../../AGENTS.md) e vale para qualquer clone; detalhe na seção Governança de armazenamento e áreas de trabalho. Após a auditoria, o titular autorizou e foi executada a **limpeza de 14 branches remotas**; a única pendência real de branch é a PR #1 (`codex/ai-memory-integration`).

Os marcos permanecem distintos e não se substituem:

- commit técnico final de TEMPORAL-01: `07e38f47df50fd6d8b264bc999fe4082be4b2bb6`;
- merge da estrutura `docs/contexto/` pela PR #7: `fbd222d996527f6cf226051a8526f932accd7e5e`;
- correção pós-merge do contexto: `3304e82aedf5db59d6507ece6ca20b4df46ac973`;
- integração documental do PRD de TEMPORAL-02: `33b46ce54649fc60340c2e85b15d0b39ad112cff`;
- atualização documental do contexto com o PRD de TEMPORAL-02: `d2ebab2cf773cefa24320d26921122d75b3eaa8e`;
- integração técnica de TEMPORAL-02-01 (fronteira pública mínima da `platform`): `f202377fac721aff1d4143a2598f76c03062f0ac`;
- fechamento documental e de higiene de TEMPORAL-02-01: `f1da1f9d0b62bf94be44779b8db4e00610dd7ee5`;
- integração técnica de TEMPORAL-02-02 (contrato de entrada versionado e preflight local em `orchestration/temporal/`): `29b40783320360350e59a13e39f49a60d2308507`;
- atualização documental do contexto pós-TEMPORAL-02-02: `285e5a7c7f956a9628bbbd6055d270844f195a8e` / `8a0a13250c38ee7512bd0bd85d4495179927e8fb`;
- integração técnica de TEMPORAL-02-03 (Activity real `validateCompositionActivity`): `db84270ad3e51eecb0b562fcdf3a7e36941288ab`;
- registro da ratificação e contexto de TEMPORAL-02-03: `8f94e0205b470b46da918d78f8136fafa9a2286a`;
- integração técnica da fatia Workflow de TEMPORAL-02: `f5842107a0f307b4cc208c15fc4509c6d7d31f72`;
- integração do R001: `e86f3c9ef939ac7536ecf39a65cf4f6ee97e4b52`, contendo a reconciliação `8e17785a5634167f8abdaebacb8388276b909cab`;
- reconciliação técnica do BeatPlan v1 sobre a main que já contém R001: `7d919fc208ac4dfeebe5b0b65a959171e5f093f2`, com cinco commits temáticos preservados (`9c872a6`, `d46ea5a`, `4230eba`, `559d22c`, `7d919fc`);
- merge de integração do BeatPlan v1 interno: `d5761b1f37d1a5b5e55e2f1b7422c969e6194957`;
- atualização documental do contexto com o BeatPlan v1 integrado: `c50dc86fb430861b3e8f3f4f89f0f95df54330fd`;
- registro da regra permanente de armazenamento na raiz do projeto: `9908f3b6424a196464ed0557294a8efb0445774a`;
- reforço da segurança de worktrees na regra de armazenamento: `79fd5dae1db5450960d4cebe922ea26b71d8b6c5`;
- atualização documental do contexto com a regra de armazenamento e a auditoria de branches: `ed7e8f1e7146b3c754b4c13b2d8ba87ebf316a0e`;
- limpeza de 14 branches remotas autorizada pelo titular em 11/11/2026, posterior a `ed7e8f1` e registrada por esta atualização (exclusão de refs remotas, sem commit de código).
- registro documental da limpeza de branches em `3c44ae4408cdc1a03dad61d659e0dde0c502f829`;
- atualização da raiz oficial de armazenamento no `AGENTS.md` em `2c409676e58e4e118d865821b9a0cbdd93a22364`;
- integração do piloto técnico local R002 (vídeo sem áudio): merge `b7ed1d9bbf397f5e9f14bfddc62c67aa0d4f5cf9` com os três commits originais `2e663e3`, `040e290`, `b590769` preservados, mais o corretivo `0ac4bde8e5096ecdf4913a48ad453e066346b213`; detalhe na seção R002 — piloto técnico local de vídeo sem áudio;
- integração da execução local de TEMPORAL-02: merge `5376890974d4baf49b341297a9b7b0071a680dc6` com os três commits da branch `codex/temporal-02-execucao-local` (`f69fb08`, `91721a3`, `63d04d5`) preservados; detalhe na seção TEMPORAL-02 — Execução local integrada;
- integração da validação consolidada do pipeline criativo: merge `c461a3ca11e51ffe7082f7b11661632c0024def0` com os três commits da branch técnica `codex/content-pipeline-validation` (`3931993`, `3527a19`, `2fa8f04`) preservados; detalhe na seção Validação consolidada do pipeline criativo.
- integração do segundo consumidor real (Multitrack Hub) e dos casos de pipeline: fast-forward `f8ad1ea..36551ded3e34520a4e7da3c07ee413b19020956b` com os três commits da branch técnica `codex/multitrack-pipeline-consumer` (`54bfd6f`, `8d1b131`, `36551de`) preservados; detalhe na seção Segundo consumidor real — Multitrack Hub e casos de pipeline.
- integração do CreativeExecutionPackage v1: merge commit `dbf4d31c9f0882827f9fdf9bb79f18f00b3d092d` com os quatro commits da branch técnica `codex/creative-execution-package-v1` (`d43a9ec`, `b5bc7a0`, `df7fe90`, `d016218`) preservados, sem squash/rebase; detalhe na seção CreativeExecutionPackage v1 — pacote técnico de execução.
- integração do executor local simulado v1: merge commit `2824728300f20c89fe02717e29130895996ae85b` com os quatro commits da branch técnica `codex/simulated-execution-runner-v1` (`87b1a33`, `1e17a71`, `d8cb07f`, `842322f`) preservados, sem squash/rebase; detalhe na seção Executor local simulado v1.
- integração do primeiro adaptador de render local de prova (autorizada em 12/11/2026, **integrada na main** pelo merge commit `5be61b8cb3c1894088aae950a81469633447c45f`): branch `codex/local-render-adapter-v1`, a partir de `fbaf2b76943771bbc1a45c1768f39edbfcf67008`; detalhe na seção Adaptador de render local de prova — integrado na main.
- integração da redação portável da raiz de armazenamento (autorizada pelo titular em 12/11/2026): merge commit `a9118752c593b8bcd7b4636ad948055b77cb5687`, a partir da branch documental `codex/corrige-contexto-raiz-portavel` (HEAD `83eb4e5b8563aaf0c21cdb4fe5cc964c55110557`, commits `1d731cf` e `83eb4e5` preservados). A raiz oficial passa a ser o próprio checkout principal de cada estação (`<RAIZ>` = `git rev-parse --show-toplevel`), com `.workspace/` dentro dele; o invariante são os arquivos versionados alinhados por Git, não o caminho literal. Substância da regra de armazenamento inalterada; nenhum repositório realocado.
- integração da biblioteca de mídia por trabalho conectada ao Planejamento (autorizada pelo titular em 14/11/2026): merge commit `5d9a900` da PR #8, a partir da branch técnica `codex/media-library-v1` (HEAD `46f5d93`, commits `270759c`, `c06dff9`, `46f5d93` preservados), sobre o checkpoint `c9601990d4dbb3b291402adb23f17710115b1509`; contratos `VisualAnchor` v1 e `ImageRequest` v1, aba **Mídias**, **Preparar imagem** no Planejamento, adaptadores manual/simulador/Google Gemini opcional e prova HTTP dedicada no CI; detalhe na seção Biblioteca de mídia por trabalho — integrada.
- integração do histórico da sessão de governança e do checklist de alinhamento entre estações (autorizada pelo titular em 12/11/2026): merge commit `8c209677d556678c7ed597c2ce6ead6374980422`, a partir da branch documental `codex/historico-sessao-2026-11-12` (HEAD `3e6cda0ee2ca705ba1755bab9ca55617b69059d7`, commits `1878c3f` e `3e6cda0` preservados). Versiona em `docs/historico/` o registro da sessão de governança de armazenamento/auditoria/limpeza de branches (11–12/11/2026) e o checklist de alinhamento entre estações, para que a continuidade viaje pelo Git e não dependa de `.workspace/` local. Registros de consulta: não autorizam produção, publicação, mídia, deploy nem nova fatia de TEMPORAL-02.
- integração do pipeline local de renderização a partir de casos (autorizada pelo titular em 12/11/2026): CLI `tools/render_pipeline.py`, prévia (`--plan-only`), render e2e com pacote canônico gerado em memória, promoção atômica com manifesto de entrega versionado (`delivery-manifest.json`), testes e CI dedicados; detalhe na seção Pipeline local de renderização a partir de casos — integrado na main.
- integração do piloto de composição com títulos editáveis (`--text-overlays`) no pipeline local: contrato `TextOverlayPlan` v1 puro, validador puro, serialização canônica, espelho draft-07, paridade Ajv, suporte na ponte Node e CLI `render_pipeline.py` com posicionamento superior de títulos sobre o vídeo sem áudio, preservação de legendas e narração, rastreabilidade no manifesto e prova visual de reaproveitamento de assets; detalhe na seção Piloto de composição com títulos editáveis — integrado na main;
- integração de estilos visuais reutilizáveis (`VisualStyle` v1) nos títulos editáveis: contrato `VisualStyle` v1 puro, validador puro, serialização determinística com normalização de cores hexadecimais, espelho draft-07, paridade Ajv, desacoplado de `caseId` e compartilhável entre marcas, suporte a `--visual-style` na CLI e na ponte Node, conversor de cores/métricas para estilos ASS em `tools/render_local.py`, correção de planos vazios (`overlays: []`), promoção transacional com rastreabilidade no manifesto (`delivery-manifest.json`), prova visual automatizada (MAE) demonstrando reuso de assets e variação estrita do estilo, reuso no caso Multitrack Hub e CI dedicado (`c6a9a831fd75d91d575b8b61f82f408535d8bd47`); detalhe na seção Estilos visuais reutilizáveis (VisualStyle v1) nos títulos editáveis — integrado na main.
- integração do inventário de mídia de ponta a ponta (`AssetManifest` v1): contrato `AssetManifest` v1 puro, validador puro, serialização canônica, espelho draft-07, paridade Ajv, montador CLI `tools/prepare_asset_manifest.py` com deduplicação de arquivos repetidos e licença declarada ou `pending`, prévia (`--plan-only`), verificação de integridade e FFprobe uma vez por asset único (`--check-assets`), staging isolado dos bytes verificados com rastreabilidade no `delivery-manifest.json` e suporte a imagem reutilizada e clipe de vídeo `.mp4` local; detalhe na seção Inventário de mídia de ponta a ponta (AssetManifest v1) — integrado.
- integração da produção de vídeo por entrada única (`VideoRequest` v1 + `tools/produce_video.py`), autorizada pelo titular em 13/11/2026: contrato `VideoRequest` v1 puro (`platform/src/video-request-contract.ts`, `validate-video-request.ts`), compilador puro `compile-video-request.ts` que deriva `Composition`/`BeatPlan`/`OutputPlan`/`CreativeExecutionPackage`/associação de mídia/títulos por perfil resolvendo perfis apenas pelo catálogo (`resolveOutputPlan`) e validando pelo pipeline canônico, espelho draft-07 `video-request.schema.json` com paridade Ajv, modo `--video-request` na ponte Node, montador de inventário por material (`build_asset_manifest_from_registry`), CLI `tools/produce_video.py` (prévia sem FFmpeg/gravacao, exportação dos três destinos `instagram-reels-video`/`facebook-reels-video`/`youtube-shorts` a partir de um pedido, reexportação de um perfil com promoção transacional, `index.json` verificável, falha isolada preservando a entrega anterior), gerador `tools/make_request_media.py`, exemplos versionados das duas marcas em `tools/produce/examples/` e prova de CI em Ubuntu/Windows com `REQUIRE_RENDER=1`. Casos gerados como rascunhos editoriais; API pública inalterada; sem áudio, fornecedor, Temporal ou publicação. Branch técnica `codex/produce-video-single-input-v1` (commits `4561928`, `9651ece`, `29d9e7a`, `2ae34dc`, `f639b10`, `4bc0379`), **integrada na main pelo merge commit `2ba0ee010a24a6183a57e0d67d2214228b033aa3`**; detalhe em [tools/produce/README.md](../../tools/produce/README.md) e [tools/render/README.md](../../tools/render/README.md), seção Produção por entrada única.
- integração do painel local de vídeo pelo navegador (`Video Studio`, `tools/video_studio.py` + `tools/studio/`), autorizada pelo titular em 13/11/2026: servidor HTTP stdlib em `127.0.0.1` com interface HTML/CSS/JS sobre o pipeline existente (projetos/perfis do catálogo + allowlist, cadastro de mídia reutilizável, editor de cenas, rascunho `VideoRequest v1`, prévia sem FFmpeg, exportação em segundo plano, visualização/download por referências verificadas nos manifestos e reexportação por perfil); validação de Host/Origin, contenção à raiz e argumentos estruturados. Inclui a correção de `merge_index` em `tools/produce_video.py` separando `lastAttempt` de `lastValidDelivery` (leitura de índices v1, validação do dono do destino, lock de exportações concorrentes, substituição atômica e reconciliação pelos manifestos promovidos). Prova em navegador (Playwright) com os três destinos das duas marcas, reprodução de MP4, download de SRT/TXT, reexportação com reutilização de mídia e falha que preserva a entrega anterior; FFprobe 1080×1920@30 com zero áudio. API pública inalterada; sem publicação. Branch técnica `codex/video-studio-local-v1` (commits `4deed80`, `29b9cba`, `beaecee`), **integrada na main pelo merge commit `8fec01cb2bb4094f7a04ae617ea157ba449fb54d`**. Detalhe em [tools/produce/README.md](../../tools/produce/README.md), seção Painel local (Video Studio).
- integração do R003 — módulo local de carrosséis acessível pelo painel (autorizado pelo titular em 13/11/2026): contrato `CarouselRequest v1` puro (`platform/src/carousel-request-contract.ts`, `validate-carousel-request.ts`, espelho draft-07 + paridade Ajv), exportador `tools/produce_carousel.py` (JPEGs 1080×1080 com layout reutilizável de margens/contraste/quebra de linha e overflow por card, nomes numerados, `carousel.zip` na ordem, `carousel-manifest.json` com id/dimensões/caminhos/tamanhos/SHA-256, promoção do conjunto sob lock preservando a última entrega válida e refletindo remoção de cards), aba **Carrosséis** no Video Studio (editor de cards, prévia, exportação, imagens na ordem do manifesto + download individual e ZIP) e correção de `export_status` (finaliza o job uma vez, resultado em cache em consultas repetidas). Perfil `instagram-feed-image-square` resolvido pelo catálogo + allowlist. Prova em navegador das duas marcas, reexportação com reutilização de mídia e falha que preserva a entrega anterior; CI com prova de carrossel em Ubuntu/Windows preservando a de vídeo. API pública inalterada; sem publicação. Branch técnica `codex/r003-carousel-local-v1` (commits `af59477`, `f2b5ba1`, `9fd83a2`, `aed4687`, `da16492`), **integrada na main pelo merge commit `7902e569360e76fc4f18fd4bda82800bf96615ad`**. Detalhe em [tools/produce/README.md](../../tools/produce/README.md), seção Carrosséis (R003).
- integração da aba **Motion** (contorno retangular animado) no Video Studio (autorizada pelo titular em 13/11/2026): contrato `MotionPlan v1` puro separado do pedido (`platform/src/motion-plan-contract.ts`, `validate-motion-plan.ts`, `resolve-motion-plan.ts`, espelho draft-07 + paridade Ajv), com `requestId` e efeitos por `sceneId` (região relativa ao quadro final, cor, espessura, intervalo relativo à cena; um efeito por cena); tempos absolutos resolvidos pela timeline canônica; incompatibilidade reportada para cena com zoom. `tools/produce_video.py --motion-plan` (prévia sem FFmpeg + exportação + `--profile`); o contorno RGBA (reuso do piloto R002) é aplicado sobre o quadro enquadrado **antes** de títulos/legenda, com entrada/saida suaves; o plano canônico é promovido com o vídeo e registrado no manifesto/relatório (intervalos e regiões). Aba Motion marca o retângulo sobre a prévia enquadrada, ajusta intervalo/cor/espessura, salva/reabre o plano, exporta e assiste; jobs com consultas simultâneas finalizando uma vez. Prova em navegador (agenda fictícia, quadros antes/durante/depois, recoloração com hashes de mídia/SRT/TXT inalterados, Multitrack Hub); FFprobe 1080×1920@30 sem áudio; CI com prova do efeito em Ubuntu/Windows junto das regressões de vídeo e carrossel. Branch técnica `codex/motion-outline-v1` (commits `5b46a57`, `dc7c1e7`, `d46ab02`, `5865558`), **integrada na main pelo merge commit `a825ded6dcfcb33ac4d77f0d315ca311147e2eb5`**. API pública inalterada; sem publicação.

- fechamento da **primeira versão utilizável do Studio local** (`codex/studio-usable-v1`, integrada na `main` em `52640845e8e194ed3697ff37faa3b4722cf162bd` em `2026-11-13` sobre `5cdcbedeee75a2492574f8f4cb8809809728a945`): prontidão explícita do ambiente (`python tools/video_studio.py --check [--json]` e `/api/readiness`), cadastro e listagem de projetos (`ProjectManifest` v1 validado pelo núcleo antes da escrita em `.workspace/studio/projects/`), filtragem de perfis compatíveis por projeto + allowlist + módulo (`video`, `carousel`, `motion`), tela inicial **Trabalhos & Projetos** com demonstração guiada em 1 clique (Marca Salão / Multitrack Hub), trabalhos persistentes (`.workspace/studio/works/<id>/`) com derivação automática de rascunhos/mídias compartilhadas/entregas e salvamento atômico sem exigir digitação de caminhos ou JSON manual, edição e retomada multi-cena na aba **Motion**, persistência de status de exportação em `.workspace/studio/export-status/` distinguindo tentativas falhas ou interrompidas (`interrupted` após reinício do servidor) de `lastValidDelivery`, e utilitário `render_local.fs_path` para suporte a caminhos longos no Windows (`MAX_PATH >= 260`). Validado localmente com `926/926` testes da `platform`, `143/143` testes Python com `REQUIRE_RENDER=1`, prova end-to-end em navegador Google Chrome real via CDP (projeto, trabalho, exportação 9:16/1:1/Motion multi-cena, dois reinícios de servidor, reexportação reutilizando mídia e preservação de entrega válida após falha controlada) e prova HTTP expandida no workflow CI; API pública da `platform` inalterada, sem publicação.
- implementação da aba **Planejamento no Studio local** (`codex/studio-planning-v1`, sobre `05f5bc5e4b68dbd9b1b26ccac8b9884997f4a619`): contrato versionado `PlanningSuggestion` v1 (`platform/src/planning-suggestion-contract.ts`, `platform/src/validate-planning-suggestion.ts`, `platform/schemas/planning-suggestion.schema.json`, ponte `--planning-suggestion` em `tools/render_bridge.mjs`), módulo de planejamento em 3 etapas (`tools/studio_planning.py`, `work.paths.planningFile` -> `planning.json`), adaptador desacoplado de LLM local OpenAI-compatible (`tools/llm_adapter.py`, `POST /v1/chat/completions`, padrão `qwen3:8b` desativado por padrão, `ImageProviderExtensionPoint` sem geração automática externa), rotas `/api/works/planning/*` e `/api/llm/config` em `tools/video_studio.py`, aba `#mode-planning` e sugestões clicáveis no Motion (`tools/studio/planning.js`), checagem de políticas por marca/projeto, proteção `pending_media`, concorrência otimista HTTP `409` e revalidação localizada `copy_outdated` por canal sem reencode de MP4;
- implementação de **Revisão & Entrega e pacote ZIP de entrega no Studio local** (`codex/studio-review-delivery-v1`, integrada na `main` em `05f5bc5e4b68dbd9b1b26ccac8b9884997f4a619`): separação da lógica em `tools/studio_review.py` e `tools/delivery_package.py` integradas a `tools/video_studio.py` e à aba **Revisão & Entrega** em `tools/studio/{index.html,style.css,app.js}`. Registra a ficha editorial (`editorial.json`) com briefing e textos de publicação por canal (`copySha256`) totalmente dissociados de legendas `.srt` e roteiro de narração `.txt` (trabalhos legados abrem com a ficha em branco); grava vínculo automático das exportações (`VideoRequest`, `CarouselRequest`, `MotionPlan` e `mediaOrigins`) mantendo revisão por versão (`review-state.json` com `deliveryVersionId`, `draftFingerprint` e `artifactsFingerprint`); isola invalidações (`copy_outdated` restrito ao canal alterado, `MotionPlan` afetando apenas `motion`, `reexported_pending` preservando histórico de versões anteriores, bloqueio de `approved_for_local_delivery` em entregas legadas/externas `unlinked` permitindo `changes_requested`, preservação de histórico/avisos de falha/`lastValidDelivery`/ZIP válido anterior após reinícios e controle de concorrência HTTP `409`); empacota e promove atomicamente o ZIP final (`.workspace/studio/works/<id>/deliveries/package/delivery-package.zip`, `package-manifest.json` e `index.json` via `acquire_promotion_lock` + `promote_with_backup`, separando `briefing/`, `textos-por-canal/`, `video/<profileId>/`, `motion/<profileId>/` e `carousel/<profileId>/` com verificação SHA-256) pelas rotas `GET /api/works/review`, `POST /api/works/editorial/save`, `POST /api/works/review/decide`, `GET /api/works/artifact-text`, `GET|POST /api/works/package` e `GET /api/works/package/download`. Validado com `926/926` testes da `platform`, `146/146` testes Python com `REQUIRE_RENDER=1` (incluindo `StudioReviewAndDeliveryPackageTest`), prova end-to-end em Chrome real via CDP (`browser-e2e.json` + 5 capturas para Marca Salão `27` arquivos/`4` MP4s e Multitrack Hub `8` arquivos/`1` MP4, edições isoladas, falha + reinício e trabalho legado bloqueado) e prova HTTP de ZIP no workflow CI; API pública da `platform` inalterada, sem publicação.
- implementação de **produção em lote com fila local persistente no Video Studio** e **correção da largura do player horizontal na Revisão** (`codex/studio-production-queue-v1`, sobre `c2758f1f5a498c0dff6021fc5588ac2c29cbafa0`, registro de aceite em [2026-11-15-fila-producao-lote-aceite.md](../historico/2026-11-15-fila-producao-lote-aceite.md)): fila SQLite persistente em `.workspace/studio/production-queue.sqlite` (`tools/studio_queue.py`, esquema v1), planejamento por catálogo/allowlist/capacidade (`POST /api/queue/plan`), enfileiramento idempotente com snapshots/hashes congelados (`POST /api/queue/enqueue`), executor único em série por workspace com cerca de tentativa (`--attempt-id` + `--fence-file` em `tools/produce_video.py`, `tools/produce_carousel.py` e `tools/render_pipeline.py` sob `acquire_promotion_lock`), proteção compartilhada com `Studio.start_export`, retomada após reinício (`recover_on_startup`), cancelamento (`POST /api/queue/cancel`), repetição com tratamento de `MEDIA_DIVERGENCE` (`POST /api/queue/retry`), resumo JSON (`GET /api/queue/batch/summary`), seleção múltipla + modal `#batch-export-dialog` + aba **Fila de Produção** (`#mode-queue`) e correção de `.review-card video` em `tools/studio/style.css` (`max-width: 100%; max-height: 460px;`). Validado localmente com `324/324` testes de `platform`, `233/233` testes Python com `REQUIRE_RENDER=1` (incluindo `tools/tests/test_studio_queue.py`), prova HTTP `tools/ci_studio_queue_proof.py` integrada ao CI e prova E2E em Chrome headless via CDP em `1280x800` e `390x844`; API pública da `platform` inalterada, sem publicação.
- implementação da **exportação multiformato no Studio local** (`codex/multi-format-export-v1`, a partir do checkpoint `68b2721cb0d08a28b015b52ec25a56af89708f25`, **integrada na main pelo merge commit `bff2e46` da PR #9**, com os três commits originais preservados: `2ee50d8`, `81f40ad`, `6c48f20`): fonte compartilhada de exportabilidade local por módulo (`platform/src/output-profiles/local-export.ts`, consumida por CLI/API/Planejamento/biblioteca/seletores), vídeo `youtube-video-horizontal` 1920×1080@30 H.264 sem áudio com enquadramento fit+pad documentado e títulos/legendas ajustados ao 16:9 preservando os estilos 9:16, carrossel `instagram-feed-image-portrait` 1080×1350 com layout/manifesto dirigidos pela geometria e overflow por card, Motion restrito a 9:16 com diagnóstico `MOTION_LOCAL_UNSUPPORTED_GEOMETRY` por perfil, pedidos de imagem com geometria do perfil (16:9/4:5) e nota de reenquadramento, revisão localizada por canal/perfil e ZIP multiformato com manifesto conferido contra os bytes. Detalhe na seção Exportação multiformato — integrada.
- implementação da **edição de gravações e cortes por cena no Video Studio** (`codex/recording-cuts-v1`, a partir do checkpoint `566c05ac890362c030059501ff26a72aa42e7700`, **integrada na main pelo merge commit `74e9b54` da PR #10**, com os quatro commits originais preservados: `dacb7b9`, `8482a11`, `070ab49`, `cb4c7e5`): `sourceStartMs` opcional por cena de vídeo no `VideoRequest v1` (saída derivada, imagem só duração, legado parte de zero, omitido ≡ zero na versão efetiva), importação de MP4 H.264 pelo navegador em blocos com FFprobe e promoção conjunta arquivo + registro (versões preservadas), `/source-media` com HTTP Range, editor de cortes por cena (player mudo, Marcar entrada/saída, Reproduzir trecho, erro junto da cena, duplicar/reordenar), render com seek preciso entre keyframes e conferência do fim contra a duração da faixa de vídeo (`SOURCE_CUT_OUT_OF_RANGE`), `sourceCuts` no manifesto/relatório e no ZIP, revisão com `draft_outdated` por mudança de início em vídeo e Motion. Detalhe na seção Edição de gravações e cortes por cena — integrada.
- implementação de **enquadramento por cena e por destino, com prévia da montagem no Video Studio** (PR #11 integrada na `main` em `cfb0e62ec15ad7609f32108e2e458da6bb2a3e46`, CI pós-merge verde nos runs `43671676275` e `43671676254`): `framingByProfile` opcional por cena no `VideoRequest v1` (`centerX`/`centerY` em `[0, 1]`, `zoomPercent` inteiro em `[100, 300]`, origem superior esquerda, ausente ≡ Ajustar), validação contra catálogo/allowlist com restauração de perfis removidos e `--plan-only --json` puro, cálculo centralizado de recorte par em `tools/render_local.py` (com diagnóstico `FRAMING_MEDIA_METADATA_UNSUPPORTED` para rotação/SAR e retorno a Ajustar), controles visuais/teclado/arraste + `#v-assembly-timeline` + player mudo `#v-preview-player` com prévia em resolução menor por perfil via HTTP Range `206` e cache `<= 4` arquivos em `.workspace/studio/works/<id>/previews/`, revisão `draft_outdated` localizada por destino (além de Motion `9:16` quando afetado), hashes de mídia/SRT/TXT e outro perfil preservados na reexportação isolada e `framings` + `sourceCuts` registrados no ZIP. Detalhe na seção Enquadramento por cena/destino e prévia da montagem.
- implementação da **biblioteca de mídia por trabalho conectada ao Planejamento** (`codex/media-library-v1`, a partir do checkpoint `c9601990d4dbb3b291402adb23f17710115b1509`, **integrada na main pelo merge commit `5d9a900` da PR #8**, com os três commits originais preservados: `270759c`, `c06dff9`, `46f5d93`): contratos internos `VisualAnchor` v1 e `ImageRequest` v1 na `platform` (contratos puros, validadores, espelhos draft-07 com paridade Ajv, ponte `--visual-anchor`/`--image-request` em `tools/render_bridge.mjs`), módulo `tools/studio_media.py` (biblioteca `media-library.json` por trabalho com assets/versões imutáveis, âncoras, pedidos com candidatos e tentativas, seleções; escrita atômica, concorrência otimista `409`, inicialização legada determinística), adaptadores substituíveis em `tools/image_adapters.py` (importação manual offline, simulador determinístico marcado como simulado, Google Gemini opcional via API oficial `generateContent` com `GEMINI_API_KEY` apenas no ambiente e diagnósticos pt-BR sem retry automático), aba **Mídias** e diálogo **Preparar imagem** no Planejamento (`tools/studio/media.js`, botões em cenas/cards de `planning.js`), seleção aplicada pelo catálogo de mídia + prévia de diferenças existente, materialização de caminho/origem/licença/hash no `AssetManifest` do render, revisão localizada por peça e atualização de mídia compartilhada com identificação de todas as peças consumidoras, miniaturas por referências válidas (`GET /library-media`). Fluxo completo: Planejamento → Preparar imagem → Comparar opções → Aplicar → Exportar → Revisar → ZIP. Gates da rodada: platform 961/961 (typecheck + contratos 323/323, Node 22), Python 198/198 com `REQUIRE_RENDER=1`, prova HTTP `tools/ci_media_library_proof.py` e aceite no navegador com as duas marcas (registro em `docs/historico/2026-11-14-biblioteca-midia-aceite.md`). API pública da `platform` inalterada; `PlanningSuggestion`, `VideoRequest`, `CarouselRequest`, `MotionPlan` e `AssetManifest` v1 preservados; sem publicação. Detalhe na seção Biblioteca de mídia por trabalho — integrada.

O hash identifica o ponto consultado. Reconferir `git rev-parse origin/main`, as PRs abertas e o conteúdo integrado antes de trabalhar. As evidências de 162 testes de Workflow se referem a `f584210`. As de 626 testes da platform com BeatPlan se referem a `7d919fc` e `d5761b1`. A conclusão integral de TEMPORAL-02 depende das etapas descritas na seção Próximo passo.

## Núcleo reutilizável

### Integrado à main

- **ProjectManifest**: contrato, schema, validador, relatório, CLI e exemplos em `platform/src/project-contract.ts`, `platform/src/validate-project.ts`, `platform/schemas/project.schema.json` e `platform/examples/projects/`.
- **Composition v1**: composição declarativa por cenas e vínculo com o projeto em `platform/src/composition-contract.ts`, `platform/src/validate-composition.ts` e `platform/schemas/composition.schema.json`. Schema discriminado por tipo de cena e união discriminada no TypeScript.
- **Contratos e validadores existentes**: funções puras com relatório de códigos, erros e warnings (`platform/src/validation-report.ts`), regra lexical de caminhos compartilhada (`platform/src/relative-path.ts`) e corpus de paridade entre tipos, schemas e validadores em `platform/tests/contracts/`, com execução real dos schemas em motor draft-07.
- **Fronteira pública mínima da `platform` (TEMPORAL-02-01)**: pacote `marcasalao-marketing-platform` (`0.1.0`) com entrypoint público [`platform/src/composition-validation-api.ts`](../../platform/src/composition-validation-api.ts), exportando em runtime exclusivamente `validateComposition(composition, project)` e em tipos `Composition`, `ProjectManifest` e `CompositionValidationReport`, com declarações TypeScript habilitadas em [`platform/tsconfig.json`](../../platform/tsconfig.json), subpaths internos bloqueados pelo mapa `exports` em [`platform/package.json`](../../platform/package.json) e suíte dedicada em [`platform/tests/composition-validation-api.test.ts`](../../platform/tests/composition-validation-api.test.ts).
- **R001 — OutputProfiles e OutputPlan interno**: catálogo de perfis em [`platform/src/output-profiles/`](../../platform/src/output-profiles/), contrato [`output-plan-contract.ts`](../../platform/src/output-plan-contract.ts), schema, resolvedor e validadores integrados em `e86f3c9`, após reconciliação em `8e17785`. Os cinco [exemplos de OutputPlan](../../platform/examples/output-plans/) estão versionados em LF, com regra explícita em [`platform/.gitattributes`](../../platform/.gitattributes). OutputPlan continua interno: não amplia o entrypoint público de validação nem integra esses planos ao Temporal.
- **BeatPlan v1 interno**: contrato [`beat-plan-contract.ts`](../../platform/src/beat-plan-contract.ts), espelho draft-07 [`beat-plan.schema.json`](../../platform/schemas/beat-plan.schema.json), relatório aditivo `BeatPlanValidationReport` em [`validation-report.ts`](../../platform/src/validation-report.ts), validador [`validate-beat-plan.ts`](../../platform/src/validate-beat-plan.ts), CLI [`validate-beat-plan-cli.ts`](../../platform/src/validate-beat-plan-cli.ts) e [dois exemplos versionados](../../platform/examples/beat-plans/), integrados pelo merge `d5761b1f37d1a5b5e55e2f1b7422c969e6194957` a partir da reconciliação `7d919fc208ac4dfeebe5b0b65a959171e5f093f2`. Fatia **interna ao pacote**: não amplia o entrypoint público, não ganha subpath, não se combina com OutputPlan e não entra no Temporal. Detalhe na seção **BeatPlan v1 interno**.
- **Validação consolidada do pipeline criativo (`validateContentPipeline`)**: função pura em [`validate-content-pipeline.ts`](../../platform/src/validate-content-pipeline.ts), contrato [`content-pipeline-validation-contract.ts`](../../platform/src/content-pipeline-validation-contract.ts), CLI `content:validate-pipeline` em [`content-pipeline-validation-cli.ts`](../../platform/src/content-pipeline-validation-cli.ts), fixtures integradas em [`platform/examples/pipelines/`](../../platform/examples/pipelines/) e suíte de 34 testes dedicados (totalizando 651 testes na suíte da platform), integrados pelo merge `c461a3ca11e51ffe7082f7b11661632c0024def0`. Capacidade **estritamente interna e local**: não altera o entrypoint público, não ganha subpath, não entra no Temporal e não envolve renderização ou mídia.
- **Casos de pipeline e segundo consumidor real (Multitrack Hub)**: contrato interno [`content-pipeline-case-contract.ts`](../../platform/src/content-pipeline-case-contract.ts) (`ContentPipelineCaseManifest`), resolvedor seguro com confinamento estrito em [`resolve-content-pipeline-case.ts`](../../platform/src/resolve-content-pipeline-case.ts), validação de um caso e agregação multiprojeto em [`validate-content-pipeline-case.ts`](../../platform/src/validate-content-pipeline-case.ts), carga/descoberta em [`content-pipeline-case-loader.ts`](../../platform/src/content-pipeline-case-loader.ts), CLI `content:validate-cases` em [`content-pipeline-cases-cli.ts`](../../platform/src/content-pipeline-cases-cli.ts) e fixtures técnicas da Multitrack Hub em `platform/examples/`, integrados pelo fast-forward `36551ded3e34520a4e7da3c07ee413b19020956b` (suíte de 709 testes). Capacidade **estritamente interna e local**: não altera o entrypoint público, não ganha subpath, não entra no Temporal e não envolve renderização ou mídia. Detalhe na seção **Segundo consumidor real — Multitrack Hub e casos de pipeline**.
- **CreativeExecutionPackage v1 (pacote técnico de execução)**: contrato [`creative-execution-package-contract.ts`](../../platform/src/creative-execution-package-contract.ts), espelho draft-07 [`creative-execution-package.schema.json`](../../platform/schemas/creative-execution-package.schema.json), gerador puro [`create-creative-execution-package.ts`](../../platform/src/create-creative-execution-package.ts), validador puro [`validate-creative-execution-package.ts`](../../platform/src/validate-creative-execution-package.ts), serialização canônica [`serialize-creative-execution-package.ts`](../../platform/src/serialize-creative-execution-package.ts), aplicação multicase [`creative-execution-packages.ts`](../../platform/src/creative-execution-packages.ts), CLI transacional `content:build-execution-packages` em [`creative-execution-package-cli.ts`](../../platform/src/creative-execution-package-cli.ts) e [fixtures canônicas dos dois consumidores](../../platform/examples/execution-packages/), integrados pelo merge commit `dbf4d31c9f0882827f9fdf9bb79f18f00b3d092d` (suíte de 755 testes). O pacote é gerado **somente depois de um pipeline válido** e é uma especificação técnica imutável da execução futura: **não executa nada** — sem renderizador, Worker ou adaptador implementado, sem mídia, sem Temporal, sem alteração da API pública. Detalhe na seção **CreativeExecutionPackage v1 — pacote técnico de execução**.
- **Executor local simulado v1**: contratos [`simulated-execution-plan-contract.ts`](../../platform/src/simulated-execution-plan-contract.ts) e [`simulated-execution-report-contract.ts`](../../platform/src/simulated-execution-report-contract.ts), compilador puro [`create-simulated-execution-plan.ts`](../../platform/src/create-simulated-execution-plan.ts), validadores puros com espelhos draft-07, runner [`simulated-execution-runner.ts`](../../platform/src/simulated-execution-runner.ts) (estados, eventos, falha/cancelamento controlados, retomada segura), serialização canônica [`serialize-simulated-execution.ts`](../../platform/src/serialize-simulated-execution.ts), writer transacional [`simulated-execution-writer.ts`](../../platform/src/simulated-execution-writer.ts), multicase [`simulated-execution-multicase.ts`](../../platform/src/simulated-execution-multicase.ts), CLI `content:simulate-execution` em [`simulated-execution-cli.ts`](../../platform/src/simulated-execution-cli.ts) e [fixtures canônicas dos dois consumidores](../../platform/examples/simulated-executions/), integrados pelo merge commit `2824728300f20c89fe02717e29130895996ae85b` (suíte de 807 testes). Consome o `CreativeExecutionPackage` e produz **somente** plano, eventos, relatório, artefatos textuais simulados e hashes: o adaptador `simulation` é verificação de contrato, **não é renderer**, e nenhuma mídia é produzida. API pública inalterada. Detalhe na seção **Executor local simulado v1**.
- **CLIs existentes**: `content:validate-project`, `content:validate-composition`, `content:profiles`, `content:plan-output`, `content:validate-beat-plan`, `content:validate-pipeline`, `content:validate-cases`, `content:build-execution-packages` e `content:simulate-execution`, além de `build`, `typecheck`, `test`, `test:contracts` e `clean` em [platform/package.json](../../platform/package.json).
- **CI da plataforma**: [`.github/workflows/platform-validation.yml`](../../.github/workflows/platform-validation.yml), `Validar contratos da platform`, matriz Ubuntu e Windows × Node 22 e 24.
- **Runtime do núcleo**: Node `>=22 <25`, TypeScript compilado para JavaScript, motor de schema apenas em desenvolvimento.
- **Correção de contratos da PR #6**: integrada em 06/11/2026 pelo merge commit `0c97c2a`. A distinção entre "main anterior" e "correção pendente" que esta página mantinha foi retirada porque a main já contém o comportamento corrigido.
- **TEMPORAL-01**: piloto de orquestração em [`orchestration/temporal/`](../../orchestration/temporal/README.md), planejado em [`docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md`](../planejamento/TEMPORAL-01-piloto-de-orquestracao.md) e protegido por CI específico em [`.github/workflows/temporal-pilot-ci.yml`](../../.github/workflows/temporal-pilot-ci.yml).
- **PR #7 — contexto integrado**: [PR #7](https://github.com/Jonatasbottaro/marcasalao-marketing/pull/7) integrada à main pelo merge `fbd222d996527f6cf226051a8526f932accd7e5e` em 08/11/2026. `docs/contexto/` (`README.md`, `ESTADO-ATUAL.md`, `PROXIMOS-PASSOS.md` e `HANDOFF.md`) passou a pertencer à main e é fato integrado, não proposta em revisão. A branch `codex/atualiza-contexto-projeto` pode continuar existindo sem representar trabalho pendente; a branch remota não foi excluída.

### Em branch pública

Registrar aqui apenas o que continua fora da main, conforme o Git real:

- **PR #1 — integração de ai-memory**: [PR #1](https://github.com/Jonatasbottaro/marcasalao-marketing/pull/1), aberta. Fora do escopo técnico deste estado; não considerá-la integrada por associação.
- **Entrada MCP de Planejamento**: **integrada na `main`** em 16/11/2026 pelo merge `4976c2365900237c12ba013cb0ccb93eac4aeb95` (PR #17 fechada como integrada); CI da `main` verde em Ubuntu + Windows (run `43906457080`).

Nada acima está integrado, por mais que o trabalho exista e tenha evidência própria.

Os **clipes por API (texto para vídeo)** saíram desta lista: a branch `codex/studio-video-api-v1` foi integrada pelo merge `17179665b55496b3d4531d855c876c2951441f7f` (PR #15) e está na main; detalhe na seção própria.

O BeatPlan **saiu desta lista**: a reconciliação `7d919fc208ac4dfeebe5b0b65a959171e5f093f2` foi integrada pelo merge `d5761b1f37d1a5b5e55e2f1b7422c969e6194957` e está na main. A branch histórica `codex/core-beat-plan-v1` (checkpoint `bade62e3a720a853e6f3d18b52aa46bf544979a4`) foi **excluída do remoto** na limpeza de 11/11/2026, por autorização do titular, depois de confirmada como superseded; o checkpoint permanece como registro da origem do trabalho e como ref local de arquivo. `codex/reconcilia-beat-plan-v1` continua existindo e não representa trabalho pendente.

### Planejado ou documentado

- **R002**: integrado na main como piloto técnico local de vídeo sem áudio (merge `b7ed1d9`); detalhe na seção R002 — piloto técnico local de vídeo sem áudio. **R003**: integrado na main como módulo local de carrosséis acessível pelo painel (merge `7902e569360e76fc4f18fd4bda82800bf96615ad`, ver bullet acima) e estendido pela aba **Motion** (contorno animado, `MotionPlan v1` + `--motion-plan`); o §14 do planejamento do TEMPORAL-01 que o declarava não iniciado está superado por estas entregas locais. Nenhum dos dois publica campanhas nem entra no Temporal.
- **VisualAnchor, AudioPlan e RenderPlan**: conceitos registrados em [`docs/decisoes/`](../decisoes/MKT-PIPELINE-001-pipeline-criativo-modular.md). **VisualAnchor v1 está integrado** em escopo local interno à `platform` e à camada `tools/` pela biblioteca de mídia por trabalho (ver seção própria), mantendo a API pública mínima inalterada e sem entrar no Temporal; `AudioPlan` e `RenderPlan` seguem sem implementação. `VisualStyle` v1 e `AssetManifest` v1 já estavam integrados no mesmo escopo. Os primeiros passos da ordem declarativa (Composition → BeatPlan → TextOverlayPlan → VisualStyle → AssetManifest) cumprem contratos locais sem autorizar áudio ou deploy.
- **Qwen3.8**: família indicada para um futuro executor de texto, registrada no §15 do planejamento do TEMPORAL-01. Nada instalado, baixado, inferido ou acoplado.
- **Higgsfield**: nenhuma ocorrência em código ou documentação da main. É referência externa de conversa, não ferramenta adotada.
- **TEMPORAL-02-01**, **TEMPORAL-02-02**, **TEMPORAL-02-03**, **fatia Workflow de TEMPORAL-02**, **TEMPORAL-02** e **TEMPORAL-04**: estados próprios nas seções abaixo. As seções das fatias iniciais preservam o recorte e as evidências de cada commit; ausências registradas nesses marcos não substituem o estado atual da fatia Workflow.

## Limites do núcleo

- Composition é um contrato declarativo; não é execução do roteiro nem renderização.
- Renderer undecided é aceito e produz um warning; nenhum renderizador do novo núcleo foi implementado.
- Metadata approved é estado técnico. Não concede aprovação editorial, gravação ou publicação.
- Existência física de assets, licenças, inspeção final e prontidão para publicar não são comprovadas por `valid: true`.
- `scenes` vazio é aceito pela v1. Exigir uma cena mínima seria evolução de requisito.
- Os casos estruturais do corpus comparam os dois motores. Vínculos entre documentos, IDs de cena duplicados e overflow da soma permanecem verificações semânticas do core.
- A segunda configuração genérica do núcleo continua existindo para testar variações de idioma e formato; desde `36551de` a **Multitrack Hub é um segundo consumidor real do ProjectManifest nesse núcleo**, com fixtures técnicas próprias validadas pelo mesmo agregador, sem condicionais de marca. As fixtures são técnicas e fictícias: não são campanha aprovada nem reutilizam conteúdo publicado.

## BeatPlan v1 interno

- Status: **integrado tecnicamente na main** pelo merge `d5761b1f37d1a5b5e55e2f1b7422c969e6194957`, a partir da reconciliação `7d919fc208ac4dfeebe5b0b65a959171e5f093f2` da branch `codex/reconcilia-beat-plan-v1`.
- Natureza: tradução **temporal** declarativa de uma Composition válida em beats ordenados. Não é roteiro, não é Composition e não é renderização; não gera beats automaticamente, não contém comando de ferramenta, não contém provider de mídia e não cria arquivos.
- Autorização editorial: **não concedida**. A integração é técnica; `validationStatus: "validated"` e `metadata.status: "validated"` registram apenas revisão técnica.
- Referência: [README da platform](../../platform/README.md), seção *BeatPlan v1 (fatia interna)*.

### Componentes integrados

| Peça | Onde |
| --- | --- |
| BeatPlan v1 e contrato TypeScript | [`platform/src/beat-plan-contract.ts`](../../platform/src/beat-plan-contract.ts) — `BeatPlan`, `Beat`, enums neutros e limites documentados de texto e tags |
| Schema JSON draft-07 | [`platform/schemas/beat-plan.schema.json`](../../platform/schemas/beat-plan.schema.json), `additionalProperties: false`, executado por `ajv` |
| Relatório | `BeatPlanValidationReport` em [`platform/src/validation-report.ts`](../../platform/src/validation-report.ts), aditivo e com a mesma política de determinismo dos demais |
| Validador | [`validateBeatPlan(beatPlan, composition, project)`](../../platform/src/validate-beat-plan.ts) |
| Delegação de projeto | chama `validateProjectManifest`; manifesto inválido produz `BEAT_PLAN_PROJECT_MANIFEST_INVALID` |
| Delegação de composição | chama `validateComposition(composition, project)`; composição inválida produz `BEAT_PLAN_COMPOSITION_INVALID` |
| CLI | [`platform/src/validate-beat-plan-cli.ts`](../../platform/src/validate-beat-plan-cli.ts), script `content:validate-beat-plan` |
| Dois exemplos técnicos | [`marca-salao-pilot.beat-plan.json`](../../platform/examples/beat-plans/marca-salao-pilot.beat-plan.json) (4 beats, 10000 ms) e [`fixture-project-pilot.beat-plan.json`](../../platform/examples/beat-plans/fixture-project-pilot.beat-plan.json) (2 beats, 5000 ms, `en-US`) |
| Teste AJV | [`platform/tests/contracts/beat-plan-schema.test.ts`](../../platform/tests/contracts/beat-plan-schema.test.ts) |
| Teste do validador | [`platform/tests/beat-plan-validation.test.ts`](../../platform/tests/beat-plan-validation.test.ts) |
| Teste da CLI | [`platform/tests/beat-plan-cli-process.test.ts`](../../platform/tests/beat-plan-cli-process.test.ts) |
| Teste dos exemplos e LF | [`platform/tests/beat-plan-examples.test.ts`](../../platform/tests/beat-plan-examples.test.ts) |

A CLI recebe `--project`, `--composition` e `--beat-plan`, com `--json` opcional, sobre o mesmo `cli-input.ts` das CLIs de saída: exit `0` quando os três documentos são válidos entre si, `1` quando o JSON é legível mas o plano, o projeto ou a composição são inválidos (relatório no stdout) e `2` em erro de uso, arquivo ausente ou JSON malformado (stderr, stdout vazio).

### Regras principais

- a timeline começa em zero: o primeiro beat tem `startMs: 0`;
- beats contíguos, sem lacuna (`BEAT_PLAN_TIMELINE_GAP`) e sem sobreposição (`BEAT_PLAN_TIMELINE_OVERLAP`);
- o término do último beat é igual à duração total da Composition (`BEAT_PLAN_TIMELINE_END_MISMATCH` fora disso);
- todo `sceneId` precisa existir na Composition (`BEAT_PLAN_SCENE_NOT_FOUND`); cena e beat não têm relação um para um — um beat pode atravessar duas cenas e uma cena pode aparecer em mais de um beat;
- cena não referenciada gera **warning** (`BEAT_PLAN_SCENE_UNREFERENCED`), não erro;
- `order` é único, contínuo a partir de 1 e igual à posição no array; `projectId`, `compositionId` e `locale` devem igualar os documentos informados;
- núcleo determinístico: ordem de emissão fixa (`project` → `composition` → estrutura do plano → vínculo entre os três → relação com as cenas → timeline), sem timestamp, sem caminho absoluto, sem identificador aleatório e sem stack trace;
- sem I/O no validador, sem rede, sem relógio, sem aleatoriedade e sem mutação das entradas;
- o validador não corrige o que recebe: não gera beats, não reordena o array, não preenche lacuna, não corta beat e não altera a Composition;
- `narration` é somente `{ text }`: sem voz, provider, arquivo ou configuração de TTS; `motionIntent` e as transições descrevem intenção e não executam movimento nem animação;
- os warnings de comprimento e de tempo de leitura são heurísticas técnicas: não tornam o plano inválido, não substituem leitura humana cronometrada e não concedem aprovação editorial.

### Fronteiras públicas

- BeatPlan permanece **interno** à `platform`;
- nenhum export no entrypoint raiz: [`composition-validation-api.ts`](../../platform/src/composition-validation-api.ts) continua exportando apenas `validateComposition`;
- nenhum subpath público: o mapa `exports` de [`platform/package.json`](../../platform/package.json) expõe somente `"."`, e `marcasalao-marketing-platform/dist/src/beat-plan-contract.js` responde `ERR_PACKAGE_PATH_NOT_EXPORTED`;
- a API runtime continua somente `validateComposition(composition, project)`, Composition primeiro;
- os tipos públicos permanecem `Composition`, `ProjectManifest` e `CompositionValidationReport`;
- a CLI fica fora do tarball: `files` é `["dist/src", "!dist/src/*-cli.*"]`;
- módulos internos podem existir fisicamente no pacote, mas permanecem bloqueados pelo mapa `exports`.

### Evidências

- **626 testes aprovados**, zero falhas e zero skips, conforme registrado no [README da platform](../../platform/README.md) integrado em `d5761b1`;
- matriz de quatro ambientes: Ubuntu Node 22, Ubuntu Node 24, Windows Node 22 e Windows Node 24;
- CI da branch `codex/reconcilia-beat-plan-v1`: run [43034990448](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43034990448), `headSha: 7d919fc208ac4dfeebe5b0b65a959171e5f093f2`, quatro jobs `completed/success`;
- CI da main: run [43099977731](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43099977731), `headSha: d5761b1f37d1a5b5e55e2f1b7422c969e6194957`, quatro jobs `completed/success`;
- exemplos em **LF**, zero CR e exatamente uma newline final, conferidos nos bytes dos blobs em `d5761b1`, com a regra `examples/beat-plans/*.json text eol=lf` em [`platform/.gitattributes`](../../platform/.gitattributes);
- tarball com 38 entradas, sem CLI, fonte TypeScript, teste, exemplo ou schema: contagem informada no pedido desta atualização e **não reexecutada** aqui; a fronteira de empacotamento observável é a declarada em `files` e exercitada pelo teste de consumo externo em [`platform/tests/composition-validation-api.test.ts`](../../platform/tests/composition-validation-api.test.ts);
- gate da platform: [`.github/workflows/platform-validation.yml`](../../.github/workflows/platform-validation.yml), inalterado por esta fatia.

Os 626 testes pertencem a `7d919fc` e `d5761b1` e não devem ser atribuídos a um commit documental posterior. Nesta atualização os quatro jobs de cada run foram observados como `completed/success` pela API pública do GitHub; os logs por job exigem autenticação e não foram relidos, e nenhum teste foi executado localmente.

### Limites

- BeatPlan **não se combina com OutputPlan**: nenhuma peça do catálogo de saída ou do resolvedor lê um plano de beats;
- BeatPlan **não se integra ao Temporal**: nada em `orchestration/temporal/` foi tocado e não existe import de `@temporalio/*` na `platform`;
- nenhuma renderização, nenhum áudio ou TTS, nenhuma mídia, nenhum fornecedor e nenhum deploy;
- `VisualStyle`, `VisualAnchor`, `AssetManifest`, `AudioPlan` e `RenderPlan` continuam fatias futuras;
- estado técnico não concede autorização editorial, de gravação ou de publicação;
- a integração técnica não autoriza produção, mídia, publicação nem nova fatia de TEMPORAL-02, e não antecipa TEMPORAL-04, que continua reservado.

## Validação consolidada do pipeline criativo

- Status: **integrado tecnicamente na main** pelo merge `c461a3ca11e51ffe7082f7b11661632c0024def0`, a partir da branch técnica `codex/content-pipeline-validation` (commits `3931993`, `3527a19` e `2fa8f04`), por autorização explícita do titular em 12/11/2026.
- Natureza: agregador puro, estático e determinístico que unifica, em uma única execução local, a validação de todo o pipeline criativo: `ProjectManifest` → `Composition` → `OutputPlan` → compatibilidade `Composition × OutputPlan` → `BeatPlan`.
- Escopo: **estritamente local e interno à `platform`**. Não altera o entrypoint público (`composition-validation-api.ts`), não expõe subpaths públicos no `package.json`, não cria Activities ou Workflows no Temporal, e não envolve renderização, mídia, áudio ou deploy.

### Componentes integrados

| Peça | Onde |
| --- | --- |
| Contrato e união discriminada | [`platform/src/content-pipeline-validation-contract.ts`](../../platform/src/content-pipeline-validation-contract.ts) — `ContentPipelineValidationReport`, `ContentPipelineStageResult`, `ContentPipelineIssue` |
| Agregador determinístico | [`platform/src/validate-content-pipeline.ts`](../../platform/src/validate-content-pipeline.ts) — `validateContentPipeline(input)` com DAG de dependências |
| CLI interna | [`platform/src/content-pipeline-validation-cli.ts`](../../platform/src/content-pipeline-validation-cli.ts), script `content:validate-pipeline` |
| Fixtures integradas | [`marca-salao-pipeline-pilot.pipeline.json`](../../platform/examples/pipelines/marca-salao-pipeline-pilot.pipeline.json) e [`marca-salao-social-reel.beat-plan.json`](../../platform/examples/pipelines/marca-salao-social-reel.beat-plan.json) |
| Testes unitários do agregador | [`platform/tests/content-pipeline-validation.test.ts`](../../platform/tests/content-pipeline-validation.test.ts) (10 testes) |
| Testes de processo da CLI | [`platform/tests/content-pipeline-cli-process.test.ts`](../../platform/tests/content-pipeline-cli-process.test.ts) (12 testes) |
| Testes de exemplos e fixtures | [`platform/tests/content-pipeline-examples.test.ts`](../../platform/tests/content-pipeline-examples.test.ts) (2 testes) |
| Testes de build e portabilidade | [`platform/tests/build-portability.test.ts`](../../platform/tests/build-portability.test.ts) e [`platform/tests/beat-plan-validation.test.ts`](../../platform/tests/beat-plan-validation.test.ts) |

### Regras do DAG e agregação

- **Execução condicional (DAG)**:
  - Se `project` for inválido: `project: invalid`; os estágios dependentes (`composition`, `output-plan`, `output-compatibility`, `beat-plan`) ficam `status: "blocked"` com `blockedBy: "project"`.
  - Se `composition` for inválida (com `project` válido): `composition: invalid`; `output-plan` é avaliado de forma independente (depende apenas do projeto); `output-compatibility` e `beat-plan` ficam `blocked` com `blockedBy: "composition"`.
  - Se `output-plan` for inválido: `output-plan: invalid`; `output-compatibility` fica `blocked` com `blockedBy: "output-plan"`; `beat-plan` é executado normalmente (depende apenas de `project` e `composition`).
  - Se `output-compatibility` for inválida: `output-compatibility: invalid`; `beat-plan` é executado normalmente; relatório geral é `valid: false`.
- **Validade global**: `valid: true` se, e somente se, todos os 5 estágios forem `status: "valid"` e `errors.length === 0`.
- **Tratamento de warnings**: avisos legítimos (como ausência de contexto de regra ou cena não referenciada no BeatPlan) são preservados nos estágios e no consolidado, sem invalidação do pipeline e sem rebaixamento para erro.
- **Pureza e determinismo**: função 100% síncrona, estática, sem I/O, sem rede, sem relógio (`Date.now`), sem números pseudoaleatórios, com congelamento profundo (`Object.freeze`) do relatório e ordenação estável de erros e warnings.
- **CLI `content:validate-pipeline`**: consome `--project`, `--composition`, `--output-plan` e `--beat-plan`, com `--json` opcional:
  - `0`: pipeline válido;
  - `1`: pipeline inválido de domínio (relatório estruturado em stdout);
  - `2`: erro de uso, flag inválida, arquivo ausente ou JSON malformado (diagnóstico em stderr, stdout vazio).

### Evidências e CI

- **651 testes na suíte da `platform`** (649 aprovados, 2 skipped de symlinks do Windows, 0 falhas);
- **CI da branch `codex/content-pipeline-validation`**: run [43236412808](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43236412808), quatro jobs da matriz `completed/success`;
- **CI da main pós-merge**: run [43237054530](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43237054530), `headSha: c461a3ca11e51ffe7082f7b11661632c0024def0`, quatro jobs da matriz `completed/success` (Ubuntu e Windows × Node 22 e 24);
- Tarball com 42 entradas, sem CLIs, fontes TypeScript, testes, schemas ou exemplos;
- Exemplo integrado em LF no `.gitattributes` (`platform/examples/pipelines/*.json text eol=lf`).

### Limites

- A validação consolidada **não é utilizada no Temporal**: nenhum Workflow, Activity ou Worker consome o pipeline completo;
- Nenhuma renderização, geração de vídeo, imagem, áudio ou TTS;
- Nenhuma API pública nova ou alteração no entrypoint `composition-validation-api.ts`.

## Segundo consumidor real — Multitrack Hub e casos de pipeline

- Status: **integrado tecnicamente na main** pelo fast-forward `f8ad1ea..36551ded3e34520a4e7da3c07ee413b19020956b` (12/11/2026), a partir da branch técnica `codex/multitrack-pipeline-consumer` (commits `54bfd6f`, `8d1b131`, `36551de` preservados), por autorização explícita do titular em entrega multiprojeto.
- Natureza: prova de que o núcleo da `platform` funciona para **duas marcas independentes** — Marca Salão e Multitrack Hub — sobre o mesmo pipeline `ProjectManifest → Composition → OutputPlan → compatibilidade Composition × OutputPlan → BeatPlan → ContentPipelineValidationReport`, sem nenhuma condicional de marca no núcleo.
- Escopo: **estritamente local e interno à `platform`**. Não altera o entrypoint público (`composition-validation-api.ts` continua exportando apenas `validateComposition`), não expõe subpaths públicos, não cria Activities ou Workflows no Temporal e não envolve renderização, mídia, áudio, publicação ou deploy.

### Componentes integrados

| Peça | Onde |
| --- | --- |
| Contrato de caso | [`content-pipeline-case-contract.ts`](../../platform/src/content-pipeline-case-contract.ts) — `ContentPipelineCaseManifest` (`schemaVersion`, `id`, `project`, `composition`, `outputPlan`, `beatPlan`), validação estrutural pura e códigos estáveis `CASE_*` |
| Resolvedor seguro | [`resolve-content-pipeline-case.ts`](../../platform/src/resolve-content-pipeline-case.ts) — caminhos relativos ao diretório do manifesto, confinamento estrito na raiz declarada inclusive após `realpath` (symlink externo rejeitado), mensagens sem caminho absoluto da máquina |
| Validação de um caso e agregação | [`validate-content-pipeline-case.ts`](../../platform/src/validate-content-pipeline-case.ts) — `validateContentPipelineCase` (estados `valid`/`invalid`/`manifest-invalid`/`unreadable`) e `aggregateContentPipelineCases` (ordem preservada, `CASE_DUPLICATE_ID`, `CASES_EMPTY`) |
| Carga e descoberta | [`content-pipeline-case-loader.ts`](../../platform/src/content-pipeline-case-loader.ts) — varredura determinística de `*.pipeline.json` com symlinks ignorados, leitura via `cli-input.ts` |
| CLI multiprojeto | [`content-pipeline-cases-cli.ts`](../../platform/src/content-pipeline-cases-cli.ts), script `content:validate-cases` — modos `--case [--root]` e `--cases-root`, exit `0` válido / `1` domínio ou manifesto inválido / `2` uso ou ilegível |
| Fixtures da Multitrack Hub | [`multitrack-hub-social.project.json`](../../platform/examples/projects/multitrack-hub-social.project.json), [`multitrack-hub-social-reel.composition.json`](../../platform/examples/compositions/multitrack-hub-social-reel.composition.json) (15 s, 4 cenas), [`multitrack-hub-instagram-reels-video.output-plan.json`](../../platform/examples/output-plans/multitrack-hub-instagram-reels-video.output-plan.json) (gerado pelo stdout do resolvedor), [`multitrack-hub-social-reel.beat-plan.json`](../../platform/examples/pipelines/multitrack-hub-social-reel.beat-plan.json) (4 beats, 15000 ms) e [`multitrack-hub-pipeline-pilot.pipeline.json`](../../platform/examples/pipelines/multitrack-hub-pipeline-pilot.pipeline.json) |
| Testes novos | [`content-pipeline-case.test.ts`](../../platform/tests/content-pipeline-case.test.ts) (unitários), [`content-pipeline-cases-cli-process.test.ts`](../../platform/tests/content-pipeline-cases-cli-process.test.ts) (processo) e [`content-pipeline-multiconsumer-examples.test.ts`](../../platform/tests/content-pipeline-multiconsumer-examples.test.ts) (integração, LF, schemas e fronteira pública) |
| Testes estendidos | [`beat-plan-validation.test.ts`](../../platform/tests/beat-plan-validation.test.ts) — inventário fechado de `src/` com os cinco arquivos novos e varredura de independência de marca agora proibindo também `multitrack` e `multitrackhub.com.br` no núcleo; [`build-portability.test.ts`](../../platform/tests/build-portability.test.ts) — script `content:validate-cases` sobre build silencioso |

### Regras e segurança

- O contrato de caso rejeita caminho absoluto, URL, caractere de controle e referência sensível pela mesma função lexical compartilhada (`relative-path.ts`); o segmento `..` é permitido no contrato porque os manifestos referenciam diretórios irmãos, e o **confinamento** no resolvedor decide: todo documento precisa resolver estritamente dentro da raiz declarada, symlink externo é `CASE_RESOLUTION_ESCAPE`, documento ausente é `CASE_DOCUMENT_MISSING`.
- A agregação multiprojeto preserva a ordem dos casos, rejeita ids duplicados e nunca considera válida uma lista vazia; relatórios individuais entram por inteiro, sem remapeamento.
- As fixtures da Multitrack Hub são **técnicas e fictícias**, coerentes com a identidade documentada da marca (turquesa/preto/branco, multitracks/playbacks/rateios, site oficial `multitrackhub.com.br`); não reutilizam campanha publicada, não copiam ids de integração, tokens, credenciais ou dados pessoais dos arquivos da marca, e não concedem autorização editorial.
- Os fluxos de produção existentes da Multitrack Hub em `marcas/multitrackhub/` (ComfyUI, Postiz) permanecem intactos e identificados como integrações separadas; nada em `marcas/` foi alterado.

### Evidências e CI

- **709 testes na suíte da `platform`** (705 aprovados, 0 falhas, 4 skipped de symlink no Windows local — 2 preexistentes e 2 novos), medidos nesta estação em Node 24.19.0 com build limpo (`npm run clean && npm run typecheck && npm test`); baseline anterior à fatia: 651 testes (649 pass, 2 skipped);
- **Execução dos dois consumidores**: `content:validate-cases --cases-root examples --json` com exit 0; ambos os casos `valid`, 5 estágios completos, zero erros, mesmos códigos de warning (`COMPOSITION_RENDERER_UNDECIDED`, `OUTPUT_PLAN_CONTEXT_NOT_DECLARED`), identificadores de projeto/composição/beat plan distintos e mesmo perfil de saída `instagram-reels-video`; comparação estrutural exercitada pelo teste de integração;
- **CI da branch `codex/multitrack-pipeline-consumer`**: run [43247641430](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43247641430), `headSha: 36551ded3e34520a4e7da3c07ee413b19020956b`, quatro jobs da matriz `completed/success` (Ubuntu e Windows × Node 22 e 24), observados pela API pública do GitHub;
- **CI da main pós-integração**: run [43248224589](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43248224589), mesmo `headSha`, quatro jobs da matriz `completed/success`, observados pela API pública do GitHub; logs por job exigem autenticação e não foram relidos;
- **Empacotamento**: tarball `marcasalao-marketing-platform-0.1.0.tgz` com 50 entradas (42 anteriores + 8 dos quatro módulos novos sem CLI), sem CLIs, fontes TypeScript, testes, exemplos ou schemas; o teste de consumidor externo da suite dedicada continua aprovado;
- Todos os 18 arquivos alterados/adicionados commitados com blobs em **LF puro** (CR=0 conferido por `git show HEAD:<arquivo>`); `git diff --check` limpo; varredura de segredos, caminhos de máquina e ids externos nos arquivos novos: limpa.

### Limites

- Nenhuma mídia, arte final, vídeo, áudio, TTS, publicação, Postiz, campanha real, credencial, rede no código, scraping, fornecedor externo, banco de dados, Temporal, renderização ou deploy;
- Nenhuma API pública nova, subpath público ou regra de negócio específica de marca dentro do núcleo genérico;
- `valid: true` dos casos continua sendo validação estrutural técnica: não comprova existência física de assets, não aprova conteúdo e não autoriza publicação;
- A integração não altera os bloqueios de TEMPORAL-02, não antecipa TEMPORAL-04 e não autoriza combinação de planos no Temporal.

## CreativeExecutionPackage v1 — pacote técnico de execução

- Status: **integrado tecnicamente na main** pelo merge commit `dbf4d31c9f0882827f9fdf9bb79f18f00b3d092d` (12/11/2026, sem squash/rebase/force push), a partir da branch técnica `codex/creative-execution-package-v1` (HEAD `d016218a52acbff33c50542e5f17fadd0a3910f9`, quatro commits preservados: `d43a9ec`, `b5bc7a0`, `df7fe90`, `d016218`), por autorização explícita do titular em entrega de pacote técnico de execução v1.
- Natureza: especificação técnica **imutável e determinística** da execução futura, gerada **somente depois de um `ContentPipelineValidationReport` válido**. Responde "qual é o pacote que um executor futuro deverá consumir?", complementando a validação consolidada ("os documentos são válidos e compatíveis?").
- Escopo: **estritamente interno à `platform`**. Nenhum renderizador, Worker ou adaptador foi implementado; o pacote não executa nada: sem renderização, vídeo, imagem, áudio, FFmpeg, TTS, IA generativa, download de assets, rede, publicação, Postiz, fornecedor, Temporal, Activity, deploy, banco de dados ou fila.

### Componentes integrados

| Peça | Onde |
| --- | --- |
| Contrato v1 e packageId | [`creative-execution-package-contract.ts`](../../platform/src/creative-execution-package-contract.ts) — `CreativeExecutionPackage`, output, timeline, artefatos esperados, source references, códigos de falha e `deriveExecutionPackageId` |
| Espelho draft-07 | [`creative-execution-package.schema.json`](../../platform/schemas/creative-execution-package.schema.json), `additionalProperties: false`, executado por `ajv` nos testes |
| Gerador puro | [`create-creative-execution-package.ts`](../../platform/src/create-creative-execution-package.ts) — `createCreativeExecutionPackage(input, report)`, resultado discriminado, sem revalidação duplicada, sem I/O, sem mutação |
| Validador puro | [`validate-creative-execution-package.ts`](../../platform/src/validate-creative-execution-package.ts) — estrutura, IDs, output, timeline (ordem, `startMs`, `endMs`, contiguidade), duração consolidada, artefatos, unicidade, source, rederivação do packageId |
| Serialização canônica | [`serialize-creative-execution-package.ts`](../../platform/src/serialize-creative-execution-package.ts) — ordem explícita de campos, 2 espaços, LF, uma newline final, UTF-8 sem BOM, round trip estável |
| Aplicação multicase | [`creative-execution-packages.ts`](../../platform/src/creative-execution-packages.ts) — geração por caso e `createCreativeExecutionPackagesFromCases` com falha isolada, ordem estável e agregação pura |
| CLI transacional | [`creative-execution-package-cli.ts`](../../platform/src/creative-execution-package-cli.ts), script `content:build-execution-packages` — manifesto de casos, output-dir confinado, staging + verificação de bytes + backup + rename + reversão |
| Fixtures canônicas | [dois pacotes versionados](../../platform/examples/execution-packages/) (Marca Salão 14000 ms / 3 etapas; Multitrack Hub 15000 ms / 4 etapas), gerados pela própria CLI, regra `examples/execution-packages/*.json text eol=lf` |
| Testes | [`creative-execution-package.test.ts`](../../platform/tests/creative-execution-package.test.ts) (unitários), [`creative-execution-package-serialization.test.ts`](../../platform/tests/creative-execution-package-serialization.test.ts) (serialização/multicase), [`creative-execution-package-cli-process.test.ts`](../../platform/tests/creative-execution-package-cli-process.test.ts) (processo), [`creative-execution-package-e2e.test.ts`](../../platform/tests/creative-execution-package-e2e.test.ts) (ponta a ponta) |
| Barreiras estendidas | inventário fechado de `src/`/`schemas/` e varredura de independência de marca em [`beat-plan-validation.test.ts`](../../platform/tests/beat-plan-validation.test.ts); script novo em [`build-portability.test.ts`](../../platform/tests/build-portability.test.ts); subpath bloqueado no teste de consumidor externo em [`composition-validation-api.test.ts`](../../platform/tests/composition-validation-api.test.ts) |

### Regras principais

- **packageId determinístico**: forma legível `execution-<projectId>-<compositionId>-<outputPlanId>-<beatPlanId>` até 128 caracteres; acima do limite, canonicalização JSON com chaves em ordem fixa + SHA-256 (`node:crypto`, somente no contrato) com prefixo versionado `execution-v1-`. Sem timestamp, sem aleatoriedade, sem caminho, sem dependência da ordem de propriedades original. **É o packageId do pacote, nunca um Workflow ID, e não reutiliza o `contentHash` do Temporal.**
- **Códigos de falha da geração**: `PIPELINE_INVALID`, `PIPELINE_STAGE_BLOCKED`, `REQUIRED_ID_UNAVAILABLE`, `UNSUPPORTED_OUTPUT_CONFIGURATION`, `DURATION_MISMATCH`, `INTERNAL_INVARIANT_FAILED`; nenhum pacote parcial em falha.
- **Output**: somente dados já validados (`profileId`, `mediaKind: video`, geometria, `aspectRatio`, `fps`, `rendererAdapter`, `durationMs`); `plannedContainer` apenas quando o perfil declara; codec, bitrate e fornecedor não existem no contrato.
- **Timeline**: tradução direta dos beats validados, contígua, começando em zero e terminando em `output.durationMs`; textos preservados sem alteração; nenhum asset, prompt ou mídia inferido.
- **Artefatos esperados**: somente lógicos (`primary-output`, `captions`, `narration-script`, `execution-report`), com `id`, `kind`, `required`, `logicalName` sem caminho absoluto e `contentType` lógico; nenhum arquivo físico de mídia criado.
- **CLI**: exit `0` todos gerados · `1` caso(s) inválido(s) · `2` uso/path/manifesto/arquivo/JSON · `3` falha de geração/validação do pacote · `4` falha de escrita/promoção; stdout somente relatório, stderr sanitizado, zero stack trace e zero caminho absoluto; output-dir relativo, confinamento lexical + realpath, symlink externo rejeitado, diretório criado somente após todas as validações; transação preserva a saída anterior (medido por hashes SHA-256 idênticos após falha).

### Evidências e CI

- **755 testes na suíte da `platform`** (750 aprovados, 0 falhas, 5 skipped de symlink no Windows local — 2 preexistentes e 3 novos, todos condicionais ao suporte de symlink do SO), medidos nesta estação em Node 24.19.0; baseline anterior à fatia: 709 testes;
- **Gate em worktree limpa** (`.workspace/worktrees/execution-package-v1-gate`, detach no HEAD da branch): `npm ci --offline` → `clean` → `build` → `typecheck` → testes focados (45 testes, 44 pass, 1 skip de symlink) → suíte completa (755/750/0/5) → `npm pack --dry-run --json` → `git diff --check`, tudo com exit 0; demonstração explícita da CLI multicase e da falha transacional com hashes idênticos;
- **Ressalva de runtime local**: Node 22 não disponível nesta estação; os gates locais rodaram em Node 24.19.0 e o CI nos dois runtimes é o gate definitivo;
- **CI da branch `codex/creative-execution-package-v1`**: run [43266343222](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43266343222), `headSha: d016218a52acbff33c50542e5f17fadd0a3910f9`, quatro jobs `completed/success` (Ubuntu e Windows × Node 22 e 24), observados pela API pública do GitHub;
- **CI da main pós-merge**: run [43267163382](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43267163382), `headSha: dbf4d31c9f0882827f9fdf9bb79f18f00b3d092d`, quatro jobs `completed/success`, observados pela API pública do GitHub; logs TAP por job exigem autenticação e não foram relidos — a contagem de skips dentro dos jobs de CI não foi verificada individualmente;
- **Suíte pós-merge** executada no checkout principal com instalação offline: 755 testes, 750 pass, 0 fail, 5 skips;
- **Empacotamento**: `npm pack --dry-run --json` com 60 entradas (50 anteriores + 10 dos cinco módulos novos sem CLI), sem CLIs, fixtures, schemas, testes ou fontes TypeScript; nenhuma dependência de runtime nova;
- **API pública preservada**: entrypoint continua exportando somente `validateComposition`; subpath `dist/src/creative-execution-package-contract.js` responde `ERR_PACKAGE_PATH_NOT_EXPORTED` no teste de consumidor externo;
- Merge simulado com `git merge-tree --write-tree` antes da integração (sem conflitos); 19 arquivos alterados/adicionados, todos os blobs em LF puro (CR=0); `git diff --check` limpo.

### Limites

- O pacote **não executa renderização** e não constitui job executado; as fixtures não são campanha aprovada nem autorizam publicação;
- nenhum Worker, Activity ou Workflow Temporal consome o pacote; `packageId` não é Workflow ID;
- nenhuma mídia, fornecedor, publicação ou deploy; nenhum dado pessoal, credencial ou id externo privado nas fixtures;
- a integração não altera os bloqueios de TEMPORAL-02, não antecipa TEMPORAL-04 e não aprova o PRD;
- executor local simulado (consumir o pacote e produzir somente relatório de execução, sem renderizar) é a **próxima entrega recomendada**, não autorizada por esta integração.

## Executor local simulado v1

- Status: **integrado tecnicamente na main** pelo merge commit `2824728300f20c89fe02717e29130895996ae85b` (12/11/2026, sem squash/rebase/force push), a partir da branch técnica `codex/simulated-execution-runner-v1` (HEAD `842322ff51f7fadf3d2702770f4bfb6b48800f88`, quatro commits preservados: `87b1a33`, `1e17a71`, `d8cb07f`, `842322f`), por autorização explícita do titular em entrega de executor local simulado v1.
- Natureza: verificação executável da fronteira entre planejamento e execução. Consome o `CreativeExecutionPackage` v1 e produz **somente** plano de execução, eventos determinísticos, relatório final, artefatos lógicos textuais simulados e manifesto de hashes SHA-256. O adaptador `simulation` **não é renderer**; nenhuma mídia, renderização real, fornecedor, rede, publicação ou Temporal.
- Escopo: **estritamente interno à `platform`**. API pública inalterada (`validateComposition` apenas); subpaths do executor simulado respondem `ERR_PACKAGE_PATH_NOT_EXPORTED` (teste de consumidor externo estendido); CLI fora do tarball.

### Componentes integrados

| Peça | Onde |
| --- | --- |
| Contrato do plano e executionId | [`simulated-execution-plan-contract.ts`](../../platform/src/simulated-execution-plan-contract.ts) — `SimulatedExecutionPlan`, quatro operações neutras por beat (`prepare-scene`, `apply-text`, `apply-motion`, `finalize-scene`), `executionId` determinístico |
| Contrato do relatório | [`simulated-execution-report-contract.ts`](../../platform/src/simulated-execution-report-contract.ts) — 5 estados (`pending/running/completed/failed/cancelled`), 8 tipos de evento, códigos de retomada |
| Compilador puro | [`create-simulated-execution-plan.ts`](../../platform/src/create-simulated-execution-plan.ts) — valida o pacote antes de compilar; códigos `PACKAGE_INVALID`, `PACKAGE_VERSION_UNSUPPORTED`, `TIMELINE_INVALID`, `ARTIFACT_REFERENCE_INVALID`, `EXECUTION_ID_INVALID`, `INTERNAL_INVARIANT_FAILED` |
| Validadores e schemas | [`validate-simulated-execution-plan.ts`](../../platform/src/validate-simulated-execution-plan.ts), [`validate-simulated-execution-report.ts`](../../platform/src/validate-simulated-execution-report.ts), [`simulated-execution-plan.schema.json`](../../platform/schemas/simulated-execution-plan.schema.json), [`simulated-execution-report.schema.json`](../../platform/schemas/simulated-execution-report.schema.json) (draft-07, executados por ajv) |
| Runner | [`simulated-execution-runner.ts`](../../platform/src/simulated-execution-runner.ts) — execução sequencial sem sleep/timer/paralelismo/subprocesso; `failAtStepId` e `cancelAfterSequence` como opções explícitas de teste; artefatos textuais derivados somente do plano; retomada com prefixo de steps concluídos e `resumedFromStatus` |
| Serialização canônica | [`serialize-simulated-execution.ts`](../../platform/src/serialize-simulated-execution.ts) — ordem fixa, 2 espaços, LF, uma newline final, UTF-8 sem BOM, round trip estável |
| Writer transacional | [`simulated-execution-writer.ts`](../../platform/src/simulated-execution-writer.ts) — confinamento lexical + realpath (rejeita absoluto, escape, symlink externo, arquivo no lugar de diretório); staging → releitura → hashes → backup → rename → reversão; staging preservado até o diagnóstico |
| Multicase | [`simulated-execution-multicase.ts`](../../platform/src/simulated-execution-multicase.ts) — agregação pura, ordem estável, contagens por estado, diretório por `executionId`, zero regra por marca |
| CLI | [`simulated-execution-cli.ts`](../../platform/src/simulated-execution-cli.ts), script `content:simulate-execution` — `--package` ou `--packages-dir`, `--output-dir`, `--root`, `--fail-step`, `--cancel-after`, `--resume-from`, `--json`; exit 0/1/2/3/4/5 |
| Fixtures canônicas | [marca-salao](../../platform/examples/simulated-executions/marca-salao/) e [multitrackhub](../../platform/examples/simulated-executions/multitrackhub/) (8 arquivos cada: plano, relatório, eventos, hashes e 4 artefatos textuais), produzidas pelo próprio executor, regra `examples/simulated-executions/** text eol=lf` |
| Testes | [`simulated-execution-plan.test.ts`](../../platform/tests/simulated-execution-plan.test.ts), [`simulated-execution-runner.test.ts`](../../platform/tests/simulated-execution-runner.test.ts), [`simulated-execution-cli-process.test.ts`](../../platform/tests/simulated-execution-cli-process.test.ts), [`simulated-execution-e2e.test.ts`](../../platform/tests/simulated-execution-e2e.test.ts); inventário fechado e build-portability estendidos |

### Regras principais

- **executionId determinístico**: `simulation-<packageId>` até 128 caracteres; acima, canonicalização JSON + SHA-256 com prefixo `simulation-v1-`. Sem timestamp, random, caminho, máquina, usuário, PID ou variável de ambiente. Não é Workflow ID.
- **Eventos sem tempo real**: somente `sequence` inteira, `type`, `executionId` e referências opcionais; o tempo lógico vem da timeline do pacote. `cancelled` não é `failed`; `failed` exige `failureCode`; `completed` exige todos os steps.
- **Artefatos somente textuais/JSON**: `primary-output.manifest.json` (com `simulated: true`, descreve mas não cria mídia), `captions.txt`, `narration-script.txt`, `execution-summary.txt`, mais plano/relatório/eventos/hashes. `hashes.json` cobre todos os arquivos gerados exceto ele próprio. Sem data, hostname, usuário ou caminho absoluto.
- **Retomada segura**: somente com mesmos `executionId`/`packageId`, relatório anterior válido, status `failed`/`cancelled`, steps concluídos como prefixo e hashes conferidos; preserva steps/eventos anteriores sem duplicação; rejeita pacote/plano alterado, hash divergente, `completed` ou relatório inválido.
- **Transação**: zero promoção parcial; destino anterior intacto em falha (provado por hashes SHA-256 idênticos após pacote inválido e após falha de promoção).

### Evidências e CI

- **807 testes na suíte da `platform`** (800 aprovados, 0 falhas, 7 skipped de symlink no Windows local — 5 preexistentes e 2 novos, condicionais ao suporte de symlink do SO), medidos nesta estação em Node 24.19.0; baseline anterior à fatia: 755 testes;
- **Gate em worktree limpa** (`.workspace/worktrees/simulated-executor-v1-gate`, detach no HEAD da branch): `npm ci --offline` → `clean` → `build` → `typecheck` → testes focados (51 testes, 49 pass, 2 skips) → suíte completa (807/800/0/7) → `npm pack --dry-run --json` → `git diff --check`, tudo com exit 0;
- **Cenários obrigatórios executados na worktree de gate**: completed exit 0; failed exit 1; cancelled exit 1; resume exit 0 (`resumedFromStatus: failed`, 12 steps); multicase exit 0 (dois diretórios por `executionId`); prova transacional com pacote inválido exit 3 e hashes da saída anterior idênticos;
- **CI da branch `codex/simulated-execution-runner-v1`**: run [43275113976](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43275113976), `headSha: 842322ff51f7fadf3d2702770f4bfb6b48800f88`, quatro jobs `completed/success` (Ubuntu e Windows × Node 22 e 24), observados pela API pública do GitHub;
- **CI da main pós-merge**: run [43275961417](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43275961417), `headSha: 2824728300f20c89fe02717e29130895996ae85b`, quatro jobs `completed/success`, observados pela API pública do GitHub; logs TAP por job exigem autenticação e não foram relidos — a contagem de skips dentro dos jobs de CI não foi verificada individualmente;
- **Suíte pós-merge** no checkout principal: primeira execução teve 1 falha transitória no teste e2e de reexecução multicase (exit 4 de escrita/promoção, compatível com contenção de arquivo do Windows); a reexecução do arquivo e2e deu 6/6 e a suíte completa repetida deu **807/800/0/7**. A ocorrência não foi reproduzida e permanece registrada como transitória, sem correção "por garantia";
- **Empacotamento**: `npm pack --dry-run --json` com 78 entradas (60 anteriores + 18 dos nove módulos novos sem CLI), sem CLIs, fixtures, schemas, testes ou fontes TypeScript; nenhuma dependência de runtime nova;
- Merge simulado com `git merge-tree --write-tree` antes da integração (sem conflitos); 38 arquivos alterados/adicionados, todos os blobs em LF puro (CR=0); `git diff --check` limpo.

### Limites

- O executor **não renderiza** e não produz mídia de nenhum tipo; o adaptador `simulation` é verificação de contrato e não deve ser apresentado como renderer;
- nenhum Worker, Activity ou Workflow Temporal; `executionId` não é Workflow ID; nenhuma fila externa, banco de dados ou deploy;
- as fixtures não constituem job executado real, campanha aprovada ou autorização de publicação;
- a integração não altera os bloqueios de TEMPORAL-02, não antecipa TEMPORAL-04 e não aprova o PRD;
- **próximo passo recomendado, não autorizado por esta integração**: deliberar sobre autorização específica para um primeiro adaptador de renderização local (renderer de prova, sem fornecedor, publicação, serviço externo ou Temporal).

## Adaptador de render local de prova — integrado na main

- Status: **integrado na main** pelo merge commit `5be61b8cb3c1894088aae950a81469633447c45f` (12/11/2026, `--no-ff`, sem squash/rebase/force push), a partir da branch técnica `codex/local-render-adapter-v1` (HEAD `e52c88df927a9dddbac09fb175e2ebe4329becd6`, base `fbaf2b76943771bbc1a45c1768f39edbfcf67008`). Duas autorizações explícitas do titular em 12/11/2026: (1) implementar, testar, documentar e publicar a branch para acompanhar o CI; (2) corrigir promoção/relatório, acrescentar validação com FFmpeg no GitHub Actions e **integrar à main depois dos critérios de aceite cumpridos**. Nada publicado em redes; prova técnica com dados fictícios.
- Natureza: primeiro adaptador de renderização local do projeto, **prova técnica com dados fictícios**. Consome o `CreativeExecutionPackage` v1 versionado e uma associação explícita `beatId → path` de assets locais; produz MP4 H.264/yuv420p **sem nenhuma faixa de áudio**, SRT UTF-8, narração TXT e relatório JSON do render real com IDs, **caminhos relativos finais** dos artefatos promovidos, medições FFprobe e SHA-256/tamanhos calculados pelos bytes de staging. Não é campanha nem produção real da NS-001; nada publicado.
- Fronteira: a validação vive no núcleo puro da platform (`validateLocalRenderInput`, reutilizando `validateCreativeExecutionPackage`); a ponte `tools/render_bridge.mjs` apenas serializa o veredito; **toda execução de FFmpeg/FFprobe fica em `tools/render_local.py`**, fora do núcleo e fora do tarball. API pública inalterada (`validateComposition` apenas); executor `simulation` intacto; nenhuma dependência runtime nova.

### Componentes da branch

| Peça | Onde |
| --- | --- |
| Contrato da associação e recorte | [`local-render-input-contract.ts`](../../platform/src/local-render-input-contract.ts) — uma ligação por beat, eco do `packageId`, extensões aceitas, recorte 9:16@30 com dimensões pares, `none`/`slow-zoom`, entrada `none`/`cut`, saída `cut`/`fade` (fade só no último beat) |
| Validador puro da entrada | [`validate-local-render-input.ts`](../../platform/src/validate-local-render-input.ts) — códigos estáveis `PACKAGE_INVALID`, `ASSOCIATION_INVALID`, `PACKAGE_ID_MISMATCH`, `BEAT_ASSET_MISSING`, `BEAT_ASSET_DUPLICATE`, `UNKNOWN_BEAT_REFERENCE`, `ASSET_PATH_INVALID`, `ASSET_EXTENSION_UNSUPPORTED`, `RENDER_CONFIGURATION_UNSUPPORTED`; caminho apenas léxico, contenção real na camada de ferramentas |
| Ponte Node | [`render_bridge.mjs`](../../tools/render_bridge.mjs) — veredito JSON em stdout; exit 0/2/3 |
| Adaptador/CLI | [`render_local.py`](../../tools/render_local.py) — staging, inspeção prévia dos assets por FFprobe, render com timeout de 300 s, inspeção FFprobe do MP4, SRT/narração derivados do pacote, relatório com hashes, promoção com backup e restauração; exit 0/1/2/3 |
| Assets fictícios | [`make_proof_assets.py`](../../tools/make_proof_assets.py) — PNG determinístico por beat (stdlib), somente em `.workspace/` |
| Associações versionadas | [`marca-salao.assets.json`](../../tools/render/marca-salao.assets.json), [`multitrack-hub.assets.json`](../../tools/render/multitrack-hub.assets.json) |
| Testes | [`local-render-input.test.ts`](../../platform/tests/local-render-input.test.ts) (11 testes da ponte) e [`test_render_local.py`](../../tools/tests/test_render_local.py) (puros, ponte, render real e falhas com preservação por SHA-256); inventário fechado estendido |
| Documentação e manifesto | [`tools/render/README.md`](../../tools/render/README.md), seção nova no [README da platform](../../platform/README.md), [`02-reels-shorts/prova-render-local/manifest.json`](../../02-reels-shorts/prova-render-local/manifest.json) |

### Evidências locais (estação Windows, Node 24.19.0, FFmpeg 9.0.2 portátil)

- **Render real dos dois pacotes versionados**: Marca Salão **14,0 s** e Multitrack Hub **15,0 s**, ambos **1080×1920 a 30 fps**, H.264, yuv420p, **1 stream de vídeo e 0 de áudio** (FFprobe completo em `.workspace/logs/local-render-adapter-v1/ffprobe-*.json`);
- **Quadros de prova** conferidos visualmente: legenda queimada legível na faixa inferior, `slow-zoom` visível entre 4,5 s e 9,5 s, fade final escurecendo em 13,8 s, e legenda correta do segundo consumidor em 10 s (`frame-*.png` no mesmo diretório de logs);
- **SRT e narração** derivados exclusivamente dos textos e tempos do pacote; SRT validado pelo validador do R002 (sequência, timestamps, ordem, duração, UTF-8, LF, newline final única); artefatos textuais byte idênticos entre duas execuções;
- **Preservação da entrega anterior** provada por SHA-256 idêntico de todos os arquivos após: pacote inválido (exit 3), asset ausente (exit 1), asset fora da raiz/traversal (exit 3), asset ilegível (exit 1, inspeção prévia), falha real da ferramenta de vídeo com preset inexistente (exit 1) e falha de promoção simulada no segundo `os.replace` (exit 1, staging preservado);
- **Suíte da platform na worktree**: 818 testes, 811 aprovados, 0 falhas, 7 skipped de symlink no Windows (807 anteriores + 11 da ponte); typecheck e build limpos;
- **Testes Python preexistentes** (`test_build_video`, `test_srt_validate`, `test_r002_pilot`): 21 testes, OK — o piloto R002 e o exportador sem áudio continuam passando;
- **Testes Python do adaptador** (`tools/tests/test_render_local.py`): 22 testes, OK, 191,6 s, exit 0 — inclui renders reais dos dois pacotes, determinismo textual e os seis cenários de falha com preservação por SHA-256 (log `tools-tests-render.tap`);
- **Empacotamento**: `npm pack --dry-run --json` com 82 entradas (78 anteriores + 4 dos dois módulos novos), sem CLIs, sem `dist/tests`, sem schemas/fixtures, sem fontes TypeScript;
- **CI da branch `codex/local-render-adapter-v1`**: run [43300204713](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43300204713), `headSha: a012423a7ebe9e888ec4032e45d33c1acf965d42`, quatro jobs `completed/success` (Ubuntu e Windows × Node 22 e 24), observados pela API pública do GitHub. A matriz executa typecheck e a suíte da platform (818 testes medidos localmente no mesmo HEAD); logs TAP por job exigem autenticação e não foram relidos. **Separação explícita**: os testes Python com FFmpeg/FFprobe (22 do adaptador + 21 preexistentes) rodaram **somente nesta estação** e não fazem parte da matriz de CI; o que o CI observou foi exclusivamente o gate da platform;
- **Ferramenta portátil**: FFmpeg/FFprobe 9.0.2 (build essentials de gyan.dev) em `.workspace/tools/ffmpeg/`, origem e versão registradas em `.workspace/logs/local-render-adapter-v1/ferramenta-ffmpeg.txt`; acrescentada ao PATH apenas do processo;
- **Correções de robustez encontradas pelos testes**: (1) com `-loop 1`, um asset ilegível fazia a ferramenta de vídeo girar sem falhar — o adaptador agora inspeciona cada asset com FFprobe antes do render, **exigindo stream de vídeo decodificável com dimensões** (o exit code do ffprobe sozinho não prova legibilidade: foi medido exit 0 com streams vazios para lixo binário), e impõe timeout de 300 s ao subprocesso, convertido em falha controlada; (2) o teste de asset ilegível passou a usar cópia corrompida por teste, nunca o asset compartilhado, para que uma rodada interrompida não contamine as demais; (3) o zoom central usa `scale` com `eval=frame` + `crop` fixo (válido e medido em segundos), após `zoompan` se mostrar caro (~4–5 min por render) e uma tentativa intermediária de `crop` com `w/h` animado ser inválida; renders completos medidos em 19 s (Marca Salão) e 18 s (Multitrack Hub).

### Rodada 2 — correções de promoção/relatório, CI de render real e integração (12/11/2026)

- **Relatório que comprova a entrega**: caminhos relativos **finais** do MP4/SRT/TXT no JSON; hashes e tamanhos calculados pelos bytes preparados em staging; teste (`test_01b`) abre cada arquivo apontado pelo relatório e confere caminho, tamanho e SHA-256;
- **Staging exclusivo e validado antes de qualquer escrita**: sem `--staging`, pasta única `local-render-staging-*` em `.workspace/tmp/`; com `--staging`, exige pasta nova ou vazia e rejeita sobreposição com a raiz, com os arquivos de entrada e com a pasta de entrega (exit 2, nada escrito); limpeza recursiva restrita à pasta criada pelo próprio render;
- **Promoção exclusiva por destino**: lock `.local-render-promotion.lock` criado com `O_EXCL`; disputa recebe diagnóstico claro (exit 1) e o lock é removido ao final, inclusive em falha; falha de promoção restaura a entrega anterior; **se a restauração falhar, o backup permanece intacto para diagnóstico** (`test_08b`);
- **Timeouts com diagnóstico curto**: ponte Node 60 s, sondagens FFprobe 30 s, coleta de versões 15 s, render 300 s; `build_video.probe_media`/`validate_mp4` ganham timeout opcional sem alterar o comportamento histórico do piloto R002; timeouts e erro de inspeção cobertos por mocks, sem espera real;
- **CI de render real dedicado**: `.github/workflows/local-render-validation.yml` em **Ubuntu e Windows**, com `REQUIRE_RENDER=1` (ferramenta/ponte ausente vira erro, nunca skip); compila a ponte TypeScript, prepara Python e FFmpeg/FFprobe de builds verificáveis (ação oficial `FedericoCarboni/setup-ffmpeg`, builds BtbN), registra versões, roda a suíte Python e a prova dos dois pacotes com fixtures dentro da raiz, e inspeciona os vídeos promovidos com FFprobe; a matriz Node 22/24 da platform permanece em `platform-validation.yml`;
- **Gate em worktree limpa** (`.workspace/worktrees/local-render-adapter-v1-gate`, detach `e52c88d`): `npm ci`/`clean`/`build`/`typecheck` OK; suíte da platform 818/811/0/7; `npm pack --dry-run` 82 entradas sem CLIs/tests/schemas; suíte Python com `REQUIRE_RENDER=1`: 54 testes OK (329,5 s), render real obrigatório sem skips;
- **CI da branch (rodada 2)**: run [43309423710](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43309423710), `headSha: e52c88df927a9dddbac09fb175e2ebe4329becd6`, workflow de render real com jobs `ubuntu-latest` e `windows-latest` `completed/success`. O workflow `platform-validation` não disparou neste push (nenhum arquivo de `platform/` alterado na rodada 2); a árvore de `platform/` é idêntica à de `a012423`, cuja matriz verde está no run [43300204713](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43300204713);
- **CI da main (merge `5be61b8`)**: ambos os workflows `completed/success`, confirmados pela API pública oficial após o reset do limite de taxa: run [43312098951](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43312098951) (`Validar render local de prova`, jobs `ubuntu-latest` e `windows-latest` de render real) e run [43312098544](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43312098544) (`Validar contratos da platform`, quatro jobs Ubuntu/Windows × Node 22/24). Registro completo em `.workspace/logs/local-render-adapter-v1/ci-main-2.txt`;
- **Integração**: merge simulado com `git merge-tree --write-tree` (exit 0, árvore `ae26172`); merge commit `5be61b8cb3c1894088aae950a81469633447c45f` (`--no-ff`, 17 arquivos, +2321/−12); pós-merge no checkout principal: build/typecheck OK, suíte da platform 818/811/0/7 e suíte Python com `REQUIRE_RENDER=1` 54 testes OK (322,1 s); push `fbaf2b7..5be61b8`;
- **Falha comprovada e corrigida dentro da entrega**: a primeira execução da suíte da rodada 2 teve 1 falha em `test_08c` — o helper de comparação de hashes incluía o lock de promoção (arquivo de controle) durante a disputa; os 4 hashes da entrega estavam idênticos; o helper passou a excluir o lock e a suíte reexecutada deu 54/54 OK.

### Limites

- recorte inicial fechado (tabela do README do adaptador); fora dele, diagnóstico estável e nenhum render;
- nenhum áudio, TTS, fornecedor, rede, upload, publicação, Postiz, Temporal, banco ou deploy; nenhuma regra por marca no código;
- os MP4 e demais saídas existem apenas neste computador enquanto permanecerem em `.workspace/`; o manifesto versionado preserva hashes, bytes, medições e comando reproduzível;
- a integração na main foi concluída nesta rodada por autorização explícita do titular; os bloqueios de TEMPORAL-02/04, de produção real, de campanha real, de mídia real, de fornecedores e de publicação permanecem intactos.

## Pipeline local de renderização a partir de casos — integrado na main

- Status: **implementado, testado e integrado**, entregando a CLI unificada `tools/render_pipeline.py` para consumo direto de casos (`*.pipeline.json`).
- Fronteiras e arquitetura:
  - O planejamento e os contratos vivem estritamente na `platform`: a ponte Node (`tools/render_bridge.mjs`) carrega os 4 documentos referenciados pelo caso (`project`, `composition`, `outputPlan`, `beatPlan`), roda a validação consolidada (`validateContentPipelineCase`), gera o `CreativeExecutionPackage` canônico via `createCreativeExecutionPackageFromCase` e `serializeCreativeExecutionPackage`, e verifica o recorte via `checkLocalRenderConfiguration` e `validateLocalRenderInput`;
  - A geração do pacote a partir do caso reproduz exatamente os mesmos bytes canônicos das fixtures versionadas (`6776c0ab...` para Marca Salão e `0c263f0e...` para Multitrack Hub);
  - Todo o I/O de disco e a orquestração transacional ficam em `tools/render_pipeline.py`;
  - O render FFmpeg permanece no adaptador `tools/render_local.py`, gerando vídeo H.264/yuv420p sem faixa de áudio (`-an`, 0 streams de áudio), com legendas visíveis no vídeo, arquivo `.srt` separado com validação de timestamps e formatação estrita (LF, UTF-8), e roteiro de narração em TXT por cena e tempos.
- Duas formas de uso da CLI:
  1. `python tools/render_pipeline.py --case <caso.pipeline.json> --plan-only [--json]`: prévia em milissegundos sem FFmpeg, sem assets e sem criar arquivos, informando `caseId`, `packageId`, `perfil`, `geometria`, `fps`, `duracao`, beats necessários e conformidade com o recorte do adaptador (`supported`, `cabeNoRecorte`, `unsupportedReason`);
  2. `python tools/render_pipeline.py --case <caso.pipeline.json> --assets <associacao.json> --output-dir <destino> [--json]`: execução completa com geração em memória do pacote canônico, validação de assets, render FFmpeg, validação FFprobe, promoção transacional e emissão de manifesto de entrega versionado (`delivery-manifest.json`).
- Garantias transacionais e rastreabilidade:
  - Promoção atômica via staging exclusivo e lock `.local-render-promotion.lock`;
  - Rollback automático restaurando a entrega anterior em caso de falha de promoção;
  - Preservação de backup para diagnóstico caso a própria restauração falhe;
  - Rejeição de colisão de entrega caso a pasta de destino pertença a outro caso (`DeliveryCollisionError`);
  - Reexecução idempotente do mesmo caso atualizando deterministicamente;
  - Limpeza de staging temporário após a promoção;
  - Em `--json`, stdout é estritamente reservado ao JSON de saída e mensagens de progresso/diagnóstico vão para stderr.
- Suíte de testes: `tools/tests/test_render_pipeline.py` cobrindo prévia (--plan-only), ponte Node, renders reais dos dois casos, manifesto com recalculação e conferência de hashes de cada arquivo publicado, reexecução idempotente, colisão de casos, associação incompatível, configuração fora do recorte, asset ausente, falha de promoção, falha de restauração com backup preservado, disputa de lock e sobreposição de staging.
- CI: atualizado em `.github/workflows/local-render-validation.yml` para testar os dois modos (`--plan-only` e render completo com inspeção FFprobe e validação do `delivery-manifest.json`).

## Piloto de composição com títulos editáveis (--text-overlays) — integrado na main

- Status: **implementado, testado e integrado**, entregando o piloto de composição previsto no projeto com suporte a títulos textuais sobrepostos via `--text-overlays <plano.json>`.
- Contrato e validação pura na `platform`:
  - Contrato TypeScript `TextOverlayPlan` em `platform/src/text-overlay-plan-contract.ts` com `schemaVersion: 1`, `caseId` e lista `overlays` vinculando `beatId` a `text`;
  - Validador puro `validateTextOverlayPlan` em `platform/src/validate-text-overlay-plan.ts` que valida a estrutura do plano, verifica integridade do pacote canônico, confere correspondência exata de `caseId`, rejeita `beatId` duplicado ou inexistente na timeline e texto vazio, e resolve os intervalos (`startMs`, `endMs`, `durationMs`) diretamente do `CreativeExecutionPackage`;
  - Serializador canônico determinístico em `platform/src/serialize-text-overlay-plan.ts` (ordenação estável de chaves, 2 espaços, LF puro);
  - Espelho JSON Schema draft-07 em `platform/schemas/text-overlay-plan.schema.json` com `additionalProperties: false`;
  - Suíte de paridade Ajv em `platform/tests/contracts/text-overlay-plan-schema.test.ts` e testes unitários/de conformidade com os dois casos em `platform/tests/text-overlay-plan.test.ts`.
- Integração no pipeline e adaptador de render:
  - `tools/render_bridge.mjs`: suporte à validação do plano e resolução dos intervalos temporais de cada overlay;
  - `tools/render_pipeline.py`: flag `--text-overlays <plano.json>` aceita tanto em `--plan-only` quanto no render completo;
  - Prévia (`--plan-only`): exibe títulos e intervalos resolvidos em milissegundos sem dependência de FFmpeg ou criação de arquivos;
  - Posicionamento superior e renderização: `tools/render_local.py` compila os títulos resolvidos em `.srt` temporário e aplica filtro de legendas superior (`Alignment=6, MarginV=160, Fontsize=42, Bold=1, Outline=2, Shadow=1, PlayResX=1080, PlayResY=1920`) encadeado com a legenda inferior pré-existente. Garante contraste e legibilidade sem interferir na legenda do rodapé nem no roteiro de narração;
  - Áudio e vídeo: conformidade contínua com a política de vídeo mudo (`-an`, zero streams de áudio);
  - Revalidação de colisão sob lock: reconfere se o destino foi ocupado por outro caso durante a disputa de destino vazio antes de promover a entrega;
  - Promoção transacional e manifesto: o plano canônico é promovido como `*-text-overlay-plan.json` e incluído no `delivery-manifest.json` com caminho final, tamanho e hash SHA-256 recalculado na leitura do arquivo promovido.
- Prova de reaproveitamento do visual e estabilidade:
  - Suíte `tools/tests/test_render_pipeline.py` expandida para 25 testes cobrindo a CLI com overlays, prévia formatada/JSON, validação de erros, reexecução, preservação em falha e corrida sob lock;
  - Prova técnica de revisão (`test_12_text_overlay_revision_reuses_visual_and_differs_in_title_region`): render de duas versões sobre o mesmo beat com mídia (`demonstration-body`) alterando apenas o texto do título. Hashes SHA-256 de assets, pacote canônico, legenda SRT e roteiro TXT permanecem estritamente idênticos. Apenas o MP4 e o plano de títulos diferem. Inspeção visual de quadros via FFmpeg por erro absoluto médio (MAE) comprova diferença restrita à região superior durante o beat (MAE ≈ 5.7) e nula antes e após o intervalo (MAE = 0.0), com tolerância à compressão H.264 no restante do quadro;
  - Verificação FFprobe confirmando vídeo 1080×1920@30fps H.264 yuv420p, duração exata e 0 faixas de áudio;
  - CI de render real atualizado em `.github/workflows/local-render-validation.yml` com etapa dedicada à prova do piloto de composição.

## Estilos visuais reutilizáveis (VisualStyle v1) nos títulos editáveis — integrado na main

- Status: **implementado, testado e integrado**, estendendo o piloto de composição com estilos visuais reutilizáveis e desacoplados para os títulos editáveis via `--visual-style <arquivo.json>`.
- Contrato e validação pura na `platform`:
  - Contrato TypeScript `VisualStyle` em `platform/src/visual-style-contract.ts` com `schemaVersion: 1`, `id` (kebab-case) e seção `title` (`textColor`, `outlineColor`, `fontSize: 16..160`, `marginTop: 0..600`, `marginHorizontal: 0..400`);
  - Desacoplado de `caseId`: o mesmo estilo pode ser reutilizado entre diferentes casos e marcas (ex.: Marca Salão e Multitrack Hub);
  - Validador puro `validateVisualStyle` em `platform/src/validate-visual-style.ts` com campos fechados (`additionalProperties: false`), validação de hex (#RRGGBB normalizado para maiúsculas) e limites numéricos inteiros;
  - Serializador canônico determinístico em `platform/src/serialize-visual-style.ts` (ordenação estável de chaves, 2 espaços, LF puro);
  - Espelho JSON Schema draft-07 em `platform/schemas/visual-style.schema.json`;
  - Suíte de paridade Ajv em `platform/tests/contracts/visual-style-schema.test.ts` e testes unitários em `platform/tests/visual-style.test.ts` (309 testes de contratos e 841 unitários aprovados).
- Integração no pipeline e adaptador de render:
  - `tools/render_bridge.mjs`: suporte a `--visual-style`, validação pura e enriquecimento do plano com `visualStyle`, `hasTitles` e `hasTitlesToApply`;
  - `tools/render_local.py`: conversão de cor hexadecimal para ASS (`hex_to_ass_color`), montagem de estilo ASS de títulos customizado (`build_title_style`) traduzindo fontSize, cores, margem superior (`MarginV`) e margens laterais (`MarginL`/`MarginR`);
  - `tools/render_pipeline.py`: opção `--visual-style <arquivo.json>` em `--plan-only` e no render;
  - Correção de casos limítrofes: plano com `overlays: []` é promovido e rastreado no manifesto (`textOverlayPlan`), renderizando sem filtro de título; correção do `caseId` no `tools/render/README.md`;
  - Transacionalidade e rastreabilidade: promoção de `*-visual-style.json` no diretório final e registro no `delivery-manifest.json` com `visualStyleId`, `path`, `bytes` e hash SHA-256 recalculado na leitura direta do arquivo promovido.
- Prova em vídeo e testes:
  - Prova de dois estilos no mesmo caso (`test_16_visual_style_dual_render_reuses_visual_and_differs_in_title_region`): render com estilo ouro vs ciano. Assets, pacote canônico, plano de títulos, SRT e narração permanecem com hashes idênticos. O MP4 e o estilo visual diferem. Comparação de quadros (MAE): 0.0 antes e após o beat, >2.0 na região do título durante o beat, <1.0 na região inferior;
  - Reúso com Multitrack Hub (`test_17_visual_style_shared_with_multitrack_hub`): prova de compartilhamento entre marcas sem dependência de caseId, 1080×1920@30fps, 15.0s, 0 áudio;
  - Plano com `overlays: []` (`test_18_empty_text_overlay_plan_tracked_and_renders_without_title_filter`);
  - Preservação da entrega anterior em caso de estilo inválido (`test_19_invalid_visual_style_preserves_previous_delivery`);
  - Suíte `tools/tests/test_render_pipeline.py` expandida para 31 testes aprovados;
  - CI de render real atualizado em `.github/workflows/local-render-validation.yml`.

## Inventário de mídia de ponta a ponta (AssetManifest v1) — integrado

- Status: **implementado, testado e integrado**, permitindo montar inventários de mídia (`tools/prepare_asset_manifest.py`), verificar integridade e FFprobe uma única vez por arquivo (`--check-assets`) e renderizar a partir de `--asset-manifest <inventario.json>`.
- Contrato e validação pura na `platform`:
  - Contrato TypeScript `AssetManifest` em `platform/src/asset-manifest-contract.ts` com `schemaVersion: 1`, `caseId`, `packageId`, `assets` (`id`, `type: image|video`, `path` relativo à raiz, `bytes`, `sha256` em hex minúsculo, `origin`, `license` declarada ou `pending`) e `bindings` (`beatId`, `assetId`, com reuso de um mesmo asset entre vários beats);
  - Validador puro `validateAssetManifest` em `platform/src/validate-asset-manifest.ts` verificando estrutura fechada, correspondência com `caseId` e `packageId`, IDs únicos em kebab-case, contenção léxica e extensão compatível com `type`, cobertura completa dos beats na ordem da timeline e delegação ao `validateLocalRenderInput`;
  - Serializador canônico determinístico em `platform/src/serialize-asset-manifest.ts` (2 espaços, LF puro);
  - Espelho JSON Schema draft-07 em `platform/schemas/asset-manifest.schema.json`;
  - Suíte de paridade Ajv em `platform/tests/contracts/asset-manifest-schema.test.ts` e testes unitários em `platform/tests/asset-manifest.test.ts`.
- Integração nas ferramentas locais (`tools/`):
  - `tools/prepare_asset_manifest.py`: converte associação existente + `--origin` (+ `--license` opcional, padrão `pending`), deduplica arquivos físicos repetidos, calcula tamanho e SHA-256, valida pela ponte e grava o inventário canônico dentro da raiz sem alterar os arquivos de origem;
  - `tools/render_bridge.mjs`: aceita `--asset-manifest <inventario.json>`, rejeita combinação com `--assets`, valida pelo núcleo puro e devolve os vínculos resolvidos na ordem da timeline;
  - `tools/make_proof_assets.py`: inclui `write_scene_mp4` para geração determinística de clipes MP4 sintéticos sem áudio dentro de `.workspace/`;
  - `tools/render_pipeline.py`:
    - `--plan-only --asset-manifest`: valida referências e exibe vínculos sem ler arquivos de mídia nem exigir FFmpeg;
    - `--check-assets --asset-manifest`: verifica contenção real, tamanho, SHA-256, dimensões pares positivas via FFprobe (uma única vez por arquivo único) e duração compatível para clipes de vídeo (`ASSET_VIDEO_TOO_SHORT`), sem criar diretório de saída;
    - `--asset-manifest` no render: verifica e copia os assets para staging isolado (`verified-assets/`), reconfere bytes/SHA-256 antes do FFmpeg, preserva combinação com `--text-overlays` e `--visual-style`, mantém vídeo sem áudio (`-an`), legenda queimada, `.srt` e narração `.txt` separados, e promove `*-asset-manifest.json` registrado em `delivery-manifest.json` e `*-execution-report.json`.
- Provas e CI:
  - Marca Salão com imagem compartilhada em 2 beats + clipe `.mp4` local combinando `--asset-manifest`, `--text-overlays` e `--visual-style`, e Multitrack Hub com imagem compartilhada + clipe `.mp4`;
  - Cobertura de erro antes do FFmpeg (byte adulterado com `ASSET_HASH_MISMATCH` preservando entrega anterior, asset ausente/corrompido, vídeo curto, referência inválida, rollback em falha de promoção e compatibilidade preservada de `--assets`);
  - Etapa dedicada no CI de render real `.github/workflows/local-render-validation.yml` em Ubuntu e Windows.

## Biblioteca de mídia por trabalho — integrada

- Status: **integrada na main** pelo merge commit `5d9a900` (PR #8, branch técnica `codex/media-library-v1`, HEAD `46f5d93`, commits `270759c`, `c06dff9`, `46f5d93` preservados), a partir do checkpoint `c9601990d4dbb3b291402adb23f17710115b1509`, por autorização explícita do titular em 14/11/2026. CI pós-merge no SHA `5d9a900`: `Validar contratos da platform` run [43619839530](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43619839530) verde nos quatro jobs (Ubuntu/Windows × Node 22/24); `Validar render local de prova` run [43619839527](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43619839527) com a etapa dedicada da biblioteca de mídia em Ubuntu e Windows.
- Natureza: biblioteca local por trabalho conectada ao Planejamento do Studio. Contratos internos `VisualAnchor` v1 e `ImageRequest` v1 na `platform` (puros, espelhos draft-07, paridade Ajv, ponte `--visual-anchor`/`--image-request`); estado, arquivos e chamadas externas na camada `tools/` (`studio_media.py`, `image_adapters.py`). API pública mínima inalterada; `PlanningSuggestion`, `VideoRequest`, `CarouselRequest`, `MotionPlan` e `AssetManifest` v1 preservados.
- Componentes:
  - `platform/src/visual-anchor-contract.ts`, `validate-visual-anchor.ts`, `platform/schemas/visual-anchor.schema.json`;
  - `platform/src/image-request-contract.ts`, `validate-image-request.ts`, `platform/schemas/image-request.schema.json`;
  - `tools/studio_media.py` (biblioteca `media-library.json`, versões imutáveis com SHA-256, âncoras, pedidos/candidatos/tentativas, seleções, concorrência otimista `409`, inicialização legada determinística, miniaturas verificadas);
  - `tools/image_adapters.py` (importação manual offline, simulador determinístico, Google Gemini opcional via `generateContent` com `GEMINI_API_KEY` apenas no ambiente; diagnósticos pt-BR; uma chamada por ação confirmada, sem retry automático);
  - `tools/studio/media.js` + aba **Mídias** e diálogo **Preparar imagem** (botões em cenas/cards do Planejamento), integração com catálogo de mídia e prévia de diferenças existentes;
  - rotas `GET /api/works/media-library`, `POST /api/works/media/{import,register,anchor,request/create,request/update,generate,select}`, `GET /api/image/config`, `GET /library-media`;
  - `tools/ci_media_library_proof.py` e etapa dedicada no CI (Ubuntu/Windows).
- Garantias comprovadas: seleção de mídia separada da aprovação da peça; revisão localizada (troca de imagem de card invalida só o carrossel); mídia compartilhada atualiza todos os vínculos identificando as peças consumidoras; ilustrações geradas distinguíveis de capturas/evidências; materiais simulados marcados na biblioteca e na proveniência; `AssetManifest` do render materializa caminho/origem/licença/hash da versão selecionada; falhas de conteúdo/checksum/cópia preservam versões e vínculos; reinício restaura pedidos, arquivos, referências, seleções e o ZIP válido anterior; isolamento total entre trabalhos/marcas.
- Fronteiras: nenhuma publicação nem agendamento; o fluxo oficial de arte do Marca Salão via ComfyUI08 e seu guard de proveniência permanecem intactos — o adaptador Gemini atende apenas aos candidatos do Studio no escopo autorizado; Google simulado no CI; teste real documentado para ambiente com chave autorizada.
- Detalhe de uso, configuração e novos adaptadores: [README](../../README.md) e [tools/produce/README.md](../../tools/produce/README.md), seção Biblioteca de midia por trabalho.

## Exportação multiformato — integrada

- Status: **integrada na main** pelo merge commit `bff2e46` (PR #9, branch técnica `codex/multi-format-export-v1`, HEAD `6c48f20`, commits `2ee50d8`, `81f40ad`, `6c48f20` preservados), a partir do checkpoint `68b2721cb0d08a28b015b52ec25a56af89708f25`, por autorização explícita do titular em 14/11/2026. CI pós-merge no SHA `bff2e46`: `Validar contratos da platform` run [43631007343](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43631007343) verde nos quatro jobs (Ubuntu/Windows × Node 22/24); `Validar render local de prova` run [43631007337](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43631007337) com a etapa dedicada `Prova da exportacao multiformato` em Ubuntu e Windows.
- Fonte compartilhada: `platform/src/output-profiles/local-export.ts` declara, por módulo (`video`, `carousel`, `motion`), o que o adaptador local renderiza hoje, com motivos estáveis para perfil conhecido sem render local (`GEOMETRY_UNSUPPORTED`, `FPS_UNSUPPORTED`, `MEDIA_KIND_MISMATCH`, `MOTION_VERTICAL_ONLY`). CLI `content:profiles`, API `/api/profiles`, Planejamento, biblioteca e seletores do painel (incluindo o formulário de cadastro de projeto, agora gerado do catálogo) consomem a mesma fonte.
- Vídeo horizontal: `youtube-video-horizontal` 1920×1080@30 H.264, zero faixas de áudio, SRT + narração TXT; enquadramento `scale fit + pad centralizado + setsar=1`; títulos/margens escalam com a geometria preservando os estilos 9:16; legendas proporcionais à altura com encaixe comprovado por medição de quadros. Falha no horizontal isola o perfil e preserva as entregas válidas dos demais.
- Carrossel 4:5: `instagram-feed-image-portrait`/`facebook-feed-image-portrait` 1080×1350; layout, medição de overflow, desenho e manifesto dirigidos pela geometria do perfil; imagens com proporção preservada (pad no tom do layout); overflow indica o card na prévia e bloqueia a exportação preservando o conjunto válido.
- Motion: apenas 9:16 nesta rodada; `MotionPlan` em destino horizontal falha somente naquele perfil (`MOTION_LOCAL_UNSUPPORTED_GEOMETRY`); seletor e nota da aba explicam o recorte.
- Planejamento/Mídias: seletor de formato do carrossel (1:1 vs 4:5 quando ambos na allowlist, `carouselProfileId`); `ImageRequest` com geometria do perfil (16:9/4:5), nota de reenquadramento da mídia atual ao mudar o destino e reuso de versão ou novo candidato; prévia do quadro efetivo offline (canvas) sem FFmpeg.
- Revisão/ZIP: entregas identificadas por modalidade+perfil+versão; texto-only de um canal invalida só aquele canal (`copy_outdated`) preservando hashes dos demais artefatos; ZIP multiformato com caminhos por modalidade/perfil e manifesto conferido contra os bytes.
- Gates da rodada: typecheck + contratos + suíte da platform (Node 22), suíte Python com `REQUIRE_RENDER=1` (inclui `tools/tests/test_multi_format.py`), prova HTTP `tools/ci_multi_format_proof.py` adicionada ao CI em Ubuntu e Windows, aceite no navegador com as duas marcas (registro em `docs/historico/2026-11-14-exportacao-multiformato-aceite.md`).
- Limites: entrega local; fluxo oficial de arte do Marca Salão (ComfyUI08 + guard), aprovação editorial e publicação seguem `AGENTS.md`; API pública mínima da `platform` inalterada; contratos existentes preservados.

## Edição de gravações e cortes por cena — integrada

- Status: **integrada na main** pelo merge commit `74e9b54` (PR #10, branch técnica `codex/recording-cuts-v1`, HEAD `cb4c7e5`, commits `dacb7b9`, `8482a11`, `070ab49`, `cb4c7e5` preservados), a partir do checkpoint `566c05ac890362c030059501ff26a72aa42e7700`, por autorização explícita do titular em 14/11/2026. CI pós-merge no SHA `74e9b54`: `Validar contratos da platform` run [43645663763](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43645663763) verde nos quatro jobs (Ubuntu/Windows × Node 22/24); `Validar render local de prova` run [43645663762](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43645663762) com a etapa dedicada `Prova de edicao de gravacoes e cortes por cena (Studio HTTP)` em Ubuntu e Windows.
- Contrato: `sourceStartMs` opcional por cena de vídeo no `VideoRequest v1` (inteiro não negativo em ms); `durationMs` é a duração da cena e a saída da fonte é derivada (`sourceStartMs + durationMs`); cenas de imagem usam apenas duração; pedidos legados partem de zero; **omitido e zero são equivalentes** na versão efetiva da edição. Schema fechado + corpus Ajv atualizados; validação/compilação puras; `validateComposition` e pedidos antigos inalterados. Associação de assets e `AssetManifest` carregam o corte por beat (rejeitado em asset de imagem, `ASSET_SOURCE_START_INVALID`); vinculos resolvidos expõem `sourceStartMs/sourceEndMs`.
- Prévia: `produce_video.py --plan-only --json` mostra por cena a janela da fonte distinta da posição na montagem, sem FFmpeg/leitura de mídia/gravação; a conferência do arquivo e da duração disponível pertence à inspeção de mídia do pipeline.
- Importação: MP4 H.264 pelo navegador em blocos de até 4 MiB (limite documentado de 256 MiB, área temporária em `.workspace/tmp/studio-video-imports/`), validação FFprobe (tipo, duração, dimensões, bytes, SHA-256, origem, licença), promoção conjunta arquivo + registro ou estado anterior preservado; versões da mídia e fluxo de imagens preservados; `/source-media` com HTTP Range (206) para avançar/voltar no player; servidor em loopback com as validações de escopo/caminho existentes.
- Editor: por cena de vídeo, player mudo da fonte registrada, Marcar entrada/saída, campos de tempo editáveis, Reproduzir trecho, duração disponível + duração da cena + posição na montagem, erro junto da cena quando o trecho ultrapassa a fonte ou após troca de mídia; duplicar cena reaproveita a fonte; reordenar preserva a janela e recalcula a posição; salvar/recarregar/reiniciar recupera as escolhas; prévia e exportação consomem a edição exibida.
- Render: intervalos por `beatId` via `AssetManifest` (versão + integridade conferidas; fonte inspecionada e copiada para staging uma vez por render, intervalo próprio por uso); fim solicitado comparado com a duração da faixa de vídeo (stream prioritário sobre contêiner; fim exato aceito, tolerância de 1 ms; duração indisponível → `ASSET_DURATION_INVALID`); além do arquivo → `SOURCE_CUT_OUT_OF_RANGE` com cena, intervalo e duração disponível; seek preciso entre keyframes (`-ss` de entrada + `setpts=PTS-STARTPTS`), arredondamento documentado (ms → s com 3 decimais, grade de 30 fps, `-t` final); título/legenda/Motion nos tempos da montagem; enquadramentos 9:16 e 16:9 existentes; Motion segue restrito ao vertical; `sourceCuts` (trecho, identidade e hash da fonte) no manifesto e relatório; staging/locks/promoção transacional preservam a última entrega válida em falha.
- Revisão/ZIP: versão efetiva calculada do pedido + cortes + mídia recebida pelo job; mudança de início marca `draft_outdated` os vídeos e Motion que usam a edição anterior (carrossel independente continua válido); reexportação de um perfil promove só aquele destino — com duração/textos idênticos o quadro e o hash do MP4 mudam e fonte/SRT/TXT permanecem iguais (comprovado, incluindo os arquivos do perfil fora da reexportação); ZIP registra `sourceCuts` por peça e confere hashes contra os bytes empacotados.
- Gates da rodada: typecheck + contratos 324/324 + suíte da platform 985/985 (Node 22), suíte Python 225/225 com `REQUIRE_RENDER=1` (inclui `tools/tests/test_recording_cuts.py`), prova HTTP `tools/ci_recording_cuts_proof.py` adicionada ao CI em Ubuntu e Windows, aceite no Chromium real (registro em `docs/historico/2026-11-14-edicao-gravacoes-cortes-aceite.md`): fonte fictícia de 12 s com trechos A/B/C e GOP de 3 s, cortes 4,2→6,6 s / 8,3→10,0 s / 4,2→5,7 s + cartela, quadros verificados por cor do trecho nas duas geometrias (detecta início no instante 0 ou keyframe errado), Reels 1080×1920 + YouTube 1920×1080 h264 30/1 7,6 s 0 áudio, ZIP 231268 bytes sha `6bebfdb6…`.
- Limites: entrega local com dados fictícios; "Reproduzir trecho" pausa com granularidade do `timeupdate` (~0,25 s) enquanto o corte exportado é exato; importação de vídeo aceita apenas MP4 H.264; Motion permanece 9:16; fluxo oficial de arte do Marca Salão (ComfyUI08 + guard), aprovação editorial e publicação seguem `AGENTS.md`; API pública mínima da `platform` inalterada.

## Enquadramento por cena/destino e prévia da montagem

- Status: implementado, validado localmente e integrado na `main` via PR #11 (merge `cfb0e62ec15ad7609f32108e2e458da6bb2a3e46`, sobre `7036d64444dd23e0f2a54567125c8918a95b5e15`), com CI pós-merge verde nos runs `43671676275` (`Validar contratos da platform`) e `43671676254` (`Validar render local de prova`).
- Contrato e compilação: `framingByProfile` opcional por cena em `VideoRequest v1` (chaves de perfis `video` do catálogo; `centerX`/`centerY` em `[0, 1]`, `zoomPercent` inteiro `[100, 300]`), schema draft-07 + corpus Ajv atualizados, `validateComposition` e pedidos antigos preservados, restauração ao recolocar um perfil removido, e intenção exibida em `tools/produce_video.py --plan-only --json` junto dos tempos de fonte e montagem sem FFmpeg nem leitura de mídia.
- Adaptador e render: `tools/render_local.py` (`resolve_scene_framing`) resolve recorte em pixels pares sobre metadados verificados e rejeita rotação `!= 0` ou SAR não quadrado no modo **Preencher** (`FRAMING_MEDIA_METADATA_UNSUPPORTED`), permitindo fallback para **Ajustar**. Recorte aplicado antes de `slow-zoom`, contorno Motion `9:16`, títulos e legendas; `render_assembly_preview` renderiza a prévia em resolução menor par usando o mesmo grafo de composição e zero faixas de áudio.
- Video Studio: seletor de destino (`#v-active-profile`), faixa navegável `#v-assembly-timeline` com salto do player `#v-preview-player`, quadros fonte/destino com arraste/teclado/desfazer e prévia do quadro da gravação em `sourceStartMs`, diagnóstico `/api/video/frame-info`, **Gerar prévia da montagem** (`/api/video/preview-render`, `/api/video/preview-status`), busca via HTTP Range `206`, identificação de versão anterior em edição concorrente/posterior e cache limitado a `<= 4` MP4s por trabalho sob `<RAIZ>/.workspace/studio/works/<id>/previews/` fora de revisão e ZIP.
- Revisão, reexportação e ZIP: versão efetiva por perfil (`ausente ≡ Ajustar`); alterar só o enquadramento do Reels invalida `video:instagram-reels-video` e `motion:instagram-reels-video` (`draft_outdated`), mantendo YouTube horizontal e carrossel aprovados; reexportar apenas o Reels altera seu MP4 e preserva os hashes de fonte, SRT, TXT e YouTube; falha controlada preserva a entrega anterior; ZIP registra `sourceCuts` e `framings` com hashes conferidos nos bytes finais.
- Evidências locais registradas (`docs/historico/2026-11-14-enquadramento-previa-montagem-aceite.md`): platform `994/994` (build, typecheck, contratos `324/324`), Python `229/229` com `REQUIRE_RENDER=1` (`test_scene_framing_preview.py` 4/4), prova HTTP `tools/ci_scene_framing_preview_proof.py` (Reels `1080x1920@30` e YouTube `1920x1080@30`, `0` áudio, prévia/MP4 validados por pixels e detector de perfil errado), e aceite real em Chromium via CDP (arraste, teclado, reload, seek `2.2s`, reexportação isolada e download do ZIP `657104` bytes).
- Limites: entrega local com dados fictícios, zero áudio nos MP4s, Motion restrito ao `9:16`, recusa de `Preencher` para mídia rotacionada/SAR não quadrado, player em revisão do cartão `1920×1080` gera rolagem horizontal visual sem impedir aprovação/ZIP; aprovação editorial e publicação continuam pelo fluxo vigente (`AGENTS.md`).

## Modelos reutilizáveis e variações em série — implementada em `codex/studio-work-templates-v1`

- Status: **integrada na main** pelo merge commit `3f4600b186465356d7b1699080a9e22b3fe5f028` (PR #13, branch técnica `codex/studio-work-templates-v1`, commits `5cf3c20`, `c0b87fa`, `043c58d` preservados), sobre `801025aceeb444dadb75c688f4a4498f2af3019a`; CI do PR verde em Ubuntu/Windows (run `43718452517`) e CI pós-merge run `43721903973`. Registro detalhado em [2026-11-15-modelos-variacoes-aceite.md](../historico/2026-11-15-modelos-variacoes-aceite.md).
- Fila (`tools/studio_queue.py`): snapshot `schemaVersion: 2` congela o SHA-256 dos bytes do `ProjectManifest` além de pedido/cortes/enquadramento/Motion/mídias; a tentativa isola os insumos verificados no staging (`frozen/project.json`, `frozen/media/`), reconfere cada hash e aponta o pedido para as cópias isoladas — mudança na origem entre a conferência inicial e o render usa os bytes originais isolados ou falha antes de promover (`MEDIA_DIVERGENCE`/`PROJECT_DIVERGENCE`, `canUseCurrent: true`). Itens pendentes legados (snapshot v1) falham com `SNAPSHOT_LEGACY` e exigem enfileirar a versão atual; a Revisão mantém a entrega vinculada à versão enfileirada quando apenas o rascunho muda (`draft_outdated`).
- Modelos (`tools/studio_templates.py`): armazenamento local em `.workspace/studio/templates/<id>/` com revisões imutáveis (`revisions/rev-N/`) e mídias copiadas/conferidas por SHA-256, deduplicadas por hash entre modalidades; captura da versão salva de vídeo/carrossel/Motion (cortes, `framingByProfile`, destinos, estilos, efeitos) + ficha editorial e textos como campos editáveis + origem/licença das mídias; detecção de edição concorrente (`TEMPLATE_CAPTURE_CONFLICT`); restrição ao projeto de origem na V1 (`TEMPLATE_PROJECT_MISMATCH`); revalidação de catálogo/allowlist/capacidade local na criação (`PROFILE_NEEDS_ADJUSTMENT`).
- Duplicação e variações: mesmo serviço transacional de instanciação (staging + conferência de todos os arquivos + promoção do diretório como unidade); IDs próprios (`<id>-video`, `<id>-carrossel`, `<id>-estilo`), `requestId` do Motion ajustado, caminhos de mídia reescritos, referências internas cena/card/material preservadas, ficha própria, revisão em aberto, entregas vazias e estado de fila próprio; colisão de ID (`WORK_ID_COLLISION`), mídia ausente/divergente preservam o original e os demais trabalhos. Plano por linha sem criar arquivos; confirmação idempotente por `idempotencyKey` com retomada de linhas falhas e recusa de reuso da chave com linhas diferentes (`CREATION_KEY_REUSE`).
- Interface e fila: **Salvar como modelo**, **Duplicar como rascunho** por trabalho e **Criar a partir de modelo** (revisão + linhas com nome/título/gancho/CTA, campos em branco herdam da revisão, resumo das mudanças antes da confirmação) em **Trabalhos & Projetos**; lista de variações com **Abrir trabalho** e **Enviar para a Fila de Produção** reutilizando planejamento/confirmação da fila existentes; criação em branco, demonstração guiada e exportação avulsa preservadas; exportação segue sem faixa de áudio, com SRT e narração TXT.
- Provas: `tools/tests/test_studio_templates.py` (6 testes), `tools/tests/test_queue_process_restart.py` (2 testes de processo: encerra/reinicia Studio real com itens em andamento e pendentes; retomada, proteção contra promoção atrasada e reconciliação por `attemptId` com versão única na Revisão), `tools/ci_studio_templates_proof.py` (prova HTTP integrada ao workflow de render local em Ubuntu/Windows).
- Limites: modelos restritos ao projeto de origem na V1; novos trabalhos são rascunhos locais; aprovação editorial, produção de campanhas reais e publicação seguem autorizações próprias; regras de proveniência e arte do Marca Salão (ComfyUI08 + guard) inalteradas; API pública `validateComposition` inalterada (nenhuma mudança em `platform/` nesta rodada).

## Conexões de texto e imagem — implementada em `codex/studio-connections-v1`

- Status: **integrada na main** pelo merge commit `9c90f67` (PR #14, branch técnica `codex/studio-connections-v1`, commits `9534af8`, `0239fcd`, `a00d6c9`, `6a1aaf1`, `4cb8a77` preservados), sobre `0f77c49a497206160689143bf8a6ec3e8221df83`; CI do PR verde em Ubuntu/Windows (run `43742679544`) e CI pós-merge run `43746174533` verde nos dois sistemas. Registro em [2026-11-15-conexoes-texto-imagem-aceite.md](../historico/2026-11-15-conexoes-texto-imagem-aceite.md).
- Aba **Conexões** com cadastro (ID estável, nome, provedor, capacidades, modelo/endpoint), seleção de conexão+modelo por projeto para texto e imagem, **Testar** como diagnóstico (models local / metadados Gemini), troca de chave mantendo ID e seleções, e histórico de chamadas com uso/custo/cota/saldo apenas quando o fornecedor informa.
- Credenciais resolvidas no backend no momento da chamada: cofre Windows (CredWriteW/CredReadW/CredDeleteW), backend simulado nos testes (`STUDIO_CREDENTIAL_BACKEND=simulated`) ou variável de ambiente; conexão sem chave para servidor local aberto. Metadados/seleções/histórico em `.workspace/studio/connections.json` (versionado, atômico, sem segredos); `ProjectManifest` inalterado; respostas/logs/fila/modelos/ZIPs só com referências.
- Legado preservado sem migração: projetos sem seleção usam `STUDIO_LLM_*`/`llm-config.json` (texto) e `GEMINI_API_KEY`/`STUDIO_GEMINI_*` (imagem); `save_llm_config` nunca grava chave. Falhas de geração identificam a conexão selecionada e a ação necessária.
- Integração: Planejamento e Biblioteca de Mídia usam a mesma seleção (conexão prevalece sobre o painel); overviews expõem a seleção sem segredo; `TextModelAdapter` com Bearer opcional e `usage`; `GeminiImageAdapter` com config injetada e `usageMetadata`.
- Provas: `tools/tests/test_studio_connections.py` 7/7 (cofre/servidores simulados), `tools/ci_studio_connections_proof.py` (etapa nova no workflow de render local), aceite em Chromium real com dois projetos, três tipos de credencial, troca+reinício e varredura de segredos. Platform 994/994 + contratos 324/324 (sem mudanças no núcleo).
- Limites: apenas texto local e imagem Gemini nesta versão; geração de vídeo, entrada MCP e pesquisa de referências ficam para rodadas próprias; aprovação editorial e publicação seguem o fluxo vigente.

## Clipes por API (texto para vídeo) — implementada em `codex/studio-video-api-v1`

- Status: **integrada na main** pelo merge commit `17179665b55496b3d4531d855c876c2951441f7f` (PR #15, branch técnica `codex/studio-video-api-v1`, commits `c45e502`, `019f68c`, `a69a0a0`, `4d8e8f8`, `bf2ed3f` preservados), sobre `3f33ea7ab64e94b8c2d1220a07debafec213bd44`; CI do PR verde em Ubuntu/Windows (runs `43767371717` e `43767403098`) e CI pós-merge run `43770466169`. Reforço da prova de aceite (geometria real 720×1280/4 s com áudio no insumo, FFprobe na Biblioteca antes de recorte/montagem, tolerância de 1 quadro pelo FPS da fixture, medidas observadas do insumo) integrado pelo merge `1316154969349e14346fed2d49da2e5b107187ef` (PR #16, branch `codex/studio-video-proof-geometry-v1`, commits `a1a5532`, `2b40972`, `2adeb76`; CI runs `43777315270`, `43777309672` e pós-merge `43780533387` verdes), com diff restrito à prova e ao aceite. Registro em [2026-11-15-clipes-api-aceite.md](../historico/2026-11-15-clipes-api-aceite.md).
- Primeiro fluxo de texto para vídeo do Studio: Google Gemini Omni Flash (`gemini-omni-1.2-flash`) pela Interactions API oficial (`POST /v1beta/interactions`; vídeo em `steps[].model_output.content[]`, inline ou `delivery:"uri"` com polling de arquivo até `ACTIVE`). Veo 3.1 Preview encerrado pelo Google em 22/10/2026; `background=true` não é documentado para o Omni Flash e não é usado — a execução em segundo plano é do Studio, com retomada por `GET /v1beta/interactions/{id}` quando há ID remoto confirmado.
- Módulo `tools/studio_video_api.py`: pedido com ID local antes da chamada; confirmação explícita com conexão/modelo/texto/parâmetros (duração 3–15 s, proporção 16:9/9:16, resolução 360p–4k) e avisos de retenção (`store=true`: 55 dias pago / 1 dia gratuito) e cobrança; estados `awaiting/processing/ready/imported/failed/uncertain` em `video-requests.json` por trabalho; dedup de clique/recarregamento; reenvio apenas explícito; incerteza preserva evidência; reinício retoma consulta possível e marca `INTERRUPTED` sem ID remoto.
- Conexões: capacidade `video` no `google-gemini` (mesma conexão para imagem e vídeo, modelo por capacidade, padrão Omni Flash); `Testar` segue diagnóstico de metadados e reporta o modelo de vídeo listado; histórico com uso/custo só quando o fornecedor informa. Importação na Biblioteca reutiliza `studio_media.py` (FFprobe, MP4 H.264, promoção conjunta, versões imutáveis) com exportação silenciosa (`-an`, 0 faixas verificadas), proveniência completa e idempotência por pedido; clipe selecionável na cena e saída pela Fila de Produção sem áudio + SRT + TXT.
- Provas: `tools/tests/test_studio_video_api.py` 8/8 (fornecedor/cofre simulados, fixture MP4 com áudio), `tools/ci_studio_video_api_proof.py` (etapa nova no workflow de render local, porta 8808) com fila concluída e entrega final sem áudio, aceite em Chromium real (5 capturas), Conexões 7/7, platform typecheck + contratos 324/324 e suíte Python completa `REQUIRE_RENDER=1` **258/258 OK, 0 skips** (3ª execução; transientes Windows das corridas 1–2 revalidados isolados, com retry do índice atômico em `produce_video` no commit `4d8e8f8`).
- Limites: V1 apenas texto para vídeo com Omni Flash, um clipe por pedido; sem edição/extensão conversacional, imagens de referência ou outros provedores; entrada MCP e pesquisa de referências em rodadas próprias; teste com conta real é validação operacional posterior; aprovação editorial e publicação seguem o fluxo vigente; API pública da platform inalterada.

## Entrada local por agentes (MCP) no Planejamento — integrada na `main` em 16/11/2026 (PR #17)

- Status: **integrada na `main`** pelo merge `4976c2365900237c12ba013cb0ccb93eac4aeb95` (PR #17 fechada como integrada); CI da `main` verde em Ubuntu + Windows (run `43906457080`, 31 passos, incluindo a prova MCP). Aceite em **Codex CLI oficial 0.169.0** com a proposta `sug-b5a65d9a90` (PR) e `sug-4205f0002f` (merge de teste). Registro em [2026-11-15-entrada-mcp-planejamento-aceite.md](../historico/2026-11-15-entrada-mcp-planejamento-aceite.md).
- Servidor MCP stdio `tools/studio_mcp_server.py` (stdlib, sem SDK): ferramentas `consultar_planejamento` (briefing, perfis, `contextFingerprint`, instruções `creative` via `build_stage_prompt`) e `enviar_proposta` (importador validado, devolve `suggestionId`/diferenças/avisos). Conversa por HTTP de loopback com o Studio já em execução (porta configurável), preservando Host/Origin; stdout só MCP, diagnósticos no stderr; respostas sem conexões/chaves/caminhos.
- Correção de causa em `studio_planning.validate_and_stage_suggestion`: reconferência do `contextFingerprint` **sob o lock** antes de gravar (fecha a janela validação→registro); conflito preserva estado; dois envios válidos concorrentes geram dois registros.
- A interface MCP termina no registro; incorporar/aplicar seguem ações do operador no Planejamento (histórico → Visualizar / Incorporar → Aplicar). **Nenhuma mudança de UI** foi necessária.
- Provas: regressão MCP 16/16; prova de uso `tools/ci_studio_mcp_proof.py --port 8810` exit 0 (2 clientes, 2 propostas, rejeições, concorrência, 0 vazamentos, editores só mudam após aplicar); Chromium real (4 capturas, histórico com dois IDs após recarregar + incorporação). Aceite em **Codex CLI oficial 0.169.0** (login ChatGPT, `gpt-6.1-sol`, `--ignore-user-config --approve-for-me`): ferramentas descobertas, `consultar_planejamento` e `enviar_proposta` executadas, proposta `creative` persistida (`sug-b5a65d9a90` na PR; `sug-4205f0002f` no merge de teste) com rascunhos preservados e `lastApplied = null`. Configuração por projeto documentada no README do Studio.
- Limites: só consulta + registro de propostas `creative`; sem geração de mídia, pesquisa de referências ou publicação; API pública da platform inalterada.

## TEMPORAL-01

- Status: **integrado e aprovado**.
- Pacote: `orchestration/temporal/`.
- Planejamento: `docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md`.
- Commit final da integração: `07e38f47df50fd6d8b264bc999fe4082be4b2bb6`, que fecha a sequência de delimitação documental, piloto, correções do gate e ressalvas testadas. A última linha desse histórico é a correção final de whitespace.
- Runtime: Node 22 (faixa `>=22 <25`), medido em Node 22.23.2 com npm 10.9.8.
- SDK: Temporal TypeScript 1.25.0, dependências exatas e isoladas do núcleo.
- Workflow: `contentPilotWorkflow`, com `workflowId` derivado como `temporal-pilot-<requestId>`.
- Activities: `validatePilotRequest`, `preparePilotExecution`, `finalizePilotExecution`.
- Task Queue: `marketing-temporal-pilot-v1`.
- Namespace local: `default`.
- Testes: **120** — 104 sem servidor e 16 na camada de Workflow, zero falhas e zero testes ignorados.
- CI: Ubuntu e Windows, Node 22, `fail-fast: false`, `permissions: contents: read`, teto de 15 minutos, disparado por paths do próprio pacote.
- Run final: [42494941537](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42494941537), no push desse commit para a main.
- Status do CI: **success** nos dois runners, cada um com `# tests 120 / # pass 120 / # fail 0 / # skipped 0` no log.
- Replay: validado com `Worker.runReplayHistory` sobre a história produzida na execução do teste.
- Colisão de Workflow ID: validada na suíte de integração, contra execução em andamento e contra execução já concluída, por `WorkflowIdReusePolicy.REJECT_DUPLICATE` e `WorkflowIdConflictPolicy.FAIL`, com código de falha próprio.
- Retries: limitados a três tentativas (`maximumAttempts: 3`), intervalo inicial de 1 s, coeficiente 2 e teto de 5 s.
- Timeouts: `startToCloseTimeout` de cinco segundos.
- Dependências: isoladas do núcleo — `platform/` mantém `dependencies` vazio e a busca por `@temporalio`, `Temporal`, `Workflow`, `Activity` ou `Task Queue` em `platform/src` e `platform/schemas` não retorna nada.
- Platform: intacta neste trabalho.
- Mídia: nenhuma gerada.
- Produção: nenhuma; o piloto aceita apenas localhost.
- Deploy: nenhum.

A correção final de whitespace removeu uma linha em branco excedente no fim de `orchestration/temporal/tests/client/pilot-start.test.ts`: um arquivo alterado, zero inserções funcionais e `git diff --check` limpo antes e depois do commit.

## Limitações de TEMPORAL-01

1. `TestWorkflowEnvironment.createTimeSkipping()` usa o Test Server de pular-tempo, documentado pelo próprio SDK como menos fiel ao servidor completo. A fidelidade completa fica em `pilot:local` sobre `createLocal()`.
2. O replay cobre a história produzida nesta implementação, não histórias de versões futuras do Workflow.
3. As Activities são puras por contrato e não exercitam efeito real de negócio; a idempotência é estrutural, não uma promessa de execução.
4. Shutdown controlado pelo `finally` foi comprovado: `pilot:local` e a suíte de integração derrubam worker e ambiente no próprio fluxo.
5. Importar os pontos de entrada não deixa handles ativos — os testes de processo veem o processo filho terminar sozinho.
6. **Não resolvido:** shutdown por `SIGINT` ou `Ctrl+C` de um Worker autônomo (`npm run pilot:worker`) no Windows não foi comprovado. Nenhuma tentativa nova foi feita e nenhum contorno específico para o Windows foi criado; esta limitação não deve ser marcada como resolvida.
7. O CI não depende de sinal manual: cada processo fecha pelo próprio controle, sem segredo, sem serviço persistente e sem artefato.

## Gate Elephant–Goldfish

- Gate **executado** fora do pacote do piloto, entre TEMPORAL-01 e TEMPORAL-02.
- Revisão independente concluída, com leitura adversarial (Elephant) e leitura de simplicidade e removibilidade (Goldfish).
- Contradições documentais corrigidas nas fontes do pacote antes da integração.
- Fonte única dos códigos não retryable: `NON_RETRYABLE_PILOT_CODES` em `orchestration/temporal/src/pilot-core/failures.ts`, consumida tanto pela classificação do resultado quanto pela `nonRetryableErrorTypes` da Retry Policy, com teste que impede redeclaração literal em qualquer um dos dois lados.
- Teste de colisão de `workflowId` incluído na suíte de integração.
- `pilotStartOptions` testado diretamente no cliente: chaves declaradas, determinismo sem relógio nem aleatoriedade, ausência de namespace e código próprio da colisão.
- CI específico do pacote criado e observado verde em Ubuntu e Windows.
- Nenhuma ressalva obrigatória restante.
- TEMPORAL-01 classificado como **aprovado**.

O §15 do planejamento do TEMPORAL-01 preserva a redação histórica "Não é implementada aqui e não tem aprovação simulada": ela descreve o recorte daquele commit e a proibição de simular aprovação, não uma pendência atual. O gate Elephant–Goldfish foi executado depois, entre TEMPORAL-01 e TEMPORAL-02, e o estado posterior correto está neste contexto, na seção Gate Elephant–Goldfish acima, com as ressalvas fechadas nos commits integrados. O documento de planejamento permanece como registro histórico e não foi alterado por esta correção.

## TEMPORAL-02-01

- Status: integrado e aprovado tecnicamente;
- commit técnico: `f202377fac721aff1d4143a2598f76c03062f0ac`;
- escopo: fronteira pública mínima da `platform`;
- pacote: `marcasalao-marketing-platform`;
- versão: `0.1.0`;
- entrypoint: `composition-validation-api` ([`platform/src/composition-validation-api.ts`](../../platform/src/composition-validation-api.ts));
- export runtime: `validateComposition`;
- tipos públicos: `Composition`, `ProjectManifest`, `CompositionValidationReport`;
- ordem: `validateComposition(composition, project)`;
- declarações TypeScript: habilitadas (`declaration: true` em [`platform/tsconfig.json`](../../platform/tsconfig.json));
- consumo externo: validado por tarball temporário (`npm pack` e consumidor externo isolado em [`platform/tests/composition-validation-api.test.ts`](../../platform/tests/composition-validation-api.test.ts));
- subpaths internos: bloqueados pelo mapa `exports` (somente `"."` exposto; subpaths lançam `ERR_PACKAGE_PATH_NOT_EXPORTED`);
- dependências de runtime: zero;
- testes: 315 aprovados, zero falhas, zero ignorados;
- CI: Ubuntu e Windows, Node 22 e 24;
- run da main: [42738388930](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42738388930);
- platform: sem dependência Temporal;
- Activity: não iniciada;
- Workflow: não iniciado;
- deploy: nenhum.

A remoção da linha em branco excedente no EOF de [`platform/tests/composition-validation-api.test.ts`](../../platform/tests/composition-validation-api.test.ts) foi realizada posteriormente apenas como higiene (remoção de um byte de newline extra no fim do arquivo), sem alteração funcional.

## TEMPORAL-02-02

- Status: integrado e aprovado tecnicamente;
- commit técnico: `29b40783320360350e59a13e39f49a60d2308507`;
- escopo: contrato de entrada versionado e preflight local do cliente antes do `start`;
- contrato: `CompositionValidationWorkflowInput`;
- schemaVersion: `1`;
- campos: `schemaVersion`, `requestId`, `project`, `composition`;
- requestId: entre 1 e 64 caracteres, padrão `^[a-z0-9][a-z0-9._-]{0,63}$`;
- envelope: fechado, com exatamente quatro chaves;
- resultado: união discriminada por `ok`;
- módulos adicionados em [`orchestration/temporal/src/composition-validation/`](../../orchestration/temporal/src/composition-validation/):
  - [`composition-validation-failures.ts`](../../orchestration/temporal/src/composition-validation/composition-validation-failures.ts): fonte única e imutável dos três códigos de rejeição de preflight (Via A): `TEMPORAL_COMPOSITION_INPUT_INVALID`, `TEMPORAL_COMPOSITION_INPUT_TOO_LARGE` e `TEMPORAL_COMPOSITION_SENSITIVE_INPUT`;
  - [`composition-validation-input.ts`](../../orchestration/temporal/src/composition-validation/composition-validation-input.ts): envelope fechado (`schemaVersion: 1`, `requestId`, `project`, `composition`) e limites em bytes UTF-8 (`64 KiB` / `65.536` bytes para `project`, `256 KiB` / `262.144` bytes para `composition` e `384 KiB` / `393.216` bytes para o envelope completo);
  - [`composition-validation-preflight.ts`](../../orchestration/temporal/src/composition-validation/composition-validation-preflight.ts): `preflightCompositionValidationInput(input)` e fronteira local `startAfterCompositionPreflight(input, start)`;
- códigos de preflight:
  - `TEMPORAL_COMPOSITION_INPUT_INVALID`;
  - `TEMPORAL_COMPOSITION_INPUT_TOO_LARGE`;
  - `TEMPORAL_COMPOSITION_SENSITIVE_INPUT`;
- medição: bytes UTF-8 da serialização JSON (`Buffer.byteLength(JSON.stringify(value), "utf8")`);
- limites:
  - project: 64 KiB (`65.536` bytes);
  - composition: 256 KiB (`262.144` bytes);
  - envelope: 384 KiB (`393.216` bytes);
- serialização: rejeita perda estrutural silenciosa (inspeção por descritores próprios sem executar getters, rejeita tipos não serializáveis, `BigInt` e `undefined` isolado);
- curso esperado: rejeição ocorre localmente antes do start e antes de qualquer persistência no servidor Temporal;
- callback: zero chamadas a `start` nas rejeições; exatamente uma chamada com a mesma referência validada no caso válido;
- ferramentas Temporal: nenhuma conexão e nenhum start real nesta fatia;
- dependências: nenhuma nova;
- platform: intacta;
- Activity (`validateCompositionActivity`): ausente;
- Workflow (`validateCompositionWorkflow`): ausente;
- deploy: nenhum.

### Política de segurança

- ciclos rejeitados por detecção de identidade de objetos visitados;
- BigInt rejeitado;
- valores não serializáveis rejeitados;
- chaves sensíveis conhecidas rejeitadas (`password`, `passwd`, `secret`, `token`, `accessToken`, `refreshToken`, `apiKey`, `privateKey`, `clientSecret`, `authorization`, `cookie`, `serviceAccount`, sem diferenciar caixa ou separadores);
- URLs com credenciais rejeitadas (presença de `username` ou `password`);
- caminhos absolutos rejeitados (padrões Windows com letra de unidade, UNC com barras duplas, caminhos raiz POSIX e esquemas `file://`);
- arquivos sensíveis conhecidos rejeitados (`.env`, `.env.local`, PEM, P12/PFX, chaves privadas e arquivos `service-account` JSON);
- falsos positivos editoriais cobertos (termos legítimos em descrições, textos e roteiros permanecem aceitos);
- mensagens fixas e sanitizadas por código e caminho lógico (`$`, `$.schemaVersion`, `$.requestId`, `$.project`, `$.composition`, etc.);
- nenhum valor rejeitado é ecoado na mensagem de erro ou relatório.

> A política é estreita e testável; não é um scanner universal de segredos.

### Testes e CI

- 17 testes novos de TEMPORAL-02-02 distribuídos em:
  - [`composition-validation-preflight.test.ts`](../../orchestration/temporal/tests/composition-validation/composition-validation-preflight.test.ts);
  - [`composition-validation-boundary.test.ts`](../../orchestration/temporal/tests/composition-validation/composition-validation-boundary.test.ts);
  - [`composition-validation-process.test.ts`](../../orchestration/temporal/tests/composition-validation/composition-validation-process.test.ts);
- suíte integrada do pacote: 137 testes aprovados (120 de TEMPORAL-01 + 17 de TEMPORAL-02-02), zero falhas e zero testes ignorados;
- CI do pacote (`temporal-pilot-ci.yml`): matriz Ubuntu e Windows, Node 22, aprovado sem falhas;
- runs verificados:
  - run da branch: [42747565768](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42747565768);
  - run da main: [42748899305](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42748899305);
- evidência de rede:
  > Nos processos de teste exercitados, nenhuma chamada a `net.Socket.connect` ocorreu.

### Limitação local do core-bridge no Windows

- os 17 testes novos de TEMPORAL-02-02 passaram localmente em Node 22;
- os testes locais que não carregam o addon nativo passaram (114/114 testes puros);
- após `npm ci`, o Windows local bloqueou o addon `@temporalio/core-bridge` por Code Integrity (`ERR_DLOPEN_FAILED`);
- a suíte integral (137/137 testes) foi comprovada no CI de Ubuntu e Windows;
- nenhuma política de segurança do Windows foi desativada;
- nenhum binário alternativo foi copiado;
- a limitação não afeta os módulos locais de TEMPORAL-02-02, que são funções puras em TypeScript compilado.

## TEMPORAL-02-03

- Status: integrado tecnicamente na main em `db84270ad3e51eecb0b562fcdf3a7e36941288ab` e ratificado pelo titular exclusivamente para a Activity e suas fronteiras públicas;
- commit técnico: `db84270ad3e51eecb0b562fcdf3a7e36941288ab`;
- componente implementado: `validateCompositionActivity` em [`orchestration/temporal/src/activities/composition-validation-activity.ts`](../../orchestration/temporal/src/activities/composition-validation-activity.ts);
- pacote público consumido: `marcasalao-marketing-platform` (versão `0.1.0`) adicionado via dependência local `file:../../platform` em [`orchestration/temporal/package.json`](../../orchestration/temporal/package.json);
- contrato dedicado da Activity: `CompositionValidationActivityInput` contendo exclusivamente `project: unknown` e `composition: unknown` (desacoplado de `requestId` e do envelope de Workflow);
- ordem estrita dos argumentos: chama diretamente `validateComposition(composition, project)` (Composition primeiro, ProjectManifest depois);
- retorno de domínio: entrega diretamente o `CompositionValidationReport` emitido pela `platform` sem remapeamento;
- resultado inválido de domínio: relatórios com `valid: false` são retornos normais de domínio e **não lançam exceção**;
- tratamento de falhas inesperadas: exceções anômalas na fronteira são capturadas e convertidas em `ApplicationFailure` não-retryable com código `TEMPORAL_COMPOSITION_ACTIVITY_FAILED`, mensagem fixa sanitizada (`Composition validation activity failed unexpectedly.`), sem vazamento de stack trace, sem erro original e sem payload bruto;
- pureza e isolamento: zero I/O de disco, zero rede, zero subprocessos, zero mutação dos inputs e zero duplicação de regras do validador;
- coordenação no CI: [temporal-pilot-ci.yml](../../.github/workflows/temporal-pilot-ci.yml) compila a `platform` antes da instalação e build do pacote Temporal, eliminando dependência de `dist/` residual e comprovado em checkout limpo;
- suíte de testes dedicada: 8 novos testes em [`composition-validation-activity.test.ts`](../../orchestration/temporal/tests/activities/composition-validation-activity.test.ts) (paridade exata sobre corpus de 11 casos, ordem de argumentos, imutabilidade com `deepFreeze`, idempotência, erro inesperado e pureza);
- testes totais do pacote Temporal: **145 testes aprovados** (120 de TEMPORAL-01 + 17 de TEMPORAL-02-02 + 8 de TEMPORAL-02-03), zero falhas, zero ignorados;
- CI do commit: aprovado com sucesso no GitHub Actions em `ubuntu-latest · Node 22` e `windows-latest · Node 22` (run [42902255503](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42902255503) na branch e run [42902338737](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42902338737) na main);
- ratificação e governança: TEMPORAL-02-03 foi implementado e integrado tecnicamente antes de a autorização explícita correspondente ser registrada no fluxo de continuidade. O registro de ratificação está em `8f94e0205b470b46da918d78f8136fafa9a2286a`; abrange estritamente a Activity homologada e não aprova automaticamente o PRD completo nem autoriza qualquer fatia posterior;
- recorte histórico: esta fatia não incluiu Workflow, Worker, cliente de validação, `workflow.start`, retries ou timeouts reais. A integração posterior do Workflow e as evidências de retry/timeout estão na seção seguinte; Worker de produção e cliente continuam ausentes;
- deploy: nenhum.

## TEMPORAL-02 — Fatia Workflow

### Estado técnico e governança

A fatia Workflow de TEMPORAL-02 está tecnicamente integrada e homologada no commit `f5842107a0f307b4cc208c15fc4509c6d7d31f72` e **ratificada pelo titular em 2026-11-11**. A decisão não aprova automaticamente o PRD completo, não autoriza nova implementação e não abre qualquer fatia posterior.

A ratificação abrange exclusivamente:

- `validateCompositionWorkflow`;
- `CompositionValidationWorkflowResult`;
- `classifyCompositionActivityFailure`;
- a chamada tipada de `validateCompositionActivity`;
- os resultados `valid`, `invalid` e `failed`;
- a Retry Policy canônica do PRD;
- a classificação sanitizada de falhas;
- os testes puros, os testes de fronteira e os testes com `TestWorkflowEnvironment`;
- o Worker efêmero usado exclusivamente nos testes;
- o CI verde em Ubuntu e Windows, Node 22.

Nada fora dessa lista foi ratificado em 11/11/2026. Em 12/11/2026 o titular autorizou especificamente a **execução local** (cliente, `workflow.start`, Workflow ID, políticas, colisão, Worker local, CLIs, replay formal e gate Elephant–Goldfish), integrada pelo merge `5376890`; essa autorização não abrange produção. Permanecem bloqueados, sem autorização: Worker de produção dedicado à composição, servidor Temporal remoto, namespace de produção, `contentHash`, combinação de OutputPlan ou BeatPlan com Temporal, TEMPORAL-04, mídia, fornecedores e deploy.

- Commit técnico: `f5842107a0f307b4cc208c15fc4509c6d7d31f72`, ancestral da main e anterior a `e86f3c9` e a `d5761b1`.
- Workflow: [`validateCompositionWorkflow`](../../orchestration/temporal/src/workflows/composition-validation-workflow.ts), recebendo `CompositionValidationWorkflowInput` e chamando a Activity já integrada `validateCompositionActivity` por `proxyActivities` tipado.
- Resultado: [`CompositionValidationWorkflowResult`](../../orchestration/temporal/src/workflows/composition-validation-result.ts), com `schemaVersion: 1`, `requestId`, `projectId`, `compositionId`, `status`, `validation`, `completedSteps` e `failureCode`.
- Falhas: [`classifyCompositionActivityFailure`](../../orchestration/temporal/src/workflows/composition-validation-failure-classifier.ts), com classificação por tipo e cadeia de causas, sem copiar a exceção bruta para o resultado.
- Fronteira: Workflow sem import de runtime da platform ou da Activity, sem I/O e sem duplicar o validador; a Activity continua chamando `validateComposition(composition, project)` pelo pacote público.
- Referências: [PRD de TEMPORAL-02](../planejamento/TEMPORAL-02-validacao-de-composition.md) e [README do Temporal](../../orchestration/temporal/README.md). O PRD completo permanece em revisão, sem aprovação global; TEMPORAL-02 não está concluído integralmente.

### Resultados implementados

| Status | `validation` e identificadores | `completedSteps` | `failureCode` |
| --- | --- | --- | --- |
| `valid` | Relatório presente e preservado; `projectId` e `compositionId` vêm de `report.projectId` e `report.compositionId` | `["validate-composition"]` | `null` |
| `invalid` | Resultado normal de domínio; relatório com `valid: false` preservado, inclusive identificadores vindos do relatório; sem exceção e sem retry | `["validate-composition"]` | `null` |
| `failed` | `validation: null`, `projectId: null` e `compositionId: null` | `[]` | Código técnico sanitizado |

Os construtores e os testes exercitam essas invariantes; a interface TypeScript tem campos anuláveis e não é uma união discriminada que impeça toda combinação inválida. Sanitização do resultado não apaga argumentos já persistidos na history nem garante sanitização de todos os logs do SDK. O preflight local permanece separado do Workflow e precisa anteceder qualquer futuro start da aplicação.

### Retry Policy e códigos técnicos

Política canônica do PRD implementada em `COMPOSITION_VALIDATION_ACTIVITY_OPTIONS`:

| Parâmetro | Valor |
| --- | --- |
| `startToCloseTimeout` | 5 segundos |
| `initialInterval` | 1 segundo |
| `backoffCoefficient` | 2 |
| `maximumInterval` | 2 segundos |
| `maximumAttempts` | 2 |
| `nonRetryableErrorTypes` | Somente `TEMPORAL_COMPOSITION_ACTIVITY_FAILED` |

- `TEMPORAL_COMPOSITION_ACTIVITY_FAILED`: a falha inesperada capturada pela Activity real é convertida em `ApplicationFailure` não retryable, com mensagem fixa, e termina em uma tentativa.
- `TEMPORAL_COMPOSITION_ACTIVITY_TRANSIENT_FAILURE`: falha transitória simulada pode recuperar na segunda tentativa; persistente, termina como `failed` após duas.
- `TEMPORAL_COMPOSITION_TIMEOUT`: `StartToCloseTimeout` pode gerar a segunda tentativa; persistente, termina como `failed` com esse código. Timeout não entra em `nonRetryableErrorTypes`, que não controla `TimeoutFailure`.
- O caso adicional de `Error` desconhecido injetado por uma Activity de teste percorreu duas tentativas antes da classificação sanitizada. Ele não equivale à exceção capturada e convertida pela Activity real.
- `invalid` é retorno de domínio, não falha técnica. Rejeição de preflight e conflito de start ficam fora da Retry Policy da Activity; a implementação da colisão continua pendente.

### Evidências vinculadas a f584210

- 17 testes novos: 6 de resultado/classificação/política, 4 de fronteira e 7 de Workflow.
- Suíte total do pacote Temporal: **162 testes aprovados**, zero falhas, zero ignorados; testes unitários: 112/112.
- Repetibilidade: nova execução dos testes de Workflow com **7/7**, zero falhas e zero ignorados.
- Homologação local anterior: checkout isolado no commit técnico, Windows com Node 22.23.4; preparação limpa, build, typecheck e gates aprovados. Nenhum desses comandos foi repetido nesta atualização documental.
- CI da branch técnica `codex/temporal-02-workflow-composition`: run [42950735743](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42950735743), `completed/success`, Ubuntu e Windows, Node 22, cada job com 162 aprovados, zero falhas e zero ignorados.
- CI da main no mesmo commit técnico: run [42953193438](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42953193438), `completed/success`, Ubuntu e Windows, Node 22, cada job com 162 aprovados, zero falhas e zero ignorados.
- Ambos os runs têm `headSha: f5842107a0f307b4cc208c15fc4509c6d7d31f72`. Esses resultados não são medições do HEAD posterior `e86f3c9` nem uma nova homologação do R001.

Os sete testes de Workflow exercitaram `valid` e `invalid` com Activity real, falha inesperada não retryable, recuperação e esgotamento de falha transitória, timeout persistente e erro desconhecido. O ambiente usou `TestWorkflowEnvironment.createTimeSkipping()`; comprova os casos exercitados, não fidelidade universal ao servidor completo nem replay formal.

### Limites no recorte da fatia Workflow (`f584210`) — registro histórico

Os itens abaixo descrevem o estado **no recorte da fatia Workflow em `f584210`**, antes da execução local. Foram superados pelo merge `5376890` (12/11/2026) no que toca a cliente, `workflow.start`, Workflow ID, políticas, colisão, Worker local, replay formal e gate Elephant–Goldfish, que passaram a existir em escopo estritamente local. O estado corrente está na seção **TEMPORAL-02 — Execução local integrada**; o gate Elephant–Goldfish de TEMPORAL-02 foi **executado e aprovado** para a execução local, conforme [`orchestration/temporal/docs/TEMPORAL-02-ELEPHANT-GOLDFISH.md`](../../orchestration/temporal/docs/TEMPORAL-02-ELEPHANT-GOLDFISH.md). Produção, servidor remoto, namespace de produção, `contentHash` e deploy continuam bloqueados. Preserva-se o recorte histórico abaixo sem alteração de conteúdo:

- Worker efêmero, cliente do ambiente de teste, chamadas a `workflow.start` e IDs de execução existem **somente nos testes desta fatia**.
- Worker de produção dedicado à composição: **ausente**.
- Cliente Temporal de validação e `workflow.start` no código da aplicação: **ausentes**.
- Workflow ID canônico da aplicação, `WorkflowIdReusePolicy`, `WorkflowIdConflictPolicy` e tratamento/testes de colisão de composição: **ausentes**; não confundir com os IDs efêmeros dos testes nem com o piloto TEMPORAL-01.
- `contentHash`: **fora de TEMPORAL-02**; sem canonicalização adicionada.
- Replay formal desta fatia: **não executado nem aprovado**; repetibilidade 7/7 não é replay.
- Elephant–Goldfish de TEMPORAL-02: **pendente**; o gate aprovado de TEMPORAL-01 não o substitui.
- Nenhum deploy e nenhuma implementação posterior autorizada.

## TEMPORAL-02 — Execução local integrada

- Status: **integrado na main** pelo merge `5376890974d4baf49b341297a9b7b0071a680dc6` (12/11/2026), a partir da branch `codex/temporal-02-execucao-local` (HEAD `63d04d5e4476e13a34f4636b19a08e642627b70b`, commits `f69fb08`, `91721a3`, `63d04d5`), por pedido explícito do titular de atualização completa do remoto. Escopo **estritamente local**: sem deploy, sem servidor remoto, sem namespace de produção, sem Worker persistente.
- Cadeia conectada: preflight → cliente (`startCompositionValidation` / `executeCompositionValidation`) → `workflow.start` → Worker local (`composition-validation-v1`) → `validateCompositionWorkflow` → `validateCompositionActivity` → `CompositionValidationWorkflowResult`.
- Workflow ID `composition-validation-<requestId>` (função pura no cliente); políticas `REJECT_DUPLICATE` + `FAIL`; colisão sanitizada `TEMPORAL_COMPOSITION_WORKFLOW_ID_CONFLICT` sem nova execução e fora da Retry Policy; Retry Policy ratificada intacta.
- CLIs: `composition:worker`, `composition:validate` (exit 0 valid / 1 invalid / 2 uso-preflight / 3 failed / 4 colisão / 5 conexão), `composition:validate:local` (createLocal com valid, invalid e colisão medidos), `composition:replay`.
- Replay formal: `Worker.runReplayHistory` com fixture versionado normalizado (`tests/replay/fixtures/composition-validation-valid.history.json`, 11 eventos, sha256 `5895a2508cfb647ca66489e21f1dc31247acc1e11b48ec5099aba4ccc812b089`), replay de história fresca e gate de sensibilidade (`[TMPRL1100]` com workflow divergente de mesmo nome).
- Evidência: 198 testes do pacote (zero falhas/skips) e 626 da platform em Node 22.23.2, repetidos em worktree limpa com instalação offline; CI `temporal-pilot-ci.yml` verde em Ubuntu e Windows Node 22 no SHA da branch (run 43160048966).
- Gate Elephant–Goldfish de TEMPORAL-02 executado e registrado em [`orchestration/temporal/docs/TEMPORAL-02-ELEPHANT-GOLDFISH.md`](../../orchestration/temporal/docs/TEMPORAL-02-ELEPHANT-GOLDFISH.md); nenhum bloqueador aberto; backlog cosmético de 3 itens.
- Limitações: `createTimeSkipping` menos fiel que `createLocal`; replay não prova compatibilidade com versões futuras; entrega de SIGINT/SIGTERM pelo SO no Windows não comprovada (shutdown programático e finally medidos); binário do servidor de teste em cache de processo, não versionado.
- Referências: [README do Temporal](../../orchestration/temporal/README.md), seções TEMPORAL-02 — Execução local completa e Replay formal.

## TEMPORAL-02

- **PRD de TEMPORAL-02 integrado e formalmente em revisão; TEMPORAL-02-01, TEMPORAL-02-02, TEMPORAL-02-03, a fatia Workflow e a execução local estão integrados tecnicamente. A fatia Workflow foi ratificada pelo titular em 2026-11-11, em escopo estrito; a execução local foi autorizada e integrada em 12/11/2026 (`5376890`); a aprovação do PRD, produção remota e qualquer fatia posterior continuam não autorizadas.**
- Arquivo: [`docs/planejamento/TEMPORAL-02-validacao-de-composition.md`](../planejamento/TEMPORAL-02-validacao-de-composition.md), integrado à main em `33b46ce54649fc60340c2e85b15d0b39ad112cff`.
- Status do documento: **PRD em revisão**.
- Aprovação do PRD: **não concedida**.
- Implementação global de TEMPORAL-02: **não autorizada e não concluída**.
- Fatias executadas e integradas na main:
  - **TEMPORAL-02-01**: fronteira pública mínima da `platform` (`marcasalao-marketing-platform@0.1.0`, entrypoint `composition-validation-api`), integrada em `f202377fac721aff1d4143a2598f76c03062f0ac` (fechamento documental em `f1da1f9d0b62bf94be44779b8db4e00610dd7ee5`);
  - **TEMPORAL-02-02**: contrato de entrada versionado e preflight local anterior ao `start` em [`orchestration/temporal/src/composition-validation/`](../../orchestration/temporal/src/composition-validation/), integrado em `29b40783320360350e59a13e39f49a60d2308507`;
  - **TEMPORAL-02-03**: Activity real `validateCompositionActivity` em [`orchestration/temporal/src/activities/composition-validation-activity.ts`](../../orchestration/temporal/src/activities/composition-validation-activity.ts), integrada em `db84270ad3e51eecb0b562fcdf3a7e36941288ab`, com ratificação registrada em `8f94e02`;
  - **Fatia Workflow**: `validateCompositionWorkflow`, `CompositionValidationWorkflowResult`, classificador de falhas e Retry Policy integrados e homologados tecnicamente em `f584210`, com ratificação do titular registrada em 2026-11-11 restrita ao escopo dessa fatia.
- **Etapas posteriores**: Worker de produção, cliente de validação, start da aplicação, Workflow ID e colisão, replay formal e gate Elephant–Goldfish **não autorizados e bloqueados**.
- Temporal executado para esta fatia: **somente em testes com ambiente efêmero**, conforme evidências de `f584210`; não há execução de produção.
- Dependências externas novas da fatia Workflow: **nenhuma**; mantém o SDK isolado e a dependência local `marcasalao-marketing-platform` já integrada. Deploy: **nenhum**.

Integrar o PRD **não** é aprová-lo. A ratificação da Activity (TEMPORAL-02-03) e a ratificação da fatia Workflow são registros distintos, cada um restrito ao próprio escopo, e nenhuma delas aprova o PRD completo nem autoriza etapas posteriores. As descrições de implementação não iniciada no PRD preservam o recorte histórico de sua redação; o documento não foi alterado nesta atualização e sua aprovação global continua não concedida.

### Passo real implementado

- Operação: `validate-composition` — **um único** passo.
- Objetivo: validar uma Composition v1 contra um ProjectManifest, incluindo a validação do próprio projeto pelo núcleo.
- Função do núcleo: `validateComposition(composition, project)`, reexportada por `marcasalao-marketing-platform` (`0.1.0`, entrypoint [`platform/src/composition-validation-api.ts`](../../platform/src/composition-validation-api.ts)). A ordem permanece Composition primeiro, ProjectManifest depois.
- Componentes implementados: Activity `validateCompositionActivity`, Workflow `validateCompositionWorkflow` e resultado `CompositionValidationWorkflowResult`.
- Cliente de aplicação e Worker de produção de composição continuam ausentes; sua futura implementação depende de autorização específica.

### Quatro vias: desenho e implementação atual

- **A. Rejeição no preflight** — implementada localmente antes do start; sem Workflow e sem resultado de execução. Ainda não há cliente de aplicação conectando esse preflight a um start real.
- **B. Conflito no start** — planejado, não implementado para composição: `workflowId` já existente, sem nova execução, classificado pelo futuro cliente e sem `CompositionValidationWorkflowResult`.
- **C. Resultado do domínio** — implementado: `valid` ou `invalid`; relatório presente; `failureCode` nulo; `completedSteps` com `validate-composition`.
- **D. Falha da execução** — implementada: `failed`; relatório e identificadores nulos; `failureCode` sanitizado; `completedSteps` vazio.

O [PRD](../planejamento/TEMPORAL-02-validacao-de-composition.md) registra o desenho das quatro vias; o código e os testes do commit técnico sustentam as partes implementadas. A Retry Policy e os testes reais de retries e timeout estão descritos na seção **TEMPORAL-02 — Fatia Workflow**; não são mais apenas planejamento. Isso não comprova replay, colisão ou prontidão de produção.

### Gates obrigatórios de TEMPORAL-02

- **Gate de fronteira pública (`TEMPORAL-02-01`)** — **concluído e integrado** na main em `f202377fac721aff1d4143a2598f76c03062f0ac`: entrypoint público mínimo da `platform` (`composition-validation-api`), pacote compilado consumível (`marcasalao-marketing-platform@0.1.0`), tipos públicos (`Composition`, `ProjectManifest`, `CompositionValidationReport`), subpaths internos bloqueados por `exports`, zero dependências de runtime, 315 testes aprovados e CI verde em Ubuntu e Windows, Node 22 e 24 (run [42738388930](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42738388930)).
- **Fatia de contrato e preflight local (`TEMPORAL-02-02`)** — **concluída e integrada** na main em `29b40783320360350e59a13e39f49a60d2308507`: envelope fechado (`schemaVersion: 1`, `requestId`, `project`, `composition`), três códigos da Via A, inspeção JSON sem perda, política estreita contra conteúdo sensível, limites UTF-8 de 64/256/384 KiB, prova de zero invocação do callback de `start` nas rejeições, 17 novos testes locais verdes e suíte integral de 137 testes verde no CI Ubuntu e Windows, Node 22 (run [42748899305](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42748899305)).
- **Fatia de Activity real (`TEMPORAL-02-03`)** — **concluída, integrada e ratificada** na main em `db84270ad3e51eecb0b562fcdf3a7e36941288ab`: Activity pura `validateCompositionActivity`, consumo da dependência pública `marcasalao-marketing-platform`, contrato dedicado `CompositionValidationActivityInput`, chamada exata `validateComposition(composition, project)`, retorno de relatório sem remapeamento, `valid: false` normal, conversão sanitizada para `TEMPORAL_COMPOSITION_ACTIVITY_FAILED`, 8 novos testes dedicados, 145 testes integrais do pacote Temporal e CI verde em Ubuntu e Windows, Node 22 (run [42902338737](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42902338737)).
- **Fatia Workflow** — **integrada e homologada tecnicamente** em `f584210` e **ratificada pelo titular em 2026-11-11** no escopo dessa fatia: 17 testes novos, suíte de 162 aprovados e repetibilidade 7/7; CI Ubuntu e Windows, Node 22, no mesmo SHA. A ratificação não aprova o PRD completo nem autoriza a próxima fatia.
- **Replay formal de TEMPORAL-02** — **não executado nem aprovado**; os testes e sua repetição não o substituem.
- **Gate Elephant–Goldfish de TEMPORAL-02** — **não executado**; permanece pendente e obrigatório antes da integração final completa de TEMPORAL-02, distinta das fatias já integradas. Sua execução depende de autorização específica. Revisões mínimas: fronteira pública, ordem dos argumentos, paridade, history, payload, quatro vias, `invalid` versus `failed`, retries, replay, isolamento do núcleo e ausência de mídia e fornecedores.

O gate Elephant–Goldfish registrado na seção própria acima foi o de **TEMPORAL-01** e não cobre TEMPORAL-02.

### Limites preservados

- Sem Qwen, sem Higgsfield, sem mídia, sem prévia, sem exportação e sem combinar OutputPlan e BeatPlan.
- TEMPORAL-02 **não antecipa TEMPORAL-04**, que continua reservado.

## TEMPORAL-04

- Status: **reservado**.
- Finalidade: verificação conjunta de OutputPlan, BeatPlan, prévia e exportação.
- Não iniciado, não antecipado em TEMPORAL-02 e não tratado como integrado.

## R001 e BeatPlan: classificação pelo Git real

| Trabalho | Branch | Checkpoint | Evidência consultada | Classificação |
| --- | --- | --- | --- | --- |
| R001 | `codex/reconcilia-r001-formatos-sociais` | `8e17785a5634167f8abdaebacb8388276b909cab` | `merge-base --is-ancestor` contra `origin/main` com saída 0 em 11/11/2026; merge `e86f3c9ef939ac7536ecf39a65cf4f6ee97e4b52` | **integrado**: OutputProfiles, OutputPlan interno, CLIs e cinco exemplos de planos em LF |
| BeatPlan | `codex/reconcilia-beat-plan-v1` (origem histórica: `codex/core-beat-plan-v1`) | reconciliação `7d919fc208ac4dfeebe5b0b65a959171e5f093f2`; merge `d5761b1f37d1a5b5e55e2f1b7422c969e6194957` | `merge-base --is-ancestor` de `d5761b1` e de `7d919fc` contra `origin/main`, ambos com saída 0 em 11/11/2026; cinco commits temáticos preservados; CI da main run [43099977731](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43099977731), quatro jobs completed/success | **integrado**: BeatPlan v1 interno, contrato, schema, relatório, validador, CLI, dois exemplos e testes; API pública preservada |

O antigo checkpoint `55aeecccfa38da06dfada875e75d81b265626abc` da branch `codex/catalogo-formatos-sociais` permanece registro histórico, não a referência da integração atual do R001. Essa branch foi **excluída do remoto** na limpeza de 11/11/2026, por autorização do titular, depois de confirmada como superseded. A reconciliação integrada do R001 inclui catálogo, contrato interno, schema, resolvedor, validadores, CLIs `content:profiles` e `content:plan-output` e exemplos LF; não amplia o export público da platform.

O BeatPlan foi reconciliado sobre a main que já contém R001 e integrado pelo merge `d5761b1`, preservando os cinco commits temáticos da branch: `9c872a6` (contrato, schema e relatório), `d46ea5a` (validador vinculado a Composition e ProjectManifest), `4230eba` (CLI compartilhada), `559d22c` (exemplos e portabilidade) e `7d919fc` (README da platform). O checkpoint histórico `bade62e3a720a853e6f3d18b52aa46bf544979a4` de `codex/core-beat-plan-v1` e o run [42321831284](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42321831284) permanecem como registro da origem do trabalho, não como estado atual; a branch `codex/core-beat-plan-v1` foi **excluída do remoto** na limpeza de 11/11/2026, enquanto `codex/reconcilia-beat-plan-v1` continua existindo. A integração não amplia o export público da platform, não combina BeatPlan com OutputPlan e não o leva ao Temporal. Nenhum teste do R001 ou do BeatPlan foi executado nesta atualização documental. A presença do R001 e do BeatPlan na main não autoriza seu consumo por TEMPORAL-02.

## Auditoria das branches não integradas

Auditoria de consulta realizada em 11/11/2026 sobre as 15 branches remotas então não contidas em `origin/main`, sem mesclar, commitar ou excluir nada. **Registro histórico:** 14 dessas 15 branches foram excluídas do remoto na limpeza posterior, autorizada pelo titular (ver a seção Limpeza de branches remotas); apenas `ai-memory-integration` permanece. A classificação abaixo descreve o que foi apurado na auditoria e continua válida como justificativa da limpeza. Método: `git cherry` (equivalência de patch-id), `git merge-tree --write-tree` (dry-run do efeito líquido e dos conflitos, sem alterar refs nem working tree), comparação de conjuntos com `git ls-tree` (arquivos realmente ausentes da main) e comparação de conteúdo por arquivo-chave.

| Classificação | Qtd | Branches |
| --- | --- | --- |
| Superseded — conteúdo já na main | 13 | `alinha-regra-notificacoes-marketing`, `core-composition-v1`, `core-project-manifest`, `documenta-pipeline-criativo-modular`, `documenta-plataforma-modular-marketing`, `ns-001-consolida-validacao-executada`, `ns-001-hooks`, `ns-001-roteiro-001`, `ns-001-validacao-agenda`, `temporal-01-piloto-orquestracao`, `catalogo-formatos-sociais`, `core-beat-plan-v1`, `historico-apresentacoes-salao02` |
| Obsoleta e em contradição com a regra permanente | 1 | `registra-areas-de-trabalho-isoladas` |
| Trabalho real pendente, fora do escopo | 1 | `ai-memory-integration` (PR #1) |

Fatos determinantes:

- Quatro branches (`alinha-regra-notificacoes-marketing`, `documenta-pipeline-criativo-modular`, `documenta-plataforma-modular-marketing`, `ns-001-consolida-validacao-executada`) produzem merge **neutro**: o tree resultante é idêntico ao tree da main, ou seja, mesclar não alteraria arquivo algum. As demais superseded conflitam apenas porque a main tem versões mais novas dos mesmos arquivos.
- `catalogo-formatos-sociais` é o trabalho original do R001, superseded pela reconciliação `8e17785`. Todos os 25 arquivos que toca existem na main, com conteúdo idêntico nos arquivos-chave (`output-profiles/catalog.ts` 279 linhas nos dois, `resolve-output-profile.ts` 329, `R001-changelog.md` 28). Os patch-ids diferem porque a reconciliação reescreveu ajustes, não porque falte conteúdo.
- `core-beat-plan-v1` é o trabalho original do BeatPlan, superseded pela reconciliação `7d919fc`. Mesclar **regrediria** o projeto: a main tem a CLI refactorada (100 vs 145 linhas), os testes de validação refactorados (1050 vs 1187) e dois arquivos de teste que só existem na main (`beat-plan-examples.test.ts` e `contracts/beat-plan-schema.test.ts`).
- `historico-apresentacoes-salao02` traz o briefing NS-001 com 237 linhas; a main tem 327 linhas, versão editorial 0.3. Mesclar regrediria o editorial.
- `registra-areas-de-trabalho-isoladas` (`636e5c434c6bc0c990b4451946c56853b309a8b1`) tinha merge limpo, mas adicionaria `.worktrees/` ao `.gitignore` versionado e tornaria essa convenção normativa no `HANDOFF.md`, contradizendo a regra permanente de armazenamento. Registrava ainda fatos hoje falsos (afirmava que `main` seguia `616fd24` e que `7d919fc` não estava integrada) e descrevia áreas de trabalho de outro computador. **Não foi mesclada.** A orientação de segurança aproveitável foi reescrita sob a convenção `.workspace/` e integrada por `79fd5da`, sem mesclar a branch; ela foi **excluída do remoto** na limpeza de 11/11/2026.
- `ai-memory-integration` (`ed43716`, PR #1 aberta desde 01/11/2026) é a única com trabalho real: 19 arquivos ausentes da main, incluindo `tools/memory_sync.py`, `tools/tests/test_memory_sync.py`, seeds de memória das duas marcas e um workflow de CI novo (`memory-check.yml`). Conflita em `.ai-memory.toml`, `.gitignore` e `AGENTS.md`, está 82 commits atrás e não conhece R001, BeatPlan, TEMPORAL-02 nem a regra de armazenamento. Requer decisão própria do titular, reconciliação com o `AGENTS.md` atual e autorização específica do CI novo.

Nenhuma branch foi mesclada ou excluída **pela auditoria**, que foi somente de consulta. Ressalva de método: `git cat-file -e origin/main:<caminho iniciado por ponto>` falha por conversão de caminho do MSYS no Git Bash, gerando falsos "ausente"; todos os resultados de ausência foram reconferidos por comparação de conjuntos com `git ls-tree`. A validação de links também exige incluir diretórios (`git ls-tree -r -d`), pois links com barra final não aparecem na listagem só de arquivos.

## Limpeza de branches remotas — 11/11/2026

Por autorização explícita do titular ("exclui as 13 e a obsoleta .worktrees"), foram excluídas do remoto **14 branches**: as 13 classificadas como superseded e a obsoleta da convenção `.worktrees`. Nenhuma outra branch foi tocada.

Pré-condições verificadas antes da exclusão: classificação reconferida contra a main então em `ed7e8f1`; única PR aberta era a #1 (`ai-memory-integration`), fora do conjunto; nenhuma das 14 existia como branch local nem estava checked out no checkout principal, em worktree ou nos clones auxiliares; checkout limpo, sem travas nem operação pendente.

Rede de recuperação criada **antes** da exclusão:

- registro com SHA completo, data e subject de cada uma das 14, em `.workspace/archives/limpeza-branches-2026-11-11/registro-pre-exclusao.txt` (SHA-256 do registro `2ffff7be8af5e86116d09deb092f46f27ed3602772190fdf6e85e133902d559e`);
- 14 refs locais de arquivo em `refs/archive/limpeza-2026-11-11/<nome-da-branch>`, mantendo os commits alcançáveis e protegidos contra garbage collection. Restauração de uma branch no remoto: `git push origin refs/archive/limpeza-2026-11-11/<nome>:refs/heads/codex/<nome>`.

Esses dois artefatos são **locais e não versionados**: existem apenas neste computador. Em outro clone, a recuperação depende dos SHA registrados acima e da retenção de commits pelo GitHub.

Exclusão executada com `git push origin --delete` em comando único: 14 confirmações `- [deleted]`, exit 0. Nenhum reset, clean, stash ou rewrite de história; nenhum commit apagado do objeto Git local.

Branches excluídas (nome e SHA):

| Branch | SHA |
| --- | --- |
| `codex/alinha-regra-notificacoes-marketing` | `08a39698af55b1821837dce3dcdc5751a235e8f3` |
| `codex/core-composition-v1` | `1515b06e4a785d814b0a0116d942b09f19135065` |
| `codex/core-project-manifest` | `eda7c8e2c1a09ee1e008c8d8d233547a86489423` |
| `codex/documenta-pipeline-criativo-modular` | `a4f5de428a3a06951c69294607bebae6d782cf2c` |
| `codex/documenta-plataforma-modular-marketing` | `c6933d8c1e0d06b842e87d4ee4457356bf088ce4` |
| `codex/ns-001-consolida-validacao-executada` | `10cca3e1f2dc09b66d6568c59b87705a059d1ef5` |
| `codex/ns-001-hooks` | `c58c6e9f878c84c039cc317ac0846e6a866a2da4` |
| `codex/ns-001-roteiro-001` | `3df83f314447e823ef89525c92a5c2005c8d9b8d` |
| `codex/ns-001-validacao-agenda` | `2772da7ab1616ba4235e356b83df921e15578a8b` |
| `codex/temporal-01-piloto-orquestracao` | `a5a96f475fc34e410857952c6f7c3e0e4646ce59` |
| `codex/catalogo-formatos-sociais` | `061c2e5b5de980a1b7ff3b6da3d0e3f009aa3cf9` |
| `codex/core-beat-plan-v1` | `bade62e3a720a853e6f3d18b52aa46bf544979a4` |
| `codex/historico-apresentacoes-salao02` | `22a31ab7da56e8c35d9a27404e431a18680d75e6` |
| `codex/registra-areas-de-trabalho-isoladas` | `636e5c434c6bc0c990b4451946c56853b309a8b1` |

Estado remoto após a limpeza: **7 branches**, confirmadas por `git ls-remote --heads origin` (21 antes − 14 = 7), com cada exclusão reconferida individualmente:

| Branch restante | Situação |
| --- | --- |
| `main` | `ed7e8f1e7146b3c754b4c13b2d8ba87ebf316a0e` no momento da limpeza; inalterada pela exclusão |
| `codex/ai-memory-integration` | PR #1 aberta (draft), tip `ed43716fef011b3a16341ee2625e78dd6f5c1694`; **única pendência real de branch** |
| `codex/atualiza-contexto-beat-plan-v1` | já integrada na main |
| `codex/atualiza-contexto-regra-armazenamento` | já integrada na main |
| `codex/reconcilia-beat-plan-v1` | já integrada na main |
| `codex/regra-armazenamento-workspace` | já integrada na main |
| `codex/seguranca-worktrees-workspace` | já integrada na main |

As cinco branches documentais já integradas foram **preservadas**: a autorização de limpeza cobria somente as 14 listadas. A PR #1 não foi afetada. Nenhum conteúdo de trabalho foi perdido: as 13 superseded já tinham o conteúdo na main, e a obsoleta teve sua orientação aproveitável reescrita e integrada por `79fd5da` antes da exclusão.

## Histórico da correção de contratos

Preservado como evidência do que entrou na main pela PR #6:

- [CI de pull_request: 42268435331](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42268435331) e [CI de push: 42268425001](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42268425001), quatro jobs completed/success cada, matriz Ubuntu e Windows × Node 22 e 24.
- Log do job Ubuntu + Node 22: 308 testes aprovados, zero falhas e zero testes ignorados, com prova do código 7 e da falha de `tee`.
- Revisão independente local em Linux + Node 24: typecheck aprovado, 307 testes aprovados e um teste ignorado porque a cópia de revisão não tinha metadados Git.
- Casos de `@` fora da autoridade, autoridade vazia, barras extras e credenciais executados nos dois motores com os resultados esperados.
- Limitação não diagnosticada, registrada na época: uma execução local antiga teve 286 testes aprovados e seis falhas sem nomes preservados. As correções de URL e de captura de logs não foram apresentadas como explicação dessa ocorrência.

## R002 — piloto técnico local de vídeo sem áudio

- Status: **integrado na main** pelo merge `b7ed1d9bbf397f5e9f14bfddc62c67aa0d4f5cf9` (12/11/2026), a partir da branch técnica `codex/r002-video-local-agenda` (HEAD `b59076918eea6a2eaecda90bf2ec3c8cb4ac6c60`, commits `2e663e3`, `040e290`, `b590769` preservados sem squash), com commit corretivo único `0ac4bde8e5096ecdf4913a48ad453e066346b213` (derivação da raiz principal nos testes, portável entre checkout e worktree).
- Natureza: **demonstração técnica local reproduzível**, não campanha aprovada, não produção real da NS-001, nada publicado ou enviado a rede. Dados inteiramente fictícios (salão de teste E2E).
- Exportador sem áudio: [`tools/build_video.py`](../../tools/build_video.py) recusa entrada de áudio, nunca usa `anullsrc` nem AAC silencioso, mapeia somente vídeo com `-an`; exportação transacional com staging em `.workspace/tmp/`, validação antes de `os.replace` e preservação integral da entrega anterior em falha (exit ≠ 0, stderr sanitizado).
- Validador SRT puro: [`tools/srt_validate.py`](../../tools/srt_validate.py) — UTF-8, LF, uma newline final, sequência numérica, timestamps válidos, início < fim, ordem cronológica, sem sobreposição, dentro da duração, texto não vazio.
- Piloto: [`tools/r002_pilot.py`](../../tools/r002_pilot.py) com três cenas de 12 s (0–4, 4–9, 9–12) reutilizando a captura sanitizada já versionada `00-briefings/campanhas/NS-001/capturas/2026-11-05/01-agenda-visao-dia.png`; contorno editável sobre o horário ocupado 09:00–10:00 em camada PNG RGBA separada (stdlib), configurável por JSON ([`tools/r002/agenda-ficticia.pilot.json`](../../tools/r002/agenda-ficticia.pilot.json)); legenda visível queimada, SRT sincronizado ([`04-legendas/roteiro_r002_agenda_ficticia.srt`](../../04-legendas/roteiro_r002_agenda_ficticia.srt)) e narração em texto separado ([`04-legendas/roteiro_r002_agenda_ficticia_narracao.txt`](../../04-legendas/roteiro_r002_agenda_ficticia_narracao.txt)).
- Revisão localizada: [`tools/r002/agenda-ficticia-revisao.pilot.json`](../../tools/r002/agenda-ficticia-revisao.pilot.json) altera somente `outline.color` e `outline.thickness` (e `id`/`videoName`); prova por SHA-256 de captura/SRT/narração idênticos e MP4 diferente.
- Evidência medida na integração (12/11/2026, Python 3.14.7, FFmpeg/FFprobe 9.0.2): **21 testes unittest, zero falhas, zero skips**; reprodução v1 e revisão byte a byte idênticas à entrega original; FFprobe nos dois MP4: 1 stream de vídeo H.264 1080×1920@30 yuv420p, **0 streams de áudio**, duração 12.0 s; inspeção visual dos frames das três cenas e da cena revisada; caso de SRT inválido contra entrega existente com exit 1 e hashes anteriores idênticos.
- MP4 **não versionados** (`.gitignore` ignora `*.mp4`): existem apenas em `.workspace/archives/r002-video-local/` neste computador; o manifesto versionado [`02-reels-shorts/r002-agenda-ficticia/manifest.json`](../../02-reels-shorts/r002-agenda-ficticia/manifest.json) preserva SHA-256, bytes, FFprobe e comando reproduzível. Evidências da integração (logs, frames, manifesto de hashes) em `.workspace/logs/r002-integration/`, não versionadas.
- Comandos de reprodução (a partir da raiz do checkout; em worktree dentro de `.workspace/`, acrescentar `--project-root <raiz>`): `python tools/r002_pilot.py --config tools/r002/agenda-ficticia.pilot.json --staging .workspace/tmp/r002-video-local/v1 --archive .workspace/archives/r002-video-local --manifest 02-reels-shorts/r002-agenda-ficticia/manifest.json --tag v1` (e o análogo com `agenda-ficticia-revisao.pilot.json` / `--tag revisao`); testes: `python -m unittest discover -s tools/tests`. Detalhe em [`02-reels-shorts/r002-agenda-ficticia/README.md`](../../02-reels-shorts/r002-agenda-ficticia/README.md).
- Sem workflow de CI aplicável por path a `tools/`, `04-legendas/` ou `02-reels-shorts/` (os workflows existentes cobrem `platform/` e `orchestration/temporal/`); ausência registrada, nenhum workflow criado nesta entrega.
- Limites: demonstração técnica; sem aprovação editorial; sem produção real; sem publicação; sem fornecedor, TTS ou rede; sem deploy; nenhuma alteração em `platform/`, `orchestration/`, Temporal, R001, OutputPlan ou BeatPlan.

## NS-001

Registro de estado apenas; os arquivos da campanha não foram alterados.

- Versão editorial: 0.3 em briefing, hooks e roteiro.
- Estado: validação editorial — briefing em validação, hooks e roteiro em rascunho. NS-001-H15 continua seleção em rascunho.
- Execução técnica: concluída em 05/11/2026, com E2E local aprovado e validação autenticada em emuladores, dados fictícios e viewport móvel emulado. Não é validação de produção nem de aparelho físico.
- Gravação: não autorizada.
- Publicação: não autorizada.
- Capturas: 12 arquivos de 05/11/2026, evidência técnica — não são frames finais aprovados.
- Bloqueios: aprovação do briefing, do hook e do roteiro, responsável definido, CTA e destino por canal, revisão dos textos, duração cronometrada, identidade de marca para uso público e as autorizações de gravação e publicação.

Fontes: [briefing](../../00-briefings/campanhas/NS-001/briefing.md), [hooks](../../02-hooks/campanhas/NS-001/hooks.md), [roteiro](../../03-roteiros/campanhas/NS-001/roteiro-001.md) e [execução autenticada de 05/11](../../00-briefings/campanhas/NS-001/VALIDACAO-EXECUCAO-2026-11-05.md). A execução não tem identidade exata com um commit remoto verificável; a auditoria estática anterior aponta o commit `6342a33a36b0a4eadd0f5a62770f1eee485156ee` do Salao02 — são evidências distintas, e não se atribui commit retroativamente.

O resumo não substitui os registros de campanha nem amplia autorizações já existentes para outros fluxos de conteúdo. As regras vigentes de vídeo sem áudio, narração em texto separado, SRT e atuação dos bots continuam em [AGENTS.md](../../AGENTS.md) e [WORKFLOW.md](../../WORKFLOW.md).

## Rodada Noturna — EGM, fluxo integrado de campanha, Studio, ZIP e backup (18/11/2026)

- **Elephant-Goldfish Model (EGM):** bundle `.agents/plugins/egm/` integrado na base `b9cba01316736ea7f201274c1213ec90f3daaed5` e conferido com `python tools/verify_egm_install.py`; revisões Goldfish registradas em `.workspace/tmp/egm/rodada-noturna/` e especificação arquitetural aprovada em [`docs/designs/RODADA-NOTURNA-FLUXO-CAMPANHA-STUDIO.md`](../designs/RODADA-NOTURNA-FLUXO-CAMPANHA-STUDIO.md) (indexada em [`docs/designs/SITEMAP.md`](../designs/SITEMAP.md)), com relatório `2026-11-18_DRIFT_REPORT.md` sem deriva.
- **Frentes consolidadas:** backup/restauração portátil de trabalhos ([`tools/studio_work_backup.py`](../../tools/studio_work_backup.py), PR #25), verificação somente leitura do pacote ZIP ([`tools/delivery_verify.py`](../../tools/delivery_verify.py), rota `/api/works/package/verify` e `ReviewPackagePanel.jsx`, PR #26), mensuração (`05-mensuracao/`, PR #24), validação de destinos (`06-validacao-destinos/`, PR #27), ferramenta de prova e pilotos (`tools/campaign_proof.py`, PR #28) e base técnica de pedidos `NS-002` (`tools/produce/examples/marca-salao-ns-002-p001.video-request.json`). Correções aplicadas nos artefatos das PRs: remoção dos CSVs duplicados `05-mensuracao/exaivo-registro-*.csv`, correção de `marcaselao.com.br`/`@marcaselao` para `marcasalao.com.br`/`@marcasalao` e limpeza de links mortos em `02-reels-shorts/ns-001-reels-organizacao-agenda/prova-local/`.
- **Provas de campanha (`tools/campaign_proof.py`) e Video Studio (`tools/video_studio.py`):**
  - `prepare` preserva mídias fornecidas pelo operador e grava substitutos sintéticos nos caminhos declarados em `media[].path` com selo visual `"PROVA FICTICIA"` e marcador PNG `tEXt`; `verify` exige `ProjectManifest` e arquivos físicos e delega validação/compilação de perfis à `platform`; `render` executa com `sys.executable`, `--attempt-id` e preservação de `lastValidDelivery` em falha; `review` gera HTML escapado, responsivo e portátil por referências relativas; `run` encadeia as quatro etapas.
  - `video_studio.py` mantém os 5 itens principais em `check_readiness` expondo `frontendBuild` e `recommendedCommands` de forma aditiva, adiciona `--prepare` reproduzível sob `.workspace/`, serve `/api/examples` dinamicamente, suporta `videoRequestPath` e `template="example:<id>"` em `Studio.create_work` sem hardcode de campanhas, e isola `currentWork` nos handlers legados em `tools/studio/app.js`. Cobertura ponta a ponta em [`tools/tests/test_campaign_studio_e2e.py`](../../tools/tests/test_campaign_studio_e2e.py) (incluindo invalidação de SHA-256 no ZIP, restauração entre dois workspaces e ensaio HTTP UTM).
- **Provas técnicas NS-001 e NS-002 (sem aprovação editorial):** pedidos `NS-001-P001` (7 cenas, 30 s) e `NS-002-P001` (6 cenas, 30 s) validados nos perfis `instagram-reels-video`, `facebook-reels-video` e `youtube-shorts` com 0 faixas de áudio (`-an`), `.srt` e narração `.txt`, com saída preservada em `.workspace/archives/prova-campanha-ns001-ns002/` e execução automática no perfil primário em `.github/workflows/local-render-validation.yml`. Estado editorial de `NS-001` e `NS-002`, publicação, agendamento, rascunhos no Postiz, deploy e analytics de produção permanecem inalterados e bloqueados à decisão do titular.

## Governança de armazenamento e áreas de trabalho

Em 11/11/2026 o titular estabeleceu uma **regra permanente de armazenamento**, registrada em [AGENTS.md](../../AGENTS.md) pelo commit `9908f3b6424a196464ed0557294a8efb0445774a` e reforçada pelo commit `79fd5dae1db5450960d4cebe922ea26b71d8b6c5`. É normativa para qualquer clone e qualquer agente; este contexto apenas a registra e aponta para a fonte, que é o `AGENTS.md`.

- A raiz oficial do projeto é o **próprio checkout principal**, qualquer que seja o caminho nesta estação: `<RAIZ>` = `git rev-parse --show-toplevel`, com `.workspace/` dentro dele. **O invariante são os arquivos, não o caminho:** o repositório existe em mais de um computador e pode ser aberto por IDEs diferentes, cada um com sua pasta local; o que precisa estar idêntico e atualizado em todas as estações são os arquivos versionados, alinhados por Git. A revisão de `AGENTS.md` em `2c40967` fixou o caminho literal `C:/Repos/marcasalao-marketing`, que descreve o layout de uma estação; a redação portável de 12/11/2026 substituiu o literal por `<RAIZ>`, registra as instâncias conhecidas (`C:/Marketing`, `C:/Repos/marcasalao-marketing` e qualquer outra) como ilustrativas e não exaustivas, e acrescenta a seção Alinhamento entre estações. A substância da regra não mudou e nenhum repositório foi realocado. A realocação da worktree `r001-reconcilia` para `.workspace/worktrees/r001-reconcilia` registrada em `2c40967` ocorreu na estação daquela sessão; não é um fato deste checkout.
- Alinhamento entre estações: atualizar a estação com `fetch`/`pull --ff-only` antes de trabalhar; commitar e enviar o que for permanente ao terminar; nunca alinhar por cópia manual de pastas nem por sincronizador de nuvem sobre o checkout; não padronizar caminhos entre máquinas; `.workspace/` é local e não sincroniza, portanto evidência que precise viajar deve ser versionada. Divergência entre estações se resolve pelo Git, não realocando pastas.
- Isolamento e arquivos auxiliares usam exclusivamente `.workspace/`, com subdiretórios por tarefa: `worktrees/`, `clones/`, `archives/`, `logs/`, `tmp/` e `tools/`.
- `.workspace/` é ignorada localmente por `.git/info/exclude`; o `.gitignore` versionado **não** deve ser alterado para acomodar arquivos de tarefa.
- Arquivo necessário em outro computador não pode permanecer somente em `.workspace/`: precisa entrar na árvore versionada e ser commitado na branch autorizada.
- Worktrees e clones auxiliares só dentro de `.workspace/worktrees/` e `.workspace/clones/`. Antes de mover ou remover área existente, conferir `git worktree list --porcelain` e se há sessão ou agente ativo; usar `git worktree move` e `git worktree remove`, nunca `rm -rf` em worktree registrada, porque a branch e os commits vivem no `.git` do repositório principal. Mover ou remover exige autorização do titular.
- A regra inclui validação de contenção do caminho antes de criar arquivo, bloqueio obrigatório quando a ferramenta exigir caminho externo, limpeza ao final e handoff com confirmação textual.

Consolidação realizada em 11/11/2026: as pastas auxiliares externas `C:/Marketing-Docs`, `C:/Marketing-Integration` e `C:/Marketing-Reviews` foram auditadas; os dois clones independentes que continham foram realocados para `.workspace/clones/` com integridade conferida (HEAD, tree do HEAD, branch, refs locais e remotas, contagem de arquivos, soma de bytes e SHA-256 de `.git/config` idênticos antes e depois); as três raízes externas foram removidas por estarem vazias. Nenhuma branch, commit, arquivo não rastreado ou evidência foi perdido.

Exceção declarada e não resolvida: o aplicativo grava anexos do usuário e saídas grandes de ferramenta em diretório temporário próprio, fora da raiz, e outro processo deixou um dump de segurança de rebase em `/tmp`. Cópias desses arquivos foram preservadas dentro de `.workspace/archives/` com SHA-256 conferido idêntico ao original; os originais externos foram mantidos por decisão do titular. Eliminar essa exceção na origem exige configuração do aplicativo, não desta tarefa.

A convenção `.worktrees/` proposta pela branch `codex/registra-areas-de-trabalho-isoladas` **não está em vigor** e não deve ser seguida: contradizia a regra permanente. A branch foi excluída do remoto na limpeza de 11/11/2026 e sua orientação de segurança aproveitável já está integrada sob `.workspace/`. Ver as seções Auditoria das branches não integradas e Limpeza de branches remotas.

## Próximo passo

> **Nota de datação (02/12/2026).** A prioridade vigente é a seção **N-003** no topo deste
> arquivo; **N-001** (01/12) permanece o registro da integração da pilha HyperFrames.
> As três seções abaixo ("Próximo passo", "O que não fazer
> agora" e "O que esta atualização não verificou") descrevem a rodada de 11–12/11/2026, anterior
> à migração HyperFrames. O índice de prioridades de trabalho está em
> [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md); bloqueios listados aqui que já tenham
> sido liberados (por exemplo o render local de prova, hoje integrado e na `main`) não exigem
> mais a autorização separada mencionada.

> Revisar e decidir a integração da branch técnica `codex/local-render-adapter-v1` (primeiro adaptador de render local de prova, autorizado em 12/11/2026 apenas para implementação, testes, documentação e CI da branch). O merge na main exige autorização separada do titular.
>
> Deliberar se o projeto permanece bloqueado ou se uma próxima fatia específica de TEMPORAL-02 será autorizada, com escopo delimitado pelo titular. A ratificação da fatia Workflow, registrada em 2026-11-11, não autoriza nenhuma fatia posterior.
>
> Deliberar separadamente, antes de qualquer nova implementação, se haverá uma futura combinação entre Composition, BeatPlan, OutputPlan ou Temporal. A integração técnica do BeatPlan v1 em `d5761b1` não autoriza essa combinação.

O Workflow já está integrado, homologado tecnicamente e ratificado no escopo dessa fatia; não deve ser reimplementado como próxima tarefa. O BeatPlan v1 já está integrado como fatia interna da `platform`; não deve ser reimplementado nem tratado como branch-only. Permanecem **bloqueados até autorização específica**:

- Worker de produção dedicado à composição;
- servidor Temporal remoto, namespace de produção e Worker persistente;
- `contentHash` e qualquer canonicalização de entrada;
- integração de TEMPORAL-02 em produção (a execução local já está integrada em `5376890`);
- combinação de BeatPlan × OutputPlan e BeatPlan no Temporal;
- TEMPORAL-04;
- renderização de campanha real, adaptadores de fornecedores, `VisualAnchor`, `AudioPlan` e `RenderPlan`;
- mídia, fornecedores e deploy.

Pré-condições técnicas já cumpridas, sem abrir autorização futura:

- fronteira pública da platform integrada (`TEMPORAL-02-01`);
- contrato de entrada versionado e preflight local integrados (`TEMPORAL-02-02`);
- Activity real integrada e ratificada (`TEMPORAL-02-03`), com coordenação de build no CI;
- Workflow, contrato de resultado, classificador e Retry Policy integrados e homologados tecnicamente em `f584210` e ratificados em escopo estrito pelo titular;
- evidência de 162 testes e CI Ubuntu/Windows, Node 22, exclusivamente em `f584210`, detalhada na seção da fatia Workflow;
- execução local completa (cliente, Worker, CLIs, replay e gate Elephant–Goldfish) integrada em `5376890`, com 198 testes do pacote e CI Ubuntu/Windows, Node 22, no SHA `63d04d5`;
- núcleo sem dependência Temporal.

A ratificação da fatia Workflow foi registrada pelo titular em 2026-11-11 e encerra estritamente o escopo homologado de `f584210`, sem aprovar o PRD completo. Ela não autoriza a próxima fatia: qualquer implementação posterior exige decisão específica que delimite seu escopo, e o PRD permanece em revisão.

Tarefas secundárias de consulta:

1. decidir se as cinco branches documentais já integradas (`atualiza-contexto-beat-plan-v1`, `atualiza-contexto-regra-armazenamento`, `reconcilia-beat-plan-v1`, `regra-armazenamento-workspace`, `seguranca-worktrees-workspace`) podem ser arquivadas, sem exclusão automática — a limpeza de 11/11/2026 já removeu as 13 superseded e a obsoleta;
2. decidir o destino da PR #1 (`ai-memory-integration`) como tarefa própria de reconciliação com o `AGENTS.md` atual, com autorização específica para o workflow de CI novo — é a única branch com trabalho real pendente;
3. reconferir periodicamente o estado da main e as PRs abertas antes de planejar qualquer integração;
4. revisar a coerência entre o BeatPlan integrado e os conceitos futuros de [`docs/decisoes/`](../decisoes/MKT-PIPELINE-001-pipeline-criativo-modular.md), sem escrever código nem escolher renderizador.

## O que não fazer agora

- não reimplementar o Workflow já integrado nem criar Worker de produção sem autorização explícita;
- não criar cliente Temporal de validação, start da aplicação, Workflow ID ou suas políticas sem autorização específica;
- não tratar a ratificação da fatia Workflow como conclusão integral de TEMPORAL-02, aprovação do PRD ou autorização de próxima fatia;
- não tratar o PRD de TEMPORAL-02 como aprovado sem decisão explícita;
- não executar replay formal ou gate Elephant–Goldfish de TEMPORAL-02 sem autorização;
- não iniciar TEMPORAL-04;
- não combinar BeatPlan × OutputPlan nem levar BeatPlan ou o OutputPlan já integrado ao Temporal por consequência da integração;
- não gerar prévia;
- não exportar;
- não gerar mídia;
- não instalar Qwen3.8;
- não integrar Higgsfield;
- não alterar campanhas;
- não publicar conteúdo;
- não executar deploy.

Exceção estreita e vigente: o **render local de prova com dados fictícios** do
`CreativeExecutionPackage` v1 está autorizado pelo titular em 12/11/2026
somente no escopo da branch `codex/local-render-adapter-v1` (ferramenta local
em `tools/`, sem fornecedor, publicação, serviço externo ou Temporal). Essa
autorização não altera nenhum dos bloqueios acima para campanha real,
produção da NS-001, mídia real ou publicação, e não autoriza o merge na main.

## O que esta atualização não verificou

Esta atualização é exclusivamente documental e registra a **limpeza de 14 branches remotas** autorizada pelo titular em 11/11/2026: não executou instalação de dependências, build, typecheck ou testes e não alterou código, `platform/`, `orchestration/`, CI, PRDs, decisões arquiteturais, campanhas ou mídia. A exclusão foi conferida por `git ls-remote --heads origin` (7 branches restantes, 21 antes menos 14) e por verificação individual de ausência de cada uma das 14. A `main` não foi alterada pela exclusão: `origin/main` permaneceu em `ed7e8f1e7146b3c754b4c13b2d8ba87ebf316a0e` durante o processo, e esta atualização documental foi commitada sobre essa base. A PR #1 (`ai-memory-integration`) foi confirmada como ainda aberta e não afetada. Nenhum workflow foi disparado pela exclusão de branches nem por este commit documental — `docs/contexto/` não está nos filtros de path dos três workflows. Não foram executados replay formal, Elephant–Goldfish de TEMPORAL-02 ou deploy.

Preserva-se a evidência histórica da regra de armazenamento e da segurança de worktrees: os commits `9908f3b` e `79fd5da` alteram somente `AGENTS.md`, com 76 e 4 inserções, zero exclusões, blob em LF puro e `git diff --check` limpo; a API pública do GitHub confirmou zero runs para ambos. A auditoria que justificou a limpeza usou apenas dry-run (`git merge-tree --write-tree`) e consultas de leitura, sem mesclar, commitar ou excluir nada por si mesma.

Preserva-se a evidência histórica do BeatPlan v1: 626 testes, zero falhas e zero skips nos quatro ambientes, vinculados a `7d919fc` e `d5761b1` (runs [43034990448](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43034990448) e [43099977731](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43099977731)), conforme registrado no README da platform. Não são medições dos commits documentais posteriores nem foram repetidos nesta atualização; os logs por job exigem autenticação e não foram relidos. A contagem de 38 entradas do tarball permanece informada no pedido original, não reexecutada.

Preserva-se a evidência histórica da fatia Workflow: 162 testes e repetibilidade 7/7 obtidos na homologação de `f584210`, não nos HEADs posteriores. A ratificação da fatia Workflow registrada pelo titular em 2026-11-11 permanece restrita àquele escopo e não é ampliada pela integração do BeatPlan nem pelas mudanças de governança.

Preserva-se a evidência histórica de TEMPORAL-02-03: suíte local Windows com Node 22, 145 testes aprovados em 52s, e CI Ubuntu/Windows no commit `db84270ad3e51eecb0b562fcdf3a7e36941288ab` (runs [42902255503](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42902255503) e [42902338737](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42902338737)). Não é execução desta atualização.

Estado remoto de publicações e rascunhos no Postiz, execução de ComfyUI, implantação das integrações no servidor e novas jornadas do Salao02 não foram consultados nem executados.

## Operação Resultado 02 — produção editorial real da NS-001 (24/11/2026)

- **Autorização:** o titular aprovou em sessão de 24/11/2026 o pacote editorial do PR #32 (base `103b67e`, não mesclado) com os dois ajustes de texto propostos, identidade opção A, e autorizou fixture + gravação + produção da peça de revisão; nome fictício da fixture aprovado: **Salão Harmonia**. Registro com versão/aprovador/escopo em [00-briefings/campanhas/NS-001/REGISTRO-APROVACAO-2026-11-24.md](../../00-briefings/campanhas/NS-001/REGISTRO-APROVACAO-2026-11-24.md). Publicação/agendamento seguem não autorizados; decisão 7 (CTA/destino/bio/UTM) pendente.
- **Execução:** branch `feat/ns-001-resultado02-producao`, worktree `.workspace/worktrees/ns001-resultado02`; produto Salao02 executado a partir de clone auxiliar `.workspace/clones/ns001-salao02` (cópia do checkout local `D:/MEGA/Antigravity/Salao02`, sem Git), somente emuladores auth+firestore e app local `:5100`; fixture `editorial-ns001-20261124` com 25 atendimentos fictícios (4 profissionais, 9 serviços R$ 45–180, 10 clientes; estados Pendente/Confirmado/Concluído/Cancelado). Nenhum dado real, nenhuma credencial em logs, produto intacto.
- **Gravação:** cenas 3–6 capturadas em Chromium instalado, emulação 450×800 @2,4x, por `Page.captureScreenshot` com `clip.scale=2.4` (frames nativos 1080×1920; `recordVideo` e screencast do headless ignoram deviceScaleFactor — limitação registrada), montagem por concat com tempos reais. Marcas de tempo e frames de QC em `.workspace/tmp/ns001-resultado02/` (local).
- **Revalidação do produto (Fase 2):** visões Dia/Semana/Mês, filtro por profissional, filtro por status (Cancelado), busca por cliente, modal de detalhes (horário, cliente, serviço, profissional, preço, status, pagamento) e confirmação manual Pendente→Confirmado com persistência pós-recarga exercitados ao vivo no clone auxiliar sobre a fixture editorial; nenhuma divergência funcional em relação à evidência autenticada de 05/11/2026; o layout móvel não exibe sidebar nem o nome "Meu Salão" (cabeçalho mostra o nome da fixture, "Salão Harmonia").
- **Peça:** pedido `marca-salao-ns-001-p001-editorial-v1` (9 beats = 7 cenas do storyboard aprovado, 47,0 s), perfis `instagram-reels-video`, `facebook-reels-video`, `youtube-shorts`; master 9:16 compartilhado; MP4 sem áudio; SRT final de 9 cues e narração TXT atualizados em `04-legendas/`; índice versionado em [02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v1/INDICE-ENTREGA.md](../../02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v1/INDICE-ENTREGA.md) com caminhos, FFprobe e SHA-256. Mídias não versionadas (`*.mp4` ignorado), existentes apenas na estação.
- **Correção localizada TC-01:** `tools/render_local.py` — `build_subtitle_style(width, height)` passou a gerar estilo ASS geométrico (vertical 1080×1920: fonte 40, MarginV 270, margens horizontais 40) e o grafo de filtros passou a usá-lo; a constante legada `SUBTITLE_STYLE` (PlayRes 384×288, fonte 18) gerava legendas de ~120 px em 4–5 linhas no centro do quadro, fora da faixa segura y≈1450–1650 e do limite de 2 linhas do storyboard aprovado. Consumidores legados (`ns002_pilot`, `preset_runner`, `build_video`) inalterados. Testes de render reexecutados com `REQUIRE_RENDER=1` (log local `.workspace/logs/ns001-resultado02/tests-render-fix.log`).
- **Renders:** 3 tentativas — 1ª reprovada na inspeção (`yuvj420p` das fontes JPEG; corrigido com reencode TV range), 2ª completa mas com legendas fora da faixa (TC-01), 3ª após TC-01. Custo externo: nenhuma chamada paga; artes locais (PIL) e FFmpeg portátil.
- **Estado editorial:** peça de revisão entregue, aguardando revisão humana do titular; nada publicado, agendado ou aprovado para publicação. Próximo passo: revisão do titular pelo `review.html` local e decisão 7 antes de qualquer publicação.

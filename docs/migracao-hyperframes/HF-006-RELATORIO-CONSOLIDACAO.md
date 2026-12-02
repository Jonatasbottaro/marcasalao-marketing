# HF-006 — Relatório de consolidação da produção HyperFrames

- Operação: HF-006 "HyperFrames Production Consolidation" (prompt master do titular, 02/12/2026)
- Branch isolada: `codex/hf006-hyperframes-production-consolidation`
- Worktree: `<RAIZ>/.workspace/worktrees/hf006`
- Base: `origin/main` @ `f07c1c9` (pilha #36/#37/#38 mesclada)
- Status: em execução — seções A–E concluídas (gate HF-006-A); F–R preenchidas ao longo da operação
- Política: nenhum marco desta operação autoriza publicação, merge ou aprovação comercial

## A — Estado Git

| Item | Estado verificado em 02/12/2026 |
| --- | --- |
| Branch de trabalho | `codex/hf006-hyperframes-production-consolidation` (exclusiva desta operação) |
| Base | `origin/main` @ `f07c1c9` — contém o runtime HF 0.9.103, adaptador, fila e Studio integrados (#36/#37/#38) |
| PRs de terceiros | #40, #41, #43, #44, #45 abertas (draft), verificadas via API REST; nenhuma foi alterada |
| Checkout principal | Estação com clone local atrasado e sujo (modificação de terceiros em `tools/render_local.py`); **não tocado** |
| Worktree `ns001-v291` | Referência somente-leitura da campanha v2.9.1 (master + editorial + fontes) |
| Zona de conflito #40/#41 | `tools/video_studio.py`, `tools/run_tests.py`, `tools/render_local.py`, `tools/studio/app.js`, `docs/contexto/*`, `docs/decisoes/MKT-BRAND-001*`, `docs/decisoes/MKT-VIDEO-003*`, governança — HF-006 **não edita** esses arquivos |
| Arquivos seguros p/ Trilha A | `tools/produce_video.py`, `tools/render_hyperframes.py`, `tools/studio_queue.py` (verificado: não constam nos diffs de #40/#41), `docs/migracao-hyperframes/*`, `tenants/marca-salao/guardrails.json` (extensão aditiva de allowlist) |

## B — Decisão arquitetural (MKT-VIDEO-003)

Vigente desde 27/11/2026 ([registro](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md)):

1. HyperFrames é o motor principal de composição/render para novas produções.
2. A fábrica (contratos `platform/`, Studio, fila, biblioteca, revisão, empacotamento) é preservada.
3. FFmpeg permanece como infraestrutura (codificação, ffprobe) e fallback legado explícito.
4. Nenhum segundo motor concorrente; integração atrás de adaptador (`renderer.adapter: "hyperframes"`).
5. VIDEO CLEAN (MKT-VIDEO-002) aplica-se integralmente; seleção de motor explícita e registrada; fallback nunca silencioso.
6. Versões pinadas `hyperframes@0.9.103` + `@hyperframes/producer@0.9.103`; sem publicação automática.

## C — Auditoria do pipeline (três cenários)

### Cenário A — Nova produção pelo CLI (`tools/produce_video.py`)

| Etapa | Evidência (commit f07c1c9) |
| --- | --- |
| Entrada | `produce_video.py:570` `--input *.video-request.json`; opções `--clean`, `--motion-plan`, `--preset`, sem qualquer opção de motor |
| Compilação | Ponte `render_bridge.mjs` → `platform/src/compile-video-request.ts:149` emite `renderer: { adapter: 'undecided' }` |
| Render | `produce_video.py:46` importa `render_pipeline`; `:176` `run_render_pipeline(...)` → FFmpeg |
| Adaptador real | `tools/render_local.py:54` `ADAPTER_ID = 'local-proof-render'`; `:833` registra no report |
| Seleção HF | **Ausente.** `grep -i hyperframes tools/produce_video.py` = 0 ocorrências |

**Conclusão:** o contrato prevê `renderer.adapter`, mas o CLI nunca o resolve: `undecided` segue
invariavelmente para FFmpeg. O caminho HF existe apenas como entrada separada
(`tools/render_hyperframes.py`, `ADAPTER_ID='hyperframes'` na linha 42) ou via fila do Studio.

### Cenário B — Nova produção pelo Video Studio + fila

| Etapa | Evidência |
| --- | --- |
| Seleção | `video_studio.py:565-567` `VALID_RENDERER_ADAPTERS=('ffmpeg','hyperframes')`, `DEFAULT='ffmpeg'`, `PREFERRED='hyperframes'` |
| Criação | `:1828-1834` sem `renderer` no payload → padrão condicional: HF se `tenant_hyperframes_ready` (`:591`), senão FFmpeg |
| Atualização | `:1962-1978` HF explícito exige tenant pronto; valor vazio preserva o atual; **sem fallback silencioso** |
| Modo nativo | `:580-588` `_normalize_renderer_config` aceita `nativeProject` relativo, validado (`validate_native_project`) |
| Fila | `studio_queue.py:35` modalidade `hyperframes`; `:51-63` `hyperframes_runtime_ready`; snapshot congela `renderer` (`video_studio.py:2329-2340`) |
| Worker | `studio_queue.py:1720` invoca `render_hyperframes.py --input … --clean --attempt-id --fence-file --json`; falhas estruturadas (ex.: `ENV_MISSING_HYPERFRAMES`), nunca troca de motor |
| Entrega | `delivery_package.py:315` aceita modalidade `hyperframes`; manifesto HF registra `renderer: {adapter:'hyperframes', engine:'hyperframes'}` (`render_hyperframes.py:285`) |
| UI | Seletor de motor existe; começa vazio até o trabalho ter `renderer` persistido; leitura/registro no backend já corretos |

**Conclusão:** o roteamento do Studio/fila já está coerente com MKT-VIDEO-003 na base f07c1c9.
Lacuna residual de UI (seletor vazio em trabalho novo) fica em `tools/studio/app.js`/`video_studio.py`,
arquivos na zona de conflito #40/#41 → registrada como proposta, não implementada nesta operação.

### Cenário C — Produção legada

`preset_runner.py`/`factory_cli.py`/`render_pipeline.py` permanecem byte-compatíveis;
`requireSrt: true` do fluxo legado preservado (`tenants/marca-salao/frame.md:68` e
`guardrails.json`); reprodução histórica usa `local-proof-render`/`local-pipeline-render`
explícitos. Nenhum arquivo legado foi alterado pela HF-006.

### Por que a NS-001 v2.9.1 saiu em Python/FFmpeg apesar da MKT-VIDEO-003

1. **Escopo da operação v2.9.1:** "somente composição visual" — o registro de homologação
   (`docs/homologacao/n004/NS001-HOMOLOGACAO-V291.md`, branch ns001-v291) documenta motor real
   `produce_video.py --clean` → `render_local`/FFmpeg e confirma zero ocorrências de
   "hyperframes" nas quatro ferramentas legadas usadas.
2. **Lacuna estrutural do CLI:** como mostrado no Cenário A, `produce_video.py` não oferece
   seleção de motor; qualquer pedido por esse caminho cai em FFmpeg, independentemente da decisão.
3. **Motion pré-assado:** as animações (drift 8/6 px, fades de elemento/borda, fade final 0,5 s)
   foram assadas nos MP4s de mídia por `editorial_compose.py` antes do render; o pedido
   `pedido-editorial-v291.video-request.json` usa `motionIntent: "none"` descritivo.
4. **Caminho HF não acionado:** a produção não passou pelo Studio com `work.renderer=hyperframes`
   nem por `render_hyperframes.py`; não houve seleção explícita do motor HF em nenhum momento.

A divergência não é violação da decisão por escolha registrada: é a lacuna G1 (CLI sem
roteamento) somada ao escopo visual-only da operação anterior.

### Compatibilidade do adaptador — comprovada nesta estação (02/12/2026)

`HYPERFRAMES_TASK=hf006 bash renderers/hyperframes/tests/adapter-smoke.sh` → **PASS completo**:

- Projeto nativo reel-v4: hash allowlistado aceito; alteração de arquivo e referência remota **bloqueadas**.
- Compose + check + render draft: MP4 **1080×1920, 14.0 s, 0 faixas de áudio** (ffprobe).
- Guardrails negativos: claims "24h" e "agenda sempre cheia" abortam **antes** do render.

Runtime instalado no worktree via `npm ci` com lockfile: `hyperframes@0.9.103` +
`@hyperframes/producer@0.9.103` (verificado nos `package.json` de `node_modules`).
Chrome do sistema detectado pelo doctor; FFmpeg portátil resolvido pelo wrapper do adaptador.

## D — HyperFrames existente (o que NÃO foi reinstalado/recriado)

- Runtime pinado 0.9.103 (`renderers/hyperframes/package.json` + lockfile); templates históricos
  `templates/` (0.8.126) intocados.
- Cadeia oficial: `tools/render_hyperframes.py` → `scripts/hf-adapter.sh` (env confinado por
  `config/env.sh` em `<RAIZ>/.workspace/tmp/<tarefa>/`) → `adapter/hf_adapter.mjs`.
- `adapter/tenant.mjs`: carrega `frame.md`/`brand-kit.json`/`guardrails.json`; valida
  caption/title/narration contra claims proibidas antes do render.
- `adapter/hf_adapter.mjs` (modo nativo): exige `realpath(nativeProject)==realpath(workdir)`;
  sidecars `.motion.json` obrigatórios (`native-project.mjs`, `NATIVE_MOTION_SIDECAR_MISSING`);
  guarda de rede fail-closed (`PRODUCER_RESTRICT_PAGE_NETWORK=1` + proxy de negação + preload);
  hash SHA-256 do projeto contra allowlist do tenant (`NATIVE_PROJECT_HASH_NOT_ALLOWED`);
  re-hash pós-render (`NATIVE_PROJECT_MUTATED`); ffprobe exige 1 stream de vídeo, **0 de áudio**,
  geometria exata e duração ±0,5 s.
- Allowlist atual em `tenants/marca-salao/guardrails.json`: **2 SHAs** (reel-v4 `cc36aeab…` e
  `cd733af0…`), escopo `internal-draft` — não substitui aprovação visual/editorial/comercial.
- Projeto nativo reel-v4: 24 s, 5 subcomposições, GSAP 3.15.0 e Arimo vendored, timeline seekable
  (`window.__timelines`), assets `*-safe.jpg` + `provenance.json`.
- Studio: `captionsMode=clean` forçado no HF (SRT → HTTP 400, mídia SRT → 404); `motionPlan`
  permanece no renderer legado (ponte não aceita `--motion-plan`).

## E — Lacunas classificadas

| # | Lacuna | Classificação | Tratamento nesta operação |
| --- | --- | --- | --- |
| G1 | `produce_video.py` sem seleção de motor (contrato `undecided` nunca resolvido no CLI) | **Real, corrigível com segurança** (arquivo fora da zona #40/#41) | Trilha A: opção explícita `--renderer` delegando a `render_hyperframes.py` (sem duplicar lógica do adaptador); padrão atual preservado para não quebrar reprodução histórica e consumidores existentes |
| G2 | Seletor de motor da UI começa vazio em trabalho novo (backend já aplica padrão condicional HF) | **Real, cosmética/UX**, em zona de conflito #40/#41 | Diagnóstico + proposta registrada; **não editar** `app.js`/`video_studio.py` enquanto #40/#41 não reconciliarem |
| G3 | `motionPlan` não suportado pela ponte HF | **Limitação documentada**, não regressão | Manter no renderer legado; registrar na comparação |
| G4 | Manifesto de entrega registra adapter/engine mas não a **versão** do renderer | **Real, extensão aditiva** | Trilha A: acrescentar `renderer.version` (0.9.103) ao manifesto HF, testado |
| G5 | Docs de migração desatualizados (matriz F6–F14 ⬜ vs código implementado; menções a "sem merge", Chrome, allowlist com 1 SHA, `requireSrt`) | **Documental** | Correção datada com evidência de código neste commit e nos docs de migração |
| G6 | Identidade: `frame.md` (vídeo escuro #121620/#F5C107) × NS-001 aprovada (petróleo #025C5D/menta #EDFCF7) — divergência I-2/D-N3 pendente do titular | **Decisão estética pendente**, não erro técnico | O prompt HF-006 §11–12 exige fidelidade à v2.9.1 (petróleo/menta) e proíbe alterar identidade global → NS-001 HF v1 mantém a identidade aprovada como **exceção registrada**; `frame.md`/`brand-kit.json` intocados; decisão D-N3 segue pendente para as demais campanhas |
| G7 | Novo projeto nativo NS-001 HF v1 precisa de SHA na allowlist do tenant para render pelo adaptador | **Mecanismo existente**, extensão aditiva | Trilha B: entrada aditiva em `guardrails.json` (`nativeProjectSha256Allowlist`, escopo `internal-draft`), com teste positivo/negativo |

Nenhuma lacuna exige segundo motor, segundo Studio, segunda fila ou reinstalação do runtime.

## F — Implementações (Trilha A, commits `134b822` + `a856e27`)

Somente as lacunas reais e seguras foram implementadas; nenhum default global mudou.

**G1 — seleção de motor no CLI** (`tools/produce_video.py`):
- Nova opção `--renderer ffmpeg|hyperframes`, padrão `ffmpeg` (comportamento histórico
  idêntico; `--preset` continua resolvendo para `veryfast` no caminho legado).
- `hyperframes_argv()` mapeia as opções do CLI para a entrada oficial
  `tools/render_hyperframes.py` — o adaptador não foi duplicado nem contornado.
- `--motion-plan` e `--preset` com motor HyperFrames são recusados com erro estruturado
  (exit 2, mensagem orienta o renderer legado), sem fallback silencioso.
- Falha do adaptador é propagada (exit próprio), artefatos preservados.

**G4 — versão do renderer no manifesto** (`tools/render_hyperframes.py`):
- `renderer_version()` lê a versão exata do runtime instalado
  (`renderers/hyperframes/node_modules/hyperframes/package.json`).
- `delivery-manifest.json` e o resultado JSON registram `renderer.version` (aditivo,
  esquema preservado).

**Testes** (`a856e27`): `RendererRoutingTest` (7 casos: delegação/mapeamento,
`--plan-only`→`--skip-render`, recusas, padrão legado intacto, escolha inválida,
propagação de falha) e `RendererVersionTest`. TDD com RED observado antes do GREEN.
Regressão completa `test_produce_video`: **25/25 OK** (247,96 s, renders FFmpeg reais).

**Prova ponta a ponta (02/12/2026, nesta estação):**

```
python tools/produce_video.py --input tools/produce/examples/marca-salao-social-reel.video-request.json \
  --renderer hyperframes --output-dir .workspace/tmp/hf006/cli-route/entrega --clean --json
```

Resultado: exit 0; `delivery-manifest.json` com `renderer: {adapter: hyperframes,
engine: hyperframes, version: 0.9.103}`; ffprobe do MP4 entregue: 1 stream de vídeo,
**0 de áudio**, h264/yuv420p, 1080×1920@30, 14,0 s; SHA-256 do vídeo
`a35c91ae1e4f2164ecca110eed13ad52229fd840a544a24a085c0fb2e6df6b23`.
Evidência local: `.workspace/tmp/hf006/cli-route/entrega/instagram-reels-video/`.

## G — Studio e fila (nenhuma alteração)

A auditoria (§C, cenário B) comprovou que o Studio e a fila **já cumprem** a
MKT-VIDEO-003 no nível de API: padrão condicional HF quando o tenant está pronto,
seleção explícita exige prontidão (sem queda silenciosa para FFmpeg), snapshot do
renderer congelado no enqueue, falhas estruturadas (`ENV_MISSING_HYPERFRAMES`).
Nenhum arquivo de Studio/fila foi editado nesta operação.

**G2 (proposta registrada, não implementada):** o seletor de motor da UI começa vazio
em trabalho novo, embora o backend aplique o padrão condicional. Correção cosmética
em `tools/studio/app.js`/`video_studio.py` — zona de conflito dos PRs #40/#41 — fica
para depois da reconciliação daquelas branches. Não reimplementar o que já funciona.

---

*Seções H–R (composição, render, VIDEO CLEAN, segurança, determinismo, comparação,
testes, documentação, riscos, integração, handoff) serão preenchidas nas fases
HF-006-C…E.*
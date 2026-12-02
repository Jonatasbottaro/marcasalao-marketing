# HF-006 — Relatório de consolidação da produção HyperFrames

- Operação: HF-006 "HyperFrames Production Consolidation" (prompt master do titular, 02/12/2026)
- Branch isolada: `codex/hf006-hyperframes-production-consolidation`
- Worktree: `<RAIZ>/.workspace/worktrees/hf006`
- Base: `origin/main` @ `f07c1c9` (pilha #36/#37/#38 mesclada)
- Status: fases HF-006-A…E concluídas em branch isolada (seções A–R); integração na main pendente da reconciliação de #40/#41; aprovação visual/comercial da NS-001 HF v1 pendente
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

## H — Composição nativa NS-001 HF v1 (Trilha B, commit `a058e76`)

Projeto: `renderers/hyperframes/compositions/marca-salao/ns001-hf-v1/` — 21 arquivos
versionados (host + 4 sub-composições `<template>` + 5 sidecars `.motion.json` +
5 assets + provenance + vendor GSAP/Arimo + narração).

- **Host** `index.html`: root `ns001-hf-v1-main`, 22 s, 1080×1920@30; slots
  `class="clip"` c1 0–6 s, c2 6–12 s, c3 12–17 s, c4 17–22 s; timeline pausada
  registrada em `window.__timelines`; estilos/scripts dentro dos templates.
- **C1** abertura nativa: entrada tipográfica mascarada (`yPercent`), revelação
  progressiva do recorte da agenda, destaque de horário 09:00 (200 px) com pulse
  sutil e chip "Confirmado"; transição interna por filmstrip (janela mascarada de
  800 px, duas partes espacialmente separadas deslizando juntas).
- **C2** apenas "Confirmado" → "Concluído" pelo mesmo filmstrip: sem dupla
  exposição, sem texto sobre texto, sem quadros vazios (verificado em frames).
- **C3** foco de filtro + entrada suave do nome "Mariana Silva" (opacity/y);
  nenhuma prova de interação fabricada; sem reintrodução de "Studio Bella".
- **C4** endcard byte-idêntico ao aprovado v2.9.1 (SHA
  `4a82f4f5…`, ver `assets/provenance.json`) + fade final de 0,5 s para preto.
- **Assets**: 4 recortes reproduzindo a semântica exata de
  `tools/editorial_compose.py` (`crop` + `scale=900:H:flags=lanczos` + `setsar=1`,
  alturas pares); regiões e SHAs de origem em `assets/provenance.json`.
- **Identidade**: exceção G6/D-N3 — petróleo `#025C5D`, menta `#EDFCF7`, texto
  `#1F2A33` da campanha aprovada; `frame.md` global intocado. Tipografia I-3:
  Arimo (OFL 1.1) vendorizada como "Marca Salão Sans".
- **Safe areas** IG/FB: todo elemento editorial dentro de y∈[268.8, 1248] e
  x∈[64.8, 1015.2], conferido nos frames renderizados.
- **Hash nativo** `05f2d153a862a6a38c4ff425997b8d9d554c2df481e6bd4e332a3dea813f25e1`
  registrado aditivamente em `tenants/marca-salao/guardrails.json`
  (escopo `internal-draft`; não substitui aprovação humana).
- **Pedido**: `tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json`
  reutiliza legendas/narrações aprovadas do pedido v2.9.1; 3 perfis.
- **Preservação**: master v2.9.1 verificado por SHA
  `7cbe5c062a549e2b89b1daafef11a129acb80c750cad2d4210ba4230dc4fdb01` (igual à
  referência do prompt); nenhum arquivo v2.9.1 sobrescrito ou reclassificado.

## I — Render e entrega

Comando (idêntico nos dois renders, apenas `--output-dir` distinto):

```bash
HYPERFRAMES_TASK=hf006 python tools/render_hyperframes.py \
  --input tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json \
  --profile instagram-reels-video \
  --native-project renderers/hyperframes/compositions/marca-salao/ns001-hf-v1 \
  --workdir renderers/hyperframes/compositions/marca-salao/ns001-hf-v1 \
  --quality draft --output-dir .workspace/tmp/hf006/ns001-hf-v1/entrega --json
```

- `packageId`: `execution-v1-942edda24074b2da92459a9b0aa3ce87eea1414d212f7c4e7b0b4d6b6ae5ad9c`.
- Manifesto: `renderer {adapter: hyperframes, engine: hyperframes, version: 0.9.103}`;
  inspeção ffprobe: 1 stream vídeo / **0 áudio**, h264, yuv420p, 1080×1920, 30 fps,
  22.0 s; `captionsMode: clean`.
- SHA-256 do MP4: `ba79633b9f5dd558116d65e85c7da8140cb58b8706f5a14cebc6d28a7950dee6`
  (1.982.232 bytes).
- `hyperframes check`: 0 findings; assertions de motion (`appearsBy`, `before`,
  `staysInFrame`) verificadas no check do adaptador.
- Evidência local (não versionada; MP4 não entra no Git sem autorização):
  `.workspace/tmp/hf006/ns001-hf-v1/entrega/` e `entrega-b/`, frames de QA em
  `qa-frames/` (14 frames inspecionados) e `qa-frames-v291/` (4 frames do master).

## J — VIDEO CLEAN (MKT-VIDEO-002)

- Zero faixas de áudio **medidas por ffprobe** nos dois renders (não é volume
  zero nem AAC silencioso: não existe stream de áudio).
- Sem legendas narrativas queimadas; os textos visíveis são gráficos editoriais
  (títulos, chips, CTA, microcópias de proveniência).
- Nenhum SRT gerado ou exigido.
- Narração PT-BR separada: `narration-pt-br.txt` no projeto (por cena e tempos)
  e artefato `*-narration-script.txt` na entrega.
- H.264/yuv420p conforme política; nenhum áudio gerado em nenhuma etapa.

## K — Segurança (§14)

- Somente adaptador oficial (`hf-adapter.sh` → `hf_adapter.mjs`) com
  `PRODUCER_RESTRICT_PAGE_NETWORK=1` + preload `page-network-guard.cjs`; nenhum
  caminho alternativo/HTTP interno usado.
- Contrato nativo: referências locais apenas, vendor GSAP na allowlist de SHA,
  contenção por realpath (junction/symlink externos reprovados), re-hash
  pós-render (`NATIVE_PROJECT_MUTATED`).
- Pin G7 do projeto na allowlist do tenant + 2 testes de regressão
  (commit `acd6da1`): hash revisado presente; cópia mutada ausente.
- Caches confinados: `.hyperframes/` dentro do projeto (exclude local), perfis
  compilados de runtime em `.workspace/tmp/hf006/native-profiles/`.
- Sem render em nuvem, sem publicação/agendamento, sem APIs pagas, sem CDN
  não aprovada; fontes e GSAP vendorizados com licença.

## L — Determinismo (§15)

- Dois renders **independentes** do pipeline completo (A e B), mesmos inputs,
  diretórios de saída distintos, processos separados.
- SHA-256 **idêntico**: `ba79633b9f5dd558116d65e85c7da8140cb58b8706f5a14cebc6d28a7950dee6`.
  Determinismo bit-a-bit comprovado para esta composição/runtime 0.9.103/quality
  draft — não inferido de semelhança visual.
- Portabilidade do pin: `hashNativeProject` normaliza CRLF→LF em textos
  (teste ACH-01), então o hash allowlistado vale em qualquer estação.

## M — Comparação v2.9.1 × HF v1 (§17)

| Aspecto | v2.9.1 (master aprovado) | NS-001 HF v1 | Classificação |
| --- | --- | --- | --- |
| Duração / geometria / fps | 22.0 s / 1080×1920 / 30 | iguais | equivalência |
| Codec / pix_fmt / áudio | h264 / yuv420p / 0 | iguais | equivalência |
| Tamanho do MP4 | 348.459 B | 1.982.232 B | diferença neutra (perfil de encode draft do adaptador vs preset do render legado) |
| Motion | drift/cortes baked por FFmpeg | GSAP seekable nativo, assertions de motion | melhoria comprovada (editável, verificável, determinístico) |
| Transições C1/C2 | cortes + drift | filmstrip mascarado | melhoria/neutro (limpo conforme §11, sem sobreposição) |
| Chip de status | retangular | pill (radius 999px) | diferença neutra registrada (mesmas cores/texto/legibilidade) |
| C4 endcard + fade 0.5 s | asset aprovado | mesmo asset byte-idêntico + mesmo fade | equivalência |
| Tipografia | Arial do sistema no bake | Arimo vendorizada (métricas compatíveis) | equivalência visual nos frames |
| Reprodução histórica | `local-proof-render` preservado | mesmo caminho disponível | equivalência |

- **Regressões observadas**: nenhuma nos 14 frames do HF v1 + 4 frames do master
  inspecionados (legibilidade, contraste, safe areas, identidade, termos vetados).
- **Limitações abertas**: quality draft (bitrate/tamanho acima do master);
  aprovação visual humana e comercial pendentes; HF v1 é `internal-draft`, não
  master comercial. Não se afirma "HF melhor" por ser o motor oficial: as
  melhorias listadas são as comprovadas acima.

## N — Testes e QA (§16)

- Suíte Python existente: **25/25 OK** (247,959 s), incluindo `RendererRoutingTest`
  (7 testes novos do roteamento) e `RendererVersionTest`.
- `node --test renderers/hyperframes/tests/security.test.mjs`: **18/18**,
  incluindo os 3 testes G7 (pin na allowlist, alteração não revisada bloqueada e
  bytes canônicos do vendor JS); suítes RIP-01/RIP-03/ACH-01 preservadas.
- `tests/adapter-smoke.sh` reexecutado após a extensão da allowlist:
  **PASS completo** (hash nativo aceito/alteração bloqueada; render 14.0 s
  0 áudio; guardrails "24h"/"agenda sempre cheia" bloqueados antes do render).
  Log: `.workspace/logs/hf006/adapter-smoke-pos-allowlist.log`.
- Gates de repositório (02/12/2026): `release_check.py --skip-ts --json`
  `exit=1`/`ok=false` — `higiene_git`, `tenant_validator` (5 tenants) e
  `editorial_qa` (7/7) OK, `typescript` skipped; único gate vermelho =
  `workspace_doctor` (8 `MIDIA_ORFA` em `.workspace/archives/operacao-resultado-23/24`
  do checkout principal — estado de estação pré-existente, alheio a HF-006;
  esta worktree não possui `archives/`). `verify_egm_install.py` OK.
  JSON local: `.workspace/logs/hf006/release-check.json`.
- CI do PR #47 (run `46931919520`, 02/12/2026): gate `unit_tests` reprovou no pin
  `test_05b_hyperframes_native_project_policy_is_validated` — a allowlist aditiva
  do terceiro hash exigia atualização revisada do pin no mesmo fluxo. Corrigido
  em `270f902`; reexecução local: `test_tenant_contracts` **10/10** e
  `run_tests.py --fast` **495 testes, 0 falhas, 0 erros, 2 pulados** (330,3 s,
  APROVADO). Logs: `.workspace/logs/hf006/{tenant-contracts-pos-fix.log,run-tests-fast-pos-fix.log,ci-job-ubuntu-46931919520.log}`.
- CI do PR #47 (run `46936484118`, job `143659417000`, 02/12/2026): gate
  `ubuntu-latest · HyperFrames 0.9.103` reprovou G7 com hash `8a9dfe86…` contra o
  pin revisado `05f2d153…`. Causa raiz: `core.autocrlf=true` no gitconfig do
  harness + blob LF do `vendor/gsap.min.js` + bytes de JS vendorizado
  significativos no hash (ACH-01) → o mesmo commit gerava hash diferente por
  estação. **RED reproduzido localmente** materializando os bytes do blob como um
  checkout sem autocrlf: `8a9dfe86…` (21 arquivos), idêntico ao do CI.
  Correção `b92c6e1`: regra `-text` no `.gitattributes` para o vendor do
  `ns001-hf-v1` e blob com os bytes CRLF canônicos — exatamente os que a revisão
  do hash `05f2d153…` cobriu. Nenhum pin, allowlist, guardrail ou artefato de
  outra operação foi alterado; `reel-v4` e os dois vendor compartilhados
  permanecem intocados. **GREEN**: `05f2d153…` no checkout Windows e na simulação
  de checkout LF; `security.test.mjs` **18/18**; `test_tenant_contracts`
  **10/10**; `run_tests.py --fast` **495 testes, 0 falhas, 0 erros, 2 pulados**
  (329,2 s, APROVADO). Logs:
  `.workspace/logs/hf006/{ci-hf-ubuntu-46936484118.log,security-red-eol.log,security-green-eol.log,tenant-contracts-pos-eol.log,run-tests-fast-pos-eol.log}`.
- QA visual sobre o MP4 real: 15 frames extraídos com FFmpeg portátil, 14
  inspecionados (0.5/1.5/2.75/3.5/5.9/6.5/9.35/10.0/11.9/12.5/14.0/16.9/17.5/21.9);
  o frame 21.4 é o endcard estável já coberto por 17.5 (fade inicia em 21.5).
  Sem "No-show", "Studio Bella", "Meu Salão", chips financeiros ou claims
  vetados; cartões anonimizados ("Cliente não identificado").

## O — Documentação (§23)

- Atualizados nesta operação: este relatório (A–R),
  `renderers/hyperframes/README.md` (projeto NS-001 HF v1 + comando + determinismo),
  `docs/migracao-hyperframes/HF-006-HANDOFF.md` (novo, continuidade).
- **Diferidos por zona de conflito** (verificado via lista de arquivos dos PRs
  #40/#41 em 02/12/2026): `docs/contexto/ESTADO-ATUAL.md`,
  `docs/contexto/PROXIMOS-PASSOS.md`, `docs/contexto/HANDOFF.md`,
  `docs/decisoes/MKT-*`, `docs/governanca/*`. HF-006 não edita esses arquivos
  enquanto #40/#41 não forem reconciliados; o estado da operação fica
  registrado aqui e no handoff da migração, sem registrar migração parcial
  como concluída.
- Nenhum documento afirma aprovação comercial ou publicação da NS-001 HF v1.

## P — Riscos e limitações

1. Base da Trilha A depende da reconciliação de #40/#41 (zona de conflito em
   `tools/video_studio.py`, `tools/run_tests.py`, `tools/render_local.py`,
   `docs/contexto/*`); até lá, integração na main não é forçada.
2. G2 (seletor de motor da UI começa vazio) permanece proposta registrada, não
   implementada — mesma zona de conflito.
3. Quality draft: tamanho 5,7× o master; render de qualidade final exige novo
   pedido explícito e nova aprovação.
4. Aprovação visual humana pendente; frames de QA fornecidos como evidência,
   não como substituto da revisão do titular.
5. Qualquer edição futura no projeto nativo muda o hash e reprova G7/allowlist
   por desenho: exige nova revisão e novo registro aditivo.
6. PR B depende do PR A (base encadeada); ordem de merge A→B obrigatória.
7. Bytes de JS vendorizado são significativos no hash nativo (ACH-01): todo
   projeto nativo novo precisa marcar `vendor/*.js` como `-text` e commitar bytes
   canônicos, senão o hash volta a depender do `core.autocrlf` da estação. O
   `reel-v4` conserva os dois pins revisados da HF-005 (`cc36aeab…` CRLF /
   `cd733af0…` LF) e não foi renormalizado nesta operação.

## Q — Integração e Git (§20–22)

- Commits da operação (branch exclusiva
  `codex/hf006-hyperframes-production-consolidation`, base `origin/main` `f07c1c9`):
  `96cc4dd` (auditoria A–E), `134b822` (correção mínima CLI), `a856e27` (testes
  Trilha A), `fa01593` (docs F/G), `a058e76` (composição nativa + pedido +
  allowlist), `acd6da1` (testes G7), `bf8184e` (documentação H–R + handoff +
  índices), `6c31866` (registro dos PRs #46/#47), `270f902` (fix do pin
  `test_05b` após CI), `58b3baf` (registro da reprovação e do fix) e `b92c6e1`
  (bytes canônicos do vendor JS — hash nativo estável entre estações).
- **PRs Draft criados em 02/12/2026**: Trilha A = **#46**
  (`codex/hf006-trilha-a` @ `fa01593` → `main`); Trilha B = **#47**
  (`codex/hf006-hyperframes-production-consolidation` → `codex/hf006-trilha-a`).
  Ordem de merge A→B obrigatória; corpos seguem o template de PR com a evidência
  dos gates (inclui o `workspace_doctor` vermelho pré-existente da estação).
- Nenhum merge, squash, force-push, reset ou alteração de PRs de terceiros;
  main intocada; checkout principal intocado.

## R — Handoff

Ver `docs/migracao-hyperframes/HF-006-HANDOFF.md` (itens obrigatórios do
AGENTS.md: raiz usada, diretórios auxiliares, Git vs `.workspace/`, worktrees,
ferramentas portáteis, limpeza, `git status`, confirmação textual de contenção).
# renderers/hyperframes — Runtime HyperFrames do Marca Salão Marketing

Motor principal de composição e renderização audiovisual (decisão HF-001 / MKT-VIDEO-003).
A fábrica existente (orquestração Python, contratos `platform/`, fila do Video Studio,
biblioteca de mídia, revisão e empacotamento) é preservada; este diretório é a camada
HyperFrames que ela passa a acionar.

## Versão instalada

| Pacote | Versão exata | Papel |
| --- | --- | --- |
| `hyperframes` | 0.9.103 | CLI: init, lint, check, preview, snapshot, render |
| `@hyperframes/producer` | 0.9.103 | API programática de jobs de render (fila) |

- Data da instalação: 27/11/2026.
- Origem: registry npm (`registry.npmjs.org`); repositório `heygen-com/hyperframes`;
  documentação `https://hyperframes.heygen.com` (índice `llms.txt`).
- Versões fixadas em `package.json` + `package-lock.json`. Não usar `latest` em produção.
- Templates históricos (`templates/`) pinam `0.8.126` e permanecem intocados (terceiros).
- Telemetria desativada (`hyperframes telemetry disable`).

## Requisitos

- Node.js ≥ 22 (validado em v26.13.1, Windows 10 x64).
- FFmpeg + FFprobe: o projeto usa o portátil em `<RAIZ>/.workspace/tools/ffmpeg/`
  (por estação); `config/env.sh` o coloca no PATH do processo. Em CI Ubuntu, o FFmpeg
  do sistema serve.
- Chrome: a CLI baixa o `chrome-headless-shell` gerenciado na primeira execução
  (`hyperframes browser ensure`), mantendo saída reproduzível entre máquinas.

## Portabilidade (AGENTS.md)

`config/env.sh` confina, por processo, todos os caches e temporários em
`<RAIZ>/.workspace/tmp/<HYPERFRAMES_TASK>/`. `HYPERFRAMES_TASK` aceita um nome
simples de tarefa e usa `hf001` como padrão; HF-004 usa `HYPERFRAMES_TASK=hf004`:

- `npm_config_cache`, `TEMP`/`TMP`/`TMPDIR`, `PUPPETEER_CACHE_DIR`, `XDG_CACHE_HOME`;
- `HOME`/`USERPROFILE` redirecionados para o mesmo diretório (cobre `~/.cache/hyperframes`);
- FFmpeg portátil no `PATH` quando existir;
- `HYPERFRAMES_SKIP_SKILLS=1`: skills ficam versionadas em `.agents/skills/`, o `init`
  não consulta o GitHub.

`<RAIZ>` é resolvido em tempo de execução via `git rev-parse --show-toplevel`
(funciona dentro de worktrees; não fixa caminho de máquina). `node_modules/` é local
por estação, ignorado via `.git/info/exclude`.

## Uso

```bash
# CLI global (doctor, browser, catalog, docs):
bash renderers/hyperframes/scripts/hf.sh doctor --json

# HF-004 isola caches, Chrome e perfis compilados na propria tarefa:
HYPERFRAMES_TASK=hf004 bash renderers/hyperframes/scripts/hf-project.sh \
  renderers/hyperframes/compositions/marca-salao/reel-v4 check --strict

# Comandos dentro de um projeto de composição (lint/check/render/snapshot):
bash renderers/hyperframes/scripts/hf-project.sh <dir-do-projeto> check
bash renderers/hyperframes/scripts/hf-project.sh <dir-do-projeto> render --quality draft --output out.mp4
```

Projetos de composição vivem em `compositions/<tenant>/<campanha>/` (scaffold via
`hf.sh init`, scripts pinando `hyperframes@0.9.103`). O adaptador da fábrica fica em
`adapter/` (contratos `platform/` → projeto HyperFrames → render → veredito JSON).

## Adaptador (F6)

Cadeia: `tools/render_hyperframes.py` (entrada Python; compila o VideoRequest pela
ponte `render_bridge.mjs`) → `scripts/hf-adapter.sh` (env confinado) →
`adapter/hf_adapter.mjs` (orquestrador) com:

- `adapter/tenant.mjs` — carrega `frame.md` (frontmatter normativo), `brand-kit.json`
  e `guardrails.json` do tenant; valida caption/title/narration contra as alegações
  proibidas **antes** do render (violação aborta com erro estruturado);
- `adapter/compose.mjs` — materializa o projeto de composição (HTML `data-*`,
  timeline GSAP seekable, headerOverlay, textos gráficos, zoom/framing por cena,
  `narracao.txt` separado) e copia a mídia para `assets/` com confinamento de caminho;
- verificação `ffprobe` na saída: 1 stream de vídeo, **0 streams de áudio**
  (VIDEO CLEAN), geometria e duração conforme o plano.

```bash
# producao completa a partir de um pedido VideoRequest:
python tools/render_hyperframes.py --input <pedido.video-request.json> \
  --profile instagram-reels-video --quality draft
# apenas compor e rodar o check:
python tools/render_hyperframes.py --input <pedido.video-request.json> --skip-render
```

Decisão CLI × API: o adaptador usa o **CLI pinado** (spawn do módulo
`hyperframes/bin/hyperframes.mjs`) — caminho único para `check` + `render`,
isolamento de processo e códigos de saída estáveis. A API
`@hyperframes/producer` (`createRenderJob`/`executeRenderJob`) permanece instalada
como opção para progresso fino da fila (F8); não há compromisso de adoção.

Smoke do adaptador: `tests/adapter-smoke.sh` (positivo: render draft + ffprobe;
negativo: claim proibida aborta antes do render).

## Projeto nativo e Studio (HF-004.1)

A campanha v4 usa projeto nativo editável em
`compositions/marca-salao/reel-v4/`, com GSAP 3.15.0 e Arimo locais, 23 arquivos e
hash nativo `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3`.
O Reel canônico técnico tem H.264 1080×1920, 30 fps, 24 s e zero áudio. Post 4:5 e
quatro cards 1:1 são projetos independentes no mesmo diretório.

O adaptador aceita `--workdir` e `--native-project`; neste modo valida inventário,
imutabilidade, referências locais declaradas, `check`, render e `ffprobe`. O projeto
nativo também precisa corresponder ao SHA-256 allowlistado em
`tenants/marca-salao/guardrails.json`; a allowlist tem escopo `internal-draft` e não
substitui aprovação visual, editorial ou comercial. A varredura estática cobre
atributos HTML, `srcset`, CSS `url()`/`@import` e literais `fetch`/`import`; ela não
prova ausência de toda construção dinâmica. O bloqueio efetivo de rede é aplicado pelo adaptador oficial com
`PRODUCER_RESTRICT_PAGE_NETWORK=1`, proxy de negação local e preload Node
(`adapter/page-network-guard.mjs`/`.cjs`). O CLI direto do HyperFrames **não** instala
essa guarda; use o adaptador para `check`, `snapshot` e `render`.

A campanha NS-001 tem projeto nativo em
`compositions/marca-salao/ns001-hf-v1/` (HF-006, commit `a058e76`): 4 cenas,
22 s, 1080×1920@30, hash nativo
`05f2d153a862a6a38c4ff425997b8d9d554c2df481e6bd4e332a3dea813f25e1` na allowlist.
Migração da campanha aprovada v2.9.1 para motion nativo seekable (GSAP), sem
reaproveitar animações baked do FFmpeg; o master v2.9.1 permanece intacto como
referência histórica. Pedido de exemplo:
`tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json`.

```bash
HYPERFRAMES_TASK=hf006 python tools/render_hyperframes.py \
  --input tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json \
  --profile instagram-reels-video \
  --native-project renderers/hyperframes/compositions/marca-salao/ns001-hf-v1 \
  --workdir renderers/hyperframes/compositions/marca-salao/ns001-hf-v1 \
  --quality draft --output-dir <RAIZ>/.workspace/tmp/hf006/ns001-hf-v1/entrega --json
```

Dois renders independentes desse pedido produziram SHA-256 idêntico
(`ba79633b9f5dd558116d65e85c7da8140cb58b8706f5a14cebc6d28a7950dee6`); o teste
`HF-006 G7` em `tests/security.test.mjs` pina o hash do projeto na allowlist.
Detalhes e comparação com v2.9.1:
`docs/migracao-hyperframes/HF-006-RELATORIO-CONSOLIDACAO.md` (§H–§M).

O Video Studio persiste `work.renderer`, mas o controle começa sem motor
selecionado e não impõe HyperFrames. Na API, a omissão continua usando o padrão
condicional do backend conforme a prontidão do tenant; uma escolha explícita
HyperFrames nunca cai silenciosamente para FFmpeg se o tenant ficar indisponível.
A fila congela request/projeto/mídia/inventário no enfileiramento,
copia somente o snapshot para staging e detecta divergência. `retry_item` revalida
o snapshot; `use_current=true` cria um novo snapshot. A exportação registra linhagem
e invalida revisões quando o rascunho muda.

No Studio, HyperFrames força `captionsMode=clean`: a API de artefato SRT ausente
retorna HTTP 400 e a mídia retorna HTTP 404; narração usa `kind=narration`. O padrão
global do Studio continua `burned` para o renderer legado. Vídeo com `motionPlan`
permanece no renderer legado porque a ponte HyperFrames não aceita `--motion-plan`.

Seis skills operacionais estão em `.agents/skills/`:
`brand-visual-compliance`, `campaign-factory`, `creative-director`,
`motion-quality-reviewer`, `registry-scout` e `storyboard-motion-director`.
A descoberta oficial e os 12 checks estão registrados no pacote HF-004.1.

## VIDEO CLEAN (MKT-VIDEO-002)

- Composições mudas: sem `<audio>`, vídeos `muted`, sem narração/TTS/música no editor.
- Render sem faixa de áudio (o smoke test comprova: 1 stream h264, 0 streams de áudio).
- Sem legendas narrativas queimadas; SRT somente sob pedido expresso.
- Textos gráficos editoriais (títulos, chips, CTA) pertencem à composição.
- Narração entregue em TXT separado (`04-legendas/`), pronta para ferramenta externa.

## Smoke test

`tests/smoke.sh` — scaffold → check → render draft → ffprobe (0 faixas de áudio).
Evidência da instalação (27/11/2026): MP4 h264 1080×1920, 10.0 s, 0 streams de áudio,
render local em 22.7 s (software gpu, capture screenshot), caches confinados.

`tests/adapter-smoke.sh` — adaptador ponta a ponta: pedido real de exemplo →
composição → check → render draft → ffprobe (h264 1080×1920, 14.0 s, 0 streams de
áudio) + caso negativo de guardrails ("24h", "agenda sempre cheia") + projeto
nativo allowlistado, alteração de hash e referência remota bloqueadas.
# Auditoria de pipeline HyperFrames e onboarding reproduzível — N-003 CP-03/CP-05

Data: 2026-12-02. Branch: `codex/n003-operational-readiness` (empilhada sobre a base da
PR #40). Método: execuções reais do motor nesta estação (Windows), sem API paga, sem rede e
sem publicação. Nada aqui é inferido de leitura de código: cada afirmação tem um comando, um
arquivo de evidência ou uma medição por `ffprobe`.

## 1. O que passou

| Verificação | Resultado medido | Evidência |
| --- | --- | --- |
| Prontidão do ambiente (`check_readiness`) | `ready=True`, `frontendBuild.ok=True` (manifesto Vite presente) | console, 02/12 01:2x |
| Quadro estático F10 (HF-001) | PNG 1080×1920, 52.456 bytes, SHA-256 `2d30f9be6571f569…` | `.workspace/logs/n003/CP03-still-F10.png` |
| Mesmo quadro **sem** `PUPPETEER_EXECUTABLE_PATH` | renderizou igual; `PUPPETEER_CACHE_DIR` apontado para dentro da raiz permaneceu vazio (nenhum download) | `.workspace/logs/n003/CP-03-hf-still-noenv.log` |
| MP4 de rascunho (HF-001, `--quality draft`) | H.264 1080×1920, 4,000 s, 120 quadros, 135.260 bytes, SHA-256 `56f38c7c19275284…` | `.workspace/logs/n003/CP03-draft.mp4`, log `CP-03-hf-mp4.log` |
| Duração | `durationSeconds=4` contra `expectedDurationSeconds=4` (sem deriva) | JSON do adaptador |
| Faixas | `audioStreams=0`, `videoStreams=1`; confirmado de forma independente por `ffprobe` (um único stream, `codec_type=video`) | log + ffprobe |
| Narração separada | `narracao.txt` no workdir, com cabeçalho "Modo VIDEO CLEAN: este texto NÃO está no vídeo" e linhas `[0.0s - 4.0s] …` | workdir `hf001/marca-salao-motion-demo/instagram-reels-video/` |
| Fila real (SQLite) | um item completou de verdade dentro do gate de navegador: `item-fbbeee9d20` `queued → running → completed` | `CP-04-gate-run2.log` |

A política MKT-VIDEO-002 (VIDEO CLEAN) está satisfeita pelo próprio motor na estação: vídeo
mudo, narração em texto separado, sem legenda queimada. Isso foi medido, não presumido.

O adaptador também **não** precisou de variável de ambiente de navegador nesta máquina — a
hipótese inicial de que o `postinstall` bloqueado do Puppeteer travaria o render foi refutada
por execução. Continua sendo hipótese não testada para uma máquina sem Chrome instalado.

## 2. Bloqueio real de onboarding: a mídia dos exemplos não está no Git

Os seis pedidos de exemplo versionados referenciam mídia dentro de `.workspace/tmp/`, que é
local por desenho e nunca sincroniza entre estações (AGENTS.md, "Estrutura autorizada"):

| Arquivo versionado | Caminho declarado em `media[].path` |
| --- | --- |
| `tools/produce/examples/marca-salao-motion.video-request.json` | `.workspace/tmp/motion-demo/assets/marca-salao/agenda.png` |
| `tools/produce/examples/multitrack-hub-motion.video-request.json` | `.workspace/tmp/motion-demo/assets/multitrack-hub/agenda.png` |
| `tools/produce/examples/marca-salao-social-reel.video-request.json` | `.workspace/tmp/produce-video-demo/assets/marca-salao/{tela-abertura,tela-demo}.png` |
| `tools/produce/examples/multitrack-hub-social-reel.video-request.json` | `.workspace/tmp/produce-video-demo/assets/multitrack-hub/{tela-abertura,tela-demo}.png` |
| `tools/produce/examples/marca-salao-ns-001-p001.video-request.json` | `.workspace/tmp/ns-001-p001/assets/cena-0{1..7}-*.png` |
| `tools/produce/examples/marca-salao-ns-002-p001.video-request.json` | `.workspace/tmp/ns-002-p001/assets/cena-0{1..6}-*.png` |

Medido em clone de trabalho sem esses arquivos:

- motor HyperFrames: `failureCode: ASSET_MISSING`, detalhe
  `.workspace/tmp/motion-demo/assets/marca-salao/agenda.png` (`CP-03-hf-still.log`);
- ponto de entrada único `produce_video.py`: status `partial`,
  `error: "asset nao encontrado: .workspace/tmp/motion-demo/assets/multitrack-hub/agenda.png"`,
  código de saída **1** (`CP-05-produce-missing-asset.json`).

Ou seja: em uma estação nova, nenhum exemplo do Studio produz vídeo. O repositório tem 308
arquivos de mídia versionados (`git ls-files`), inclusive artes do Marca Salão em
`marcas/marcasalao/posts/**`, mas nenhum exemplo aponta para eles.

## 3. O gate de exemplos dá verde falso

`tools/video_studio.py:740-745` verifica os exemplos chamando `campaign_proof.cmd_prepare`, e
`cmd_prepare` **sintetiza** a mídia que falta: a docstring em `tools/campaign_proof.py:338` é
"Prepara mídia sintética em `media[].path` preservando arquivos reais de operador", e o ramo
`else` chama `write_scene_png(...)` para cada mídia ausente.

Consequência medida: os três pedidos testados retornaram `ok=True` no prepare (e a barra de
prontidão do Studio diz "Ambiente pronto") no mesmo instante em que o caminho de produção
falha por mídia ausente. O prepare inclusive criou os arquivos que faltavam —
`.workspace/tmp/produce-video-demo/assets/marca-salao/*.png` apareceram com hora desta
auditoria. Um verificador que **conserta** o estado que deveria atestar não pode ser usado
como prova de que o estado está bom.

## 4. Classificação da falha é desigual entre motores

O adaptador HyperFrames devolve `failureCode: ASSET_MISSING`. O mesmo erro pelo
`produce_video.py` vem como texto livre em `profiles[].error`, com `failureCode: null` e
`errors: []`. Não há código de falha legível por máquina para "mídia ausente" no caminho
principal, o que impede fila, UI e CI de tratarem o caso como categoria em vez de string.

## 5. Ambiente desta estação (fatos, não recomendações)

- Python 3.15.2 ativo; os workflows de CI declaram 3.12 (advisory já reportado pelo readiness).
- Node v26.13.1, fora do `engines` declarado em `orchestration/temporal`, `platform` e
  `tools/studio/frontend` (`>=22.12.0 <25.0.0`) — advisory listado no resumo do readiness.
- FFmpeg portátil em `.workspace/tools/ffmpeg` (usado nos renders via `PATH`).
- Navegador para o HyperFrames resolvido sem download; nada foi escrito fora de `<RAIZ>`.

## 6. Decisões que ficam com o titular (nada foi executado aqui)

1. **Onde vive a mídia dos exemplos** — três caminhos mutuamente exclusivos: (a) versionar a
   mídia de exemplo em `marcas/<tenant>/media/exemplos/` (adiciona binários ao Git);
   (b) mover as referências para mídia já versionada; (c) manter `.workspace/tmp/` e declarar
   os exemplos como não reproduzíveis fora da estação de origem. É escolha com efeito em
   tamanho de repositório e em expectativa de onboarding; não é correção técnica isolada.
2. **O gate de exemplos deve parar de sintetizar** — separar "preparar mídia" de "verificar
   pedido", ou adicionar um modo de verificação que não escreve. Muda comportamento do
   `campaign_proof` usado por outras provas.
3. **Código de falha para mídia ausente no `produce_video.py`** — padronizar com o HF.
4. Node fora do `engines`: alinhar o range ou a estação, decisão de ambiente.

## 7. Limites desta auditoria

Um único pedido de exemplo, `--quality draft`, um perfil (`instagram-reels-video`), 4 segundos.
Não foi renderizado em qualidade de entrega, nem carrossel, nem o caminho legado com legendas
queimadas, nem a comparação clean × legado (coberta por testes próprios). A ausência de mídia
foi reproduzida removendo um arquivo sintético desta estação, não por um clone limpo real —
a afirmação "em outra estação falha" decorre de o caminho estar fora do Git, o que é verificável
em `git ls-files`.

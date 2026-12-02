# NS-001 v2.9.1 — homologação do refinamento visual

Rodada de 02/12/2026. Escopo: **somente composição visual** da NS-001. Nada de motor, contratos, Platform, Studio, HyperFrames, workflows, `main` ou N-003 foi alterado. Nada foi publicado, agendado ou mesclado.

**Base:** `4482124` (v2.9, PR #44) · **Branch:** `codex/ns001-v291-visual-refinement` · **Worktree:** `<RAIZ>/.workspace/worktrees/ns001-v291`

---

## A — Estado Git

- `HEAD` desta branch = `4482124` + `7fca49b` (peça e docs) + `7375787` (registro da mensagem do `gh`). `main` não foi tocada; o checkout principal segue com suas alterações pré-existentes.
- `git diff 4482124 HEAD -- platform tools renderers contracts` = vazio: nenhum byte de motor, ferramenta, renderer ou contrato mudou. Os 7 arquivos tocados são dados editoriais e documentação.
- Arquivos versionáveis desta rodada:
  - `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v291/campanha-v291.editorial.json`
  - `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v291/pedido-editorial-v291.video-request.json`
  - `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v291/fontes/CAP-06-endcard-v291.png`
  - `04-legendas/ns001_roteiro_001_v291_narracao.txt`
  - `docs/homologacao/n004/NS001-HOMOLOGACAO-V291.md`, `PR-BODY-V291.md`, linha no `README.md` da pasta
- Nenhum `.mp4` entra no Git (`git ls-files '*.mp4'` = 0).
- PR Draft **não criada**: o `gh` portátil está sem autenticação (`To get started with GitHub CLI, please run: gh auth login`). O push da branch foi feito; a PR depende de sessão autenticada nesta estação. URL de comparação pronta:
  `https://github.com/Jonatasbottaro/marcasalao-marketing/compare/codex/ns001-v29-controlled-production...codex/ns001-v291-visual-refinement?expand=1`

## B — Diagnóstico HyperFrames (Etapa 3 do pedido)

Busca com `rg -i hyperframes` em `tools/render_local.py`, `tools/build_video.py`, `tools/produce_video.py` e `tools/render_pipeline.py`: **zero ocorrências**. O HyperFrames vive em `renderers/hyperframes/**` (adapter, `compose.mjs`, `scripts/hf*.sh`) e é um caminho de produção separado, que a NS-001 não usa.

O motor real da NS-001 é:

1. `campanha-v291.editorial.json` → `tools/editorial_compose.py` compõe as mídias de cena (recorte de evidência, tipografia, drift, fades);
2. `pedido-editorial-v291.video-request.json` → `tools/produce_video.py --clean` → bridge Node (`tools/render_bridge.mjs` → `platform/dist/src/*`) → `render_local.py`/`build_video.py` → FFmpeg.

Consequência para o relatório: o movimento que aparece na peça **não é HyperFrames**. Ele vem de (a) `drift` de 8 px (6 px na cena 2) aplicado ao recorte de prova em `editorial_compose.py`, (b) fade de 0,35 s por elemento (`ELEMENT_FADE_S`), (c) fade de borda de 0,25 s por cena (`EDGE_FADE_S`) e (d) fade final de 0,5 s em `render_local.py` (`FADE_OUT_SECONDS`). `motionIntent` continua `"none"` nas quatro cenas: o campo é descritivo e não executa movimento.

## C — Cena 1 (abertura + detalhe)

O problema apontado era abertura pouco impactante, captura pequena e espaço vazio. A v2.9 abria com a barra de filtros (quase toda branca). A v2.9.1 abre com **dois atendimentos reais** — 16:30 Coloração Completa e 09:00 Mechas e Iluminação — que é o que comunica "agenda organizada" sem texto abstrato.

- Título **"Agenda organizada"**, 84 px, `y 400`; largura estimada 885 px (≤ 904 do recorte útil de Shorts).
- Prova `agenda-semana` (região nova em CAP-02: `77,350,400,193`) escalada para 900 px → 900×442, `x 90..990`, `y 577..1019`. Os chips de status ficam fora do recorte (começam em x≈488), então **não há "A pagar" nem "Pago"**.
- Microcopy 28 px em `y 1075`.
- Parte 2 (detalhe): cartão confirmado 900×218 em `y 372`; **"09:00" a 200 px** em `y 660`; serviço 64 px em `y 885`; chip "Confirmado" 58 px (superfície funcional do app) em `y 1005`; microcopy 28 px em `y 1150`.
- Transição entre as duas partes: **sem sobreposição** (`endMs 2500` / `startMs 2500`) → fade-out de 0,35 s, fade-in de 0,35 s.

Recorte descartado: o recorte "interior" do cartão (`x 90, w 380`) **cortava letras** ("09:00 - 12:30" e "Cliente não identificado" apareciam truncados) porque o texto começa em x≈87. Voltou-se ao recorte com borda esquerda (`x 77, w 400`).

## D — Cena 2 (status)

Dois estados reais, como a decisão humana exige: **Confirmado** e **Concluído**. O defeito da v2.9 era o quadro vazio de ~0,7 s entre um estado e outro.

- Os dois estados usam **a mesma geometria**: prova 900×216 em `y 394`; status 132 px em `y 690`; serviço 60 px em `y 910`; hora 44 px em `y 1010`; microcopy 28 px em `y 1130`.
- A distinção vem da cor funcional do app (Confirmado azul, Concluído verde) e do conteúdo do cartão — não de layout diferente, que faria a peça "pular".
- Troca em 3,1 s, também **sem sobreposição**: fade-out/fade-in. A tentativa de sobrepor as partes (700 ms e depois 350 ms) foi testada em quadro e **reprovou**: as duas diagramações apareciam simultaneamente, texto sobre texto. Sobreposição de layouts diferentes só produz dupla exposição; o fade limpo é a transição correta neste motor.

## E — Cena 3 (filtro)

- Título "Filtre por profissional" 60 px em `y 470` (era 62 em `y 500`).
- Prova `filtros-agenda` (83,930,890,280 em CAP-03) 900×292 em `y 562`, sem o cabeçalho "Studio Bella".
- "Mariana Silva" 92 px em `y 900` — antes 88 px, praticamente do mesmo tamanho do título, o que invertia a hierarquia. Agora o título é rótulo e o nome é o desfecho.
- Microcopy 28 px em `y 1075`.

## F — Cena 4 (endcard)

- Arte nova `CAP-06-endcard-v291.png`, derivada da v2.9: mesmo tile, monograma, sombra e tipografia serifada; só escala e posição mudaram. Tile de 440 → 509 px (+15,7%) e CTA ampliada 1,08×, colados sobre fundo menta — nenhum pixel redesenhado.
- Entra como `brand-endcard` em `mode: approved-art` (1080×1920 exatos).
- Fade final de 0,5 s mantido, sem tocar em `compile-video-request.ts` nem em `render_local.py`.

## G — Motion

| Elemento | Valor | Origem |
| --- | --- | --- |
| Drift do recorte | 8 px (6 px na cena 2) | `editorial_compose.py` |
| Fade por elemento | 0,35 s | `ELEMENT_FADE_S` |
| Fade de borda por cena | 0,25 s | `EDGE_FADE_S` |
| Fade final | 0,5 s | `render_local.py` |
| Zoom, parallax, órbita | nenhum | — |

Sem sobreposição de partes em nenhuma cena: todas as transições são fade sobre o fundo menta. É o mesmo idioma que o vídeo já usava entre cenas, agora também dentro das cenas 1 e 2.

## H — Tipografia

Arial bold (fonte do sistema já usada pelo motor). Escala final: 200 (horário), 132 (status), 92 (nome), 84 (título da cena 1), 64 (serviço), 60 (título da cena 3 e serviço da cena 2), 58 (chip), 44 (hora), 28 (microcopy).

Largura de texto estimada pelo motor: `int(size * 0,62 * len)`, centralizada em `x = (1080 - w) // 2`. Os maiores casos medidos: "Agenda organizada" 885 px a 84, "Filtre por profissional" 818 px a 60, "Confirmado" 818 px a 132, "Mechas e Iluminação" 794 px a 64, "Mariana Silva" 741 px a 92 e "09:00" 620 px a 200. Todos abaixo de 904 px.

## I — Identidade

Petróleo `#025C5D`, menta `#EDFCF7`, texto `#1F2A33`, muted `#5A6B72`; cores funcionais de status vindas do tenant. Nenhuma borda falsa dentro da captura, nenhum chip desenhado à mão — o chip "Confirmado" usa a superfície funcional do app. Nenhum elemento financeiro, nenhum estado inventado.

## J — Master

| Propriedade | Valor |
| --- | --- |
| Arquivo | `NS-001-Marca-Salao-v2.9.1-instagram.mp4` (idêntico nos 3 perfis) |
| Bytes | 348.459 |
| SHA-256 | `7cbe5c062a549e2b89b1daafef11a129acb80c750cad2d4210ba4230dc4fdb01` |
| Duração | 22,000 s (660 quadros) |
| Vídeo | 1080×1920, 30/1, h264, yuv420p |
| Áudio | **0 faixas** |
| Reprodutibilidade | 12 cópias idênticas em 4 produções independentes (a última a partir dos JSON já normalizados em LF) |

Comparação com a v2.9: `c2230a68affed5a529d284708166dab742fd5181d1fe9d4587a9bb1009376893`, 297.105 B. O master da v2.9.1 tem hash próprio — são arquivos diferentes, como esperado.

## K — QA

- `ffprobe`: 1 stream de vídeo, **0 streams de áudio**; 22,000 s; 660 quadros; 1080×1920; 30/1; yuv420p.
- Áreas seguras: 0 violações nos três perfis (`instagram-reels-video` e `facebook-reels-video` 64..1014 × 268..1247; `youtube-shorts` 64..992 × 230..1439).
- Guardrails do tenant: 18 textos de tela e fala validados com `validate_text_against_guardrails` → **0 violações**.
- Testes: `python -m unittest discover -s tools/tests -p 'test_editorial_compose*.py'` → **26 testes OK** (inclui render e reprodutibilidade).
- Fade final conferido em quadro (21,85 s).
- `git diff --check` sem erros de espaço em branco.

## L — Comparação v2.9 × v2.9.1

Quadros lado a lado em `<RAIZ>/.workspace/tmp/ns001-marca-salao-v291/qc/compare/` (1,5 s · 4,5 s · 8,5 s · 10,6 s · 14,0 s · 19,0 s).

| Cena | v2.9 | v2.9.1 | Ganho |
| --- | --- | --- | --- |
| 1 | Título "A agenda da semana" + barra de filtros quase vazia | Título 84 px + dois atendimentos reais, depois detalhe do cartão com "09:00" a 200 px | Abertura concreta; captura com presença real |
| 2 | Dois estados em layout diferente, com quadro vazio na troca | Dois estados na mesma geometria, troca em fade limpo | Some o quadro vazio e o "pulo" de layout |
| 3 | Nome 88 px ≈ título 62 px | Título 60 px, nome 92 px | Hierarquia legível em celular |
| 4 | Tile 440 px | Tile 509 px, CTA 1,08× | Mais presença sem redesenhar a arte |

## M — Pendências

- **D-N1** (aprovação do corte), **D-N2** (destino/CTA — `/conheca-a-agenda` segue 404), **D-N5**, **D-N6**, **D-N7**: abertas, herdadas da N-004. Esta rodada não decide nenhuma delas.
- **PR Draft** não criada por falta de sessão GitHub nesta estação.
- **Mídia não versionada por política:** o master existe só em `.workspace/` desta estação.
- **OCR pt-BR** indisponível: a transcrição dos quadros foi feita por inspeção visual.
- O fade final vai para preto, comportamento herdado do motor e aprovado na v2.9; não foi alterado.

## N — Handoff

- Raiz usada: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Auxiliares desta rodada: `.workspace/worktrees/ns001-v291` (worktree, mantida para revisão), `.workspace/tmp/ns001-marca-salao-v291/{media,entrega,qc}`, `.workspace/tmp/n004/gen_v291.py` (gerador do manifesto, fora do Git).
- Arquivos permanentes: os 7 listados em §A, commitados e enviados em `codex/ns001-v291-visual-refinement` (`7fca49b`, `7375787`).
- Master entregue ao titular: `NS-001-Marca-Salao-v2.9.1-{instagram,facebook,youtube}.mp4` em `.workspace/tmp/ns001-marca-salao-v291/entrega/` (3 cópias do mesmo arquivo, `7cbe5c06…4fdb01`).
- Quadros de QC e comparação: `.workspace/tmp/ns001-marca-salao-v291/qc/{frames,compare}` — só em `.workspace/`, fora do Git.
- Temporários removidos: `repro2/`, `repro3/`, `entrega-lf/`, `media-lf/`, `teste/` e os JSON de teste do gerador. `git status --short` ficou vazio.
- Nenhuma ferramenta portátil nova; FFmpeg/FFprobe do próprio `.workspace/tools/ffmpeg`.
- Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

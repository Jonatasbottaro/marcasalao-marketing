---
name: campaign-factory
description: "Conduz a produção técnica de campanhas Marca Salão com HyperFrames, do VideoRequest à entrega VIDEO CLEAN verificada. Use para reels, shorts e campanhas novas com gates de marca, motion e mídia."
---

# Campaign Factory

## Overview

Orquestre a produção sem confundir validação técnica com aprovação humana. Uma campanha nova usa o caminho VideoRequest/Video Studio e entrega VIDEO CLEAN.

## Pipeline

1. **Brief** — produza `video-request.json` com cenas, duração, mídia, textos editoriais e narração externa.
2. **Direção** — use `creative-director` e registre `direcao-de-cenas.md`.
3. **Storyboard** — use `storyboard-motion-director` para gerar o `beatPlan` contínuo.
4. **Composição** — monte a composição hospedeira e os componentes registry autorizados.
5. **Conformidade** — execute `brand-visual-compliance`, `hyperframes lint` e `hyperframes check`.
6. **Motion** — execute `motion-quality-reviewer` sobre os sidecars e a timeline.
7. **Render** — use o wrapper local do HyperFrames e exporte somente vídeo com `-an`.
8. **Entrega** — coloque o MP4 em `deliverables/`, as provas PNG no diretório acordado e a narração PT-BR em `04-legendas/`.

## Comandos

Render pelo adaptador versionado:

```bash
python tools/render_hyperframes.py --input <video-request.json> \
  --profile <perfil> --tenant marca-salao --out <video.mp4>
```

Verificação final:

```bash
python .agents/skills/campaign-factory/scripts/verify-delivery.py \
  --delivery-dir <diretorio-entrega> \
  --expected-duration <segundos> --width 1080 --height 1920 --fps 30 \
  [--video <mp4>] [--ffprobe <binario>] [--json]
```

O verificador exige MP4 inspecionado por `ffprobe`, geometria/fps/duração esperados, zero áudio, PNGs íntegros e TXT de narração não vazio. Sem `ffprobe` disponível, o gate falha explicitamente.

## VIDEO CLEAN

- Zero faixas de áudio, música, narração ou efeitos sonoros no MP4.
- Sem legendas narrativas queimadas e sem arquivo de legenda temporizada como condição de entrega.
- Narração PT-BR separada em TXT, organizada por cena e tempos.
- Textos gráficos editoriais permanecem na composição.

## Gates e limites

Todos os gates técnicos precisam passar. A inspeção de arquivos não detecta sozinha legendas queimadas, crop, contraste ou qualidade estética: exija revisão visual humana. Aprovação comercial e autorização de publicação são registros independentes; nunca as infira de um teste verde.

## Resources

- `scripts/verify-delivery.py` — inspeção técnica da entrega, stdlib, sem PIL.
- `references/pipeline-recipes.md` — sequência e artefatos por formato.

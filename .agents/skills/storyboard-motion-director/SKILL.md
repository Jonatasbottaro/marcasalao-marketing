---
name: storyboard-motion-director
description: "Converte VideoRequest em beatPlan contínuo com timing, intenção de movimento e variáveis de cena. Use para planejar storyboards HyperFrames e preparar mídia, narração e componentes."
---

# Storyboard & Motion Director

## Overview

Traduza o `video-request.json` em um plano técnico determinístico. O plano organiza execução; não aprova briefing, roteiro, arte ou publicação.

## Entrada

Cada cena precisa de `id`, `durationMs`, `mediaId`, `caption` e `narration`. Use `title`, `narrativeFunction`, `motionIntent` e `variables` quando disponíveis. IDs são kebab-case e as durações são inteiros positivos em milissegundos.

## Geração

```bash
python .agents/skills/storyboard-motion-director/scripts/beat-plan-gen.py \
  --input <video-request.json> --output <storyboard.json> \
  [--narration-txt <04-legendas/narracao.txt>] [--json]
```

A saída contém `beatPlan` com:

- `beatId`, `sceneId`, `compositionId` e `order`;
- `startMs`, `durationMs`, `endMs`, `startSec` e `endSec`;
- `narrativeFunction`, `motionIntent`, `component` e `transition`;
- `variables` com mídia e textos gráficos editoriais;
- `narration` como texto externo, nunca como instrução de queima no vídeo.

O início é zero e cada beat começa no término do anterior. Com `--narration-txt`, o script também grava o roteiro PT-BR separado, por cena e tempos.

## Motion Intent → Componente

| Intenção | Componente sugerido | Nota |
|---|---|---|
| `none` | composição editorial estática | Sem movimento de câmera |
| `slow-zoom` | `camera-dolly-zoom` | Escala contínua e seek-safe |
| `push-in` | `push-in` | Aproximação pontual |
| `match-cut` | `match-cut` | Continuidade visual |
| `typewriter` | `typewriter` | Revelação tipográfica |
| `fade` | `transitions-dissolve` | Crossfade |
| `slide` | `transitions-push` | Deslocamento direcional |
| `mask-reveal` | `lt-mask-reveal` | Revelação por máscara |

O VideoRequest v1 aceita apenas `none` e `slow-zoom`; intenções adicionais exigem evolução explícita do contrato.

## VIDEO CLEAN

Planeje MP4 sem áudio e sem legendas narrativas queimadas. Não reserve faixa de legenda por padrão. Preserve títulos, chips e CTA como textos gráficos editoriais; mantenha a narração em TXT separado.

## Limites

Confirme snapshots, legibilidade, áreas seguras e motion com revisão humana. Um plano gerado permanece `draft` e não representa aprovação visual ou comercial.

## Resources

- `scripts/beat-plan-gen.py` — conversão validada para `beatPlan`, stdlib.
- `references/motion-intent-map.md` — mapa de intenção, componente e risco.

# Campanhas — Tenant Multitrack Hub

Configurações de campanhas do nicho **Multitrack Hub** (`multitrack-hub`), no preset `shorts-completo` (1080×1920 @ 30 fps, com faixa de áudio AAC quando `allowAudioTrack: true`).

- Brand kit: [`../brand-kit.json`](../brand-kit.json)
- Guardrails: [`../guardrails.json`](../guardrails.json)
- Fixture editorial: [`../fixtures/fixture-editorial-multitrack-hub.json`](../fixtures/fixture-editorial-multitrack-hub.json)
- Destino oficial: `https://multitrackhub.com.br` (rateios: `https://multitrackhub.com.br/rateios`)

## Campanhas

| Slug | Foco | Cenas | Duração |
| --- | --- | --- | --- |
| `camp-shorts-completo-multitrack-001` | Visão geral: catálogo, métricas, stems e rateios | 5 | 30,0 s |
| `camp-multitrack-hub-002` | Sessões e stems por projeto; entregas WAV 48 kHz/24 bits e rateios em `/rateios` | 5 | 30,0 s |
| `camp-shorts-rateios-002` | Organização de **rateios** de multitracks (cotas, faixas, vagas) | 5 | 30,0 s |
| `camp-shorts-stems-workflow-003` | Organização de **stems** Click/Guide/Banda e ordem de trabalho | 5 | 30,0 s |

Índice conferido contra os quatro JSONs desta pasta em 22/12/2026 (AUD-01.1).

## Renderização com áudio

> **Nota AUD-01.1 (22/12/2026):** esta seção registra o pipeline legado do tenant e não é
> instrução vigente para novas produções. Para novas campanhas prevalece VIDEO CLEAN
> ([MKT-VIDEO-002](../../../docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md)):
> sem áudio, sem legenda narrativa queimada e sem SRT por padrão, salvo pedido expresso do
> titular. O pipeline abaixo permanece documentado para compatibilidade com as campanhas
> antigas.

As campanhas `multitrack-hub` permitem faixa de áudio (`allowAudioTrack: true`). A trilha `.wav` é gerada por `tools/audio_tts.py` e injetada via `--audio` do `tools/preset_runner.py`:

```text
python tools/audio_tts.py --tenant multitrack-hub \
  --output .workspace/tmp/audio-mth/bed-30s.wav --duration 30 --mode ambient-bed

python tools/preset_runner.py --tenant multitrack-hub \
  --config tenants/multitrack-hub/campaigns/camp-shorts-rateios-002.json \
  --output-dir 02-reels-shorts/deliveries/multitrack-hub/camp-shorts-rateios-002 \
  --audio .workspace/tmp/audio-mth/bed-30s.wav
```
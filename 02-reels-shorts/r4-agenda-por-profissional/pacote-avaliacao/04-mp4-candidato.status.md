# 04 · MP4 candidato — status

Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA. Aberto 05/12/2026 como PENDENTE; primeira peça em 06/12/2026 06:47 (Fila); **segunda peça em 06/12/2026 07:01 (motor HyperFrames)** — e é esta a peça para a sua revisão.

## Estado: EXISTE — dois candidatos, e o do motor substitui o da Fila

| | Candidato A · Fila | **Candidato B · motor HyperFrames** |
| --- | --- | --- |
| Quando | 06/12/2026 06:47 | **06/12/2026 07:01** |
| Como | "Renderizar na Fila" → `local-pipeline-render` | caminho do botão **"Exportar"** → `hyperframes` 0.9.103 |
| O que é | concat FFmpeg das mídias + título de cada cena | a composição real do Studio (cenas, camadas, textos, revelações) |
| Duração do render | 9 s | 103 s |
| Bytes | 497.645 | **1.549.129** |
| SHA-256 | `185524eca00eb6da55367e5283d0778fa4f83f7c6f1b5ec7b745b4f57ef0a2b5` | `0c1518fd347c43b3669cdf04d42ef684ee84341db86f268b0bb2547eeefab60d` |
| Pasta | `.workspace/studio/works/r4-agenda-por-profissional/deliveries/video/instagram-reels-video/` | `.workspace/studio/works/r4-agenda-por-profissional/deliveries/hyperframes/instagram-reels-video/` |
| Prova persistida | `delivery-manifest.json` (`attemptId` `att-b5caf92ed17c`, `batch-92bf948f15`, `item-ac444bf48b`) | `.workspace/studio/export-status/21113ce31a102ea9.json` (`jobId` `0fffa766412e`, `returncode` 0) |
| Nome do arquivo | `execution-v1-db8a853c…-primary-output.mp4` | `execution-v1-db8a853c…-primary-output.mp4` (mesmo `packageId`, diretórios diferentes) |
| Serve para | material de reprodutibilidade e plano B | **revisão visual e decisão comercial** |

Os dois arquivos ficam em `.workspace/` e **não sincronizam por Git**; a evidência visual versionada está em [`quadros-amostra/`](quadros-amostra/) (candidato A) e [`quadros-amostra/hyperframes/`](quadros-amostra/hyperframes/) (candidato B).

## Geometria, fps e faixas de áudio — medidos por ffprobe próprio nos dois

Medição independente dos arquivos (não a transcrição dos manifestos), com o FFmpeg embutido do projeto (`.workspace/tools/ffmpeg/ffprobe.exe` na raiz principal):

| Critério da missão | Candidato A | Candidato B |
| --- | --- | --- |
| 1080×1920 (9:16) | ok | **ok** |
| 30 fps | `30/1`, 750 frames | `30/1`, 750 frames |
| duração ≈ 25 s | `25.000000` | `25.000000` |
| codec H.264 | `h264` High, `yuv420p` | `h264` Constrained Baseline, `yuv420p` |
| **zero faixas de áudio** | 1 vídeo / 0 áudio | **1 vídeo / 0 áudio** |
| íntegro / rastreável | SHA-256 = manifesto | SHA-256 = export-status |

Nenhum áudio gerado, nenhum `.srt`, nenhuma legenda narrativa queimada — VIDEO CLEAN cumprido nos dois. O perfil de codificação diferente (High vs Constrained Baseline) é do motor de render, não da peça.

## O que o candidato B mostra (quadros conferidos)

| Tempo | Cena | Quadro | Conteúdo |
| --- | --- | --- | --- |
| 2 s | 1 · hook | [`c1-hook-2s.png`](quadros-amostra/hyperframes/c1-hook-2s.png) | cabeçalho `MARCA SALAO` + badge `AGENDAMENTO ONLINE`, headline "Cada profissional, sua semana", subline "A agenda do salão organizada por quem atende" |
| 8 s | 2 · filtro | [`c2-filtro-profissional-8s.png`](quadros-amostra/hyperframes/c2-filtro-profissional-8s.png) | agenda real "Studio Bella – Demonstração", período 23–29 Nov 2026, profissional selecionado, headline + subline "Ambiente de demonstração — Studio Bella" |
| 13 s | 3 · recortes | [`c3-recortes-13s.png`](quadros-amostra/hyperframes/c3-recortes-13s.png) | busca + "Todos os profissionais" + "Todos status" + "Semana De 23/11 A 29/11", headline + subline "Três recortes para achar o atendimento" |
| 16,5 s | 4 · cartões | [`c4-cartoes-confirmado-16-5s.png`](quadros-amostra/hyperframes/c4-cartoes-confirmado-16-5s.png) | placa **Confirmado** em verde + "09:00 - 12:30 · Mech… e Iluminação" + microcopy "Ambiente de demonstração" |
| 18 s | 4 · cartões | [`c4-cartoes-crossfade-18s.png`](quadros-amostra/hyperframes/c4-cartoes-crossfade-18s.png) | meio do esvanecido entre as duas placas (aparência escurecida — é transição, não defeito) |
| 19,5 s | 4 · cartões | [`c4-cartoes-concluido-19-5s.png`](quadros-amostra/hyperframes/c4-cartoes-concluido-19-5s.png) | placa **Concluído** + "16:30 - 19:00 · Coloração Completa" + "Ambiente de demonstração" |
| 23 s | 5 · CTA | [`c5-cta-23s.png`](quadros-amostra/hyperframes/c5-cta-23s.png) | "Conheça o Marca Salão" + subline **`marcasalao.com.br`** |

## Critérios de aceitação — resultado no candidato B

| Critério | Estado |
| --- | --- |
| ffprobe: 1080×1920, 30 fps, ≈25 s, H.264, zero faixas de áudio | **atendido** |
| Legibilidade dos textos gráficos em todas as cenas | **atendido** (a cena 4 só parece escura no frame de 18 s, que é o meio de um esvanecido) |
| Placas de status na cena 4 | **atendido** — Confirmado (16,5 s) e Concluído (19,5 s) |
| Cabeçalho de marca e sublines | **atendido** |
| Domínio no CTA | **atendido** (`marcasalao.com.br` na cena 5) |
| Nenhum claim proibido visível | **atendido** nos 7 quadros |
| Ambiente de demonstração identificado | **atendido** — texto "Ambiente de demonstração" na cena 4 e "Studio Bella – Demonstração" na cena 2 |
| Conferência visual humana | **pendente — é a sua decisão** |

## Ressalvas que permanecem

1. **F-P1, F-P2 e F-P3 agora são visíveis na peça real.** O sino de notificações aparece no topo da cena 2, o nome fictício "Mariana Silva" aparece como profissional na cena 2, e "Cliente não identificado" aparece nos cartões das cenas 3 e 4. No candidato A esses textos quase não se liam; no B, lê-se. São decisões suas, não defeitos técnicos.
2. **F-B1** segue valendo: os recortes mantêm a coluna de chips de pagamento fora do quadro.
3. **Cenas 1 e 5 são cartões de marca em tela cheia** — a mídia de prova dessas cenas não aparece no vídeo (comportamento do gerador, já registrado no roteiro).
4. **Amostragem**: os quadros são fotogramas em tempos fixos; a fluidez dos esvanecidos só se julga assistindo ao arquivo.

## Por que o bloqueio de 05/12 não voltou

A tentativa de 06/12 07:01 passou com `returncode` 0 e sem cache de verificação emprestado (`.hyperframes/cache/check.json` não existia antes nem depois). Isso **não** estabelece a causa-raiz do abort de 05/12 nem prova que ela foi corrigida — apenas que não se reproduziu nesta execução. O registro completo, com as 10 hipóteses refutadas e esta evidência, está na §6 de [14-anexo-fluxo-studio-e-bloqueio-render.md](14-anexo-fluxo-studio-e-bloqueio-render.md).

## Registro no checklist

Itens 2, 3, 5 e 7 e o parecer de [12-checklist-aprovacao-humana.md](12-checklist-aprovacao-humana.md) refletem o candidato B.

# 04 · MP4 candidato — status

Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA. Aberto em 05/12/2026 como PENDENTE; **atualizado em 06/12/2026** após o render.

## Estado: EXISTE — candidato renderizado, com ressalvas visuais

O MP4 foi produzido às **06:47 (local) de 06/12/2026** pela **Fila do Video Studio** (via "Renderizar na Fila"), não pelo botão "Exportar". Ele cumpre todos os critérios técnicos de geometria, fps e ausência de áudio; a inspeção de quadro encontrou quatro diferenças em relação ao roteiro aprovado, listadas abaixo. O candidato é, portanto, **aceitável como material de revisão** e **não** é peça aprovada: a conferência visual é do titular.

## O arquivo

| Campo | Valor |
| --- | --- |
| Caminho (relativo à raiz da worktree R4) | `.workspace/studio/works/r4-agenda-por-profissional/deliveries/video/instagram-reels-video/execution-v1-db8a853c3dc4d25a9a9239e5415650bb3317121e920055bb695a761fb216842b-primary-output.mp4` |
| Bytes | 497.645 |
| SHA-256 | `185524eca00eb6da55367e5283d0778fa4f83f7c6f1b5ec7b745b4f57ef0a2b5` |
| Manifesto de entrega | `delivery-manifest.json` na mesma pasta (`attemptId` `att-b5caf92ed17c`, `batch-92bf948f15`, `item-ac444bf48b`, `idempotencyKey` `r4-render-2026-12-06`) |
| Sincronização | **Não sincroniza por Git** — vive em `.workspace/`. O MP4 não é versionado nesta branch (regra da missão; precedente `02-reels-shorts/deliveries/`). A evidência visual versionada são os 5 quadros em [`quadros-amostra/`](quadros-amostra/). |

## Geometria, fps e faixas de áudio — medidos por ffprobe próprio

Medição independente do arquivo (não a transcrição do manifesto), com o FFmpeg embutido do projeto (`.workspace/tools/ffmpeg/ffprobe.exe` na raiz principal):

| Critério da missão | Medido | Resultado |
| --- | --- | --- |
| 1080×1920 (9:16) | `width=1080`, `height=1920` | ok |
| 30 fps | `avg_frame_rate=30/1`, 750 frames lidos | ok |
| duração ≈ 25 s | `duration=25.000000` (750 ÷ 30 exato) | ok |
| codec H.264 | `codec_name=h264` (High), `pix_fmt=yuv420p` | ok |
| **zero faixas de áudio** (VIDEO CLEAN) | `nb_streams=1`; contagem de fluxos de áudio `0` | ok |
| íntegro / rastreável | SHA-256 do arquivo = SHA-256 registrado no manifesto | ok |

Nenhum áudio foi gerado, nenhum `.srt` foi criado, nenhuma legenda narrativa foi queimada — a política VIDEO CLEAN está satisfeita no arquivo.

## Proveniência do render: qual motor produziu

- O manifesto registra `"adapter": "local-pipeline-render"`: a Fila executa `tools/render_pipeline.py`, que concatena em FFmpeg as **mídias de cena já normalizadas** (correção F-P4) e aplica os overlays de texto do plano (`...-text-overlay-plan.json`, 5 entradas).
- **Não** é o motor de navegador HyperFrames. O bloqueio de Chrome documentado em 05/12 (`Target.setDiscoverTargets`, 10 hipóteses refutadas — [14-anexo-fluxo-studio-e-bloqueio-render.md](14-anexo-fluxo-studio-e-bloqueio-render.md)) **continua em pé** e não foi exercitado por esta via; a tentativa de 05/12 pelo botão "Exportar" falhou com `HF_CHECK_FAILED` (código 4) e não foi refeita.
- Consequência editorial: este MP4 é a peça montada pelo pipeline local, não a composição HTML do Studio. É por isso que os overlays ricos da composição (cabeçalho de marca, sublines, movimento) não aparecem no arquivo.

## O que o MP4 mostra (5 quadros conferidos)

| Tempo | Cena | Quadro | O que aparece |
| --- | --- | --- | --- |
| 2 s | 1 · hook | [`c1-hook-2s.png`](quadros-amostra/c1-hook-2s.png) | título "Cada profissional, sua semana" + grade da agenda |
| 8 s | 2 · filtro por profissional | [`c2-filtro-profissional-8s.png`](quadros-amostra/c2-filtro-profissional-8s.png) | título + agenda do profissional selecionado |
| 13 s | 3 · busca/profissional/status | [`c3-recortes-13s.png`](quadros-amostra/c3-recortes-13s.png) | título + painel de busca/filtros + cartão de horário |
| 18 s | 4 · cartões | [`c4-cartoes-18s.png`](quadros-amostra/c4-cartoes-18s.png) | título + campo escuro com dois cartões mínimos |
| 23 s | 5 · CTA | [`c5-cta-23s.png`](quadros-amostra/c5-cta-23s.png) | título "Conheça o Marca Salão" + grade |

Fundo escuro `#121620`, tipografia clara, textos gráficos preservados, sem legenda queimada — conforme o padrão.

## Ressalvas do candidato (4) — o que falta em relação ao roteiro aprovado

1. **Sem cabeçalho de marca.** O header `MARCA SALAO` + badge previsto na identidade do tenant não aparece em nenhum quadro. Afeta o item 2 do checklist ([12-checklist-aprovacao-humana.md](12-checklist-aprovacao-humana.md)).
2. **Sem sublines e sem domínio no CTA.** Cada cena tem apenas o título; a cena 5 não mostra `marcasalao.com.br`. Afeta o item 5 (CTA) e a leitura de destino no vídeo.
3. **Cena 4 ilegível.** Aos 18 s a área de conteúdo é um cartão escuro de poucas dezenas de pixels no canto, sem tipografia de status. O critério "placas de status na cena 4" está **reprovado neste candidato**. Nota útil: a decisão **F-P1** ("Cliente não identificado") **não se aplica a este MP4** — o cartão com esse texto aparece na cena 3; na cena 4 ele não é legível.
4. **Sem movimento.** Cortes secos entre cenas e um esvanecido no CTA; nenhuma das intenções de movimento do roteiro (push-in, match-cut) está no arquivo.

## Critérios de aceitação — resultado consolidado

| Critério | Estado |
| --- | --- |
| ffprobe: 1080×1920, 30 fps, ≈25 s, H.264, zero faixas de áudio | **atendido** (medido acima) |
| Legibilidade dos textos gráficos em todas as cenas | **parcial** — cena 4 reprovada |
| Placas de status na cena 4 | **reprovado neste candidato** |
| Nenhum claim proibido visível | **atendido** nos 5 quadros |
| Ambiente de demonstração identificado | **atendido** na cena 3 ("Cliente não identificado"); na cena 4 não é legível |
| Conferência visual humana | **pendente** — é a decisão do titular |

## Como obter a versão HyperFrames (opcional)

Se o titular quiser a peça com a composição HTML do Studio (cabeçalho, sublines, movimento), o caminho é o do anexo 14: servidor local → work "R4 — Agenda por profissional (primeira campanha)" → aba "Editar e prévia" → botão **"Exportar"**, com saída em `deliveries/hyperframes/`. Esse botão usa o motor de navegador e **esbarra no mesmo bloqueio de Chrome de 05/12** nesta estação; não foi re-testado aqui para não repetir renders indiscriminados em contexto não interativo.

## Registro no checklist

O resultado do render e estas ressalvas estão refletidos em [12-checklist-aprovacao-humana.md](12-checklist-aprovacao-humana.md) (itens 3, 5, 7 e no parecer).

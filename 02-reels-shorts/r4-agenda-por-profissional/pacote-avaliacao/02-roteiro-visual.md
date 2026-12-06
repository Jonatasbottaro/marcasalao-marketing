# 02 · Roteiro visual — R4 · Cada profissional, sua semana

Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA (05/12/2026). Roteiro de avaliação; canônico de produção: [pedido-r4-agenda-por-profissional.video-request.json](../pedido-r4-agenda-por-profissional.video-request.json) + [campanha-r4.editorial.json](../campanha-r4.editorial.json). Geometria: 1080×1920, 30 fps, 25 s, 5 cenas, cortes secos, `motionIntent: none` (deriva de 6 px já embutida na mídia).

| # | Cena | Tempo | Função | Mídia de prova (região recortada) | Texto gráfico editorial | Narração externa (TXT separado) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `r4-c1-hook` | 0–5 s | hook | `midia/r4-m1-hook.mp4` (CAP-02 `filtros-top` 64,100 549×150) | Headline "Cada profissional, sua semana" / subline "A agenda do salão organizada por quem atende" | "Você sabe quantos atendimentos cada profissional do seu salão tem nesta semana?" |
| 2 | `r4-c2-filtro-profissional` | 5–11 s | demonstração | `midia/r4-m2-agenda-filtro.mp4` (CAP-03 `app-agenda-filtro` 48,440 990×790; normalizada F-P4) | Headline "Filtre por profissional" / subline "Ambiente de demonstração — Studio Bella" | "No Marca Salão, a agenda abre com o período, o profissional e o status. Aqui está a semana de 23 a 29 de novembro no ambiente de demonstração, com o profissional Mariana Silva selecionado." |
| 3 | `r4-c3-recortes` | 11–16 s | demonstração | `midia/r4-m3-recortes.mp4` (CAP-02 `filtros-top` + `cartao-confirmado-limpo` 77,450 309×93) | Headline "Busca, profissional e status" / subline "Três recortes para achar o atendimento" | "Você pode buscar um cliente, filtrar por profissional ou por status — a listagem reage a cada recorte." |
| 4 | `r4-c4-cartoes` | 16–20 s | demonstração | `midia/r4-m4-cartoes.mp4` (CAP-02 `cartao-confirmado-limpo` + `cartao-concluido-limpo` 77,350 309×92) | Headline "O dia a dia em um cartão" / subline "Horário, serviço e status do atendimento"; microcopy "Ambiente de demonstração" | "Cada atendimento registra horário e serviço: das nove às doze e trinta, mechas e iluminação, confirmado; das dezesseis e trinta às dezenove, coloração completa, concluído." |
| 5 | `r4-c5-cta` | 20–25 s | CTA | `midia/r4-m5-cta.mp4` sob card de marca (gerador; normalizada F-P4) | Headline "Conheça o Marca Salão" / subline "marcasalao.com.br" | "Conheça o Marca Salão em marcasalao.com.br." |

## Estrutura de trilhos (composição do gerador do adaptador)

Trilho 2 — cabeçalho fixo `MARCA SALAO` + badge `AGENDAMENTO ONLINE` em todo o vídeo; trilho 0 — mídia de prova; trilho 1 — camada de cena; trilho 3 — headline + subline. Nenhuma faixa reservada para legenda (`captionBand` ausente); nenhum texto de fala queimado; nenhum botão clicável simulado.

## Áreas seguras e limitações conhecidas

- Retângulo útil Reels 64,268 950×979 e Shorts 64,230 928×1209 (aproximação Meta/YouTube herdada da NS-001 v2.8); largura de prova 900 px — zero violações no relatório de composição (`midia/composition-report.json`).
- Nas cenas 1 e 5 o gerador desenha card de marca em tela cheia sobre a mídia: a mídia dessas cenas não é vista no render (comportamento conhecido e registrado na direção; m5 permaneceu em mídia normalizada mesmo assim, por rastreabilidade).
- Recorte editorial dos cartões (c3/c4): coluna de chips de pagamento fora do quadro, por `guardrails.json` (decisão F-B1 pendente do titular).

## O que o MP4 candidato (render de 06/12/2026) mostra e o que não mostra

O candidato disponível foi produzido pelo adaptador `local-pipeline-render` (Fila do Studio), que compõe **mídia de cena + headline**. Ele não executa a composição HTML do gerador descrita em "Estrutura de trilhos". Consequências, conferidas quadro a quadro em [`quadros-amostra/`](quadros-amostra/) (detalhes em [04-mp4-candidato.status.md](04-mp4-candidato.status.md)):

| Elemento do roteiro | No MP4 candidato |
| --- | --- |
| Headline das 5 cenas | presente e legível (cenas 1, 2, 3, 5) |
| Trilho 2 — cabeçalho `MARCA SALAO` + badge `AGENDAMENTO ONLINE` | **ausente** |
| Sublines (incl. "Ambiente de demonstração — Studio Bella", cena 2) | **ausentes** |
| Microcopy "Ambiente de demonstração", cena 4 | **ausente** e a mídia da cena 4 está ilegível no quadro (cartão escuro mínimo, sem tipografia de status) |
| Subline do CTA `marcasalao.com.br` (cena 5) | **ausente** — a chamada fica só na legenda |
| Cortes secos / `motionIntent: none` | atendido (cortes secos; deriva de 6 px embutida na mídia) |

Ou seja: a identificação de ambiente de demonstração — que no roteiro é texto gráfico — **não está no vídeo** do candidato; ela só é dedutível do conteúdo da interface (cena 3 mostra "Cliente não identificado"). Se o titular quiser o candidato comercial com cabeçalho, sublines e microcopy, o caminho é o render pela composição HTML (motor de navegador HyperFrames, ainda bloqueado nesta estação — anexo 14).

## Narração externa

Arquivo de entrega: [03-narracao.txt](03-narracao.txt) — texto para ferramenta externa de TTS, organizado por cena e tempos (política VIDEO CLEAN: o MP4 não tem faixa de áudio e não recebe narração gerada no editor).

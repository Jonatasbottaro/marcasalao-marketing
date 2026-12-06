# Roteiro visual R4.1 — Candidato C — Motion Comercial

Campanha: r4-agenda-por-profissional · Tenant: marca-salao · Reel vertical 9:16 (1080×1920 @ 30 fps) · 25 s · VIDEO CLEAN (MP4 sem faixa de áudio; narração externa em TXT)

Projeto nativo HyperFrames: `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/` (índice + 5 sub-composições sequenciais, GSAP seekable, hash registrado em `tenants/marca-salao/guardrails.json`).

Pedido de produção: [pedido-r41-candidato-c.video-request.json](pedido-r41-candidato-c.video-request.json) · Direção criativa: [direcao-de-cenas-r41.md](direcao-de-cenas-r41.md) · Proveniência das mídias: [assets/provenance.json](../../../renderers/hyperframes/compositions/marca-salao/r41-candidato-c/assets/provenance.json)

## Nota sobre o candidato B

Este roteiro não altera o candidato B: `pedido-r4-agenda-por-profissional.video-request.json`, sua composição e seu pacote de avaliação permanecem intactos como registro de referência. O C é um pacote novo, empilhado sobre o mesmo spec editorial (`campanha-r4.editorial.json`) e as mesmas fontes de captura (editorial-v27/fontes CAP-02 e CAP-03).

## Identidade (tokens canônicos de vídeo)

| Token | Valor |
| --- | --- |
| bg | `#121620` |
| surface | `#222C40` |
| primary | `#F5C107` |
| secondary | `#4F8CFF` |
| accent (status ok) | `#28B463` |
| status done | `#8291AA` |
| texto | `#F5F7FA` · `#B4C0D2` |
| headerBg | `#0E121C` |
| header | "MARCA SALAO" 44 px bold + badge "AGENDAMENTO ONLINE" (pílula `#F5C107`/`#121620`), barra 170 px, réplica de `adapter/compose.mjs` |
| tipografia | "Marca Salão Sans" (Arimo vendorizada, desvio declarado) |

Sem teal/menta (identidade NS-001). Safe areas §4: texto essencial y 288–1248, x 120–888 (abaixo de y 840 o limite direito é x 780); capturas podem invadir o usefulRect.

## Cenas (4 + 6 + 5 + 6 + 4 = 25 s)

### Cena 1 — Hook (0,0–4,0 s) · `c1-hook.html`

- Kicker "AGENDA POR PROFISSIONAL" (amarelo) + 3 linhas de título 84 px em máscara ("Cada profissional, / sua semana / organizada.").
- Destaque amarelo na palavra "sua semana" com varredura de barra (scaleX, power2.out).
- Banda de prova: `filtros-agenda.png` 900×284 em painel `#222C40` (captura real dos filtros — prova imediata de produto).
- Barra de acento com pulso (scaleX 1→0,72→1) durante a pausa; microcopy "Ambiente de demonstração — Studio Bella".
- Movimento: `waterfall-entry` das linhas (máscaras, power3.out), banda sobe 90 px.
- Saída (3,65–4,0 s): grupo de conteúdo sobe 140 px e dissolve (power3.in) — cabeçalho permanece.

### Cena 2 — Agenda por profissional (4,0–10,0 s) · `c2-agenda.html`

- Título "A semana de cada profissional" + sub "Filtre por período e acompanhe os atendimentos."
- Captura ampliada `agenda-filtro-sem-header.png` 990×710 em 1:1 (x 45–1035, y 480–1190) — recorte abaixo do cabeçalho do app, sem menu e sem sino (F-P2), com "Studio Bella – Demonstração" visível (F-P3).
- Anel amarelo 1 no seletor "Semana" (2,0 s) e anel 2 no campo "Mariana Silva" (2,6 s) — back.out(1.7); pulsos de opacidade nos anéis durante a pausa (paint-only, determinístico).
- Barra de acento sopra sobre o título aos 4,65 s locais; saída padrão aos 5,65 s locais.

### Cena 3 — Busca e filtros (10,0–15,0 s) · `c3-filtros.html`

- Título "Busque e filtre em segundos" + sub "Campos amplos e legíveis."
- Dois derivados ampliados exibidos 1:1, sem zoom CSS sobre bitmap: `busca-detalhe.png` 880×154 (campo Buscar cliente) e `filtro-detalhe.png` 880×147 (seleção de profissional).
- Entrada spring-pop (scale 0,92→1, power3.out) com defasagem; varredura de barra sob o campo de busca aos 2,2 s; anel envolve o campo de profissional aos 3,0 s com pulso aos 3,8 s.

### Cena 4 — Status (15,0–21,0 s) · `c4-status.html`

- Título "Status que você reconhece".
- Dois cartões em painéis `#222C40` com chip editorial de status: "CONFIRMADO" (`#28B463`) sobre `cartao-confirmado-topo.png` 900×140 (09:00 – 12:30, Mechas e Iluminação) e "CONCLUÍDO" (`#8291AA`) sobre `cartao-concluido-topo.png` 900×137 (16:30 – 19:00, Coloração Completa).
- Os recortes de 48/47 px eliminam a linha "Cliente não identificado" (F-P1); os chips canônicos do tenant entram por pop (back.out 1.7).
- Varredura entre os cartões aos 2,4 s; anel no cartão concluído aos 3,2 s com pulso aos 4,0 s; pulso da barra aos 4,8 s.

### Cena 5 — CTA (21,0–25,0 s) · `c5-cta.html`

- Barra amarela central (scaleX desde o centro) → "Conheça o" (54 px, muted) → "Marca Salão" (100 px, branco).
- Pílula plana `#F5C107` com "marcasalao.com.br" (40 px bold, raio 999) — rótulo de URL no estilo do badge do cabeçalho; sem sombra, sem seta, sem simulação de botão.
- Linhas de apoio: "Agendamento online para salões de beleza" e "Imagens de ambiente de demonstração".
- Fade final do conteúdo (3,6–4,0 s locais) — única saída com fade, permitida por ser a última cena.

## Transições (padrão "clear & enter")

Slots nativos não podem se sobrepor (`NATIVE_SLOT_GAP_OR_OVERLAP`); a transição é coordenada entre timelines contíguas: nos últimos 0,35 s de cada cena o grupo de conteúdo sobe 140 px e dissolve (power3.in), e na cena seguinte o conteúdo entra de +110/90 px subindo (power3.out), já com o cabeçalho e o fundo persistentes. Nenhum frame fica sem conteúdo parcialmente visível no limite.

## Regras anti-excesso (§26)

- Máximo de 2–4 regras de movimento por cena; nenhum frame estático por mais de 1,0 s.
- Pulsos de pausa usam apenas opacidade/scaleX de vetores (paint-only) — nenhum zoom contínuo sobre bitmap.
- Sem loops infinitos, sem tweens de layout (width/height/top/left), sem `Math.random`/`Date.now`.
- Entradas completam até 1,6 s local no máximo; stagger ≤ 0,5 s.

## Narração externa

Texto PT-BR por cena com tempos em `narracao.txt` do projeto nativo (base do entregável `04-legendas/` na Fase J). Nenhuma faixa de áudio no MP4 (`-an`).

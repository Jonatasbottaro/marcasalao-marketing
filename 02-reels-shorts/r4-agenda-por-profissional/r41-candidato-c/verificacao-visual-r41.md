# R4.1 — Fase I: Verificação visual em fotogramas reais (candidato C)

Verificação conduzida sobre fotogramas reais da composição: 10 beats (2 por cena), 4 emendas (`review-seam-01..04`), folha de telefone (`review-phone.jpg`) e 5 frames de snapshot após o reequilíbrio. Evidências: `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/.hyperframes/artifacts/` (git-ignored, geradas pelos snapshots desta estação).

## Contraste

- Gate `hyperframes check`: **Contrast 29/29 textos WCAG AA** em todas as cenas (relatórios de check de 2026-12-06).
- Combinações críticas conferidas a olho nos fotogramas: texto branco `#F5F7FA` sobre bg `#121620`; microcopy `#B4C0D2` sobre bg; texto escuro `#121620` sobre chips amarelos `#F5C107`; texto escuro sobre chips verde `#28B463` (CONFIRMADO usa texto claro sobre pill verde).

## Tipografia e escala

| Papel | Tamanho | Peso | Consistência |
| --- | --- | --- | --- |
| Marca no header (todas as cenas) | 44px | 700 | réplica do `compose.mjs` (mesma posição/estilo do padrão de vídeo) |
| Títulos de cena (c2/c3/c4) | 44px | 700 | mesma distância do header (y430 após reequilíbrio) |
| Subtítulos | 30px | 400 | alinhados ao título, mesma coluna x120 |
| Título do hook (c1) | 84px | 700 | 3 linhas com highlight amarelo |
| Endcard "Marca Salão" | 88px | 700 | calibrado para a banda TikTok (ver safe areas) |
| Microcopy/notas | 28px | 400 | piso do check respeitado (26px reprovava) |
| Chips editoriais | 26–30px | 700 | uppercase com tracking |

Família única: Arimo (OFL 1.1) vendorizada como "Marca Salão Sans" — consistência entre cenas e portabilidade.

## Distribuição vertical e margens (após reequilíbrio da Fase F)

- Área útil utilizada: banda 288–1248 (limite superior do Shorts/TikTok até o piso de UI do Reels).
- c1: título em y342–646, banda de prova y762–1046 — hook pesado no topo, prova no meio.
- c2: título y300, captura 990×710 em y480–1190 — captura ocupa ~37% da altura total.
- c3: título y430, campos y580–947, nota y1030 — bloco centrado na banda útil (antes y300–958 deixava vazio inferior).
- c4: título y430, cartões y600–1139, nota y1180 — idem.
- c5: endcard y640–1254 — centrado verticalmente na banda útil.
- Margem lateral padrão: 120px (anéis e sweeps com offsets calculados ±16px em torno das capturas).

## Safe areas (contratos do check)

- Limites verificados no código do CLI instalado (`SOCIAL_SAFE_AREAS`): banda TikTok y840–1260 restringe a direita a **x780**; banda superior até y840 permite até x960; Reels 14–65% horizontal; Shorts 288–1248 vertical com 48/888 laterais.
- Correção aplicada nesta fase: "Marca Salão" do endcard reduzido de 100px → 88px (largura ~475px, borda direita ~777 < 780). Nenhum outro elemento essencial cruza limites; layout fechou **0 erros** após a correção.
- Única zona de respiro intencional: faixa abaixo de y1260 (UI nativa do Instagram/TikTok) — mantida vazia por design.

## Capturas e alinhamento

- Capturas exibidas em resolução nativa ou ampliada via reamostragem ffmpeg (lanczos) — nenhum zoom CSS sobre bitmap em tamanho maior que a fonte.
- Anéis de destaque (c2) posicionados sobre "Semana" e "Mariana Silva" conferidos pixel a pixel nos beats.
- Alinhamento consistente: títulos/subtítulos/notas na coluna x120; painéis centrados com margens 90–120px.

## Resultado

Hierarquia, escala, contraste e safe areas validados em fotogramas reais; layout com 0 erros e contraste 29/29 AA. Aprovação visual humana permanece reservada ao titular.

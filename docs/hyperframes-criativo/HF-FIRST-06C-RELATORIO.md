# HF-FIRST-06C — Refinamento visual e candidata D (15/12/2026)

Base: `main` `28df65e3` · Branch: `feat/hf-first-06c-visual-refinement` ·
**1 render consumido** (de 3) · **zero chamadas reais de IA** · sem publicação.

## Diagnóstico (OBS-01…05 da avaliação humana da C)

| Obs. | Evidência | Causa confirmada | Correção | Teste |
|---|---|---|---|---|
| OBS-01 agenda cortada | `agenda.png` do template: 540×960, título desenhado em y=60; na composição 1080×1920 o headerOverlay cobre o topo | Asset em meia resolução + título dentro da faixa do cabeçalho | `tools/make_agenda_hd.py`: PNGs 1080×1920 nativos, título em y=210 (abaixo do header) | `test_agenda_hd_variants_native_resolution` |
| OBS-02 pixelização | Fonte bitmap do `carousel_layout` em 540px de largura, ampliada 2× na composição | Upscale da mídia de origem (não do HyperFrames) | Tipografia vetorial (Arial/DejaVu via drawtext do FFmpeg) em tamanho nativo | Idem + inspeção visual dos frames |
| OBS-03 repetição | C reusava a mesma `agenda.png` em todas as cenas; só o texto mudava | Escolha de conteúdo da 06B (uma mídia para tudo) | D usa três estados distintos da agenda (problema/solução/benefício) | Frames por cena da D + contact-sheet |
| OBS-04 lockup sem acento | `MARCA SALAO` em `tenants/marca-salao/frame.md`, `brand-kit.json`, 5 composições do preset `pc-saas-product-showcase` e geradores legados | Texto-fonte do cabeçalho escrito sem acento (reel-v4 já usava SALÃO) | Grafia `MARCA SALÃO` nas fontes; trabalhos legados/A/B/C não são re-renderizados | `test_brand_lockup_accented_in_tenant_sources` + preview conferindo o lockup na composição |
| OBS-05 narração | TXT da C conferido: coerente, mas com a agenda pixelizada como apoio | — | Novo TXT da D sincronizado às 5 cenas (abaixo) | Narration preservada e conferida |

## Candidata D

Trabalho próprio `hf06c-cand-d-ms`, briefing persistido, 5 cenas/24 s,
perfil `instagram-reels-video`, VIDEO CLEAN. Mídias HD por estado:
`agenda-problema` (horários fora de ordem, “a confirmar”), `agenda-solucao`
(agenda do dia ordenada, “Tela ilustrativa” no rodapé da arte),
`agenda-beneficio` (horário destacado confirmado). Textos acentuados;
fecho “Conheça o Marca Salão — link na bio”.

Verificação: item `item-c9acae6ec2`, tentativa `att-a12f611d29cc`,
snapshot `27619648…df12`; manifesto com hashes **2/2** recomputados;
ffprobe H.264 **1080×1920, 24,0 s, 1 vídeo / 0 áudios**; frames de todas as
cenas inspecionados (título inteiro, horários legíveis, lockup
`MARCA SALÃO`, sem sobreposição indevida). Avaliação por frames amostrados —
ritmo/movimento seguem avaliação parcial.

Evidências locais (não versionadas): `.workspace/creative-lab/hf06c/candidate-d/`;
galeria A/B/C/D em `.workspace/creative-lab/hf06a/index.html`.

## Avaliação criativa (técnica)

Fortes: progressão problema→solução→benefício visível na imagem, agenda
nítida em tamanho de celular, acentuação completa, chamada específica.
Limites: ainda é uma única família de telas sintéticas; o fecho usa a agenda
de solução como fundo. **Não é aprovação comercial.** Próxima ação do
titular: avaliar A/B/C/D na galeria local.

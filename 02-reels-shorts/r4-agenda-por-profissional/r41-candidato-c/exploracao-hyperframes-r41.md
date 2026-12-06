# R4.1 — Fase H: Exploração do HyperFrames instalado e motionIntent

## Capacidades verificadas na versão instalada (0.9.103)

Verificação empírica sobre `renderers/hyperframes/node_modules/hyperframes` (dist) e `renderers/hyperframes/adapter/`:

| Capacidade | Estado na versão instalada | Uso no candidato C |
| --- | --- | --- |
| Projeto nativo multi-slot (`data-composition-src`, slots sequenciais sem gap/overlap) | Suportado e validado por `adapter/native-project.mjs` (`NATIVE_SLOT_GAP_OR_OVERLAP`) | Usado: 5 slots 0/4/10/15/21 |
| Timelines GSAP registradas em `window.__timelines` (paused, seekable) | Suportado (234 referências na dist); GSAP vendor com allowlist SHA-256 obrigatória (`NATIVE_GSAP_HASH_MISMATCH`) | Usado: 1 timeline por cena + timeline host |
| Adapters Lottie (`window.__hfLottie`) e Anime.js (`window.__hfAnime`) | Presentes na dist, opt-in por composição | Não usados — desnecessários para o conceito |
| Sidecars de motion (`*.motion.json`) com asserções `appearsBy` / `before` / `staysInFrame` | Validados por `hyperframes check` (erro "spec has no assertions" sem asserções) | Usado: index + 5 cenas |
| Gates de qualidade do CLI (`lint`, `check`, `snapshot --review`) | Instalados e executados nesta sessão (lint 0/0; check PASSED 0 erros; Layout/Motion/Contrast/Craft/Audio) | Usados como gate da Fase F |
| Safe zones de rede (TikTok/Reels/Shorts) no check de layout | Ativas (`SOCIAL_SAFE_AREAS` na dist) — banda TikTok y840–1260 limita direita a x780 em 1080×1920 | Usado para calibrar o endcard (nome 88px) |
| `motionIntent` no VideoRequest | Enum real em `tools/render/README.md:70`: apenas `none` e `slow-zoom` (zoom central 1.00→1.10) | `"none"` nas 5 cenas — motion vem das timelines GSAP nativas, não do zoom do adaptador |

Nenhum enum foi inventado; `slow-zoom` existe mas não foi aplicado porque o reenquadramento é controlado pela composição.

## Tabela Cena / Elemento / Movimento / Finalidade

Intenção por movimento — §26 da missão: cada movimento com função; complexidade ≠ qualidade.

| Cena | Elemento | Movimento (GSAP) | Finalidade |
| --- | --- | --- | --- |
| c1 hook (0–4s) | Kicker "AGENDA POR PROFISSIONAL" | fade + subida 24px (0,15s) | Prepara o tema antes do título |
| c1 | 3 linhas do título | máscaras de linha (`yPercent` 112→0, power3.out, 0,30/0,48/0,62s) | Revelação tipográfica sequencial — ritmo de leitura |
| c1 | Banda de prova (filtros-agenda.png) | subida 90px + fade (0,70s) | Prova visual imediata do produto |
| c1 | Barra de destaque | `scaleX` 0→1 (0,95s) + pulso (2,5/3,0s) | Direção do olhar; pulso mantém vivo o fim da cena |
| c1 | Highlight "sua semana" | var CSS `--hf-highlight-scale` 0→1 (1,35s) | Destaque semântico no maior ganho |
| c2 agenda (4–10s) | Painel com captura ampliada | subida 110px + fade (0,75s) | Amostra a tela inteira filtrada |
| c2 | Anel "Semana" | `scale` 0,72→1 back.out(1.7) (2,0s) + pulsos opacity yoyo (3,3s) | Aponta o primeiro alvo da interação |
| c2 | Anel "Mariana Silva" | idem (2,6s) + pulso (3,9s) | Aponta o filtro por profissional |
| c3 filtros (10–15s) | Painéis busca/filtro | subida 70px + `scale` 0,92→1 (0,85/1,10s) | Ampliação legível dos dois campos |
| c3 | Barra de varredura | `scaleX` 0→1 (2,2s) + pulso (4,0s) | Conecta busca → filtro como um fluxo |
| c3 | Anel no filtro de profissional | entrada + pulso (3,0/3,8s) | Reforça o alvo citado na narração |
| c4 status (15–21s) | Cartões 1 e 2 | subida + fade (0,70/1,30s) | Entrada em sequência de leitura |
| c4 | Chips CONFIRMADO/CONCLUÍDO | pop `scale` 0,8→1 back.out(1.7) (1,0/1,60s) | Status que o usuário reconhece do app |
| c4 | Anel no cartão 2 | entrada + pulso (3,2/4,0s) | Mantém a cena ativa entre pulsos |
| c5 CTA (21–25s) | Barra superior | `scaleX` a partir do centro (0,35s) | Abre o endcard |
| c5 | "Conheça o" / "Marca Salão" | máscaras de linha (0,45/0,60s) | Construção da marca em dois tempos |
| c5 | Pílula marcasalao.com.br | pop `scale` 0,8→1 back.out(1.7) (1,40s) + pulso (2,50s) | Último elemento a fixar — o destino |
| c5 | Saída | fade + subida 60px power2.inOut (3,60s) | Encerramento suave, sem corte seco |

## Transições entre cenas

Padrão "clear & enter": últimos 0,35s de cada cena saem (subida 140px + fade, power3.in); a cena seguinte entra a partir de +0,35s local. Header e fundo persistem entre cenas — o único corte visível é o do conteúdo. Confirmado nas emendas (seam strips) da Fase F.

## Validação de schema

- `index.motion.json` e 5 sidecars de cena: JSON válido, asserções não vazias (exigência do check).
- `pedido-r41-candidato-c.video-request.json`: `motionIntent: "none"` nas 5 cenas — dentro do enum real.
- Gate completo da Fase F: lint 0/0, check PASSED (0 erros, Contrast 29/29 AA), brand gate ok:true.

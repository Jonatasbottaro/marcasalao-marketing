# R4.1 Candidato C — QA audiovisual e de motion design (Fase N)

- **Data:** 06/12/2026.
- **Objeto:** MP4 entregue pelo Video Studio em `.workspace/studio/works/r41-candidato-c/deliveries/hyperframes/instagram-reels-video/execution-v1-f64fb9fd05ea8a0d1bfe02e6839b85775eff1a30bf481f364ffec7ddc9af3d73-primary-output.mp4` (2.118.133 B) + composição nativa `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/`.
- **Ferramentas:** ffprobe portátil, `check-motion.py` (motion-quality-reviewer), `animation-map.mjs` (hyperframes-animation), fotogramas extraídos em `.workspace/tmp/r41/render-frames/`, métricas ffmpeg signalstats.

## 1. QA técnico (codec, duração, geometria, integridade)

| Critério | Meta | Medição | Resultado |
| --- | --- | --- | --- |
| Codec | h264 | h264, profile Constrained Baseline | OK |
| Geometria | 1080×1920 | 1080×1920 | OK |
| FPS | 30 | 30/1, nb_frames 750 | OK |
| Duração | 25,000 s | 25.000000 s | OK |
| Áudio | 0 faixas | 0 fluxos de áudio (VIDEO CLEAN) | OK |
| Integridade | hash = manifesto | SHA-256 `ae7919b1…484e5` igual ao `delivery-manifest.json` | OK |
| Pixel format | yuv420p | yuv420p | OK |

## 2. QA de composição (safe areas, contraste, legibilidade, identidade)

| Critério | Evidência | Resultado |
| --- | --- | --- |
| Contraste | 29/29 pares texto-fundo ≥ AA (verificacao-visual-r41.md, Fase I) | OK |
| Tipografia | escala única 88–100/56/34/28/24 px, sem quebra (Fase I) | OK |
| Safe area TikTok banda y840–1260 | endcard 88px centrado (largura ~475 px, borda direita ~777 < x780); fotograma f23.0s confirma | OK |
| Overflow/estouro | nenhum warning `outside_safe_zone` no check final (resta só `film_silent`, esperado) | OK |
| Identidade | paleta canônica P1; `validate-brand.py` exit 0 (Fase K); cabeçalho MARCA SALAO + badge em todas as cenas | OK |
| Marcação de demonstração | “Ambiente de demonstração — Studio Bella” visível em c2/c3/c4 (f6.5s, f12.5s, f18.0s) | OK |
| Alinhamento | grade vertical consistente pós-rebalance: título → conteúdo → microcopy em todas as cenas | OK |

## 3. QA de movimento

Ferramentas objetivas:

- `check-motion.py`: **ok, exit 0** — 6 sidecars (25/4/6/5/6/4 s), 37 assertions, 0 erros; timeline GSAP pausada, registro em `window.__timelines` e `seek()` presentes; slots contíguos sem sobreposição.
- `animation-map.mjs`: **144 tweens, 144 mapeados, 0 micro-tweens pulados, 0 dead zones** (toda amostra temporal tem tween ativo).

| Critério | Medição | Resultado |
| --- | --- | --- |
| Propriedades animadas | somente `opacity`, `scale`, `scaleX`, `y`, `yPercent`, `--hf-highlight-scale` | OK — zero animação de layout (width/height/top/left) |
| Fluidez/easing | `power3.out` nas entradas, saídas por máscara/fade; sem movimento linear injustificado | OK |
| Flicker | YMAX monotônico nas 4 fronteiras (sem oscilação de 1 frame); sem flash parcial | OK |
| Frames vazios | **nenhum frame 100% vazio** — cabeçalho, badge, fundo e microcopy persistentes em todo o vídeo | OK |
| Beat entre cenas | saída da cena anterior completa ~0,2 s antes da fronteira; título da cena entrante inicia +0,35 s e completa até +1,0 s (sidecars `appearsBy`); vão legível de ~0,7 s | **Batida intencional e consistente** nas 4 fronteiras (respiro entre cenas com marca persistente); não é defeito de timing |
| Revelação dentro da duração | c1 completa +1,6 s; c2 +3,2 s; c3 +3,5 s; c4 +3,7 s; c5 +2,0 s — todas dentro da cena | OK |
| Ordem narrativa | assertions `before` (título antes de painel; card1 antes de card2; pre antes de domain) | OK |
| Stagger | pares com intervalos desiguais detectados no c1 (158 ms/0 ms) — efeito de máscara por linha (reveal + par de saída agrupados), não é inconsistência visível nos fotogramas | Ressalva menor, sem efeito visível |

## 4. Avaliação em preview de celular e leitura comercial

- Fotogramas verificados na resolução nativa de telefone (1080×1920): hook legível de longe (3 linhas com highlight amarelo), captura ampliada com anéis precisos, campos amplos na c3, cards de status com cores semânticas, endcard com nome + domínio em pílula.
- Melhorias comerciais visíveis vs. candidato B: CTA com domínio em pílula amarela dominante + subline de categoria (no B o domínio existia como texto cinza, sem destaque), microcopy de demonstração explícita, destaque de região por anel (Semana / profissional), status semântico CONFIRMADO/CONCLUÍDO, hook com prova de produto já na abertura.
- Limitações: avaliação qualitativa do agente sobre fotogramas estáticos e métricas; **não substitui revisão visual humana no vídeo em movimento nem aprovação comercial** (registros independentes).

## 5. Conclusão

QA técnico, de composição e de movimento **sem defeitos bloqueadores**; uma ressalva menor (padrão de stagger no c1) e um ponto de estilo (batida de ~0,7 s entre cenas) documentados como intencionais. Pronto para comparação objetiva B×C (Fase O).

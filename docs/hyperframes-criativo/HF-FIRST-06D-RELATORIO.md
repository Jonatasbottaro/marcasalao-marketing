# HF-FIRST-06D — Refinamento do preset HyperFrames + candidata E (15/12/2026)

Base: `main` `28df65e3` · Branch: `feat/hf-first-06d-hyperframes-refinement` ·
**1 render consumido** (de 2) · **zero chamadas reais de IA** · PR em Draft, sem merge nesta etapa.

## Diagnóstico (candidata D, por amostragem + luminância)

Frames densos (0–2s e 18,5–22s) e luminância média por frame (signalstats, fps=10):

- **Abertura:** em t=0 só o cabeçalho (YAVG 36,50 = linha de base do header);
  o gancho entra em fade de ~0,5s (38,15 em 0,5s). Não é cena vazia: é a
  animação de entrada nascendo em `opacity: 0` exatamente no instante 0.
- **Viradas (4s/9s/15s):** cortes imediatos para a mídia da próxima cena com
  textos em fade-in — sem vale escuro mensurável.
- **~20s (benefício→fecho):** em 20,0s YAVG volta a 36,50 (só cabeçalho) e
  sobe a 37,92 em ~0,5s. O beat anterior some no corte e o fecho nasce de
  `opacity: 0`, produzindo um vale de ~0,4s percebido como pausa escura.
  Transição intencional do gerador, mas com vale desnecessário.

Causa localizada em `renderers/hyperframes/adapter/compose.mjs`
(`timelineScript`): cada beat fazia `fromTo opacity:0` no seu próprio
`start` (+0,08/+0,18), sem fade-out do beat anterior (exceto o último).

Anexos `evidence(3)/(4).mp4` do titular eram byte-idênticos entre si e
compatíveis com a descrição da D; a conferência aqui foi contra o MP4
preservado e seu manifesto (hashes íntegros, A/B/C/D intactos).

## Correção reutilizável (ponte, sem novo efeito/dependência)

- Entradas começam **0,25s antes da virada**, sobrepostas à saída do beat
  anterior (novo fade-out curto dos textos ao fim de cada beat não-final).
- Abertura nasce parcialmente visível (`from opacity: 0.35`), sem quadro inicial vazio.
- Timeline GSAP continua determinística/seekable; durações e IDs inalterados.

Resultado na E (mesma métrica): t=0 YAVG **37,06** (gancho já entrando) e
t=20,0 YAVG **37,69**, sem retorno à linha de base 36,50 — sem quadro só-cabeçalho.

## Candidata E

Mesma narrativa/agenda HD da D (5 cenas/24s, textos acentuados, ilustrativa
identificada) demonstrando as transições corrigidas. Item
`item-6cc925360d`, tentativa `att-c5282d327f9a`, snapshot `d01b62c7…2c46`;
manifesto `f3c81522…a439`, hashes **2/2**; H.264 1080×1920/24s/30fps,
1 vídeo/0 áudios (VIDEO CLEAN), narração TXT separada. Evidências locais em
`.workspace/creative-lab/hf06d/candidate-e/`; galeria A–E em
`.workspace/creative-lab/hf06a/index.html`.

Avaliação por frames amostrados + luminância — ritmo contínuo segue para
revisão humana do titular. Nenhuma aprovação comercial.

## Testes

- Regressão permanente `test_timeline_overlap_no_header_only_frame_at_boundaries`
  (abertura não nasce de opacity 0; entradas sobrepõem as viradas) sobre a preview da ponte.
- Suíte operations completa, `node --check`, `git diff --check`, secret scan.
- **CI da PR #77 no SHA de código `ec5f86ea` (15/12/2026): 6/6 `success`** —
  `ubuntu-latest · HyperFrames 0.9.103` (run `49590932934`),
  `windows-latest · HyperFrames 0.9.103` (run `49590932934`),
  `ubuntu-latest · render real` e `windows-latest · render real`
  (runs `49590932758` e `49590870974`). Resultado lido na API de check-runs,
  não inferido do relatório de testes local.

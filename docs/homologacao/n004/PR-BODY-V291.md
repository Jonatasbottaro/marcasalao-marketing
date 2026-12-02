# PR — NS-001 v2.9.1: refinamento visual controlado

**Base:** `codex/ns001-v29-controlled-production` (v2.9, `4482124`) → **head:** `codex/ns001-v291-visual-refinement`
**Comparação:** https://github.com/Jonatasbottaro/marcasalao-marketing/compare/codex/ns001-v29-controlled-production...codex/ns001-v291-visual-refinement?expand=1

## O que muda

Só composição visual da NS-001. Nenhuma linha de motor, contrato, `platform/`, `tools/`, `renderers/`, Studio ou HyperFrames foi tocada (`git diff 4482124 -- platform tools renderers contracts` vazio).

- **Cena 1:** abre com dois atendimentos reais (16:30 Coloração Completa, 09:00 Mechas e Iluminação) em vez da barra de filtros; título "Agenda organizada" a 84 px; segunda parte traz o cartão e o horário a 200 px.
- **Cena 2:** Confirmado e Concluído com a mesma geometria e troca em fade limpo — some o quadro vazio de ~0,7 s da v2.9.
- **Cena 3:** título 60 px e "Mariana Silva" 92 px (antes 62 e 88, hierarquia invertida).
- **Cena 4:** endcard derivado da v2.9, tile 440 → 509 px e CTA 1,08×; mesmo desenho.
- **Narração:** texto falado idêntico ao da v2.9 (P-A); arquivo novo `04-legendas/ns001_roteiro_001_v291_narracao.txt`.

## Master

- 348.459 B · 22,000 s · 660 quadros · 1080×1920 · 30/1 · h264/yuv420p · **0 faixas de áudio**
- SHA-256 `7cbe5c062a549e2b89b1daafef11a129acb80c750cad2d4210ba4230dc4fdb01`
- 12 cópias idênticas em 4 produções independentes (a última a partir dos JSON já normalizados em LF)

## Verificação

- `ffprobe`: 1 stream de vídeo, 0 de áudio.
- Áreas seguras: 0 violações nos três perfis.
- Guardrails do tenant: 18 textos de tela e fala, 0 violações.
- `python -m unittest discover -s tools/tests -p 'test_editorial_compose*.py'` → 26 testes OK.

## Fora de escopo (não feito de propósito)

Publicar, agendar, mesclar, tocar `main`, N-003 ou outras marcas. D-N1, D-N2, D-N5, D-N6 e D-N7 continuam abertas.

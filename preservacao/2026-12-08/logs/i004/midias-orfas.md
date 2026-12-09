# I-004 — Investigação das 8 mídias órfãs (somente leitura, nada apagado)

Data: 2026-12-02 · Estação: checkout principal `<RAIZ>` = C:/Users/Usuario/Documents/GitHub/marcasalao-marketing

## Origem do achado
`workspace_doctor --check` reporta 8 erros `MIDIA_ORFA` (evidência anterior: `.workspace/logs/n002/workspace-doctor.json`).
Lógica: `tools/workspace_doctor.py:581` — mídia em `.workspace/archives/` sem manifesto **ativo** que a referencie.
Manifestos ativos = somente `02-reels-shorts/deliveries/` (`DELIVERIES_REL`, linha 69; `_collect_declared_media`, linha 455).

## As 8 mídias — estado atual em disco (todas EXISTEM, nenhuma removida)

| # | Arquivo (relativo a `<RAIZ>`) | Bytes | Declaração | SHA-256 confere |
|---|---|---|---|---|
| 1 | `.workspace/archives/operacao-resultado-23/entrega-piloto/criativo-03-reel/reel-instagram-9x16-sem-audio.mp4` | 138879 | manifest.json Op-23 (entrega-piloto) | SIM (717b3ee0…) |
| 2 | `.workspace/archives/operacao-resultado-24/delivery-v2/03-reel/reel-instagram-9x16.mp4` | 165233 | manifest.json Op-24 (delivery-v2) | SIM |
| 3 | `.workspace/archives/operacao-resultado-24/delivery-v2/review/board-carousel.png` | 86315 | idem | SIM |
| 4 | `.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-11.png` | 15204 | idem | SIM |
| 5 | `.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-16.png` | 11283 | idem | SIM |
| 6 | `.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-2.png` | 12650 | idem | SIM |
| 7 | `.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-6.png` | 10247 | idem | SIM |
| 8 | `.workspace/archives/operacao-resultado-24/delivery-v2/review/storyboard-reel.png` | 45786 | idem | SIM |

ffprobe re-verificado nesta operação: ambos MP4 = 1080x1920, somente faixa de vídeo, **0 áudio**, 20.0 s e 19.0 s.

## Causa raiz do erro MIDIA_ORFA
Não é mídia perdida nem corrompida. Os manifestos que declaram as 8 mídias (com hashes corretos) vivem
**dentro de `.workspace/archives/`** (Op-23 `entrega-piloto/manifest.json`, Op-24 `delivery-v2/manifest.json`).
O doctor só considera ativos manifestos em `02-reels-shorts/deliveries/`; nenhum manifesto ativo referencia
esses caminhos (grep confirms: zero ocorrências de `operacao-resultado-2` em `02-reels-shorts/deliveries/`).
Resultado: declaração existe e é íntegra, mas fora do escopo de "manifesto ativo" → classificadas órfãs.

## Classificação N-002 preservada (não alterada por esta operação)
- 2 MP4 zero áudio → `REINTEGRATE_INTO_MANIFEST` (reintegrar a manifesto ativo quando a peça for homologada).
- 6 PNG de revisão → `PRESERVE` agora; `ARCHIVE_AFTER_APPROVAL` após aprovação humana.
- Nenhum `REMOVE_AFTER_APPROVAL` autorizado. **Nenhuma remoção executada ou proposta sem autorização explícita.**

## Backlog (sem executar agora)
- I-16 (P2): decidir com o titular o destino das 8 mídias — reintegrar os 2 MP4 a manifesto ativo em
  `02-reels-shorts/deliveries/marca-salao/` após homologação, ou manter como arquivo histórico e ajustar o
  doctor para reconhecer manifestos de archives como declaração válida (mudança de código exige PR própria).
- Enquanto isso, `workspace_doctor`/`release_audit` locais continuarão reportando os 8 erros por estado da
  estação; isso não é regressão de nenhuma PR (confirmado também no corpo da N-003).
# HF-FIRST-06A — Laboratório criativo sintético (14/12/2026)

Escopo: laboratório **local e sintético**, sem IA real, sem publicação e sem
campanha comercial. Renders pela Fila de Produção com HyperFrames local e
VIDEO CLEAN. Evidências em `.workspace/creative-lab/hf06a/`.

## Candidatas

| Candidata | Direção | Estado | Render | Hashes |
|---|---|---|---|---|
| A — Institucional Marca Salão | Promessa de organização/calma do salão (`hf06a-cand-a-ms`) | Renderizada (R1) | batch `batch-ce2accb742`, item `item-120ab107b5` | 2/2 |
| B — Problema/Solução | Dor (atraso/confusão) → solução → chamada leve; **variante por duplicação da A** (`hf06a-cand-b-ms`) | Renderizada (R2) | batch `batch-ba6505fd38`, item `item-292e84b550` | 2/2 |
| C — Motion comercial | Abertura tipográfica, batidas visuais e endcard | **Planejada** (`PLANNED_NOT_RENDERED`) | nenhum | — |

## Verificação técnica (independente)

- Ambas: H.264 **1080×1920, 14,0 s, 1 stream de vídeo e 0 de áudio**
  (`ffprobe.json` preservado), manifesto com `sha256` recomputado por caminho
  confinado à raiz (2/2 em cada), MP4 preservado com hash conferido por fora
  do script (`Get-FileHash` == `render-record.json`).
- Frames início/meio/fim e contact-sheet preservados por candidata. Leitura
  visual: marca e chips legíveis, abertura com a legenda da direção de cada
  candidata; o beat do meio usa a mídia de exemplo do template (listras
  placeholder do material sintético), limitação declarada do laboratório.
- Narrações TXT separadas preservadas (`narration.txt`); nenhuma legenda
  queimada ou SRT (VIDEO CLEAN).
- Duas tentativas iniciais abortaram no arranque do adaptador (código 127:
  shell `bash` do wrapper não resolvido neste ambiente), **sem produzir MP4**;
  corrigido com `BASH` para o Git Bash portátil da estação. Contabilidade:
  2 sucessos + 2 abortos de ambiente = teto de 4 respeitado. Chamadas reais
  de IA: **0**.

## Galeria local

`.workspace/creative-lab/hf06a/index.html` — autocontida (arquivos relativos),
com player e contact-sheet por candidata e campos de avaliação humana
**vazios** (legibilidade/movimento/marca/chamada 0–5, preferida, notas).
Nenhuma nota foi inventada; preferência registrada ali **não** é aprovação
comercial nem autorização de publicação. Candidata C aparece só como plano
(`candidate-c-plan.json`).

## Veredito

Laboratório **APROVADO como experimento técnico**: o caminho duplicar →
variar → renderizar → preservar → comparar funciona de ponta a ponta com
evidência íntegra. Nada aqui é campanha aprovada; a escolha de direção e
qualquer produção comercial dependem do titular (HF-FIRST-06 comercial não
iniciada).

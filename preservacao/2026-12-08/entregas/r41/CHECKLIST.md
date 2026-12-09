# CHECKLIST — Entrega R4.1 Candidato C (Motion Comercial)

Pacote: `R41-CANDIDATO-C-MOTION-COMERCIAL` · Gerado: 2026-12-06 · Origem: worktree r41 (`feat/r41-refinamento-motion-comercial`)

## Validação executada na montagem

Fase Q: 13 arquivos; Fase R acrescentou legendas FB/IG + CTA/destinos (16 entregáveis nomeados). O pacote físico tem 19 arquivos (os 16 + `MANIFESTO.json`, `CHECKLIST.md`, `LEIA-ME.md`).

| Verificação | Resultado |
| --- | --- |
| Hashes SHA-256 (`07-hashes.sha256`, 19 arquivos) | 19/19 OK (`sha256sum -c`); regenerado na Fase T após as correções documentais, cobrindo também os metadados do pacote |
| candidato-b.mp4 | h264, 1080×1920, 30/1 fps, 25.000s, 750 frames, 0 faixas de áudio |
| candidato-c.mp4 | h264, 1080×1920, 30/1 fps, 25.000s, 750 frames, 0 faixas de áudio |
| Abertura dos MP4s | ffprobe sem erros (2× verificado) |
| Arquivos de texto/markdown | lidos na geração; cópias byte-idênticas (hash igual à origem) |
| Painel comparativo PNG | 600×2665, 5 linhas t=2/8/13/18/23s, B à esquerda, C à direita |

## Conteúdo

- `01-candidato-b/` — MP4 do Candidato B (referência, intocado) + manifest do Studio + status do pacote de avaliação do R4.
- `02-candidato-c/` — MP4 do Candidato C + manifest do Studio + narração devolvida pelo Studio.
- `03-narracao/` — narração canônica PT-BR por cena e tempos (VIDEO CLEAN, sem áudio no vídeo).
- `04-roteiro/` — VideoRequest do C, ressalvas de identidade, storyboard c1–c5, CTA e destinos verificados.
- `05-comparativo/` — QA audiovisual do C, comparativo B×C (11 critérios + 7 metas) e painel visual.
- `06-legendas/` — Legendas Facebook (URL completa + link da descrição) e Instagram (@marcasalao), sem alegações novas; marcasalao.com.br reconfirmado HTTP 200 (HEAD) em 06/12/2026.
- `07-hashes.sha256` — SHA-256 dos 19 arquivos do pacote (os 16 entregáveis nomeados no `MANIFESTO.json` + `MANIFESTO.json`, `CHECKLIST.md` e `LEIA-ME.md`).
- `MANIFESTO.json` — lista de arquivos com origem, bytes e hash (entradas realinhadas aos bytes atuais na Fase T).

## Fechamento (Fase T, 06/12)

- Branch/PR: `feat/r41-refinamento-motion-comercial` → **PR #59** (Draft), base `feat/r4-primeira-campanha-piloto` (branch da PR #58). Head `de12835`.
- `candidato-c.mp4`: 2.118.133 B · SHA-256 `ae7919b1b6db41c4c87c1e1eaac77fdc49dba8eca93b7c6d28c1c3c9098484e5`.
- `candidato-b.mp4`: 1.549.129 B · SHA-256 `0c1518fd347c43b3669cdf04d42ef684ee84341db86f268b0bb2547eeefab60d`.
- Relatório da missão: `<RAIZ>/.workspace/logs/r41/RELATORIO-R41-REFINAMENTO-CRIATIVO.md` (T.1–T.16, pendências humanas em T.15).
- Nenhum MP4 re-renderizado nesta fase; nenhum merge, publicação ou agendamento.

## Regras respeitadas

- MP4s **não versionados no Git** (entrega física em `.workspace/`).
- Zero faixas de áudio nos dois MP4s (política vídeo sem áudio).
- Candidato B preservado sem alteração de conteúdo.
- Nenhuma publicação, agendamento ou merge executado; aprovação humana pendente.

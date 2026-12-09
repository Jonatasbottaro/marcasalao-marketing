## Resumo

Corrige a portabilidade das provas HTTP de render local da migração HyperFrames, sem alterar o produto nem remover testes.

- Sete provas HTTP fixam `renderer: {'adapter': 'ffmpeg'}` quando verificam artefatos FFmpeg e iniciam o Studio com `cwd=ROOT`, inclusive após reinício.
- O FFprobe usa `build_video.probe_media()`, com fallback do caminho estendido Windows para o caminho simples.
- O diff completo da branch foi limpo com a remoção de dois whitespaces preexistentes.

## Verificação local

- As sete provas HTTP passaram no HEAD final `fc6e7078ef2fac6329cf57b6ba6203a9c204785a`.
- Cortes por cena: importação, cortes entre keyframes, Reels/horizontal, reexportação, falha controlada, ZIP e reinício; ZIP de 79.989 bytes, SHA-256 `70b1799fab52cd831559e276021abf82e062962d3b99c62eed7b75f2925480c6`.
- Biblioteca de mídia e multiformato continuam verdes, incluindo ZIP, FFprobe sem áudio, revisão localizada e reinício.
- `git diff origin/main...HEAD --check`: limpo.

## CI do SHA final — todos os checks obrigatórios verdes (30/11/2026)

SHA `fc6e7078ef2fac6329cf57b6ba6203a9c204785a` — 10/10 check-runs completed, zero falhas:

- Frontend Astryx (run `46414600241`): Ubuntu e Windows success.
- Platform (run `46414600188`): Node 22/24 em Ubuntu e Windows, 4/4 success.
- Render real (runs `46414600157` e `46414588352`): Ubuntu e Windows success em ambos, incluindo a prova de cortes por cena no Windows.

## Limites

PR mantida em Draft. Nenhum merge na `main`, rebase, force push, deploy ou publicação. Aprovações visual, editorial, comercial e de licença continuam humanas.

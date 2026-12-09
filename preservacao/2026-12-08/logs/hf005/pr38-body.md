## Resumo

Fecha o hardening HF-005.9 sobre a PR #37, com diagnóstico estrito, confinamento, regressões portáteis e correção responsiva do Video Studio.

Merge de fechamento: `fa6413b0c2b4b38600d83a1097602082e8b9e6d9` (incorpora `4255504` da #37 por merge normal; sem rebase ou force), seguido de commits documentais. O SHA exato do tip publicado é o HEAD desta branch no push.

- Gate exige exit 0 e JSON válido com `ok is True`; `failureNames` é consumido pelo gate.
- `HF005_DIAG` aceita somente arquivo absoluto sob `<raiz>/.workspace`, com validação antes do spawn.
- C1/C2/C3 corrigidos: veredito/checkpoints, revisão/fingerprints e enquadramento por pixels.
- Fixtures FFmpeg/VIDEO CLEAN explícitas quando não exercitam HyperFrames.
- Studio: labels/controles limitados à largura disponível e cinco tabelas com scroller horizontal.
- Sete provas HTTP legadas fixam renderer FFmpeg explícito e `cwd=ROOT` na criação e no reinício do Studio.

## Verificação local

- Regressão render completa: 365 testes, 364 aprovados, 1 skip, zero falhas/erros, exit 0 em 2948,205 s (2ª tentativa; a 1ª foi interrompida por timeout do runner, sem veredito).
- Regressão fast no HEAD mesclado: 494 testes, 493 aprovados, 1 skip, zero falhas/erros, exit 0 em 385,355 s.
- Sete provas HTTP legadas no HEAD mesclado `fa6413b`: 7/7, exit 0 (cortes por cena, enquadramento, fila, templates, API de vídeo, biblioteca de mídia e multiformato), incluindo ZIP, FFprobe sem áudio e recuperação após reinício.
- Diagnóstico/runner: 51 testes, 50 aprovados, 1 skip.
- Responsividade: 9 páginas × 6 larguras (320/360/390/414/768/1440), zero overflow documental e zero erros de console/página.
- `git diff origin/main...HEAD --check`: limpo.

## CI do SHA anterior (histórico, não qualifica este HEAD)

SHA `5929b2799b4405f77f0b21da2f5637a908d25f6d`:

- Frontend `46410687069`/`46410696602` e HyperFrames `46410696531`: success.
- Render real `46410687632`: job Windows falhou na prova de cortes por cena (`AssertionError: instagram-reels-video` na asserção de cor); CI usa FFmpeg 6.1, a estação 9.1. A divergência de pixel não foi reproduzida localmente; a asserção não foi removida nem enfraquecida. O SHA anterior é anterior à seleção explícita de FFmpeg nas sete provas.

Os checks obrigatórios do SHA final publicado serão observados após o push normal; nenhum run duplicado para o mesmo SHA.

## Bloqueios e limites

- H.264 sintético pelo adaptador real bloqueado após duas tentativas com `Target.setDiscoverTargets: Target closed`; MP4 final, FFprobe, duração e detector de frames não executados. Não declara incompatibilidade H.264.
- Auditoria estrita de mídia reprovada por 8 `MIDIA_ORFA` preexistentes; nada foi removido.
- Supply chain auditado: permissões padrão de workflow em leitura; `main` sem branch protection/rulesets; tags mutáveis, Playwright sem pin, locks Python/notices ausentes permanecem pendentes de decisão.

PR mantida em Draft. Nenhum merge na `main`, auto-merge, rebase, force push, deploy ou publicação. Aprovações visual, editorial, comercial e de licença continuam humanas.
## Resumo

Consolida a camada criativa HyperFrames sobre a PR #36 e corrige causas locais de render/contrato, sem mudar a identidade visual aprovada.

- `uniqueItems` passa a ser efetivamente validado no validador Python de schema.
- Sete provas HTTP fixam FFmpeg quando verificam artefatos desse renderer e usam `cwd=ROOT` na criação e no reinício do Studio.
- O teste de persistência de renderer isola somente a disponibilidade do runtime e mantém o teste negativo do bloque real.
- A PR #36 foi incorporada por merge normal; alterações editoriais preexistentes foram preservadas.

## Verificação local

- Dez testes do módulo de contratos aprovados após a correção de `uniqueItems`.
- Regressão local da #37 mesclada: 9 testes, 8 aprovados, 1 skip de symlink Windows.
- As sete provas HTTP passaram no HEAD final `42555049cd21e732e6817d465eddb35576370981`.
- `git diff origin/main...HEAD --check`: limpo.

## CI do SHA final — todos os checks obrigatórios verdes (30/11/2026)

SHA `42555049cd21e732e6817d465eddb35576370981` — 6/6 check-runs completed, zero falhas:

- Frontend Astryx (run `46414625190`): Ubuntu e Windows success.
- Render real (runs `46414625195` e `46414611375`): Ubuntu e Windows success em ambos, incluindo a prova de cortes por cena no Windows.

## Limites

PR mantida em Draft. Nenhum merge na `main`, rebase, force push, deploy ou publicação. Aprovações visual, editorial, comercial e de licença continuam humanas.

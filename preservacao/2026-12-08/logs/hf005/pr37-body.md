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

## CI observado em 30/11/2026

SHA `42555049cd21e732e6817d465eddb35576370981`:

- Frontend Astryx: Ubuntu success; Windows em andamento/na fila no último snapshot.
- Render real: em andamento no último snapshot; não iniciar execução idêntica.

## Limites

PR mantida em Draft. Nenhum merge na `main`, rebase, force push, deploy ou publicação. Teste local não substitui o CI do SHA final.

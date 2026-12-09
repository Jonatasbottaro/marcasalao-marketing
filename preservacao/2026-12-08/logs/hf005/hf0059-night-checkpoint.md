# HF-005.9 — checkpoint noturno

Data: 2026-11-30. Modo: operação autorizada de estabilização; sem merge, force push, deploy ou publicação.

## Ambiente recuperado

- `<RAIZ>`: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
- Checkout principal: `main` @ `7f1c7ffd9d197e380c6a77a239a1a234d18bda57`, limpo quanto ao HEAD remoto, mas com alterações/arquivos de outra sessão preservados (`tools/render_local.py`, `.qoder/`, materiais NS-001 e `skills-lock.json`).
- Worktrees existentes e preservadas: `hf001`, `hf004`, `hf005`, `ns001v2`, `op24`, `op26`.
- PR #36: `codex/hyperframes-core-migration` @ `673bc38166de3ef0a62c83d452388ad6bfbc7147`, Draft, base `main`.
- PR #37: `codex/hyperframes-creative-hf004` @ `871f49ec83b5f9cc483d71db35c21ebe5465668a`, Draft, base PR #36.
- PR #38: `codex/hyperframes-hardening-hf005` @ `8b3557d87d2151690cddef16fc6d15a7a1c1eb65`, Draft, base PR #37.
- As três árvores técnicas estão limpas e alinhadas com `origin` após `git fetch origin --prune`.
- Ferramentas: Windows 10.0.26200, Git Bash MINGW64, Git 2.52.0, Python 3.15.2, Node 22.23.5 portátil (Node padrão do shell 26.13.1), FFmpeg/FFprobe 9.1 portáteis, GitHub CLI 2.63.2 portátil, Chrome for Testing 159.0.8154.6.
- GitHub autenticado por token de processo oriundo do Git Credential Manager; nenhum token gravado em arquivo.

## CI observado em 2026-11-30

- Platform e Astryx Studio: verdes nas três PRs.
- PR #36: render real falha no Ubuntu e Windows, run mais recente `46312661606`.
- PR #37: render real falha no Ubuntu e Windows, run mais recente `46312676388`.
- PR #38: HyperFrames 0.9.103 verde no Ubuntu e Windows; render real falha nos dois sistemas, run `46344488611` (completed/failure).
- Nenhum run em execução no momento da captura.

## Documentação recuperada

- `AGENTS.md`, `docs/README.md`, `docs/contexto/{README,ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md`, governança documental e CI.
- Na worktree `hf005`: `docs/hyperframes-criativo/{HANDOFF,PLANO-DE-TESTES,EVIDENCIAS,BACKLOG}.md` e relatório HF-005.6.
- HF-005.6 é o último relatório versionado encontrado; não há arquivo HF-005.7/8/9 no checkout atual. Referências HF-005.7/9 existem em comentários e commits.

## Próxima operação

1. Baixar logs falhos dos runs `46312661606`, `46312676388` e `46344488611`.
2. Extrair o primeiro erro causal de cada job e comparar Windows/Ubuntu.
3. Auditar commits HF-005.7/8/9 e a instrumentação `HF005_DIAG`.
4. Reproduzir localmente as falhas antes de editar.

## Contenção

- Diretórios auxiliares criados: `.workspace/logs/hf005/`, `.workspace/tmp/hf005/{tmp,npm-cache,python-cache,gh-config,chrome-profile}/`.
- Todos sob `<RAIZ>`. Nenhuma worktree criada ou removida.
- Caches globais legados B29 fora da raiz não foram tocados.
- Uma chamada `chrome --version` tentou abrir o Crashpad no perfil padrão e foi negada; nenhum arquivo foi criado. As próximas chamadas usam `--user-data-dir` dentro de `.workspace/tmp/hf005/chrome-profile`.

## Continuação — consolidação causal e validação (30/11/2026)

- Run `46344488611` confirmado: `completed/failure`, SHA `8b3557d8`; passo 27 de
  revisão/ZIP com `IndentationError` no Windows e Ubuntu; passos 28–37 pulados.
- #36 publicada em `111211573134c389d895649f052b328672462a3c`: FFmpeg explícito e
  FFprobe canônico; provas locais de mídia/multiformato passaram; frontend/platform
  verdes; render real em andamento nos runs `46404959056` e `46404949312`.
- #37 publicada em `7f25069710c3a070b98685ac04d51f2813e8544c`: `uniqueItems`, fixtures
  portáteis, persistência isolada e merge normal da #36; frontend verde; render real em
  andamento nos runs `46405185132` e `46405173143`.
- #38: commit causal `f3aaa64`; merge local `738a0eae`; remoto ainda `2c062b26`.
  Quatro alterações não commitadas no início desta continuação: UI responsiva e whitespace.
- Fast final: 494 testes, 493 aprovados, 1 skip, zero falhas/erros, exit 0.
- Regressão render completa iniciada, mas JSON/stderr vazios e exit ainda ausente no
  último checkpoint; não presumir conclusão.
- Responsividade: nove páginas × seis larguras aprovadas, zero overflow/erros; capturas
  críticas inspecionadas. Servidor `8799` encerrado pelo timeout de 3.600 s da tarefa.
- H.264 sintético: duas tentativas com `Target.setDiscoverTargets: Target closed`;
  nenhuma terceira tentativa; FFprobe/frames/MP4 final não executados.
- Auditoria estrita: 8 `MIDIA_ORFA` preexistentes e 84 `MIDIA_AUSENTE`; nada removido.
- Relatório A–K e documentação canônica HF-005.9 escritos; ainda sem commit/push final.
- Próximo: concluir render, incorporar `7f25069` na #38 por merge normal, revalidar,
  commitar/enviar, consultar CI dos SHAs finais e atualizar este checkpoint.
- Exceções automáticas do harness fora da raiz permanecem declaradas como bloqueio de
  conformidade integral; nenhuma worktree foi criada ou removida.

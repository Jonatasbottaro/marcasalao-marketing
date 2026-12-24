# Handoff: retomar o projeto

## AUD-02.4B-R1 — handoff vigente (23/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. O handoff anterior
  (AUD-02.4B) deixou de ser o registro vigente; históricos em
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md) e no histórico do Git.
- **Base verificada:** `main` e `origin/main` @
  `4c009a6401d2603ef3c2b832949571db3e004ac6`; branch documental @ `6accc831` (não integrada).
  O trabalho vive na branch `experiment/aud-02-4b-context-pilot`, worktree
  `.workspace/worktrees/aud024b-pilot`. Checkout principal preservado em
  `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d`, com 13 HTMLs e `.abacusai/` intocados.
- **Entrega desta missão (AUD-02.4B-R1 / MS-PILOT-CI-2007):** diagnóstico e correção da falha
  de CI do piloto, revisão independente e prova de portabilidade. Relatório
  [../engenharia-contexto/AUD-02-4B-R1-CORRECAO-CI.md](../engenharia-contexto/AUD-02-4B-R1-CORRECAO-CI.md);
  evidências locais em `.workspace/logs/aud024b-r1/` (não sincronizam).
- **Causa raiz:** o worker do runner monta `sys.path` com `tools/` e `tools/tests/`, sem a raiz;
  o teste do piloto importava `tools.experiments...` e virava `_FailedTest`
  (`ModuleNotFoundError: No module named 'tools'`). Diagnóstico anterior que apontava a
  compilação TypeScript estava incorreto e foi preservado como histórico no relatório da
  AUD-02.4B.
- **Correção:** importação do teste pela convenção do projeto (`tools/` no `sys.path`),
  regressão permanente de carregamento pelo mesmo `sys.path` do worker e diagnóstico
  sanitizado (`failureDetails`) no `run_tests.py` e no `release_check.py`.
- **Estados:** `AUD-02.1` a `AUD-02.4B-R1` estão `AUDITORIA_CONCLUIDA`; `AUD-02.4C` é apenas
  proposta, sem autorização. MASTER 03A/03A.1 `ENCERRADA`; MASTER 04 `PARCIAL_LOCAL`;
  MASTER 04-R `VERIFICACAO_PARCIAL`; MASTER 04-R1 `AUDITORIA_CONCLUIDA`. PR #1 preservada e
  não integrada; AI Memory não instalado; EGM não é memória.
- **Ambiente experimental preservado:** `.workspace/tools/aud024b-pilot/` (uv, Python 3.13,
  Serena e caches), a worktree do piloto, o índice FTS5 e os benchmarks. Nada foi removido.
- **Pendências:** PR Draft bloqueada (sem cliente GitHub autenticado); CI do SHA final
  `ad1fa123` **verde** nos dois jobs (run `51444703051`, evento `push`); decisões D1–D11,
  D12–D19, D20–D26, D27–D34, D35–D38 e D39–D41;
  concorrência real (S11/S12); contagem real de tokens; plugin EGM do Antigravity; trusts das
  IDEs; Postiz por canal; HTMLs não consolidados; F2/G2/H; defeitos audiovisuais de F/G.
- **Validações executadas:** `validate_docs.py` (PASS 24), `test_validate_docs` (OK),
  `test_run_tests` (OK), `test_context_pilot` (OK), `run_tests.py --smoke` (OK),
  `run_tests.py --fast` (resultado no relatório), `git diff --check`.
- **Próxima ação segura:** revisar o relatório da AUD-02.4B-R1 e o CI do SHA final; decidir
  D39–D41. A AUD-02.4C só começa com pedido explícito do titular. Para retomar, seguir os 12
  passos de [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). **Não** reiniciar MASTER
  03A nem missão encerrada por registro histórico ou `execution-state.json`.

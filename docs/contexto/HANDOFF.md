# Handoff: retomar o projeto

## AUD-02.4B — handoff vigente (23/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. O handoff anterior
  (AUD-02.4A) deixou de ser o registro vigente; históricos em
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md) e no histórico do Git.
- **Base verificada:** `main` e `origin/main` @
  `4c009a6401d2603ef3c2b832949571db3e004ac6`; branch documental @ `6accc831` (não integrada).
  O piloto vive na branch `experiment/aud-02-4b-context-pilot`, worktree
  `.workspace/worktrees/aud024b-pilot`, criada a partir do HEAD da branch documental.
  Checkout principal preservado em `fix/hf-first-06f5-audiovisual-recovery` @ `fd9d228d`, com
  13 HTMLs e `.abacusai/` intocados.
- **Entrega desta missão (AUD-02.4B / MS-PILOT-2006):** piloto controlado de recuperação de
  contexto, indexação documental SQLite FTS5, inteligência de código Serena e benchmarks
  comparativos. Relatório
  [../engenharia-contexto/AUD-02-4B-PILOTO-E-BENCHMARKS.md](../engenharia-contexto/AUD-02-4B-PILOTO-E-BENCHMARKS.md);
  evidências locais em `.workspace/benchmarks/aud024b-pilot/` e `.workspace/logs/aud024b-pilot/`
  (não sincronizam).
- **Resultados principais:** FTS5 indexou 354 documentos em 261 s (índice de 10,2 MB; consulta
  mediana de 5 ms; incremental 0,4 s) e foi estável em 1.000 consultas sem erro; o recall do
  grep foi maior (0,708 × 0,417), mas o FTS5 recuperou 16,2× menos texto por snippet; o Serena
  obteve a melhor precisão/F1 em código (0,625/0,702), com custo de segundos por chamada;
  a combinação só melhora com curadoria. Nenhuma necessidade de memória vetorial ou AI Memory
  foi comprovada.
- **Estados:** `AUD-02.1` a `AUD-02.4B` estão `AUDITORIA_CONCLUIDA`; `AUD-02.4C` está apenas
  proposta, sem autorização. MASTER 03A/03A.1 `ENCERRADA`; MASTER 04 `PARCIAL_LOCAL`;
  MASTER 04-R `VERIFICACAO_PARCIAL`; MASTER 04-R1 `AUDITORIA_CONCLUIDA`. PR #1 preservada e
  não integrada; AI Memory não instalado; EGM não é memória.
- **Ambiente experimental preservado:** `.workspace/tools/aud024b-pilot/` (uv 0.14.0,
  Python 3.13.18, venv e dados do Serena), a worktree do piloto e os benchmarks. A remoção não
  foi executada; o procedimento está na seção 25 do relatório do piloto.
- **Trabalho local preservado:** HTMLs do MASTER 04, backup `.workspace/archives/aud-01/20261222-0902/`
  (manifesto SHA-256 `A5C70009…AECECB`) e evidências das auditorias em `.workspace/logs/`.
- **Pendências:** PR Draft bloqueada (sem cliente GitHub autenticado); decisões D1–D11,
  D12–D19, D20–D26, D27–D34 e D35–D38; concorrência real (S11/S12) e contagem real de tokens;
  plugin EGM do Antigravity; trusts das IDEs; Postiz por canal; HTMLs não consolidados;
  F2/G2/H; defeitos audiovisuais de F/G; consolidação P-09/P-10.
- **Validações executadas:** `python -B tools/validate_docs.py` (PASS 24),
  `python -B -m unittest tools.tests.test_validate_docs` (OK),
  `python -B -m unittest tools.tests.test_run_tests` (OK),
  `python -B -m unittest tools.tests.test_context_pilot` (OK), `git diff --check`.
- **Próxima ação segura:** revisar o relatório do piloto e decidir D35–D38; a AUD-02.4C só
  começa com pedido explícito do titular. Para retomar, seguir os 12 passos de
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). **Não** reiniciar MASTER 03A nem
  missão encerrada por registro histórico ou `execution-state.json`.

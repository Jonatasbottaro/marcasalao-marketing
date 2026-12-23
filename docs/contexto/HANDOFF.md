# Handoff: retomar o projeto

## AUD-02.4A — handoff vigente (23/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. O handoff anterior
  (AUD-02.3R) deixou de ser o registro vigente; históricos em
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md) e no histórico do Git.
- **Base verificada:** `main` e `origin/main` @
  `4c009a6401d2603ef3c2b832949571db3e004ac6` (PR #82 mesclada), conferida no Git nesta
  missão. Branch de trabalho `docs/aud-02-1-context-inventory`, worktree
  `.workspace/worktrees/aud021-context`; checkout principal em `fd9d228d`
  (`fix/hf-first-06f5-audiovisual-recovery`) com 13 HTMLs preservados e `hf06f5` com 11
  HTMLs, ambos intocados.
- **Entrega desta missão (AUD-02.4A / MS-RESEARCH-2005):** pesquisa tecnológica de
  engenharia de contexto, memória persistente, indexação de código, MCPs, skills, agentes e
  continuidade entre IDEs. Relatório
  [../engenharia-contexto/AUD-02-4A-PESQUISA-TECNOLOGICA.md](../engenharia-contexto/AUD-02-4A-PESQUISA-TECNOLOGICA.md);
  evidências em `.workspace/logs/aud024a-research/` (locais, não sincronizam).
- **Conclusões preliminares (não são autorização):** manter o cenário documental; primeiro
  piloto útil é indexação local (Serena via MCP + SQLite FTS5/ripgrep); memória local
  (AI Memory) só depois de decisão e piloto; não adotar gateway MCP, banco vetorial nem
  framework de orquestração no porte atual; Obsidian apenas como leitor opcional.
- **Estados:** `AUD-02.1`, `AUD-02.2`, `AUD-02.3`, `AUD-02.3R` e `AUD-02.4A` estão
  `AUDITORIA_CONCLUIDA`; AUD-02.4B está apenas **proposta** (seção 25 do relatório), sem
  autorização. MASTER 03A/03A.1 `ENCERRADA`; MASTER 04 `PARCIAL_LOCAL`; MASTER 04-R
  `VERIFICACAO_PARCIAL`; MASTER 04-R1 `AUDITORIA_CONCLUIDA`. PR #1 preservada e não
  integrada; AI Memory não instalado; EGM não é memória.
- **Trabalho local preservado:** HTMLs do MASTER 04, scripts de `.workspace/tmp/hf-master-04*`,
  diagnóstico, backup `.workspace/archives/aud-01/20261222-0902/` (manifesto SHA-256
  `A5C70009…AECECB`) e evidências `aud021-context/`, `aud022-memory/`, `aud023-tools/`,
  `aud023r-review/` e `aud024a-research/`. `.workspace/` é local e não é fonte de regra.
- **Pendências:** PR Draft bloqueada (sem `gh`/credencial); decisões D1–D11, D12–D19,
  D20–D26 e D27–D34; plugin EGM do Antigravity; trusts das IDEs; `mcp_config.json` global
  inválido; procedência das skills fora do lock; Postiz por canal (Servidor02); HTMLs não
  consolidados; F2/G2/H; defeitos audiovisuais de F/G; consolidação P-09/P-10.
- **Validações executadas:** `python -B tools/validate_docs.py`,
  `python -B -m unittest tools.tests.test_validate_docs`,
  `python -B -m unittest tools.tests.test_run_tests`, `python -B tools/verify_egm_install.py`
  e `git diff --check`.
- **Próxima ação segura:** revisar o relatório da AUD-02.4A e decidir D27–D34; só então
  considerar o piloto da AUD-02.4B. Nenhuma missão está autorizada a continuar sem novo
  pedido. Para retomar, seguir os 12 passos de
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). **Não** reiniciar MASTER 03A nem
  missão encerrada por registro histórico ou `execution-state.json`.

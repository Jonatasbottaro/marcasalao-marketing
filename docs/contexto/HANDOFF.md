# Handoff: retomar o projeto

## AUD-02.3R — handoff vigente (23/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. O handoff anterior
  (AUD-02.3) deixou de ser o registro vigente; históricos anteriores em
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md) e no histórico do Git.
- **Base verificada:** `main` e `origin/main` @
  `4c009a6401d2603ef3c2b832949571db3e004ac6` (PR #82 mesclada), conferida no Git nesta
  missão. A branch de trabalho continua `docs/aud-02-1-context-inventory`, na worktree
  `.workspace/worktrees/aud021-context`; o checkout principal permanece em
  `fd9d228d` (`fix/hf-first-06f5-audiovisual-recovery`) com 13 HTMLs preservados e o worktree
  `hf06f5` com 11 HTMLs, ambos intocados.
- **Entrega desta missão (AUD-02.3R / MS-TOOLS-REVIEW-2004):** revisão independente da
  AUD-02.3, correções documentais, integridade das skills, compatibilidade das IDEs e
  preparação da integração das auditorias de contexto. Relatório
  [../engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md](../engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md);
  evidências locais em `.workspace/logs/aud023r-review/` (não sincronizam).
- **Resultados principais:** `skills-lock.json` íntegro (9/9 hashes conferem com o algoritmo
  oficial documentado pelo gerador `vercel-labs/skills`, que cobre o diretório inteiro da
  skill, com CRLF→LF em texto); espelhos das 6 skills próprias com blob Git idêntico e texto
  equivalente (diferença apenas de EOL na working tree); métricas da AUD-02.2/AUD-02.3
  corrigidas em tabela reproduzível (bytes × caracteres × chars LF); plugin EGM do
  Antigravity divergente do bundle versionado (92 arquivos/601.140 B contra 87/374.753 B,
  7 skills sem `egm-lite`) e `unmatched`, com consequência operacional inconclusiva; MCP do
  Studio documentado quanto a permissões, ciclo de vida e isolamento por instância; causa da
  dificuldade de PR identificada (nenhum cliente GitHub autenticado nesta estação).
- **Estados:** `AUD-02.1`, `AUD-02.2`, `AUD-02.3` e `AUD-02.3R` estão
  `AUDITORIA_CONCLUIDA`; AUD-02.4 está apenas **proposta** (seção 20 do relatório da
  AUD-02.3R), sem autorização. MASTER 03A/03A.1 `ENCERRADA`; MASTER 04 `PARCIAL_LOCAL`;
  MASTER 04-R `VERIFICACAO_PARCIAL`; MASTER 04-R1 `AUDITORIA_CONCLUIDA`. A PR #1 permanece
  preservada e não integrada; AI Memory não foi ativado; EGM não é memória.
- **Trabalho local preservado:** HTMLs do MASTER 04 (13 no checkout principal, 11 no worktree
  `hf06f5`), scripts em `.workspace/tmp/hf-master-04/` e `.workspace/tmp/hf-master-04r/`,
  diagnóstico em `.workspace/logs/hf-master-04/`, backup
  `.workspace/archives/aud-01/20261222-0902/` (manifesto SHA-256
  `A5C70009…AECECB`) e evidências das auditorias em `.workspace/logs/aud021-context/`,
  `aud022-memory/`, `aud023-tools/` e `aud023r-review/`. `.workspace/` é local e não é fonte
  de regra nem de retomada.
- **Pendências:** PR Draft bloqueada (sem `gh`/credencial); decisões D1–D11 (AUD-02.2),
  D12–D19 (AUD-02.3) e D20–D26 (AUD-02.3R); plugin EGM do Antigravity; trusts das IDEs;
  `mcp_config.json` global inválido; procedência das skills fora do lock; Postiz por canal
  (Servidor02); HTMLs não consolidados; ausência de F2/G2/H; defeitos audiovisuais de F/G;
  investigação HyperFrames futura; consolidação de documentos históricos (P-09); decisões
  comerciais/editoriais (P-10).
- **Validações executadas:** `python -B tools/validate_docs.py`,
  `python -B -m unittest tools.tests.test_validate_docs`,
  `python -B -m unittest tools.tests.test_run_tests`, `python -B tools/verify_egm_install.py`
  e `git diff --check`; resultados na seção 17 do relatório da AUD-02.3R.
- **Próxima ação segura:** revisar o relatório da AUD-02.3R e o estado da branch/PR no Git;
  aguardar decisão do titular sobre D20–D26 e sobre a AUD-02.4. Nenhuma missão está
  autorizada a continuar sem novo pedido. Para retomar, seguir os 12 passos de
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). **Não** reiniciar MASTER 03A nem
  missão encerrada por registro histórico ou `execution-state.json`.

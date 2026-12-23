# Handoff: retomar o projeto

## AUD-02.3 — handoff vigente (23/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. O handoff anterior
  (AUD-02.2) foi substituído como registro vigente; históricos anteriores preservados em
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md).
- **Base verificada:** `main` e `origin/main` @
  `4c009a6401d2603ef3c2b832949571db3e004ac6` — **PR #82 mesclada** (entrega documental
  AUD-01/AUD-01.1/AUD-01.4), que inclui a **PR #83** (`4524f98a`), a PR #80 (`fd9d228d`) e a
  PR #79 (`dadd54cc`). O ciclo documental AUD-01 está encerrado; conferir sempre a ponta real
  no Git. A branch de trabalho continua `docs/aud-02-1-context-inventory`, na worktree
  `.workspace/worktrees/aud021-context`; o checkout principal permanece em
  `fd9d228d` (`fix/hf-first-06f5-audiovisual-recovery`) com 13 HTMLs preservados e o worktree
  `hf06f5` com 11 HTMLs, ambos intocados.
- **Entrega desta missão (AUD-02.3 / MS-TOOLS-2003):** auditoria de MCPs, skills, agentes,
  plugins, integrações, custo de contexto e compatibilidade entre IDEs — relatório
  [../engenharia-contexto/AUD-02-3-MCPS-SKILLS-E-AGENTES.md](../engenharia-contexto/AUD-02-3-MCPS-SKILLS-E-AGENTES.md),
  na branch `docs/aud-02-1-context-inventory`; evidências sanitizadas em
  `.workspace/logs/aud023-tools/` (locais, não sincronizam). A tentativa de abrir PR Draft
  depende de ferramenta/credencial indisponível nesta estação (`gh` e tokens ausentes);
  commit, push e estado da PR devem ser conferidos no Git.
- **Achados principais:** existe **um** MCP de projeto versionado
  (`tools/studio_mcp_server.py`, `video-studio-planejamento` 1.0.0, stdio, 2 ferramentas,
  opcional e sob demanda, requer Studio local); o MCP Postiz/Hermes é **externo/documentado**
  (Servidor02, loopback `127.0.0.1:4007`, chave em variável privada, 18 ferramentas, 4 canais
  sem barreira por canal) e não foi acessado; o projeto tem 31 skills (456.315 B / 447.967
  chars de `SKILL.md`), lock v2 com 9 entradas cujos hashes divergem 9/9 do SHA-256 local
  (cânone não documentado) e 22 skills fora do lock; o bundle EGM versionado está íntegro
  (87 arquivos / 374.753 B, verificador offline OK), mas o bundle instalado no Antigravity
  (92 arquivos / 601.140 B) diverge e está `unmatched`; achados `CTX-TOOLS-001+` e decisões
  D12–D19 estão no relatório. Nenhuma instalação/ativação de MCP, plugin, skill ou hook foi
  feita.
- **Estados:** `AUD-02.1 (MS-CONTEXT-2001)`, `AUD-02.2 (MS-MEMORY-2002)` e
  `AUD-02.3 (MS-TOOLS-2003)` estão `AUDITORIA_CONCLUIDA`; AUD-02.4 está apenas **proposta**
  (seção 23.3 do relatório da AUD-02.3), sem autorização. MASTER 03A/03A.1 `ENCERRADA`;
  MASTER 04 `PARCIAL_LOCAL`; MASTER 04-R `VERIFICACAO_PARCIAL`; MASTER 04-R1
  `AUDITORIA_CONCLUIDA`. A PR #1 (`codex/ai-memory-integration`) permanece preservada e não
  integrada.
- **Trabalho local preservado:** HTMLs do MASTER 04 (13 no checkout principal, 11 no worktree
  `hf06f5`), scripts em `.workspace/tmp/hf-master-04/` e `.workspace/tmp/hf-master-04r/`,
  diagnóstico em `.workspace/logs/hf-master-04/`, backup
  `.workspace/archives/aud-01/20261222-0902/` (manifesto e SHA-256) e evidências sanitizadas
  da AUD-02.1/AUD-02.2/AUD-02.3 em `.workspace/logs/aud021-context/`,
  `.workspace/logs/aud022-memory/` e `.workspace/logs/aud023-tools/`. `.workspace/` é local,
  não sincroniza e não é fonte de regra ou de retomada.
- **Pendências:** HTMLs não consolidados; ausência de F2/G2/H; defeitos audiovisuais
  conhecidos de F/G; investigação HyperFrames futura; auditoria de worktrees (20 registros na
  estação em 23/12/2026); decisões do titular sobre AI Memory/PR #1/EGM (item 14 do relatório
  da AUD-02.2) e sobre os achados `CTX-TOOLS`/D12–D19 da AUD-02.3; ausência de relatório
  dedicado 06F; consolidação de documentos históricos/planejamento (P-09); decisões
  comerciais/editoriais do titular (P-10). Ver
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validações executadas na entrega:** `python -B tools/validate_docs.py`,
  `python -B -m unittest tools.tests.test_validate_docs -v`,
  `python -B -m unittest tools.tests.test_run_tests -v`,
  `python -B tools/verify_egm_install.py` e `git diff --check`; sem suítes de
  render/audiovisual. Resultados no item 22 do relatório da AUD-02.3.
- **Próxima ação segura:** revisar o relatório da AUD-02.3 e o estado da branch/PR no Git;
  aguardar decisão explícita do titular sobre as recomendações (achados `CTX-TOOLS`, D12–D19,
  AUD-02.4). Nenhuma missão está autorizada para continuar sem novo pedido. Para retomar,
  seguir os 12 passos de [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). **Não**
  reiniciar MASTER 03A nem missão encerrada com base em registro operacional histórico ou
  artefato de execução antigo; esse registro é histórico e não autoriza nova execução.
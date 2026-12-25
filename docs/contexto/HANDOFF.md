# Handoff: retomar o projeto

## HF-FIRST-06F.5 + Higiene — handoff vigente (24/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. O histórico das
  rodadas anteriores permanece preservado em
  [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md),
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md),
  [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md) e
  [MAPA-DOCUMENTAL-HISTORICO.md](../governanca/MAPA-DOCUMENTAL-HISTORICO.md).
- **Base consolidada:** `origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6` (PR #82
  integrada; inclui PR #83 em `4524f98a` e PR #80 em `fd9d228d`), com a entrega
  `HF-FIRST-06F.5` (`374b24ee`), higiene versionada (`.gitignore` e remoção do rastreamento
  de `.hyperframes/` do V2 Compact) e esta documentação atualizada para merge autorizado na
  `main`.
- **Resumo das entregas concluídas em 24/12/2026:**
  - **Recuperação audiovisual (`HF-FIRST-06F.5`):** 13 HTMLs de V2 e V2 Compact corrigidos
    (UTF-8/PT-BR, CSS/variáveis sem vazamentos, SVGs corrigidos, GSAP seek-safe), aprovados
    em `hyperframes check --json` sem `--skip-check` (`0` erros).
  - **Validador independente (`PEND-AV-04`):** `tools/validate_hyperframes_visual.py` +
    `tools/tests/test_validate_hyperframes_visual.py` (`11/11` pass, em `FAST_MODULES`).
  - **Reconciliação R4.2:** novos hashes de V2 (`1424b2e4...`) e V2 Compact (`c1c9915b...`)
    registrados em `preset-templates.json`, `guardrails.json`, `preset-audit-expectations.ts`
    e `test_tenant_contracts.py`, preservando todos os hashes históricos e o órfão `c7c020a0`.
  - **Candidatas F2 e G2:** renderizadas em VIDEO CLEAN (`0` áudio), validadas (7/7 e 4/4
    cenas PASS) e **aprovadas visualmente pelo titular** (preservadas localmente em
    `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/`). Aprovação visual não autoriza publicação.
  - **Higiene da estação:** `<RAIZ>/.workspace/` reduzido de ~8,89 GB para ~418 MB,
    worktrees/branches/caches obsoletos removidos, checkout limpo (`git status --short`
    vazio).
- **Estados:** `HF-FIRST-06F.5` e `AUD-01.4` `ENCERRADA`; `MASTER 04` e `MASTER 04-R`
  `SUBSTITUIDA`; `AUD-02` `RECOMENDADA` (não iniciada e sem autorização).
- **Validações executadas:** `python tools/validate_docs.py` (`24/24` PASS),
  `python tools/tests/test_validate_docs.py`, `npm --prefix platform test`
  (`1.136 pass / 0 fail`), `python tools/run_tests.py --fast` (`732/733`, `0` falhas),
  `python tools/tenant_validator.py --all --json` (`5/5` OK) e `git diff --check`.
- **Próxima ação segura:** gerar preview instanciado dos presets V2 e V2 Compact com
  capturas reais do produto Marca Salão em `<RAIZ>/.workspace/` (substituindo
  `captura-placeholder.png`), aguardar decisões pendentes do titular (`c7c020a0`,
  `PEND-GIT-01`, P-10) e não iniciar `AUD-02` nem upgrade do HyperFrames (`0.9.103`) sem
  autorização explícita.

# Handoff: retomar o projeto

## Fechamento `PEND-GIT-01` + PRs #86/#87/#81/#30 — handoff vigente (25/12/2026)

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
- **Base consolidada:** `origin/main` @ `eeeb4363213a4fa73f1c4f0ffdfebbfcf5177760`
  (`HyperFrames 0.10.70`, `0` PRs abertas; o merge desta PR documental avançará a ponta da
  `main` em seguida).
- **Resumo das entregas concluídas em 25/12/2026:**
  - **Binding de mídia na Fila + `PEND-GIT-02` (`fb5d3fcd`):** staging efêmero seguro
    (`media-binding.mjs`, hashes R4.2 de V2 `5f550861...` e V2 Compact `f39e04d5...` intocados)
    e remoção definitiva do hash órfão `c7c020a0` (`0` órfãos retidos).
  - **Branch Protection `PEND-GIT-01` + PR `#86` (`a2c3ff96`):** proteção ativa e verificada na
    `main` (`strict: true`, `ubuntu-latest · HyperFrames 0.10.70` e
    `windows-latest · HyperFrames 0.10.70` com `app_id: 15368`, `enforce_admins: false`,
    `required_pull_request_reviews: null`, `required_linear_history: false`,
    `allow_force_pushes: false`, `allow_deletions: false`); job de `temporal-pilot-ci.yml`
    renomeado sem colisão com `platform-validation.yml`.
  - **Estabilização do Studio e Dependabot (`#87`, `#81`, `#30`):** alvo de toque
    `#work-renderer-select` corrigido (`85bc2417`), `vite 8.3.8 → 8.4.4` (`feb39f19`),
    `@astryxdesign/{core,theme-neutral} 0.7.16 → 0.7.29` (`eeeb4363`, observar corrida
    transitória `ERR_CONNECTION_REFUSED` no Windows se recorrer) e 11 PRs obsoletas fechadas
    preservando branches remotas (`0` PRs abertas).
- **Estados:** `HF-FIRST-06F.6`, `HF-FIRST-06F.5` e `AUD-01.4` `ENCERRADA`; `PEND-GIT-01` e
  `PEND-GIT-02` concluídas; `AUD-02` `RECOMENDADA` (não iniciada e sem autorização).
- **Próxima ação segura:** produzir a primeira campanha comercial do Marca Salão no Video
  Studio (presets V2/V2 Compact com binding de mídia e capturas reais `1920×1080` obtidas via
  `../Salao02` + Playwright — padrão `screen-capture` em [WORKFLOW.md](../../WORKFLOW.md) —
  mantendo `autoPublish: false` e VIDEO CLEAN) e aguardar decisões comerciais/editoriais `P-10`.
  Não iniciar `AUD-02` sem autorização explícita.

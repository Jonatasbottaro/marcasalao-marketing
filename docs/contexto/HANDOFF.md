# Handoff: retomar o projeto

## Binding de Mídia na Fila do Studio + PEND-GIT-02 — handoff vigente (25/12/2026)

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
- **Base consolidada:** `origin/main` @ `32bd6799ddfcc80365db737cddbf02a80d4721cb`
  (HyperFrames `0.10.70`, `HF-FIRST-06F.6`), atualizada pela branch
  `feat/hf-studio-media-binding-and-orphan-cleanup` (`0b37e239` + `47542e2b`) e pronta para
  integração na `main`.
- **Resumo das entregas concluídas em 25/12/2026:**
  - **Binding completo de slots de mídia na Fila (`0b37e239`):** módulo
    `renderers/hyperframes/adapter/media-binding.mjs` + integração `--media-bindings` em
    `studio_queue.py`, `render_hyperframes.py` e `hf_adapter.mjs`, mantendo a allowlist R4.2
    sobre o projeto original (hashes V2 `5f550861...` e V2 Compact `f39e04d5...` intocados),
    confinamento RIP-01/RIP-03 e staging efêmero sob `<RAIZ>/.workspace/tmp/`. Prova E2E HTTP
    real via Fila produziu `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/studio-e2e-v2.mp4` (`23.0s`,
    7/7 cenas PASS, `0` áudio) e `studio-e2e-v2-compact.mp4` (`13.0s`, 4/4 cenas PASS, `0` áudio)
    com copy personalizada + capturas reais distintas + logo oficial `MS` confirmados visualmente.
  - **Remoção do hash órfão `c7c020a0` (`47542e2b`, `PEND-GIT-02`):** removido da allowlist do
    tenant `marca-salao` e das expectativas de auditoria ativas (`0` órfãos retidos; todos os
    hashes `approved-current` e `historical-compat` legítimos preservados).
- **Estados:** `HF-FIRST-06F.6`, `HF-FIRST-06F.5` e `AUD-01.4` `ENCERRADA`; `PEND-GIT-02`
  concluída; `AUD-02` `RECOMENDADA` (não iniciada e sem autorização).
- **Próxima ação segura:** revisar visualmente `studio-e2e-v2.mp4` e
  `studio-e2e-v2-compact.mp4` em `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/`, decidir sobre
  `PEND-GIT-01` (checks obrigatórios na `main`) e `P-10` (decisões comerciais/editoriais). Não
  iniciar `AUD-02` sem autorização explícita.

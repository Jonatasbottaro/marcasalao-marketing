# Próximos passos

**Base verificada (Binding de Mídia na Fila + PEND-GIT-02, 25/12/2026):** `origin/main` @
`32bd6799ddfcc80365db737cddbf02a80d4721cb` (HyperFrames `0.10.70`), com o binding de slots de
mídia (`0b37e239`) e a remoção do órfão `c7c020a0` (`47542e2b`) prontos para integração na
`main`.
**Este arquivo contém só a fila vigente**; o histórico das rodadas anteriores foi preservado
em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md).

## Fila vigente (25/12/2026)

1. **Revisão visual humana dos renders E2E da Fila do Studio:** assistir
   `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/studio-e2e-v2.mp4` (`23.0s`) e
   `studio-e2e-v2-compact.mp4` (`13.0s`), renderizados 100% pela Fila de Produção oficial com
   copy personalizada, capturas reais distintas da agenda e logo oficial `MS` (sem autorizar
   publicação).
2. **Decisões do titular ainda pendentes:**
   - Ativação de checks obrigatórios na proteção da `main` (`PEND-GIT-01`, contextos exatos
     registrados em [CI-E-PRS.md](../governanca/CI-E-PRS.md)).
   - Decisões comerciais e editoriais abertas (P-10: D1–D3 de
     [checklist-decisoes-titular.md](../checklist-decisoes-titular.md), aprovação de
     campanhas reais e teste em dispositivo físico). Nada disso autoriza publicação ou
     agendamento automático.
3. **AUD-02 (`RECOMENDADA`, não iniciada e sem autorização):** auditoria de engenharia de
   contexto — memória, skills, MCP e `.ai-memory.toml` (P-06 / `PEND-CONTEXT-01`).
4. **Validação obrigatória para qualquer entrega futura:** `python tools/validate_docs.py`,
   `python tools/tests/test_validate_docs.py`, `npm --prefix platform test`,
   `python tools/run_tests.py --fast`, `node --test renderers/hyperframes/tests/security.test.mjs`,
   `node --test renderers/hyperframes/tests/registry-consumption.mjs` e `git diff --check`.

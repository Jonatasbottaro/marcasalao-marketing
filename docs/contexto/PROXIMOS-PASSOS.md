# Próximos passos

**Base verificada (HF-FIRST-06F.6, 25/12/2026):** `origin/main` @
`dd317c1e2c04fd339d4f012548dac7fce85477f2` (HyperFrames `0.10.70`), com o hardening da
branch `feat/hf-06f6-overnight-hardening` (`897a1b2c`..`fd2b4d6a`) pronto para integração
na `main`.
**Este arquivo contém só a fila vigente**; o histórico das rodadas anteriores foi preservado
em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md).

## Fila vigente pós-HF-FIRST-06F.6 (25/12/2026)

1. **Revisão visual humana dos previews reais instanciados:** assistir
   `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/preview-real-v2.mp4` (`23.0s`) e
   `preview-real-v2-compact.mp4` (`13.0s`), já com propagação de copy personalizada e
   capturas limpas da agenda (`ns001-hf-v11/assets/*.png`), sem autorizar publicação.
2. **Decisões do titular ainda pendentes:**
   - Destino do hash órfão `c7c020a063b2f24200b814ba3b5909f0930bbc0f98e0e827cef6b07bd606b60a`
     (`PEND-GIT-02`, introduzido em `0459f258` e substituído em `2bf02e7d`, atualmente
     retido como `blocked-orphan-retain`).
   - Ativação de checks obrigatórios na proteção da `main` (`PEND-GIT-01`, contextos exatos
     registrados no dossiê de 25/12/2026 e em [CI-E-PRS.md](../governanca/CI-E-PRS.md)).
   - Decisões comerciais e editoriais abertas (P-10: D1–D3 de
     [checklist-decisoes-titular.md](../checklist-decisoes-titular.md), aprovação de
     campanhas reais e teste em dispositivo físico). Nada disso autoriza publicação ou
     agendamento automático.
3. **Binding de slots de mídia pela Fila do Studio (evolução técnica futura):** a propagação
   de variáveis textuais (`--variables-file`) via Fila do Studio foi concluída em `02b55739`;
   estudar o mecanismo seguro de binding de slots de mídia (`captura-principal`,
   `selo-encerramento`) durante o render sem violar `verifyNativeProjectUnchanged`.
4. **AUD-02 (`RECOMENDADA`, não iniciada e sem autorização):** auditoria de engenharia de
   contexto — memória, skills, MCP e `.ai-memory.toml` (P-06 / `PEND-CONTEXT-01`).
5. **Validação obrigatória para qualquer entrega futura:** `python tools/validate_docs.py`,
   `python tools/tests/test_validate_docs.py`, `npm --prefix platform test`,
   `python tools/run_tests.py --fast`, `node --test renderers/hyperframes/tests/registry-consumption.mjs`
   e `git diff --check`.

# Próximos passos

**Base verificada (Upgrade HyperFrames 0.10.70, 24/12/2026):** `origin/main` @
`5b7423e5db2fadf7387e640fe17231e1616d88f8` (merge da HF-FIRST-06F.5; inclui PR #82 em
`4c009a64`, PR #83 em `4524f98a` e PR #80 em `fd9d228d`), com o upgrade do motor
HyperFrames (`0.9.103` → `0.10.70`, `dd0ea2da`) e esta atualização documental prontos para
integração autorizada na `main`.
**Este arquivo contém só a fila vigente**; o histórico das rodadas anteriores foi preservado
em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md).

## Fila vigente pós-HF-FIRST-06F.5 e higiene (24/12/2026)

1. **Preview instanciado com capturas reais do produto Marca Salão:** renderizar teste
   instanciado de `pc-saas-product-showcase-v2` e `pc-saas-product-showcase-v2-compact` em
   `<RAIZ>/.workspace/` substituindo `assets/captura-placeholder.png` e
   `assets/selo-placeholder.png` por capturas reais da interface, validando o
   `coordinate-target-zoom` e o enquadramento visual sem `--skip-check` e via
   `tools/validate_hyperframes_visual.py`.
2. **Decisões do titular ainda pendentes:**
   - Destino do hash órfão `c7c020a063b2f24200b814ba3b5909f0930bbc0f98e0e827cef6b07bd606b60a`
     (`PEND-GIT-02`, atualmente retido como `blocked-orphan-retain`).
   - Avaliação de checks obrigatórios na proteção da `main` (`PEND-GIT-01`).
   - Decisões comerciais e editoriais abertas (P-10: D1–D3 de
     [checklist-decisoes-titular.md](../checklist-decisoes-titular.md), aprovação de
     campanhas reais e teste em dispositivo físico). Nada disso autoriza publicação ou
     agendamento automático.
3. **Atualização futura das skills upstream do HyperFrames (parte remanescente de P-04):**
   o motor já foi atualizado e validado em `0.10.70` (`24/12/2026`); avaliar em etapa
   separada a atualização das skills em `.agents/skills/` (`heygen-com/hyperframes`,
   `cfaefdc5` → `f1670404`) somente com autorização explícita.
4. **AUD-02 (`RECOMENDADA`, não iniciada e sem autorização):** auditoria de engenharia de
   contexto — memória, skills, MCP e `.ai-memory.toml` (P-06 / `PEND-CONTEXT-01`).
5. **Consolidação documental remanescente (P-09) e acompanhamento de CI:** revisar aderência
   dos documentos marcados como `DESATUALIZADO`/`PENDENTE_DE_REVISAO` (`R42-*`,
   `TEMPORAL-02`, `BACKLOG.md`, `docs/hyperframes-criativo/README.md`,
   `FINALIZACAO-HYPERFRAMES-FIRST.md`), tratar `PEND-AV-01`..`03` e acompanhar os workflows
   de CI sobre a `main`.
6. **Validação obrigatória para qualquer entrega futura:** `python tools/validate_docs.py`,
   `python tools/tests/test_validate_docs.py`, `npm --prefix platform test`,
   `python tools/run_tests.py --fast` e `git diff --check`.

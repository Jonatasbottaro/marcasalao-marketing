# Próximos passos

**Base verificada (Fechamento `PEND-GIT-01` + PRs #86/#87/#81/#30, 25/12/2026):**
`origin/main` @ `eeeb4363213a4fa73f1c4f0ffdfebbfcf5177760` (`HyperFrames 0.10.70`, Branch
Protection ativa na `main`, `0` PRs abertas; o merge desta PR documental avançará a ponta da
`main` em seguida).
**Este arquivo contém só a fila vigente**; o histórico das rodadas anteriores foi preservado
em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md).

## Fila vigente (25/12/2026)

1. **Produção da primeira campanha comercial do Marca Salão no Video Studio:** criar e revisar
   a primeira campanha real utilizando os presets `pc-saas-product-showcase-v2` /
   `pc-saas-product-showcase-v2-compact` com binding de mídia na Fila de Produção, capturas
   reais da interface e política VIDEO CLEAN (`0` áudio, narração TXT separada,
   `autoPublish: false`).
2. **Decisões comerciais e editoriais do titular ainda pendentes (P-10):** D1–D3 de
   [checklist-decisoes-titular.md](../checklist-decisoes-titular.md), aprovação humana de
   campanhas reais e teste em dispositivo físico. Nada disso autoriza publicação ou agendamento
   automático.
3. **AUD-02 (`RECOMENDADA`, não iniciada e sem autorização):** auditoria de engenharia de
   contexto — memória, skills, MCP e `.ai-memory.toml` (P-06 / `PEND-CONTEXT-01`; branch remota
   `codex/ai-memory-integration` da PR `#1` preservada como referência histórica).
4. **Validação obrigatória para qualquer entrega futura:** `python tools/validate_docs.py`,
   `python tools/tests/test_validate_docs.py`, `npm --prefix platform test`,
   `python tools/run_tests.py --fast`, `node --test renderers/hyperframes/tests/security.test.mjs`,
   `node --test renderers/hyperframes/tests/registry-consumption.mjs` e `git diff --check`.

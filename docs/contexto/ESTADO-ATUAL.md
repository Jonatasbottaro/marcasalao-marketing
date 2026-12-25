# Estado atual do projeto

**Base verificada (HF-FIRST-06F.5, 24/12/2026):** `origin/main` @
`4c009a6401d2603ef3c2b832949571db3e004ac6` — merge da **PR #82**
(`docs/aud-01-documentation-governance`, AUD-01/AUD-01.1/AUD-01.4), que inclui o merge da
**PR #83** (`4524f98a7430e2751dd91ff09292fe00d9cebdee`, contratos/integridade de presets,
AUD-01.2/AUD-01.3) e o merge da **PR #80** (`fd9d228d341e0dafa9dfc53b024253245594cdee`,
HF-FIRST-06F). A consolidação audiovisual **HF-FIRST-06F.5**, a higiene versionada e esta
atualização documental estão na branch `fix/hf-first-06f5-audiovisual-recovery` (SHA de
código `374b24ee405dda1c0c831a4025756e81d026078b`), autorizada pelo titular para integração
na `main`. Conferir sempre a ponta real no Git.

**Este arquivo contém somente o estado vigente.** O histórico das rodadas anteriores foi
preservado sem reescrita em [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md); menções
antigas a PRs em Draft, bases superadas ou missões encerradas pertencem àquele registro.

## Situação vigente (24/12/2026)

- **Missões:** `AUD-01.4 (MS-MERGE-1005)` e **`HF-FIRST-06F.5`** estão `ENCERRADA` (PR #82
  integrada em `origin/main` @ `4c009a64`; `HF-FIRST-06F.5` validada em `374b24ee` e
  autorizada para merge na `main`). `AUD-01`, `AUD-01.1`, `AUD-01.2`, `AUD-01.3` e
  `MASTER 04-R1` mantêm `AUDITORIA_CONCLUIDA`; `MASTER 03A` e `MASTER 03A.1` seguem
  `ENCERRADA`; `MASTER 04` e `MASTER 04-R` foram transicionadas para `SUBSTITUIDA`
  (consolidadas e superadas pela `HF-FIRST-06F.5`). `AUD-02` permanece `RECOMENDADA`,
  **não iniciada e sem autorização**. Fonte:
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3.
- **Recuperação audiovisual concluída (`HF-FIRST-06F.5`, 24/12/2026):**
  - **13 HTMLs consolidados** em `renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase-v2/`
    (`index.html` + 7 cenas) e `pc-saas-product-showcase-v2-compact/` (`index.html` + 4 cenas):
    UTF-8/PT-BR limpo (zero `U+FFFD` e zero mojibake), remoção de chaves duplas `{{ }}` e
    tokens não interpolados (`{BG}`, `{PRIMARY}`, `{SURFACE}`, `{TEXT}`, `{MUTED}`),
    variáveis reais em `data-composition-variables` coerentes com `presets/*/1.0.0.json`,
    correção dos SVGs da agenda (`s2-agenda-problema` e `s3-agenda-solucao`), remoção do
    fallback `Arimo` sem `@font-face` e coreografia GSAP seek-safe (`waterfall-entry`,
    `spring-pop-entrance` e `coordinate-target-zoom`), com EOL `LF` consistente.
  - **Gate nativo HyperFrames sem `--skip-check`:** `hyperframes check --json` aprovado em
    ambos os projetos (`exit 0`, `ok: true`, `0` erros em `lint`/`runtime`/`layout`/`motion`/
    `contrast`/`craft`/`audio`; V2 `motion.samples=300`, `craft.samples=184`; V2 Compact
    `motion.samples=261`, `craft.samples=104`). Versão do HyperFrames mantida em `0.9.103`.
  - **Validador audiovisual independente (`PEND-AV-04`):** implementado e versionado em
    `tools/validate_hyperframes_visual.py`, com 11 testes unitários sintéticos em
    `tools/tests/test_validate_hyperframes_visual.py` classificados em `FAST_MODULES` no
    runner `tools/run_tests.py`.
  - **Reconciliação R4.2:** `platform/registry/preset-templates.json`,
    `tenants/marca-salao/guardrails.json`, `platform/tests/preset-audit-expectations.ts` e
    `tools/tests/test_tenant_contracts.py` atualizados com os novos digests
    `contentSha256 === rawSha256`:
    - `pc-saas-product-showcase-v2` (24 arquivos):
      `1424b2e435e24a3c7ff24537715a0ec3474e25d4872cf655d0fdd74027748a69`
    - `pc-saas-product-showcase-v2-compact` (18 arquivos):
      `c1c9915bb348fb13651e06fd0bf8120d647fb22710eb60110c827672b82d17a0`
    - Todos os hashes históricos foram preservados (`3620f778...` e `d4bf9ad9...`
      reclassificados para `historical-compat`; órfão `c7c020a0...` mantido como
      `blocked-orphan-retain`, pendente de decisão do titular).
- **Candidatas F2 e G2 (VIDEO CLEAN, aprovadas visualmente pelo titular):**
  - **F2** (`pc-saas-product-showcase-v2`, `1080x1920`, `h264/yuv420p`, `23.0s`,
    `audioStreams: 0`, SHA-256 `c9e77e3364ed4c57f91e279655dd7c6cc7083d3dec12fb2be132e0e3e3b7aedf`):
    **7/7 cenas PASS** no `validate_hyperframes_visual.py`.
  - **G2** (`pc-saas-product-showcase-v2-compact`, `1080x1920`, `h264/yuv420p`, `13.0s`,
    `audioStreams: 0`, SHA-256 `a09a1b5e98b7b57c1fd4a9ec5259e6e2ab87da22f4496677d629a494833c9698`):
    **4/4 cenas PASS** no `validate_hyperframes_visual.py`.
  - Artefatos locais preservados em `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/`
    (`candidata-f2-v2.mp4`, `candidata-g2-v2-compact.mp4`, `frames-f2/`, `frames-g2/`) e
    relatórios em `<RAIZ>/.workspace/logs/hf-first-06f5/`.
  - **Limites explícitos:** a aprovação visual dos templates pelo titular **não autoriza**
    publicação, agendamento ou geração automática de campanhas; os templates base mantêm
    `assets/captura-placeholder.png` e `assets/selo-placeholder.png` neutros até
    instanciação com capturas reais do produto.
- **Higiene profunda da estação e do repositório (24/12/2026):**
  - Confinamento verificado em `<RAIZ>/.workspace/`; redução de `<RAIZ>/.workspace/` de
    ~8,89 GB para ~418 MB após remoção de 21 worktrees antigas, 19 branches locais
    sincronizadas/mescladas, ferramentas portáteis redundantes e caches obsoletos (mantendo
    `<RAIZ>/.workspace/tools/ffmpeg/`, `<RAIZ>/.workspace/tools/node/`, F2/G2 e logs de
    `hf-first-06f5`).
  - Higiene versionada aplicada: `.gitignore` atualizado com padrões de cache local
    (`.abacusai/`, `**/__pycache__/`, `*.pyc`, `**/.hyperframes/cache/`,
    `**/.hyperframes/artifacts/`) e removidos do rastreamento Git os 2 arquivos de estado
    runtime em `pc-saas-product-showcase-v2-compact/.hyperframes/`.
- **Documentação centralizada (PR #82 integrada em `4c009a64`):** hub oficial
  [docs/README.md](../README.md), protocolo
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md), inventário classificado
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) (368 documentos) e validador
  `tools/validate_docs.py` (`24/24` checks PASS).
- **Pendências remanescentes abertas:** decisão do titular sobre o hash órfão `c7c020a0`
  (`PEND-GIT-02`), avaliação de checks obrigatórios na `main` (`PEND-GIT-01`), investigação
  e upgrade controlado futuro do HyperFrames (`0.9.103`, P-04), `AUD-02` (`RECOMENDADA`,
  P-06), relatório dedicado HF-FIRST-06F (P-08), consolidação documental remanescente
  (P-09), decisões comerciais/editoriais do titular (P-10) e ajustes menores `PEND-AV-01`..`03`.
  Lista completa em [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validação completa no SHA da entrega:** `npm --prefix platform test` (`1.136 pass / 0 fail`),
  `python tools/run_tests.py --fast` (`732/733`, `0` falhas, `48` módulos),
  `python tools/validate_docs.py` (`24/24` PASS), `python tools/tests/test_validate_docs.py`,
  `python tools/tenant_validator.py --all --json` (`5/5` OK) e `git diff --check`.
- **Próxima ação segura:** gerar preview instanciado dos presets V2 e V2 Compact com
  capturas reais do produto Marca Salão (em `<RAIZ>/.workspace/`) para validar o
  `coordinate-target-zoom` sobre a interface real antes de qualquer uso em campanha.

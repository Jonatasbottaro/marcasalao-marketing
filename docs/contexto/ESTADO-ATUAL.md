# Estado atual do projeto

**Base verificada (Binding de Mídia na Fila + PEND-GIT-02, 25/12/2026):** `origin/main` @
`32bd6799ddfcc80365db737cddbf02a80d4721cb` (HyperFrames `0.10.70`, merge da `HF-FIRST-06F.6`),
atualizada na branch `feat/hf-studio-media-binding-and-orphan-cleanup` com: binding seguro de
slots de mídia em staging efêmero na Fila de Produção do Video Studio (`0b37e239`, preservando
os hashes R4.2 de V2 `5f550861...` e V2 Compact `f39e04d5...` intactos) e remoção definitiva do
hash órfão `c7c020a0...` da allowlist e expectativas ativas (`47542e2b`, encerrando
`PEND-GIT-02`). Conferir sempre a ponta real no Git.

**Este arquivo contém somente o estado vigente.** O histórico das rodadas anteriores foi
preservado sem reescrita em [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md); menções
antigas a PRs em Draft, bases superadas ou missões encerradas pertencem àquele registro.

## Situação vigente (25/12/2026)

- **Missões:** `AUD-01.4 (MS-MERGE-1005)`, `HF-FIRST-06F.5` e **`HF-FIRST-06F.6`** estão
  `ENCERRADA`. `AUD-01`, `AUD-01.1`, `AUD-01.2`, `AUD-01.3` e `MASTER 04-R1` mantêm
  `AUDITORIA_CONCLUIDA`; `MASTER 03A` e `MASTER 03A.1` seguem `ENCERRADA`; `MASTER 04` e
  `MASTER 04-R` seguem `SUBSTITUIDA`. `AUD-02` permanece `RECOMENDADA`, **não iniciada e
  sem autorização**. Fonte: [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3.
- **Hardening pós-upgrade (`HF-FIRST-06F.6`, 25/12/2026):**
  - **Propagação de variáveis dinâmicas em V2/V2 Compact (`897a1b2c`):** corrigido o
    sombreamento de `window.__hfVariables` por `window.__hfVariablesByComp` no
    `@hyperframes/core@0.10.70` em todas as 11 cenas (`s1..s7` de V2 e `s1..s4` de V2
    Compact), permitindo substituição real dos 14/10 parâmetros via `--variables-file` sem
    quebrar defaults nem `hyperframes check --json` (V2 `310` samples, Compact `270`
    samples, `0` erros, sem `--skip-check`). Previews reais re-renderizados com capturas
    limpas (`ns001-hf-v11/assets/*.png` + `marcasalao-logo.png`, sem `e2e-*` ou `"A pagar"`)
    em `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/preview-real-v2.mp4` (`23.0s`, 7/7 PASS,
    `audioStreams: 0`) e `preview-real-v2-compact.mp4` (`13.0s`, 4/4 PASS,
    `audioStreams: 0`), com copy personalizada confirmada visualmente nos frames.
  - **Reconciliação R4.2 atualizada (`897a1b2c`):**
    - `pc-saas-product-showcase-v2` (24 arquivos): `contentSha256 === rawSha256 === 5f550861c7d33717380e0b43b2211f904bba1ea641e49787ce997f13b198657f`
    - `pc-saas-product-showcase-v2-compact` (18 arquivos): `contentSha256 === rawSha256 === f39e04d528513f15bc78aa899d2cab990ece1c73691d269ad5b237007c38f166`
    - Hashes anteriores (`1424b2e4...`, `c1c9915b...`, `3620f778...`, `d4bf9ad9...`)
      preservados como `historical-compat`; órfão `c7c020a0...` **removido definitivamente**
      da allowlist e expectativas ativas por autorização expressa do titular (`47542e2b`,
      `PEND-GIT-02` encerrada; `0` órfãos retidos).
  - **Paridade Windows/LF (`9d7aaf91`):** regras cirúrgicas `eol=lf` em `.gitattributes`
    para os arquivos do `hyperframes.lock.json` e ajuste `?? ""` em `styleValue` de
    `registry-consumption.mjs` para `linkedom 0.18.12`; `registry-consumption.mjs` passa
    100% no Windows (`13 checks passed; 0 fail`).
  - **Skills upstream (`9e7cbe05`):** 9 skills travadas de `heygen-com/hyperframes`
    atualizadas de `cfaefdc5` para `e81d4bad` via `npx skills update -p -y`, com
    `validate_docs.py` mantido em `24/24 PASS` (368 documentos).
  - **Binding completo de slots de mídia na Fila do Video Studio (`0b37e239`, 25/12/2026):**
    implementado `renderers/hyperframes/adapter/media-binding.mjs` e integração `--media-bindings`
    em `tools/studio_queue.py`, `tools/render_hyperframes.py` e `hf_adapter.mjs`. O adaptador
    valida primeiro o projeto nativo original contra a allowlist R4.2, valida todos os slots
    contra RIP-01/RIP-03 (bloqueando traversal, symlinks externos, URLs remotas e extensões fora
    de `.png/.jpg/.jpeg/.webp`), cria cópia de staging efêmera sob `<RAIZ>/.workspace/tmp/`,
    injeta cada slot com nome distinto (`assets/slot-<slotId><ext>`), atualiza `src` estático,
    `default` em `data-composition-variables` e `--variables-file`, limpa o staging no encerramento
    e confirma `verifyNativeProjectUnchanged` no projeto original. Prova E2E HTTP (`127.0.0.1:8881`)
    em `pc-saas-product-showcase-v2` (`23.0s`, 7/7 cenas PASS, `audioStreams: 0`,
    `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/studio-e2e-v2.mp4`) e
    `pc-saas-product-showcase-v2-compact` (`13.0s`, 4/4 cenas PASS, `audioStreams: 0`,
    `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/studio-e2e-v2-compact.mp4`) confirmou visualmente
    copy personalizada + capturas reais distintas + logo oficial `MS` renderizados 100% pela Fila.
  - **Pendências fechadas (`fd2b4d6a`):** `PEND-AV-01` (help de `--skip-check`),
    `PEND-AV-03` (qualificação WCAG vs `contrast.samples`), `P-09` (notas de consolidação
    em `docs/hyperframes-criativo/README.md` e `FINALIZACAO-HYPERFRAMES-FIRST.md`) e
    `CI-E-PRS.md` alinhado ao `HyperFrames 0.10.70`.
- **Recuperação audiovisual concluída (`HF-FIRST-06F.5`, 24/12/2026):**
  - **13 HTMLs consolidados** em `renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase-v2/`
    (`index.html` + 7 cenas) e `pc-saas-product-showcase-v2-compact/` (`index.html` + 4 cenas):
    UTF-8/PT-BR limpo (zero `U+FFFD` e zero mojibake), remoção de chaves duplas `{{ }}` e
    tokens não interpolados (`{BG}`, `{PRIMARY}`, `{SURFACE}`, `{TEXT}`, `{MUTED}`),
    variáveis reais em `data-composition-variables` coerentes com `presets/*/1.0.0.json`,
    correção dos SVGs da agenda (`s2-agenda-problema` e `s3-agenda-solucao`), remoção do
    fallback `Arimo` sem `@font-face` e coreografia GSAP seek-safe (`waterfall-entry`,
    `spring-pop-entrance` e `coordinate-target-zoom`), com EOL `LF` consistente.
  - **Motor HyperFrames atualizado (`0.9.103` → `0.10.70`, 24/12/2026):** `hyperframes` e
    `@hyperframes/producer` pinados em `0.10.70` (`puppeteer-core 25.19.0`,
    `chrome-headless-shell@158.0.8127.88` mantido no Ubuntu CI). Todos os gates locais
    passaram com `0` falhas (`smoke.sh`, `adapter-smoke.sh`, `determinism.sh` bit-a-bit
    idêntico, stills PNG post + carrossel, `ci_hyperframes_queue_proof.py`,
    `network-guard`, `security`, `hyperframes check --json` sem `--skip-check` em V2/Compact
    e `validate_hyperframes_visual.py` em F2/G2). Candidatas F2 e G2 na versão `0.10.70`
    aprovadas visualmente pelo titular; hashes R4.2 dos presets preservados intactos.
    Atualização das skills upstream `.agents/skills/` (`cfaefdc5` → `f1670404`) registrada
    como etapa separada futura.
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
- **Pendências remanescentes abertas:** avaliação de checks obrigatórios na `main`
  (`PEND-GIT-01`), `AUD-02` (`RECOMENDADA`, P-06), relatório dedicado HF-FIRST-06F (P-08),
  decisões comerciais/editoriais do titular (P-10) e persistência automática de argv em
  manifestos (`PEND-AV-02`). Lista completa em
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validação completa no SHA da entrega:** `npm --prefix platform test` (`1.136 pass / 0 fail`),
  `python tools/run_tests.py --fast` (`732/733`, `0` falhas, `48` módulos),
  `python tools/validate_docs.py` (`24/24` PASS), `python tools/tests/test_validate_docs.py`,
  `python tools/tenant_validator.py --all --json` (`5/5` OK) e `git diff --check`.
- **Próxima ação segura:** gerar preview instanciado dos presets V2 e V2 Compact com
  capturas reais do produto Marca Salão (em `<RAIZ>/.workspace/`) para validar o
  `coordinate-target-zoom` sobre a interface real antes de qualquer uso em campanha.

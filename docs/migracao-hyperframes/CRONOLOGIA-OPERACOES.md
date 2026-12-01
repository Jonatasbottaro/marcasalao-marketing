# Cronologia das operações HyperFrames (HF-001 → HF-004.2)

**Data:** 28/11/2026. Esta página consolida a sequência executada das operações
HyperFrames: o que cada uma quis fazer, o que terminou, com que evidência, em que commit,
e por que a seguinte foi necessária. **Não substitui** os documentos de cada operação — os
detailhamentos permanecem onde foram produzidos; aqui há apenas a linha do tempo e o estado
final por rodada. Problemas resolvidos continuam registrados como resolvidos, com data.

## Mapa das branches

| Branch | Worktree | HEAD verificado | Papel | Integrada à `main`? |
|---|---|---|---|---|
| `main` | checkout principal | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` | referência do projeto | — |
| `codex/operacao-resultado-26` | `.workspace/worktrees/op26` | `3cf2fdc` | base da migração (frame.md VIDEO CLEAN) | não |
| `codex/hyperframes-core-migration` | `.workspace/worktrees/hf001` | `75f8ca9add3c9f41703f9444610514c3939efef0` | HF-001 → HF-003.7 | **não** |
| `codex/hyperframes-creative-hf004` | `.workspace/worktrees/hf004` | `296c130aa0d227b18926d332eae6685a6e7fa7f0` | HF-004, HF-004.1 e HF-004.2 | **não** |

`git merge-base codex/hyperframes-creative-hf004 codex/hyperframes-core-migration` =
`75f8ca9`: a branch criativa **depende** da branch de migração. Resolver essa dependência
(PR formal, ordem de merge, rebase) é **decisão do titular** e não foi feito em nenhuma
rodada. Ver [../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md](../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md) §G.

---

## HF-001 — Migração arquitetural do motor audiovisual (27/11/2026)

| Campo | Conteúdo |
|---|---|
| Objetivo | Promover HyperFrames a motor principal de composição/renderização (MKT-VIDEO-003), preservando fábrica, FFmpeg e governança. |
| Realizado | F0–F18: runtime **0.9.103 pinado** + confinamento (`config/env.sh`, `hf.sh`, `hf-project.sh`); 25 skills oficiais; adaptador contratos→composição→render com guardrails; modalidade `hyperframes` na fila do Studio; templates por `narrativeFunction`; stills PNG; piloto HF-PILOTO-001 (post 4:5, carrossel ×4, reel 24 s); pacote de revisão F13; determinismo provado; gate CI rascunho; relatório master A–AD. |
| Commits | `89ef85f`, `5d4465c`, `3fca35a`, `d2442bc`, `8ceb8d5`, `f06c355`, `eabb13c`, `19d8430`, `51679c6`, `d0038f5` |
| Testes | `smoke.sh`, `adapter-smoke.sh`, `determinism.sh` verdes; `run_tests.py --smoke` 415/416 e `npm test` platform 1009/1017 com **falhas herdadas da base** provadas (não regressões HF-001). |
| Bloqueios | `gh` ausente (exit 127) → PRs A/B/C/D mapeados por faixa de commits com link manual; viewport nativo indisponível → sem captura visual; aprovação estética do F13 pendente. |
| Decisões | MKT-VIDEO-003 (motor principal, sem fallback silencioso); fábrica legada congelada; FFmpeg como default legado/fallback explícito. |
| Resultado | **Concluída na branch, sem merge.** Fonte: [RELATORIO-MASTER.md](RELATORIO-MASTER.md), [PLANO-DE-EXECUCAO.md](PLANO-DE-EXECUCAO.md), [EVIDENCIAS.md](EVIDENCIAS.md). |
| Por que veio a próxima | O rótulo da comparação F13 estava errado (Op24 × NS-001 v2) e precisava de correção antes de qualquer leitura visual. |

## HF-002 — Correção de rótulo na comparação F13 (27/11/2026)

| Campo | Conteúdo |
|---|---|
| Objetivo | Corrigir a identificação do MP4 de 47 s usado na comparação. |
| Realizado | **Concluído:** o vídeo de 47,0 s é **NS-001 v2 / Resultado 08 (PR #33)**, não "Op24 v2" (que é 19 s, sha `208426e2…`). Correção propagada ao pacote de revisão, às evidências e aos índices. |
| Commit | `059013d` |
| Testes | Documental; hashes reconferidos contra o `INDICE-ENTREGA` da NS-001 v2. |
| Bloqueios | Divergência de arquivo declarada (não escondida): o pacote apontava para a mídia errada. |
| Resultado | **Concluído.** Fonte: [EVIDENCIAS.md](EVIDENCIAS.md) (F13). |
| Por que veio a próxima | Faltavam provas de que o motor funcionava **pela interface** do Studio sob concorrência real, e os scripts de teste não rodavam fora do checkout principal. |

## HF-003.3 — Portabilidade dos scripts de teste (27/11/2026)

| Campo | Conteúdo |
|---|---|
| Objetivo | Fazer as suítes funcionarem em worktree e no checkout principal. |
| Realizado | **Concluído:** scripts deixaram de depender de caminho absoluto fixo. |
| Commit | `3b466a8` |
| Testes | Suítes reexecutáveis nas duas posições; evidência em [../hyperframes-criativo/PLANO-DE-TESTES.md](../hyperframes-criativo/PLANO-DE-TESTES.md) (herança). |
| Resultado | **Concluído.** Pré-requisito das provas de concorrência. |

## HF-003.4 / HF-003.5 — Concorrência, seletor de motor e exportação pela interface (28/11/2026)

| Campo | Conteúdo |
|---|---|
| Objetivo | Provar a fila sob concorrência, expor o motor na UI e exportar HyperFrames pelo painel. |
| Realizado | **Concluído:** prova dedicada `tools/ci_hyperframes_concurrency_proof.py` (dois trabalhos com mesma `idempotencyKey` → lote único `batch-b8d4644130`, 2/2 completed; lease negada a rival; 1 tentativa/item; cancelamento de pendente; recusa em `running`); controle **Motor** (HyperFrames/FFmpeg legado) gravado por `/api/works/renderer/save`; `Studio.start_export` honrando `renderer.adapter`; trabalho `hf005-interface-proof-v2` renderizado pela interface — h264 1080×1920 30 fps 14,0 s, **0 streams de áudio**, sha `c562d4668098ab0f…9573fd3`; persistência conferida após reinício do backend. |
| Commits | Conteúdo técnico dentro de `b7b86f6`/`75f8ca9` (fechamento); registro em [EVIDENCIAS.md](EVIDENCIAS.md) §HF-003.5. |
| Testes | `ci_hyperframes_queue_proof.py` e `ci_studio_queue_proof.py` verdes (5/5); fila de produção preservada (51 itens, 0 interrupted). |
| Bloqueios | `NATIVE_BROWSER_VIEWPORT_UNAVAILABLE` → teste **estrutural** por DOM/snapshot, sem captura visual nem aprovação estética. Limitação que se repete em HF-003.6 e HF-004.1. |
| Resultado | **Concluído na branch, sem merge.** Fonte: [../contexto/ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md) §Continuidade HF-003.5. |
| Por que veio a próxima | Faltava fechar a governança de prontidão de tenant, reexecutar as suítes interrompidas e revalidar o pacote visual. |

## HF-003.6 / HF-003.7 — Fechamento técnico, pacote visual e recuperação segura (28/11/2026)

| Campo | Conteúdo |
|---|---|
| Objetivo | Fechar o estado técnico da migração, revalidar o pacote de revisão e tratar um incidente de portabilidade. |
| Realizado | **Concluído:** política `DEFAULT_RENDERER_ADAPTER='ffmpeg'` + `PREFERRED_RENDERER_ADAPTER='hyperframes'` com `tenant_hyperframes_ready` (só com `frame.md` + `brand-kit.json` + `guardrails.json`; tenant incompleto é recusado; nada promovido); prova complementar `tools/ci_hyperframes_concurrency_proof2.py` verde; três suítes reexecutadas em primeiro plano (fila 9/9, mídia 44/44, templates 6/6, exit 0) depois de uma tentativa combinada morta **descartada como evidência**; ZIP visual definitivo revalidado (`hf-piloto-001-revisao-visual-hf0036.zip`, 6.380.951 bytes, sha `b7b8d710…c63d3`, 29 entradas, 28 hashes, 23 referências internas, quatro MP4 sem áudio). |
| Commits | `b7b86f6` (16 arquivos, +1.039/−17) e `75f8ca9` (registro HF-003.7) |
| Bloqueios | Sem captura visual (viewport); aprovação estética do titular **não declarada**; exceção de portabilidade do harness Bash declarada (`%TEMP%/qoder-*`, 255 itens inventariados, não removidos). |
| Decisões | HyperFrames preferencial **condicionado** à prontidão do tenant; FFmpeg continua default legado. |
| Resultado | **Concluído na branch, sem merge.** Fonte: [EVIDENCIAS.md](EVIDENCIAS.md) §HF-003.6/HF-003.7 e [../contexto/ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md) §HF-003.6/HF-003.7. |
| Por que veio a próxima | A operação criativa (HF-004) levou o motor para produção de campanha v4, stills, skills próprias, registry e integração nativa do Studio — fora do escopo da migração. |

## HF-004 — Creative Engine e campanha v4 (28/11/2026)

| Campo | Conteúdo |
|---|---|
| Objetivo | Direção criativa premium, Reel v4, post 4:5, carrossel, skills operacionais, registry, templates e integração nativa com o Video Studio. |
| Realizado | Projeto nativo `renderers/hyperframes/compositions/marca-salao/reel-v4/` (23 arquivos), cinco stills, contact sheet e comparação HF-003.6 × HF-004, seis skills próprias, ficha de componentes registry, guia do operador, plano de testes e evidências. |
| Commits | **Nenhum commit próprio:** a rodada deixou o trabalho na árvore de `codex/hyperframes-creative-hf004` sem commitar; a consolidação versionada aconteceu na HF-004.1 (`f956631`, `2c15f57`, `296c130`). Este fato é relevante para a retomada: sem esses três commits a campanha v4 existiria apenas localmente. |
| Bloqueios apurados | Regressão ampla vermelha (2 falhas de isolamento + `UnicodeDecodeError`), oclusão de número/barra nos stills, fetch externo disparado pelo fallback Arial, contratos SRT 400/404 no modo clean, peças de revisão duplicadas, hash/linhagem dos MP4 divergentes, wrappers com temporário fixo, auditoria do ZIP frágil. |
| Resultado | **Não concluída sozinha** — encerrada pela HF-004.1. Fonte: [../hyperframes-criativo/README.md](../hyperframes-criativo/README.md). |

## HF-004.1 — Resgate, correção e finalização (28/11/2026)

| Campo | Conteúdo |
|---|---|
| Objetivo | Recuperar o trabalho da HF-004, corrigir os bloqueios, provar por testes e fechar a entrega técnica portátil. |
| Realizado | **Concluído:** cinco stills refeitos offline (oclusão corrigida) e inspecionados; Arial→**Arimo local** com fetch externo eliminado e desvio documentado; contratos SRT 400/404 no modo clean; deduplicação das peças de revisão; MP4 canônico reconciliado com hash/linhagem; **inventário SHA-256 + snapshot congelado + staging + divergência + linhagem + retry** no Studio nativo; E2E nativo `studio-native-e2e-05.json` `ok=true`; composer genérico offline; prova executável e renderizada do registry (13 checks, 14 limitações; `typewriter` e `inline-highlight` de fato consumidos); governança VIDEO CLEAN; dois fixes de isolamento em `tools/tests/test_video_studio.py` (renderer explícito `ffmpeg` em fixture legado; reset do `llm-config.json` no início dos testes). |
| Commits | `f956631` (campanha v4, skills, registry, templates) · `2c15f57` (integração Studio nativo + runtime) · `296c130` (documentação, evidências, governança) — 138 arquivos, push normal, remoto em `296c130`. |
| Testes | Regressão ampla final **75 testes, 0 falhas, 1 skip** (privilégio de symlink no Windows), exit 0 (`regression-native-08.log`); **B11 resolvido** (`encoding="utf-8", errors="replace"`); `check --strict` zero erros (`film_silent`/`audio_none` esperados em VIDEO CLEAN); smoke, adapter-smoke e determinismo exit 0; skills 12/12. |
| Entrega | ZIP final `hyperframes-hf004-1-campaign-v4-final.zip` construído do HEAD commitado com árvore limpa: **12.157.887 bytes, 153 entradas, SHA-256 `8e62383e5365865bad452468f415be8cc02cff2b5ae53c1200dd7d61e526a61d`**; veredito externo `package-hf004-1-final-verification.json` `ok=true` (15 checagens, 15/15 itens obrigatórios, reel 1080×1920 30 fps 24 s com 0 faixas de áudio). |
| Bloqueios | Aprovações visual/editorial/comercial `false`; interação por clique/captura no Studio bloqueada por `NATIVE_BROWSER_VIEWPORT_UNAVAILABLE`; decisão Arial × Arimo pendente. |
| Resultado | **PARCIAL — rascunho interno.** Fontes: [../hyperframes-criativo/RELATORIO-QUALIDADE-HF004-1.md](../hyperframes-criativo/RELATORIO-QUALIDADE-HF004-1.md), [../hyperframes-criativo/HANDOFF.md](../hyperframes-criativo/HANDOFF.md). |

## HF-004.2 — Encerramento da IDE, sincronização e transferência de contexto (28/11/2026)

| Campo | Conteúdo |
|---|---|
| Objetivo | Fechamento **documental e operacional** desta estação: conferir o estado real do Git, reconciliar a documentação com os resultados executados, registrar três achados de uma revisão independente **sem corrigi-los**, inventariar os artefatos que não vão ao GitHub e preparar a retomada em outra IDE. |
| Escopo | Somente documentação e arquivos de contexto/handoff. Sem merge, deploy, publicação, instalação de dependências, atualização do HyperFrames, render longo, mudança de código de aplicação, `git reset --hard`, `git clean -fd`, force push ou alteração de worktrees alheias. |
| Realizado | Inventário Git conferido na estação (branch, HEAD local e remoto, ancestrais, worktrees, estado do checkout principal); auditoria da documentação versionada; reconciliação do estado do pacote final nas páginas que ainda o descreviam como futuro; registro de RIP-01/RIP-02/RIP-03; registro das pendências humanas, de licença, de CI multiplataforma e de integração Git; inventário dos artefatos locais; documento mestre de continuidade e prompt de retomada; commits documentais seletivos e push normal. |
| Testes | Nenhum render, nenhuma regravação de mídia, nenhuma regressão executada nesta rodada (escopo documental). |
| Resultado | Contexto técnico preservado no remoto; liberação comercial **continua bloqueada** pelas aprovações humanas. |

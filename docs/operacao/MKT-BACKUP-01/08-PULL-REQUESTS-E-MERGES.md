# 08 — Pull Requests e merges (MKT-BACKUP-01 / MKT-BACKUP-01B)

## 1. PR #61 — única PR criada e mesclada nesta missão

| Campo | Valor medido |
| --- | --- |
| Número | #61 |
| Título | docs(backup): restauracao pos-formatacao, direcao HF-FIRST-01 e estado da BK-001 |
| Base | `main` @ `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` |
| Head | `docs/restauracao-pos-formatacao-2026-12-08` @ `eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0` |
| Commits | 1 |
| Arquivos | 9 |
| Diff | +750 / −16 |
| Draft | False |
| Conflitos | nenhum (`mergeable_state=clean` na conferência imediatamente anterior ao merge) |
| Revisões | 1 (chatgpt-codex-connector[bot]: COMMENTED) |
| Mesclada | True em `2026-12-09T03:50:59Z` |
| Merge commit | `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` |

### Arquivos do diff

| Arquivo | Mudança |
| --- | --- |
| `docs/INICIO-AQUI.md` | added (+23/−0) |
| `docs/README.md` | modified (+21/−3) |
| `docs/contexto/ESTADO-ATUAL.md` | modified (+102/−3) |
| `docs/contexto/HANDOFF.md` | modified (+27/−0) |
| `docs/contexto/PROXIMOS-PASSOS.md` | modified (+41/−10) |
| `docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md` | added (+25/−0) |
| `docs/governanca/MAPA-DOCUMENTAL.md` | modified (+24/−0) |
| `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` | added (+453/−0) |
| `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | added (+34/−0) |

### Checks da head `eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0`

| Check | Status | Conclusão |
| --- | --- | --- |
| CodeRabbit | completed | skipped |
| windows-latest · HyperFrames 0.9.103 | completed | success |
| ubuntu-latest · HyperFrames 0.9.103 | completed | success |
| windows-latest · render real | completed | success |
| ubuntu-latest · render real | completed | success |
| windows-latest · render real | completed | success |
| ubuntu-latest · render real | completed | success |

`CodeRabbit` é aplicação externa e seu `skipped` não é gate; os 6 checks de CI (HyperFrames ubuntu/windows + 2× render real ubuntu/windows) concluíram `success`.

## 2. Demais PRs do repositório (60 no total)

| Estado | Quantidade |
| --- | --- |
| Abertas | 12 |
| Fechadas sem merge | 1 |
| Mescladas (histórico) | 47 |

### Abertas (nenhuma foi mesclada por esta missão)

| PR | Draft | Base | Head | Título |
| --- | --- | --- | --- | --- |
| #1 | sim | `main` | `codex/ai-memory-integration` | Configurar ai-memory e memória de regras, decisões, procedimentos e ca |
| #30 | não | `main` | `dependabot/npm_and_yarn/tools/studio/frontend/astryx-85e508778e` | build(deps): bump the astryx group across 1 directory with 2 updates |
| #31 | sim | `main` | `docs/handoff-pos-merge-pr29` | docs(contexto): handoff pós-merge do PR #29 e proposta da Etapa 2 (NS- |
| #34 | sim | `feat/ns001-studio-bella-v2` | `codex/operacao-resultado-24` | Video Studio: VIDEO CLEAN pelo painel + 4:5 nativo + guia operacional  |
| #35 | sim | `codex/operacao-resultado-24` | `codex/operacao-resultado-26` | Op 26 - Qualidade Criativa V3 do piloto (post 4:5, carrossel, reel) |
| #43 | sim | `main` | `codex/n004-campaign-readiness` | docs(homologacao): pacote N-004 de prontidão de campanhas |
| #44 | sim | `codex/n004-campaign-readiness` | `codex/ns001-v29-controlled-production` | feat(campaign): NS-001 v2.9 — produção controlada e QA visual |
| #45 | sim | `codex/ns001-v29-controlled-production` | `codex/ns001-v291-visual-refinement` | feat(campaign): NS-001 v2.9.1 — refinamento visual |
| #51 | sim | `main` | `docs/future-reanimate-001` | docs: registrar roadmap futuro Reanimate (MKT-FUTURE-REANIMATE-001) |
| #58 | sim | `main` | `feat/r4-primeira-campanha-piloto` | R4 — primeira campanha comercial candidata (pacote para avaliação) |
| #59 | sim | `feat/r4-primeira-campanha-piloto` | `feat/r41-refinamento-motion-comercial` | R4.1 — Candidato C — Motion Comercial (refinamento do B, empilhado na  |
| #60 | não | `main` | `dependabot/npm_and_yarn/tools/studio/frontend/vite-8.4.1` | build(deps-dev): bump vite from 8.3.8 to 8.4.1 in /tools/studio/fronte |

### Fechada sem merge

- #39 — chore(deps-dev): bump vite from 8.3.8 to 8.4.0 in /tools/studio/frontend (head `dependabot/npm_and_yarn/tools/studio/frontend/vite-8.4.0`)

## 3. PRs com CI vermelho (não mescladas, decisão do titular)

- **#34** (`codex/operacao-resultado-24`, base `feat/ns001-studio-bella-v2`, Draft, head `2bb1414e…`) — 10 checks `failure`: Node 22, Node 24, Astryx Studio Frontend e render real (2× cada, ubuntu e windows); `mergeable_state=unstable`.
- **#35** (`codex/operacao-resultado-26`, base `codex/operacao-resultado-24`, Draft, head `3cf2fdc4…`) — 4 checks `failure`: render real (2× ubuntu, 2× windows); `mergeable_state=unstable`.

Ambas permanecem **preservadas remotamente** e **não** foram mescladas: a missão proíbe mesclar implementação incompleta e contornar CI.

## 4. Regras aplicadas

- Merge somente após todos os gates M01–M17, com re-conferência da head e da base imediatamente antes do merge.
- PRs Draft não foram un-Draft por esta missão, exceto a #61, que já estava pronta para revisão e era exclusivamente documental.
- Nenhuma PR foi fechada, editada ou removida por esta missão.
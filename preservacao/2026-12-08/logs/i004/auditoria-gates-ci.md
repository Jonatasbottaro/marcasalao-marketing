# I-004 — Auditoria dos gates de CI (sem alterar workflows)

Data: 2026-12-02 · Fontes: API GitHub (check-runs por head, runs por workflow/janela), leitura dos
6 workflows em `.github/workflows/` @ 58b3baf (idênticos à main nas áreas auditadas), evidências locais.
Classificações: **falha real** / **falha ambiental** / **skipped** / **não disparado** / **aprovado** / **sem cobertura**.

## Mapa de workflows (6 arquivos, 8 gates lógicos)

| Workflow | Gates lógicos | Trigger | Filtro de paths |
|---|---|---|---|
| hyperframes-validation.yml | HyperFrames validation | pull_request + dispatch | nenhum |
| platform-validation.yml | Platform validation | push + PR + dispatch | platform/**, próprio yml |
| studio-frontend-ci.yml | Studio frontend | push + PR + dispatch | tools/studio, platform, próprio yml |
| local-render-validation.yml | Render local + **Workspace doctor** + **Release audit** (passos `release_check`, `test_workspace_doctor`, `release_audit --strict`, linhas 121-152) | push + PR + dispatch | tools/**, platform/**, schemas/**, tenants/**, deliveries/**, docs/**, tests/e2e/** etc. |
| temporal-pilot-ci.yml | Temporal pilot | push + PR + dispatch | orchestration/temporal/**, doc TEMPORAL-01, próprio yml |
| video-preview.yml | Video preview | push (mp4 em 02-reels-shorts) + release created | 02-reels-shorts/*.mp4 |

## Resultados reais por head (consulta final)

### main pós-#40 — a89604c5 (merge commit I-002, 18:05Z)
| Gate | Estado | Classificação |
|---|---|---|
| Studio frontend | win+ubuntu success | aprovado |
| Render local (render real) | win+ubuntu **in_progress** no fechamento deste registro | pendente (watcher) |
| Platform validation | não consta em check-runs | não disparado (diff da #40 não toca platform/**) |
| HyperFrames validation | não consta | não disparado (sem trigger push; só PR/dispatch) |
| Temporal pilot | não consta | não disparado (paths) |
| Video preview | não consta | não disparado (sem mp4 novo/release) |
| Workspace doctor / Release audit | dentro do render real | pendente junto |

### PR #41 — head 108a1146 (rebase server-side pós-#40)
Runs push 18:05Z (46935591037/060/983) + pull_request 18:16Z (46937759666/760145/59860/59823):
| Gate | Estado | Classificação |
|---|---|---|
| Platform validation | 8/8 success (2 eventos × 2 OS × Node 22/24) | aprovado |
| HyperFrames validation | 2/2 success (PR) | aprovado |
| Studio frontend | 4/4 success | aprovado |
| Render local | 4 **in_progress** (2 eventos × 2 OS) | pendente (watcher) |
| Temporal pilot | não disparado | não disparado (diff não toca orchestration/temporal/**) |
| Video preview | não disparado | não disparado |
| Workspace doctor / Release audit | dentro do render real | pendente junto |
Histórico da branch: push 12:56Z (5eb105c6) teve render real **failure** — corrigido por pushes posteriores
(13:18Z 66ce21b0 success); 2 runs cancelled por concurrency (05:45/10:58Z), comportamento esperado do gate.

### PR #46 — head fa015939 (dispatch manual, sem runs pull_request)
| Gate | Estado | Classificação |
|---|---|---|
| HyperFrames validation | dispatch 46936474343: win+ubuntu success | aprovado |
| Render local | dispatch 46933100048: win+ubuntu success | aprovado |
| Platform / Studio frontend | não disparados | não disparado (sem evento PR; paths do push não cobertos) |
| Temporal / Video preview | não disparados | não disparado |

### PR #47 — head 58b3bafe (branch real: codex/hf006-hyperframes-production-consolidation)
| Gate | Estado | Classificação |
|---|---|---|
| HyperFrames validation | dispatch 46936484118: win success / **ubuntu FAILURE** (job 143659417000, teste G7) | **falha real de código** — hash G7 dependente de plataforma (ver g7-platform-hash.md); bloqueante |
| Render local | push 46933056314: win+ubuntu success (push anteriores 17:04/17:08Z failure, corrigidos) | aprovado |
| Platform / Studio frontend | não disparados | não disparado |
| Temporal / Video preview | não disparados | não disparado |

### Últimas execuções reais dos gates não disparados nas PRs
- **Temporal pilot**: 17 runs totais; última 23/11/2026 01:20Z, push main 423f720e, **success**. Sem cobertura nova desde então; nenhuma PR atual toca o piloto → classificação "não disparado", não "sem cobertura" histórica.
- **Video preview**: 2 runs totais; ambas 09/10/2026, release/push `v0.1-demo-link-agendamento`, **success**. Gate de release; não disparado desde então.

## Gates locais (estação Windows, checkout principal e worktree i004-e2e)

| Gate | Resultado | Classificação |
|---|---|---|
| Suíte `test_studio_queue` (REQUIRE_RENDER=1, worktree #47) | **12/12 OK**, 355,9 s, EXIT=0 (`e2e/suite-studio-queue.log`) | aprovado |
| Suíte `test_video_studio` (worktree #47) | **55 testes OK (1 skip)**, 543,5 s, EXIT=0 (`e2e/suite-video-studio.log`) | aprovado; skip documentado da suíte |
| `adapter-smoke.sh` (worktree #47, Node 26 sistema) | **PASS completo**: render 1080x1920 14,0 s 0 áudio; guardrails negativo bloqueia; hash allowlist ok / mutado+remoto exit 3 (`e2e/adapter-smoke.log`) | aprovado |
| `workspace_doctor --check` (evidência N-002, revalidada por partes nesta operação) | exit 1: 8 erros MIDIA_ORFA + 84 archives ausentes + estado de estação | **falha ambiental/estado da estação**, não regressão de PR; 8 órfãs investigadas sem remoção (midias-orfas.md) |
| `release_audit --strict` | evidência n001/release_audit-2026-12-01.json; archives resolvidos pela raiz principal; clone limpo não comprova MP4s | parcial — limitação documentada (P1) |
| Node 22 portátil da estação | mata processos Chrome (0x80000003); Node 26 do sistema funciona | **falha ambiental da estação** — não é defeito das PRs; CI Ubuntu Node 22 verde |

## Anomalias e backlog (sem corrigir workflows nesta auditoria)
- **I-17 (P2)**: zero runs `pull_request` para #46/#47 apesar de trigger intacto e outras PRs draft do mesmo dia
  disparando normalmente (16 runs PR em 02/12, nenhuma hf006). Causa não determinada; cobertura suprida por dispatch.
- **I-18 (P1)**: G7 platform-hash da #47 — correção de código na própria PR (fora do escopo desta operação).
- **I-19 (P2)**: `docs/**` no filtro do render real dispara renders caros para mudanças documentais (herdado; registrado na N-002).
- **I-20 (P2)**: 21 referências `uses:` por tags mutáveis, nenhuma por SHA; main sem required checks (opção C) — risco supply chain/governança.
- **I-21 (P3)**: filtro `head_sha`/`branch` da API de runs não confiável para varredura (usar check-runs por commit + jobs→run).
- **I-16 (P2)**: destino das 8 mídias órfãs (midias-orfas.md) — decisão do titular.
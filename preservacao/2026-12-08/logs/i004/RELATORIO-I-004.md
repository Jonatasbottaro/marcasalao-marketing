# OPERAÇÃO I-004 — Consolidação técnica e preparação da v1
Relatório consolidado · Execução de 02/12/2026 · IDE 1 · raiz `<RAIZ>` = checkout principal desta estação
Evidências brutas: esta pasta (`.workspace/logs/i004/`). Arquivos transitórios não foram versionados.

## A. Estado Git e PRs (verificado por API em 02/12, ~19:00Z)

- `origin/main` = `a89604c` "Merge pull request #40"; remoto sincronizado por `git fetch --prune`.
- PR #40 (I-002): **mesclada** (merge commit `a89604c5`, 18:05Z). Branch `codex/nightly-consolidation-20261130` preservada.
- PR #41 (N-003): aberta, head `108a1146`, base `main`, Draft. Status em `parecer-i003-pr41.md` + seção C.
- PR #43/#44/#45 (pilha N-004/Op-26/Op-25): abertas, Draft — sem merge (proibido nesta operação).
- PR #46 (HF-006 Trilha A): aberta, head `fa015939`, base `main`, Draft.
- PR #47 (HF-006 Trilha B): aberta, base `codex/hf006-trilha-a`, Draft. **Head mudou durante a operação**: `58b3baf` (auditado no E2E) → `68761d8b` (trabalho da IDE 2). No novo head, o gate `HyperFrames 0.9.103` do **ubuntu já aparece success** (G7 aparentemente corrigido); `windows HF` e os `render real` seguem em execução. A auditoria vale para o commit auditado; revalidação do head definitivo é da IDE 2.
- PR #39/#30 (bumps Vite/astryx, nondraft): não tocadas.
- Worktree `i004-e2e` em `58b3baf`, `git status` limpo (nenhum arquivo rastreado alterado nesta operação).

## B. I-002 — resultado (PR #40)

- Merge commit `a89604c5` integrado à main às 18:05Z, conforme autorização exclusiva da I-002.
- Checks pós-merge em `a89604c`: 4/4 success — `Astryx Studio Frontend` ubuntu+windows, `render real` ubuntu+windows (evidência `main-postmerge-checks.json` em `.workspace/logs/i004/`).
- Branch preservada; nenhum patch cosmético de whitespace aplicado; nenhuma outra PR tocada.

## C. I-003 — parecer de prontidão (PR #41, sem merge)

- Rebase server-side `66ce21b` → `108a1146`; diff incremental de 31 arquivos (+2955/−65) verificado como
  idêntico em conteúdo ao head anterior (conferência byte a byte no parecer).
- Checks em `108a1146`: **18/18 success** (snapshot `pr41-checks-final.json`). Os 4 `render real` concluíram
  verdes: ubuntu 18:41Z e 19:18Z; windows 19:03Z e 19:28Z (detalhes e durações no anexo do parecer e em
  `pr41-render-watch.log`).
- Veredito: **pronta** — condicionada apenas à autorização explícita do titular para o merge. Procedimento de
  integração segura documentado no parecer (un-Draft por GraphQL somente com autorização; merge commit;
  sem patch cosmético). **Nenhum merge executado.**

## D. Compatibilidade #46/#47 (matriz)

Fonte: `matriz-pr46-47.md`. Resumo:

- #46 (`fa015939`, base main): 4/4 CI success (HyperFrames dispatch 46936474343; render 46933100048).
- #47 (`58b3baf`, base trilha A): 3/4 — render real ubuntu+windows success; **gate HyperFrames ubuntu falhou**
  (job 143659417000) por divergência de hash do projeto nativo (**G7**).
- Matriz de requisitos da I-004: seleção explícita de HyperFrames, contrato compatível, versão do renderer no
  manifesto (0.9.103), ausência de fallback silencioso, VIDEO CLEAN, guardrails multi-tenant, segurança de assets,
  integração Studio/fila — **todos atendidos** no código auditado.
- Dependência: merge obrigatório na ordem **#46 → #47**. Simulações de merge limpas (73ee6a9b; e com #41 108a1146 → c76ea68a).
- Causa do G7: `hashPayload` em `renderers/hyperframes/adapter/native-project.mjs` (~linha 204) normaliza
  CRLF→LF apenas para a regex `TEXT_FILE` (`.html|css|json|txt|md|svg|xml|webmanifest`); `vendor/gsap.min.js` fica
  fora → CRLF no Windows (`core.autocrlf`) produz pin diferente do Ubuntu. Reprodução e log em `g7-platform-hash.md`,
  `hf007-ubuntu-fail.log`.

## E. Teste E2E Video Studio (isolado, sem publicação)

Driver: `e2e_driver.py` no worktree `i004-e2e` (base #47 `58b3baf`), servidor real `tools/video_studio.py --port 8799`,
tenant `marca-salao`, fixture `tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json`, perfil
`instagram-reels-video`. **26 passos registrados, 0 falhas** (`e2e/steps.json`, `e2e/driver.log`).

Resultados verificáveis:

1. Readiness ok (Python 3.15.2, Node v26.13.1, ffmpeg 9.1) — `01-readiness.json`.
2. 5 tenants válidos; `marca-salao` com `hyperframesReady=true`; seleção efetiva (`02-*.json`).
3. Work criado com pedido audiovisual; renderer salvo `hyperframes/native` (`03/04-*.json`).
4. Preflight + preview do contrato ok, sem render (`05-*.json`).
5. Enfileirado e concluído; manifesto com `renderer: hyperframes 0.9.103`, `captionsMode: clean`
   (`06/07/09-*.json`).
6. Vídeo golden: h264 1080×1920, **22,0 s, 0 faixas de áudio** (`10-ffprobe-golden.json`, `golden-hf.mp4`).
7. Falha controlada: projeto nativo adulterado → `EXPORT_FAILED / NATIVE_PROJECT_HASH_NOT_ALLOWED` (exit 3),
   sem fallback (`12-item-falha.json`).
8. Sem fallback silencioso: nenhuma entrega HF ou FFmpeg para o work 2 no estado falho.
9. Retry: `useCurrent=false` → 409 `NATIVE_PROJECT_DIVERGENCE` (canUseCurrent=true); `useCurrent=true` aceito.
10. **Defeito encontrado (I-22)**: o render de recuperação concluiu com sucesso (stdout completed, entrega válida),
    mas o item ficou preso em `running` >900 s; staging não removido → `_execute_item` bloqueado na finalização;
    `_worker_loop` engole exceções (`except Exception: pass`). Recuperação comprovada via `recover_on_startup`
    após restart do servidor isolado: item `completed`, `deliveryVersionId=hyperframes-instagram-reels-video-v1-f7074e7b`.
    Detalhes, hipóteses e evidência: `e2e/defeito-fila/README.md`.
11. Recuperado: manifesto hyperframes 0.9.103; vídeo h264 1080×1920, 22,0 s, 0 áudio (`13-*.json`).
12. Revisão: peça `hyperframes:instagram-reels-video` status `pending_review`, `selectedInDraft=true` (`15-review.json`).
13. Nada foi publicado, agendado ou enviado ao Postiz; nenhum conteúdo comercial novo criado.

## F. Estado HyperFrames

- Runtime fixado em **0.9.103** (0.10.10 disponível — não atualizado, conforme limite). `adapter-smoke` PASS
  (`e2e/adapter-smoke.log`). Chrome de sistema 158.0.8127.89.
- Node portátil 22 desta estação quebra processos filhos do Chrome (0x80000003); E2E/CI local usa Node 26 de sistema.
- Composição NS-001 HF v1 **não modificada** (limite da operação); renderer nativo validado no E2E.
- Suítes locais: `studio-queue` 12/12 (355,9 s), `video-studio` 55 OK +1 skip (543,5 s), ambas exit 0.

## G. Cobertura de CI (6 workflows → 8 gates lógicos)

Fonte: `auditoria-gates-ci.md`. Classificação:

| Gate | Workflow | Disparo | Último resultado real | Classificação |
| --- | --- | --- | --- | --- |
| HyperFrames 0.9.103 | hyperframes-validation.yml | `pull_request` (sem filter) + dispatch | main sem push-run; PRs ok salvo G7 na #47 | Real; falha real G7 |
| Platform validation | platform-validation.yml | paths `platform/**` | só dispara quando toca platform | Real; cobertura por path |
| Studio frontend | studio-frontend-ci.yml | paths frontend | success pós-merge main | Real |
| Render local | local-render-validation.yml | paths amplos (tools/platform/schemas/tenants/deliveries/docs/tests) | success pós-merge main | Real |
| Workspace doctor | local-render-validation.yml (linhas 121–152) | idem | exit 1 em estação (estado de mídias órfãs) | Real; estado = I-16 |
| Release audit | idem | idem (strict) | parcial: 1 falha higiene_git (órfãs) | Real; estado = I-16 |
| Temporal pilot | temporal-pilot-ci.yml | paths `orchestration/temporal/**` | último 23/11 success | Não disparado recentemente |
| Video preview | video-preview.yml | push mp4 em `02-reels-shorts` + release | último 09/10/2026 | Sem cobertura recente |

- Anomalia registrada (I-17): zero runs `pull_request` para branches hf006 mesmo com trigger íntegro; consulta por
  branch/head_sha não confiável; método confiável = check-runs do commit → job → run.
- Nenhum workflow foi alterado durante a auditoria.

## H. Riscos

- **R1 (P1)**: liveness da fila do Studio — item pode ficar `running` indefinidamente até restart (I-22).
- **R2 (P1 para HF)**: G7 — hash de projeto nativo diverge entre Windows/Ubuntu e quebra o gate HyperFrames. **Em correção pela IDE 2**: no head `68761d8b`, o gate ubuntu passou; falta fechar windows + render real.
- **R3**: gates por path filter deixam áreas sem validação completa em PRs mistos.
- **R4**: branch protection sem required checks (opção C, enforce_admins on) — nada impede merge com check vermelho.
- **R5**: 21 refs `uses:` por tag mutável (supply chain) — pin por SHA recomendado.
- **R6**: docs de contexto A-04/A-05 desatualizadas na main (achado do pacote HF Stack).
- **R7**: PR #47 com head móvel (IDE 2 ativa) — qualquer auditoria pode envelhecer; revalidar no head definitivo.
- **R8**: dependência empilhada #46→#47; #46 segue Draft.
- **R9**: duração dos `render real` (36–72 min, windows o mais lento) alonga o ciclo de validação; sem
  `timeout-minutes` explícito no workflow (vale o default de 360 min).

## I. Bloqueadores

- Para o gate HyperFrames estável cross-platform: **G7** (correção na IDE 2/#47).
- Para publicação de campanha: fora de escopo desta operação (vedado).
- Nenhum bloqueador para a consolidação documental/técnica da v1 além dos itens acima.
- Mídias órfãs: **não bloqueiam** a v1 (higiene de release apenas; I-16).

## J. Checklist de lançamento v1

| Item | Classificação | Evidência |
| --- | --- | --- |
| Main consolidada (I-002) | **Pronto com evidência** | `a89604c`, 4/4 checks success pós-merge |
| N-003 (#41) pronta para integrar | **Pronto com evidência** (merge exige autorização) | `108a1146` com 18/18 checks success, incl. 4 render real |
| Pipeline HF nativo funcional | **Parcial** | E2E completo 0,9.103; bloqueado p/ CI estável por G7 |
| Contrato compose/check/preflight/preview | **Pronto com evidência** | passos 04–05 do E2E |
| Fila de produção com liveness | **Parcial** | fluxo golden/falha/retry ok; defeito I-22 (sem watchdog) |
| Política VIDEO CLEAN | **Pronto com evidência** | 2 entregas ffprobe 0 áudio; TXT narração presente; captionsMode clean |
| Sem fallback silencioso | **Pronto com evidência** | passo 14 do E2E |
| Guardrails multi-tenant | **Pronto com evidência** | tenant select + readiness; release audit 5/5 tenants válidos |
| Gates CI mapeados e verdes na main | **Parcial** | 8 gates mapeados; cobertura por path; video-preview/temporal sem uso recente |
| Branch protection / supply chain | **Parcial** | protegida sem required checks; 21 refs mutáveis |
| Governança documental (A-04/A-05) | **Parcial** | pendência documental identificada, não corrigida aqui |
| Mídias órfãs (higiene de release) | **Não bloqueia v1** | 8 arquivos investigados e preservados (I-16) |
| Release audit strict | **Parcial** | falha única esperada = higiene_git (órfãs) |
| Publicação/agendamento de campanha | **Fora de escopo** | vedado nesta operação; Postiz intocado |

## K. Próximas implementações (backlog priorizado)

- **I-22 (P1)** — liveness/observabilidade da fila Studio: heartbeat por attempt, watchdog de itens `running`
  com pid morto em runtime (não só no startup), logging estruturado no worker (substituir `except Exception: pass`).
- **G7 (IDE 2)** — correção em curso: gate HyperFrames ubuntu já success no head `68761d8b`; fechar windows
  (HF + render real) e revalidar o head definitivo da #47.
- **I-16** — mídias órfãs: reintegrar 2 MP4 ao manifesto ativo; 6 PNG preservar/arquivar com autorização.
- **I-17** — anomalia de triggers `pull_request` para branches hf006; investigar filtros do GitHub ou nomes.
- **I-18** — gates por path: rodar conjunto completo no merge train/release candidate.
- **I-19** — video-preview: definir gatilho manual para release candidates.
- **I-20** — temporal-pilot: cadência manual ou dispatch no release.
- **I-21** — pinar as 21 refs `uses:` por SHA.
- **Docs A-04/A-05** — corrigir docs de contexto (PR documental próprio, fora desta operação).
- **#41** — verificada pronta (18/18 checks); merge somente com autorização específica do titular
  (procedimento no parecer).
- **#46→#47** — manter ordem de integração; #46 aguarda liberação da IDE 2.

## L. Handoff

- Escopo desta operação encerrado sem merge de #41/#43/#44/#45/#46/#47 e sem tocar a produção HF-007 da IDE 2
  nem a NS-001 HF v1.1. Nenhuma publicação/agendamento.
- Evidências persistidas em `.workspace/logs/i004/` (não versionadas). Relatório de auditoria de gates, matriz
  #46/#47, órfãs, parecer #41, E2E completo e defeito I-22 estão na mesma pasta.
- Worktree isolado `i004-e2e` será removido ao final (registro via `git worktree remove`); servidor 8799 será
  encerrado. Nenhum artefato necessário ficou apenas em diretório externo à raiz.
- IDE 2 deve: corrigir G7 no head vigente da #47, reexecutar gates e, quando liberar, integrar #46 → #47.
- IDE 1 (próxima sessão): acompanhar `pr41-render-watch.log`; se os 3 render real concluírem verdes, o parecer
  passa a "pronta" — o merge continua exigindo autorização do titular.

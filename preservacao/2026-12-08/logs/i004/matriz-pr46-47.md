# I-004 — Matriz de integração e risco: PRs #46 / #47 (auditoria, sem merge)

Data: 2026-12-02 · Fontes: leitura de código no worktree `i004-e2e` @ 58b3baf, simulações de merge,
check-runs e logs de jobs reais da API GitHub. Evidências: `pr46-47-checks.json`, `pr46-47-runs.json`,
`hf007-ubuntu-fail.log`, `g7-platform-hash.md`, `e2e/adapter-smoke.log`.

## Estado remoto (consulta final desta operação)

| PR | Título | Base | Head | Draft | Mergeable | CI final |
|---|---|---|---|---|---|---|
| #46 | HF-006 Trilha A — auditoria do pipeline e roteamento explícito de motor | main | fa015939d1 | sim | clean | **4/4 success** (HF dispatch 46936474343 win+ubuntu; render real 46933100048 win+ubuntu) |
| #47 | HF-006 Trilha B — composição nativa NS-001 HF v1 + gates G7 | codex/hf006-trilha-a (empilhada na #46) | 58b3bafec9 | sim | clean | **3/4 success, 1 failure** — ubuntu HF gate (job 143659417000): teste G7; render real win+ubuntu success |

Anomalia investigada a fundo: nenhuma run `pull_request` para #46/#47 (somente `workflow_dispatch`/`push`).
Fatos verificados: (a) o trigger `on: pull_request` está intacto e idêntico ao da main nas duas heads
(`git diff origin/main...58b3baf -- .github/workflows/` vazio); (b) outras PRs draft do mesmo dia
(#41 n003, n004, ns001-v29/v291) geraram 16 runs `pull_request` em 02/12 — zero delas para as branches hf006;
(c) as runs existentes das hf006 são push (17:04/17:08/17:22Z, branch real da #47 =
`codex/hf006-hyperframes-production-consolidation`) e dispatch manual (17:23/18:11Z);
(d) não há runs canceladas ocultas — a varredura por janela de criação retornou somente 4 runs.
Causa não determinada com a evidência disponível (hipóteses: runs suprimidas/apagadas no lado GitHub;
audit log indisponível neste plano). Cobertura real existiu pelos dispatches. Backlog I-17, sem alterar workflows nesta auditoria.

## Conformidade verificada no código (ambas as PRs)

| Requisito do prompt | Resultado | Evidência |
|---|---|---|
| Seleção explícita do HyperFrames | OK — `renderer.adapter='hyperframes'` explícito; fila roteia por modalidade | `tools/video_studio.py` dispatch 2320-2410; E2E passos 04-06 |
| Compatibilidade de contrato | OK — VideoRequest schemaVersion 1, perfis, preview compose+check sem render | `05-preflight.json`, `05-hf-preview.json` (verdict ok, rendered:false) |
| Versão do renderer no manifesto | OK — runtime fixado 0.9.103; manifesto registra adapter+version | `04-hf-readiness.json`; manifesto do delivery (passo 10) |
| Sem fallback silencioso | OK — hash fora da allowlist → exit 3 `NATIVE_PROJECT_HASH_NOT_ALLOWED`; dependência remota → exit 3; nenhuma entrega ffmpeg alternativa | adapter-smoke negativos; E2E passos 12/14 |
| VIDEO CLEAN | OK — `captionsMode` forçado `clean` no dispatch; ffprobe 0 áudio | smoke (1080x1920, 14.0 s, 0 áudio); E2E passo 11 |
| Guardrails multimarca | OK — tenant readiness exige frame.md+brand-kit+guardrails; claim proibida bloqueia | smoke negativo GUARDRAILS_VIOLATION; `/api/tenants` (4 tenants não prontos bloqueados) |
| Segurança de assets | OK — hashNativeProject rejeita symlink, congela snapshot, divergência detectada | `native-project.mjs`; teste 08 da suíte de fila (12/12 OK) |
| Integração Studio/fila | OK — create→renderer/save→preflight→preview→enqueue→retry→review | E2E ao vivo (driver) + suíte `test_studio_queue` 12/12 OK em 355,9 s |

## Bloqueio real da #47 — G7 dependente de plataforma (defeito de código, não ambiental)

- `hashPayload` (`renderers/hyperframes/adapter/native-project.mjs:204-210`) normaliza CRLF→LF somente para
  `TEXT_FILE = /\.(?:html?|css|json|txt|md|svg|xml|webmanifest)$/i` — **`.js` fica fora**.
- `vendor/gsap.min.js` é LF no Git; checkout Windows com `core.autocrlf=true` materializa CRLF.
- O pin G7 `05f2d153…` corresponde à variante CRLF (Windows); no Ubuntu (LF) o hash calculado é `8a9dfe86…` → teste G7 falha.
- Simulação reproduziu os dois hashes (`hash-sim.py`); log real do job ubuntu confirma a falha.
- Classificação: **falha real de código da PR #47 — bloqueante para integração**. Correções possíveis (A: incluir `.js` na
  normalização; B: pin duplo por plataforma; C: `.gitattributes` eol=lf para o vendor) documentadas em `g7-platform-hash.md`.
  Nenhuma aplicada (limite: não alterar código/branches das PRs #46/#47).
- `.gitattributes` atual não cobre `renderers/hyperframes/compositions/**` nem o vendor (check-attr: unspecified).

## Dependência e ordem de integração

1. **#40 já mesclada** (I-002, merge commit a89604c5, 18:05Z) — base comum.
2. **#41** (N-003) — independente de #46/#47 em conteúdo; retarget para main já aplicado server-side;
   diff incremental byte-idêntico; parecer próprio (I-003). Sem conflito com #46/#47 nas simulações.
3. **#46 antes de #47 — obrigatório**: #47 é empilhada sobre `codex/hf006-trilha-a`; o head 58b3baf contém #46.
   Mesclar #47 antes de #46 ou sem retarget arrastaria a base errada.
4. **#47 somente após corrigir o defeito G7** e obter HF gate verde nos dois OS.
5. Simulações de merge (árvores sintéticas, sem tocar branches): main+#46+#47 → tree 73ee6a9b limpa;
   main+#41+#46+#47 → tree c76ea68a limpa. Nenhum conflito textual.

## Riscos residuais (registrados, não explorados)

| Risco | Severidade | Observação |
|---|---|---|
| G7 pin dependente de plataforma | **P0 integração #47** | defeito real; bloqueia merge |
| Tags mutáveis em `uses:` (21 refs, nenhuma por SHA) | P1 supply chain | herdado da main; sem required checks (opção C) |
| Zero runs `pull_request` em #46/#47 | P2 governança | cobertura existiu por dispatch; causa a investigar |
| Node 22 portátil desta estação mata processos Chrome (0x80000003) | P2 ambiental | não é defeito das PRs; CI Ubuntu Node 22 funciona; E2E local usou Node 26 do sistema |
| Runtime 0.9.103 fixado vs 0.10.10 disponível | P2 decisão | não atualizar sem motivo comprovado (limite do prompt) |
| Multitrack Hub ainda não VIDEO CLEAN (4 manifestos AAC) | P1 fora do escopo destas PRs | registrado na N-002 |

## Conclusão da auditoria
- **#46: apta tecnicamente** (4/4 CI verde, código conforme, simulação limpa). Merge NÃO executado (limite do prompt).
- **#47: bloqueada** pelo defeito G7 ubuntu. Dependência #46→#47 confirmada. Merge NÃO executado.
- Integração #40→#41 não altera o conteúdo de #46/#47 (simulação com #41 limpa); após #41, revalidar CI das heads.
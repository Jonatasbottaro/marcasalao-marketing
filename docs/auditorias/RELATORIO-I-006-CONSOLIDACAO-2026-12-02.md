# RELATÓRIO I-006 — Consolidação da main, PR #41 e preparação da integração HyperFrames

**Estação:** Windows 10.0.26200 x64. `<RAIZ>` = o checkout principal desta estação (`git rev-parse --show-toplevel`); toda evidência citada por caminho relativo vive sob `<RAIZ>/.workspace/` e **não** está versionada.
**Data/hora de referência:** 02/12/2026, consultas 21:50Z–23:15Z (UTC). A **§Q** se estende até
03/12 01:28Z, quando fechou a banda `--render` oficial da árvore reconciliada (Q.3.1-B). A **§R**
(acrescentada em 03/12/2026 pela operação I-013) registra o estado posterior às integrações e
**não reescreve** nenhuma medição de §A–§Q: o que lá diz "aberta", "Draft", "não executado" ou
`main = a89604c` era o fato na hora medida e continua registrado como tal.
**Modo da auditoria:** somente leitura, simulação e preparação; nenhum merge executado dentro das fases I-006-A…H. A **§Q** registra a execução da autorização controlada do titular (merge da PR #48 e as preparações subsequentes).
**Evidência bruta desta operação:** `<RAIZ>/.workspace/logs/i006/` (`prs-open.txt`,
`prs-detail.txt`, `prs-refresh-2200z.txt`, `prs-refresh-2230z.txt`, `merge-matrix.txt`,
`ci-48-final.txt`, `sim-run.sh`, `sim-tests.log`, `sim-tests2.log`, `sim-fast.json`,
`sim-fast.err`) e `<RAIZ>/.workspace/logs/i006-ci/` (JSONs de check-runs, runs, jobs, workflows e
cópias de `.github/workflows` da `main`). Os artefatos da **§Q** são `merge48-{pre,exec,pos,undraft}.txt`,
`post48-{run.sh,tests.log,fast.json,fast.err}`, `rec41-{run.sh,tests.log,fast.json,fast.err}`,
`rec41-render2.{sh,log}`, `rec41_render_suites.py`, `rec41-render-suites.json` (etapa 1),
`rec41-render.{json,err}` (etapa 2), `rec41-loader-counts.json`, `compat-sim.txt`,
`main-pos48-checks*.json`, `pr-41-now.json`, `pr-50-now.json`, `pr50-checks.json`,
`pr41-head-{checks,runs}.json`, `pr41-files.json` e `rec41-render.log` — este último é o registro da
tentativa de banda **invalidada** por PATH errado (Q.3.1), mantido como evidência do incidente e não
como resultado. Essa evidência é local da estação e não está versionada; os SHAs, contagens e
conclusões de check citados no corpo são o registro canônico desta rodada.

---

## A. Estado do repositório

| Item | Valor verificado |
| --- | --- |
| `git remote -v` | `origin` → `https://github.com/Jonatasbottaro/marcasalao-marketing` |
| Branch do checkout principal | `main...origin/main [behind 170]` |
| HEAD local `main` | `7f1c7ff` (atrasado; **não representa a main remota**) |
| HEAD remoto `origin/main` | `a89604c5b5a861e9a2e80a74135e1a876ec038e8` |
| Working tree do checkout principal | `M tools/render_local.py` + não rastreados `.qoder/`, `skills-lock.json`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, `04-legendas/ns001_roteiro_001_v2*_studio_bella*.srt/.txt` |
| Worktrees registradas | 18 (1 principal + 17 em `<RAIZ>/.workspace/worktrees/`) |
| PRs abertas agora | 13 — números `1, 30, 31, 34, 35, 39, 41, 43, 44, 45, 46, 47, 48` |

**Propriedade preservada:** `tools/render_local.py` modificado **não foi tocado** (pertence a outra
sessão). Nenhuma worktree alheia foi movida, removida ou alterada. Worktrees de terceiros relevantes
vivas nesta máquina: `hf006` (cabeçalho de #47), `ns001-v29`, `ns001-v291`, `ns001-hf-v11` (produção
HF-007 da IDE 2 — **intocada**), `n003`, `n004`, `op24`, `op26`, `i005` (minha, da I-005).

**Anomalia estrutural confirmada:** o checkout principal está 170 commits atrás da `main` remota.
Qualquer leitura de conteúdo da `main` feita a partir do checkout principal nesta estação é **falsa**.
Toda a auditoria abaixo usou `origin/*` (via `git show`/`git diff`) e worktrees destacadas
(`--detach`) criadas dentro de `<RAIZ>/.workspace/worktrees/`.

## B. Estado da `main`

- `origin/main` = `a89604c5b5a861e9a2e80a74135e1a876ec038e8` — **é o próprio merge commit da PR #40**
  (`merged_at=2026-12-02T18:05:10Z`, base anterior `f07c1c9ac`).
- Checks pós-merge naquele SHA: 4 check-runs, todos `success` — 2 jobs de `render real`
  (`local-render-validation.yml`, evento `push`) e 2 de Astryx (`studio-frontend-ci.yml`).
- **Não rodaram** pós-merge na `main`: `platform-validation.yml`, `temporal-pilot-ci.yml`
  (filtro `paths:`) e `hyperframes-validation.yml` (não tem gatilho `push` — só `pull_request` +
  `workflow_dispatch`). Consequência: a cobertura HyperFrames da `main` só existe por SHA de PR, não
  por push.
- Integridade: nenhuma regressão observada. `main` contém os 18 commits/28 arquivos (+2062/−74) da #40.
- Bloqueio de integração: **nenhum** — todas as 7 branches candidatas fundem em `origin/main` sem
  conflito (§E, §I).

## C. PR #40 — confirmação da integração

`state=closed`, `merged=True`, `draft=False`; base `main@f07c1c9ac`; head
`codex/nightly-consolidation-20261130@577f63ab7`; 18 commits, 28 arquivos, +2062/−74;
merge commit `a89604c5b...` em 2026-12-02T18:05:10Z. **Confirmada integrada.** A branch local
`codex/nightly-consolidation-20261130` e a worktree `n001` ainda existem (não mexidas).

## D. PR #41 — N-003, auditoria no HEAD atual

Consultas independentes às 21:50Z e 22:00Z, valores idênticos:

| Campo | Valor |
| --- | --- |
| Estado | `open`, `draft=True`, `mergeable=True`, `mergeable_state=clean` |
| Base | `main@a89604c5b` (já rebased sobre a main pós-#40 → **atrás=0, à frente=17**) |
| HEAD | `108a1146d8d479025773c6b7628d37f9fefad2c5` |
| Diff | 17 commits, 31 arquivos, **+2955/−65** |
| `updated_at` | 2026-12-02T18:26:16Z (sem alteração desde a I-004) |

**Checks no HEAD atual (não reutilizados de SHA anterior):** 18 check-runs, 18 concluídos, 18
`success`, 0 pendentes, 0 falhas. **São 18 execuções de apenas 10 nomes únicos de gate** (Node 22,
Node 24, HyperFrames, Astryx, render real — ubuntu + windows), porque `local-render-validation.yml` e
as demais têm gatilhos `push` + `pull_request` e houve duas corridas. Todos os 10 gates são
aplicáveis ao HEAD atual. Durações medidas: Node 0,5–1,2 min; HyperFrames 2,5–8,2 min; Astryx
3,4–4,6 min; **render real 35,9 / 57,6 / 61,8 / 71,8 min**.

**Pegada de código (baixo risco):** comportamento alterado em apenas dois arquivos —
`tools/release_audit.py` (+43/−1) passa a **medir** faixas de áudio com `ffprobe`
(`_measured_audio_streams`) e diverge do declarado (`AUDIO_DECLARADO_DIVERGE_DO_ARQUIVO` = erro;
`AUDIO_NAO_MEDIDO` = aviso), o que **fortalece** o VIDEO CLEAN (MKT-VIDEO-002); e
`tools/video_studio.py` com uma única mudança de CSS
(`max-width:360px` → `max-width:min(360px,calc(100vw - 24px))`). O restante é documentação de
auditoria (6 novos relatórios N-003), testes e workflows.

**Workflows na #41:** o diff de `.github/workflows/*` acrescenta somente `timeout-minutes` e
`permissions:`. **Nenhum gate foi removido, afrouxado ou marcado `continue-on-error`** (busca por
`continue-on-error` na árvore da PR: zero ocorrências).

**Aprovações exigidas:** a proteção atual exige 1 revisão aprovada; **não há required status checks**
(§J). A PR está em Draft — precisa de desmarque para o fluxo normal de revisão.

## E. Simulação de integração (§7 I-006-B2)

Ambiente descartável: worktree `--detach` em
`<RAIZ>/.workspace/worktrees/i006-sim`, partida de `origin/main@a89604c5b`. Nada foi enviado ao
remoto; nenhum HEAD de PR foi modificado.

1. **Matriz de conflitos** (`git merge-tree --write-tree --name-only`, saída integral em
   `merge-matrix.txt`): **todos os pares fundem CLEAN**, exceto **`#41 × #48`** — 4 arquivos, todos de
   documentação: `docs/README.md`, `docs/contexto/ESTADO-ATUAL.md`, `docs/governanca/CI-E-PRS.md`,
   `docs/governanca/MAPA-DOCUMENTAL.md`. Sobreposição de arquivos entre #41 e #48: 6 (os 4 acima +
   `docs/contexto/PROXIMOS-PASSOS.md` + `tools/run_tests.py`), e **essas duas fundem automaticamente**.
2. Merge real sequencial na simulação: `5733a95` (merge #41 → limpo), depois #48 → 4 conflitos
   documentais, resolvidos por **união** (`f626d07`) — resolução mecânica de evidência, não proposta
   editorial.
3. **Contrato de faixas na árvore combinada:** `smoke 29 / fast 33 / render 25`, união **58**,
   `unclassified []`, `absent []`. `python tools/tests/test_run_tests.py` →
   **Ran 47 tests — OK** (3,323 s). Nota: o teste `test_31` trava `fast=33` e `smoke=29`; a contagem
   de `render` não é travada, por isso a árvore combinada passa com render 25.
4. **Suítes da fila na árvore combinada:** a primeira corrida falhou com
   `RuntimeError: build da platform ausente; execute npm run build em platform/`
   (`tools/video_studio.py:1423`) — **causa ambiental**, não regressão: `platform/dist` é saída de
   build ignorada pelo Git e a worktree recém-criada não a tinha. Comprovação: #41 **não toca
   nenhum arquivo em `platform/`** (a lista de 31 arquivos não contém `platform/`), a worktree `i005`
   tem `platform/dist` e a `i006-sim` não tinha. Após materializar o build na árvore de simulação, a
   corrida autoritativa `--fast` + `test_studio_queue_finalization` + `test_queue_process_restart` +
   `test_release_audit` + `test_studio_queue` foi relançada (22:03:45Z→22:18:27Z, `sim-tests2.log`).
   **Resultado na árvore `f626d07` — tudo verde:**

| Suíte | Faixa | Resultado | Duração |
| --- | --- | --- | --- |
| `run_tests.py --fast` (33 módulos) | fast | **512 total, 511 ok, 0 falhas, 0 erros, 1 skip**, `ok=true`, guarda de arquivos ok | 330,3 s |
| `test_studio_queue_finalization.py` (9 testes) | render | **OK** | 148,9 s |
| `test_queue_process_restart.py` (3 testes) | render | **OK** | 58,5 s |
| `test_release_audit.py` (27 testes) | fast (já dentro dos 512) | **OK** em corrida isolada | 101,8 s |
| `test_studio_queue.py` (12 testes) | render | **OK** | 239,6 s |
| `git status` após a corrida | — | **0 linhas** (árvore limpa) | — |

   Distintos: **536 testes executados sem falha** (512 da faixa `fast` + 24 das três suítes de fila da
   faixa `render`; `test_release_audit` foi reconfirmado à parte, já contabilizado nos 512). O único
   skip é o mesmo da `main` (não introduzido pela simulação). A correção da I-005 **não regride** com
   as mudanças da #41 em `release_audit`/`run_tests`, e vice-versa.
5. **Lacuna estrutural de CI que a simulação revela:** nenhum check de CI cobre a árvore combinada
   #41+#48 — as 18/18 da #41 e as 6/6 da #48 são por SHA separado. A cobertura do par só existe
   localmente. Isso é agravado pelo item §J.5 (`tools/run_tests.py` não é invocado por workflow
   algum: a CI usa glob `tools/tests/test*.py` + lista explícita).
6. **Pilha completa simulada** (worktree descartável `i006-full`, ordem #48 → #41 → #46 → #47 sobre
   `origin/main`): `cba1ae8` (#48 limpo) → **mesmos 4 conflitos documentais** ao aplicar #41 (união
   `bbb5146`) → `3bfdcc2` (#46 limpo) → **`3df7cb7` (#47 limpo)**. Ou seja, **toda a fila pendente se
   integra com uma única reconciliação mecânica de 4 arquivos de documentação**, e a ordem não muda o
   conjunto de conflitos. Na árvore consolidada completa: bandas **smoke 29 / fast 33 / render 25**,
   `unclassified 0`, `absent 0`, união **58**; `test_run_tests.py` **Ran 47 — OK**; `.gitattributes:42`
   com `…/ns001-hf-v1/vendor/*.js -text`; `nativeProjectSha256Allowlist` com 3 hashes ativos.
7. Limpeza: as duas worktrees de simulação (`i006-sim`, `i006-full`) serão removidas com
   `git worktree remove` + `git worktree prune` (nunca `robocopy /MIR` nem `rm -rf`), preservando os logs.

## E2. Gate de autorização da PR #41 (§8 — apresentado e parado antes do merge)

> O gate foi apresentado em 02/12 e a operação parou ali, como pedido. A autorização veio depois e o
> merge foi executado em 03/12 18:51:07Z. Ver §R.2.

**Classificação: PRONTA COM RESSALVAS.**

| Campo | Valor |
| --- | --- |
| HEAD | `108a1146d8d479025773c6b7628d37f9fefad2c5` (inalterado; `updated_at` 18:26:16Z) |
| Base | `main@a89604c5b` (atrás=0, à frente=17), `mergeable=True/clean` |
| Checks | 18/18 `success` no HEAD atual = 10 gates únicos × 2 corridas (duplicação `push`/`pull_request`) |
| Simulação | merge limpo sobre `origin/main`; com #48 → 4 conflitos documentais; árvore combinada `f626d07` com **536 testes distintos sem falha** (faixa `fast` 512/511 ok/0 fail/0 error/1 skip em 330 s, `ok=true` + suítes de fila 9+3+12 OK), contrato de faixas 29/33/25 (47/47 em `test_run_tests.py`) e a pilha inteira (#48→#41→#46→#47) integrada em `3df7cb7` |
| Riscos | (a) reconciliação documental com #48; (b) nenhum required check → o verde não é imposto; (c) custo: 4 jobs de render real por SHA; (d) 1 aprovação humana pendente; (e) Draft ainda sinaliza "não revisar" |
| Método recomendado | **merge commit** (`git merge --no-ff`, histórico da pilha preservado), sem squash e sem rebase da branch publicada; desmarcar Draft antes; depois `git fetch origin --prune` nas outras estações |
| Impacto nos dependentes | #43/#44/#45 e #46/#47 permanecem **CLEAN** contra a main pós-#41 (merge-tree já simulou esses pares); #48 passa a exigir a reconciliação de 4 documentos. Nenhuma PR depende do HEAD da #41 como base |

**Nada foi executado:** a PR continua Draft, sem merge, sem alteração de base ou HEAD, sem mudança de
proteção. Aguardando autorização explícita e específica do titular.

## F. I-005 — situação real da correção (defeito I-22)

| Item | Evidência |
| --- | --- |
| Branch | `codex/i005-queue-liveness` (3 commits, 10 arquivos, +903/−93) |
| Base | `main@a89604c5b` (atras=0, à frente=3) — **derivada da main pós-#40, não da base da #41** |
| Commit congelado das suítes | `761dff25c3760fceba1681c98a87d79df78be64b` |
| HEAD publicado atual | `07b9462d409e7c46c0d721c76261c38f2adcdd23` (docs do PR, código inalterado) |
| PR | **#48 — aberta, Draft, `mergeable=True/clean`** (reconsultada às 22:19:47Z, `prs-refresh-2230z.txt`: o estado `unstable` anterior era só o check `push` em execução, não conflito) |
| Arquivos | `tools/studio_queue.py`, `tools/tests/test_studio_queue_finalization.py` (novo, 9 testes), `tools/run_tests.py`, 6 documentos |

Corrida autoritativa única e sequencial sobre o commit congelado (`frozen-sumario.txt`), janela
17:32:05→17:49:36 UTC-3 de 02/12/2026, com `git status` limpo no início e **hashes idênticos no fim**
(`studio_queue.py` = `d976a898…`, teste = `7f9af109…`):

| Comando | Resultado |
| --- | --- |
| `test_studio_queue_finalization.py` | 9 testes, 0 falhas/erros/skips — 160,082 s |
| `test_queue_process_restart.py` | 3 OK — 58,118 s |
| `test_studio_queue.py` | 12 OK — 250,433 s |
| `test_video_studio.py` | 55 OK, 1 skip — 400,717 s |
| `tools/ci_hyperframes_queue_proof.py --port 8815` | `exit=0`, prova HTTP HyperFrames ok |
| `test_run_tests.py` | 47 OK — 3,809 s |
| RED pré-fixa (a89604c + só o teste) | `AssertionError: item … nao atingiu estado terminal em 180.0s; ultimo=running` |

**Os 10 pontos críticos exigidos pela I-006-C, cada um ligado a um teste que roda na CI** (o passo
"Suite Python com render obrigatorio" de `local-render-validation.yml` executa o glob
`tools/tests/test*.py`, então o arquivo novo entra no gate sem registro manual):

| # | Garantia | Teste |
| --- | --- | --- |
| 1 | Exceção registrada com traceback | `test_01`/`test_02`/`test_03` (`assertIn('Traceback', …)`) |
| 2 | Nenhum item preso em `running` | `test_01`–`test_05` (estado terminal em ≤180 s) |
| 3 | Reconciliação respeita o item afetado | `test_08` (só o item alvo é liquidado) |
| 4 | Jobs concorrentes intactos | `test_08` (vizinho continua `running`) |
| 5 | Concluídos não são rebaixados | `test_06` |
| 6 | Sem promoção sem evidência | `test_02`, `test_07` (`INTERRUPTED_INCONCLUSIVE`, sem manifesto/versão) |
| 7 | Fallback de persistência coerente | `test_03`, `test_09` (item+tentativa+`finishedAt`+reencaminhável) |
| 8 | Restart continua funcionando | `test_queue_process_restart.py` 3 OK + `test_02` retry → `queued` |
| 9 | VIDEO CLEAN intacto | nenhuma mudança de render/política; prova HF com 0 faixas de áudio |
| 10 | Testes no runner oficial | `run_tests.py` `RENDER_MODULES` + glob da CI + 6/6 check-runs |

**Estado da CI no HEAD atual (`07b9462d`), consultado às 22:08:50Z** (`ci-48-final.txt`):
**6 check-runs, 6 concluídos, 6 `success`, 0 pendentes, 0 falhas.** Composição: 2 jobs
`HyperFrames 0.9.103` (`hyperframes-validation.yml`, `pull_request`; ubuntu 2,2 min, windows 7,2 min)
+ 2 `render real` do evento `pull_request` (`local-render-validation.yml`; ubuntu 62,1 min,
windows 60,9 min) + 2 `render real` do evento `push` do mesmo workflow (ubuntu 50,9 min,
windows 75,5 min). O par `push` é reexecução, não gate extra. O resultado foi **registrado no corpo da
PR #48** (seção "7. Fechamento de CI", 22:09:08Z), cumprindo o critério do titular para encerrar a
I-005: regressões aprovadas **e** resultado na PR. A PR continua **Draft, sem merge**.

**Onde a I-005 entra na sequência:** ela **não é dependente** da #41 e vice-versa (fundem limpo em
relação à `main`); o único atrito é documental com a #41 (§E.1). Como #41 é maior e mais lenta de
revisar, a I-005 pode ser integrada **primeiro**, desde que #41 resolva depois os 4 arquivos de
documentação — ou o contrário, com a mesma reconciliação. **Não executar seu merge nesta operação.**

## G. PR #46 — HF-006 Trilha A (roteamento de motor)

| Item | Verificação |
| --- | --- |
| Base / HEAD | `main@f07c1c9ac` (atras=19, à frente=4) / `fa015939d1801b77bd0e1f08804ef79d08ef61a4` |
| Estado | Draft, `mergeable=True/clean` |
| Diff | 6 arquivos, +374/−11: `tools/produce_video.py` (+45), `tools/render_hyperframes.py` (+13), 2 suítes de teste (+100), 2 docs |
| CI no head | 4/4 check-runs `success` (ubuntu+windows HyperFrames, ubuntu+windows render real) |
| Compatibilidade com #41 | **CLEAN** (merge-tree) |
| Compatibilidade com #48 | **CLEAN** |

**Seleção de renderer (fato que muda a leitura da decisão MKT-VIDEO-003):** a Trilha A implementa
roteamento **explícito** — `--renderer` com `choices=('ffmpeg','hyperframes')` e **padrão `ffmpeg`**.
Com `hyperframes`, `main()` delega a `render_hyperframes.main(hyperframes_argv(args))` sem duplicar o
adaptador; `--motion-plan` e `--preset` são **recusados** com erro de entrada dirigido a
`--renderer ffmpeg`. `--preset` deixou de ter default `veryfast` no parser (passa a
`args.preset or 'veryfast'` apenas no caminho legado). `render_hyperframes.py` ganha
`renderer_version(root)` lido do `node_modules/hyperframes/package.json` da estação (versão exata no
manifesto). **Não há fallback automático entre motores** — a escolha é declarada, o legado continua
sendo o padrão do CLI. Isso é compatível com a decisão ("HyperFrames é o motor principal das novas
produções **compatíveis**"), mas significa que "principal" ainda não é o default operacional.

## H. PR #47 — HF-006 Trilha B (composição nativa NS-001 HF v1)

| Item | Verificação |
| --- | --- |
| Base / HEAD | `codex/hf006-trilha-a@fa015939d` (**dependente da #46**) / `68761d8b41784f0e4968ccb561c97d82f280cfc7` |
| Estado | Draft, `mergeable=True/clean` |
| Diff vs #46 | 30 arquivos, +1051/−7 — composição nativa (`index.html` + 4 cenas `c1`–`c4` com sidecars `.motion.json`), 5 assets PNG, `vendor/` (2 woff2 Arimo + `gsap.min.js` + `ARIMO-LICENSE.txt`), `narration-pt-br.txt`, `provenance.json`, `marca-salao-ns-001-hf-v1.video-request.json`, `renderers/hyperframes/tests/security.test.mjs` (+33), `tenants/marca-salao/guardrails.json` (+3/−1), 4 docs |
| CI no head | 10/10 check-runs `success`, 4 nomes únicos em ubuntu **e** windows |
| Conflitos | CLEAN contra `main`, #41, #48; sobreposição com #41 em 1 arquivo (`tools/tests/test_tenant_contracts.py`) resolvida automaticamente |

**G7 (hash do projeto nativo) — status real, não local:** a correção está no ramo
(`b92c6e1` é ancestral de `68761d8b`): `.gitattributes` traz `…/ns001-hf-v1/vendor/*.js -text`, porque
**bytes de JS vendorizado são significativos no hash** e `core.autocrlf=true` entregaria CRLF no
Windows e LF no Ubuntu para o mesmo commit. A validação **não é só local**: o job
`HyperFrames 0.9.103` de `hyperframes-validation.yml` roda
`node --test renderers/hyperframes/tests/security.test.mjs` no matrix `os: [ubuntu-latest,
windows-latest]`, e esse arquivo contém `ACH-01: hash do projeto nativo é estável entre checkout LF e
CRLF`, `HF-006 G7: projeto nativo NS-001 HF v1 está pinado na allowlist do tenant`,
`HF-006 G7: alteração não revisada no projeto NS-001 sai da allowlist` e
`HF-006 G7: vendor JS do NS-001 tem bytes canônicos no Git (sem conversão de EOL)`. **Verde em CI nos
dois sistemas no HEAD atual** → G7 validado com evidência remota. Allowlist:
`nativeProjectSha256Allowlist` em `tenants/marca-salao/guardrails.json`, escopo `internal-draft`.

**Proveniência/VIDEO CLEAN da peça:** `provenance.json` versionado junto dos assets; narração em TXT
separado (`narration-pt-br.txt`); o mesmo workflow roda os smokes de instalação, adaptador,
determinismo e o passo explícito "VIDEO CLEAN (fonte sem áudio/trilha/SRT e narração TXT separada)".
**A peça continua rascunho de motor/produção** — não é campanha aprovada e não autoriza publicação.

## I. Grafo de dependências (real, não numérico)

```
origin/main @ a89604c5  (merge da #40)
├── #41  N-003  108a1146d   base=main          atras=0   17 commits  31 arquivos   [green 18/18]
├── #48  I-005  07b9462d4   base=main          atras=0    3 commits  10 arquivos   [green 6/6]
├── #43  N-004  a24ec8496   base=main(velha)   atras=19  10 commits  21 arquivos   [green 6/6]
│   └── #44  NS-001 v2.9  4482124a9   base=#43   1 commit   7 arquivos  [green 6/6]
│       └── #45  NS-001 v2.9.1  ea9e22636  base=#44   4 commits  7 arquivos [green 6/6]
└── #46  HF-006 A  fa015939d   base=main(velha)  atras=19  4 commits  6 arquivos [green 4/4]
    └── #47  HF-006 B  68761d8b4  base=#46   8 commits  30 arquivos [green 10/10]
```

Classificação:

| Par | Tipo | Base da classificação |
| --- | --- | --- |
| #44 → #43 | **Obrigatória** (base literal é o head da #43; 21 arquivos sobrepostos) | `git diff --name-only` e API |
| #45 → #44 | **Obrigatória** | idem (27 arquivos sobrepostos) |
| #47 → #46 | **Obrigatória** | base é o head da #46; 6 arquivos sobrepostos, incl. `tools/produce_video.py` |
| #41 ↔ #48 | **Técnica de reconciliação** (não obrigatória): fundem limpo com a main; entre si conflitam em 4 docs | matriz §E.1 |
| #41 ↔ #46/#47 | **Independente** (CLEAN; 1 arquivo compartilhado auto-resolvido) | matriz §E.1 |
| #43/#44/#45 ↔ #46/#47/#48 | **Independente** | CLEAN em todos os 9 pares |
| HF-007 (IDE 2, `codex/ns001-hf-v11-visual-refinement` @ `c583763`) | **Apenas histórica / editorial pendente** — **não tem PR aberta** | `prs-open.txt` e `git worktree list` |
| #1, #30, #31, #34, #35, #39 | **Apenas histórica** (bases antigas, sem relação com a v1; #30/#39 são dependabot) | `prs-open.txt` |

**Ordem de integração de menor risco:**

1. **#48 (I-005)** — pequena (3 commits), verde nos gates `pull_request`, base atual, sem dependente.
2. **#41 (N-003)** — maior, 18/18 verdes, base atual; reconciliar os 4 documentos após (ou antes) de #48.
3. **#46 → #47 (HyperFrames)** — cadeia obrigatória; rebasear #46 na main consolidada é opcional
   (fundem limpo), mas o rebase alinha as contagens de contrato e evita merges-surpresa.
4. **#43 → #44 → #45 (NS-001 v2.9/v2.9.1)** — linha **editorial/produção**: infra pronta não implica
   aprovação comercial. O master audiovisual pode permanecer Draft (§11 do prompt).
5. HF-007 — fora desta operação; só a IDE 2 decide.

## J. CI e proteção da `main` (auditoria e recomendação; nada foi alterado)

1. **Proteção atual** (endpoints REST clássicos): `required_status_checks` → **HTTP 404, ou seja,
   nenhum check obrigatório**; `required_pull_request_reviews` → 1 aprovação; `enforce_admins` ativo;
   nenhuma restrição de push. Consequência verificada: um merge com gates vermelhos é tecnicamente
   possível.
2. **Workflows que realmente executam** (6 na `main`):
   `local-render-validation.yml` (push+PR com `paths:`; release_check, contratos, fábrica, E2E,
   glob `tools/tests/test*.py` com `REQUIRE_RENDER=1`, prova de pacotes),
   `hyperframes-validation.yml` (**só `pull_request` + `workflow_dispatch`**; matrix ubuntu+windows,
   runtime HyperFrames pinado 0.9.103, chrome-headless-shell 158.0.8127.88, contratos, guardas
   RIP-01/02/03, smokes, determinismo, VIDEO CLEAN),
   `platform-validation.yml` (node 22/24), `studio-frontend-ci.yml` (Astryx + navegador),
   `temporal-pilot-ci.yml`, `video-preview.yml` (**só push**).
3. **Condicionais por `paths:`**: platform, temporal, studio-frontend, video-preview e o `push` do
   render real. Um commit só-documental que toque essas rotas dispara render real (custo medido no
   N-003: 5 pushes de texto = 10 jobs de render).
4. **Skipped/duplicados**: o par `push` + `pull_request` do mesmo workflow gera 2 corridas por SHA
   (visto na #48 e na #41). Não há `continue-on-error` em nenhum workflow das PRs auditadas.
5. **Lacuna de gate unificado:** `tools/run_tests.py` — o runner oficial das faixas
   smoke/fast/render — **não é invocado por workflow algum na `main`** (grep em todos os arquivos de
   `.github/workflows`: zero ocorrências). É gate local; a CI usa glob + lista explícita. Um módulo fora
   do glob (por exemplo, fora de `tools/tests/`) não tem cobertura remota.
6. **Dependências de actions:** **21 linhas `uses:`** nos 6 workflows da `main` (5 referências únicas:
   `actions/checkout@v4` ×6, `actions/setup-node@v4` ×5, `actions/setup-python@v5` ×3,
   `actions/upload-artifact@v4` ×3, `FedericoCarboni/setup-ffmpeg@v2` ×4) — **todas por tag mutável,
   nenhuma por SHA** (`git grep -E "uses: [^ ]+@[0-9a-f]{40}"` → 0).
7. **Tempo de execução:** render real 36–72 min (Windows consistentemente mais lento que Ubuntu no
   mesmo SHA) e `timeout-minutes: 45` no job HyperFrames — a #41 adiciona tetos; ainda assim o job de
   render real é o de maior custo.
8. **Windows × Ubuntu:** os dois gates de maior valor (HyperFrames/G7 e render real) já rodam nos dois
   sistemas — é a razão pela qual a correção CRLF/LF do G7 tem prova cruzada.
9. **Sem `schedule:`** em nenhum workflow: não há nightly que prove a `main` de tempos em tempos.

**Proposta mínima de proteção da `main`** (mudança pequena, reversível, sem CI paralelo):

a. Tornar obrigatórios exatamente os 4 gates que já cobrem a árvore toda nos dois sistemas:
   `ubuntu-latest · render real`, `windows-latest · render real`,
   `ubuntu-latest · HyperFrames 0.9.103`, `windows-latest · HyperFrames 0.9.103`.
   Custos: nada novo — só passa a bloquear.
b. Renomear/desambiguar os jobs duplicados por evento (ou remover o gatilho `push` de
   `local-render-validation.yml` nas branches de PR) para que "checks verdes" signifiquem uma corrida,
   não duas.
c. Fixar por SHA as 21 linhas `uses:` — recomendado em duas ondas: primeiro `actions/checkout`,
   `setup-node`, `setup-python`, `upload-artifact`; depois `FedericoCarboni/setup-ffmpeg` (terceiro).
d. Não exigir Astryx/Node como bloqueantes ainda (são `paths:` condicionais e podem deixar o PR sem
   check, o que confunde `required`).

Nada disso foi aplicado: **alterar proteção exige autorização do titular** e é ação de risco.

## K. Checklist de prontidão técnica v1

Base: a matriz de 23 áreas de `docs/auditorias/RELATORIO-FINAL-N003-2026-12-02.md:646` (dentro da #41),
reavaliada com o que #48, #46 e #47 acrescentam e com a auditoria desta operação.

### Plataforma
| Item | Estado | Evidência |
| --- | --- | --- |
| Contratos | **Parcial** | 19 schemas/5 tenants com paridade Ajv×validador (N-003); A-09 Python×Ajv e `$ref`/`definitions` ainda não resolvidos |
| Types | **Pronto** | `platform-validation.yml` com matriz Node 22/24 verde no head da #41 |
| Testes | **Parcial** | faixas 29/33/25 travadas por `test_run_tests.py` (47/47); **mas `run_tests.py` não roda em CI** (§J.5) |
| Compatibilidade | **Pronto** | matriz de merge 7×7: único atrito #41×#48, documental |
| Versionamento | **Pronto** | `renderer_version()` na #46 registra a versão exata do runtime instalada |

### Video Studio
| Item | Estado | Evidência |
| --- | --- | --- |
| Entrada do pedido | **Pronto** | gate de navegador 7×3, 0 ocorrências (N-003) |
| Seleção HyperFrames | **Parcial** | explícita por `--renderer`, default ainda `ffmpeg` (#46) |
| Validação | **Pronto** | `release_audit.py --strict` + **#41 passa a medir faixas de áudio no arquivo** |
| Fila | **Pronto com ressalva** | ciclo `queued→running→completed` real; I-22 corrigido em branch (#48), **não integrado** |
| Retry | **Pronto** | `test_02`/`test_09`: item liquidado reencaminhável sem restart |
| Recuperação | **Pronto (branch)** | `test_queue_process_restart.py` 3 OK + liquidacao em runtime #48 |
| Revisão humana | **Parcial** | versão de revisão só com manifesto provado (#48 `test_07`) |
| Entrega | **Pronto** | manifesto + SHA-256 por arquivo; sem evidência não promove |
| Watchdog de ausência de progresso | **Bloqueado (decisão)** | sem exceção, sem liquidação — pendência explícita da I-005 |

### HyperFrames
| Item | Estado | Evidência |
| --- | --- | --- |
| Adaptador | **Pronto** | `render_hyperframes.py` + `adapter-smoke.sh` verdes nos dois OS |
| Runtime | **Pronto** | 0.9.103 pinado + lockfile lido (`renderer_version`) |
| Segurança | **Pronto** | RIP-01/02/03 (`network-guard`, confinamento) em CI |
| Guardrails | **Pronto** | `guardrails.json` + G7 na allowlist; negativamente testado |
| Render | **Pronto** | render real verde em #41, #46, #47, #48 (ubuntu+windows) |
| Determinismo | **Pronto** | `determinism.sh` (dois renders independentes) |
| Proveniência | **Pronto** | `provenance.json` versionado com os assets da #47 |
| VIDEO CLEAN | **Pronto** | passo dedicado no workflow + ffprobe 0 faixas; #41 torna a medição obrigatória no auditor |
| G7 CRLF/LF | **Pronto** | 4 testes `security.test.mjs` verdes em ubuntu **e** windows no head `68761d8b` |

### CI e Git
| Item | Estado | Evidência |
| --- | --- | --- |
| Branch principal | **Pronto** | `origin/main` = merge da #40, checks de push verdes |
| Proteções | **Parcial/Bloqueado** | sem required checks (404); 1 aprovação; `enforce_admins` |
| Workflows | **Parcial** | 6 workflows, 19 `uses:` mutáveis, sem `schedule:` |
| Dependências | **Parcial** | ações por tag; FFmpeg sem digest pinado (N-003) |
| Reprodutibilidade | **Parcial** | caches confinados em `.workspace/tmp/`; `node_modules` de `renderers/hyperframes` ausente nesta estação (advisory) |
| PRs pendentes | **Não integrado** | #41, #48, #43–#47 todas Draft; 6 antigas (#1, #30, #31, #34, #35, #39) |

### Governança
| Item | Estado | Evidência |
| --- | --- | --- |
| Tenant / Marca | **Pronto** | 5 tenants válidos, validador `--all --json` `ok:true` |
| Auditoria | **Pronto** | relatórios N-003 (5), I-004, I-005, HF-006 versionados |
| Aprovação | **Parcial** | NS-001 continua `draft` com 5 decisões humanas pendentes |
| Publicação | **Bloqueado por política** | `autoPublish:false`; nenhuma publicação autorizada |
| CTA | **Pronto** | padrão de 19/10/2026 documentado por rede |
| Evidências | **Pronto** | manifestos, hashes, ZIPs de prova, logs por operação |
| Histórico | **Pronto** | 8 mídias órfãs preservadas, nada apagado |

## L. Backlog prioritário (curto e verificável)

**P0 — bloqueia**
1. ~~Fechar a evidência da árvore combinada #41+#48~~ **feito às 22:18:27Z** (`sim-tests2.log`):
   **536 testes distintos sem falha** — faixa `fast` 512 (511 ok, 1 skip) + suítes de fila 9+3+12 OK,
   `git status` limpo após a corrida. Não resta pendência de evidência desta simulação.
2. ~~Anexar o estado final da CI ao corpo da PR #48~~ **feito às 22:09:08Z** (seção 7 do corpo). Resta
   atualizar a linha de estado em `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md:133` —
   deliberadamente adiada para o commit de reconciliação documental da integração, para não reabrir
   4 jobs de render real (~70 min × 2 sistemas) por uma frase.
   → **03/12 (I-013):** essa correção **continua pendente**, ver §R.7. Ela não foi feita na PR #50
   porque o arquivo pertence a outra operação já mesclada e editá-lo ampliaria o diff deste PR sem
   autorização específica.
3. Decisão do titular: autorizar (ou não) o merge de #48 e #41. Sem isso, a v1 fica com a fila e o
   auditor de áudio em branch.
4. Habilitar required checks nos 4 gates (§J.a). Hoje o verde é decorativo.

**P1 — compromete a operação regular**
5. Watchdog de ausência de progresso (hang sem exceção) — lacuna declarada da I-005.
6. Executar `tools/run_tests.py --fast` (ou `--render`) em um workflow, para o contrato de faixas ser
   coberto remotamente.
7. Guardas de limpeza que não sigam junções (incidente I-004 com `robocopy /MIR` e o FFmpeg
   compartilhado) — recomendação registrada na PR #48, sem código ainda.
8. Reescrever `docs/governanca/CI-E-PRS.md` no estado consolidado: as faixas são contrato e a árvore
   combinada dá **smoke 29 / fast 33 / render 25 (união 58)**.

**P2 — melhoria não bloqueante**
9. Fixar os 21 `uses:` por SHA (5 referências únicas; duas ondas).
10. Decidir o default do `--renderer` (manter `ffmpeg` ou inverter para `hyperframes`) e registrar em
    decisão; hoje "motor principal" não é default de CLI.
11. `failureCode: null` no caminho de exceção de `produce_video` (N-003) e separar "preparar mídia" de
    "verificar pedido" no gate de exemplos do Studio.
12. Resolver as 8 mídias órfãs e as 84 declaradas/ausentes (92 linhas do `workspace_doctor`) sem apagar
    nada.

**P3 — evolução**
13. Portal como consumidor do JSON (não verificado), cobertura de acessibilidade assistiva, nightly
    `schedule:` na main, inventário de licenças (6 decisões humanas), decisão sobre `.workspace/devlogs`
    versionado (19 arquivos).

**Módulos duplicados identificados, não removidos** (conforme §14): três motores de render coexistem
(`tools/produce_video.py` legado, `tools/render_pipeline.py`/`render_local.py`,
`tools/render_hyperframes.py`) e há duas rotas de composition (`platform/` × `renderers/hyperframes/`).
A partição de tiers é travada por teste; a consolidação é **decisão**, não refactor automático.

## M. Riscos

1. **Risco de leitura errada da estação:** `main` local 170 atrás. Qualquer ferramenta que leia o
   checkout principal e afirme representar a `main` está errada. Mitigação: só `origin/*` e worktrees
   `--detach`.
2. **Risco de merge sem gate:** sem required checks, a decisão humana é o único filtro. Mitigação: §J.a.
3. **Risco documental #41×#48:** se integrados sem reconciliar, as contagens de faixas em
   `CI-E-PRS.md` ficam divergentes do código (contrato). Mitigação: união + números desta operação.
4. **Risco de custo/tempo:** cada push re-dispara render real (36–72 min × 2 OS) e o par de eventos
   duplica. Rebasear/empurrar documentação em série queima runners.
5. **Risco de limpeza:** worktrees contêm junções e caches compartilhados (FFmpeg portátil). Proibições
   desta operação: `robocopy /MIR`, limpeza recursiva sem confirmar links, remoção de worktree com
   `rm -rf`. Remoção de área existente exige autorização.
6. **Risco de falsear prontidão:** nenhum percentual é afirmado aqui; #47/#45/#44 são rascunhos de
   peça/produção e **não** campanhas aprovadas.
7. **Dependência não técnica:** NS-001 tem 5 decisões humanas; #41 tem aprovação editorial pendente na
   matriz N-003 (Roteiros/Composição). Infra verde ≠ produto aprovado.

## N. Próximas ações (comandos reproduzíveis)

```bash
# 0) colocar a estação em dia (não mexe no working tree)
git fetch origin --prune

# 1) estado real da main (não use o checkout principal desta estação)
git rev-parse origin/main                      # espera-se a89604c5b...
git log --oneline -5 origin/main

# 2) reproduzir a simulação da arvore combinada #41 + #48 (descartavel)
git worktree add --detach "<RAIZ>/.workspace/worktrees/i006-sim" origin/main
cd "<RAIZ>/.workspace/worktrees/i006-sim"
git merge --no-ff origin/codex/n003-operational-readiness
git merge --no-ff origin/codex/i005-queue-liveness     # 4 conflitos de doc -> união
python tools/tests/test_run_tests.py                   # contrato de faixas
sh "<RAIZ>/.workspace/logs/i006/sim-run.sh"            # fast + suítes da fila

# 3) reconciliação documental necessária (conteúdo canônico após a união)
#    docs/governanca/CI-E-PRS.md  -> smoke 29 / fast 33 / render 25 (uniao 58)
#    docs/contexto/ESTADO-ATUAL.md, docs/README.md, docs/governanca/MAPA-DOCUMENTAL.md

# 4) descartar SOMENTE os recursos da simulação (nunca robocopy/rm -rf)
git worktree remove "<RAIZ>/.workspace/worktrees/i006-sim" --force
git worktree remove "<RAIZ>/.workspace/worktrees/i006-full" --force
git worktree prune

# 5) aguardando autorização específica do titular para cada merge (nesta ordem):
#    #48 (I-005) -> #41 (N-003) -> #46 -> #47 -> (#43/#44/#45 dependem de decisao editorial)
```

→ **03/12 (I-013):** os itens 1–5 deste bloco eram o plano vigente na medição e **já foram
executados** na ordem indicada (#48, #46, #47, #49, #41 — §R.2). O bloco fica como registro do método
reprodutível, não como tarefa em aberto. `#43/#44/#45` continuam dependendo de decisão editorial (§R.5).

## O. Handoff

- **Feito nesta operação:** auditoria da `main` e da #40; auditoria da #41 no HEAD atual (18/18 verdes,
  10 gates únicos) ; simulação real de merge #41+#48 com resolução, contagem de faixas e 536 testes
  sem falha; **simulação da pilha inteira** (#48→#41→#46→#47 até `3df7cb7`, com um único atrito
  mecânico de 4 documentos); verificação da
  I-005 (PR #48 Draft, 10 garantias mapeadas a testes, CI `pull_request` verde); reconciliação das
  trilhas #46/#47 com prova de G7 em CI nos dois sistemas; grafo e ordem de integração; auditoria de
  CI/proteção com proposta mínima; checklist v1 e backlog P0–P3.
- **Fechado durante a operação:** a CI da PR #48 completou **6/6 `success`** no HEAD
  `07b9462d` (22:08:50Z) e o resultado foi registrado no corpo da PR (22:09:08Z). A I-005 está
  concluída pelos critérios do titular; continua Draft e sem merge. A corrida da árvore combinada
  fechou às 22:18:27Z com **536 testes distintos sem falha** (§E.4). Reconsulta das quatro PRs da v1
  às 22:19:47Z: **#41 18/18, #46 4/4, #47 10/10, #48 6/6 — 38/38 `success`, todas Draft, todas
  `mergeable=True/clean`** (`prs-refresh-2230z.txt`).
- **Em aberto:** (1) a linha de estado de CI em
  `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md:133`, a corrigir no commit de
  reconciliação documental; (2) autorização do titular para os merges e para os required checks;
  (3) decisão de versionar este relatório em `docs/auditorias/` (hoje vive só em
  `<RAIZ>/.workspace/logs/i006/`, que **não sincroniza** entre estações).
  → **03/12 (I-013):** (1) segue aberta, ver §R.7; (2) os merges de #41/#46/#47/#48/#49 foram
  autorizados e executados (§R.2) e os required checks continuam desativados (§R.4); (3) este
  relatório **está versionado** — é o conteúdo da PR #50, em
  `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` (§R.8).
- **Nada foi:** mergeado, publicado, agendado, deployado, renomeado ou apagado; nenhuma branch de
  terceiro ou produção HF-007 foi tocada; nenhuma proteção de repositório alterada; nenhum segredo
  lido ou gravado.
- **Decisão necessária do titular:** autorizar (a) merge de #48, (b) merge de #41 com reconciliação
  documental, (c) sequência HyperFrames #46→#47, (d) habilitar required checks nos 4 gates.

## P. Respostas ao titular (§18)

| # | Pergunta | Resposta | Evidência |
| --- | --- | --- | --- |
| 1 | A `main` está estável após #40? | **Sim.** `origin/main = a89604c5b`, exatamente o merge squash da #40 (18:05:10Z). 4 check-runs pós-merge verdes, 0 pendentes, 0 falhas. **Ressalva de estação:** a `main` **local** está 170 atrás — o checkout principal desta máquina não representa a `main`. | `git rev-parse origin/main`; §B, §C |
| 2 | A #41 pode ser integrada com segurança? | **Sim, com ressalvas** (classificação oficial: PRONTA COM RESSALVAS). Ressalvas: reconciliação de 4 documentos com #48, 1 aprovação humana, Draft a desmarcar, nenhum required check. | §D, §E2 |
| 3 | Os checks da #41 estão verdes no HEAD atual? | **Sim: 18/18 `success`** no HEAD `108a1146d` (reconsultado 22:19:47Z). São **10 gates únicos × 2** (duplicação `push`/`pull_request`), não 18 gates. HEAD inalterado desde 18:26:16Z. | `prs-refresh-2230z.txt`, §D |
| 4 | A simulação de merge está limpa? | **Sim contra a `main`** (merge `5733a95`, limpo). Contra #48: **4 conflitos, todos documentais**, resolvidos por união → `f626d07`, onde **536 testes distintos rodaram sem falha** (fast 512/511/1 skip + fila 9/3/12 OK). A pilha inteira (#48→#41→#46→#47) integra com esse mesmo único atrito (`3df7cb7`). | §E, `sim-tests2.log` |
| 5 | A correção I-005 já terminou? | **Sim.** PR #48 Draft, `mergeable=True/clean`, **6/6 `success`** no HEAD `07b9462d`, resultado registrado no corpo da PR (22:09:08Z). I-22 liquidado com teste RED prévio documentado. | `ci-48-final.txt`, §F |
| 6 | Relação I-005 × #41? | **Nenhuma dependência de base** (ambas partem de `main@a89604c5b`). Atrito **apenas documental** em 4 arquivos + sobreposição automática em `tools/run_tests.py` e `PROXIMOS-PASSOS.md`. #48 é menor e mais barata de integrar primeiro. | §E.1, §F, §I |
| 7 | A #46 é compatível com a base consolidada? | **Sim.** Base `f07c1c9` (19 atrás), **merge limpo** contra a main pós-#40 e contra #41/#48; `--renderer` explícito com default `ffmpeg` (não inverte política). 4/4 verdes no HEAD `fa015939d`. | §G, `merge-matrix.txt` |
| 8 | A #47 continua correta após #46? | **Sim.** Base é o HEAD da #46; 8 commits, 30 arquivos, **10/10 verdes** em `68761d8b4`; G7 na árvore consolidada (`3df7cb7`) com `.gitattributes` vendor `-text` e allowlist de 3 hashes. | §H |
| 9 | O G7 está validado em Windows e Ubuntu? | **Sim, em CI no HEAD atual** — `hyperframes-validation.yml` roda a matriz nos dois sistemas (`node --test` em `renderers/hyperframes/tests/security.test.mjs`: ACH-01 + 3 testes G7). Verde em ubuntu e windows na #46 e na #47. | §H, `ci-*.json` |
| 10 | Sequência segura de merges? | **#48 → #41 (+reconciliação de 4 docs) → #46 → #47 → (#43 → #44 → #45 só após decisão editorial).** Merge commit `--no-ff`, sem squash, sem rebase de branch publicada. | §I, §N |
| 11 | O que realmente bloqueia a v1? | **Autorização humana** (nenhum merge feito) e a reconciliação documental #41×#48. Tecnicamente nada está quebrado: 38/38 checks verdes nas 4 PRs da v1. Sem required checks, o verde não é imposto por sistema. | §I, §J, §K |
| 12 | O que pode ficar para depois? | Watchdog de hang sem exceção; `run_tests.py` em workflow; fixar 21 `uses:` por SHA; guardas de limpeza anti-junction; default do `--renderer`; 8 mídias órfãs; nightly; licenças; Portal/acessibilidade. | §L (P1–P3) |
| 13 | Próxima autorização necessária? | **Quatro decisões:** (a) merge da #48; (b) merge da #41 com o commit de reconciliação dos 4 docs; (c) sequência #46→#47; (d) habilitar required checks nos 4 gates. Opcional: versionar este relatório em `docs/auditorias/`. | §O |

---

## Q. Execução da autorização controlada (adendo de 02/12/2026, 23:00Z–)

Este adendo registra o que foi **efetivamente executado** depois do parecer §P, no escopo
exato autorizado pelo titular: **(a)** merge da #48, **(b)** preparação (sem merge) da #41,
**(c)** auditoria (sem merge) de #46/#47/#49, **(d)** proposta (sem ativação) de required
checks e **(e)** versionamento deste relatório. Nada mais foi mesclado, publicado ou agendado.

### Q.1 (a) Merge da PR #48 — executado

| Item | Valor |
| --- | --- |
| Pré-condições reconfirmadas | head `07b9462d409e7c46c0d721c76261c38f2adcdd23` (inalterado); base `a89604c5b`; `mergeable=True`/`mergeable_state=clean`; **6/6 check-runs `success`**; branch `codex/i005-queue-liveness` |
| Proteção da `main` conferida antes | `required_status_checks` → **404 (nenhum)**; `required_pull_request_reviews` → `required_approving_review_count: 1`, `dismiss_stale_reviews: false`, `require_code_owner_reviews: false`, `require_last_push_approval: false`; `enforce_admins: true`; `allow_force_pushes: false`; `allow_deletions: false`; `required_linear_history: false`; sem rulesets |
| Execução | `PUT /pulls/48/merge` com `{sha: 07b9462d4…, merge_method: "merge"}` → **HTTP 200**, `merged: true` |
| Merge commit na `main` | **`823d75198ee367ad5b0da4390677a54ff4daac1c`** (`--no-ff`, **sem squash**), `merged_at = 2026-12-02T23:01:18Z`; pais `a89604c5b` + `07b9462d4` |
| Preservação | Branch **não deletada**, sem force-push, sem rebase de branch publicada |
| Conteúdo integrado | 10 arquivos, entre eles `tools/studio_queue.py` (+185/−92) e `tools/tests/test_studio_queue_finalization.py` (+395/−0) |
| Divergências relevantes | **Nenhuma.** O único estado em aberto era o par `render real` da própria `main`, ainda `in_progress` no momento do merge (desfecho em Q.2) |

### Q.2 (a) Verificação da `main` após o merge

Medido localmente nesta estação sobre `823d75198` (`<RAIZ>/.workspace/logs/i006/post48-tests.log`;
faixas pesadas serializadas por causa do `ArchivesGuard`):

- `partition_modules('.')`: **smoke 28 / fast 32 / render 25**, união **57**, `unclassified: 0`, `absent: 0`.
- `python tools/tests/test_run_tests.py`: **`Ran 47 tests … OK`** (contrato de contagem íntegro).
- `python tools/run_tests.py --fast --json`: **506 testes, 505 `passed`, 0 `failed`, 0 `errors`, 1 `skipped`**, 327,5 s, `ok: true`, `guard_ok: true`.
- Suítes da fila tocadas pela #48: `test_studio_queue_finalization` **9 OK** (152 s), `test_queue_process_restart` **3 OK** (57 s), `test_studio_queue` **12 OK** (238 s), `test_release_audit` **26 OK** (98 s) e `test_video_studio` **55 OK, 1 `skipped`** (373 s). Total das suítes isoladas: **105 testes, 0 falhas**. A execução terminou 23:23:10Z na worktree `.workspace/worktrees/i006-post48` com `git status --short` **limpo** (0 linhas).
- CI na `main` pós-merge: `ubuntu-latest · render real` e `windows-latest · render real` disparados
  em 23:01:25–23:01:26Z, ainda **`in_progress`** no momento da redação deste adendo (faixa histórica
  de 36–73 min). Desfecho registrado em Q.2.1.

**Q.2.1 — fechamento concluído (03/12, 00:13:39Z).** Todas as verificações locais de Q.2 estão
**concluídas e verdes** em `823d75198`, e o par `render real` da `main` completou:

| Check-run na `main` `823d75198` | Início | Fim | Duração | Conclusão |
| --- | --- | --- | --- | --- |
| `ubuntu-latest · render real` | 23:01:26Z | 23:42:43Z | 41 min 17 s | **`success`** |
| `windows-latest · render real` | 23:01:25Z | 00:13:39Z | 72 min 14 s | **`success`** |

Os dois caíram na faixa histórica de 36–73 min registrada em Q.6 e **não** bloqueavam nada: a `main`
já estava integrada no momento da redação anterior, e os mesmos dois gates haviam fechado `success`
no head da #48 antes do merge. Estado consolidado da `main` pós-#48: **2/2 check-runs `success`**,
sem nenhum pendente em `823d75198`. Fonte: `commits/823d75198/check-runs` na API, consultado pelo
monitor que encerrou às 00:13:39Z.

### Q.3 (b) Reconciliação da PR #41 — preparada, **merge não executado**

> Estado em 03/12 01:28Z. O merge desta PR foi autorizado e executado depois, às 18:51:07Z do mesmo
> dia, sobre o commit de reconciliação `6401bf3` → merge `3538cf8`. Ver §R.2.

A predição de §E/§E2 confirmou-se no ato: assim que a #48 entrou, a #41 passou a
`mergeable=False` / `mergeable_state=dirty` (conflito **exclusivamente documental**, nos 4
arquivos previstos).

Evidência mecânica reafirmada às 00:04Z de 03/12, sem tocar em nenhuma branch —
`git merge-tree --write-tree --name-only 823d75198 108a1146d`: **`CONFLICT (content)`** em exatamente
`docs/README.md`, `docs/contexto/ESTADO-ATUAL.md`, `docs/governanca/CI-E-PRS.md` e
`docs/governanca/MAPA-DOCUMENTAL.md`; `docs/contexto/PROXIMOS-PASSOS.md` e `tools/run_tests.py`
saem em `Auto-merging` **sem conflito**. Nenhum arquivo de código ou teste conflita — por isso a
reconciliação foi feita por união de conteúdo, e não por decisão de engenharia.

| Item | Valor |
| --- | --- |
| Branch de trabalho | `integration/i006-pr41-reconcile` (worktree `<RAIZ>/.workspace/worktrees/i006-rec41`) |
| Commit de reconciliação | **`0899ac7007c05b8731a4b3d0ed6b519da2300121`** — merge `--no-ff` com pais `823d75198` (main pós-#48) + `108a1146d8d479025773c6b7628d37f9fefad2c5` (head **inalterado** da #41) |
| Alcance | 17 commits da #41 + o merge; `git diff --stat origin/main HEAD` = **32 arquivos, +2973/−73** |
| Conflitos resolvidos | `docs/README.md`, `docs/governanca/MAPA-DOCUMENTAL.md`, `docs/governanca/CI-E-PRS.md`, `docs/contexto/ESTADO-ATUAL.md` — todos por **união**, preservando o conteúdo válido das duas operações (N-003 e I-005), sem sobrescrever nenhum lado |
| Correções factuais incluídas | cabeçalho de I-005 em `ESTADO-ATUAL.md` passa a registrar a **integração pela #48** (merge `823d75198`); linha do JOB-PRESO em `ESTADO-ATUAL.md`/`MAPA-DOCUMENTAL.md` atualiza o estado da #48 para **vigente na `main`**; o item de CI em `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` registra que os 6 checks fecharam `success` no head definitivo |
| Faixas na árvore reconciliada | `partition_modules('.')` = **smoke 29 / fast 33 / render 25**, união **58**, `unclassified: 0`, `absent: 0` (entra `test_ci_workflows` da N-003 sobre a base pós-#48) |
| Testes na árvore reconciliada | **Executados e registrados em Q.3.1** — fast 512/511 com 1 skip, 6 suítes da fila/release com 112 testes e 0 falhas, banda `--render` **oficial 374/373/0/0/1 `ok: true`** e por suíte com FFmpeg portável (convergentes) |
| Estado | **Não enviado ao remoto, sem PR, sem merge.** Aguarda autorização específica do titular |

**Q.3.1 — resultado dos testes na árvore reconciliada.** Executados por
`<RAIZ>/.workspace/logs/i006/rec41-run.sh` (23:23:32Z–23:45:40Z) e `rec41-render2.sh`, na worktree
`i006-rec41` com `HEAD=0899ac7007c05b8731a4b3d0ed6b519da2300121`, serializados em relação às faixas
anteriores por causa do `ArchivesGuard`.

Ambiente registrado (`rec41-render2.log`): Python **3.15.2**, Node **v26.13.1** (o `node` do
`PATH` desta estação), FFmpeg **9.1-essentials** e FFprobe do par portável
`<RAIZ>/.workspace/tools/ffmpeg/`, git **2.52.0.windows.1**, `REQUIRE_RENDER=1`, `PYTHONUTF8=1`.
A `platform_dist` está materializada na worktree. Uma primeira tentativa de banda às 23:45:42Z foi
**interrompida e invalidada**: o `PATH` fora declarado na forma Windows `C:/…`, que o MSYS não
resolve, e o preflight imprimiu `ffmpeg: command not found` — nenhuma suíte rodou sem FFmpeg e o
registro dessa tentativa não é evidência. O `PATH` passou à forma POSIX e o script ganhou preflight
abortivo.

| Medição | Resultado |
| --- | --- |
| Partições (`partition_modules`) | smoke **29** / fast **33** / render **25**, união **58**, `unclassified: 0`, `absent: 0` |
| `test_run_tests.py` (contrato de faixas) | **`Ran 47 tests … OK`** (`exit_run_tests=0`) |
| `run_tests.py --fast --json` | **512 testes, 511 `passed`, 0 `failed`, 0 `errors`, 1 `skipped`**, 323,259 s, `ok: true`, `guard_ok: true` |
| `test_studio_queue_finalization` | **9 OK** em 152,463 s |
| `test_queue_process_restart` | **3 OK** em 57,844 s |
| `test_studio_queue` | **12 OK** em 238,864 s |
| `test_studio_templates` | **6 OK** em 70,038 s |
| `test_release_audit` | **27 OK** em 102,603 s (26 na `main` + `test_07b_audio_declaration_is_measured_against_the_file`, da #41 — a declaração de áudio passa a ser conferida contra o arquivo real, porta do VIDEO CLEAN) |
| `test_video_studio` | **`Ran 55 tests … OK (skipped=1)`** em 374,046 s |
| **Banda `--render` por suíte** | **374 testes, 373 `passed`, 0 `failed`, 0 `errors`, 1 `skipped`** em 25 suítes — `ok: true`, `guard_ok: true`, prévia do TestLoader batendo **módulo a módulo** (tabela Q.3.1-A) |
| **Banda `--render` oficial (processo único)** | **374 testes, 373 `passed`, 0 `failed`, 0 `errors`, 1 `skipped`**, `returncode: 0`, `ok: true`, 2860 s (47,7 min) — **idêntica à soma por suíte**, com o mesmo conjunto de 25 módulos (Q.3.1-B) |

Somatório das 6 suítes isoladas da fila/release: **112 testes, 0 falhas, 1 `skipped`**. A `main`
pós-#48 mediu as mesmas suítes com 26 (release) e 55 (studio) — a reconciliação não regrediu nada.

**Limitação de método, registrada para não parecer granularidade inventada:** `run_tests.py` roda
todos os módulos de uma faixa num **único processo filho** (`_run_group` →
`python run_tests.py --_worker <módulos>`), captura o stderr com `capture_output=True` e guarda só
as **últimas 12 linhas** (`tail`) no JSON. O relatório oficial traz portanto totais **por banda**,
não por suíte; `failureNames` permite atribuir falhas ao módulo, mas skips não são enumerados. Para
cumprir "totais, skips e falhas por suíte", a banda de render foi medida chamando a **mesma rotina**
`run_tests._run_group` com **um módulo por chamada**, sob um `ArchivesGuard` próprio
(`rec41_render_suites.py` → `rec41-render-suites.json`), e a banda oficial `--render --json` roda em
seguida como artefato canônico do contrato (`rec41-render.json`). A soma por suíte e o agregado
oficial são conferidos entre si.

A validação deste método é direta na faixa `fast`: a contagem exata de casos por módulo
(`unittest.TestLoader`, sem executar) somou **512**, igual ao `total` executado pela banda oficial.
Na faixa `render` a mesma prévia dá **374 casos em 25 módulos**, e as suítes executadas bateram a
expectativa módulo a módulo (ex.: `test_recording_cuts` 15 = 15).

**Q.3.1-A — banda `--render` por suíte na árvore `0899ac7`.** Comando:
`<RAIZ>/.workspace/logs/i006/rec41_render_suites_resume.py`, que (i) reconstroi as 13 suítes já
medidas no run das 23:48:38Z — interrompido pelo harness em 13/25 módulos, não por falha de teste —
a partir de `rec41-render2.log`, (ii) executa **somente os 12 módulos faltantes** pela mesma rotina
oficial `run_tests._run_group(mod, [mod], root)`, sob `ArchivesGuard` próprio, e (iii) confere cada
suíte contra a expectativa estática do `TestLoader` (`rec41-loader-counts.json`). Artefato:
`rec41-render-suites.json`. A granularidade vem portanto de **dois runs**; o agregado canônico do
contrato continua sendo o run único de Q.3.1-B.

| Suíte | total | passed | failed | errors | skipped | tempo | veredito |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `test_audio_tts` | 9 | 9 | 0 | 0 | 0 | 18.5 | OK |
| `test_campaign_proof` | 5 | 5 | 0 | 0 | 0 | 8.7 | OK |
| `test_campaign_studio_e2e` | 2 | 2 | 0 | 0 | 0 | 49.0 | OK |
| `test_derivative_formats` | 13 | 13 | 0 | 0 | 0 | 33.5 | OK |
| `test_editorial_compose_render` | 4 | 4 | 0 | 0 | 0 | 6.0 | OK |
| `test_factory_cli` | 8 | 8 | 0 | 0 | 0 | 13.3 | OK |
| `test_multi_format` | 12 | 12 | 0 | 0 | 0 | 97.2 | OK |
| `test_preset_runner` | 19 | 19 | 0 | 0 | 0 | 46.8 | OK |
| `test_produce_carousel` | 7 | 7 | 0 | 0 | 0 | 14.5 | OK |
| `test_produce_v3` | 3 | 3 | 0 | 0 | 0 | 17.3 | OK |
| `test_produce_video` | 18 | 18 | 0 | 0 | 0 | 236.4 | OK |
| `test_queue_process_restart` | 3 | 3 | 0 | 0 | 0 | 57.7 | OK |
| `test_r002_pilot` | 5 | 5 | 0 | 0 | 0 | 22.0 | OK |
| `test_recording_cuts` | 15 | 15 | 0 | 0 | 0 | 175.1 | OK |
| `test_render_local` | 33 | 33 | 0 | 0 | 0 | 273.6 | OK |
| `test_render_pipeline` | 39 | 39 | 0 | 0 | 0 | 452.6 | OK |
| `test_scene_framing_preview` | 4 | 4 | 0 | 0 | 0 | 132.1 | OK |
| `test_studio_media` | 44 | 44 | 0 | 0 | 0 | 192.3 | OK |
| `test_studio_preflight` | 5 | 5 | 0 | 0 | 0 | 42.4 | OK |
| `test_studio_queue` | 12 | 12 | 0 | 0 | 0 | 244.4 | OK |
| `test_studio_queue_finalization` | 9 | 9 | 0 | 0 | 0 | 154.4 | OK |
| `test_studio_templates` | 6 | 6 | 0 | 0 | 0 | 75.0 | OK |
| `test_studio_video_api` | 8 | 8 | 0 | 0 | 0 | 46.4 | OK |
| `test_studio_work_backup` | 36 | 36 | 0 | 0 | 0 | 15.2 | OK |
| `test_video_studio` | 55 | 54 | 0 | 0 | **1** | 387.4 | OK |
| **Total (25 suítes)** | **374** | **373** | **0** | **0** | **1** | 2812 s (621 s + 2191 s) | **OK** |

Conferências dessa tabela:

- `conferencia_testloader esperado=374 obtido=374 igual=True` — nenhuma suíte da faixa deixou de
  entrar, e nenhuma executou contagem diferente da prévia estática.
- As 13 primeiras linhas pertencem ao run das 23:48:38Z (108 testes, 621 s, `skip=0`); as 12
  últimas, à retomada (266 testes, 2191 s, `skip=1`). O `durationSeconds` gravado no JSON (2194 s)
  é o relógio **da retomada**, não a soma das duas faixas; o tempo das suítes do run interrompido
  vem do log original.
- **Um único skip em toda a faixa: `test_video_studio`** — o mesmo skip já registrado na banda
  `fast` e em `main`, não uma regressão da reconciliação.
- `failureNames` vazio em todas as 25 linhas; `suites_com_falha: []`.
- Masters de mídia: 22 arquivos fotografados antes e depois, **0 divergentes** — a blindagem manual
  descrita adiante substituiu com evidência o `ArchivesGuard` vacuo da worktree.

**Achado sobre a blindagem — o `ArchivesGuard` foi vacuo nesta worktree.** A raiz do runner é a
worktree (`"root": "<RAIZ>/.workspace/worktrees/i006-rec41"`), e `archives_root(root)` aponta para
`<worktree>/.workspace/archives`, **diretório que não existe** na worktree. A prova está no próprio
artefato: `rec41-fast.json` registra `archivesGuard = {filesBefore: 0, restored: [], discarded: [],
ok: true}` — ou seja, `ok: true` aqui significa *"nada fotografado"*, não *"masters protegidos"*. Os
masters reais vivem em `<RAIZ>/.workspace/archives/` (8 mídias `mp4`/`png` e 2 `manifest.json`), e o
desenho atual do gate só os blindaria se o runner fosse executado com `root` no checkout principal —
o que esta etapa não fez para não tocar no checkout compartilhado com outras sessões. **Compensação
aplicada:** antes e depois de cada etapa os 22 arquivos de mídia do diretório real foram fotografados
por SHA-256 (`rec41-masters-before.json` / `-after.json` / `-before-banda.json` /
`-after-banda.json`) e comparados; divergência esperada e verificada: **0**. Adicionalmente, os 23
registrados nos `manifest.json` de `operacao-resultado-23` e `operacao-resultado-24` foram
reconferidos contra o conteúdo em disco às 00:02Z: **23/23 `OK`, nenhum divergente** — os masters
estão hígidos inclusive através da interrupção abrupta do runner descrita abaixo.

**Interrupção externa e retomada.** A etapa por suíte iniciada às 23:48:38Z foi **morta pelo harness**
em 13/25 módulos (23:59:03Z), sem executar o `finally` do `ArchivesGuard`. Nenhuma suíte ficou em
estado indeterminado: as 13 linhas já medidas foram reaproveitadas do log (`rec41-render2.log`) e as
12 restantes reexecutadas por `rec41_render_suites_resume.py`, que mede o mesmo caminho
(`run_tests._run_group`, um módulo por chamada) e **confere cada suíte contra a prévia do
`TestLoader`** (`rec41-loader-counts.json`). Consequência registrada sem disfarce: **a tabela por
suíte vem de dois runs** (13 + 12); o agregado canônico continua vindo de um **único** processo da
banda oficial `--render --json`. Se a soma por suíte divergir do agregado oficial, o oficial prevalece.

**Q.3.1-B — banda `--render` oficial (processo único) fechou idêntica à soma por suíte.** Comando
`python tools/run_tests.py --render --json` na worktree `i006-rec41` (árvore `0899ac7`), com
`REQUIRE_RENDER=1`, `PYTHONUTF8=1` e o FFmpeg/FFprobe portáveis 9.1-essentials em `PATH`; janela
**03/12 00:40:53Z → 01:28:34Z** (o harness ainda manteve o processo vivo até a gravação do JSON).
Artefato canônico: `rec41-render.json` (`mode: "render"`, 25 módulos na partição `render`).

| métrica | oficial (run único) | soma por suíte (Q.3.1-A) | divergência |
| --- | --- | --- | --- |
| `total` | **374** | 374 | 0 |
| `passed` | **373** | 373 | 0 |
| `failed` / `errors` | **0 / 0** | 0 / 0 | 0 |
| `skipped` | **1** | 1 | 0 |
| `expectedFailures` / `unexpectedSuccesses` | 0 / 0 | — | — |
| `failureNames` | `[]` | `[]` (25 linhas) | 0 |
| `returncode` / `ok` | 0 / **true** | true | 0 |
| duração | **2860,0 s (47,7 min)** | 2812 s (621 + 2191) | **+48 s (1,7 %)** |
| conjunto de módulos | 25 | 25 | **idêntico** (`set` igual, sem sobra nos dois sentidos) |

O desfecho do unittest confirma o JSON: `Ran 374 tests in 2859.597s` / `OK (skipped=1)`. A **única**
diferença é de relógio — 48 s a mais no run único são o custo de processo do runner (imports e
spawn) sobre a soma das 25 medições separadas, e não tempo de teste adicional; a contagem de casos é
bit a bit a mesma. Ou seja: **o método de retomada por suíte não inflou nem escondeu nada**, e a
tabela Q.3.1-A pode ser lida como decomposição confiável do agregado canônico.

Blindagem nesta execução: o `archivesGuard` do JSON volta a registrar `filesBefore: 0` — o mesmo
guard vacuo de worktree documentado abaixo, não uma proteção efetiva. A proteção real veio dos
snapshots SHA-256 dos 22 masters de mídia fotografados em `rec41-masters-before-banda.json`
(21:40 local, início) e `rec41-masters-after-banda.json` (22:28 local, fim): **22 × 22 entradas, 0
divergentes**. Nenhuma mídia foi escrita pela banda oficial.

**Conclusão da Q.3.1:** os três contratos pedidos estão atendidos na árvore reconciliada `0899ac7` —
faixa `fast` (512 testes, 511 `passed`, 0 `failed`, 0 `errors`, 1 `skipped`), 6 suítes de
fila/release (112 testes, 0 falhas) e a banda `--render` completa (**374/373/0/0/1**, `ok: true`) com
granularidade por suíte **e** agregado oficial convergentes. A reconciliação documental da #41 sobre a
`main` `823d751` não introduziu falha, erro nem skip novo em nenhuma das faixas.

**Q.3.2 — preservação verificada linha a linha.** Comparou-se o conteúdo que cada operação
acrescentou em relação à base comum `a89604c5b` com o texto final da árvore reconciliada (linhas de
tabela e separadores ignorados):

| Arquivo | linhas acrescentadas pela #41 | preservadas | linhas acrescentadas pela #48 | preservadas |
| --- | --- | --- | --- | --- |
| `docs/README.md` | 7 | **7** | 1 | 0 (reescrita deliberada) |
| `docs/governanca/MAPA-DOCUMENTAL.md` | 8 | **8** | 1 | 0 (reescrita deliberada) |
| `docs/governanca/CI-E-PRS.md` | 110 | **107** | 1 | 0 (mesma linha, unificada) |
| `docs/contexto/ESTADO-ATUAL.md` | 130 | **130** | 19 | **17** |
| **Total** | **255** | **252** | **22** | **17** |

Nenhuma diferença é perda de conteúdo; todas são as reescritas factuais intencionais do estado da
#48 (de "branch, sem merge" para "integrada em `823d751`") e a unificação da linha de contrato de
faixas em `CI-E-PRS.md`. A linha unificada mantém os **quatro** pontos de medição — `main f07c1c9a`
27/31/24 (união 55), com `test_studio_readiness` 28/32/24 (56), com `test_studio_queue_finalization`
da #48 28/32/25 (57) e com `test_ci_workflows` da #41 29/33/25 (união 58). **Único dado não
reproduzido na tabela:** a medição da #41 **na base própria** (`a89604c`, sem a #48) era
**29/33/24, união 57**; sobre a base reconciliada o `render` passa a 25 porque entra o
`test_studio_queue_finalization` da #48, e a união passa a 58. O número da base própria fica
registrado aqui, nesta linha, para não perder a procedência.

**Q.3.3 — procedimento de integração segura da #41 (para quando houver autorização).** Nenhum
destes passos foi executado:

1. Colocar a estação em dia: `git fetch origin --prune` e conferir que `origin/main` ainda é
   `823d75198` (se a `main` tiver avançado, refazer o merge de reconciliação sobre o novo head antes
   de integrar).
2. Enviar **só** a branch de reconciliação: `git push -u origin integration/i006-pr41-reconcile`
   (ela existe apenas nesta estação hoje; nenhum outro ref é tocado).
3. Abrir **PR nova** com base `main` e head `0899ac7`, em vez de empurrar um merge dentro de
   `codex/n003-operational-readiness`: assim a #41 original fica como registro do trabalho da N-003 e
   a reconciliação fica auditável como commit próprio. A #41 é então fechada com referência à nova PR
   (fechar também é ação visível e precisa de autorização). Alternativa que o titular pode preferir:
   a #41 está hoje em **Draft** (estado verificado às 23:49:38Z em `pr-41-now.json`) e o GitHub não
   mescla PR em Draft — empurrar o commit de reconciliação no ramo da #41 exige, além do push,
   **desmarcar o Draft da #41**; a PR nova dispensa esse passo, mas é criação de recurso visível.
   Em ambos os caminhos o merge em si é a ação que precisa de autorização explícita.

4. Antes de mesclar, conferir na API: `mergeable=True`/`clean`, checks do head, e que o head é
   exatamente `0899ac7007c05b8731a4b3d0ed6b519da2300121`.
5. Gate local correspondente: `python tools/run_tests.py --fast --json` (oficial) + as suítes da fila
   + a banda `--render` com o FFmpeg portável sob `<RAIZ>/.workspace/tools/ffmpeg/` — serializadas
   pelo `ArchivesGuard`.
6. Merge **commit `--no-ff`**, sem squash, sem rebase, sem force-push, com `sha` pinado; branch
   preservada.
7. Pós-merge: conferir pais do merge commit, checks da `main`, `git status --short` e atualizar
   `docs/contexto/ESTADO-ATUAL.md` / `docs/governanca/MAPA-DOCUMENTAL.md` se algo do registro mudar.
8. Não tocar em `codex/hf006-trilha-a`, `codex/hf006-hyperframes-production-consolidation` nem
   `codex/ns001-hf-v11-visual-refinement` nesta etapa.

### Q.4 (c) PR #49 — registrada no relatório, estado Draft preservado

> Estado em 03/12 00:08Z. A #49 saiu de Draft, foi re-pinada e mesclada às 14:25:07Z do mesmo dia
> (`402670164d54`), antes da #41. Ver §R.2.



A #49 já existia quando este adendo foi escrito; ela **não** foi criada por esta etapa e seu
estado Draft **não** foi alterado.

| Item | Valor |
| --- | --- |
| PR | **#49**, **Draft**, criada em 2026-12-02T22:15:09Z |
| Head | **`c583763f55d1b908fe31434ba078947a056fd105`** |
| Base | o head da **PR #47** (`68761d8b4`), mantendo o grafo real §I: #46 → #47 → #49 |
| Porte | 7 commits, 27 arquivos, +1310/−1 |
| CI | **6/6 `failure`** (matriz `HyperFrames 0.9.103` + `render real`, Ubuntu e Windows) |
| Causa raiz | determinística, não ambiental: `tools/tests/test_tenant_contracts.py::test_05b` compara `hyperframes.nativeProjectSha256Allowlist` com uma **lista literal de 3 hashes**, mas o head da #49 entrega **4**. A PR acrescenta o hash do novo projeto nativo `ns001-hf-v11` (`58e3930171ed67c1565552fa29352fc61ccfe65ab816754f216e7015ae57afd7`) em `tenants/marca-salao/guardrails.json` e **não** toca no arquivo de teste (27 arquivos alterados; entre eles só `guardrails.json` é contrato). Em `68761d8b4` (head da #47) os dois lados batiam em 3 |
| Conduta | nenhuma correção aplicada (auditoria autorizada, merge não autorizado); a correção pertence à frente da IDE 2 |
| **Atualizado 03/12 00:05Z** | **esta linha de causa raiz foi superada**: a branch da IDE 2 avançou e o `test_05b` passou a conferir. Head atual `79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f` — medição e método em **Q.4.3** |

### Q.4.1 Sequência de dependências reconfirmada na API (02/12, 23:30–23:35Z)

| PR | Branch de head | Head | Base real | Estado | Porte | `mergeable` / estado |
| --- | --- | --- | --- | --- | --- | --- |
| **#46** | `codex/hf006-trilha-a` | `fa015939d` | `main` `f07c1c9ac` | **Draft** | 4 commits, 6 arquivos, +374/−11 | `True` / `clean` |
| **#47** | `codex/hf006-hyperframes-production-consolidation` | `68761d8b4` | **head da #46** (`fa015939d`) | **Draft** | 8 commits, 30 arquivos, +1051/−7 | `True` / `clean` |
| **#49** | `codex/ns001-hf-v11-visual-refinement` | `c583763f5` | **head da #47** (`68761d8b4`) | **Draft** | 7 commits, 27 arquivos, +1310/−1 | `True` / **`unstable`** |

A dependência afirmada pelo titular confere: **#49 → #47 → #46**, em cadeia real de `base`, não
apenas numérica. Consequência prática para a autorização (c): **as três estão em Draft**, e o GitHub
não permite mesclar PR em Draft — logo, integrar a cadeia exige desmarcar #46 e #47 também, o que é
alteração de estado nas branches da IDE 2 e **não** foi feito aqui. A `base` da #46 ainda é
`f07c1c9ac` (dois merges atrás da `main`), mas o GitHub reporta `clean`: nenhuma reconciliação é
necessária antes do merge da #46.

**[Nota 03/12 00:05Z]** a linha da **#49** deste quadro é o snapshot de 23:30–23:35Z e está
congelado de propósito; o head da PR mudou para `79fe146c6` em seguida. A leitura vigente da #49, a
remedição do G7 e a reafirmação da ancestralidade estão em **Q.4.3**. #46 e #47 não se moveram.

### Q.4.2 Árvore reconciliada × cadeia HyperFrames (simulação, sem tocar nas branches da IDE 2)

Simulada em worktree descartável `sim/i006-compat` (`<RAIZ>/.workspace/worktrees/i006-compat`,
branch local temporária, **sem push**), empilhando as três PRs sobre `0899ac7` na ordem real:

| Passo | Head mesclado | Resultado | HEAD simulado | Arquivos trazidos |
| --- | --- | --- | --- | --- |
| base | — | — | `0899ac7` | — |
| + **#46** | `fa015939d1801b77bd0e1f08804ef79d08ef61a4` | **limpo** | `85f457a` | 6 |
| + **#47** | `68761d8b41784f0e4968ccb561c97d82f280cfc7` | **limpo** (só `Auto-merging tools/tests/test_tenant_contracts.py`, sem conflito) | `af27f65` | 30 |
| + **#49** | `c583763f55d1b908fe31434ba078947a056fd105` | **limpo** | `7c07539` | 27 |

- **Ancestridade confirmada:** o head da #46 é ancestral do head da #47, que é ancestral do head da
  #49 — é uma pilha real, então a ordem de merge é obrigatória.
- **Contrato G7 ao longo da cadeia:** `nativeProjectSha256Allowlist` vs a asserção de `test_05b`
  bate em `2/2` na base reconciliada e com a #46, bate em `3/3` com a #47, e rompia em `4 vs 3` com o
  head da #49 **então vigente** (`c583763f5`). **Superado:** a #49 avançou e a asserção foi alinhada;
  na cabeça atual a cadeia inteira confere (`4/4`) — ver **Q.4.3**. Portanto a reconciliação da #41
  não cria incompatibilidade com a cadeia HyperFrames, e a única incompatibilidade conhecida da
  cadeia foi sanada pela própria IDE 2 (Q.4).
- **Documentação:** #46/#47/#49 não tocam nenhum dos 4 arquivos reconciliados; os documentos novos
  da cadeia (`docs/migracao-hyperframes/HF-006-*`, `MATRIZ-DE-MIGRACAO.md`,
  `docs/homologacao/n004/NS001-HF-V11-*`) são indexados apenas pelo README da própria pasta e
  **não** por `docs/README.md` nem `docs/governanca/MAPA-DOCUMENTAL.md` — lacuna de governança P2,
  a resolver na integração da cadeia, não aqui.
- **Nenhuma branch da IDE 2 foi modificada, rebaseada ou enviada**; nenhuma PR saiu de Draft.

### Q.4.3 A #49 avançou durante a etapa — G7 remedido (03/12, 00:03–00:08Z)

A reconsulta de fechamento da autorização (c) mostrou que a branch da IDE 2 se moveu depois das
medições de Q.4/Q.4.1/Q.4.2. **Nenhuma branch foi tocada por esta sessão**; tudo abaixo é leitura.

| Item | Valor medido |
| --- | --- |
| Head anterior (registrado em Q.4) | `c583763f55d1b908fe31434ba078947a056fd105` |
| Head atual | **`79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f`** — confirmado na API (`pulls/49`) e em `git ls-remote origin refs/heads/codex/ns001-hf-v11-visual-refinement` |
| Commits novos | `32e7614` *"test(ns001): atualiza pin da allowlist nativa para a HF v1.1"* e `79fe146` *"docs(ns001): registra a suite de contratos do tenant e o achado do CI no relatorio"* |
| Histórico preservado | `c583763f5` **é ancestral** de `79fe146c6` (`git merge-base --is-ancestor`): acréscimo linear, sem rebase nem force-push |
| Estado | **Draft**, `base` = head da #47 (`68761d8b4`), `mergeable_state` = **`unstable`** (checks em aberto, não conflito) |

**Atualizado 03/12 01:02Z — o head da #49 voltou a avançar.** Durante a operação I-008 a branch
`codex/ns001-hf-v11-visual-refinement` recebeu `05bcb96d86d70e4f54b56b1926fa3c8a405cdbad`
(*"docs(ns001): fecha a verificacao de CI do PR #49 no relatorio e no corpo da PR"*), às 00:50:26Z.
A deriva é **exclusivamente documental** (`docs/homologacao/n004/NS001-HF-V11-PR-DRAFT.md` e
`NS001-HF-V11-REVISAO-VISUAL.md`; nenhum arquivo de `tools/`, `tests/`, `renderers/`, `tenants/` ou
`.github/`), então **nenhuma medição desta seção é invalidada**: os 11 blobs de código e teste usados
aqui permanecem idênticos entre `79fe146c6` e `05bcb96d8`. A PR passou a 10 commits, +1335/−1, e o
`mergeable_state` continuou `unstable` porque o push documental re-disparou os 4 checks `render real`
(`local-render-validation.yml` lista `docs/**` nos `paths:` de `push` e de `pull_request`). Medição,
método e consequência para a proposta de required checks estão em **I-008 §4.1 e §5.4**; a árvore
combinada foi reconstruída sobre o head novo como `f325ab1`. Registro aqui, e não em edição linha a
linha, para preservar a data real de cada leitura.

**Método (read-only, sem worktree nem branch):** `git merge-tree --write-tree`, conferindo o
conteúdo do resultado com `git show <árvore>:<caminho>`.

| Simulação | Árvore resultante | Conflitos |
| --- | --- | --- |
| `0899ac7` × #46 (`fa015939d`) | `321d5eb71476a3d782e7f8fd7c4a2296fb697f10` | **0** |
| `0899ac7` × #47 (`68761d8b4`) | `a9ad74ee5f440f0096d4502ff38e3fc60d5a3fb1` | **0** |
| `0899ac7` × #49 (`79fe146c6`) | `f33d2d0d6f87ba620a54cf780a3c14945beff9c8` | **0** |
| `af27f65` (= #41+ #46 + #47) × #49 (`79fe146c6`) | **`f33d2d0` — a mesma árvore** | **0** |

A última linha é um cruzamento útil: empilhar a cadeia inteira ou mesclar a #49 direto sobre a base
reconciliada produz **a mesma árvore**, o que confirma que a #49 já carrega #46 e #47 como
ancestrais (`fa015939d → 68761d8b4 → 79fe146c6`, ambos `SIM` no teste de ancestralidade) e que a
reconciliação da #41 não introduz conteúdo concorrente na cadeia.

**G7 refeito na cabeça nova.** Em `t(af27f65 × 79fe146)`:

- `tenants/marca-salao/guardrails.json` → `hyperframes.nativeProjectSha256Allowlist` = **4**
  entradas: `cc36aeab…`, `cd733af0…`, `05f2d153…`, `58e39301…`;
- `tools/tests/test_tenant_contracts.py::test_05b` → asserção literal com **4** pins, **na mesma
  ordem e mesmos valores**;
- resultado: **`G7_CONFERE = True`**. A causa dos 6/6 `failure` descrita em Q.4 existia no head
  `c583763f5` e foi corrigida dentro da própria PR pelo commit `32e7614`. Não houve intervenção
  desta sessão.

**CI do head novo:** 6 check-runs — **2 `completed/success`** e **4 `in_progress`**, os quatro
sendo `ubuntu-latest · render real` e `windows-latest · render real` **duplicados**, que é
exatamente o mecanismo de contexto repetido documentado em Q.6, item 5 (mesmos `paths:` em `push` e
`pull_request`). Enquanto esses renders não fecham, `mergeable_state` permanece `unstable` — sem que
haja qualquer conflito de conteúdo com a `main` ou com a base reconciliada.

**Consequência para a cadeia HyperFrames:** com o head atual, **não há incompatibilidade de conteúdo
conhecida** em #46 → #47 → #49 contra `0899ac7`. O que separa a cadeia de um merge são (i) os checks
de render do head novo e (ii) os três estados Draft, cuja remoção não é autorizada nesta etapa.

### Q.5 (c) Roteamento de novas produções para HyperFrames × MKT-VIDEO-003


Confronto entre a implementação das branches #46/#47/#49 e a decisão vigente, que em §7 diz:
"`hyperframes` (padrão para novas composições validadas), `local-proof-render`/`local-pipeline-render`
(legado/fallback), e o manifesto de entrega registra qual motor produziu a peça. **Fallback nunca é
silencioso.**"

| Caminho | Estado | Conformidade |
| --- | --- | --- |
| Studio / fila de produção | HyperFrames é modalidade de primeira classe (`VALID_MODALITIES = ('video','carousel','motion','hyperframes')`), **mas só entra na lista quando o próprio trabalho declara `renderer.adapter == "hyperframes"`** (`tools/studio_queue.py:790`). Nesse caso a disponibilidade é condicionada ao runtime pronto (`hyperframes_runtime_ready`, `:51`) e o motivo de indisponibilidade é **registrado** em `unavailableReason` (`:804-806`) em vez de omitido; o snapshot grava `renderer: {adapter, mode: native, nativeProject}` (`:490-492`) e o item carrega essa escolha (`:1490`) | **Compatível com MKT-VIDEO-003** §5 (adaptador), §7 (seleção **explícita e registrada**) e §10 (sem publicação) |
| Despacho do render | por modalidade: `hyperframes` → `tools/render_hyperframes.py`, `carousel` → `produce_carousel.py`, demais → `produce_video.py` (`tools/studio_queue.py:1717-1722`) | Compatível |
| Falha de ambiente | preflight emite check **bloqueante** `ENV_MISSING_HYPERFRAMES` com a ação corretiva quando o runtime falta a um trabalho HF (`:1931-1955`) | **Fallback não silencioso** — conforme §7 |
| CLI `tools/produce_video.py --renderer` | `default='ffmpeg'`, `choices=('ffmpeg','hyperframes')` (`:607`), com delegação explícita a `render_hyperframes.py` | **Lacuna de padrão.** Entrada legada do usuário; não desvia nenhum job HF, mas o default não expressa "HyperFrames como padrão para novas produções" |

**Veredito:** no caminho que o fluxo de produção realmente usa, a decisão está implementada na
substância — escolha por trabalho, registro no snapshot/manifesto e indisponibilidade anunciada, sem
fallback silencioso. A exceção é o default do CLI cru (`ffmpeg`), documentado como legado e
**não alterado** nesta etapa.

Há uma diferença de **mecanismo** que vale registrar explicitamente: nada no código promove
HyperFrames como *default* de um trabalho novo. A adoção do motor depende de quem cria o trabalho
declarar `renderer.adapter: "hyperframes"`. Em termos de MKT-VIDEO-003 §7, o lado "explícita e
registrada" está garantido; o lado "padrão para novas composições validadas" é **convenção
editorial**, não invariante de sistema. Consequências práticas:

1. Uma nova produção criada sem a declaração vai para o motor legado **sem violar** a política
   (a escolha foi explícita), mas também **sem que ninguém a registre como exceção**.
2. A forma barata de fechar essa lacuna **sem tocar código** é uma linha em `WORKFLOW.md` e no
   fluxo de criação de trabalho: "produção nova do Marca Salão declara `renderer.adapter:
   hyperframes`". Isso é decisão editorial do titular, não defeito técnico.
3. Inverter o default do CLI, ou exigir o campo no esquema de trabalho, é mudança de comportamento
   com teste próprio — classificada P1 em §L e **fora do escopo** desta rodada (sem novas frentes).

Sobreposição de arquivos entre a #48 e #46/#47/#49: **zero** — as integrações são independentes.

### Q.6 (d) Required checks — proposta, **nenhuma regra alterada**

Os quatro gates candidatos, com o nome exato do context reportado pelo GitHub App
`github-actions` (`app_id` **15368**):

| # | `context` exato | Arquivo | Custo medido | Gatilho |
| --- | --- | --- | --- | --- |
| 1 | `ubuntu-latest · render real` | `.github/workflows/local-render-validation.yml` | ~36–73 min | `push`/`pull_request` com filtro `paths:` |
| 2 | `windows-latest · render real` | idem (matriz Ubuntu/Windows) | ~36–73 min | idem |
| 3 | `ubuntu-latest · HyperFrames 0.9.103` | `.github/workflows/hyperframes-validation.yml` | ~2–10 min | `pull_request` **sem** filtro de caminhos |
| 4 | `windows-latest · HyperFrames 0.9.103` | idem (matriz) | ~2–10 min | idem |

Riscos e impacto sobre a integração:

1. **Check obrigatório que nunca roda pendura a PR.** O filtro `paths:` de
   `local-render-validation.yml` cobre `tools/**`, `platform/**`, `schemas/**`, `tenants/**`,
   `docs/**`, `tests/e2e/**`, as pastas de entregas e o próprio workflow, mas **não** cobre
   `renderers/**`, `marcas/**` nem `03-anuncios/**`; se os gates 1 e 2 forem obrigatórios tal como
   estão, uma PR que só toca esses caminhos fica **permanentemente pendurada**. A proteção clássica
   (`required_status_checks`) não tem campo "exigir só se o check rodou" — a variante atual é
   `checks: [{context, app_id}]`, que continua exigindo a presença do report.
2. **Custo.** Tornar os 4 obrigatórios significa que **toda** PR espera a matriz de render real
   (até ~73 min por sistema) ou exige ampliar o `paths:` antes da ativação. O efeito colateral é
   asimétrico: como `docs/**` está no filtro, uma PR só de documentação (como a deste relatório)
   paga o gate caro de render, enquanto uma PR que mexe no motor `renderers/**` não o dispara.
3. **Barato e incondicional.** Os dois gates de HyperFrames rodam em toda PR e custam minutos;
   são os candidatos de menor risco para `required`.
4. **Revisão e admins.** `required_approving_review_count: 1` **não** impediu os merges da #40 e
   da #48 (ambos com 0 revisões, `enforce_admins: true`): enquanto o merge for feito como admin,
   a regra é nominal. Restrições de push/branch não estão disponíveis em repositório pessoal e
   `/rulesets` está vazio, então a API clássica é o único meio aqui.
5. **Contexto duplicado no mesmo head.** O `local-render-validation.yml` declara **os mesmos
   `paths:` nos dois gatilhos** (`push` e `pull_request`), e `docs/**` está nessa lista. Medido em
   `<RAIZ>/.workspace/logs/i006/pr50-checks.json`: o head da própria PR deste relatório
   (`1e242e5fe`) tem **6 check-runs**, dos quais **4** são `render real` — dois runs de cada
   sistema, um do evento `push` da branch (check-suite `127102485999`, 23:22:45Z) e outro do evento
   `pull_request` (suite `127102549539`, 23:22:55–56Z), ambos do mesmo workflow
   *"Validar render local de prova"* e do mesmo App. Enquanto nenhum check é obrigatório isso só
   desperdiça runners; se os gates 1 e 2 virarem `required`, o mesmo `context` passa a chegar por
   duas suítes, e a PR fica refém de **ambos** os runs — um run de `push` cancelado ou
   *superseded* não tem como satisfazer o gate. Antes de ativar 1 e 2 é preciso deduplicar os
   gatilhos (remover `docs/**` do bloco `push`, ou condicionar o job ao evento), o que é mudança de
   workflow e portanto fora do escopo desta etapa.

**Adendo medido no head da #41 (`108a1146d`, `<RAIZ>/.workspace/logs/i006/pr41-head-checks.json`).**
A superfície real de CI de uma PR desta árvore é maior que os quatro contextos acima: são
**18 check-runs, todos `success`**, em **5 famílias** de `context` —

| Família de `context` | Workflow de origem | `paths:` do gatilho | Custos medidos no head da #41 |
| --- | --- | --- | --- |
| `ubuntu-latest/windows-latest · Node 22` / `· Node 24` | `platform-validation.yml` | **filtrado**: `platform/**` + o próprio workflow | 30–60 s |
| `ubuntu-latest/windows-latest · Astryx Studio Frontend` | `studio-frontend-ci.yml` | **filtrado**: `tools/studio/**`, `tools/video_studio.py`, os 2 testes do gate + o workflow | 3,6–4,6 min |
| `ubuntu-latest/windows-latest · render real` | `local-render-validation.yml` | **filtrado**: lista do item 1 (inclui `docs/**`) | 35,9 / 57,6 / 61,8 / 71,8 min |
| `ubuntu-latest/windows-latest · HyperFrames 0.9.103` | `hyperframes-validation.yml` | **sem filtro** — `on: pull_request` puro | 2,3–8,2 min |

Cada família `render real` aparece **duas vezes** no mesmo head exatamente pelo motivo do item 5
(`push` + `pull_request` com os mesmos `paths:`); os 7 runs do head estão em
`<RAIZ>/.workspace/logs/i006/pr41-head-runs.json` (3 workflows × 2 eventos + HyperFrames). Não há
nenhum arquivo sob `platform/` na #41 — o que fez `platform-validation.yml` rodar foi o filtro dele
mesmo incluir **o próprio arquivo de workflow** (`.github/workflows/platform-validation.yml`,
+1/−0), o mesmo mecanismo que dispara `studio-frontend-ci.yml` (+1/−0) e
`local-render-validation.yml` (+5/−0). Consequência para a proposta: das cinco famílias,
**só a de HyperFrames é incondicional**; Node 22/24 e Astryx são baratos mas também filtrados por
caminhos, portanto sofrem do mesmo risco do item 1 (PR que não toca aquele diretório nunca reporta o
contexto e fica pendurada se ele for obrigatório). Existem ainda `temporal-pilot-ci.yml`
(`orchestration/temporal/**`) e `video-preview.yml` (só `push` de `02-reels-shorts/**/*.mp4` e
`release`), que **não** rodaram nesta cabeça e reforçam o ponto: obrigatório sem cobertura é trava.
**Nada foi ativado**: a tabela é insumo de decisão do titular.

**Recomendação apresentada (não aplicada):** tornar obrigatórios apenas os contextos 3 e 4 na
faixa de PR, mantendo 1 e 2 como checks informativos até que o `paths:` do
`local-render-validation.yml` seja alargado a `renderers/**`, `marcas/**` e `03-anuncios/**`.
Ativação exige autorização específica do titular — nenhuma regra de proteção foi modificada.

### Q.7 Autorizações pendentes ao fim desta etapa

| Frente | O que depende do titular |
| --- | --- |
| #41 | autorizar (ou não) o merge do commit de reconciliação `0899ac7` — a branch `integration/i006-pr41-reconcile` ainda **nem foi enviada ao remoto**, então a autorização cobre dois atos: o `push` do ramo e o merge (`--no-ff`, sem squash) sobre a `main`. Alternativa equivalente: autorizar que a reconciliação seja feita direto no ramo da PR, o que muda o head da #41 e também exige autorização explícita (Q.3.3) |
| #46 → #47 → #49 | autorizar a sequência de merges. **Atualizado 03/12 01:02Z:** a correção do G7 já foi feita pela IDE 2 (`32e7614`, Q.4.3) e o head avançou de novo, só que por documentação (`05bcb96d8`). O que falta não é conteúdo: é a CI do **head vigente** fechar — no `05bcb96d8`, 2 checks HyperFrames `success` e 4 `render real` ainda `in_progress` (I-008 §4.1) — e **re-pinar o SHA da #49 no ato do merge**, porque o ramo está ativo |
| Required checks | autorizar ativação, e quais dos 4 contextos (Q.6). Pré-requisito técnico registrado em Q.6 item 5: deduplicar os gatilhos `push`/`pull_request` antes de tornar `render real` obrigatório |
| Draft de #41/#46/#47/#49 | as quatro estão em Draft e o GitHub não mescla PR em Draft: autorizar desmarcar o estado (nenhuma foi alterada aqui), com coordenação prévia da IDE 2 para #46/#47/#49 |
| Revisão humana | 1 aprovação por PR, se o titular quiser o registro não-nominal |
| Limpeza | autorizar remoção das worktrees `i006-rec41` e `i006-docs` após decisão sobre os ramos |
| → **03/12 (I-013)** | #41/#46/#47/#49 **foram mescladas** (§R.2) e seus Drafts caíram por integração, não por desmarcação manual; a worktree `i006-docs` **continha um commit não publicado** (`b026efd`) na própria branch da PR #50 — foi a base escolhida pelo titular para esta reconciliação (§R.8). `i006-rec41` segue existente e intocada. |

---

## R. Adendo de 03/12/2026 — estado posterior às integrações (operação I-013)

Redigido durante a reconciliação da branch da PR #50 com a `main`, em worktree isolada
(`<RAIZ>/.workspace/worktrees/i013`). Nenhuma linha de §A–§Q foi reescrita; esta seção acrescenta o
que só se sabia depois.

### R.1 Como ler este relatório

| Bloco | Janela de medição | Natureza |
| --- | --- | --- |
| §A–§P | 02/12 21:50Z–23:15Z | **Estado histórico**: snapshot do que a auditoria I-006 viu naquele momento |
| §Q | 02/12 23:00Z–03/12 01:28Z | Execução da autorização controlada (merge da #48, preparações da #41 e da #49) |
| §R | 03/12 ~21:00Z | **Estado atual**: o que já foi integrado, o que resta pendente e onde mora a evidência |

Frases como "PR aberta", "não executado", `main = a89604c` ou "13 PRs abertas" continuam corretas
como registro da hora em que foram medidas. Para saber o estado de agora, leia R.2–R.5.

### R.2 Integrações concluídas depois da medição

Todas por **merge commit** (nunca squash), cada uma com o SHA do head pinado no ato:

| PR | Merge commit na `main` | UTC | Conteúdo trazido |
| --- | --- | --- | --- |
| #40 | `a89604c5b5a8…` | 02/12 18:05:10Z | Consolidação noturna N-001 (18 commits, 28 arquivos, +2062/−74) |
| #48 | `823d75198ee3…` | 02/12 23:01:18Z | I-005 — correção do defeito I-22 (fila presa em `running`) |
| #46 | `ffb397ac…` | 03/12 03:18:04Z | HF-006 Trilha A — roteamento de motor HyperFrames |
| #47 | `40577294…` | 03/12 11:44:33Z | HF-006 Trilha B — composição nativa NS-001 HF v1 |
| #49 | `402670164d54…` | 03/12 14:25:07Z | NS-001 HF v1.1 — refinamento visual |
| #41 | `3538cf80303e…` | 03/12 18:51:07Z | N-003 — estabilização operacional (6 auditorias, parecer da #40, relatório final, gates) |

A simulação da §E e o gate da §E2/§Q.3 descreviam a integração da #41 como **preparada**; ela foi
executada em 03/12, sobre o commit de reconciliação `6401bf3` (base `402670164d54`), com diff de
31 arquivos / +3.031 / −78 na `main`. A ordem real de entrada na `main` foi a recomendada em §I:
#48 → #46 → #47 → #49 → #41.

### R.3 Estado atual da `main`

- `origin/main` = **`3538cf80303e4333f7e5b4a8812b244fc6eca5e1`** (merge da #41). É o mesmo commit desde
  03/12 18:51Z; a PR #50 não o alterou.
- Checks de `push` naquele SHA: **8 check-runs, 8 `success`** — 4 `platform-validation` (Node 22/24 ×
  ubuntu/windows), 2 `studio-frontend-ci` (Astryx) e 2 `local-render-validation · render real`
  (ubuntu 61,3 min / windows 46,1 min). Nenhum `in_progress`, `queued` ou `skipped` contado como sucesso.
- **`hyperframes-validation.yml` não dispara em `push`** (só `pull_request` + `workflow_dispatch`),
  exatamente como §B e §J já advertiam: a cobertura HyperFrames da `main` continua existindo apenas
  por SHA de PR. A prova dos 18 testes Node (`network-guard.test.mjs` incluído) é o verde do run de
  `pull_request` do head da #41, não um run na `main`.
- Proteção da `main` re-lida em 03/12: `required_status_checks: null`,
  `required_pull_request_reviews: null`, `required_linear_history: false`,
  `allow_force_pushes: false`, `enforce_admins: true`, `rulesets: []`. **A proposta de required checks
  da §Q.6 continua sem efeito** — nenhum contexto foi tornado obrigatório.
- Contrato de tempo: `local-render-validation.yml:59` está em `timeout-minutes: 120` desde o merge da
  #41; o piso `JOB_TIMEOUT_FLOORS = {"render-real": 90}` em `tools/tests/test_ci_workflows.py` é
  asserção de mínimo (`assertGreaterEqual`), ou seja, **90 não pode ser baixado** e 120 é margem, não
  exigência.
- Banda oficial `--fast` na `main` integrada: **513 / 511 pass / 0 fail / 0 err / 2 skip**, `ok: true`,
  327,5 s. Bloco crítico: 201 / 0 / 0 / 1 skip. Paridade com a baseline da árvore reconciliada.

### R.4 O que cada seção anterior agora supera

| Seção | O que dizia | O que é hoje |
| --- | --- | --- |
| §A | 13 PRs abertas; `origin/main = a89604c`; 18 worktrees | 11 PRs abertas (§R.5); `origin/main = 3538cf8`; 27–28 worktrees nesta estação |
| §B | main em `a89604c` (merge da #40) | 5 merges depois; ver R.3 |
| §C | #40 confirmada integrada | continua correta |
| §D/§E | #41 Draft, 4 conflitos documentais previstos, simulação | reconciliação real executada em `6401bf3` e mesclada em `3538cf8` |
| §F/§O | I-005 "não integrado" à época; CI da #48 em fechamento | #48 mesclada em 02/12 23:01:18Z; **a linha de status do relatório I-005 continua vencida** (§R.7) |
| §G/§H | #46 e #47 abertas, em Draft | ambas mescladas (§R.2) |
| §J | recomendação de required checks, nada alterado | continua nada alterado |
| §Q.3 | "reconciliação da PR #41 preparada, **merge não executado**" | executado em 03/12 18:51:07Z |
| §Q.4/§Q.4.3 | #49 Draft, G7 remedido, head derivando | #49 mesclada em `402670164d54` |
| §Q.7 | autorizações pendentes | as de merge foram autorizadas e executadas; required checks, limpeza de worktrees e a correção do I-005 seguem pendentes |

### R.5 PRs ainda pendentes (censo da API em 03/12, ~21:00Z)

Onze abertas, **nenhuma** com `stack` nativo preenchido:

| PR | Draft | Base × head | Natureza do que falta |
| --- | --- | --- | --- |
| #1 | sim | `62a54a585` × `ed43716fe` | Memória ai-memory — decisão de escopo, atrasada desde 03/11 |
| #30 | não | `3235d8386` × `7d3dc73d2` | bump do grupo astryx — base vencida (a `main` andou 5 merges) |
| #31 | sim | `bcabc0096` × `675e2c49d` | docs/contexto handoff pós-#29 — conteúdo histórico |
| #34 | sim | `1efecbb01` × `2bb1414ec` | Video Studio: VIDEO CLEAN no painel + 4:5 nativo |
| #35 | sim | `2bb1414ec` × `3cf2fdc46` | Op 26 — qualidade criativa v3 (base é o head da #34: cadeia manual) |
| #39 | não | `3235d8386` × `fa82362e2` | bump de vite — base vencida |
| #43 | sim | `f07c1c9ac` × `a24ec8496` | docs(homologacao) N-004 — base vencida em 4 merges |
| #44 | sim | `a24ec8496` × `4482124a9` | NS-001 v2.9 (base é o head da #43) |
| #45 | sim | `4482124a9` × `ea9e22636` | NS-001 v2.9.1 (base é o head da #44) |
| #50 | sim | `823d75198` × head desta branch | este relatório + os dois índices; reconciliada em §R.8 |
| #51 | sim | `3538cf803` × `6f60874b8` | roadmap MKT-FUTURE-REANIMATE-001 — **intocada pela I-013** |

Leitura prática: #43→#44→#45 formam uma cadeia manual (cada base é o head da anterior), então
qualquer integração fora de ordem muda o diff das três. #30 e #39 têm base em `3235d8386` (30/11) e
precisam de rebase/merge da `main` antes de qualquer decisão de merge.

### R.6 Relatórios e evidências que vivem só em `.workspace/`

`.workspace/` é ignorado pelo Git e **não sincroniza** entre estações. O que está versionado deste
ciclo é apenas: este relatório (PR #50), `JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` (#48) e as seis
auditorias + parecer + relatório final da N-003 (#41). Todo o resto é local da estação:

| Diretório | Arquivos | KiB alocados | O que guarda |
| --- | --- | --- | --- |
| `.workspace/logs/i006/` | 61 | 971 | censo de PRs, matriz de conflitos, corridas da árvore simulada, banda `--fast`/`--render` |
| `.workspace/logs/i006-ci/` | 23 | 1.320 | JSONs de check-runs, runs, jobs e cópias dos workflows da `main` |
| `.workspace/logs/i008/` | 93 | 2.188 | relatório do gate final + árvores reconciliadas + evidência da cadeia #41→#46→#47→#49 |
| `.workspace/logs/i009/` | 46 | 667 | preparação da #46, deriva da #49, documentos resolvidos da simulação |
| `.workspace/logs/i010/` | 86 | 1.546 | integração da #46 (pré/pin/pós, checks) |
| `.workspace/logs/i011/` | 196 | 4.232 | fechamento da #47, Etapas A e B da #49, parecer de prontidão da #41, prontuário |
| `.workspace/logs/i012/` | 35 | 809 | reconciliação da #41 e relatório pós-merge |
| `.workspace/logs/i012-posmerge/` | 17 | 192 | banda dirigida, `fast-posmerge.json`, CI gate a gate |
| `.workspace/logs/i013/` | 3 | 40 | relatório da reconciliação, parecer e a proposta de promoção I-008…I-012 |
| `.workspace/tmp/i013/` | 16 | 99 | preflight (`ls-remote`, PRs #50/#51), scripts e saídas de `merge-tree`, união de índices, verificação por chave, varredura de glifos e links |

Método: contagem de arquivos por `find`, tamanho por `du -sk` (blocos alocados, que superestimam o
conteúdo: somando `os.path.getsize` dos arquivos de `i011/` o total é 3.858.336 bytes, não
4.232 KiB). Medido em 03/12/2026 nesta estação.

Consequência registrada: um relatório que só existe em `.workspace/` não prova nada em outra
estação. A promoção dos relatórios I-008…I-012 para `docs/auditorias/` foi **proposta**, não
executada — a relação de documentos, tamanhos, dependências de indexação e riscos de duplicação está
em `<RAIZ>/.workspace/logs/i013/PROPOSTA-PROMOCAO-RELATORIOS-I008-I012-2026-12-03.md`, porque
versionar os 10 relatórios de uma vez significaria **397.558 bytes / 4.851 linhas** adicionais
contra as 1.286 desta PR — ampliaria a #50 para além do que foi autorizado.

### R.7 Referências ao incidente `JOB-PRESO-EM-RUNNING-I005` (verificação pedida)

Cinco arquivos citam o incidente; **três estão corretos e dois continuam vencidos**:

| Fonte | O que afirma | Estado |
| --- | --- | --- |
| `docs/README.md` (linha do I-005) | "integrado na `main` pela PR #48, merge `823d751` (02/12/2026)" | correto |
| `docs/governanca/MAPA-DOCUMENTAL.md` | "vigente na `main` (criado na base `a89604c`, integrado pela PR #48, merge `823d751`)" | correto |
| `docs/contexto/ESTADO-ATUAL.md` | tabela de integrações (linha 19): `#48` … head `07b9462` … merge `823d751` … "02/12 23:01"; §I-005 (linha 174) redigido como "Estado **à época**: implementado e testado na branch" | correto |
| `docs/contexto/PROXIMOS-PASSOS.md` | seção "I-005 — Fila do Video Studio (02/12/2026)": "Corrigido **em branch** (`codex/i005-queue-liveness`), **sem merge**" + item 1 "**Aguardar autorização do titular para integrar a PR Draft da I-005**" | **vencido**: a #48 foi mesclada em 02/12 23:01:18Z. Num documento de *próximos passos*, sem marcador de época, isso instrui o leitor a esperar um ato já concluído |
| `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` | **linha 9**: "Estado: implementado e testado em branch; não integrado (sem merge)"; **linhas 133–136**: "6 check-runs disparados em `1457f7ec` … todos `in_progress` no fechamento desta operação … confira na PR #48 antes de mesclar" | **vencido**: a #48 foi mesclada em 02/12 23:01:18Z e os 6 checks fecharam `success` (medição §O: "#41 18/18, #46 4/4, #47 10/10, #48 6/6 — 38/38 success"). A correção que §L.2 e §O adiaram para "o commit de reconciliação documental" **nunca foi feita**. |

Por que a correção **não** entrou nesta PR: os dois arquivos vencidos pertencem a outras operações
(I-005 e o par de contexto), já estão na `main`, e editá-los aqui ampliaria o diff da PR #50 para além
do escopo autorizado (relatório I-006 + os dois índices). São remendos curtos, com nota aditiva
datada e sem apagar a medição original, e dependem de autorização específica do titular — registrados
como pendência R.9 e na proposta de próximos passos da I-013.

Nada nesta seção apaga a medição original: as linhas 133–136 eram verdadeiras às 22:19:47Z de 02/12.

### R.8 Esta reconciliação (PR #50)

- **Preflight:** `origin/main = 3538cf80303e…` e a ponta remota da branch `docs/i006-consolidacao`
  continuava `c8d56105fa56…` (intacta desde 03/12 00:08Z). A PR estava `open`/`draft`, com
  `mergeable=False`, `mergeable_state="dirty"` — o conflito previsto em `docs/README.md` e
  `docs/governanca/MAPA-DOCUMENTAL.md` realmente existente.
- **Achado de divergência local:** a worktree `.workspace/worktrees/i006-docs` mantinha a branch local
  em `b026efdadbc9…` (02/12 22:30:26, "docs(i006): fecha a banda `--render` da árvore reconciliada com
  a tabela por suíte", +120/−9 só neste relatório), **descendente direto** de `c8d5610`. Ou seja: o head
  publicado da PR não continha o fechamento da §Q. O titular escolheu reconciliar sobre `b026efd`.
- **Merge:** `git merge --no-ff origin/main` → commit `f6f76a1`, pais
  `b026efd` + `3538cf8`. Dois conflitos de conteúdo, ambos blocos de índice de tabela.
- **Resolução (união semântica, não `--ours`/`--theirs`):** em `docs/README.md` e
  `docs/governanca/MAPA-DOCUMENTAL.md` foram mantidas **todas** as linhas vindas da `main` (famílias
  N-001/N-003/N-003A), a linha duplicada do I-005 ficou **uma vez só**, com a redação canônica da
  `main` (mais explícita: "criado na base `a89604c`, integrado pela PR #48, merge `823d751` de
  02/12/2026"), e a linha exclusiva da branch (o relatório I-006) foi acrescentada no fim, mantendo a
  ordem cronológica das tabelas. Verificação por chave de linha: **zero linhas de tabela perdidas de
  nenhum dos dois pais**, zero marcadores de conflito.
- **Esta seção** é a única alteração de corpo do relatório além das três notas aditivas em §L.2, §O e
  §Q.7. As medições anteriores permanecem como foram medidas.

### R.9 Pendências que continuam fora desta reconciliação

1. Corrigir as duas fontes vencidas do incidente (§R.7): o cabeçalho (linha 9) e a linha de CI
   (133–136) do relatório I-005, e a seção "I-005 — Fila do Video Studio" de
   `docs/contexto/PROXIMOS-PASSOS.md` — exige autorização específica.
2. Promover os relatórios I-008…I-012 para `docs/auditorias/` (§R.6) — a proposta com os 10
   documentos, bytes, linhas, dependências de indexação e riscos está em
   `<RAIZ>/.workspace/logs/i013/PROPOSTA-PROMOCAO-RELATORIOS-I008-I012-2026-12-03.md`; execução não
   autorizada nesta operação.
3. Ativar required checks (§Q.6) — proposta, sem efeito.
4. Decidir o destino das worktrees `i006-rec41`, `i006-docs` e `i041-tree`.
5. Atualizar o checkout principal desta estação (`behind 220`): nenhuma leitura de conteúdo da `main`
   deve ser feita a partir dele enquanto estiver atrasado (§A).
6. Nenhum gate automatizado cobre os índices documentais: a busca nos 58 módulos de `tools/tests/`
   não acha nenhuma referência a `docs/README.md`, `MAPA-DOCUMENTAL.md`, `docs/auditorias/` ou
   `DOCUMENTACAO.md` (a única citação a `docs/` é o fixture em
   `tools/tests/test_tenant_contracts.py:91`). Índice quebrado não falha em CI — é exatamente a
   lacuna que `docs/governanca/DOCUMENTACAO.md` §6 descreve como "proposta, não implementada".

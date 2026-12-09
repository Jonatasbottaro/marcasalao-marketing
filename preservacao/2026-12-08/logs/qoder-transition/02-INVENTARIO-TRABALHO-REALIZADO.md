# 02 — Inventário do trabalho realizado (MISSÃO QODER-01, ETAPAS B + C)

Todas as medições abaixo foram feitas **por esta sessão** (`30051992…`) a partir de artefatos reais — ledger, Git,
arquivos versionados e GitHub API — e não do `lastRunStatus` do agendador nem do relato narrativo dos runs.
Carimbo da coleta: 2026-12-07T15:42Z–15:52Z. Faixa UTC = horário local − 3 h.

## 1. Estado Git da estação (ETAPA B)

| verificação | resultado medido |
|---|---|
| `git rev-parse --show-toplevel` | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| `git branch --show-current` (checkout principal) | `main` |
| HEAD local | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` |
| relação com o remoto | `[behind 252]`, **ahead 0** (`rev-list --left-right --count origin/main...main` = `252  0`) |
| `git remote -v` | `origin https://github.com/Jonatasbottaro/marcasalao-marketing.git` (fetch+push) |
| `git fetch origin --prune` | executado, sem saída (nada novo, nenhuma referência podada) |
| `git status --short` | **8 linhas**: ` M tools/render_local.py` + 7 não rastreados (`.qoder/`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, 4 arquivos em `04-legendas/`, `skills-lock.json`) |
| `git worktree list` | **30 worktrees** (1 principal + 29 sob `.workspace/worktrees/`) |
| branch da automação | `feat/r42-presets-comerciais` @ `1b2cdbe` == `origin/feat/r42-presets-comerciais` |
| commits não publicados da branch | **0** — a ponta está em dia com o remoto |
| commits da branch fora da `main` | **50** (`git log origin/main..branch`) |
| PR aberta para a branch | **nenhuma** (medição REST: os 30 PRs mais recentes não têm head nessa branch; busca `is:pr r42-presets-comerciais` → `total_count: 0`) |
| worktree `.workspace/worktrees/r42` | HEAD `1b2cdbe`, `git status --porcelain` **vazio** |

Nada foi alterado: sem `reset`, `clean`, `rebase`, `checkout` destrutivo, remoção de worktree, commit, push ou
merge. As 8 alterações do checkout principal (inclusive `tools/render_local.py`, que outros agentes tocam)
permanecem intactas, como decidido pelo titular.

Composição dos 50 commits por escopo (medida): **27 `presets` + 7 `r42` + 3 `queue` = 37 da missão R4.2**, mais
**7 `r4` + 6 `r41` = 13** das missões anteriores que compartilham a mesma branch. Diff total: **159 arquivos,
+25.016/−20**. Por área: `platform/` 30 arquivos (+9.217/−3) · `tools/` 15 (+4.947/−16) · `docs/` 17 (+5.326) ·
`presets/ tenants/ renderers/ 02-reels-shorts/ 04-legendas/` 96 (+5.510/−1).

## 2. Evidência externa de CI na branch (independente dos logs)

`GET /repos/…/actions/runs?branch=feat/r42-presets-comerciais` → **32 runs, todos `success`, todos `push`**:

| workflow | runs | shas cobertos (últimos) |
|---|---|---|
| Validar render local de prova (`local-render-validation.yml`) | **24** | até a ponta `1b2cdbe` (ubuntu + windows, jobs "render real") |
| Validar contratos da platform (`platform-validation.yml`) | **6** | `e7c2fe5 192398e 3533f6a e81e658 17e04f9 882eb0d` |
| Validar interface Astryx do Video Studio (`studio-frontend-ci.yml`) | **2** | `364f499`, `dbd3fc5` |

Correção de uma crença que vinha circulando nos logs: o gate da `platform` **dispara em push** (o filtro
`paths: platform/**` é atendido). A razão de não haver run de platform no sha `451c829` é que o GitHub avalia o
filtro sobre o **intervalo enviado** e cria o run no sha da ponta do push — não é ausência de gate. Isso importa
para a QODER-02: os gates existem e estão verdes, mas **cobrem um subconjunto** (ver §4).

## 3. Linha do tempo real das fases (do ledger, não dos relatos)

`plan e059b26c…`, 25 itens `R4.2 —`. Cada fase foi executada **inline** por uma sessão diferente, uma por tick:

| item | fase | sessão | início Z | fim Z | dur | report |
|---|---|---|---|---|---|---|
| T-041 | A preflight e isolamento | `dbb94887` | 17:11:13 | 17:14:41 | 208 s | 3.404 ch |
| T-042 | B contexto técnico | `dbb94887` | 17:31:22 | 17:41:37 | 615 s | 4.437 |
| T-043 | C auditoria da arquitetura | `9c90e831` | 18:12:08 | 18:20:16 | 488 s | 2.200 |
| T-044 | D inventário de skills | `4aa6d18b` | 19:11:34 | 19:20:46 | 552 s | 2.635 |
| T-045 | E desenho de arquitetura | `d98e1571` | 20:11:39 | 20:19:45 | 486 s | 3.286 |
| T-046 | F contrato e schema | `d992eb3f` | 21:11:12 | 22:15:14 | 3.842 s | 3.665 |
| T-047 | G primeiro preset | `f759bef8` | 22:18:13 | 23:06:00 | 2.867 s | 2.580 |
| T-048 | H parametrização segura | `6094e1f5` | 23:14:32 | 23:56:39 | 2.526 s | 1.039 |
| T-049 | I hashes/allowlist/integridade | `6e11acd0` | 00:11:45 | 00:58:09 | 2.784 s | 5.054 |
| T-050 | J catálogo de presets | `d9ace776` | 01:11:28 | 01:44:49 | 2.001 s | 2.579 |
| T-051 | K integração Video Studio | `62c943b3` | 02:11:04 | 03:08:31 | 3.447 s | 8.418 |
| T-052 | L persistência e reabertura | `9b475a48` | 03:11:47 | 04:25:10 | 4.402 s | 3.837 |
| T-053 | M consistência fila/export | `48da05c2` | 04:29:29 | 05:32:45 | 3.795 s | 4.477 |
| **T-054** | **N homologação da reutilização** | `62da5fb5` | **05:36:15** | — | — | **vazio** |
| T-063 | N.1–N.3 duas instâncias | `62da5fb5` | 05:41:34 | 06:13:33 | 1.919 s | 3.639 |
| T-055…T-062 | O…V | — | — | — | — | pendentes |
| T-064 / T-065 | N.4 navegador / N.5 negativos | — | — | — | — | pendentes |

Soma do trabalho executado: **14 itens fechados entre 06/12 17:11Z e 07/12 06:13Z** (~13 h de relógio, 12 sessões
distintas). Depois de 06:13:33Z, **zero eventos duráveis** (ver relatório 03).

## 4. Classificação por atividade (escala do §7 da missão)

| # | categoria | itens |
|---|---|---|
| 1 | Implementada e validada (artefato versionado + teste + gate externo) | A, B, C, D, E, F, G, H |
| 2 | Implementada parcialmente | K (ressalvas A–D), I (defeito A-04 aberto) |
| 3 | Implementada sem validação suficiente (sem gate automático) | J, L, M, N.1–N.3 |
| 4 | Apenas planejada | N.4 (T-064), N.5 (T-065), O, P, Q, R, S, T, U, V |
| 5 | Bloqueada | **T-054** (pai `running` sem sessão ativa) |
| 6 | Não comprovada | "Fase O criada como T-066/T-067 às 06:29Z" (narrada, ausente do ledger, da branch e dos logs) |
| 7 | Obsoleta/substituída | prompt do job `5d018f81…` no que trata de trava/propriedade; `planSessionId 3bcd1d6a…` |

### Base material por faixa

**1 — A..H.** Docs versionadas confirmadas por mim em `docs/planejamento/`: `R42-CONTEXTO-TECNICO.md`,
`R42-AUDITORIA-ARQUITETURA.md`, `R42-SKILLS-E-USO.md`, `R42-ARQUITETURA-PRESETS.md`, `R42-CONTRATO-PRESET.md`,
`R42-FASE-G.md`, `R42-FASE-H.md`. Código da H confirmado: `platform/src/preset-variables.ts` (177 linhas). O
primeiro preset existe como arquivo versionado: `presets/pc-saas-product-showcase/1.0.0.json` (commit
`a29bbf4`), com `platform/examples/presets/pc-saas-product-showcase.c001.instance.json`. Gate da F na platform
verde (`e7c2fe5` tem run de "Validar contratos da platform" success).

**2 — I e K.** I: `platform/src/preset-media-verify.ts` (302) + `preset-integrity.test.ts` (879) + allowlist com
**5 hashes sha256** em `tenants/marca-salao/guardrails.json` (2.197 bytes) — mas o passe de correções `882eb0d`
restringiu a autoridade da allowlist a `contentSha256` e **registrou o defeito A-04**: JPEG nomeado `.png` passa
hoje (localizado em `platform/src/preset-media-verify.ts`, aberto como carga do item T-065). Classifico I como
parcial por isso, não por falta de teste. K: `tools/studio_presets.py` (1.381 linhas) + `tools/video_studio.py`
(+41) + `tools/studio_queue.py` (+167) + `05b5b28` (provas HTTP/UI) — a revisão independente da própria série
declarou "GO com ressalvas A–D" e o **item 0 do plano não foi eliminado** (módulo sem primitiva de hash própria;
`native_project_inventory` e `studio_queue.py` seguem conectados). Não re-abri esse código linha a linha:
mantive a ressalva como registrada, e por isso K não sobe para 1.

**3 — J, L, M, N.1–N.3.** Toda a prova dessas fases mora em **scripts de prova manuais**, e conferi que nenhum
deles está em workflow:

| script | linhas | `def_test_` | citado em `.github/workflows/` |
|---|---|---|---|
| `tools/ci_studio_presets_proof.py` | 408 | 0 | **0 referências** |
| `tools/ci_studio_preset_reopen_proof.py` | 308 | 0 | **0** |
| `tools/ci_studio_preset_reopen_ui_proof.py` | 353 | 0 | **0** |
| `tools/ci_studio_preset_reuse_proof.py` | 570 | 0 | **0** |

Os testes unitários novos **estão** no gate local: `tools/run_tests.py` lista
`test_studio_engine_consistency` (linha 88) e `test_studio_preset_identity` (linha 90) — medido por mim.
Escala real: `test_studio_engine_consistency.py` = 367 linhas / **10** `def test_`;
`test_studio_preset_identity.py` = 177 linhas / **15** `def test_`. Na `platform/`, 14 arquivos de teste somando
≈4.3k linhas (contratos do schema 580, catálogo 607, integridade 879, validação 502, CLI 300/275, composição
264, mídia 288, variáveis 254).

Corroboração de que os módulos foram **executados** localmente (sem eu re-executar nada): `__pycache__` da
worktree com mtime anterior ao commit correspondente —
`test_studio_preset_identity.cpython-315.pyc` 00:39:53 local (03:39Z) < commit `04cd3ed` 01:17:59 local;
`test_studio_engine_consistency...pyc` 02:22:19 < `d9f2cf3` 02:29:53;
`ci_studio_preset_reuse_proof...pyc` 03:11:37 < `999a594` 03:12:18. Leitura honesta do sinal: pyc prova
**import**, não prova que a suíte inteira terminou verde, e ausência de pyc (caso de
`ci_studio_preset_reopen_ui_proof`) **não** prova que não rodou. As contagens declaradas nos logs das fases
(ex.: `--fast` 555/0/0/3, plataforma 1138/1131/0/7) são **relato do run**, não medição minha — eu não reexecutei
suíte alguma neste turno, deliberadamente: a receita do gate de navegador exige `platform/dist`, venv e TEMP fora
da raiz, e os registros desta estação documentam janelas de background que derrubaram o servidor MCP.

**4 — N.4, N.5 e O..V.** Pendentes de verdade: nenhum tem `start` no ledger (`att=0`, sem eventos). N.4 exige
navegador com o Studio e janela de render; N.5 é onde o A-04 deve ser fechado; O (testes automatizados), P
(renderizações reais), Q (QA visual), R (experiência do operador), S (entregas físicas), T (documentação), U (PR
Draft) e V (parecer final) nunca começaram. **Nenhum render de campanha R4.2 foi produzido** — não existe MP4
desta missão, e é coerente: a fase que o pede (P) está pendente.

**6 — a "Fase O" das 06:29Z.** O tick de 10:10Z verificou os três registros e não achou nada: nenhum commit após
06:13:34Z na branch, worktree limpa, `T-066`/`T-067` ausentes do ledger. Eu reconfirmei o ledger desta estação às
15:44Z: 25 itens `R4.2 —`, sem T-066/T-067, 142 eventos terminando em `completed T-063 @ 06:13:33.074Z`.

**7 — o que morreu junto com a automação.** O protocolo de trava como o prompt do job o escreve (4 campos,
`sessionId` como identidade, `>` aceito, idade como prova de abandono) deve ser considerado obsoleto: o contrato
versionado já manda o contrário desde 06/12 17:28Z (`1634bd6`), e foi o prompt — não o contrato — que produziu o
regresso das 10:10Z e a posse órfã de 3 h 59 min das 11:11Z.

## 5. Correto — trabalho aproveitado que NÃO é da R4.2

Doze commits visíveis no diff (`7 r4 + 6 r41`, menos a sobreposição de `eb9c826`) pertencem às missões R4 e R4.1:
`02-reels-shorts/r4-agenda-por-profissional/pacote-avaliacao/` (15 arquivos), `editorial-v2`, as composições
`renderers/hyperframes/compositions/marca-salao/r41-candidato-c/` e a narrativa PT-BR em `04-legendas/`. Eles
moram na **mesma branch** da R4.2 e têm PRs próprias abertas (#58 Draft → main, #59 Draft → branch da #58).
Consequência prática para a QODER-02: **não se pode fechar a R4.2 abrindo PR da branch inteira** sem levar
junto o pacote R4/R4.1 que ainda espera aceite do titular. Isso é decisão de escopo do titular, não técnica.

## 6. Riscos e dívidas que a próxima automação herda (todos com fonte medida)

1. **A-04 aberto**: validação de mídia aceita JPEG com nome `.png` (`preset-media-verify.ts`) — carga de T-065.
2. **R-1 aberto**: variáveis de preset só nas sub-composições, registrado em `R42-FASE-J.md` §12.
3. **Provas fora do CI**: 4 scripts `ci_studio_*` (1.639 linhas somadas) sem nenhum reference em workflow — a
   reprodutibilidade dessas fases depende de memória de execução, não de gate.
4. **Contrato inacessível no `cwd` do job**: `docs/planejamento/R42-DRIVER.md` só existe na branch, não no
   checkout principal onde o job roda.
5. **Identidade obsoleta no prompt**: `planSessionId 3bcd1d6a…` devolve `forbidden`.
6. **Branch sem PR** com 37 commits de R4.2 + 13 de R4/R4.1 acumulados, e `main` local 252 atrás do remoto.
7. **Fila travada por desenho do plugin** (relatório 03), não por erro das fases.

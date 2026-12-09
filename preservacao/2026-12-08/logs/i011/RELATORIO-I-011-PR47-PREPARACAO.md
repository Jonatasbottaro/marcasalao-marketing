# RELATÓRIO I-011 — Validação pós-merge da PR #46 e preparação controlada da PR #47

- Operação: I-011 (IDE 1 — Engenharia, Arquitetura, Git, DevOps, CI/CD e QA)
- Modo: investigação, auditoria, validação, simulação e preparação de integração
- Execução: 03/12/2026, 10:27Z–10:41Z (UTC), estação `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
- Restrição absoluta respeitada: **nenhum merge executado, nenhum Draft retirado, nenhuma base remota alterada, nenhuma publicação, nenhuma funcionalidade nova.**
- Prompt master: `PROMPT-MASTER-I-011.txt` nesta pasta (cópia dentro de `<RAIZ>`; o original foi recebido em diretório de anexos do aplicativo, fora da raiz).

Convenção deste documento — cada afirmação está marcada como:
**[F]** fato verificado nesta operação · **[R]** resultado anterior reaproveitado (com origem) · **[N]** novo teste executado nesta operação · **[P]** pendência · **[Rec]** recomendação. Não há resultado presumido apresentado como fato.

---

## A. Estado Git

| Item | Valor | Marca |
| --- | --- | --- |
| Branch do checkout principal | `main` @ `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` | [F] |
| Posição vs remoto | `main...origin/main [behind 179]` — o checkout principal **não** contém os documentos de `ffb397add` | [F] |
| `origin/main` | `ffb397add251feca7b08769727aaa9851b11d4ce` | [F] |
| Entradas sujas no checkout principal | 10 (`M tools/render_local.py` + 9 não rastreados) | [F] |
| `tools/render_local.py` | modificado por **outra sessão** — não lido, não escrito, não revertido nesta operação | [F] |
| Não rastreados alheios à I-011 | `.qoder/skills/web-design-guidelines/*` (2), `02-reels-shorts/.../editorial-v2/*` (2), `04-legendas/ns001_roteiro_001_v2*_studio_bella.{srt,_narracao.txt}` (4), `skills-lock.json` | [F] |
| Worktrees registradas | 25 no preflight (10:27Z) → 26 após criar `i011-s47` | [F] |
| Operações Git pendentes | nenhuma (`MERGE_HEAD`/`REBASE_HEAD`/`CHERRY_PICK_HEAD`/`BISECT`/`REVERT` ausentes) | [F] |
| Reparse points (junctions/symlinks) nos 2 primeiros níveis das áreas inspecionadas | 0 | [F] |
| `git remote -v` | `origin` = `https://github.com/Jonatasbottaro/marcasalao-marketing` | [F] |
| Transporte Git autenticado | sim — `git ls-remote origin` respondeu a 10:37Z e 10:41Z | [F] |
| API REST do GitHub | **401 Bad credentials** a partir de ~10:39Z (token OAuth `gho_`, 40 chars, do `git credential fill`); funcionava às 10:27Z | [F] |
| Contorno usado | conector GitHub MCP (autenticação própria) para `pulls/47` e `pulls/47/reviews` | [F] |

Evidências: `i011-preflight.log`, `i011-I-status.txt`, `i011-I-areas.log`, `i011-I-processos2.log`, `i011-branches-lsremote.txt`.

Nenhum `reset`, `stash`, `clean`, `force-push`, rebase de ramo publicado ou limpeza indiscriminada foi executado.

---

## B. Estado da `main` pós-#46

- **[F]** `origin/main` = `ffb397add251feca7b08769727aaa9851b11d4ce`, inalterado desde o merge da #46 (03:19Z de hoje). `git fetch origin --prune` às 10:37Z não trouxe avanço.
- **[F]** Histórico íntegro: o merge tem exatamente dois pais — `823d75198e…` (merge da #48, I-005) e `fa015939d1…` (HEAD da #46) — e árvore `0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6`.
- **[F]** `823d75198` **é** ancestral de `origin/main`; `fa015939d` **é** ancestral de `origin/main`. A correção I-22 e a Trilha A estão ambas na `main`.
- **[F]** Diff `823d75198 → origin/main` = exatamente 6 arquivos, todos da Trilha A:
  `A docs/migracao-hyperframes/HF-006-RELATORIO-CONSOLIDACAO.md`, `M MATRIZ-DE-MIGRACAO.md`, `M tools/produce_video.py`, `M tools/render_hyperframes.py`, `M tools/tests/test_produce_video.py`, `M tools/tests/test_render_hyperframes.py`. Nenhum arquivo fora desse conjunto mudou — a integração não carregou conteúdo não autorizado.
- **[F]** Roteamento HyperFrames presente na `main`: `tools/produce_video.py:607` declara `--renderer` com `choices=('ffmpeg','hyperframes')`; `:618-625` delega a `render_hyperframes.main(mapped)`. `tools/render_hyperframes.py:42` define `ADAPTER_ID = 'hyperframes'` e `:352` grava `renderer: {adapter, version}` no manifesto.
- **[F]** Correção I-22 preservada: `tools/studio_queue.py:1512` `_reconcile_running_item` presente, e `tools/tests/test_studio_queue_finalization.py` existe na `main`.
- **[F]** CI pós-merge da `main`: **2/2 `completed`/`success`** (fechado às 04:18:42Z) — ubuntu render 51,5 min, windows render 60,4 min, run `47026583333`. [R: `i010-MAINCHECKS-closed.json`, I-010 §4]
- **[F]** Workflows disparados na `main` para `ffb397add`: `Validar render local de prova`. `Validar interface Astryx` não roda neste SHA por filtro de `paths:` — ausência esperada, não regressão.

### Veredito da Fase A

> **MAIN PÓS-#46: ESTÁVEL.**

Fundamento: merge com dois pais corretos, diff restrito aos 6 arquivos autorizados, roteamento e I-22 presentes, CI verde fechado por dois observadores independentes, testes aplicáveis verdes **[R]**: banda `--fast` no SHA exato `ffb397add` = **507 testes, 505 pass, 0 fail, 0 err, 2 skip, ok=true, 328,3 s** (`i010-fast.json`, I-010 §4). Render longo **não** foi reexecutado: já há evidência válida no mesmo código (par `render real` verde + banda da I-010), e o briefing pede para não repetir renders de longa duração com evidência válida.

Ressalva documental (**[P]**, não é defeito da #46): `docs/contexto/ESTADO-ATUAL.md`, `PROXIMOS-PASSOS.md` e `HANDOFF.md` não citam `#46` nem `HF-006` (contagens 0/0 em todos os três; últimos commits `07b9462` 02/12, `1457f7e` 02/12, `78f04ce` 01/12). O próprio `HF-006-HANDOFF.md:6-7` declara esses docs como diferidos por zona de conflito com #40/#41. Condizente com A-04/A-05 já registrados.

---

## C. Verificação do merge da #46

- **[F]** PR #46: `state=closed`, `merged=true`, head `fa015939d1…`, base `main`, `merge_commit_sha = ffb397add…`, atualizada em `2026-12-03T03:19:13Z` (`i011-pr-46.json`).
- **[F]** Método efetivamente usado: merge commit (dois pais, histórico da branch preservado). Sem squash, sem rebase.
- **[F]** `codex/hf006-trilha-a` **não foi excluída** — `git ls-remote` às 10:41Z mostra `refs/heads/codex/hf006-trilha-a = fa015939d1801b77bd0e1f08804ef79d08ef61a4`.
- **[R]** A operação de merge e sua validação estão em `RELATORIO-I-010-INTEGRACAO-46-2026-12-03.md` §4 e §10; a reconfirmação desta operação não encontrou deriva alguma.

---

## D. Estado atual da PR #47

Reconfirmado às 10:44Z via conector GitHub MCP (não por cache):

| Campo | Valor |
| --- | --- |
| estado | `open`, `draft: true`, `merged: false` **[F]** |
| base | `codex/hf006-trilha-a` @ `fa015939d1801b77bd0e1f08804ef79d08ef61a4` **[F]** |
| head | `68761d8b41784f0e4968ccb561c97d82f280cfc7` **[F]** |
| `mergeable_state` | `clean` **[F]** |
| commits / arquivos | 8 / 30 |
| `+additions` / `-deletions` | 1051 / 7 |
| reviews | **nenhuma** (`[]`) **[F]** |
| comentários de issue | 1 |
| `updated_at` | `2026-12-02T20:27:44Z` — sem deriva desde o snapshot das 10:27Z **[F]** |

- **[F]** O corpo da própria PR registra a referência do master: SHA-256 `ba79633b9f5dd558116d65e85c7da8140cb58b8706f5a14cebc6d28a7950dee6`, 1.982.232 B, packageId `execution-v1-942edda2…5ad9c`, e 10/10 check runs verdes nesta head. Coincide com a verificação independente da §G abaixo.
- **[P]** O endpoint `pulls/47/required_status_checks` devolve 404 (inexistente para PR), e a proteção da `main` não declara checks obrigatórios — ver §K. Não há gate de revisão ativo barrando a PR.

---

## E. Base e ancestralidade — a pergunta central

> **Podemos apontar a PR #47 diretamente para `main` sem reescrever sua branch e sem incluir alterações indevidas da #46 no diff?**

**[F] Sim.** Prova determinística:

```
merge-base(origin/main, H47)                 = fa015939d1801b77bd0e1f08804ef79d08ef61a4
merge-base(codex/hf006-trilha-a, H47)        = fa015939d1801b77bd0e1f08804ef79d08ef61a4
```

Os dois merge-bases são **o mesmo commit**, porque o HEAD da base antiga (`fa015939d`) virou ancestral da `main` com o merge da #46. Consequência: o diff 3-dot — que é o que o GitHub exibe — fica **matematicamente idêntico** após o re-target. Não há reescrita, não há rebase, não há squash.

| Comparação | Arquivos | Linhas | Interpretação |
| --- | --- | --- | --- |
| 3-dot `trilha-a...H47` (diff atual da PR) | 30 | +1051 / −7 | **[F]** conteúdo real da #47 |
| 3-dot `main...H47` (diff após re-target) | 30 | +1051 / −7 | **[F]** idêntico |
| 2-dot `main..H47` | 62 | +1217 / −2971 | **[F]** **enganoso**: mede dois ramos, não a mudança da PR |
| commits `fa015939d..H47` | 8 | `a058e76 acd6da1 bf8184e 6c31866 270f902 58b3baf b92c6e1 68761d8` | **[F]** nenhum é da #46 |

- **[F]** Interseção de arquivos entre #46 e #47: **somente** `docs/migracao-hyperframes/HF-006-RELATORIO-CONSOLIDACAO.md`. É aditivo na #47 (seções H–R sobre o relatório criado na #46); a #46 está integralmente na `main`, logo não há duplicação semântica a descartar.
- **[F]** API confirma no HEAD exato: `mergeable=true`, `mergeable_state=clean`, `rebaseable=true`, 8 commits, 30 arquivos, +1051/−7 — os mesmos números do diff local. O GitHub **já** contabiliza os commits da #46 como integrados (não aparecem na lista de commits da PR).
- **[F]** Condição necessária e verificada: `fa015939d` é ancestral de `origin/main`. Se a #46 não estivesse na `main`, o re-target teria alterado o merge-base e o diff.

### ⚠ Risco operacional P0 (antes de qualquer merge)

**[F]** A base da #47 ainda é `codex/hf006-trilha-a`, e esse ramo **continua vivo** em `fa015939d1…`. Um merge acionado nesse estado escreve o commit de merge **no ramo `codex/hf006-trilha-a`**, não na `main`. A Trilha B não chegaria à `main`, e o ramo avançaria para um commit que a `main` não contém.

> **[Rec] Re-target da #47 para `main` é pré-condição obrigatória do merge**, não um ajuste opcional. Executar via REST:
> `PATCH /repos/Jonatasbottaro/marcasalao-marketing/pulls/47 {"base":"main"}`.
> É metadado da PR: não toca HEAD, não toca ramos, não reescreve histórico. Esta operação **não** o executou, conforme §6 do briefing.

---

## F. Simulação de merge

### F.1 Método e isolamento

- **[F]** `git merge-tree --write-tree origin/main H47` → `rc=0`, sem conflitos, árvore `14991276df3de46b752b4581111aed78128c9003`. **Igual à árvore prevista pela I-009** (4ª confirmação independente do mesmo resultado).
- **[F]** Commit de merge materializado localmente com `git commit-tree` para permitir checkout e testes: **`7eb98aed07583a0addae4d342d7b1b5958076f63`**, pais `ffb397add` + `68761d8b4`. **Objeto pendente local — não publicado, nenhuma ref aponta para ele** (`i011-sim-commit.txt`).
- **[F]** Worktree de simulação: `.workspace/worktrees/i011-s47`, criada a partir de `origin/main` e depois checkout do commit simulado. Árvore no working tree = `14991276d…`, pais corretos, **0 entradas sujas, 0 arquivos ausentes vs índice**.

**Desvio de nome documentado [F]:** o nome sugerido pelo briefing, `i011-pr47-sim`, **não é viável nesta estação**: `git worktree add` falhou com `Filename too long` em `platform/examples/execution-packages/execution-multitrack-hub-…-beat-plan.execution-package.json` (170 chars) e o git desfez a worktree sozinha. Causa raiz: `core.longpaths` **não está configurado** nesta estação (só `core.symlinks=false`, `core.autocrlf=true`; git 2.52.0.windows.1). Medição com prefixo base de 75 caracteres:

| Nome | Caminho total | Resultado |
| --- | --- | --- |
| `i011-pr47-sim` | 260 | **estoura** MAX_PATH |
| `i010-main` | 256 | OK |
| `i011-s47` | 255 | **usado** |
| `s47` | 250 | OK |

Optou-se por nome curto em vez de alterar `core.longpaths` na `.git/config`, que é estado compartilhado entre estações e sessões e não foi autorizado. **[P]** Se a intenção for padronizar, isso é decisão do titular (afeta todas as worktrees da estação).

### F.2 Conteúdo da árvore combinada

- **[F]** Efeito do merge sobre a `main`: **30 arquivos, +1051/−7, zero deleções**. Nada fora de `docs/`, `renderers/`, `tools/`, `tenants/` e `.gitattributes`.
- **[F]** Arquivos novos presentes no working tree simulado: `renderers/hyperframes/compositions/marca-salao/ns001-hf-v1/index.html` (3.219 B), `…/vendor/gsap.min.js` (72.935 B), `docs/migracao-hyperframes/HF-006-HANDOFF.md` (4.765 B), `tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json` (2.977 B).
- **[F]** Contratos e correções pré-existentes permanecem: a árvore simulada contém `tools/studio_queue.py` com a correção I-22 (herdada da `main`) e os 6 arquivos da Trilha A.
- **[F]** Nenhum arquivo de outra sessão ou de produção da IDE 2 foi tocado: o escopo do diff não inclui `02-reels-shorts/`, `04-legendas/`, `marcas/` nem `platform/src`.

### F.3 Testes na árvore simulada (**[N]** novos)

| Execução | Resultado |
| --- | --- |
| `python tools/run_tests.py --fast --json` @ `7eb98aed0` (`REQUIRE_RENDER=1`, Python 3.15.2, Node/FFmpeg 9.1 portável) | **rc=0, ok=true — 507 testes, 505 pass, 0 fail, 0 erros, 2 skip, 333,6 s, 32 módulos** |
| `node --test renderers/hyperframes/tests/security.test.mjs` @ `7eb98aed0` | **18/18 pass, 0 fail, 0 skip, 338 ms** |

Baseline para comparação — a mesma banda `--fast` no SHA da `main` `ffb397add` (I-010): **507 / 505 / 0 / 0 / 2**, 328,3 s, mesmos 32 módulos. **[F]** Paridade total (total, failed, errors, skipped, expectedFailures, unexpectedSuccesses, returncode, lista de módulos) → **a #47 não introduz regressão na banda de contratos**. Os 2 skips não são nomeados pelo runner (`OK (skipped=2)`); são os mesmos do baseline, logo nenhum skip novo.

Evidências: `i011-C-fast.json`, `i011-C-fast.err`, `i011-C-fast.log`, `i011-C-sim.log`, `i011-C-worktree.log`, `i011-D-security.log`.

**[F]** Ressalva de método: o `archivesGuard` do runner apontou para `<worktree>/.workspace/archives` com `filesBefore: 0`, `ok: true` — ou seja, a blindagem de masters foi **vácuo** nesta execução (já conhecido de I-006/I-010). Não há risco aqui porque a banda `--fast` não renderiza masters; a proteção real dos arquivos canônicos continua sendo a do checkout principal. Registrado, não silenciado.

**[F]** Banda `--render` (longa) **não** foi reexecutada na árvore simulada: os gates `render real` da própria #47 já estão verdes no HEAD exato (10/10, §H), e a `main` tem par verde em `ffb397add`. Repeti-la não acrescentaria evidência e o briefing desaconselha.

---

## G. Testes da composição nativa NS-001 HF v1

Os 10 checks pedidos, com a evidência de cada um:

| # | Check | Veredito | Evidência |
| --- | --- | --- | --- |
| 1 | Adaptador oficial em uso | **[F] SIM** | `tools/produce_video.py:618-625` delega a `render_hyperframes.main(mapped)`; docstring `hyperframes_argv`: "Mapeia as opções do CLI para a entrada oficial HyperFrames (sem duplicar o adaptador)" |
| 2 | Renderizador identificado corretamente | **[F] SIM** | `tools/render_hyperframes.py:42` `ADAPTER_ID = 'hyperframes'`; `:292-294` e `:352` gravam `renderer.adapter`/`renderer.version` no manifesto; `renderers/hyperframes/adapter/hf_adapter.mjs:393,465,534` `adapter: 'hyperframes'` |
| 3 | Não existe fallback silencioso | **[F] SIM** | `tools/produce_video.py:564-571`: `--motion-plan` e `--preset` levantam `InputFileError` com mensagem explícita ("use `--renderer ffmpeg`") em vez de cair em FFmpeg |
| 4 | Projeto permitido pela allowlist | **[F] SIM** | hash recomputado **nesta árvore** bate com o pin: `hashNativeProject('…/ns001-hf-v1').sha256 = 05f2d153a862a6a38c4ff425997b8d9d554c2df481e6bd4e332a3dea813f25e1`, `fileCount=21`; presente em `tenants/marca-salao/guardrails.json → hyperframes.nativeProjectSha256Allowlist` |
| 5 | Vendor mantém bytes canônicos | **[F] SIM** | `.gitattributes:42` `renderers/hyperframes/compositions/marca-salao/ns001-hf-v1/vendor/*.js -text`; teste `HF-006 G7: vendor JS do NS-001 tem bytes canônicos no Git` **pass**; `ACH-01` (hash estável LF↔CRLF) **pass** |
| 6 | Testes G7 passam | **[F] SIM** | os 3 testes G7 verdes na árvore simulada (pin na allowlist; alteração não revisada sai da allowlist; bytes canônicos) — 18/18 no arquivo |
| 7 | Assets locais e autorizados | **[F] SIM** | `grep` por `https?://` em `index.html` + 4 sub-composições: **0 ocorrências**; em `*.json`/`provenance.json`: **0**; referências a `vendor/…` locais: 3; 21 arquivos versionados (4 HTML + 5 sidecars `.motion.json` + 5 PNG + `provenance.json` + `narration-pt-br.txt` + 4 vendor/licença) |
| 8 | Composição possui evidência | **[F] SIM** | `assets/provenance.json` `schemaVersion 1`, `campaignId ns-001-p001-marca-salao-v291`, `migration HF-006 Trilha B`, `tool ffmpeg 9.1-essentials_build portátil da estação`, `method` documentando crop+scale+lanczos+setsar com a mesma semântica de `tools/editorial_compose.py`, e `sources[]` com SHA-256 e dimensões por fonte |
| 9 | Master não contém áudio | **[F] SIM — verificado por byte, sem render novo** | ver abaixo |
| 10 | Guardrails permanecem íntegros | **[F] SIM** | allowlist só aditiva (3 hashes, nenhum removido), `nativeProjectScope = internal-draft`, `audioPolicy.allowAudioTrack = false`; `test_tenant_contracts` verde na banda `--fast` |

### G.1 VIDEO CLEAN na fonte

Contagens explícitas na árvore simulada (0 = limpo): `<audio` **0**, `<video` **0**, `.srt` **0**, `requireSrt` **0**, URLs remotas em HTML **0**, URLs remotas em JSON **0**. O `video-request` (`tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json`) tem chaves `id, locale, media, profiles, project, scenes, schemaVersion, title` — a escolha de motor é do CLI, não embutida no pedido.

### G.2 Hash de referência do master — confirmado nesta estação

O briefing dá `ba79633b9f5dd558116d65e85c7da8140cb58b8706f5a14cebc6d28a7950dee6` como referência histórica e autoriza não re-renderizar se a evidência existente bastar. **[F]** Ela foi **verificada por hash em dois arquivos locais independentes**, sem gerar render novo:

| Arquivo | SHA-256 (16 primeiros) | Bytes | Streams | Vídeo | Áudio |
| --- | --- | --- | --- | --- | --- |
| `.workspace/tmp/hf007/gallery/v1.mp4` | `ba79633b9f5dd558` | 1.982.232 | 1 | h264 1080×1920 660 quadros | **0** |
| `.workspace/logs/i004/e2e/golden-hf.mp4` | `ba79633b9f5dd558` | 1.982.232 | 1 | h264 1080×1920 660 quadros | **0** |
| `.workspace/tmp/hf007/gallery/v11.mp4` (HF v1.1, #49) | `74176ab1e700e511` | 959.411 | 1 | h264 1080×1920 660 quadros | **0** |

**[F]** Os dois primeiros são **byte-idênticos ao master de referência** e ao tamanho declarado no corpo da PR #47. Um deles (`golden-hf.mp4`) veio da suíte E2E da I-004 e o outro da produção HF-007 — isto é, reproduções independentes, em sessões diferentes, produziram o mesmo MP4. Isso é determinismo comprovado por evidência, não por alegação. **[F]** **Nenhum render novo foi executado nesta operação**, portanto nenhum hash novo a registrar.

**[P]** Limitação honesta: a pasta que o `HF-006-HANDOFF.md:41-47` cita como evidência da rodada HF-006 (`<RAIZ>/.workspace/tmp/hf006/ns001-hf-v1/{entrega,entrega-b,qa-frames,qa-frames-v291}`) **não existe nesta estação** — só sobrou `.workspace/tmp/hf006/npm-cache`. A verificação acima usa evidência equivalente de outras rodadas. Como `.workspace/` não sincroniza, essa pasta pode existir apenas na estação onde a HF-006 rodou.

---

## H. CI Windows/Linux da PR #47

Consulta no HEAD **exato** `68761d8b41784f0e4968ccb561c97d82f280cfc7` (não em SHA antigo), às 10:30Z (`i011-47-checkruns.json`, `i011-47-checksuites.json`, `i011-47-runs.json`):

- **[F]** **10 check-runs: 10/10 `completed` + `success`.** Zero `failure`, zero `in_progress`, zero `queued`, zero `skipped`.
- **[F]** Desdobramento em 3 níveis, porque contagem de check-run **não** é contagem de gate:
  - **workflows**: 5 execuções — `render local` (pull_request), `motor HF` (pull_request), `render local` (push), e 2 re-disparos por `workflow_dispatch` (`hyperframes-validation.yml`, `local-render-validation.yml`);
  - **jobs/check-runs**: os 10 acima — a duplicação de `render real` vem de push + pull_request + dispatch, não de gates adicionais;
  - **gates semânticos distintos**: ubuntu·HyperFrames, windows·HyperFrames, ubuntu·render real, windows·render real.
- **[F]** Coerência com a I-009 (que registrara 10/10 no mesmo head): **[R]** confirmado, sem deriva.
- **[F]** Nada neste HEAD mudou desde 20:27Z de 02/12; os checks verdes são do HEAD atual, não de um predecessor.

**[P]** A proteção da `main` não exige esses checks como obrigatórios (§K), então "verde" aqui é evidência de qualidade, não portão de bloqueio.

---

## I. Segurança e allowlist

- **[F]** Allowlist no HEAD da #47 tem **3** hashes e nenhum anterior foi perdido:
  `cc36aeab…8fc9c3`, `cd733af0…650888`, `05f2d153…f25e1` (este último adicionado pela Trilha B). Extensão estritamente aditiva; `reel-v4` e vendor compartilhado intocados.
- **[F]** Bloqueios do adaptador presentes e testados: `NATIVE_PROJECT_HASH_NOT_ALLOWED` (`renderers/hyperframes/adapter/hf_adapter.mjs:362`), re-hash pós-render com `NATIVE_PROJECT_MUTATED` (`native-project.mjs:313` compara com o snapshot congelado), `tenant.mjs:152` lê a allowlist do tenant.
- **[F]** Superfície de rede: testes RIP-01/RIP-03 verdes — protocol remoto desconhecido reprovado, `data:` de conteúdo ativo recusado, `blob:` recusado em script/import, `file://` externo recusado, traversal/link externo bloqueado, mídia interna legitimamente copiada e deduplicada.
- **[F]** Multi-tenant: `test_tenant_contracts` 10/10 dentro da banda `--fast`; escopo declarado `internal-draft`, que **não** substitui aprovação humana.
- **[F]** Publicação: nenhuma ação de publish/agendou; `autoPublish` não foi tocado; nenhuma campanha criada.

---

## J. Impacto na PR #49

A #49 (`codex/ns001-hf-v11-visual-refinement` → base `codex/hf006-hyperframes-production-consolidation`) foi reauditada às 10:37Z:

- **[F]** Ancestralidade intacta: `merge-base(H47, H49) = 68761d8b41…` = exatamente o HEAD da #47; `H47 é ancestral de H49` = **SIM**; `fa015939d` (#46) também é ancestral de H49 → **SIM**.
- **[F]** HEAD da #49 = `fc98bb8fe8c2a508cc18c607b4bd101250936171`; 12 commits próprios além da #47 (`942251c … fc98bb8`), todos de HF v1.1.
- **[F]** Composições presentes e coerentes no HEAD da #49: `ns001-hf-v1` com **21** arquivos (a v1 não foi destruída) e `ns001-hf-v11` com **22** arquivos.
- **[F]** Allowlist da #49: **4** hashes, puramente aditiva — o diff em `guardrails.json` é `2 insertions, 1 deletion`, onde a "deleção" é só a vírgula do hash anterior. Nenhum dos 3 hashes da #47 foi perdido; o novo é `58e3930171ed67c1565552fa29352fc61ccfe65ab816754f216e7015ae57afd7`.
- **[F]** Checks da #49: **[R]** 6/6 `success` às 03:26:37Z (fechamento da I-010 §6). Não foram reconsultados aqui porque a API REST caiu (401) e o head não mudou desde então.
- **[F]** Anomalia de metadado, sem conteúdo: `updated_at` da #49 moveu para `2026-12-03T10:27:25Z` **sem** evento de timeline posterior a 00:08:15Z e **sem** commit novo (`i011-timeline49.json`, `i011-pr49-recheck.json`). Último commit `fc98bb8fe8` datado de 02/12 23:08−03:00. Classificação: **movimentação de metadado, não alteração da composição**. Nenhuma ação foi tomada sobre isso — a IDE 2 não é perturbada.

### J.1 Pergunta obrigatória — procedimento seguro para a #49 depois de integrar a #47

> **Depois da integração da #47, qual é o procedimento mais seguro para preparar a #49 sem reescrever sua branch?**

**Procedimento recomendado (apresentado, NÃO executado):**

1. **Não re-targetar a #49 agora.** Hoje, `merge-base(origin/main, H49) = fa015939d`, não o HEAD da #47; re-mapear a base antes do merge da #47 faria o diff da #49 inchar para **55 arquivos / +2386 / −7**, absorvendo a Trilha B como se fosse mudança nova. Verificado: os conjuntos de arquivos dos dois cenários **divergem** hoje.
2. **Esperar o merge da #47 na `main`** e obter o novo SHA `M47`.
3. **Então re-mapear a base da #49 para `main`** (`PATCH /pulls/49 {"base":"main"}`). Prova de que isso é seguro, feita **nesta operação** usando a árvore simulada `7eb98aed0` como "main futuro":
   ```
   merge-base(7eb98aed0, H49) = 68761d8b41…  (= HEAD atual da #47)
   ```
   ou seja, o merge-base da #49 **não muda**; o diff fica `28 arquivos / +1336 / −1` — **idêntico** ao diff atual `H47...H49`, com conjuntos de arquivos iguais (verificado por `diff` das listas).
4. **Não rebasear, não squashar, não reescrever** o ramo da #49. A branch continua sendo a base viva da #49 até o re-target.
5. **Não excluir `codex/hf006-hyperframes-production-consolidation`** enquanto a #49 existir — a #49 tem a #47 como ancestral e perderia a base.
6. Depois do re-target, **reexecutar os checks da #49 no HEAD `fc98bb8fe8`** e tratá-los por gate distinto, não por contagem (a lição de I-008 §4).

---

## K. Governança

Duas autorizações **distintas** são necessárias, e a auditoria não confere nenhuma delas:

- **A.** Retirar o Draft da #47.
- **B.** Executar o merge.

Regras reais medidas, não presumidas:

- **[F] / [R 03:19Z hoje]** Proteção da `main` (`i010-hw-protection.json`): objeto existe, mas `required_status_checks = null`, `required_pull_request_reviews = null`, `restrictions = null`, `enforce_admins.enabled = true`. `rulesets = []`.
- **[F] / [R]** Consequência empírica: `pulls/46/reviews = []` e ainda assim a #46 mesclou às 03:19Z; o mesmo vale para #38/#40/#48. **Não há gate de revisão nem gate de check obrigatório ativo** — nada tecnicamente impede o merge; o que o impede é a ausência de autorização do titular.
- **[F]** #47 tem `reviews = []` agora (reconfirmado via MCP) e 1 comentário de issue.
- **[F]** Nenhum teste verde desta operação foi usado para contornar governança: os 10/10 de CI, os 18/18 de segurança e os 507 da banda `--fast` são **evidência de qualidade**, não autorização.
- **[Rec] Estratégia de integração** (a mesma aprovada e aplicada na #46): merge commit, `merge_method: "merge"`, pin explícito do SHA, sem squash, sem rebase, **sem excluir a branch** (a #49 depende dela), validação pós-merge com registro do novo SHA da `main`.

---

## L. Procedimento de integração (executar somente após autorização)

Pré-condições duras, na ordem:

1. **[Rec]** Re-confirmar `origin/main == ffb397add…` e `head da #47 == 68761d8b41…`. Se qualquer um mudou, re-rodar as Fases B/C/E antes de prosseguir.
2. **[Rec]** **Re-target da #47 para `main`** (autorização específica; é a correção do risco P0 da §E). Conferir depois que o GitHub ainda reporta 30 arquivos / +1051 / −7 / 8 commits.
3. **[Rec]** Autorização A: `markPullRequestReadyForReview` via GraphQL. **Não usar** `PATCH {"draft": false}` — é no-op comprovado na I-010 (`i010-draft-off.json`).
4. **[Rec]** Autorização B: `PUT /repos/…/pulls/47/merge` com `{"sha":"68761d8b41784f0e4968ccb561c97d82f280cfc7","merge_method":"merge"}`. O `sha` faz o merge falhar se o HEAD tiver derivado.
5. **[Rec]** Não deletar `codex/hf006-hyperframes-production-consolidation` nem `codex/hf006-trilha-a`.
6. **[Rec]** Depois: executar o checklist da §M e só então preparar a #49 conforme §J.1.

---

## M. Plano pós-merge (checklist dos 12 itens, não executado)

1. Confirmar o merge commit e seus dois pais (`M47` = `ffb397add` + `68761d8b4`).
2. Consultar o novo SHA da `main` via `git ls-remote origin refs/heads/main`.
3. Validar os workflows pós-merge (`render local` em push dispara; conferir `hyperframes-validation` por dispatch, pois ele não roda em push na `main` por desenho do `on:`).
4. Executar testes críticos na nova `main`: banda `--fast` (baseline esperado: 507/505/0/0/2).
5. Confirmar a composição `ns001-hf-v1` no repositório principal: 21 arquivos, hash `05f2d153…` recomputado igual.
6. Verificar guardrails: `nativeProjectScope=internal-draft`, `audioPolicy.allowAudioTrack=false`.
7. Verificar allowlist: 3 hashes presentes, nenhum anterior perdido.
8. Verificar segurança: `node --test security.test.mjs` → 18/18.
9. Confirmar integridade de `renderer.adapter` = `hyperframes` com `version` preenchida no manifesto.
10. Confirmar VIDEO CLEAN: 0 `<audio>`, 0 SRT queimado, `ffprobe` com 0 faixas de áudio no master de referência.
11. Reavaliar a PR #49 (ancestralidade, checks, diff) e aplicar §J.1.
12. Preparar a próxima autorização (que só pode ser B da #49, após A).

---

## N. Riscos e bloqueios

| # | Item | Tipo | Estado |
| --- | --- | --- | --- |
| 1 | **Merge sem re-target escreve no ramo `codex/hf006-trilha-a`, não na `main`** | Operacional P0 | **[F]** condição real hoje; corrigível pelo passo 2 da §L |
| 2 | NS-001 HF v1 é `internal-draft`: aprovação visual humana e comercial pendentes | Decisão do titular | **[P]** 5 decisões em `HF-006-HANDOFF.md:69-74`; gate verde **não** aprova conteúdo |
| 3 | Docs de contexto (`ESTADO-ATUAL`, `PROXIMOS-PASSOS`) sem #46/HF-006 | Documental | **[P]** herdado e autodeclarado na HF-006; zona de conflito com #40/#41 |
| 4 | API REST 401 desde ~10:39Z (token OAuth `gho_` expirado; transporte git OK) | Estação | **[P]** contornado via MCP para os GETs necessários; revalidar governança quando o token voltar |
| 5 | Handoff da **HF-007 não existe** como documento em nenhum ref nem em `.workspace/logs/hf007` (só 45 logs brutos) | Lacuna | **[F]** verificado em 4 refs + filesystem; o briefing pede sua leitura — impossível, registrado como lacuna, não inventado |
| 6 | `core.longpaths` ausente → worktree com nome longo estoura MAX_PATH | Estação | **[F]** medido (260 vs 255); contorno por nome curto, sem alterar config compartilhada |
| 7 | Evidência `tmp/hf006/ns001-hf-v1/*` ausente nesta estação | Estação/`.workspace` não sincroniza | **[P]** substituída por evidência byte-idêntica de outras rodadas (§G.2) |
| 8 | `ArchivesGuard` vácuo em worktree (`filesBefore: 0`) | Método | **[F]** declarado; banda `--fast` não toca masters |
| 9 | Diff 2-dot (`main..H47`) aparenta −2971 linhas | Leitura enganosa | **[F]** neutralizado pela análise 3-dot e pela árvore do `merge-tree` |
| 10 | PR #41 (N-003) ainda com reconciliação documental pendente; PR #50 independente | Escopo | **[F]** não tocadas nesta operação, conforme §2 do briefing |
| 11 | 10 entradas sujas no checkout principal, incluindo `M tools/render_local.py` de outra sessão | Concorrência | **[F]** preservadas intocadas |

Nenhum bloqueio impede a preparação. O único item que **impede o merge de atingir a `main`** é o #1, e ele é resolvido por re-target autorizado.

---

## O. Handoff, classificação e autorização necessária

### Critério de encerramento

> ## **PR #47: GO COM RESSALVAS**

Pronta para autorização, condicionada a:

1. **(bloqueante técnico)** Re-target da #47 para `main` **antes** de qualquer merge, com reconfirmação de 30 arquivos/+1051/−7/8 commits após a mudança de base.
2. **(bloqueante de negócio)** Reconhecer que NS-001 HF v1 permanece `internal-draft`: integrar o código/peça não aprova a campanha visualmente nem comercialmente, e não autoriza publicação, agendamento ou render de qualidade final.
3. **(pós-merge, não impeditivo)** Atualizar os docs de contexto diferidos e revalidar a #49 pela sequência da §J.1.

Base do "GO": merge simulado limpo (árvore igual à prevista pela 4ª vez), zero deleções, escopo contido, banda `--fast` com paridade total ao baseline da `main` (505/507, 0 falhas), 18/18 nos testes de segurança do adaptador, 10/10 de CI no HEAD exato, allowlist aditiva sem perda, correção I-22 preservada, e a referência do master confirmada byte a byte em dois arquivos locais independentes sem re-renderizar.

### Autorização exata necessária (duas decisões, A e B separadas)

**Autorização A — preparar a PR:**
> "Autorizo re-mapear a base da PR #47 para `main` e retirar seu estado Draft, mantendo o HEAD em `68761d8b41784f0e4968ccb561c97d82f280cfc7`, sem rebase, sem squash e sem alterar arquivos da IDE 2."

**Autorização B — integrar:**
> "Autorizo integrar a PR #47 à `main` por merge commit, com pin do HEAD `68761d8b41784f0e4968ccb561c97d82f280cfc7`, exclusivamente `merge_method: merge`, preservando `codex/hf006-hyperframes-production-consolidation`, e validando a `main` após o merge. Não autorizo merges das PRs #41, #49 ou #50, nem publicar ou agendar campanhas."

Nada disso foi executado. Esta operação parou na preparação, conforme a restrição absoluta do briefing.

### Confinamento (AGENTS.md)

- `<RAIZ>` usada nesta máquina: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Diretórios auxiliares criados por esta operação, todos sob `<RAIZ>`: `.workspace/logs/i011/`, `.workspace/tmp/i011-tests/` (TMPDIR do runner), `.workspace/worktrees/i011-s47`.
- Arquivos **permanentes adicionados ao Git**: **nenhum**. A I-011 foi autorizada como auditoria/preparação; nenhum documento foi versionado nem enviado. **[P]** Se o titular quiser este relatório versionado, o destino canônico é `docs/auditorias/RELATORIO-I-011-PR47-PREPARACAO-2026-12-03.md`, em ramo e PR próprios — o mesmo padrão de I-006/PR #50.
- Arquivos mantidos **somente** em `.workspace/`: este relatório e todas as evidências `i011-*.json|log|txt`.
- Worktrees: **criada** `i011-s47`; **nenhuma removida** (a remoção só quando segura — ver item de limpeza pendente abaixo). As 25 worktrees pré-existentes, inclusive as da IDE 2 (`hf004`, `hf005`, `hf006`, `i009-tree`), foram preservadas.
- Worktree `i011-pr47-sim` **não existe**: a criação falhou (MAX_PATH) e o próprio git a desfez; `git worktree prune -n` ficou vazio, registro permaneceu consistente.
- Ferramentas portáteis usadas (já presentes, não baixadas): FFmpeg/FFprobe 9.1-essentials em `.workspace/tools/ffmpeg/`, Python 3.15.2 do sistema, Node v26.13.1, git 2.52.0.windows.1. `gh` portátil existe em `.workspace/tools/gh` mas está sem sessão (`auth status` = não logado) e **não** foi usado.
- Processos ao encerrar (10:41Z): `tail.exe` 0, `sleep.exe` 0, `chrome.exe` 0, `ffmpeg.exe` 0; `node.exe` 11 e `python.exe` 1, **nenhum** com linha de comando referenciando o projeto (são MCPs do harness: playwright, chrome-devtools, firebase-tools, runtimes Codex, `node_repl`). Nenhum processo de terceiros foi encerrado; nenhuma kill genérica por nome.
- Sockets LISTENING: 16, todos do sistema/harness; nenhum aberto por esta operação.
- Reparse points na worktree de simulação (níveis 1–2): 0. Nenhum `robocopy` foi usado em qualquer momento.
- Temporários removidos: nenhum ainda (decisão abaixo).
- `git status --short --branch` ao final: `## main...origin/main [behind 179]` com as mesmas 10 entradas de antes — **nenhuma modificação do checkout principal foi causada por esta operação**.

**[Rec] Limpeza pendente de decisão** (não executada por conservadorismo): a worktree `i011-s47` ocupa **102,58 MB em 3.106 arquivos**, medidos ao final. Desse total, a quase totalidade é conteúdo rastreado do próprio repositório clonado (`marcas/` 40,36 MB, `02-reels-shorts/` 19,95 MB, `.agents/` 19,43 MB, `tools/` 7,99 MB) — pegada normal de qualquer worktree desta `main`. O que esta operação **acrescentou** fora do índice é pequeno: `platform/dist/` 1,43 MB (272 arquivos, copiado de `i010-main`, gitignored) e `.workspace/` interno 0,77 MB (61 arquivos, TMPDIR do runner). `renderers/hyperframes/node_modules` **não** foi materializado aqui (ausente). Ela só é necessária se o titular quiser render de verificação na árvore combinada após o merge; caso contrário, remover com `git worktree remove "<RAIZ>/.workspace/worktrees/i011-s47" --force` e `git worktree prune` — **nunca** `rm -rf`, que deixaria registro órfão. O commit simulado `7eb98aed0` é objeto pendente local: `git worktree remove` + `git worktree prune` o descartam do registro, e `git gc` recolhe o objeto; ele nunca foi publicado e nenhuma ref aponta para ele. Os logs de evidência ficam em `.workspace/logs/i011/` independentemente disso.

> **Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.**
>
> Exceção declarada como bloqueio, não omitida: o **prompt master** chegou ao chat como anexo em `C:/Users/Usuario/.qoder/tmp/…/attachments/`, fora da raiz; a I-011 **não** trabalhou sobre esse caminho — foi criada uma cópia em `<RAIZ>/.workspace/logs/i011/PROMPT-MASTER-I-011.txt` e toda leitura/escrita ocorreu sob `<RAIZ>`. O arquivo de anexo original pertence ao aplicativo, não ao projeto, e não foi movido nem apagado por esta operação.

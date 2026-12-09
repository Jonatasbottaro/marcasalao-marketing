# I-011 · PR #49 — Etapa B: merge commit com pin do HEAD + banda crítica

**Operação:** I-011 / sub-operação **I-049B** · **estação:** Windows 11 (26200), Qoder Desktop
**Raiz (`<RAIZ>`):** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
**Autorização:** mensagem *"IDE 1 — Autorização da Etapa B da PR #49: executar o merge commit com pin
do HEAD `fc98bb8fe8c2a508cc18c607b4bd101250936171`, incluindo a banda crítica no commit de merge,
sem tocar nas PRs #41 e #50."* (2026-12-03)
**Condições aplicadas:** as 10 de §S.9 do relatório da Etapa A, que esta autorização referendou.
**Pré-requisito cumprido:** Etapa A (§S) — re-target para `main` + Ready for Review.

---

## T.0 Escopo e contagem de escritas

| Ação | Executada |
| --- | --- |
| Merge da PR #49 (`merge_method: merge`, pin do HEAD) | ✅ **1 escrita** |
| Banda crítica no commit de merge real | ✅ worktree isolada `i011-s47` |
| Merge de #41 / #50 | ❌ não executado, não autorizado |
| Rebase / squash / force-push / commit / push local | ❌ nenhum |
| Deploy, publicação ou agendamento de campanha | ❌ nenhum |
| Criação de HF v1.2 ou refinamento visual novo | ❌ nenhum |
| Ativação de required checks / alteração de proteção | ❌ nenhuma |
| Arquivos versionados modificados | ❌ zero |

**Total de chamadas de escrita em estado compartilhado: 1.**

---

## T.1 Preflight imediatamente antes da escrita (14:24:5xZ → 14:25:08Z)

```
git ls-remote origin
  68761d8b41784f0e4968ccb561c97d82f280cfc7  refs/heads/codex/hf006-hyperframes-production-consolidation
  fc98bb8fe8c2a508cc18c607b4bd101250936171  refs/heads/codex/ns001-hf-v11-visual-refinement
  40577294164ce15367227170c9726ab6902eea93  refs/heads/main
git merge-tree --write-tree origin/main fc98bb8fe   → 8086de8c9542b54ccdbe06f43a0654a72c3ba69c
```

| # | Asserção | Observado | Gate |
| --- | --- | --- | --- |
| 1 | #49 `state` | `open` | ✅ |
| 1 | #49 `draft` | **false** (Ready for Review, desde a Etapa A) | ✅ |
| 2 | `merged_at` | `null` (ainda não mesclada) | ✅ |
| 2 | base | `main @ 405772941` | ✅ |
| 3 | HEAD | `fc98bb8fe8c2a508cc18c607b4bd101250936171` — **igual ao pin, caractere a caractere** | ✅ |
| 4 | `mergeable` | `true` / `clean` | ✅ |
| 5 | check-runs no head | 6 `completed/success` + 1 `completed/skipped` (CodeRabbit) | ✅ |
| 6 | projeção de fusão | `8086de8c954…` — **idêntica** à prevista em §S.2/§S.5 | ✅ |
| 7 | `origin/main` | `4057729416…` = merge da #47, sem novidade desde a Etapa A | ✅ |
| 8 | #41 / #50 | heads `108a1146d` / `c8d56105f`, `updated_at` 02/12 18:26Z e 03/12 00:08Z | ✅ |

Nenhuma precondição divergiu → a escrita foi autorizada a prosseguir.

---

## T.2 A escrita

```
PUT /repos/Jonatasbottaro/marcasalao-marketing/pulls/49/merge
{ "sha": "fc98bb8fe8c2a508cc18c607b4bd101250936171", "merge_method": "merge" }
→ HTTP 200, eco local 14:25:08Z
  {"merged": true, "sha": "402670164d54a7fdf81e485aa26862ce9080d04f",
   "message": "Pull Request successfully merged"}
```

Como na #47, o campo `merge_method` veio **`null`** no eco da API — a forma do merge é provada
estruturalmente pelo número de pais do commit resultante (T.3), não pelo eco.

---

## T.3 Forma e conteúdo do commit resultante

`origin/main` (pós): **`402670164d54a7fdf81e485aa26862ce9080d04f`** · `git cat-file -t` = `commit`

| Campo | Valor |
| --- | --- |
| Pais | `40577294164ce15367227170c9726ab6902eea93` (main = merge da #47) + `fc98bb8fe8c2a508cc18c607b4bd101250936171` (head da #49) → **2 pais** |
| Forma | merge commit verdadeiro: **não** squash (que teria 1 pai), **não** rebase |
| Árvore | `8086de8c9542b54ccdbe06f43a0654a72c3ba69c` |
| Autor | `Jonatasbottaro <jonatas.bottaro@gmail.com>` |
| Committer | `GitHub <noreply@github.com>` |
| Subject | `Merge pull request #49 from Jonatasbottaro/codex/ns001-hf-v11-visual-refinement` |

### Convergência dupla da árvore

| Fonte da árvore | Valor |
| --- | --- |
| Simulação local `git merge-tree --write-tree origin/main fc98bb8fe` (Etapa A e preflight) | `8086de8c9542…` |
| Commit de merge real criado pelo GitHub (`402670164d54^{tree}`) | `8086de8c9542…` |

**Idênticas.** O que foi aprovado no parecer é exatamente o que entrou na `main`.

### Diff `main_antes → main_depois` = diff da PR

```
git diff --shortstat 405772941..402670164   → 28 files changed, 1336 insertions(+), 1 deletion(-)
diff (conjunto de arquivos da PR em §S.5)   → identico = SIM
```

Prova de que o merge não absorveu nada além da #49: a `main` ganhou **somente** os 28 arquivos do
escopo autorizado.

### Conteúdo verificado na nova `main`

| Item | Estado em `402670164` |
| --- | --- |
| `hyperframes.nativeProjectSha256Allowlist` | **4 hashes**: os 3 anteriores **na mesma ordem** + `58e3930171ed67c1565552fa29352fc61ccfe65ab816754f216e7015ae57afd7` |
| `hyperframes.nativeProjectScope` | `internal-draft` (inalterado) |
| `audioPolicy` | `allowAudioTrack=false`, `requireExternalNarration=true`, `requireSrt=false`, `ffmpegFlag="-an"` → **VIDEO CLEAN preservado** |
| `.gitattributes` | mantém `…/ns001-hf-v1/vendor/*.js -text` **e** ganhou `…/ns001-hf-v11/vendor/*.js -text` (ACH-01 mitigado nas duas composições) |
| `renderers/**/ns001-hf-v11/**` | 22 arquivos presentes |
| `renderers/**/ns001-hf-v1/**` | **intacta** (`git diff --quiet` entre as duas mains → vazio) |
| `tools/render_local.py`, `tools/produce_video.py` | **intactos** |

---

## T.4 Preservação de branches e das demais PRs

| Objeto | Antes | Depois |
| --- | --- | --- |
| `refs/heads/main` | `40577294164…` | **`402670164d5…`** (único que devia mudar) |
| `refs/heads/codex/ns001-hf-v11-visual-refinement` | `fc98bb8fe…` | `fc98bb8fe…` **preservada** |
| `refs/heads/codex/hf006-hyperframes-production-consolidation` | `68761d8b4…` | `68761d8b4…` **preservada** |
| PR #49 | `open`, draft false | **`closed`**, `merged_at 2026-12-03T14:25:07Z`, `merge_commit_sha 402670164d54` |
| PR #41 | `open`, Draft, head `108a1146d`, `updated 02/12 18:26:16Z` | **inalterada** |
| PR #50 | `open`, Draft, head `c8d56105f`, `updated 03/12 00:08:16Z` | **inalterada** |

`delete_branch_on_merge` do repositório é `false` (§S.6), e as duas pontas foram reconferidas por
`ls-remote` depois do merge — nenhuma branch foi apagada.

---

## T.5 Banda crítica no commit de merge real

Executada **no commit de merge real** (`402670164d54…`), na worktree limpa `.workspace/worktrees/i011-s47`,
com `git checkout --detach` confirmado no pin antes da primeira fase e 0 arquivos sujos. Roteiro:
`.workspace/logs/i011/i049B-validate.sh` → `.workspace/logs/i011/i049B-validate.out`. Ambiente:
`PATH` com o FFmpeg da estação e `PYTHONUTF8=1`; cada suíte com log próprio `i049B-<modulo>.log`.

| # | Suíte | Resultado | Duração |
| --- | --- | --- | --- |
| 1 | Segurança do adaptador HyperFrames + allowlist (G7) | `rc=0` — **18 testes, 18 pass, 0 fail** | 1 s |
| 2 | `tools/run_tests.py --fast --json` (32 módulos) | `rc=0` — **507 total, 505 ok, 0 fail, 0 err, 2 skip**, `archives_ok=True` | 344 s |
| 3a | `test_studio_queue_finalization` | `rc=0` — Ran 9, OK | 151 s |
| 3b | `test_queue_process_restart` | `rc=0` — Ran 3, OK | 58 s |
| 3c | `test_studio_queue` | `rc=0` — Ran 12, OK | 242 s |
| 4a | `test_produce_video` (contratos da #46) | `rc=0` — Ran 25, OK | 224 s |
| 4b | `test_render_local` (contratos da #46, render real) | `rc=0` — Ran 33, OK | 258 s |
| 5a | `test_video_studio` | `rc=0` — Ran 55, **OK (skipped=1)** | 375 s |
| 5b | `test_campaign_studio_e2e` | `rc=0` — Ran 2, OK | 52 s |
| 6a | `test_studio_media` (composição nativa HF v1.1) | `rc=0` — Ran 44, OK | 167 s |
| 6b | `test_studio_preflight` | `rc=0` — Ran 5, OK | 43 s |
| — | **Janela total da banda** | 14:26:21Z → **14:58:17Z** (31 min 56 s) | 1 765 s |

**Fechamento da banda: 713 verificações, 0 falhas, 0 erros, 3 skips.** Nenhuma das 6 fases retornou
`rc` diferente de zero.

| Bloco | Verificações | fal | err | skip |
| --- | --- | --- | --- | --- |
| [1] segurança + allowlist (G7) | 18 | 0 | 0 | 0 |
| [2] `--fast` | 507 | 0 | 0 | 2 |
| [3] trio I-22 | 24 | 0 | 0 | 0 |
| [4] contratos da #46 | 58 | 0 | 0 | 0 |
| [5] Video Studio + e2e | 57 | 0 | 0 | 1 |
| [6] mídia + preflight HF v1.1 | 49 | 0 | 0 | 0 |
| **total** | **713** | **0** | **0** | **3** |

**Paridade com a baseline da #47:** os blocos [1]–[5] reproduzem exatamente os números da validação
pós-merge da PR #47 — banda `--fast` 507/505/0/0/2, segurança 18/18 (inclusive o pino da allowlist G7),
trio I-22 9+3+12, par de contratos da #46 25+33, Video Studio 55 com 1 skip e e2e 2 OK. A soma desses
blocos é **664**, o total da banda da #47. Os 49 restantes são a fase [6], **nova nesta validação** e
ausente na #47, porque cobre exatamente a superfície que a PR #49 introduziu.

**Os 3 skips são binds de estação, não regressões:** 2 dentro da banda `--fast` e 1 em
`test_video_studio`, cuja causa está declarada no próprio teste
(`tools/tests/test_video_studio.py:250` — `skipTest("symlink indisponivel nesta estacao: …")`). Os
vetores de escape e de caminho absoluto continuam asseridos; o que a estação não consegue é materializar
symlink, não o comportamento do guard.

**Higiene ao término** (mesma linha do roteiro da #47, §T.5):

| Verificação | Resultado |
| --- | --- |
| `sujo_na_worktree` (`git status --porcelain`) | **0** |
| `python_vivos` | **0** |
| `ffmpeg_vivos` | **0** |
| `HEAD_final` | `402670164d54a7fdf81e485aa26862ce9080d04f` — a banda terminou onde começou |

Ou seja: a banda rodou inteira sobre o commit de merge, não deixou arquivo alterado na worktree, não
deixou processo órfão e não derivou de HEAD. **RS-1 da Etapa A está sanada.**

---

## T.6 CI pós-merge na nova `main`

Disparado automaticamente pelo push na `main` gerado pelo merge. Consulta em 14:42Z e 14:47Z
(polls registrados em `.workspace/logs/i011/i049B-ci-watch.log`):

| Item | Estado observado |
| --- | --- |
| Workflow run | `47126444191` — **Validar render local de prova** |
| Criação | `2026-12-03T14:25:11Z` (4 s após o merge) |
| `head_sha` | `402670164d54a7fdf81e485aa26862ce9080d04f` (o commit de merge, não o head da PR) |
| Check-runs na nova `main` | **2** — `windows-latest · render real` e `ubuntu-latest · render real` |
| Estado em 14:47Z | `status=in_progress`, `conclusion=None` (ambos) |

Nenhum outro workflow apareceu no commit de merge. Em especial **`Validar motor HyperFrames` não roda
em push** — isso é desenho do workflow (disparo manual/por arquivo), já documentado no fechamento da
#47, e não regressão introduzida pela #49.

O par `render real` levou ~60 min na validação da #47 (merge 11:44Z → concluído 12:46:22Z); a previsão
equivalente aqui era por volta das 15:25Z.

### Estado final do run `47126444191` (apurado pelo monitor `bd8yungp9`, 15:40:36Z)

| Job | `status` / `conclusion` | Início → fim | Duração |
| --- | --- | --- | --- |
| `ubuntu-latest · render real` | **`completed` / `success`** | 14:25:14Z → 15:16:30Z | **51,3 min** |
| `windows-latest · render real` | **`completed` / `success`** | 14:25:15Z → 15:40:32Z | **75,3 min** |

| Asserção | Observado |
| --- | --- |
| Check-runs no commit de merge | **2 / 2** `completed` + `success` — nenhum pendente, nenhum `skipped` |
| Fechamento do run | 15:40:32Z → **75 min 24 s** após o merge (14:25:08Z) |
| Workflow `Validar motor HyperFrames` | ausente — **desenho** (disparo manual/por arquivo), não regressão |
| Polls | 58 registros em `i049B-ci-watch.log`; `in_progress` até o poll 57 (15:39:36Z), `completed\|success` no 58 |
| Evidência | `i049B-run-final.json` (jobs com timestamps) e `i049B-checks-final.json` (check-runs) |

Nenhum estado intermediário foi tratado como sucesso: `in_progress`/`None` foi registrado como tal em
todos os polls 1–57, e a conclusão só foi escrita depois do `completed|success`. **O CI pós-merge da
nova `main` está verde**, e o par `render real` — o gate mais caro, que renderiza de verdade — passou
nas duas plataformas sobre o commit `402670164d54…`.

**Dado que atravessa esta operação:** o job Windows levou **75,3 min** na `main` atual, contra 58m18s
quando a PR #41 foi criada. Isso alimenta diretamente o risco P-1 do parecer da #41 (o teto de
`timeout-minutes: 90` que ela propõe), e é registrado lá.

---

## T.7 Parecer e handoff

### Conformidade com as 10 condições da §S.9

| # | Condição | Cumprimento |
| --- | --- | --- |
| 1 | Reconfirmar imediatamente antes | ✅ §T.1 — 8 asserções lidas entre 14:24:5xZ e 14:25:08Z, gate `ALLOW` |
| 2 | Pin do HEAD completo | ✅ `fc98bb8fe8c2a508cc18c607b4bd101250936171` enviado caractere a caractere e conferido no head real |
| 3 | Exclusivamente `merge_method: merge` | ✅ commit de **2 pais** (§T.3); nenhum squash/rebase; o eco `merge_method: null` da API não foi tomado como evidência |
| 4 | Respeitar exigências efetivas | ✅ proteção da `main` relida (`required_status_checks=null`, `rulesets=[]`); **nenhuma** ativação de required checks |
| 5 | Preservar as duas branches | ✅ `ls-remote` depois do merge: `codex/ns001-hf-v11-visual-refinement` em `fc98bb8fe` e `codex/hf006-hyperframes-production-consolidation` em `68761d8b4` |
| 6 | Não tocar #41/#50 nem arquivos de outra sessão | ✅ §T.4 — `updated_at` de ambas anterior ao merge; `M tools/render_local.py` e os não rastreados da estação preservados |
| 7 | Banda crítica no commit de merge real | ✅ executada em `i011-s47` posicionada no merge commit; **RS-1 sanada** (números em §T.5) |
| 8 | Workflows pós-merge, check pendente à parte | ✅ run `47126444191` acompanhado do disparo ao fecho: **2/2 jobs `completed`/`success`** (ubuntu 51,3 min, windows 75,3 min); `in_progress` registrado como **não** sucesso nos 57 polls anteriores (§T.6) |
| 9 | Interromper em divergência | ✅ nenhuma divergência; nenhuma interrupção foi necessária |
| 10 | Autorizações distintas não implícitas | ✅ nenhum merge de #41/#50, nenhum deploy, nenhuma publicação ou agendamento, nenhum HF v1.2, nenhuma ativação de required checks |

### Parecer

> ## **PR #49 INTEGRADA — Etapa B CONCLUÍDA**

A cadeia HyperFrames está fechada na `main`: **#46 → #47 → #49**, com `main =
402670164d54a7fdf81e485aa26862ce9080d04f`. A integração entregou exatamente o escopo aprovado —
28 arquivos, +1336/−1, árvore igual à projetada antes da escrita — sem tocar em nada além do que a
autorização cobria. Uma única chamada de escrita em estado compartilhado.

O que **está provado**: a forma do merge, o conteúdo da nova `main`, a preservação das branches e das
demais PRs, a banda crítica completa no commit de merge real — **713 verificações, 0 falhas, 0 erros,
3 skips de estação** (§T.5), com paridade exata dos 664 da baseline da #47 mais os 49 da fase nova de
mídia/preflight HF v1.1 — e o **CI pós-merge verde na nova `main`**: os 2 jobs `render real`
concluíram `success` (ubuntu 51,3 min, windows 75,3 min; §T.6).

O que **não** está provado pelos gates: NS-001 HF v1 continua `internal-draft`. Checks verdes
configurais não aprovam conteúdo criativo nem liberam publicação; a cena 3 segue adiada para uma
futura v1.2, que é autorização separada.

### Pendências e próximos passos

- **RS-1:** sanada nesta etapa.
- **Required checks:** a proposta dos 4 gates permanece inativa, como combinado. A `main` continua
  mesclável sem revisão humana; isso é risco de processo conhecido, não defeito desta integração.
- **PR #41:** segue Draft, `open`, head `108a1146d`, com `mergeable=false/dirty` pré-existente
  (diagnosticado em I-008 §3 / I-009). Parecer de prontidão próprio emitido nesta sessão, sem tocar
  na PR: `RELATORIO-PR41-PONTIDAO-2026-12-03.md` — **GO COM RESSALVAS**, árvore integrada em
  **725 verificações / 0 falhas / 0 erros / 3 skips**, `dirty` restrito a 4 índices documentais.
  Reconciliar a base é trabalho separado e não autorizado aqui.
- **PR #50:** segue Draft, `open`, head `c8d56105f` — o relatório de consolidação I-006 continua sem
  merge, conforme a decisão de mantê-lo documental.
- **Versionamento dos relatórios I-006/I-008/I-010/I-011:** ainda em `.workspace/logs/`, fora do Git.
  O destino canônico seria `docs/auditorias/`, mas nenhuma etapa autorizou commit — tarefa #26 segue
  aberta.
- **Limpeza:** as worktrees `i011-s47`, `i008-stack`, `i009-tree`, `i010-main` continuam registradas;
  remover exige conferir `git worktree list --porcelain` e se há sessão ativa sobre cada uma. A
  `i041-tree` (desta sessão, criada para o parecer da #41) ficou **em estado de merge** de propósito,
  como evidência reproduzível: `git merge --abort` + `git worktree remove` só quando a simulação não
  for mais necessária. Nela foi copiado `platform/dist` (ignorado por `platform/.gitignore`, não afeta
  o índice). O checkout principal desta estação não foi modificado; `main` local segue 201 commits
  atrás de `origin/main`, como estava.

### Registro de estação e handoff

- `<RAIZ>` desta máquina: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
  (valor real de `git rev-parse --show-toplevel`).
- Escrita em estado compartilhado: **1** chamada (`PUT /pulls/49/merge`).
- Arquivos permanentes adicionados ao Git por esta etapa: **nenhum** (o merge é conteúdo do próprio
  repositório remoto; nenhum commit local foi criado).
- Arquivos mantidos somente em `.workspace/`: os relatórios e as evidências `i049A-*` / `i049B-*` em
  `<RAIZ>/.workspace/logs/i011/` e os transitórios em `<RAIZ>/.workspace/tmp/i049A/`.
- Worktrees: **nenhuma criada** nesta etapa. `i011-s47` (já existente, minha) foi reposicionada com
  `git checkout --detach 402670164d54…` para a banda; o checkout principal não foi modificado.
- Ferramentas portáteis usadas: FFmpeg já residente em `<RAIZ>/.workspace/tools/ffmpeg`; Node e
  Python da estação. Nenhum download novo.
- Temporários: `i049B-run-poll.json` é reescrito a cada poll do monitor e pode ser removido ao fechar;
  o restante das evidências fica até decisão de versionar.
- Fatos de estação reaplicáveis: MAX_PATH obriga nomes curtos de worktree (`i011-s47` = 255 chars);
  o token `gho_` do `git credential fill` funciona com `Authorization: Bearer` neste momento;
  `/rulesets` é array; o eco REST de merge devolve `merge_method: null`.
- Processos: a banda e o monitor de CI terminam sozinhos; nenhum processo de outra sessão foi
  interrompido.

Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

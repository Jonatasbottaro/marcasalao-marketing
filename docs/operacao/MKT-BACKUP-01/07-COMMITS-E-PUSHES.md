# 07 — Commits e pushes (MKT-BACKUP-01 / MKT-BACKUP-01B)

Regra de evidência desta missão: **nenhum push foi considerado comprovado pela mensagem do comando**. Toda ref publicada foi lida por `git ls-remote --heads origin` e comparada por SHA com o objeto local. Não houve force push, reescrita de histórico, exclusão de branch, exclusão de worktree com trabalho, `git clean` ou reset destrutivo.

## 1. Refs de preservação publicadas (`backup/*`)

| Branch | SHA publicado | Data do commit | Assunto | Natureza |
| --- | --- | --- | --- | --- |
| `backup/hf004-dirty-2026-12-08` | `10a905dfee8b13252475a79f8f075d2ced62dfee` | 2026-12-08T22:07:40 | chore(backup): preservar calendario editorial e portal de revisao da w | commit criado nesta missão |
| `backup/i001-pr40-dirty-2026-12-08` | `8e49eecf4c6f027cd616ba981222c49c287927a7` | 2026-12-08T22:07:41 | chore(backup): preservar docs/guia-painel-video-studio.md modificado n | commit criado nesta missão |
| `backup/i006-rec41-2026-12-08` | `0899ac7007c05b8731a4b3d0ed6b519da2300121` | 2026-12-02T20:08:59 | Merge origin/codex/n003-operational-readiness (PR #41) em main 823d751 | commit pré-existente publicado sem alteração |
| `backup/i041-index-2026-12-08` | `faa57320e91a6bb2134f5b66bdeb3446548c3d39` | 2026-12-08T22:05:39 | chore(backup): preservar pacote N-003 staged da worktree i041-tree | commit criado nesta missão |
| `backup/main-dirty-2026-12-08` | `3e07a26ae08e23aaac8491eda76ff832f5a7542a` | 2026-12-08T22:07:33 | chore(backup): preservar estado sujo do checkout principal | commit criado nesta missão |
| `backup/n003-dirty-2026-12-08` | `73ee588032d2151a0a2bfc069169c68503b4beda` | 2026-12-08T22:07:37 | chore(backup): preservar as 13 alteracoes de ferramentas N-003 sem com | commit criado nesta missão |
| `backup/n003-head-2026-12-08` | `66ce21b00bb8890bd8afa76328f9e6e3561174c6` | 2026-12-02T10:18:40 | docs(n003): remove caminhos de estacao dos documentos e registra a rev | commit pré-existente publicado sem alteração |
| `backup/orphan-i008-2026-12-08` | `f325ab11f8b538d365a3fc92e089e00a4a8010b9` | 2026-12-02T22:02:56 | I-008 simulacao: pilha #41(reconciliada) -> #46 -> #47 -> #49 no head  | commit pré-existente publicado sem alteração |
| `backup/orphan-i009-2026-12-08` | `84256f1f095ae5f15b90b57d44c4250580e88108` | 2026-12-02T23:32:04 | I-009 simulacao: P4 C3n x #41(T0) | commit pré-existente publicado sem alteração |
| `backup/pre-format-2026-12-08` | `09f1038a1fbe01d1270f44085353453505d7f1b0` | 2026-12-08T22:59:49 | chore(backup): fecha a auditoria de objetos pendurados com 17 blobs ex | commit criado nesta missão |
| `backup/qoder-continuity-2026-12-08` | `fef4875294b417f6e8fc98bf0680fd2cf1d665ec` | 2026-12-08T22:04:20 | chore(backup): preservar infraestrutura de continuidade Qoder do estad | commit criado nesta missão |
| `backup/r42-dirty-2026-12-08` | `635467f570e11f2bee480da1c16269c5b5d4fe59` | 2026-12-08T22:07:38 | chore(backup): preservar as provas de preset R4.2 sem commit | commit criado nesta missão |
| `backup/sim-i006-compat-2026-12-08` | `7c0753928c636a60b3a2f77e5632fd1964a76526` | 2026-12-02T20:32:59 | sim I-006: 0899ac7 + PR #49 | commit pré-existente publicado sem alteração |
| `backup/studio-restante-2026-12-08` | `4061ba6f66aee505de50ebc40fd778f75b941c09` | 2026-12-09T00:11:12 | chore(backup): preserva dados de Video Studio ainda ausentes do GitHub | commit criado nesta missão |

Total: **14** refs `backup/*` no remoto, todas com correspondência local idêntica (`SINCRONIZADA`).

## 2. Branch de documentação publicada

| Branch | SHA | Situação |
| --- | --- | --- |
| `docs/restauracao-pos-formatacao-2026-12-08` | `eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0` | publicada e **mesclada na `main`** pela PR #61 |

## 3. Merge na `main`

O merge da PR #61 foi feito pela API REST (`PUT /repos/.../pulls/61/merge`), não por push local. Resultado lido por `git ls-remote origin refs/heads/main`:

- `main` = `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99`
- merge commit com **2 pais**: `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` e `eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0`
- **árvore do merge == árvore da head da PR** (`6e37d8be4cc162405139d7e6d96ea4ae8ea3bdc0`)
- diff `6568f5fe..b8156c7b`: 9 arquivos (3 novos, 6 modificados), +750/−16, **somente documentação**

## 4. Branches locais sem remoto (6) — contenção provada

Nenhuma delas contém commit exclusivo desta estação. Cada SHA foi testado com `git branch -r --contains <sha>`:

| Branch local | SHA | Contido em |
| --- | --- | --- |
| `docs/i013-pr50-reconcile` | `2337ef939061` | `backup/pre-format-2026-12-08`, `backup/qoder-continuity-2026-12-08`, `backup/r42-dirty-2026-12-08`, `backup/studio-restante-2026-12-08` |
| `i012-pr41` | `6401bf394a37` | `backup/pre-format-2026-12-08`, `backup/qoder-continuity-2026-12-08`, `backup/r42-dirty-2026-12-08`, `backup/studio-restante-2026-12-08` |
| `integration/i006-pr41-reconcile` | `0899ac7007c0` | `backup/i006-rec41-2026-12-08`, `backup/orphan-i008-2026-12-08`, `backup/orphan-i009-2026-12-08`, `backup/sim-i006-compat-2026-12-08` |
| `integration/qoder-continuity` | `6568f5fea6ce` | `backup/pre-format-2026-12-08`, `backup/qoder-continuity-2026-12-08`, `backup/r42-dirty-2026-12-08`, `backup/studio-restante-2026-12-08` |
| `integration/r42-consolidation` | `1b2cdbef314b` | `backup/r42-dirty-2026-12-08`, `feat/hf-first-01-studio-functional`, `feat/r42-presets-comerciais` |
| `sim/i006-compat` | `7c0753928c63` | `backup/sim-i006-compat-2026-12-08` |

## 5. Branches com remoto à frente ou divergentes

| Branch | SHA local | SHA remoto | Situação medida |
| --- | --- | --- | --- |
| `codex/n003-operational-readiness` | `66ce21b00bb8` | `6401bf394a37` | divergente; a ponta local está publicada em branch `backup/*` |
| `docs/i006-consolidacao` | `b026efdadbc9` | `2337ef939061` | remoto à frente; a ponta local é ancestral do remoto — **nada a preservar** |
| `main` | `7f1c7ffd9d19` | `b8156c7b9e8b` | remoto à frente; a ponta local é ancestral do remoto — **nada a preservar** |

`main` local (`7f1c7ffd…`) está **254 commits atrás** do remoto e é ancestral dele: não há commit local a perder. O checkout principal **não** foi atualizado por decisão do titular (3 commits remotos tocam `tools/render_local.py`, que está sujo nesta estação).

## 6. Estado sujo atual do checkout principal — preservado

Medido por `28-ESTADO-SUJO-ATUAL.json` (hash de blob com `--path`, comparado com o blob da ref):

| Item | Estado | Preservado idêntico em |
| --- | --- | --- |
| `05-review-portal/index.html` | `M` | `backup/main-dirty-2026-12-08` |
| `05-review-portal/portal-data.json` | `M` | `backup/main-dirty-2026-12-08` |
| `tools/render_local.py` | `M` | `backup/main-dirty-2026-12-08` |
| `.qoder/` | `??` | todos os 2 arquivos do diretório |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/` | `??` | todos os 2 arquivos do diretório |
| `04-legendas/ns001_roteiro_001_v21_studio_bella.srt` | `??` | `main`, `backup/main-dirty-2026-12-08` |
| `04-legendas/ns001_roteiro_001_v21_studio_bella_narracao.txt` | `??` | `main`, `backup/main-dirty-2026-12-08` |
| `04-legendas/ns001_roteiro_001_v2_studio_bella.srt` | `??` | `main`, `backup/main-dirty-2026-12-08` |
| `04-legendas/ns001_roteiro_001_v2_studio_bella_narracao.txt` | `??` | `main`, `backup/main-dirty-2026-12-08` |
| `skills-lock.json` | `??` | `backup/main-dirty-2026-12-08` |

**Todos os 10 itens estão preservados de forma idêntica no remoto.**

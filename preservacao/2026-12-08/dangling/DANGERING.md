# Objetos pendurados nesta estação (MKT-BACKUP-01)

Medição: `git fsck --connectivity-only --dangling` (exit 0). A saída integral ficou em
`.workspace/tmp/mktbackup/fsck.txt` (transitório da tarefa, fora do Git por definição).

- dangling blobs: 15
- dangling commits: 29
- dangling trees: 42

## 1. Correção de uma conclusão anterior

A primeira leitura destes objetos registrou que os blobs pendurados já eram alcançáveis
por refs. Estava errado: o extrator de SHA usou um offset de coluna incorreto na linha
`dangling blob <sha>` e perdia o primeiro caractere de cada hash, comparando prefixes
inexistentes contra a lista de objetos alcançáveis. Refeita a extração por campo,
**os 15 dangling blobs não são alcançáveis por nenhuma ref**. O registro completo, com
extração byte a byte conferida, está em `blobs/BLOBS.md` neste diretório.

Superfície real de perda em objetos: **17 blobs exclusivos** —
15 pendurados sem contexto algum (568.717 bytes) e 2 vindos
de stashes descartados (211.914 bytes).

## 2. Os 2 blobs de stash descartado (este diretório)

| Blob | Caminho no stash | Arquivo aqui | Bytes | Alcançável por ref antes? | Stash de origem |
| --- | --- | --- | --- | --- | --- |
| `6081169f811d9caa1804f8e726501f665121d253` | `tools/video_studio.py` | `tools--video_studio.py` | 173.349 | nao | `e1010afde5c1`, `6feaf304cdbe`, `ed765a70bf35` |
| `a4694202208c1307253fae4e1e3c658ff3d4c6d2` | `tools/tests/test_studio_media.py` | `tools--tests--test_studio_media.py` | 38.565 | nao | `6feaf304cdbe`, `ed765a70bf35` |

Os stashes são `On codex/hyperframes-core-migration: hf0036-*-check`, de 27/11/2026.
A origem foi medida com `git ls-tree -r <stash>`, e a fidelidade confirmada pelo hash do
arquivo gravado, idêntico ao do objeto.

## 3. Os 29 dangling commits

| SHA | Data | Autor | Assunto | Classificação |
| --- | --- | --- | --- | --- |
| `18a78b005d1a` | 2026-12-02 | Jonatasbottaro | sim: merge #40 | simulação |
| `2656cf48fae1` | 2026-11-30 | Jonatasbottaro | WIP on codex/hyperframes-creative-hf004: 99275f1 test(ci): fixa renderer e raiz nas provas legadas | stash descartado |
| `27a656f8e9df` | 2026-11-30 | Jonatasbottaro | WIP on codex/hyperframes-creative-hf004: 71b5e9b Merge remote-tracking branch 'origin/codex/hyperframes-core-migration' into codex/hyperframes-creative-hf004 | stash descartado |
| `2d9f72e4e385` | 2026-11-29 | DeepAI Code | t3 checkpoint ref=refs/t3/orchestration-v2/checkpoints/N2VlMmJiMjViZDRmZDRlMDg4NjA4MTMxYTdkYjg0YTQ/ordinal/7 | checkpoint de orquestração |
| `3df7cb709664` | 2026-12-02 | Jonatasbottaro | Merge remote-tracking branch 'origin/codex/hf006-hyperframes-production-consolidation' into HEAD | merge experimental |
| `4fda0a80652c` | 2026-12-02 | Jonatasbottaro | I-008 B3 degrau 3: +#49 (sem #41) | simulação |
| `50cdc7620103` | 2026-12-02 | Jonatasbottaro | sim main+41+46 | simulação |
| `5c79c3ad8b6b` | 2026-12-02 | Jonatasbottaro | sim #43 | simulação |
| `5e4f7a08fd6f` | 2026-12-02 | Jonatasbottaro | sim merge 46 | simulação |
| `654a68f5e35a` | 2026-11-30 | Jonatasbottaro | On codex/hyperframes-creative-hf004: hf004-pre-merge-f789698-20261130 | stash descartado |
| `655148588ef4` | 2026-11-28 | DeepAI Code | t3 checkpoint ref=refs/t3/orchestration-v2/checkpoints/N2VlMmJiMjViZDRmZDRlMDg4NjA4MTMxYTdkYjg0YTQ/ordinal/4 | checkpoint de orquestração |
| `6feaf304cdbe` | 2026-11-27 | Jonatasbottaro | On codex/hyperframes-core-migration: hf0036-pre-existing-check | stash descartado |
| `7bf5d36471bf` | 2026-12-02 | Jonatasbottaro | sim-i001-merge-40 | simulação |
| `84f94f3d67f2` | 2026-12-02 | Jonatasbottaro | sim I-001: #41 na main | simulação |
| `a2e79a0950ec` | 2026-12-02 | I-009 | I-009 simulacao: D3 C4 x #41-publicado@108a114 | simulação |
| `b1abbee0d43e` | 2026-12-02 | Jonatasbottaro | I-008 simulacao main+#46 | simulação |
| `b36eec96ea49` | 2026-12-03 | Jonatasbottaro | Merge 68761d8b41784f0e4968ccb561c97d82f280cfc7 into ffb397add251feca7b08769727aaa9851b11d4ce | merge experimental |
| `b508240563ae` | 2026-11-30 | Jonatasbottaro | On codex/hyperframes-creative-hf004: hf004-pre-merge-1112115-20261130 | stash descartado |
| `be98a49055d7` | 2026-12-02 | Jonatasbottaro | sim-i001-merge-40b | simulação |
| `d2591c1b6a02` | 2026-11-28 | DeepAI Code | t3 checkpoint ref=refs/t3/orchestration-v2/checkpoints/N2VlMmJiMjViZDRmZDRlMDg4NjA4MTMxYTdkYjg0YTQ/ordinal/3 | checkpoint de orquestração |
| `d402907efd51` | 2026-12-02 | Jonatasbottaro | sim main+46 | simulação |
| `d7faffac5882` | 2026-11-30 | Jonatasbottaro | WIP on codex/hyperframes-creative-hf004: 5ecd42c test(studio): isola persistencia do renderer do runtime | stash descartado |
| `e1010afde5c1` | 2026-11-27 | Jonatasbottaro | On codex/hyperframes-core-migration: hf0036-baseline-check | stash descartado |
| `e47639d85592` | 2026-12-02 | Jonatasbottaro | sim: merge #43 | simulação |
| `ed765a70bf35` | 2026-11-27 | Jonatasbottaro | On codex/hyperframes-core-migration: hf0036-pre-existing-check | stash descartado |
| `f1cb2697d385` | 2026-12-02 | Jonatasbottaro | sim merge 46 sobre 41 | simulação |
| `f626d07a97a0` | 2026-12-02 | sim | sim(I-006): resolucao mecanica (uniao) dos conflitos documentais #41 x #48 | simulação |
| `fa82362e2b7b` | 2026-11-30 | dependabot[bot] | chore(deps-dev): bump vite from 8.3.8 to 8.4.0 in /tools/studio/frontend | dependabot |
| `fa86d79859cd` | 2026-12-02 | I-009 | I-009 simulacao: Q4 C3v x #41(T0) | simulação |

Concentração por classe: checkpoint de orquestração = 3, dependabot = 1, merge experimental = 2, simulação = 15, stash descartado = 8.

As classes `stash descartado`, `checkpoint de orquestração`, `simulação` e
`merge experimental` são snapshots de trabalho **já versionado**: os mesmos commits
aparecem nas refs publicadas de `logs/pre-format-backup/01-INVENTARIO-GIT.md` e nos
backups `backup/*-2026-12-08` descritos em `logs/pre-format-backup/04-INVENTARIO-WORKSPACE.md`.
Os *commits* pendurados não agregam conteúdo inédito — o que havia de inédito eram os
*blobs* que eles referenciam, e esses estão preservados nas seções 1 e 2.

## 4. Caso único que não é snapshot local: o bump de vite

- SHA `fa82362e2b7bac93e3b2cf451b8e557d497c5d61` — autor `dependabot[bot]`, pai `3235d8386fec`, 2026-11-30 23:27:13 +0000.
- Conteúdo medido: `tools/studio/frontend/package.json` e `package-lock.json`,
  vite `8.3.8` → `8.4.0` (99 inserções, 157 remoções).
- `origin/main` continua com `"vite": "8.3.8"`.
- Branches dependabot vivas no remoto (`git ls-remote --heads origin`):
  - `refs/heads/dependabot/npm_and_yarn/tools/studio/frontend/astryx-85e508778e` → `df1487958d4a`
  - `refs/heads/dependabot/npm_and_yarn/tools/studio/frontend/vite-8.4.1` → `e358888bdeaf`

Decisão: **não integrar** nesta missão. O bump só vale depois de `npm install`, build e
CI validados, e a seção 4 do PROMPT MASTER proíbe iniciar trabalho novo e expandir
escopo. Não há perda: a variante `8.4.1` segue publicada no remoto, e o commit `8.4.0`
fica registrado aqui com SHA, data, pai e conteúdo descritos.

## 5. Conclusão da auditoria de objetos

- 15 blobs pendurados + 2 blobs de stash = **17
  blobs exclusivos**, todos agora versionados neste branch.
- Nenhum dos 29 commits pendurados agregava conteúdo original ausente de ref.
- As 42 trees penduradas só têm sentido com os blobs acima; depois deste commit,
  passam a ter ref.
- Após o push desta ref, nenhum objeto do `.git` desta estação fica sem equivalente no
  remoto.
- Varredura de segredos: documentação markdown, HTML de composição HyperFrames, testes
  e código de ferramenta local. Nenhum token, senha ou chave identificados.


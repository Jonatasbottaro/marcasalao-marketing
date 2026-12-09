# 04 — Inventário de `.workspace/` e triagem de preservação (MKT-BACKUP-01)

- Medido em `2026-12-09T01:20Z` (UTC) nesta estação. `<RAIZ>` = `<RAIZ>`.
-bytes e contagens vêm de `find -printf '%s'` e `du -sm` executados agora; onde o número é antigo
  (medição de sessão anterior) está marcado.
- Contexto: `.workspace/` é ignorada por `<RAIZ>/.git/info/exclude` e **não sincroniza** — cada
  estação tem a sua. É, portanto, a maior superfície de perda desta estação.

## 1. Estado medido por área

| Área | Volume | Arquivos | Conteúdo |
| --- | --- | --- | --- |
| `.workspace/worktrees/` | 12 GB | 37 áreas registradas em `git worktree list` | checkouts auxiliares de missões |
| `.workspace/clones/` | 2.610 MB | 1 (`salao02`) | clone auxiliar de **outro** repositório |
| `.workspace/tmp/` | 2.095 MB | maior item `tmp/hf001` 1,2 GB; `tmp/op22` 407 MB; `tmp/d1-render` 206 MB; `logs/hf005` 46 MB | rascunhos, baselines, candidatos de render |
| `.workspace/tools/` | 1.861 MB | `ffmpeg gitbash java node node22 pw-browsers pw-puppeteer pyvenv` | ferramentas portáteis rebaixáveis |
| `.workspace/logs/` | 89 MB | 1.948 | relatórios de missão, evidências de gates, scripts de execução, capturas |
| `.workspace/archives/` | 4.561.176 B | 157 | evidências preservadas + cópia bruta do estado sujo de `f00c` |
| `.workspace/entregas/` | 4.125.907 B | 20 | pacotes R4.1 (MP4, manifestos, roteiro, comparativo) |
| `.workspace/studio/` | 639.444 B | 46 | trabalhos do Video Studio do checkout principal |

Studio nas demais áreas (medido agora):

| Origem | Arquivos | Bytes |
| --- | --- | --- |
| worktree `hf01` | 32 | 1.086.189 |
| worktree `n003` | 1.000 | 7.469.954 |
| worktree `r42` | 3 | 58.188 |
| worktree `f00c` | 1 | 57.344 |

## 2. F.1 — O que é versionável e **foi versionado** nesta missão

Tudo o que abaixo existia só em disco agora tem commit publicado (verificação por
`git ls-remote`, não por mensagem de push):

| Ref publicada | SHA remota | O que traz |
| --- | --- | --- |
| `backup/qoder-continuity-2026-12-08` | `fef4875294b4…` | 38 arquivos, 10.260 inserções — driver `tools/qoder_continuity.py` (102.237 B), `tools/continuity_runner.py` (16.430 B), 9 `schemas/qoder-*.schema.json`, 14 `tools/tests/test_qoder_continuity*.py` + 3 testes de runner/schemas, `docs/continuidade/` (4 documentos), `docs/operacao/QODER-RUNBOOK.md` (24.460 B) e 8 arquivos rastreados modificados |
| `backup/i041-index-2026-12-08` | `faa57320e91a…` | 27 arquivos que viviam **só no índice** da worktree `i041-tree`: pacote de auditorias N-003, relatório final, parecer da PR #40, tetos de workflows de CI, ajustes de Studio e testes |
| `backup/pre-format-2026-12-08` | `e3b5e4f22559…` | 2.553 arquivos, 53.651.952 B — `logs/`, `studio/` das 5 áreas, `archives/`, `entregas/`, com `MANIFESTO.sha256` (2.552 entradas) e `EXCLUIDOS.md` |
| `backup/main-dirty-2026-12-08` | `3e07a26ae08e…` | 12 arquivos do checkout principal (portal de revisão, `tools/render_local.py`, NS-001 editorial-v2, 4 SRT/TXT, `.qoder/`, `skills-lock.json`) |
| `backup/n003-dirty-2026-12-08` | `73ee588032d2…` | 13 ferramentas/testes modificados sem commit na worktree `n003` |
| `backup/r42-dirty-2026-12-08` | `635467f570e1…` | `platform/src/preset-media-verify.ts`, teste, e os 2 scripts de prova `tools/ci_studio_preset_*.py` |
| `backup/hf004-dirty-2026-12-08` | `10a905dfee8b…` | calendário editorial + portal de revisão |
| `backup/i001-pr40-dirty-2026-12-08` | `8e49eecf4c6f…` | `docs/guia-painel-video-studio.md` modificado |
| `backup/n003-head-2026-12-08` | `66ce21b00bb8…` | os 17 commits exclusivos de `codex/n003-operational-readiness` |
| `backup/i006-rec41-2026-12-08` | `0899ac7007c0…` | o merge de reconciliação da I-006 |
| `backup/sim-i006-compat-2026-12-08` | `7c0753928c63…` | 4 commits de simulação de compatibilidade |
| `backup/orphan-i008-2026-12-08` | `f325ab11f8b5…` | commit órfão da simulação de pilha I-008 |
| `backup/orphan-i009-2026-12-08` | `84256f1f095a…` | commit órfão da simulação de conflitos I-009 |
| `feat/hf-first-01-studio-functional` | `f60a960f6514…` | 15 commits: MKT-VIDEO-004, INICIO-AQUI, FINALIZACAO, 3 correções de UI + teste de regressão |

Códigos de estação que viviam **só** em `.workspace/logs` e agora têm commit: os dois acima
(`continuity/qf.py`, `build_backlog.py`, `regression_qoder04.py`, `synthetic_tests.py` em
`archives/mkt-final-00/M0-backup-2026-12-08T221116Z/.workspace/logs/qoder-foundation/continuity/`)
entraram no `backup/pre-format-2026-12-08` por `git add -f` — 72 caminhos sob `.workspace/`
aninhado que a regra de exclude local barrou. Nenhuma configuração Git foi alterada para isso.

## 3. F.2 — Backup separado (fora do Git), ainda **PENDENTE**

| Item | Volume | Situação |
| --- | --- | --- |
| `logs/**/*.log` | 526 arquivos, 51.840.547 B | saída bruta de comando; não versionada |
| `logs/**/*.err` | 49 arquivos, 321.073 B | stderr bruto |
| `logs/**/*.dmp` | 6 arquivos, 1.013.632 B | despejos de crash do Chrome |
| `.workspace/tools/` | 1.861 MB | binários; rebaixáveis, mas o download recria estado que hoje só existe aqui |
| `.workspace/clones/salao02` | 2.610 MB | pertence a outro repositório; remoto próprio |
| `.workspace/tmp/` | 2.095 MB | rascunhos de missões encerradas |
| `.workspace/worktrees/*/node_modules`, `dist`, caches | incluído nos 12 GB | reconstruíveis por `npm ci` / build |

**Bloqueio real:** o titular **não designou destino externo** para F.2. Sem destino, não há como
cumprir "backup externo verificável". Esses volumes ficam classificados
`PENDENTE DE BACKUP EXTERNO` na matriz final, e a consequência está escrita em
`docs/operacao/RESTAURACAO-POS-FORMATACAO.md`: a estação volta pelo Git + reexecução dos comandos
de setup, **não** por restauração desses bytes.

## 4. F.3 — Descartável comprovado

| Item | Prova do descarte |
| --- | --- |
| `.workspace/worktrees/` (as 12 GB de árvores) | todo conteúdo único delas virou commit publicado (tabela §2); as árvores se recriam com `git worktree add` |
| `tmp/hf001` (1,2 GB), `tmp/op22` (407 MB), `tmp/d1-render` (206 MB) | intermediários de render de missões encerradas; as **entregas** correspondentes estão versionadas em `02-reels-shorts/` e em `preservacao/…/entregas/` |
| `node_modules`, `dist`, `.venv` | reprodutíveis por `npm ci`, `npm run build`, bootstrap documentado |
| caches de navegador (`tools/pw-browsers`, `pw-puppeteer`) | rebaixáveis; não são material de projeto |

## 5. Limitações desta medição

- Os volumes de `worktrees/`, `clones/`, `tmp/`, `tools/` vêm de `du` executado nesta sessão sobre
  áreas com `node_modules`; são aproximações de blocos, não contagem de bytes exata. As linhas em
  bytes de `logs/`, `archives/`, `entregas/` e `studio/` são somas exatas de `find -printf '%s'`.
- `git fsck --lost-found` não havia sido executado quando esta seção foi escrita (ver
  `03-INVENTARIO-STASHES.md` §6). **A lacuna foi fechada depois**: `git fsck --connectivity-only
  --dangling` mediu 15 blobs, 29 commits e 42 trees penduradas, e a auditoria completa está em
  `preservacao/2026-12-08/dangling/DANGERING.md` e `preservacao/2026-12-08/dangling/blobs/BLOBS.md`
  neste mesmo branch. A auditoria **refutou** a suposição inicial: os 15 blobs não eram alcançáveis
  por nenhuma ref e foram versionados.

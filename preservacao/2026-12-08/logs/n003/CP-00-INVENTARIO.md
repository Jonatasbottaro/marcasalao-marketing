# CP-00 — Inventário do ambiente e preservação do estado (N-003)

Data: 02/12/2026. Estação: Windows 10.0.26200. `<RAIZ>` = `git rev-parse --show-toplevel` do checkout principal =
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

## Ferramentas medidas

| Ferramenta | Versão |
| --- | --- |
| Python | 3.15.2 |
| Node | v26.13.1 |
| npm | 11.20.0 |
| Git | 2.52.0.windows.1 |
| FFmpeg/FFprobe | **ausentes do PATH global**; portáteis em `<RAIZ>/.workspace/tools/ffmpeg/` (usados com PATH de processo) |

`ffmpeg -version` sem PATH extra: `command not found`. Nenhuma instalação global foi feita. O PATH é estendido apenas
para os processos da tarefa, apontando para a pasta portátil já existente na estação. `TMPDIR` das execuções aponta para
`<RAIZ>/.workspace/tmp/n003/`.

## Estado do checkout principal (não alterado)

- Branch: `main`, HEAD `7f1c7ffd9d197e380c6a77a239a1a234d18bda57`.
- `origin/main` após `git fetch origin --prune`: `f07c1c9aceb3f9f453147dd854c47973b088ba50`.
- Divergência: local **151 commits atrás**, **0 à frente** — ou seja, `7f1c7ff` é ancestral de `origin/main`; a base
  remota está adiantada, não divergente. O checkout principal **não foi atualizado** (trabalho sujo abaixo + possível
  uso por outra sessão).
- Sujo pré-existente, **preservado sem toque**: ` M tools/render_local.py` (+7/−1).
- Não rastreados pré-existentes: `.qoder/`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`,
  `04-legendas/ns001_roteiro_001_v21_studio_bella.srt`, `..._v21_studio_bella_narracao.txt`,
  `04-legendas/ns001_roteiro_001_v2_studio_bella.srt`, `..._v2_studio_bella_narracao.txt`, `skills-lock.json`.
  Nenhum foi movido, apagado ou commitado.

## Worktrees registradas antes da missão

| Worktree | HEAD | Branch |
| --- | --- | --- |
| `<RAIZ>` (principal) | `7f1c7ff` | `main` |
| `.workspace/worktrees/hf001` | `fc6e707` | `codex/hyperframes-core-migration` |
| `.workspace/worktrees/hf004` | `4255504` | `codex/hyperframes-creative-hf004` |
| `.workspace/worktrees/hf005` | `d9182ce` | `codex/hyperframes-hardening-hf005` |
| `.workspace/worktrees/n001` | `577f63a` | `codex/nightly-consolidation-20261130` (PR #40) |
| `.workspace/worktrees/ns001v2` | `1efecbb` | `feat/ns001-studio-bella-v2` |
| `.workspace/worktrees/op24` | `2bb1414` | `codex/operacao-resultado-24` |
| `.workspace/worktrees/op26` | `3cf2fdc` | `codex/operacao-resultado-26` |

Nenhuma worktree alheia foi movida, removida ou teve sua branch trocada.

## Áreas criadas por N-003 (todas sob `<RAIZ>`)

- `.workspace/worktrees/n003` — nova, branch `codex/n003-operational-readiness`, criada em
  `577f63ab7cf7249ae35c531dec872d4c03aed101` (head da PR #40), limpa.
- `.workspace/logs/n003/` — checkpoints e evidências.
- `.workspace/tmp/n003/` — temporários, `TMPDIR` e cache npm da tarefa.

## Topologia de branches (empilhamento)

```
origin/main f07c1c9a
  └── codex/nightly-consolidation-20261130 (PR #40, draft) @ 577f63a   [18 commits, 28 arquivos, +2062/−74]
        └── codex/n003-operational-readiness @ 577f63a → N-003          [base empilhada]
```

**Dependência registrada:** N-003 está empilhada sobre a PR #40 e **não é independente**. A PR N-003 deve usar a branch
da #40 como base para que o diff mostre apenas o trabalho N-003, sem duplicar os commits de N-001/N-002. A integração da
#40 não está autorizada por esta missão.

## Gates oficiais descobertos (CI)

| Workflow | Nome do check | Comandos |
| --- | --- | --- |
| `platform-validation.yml` | `<os> · Node <v>` | `npm ci`, `npm run clean`, `npm run typecheck`, `npm test` (em `platform/`) |
| `hyperframes-validation.yml` | `<os> · HyperFrames 0.9.103` | `python -m unittest tools.tests.test_tenant_contracts`, `node --test renderers/hyperframes/tests/{network-guard,security}.test.mjs`, build da platform + `npm run test:contracts`, `smoke.sh`, `adapter-smoke.sh`, `determinism.sh`, prova VIDEO CLEAN, prova de stills |
| `local-render-validation.yml` | `<os> · render real` | `tools/release_check.py`, suites de etapas 2–6, E2E da fábrica, suíte Python com render obrigatório, provas de fixtures/pacotes, inspeção FFprobe, `--plan-only` |
| `studio-frontend-ci.yml` | `<os> · Astryx Studio Frontend` | build da platform + frontend, `python -m unittest tools/tests/test_studio_astryx_frontend.py`, `python tools/tests/ci_studio_astryx_browser.py` |
| `temporal-pilot-ci.yml` | piloto Temporal | Node |
| `video-preview.yml` | prévia | — |

Runner Python oficial: `python tools/run_tests.py [--smoke | --fast | --render | --all] [--json] [--root DIR]`
(partição fechada; `archives_guard` fotografa e restaura SHA-256 dos masters em toda execução).

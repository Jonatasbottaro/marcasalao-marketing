# R4 — Fase A: preflight Git e proteção do ambiente

Data: 05/12/2026 (sessão iniciada em 06/12 no relógio local; usar UTC dos comandos abaixo)
Estação: Windows 10.0.26200, x64, Node v26.13.1, npm 11.20.0, Python 3.15.2
`<RAIZ>` = `git rev-parse --show-toplevel` no checkout principal =
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`

## Estado Git apurado

| Item | Valor |
| --- | --- |
| `origin/main` após `git fetch origin --prune` | `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (merge da PR #57) |
| `git ls-remote origin refs/heads/main` | `6568f5fe…` — coincide com a API |
| Checkout principal | branch `main`, HEAD local `7f1c7ffd`, **atrás de `origin/main`** |
| Sujo no principal | ` M tools/render_local.py` + não rastreados `.qoder/`, `skills-lock.json`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, 4 arquivos em `04-legendas/` (trabalho de outras sessões — **não tocado**) |
| Worktrees antes | 27 registros |
| Worktrees depois | 28 registros (criada a da R4) |

O SHA `6568f5fe` citado na missão como "histórico" é hoje **a ponta da `main`**; o estado
remoto foi reconferido por `ls-remote` + API antes de fixar a base, conforme a missão pede.

## Isolamento criado

- Worktree: `<RAIZ>/.workspace/worktrees/r4` (a missão sugeria `r4-campanha-piloto`; o nome
  foi encurtado por causa do MAX_PATH já comprovado desta estação — a remoção de worktrees
  profundas falha com `Filename too long`. Branch e commit não mudam por isso.)
- Branch: `feat/r4-primeira-campanha-piloto`, criada a partir de `origin/main` `6568f5fe`,
  com tracking. Nenhuma worktree ou branch existente foi sobrescrita (verificação prévia:
  nenhuma worktree/branch com `r4` ou `campanha` no nome).
- Diretórios auxiliares: `<RAIZ>/.workspace/logs/r4/` e `<RAIZ>/.workspace/tmp/r4/` criados.
- O checkout principal **não** recebeu `pull`, `reset`, `checkout` nem limpeza.

## PRs abertas no momento do preflight (API)

| PR | Estado | Branch head |
| --- | --- | --- |
| #51 | DRAFT | `docs/future-reanimate-001@6f60874b` (não tocar) |
| #45 | DRAFT | `codex/ns001-v291-visual-refinement@ea9e2263` |
| #44 | DRAFT | `codex/ns001-v29-controlled-production@4482124a` |
| #43 | DRAFT | `codex/n004-campaign-readiness@a24ec849` |
| #39 | OPEN | dependabot (vite) |
| #35 | DRAFT | `codex/operacao-resultado-26` |
| #34 | DRAFT | `codex/operacao-resultado-24` |
| #31 | DRAFT | `docs/handoff-pos-merge-pr29` |
| #30 | OPEN | dependabot (astryx) |
| #1 | DRAFT | `codex/ai-memory-integration` |

Nenhuma PR aberta tem a `main` como base com conteúdo que conflite com a frente da R4; as
drafts de NS-001 (#44/#45) ficam preservadas e servem de referência histórica.

## Workflows relevantes (ativos)

`Validar motor HyperFrames` (434712064), `Validar render local de prova` (416593903),
`Validar interface Astryx do Video Studio` (420122862), `Validar contratos da platform`
(409584082), `Validar estrutura de memória` (403205873), `Validar piloto Temporal`
(411157090), `Gerar Preview dos Vídeos` (372730140).

## Ferramentas da estação

| Ferramenta | Onde | Observação |
| --- | --- | --- |
| Git Bash portátil | `.workspace/tools/gitbash/bin/bash.exe` | exigido pela variável `BASH` do `--check` do Studio |
| FFmpeg/FFprobe | `.workspace/tools/ffmpeg/ffmpeg.exe`, `ffprobe.exe` | **não** estão no `PATH` — invocação por caminho |
| Node/npm | `v26.13.1` / `11.20.0` | runtime HyperFrames fixado em `0.9.103` em `renderers/hyperframes/` |
| Python | `3.15.2` | adaptadores `tools/*.py` |
| Trabalhos do Studio | `.workspace/studio/works/` (`piloto-demo-base`, `piloto-operacional-001`), `export-status/`, `production-queue.sqlite`, `connections.json` | estado pré-existente de outras frentes — a R4 cria o seu próprio trabalho, sem sobrescrever |

## Riscos herdados que a R4 deve respeitar

1. Render real comprovado **apenas em sessão desktop interativa** (R1 da I-016F); contexto
   não interativo segue não homologado e não deve ser reiterado às cegas.
2. `env.sh` experimental **não** é código oficial — proibido usá-lo como se fosse.
3. P0 comercial do NS-001: `/conheca-a-agenda` 404 e UTMs que não persistem — qualquer CTA
   da campanha precisa de destino verificado antes de ser prometido.
4. Vídeo de demonstração anterior é prova técnica, **não** campanha aprovada.

## Documentação canônica lida nesta fase

`AGENTS.md` (vigente, com MKT-VIDEO-002 e MKT-BRAND-001 embutidos), `docs/README.md`,
`docs/contexto/{README,ESTADO-ATUAL,PROXIMOS-PASSOS}.md`,
`docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md`,
`.agents/skills/campaign-factory/SKILL.md` + `references/pipeline-recipes.md`.
Demais documentos em leitura nas fases seguintes (governança de CI, runbook Windows,
relatório final da I-015/I-016, brand-kit, contratos e peças NS-001).

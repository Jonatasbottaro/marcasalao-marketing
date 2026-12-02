# HF-006 — Handoff de continuidade (HyperFrames Production Consolidation)

- Data: 02/12/2026. Operação encerrada em branch isolada; **nada mesclado na main**.
- Relatório completo: [HF-006-RELATORIO-CONSOLIDACAO.md](HF-006-RELATORIO-CONSOLIDACAO.md) (seções A–R).
- Ao retomar: seguir `docs/contexto/README.md` (AGENTS.md), depois este documento.
  `docs/contexto/ESTADO-ATUAL.md`/`PROXIMOS-PASSOS.md` **não** foram atualizados por
  HF-006 (zona de conflito dos PRs #40/#41); o estado desta operação vive aqui.

## Estado Git

- Branch da operação: `codex/hf006-hyperframes-production-consolidation`
  (worktree `<RAIZ>/.workspace/worktrees/hf006`), base `origin/main` @ `f07c1c9`.
- Branch da Trilha A (PR encadeado): `codex/hf006-trilha-a` @ `fa01593`.
- Commits: `96cc4dd` auditoria · `134b822` correção CLI · `a856e27` testes A ·
  `fa01593` docs F/G · `a058e76` composição nativa+pedido+allowlist ·
  `acd6da1` testes G7 · `bf8184e` documentação H–R · `6c31866` registro dos PRs ·
  `270f902` fix do pin `test_05b` (gate CI `unit_tests`) · `58b3baf` registro do
  CI · `b92c6e1` bytes canônicos do vendor JS (`-text`) — hash estável entre estações.
- **PRs Draft (02/12/2026)**: Trilha A **#46** (`codex/hf006-trilha-a` → `main`);
  Trilha B **#47** (branch da operação → `codex/hf006-trilha-a`). Ordem de merge
  A→B obrigatória. Nenhum PR de terceiros alterado.

## O que existe agora

- CLI: `python tools/produce_video.py --renderer hyperframes …` roteia para o
  adaptador oficial; `--motion-plan`/`--preset` recusados com mensagem explícita
  (sem queda silenciosa para FFmpeg). Manifesto registra `renderer.version`.
- Composição nativa NS-001 HF v1:
  `renderers/hyperframes/compositions/marca-salao/ns001-hf-v1/`
  (hash `05f2d153a862a6a38c4ff425997b8d9d554c2df481e6bd4e332a3dea813f25e1`,
  allowlistado em `tenants/marca-salao/guardrails.json`, escopo `internal-draft`).
  O `vendor/gsap.min.js` do projeto está marcado `-text` no `.gitattributes` e
  commitado com bytes CRLF canônicos: o hash `05f2d153…` é idêntico em checkout
  Windows e Linux (sem isso o gate G7 do ubuntu reprova por `core.autocrlf`).
- Pedido: `tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json`.
- Master v2.9.1 preservado (SHA `7cbe5c06…fdb01`); reprodução histórica continua
  via `local-proof-render`.

## Evidência local (somente nesta estação, `.workspace/` não sincroniza)

- Renders A/B + manifestos: `<RAIZ>/.workspace/tmp/hf006/ns001-hf-v1/entrega/` e
  `entrega-b/` — MP4 SHA `ba79633b9f5dd558116d65e85c7da8140cb58b8706f5a14cebc6d28a7950dee6`
  (idêntico nos dois = determinismo comprovado).
- Frames de QA: `…/ns001-hf-v1/qa-frames/` (14 inspecionados) e
  `qa-frames-v291/` (4 do master).
- Prova do roteamento CLI: `<RAIZ>/.workspace/tmp/hf006/cli-route/entrega/`.
- Log do smoke pós-allowlist: `<RAIZ>/.workspace/logs/hf006/adapter-smoke-pos-allowlist.log`.
- Se outra estação precisar dessas evidências, mover para diretório versionado
  adequado e commitar (MP4 somente com autorização expressa do titular).

## Como re-renderizar / re-verificar

```bash
HYPERFRAMES_TASK=hf006 python tools/render_hyperframes.py \
  --input tools/produce/examples/marca-salao-ns-001-hf-v1.video-request.json \
  --profile instagram-reels-video \
  --native-project renderers/hyperframes/compositions/marca-salao/ns001-hf-v1 \
  --workdir renderers/hyperframes/compositions/marca-salao/ns001-hf-v1 \
  --quality draft --output-dir <RAIZ>/.workspace/tmp/hf006/ns001-hf-v1/entrega --json
node --test renderers/hyperframes/tests/security.test.mjs
bash renderers/hyperframes/tests/adapter-smoke.sh
python -m unittest discover -s tools/tests -p 'test_produce_video.py' -v
```

FFmpeg portátil desta estação: `<RAIZ>/.workspace/tools/ffmpeg/` (fora do Git).

## Decisões humanas pendentes (não inferir de gates verdes)

1. Aprovação visual/comercial da NS-001 HF v1 (hoje `internal-draft`; quality draft).
2. Render de qualidade final, se aprovado (novo pedido explícito).
3. Reconciliação de #40/#41 antes de integrar a Trilha A na main; até lá G2
   (seletor de motor da UI) e os docs de contexto permanecem diferidos.
4. Ordem de merge dos PRs encadeados: A antes de B.
5. Publicação/agendamento: **não autorizados** por esta operação.

## Contenção (AGENTS.md)

Todos os artefatos da operação foram criados sob `<RAIZ>` (checkout principal
desta estação); auxiliares em `<RAIZ>/.workspace/` (worktrees, tmp, logs, tools).
Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora
de `<RAIZ>`. Worktree da operação preservada para revisão (não removida sem
autorização); fixtures e caches transitórios de teste removidos ao final.
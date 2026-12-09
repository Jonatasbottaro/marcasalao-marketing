# CP-02 — Baseline de qualidade (N-003)

Medição na worktree `.workspace/worktrees/n003` (branch `codex/n003-operational-readiness`,
head inicial `577f63ab7cf7249ae35c531dec872d4c03aed101`, base empilhada na PR #40).
Ferramenta oficial: `python tools/run_tests.py` (runner canônico do repositório, com
`archivesGuard`). Evidência crua: `baseline-smoke.json`, `baseline-fast.json` (mesma pasta).

## 1. Suítes Python executadas neste estado

| Execução | Modo | Total | Passou | Falhas | Erros | Ignorados | Duração (s) | Módulos | `ok` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-02 | `--smoke` | 438 | 437 | 0 | 0 | 1 | 98,622 | 28 | `true` |
| 2026-12-02 | `--fast` | 490 | 488 | 0 | 0 | 2 | 246,184 | 32 | `true` |

- `generatedBy: tools/run_tests.py`, `schemaVersion: 1`, `returncode: 0` nos dois modos.
- `expectedFailures: 0`, `unexpectedSuccesses: 0`, `failureNames: []` nos dois modos.
- União de faixas conforme ESTADO-ATUAL: smoke 28 módulos nesta execução (faixa documentada 27),
  fast 32 (documentada 31) — contagens crescem com a base da PR #40; nenhuma partição nova
  ficou sem classificação (o runner reprova nesse caso, e não reprova).
- `archivesGuard.ok: true`, `archivesRoot` resolvido para
  `<worktree>/.workspace/archives`, `filesBefore: 0`. Confirma o achado N-001/N-002 de que a
  área de masters é **por estação/área de trabalho**: clone limpo não tem masters e, portanto,
  estas execuções não provam integridade de mídia local (ver §4).

## 2. Builds e portões de frontend

| Etapa | Comando | Resultado |
| --- | --- | --- |
| Plataforma | `npm ci` + `npm run build` em `platform/` | sucesso (exit 0); `platform/dist/src/` presente |
| Studio frontend | `npm ci` + `npm run build` em `tools/studio/frontend/` | sucesso (exit 0); `dist/.vite/manifest.json` presente (2181 B) |
| Advisory de engine | `npm warn EBADENGINE` | frontend exige Node `>=22.12.0 <25.0.0`; estação usa Node v26.13.1 |

O `EBADENGINE` é advertência, não falha, e coincide com o advisory `nodeEngines` já registrado
na N-002 e com o item de leitura de ambiente do Studio (`/api/readiness` → `ready: true` com
avisos). Existe Node 22 portátil em `.workspace/tools/node22` para paridade com o CI quando
necessário.

## 3. Estado de ambiente medido durante a baseline

`/api/readiness` local respondeu `ready: true` com dois advisories:

1. Node fora das faixas declaradas (`orchestration/temporal`, `platform`, `tools/studio/frontend`).
2. **Runtime HyperFrames ausente**: "rode npm install em `renderers/hyperframes`" —
   `renderers/hyperframes/node_modules` não existe nesta worktree. Bloqueio direto para a
   prova de pipeline (CP-03/B) enquanto não houver `npm ci` naquele diretório.

FFmpeg/FFprobe portativos em `<RAIZ>/.workspace/tools/ffmpeg` foram injetados no `PATH` apenas
dos processos da missão (ffmpeg 9.1-essentials). Nenhuma instalação global; nenhum PATH
permanente alterado.

## 4. Cobertura real desta baseline (o que ela **não** prova)

- Não prova render HyperFrames real: exige `npm ci` em `renderers/hyperframes` (CP-03/B).
- Não prova integridade de mídia local: sem `.workspace/archives/`, o `release_audit`
  **silencia** os três domínios de mídia (linha 604-607) — CI verde em clone limpo não comprova
  SHA-256/ffprobe de masters. Achado prioritário P0 desta missão.
- Não inclui gates TypeScript/Node do CI: `platform` (`npm run typecheck`/`test`),
  `renderers/hyperframes/tests/{network-guard,security}.test.mjs`, `npm run test:contracts`,
  `smoke.sh`, `adapter-smoke.sh`, `determinism.sh`, nem o teste de navegador do Studio —
  tratados em CP-03/CP-04.
- Suíte `--render` (24 módulos) e `--all` ainda não executadas nesta janela.

## 5. Consequência operacional

Com baseline Python verde (smoke e fast, 0 falhas), qualquer falha introduzida por esta missão é
regressão local detectável por comparação direta com estes números. Não há falha ambiental a
registrar até aqui: as 3 execuções (smoke, fast, builds) terminaram com exit 0.

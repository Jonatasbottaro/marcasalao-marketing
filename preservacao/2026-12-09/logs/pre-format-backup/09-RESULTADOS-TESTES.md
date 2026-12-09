# 09 — Resultados de testes (MKT-BACKUP-01 / MKT-BACKUP-01B)

## 1. CI da PR #61 (head `eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0`)

Três runs, todos `completed` / `success`:

| Run | Workflow | Job | Início | Fim | Duração |
| --- | --- | --- | --- | --- | --- |
| `48214416841` | Validar render local de prova | ubuntu-latest · render real | 2026-12-09T02:36:18Z | 2026-12-09T03:39:25Z | 63.1 min |
| `48214416841` | Validar render local de prova | windows-latest · render real | 2026-12-09T02:36:18Z | 2026-12-09T03:50:36Z | 74.3 min |
| `48215469744` | Validar motor HyperFrames | ubuntu-latest · HyperFrames 0.9.103 | 2026-12-09T02:44:25Z | 2026-12-09T02:47:09Z | 2.7 min |
| `48215469744` | Validar motor HyperFrames | windows-latest · HyperFrames 0.9.103 | 2026-12-09T02:44:27Z | 2026-12-09T02:54:21Z | 9.9 min |
| `48215469760` | Validar render local de prova | ubuntu-latest · render real | 2026-12-09T02:44:25Z | 2026-12-09T03:25:45Z | 41.3 min |
| `48215469760` | Validar render local de prova | windows-latest · render real | 2026-12-09T02:44:25Z | 2026-12-09T03:43:58Z | 59.5 min |

## 2. Pós-merge na `main`

Medido após o merge: **nenhum workflow disparou** para o commit `b8156c7b9e8b` — os workflows de HyperFrames e de render real são acionados por `pull_request`/`workflow_dispatch`, não por push em `main`. Isso é consistente com o histórico das merges anteriores (#56, #57).

## 3. Prova de recuperação em clone limpo (independente do checkout original)

Clone: `<RAIZ>/.workspace/clones/recuperacao-w` (HEAD `6568f5fe…`, `git status` limpo em `tools/video_studio.py`).

### Etapa 1 — antes de instalar dependências e builds

| Métrica | Valor |
| --- | --- |
| `python tools/run_tests.py --smoke --json` | total 461 · aprovados 453 · falhas 0 · erros 3 · pulados 5 · 99,96 s · `ok=false` · exit 1 |
| `python tools/video_studio.py --check --json` | `ready=false` |
| Itens que falharam | `platformBuild` (arquivos ausentes em `platform/dist/src/`), `ffmpeg` e `ffprobe` (não encontrados no PATH nem em `.workspace/tools/ffmpeg/`) |

### Etapa 2 — depois de `npm ci && npm run build` em `platform/` e `tools/studio/frontend/` e de FFmpeg no PATH

| Métrica | Valor |
| --- | --- |
| `python tools/run_tests.py --smoke --json` | total 461 · aprovados 458 · falhas 0 · erros 0 · pulados 3 · 107,149 s · `ok=true` · **exit 0** |
| `python tools/video_studio.py --check --json` | **`ready: true`** |
| Avisos residuais | Node 26.13.1 fora de `>=22 <25`; runtime HyperFrames ausente; nenhum FFmpeg portátil dentro do clone |

A diferença entre as etapas é **ambiente**, não código: os 3 erros da etapa 1 são `DeliveryError: ffmpeg nao encontrado no PATH`.

## 4. Verificação de manifestos nas branches de preservação

| Branch | Entradas | Conferidas | Ausentes | Divergências | Bytes lidos |
| --- | --- | --- | --- | --- | --- |
| `backup/pre-format-2026-12-08` | 2572 | 2173 | 0 | 399 | 54348944 |
| `backup/studio-restante-2026-12-08` | 6227 | 6227 | 0 | 0 | 72412188 |

As 399 divergências da primeira branch são **fim de linha**: 392 são reproduzíveis por checkout com `core.autocrlf=true` e 7 são arquivos com fim de linha misto, cujos originais estão no pacote externo (`originais-cr/`).

## 5. Verificação dos bundles Git do pacote

| Arquivo | Bytes | SHA-256 | `git bundle verify` | Refs |
| --- | --- | --- | --- | --- |
| `backup-complementar-2026-12-09.bundle` | 26431427 | `c87e0229a2d1e7cb46714308212650bfffad981f54a43a4e11b9df33c0138903` | rc=0 (ok) | 2 |
| `backup-pre-format-2026-12-08.bundle` | 117120269 | `982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96` | rc=0 (ok) | 175 |

O bundle complementar é **delta**: exige `6568f5fe…` e `09f1038a…`, presentes no bundle principal. Nenhum dos dois cobre commits posteriores a `eafbf7eb4e4f` — por isso a missão cria um segundo bundle complementar depois da publicação final.

## 6. O que não foi testado

- Não houve execução de testes sobre a `main` já mesclada (`b8156c7b…`): o diff é exclusivamente documental (9 arquivos em `docs/`).
- A restauração dos dados do Video Studio foi provada por conferência de manifesto na branch, não por nova execução do Studio sobre os dados restaurados.
- O pacote externo **não** foi recuperado do GitHub, porque não está no GitHub.
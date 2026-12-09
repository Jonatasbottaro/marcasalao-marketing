# 10 — Verificação de recuperação (MKT-BACKUP-01)

Data da medição: 09/12/2026. A recuperação foi provada em um **clone limpo independente**
do checkout original, criado dentro de `.workspace/clones/`. O checkout principal não foi
usado como prova.

## 1. Ambiente do clone de prova

- Clone: `.workspace/clones/recuperacao-w`
- Branch: `main`, HEAD `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27`
- `origin/main` no clone: `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (idêntico)
- `git status --short -- tools/video_studio.py`: vazio (clone limpo)
- Estação: Windows 10.0.26200 x64, Python 3.15.2, Node v26.13.1

## 2. Refs recuperadas do remoto

Medido por `git ls-remote --heads origin` em 09/12/2026 (`25-REFS-REMOTAS.json`):
**84 refs remotas**.

Refs relevantes para a restauração, todas presentes no clone:

| Ref | SHA |
|---|---|
| `main` | `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` |
| `docs/restauracao-pos-formatacao-2026-12-08` | `eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0` |
| `backup/pre-format-2026-12-08` | `09f1038a1fbe01d1270f44085353453505d7f1b0` |
| `backup/studio-restante-2026-12-08` | `4061ba6f66aee505de50ebc40fd778f75b941c09` |
| `backup/qoder-continuity-2026-12-08` | `fef4875294b417f6e8fc98bf0680fd2cf1d665ec` |
| `feat/hf-first-01-studio-functional` | `f60a960f6514ce345132a127273b58198522c629` |
| `feat/r42-presets-comerciais` | `1b2cdbef314bd4ec1b4a3ef93ff1e293a2f6a95d` |

As **14** branches `backup/*` estão presentes no clone (correção: o checkpoint informava 12;
uma medição intermediária deste relatório registrou 13, antes da publicação de
`backup/studio-restante-2026-12-08`; a contagem vigente, medida no clone e em
`git ls-remote --heads origin` em 09/12/2026, é **14**).

## 3. Conteúdo recuperado, conferido por manifesto

| Branch | Entradas no manifesto | Conferidas com sucesso | Ausentes | Divergências | Bytes lidos |
|---|---|---|---|---|---|
| `backup/pre-format-2026-12-08` | 2.572 | 2.173 | 0 | 399 | 54.348.944 |
| `backup/studio-restante-2026-12-08` | 6.227 | 6.227 | 0 | 0 | 72.412.188 |

Método: os blobs foram lidos do clone com `git cat-file --batch` e comparados por SHA-256 e
tamanho contra o `MANIFESTO.sha256` da própria branch. Evidências:
`07-VERIFICACAO-MANIFESTO-CLONE.json` e `16-VERIFICACAO-STUDIO-RESTANTE.json`.

## 4. As 399 divergências da branch de preservação

Todas as 399 são diferença de fim de linha, não de conteúdo:

- **392** são normalização CRLF→LF puro, reproduzível por checkout. Provado em
  `11-PROVA-CHECKOUT-CRLF.json`: após `git worktree add` no clone,
  **392 de 399** arquivos voltaram a ser byte-exatos.
- **7** são arquivos com fim de linha misto. O conteúdo é idêntico depois de remover CR
  (`identicoSemCR: true` nos 7). O checkout produz CRLF uniforme e não reproduz o byte
  original.

Esses 7 originais estão no pacote externo, em `originais-cr/`, com manifesto próprio.

## 5. Receita de restauração executada de fato

A receita do manual foi executada no clone, em duas etapas:

**Etapa 1 — estado cru do clone** (`prova-w/`, 02:09:58Z):

- `python tools/run_tests.py --smoke --json`: total 461, aprovados 453, falhas 0,
  **erros 3**, ignorados 5, `ok: false`, exit 1, 99,96 s.
- `python tools/video_studio.py --check --json`: `ready: false` — faltavam build da
  platform, FFmpeg e FFprobe.
- Os 3 erros eram `DeliveryError: ffmpeg nao encontrado no PATH`, isto é, lacuna de
  ambiente do clone, não defeito do repositório.

**Etapa 2 — após a receita** (`prova-x/`):

- `cd platform && npm ci && npm run build` → build da platform disponível.
- `cd tools/studio/frontend && npm ci && npm run build` → frontend compilado.
- FFmpeg portátil da estação exposto no `PATH`.
- `python tools/video_studio.py --check --json` → **`ready: true`**, todos os itens OK
  (python, node, platformBuild, ffmpeg, ffprobe).
- `python tools/run_tests.py --smoke --json` → **total 461, aprovados 458, falhas 0,
  erros 0, ignorados 3, `ok: true`, exit 0**, 107,15 s, 30 módulos.

Avisos residuais do `--check` (não bloqueiam): Node 26.13.1 fora do intervalo declarado em
`orchestration/temporal/package.json` e `platform/package.json` (`>=22 <25`); runtime
HyperFrames ausente em `renderers/hyperframes/`; nenhum FFmpeg portátil dentro do próprio
clone (foi usado o da estação).

## 6. Bundles

| Bundle | Bytes | SHA-256 | Verificação |
|---|---|---|---|
| `backup-pre-format-2026-12-08.bundle` | 117.120.269 | `982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96` | `git bundle verify` ok; 175 refs; histórico completo |
| `backup-complementar-2026-12-09.bundle` | 26.431.427 | — | `git bundle verify` ok; 2 refs; exige 2 refs base |

O bundle complementar carrega `eafbf7eb4e4f…` e `4061ba6f66ae…` e depende de
`6568f5fea6ce…` e `09f1038a1fbe…`, presentes no bundle principal.

## 7. Requisitos de restauração confirmados por medição

1. **`core.longpaths=true` é obrigatório no Windows.** Sem ele o checkout falha com
   `Filename too long` em pelo menos dois arquivos do repositório. Provado durante a
   criação de worktree no clone.
2. **`core.autocrlf=true`** reproduz 392 dos 399 arquivos divergentes; os 7 restantes exigem
   os originais do pacote externo.
3. **FFmpeg e build da platform** são pré-requisitos para `ready: true` e para os 3 testes
   que falharam na etapa 1.
4. O clone precisa de `git fetch origin '+refs/heads/*:refs/remotes/origin/*'` para trazer
   as branches de preservação.

## 8. O que esta prova não cobre

- O material do pacote externo (entregas de campanha, logs, mídias) **não** foi recuperado
  do remoto, porque não está no remoto. Ele depende do pacote e de uma cópia externa.
- A restauração dos dados do Studio para dentro de `.workspace/studio/` foi provada por
  conferência de manifesto na branch, não por uma nova execução do Video Studio sobre os
  dados restaurados.
- O clone de prova usa o FFmpeg da estação; em uma estação nova, o FFmpeg portátil precisa
  ser reinstalado por `python tools/bootstrap_ffmpeg.py` ou download autorizado.

## 9. Reverificação após o merge da PR #61 (09/12/2026, pós-03:50Z)

O clone de prova foi atualizado com `git fetch origin` e medido novamente, sem alterar a
árvore de trabalho do clone (nenhum `checkout` foi executado):

| Item | Valor medido no clone | Valor no remoto (`git ls-remote`) |
|---|---|---|
| `origin/main` | `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` | `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` |
| Árvore de `origin/main` | `6e37d8be4cc162405139d7e6d96ea4ae8ea3bdc0` | idêntica à da head da PR #61 |
| Branches `backup/*` | 14 | 14 |
| `docs/restauracao-pos-formatacao-2026-12-08` | `eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0` | idêntica |

Documentos exigidos pela missão, conferidos como blob em `origin/main` do clone:

- `docs/INICIO-AQUI.md` — presente
- `docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md` — presente
- `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` — presente
- `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` — presente

A prova de recuperação continua válida para a `main` vigente: o merge da PR #61 alterou
apenas 9 arquivos de documentação (3 novos, 6 modificados), sem tocar em código, em
`tools/` ou em `platform/`, de modo que as medições de manifesto, de CRLF e de smoke
permanecem aplicáveis. O que muda para a restauração é a `main` de referência
(`b8156c7b…` no lugar de `6568f5fe…`) e a necessidade de um bundle complementar que
cubra o intervalo `6568f5fe…..b8156c7b…` e os commits posteriores a `eafbf7eb…`.

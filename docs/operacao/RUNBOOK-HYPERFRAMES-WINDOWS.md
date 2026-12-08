# Execução do HyperFrames e Video Studio em Windows — procedimento validado

- **Base verificada:** branch `docs/i016f-fechamento-homologacao`, criada sobre `origin/main`
  `f8f12093a49cd02a463b8c8500ceb77bb446ed74` (merge da PR #55), em 05/12/2026.
- **Origem da validação:** homologações I-015 (04/12), I-016 (04/12) e investigação
  complementar I-016 D2 (05/12), consolidadas pela missão I-016F. Relatório canônico:
  [../auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md](../auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md).
- **Escopo:** estação Windows com sessão de desktop interativa. Contextos não interativos
  (serviço, executor de tarefas de IDE sem desktop) **não estão homologados** — ver §8.
- Todos os comandos partem da raiz do checkout da estação
  (`<RAIZ>` = `git rev-parse --show-toplevel`). Nenhum caminho absoluto de máquina é
  pressuposto. Regras de armazenamento e portabilidade: [AGENTS.md](../../AGENTS.md).
- Este runbook complementa, sem substituir, o
  [runbook operacional do motor (HF-001)](../migracao-hyperframes/RUNBOOK-OPERACIONAL.md)
  (regra dos wrappers, ciclo de produção, fila) e o
  [guia do painel](../guia-painel-video-studio.md) (setup de estação nova, uso diário).

## 1. Pré-requisitos (versões efetivamente verificadas)

Versões medidas nas rodadas I-015/I-016/D2/I-016F nesta estação Windows 11 (build 26200).
Compatibilidade **não** é generalizada para versões não testadas; as faixas suportadas são
as declaradas nos `package.json` e nos workflows de CI.

| Componente | Versão verificada | Faixa/observação |
| --- | --- | --- |
| Windows | 11, build 26200, sessão Console interativa | Contexto não interativo não homologado (§8) |
| Python | 3.13.15 (vendor do harness) | Piso 3.12 (mesmo do CI); `--check` reprova abaixo |
| Node.js / npm | v24.20.0 / 11.19.0 (I-015); v24.22.1 (I-016F) | `engines`: `>=22 <25` (platform/temporal), `>=22.12.0 <25.0.0` (frontend), `>=22` (runtime HyperFrames); CI usa 22 e matriz 22/24 |
| FFmpeg / FFprobe | 9.1-essentials (gyan.dev), portáteis em `<RAIZ>/.workspace/tools/ffmpeg/` | Resolvidos também a partir da raiz principal quando se opera em worktree |
| Git Bash (MSYS2) | `bash.exe` 5.2.37, MINGW64, portátil em `<RAIZ>/.workspace/tools/gitbash/` | Exigido pelo adaptador (`hf-adapter.sh`); apontar via variável `BASH` (§2) |
| Chrome | Completo 158.0.8127.108, instalado na estação | Resolvido via `HYPERFRAMES_BROWSER_PATH` (bloco versionado no `env.sh`); Chrome pinado do Puppeteer é alternativa (`hf.sh browser ensure`) |
| HyperFrames | 0.9.103 (+ `@producer` 0.9.103), pins exatos em `renderers/hyperframes/package.json` | Upgrade é decisão deliberada (MKT-VIDEO-003); não alterar nesta rotina |

Observação de ambiente (I-015): o npm 11.19 desta estação não executa `postinstall` de
`esbuild`/`puppeteer`; o download do Chrome pinado pode não ocorrer no `npm ci`. O caminho
validado na D2 usou o **Chrome completo da estação** via `HYPERFRAMES_BROWSER_PATH`, sem
depender do cache do Puppeteer.

## 2. Preparação e verificação do ambiente

Sequência completa de estação nova: [guia do painel](../guia-painel-video-studio.md)
("Runbook de ambiente"). Resumo do que a homologação exercitou:

```bash
# 1. build da platform (gera platform/dist/, não versionado)
cd platform && npm ci && npm run build && cd ..

# 2. FFmpeg/FFprobe portáteis (se ausentes)
python tools/bootstrap_ffmpeg.py

# 3. runtime HyperFrames (node_modules não é versionado; cada checkout precisa do seu)
cd renderers/hyperframes && npm ci && cd ../..

# 4. bash portátil: apontar a variável BASH para o processo da tarefa (nunca permanentemente)
export BASH="<RAIZ>/.workspace/tools/gitbash/bin/bash.exe"

# 5. diagnóstico oficial — ready:true exige todos os items, inclusive bash
python tools/video_studio.py --check --json
```

Resultado esperado do passo 5 com o runtime instalado e `BASH` definido: `ready: true`,
items `python`, `node`, `platformBuild`, `ffmpeg`, `ffprobe`, `bash`. Sem bash, o resultado
é `ready: false` com resumo "Ambiente incompleto: faltam Git Bash (motor HyperFrames)." —
a incompletude aparece **antes** da fila (correção D4 da I-016), não no job.

> **Medição de 08/12/2026 (HF-FIRST-01) nesta estação:** dois fatores independentes
> reproduzem o aborto do Chrome (`0x80000003`) mesmo em sessão interativa Console:
> (1) **Node v22.23.5** de `.workspace/tools/node22` no `PATH` do processo que sobe o
> servidor e (2) o **bash portátil** `.workspace/tools/gitbash/bin/bash.exe` definido em
> `BASH`. A configuração que passou no `hyperframes check --no-cache` e no render foi
> Node do sistema **v26.13.1** com `BASH` **não definido** (o resolvedor cai no Git Bash do
> harness). Isso não invalida o caminho portátil em outras estações: é evidência desta
> estação, medida com `--no-cache` — resultado em cache não exercita o Chrome.

Notas:

- `--check` valida ambiente local; não comprova render completo (para isso existe a faixa
  `--render` e o procedimento de produção abaixo). Leia as `advisories` mesmo com `ready: true`.
- O Git Bash portátil vive em `.workspace/` (local por desenho, não versionado): cada
  estação precisa do seu. Sem ele no `PATH` nem em `BASH`, o adaptador falha com causa
  explícita (`ENV_MISSING_BASH` / `InputFileError`), nunca com erro opaco (correção C1/D4).
- Em worktree, o runtime HyperFrames precisa ser instalado **na worktree**; FFmpeg é
  resolvido também da raiz principal.

## 3. Sessão interativa (regra operacional validada)

**Iniciar o servidor Video Studio em uma sessão de desktop interativa normal** — terminal
aberto pelo usuário na sessão Console (verificável com `quser`: sessão `Console`, estado
`Ativo`). Este é o caminho comprovado na D2: o render completou com sandbox ativo e nenhum
ajuste de código.

As quatro tentativas anteriores falharam na inicialização do Chrome quando o servidor foi
iniciado em contexto não interativo (executor de tarefas de IDE). O mecanismo exato não foi
comprovado; o fator diferenciante observado foi o contexto de execução do processo servidor.
Por isso:

- **Não** depender de processo de IDE ou executor em contexto não interativo para render
  HyperFrames enquanto esse contexto não tiver evidência própria.
- **Nunca** desativar o sandbox do Chrome como contorno (`HYPERFRAMES_CHROME_SANDBOX=0`,
  `--no-sandbox`): o caminho validado funciona com sandbox ligado; o fallback sem sandbox
  do runtime só se aplica a Linux.

## 4. Inicialização do servidor (comandos reais da rodada validada)

Na sessão interativa, a partir da raiz do checkout (ou da worktree de trabalho):

```bash
export BASH="<RAIZ>/.workspace/tools/gitbash/bin/bash.exe"   # se não estiver no PATH
python tools/video_studio.py --port 8793 --root .
```

- A porta é livre escolha; a D2 usou `8793` (o guia diário usa `8765` com `--prepare`).
- O painel abre em `http://127.0.0.1:8793/`. Tudo local; nada é publicado.
- O `env.sh` do runtime é re-sourced pelo wrapper a **cada** execução do adaptador: o
  ambiente do render é determinístico e não depende do shell que subiu o servidor.
- Conferir no log do servidor que o processo pertence à sessão interativa (a D2 confirmou
  SessionId=1, Console, Ativo).

## 5. Produção (fluxo exercitado ponta a ponta)

Pelo painel (caminho diário, ver [guia](../guia-painel-video-studio.md)):

1. Abrir o Studio e usar **Reabrir** no trabalho (na homologação: `demo-marca-salao`,
   fixture de demonstração — não é campanha aprovada).
2. Conferir o cabeçalho "Conta" e o selo do motor: devem refletir o **trabalho aberto**
   (correção D3), não o tenant do seletor.
3. Na peça de vídeo, confirmar motor `hyperframes`, perfil (na homologação:
   `instagram-reels-video`) e **"Vídeo limpo (sem legendas/SRT)"** marcado
   (`captionsMode: clean`, MKT-VIDEO-002).
4. Disparar a exportação (ou enfileirar pela fila, com pré-voo `ready: true`).
5. Acompanhar o job pelo painel até `completed`. Por API, o status é
   `GET /api/export/status?job=<jobId>`; a conclusão traz `overallStatus` e os caminhos
   de entrega.
6. Revisar as entregas na aba **Revisão & Entrega** e no diretório do trabalho (§6).

Por API (caminho usado na D2 para o render único autorizado):

```bash
# POST /api/export exige o header Origin do próprio painel (sem ele: 403)
curl -s -X POST http://127.0.0.1:8793/api/export \
  -H "Content-Type: application/json" \
  -H "Origin: http://127.0.0.1:8793" \
  -d '{"workId":"demo-marca-salao","profile":"instagram-reels-video","kind":"video","captionsMode":"clean"}'
# resposta: {"ok":true,"jobId":"<id>"}  → acompanhar:
curl -s "http://127.0.0.1:8793/api/export/status?job=<id>"
```

Referência medida (D2, composição demo de 3 cenas / 14 s): job `e9dbea10e478`,
`completed` em ~40 s, returncode 0. Composições maiores não foram medidas nesta
homologação; não extrapolar o tempo.

## 6. Validação da entrega (obrigatória)

Entregas em `.workspace/studio/works/<trabalho>/deliveries/video/<perfil>/`
(dentro do checkout que executou o servidor). Conferir:

Os arquivos têm prefixo do `packageId` registrado no manifesto (padrão verificado na D2:
`<packageId>-primary-output.mp4` e `<packageId>-narration-script.txt`); usar os nomes que
o `delivery-manifest.json` / `index.json` da entrega registrarem.

```bash
# MP4: codec, geometria, FPS, duração e AUSÊNCIA de áudio
.workspace/tools/ffmpeg/ffprobe -v error -show_format -show_streams \
  .workspace/studio/works/<trabalho>/deliveries/video/<perfil>/<packageId>-primary-output.mp4

# integridade: sha256 do arquivo deve bater com o delivery-manifest.json
python -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" \
  .workspace/studio/works/<trabalho>/deliveries/video/<perfil>/<packageId>-primary-output.mp4
```

Aceite (referência real da D2, reconfirmada pela I-016F em 05/12):

| Item | Valor medido |
| --- | --- |
| Codec / geometria / FPS | h264, 1080×1920, 30/1, yuv420p |
| Duração | 14.000000 s (3 cenas: 0–4 / 4–10 / 10–14 s) |
| Faixas | **1 vídeo / 0 áudio** (VIDEO CLEAN, MKT-VIDEO-002) |
| MP4 | 437.908 bytes, sha256 `52806609b3870375a577a16c37b18097a40a9b0fb697bd8599149469331a5090` |
| Narração TXT | 408 bytes, pt-BR, por cena/tempo, sha256 `ff7fc2d654427e37319281e095c9dc1da3c71f49784505d3ca84e6773a8e8f0d`; áudio **não** gerado (etapa externa do titular) |
| Manifesto | `delivery-manifest.json`, schemaVersion 1, adapter hyperframes 0.9.103, sha256 dos artefatos e ffprobe embutido |
| Check do motor | relatório em `artifacts/checks/`: `ok=true`, `browserSkipped=false`, sub-checks lint/runtime/layout/motion/contrast/craft/audio `ok=true` |
| Studio | `GET /api/works/open` → `deliveries.video.index.overallStatus=completed`, `completedCount=1` |

SRT não é produzido no modo `clean` (decisão MKT-VIDEO-002); narração vai como TXT
separado.

**A entrega validada é prova técnica.** Aprovação editorial, de marca e comercial é
decisão humana separada; nenhum check verde a substitui.

## 7. Diagnóstico de falhas

| Sintoma | Camada | Primeiro passo |
| --- | --- | --- |
| `ENV_MISSING_BASH`, "faltam Git Bash", `InputFileError` citando bash | **Bash** (ambiente) | Definir `BASH` para o bash portátil (§2) ou registrá-lo no PATH do processo; repetir `--check --json`. Não é falha de navegador |
| `--check` `ready:false` com item `bash` reprovado | **Bash** (ambiente) | Idem; a readiness honesta (D4) bloqueia antes da fila |
| `Protocol error (Target.setDiscoverTargets): Target closed` + `Chrome exited with code 2147483651` | **Chrome** (startup) | `2147483651 = 0x80000003 = STATUS_BREAKPOINT`: aborto muito cedo, antes de criar o perfil (perfis residuais contêm só `Crashpad/`). Verificar se o servidor foi iniciado em sessão desktop interativa (§3); reiniciar o servidor em sessão interativa e repetir **uma** tentativa |
| Check falha intermitente na mesma estação | **Chrome** (contexto) | Consistente com contextos alternados de lançamento do processo servidor (D2 observou 2 checks ok entre falhas). Conferir `quser`/SessionId do processo que subiu o servidor |
| `HF_CHECK_FAILED` (adapter exit 4) | Check do motor | Ler o relatório em `artifacts/checks/<uuid>.json` do trabalho; o erro do browser aparece lá. Não reprocessar em FFmpeg por conta própria (MKT-VIDEO-003: fallback é decisão humana) |
| `HF_CHECK_FAILED` com `Target closed` + `2147483651` **reprodutível** (não intermitente) | **Node/Bash do processo servidor** | Medido em 08/12/2026: Node v22.23.5 (`.workspace/tools/node22`) e/ou bash portátil (`.workspace/tools/gitbash`) no processo que sobe o servidor. Subir o servidor com o Node do sistema e sem `BASH`; repetir **uma** tentativa com `check --no-cache` |
| FFmpeg/FFprobe não encontrados | Ambiente | `python tools/bootstrap_ffmpeg.py`; em worktree, a raiz principal também é consultada |

Regras de diagnóstico:

- **Nunca desativar o sandbox** para "fazer passar": o caminho homologado usa sandbox
  ativo, e desativá-lo mascararia a causa real.
- **Resultado de `hyperframes check` em cache não prova nada sobre o Chrome.** A ferramenta
  responde "Nothing changed since the pass at …; Run with --no-cache"; ao investigar
  falha de navegador, repetir sempre com `--no-cache`, senão a tentativa "passa" sem
  lançar o Chrome (observado em 08/12/2026).
- Distinguir falha de bash (ambiente, antes do job) de falha de navegador (dentro do
  check/render). Os logs do job e os relatórios de check separam as duas camadas.
- Se a falha de Chrome recorrer em sessão interativa: preservar os relatórios de check,
  dumps Crashpad e o log do servidor; instrumentar SessionId/window station/desktop do
  processo servidor e do Chrome filho (mecanismo oficial, sem credenciais). Análise dos
  6 dumps preservados da D2 é pendência opcional registrada no relatório final.
- Não repetir múltiplos renders equivalentes às cegas: uma tentativa por hipótese, com
  evidência preservada entre elas.

## 8. Limitações conhecidas

1. **Contextos não interativos não homologados.** O mecanismo exato do aborto do Chrome
   no contexto anterior (window station/desktop não interativo, Job object com restrições
   de UI ou token restrito herdado do executor) permanece **hipótese**, não causa-raiz
   comprovada. Serviço/executor sem desktop exige evidência própria antes de uso.
2. **Uma estação, uma composição.** A validação cobre Windows 11 build 26200, Chrome
   158.0.8127.108, HyperFrames 0.9.103 e a composição demo de 14 s. Outras versões,
   composições longas e outras máquinas precisam de revalidação por este procedimento.
3. **Sessão interativa é caminho validado, não garantia universal.** Falhas intermitentes
   de Chrome podem recorrer; o diagnóstico da §7 é o ponto de partida.
4. **Evidências locais.** Logs, checks, dumps e entregas citados vivem em `.workspace/`
   da estação que os produziu e **não sincronizam por Git**. O que viaja entre estações é
   este runbook e o relatório final versionados.
5. **Patch temporário do env.sh (worktree i015).** A auditoria da I-016F classificou o
   patch de conversão MSYS→Windows como **redundante** no caminho de produção (o MSYS2
   converte TEMP/TMP/TMPDIR automaticamente ao spawnar o node nativo; teste de regressão
   `EnvShNativeTempTest`). Ele permanece sem commit na worktree i015, preservado; não é
   pré-requisito deste procedimento.
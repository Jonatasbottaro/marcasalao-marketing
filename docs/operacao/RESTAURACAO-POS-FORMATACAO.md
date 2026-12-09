# Restauração pós-formatação — guia de reconstrução da estação

- Documento criado na missão **MKT-BACKUP-01** (Etapa X do PROMPT MASTER).
- Medido em `2026-12-09T02:11Z`–`02:26Z` (UTC) sobre um clone limpo do remoto. Cada número abaixo
  veio de um comando executado nesta sessão; onde o texto é inferência, está rotulado.
- `<RAIZ>` significa o resultado de `git rev-parse --show-toplevel` no checkout principal **da
  estação que restaura** (regra de portabilidade em `AGENTS.md`). Nenhum caminho absoluto de
  máquina aparece aqui de propósito: o guia vale em qualquer estação.
- Este arquivo está versionado na `main` (integrado pela PR #61 em 09/12/2026); a branch de
  origem `docs/restauracao-pos-formatacao-2026-12-08` permanece publicada.

## 0. O que este guia restaura, e o que ele não restaura

| Camada | Recuperação | Meios |
| --- | --- | --- |
| Código-fonte, testes, composições, documentação | **Integral pelo Git** | clone + refs de preservação |
| Mídias e entregas versionadas (`02-reels-shorts/`, `preservacao/2026-12-08/…`) | **Integral pelo Git** | clone + `MANIFESTO.sha256` |
| Trabalhos locais do Video Studio | **Pelo branch de pré-formato** (cópia versionada) ou por ZIP nativo | `tools/studio_work_backup.py restore` |
| Ambiente (Node, Python, FFmpeg, HyperFrames, `node_modules`, `platform/dist`) | **Reexecução dos comandos** deste guia | itens 8–16 |
| Logs brutos (`*.log`, `*.err`, `*.dmp`), `tmp/`, `tools/` portátil, clone `salao02` | **NÃO recuperáveis pelo Git** | ver item “Pendência externa” |

A última linha é a única perda real: ela está classificada
`PENDENTE DE BACKUP EXTERNO`. A triagem completa — o que foi versionado, o que é rebaixável e o que
é descartável com prova — está em `preservacao/2026-12-08/logs/pre-format-backup/` no branch
`backup/pre-format-2026-12-08`.

## 1. URL oficial do repositório

```text
https://github.com/Jonatasbottaro/marcasalao-marketing.git
```

Medido por `git remote -v` no clone limpo. O produto correspondente é `https://marcasalao.com.br`
(`AGENTS.md`, padrão de 19/10/2026); a outra marca do repositório é
`https://multitrackhub.com.br`.

## 2. Branch principal

`main`. Ponta no momento da captura: `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27`
(verificado por `git ls-remote`, não pela mensagem de um comando local). A ponta da `main`
na data desta publicação é `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61,
09/12/2026), que acrescenta a este guia 9 arquivos de documentação e nenhum código; a
consolidação documental da PR #62 é publicada em seguida. A ponta vigente deve sempre ser
lida por `git ls-remote origin refs/heads/main`.

## 3. Branches de desenvolvimento relevantes no remoto

Não-main vivas em `origin` (amostra; contagem completa em
`preservacao/2026-12-08/logs/pre-format-backup/01-INVENTARIO-GIT.md` §3 do branch de pré-formato):

| Ref | Ponta | Por que importa |
| --- | --- | --- |
| `feat/hf-first-01-studio-functional` | `f60a960f` | HF-FIRST-01: os 3 documentos (`docs/INICIO-AQUI.md`, `docs/decisoes/MKT-VIDEO-004…`, `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md`) já estão na `main` com blob idêntico (PR #61); `platform/src/preset-media-verify.ts` e os demais arquivos exclusivos medidos contra a `main` de 09/12 **não** estão |
| `feat/r42-presets-comerciais` | `1b2cdbe` | fila R4.2 (Fases A–M, T-063 concluído) |
| `codex/n003-operational-readiness` | `6401bf3` | base da PR #40/#41 |
| `codex/i015-homologacao-operacional` | `cdd8663` | homologação operacional |
| `codex/i005-queue-liveness` | `07b9462` | I-22 / vivacidade da fila |
| `codex/hf006-*`, `codex/hyperframes-*` | várias | trilhas HyperFrames |

## 4. Branches de preservação (14 refs)

Todas existem no remoto e foram **confirmadas por `git ls-remote`**:

```text
backup/hf004-dirty-2026-12-08          10a905d
backup/i001-pr40-dirty-2026-12-08      8e49eec
backup/i006-rec41-2026-12-08           0899ac7
backup/i041-index-2026-12-08           faa5732
backup/main-dirty-2026-12-08           3e07a26
backup/n003-dirty-2026-12-08           73ee588
backup/n003-head-2026-12-08            66ce21b
backup/orphan-i008-2026-12-08          f325ab1
backup/orphan-i009-2026-12-08          84256f1
backup/pre-format-2026-12-08           09f1038   ← 2.572 arquivos de evidência + objetos dangling + manifesto
backup/qoder-continuity-2026-12-08     fef4875   ← driver de continuidade + schemas + testes + runbook
backup/r42-dirty-2026-12-08            635467f
backup/sim-i006-compat-2026-12-08      7c07539
backup/studio-restante-2026-12-08      4061ba6   ← 6.227 arquivos de dados do Video Studio + manifestos
```

## 5. SHAs e hashes de referência

| Artefato | Valor |
| --- | --- |
| `origin/main` | `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` |
| `backup/pre-format-2026-12-08` | `09f1038a1fbe01d1270f44085353453505d7f1b0` |
| `MANIFESTO.sha256` (branch de pré-formato) | 2.572 entradas, 54.453.591 B (somado por comando nesta rodada) |
| Árvore `preservacao/2026-12-08/` no Git | 2.573 caminhos, 54.671.691 B (`git ls-tree -r -l`) — a diferença é o próprio `MANIFESTO.sha256` |
| `git fsck --connectivity-only --dangling` (08/12/2026) | rc **0** · 0 links quebrados · 0 objetos faltando · 71 dangling · 0 erros |
| Bundle local `backup-pre-format-2026-12-08.bundle` | 117.120.269 B · sha256 `982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96` · 175 refs · `git bundle verify` = ok · histórico completo · sha1 |

> **Reconciliação de contagens.** O cabeçalho de `preservacao/2026-12-08/EXCLUIDOS.md` diz
> "2.551 arquivos / 53.649.056 B": foi medido na origem **antes** das últimas inclusões da
> rodada. Os números canônicos desta preservação são os do `MANIFESTO.sha256` (2.572) e os da
> árvore commitada (2.573 caminhos). O branch já publicado não foi reescrito para corrigir o
> texto histórico; a correção vive aqui.

O bundle mora em `<RAIZ>/.workspace/archives/pre-format-2026-12-08/bundle/` — **neste computador**.
Ele é camada complementar ao remoto, não substituto: formatar a máquina o destrói. Ver
§“Pendência externa”.

## 6. Comando de clone

```bash
git clone https://github.com/Jonatasbottaro/marcasalao-marketing.git
cd marcasalao-marketing            # este diretório é o <RAIZ> da nova estação
```

Em Windows com caminhos longos, se a checagem de arquivos falhar com `Filename too long`:

```bash
git -c core.longpaths=true status
```

`core.longpaths` é configuração de estação: **não** a grave no repositório.

## 7. Ordem de leitura da documentação

1. `AGENTS.md` — regras permanentes (raiz, VIDEO CLEAN, identidades, chamadas por rede).
2. `docs/README.md` — índice central de toda a documentação.
3. `docs/contexto/README.md` → `ESTADO-ATUAL.md` → `PROXIMOS-PASSOS.md` → `HANDOFF.md`.
4. `docs/governanca/DOCUMENTACAO.md` e `MAPA-DOCUMENTAL.md` — fontes canônicas.
5. `docs/governanca/CI-E-PRS.md` — gates locais, CI e padrão de PRs.
6. `WORKFLOW.md` — fluxo de produção de campanha.
7. `docs/decisoes/MKT-VIDEO-002…` (VIDEO CLEAN), `MKT-VIDEO-003…` (HyperFrames motor principal),
   `MKT-BRAND-001…` (identidades).
8. `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` e este documento.
9. `preservacao/2026-12-08/` no branch `backup/pre-format-2026-12-08` — evidências da missão de
   backup (inventários, manifestos, dangling, blobs, pacotes R4.1).

## 8. Instalação das dependências

Não há `requirements.txt` nem `pyproject.toml` na raiz: **as ferramentas Python usam apenas a
biblioteca padrão** e os testes rodam com `unittest` (`tools/run_tests.py` importa `unittest`, não
pytest — conferido no código). Portanto não existe passo `pip install` obrigatório para o núcleo.

```bash
# 8.1 platform (TypeScript)
cd platform && npm ci && npm run build && cd ..

# 8.2 frontend do Video Studio
cd tools/studio/frontend && npm ci && npm run build && cd ../../..

# 8.3 runtime HyperFrames (fixado no repositório)
cd renderers/hyperframes && npm install && cd ../..

# 8.4 FFmpeg portátil dentro da raiz
python tools/bootstrap_ffmpeg.py
```

Medido num clone limpo: `npm ci` + `npm run build` da platform levou ~11 s e produziu 145 módulos
em `platform/dist/src/`; o frontend levou ~16 s e produziu `tools/studio/frontend/dist/assets/`.

Alguns fluxos específicos pedem pacotes extras — por exemplo o CI de frontend instala
`playwright` (`python -m pip install --no-cache-dir playwright`). Instale sob demanda, nunca
globalmente.

## 9. Versões suportadas

| Componente | Declarado no repositório | CI | Estação de origem da captura |
| --- | --- | --- | --- |
| Python | piso 3.12 (`video_studio.py --check`: “piso 3.12, o mesmo do CI”) | 3.12 | 3.15.2 |
| Node | `>=22 <25` em `platform`, `tools/studio/frontend`, `orchestration/temporal`; `>=22` em `renderers/hyperframes` | 22 e 24 | 26.13.1 (**fora do `engines`**, ver aviso medido no item 21) |
| npm | — | — | 11.20.0 |

Recomendação operacional: instale Node 22 ou 24 na estação nova. A estação de origem funcionou com
Node 26, mas o `--check` assinala a divergência como aviso, e o CI nunca exercita essa versão.

## 10. Configuração do Python

- `python` no PATH ≥ 3.12.
- Sem ambiente virtual obrigatório; onde existir um venv portátil, mantenha-o em
  `<RAIZ>/.workspace/tools/`.
- Aponte os temporários do processo para dentro da raiz antes de rodar render ou navegador:
  `TEMP`, `TMP`, `TMPDIR` = `<RAIZ>/.workspace/tmp/<tarefa>`.

## 11. Configuração do Node

- Node 22 LTS (ou 24) + npm compatível.
- Cada pacote tem o próprio `package-lock.json`; a instalação reprodutível é `npm ci`
  (`platform-validation.yml` usa exatamente `npm ci`).

## 12. Configuração do Git Bash

- Git para Windows com Bash; `git worktree`, `git bundle` e `git fsck` disponíveis.
- `git config --global core.longpaths true` **só se** a estação apresentar `Filename too long`
  (config global é da estação, não do projeto).
- `core.autocrlf=true` gera avisos `LF will be replaced by CRLF`; são esperados nesta estação e não
  indicam corrupção. Compare conteúdo por `git diff --ignore-cr-at-eol` quando necessário.
- Regra local obrigatória: `<RAIZ>/.git/info/exclude` deve conter a linha `.workspace/` (sem ela, a
  área auxiliar inteira aparece no `git status`). Essa regra é **local** — recrie-a na estação nova.
  Fonte canônica: `AGENTS.md` §“Git e portabilidade”.

## 13. Instalação do FFmpeg

```bash
python tools/bootstrap_ffmpeg.py
```

Coloca os binários em `<RAIZ>/.workspace/tools/ffmpeg/` (comportamento lido no código do
bootstrapper). Alternativa já usada nesta estação: expor um FFmpeg existente no `PATH` da sessão.

**Isto não é opcional para os testes.** Medido: na base limpa **sem** FFmpeg, o smoke devolve 3
erros de ambiente em `tools/tests/test_build_video.py`
(`build_video.DeliveryError: ffmpeg nao encontrado no PATH`); com o binário acessível, o mesmo
módulo fecha **13/13 OK**. O `--check` do Studio também reporta `ffmpeg`/`ffprobe` como itens.

## 14. Instalação do HyperFrames conforme a versão fixada

O motor é fixado no repositório, não flutuante — `renderers/hyperframes/package.json` declara:

```json
"hyperframes": "0.9.103",
"@hyperframes/producer": "0.9.103"
```

com `engines.node: ">=22"`, `renderers/hyperframes/hyperframes.lock.json` (hashes de assets) e
`package-lock.json` versionados. Procedimento:

```bash
cd renderers/hyperframes && npm install
bash scripts/hf.sh --help        # wrappers: scripts/hf.sh, scripts/hf-project.sh
```

Sem esse passo, o `--check` acusa o runtime ausente e manda rodar `npm install` em
`renderers/hyperframes` (medido). A política do motor está em
`docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md` e o runbook Windows em
`docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md`.

## 15. Build da platform

```bash
cd platform && npm ci && npm run build
```

`npm run build` executa `tsc -p tsconfig.json`. Scripts disponíveis: `clean`, `typecheck`, `test`,
`test:contracts`, `content:validate-project`, `content:validate-composition`, `content:profiles`,
`content:plan-output`, `content:validate-beat-plan`, `content:validate-pipeline`,
`content:validate-cases`, `content:build-execution-packages`, `content:simulate-execution`.

Sem `platform/dist/`, o Studio fica **inoperante**: o `--check` marca `platformBuild` como
pendência e o `--prepare` não resolve os CLIs de verificação.

## 16. Build do frontend

```bash
cd tools/studio/frontend && npm ci && npm run build
```

Scripts: `dev`, `build`, `preview`. Único `devDependency` declarado: `vite`. O `dist/` servido é o
que o Studio entrega no navegador; `test_studio_ui_sync` depende dele.

## 17. Variáveis de ambiente necessárias (nomes — nunca valores)

| Nome | Para quê |
| --- | --- |
| `STUDIO_CREDENTIAL_BACKEND` | seleciona o armazenamento de credenciais do Studio |
| `STUDIO_CREDENTIAL_STORE_PATH` | caminho do arquivo de credenciais (fica **fora** do Git) |
| `STUDIO_LLM_ENABLED` | liga/desliga chamadas de modelo |
| `STUDIO_LLM_ENDPOINT` | endpoint do provedor |
| `STUDIO_LLM_MODEL` | modelo escolhido |
| `STUDIO_LLM_TEMPERATURE` | parâmetro de geração |
| `STUDIO_LLM_TIMEOUT_SEC` | timeout |
| `STUDIO_MCP_PORT` | porta do MCP do Studio |
| `STUDIO_QUEUE_DB_PATH` | banco da fila de render |

Valores e credenciais **não** estão no repositório e não serão recuperáveis pela formatação:
`AGENTS.md` (§“Memória do projeto ai-memory”) manda manter credencial e MCP em configuração
privada por computador (`.codex/config.toml` local). Recrie-os na estação nova a partir do
gestor de credenciais do titular, nunca de um backup de código.

## 18. Instalação das skills

As skills são versionadas: `.agents/skills/**`, `.agents/plugins/egm/**` e o catálogo
`.agents/plugins/marketplace.json`; o pin está em `skills-lock.json` (confirmado em `origin/main`).
Verificação offline documentada em `AGENTS.md` §EGM:

```bash
python tools/verify_egm_install.py
```

Não reinstale hooks nem rode `setup`/`upgrade` genéricos de plugins ao restaurar — a regra do
projeto proíbe esse caminho para o perfil `central-marketing-marcasalao`.

## 19. Restauração dos trabalhos do Video Studio

Os trabalhos vivem em `<RAIZ>/.workspace/studio/works/` (fora do Git por desenho). Duas rotas:

**19.a — ZIP nativo (recomendado, verificado por hash).** O projeto tem ferramenta própria:

```bash
python tools/studio_work_backup.py backup  <work_id> <saida.zip>     # na estação de origem
python tools/studio_work_backup.py inspect [--workspace DIR] <saida.zip>
python tools/studio_work_backup.py restore [--workspace DIR] <saida.zip>
```

**19.b — cópia versionada da missão de backup.** Os arquivos de trabalho foram copiados para
`preservacao/2026-12-08/studio/` no branch `backup/pre-format-2026-12-08` e cobrem:

| Origem na estação | Arquivos | Bytes |
| --- | --- | --- |
| `.workspace/studio/` do checkout principal | 46 | 639.444 |
| worktree `n003` | 1.000 | 7.469.954 |
| worktree `hf01` | 32 | 1.086.189 |
| worktree `r42` | 3 | 58.188 |
| worktree `f00c` | 1 | 57.344 |

Para restaurar: `git checkout backup/pre-format-2026-12-08 -- preservacao/2026-12-08/studio` numa
área isolada, confera contra `MANIFESTO.sha256` (2.572 entradas) e copie para
`<RAIZ>/.workspace/studio/works/`. Depois valide:

```bash
python tools/workspace_doctor.py --check --json
```

Os ZIP de entrega R4.1 (MP4, manifestos, roteiro, comparativo) estão em
`preservacao/2026-12-08/entregas/` no mesmo branch.

## 20. Restauração de mídias

- Mídias canônicas de marca e exemplos: versionadas na `main`
  (`platform/examples/media/`, por exemplo `logo-compartilhado.png`).
- `renderers/hyperframes/hyperframes.lock.json` traz o hash sha256 de cada asset do motor; confira
  após a instalação com o verificador do próprio runtime (`scripts/hf.sh`) e com
  `tools/verify_media.py`.
- Pacotes de campanha entregues (`02-reels-shorts/…`) e as evidências de pré-formato
  (`preservacao/2026-12-08/archives/`, `…/entregas/`) estão versionados.
- **LFS não é usado**: `git lfs ls-files` = 0 ponteiros no clone limpo. Nada depende de servidor LFS.
- Áudios/vídeos brutos que só existiram em `<RAIZ>/.workspace/tmp/` (ex.: `tmp/hf001` 1,2 GB,
  `tmp/op22` 407 MB, `tmp/d1-render` 206 MB) **não** foram versionados: são intermediários de render
  de missões encerradas, reprodutíveis a partir das composições. Classificação:
  `DESCARTAVEL_COMPROVADO` (ver §4 de `04-INVENTARIO-WORKSPACE.md`).

## 21. Verificação do ambiente

```bash
python tools/video_studio.py --check --json
```

Resultado esperado: `ready: true`. Estado **medido** na base limpa, na sequência:

| Passo | Saída |
| --- | --- |
| clone puro | `ready: false` — “faltam Build da platform (TypeScript)” |
| + `npm ci`/`npm run build` da platform e do frontend, FFmpeg no PATH | `ready: true` — “Ambiente pronto para cadastrar projetos e produzir videos, carrosseis e motion.” |

Itens verificados pelo próprio comando: `python` (piso 3.12), `node`, `platformBuild`, `ffmpeg`,
`ffprobe`. Avisos que permanecem legítimos numa estação com versões mais novas: Node fora do
`engines` declarado, runtime HyperFrames não instalado, FFmpeg portátil ausente em
`<RAIZ>/.workspace/tools/ffmpeg`.

Diagnóstico complementar:

```bash
python tools/workspace_doctor.py --check --json
```

## 22. Testes de smoke

```bash
python tools/run_tests.py --smoke --json     # roda o mesmo que --fast sem os 4 contratos pesados
```

**Prova executada nesta missão** (clone limpo de `origin/main`, HEAD `6568f5fe`, interpretador
`C:\Python315\python.exe` 3.15.2 registrado no metadado do run):

| Condição | total | passed | failed | errors | skipped | exit | duração |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base limpa, **sem** FFmpeg | 461 | 453 | 0 | 3 | 5 | **1** | 99,96 s |
| base limpa, **com** FFmpeg | 461 | 458 | 0 | 0 | 3 | **0** | 107,15 s |

Os 3 erros da primeira linha são exclusivamente de ambiente
(`tools/tests/test_build_video.py` → `ffmpeg nao encontrado no PATH`) e desaparecem quando o
binário é exposto — ver item 13. Confirmação A/B isolada com o módulo diretamente via `unittest`
devolve `FAILED (errors=3)` sem FFmpeg e `OK` (13/13) com FFmpeg.

O runner **retorna código diferente de zero quando há falha** — medido: `exit=1` no caso com erros,
`exit=0` no caso verde. Grupos disponíveis: `--smoke`, `--fast`, `--render`, `--all`, com `--json`
e `--root DIR`.

Faixas de contagem são contrato versionado. Na `main` capturada aqui, `tools/tests/test_run_tests.py:481`
asserem **`fast` = 34 módulos** e **`smoke` = 30 módulos** (`render` = 25, medido no `partition` do
`--json`); a execução desta missão confirmou 30 módulos de smoke e 461 casos. Um módulo novo sem
classificação em `FAST_MODULES`/`RENDER_MODULES` faz o runner **recusar** a execução — essa recusa é
o mecanismo, não um ruído a contornar.

## 23. Inicialização do Video Studio

```bash
python tools/video_studio.py --prepare        # prepara/valida o que o --check apontar
python tools/video_studio.py --port 8807      # sobe o servidor local
```

Flags disponíveis: `--port`, `--root`, `--check`, `--prepare`, `--json`. Regras práticas desta
estação, que continuam valendo na nova:

- Uma instância por vez por porta; confira `netstat` antes de religar (há registro de instância
  órfã sobreviva a janelas de background).
- Render é trabalho de **primeiro plano**; janelas de segundo plano derrubaram o servidor da
  estação mais de uma vez (memória de projeto R4/I-006).
- Política VIDEO CLEAN: MP4 sem faixa de áudio (`-an`), narração entregue em TXT separado em
  `04-legendas/`, sem música, sem efeitos, sem SRT por padrão.
- Ao terminar, encerre o processo e confirme que nenhuma porta do Studio ficou em escuta.

## 24. Próxima missão de desenvolvimento

A próxima missão continua sendo **HF-FIRST-01** (primeira jornada funcional do Video Studio sob
`MKT-VIDEO-004`), retomada pela **Etapa 6 de estação** e pelos achados abertos. Fontes:
`docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` e `docs/INICIO-AQUI.md` — integradas à `main`
pela PR #61 em 09/12/2026 (blobs idênticos aos da branch `feat/hf-first-01-studio-functional`).

Ordem de retomada sugerida (não é autorização de execução):

1. ~~Integrar a documentação HyperFrames First na `main`~~ — **concluído** pela PR #61 (09/12/2026).
2. Fechar T-064 (prova N.4 em navegador) e o gate audiovisual do R4 — pendência do titular.
3. Tratar I-22 (vigia de órfãos da fila) e o teto de render de estações lentas.
4. Só depois, retomar expansão de automação — que **não** é prioridade desta missão.

## Pendência externa (o que impede um GO integral)

O titular **não designou destino externo** para o backup fora do Git. Sem destino, permanecem
`PENDENTE DE BACKUP EXTERNO`:

| Volume | Bytes | Natureza |
| --- | --- | --- |
| `.workspace/logs/**/*.log` | 51.840.547 (526 arquivos) | saída bruta de comando |
| `.workspace/logs/**/*.err` | 321.073 (49) | stderr bruto |
| `.workspace/logs/**/*.dmp` | 1.013.632 (6) | despejos de crash do Chrome |
| `.workspace/tools/` | ~1,86 GB | ferramentas portáteis rebaixáveis |
| `.workspace/clones/salao02` | ~2,61 GB | **outro** repositório, com remoto próprio |
| `.workspace/tmp/` | ~2,10 GB | rascunhos de missões encerradas |
| bundle `backup-pre-format-2026-12-08.bundle` | 117.120.269 | histórico Git completo, camada local |

Instruções para quando houver destino (não executadas por falta de autorização de destino):

```bash
# 1. conferir o hash do bundle antes e depois da cópia
sha256sum "<RAIZ>/.workspace/archives/pre-format-2026-12-08/bundle/backup-pre-format-2026-12-08.bundle"
# esperado: 982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96

# 2. copiar o arquivo para o destino designado e validar o hash no destino
# 3. conferir que o bundle é legível fora da estação de origem
git bundle verify <destino>/backup-pre-format-2026-12-08.bundle
```

Nada nesta missão apaga os originais locais: a formatação é etapa do titular, conduzida depois de
fechado esse item.

## Nota de integridade sobre esta medição

Uma primeira captura do smoke nesta missão (`clone-smoke.json`, schema com `by_category` e itens
por módulo) **não é atribuível** ao `tools/run_tests.py` da `main`: o runner da `main` emite
`results`/`partition`/`archivesGuard` e lista de módulos como strings, e o texto daquele artefato
citava um interpretador que não existe nesta estação (`…\.workbuddy\binaries\python\versions\3.13.14…`,
confirmado ausente por `ls` e `cmd dir`). Aquele arquivo foi desclassificado como evidência. Os
números deste documento vêm exclusivamente da reexecução controlada registrada nos itens 21–22
(`prova-w/`, `prova-x/` em `<RAIZ>/.workspace/tmp/mktbackup/`), com HEAD, interpretador, comando,
duração e código de saída gravados.

## Atualização de 09/12/2026 (MKT-BACKUP-01B)

Esta seção atualiza o guia depois do merge da PR #61 e da montagem do pacote externo.

### Main na data desta publicação

`main` = `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61, 2026-12-09T03:50:59Z). O
diff contra a base deste guia (`6568f5fe…`) é de 9 arquivos de documentação; nenhum código, nenhum
arquivo em `tools/` ou `platform/` mudou. As medições de manifesto, de fim de linha e de smoke
continuam válidas. A consolidação documental da PR #62 é publicada em seguida e também não toca
código; a ponta vigente da `main` deve ser lida por `git ls-remote origin refs/heads/main`.

### Pacote externo (o que não está no GitHub)

Caminho: `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/`.
O pacote é definido por dois arquivos que devem ser lidos **no momento da cópia**:

- `PACOTE.sha256` — uma linha por arquivo, no formato `<sha256>  <caminho relativo>  <bytes>`;
- `inventario-pacote.json` — totais, bytes por seção e `sha256DoManifestoDoPacote` (o sha256 do
  próprio `PACOTE.sha256`, que é a identidade do pacote).

Conteúdo por seção: `bundles/` (2 bundles Git), `manifestos/` (3 manifestos publicados),
`originais-cr/` (originais com fim de linha misto: 7 de logs e 2 de dados do Studio),
`tmp-essencial/` (arquivos de `.workspace/tmp` classificados como essenciais),
`logs-nao-publicados/` e `archives-nao-publicados/` (material de `.workspace` fora do Git),
`evidencias/` (relatórios e JSONs da missão) e `scripts/` (scripts de medição usados).

Instruções de cópia e verificação (não executadas: nenhum destino externo foi autorizado):

```bash
# 1. conferir o manifesto do pacote antes da copia
sha256sum "<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/PACOTE.sha256"

# 2. copiar o diretorio inteiro para o destino autorizado

# 3. no destino, validar todos os arquivos
cd <destino>/pacote-externo-2026-12-09
python - <<'PY'
import hashlib, pathlib
raiz = pathlib.Path(".")
falhas = 0
for linha in (raiz / "PACOTE.sha256").read_text(encoding="utf-8").splitlines():
    if not linha.strip():
        continue
    esquerda, bytes_esperados = linha.rsplit("  ", 1)
    sha_esperado, caminho = esquerda.rsplit("  ", 1)
    dados = (raiz / caminho).read_bytes()
    ok = hashlib.sha256(dados).hexdigest() == sha_esperado and len(dados) == int(bytes_esperados)
    falhas += 0 if ok else 1
    print("OK   " if ok else "FALHA", caminho)
print("falhas:", falhas)
PY
```

**Não use `awk` nem `cut` com colunas fixas:** 96 dos caminhos do pacote contêm espaços, e o
manifesto tem o tamanho na **última** coluna. O verificador acima separa da direita para a
esquerda, que é a única leitura correta desse formato.

### Bundles Git

| Arquivo | Bytes | SHA-256 | `git bundle verify` | Refs |
| --- | --- | --- | --- | --- |
| `backup-pre-format-2026-12-08.bundle` | 117.120.269 | `982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96` | ok (rc 0) | 175 |
| `backup-complementar-2026-12-09.bundle` | 26.431.427 | `c87e0229a2d1e7cb46714308212650bfffad981f54a43a4e11b9df33c0138903` | ok (rc 0) | 2 |

O complementar é delta: exige `6568f5fe…` e `09f1038a…`, que dentro do principal são
respectivamente `refs/heads/integration/qoder-continuity` e
`refs/heads/backup/pre-format-2026-12-08`. Ele anuncia 2 pontas:
`docs/restauracao-pos-formatacao-2026-12-08` em `eafbf7eb…` e
`backup/studio-restante-2026-12-08` em `4061ba6f…`.

#### Composição das 175 pontas do bundle principal

Medido com `git bundle list-heads` sobre o arquivo:

| Namespace | Pontas |
| --- | --- |
| `refs/heads/*` | 46 |
| `refs/remotes/origin/*` | 83 |
| `worktrees/<nome>/HEAD` | 36 |
| `refs/t3/orchestration-v2/checkpoints/*/ordinal/*` | 7 |
| `refs/hf007/pr48` | 1 |
| `refs/tags/v0.1-demo-link-agendamento` | 1 |
| `HEAD` | 1 |

#### Restauração testada nesta estação

Estes comandos foram executados sobre um repositório recém-criado e reproduziram o resultado
descrito abaixo. `<RAIZ>` é o valor de `git rev-parse --show-toplevel` na sua estação.

```sh
git init -q --bare <RAIZ>/.workspace/tmp/restaura-prova.git

git -C <RAIZ>/.workspace/tmp/restaura-prova.git fetch -q \
  <RAIZ>/.workspace/archives/pacote-externo-2026-12-09/bundles/backup-pre-format-2026-12-08.bundle \
  "+refs/heads/*:refs/heads/*" "+refs/remotes/*:refs/remotes/*"

git -C <RAIZ>/.workspace/tmp/restaura-prova.git fetch -q \
  <RAIZ>/.workspace/archives/pacote-externo-2026-12-09/bundles/backup-complementar-2026-12-09.bundle \
  "+refs/heads/*:refs/heads/*"

git -C <RAIZ>/.workspace/tmp/restaura-prova.git fsck --connectivity-only
```

Resultado medido: **132 refs** — 48 `refs/heads/*` (46 do principal + 2 do complementar), 83
`refs/remotes/origin/*` e 1 tag; 14 delas são `refs/heads/backup/*`. O `fsck` não reporta quebra de
integridade, apenas o aviso de `HEAD` apontando para uma branch inexistente em repositório nuvem.

Duas armadilhas reais desse procedimento:

- **83 das pontas não são branches locais**: vivem em `refs/remotes/origin/*`. Um fetch que mapeie só
  `refs/heads/*` devolve 46 refs e parece ter perdido metade do trabalho. Os dois refspecs acima não
  são opcionais.
- As 36 refs `worktrees/*/HEAD` e as 7 `refs/t3/…/checkpoints/*` não entram num clone comum: as
  primeiras são estado local de `.git/worktrees/`, e os checkpoints do Taskflow não são branches de
  código. O conteúdo versionado que ambos referenciam está nas refs de branch restauradas.

#### Estado de fechamento (09/12/2026, após a PR #62)

A `main` de referência desta estação passou a `0823ce354c931b76d0d71d12efedb78da9d27562` (merge da PR #62, 2 pais, somente `docs/`).
Os bundles 1 e 2 continuam os únicos arquivos offline existentes e **só existem neste disco** até
a cópia externa ser conferida. Um bundle 3 (delta das refs que avançaram desde a captura) é o
próximo passo obrigatório antes de formatar; ele não pode ser citado aqui com hash próprio porque
a ponta que ele cobre é a desta própria publicação — o recibo fica em `57-BUNDLE-3.json`, no
pacote externo e na branch `backup/mkt-backup-01b-2026-12-09`.
#### Cobertura medida e o bundle que ainda falta

Testada ponta a ponta com `git merge-base --is-ancestor` contra cada uma das 86 `refs/heads/*` do
remoto: **83 cobertas** pelos dois bundles, **3 não cobertas**.

| Ref não coberta | Por quê |
| --- | --- |
| `main` | o principal congela `refs/heads/main` em `7f1c7ffd…` e `refs/remotes/origin/main` em `6568f5fe…`, ambos anteriores aos merges de 09/12 |
| `docs/consolidacao-final-2026-12-09` | criada nesta rodada, depois da captura |
| `backup/mkt-backup-01b-2026-12-09` | criada nesta rodada, depois da captura |

Um terceiro bundle delta cobre exatamente essas três pontas, com os pré-requisitos já satisfeitos
pela cadeia 1 → 2, e é gerado **depois** do merge da PR #62. Até que ele exista e seja verificado,
esses três refs existem apenas no remoto do GitHub: nenhuma cópia offline deste pacote os cobre.

### Dados do Video Studio

`backup/studio-restante-2026-12-08` publica 6.227 arquivos de `.workspace/studio` de 19 bases de
worktree mais 1 arquivo do checkout principal, conferidos por manifesto no clone de recuperação
(6.227/6.227, 0 ausentes, 0 divergências). `MANIFESTO.sha256` registra os bytes publicados e
`MANIFESTO-LOCAL.sha256` registra os bytes originais do disco; a diferença são caracteres CR
removidos pelo Git em 2 arquivos, cujos originais estão em `originais-cr/studio-restante/`.

### Segurança

Nenhuma credencial real foi encontrada no repositório (345.649 arquivos varridos; os achados de
alta severidade são sintéticos e estão documentados em
`docs/operacao/MKT-BACKUP-01/06-RELATORIO-SEGURANCA.md`). Há, porém, **exposição confirmada de
dados pessoais**: 5 endereços de e-mail em 9 arquivos de `origin/main` e o e-mail do titular em
duas branches de preservação. A remediação exige decisão do titular; esta missão não reescreve
histórico remoto nem apaga branches.

# Linha de base pré-Fase K — quantas implementações de digest existem e quem as consome

Medida entre 02:04Z e 02:10Z de 07/12/2026, worktree `.workspace/worktrees/r42`, ponta `882eb0d`,
**antes** de qualquer run da Fase K — às 02:10:46Z o `RUN.lock` mudou de dono (`runId=656ab5ea…`,
sessão `62c943b3…`, `taskId=(pending)` no instante da leitura), que é o driver horário abrindo a
Fase K. Esta linha de base é portanto pré-K por construção temporal. Somente-leitura. Serve para
responder à pergunta do titular ("a segunda implementação de digest foi eliminada?") por **diff
objetivo**, não por impressão: reexecutar as mesmas três sondagens depois do run e comparar.

## Sondagem 1 — implementações vivas do agregado de projeto nativo

| # | Local | Fórmula | Consumidor |
| --- | --- | --- | --- |
| 1 | `tools/video_studio.py:923` (`native_project_inventory`) | `path\0 bytes\0`, **cru**, `.hyperframes` fora, symlink recusado | `studio_queue.py:439/1176/1278/1302`, `studio_review.py:1198` — gate de **deriva** |
| 2 | `renderers/hyperframes/adapter/native-project.mjs:212` (`hashNativeProject`) | mesma ordem, com CRLF→LF nas extensões de `TEXT_FILE` | `adapter/tenant.mjs:150` ← `adapter/hf_adapter.mjs:359` — gate **real** de `NATIVE_PROJECT_HASH_NOT_ALLOWED` |
| 3 | `platform/src/preset-integrity.ts:230` (`nativeProjectDigest`, modos `raw`/`content`) | espelha 1 e 2 explicitamente | camada de manifesto da preset (Fase I), catálogo (Fase J) |

## Sondagem 2 — existe ponte Python → camada TS? (pre-K)

`grep -rn "preset-integrity\|validate-preset\|preset-catalog\|content:validate\|node dist" tools/*.py`
→ **vazio**. Não há nenhuma chamada de Python à camada TypeScript hoje: o Studio calcula o digest
por conta e a camada calcula o dele.

## Sondagem 3 — onde o hash entra no envio da fila

`tools/studio_queue.py:845` (`enqueue_batch`) grava, no snapshot do trabalho,
`native_snapshot = self.studio.native_project_inventory(renderer['nativeProject'])` (linha 439),
condicionado a `renderer.adapter == 'hyperframes'` e `renderer.nativeProject` presentes. Nenhum
campo de preset, manifesto ou `contentSha256` aparece nesse ponto.

## Sondagem 4 (acrescentada 02:14Z) — já existe caminho idiomatico Python → plataforma

A ponte não precisa ser inventada: `shutil.which('node')` + `subprocess.run` é padrão estabelecido
em `tools/studio_media.py:341`, `tools/studio_planning.py:991/1042`, `tools/render_local.py:250`,
`tools/render_pipeline.py:78`, e o pre-voo de ambiente **já exige** `python`, `node` e
**`platformBuild`** para qualquer trabalho (tela `tools/studio_queue.py:1984`), calculando
`has_bridge = node.ok and platformBuild.ok` (`:2023`). Ou seja: o build do `platform/dist` já é
condição de voo hoje — a Fase K tem onde apoiar a chamada à camada sem criar mecanismo paralelo.
Conferir no run: **usou** esse caminho (ou o `validate-preset-cli` existente) ou introduziu uma
segunda forma de invocar Node? Este é o critério "não criar uma segunda arquitetura" aplicado à
ponte.

## O que contaria como "eliminou a segunda implementação" (critério do item 0 do checklist)

Aceito como **eliminação** se o run da Fase K mostrar **uma** destas, com teste:

1. o Python **consumindo** a camada (subprocess chamando o verificador/CLI do `platform/`, ou lendo
   o `contentSha256` do manifesto já assinado) em vez de recomputar o agregado; ou
2. as duas projeções passando a ser produzidas **num só lugar**, com o outro lado apenas formatando;
   ou
3. remoção declarada de `native_project_inventory` como autoridade de identidade, restando só como
   prova de deriva **e** com paridade travada por teste cruzado (fixture comum às duas linguagens).

Contaria como **não eliminado** (apenas conectado): adicionar a chamada à camada sem tirar o
cálculo próprio, ou deixar a ponte em `unverified`. Isso é resultado legítimo — a pendência então
segue para L/M — mas a resposta ao titular deve dizer "não eliminada", com o local exato onde a
duplicação continua.

## R-1 — o que procurar como prova de que foi tratado (não como alegação)

Hash **do projeto derivado** (instanciado) registrado na evidência do run, com o resultado explícito
do gate: `contentSha256` derivado == template, ou != e então `NATIVE_PROJECT_HASH_NOT_ALLOWED`
confessado. Sem esse número, a afirmação de parametrização por sub-composição é alegação.

## Estado da fila

Medição feita com `lock=ABSENT` · T-051 `pending` · T-052 `pending`. Às **02:10:46Z** o driver
adquiriu a trava (`runId=656ab5ea…`, sessão `62c943b3…`) e às 02:11Z o ledger marcava T-051
`running`, head ainda em `882eb0d`. Nenhuma reivindicação foi feita por esta sessão; as sondagens
acima são todas anteriores à primeira escrita do run K.

## Sondagem 5 (02:16Z) — pontos de invocação de Node em `tools/` (ver a ressalva abaixo)
tools/prepare_asset_manifest.py:70:    node = shutil.which('node')
tools/produce_carousel.py:50:    node = shutil.which('node')
tools/produce_video.py:65:    node = shutil.which('node')
tools/render_local.py:250:    node = shutil.which('node')
tools/render_pipeline.py:78:    node = shutil.which('node')
tools/studio_media.py:341:    node = shutil.which('node')
tools/studio_planning.py:1042:    node = shutil.which('node')
tools/studio_planning.py:991:    node = studio_review.render_local.shutil.which('node') if hasattr(studio_review.render_local, 'shutil') else None
tools/studio_planning.py:994:        node = shutil.which('node')
tools/studio_presets.py:86:    node = shutil.which('node')
tools/video_studio.py:1436:        node = shutil.which('node')
tools/video_studio.py:1547:        node = shutil.which('node')
tools/video_studio.py:565:    node = shutil.which('node')
-- arquivos com subprocess --
tools/assemble_v3_delivery.py tools/audio_tts.py tools/bootstrap_ffmpeg.py tools/build_video.py tools/campaign_proof.py tools/ci_media_library_proof.py tools/ci_multi_format_proof.py tools/ci_recording_cuts_proof.py tools/ci_scene_framing_preview_proof.py tools/ci_studio_mcp_proof.py tools/ci_studio_queue_proof.py tools/ci_studio_templates_proof.py tools/ci_studio_video_api_proof.py tools/commercial_text.py tools/derivative_formats.py tools/edit_link_reel.py tools/editorial_compose.py tools/make_proof_assets.py tools/ns002_pilot.py tools/prepare_asset_manifest.py tools/preset_runner.py tools/produce_carousel.py tools/produce_v3.py tools/produce_v3_reel.py tools/produce_video.py tools/publish_pack.py tools/release_audit.py tools/release_check.py tools/render_hyperframes.py tools/render_hyperframes_still.py tools/render_local.py tools/render_pipeline.py tools/review_dashboard.py tools/run_tests.py tools/static_cards.py tools/studio_mcp_server.py tools/studio_media.py tools/studio_planning.py tools/studio_presets.py tools/studio_queue.py tools/studio_video_api.py tools/studio_work_backup.py tools/video_studio.py tools/workspace_doctor.py 

## Sondagem 6 (02:17Z, in-flight) — o run K já está escrevendo a ponte

`git --no-optional-locks status --short` na worktree: `M tools/video_studio.py` (+36 linhas) e
`?? tools/studio_presets.py` (arquivo novo, ~37 KB). Leitura possivelmente parcial, antes do commit.

- `tools/studio_presets.py` resolve Node por `shutil.which('node')` (`:86`) e só executa CLI que
  **existe buildada**: `_cli_path` (`:96`) exige arquivo e, se faltar, devolve
  `PRESET_LAYER_BUILD_MISSING` mandando rodar `npm run build` em `platform/`. Alvos:
  `platform/dist/src/preset-catalog-cli.js` (`:25`) e `platform/dist/src/validate-preset-cli.js`
  (`:26`) — as duas CLIs **já commitadas** (Fases J e F), presentes em `platform/dist` desde o build
  das 01:51Z. Execução por `subprocess.run([node, cli, *args, '--json'], timeout=...)` com códigos
  estáveis (`PRESET_LAYER_TIMEOUT`/`NO_OUTPUT`/`BAD_OUTPUT`) e mapeamento HTTP 503/500/400.
- `tools/video_studio.py` ganha cinco métodos finos (`list_presets`, `get_preset`, `use_preset`,
  `get_work_preset`, `validate_work_preset`) que só delegam ao módulo, e rotas
  `/api/presets`, `/api/presets/get`, `/api/works/preset`. Comentário do autor no diff: "O Studio é
  consumidor da camada platform/: a projeção vem da CLI do catálogo e a conferência da instância vem
  da CLI de validação. **Nenhuma regra é duplicada aqui.**"
- Leitura preliminar para o critério do titular: caso **(a)** — reusou o padrão da casa (mesma
  resolução de Node, mesmo gate de build já coberto pelo `platformBuild` do pré-voo) em vez de criar
  mecanismo paralelo. Confirmar no commit final, incluindo se o helper novo foi registrado nos
  inventários fechados de arquivos (`beat-plan-validation`/`composition-validation`/
  `project-validation`/`contracts/preset-schema`), que é como a casa trava listas de arquivos.
- Ainda em aberto no in-flight: `native_project_inventory` (`video_studio.py:923`) continua existindo
  e o `git status` não mostra nenhuma remoção dele nem mudança em `studio_queue.py` — o que aponta
  para **conectado, não eliminado** no eixo do digest. Confirmação definitiva só com o diff fechado.

### Correção da própria sondagem 5 (importante para o diff ser honesto)

O bloco "inventário pre-K de pontos de invocação de Node" foi coletado às 02:16Z, **depois** de o run
K criar `tools/studio_presets.py` (mtime 23:17 local = 02:17Z). A linha
`tools/studio_presets.py:86` daquele inventário portanto **não é pré-K**: é o trabalho em curso. As
demais linhas (`prepare_asset_manifest`, `produce_carousel`, `produce_video`, `render_local`,
`render_pipeline`, `studio_media`, `studio_planning`, `video_studio:565/1436/1547`) sim. Registrar a
confusão para que ninguém compare o inventário "antes/depois" assumindo que `studio_presets.py` já
existia: ele é a ponte nova, e a pergunta do titular se responde olhando **se ela seguiu o padrão
desses arquivos existentes** — não se ela existia antes.

## Parecer parcial (02:26Z) — condicao "ja commitou" ainda NAO se cumpriu

HEAD continua `882eb0d`; `git --no-optional-locks status --short` mostra `M tools/video_studio.py` e
`?? tools/studio_presets.py` (unico arquivo novo; **nenhum** `tools/tests/test_studio_presets.py`);
T-051 segue `running`; `docs/planejamento/R42-FASE-K.md` ausente. O que da para fechar por evidencia
direta, e o que so fecha no commit:

- **Ponte — caso (a), reuso.** `find_preset` passa por `_cli_path(studio, CATALOG_CLI)` (`:145`) e a
  conferencia por `VALIDATE_CLI` (`:689`), com comentario explicito de que a autoridade do contrato
  nao vive no Python.
- **Item 0 — nao eliminado, mas nenhuma terceira implementacao foi criada.** `grep -n
  "hashlib|sha256|digest" tools/studio_presets.py` → **vazio**. `native_project_inventory`
  (`video_studio.py:923`) permanece intocado.
- **R-1 — evitado estruturalmente, ainda nao resolvido.** `instantiate()` (`:545`) **nao copia nem
  escreve** projeto nativo (`grep copytree|shutil.copy` → vazio); grava `renderer.nativeProject =`
  projeto do template e mantem os valores no manifesto de instancia. Consequencia medida: nem
  `tools/studio_queue.py` nem `tools/render_hyperframes.py` citam `preset`/`variables` — entao os 23
  parametros **nao chegam a composicao** hoje. Frase honesta: instancia persistida e validada;
  materializacao ainda inexistente. Isso e exatamente o ponto cego que o R-1 avisava (materializar
  nos HTML mudaria bytes e hash).
- **Inventarios fechados — nao entrou, e talvez nem seja o lugar dele.** Os inventarios de
  `platform/tests/*` listas arquivos de `platform/`, nao `tools/*.py`; a casa equivalente para
  modulos Python e suíte propria em `tools/tests/` (`test_studio_media`, `test_studio_mcp`…), que
  **ainda nao existe** para `studio_presets`. E o `pytest` desta estacao continua ausente, entao a
  cobertura do modulo novo nao e executavel aqui.
- Achatado no arquivo novo, para o proximo passe do driver (nao editei: arquivo de sessao ativa):
  `:677` "nao pudo ser gravada" → "nao pode ser gravada"; `:676-677` "arquivo de log tecnica do
  servidor" → "o detalhe tecnico esta no log do servidor".

# R4.2 Fase K — integração com o Video Studio

Registro da §15 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
1081–1222: área de modelos, fluxo de criação, configuração por cena, reuso da biblioteca de
mídia, distinção entre miniatura/preview/render, exportação pelo fluxo oficial e mensagens de
erro), com as pendências declaradas nas fases anteriores (`R42-FASE-J.md` §11–§12, risco **R-1**,
e `R42-FASE-I.md` §9.2). Base: branch `feat/r42-presets-comerciais`, worktree
`.workspace/worktrees/r42`, HEAD inicial `882eb0d` (ponta da Fase J). `<RAIZ>` é o
`git rev-parse --show-toplevel` da estação; os caminhos abaixo são relativos a ela. Estado:
**integração implementada e verificada em navegador real**, sem render, sem PR e sem merge; a
preset continua **bloqueada para exportação** porque o hash `c1efc9a4…` não está na allowlist do
tenant — decisão do titular, não contornada nesta fase.

## 1. A decisão que definiu a fase

A §15 pede "integrar ao Video Studio", e o Studio já tinha cinco superfícies que resolvem metade
da lista: a biblioteca de mídia por trabalho (`/api/works/media-library` + `/library-media` +
`/api/works/media/register`), a Fila de Produção como único caminho de exportação, o editor por
trabalho, o card de brand-kit do tenant e o par de seletores do cabeçalho (conta/projeto). O que
não existia era **qualquer** referência a presets no Python: `grep` em `tools/video_studio.py`
retorna apenas o `preset='veryfast'` do encoder x264.

Restaram três escolhas de arquitetura, todas no sentido de **não duplicar**:

| Escolha | Motivo | Consequência no código |
|---|---|---|
| O Python entra como **consumidor** da CLI TypeScript (`platform/dist/src/preset-catalog-cli.js`, `validate-preset-cli.js`), não como segunda implementação | a Fase I (§9.2) identificou o digest cru do Video Studio como a segunda implementação a eliminar; a Fase J fechou o catálogo em TypeScript | `tools/studio_presets.py` só executa `node` e lê `--json`; nenhum cálculo de hash, nenhum schema próprio no módulo |
| A preset aparece como **aba nova sobre o sistema visual existente**, não como redesign | a critério da fase é "sem redesenhar o Studio"; o painel já é `index.html` + `app.js` + módulos IIFE que estendem `setMode`/`applyOpenedWork` | `tools/studio/presets.js` no mesmo padrão de `planning.js`/`media.js`; nenhum `frontend/dist` (o bundle React não existe nesta worktree) |
| **Nenhuma materialização** na loja do Studio (D-E4 da Fase E) | `.workspace/` não sincroniza entre estações; o snapshot de templates não grava `renderer`/`nativeProject` | a fonte continua sendo `presets/<id>/<versão>.json`; o que se grava por trabalho é a instância declarativa (`preset-instance.json` + `preset-narracao.txt`) |

**Nota de 07/12 (Fase L), para esta tabela não virar fato falso:** a cláusula "nenhum cálculo de hash
no módulo" valeu até a Fase L. `tools/studio_presets.py` passou a ter `_digest_of()` (`:787`), que
resume **o arquivo de instância do próprio trabalho** para alimentar `preset.manifestSha256` e
detectar registro ≠ disco. Nenhum hash de projeto nativo é calculado no Python: a autoridade de
`contentSha256` continua na `platform/`, e o **item 0 da §9.2 da Fase I segue não eliminado** —
`native_project_inventory` (`tools/video_studio.py:924`) e o consumo cru em `studio_queue.py:439`
permanecem, como registrado em `R42-FASE-L.md` §10 e no parecer da Fase K.

## 2. Superfície criada

| Arquivo | Estado | Papel |
|---|---|---|
| `tools/studio_presets.py` | novo | camada de projeção: `list_presets`, `preset_detail`, `instantiate`, `work_preset_state`, `validate_work_instance`, `http_status(code)`, `PresetLayerError` |
| `tools/video_studio.py` | +36 linhas | 5 rotas e o handler de erro da camada (`send_error_json` com `code` + `presetDetails`) |
| `tools/studio/presets.js` | novo (~870 linhas) | área "Modelos comerciais": cartões, diálogo de aplicação, painel do trabalho, blocos de mídia, exportação e mensagens |
| `tools/studio/index.html` | +36 linhas | botão de navegação, duas seções (`#sec-preset-library`, `#sec-preset-work`), raiz do diálogo e o `<script>` |
| `tools/studio/style.css` | +45 linhas | grade de cartões, fichas de fato, blocos por cena, miniaturas 96×128 e largura do diálogo |
| `tools/ci_studio_presets_proof.py` | novo | prova HTTP de ponta a ponta, incluindo a seção "1b. Fios da interface" |

Rotas: `GET /api/presets`, `GET /api/presets/get?id=&version=`, `POST /api/presets/use`,
`GET /api/works/preset?workId=`, `POST /api/presets/validate`. Erro:
`{ok:false, error, code, presetDetails}`, com o código de status derivado por
`studio_presets.http_status` (503 indisponível, 500 interno, 404 ausente, 400 nos demais).

## 3. §15 item a item

| Item | Onde vive | O que a verificação mostrou |
|---|---|---|
| K.1 área com nome, descrição, preview, categoria, formato, duração, motor, versão e "Utilizar modelo" | `renderCards`/`cardNode` | um cartão com a ficha de oito fatos e o resumo "1 modelo(s) no catálogo · 0 pronto(s) para exportar" (`shots/01-cards.png`) |
| K.2 fluxo de criação com trabalho, tenant, formato, títulos, textos, mídias, CTA e narração | `openApplyDialog`/`renderApplyBody` | 23 campos por cena (2 do brand-kit desabilitados com a origem marcada), 5 slots, 3 formatos, CTA com o padrão de link aprovado e 5 textos de narração |
| K.3 cinco cenas com nome, finalidade, duração, campos, slots, narração e estado — sem timeline visual na v1 | `renderWorkPanel`/`sceneCard` | cinco cartões com estado `pronta`/`preenchido` e a nota explícita "a linha do tempo completa continua na aba Motion" (`shots/04-painel-instancia.png`) |
| K.4 reutilizar a biblioteca existente em vez de duplicar upload | `loadLibrary`/`sourceWorkSelect`/`slotNode` | 7 arquivos listados por trabalho de origem, miniatura real servida por `/library-media`, opção fora dos `allowedOrigins` marcada "origem não admitida"; a asserção negativa `'media/import' not in script` está na prova de CI |
| K.5 distinguir miniatura, preview estático, preview animado e render final | `previewChips` | quatro linhas, cada uma com disponível/indisponível **e** "prova de reprodução" ou "não prova reprodução"; sem endpoint de still inventado — a ausência é declarada como fato lido do catálogo |
| K.6 exportação integrada ao fluxo oficial | `exportBlock` | rota `fila-de-producao`, `manualCommandAllowed: false`, bloqueio `TENANT_ALLOWLIST` com a mensagem de decisão do titular, ambiente "pronto", selo por perfil (`tool-export-observed`/`canvas-template-mapped`), contagens da fila e tabela de tentativas; os botões levam à Fila pre-selecionada, nunca enfileiram daqui |
| K.7 mensagens claras por falha | `dialogError` + `technicalBlock` | envio com mídias obrigatórias vazias devolve um parágrafo por problema, com código técnico em `<details>` e o diálogo aberto (`shots/05-erro-validacao.png`) |

## 4. O que a interface **não** promete

- Miniatura e preview estático não são prova de reprodução; a única prova registrada é a
  exportação observada, e ela não existe para `youtube-shorts` (`canvas-template-mapped`).
- A área de modelos não inicia render nem enfileira trabalho; o comando manual de render não é
  oferecido, conforme a §15 e a política de proveniência.
- Narração é **texto separado** (`preset-narracao.txt`), no padrão VIDEO CLEAN: nenhum áudio é
  gerado por esta integração.
- O catálogo anuncia `0 pronto(s) para exportar` enquanto o hash não estiver na allowlist. Isso é
  o estado correto, não um defeito a corrigir por código.

## 5. Defeitos encontrados pela verificação no navegador

A verificação real (e não só as asserções em Python) encontrou dois problemas de leitura na
primeira versão do painel, ambos corrigidos antes do fechamento:

1. **Mensagens duplicadas no erro (K.7).** O `error` do servidor já embute as mensagens de campo e
   de mídia; o laço que imprimia `fieldIssues`/`slotIssues` repetia o mesmo texto, e um terceiro
   laço sobre `presetDetails.profiles` listava os nomes dos formatos como se fossem problemas
   (`profiles` é informativo). Agora o resumo do servidor é a primeira linha e um item extra só
   entra quando acrescenta algo. Prova: a caixa de erro passou de 7 `div`s para 1 `div` + 1
   `<details>`.
2. **Razão de aspecto em unidades mistas (K.4).** "razão da mídia 1.78 vs. pedida 16:9" comparava
   um quociente com um rótulo. As duas grandezas agora aparecem na mesma unidade, com o efeito
   prático: `razão do arquivo 0.56 vs. pedida 16:9 (1.78) · será recortada`.

Nenhum dos dois altera validação, guardrail ou allowlist; são correções de superfície.

## 6. Gates executados nesta estação

| Gate | Resultado |
|---|---|
| `npm run typecheck` (platform) | sem saída, código 0 |
| `npm run --silent content:presets` | catálogo com 1 preset, identidade `c1efc9a4…`, `projeto nativo not-allowlisted`, 5 limitações declaradas |
| `python tools/ci_studio_presets_proof.py` | `studio-presets CI HTTP proof ok` · `validateExitCode: 0`, `exportBlock: TENANT_ALLOWLIST`, `environment: ready`, **`guardrailsUnchanged: true`** |
| `python tools/run_tests.py --fast` | 530 testes · 527 pass · 0 fail · 0 error · 3 skipped · 355,3 s |
| `npm test` (platform) | 1138 · 1131 pass · 0 fail · 7 skipped · 14,4 s |
| `git diff -- tenants/` | vazio |
| navegador (porta 8807, `tools/video_studio.py --port 8807`) | 4 capturas em `<RAIZ>/.workspace/logs/r42/runs/shots/` + `console-8807.log`; único erro de console além dos esperados: `favicon.ico` 404, pré-existente |

Os números da plataforma (1138/1131/0/7) são idênticos aos reportados nas Fases I e J, então a
Fase K não deslocou a suíte.

## 7. Pendências declaradas

| ID | Pendência | Dono da decisão |
|---|---|---|
| R-1 (da Fase J §12) | os 23 parâmetros e 5 slots vivem nas sub-composições, não no `index.html` do projeto nativo; reescrever bytes do host mudaria o hash nativo. A parametrização **não** pode ser declarada completa sem a prova de render da Fase P | Fase P |
| Allowlist | `c1efc9a4…` fora de `tenants/marca-salao/guardrails.json`; acrescentar hash é proibido a esta missão | titular |
| Aprovação visual, editorial e comercial | as capturas provam o comportamento da interface, não a qualidade do resultado | titular |
| Persistência e reabertura | a instância já é gravada por trabalho (`preset-instance.json`), mas o ciclo de reabertura e a consistência com a fila são as Fases L e M | Fase L |
| Dados de demonstração | trabalhos/projetos `ui-preset-*` criados para a verificação ficam em `.workspace/worktrees/r42/.workspace/studio/` (ignorado pelo Git) e foram removidos ao final do run | resolvido neste run |

## 8. Transporte e portabilidade

Nenhum arquivo do projeto foi escrito fora de `<RAIZ>`. Exceção de transporte do harness,
declarada: o conector Playwright só grava capturas dentro da própria pasta de plugin, então os
PNGs foram gerados lá e **movidos** para `<RAIZ>/.workspace/logs/r42/runs/shots/`, com as cópias
externas apagadas; os `.yml`/`.log` internos do conector e os arquivos de saída de tarefa do
harness em `%TEMP%` permanecem onde o harness os cria e não contêm material do projeto.

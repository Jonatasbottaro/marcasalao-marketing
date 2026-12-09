# R4.2 Fase K — evidências da execução (T-051)

Execução de 07/12/2026, das 02:10 às 03:10 UTC. Sessão do driver (hook)
`62c943b3-e100-46ef-bff5-7cadcaea6bd0`, plano `e059b26c-9bc4-4c9c-a603-4fd2a91e2d0c` (re-raizado
pela `rootSessionId` desta estação), runId `656ab5ea-86a8-45a7-b609-a48880872750`, attemptId
`d4eed6eb-a12c-4da0-90e1-755735d79c60`. Worktree `.workspace/worktrees/r42`, branch
`feat/r42-presets-comerciais`, HEAD inicial `882eb0d` (ponta da Fase J). Especificação e gates no
documento versionado `docs/planejamento/R42-FASE-K.md` (commits `b675fd4` código, `05b5b28`
prova de CI, `364f499` docs; push `882eb0d..364f499` — **sem PR, sem merge**).

## O que foi feito

- **Camada Python de projeção** `tools/studio_presets.py`: consumidor da CLI TypeScript
  (`preset-catalog-cli.js`, `validate-preset-cli.js`) por subprocess com `--json`. Nenhum cálculo
  de hash, nenhum schema e nenhum validador próprios — é a eliminação prática da segunda
  implementação apontada em `R42-FASE-I.md` §9.2.
- **Cinco rotas** em `tools/video_studio.py` (+36 linhas): `GET /api/presets`,
  `GET /api/presets/get`, `POST /api/presets/use`, `GET /api/works/preset`,
  `POST /api/presets/validate`, com `PresetLayerError` → `send_error_json(status, message,
  {code, presetDetails})` e status derivado por `studio_presets.http_status`.
- **Área "Modelos comerciais"** `tools/studio/presets.js` (~870 linhas) no padrão dos módulos
  existentes (IIFE que estende `setMode`/`applyOpenedWork`), mais 36 linhas de `index.html` e 45
  de `style.css`. Nenhum redesign: o bundle React (`tools/studio/frontend/dist`) não existe nesta
  worktree e não foi criado.
- **Prova de CI** `tools/ci_studio_presets_proof.py`: fluxo HTTP de ponta a ponta e a seção
  "1b. Fios da interface", que recusa segunda superfície de upload
  (`'media/import' not in script`) e enfileiramento pela área de modelos
  (`'/api/queue/enqueue' not in script`).

## Verificação em navegador real (critério da fase)

Servidor local `python tools/video_studio.py --port 8807` servindo a worktree, Chromium via
conector Playwright. Capturas em `<RAIZ>/.workspace/logs/r42/runs/shots/`:

| Arquivo | O que prova |
|---|---|
| `01-cards.png` | K.1 — cartão com nome, versão, status, autorização, ficha de oito fatos e o resumo "1 modelo(s) no catálogo · 0 pronto(s) para exportar" |
| `03-dialogo-midias.png` | K.2/K.4 — bloco "MÍDIAS POR CENA" com 5 slots, miniatura real de cada arquivo, origem e razão; a opção de origem não admitida aparece marcada |
| `04-painel-instancia.png` | K.3/K.5/K.6 — painel do trabalho criado: identidade, 5 cartões de cena com estado, prévias distinguidas, bloco de exportação bloqueado e os três botões de ação |
| `05-erro-validacao.png` | K.7 — caixa de erro com o parágrafo do servidor e o código técnico em `<details>`, diálogo permanecendo aberto |
| `console-8807.log` | console da sessão de verificação |

Caminhos exercitados de verdade, não simulados:

- criar projeto `ui-preset-proj` → criar trabalho de mídia `ui-preset-fonte` → registrar 5 mídias
  → abrir o diálogo → escolher a fonte → ver a biblioteca (7 arquivos) → preencher 23 campos,
  5 slots e 5 narrações → **clique real** em "Criar trabalho a partir do modelo" →
  `POST /api/presets/use` 200 → painel com `instância gravada`.
- envio deliberado com as três mídias obrigatórias vazias → `POST /api/presets/use` 400 →
  `PRESET_INSTANCE_INVALID` com um parágrafo por problema.
- único erro de console além dos esperados: `favicon.ico` 404 (pré-existente no Studio).

## Defeitos encontrados e corrigidos antes do fechamento

1. **Erro duplicado (K.7).** O `error` do servidor já embute as mensagens de campo/mídia; o laço
   que imprimia `fieldIssues`/`slotIssues` repetia o texto, e um terceiro laço sobre
   `presetDetails.profiles` listava nomes de formato como se fossem problemas. A caixa passou de
   7 `div`s para 1 `div` + 1 `<details>`. Correção em `tools/studio/presets.js` (resumo primeiro,
   item extra só quando acrescenta algo).
2. **Razão de aspecto em unidades mistas (K.4).** "razão da mídia 1.78 vs. pedida 16:9" comparava
   quociente com rótulo. Agora `razão do arquivo 0.56 vs. pedida 16:9 (1.78) · será recortada`,
   com as duas grandezas na mesma unidade e o efeito prático declarado.

Nenhum dos dois toca validação, guardrail ou allowlist.

## Gates desta estação

| Gate | Resultado |
|---|---|
| `npm run typecheck` | código 0, sem saída |
| `npm run --silent content:presets` | 1 preset, identidade `c1efc9a4…`, `not-allowlisted`, 5 limitações |
| `python tools/ci_studio_presets_proof.py` | `studio-presets CI HTTP proof ok` · `validateExitCode: 0` · `exportBlock: TENANT_ALLOWLIST` · `environment: ready` · `guardrailsUnchanged: true` |
| `python tools/run_tests.py --fast` | 530 · 527 pass · 0 fail · 0 error · 3 skipped · 355,3 s (`runs/2026-12-07T0210Z-T-051-K-fast.json`) |
| `npm test` (platform) | 1138 · 1131 pass · 0 fail · 7 skipped · 14,4 s (`runs/2026-12-07T0210Z-T-051-K-npm-test.txt`) — idêntico às Fases I/J |
| `git diff -- tenants/` | vazio |

## O que **não** foi feito (e por quê)

- **Nenhuma renderização real.** A fase não pede; o risco R-1 (parâmetros nas sub-composições)
  só se fecha com a prova de render da **Fase P**, e a exportação continua bloqueada por
  `TENANT_ALLOWLIST` enquanto o titular não decidir. Não acrescentei hash à allowlist.
- **Nenhum áudio gerado.** A narração sai como texto separado (`preset-narracao.txt`), política
  VIDEO CLEAN.
- **Nenhuma aprovação declarada.** As capturas provam comportamento da interface; aprovação
  visual, editorial e comercial pertencem ao titular.
- **Nada de redesign do Studio, PR, merge, deploy ou publicação.**

## Limpeza

- Servidor da porta 8807 (tarefa `bc7remxib`) encerrado por esta run; a instância anterior
  (`bb7xv5xo5`) já havia caído no limite de 10 min do harness. Porta confirmada livre.
- Dados de demonstração removidos: `.workspace/studio/works/ui-preset-campanha`,
  `.workspace/studio/works/ui-preset-fonte`, `.workspace/studio/projects/ui-preset-proj.project.json`
  e `.workspace/tmp/r42-k-ui`. A loja do Studio fica dentro da worktree e é ignorada pelo Git;
  `git status --short` após os commits ficou vazio.
- Worktree `.workspace/worktrees/r42` **preservada** (o trabalho continua na branch; a remoção é
  da Fase U/V).

## Transporte do harness (exceção declarada)

O conector Playwright só escreve capturas dentro da própria pasta de plugin
(`C:/Users/Usuario/.qoder/plugins/cache/qoder-marketplace/playwright/1.0.0/`). Os 4 PNGs e o log
de console foram **movidos** para `<RAIZ>/.workspace/logs/r42/runs/shots/` e as cópias externas,
apagadas (inclusive o diretório `.workspace/` que o conector criou por dentro do plugin ao
receber um caminho relativo enganoso). Permanecem fora da raiz apenas artefatos internos do
harness: os `.yml`/`.log` do conector em `.playwright-mcp/` e os arquivos de saída de tarefa em
`%TEMP%\qoder-cli\...` — nenhum contém material do projeto.

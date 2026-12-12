# HF-FIRST-04 — Inventário funcional do Studio avançado (12/12/2026)

Base: `main` @ `c3b96910` (pós-merge PR #66). HyperFrames fixado: **0.9.103**
(`renderers/hyperframes/package.json`: `hyperframes` + `@hyperframes/producer`).
Classificação: **A** funcional · **B** parcial · **C** no motor, exposto parcial ·
**D** planejado · **E** não suportado na versão · **F** fora da v1.

| Capacidade | Classe | Origem / arquivo | Contrato | Limitações | Testes | Reuso |
|---|---|---|---|---|---|---|
| Modos de produção (`guided`/`advanced`/`ai-creative`) | A | `tools/video_studio.py` `_normalize_production_mode`; gate IA via Conexões/env | `productionMode` no trabalho | `advanced` era apenas o default silencioso (sem identificação visual) | `test_studio_guided_mode.py`, `test_studio_creative.py` | Formalizar identificação/workspace (esta missão) |
| Editor de vídeo (draft `VideoRequest`) | A | `tools/studio/app.js` (`renderScenes`, framing), `index.html#mode-video` | VideoRequest v1 | Campos dispersos por seção; sem inspector unificado | Jornadas guiada/criativo, Astryx browser | Workspace avançado lê/edita o **mesmo** draft |
| Cenas: CRUD, reordenar, duplicar, duração, mídia, textos | A | `app.js` `renderScenes`/`duplicateScene`/`addScene` | cena: id, durationMs, mediaId, caption, title, narration, narrativeFunction, motionIntent, sourceStartMs | Seleção por **índice** (`selectedSceneIndex`) | Jornadas | Seleção externa por **ID estável** resolvendo o índice |
| Timeline da montagem (chips início→fim, corte, enquadramento) | B | `app.js` `renderAssemblyTimeline` (`#v-assembly-timeline`) | durações do draft | Só existe em Vídeos; sem durações proporcionais | Jornada guiada (via Vídeos) | Fase avançada espelha segmentos reais |
| Enquadramento por destino (fit/fill, centro, zoom) | A | `app.js` `getSceneFraming`/`renderFramingEditor` | framing por perfil | Canvas 320×220/225×400 fixos | Astryx browser | Camada “enquadramento” derivada (leitura) |
| Preview da montagem (job + player) | A | `app.js` `startVideoPreviewRender`/`renderVideoPreviewState`; endpoints preview-render/status | fingerprint vs draft | Estados espalhados; guiado já distingue plano x audiovisual | Guiado passo 5 | Painel avançado reporta o estado real do badge |
| Preview de plano + frame canvas | A | `index.html#sec-preview`, `/api/video/frame-info` | plano sem FFmpeg | Não é reprodução audiovisual | Guiado passo 5 | Diferenciado explicitamente no workspace |
| Planejamento (briefing, cenas, cards, canais, aplicação) | A | `planning.js`, `studio_planning.py` | PlanningSuggestion v1, `videoScenes` | Cenas do planejamento ≠ draft até aplicar | Suítes planning/criativo | Avançado não duplica; usa draft aplicado |
| Mídias (biblioteca, importar gravação MP4, metadados) | A | `media.js`, seção Mídias | catálogo do trabalho (ids estáveis) | Sem download automático (correto) | Jornadas | Select reutiliza `draft.media` |
| Presets comerciais (biblioteca, instância, slots/campos) | A | `presets.js`, platform `preset-*` | preset versionado + instância por revisão | Durações autorais das cenas do preset | Prova presets (CI) | Painel mostra vínculo; duração bloqueada com preset |
| Fila/D5/congelamento/exportação | A | `studio_queue.py`, Revisão & Entrega | job congelado por destino | — | Jornadas, suíte fila | Único caminho do render avançado |
| Validação determinística (servidor) | A | platform + `studio_review.py` | contratos + guardrails | — | Platform/smoke/fast | Tratamento de erros existente; sem 2º validador |
| Carrossel e Motion | A | `index.html#mode-carousel/#mode-motion`, app.js | CarouselRequest/MotionPlan | Fora do escopo da timeline de vídeo | Astryx browser | Regressão apenas |
| Editor nativo HyperFrames (timeline/layers tipo Premiere) | E | — (0.9.103 não expõe editor visual de composição) | — | Não existe na versão fixada | Inventário HF-004 | **Não** simular; timeline é projeção dos contratos |
| Variáveis de preset (`data-var-*`, `--variables-file`) | C | runtime HF + painel de instância | campos/slots do preset | Edição fina fica no painel de presets | Prova presets | Inspector avançado não duplica; só vincula |
| Undo/redo completo | D | histórico de sugestões apenas | — | Sem undo global de draft | — | v1: salvar/descartar via fluxo atual + “desfazer ajuste” do framing |
| Drag-and-drop de timeline | F | — | — | Reordenação já existe por ↑/↓ | — | Fora da v1; controles explícitos bastam |

## Lacunas que esta missão fecha (sem duplicar componentes)

1. `advanced` sem identificação visual nem workspace — formalizar painel
   `Modo avançado` sobre draft/preview/validação/exportação existentes.
2. Seleção de cena por índice volátil entre componentes — resolução por **ID
   estável** na timeline/lista/propriedades do workspace.
3. Preview sem estado único honesto no contexto de edição — cartão de estado
   derivado do badge real (`v-preview-render-badge`) e do plano.
4. Camadas implícitas — lista derivada dos campos reais da cena (mídia,
   enquadramento, título, legenda, narração TXT), sem estrutura paralela.
5. Aceite do par criativo em duas gravações (risco de parcial em crash) —
   gravação única atômica + replay idempotente + recuperação de legado
   (Checkpoint A, commit próprio).

## Capacidades nativas HyperFrames 0.9.103 efetivamente utilizadas

- Composição/render via `@hyperframes/producer` na fila existente (job congelado).
- Preview de montagem renderizado pelo mesmo grafo (`preview-render`), com
  fingerprint comparado ao draft — distinguido de preview de plano.
- Verificação do artefato por ffprobe (streams/codec/dimensões/duração) e
  manifesto do produtor com hashes por artefato.
- Nenhum editor/timeline/motor de animação paralelo criado; animações expostas
  são apenas `motionIntent` já suportado (`none`, `slow-zoom`) e enquadramento
  fit/fill já existente no editor de Vídeos.

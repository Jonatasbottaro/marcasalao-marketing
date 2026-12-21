# HF-FIRST-05H — Matriz de aceite 3.0 (consolidação operacional + laboratório 06A, 14/12/2026)

Preserva integralmente os 98 critérios da matriz 2.0 da HF-FIRST-05G (texto
abaixo, com os estados então registrados) e adiciona B36–B54 desta missão.
**B06.3 permanece FAIL histórico** (incidente F04 de consumo) — não apagado
nem reclassificado. Skips/NOT RUN nunca contam como aprovação.
Atualização HF-FIRST-05H.1 (14/12/2026): somente B39.3, B43.2, B44.2 e B49.1
reclassificados, com a evidência de navegador descrita no relatório da 05H.1;
cobertura recalculada ao final.

Atualização HF-FIRST-05H.1R zoom (16/12/2026): B49.2 passa de NOT RUN a **BLOCKED**
com causa medida — nenhum mecanismo de zoom real de navegador é aplicável nesta
estação. A cobertura não muda (137/142): BLOCKED não conta como aprovação.
Ver [HF-FIRST-05H1R-ZOOM-B49.2.md](HF-FIRST-05H1R-ZOOM-B49.2.md).

Revisão de 16/12/2026 (segunda rodada): o gate passou a ter contrato de exit
codes 0/1/2/3 (PASS/FAIL/BLOCKED/ERROR), varredura por modo com overflow medido
em cada um, e testes próprios em `tools/tests/test_studio_zoom_proof_05h1r.py`.
B49.2 **permanece BLOCKED**: nenhum estado de zoom foi comprovado, então nada é
promovido a PASS.

Revisão independente da PR #78 (16/12/2026): corrigido o tratamento do estado
100% (estado neutro confirmado e varrido, não "zoom aplicado"), o caminho de
`PLAYWRIGHT_BROWSERS_PATH` em worktrees, o envio de `SendInput` sem foco
confirmado, a inelegibilidade explícita do DSF, o exit 3 em falha de importação
e o dppx relativo à baseline no Firefox. A suíte do gate passa a **48 testes**.
A prova real nesta estação continua **BLOCKED** (exit 2): `SendInput` retorna 0,
DSF não é zoom de página e o Firefox inicia mas ignora a preferência de zoom.

Revisão final (16/12/2026): `layout.css.devPixelsPerPx` passou a **diagnóstico**.
A documentação do Firefox separa escala de DPI (pref, afeta chrome e conteúdo)
de zoom de página (`ZoomManager.setZoomForBrowser`); a preferência não demonstra
o zoom exigido por B49.2 e, nesta estação, sequer altera dpr/viewport. O
agregado ignora mecanismo com `elegivel: false` mesmo se ele se declarar
aplicado, e a suíte passou a cobrir o caminho positivo completo (PASS com exit 0
por dublês) e resultado antigo de execução interrompida.

Atualização 21/12/2026: B49.2 = **PASS** com zoom de página real em Chromium via
`chrome.tabs.setZoom` (extensão temporária mínima em `tools/zoom-ext/`, perfil
isolado). 100–200% × 4 modos, overflow 0, dpr e viewport CSS mudando juntos.
Suíte do gate: **57 testes**. Cobertura: **138 PASS / 142 = 97,2%** (FAIL 1
histórico, BLOCKED 0, NOT RUN 3). Ver [HF-FIRST-05H1R-ZOOM-B49.2.md](HF-FIRST-05H1R-ZOOM-B49.2.md).

## Estados atualizados dos critérios herdados (mudanças na 05G)

| ID | Antes (05F) | Agora | Evidência |
|---|---|---|---|
| B06.2 | NOT RUN | NOT RUN | Aceite real provado em cópia isolada; original do titular intocado por desenho |
| B10.3 | NOT RUN | **PASS** | Prova com dois contextos (C01/C03/C05/C09) |
| B14.2 | BLOCKED | **PASS** | R1 Multitrack via HyperFrames após `frame.md` (item `item-14207c31cc`) |
| B16.3 | BLOCKED | **PASS** | R1: manifesto integral 2/2 + sha do manifesto == fila |
| B18.3 | NOT RUN | **PASS** (automatizado) | Firefox e WebKit executados; dispositivo físico segue NOT RUN em B30.4 |
| B19.2 | NOT RUN | **PASS** | Baseline quantitativa medida (medianas/p95, 1/5/10 cenas) |
| B24.2 | BLOCKED | **PASS** | Multitrack HyperFrames homologado (R1) |

## Grupos novos

### B25 — Controle centralizado de IA
| ID | Critério | Estado |
|---|---|---|
| B25.1 | Política explícita external/offline/stub-only no transporte único | PASS |
| B25.2 | Bloqueio antes da transmissão (transporte espião observa 0 envios externos) | PASS |
| B25.3 | Orçamento atômico sob concorrência (10 threads, limite 3 → exatamente 3) | PASS |
| B25.4 | Orçamento persistente entre instâncias; inválido falha fechado | PASS |

### B26 — Isolamento de testes
| ID | Critério | Estado |
|---|---|---|
| B26.1 | Conexão salva com precedência não desvia do stub (ambiente/policy) | PASS |
| B26.2 | Config legada salva não desvia (isolada por arquivo + endpoint asseverado) | PASS |
| B26.3 | Variáveis herdadas não furam a política (fail-closed) | PASS |
| B26.4 | Falhas do stub (timeout/inválido/429/503) tratadas sem fallback real | PASS |
| B26.5 | Duas provas simultâneas não se contaminam (stores temporários por execução) | PASS |
| B26.6 | Regressão F04: suítes/jornadas finais com **zero** chamadas reais (contagem de Conexões inalterada após limpeza) | PASS |

### B27 — HyperFrames Multitrack Hub
| ID | Critério | Estado |
|---|---|---|
| B27.1 | `frame.md` do tenant criado a partir dos tokens reais (sem inventar promessas) | PASS |
| B27.2 | Prontidão exige conteúdo/JSON válido (negativas com fixtures) | PASS |
| B27.3 | Marca Salão segue pronta; nenhum diretório compartilhado | PASS |

### B28 — Transições completas multimarca
| ID | Critério | Estado |
|---|---|---|
| B28.1 | 12 combinações direcionais enumeradas e executadas (MS 6/6, MTH 6/6) | PASS |
| B28.2 | Preservação campo a campo em cada direção (briefing/cenas/preset/draft/histórico) | PASS |

### B29 — Concorrência entre sessões
| ID | Critério | Estado |
|---|---|---|
| B29.1 | C01: base defasada recusada com conflito visível; edição alheia preservada | PASS |
| B29.2 | C03: troca de modo vs. salvamento defasado — conflito sem sobrescrita | PASS |
| B29.3 | C05: aceite duplicado do mesmo par é idempotente | PASS |
| B29.4 | C09: enqueues repetidos geram itens distintos rastreáveis (fila parada, sem render) | PASS |

### B30 — Compatibilidade de navegadores
| ID | Critério | Estado |
|---|---|---|
| B30.1 | Chromium automatizado (jornadas completas) | PASS |
| B30.2 | Firefox automatizado (jornada de modos) | PASS |
| B30.3 | WebKit automatizado (jornada de modos) | PASS |
| B30.4 | Dispositivo físico Android/iPhone | NOT RUN (sem dispositivo; emulação ≠ físico) |

### B31 — Benchmark e estabilidade
| ID | Critério | Estado |
|---|---|---|
| B31.1 | Baseline quantitativa (open/save/switch/overview × 1/5/10 cenas, mediana+p95) | PASS |
| B31.2 | Ciclos repetidos (50 switches, 20 saves, 20 opens) sem crescimento entre tamanhos | PASS |

### B32 — Inicialização simplificada
| ID | Critério | Estado |
|---|---|---|
| B32.1 | Launcher sobe o Studio e aguarda readiness real | PASS |
| B32.2 | Segunda abertura detecta instância ativa sem duplicar | PASS |
| B32.3 | Encerramento limpo da árvore (porta liberada) | PASS |

### B33 — Recuperação e arquivos históricos
| ID | Critério | Estado |
|---|---|---|
| B33.1 | Inventário doctor classificado (84 ausentes intencionais/não versionados; 0 órfãos após realocação da evidência) | PASS |
| B33.2 | Evidências históricas preservadas e reabertas (hashes conferidos) | PASS |

### B34 — Integridade integral da entrega
| ID | Critério | Estado |
|---|---|---|
| B34.1 | R1 Multitrack: hashes esperados = verificados = coincidentes (2/2) | PASS |
| B34.2 | Manifesto preservado confere com fila e attempt (`f6a865ae…` na 04F.1; `a25d628d…` na R1) | PASS |
| B34.3 | VIDEO CLEAN + marcador editado + sem vazamento da outra marca | PASS |

### B35 — Guia operacional e portabilidade
| ID | Critério | Estado |
|---|---|---|
| B35.1 | Guia do titular com comandos reais (iniciar/saúde/modos/salvar/fila/entregas) | PASS |
| B35.2 | Auxiliares confinados à raiz; portabilidade entre estações (git-common-dir) | PASS |

## Grupos novos da HF-FIRST-05H + HF-FIRST-06A (B36–B54)

### B36 — Painel de consumo e limites persistentes de IA
| ID | Critério | Estado |
|---|---|---|
| B36.1 | Limites por execução/dia (America/Sao_Paulo)/mês/trabalho/marca persistentes (`studio_ai_limits`), reserva atômica sob concorrência | PASS |
| B36.2 | `0` explícito bloqueia; ausente/`null` não limita; inválido falha fechado (arquivo ilegível → `AI_LIMITS_UNAVAILABLE`) | PASS |
| B36.3 | Mais restritivo vence: limite da interface nunca amplia política/orçamento de ambiente ou de teste | PASS |
| B36.4 | Painel em Conexões mostra política, orçamento de ambiente, uso no dia/mês e persiste sem zerar contadores | PASS |

### B37 — Idempotência da fila vinculada à operação
| ID | Critério | Estado |
|---|---|---|
| B37.1 | Chave vinculada à impressão do snapshot (trabalho/modalidade/perfil/hash da versão); reenvio idêntico devolve o lote existente | PASS |
| B37.2 | Mesma chave com conteúdo diferente → `IDEMPOTENCY_KEY_CONFLICT`, sem criar duplicado | PASS |
| B37.3 | Sem reuso da mesma chave, novo enqueue é produção deliberada distinta (contrato C09/test_08); retry/duplo clique reusa a chave da tentativa no cliente e o servidor garante chave↔conteúdo | PASS |
| B37.4 | Concorrência (6 threads, mesma operação) cria um único lote; compatibilidade com a suíte existente da fila | PASS |

### B38 — Concorrência de sessões (extensão)
| ID | Critério | Estado |
|---|---|---|
| B38.1 | C01/C03/C05/C09 repetidos em navegador (Chromium, dois contextos) após as mudanças da missão | PASS |
| B38.2 | Conflito otimista de salvamento `baseVersion/baseUpdatedAt` sem sobrescrita silenciosa (teste dirigido) | PASS |
| B38.3 | Reservas concorrentes de limite de IA respeitam o teto (10 threads, limite 3) | PASS |

### B39 — Recuperação de rascunho pendente
| ID | Critério | Estado |
|---|---|---|
| B39.1 | Rascunho não salvo fica só no navegador (localStorage), nunca aplicado automaticamente ao abrir versão mais nova | PASS |
| B39.2 | Ações explícitas Recuperar / Manter atual / Descartar; salvamento com sucesso limpa o pendente | PASS |
| B39.3 | Prova dedicada em navegador do aviso e das três ações | PASS (05H.1: R01–R07 em Chromium/Firefox/WebKit) |

### B40 — Histórico de versões e restauração
| ID | Critério | Estado |
|---|---|---|
| B40.1 | Cada salvamento guarda snapshot da versão anterior (retenção de 50), sem segredos | PASS |
| B40.2 | Restaurar cria **nova** versão (histórico nunca sobrescrito) e volta o conteúdo restaurado | PASS |
| B40.3 | Painel “Versões” lista e restaura a partir da barra do trabalho | PASS |

### B41 — Duplicação e variantes
| ID | Critério | Estado |
|---|---|---|
| B41.1 | Duplicar cria novo ID com vínculo de origem; não copia credenciais, fila nem entregas | PASS |
| B41.2 | Candidata B do laboratório é variante real por duplicação da A, com roteiro distinto | PASS |

### B42 — Biblioteca de produções
| ID | Critério | Estado |
|---|---|---|
| B42.1 | Lista de trabalhos com filtros por texto (nome/id/projeto), marca, modo de produção e motor | PASS |
| B42.2 | Filtro sem correspondência devolve lista vazia (sem erro) | PASS |

### B43 — Comparação de candidatas (avaliação local)
| ID | Critério | Estado |
|---|---|---|
| B43.1 | Comparação somente leitura via API (`/api/works/compare`) com metadados, resumo de entrega e avaliação salva; `evaluationIsCommercialApproval=false` | PASS |
| B43.2 | Tela dedicada de comparação dentro do Studio | PASS (05H.1: aba “Comparar candidatas” + prova C) |

### B44 — Checklist pré-render consolidado
| ID | Critério | Estado |
|---|---|---|
| B44.1 | Checklist APROVADO/ATENÇÃO/BLOQUEADO (marca/motor, cenas, duração, mídias, perfis, modo clean, duplicidade ativa) com destinos | PASS |
| B44.2 | Prova dedicada em navegador do botão “Pré-render” | PASS (05H.1: prova P, incl. falha de API) |

### B45 — Desempenho e memória
| ID | Critério | Estado |
|---|---|---|
| B45.1 | Baseline repetida após a missão: medianas planas em 1/5/10 cenas (~0,95–1,1 s; sem regressão sobre a 05G) | PASS |
| B45.2 | Instanciação do Studio (n=3) e prontidão medidas; working set/tracemalloc registrados | PASS |
| B45.3 | Evidências em `.workspace/benchmarks/hf05h/`; baseline original da 05G preservada e restaurada após a rodada | PASS |

### B46 — Centro de saúde do ambiente
| ID | Critério | Estado |
|---|---|---|
| B46.1 | `/api/health-center` agrega prontidão, HyperFrames, política de IA, fila e trabalhos — só local, sem segredos | PASS |
| B46.2 | Painel “Saúde do ambiente” no cabeçalho renderiza os checks | PASS |

### B47 — Launcher e portabilidade
| ID | Critério | Estado |
|---|---|---|
| B47.1 | Launcher distingue Studio pronto, Studio presente não pronto, outro serviço e serviço ausente (sem encerrar processos) | PASS |
| B47.2 | TEMP/TMP do processo filho forçados para dentro da raiz; log rotacionado em `.workspace/logs/launcher/` | PASS |

### B48 — Reconciliação de arquivos (doctor)
| ID | Critério | Estado |
|---|---|---|
| B48.1 | 84 arquivos declarados ausentes reconciliados item a item (CSV): mídia não versionada de campanhas antigas; origem/impacto/recuperabilidade registrados | PASS |
| B48.2 | Nenhuma mídia fabricada e nenhum manifesto editado para ocultar o aviso; doctor segue `ok=true` com avisos visíveis | PASS |

### B49 — Passagem visual Astryx
| ID | Critério | Estado |
|---|---|---|
| B49.1 | Varredura visual por viewport (360–1920 px) nos modos do Studio | PASS (05H.1 automatizado: 9 viewports × 3 navegadores, overflow 0) |
| B49.2 | Estados de zoom do navegador (100–200%) nos modos do Studio | PASS (21/12/2026: zoom de página real em Chromium 160.0.8195.19 via `chrome.tabs.setZoom` — extensão temporária `tools/zoom-ext/` em perfil isolado; 100–200% × 4 modos, overflow 0, dpr e viewport CSS mudando juntos; Firefox/WebKit sem mecanismo de zoom de página exposto ao gate, fora do escopo; ver [HF-FIRST-05H1R-ZOOM-B49.2.md](HF-FIRST-05H1R-ZOOM-B49.2.md)) |

### B50 — Laboratório: candidata A (R1)
| ID | Critério | Estado |
|---|---|---|
| B50.1 | A renderizada pela fila HyperFrames (preset real, sem IA), VIDEO CLEAN (1 vídeo, 0 áudios, 1080×1920, 14 s) | PASS |
| B50.2 | MP4/manifesto/narração/ffprobe/frames/contact-sheet preservados; hashes 2/2 recomputados | PASS |

### B51 — Laboratório: candidata B por variante (R2)
| ID | Critério | Estado |
|---|---|---|
| B51.1 | B criada por duplicação da A e renderizada com roteiro problema/solução distinto | PASS |
| B51.2 | Evidência preservada e hashes 2/2 recomputados (MP4 independente conferido) | PASS |

### B52 — Laboratório: candidata C planejada
| ID | Critério | Estado |
|---|---|---|
| B52.1 | C registrada apenas como plano (`PLANNED_NOT_RENDERED`), sem gasto de render | PASS |

### B53 — Galeria local de avaliação
| ID | Critério | Estado |
|---|---|---|
| B53.1 | Galeria autocontida em `.workspace/creative-lab/hf06a/` com players, contact-sheets e campos humanos vazios (sem notas inventadas) | PASS |

### B54 — Governança da missão
| ID | Critério | Estado |
|---|---|---|
| B54.1 | Zero chamadas reais de IA (stub-only + orçamento 0 + stores isolados); renders contabilizados (2 sucessos + 2 falhas de ambiente sem MP4, dentro do teto de 4) | PASS |
| B54.2 | Nenhuma publicação, agendamento, anúncio ou escrita em store real de conexão | PASS |

## Cobertura

- Herdados da 2.0 (98): PASS 94 · FAIL 1 (B06.3 histórico) · BLOCKED 0 · NOT RUN 3 (B06.2, B24.3, B30.4).
- Novos desta missão (B36–B54 + B49.2, 44 critérios): PASS 43 (B39.3/B43.2/B44.2/B49.1 reclassificados **somente** com a evidência da HF-FIRST-05H.1: `ci_studio_hf05h1_browser_proof.py` em Chromium/Firefox/WebKit) · BLOCKED 1 (B49.2 zoom: bloqueio de ambiente medido, não defeito de produto).
- **Total: 138 PASS / 142 critérios = 97,2%** (FAIL 1 histórico, BLOCKED 0, NOT RUN 3: B06.2, B24.3, B30.4). NOT RUN e BLOCKED nunca contam como aprovação; nenhum outro critério foi reclassificado.
- Técnica (B01–B16 + B25–B29 + B34 = 69): 67/69 = **97,1%**.
- Operacional (B17–B22 + B30–B33 = 22): 21/22 = **95,5%**.
- Governança (B23 + B35 = 4): 4/4 = **100%** (com a ressalva de cota do revisor registrada em B23.2).
- Comercial (B24 = 3): 2/3 = **66,7%** (aprovação da campanha é decisão do titular, não defeito técnico).

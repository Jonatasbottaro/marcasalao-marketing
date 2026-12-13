# HF-FIRST-05G — Matriz de aceite 2.0 (13/12/2026)

Preserva os 63 critérios da matriz 05F (com estados atualizados) e adiciona
B25–B35. **B06.3 permanece FAIL histórico** (incidente F04 de consumo) — não
apagado nem reclassificado.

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

## Cobertura

- Herdados (63): PASS 60 · FAIL 1 (B06.3 histórico) · BLOCKED 0 · NOT RUN 2 (B06.2, B24.3).
- Novos (35): PASS 34 · NOT RUN 1 (B30.4 dispositivo físico).
- **Total: 94 PASS / 98 critérios = 95,9%** (FAIL 1, BLOCKED 0, NOT RUN 3).
- Técnica (B01–B16 + B25–B29 + B34 = 69): 67/69 = **97,1%**.
- Operacional (B17–B22 + B30–B33 = 22): 21/22 = **95,5%**.
- Governança (B23 + B35 = 4): 4/4 = **100%** (com a ressalva de cota do revisor registrada em B23.2).
- Comercial (B24 = 3): 2/3 = **66,7%** (aprovação da campanha é decisão do titular, não defeito técnico).

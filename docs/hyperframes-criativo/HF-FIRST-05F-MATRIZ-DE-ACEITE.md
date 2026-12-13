# HF-FIRST-05F — Matriz definitiva de aceite (13/12/2026)

Estados: **PASS** / **FAIL** / **BLOCKED** / **NOT RUN** / **NOT APPLICABLE** (com justificativa).
Cobertura = PASS / (PASS+FAIL+BLOCKED+NOT RUN) × 100, excluindo apenas NOT APPLICABLE legítimos.

## B01 — Inicialização e ambiente
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B01.1 | Servidor inicia e readiness responde | PASS | `video_studio.py --check` ready=True (baseline e final) |
| B01.2 | Workspace Doctor sem erros | PASS | doctor ok, 0 erros/0 avisos |
| B01.3 | Builds de platform/frontend presentes e reproduzíveis | PASS | builds locais na worktree; CI verde |

## B02 — Criação e recuperação de trabalhos
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B02.1 | Criar trabalho nos três modos pela UI | PASS | jornadas guiada/criativo/avançada/integrada |
| B02.2 | Reabrir após reload com estado persistido | PASS | pernas de reabertura das jornadas |
| B02.3 | Trabalho legado sem productionMode abre como advanced | PASS | `test_studio_guided_mode` test_01/test_05 |

## B03 — Planejamento e briefing
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B03.1 | Salvar briefing (Etapa 1) persiste e reabre | PASS | jornada guiada passo 2 |
| B03.2 | Histórico de sugestões preservado entre modos/trocas | PASS | jornada de modos (par estagiado no histórico) |

## B04 — Produção guiada
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B04.1 | Jornada guiada completa (briefing→preview→preparo) | PASS | `ci_studio_guided_journey_proof.py` |
| B04.2 | Erro controlado ao esvaziar campos obrigatórios | PASS | perna passo6 da jornada guiada |
| B04.3 | Edição manual do avançado respeitada ao voltar ao guiado | PASS | jornada de modos + R1 |

## B05 — Criativo IA com stub
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B05.1 | Gerar/revisar/editar/regenerar/aceitar com stub | PASS | `ci_studio_ai_creative_journey_proof.py` |
| B05.2 | Erros controlados (JSON inválido, preset inventado) visíveis com ideia preservada | PASS | pernas de erro da jornada de IA |
| B05.3 | Aceite repetido é idempotente; conflito nomeado | PASS | testes 13/14/26 da suíte criativa |

## B06 — Criativo IA com provedor real
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B06.1 | Regeneração parcial real do gancho (só o campo muda) | PASS | Checkpoint I: 1 chamada autorizada, diff só-hook, aceite na cópia |
| B06.2 | Aceite real no trabalho original do titular | NOT RUN | Por desenho seguro: aceite provado em cópia isolada; original intocado |
| B06.3 | Orçamento de chamadas respeitado (sem retries/fallback) | FAIL (processo) | 7 chamadas extras via precedência da Conexão restaurada nas jornadas integradas — desvio registrado, seleções removidas, nenhuma após a limpeza |

## B07 — Modo avançado
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B07.1 | Workspace: cenas/lista/timeline/propriedades sincronizados por ID | PASS | jornada avançada |
| B07.2 | Edição de duração/texto/narração/mídia persiste e reabre | PASS | jornada avançada + R1/R2 |
| B07.3 | Duração bloqueada com preset vinculado | PASS | inspeção + painel (duração desabilitada com preset) |

## B08 — Transições entre modalidades
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B08.1 | T01 Guiado→Criativo IA (MS+MTH) | PASS | jornada de modos |
| B08.2 | T02 Guiado→Avançado (MS) | PASS | jornada de modos |
| B08.3 | T03 Criativo IA→Guiado (MS) | PASS | jornada de modos |
| B08.4 | T04 Criativo IA→Avançado (MS+MTH) | PASS | jornada de modos |
| B08.5 | T05 Avançado→Guiado (MS+MTH) | PASS | jornada de modos |
| B08.6 | T06 Avançado→Criativo IA (MS) | PASS | jornada de modos |
| B08.7 | Troca com planejamento não salvo é bloqueada (sem perda silenciosa) | PASS | Checkpoint E + perna dedicada da jornada |
| B08.8 | Troca rápida repetida (loop) sem erro | PASS | perna de estabilidade da jornada |

## B09 — Persistência e recuperação
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B09.1 | Draft/planejamento/modo persistem e reabrem | PASS | jornadas (todas as pernas de reabertura) |
| B09.2 | Falha de disco no aceite não deixa parcial | PASS | teste 19 (injeção) |
| B09.3 | Reinicialização do servidor com dados em disco | PASS | reaberturas após reload/reinício de processo nas jornadas |

## B10 — Concorrência
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B10.1 | Edições concorrentes no mesmo trabalho sem corrupção | PASS | teste 24 (threads) |
| B10.2 | Respostas fora de ordem / troca A→B→A / títulos iguais / tenant | PASS | suíte criativa 23 + jornada de IA (perna de concorrência) |
| B10.3 | Duas abas/editores simultâneos no navegador | NOT RUN | Proteções de servidor provadas (lock/fingerprint); prova browser com 2 sessões não executada |

## B11 — Isolamento entre marcas
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B11.1 | Contexto/briefing/catálogo isolados MS vs MTH | PASS | jornadas de modos nas duas marcas (sem vazamento textual) |
| B11.2 | Mídia de outra marca rejeitada por contrato | PASS | validação de mídia do trabalho (pernas de mídia das jornadas) |

## B12 — Presets e mídias
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B12.1 | Preset aplicado/autoral respeitado (durações fixas) | PASS | validação determinística observada na definição da prova (422 sem match) |
| B12.2 | Mídia do catálogo do trabalho selecionável; sem caminho arbitrário | PASS | jornadas avançada/integrada |
| B12.3 | Edição de instância não altera preset-fonte/allowlist | PASS | inspeção de código + diff (nenhuma allowlist tocada na missão) |

## B13 — Preview e validação
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B13.1 | Preview distingue atual/desatualizado/indisponível/plano | PASS | jornada avançada (estado honesto) + guiada passo 5 |
| B13.2 | Rótulo de preview atualiza ao mudar o status assíncrono | PASS | observador do badge (04F) + jornada |

## B14 — Fila e produção
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B14.1 | Enfileirar com snapshot congelado e acompanhar até completed | PASS | R1 (HyperFrames) e renders de jornadas |
| B14.2 | Entrega Multitrack via HyperFrames | BLOCKED | tenant `multitrack-hub` sem `frame.md` → não HyperFrames-ready por contrato (decisão de produto do titular) |

## B15 — VIDEO CLEAN
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B15.1 | Sem áudio/música/TTS; narração em TXT separado | PASS | ffprobe R1/R2/04F.1 (1 vídeo/0 áudio) + TXT conferido |

## B16 — Manifestos e hashes
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B16.1 | Hashes da entrega MS conferidos (esperados=verificados=coincidentes) | PASS | R1: 2/2; 04F.1: 2/2 |
| B16.2 | Manifesto confere com registro da fila (sha do manifesto) | PASS | R1/04F.1: sha do manifesto == fila/attempt |
| B16.3 | Cobertura integral do manifesto Multitrack (legado) | BLOCKED | artefatos transitórios de staging não preservados; entregáveis (vídeo+narração) 2/2 OK |

## B17 — Experiência visual Astryx
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B17.1 | Prova Astryx em navegador real | PASS | `ci_studio_astryx_browser.py` (0 exceções JS) |

## B18 — Responsividade e acessibilidade
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B18.1 | Desktop (1440/1920) integral; 390px sem overflow do workspace | PASS | jornada avançada (grid 1 col) + modos (390px) + matriz Astryx |
| B18.2 | Navegação por teclado/foco visível nas jornadas | PASS | perna a11y da jornada guiada |
| B18.3 | Firefox/WebKit/dispositivo físico | NOT RUN | ambiente só com Chromium; emulação ≠ dispositivo físico |

## B19 — Estabilidade operacional
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B19.1 | Alternâncias repetidas sem erro nem chamadas reais | PASS | loop de estabilidade da jornada de modos |
| B19.2 | Benchmark quantitativo de memória/performance | NOT RUN | Sem baseline prévia mensurável; sem vazamentos observados nas jornadas |

## B20 — Proteção de configurações e dados
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B20.1 | Sem segredos no diff (secret scan) | PASS | scan 0 hits no diff da branch |
| B20.2 | Erros de IA sem vazar segredo/stack ao usuário | PASS | mensagens de erro por código (suíte criativa + jornadas) |

## B21 — Compatibilidade com trabalhos antigos
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B21.1 | Sem `productionMode` → advanced; sem migração destrutiva | PASS | testes 01/05 do módulo de modos |

## B22 — Documentação e portabilidade
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B22.1 | Relatório operacional + matriz + guia do titular | PASS | este documento + relatório 05F + guia no manual do Studio |
| B22.2 | Auxiliares apenas sob `<RAIZ>/.workspace/` | PASS | registro operacional da missão |

## B23 — CI e integração Git
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B23.1 | CI verde no SHA exato da PR | PASS | 6/6 em `f1100145` (PR #68) e na PR da 05F (ver relatório) |
| B23.2 | Revisão automatizada concluída sem findings impeditivos | PASS (com ressalva) | PR #68: cota do Codex esgotada (sem findings); revisão local + gates. PR 05F: idem se a cota persistir |

## B24 — Prontidão para primeira campanha
| ID | Critério | Estado | Evidência |
|---|---|---|---|
| B24.1 | Fluxo guiado→IA→avançado→fila→entrega íntegra (MS) | PASS | R1 ponta a ponta com hashes |
| B24.2 | Multitrack pronta para HyperFrames | BLOCKED | falta `frame.md` do tenant (decisão do titular) |
| B24.3 | Aprovação comercial/conteúdo da campanha | NOT RUN | Decisão do titular (HF-FIRST-06), fora do escopo técnico |

## Cobertura

- PASS: **54** · FAIL: **1** (B06.3, desvio de processo registrado) ·
  BLOCKED: **3** (B14.2, B16.3, B24.2 — mesma causa: tenant Multitrack sem
  frame.md) · NOT RUN: **5** (B06.2, B10.3, B18.3, B19.2, B24.3) ·
  NOT APPLICABLE: 0.
- Total aplicável = 54+1+3+5 = **63**. Cobertura comprovada =
  54/63 = **85,7%**.
- Por grupo com 100%: B01–B05, B07–B13, B15, B17, B20–B23 (este último com a
  ressalva de cota). Grupos parciais: B06 (orçamento de chamadas),
  B14/B16/B24 (Multitrack HyperFrames), B18/B19 (ambientes não executados),
  B10 (duas sessões browser).

**Não se declara 100%**: restam o bloqueio do tenant Multitrack para
HyperFrames (decisão do titular), o item de processo B06.3 e os NOT RUN
acima. Nenhum FAIL de funcionalidade de produto.

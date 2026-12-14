# HF-FIRST-05H — Relatório de consolidação operacional (14/12/2026)

Base: `main` 6dfb2629 · Branch: `feat/hf-first-05h-professional-operations` ·
Worktree: `.workspace/worktrees/hf05h` · **Zero chamadas reais de IA** ·
**Nenhuma publicação, agendamento ou anúncio.**

## Veredito por área

| Área | Veredito | Evidência principal |
|---|---|---|
| Painel/limites de IA | APROVADO (automatizado) | `test_studio_ai_limits.py` (13 testes), painel em Conexões |
| Idempotência da fila | APROVADO (automatizado) | `test_studio_queue_idempotency_05h.py` (6) + suíte existente test_01 |
| Concorrência entre sessões | APROVADO (Chromium) | Prova C01/C03/C05/C09 repetida + teste de conflito de salvamento |
| Recuperação de rascunho pendente | PARCIAL | Implementado e ligado ao abrir/salvar; prova dedicada de navegador NOT RUN (B39.3) |
| Versões/restauração | APROVADO (automatizado) | `test_studio_operations_05h.py` (7 testes), painel “Versões” |
| Duplicação/variantes | APROVADO | Funcionalidade existente exercitada no laboratório 06A (candidata B) |
| Biblioteca/filtros | APROVADO (automatizado) | `list_works` com filtros testados |
| Comparação de candidatas | PARCIAL | API testada; tela dedicada no Studio NOT RUN (B43.2) — galeria do lab cobre a comparação local |
| Checklist pré-render | APROVADO (API) | Endpoint testado (APROVADO/BLOQUEADO); prova dedicada do botão NOT RUN (B44.2) |
| Desempenho/memória | APROVADO | Baseline plana 1/5/10 cenas; `perf-extended.json` (working set ~35 MB) |
| Centro de saúde | APROVADO | `/api/health-center` testado; painel no cabeçalho |
| Launcher/portabilidade | APROVADO | `test_launcher_05h.py` (4); TEMP dentro da raiz; log rotacionado |
| Arquivos/doctor | APROVADO | 84 ausentes reconciliados item a item; 0 erros; avisos preservados |
| Passagem visual Astryx | NOT RUN | Sem varredura 360–1920 px nesta missão (B49.1) |

## O que mudou

- **IA (Fases B/C):** novo `tools/studio_ai_limits.py` — limites persistentes
  por execução, dia (America/Sao_Paulo), mês, trabalho e marca, com reserva
  atômica e falha fechada; `0` é limite explícito (≠ ausente). O transporte
  (`llm_adapter.enforce_ai_policy`) combina ambiente/interface pelo mais
  restritivo. Painel “Consumo e limites de IA” em Conexões sobre o histórico
  existente; salvar não zera contadores.
- **Fila (Fase E):** `enqueue_batch` vincula a chave à impressão dos snapshots
  congelados (trabalho/modalidade/perfil/hash da versão). Mesmo conteúdo →
  lote existente; mesma chave com conteúdo diferente →
  `IDEMPOTENCY_KEY_CONFLICT`; sem reuso da mesma chave, novo enqueue segue
  produção deliberada distinta (contrato C09/test_08). É o contrato que o
  duplo clique/retry já exercitava no
  cliente (`lastEnqueueAttempt`), agora garantido no servidor.
- **Concorrência (Fase F):** prova existente C01/C03/C05/C09 repetida em
  Chromium; novo teste dirigido de conflito otimista `baseVersion`.
- **Recuperação (Fase G):** rascunho não salvo guardado só no navegador
  (`localStorage`, por trabalho, com a base sobre a qual foi editado). Ao
  abrir versão mais nova, o Studio **não aplica nada sozinho**: oferece
  Recuperar / Manter atual / Descartar. Salvar com sucesso limpa o pendente.
- **Versões (Fase H):** cada salvamento fotografa a versão anterior em
  `versions/v<N>.json` (retenção 50, sem chaves de segredo). Restaurar grava
  como **nova** versão — o histórico nunca é sobrescrito.
- **Biblioteca/comparação/checklist (Fases I–L):** `/api/works` aceita
  `q/tenantId/productionMode/renderer`; `/api/works/compare` devolve
  candidatas lado a lado com avaliação local explicitamente **não comercial**
  (`evaluationIsCommercialApproval=false`); `/api/works/preflight-check`
  consolida APROVADO/ATENÇÃO/BLOQUEADO com destinos na interface.
- **Saúde/launcher/perf (Fases M–O):** `/api/health-center` (só verificações
  locais); launcher distingue os quatro estados de porta, força TEMP/TMP do
  filho para `.workspace/tmp/launcher-temp` e rotaciona o log; baseline de
  desempenho repetida (medianas ~0,95–1,1 s planas) e medição estendida de
  instanciação/memória em `.workspace/benchmarks/hf05h/`.
- **Arquivos (Fase Q):** doctor pós-missão: 0 erros, 85 avisos — 84 são
  mídias declaradas e ausentes em `archives/` (não versionadas; `.workspace/`
  não sincroniza entre estações) e 1 é higiene de tmp/worktree. Reconciliação
  item a item em `.workspace/logs/hf05h/archives-reconciliation.csv`:
  recuperável apenas da estação/backup original; impacto restrito à
  integridade histórica de archives; nenhuma mídia fabricada e nenhum
  manifesto editado para ocultar o aviso.

## Contabilidade da missão

- Chamadas reais de IA: **0** (política stub-only, orçamento 0 e stores
  isolados em todas as provas).
- Renders: **2 sucessos** do laboratório 06A + 2 tentativas abortadas no
  arranque do adaptador (código 127 por shell `bash` não resolvido, sem MP4)
  = dentro do teto de 4.
- Testes dirigidos novos: 41 verificações (limites 13, fila 6, operações 7,
  launcher 4, política existente 11) + compatibilidade da suíte da fila
  (test_01) + prova de concorrência em Chromium.
- Matriz **133 PASS / 141 (94,3%)**, FAIL 1 histórico (B06.3), NOT RUN 7
  nomeados (dispositivo físico, aceite real, prova de navegador da
  recuperação, tela de comparação, prova do botão de pré-render e varredura
  visual). NOT RUN nunca é aprovação.

## Riscos residuais declarados

1. Recuperação de pendente e painéis novos têm prova de carga/uso indireta,
   mas não prova dedicada de navegador (B39.3/B43.2/B44.2).
2. Varredura visual Astryx 360–1920 px não executada (B49.1); dispositivo
   físico segue indisponível (B30.4).
3. `updatedAt` mantém resolução de 1 s; a guarda usa também o contador
   monotônico `workVersion` (limitação conhecida, mitigada).
4. O limite “por execução” só acumula quando o chamador informa
   `executionId`; sem contexto, o escopo é a chamada isolada (documentado no
   módulo).

## Merge

Mesclado pelo PR #71 (merge commit `2b447fde` sobre a base funcional
`7761a334`), com CI 8/8 verde no SHA exato após duas correções de integração:
classificação dos testes novos no runner e deduplicação da fila restrita à
mesma chave (contrato C09/test_08). Pós-merge: `main` em fast-forward,
prontidão `ready=true` e testes dirigidos novos verdes no checkout principal.
Branches e worktrees anteriores preservados; nenhuma evidência apagada.

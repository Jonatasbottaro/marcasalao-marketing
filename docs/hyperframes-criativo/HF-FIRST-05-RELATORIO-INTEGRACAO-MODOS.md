# HF-FIRST-05 — Integração dos três modos (12/12/2026)

## Objetivo e resultado

Um mesmo trabalho pode ser refinado entre **guiado**, **Criativo IA** e
**avançado** sem perda de briefing, cenas, preset ou histórico — usando os
três painéis existentes e o mesmo `productionMode`, sem novo modelo de
trabalho, editor, motor, persistência ou fila.

## Contrato de transição

A barra **Modo de produção** (`#sec-mode-switch`, topo do Planejamento)
salva o trabalho pelo fluxo atual (`saveWork`: drafts do editor) e muda
**somente** `productionMode` via salvamento parcial (`POST /api/works/save`),
que o servidor valida — inclusive o gate do Criativo IA (Conexão de texto do
projeto ou `STUDIO_LLM_*` na estação). Drafts, planejamento, preset e
histórico de sugestões não são convertidos nem tocados pela troca.

Comportamento por painel (sem lógica duplicada):

- **Guiado** (`guided.js`): re-renderizado a cada troca via
  `renderGuidedMode`; lê o mesmo draft/briefing já salvos.
- **Avançado** (`advanced.js`): re-renderizado via `renderAdvancedMode`;
  timeline/seleção/propriedades leem o draft corrente.
- **Criativo IA** (`creative.js`): escuta `studio:production-mode-changed`
  e reavalia visibilidade via `refreshStatus`. Proposta estagiada permanece
  no histórico do servidor; edição **não salva** continua não aplicada
  (dirty trava o aceite) — inclusive no retorno ao mesmo trabalho, onde o
  estado visual é preservado por design. A limpeza por vínculo de trabalho
  (03G) segue valendo ao trocar de **trabalho**.

Guardas: uma troca por vez; nenhuma troca durante geração do Criativo IA
(detectada pelo botão); origem por chave estável `id|projeto|tenantId`
conferida após cada `await` (troca de trabalho no meio aborta a atualização
visual sem tocar o trabalho novo); botão do modo atual desabilitado;
Criativo IA desabilitado com explicação quando indisponível para o projeto.

## Compatibilidade

- Trabalhos legados sem `productionMode` seguem lendo como `advanced`.
- Criar trabalho continua igual (seletor de modo na criação); a barra só
  adiciona a troca posterior no mesmo trabalho.
- Nenhuma migração, nenhum campo novo, nenhuma alteração de allowlist/hash.

## Provas

- Servidor (2 testes novos em `test_studio_guided_mode.py`, suíte 8/8):
  salvamento parcial de modo preserva o draft cena a cena; troca para
  `ai-creative` sem LLM habilitado é rejeitada e o modo atual é mantido.
- Navegador `tools/ci_studio_mode_switch_journey_proof.py` (stub local, sem
  chamadas externas nem render): ciclo completo guiado → avançado (edição de
  cena) → guiado (draft persistido) → Criativo IA (proposta gerada pelo stub,
  edição suja travando o aceite) → avançado (nada aplicado; par preservado no
  histórico) → Criativo IA (estado preservado, aceite travado) → avançado →
  reload com modo/briefing/cena persistidos; perna Multitrack de isolamento.
- Regressões no HEAD: platform 1131+7skip (typecheck limpo) · smoke
  **534+1skip** · fast **603+1skip** · jornadas guiada, Criativo IA (stub),
  Astryx e avançada (`--no-render`) verdes. Skips não contam como aprovação.

## Limitações deliberadas

- A troca salva o draft do editor; o **planejamento** só persiste pelos seus
  saves existentes (Etapas 1/2/3) — a barra não inventa um save de
  planejamento implícito.
- Sem sincronização fina entre painéis além da já existente (draft
  compartilhado + re-render); edição simultânea em duas abas segue sob as
  proteções de save/concorrência das missões anteriores.
- `productionMode` continua não sendo autorização de segurança.

## Pendências herdadas

- Regeneração parcial **real** do Criativo IA: 1 chamada autorizada executada
  sobre `hf03-real-ms` (gancho) — provedor respondeu **HTTP 503 UNAVAILABLE**
  (“high demand”, temporário); chamada registrada como falha no histórico de
  Conexões, nada estagiado e o trabalho idêntico ao snapshot pré-chamada.
  Sem retry/fallback, conforme autorizado. A pendência segue aberta para
  nova tentativa quando houver nova autorização (fluxo provado com stub).
- Nenhuma renderização nova foi executada nesta missão.

## Integração

PR #68 mergeada (`beb57f26`, SHA pinado `f1100145`, CI verde no exato).
O bot do Codex não concluiu a revisão deste SHA por **limite de uso da cota
de revisões** (nenhum finding emitido; compensação: revisão integral local +
gates/jornadas verdes). Pós-merge local verde: readiness/doctor, smoke
534+1skip, guiada, Criativo IA (stub), avançada sem render e integração de
modos.

## Commits

1. `466d8431` barra de modos + testes de servidor da troca parcial.
2. `585eeadf` jornada de integração dos três modos.
3. Docs (este arquivo + contexto canônico).

PR aberta como **Draft**; merge não executado (aguarda autorização expressa).

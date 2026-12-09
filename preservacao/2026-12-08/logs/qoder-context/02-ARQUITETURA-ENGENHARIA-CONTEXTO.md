# 02 — Arquitetura da engenharia de contexto

QODER-05, ETAPA F. Documento de arquitetura: **camadas, fronteira de responsabilidade e orçamento
de atenção**. Não é roteiro de uso (isso é o runbook, doc 14 do staging) nem inventário (doc 11).

## 1. Camadas

```
L0 raiz           git rev-parse --show-toplevel  → <RAIZ> (nunca caminho literal)
L1 contexto       AGENTS.md · docs/governanca/{DOCUMENTACAO,MAPA-DOCUMENTAL,CI-E-PRS}.md
L2 estado         .workspace/logs/qoder-foundation/state/{CURRENT-STATE.json, BACKLOG.json,
                  BLOCKERS.json, RUN-HISTORY.jsonl}   ← local por desenho
L3 mecanismo      tools/qoder_continuity.py (candidato) / qf.py (ativo) — CLI determinístico
L4 planos de      control-plane.json (estação) → IDs de job, locks legados, teto de atestação
   estação
L5 prova          atestação, evidências de gate, suítes (test_qoder_continuity.py)
L6 agentes        Supervisor (humano/interativo) · Driver (tick agendado) · Quality (avaliação)
                  · Context (proposto, NÃO ativado)
```

**Invariante:** L1 é versão, L2/L4 são estação, L5 é instante. Nenhuma camada sobe para a anterior
sem decisão do titular. **[declarado como critério]**

## 2. Contrato de estado (o que o mecanismo garante)

| artefato | schema | chaves/asserções | fonte |
| --- | --- | --- | --- |
| `CURRENT-STATE.json` | `qoder-foundation/state@1` | 16 chaves (`STATE_KEYS`), transições fechadas, `completed` terminal, única entrada legal `validated→completed` | **[medido: `qf.py:855` + matriz `TRANSITIONS`, casos CTX-06/CTX-18]** |
| `CURRENT-STATE.json.prev` | — | cópia do anterior a cada escrita (rollback de 1 passo) | **[medido]** |
| `BACKLOG.json` | `qoder-foundation/backlog@1` | `dependencies`, `acceptanceCriteria`, `sequence`; append-only via `history-append` | **[medido: CTX-18 prova 3 linhas, sem duplicação]** |
| `BLOCKERS.json` | — | por fingerprint: `consecutive`, `threshold`, e `circuit` global | **[medido: `qf.py:1180-1193`]** |
| `RUN-HISTORY.jsonl` | — | anexa, nunca reescreve | **[medido]** |
| `RUN.lock` | `runlock@2` | **7 campos obrigatórios** (`taskId`, `sessionId`, `host`, `runId`, `acquiredAtUtc`, `ttlMinutes`, `mode`) | **[medido: contrato + incidente das 10:10Z quando escrevi fora do formato]** |
| atestação | `attestation@1` | host, escopo, `observedAtUtc`, 24 h | **[medido, doc 05]** |

## 3. Fluxo de um tick (como deveria) vs. medido (como está)

Fluxo pretendido: `guardar trava → domain-check → state-checkpoint → ler fila → executar
1 tarefa → anexar evidência → fechar trava`. **[declarado]**

Fluxo medido em 07/12: o tick **recusou 7 vezes** por bloqueio de continuidade (posse de plano
por sessão fria), 1 bloqueio de expiração prevista e 1 travagem de circuito; **2 aceites**
reais escreveram progresso (N.0 concluída, N.5 em `awaiting_validation`) **[medido:
`BLOCKERS.json` + `RUN-HISTORY.jsonl`]**. Isso significa que, hoje, o custo marginal do cron é
principalmente produção de evidência de bloqueio, não avanço. O §13 da missão pede redução de
consumo de inferência; a alavanca não é "rodar menos vezes", é **eliminação das causas de
recusa** (watchdog de posse, renovação automática, plano versionado). **[deduzido dos números]**

## 4. Engenharia de contexto: onde a inferência é gasta à toa

| desperdício | medição | correção preparada |
| --- | --- | --- |
| briefing injetado por hook com handoffs não solicitados | histórico de sessão recupera transcrições e handoffs em todo turno **[histórico: regra do AGENTS.md que os marca como dado não confiável]** | manter o marker dos hooks; não importar transcrições em L1 |
| subagente de auditoria documental | **1.885.509 tokens** numa única invocação **[medido: resultado desta sessão]** | contrato de subagente com orçamento declarado e teto de retornos (doc 04 §5) |
| reler o repositório para saber o estado | `docs/contexto/README.md` + estado atual + handoff = 3 leituras para chegar a um número de commit que o `git log` dá em 1 **[medido: fluxo obrigatório do AGENTS.md]** | doc 01 consolida em uma tabela; estado canônico passa a ser `CURRENT-STATE.json`, documento só cita |
| contagens divergentes (626 / 807 / 145 / 162 / 365 em docs vs 555/0/0/3 medido) | Q05-F10 **[medido]** | política de citação: número de teste só com comando + data (doc 08) |
| caminho absoluto de máquina em documento | 19 `*.md` em `.workspace/devlogs/` + `contexto_projeto.md` com `D:/MEGA/Marketing/...` **[medido, auditoria]** | `<RAIZ>` portável, regra do AGENTS.md já existente, aplicada na migração |
| fila só em `.workspace/` | `git ls-files .workspace/logs` = 0 **[medido]** | versionar `BACKLOG.json`/findings no commit autorizado (plano 09) |

**Meta declarada do §13:** reduzir o contexto carregado por turno sem perder prova. A arquitetura
aconselha: L1 curto e estável, L2 consultado por CLI determinístico (não por leitura manual), L5
só quando o gate precisa ser provado. **[declarado]**

## 5. Decisões de projeto registradas nesta missão

- **D1.** Derivar o candidato a partir do módulo ativo por patches ancorados (21), em vez de
  reescrever. Motivo: o mecanismo ativo está em uso pela QODER-03; reescrita apagaria contrato
  provado. **[medido: sha de origem `6f06639a…` → candidato `29db5650…`]**
- **D2.** Descoberta de raiz com `os` puro, não `subprocess git`. Motivo: a suíte homologada tem
  allowlist de imports do stdlib (T09) e `subprocess` está fora dela **[medido:
  `synthetic_tests.py:~296`]**.
- **D3.** IDs de estação fora do código, num plano de controle (`control-plane.json`), com
  fail-closed e mensagem do que foi procurado **[medido: CTX-17]**.
- **D4.** Confinamento de caminho como primitiva (`inside_any` + `root_file_exists`), não como
  validação em cada comando **[medido: CTX-13/14 + 6 pontos de chamada corrigidos]**.
- **D5.** Não ativar o Context Agent nem criar automação recorrente QODER-05 **[decisão do §5/§31]**.

## 6. O que esta arquitetura ainda NÃO resolve

- Watchdog de posse de plano (causa real dos bloqueios de continuidade) — só diagnóstico, sem
  mecanismo **[medido: `recover()` existe sem ponto de chamada no bundle do plugin, histórico]**.
- Persistência entre `revision` durável e memória da conversa (divergência 144/145/146) —
  registrada como Q05-F04/F06, sem correção **[histórico]**.
- Versionamento do backlog e dos findings — é **plano** (doc 09), não feito, porque a missão
  proíbe commit **[decisão do §5]**.

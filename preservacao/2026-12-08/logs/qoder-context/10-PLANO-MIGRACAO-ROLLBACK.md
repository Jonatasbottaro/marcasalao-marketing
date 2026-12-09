# 10 — Plano de migração do mecanismo e rollback

QODER-05, ETAPA O + §30 K. Migração **`qf.py` (ativo, estação) → `tools/qoder_continuity.py`
(portável, staging)**. Nenhuma etapa deste documento foi executada: a QODER-03 está usando o
mecanismo ativo, e a missão proíbe commit **[§5]**.

## 1. Linha de base que se pretende substituir

| fato | valor |
| --- | --- |
| módulo ativo | `.workspace/logs/qoder-foundation/continuity/qf.py` **[medido]** |
| sha256 | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` **[medido]** |
| linhas | 1433 **[medido]** |
| estado vivo lido | `.workspace/logs/qoder-foundation/state/` (`CURRENT-STATE.json` mtime 20:45:15Z) **[medido]** |
| quem chama | job QODER-03 `83157160…` (1 h, Auto Approval) + sessões manuais **[medido]** |
| consumidor de contrato | `synthetic_tests.py`, `regression_qoder04.py` apontam para `qf.py` por `QF_ALVO`/caminho padrão **[medido]** |

## 2. Compatibilidade de formato (o que **não** muda)

| contrato | muda? | evidência |
| --- | --- | --- |
| `CURRENT-STATE.json` (`state@1`, 16 chaves) | **não** | CTX-18 lê/escreve o mesmo arquivo nos dois módulos **[medido]** |
| `CURRENT-STATE.json.prev` | não | mesmo nome, conferido no caso |
| `RUN.lock` de 7 campos (`runlock@2`) | não | CTX-01/CTX-09 adquirem e liberam nos dois |
| `RUN-HISTORY.jsonl` append-only | não | 3 linhas em ambos **[medido]** |
| `BLOCKERS.json` + `circuit` | **só acrescenta** `plannedExpiry` | patch P4; ausente = comportamento antigo **[medido]** |
| atestação (`attestation@1`, 24 h, host) | não | CTX-05/CTX-16 **[medido]** |
| identidade de estação no código | **muda**: constantes → `control-plane.json` | CTX-17 **[medido]** |
| `OLD_LOCKS` hardcoded | **muda**: `()` → lista do plano | doc 06 P-2 **[medido]** |
| imports (allowlist T09) | não | varredura do candidato **[medido]** |

Ou seja: migração é **substituição de arquivo + um arquivo de configuração novo**. Nenhum
diretório de estado precisa ser convertido, e nenhum run em andamento fica ilegível pelo módulo
antigo — asserção verificada caso a caso em CTX-19, com 0 divergências nos 5 comandos comparados.

## 3. Sequência de migração (fases; cada uma = autorização própria)

```
M0  gate de preparação (somente leitura)
      - suítes homologadas verdes contra o candidato (já feito: 18/18 + 18/18) [medido]
      - 3 runs limpos consecutivos do driver em produção (NÃO atingido) [medido]
M1  versionar sem cortar: tools/qoder_continuity.py + testes + exemplo de control-plane
      - qf.py continua chamado pela QODER-03; nenhuma chamada muda [declarado]
M2  criar control-plane.json local em cada estação (UUIDs próprios dela)
      - teste: domain-check com e sem o arquivo (deve recusar listando o que falta) [medido CTX-17]
M3  trocar o alvo das suítes de qf.py para o módulo versionado
      - condição: sha do arquivo igual ao do candidato homologado; dif de saída registrado
M4  atualizar o prompt/agente para chamar o caminho novo
      - o job agendado guarda o prompt no próprio registro da estação; editar registro alheio
        é proibido -> recriar exige autorização específica [política do usuário]
M5  congelar qf.py (renomear .deprecated, mover para .workspace/archives/qoder-foundation/)
      - NUNCA apagar: é a única linha de base comparável [regra de rollback]
M6  limpar temporários da tarefa e conferir git status --short + git worktree list
```

## 4. Rollback (1 comando, sempre disponível até M5)

```
# volta a chamar o módulo antigo; nenhum estado foi convertido, então nada a reverter
<chamada do agente> -> python .workspace/logs/qoder-foundation/continuity/qf.py ...
```

| cenário | ação | verificação |
| --- | --- | --- |
| candidato divergente em produção | chamar `qf.py` de novo; registrar fingerprint em `BLOCKERS.json` | `git diff --no-index` entre os dois arquivos + `lock-status` |
| trava escrita por versão nova, leitura por antiga | **não há mudança de formato de trava** → sem ação | CTX-01/04 nos dois módulos **[medido]** |
| `control-plane.json` ausente na estação | o candidato **recusa** com `plano-de-controle-incompleto` (não cai silencioso) | **[medido CTX-17]** |
| `plannedExpiry` presente e se volta ao antigo | chave extra é ignorada pelo `qf.py` | **[deduzido: leitura por `data.get`]** — marcar para conferir na M3 |
| estado corrompido no meio de um run | usar `CURRENT-STATE.json.prev` (cópia prévia de cada escrita) | **[medido: o `.prev` existe e é preservado, CTX-18]** |
| perda do `.workspace/` (estação nova) | nada versionado se perde além do run em curso; backlog/findings ainda **não** versionados = perdas reais | **[medido: `git ls-files .workspace/logs` = 0 — razão do doc 08]** |

## 5. Janela de risco

O único momento de risco real é **M4→M5**: se o prompt do job apontar para o caminho novo e o
arquivo não estiver no checkout da estação, o tick passa a falhar por `ImportError` em vez de
recusar educadamente. Mitigação: M1 (arquivo versionado e puxado) precede M4, e M5 só acontece
depois de **3 ticks limpos** com o caminho novo **[declarado]**.

## 6. G20 (plano de rollback preparado) — parecer

**GO**: rollback definido, testável e não destrutivo; nenhuma renomeação feita; `qf.py` intacto
no mesmo sha com que começou a missão **[medido]**.
**Condição não cumprida para iniciar a migração:** M0 exige 3 runs limpos do driver — hoje há
**1** (N.0) e 7 recusas de continuidade **[medido, doc 01 §5]**. Portanto a migração **não deve**
começar nesta missão; o plano é entregável, a execução é da QODER-06.

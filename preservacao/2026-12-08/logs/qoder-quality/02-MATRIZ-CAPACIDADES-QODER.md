# 02 — Matriz de capacidades: ambiente interativo × ambiente agendado

Missão QODER-04 · Etapa C · medido em 2026-12-07 (UTC).

Ambientes comparados:

- **Interativo (supervisor)**: sessão `30051992-5fc6-4e1f-918b-e375f352f681`, `runtimeState: running`.
- **Agendado (executor)**: sessão `04af0b22-a1ad-4038-b980-680979eca2c8`, criada em
  `2026-12-07T20:18:46.968Z` pelo disparo supervisionado `2c454311-2c35-46c5-bcca-29142e8f5568`
  (`trigger: manual`, `taskRevision: 2`).

Regra de leitura: só é [medido] o que foi observado em chamada real no ambiente correspondente.
Ausência de sondagem é declarada como **não medido**, nunca como ausência.

## 1. Matriz

| Capacidade | Interativo | Agendado | Fonte da medição |
| --- | --- | --- | --- |
| Shell (Bash) e `python` | disponível | disponível | [medido] ambos executaram `qf.py` |
| `git` (rev-parse, worktree, status) | disponível | disponível | [medido] 20:18:47Z no agendado |
| `git fetch origin --prune` | disponível | disponível | [medido] 20:18:53Z no agendado |
| Leitura de arquivo (`Read`) | disponível | disponível | [medido] leu `qf.py` no agendado |
| Escrita em disco dentro de `<RAIZ>` | disponível | disponível | [medido] `lock-acquire` gravou `RUN.lock` |
| `netstat` (varredura de portas) | disponível | disponível | [medido] 20:19:07Z no agendado |
| `mcp_list` / `mcp_get` / `mcp_call` | disponível | disponível | [medido] no agendado |
| `mcp__builtin__list_chat_sessions` | disponível | disponível | [medido] chamado no agendado (20:19:17Z) |
| **`mcp__builtin__qoder_cron`** | **disponível** | **ausente** | [medido] `mcp_list {"keyword":"cron"}` no agendado devolveu 6 ferramentas, nenhuma `qoder_cron` |
| Leitura do estado do agendador | sim | **não** | [medido] consequência da linha anterior |
| Criar/editar/habilitar/desabilitar/remover job | sim | **não** | [medido] ferramenta ausente no agendado |
| `qoder_cron run` (disparo imediato) | sim | **não** | [medido] ferramenta ausente no agendado |
| Emitir/renovar/revogar atestação | sim | **não** | [declarado] contrato do supervisor; o prompt revisado proíbe ao executor |
| Adquirir a trava do domínio `qoder02` | não usa | sim | [medido] `ACQUIRED` em 20:20:30Z |
| Ler transcrição de outra sessão em `~/.qoder` | sim | não medido | [medido] apenas no supervisor |
| TaskFlow (MCP) | disponível | **não sondado nesta execução** | [medido] nenhuma chamada no transcript até o momento |
| Subagentes (`Agent`) | disponível, cota esgotada nesta sessão | não medido | [medido] supervisor |

## 2. Consequências operacionais

1. **O executor não pode comprovar, nem alterar, o estado do agendador.** Qualquer proteção que
   dependa de o executor consultar o agendador é estruturalmente inoperante no ambiente agendado.
   [medido]
2. **O executor não pode se autodesativar.** A pausa real do agendamento é ato exclusivo do
   supervisor interativo. [medido]
3. **A atestação do supervisor é o único caminho de comprovação disponível ao executor** quando
   `qoder_cron` está ausente — e é exatamente o caminho que o prompt revisado torna padrão.
   [medido: o run usou `--attestation` e obteve `CLEAR`]
4. **Suspensão lógica ≠ desativação real.** O `gate-check` devolve `realDeactivation: false`; o
   executor encerra o run, mas o job continua existindo e habilitado. [medido]
5. **Toda execução agendada futura depende de atestação válida.** A atual expira em
   `2026-12-08T20:11:41Z`. [medido] Sem renovação pelo supervisor, o próximo disparo bloqueia.
   [deduzido]

## 3. O que não foi medido

- Disponibilidade de TaskFlow no ambiente agendado (nenhuma sondagem nesta execução).
- Disponibilidade de navegador/Chrome no ambiente agendado.
- Comportamento do agendador em disparo recorrente (só foi exercitado `trigger: manual`).
- Tempo de execução de um disparo recorrente real (o disparo manual não é equivalente a um disparo
  por `schedule`).

Esses itens permanecem como pendência de homologação e não podem ser apresentados como comprovados.

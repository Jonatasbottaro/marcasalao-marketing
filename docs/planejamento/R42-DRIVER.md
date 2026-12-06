# DRIVER R4.2 — automação local de seleção de trabalho

Contrato da automação Qoder "R4.2 — driver de presets comerciais" (execução local, intervalo fixo, uma fase por execução). Este arquivo é estado de execução em `.workspace/`; ao fechar a Fase A o run deve promover a versão canônica para `docs/planejamento/` na branch da missão.

## Identidade (não reinventar em cada run)

| Campo | Valor |
| --- | --- |
| `projectPath` | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| `planSessionId` (dono do plano TaskFlow) | `3bcd1d6a-5b2b-4295-8d13-96604025ee63` |
| Prefixo dos itens da fila | `R4.2 —` |
| Missão (fonte integral) | `.workspace/tmp/r42/missao-r42-original.txt` (SHA-256 `0568c963e80d54547cf920bafce1f04a28ac9978575697bda990e342ee4c5376`, 2268 linhas) |
| Relatório final | `.workspace/logs/r42/RELATORIO-R42-PRESETS-COMERCIAIS.md` |
| Entregas físicas | `.workspace/entregas/r42/` |

**Portabilidade (regra de 12/11/2026 do `AGENTS.md`).** O `projectPath` acima é o valor observado em uma estação, não uma exigência. Em cada execução, `<RAIZ>` é o resultado de `git rev-parse --show-toplevel` no checkout principal daquela estação, e todos os caminhos `.workspace/...` são relativos a ela. Se um documento ou esta automação indicar uma raiz que não existe na máquina atual, ou proibir o diretório onde o checkout realmente está, interromper e pedir decisão ao titular; não realocar o repositório.

## Versão canônica

A partir da Fase A, a versão canônica deste contrato e da missão integral vive em `docs/planejamento/R42-DRIVER.md` e `docs/planejamento/R42-MISSAO-presets-comerciais.md` na branch `feat/r42-presets-comerciais`. A cópia em `.workspace/logs/r42/DRIVER.md` é o estado de execução local e não é versionada; ao alterar o contrato, atualizar as duas.

## Álgoritmo de seleção (obrigatório, nesta ordem)

1. `taskflow_attach` com `planSessionId` acima e `projectPath` acima. Nunca criar plano novo se o plano já existir; `taskflow_plan` é proibido neste driver.
2. `taskflow_status` e filtrar itens cujo título comece por `R4.2 —`.
3. Candidato = item `pending` cujas `dependsOn` estejam todas `completed`. Escolher o de menor `seq`. Empate: menor `seq`.
4. Se não existir candidato: registrar "nada a fazer" no log do run, **não inventar trabalho**, não abrir nova fase, não reabrir item concluído. Terminar o run.
5. Se o item escolhido já tiver `attempt` em `running` de outra sessão: não reivindicar; registrar colisão e terminar.
6. Verificar idempotência antes de executar: se os artefatos exigidos pela fase já existirem e forem válidos, fechar o item com a evidência existente em vez de refazer o trabalho.
7. `taskflow_start` (ou `taskflow_claim` quando a fase for delegada) → executar → `taskflow_progress` → `taskflow_complete` com resultado real (`completed`/`blocked`/`failed`), evidências e caminhos. Bloqueio nunca é reportado como conclusão.

## Trava contra sobreposição

- Arquivo `.workspace/tmp/r42/RUN.lock` com `sessionId`, `taskId`, `UTC` de início.
- Trava viva com menos de 90 min: abortar silenciosamente o novo run (outra execução em andamento).
- Trava com mais de 90 min: reivindicar sobrescrevendo o arquivo e registrar a reivindicação no log do run. Nunca matar processo alheio.
- Remover a trava ao concluir o run.

## Isolamento de estação e Git

- Worktree exclusiva `.workspace/worktrees/r42`, branch `feat/r42-presets-comerciais`, base = HEAD confirmado da PR #59 enquanto ela permanecer aberta (verificar ancestralidade real; não pressupor).
- Não executar `pull`, `reset`, `clean`, `stash` nem troca de branch no checkout principal.
- Não tocar worktrees/branches de outras sessões nem as PRs #51, #58, #59.
- Commits temáticos na branch da missão; push normal; PR Draft criada na Fase U.

## Proibições permanentes (valem em todo run)

Merge · deploy · publicação de campanha · agendamento em rede social · contratação de serviços · API paga · instalação global · desativar sandbox do Chrome · reescrita completa do Video Studio · substituir HyperFrames · alterar a aplicação Salão02 · enfraquecer validadores, guardrails, allowlist ou testes para obter verde · excluir candidatos A/B ou campanhas anteriores · remover branches/worktrees alheias · criar arquivo fora de `<RAIZ>`.

## Limites por execução

- Uma fase por run. Se a fase exigir mais de um contexto, subdividir com `taskflow_add` (`parentId` do item da fase) e concluir o pai só quando os filhos terminarem.
- No máximo 1 renderização real por run, sempre justificada; render não concluído por bloqueio de Chrome = evidência preservada e item `blocked`, sem repetir tentativa equivalente.
- Nunca deixar servidor, Chrome ou processo em segundo plano ativo ao fim do run; encerrar apenas o que o próprio run iniciou.

## Evidência por execução

Cada run escreve `.workspace/logs/r42/runs/<AAAA-MM-DDTHHMMZ>-<id>-<fase>.md` com: fase escolhida, critério de aceite verificado, comandos e saída relevante, arquivos alterados, commits, hash do MP4 quando houver, bloqueios reais e o estado declarado no TaskFlow.

## Handoff obrigatório

Todo run termina com: `<RAIZ>` resolvido no checkout principal, worktrees/áreas auxiliares usadas, arquivos versionados vs. só em `.workspace/`, temporários removidos, `git status --short --branch`, e a frase literal "Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de `<RAIZ>`" — com as exceções de transporte do harness declaradas (cache de MCP/stdout de tarefa em `%TEMP%` e o ledger do plugin TaskFlow).

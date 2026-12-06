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

## Re-semeadura da fila em outra estação

O ledger do TaskFlow é estado de estação, não arquivo do projeto: vive em `<HOME>/.qoder/plugins/data/qoder-taskflow-qoder-marketplace/projects/<hash-do-projeto>/taskflow.json`, e o hash deriva do caminho local do checkout. Como `<RAIZ>` muda de máquina para máquina, a fila criada em uma estação não existe em outra. Isso não viola a regra de armazenamento do `AGENTS.md`: nenhum artefato do projeto é gravado ali — é o estado interno do plugin, já declarado como exceção de transporte no handoff.

**Sintoma na estação nova:** `taskflow_attach` não resolve o plano `e059b26c-9bc4-4c9c-a603-4fd2a91e2d0c`, ou `taskflow_status` não lista nenhum item com prefixo `R4.2 —`.

**O que um run agendado faz nesse caso:** registra o bloqueio no log com referência a esta seção e encerra. Re-semeadura **não é automática**, porque exige criar plano — o único caso em que `taskflow_plan` é permitido neste driver — e portanto precisa de uma sessão autorizada pelo titular.

**Procedimento (uma vez por estação):**

1. Resolver `<RAIZ>` pelo checkout principal e abrir a branch `feat/r42-presets-comerciais` em worktree própria `.workspace/worktrees/r42`; a missão integral está versionada em `docs/planejamento/R42-MISSAO-presets-comerciais.md` e é a fonte das `instructions`.
2. `taskflow_plan` criando um único plano para a missão, com o prefixo `R4.2 —` nos títulos.
3. `taskflow_add` com `parentId: null`, um item por linha da tabela abaixo, na ordem. O ledger da estação atribui IDs sequenciais próprios; **o vínculo é por letra de fase**, então traduza cada `dependsOn` pelo ID que aquela fase recebeu ali.
4. Campos por item: `status: pending`, `mode: inline`, `instructions` citando a § da missão, `criteria` medível e `complexity` conforme a tabela. `independent: true` apenas nas fases D e R.
5. Recuperar estado, não copiá-lo: uma fase só pode ser fechada como `completed` na estação nova com evidência real na branch (commits, arquivos versionados, sidecars, testes, log de fase). Sem evidência, permanece `pending` — inclusive a Fase A, que precisa ao menos confirmar raiz, branch e worktree daquela máquina.
6. Registrar nesta seção o `planSessionId` e o ID do plano criados na estação, e atualizar a cópia local `<RAIZ>/.workspace/logs/r42/DRIVER.md`.

| ID (estação de origem) | Fase | Título | Depende de | Complexidade | § missão |
| --- | --- | --- | --- | --- | --- |
| T-041 | A | R4.2 — Fase A: preflight e isolamento | — | medium | §5 |
| T-042 | B | R4.2 — Fase B: recuperação do contexto técnico | A | medium | §6 |
| T-043 | C | R4.2 — Fase C: auditoria da arquitetura atual | B | high | §7 |
| T-044 | D | R4.2 — Fase D: inventário e uso de skills existentes | C | low | §8 |
| T-045 | E | R4.2 — Fase E: desenho da arquitetura de presets | C, D | high | §9 |
| T-046 | F | R4.2 — Fase F: contrato e schema do preset | E | high | §10 |
| T-047 | G | R4.2 — Fase G: implementação do primeiro preset | F | high | §11 |
| T-048 | H | R4.2 — Fase H: parametrização segura | G | high | §12 |
| T-049 | I | R4.2 — Fase I: hashes, allowlist e integridade | F, H | high | §13 |
| T-050 | J | R4.2 — Fase J: catálogo de presets | I | medium | §14, §14.1 |
| T-051 | K | R4.2 — Fase K: integração com o Video Studio | J | high | §15 |
| T-052 | L | R4.2 — Fase L: persistência e reabertura | K | high | §16, §16.4 |
| T-053 | M | R4.2 — Fase M: consistência entre fila e exportação | L | medium | §17 |
| T-054 | N | R4.2 — Fase N: homologação da reutilização | M | high | §18 |
| T-055 | O | R4.2 — Fase O: testes automatizados | N | high | §19 |
| T-056 | P | R4.2 — Fase P: renderizações reais | O | high | §20 |
| T-057 | Q | R4.2 — Fase Q: QA visual e criativo | P | medium | §21 |
| T-058 | R | R4.2 — Fase R: experiência do operador | Q | medium | §22 |
| T-059 | S | R4.2 — Fase S: entregas físicas | R | medium | §23 |
| T-060 | T | R4.2 — Fase T: documentação | S | medium | §24 |
| T-061 | U | R4.2 — Fase U: Git, commits e PR Draft | T | medium | §25 |
| T-062 | V | R4.2 — Fase V: relatório final, aceite e parecer | U | medium | §26–§29 |

A fila é contrato, não memória: ao criar, subdividir ou fechar item fora dessa lista, atualizar a tabela no mesmo commit que documenta a mudança.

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

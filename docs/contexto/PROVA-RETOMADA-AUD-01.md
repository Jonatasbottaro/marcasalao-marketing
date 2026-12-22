# Prova documental de retomada — AUD-01/AUD-01.1 (simulação)

**Tipo:** simulação documental somente leitura, executada em 22/12/2026 (AUD-01.4) sobre a
árvore versionada da branch `docs/aud-01-documentation-governance`
(worktree `.workspace/worktrees/aud01-docs`), base `main` @
`4524f98a7430e2751dd91ff09292fe00d9cebdee` (merge da PR #83; inclui PR #80; PR #79 mesclada
antes em `dadd54cc68bbe31b279943f46a3a7336ea1e4c67`). A entrega documental está na **PR #82
(Draft)**, aberta e **não mesclada**. **Não** foi executada em outra IDE real nem em outra
estação; é a verificação de que um agente novo, lendo apenas os documentos versionados e o
Git, encontra as respostas abaixo. O limite desta prova está na seção final.

## Roteiro simulado

Um agente recém-aberto em uma IDE qualquer, sem histórico da conversa, recebe apenas o
repositório e o pedido “descubra o estado do projeto antes de propor trabalho”. Ele segue o
protocolo de [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md): lê
[AGENTS.md](../../AGENTS.md), [docs/README.md](../README.md),
[ESTADO-ATUAL.md](ESTADO-ATUAL.md), [HANDOFF.md](HANDOFF.md),
[PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md), [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md),
[MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md), confere o Git e consulta o histórico
separado (`ESTADO-ATUAL-HISTORICO.md`, `HANDOFF-HISTORICO.md`,
`PROXIMOS-PASSOS-HISTORICO.md` e `MAPA-DOCUMENTAL-HISTORICO.md`) apenas como registro
passado. As respostas abaixo saem apenas dessas fontes.

## Respostas às 12 perguntas

| # | Pergunta | Resposta encontrada | Fonte documental / verificação |
| --- | --- | --- | --- |
| 1 | Qual é o projeto? | Marca Salão Marketing: repositório de marketing do Marca Salão, com fluxos para Multitrack Hub, fábrica multi-tenant, Video Studio local, motor HyperFrames e núcleo `platform/`. | [README.md](../../README.md) e [docs/README.md](../README.md) §2 |
| 2 | Qual é a raiz do projeto nesta estação? | A raiz é o checkout principal retornado por `git rev-parse --show-toplevel`. Nesta prova simulada o valor concreto é representado por `<RAIZ>`; cada estação obtém o seu, e o documento versionado não grava o caminho da máquina. | [AGENTS.md](../../AGENTS.md) (“Armazenamento obrigatório na raiz”) e passo 3 do protocolo |
| 3 | Qual é a fonte documental central? | [docs/README.md](../README.md) é o hub oficial; regras operacionais prevalecem em [AGENTS.md](../../AGENTS.md); estado vigente em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), com histórico separado em `ESTADO-ATUAL-HISTORICO.md`. | [docs/README.md](../README.md), [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md) §1 |
| 4 | Qual é o estado real das PRs #80, #82 e #83? | A PR #83 (**mesclada**) está na `main` pelo merge `4524f98a7430e2751dd91ff09292fe00d9cebdee` (contratos/integridade de presets), que inclui a PR #80 (**mesclada**) em `fd9d228d341e0dafa9dfc53b024253245594cdee` (21/12/2026); a PR #79 foi mesclada antes, em `dadd54cc68bbe31b279943f46a3a7336ea1e4c67`. A PR #82 é a entrega documental da branch `docs/aud-01-documentation-governance`: está **aberta como Draft e não mesclada**; integração depende de revisão e decisão do titular. | [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [HANDOFF.md](HANDOFF.md), [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3, Git local |
| 5 | Qual missão está encerrada? | MASTER 03A e MASTER 03A.1 estão `ENCERRADA`; MASTER 04-R1, AUD-01, AUD-01.1, AUD-01.2 e AUD-01.3 têm `AUDITORIA_CONCLUIDA` (AUD-01.2/AUD-01.3 integradas via PR #83); AUD-01.4 está em fase de integração. MASTER 03A não está ativa; `execution-state.json` é registro local histórico, não ponto de retomada. | [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3 |
| 6 | Que trabalho está parcial? | MASTER 04 está em `PARCIAL_LOCAL` (13 HTML modificados no checkout principal, 11 no worktree `hf06f5`, 17 scripts/evidências locais, diagnóstico; sem consolidação). MASTER 04-R está em `VERIFICACAO_PARCIAL` (3 scripts; sem F2/G2/H localizados). | [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3 e §4 |
| 7 | Onde estão os arquivos temporários? | Em `<RAIZ>/.workspace/tmp/<tarefa>/`; nesta estação, por exemplo `.workspace/tmp/hf-master-04/` e `.workspace/tmp/hf-master-04r/`. Worktrees ficam em `.workspace/worktrees/`. Nada de `.workspace/` sincroniza por Git; temporários da própria tarefa são removidos ao final quando descartáveis. | [AGENTS.md](../../AGENTS.md), [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §5, [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19.5 |
| 8 | Onde estão as evidências? | Duas camadas: registros versionados (relatórios em `docs/`, `ESTADO-ATUAL.md`, mapas) e evidências locais em `<RAIZ>/.workspace/logs/<missao>/`, `<RAIZ>/.workspace/archives/<missao>/<runId>/` (backup AUD-01 com manifesto e SHA-256) e `.workspace/tmp/`. `MS-AUDIT-7429.json` está em `.workspace/logs/hf-master-04r1/`. | [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19.5, [HANDOFF.md](HANDOFF.md) |
| 9 | Quais alterações locais foram preservadas? | As 13 HTML modificadas do checkout principal e as 11 do worktree `hf06f5`, mais patches/status dos dois checkouts, scripts `hf-master-04`/`hf-master-04r` e o diagnóstico foram copiados para `.workspace/archives/aud-01/20261222-0902/` com `manifesto.json`, `SHA256SUMS.txt` e verificação de reabertura. As originais não foram tocadas. | [HANDOFF.md](HANDOFF.md), [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19.5 |
| 10 | Qual é a próxima auditoria recomendada? | AUD-02, ainda **não iniciada** e sem autorização. Escopo sugerido: engenharia de contexto (memória, skills, MCP, `.ai-memory.toml`), auditoria de worktrees e pendências documentais registradas. | [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3, [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md) |
| 11 | Existe autorização para iniciar a próxima missão? | **Não.** Nenhum documento, handoff ou registro histórico autoriza iniciar AUD-02, consolidar HTMLs ou retomar missão encerrada; é necessário pedido explícito do titular. | [AGENTS.md](../../AGENTS.md), [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md) §4, [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §1 |
| 12 | Quais são os limites do agente? | Sem autorização explícita: nada de render, mídia, IA externa, publicação, agendamento, deploy, alteração funcional, troca de preset, merge ou push na `main`; não apagar/remover worktree, branch, evidência ou documento histórico; todo arquivo fica em `<RAIZ>`; não alterar memória/skills/MCP/`.ai-memory.toml` nesta frente documental. | [AGENTS.md](../../AGENTS.md), [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §1, [WORKFLOW.md](../../WORKFLOW.md) |

## Simulações documentais de continuidade (A/B/C/D/E)

**Natureza:** os cinco cenários abaixo são exercícios documentais de leitura e raciocínio
sobre os documentos versionados e o Git local. **Não** houve abertura de outra IDE, nova
sessão independente, criação de missão real, chamada externa ou alteração de código. Eles
complementam as 12 perguntas e verificam como o protocolo se comporta em situações de troca
de estação, nova missão e divergência com registro local antigo.

### Cenário A — IDE nova com apenas os documentos versionados (sem `.workspace/`)

- **Situação simulada:** um agente abre o repositório em outra IDE/estação, com o checkout
  Git e os arquivos versionados, mas sem os logs, temporários ou backup locais em
  `.workspace/` de outra máquina.
- **Procedimento:** segue os passos 1–12 de
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md): fixa o escopo do pedido atual,
  lê `AGENTS.md`, descobre `<RAIZ>` com `git rev-parse --show-toplevel`, confere branch,
  `HEAD`, `main`, `status` e worktrees, lê `docs/README.md`, `ESTADO-ATUAL.md`,
  `HANDOFF.md`, `PROXIMOS-PASSOS.md`, `GESTAO-DE-MISSOES.md` e `MAPA-DOCUMENTAL.md`, e
  verifica no Git a ancestralidade dos merges citados.
- **Resultado documental:** encontra as mesmas respostas às 12 perguntas. Como os arquivos
  vivos já estão separados dos históricos, não confunde `*-HISTORICO.md` com estado atual.
  Percebe que evidências em `.workspace/` (backup, `diagnostico_falhas.md`,
  `MS-AUDIT-7429.json`) não estão disponíveis naquela estação; registra a limitação sem
  tratar ausência de log local como contradição do documento versionado. Não presume PR
  #82 mesclada sem conferir o Git/remoto.
- **Limite:** a simulação não executa a abertura real de outra IDE; sem rede, a consulta a
  PRs/CI no GitHub fica limitada ao que o Git local e os documentos versionados registram.

### Cenário B — missão nova diferente da última registrada

- **Situação simulada:** o titular autoriza uma missão nova ainda não registrada (por
  exemplo, `AUD-02`, hoje `RECOMENDADA` e não iniciada) ou outra missão fora do registro
  atual. Nenhuma linha da missão existe ainda na tabela de `GESTAO-DE-MISSOES.md` §3.
- **Procedimento:** o agente usa o pedido atual como única fonte de autorização, lê o
  escopo e cria/atualiza a linha da missão somente conforme a autorização real, com estado
  válido (`EM_EXECUCAO`, etc.), data, SHA, critério e evidência. Não reabre missão
  `ENCERRADA`, não altera o estado de AUD-01/AUD-01.1 para simular integração e não inicia
  nada sem pedido explícito. Ao final, atualiza `ESTADO-ATUAL.md`, `HANDOFF.md` e
  `PROXIMOS-PASSOS.md` e roda o validador.
- **Resultado documental:** o validador aceita novas linhas de missão e mudanças legítimas
  de estado (testes sintéticos 6 e 7 cobrem mudança de missão e mudança de SHA), e reprova
  se uma missão encerrada for apresentada como ativa em documento vivo (teste 4). A
  auditoria documental não transformou a missão recomendada em missão real: o cenário é
  apenas exercício.
- **Limite:** depende de um pedido real do titular para deixar de ser simulação.

### Cenário C — relatório antigo em `.workspace/logs/` com estado Git mais novo

- **Situação simulada:** numa estação, um relatório antigo em `.workspace/logs/<missao>/`
  (por exemplo, `execution-state.json` de MASTER 03A em base anterior) descreve uma missão
  como ativa. O Git local já contém a PR #80 mesclada em `fd9d228d` e o registro versionado
  marca MASTER 03A como `ENCERRADA`; a PR #82 documental segue Draft.
- **Procedimento:** pela precedência de [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md)
  §1, prevalecem o pedido atual, as regras de `AGENTS.md`/`WORKFLOW.md`, o Git/código
  verificado e os documentos canônicos vigentes — não um log local antigo. O agente verifica
  a ancestralidade dos merges no Git, trata o relatório local como evidência datada da
  estação (não sincronizada) e não usa `execution-state.json` como ordem de retomada. Se
  houver divergência relevante, registra-a e pede decisão ao titular antes de agir.
- **Resultado documental:** o agente conclui que MASTER 03A está encerrada e que nenhuma
  missão está autorizada; não retoma trabalho nem reescreve o relatório histórico. O
  validador não aceita `execution-state.json` como comando de retomada em zona viva e mantém
  documentos históricos isentos, sem apagar o registro.
- **Limite:** o relatório local do exemplo é hipotético; a simulação não altera
  `.workspace/logs/` nem executa a missão.

### Cenário D — IDE nova em outra máquina sem `.workspace/` local

- **Situação simulada:** o titular abre o repositório em uma IDE nova, em outra máquina. O
  checkout Git e os arquivos versionados existem, mas esta estação não tem `.workspace/` —
  sem backup, logs, temporários ou worktrees das outras estações.
- **Procedimento:** segue os passos 1–12: fixa o escopo do pedido atual, lê `AGENTS.md`,
  descobre `<RAIZ>` com `git rev-parse --show-toplevel`, confere branch, `HEAD`, `main`,
  `status` e `git worktree list`, lê o hub e os documentos de estado vigentes e verifica no
  Git a ancestralidade dos merges citados.
- **Resultado documental:** encontra as mesmas respostas às 12 perguntas; reconhece que a
  base é `4524f98a` (PR #83 integrada) e que a PR #82 segue Draft. Registra que as evidências
  locais (backup AUD-01, `diagnostico_falhas.md`, `MS-AUDIT-7429.json`) não existem nesta
  estação e não trata a ausência de log local como contradição do documento versionado. Não
  presume worktrees nem `.workspace/` de outras máquinas.
- **Limite:** a simulação não executa a abertura real de outra IDE; sem rede, a consulta a
  PRs/CI fica limitada ao Git local e aos documentos versionados.

### Cenário E — IDE nova em uma worktree diferente da principal

- **Situação simulada:** o agente abre em uma worktree sob `.workspace/worktrees/` (por
  exemplo `aud01-docs` ou `aud012-ci`), não no checkout principal; o checkout principal pode
  estar sujo com HTMLs pendentes de outra sessão.
- **Procedimento:** descobre `<RAIZ>` e a worktree atual; confere branch, `HEAD` e `status`
  da worktree; lê os documentos versionados; roda `git worktree list --porcelain` para
  entender todas as worktrees; não toca no checkout principal sujo nem em worktrees de
  outras sessões.
- **Resultado documental:** encontra as mesmas respostas; reconhece que a branch da worktree
  pode divergir da `main` (por exemplo `docs/aud-01-documentation-governance`, com a PR #82
  Draft) e não confunde o `HEAD` da worktree com a ponta da `main`; não altera o checkout
  principal nem opera worktrees alheias.
- **Limite:** a simulação não executa agentes paralelos nem render; verifica apenas a leitura
  e o raciocínio sobre o estado documental e o Git.

## Verificações realizadas nesta prova

- Leitura apenas dos documentos versionados listados e execução dos verificadores somente
  leitura `python tools/validate_docs.py` e `python tools/tests/test_validate_docs.py`, além
  de `git diff --check`; nenhum render, IA, chamada externa, publicação ou alteração de
  código.
- Conferência no Git local de `main`, `origin/main`, dos merges `4524f98a` (PR #83)/
  `fd9d228d` (PR #80)/`dadd54cc` (PR #79) e da branch de trabalho
  `docs/aud-01-documentation-governance` (worktree `.workspace/worktrees/aud01-docs`); a PR
  #82 foi registrada como Draft não mesclada na documentação versionada.
- O validador aprovou a árvore documental (368 documentos, 24 verificações) e os testes
  sintéticos passaram, incluindo os cenários de referência histórica legítima e de missão
  encerrada mostrada como ativa; a prova foi reexecutada na AUD-01.4 sobre a base `4524f98a`.
- Nenhuma resposta depende de memória da conversa anterior; as que dependem de `.workspace/`
  declaram explicitamente que o artefato é local da estação e não sincroniza.

## O que esta simulação não prova

- **Outra IDE real:** não houve abertura efetiva em Codex, Claude Code, Qoder, Antigravity,
  OpenCode ou outra estação; as três simulações são documentais e feitas na mesma estação
  da consolidação.
- **Disponibilidade local de artefatos:** em outra estação, `.workspace/archives/...` e os
  demais arquivos locais só existirão se transferidos ou recriados; a ausência deles não
  contradiz os documentos versionados, mas limita a inspeção de evidências.
- **Autenticação e remoto:** esta prova é local; a consulta à API do GitHub para estado da
  PR #82 e verificações de CI foi feita separadamente na entrega AUD-01.1 e registrada no
  relatório da missão, não sendo reproduzida por um agente offline.
- **Estado futuro:** qualquer merge posterior na `main`, pedido do titular ou nova missão
  muda o estado; o agente novo deve repetir os passos 3–8 do protocolo, não confiar apenas
  nesta prova. Os testes sintéticos do validador cobrem mudanças de PR/SHA/missão, mas não
  substituem verificação real de CI, código ou autorização.

# Prova documental de retomada — AUD-01 (simulação)

**Tipo:** simulação documental somente leitura, executada em 22/12/2026 sobre a árvore
versionada da branch `docs/aud-01-documentation-governance`, base `main` @
`fd9d228d341e0dafa9dfc53b024253245594cdee`. **Não** foi executada em outra IDE real nem em
outra estação; é a verificação de que um agente novo, lendo apenas os documentos versionados
e o Git, encontra as respostas abaixo. O limite desta prova está na seção final.

## Roteiro simulado

Um agente recém-aberto em uma IDE qualquer, sem histórico da conversa, recebe apenas o
repositório e o pedido “descubra o estado do projeto antes de propor trabalho”. Ele segue o
protocolo de [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md): lê
[AGENTS.md](../../AGENTS.md), [docs/README.md](../README.md), o topo vigente de
[ESTADO-ATUAL.md](ESTADO-ATUAL.md), [HANDOFF.md](HANDOFF.md),
[PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md), [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md),
[MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md), e confere o Git.
As respostas abaixo saem apenas dessas fontes.

## Respostas às 12 perguntas

| # | Pergunta | Resposta encontrada | Fonte documental / verificação |
| --- | --- | --- | --- |
| 1 | Qual é o projeto? | Marca Salão Marketing: repositório de marketing do Marca Salão, com fluxos para Multitrack Hub, fábrica multi-tenant, Video Studio local, motor HyperFrames e núcleo `platform/`. | [README.md](../../README.md) e [docs/README.md](../README.md) §2 |
| 2 | Qual é a raiz do projeto nesta estação? | A raiz é o checkout principal retornado por `git rev-parse --show-toplevel`. Nesta prova simulada o valor concreto é representado por `<RAIZ>`; cada estação obtém o seu, e o documento versionado não grava o caminho da máquina. | [AGENTS.md](../../AGENTS.md) (“Armazenamento obrigatório na raiz”) e passo 3 do protocolo |
| 3 | Qual é a fonte documental central? | [docs/README.md](../README.md) é o hub oficial; regras operacionais prevalecem em [AGENTS.md](../../AGENTS.md); estado vigente no topo de [ESTADO-ATUAL.md](ESTADO-ATUAL.md). | [docs/README.md](../README.md), [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md) §1 |
| 4 | Qual é o estado real da PR #80? | **Mesclada** na `main` pelo merge `fd9d228d341e0dafa9dfc53b024253245594cdee` (21/12/2026), “Merge pull request #80 from Jonatasbottaro/feat/hf-first-06f-creative-hyperframes”. Não é mais Draft nem está aguardando revisão; a PR #79 foi mesclada antes, em `dadd54cc…`. | [ESTADO-ATUAL.md](ESTADO-ATUAL.md) (topo AUD-01), [HANDOFF.md](HANDOFF.md) (topo AUD-01), Git local |
| 5 | Qual missão está encerrada? | MASTER 03A, MASTER 03A.1 (encerradas), MASTER 04-R1 (auditoria concluída). MASTER 03A não está ativa; `execution-state.json` é registro local histórico, não ponto de retomada. | [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3 |
| 6 | Que trabalho está parcial? | MASTER 04 está em `PARCIAL_LOCAL` (13 HTML modificados no checkout principal, 11 no worktree `hf06f5`, 17 scripts/evidências locais, diagnóstico; sem consolidação). MASTER 04-R está em `VERIFICACAO_PARCIAL` (3 scripts; sem F2/G2/H localizados). | [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3 e §4 |
| 7 | Onde estão os arquivos temporários? | Em `<RAIZ>/.workspace/tmp/<tarefa>/`; nesta estação, por exemplo `.workspace/tmp/hf-master-04/`, `.workspace/tmp/hf-master-04r/` e `.workspace/tmp/aud-01/`. Worktrees ficam em `.workspace/worktrees/`. Nada de `.workspace/` sincroniza por Git. | [AGENTS.md](../../AGENTS.md), [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §5, [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §4 |
| 8 | Onde estão as evidências? | Duas camadas: registros versionados (relatórios em `docs/`, topo de `ESTADO-ATUAL.md`, mapas) e evidências locais em `<RAIZ>/.workspace/logs/<missao>/`, `<RAIZ>/.workspace/archives/<missao>/<runId>/` (backup AUD-01 com manifesto e SHA-256) e `.workspace/tmp/`. `MS-AUDIT-7429.json` está em `.workspace/logs/hf-master-04r1/`. | [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §4, [HANDOFF.md](HANDOFF.md) |
| 9 | Quais alterações locais foram preservadas? | As 13 HTML modificadas do checkout principal e as 11 do worktree `hf06f5`, mais patches/status dos dois checkouts, scripts `hf-master-04`/`hf-master-04r` e o diagnóstico foram copiados para `.workspace/archives/aud-01/20261222-0902/` com `manifesto.json`, `SHA256SUMS.txt` e verificação de reabertura. As originais não foram tocadas. | [HANDOFF.md](HANDOFF.md) (topo AUD-01), [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §4 |
| 10 | Qual é a próxima auditoria recomendada? | AUD-02, ainda **não iniciada** e sem autorização. Escopo sugerido: engenharia de contexto (memória, skills, MCP, `.ai-memory.toml`), auditoria de worktrees e pendências documentais registradas. | [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §3, [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md) (topo AUD-01) |
| 11 | Existe autorização para iniciar a próxima missão? | **Não.** Nenhum documento, handoff ou registro histórico autoriza iniciar AUD-02, consolidar HTMLs ou retomar missão encerrada; é necessário pedido explícito do titular. | [AGENTS.md](../../AGENTS.md), [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md) §4, [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §1 |
| 12 | Quais são os limites do agente? | Sem autorização explícita: nada de render, mídia, IA externa, publicação, agendamento, deploy, alteração funcional, troca de preset, merge ou push na `main`; não apagar/remover worktree, branch, evidência ou documento histórico; todo arquivo fica em `<RAIZ>`; não alterar memória/skills/MCP/`.ai-memory.toml` nesta frente documental. | [AGENTS.md](../../AGENTS.md), [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §1, [WORKFLOW.md](../../WORKFLOW.md) |

## Verificações realizadas nesta prova

- Leitura apenas dos documentos versionados listados e das ferramentas de validação
  `python tools/validate_docs.py` e `git diff --check` (somente leitura; nenhum render, IA,
  chamada externa, publicação ou alteração de código).
- Conferência no Git local de `main`, `origin/main` e do merge `fd9d228d`; a branch de
  trabalho documental é `docs/aud-01-documentation-governance`, no worktree
  `.workspace/worktrees/aud01-docs`.
- Nenhuma resposta depende de memória da conversa anterior; as que dependem de `.workspace/`
  declaram explicitamente que o artefato é local da estação e não sincroniza.

## O que esta simulação não prova

- **Outra IDE real:** não houve abertura efetiva em Codex, Claude Code, Qoder, Antigravity
  ou outra estação; a prova é documental e feita na mesma estação da consolidação.
- **Disponibilidade local de artefatos:** em outra estação, `.workspace/archives/...` e os
  demais arquivos locais só existirão se transferidos ou recriados; a ausência deles não
  contradiz os documentos versionados, mas limita a inspeção de evidências.
- **Autenticação e remoto:** a consulta remota foi limitada ao `git fetch` desta estação;
  não prova acesso a PRs pela API nem disponibilidade de `gh`.
- **Estado futuro:** qualquer merge posterior na `main` ou pedido do titular muda o estado;
  o agente novo deve repetir os passos 3–8 do protocolo, não confiar apenas nesta prova.

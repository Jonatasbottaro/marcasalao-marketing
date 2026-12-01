# HF-005.5 — Proposta de PR e estratégia de integração

**Data:** 29/11/2026. **Natureza:** proposta técnica em rascunho; **nenhuma PR foi
aberta, nenhum merge foi executado e nenhum gatilho de CI foi ativado**. A abertura e a
ativação dependem de autorização específica do titular. **Branch de trabalho:**
`codex/hyperframes-hardening-hf005`. **Worktree:** `<RAIZ>/.workspace/worktrees/hf005`.
**HEAD de auditoria:** `16e6221`; o commit documental foi enviado com push normal
(`16e6221..3ecb3ba`, sem force) e **HEAD local = origin** (conferir `git log -1`).

## 1. Cabeçalho proposto

| Campo | Valor |
|---|---|
| Título (PR C) | `HF-005 — hardening de rede, Chrome e prontidão de integração` |
| Head | `codex/hyperframes-hardening-hf005` |
| Base | `main` (após os PRs A e B; ver §2) |
| Draft | **sim**, até CI Windows/Ubuntu e revisão humana |
| Merge | **merge commit** no padrão do repositório, sem squash e sem force |
| Commits no HEAD de auditoria | 69 contra `main`; **23** contra `codex/hyperframes-creative-hf004` |
| HEAD de auditoria | `16e62214bd09cd84b81a994c6ea18f60c2ff2919` (o PR deve usar o HEAD final da branch após os commits documentais da HF-005.5) |
| `main` de referência | `7f1c7ff`; é ancestral do HEAD, sem commits ausentes na branch |
| Abrir PR | **NÃO AUTORIZADO NESTA RODADA** |

A busca pública no GitHub por PRs relacionadas (`hyperframes`, `HF-004`, `HF-005`)
retornou **zero** resultados. A PR #35, aberta, é da operação Op 26 e não pertence a esta
cadeia. Não há PR existente para reutilizar ou conflitar.

## 2. Dependências e estratégia recomendada

A branch HF-005 é uma pilha já commitada, não uma branch isolada:

| Etapa | Branch | Commits contra a base anterior | Escopo | Dependência |
|---|---|---|---|---|
| A | `codex/hyperframes-core-migration` | 38 contra `main` | HF-001: motor HyperFrames, contratos, adaptador, runner e testes de base | Nenhuma; `main` é ancestral |
| B | `codex/hyperframes-creative-hf004` | 8 contra A | HF-004: Creative Engine, campanha v4, skills, registry e templates | A integrado |
| C | `codex/hyperframes-hardening-hf005` | 23 contra B no HEAD de auditoria + commits documentais | HF-005.1–HF-005.5: RIP-01/RIP-02, Chrome, Studio, CI e prontidão | A e B integrados |

**Recomendação:** três PRs sequenciais, cada um com base `main` no momento da abertura,
merge commit e o mesmo gate técnico. Isso mantém o diff revisável (38 + 8 + 23 commits no
HEAD de auditoria, mais os commits documentais) e permite rollback independente. O PR C só deve ser aberto depois de A e B estarem na
`main`; nesse momento o diff de C é apenas a camada HF-005, não a pilha inteira.

**Limite da estratégia:** o workflow HyperFrames está na camada C; os PRs A/B **não**
executam esse workflow. O gate HyperFrames só passa a valer no PR C (ou depois que o
workflow chegar à `main`). Para exigi-lo desde A/B, seria necessário um commit/PR só de CI
na base antes de A — não proposto, pois anteciparia a camada C e ampliaria o escopo.

**Alternativa:** uma única PR cumulativa — 69 commits, 540 arquivos e 75.101 inserções
(3.911 remoções) no HEAD de auditoria, mais os commits documentais — contra `main`. É tecnicamente possível porque não há conflito simulado,
mas reduz a qualidade de revisão e amplia o rollback. Se o titular preferir essa via, o
título deve ser `HyperFrames — motor, campanha v4 e hardening (HF-001/004/005)` e a
revisão deve ser feita por commit, não pelo diff agregado.

A ordem A → B → C é obrigatória: C contém A e B; abrir C antes deles mistura as três
camadas no mesmo diff. Recalcular `git rev-list --count main..HEAD` e
`git diff --shortstat main...HEAD` no HEAD final antes de abrir; os números acima são do
HEAD de auditoria `16e6221`. O `git merge-tree --write-tree HEAD origin/main` terminou com
exit 0, sem marcadores de conflito, mas isso não substitui a execução do CI.

## 3. Resumo técnico para o PR C

- **RIP-01:** contenção de caminhos pela forma física, com rejeição de symlink/junction e
  paridade entre o adaptador Node e as ferramentas Python.
- **RIP-02:** guarda de rede por navegador, com proxy de negação em `127.0.0.1`, allowlist
  de porta loopback exata registrada por `page.goto`, bloqueio de HTTP absoluto,
  `CONNECT`, WebSocket e protocolos externos; preload fail-closed no adaptador.
- **Chrome/Studio:** no Windows, `config/env.sh` prefere o Chrome completo instalado
  (sandbox ativo) ao `chrome-headless-shell` 158 que aborta; caminho explícito em
  `HYPERFRAMES_BROWSER_PATH` continua prevalecendo.
- **CI:** workflow HyperFrames 0.9.103 permanece rascunho `workflow_dispatch`; a
  proposta de gatilho está em §6 e **não foi aplicada**.
- **Documentação:** relatórios, evidências, backlog, plano de testes, estado, handoff,
  próximos passos e mapa documental atualizados; nenhuma identidade visual foi alterada.

## 4. Correções e evidências que o PR C carrega

| Tema | Evidência técnica | Limite |
|---|---|---|
| Contenção de caminhos (RIP-01) | testes negativos de symlink/junction, paridade Node/Python, `check` do adaptador | não houve execução Linux nesta estação |
| Guarda de rede (RIP-02) | 5/5 testes; laboratório A/B real com B em `bHitCount: 0`; `NETWORK_GUARD_MISSING` fail-closed | CLI direta fora do wrapper/adaptador continua sem guarda |
| Chrome/Studio | Chrome 158.0.8127.89 com sandbox; exportação única `status=completed`; teste de ciclo `OK` em 150,252 s | a matriz de 18 variantes é específica do Windows |
| Regressão | 486 testes, 0 falhas, 0 erros, 0 skips, 486/486 em 398,024 s, exit 0 | baseline HF-005.4; não foi reexecutada em Linux |
| Vídeo | MP4 1080×1920, 24 s, 1 vídeo/0 áudio, sem legenda narrativa queimada e sem SRT padrão | aprovação visual/editorial/comercial pendente |

## 5. Testes e gates exigidos

Antes de marcar o PR como pronto para revisão:

1. `hyperframes-validation.yml` verde em `ubuntu-latest` e `windows-latest`, com Node 22,
   Python 3.12, HyperFrames 0.9.103, FFmpeg do runner, smoke, adaptador, determinismo,
   stills, fila do Studio e invariante de mídia.
2. `local-render-validation.yml` verde (suíte Python pesada, `release_check`, contratos,
   E2E e renders de prova).
3. `platform-validation.yml` verde (Node 22/24, TypeScript).
4. `studio-frontend-ci.yml` verde quando os caminhos de frontend forem tocados.
5. Revisão humana da versão exata do Reel v4, dos cinco PNGs, da tipografia Arial/Arimo e
   da interação visual do Studio.

O CI não foi executado nesta estação: não há `gh`, token ou PR autorizada, e o workflow
não está na branch padrão. **Nenhum check verde de CI pode ser declarado.**

## 6. Menor alteração de CI proposta (não aplicada)

O bloqueio é estrutural: `workflow_dispatch` só aparece na UI/API quando o arquivo existe
na branch padrão; nesta estação o arquivo existe apenas em HF-005. A menor alteração para
permitir validação de PR é trocar o bloco de gatilho por:

```yaml
on:
  pull_request:
  workflow_dispatch:
```

Sem filtro de `paths` na primeira versão: o workflow consome `renderers/hyperframes/**`,
`platform/**`, `tools/**`, `tenants/**` e pedidos do piloto; um filtro incompleto criaria
falso verde. O custo é rodar em toda PR; otimizar depois com uma lista revisada.

Recomendações complementares, na mesma alteração ou em follow-up:

- `timeout-minutes: 45` no job (hoje não há timeout explícito; o padrão é 360 min).
- passo dedicado `node --test renderers/hyperframes/tests/network-guard.test.mjs`, porque
  o workflow atual não executa a matriz dedicada da guarda (o adapter smoke não substitui
  os testes negativos A/B).
- corrigir o comentário do invariante de mídia: ele fala em `.mp4/.png`, mas o código
  verifica `.mp4/.wav`.
- manter `permissions: contents: read`; não introduzir segredos, deploy ou publicação.
- opcional: `concurrency` para cancelar execuções antigas da mesma PR.

**Não aplicar o gatilho sem autorização.** Se o titular autorizar, a sequência segura é:
abrir o PR C em rascunho; confirmar na primeira execução que o GitHub usa o workflow do
próprio PR; se a política do repositório não o fizer, landar primeiro um commit mínimo de
CI na `main` com o gatilho e filtros que não disparem em código ausente, e então reabrir
a validação. Nenhuma dessas etapas foi executada.

## 7. Segurança e limitações declaradas

- A guarda cobre o caminho oficial (wrapper `hf.sh` e adaptador). `npx hyperframes` ou
  chamada direta do binário **não** instala a guarda; não há cobertura universal.
- A allowlist é por porta loopback registrada por `page.goto`; não é um bypass geral de
  loopback. `localhost` pode resolver `127.0.0.1` ou `::1` e ambos os casos são tratados
  pelo desenho, sem liberar todas as portas.
- O adaptador falha fechado quando o guard está ausente/desligado
  (`NETWORK_GUARD_MISSING`/`NETWORK_GUARD_DISABLED`).
- O workflow não usa segredos e tem permissão somente de leitura; as actions estão
  referenciadas por tag, não por SHA (risco de supply chain aceito no rascunho atual).
- O sandbox do Chrome **não** foi desativado. `HYPERFRAMES_CHROME_SANDBOX=0` não é usado.
- O CLI direto e a ausência de execução Linux impedem declarar cobertura multiplataforma
  ou integração concluída.

## 8. Rollback

Como não há deploy, publicação, migração de banco ou alteração de dados externos, o
rollback é de código/documentação:

1. Se C for integrado: `git revert -m 1 <merge_commit_de_C>` na `main`, sem force.
2. Se B e C forem integrados: reverter C e depois B, na ordem inversa; A permanece.
3. Se a via cumulativa for escolhida: um único `git revert -m 1` do merge commit remove a
   pilha inteira, mas o impacto é maior; por isso a via staged é preferida.
4. Preservar os artefatos locais e os hashes; rollback de código não apaga MP4/ZIP/logs.
5. Reexecutar os gates mínimos após o revert e registrar o novo HEAD.

O repositório usa merge commits (`merge(integracao): ...`); a estratégia preserva os
commits e permite reverter a integração sem reescrever história. Não usar reset, clean,
rebase ou force push.

## 9. Pendências humanas e critérios de aceite

- [ ] Autorização específica para abrir o PR C (e, se aplicável, A/B).
- [ ] Autorização para ativar `pull_request` e/ou executar `workflow_dispatch`.
- [ ] CI Windows/Ubuntu verde, com logs vinculados ao HEAD.
- [ ] Aprovação visual, editorial e comercial da versão exata.
- [ ] Decisão Arial normativa × exceção Arimo.
- [ ] Revisão da licença GSAP/HyperFrames/Arimo para o uso comercial pretendido.
- [ ] Definição de required checks e revisores na proteção da `main`.
- [ ] Rollback ensaiado em branch descartável, se o titular exigir.

## 10. Texto-base para o corpo do PR C

> Esta PR integra a camada HF-005 sobre HF-001/HF-004: contenção física de caminhos,
> guarda de rede por porta loopback, correção do Chrome no Windows, revalidação do Studio
> e documentação de CI. Não publica, não faz deploy, não agenda e não altera identidade
> visual. A regressão Windows registrou 486/486 testes (0 falhas, 0 erros, 0 skips) e a
> guarda 5/5; o CI Windows/Ubuntu ainda não foi executado. Permanecem pendentes as
> aprovações humanas e a decisão sobre o gatilho `pull_request`. Rollback por revert do
> merge commit, na ordem inversa. **Não integrar antes de CI verde e aprovação humana.**

## 11. Decisão explícita desta rodada

**Não abrir PR, não ativar gatilho, não fazer merge, não fazer deploy e não publicar.**
A branch fica revisável e a proposta fica registrada; a decisão é do titular.

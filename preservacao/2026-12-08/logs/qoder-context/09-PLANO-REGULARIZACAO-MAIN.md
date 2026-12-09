# 09 — Plano de regularização da main local

QODER-05, ETAPA P + §30 K. **Plano para decisão do titular.** Nada foi executado: atualizar,
stashear ou integrar a main é justamente o que o §5 proíbe ("Não altere a main", "Não fazer
commit, push, PR ou merge") e a memória do projeto registra a decisão anterior de **não**
atualizar o checkout por causa deste mesmo estado **[medido + histórico]**.

## 1. Estado medido (21:36Z, após `git fetch origin --prune`)

| fato | valor |
| --- | --- |
| HEAD local | `7f1c7ff` — 2026-11-24T18:55:17-03:00 |
| ponta de `origin/main` | `6568f5f` — 2026-12-05T20:52:14-03:00 (merge da PR #57) |
| divergência | **252 atrás, 0 à frente** (fast-forward possível, nenhum commit local órfão) |
| working tree sujo | `M tools/render_local.py` (+7/−1) |
| não rastreados | `.qoder/`, `skills-lock.json`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, 4 arquivos `04-legendas/ns001_roteiro_001_v2*_studio_bella.*` |
| worktrees registradas | 30 |
| commits remotos que tocam o arquivo sujo | `8edc311`, `a581b52`, `afaafa1` **[medido: `git log HEAD..origin/main -- tools/render_local.py`]** |

Consequência direta: **o conflito não é teórico** — a atualização de `main` precisa escrever no
mesmo arquivo que tem modificação local não commitada. Por isso o plano tem gate de preservação
antes de qualquer movimento.

## 2. Por que isto importa para a continuidade

- A main atrasada é a base que novos worktrees e o candidato portável herdam. Sem fast-forward, a
  "primeira execução limpa" da QODER-03 é contada contra uma árvore de 11 dias atrás **[deduzido
  do estado medido]**.
- O candidato `tools/qoder_continuity.py` deve ser commitado **sobre** a main atual (doc 08 §4);
  sobre `7f1c7ff` ele criaria divergência nova.
- Os documentos de contexto (`docs/contexto/README.md`) apontam para estado posterior ao HEAD
  local, o que produz a contradição que a ETAPA Q precisou reconciliar **[medido: divergências
  listadas no doc 11]**.

## 3. Sequência proposta (4 fases, cada uma é autorização própria)

### Fase A — congelar evidência do estado atual *(somente leitura)*
```
git rev-parse HEAD && git status --short --branch
git diff tools/render_local.py > <RAIZ>/.workspace/logs/main-regularizacao/render_local.patch
git diff --stat >> <RAIZ>/.workspace/logs/main-regularizacao/estado.txt
```
Aceite: patch com +7/−1 igual ao medido, e `git worktree list --porcelain` arquivado.

### Fase B — preservar a modificação local **com tag única**
Proibido usar `git stash`/`git stash pop` crus (ambiente de worktrees compartilhadas).
```
git stash push -u -m "main-regularizacao-2026-12-08T<hhmm>Z-jonatas"
git stash list --format="%gd %ci %gs"     # registrar a entrada exata criada
```
Alternativa preferida, sem stash: `git worktree add` de `origin/main` em
`.workspace/worktrees/main-252` e trabalhar lá, deixando o checkout principal intocado. **[declarado
como recomendado: não mexe no que outras sessões podem estar usando]**

### Fase C — atualizar
- Opção C1 (recomendada): fast-forward do checkout principal só **depois** de conferir que nenhuma
  sessão ativa o usa (`git worktree list`, processos `node`/`qoder` vivos).
- Opção C2: atualizar apenas a worktree nova da Fase B; main local continua em `7f1c7ff` até
  decisão explícita.
- Proibido: `git reset --hard`, `git checkout -- .`, `git clean -fd`, `git stash pop` automático
  **[regra de segurança operacional]**.

### Fase D — reintegrar a modificação
```
git apply --3way <RAIZ>/.workspace/logs/main-regularizacao/render_local.patch
```
Conflito esperado em `tools/render_local.py` (3 commits remotos o tocaram). Resolver por
**reconciliação de conteúdo**, registrar o resultado e conferir que o patch local é
**redundante** com `a581b52`/`afaafa1` antes de manter qualquer linha — as memórias de projeto
indicam que o `--clean` remoto já cobre parte do que o patch local faz **[histórico: PR #40,
#56/#57]**. Se redundante → descartar o patch **só com autorização explícita**.

## 4. Gate de aceite global

1. `git rev-parse --short HEAD` == ponta de `origin/main` (0 atrás, 0 à frente).
2. `git status --short` sem `M` inesperado e sem perda dos não rastreados (os 6 itens da §1
   continuam presentes: `.qoder/`, `skills-lock.json`, `editorial-v2/`, 4× `04-legendas/`).
3. `tools/render_local.py` integra o conteúdo remoto; nenhuma linha local descartada sem decisão.
4. `git worktree list --porcelain` sem worktree órfã criada por este plano (limpeza autorizada só
   depois dos gates fecharem **[política de fases do usuário]**).
5. Nenhum commit, push, PR ou merge produzido por este plano **[§5]**.

## 5. Riscos e reversão

| risco | mitigação / rollback |
| --- | --- |
| outra sessão escrevendo no checkout durante a Fase C | usar C2 (worktree isolada) em vez de tocar a main |
| stash órfão (esquecido, ou recuperado errado) | entrada rotulada com hora UTC e autor; recuperar por `git stash apply stash@{n}` **explícito**, nunca `pop` às cegas; conferir `stash list` vazio só ao final **[política do usuário]** |
| perda dos não rastreados por `checkout -f`/`clean` | proibidos no plano; só `apply --3way` |
| o patch local conflitar e alguém "resolver" tomando o remoto sem ler | Fase D exige diff lido e comparação com `a581b52`/`afaafa1` |

## 6. Decisões que precisam do titular antes de qualquer execução

1. Atualizar o **checkout principal** ou apenas uma **worktree nova** (C1 vs C2)?
2. O patch `+7/−1` em `tools/render_local.py` ainda tem valor perante `a581b52`/`afaafa1`, ou é
   redundante e pode ser descartado?
3. Os 6 itens não rastreados (§1) são trabalho a versionar, lixo de estação, ou material de outra
   missão? **[medido: existem agora; nada foi tocado]**
4. Confirmar a próxima tarefa da fila (N.4 pelo Studio × validar N.5) — o plano de regularização
   muda a base em que ela roda **[doc 01 §6]**.

## 7. G19 (main local preservada) — parecer

**GO**: HEAD segue `7f1c7ff`, 0 commits, 0 pushes, working tree com a **mesma** única modificação
preexistente e os mesmos não rastreados **[medido 21:36Z + CTX-20]**. A regularização está
**planejada**, não executada, e é G-adjacente a G25 (nenhuma publicação não autorizada).

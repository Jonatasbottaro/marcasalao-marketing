# 08 — Política de versionamento e publicação (branch isolada)

QODER-05, ETAPA R + §30 K. **Preparação**, não execução: a missão proíbe commit, push, PR e merge
**[§5, §31]**. Este documento diz o que deve entrar, em que ordem, com que gate e quem autoriza.

## 1. Princípios

1. **Conteúdo, não caminho.** Documentos versionados nunca fixam raiz de máquina: `<RAIZ>` ou a
   formulação estrutural **[regra do AGENTS.md, reforçada em 12/11/2026]**.
2. **Estado local não é versão.** Trava, heartbeat, `sessionId`, atestação, `BLOCKERS.json` e
   `RUN-HISTORY.jsonl` ficam fora do Git para sempre **[doc 03 §2]**.
3. **Prova acompanha a asserção.** Todo número de teste publicado vem com comando, data UTC,
   SHA do alvo e contagem por classe. Sem isso, é texto, não evidência.
4. **Uma mudança por commit, branch isolada, sem squash, sem force.** Padrão das PRs da R4.2
   **[histórico: `docs/governanca/CI-E-PRS.md` + memória de projeto sobre merges]**.
5. **Allowlist editorial e de mídia intocáveis** — nenhum destes commits toca allowlists,
   `tenants/`, políticas editoriais ou conteúdo publicado **[§5]**.

## 2. O que entra no primeiro commit (conjunto mínimo)

| caminho | tipo | precedência |
| --- | --- | --- |
| `tools/qoder_continuity.py` | mecanismo portável (candidato) | depois de 1 aprovação de pares |
| `tools/tests/test_qoder_continuity.py` | suíte CTX-01..20 | mesmo commit que o mecanismo |
| `tools/qoder-continuity.control-plane.example.json` | exemplo de plano de estação | renomeado do staging |
| `docs/planejamento/QODER-03-DRIVER.md` | contrato canônico do driver | substitui a única cópia em `.workspace` |
| `docs/planejamento/QODER-04-QUALITY.md` | gates G01..G17 + findings | idem |
| `docs/operacao/QODER-RUNBOOK.md` | renovação, retomada, emergência | doc 05 expandido |
| `docs/governanca/MAPA-DOCUMENTAL.md` | correção do link quebrado `:127` e inclusão de `R42-FASE-N.md` | doc 11 |
| índice `docs/README.md` | apontar os novos documentos | último, depois dos arquivos existirem |

**Não entra:** staging de evidências brutas, `ctx-relatorio.json` (só os números), qualquer
`CURRENT-STATE.json`/`BACKLOG.json` desta estação enquanto carregarem UUIDs e caminhos locais,
`.workspace/devlogs/*.md` com raiz literal, `%TEMP%/audit_all_16b.json` **[declarado]**.

## 3. Transformações obrigatórias **antes** de commitar

| # | ação | motivo |
| --- | --- | --- |
| T-1 | trocar UUIDs de job e caminhos de trava legada por `control-plane.json` | já feito no candidato **[medido]** |
| T-2 | reescrever o campo de evidência do backlog para caminho relativo | backlog carrega caminho absoluto **[medido]** |
| T-3 | varrer glifos CJK/cirílicos em texto pt-BR e reler linhas geradas por script | regra de verificação do usuário **[histórico]** |
| T-4 | rodar `python tools/tests/test_qoder_continuity.py` e as duas suítes homologadas, com `control-plane` de estação | asserções do commit **[medido: verdes]** |
| T-5 | `git status --short` + `git diff --stat` conferidos, confirmando que nada preexistente entra | §5 proíbe limpar alterações preexistentes |
| T-6 | `git ls-files --error-unmatch` nos novos caminhos, depois do `git add` | evitar "commitou e não versionou" |
| T-7 | conferir que `.workspace/` continua ignorada só em `.git/info/exclude`, **sem** editar o `.gitignore` versionado **[regra do AGENTS.md]** |

## 4. Sequência de publicação (quando houver autorização)

```
branch: feat/qoder-context-portability   (a partir de origin/main atualizado)
  commit 1: tools/qoder_continuity.py + testes + exemplo de control-plane
  commit 2: docs/planejamento/{QODER-03-DRIVER,QODER-04-QUALITY}.md
  commit 3: docs/operacao/QODER-RUNBOOK.md
  commit 4: correções documentais (MAPA-DOCUMENTAL, índice)
PR -> gates locais (T-4) -> CI -> revisão do titular -> merge aprovado
```

A **branch exclusiva de integração dos mecanismos de automação** foi autorizada apenas
"localmente" **[§5]**; nenhuma foi criada aqui porque criá-la sem commit seria inútil e porque a
decisão de base depende de atualizar a main — pendência do titular (§doc 09). **[medido: zero
branches criadas nesta missão]**

## 5. Riscos de versionar agora

| risco | mitigação |
| --- | --- |
| a main local está **252 commits atrás** e o working tree tem `M tools/render_local.py` preexistente | não rebasear nem limpar por conta própria; pedir decisão (doc 09) |
| o mecanismo ativo (`qf.py`) ainda é usado pela QODER-03 | candidato entra como **arquivo novo**; substituição é fase própria após 3 runs limpos |
| documentos descrevem estado que já mudou (A-04 corrigido só na worktree, sem commit) | rótulo explícito "correção local não publicada" em cada menção **[medido]** |
| hash canônico `c1efc9a4…` continua fora da allowlist | intocado; decisão pendente do titular **[medido]** |

## 6. G18 (estratégia de versionamento preparada) — parecer

**GO**: conjuntos, transformações, sequência e riscos escritos, com os arquivos já em staging e
testados.
**Nada publicado** — G25 verificado: `git status --short` continua com a única modificação
preexistente e HEAD inalterado **[medido: CTX-20]**.

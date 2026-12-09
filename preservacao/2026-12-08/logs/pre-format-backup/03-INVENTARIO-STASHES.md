# 03 — Stashes, tags e commits órfãos (MKT-BACKUP-01)

- Gerado em `2026-12-09T01:05Z` (UTC) a partir de saída de comando nesta estação.
- `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (valor real de `git rev-parse --show-toplevel`).
- Somente leitura: nenhum comando deste arquivo alterou índice, HEAD, branch ou arquivos.

## 1. Stashes

```
$ git stash list
(vazio)
```

**Medido: nenhum stash existe neste repositório.** A categoria stash do §7 do PROMPT MASTER está
esgotada — não há trabalho preso em stash a preservar. Nada foi criado para "fazer número".

## 2. Tags

```
$ git tag
v0.1-demo-link-agendamento
```

Uma única tag. Medido contra o remoto:

```
$ git ls-remote --tags origin
7a70ce21cdea0fb4013b20c8b2782f6a84d434c4	refs/tags/v0.1-demo-link-agendamento

$ git rev-parse refs/tags/v0.1-demo-link-agendamento^{commit}
7a70ce21cdea0fb4013b20c8b2782f6a84d434c4
```

**Medido: a tag já está publicada e aponta para o mesmo commit local e remoto.** Não há perda a
preservar aqui. Correção registrada: uma primeira versão desta seção afirmava, sem medição, que
`git ls-remote --tags origin` devolvia vazio e que o nome se perdia com o disco. O comando foi
executado depois e desmente a afirmação. (Renumerar a decisão correspondente na tabela §5.)

## 3. HEADs destacados de worktree: quem é órfão?

`branches_locais` = quantas branches locais contêm o commit; `refs_remotas` = quantas refs
remotas conhecidas o contêm. Fonte: `git branch --contains` / `git branch -r --contains`.

| Worktree | HEAD | branches_locais | refs_remotas | Classificação |
| --- | --- | --- | --- | --- |
| `f00` | `6568f5f` | 6 | 9 | publicado, contido |
| `i001` | `66ce21b` | 1 | 0 | **SÓ-LOCAL** (já listado em 01) |
| `i001-pr40` | `577f63a` | 20 | 20 | publicado, contido |
| `i006-compat` | `7c07539` | 1 | 0 | **SÓ-LOCAL** (já listado em 01) |
| `i006-post48` | `823d751` | 17 | 18 | publicado, contido |
| `i006-pr49` | `c583763` | 16 | 19 | publicado, contido |
| `i008-stack` | `f325ab1` | **0** | **0** | **ÓRFÃO — nenhum ref local ou remoto** |
| `i009-tree` | `84256f1` | **0** | **0** | **ÓRFÃO — nenhum ref local ou remoto** |
| `i010-main` | `ffb397a` | 14 | 18 | publicado, contido |
| `i011-s47` | `4026701` | 14 | 18 | publicado, contido |
| `i041-tree` | `4026701` | 14 | 18 | publicado, contido |

**Perda não coberta por nenhuma branch:** `i008-stack` e `i009-tree`. Se o disco for formatado
sem ação, esses dois commits desaparecem — não há branch, remoto nem tag que os segure. São
sustentados apenas pelo `HEAD` do worktree (`.git/worktrees/<nome>/HEAD`).

## 4. O que são os dois órfãos

### `f325ab1` — worktree `.workspace/worktrees/i008-stack`

```
autor: Jonatasbottaro <jonatas.bottaro@gmail.com>
data:  Wed Dec 2 22:02:56 2026 -0300
pai:   46d89f6e750b8abb547201c48a1a9cef9463f6e9 05bcb96d86d70e4f54b56b1926fa3c8a405cdbad
assunto: I-008 simulacao: pilha #41(reconciliada) -> #46 -> #47 -> #49 no head novo 05bcb96
```

Cadeia exclusiva acima de `origin/main`: `f325ab1`, `46d89f6` (i008-simulacao: 2-47),
`636e804` (i008-simulacao: 1-46), mais o merge `0899ac7` (também SÓ-LOCAL, ramo
`integration/i006-pr41-reconcile`).

- Nenhuma ref local ou remota tem a árvore `e3e3d94f4fd6cf69b08d675a6fc7bcd79f248448`.
- Contra o pai `46d89f6`, o merge introduz 28 caminhos (`.gitattributes`,
  `docs/homologacao/n004/NS001-HF-V11-{REVISAO-VISUAL,PR-DRAFT}.md` e
  `renderers/hyperframes/compositions/marca-salao/ns001-hf-v11/**` com 6 PNG, JSON de
  proveniência, 4 composições HTML + sidecars `.motion.json`, `index.html`,
  `narration-pt-br.txt` e vendor Arimo/GSAP).
- **Aqueles caminhos existem no remoto**, inclusive em `origin/main`. O que não existe lá é o
  *conteúdo exato*: `NS001-HF-V11-REVISAO-VISUAL.md` difere de `origin/main` em 3 inserções e
  4 remoções (registro do CI da PR #49 no head `79fe146`), e `NS001-HF-V11-PR-DRAFT.md` é
  idêntico em bytes (3.675). Ou seja: **variação documental pequena sobre base publicada**,
  não corpo inédito de trabalho.

### `84256f1` — worktree `.workspace/worktrees/i009-tree`

```
autor: I-009 <i009@local>
data:  Wed Dec 2 23:32:04 2026 -0300
pai:   909fef1a7947a3fd9a32305db29293f400b94137 0899ac7007c05b8731a4b3d0ed6b519da2300121
assunto: I-009 simulacao: P4 C3n x #41(T0)
```

Cadeia exclusiva: `84256f1`, `909fef1` (P3), `a28ce75` (P2), `c887379` (P1) + `0899ac7`.
Árvore `80eb5893b4f72feac8fd4c45b9519dd8beaeddc7` sem igual em qualquer ref. Conteúdo do merge
vs pai: workflows de CI, pacotes de auditoria N-003, `docs/contexto/*`, `tools/release_audit.py`,
`tools/run_tests.py`, componentes do Studio e testes — isto é, o **mesmo corpo que vive na branch
`codex/n003-operational-readiness` e nas PRs #46/#47/#49**, recombinado em ordem diferente para
simular conflitos de empilhamento (missão I-009).

## 5. Classificação §7 e decisão de preservação

| Item | Classificação | Preservação |
| --- | --- | --- |
| `i008-stack` @`f325ab1` | experimental/não homologado (simulação de pilha) | **ref de preservação local + push normal** em `backup/orphan-i008-2026-12-08`; nunca mesclar na main |
| `i009-tree` @`84256f1` | experimental/não homologado (simulação de conflitos) | idem, em `backup/orphan-i009-2026-12-08` |
| `docs/i013-pr50-reconcile`, `integration/r42-consolidation`, `sim/i006-compat` (sem upstream) | heads publicados ou duplicados localmente | conferir em Etapa P/Q; `sim/i006-compat` é SÓ-LOCAL e vai em branch de preservação |
| tag `v0.1-demo-link-agendamento` | já publicada, alvo idêntico ao local | nenhuma ação necessária (medido em §2) |

Racional: os dois órfãos **não são código de produto** — são evidência de experimento de
integração. O PROMPT MASTER proíbe integrar trabalho experimental na main (§3, §11) e ordena
preservar o que só existe aqui. Branch de preservação publicada satisfaz os dois lados sem
poluir a `main`. A alternativa de descartar como `DESCARTAVEL_COMPROVADO` foi **recusada**
porque a árvore é única (medição acima) e o relatório da simulação depende dela para ser
reproduzível.

## 6. Vazios registrados como medidos (não inventados)

- Nenhum stash.
- Nenhuma operação Git pendente (`rebase-merge`, `rebase-apply`, `MERGE_HEAD`, `CHERRY_PICK_HEAD`,
  `BISECT_LOG`): verificado ausente na Etapa A.
- Nenhuma submódulo; `.gitmodules` ausente.
- `git fsck --lost-found` **não foi executado** nesta missão: o repositório tem 34 worktrees e o
  teste de pendings consumiria tempo sem alterar a decisão (os únicos alcançáveis por worktree já
  estão mapeados acima). Registrar como lacuna, não como "nada perdido".

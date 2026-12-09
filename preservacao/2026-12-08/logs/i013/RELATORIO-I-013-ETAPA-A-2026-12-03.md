# Etapa A — Preparação final da PR #50 para integração

**Operação:** I-013 / Etapa A. **Data:** 03/12/2026, 22:12Z → 22:31Z. **Estação:** raiz
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
**Escopo autorizado:** reconfirmar refs, verificar integrabilidade, conferir os 12 checks, revisar o
corpo, **retirar o Draft**, reconfirmar, preservar a #51, registrar e propor a autorização de merge.
**Proibido e não feito:** merge, commits, alteração de código ou de documentos versionados, mudança de
proteção, deploy, toque em worktrees de outras sessões, promoção de I-008…I-012.

---

## A.1 Reconfirmação de `origin/main` e do HEAD

`git fetch origin` (somente tracking refs; nenhum working tree ou branch local alterado):

| Ref | Valor | Esperado | Resultado |
| --- | --- | --- | --- |
| `origin/main` (`ls-remote`) | `3538cf80303e4333f7e5b4a8812b244fc6eca5e1` | `3538cf8` | **inalterado** |
| `origin/docs/i006-consolidacao` (`ls-remote`) | `2337ef93906115c50adce9165f7a74b2670a38f7` | `2337ef9` | **inalterado** |
| HEAD da PR #50 (API) | `2337ef93906115c50adce9165f7a74b2670a38f7` | idem | **idêntico** |
| Base da PR #50 (API) | `3538cf80303e4333f7e5b4a8812b244fc6eca5e1` | `origin/main` | **idêntico** |

Nem o HEAD nem a base mudaram desde o fecho da I-013 → **nenhuma interrupção foi necessária**.
Branch local desta estação `docs/i013-pr50-reconcile` = `2337ef9`, igual à ponta remota.

## A.2 Integrabilidade

`state=open`, `draft=true` (antes da Etapa A), `mergeable=true`, `mergeable_state=clean`,
`commits=7`, `changed_files=3`, `+1.299 / −0`. Ancestralidade verificada localmente:
`git merge-base origin/main 2337ef9` = `3538cf8` → a `main` é **ancestral estrita** da ponta
(`0 behind / 7 ahead`), logo o merge não tem conflito latente.

`git diff --name-status origin/main..2337ef9`:

```
M  docs/README.md
A  docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md
M  docs/governanca/MAPA-DOCUMENTAL.md
```

Consequência para o merge: como a base é ancestral, **a árvore do commit de merge é a árvore do HEAD**,
`7721937d520dc79376f225f03f94222aca1272ab` (pino de verificação da Etapa B). A árvore atual da `main` é
`e8264cd9f803149f64ee2fb0d70bf8a131453850`.

## A.3 Os 12 checks técnicos, com a segunda tentativa do Astryx

12/12 check-runs `completed / success` no head exato (re medido às 22:29Z; eixo de tempo do mais
recente: `21:47:44Z`, anterior ao un-Draft).

| Gate | ubuntu | windows |
| --- | --- | --- |
| Node 22 | success 0,5 min | success 0,9 min |
| Node 24 | success 0,6 min | success 1,4 min |
| HyperFrames 0.9.103 | success 2,4 min | success 9,2 min |
| **Astryx Studio Frontend** | success 2,5 min | **success 4,5 min — attempt 2** |
| render real · A | success 54,7 min | success 61,5 min |
| render real · B | success 61,8 min | success 65,7 min |

Registro formal da ressalva pedida no item 3: o job `windows-latest · Astryx Studio Frontend`
**falhou no attempt 1** (job `144596829841`, 5,6 min, `AssertionError: Erros de console acumulados:
['Failed to load resource: net::ERR_CONNECTION_REFUSED']`, Etapas 1–9 verdes) e **passou no attempt 2**
(job `144626127163`, 21:47:44Z→21:52:15Z, 16 Etapas, zero erros de console) após um único
`POST /actions/runs/47202266771/rerun-failed-jobs` (HTTP 201) autorizado como complemento da I-013.
Evidência de que só o job falho reexecutou: no listing do `run_attempt: 2`, o job ubuntu conserva os
timestamps originais `21:02→21:04`. Nenhuma causa-raiz declarada resolvida; classificação vigente é
**falha intermitente observada**. Logs dos dois attempts em `<RAIZ>/.workspace/logs/i013/`
(`i013-antiga-job-*.log`, `i013-rerun-job-*.log`, `i013-run-47202266771-jobs-attempt2.json`).

## A.4 Revisão do corpo da PR (sem tocar documentos versionados)

Corpo lido ao vivo e comparado byte a byte com a cópia registrada: **idêntico** (6.803 caracteres,
`sha256 506646f5…` == `.workspace/tmp/i013/pr50-body-final.md`). Conteúdo conferido: tabela de gates,
explicação dos filtros `paths` no merge commit, narrativa do flake/re-run, seção "Fora desta PR",
preservação da #51 — tudo ainda verdadeiro.

**Um único achado:** a linha 3 dizia `**Estado: Draft.**`, que se tornaria falsa após o item 5. Corrigido
por `PATCH /pulls/50` só no campo `body`: **6.803 → 6.955 caracteres** (+152),
`sha256 506646f5…` → **`00f9ef5b…`**. Antes de escrever, o script assertou `draft is False`, o SHA do
corpo e a igualdade com a cópia local; a substituição exigiu `count(old)==1`.

Nenhum arquivo versionado foi alterado: o diff `origin/main..2337ef9` continua os mesmos 3 caminhos e a
árvore do HEAD continua `7721937d…`. Cópias: `.workspace/logs/i013/i013-pr50-body-etapaA.md` (aplicado),
`i013-pr50-body-original-1891chars.md`, `i013-pr50-body-aplicada-5276chars.md`, `i013-pr50-body-final.md`.

## A.5 Retirada do Draft

Descoberta de API (registrada porque custa tempo a quem repetir): **`PATCH /pulls/{n}` com
`{"draft": false}` responde HTTP 200 mas é no-op** — `draft` seguiu `true` e `updated_at` não mudou.
Também não existe `Mutation.readyForReview` (campo inexistente → erro de validação, sem efeito). O
caminho é GraphQL **`markPullRequestReadyForReview(input:{pullRequestId:ID!})`**, confirmado por
introspecção do schema (269 mutações; `convertPullRequestToDraft` é o inverso). Atenção: o campo
GraphQL é `mergeStateStatus`, não `mergeableState`.

Executado às **22:28:48Z de 03/12/2026**: `{number:50, isDraft:false, headRefOid:2337ef9…,
baseRefOid:3538cf8…, mergeStateStatus:"CLEAN", reviewDecision:null}`. Resposta salva em
`i013-undraft-markReady-response.json`.

## A.6 Reconfirmação após a alteração

| Item | Antes | Depois |
| --- | --- | --- |
| `draft` | true | **false** (Ready for Review) |
| `state` / `merged_at` / `closed_at` | open / None / None | **open / None / None** |
| `mergeable` / `mergeable_state` | true / clean | **true / clean** |
| HEAD / base | `2337ef9` / `3538cf8` | **inalterados** |
| commits / arquivos / +/− | 7 / 3 / +1.299 −0 | **7 / 3 / +1.299 −0** |
| check-runs | 12 success | **12 success** |
| Runs de workflow do head | hyperframes 1, local-render 2, platform 1, studio-frontend 1 | **delta 0 em todos** |
| Corpo | 6.803 / `506646f5` | 6.955 / `00f9ef5b` (única mudança: a linha de estado) |
| Proteção da `main` | `required_status_checks: None`, `rulesets: []` | **inalterada** |

O delta nulo confirma a leitura dos workflows: nenhum deles declara `types:` para `pull_request`, e
`ready_for_review` não está no conjunto padrão de activity types → sair de Draft **não re-dispara CI**.
Os 12 checks continuam anexados ao mesmo head, válidos como evidência de merge.

## A.7 Preservação da PR #51 (roadmap Reanimate)

Reconferida após o un-Draft **e** após o PATCH do corpo da #50: `state=open`, `draft=true`,
head `6f60874b8821bdef289eb1d5d94749f9edf532c3`, base `3538cf8`, 1 commit / 1 arquivo / +130 / −0,
`body_sha256 fa9cd6b0…`, `updated_at 2026-12-03T20:33:14Z` — **inalterada em todos os campos**. Nada da
skill Reanimate foi instalado; nenhuma dependência HyperFrames foi tocada. Nenhuma worktree de outra
sessão movida ou removida (27 worktrees registradas, mesmas 27 do fecho da I-013).

## A.8 Autorização exata para a Etapa B (merge commit)

Nada aqui autoriza o merge. A Etapa B exige do titular a decisão explícita abaixo, e nada mais:

```
POST/PUT autorizado: merge da PR #50 na main por MERGE COMMIT, com pino de SHA.

  PUT https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing/pulls/50/merge
      { "sha": "2337ef93906115c50adce9165f7a74b2670a38f7",
        "merge_method": "merge",
        "commit_message": "docs(I-006): consolidação documental da main e das PRs #41/#46/#47/#48/#49 (#50)" }

  - merge_method "merge" (não squash, não rebase) → histórico dos 7 commits preservado na main
  - delete_branch omitido/false → a branch docs/i006-consolidacao continua
  - o campo "sha" faz o GitHub abortar se a ponta tiver mudado desde a Etapa A
  - se a API responder 403 por empilhamento, usar POST /pulls/50/merge-async e acompanhar a fila
    (precedente: PR #41, 03/12) em vez de tentar forçar
```

Validações obrigatórias imediatamente depois, antes de qualquer outra ação:

1. Resposta `{"merged": true, "sha": "<novo HEAD da main>"}`; `git fetch origin` e conferir
   `origin/main == <novo HEAD>`;
2. O novo commit tem **2 pais**: `3538cf8…` e `2337ef9…`;
3. **`git rev-parse <novo HEAD>^{tree}` == `7721937d520dc79376f225f03f94222aca1272ab`** — a árvore da
   ponta reconciliada, prova de que o merge não introduziu conteúdo além dos 3 arquivos;
4. `git diff --name-status 3538cf8 <novo HEAD>` = exatamente os 3 caminhos da §A.2;
5. `merged_at` preenchido e PR #50 `state=closed` por merge; PR #51 ainda `open`/`draft` com head
   `6f60874b…`;
6. CI pós-merge na `main`: esperar `local-render-validation.yml` (o filtro `push` inclui `docs/**`,
   então os jobs `render real` rodam de novo; pior caso medido 65,7 min contra teto de 120).
   `platform-validation` e `studio-frontend-ci` **não** devem rodar (filtros sem `docs/**`);
   `hyperframes-validation.yml` não tem gatilho `push`. Não tratar `queued`/`in_progress` como sucesso;
7. Limpeza: nenhuma worktree nova é necessária; a branch local `docs/i013-pr50-reconcile` pode ser
   mantida ou removida por decisão do titular.

## A.9 Parecer da Etapa A

**GO para a Etapa B.** A PR #50 está aberta, **Ready for Review**, integrável (`mergeable=true`, estado
`clean`), com os 12 checks técnicos verdes no head exato `2337ef9`, base na `main` atual, diff de 3
arquivos de documentação, histórico íntegro (merge, sem rebase nem força) e a PR #51 intacta. A
única ressalva herdada da I-013 permanece documentada: **o gate Astryx em Windows exigiu uma segunda
tentativa e sua intermitência não tem causa-raiz resolvida** — isso não bloqueia o merge (o job está
verde no head pinado), mas significa que a próxima escrita nesta branch pode repetir o flake, e o
fechamento do problema exige autorização de alteração de código, não outra reexecução.

Ressalvas menores, sem efeito sobre a integração: duas referências vencidas do I-005 seguem fora desta
PR; nenhum teste cobre os índices documentais; required checks continuam inativos (`rulesets: []`).

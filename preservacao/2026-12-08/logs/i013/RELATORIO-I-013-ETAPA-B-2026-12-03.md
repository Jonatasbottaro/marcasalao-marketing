# Etapa B — Merge commit da PR #50 na `main`

**Autorização do titular:** "executar o merge commit da PR #50 na main com o SHA pinado, sem apagar a
branch, e validar os dois pais, a árvore `7721937d` e o CI pós-merge."
**Execução:** 03/12/2026, 22:35:40Z. **Estação:** raiz
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

---

## B.1 Preflight (e o motivo de ter parado uma vez)

Reafirmado antes de escrever: `origin/main = 3538cf8…`, `origin/docs/i006-consolidacao = 2337ef9…`,
PR #50 `open` / `draft=false` / `mergeable=true` / `clean` / corpo `sha 00f9ef5b`, PR #51 intacta.

**Primeira tentativa de preflight abortou o merge por assert.** A contagem de check-runs do head subiu de
12 para **13**: apareceu `CodeRabbit` (`app slug=coderabbitai`, id do check `144652181017`), iniciado às
**22:29:35Z** — 47 s depois do un-Draft da Etapa A (22:28:48Z) — com
`status=completed / conclusion=skipped` e output
`"Review skipped: manual review required for this OSS repository"`.

Reavaliação (nada mudou de head/base, então a cláusula de interrupção não se aplicou):

- É um check de **app externo de revisão**, não um gate de CI do repositório; dispara em
  `ready_for_review`, que é exatamente o evento que **não** re-dispara os workflows (delta de runs de
  Actions confirmado = 0 na Etapa A).
- `skipped` **não foi tratado como sucesso** (regra permanente desta cadeia de operações); também não é
  falha, e não há `required_status_checks` nem `rulesets` na `main` que o tornem bloqueante.
- Consequência registrada: os "12 checks técnicos" continuam 12/12 `success`; a 13ª linha é ruído de
  app de revisão e passa a ser esperada em qualquer PR que saia de Draft neste repositório.

Também registrado: `GET /pulls/50/merge` devolve **404** neste repo/autenticação, e
`GET /commits/{sha}/status` devolve `state=pending` porque não há commit statuses — só check-runs. Nenhum
dos dois é sinal de problema; o critério é `pulls/50.mergeable` + check-runs.

## B.2 Merge executado

```
PUT /repos/Jonatasbottaro/marcasalao-marketing/pulls/50/merge
    {"sha":"2337ef93906115c50adce9165f7a74b2670a38f7",
     "merge_method":"merge",
     "commit_message":"docs(I-006): consolidação documental da main e das PRs #41/#46/#47/#48/#49 (#50)"}
→ HTTP 200 {"merged": true, "sha": "279c23a4697247e9bcb64718fc2a8a3d320ea92d",
            "message": "Pull Request successfully merged"}
```

`merge_method: merge` (não squash, não rebase); `delete_branch` **omitido**; pino de SHA enviado — se a
ponta tivesse mudado, o GitHub teria recusado em vez de mesclar outro conteúdo.

## B.3 Validação do resultado

| Checagem | Esperado | Obtido | |
| --- | --- | --- | --- |
| `origin/main` (`ls-remote`) | sha da resposta | `279c23a4697247e9bcb64718fc2a8a3d320ea92d` | ✅ |
| Pais do novo commit | `3538cf8` + `2337ef9` | exatamente `['3538cf8…','2337ef9…']`, nesta ordem | ✅ |
| Árvore do commit | `7721937d520dc79376f225f03f94222aca1272ab` | igual (também conferido por `git rev-parse 279c23a4^{tree}` local) | ✅ |
| Árvore == árvore da ponta da PR | sim (base é ancestral estrita) | `7721937d…` == `2337ef9^{tree}` | ✅ |
| `git diff --name-status 3538cf8..279c23a4` | 3 caminhos | `M docs/README.md`, `A docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md`, `M docs/governanca/MAPA-DOCUMENTAL.md` | ✅ |
| Commit | — | subject `Merge pull request #50 from Jonatasbottaro/docs/i006-consolidacao`, autor Jonatasbottaro, 22:35:40Z, +1.299 / −0 | ✅ |
| Branch da PR | não apagada | `refs/heads/docs/i006-consolidacao` ainda em `2337ef9` | ✅ |
| PR #50 | closed por merge | `state=closed`, `merged_at=2026-12-03T22:35:40Z`, `merge_commit_sha=279c23a4`, corpo intacto (`sha 00f9ef5b`) | ✅ |
| PR #51 | intacta | `open` / `draft=true` / head `6f60874b88` / base `3538cf8` / 1 arquivo / +130 −0 / `body_sha fa9cd6b0` / `updated_at 20:33:14Z` | ✅ |
| Proteção da `main` | inalterada | `required_status_checks: None`, `rulesets: []` | ✅ |

**Conteúdo efetivo na `main`** (leitura via `git show 279c23a4:<arquivo>`, não só o diff): relatório com
**1.297 linhas / 102.659 bytes**, `## R.1`, `## R.6`, `## R.9` presentes e 6 ocorrências de
`JOB-PRESO-EM-RUNNING-I005`; `docs/README.md` (177 linhas) e `docs/governanca/MAPA-DOCUMENTAL.md`
(296 linhas) com **exatamente uma** linha cada referenciando o relatório — prova de que a reconciliação
por união-chave chegou à `main` sem duplicar nem perder entradas.

## B.4 CI pós-merge

O push em `279c23a4` criou **um** run, como previsto pelos filtros de caminho:

| Workflow | Rodou? | Motivo |
| --- | --- | --- |
| `local-render-validation.yml` (Validar render local de prova) | **sim**, run `47219002327`, 2 jobs `render real` | o filtro `push:` **inclui** `docs/**` |
| `platform-validation.yml` | não | filtro só `platform/**` + o próprio workflow |
| `studio-frontend-ci.yml` | não | filtro excludes `docs/**` |
| `hyperframes-validation.yml` | não | não tem gatilho `push` |
| `temporal-pilot-ci.yml`, `video-preview.yml` | não | filtros próprios, não tocados |

Estado em tempo real no momento da escrita: `ubuntu-latest · render real` e
`windows-latest · render real` **`in_progress`** — acompanhados por monitor próprio; `in_progress` **não**
é tratado como sucesso. Precedente medido para este mesmo par no head da PR: 54,7 e 61,8 min (ubuntu) e
61,5 e 65,7 min (windows), contra teto de `timeout-minutes: 120`.

### Fecho — 23:36:41Z de 03/12/2026

Run `47219002327`: `status=completed`, `conclusion=success`, `run_attempt=1`, criado às 22:35:44Z.

| Job | Estado | Duração |
| --- | --- | --- |
| `ubuntu-latest · render real` | **completed / success** | **55,0 min** (22:35 → 23:30) |
| `windows-latest · render real` | **completed / success** | **60,9 min** (22:35 → 23:36) |

`/commits/279c23a4/check-runs` = **2/2 success**, nenhum `skipped`, nenhum `failure`, nenhum
`queued`/`in_progress` remanescente. O pior caso (60,9 min) usa 51% do teto de 120 min. Log do monitor
preservado em `i013-etapaB-watch_main_ci.log` (transcrito da pasta de tarefas do aplicativo para dentro
de `<RAIZ>/.workspace/`, conforme a regra de raiz) e a resposta bruta dos jobs em
`i013-etapaB-jobs-main.json`.

Ao fechar, `ls-remote` reconfirmou `origin/main = 279c23a4…`, `docs/i006-consolidacao = 2337ef9…`
(branch ainda viva) e PR #51 `open` / `draft=true` / head `6f60874b88` / `updated_at 20:33:14Z` —
inalterada desde antes do merge.

## B.5 Restrições da autorização, uma a uma

| Restrição | Cumprimento |
| --- | --- |
| Executar **merge commit** (não squash/rebase) | `merge_method: "merge"`; os 7 commits da branch seguem no histórico da `main` |
| **SHA pinado** | `"sha": "2337ef9…" enviado no corpo do `PUT`; o GitHub teria recusado se a ponta fosse outra |
| **Sem apagar a branch** | `delete_branch` omitido; `ls-remote` reconfirmou `docs/i006-consolidacao = 2337ef9` depois do merge e ao fecho do CI |
| **Não criar commits nem alterar código** | nenhum commit local, nenhum push, nenhum arquivo de código/workflow alterado; o único objeto novo na `main` é o merge commit que o próprio GitHub compôs a partir de refs existentes |
| **Não modificar proteção da `main`** | `required_status_checks: None`, `rulesets: []` — lido antes e depois, inalterado |
| **Não executar deploy nem publicação** | nada publicado, nada agendado, nenhuma campanha tocada |
| **Não alterar nem remover worktrees de outras sessões** | **27 worktrees antes, 27 depois**; nenhuma criada, movida ou removida nesta etapa |
| **Não iniciar a promoção I-008…I-012** | continua apenas a proposta em `.workspace/logs/i013/PROPOSTA-PROMOCAO-RELATORIOS-I008-I012-2026-12-03.md` |
| **Validar 2 pais, árvore `7721937d` e CI pós-merge** | §B.3 (pais e árvore, conferidos por API e por `git rev-parse` local) e §B.4/fecho (CI 2/2 `success`) |
| Preservar a PR #51 | reconferida três vezes nesta etapa (preflight, pós-merge, fecho do CI): `open` / `draft=true` / head `6f60874b88` / `body_sha fa9cd6b0` / `updated_at 20:33:14Z` — imutável |

## B.6 Parecer da Etapa B

**GO — merge concluído e validado.** A PR #50 foi integrada à `main` por merge commit
`279c23a4697247e9bcb64718fc2a8a3d320ea92d` (pais `3538cf8` + `2337ef9`), com a árvore exatamente igual à
ponta reconciliada (`7721937d…`), diff restrito a 3 arquivos de documentação, branch preservada,
proteção intocada e CI pós-merge **2/2 success** em 55,0 e 60,9 min.

Ressalvas que sobrevivem ao merge, nenhuma delas sobre o conteúdo integrado:

1. **A intermitência do gate Astryx em Windows continua aberta.** Passou no attempt 2 do head `2337ef9`;
   a causa-raiz não foi resolvida e o fechamento exige alterar o teste (registrar a URL do recurso em
   `tools/tests/ci_studio_astryx_browser.py:245-255`) — autorização de código, não de reexecução.
2. **Duas referências vencidas** ao incidente `JOB-PRESO-EM-RUNNING-I005` seguem em
   `docs/contexto/PROXIMOS-PASSOS.md` e no relatório I-005 (fora do escopo das I-013/Etapas A e B).
3. **Nenhum gate cobre os índices documentais** (`docs/README.md`, `MAPA-DOCUMENTAL.md`); a integridade
   verificada aqui é leitura direta do commit, não teste de CI.
4. **Required checks continuam inativos** (`rulesets: []`, `required_status_checks: None`) — proposta da
   §Q.6 sem efeito.
5. **Promoção I-008…I-012** segue apenas proposta, não iniciada.

## B.7 Próximas decisões (não autorizadas por esta etapa)

- Destino da branch `docs/i006-consolidacao` (intacta em `2337ef9`) — apagar ou manter como trilha.
- Retomada da **PR #51** (roadmap Reanimate), agora com base desatualizada em relação à `main`
  (`3538cf8` → `279c23a4`): re-target/fast-forward por decisão do titular, sem força.
- Atualização do checkout principal desta estação (`7f1c7ff`, atrás da `main`) — `git pull --ff-only` é
  operação de estação, não foi executado porque a área tem alterações de outras sessões.
- Autorização de código para o diagnóstico do flake Astryx (item 1).

## Handoff de armazenamento (AGENTS.md)

- **Raiz usada:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
  (`git rev-parse --show-toplevel` nesta estação).
- **Diretórios auxiliares criados nesta etapa:** `.workspace/tmp/i013b/` (script do monitor) e os
  registros acrescidos em `.workspace/logs/i013/` — todos sob a raiz acima.
- **Arquivos permanentes adicionados ao Git:** nenhum por esta etapa. O merge trouxe exatamente os 3
  documentos já publicados na PR #50 (`docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md`,
  `docs/README.md`, `docs/governanca/MAPA-DOCUMENTAL.md`) para a `main`.
- **Mantidos somente em `.workspace/`** (não versionados, por estação): este relatório, o da Etapa A, o
  da I-013, a proposta de promoção I-008…I-012, logs de jobs, snapshots de check-runs e as quatro
  versões do corpo da PR.
- **Worktrees:** nenhuma criada, movida ou removida — **27 antes, 27 depois**. Nenhuma área de outra
  sessão foi tocada.
- **Ferramentas portáteis:** apenas git e python já presentes; nada baixado ou instalado.
- **Git:** `git fetch origin` (só refs de acompanhamento); **nenhum** `pull`, `push`, `reset`, `stash`,
  `clean` ou force; nenhuma alteração de working tree no checkout principal, que mantém
  ` M tools/render_local.py` e os 7 itens não rastreados de outras sessões.
- **Rede:** chamadas à API do GitHub (leitura + o único `PUT` de merge) e ao endpoint de logs de Actions;
  nenhum serviço pago.

**Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.**


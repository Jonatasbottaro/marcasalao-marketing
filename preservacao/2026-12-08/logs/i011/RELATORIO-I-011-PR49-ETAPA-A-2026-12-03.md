# I-011 · PR #49 — Etapa A: preparação controlada (re-target + Ready for Review)

**Operação:** I-011 / sub-operação **I-049A** · **estação:** Windows 11 (26200), Qoder Desktop
**Raiz (`<RAIZ>`):** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
**Execução:** 2026-12-03 — escritas às 13:08:08Z e 13:08:16Z, verificações pós-escrita até 13:11:38Z
**Base documental:** [RELATORIO-I-011-PR47-FECHAMENTO-2026-12-03.md](RELATORIO-I-011-PR47-FECHAMENTO-2026-12-03.md) §R.8 (parecer de preparação) e §R.8.5 (checklist)
**Autorização:** mensagem *"IDE 1 — Preparação controlada da PR #49 (Etapa A)"*, 12 ações autorizadas, 5 restrições.

---

## S.0 Escopo autorizado e escopo efetivamente executado

| Autorização | O que permitia | Executado |
| --- | --- | --- |
| 1 | reconfirmar HEAD `fc98bb8fe8c2a508cc18c607b4bd101250936171` | ✅ §S.1 |
| 2 | reconfirmar que `main` contém o merge da #47 | ✅ §S.1 |
| 3 | confirmar aberta, Draft, checks técnicos aprovados | ✅ §S.1 |
| 4 | revalidar ancestralidade, diff incremental, simulação de merge | ✅ §S.2 |
| 5 | **alterar exclusivamente a base para `main`** | ✅ escrita 1 (`PATCH` base) |
| 6 | **retirar do Draft** | ✅ escrita 2 (`markPullRequestReadyForReview`) |
| 7 | não alterar HEAD, commits, assets, projeto HF, allowlist, contratos | ✅ §S.4 (prova por imutabilidade) |
| 8 | sem rebase, squash, force-push ou alteração de código | ✅ §S.4 |
| 9 | após re-target: diff de 28 arquivos e árvore sem conflitos | ✅ §S.5 |
| 10 | reconfirmar checks e exigências de aprovação/proteção | ✅ §S.6 |
| 11 | preservar `codex/ns001-hf-v11-visual-refinement` | ✅ §S.5 |
| 12 | registrar ações + parecer GO / GO COM RESSALVAS / NO-GO | ✅ §S.8, §S.9 |

**Total de chamadas de escrita em serviços compartilhados: 2** (1 REST + 1 GraphQL).
Nenhum merge, nenhum push, nenhum commit, nenhuma alteração de arquivo versionado, nenhum deploy,
nenhuma publicação ou agendamento de campanha, nenhum refinamento visual, nenhuma HF v1.2.

---

## S.1 Pré-condições 1–3 (13:07:53Z → 13:08:08Z, leitura)

```
git ls-remote origin
  68761d8b41784f0e4968ccb561c97d82f280cfc7  refs/heads/codex/hf006-hyperframes-production-consolidation
  fc98bb8fe8c2a508cc18c607b4bd101250936171  refs/heads/codex/ns001-hf-v11-visual-refinement
  40577294164ce15367227170c9726ab6902eea93  refs/heads/main
git merge-base --is-ancestor 4057729416… origin/main  →  SIM
```

| # | Asserção | Valor observado | Veredito |
| --- | --- | --- | --- |
| 1 | head da #49 | `fc98bb8fe8c2a508cc18c607b4bd101250936171` (REST e `ls-remote` concordam) | ✅ pin exato |
| 2 | `origin/main` | `40577294164ce15367227170c9726ab6902eea93` — é o próprio merge commit da #47 | ✅ |
| 3 | `state` / `draft` / `merged_at` | `open` / `draft true` / `null` | ✅ |
| 3 | base antes da escrita | `codex/hf006-hyperframes-production-consolidation @ 68761d8b4` | ✅ |
| 3 | `mergeable` | `true` / `clean` | ✅ |
| 3 | check-runs no head | 6 runs, todos `completed` + `success` | ✅ |
| 3 | commits / arquivos | 12 / 28 | ✅ |
| 3 | `updated_at` | `2026-12-03T10:27:25Z` — anterior a esta operação, isto é, a PR estava intacta desde o parecer de §R.8 | ✅ |

Título: *feat(ns001): HF v1.1 — refinamento visual nativo (hierarquia, evidência, endcard)*.
Sem labels, sem reviewers solicitados, 0 revisões formais, 1 comentário (CodeRabbit, 02/12).

---

## S.2 Pré-condição 4 — ancestralidade, diff incremental e simulação de merge

```
git merge-base origin/main fc98bb8fe                     → 68761d8b41784f0e4968ccb561c97d82f280cfc7
git merge-base 68761d8b4  fc98bb8fe  (base atual)        → 68761d8b41784f0e4968ccb561c97d82f280cfc7
git diff --shortstat origin/main...fc98bb8fe             → 28 files changed, 1336 insertions(+), 1 deletion(-)
git merge-tree --write-tree origin/main fc98bb8fe        → rc=0, 1 linha, 8086de8c9542b54ccdbe06f43a0654a72c3ba69c
git rev-parse fc98bb8fe^{tree}                           → e2e0eea3329db6e93e1c5bceaa59089c32f76448
```

**O ponto decisivo:** os dois merge-bases são **idênticos** (`68761d8b4`). Como a base antiga é
ancestral da `main`, mudar a base para `main` não acrescenta nem remove nenhum commit do diff
3-dot — o re-target é **pura metadado**, exatamente como previsto em §R.8.1. A saída de
`git merge-tree` tem **uma única linha** (a árvore), ou seja, **zero blocos de conflito**
registrados pelo merge ortogonal.

Evidências: `i049A-diff49-main.txt`, `i049A-files49.txt`, `.workspace/tmp/i049A/merge-tree.out`,
`.workspace/tmp/i049A/merge-tree-pos.out`.

### Composição do diff (28 arquivos)

| Grupo | Qtd | Natureza |
| --- | --- | --- |
| `renderers/hyperframes/compositions/marca-salao/ns001-hf-v11/**` | 22 | **100% aditivo** (composições 4 cenas + sidecars `.motion.json`, assets de evidência, `provenance.json`, vendor Arimo/GSAP, `narration-pt-br.txt`) |
| `docs/homologacao/n004/NS001-HF-V11-*.md` | 2 | novos (relatório de revisão visual + registro da Draft PR) |
| `tools/produce/examples/marca-salao-ns-001-hf-v11.video-request.json` | 1 | novo |
| `tenants/marca-salao/guardrails.json` | 1 | **modificado**: allowlist 3 → 4 hashes |
| `tools/tests/test_tenant_contracts.py` | 1 | **modificado**: pino do teste atualizado no mesmo branch (`32e7614`) |
| `.gitattributes` | 1 | **modificado**: regra `-text` para o vendor da v11 |

Nenhum arquivo de `ns001-hf-v1`, nenhum código de `tools/` além do pino de teste, nenhum
`renderers/**` fora do diretório da v11.

---

## S.3 Escritas executadas

### Escrita 1 — re-target (autorização 5)

Gate imediatamente antes, 13:08:08Z (leitura fresca):
`state=open draft=True base=codex/hf006-…consolidation head=fc98bb8fe merged_at=None mergeable=True/clean → gate=ALLOW`

```
PATCH /repos/Jonatasbottaro/marcasalao-marketing/pulls/49
      {"base":"main"}
→ HTTP 200, 13:08:08Z (carimbo local do eco: 13:08:09Z)
  result: base=main  head=fc98bb8fe  draft=True  state=open  updated=2026-12-03T13:08:08Z
```

### Escrita 2 — sair de Draft (autorização 6)

Gate imediatamente antes, 13:08:16Z: `base=main` **já consolidado**, head inalterado, `open`,
`mergeable True/clean` → `gate=ALLOW`

```
POST /graphql  markPullRequestReadyForReview(pullRequestId: PR_kwDOU4Bepc8AAAABTrgyTw)
→ HTTP 200, 13:08:16Z
  {"data":{"markPullRequestReadyForReview":{"pullRequest":{"isDraft":false}}}}
```

Ordem respeitada (5 antes de 6), uma chamada por ação, sem repetição.

---

## S.4 Autorizações 7 e 8 — prova de não-escalada

| Item | Como foi provado | Resultado |
| --- | --- | --- |
| HEAD imutável | `ls-remote` antes e depois: `fc98bb8fe…` nas duas leituras | ✅ |
| Commits imutáveis | REST `commits = 12` antes e depois; `git log 68761d8b4..fc98bb8fe` listou os mesmos 12 | ✅ |
| Árvore do head | `fc98bb8fe^{tree} = e2e0eea3329…` (conteúdo idêntico, nenhum commit novo) | ✅ |
| Allowlist | `git show fc98bb8fe:tenants/marca-salao/guardrails.json` → 4 hashes, os 3 anteriores **na mesma ordem** + `58e3930171ed…` (já era o conteúdo do branch, não desta operação) | ✅ |
| Contratos | `test_tenant_contracts.py:180` pino `58e3930171ed…` presente no **branch**, compatível com a allowlist do próprio branch | ✅ |
| Projeto HyperFrames | diff toca apenas `…/ns001-hf-v11/**` (aditivo) | ✅ |
| Assets | 22 arquivos novos sob `ns001-hf-v11/`; nenhum asset existente modificado ou removido | ✅ |
| rebase / squash / force-push | nenhuma chamada `git push`, `git rebase`, `git reset`, `git filter-*`; as 2 escritas foram REST/GraphQL de metadados da PR | ✅ |
| Alteração de código | `git -C "$R" status --short` inalterado; `M tools/render_local.py` (de outra sessão) e todos os não-rastreados preservados | ✅ |

---

## S.5 Autorizações 9 e 11 — estado pós-escrita (13:08:23Z)

```
PR #49: state=open | draft=False | merged_at=None
        base = main @ 405772941
        head = Jonatasbottaro:codex/ns001-hf-v11-visual-refinement @ fc98bb8fe
        mergeable = true / clean        (REST)
        mergeStateStatus = CLEAN        (GraphQL)
        commits = 12 | changed_files = 28 | +1336 | -1
        reviewDecision = None | requested_reviewers = []
```

| Verificação | Antes | Depois | Conclusão |
| --- | --- | --- | --- |
| diff (arquivos) | 28 | **28** | escopo preservado (aut. 9) |
| diff (linhas) | +1336 / −1 | **+1336 / −1** | nada absorvido da #47 |
| simulação de merge | `8086de8c9542b54ccdbe06f43a0654a72c3ba69c`, 0 conflitos | **mesmo SHA de árvore**, 0 conflitos | árvore permanece limpa (aut. 9) |
| `codex/ns001-hf-v11-visual-refinement` | `fc98bb8fe` | **`fc98bb8fe`** | preservada (aut. 11) |
| `codex/hf006-hyperframes-production-consolidation` | `68761d8b4` | `68761d8b4` | intacta |
| `main` | `405772941` | **`405772941`** | nenhum merge executado |
| #41 | head `108a1146d`, `updated 02/12 18:26:16Z` | idêntico, `mergeable false/dirty` | **inalterada** |
| #50 | head `c8d56105f`, `updated 03/12 00:08:16Z` | idêntico, `mergeable true/clean` | **inalterada** |

O `mergeable false/dirty` da #41 é pré-existente (registrado em I-008 §3 e I-011) e **anterior** a
esta operação; o `updated_at` prova que nada nela foi tocado.

---

## S.6 Autorização 10 — checks e exigências de aprovação/proteção

### Check-runs sobre `fc98bb8fe` (7 no total)

| Check | status | conclusion | concluído em |
| --- | --- | --- | --- |
| ubuntu-latest · HyperFrames 0.9.103 | completed | **success** | 03/12 02:11:11Z |
| windows-latest · HyperFrames 0.9.103 | completed | **success** | 03/12 02:16:52Z |
| ubuntu-latest · render real | completed | **success** | 03/12 02:48:26Z |
| ubuntu-latest · render real | completed | **success** | 03/12 03:09:52Z |
| windows-latest · render real | completed | **success** | 03/12 03:05:58Z |
| windows-latest · render real | completed | **success** | 03/12 03:18:39Z |
| CodeRabbit | completed | **skipped** | 03/12 13:08:21Z |

**Leitura honesta:** 6/6 checks técnicos `success`. O sétimo run é o bot CodeRabbit em
**`skipped`** — disparado pelo evento de mudança de base, mas **não executado**. Nos termos da
regra permanente desta operação, `skipped` **não** é sucesso: registro como pendência de revisão
automática externa, não como gate técnico (o repo não exige CodeRabbit; ver abaixo).

Executions de Actions associadas ao head (`/actions/runs?head_sha=…`): 3 runs, todos
`completed/success`, criados entre 02:08:10Z e 02:08:14Z — **nenhum run novo foi disparado**
pelo re-target nem pelo un-Draft. `Validar motor HyperFrames` continua não rodando em
`pull_request` com base alterada; é comportamento do gatilho do workflow, não regressão.

### Exigências efetivas

| Fonte | Campo | Valor |
| --- | --- | --- |
| `branches/main/protection` | `required_status_checks` | **null** |
| | `required_pull_request_reviews` | **null** |
| | `enforce_admins` | true |
| `/rulesets` | lista | **vazia** (0 regras) |
| GraphQL | `reviewDecision` | `None` |
| REST | `requested_reviewers` | `[]` |
| repo | `delete_branch_on_merge` | **false** |
| repo | `allow_merge_commit` / `squash` / `rebase` | true / true / true |
| repo | `allow_auto_merge` | false |
| `/commits/fc98bb8fe/status` | `state` | `pending` com **0 contexts** |

O último ponto merece explicação para não virar falso bloqueio: o endpoint **legado** de commit
status devolve `pending` quando **nenhum** status legado foi publicado — `statuses` é lista vazia.
Não há gate legado pendente; os gates deste repo são check-runs (Checks), e estes estão 6/6
`success`. Ainda assim registro o fato em vez de silenciá-lo.

**Consequência:** nem proteção nem ruleset exigem aprovação ou check para mesclar a #49. O
bloqueio restante é **político** (decisão do titular), não técnico.

---

## S.7 Conteúdo: o que os gates **não** provam

- `hyperframes.nativeProjectScope = "internal-draft"` **no head da #49** — a HF v1.1 entra na
  allowlist com o mesmo escopo rascunho-interno da v1. Gate verde não promove conteúdo a aprovado.
- `audioPolicy` do tenant no head: `allowAudioTrack=false`, `requireExternalNarration=true`,
  `requireSrt=false`, `ffmpegFlag="-an"` → **VIDEO CLEAN preservado**, e o diff contra a `main`
  não toca nesse bloco (aut. 7 cumprida quanto a contratos).
- `.gitattributes` adiciona `-text` para `…/ns001-hf-v11/vendor/*.js` — mitigação ACH-01
  estendida à composição nova (mesma regra da v1).
- O commit `c583763` do branch registra aprovação do titular da v1.1 **com a cena 3 adiada para
  uma futura v1.2**. Esta operação **não** criou v1.2 e não avaliou esse conteúdo; a ressalva de
  escopo pertence ao titular.

---

## S.8 Parecer final

> ## **PR #49: GO COM RESSALVAS para a Etapa B (merge commit com pin do HEAD).**

**Fundamentos do GO:**
1. Re-target consumado e **verificado como metadado puro**: merge-base antigo e novo idênticos
   (`68761d8b4`), diff imutável em 28 arquivos / +1336 / −1, árvore de merge `8086de8c954…` sem
   conflito, `mergeable clean` e `mergeStateStatus CLEAN` **depois** da mudança.
2. HEAD pinado `fc98bb8fe8c2a508cc18c607b4bd101250936171` inalterado, 12 commits, árvore
   `e2e0eea3329…`; nada foi rebased, esmagado ou empurrado.
3. 6/6 check-runs técnicos `success` no head exato, cobrindo HyperFrames (2 OS) e render real
   (4 jobs) na versão 0.9.103.
4. Diff inteiramente aditivo para o produto: 22 arquivos sob `ns001-hf-v11/`, 2 docs, 1 exemplo;
   as 3 modificações são allowlist aditiva (3→4), pino de teste coerente no mesmo branch e
   `-text` para o vendor novo. `ns001-hf-v1` intocada.
5. VIDEO CLEAN (`audioPolicy`) e `nativeProjectScope` inalterados; sem conflito com a `main` pós-#47.

**Ressalvas (todas explícitas, nenhuma escondida):**

| # | Ressalva | Peso |
| --- | --- | --- |
| RS-1 | **Nenhuma banda local foi reexecutada contra a árvore integrada `8086de8c954…` nesta Etapa A** — a autorização limitava-se às 12 ações listadas. A evidência de fusão é CI + análise estática, não execução nesta estação. Recomendado: rodar a banda crítica da #47 (segurança 18, `--fast`, trio I-22, contratos, Video Studio) **no commit de merge real** da Etapa B, como em §R.7. | **Médio** — é a diferença material para a Etapa B da #47, que teve banda completa |
| RS-2 | CodeRabbit em `skipped` (não-executado) após o re-target. Não é gate exigido, mas é revisão automática ausente. | Baixo |
| RS-3 | `required_status_checks = null` e `rulesets = []`: nada impede tecnicamente um merge sem revisão. A segurança do processo é a autorização escrita do titular, não o GitHub. | Baixo (governança) |
| RS-4 | HF v1.1 permanece `internal-draft`; cena 3 adiada para v1.2. Integrar código ≠ homologar publicação de conteúdo. | Contextual |
| RS-5 | 0 revisões formais e `reviewDecision = None` — aceitável neste repo, mas significa que a aprovação é a desta autorização. | Contextual |
| RS-6 | O endpoint legado de status reporta `pending` com 0 contexts (artefato de API, não gate). | Nulo |

**Não é NO-GO** em nenhum critério: SHA, base, diff, ancestralidade, conflitos e CI convergem com
o parecer aprovado em §R.8. Nenhuma divergência relevante foi encontrada; as escritas ocorreram
porque as precondições se mantiveram.

---

## S.9 Autorização exata necessária para a Etapa B

Para integrar a PR #49 por **merge commit** com pin do HEAD, a autorização deve ser nominalmente:

```
PUT /repos/Jonatasbottaro/marcasalao-marketing/pulls/49/merge
{
  "sha": "fc98bb8fe8c2a508cc18c607b4bd101250936171",
  "merge_method": "merge"
}
```

Condições que devem constar da autorização (espelhando as da #47, que funcionaram):

1. Reconfirmar imediatamente antes: #49 `open`, **Ready for Review**, base `main`,
   `mergeable true/clean`, 6/6 check-runs técnicos `success` no head exato.
2. Pin do HEAD completo `fc98bb8fe8c2a508cc18c607b4bd101250936171`.
3. Exclusivamente `merge_method: merge` (2 pais); **sem** squash nem rebase.
4. Respeitar as exigências efetivas do GitHub (nenhuma aprovação/check obrigatório; não ativar
   required checks por conta própria).
5. **Preservar** `codex/ns001-hf-v11-visual-refinement` e `codex/hf006-hyperframes-production-consolidation`
   (`delete_branch_on_merge` já é `false`; ainda assim exigir preservação explícita).
6. Não tocar nas PRs #41 / #50, não modificar arquivos/branches/worktrees de outra sessão.
7. Registrar o SHA resultante e **executar a banda crítica da nova `main`** no commit de merge real
   — segurança + allowlist G7, `--fast`, trio I-22, contratos da #46/#47, Video Studio — sanando
   a RS-1.
8. Verificar workflows pós-merge e registrar separadamente qualquer check pendente (`skipped` não
   é sucesso).
9. Interromper se alguma precondição divergir deste parecer.
10. Autorizações distintas: merge de #41/#50, deploy, publicação ou agendamento de campanhas,
    criação de HF v1.2, e ativação de required checks **não** estão implícitos.

---

## S.10 Registro de estação, preservação e desvios

**Preservação**

| Item | Estado |
| --- | --- |
| `git status --short` do checkout principal | `## main...origin/main [behind 188]`, `M tools/render_local.py` (de outra sessão, preservado), não-rastreados `.qoder/`, `02-reels-shorts/…/editorial-v2/`, `04-legendas/ns001_roteiro_001_v2*` e `skills-lock.json` preservados — **inalterado por esta operação**. `skills-lock.json` apareceu no status da estação sem ser criado por nenhum comando desta Etapa (todas as gravações locais foram sob `.workspace/logs/i011/` e `.workspace/tmp/i049A/`) |
| HEAD local do checkout principal | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` (não movido) |
| Worktrees | 26 registradas; **nenhuma criada, movida ou removida** nesta Etapa A; `i011-s47` segue em `405772941` |
| `git fetch origin --prune` | executado uma vez (só ref tracking remoto) |
| Commits / push locais | **zero** |
| Processos vivos | 0 python, 0 ffmpeg ao final |

**Arquivos criados:** 24 evidências `i049A-*` em `<RAIZ>/.workspace/logs/i011/` (JSONs de API,
diff, file list, log da execução do script, payloads de escrita) + `i049A-write.sh` +
`<RAIZ>/.workspace/tmp/i049A/` (`merge-tree.out`, `merge-tree-pos.out`, `guardrails-head.json`).
Nenhum deles adicionado ao Git — permanecem somente em `.workspace/`.

**Desvios auto-detecados e tratados**

1. **Redirecionamento para `/tmp`**: na primeira medição do `merge-tree`, enviei a saída para
   `/tmp/mt.out`, o que viola a regra de confinamento à raiz. Removi o arquivo imediatamente
   (`ls /tmp/mt.out` → inexistente) e refiz a execução para
   `<RAIZ>/.workspace/tmp/i049A/merge-tree.out`. Conteúdo transitório de comando, não ativo do
   projeto, mas declarado.
2. **Bug de nome de arquivo no gate** (`$2` em vez de `$STEP`): abortou **antes de qualquer
   escrita** com exit 7 e nenhum efeito colateral remoto; corrigido e reexecutado.
3. **Três sondas de leitura malformadas**: `pulls/49`→`/merge-status/…` (endpoint inexistente, já
   conhecido), `Ref.oid` / `AutoMergeRequest.enabledTitle` no GraphQL (campos que não existem) e
   um `python -c` com caminho misto. Todas leituras; nenhuma escrita; refeitas corretamente.

**Handoff:** raiz usada `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`; diretórios
auxiliares criados `.workspace/logs/i011/` (já existente) e `.workspace/tmp/i049A/`, ambos sob
essa raiz; **nenhum arquivo permanente adicionado ao Git**; evidências mantidas somente em
`.workspace/`; nenhuma worktree criada ou removida; nenhuma ferramenta portátil baixada; temporários
de `/tmp` removidos, o restante preservado como evidência da auditoria.
**Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`** — exceto o `/tmp/mt.out` declarado no
item 1 acima, já removido.

**[F] [N]**

# RELATÓRIO I-013 — Reconciliação e preparação da PR #50

**Data:** 03/12/2026 · **Estação:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
**Escopo autorizado:** reconciliar, atualizar e validar a PR #50 (Consolidação Documental I-006).
**Explícito na autorização:** "Não autorizo seu merge nesta etapa."
**Complemento autorizado às 21:47Z:** uma única tentativa de reexecução dos jobs com falha do workflow
Astryx no head `2337ef9`, com preservação prévia de logs, sem alterar código/workflow e sem mascarar
erros (resultados no §7).
**Parecer desta operação:** §9 abaixo.

---

## 1. HEAD inicial e HEAD final

| Momento | Ref | SHA |
| --- | --- | --- |
| Ponta publicada da branch ao abrir a operação | `origin/docs/i006-consolidacao` | `c8d56105fa56186b917fa1d80e97fb9e17f5ba35` |
| Ponta local da mesma branch, na worktree de outra sessão (não publicada) | `refs/heads/docs/i006-consolidacao` | `b026efdadbc90a955a53145af3145948b9dedb27` |
| Base contra a qual se reconciliou | `origin/main` | `3538cf80303e4333f7e5b4a8812b244fc6eca5e1` |
| HEAD final (publicado) | `origin/docs/i006-consolidacao` | `2337ef93906115c50adce9165f7a74b2670a38f7` |

**Bloqueio encontrado no preflight e como foi tratado:** a ponta remota da PR **não continha** o
fechamento da §Q — esse trabalho existia só como commit local `b026efd`, na worktree
`.workspace/worktrees/i006-docs` de outra sessão. Reconciliar sobre `c8d5610` descartaria esse
fechamento; publicá-lo era ato de outra sessão. A decisão foi levada ao titular, que escolheu
**"Basear em `b026efd`"**. Para não tocar a área de trabalho alheia, a I-013 criou a branch própria
`docs/i013-pr50-reconcile` apontando em `b026efd` e publicou por
`git push origin docs/i013-pr50-reconcile:refs/heads/docs/i006-consolidacao`.

## 2. Arquivos reconciliados / alterados

Diff final `origin/main...2337ef9` = **3 arquivos, +1.299 / −0**:

| Arquivo | Situação |
| --- | --- |
| `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` | novo, 1.297 linhas — ganhou §R (R.1…R.9) e notas aditivas em §L.2, §N, §O, §E2, §Q.3, §Q.4, §Q.7 |
| `docs/README.md` | conflito resolvido; +1 linha de índice vs `main` |
| `docs/governanca/MAPA-DOCUMENTAL.md` | conflito resolvido; +1 linha de mapa vs `main` |

Nenhum outro caminho do repositório foi tocado. Nenhum arquivo de código, schema, workflow, mídia ou
configuração entrou na branch.

## 3. Conflitos encontrados e solução

O preflight previu os conflitos com `git merge-tree` (`<RAIZ>/.workspace/tmp/i013/merge-tree.txt`):
exatamente dois, ambos de conteúdo, ambos em blocos de índice de tabela.

| Arquivo | ours (branch) | theirs (`main`) | Decisão |
| --- | --- | --- | --- |
| `docs/README.md` | 2 linhas no bloco | 8 linhas no bloco | 1 linha exclusiva da branch preservada ("Consolidação técnica e preparação da v1 (I-006)"); 1 linha duplicada ("Job preso em `running` (I-005)") **descartada do lado ours**, ficando a redação canônica da `main` |
| `docs/governanca/MAPA-DOCUMENTAL.md` | 2 linhas no bloco | 8 linhas no bloco | idem: mantida a linha exclusiva `RELATORIO-I-006-…`; descartada a duplicata `JOB-PRESO-EM-RUNNING-I005-…` |

**Método:** união por chave na primeira célula de cada linha (`resolve_conflicts.py`), aplicada sobre
os blocos de conflito — não `--ours`, não `--theirs`. A linha do I-005 ficou uma única vez, com a
redação da `main` por ser mais explícita ("criado na base `a89604c`, integrado pela PR #48, merge
`823d751` de 02/12/2026").

**Prova de perda zero** (`verify_union.py`, compara os conjuntos de chaves dos dois blobs-pai com o
arquivo de trabalho):

| Arquivo | linhas de tabela ours | theirs | resultado | ausentes vs `main` | ausentes vs branch |
| --- | --- | --- | --- | --- | --- |
| `docs/README.md` | 48 | 54 | **55** = 54 + 1 exclusiva | nenhum | nenhum |
| `docs/governanca/MAPA-DOCUMENTAL.md` | 110 | 116 | **117** = 116 + 1 exclusiva | nenhum | nenhum |

## 4. Atualização do relatório I-006 (§3 da autorização)

A §R separa, sem apagar medição histórica:

- **R.1** guia de leitura do documento (o que é snapshot de 02/12 e o que é vigência);
- **R.2** cadeia de integrações efetivamente concluídas em 03/12 (#40/#48/#46/#47/#49/#41) com o SHA
  de cada merge;
- **R.3** estado atual da `main`: 8/8 check-runs do push `3538cf8` em success, plataformas e
  durações medidas, releitura da proteção inalterada, teto de render 120 min com piso declarado de
  90, banda `--fast` oficial 513/511/0/0/2 e bloco crítico 201/0/0/1;
- **R.4** matriz de superação: quais afirmações do corpo foram substituídas por quê;
- **R.5** censo das 11 PRs abertas;
- **R.6** inventário de relatórios/evidências que vivem só em `.workspace/`;
- **R.7** auditoria das referências ao incidente `JOB-PRESO-EM-RUNNING-I005`;
- **R.8** registro desta reconciliação;
- **R.9** pendências fora da operação.

Referência ao incidente (§3 pedia verificação específica): **cinco** fontes citam o caso; três estão
corretas e **duas continuam vencidas** — `docs/contexto/PROXIMOS-PASSOS.md` (ainda instrui "aguardar
autorização para integrar a PR Draft da I-005", ato concluído pela #48 em 02/12 23:01:18Z) e o
relatório I-005 versionado (cabeçalho e linha de CI). Nenhuma das duas foi editada aqui: pertencem a
outras operações e ampliariam o diff da #50 para fora do escopo. Registradas em R.9.

## 5. Proposta de promoção dos relatórios I-008…I-012 (§4)

Elaborada, **não executada**: `<RAIZ>/.workspace/logs/i013/PROPOSTA-PROMOCAO-RELATORIOS-I008-I012-2026-12-03.md`.

| Dado | Valor |
| --- | --- |
| Candidatos | 10 relatórios (I-008×1, I-009×1, I-010×1, I-011×5, I-012×2) |
| Volume | 397.558 bytes / 4.851 linhas (≈ 388 KiB) |
| Evidência de apoio não-promovível | 473 arquivos em `i008`…`i012-posmerge` (JSON, logs, árvores resolvidas) |
| Índice atual | `docs/auditorias/` tem 16 arquivos; **zero** linhas em `docs/README.md` ou `MAPA-DOCUMENTAL.md` citam I-008…I-013 |
| Gate automatizado | inexistente (nenhum dos 58 módulos de `tools/tests/` referencia os índices) |
| Riscos mapeados | duplicação com §R do I-006, volume de diff, obsolescência sem cabeçalho de época, âncora em `.workspace/`, ampliação do escopo da #50, reincidência de conflito nos dois tabelões |
| Opções postadas | A não promover · B promover 2 documentos de decisão · C promover os 10 em PR própria · **D (recomendada) um documento-consolidação do ciclo 03/12** com resumo + link, conforme `DOCUMENTACAO.md` §5 |

## 6. Validação (§5 da autorização)

Medidas na ponta final `2337ef9`, na worktree isolada:

| Checagem | Resultado |
| --- | --- |
| Integridade Git (`git fsck --connectivity-only`) | **sem erros**; 83 objetos pendurados pré-existentes (churn normal de 28 worktrees) |
| Ancestralidade / histórico não reescrito | `b026efd` e `3538cf8` ambos ancestrais de `HEAD`; `f6f76a1` com exatamente dois pais (`b026efd`, `3538cf8`); `c8d5610` ancestral de `HEAD` |
| Marcadores de conflito em todo o tree rastreado | **0** ocorrências de `<<<<<<<`/`>>>>>>>` |
| Links relativos em `docs/` | 130 arquivos `.md`, 995 links, **906 links locais verificados, 0 quebrados** |
| `git diff --check origin/main...HEAD` | **limpo** (exit 0, saída vazia) |
| `git diff --check b026efd HEAD` | sinaliza apenas `renderers/hyperframes/.../vendor/gsap.min.js` (minificado que chegou pela `main`); **zero** avisos nos três arquivos desta PR |
| `test_ci_workflows` + `test_run_tests` (executados em `3afeaa4`) | **51 testes, 0 falhas, 0 erros, 0 skips**, 3,4 s |
| `test_workspace_doctor` + `test_workspace_doctor_repair` + `test_release_audit` + `test_tenant_contracts` | **89 testes, 0 falhas, 0 erros, 1 skip** (103 s) |
| Revalidação após o último commit | `diff --check` limpo, varredura de glifos CJK/cirílico/mojibake/tab/ASCII-arrow **limpa**, 104 links locais dos 3 arquivos alterados **todos válidos** |

Justificativa dos testes extras: `test_workspace_doctor{,_repair}` auditam a estrutura `.workspace/`
que esta operação criou (worktree/tmp/logs); `test_release_audit` é o gate de governança de
evidências; `test_tenant_contracts` é o **único** módulo que lê algo sob `docs/`
(`docs/fixtures/fixture-editorial-marca-salao.json`, linha 91) e pinna 4 hashes nativos HyperFrames —
rodado para provar que a edição documental não toca contrato nenhum.

Skip único, registrado como skip (não como sucesso): `_ffprobe_metadata encontra o ffprobe real pela
descoberta efetiva` — `skipped 'ffprobe nao disponivel no PATH nem na copia portatil'`. Causa de
estação: `ffprobe` fora do PATH e a cópia portável em `<RAIZ>/.workspace/tools/ffmpeg` não alcançada
a partir da worktree. Teste de descoberta de mídia, sem relação com documentação.

**Não executado, deliberadamente:** nenhuma renderização completa local e nenhuma banda `--fast`/
`--render` nova. A autorização diz "Não repetir renderizações completas desnecessariamente"; o diff é
3 arquivos de markdown, nenhum consumido por código, e os gates acima cobrem contrato, partição de
suíte e governança. O CI da PR cobre render real por caminhos (item 7).

## 7. Situação final do CI

Medições sobre o head `2337ef9`: **21:16Z** (primeira leitura, `check-runs-2337ef9-2116Z.json`),
**21:53Z** (após o re-run autorizado, `check-runs-2337ef9-2153Z.json`), ambas em
`.workspace/tmp/i013/`. Estado às 21:53Z: **8 de 12 concluídos com success, 0 falhas, 4 em
andamento** — `in_progress` não é tratado como sucesso:

| Gate | Plataforma | 21:16Z | 21:53Z | Duração |
| --- | --- | --- | --- | --- |
| Node 22 | ubuntu / windows | success / success | **success** / **success** | 0,5 / 0,9 min |
| Node 24 | ubuntu / windows | success / success | **success** / **success** | 0,6 / 1,4 min |
| HyperFrames 0.9.103 | ubuntu / windows | success / success | **success** / **success** | 2,4 / 9,2 min |
| Astryx Studio Frontend | ubuntu | success | **success** | 2,5 min |
| Astryx Studio Frontend | windows | **failure** (attempt 1) | **success** (attempt 2) | 5,7 → 4,5 min |
| render real (2 jobs por SO) | ubuntu / windows | `in_progress` | `in_progress` | — |

**Contexto do disparo:** o push carregou um merge commit, então os filtros `paths` dos workflows
casaram também contra arquivos trazidos da `main`. Por isso `studio-frontend-ci.yml` — que **exclui**
`docs/**` no filtro — rodou mesmo com diff de três markdown. `local-render-validation.yml` (`render
real`) **inclui** `docs/**` nas duas bases, e é o gate que cobre efetivamente esta PR.

### Falha `windows-latest · Astryx Studio Frontend` — causa investigada

Sinal extraído do log do job 144596829841 (`.workspace/tmp/i013/job-144596829841.log`, 516.549 B):

```
File ".../tools/tests/ci_studio_astryx_browser.py", line 961, in run_browser_regression
    assert not console_errors, f'Erros de console acumulados: {console_errors}'
AssertionError: Erros de console acumulados: ['Failed to load resource: net::ERR_CONNECTION_REFUSED']
```

As Etapas 1–9 passaram antes da asserção (fila `queued → running → completed`, painel ZIP, HTTP 409,
troca de trabalho, download pelo painel legado). A asserção que quebrou é a **varredura agregada de
console** no fim do roteiro, não uma funcionalidade.

Evidência de que **não é regressão desta PR**:

| # | Fato | Fonte |
| --- | --- | --- |
| 1 | O teste não lê documentação: zero ocorrências de `docs/`, `README`, `MAPA-DOCUMENTAL` ou `auditorias` em `ci_studio_astryx_browser.py` e `test_studio_astryx_frontend.py` | grep nos dois módulos |
| 2 | ubuntu **success no mesmo head exato** `2337ef9` | tabela acima |
| 3 | A base imediata da branch (`3538cf8`, ponta da `main`) ficou **verde nas duas plataformas** | run anterior do mesmo workflow |
| 4 | A asserção idêntica (`ERR_CONNECTION_REFUSED`, só-windows) já ocorrera em `1bd648c8` (run 46324440913, 29/11, branch `codex/hyperframes-hardening-hf`, sem markdown) | log do job 141539858523 baixado e comparado |
| 5 | Nas 100 execuções mais recentes do workflow: **2 falhas só-windows** (esta e `1bd648c8`) contra 29 em que ambos os SO falham — o padrão "só-windows + console agregado" é raro e pré-existente | varredura de histórico por job |

Hipótese (não confirmada como causa-raiz): corrida entre o carregamento de um recurso e o
fechamento de uma escuta no runner Windows — nondeterminismo de ambiente, não efeito desta
reconciliação.

### Reexecução autorizada (complemento da I-013, 21:47Z)

O titular autorizou **exatamente uma** tentativa de reexecução dos jobs com falha do workflow Astryx
no head `2337ef9`, com condições explícitas. Cumpridas assim:

| Condição | Execução |
| --- | --- |
| 1. Preservar logs originais antes | `i013-antiga-job-144596829841-windows-falho.log` (516.549 B), `i013-antiga-job-144596829318-ubuntu-sucesso.log` (529.734 B), `i013-antiga-run-47202266771.json`, `i013-antiga-job-144596829841-windows.json` — todos em `.workspace/logs/i013/`, gravados **antes** do POST |
| 2. Confirmar head inalterado | `git ls-remote origin refs/heads/docs/i006-consolidacao` = `2337ef93906115c50adce9165f7a74b2670a38f7`; PR #50 `head=2337ef9390`, `draft=true`, `mergeable=true`; o job do re-run reporta `head_sha=2337ef9390` |
| 3. Só os jobs que falharam | `POST /actions/runs/47202266771/rerun-failed-jobs` → **HTTP 201** às 21:47:42Z. Resultado: apenas `windows-latest · Astryx Studio Frontend` ganhou attempt 2 (job 144626127163); o job ubuntu conserva attempt 1 (21:02:01→21:04:33). Nenhum arquivo, workflow ou código alterado; nenhum push |
| 4. Comparar com a execução anterior | ver tabela abaixo |
| 5. Classificar sem declarar causa resolvida | registrado como **falha intermitente observada** |

Comparação entre os dois attempts do **mesmo** job windows, no **mesmo** head (ferramenta
`compare_attempts.py`, saída em `.workspace/tmp/i013/`):

| Attempt | Job | Duração | Etapas impressas | Última Etapa | Erros |
| --- | --- | --- | --- | --- | --- |
| 1 | 144596829841 | 5,6 min | 13 | Etapa 9 | `AssertionError: Erros de console acumulados: ['Failed to load resource: net::ERR_CONNECTION_REFUSED']` |
| 2 | 144626127163 | 4,5 min | 16 | Etapa 10 (matriz ok) | **nenhum** |

No attempt 2 o roteiro chegou à Etapa 10 (`matriz de larguras 320/360/390/430/768/1024/1440`), exatamente
onde o ubuntu já chegava, e a varredura agregada de console passou vazia. O log do attempt 2 está
preservado em `i013-rerun-job-144626127163-windows-sucesso.log` (519.120 B).

**Classificação:** falha intermitente **observada e reproduzida como não-reprodutível neste head**.
Não se declara causa-raiz resolvida — um único re-run verde não estabelece isso, e a asserção continua
sensível a timing no runner Windows.

**Investigação preliminar para uma próxima falha (condição 6 da autorização), já mapeada:** os dois
`route.abort()` do teste (linhas 431 e 934) usam o código padrão `aborted`, que o Chromium reporta como
`ERR_FAILED`, e o filtro da linha 253 aceita justamente `Failed to fetch`/`ERR_FAILED`/`NetworkError` —
**`ERR_CONNECTION_REFUSED` não é produzido por esses aborts**. O servidor principal (`Popen` na linha
211, `ThreadingHTTPServer` em `tools/video_studio.py:4007`, porta efêmera de `_free_port()`) só é
encerrado na linha 1047, depois das asserções. Não há service worker nem URL absoluta de `127.0.0.1` no
frontend. Falta ao teste a identidade do recurso recusado: `msg.text` não traz URL em falha de rede, e o
handler registra apenas o texto — lacuna de observabilidade, **não** mascaramento.

**Proibições respeitadas:** nenhuma alteração de código ou workflow, nenhuma redução de asserção,
nenhum erro de console mascarado, nenhum teste desabilitado, nenhum merge, nenhuma saída de Draft,
nenhum toque na PR #51.

### Fechamento — 22:09Z de 03/12/2026

**12 de 12 check-runs concluídos com `success`, 0 falhas** (`i013-check-runs-finais-2209Z.json` em
`.workspace/logs/i013/`):

| Gate | `ubuntu-latest` | `windows-latest` |
| --- | --- | --- |
| Node 22 | success · 0,5 min | success · 0,9 min |
| Node 24 | success · 0,6 min | success · 1,4 min |
| HyperFrames 0.9.103 | success · 2,4 min | success · 9,2 min |
| Astryx Studio Frontend | success · 2,5 min | success · 4,5 min (attempt 2, 21:47:44→21:52:15Z) |
| render real · job A | success · 54,7 min | success · 61,5 min |
| render real · job B | success · 61,8 min | success · 65,7 min |

Os quatro jobs `render real` rodaram porque `local-render-validation.yml` **inclui** `docs/**` no filtro
de caminhos, nas duas bases (`push` e `pull_request`). O pior caso medido foi **65,7 min** contra o teto
de `timeout-minutes: 120` do workflow — folga de 45%. Nenhum gate ficou `skipped`; nenhum `in_progress`
foi tratado como sucesso.

## 8. Publicação (§6) e preservação (§7, §8)

| Item | Evidência |
| --- | --- |
| Push | `c8d5610..2337ef9` em `docs/i006-consolidacao`, **fast-forward**, sem força, sem rebase |
| Escopo do push | somente a branch da PR #50; nenhuma outra ref enviada; a branch local `docs/i013-pr50-reconcile` **não** foi publicada com nome próprio |
| Descrição da PR #50 | **dois** PATCH de corpo, nenhum outro campo: 1.891 → 5.276 caracteres (`body_sha256` `9d3fa8ca…` → `9c4e64d6…`) e, após o fecho do CI, 5.276 → **6.803** (`9c4e64d6…` → **`506646f5…`**, HTTP 200 às 22:09:49Z). Head inalterado `2337ef9` em ambos. Cópias preservadas: `i013-pr50-body-original-1891chars.md`, `i013-pr50-body-aplicada-5276chars.md`, `i013-pr50-body-final.md` |
| Estado Draft da #50 | **preservado** (`draft: true` antes e depois) |
| Merge da #50 | **não executado** |
| Proteção da `main` | `required_status_checks: None`, `rulesets: []` — inalterada, lida somente para conferir |
| PR #51 | **byte a byte intacta**: head `6f60874b8821bdef289eb1d5d94749f9edf532c3`, 1 commit / 1 arquivo / +130 / −0, `body_sha256 fa9cd6b099fb…`, `updated_at 2026-12-03T20:33:14Z`, `draft: true` — iguais antes do push, depois do push e **depois do segundo PATCH do corpo da #50** (reconfirmado às 22:09:57Z) |
| Skill Reanimate / dependências HyperFrames | nada instalado, nada alterado |
| Worktree de outra sessão `i006-docs` | ainda em `b026efd`, branch local intocada; fica **atrás** do remoto após este push (estado de estação; atualizar por fast-forward, não por força) |
| Checkout principal | ` M tools/render_local.py` e os 7 itens não rastreados preservados; HEAD local `7f1c7ff`, `behind origin/main = 220`; **nenhum `git pull` foi executado nele** |
| Reexecução de CI | `POST /actions/runs/47202266771/rerun-failed-jobs` às 21:47:42Z → HTTP 201; só o job windows falho ganhou attempt 2; **nenhum push** e nenhum arquivo alterado (§7) |
| Contagem de worktrees | 28 antes e depois (a `i013` foi a criada por esta operação) |
| Deriva de inventário | as contagens da §R.6 do relatório versionado (`logs/i013`: 3 arquivos / 40 KiB; `tmp/i013`: 16 / 99 KiB) foram medidas no instante do commit `2337ef9`. Depois delas a operação produziu mais evidência (re-run, logs de job, snapshots de check-runs, cópias do corpo da PR): ao fechar, **`logs/i013` = 14 arquivos / 1.828 KiB** e **`tmp/i013` = 36 arquivos / 1.451 KiB**. Nenhuma ref ou documento versionado mudou por isso; o número antigo continua verdadeiro para o instante em que foi medido |
| Limpeza da worktree | `git worktree remove .workspace/worktrees/i013 --force` + `git worktree prune` às 22:1xZ: registro removido, **27 worktrees** após (28 antes). O `remove` apagou todo o conteúdo e falhou só ao apagar a pasta vazia (handle do shell que estava dentro dela); a pasta residual, **confirmada com 0 arquivos**, foi retirada por `shutil.rmtree`. O único conteúdo não versionado da worktree era `.workspace/devlogs/` (184 KiB, gerado pelos testes de governança da §5), descartável por definição |
| Branch local desta operação | `docs/i013-pr50-reconcile` mantida em `2337ef9` (idêntica à ponta publicada); nenhuma branch foi apagada |
| Proibições cumpridas | sem merge da #50, sem sair de Draft, sem alterar proteção, sem force-push, sem rebase destrutivo, sem apagar worktrees ou evidências alheias, sem desenvolver funcionalidade nova, sem nova versão de vídeo, sem deploy ou publicação de campanha |

## 9. Parecer

**GO COM RESSALVAS** para a PR #50 seguir para revisão humana e futura integração.

Preparação técnica concluída: a branch está reconciliada com a `main` por merge (histórico íntegro,
fast-forward publicado), os dois conflitos de índice foram resolvidos com prova mecânica de perda
zero, o relatório ganhou a §R que separa snapshot de vigência, os gates locais pedidos ficaram verdes
e o CI fechou **12/12 success** na ponta `2337ef9` às 22:09Z — inclusive os quatro jobs `render real`
(pior caso 65,7 min contra teto de 120). O único vermelho da história deste head,
`windows-latest · Astryx Studio Frontend` (attempt 1), passou no re-run autorizado e foi classificado
como **falha intermitente observada, causa-raiz não resolvida**; o risco residual é de timing no runner
Windows para a próxima escrita nesta branch, não do conteúdo desta PR.

Ressalvas, nenhuma das quais impede revisão nem merge:

1. **A intermitência do gate Astryx em Windows continua em aberto.** Um re-run verde não resolve a
   sensibilidade da asserção agregada de console; fechar isso exige **alterar o teste** (registrar a
   URL do recurso em `ci_studio_astryx_browser.py:245-255`), fora do escopo documental desta operação.
2. **Duas referências vencidas** ao incidente I-005 permanecem fora desta PR (§R.7) — exigem
   autorização específica.
3. **Índices documentais não têm gate** (nenhum teste cobre `docs/README.md` / `MAPA-DOCUMENTAL.md`);
   a integridade aqui é a varredura manual deste relatório.
4. **A worktree `i006-docs` de outra sessão** ficou atrás do remoto por consequência desta publicação
   — decisão de estação da sessão responsável.
5. **Promoção I-008…I-012** continua não executada, só proposta.

## 10. Autorização necessária para a próxima etapa

Nada nesta operação autoriza a próxima. Para integrar a #50 seria preciso, do titular:

1. **Merge da PR #50** (explícito: "Não autorizo seu merge nesta etapa") — recomendado após o CI
   terminar verde e após revisão humana da §R;
2. **Decisão sobre as duas referências vencidas** do I-005 (§R.9 item 1) — editar
   `docs/contexto/PROXIMOS-PASSOS.md` e o relatório I-005 versionados;
3. **Escolha do caminho de promoção (A/B/C/D)** dos relatórios I-008…I-012, idealmente depois do
   merge da #50;
4. **Destino das worktrees** `i006-rec41`, `i006-docs`, `i041-tree`;
5. (opcional) **Atualizar o checkout principal** desta estação (`behind 220`) e decidir sobre a
   ativação de required checks (§Q.6, proposta);
6. **Re-run do job `144596829841`**: executado nesta operação como complemento autorizado (job
   144626127163, attempt 2, success). Se a intermitência voltar, a próxima autorização precisa cobrir
   **mudar o teste**, não re-executá-lo: registrar `msg.location` (URL do recurso) junto do texto em
   `ci_studio_astryx_browser.py:245-255` para que a recusa deixe de ser anônima. Isso é acréscimo de
   diagnóstico — não mascaramento — e por isso exige autorização própria de alteração de código.

## Handoff de armazenamento (AGENTS.md)

- **Raiz usada:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (valor de
  `git rev-parse --show-toplevel` no checkout principal desta estação).
- **Diretórios auxiliares criados:** `.workspace/worktrees/i013`, `.workspace/tmp/i013`,
  `.workspace/logs/i013` — todos sob a raiz acima.
- **Arquivos permanentes adicionados ao Git:** os 3 documentos versionados do item 2 (já publicados
  na branch da PR #50). Este relatório e a proposta permanecem **somente em `.workspace/`**, por
  decisão de escopo da própria autorização (§4).
- **Worktrees:** criada 1 (`.workspace/worktrees/i013`); removida ao final com `git worktree remove
  --force` + `git worktree prune` — **27** worktrees registradas depois das 28 anteriores. Pasta
  residual (0 arquivos) retirada do disco. Nenhuma worktree de outra sessão foi movida ou removida; as
  evidências desta operação vivem no `.workspace/` do checkout principal, não na worktree.
- **Ferramentas portáteis usadas:** apenas as já presentes em `<RAIZ>/.workspace/tools/` (git,
  python); nada baixado ou instalado.
- **Temporários removidos:** nenhum, por determinação do titular ("preservar a worktree e as evidências
  até concluir todas as verificações" e "limpeza da worktree preservando as evidências"). Ficaram
  14 arquivos / 1.828 KiB em `.workspace/logs/i013/` (relatório, proposta, logs dos dois attempts do
  Astryx, snapshots de check-runs, três versões do corpo da PR) e 36 arquivos / 1.451 KiB em
  `.workspace/tmp/i013/` (scripts de reconciliação/validação e diagnósticos). Removido mesmo: só a
  worktree `i013` e o byproduct de teste `.workspace/devlogs/` que havia dentro dela.
- **`git status --short` do checkout principal ao final:** ` M tools/render_local.py` + 7 entradas
  não rastreadas (`.qoder/`, `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/`, quatro
  arquivos em `04-legendas/`, `skills-lock.json`) — **nenhuma** criada por esta operação.

**Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.**

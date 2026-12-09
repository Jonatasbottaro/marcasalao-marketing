# RELATÓRIO DE FECHAMENTO — I-015/I-016 (missão I-016F)

Registro local da missão autônoma de fechamento técnico. Evidência de estação
(`.workspace/`, não versionada). O registro **portátil** está na PR Draft #56:
`docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md` +
`docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md`.

## 14.1 Identificação

| Campo | Valor |
| --- | --- |
| Missão | I-016F — fechamento técnico autônomo das homologações I-015/I-016 (fases A–J) |
| Data | 05/12/2026 (UTC) |
| Sessão | `3bcd1d6a-5b2b-4295-8d13-96604025ee63` (Qoder Desktop, Windows 11 build 26200) |
| `<RAIZ>` | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (`git rev-parse --show-toplevel`) |
| Worktree da missão | `<RAIZ>/.workspace/worktrees/i016f` |
| Branch | `docs/i016f-fechamento-homologacao` (push normal, tracking ativo) |
| Base | `origin/main` `f8f12093a49cd02a463b8c8500ceb77bb446ed74` (merge da PR #55) |
| Head da PR | `3a454b12dd8f7ec66ce045509f335c82430d1c57` |
| PR | **#56 Draft** — https://github.com/Jonatasbottaro/marcasalao-marketing/pull/56 |
| Plano taskflow | `e059b26c-9bc4-4c9c-a603-4fd2a91e2d0c` — T-001…T-007 |

## 14.2 Histórico das homologações

1. **I-015** — homologação operacional do motor HyperFrames no Windows (worktree
   `i015`, branch `codex/i015-homologacao-operacional`). Correções C1/C2/C3
   aplicadas; defeitos D1–D5 registrados; patch temporário no `env.sh`
   (conversão cygpath de TEMP/TMP) ficou **sem commit**, preservado.
2. **I-016** — consolidação documental/técnica; **PR #53 mesclada em
   04/12/2026 19:20:22Z como `b30e766`** (verificado na API nesta missão).
3. **D1** — diagnóstico da falha de inicialização do Chrome em contexto não
   interativo: 4 jobs `failed`, exit `2147483651` (`0x80000003`
   STATUS_BREAKPOINT), 6 dumps Crashpad pré-perfil preservados em
   `.workspace/logs/i016d2/crashdumps/`.
4. **D2** — investigação autorizada + **UMA tentativa de render em sessão
   desktop interativa, sandbox habilitado**: job `e9dbea10e478` **completed**
   (~40 s). Complemento em `.workspace/logs/i016d2/COMPLEMENTO-I-016-D2.md`.
5. **I-016F (esta missão)** — reverificação independente (A–C), auditoria do
   patch (B), documentação versionada (D–E), correções comprovadas (F),
   validação leve (G), riscos (H), commits/push/PR Draft (I), limpeza própria (J).

## 14.3 Resultado técnico (reverificado nesta missão, Fase C)

| Item | Valor verificado | Método |
| --- | --- | --- |
| Job Studio | `e9dbea10e478` — `overallStatus=completed` | `export-status-5.json` relido |
| MP4 | `execution-v1-35152ea5…-primary-output.mp4`, 437 908 bytes; h264 1080×1920, 30 fps, 14 s; **1 stream vídeo / 0 áudio** | ffprobe reexecutado |
| SHA-256 MP4 | `52806609b3870375a577a16c37b18097a40a9b0fb697bd8599149469331a5090` | recomputado, confere |
| Narração TXT | `execution-v1-35152ea5…-narration-script.txt`, 408 bytes, pt-BR por cena | leitura |
| SHA-256 TXT | `ff7fc2d654427e37319281e095c9dc1da3c71f49784505d3ca84e6773a8e8f0d` | recomputado, confere |
| Check HyperFrames | `90202ea9` — lint/runtime/layout/motion/contrast/craft/audio todos `ok=true`, `browserSkipped=false` | JSON relido |
| VIDEO CLEAN | Sem legenda queimada, sem SRT, narração separada, 0 áudio (MKT-VIDEO-002) | ffprobe + inspeção |

Matriz completa de 14 etapas com legenda execução/histórico/aprovação humana:
`fase-c-matriz-evidencias.md` (este diretório).

## 14.4 Diagnóstico Chrome — distinção obrigatória (§2.4 da missão)

- **Comprovado:** o render HyperFrames completa em sessão desktop **interativa**
  (Console, `quser` Ativo), sandbox habilitado, nesta estação e composição.
- **Fortemente indicado:** o contexto de lançamento do processo servidor
  (interativo × executor não interativo da IDE) é o fator diferenciador da
  falha — mesmos binários, mesma composição, mesmo env confinado.
- **NÃO comprovado:** o mecanismo exato da falha não interativa (SessionId /
  window station / job object / criação de perfil). Exit `0x80000003` e dumps
  pré-perfil são consistentes com várias causas. **Nenhuma causa-raiz
  definitiva é declarada.** Sandbox nunca foi desativado.

## 14.5 Patch temporário do env.sh — auditoria (Fase B)

Provas T1–T5 (sem Chrome, registradas em `fase-b-env-sh.md`):

| Prova | Resultado |
| --- | --- |
| T1 — MSYS2 converte TEMP/TMP/TMPDIR ao spawnar node.exe nativo | Conversão automática POSIX→Windows confirmada |
| T2 — env.sh commitado na cadeia python→bash→node | TEMP em forma Windows no node, sem patch |
| T3 — caminho com espaços | Cadeia funciona; conversão preservada |
| T4 — diff do patch i015 | Apenas cygpath de TEMP/TMP — redundante na cadeia real |
| T5 — env.sh commitado não redireciona HOME/USERPROFILE | Confirmado por leitura (comentários normativos linhas 6–8, 81; Chrome 158 trava com perfil redirecionado) |

**Classificação: REDUNDANTE.** O patch **não foi promovido nem commitado**;
permanece intacto na worktree i015 (`M renderers/hyperframes/config/env.sh`).
Proteção contra regressão: teste novo `EnvShNativeTempTest` em
`tools/tests/test_render_hyperframes.py` (commit `22cade6`, +41 linhas; skip
automático fora de Windows/sem runtime). A afirmação "patch necessário" do
complemento D2 foi retificada por **nota aditiva datada**, sem reescrever o
histórico.

## 14.6 Documentação produzida/atualizada (9 arquivos na PR #56)

**Novos (versionados):**
- `docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md` (273 linhas, 12 seções, R1–R7, parecer GO COM RESSALVAS).
- `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` (223 linhas, 8 seções: versões verificadas, preparação, regra de sessão interativa, servidor, UI/API com header Origin, validação ffprobe/sha256 com nomes reais `<packageId>-…`, tabela de aceite com hashes, diagnóstico, limitações).

**Atualizados (aditivos, base f8f12093 registrada nos cabeçalhos):**
- `docs/README.md` — adendo I-016F + 2 linhas canônicas.
- `docs/governanca/MAPA-DOCUMENTAL.md` — §15 adendo com 6 entradas.
- `docs/contexto/ESTADO-ATUAL.md` — cabeçalho de base + seção I-016F + nota de superação na seção I-016.
- `docs/contexto/PROXIMOS-PASSOS.md` — cabeçalho corrigido (#53 mesclada) + fila I-016F (7 itens) + nota de conclusão do D1 pela D2.
- `docs/contexto/HANDOFF.md` — seção I-016F no topo.
- `docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md` — nota datada: env.sh commitado **não** sobrescreve HOME/USERPROFILE (afirmação anterior era stale); regra de não-source-interativo mantida pelos demais exports.

**Correções comprovadas (Fase F, F1–F5):** cabeçalho stale do PROXIMOS; afirmação
HOME/USERPROFILE do runbook HF-001; base do ESTADO-ATUAL; duas notas de
superação. Evidência: `fase-f-g-validacao.md`.

## 14.7 Testes — executados × herdados × não executados

**Executados nesta missão (05/12/2026, worktree i016f, base f8f12093 + mudanças):**
- `python tools/tests/test_render_hyperframes.py -v` → **Ran 11 — OK (skipped=1)** (skip habitual de symlink sem privilégio; inclui o novo EnvShNativeTempTest). Log: `fase-g-test-render-hyperframes.log`.
- `python tools/tests/test_run_tests.py` → **Ran 47 — OK** (contratos de partição intactos). Log: `fase-g-test-run-tests.log`.

**Herdados (citados com SHA original, NÃO reexecutados):** smoke 459 testes em
`cb1f97f` (I-016); smoke 444/447 e fast 506 das rodadas anteriores; CI runs
`47380373890`/`47407260555`. Reconciliação das contagens 444/447/458/459 na
matriz Fase C e §6 do relatório versionado.

**Não executados (proporcionalidade, instrução da missão):** tiers `--fast`/
`--render` completos; qualquer novo render (o render real já está comprovado
na D2 — "não repetir renders longos já comprovados").

**Validação documental (Fase G):** `git diff --check` limpo; 0 caminhos de
máquina nos arquivos versionados tocados; 0 glifos CJK/cirílicos; **468 links
relativos verificados, 0 quebrados**; comandos do runbook conferidos contra
`tools/video_studio.py` (GET /api/export/status linha 3722; POST /api/export
linha 3937, exige header Origin).

## 14.8 Git e PR

| Item | Estado |
| --- | --- |
| Commits (4, temáticos) | `22cade6` test(hyperframes) +41 · `9b3103a` docs(operacao) +223 · `59dd359` docs(auditorias) +273 · `3a454b1` docs(contexto) 6 arquivos +188/−12 |
| Push | Normal, `git push -u origin docs/i016f-fechamento-homologacao` — branch nova, tracking ativo |
| PR | **#56 Draft**, base `main`, head `3a454b12dd8f7ec66ce045509f335c82430d1c57`; corpo nas 6 seções do template (cópia: `pr56-body.md`) |
| Diff da PR | 9 arquivos, **+725/−12** — só documentação + 1 teste; nenhum código de produção |
| CI aplicável (registro 19:42–19:44Z) | PR: run `47561123542` (Validar motor HyperFrames, ubuntu+windows) e run `47561123549` (Validar render local de prova, ubuntu+windows) — 4 gates. Push da branch: run `47561082755` (render real, 2 check-runs). **Todos `in_progress` no registro**; renders ~60 min não aguardados por instrução. JSON: `fase-i-pr56-ci.json` |
| Proibições cumpridas | Sem merge; sem un-Draft; sem deploy/publicação; #53 e PRs de outras sessões intocadas; checkout principal **não atualizado/limpo/trocado** (segue `main` @ `7f1c7ffd`, behind 245, com trabalho sujo pré-existente de outras sessões — não tocado) |

## 14.9 Riscos (R1–R7 — tabela completa no relatório versionado §8)

| Risco | Severidade | Status | Próxima ação / autorização |
| --- | --- | --- | --- |
| R1 — Chrome não interativo | Alta (automação) | Aberto, mitigado por regra operacional (runbook §3) | Se recorrer: instrumentar SessionId/window station/job object; análise de dumps opcional. Autorização para investigação; **nunca** desativar sandbox |
| R2 — Uma estação/composição | Média | Aberto, documentado | Revalidar pelo runbook ao trocar estação/versão |
| R3 — Patch env.sh sem destino | Baixa | Aberto, decisão humana | Titular decide manter/descartar; não promover sem necessidade comprovada |
| R4 — Campanha comercial não aprovada | Alta (comercial) | Aberto, fora do escopo técnico | Aprovação editorial/de marca; NS-001 segue `internal-draft` |
| R5 — main sem required checks | Média | Aberto, governança | Titular decide ativar required checks/rulesets |
| R6 — Evidências locais não portáteis | Média | Aberto, mitigado por docs versionados | Preservar `.workspace/logs/i015|i016d1|i016d2|i016f/` |
| R7 — D5 + vetor junction (I-015) | Baixa–Média | Aberto, registrado | Próxima frente de correções com autorização |

Cada risco tem severidade/impacto/evidência/status/responsável/ação/autorização
na tabela de 8 colunas do relatório versionado ( Fase H ).

## 14.10 Pendências humanas

1. Revisão e decisão de merge da **PR #56** (Draft; un-Draft e merge exigem autorização).
2. **R3:** destino do patch temporário do env.sh na worktree i015.
3. **R4:** aprovação editorial/de marca antes de qualquer publicação; o vídeo demo é prova técnica, não campanha aprovada.
4. **R5:** ativar (ou não) required checks/rulesets na `main`.
5. **R1 (opcional):** autorizar análise dos dumps Crashpad ou nova instrumentação se a falha recorrer.
6. **R7:** autorizar correção de D5 e conversão do vetor junction em teste.
7. Encerramento da worktree i015 (branch já mesclada): só com autorização, preservando antes patch e evidências.

## 14.11 Parecer

**GO COM RESSALVAS** para revisão humana da PR #56.

- GO: render real comprovado e reverificado; VIDEO CLEAN conforme; procedimento
  Windows versionado e reprodutível em sessão interativa; patch auditado como
  redundante com teste de regressão; documentação sincronizada; CI aplicável
  disparado e registrado.
- Ressalvas: contexto não interativo **não homologado** (mecanismo ainda
  hipótese); validação limitada a uma estação/composição; governança da main
  sem required checks; evidências brutas não portáteis; D5/junction abertos;
  **aprovação comercial inexistente** — homologação técnica ≠ liberação comercial.

## 14.12 Handoff de armazenamento (AGENTS.md)

- **`<RAIZ>` usada:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- **Diretórios auxiliares criados/usados pela missão:** `.workspace/worktrees/i016f/`,
  `.workspace/logs/i016f/`, `.workspace/tmp/i016f/` — todos sob `<RAIZ>`.
- **Arquivos permanentes adicionados ao Git (na branch da PR #56):** os 9 arquivos
  listados em §14.6 (2 novos + 7 atualizados), em 4 commits pushados.
- **Somente em `.workspace/` (local, não sincroniza):** este relatório, matriz
  Fase C, provas Fase B, validação F/G, logs de teste, JSON da PR/CI, corpo da PR;
  evidências herdadas preservadas: `logs/i015/`, `logs/i016/`, `logs/i016d1/`,
  `logs/i016d2/` (incl. 6 dumps Crashpad), entrega demo em
  `.workspace/studio/works/`, patch env.sh na worktree i015.
- **Worktrees:** criada `i016f` (mantida enquanto a PR #56 estiver aberta);
  `i015` preservada sem alteração; nenhuma worktree removida nesta missão.
- **Ferramentas portáteis:** nenhuma nova baixada; usados FFmpeg/FFprobe e bash
  portáteis já existentes em `.workspace/tools/` e Node/Python da estação.
- **Temporários removidos (Fase J, somente próprios):** `tmp/i016f/npm-cache`
  (~40 MB), fixture `tmp/i016f/with space/`, cópia `tmp/i016f/env-committed.sh`;
  `pr-body.md` movido para `logs/i016f/pr56-body.md` (evidência). Nenhum processo
  próprio restou ativo (porta 8793 sem listener).
- **`git status --short` da worktree i016f:** vazio (árvore limpa, tracking
  `origin/docs/i016f-fechamento-homologacao` em dia). Checkout principal não tocado.
- **Confirmação textual:** Nenhum arquivo ou diretório relacionado ao projeto foi
  criado ou mantido fora de `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
## Adendo 05/12/2026 (pós-monitor) — CI da PR #56 concluída

Monitoramento automático autorizado pelo titular. Todos os 6 check-runs do head
`3a454b12dd8f7ec66ce045509f335c82430d1c57` fecharam **success, attempt=1, zero
reruns** (evidência: `fase-i-pr56-ci-final.json`):

| Check (suíte) | Duração |
| --- | --- |
| ubuntu · HyperFrames 0.9.103 (`47561123542`) | 2,0 min |
| windows · HyperFrames 0.9.103 (mesma) | 8,1 min — flake só-Windows **não** reproduzido |
| ubuntu · render real (`47561123549`, PR) | 51,0 min |
| windows · render real (mesma) | 72,9 min |
| ubuntu · render real (`47561082755`, push) | 51,5 min |
| windows · render real (mesma) | 55,1 min |

Estado da PR na verificação final: **Draft=True, open, head inalterado,
mergeable=true/clean** — apta para revisão humana. Nenhum merge, un-Draft,
rerun, alteração de código ou exclusão de branch foi executado; PR #51,
worktrees e relatórios preservados. Parecer da I-016F permanece
**GO COM RESSALVAS** (R1–R7 inalterados; nenhum bloco real para integração
futura além das decisões humanas já listadas em §14.10).

## Adendo 05/12/2026 20:58Z — PR #56 mesclada (autorização específica do titular)

- Pré-flight: head `3a454b12` inalterado, drift zero (`main` ainda `f8f12093`),
  head contém a main, 6/6 checks verde, mergeable clean.
- Un-Draft: GraphQL `markPullRequestReadyForReview` → `isDraft=false` (reconfirmado).
- Merge: REST `PUT /pulls/56/merge` com SHA pinado, método merge → **commit
  `8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466`**, pais `f8f12093` + `3a454b12`;
  **árvore do merge == árvore da head** (`2dd396de…`); diff head..main: 1 commit,
  0 arquivos. `merged_at=2026-12-05T20:58:58Z` (evidência: `merge-pr56.json`).
- Branch remota `docs/i016f-fechamento-homologacao` preservada (sem exclusão).
- Pós-merge na main: run `47568523502` (push, render real ubuntu+windows)
  `in_progress` no registro — não aguardado.
- Nada publicado; nenhum push além da própria integração; worktrees mantidas.

## Adendo 05/12/2026 (~22:15Z) — pós-merge verde e encerramento da worktree i016f

**CI pós-merge** (run `47568523502`, push na main, commit `8cfaea8a`):
2/2 check-runs **success, attempt=1, zero reruns** — ubuntu render real 61,6 min;
windows render real 73,0 min. Distinção: os **6 checks pré-merge** (head
`3a454b12`; HyperFrames 2,0/8,1 min + 4 renders 51,0–72,9 min) fecharam verdes
antes do merge (seção "Adendo pós-monitor"); estes **2 checks pós-merge**
referem-se ao próprio commit de integração. Estado final: `main` == `8cfaea8a`.

**Limpeza autorizada (IDE 1, fechamento controlado):** preflight 4/4 (integração
confirmada por API; worktree limpa, branch local == remota, head ancestral do
merge; 12 evidências em `.workspace/logs/i016f/`; sem locks nem processos
concorrentes) → `git worktree remove` **sem `--force`** + `prune` OK. Registro
final: 28 worktrees; `i016f` removida; `i015` intacta em `cdd8663` com patch
`env.sh` preservado; dumps, logs e branches remotas intocados; checkout
principal não modificado.

**Parecer de encerramento da I-016F: GO — concluída.** Homologação técnica
integrada e validada nos dois sentidos (pré e pós-merge). Persistem apenas as
pendências humanas documentadas: R3 (destino do patch env.sh), R4 (aprovação
comercial), R5 (required checks), R1 (contexto não interativo — hipótese) e R7
(D5/junction). Nenhuma delas bloqueia a integração já realizada.

## Adendo 05/12/2026 — encerramento da worktree i015 (R3 resolvido por preservação)

Autorização específica do titular. Sequência executada:

1. **Preflight:** branch `codex/i015-homologacao-operacional` @ `cdd8663` ==
   origem (sem commits locais, sem stash, sem locks); único artefato local era o
   diff não commitado de `renderers/hyperframes/config/env.sh` (+25 linhas);
   API confirmou `cdd8663` ancestral de `main` (`8cfaea8a`, ahead 10 / behind 0).
2. **Preservação** em `.workspace/archives/i015/` (local, fora do Git):
   `env-sh-temp-patch.diff` (1 962 B), `env.sh.com-a-patch` (7 012 B, snapshot
   completo) e `MANIFESTO.txt` com base, sha256 e contexto R3. Prova de
   integridade: `git apply --check` do diff contra o HEAD — re-aplicável.
3. **Remoção:** `git checkout --` do arquivo restaurado (após preservação),
   `git worktree remove` **sem `--force`** (êxito = árvore 100 % limpa) e
   `git worktree prune`.
4. **Estado final:** 27 worktrees no registro; `i015` e `i016f` ausentes; branch
   local `codex/i015-homologacao-operacional` preservada em `cdd8663` (nenhuma
   branch removida); dumps Crashpad, `logs/i015|i016|*d1|*d2|i016f` e entrega
   demo intocados; checkout principal não modificado.

R3 encerra como **decisão do titular: preservar sem promover** — o patch
continua REDUNDANTE para a cadeia produtiva (T1–T5) e re-aplicável daqui se
alguma estação contrariar essa conclusão. Pendências humanas remanescentes:
R1 (causa não interativa — hipótese), R4 (aprovação comercial), R5 (required
checks), R7 (D5/junction). A I-016F permanece **GO — concluída**.

---

## Adendo 05/12/2026 (22:3xZ) — CI da PR #57 encerrada: 6/6 verde, attempt=1

Autorização: "monitoramento da PR #57 até o encerramento do CI" (IDE 1). Monitor
`ci_watch_pr57.py` (polling 180 s, estado em
`.workspace/logs/i016f/ci-watch-pr57-state.json`), sem execuções duplicadas e sem
rerun de job em progresso.

Leitura consolidada (`.workspace/logs/i016f/fase-j-pr57-ci-final.json`):

| Run | Evento | Workflow | Jobs | Duração por job | attempt |
| --- | --- | --- | --- | --- | --- |
| `47576626530` | pull_request | Validar motor HyperFrames | ubuntu ✅ / windows ✅ | 141 s / 444 s | 1 |
| `47576626520` | pull_request | Validar render local de prova | ubuntu ✅ / windows ✅ | 2.512 s (41,9 min) / 3.585 s (59,8 min) | 1 |
| `47576593527` | push (branch) | Validar render local de prova | windows ✅ / ubuntu ✅ | 3.576 s (59,6 min) / 3.715 s (61,9 min) | 1 |

- Check-runs do HEAD `895da826`: **6/6 `completed/success`**, todos do app
  `github-actions`; nenhum `failure`, `cancelled` ou `neutral`.
- Pior caso 61,9 min contra teto de 90 min (69 % do teto). Faixas históricas
  mantidas: ubuntu 41,9–61,9 min, windows 59,6–59,8 min.
- O flake Astryx não se aplica a PR documental (gate não disparou); o flake
  só-Windows **não reproduziu** pela quinta rodada consecutiva.
- `conclusion: skipped` em passos "Navegador headless do Ubuntu" dentro de jobs
  Windows é a guarda de SO esperada, não falha.

Estado da PR ao final: `open`, **draft=true**, `merged=false`, head
`895da82686afe9bf740172c23996195ebb5abc24` inalterado, base `8cfaea8a` **igual ao
HEAD atual da `main`** (zero drift), `mergeable=true` / `mergeable_state=clean`,
1 commit, 3 arquivos, +79/−5. Nenhuma alteração nos documentos depois da
criação; nenhum push além do commit original; PR #51 e a worktree
`i016f-posmerge` intocadas.

**Parecer: GO — PR #57 apta para revisão final do titular.** Não foi feito
un-Draft nem merge (exige autorização específica).

---

## Adendo 05/12/2026 (23:37Z) — PR #57 pronta para revisão (un-Draft + procedimento de merge)

Autorização: "etapa final de preparação para integração" (IDE 1), com ordem
explícita de **não executar o merge nesta etapa**.

### Pré-flight (10/10 OK, `.workspace/logs/i016f/pr57-preflight-integracao.json`)

- `origin/main` = `8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466` (branch `main` no
  `git ls-remote` idêntica) e head da PR = `895da82686afe9bf740172c23996195ebb5abc24`
  — ambos iguais aos pinos da etapa anterior.
- `compare main...head`: `ahead` 1 / behind 0 → base contida integralmente no head.
- 6/6 check-runs `github-actions` `completed/success`, 3 runs com `run_attempt=1`
  (`47576626530`, `47576626520`, `47576593527`) — zero reruns em toda a frente.
- Integridade documental provada por blob, não só por dif: os três SHAs do endpoint
  `/pulls/57/files` coincidem com `git hash-object` na worktree
  (`ESTADO-ATUAL.md` `59583f1b`, `HANDOFF.md` `e359eb7e`,
  `PROXIMOS-PASSOS.md` `ee7dd2b6`); worktree limpa e em par com o remoto; 79
  linhas adicionadas sem glifos estranhos ao pt-BR.
- PR #51 intacta (open, draft=true, head `6f60874b`).

### Un-Draft (Ready for Review)

Executado via GraphQL `markPullRequestReadyForReview` (REST `draft:false` é
no-op), às 23:37:36Z. Pós-estado (`.workspace/logs/i016f/pr57-undraft-pos-estado.json`):
`draft=false`, aberta, não mesclada, head **inalterado**, base igual ao HEAD da
`main`, `mergeable=true` / `clean`, 1 commit / 3 arquivos +79/−5, 3 runs
continando `completed/success` `attempt=1` — a mudança de estado não re-enfileirou
workflow nenhum.

Efeito colateral observado (não bloqueante): apareceu um 7º check-run
`coderabbitai/CodeRabbit = skipped`, porque o repositório tem menos de 10
estrelas e não recebe revisão automática, e o `chatgpt-codex-connector[bot]`
abriu "Codex Review Summary", concluída em 23:38Z com `status=completed` e
`has_any_findings=false` (0 comentários inline) — sem achados, portanto sem
ação. Ambos são apps externos; nenhum integra os gates de CI (mesmo padrão já
registrado na #50).

### Procedimento de merge preparado (NÃO executado)

Script `.workspace/tmp/i016f/merge_pr57.py` — dry-run aprovado (P1–P5); exige
`--execute` e `sys.exit(2)` se qualquer premissa falhar:

1. **P1** head == pino `895da826…` e `main` == pino `8cfaea8a…`.
2. **P2** não-Draft, aberta, `merged=false`.
3. **P3** `mergeable=true`/`clean` e diff 3 arquivos +79/−5.
4. **P4** 6 gates `github-actions` success e `run_attempt=1` em todos os runs.
5. **P5** head com 1 pai == base; árvore esperada `b00a33dbd677d1b949aed5d7b6f5bb59f2fd5213`.
6. **P6** `PUT /pulls/57/merge` com `sha` pinado e `merge_method=merge`.
7. **P7** conferência do commit de merge: exatamente 2 pais na ordem
   `[8cfaea8a, 895da826]`, `tree == b00a33db` (≡ árvore do head, logo diff
   head..main vazio) e `main` apontando para o novo commit.
8. **P8** monitoramento do run de push pós-merge na main (render real ubuntu +
   windows, teto 90 min), registrando durações e `run_attempt`, sem rerun
   automático.

**Parecer desta etapa: GO — PR #57 apta para merge**, aguardando autorização
específica. Nenhum arquivo de código foi alterado, nenhuma worktree removida,
nenhuma outra PR tocada, nenhum merge executado.

---

## Adendo 05/12/2026 (23:52:15Z) — PR #57 MESCLADA na main (`6568f5fe`)

Autorização específica de integração (IDE 1), condicionada a reconfirmar todas as
pré-condições antes de qualquer escrita.

**Reexecução do preflight:** o `merge_pr57.py` foi reapresentado em dry-run e
aprovou 10/10 (sha256 do arquivo `1c68f004…a2a10e`, 104 linhas). Divulgação: após
o dry-run anterior havia sido removida uma expressão residual de `commit_title`
(avaliava a `None`, ou seja, título padrão do GitHub) — mudança sem efeito sobre
as validações nem sobre o payload efetivo. Varredura do script não encontrou
`squash`, `rebase`, `force` nem exclusão de branch.

**Merge (PUT `/pulls/57/merge`, `sha` pinado, `merge_method=merge`), `merged_at`
= 2026-12-05T23:52:15Z:**

- Commit de merge `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (HTTP 200,
  `merged=true`).
- Pais, na ordem: `8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466` (main) +
  `895da82686afe9bf740172c23996195ebb5abc24` (head da PR) — exatamente 2.
- Árvore `b00a33dbd677d1b949aed5d7b6f5bb59f2fd5213` **idêntica à árvore da ponta
  da PR** ⇒ nenhum arquivo adicional entrou na `main`.
- `compare head...merge`: `ahead` 1 / behind 0 (projeção esperada de um merge
  fast-forward-able registrado com commit próprio).
- `main` passou a apontar para `6568f5fe` (confirmado via `/branches/main`).
- Conteúdo integrado: 3 arquivos documentais, +79/−5.

Branch `docs/i016f-fechamento-pos-merge` preservada (local e remota); PR #51
intacta; nenhuma worktree removida; nenhum deploy ou publicação.

**CI pós-merge:** monitorado por `ci_watch_pr57_postmerge.py` (estado em
`.workspace/logs/i016f/ci-watch-pr57-postmerge-state.json`). Resultados e
durações são registrados no próximo bloco deste adendo quando os jobs
ubuntu/windows do run de push concluírem.
### CI pós-merge (run de push `47584713851`, commit `6568f5fe`) — 2/2 verde

| Job | Conclusão | Duração | attempt |
| --- | --- | --- | --- |
| `ubuntu-latest · render real` | success | 2.473 s = 41,2 min | 1 |
| `windows-latest · render real` | success | 3.566 s = 59,4 min | 1 |

Run concluído `completed/success` com `run_attempt=1` (paredão do run 3.570 s);
2 check-runs no commit de merge, ambos `github-actions` `completed/success`.
Nenhum rerun foi necessário e nenhum foi executado. Pior caso 59,4 min = 66 % do
teto de 90 min, dentro das faixas históricas (ubuntu 41–62 min, windows 55–75 min).
Hipótese de trabalho mantida: o gate HyperFrames não dispara em push de `main`,
comportamento já observado nas PRs #50, #52 e #56. Evidência:
`.workspace/logs/i016f/pr57-pos-merge.json`; estado do watcher em
`ci-watch-pr57-postmerge-state.json`.

**Estado final da frente:** `main` = `6568f5fe` (docs de contexto integrados);
PR #57 `closed`/merged, `merged_at` 2026-12-05T23:52:15Z; branch
`docs/i016f-fechamento-pos-merge` preservada; PR #51 intacta; nenhuma worktree
criada ou removida nesta etapa. A worktree `i016f-posmerge` **passa a ser
removível** com o mesmo padrão de preflight de 4 condições, mediante autorização.
Parecer: **GO — integração concluída**.

---

## Adendo 06/12/2026 (00:5xZ) — encerramento da worktree `i016f-posmerge`

Autorização: "encerramento do ambiente da PR #57" (IDE 1), com preflight e
remoção sem `--force`.

**Preflight de 4 condições — favorável:**

1. **Integração:** PR #57 `merged=true`/`closed`, `merge_commit_sha` = `main` =
   `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (confirmado por API e
   `git ls-remote`); CI pós-merge `47584713851` `completed/success` `attempt=1`
   com os dois renders verdes; head `895da826` contido no merge (ahead 1/behind 0).
2. **Worktree:** `git status --porcelain --ignored=matching` **vazio** (nenhum
   arquivo modificado, não rastreado ou ignorado — os 106 MB são o checkout
   rastreado); 0 commits não publicados (`origin/docs/i016f-fechamento-pos-merge`
   == HEAD `895da826`); sem stash; sem lock no registro de worktrees. A
   diferença aparente em `git log origin/main..HEAD` é artefato de ref local
   atrasado (`origin/main` = `8cfaea8a`); a ancestralidade real veio da API.
3. **Evidências:** relatório e 21 evidências em `.workspace/logs/i016f/` (124 KB)
   e o arquivo do R3 em `.workspace/archives/i015/` (20 KB) — todos fora da
   worktree; nada exclusivo nela.
4. **Sessões:** nenhum processo de outra estação/agente com handle no caminho
   (os 5 hits de `Win32_Process` eram meus próprios shells da checagem) e
   nenhuma sessão ativa com `cwd` na worktree (apenas a sessão desta frente, com
   `cwd` na raiz; as demais estão `cold`).

**Execução:** `git worktree remove` **sem `--force`** removeu o registro (28→27)
mas falhou ao apagar o diretório com `error: failed to delete ...: Filename too
long` — quirk de MAX_PATH já conhecido desta estação. O `git worktree prune` não
apontou órfão (registro já estava limpo). Concluí a exclusão física com o método
documentado de caminho longo (`.workspace/tmp/i016f/rm_longpath.py`, `shutil.rmtree`
com prefixo `\?\`); a exclusão foi de resíduo já desregistrado, e não de
worktree ativa.

**Estado final:** 26 worktrees + checkout principal; `i016f-posmerge` ausente do
registro **e** do disco; branches `codex/i015-homologacao-operacional`,
`docs/i016f-fechamento-homologacao` e `docs/i016f-fechamento-pos-merge`
preservadas (nenhuma removida); `main` remota em `6568f5fe`; PR #51 intacta;
`git status` do checkout principal igual ao herdado (behind 250 nos refs locais,
`M tools/render_local.py` e os mesmos não rastreados de outras sessões); dumps
Crashpad, `logs/*` e `archives/i015` intocados. Nenhuma outra limpeza, deploy ou
publicação. **Ambiente da I-016F encerrado.**

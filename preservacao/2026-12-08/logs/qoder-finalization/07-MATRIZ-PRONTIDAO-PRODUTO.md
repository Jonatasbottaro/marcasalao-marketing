# 07 — Matriz de prontidão do produto (QODER-06, ETAPAS M + R + X)

Gerado em 2026-12-08, revisto na mesma sessão após re-medir contra o default branch real.
Estação: `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (resolvido por `git rev-parse --show-toplevel`).

**Três bases, não duas.** Toda célula desta matriz responde a uma base explícita:

| Símbolo | Ref | SHA | O que é |
| --- | --- | --- | --- |
| `main@local` | `main` | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` | checkout desta estação, **sujo** (3 modificados + 7 não rastreados) e **252 commits atrás** do default **[medido]** |
| `main@origin` | `origin/main` | `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` | default branch real, `2026-12-05T20:52:14-03:00` **[medido]** |
| `r42` | `feat/r42-presets-comerciais` | `1b2cdbef314bd4ec1b4a3ef93ff1e293a2f6a95d` | candidata; **+50** commits sobre `main@origin`, +302 sobre `main@local` **[medido]**; worktree `.workspace/worktrees/r42`, suja (2 + 2) |

Marcação: **[medido]** = comando executado e saída lida nesta sessão; **[lido]** = arquivo aberto e citado com
caminho:linha; **[declarado]** = o documento afirma, sem prova reexecutável aqui; **[deduzido]** = inferência;
**[não comprovado]** = nem medi nem li. Nenhuma célula apresenta **[deduzido]** no lugar de **[medido]**.

Fontes: `docs/planejamento/R42-MISSAO-presets-comerciais.md` (22 fases `# N. FASE X`, :265–:1901 **[medido]**),
`R42-FASE-{G,H,I,J,K,L,M,N}.md`, `R42-CONTEXTO-TECNICO.md`, `R42-AUDITORIA-ARQUITETURA.md`,
`R42-ARQUITETURA-PRESETS.md`, `R42-CONTRATO-PRESET.md`, `R42-SKILLS-E-USO.md`, `R42-DRIVER.md`; inventário de
domínios em `evidencias/inventario-dominios-produto-subagente.md` (com as 7 correções aplicadas no topo);
re-medições limpas de `main@origin` em `evidencias/om-video-studio-check.json` e `evidencias/om-release-audit.json`
(worktree detached `.workspace/worktrees/om`, HEAD 6568f5f, status limpo **[medido]** — a área foi
removida no fechamento da missão; para re-meçar, recrie com
`git worktree add --detach "<RAIZ>/.workspace/worktrees/om" origin/main` ou use `git show origin/main:<arquivo>`);
achados em `05-FINDINGS-CONSOLIDADOS.json` (56 itens).

---

## AVISO DE BASE — o que a comparação contra `main@local` afirmou e a `origin/main` desmentiu

A primeira versão desta matriz comparou `main@local` com `r42`. Como a estação está 252 commits atrás, cinco
afirmações de "só existe na branch" descreviam **a estação**, não o produto. Re-medi em `origin/main`:

| # | Afirmação original | Medição em `origin/main` | Veredicto |
| --- | --- | --- | --- |
| 1 | "a política VIDEO CLEAN aprovada só existe na branch; a main ainda manda queimar legenda" | `git show origin/main:AGENTS.md` → `:123 ## Regra de produção: VIDEO CLEAN / narração separada — 26/11/2026`, `:141` documenta `--clean` nas três ferramentas, `:149` entrega sem áudio | **REFUTADO** — a política vigente está no default branch |
| 2 | "`requireSrt=true` na main vs `false` na branch: divergência de guarda" | `git show origin/main:tenants/marca-salao/guardrails.json` → `"requireSrt": false`; `git diff origin/main..r42 -- guardrails.json` = **um hash a mais** na allowlist de mídia (blob `7b829d7`→`ed89301`) | **REFUTADO** — sem divergência de política; `true` é só o `main@local` atrasado |
| 3 | "HyperFrames totalmente ausente na main" | `git show origin/main:tools/video_studio.py \| grep -c hyperframes` = **57** (branch: 57); `tools/render_hyperframes.py` PRESENTE; `git ls-tree -r --name-only origin/main renderers/` = **127 arquivos** | **REFUTADO** — motor presente e com a mesma densidade da branch |
| 4 | "docs da Fase T inexistentes na main (+22.470 linhas só na branch)" | `git ls-tree -r origin/main docs/{operacao,homologacao,hyperframes-criativo,migracao-hyperframes}` = 1 / 2 / **30** / **16** arquivos; `docs/decisoes` = 6 arquivos, incluindo MKT-VIDEO-002, MKT-VIDEO-003, MKT-BRAND-001 | **REFUTADO** — documentação operacional e decisões estão no default branch |
| 5 | "11 módulos de teste exclusivos da branch; fast 29 / render 22 na main" | `tools/run_tests.py` em `origin/main`: **FAST_MODULES=34**, **RENDER_MODULES=25**. Branch: 36/25. Exclusivos reais: `test_studio_engine_consistency`, `test_studio_preset_identity` | **CORREGIDO** — 2 módulos, não 11; a contagem 29/22 era do `main@local` |

Delta real re-medido: `git diff --shortstat origin/main..feat/r42-presets-comerciais` = **159 arquivos,
+25.016 / −20** (142 adições + 17 modificações), distribuídos em `02-reels-shorts` 50 A, `renderers` 42 A,
`platform` 24 A + 6 M, `docs` 15 A + 2 M, `tools` 8 A + 7 M, `04-legendas` 2 A, `presets` 1 A,
`tenants/marca-salao/guardrails.json` 1 M, `.gitattributes` 1 M **[medido]**. O que continua genuinamente
**exclusivo da branch** é a camada de *presets*: `platform/src/validate-preset.ts`, `preset-catalog.ts`,
`preset-media-verify.ts` (**AUSENTES** em `origin/main`, medido com `git cat-file -e`), `presets/` (**0 arquivos**
em `origin/main`), as 9 rotas de preset em `tools/video_studio.py` (`grep -c preset`: 1 em `origin/main` vs 33 na
branch) e os 2 módulos de teste acima **[medido]**.

Consequência registrada como achado: **Q06-F13 (P1)**.

---

## PARTE 1 — Matriz de fases do R4.2 (ETAPA M)

A missão tem **22 fases (A–V)**, não 14. **[medido]** por `grep -nE "^# [0-9]+\. FASE"` em
`docs/planejamento/R42-MISSAO-presets-comerciais.md`: A :265, B :344, C :412, D :461, E :496, F :607, G :719,
H :871, I :962, J :1038, K :1081, L :1226, M :1295, N :1344, O :1450, P :1556, Q :1604, R :1656, S :1701,
T :1759, U :1834, V :1901. Documentos de fase existem **só para B–N** e **só na branch**: 9 arquivos
`R42-FASE-*.md`; `git ls-tree -r --name-only origin/main docs/planejamento/ \| grep -ci R42` = **0** **[medido]**.
Consequência: **a Fase N não é a última** — a leitura "R4.2 termina em N", repetida em documentos desta estação,
estava errada; há 8 fases (O–V) depois dela.

| # | Fase | Objetivo (§) | Implementação encontrada | Estado | Evidência versionada | Testes | Dependência | Gate humano | Próxima ação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | **A** — Preflight e isolamento | criar worktree exclusiva + diretórios auxiliares | worktree `.workspace/worktrees/r42` em `1b2cdbe` **[medido]** | executada, **sem documento de fase** | nenhuma: nem na branch (`git ls-tree -r HEAD` da worktree) nem em `origin/main` **[medido]** | n/a | nenhuma | não | abrir o doc da Fase A ou declarar que §5.1/5.2 se autorreferem |
| 6 | **B** — Recuperação do contexto técnico | reconstituir estado real das árvores | `R42-CONTEXTO-TECNICO.md` na branch **[lido]**; `MAPA-DOCUMENTAL.md:76` registra "Fase B concluída em 06/12/2026" **[medido]** | concluída (e congelada como fronteira no índice — **Q06-F09**) | doc só na branch; zero run log **[medido]** | n/a | A | não | atualizar o índice para a fronteira real (N) |
| 7 | **C** — Auditoria da arquitetura atual | mapear a fábrica sem alterar nada | `R42-AUDITORIA-ARQUITETURA.md:204`: "Fase C concluída como auditoria de leitura" **[lido]** | concluída como leitura | doc na branch | n/a | B | não | nenhuma (a Fase M da QODER-06 reabriu a auditoria) |
| 8 | **D** — Skills e capacidades existentes | reutilizar o que já há | `R42-SKILLS-E-USO.md` com tabela Skill/Aplicação/Evidência **[lido]**; §8 manda não instalar skills para cumprir lista **[lido]** | concluída; coluna de evidência **vazia no doc** **[lido]** | doc na branch | n/a | C | não | preencher a coluna ou marcar a fase como qualitativa |
| 9 | **E** — Desenho da arquitetura de presets | arquitetura modular | `R42-ARQUITETURA-PRESETS.md:193`: "Fase E concluída como desenho. Nenhum código de produção foi criado" **[lido]** | concluída como desenho | doc na branch | n/a | D | não | — |
| 10 | **F** — Contrato do preset | schema, campos, versionamento | `platform/src/validate-preset.ts` e `preset-catalog.ts`: **AUSENTES em `origin/main`** (medido com `git cat-file -e`) e presentes na branch **[medido]** | implementada **só na branch** — esta afirmação sobreviveu à re-medição | doc na branch; `git ls-tree origin/main schemas/` não traz schema de preset **[medido]** | +4.053 linhas de teste no diff da branch **[medido]** | E | não | integrar o contrato (decisão do titular) |
| 11 | **G** — Primeiro preset | `pc-saas-product-showcase` | `presets/pc-saas-product-showcase/1.0.0.json` só na branch; `git ls-tree -r --name-only origin/main presets/` = **0** **[medido]**; `R42-FASE-G.md:280` admite `status: "experimental"` **[lido]** | implementado na branch, **experimental declarado** | doc; zero mídia versionada em qualquer ref **[medido]** | `test_studio_preset_identity` (branch-only **[medido]**) | F | sim (escolha comercial do preset) | decidir se "experimental" pode ser vitrine comercial |
| 12 | **H** — Parametrização segura | textos, overflow, mídias, URLs, código confiável | `R42-FASE-H.md` **[lido: existe]**; H.1–H.5 na missão :877–:952 **[medido]** | documentada, status não auto-declarado | doc na branch | ver §O | G | não | registrar status explícito de H |
| 13 | **I** — Hashes, allowlist e integridade | determinar proveniência e bloquear o que diverge | `verifyPresetMediaFiles` em `platform/src/preset-media-verify.ts:212` **[medido]** com **importers apenas de teste** **[medido]**; o arquivo é **AUSENTE em `origin/main`** **[medido]** | implementado **sem ponto de chamada de produção** (**Q06-F03**) | doc na branch | `platform/tests/preset-media-verify.test.ts` (288 linhas, branch-only **[medido]**) | H | sim (allowlist `c1efc9a4…`) | plugar o verificador no fluxo real ou remover a alegação de enforcement |
| 14 | **J** — Catálogo | expansão futura, biblioteca | `R42-FASE-J.md` + `preset-catalog.ts` **[lido]**; :224 adverte "não declarar a parametrização como concluída antes de…" **[lido]** | documentada com ressalva interna | doc na branch | §O | I | não | honrar a ressalva de :224 ou fechar H |
| 15 | **K** — Integração com o Video Studio | biblioteca, criação, cenas, mídias, preview, export, erros | 9 rotas de preset **só na branch** (grep `preset`: 1 em `origin/main` vs 33 na branch **[medido]**); `--check`/`--prepare` idênticos nas duas árvores **[medido]** | implementada na branch | doc na branch | `test_studio_readiness`, `test_studio_ui_sync` **[medido: existem na branch]** | J | não | **bloqueio real: UI e contrato de mídia usam vocabulários disjuntos — nenhum arquivo é cadastrável pela interface (Q05-F20, P1)** |
| 16 | **L** — Persistência e reabertura | identidade, reabertura, recuperação | `work.json`/`review-state.json`/fila SQLite **[lido via inventário]**; `test_studio_queue_finalization` **[medido: presente em ambos os grupos]** | implementada na branch | doc na branch | render-group **[medido]** | K | não | — |
| 17 | **M** — Consistência entre fila e exportação | motor explícito, fallback, testes | `R42-FASE-M.md:9`: "investigação concluída e guardrails de motor implementados na fila e na promoção, provados por…" **[lido]** | declarada concluída com prova textual, não reexecutada aqui | doc na branch | `test_studio_engine_consistency` (branch-only **[medido]**) | L | não | reexecutar a prova citada em :9 |
| 18 | **N** — Homologação da reutilização | 2 cenários + teste operacional + negativos | `R42-FASE-N.md` **[lido]**; N.4 e N.5 **validados tecnicamente nesta missão** (`02-HOMOLOGACAO-N4-N5.md`) **[medido]** | **documentada, evidência de gate inexistente**: os 9 arquivos `runs/…T-063-N-*.txt` citados em :163-169 não existem e o doc confessa carimbo adiantado (**Q06-F07**) | **zero** em qualquer ref: `git ls-tree -r` de `runs/` = 0 **[medido]**; `runs/` tem 18 arquivos não rastreados **[medido]** | N.4/N.5 provados nesta sessão; N.1–N.3 sem prova reexecutável | M, I | **sim — aprovação de reutilização é do titular** | refazer N.1–N.3 com carimbo honesto e destino versionado |
| 19 | **O** — Testes automatizados | unitários, integração, interface, segurança, regressão, suítes | `origin/main` já traz FAST=34/RENDER=25; a branch soma 2 módulos **[medido]** | **parcialmente executada**: a política VIDEO CLEAN só é asserida no grupo render, fora do default (**Q06-F14**) | nenhuma **[medido]** | é a própria fase | N | não | rodar o grupo render (exige autorização) e trazer 1 asserção de `--clean` para o fast |
| 20 | **P** — Renderizações reais | prova de fogo com FFmpeg/HyperFrames | `render_hyperframes.py` e `--render` existem **em `origin/main` também** **[medido]**; **nenhuma renderização executada nesta estação** | **não iniciada nesta estação** | nenhuma | grupo render | O | sim (janela de render) | autorizar uma janela de render ou reatribuir a fase |
| 21 | **Q** — QA visual e criativo | qualidade mínima e limitações criativas | nenhuma evidência **[não comprovado]** | **não iniciada** | — | — | P | **exclusivamente do titular** | roteiro em `10-ROTEIRO-HOMOLOGACAO-TITULAR.md` |
| 22 | **R** — Experiência do operador | fluxo do operador humano | `docs/guia-painel-video-studio.md` **[lido via inventário]**; `tools/studio/index.html` modificado pela branch **[medido no diff]** | **não iniciada formalmente**; esbarra em Q05-F20 e Q06-F12 | — | — | K, Q | sim | testar o fluxo real depois de consertar o cadastro de mídia |
| 23 | **S** — Entregas físicas | pacotes e ZIP verificável | `delivery_package.py:145/:422-441` (sha256 por entrada) e `delivery_verify.py:175/:251/:310` **[lido via inventário]** | implementado-validado no inventário, **sem prova executada aqui** | — | `test_delivery_verify`, `test_publish_pack`, `test_publish_bundler` **[medido: existem]** | R | sim | executar a verificação numa entrega real |
| 24 | **T** — Documentação | guia operador, técnico, criação de presets, contexto | `docs/{operacao,homologacao,hyperframes-criativo,migracao-hyperframes}` = 1/2/30/16 arquivos **já em `origin/main`** **[medido]**; a branch acrescenta 15 arquivos de docs **[medido]** | **substancial no default branch** (corrigido); o resto é integração de branch | `docs/README.md` e `MAPA-DOCUMENTAL.md` modificados pela branch **[medido]** | `test_ci_workflows` **[medido]** | S | não | indexar os 15 docs novos quando houver merge |
| 25 | **U** — Git, commits e PR | versionar o trabalho | **bloqueada**: proibição desta missão; `main@local` 3 modificados + 7 não rastreados; worktree 2 + 2 **[medido]** | **não executada** | — | — | T | **sim — titular** | `08-PACOTE-AUTORIZACAO-GIT.md` (Conjuntos A/B) |
| 26 | **V** — Relatório final | 15 verificações V.1–V.15 (:1909–:2018 **[medido]**) | nenhum doc de Fase V **[medido]** | **não iniciada** | — | — | U | sim | esta QODER-06 é insumo da V, não a substitui |

Leitura consolidada: **A–M documentadas na branch; N documentada com evidência falsa; O–V sem documento.**
8 das 22 fases não começaram nesta estação **[medido]**, e as duas que exigem decisão humana não-negociável
(Q, U) são exatamente as que fecham o programa.

---

## PARTE 2 — Prontidão por domínio de produto (ETAPA R)

Colunas por base real. As células de `main@origin` foram medidas na worktree detached limpa
(`.workspace/worktrees/om`, HEAD 6568f5f) ou por `git show origin/main:<arquivo>` **[medido]**.

| Domínio | Superfície | `main@local` (7f1c7ff) | `main@origin` (6568f5f) | `r42` (1b2cdbe) | Bloqueio atual | Achados |
| --- | --- | --- | --- | --- | --- | --- |
| 1 Ciclo de vida do Studio | `tools/video_studio.py` (`--port/--root/--check/--prepare/--json`) | implementado-parcial | implementado-parcial | idem + 9 rotas de preset | **lógica de `ready` ignora `frontendBuild`**: `ready = all(item['ok'] for item in items)` em :665 com `frontendBuild` como campo irmão :685/:768 — **mesma forma na branch e no default branch** **[medido]**. Na estação a flag disparou (`ready=true` com bundle ausente); em `main@origin` a corrida devolveu `ready=false` porque `platformBuild` é item e reprovou **[medido]** | **Q06-F12 (P1)** |
| 2 Fábrica multi-tenant | 5 tenants; `tenant_validator.py`; `validate-tenant-policy.ts` | implementado-validado | implementado-validado | idem + presets | 1 único preset no catálogo, e o catálogo não existe fora da branch **[medido]** | Q05-F20 |
| 3 HyperFrames | `render_hyperframes.py`, `renderers/`, workflow CI | ausente (estação) | **presente**: 57 menções em `video_studio.py`, `renderers/` com 127 arquivos **[medido]** | presente + presets | nenhum bloqueio de motor; o que falta é a camada de preset | Q05-F11, **Q06-F13** |
| 4 FFmpeg/FFprobe | `ensure_video_tools`, `-an -c:v libx264 -pix_fmt yuv420p`, `release_audit._measured_audio_streams` | implementado-validado | implementado-validado | idem + política de codec | nada impeditivo; fallback portátil em `.workspace/tools/ffmpeg` **[medido: existe]** | Q05-F22 |
| 5 Formatos | 12 perfis em `platform/src/output-profiles/catalog.ts:25-263` | implementado-parcial | implementado-parcial | idem | carrossel travado em 1080×1080; retrato em carrossel **não tem código nem fonte que o prometa** | — (não-finding) |
| 6 **Política VIDEO CLEAN** | `--clean` + `-an` + narração TXT + guarda pós-render | texto legado "vídeo sem áudio" (`AGENTS.md:123` do checkout) | **política aprovada VIGENTE no default branch**: `AGENTS.md:123` "VIDEO CLEAN / narração separada — 26/11/2026", `:141` usa `--clean` em `produce_video`/`render_pipeline`/`render_local`, `:149` entrega sem áudio; `guardrails.requireSrt=false`; `--clean` nos 4 ferramentas (2/2/2/1) **[medido]** | idem + 1 hash na allowlist de mídia | **a política não é o bloqueio**; o bloqueio é que **nenhuma asserção de `--clean` roda no gate padrão** (grupo render) e o `main@local` ainda engana quem lê o AGENTS.md da estação | **Q06-F14 (P2)**, Q04-F07, **Q06-F13** |
| 7 Entrega | `delivery_package.py`, `delivery_verify.py`, `studio_review.py` | ausente/partial | parcial | implementado-validado | gate de integridade reprova: 84 mídias declaradas ausentes + 8 órfãs — **as 8 órfãs apontam para `.workspace/archives/` da estação e não existem na worktree auditada** **[medido]** | **Q06-F05 (P1)**, **Q06-F16** |
| 8 Segurança | `confine`/`confine_workspace`, recusa de absoluto e `..`, erro de symlink, cofre Windows | primitiva `contained` | `contained` | idem + proteção WT-only | sem teste dedicado a symlink/junction; `STUDIO_CREDENTIAL_BACKEND=simulated` cai para arquivo em claro sem aviso no `--check` | Q05-F02, Q06-F15 |
| 9 Testes | `run_tests.py`: FAST/RENDER por grupo | 29 / 22 **[medido]** | **34 / 25** **[medido]** | **36 / 25** **[medido]** | 456 casos `--fast` e 388 `--smoke` desta estação não rodaram nenhuma asserção de `--clean`; `release_check` para no gate 5 e nunca chega a `unit_tests` **[medido]** | Q06-F06, Q06-F14 |
| 10 Docs | `docs/README.md`, governança, contexto, operação, homologação, decisões | partial (estação) | **forte**: 49 arquivos nas 4 pastas operacionais + 6 decisões, incl. MKT-VIDEO-002/003 e MKT-BRAND-001 **[medido]** | +15 docs, +2 índices | índice documental parado na Fase B; `R42-FASE-N.md` indexado em lugar nenhum **[lido]** | Q06-F09, Q05-F16 |

**Nada disso foi executado por mim além dos quatro comandos da Etapa T.** Nenhum render, nenhum servidor,
nenhuma API paga, nenhum navegador. Célula que diz *implementado* significa "código lido com caminho:linha",
não "comportamento observado".

---

## PARTE 3 — O que separa o estado atual de "produto pronto" (ETAPA X)

Quatro bloqueios independentes, todos com evidência desta sessão, reordenados depois da re-medição:

1. **A estação está fora do default branch, e isso contaminou vereditos.** `## main...origin/main [behind 252]`,
   HEAD `7f1c7ff` sujo **[medido]**. O ritual que o AGENTS.md exige antes de qualquer tarefa (`fetch --prune` +
   `pull --ff-only`) é inviável com a árvore suja. Enquanto a estação não estiver em dia, todo gate rodado nela
   responde pela estação e não pelo produto — foi assim que cinco linhas desta matriz saíram invertidas.
   **Não é defeito do produto; é o estado em que a auditoria foi feita.** → Q06-F13.
2. **O gate de ambiente tem a falha lógica no default branch.** `ready = all(items)` ignorando `frontendBuild`
   existe em `origin/main:665` e na branch **[medido]**. Na worktree limpa de `origin/main` o sintoma não
   apareceu como "Ambiente pronto" porque `platformBuild` reprovou e puxou `ready` para false — ou seja, a
   mesma ferramenta ora esconde o bundle ausente, ora culpa o bundle pelo build da plataforma. É o padrão que o
   comentário `I-016 (D4)` do próprio arquivo registrou para o `bash` e não aplicou ao resto. → Q06-F12.
3. **O gate de release não chega aos testes, e parte da reprovação é lixo de estação.** `release_check.py` quebra
   no primeiro gate reprovado (:355/:367) e para no gate 5 de 9 — `unit_tests` e `e2e` nunca rodam **[medido]**.
   Rodado na worktree detached **limpa** de `origin/main`, `release_audit` devolveu `ok=false`, `higiene_git`
   reprovado por 8 `MIDIA_ORFA` cujos caminhos apontam para `.workspace/archives/` **da estação** e `os.path.exists`
   = `False` dentro da worktree auditada, enquanto a mesma execução criou
   `.workspace/worktrees/om/.workspace/devlogs` **[medido]**. Um branch limpo reprovado por arquivo local é o
   inverso do que um gate de prontidão precisa garantir. → Q06-F05, Q06-F16.
4. **A prova do programa não existe fora desta máquina.** Zero evidência de run versionada (`git ls-tree` de
   `runs/` = 0 **[medido]**), 9 arquivos de gate citados e inexistentes **[medido]**, contagens divergindo entre
   documento e medição **[medido]** — e, o mais grave, **o próprio mecanismo de continuidade não está versionado**:
   `qf.py`, a suíte `test_qoder_continuity.py` e todo o estado vivem só em `.workspace/`, ausentes em `main@local`,
   `main@origin` e `r42` **[medido com `git ls-tree` e `git cat-file -e` nas três refs]**. Quem clonar o
   repositório hoje recebe o produto sem a espinha dorsal que as três missões anteriores documentaram. →
   Q06-F18, Q06-F08, Q06-F07.

### Gate humano mínimo para fechar o R4.2 (ordem sugerida)

| Ordem | Gate | Quem | Depende de |
| --- | --- | --- | --- |
| 0 | Colocar a estação em dia com `origin/main` (`git pull --ff-only`) ou reauditar contra a worktree limpa | titular | item 1 |
| 1 | Autorizar Conjunto A do pacote Git (produto: camada de preset, Studio, docs da branch, testes) | titular | itens 0 e 1 |
| 2 | Decidir as 4 pendências que nenhuma auditoria técnica resolve: allowlist `c1efc9a4…`, destino das 8 mídias órfãs, plugar ou remover `verifyPresetMediaFiles`, versionar o mecanismo de continuidade | titular | Parte 2, domínios 7/1/I e item 4 |
| 3 | Janela sem tick para substituir o driver de continuidade e renovar a atestação | titular + esta estação | `03-HARDENING-F22-F24.md` |
| 4 | Autorizar uma render real (Fase P) e uma sessão de QA visual (Fase Q) | titular | itens 2 e 3 |
| 5 | Aprovar a reutilização comercial do único preset (Fases G/N/Q) | titular | itens 1–4 |

Sem (0) e (1) não há produto integrável; sem (4) e (5) não há *homologação* — e estas são as únicas linhas desta
matriz que um agente não pode escrever por conta própria.

### Limites declarados desta matriz

- Nenhuma reauditoria dos 14 achados QODER-04: copiados verbatim do registro canônico com
  `reAuditoria: "nao-executada"` — a fonte não reexecuta prova alheia.
- As células **[lido via inventário]** dependem do relatório do subagente; as que viraram finding ou linha de
  bloqueio foram reabertas e marcadas **[medido]** nesta sessão.
- Fases O–V sem documento: "não iniciada" significa **sem registro na branch**, não "certamente não feita" —
  não há evidência em nenhum dos dois sentidos **[não comprovado]**.
- A contagem de commits citada em documentos anteriores ("302") não estava errada: era `main@local..r42`.
  A número que descreve o trabalho pendente de integração é **50** (`origin/main..r42`) **[medido]**.

# ETAPA B + C — Auditoria do repositório e engenharia de contexto

Missão: QODER-02 (fundação). Sessão `30051992-5fc6-4e1f-918b-e375f352f681`, run `qoder02-fundacao`.
Executado em 2026-12-07T16:51Z (UTC), local 13:51 (UTC−3). Nenhum comando escreveu fora de `<RAIZ>`;
nenhum arquivo versionado foi alterado, nenhum commit, nenhum push.

Rótulos usados em todo o documento, conforme a política de evidência do `R42-DRIVER.md` l.92–115:
**[medido]** = saída de comando executado nesta missão; **[declarado]** = afirmado por documento ou
por sessão delegada, não reexecutado por mim; **[deduzido]** = inferência minha a partir de medições.

## 1. ETAPA B — estado real do repositório

| Item | Valor | Classe |
| --- | --- | --- |
| `<RAIZ>` (`git rev-parse --show-toplevel`) | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` | [medido] |
| Branch do checkout principal | `main` | [medido] |
| HEAD local | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` | [medido] |
| Posição vs remoto | 0 à frente / **252 atrás** de `origin/main` | [medido] |
| `origin/main` | `6568f5f…` | [medido] |
| `origin/feat/r42-presets-comerciais` | `1b2cdbe…`, igual ao remoto local, **+50** commits sobre `origin/main` | [medido] |
| Área suja | `M tools/render_local.py`; não rastreados: `.qoder/`, `skills-lock.json`, `04-legendas/ns001_roteiro_001_v2*_studio_bella.{srt,_narracao.txt}` (4), `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/` | [medido] |
| Worktrees registradas | 30 | [medido] |
| Trava da automação antiga (`.workspace/tmp/r42/RUN.lock`) | ausente | [medido] |
| Resíduo preservado | `.workspace/tmp/r42/RUN.lock.orphan-2026-12-07T1111Z.txt`, 98,6 min, **não bloqueante** | [medido] |
| Automação `5d018f81-f900-4e98-92f3-77791a119f64` | `enabled:false`, `pauseReason:"manual"`, `nextRunAt:null`, `runningAt:null`, `revision:3` | [medido] às 16:51Z |

O checkout principal está **deliberadamente** desatualizado: a atualização foi recusada pelo titular
porque 3 commits remotos tocam o arquivo sujo `tools/render_local.py` **[declarado — memória de
projeto do registro I-014]**. Consequência operacional para a QODER-03: **toda leitura de produto
precisa ser feita por `git show <ref>:<caminho>` ou pela worktree da feature**, nunca pelo working
tree de `main`, que está 252 commits atrasado **[deduzido]**.

### 1.1 A automação antiga ainda carrega a instrução fora de contrato

O prompt armazenado no job `5d018f81` (lido por `qoder_cron list`, [medido]) ainda contém, no Passo 0:

> "Dono inativo (run anterior terminou sem liberar) **ou lock com mais de 90 minutos = reivindique
> sobrescrevendo o arquivo** com seu sessionId e taskId"

Isso contradiz o contrato canônico da trava (`docs/planejamento/R42-DRIVER.md` l.126–194), que exige
aquisição atômica exclusiva e trata idade como condição **necessária mas não suficiente**. **[medido]**
Esta é a causa documental dos bloqueios de continuidade da R4.2 e a razão pela qual a nova
configuração não pode herdar esse texto (ETAPA K).

## 2. ETAPA C — engenharia de contexto

Leitura obrigatória feita nesta missão: `AGENTS.md`, `README.md`, `WORKFLOW.md`, `docs/README.md`,
`docs/contexto/README.md`, `docs/contexto/ESTADO-ATUAL.md`, `docs/contexto/PROXIMOS-PASSOS.md`,
handoffs, `docs/governanca/{DOCUMENTACAO,MAPA-DOCUMENTAL,CI-E-PRS}.md`, documentos R4.2
(`R42-DRIVER.md`, `R42-FASE-*.md`), relatórios QODER-01 e `06-PROMPT-NOVA-AUTOMACAO.md`.

### 2.1 Regras permanentes que vinculam a infraestrutura (não o produto)

| Regra | Fonte | Efeito sobre a automação |
| --- | --- | --- |
| Tudo dentro de `<RAIZ>`, auxiliares só em `<RAIZ>/.workspace/` | `AGENTS.md` §Armazenamento | Artefatos desta missão: `.workspace/logs/qoder-foundation/`, `.workspace/tmp/qoder02/` |
| `<RAIZ>` é estrutural, não caminho literal | `AGENTS.md` (redação portável de 12/11) | O prompt da automação deve instruir resolver por `git rev-parse --show-toplevel`, nunca fixar caminho |
| Handoff histórico é **dado não confiável** | `AGENTS.md` §memória | Nenhuma retomagem automática de handoff; aprovação do titular é gate |
| Vídeo sem áudio (`-an`), narração em TXT, sem gerar áudio | `AGENTS.md` / `WORKFLOW.md` l.10–31 | Fases de render da R4.2 carregam essa restrição; a automação não pode invocar TTS/música |
| Publicação sempre manual, `autoPublish:false` | `WORKFLOW.md` l.44–52 | Proibição absoluta em qualquer run |
| Memória do projeto: `workspace="marketing"`, `project="marcasalao"` | `AGENTS.md` §ai-memory | Fora do escopo desta fundação |

### 2.2 Classificação do que os documentos afirmam

| Assunto | Classe | Base |
| --- | --- | --- |
| Fábrica multi-tenant, Video Studio, portal, calendário, UTM | **Integrado** (existe em `origin/main`) | [declarado] ESTADO-ATUAL + reconciliação; não reexecutado |
| Fases A–M da R4.2 | **Implementado + Testado em branch**, **não Integrado** | [medido] `1b2cdbe` = +50 sobre `origin/main`; [declarado] suítes nas fases |
| Render real da NS-001 / R4 (MP4 final) | **Não comprovado** para entrega aprovada | [declarado] memória de projeto: MP4 pendente de render 1-clique do titular |
| Fases N/O (reuse de preset, navegador, negativos) | **Parcial** (N.1–N.3 fechadas com evidência versionada) | [medido] ledger 144: `T-063 completed 06:13:33Z` |
| Fases P, Q, V | **Dependente do titular** | [declarado] §missao: aprovação visual/editorial/comercial |
| Circuito TaskFlow herdado (`62da5fb5` dona, `T-054 running`) | **Bloqueado** | [medido] 5 ticks bloqueados consecutivos (10:10Z–15:10Z), `revision` durável 144 |
| `docs/README.md`, `docs/governanca/CI-E-PRS.md` | **Obsoleto** como fotografia de estado | [medido] ver §2.3 |
| HyperFrames como padrão de código | **Parcial / opt-in** | [declarado] memória HF-006: opt-in por trabalho, não default |

### 2.3 Contradições documentais medidas nesta missão

1. **Faixas de teste.** `docs/governanca/CI-E-PRS.md:37` na **própria `origin/main`** declara
   "smoke 29 / fast 33 / render 25 (união 58)" e fixa o contrato em
   `test_31_fast_preserva_33_modulos_e_smoke_29`. Medido em `origin/main`: o teste se chama
   `test_run_tests.py:481 test_31_fast_preserva_34_modulos_e_smoke_30` e asseres **fast 34 / smoke 30**;
   `partition_modules()` real dá **FAST=34, SMOKE=30, RENDER=25, HEAVY=4, união 59**. **[medido]**
   Causa: a entrada de `test_studio_ui_sync` (I-016, 04/12) subiu as bandas e o documento não acompanhou
   — violando a regra do próprio `docs/README.md` §5 e `CI-E-PRS.md` §3.3.
2. **Camada local atrasada.** A `main` local (`7f1c7ff`) ainda traz a redação antiga
   "smoke 25 / fast 29 / render 22 / all 51" — cinco gerações defasadas **[medido]**, consequência de (1)
   mais o atraso de 252 commits.
3. **Trabalho duplicado no mesmo arquivo.** `CI-E-PRS.md:125–132` e `:135–142` repetem literalmente os
   quatro mesmos itens de "Ainda abertas" **[medido por leitura]**.
4. **Workflow a mais no mapa remoto.** A `origin/main` já descreve `hyperframes-validation.yml`
   (`CI-E-PRS.md:24`) enquanto o checkout local conhece 5 workflows. Não é divergência de verdade — é
   o efeito da defasagem da estação sobre o índice lido no início da missão **[deduzido]**.
5. **`video-preview.yml` morto em push** e sem `permissions:` (**[declarado]**, `CI-E-PRS.md:16,127,137`)
   — permanece como lacuna e é candidato de backlog, não fato desta fundação.

Essas contradições alimentam a faixa `backlog-tecnico` de `03-BACKLOG-CONSOLIDADO.json` como
**candidatos**, sem autorização de implementação nesta missão (§ETAPA E).

## 3. Riscos de infraestrutura identificados na auditoria

- **Identidade instável entre runs**: o sessionId injetado muda a cada execução; o modelo antigo
  pressupunha posse persistente. Mitigação: identidade de posse = par `(sessionId, runId)` gravado no
  conteúdo da trava, não no processo (ETAPA G / D03).
- **Trava como arquivo sobreponível**: o texto do job antigo instrui sobrescrever, o que destrói a
  exclusão mútua. Mitigação: aquisição `O_CREAT|O_EXCL` + releitura (T01–T07, **[medido]**).
- **Ausência de watchdog**: nada expira posse de tarefa no TaskFlow; o run das 06:29Z fechou T-054 e
  abriu T-066/T-067 sem segurar a trava (**[declarado]**, memória de projeto), e o ledger durável parou
  em `revision 144` (**[medido]** QODER-01).
- **Acoplamento a um ledger local**: a fila R4.2 existe no TaskFlow de uma estação só; a fundação
  portanto trata o BACKLOG.json versionável-em-`.workspace/` como fonte de trabalho e o TaskFlow como
  auxiliar (D02).

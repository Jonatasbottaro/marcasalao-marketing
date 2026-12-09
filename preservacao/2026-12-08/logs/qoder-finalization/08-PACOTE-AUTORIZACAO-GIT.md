# 08 — Pacote de autorização Git (QODER-06, ETAPA Y)

Este documento **não autoriza nada por si só**. Nada foi commitado, movido, renomeado, publicado ou enviado a
qualquer remoto nesta missão (§4 da PROMPT MASTER proíbe commit, push, merge, PR, alteração da main e exclusão de
worktrees ou branches). Ele existe para que uma única decisão do titular produza o menor risco possível.

Estação: `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` **[medido]** por
`git rev-parse --show-toplevel`.

## Estado medido das três árvores

| Árvore | HEAD | Suja? | Conteúdo da sujeira **[medido]** |
| --- | --- | --- | --- |
| `main@local` (checkout principal) | `7f1c7ff` | **sim** | 3 rastreados modificados + 9 caminhos não rastreados (12 linhas de `git status --porcelain -uall`) |
| `.workspace/worktrees/r42` (`feat/r42-presets-comerciais`) | `1b2cdbe` | **sim** | 2 rastreados modificados (+31 linhas) + 2 não rastreados (63.268 bytes de provas) |
| `.workspace/worktrees/om` (`origin/main`, detached) | `6568f5f` | **não** | `git status --porcelain -uall` vazio **[medido]** — a worktree de re-medição foi criada limpa e **continua limpa** para o Git. A corrida do `release_audit` criou `<worktree>/.workspace/devlogs` dentro dela (Q06-F16); esse diretório está **pendente de remoção** junto com a worktree, no fechamento da missão, via `git worktree remove` + `prune` |

Base de comparação correta: `origin/main` = `6568f5fe` (2026-12-05T20:52:14-03:00), e `main@local` está
**252 commits atrás** **[medido]**. Delta real de integração: `origin/main..feat/r42` = **50 commits**,
159 arquivos, +25.016 / −20 **[medido]** (não os 302 que circulavam, medidos contra a estação atrasada).

---

## CONJUNTO A — Produto (o que produz artefato para o Marca Salão)

### A.1 — `main@local`: correção de range de cor no render com legenda

| Campo | Valor **[medido]** |
| --- | --- |
| Arquivo | `tools/render_local.py` |
| Diff | 8 linhas (`+7 / −1`), blob `5b59a0e` → `8890605` |
| Conteúdo | `build_filter_graph`: a legenda queimada (`subtitles=…`) passava a ser o último filtro antes de `[vfinal]`, e o libass remarca o quadro como full-range (`yuvj420p`); no FFmpeg 9 o `format=yuv420p` isolado não converte o range. A mudança insere `scale=out_range=limited` **depois** do filtro de legenda e só então `format=yuv420p` |
| Autoria | **não comprovada nesta sessão** — o arquivo não foi tocado por esta missão; mtime `2026-11-25T09:34:58Z`, ou seja, ~13 dias antes |
| Risco de commitar | baixo e técnico: mexe só no caminho de legenda queimada (modo legado, não `--clean`) |
| Validação exigida antes do commit | rodar `python tools/run_tests.py --group render` (o teste de render local está no grupo render **[medido: `run_tests.py:125`]**), o que exige autorização de render — §4 não a concedeu |
| Recomendação | **não** commitar junto com o restante; é uma mudança de pipeline de cor que precisa de uma entrega verificada com `ffprobe` (política VIDEO CLEAN exige inspeção de faixas) |

### A.2 — `main@local`: portal de revisão (5 registros reprovados para "ausente")

| Campo | Valor **[medido]** |
| --- | --- |
| Arquivos | `05-review-portal/index.html` (+−110 linhas), `05-review-portal/portal-data.json` (+−110), blobs `eb7ce7c` → `eabea77` |
| Conteúdo | 5 entradas passaram de `"status": "gerado"` para `"status": "ausente"`, com `generatedAt`, `byStatus`, `qaOk`, `fatigueAlerts` e `reconciliados` anulados |
| mtime | `2026-12-08T03:34:35Z` — **dentro da janela desta missão**, mas **nenhum comando desta sessão escreveu nesses arquivos** (esta missão só leu, e gravou em `.workspace/`) |
| Autoria | **[não comprovado]** — o concorrente mais provável é a automação agendada ou outra estação; o `04-BACKLOG-DESTRAVAMENTO.json` desta missão registra o tick que esta sessão consumiu (Q06-F11) |
| Risco | **alto se commitado às cegas**: o portal é a interface de aprovação humana; registrar "ausente" o que foi gerado faz o titular reprovar trabalho que existe |
| Recomendação | **não autorizar commit antes de reconciliar**: conferir se as mídias dessas 5 entradas existem em disco (o mesmo padrão de Q06-F05 — 84 `MIDIA_AUSENTE` + 8 `MIDIA_ORFA`), e reexecutar o gerador do portal. Se a anotação "ausente" estiver certa, é evidência nova; se estiver errada, é regressão de ferramenta |

### A.3 — `main@local`: trabalho editorial NS-001 sem versionar

| Caminho | Bytes **[medido]** | Natureza |
| --- | --- | --- |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/INDICE-ENTREGA.md` | 5.504 | entrega editorial — **produto** |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/pedido-editorial-v2.video-request.json` | 7.925 | VideoRequest — **produto** |
| `04-legendas/ns001_roteiro_001_v2_studio_bella.srt` / `_narracao.txt` | 1.073 / 1.542 | mtime `2026-11-25T06:43Z` |
| `04-legendas/ns001_roteiro_001_v21_studio_bella.srt` / `_narracao.txt` | 1.073 / 1.542 | mtime `2026-11-25T12:11Z` |

Estes 6 arquivos são **exatamente o tipo de conteúdo que o AGENTS.md proíbe deixar só numa estação**: são
entregáveis (roteiro de narração + SRT + índice de entrega + pedido), estão fora do Git desde 25/11 e um clone
novo não os recebe **[lido: AGENTS.md "Git e portabilidade"]**. Os dois pares `.srt`/`_narracao.txt` têm
conteúdos de 1.073/1.542 bytes iguais entre si (`v2` e `v21`) **[medido]** — verificar se são versões reais ou
cópia antes de versionar os dois.

### A.4 — `r42`: guarda de subtipo de mídia + provas de UI

| Item | Valor **[medido]** | Natureza |
| --- | --- | --- |
| `platform/src/preset-media-verify.ts` | +11 linhas: novo código `PRESET_MEDIA_SUBTYPE_MISMATCH` e a tabela `PRESET_MEDIA_SUBTYPE_EXTENSIONS` (png/jpeg/webp). Fecha A-04: "um JPEG nomeado `.png` passava" | produto — endurecimento do gate de mídia |
| `platform/tests/preset-media-verify.test.ts` | +20 linhas de teste para o mesmo caso | teste |
| `tools/ci_studio_preset_flow_ui_proof.py` | 31.123 bytes, não rastreado | prova de fluxo pela interface |
| `tools/ci_studio_preset_negative_proof.py` | 32.145 bytes, não rastreado | prova de casos negativos |
| Aviso do Git | `LF will be replaced by CRLF` nos dois arquivos `platform/` | se o commit ocorrer, os blobs mudam de finalizador; conferir com `git diff --check` antes |

Observação que a medição impõe: a guarda A-04 existe **só na worktree**, ainda não está no branch `1b2cdbe`, e o
módulo que a contém (`preset-media-verify.ts`) **não tem ponto de chamada de produção** (**Q06-F03**). Versão-la
não ativa nada.

---

## CONJUNTO B — Infraestrutura, memória e configuração

| Item | Situação **[medido]** | Recomendação |
| --- | --- | --- |
| `.qoder/skills/web-design-guidelines/SKILL.md` (2.077 B) + `references/command.md` | skills instaladas pela ferramenta dentro do checkout | decisão do titular: versionar (as outras estações recebem) ou ignorar localmente. **Não** mexer no `.gitignore` versionado só para acomodar (§AGENTS.md) |
| `skills-lock.json` (298 B) | lock de skills | acompanha a decisão acima; versionar os dois juntos ou nenhum |
| `<RAIZ>/.workspace/**` inteiro (motor `qf.py`, suíte `test_qoder_continuity.py`, `state/`, `logs/`, `worktrees/`) | **fora do Git por desenho** e é onde vive 100% do mecanismo de continuidade → **Q06-F18 (P1)** | **este é o item que precisa de decisão, não de commit**: escolher destino versionado (`tools/continuity/` ou outro) e mover com `git add`, preservando a regra "evidência necessária em outra estação não pode ficar só em `.workspace/`" |
| `C:/Users/Usuario/AppData/Local/Temp/audit_all_16b.json` | arquivo de auditoria de outra missão **fora de `<RAIZ>`**, citado em Q04-F13 | **não versionar**; esta missão **não moveu nem excluiu** o arquivo — §4 não autoriza operar fora de `<RAIZ>`. Decisão do titular: realocar para `.workspace/archives/` ou descartar, com autorização explícita |
| worktrees registradas nesta estação: **31 antes da limpeza** = checkout principal + 30 aninhadas em `.workspace/worktrees/` (`hf001 hf004 hf005 hf006 i001 i001-pr40 i005 i006-compat i006-docs i006-post48 i006-pr49 i006-rec41 i008-stack i009-tree i010-main i011-s47 i041-tree n001 n003 n004 ns001-hf-v11 ns001-v29 ns001-v291 ns001v2 om op24 op26 r4 r41 r42`) → **30 depois** de remover a `om` criada por esta missão | `git worktree list --porcelain` **[medido]** nas duas situações. As pastas `salao02-identidades/` e `tmp/` existem sob `.workspace/worktrees/` **sem** registro de worktree **[medido]** — não foram criadas por esta missão e não foram tocadas | remover **somente** com `git worktree remove` + `prune`; nunca `rm -rf` (a branch vive no `.git` principal). Correção honesta: esta linha citava antes as worktrees `slice05`, `qoder03` e `qf`, que **não aparecem em nenhuma medição desta missão** — eram nomes presumidos, não medidos. Quem precisar de uma área deve re-listar antes de agir |
| automações (Development Agent, Quality Agent, tick agendado) | o tick das 03:40Z foi consumido por esta sessão (Q06-F11); `BLOCKERS.json` tem 3 bloqueios com `consecutive=1` e circuito CLOSED **[medido]** | pausar **antes** de qualquer commit que altere `tools/` usados pelo driver; a renovação de atestação depende disso |

---

## Sequência mínima segura (se o titular autorizar)

1. **Alinhar a estação** — `git fetch origin --prune` + `git pull --ff-only`. Com a árvore suja isso falha:
   primeiro `git stash -u` **com tag única** (não usar `git stash`/`pop` nus, conforme AGENTS.md) ou commitar
   A.1/A.2 com decisão tomada.
2. **Reconciliar o portal (A.2)** antes de versionar — é a única modificação cuja autoria esta sessão não prova.
3. **Versionar A.3** (os 6 entregáveis NS-001) — produto puro, sem dependência de gate.
4. **Versão-la A.4 no branch** e decidir **conjuntamente** o gate de mídia (Q06-F03), senão o código novo continua órfão.
5. **Decidir B** (destino do mecanismo + skills) — é o que resolve Q06-F18.
6. Só então falar em merge/PR de `feat/r42-presets-comerciais` (50 commits sobre `origin/main`).

## O que este pacote **não** faz

- Não escolhe se a branch deve ser integrada: §4 proíbe merge e alteração da main, e Q05-F11 é decisão de produto.
- Não autoriza render real, publicação de conteúdo, agendamento de campanha nem consumo de API paga.
- Não declara aprovado nada que exija homologação humana (Q05-F05 atestação, Q05-F06 watchdog, Q05-F19 watcher
  legado, Q05-F20/Q06-F12 gates de ambiente, Q06-F03 allowlist, Q06-F05 mídias órfãs, Q06-F08 evidência de run,
  Q06-F13 base da estação, Q06-F18 mecanismo não versionado).
- Não remove nem move nenhum arquivo existente; toda ação acima depende de autorização explícita.

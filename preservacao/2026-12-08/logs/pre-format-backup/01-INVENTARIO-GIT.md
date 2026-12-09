# 01 — Inventário Git (MKT-BACKUP-01)

- Gerado em: `2026-12-09T00:52:16Z` por comando, a partir de saída real (não transcrito à mão).
- Raiz: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`

## Referência oficial

```
origin	https://github.com/Jonatasbottaro/marcasalao-marketing.git (fetch)
origin	https://github.com/Jonatasbottaro/marcasalao-marketing.git (push)
```

## Estado do checkout principal

```
branch: main
HEAD:   7f1c7ffd9d197e380c6a77a239a1a234d18bda57
origin/main: 6568f5fea6ce06ee35d98abaf50d990f2cf5ce27
main vs origin/main: ahead=0 behind=252
```

## Status (working tree do checkout principal)

```
 M 05-review-portal/index.html
 M 05-review-portal/portal-data.json
 M tools/render_local.py
?? .qoder/
?? 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/
?? 04-legendas/ns001_roteiro_001_v21_studio_bella.srt
?? 04-legendas/ns001_roteiro_001_v21_studio_bella_narracao.txt
?? 04-legendas/ns001_roteiro_001_v2_studio_bella.srt
?? 04-legendas/ns001_roteiro_001_v2_studio_bella_narracao.txt
?? skills-lock.json
```

## Stashes

```
(vazio = nenhum stash)
```

## Tags

```
v0.1-demo-link-agendamento
```

## Git LFS

```
git-lfs/3.7.1 (GitHub; windows amd64; go 1.25.1; git b84b3384)
git version 2.52.0.windows.1

Endpoint=https://github.com/Jonatasbottaro/marcasalao-marketing.git/info/lfs (auth=none)
LocalWorkingDir=C:\Users\Usuario\Documents\GitHub\marcasalao-marketing
LocalGitDir=C:\Users\Usuario\Documents\GitHub\marcasalao-marketing\.git
LocalGitStorageDir=C:\Users\Usuario\Documents\GitHub\marcasalao-marketing\.git
LocalMediaDir=C:\Users\Usuario\Documents\GitHub\marcasalao-marketing\.git\lfs\objects
LocalReferenceDirs=
TempDir=C:\Users\Usuario\Documents\GitHub\marcasalao-marketing\.git\lfs\tmp
ConcurrentTransfers=8
TusTransfers=false
--- .gitattributes ---
# Artefatos textuais da entrega R002: bytes estaveis entre checkouts (LF).
# Precedente: platform/.gitattributes (exemplos e scripts de gate).
04-legendas/*.srt text eol=lf
04-legendas/*_narracao.txt text eol=lf
tools/r002/*.json text eol=lf
02-reels-shorts/r002-agenda-ficticia/manifest.json text eol=lf
02-reels-shorts/**/*.srt text eol=lf
02-reels-shorts/**/*_narracao.txt text eol=lf
02-reels-shorts/**/*.json text eol=lf
docs/fixtures/*.json text eol=lf
schemas/*.json text eol=lf
tenants/**/*.json text eol=lf
04-legendas/pacotes-publicacao/**/*.json text eol=lf
04-legendas/pacotes-publicacao/**/*.md text eol=lf
# Etapa 4: artefatos gerados (portal de revisao e calendario editorial) — bytes estaveis entre estacoes.
05-review-portal/**/*.json text eol=lf
05-review-portal/**/*.html text eol=lf
05-review-portal/**/*.md text eol=lf
04-legendas/calendario-editorial.* text eol=lf
04-legendas/matriz-utm-consolidada.csv text eol=lf
# Etapa 5: stories/carrosseis, entregas multi-tenant e docs — bytes estaveis entre estacoes.
01-insta-stories/deliveries/**/*.json text eol=lf
01-insta-stories/deliveries/**/*.md text eol=lf
01-insta-stories/deliveries/**/*.csv text eol=lf
01-insta-stories/deliveries/**/*.srt text eol=lf
01-insta-stories/deliveries/**/*.html text eol=lf
02-reels-shorts/deliveries/**/*.md text eol=lf
02-reels-shorts/deliveries/**/*.csv text eol=lf
02-reels-shorts/deliveries/**/*.html text eol=lf
docs/**/*.md text eol=lf
docs/**/*.json text eol=lf
# Etapa 5B: qualquer entrega multi-tenant (01/02/03) — LF incondicional.
**/deliveries/**/*.json text eol=lf
**/deliveries/**/*.md text eol=lf
**/deliveries/**/*.csv text eol=lf
**/deliveries/**/*.srt text eol=lf
**/deliveries/**/*.html text eol=lf
.workspace/devlogs/**/*.md text eol=lf
--- ponteiros LFS versionados ---
```

## Branches locais: upstream, ahead/behind

```
BRANCH                                         HEAD       AHEAD    BEHIND                                           UPSTREAM
codex/hf006-hyperframes-production-consolidation 68761d8    0        0                                                origin/codex/hf006-hyperframes-production-consolidation
codex/hf006-trilha-a                           fa01593    0        0                                                origin/codex/hf006-trilha-a
codex/hyperframes-core-migration               fc6e707    0        0                                                origin/codex/hyperframes-core-migration
codex/hyperframes-creative-hf004               4255504    0        0                                                origin/codex/hyperframes-creative-hf004
codex/hyperframes-hardening-hf005              d9182ce    0        0                                                origin/codex/hyperframes-hardening-hf005
codex/i005-queue-liveness                      07b9462    0        0                                                origin/codex/i005-queue-liveness
codex/i015-homologacao-operacional             cdd8663    0        0                                                origin/codex/i015-homologacao-operacional
codex/n003-operational-readiness               66ce21b    17       50                                               origin/codex/n003-operational-readiness
codex/n004-campaign-readiness                  a24ec84    0        0                                                origin/codex/n004-campaign-readiness
codex/nightly-consolidation-20261130           577f63a    0        0                                                origin/codex/nightly-consolidation-20261130
codex/ns001-hf-v11-visual-refinement           fc98bb8    0        0                                                origin/codex/ns001-hf-v11-visual-refinement
codex/ns001-v29-controlled-production          4482124    0        0                                                origin/codex/ns001-v29-controlled-production
codex/ns001-v291-visual-refinement             ea9e226    0        0                                                origin/codex/ns001-v291-visual-refinement
codex/operacao-resultado-24                    2bb1414    0        0                                                origin/codex/operacao-resultado-24
codex/operacao-resultado-26                    3cf2fdc    0        0                                                origin/codex/operacao-resultado-26
docs/i006-consolidacao                         b026efd    0        49                                               origin/docs/i006-consolidacao
docs/i013-pr50-reconcile                       2337ef9    0        0                                                <nenhum>
docs/i016-d1-bash-portatil                     da059fb    0        0                                                origin/docs/i016-d1-bash-portatil
docs/i016-registro-merge-53                    f6553e8    0        0                                                origin/docs/i016-registro-merge-53
docs/i016f-fechamento-homologacao              3a454b1    0        0                                                origin/docs/i016f-fechamento-homologacao
docs/i016f-fechamento-pos-merge                895da82    0        0                                                origin/docs/i016f-fechamento-pos-merge
feat/hf-first-01-studio-functional             f60a960    15       0                                                origin/feat/r42-presets-comerciais
feat/ns001-studio-bella-v2                     1efecbb    0        0                                                origin/feat/ns001-studio-bella-v2
feat/r4-primeira-campanha-piloto               eb9c826    0        0                                                origin/feat/r4-primeira-campanha-piloto
feat/r41-refinamento-motion-comercial          de12835    0        0                                                origin/feat/r41-refinamento-motion-comercial
feat/r42-presets-comerciais                    1b2cdbe    0        0                                                origin/feat/r42-presets-comerciais
fix/i014-astryx-console-location               e0945c3    0        0                                                origin/fix/i014-astryx-console-location
i012-pr41                                      6401bf3    0        0                                                origin/codex/n003-operational-readiness
integration/i006-pr41-reconcile                0899ac7    1        61                                               origin/main
integration/qoder-continuity                   6568f5f    0        0                                                origin/main
integration/r42-consolidation                  1b2cdbe    0        0                                                <nenhum>
main                                           7f1c7ff    0        252                                              origin/main
sim/i006-compat                                7c07539    0        0                                                <nenhum>
```

## Publicação: HEAD local já existe em alguma ref remota?

```
codex/hf006-hyperframes-production-consolidation head=68761d8  publicado (contido em origin)
codex/hf006-trilha-a                           head=fa01593  publicado (contido em origin)
codex/hyperframes-core-migration               head=fc6e707  publicado (contido em origin)
codex/hyperframes-creative-hf004               head=4255504  publicado (contido em origin)
codex/hyperframes-hardening-hf005              head=d9182ce  publicado (contido em origin)
codex/i005-queue-liveness                      head=07b9462  publicado (contido em origin)
codex/i015-homologacao-operacional             head=cdd8663  publicado (contido em origin)
codex/n003-operational-readiness               head=66ce21b  SÓ-LOCAL (não contido em nenhuma ref remota)
codex/n004-campaign-readiness                  head=a24ec84  publicado (contido em origin/codex/n004-campaign-readiness)
codex/nightly-consolidation-20261130           head=577f63a  publicado (contido em origin)
codex/ns001-hf-v11-visual-refinement           head=fc98bb8  publicado (contido em origin)
codex/ns001-v29-controlled-production          head=4482124  publicado (contido em origin/codex/ns001-v29-controlled-production)
codex/ns001-v291-visual-refinement             head=ea9e226  publicado (contido em origin/codex/ns001-v291-visual-refinement)
codex/operacao-resultado-24                    head=2bb1414  publicado (contido em origin)
codex/operacao-resultado-26                    head=3cf2fdc  publicado (contido em origin)
docs/i006-consolidacao                         head=b026efd  publicado (contido em origin)
docs/i013-pr50-reconcile                       head=2337ef9  publicado (contido em origin)
docs/i016-d1-bash-portatil                     head=da059fb  publicado (contido em origin)
docs/i016-registro-merge-53                    head=f6553e8  publicado (contido em origin)
docs/i016f-fechamento-homologacao              head=3a454b1  publicado (contido em origin)
docs/i016f-fechamento-pos-merge                head=895da82  publicado (contido em origin)
feat/hf-first-01-studio-functional             head=f60a960  SÓ-LOCAL (não contido em nenhuma ref remota)
feat/ns001-studio-bella-v2                     head=1efecbb  publicado (contido em origin)
feat/r4-primeira-campanha-piloto               head=eb9c826  publicado (contido em origin/feat/r4-primeira-campanha-piloto)
feat/r41-refinamento-motion-comercial          head=de12835  publicado (contido em origin/feat/r41-candidato-c-motion-comercial)
feat/r42-presets-comerciais                    head=1b2cdbe  publicado (contido em origin/feat/r42-presets-comerciais)
fix/i014-astryx-console-location               head=e0945c3  publicado (contido em origin)
i012-pr41                                      head=6401bf3  publicado (contido em origin)
integration/i006-pr41-reconcile                head=0899ac7  SÓ-LOCAL (não contido em nenhuma ref remota)
integration/qoder-continuity                   head=6568f5f  publicado (contido em origin)
integration/r42-consolidation                  head=1b2cdbe  publicado (contido em origin/feat/r42-presets-comerciais)
main                                           head=7f1c7ff  publicado (contido em origin)
sim/i006-compat                                head=7c07539  SÓ-LOCAL (não contido em nenhuma ref remota)
```

## Commits exclusivos das branches não publicadas

```
--- codex/n003-operational-readiness (vs origin/codex/n003-operational-readiness): 17 commits exclusivos
66ce21b docs(n003): remove caminhos de estacao dos documentos e registra a revalidacao em arvore limpa
5eb105c docs(n003): corrige a linha em branco no EOF de CI-E-PRS e registra a ausencia de tool de checks no MCP
b685e37 docs(n003): esclarece que docs/** esta no filtro do gate de render, entao falta leitura e nao expectativa
44e140b docs(n003): amplia o registro de cobertura aos tres commits documentais sem leitura de checks
ccc91cd docs(n003): registro do job Ubuntu concluido e da cota REST que deixou os commits documentais sem leitura
07ff395 docs(n003): registra a head publicada documental e a co-tenancia da worktree no fechamento
1e03673 docs(n003): fecha o relatorio A-T, os gates do head final e a lacuna de cobertura de push
6e8c125 fix(ci): eleva o teto do render para a duracao medida do proprio job
86157c5 test(studio): escopa a assercao de conflito ao projeto e registra o gate 7 medido
ebc07da docs(auditorias): registra o fechamento medido de N-003 e o parecer da PR #40
0c15373 docs(auditorias): re-verifica a NS-001 na API e ordena o pacote de decisao (N-003)
768cb2b fix(audit): confere a faixa de audio no arquivo, nao so no manifesto
cb4f1c5 test(contracts): restringe os schemas ao vocabulario que o interpretador executa
df7283e docs(auditorias): registra N-003 CP-04, CP-03/CP-05 e CP-08
3002bca ci: da teto de tempo a todos os workflows e permissions ao video-preview
59c3319 test(studio): cobre matriz responsiva de 7 larguras x 3 abas no gate
e1944a9 fix(studio): corrige quatro defeitos de layout medidos em Chromium

--- feat/hf-first-01-studio-functional (vs origin/feat/r42-presets-comerciais): 15 commits exclusivos
f60a960 docs: registrar onde vive a evidencia de navegador e a excecao de transporte
df9b847 docs: registrar a primeira jornada funcional do Studio (HF-FIRST-01)
9843e06 fix(studio): expor entregas HyperFrames e nao oferecer SRT inexistente
9b1cc05 docs: referencia central HyperFrames First em docs/contexto/HANDOFF.md
86a1a05 docs: referencia central HyperFrames First em docs/governanca/MAPA-DOCUMENTAL.md
dd53042 docs: referencia central HyperFrames First em docs/guia-painel-video-studio.md
ccca96f docs: referencia central HyperFrames First em README.md
139b0f2 docs: referencia central HyperFrames First em docs/contexto/ESTADO-ATUAL.md
dc9a8b9 docs: referencia central HyperFrames First em docs/contexto/PROXIMOS-PASSOS.md
6482859 docs: referencia central HyperFrames First em docs/contexto/README.md
ecf76da docs: referencia central HyperFrames First em docs/README.md
f05fa7a docs: referencia central HyperFrames First em AGENTS.md
75cb823 docs: FINALIZACAO-HYPERFRAMES-FIRST.md
88989d8 docs: INICIO-AQUI.md
6bf30ae docs: MKT-VIDEO-004-hyperframes-first-video-studio.md

--- integration/i006-pr41-reconcile (vs origin/main): 1 commits exclusivos
0899ac7 Merge origin/codex/n003-operational-readiness (PR #41) em main 823d751 (reconciliacao I-006)

--- sim/i006-compat (vs origin/main): 4 commits exclusivos
7c07539 sim I-006: 0899ac7 + PR #49
af27f65 sim I-006: 0899ac7 + PR #47
85f457a sim I-006: 0899ac7 + PR #46
0899ac7 Merge origin/codex/n003-operational-readiness (PR #41) em main 823d751 (reconciliacao I-006)

```

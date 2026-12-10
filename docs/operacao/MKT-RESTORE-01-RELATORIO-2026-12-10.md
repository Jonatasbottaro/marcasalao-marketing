# MKT-RESTORE-01 — Relatório de recuperação pós-formatação (10/12/2026)

Missão somente diagnóstica. Nenhum merge, publicação, agendamento, ativação de
automação, exclusão ou renderização real foi executado. As alterações locais
preexistentes do checkout principal foram preservadas e não foram tocadas.

## Parecer

**GO COM RESSALVAS** — o ambiente está homologável e o ponto exato de
continuidade da HF-FIRST-01 está identificado com evidência. As ressalvas são:
(1) trabalhos/templates locais do Video Studio ausentes neste checkout,
recuperáveis, mas não copiados nesta missão; (2) a PR #64 (fechamento BK-002)
segue aberta e o checkout principal tem alterações locais paralelas a ela, que
não devem ser commitadas por cima.

## A. Identidade Git e SHA atual

- `<RAIZ>`: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
- `origin`: `https://github.com/Jonatasbottaro/marcasalao-marketing.git`
- Branch atual do checkout principal: `main` @
  `b6b1110c82cc4fc2b43fb3e71e127b6e08afc7d2` (merge da PR #63, 09/12/2026),
  **idêntica** a `git ls-remote origin refs/heads/main`. Sem divergência.
- `git fetch origin --prune` executado; nenhum fast-forward foi necessário.
- Checkout principal **sujo** (pré-existente, preservado): 7 arquivos `docs/`
  modificados + 1 não rastreado
  (`docs/operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md`),
  conteúdo do fechamento BK-002. **Esse conteúdo já existe commitado na PR #64**
  (ver §G): o caminho correto é mesclar a PR #64 e só então reconciliar o
  checkout com autorização do titular — não commitar sobre a sujeira.
- Worktrees: principal + esta isolada
  (`.workspace/worktrees/mkt-restore-01`, branch
  `docs/mkt-restore-01-recuperacao` a partir de `origin/main`). Stash vazio.
- `core.longpaths=true`, `core.autocrlf=true`, `.workspace/` em
  `.git/info/exclude` — conforme o guia de restauração.

## B. Estado da nova estação (Fase A)

| Componente | Estado medido |
| --- | --- |
| SO / Git | Windows NT 10.0.26300.0 (`Windows_NT`) / Git 2.56.1.windows.2 |
| Python | 3.15.3 no PATH (piso declarado 3.12); núcleo só stdlib, sem `pip install` |
| Node do sistema | **v26.15.0 — fora do `engines >=22 <25`** (só advisory) |
| Node portátil | **v24.24.0** em `.workspace/tools/node/node-v24.24.0-win-x64/` (usado por sessão, PATH não alterado globalmente) |
| npm | 11.21.3 (ambos) |
| Git Bash | Presente via Git (`.../Programs/Git/bin/bash.exe`, GNU bash 5.3.20); não está no PATH e `BASH` não está definida — o `--check` deriva dos candidatos do Git e aprova |
| FFmpeg/FFprobe | Fora do PATH; portátil 9.1-essentials em `.workspace/tools/ffmpeg/` — `--check` e doctor aprovam |
| Chrome | `C:\Program Files\Google\Chrome\Application\chrome.exe` presente |
| Playwright (Python) | **Ausente** (`ModuleNotFoundError`). Não é dependência do núcleo; gates de navegador do CI instalam sob demanda |
| Runtime HyperFrames | Pin **0.9.103** vigente em `renderers/hyperframes/package.json` (+ `@hyperframes/producer`), `node_modules` instalado, versão conferida no pacote instalado |
| Variáveis `STUDIO_*` | **Nenhuma presente** (conferidos só nomes/presença: `STUDIO_CREDENTIAL_BACKEND`, `STUDIO_CREDENTIAL_STORE_PATH`, `STUDIO_LLM_*`, `STUDIO_MCP_PORT`, `STUDIO_QUEUE_DB_PATH`, `BASH`, `HYPERFRAMES_*` — todas ausentes). Não bloqueiam o `--check`; bloqueiam credenciais/LLM do Studio |
| Builds | `platform/dist`, frontend `dist`, `orchestration/temporal/dist` presentes (reinstalados na sessão anterior de 10/12 e reverificados; nada foi reinstalado nesta missão) |

## C. Dependências verificadas

Um único manifesto por pacote, todos com lock versionado, nenhum lock alterado
nesta missão: `platform/` (`>=22 <25`), `tools/studio/frontend/`
(`>=22.12.0 <25.0.0`), `renderers/hyperframes/` (`>=22`, pin 0.9.103),
`orchestration/temporal/` (`>=22 <25`). Python: sem `requirements.txt` na raiz
por desenho (só stdlib + `unittest`).

## D. Resultado da restauração

O procedimento de `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` foi conferido
item a item contra esta estação: clone íntegro, `core.longpaths`,
`.git/info/exclude` com `.workspace/`, builds presentes, FFmpeg portátil,
skills versionadas (`python tools/verify_egm_install.py` → OK na sessão de
instalação). Não foi feita cópia de trabalhos do Studio nem de mídias locais
(ver §E). A prova de recuperação (smoke verde) foi executada — ver §H.

## E. Backups existentes e ausentes (Fase D)

| Material | Nesta estação | Fonte de recuperação |
| --- | --- | --- |
| Pacote externo 09/12 (`PACOTE.sha256`, inventário, bundles) | **Ausente localmente** (`.workspace/archives/pacote-externo-2026-12-09/` não existe). No destino autorizado anterior (2º disco `E:`, cópia da estação anterior): diretório presente e **hash do `PACOTE.sha256` confere exatamente** com o manifesto `c09a21fa…48000` registrado no fechamento BK-002. A recomputação integral de 4.992 entradas **não** foi refeita nesta missão | Destino `E:` (somente leitura conferida) |
| Trabalhos do Video Studio (`.workspace/studio/works/`) | **Ausente neste checkout** (`works` inexistente). Na cópia da estação anterior em `E:`: existe (2 itens em `works/`) | Cópia em `E:` ou branch `backup/studio-restante-2026-12-08` (11.548 arquivos na árvore; restauração pelo guia, item 19 — não executada para não sobrescrever estado sem decisão) |
| Templates/assets locais do Studio | Ausentes localmente (mesma origem acima) | Idem |
| Evidências pré-formato | Branch `backup/pre-format-2026-12-08` íntegra no remoto (5.318 arquivos na árvore) | GitHub |
| Código, docs, mídias versionadas | Integrais pelo clone | GitHub |

Os números históricos (83/86 pontas offline; 9/9 locais alcançáveis) **não**
foram re-medidos nesta missão — permanecem como registrados em 09–10/12, com a
cadeia de 10/12 cobrindo 87/87 heads vivas segundo o fechamento BK-002 (PR #64).
Nada foi fabricado: onde não houve recomputação, está dito. O destino `E:` é
outro disco da mesma máquina — sobrevive à formatação do disco do checkout,
não à da máquina inteira.

## F. Branches recuperadas (Fase F)

Todas as pontas abaixo conferidas por `ls-remote` e ancestralidade local:

- `feat/r42-presets-comerciais` @ `1b2cdbe`: **50 commits exclusivos** sobre a
  `main`, 14 atrás (merge-base `6568f5fe`, PR #57; o atraso são só os merges
  documentais #61/#62/#63). Diff: 159 arquivos, +25.016/−20.
- `feat/hf-first-01-studio-functional` @ `f60a960f`: **65 exclusivos**, 14
  atrás, 173 arquivos, +25.378/−24.
- **Relação entre elas (medida): a HF-FIRST-01 contém a R4.2 inteira.**
  `merge-base(hf, r42) = 1b2cdbe` (a ponta da própria R4.2);
  `r42..hf` = **15 commits, 17 arquivos, +362/−4** — 14 de documentação e 1 de
  código (`9843e06f fix(studio): expor entregas HyperFrames e nao oferecer SRT
  inexistente`). Integrar as duas separadamente duplicaria ~25 mil linhas.
- Simulação de merge (`git merge-tree`, sem tocar branches) `main × hf`:
  **conflitos somente em 6 arquivos de documentação** —
  `docs/INICIO-AQUI.md`, `docs/README.md`, `docs/contexto/ESTADO-ATUAL.md`,
  `docs/contexto/HANDOFF.md`, `docs/contexto/PROXIMOS-PASSOS.md` e
  `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` (add/add nos dois
  últimos pares: os blobs já estão na `main` via PR #61). Todo o código
  auto-mergeia limpo contra a `main` atual.
- 15 refs `backup/*-2026-12-08` (incl. `backup/mkt-backup-01b-2026-12-09`)
  vivas no remoto — preservação, não desenvolvimento.

## G. PRs e CI (API do GitHub, 10/12/2026)

13 PRs abertas. Destaques:

- **#64 (nova, não-Draft)** — `docs(backup): fecha a BK-002…`, head `7482c4c`
  sobre a `main`, 1 commit, 8 arquivos (+293/−14). Checks no head:
  **6 success, 1 skipped** (skipped **não** conta como aprovado; provável job
  filtrado por path). É a via correta para o conteúdo BK-002 hoje sujo no
  checkout principal.
- **#58/#59** (Draft, R4 e R4.1 candidato C empilhada) — campanhas candidatas,
  não aprovadas; trilham separadamente (ver §M).
- **#34/#35** (Draft) — seguem com CI vermelho histórico; não bloqueiam a
  HF-FIRST-01.
- #1, #31, #43, #44, #45, #51 Draft; #30/#60 Dependabot (decisão de supply
  chain, não merge automático).
- `main@b6b1110c`: 2 check-runs, ambos `success`. Seis workflows versionados.
- `gh` ausente nesta estação; estado de PRs lido pela API pública. Proteção de
  branch, deploy key e dados pessoais: não verificáveis sem admin/`gh` —
  seguem decisões do titular (§K), não foram tocados.

## H. Testes executados (Fase E) — SHA `b6b1110c` em todas

Comando base (todas as execuções): PATH da sessão com Node portátil 24.24.0 +
FFmpeg portátil; `TEMP/TMP/TMPDIR` em `<RAIZ>/.workspace/tmp/mkt-restore-01-tests/`.

| Comando | Resultado efetivo |
| --- | --- |
| `python tools/video_studio.py --check --json` | `ready: true`, 6/6 itens ok, 0 advisories com falha |
| `python tools/workspace_doctor.py --check --json` | `ok: true`, **0 erros**, 85 warnings (84 `MIDIA_AUSENTE` de archives não versionadas — esperado em estação restaurada — + 1 arquivo não rastreado) |
| `npm run typecheck` (platform) | exit 0 |
| `npm run typecheck` (orchestration/temporal) | exit 0 |
| `python tools/verify_egm_install.py` (sessão anterior, mesmo SHA) | OK |
| `python tools/run_tests.py --smoke --json` | **exit 0, `ok: true`**: 461 testes, 460 aprovados, 0 falhas, 0 erros, **1 skip** (o runner não nomeia skips no JSON — skip não conta como aprovado), 159,0 s. Log em `<RAIZ>/.workspace/logs/mkt-restore-01/smoke.json`. Duas tentativas anteriores em 10/12 foram interrompidas por reinício do servidor e foram desconsideradas; esta execução concluiu |

Nenhum teste foi alterado para forçar verde. Nenhum render real foi executado
(fora do escopo autorizado; runbook Windows exige sessão desktop interativa).

## I. Estado funcional do Video Studio (Fase G)

Na **`main`** (evidência em código/testes): selecionar projeto/tenant, criar
trabalho (`create_work`), salvar trabalho/renderer/editorial/planejamento,
presets de perfil, preview/exportação por motor com motor congelado no
snapshot da fila, exportação em lote com preflight, entrega com
`delivery-manifest.json`, narração TXT preservada e reabertura de trabalho
(cobertos por `test_studio_readiness`, `test_campaign_studio_e2e` e suítes
`test_studio_*`). A jornada básica 1–16 do prompt existe na `main` **sem** os
três modos nomeados.

**Somente nas branches:** sistema de presets comerciais (catálogo/validação/
integridade/verificação de composição e mídia em `platform/src/preset-*`,
`tools/studio_presets.py`, UI `presets.js`, provas
`ci_studio_preset_*_proof.py`) — veio da R4.2, herdado pela HF-FIRST-01; e o
fix `9843e06f` (entregas HyperFrames visíveis, sem SRT inexistente).

**Não existe em lugar nenhum ainda:** os modos **guiado / criativo IA /
avançado** como experiência de UI (grep por `guiado|criativo` em `tools/studio`
na `main` e na branch HF: zero ocorrências em código). São direção aprovada
(MKT-VIDEO-004), não implementação — a Fase 1 da HF-FIRST-01 é implementá-los
sobre a jornada existente, sem segundo motor.

## J. Diferenças entre main, HF-FIRST-01 e R4.2

- `main` = contratos + Studio funcional básico + HyperFrames 0.9.103 +
  Temporal + fábrica legada; docs HF-FIRST já absorvidos (PR #61, blobs
  idênticos).
- R4.2 = `main`@`6568f5fe` + presets comerciais completos com testes e provas
  de reuso/reabertura + pacote da campanha R4/R4.1 (assets, quadros,
  composições) — este último também trilhado pelas PRs #58/#59.
- HF-FIRST-01 = R4.2 + 15 commits (docs de direção + fix de entregas/SRT).
  Ou seja: **o delta funcional da HF-FIRST-01 sobre a R4.2 é 1 commit de
  código**.

Classificação (Fase C): implementado e integrado = núcleo/Studio/HyperFrames
na `main`; implementado não integrado = presets R4.2/HF; parcial = fila
(`REQUIRE_RENDER` local não reconhecido), D5, teste de regressão de junction;
planejado = modos guiado/IA/avançado e fases do plano de finalização;
bloqueado = render real sem autorização/sessão interativa, H.264 sintético;
obsoleto = seções datadas pré-merge e política SRT antiga; dependente de
decisão humana = §K.

## K. Bloqueios reais (Fase H)

**Bloqueiam a próxima missão:** (1) PR #64 aberta com o checkout principal
sujo em paralelo — decidir o merge dela antes de nova branch documental;
(2) variáveis `STUDIO_*`/credenciais ausentes — bloqueiam o modo criativo IA,
não o guiado local; (3) trabalhos do Studio não restaurados neste checkout —
restaurar do destino/`backup/studio-restante` quando a Fase 1 precisar de
trabalhos reais.

**Frentes independentes (não bloqueiam):** PRs #34/#35 vermelhas,
Dependabot #30/#60, deploy key com escrita, dados pessoais publicados,
proteção/`required checks` da `main` (opção C vigente), D5 (P3 — o modal de
lote pré-seleciona via `selectedByDefault` do plano do servidor,
`app.js:3834`; risco de render duplicado video+hyperframes), regressão de
junction (só há detecção de junction no `workspace_doctor:723`, sem teste
dedicado), e a frente comercial NS-001 no outro repositório
(`/conheca-a-agenda`, UTMs — nenhuma evidência local as homologa).

## L. Funcionalidades que não precisam ser refeitas

Motor HyperFrames e adaptador, fila com liquidação por evidência (I-22),
readiness em camadas, planning com hidratação (D2/D3/D4), VIDEO CLEAN+TXT,
manifesto/ZIP, Studio básico completo, platform/contratos, piloto Temporal e
a suíte de testes existente. Na branch, também não se refazem os presets: eles
estão prontos com provas; falta integrá-los e utilizá-los na jornada guiada.

## M. Estratégia de integração recomendada

Não integrar `feat/hf-first-01-studio-functional` nem `feat/r42…` por merge
direto (arrastariam o pacote de campanha R4/R4.1, que já tem trilha própria
nas PRs #58/#59, e 14 commits de docs já absorvidos). Em vez disso:

1. **Etapa 0 (titular):** revisar e mesclar a PR #64; reconciliar o checkout
   principal (descartar a sujeira BK-002 duplicada, com autorização).
2. **Etapa 1:** branch `feat/hf-first-01-continuacao` a partir da `main`
   pós-#64. Cherry-pick seletivo de `feat/r42-presets-comerciais`: código de
   presets (`platform/src/preset-*`, schemas, `platform/registry/`,
   testes de preset), `tools/studio_presets.py`, `tools/studio/presets.js`,
   congelamento de motor em `tools/studio_queue.py`, registro em
   `tools/run_tests.py` e as composições-fixture de preset
   (`pc-saas-product-showcase`) de que os testes dependem; depois o commit
   `9843e06f`. Deixar de fora `02-reels-shorts/r4-agenda-por-profissional/**`,
   composições `r41-candidato-c/**` e os `docs/planejamento/R42-*.md` (ficam
   nas PRs #58/#59 e na branch preservada).
3. **Etapa 2:** Fase 1 da HF-FIRST-01 — modo guiado mínimo sobre o Studio
   existente (criar → ideia/briefing → formato → cenas → preview → validar →
   exportar → TXT/manifesto → reabrir), reutilizando presets; criativo IA só
   depois que `STUDIO_LLM_*` existir; D5 corrigido no mesmo pacote se couber
   sem inchar (default único por perfil no plano do servidor).
4. **Gates antes de PR:** `--check ready:true`; platform `test` + `typecheck`;
   `run_tests.py --smoke` e `--fast` verdes **sem skip novo injustificado**
   (nomear skips); provas `ci_studio_preset_*` da branch; merge-tree contra a
   `main` sem conflitos fora de docs já absorvidos.
5. **Merge posterior:** só com autorização específica, após CI verde no SHA
   exato da PR e homologação da jornada guiada em sessão desktop interativa
   (render real continua dependendo de autorização própria).

## N. Próxima missão recomendada

**HF-FIRST-01 — Continuidade e homologação funcional do Video Studio**
(Etapas 1–2 de §M), precedida da decisão sobre a PR #64. Não é uma missão de
restauração nova: ambiente, contexto e código de presets já estão recuperados
e mapeados acima.

## O. Parecer final

**GO COM RESSALVAS.** A estação está íntegra para desenvolvimento (readiness
verde, doctor sem erros, typechecks verdes, pin do motor conferido), o backup
está localizado e confere por manifesto no destino, e o caminho da HF-FIRST-01
é curto e provado por simulação: código pronto na branch, conflito apenas em
docs já absorvidos. As ressalvas (§E trabalhos não copiados, §B
variáveis/Playwright ausentes, PR #64 aberta) são explícitas e nenhuma exige
retrabalho de arquitetura.

# HF-005.9 — Relatório de diagnóstico, regressão ampliada e preparação das PRs

**Data:** 30/11/2026. **Natureza:** consolidação técnica da operação noturna.
**Estado:** regressões locais fast e render concluídas; CI dos SHAs finais ainda em validação; H.264 sintético e auditoria estrita de mídia bloqueados.

Este relatório distingue evidência local de execução remota. Teste local aprovado não
significa CI aprovado; CI de um SHA anterior não qualifica o HEAD atual. As PRs #36, #37
e #38 permanecem **Draft**. Nenhuma foi mesclada na `main`, publicada ou implantada.

## A — Resumo executivo

O run `46344488611` foi confirmado como `completed/failure`, no SHA
`8b3557d87d2151690cddef16fc6d15a7a1c1eb65`. A falha ocorreu no passo 27, “Prova de
Revisao editorial e pacote ZIP de entrega (Studio HTTP em 127.0.0.1)”, tanto no Windows
quanto no Ubuntu: `IndentationError: unindent does not match any outer indentation level`.
Os passos 28–37 foram pulados após essa falha.

As correções foram consolidadas sem remover testes nem enfraquecer contratos:

- **PR #36:** renderer FFmpeg explícito e `cwd=ROOT` nas sete provas HTTP legadas; FFprobe
  canônico com fallback para caminho Windows sem prefixo estendido; whitespace do diff
  limpo. As sete provas passaram localmente no HEAD final. SHA publicado:
  `fc6e7078ef2fac6329cf57b6ba6203a9c204785a`.
- **PR #37:** implementação de `uniqueItems` no validador de schema, fixtures de render
  portáteis, isolamento do teste de persistência em relação ao runtime HyperFrames e as
  mesmas sete provas HTTP corrigidas; base #36 final incorporada por merge normal. SHA
  publicado: `42555049cd21e732e6817d465eddb35576370981`.
- **PR #38:** gate JSON estrito, checkpoints de diagnóstico confinados, fixtures FFmpeg/
  VIDEO CLEAN explícitas, correção de revisão/fingerprints, detector de enquadramento,
  responsividade do Studio e `cwd=ROOT` nas provas com reinício. Commit causal:
  `f3aaa64e2b5067d9c24c48b8640f3b18e4a8c5c1`; UI: `ba146b8`; documentação: `754932c`;
  fechamento portátil anterior: `5929b27`; merge final com a #37:
  `fa6413b0c2b4b38600d83a1097602082e8b9e6d9`, seguido de commits documentais de
  fechamento (o SHA exato do tip publicado é registrado no corpo da PR e no handoff).
- **Regressão fast:** 494 testes, 493 aprovados, 1 skip, zero falhas e zero erros; exit 0
  antes do merge final e novamente no HEAD mesclado (385,355 s).
- **Regressão render completa:** 365 testes, 364 aprovados, 1 skip, zero falhas e zero
  erros; exit 0 em 2948,205 s no HEAD `5929b27`. A primeira tentativa havia sido
  interrompida por timeout do runner, sem veredito; a segunda tentativa concluiu.
- **Responsividade:** nove páginas do Studio verificadas em 320, 360, 390, 414, 768 e
  1440 px, sem overflow documental e sem erros de console/página. Capturas críticas
  inspecionadas visualmente pelo agente.
- **Bloqueios preservados:** a prova H.264 sintética falhou duas vezes no Chromium antes
  da renderização; a auditoria estrita de mídia continua reprovada por oito mídias órfãs
  preexistentes; a `main` não tem branch protection nem rulesets, o que exige decisão
  humana antes de qualquer integração.
- **CI dos SHAs finais (30/11/2026):** #36 `fc6e707` 10/10 success; #37 `4255504` 6/6
  success; #38 tip publicado `950da95` 8/8 success, incluindo o render real Windows com a
  prova de cortes por cena. Snapshots `pr{36,37,38}-check-runs-completed.json`.

**Conclusão:** a operação está **CONCLUÍDA TECNICAMENTE — TESTADA — CI VERDE NOS SHAS
FINAIS PUBLICADOS — BLOQUEADA EM ITENS ESPECÍFICOS** (H.264 sintético, auditoria estrita
de mídia). A integração na `main` não está autorizada: as três PRs seguem Draft e as
pendências humanas (aprovações, proteção da `main`, pinning, licenças) permanecem
abertas. O commit documental final de fechamento tem CI próprio em observação.

## B — Git e ancestralidade

Raiz usada: `<RAIZ>` (o checkout principal desta estação).
Trabalho técnico isolado em `.workspace/worktrees/hf001`, `hf004` e `hf005`.
O checkout principal foi preservado, com HEAD `7f1c7ffd9d197e380c6a77a239a1a234d18bda57`.

| PR | Branch | Base | HEAD local publicado/observado | Draft |
|---|---|---|---|---|
| #36 | `codex/hyperframes-core-migration` | `main` | `fc6e7078ef2fac6329cf57b6ba6203a9c204785a` | Sim |
| #37 | `codex/hyperframes-creative-hf004` | #36 | `42555049cd21e732e6817d465eddb35576370981` | Sim |
| #38 | `codex/hyperframes-hardening-hf005` | #37 | `fa6413b0c2b4b38600d83a1097602082e8b9e6d9` (merge de fechamento; tip publicado inclui commits documentais) | Sim |

A cadeia `main → #36 → #37 → #38` está ancestralmente correta após a reconciliação final.
O merge `fa6413b` incorporou `4255504` à #38 por merge normal, sem rebase ou force; os
commits documentais posteriores não alteram código de produto nem de teste. Os merges
anteriores `01ba948` e `5929b27` permanecem como histórico da mesma branch.

Contagens observadas no merge de fechamento `fa6413b`: 52 commits em `main..#36`, 24 em
`#36..#37` e 68 em `#37..fa6413b`; commits documentais posteriores adicionam-se a esse
total. Incluem merges/divergência e não representam commits únicos de feature.
Escopo dos diffs: 418 arquivos na #36, 148 na #37 e 62 na #38, incluindo documentação,
testes e reconciliações.

Nenhum merge na `main`, rebase, force push, reset destrutivo, exclusão de branch/worktree,
deploy ou publicação foi executado. As três alterações editoriais preexistentes da HF-004
foram preservadas: `04-legendas/calendario-editorial.json`,
`05-review-portal/index.html` e `05-review-portal/portal-data.json`.

## C — HF-005.9 e run `46344488611`

### C.1 — Instrumentação revisada

- `tools/run_tests.py` expõe `results[].failureNames`; `tools/release_check.py` consome
  esse campo em vez de adivinhar a falha pela cauda do array de módulos.
- O gate exige processo com exit 0 **e** objeto JSON válido contendo `ok is True`.
  Exit 0 com JSON ausente, inválido ou `ok` não booleano reprova.
- `HF005_DIAG` aceita somente caminho absoluto de arquivo dentro de `<raiz>/.workspace`,
  resolvendo links antes da escrita; o adaptador valida o caminho antes de operar.
- Checkpoints registram entrada, validação de argumentos, spawn, retorno e veredito, sem
  duplicar stdout/stderr do adaptador nem gravar paths sensíveis no log.
- O diagnóstico é opcional e nunca mascarou uma falha de render.

### C.2 — C1, C2 e C3

| Item | Causa/correção | Estado |
|---|---|---|
| C1 — adaptador sem veredito | Catch de topo, checkpoints gated e gate JSON estrito; testes de caminho seguro, symlink e rejeição antes do spawn | **CONCLUÍDO E TESTADO LOCALMENTE**; paridade Windows/Ubuntu depende do CI |
| C2 — revisão/fingerprint divergentes | Alinhamento do artefato hasheado no export e no review; fixtures fixam FFmpeg/VIDEO CLEAN quando não exercitam HyperFrames | **CORRIGIDO**; regressão fast local passou |
| C3 — enquadramento por pixels | Detector ajustado ao resultado esperado da cena; cobertura mantida | **CORRIGIDO**; regressão fast local passou |
| Revisão/ZIP do run 46344488611 | `IndentationError` causado pela edição da fixture de prova | **CORRIGIDO**; prova HTTP local completa passou |

Resultados focados: 51 testes de diagnóstico/runner, 50 aprovados e 1 skip de symlink por
privilégio Windows; nove testes causais, oito aprovados e o mesmo skip. Nenhum teste foi
desativado. A primeira tentativa da regressão render completa foi interrompida após
1.800.000 ms pelo runner, sem JSON/stderr/exit; a segunda tentativa, com janela ampliada,
concluiu com exit 0: 365 testes, 364 aprovados, 1 skip, zero falhas/erros em 2948,205 s.
O timeout inicial não constitui falha de produto nem aprovação.

### C.3 — Evidências locais

- `.workspace/logs/hf005/hf0059-final-fast.json`: 494/493/0/0/1, exit 0.
- `.workspace/logs/hf005/hf0059-final-merged-fast.json`: 494/493/0/0/1 no HEAD mesclado
  `fa6413b`, exit 0, 385,355 s.
- `.workspace/logs/hf005/hf0059-final-render-2.json`: 365/364/0/0/1, exit 0, 2948,205 s;
  `failureNames=[]`.
- `.workspace/logs/hf005/hf005-diagnostic-focused.log`: 51 testes, `OK (skipped=1)`.
- `.workspace/logs/hf005/hf005-five-causal.log`: 9 testes, `OK (skipped=1)`.
- `.workspace/logs/hf005/legacy-proofs-final.json`: sete provas HTTP aprovadas nas bases
  #36 e #37; `.workspace/logs/hf005/pr36-recording-cuts-final-2.log` registra a prova de
  cortes no HEAD final da #36, ZIP de 79.989 bytes e SHA-256
  `70b1799fab52cd831559e276021abf82e062962d3b99c62eed7b75f2925480c6`.
- `.workspace/logs/hf005/pr36-media-library-final.log`: prova HTTP completa aprovada.
- `.workspace/logs/hf005/pr36-multi-format-final.log`: vídeo horizontal/vertical,
  carrossel 4:5, Motion vertical, ZIP e reinício aprovados.
- `.workspace/logs/hf005/pr38-merged-media-library-3.log`: prova completa revalidada no
  HEAD mesclado anterior, exit 0; ZIP de 85.644 bytes, SHA-256
  `3d87baeeb77fddea05bc81f5718c4a2868672e620e2af174b59c82eeaab7128e`.
- `.workspace/logs/hf005/pr38-merged-multi-format.log`: prova completa revalidada no HEAD
  mesclado anterior, exit 0; ZIP de 311.976 bytes, SHA-256
  `00f0480857ba403be20dd66489913e9a142ba07d1332c2ccedda0026fbb2c3a4`.
- `.workspace/logs/hf005/pr38-final-legacy-proofs.json`: sete provas HTTP revalidadas no
  merge de fechamento `fa6413b`, 7/7 exit 0 (cortes por cena, enquadramento, fila,
  templates, API de vídeo, biblioteca de mídia e multiformato), com logs
  `pr38-final-ci_*_proof.log`/`.stderr.log`.
- `.workspace/logs/hf005/pr38-final-push.log`: push normal `5929b27..950da95`, exit 0.
- `.workspace/logs/hf005/pr38-meta-final.json`: PR #38 Draft, base
  `codex/hyperframes-creative-hf004`, corpo atualizado via REST.
- `.workspace/logs/hf005/pr38-old-render-failure-summary.json`: falha do SHA anterior
  `5929b27` no CI Windows, `AssertionError: instagram-reels-video` na prova de cortes;
  log bruto preservado. O merge final incorpora a seleção explícita de renderer e raiz.

## D — PR #36

SHA final observado: `fc6e7078ef2fac6329cf57b6ba6203a9c204785a`; Draft.

Correções:

1. Sete provas HTTP legadas com renderer FFmpeg explícito quando verificam artefatos
   FFmpeg, e `cwd=ROOT` na criação/reinício do Studio.
2. Revisão/ZIP, biblioteca de mídia e multiformato deixam de herdar HyperFrames por
   seleção implícita.
3. FFprobe: `build_video.probe_media()` com fallback do caminho estendido Windows para o
   caminho simples, eliminando o `KeyError: 'streams'`.
4. Whitespace do diff completo limpo (`tools/commercial_text.py` e
   `docs/migracao-hyperframes/CONTRATOS-E-ADAPTADORES.md`).

As sete provas locais passaram no HEAD final. A prova de cortes cobriu importação MP4,
cortes entre keyframes, Reels + horizontal, reexportação de perfil único, falha
controlada, ZIP e reinício; ZIP de 79.989 bytes, SHA-256
`70b1799fab52cd831559e276021abf82e062962d3b99c62eed7b75f2925480c6`.
A biblioteca cobriu importação, âncora, solicitação, simulador, Gemini sem chave, stale,
seleção/aplicação, exportação, manifesto, FFprobe sem áudio, revisão localizada, mídia
compartilhada, arquivo inválido, ZIP e recuperação após reinício. A prova multiformato
produziu Reels 1080×1920, YouTube 1920×1080, ambos H.264/30 fps/sem áudio, e carrossel
1080×1350 com três cards.

CI do SHA final:

- `46414600241` — frontend Astryx Windows/Ubuntu — **success**.
- `46414600188` — platform Node 22/24 Windows/Ubuntu — **success**.
- `46414600157` e `46414588352` — render real Windows/Ubuntu — **success** em ambos,
  incluindo a prova de cortes por cena no Windows.

Snapshot final: `.workspace/logs/hf005/pr36-check-runs-now.json` — 10/10 check-runs
completed, zero falhas (30/11/2026).

**Estado:** **CONCLUÍDO — TESTADO — CI VERDE NO SHA FINAL**. Não iniciar run duplicado
para o mesmo SHA. Integração segue pendente de aprovação humana.

## E — PR #37

SHA final observado: `42555049cd21e732e6817d465eddb35576370981`; Draft.

- `uniqueItems` passou a ser efetivamente validado em Python; allowlist duplicada é
  rejeitada. Dez testes do módulo de contratos passaram após a correção.
- Fixtures que verificam render FFmpeg fixam esse renderer; testes que exercitam
  HyperFrames mantêm o caminho real.
- O teste de persistência de renderer mocka somente disponibilidade do runtime e preserva
  o teste negativo do bloque real.
- As sete provas HTTP legadas receberam a mesma correção consolidada da #36 e passaram
  localmente no HEAD final.
- A #36 final foi incorporada por merge normal (`4255504`); alterações editoriais não
  relacionadas foram preservadas.
- Regressão local da #37 mesclada: 9 testes, 8 aprovados, 1 skip de symlink Windows.

CI do SHA final:

- `46414625190` — frontend Astryx Windows/Ubuntu — **success**.
- `46414611375` e `46414625195` — render real Windows/Ubuntu — **success** em ambos,
  incluindo a prova de cortes por cena no Windows.

Snapshot final: `.workspace/logs/hf005/pr37-check-runs-now.json` — 6/6 check-runs
completed, zero falhas (30/11/2026).

**Estado:** **CONCLUÍDO — TESTADO — CI VERDE NO SHA FINAL**. Integração segue pendente de
aprovação humana.

## F — PR #38

Merge de fechamento: `fa6413b0c2b4b38600d83a1097602082e8b9e6d9`, que incorpora
`4255504` por merge normal, sem rebase ou force, seguido de commits documentais; Draft.
Push normal concluído em 30/11/2026 (`5929b27..950da95`, log
`.workspace/logs/hf005/pr38-final-push.log`); o SHA exato do tip publicado é registrado no
corpo da PR e no handoff. O SHA anterior `5929b27` permanece como histórico.

O SHA anterior `5929b27` tinha frontend e HyperFrames verdes
(`46410687069`/`46410696602`, `46410696531`). No render real `46410687632`, o job Windows
falhou na prova de cortes por cena: `AssertionError: instagram-reels-video` em
`color_signature(frame_pixel(..., 0.10, ...)) == 'B'`; o job Ubuntu e o run `46410696561`
seguiram em andamento no último snapshot. O log bruto foi preservado. A falha ocorreu em
SHA anterior à seleção explícita de FFmpeg nas sete provas; não prova incompatibilidade
H.264 nem autoriza remover a asserção de cor.

O HEAD final inclui as correções C1/C2/C3, gate estrito, fixtures portáteis, revisão,
enquadramento, responsividade, whitespace e a correção consolidada das provas HTTP. A
regressão render completa passou no HEAD `5929b27` (365/364/0/0/1, exit 0); a regressão
fast passou novamente no HEAD mesclado `fa6413b` (494/493/0/0/1, exit 0). As sete provas
HTTP legadas foram revalidadas no HEAD mesclado `fa6413b` e todas passaram (exit 0),
inclusive a prova de cortes que falhou no CI Windows do SHA anterior; isso é evidência
local, não substitui o CI do SHA final.

CI do tip publicado `950da956810cd723bea730d2fcae99331f6303da` (30/11/2026) — **8/8
check-runs completed/success, zero falhas**:

- `46421858322` — HyperFrames 0.9.103 Windows/Ubuntu — **success**.
- `46421858190` — frontend Astryx Windows/Ubuntu — **success**.
- `46421858098` e `46421848193` — render real Windows/Ubuntu — **success** em ambos,
  incluindo a prova de cortes por cena no Windows que falhou no SHA anterior. A asserção
  de cor não foi removida nem enfraquecida.

Snapshot: `.workspace/logs/hf005/pr38-check-runs-completed.json`. O commit documental
final que registra este resultado tem CI próprio, observado após o push normal (rodada 2
do orçamento de CI).

**Estado:** **CONCLUÍDO — TESTADO — CI VERDE NO SHA FINAL**. Integração na `main` segue
**PENDENTE DE APROVAÇÃO HUMANA**; nenhuma PR saiu de Draft.

## G — HyperFrames H.264

A prova usa mídia sintética H.264, `libx264`, `yuv420p`, `-an`, com cores contrastantes e
marcador em movimento. Ela não altera a identidade visual da campanha.

Duas tentativas fundamentadas terminaram no mesmo erro do Chromium:

```json
{
  "ok": false,
  "failureCode": "HF_CHECK_FAILED",
  "adapterExitCode": 4,
  "adapterVerdict": {
    "ok": false,
    "failureCode": "HF_CHECK_FAILED",
    "exitCode": 1,
    "detail": "Protocol error (Target.setDiscoverTargets): Target closed"
  }
}
```

Logs: `.workspace/logs/hf005/h264-proof-render.*`,
`h264-proof-diag.log`, `h264-proof2-render.*` e `h264-proof2-diag.log`.

**NÃO EXECUTADO:** geração do MP4 final, FFprobe, duração, frames vermelho→azul e detector
de preto. O bloqueio ocorreu antes da renderização e **não prova incompatibilidade com
H.264**. Conforme a regra de duas tentativas, não foi feita uma terceira tentativa
especulativa. O diagnóstico exige ambiente Chromium estável ou evidência adicional do CI.

## H — Regressão ampliada e responsividade

| Frente | Resultado | Evidência |
|---|---|---|
| Fast final | **PASSOU**: 494 testes, 493 aprovados, 1 skip, zero falhas/erros; 393,518 s antes do merge e 385,355 s no HEAD mesclado | `hf0059-final-fast.json`, `hf0059-final-merged-fast.json`, exit 0 |
| Render completa | **PASSOU**: 365 testes, 364 aprovados, 1 skip, zero falhas/erros, 2948,205 s; primeira tentativa interrompida por timeout, segunda concluiu | `hf0059-final-render-2.json`, exit 0; `hf0059-final-render.timeout` histórico |
| Sete provas HTTP legadas | **PASSOU nas bases #36 e #37 e no HEAD mesclado `fa6413b` da #38** (7/7, exit 0) | `legacy-proofs-final.json`; `pr38-final-legacy-proofs.json`; logs `pr36-*`/`pr37-*` e `pr38-final-*` |
| CI dos SHAs finais | **PASSOU**: #36 `fc6e707` 10/10, #37 `4255504` 6/6, #38 `950da95` 8/8 completed/success, render real Windows/Ubuntu incluído | `pr{36,37,38}-check-runs-completed.json` |
| Biblioteca de mídia HTTP | **PASSOU** | `pr36-media-library-final.log` |
| Multiformato HTTP | **PASSOU** | `pr36-multi-format-final.log` |
| Diagnóstico/runner | **PASSOU COM SKIP** | `hf005-diagnostic-focused.log` |
| Cinco testes causais | **PASSOU COM SKIP** | `hf005-five-causal.log` |
| Rede, filesystem, integridade | **COBERTOS PELAS SUÍTES** | fast/render e testes de segurança; auditoria estrita tem ressalvas de mídia |
| Isolamento, recuperação e fila | **COBERTOS PELAS SUÍTES** | reinício, ZIP, revisão localizada, persistência e concorrência limitada |

### H.1 — Overflow do Studio

A navegação real reprovou inicialmente em Planejamento, Vídeos, Carrosséis e Conexões.
As causas foram confirmadas por medição DOM: labels flex sem `min-width: 0`, selects com
largura intrínseca, radio herdando `min-width: 180px` e cinco tabelas sem scroller.

Correção mínima:

- `tools/studio/style.css`: labels/inputs limitados à largura disponível; checkbox/radio
  com 16 px e quebra de texto; `.table-scroll` com `overflow-x: auto`.
- `tools/studio/index.html`: wrappers em `#profiles-table`, `#media-table`,
  `#c-media-table`, `#conn-table` e `#conn-history-table`; `#works-table` já tinha wrapper.

Revalidação com Playwright real em nove páginas × seis larguras:

- `scrollWidth == innerWidth` em todos os 54 casos; zero overflow documental.
- Zero erros de console/página.
- A 320 px, as tabelas de Vídeos, Carrosséis e Conexões têm viewport de 234 px, conteúdo
  de 640 px e `overflowX: auto`, sem vazar para a página.
- Capturas de Planejamento, Vídeos, Conexões e desktop foram inspecionadas visualmente.

Evidências: `.workspace/logs/hf005/ui-responsive/verify_navigation.py`,
`navigation-after.json` e capturas `after-*.png`. O servidor de validação foi encerrado
pelo limite de tempo da tarefa após a coleta; não permaneceu como serviço.

## I — Segurança, integridade, isolamento e auditoria de supply chain

### I.1 — Segurança

- Nenhum dos seis workflows usa `pull_request_target`.
- `hyperframes-validation.yml`: `pull_request` sem paths e `workflow_dispatch`,
  `contents: read`, concorrência por workflow/ref com cancelamento, timeout de 45 min,
  matriz Ubuntu/Windows.
- `platform-validation.yml`: push/PR com paths e dispatch, `contents: read`, matriz
  Ubuntu/Windows × Node 22/24; sem timeout/concorrência declarados.
- `studio-frontend-ci.yml`: push/PR com paths e dispatch, `contents: read`, matriz
  Ubuntu/Windows; Playwright/Chromium sem versão fixa; sem timeout/concorrência.
- `temporal-pilot-ci.yml`: timeout de 15 min; sem concorrência.
- `local-render-validation.yml`: matriz Ubuntu/Windows; sem timeout/concorrência.
- `video-preview.yml`: push de MP4 e release; não declara `permissions`, timeout ou
  concorrência. Com a permissão padrão de leitura observada, não há escrita declarada
  para criar releases; o filtro de push de MP4 também é incompatível com a higiene Git.
- Nenhum workflow declara timeout por passo.
- Configuração efetiva observada pela API em 30/11/2026: Actions habilitado,
  `allowed_actions=all`, `sha_pinning_required=false`,
  `default_workflow_permissions=read`, `can_approve_pull_request_reviews=false`.
- A branch `main` não tem branch protection (`404 Branch not protected`) nem rulesets
  (`[]` em `/rulesets` e `/rules/branches/main`). Não há required checks impostos pelo
  GitHub; a proteção e os checks obrigatórios são **decisão humana pendente**.

### I.2 — Auditoria estrita de mídia

`.workspace/logs/hf005/hf005-release-audit.json`: `ok=false`, `strict=true`, 84 warnings
`MIDIA_AUSENTE` e 8 erros `MIDIA_ORFA`. As oito mídias são preexistentes e foram preservadas:

```text
.workspace/archives/operacao-resultado-23/entrega-piloto/criativo-03-reel/reel-instagram-9x16-sem-audio.mp4
.workspace/archives/operacao-resultado-24/delivery-v2/03-reel/reel-instagram-9x16.mp4
.workspace/archives/operacao-resultado-24/delivery-v2/review/board-carousel.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-11.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-16.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-2.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-6.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/storyboard-reel.png
```

Nenhum arquivo foi removido para obter verde.

### I.3 — Dependências, lockfiles e licenças

- HyperFrames e `@hyperframes/producer` fixados em `0.9.103`; Node `>=22`; lock v3 com
  URLs e integridades SHA-512.
- Studio exige Node `>=22.12.0 <25.0.0`; dependências diretas com versões exatas e lock v3.
- Platform sem dependências de runtime; devDependencies exatas e lock v3.
- Adaptador Python usa stdlib e módulos locais; não há lock Python versionado para
  Studio/adaptador. O único `pyproject.toml` rastreado pertence à skill `video-use`.
- `puppeteer` 25.13.0 e `@astryxdesign/core` possuem scripts de instalação; merecem
  revisão de supply chain, não remoção automática.
- HyperFrames: Apache-2.0. Pacotes diretos do frontend: MIT. Arimo: SIL OFL 1.1 integral.
  GSAP 3.15.0 vendorizado remete aos termos oficiais; não há texto integral separado.
  A licença de `@hyperframes/producer` está ausente no lock, embora o pacote instalado
  contenha Apache-2.0; ausência no lock não é autorização.
- Bundle EGM: Apache-2.0. Não foi localizado `THIRD_PARTY_NOTICES` consolidado.
- Todas as actions usam tags mutáveis (`checkout@v4`, `setup-node@v4`, `setup-python@v5`,
  `upload-artifact@v4`, `setup-ffmpeg@v2`), não SHA de 40 caracteres.
- CI instala Playwright/Chromium sem pin e não declara checksum explícito do Chrome
  headless fixado no workflow.

**Estado:** auditoria **CONCLUÍDA**; pinning, notices, locks Python, proteção da `main` e
required checks permanecem **PENDENTES DE DECISÃO/TRABALHO**, sem alteração especulativa
nesta rodada. As permissões efetivas foram observadas e registradas em §I.1.

## J — Integração da pilha

A ordem autorizada é `main ← #36 ← #37 ← #38`. A #36 e a #37 foram atualizadas por push
normal. A #38 incorporou o HEAD final da #37 por merge normal (`fa6413b`); o push normal
do fechamento concluiu (`5929b27..950da95`) e os checks finais dos três SHAs publicados
estão verdes. A integração em si permanece não autorizada.

Critérios para considerar a pilha tecnicamente pronta:

1. Regressão render completa com exit 0 e contagem registrada — **ATENDIDO LOCALMENTE**
   (365/364/0/0/1).
2. Prova H.264 sintética com MP4 e FFprobe, ou bloqueio documentado sem alegação de êxito —
   **BLOQUEIO DOCUMENTADO**, sem êxito.
3. Todos os checks obrigatórios verdes no SHA final de cada PR — **ATENDIDO** nos SHAs
   publicados `fc6e707` (10/10), `4255504` (6/6) e `950da95` (8/8); o commit documental
   final de fechamento tem CI próprio em observação após push normal.
4. `git diff origin/main...HEAD --check` limpo no HEAD commitado — **ATENDIDO**.
5. Nenhuma alteração de outra sessão perdida; nenhuma worktree externa criada —
   **ATENDIDO**, com exceções automáticas do harness declaradas em §K.1.
6. Aprovação humana em itens editoriais, visuais, comerciais, de licença e de proteção da
   `main` quando aplicável — **PENDENTE**.

Nenhum desses critérios foi substituído por teste legado FFmpeg. Nenhuma PR foi movida de
Draft, mesclada na `main` ou auto-mesclada.

## K — Pendências humanas e bloqueios

| Classificação | Item |
|---|---|
| **CI VERDE** | Checks dos SHAs finais `fc6e707` (#36, 10/10), `4255504` (#37, 6/6) e `950da95` (#38, 8/8) completed/success em 30/11/2026; o commit documental final de fechamento tem CI próprio em observação |
| **BLOQUEADO** | Prova H.264 sintética: Chromium fecha em `Target.setDiscoverTargets`; nenhuma terceira tentativa especulativa |
| **BLOQUEADO** | Auditoria estrita de mídia: oito `MIDIA_ORFA` preexistentes; remoção exige decisão do titular |
| **PENDENTE HUMANO** | Aprovação estética, editorial e comercial; decisão Arial/Arimo; aceite das capturas responsivas |
| **PENDENTE HUMANO** | Proteção da `main` e required checks ausentes; permissões efetivas de `video-preview.yml`; pinning de actions/Playwright; notices de licença; locks Python; scripts de instalação |
| **NÃO AUTORIZADO** | Merge na `main`, auto-merge, rebase, force push, deploy, publicação/agendamento e alteração de credenciais |

### K.1 — Portabilidade e exceções

Diretórios intencionais criados sob a raiz: `.workspace/logs/hf005/`,
`.workspace/logs/hf005/ui-responsive/`, `.workspace/tmp/hf005/` e subdiretórios de caches,
perfis Chromium e provas H.264 dentro de `.workspace/`. Nenhuma worktree foi criada ou
removida nesta rodada. Ferramentas portáteis usadas: Git Bash, Node 22, GitHub CLI 2.63.2,
FFmpeg/FFprobe 9.1-essentials e Chromium/Playwright 1255.

**Exceções automáticas do harness:** saídas longas de Grep, background e subagentes foram
gravadas pelo aplicativo em diretórios temporários do perfil do usuário
(`.qoder/tmp/.../tool-outputs/` e `%LOCALAPPDATA%/Temp/qoder-cli/...`); o SDK do navegador
interno também reside fora do checkout. Foram saídas automáticas, não artefatos
intencionais do projeto. A conformidade integral da regra de portabilidade permanece
**BLOQUEADA** por essas exceções, que devem ser declaradas no handoff final.

Temporários descartáveis e o inventário final de Git/worktrees serão registrados no
handoff de fechamento. Evidências locais não sincronizam entre estações; resultados que
precisarem sobreviver à retomada devem ser preservados no diretório versionado adequado
ou transferidos por autorização expressa.

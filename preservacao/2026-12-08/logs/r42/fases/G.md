# Fase G — implementação do primeiro preset (R4.2)

- **Item:** T-047 · **§** 11 da missão (linhas 719–870 de `docs/planejamento/R42-MISSAO-presets-comerciais.md`: G.1 estrutura narrativa, G.2 duração, G.3 motion, G.4 flexibilidade editorial) · **Depende:** T-046 (F)
- **Execução:** sessão `f759bef8-ae40-4bcd-b691-7650ffa2c198` · `runId`
  `04c2c4e8-cf6c-4a5b-8289-29358cd27890` · `attemptId` `9688babb-48fc-458a-ac1d-628325ae2269`
  · trava criada em 2026-12-06T22:17:01Z
- **`<RAIZ>`:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (host `Escritorio`)
- **Worktree:** `.workspace/worktrees/r42`, branch `feat/r42-presets-comerciais`, HEAD inicial `28563c1`
- **Commits desta fase:** `a29bbf4b1f673e8a3820909a95374c54344f51f2` (preset, projeto nativo,
  `.gitattributes`), `192398e4b9967c2513bb0cb5d71907c48edc0561` (documento + índices) e
  `ff2ce27` (âncora do intervalo da §11 no documento) e `0afe3f0` (remove caminhos locais obsoletos do
documento) — ponta da branch após push normal `28563c1..0afe3f0`
- **Versão canônica versionada:** `docs/planejamento/R42-FASE-G.md` — **318 linhas, 12 seções**
  (o corpo do commit `192398e` diz 316; o número correto é 318, e a linha do intervalo da §11 foi
  corrigida de 710–865 para 719–870 em `ff2ce27`)
- **Fonte da missão conferida nesta estação:** SHA-256 de `.workspace/tmp/r42/missao-r42-original.txt`
  = `0568c963e80d54547cf920bafce1f04a28ac9978575697bda990e342ee4c5376`

Natureza: **criação de artefatos novos** (1 projeto HyperFrames + 2 JSON de preset + 1 documento) e
**execução de gates já existentes**. Nada foi instalado globalmente; nenhum MP4 foi renderizado; o
Chrome foi usado apenas pelo `hyperframes check` (captura de quadros de diagnóstico), **com sandbox
ligada** e caches confinados no diretório local da tarefa (removido ao final). A campanha R4.1 e a pasta
`r41-candidato-c` não foram alteradas.

## Critério do item e como foi cumprido

| Exigência | Artefato | Prova |
|---|---|---|
| Definição de preset versionada e reutilizável | `platform/examples/presets/pc-saas-product-showcase.json` (`id`, `version 1.0.0`, `status experimental`, 5 cenas / 23 parâmetros / 5 slots) + instância pinada `…c001.instance.json` | `content:validate-preset` **exit 0** (`gates.txt`) |
| Sem strings da campanha R4 no template | projeto `renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase/` | varredura `verify-g2.mjs` → **NENHUMA OCORRÊNCIA**; exceção de identidade documentada no doc §4 |
| Validadores técnicos da composição passando | `validate-brand.py`, `check-motion.py`, `hyperframes lint`, `hyperframes check` | 6/6 OK · `ok true` 6 sidecars · `0/0/0` em 6 arquivos · `--strict` sem achados de lint/runtime/layout/motion/contrast |
| Documentação versionada | `docs/planejamento/R42-FASE-G.md` + linha nos dois índices | commits `192398e`, `docs(presets)` |
| Commit temático na branch da missão | `a29bbf4` + `192398e` | push normal `28563c1..192398e`, sem force, **sem PR, sem merge** |

## G.1 — estrutura narrativa

Cinco cenas, na ordem pedida: `s1-abertura` (hook, 4 s), `s2-demonstracao` (demonstration, 6 s),
`s3-recursos` (explanation, 5 s), `s4-valor` (proof, 6 s), `s5-encerramento` (cta, 4 s). Os campos
sugeridos pela missão viraram parâmetros com nome de cena (`hook-*`, `demo-*`, `recursos-*`,
`beneficio-*`) e slots (`midia-abertura`, `captura-principal`, `captura-recurso-a/b`,
`selo-encerramento`). Comportamentos pedidos (revelação tipográfica, entrada de camadas, destaque,
push-in, estabilização, revelação sequencial, alternância, permanência) estão implementados nas
timelines e travados por sidecar.

**Desvio declarado:** o campo "Narração", listado pela missão em todas as cenas, **não** virou
parâmetro. MKT-VIDEO-002 / VIDEO CLEAN manda entregar vídeo mudo com narração em TXT separado; a
política vigente prevalece sobre a sugestão da missão, e isso está escrito no doc §7.

## G.2 — duração

25 s comprovados da R4.1 mantidos, com `compatibility.duration = {25000, 25000}` — ou seja, **timing
fixo declarado como limitação**, exatamente a saída que a missão autoriza. O teto derivado do
catálogo continua 90 000 ms (R-FB-06), apenas mostrado pelo validador; a v1 não usa a folga. Nenhuma
timeline editável foi implementada.

## G.3 — motion

Timelines pausadas por cena, `tl.seek(0)` e registro em `window.__timelines[<id>]`; GSAP do
`vendor/` local; sem `Date.now`, `requestAnimationFrame`, `Math.random` ou rede. Asserções:
6 sidecars, host com 6 `appearsBy` + 4 `before` + 5 `staysInFrame`. `check-motion.py` → `ok true`,
`issues []`, durações 25/4/6/5/6/4.

## G.4 — varredura

`node .workspace/logs/r42/fases/G-evidencia/verify-g2.mjs` (16 arquivos do projeto fora `vendor/`, mais os dois
JSON e a proveniência) com agulhas normalizadas; 0 ocorrências. Duas correções de método foram
necessárias: separar tokens de identidade do tenant (`marca salao`, `agendamento online` — canônicos
em `brand-kit.json:5/:40/:41`) das agulhas de campanha, e exigir contexto nas regex de hora/data
(senão `16:9` vira horário e `0.9.103` vira data). Durante a fase, o próprio `provenance.json` tinha
citações literais de strings antigas e foi reescrito.

## Gates executados (transcrições em `.workspace/logs/r42/fases/G-evidencia/`)

| Gate | Arquivo | Resultado |
|---|---|---|
| `content:validate-preset` | `gates.txt` | exit 0 · `5/23/5` · teto 90 000 ms · instância com 20 valores (18 autorais + 2 travados injetados em `validate-preset.ts:947-949`) · 5 avisos de limite de camada |
| `check-motion.py --json` | `gates.txt` | `ok true`, sidecars 6, `issues []` |
| `validate-brand.py` × 6 | `gates2.txt` | "OK: conformidade tecnica de marca e VIDEO CLEAN verificada" nos 6 HTML |
| `verify-g2.mjs` | `gates2.txt` | `variáveis declaradas: 28 | parâmetros: 23 | slots: 5` · `VARIÁVEIS × CONTRATO: OK` · G.4 sem ocorrência |
| `hyperframes lint` | `lint2.json` | `ok true` 0/0/0, 6 arquivos, nenhuma composição desmontada |
| `hyperframes check --strict --samples 15 --at-transitions` | `check3.json` | `ok true`; lint/runtime/layout/motion `0/0/0`; contrast 24/24; únicos achados `craft film_silent` + `audio audio_none` = política |
| `native_sha.py` | `gates2.txt` | 19 arquivos, 240 591 bytes, `c1efc9a4e426c39d766728ba81d296c570e60f4681eb370ea57f37a6669b688a` |
| `blob_check.mjs` | — | os 19 blobs do índice têm exatamente os bytes do disco |
| typecheck / contratos / suíte | `platform.txt` | exit 0 · **335/335** · **1057 tests, 1050 pass, 0 fail, 7 skipped** |

Histórico da sessão de navegador: 3 passes de `check` (`check.json`, `check2.json`, `check3.json`),
cada um corrigindo algo real — 4 avisos de layout + 3 de craft no primeiro (geometria de s3/s4,
piso de 28 px nas tags, hold de `#s4-info`), 1 warning de lint `duplicate_media_discovery_risk` no
segundo (resolvido com `captura-placeholder-b.png` novo, FFmpeg determinístico), e o terceiro estrito
limpo. Nenhuma flag de sandbox do Chrome foi desativada; nenhum processo alheio foi terminado; os
processos desta execução fecharam com a execução.

## Correções e decisões da fase

- `s3`: duas janelas 16:9 empilhadas em `top: 400/800` para caber na faixa segura vertical
  (288–1248 px) mantendo rótulos legíveis; `s4`: cards reduzidos a 120–888 px.
- Anotações `data-layout-allow-safe-zone` (20) e `data-layout-allow-overflow` (11) só em transientes
  intencionais (entradas/saídas de cena e header fixo), cada uma conferida no `check` estrito.
- `#s4-info`: tween movido de 4,4 s para 3,2 s e sidecar para `bySec: 3.8` — o hold de leitura não
  podia começar tão tarde numa cena de 6 s.
- `.gitattributes`: três regras espelhando as do candidato C (`-text` no `vendor/*.js`,
  `text eol=lf` em `**/*.html`/`**/*.json`). Sem isso, `core.autocrlf=true` gravaria o GSAP com LF e
  o hash canônico deixaria de ser reproduzível em clone limpo (classe `ACH-01`). **Mudança em arquivo
  de governança versionado, exposta na branch para revisão do titular.**
- Nenhum arquivo novo sob `platform/src`, `platform/schemas` ou `platform/tests`: as suítes de
  inventário fechado da Fase F proíbem, e a Fase G não precisou delas.
- **Nada foi enfraquecido** para obter verde: validadores, guardrails, thresholds e testes ficaram
  como estavam; a allowlist de `guardrails.json` continua com as mesmas 5 entradas.
- `content:validate-pipeline` não foi executado (exige projeto/plan/beat-plan de campanha, fora de G)
  e a suíte Python local não roda por falta de `pytest` — nada foi instalado. Registrado como
  pendência, não como sucesso.

## Estado

- **Preset criado, validado e documentado; aprovado tecnicamente nos gates da estação.**
- **Não** aprovado visual, editorial ou comercialmente — isso pertence ao titular.
- **Sem** render de amostra, **sem** MP4, **sem** PR, **sem** merge, **sem** publicação.
- TaskFlow: T-047 `completed` neste run (critério do item integralmente comprovado acima).

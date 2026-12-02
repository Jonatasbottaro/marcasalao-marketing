# A-10 — Mapa arquitetural e reavaliação das duplicações (N-001, 01/12/2026)

Revisão **somente leitura** da operação N-001. Base: `origin/main` @ `f07c1c9a`, worktree
`<RAIZ>/.workspace/worktrees/n001`. Nenhum código foi refatorado; as linhas abaixo foram
conferidas por leitura de código nesta base. Propósito: localizar riscos de manutenção e dizer,
para cada duplicação apontada pelas auditorias anteriores, se é defeito ou defesa intencional —
**sem presumir que toda duplicação é defeito**.

## 1. Mapa de módulos (tamanho real medido nesta base)

Contagem por árvore, ignorando `.workspace/`, `node_modules/`, `dist/` e `__pycache__/`.

| Árvore | `.py` | `.ts/.tsx` | `.js/.mjs` | `.json` | `.md` | LOC Python | LOC TS |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `tools/` | 132 | 0 | 6 | 17 | 5 | 82 762 | — |
| ↳ `tools/tests/` | 56 | 0 | 0 | 0 | 0 | 29 198 | — |
| ↳ raiz de `tools/` | 76 | 0 | 0 | — | — | 53 564 | — |
| `platform/` | 0 | 136 | 1 | 51 | 1 | — | 34 152 |
| `.agents/` (skills/plugins de terceiros) | 40 | 28 | 204 | 62 | 569 | 9 584 | 882 |
| `orchestration/temporal/` | 0 | 53 | 2 | 4 | 2 | — | 7 410 |
| `renderers/hyperframes/` | 1 | 0 | 13 | 10 | 2 | 216 | — |
| `marcas/` | 17 | 0 | 0 | 22 | 35 | 1 875 | — |
| `tests/` (e2e) | 3 | 0 | 0 | 0 | 0 | 592 | — |
| `docs/` | 0 | 0 | 0 | 1 | 113 | — | — |
| `tenants/` + `schemas/` | 0 | 0 | 0 | 31 | 6 | — | — |

Risco estrutural visível no tamanho: **`tools/` concentra 53 564 LOC em 76 módulos de um só
diretório**, sem pacotes por responsabilidade. Os maiores (`video_studio.py` 3 847,
`studio_queue.py` 2 434, `review_dashboard.py` 2 382, `utm_report_importer.py` 1 639,
`workspace_doctor.py` 1 617) são candidatos naturais a divisão — **fora do escopo desta
operação** (§8.3 da missão: não refatorar motor/contratos).

## 2. Responsabilidades por função

| Função | Módulos responsáveis | Observação |
| --- | --- | --- |
| Planejamento | `tools/studio_planning.py`, `tools/campaign_calendar.py`, `tools/beat_plan*`, `platform/src/beat-plan-contract.ts` | beat plan é contrato TS; calendário é gerado |
| Validação de contratos | `tools/tenant_validator.py` (subset JSON Schema), `platform/` (Ajv **só em testes**), `schemas/*.json` | ver §4.4 |
| Validação editorial | `tools/editorial_qa.py` (7 lentes), `tools/campaign_proof.py`, `tools/release_audit.py` (8 domínios) | fail-closed |
| Composição | `renderers/hyperframes/compositions/` + `adapter/compose.mjs` (motor principal, MKT-VIDEO-003); `tools/render_pipeline.py`, `tools/render_local.py` (FFmpeg/legado) | três expressões de composição |
| Renderização | `tools/render_hyperframes.py` → `renderers/hyperframes/scripts/hf-adapter.sh` → Chromium; `build_video()` em `tools/build_video.py:64` (assinatura com `audio_path`/`subtitles_path`; o `-an` sai em `:121`) | `build_video.py` é o hub FFmpeg |
| Exportação/entrega | `tools/delivery_package.py`, `tools/publish_bundler.py`, `tools/handoff_bundler.py`, `tools/derivative_formats.py` | ZIP + SHA-256 |
| Auditoria | `tools/release_check.py` (orquestra 9 gates), `tools/release_audit.py`, `tools/workspace_doctor.py` | gate vermelho por estado local: ver [MIDIAS-ORFAS-E-GATES-N001](MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md) |
| Configuração por marca | `tenants/<id>/{brand-kit,guardrails}.json`, `tenants/<id>/campaigns/*.json`, `frame.md` | 5 tenants, 14 campanhas |
| Orquestração | `tools/video_studio.py` + `tools/studio_queue.py` (fila SQLite) ; `orchestration/temporal/` (piloto local) | Temporal **não** toca produção |
| Interface | `tools/studio/frontend/` (Astryx/React, build Vite) servida por `tools/video_studio.py` (HTTP em `127.0.0.1`) | painel não renderiza nada sozinho |

### Mapa de dependências (direções reais)

```
tenants/*.json + schemas/*.json ──► tools/tenant_validator.py ──► preset_runner / factory_cli /
        │                                                            editorial_qa / derivative_formats /
        │                                                            audio_tts / campaign_calendar
        └──────────────────────────► platform/ (Ajv só em testes; contrato TS próprio)

platform/ (CLI compilado) ──processo──► tools/produce_video.py ──► tools/render_pipeline.py ─┐
                                             tools/render_local.py ───────────────────────────┤
tools/render_hyperframes.py ──shell──► renderers/hyperframes/adapter/*.mjs ──► Chromium      ├─► tools/build_video.py
                                                                                             ┘        (hub FFmpeg: 27 importadores)
tools/video_studio.py ─► tools/studio_queue.py ─► {produce_carousel.py | render_hyperframes.py | produce_video.py}
tools/* ─► tools/render_local.py (hub Python: 48 importadores de utilitários de caminho/fs)
orchestration/temporal/package.json ─file:► platform/
```

Medido por `grep` de imports: **`render_local` é importado por 48 módulos** e
**`build_video` por 27** — os dois pontos de acoplamento mais altos do lado Python. A fronteira
`platform/` ↔ `tools/` é **de processo** (`tools/produce_video.py:70` exige o build da platform),
não de import — boa separação, e é onde mora o risco de divergência de contrato.

## 3. Três motores convivem (inventário de caminhos de render)

Caminhos **legítimos e documentados**:

1. **HyperFrames** — `tools/render_hyperframes.py:140` `run_adapter` →
   `renderers/hyperframes/scripts/hf-adapter.sh` → `hyperframes render`
   (`adapter/hf_adapter.mjs`); manifest com SHA-256 (`:300`), `captionsMode: 'clean'` (`:295`),
   promoção com rollback (`:324`), `--clean` (`:380`). Ainda: `tools/render_hyperframes_still.py`
   (PNG via `hyperframes snapshot`).
2. **VideoRequest/Studio FFmpeg** — `tools/produce_video.py` →
   `tools/render_pipeline.py:419` (`run_render_pipeline`), `tools/render_local.py`,
   `tools/produce_carousel.py`. Promoção canônica `render_local.promote_with_backup`
   (`tools/render_local.py:695`) chamada em `render_pipeline.py:934`, `render_local.py:882`,
   `render_hyperframes.py:324`, `delivery_package.py:490`.
3. **Fábrica legada** — `tools/preset_runner.py` (`build_video.transactional_export` em `:1287`)
   e `tools/factory_cli.py`; guardrails `requireSrt` preservam legenda + SRT
   (MKT-VIDEO-002 diz que esse caminho **não** foi alterado).

Caminhos **fora dessas três faixas**: são ferramentas de rodada anterior que montam FFmpeg por conta
própria, sem passar pela fila do Studio nem pela promoção canônica. Nem todos são descuidados —
`static_cards.py` e a família `produce_v3*`/`assemble_v3_delivery` geram manifesto e SHA-256 próprios
e resolvem FFmpeg de forma portável; o problema neles é **duplo contrato**, não ausência de higiene:

| Módulo | Evidência conferida | O que pula / o que faz por conta própria |
| --- | --- | --- |
| `tools/static_cards.py` | PNG puro-Python (`carousel_layout.encode_png`), CLI em `:792`, manifesto próprio `static-manifest.json` com SHA-256 em `:712-732` | **não** pula manifesto; pula promoção com rollback e não produz vídeo |
| `tools/produce_v3.py` / `tools/produce_v3_reel.py` | FFmpeg **portável** via `build_video.get_ffmpeg()` (`produce_v3.py:66-68`), gráfico ASS composto em **imagem parada** (`produce_v3.py:169-172`, `-frames:v 1`), reel codificado com `-an` (`produce_v3_reel.py:119-123`), SHA-256 no resultado (`:224`) | fila do Studio, `promote_with_backup` e manifesto de entrega (o manifesto vem do passo abaixo) |
| `tools/assemble_v3_delivery.py` | monta `media-manifest.json` em `:240-249`, com `autoPublish: false` e `status: "AGUARDANDO APROVACAO DO TITULAR"`; FFmpeg via `get_ffmpeg()` (`:155`) | **`:245` grava `"videoPolicy": {..., "srt": True}`** — contrato de política contrário a VIDEO CLEAN |
| `tools/editorial_compose.py` | `run_ffmpeg` próprio em `:188-189`, cache de filtros `:206-220` | promoção/manifesto |
| `tools/make_proof_assets.py` | `:128,:166` chamadas FFmpeg, ambas com `-an` (`:135,:176`) | material de prova; compatível com clean, fora da fila |
| `tools/edit_link_reel.py` | `:12` `shutil.which("ffmpeg")` com **fallback absoluto** para uma máquina específica; `:31` `os.makedirs("scratch")` relativo à raiz; `:36-37` `npx hyperframes render` com `shell=True`; `:84` `subtitles='…':force_style=…` queimado; `:91-96` injeta `anullsrc` + `-map 2:a -c:a aac` | **viola VIDEO CLEAN em 2 pontos** + portabilidade + raiz |

`:91-96` é o caso mais sutil: o MP4 final **tem** uma faixa de áudio (silenciosa, AAC 192k). Passa
em qualquer checagem informal de "sem narração" e reprova a regra "a exportação preferida não
contém nenhuma faixa de áudio" de AGENTS.md e do gate `release_audit.py:226-252`.

Não existem `tools/motion*.py` nem `tools/carrossel*.py` (o nome real é
`carousel_layout.py`/`produce_carousel.py`) — a referência a esses nomes em documentos antigos é
imprecisão documental, não módulo ausente.

### 3.1 Fronteira de interpretação que precisa de decisão do titular

O docstring de `produce_v3_reel.py:3-7` declara-se **VIDEO CLEAN** e, ao mesmo tempo, descreve
"legendas de tela curtas e sincronizadas (motor ASS/libass)" entregues junto de `legendas.srt`. O
mecanismo real é: o ASS é composto **dentro das imagens de cena** (`produce_v3.py:169-172`), e cada
cena vira MP4 com `-an` (`produce_v3_reel.py:119-123`). Ou seja, não há filtro `subtitles=` no vídeo
e não há faixa de áudio — mas o texto sincronizado **está queimado no quadro**.

`AGENTS.md`/MKT-VIDEO-002 proíbem "legendas narrativas queimadas" e permitem "títulos, destaques,
chips e CTA" como texto gráfico editorial (`.agents/skills/brand-visual-compliance/references/brand-tokens.md:27`).
Qual das duas categorias descreve as cenas do PILOTO-OPERACIONAL-001-V3 é **julgamento editorial, não
fato de código** — por isso não foi alterado nada aqui. A consequência prática precisa ser decidida
antes de usar essa esteira como modelo de campanha: se o texto ASS do v3 for considerado legenda
narrativa, as peças do piloto são não-conformes; se for texto gráfico, o `"srt": True` de
`assemble_v3_delivery.py:245` continua descrevendo um artefato entregue e não uma legenda queimada.

## 4. Reavaliação das duplicações apontadas

Formato: as 7 perguntas da missão (real? intencional? gera divergência? tem teste? impacto da
extração? precisa antes da v1? é seguro corrigir nesta operação?).

### 4.1 "Quatro caminhos de render com sobreposição"

1. **Real?** Parcialmente. Os três motores são distintos por decisão (MKT-VIDEO-003 mantém o
   legado como fallback); a duplicação real está nos **6 módulos ad-hoc** da tabela do §3, que
   reconstroem linha de comando FFmpeg à margem dos três.
2. **Intencional?** Sim para os motores (fallback explícito, selecionado por
   `renderer.adapter`); **não** para os ad-hoc — são provas vivas de rodadas anteriores.
3. **Pode produzir divergência?** Sim: `edit_link_reel.py` e `assemble_v3_delivery.py:245` já
   divergem da política vigente (legenda queimada/SRT obrigatório), e `--clean` é implementado
   independentemente em 6 arquivos, sem teste de equivalência entre eles.
4. **Há testes?** Para os três motores: sim — `test_build_video.py:140+` (`CleanModeContractTest`),
   `test_render_pipeline.py:1187-1230` (ausência de `.srt`, `captionsMode == 'clean'`,
   `audioStreams == 0`, MAE clean × legado), `test_studio_queue.py:556,:727-730`,
   `test_video_studio.py` e as provas `ci_*.py`. Para os ad-hoc: **não** (nenhum teste cobre
   `produce_v3*.py`, `assemble_v3_delivery.py`, `edit_link_reel.py`).
5. **Impacto da extração?** Alto. Unificar em um só renderer tocaria contratos de entrega,
   manifestos com SHA-256, a fila do Studio e 48 módulos que importam `render_local`.
6. **Necessário antes da v1?** **Não.** A homologação da primeira campanha real precisa é de
   *um* caminho declarado como vigente (HyperFrames) — os ad-hoc precisam de **marcação**, não de
   fusão.
7. **Seguro corrigir nesta operação?** Parcialmente: **marcar/classificar em documentação é
   seguro** (feito — §3 e ESTADO-ATUAL); mover/apagar módulos não é.

**Veredito:** não é um defeito de arquitetura; é **assento de legacy sem portão**. Ação
proposta: inventário de entry points de render com status (vigente/legado/prova) + teste que
afirme que todo render novo passa por `promote_with_backup`/`_promote_set`.

### 4.2 "Promoção transacional duplicada em quatro módulos"

Quatro implementações, com **graus diferentes de proteção** — a duplicação é real e **não é
equivalente**:

| Implementação | Backup | Rollback | Lock | Cita |
| --- | --- | --- | --- | --- |
| `promote_with_backup` | sim | sim | sim (`:487`, `:60`) | `tools/render_local.py:695` |
| `_promote_set` | sim (dir inteiro) | implícito via backup | sim | `tools/produce_carousel.py:139` |
| `transactional_export` | **não** | **não** | **não** | `tools/build_video.py:222` (usado por `preset_runner.py:1287`, `r002_pilot.py:230`, `ns002_pilot.py:852`) |
| `_atomic_write_json` ×5 | n/a (JSON) | `os.replace` + `finally` | não | `approval_cli.py:127` ≡ `publish_bundler.py:87` (**corpo idêntico**, só o docstring muda); `factory_cli.py:283` (sem limpeza em `finally`), `studio_review.py:67` (flush+fsync), `video_studio.py:276` (fsync + 6 tentativas para AV do Windows) |

1. **Real?** Sim — e a comparação de corpo mostra `approval_cli.py:127` e `publish_bundler.py:87`
   como cópia literal.
2. **Intencional?** As diferenças de `studio_review.py:67`/`video_studio.py:276` são intencionais
   (Windows/AV); `transactional_export` **sem rollback** aparenta histórico, não decisão.
3. **Pode produzir divergência?** Sim: uma entrega pelo caminho legado pode deixar diretório
   corrompido em falha no meio, enquanto o caminho canônico restaura a versão anterior. É o
   achado mais concreto desta auditoria.
4. **Há testes?** Sim, mas no ponto mais fácil: `test_build_video.py:112-128`
   (`test_failure_preserves_destination`) prova que uma falha **nos validadores** deixa o destino
   intacto, e `:130-137` prova a promoção atômica no caminho feliz. **Não** há teste que injete erro
   durante o laço de `os.replace` (artefato 1 promovido, artefato 2 falha) — exatamente o cenário em
   que `promote_with_backup` restaura e `transactional_export` deixa a entrega mista. A promoção
   canônica é coberta por `test_render_pipeline.py` e `test_studio_queue.py`.
5. **Impacto da extração?** Médio-baixo se for só **adotar `promote_with_backup` dentro de
   `transactional_export`** (mesmo assinante, chamadores inalterados); alto se for mover a
   responsabilidade para cima.
6. **Necessário antes da v1?** Recomendado: é a diferença entre "falha limpa" e "entrega
   corrompida". A primeira homologação real usa HyperFrames, então **não bloqueia** a v1.
7. **Seguro corrigir nesta operação?** **Não** sem autorização: muda comportamento de escrita do
   caminho legado, que MKT-VIDEO-002 declarou intocado. Fica como proposta técnica com teste de
   aceitação: *injetar erro após o primeiro `os.replace` e exigir restauração do backup.*

### 4.3 "VIDEO CLEAN verificado em três lugares"

Na verdade **não são três, é um leque em fronteiras diferentes** — e a maior parte é defesa
intencional:

| Fronteira | O que verifica | Exemplos conferidos por leitura |
| --- | --- | --- |
| Escrita (linha de comando FFmpeg) | não injeta `subtitles=` e força `-an` | `render_local.py:628,:637` (condicional) e `:669` (`-an`); `build_video.py:116` e `:121`; `preset_runner.py:422` e `:483`; `derivative_formats.py:396` |
| Pós-render (arquivo real) | ffprobe do MP4 + manifesto | `render_hyperframes.py:274` (`if inspection.get('audioStreams')`), `:295,:342` (`captionsMode: clean`); `derivative_formats.py:486-501`; `campaign_proof.py:787` |
| Gate (contrato/manifesto) | `guardrails.allowAudioTrack` × `ffprobe.audioStreams` | `release_audit.py:226-252` (dois erros distintos, um para cada política); `workspace_doctor.py:79-86,:352` |
| Fila/revisão (artefatos obrigatórios) | clean ⇒ vídeo+TXT; legado ⇒ +SRT | `studio_queue.py:1443` e `:1736-1738` (repassa `--clean`); `studio_review.py:649-650` |
| Config do trabalho | motor HF nunca queima legenda | `video_studio.py:2359-2363` |
| Skills de projeto (política) | config do tenant + `frame.md` | `campaign-factory/scripts/verify-delivery.py:80`; `brand-visual-compliance/scripts/validate-brand.py:276,:287` |
| Testes | asserts de 0 faixas / ausência de SRT | `test_build_video.py:140+`, `test_render_pipeline.py:1187-1230,:1450,:1500`, `test_studio_queue.py:556,:727-730`; skills: `test_hf004_skills.py:111-118,:318` |

1. **Real?** A repetição existe, mas **cada fronteira observa um objeto diferente** (linha de
   comando ≠ arquivo em disco ≠ manifesto ≠ config de marca). Não é a mesma asserção quatro
   vezes.
2. **Intencional?** Sim — é o padrão "fail-closed em toda fronteira de confiança" do projeto.
3. **Pode produzir divergência?** **Sim, e já produz em dois pontos**: `editorial_qa.py` não tem
   uma única menção a `clean`, `videoPolicy`, `requireSrt` ou `captionsMode` (busca no arquivo:
   zero ocorrências), e por isso `:292-294` emite `SRT_AUSENTE` como erro e `:378-383` emite
   `ENTREGA_SRT_AUSENTE` para toda campanha auditada — a lente #1 (`duracao_srt_manifest`, `:8-10`)
   parte da premissa de que todo entregável tem SRT. `assemble_v3_delivery.py:245` grava
   `"srt": True` num manifesto de entrega, e `edit_link_reel.py:84,:91-96` age como se a política
   antiga valesse. `release_check.py` **não** tem ffprobe próprio (orquestra apenas; `:11-29`).
4. **Há testes?** Sim para os caminhos canônicos (lista acima); nenhum teste cobre os ad-hoc.
5. **Impacto da extração?** Unificar a *verificação* em um único módulo traria ganho pequeno e
   risco grande (a verificação precisa acontecer em momentos distintos do ciclo).
6. **Necessário antes da v1?** **Não extrair.** **Sim** para corrigir as duas asserções
   contraditórias (`editorial_qa` vs clean, `assemble_v3_delivery:245`) — isso é consistência de
   política, não refactor.
7. **Seguro corrigir nesta operação?** O item de `assemble_v3_delivery.py:245` toca conteúdo de
   manifesto gerado; **registrado como pendência** em vez de alterado (a regra de não alterar
   contrato/fluxo de aprovação sem autorização prevalece). Nenhum dos dois foi modificado.

### 4.4 "Mini-validador Python sem paridade com Ajv" (A-09)

- **Real?** Não como duplicação: os dois validadores **não validam o mesmo objeto**.
  `tools/tenant_validator.py:70-73,:156-165,:262-315` carrega `schemas/*.json` e valida os
  arquivos reais de `tenants/<id>/`; o lado TS usa Ajv **somente em testes**
  (`platform/package.json:40` → `"ajv": "8.20.0"` em devDependencies; todos os imports de Ajv
  estão sob `platform/tests/` — `contract-harness.ts:13`, `contracts/asset-manifest-schema.test.ts:11`,
  `beat-plan-schema.test.ts:21`, `carousel-request-schema.test.ts:10`, `image-request-schema.test.ts:12`,
  `motion-plan-schema.test.ts:10`, `planning-suggestion-schema.test.ts:10`), e
  `platform/src/validate-tenant-policy.ts` valida um objeto **sintetizado**
  (`TenantPolicyContract`, `tenant-policy-contract.ts:101,:116-127,:204-213`) com chaves
  diferentes das do `guardrails.json` real (`schemaVersion, tenantId, forbiddenClaims,
  forbiddenUiElements, routeRules, hyperframes, audioPolicy`).
- **Intencional?** Sim: o runtime TS foi desenhado sem I/O. Não há leitura de `tenants/**` em
  nenhum arquivo de `platform/` (inspeção dos `readFileSync`: `cli-input.ts:88`,
  `validate-project-cli.ts:81`, `validate-composition-cli.ts:63`,
  `creative-execution-package-cli.ts:150`, `simulated-execution-writer.ts:142`).
- **Pode produzir divergência?** Sim, **duas** formas: (a) os dois modelos de "contrato de tenant"
  já divergem em formato; (b) o subset Python tem lacunas latentes.
- **O que o subset realmente implementa** (leitura direta de `validate_against_schema`,
  `tools/tenant_validator.py:94-153`): `type` com retorno antecipado na falha (`:98-100`,
  `_matches_type:76-92`, cujo `return True` de `:92` cobre `type` ausente, desconhecido ou escrito
  como lista), `const` (`:102`), `enum` (`:105`), `minLength`/`maxLength`/`pattern` só para
  string (`:108-114`), `minimum`/`maximum` só para número (`:116-120`), `minItems`/`maxItems`/
  `uniqueItems`/`items` **quando `items` é objeto** (`:122-137`), e `required`/`properties`/
  `additionalProperties` (inclusive como sub-schema, `:139-151`).
- **O que ele ignora em silêncio** (ausentes do corpo acima, verificado linha a linha):
  `$ref`, `$defs`/`definitions`, `allOf`/`anyOf`/`oneOf`/`not`, `if`/`then`/`else`,
  `dependencies`/`dependentRequired`, `patternProperties`, `propertyNames`,
  `minProperties`/`maxProperties`, `contains`, `prefixItems`, `items` como tupla, `format`,
  `exclusiveMinimum`/`exclusiveMaximum`, `multipleOf`. Uma keyword dessas num schema futuro
  **passa sem erro** onde o Ajv reprovaria. Duas divergências semânticas residuais: `pattern` via
  `re.search` Python (`:113`) em vez de regex ECMA, e `int()` nas bounds (`:110,:124`) em vez de
  validação de tipo da própria keyword. **Hoje é inofensivo**, medido em `schemas/brand-kit.schema.json` e
  `schemas/guardrails.schema.json` (os únicos dois): as keywords presentes são exatamente
  `type, properties, required, items, additionalProperties, const, enum, uniqueItems,
  minLength, maxLength, pattern, minimum, maximum, minItems, maxItems, description, $schema, $id,
  title` — nenhuma keyword não implementada. O risco é **latente**: vale até o primeiro schema novo.
- **Há testes?** Não há teste de paridade entre os validadores — é exatamente a pendência A-09
  já registrada na fila N-001.
- **Impacto da extração?** Baixo se for só o teste de paridade (fixtures que os dois consumam);
  grande se for portar o validador Python para Ajv: **26 arquivos de `tools/`** importam
  `tenant_validator` (medido por `grep`), e o gate `release_check` o executa dentro do processo.
- **Necessário antes da v1?** **Não** para a campanha; **sim** antes de adicionar um novo tenant
  com schema mais rico, porque uma keyword não implementada passa **silenciosamente**.
- **Seguro corrigir nesta operação?** Adicionar teste de paridade é seguro (não muda contrato).
  Falta de paridade *documentada* aqui; o teste em si entra em CP-05/CP-06 junto com a bateria.

## 5. Divergências novas encontradas nesta auditoria

| # | Achado | Evidência | Classe |
| --- | --- | --- | --- |
| D1 | Adapter **desconhecido** cai no default sem diagnóstico | `video_studio.py:570-577` + consumidor `save_work_renderer:1999-2016` | contradiz a promessa de "sem fallback silencioso" escrita em `:564` e no docstring `:2000` |
| D2 | `transactional_export` sem backup/rollback/lock | `build_video.py:222` | risco de entrega corrompida (§4.2) |
| D3 | `_atomic_write_json` copiado literalmente | `approval_cli.py:127` ≡ `publish_bundler.py:87` | duplicação pura |
| D4 | Duas asserções contrárias a VIDEO CLEAN | `assemble_v3_delivery.py:245`, `editorial_qa.py:292-294` e `:378-383` | consistência de política |
| D5 | Três listas de extensões de mídia independentes | `workspace_doctor.py:77` e `archives_guard.py:42` (`(".mp4", ".png")`) vs `release_check.py:49` (`("*.mp4", "*.wav")`) | cobertura de auditoria |
| D6 | Vendor de fonte copiado 3×, hash só do GSAP | `renderers/hyperframes/adapter/compose.mjs:28-51` (`GSAP_SHA256` guarda só `gsap.min.js`; os dois `.woff2` e a licença são copiados sem verificação) | determinismo/licença (A-07) |
| D7 | PoC fora de política e de raiz | `tools/edit_link_reel.py:12,:31,:36-37,:84,:91-96` | já registrada em A-11 |
| D8 | Esteira v3 se declara VIDEO CLEAN e queima texto de cena via ASS + entrega `legendas.srt` | `produce_v3_reel.py:3-7`, `produce_v3.py:169-172`, `produce_v3_reel.py:119-123`, `assemble_v3_delivery.py:245` | **decisão editorial do titular** (§3.1), não defeito de código comprovado |

D1 é estreito e tem de ser lido com exatidão, porque a maior parte do caminho **está certa**:
a criação de trabalho escolhe `PREFERRED_RENDERER_ADAPTER = 'hyperframes'` só quando
`tenant_hyperframes_ready` confirma (`:1828-1831`), `save_work_renderer` **levanta erro** com a
razão quando o runtime HF não está pronto (`:2007-2015`), e a fila força
`effective_captions_mode = 'clean'` sempre que a modalidade é HyperFrames (`:2359-2363`). O que
resta é o caso de string inválida: `_normalize_renderer` devolve o `default` sem avisar (`:577`) e,
em `save_work_renderer`, isso significa que o `if adapter == 'hyperframes'` de `:2007` é pulado e o
valor **bruto** segue para `save_work` em `:2016`, onde será renormalizado contra o adapter atual
(`:1963-1969`). Um `renderer: "hyperframe"` (digitação) ou `"temporal"` pousa no motor legado sem
nenhum diagnóstico — não confundir com o fallback de prontidão, que é explícito e falha alto.

D1 é o único achado que pode ser **corrigido com efeito previsível e contrato preservado**: emitir
um diagnóstico quando um adapter informado é rejeitado, sem mudar o valor escolhido. Isso é feito
em CP-05 (onboarding/diagnóstico), não aqui.

Duas correções positivas encontradas no mesmo exame (registram que a política **não** está solta):
`DEFAULT_RENDERER_ADAPTER = 'ffmpeg'` convive com `PREFERRED_RENDERER_ADAPTER = 'hyperframes'`
por decisão explícita (`:566-567`), e o default `'burned'` de `_normalize_captions_mode` (`:556`)
só tem efeito no caminho FFmpeg legado — o caminho HF não pode produzir legenda queimada.

## 6. O que esta auditoria deliberadamente não fez

- Não moveu, renomeou ou fundiu módulos; não mexeu em contratos públicos, fila ou fluxo de
  aprovação; não alterou `requireSrt`, guardrails nem schemas.
- Não "consertou" as duplicações de verificação de VIDEO CLEAN, porque a fronteira de cada
  verificação é o que as justifica.
- Nenhuma execução de teste é alegada nesta seção: §4 e §5 citam apenas testes **encontrados por
  leitura de código**. A execução da bateria é etapa própria (CP-09) e seus resultados reais vão no
  handoff e na descrição do PR.

## 7. Propostas técnicas para o que excede esta operação

A missão (§8.3) manda não refatorar motor, contratos públicos nem fluxo de aprovação, e produzir
proposta + testes de aceitação para mudanças maiores. Ficam propostas, **sem aplicação**:

| # | Proposta | Mudança mínima | Teste de aceitação |
| --- | --- | --- | --- |
| P1 | Dar rollback a `transactional_export` | chamar `render_local.promote_with_backup` dentro de `build_video.transactional_export` (`:222`), mesma assinatura, sem tocar chamadores | injetar exceção após o 1º `os.replace` de uma entrega de 2 artefatos e **exigir** os dois destinos com bytes anteriores; hoje o teste existente (`test_build_video.py:112-128`) só cobre falha pré-promoção |
| P2 | Teste de paridade Ajv × mini-validador | novo `tools/tests/test_tenant_validator_parity.py` com fixtures por keyword (`$ref`, `allOf`, `items` tupla, `format`, `exclusiveMinimum`), rodando o mesmo JSON nos dois validadores | o Python **reprova** onde o Ajv reprova para as keywords que diz implementar; para as não implementadas, o teste documenta a lacuna como xfail explícito (sem enfraquecer asserção) |
| P3 | Anúncio de extensões de mídia num único lugar | constante compartilhada importada por `workspace_doctor.py:77`, `archives_guard.py:42` e `release_check.py:49`, com `.jpg`/`.jpeg`/`.webp`/`.wav`/`.mp3` | teste que grava um `.jpg` órfão dentro de `02-reels-shorts/deliveries/` e **exige** erro do doctor (hoje é invisível) |
| P4 | Inventário de entry points de render | `tools/entrypoints.py` (ou doc versionado) classificando cada caminho como `vigente`/`legado`/`prova` + `status` no manifesto de saída | teste que falha se algum módulo chamar FFmpeg com `-an` ausente **e** não estiver na lista de exceções legadas |
| P5 | Alinhar `editorial_qa` a VIDEO CLEAN | lentes 1 e 3 (`:292-294,:378-383`) lerem `captionsMode`/`videoPolicy.srt` do manifesto antes de exigir SRT | campanha clean sem `.srt` passa; campanha legada com `requireSrt: true` continua reprovando se faltar SRT |
| P6 | Decidir `requireSrt` (A-15) e o caso v3 (D8) | **não é código**: é política do titular sobre guardrails e interpretação de legenda de cena | — |

P6 é bloqueante para a *reutilização* do piloto v3 como modelo, não para a base técnica.

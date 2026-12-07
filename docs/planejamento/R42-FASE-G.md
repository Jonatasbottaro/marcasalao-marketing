# R4.2 Fase G — primeiro preset implementado: `pc-saas-product-showcase` v1.0.0

Registro da §11 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
719–870: G.1 estrutura narrativa, G.2 duração, G.3 motion design, G.4 flexibilidade editorial).
Base: branch `feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`, HEAD inicial
`28563c1`. `<RAIZ>` é o `git rev-parse --show-toplevel` da estação; todos os caminhos abaixo são
relativos a ela. Estado: **experimental** — os gates técnicos passaram, mas não houve render de
amostra, não houve aprovação do titular e nada foi mesclado na `main`.

A missão pede o nome `saas-product-showcase`; o identificador implementado é
`pc-saas-product-showcase` porque o contrato da Fase F exige namespace `pc-` + kebab-case
(`platform/src/preset-contract.ts:28`, descrito em `docs/planejamento/R42-CONTRATO-PRESET.md:61`
e `:81`). A pasta do projeto HyperFrames espelha o id:
`renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase/`.

## 1. Decisão de referência (G.1 abre a seção 11)

A missão manda usar o **candidato C** como referência e proíbe transformar a pasta da R4.1 em
estrutura compartilhada e mutável. Foram criados artifacts novos; a pasta de referência
`renderers/hyperframes/compositions/marca-salao/r41-candidato-c/` não foi tocada, e nenhuma string,
asset ou id dela foi copiado para o template — apenas a *gramática* de host e de header, citada em
`assets/provenance.json` (`reference`). A definição reutilizável vive separada do projeto nativo:
o JSON do preset aponta para o projeto por caminho (`pc-saas-product-showcase.json:26-29`) e o
projeto permanece imutável; a campanha entra por `PresetInstance`.

## 2. Artefatos criados

| Caminho | Conteúdo |
|---|---|
| `platform/examples/presets/pc-saas-product-showcase.json` | `PresetDefinition` v1: 5 cenas, 23 parâmetros, 5 slots, 25 s fixos, 3 perfis verticais |
| `platform/examples/presets/pc-saas-product-showcase.c001.instance.json` | instância pinada de exemplo (material de demonstração): 18 valores autorais, 5 ligações de mídia |
| `renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase/index.html` | host nativo: 5 slots `class="clip"` contíguos (0+4, 4+6, 10+5, 15+6, 21+4), 1080×1920, 30 fps, 25 s |
| `.../compositions/s1-abertura.html` … `s5-encerramento.html` | cinco sub-composições em `<template>`, cada uma com seu `data-composition-variables` e sua timeline GSAP pausada com `tl.seek(0)` |
| `.../index.motion.json` + `.../compositions/*.motion.json` | 6 sidecars de asserções (`appearsBy`, `before`, `staysInFrame`) |
| `.../assets/captura-placeholder.png`, `captura-placeholder-b.png`, `selo-placeholder.png` | fallbacks autorais gerados por filtro FFmpeg (sem seed, sem ruído, sem tempo) |
| `.../assets/provenance.json` | proveniência dos três PNG, dos três arquivos vendorizados, da paleta, da tipografia e da política de mídia |
| `.../vendor/gsap.min.js` + `arimo-latin-400/700-normal.woff2` | dependências copiadas byte a byte do pacote do candidato C (hashes em `provenance.json:vendor`) |

Realocação posterior (Fase J, 06/12/2026): a `PresetDefinition` desta tabela passou a viver em
`presets/pc-saas-product-showcase/1.0.0.json`, o diretório que o catálogo `content:presets` varre; o
arquivo não mudou de conteúdo, só de caminho (`git mv` puro, byte a byte). A instância de exemplo
permanece em `platform/examples/presets/`. Convenção e motivo em [R42-FASE-J.md](R42-FASE-J.md).

Nenhum arquivo novo foi criado sob `platform/src`, `platform/schemas` ou `platform/tests`: as suítes
de inventário fechado da Fase F proíbem arquivos fora do conjunto declarado, e a Fase G não precisou
delas — o preset é dados + projeto nativo, validado pelo CLI que a Fase F já expõe.

## 3. Contrato: cenas, parâmetros e slots

### 3.1 Cenas (G.1 / G.2)

| Cena | `id` | função narrativa | duração |
|---|---|---|---|
| 1 Hook comercial | `s1-abertura` | `hook` | 4 000 ms |
| 2 Demonstração principal | `s2-demonstracao` | `demonstration` | 6 000 ms |
| 3 Recursos / filtros | `s3-recursos` | `explanation` | 5 000 ms |
| 4 Benefício / estado operacional | `s4-valor` | `proof` | 6 000 ms |
| 5 Encerramento | `s5-encerramento` | `cta` | 4 000 ms |

Soma 25 000 ms, e `compatibility.duration` é `{ minMs: 25000, maxMs: 25000 }`
(`pc-saas-product-showcase.json:24`): **timing fixo declarado como limitação**, exatamente a
saída que G.2 autoriza ("manter timing fixo na primeira versão e declarar a limitação"). O teto
derivado do catálogo continua 90 000 ms (R-FB-06), mostrado pelo validador; a v1 não usa essa
folga. Ver §8.

### 3.2 Parâmetros (23)

Requisito do contrato: todo parâmetro declara a cena a que pertence e mantém o `default` dentro do
`maxLength`; a varredura da §5 confere que a declaração está no arquivo dessa cena. Seis são obrigatórios: `hook-titulo`, `hook-destaque`, `demo-titulo`,
`recursos-titulo`, `beneficio-titulo`, `cta-encerramento`. Dois são travados (`editable: false`)
porque carregam identidade do tenant: `marca-exibicao` (default `Marca Salão`) e `dominio`
(default `marcasalao.com.br`).

| Cena | parâmetro | tipo | req. | limite |
|---|---|---|---|---|
| s1 | `hook-categoria` | string | não | 26 |
| s1 | `hook-titulo` | string | sim | 20 |
| s1 | `hook-destaque` | string | sim | 20 |
| s1 | `hook-subtitulo` | string | não | 22 |
| s2 | `demo-titulo` | string | sim | 30 |
| s2 | `demo-subtitulo` | string | não | 46 |
| s2 | `demo-texto` | string | não | 52 |
| s2 | `destaque-x` | number | não | 0–540 px |
| s2 | `destaque-y` | number | não | 0–440 px |
| s3 | `recursos-titulo` | string | sim | 30 |
| s3 | `recursos-texto` | string | não | 46 |
| s3 | `recurso-a-rotulo` | string | não | 18 |
| s3 | `recurso-b-rotulo` | string | não | 18 |
| s4 | `beneficio-titulo` | string | sim | 30 |
| s4 | `beneficio-a-rotulo` | string | não | 18 |
| s4 | `beneficio-a-valor` | string | não | 16 |
| s4 | `beneficio-b-rotulo` | string | não | 18 |
| s4 | `beneficio-b-valor` | string | não | 16 |
| s4 | `beneficio-info` | string | não | 52 |
| s5 | `marca-exibicao` | string | não | 14, **travado** |
| s5 | `cta-encerramento` | string | sim | 24 |
| s5 | `dominio` | string | não | 26, **travado** |
| s5 | `apoio-encerramento` | string | não | 40 |

### 3.3 Slots de mídia (5)

| Slot | cena | origem aceita | proporção | `onMissing` | obrigatório |
|---|---|---|---|---|---|
| `midia-abertura` | s1 | `screen-capture`, `tenant-asset-library` | 16:9 (1920×1080) | `authored-fallback` | não |
| `captura-principal` | s2 | `screen-capture`, `tenant-asset-library` | 16:9 | `block` | sim |
| `captura-recurso-a` | s3 | `screen-capture`, `tenant-asset-library` | 16:9 | `block` | sim |
| `captura-recurso-b` | s3 | `screen-capture`, `tenant-asset-library` | 16:9 | `block` | sim |
| `selo-encerramento` | s5 | `tenant-asset-library` | 1:1 (1080×1080) | `authored-fallback` | não |

`crop: "authored"` em todos: o recorte é geometria do template, não instrução de processamento.
Os três slots de captura bloqueiam porque a cena sem a interface real não demonstra nada; os dois
de marca têm fallback autoral para que o projeto nativo continue renderizável sozinho.

## 4. Varredura G.4 — o template não carrega a campanha R4

G.4 veda que fiquem permanentes no preset: "Agenda por profissional", "Mariana Silva", "Ana Souza",
"Studio Bella", "Confirmado", "Concluído", horários, datas da demonstração e títulos específicos.

Método: o script `verify-g2.mjs` (seção 11) percorre os 16 arquivos do projeto (fora
`vendor/`), extrai `data-composition-variables` de cada `<html>`, confere a identidade
parâmetro↔variável e depois varre **HTML, sidecars, `provenance.json` e os dois JSON de preset**
contra uma lista de agulhas normalizada (sem acentos, sem caixa):

```
agenda por profissional, mariana silva, ana souza, studio bella, confirmado, concluido,
cliente nao identificado, mechas, iluminacao, coloracao, escova, barbeiro, corte,
sexta-feira, profissional, r4-agenda, c-2026-11
```

Duas correções de método foram necessárias para a varredura não gerar falso positivo:

- **Tokens de identidade são classe separada.** `marca salao` e `agendamento online` aparecem no
  cabeçalho de todas as cenas e não são conteúdo de campanha: são a identidade do tenant, fixada em
  `tenants/marca-salao/brand-kit.json:5` (`displayTitle`), `:40` (`headerOverlay.label`) e `:41`
  (`badgeText`). O script os lista como exceção explícita em vez de contá-los como ocorrência.
- **Horas e datas exigem contexto.** A regex de relógio é suprimida quando a vizinhança contém
  `aspect`, `ratio` ou `profile` (senão `16:9` vira horário), e a regex de data é restrita a
  `dd/mm` para não pegar `0.9.103` nem versões.

Resultado da execução desta fase: **NENHUMA OCORRÊNCIA** de agulha de campanha. Os dois JSON e o
`provenance.json` foram reescritos durante a fase para não citar strings antigas nem como exemplo.

A instância de exemplo (`...c001.instance.json`) usa texto neutro e autodeclarado
(`beneficio-info: "Exemplo de instancia — dados ficticios"`), e o `campaignId`
`c-2026-12-exemplo-saas-showcase` é marcador de demonstração, não campanha real. **Isso é material
de teste: não é aprovação editorial nem comercial** — essa decisão pertence ao titular.

## 5. Vínculo preset ↔ composição

Cada cena declara suas variáveis no próprio `<html data-composition-variables>`: 5 + 6 + 6 + 6 + 5 =
**28**, exatamente os 23 parâmetros + 5 slots da definição. O script da §4 verifica, para cada uma:

- identidade de `type`, `maxLength`, `min`/`max` e `default` com o parâmetro correspondente,
  e que cada declaração está no arquivo da cena prevista no contrato (prefixo `sN-`);
- existência de um binding `data-var-text="<id>"` ou `data-var-src="<id>"` no HTML, com o atributo
  autoral preservado como fallback;
- que os arquivos apontados como fallback de mídia existem em disco;
- que nenhum id declarado fora do contrato aparece na composição;
- que a instância respeita comprimento/faixa/obrigatoriedade e não reabre parâmetro travado, e que
  cada mídia liga um slot declarado, com tipo e origem aceitos, cobrindo os slots obrigatórios.

Saída: `variáveis declaradas: 28 | parâmetros: 23 | slots: 5` e `VARIÁVEIS × CONTRATO: OK`.

Dois fatos do motor que a v1 precisa respeitar e que ficam registrados aqui:

- **Escopo do binding é por sub-composição.** As variáveis são declaradas no `<html>` de cada cena,
  não no host. O host **não** tem `data-variable-values`: passagem de valores pelo host não alcança
  o escopo da sub-composição nesta versão do motor, e as sobreposições por CLI chegam às cenas.
- **Escalares viram custom properties.** `destaque-x` / `destaque-y` são consumidos como
  `calc(var(--destaque-x, 200) * 1px)` e `calc(var(--destaque-y, 118) * 1px)`
  (`compositions/s2-demo.html:78-79`), com a declaração em `:10-11` (`role: "style"`, 0–540 e
  0–440 px). A faixa existe para o retângulo de destaque não sair do painel.

## 6. Motion design (G.3)

Preservados os padrões úteis listados pela missão: transform (translate/scale), opacity, stagger
por deslocamento de `start` nos tweens, reveal com máscara de linha (`s1`), push-in do painel
(`s2`), highlight por anel (`s2-ring`, `s3-ring`), foco alternado nos dois cards de valor (`s4`) e
transição controlada de saída (`tl.to("#sN-stage", { y: -140, opacity: 0 })` no fim de cada cena).

Reproduzibilidade: as cinco timelines são criadas com `gsap.timeline({ paused: true })`, terminam em
`tl.seek(0)` e se registram em `window.__timelines[<id>]`; GSAP é carregado do `vendor/` local; não
há `Date.now()`, `requestAnimationFrame`, `Math.random()` nem chamada de rede em nenhuma cena. O
sidecar do host agrega seis `appearsBy` (`#s1-kicker`, `#s1-band`, `#s2-panel`, `#s3-card-b`,
`#s4-card-b`, `#s5-cta`), quatro `before` encadeando as cenas e os cinco `staysInFrame` de cabeçalho.

## 7. Identidade do tenant e desvios declarados

A missão exige que a identidade venha dos contratos oficiais, não de configuração duplicada em cada
template. Estado real desta v1:

- **Cumprido nos campos de campanha.** `marca-exibicao` e `dominio` existem como parâmetros
  travados cujos `default` são `Marca Salão` e `marcasalao.com.br`, iguais a
  `tenants/marca-salao/brand-kit.json:4` (`brandName`) e `:7` (`domain`). A trava impede que uma
  instância reescreva a identidade.
- **Desvio registrado no cabeçalho.** O chrome `MARCA SALAO` + selo `AGENDAMENTO ONLINE` está
  literal nos cinco HTMLs de cena. Os valores coincidem com o canônico
  (`brand-kit.json:5`, `:40`, `:41`) e com a gramática de header do
  `tenants/marca-salao/frame.md:44-47` e `:121`, mas a fonte é o template, não o contrato. Motivo
  técnico: as variáveis têm escopo por sub-composição (§5), então um binding de identidade
  precisaria de uma variável travada repetida nas cinco cenas ou de uma etapa de injeção em build —
  que é justamente o território das Fases H/I. **Fica como pendência explícita, não como
  conformidade.**
- **Tipografia.** `frame.md:33` fixa `Arial`; o projeto vendoriza **Arimo** (métricamente
  compatível, OFL 1.1) sob a família `Marca Salão Sans` (`index.html:8-19`), com `Arial` no
  fallback da stack. Herança do candidato C, declarada em `assets/provenance.json:typography`; a
  razão é o ambiente de render não garantir a fonte do sistema.
- **Cores.** Paleta de vídeo do tenant, sem valores novos: `#121620`, `#222C40`, `#F5C107`,
  `#4F8CFF`, `#28B463`, `#F5F7FA`, `#B4C0D2`, `#0E121C` (`provenance.json:identity`).
- **Narração.** G.1 lista "Narração" em todas as cenas; a política vigente MKT-VIDEO-002 / VIDEO
  CLEAN (AGENTS.md, 26/11/2026) manda entregar vídeo mudo com a narração em TXT separado. A v1 não
  tem campo de narração no template nem faixa de áudio: **a narração passa a ser produto da
  campanha, não parâmetro do preset.** Conflito entre a missão e a política resolvido a favor da
  política, declarado aqui.
- **Áreas seguras.** Geometria ajustada às faixas comuns de Reels/Shorts/TikTok em 1080×1920
  (topo ≥ 288 px, base ≤ 1248 px, laterais 120–888 px): `s3` empilha duas janelas 16:9 em
  `top: 400/800`, `s4` recolhe os dois cards para 120–888 px. As anotações
  `data-layout-allow-safe-zone` (20) e `data-layout-allow-overflow` (11) marcam apenas casos
  intencionais — entradas/saídas transitórias de cena e o header fixo — e cada uma foi conferida no
  `check` estrito (transientes que cruzam a faixa durante ~0,35 s, regime permanente dentro dela).

## 8. Gates técnicos executados

Comandos rodados nesta estação, com as saídas reais capturadas no diretório local da tarefa
(`<RAIZ>/.workspace/…`, estação-local e fora do Git — ver §11). A v1 declara
`capabilities` de preview/variables (`pc-saas-product-showcase.json:17-23`).

| Gate | Comando | Resultado |
|---|---|---|
| Contrato do preset | `npm run --silent content:validate-preset -- --preset … --instance …` (em `platform/`) | **exit 0** — "Preset contract is valid.", `pc-saas-product-showcase@1.0.0`, 3 perfis, cenas/parâmetros/slots `5/23/5`, teto 90 000 ms (R-FB-06), instância `pc-saas-product-showcase-c001` com 20 valores |
| Motion | `python .agents/skills/motion-quality-reviewer/scripts/check-motion.py --project-dir <projeto> --json` | **exit 0** — `ok true`, sidecars 6, `issues []` |
| Marca / VIDEO CLEAN | `python .agents/skills/brand-visual-compliance/scripts/validate-brand.py --tenant tenants/marca-salao --composition <arquivo>` | **6/6 OK** — "conformidade tecnica de marca e VIDEO CLEAN verificada" para o host e as cinco cenas |
| Lint do motor | `hyperframes lint <projeto>` (CLI 0.9.103 absoluta) | **exit 0** — `ok true`, `errorCount/warningCount/infoCount 0/0/0`, `filesScanned 6`, nenhuma composição desmontada |
| Check com Chrome | `hyperframes check --strict --samples 15 --at-transitions <projeto>` | **exit 0** — `lint`, `runtime`, `layout`, `motion`, `contrast` com `0/0/0`; `contrast` 24/24 aprovados; único achado restante é `craft film_silent` + `audio audio_none`, que são a política VIDEO CLEAN, não defeito |
| Identidade de contrato | `node <tarefa>/verify-g2.mjs` | **exit 0** — §4 e §5 |
| Regressão da plataforma | typecheck + suíte `platform` | typecheck limpo; contratos **335/335**; suíte completa **1057 tests / 1050 pass / 0 fail / 7 skipped** |

Os 20 valores da instância validada são os 18 autorais + os 2 travados, injetados do `default` pelo
validador (`platform/src/validate-preset.ts:947-949`) — não são valores que a campanha tenha escrito.

As cinco linhas de aviso do validador são os limites da camada de contrato, não falhas desta fase:
`NATIVE_PROJECT_HASH_NOT_CHECKED`, `VARIABLES_NOT_DECLARED_IN_COMPOSITION`, `MEDIA_FILE_NOT_CHECKED`
("a camada de contrato nao toca disco nem HTML"), `PRESET_PENDING_SOURCE_RULE @P-FB-03` e `@P-YT-03`.
A verificação de hash e de mídia que a camada não faz é exatamente o trabalho das Fases H/I.

## 9. Hash canônico do projeto nativo e a allowlist

Pelo algoritmo oficial (`tools/video_studio.py:923` `native_project_inventory`: percorrer sem
`.hyperframes`, recusar symlink, exigir `index.html`, somar `caminho + \0 + bytes + \0` em ordem
léxica):

- **19 arquivos, 240 591 bytes**
- `c1efc9a4e426c39d766728ba81d296c570e60f4681eb370ea57f37a6669b688a`

O roteiro de cálculo é uma réplica local de `native_project_inventory` (`native_sha.py`, na pasta da tarefa) e
foi conferido reproduzindo o hash já conhecido do candidato C, antes de medir o projeto novo.

**Este hash não foi adicionado a `tenants/marca-salao/guardrails.json`.** A allowlist continua com
as mesmas 5 entradas, e a missão proíbe acrescentar hash desconhecido à allowlist global. A
inscrição é decisão do titular/revisão na Fase I, não consequência automática de a composição ter
passado nos gates.

**Portabilidade do hash entre estações.** O digest lê bytes do disco, e `core.autocrlf` é `true`
nesta estação, então o blob versionado precisa coincidir com o arquivo medido — o mesmo risco
`ACH-01` que a R4.1 tratou para o candidato C. Foram acrescentadas ao `.gitattributes` três regras
espelhando as do candidato C: `-text` para `vendor/*.js` (o GSAP vendorizado contém CR) e
`text eol=lf` para `**/*.html` e `**/*.json` do projeto. Prova: `git rev-parse :<caminho>` +
`git cat-file -s` para os 19 arquivos (`blob_check.mjs`, na pasta da tarefa) — **todos os
blobs têm exatamente os bytes do disco**, então o hash `c1efc9a4…` é reproduzível em clone limpo.
Alterar `.gitattributes` é mudança em arquivo de governança versionado e fica exposta nesta branch
para revisão; nenhuma outra regra do arquivo foi tocada.

## 10. Limitações e o que não foi provado

- **Timing fixo de 25 s.** Duração não parametrizável na v1 (G.2). Ajustar cena exige editar a
  definição, os cinco `durationMs` e os slots do host juntos.
- **Nenhum render de amostra.** O `check` usa Chrome para capturar quadros de diagnóstico; não foi
  produzido MP4, então "render VIDEO CLEAN sem faixa de áudio" não é alegado nesta fase.
- **Sem aprovação humana.** A revisão visual, editorial e comercial pertence ao titular; o preset
  fica `status: "experimental"` (`pc-saas-product-showcase.json:8`) por isso.
- **Instância é exemplo.** Caminhos `midia/*.png` da instância não apontam para arquivos
  verificados: o gate de contrato declara `MEDIA_FILE_NOT_CHECKED`. As mídias reais entram na
  instanciação de cada campanha.
- **Perfis com fonte pendente.** `P-FB-03` e `P-YT-03` continuam sem fonte oficial certificada no
  catálogo; o contrato mantém o aviso em vez de silenciá-lo.
- **`content:validate-pipeline` não foi executado.** Ele exige `--project/--composition/
  --output-plan/--beat-plan` de um pipeline de campanha, fora do escopo de G. A suíte Python
  local também não roda por falta de `pytest` no interpretador do sistema, e nada foi instalado.
- **Nenhum validador, guardrail, threshold ou teste foi enfraquecido** para obter verde. As
  correções feitas nesta fase foram geométricas (s3/s4), de timing (`#s4-info` 4,4 s → 3,2 s com o
  sidecar em 3,8 s), de mídia (novo `captura-placeholder-b.png` para eliminar
  `duplicate_media_discovery_risk`) e de redação da proveniência.

## 11. Como reproduzir nesta estação

Ferramentas usadas sem instalação global e sem escrever fora de `<RAIZ>`: CLI HyperFrames **0.9.103**
por caminho absoluto, FFmpeg portátil de `.workspace/tools/ffmpeg`, Python e Node já no PATH. Caches
e temporários confinados no processo:

```
export TEMP TMPDIR=<RAIZ>/.workspace/tmp/r42/fase-g/temp
export PUPPETEER_CACHE_DIR=<RAIZ>/.workspace/tmp/r42/fase-g/puppeteer
export XDG_CACHE_HOME=<RAIZ>/.workspace/tmp/r42/fase-g/xdg-cache
export HYPERFRAMES_CACHE_DIR=<RAIZ>/.workspace/tmp/r42/fase-g/hf-cache
export HYPERFRAMES_FONT_CACHE_DIR=<RAIZ>/.workspace/tmp/r42/fase-g/font-cache
```

Chrome rodou **com sandbox** (nenhuma flag de desativação), no máximo uma execução de navegador por
fase, e os artefatos de `.hyperframes/` do projeto são descartáveis — a estação que quiser repetir
o `check` só precisa saber que o hash canônico do projeto não muda enquanto esses artefatos ficarem
fora da árvore versionada.

Os três roteiros usados como prova (`verify-g2.mjs` da §4/§5, `native_sha.py` e `blob_check.mjs` da
§9) **não são versionados**: ficaram na pasta local da tarefa e foram preservados como evidência em
`<RAIZ>/.workspace/logs/r42/fases/G-evidencia/`, que o Git não sincroniza. O método de cada um está
descrito nas seções acima e é reprodutível; se a Fase H precisar do mesmo varredor como gate
recorrente, a decisão de transformá-lo em ferramenta versionada (com teste) é dela, não consequência
desta fase.

## 12. Pendências levadas para as próximas fases

1. **Fase H** — tratar os 23 parâmetros como dados: a injeção via `data-var-text` precisa de
   teste de escape (o motor escreve texto, não HTML) e os dois números precisam de coerção
   validada; §12 da missão já pede isso.
2. **Fase I** — resolver a identidade do tenant no cabeçalho por contrato (variável travada por
   cena ou injeção em build) e submeter o hash `c1efc9a4…` à revisão que decide sobre a allowlist.
3. **Fase J+** — preview estático e, com autorização, o primeiro render de amostra em VIDEO CLEAN
   para fechar "MP4 sem faixa de áudio" com evidência.
4. Documentar o contrato de duração quando houver tempo para editar timing com testes: hoje a v1
   declara 25 s fixos e o validador só verifica a consistência com o teto do catálogo.

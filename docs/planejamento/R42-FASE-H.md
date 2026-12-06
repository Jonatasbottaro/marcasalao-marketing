# R4.2 Fase H — parametrização segura

Registro da §12 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
871–926: H.1 textos, H.2 overflow, H.3 mídias, H.4 URLs, H.5 código confiável). Base:
branch `feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`, HEAD inicial
`0afe3f0` (ponta da Fase G). `<RAIZ>` é o `git rev-parse --show-toplevel` da estação; os
caminhos abaixo são relativos a ela. Estado: **camada implementada e testada** — não há
entrega de variáveis para o motor (Fase K), não há render de amostra e nada foi mesclado
na `main`.

A Fase H não cria superfície nova de entrada: ela é a camada que recebe a instância já
validada pelo contrato da Fase F (`platform/src/validate-preset.ts`) e produz, com
verificações que o contrato de dados não pode fazer, o único artefato que a instância
pode vir a alimentar: um objeto JSON `{id: valor}` consumido pelo motor HyperFrames via
`--variables-file`. A arquitetura é a da Fase E (`R42-ARQUITETURA-PRESETS.md`): o projeto
nativo permanece imutável e a campanha entra só como dados.

## 1. Os três módulos da camada

| Módulo | Papel | Missão |
|---|---|---|
| `platform/src/preset-variables.ts` | produtor **puro** de variáveis: funde `values` + vínculos de mídia em `{id: valor}`, com defesa em profundidade sobre a instância validada | H.1, H.2, H.4 |
| `platform/src/preset-media-verify.ts` | verificação **física** das mídias da instância contra a raiz de staging da tentativa | H.3 |
| `platform/src/preset-composition-verify.ts` | conferência das declarações do projeto nativo (`data-composition-variables`, `data-var-src`) | H.5 |

O contrato de dados ganhou uma única constante nova, `PRESET_MEDIA_MAX_BYTES`
(`preset-contract.ts`: imagem 20 000 000 bytes, vídeo 200 000 000 bytes), para não haver
segunda fonte de verdade do teto; e `isStagingMediaPath` passou a ser exportado porque a
regra lexical do caminho de staging é reutilizada pela verificação física.

A integração entre as três camadas (chamá-las na ordem certa e gravar o
`variables.json` da tentativa em disco) é trabalho da Fase K — instanciador — e foi
deixada de fora desta fase de propósito: o produto desta fase é a superfície segura,
coberta por testes, não o fluxo de execução.

## 2. H.1 — textos como dados

O produtor só emite primitivos (`string`, `number`, `boolean`) e chaves fechadas: cada
chave tem de ser um id declarado em `parameters` ou o `slotId` de um vínculo de mídia da
instância; qualquer chave fora disso é recusada (`PRESET_VARIABLES_INPUT_INVALID`). Não
existe API que receba HTML, CSS, seletor, expressão JavaScript, template ou comando de
shell — o valor não é interpolado em nada nesta camada; a escrita no documento é trabalho
do motor, que aplica `data-var-text` como `textContent`.

O quadro de ataque da missão foi testado valor a valor
(`platform/tests/preset-variables.test.ts`, `PAYLOADS`): aspas simples e apóstrofo,
aspas duplas, acentos e cedilha, caracteres especiais, **quebras de linha**, sequências
HTML-like (`<script>alert(1)</script>`, `<img onerror=…>`, `</div><!-- -->&amp;`),
JS-like (`${process.env.SECRET}`, `require("child_process")`, backtick), URLs malformadas
e unicode (emoji, árabe, hebraico, japonês, zero-width). Todos atravessam **byte a byte**:
a saída é comparada com a entrada, e um round-trip `JSON` confere que a serialização é
pura.

A instância entra já validada, mas o produtor reconferência (defesa em profundidade, não
substituto): tipo por campo, número finito, booleano, enum dentro das opções, texto sem
bordas de espaço. Instância forjada com chave intrusa, `NaN` ou enum fora das opções é
recusada.

## 3. H.2 — overflow com recusa legível

Texto acima do limite do campo é recusado com `PRESET_VARIABLES_VALUE_OVERFLOW` e uma
mensagem que junta três informações para o operador corrigir: a mensagem do campo
(`errorMessage` da definição), o limite aplicado (o `maxLength` declarado ou o padrão do
contrato, 500) e o tamanho recebido, além do pedido explícito "Reduza o texto". O detalhe
estruturado (`detail`) carrega `parameterId`, `label`, `received`, `limit` e `hint`.

Não existe redução automática de tipografia — H.2 veda reduzir a fonte indefinidamente.
A autoridade do tamanho de exibição é o `maxLength` que a própria cena declara na
composição: se a definição anunciar mais que o orçamento da cena, a verificação de H.5
reprova com `PRESET_PARAMETER_BUDGET_CONFLICT` antes de qualquer campanha usar o campo.

## 4. H.3 — verificação física das mídias

`verifyPresetMediaFiles(definition, instance, {stagingRoot})` fecha, nesta camada, o
`MEDIA_FILE_NOT_CHECKED` que o contrato registra como não comprovado (risco R-E1 da
Fase E). Para cada vínculo de mídia, nesta ordem:

1. **Lexical**: `slotId` existe e aceita o tipo; `origin` está nas origens do slot; o
   caminho tem a forma relativa autorizada (regra `isStagingMediaPath` do contrato —
   barras normalizadas, sem `.`/`..`/`\`); a extensão pertence ao tipo
   (`.png/.jpg/.jpeg/.webp` para imagem, `.mp4/.mov` para vídeo).
2. **Contenção física**: o destino é resolvido pelo ancestral existente mais próximo
   (`realTarget`) e comparado por componentes contra a raiz real de staging
   (`realpathSync.native` — no Windows isso resolve junction); escape reprova com
   `PRESET_MEDIA_PATH_ESCAPE`. Em seguida, **caminho lexical caminhado componente a
   componente com `lstat`**: qualquer componente symlink/junction reprova, mesmo quando
   aponta para dentro da raiz. A ordem importa: só resolução física deixaria um junction
   invisível após o `realpath`; só caminhada lexical deixaria escapar por ancestral.
3. **Arquivo**: `lstat` exige arquivo regular (`NOT_REGULAR_FILE` recusa diretório).
4. **Tamanho**: teto por tipo (`PRESET_MEDIA_MAX_BYTES`), antes de ler bytes.
5. **Tipo real por bytes**: assinatura PNG (89504E47…), JPEG (FFD8FF) e WebP
   (RIFF+WEBP, com VP8/VP8L/VP8X) para imagem; caixa `ftyp` no deslocamento 4 para
   vídeo (MP4 e MOV legítimos compartilham a família `ftyp`, com marcas `isom` etc.).
   Tipo divergente da extensão reprova.
6. **Dimensões de imagem** decodificadas do cabeçalho (IHDR do PNG; primeiro SOF válido
   do JPEG; canvas dos três chunks WebP) e conferidas contra a faixa do contrato
   (64–7680 px). Imagem é lida inteira — a leitura completa é a prova de integridade
   desta camada; vídeo lê só os 64 bytes iniciais.
7. **O que não é provado sai declarado**: dimensões de vídeo ficam em
   `unverified: MEDIA_VIDEO_DIMENSIONS_NOT_CHECKED` — nunca sucesso silencioso; o probe
   real de vídeo é estágio do adaptador de render.

A pendência histórica R7 não foi reaberta como investigação independente (vedação da
missão), e o código novo não introduz vetor de acesso: só `lstat`/`openSync` de leitura
sobre caminho já contido.

## 5. H.4 — política de URL

Um valor-string que o parser reconhece como URL **executável** é recusado
(`PRESET_VARIABLES_URL_SCHEME_FORBIDDEN`): `javascript:`, `data:`, `blob:`,
`filesystem:`, `file:` e `vbscript:`. O parser WHATWG remove tab e quebra de linha antes
de ler o esquema, então obfuscações como `javascript\u0009:alert(1)` e
`java\nscript:alert(1)` são pegas pela análise — o mesmo comportamento do
`inspectHttpHref` do contrato de composição, que esta camada espelha.

Uma URL http(s) reconhecida precisa estar na forma canônica `scheme://host` (um valor
como `https:\example.com`, que o parser normaliza para `//`, reprova por não estar na
forma canônica). Texto que o parser não reconhece como URL — incluindo "Atendimento:
das 8h as 18h", `HTML-like: …` e URLs malformadas sem host — atravessa como dado
inerte: nenhum valor-texto da v1 alimenta atributo `href`, então a política é defesa
contra futuro campo de link, não filtro de prosa.

## 6. H.5 — código confiável: declarações do projeto nativo

`verifyPresetComposition(definition, {repoRoot})` percorre os HTML do projeto nativo e
confere que os pontos onde o operador pode atuar existem como declarações da autoria:

- **Parâmetro**: todo id de `parameters` precisa estar declarado em
  `data-composition-variables` do projeto, com tipo compatível com a v1 do motor
  (`string`/`number`/`boolean`/`enum`; `color` é vedado na v1 e reprova como
  `PRESET_PARAMETER_TYPE_MISMATCH`) e igual ao tipo do contrato; o `maxLength` da
  definição não pode exceder o orçamento declarado pela cena (`BUDGET_CONFLICT`).
- **Slot de mídia**: precisa estar declarado como variável `string` e ter binding
  `data-var-src` no HTML (`PRESET_SLOT_BINDING_MISSING`); é o que fecha, no nível do
  projeto, o anúncio de capacidade do contrato.
- **Falha nunca é sucesso silencioso**: JSON não interpretável — inclusive atributo
  corrompido por apóstrofo, que corta a extração antes do fechamento — reprova com
  `PRESET_COMPOSITION_DECLARATION_UNPARSABLE`. A detecção conta as ocorrências do
  literal do atributo: um arquivo que **contém** `data-composition-variables=` mas não
  produz extração válida é falha, não "arquivo sem declarações" (que é legítimo para
  arquivos sem variáveis). Variável repetida em dois arquivos reprova.

Fato de convenção consolidado nesta fase: `composition.project` da definição é o **próprio
valor `--native-project`** (caminho relativo a partir da raiz do checkout, já validado
pela Fase F, que exige que comece com `renderers/hyperframes/compositions/`). O
verificador resolve esse caminho diretamente — não existe segunda nomenclatura a
reanexar; a primeira tentativa desta fase duplicava o prefixo e foi corrigida antes do
commit.

## 7. Inventário fechado das fatias existentes

Os três módulos novos entram nas listas fechadas que as fases anteriores instituíram
(sem afrouxar agulha alguma): `PRESET_SOURCE_FILES` em
`platform/tests/beat-plan-validation.test.ts` (que também valida o inventário do disco)
e os conjuntos `presetLayerBasenames` em
`platform/tests/composition-validation.test.ts` e
`platform/tests/project-validation.test.ts`. A verificação de pureza da camada
(`platform/tests/contracts/preset-schema.test.ts`) passou a cobrir os três arquivos
novos: nenhum cita ferramenta de fornecedor ou dado de campanha, e `marca-salao`
continua com casa única em `preset-contract.ts`.

## 8. Gates executados

| Gate | Comando (em `platform/`) | Resultado |
|---|---|---|
| Suíte completa | `npm test` | **1086 tests / 1079 pass / 0 fail / 7 skipped** (Fase G fechou com 1057/1050; os +29 são desta fase) |
| Contrato da Fase G | `npm run --silent content:validate-preset -- --preset examples/presets/pc-saas-product-showcase.json --instance examples/presets/pc-saas-product-showcase.c001.instance.json` | **exit 0** — "Preset contract is valid."; as cinco linhas de aviso são as mesmas da Fase G (limites da camada de contrato, não defeitos) |
| Projeto real × definição | `platform/tests/preset-composition-verify.test.ts` | 28 variáveis declaradas nas 5 cenas = 23 parâmetros + 5 slots; 5 bindings `data-var-src`; 6 arquivos varridos |

Correção de segurança dentro da fase: a primeira versão da caminhada antisymlink percorria
o **caminho físico** (após `realpath`), onde um junction do meio do caminho já tinha sido
resolvido e ficava invisível. A versão final caminha o **caminho lexical** componente a
componente antes de qualquer leitura de conteúdo.

## 9. Limitações e o que não foi provado

- **Nenhum `variables.json` em disco.** A entrega do objeto ao motor (arquivo de
  variáveis da tentativa) é da Fase K; esta fase não escreve fora de teste.
- **A camada de contrato continua reportando `VARIABLES_NOT_DECLARED_IN_COMPOSITION` e
  `MEDIA_FILE_NOT_CHECKED`.** É separação de camadas proposital: o validador de dados
  não abre disco nem HTML; as duas lacunas têm agora verificadores próprios, chamados
  pelo fluxo da Fase K.
- **Dimensões de vídeo não verificadas** (código `MEDIA_VIDEO_DIMENSIONS_NOT_CHECKED`).
- **Nenhum render de amostra** e nenhum hash submetido: `NATIVE_PROJECT_HASH_NOT_CHECKED`
  e a allowlist do tenant são matéria da Fase I.
- **Nenhum validador, guardrail, threshold ou teste foi enfraquecido.** As listas de
  inventário fechado receberam *arquivos novos* com as agulhas originais intactas, e a
  verificação de pureza passou a cobrir os arquivos novos.

## 10. Como reproduzir nesta estação

```
cd <RAIZ>/platform
npm test
npm run --silent content:validate-preset -- --preset examples/presets/pc-saas-product-showcase.json --instance examples/presets/pc-saas-product-showcase.c001.instance.json
```

Sem instalação global, sem rede, sem navegador (a suíte não abre Chrome) e sem escrita
fora de `<RAIZ>`: os fixtures de disco das suítes de mídia e de composição vivem em
`platform/dist/.preset-*-tmp-*` e são removidos no fim da execução.

## 11. Pendências levadas para as próximas fases

1. **Fase I** — hash do projeto nativo e decisão sobre a allowlist do tenant
   (`NATIVE_PROJECT_HASH_NOT_CHECKED` segue aberto); identidade do cabeçalho por
   contrato (pendência herdada da Fase G).
2. **Fase K** — instanciador: chamar `validatePresetInstance` →
   `verifyPresetComposition` → `verifyPresetMediaFiles` → `buildPresetVariables` e
   gravar o `variables.json` da tentativa; aí o `MEDIA_FILE_NOT_CHECKED` da instância
   real fecha com evidência.
3. **Fase O** — o gate de render continua sendo `--strict-variables` do motor.

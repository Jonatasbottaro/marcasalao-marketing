# Registry e Componentes HyperFrames — HF-004.1 Fase 5

**Data da verificação:** 28/11/2026. **Branch:** `codex/hyperframes-creative-hf004`.
**Base da rodada:** `75f8ca9add3c9f41703f9444610514c3939efef0`; o HEAD final fica no manifesto externo do pacote.
**Escopo:** consumo real dos itens registry instalados, sem confundir presença de arquivo,
hash íntegro, preview isolado ou colagem manual com integração em uma composição final.

A fonte executável é o código versionado. Este documento registra o resultado da prova
[`registry-consumption.mjs`](../../renderers/hyperframes/tests/registry-consumption.mjs),
executada sem render, instalação, atualização de pacotes ou uso de cache como evidência.

## 1. Resultado executável

| Item | Resultado |
|---|---|
| Comando | `node renderers/hyperframes/tests/registry-consumption.mjs` |
| Runtime usado | Node `v26.13.1`; requisito do projeto: Node ≥22 |
| Exit code | **0** |
| Checks aprovados | **13** |
| Limitações registradas | **14** |
| Tentativas de rede | **0** |
| Referências remotas no payload executado | **0** |
| Log local atual | `.workspace/logs/hf004/registry-consumption-recheck-01.log` |
| Log histórico preservado | `.workspace/logs/hf004/registry-consumption-final.log` |
| Aprovação visual/comercial humana | **Não afirmada** |

O log é local e ignorado pelo Git. A prova é reproduzível a partir dos arquivos
versionados e das dependências já lockadas; não depende do log para passar.

## 2. Proveniência, versão e licença

### 2.1 Fato comprovável comum

- O runtime instalado é `hyperframes` **0.9.103** e `@hyperframes/producer`
  **0.9.103**, fixados em `package.json` e `package-lock.json`. A licença declarada no
  pacote `hyperframes` é **Apache-2.0**.
- O processo de instalação é o registry HyperFrames descrito pela skill
  `hyperframes-registry`: componentes ficam em `compositions/components/`; blocks ficam
  em `compositions/`. A origem upstream declarada é
  `heygen-com/hyperframes`, com manifesto em `registry/registry.json` e metadados por
  item em `registry-item.json`.
- O arquivo [`hyperframes.lock.json`](../../renderers/hyperframes/hyperframes.lock.json)
  registra **26 hashes SHA-256**: 12 artefatos versionados e 14 assets preservados
  somente em local privado. A prova confere todos os 26 quando os assets locais estão
  presentes e, em checkout limpo, confere os 12 versionados e registra a ausência dos
  14 como limitação explícita. Há 12 imagens do carrossel, uma fonte, um logo, nove
  componentes, dois blocks e o `TEMPLATE.md`.
- A cópia `compositions/marca-salao/carousel-circle-4.html` é byte a byte idêntica à
  entrada lockada `compositions/carousel-circle-4.html`; ambas têm SHA-256
  `94dcefbbd6a3ef3db90fa39d8f5686199e333cc7842854f192883eadfb995a2a`.

### 2.2 Limite de proveniência por item

O lock **não** guarda commit upstream, versão semântica, autor, `registryDependencies`
nem licença de cada item. Os `registry-item.json` usados na instalação não foram
preservados na árvore. Portanto:

- **Origem comprovável:** categoria e caminho de instalação do registry, mais o hash
  local exato.
- **Versão comprovável:** não há versão por item; o hash SHA-256 é o identificador do
  snapshot instalado. A compatibilidade exercitada é com o runtime 0.9.103.
- **Licença comprovável:** não está declarada no HTML nem no lock. A licença
  Apache-2.0 do runtime **não** deve ser inferida para os itens do registry.

Essa lacuna permanece pendente de resgate do metadado upstream antes de uma alegação
licence-by-license. O teste não usa cache do catálogo para preencher a lacuna.

### 2.3 Dependências de execução

- GSAP local: **3.15.0**, SHA-256 `c3a03a345e45bc954cd48c43f11572891f5dca7a5d99348d5bc14753a728618c`
  no blob versionado (LF) ou `4408f4ab8934650f768d140eff159cc29df34a710d731e7e34baa64d506504fc`
  no checkout Windows (CRLF). Os dois representam o mesmo vendor fixado.
  O cabeçalho declara a licença padrão GreenSock e contém URLs informativas; não são
  recursos carregados pela composição.
- `linkedom` **0.18.15**, licença **ISC**, já presente no lock npm. É usado somente
  como superfície DOM da prova; não é um segundo motor de render.
- Oito dos onze itens registry ainda declaram `<script src>` para GSAP CDN 3.14.2 no
  arquivo bruto: seis dos nove componentes, `carousel-circle-4` e `ai-chat-reveal`.
  `typewriter`, `inline-highlight` e `fade-through` não trazem tag de script; suas
  receitas de timeline estão em comentários.
- Namespaces SVG `http://www.w3.org/...` são identificadores de namespace, não
  acessos de rede.

### 2.4 Identidade local dos itens

Os hashes abaixo são prefixos para leitura; o teste compara os 64 caracteres do lock.

| Item | Tipo | Arquivo | SHA-256 | Dependências comprovadas |
|---|---|---|---|---|
| `push-in` | componente | `compositions/components/push-in.html` | `e6b899e011c2…` | GSAP; sem asset externo |
| `typewriter` | componente | `compositions/components/typewriter.html` | `98b1a2780a8c…` | receita GSAP; fontes do sistema |
| `ui-focus-zoom` | componente | `compositions/components/ui-focus-zoom.html` | `137fca93541c…` | GSAP; slot opcional de mídia |
| `fade-through` | componente | `compositions/components/fade-through.html` | `f3355c517ee2…` | receita GSAP |
| `curtain-reveal` | componente | `compositions/components/curtain-reveal.html` | `9bfd9ec72d42…` | GSAP; slot opcional de mídia |
| `inline-highlight` | componente | `compositions/components/inline-highlight.html` | `5063977e75ef…` | receita GSAP |
| `match-cut` | componente | `compositions/components/match-cut.html` | `34ffaa62e703…` | GSAP |
| `hw-callout-circle` | componente/self-preview | `compositions/components/hw-callout-circle.html` | `598205b47502…` | GSAP; `assets/fonts/Caveat-700-latin.woff2`; geometria SVG |
| `logo-sting` | componente | `compositions/components/logo-sting.html` | `d120e9f7f8e7…` | GSAP |
| `carousel-circle-4` | block | `compositions/carousel-circle-4.html` | `94dcefbbd6a3e…` | GSAP; 12 imagens locais; `Image.decode()` |
| `ai-chat-reveal` | block | `compositions/ai-chat-reveal.html` | `b4ce0e312425…` | GSAP; `assets/hyperframes-logo-white.svg` |

## 3. Mapa de integração e efeito visível

Estados usados:

- **FUNCIONAL:** o contrato do item é exercitado em um consumidor real, ainda que com
  adaptação declarada.
- **PARCIAL:** parte do markup/CSS/JS é consumida, mas o visual, o contrato de variáveis
  ou o envelope permanece divergente.
- **EXPERIMENTAL:** existe preview ou execução isolada, sem qualificação de integração.
- **NÃO INTEGRADO:** não há montagem ou consumo do artefato nas composições finais.

| Item | Consumidor real | Efeito visível esperado | Estado | Evidência e limite |
|---|---|---|---|---|
| `typewriter` | `reel-v4/compositions/hook-v4.html`, montado por `reel-v4/index.html` | Kicker é revelado por passos; cursor pisca | **FUNCIONAL (adaptado)** | Consome classe, CSS de `max-width`, `--hf-type-progress` e `--hf-caret-opacity`. Copia/adapta a receita com `steps(29)` e texto fixo; não monta `typewriter.html` nem executa seu script `getVariables`. |
| `inline-highlight` | `hook-v4.html`, linha `#hk-line-b` | Marcador amarelo cresce atrás de “mais organizada.” | **PARCIAL** | Conserva `.hf-inline-highlight` e `--hf-highlight-scale`, mas substitui o pseudo-elemento `::after` e as variáveis de tint/espessura/origem por `.hk-highlight` com `background-size`. |
| `push-in` | Host de prova `registry-render/*`; nenhum no Reel v4 | Texto “FOCO”/“IMPACTO” e aproximação por `intensity` | **EXPERIMENTAL (render isolado)** | Template, CSS e JS reais montados por `data-composition-src`; A/B renderizados. O Reel v4 tem transforms de câmera próprios e não contém tokens `.pi-`. |
| `ui-focus-zoom` | Host de prova `registry-render/*`; nenhum no Reel v4 | Pan/zoom até âncoras diferentes; halo verde visível em A e ausente em B | **EXPERIMENTAL (render isolado)** | Slot, markup `.ufz-*`, CSS e JS reais montados; A/B renderizados. Há recortes e avisos de safe zone; os anéis `.ag-focus`/`.hr-focus` do Reel são código independente. |
| `fade-through` | Nenhum | Saída, wash central e entrada com parâmetros de cor/força/forma | **NÃO INTEGRADO** | Variáveis e receita executam isoladamente; não há tokens `.hf-fade-through` no Reel. |
| `curtain-reveal` | Nenhum | Cortinas abrem e revelam slot, com pelmet/spotlight opcionais | **NÃO INTEGRADO** | Instalado e lockado; não há tokens `.cvr-` no Reel. Não foi executado nesta prova. |
| `match-cut` | Nenhum | Corte seco entre cenas com círculo na mesma geometria | **NÃO INTEGRADO** | Instalado e lockado; não há tokens `.mc-` no Reel. Não foi executado nesta prova. |
| `logo-sting` | Host de prova `registry-render/*`; nenhum no Reel v4 | Wordmarks “MARCA SALÃO”/“HYPERFRAMES”; acento violeta/azul | **EXPERIMENTAL (render isolado)** | Template, CSS e JS reais montados; A/B renderizados. CTA usa código próprio, sem `.ls-`. |
| `hw-callout-circle` | Somente o self-preview do próprio arquivo | Elipse manual, rabisco, conector e label manuscrito | **EXPERIMENTAL** | Não é montado no Reel. Depende de fonte local e APIs geométricas SVG; layout/pintura não foram qualificados em browser. |
| `carousel-circle-4` | `carrossel-4-cards.html` via `data-composition-src` | 12 imagens em caminho Bézier fechado, profundidade, escala e entrada escalonada | **PARCIAL** | O block executa, mas o wrapper diverge em duração, variáveis e registro de timeline; `background` não é lido pelo block. |
| `ai-chat-reveal` | Nenhum | Conversa digitada/streamed seguida de end-card | **NÃO INTEGRADO** | Apenas instalado e lockado; não há tokens `.acr-` nem montagem no Reel. |

O Reel v4 canônico monta exatamente cinco cenas: `hook-v4.html`, `agenda-v4.html`,
`horarios-v4.html`, `agendamentos-v4.html` e `cta-v4.html`. Nenhuma delas é um arquivo do
registry. A integração existente é, portanto, seletiva e adaptada.

### 3.1 Ficha completa por item — Fase 5

**R1** = `registry-consumption.mjs` (DOM/JS/GSAP, sem pintura).
**R2** = host HyperFrames real, check em browser e render A/B descrito na seção 4.2.
“Origem registry” abaixo significa a origem upstream **declarada**; commit e versão
semântica por item não foram preservados. O identificador verificável é o hash da
seção 2.4. “Não declarada” é o estado real da licença do item, não uma inferência.

| Nome | Origem | Versão / identificador | Licença | Dependências | Arquivo instalado | Composição que usa | Resultado visual | Teste executado |
|---|---|---|---|---|---|---|---|---|
| `push-in` | Registry HyperFrames | Hash `e6b899e011c2…`; sem versão semântica | Não declarada | GSAP local 3.15.0 | `compositions/components/push-in.html` | `.workspace/tmp/hf004/registry-render/{a-01,b-02}`; não no Reel | A “FOCO”, B “IMPACTO”; escala/intensidade diferente | R1 + R2 |
| `typewriter` | Registry HyperFrames | Hash `98b1a2780a8c…`; sem versão semântica | Não declarada | Receita GSAP; fontes do sistema | `compositions/components/typewriter.html` | `reel-v4/compositions/hook-v4.html`, por adaptação | Revelação do kicker e cursor no hook | R1; render/check do Reel v4 |
| `ui-focus-zoom` | Registry HyperFrames | Hash `137fca93541c…`; sem versão semântica | Não declarada | GSAP local; slot opcional de mídia | `compositions/components/ui-focus-zoom.html` | `.workspace/tmp/hf004/registry-render/{a-01,b-02}`; não no Reel | Enquadramento/zoom diferentes; halo presente em A, ausente em B; recortes registrados | R1 + R2 |
| `fade-through` | Registry HyperFrames | Hash `f3355c517ee2…`; sem versão semântica | Não declarada | Receita GSAP | `compositions/components/fade-through.html` | Nenhum | DOM/paint/força mudam; aparência final não renderizada | R1 |
| `curtain-reveal` | Registry HyperFrames | Hash `9bfd9ec72d42…`; sem versão semântica | Não declarada | GSAP; slot opcional | `compositions/components/curtain-reveal.html` | Nenhum | Não observado em browser | R1: hash/origem somente |
| `inline-highlight` | Registry HyperFrames | Hash `5063977e75ef…`; sem versão semântica | Não declarada | Receita GSAP | `compositions/components/inline-highlight.html` | `reel-v4/compositions/hook-v4.html`, parcialmente adaptado | Marcador amarelo cresce atrás de “mais organizada.” | R1; render/check do Reel v4 |
| `match-cut` | Registry HyperFrames | Hash `34ffaa62e703…`; sem versão semântica | Não declarada | GSAP | `compositions/components/match-cut.html` | Nenhum | Não observado em browser | R1: hash/origem somente |
| `hw-callout-circle` | Registry HyperFrames | Hash `598205b47502…`; sem versão semântica | Não declarada | GSAP; Caveat local; SVG | `compositions/components/hw-callout-circle.html` | Somente self-preview do próprio arquivo | Elipse/rabisco/conector; não qualificado em browser | R1: hash/origem; self-preview não aprovado |
| `logo-sting` | Registry HyperFrames | Hash `d120e9f7f8e7…`; sem versão semântica | Não declarada | GSAP local 3.15.0 | `compositions/components/logo-sting.html` | `.workspace/tmp/hf004/registry-render/{a-01,b-02}`; não no Reel | Wordmark e acento mudam entre A/B; hold final | R1 + R2 |
| `carousel-circle-4` | Registry HyperFrames | Hash `94dcefbbd6a3e…`; sem versão semântica | Não declarada | GSAP; 12 imagens locais; `Image.decode()` | `compositions/carousel-circle-4.html` | `carrossel-4-cards.html`, wrapper com divergências | 12 cards em caminho Bézier; imagem/velocidade mudam a pose | R1; sem render final do wrapper |
| `ai-chat-reveal` | Registry HyperFrames | Hash `b4ce0e312425…`; sem versão semântica | Não declarada | GSAP; logo SVG local | `compositions/ai-chat-reveal.html` | Nenhum | Não observado em browser | R1: hash/origem somente |

`curtain-reveal`, `match-cut` e `ai-chat-reveal` permanecem **não integrados** e são
candidatos à remoção futura somente após decisão de escopo; não foram removidos nesta
tarefa. `push-in`, `ui-focus-zoom` e `logo-sting` estão **experimentais com render
isolado**, não aprovados para o Reel v4 ou para publicação.

## 4. O que a prova executa

A prova lê os artefatos reais e executa seu markup/CSS/JS em contextos VM isolados:

1. Confere versões, licenças declaradas dos pacotes, hash do GSAP e os hashes do lock;
   assets locais ausentes são registrados como limitação, nunca como arquivo validado.
2. Audita referências remotas nos 11 arquivos registry brutos.
3. Remove somente tags `<script src>` remotas da cópia montada e injeta o GSAP local
   fixado. Não reescreve markup, CSS ou JS inline dos componentes.
4. Bloqueia `fetch` e `XMLHttpRequest`; registra qualquer tentativa como falha.
5. Executa templates e snippets reais, variáveis via `window.__hyperframes.getVariables()`
   e timelines GSAP pausadas com `seek(...)`, incluindo retrocesso para repetir o estado.
6. Confere que o DOM montado não contém referências HTTP/HTTPS, excetuando namespaces
   SVG, que não são recursos de rede.

Casos com mudança de parâmetro e seek observados:

| Caso | Parâmetro alterado | Resultado observado |
|---|---|---|
| `push-in` | `intensity` | Escala final `1.08` → `1.18`; seek/retrocesso determinístico |
| `typewriter` | `text`, `tone`, `caret` | Texto, cor e formato do cursor mudam; progresso `0 → 0.5 → 0.5` |
| `inline-highlight` | `tint`, `thickness`, `origin` | Propriedades CSS mudam; escala intermediária `0.906086` |
| `fade-through` | `wash`, `strength`, `shape` | Paint, força e gradiente mudam; wash `1` em 0,35 s e retorno reproduzível |
| `ui-focus-zoom` | `zoom`, âncora, accent, halo, slot | Transform de câmera e presença do halo mudam; seek reversível |
| `logo-sting` | `wordmark`, `accent` | Texto/cor mudam; flash em 0,55 s e hold reproduzível |
| `carousel-circle-4` | `image1`, `speed` | 12 cards; pose em 2 s muda com velocidade; seek reversível |
| Hook canônico | Receita fixa do Reel | Progresso do typewriter e escala do highlight evoluem e retrocedem |

### 4.1 Limites do harness

- LinkeDOM não faz layout, pintura, seleção real de fontes nem decode de vídeo/imagem.
  O stub de `Image.decode()` apenas permite que o runtime assíncrono do carrossel avance.
- Os resultados provam DOM, propriedades CSS, execução JS e matemética GSAP; não provam
  aparência final, legibilidade, enquadramento ou qualidade comercial.
- `typewriter`, `inline-highlight` e `fade-through` publicam a receita da timeline em
  comentários. A prova transcreve essas receitas para timelines pausadas; o JS de
  variáveis é executado sem alteração.
- O GSAP fixado contém `gsap.com` no cabeçalho de licença e em uma mensagem de warning.
  Essas URLs não são acessadas: os guards registram zero tentativas e o payload da
  composição montada não contém referências remotas.

### 4.2 Prova renderizada em browser — `push-in`, `ui-focus-zoom`, `logo-sting`

O gerador versionado
[`prepare-registry-render-proof.py`](../../renderers/hyperframes/tests/prepare-registry-render-proof.py)
cria dois projetos HyperFrames reais. Cada um monta os três componentes por
`data-composition-src`, com slots contíguos de 0–4 s, 4–8,5 s e 8,5–10,7 s. A única
alteração no conteúdo dos componentes é a remoção da tag CDN GSAP 3.14.2; o host carrega
o GSAP local 3.15.0 com hash verificado. O manifesto de cada variante registra hashes da
fonte e da cópia montada, variáveis, runtime, política de rede e `humanApproval: false`.

Variantes exercitadas:

| Componente | Variante A | Variante B |
|---|---|---|
| `push-in` | `text=FOCO`, `intensity=standard` | `text=IMPACTO`, `intensity=bold` |
| `ui-focus-zoom` | âncora 64/36, zoom 1,6, halo verde visível | âncora 58/44, zoom 2,0, halo oculto, acento azul |
| `logo-sting` | `wordmark=MARCA SALÃO`, acento violeta | `wordmark=HYPERFRAMES`, acento azul |

Resultado técnico dos renders:

| Métrica | A | B |
|---|---:|---:|
| Check normal | exit 0; lint/runtime/layout/motion/contraste/craft/áudio aprovados | exit 0; lint/runtime/layout/motion/contraste/craft/áudio aprovados |
| Avisos do check normal | lint 1, layout 8, craft 1 | lint 1, layout 13, craft 1 |
| Check strict | exit 1 por avisos; zero erros | exit 1 por avisos; zero erros |
| Codec / geometria | H.264, 1080×1920, 30 fps, 321 frames, `yuv420p` | Idem |
| Duração / áudio | 10,7 s; 1 stream de vídeo; 0 áudio | Idem |
| SHA-256 do MP4 | `4fec8adc12b475c696a0c390b41918c4ecddeba92b7bd4a7c683dc3257bf4306` | `c0ec38443ee4e5693dc4f975b1ab8a3366a69f079534528ce5e05ae960525acc` |

A comparação de pixels usa intervalos correspondentes dos dois vídeos:

| Intervalo | PSNR médio | SSIM `All` | Leitura |
|---|---:|---:|---|
| 2,5–3,95 s (`push-in`) | 24,027936 dB | 0,983008 | Texto e intensidade mudam; fundo permanece semelhante |
| 7,3–8,45 s (`ui-focus-zoom`) | 15,558291 dB | 0,901806 | Pan/zoom e halo produzem a maior diferença |
| 9,6–10,69 s (`logo-sting`) | 23,038900 dB | 0,982089 | Wordmark/acento mudam; fundo permanece semelhante |
| 0–10,69 s (composição completa) | 19,863498 dB | 0,960989 | Diferença agregada não idêntica |

A inspeção visual dos frames 3,8 s, 7,8 s e 10,4 s confirma “FOCO” versus “IMPACTO”,
mudança de enquadramento e halo, e “MARCA SALÃO” versus “HYPERFRAMES”. A cena da agenda
apresenta recortes de título/header e elementos fora da safe zone em ambas as variantes;
o strict também aponta `composition_file_too_large` e `text_below_floor`. Esses achados
impedem classificar a prova como arte final aprovada, mas não invalidam a demonstração de
que os parâmetros alteram o resultado renderizado.

Evidências locais:

- projetos/manifestos: `.workspace/tmp/hf004/registry-render/a-01/` e `b-02/`;
- MP4s: `.workspace/tmp/hf004/registry-render/registry-proof-{a,b}.mp4`;
- checks normais: `.workspace/logs/hf004/registry-render-a-check-02.json` e
  `registry-render-b-check-03.json`;
- checks strict: `.workspace/logs/hf004/registry-render-a-check.json` e
  `registry-render-b-check-04.json`;
- FFprobe/hashes: `.workspace/logs/hf004/registry-render-probe.json`;
- PSNR/SSIM: `.workspace/logs/hf004/registry-render-pixel-comparison.json`;
- prancha A/B: `.workspace/tmp/hf004/registry-render/frames/registry-variants-board.png`.

O check em browser não registrou erros de runtime sob
`PRODUCER_RESTRICT_PAGE_NETWORK=1`; a prova DOM bloqueou `fetch`/`XMLHttpRequest` e
registrou zero tentativas. O payload executado não contém referências remotas. Isso prova
ausência de chamadas inesperadas no fluxo exercitado, não uma garantia para código futuro.

Reprodução da prova, sem instalar pacotes:

```bash
ROOT=$(git rev-parse --show-toplevel)
export TEMP="$ROOT/.workspace/tmp/hf004" TMP="$ROOT/.workspace/tmp/hf004" \
  TMPDIR="$ROOT/.workspace/tmp/hf004" PYTHONDONTWRITEBYTECODE=1
python renderers/hyperframes/tests/prepare-registry-render-proof.py \
  --variant a --output "$ROOT/.workspace/tmp/hf004/registry-render/a-01"
python renderers/hyperframes/tests/prepare-registry-render-proof.py \
  --variant b --output "$ROOT/.workspace/tmp/hf004/registry-render/b-02"
source renderers/hyperframes/config/env.sh
PRODUCER_RESTRICT_PAGE_NETWORK=1 npx hyperframes check \
  "$ROOT/.workspace/tmp/hf004/registry-render/a-01" --json
PRODUCER_RESTRICT_PAGE_NETWORK=1 npx hyperframes check \
  "$ROOT/.workspace/tmp/hf004/registry-render/b-02" --strict --json
PRODUCER_RESTRICT_PAGE_NETWORK=1 npx hyperframes render \
  "$ROOT/.workspace/tmp/hf004/registry-render/a-01" --quality draft \
  --output "$ROOT/.workspace/tmp/hf004/registry-render/registry-proof-a.mp4"
PRODUCER_RESTRICT_PAGE_NETWORK=1 npx hyperframes render \
  "$ROOT/.workspace/tmp/hf004/registry-render/b-02" --quality draft \
  --output "$ROOT/.workspace/tmp/hf004/registry-render/registry-proof-b.mp4"
```

A variante B registrada nesta sessão é `b-02`, gerada com âncora/zoom finais para
eliminar `escaped_container`; `b-01` fica preservado apenas como evidência da tentativa
anterior. Os checks strict falham pelos avisos declarados e não devem ser convertidos em
verde removendo-os do relatório.

## 5. Finalidade real de `carousel-circle-4`

O nome **não** significa exportação de quatro cards. O arquivo cria um carrossel de
**12 imagens**:

- `DATA.n = 12` e `DATA.cards.length = 12`;
- `DATA.path.vertices.length = 4`: quatro vértices definem um caminho Bézier fechado;
- canvas interno 3840×2160, saída 1920×1080;
- timeline pausada de **6 s**;
- variáveis `image1`…`image12` e `speed`;
- profundidade, escala, rotação e entrada escalonada por card.

O wrapper `carrossel-4-cards.html` adiciona header e monta o block por
`data-composition-src="carousel-circle-4.html"`. Ele **não** monta `card-1.html` a
`card-4.html`. Esses quatro arquivos são composições independentes de 3 s, 1080×1080,
e todos repetem `id="card-1-composition"`.

Defeitos do wrapper, preservados e não corrigidos nesta tarefa:

- declara 12 s, enquanto o filho executa 6 s;
- expõe `image1`…`image4`, enquanto o filho espera `image1`…`image12`;
- registra `window.__timelines['carrossel-4-cards']` como objeto descritivo, sem
  `seek()`;
- o block declara `background`, mas nunca lê `V.background`;
- o root do wrapper também traz `data-composition-src="carrossel-4-cards.html"`,
  uma autorreferência que merece revisão antes de uso em produção.

## 6. `registry-proof.html` e outros artefatos não canônicos

### `registry-proof.html`

É uma **colagem manual**, não uma montagem do registry. A prova confirma correspondência
com o snippet de typewriter nos tokens de classe, CSS e receita, e executa esse trecho
offline. Porém:

- não chama `getVariables`;
- declara 4 s, mas a timeline GSAP dura 2,12 s;
- `.hf-focus-ring` não existe em `ui-focus-zoom.html`;
- o componente real usa `.ufz-world`, `.ufz-surface`, `.ufz-halo` e o slot
  `ui-focus-zoom-screen`.

Logo, o anel do proof **não prova** consumo de `ui-focus-zoom`. A prova do componente
real é a execução isolada do próprio template, com slot e câmera seekable.

### `compose-index.html`

É legado: carrega GSAP local e registra objetos descritivos em `window.__timelines`,
não timelines GSAP seekable. Não é evidência de integração atual.

### Envelopes declarados versus timelines GSAP

| Arquivo | Duração declarada | Timeline registrada | Causa |
|---|---:|---:|---|
| `ui-focus-zoom.html` | 4,5 s | 4,15 s | 0,35 s finais de stillness sem tween |
| `logo-sting.html` | 2,2 s | 0,95 s | HOLD representado apenas por labels |
| `hook-v4.html` | 4 s | 3,8 s | 0,2 s finais sem tween |
| `registry-proof.html` | 4 s | 2,12 s | remanescente da colagem sem tween |

Isso não invalida o seek no envelope animado, mas deve ser reconciliado antes de
tratar a duração declarada como duração executável da timeline.

## 7. Comando reproduzível e captura do log

Executar a partir da raiz da worktree, sem instalar nada:

```bash
ROOT=$(git rev-parse --show-toplevel)
mkdir -p "$ROOT/.workspace/tmp/hf004" "$ROOT/.workspace/logs/hf004"
TEMP="$ROOT/.workspace/tmp/hf004" \
TMP="$ROOT/.workspace/tmp/hf004" \
TMPDIR="$ROOT/.workspace/tmp/hf004" \
PYTHONDONTWRITEBYTECODE=1 \
node renderers/hyperframes/tests/registry-consumption.mjs
```

Para reproduzir a captura com exit code explícito:

```bash
ROOT=$(git rev-parse --show-toplevel)
mkdir -p "$ROOT/.workspace/tmp/hf004" "$ROOT/.workspace/logs/hf004"
set +e
TEMP="$ROOT/.workspace/tmp/hf004" \
TMP="$ROOT/.workspace/tmp/hf004" \
TMPDIR="$ROOT/.workspace/tmp/hf004" \
PYTHONDONTWRITEBYTECODE=1 \
node renderers/hyperframes/tests/registry-consumption.mjs \
  > "$ROOT/.workspace/logs/hf004/registry-consumption.log" 2>&1
code=$?
printf '\nEXIT_CODE=%s\n' "$code" \
  >> "$ROOT/.workspace/logs/hf004/registry-consumption.log"
exit "$code"
```

Saída final esperada:

```text
SUMMARY 13 checks passed; 14 limitations recorded; 0 network attempts; 0 remote references in mounted composition payloads; no visual/commercial approval claimed
EXIT_CODE=0
```

## 8. Conclusão e pendências

O único componente com consumo funcional no Reel v4 é `typewriter`, por adaptação
manual. `inline-highlight` está parcialmente integrado; `carousel-circle-4` tem block
funcional e wrapper inconsistente; `hw-callout-circle` é experimental. `push-in`,
`ui-focus-zoom` e `logo-sting` têm prova renderizada isolada com mudança real de
parâmetros, mas não estão integrados no Reel v4 e retêm avisos de layout. Os demais itens
não estão integrados nas composições finais.

Antes de ampliar a integração, é necessário:

1. resgatar metadado upstream por item, especialmente versão/commit e licença;
2. eliminar tags CDN dos fontes brutos ou manter a substituição local explícita no
   fluxo de instalação;
3. corrigir o contrato do wrapper do carrossel e o ID duplicado dos quatro cards;
4. reconciliar envelopes declarados e timelines;
5. qualificar geometria, fonte e aparência em browser real;
6. obter aprovação visual, editorial e comercial humana para a versão exata.

Nenhuma aprovação humana, publicação, agendamento, commit, push ou merge é declarado
por esta prova.

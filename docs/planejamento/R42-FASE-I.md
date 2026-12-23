# R4.2 Fase I — hashes, allowlist e integridade

> **Conferência AUD-01.1 (22/12/2026):** os artefatos desta fase (por exemplo,
> `platform/src/preset-integrity.ts` e o registro de templates) estão presentes na `main`
> (o commit `dd8197d7` é ancestral de `origin/main`), mas a branch
> `feat/r42-presets-comerciais` não foi integrada como um todo. As menções "nada foi
> mesclado na main" valem para a data de escrita; este documento é registro de fase, não
> estado vigente nem autorização. Aderência integral ao código atual e a decisão comercial
> sobre hashes/allowlist seguem pendentes (P-09/P-10). Estado vigente:
> [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); missões:
> [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md).

Registro da §13 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
962–1039: I.1 separação de confiança, I.2 proveniência da instância, I.3 determinismo,
I.4 bloqueio seguro). Base: branch `feat/r42-presets-comerciais`, worktree
`.workspace/worktrees/r42`, HEAD inicial `3533f6a` (ponta da Fase H). `<RAIZ>` é o
`git rev-parse --show-toplevel` da estação; os caminhos abaixo são relativos a ela.
Estado: **modelo de integridade implementado, com as hashes da allowlist explicadas e
reproduzidas nesta estação** — nenhum hash foi acrescentado à allowlist, nada foi
mesclado na `main`, não há render e não há integração do manifesto no fluxo de produção
(Fases J/K).

## 1. A pergunta que a §13 abriu

A R4.1 registrou projetos nativos por hash em `tenants/marca-salao/guardrails.json`
(`hyperframes.nativeProjectSha256Allowlist`, cinco entradas). A missão proíbe explicitamente
resolver o problema removendo o controle, aceitando qualquer projeto, acrescentando hash
desconhecido automaticamente, desativando guardrails, ignorando procedência ou alterando
testes para aceitar qualquer valor. Restava entender **o que exatamente cada hash desses
registros é** — sem isso, qualquer "modelo de integridade" seria um segundo sistema de hashes
paralelo ao existente, e a Fase I produziria mais ambiguidade do que clareza.

### 1.1 Quem consome a allowlist hoje

| Consumidor | O que calcula | Para quê |
|---|---|---|
| `renderers/hyperframes/adapter/native-project.mjs:212` (`hashNativeProject`) | agregado SHA-256 sobre `caminho\0 payload\0` com arquivos ordenados, **texto normalizado CRLF→LF** pela regra `TEXT_FILE` da linha 204, `.hyperframes` excluído, symlink recusado | é o `projectHash` do projeto |
| `renderers/hyperframes/adapter/tenant.mjs:150` (`validateNativeProjectHash`) | compara o hash acima com a allowlist | política de autorização do template |
| `renderers/hyperframes/adapter/hf_adapter.mjs:359` | recusa `NATIVE_PROJECT_HASH_NOT_ALLOWED` se o projeto não está na lista | **gate de runtime real** |
| `tools/video_studio.py:923` (`native_project_inventory`) | o mesmo caminho e ordem, **sem normalizar texto** (bytes crus) | snapshot de deriva (`studio_review.py:1198`, `studio_queue.py:439/1176/1278`) — não consulta a allowlist |
| `tools/tests/test_tenant_contracts.py:174+` | formato (64 hex, sem duplicata) | contrato do arquivo |

Dois algoritmos, então, convivem no repositório: o do adaptador (normalizado, dono da
allowlist) e o do Video Studio (cru, dono dos snapshots de deriva). A §13 precisava escolher
qual identidade a camada de preset adota — e a resposta é **as duas, com papéis distintos**.

### 1.2 Tabela de identificação (esta estação, Windows, `core.autocrlf=true`)

Projeções calculadas pelo módulo versionado (`platform/dist/src/preset-integrity.js`) sobre as
árvores reais; `blob` = digest sobre o conteúdo commitado (`git cat-file`), pelo mesmo
algoritmo agregado.

| Projeto | arquivos | bytes | `rawSha256` | `contentSha256` | na allowlist |
|---|---|---|---|---|---|
| `reel-v4` | 23 | 258 602 | `11a251289ab8…` | `cc36aeabec03…` | conteúdo, índice 0 |
| `ns001-hf-v1` | 21 | 617 391 | `4828a541d952…` | `05f2d153a862…` | conteúdo, índice 2 |
| `ns001-hf-v11` | 22 | 664 086 | `51642376785c…` | `58e3930171ed…` | conteúdo, índice 3 |
| `r41-candidato-c` | 23 | 539 228 | `5496f905ff6f…` | `5496f905ff6f…` | **cru == conteúdo**, índice 4 |
| `pc-saas-product-showcase` | 19 | 240 591 | `c1efc9a4e426…` | `c1efc9a4e426…` | **ausente** (decisão do titular) |

| Hash na allowlist | identificação | entrou em |
|---|---|---|
| `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3` | `reel-v4` — projeção normalizada do checkout desta estação | `03e6a42` (29/11/2026) |
| `cd733af07f33d3ca25749b2cc5ee5a10e691aba99072003147521c0f4d650888` | `reel-v4` — projeção do **conteúdo commitado** (LF) | `599afbb` (29/11/2026) |
| `05f2d153a862a6a38c4ff425997b8d9d554c2df481e6bd4e332a3dea813f25e1` | `ns001-hf-v1` — projeção normalizada | `a058e76` (02/12/2026) |
| `58e3930171ed67c1565552fa29352fc61ccfe65ab816754f216e7015ae57afd7` | `ns001-hf-v11` — projeção normalizada | `5d5338e` (02/12/2026) |
| `5496f905ff6f03ff070732164fbc1bfe3aa3ce06a9733554990ef204fee924d9` | `r41-candidato-c` — crua e normalizada coincidem (projeto com pin de linha) | `2b69d28` (06/12/2026) |

Quatro das cinco entradas são reproduzidas nesta estação pela projeção de conteúdo; a quinta
(`cd733af0`) é o mesmo `reel-v4` sob a projeção de conteúdo commitado. As cinco entradas
cobrem, portanto, **quatro projetos** — e o `reel-v4` aparece duas vezes porque duas
projeções do mesmo projeto produzem hashes diferentes. O commit que acrescentou a segunda
entrada diz isso no título: `599afbb fix(hyperframes): aceitar hashes LF e CRLF do vendor e do
projeto`. A instabilidade que a §13 descreve já era conhecida e vinha sendo tratada por
duplicação de hash.

### 1.3 Por que só o `reel-v4` tem duas entradas

O `.gitattributes` da R4.1/HF-007 pinou `vendor/*.js -text` em `ns001-hf-v1`, `ns001-hf-v11`,
`r41-candidato-c` e `pc-saas-product-showcase`, e pinou `**/*.html`/`**/*.json` como
`text eol=lf` nos dois últimos. O `reel-v4` não recebeu nenhuma das duas regras, então:

`renderers/hyperframes/compositions/marca-salao/reel-v4/vendor/gsap.min.js`:

| Projeção | bytes | CR presentes |
|---|---|---|
| blob commitado | 72 925 | 0 |
| checkout desta estação | 72 935 | 10 |

`git check-attr text eol` responde `text: unspecified` para esse arquivo: sem regra própria, o
`core.autocrlf=true` da estação converte LF→CRLF no checkout, e o `TEXT_FILE` do adaptador
**não** normaliza `.js` (decisão documentada em `native-project.mjs:203`: o GSAP vendorizado
tem CRLF próprio). O residual entre `cc36aeab` (checkout) e `cd733af0` (commitado) é esse
arquivo. Nos `ns001`, o JS vendorizado já está pinado, então o hash de conteúdo coincide com o
commitado e apenas o digest **cru** muda de estação (`4828a541…` contra `05f2d153…`); em
`r41-candidato-c` e `pc-saas-product-showcase`, texto e JS estão pinados e `raw == content ==
blob` em qualquer estação.

**Correção possível, não executada nesta fase:** acrescentar
`renderers/hyperframes/compositions/marca-salao/reel-v4/vendor/*.js -text` tornaria o checkout e
o blob o mesmo projeto byte a byte, unificando `cd733af0` e `cc36aeab`. A alternativa simétrica
— incluir `.js`/`.mjs` no `TEXT_FILE` do adaptador — mudaria o hash de **todos** os projetos
lista, inclusive os publicados. Ambas as opções alteram o gate de runtime e exigem revisar as
allowlists; é decisão do titular, fora do escopo da Fase I, que não altera guardrails nem
adaptador.

## 2. O modelo de integridade (I.1 e I.2)

Quatro camadas, cada uma com um tipo de confiança diferente, exatamente como pede I.1:

| Camada | Artefato | Confiança |
|---|---|---|
| Template confiável | projeto nativo em `renderers/hyperframes/compositions/<tenant>/…` + hash na allowlist do tenant | técnica e comercial, do titular |
| Parâmetros de campanha | `PresetDefinition` + `PresetInstance` validados por `platform/src/validate-preset.ts` (Fases F/G/H) | contrato de dados |
| Instância gerada | composição materializada derivada do template (ainda entregue pela Fase K) | derivada |
| Manifesto | `platform/src/preset-integrity.ts` → `PresetInstanceManifest` | registro verificável |

A **autoridade continua sendo a allowlist do tenant**. O registro de templates
(`platform/registry/preset-templates.json`) é descritivo: responde "de onde veio este template",
não "isto está autorizado". Nada nesta fase dá a um programa poder de autoautorização.

### 2.1 As duas projeções

`hashNativeProjectDirectory(dir)` percorre o projeto com as mesmas recusas do gate
(`.hyperframes` de fora, symlink/junction reprovados via `realpathSync.native`, contenção por
componentes de caminho, `index.html` obrigatório) e produz, por arquivo e no agregado:

- **`rawSha256`** — bytes como estão. Paridade com `tools/video_studio.py:923`, ou seja, é a
  projeção que o gate de deriva do estúdio já usa. Depende da estação quando o projeto não tem
  pin de linha.
- **`contentSha256`** — texto normalizado CRLF→LF pelas extensões de `TEXT_FILE`. Paridade com
  `hashNativeProject` do adaptador, que é quem confronta a allowlist. Independente de estação.

A regra de registro decorre daí: **`rawSha256` só é registrado quando coincide com
`contentSha256`** — um `raw` diferente só existe por falta de pin de linha, e fixá-lo no
registro seria congelar o defeito que a fase documenta.

O conjunto de extensões é espelhado do adaptador por teste (`I.3: normalizacao…` lê a linha
`const TEXT_FILE = …` de `native-project.mjs` e compara os dois conjuntos), e `.srt` ficou
**fora** da lista justamente porque o adaptador o trata como binário: normalizá-lo aqui faria a
camada divergir do gate que ela pretende descrever. A legenda VIDEO CLEAN vive fora do projeto
nativo, então nada se perde.

### 2.2 As nove origens de I.2

`buildPresetInstanceManifest` exige e assina: ID e versão do preset (+ `definitionSha256`),
hash do template (cru e de conteúdo, com contagem de arquivos), hash dos parâmetros canônicos,
hashes das mídias (por slot + agregado), identidade do tenant, hash da composição derivada
(quando materializada), versão do runtime (`hyperframes@0.9.103` pinado), identidade do
instanciador (`preset-integrity@1`) e identificador do trabalho. Os dois últimos campos de
trabalho (`jobId`, `generatedAt`) ficam **fora** do `integrityDigest` — só o `documentSha256`
os cobre —, que é o requisito de I.3: duas execuções da mesma instância têm o mesmo digest de
integridade e documentos distinguíveis.

## 3. Determinismo (I.3)

- **Ordem de campos**: `canonicalJsonText` ordena chaves recursivamente; o agregado ordena
  arquivos por caminho; a lista de mídia é canonizada. Campos em ordem diferente → mesmo hash,
  e ordem de **array** é conteúdo (mudar sequência de mídia muda o agregado), como documentado.
- **Serialização**: `undefined`, `NaN`, `Infinity`, `BigInt`, função, símbolo, `Date`, `Map`,
  `Set` e objeto circular são recusados em vez de virar `null` silencioso.
- **LF × CRLF**: dois projetos com os mesmos arquivos, um gravado LF e outro CRLF, têm
  `contentSha256` iguais e `rawSha256` diferentes; binário e JS vendorizado permanecem byte a
  byte; CR isolado é preservado (só a dupla CRLF é ruído de checkout).
- **Paridade com o gate**: o mesmo fixture reproduz o algoritmo Python `path\0 bytes\0`, e os
  cinco projetos reais batem com a allowlist conforme a tabela §1.2.
- **Windows**: provado nesta estação. **Linux**: não executado aqui — a projeção de conteúdo é
  a identidade portável justamente para que a estação Linux do CI não precise de um hash
  próprio; isso fica como verificação pendente, não como fato.
- **`core.autocrlf`**: os projetos pinados (`r41-candidato-c`, `pc-saas-product-showcase`) são
  imunes; os antigos não, e a razão está documentada em §1.3.
- **`.gitattributes` da R4.1**: preservado. A única linha acrescentada fixa LF para
  `platform/registry/*.json`, para que o registro seja o mesmo arquivo em qualquer estação.
- **MP4**: nada nesta fase afirma byte-idêntico entre plataformas; não houve render.

## 4. Bloqueio seguro (I.4)

O caminho seguro existe e é estreito: `verifyPresetInstanceManifest` confere digest, registro,
motor, tenant, agregado de mídia e (quando o chamador relê) parâmetros, bytes de mídia, template
em disco e composição derivada; por último consulta a allowlist do tenant passada **como dado de
leitura**. Se o template não está na lista, recusa com
`PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED` e a mensagem literal: *"O template nao esta na
allowlist do tenant. Acrescentar hash e decisao do titular: a missao veta que esta camada o
faca."* A função não escreve nada, não tem caminho de exceção e não conhece a allowlist por
constante — recebe o arquivo.

Consequência honesta, testada: uma instância de `pc-saas-product-showcase` montada contra a
árvore real e a allowlist atual **verifica como bloqueada**, porque `c1efc9a4…` não está na
lista. Este é o estado correto: a Fase G produziu o preset, a autorização comercial é do
titular. O teste `I.4: manifesto do registro real…` fixa exatamente esse resultado, e
`I.4: a allowlist do tenant permanece intocada…` falha se alguém acrescentar o hash a partir
desta camada.

A camada também declara o que **não** conferiu (`unverified`): parâmetros não relidos, mídia não
re-hashada, árvore não relida, deriva não materializada, allowlist não consultada. Bloqueio não
é reportado como conclusão.

## 5. Arquivos da fase

| Arquivo | Papel |
|---|---|
| `platform/src/preset-integrity.ts` | modelo: projeções raw/conteúdo, registro de templates, manifesto e verificação |
| `platform/registry/preset-templates.json` | registro descritivo com a entrada da Fase G (novo arquivo versionado) |
| `platform/tests/preset-integrity.test.ts` | 26 testes do modelo, incluindo pins das árvores reais |
| `.gitattributes` | +1 regra: LF incondicional em `platform/registry/*.json` |
| `platform/tests/{beat-plan,composition,project}-validation.test.ts`, `platform/tests/contracts/preset-schema.test.ts` | os quatro inventários fechados que listam `platform/src` receberam o módulo novo |
| `docs/planejamento/R42-FASE-I.md` | este registro |

`tenants/marca-salao/guardrails.json` permanece **inalterado** — as cinco entradas, na mesma
ordem, são asserção de regressão.

## 6. Gates executados

| Gate | Comando | Resultado |
|---|---|---|
| Tipos | `npm run typecheck` (em `platform/`) | **sem saída** — limpo |
| Suíte da camada | `node --test dist/tests/preset-integrity.test.js` | **26/26** |
| Suíte completa | `npm test` (em `platform/`) | **1112 testes, 1105 passaram, 0 falhas, 7 pulados**, exit 0 |
| Contrato do preset (Fase G) | `npm run --silent content:validate-preset -- --preset examples/presets/pc-saas-product-showcase.json --instance examples/presets/pc-saas-product-showcase.c001.instance.json` | **exit 0** — instância `pc-saas-product-showcase-c001` com 20 valores; mesmos avisos de camada externa da Fase G |
| Identidade das árvores reais | nó de evidência em `<RAIZ>/.workspace/tmp/r42/fase-i/final_evidence.mjs` | tabela §1.2 reproduzida |
| Projeção de conteúdo commitado | `<RAIZ>/.workspace/tmp/r42/fase-i/blob_probe.py` | `cd733af0` = `reel-v4` (blob); demais iguais às projeções de checkout |
| Gate Python | `python -m pytest tools/tests/test_tenant_contracts.py` | **não executado** — `No module named pytest` nesta estação (mesma limitação declarada na Fase G) |

## 7. O que não foi provado

- Cobertura dos códigos: os testes exercitam os bloqueios que a camada espera encontrar agora
  (digest, registro, motor, tenant, mídia, parâmetros, deriva, allowlist, campo desconhecido,
  metadado volátil). **[Emenda de 07/12/2026 — errata 1]** A redação original dizia "Dos 23
  códigos de `PresetIntegrityFailureCode`"; o tipo tem **18** códigos — os 23 são a soma com os 5
  de `PresetIntegrityUnverifiedCode`. **[Emenda de 07/12/2026 — errata 2]** Dizia também que, para
  atingir `PRESET_INTEGRITY_MEDIA_SET_MISMATCH`, seria preciso recomputar o `integrityDigest` e
  que "a projeção interna do digest não é exposta", de modo que o manifesto adulterado "cai antes"
  em `PRESET_INTEGRITY_DIGEST_MISMATCH`. `integrityTextOf` é de fato privado
  (`platform/src/preset-integrity.ts:504`), mas as peças da projeção são exportadas
  (`canonicalJsonText` e `sha256Hex`): um chamador externo reconstrói o corpo sem `work`, re-assina
  `integrityDigest` e `documentSha256` e chega ao ramo do agregado. O ramo não é inalcançável — é o
  caminho real de quem chama a camada a partir do próprio módulo — e passou a ter caso próprio
  (`I.2: o agregado de midias e reconferido mesmo quando o documento e re-assinado`). Medido por
  varredura (`<RAIZ>/.workspace/tmp/r42/correcoes/coverage_probe.mjs`): **os 18 códigos de falha e
  os 5 de `unverified` têm agora caso no teste**, nenhum deles citado por engano.
- Nenhuma execução em Linux: a estabilidade entre estações é garantida pelo **pin de linha**
  (2 projetos) e pela projeção de conteúdo (os demais), não por uma medição em dois SOs.
- Nenhum render: não há MP4, não há amostra, e a equivalência de composição materializada é
  representada no manifesto (`derivedComposition`) sem caso real ainda.
- A allowlist não ganha consumidora nova: o módulo é biblioteca. Ligar `verifyPresetInstanceManifest`
  ao envio real é trabalho das Fases J/K, com decisão do titular sobre qual hash a Fila de
  Produção passa a exigir.
- `cd733af0` não é reproduzível a partir do checkout desta estação — só do conteúdo commitado.
  É a prova de que a allowlist atual mistura projeções, não um erro a corrigir por aqui.
- Aprovação visual, editorial e comercial não são desta camada: continua pendente do titular.

## 8. Como reproduzir nesta estação

```bash
cd "<RAIZ>/.workspace/worktrees/r42/platform"
npm run build --silent
node --test dist/tests/preset-integrity.test.js
npm run --silent content:validate-preset -- \
  --preset examples/presets/pc-saas-product-showcase.json \
  --instance examples/presets/pc-saas-product-showcase.c001.instance.json
node "<RAIZ>/.workspace/tmp/r42/fase-i/final_evidence.mjs"
```

**[Emenda de 07/12/2026 — caminho realocado]** A segunda linha do bloco acima é o comando da
estação na época da Fase I. A Fase J deslocou a definição para o catálogo
(`git mv platform/examples/presets/pc-saas-product-showcase.json` →
`presets/pc-saas-product-showcase/1.0.0.json`, renomeio byte a byte; ver
[R42-FASE-J.md](R42-FASE-J.md) §2), então o comando equivalente hoje é:

```bash
npm run --silent content:validate-preset -- \
  --preset ../presets/pc-saas-product-showcase/1.0.0.json \
  --instance examples/presets/pc-saas-product-showcase.c001.instance.json
```

A instância de exemplo continua em `platform/examples/presets/`: é material de contrato, não
preset instalada. O registro das Fases G, H e I conserva os caminhos da época por serem registros
históricos; o caminho vigente está aqui e no `MAPA-DOCUMENTAL.md`.

## 9. Pendências levadas para as próximas fases

1. **Fase J (catálogo):** decidir como o catálogo apresenta `contentSha256` (identidade) e
   `rawSha256` (deriva local) sem expor duas colunas de hash ao operador.
2. **Fase J/K:** conectar `verifyPresetInstanceManifest` ao envio real da fila e ao
   `native_project_inventory` do Python, eliminando a segunda implementação de digest.
3. **Titular:** acrescentar (ou não) `c1efc9a4e426…` à allowlist do tenant; sem isso a
   instância da Fase G continua bloqueada por desenho.
4. **Titular:** pinar `reel-v4/vendor/*.js` como `-text` (ou estender `TEXT_FILE` do
   adaptador), o que unificaria `cd733af0` e `cc36aeab` — mexe no gate de runtime e nas
   allowlists históricas, portanto só com decisão explícita.
5. **Estação Linux:** rodar a suíte em Linux/CI para fechar I.3 com medição, não por construção.
6. **Registro:** quando uma instância real for materializada, trocar a entrada única do
   `platform/registry/preset-templates.json` por um registro com `derivedComposition` real.

## 10. Emenda de 07/12/2026 — duas erratas, o teste do agregado e a projeção que autoriza

Executada pela sessão de revisão `6dc80e5d-2e38-8666-bdf1-fe3a54abf888` sob autorização explícita
do titular ("correção das duas erratas documentais da Fase I", "inclusão do teste negativo
específico para `MEDIA_SET_MISMATCH`" e "tratamento … da projeção content versus raw durante a
integração"), com trava `RUN.lock` própria (`runId=ba87d536-8453-428a-9815-accd71d8b15a`) tomada
depois de a Fase J ter liberado a sua e **sem** reivindicar item da fila. Nada aqui reabre a fase:
as erratas corrigem afirmações falsas do §7, o teste fecha a lacuna que o §7 declarava, e a
mudança de código **restringe** aceitação — nenhum mecanismo de segurança foi enfraquecido.

1. **Erratas do §7** (texto corrigido in place, com marcação): o tipo
   `PresetIntegrityFailureCode` tem 18 códigos, não 23; e a projeção do digest é alcançável por
   fora porque `canonicalJsonText` e `sha256Hex` são exportados. O §7 agora registra o fato medido:
   18 códigos de falha + 5 de `unverified`, todos com caso no teste.
2. **Teste novo** (`platform/tests/preset-integrity.test.ts`):
   `I.2: o agregado de midias e reconferido mesmo quando o documento e re-assinado` monta um
   manifesto íntegro, adultera `media[0].sha256` mantendo `mediaSetSha256`, re-assina
   `integrityDigest` (corpo sem `work`) e `documentSha256` (corpo com `work`) e exige
   `PRESET_INTEGRITY_MEDIA_SET_MISMATCH` em `subject = mediaSetSha256`. A suíte da camada passou de
   26/26 para **27/27**; a completa, de 1137/1130 (ponta da Fase J) para **1138 testes, 1131
   passaram, 0 falhas, 7 pulados**, exit 0.
3. **Content × raw na allowlist** (`preset-integrity.ts`, bloco final de
   `verifyPresetInstanceManifest`): a conferência aceitava `listed || rawListed`. Isso contradiz o
   §2.1 deste mesmo documento — "a projeção de conteúdo … é quem confronta a allowlist" — e o gate
   real: `native-project.mjs:212` sempre calcula a projeção de conteúdo e `hf_adapter.mjs:359` é o
   único ponto que decide se um render acontece. Numa estação sem pin de linha, `raw` difere; se
   ele bastasse, esta camada diria "allowlisted" a um template que o adaptador recusaria no
   render, ou seja, daria ao operador uma segurança inexistente — exatamente o tipo de falsa
   promessa que a §13 veda. Agora **só `contentSha256` autoriza**; quando o cru coincide e o de
   conteúdo não, a recusa diz por quê. Caso coberto por teste no bloco
   `I.4: motor errado, escopo de desconhecido e allowlist fora do tenant reprova`, com projeto
   sintético em CRLF (`raw ≠ content`): `[content]` → `allowlisted`; `[raw]` →
   `PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED`.
4. **Portabilidade afetada?** Não. Das cinco entradas da allowlist, nenhuma é "cru apenas": as de
   projetos com pin de linha têm `raw == content`, e `reel-v4` tem as duas projeções que a
   estação produz (conteúdo de checkout `cc36aeab…` e conteúdo commitado `cd733af0…`). O teste
   `I.3: projetos antigos sem pin de linha ainda caem na allowlist pela projecao de conteudo`
   continua verde, e `git diff -- tenants/` segue vazio. O alinhamento é com o gate, não com a
   decisão do titular: **`c1efc9a4…` permanece fora da allowlist** e a preset real continua
   reportada como bloqueada.
5. **Consequência para a Fase K:** o instanciador e a Fila de Produção passam a consultar a mesma
   projeção que o adaptador calcula, então uma instância aceita por
   `verifyPresetInstanceManifest` não pode mais ser rejeitada por divergência de projeção entre a
   camada de dados e o gate. A pendência 1 do §9 (como o catálogo apresenta as duas hashes) já foi
   resolvida na Fase J (uma coluna humana, `--json` com as duas).

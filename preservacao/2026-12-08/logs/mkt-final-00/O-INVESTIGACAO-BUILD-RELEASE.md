# Etapa O — Investigação do build e do release gate (T-017)

- **Missão:** MKT-FINAL-00B — item `T-017` ("O Investigação do build e release")
- **Tentativa:** `4136a457-7a33-4caf-90b8-5b082231b72d` (número 1, versão 1)
- **Sessão:** `30051992-5fc6-4e1f-918b-e375f352f681` (execução inline, modo `inline`)
- **Janela de medição:** 2026-12-08T22:44Z → 2026-12-08T22:5xZ (UTC)
- **Objetivo do item:** investigar (a) a falha de `platformBuild`, (b) o `frontendBuild` fora do
  cálculo de `ready` e (c) o `release_check` parando em 4 de 9 gates — **contra a base limpa
  atualizada**, medindo em vez de presumir, registrando comando e saída.
- **Rotulagem:** `[medido]` = comando executado nesta sessão com saída lida; `[lido]` = arquivo
  inspecionado nesta sessão com número de linha; `[declarado]` = afirmado por documento/registro
  anterior; `[deduzido]` = conclusão sobre medições, sem comando próprio.

---

## 0. A base limpa atualizada (definida por medição, não por suposição)

| Verificação | Comando | Saída |
| --- | --- | --- |
| Estação em dia com o remoto | `git fetch origin --prune` | `rc=0`, sem saída `[medido]` |
| Ponta remota | `git rev-parse --short origin/main` | `6568f5f` `[medido]` |
| Atraso do checkout principal | `git rev-list --left-right --count main...origin/main` | `0` / `252` `[medido]` |
| Checkout principal sujo | `git status --porcelain \| wc -l` (em `<MAIN>`) | `10` entradas `[medido]` |
| Worktree candidada à base limpa | `git -C .workspace/worktrees/f00 status --porcelain \| wc -l` | `0` `[medido]` |
| HEAD dessa worktree | `git -C .workspace/worktrees/f00 rev-parse HEAD` | `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` = `origin/main` `[medido]` |

**Base usada em todas as medições abaixo:** `<RAIZ>/.workspace/worktrees/f00`, detached em `6568f5f`,
árvore limpa no instante inicial. O checkout principal **não** foi usado como base (está 252 commits
atrás e sujo), e nenhuma branch foi trocada no checkout principal.

**Estado prévio dos artefatos de build nas quatro bases da estação** `[medido]`:

| Base | `platform/dist` | `platform/node_modules` | `tools/studio/frontend/dist` | `tools/studio/frontend/node_modules` |
| --- | --- | --- | --- | --- |
| `<MAIN>` (7f1c7ff) | 272 arquivos, mtime 2026-11-25 01:08 local | PRESENTE | **ABSENT** | **ABSENT** |
| `f00` (6568f5f, limpa) | **ABSENT** | **ABSENT** | **ABSENT** | **ABSENT** |
| `f00c` (candidato) | **ABSENT** | **ABSENT** | **ABSENT** | **ABSENT** |
| `r42` (1b2cdbe) | 308 arquivos | PRESENTE | **ABSENT** | **ABSENT** |

Leitura das regras de versionamento `[lido]`: `platform/.gitignore:1-3` = `node_modules/`, `dist/`,
`gate-logs/`; `tools/studio/frontend/.gitignore:1-2` = `node_modules/`, `dist/`. Confirmação por Git
`[medido]`: `git ls-files platform/dist | wc -l` = `0`; `git ls-files tools/studio/frontend/dist | wc -l`
= `0`; `git check-ignore -v` → `platform/.gitignore:2:dist/ platform/dist` e
`platform/.gitignore:1:node_modules/ platform/node_modules`.

---

## 1. `platformBuild` — por que reprova na base limpa

### 1.1 Sintoma medido

Comando: `python tools/video_studio.py --check --json` (cwd `f00`, sem `platform/node_modules`)
Saída `[medido]` (arquivo `.workspace/tmp/t017/check-f00.json`, `rc=1`):

```json
"ready": false,
"summary": "Ambiente incompleto: faltam Build da platform (TypeScript).",
"items": [python true, node true, platformBuild false, ffmpeg true, ffprobe true],
"platformBuild": {
  "detail": "Arquivos ausentes em platform/dist/src/: validate-project-cli.js, output-profiles-cli.js,
             compile-video-request.js, validate-carousel-request.js, validate-motion-plan.js,
             validate-planning-suggestion.js",
  "instruction": "Execute \"cd platform && npm ci && npm run build && cd ..\" na raiz do checkout."
}
```

Node reportado pela própria ferramenta: `v26.13.1 (C:\Program Files\nodejs\node.EXE)`; advisory
`nodeEngines.ok=false` — "Node 26.13.1 fora de: orchestration/temporal/package.json -> >=22 <25;
platform/package.json -> >=22 <25; tools/studio/frontend/package.json -> >=22.12.0 <25.0.0" `[medido]`.

### 1.2 O mesmo gate visto pelo `release_check`

Comando: `python tools/release_check.py --json` (cwd `f00`, antes de qualquer provisão de build),
22:45Z→22:46:12Z, `rc=1` `[medido]`:

```
passedGates 1 | totalGates 9 | gates reportados 2
- higiene_git     ok
- typescript      fail  TS_BUILD_FALHOU  "npm run build reprovou"
  details: "> tsc -p tsconfig.json"
           "'tsc' n?o ? reconhecido como um comando interno ou externo, um programa oper?vel ou um arquivo em lotes."
```

**Causa da falha de `platformBuild` identificada [medido]:** o script `platform/package.json:build` é
`tsc -p tsconfig.json`; o `tsc` vem de `platform/node_modules/.bin`, e esse diretório **não existe** em
worktree recém-criada porque `node_modules/` e `dist/` são ignorados pelo Git. Logo não é defeito do
código-fonte TypeScript: é ausência de artefato não versionado.

### 1.3 Teste da hipótese contrária (o build estaria quebrado na base atual?)

Procedimento de variável única: **sem rede e sem `npm ci`**, copiei os 8 diretórios de
`platform/node_modules` do checkout principal para `f00` (justificativa medida:
`git log --oneline --since=2026-11-25 6568f5f -- platform/package.json platform/package-lock.json` →
**vazio**, ou seja, o conjunto de dependências é idêntico ao do build de 25/11; o lock tem 7 pacotes:
`@types/node 24.19.2`, `ajv 8.20.0`, `fast-deep-equal`, `fast-uri`, `json-schema-traverse`,
`require-from-string`, `typescript 5.9.3`, `undici-types`).

| Comando (cwd `f00/platform`) | Saída medida |
| --- | --- |
| `npm run build` | `rc=0`, nenhuma diagnostics impressa; `find platform/dist -type f \| wc -l` = **272** `[medido]` |
| `npm test` | `rc=0` · `# tests 1017` · `# pass 1010` · `# fail 0` · `# skipped 7` · `# duration_ms 18613.786` `[medido]` |

**Conclusão O.1 [medido]:** em `6568f5f` o build da platform **compila limpo e a suíte TypeScript passa**;
a "falha de platformBuild" é uma condição de estação/worktree (artefato não versionado ausente), e não
um defeito de produto. O que o produto faz de errado é **não dizer isso**: o `--check` manda rodar
`npm ci` e o `release_check` só reporta `TS_BUILD_FALHOU` com o tail do cmd.

### 1.4 Divergência do bundle da estação (efeito colateral medido)

`diff -rq platform/dist<novo> <MAIN>/platform/dist<25-11>` → diferencia **exatamente um arquivo**:
`dist/tests/output-plan-examples.test.js` `[medido]`. Bate com o commit `0d7e890` (2026-11-29, tocou só
`platform/tests/output-plan-examples.test.ts`). Os 6 módulos exigidos pelo `--check` são idênticos.

**Consequência [medido]+[lido]:** como `check_readiness:586-590` testa **presença de arquivo** (lista
`REQUIRED_PLATFORM_MODULES` em `tools/video_studio.py:88-95`) e não hash/fidelidade, o checkout principal
reporta `platformBuild.ok=true` com um bundle posterior a dois commits que tocaram `platform/`
(`f01ed60` 27/11, `0d7e890` 29/11). Registrado como **O-F-05**.

---

## 2. `frontendBuild` fora do cálculo de `ready`

### 2.1 Reprodução na base limpa atualizada

Depois de prover o build da platform (seção 1.3), a mesma base fica **pronta** pelo `--check` e ainda
assim sem bundle. Comando: `python tools/video_studio.py --check --json` (cwd `f00` com `platform/dist`),
`rc=0` `[medido]` (arquivo `.workspace/tmp/t017/check-f00-com-build.json`):

```json
"ready": true,
"summary": "Ambiente pronto para cadastrar projetos e produzir videos, carrosseis e motion. Avisos: Node vs engines declarados: ...",
"items": [python true, node true, platformBuild true, ffmpeg true, ffprobe true],
"frontendBuild": { "ok": false, "manifestPath": "tools/studio/frontend/dist/.vite/manifest.json" }
```

**Q06-F12 confirmado por medição nova, contra `6568f5f` e não só contra o registro da QODER-06**
(a medição anterior da QODER-06 foi feita no checkout principal sujo em `7f1c7ff`, `ready=true` +
`frontendBuild.ok=false`).

### 2.2 Causa no código `[lido]` (números de linha do arquivo em `6568f5f`)

| Local | Fato |
| --- | --- |
| `tools/video_studio.py:665` | `ready = all(item['ok'] for item in items)` — calculado **antes** de medir o bundle |
| `tools/video_studio.py:677-678` | `fe_manifest = 'tools/studio/frontend/dist/.vite/manifest.json'` / `fe_ok = os.path.isfile(...)` |
| `tools/video_studio.py:685-688` | `frontendBuild` sai como **campo irmão**, nunca entra em `items` |
| `tools/video_studio.py:732` / `:737` | `prepare_environment` usa `prep_tmp = <root>/.workspace/tmp/studio-prepare` e fixa `npm_config_cache` dentro dele (cache frio por processo) |
| `tools/video_studio.py:707` | sem `node_modules`, os comandos tentados são `npm ci --offline` + `npm run build` (timeout 300 s por comando, `:717`) |
| `tools/video_studio.py:770` | `ok = bool(plat_res.get('ok') and fe_res.get('ok') and all(...))` — **`--prepare` considera o bundle bloqueante; `--check` não** |
| `tools/video_studio.py:3420-3422` | `_astryx_frontend_tags()` devolve `''` quando o manifesto não existe |
| `tools/video_studio.py:3451-3452` | `serve_index` substitui `<!-- ASTRYX_FRONTEND_ASSETS -->` por essas tags (placeholder em `tools/studio/index.html:1026`) |

### 2.3 O que a base de fato contém `[medido]`

O bundle **não existe em nenhuma das quatro bases** da estação (`tools/studio/frontend/dist` ABSENT em
`<MAIN>`, `f00`, `f00c`, `r42`), e `tools/studio/frontend/node_modules` também não — ou seja,
`frontendBuild.ok=false` é o estado permanente desta estação, não uma anomalia transitória. O fonte tem
60 pacotes no lock (`tools/studio/frontend/package-lock.json`, 34.994 bytes), com `vite 8.3.8`,
`react 19.3.1`, `@astryxdesign/core 0.7.16`, e `scripts.build = vite build`.

### 2.4 Correção de impacto (honestidade sobre a consequência)

A redação original de Q06-F12 afirma "sem ele a interface nao funciona". Medido/lido nesta sessão:
`tools/tests/test_studio_astryx_frontend.py:43-53` (`test_index_fallback_without_frontend_dist`)
**asserir como comportamento esperado** que, sem `dist`, o servidor responda `200` com as raízes
`home-legacy-root`/`home-astryx-root`/`queue-legacy-root`/`queue-astryx-root`/`review-package-*` e
**sem** nenhuma referência a `/static/frontend/`. A suíte também cobre o caminho com bundle
(`:55-91`) escrevendo um manifesto **falso em diretório temporário** do próprio teste
(`:17`/`:19`: `studio_dir` é cópia em `<root>/.workspace/tmp/studio-astryx-test-*`, removida em
`tearDown` `:28-32`) — sem contaminação do repositório e sem fabricar `frontendBuild.ok=true` para o
`--check`. `[lido]`

**Veredito O.2:** o defeito de **prontidão** está confirmado (o `--check` declara "Ambiente pronto"
enquanto o artefato que a própria CI exige — `.github/workflows/studio-frontend-ci.yml:71` roda
`test -f dist/.vite/manifest.json` — está ausente, e o `--prepare` do mesmo arquivo já trata esse
artefato como bloqueante em `:770`). O impacto funcional é **menor do que o registrado**: o modo
sem bundle é um fallback coberto por teste (UI legado `tools/studio/app.js` servida), então o prejuízo
medido é "a Astryx/React não é entregue e o operador não é avisado", não "a interface não funciona".

---

## 3. O `release_check` parando em 4 de 9

### 3.1 Medição A — base limpa sem build (gate 2)

`python tools/release_check.py --json` em `f00` (22:45Z→22:46:12Z): `rc=1`, `totalGates: 9`,
`passedGates: 1`, **2 gates no relatório** (`higiene_git ok`, `typescript fail/TS_BUILD_FALHOU`) `[medido]`.

### 3.2 Medição B — mesma base com o build proveito (gate 5)

`python tools/release_check.py --json` em `f00` depois da seção 1.3, com `TEMP`/`TMP`/`TMPDIR`
redirecionados para `<RAIZ>/.workspace/tmp/t017/tmp`: 22:48:40Z → 22:49:12Z (32 s), `rc=1` `[medido]`
(arquivo `.workspace/tmp/t017/release-check-f00-pos-build.json`):

```
ok False | totalGates 9 | passedGates 4 | gates reportados 5
- higiene_git        ok
- typescript         ok
- tenant_validator   ok
- editorial_qa       ok
- workspace_doctor   fail   WORKSPACE_DOCTOR   "workspace_doctor reprovou"
(release_audit, bundling, unit_tests, e2e: AUSENTES do relatório)
```

**O "4 de 9" reproduzido na base limpa atualizada**, com causa medida no gate 5 (§3.3). A QODER-06
obteve o mesmo número no checkout principal sujo em `7f1c7ff`; aqui ele vale para `6568f5f`.

### 3.3 Causa do gate 5 `[medido]` + causa da interrupção `[lido]`

Comando: `python tools/workspace_doctor.py --check --json` (cwd `f00`, `TEMP` dentro de `<RAIZ>`), `rc=1`
(arquivo `.workspace/tmp/t017/doctor-f00.json`):

```
mainRoot      = C:\Users\Usuario\Documents\GitHub\marcasalao-marketing   (raiz principal, nao a worktree)
workspaceRoot = <mainRoot>\.workspace
summary.errors = 8 | summary.warnings = 86
sections: ffmpeg 0 problems | archives 92 (8 error + 84 warning) | worktrees 2 warning | tmp 0
8x error MIDIA_ORFA: .workspace/archives/operacao-resultado-23/entrega-piloto/criativo-03-reel/reel-instagram-9x16-sem-audio.mp4
                     .workspace/archives/operacao-resultado-24/delivery-v2/03-reel/reel-instagram-9x16.mp4
                     .workspace/archives/operacao-resultado-24/delivery-v2/review/{board-carousel,frame-2,frame-6,frame-11,frame-16,storyboard-reel}.png
84x warning MIDIA_AUSENTE: "declarada mas ausente em archives/ (midia nao versionada)"
2x warning WORKTREE_ORFA: .workspace/worktrees/salao02-identidades ; .workspace/worktrees/tmp
```

As 8 orfas foram confirmadas **no disco da estação**, uma a uma, com teste `-f` a partir de `<MAIN>`:
**8/8 EXISTE** (nenhuma é fantasma de relatório) `[medido]`.

Cadeia causal:
1. **Por que 4/9 e não 9/9:** `tools/release_check.py:372` faz `break` no primeiro `GateError` (e `:384`
   para exceção inesperada). Confirmado `[lido]` nesta base.
2. **Por que o relatório parece avaliação completa:** `:393-394` — `totalGates: len(GATES)` (9, constante
   da tupla `GATES` em `:321-331`) e `passedGates: sum(1 for r in results if r["status"] in ("ok","skipped"))`
   sobre a lista **troncada**; os gates não executados simplesmente não aparecem, sem campo
   "gates restantes: nao avaliados" `[lido]`.
3. **Por que o gate 5 reprova numa base limpa:** `tools/workspace_doctor.py:160-181` resolve a raiz via
   `git rev-parse --git-common-dir` e usa o pai como raiz principal; `:790-792` montam
   `workspace_root = <mainRoot>/.workspace`. A auditoria de mídia (`:794`,
   `_audit_archives(main_root, workspace_root, root_real)`) varre os archives **da estação**, não os da
   worktree — por isso uma worktree sem `.workspace/archives` próprio (as 8 orfas vivem em
   `<MAIN>/.workspace/archives/operacao-resultado-23` e `...-24`, confirmados por `ls`) herda a
   reprovação. `[lido]`+`[medido]`

### 3.4 Os gates escondidos, medidos um a um (sem enfraquecer gate nenhum)

Nada foi desativado: cada gate foi executado **individualmente** com o mesmo comando que o `run_all`
usaria, exatamente para ver o que o curto-circuito oculta (cwd `f00`, `TEMP` dentro de `<RAIZ>`):

| Gate | Comando | Saída medida |
| --- | --- | --- |
| 6 release_audit | `python tools/release_audit.py --strict --json` | `rc=1`, `ok=false`; `domains: ok 6 / warn 1 / fail 1`; `problems: errors 8, warnings 84`; `tenants: 5/5 valid`; `campaigns: total 14, deliveriesFailed 0, packagesFailed 0, derivativesFailed 0` `[medido]` |
| 7 bundling | `python tools/publish_bundler.py verify --all --json` | `rc=0`, `ok=true`, **`checkedCount: 0`, `bundles: []`, `problems: []`** — verde vacuamente `[medido]` |
| 8 unit_tests | `python tools/run_tests.py --fast --json` | ver §3.5 (preenchido após a execução) |
| 9 e2e | `python -m unittest discover -s tests/e2e -v` | ver §3.5 (preenchido após a execução) |

### 3.5 Gates 8 e 9 (suíte Python e E2E)

[PREENCHER APÓS A EXECUÇÃO DO FUNDO]

---

## 4. Causas consolidadas

| Fenômeno | Causa | Natureza |
| --- | --- | --- |
| `platformBuild.ok=false` na base limpa | `platform/dist` e `platform/node_modules` são ignorados pelo Git; `tsc` não existe → `npm run build` falha | Condição de estação (**não** é defeito de código: build `rc=0`, testes `1010/1010`) |
| `release_check` em **1/9** na base limpa crua | Mesmo motivo, mas visto pelo gate `typescript` → `break` em `:372` | Condição de estação + desenho do curto-circuito |
| `frontendBuild.ok=false` sempre | Bundle vite nunca foi construído em nenhuma base da estação (4/4 ABSENT) | Condição de estação |
| `ready=true` com `frontendBuild.ok=false` | `ready` calculado em `:665` antes de `fe_ok` (`:678`) e o campo irmão nunca entra em `items` | **Defeito de produto** (inconsistência com `:770` e com a CI `studio-frontend-ci.yml:71`) |
| `release_check` em **4/9** | Gate 5 reprovado por 8 `MIDIA_ORFA` em `<MAIN>/.workspace/archives` + `break` em `:372` | Estado de estação (mídia) + **defeito de produto** (ocultar os 4 gates seguintes) |
| `platformBuild.ok=true` com bundle de 25/11 | `--check` testa presença de arquivo, não conteúdo | **Defeito de produto** (verde contra artefato obsoleto) |

---

## 5. Achados novos da Etapa O (rotulados, sem promover nada)

- **O-F-01** `[medido]` — Numa worktree limpa de `origin/main`, o `release_check` **não** para em 4/9:
  para em **1/9** no gate `typescript` (`TS_BUILD_FALHOU`, `'tsc' não é reconhecido`), porque os
  artefatos que o gate consome são CI-produced e não versionados. A cifra "4/9" só é alcançável depois
  de prover `platform/node_modules`+`dist`. Não altera o produto; exige norma de estação.
- **O-F-02** `[medido]` — `tools/studio/frontend/dist` e `tools/studio/frontend/node_modules` estão
  ausentes em **4/4** bases da estação. O `frontendBuild` desta máquina nunca pode ficar verde sem
  instalação de rede; o `--check` nevertheless afirma "Ambiente pronto".
- **O-F-03** `[lido]` — Inconsistência interna provada: `check_readiness` (`:665`) exclui o bundle do
  `ready`, mas `prepare_environment` (`:770`) inclui `fe_res` no seu `ok`, e a CI (`studio-frontend-ci.yml:71`)
  exige `test -f dist/.vite/manifest.json`. Portanto "bundle ausente" já é tratado como bloqueante em
  dois lugares; só o `--check` diverge.
- **O-F-04** `[lido]` — Em estação sem `node_modules` do frontend, `--prepare` tentaria
  `npm ci --offline` (`:707`) com `npm_config_cache` apontando para um diretório recém-criado dentro de
  `<root>/.workspace/tmp/studio-prepare/npm-cache` (`:737`) — cache frio, `--offline`. A trilha **não foi
  executada** (ver §7); a afirmação é estrutural.
- **O-F-05** `[medido]` — O item `platformBuild` verifica só existência de arquivo. O bundle de
  2026-11-25 do checkout principal fica verde embora `platform/` tenha recebido `f01ed60` (27/11) e
  `0d7e890` (29/11); o `diff -rq` entre ele e um build novo de `6568f5f` diferencia exatamente
  `dist/tests/output-plan-examples.test.js`. Um gate verde pode, portanto, estar validando TypeScript
  obsoleto — inclusive o `npm test` do gate 2 rodaria suíte antiga.
- **O-F-06** `[lido]`+`[medido]` — O gate 5 **não respeita o isolamento de worktree**: `_resolve_main_root`
  (`tools/workspace_doctor.py:160-181`, via `--git-common-dir`) faz a auditoria ler
  `<raiz principal>/.workspace/archives`. Uma "base limpa" herda o estado de mídia da estação, então a
  frase "rodar o gate na worktree isola o resultado" é falsa para esse gate.
- **O-F-07** `[lido]` — `passedGates` (`:394`) conta `skipped` como aprovado. Com `--skip-ts` o gate 2
  vira `skipped` e o numerador sobe sem nenhuma verificação TypeScript; o denominador continua 9
  (`totalGates = len(GATES)`), o que torna "4/9" ambíguo entre "4 verificados" e "4 entre verificados e
  pulados".
- **O-F-08** `[medido]` — O gate 7 (bundling) está **verde vacuamente** nesta base: `checkedCount: 0`,
  `bundles: []`. Um gate sem artefato nada valida e ainda conta como aprovado no numerador.
- **O-F-09** `[medido]` — `WORKTREE_ORFA` no doctor aponta dois diretórios sem registro no Git:
  `.workspace/worktrees/salao02-identidades` e `.workspace/worktrees/tmp` (ambos ausentes de
  `git worktree list --porcelain`). Resíduos de estação; **nada foi removido** (exclusão de worktree é
  proibição literal desta missão).
- **O-F-10** `[medido]` — Node da estação `26.13.1` está fora do range declarado nos três
  `package.json` (`>=22 <25` / `>=22.12.0 <25.0.0`) e não há `.npmrc` nem `core.engine-strict` (a
  busca por `.npmrc`/`engine-strict` devolveu vazio) — o remédio prescrito roda **fora de suporte** sem
  nenhum bloqueio. Funcionou (`rc=0`), mas o desvio entre CI (Python 3.12 / Node no range) e estação
  (Python 3.15.2 / Node 26) continua sendo a origem de verde-vermelho ambíguo.

---

## 6. Relação com os findings herdados

| Finding | Tratamento nesta Etapa O |
| --- | --- |
| `Q06-F05` (gate 5 reprova; 84 mídias declaradas ausentes, 8 órfãs) | **Confirmado com medição nova em `6568f5f`**: 8 `MIDIA_ORFA` + 84 `MIDIA_AUSENTE` (a QODER-06 mediu 87 avisos no total na base suja; aqui 86 = 84 archives + 2 worktrees). Estado continua `aberto, exige-decisao-do-titular`; nenhuma mídia movida ou excluída. |
| `Q06-F06` (curto-circuito esconde os gates seguintes) | **Confirmado e qualificado**: os `break` estão em `:372`/`:384`; medidos os dois pontos de abortamento possíveis (1/9 sem build, 4/9 com build). Acrescentado O-F-07 (skipped no numerador) e O-F-08 (verde vacuamente). |
| `Q06-F12` (`--check` diz "Ambiente pronto" sem bundle) | **Confirmado na base limpa atualizada** (§2.1) com causa em `:665`/`:678`/`:685-688`; **impacto rebaixado** — o modo sem bundle é fallback coberto por teste (§2.4). Classificação proposta: P1 de prontidão/diagnóstico, não P1 de indisponibilidade total. |
| `Q06-F15` (cofre de credenciais cai para arquivo em claro, sem aviso no `--check`) | **Não re-medido nesta Etapa O** — exige rodar o Studio com `STUDIO_CREDENTIAL_BACKEND=simulated` (variação de estado vivo e possível escrita fora do padrão), o que a missão não autoriza sem decisão. Continua `aberto`, `reprodutibilidade: com-candidato`. |
| `Q04-F04` (runner agrega pulados sem nomes/motivos) | Tangente: as medições desta Etapa O dependem de contagens de pulados (7 no `npm test` da platform, `skipped` no gate 2 e O-F-07). Nenhum arquivo alterado. |

---

## 7. Bloqueios declarados (o que **não** foi medido e por quê)

1. **Não executei `npm ci`/instalação de rede** do frontend nem da platform. Motivo: instalaria
   centenas de MB de artefatos de terceiros e a missão manda preservar o ambiente homologado; o
   objetivo era isolar a causa, o que a cópia de `node_modules` já comprovou (§1.3). Consequência:
   "o build do frontend funciona nesta estação" permanece **não comprovado**.
2. **Não reescrevi `platform/dist` do checkout principal** (bundle de 25/11 em uso por outras sessões e
   pela memória da estação). O-F-05 fica como risco registrado, sem correção.
3. **Não alterei `release_check.py` nem `video_studio.py`** — o §16/§3 autoriza correção delimitada no
   *candidato*, mas nenhuma alteração de produto foi pedida nesta Etapa O e mexer em arquivo da main
   exige autorização de commit. **Nenhum gate foi enfraquecido**: O-F-03/O-F-07/O-F-08 são propostos
   como *endurecimento* (incluir o bundle no `ready`, declarar gates não avaliados, não contar
   bundling vazio como aprovado).
4. **Não rodei o Studio nem render comercial.** As medições do §2.4 sobre o servidor são leitura de
   código + o teste de regressão versionado, não requisição HTTP feita por mim.
5. **Não validei o gate 8/9 dentro do `release_check`** (só os comandos isolados, §3.4/§3.5): rodar
   `release_check` completo até o fim exigiria passar pelo gate 5, que depende de decisão do titular
   sobre as 8 mídias órfãs.

---

## 8. Conformidade com as proibições e alterações feitas

- **Zero** alterações em código de produto, índice do Git, allowlists, automações, conteúdo publicado,
  deploy, render, APIs pagas. Nenhum push, merge, PR; nenhuma branch ou worktree preexistente excluída;
  nenhuma branch trocada no checkout principal.
- **Alterações materiais feitas nesta Etapa O (todas dentro de `<RAIZ>/.workspace`, todas reversíveis,
  nenhuma rastreada):**
  1. `f00/platform/node_modules/` — cópia de 8 diretórios do checkout principal (justificativa em §1.3).
  2. `f00/platform/dist/` — 272 arquivos gerados pelo `npm run build` do §1.3.
  3. `<RAIZ>/.workspace/tmp/t017/` — saídas de medição + `tmp/` usado como `TEMP`/`TMP`/`TMPDIR` do
     processo.
  4. Diretórios de execução criados pelas próprias suítes em `f00/.workspace/` (devlogs/tmp) e caches
     npm de teste.
  - Verificação: `git -C f00 status --porcelain | wc -l` = **0** depois de tudo `[medido]` — os artefatos
    caem sob `platform/.gitignore:1-2`, então a base continua git-limpa.
- Transporte MCP: `taskflow_status` estourou o limite de tokens e foi derramado em
  `C:\Users\Usuario\AppData\Local\Temp\qoder-mcp-outputs\` (exceção declarada R-L-5, fora do controle da
  ferramenta; nenhum arquivo de projeto foi escrito ali por mim).

---

## 9. Evidência arquivada

Arquivos em `<RAIZ>/.workspace/tmp/t017/` (descartáveis, fora do Git):
`check-f00.json`, `check-f00.err`, `check-f00-com-build.json`, `release-check-f00.json`,
`release-check-f00.rc`, `release-check-f00-pos-build.json`, `release-check-f00-pos-build.rc`,
`doctor-f00.json`, `gate6-f00.json`, `gate7-f00.json`, `gate8-f00.json`, `gate9-f00.txt`,
`gate8-f00.rc`, `tmp/`.

Este relatório vive em `<RAIZ>/.workspace/logs/mkt-final-00/O-INVESTIGACAO-BUILD-RELEASE.md` e, enquanto
estiver só em `.workspace/`, **não** é portátil entre estações — a promoção para diretório versionado
depende do pacote de autorizações de commit (item T-022).

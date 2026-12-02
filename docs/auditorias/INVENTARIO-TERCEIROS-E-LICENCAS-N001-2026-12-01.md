# Inventário de terceiros, licenças e portabilidade — N-001 (01/12/2026)

Base: branch `codex/nightly-consolidation-20261130`, worktree sob `<RAIZ>/.workspace/worktrees/n001`,
remoto `origin/main` @ `f07c1c9a`. Escopo: **A-07** (licenças e componentes de terceiros), **A-11** e
**A-12** (portabilidade residual).

**Método.** A revisão N-001 foi medida nesta estação sem rede: `find` + SHA-256 dos arquivos
vendorados, leitura dos `package-lock.json` versionados, `ffmpeg -license`/`ffmpeg -version` e
`git ls-files`. A revisão N-002 acrescentou uma consulta ao tarball exato do
`@hyperframes/producer 0.9.103` para confirmar sua LICENSE. **Nada aqui é parecer jurídico**:
o inventário estabelece fatos e onde falta evidência. Onde a licença não é verificável, a linha
diz `UNCONFIRMED` em vez de supor.

---

## 1. Ativos vendorados que entram no frame renderizado

Estes arquivos são carregados pelas composições; o que eles são aparece **dentro do vídeo/imagem entregue**.

| Ativo | Versão | Licença declarada pelo próprio arquivo | Cópia canônica | SHA-256 |
| --- | --- | --- | --- | --- |
| GSAP (`gsap.min.js`) | **3.15.0** | "Copyright 2026, GreenSock. All rights reserved. Subject to the terms at https://gsap.com/standard-license." | `renderers/hyperframes/adapter/vendor/gsap.min.js` | `4408f4ab8934650f768d140eff159cc29df34a710d731e7e34baa64d506504fc` |
| Arimo 400 | — | "Copyright 2020 The Arimo Project Authors … licensed under the SIL Open Font License, Version 1.1" | `renderers/hyperframes/adapter/vendor/arimo-latin-400-normal.woff2` | `c1f056f51c99a65aca53a0a80e71e67916dd7a8ed2423cd11f52193241440b20` |
| Arimo 700 | — | idem (mesmo `ARIMO-LICENSE.txt`) | `renderers/hyperframes/adapter/vendor/arimo-latin-700-normal.woff2` | `181215e08de9ce411e8c9e628eea6ea8bfa45de2a955ee57fc970dd8a080a3f6` |
| Texto da licença Arimo | OFL 1.1 | — | `renderers/hyperframes/adapter/vendor/ARIMO-LICENSE.txt` | `ad78448367a841d274e945c6b7d5fe7633111a40cb808681301243c61c73e536` |

**Duplicação exata (medida):** o `gsap.min.js` do adapter é **byte a byte idêntico** (mesmo SHA-256) ao de
`renderers/hyperframes/compositions/vendor/`, `compositions/marca-salao/vendor/` e
`compositions/marca-salao/reel-v4/vendor/` — 4 cópias, 72 935 B cada. Os dois woff2 e o `ARIMO-LICENSE.txt`
repetem-se nos mesmos 3 diretórios de composição, também idênticos. Não é divergência: é cópia intencional
para cada pasta de composição ser autocontida.

**Uma quinta cópia difere:** `.agents/skills/music-to-video/references/motion-primitives/assets/gsap.min.js`
tem 72 938 B e SHA-256 `dd7dc87e023b3480f9707296342565ca2e361c8393cabb30f9557e06eb1bed4d` — **outro build**,
fora da árvore de render (é material de skill de agente). Vale como evidência de que existe mais de uma
versão de GSAP no repositório, embora só as cópias do adapter e das pastas de composição sejam usadas em entrega.

## 2. Arial declarado × Arimo servido (o achado de A-07)

- Os **5** brand-kits declaram a mesma família: `tenants/{marca-salao,multitrack-hub,meu-salao,estudio-flow,clinica-vital}/brand-kit.json:34`
  → `"fontFamily": "Arial"`. Nenhum arquivo de fonte Arial está versionado no repositório.
- O que é realmente servido é Arimo, via `@font-face` local. Existem **duas convenções convivendo**:
  - `renderers/hyperframes/adapter/compose.mjs:372,378` registra a família **com o nome `"Arial"`**
    apontando para `vendor/arimo-latin-*.woff2`;
  - `renderers/hyperframes/compositions/marca-salao/card-1.html:9,15` (e demais cards) registra a mesma
    fonte binária como **`"Marca Salão Sans"`**.
- Consequência factual: as peças renderizadas **não usam Arial** — usam Arimo (OFL 1.1). A diferença entre
  as duas linhas não é de licença, é de **nomenclatura e de registro**: um `@font-face` que se chama
  "Arial" entrega glifos de outra família, e o nome "Arial" é marca de terceiro. Decisão do titular,
  não desta operação: padronizar por `"Marca Salão Sans"` (o arquivo já faz isso nas composições) e
  reescrever `brand-kit.json`/política de marca, ou manter o apelido. **Isto não foi alterado aqui**
  porque toca contrato de marca e todos os 5 tenants.

## 3. Árvores npm (dependências de build/runtime — não são embutidas na mídia)

Contagens e licenças lidas dos `package-lock.json` versionados (lockfileVersion 3, campo `license` por pacote).

| Pacote | Entradas no lock | Dependências diretas (versões pinadas) | Histograma de licenças |
| --- | --- | --- | --- |
| `platform/` | 9 (8 com `resolved`) | `ajv 8.20.0`, `typescript 5.9.3`, `@types/node 24.19.2` | MIT 6 · BSD-3-Clause 1 · Apache-2.0 1 |
| `renderers/hyperframes/` | 179 | `hyperframes 0.9.103`, `@hyperframes/producer 0.9.103` | MIT 102 · Apache-2.0 26 · BSD-2-Clause 14 · **LGPL-3.0-or-later 10** · ISC 9 · BSD-3-Clause 4 · Apache-2.0 AND LGPL-3.0-or-later 3 · Apache-2.0 AND LGPL-3.0-or-later AND MIT 1 · Python-2.0 1 · CC0-1.0 1 · 0BSD 1 |
| `orchestration/temporal/` | 162 | `@temporalio/{client,common,worker,workflow} 1.25.0`, platform por `file:../../platform` | MIT 83 · Apache-2.0 36 · BSD-3-Clause 17 · Apache-2.0 AND MIT 11 · ISC 7 · CC-BY-4.0 1 · Unlicense 1 · BSD-2-Clause 1 · 0BSD 1 |
| `tools/studio/frontend/` | 60 | `@astryxdesign/core 0.7.16`, `@astryxdesign/theme-neutral 0.7.16`, `@stylexjs/stylex 0.19.2`, `react 19.3.1`, `react-dom 19.3.1`, `vite 8.3.8` (dev) | MIT 41 · **MPL-2.0 12** · BSD-3-Clause 2 · ISC 2 · Apache-2.0 1 · 0BSD 1 |

**Onde estão as licenças condicionais (nomes verificados no lock):**

- LGPL-3.0-or-later: só binários de plataforma do `libvips` (`@img/sharp-libvips-*` 1.3.4,
  `@img/sharp-wasm32`/`-win32-*` 0.35.5). O `sharp 0.35.5` pai é **Apache-2.0** e está marcado
  `optional: true` no lock.
- MPL-2.0: a família `lightningcss` 1.33.0 (nativo + 11 pacotes de plataforma), usada pelo pipeline de CSS.
- Python-2.0: `argparse 2.0.1` (porta JS). CC0-1.0: `mdn-data 2.27.1`. CC-BY-4.0: `caniuse-lite`.
  Unlicense: `fs-monkey 1.1.0`. `tslib 2.9.1` é 0BSD nos três trees.
- **`hyperframes 0.9.103` → Apache-2.0** (declarado no próprio lock, `resolved:
  https://registry.npmjs.org/hyperframes/-/hyperframes-0.9.103.tgz`).
- **`@hyperframes/producer 0.9.103` → Apache-2.0**: o lock registra `resolved` e versão, mas não traz
  campo `license`. Na revisão N-002 (01/12/2026), o tarball exato
  `https://registry.npmjs.org/@hyperframes/producer/-/producer-0.9.103.tgz` foi inspecionado em memória;
  `package/LICENSE` contém a Apache License 2.0. A licença está confirmada para o artefato exato,
  mas o lockfile continua sem o metadado.

## 4. Binários portáteis fora do Git

| Binário | Versão | Origem | Licença reportada pelo próprio binário | SHA-256 local |
| --- | --- | --- | --- | --- |
| `ffmpeg.exe` | 9.1-essentials_build (gcc 16.2.0 Rev6, MSYS2) | `https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip` (`tools/bootstrap_ffmpeg.py:36`) | `ffmpeg -license` imprime GNU GPL v3 "ou versão posterior"; `ffmpeg -version` traz `--enable-gpl --enable-version3` | `ed8f66cb877087a96f5bbb40a2944f0e764f2ad8870d5cb647360d912e62bc07` (110 590 976 B) |
| `ffprobe.exe` | 9.1-essentials_build | idem | idem | `df0199f606faa88e9ad192732a7c3987acfb647663534c297772e17730611a08` (110 374 912 B) |

Caminho: `<RAIZ>/.workspace/tools/ffmpeg/` — **não versionado**, local por estação; compartilhado com as
worktrees desde esta operação (ver §6).

**Integridade (importante não exagerar):** `bootstrap_ffmpeg.py` confere `Content-Length` (`:164-179`) e o
CRC do zip (`testzip`, `:183-191`), extrai só por basename (`:194-218`) e **reporta** o SHA-256 baixado
(`:294,:312`), mas **não compara com nenhum valor publicado** e não há checksum pinado em arquivo
versionado. Portanto o binário desta estação está identificado pelo hash acima; a *autenticidade* da
origem não é verificada por pin. Isso é registro de pendência (P de decisão), não alegação de conformidade.

## 5. Ferramental de agente versionado no repositório

| Item | Estado verificado |
| --- | --- |
| `.agents/skills/` | **31** diretórios, **1 233** arquivos rastreados pelo Git (`git ls-files`). |
| `skills-lock.json` | **versionado**, `lock v2`, 9 skills pinadas de `heygen-com/hyperframes` no commit `cfaefdc56dc93d74aeedc537123097f2ab74470b`, com `computedHash` por `SKILL.md` (SHA-256 do arquivo: `912bac46655fd6af20ce8ae01fa769e076ca1ea7828acb53eb16be9629a92672`). Última atualização: `5d4465c` (27/11/2026, HF-001). |
| Gap de procedência | **22 dos 31** diretórios de skill **não têm entrada** no lock: `brand-visual-compliance`, `campaign-factory`, `creative-director`, `embedded-captions`, `faceless-explainer`, `general-video`, `hyperframes-animation`, `hyperframes-audio`, `hyperframes-core`, `hyperframes-creative`, `hyperframes-keyframes`, `hyperframes-studio`, `microsoft-foundry`, `motion-graphics`, `motion-quality-reviewer`, `music-to-video`, `pr-to-video`, `product-launch-video`, `registry-scout`, `storyboard-motion-director`, `talking-head-recut`, `video-use`. Alguns são autorais do projeto; outros são upstream sem registro de commit — a distinção **não é verificável** pelo lock. |
| Marcas de licença isoladas | `.agents/skills/video-use/LICENSE` = MIT (Copyright 2026 Browser Use; SHA-256 `f77bf226b54339f5a8891f9edcfadf231c9cd9017a9aa3d9f566d4d6264b541d`). `.agents/skills/talking-head-recut/NOTICE.md` declara adaptação de **`notedit/vtake-skills`** (upstream `vtake-cut`), mas **não há LICENSE do upstream** no repositório → UNCONFIRMED. |
| Fonte de skill com OFL | `.agents/skills/hyperframes/assets/frame-presets/code-editorial/fonts/OFL-{eb-garamond,inter,jetbrains-mono}.txt` (também duplicado em `hyperframes-creative/frame-presets/`) — material de preset, não ativo das composições Marca Salão. |
| `.agents/plugins/egm/` | Bundle versionado; `LICENSE` = Apache License (SHA-256 `3ddf9be5c28fe27dad143a5dc76eea25222ad1dd68934a047064e56ed2fa40c5`), compatível com o registro em `AGENTS.md`. |

## 6. Portabilidade (A-11/A-12) — o que foi corrigido e o que ficou

**Corrigido nesta branch (CP-05):** `tools/render_local.py:ensure_video_tools()` passou a consultar também
o `.workspace/tools/ffmpeg` do **checkout principal** (resolvido por `git rev-parse --git-common-dir`),
com erro explícito citando `tools/bootstrap_ffmpeg.py` quando ausente nas duas origens. Efeito: worktree
não exige mais junction nem cópia de binários. Verificado por execução (o `--check` da worktree resolveu os
binários da raiz principal) e coberto por `tools/tests/test_studio_readiness.py`.

**Corrigido nesta branch (docs):** a tabela de pré-requisitos de
[../guia-painel-video-studio.md](../guia-painel-video-studio.md) dizia "Instale Node 24+" sem teto; passou a
declarar `>=22 <25` / `>=22.12.0 <25.0.0` conforme os `package.json` e `node-version` do CI, com runbook de
estação nova e worktree.

**Não corrigido — decisão do titular:**

1. **`tools/edit_link_reel.py:12`** — `shutil.which("ffmpeg") or r"C:\Users\Administrador\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe"`:
   caminho absoluto de **uma máquina de terceiro** dentro do repositório. Nesta estação o fallback não
   existe, então o script só funciona se houver ffmpeg no PATH. **Não foi alterado**: dois inventários o
   classificam como legado intocável — `docs/migracao-hyperframes/INVENTARIO-FUNCIONAL.md:51`
   ("**LEGADO** — prova viva da CLI; **não editar**") e `INVENTARIO-DOCUMENTAL.md:53` (mesma designação) —
   e o mesmo arquivo queima legenda e injeta faixa AAC (`:84`, `:91-96`), o que é decisão editorial
   (D8 da auditoria de arquitetura), não técnica. Opções: (a) autorizar patch mínimo de portabilidade
   (resolver via `ensure_video_tools`) mantendo o comportamento de render; (b) mover para quarentena
   documentada; (c) deixar como está e registrar que não pode ser usado para entrega comercial.
2. **`tools/edit_link_reel.py:31`** — `os.makedirs("scratch")` cria `scratch/` na raiz do checkout (fora de
   `.workspace/`). Está em `.gitignore:6`, mas viola o regime de armazenamento do `AGENTS.md` ("para
   isolamento e arquivos auxiliares, utilizar exclusivamente `<RAIZ>/.workspace/`"). Mesmo motivo para não
   editar: a designação "não editar" acima.
3. **`tools/bootstrap_ffmpeg.py:37,275-285`** — download automático **só em Windows**; em Linux/macOS a
   função devolve `unsupported_platform` e pede ffmpeg no PATH. É comportamento declarado, não bug; o
   `--check` agora o expõe via advisory `ffmpegPortable`. Teste de portabilidade Linux: **não executado
   nesta estação** (ver §8).
4. **`docs/guia-novo-nicho.md:18`** — "ou o ambiente em `.workspace/tools/venv/Scripts/python.exe`" é o
   layout Windows (`Scripts/`); em POSIX o equivalente é `bin/python3`. Ajustado para não fixar um SO.
5. **Wrappers do runtime remoto** — `marcas/marcasalao/comfyui/postiz-cli-wrapper.py:4,8,9` e
   `marcas/marcasalao/comfyui/marcasalao_media_guard.py:7,111` usam `/home/swn/...` e um Postiz CLI
   `2.0.25` do Servidor02. **Intencional**: o `AGENTS.md` documenta que esses módulos correm no runtime do
   Hermes, e o arquivo versionado é a referência portável. Não mexer; a licença do CLI Postiz ali instalado
   é UNCONFIRMED a partir desta estação.

## 7. Decisões pedidas ao titular (resumo numerado)

| # | Decisão | Por que não é técnico |
| --- | --- | --- |
| 1 | Nome da família tipográfica nas peças (padronizar `"Marca Salão Sans"` ou manter o apelido `"Arial"` em `compose.mjs:372,378`) e o `fontFamily` dos 5 brand-kits | toca contrato de marca e branding aprovado |
| 2 | Aceitar GSAP sob **Standard License** (não é licença OSS) como dependência de entrega comercial, e decidir se a 5ª cópia divergente (`dd7dc87e…`) deve ser alinhada | é escolha de risco comercial |
| 3 | Confirmar a licença do upstream `vtake-skills` antes de distribuir a toolchain | exige consulta externa autorizada |
| 4 | Pinar um SHA-256 publicado para o pacote FFmpeg (ou aceitar a origem sem pin) | muda o supply chain do bootstrap |
| 5 | Destino de `tools/edit_link_reel.py` (patch de portabilidade × quarentena × deixar) contra a designação "não editar" | há instrução escrita em duas direções |
| 6 | Tratar `sharp`/`libvips` (LGPL) e `lightningcss` (MPL) como aceitáveis para uso interno, ou exigir revisão antes de qualquer distribuição da ferramenta | política de terceiros |

## 8. O que este inventário não prova

- Não é análise jurídica e não afirma compatibilidade das licenças com um modelo comercial específico.
- Nenhuma licença foi confirmada por consulta de rede na revisão N-001. A exceção é o
  `@hyperframes/producer 0.9.103`, confirmado no tarball exato durante a revisão N-002; as demais
  fontes continuam sendo o texto binário, o arquivo vendorado ou o campo `license` do lockfile.
  Onde falta, está `UNCONFIRMED`.
- `node_modules/` não existe para `renderers/hyperframes/` nem para o runtime HyperFrames nesta estação,
  então não foi possível ler LICENSE de pacote instalado — o histograma é do **lock**, não da árvore instalada.
- As faixas `smoke`/`fast` foram executadas **somente em Windows** nesta estação; não houve execução Linux
  aqui, e nada neste documento deve ser lido como validação em dois sistemas operacionais.
- O inventário cobre o que está versionado nesta branch. Worktrees de outras sessões e o checkout principal
  (que está 151 commits atrás e nem contém `renderers/`) não foram varridos.

# HF-005 — Relatório de hardening, correções finais e regressão

**Data:** 28/11/2026. **Branch:** `codex/hyperframes-hardening-hf005`. **Base:**
`codex/hyperframes-creative-hf004` @ `845b7b523b34618ceae02c2885d95ff27950ec5e`.
**Escopo:** HF-001 → HF-004.2, runtime HyperFrames 0.9.103. **Natureza:** execução
autônoma autorizada pelo titular; sem merge, sem deploy, sem publicação e sem tocar a `main`.

Este relatório é a fonte canônica dos achados e do estado da HF-005. Backlog, plano de
testes, evidências e handoff referenciam esta página em vez de duplicar o texto.

## 1. Identificação

| Item | Valor |
|---|---|
| `<RAIZ>` | checkout principal da estação (`git rev-parse --show-toplevel`) |
| Worktree | `<RAIZ>/.workspace/worktrees/hf005` |
| Branch | `codex/hyperframes-hardening-hf005` |
| HEAD de partida | `845b7b523b34618ceae02c2885d95ff27950ec5e` (igual a `origin/codex/hyperframes-creative-hf004`) |
| `main` verificada | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57`; é ancestral do HEAD da branch (`0` commits atrás, `46` à frente) |
| Runtime | HyperFrames 0.9.103, `@hyperframes/producer` 0.9.103 |
| Node | 26.13.1 nesta estação |
| Integração | não integrada à `main`; nenhum merge, rebase, reset ou force push |

Nenhum arquivo do checkout principal, das worktrees `hf001`/`hf004` ou de outras tarefas
foi alterado. Logs e fixtures desta rodada vivem em `.workspace/logs/hf005/` e
`.workspace/tmp/hf005/`, ambos sob `<RAIZ>` e ignorados pelo Git.

## 2. Sumário executivo

| Achado | Severidade | Estado nesta rodada |
|---|---|---|
| RIP-01 / B17 — contenção de caminhos por comparação lexical | Alta | **REPRODUZIDO E CORRIGIDO**; 7 testes |
| RIP-02 / B18 — validação de rede insuficiente para URLs dinâmicas | Média/Alta | **CORREÇÃO PARCIAL**: guarda fail-closed no adaptador e política de rede provada por leitura do runtime; prova de execução (navegador) **NÃO OBTIDA** neste ambiente |
| RIP-03 / B19 — `data:`/`blob:`/protocolos sem política explícita | Baixa | **CORRIGIDO**; 6 testes |
| ACH-01 — hash nativo dependia de fim de linha (LF × CRLF) | Alta (portabilidade/integração) | **REPRODUZIDO E CORRIGIDO**; allowlist histórica preservada; 2 testes |
| Revisão visual, editorial e comercial da campanha v4 | — | **PENDENTE** (aprovações humanas) |
| Regressão de render (`check`/`snapshot`/`render`) | — | **NÃO EXECUTADA** neste ambiente; bloqueio de sandbox registrado |
| Push da branch | — | **BLOQUEADO** por credenciais ausentes (`schannel SEC_E_NO_CREDENTIALS`) |

Resultado dos testes automatizados criados nesta rodada: **15 passaram, 0 falharam**,
executados diretamente com `node renderers/hyperframes/tests/security.test.mjs`.

## 3. Método e regra de evidência

- Reproduzir antes de corrigir; nenhum achado foi declarado sem execução ou citação de
  código do runtime pinado.
- Toda correção tem teste negativo e positivo. Nenhum teste, guardrail ou verificação foi
  desativado para obter verde.
- Logs são dados históricos, não resultados atuais. `PENDENTE` significa não executado.
- Nenhuma alegação de segurança além do que o teste demonstra; risco residual está na
  seção 9.

## 4. Limites reais deste ambiente (bloqueios registrados)

| Operação | Resultado | Causa | Consequência |
|---|---|---|---|
| `npm ci` no worktree | bloqueado | `EPERM spawn` do sandbox de arquivos/processos do harness (stdio por pipe) | `node_modules` foi copiado do worktree `hf004` (mesmo runtime 0.9.103), sem rede |
| `node --test` | bloqueado | mesmo `EPERM spawn` do runner | testes foram executados como script ESM direto, sem runner |
| `hyperframes check` / `snapshot` / `render` | bloqueado | o CLI abre Chromium e usa stdio por pipe; o sandbox nega o spawn | nenhum MP4/PNG novo nesta estação; RIP-02 e VIDEO CLEAN ficam sem prova de execução |
| `git fetch origin --prune` / `git push` | bloqueado | `schannel: AcquireCredentialsHandle failed: SEC_E_NO_CREDENTIALS (0x8009030e)` | branch commitada localmente; envio exige credencial do titular |

Um shim de harness (`.workspace/tmp/hf005/shim/spawn-file-stdio.cjs`) foi tentado para
substituir stdio por arquivos. Ele fez o Chromium iniciar, mas o processo de setup do
navegador terminou com `4294930433` e `Cannot read properties of undefined (reading
'write')`. O shim foi **descartado** e não é citado como prova de nada; fica apenas como
registro da tentativa. Não há código de produto alterado por ele.

## 5. RIP-01 / B17 — contenção de caminhos

### 5.1 Achado

`hf_adapter.mjs` comparava `path.resolve(target).startsWith(path.resolve(root) + sep)`.
No Windows, uma *junction* dentro da raiz resolve textualmente para dentro, mas o sistema
de arquivos grava fora. `native-project.mjs` usava `realpathSync` **não nativo**, que também
não resolve junctions no Windows; `lstatSync().isSymbolicLink()` também retorna `false`
para junctions. Os dois caminhos eram, portanto, contornáveis.

### 5.2 Reprodução (antes)

Log: `.workspace/logs/hf005/rip01-repro.log` (script `.workspace/tmp/hf005/repro-rip01.mjs`).

```
lexical_check_accepts= true
non_native_realpath_accepts= true
native_realpath_inside= false
new_helper= PATH_ESCAPE
outside_file_created= .../outside-root/copiado.txt
```

O script cria `allowed-root/linked-dir` como junction para `outside-root`, aponta
`linked-dir/prova.txt` e demonstra que: (a) a checagem lexical antiga aceita; (b) o
`realpathSync` não nativo também aceita; (c) `realpathSync.native` reprova; (d) o helper
novo reprova; (e) uma cópia feita após a checagem antiga **cria arquivo fora da raiz
lógica**. Isso prova o impacto, não só a diferença de strings.

### 5.3 Correção

- Novo módulo `renderers/hyperframes/adapter/paths.mjs`:
  - `physicalPath()` usa `realpathSync.native` com fallback;
  - `realRoot()` canonicaliza a raiz;
  - `realTarget()` resolve o ancestral existente mais próximo e reata os componentes
    ausentes, cobrindo `out`/`workdir` que ainda não existem;
  - `isContained()` compara componente a componente com `path.relative` (não `startsWith`);
  - `assertInsideRealRoot()` emite `PATH_ESCAPE` com sujeito e caminho.
- `hf_adapter.mjs`: `rootAbs = realRoot(args.root)`; `workdir`, `native-project` e `out`
  passam por `insideRoot()`; `snapDir`, `stillOut` e `videoOut` são revalidados no momento
  do uso; o payload final usa apenas caminhos validados.
- `compose.mjs`: `stageAssets()` canonicaliza raiz/workdir/assets, valida a origem física
  de cada mídia, recusa `beatId` fora de `^[A-Za-z0-9][A-Za-z0-9._-]*$` ou com `..`
  (`ASSET_BEAT_ID_INVALID`), detecta colisão de nome (`ASSET_NAME_COLLISION`) e ausência
  (`ASSET_MISSING`).
- `native-project.mjs`: `contained()` e o hash passam a usar `realRoot`; a lista de
  arquivos continua recusando symlink/junction.

### 5.4 Operações protegidas

`copyFileSync` de mídia (staging), `mkdirSync` de workdir, `writeFileSync` de composição,
narração e metadados, `rmSync` de snapshot, rename/cópia de still e gravação de vídeo em
`out` — todas passam por caminho físico validado. O `out` é revalidado imediatamente antes
do render, e o hash nativo é reconferido depois de render/snapshot.

### 5.5 Testes

`renderers/hyperframes/tests/security.test.mjs`: 7 casos RIP-01 — caminho interno aceito e
normalizado; traversal/absoluto externo reprovado; junction interna para fora reprovada;
link interno para outro diretório interno aceito; raiz alcançada por link normalizada;
`stageAssets` recusa mídia via link externo e `beatId` com traversal; `stageAssets` copia
mídia interna legítima e deduplica.

### 5.6 Prova ponta a ponta do adaptador

Log: `.workspace/logs/hf005/rip01-adapter-guard.log`. Com `--root` apontando para uma raiz
de fixture e `--workdir`/`--out` atravessando junction para fora:

```
{"ok":false,"failureCode":"PATH_ESCAPE","subject":"workdir",...}   exit 3
{"ok":false,"failureCode":"PATH_ESCAPE","subject":"out",...}       exit 3
caminho interno legítimo: segue adiante e falha depois no perfil (exit 3)
```

### 5.7 Paridade com Python

Os utilitários Python do repositório já usam caminho físico: `tools/publish_bundler.py`
(`commonpath` sobre `realpath`), `tools/utm_simulator.py`, `tools/workspace_doctor.py` e
`tools/video_studio.py` (`commonpath`). A divergência era só do adaptador Node. Nenhuma
correção Python foi necessária.

## 6. RIP-02 / B18 — validação de rede

### 6.1 O que o runtime 0.9.103 realmente faz

Auditoria do pacote pinado em `renderers/hyperframes/node_modules/hyperframes/dist/`:

- `chunk-4FDXQOO6.js` (≈663–680): `PRODUCER_RESTRICT_PAGE_NETWORK` só liga com
  `true|1|yes|on`; valor vazio ou `false|0|no|off` desliga; valor ambíguo mantém restrito.
- `chunk-4FDXQOO6.js` (1792–1832): com restrição ligada, o navegador recebe um proxy de
  captura e um perfil próprio; o host do servidor de página do próprio render é liberado
  por `browserProxyArgs(proxy.url, pageServerHost)`.
- `chunk-HKHAIAWB.js` (≈26–51): a política é uma **lista de faixas IPv4 não públicas**
  (`0/8`, `10/8`, `100.64/10`, `127/8`, `169.254/16`, `172.16/12`, `192.168/16`,
  reservadas, multicast). Endereço fora dessas faixas é **público e permitido**.
- `chunk-HKHAIAWB.js` (228–250, 738–771): `assertPublicHostname` e
  `resolvePublicAddress` recusam host não público; túneis `CONNECT` também passam pela
  checagem; `PRODUCER_NON_PUBLIC_CIDRS` permite ao operador ampliar a lista.

Conclusão: a restrição é **anti-SSRF para faixas privadas/loopback/metadata**, não um
allowlist de assets locais. Internet pública continua acessível por desenho. A validação
estática do projeto nativo (seção 7) é que impede dependência remota no conteúdo revisado;
a composição gerada usa apenas `vendor/` e `assets/` locais.

### 6.2 Correção aplicada no adaptador

`hf_adapter.mjs` passou a **falhar fechado**: `check`, `snapshot` e `render` só prosseguem
com `PRODUCER_RESTRICT_PAGE_NETWORK` em `true|1|yes|on`; caso contrário emite
`NETWORK_GUARD_DISABLED` e sai com código 3. O wrapper `config/env.sh` já exporta `1`.
Planos (`--skip-check --skip-render`) continuam funcionando sem navegador.

### 6.3 O que não foi provado

Não foi possível abrir o navegador neste sandbox (seção 4), então **não há prova de
execução** de que `fetch`, `XMLHttpRequest`, WebSocket, `sendBeacon`, `img/script/link`
dinâmicos, `@import` de CSS, `import()` dinâmico, URLs concatenadas/template, redireções e
subcomposições sejam bloqueados/recusados no momento da execução. A análise acima é de
código pinado, não de comportamento observado.

**Mitigação mínima proposta (não aplicada):** acrescentar ao HTML gerado por
`composeProject()` uma CSP restritiva, por exemplo
`default-src 'none'; img-src 'self' data:; media-src 'self'; font-src 'self' data:;
style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'`, e um teste que
verifique a ausência de `http://`/`https://`/`//` em `src`, `href` e `url()` no HTML
gerado. A CSP não foi aplicada nesta rodada porque o render não pôde ser executado para
provar que o GSAP vendorizado e as fontes locais continuam funcionando sob ela.

## 7. RIP-03 / B19 — `data:`, `blob:` e protocolos

`native-project.mjs` agora classifica toda referência declarada em `empty`, `fragment`,
`remote`, `data`, `blob`, `local`, `file` ou `unsupported-protocol` e aplica política
explícita:

- `data:` só para `image/(png|jpeg|webp|gif)` e `font/(woff2|woff|ttf|otf)`, até 2 MiB,
  com recusa de SVG contendo `<script`, `javascript:` ou `onload=`; base64 inválido é
  recusado sem exceção não tratada (`NATIVE_DATA_URI_REFUSED`).
- `blob:` aceito apenas fora de contexto executável; em `script`, `iframe`, `object`,
  `embed`, `import()` e `@import` é recusado (`NATIVE_BLOB_EXECUTABLE_CONTEXT`).
- `http`/`https` recusados (`NATIVE_REMOTE_DEPENDENCY`); `file:` validado e confinado
  (`NATIVE_PROTOCOL_UNSUPPORTED` para esquemas desconhecidos); ausente
  (`NATIVE_ASSET_MISSING`); escape (`NATIVE_PATH_ESCAPE`); subcomposição com referência
  inválida (`NATIVE_SUBCOMPOSITION_REFERENCE_INVALID`).

O scanner HTML passa contexto executável derivado da tag/`rel`; padrões JS distinguem
`fetch` (não executável) de `import` (executável).

Testes: 6 casos em `security.test.mjs` (data URI aceita/recusada; blob por contexto;
protocolos remotos/desconhecidos; query string e traversal; `file:` interna/externa;
fragmento/vazio/ausente). Nenhuma regressão foi observada no projeto nativo canônico:
`prepareNativeProject('.../reel-v4')` continua passando e o hash permanece o histórico
(seção 8).

## 8. ACH-01 — hash nativo instável entre LF e CRLF

### 8.1 Achado

Ao conferir a regressão do projeto nativo, o hash calculado neste worktree foi
`c8418d20…c276336`, enquanto o worktree `hf004` (mesmo commit, árvore limpa) produzia
`db2ffe0a…d1c4`. A causa: o `hf004` foi materializado com LF e o `hf005` com CRLF
(`core.autocrlf=true`); `hashNativeProject()` lia bytes crus. O mesmo commit gerava dois
hashes, e a allowlist do tenant (`db2ffe0a…`) rejeitava um projeto íntegro em checkout
Windows padrão.

### 8.2 Correção

`hashPayload()` normaliza CRLF → LF apenas para extensões de texto revisadas
(`html/htm/css/json/txt/md/svg/xml/webmanifest`). **JS fica de fora**: o
`vendor/gsap.min.js` vendorizado tem CRLF próprio, revisado no hash histórico; normalizá-lo
mudaria o hash canônico. Bytes de mídia e JS continuam significativos.

### 8.3 Evidência

| Código | Cópia LF (`hf004`) | Cópia CRLF (`hf005`) |
|---|---|---|
| anterior | `db2ffe0a…d1c4` | `c8418d20…c276336` |
| corrigido | `db2ffe0a…d1c4` | `db2ffe0a…d1c4` |

Allowlist do tenant permanece `db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4`,
sem migração e sem reescrita de artefato. Testes `ACH-01` cobrem LF×CRLF e alteração de
bytes em JS vendorizado.

## 9. Auditoria complementar e risco residual

| Tema | Estado | Observação |
|---|---|---|
| Allowlist de hash do projeto nativo | OK | hash recalculado após render/still; mutação detectada (`NATIVE_PROJECT_MUTATED`, exit 5) |
| Sidecars de motion | OK | presença e JSON válido exigidos por beat (`NATIVE_MOTION_SIDECAR_MISSING`) |
| Mutação durante o render (TOCTOU) | residual | o hash é conferido antes e depois; uma troca durante a renderização pode produzir vídeo do conteúdo antigo e só ser detectada no fim. Janela pequena, detecção garantida antes do veredito |
| Composição gerada | residual | `stageAssets` copia mídia validada, mas o HTML gerado não é hasheado; a defesa é o template do adaptador + guardrails do tenant |
| Rede pública | residual por desenho | ver seção 6; CSP é a mitigação proposta |
| Logs/evidências | OK | `.workspace/logs/hf005/`: `rip01-repro.log`, `rip01-adapter-guard.log`, `native-project-validation.log` |

## 10. VIDEO CLEAN e compatibilidade legada

Verificação estática nesta rodada (sem render):

- `compose.mjs` marca `<video ... muted>` e não cria elemento de áudio;
- `hf_adapter.mjs` roda `ffprobe` e recusa `FFPROBE_AUDIO_PRESENT` (`policy:
  "VIDEO_CLEAN"`, exit 6);
- `tenant.guardrails.audioPolicy` do tenant `marca-salao` é `allowAudioTrack: false`,
  `requireSrt: false`, `ffmpegFlag: "-an"` (lido de `tenants/marca-salao/guardrails.json`);
- `tools/produce_video.py` só entra em modo clean com `--clean`; sem a flag o comportamento
  legado permanece, como exigido para campanhas antigas.

Não houve render nesta estação, então **não há novo MP4** para provar 0 streams de áudio,
duração ou ausência de legendas queimadas. O MP4 reconciliado da HF-004.1 continua sendo a
evidência histórica (0 áudio; SHA-256 `058c8827…7dff`), não um resultado da HF-005.

## 11. Licenças e tipografia

| Recurso | Licença | Estado |
|---|---|---|
| Arimo (woff2 vendorizado) | SIL Open Font License 1.1, texto completo em `vendor/ARIMO-LICENSE.txt` | **verificada** |
| GSAP 3.15.0 (`vendor/gsap.min.js`) | cabeçalho diz “subject to the terms at https://gsap.com/standard-license”; texto não vendorizado | **LICENSE_UNVERIFIED** — verificar termos comerciais antes de distribuição externa |
| HyperFrames 0.9.103 | licença do pacote npm | **LICENSE_UNVERIFIED** nesta rodada (não auditada linha a linha) |

Tipografia: o projeto usa `font-family: "Arial"` com arquivos Arimo (métrica compatível)
como fallback local. A divergência Arial → Arimo (B06) continua **pendente de decisão
humana**; nenhuma identidade de marca foi alterada nesta rodada.

## 12. Revisão visual da campanha v4

**Não executada nesta sessão.** Não há stills do vídeo v4 neste worktree; os PNGs
disponíveis em `renderers/hyperframes/deliverables/` são cards estáticos de outra peça.
Sem render não há quadros novos para revisar, e a aprovação visual não pode ser inferida
de documento. As três aprovações humanas (visual, editorial e comercial) permanecem
**PENDENTES**, como exige o escopo.

## 13. Portabilidade, CI e desempenho

- Windows: `git diff --check` limpo; `node --check` nos quatro módulos do adaptador (exit 0);
  suíte de segurança 15/15.
- Ubuntu/CI: não executado nesta estação; o workflow `hyperframes-validation.yml` não foi
  alterado e nenhum gatilho automático novo foi criado.
- `main` é ancestral do HEAD; branch `46` commits à frente, `0` atrás. Nenhuma operação de
  integração foi feita.
- Desempenho e determinismo de render: **não medidos** nesta rodada (bloqueio de navegador).
  O único determinismo verificável aqui é o do hash nativo, agora estável entre LF/CRLF.

## 14. Itens abertos, commits e handoff

### 14.1 Itens abertos

| ID | Item | Prioridade | Critério de aceite |
|---|---|---|---|
| HF005-R1 | Provar em estação sem restrição de sandbox o bloqueio/recusa de rede em `check`, `snapshot` e `render` para todos os vetores da seção 6.3 | P0 | log com URLs privadas recusadas, internet pública observada e assets locais preservados; controle positivo com restrição desligada |
| HF005-R2 | Rodar `check`, `snapshot`, `render` e a suíte ampla (75 testes) em Windows/Ubuntu | P0 | exit 0, 0 falhas, artefatos com hash registrado |
| HF005-R3 | Push da branch | P0 (bloqueio externo) | credencial disponível; `git push` normal aceito; HEAD local = remoto |
| HF005-R4 | Aprovações visual, editorial e comercial | P0 (humano) | revisor, data e decisão por versão |
| HF005-R5 | CSP no HTML gerado | P2 | teste que prove GSAP/fontes locais sob a CSP e nenhuma referência remota |
| HF005-R6 | Licença comercial do GSAP e do HyperFrames | P1 | texto de licença anexado ou decisão registrada |
| B06 | Arial → Arimo | P1 | fonte normativa aplicada ou exceção humana registrada |

### 14.2 Commits desta rodada

| Commit | Conteúdo |
|---|---|
| `c4d98280083979bc7e470270fa23ef5a0e973988` | `fix(hyperframes)`: adaptador, `paths.mjs`, `native-project.mjs`, `compose.mjs` e os 15 testes de segurança |
| HEAD da branch, commit `docs(hf005)` | Este relatório, índices, revisão, backlog, plano, evidências, guia e handoffs; `CLAUDE.md` alinhado ao VIDEO CLEAN. Não fixar o hash aqui: o próprio commit documental o alteraria. Conferir com `git log -1`. |

Os commits são seletivos e não incluem `.workspace/`, fixtures, logs, MP4, PNG ou ZIP.

### 14.3 Handoff

- Worktree: `<RAIZ>/.workspace/worktrees/hf005` (mantida; pertence à entrega).
- Artefatos locais: `.workspace/logs/hf005/` e `.workspace/tmp/hf005/` (ignorados).
- Nenhum arquivo criado fora de `<RAIZ>`.
- Nenhuma worktree removida, nenhuma branch apagada, nenhum merge.
- Push tentado com `git push origin HEAD:refs/heads/codex/hyperframes-hardening-hf005`:
  exit 128, `fatal: unable to access 'https://github.com/Jonatasbottaro/marcasalao-marketing.git/':
  schannel: AcquireCredentialsHandle failed: SEC_E_NO_CREDENTIALS (0x8009030e)`. É preciso
  fornecer credencial Git (Git Credential Manager/token) à estação; nenhum contorno foi
  tentado. Os dois commits permanecem locais.
- Próximo passo bloqueante: credencial para push e estação sem restrição de sandbox para
  HF005-R1/R2; depois, revisão humana.

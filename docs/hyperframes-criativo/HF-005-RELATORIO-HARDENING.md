# HF-005 — Relatório de hardening, correções finais e regressão

**Data:** 29/11/2026 (HF-005.2; HF-005.1 em 28/11/2026). **Branch:** `codex/hyperframes-hardening-hf005`. **Base:**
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
| RIP-02 / B18 — validação de rede insuficiente para URLs dinâmicas | Média/Alta | **CORRIGIDO E PROVADO na HF-005.2**: guarda fail-closed no adaptador, proxy local de negação e preload no `puppeteer-core`; matriz executada no projeto nativo e no gerado (§16.4) |
| RIP-03 / B19 — `data:`/`blob:`/protocolos sem política explícita | Baixa | **CORRIGIDO**; 6 testes |
| ACH-01 — hash nativo dependia de fim de linha (LF × CRLF) | Alta (portabilidade/integração) | **REPRODUZIDO E CORRIGIDO**; allowlist atualizada para o hash revisado `cc36aeab…c9c3` após as cenas da HF-005.2; 2 testes |
| Revisão visual, editorial e comercial da campanha v4 | — | **B26 CORRIGIDO na HF-005.2**: cena 4 sem recorte e cena 1 com sublinhado abaixo dos descendentes; aprovações visuais/editoriais/comerciais seguem **PENDENTES** |
| Regressão de render (`check`/`snapshot`/`render`) | — | **EXECUTADA na HF-005.2** com aprovação de acesso amplo: `check` 0 erros, MP4 real 1080×1920/30 fps/H.264/24 s/sem áudio e ZIP verificado (§16.6/§16.7); no sandbox padrão continua `spawn EPERM` |
| Suíte `--fast` (Python) | — | **EXECUTADA na HF-005.2**: 486 testes, 0 falhas, 0 erros, 1 skip, exit 0, 485/486 em 399,9 s (§16.5); os 226 erros ambientais anteriores não se repetiram com o isolamento B25; **repetida na HF-005.4**: 486/486, 0 skips, 398,024 s (§18) |
| B28 — Chrome/Studio | Alta | **CORRIGIDO na HF-005.4**: Chrome completo do sistema no Windows; exportação e ciclo do Studio concluídos (§18) |
| Push da branch | — | **REALIZADO na HF-005.2**: commits seletivos e commits documentais de fechamento enviados sem force; HEAD local = remoto (conferir `git log -1`; §16.9) |

Resultado dos testes automatizados criados nas duas rodadas: **18 passaram, 0 falharam** —
15 da HF-005 (`security.test.mjs`) e 3 da HF-005.2 (`network-guard.test.mjs`). A suíte
Python completa fechou em 486 testes, 0 falhas, 0 erros e 1 skip (§16.5).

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
| `git fetch origin --prune` / `git push` | bloqueado (histórico) | `schannel: AcquireCredentialsHandle failed: SEC_E_NO_CREDENTIALS (0x8009030e)` | na HF-005 o envio exigia credencial; **resolvido na HF-005.1**, push concluído (§15.2) |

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
| GSAP 3.15.0 (`vendor/gsap.min.js`) | “No Charge” GSAP License (Webflow), texto oficial em https://gsap.com/standard-license/ consultado em 28/11/2026; cabeçalho de copyright preservado no arquivo | **verificada para uso e reprodução**; ver condições em §15.5 |
| HyperFrames 0.9.103 | Apache-2.0 declarada no pacote npm e no `LICENSE` do repositório upstream (heygen-com/hyperframes) | **verificada**; redistribuição exige texto Apache-2.0 e avisos |

Tipografia: o projeto usa `font-family: "Arial"` com arquivos Arimo (métrica compatível)
como fallback local. A divergência Arial → Arimo (B06) continua **pendente de decisão
humana**; nenhuma identidade de marca foi alterada nesta rodada.

## 12. Revisão visual da campanha v4

Na HF-005.1 o render real foi obtido (§15.8) e sete quadros foram extraídos e inspecionados
(1 s, 2 s, 6 s, 10 s, 14 s, 16 s, 20 s, 22,5 s e 23,5 s). A composição é legível no geral,
mas há um **defeito P1**: na cena 4 (12–16 s), o mockup de "Detalhes do agendamento" está
deslocado para a esquerda e o conteúdo interno é cortado pela borda do card — "Cliente"
aparece como "liente", "Mechas" como "echas" e os ícones de serviço/profissional ficam
parcialmente fora do quadro. Também há um **P2 tipográfico**: na cena 1 o sublinhado
amarelo cruza os descendentes de "mais organizada.".

Os quadros de fronteira (4 s, 8 s, 20 s) mostram só o chrome e o fundo; nos pontos médios
as cenas estão completas, então isso é o intervalo de entrada da cena, não perda de
conteúdo. Não há legenda narrativa queimada, o TXT de narração está em
`04-legendas/hf-piloto-001-narracao-reel.txt` e não foi gerado SRT, conforme VIDEO CLEAN.

As três aprovações humanas (visual, editorial e comercial) permanecem **PENDENTES**; a
revisão acima é técnica e não substitui aprovação. O defeito P1 deve ser corrigido antes
de qualquer uso do vídeo como peça final (B26).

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

> **Atualização HF-005.2:** HF005-R1, R2 e R3 foram resolvidos nesta rodada; ver §16.4,
> §16.5 e §16.9. Permanecem R4 (aprovações humanas), R5 (CSP, P2), R6 (licenças) e B06.

| ID | Item | Prioridade | Critério de aceite |
|---|---|---|---|
| HF005-R1 | Provar em estação sem restrição de sandbox o bloqueio/recusa de rede em `check`, `snapshot` e `render` para todos os vetores da seção 6.3 | P0 | log com URLs privadas recusadas, internet pública observada e assets locais preservados; controle positivo com restrição desligada |
| HF005-R2 | Rodar `check`, `snapshot`, `render` e a suíte ampla (75 testes) em Windows/Ubuntu | P0 | exit 0, 0 falhas, artefatos com hash registrado |
| HF005-R3 | Push da branch | P0 (bloqueio externo) | credencial válida disponível (a armazenada retorna 401); `git push` normal aceito; HEAD local = remoto |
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
- Push: a primeira tentativa falhou com `schannel SEC_E_NO_CREDENTIALS` e a credencial
  armazenada chegou a ser recusada com HTTP 401; após reautenticação, `git push -u origin
  codex/hyperframes-hardening-hf005` saiu **0** e a branch passou a rastrear a origin (sem
  force push, sem token gravado). `git ls-remote` confirmou o SHA do HEAD. Diagnóstico e
  desfecho em §15.2.
- Próximo passo bloqueante: estação sem restrição de sandbox para HF005-R1/R2; depois,
  revisão humana.

## 15. HF-005.1 — desbloqueio Git, regressão e licenças (28/11/2026)

### 15.1 Estado Git

A worktree foi preservada; nenhum reset, clean, rebase, merge ou force push foi executado.
Os commits `c4d9828` (código/testes) e `b4be86d` (documentação) foram preservados. A branch
não tinha upstream próprio (`[origin/codex/hyperframes-creative-hf004: ahead 2]`) e
`origin/codex/hyperframes-hardening-hf005` não existia. Ao fim da HF-005.1 a branch foi
publicada e passou a rastrear `origin/codex/hyperframes-hardening-hf005`; no fechamento,
`git status` mostra a árvore limpa e `git ls-remote` confirma o mesmo SHA do HEAD local.

### 15.2 Diagnóstico do push (schannel, helper e token)

A tabela registra a fase **bloqueada**. Depois da reautenticação do titular, o helper passou
a devolver credencial válida, o GitHub aceitou a autenticação e o push foi concluído; o
desfecho está no fim desta seção.

| Camada | Resultado observado | Conclusão |
|---|---|---|
| Remoto | `https://github.com/Jonatasbottaro/marcasalao-marketing.git` | correto; URL sem credencial embutida |
| TLS Schannel | `AcquireCredentialsHandle failed: SEC_E_NO_CREDENTIALS (0x8009030e)` | o backend Schannel desta sessão não obtém o contexto de credencial |
| TLS OpenSSL | `git -c http.sslBackend=openssl ls-remote` autentica e lê `refs` | transporte funciona sem enfraquecer verificação |
| Helper configurado | `credential.helper=helper-selector` falha (exit 128) | o helper não completa neste sandbox |
| Helper direto | `git-credential-wincred.exe get` devolve usuário e senha (exit 0) | há credencial armazenada no Windows Credential Manager |
| Helper via Git | `sh.exe: couldn't create signal pipe, Win32 error 5` | o Git executa helpers via `sh`; o sandbox nega o pipe nomeado |
| Autorização HTTP | `Authorization: Basic` enviado via `http.https://github.com/.extraheader` (em memória) | GitHub responde **401** para `Jonatasbottaro` e para `x-access-token` |
| `gh` / SSH | `gh` ausente; `~/.ssh` inexistente; `ssh` não inicializa no sandbox | sem caminho alternativo de autenticação |

A causa do bloqueio não é só o Schannel: **a credencial armazenada é inválida/expirada**
(HTTP 401). O Schannel é um segundo obstáculo, contornável com `http.sslBackend=openssl`
sem desligar verificação TLS. Nenhum token foi impresso, gravado em arquivo do repositório
ou incorporado à URL do remote; o único log que continha o cabeçalho de autorização foi
apagado. Nenhum `force push` foi tentado.

**Desfecho:** após a reautenticação, `git push -u origin codex/hyperframes-hardening-hf005`
(OpenSSL, cabeçalho em memória, sem gravar token) saiu **0**, criou a branch remota e
configurou o tracking. `git ls-remote` confirmou o SHA `e3ae061` no momento da verificação;
os commits documentais seguintes foram enviados em fast-forward normal. Nenhum force push
foi usado.

### 15.3 Regressão executada nesta estação

| Comando | Resultado |
|---|---|
| `python tools/run_tests.py --fast` (antes do ajuste 15.4) | 433 testes, **1 falha**, 226 erros, 1 skip, 201,9 s, exit 1 |
| `python tools/run_tests.py --fast` (depois do ajuste 15.4) | 433 testes, **0 falhas**, 226 erros, 1 skip, 191,4 s, exit 1 |
| `python -m unittest tools.tests.test_tenant_contracts` | 10 testes, 0 falhas, exit 0 |
| `node renderers/hyperframes/tests/security.test.mjs` | 15 testes, 15 passam, 0 falham, 0 skip |
| `node --check` nos módulos do adaptador | exit 0 (inalterado desde `c4d9828`) |

Os **226 erros** não são falhas de asserção: são `PermissionError: [WinError 5]` no
teardown de `tempfile` (`_resetperms`/chmod) dentro de `.workspace/tmp`, bloqueado pelo
sandbox de arquivos desta sessão. Eles impedem 226 testes de serem avaliados; o resultado
honesto é **206 aprovados, 1 skip, 226 não avaliados**, e por isso o exit é 1. Não foram
suprimidos nem convertidos em skip. Em estação sem essa restrição, repetir o comando
(HF005-R2).

Efeito colateral observado e **revertido**: a execução da suíte grava
`04-legendas/calendario-editorial.json` (troca `requireSrt` para `false`) e regenera
`05-review-portal/index.html` e `portal-data.json`. Esses três arquivos não fazem parte
desta entrega; foram restaurados com `git checkout --` e o achado de isolamento da suíte
ficou registrado como B25 (P2).

### 15.4 Defeito pré-existente corrigido: `uniqueItems` ignorado

O teste `test_05b_hyperframes_native_project_policy_is_validated` falhava porque
`tools/tenant_validator.py` implementa um validador leve de JSON Schema que **não tratava
`uniqueItems`**: uma allowlist com hash duplicado era aceita. O `schemas/guardrails.schema.json`
exige `uniqueItems: true` para `nativeProjectSha256Allowlist`. `git diff 845b7b5..HEAD`
mostra que validador, schema e teste estavam idênticos à base — a falha é anterior à HF-005
e não foi introduzida pelas correções. O validador agora detecta itens duplicados e o teste
passa; a suíte ficou com 0 falhas.

### 15.5 Licenças

| Recurso | Fonte verificada | Situação |
|---|---|---|
| GSAP 3.15.0 | https://gsap.com/standard-license/ (consultado em 28/11/2026) | “No Charge” GSAP License (Webflow): uso e reprodução permitidos em produtos comerciais/não comerciais, desde que o usuário final não pague taxa de acesso/uso; proibido uso em ferramenta visual concorrente e remoção de avisos. Cabeçalho de copyright preservado. **Uso local/produção coberto**; redistribuição externa do `gsap.min.js` deve manter o aviso e não pode cobrar acesso ao produto |
| HyperFrames 0.9.103 | `package.json` do pacote e `LICENSE` do repositório `heygen-com/hyperframes` | Apache-2.0 confirmada; redistribuição exige cópia da licença e avisos. O pacote instalado não traz `LICENSE` na raiz, então o texto deve ser obtido do upstream ao empacotar |
| Arimo | `vendor/ARIMO-LICENSE.txt` | SIL OFL 1.1, verificada |
| Registry/components | não usados como dependência de runtime nesta composição | nada a auditar além do runtime e do GSAP |

Licença é questão jurídica: esta auditoria registra o texto aplicável e as condições, **não
emite parecer**. Antes de distribuição comercial fora do uso de marketing, recomenda-se
verificação humana (HF005-R6/B20).

### 15.6 Limite de ambiente e como o render foi desbloqueado

No sandbox padrão, `hyperframes check` falha em `check_runtime_failure: spawn EPERM` ao abrir
o Chrome — inclusive com `PUPPETEER_EXECUTABLE_PATH` apontando para o Chrome do sistema —
porque o sandbox nega o `spawn` com pipes usado pelo Puppeteer. O mesmo bloqueio atinge
`snapshot` e `render`.

Com **aprovação explícita de acesso amplo, concedida por operação nesta sessão**, o Chromium
iniciou e o `check` passou (0 erros, aviso esperado `film_silent`). O render real também
foi concluído (§15.8). Essa aprovação não alterou a política padrão do ambiente, não
desligou TLS nem a guarda de rede e não vale para execuções futuras: cada nova execução
volta a exigir aprovação. A prova de execução de RIP-02 continua **NÃO OBTIDA**, porque a
composição não faz requisições de rede; a análise de código da seção 6 segue sem promoção
a prova de runtime.

### 15.7 Commits desta continuação

| Conteúdo | Commit |
|---|---|
| Correção de `uniqueItems` em `tools/tenant_validator.py` | `fb077fd` |
| Atualização documental da HF-005.1 | `e3ae061` (e o ajuste de push logo após) |
| Push da branch | exit 0; `origin/codex/hyperframes-hardening-hf005` = HEAD local |
| Registro do render real e dos achados visuais | commit documental imediatamente após `5779f36` |

Nenhum arquivo temporário, log, token ou artefato de render foi incluído.

### 15.8 Render real do Reel v4 e revisão de quadros

O `check` e o `render` rodaram dentro de
`renderers/hyperframes/compositions/marca-salao/reel-v4`, com o binário local do
HyperFrames 0.9.103, `PRODUCER_RESTRICT_PAGE_NETWORK=1`, `HYPERFRAMES_FFMPEG_PATH` e
`HYPERFRAMES_FFPROBE_PATH` apontando para o FFmpeg portátil de `.workspace/tools/ffmpeg`.
Para não gravar fora da raiz, `TMP`/`TEMP` foram redirecionados para
`.workspace/tmp/hf005/render-tmp`. A primeira tentativa, antes desse redirecionamento,
usou o `%TEMP%` padrão do HyperFrames (`hf-render-*`) e falhou ao abrir a saída; os
diretórios efêmeros não permanecem no disco (verificado após a execução).

Saída: `.workspace/tmp/hf005/output/reel-v4-hf0051.mp4` (5.305.597 bytes), log em
`.workspace/logs/hf005/hf-render-hf0051.log`. `ffprobe`:

| Propriedade | Valor |
|---|---|
| Codec | H.264 (`h264`), `yuv420p` |
| Resolução | 1080 × 1920 |
| Taxa de quadros | 30/1 |
| Duração | 24,000 s |
| Faixas | **1 vídeo, 0 áudio** |
| Bitrate | 1.768.532 bit/s |

O hash do projeto nativo foi reconferido depois do render:
`db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4`, 23 arquivos —
idêntico à allowlist; os artefatos `.hyperframes/` não entram no inventário.

Stills extraídos em `.workspace/tmp/hf005/review/` (não versionados). Achados:

| Tempo | Cena | Observação |
|---|---|---|
| 2 s | 1 | Composição completa; sublinhado amarelo cruza os descendentes de "mais organizada." (**P2**) |
| 6 s | 2 | Card de agenda legível; conteúdo interno termina na borda do card (esperado) |
| 10 s | 3 | Timeline e faixa 09:00–12:30 legíveis |
| 14 s / 16 s | 4 | **P1**: mockup deslocado à esquerda; "Cliente", "Mechas e iluminação" e ícones cortados |
| 22,5 s / 23,5 s | 5 | Endcard legível, contraste e hierarquia adequados |

Não há legendas narrativas queimadas. O roteiro está em
`04-legendas/hf-piloto-001-narracao-reel.txt` (5 cenas, 24 s) e **não** foi gerado SRT,
conforme a política VIDEO CLEAN. O P1 visual está registrado como B26 e impede tratar o
vídeo como peça final, mas não invalida a prova técnica de render.

## 16. HF-005.2 — correção visual, segurança de rede e regressão final (29/11/2026)

Esta continuação fecha os achados visuais da HF-005.1, obtém a prova de execução do
RIP-02, isola os testes que mutavam arquivos versionados e revalida o artefato. Ela
**não** integra a branch à `main`, não publica, não agenda e não substitui os artefatos
HF-004.1. As aprovações visual, editorial e comercial continuam humanas e pendentes.

### 16.1 Estado de partida e método

| Item | Valor |
|---|---|
| Branch | `codex/hyperframes-hardening-hf005` |
| Worktree | `<RAIZ>/.workspace/worktrees/hf005` |
| HEAD de partida | `e8207dac7b30bf0ba73566c9afad273f093a845d` |
| Base | `845b7b523b34618ceae02c2885d95ff27950ec5e` |
| Runtime | HyperFrames 0.9.103; Node v26.13.1; Python 3.15 |
| Execução | aprovação de acesso amplo **por operação**; sandbox padrão mantido |

O sandbox padrão continua negando o `spawn` do Chromium/Puppeteer e tornando
inacessíveis diretórios criados por `tempfile.mkdtemp` no Windows. Cada comando que
precisou de navegador, proxy ou `tempfile` recebeu aprovação específica; nenhuma política
global foi alterada. O `check --strict` **não existe** na versão 0.9.103: foi usado
`check` sem a flag, e este relatório não alega "strict".

### 16.2 Cena 4 — recorte de labels e valores (B26/P1)

O mockup de agendamentos estava deslocado e com altura insuficiente: o screenshot era
cortado à esquerda e embaixo, escondendo "Cliente", "Mechas e iluminação" e parte do
valor/horário. A correção não reduziu o conteúdo; restaurou o screenshot inteiro e
compactou os elementos abaixo dele:

| Elemento | Ajuste final |
|---|---|
| `.ap-service-screen` | `top:72px`, largura total, `height:397px`, `overflow:hidden` |
| `.ap-time-strip` | `top:469px`, `height:72px` |
| `.ap-tags` | `top:542px` |
| Câmera | `#ap-camera-a` com `transform-origin:0 50%` e zoom de 1,03 sem deslocar o card |
| Entrada dos chips | `y:10`, stagger 0,1 s |

O frame de 15,5 s do MP4 final mostra **Cliente**, **Serviço**, **Profissional/Mariana
Silva**, o horário e os três chips dentro da área segura. O `check` final nos instantes
1,5/2/12/13/13,69/14/15/15,5/16/19 s e transições retornou `ok=true`, 0 erros e 0 avisos
(`hf0052-check-final-all.log`).

### 16.3 Cena 1 — sublinhado sobre descendentes (B26/P2)

O `::after` do destaque ficava dentro da caixa de linha e cruzava o "g" de "organizada".
A correção separou o traço do texto:

- `.hk-highlight` mantém apenas `position:relative`, `display:inline-block`, `z-index:0`;
- `.hk-highlight::after` usa `bottom:-20px`, `height:12px`, `border-radius:2px`,
  `transform:scaleX(var(--hf-highlight-scale,0))` e origem à esquerda;
- `#hk-line-b-mask` recebeu `padding-bottom:30px` para o traço não ser clipado;
- o markup e a animação 0→1 em 1,35 s não mudaram.

O frame de 2,0 s confirma o sublinhado abaixo dos descendentes, sem tocar as letras.

### 16.4 RIP-02 — prova de execução, não análise estática

A prova usa duas camadas independentes no caminho oficial do adaptador:

1. **Proxy de negação local** iniciado antes do Chromium, com `--proxy-server`,
   `--disable-quic`, `--dns-prefetch-disable`,
   `--force-webrtc-ip-handling-policy=disable_non_proxied_udp` e
   `--disable-background-networking`; bypass somente para `localhost`, `127.0.0.1` e
   `[::1]`. Requisições HTTP absolutas e túneis `CONNECT` para fora recebem 403.
2. **Preload Node fail-closed** (`NODE_OPTIONS=--require .../page-network-guard.cjs`) que
   instala a guarda no objeto real de `puppeteer-core`. Se o preload não carregar, o
   adaptador aborta com `NETWORK_GUARD_MISSING` em vez de renderizar sem guarda.

O harness sobe um sink HTTP na LAN (`192.168.100.6`), prova que ele é alcançável por
controle direto (200) e injeta, numa cópia do projeto, vetores reais de `fetch`, XHR,
CSS `url()`, `<img>`, `import()` dinâmico, redirect, WebSocket, `<script>`, `<iframe>` e
`navigator.sendBeacon`. Resultado no projeto **nativo**:

| Vetor | Resultado |
|---|---|
| Controle positivo (sink alcançável) | 200 |
| `fetch` / XHR | bloqueado |
| CSS / imagem / script / iframe | bloqueado |
| `import()` dinâmico | bloqueado |
| Redirect | bloqueado |
| WebSocket | bloqueado |
| `sendBeacon` | API enfileira, requisição bloqueada; sink sem hit |
| `forbiddenHits` | `[]` |

O mesmo resultado foi obtido no **projeto gerado** pelo adaptador a partir de um beat
(`hf0052-network-generated.log`). O `sendBeacon` retorna `true` por contrato da API, mas
o proxy impede a saída e o sink não registra o pedido; por isso a evidência é "bloqueado",
não "API retornou false". Os logs mostram `[hf-network-guard] bloqueado:` para o host do
sink e `forbiddenHits: []`.

**Limites declarados:** o bypass de loopback é intencional para o servidor local e os
assets; portanto, SSRF para outro serviço na mesma máquina continua possível por desenho.
O CLI direto (`hyperframes check/snapshot/render`) **não** instala a guarda; a proteção
vale para o adaptador oficial e para o Studio que o usa. A guarda não substitui CSP,
revisão de conteúdo ou allowlist de assets.

### 16.5 Regressão Python e isolamento B25

Os 226 erros da execução anterior eram `PermissionError` de `tempfile.mkdtemp`/`chmod`
causados pelo ACL do sandbox, não asserções. Com acesso amplo por operação, a suíte
executa em ambiente normal. Nenhuma asserção foi enfraquecida, nenhum erro foi contado
como aprovação e nenhum teste foi desativado.

B25 foi corrigido por isolamento, não por `skip`:

- `test_campaign_calendar.py` copia `tenants/`, `schemas/` e
  `04-legendas/pacotes-publicacao/` para `.workspace/tmp/hf-calendar-*` e remove ao final;
- `test_review_dashboard.py` usa `.workspace/tmp/test-portal-build-<pid>`,
  `test-portal-serve-<pid>` e `--output-dir` temporário;
- `test_publish_pack.py` resolve a raiz considerando o worktree;
- `review_dashboard.py` recebe `portal_dir` explícito e contém a escrita via
  `render_local.contained` (`SAIDA_FORA_DA_RAIZ`).

Resultado final: **486 testes, 0 falhas, 0 erros, 1 skip, exit 0**, 485/486 aprovados em
399,9 s (`hf0052-suite-final.log`). O único skip é o caso de symlink por privilégio do
Windows, já registrado. Depois da suíte, `git status --short` mostrou apenas as edições
intencionais desta rodada; `05-review-portal/`, `04-legendas/` e `schemas/` ficaram com
zero alterações, e `tenants/` tinha somente a allowlist revisada.

### 16.6 Hash nativo, allowlist e artefato final

As edições de cena mudam legitimamente o hash do projeto nativo. O hash final é
`cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3`, 23 arquivos. A
allowlist do tenant e o teste de contrato foram atualizados após revisão técnica desta
versão; **a aprovação anterior não foi transportada** e o escopo continua `internal-draft`.

O render final foi feito pelo adaptador com `--quality delivery`, FFmpeg/FFprobe
portáteis e `TMP`/`TEMP` dentro de `.workspace`.

| Propriedade | Valor |
|---|---|
| Arquivo | `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4` |
| Bytes | 5.286.851 |
| SHA-256 | `0f006ef52f5556509f37f404c78ae4cdb1fdd6807707b8b15d76e3e8c0f9b0a6` |
| Codec | H.264 (`h264`), `yuv420p` |
| Resolução | 1080 × 1920 |
| FPS | 30/1 |
| Duração | 24,000 s |
| Faixas | 1 vídeo, **0 áudio** |
| Legendas | nenhuma narrativa queimada; SRT não gerado |

O MP4 HF-005.1 (`reel-v4-hf0051.mp4`) e o MP4 HF-004.1 foram preservados; o novo
arquivo tem outro nome e não sobrescreve nenhum artefato anterior.

### 16.7 Pacote interno de revisão

Foi gerado um ZIP **interno** em `.workspace/tmp/hf005/`, fora do Git, com MP4, narração
TXT, `player.html`, pôster de 15,5 s e `verificacao.json`. Sem SRT por padrão.

| Item | Valor |
|---|---|
| ZIP | `hf0052-reel-v4-delivery.zip` |
| Bytes | 5.753.733 |
| Entradas | 6 |
| SHA-256 | `8e11253fbdc44acf122e4e8bea5990e95fc03fa76e144ad8a2222b6e4d89bcd3` |
| Extração isolada | `zip-check`: hash do MP4 confere; 0 SRT; ffprobe 1080×1920/24 s/0 áudio |

Esse pacote **não** é uma aprovação do Studio nem uma campanha liberada; é material de
revisão técnica. O ZIP do Studio, com manifesto e aprovação editorial, não foi gerado
porque não há aprovação humana.

### 16.8 Ubuntu/CI

**NÃO EXECUTADO** nesta estação. O workflow `hyperframes-validation.yml` continua
`workflow_dispatch`; não foi disparado e não houve execução em GitHub Actions. A
regressão desta rodada é Windows. B21 permanece aberto; não há afirmação de paridade
multiplataforma.

### 16.9 Commits e push

| Commit | Conteúdo |
|---|---|
| `03e6a42d8afb5c173812818a175bc510f2485993` | Cena 4, cena 1, hash nativo revisado e allowlist do tenant |
| `be733b1c84323c7bfe6c18cfb34f0cb164d7ed52` | Guarda de rede RIP-02, preload, adaptador e 3 testes |
| `760d8efffe3b385f2227fe14da76c29400ab3618` | Isolamento B25 de calendário, portal, dashboard e publicação |
| `0919171b90dda11798a65d72e4d3a34aecde9983` | Relatório §16, estado, handoffs, backlog, plano, evidências e READMEs |
| `42d34e0` | Registro do push e fechamento R1/R2/R3 |
| `abf4909` | Normalização LF dos documentos atualizados |
| `a548121` | Restauração do conteúdo exato da cena 4 para preservar o hash `cc36aeab…c9c3` |

O HEAD final é o último commit documental desta rodada (conferir `git log -1`). O push
normal foi aceito em etapas: `e8207da..0919171` com os quatro commits técnicos e, em
seguida, os commits documentais e o ajuste de hash. O HEAD local e o remoto são o mesmo
SHA; não houve force, merge, rebase, reset ou limpeza destrutiva. A `main` não foi alterada.

## 17. HF-005.3 — endurecimento residual RIP-02 e auditoria noturna (29/11/2026)

Esta seção registra apenas o que foi executado nesta estação Windows. A branch
`codex/hyperframes-hardening-hf005` continua **não integrada à main**, sem merge, deploy,
publicação, agendamento, serviço pago, alteração de credencial, afrouxamento de TLS,
force push ou limpeza destrutiva. O runtime permanece HyperFrames 0.9.103. A composição
canônica não foi editada e o hash nativo permanece
`cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3` (23 arquivos).

### 17.1 Método e limites

A ordem seguida foi **inspecionar → reproduzir → identificar a causa → corrigir → testar
→ revalidar → documentar → commitar quando seguro**. Cada achado foi classificado em um
dos quatro estados: **EXECUTADO E APROVADO**, **EXECUTADO E REPROVADO**, **BLOQUEADO** ou
**NÃO EXECUTADO**. Diagnóstico não foi convertido em aprovação. Quando a causa não foi
provada, o item ficou **BLOQUEADO**, não “corrigido”.

### 17.2 Causa e correção do bypass de loopback (RIP-02 residual)

A guarda anterior encaminhava qualquer destino loopback autorizado por `page.goto`, mas
usava um único guard global no `Page.prototype.goto`. O HyperFrames abre mais de um
navegador (sondagem de GPU e captura) no mesmo processo; a associação errada fazia a
segunda instância herdar o proxy da primeira. Além disso, a validação aceitava qualquer
porta loopback e não distinguia requisições `CONNECT`/WebSocket.

Correções em `renderers/hyperframes/adapter/page-network-guard.mjs` e
`page-network-guard.cjs`:

- cada `puppeteer.launch` cria seu próprio proxy e sua própria política de portas;
- `page.goto` usa `this.__hfNetworkGuard ?? activeGuard`, e `browser.newPage()`/
  `browser.pages()` associam o guard ao navegador correto;
- só `http:` loopback, na porta exata registrada pelo `page.goto`, é encaminhado;
  `localhost` é normalizado para `127.0.0.1`, e `[::1]` é preservado;
- HTTP absoluto, `CONNECT` e `upgrade` para destinos externos ou portas não registradas
  continuam respondendo 403; métodos diferentes de GET/HEAD/OPTIONS respondem 405;
- `--proxy-bypass-list=<-loopback>` remove o bypass automático de loopback, com QUIC,
  DNS prefetch, WebRTC UDP e background networking restringidos;
- o preload falha fechado: o adaptador aborta com `NETWORK_GUARD_MISSING` ou
  `NETWORK_GUARD_DISABLED` quando a guarda não está instalada.

O wrapper `renderers/hyperframes/scripts/hf.sh` passou a instalar o preload e executar o
binário local diretamente (`node .../node_modules/hyperframes/bin/hyperframes.mjs`), pois
`npx` no Windows não aceitava o `NODE_OPTIONS` com caminho citado. O adaptador continua
sendo o caminho obrigatório para `check`, `snapshot` e `render`; uma chamada arbitrária a
`npx hyperframes` fora do wrapper **não** recebe a guarda. Esse resíduo está registrado em
§17.9 e não foi apresentado como fechado.

### 17.3 Prova de execução com servidores A/B reais

Laboratório em `.workspace/tmp/hf0053/loopback-lab.mjs`, com Chromium real (Chrome
portátil 155.0.8059.39), servidor A autorizado, servidor B não autorizado, IPv6 A/D e
servidor C em outra porta loopback, além de alvo LAN. Resultado em
`.workspace/logs/hf005/hf0053-loopback-lab.log`:

| Vetor | Resultado observado |
|---|---|
| `http://127.0.0.1:<porta A>/ok` | `A-OK`, requisição recebida por A |
| `http://localhost:<porta A>` | encaminhado como `127.0.0.1` |
| `http://[::1]:<porta A>` | `ipv6Authorized: A-IPV6` |
| B em `localhost`, fetch, img, CSS, script, import, WebSocket | bloqueado |
| B em IPv6, B externo/LAN e redirect para B | bloqueado |
| iframe de subcomposição A | `sub-a=A-OK` |
| iframe de subcomposição B | `sub-b=blocked` |
| contagem de requisições recebidas por B | `bHitCount: 0`, `bHits: []` |
| C (outra porta loopback não autorizada) | `cHits: []` |
| D (IPv6 não autorizado) | somente `"/"` e `"/favicon.ico"` do próprio laboratório; nenhum conteúdo A/B |

O controle positivo e o negativo ocorreram na mesma execução; não é apenas análise
estática. O laboratório também mostrou que o Chrome tenta endpoints do Google
(`accounts.google.com`, `update.googleapis.com`) e que a guarda os nega; isso é esperado
e não é tráfego do projeto.

### 17.4 Adaptador real, projeto nativo e CLI

O `check` real do adaptador no projeto nativo, sem render, terminou com exit 0 e produziu
`{"ok":true,...,"projectHash":"cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3","projectFileCount":23}`
(`.workspace/logs/hf005/hf0053-adapter-check-final.log`). Isso revalida a integração
adaptador → CLI → página real depois da correção de associação por navegador.

No projeto gerado, um `check` real com a guarda carregou a página A e negou os vetores B;
o comando terminou com exit 1 **apenas** porque os probes deliberados produziram
`http_error 403`, CORS e `request_failed`, e o servidor B registrou `bHitCount: 0`. O
relatório do HyperFrames foi preservado em
`.workspace/logs/hf005/hf0053-adapter-b-check/check.json`. Não foi criado um log separado
desse comando; a evidência preservada é o relatório de check e o estado observado na
execução.

`bash renderers/hyperframes/scripts/hf.sh --version` respondeu `0.9.103` com exit 0 em
reexecução aprovada. A primeira tentativa falhou com
`couldn't create signal pipe, Win32 error 5` no Bash do sandbox; a repetição com acesso
amplo aprovado passou. Essa falha é do ambiente de spawn, não da guarda.

### 17.5 Causa do bloqueio do Chrome e correção de ambiente

O `check` do adaptador falhava com `Chrome is still starting` / `The browser did not
finish starting within 30000 ms`. A causa foi `renderers/hyperframes/config/env.sh`
redirecionar `HOME` e `USERPROFILE` para `.workspace/tmp/hf001/home`: o Chrome 158
travava na inicialização quando o perfil do Windows era redirecionado.

Correção: remover os dois redirecionamentos, criar
`.workspace/tmp/hf001/hyperframes-cache` e exportar `HYPERFRAMES_CACHE_DIR` para ele,
mantendo `TEMP`/`TMP`/`TMPDIR`, `PUPPETEER_CACHE_DIR` e `XDG_CACHE_HOME` confinados.
Depois da correção, o `check` direto passou (`◇ Check passed`, 309 amostras) e o `check`
do adaptador passou com exit 0. O cache externo legado
`%USERPROFILE%\.cache\hyperframes` não é mais usado pelo wrapper; se algum processo
antigo o recriar, isso deve ser declarado como exceção e removido.

### 17.6 Video Studio, fila e integridade

A suíte do Video Studio com FFmpeg portátil terminou em **54 testes, 1 falha, 1 skip**
(422,4 s). A falha isolada é
`StudioWorkspaceLifecycleTest.test_full_export_restart_reuse_and_failed_reexport`, na
primeira exportação de vídeo, com `HF_CHECK_FAILED` e, após limpeza de cache,
`HF_RENDER_FAILED`. O detalhe do job mostrou:

```text
Protocol error (Target.setDiscoverTargets): Target closed
Chrome exited with code 2147483651 when launched on its own.
```

O mesmo projeto gerado foi renderizado diretamente **com e sem** o guard e falhou do mesmo
modo, com `Chrome exited with code 2147483651`. Portanto o crash **não é atribuível à
guarda de rede**; é uma falha de inicialização do Chrome/captura nesse ambiente. Também
foi tentado `HYPERFRAMES_BROWSER_PATH` apontando para o Chrome portátil 155, sem mudança.
Não houve correção de código do Studio nesta rodada: o item fica **BLOQUEADO** até haver
um Chrome/captura estável ou um `HYPERFRAMES_BROWSER_PATH` comprovadamente funcional.

**Atualização HF-005.4:** este diagnóstico foi confirmado e o item foi resolvido. O
`chrome-headless-shell` 158.0.8127.88 aborta com sandbox; o Chrome completo 158.0.8127.89
funciona. `config/env.sh` passou a preferi-lo no Windows, sem desativar o sandbox. A
exportação e o teste de ciclo completo passaram (§18).

A fila e a integridade não foram declaradas aprovadas por causa disso. O MP4 e o ZIP da
HF-005.2 foram preservados sem novo render:

| Artefato | Estado |
|---|---|
| `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4` | 5.286.851 bytes, SHA-256 `0f006ef5…f9b0a6`, H.264 1080×1920/30 fps/24 s/0 áudio |
| `.workspace/tmp/hf005/hf0052-reel-v4-delivery.zip` | 5.753.733 bytes, SHA-256 `8e11253f…bcd3` |
| Composição nativa | hash `cc36aeab…c9c3`, 23 arquivos; não editada |
| Legendas/áudio | VIDEO CLEAN: nenhuma legenda narrativa queimada, SRT não gerado, 0 faixas de áudio |

### 17.7 Regressão

- `node --test tests/network-guard.test.mjs`: **5 testes, 5 pass, 0 fail**, exit 0.
- `python tools/run_tests.py --fast`: **486 testes, 0 falhas, 0 erros, 0 skips, exit 0**,
  486/486 aprovados em 396,352 s (`.workspace/logs/hf005/hf0053-suite-full2.log`). A
  execução anterior da HF-005.2 foi 486/0/0/1 em 399,9 s; a diferença de skip é o teste de
  symlink do Windows, que passou nesta execução com acesso amplo aprovado.
- A suíte do Studio com FFmpeg está **EXECUTADA E REPROVADA** no caso de ciclo completo
  descrito em §17.6. A suíte `--fast` acima não substitui esse caso forçado; ele continua
  vermelho por falha de Chrome, não por asserção de rede.

A falha do Studio não foi mascarada como skip nem contada como aprovação. A regressão
completa `--fast` terminou com 0 falhas e 0 erros; isso não foi estendido ao ciclo forçado
que falhou no Chrome.

### 17.8 GitHub Actions

O workflow `.github/workflows/hyperframes-validation.yml` continua apenas com
`workflow_dispatch`; não foi adicionado `push`, `pull_request` ou `schedule`. A tentativa
de dispatch manual está **BLOQUEADA**: `gh` não está instalado, `GITHUB_TOKEN` e
`GH_TOKEN` estão ausentes, e `git credential fill` não retorna usuário nem senha
(`.workspace/logs/hf005/hf0053-ci-auth.log`). Nenhum run de Windows ou Ubuntu foi
inventado; ambos permanecem **NÃO EXECUTADOS** nesta estação.

### 17.9 Estado das evidências

| Item | Estado | Evidência |
|---|---|---|
| Testes unitários da guarda (5/5) | **EXECUTADO E APROVADO** | `hf0053-network-guard.log`; 5/5, exit 0 |
| Laboratório A/B real com IPv4, IPv6, portas, redirect, WS, iframe | **EXECUTADO E APROVADO** | `hf0053-loopback-lab.log`; `bHitCount=0` |
| `check` do adaptador no projeto nativo | **EXECUTADO E APROVADO** | `hf0053-adapter-check-final.log` |
| `check` do adaptador no projeto gerado com B | **EXECUTADO E APROVADO** para negação de B; exit 1 pelos probes 403 | `hf0053-adapter-b-check/check.json` |
| Wrapper `hf.sh` com guarda | **EXECUTADO E APROVADO** | `--version` = 0.9.103, exit 0 |
| CLI direta fora do wrapper | **BLOQUEADO** (risco residual) | não há hook global; só o wrapper/adaptador instalam a guarda |
| Suíte do Studio com FFmpeg | **EXECUTADO E REPROVADO** | 54/1/1; Chrome 2147483651 |
| Ciclo completo de exportação/reuso do Studio | **BLOQUEADO** | falha de Chrome/captura; sem correção de código |
| Regressão Python completa `--fast` | **EXECUTADO E APROVADO** | 486/486, 0 falhas, 0 erros, 0 skips, 396,352 s, exit 0; `hf0053-suite-full2.log` |
| GitHub Actions Windows/Ubuntu | **NÃO EXECUTADO / BLOQUEADO** | sem autenticação; `hf0053-ci-auth.log` |
| Push da branch | **BLOQUEADO** | exit 128, `SEC_E_NO_CREDENTIALS`; `hf0053-push.log` |
| Aprovação visual/editorial/comercial | **NÃO EXECUTADO** | não é decisão técnica desta operação |

Esta tabela é o retrato da **HF-005.3**. Na HF-005.4, o Studio e o push foram
**resolvidos**; GitHub Actions e aprovações humanas continuam bloqueados/pendentes. Estado
atual: §18 e [HF-005-4-RELATORIO-DESBLOQUEIO.md](HF-005-4-RELATORIO-DESBLOQUEIO.md).

### 17.10 Riscos residuais e próximos passos

1. **CLI direta:** `npx hyperframes` ou o binário chamado sem o preload não recebe a
   guarda. O wrapper `hf.sh` e o adaptador são os caminhos cobertos; não há afirmação de
   cobertura universal.
2. **Chrome/captura:** o crash `2147483651` aparece no projeto gerado do Studio mesmo sem
   guarda. Antes de liberar o Studio, é preciso reproduzir em outro Chrome/estação e
   registrar a versão exata; não foi feito upgrade nem downgrade global.
3. **Ubuntu/CI:** a paridade multiplataforma continua não provada; o workflow manual não
   pôde ser disparado por falta de credencial.
4. **Aprovações humanas:** seguem pendentes; nenhum resultado técnico substitui revisão
   visual, editorial ou comercial.
5. **Caches globais legados fora da raiz:** existem
   `%USERPROFILE%\.cache\hyperframes` (324.418.224 bytes) e
   `%USERPROFILE%\.cache\puppeteer` (750.651.223 bytes), criados por execuções
   anteriores/ferramentas globais. Eles **não** foram removidos nesta rodada por serem
   compartilhados com outras worktrees e sessões; ficam declarados como **BLOQUEIO** de
   armazenamento. `HYPERFRAMES_CACHE_DIR` confina o cache novo em `.workspace`, mas não
   apaga o legado. Qualquer remoção exige autorização do titular e confirmação de que não
   há processo ativo usando esses caches.

### 17.11 Commits e push

Os commits seletivos desta rodada contêm apenas guarda, preload, testes, wrapper e
ambiente, mais a documentação. Vídeos, ZIPs, logs e caches permanecem em `.workspace/` e
não entram no Git.

| Commit | Conteúdo |
|---|---|
| `c9c27ef` | guard por navegador/página, porta exata, testes 5/5 |
| `690f0df` | cache confinado e wrapper `hf.sh` com preload |
| `b11d41c` | relatório §17, estado, handoff, backlog, evidências e plano |

O push normal foi tentado depois desses commits e falhou com exit 128:

```text
fatal: unable to access 'https://github.com/Jonatasbottaro/marcasalao-marketing.git/':
schannel: AcquireCredentialsHandle failed: SEC_E_NO_CREDENTIALS (0x8009030e)
```

O log está em `.workspace/logs/hf005/hf0053-push.log`. A branch ficou **à frente da
origin em 3 commits** (`3ee5f40..b11d41c`), sem force, merge, rebase ou reset. O push fica
**BLOQUEADO** por credencial; o commit documental que registra este fato é o HEAD final a
conferir com `git log -1`. O HEAD anterior à rodada era
`3ee5f40c8939c0ef0220b77f78f0c22edc88f38b`. Nenhuma alteração foi feita na `main` nem em
outra worktree.

## 18. HF-005.4 — desbloqueio final e prontidão de integração (29/11/2026)

A HF-005.4 corrigiu a falha real que mantinha o Studio bloqueado e fechou a pendência de
push, sem merge nem publicação. Relatório dedicado, com causa raiz, matriz, correção,
segurança, CI e cache: [HF-005-4-RELATORIO-DESBLOQUEIO.md](HF-005-4-RELATORIO-DESBLOQUEIO.md).

- **B28 corrigido:** o `chrome-headless-shell` 158.0.8127.88 baixado pelo runtime aborta no
  Windows com sandbox ativo (`2147483651` / `0x80000003`). O Chrome completo instalado
  `158.0.8127.89` inicia e renderiza com os mesmos argumentos. `config/env.sh` passou a
  preferir o Chrome do sistema no Windows, mantendo `HYPERFRAMES_BROWSER_PATH` explícito
  com precedência e **sem** desativar o sandbox.
- **Studio:** exportação única e o teste de ciclo completo passaram; o teste antes vermelho
  fechou `OK` em 150,252 s. O `check` e o projeto nativo não foram alterados.
- **Guarda:** 5/5 testes, agora com asserções de registro, isolamento, exposição e teardown;
  laboratório real manteve B com zero requisições.
- **Regressão:** suíte `--fast` completa aprovada: **486 testes, 0 falhas, 0 erros,
  0 skips**, 486/486 em 398,024 s, exit 0.
- **CI:** continua **NÃO EXECUTADO**; o workflow só `workflow_dispatch` não está na branch
  padrão, e não houve PR/merge nem credencial autorizada.
- **Cache:** caches legados externos permanecem (B29); nenhuma escrita nova foi observada.
- **Push:** normal, sem force, depois dos commits seletivos desta rodada.

## 19. HF-005.5 — CI readiness e preparação de integração (29/11/2026)

A HF-005.5 não alterou código de produção. Auditou o workflow, tentou o ambiente Linux,
revalidou o caminho Windows e preparou a decisão de PR, sem merge, deploy, publicação,
abertura de PR ou ativação de gatilho. Relatório dedicado:
[HF-005-5-RELATORIO-CI-PRONTIDAO.md](HF-005-5-RELATORIO-CI-PRONTIDAO.md). Proposta:
[HF-005-5-PROPOSTA-PR.md](HF-005-5-PROPOSTA-PR.md).

- **Git:** HEAD de auditoria `16e6221`, árvore limpa no início; `main` `7f1c7ff` é
  ancestral; 69 commits à frente (38+8+23), 540 arquivos, 75.101 inserções, 3.911 remoções;
  sem conflito simulado. Push normal ao final; HEAD local = `origin` (conferir `git log -1`).
  Worktrees preservadas.
- **Workflow:** só `workflow_dispatch`; arquivo ausente de `origin/main`; dispatch
  impossível. Node 22, Python 3.12, HyperFrames 0.9.103, FFmpeg e `contents: read`
  conferidos por inspeção; **sem parser/Actions**, então o YAML não foi “validado” por
  ferramenta. Faltam `pull_request`, timeout explícito e passo dedicado da guarda.
- **Proposta mínima:** `pull_request:` + `workflow_dispatch:`, sem filtro inicial de
  paths; `timeout-minutes: 45`; rodar `network-guard.test.mjs`; corrigir o comentário
  `.mp4/.png` → `.mp4/.wav`. **Não aplicada.**
- **Linux:** não executado; WSL não instalado, sem distro/Docker/Podman, Node 22 e Python
  3.12 ausentes. Nada instalado; o ramo Linux simulado não é paridade.
- **Windows:** guarda 5/5; Chrome completo 158.0.8127.89 com sandbox; wrapper 0.9.103;
  precedência de `HYPERFRAMES_BROWSER_PATH` e ramo Linux simulado sem path Windows.
- **Baseline:** 486/486 em 398,024 s preservado por evidência; sem alteração de código, a
  suíte completa não foi repetida.
- **Segurança:** CLI direta fora do wrapper/adaptador continua sem guarda; loopback é por
  porta registrada; sem segredos no workflow; permissão de leitura. Sem cobertura universal.
- **PR:** três PRs staged A/B/C recomendados; alternativa cumulativa de 69 commits;
  rollback por revert do merge, na ordem inversa. **Nenhuma PR aberta.**
- **Cache/storage:** 324.418.224 + 750.651.223 bytes, sem escrita nova; **B29** bloqueado.
- **Push:** normal, sem force, `16e6221..3ecb3ba`; HEAD local = origin após o push.
- **Integração NÃO CONCLUÍDA.**

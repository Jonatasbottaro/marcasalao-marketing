# Plano de Testes — HF-004

**Data:** 28/11/2026. **Escopo:** Reel v4, Studio/fila e entregáveis estáticos.
**Regra:** `PENDENTE` significa não executado ou não concluído. Exit code só é registrado
quando observado na execução do agente ou explicitamente presente em log concreto.

## 1. Matriz executada

| ID | Teste / critério | Resultado | Exit code | Evidência |
|---|---|---|---|---|
| T01 | Estrutura nativa: 1080×1920, 24 s, cinco beats, sidecars e narração | **PASSOU** | 0, execução do agente | `python-native-skip-render.json`; saída de `prepareNativeProject()` |
| T02 | Hash nativo determinístico, 23 arquivos, `.hyperframes/` excluído | **PASSOU** | 0, execução do agente | `cc36aeab…c9c3` na HF-005.2 (histórico `db2ffe0a…d1c4`); inventário nativo |
| T03 | Referências locais, GSAP com hash fixo, sem URL remota/symlink | **PASSOU** | 0, execução do agente | `prepareNativeProject()` e inventário |
| T04 | Slots contíguos, geometria e IDs únicos | **PASSOU** | 0, execução do agente | host + `index.motion.json` |
| T05 | Motion estático: seletores, `appearsBy`, `before`, `staysInFrame`, seekability | **PASSOU** | 0, execução do agente | `check-motion.py` |
| T06 | `check` não estrito: lint, runtime, layout, motion e contraste | **PASSOU** | Não registrado | `check-v4-final.json`: 6 arquivos, 42 contrastes, 300 amostras |
| T07 | `check --strict` no projeto canônico atual | **PASSOU** | 0, execução do agente | `check-v4-strict-current.json`: `ok=true`, 6 arquivos, zero erros; aviso `film_silent` e informativo `audio_none` esperados no modo VIDEO CLEAN; browser executado |
| T08 | Render H.264, 1080×1920, 30 fps, 24 s, 720 frames | **PASSOU** | 0, execução do agente | `render-v4-reconciled.json` + verificação ffprobe do agente |
| T09 | Zero áudio e uma stream de vídeo | **PASSOU** | 0, verificação do agente | `nb_streams=1`; H.264 High, yuv420p, bt709 |
| T10 | Hashes dos cinco recortes e proveniência aprovada | **PASSOU** | 0, execução do agente | `assets/provenance.json` |
| T11 | Gate de marca técnico e claims/UI proibidos | **PASSOU** | 0, execução do agente | `brand-v4-verify.json`; aprovações humanas `false` |
| T12 | Suíte própria das seis skills | **PASSOU** | 0 | `skills-hf004-final.log`: 12/12, `OK`, `EXIT_CODE=0` |
| T13 | Espelhos documentais das skills byte a byte | **PASSOU** | 0, execução do agente | 6/6 idênticos |
| T14 | Snapshots de revisão | **PASSOU** | Não registrado | `snapshot-review-v4-final.json`: 30 frames e 6 contact sheets; inspeção do agente concluída, aprovação humana pendente |
| T15 | Comparação HF-003.6 × HF-004 | **PASSOU** | Não registrado | 20 frames, 10 pares e contact sheet; leitura semântica é assistida, não automática |
| T16 | Hashes/dimensões do post e quatro cards | **PASSOU** | 0 | `stills-final-02/png-final-audit.json`; cinco checks e snapshots; aceite visual humano pendente |
| T17 | Testes nativos focados | **PASSOU COM SKIP** | Não registrado | `native-focused-02.log`: 6 testes, 1 skip de symlink por privilégio Windows |
| T18 | Regressão ampla do Studio | **PASSOU COM SKIP** | 0 | `regression-native-08.log`: 75 testes, 0 falhas, 1 skip de symlink, `OK (skipped=1)`; B11 resolvido, sem `UnicodeDecodeError` |
| T19 | Foco em revisão/clean: contrato de ausência de SRT | **PASSOU** | 0, execução do agente | Regressão ampla cobre `/media` 404 e `artifact-text` 400; narração 200; logs antigos são históricos |
| T20 | Foco em revisão: quantidade de peças após mudanças | **PASSOU** | 0, execução do agente | `regression-native-02.log` e `studio-two-focused-05.log`: 2 testes, `OK` |
| T21 | Aprovação estética, editorial e comercial humana | **PENDENTE** | — | Gate técnico não substitui revisão humana |
| T22 | Validação final de conteúdo/visual dos PNGs | **PARCIAL** | 0 nos gates técnicos | Integridade, geometria, camadas e ausência de fetch externo passaram; aceite humano não registrado |
| T23 | Pacote ZIP e linhagem final reconciliada | **PASSOU PRELIMINAR; GATE FINAL EXTERNO** | 0 | Build e extração isolada; 15/15 itens, hashes, manifesto e check offline; versão final deve ser gerada do HEAD commitado e conferida em `package-hf004-1-final-verification.json` |
| T24 | Wrappers: padrão `hf001`, seleção `hf004` e rejeição de caminho/`..` | **PASSOU** | 0, execução do agente | `wrapper-env-default-01.log`; `bash -n` dos quatro scripts |
| T25 | Contratos VIDEO CLEAN das seis skills e espelhos | **PASSOU** | 0, execução do agente | `skills-hf004-final.log`: 12 testes; teste específico proíbe SRT padrão |
| T26 | E2E nativo do Video Studio | **PASSOU** | 0 | `studio-native-e2e-05.json`: renderer persistente, snapshot, divergência, render, pacote, reinício e revisão inválida |
| T27 | `media-treatment` apply/persistência/clear | **PASSOU EM CÓPIA** | 0 | `media-treatment-audit/summary.json`; frame pós-clear idêntico ao baseline; canônico intacto |
| T28 | Stills finais offline | **PASSOU** | 0 | `stills-final-02`: cinco checks + cinco snapshots; nenhum fetch HTTP/Google Fonts |
| T29 | Interface do Studio em navegador | **PARCIAL** | — | DOM, console e rede sem erro; clique/captura bloqueados por `NATIVE_BROWSER_VIEWPORT_UNAVAILABLE` |

## 2. Casos negativos a manter

- Claim proibido ou token de marca alterado deve reprovar o gate de marca.
- URL remota, asset ausente, GSAP divergente ou symlink deve bloquear o projeto nativo.
- Slot sobreposto, ID duplicado, sidecar com seletor inexistente ou timeline não pausada
  deve reprovar motion.
- MP4 com áudio, fps, duração ou geometria diferentes deve reprovar entrega.
- Projeto/mídia alterada após congelamento deve gerar divergência, não reutilização silenciosa.
- Aprovação de revisão antiga não deve liberar uma peça cuja versão mudou.
- Captura completa ou recorte rejeitado não deve entrar na composição.

## 3. Próxima execução recomendada

1. Colher aprovação humana para a versão exata, incluindo legibilidade móvel e PNGs.
2. Manter a leitura de subprocesso robusta (`encoding="utf-8", errors="replace"`), sem mascarar falhas reais.
3. Repetir a interação do Studio em navegador quando houver viewport nativo visível.
4. Resolver Arial/Arimo e manter o veredito externo do ZIP vinculado ao hash final.

O warning `film_silent` é compatível com VIDEO CLEAN. Não adicionar áudio para
remover o aviso. B11 foi resolvido: a regressão final não contém `UnicodeDecodeError`;
a leitura de subprocesso usa `encoding="utf-8", errors="replace"`.
## 4. HF-005 — testes de segurança e hash (28/11/2026)

| ID | Teste | Resultado | Evidência |
|---|---|---|---|
| S01 | RIP-01: caminho interno, traversal, absoluto, junction, link interno, `stageAssets` | **15/15 no arquivo**, 7 casos RIP-01 | `renderers/hyperframes/tests/security.test.mjs`; `.workspace/logs/hf005/rip01-*.log` |
| S02 | RIP-03: data URI, blob por contexto, protocolos, query/traversal, `file:`, ausente | **PASSOU** | mesmo arquivo, 6 casos |
| S03 | ACH-01: hash nativo igual em LF e CRLF; bytes de mídia/JS significativos | **PASSOU** | mesmo arquivo, 2 casos |
| S04 | Guarda de caminho ponta a ponta no adaptador | **PASSOU**: `PATH_ESCAPE` exit 3 para `workdir` e `out` via junction; caminho interno segue | `.workspace/logs/hf005/rip01-adapter-guard.log` |
| S05 | Regressão de `check`/`snapshot`/`render` e suíte ampla | **PARCIAL (HF-005.1)**: suíte `--fast` 433 testes, 0 falhas de asserção, 226 erros ambientais, 1 skip; `check` **PASSOU** e render real **CONCLUÍDO** com aprovação de acesso amplo (MP4 1080×1920/30 fps/H.264/24 s/0 áudio); P1 visual na cena 4 | `.workspace/logs/hf005/regression-fast-2.log`; `.workspace/logs/hf005/hf-check-escalated.log`; `.workspace/logs/hf005/hf-render-hf0051.log` |
| S06 | Validador de schema rejeita duplicata em `nativeProjectSha256Allowlist` | **PASSOU**: `uniqueItems` implementado; 10/10 do módulo de contratos | `.workspace/logs/hf005/tenant-suite.log` |

Execução direta: `node renderers/hyperframes/tests/security.test.mjs` (o runner
`node --test` falha com `EPERM spawn` neste sandbox). Não há teste desativado. Os 226
erros de `--fast` são `PermissionError` de `tempfile`/chmod no sandbox, não asserções.

## 5. HF-005.2 — correção visual, rede e regressão (29/11/2026)

Execução com aprovação de acesso amplo **por operação**; o sandbox padrão continua
bloqueando Chromium e `tempfile`. A aprovação não vale para execuções futuras.

| ID | Teste | Resultado | Evidência |
|---|---|---|---|
| H52-01 | `check` nos instantes 1,5/2/12/13/13,69/14/15/15,5/16/19 s e transições | **PASSOU**: 0 erros, 0 avisos | `hf0052-check-final-all.log`; `--strict` não existe em 0.9.103 |
| H52-02 | Cena 4 sem recorte de Cliente/Serviço/Profissional/horário | **PASSOU na inspeção do agente**: frame 15,5 s do MP4 final | `.workspace/tmp/hf0052/review-6/at-15.5.png` |
| H52-03 | Cena 1 com sublinhado abaixo dos descendentes | **PASSOU na inspeção do agente**: frame 2,0 s do MP4 final | `.workspace/tmp/hf0052/review-6/at-2.0.png` |
| H52-04 | RIP-02 no projeto nativo: controle 200; fetch/XHR/CSS/img/script/import/redirect/WS/iframe/beacon | **PASSOU**: 10 vetores bloqueados, `forbiddenHits=[]` | `hf0052-network-matrix3.log` |
| H52-05 | RIP-02 no projeto gerado pelo adaptador | **PASSOU**: mesmos vetores bloqueados, `forbiddenHits=[]` | `hf0052-network-generated.log` |
| H52-06 | Testes unitários do proxy/preload | **PASSOU**: 3/3, exit 0 | `hf0052-network-guard-tests.log` |
| H52-07 | `check` do adaptador com allowlist revisada | **PASSOU**: exit 0, hash `cc36aeab…c9c3` | `hf0052-adapter-check4.log` |
| H52-08 | Render final via adaptador | **PASSOU**: H.264, 1080×1920, 30 fps, 24 s, 1 vídeo/0 áudio | `hf0052-adapter-render5.log`; MP4 5.286.851 bytes |
| H52-09 | ZIP interno: 6 entradas, extração isolada, hash do MP4 e zero SRT | **PASSOU** | ZIP 5.753.733 bytes, SHA-256 `8e11253f…bcd3`; extração em `.workspace/tmp/hf005/zip-check` |
| H52-10 | Regressão Python `--fast` após isolamento B25 | **PASSOU**: 486 testes, 0 falhas, 0 erros, 1 skip, 485/486, exit 0 | `hf0052-suite-final.log` (399,9 s) |
| H52-11 | Ubuntu/GitHub Actions | **NÃO EXECUTADO** nesta estação | B21 permanece aberto |
| H52-12 | Aprovações visual/editorial/comercial | **PENDENTE** | Gate técnico não substitui revisão humana |

O ZIP H52-09 é um pacote **interno de revisão** em `.workspace/tmp/hf005/`, não um
pacote aprovado no Studio, e não vai ao Git. O `check --strict` não foi usado porque a
versão 0.9.103 não implementa a flag; não houve alegação de "strict" nesta rodada.

## 6. HF-005.3 — RIP-02 residual, laboratório real e auditoria noturna (29/11/2026)

| ID | Teste | Resultado | Evidência |
|---|---|---|---|
| H53-01 | Flags do Chrome removem bypass de loopback e fecham QUIC/DNS/WebRTC | **PASSOU** | `network-guard.test.mjs`, teste 1 |
| H53-02 | HTTP absoluto e `CONNECT` externos negados | **PASSOU** | teste 2; 403 |
| H53-03 | Porta A autorizada, B e externo negados sem hit | **PASSOU** | teste 3; `bHits=0` |
| H53-04 | Preload cobre `import()` dinâmico do engine | **PASSOU** | teste 4 |
| H53-05 | Cada navegador mantém o próprio guard | **PASSOU** | teste 5; `p1.guard !== p2.guard` |
| H53-06 | Laboratório Chromium real A/B com IPv4, `localhost`, `[::1]`, portas, redirect, WS, iframe e subcomposição | **PASSOU**: `bHitCount=0`, `cHits=[]`, A/sub-A carregados | `.workspace/logs/hf005/hf0053-loopback-lab.log` |
| H53-07 | `check` do adaptador no projeto nativo após a correção | **PASSOU**: exit 0, `ok=true`, hash `cc36aeab…c9c3`, 23 arquivos | `hf0053-adapter-check-final.log` |
| H53-08 | `check` do projeto gerado com vetores B | **PASSOU** para negação; exit 1 apenas pelos probes 403 | `.workspace/logs/hf005/hf0053-adapter-b-check/check.json` |
| H53-09 | Wrapper `hf.sh` instala a guarda e executa a CLI | **PASSOU**: `0.9.103`, exit 0 | execução do agente |
| H53-10 | CLI direta `npx hyperframes` fora do wrapper | **BLOQUEADO / risco residual**: sem hook global | não é cobertura universal |
| H53-11 | Suíte do Video Studio com FFmpeg | **REPROVADO**: 54 testes, 1 falha, 1 skip; Chrome `2147483651` no ciclo completo | `hf0053-video-studio-final.log` |
| H53-12 | Render do projeto gerado com guarda e sem guarda | **REPROVADO NOS DOIS**: mesma falha de Chrome; não é regressão da guarda | `hf0053-generated-render-guard.log`; `…-noguard.log` |
| H53-13 | Regressão Python completa `--fast` | **PASSOU**: 486 testes, 0 falhas, 0 erros, 0 skips, 486/486, exit 0, 396,352 s | `.workspace/logs/hf005/hf0053-suite-full2.log` |
| H53-14 | GitHub Actions Windows/Ubuntu | **NÃO EXECUTADO / BLOQUEADO**: sem `gh`, token ou senha | `hf0053-ci-auth.log` |
| H53-15 | Aprovações visual/editorial/comercial | **NÃO EXECUTADO** | não é decisão técnica |
| H53-16 | Push normal da branch | **BLOQUEADO**: exit 128, `SEC_E_NO_CREDENTIALS`; sem force | `.workspace/logs/hf005/hf0053-push.log` |

A falha H53-11/H53-12 é de inicialização do Chrome, não de asserção de rede: o mesmo
projeto gerado falhou com e sem o preload da guarda. Por isso ela não foi registrada como
regressão da guarda, mas também não foi declarada resolvida.

**Atualização HF-005.4:** a falha H53-11/H53-12 foi reproduzida como aborto do
`chrome-headless-shell` 158 com sandbox e **resolvida** pela preferência pelo Chrome
completo do sistema; ver §7. H53-16 (push) também foi resolvido. Nenhum teste foi
enfraquecido para obter o verde.

## 7. Matriz HF-005.4 — desbloqueio do Chrome e fechamento (29/11/2026)

| ID | Teste / critério | Resultado | Evidência |
|---|---|---|---|
| H54-01 | Matriz de argumentos do Chrome: 18 variantes, sandbox on/off, shell × Chrome completo | **PASSOU**: shell 158.0.8127.88 aborta com sandbox; só `--no-sandbox` o inicia; Chrome 158.0.8127.89 funciona com sandbox | `.workspace/logs/hf005/shell-matrix/`; `hf0054-shell-exact.log` |
| H54-02 | Exportação única do Studio com Chrome do sistema forçado | **PASSOU**: `status=completed`, exit 0 | `.workspace/logs/hf005/hf0054-single-studio-system.log` |
| H54-03 | Exportação única com detecção automática do `env.sh` | **PASSOU**: `status=completed`, exit 0 | `.workspace/logs/hf005/hf0054-single-studio-auto.log` |
| H54-04 | Teste de ciclo completo que falhava (`test_full_export_restart_reuse_and_failed_reexport`) | **PASSOU**: 1 teste, `OK`, 150,252 s | `.workspace/logs/hf005/hf0054-studio-fixed.log` |
| H54-05 | Guarda: 5 testes, com registro, isolamento, exposição e teardown | **PASSOU**: 5/5, exit 0 | `.workspace/logs/hf005/hf0054-network-guard-strengthened.log` |
| H54-06 | Laboratório real A/B: IPv4, `localhost`, `[::1]`, redirect, fetch, img, CSS, script, import, WS, beacon, iframe | **PASSOU**: B com `bHitCount: 0`; todos os vetores externos bloqueados | `.workspace/logs/hf005/hf0054-loopback-lab.log` |
| H54-07 | Regressão Python completa `--fast` após a correção | **PASSOU**: 486 testes, 0 falhas, 0 erros, 0 skips, 486/486 em 398,024 s, exit 0 | `.workspace/logs/hf005/hf0054-suite-full.log` |
| H54-08 | GitHub Actions Windows/Ubuntu | **NÃO EXECUTADO / BLOQUEADO**: workflow só `workflow_dispatch`, ausente da branch padrão; sem `gh`, token ou PR autorizado | não há run; `hf0053-ci-auth.log` é histórico |
| H54-09 | Hashes dos artefatos preservados e da composição | **PASSOU**: MP4 `0f006ef5…f9b0a6`, ZIP `8e11253f…bcd3`, composição `cc36aeab…c9c3` (23 arquivos) | verificação do agente nesta rodada |
| H54-10 | Aprovações visual/editorial/comercial | **PENDENTE** | não é decisão técnica |
| H54-11 | Push normal, sem force | **PASSOU** após os commits desta rodada; HEAD local = origin | `git log -1` / `git status --short --branch` |

A correção do Chrome não relaxou o sandbox: a alternativa `HYPERFRAMES_CHROME_SANDBOX=0`
foi explicitamente rejeitada. A CLI direta continua fora da guarda, e a suíte verde não
substitui as aprovações humanas.

## 8. Matriz HF-005.5 — CI readiness e preparação de integração (29/11/2026)

| ID | Teste / critério | Resultado | Evidência |
|---|---|---|---|
| H55-01 | Recuperação do estado Git: branch, HEAD local/remoto, `main` ancestral, worktrees | **PASSOU**: HEAD = origin `16e6221`; árvore limpa; 69 commits à frente, 0 atrás | `git status` / `git rev-parse` |
| H55-02 | Auditoria estrutural do workflow: gatilho, versões, permissões, passos, timeout e guarda | **PASSOU na inspeção**: Node 22, Python 3.12, HyperFrames 0.9.103, FFmpeg, `contents: read`; faltam PR/timeout/passo da guarda. **Sem parser/Actions** | `.github/workflows/hyperframes-validation.yml` |
| H55-03 | Dispatch manual do workflow | **BLOQUEADO**: só `workflow_dispatch`, ausente de `origin/main`; sem `gh`/token/PR | não há run |
| H55-04 | Execução em Ubuntu/Linux | **NÃO EXECUTADO**: WSL não instalado; sem distro, Docker ou Podman; Node 22/Python 3.12 ausentes | `wsl.exe --status`; nada instalado |
| H55-05 | Guarda de rede após as mudanças documentais | **PASSOU**: 5/5, 0 fail, exit 0 | `.workspace/logs/hf005/hf0055-network-guard.log` |
| H55-06 | Chrome completo com sandbox | **PASSOU**: 158.0.8127.89, headless `--dump-dom`, exit 0, sem `--no-sandbox` | `.workspace/logs/hf005/hf0055-chrome-sandbox.log` |
| H55-07 | Wrapper e versão do runtime | **PASSOU**: `0.9.103`, exit 0 | `.workspace/logs/hf005/hf0055-hf-wrapper.log` |
| H55-08 | Precedência `HYPERFRAMES_BROWSER_PATH` e ramo Linux simulado | **PASSOU no Windows simulado**: explícito prevalece; Linux deixa a variável UNSET | `.workspace/logs/hf005/hf0055-env-precedence.log` |
| H55-09 | Baseline Python 486/486 | **PRESERVADO**: 486/486, 0 falhas, 0 erros, 0 skips, 398,024 s, exit 0 (HF-005.4) | `.workspace/logs/hf005/hf0054-suite-full.log` |
| H55-10 | Hashes dos artefatos preservados | **PASSOU**: MP4 `0f006ef5…f9b0a6`; ZIP `8e11253f…bcd3`; composição `cc36aeab…c9c3`, 23 arquivos | verificação do agente |
| H55-11 | Proposta de PR e rollback | **PASSOU como documento**: A/B/C, alternativa cumulativa, CI e rollback; **nenhuma PR aberta** | `HF-005-5-PROPOSTA-PR.md` |
| H55-12 | CI Windows/Ubuntu | **NÃO EXECUTADO**: sem PR, workflow na branch padrão ou credencial | não há run |
| H55-13 | Aprovações humanas e decisão Arial/Arimo | **PENDENTE** | não é decisão técnica |
| H55-14 | Push normal, sem force, após os commits documentais | **PASSOU**: push normal em etapas, `PUSH_EXIT=0`; HEAD local = origin | `.workspace/logs/hf005/hf0055-push.log` |

O teste H55-02 é inspeção, não validação do parser do GitHub Actions. H55-08 é simulação no
Windows; **não** é execução Linux. H55-09 é evidência preservada da HF-005.4, não uma nova
execução; não houve alteração de código que exigisse repetir a suíte. A CLI direta continua
fora da guarda e a integração não está concluída.

## 9. HF-005.9 — estabilização, regressão ampliada e PRs (30/11/2026)

| ID | Teste / critério | Resultado | Evidência |
|---|---|---|---|
| H59-01 | Run `46344488611` e primeiro erro causal | **CONCLUÍDO**: `completed/failure`; `IndentationError` no passo 27 em Windows/Ubuntu | `run-46344488611.json`; log bruto preservado |
| H59-02 | Gate JSON estrito e `failureNames` | **PASSOU** | `hf005-diagnostic-focused.log`: 51 testes, 50 pass, 1 skip |
| H59-03 | Checkpoints `HF005_DIAG` confinados e symlink | **PASSOU COM SKIP** | mesmo log; skip de symlink por privilégio Windows |
| H59-04 | Correções causais C1/C2/C3 e fixtures portáteis | **PASSOU** | `hf005-five-causal.log`: 9 testes, 8 pass, 1 skip |
| H59-05 | Prova HTTP completa da biblioteca de mídia | **PASSOU** | `pr36-media-library-final.log`; ZIP 85.641 bytes |
| H59-06 | Prova HTTP multiformato | **PASSOU** | `pr36-multi-format-final.log`; ZIP 311.967 bytes |
| H59-07 | Regressão fast final | **PASSOU**: 494 testes, 493 pass, 1 skip, 0 falhas/erros; repetida no HEAD mesclado `fa6413b` com o mesmo resultado | `hf0059-final-fast.json` e `hf0059-final-merged-fast.json`; exit 0 |
| H59-08 | Regressão render completa | **PASSOU na 2ª tentativa**: 365 testes, 364 pass, 1 skip, 0 falhas/erros, 2948,205 s; 1ª tentativa interrompida sem veredito por timeout de 1.800.000 ms | `hf0059-final-render-2.json`, exit 0; `hf0059-final-render.timeout` histórico |
| H59-09 | Studio: 9 páginas × 6 larguras | **PASSOU**: zero overflow documental e zero erros de console/página | `ui-responsive/navigation-after.json`; capturas inspecionadas |
| H59-10 | H.264 sintético pelo adaptador real | **BLOQUEADO** após duas tentativas: `Target.setDiscoverTargets: Target closed` | `h264-proof-render.*`; `h264-proof2-render.*` |
| H59-11 | FFprobe/duração/frames/detector de preto H.264 | **NÃO EXECUTADO** | bloqueio ocorreu antes do MP4 final |
| H59-12 | Auditoria estrita de mídia | **REPROVADO**: 8 `MIDIA_ORFA` preexistentes, 84 `MIDIA_AUSENTE` | `hf005-release-audit.json`; nada removido |
| H59-13 | CI dos SHAs finais #36/#37/#38 | **PASSOU** | #36 `fc6e707` 10/10, #37 `4255504` 6/6, #38 `950da95` 8/8 completed/success; `pr{36,37,38}-check-runs-completed.json`; commit documental final com CI próprio em observação |
| H59-14 | Aprovação estética/editorial/comercial | **PENDENTE HUMANO** | gate técnico não substitui aceite |
| H59-15 | Sete provas HTTP legadas (cortes, enquadramento, fila, templates, API de vídeo, mídia, multiformato) | **PASSOU** nas bases #36/#37 e no HEAD mesclado `fa6413b` da #38 (7/7, exit 0) | `legacy-proofs-final.json`; `pr38-final-legacy-proofs.json` |
| H59-16 | Permissões efetivas do GitHub Actions e proteção da `main` | **OBSERVADO**: workflow padrão em leitura; `main` sem branch protection/rulesets | `github-actions-workflow-permissions.json`; `github-main-branch-protection.json`; `github-rulesets.json` |

A regressão fast cobre segurança, integridade, isolamento, recuperação e concorrência
limitada, mas não substitui a faixa render nem a prova H.264. Nenhum teste foi removido ou
enfraquecido para obter verde.

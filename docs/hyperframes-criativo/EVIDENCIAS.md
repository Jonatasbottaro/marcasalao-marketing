# Evidências — HF-004

**Data:** 28/11/2026. Este índice registra o que existe e o que cada evidência prova.
Caminhos `.workspace/` são locais e ignorados pelo Git; não são sincronizados entre
estações. Se uma evidência precisar sobreviver à retomada remota, deve ser preservada ou
movida para o local versionado adequado mediante autorização.

## 1. Identidade do Reel v4

| Item | Valor |
|---|---|
| Projeto canônico | `renderers/hyperframes/compositions/marca-salao/reel-v4/` |
| Hash nativo atual (HF-005.2) | `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3` |
| Arquivos no inventário | 23 |
| MP4 reconciliado, candidato a canônico | `.workspace/tmp/hf004/output/reel-v4-final-reconciled.mp4` |
| SHA-256 do MP4 reconciliado | `058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff` |
| Hash nativo no render HF-004.1 (histórico) | `db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4` |
| MP4 atual HF-005.2 | `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4` — 5.286.851 bytes |
| SHA-256 do MP4 HF-005.2 | `0f006ef52f5556509f37f404c78ae4cdb1fdd6807707b8b15d76e3e8c0f9b0a6` |
| ZIP interno HF-005.2 | `.workspace/tmp/hf005/hf0052-reel-v4-delivery.zip` — 5.753.733 bytes, 6 entradas |
| SHA-256 do ZIP HF-005.2 | `8e11253fbdc44acf122e4e8bea5990e95fc03fa76e144ad8a2222b6e4d89bcd3` |
| MP4 anterior, preservado como histórico | `.workspace/tmp/hf004/output/reel-v4-final.mp4` |
| SHA-256 do MP4 anterior | `925fd444ee5a0231d78ace30da3e716d27523fedde6b7e066c660d3fa563941e` |
| Hash no render anterior | `56606664109c073ec47e66212c52d7e79acafff77cb5649bef75164e98b9bfbe` |
| Formato de ambos | H.264 High, yuv420p, bt709, 1080×1920, 30 fps, 24 s, 720 frames |
| Streams de ambos | 1 vídeo; 0 áudio |

O render reconciliado registra o hash nativo atual e foi escolhido como canônico
técnico. A comparação integral obteve PSNR médio de 64,576685 dB e SSIM All de
0,999800; dez pares de frames, incluindo três em resolução completa, não mostraram
diferença semântica. O MP4 anterior permanece preservado como histórico. A escolha
não substitui aprovação estética, editorial ou comercial.

## 2. Proveniência dos cinco recortes

| Arquivo | SHA-256 |
|---|---|
| `assets/hook-hero-safe.jpg` | `67ac0126…f2ad` |
| `assets/agenda-week-safe.jpg` | `4643fdf6…258` |
| `assets/time-slot-final.jpg` | `af9530e6…c32c` |
| `assets/appointment-service-safe.jpg` | `8f0a5e7e…631` |
| `assets/appointment-status-final.jpg` | `ce57e387…14a` |

Fonte completa: `assets/provenance.json` e
[PROVENIENCIA-MIDIAS-REEL-V4.md](PROVENIENCIA-MIDIAS-REEL-V4.md). Os hashes abreviados
são para leitura; o JSON contém os valores integrais. Capturas completas e recortes
iniciais rejeitados não são evidência de uso autorizado.

## 3. Relatórios locais

| Evidência | Prova | Limite |
|---|---|---|
| `.workspace/logs/hf004/python-native-skip-render.json` | Histórico: estrutura nativa `ok=true`, hash de então, 23 arquivos | Não renderiza; veredito atual no strict canônico |
| `.workspace/logs/hf004/check-v4-final.json` | Histórico: lint/runtime/layout/motion/contraste; 42 contrastes; 300 amostras | `strict=false`; warning `film_silent` esperado |
| `.workspace/logs/hf004/check-v4-strict-current.json` | `check --strict` canônico: `ok=true`, 6 arquivos, zero erros; aviso `film_silent` e informativo `audio_none` compatíveis com VIDEO CLEAN; browser executado | Não substitui inspeção visual ou aprovação humana |
| `.workspace/logs/hf004/brand-v4-verify.json` | Gate técnico `ok=true` | Aprovações visual/editorial/commercial `false` |
| `.workspace/logs/hf004/render-v4-final.json` | Render anterior, H.264, geometria, duração e zero áudio | Histórico; hash antigo |
| `.workspace/logs/hf004/render-v4-reconciled.json` | Render reconciliado com hash nativo atual, geometria, duração e zero áudio | Equivalência consolidada em `mp4-equivalence-review.json` |
| `.workspace/logs/hf004/mp4-equivalence-review.json` | Canônico técnico escolhido; PSNR/SSIM integrais e dez pares inspecionados | Não substitui aprovação humana |
| `.workspace/logs/hf004/snapshot-review-v4-final.json` | 30 frames e 6 contact sheets | Não aprova estética |
| `.workspace/logs/hf004/skills-hf004-verify.log` | 12 testes, `OK` | Exit code não registrado |
| `.workspace/logs/hf004/native-focused-02.log` | 6 testes, `OK (skipped=1)` | Cobertura focada, não suíte completa |
| `.workspace/logs/hf004/regression-native-02.log` | Histórico intermediário: 69 testes, 0 falhas, 1 skip; exit code 0 observado pelo agente | Superado pela regressão final de 75 testes |
| `.workspace/logs/hf004/studio-two-focused-05.log` | 2 testes de revisão, `OK` | Foco específico; não repete a suíte completa |
| `.workspace/logs/hf004/regression-native-01.log` | Histórico: 62 testes, 4 falhas antes das correções | Não representa o estado atual |
| `.workspace/logs/hf004/studio-four-focused-03.log` | Histórico: expectativa SRT 400 vs 404 | Contrato clean corrigido depois |
| `.workspace/logs/hf004/studio-two-focused-04.log` | Histórico: 6 vs 4 peças | Duplicação de peças corrigida depois |
| `.workspace/logs/hf004/png-deliverables-verify.json` | Cinco PNGs íntegros, hashes e dimensões | Aceite visual final pendente |
| `.workspace/logs/hf004/fase12-validacao-documental-01.json` | Revalidação consolidada da Fase 12, exit code 0 | Não executa regressão longa nem aprovação humana |
| `.workspace/logs/hf004/registry-consumption-recheck-01.log` | Reexecução atual: 13 checks, 14 limitações, zero tentativas de rede e exit code 0 | LinkeDOM não faz layout/pintura; 14 assets registry ficam locais e não são empacotados |
| `.workspace/logs/hf004/registry-consumption-final.log` | Histórico preservado da prova registry anterior | Não é a evidência atual; o empacotador copia o recheck com este nome interno |
| `.workspace/logs/hf004/skills-hf004-final.log` | 12 testes das seis skills, `OK`, exit code 0; inclui proibição de SRT padrão e espelhos | Não aprova aparência ou comercial |
| `.workspace/logs/hf004/wrapper-env-default-01.log` | Padrão `hf001`, seleção `hf004` e rejeição de quatro nomes inseguros; exit code 0 | Valida ambiente, não render |
| `.workspace/logs/hf004/studio-native-e2e-05.json` | E2E nativo `ok=true`: renderer, snapshot, divergência, render, pacote, reinício e revisão inválida | Aprovações visual/editorial/comercial `false` |
| `.workspace/logs/hf004/stills-final-02/` | Cinco checks e cinco snapshots aprovados; exit 0; sem fetch HTTP/Google Fonts | Não substitui aceite visual humano |
| `.workspace/logs/hf004/media-treatment-audit/summary.json` | Apply, persistência e clear em cópia isolada; PSNR/SSIM e integridade do canônico | Não é tratamento aplicado à campanha final |
| `.workspace/logs/hf004/regression-native-08.log` | 75 testes, 0 falhas, 1 skip de symlink; `OK (skipped=1)`, exit code 0 | B11 resolvido: nenhum `UnicodeDecodeError`; leitura de subprocesso com `errors="replace"` |
| `.workspace/logs/hf005/hf0052-network-matrix3.log` | RIP-02 no projeto nativo: controle positivo 200; `fetch`/XHR/CSS/img/script/import/redirect/WS/iframe/beacon bloqueados; `forbiddenHits=[]` | Projeto de teste com URLs injetadas; não é o projeto canônico |
| `.workspace/logs/hf005/hf0052-network-generated.log` | Mesma matriz no projeto gerado pelo adaptador; todos os vetores bloqueados, sem hits | Projeto gerado de um beat, não a campanha completa |
| `.workspace/logs/hf005/hf0052-network-guard-tests.log` | 3 testes unitários do proxy/preload: 3 pass, 0 fail | Não cobre todo o navegador sozinho; a matriz acima cobre |
| `.workspace/logs/hf005/hf0052-check-final-all.log` | `check` 0.9.103 nos instantes 1,5–19 s e transições: 0 erros, 0 avisos | `--strict` não existe em 0.9.103; não foi inventado |
| `.workspace/logs/hf005/hf0052-adapter-render5.log` | Render final via adaptador, hash nativo `cc36aeab…c9c3`, 1080×1920, 24 s, 1 vídeo/0 áudio | Log local, não versionado |
| `.workspace/logs/hf005/hf0052-suite-final.log` | Suíte Python `--fast` final (resultado na seção HF-005.2) | Executada com acesso amplo por operação; sandbox padrão bloqueia `tempfile` |
| `.workspace/tmp/hf0052/review-6/` | Frames do MP4 final: 2,0 s (cena 1) e 13,4/15,5/23,75 s (cena 4/endcard) | Revisão do agente; aprovação humana pendente |
| `.workspace/logs/hf004/package-hf004-1-final-verification.json` | Veredito externo **executado e aprovado** do ZIP final: `ok=true`, 15 checagens (CRC, paths, hashes, 15 itens, PNG, MP4, manifesto, conteúdo, check offline do Reel extraído), SHA-256 `8e62383e…a61d`, 12.157.887 bytes, 153 entradas, `source.head=296c130`, `source.treeDirty=false` | Não embute o próprio hash do ZIP; o hash e o veredito ficam fora do arquivo `hyperframes-hf004-1-campaign-v4-final.zip`. **Evidência local: `.workspace/` não vai ao Git nem sincroniza** |

O relatório `check-v4-strict-transitions.json` é histórico: contém log textual antes do
JSON, refere-se a `.workspace/tmp/hf004/reel-v4-project` e registra fetching de Inter.
Não deve ser usado como veredito strict do projeto canônico atual.

## 4. Comparação visual

Diretório: `.workspace/tmp/hf004/comparison-hf0036-hf004/`.

- `frames/`: 20 quadros lógicos, 10 por vídeo. Há 40 arquivos físicos porque cada tempo
  aparece em duas convenções de nome.
- `pairs/`: 10 pranchas lado a lado.
- `comparison-contact-sheet.jpg`: visão conjunta.
- `hf004-final-ffprobe.json`: formato do MP4 final.
- `baseline-ffprobe.json`, `hf004-ffprobe.json`: metadados comparativos.
- `video-sha256.txt`, `hf004-final-sha256.txt`: hashes.

Tempos: 0, 2, 6, 10, 14, 16,6, 16,8, 18, 22 e 23,9 s em cada vídeo. As duas
primeiras tentativas de contact sheet falharam no filtro `tile`; a terceira, com `xstack`,
produziu o arquivo. Exit code explícito não está registrado.

### 4.1 Equivalência entre os dois renders v4

Diretório: `.workspace/tmp/hf004/mp4-equivalence/`. A comparação integral usou PSNR e
SSIM; dez tempos foram extraídos dos dois MP4s e a prancha
`equivalence-contact-sheet.jpg` foi inspecionada. Os pares de 12,3 s, 16 s e 20,3 s
também foram lidos em resolução completa.

| Métrica | Resultado |
|---|---|
| PSNR médio | 64,576685 dB |
| PSNR mínimo | 57,617095 dB |
| SSIM All | 0,999800 |
| Vídeo | H.264, 1080×1920, 30 fps, 24 s, 720 frames, zero áudio em ambos |

Não houve diferença semântica observada nas amostras. O reconciliado foi adotado como
canônico técnico por registrar o hash nativo atual; o anterior permanece histórico.
Evidência: `.workspace/logs/hf004/mp4-equivalence-review.json`,
`mp4-equivalence-psnr.log` e `mp4-equivalence-ssim.log`.

## 5. Entregáveis estáticos

| Arquivo | Dimensão | SHA-256 |
|---|---|---|
| `deliverables/post-4-5/post-4-5-1080x1350.png` | 1080×1350 | `0436687e560cddd1c9254c0f1c6c3852ef7586956d5db1e97fb2ea65cf7a7f3e` |
| `deliverables/carrossel/card-01-1080x1080.png` | 1080×1080 | `201baa8e074fb4b549754ac9265e10b64439885172041ea555615d36cc7520da` |
| `deliverables/carrossel/card-02-1080x1080.png` | 1080×1080 | `224a3241f60838050e07474dccbf7ba6934c3775c5f7cd23166c2d97da6696ad` |
| `deliverables/carrossel/card-03-1080x1080.png` | 1080×1080 | `5d63160743d4ba0c7c247f93a78f08ba1f26579650f633c32e993966e2d8cf79` |
| `deliverables/carrossel/card-04-1080x1080.png` | 1080×1080 | `e7dd7143d615486aaf3532315d0c58bf911db23d1e58afe9c905a1c32cc85c6b` |

Os cinco arquivos estão sob `renderers/hyperframes/`. A rodada final corrigiu a
oclusão do número/barra, removeu o fallback que provocava busca de Inter e passou em
`check`, `snapshot`, geometria e CRC. Os PNGs antigos foram preservados em
`.workspace/archives/hyperframes-hf004/pre-hf004-1-stills/`. O aceite visual humano
permanece pendente.

## 6. Evidência de documentação

Nesta consolidação, o agente executou estrutura nativa, motion estático, gate de marca,
hashes de proveniência, hashes/dimensões dos PNGs e comparação dos seis espelhos; todos
retornaram exit code 0. Isso comprova os fatos técnicos listados, não aprovação humana.

Aprovação estética, editorial e comercial: **PENDENTE**. Publicação/agendamento:
**BLOQUEADO**. Regressão ampla do Studio: **VERDE** (75 testes, 0 falhas, 1 skip,
`OK (skipped=1)`). B11 resolvido. Permanecem pendentes a aprovação humana, a decisão
Arial/Arimo e a interação visual do Studio em navegador. O ZIP é aceito somente quando
o relatório externo de verificação estiver `ok=true` para o hash final — condição
atendida: o veredito do ZIP final está `ok=true` (seção 3).

## 7. Aditivo HF-004.2 — fechamento da estação (28/11/2026)

Rodada **documental**: nenhum render, nenhuma regravação de mídia e nenhuma suíte longa
foi executada. O que foi conferido nesta estação:

- `git status --short` vazio, branch `codex/hyperframes-creative-hf004`, HEAD local e remoto
  `296c130…`, `git merge-base` com `codex/hyperframes-core-migration` = `75f8ca9`, seis
  worktrees listadas e intocadas, `main` em `7f1c7ff…` com trabalho não commitado de outra
  linha **preservado**.
- Hashes recomputados com `sha256sum` antes de registrados: ZIP final `8e62383e…a61d`,
  ZIP preliminar `c2f2b508…c362f2`, ZIP da HF-004 `0397cf64…0a01b4c`, Reel reconciliado
  `058c8827…b6fa7dff`, MP4 anterior `925fd444…a563941e`, log da regressão e veredito do ZIP.
- Linhas dos três achados conferidas por leitura de código (somente leitura) em
  `renderers/hyperframes/adapter/hf_adapter.mjs` e `native-project.mjs`, registradas em
  [REVISAO-INDEPENDENTE-PENDENCIAS.md](REVISAO-INDEPENDENTE-PENDENCIAS.md). **Nenhum achado
  foi reproduzido, corrigido ou validado por teste.**
- Inventário dos artefatos locais e recomendação de transferência na seção J de
  [../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md](../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md).

Os dois commits documentais desta rodada (`c20fdae`, `c1bcc54`) foram enviados por push
normal para `codex/hyperframes-creative-hf004`; o HEAD local e remoto de fechamento passou
a ser `c1bcc543b1bc90a36388dad13eed1da1b8c7c83d`, com árvore limpa e zero commits não
publicados. A base técnica da campanha v4 permanece `296c130`.

Isto prova o estado documental desta estação, não qualidade visual nem autorização comercial.
## HF-005 — evidências de hardening (28/11/2026)

| Evidência | Caminho | O que prova |
|---|---|---|
| Reprodução RIP-01 | `.workspace/logs/hf005/rip01-repro.log` | checagem lexical e `realpath` não nativo aceitam junction; helper novo reprova; cópia cria arquivo fora da raiz lógica |
| Guarda ponta a ponta | `.workspace/logs/hf005/rip01-adapter-guard.log` | adaptador emite `PATH_ESCAPE` (exit 3) para `workdir`/`out` via junction e aceita caminho interno |
| Validação nativa | `.workspace/logs/hf005/native-project-validation.log` | projeto canônico com 23 arquivos, 24 s, hash histórico `db2ffe0a…d1c4` após normalização de EOL |
| Suíte de segurança | `renderers/hyperframes/tests/security.test.mjs` | 15 testes: RIP-01 (7), RIP-03 (6), ACH-01 (2); 0 falhas |
| Bloqueio de ambiente | seção 4 do relatório | `spawn EPERM` para runner/Chromium; sem MP4/PNG novo; push sem credencial |

### HF-005.1 — continuação (28/11/2026)

| Evidência | Caminho/registro | O que prova |
|---|---|---|
| Regressão `--fast` | `.workspace/logs/hf005/regression-fast-2.log` | 433 testes, 0 falhas de asserção, 226 erros ambientais de `tempfile`/chmod, 1 skip, exit 1 |
| Suíte do tenant | `.workspace/logs/hf005/tenant-suite.log` | 10/10, exit 0, após corrigir `uniqueItems` |
| Segurança | `.workspace/logs/hf005/security-rerun.log` | 15/15, 0 falhas, 0 skips |
| Push (fase bloqueada) | diagnóstico no relatório §15.2 | TLS OpenSSL OK; credencial recusada com HTTP 401; helper bloqueado por pipe nomeado |
| Push (desfecho) | `.workspace/logs/hf005/push-hf005-2.log` | exit 0; branch remota criada; tracking configurado; sem force push |
| Licenças | relatório §15.5 | GSAP “No Charge” e HyperFrames Apache-2.0 verificadas em fontes oficiais |
| Render real (check) | `.workspace/logs/hf005/hf-check-escalated.log` | 0 erros de layout/motion, 42/42 contrastes AA, aviso esperado `film_silent` |
| Render real (MP4) | `.workspace/logs/hf005/hf-render-hf0051.log`; MP4 em `.workspace/tmp/hf005/output/reel-v4-hf0051.mp4` | H.264, 1080×1920, 30 fps, 24 s, 1 faixa de vídeo e 0 de áudio; hash nativo inalterado |
| Revisão visual | `.workspace/tmp/hf005/review/still-*.png` / `mid-*.png` | cenas 1–3 e endcard legíveis; **P1** na cena 4 (mockup cortado à esquerda); **P2** no sublinhado da cena 1 |

O MP4 `reel-v4-hf0051.mp4` é evidência técnica da HF-005.1 e permanece em `.workspace/`
(não versionado). O MP4 reconciliado e o ZIP `8e62383e…` continuam sendo artefatos
históricos da HF-004.1, não resultados desta rodada.

## 8. HF-005.3 — evidência de hardening residual (29/11/2026)

| Evidência | Caminho | O que prova |
|---|---|---|
| Testes da guarda | `.workspace/logs/hf005/hf0053-network-guard.log` | 5 testes, 5 pass, 0 fail; exit 0 |
| Laboratório A/B real | `.workspace/logs/hf005/hf0053-loopback-lab.log` | A/IPv4/IPv6/redirect/iframe/WS; B com `bHitCount: 0`; C e D sem conteúdo A/B |
| `check` nativo do adaptador | `.workspace/logs/hf005/hf0053-adapter-check-final.log` | `ok=true`, hash `cc36aeab…c9c3`, 23 arquivos, sem render |
| `check` do projeto gerado com B | `.workspace/logs/hf005/hf0053-adapter-b-check/check.json` | página A carregada; B negado; exit 1 apenas pelos probes 403 |
| Wrapper `hf.sh` | execução `--version` | `0.9.103`, exit 0, com preload da guarda |
| Suíte do Studio com FFmpeg | `.workspace/logs/hf005/hf0053-video-studio-final.log` | 54 testes, 1 falha, 1 skip; falha de Chrome `2147483651` no ciclo completo |
| Render isolado do projeto gerado | `.workspace/logs/hf005/hf0053-generated-render-guard.log` e `…-noguard.log` | falha idêntica **com e sem** guarda; não atribuível à rede |
| Autenticação de CI | `.workspace/logs/hf005/hf0053-ci-auth.log` | `gh` ausente, sem tokens, sem senha; dispatch bloqueado |
| Push normal | `.workspace/logs/hf005/hf0053-push.log` | exit 128, `SEC_E_NO_CREDENTIALS`; branch local à frente da origin, sem force |
| Regressão completa | `.workspace/logs/hf005/hf0053-suite-full2.log` | **486 testes, 0 falhas, 0 erros, 0 skips**, 486/486 em 396,352 s, exit 0 |

O laboratório e o `check` do adaptador foram executados em Chromium real. O teste do
Studio falhou no Chrome antes de capturar o primeiro frame; a falha foi reproduzida sem a
guarda, então **não** foi registrada como regressão da guarda. A aprovação visual,
editorial e comercial continua **NÃO EXECUTADA**.

**Atualização HF-005.4:** a falha do Studio foi diagnosticada como aborto do
`chrome-headless-shell` 158 com sandbox e **resolvida** pela preferência pelo Chrome
completo do sistema; as evidências da correção estão na §9.

## 9. HF-005.4 — evidência do desbloqueio (29/11/2026)

| Evidência | Caminho | O que prova |
|---|---|---|
| Matriz de inicialização do Chrome | `.workspace/logs/hf005/shell-matrix/`; `.workspace/logs/hf005/hf0054-shell-exact.log` | 18 variantes; shell 158.0.8127.88 só inicia com `--no-sandbox`; Chrome completo 158.0.8127.89 inicia com sandbox |
| Exportação única com Chrome do sistema | `.workspace/logs/hf005/hf0054-single-studio-system.log` | `status=completed`, exit 0, sem `--no-sandbox` |
| Exportação única com detecção automática | `.workspace/logs/hf005/hf0054-single-studio-auto.log` | `status=completed`, exit 0, exercitando o `env.sh` |
| Teste de ciclo do Studio | `.workspace/logs/hf005/hf0054-studio-fixed.log` | 1 teste, `OK`, 150,252 s; antes era `failed` |
| Guarda reforçada | `.workspace/logs/hf005/hf0054-network-guard-strengthened.log` | 5 testes, 5 pass, 0 fail; registro, isolamento, exposição e teardown |
| Laboratório A/B real | `.workspace/logs/hf005/hf0054-loopback-lab.log` | B com `bHitCount: 0`; redirect/iframe/WS/beacon/import bloqueados |
| Regressão completa | `.workspace/logs/hf005/hf0054-suite-full.log` | 486 testes, 0 falhas, 0 erros, 0 skips, 486/486 em 398,024 s, exit 0 |
| Hashes preservados | verificação do agente | MP4 `0f006ef5…f9b0a6`; ZIP `8e11253f…bcd3`; composição `cc36aeab…c9c3`, 23 arquivos |
| CI | não há run | workflow só `workflow_dispatch`, ausente da branch padrão; sem `gh`/token/PR; Windows/Ubuntu não executados |
| Push | `git log -1` / `git status --short --branch` | push normal, sem force; HEAD local = origin |

Os hashes e tamanhos foram recomputados nesta rodada; os artefatos não foram regravados. A
correção não desativou o sandbox nem alterou o runtime HyperFrames. A aprovação visual,
editorial e comercial continua **PENDENTE**.

## 10. HF-005.5 — evidência de CI readiness (29/11/2026)

| Evidência | Caminho | O que prova |
|---|---|---|
| Guarda de rede | `.workspace/logs/hf005/hf0055-network-guard.log` | 5 testes, 5 pass, 0 fail, exit 0; a matriz dedicada continua fora do workflow |
| Chrome com sandbox | `.workspace/logs/hf005/hf0055-chrome-sandbox.log` | Google Chrome 158.0.8127.89, headless, `--dump-dom`, exit 0, sem `--no-sandbox` |
| Wrapper oficial | `.workspace/logs/hf005/hf0055-hf-wrapper.log` | `hf.sh --version` = 0.9.103, exit 0 |
| Precedência de ambiente | `.workspace/logs/hf005/hf0055-env-precedence.log` | autodetecção Windows; `HYPERFRAMES_BROWSER_PATH` explícito prevalece; ramo Linux simulado deixa a variável UNSET |
| Estado Git | `git status --short --branch`; `git rev-parse` | HEAD local = origin; árvore limpa; `main` ancestral; 69 commits à frente |
| Workflow | leitura do YAML | só `workflow_dispatch`; ausente de `origin/main`; sem timeout, sem passo dedicado da guarda, sem `pull_request` |
| Linux | `wsl.exe --status`; `docker`/`podman` | WSL não instalado; sem distro/container; **nenhuma execução Linux** |
| Baseline Python | `.workspace/logs/hf005/hf0054-suite-full.log` | 486/486, 0 falhas, 0 erros, 0 skips, 398,024 s; evidência preservada, não reexecutada |
| Hashes | verificação do agente | MP4 `0f006ef5…f9b0a6` (5.286.851 bytes); ZIP `8e11253f…bcd3` (5.753.733 bytes); composição `cc36aeab…c9c3`, 23 arquivos |
| CI | não há run | sem `gh`, token ou PR; workflow na branch, não na padrão; Windows/Ubuntu **NÃO EXECUTADOS** |
| Cache | auditoria de `%USERPROFILE%\.cache` | 324.418.224 + 750.651.223 bytes; nenhuma escrita nova; B29 bloqueado |
| Push HF-005.5 | `.workspace/logs/hf005/hf0055-push.log` | push normal em etapas, `PUSH_EXIT=0`, sem force; HEAD local = origin |

Os logs `hf0055-*` são locais e não versionados. A inspeção do YAML não substitui o parser
do GitHub Actions nem a execução real. A aprovação visual, editorial e comercial continua
**PENDENTE** e a integração **NÃO CONCLUÍDA**.

## 11. HF-005.9 — evidências de estabilização e pilha (30/11/2026)

| Evidência | Caminho | O que prova / limite |
|---|---|---|
| Run causal | `.workspace/logs/hf005/run-46344488611.json` e `run-46344488611-failed.log` | SHA `8b3557d8`, falha no passo 27 por `IndentationError`; log bruto preservado |
| Gate/diagnóstico | `.workspace/logs/hf005/hf005-diagnostic-focused.log` | 51 testes, 50 aprovados, 1 skip de symlink Windows |
| Testes causais | `.workspace/logs/hf005/hf005-five-causal.log` | 9 testes, 8 aprovados, 1 skip |
| Biblioteca de mídia | `.workspace/logs/hf005/pr36-media-library-final.log` | Prova HTTP completa; ZIP SHA-256 `745c4a96…564fd` |
| Biblioteca no HEAD mesclado | `.workspace/logs/hf005/pr38-merged-media-library-3.log` | Exit 0 após correção de `cwd=ROOT`; ZIP SHA-256 `3d87baee…7128e` |
| Multiformato | `.workspace/logs/hf005/pr36-multi-format-final.log` | Horizontal, vertical, carrossel 4:5, Motion, ZIP e reinício; ZIP SHA-256 `e022e658…ef91b1` |
| Multiformato no HEAD mesclado | `.workspace/logs/hf005/pr38-merged-multi-format.log` | Exit 0; ZIP SHA-256 `00f04808…2c3a4`; vídeos sem áudio |
| Regressão fast | `.workspace/logs/hf005/hf0059-final-fast.json` | 494 testes, 493 aprovados, 1 skip, zero falhas/erros, exit 0 (pré-merge) |
| Regressão fast mesclada | `.workspace/logs/hf005/hf0059-final-merged-fast.json` | HEAD `fa6413b`: 494 testes, 493 aprovados, 1 skip, exit 0 em 385,355 s |
| Regressão render (1ª tentativa) | `.workspace/logs/hf005/hf0059-final-render.*` | **Sem veredito**: interrompida pelo timeout de 1.800.000 ms; JSON/stderr vazios e exit ausente |
| Regressão render (2ª tentativa) | `.workspace/logs/hf005/hf0059-final-render-2.json` | HEAD `5929b27`: 365 testes, 364 aprovados, 1 skip, zero falhas/erros, exit 0 em 2948,205 s |
| Sete provas HTTP legadas | `.workspace/logs/hf005/legacy-proofs-final.json` e `pr38-final-legacy-proofs.json` | Bases #36/#37 verdes; HEAD mesclado `fa6413b` da #38: 7/7, exit 0 |
| Falha CI Windows anterior | `.workspace/logs/hf005/pr38-old-render-failure-summary.json` e `run-46410687632-job-141820504538-failed.log` | SHA `5929b27`: `AssertionError` de cor na prova de cortes; CI FFmpeg 6.1 × local 9.1; causa de pixel não reproduzida localmente |
| Responsividade | `.workspace/logs/hf005/ui-responsive/navigation-after.json` e `after-*.png` | 9 páginas × 6 larguras, zero overflow/erros; inspeção visual do agente |
| H.264 sintético | `.workspace/logs/hf005/h264-proof{,-2}-render.*` e `*-diag.log` | Duas falhas idênticas do Chromium; não prova H.264 nem gera MP4 final |
| Auditoria estrita | `.workspace/logs/hf005/hf005-release-audit.json` | `ok=false`: 8 mídias órfãs preexistentes e 84 avisos; nada excluído |
| Permissões GitHub | `.workspace/logs/hf005/github-actions-permissions.json`, `github-actions-workflow-permissions.json`, `github-main-branch-protection.json`, `github-rulesets.json` | Actions habilitadas; permissão padrão de workflow em leitura; `main` sem proteção/rulesets |
| Metadados das PRs | `.workspace/logs/hf005/pr{36,37,38}-check-runs-current.json` e `*-merged*.json` | Draft, SHAs e runs observados; snapshot temporal, não veredito final |
| Push e corpo da #38 | `.workspace/logs/hf005/pr38-final-push.log` e `pr38-meta-final.json` | Push normal `5929b27..950da95`, exit 0; PR Draft, base #37, corpo atualizado via REST |
| CI dos SHAs finais | `.workspace/logs/hf005/pr{36,37,38}-check-runs-completed.json` | #36 `fc6e707` 10/10, #37 `4255504` 6/6, #38 `950da95` 8/8 completed/success, incluindo render real Windows/Ubuntu (30/11/2026) |
| Relatório canônico | `docs/hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md` | Consolida A–K e limites; versionado nesta branch |

Caminhos `.workspace/` são locais e não sincronizam. Saídas automáticas do harness em
diretórios temporários do perfil do usuário (`.qoder/tmp/.../tool-outputs/` e
`%LOCALAPPDATA%/Temp/qoder-cli/...`) são exceções declaradas; não são evidência versionada
nem autorização de armazenamento externo.

# Plano de Testes — HF-004

**Data:** 28/11/2026. **Escopo:** Reel v4, Studio/fila e entregáveis estáticos.
**Regra:** `PENDENTE` significa não executado ou não concluído. Exit code só é registrado
quando observado na execução do agente ou explicitamente presente em log concreto.

## 1. Matriz executada

| ID | Teste / critério | Resultado | Exit code | Evidência |
|---|---|---|---|---|
| T01 | Estrutura nativa: 1080×1920, 24 s, cinco beats, sidecars e narração | **PASSOU** | 0, execução do agente | `python-native-skip-render.json`; saída de `prepareNativeProject()` |
| T02 | Hash nativo determinístico, 23 arquivos, `.hyperframes/` excluído | **PASSOU** | 0, execução do agente | `db2ffe0a…d1c4`; inventário nativo |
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

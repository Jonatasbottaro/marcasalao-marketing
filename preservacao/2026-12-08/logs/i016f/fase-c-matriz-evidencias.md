# I-016F — Fase C: matriz consolidada de evidências (I-015 / I-016)

- Data da consolidação: 2026-12-05
- Base do trabalho: origin/main `f8f12093a49cd02a463b8c8500ceb77bb446ed74` (merge PR #55)
- Worktree desta missão: `<RAIZ>/.workspace/worktrees/i016f` (branch `docs/i016f-fechamento-homologacao`)
- Método: releitura integral dos relatórios originais + reverificação independente dos artefatos
  (hashes sha256 recomputados, `ffprobe` reexecutado, relatórios de check/Status relidos) nesta sessão.
  Nada foi re-renderizado; renders longos já comprovados não foram repetidos (instrução da missão).
- Legenda de natureza: **execução** = verificado/reexecutado nesta missão ou na D2 (04–05/12);
  **histórico** = resultado registrado em sessão anterior, não reexecutado;
  **aprovação humana** = decisão do titular, não produzida por teste técnico.

## Matriz |Etapa|Evidência|Resultado|Limitação|

| Etapa | Evidência | Resultado | Limitação |
| --- | --- | --- | --- |
| Ambiente | Setup I-015 §14.2 (`.workspace/logs/i015/RELATORIO-I-015-HOMOLOGACAO-OPERACIONAL.md`); `npm ci` com `PUPPETEER_SKIP_DOWNLOAD=1` e cache em `.workspace/tmp/i016f/npm-cache` repetido na worktree i016f nesta missão (execução) | Node v24.x + Git Bash funcional; instalação reprodutível dentro de `<RAIZ>`; caches confinados a `.workspace/` | Ambiente homologado é Windows 11 interativo desta estação; outras estações exigem revalidação pelo runbook |
| Bash | PR #55 (merge `f8f12093`, 05/12 02:05Z): bash portátil em `.workspace/tools/gitbash` (bash.exe 5.2.37 MINGW64); correção D4 em `tools/render_hyperframes.py` (`_resolve_bash`/`bash_check`); `BashResolutionTest` (execução: 11 testes do módulo, 10 OK + 1 skip habitual de symlink) | D1 reavaliado: bash existe e é resolvível; sem bash, erro claro em vez de `FileNotFoundError` opaco | Bash portátil vive em `.workspace/` (local, não versionado); cada estação precisa do seu |
| Runtime HyperFrames | `renderers/hyperframes/package.json` + `node_modules/hyperframes/package.json` nas worktrees i015 e i016f (execução) | Versão 0.9.103 pinada e instalada; `renderer_version()` refletida no manifesto | Runtime não versionado; `npm ci` necessário por estação |
| Composição | Projeto `demo-marca-salao`, perfil `instagram-reels-video`, 3 cenas / 14 s / 1080×1920; roteiro e narração em `.workspace/studio/works/demo-marca-salao/` (execução: artefatos relidos) | Composição de demonstração válida, coerente com o manifesto (`packageId execution-v1-35152ea5…`) | Composição de demonstração técnica; não é peça de campanha aprovada |
| Lint | Check `90202ea9-66ca-49d3-a55b-49dc11e216ea.json` (`.workspace/logs/i016d2/checks/`, execução D2): `lint.ok=true`; histórico: `node --check`/`git diff --check` em `cb1f97f` | Sem erros de lint na composição entregue | Check cobre a composição demo; não é lint global do repositório |
| Layout | Mesmo check `90202ea9`: `layout.ok=true` (execução D2); histórico N-003 CP-04 | Sem sobreposição/overflow detectado no perfil reels | Validação automática; revisão visual humana da peça continua pendente de aprovação comercial |
| Contraste | Mesmo check `90202ea9`: `contrast.ok=true` (execução D2); histórico N-003 CP-04 | Contraste dentro dos guardrails da marca na composição demo | Idem: gate técnico, não aprovação de campanha |
| Chrome | D2: probes com stderr oficial (`probe-A-stderr.log`, `probe-hf-stderr.log`), 6 dumps Crashpad preservados em `.workspace/logs/i016d2/crashdumps/`; check `90202ea9` com `browserSkipped=false`; render da tentativa 5 com sandbox ativo (execução) | **Comprovado**: Chrome inicia e renderiza em sessão de desktop interativa, sandbox habilitado. **Fortemente indicado**: o contexto de execução do processo do servidor influencia a falha (exit 2147483651 = 0x80000003 STATUS_BREAKPOINT nas tentativas anteriores). **Não comprovado**: o mecanismo exato da falha em contexto não interativo | Contextos não interativos (serviço/sessão sem desktop) NÃO homologados; sandbox nunca deve ser desativado como contorno |
| Render real | Job `e9dbea10e478` (tentativa 5, D2): concluído em ~40 s (`studio-render-5.log`, `export-status-5.json` — execução); histórico CI: runs `47380373890` / `47407260555` (I-016, `cb1f97f`) | Render real ponta a ponta produz MP4 válido localmente e em CI | ~40 s é a composição demo de 14 s; peças maiores não medidas nesta homologação |
| VIDEO CLEAN | `ffprobe` reexecutado nesta missão (05/12) sobre o MP4 entregue: h264, 1080×1920, 30/1 fps, yuv420p, 14.000000 s, **1 faixa de vídeo / 0 de áudio**; manifesto `captionsMode: clean` (execução) | Política MKT-VIDEO-002 cumprida: sem áudio, sem legendas queimadas | Sem SRT por padrão no modo clean (decisão MKT-VIDEO-002 de 26/11); narração entregue como TXT separado |
| Narração | TXT de narração (408 bytes) recomputado nesta missão: sha256 `ff7fc2d654427e37319281e095c9dc1da3c71f49784505d3ca84e6773a8e8f0d` — confere com o registro D2; 3 cenas [0–4 s] abertura / [4–10 s] demonstração / [10–14 s] fecho, pt-BR (execução) | Texto pronto para ferramenta externa de áudio, organizado por cenas e tempos | Áudio não gerado (política do projeto); geração é etapa externa do titular |
| Manifesto | `delivery-manifest.json` lido integralmente nesta missão: schemaVersion 1, adapter hyperframes 0.9.103, `packageId execution-v1-35152ea5a848c7e686c0b47ba080c8681fce9d53c84a47948c18f3c77a28ce7a`, comando de render registrado (execução) | Manifesto íntegro e coerente com artefatos e check | Manifesto descreve a entrega demo; não substitui aprovação comercial |
| Video Studio | `export-status-5.json`: `ok=true`, `status=completed`, `overallStatus=completed`, requestId `demo-marca-salao-video` (execução D2); `export-status-final.json`: job anterior `dc5da5a0fa29` falhou (registro histórico da D2) | Cadeia Studio → adaptador → HyperFrames → entrega fecha em `completed` | Falha anterior documentada como parte do diagnóstico Chrome; não é defeito aberto do Studio |
| Entrega | MP4 437.908 bytes, sha256 recomputado nesta missão `52806609b3870375a577a16c37b18097a40a9b0fb697bd8599149469331a5090` — confere; diretório `.workspace/studio/works/demo-marca-salao/deliveries/video/instagram-reels-video/` (execução) | Artefatos íntegros, hashes batem com registros D2/manifesto | **Demonstração técnica, NÃO campanha comercialmente aprovada**; artefatos vivem em `.workspace/` (local por desenho) |

## Reconciliação das contagens de teste (444 / 447 / 459)

Logs brutos relidos em `.workspace/logs/i015/` nesta missão (execução):

| Log | Casos | OK | Skip | Duração | Contexto |
| --- | --- | --- | --- | --- | --- |
| `baseline-smoke.log` | 444 | 443 | 1 | 124,873 s | Baseline pré-correções I-015 |
| `pos-fix-smoke.log` (UTF-16) | 447 | 446 | 1 | 138,736 s | Pós-correções C1–C3 da I-015 |
| `pos-fix-p3-smoke.log` | 458 | 457 | 1 | — | Pós-P3 (I-016), intermediário |
| `pos-fix-p3-smoke-2.log` | 459 | 458 | 1 | 125,339 s | Pós-P3, reexecução |
| `pos-fix-p3-smoke-final.log` | 459 | 458 | 1 | 125,692 s | Final I-016 em `cb1f97f` — confere com ESTADO-ATUAL |

Conclusão: **não há contradição** — as contagens referem-se a SHAs e momentos diferentes
(adição de casos de teste pelas correções D2/D3/D4). O skip único é o teste de symlink
sem privilégio no Windows, habitual e documentado.

Nota: os contratos de `tools/run_tests.py` pinam contagem de MÓDULOS (fast/smoke), não de
casos; o teste novo desta missão (`EnvShNativeTempTest`, +1 caso em módulo já existente na
faixa fast) não altera contratos. Ver `fase-b-env-sh.md` e
`test-render-hyperframes-i016f.log` (11 casos: 10 OK + 1 skip).

## Portabilidade das evidências

Todas as evidências citadas vivem em `<RAIZ>/.workspace/` (logs, checks, dumps, artefatos
de Studio) — **locais por desenho, não sincronizam entre estações**. O que precisa existir
em outras máquinas é a documentação versionada (relatório final + runbook, Fase E), que
resume resultados e procedimentos sem depender dos binários locais. Dumps Crashpad,
patch temporário da I-015 e logs i016d1/i016d2 permanecem preservados nesta estação
(proibição expressa da missão).
# HF-005.9 — Relatório de diagnóstico, regressão ampliada e preparação das PRs

**Data:** 30/11/2026. **Natureza:** consolidação técnica da operação noturna.
**Estado:** testes locais causais concluídos; regressão render interrompida por timeout e CI dos SHAs finais ainda em validação.

Este relatório distingue evidência local de execução remota. Teste local aprovado não
significa CI aprovado; CI de um SHA anterior não qualifica o HEAD atual. As PRs #36, #37
e #38 permanecem **Draft**. Nenhuma foi mesclada na `main`, publicada ou implantada.

## A — Resumo executivo

O run `46344488611` foi confirmado como `completed/failure`, no SHA
`8b3557d87d2151690cddef16fc6d15a7a1c1eb65`. A falha ocorreu no passo 27, “Prova de
Revisao editorial e pacote ZIP de entrega (Studio HTTP em 127.0.0.1)”, tanto no Windows
quanto no Ubuntu: `IndentationError: unindent does not match any outer indentation level`.
Os passos 28–37 foram pulados após essa falha.

As correções foram consolidadadas sem remover testes nem enfraquecer contratos:

- **PR #36:** renderer FFmpeg explícito nas fixtures multiformato e de mídia; FFprobe
  canônico com fallback para caminho Windows sem prefixo estendido. Provas HTTP locais
  completas passaram. SHA publicado: `111211573134c389d895649f052b328672462a3c`.
- **PR #37:** implementação de `uniqueItems` no validador de schema, fixtures de render
  portáteis e isolamento do teste de persistência em relação ao runtime HyperFrames;
  base #36 incorporada por merge normal. SHA publicado:
  `7f25069710c3a070b98685ac04d51f2813e8544c`.
- **PR #38:** gate JSON estrito, checkpoints de diagnóstico confinados, fixtures FFmpeg/
  VIDEO CLEAN explícitas, correção de revisão/fingerprints, detector de enquadramento e
  responsividade do Studio. Commit de consolidação:
  `f3aaa64e2b5067d9c24c48b8640f3b18e4a8c5c1`; UI: `ba146b8`; documentação: `754932c`;
  merge com o HEAD final da #37: `01ba948`.
- **Regressão fast:** 494 testes, 493 aprovados, 1 skip, zero falhas e zero erros; exit 0.
- **Responsividade:** nove páginas do Studio verificadas em 320, 360, 390, 414, 768 e
  1440 px, sem overflow documental e sem erros de console/página. Capturas críticas
  inspecionadas visualmente pelo agente.
- **Bloqueios preservados:** a prova H.264 sintética falhou duas vezes no Chromium antes
  da renderização; a auditoria estrita de mídia continua reprovada por oito mídias órfãs
  preexistentes; a regressão render completa foi interrompida pelo limite de 30 minutos do
  runner local, sem JSON, stderr ou exit code final.

**Conclusão:** a operação está **PARCIALMENTE CONCLUÍDA — TESTADA LOCALMENTE —
BLOQUEADA EM ITENS ESPECÍFICOS**. Não está autorizada a declará-la pronta para integração
até que a regressão render termine e todos os checks obrigatórios dos SHAs finais passem.

## B — Git e ancestralidade

Raiz usada: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
Trabalho técnico isolado em `.workspace/worktrees/hf001`, `hf004` e `hf005`.
O checkout principal foi preservado, com HEAD `7f1c7ffd9d197e380c6a77a239a1a234d18bda57`.

| PR | Branch | Base | HEAD local publicado/observado | Draft |
|---|---|---|---|---|
| #36 | `codex/hyperframes-core-migration` | `main` | `111211573134c389d895649f052b328672462a3c` | Sim |
| #37 | `codex/hyperframes-creative-hf004` | #36 | `7f25069710c3a070b98685ac04d51f2813e8544c` | Sim |
| #38 | `codex/hyperframes-hardening-hf005` | #37 | base mesclada `01ba948…`; fechamento local após esta tabela; remoto antigo `2c062b26…` | Sim |

A cadeia `main → #36 → #37 → #38` está ancestralmente correta após a reconciliação final.
O merge `01ba948` incorporou `7f25069` à #38 por merge normal, sem rebase ou force.

Contagens observadas antes do merge final: 50 commits em `main..#36`, 21 em `#36..#37` e
63 em `#37..HEAD`; incluem merges/divergência e não representam commits únicos de feature.
Escopo dos diffs: 414 arquivos na #36, 148 na #37 e 59 na #38, incluindo documentação,
testes e reconciliações.

Nenhum merge na `main`, rebase, force push, reset destrutivo, exclusão de branch/worktree,
deploy ou publicação foi executado. As três alterações editoriais preexistentes da HF-004
foram preservadas: `04-legendas/calendario-editorial.json`,
`05-review-portal/index.html` e `05-review-portal/portal-data.json`.

## C — HF-005.9 e run `46344488611`

### C.1 — Instrumentação revisada

- `tools/run_tests.py` expõe `results[].failureNames`; `tools/release_check.py` consome
  esse campo em vez de adivinhar a falha pela cauda do array de módulos.
- O gate exige processo com exit 0 **e** objeto JSON válido contendo `ok is True`.
  Exit 0 com JSON ausente, inválido ou `ok` não booleano reprova.
- `HF005_DIAG` aceita somente caminho absoluto de arquivo dentro de `<raiz>/.workspace`,
  resolvendo links antes da escrita; o adaptador valida o caminho antes de operar.
- Checkpoints registram entrada, validação de argumentos, spawn, retorno e veredito, sem
  duplicar stdout/stderr do adaptador nem gravar paths sensíveis no log.
- O diagnóstico é opcional e nunca mascarou uma falha de render.

### C.2 — C1, C2 e C3

| Item | Causa/correção | Estado |
|---|---|---|
| C1 — adaptador sem veredito | Catch de topo, checkpoints gated e gate JSON estrito; testes de caminho seguro, symlink e rejeição antes do spawn | **CONCLUÍDO E TESTADO LOCALMENTE**; paridade Windows/Ubuntu depende do CI |
| C2 — revisão/fingerprint divergentes | Alinhamento do artefato hasheado no export e no review; fixtures fixam FFmpeg/VIDEO CLEAN quando não exercitam HyperFrames | **CORRIGIDO**; regressão fast local passou |
| C3 — enquadramento por pixels | Detector ajustado ao resultado esperado da cena; cobertura mantida | **CORRIGIDO**; regressão fast local passou |
| Revisão/ZIP do run 46344488611 | `IndentationError` causado pela edição da fixture de prova | **CORRIGIDO**; prova HTTP local completa passou |

Resultados focados: 51 testes de diagnóstico/runner, 50 aprovados e 1 skip de symlink por
privilégio Windows; nove testes causais, oito aprovados e o mesmo skip. Nenhum teste foi
desativado. A regressão render completa foi interrompida após 1.800.000 ms pelo runner;
JSON e stderr terminaram vazios e o arquivo de exit não foi produzido. O timeout não
constitui falha de produto nem aprovação.

### C.3 — Evidências locais

- `.workspace/logs/hf005/hf0059-final-fast.json`: 494/493/0/0/1, exit 0.
- `.workspace/logs/hf005/hf005-diagnostic-focused.log`: 51 testes, `OK (skipped=1)`.
- `.workspace/logs/hf005/hf005-five-causal.log`: 9 testes, `OK (skipped=1)`.
- `.workspace/logs/hf005/pr36-media-library-final.log`: prova HTTP completa aprovada.
- `.workspace/logs/hf005/pr36-multi-format-final.log`: vídeo horizontal/vertical,
  carrossel 4:5, Motion vertical, ZIP e reinício aprovados.
- `.workspace/logs/hf005/pr38-merged-media-library-3.log`: prova completa revalidada no
  HEAD mesclado, exit 0; ZIP de 85.644 bytes, SHA-256
  `3d87baeeb77fddea05bc81f5718c4a2868672e620e2af174b59c82eeaab7128e`.
- `.workspace/logs/hf005/pr38-merged-multi-format.log`: prova completa revalidada no HEAD
  mesclado, exit 0; ZIP de 311.976 bytes, SHA-256
  `00f0480857ba403be20dd66489913e9a142ba07d1332c2ccedda0026fbb2c3a4`.

## D — PR #36

SHA final observado: `111211573134c389d895649f052b328672462a3c`; Draft e `MERGEABLE`.

Correções:

1. Revisão/ZIP: trabalho fixado em FFmpeg para não herdar HyperFrames.
2. Biblioteca de mídia: FFmpeg explícito na prova HTTP.
3. Multiformato: FFmpeg explícito, pois a prova verifica artefatos desse renderer.
4. FFprobe: `build_video.probe_media()` com fallback do caminho estendido Windows para o
   caminho simples, eliminando o `KeyError: 'streams'`.

Provas locais exatas passaram. A biblioteca cobriu importação, âncora, solicitação,
simulador, Gemini sem chave, stale, seleção/aplicação, exportação, manifesto, FFprobe sem
áudio, revisão localizada, mídia compartilhada, arquivo inválido, ZIP e recuperação após
reinício. ZIP: 85.641 bytes, SHA-256
`745c4a963e6bf2d3292f638befb4f03137256444690668c5013cf2245ca564fd`.
A prova multiformato produziu ZIP de 311.967 bytes, SHA-256
`e022e658dfe0989e2e1d069e4acc8426faad34bb8cb95dd6d9aadcbd77ef91b1`,
com Reels 1080×1920, YouTube 1920×1080, ambos H.264/30 fps/sem áudio, e carrossel
1080×1350 com três cards.

CI do SHA final:

- `46404959543` — frontend Astryx — **success**.
- `46404959063` — platform — **success**.
- `46404959056` e `46404949312` — render real — **em andamento** no último snapshot.

**Estado:** correções locais e push concluídos; **PENDENTE DE CI**. Não iniciar run duplicado
para o mesmo SHA.

## E — PR #37

SHA final observado: `7f25069710c3a070b98685ac04d51f2813e8544c`; Draft e `MERGEABLE`.

- `uniqueItems` passou a ser efetivamente validado em Python; allowlist duplicada é
  rejeitada. Dez testes do módulo de contratos passaram após a correção.
- Fixtures que verificam render FFmpeg fixam esse renderer; testes que exercitam
  HyperFrames mantêm o caminho real.
- O teste de persistência de renderer mocka somente disponibilidade do runtime e preserva
  o teste negativo do bloque real.
- A #36 foi incorporada por merge normal; alterações editoriais não relacionadas foram
  preservadas.
- Regressão local da #37 mesclada: 9 testes, 8 aprovados, 1 skip de symlink Windows.

CI do SHA final:

- `46405185052` — frontend Astryx — **success**.
- `46405185132` e `46405173143` — render real — **em andamento** no último snapshot.

**Estado:** correções e reconciliação concluídas; **PENDENTE DE CI**.

## F — PR #38

SHA remoto observado: `2c062b26bcba03086ce8d8ae20ef8472e86df629`; Draft. A base local
mesclada é `01ba948`; o commit de fechamento portátil será registrado no Git e no corpo
da PR após sua criação.

O SHA remoto antigo tinha frontend, HyperFrames e platform verdes
(`46355067874`, `46355067842`, `46355067762`). Dois runs de render real falharam
(`46355067752`, `46355060500`). O run `46344488611` detalhou a falha da prova de revisão/ZIP:
`IndentationError`, não falha de H.264 nem de contrato de áudio.

O HEAD local inclui as correções C1/C2/C3, gate estrito, fixtures portáteis, revisão,
enquadramento, responsividade e whitespace. As provas HTTP foram revalidadas no
HEAD mesclado. A primeira tentativa expôs dependência do diretório de invocação; a
segunda chegou ao reinício e mostrou o mesmo problema no segundo subprocesso. Ambos os
`Popen` das provas de biblioteca e multiformato agora fixam `cwd=ROOT`. As duas provas
passaram por completo, inclusive ZIP, FFprobe sem áudio e recuperação após reinício.

**Estado:** **PARCIALMENTE TESTADO — NÃO PRONTO PARA INTEGRAÇÃO**. A regressão render
completa continua sem veredito após timeout; os checks obrigatórios do SHA de fechamento
da #38 ainda precisam ser observados.

## G — HyperFrames H.264

A prova usa mídia sintética H.264, `libx264`, `yuv420p`, `-an`, com cores contrastantes e
marcador em movimento. Ela não altera a identidade visual da campanha.

Duas tentativas fundamentadas terminaram no mesmo erro do Chromium:

```json
{
  "ok": false,
  "failureCode": "HF_CHECK_FAILED",
  "adapterExitCode": 4,
  "adapterVerdict": {
    "ok": false,
    "failureCode": "HF_CHECK_FAILED",
    "exitCode": 1,
    "detail": "Protocol error (Target.setDiscoverTargets): Target closed"
  }
}
```

Logs: `.workspace/logs/hf005/h264-proof-render.*`,
`h264-proof-diag.log`, `h264-proof2-render.*` e `h264-proof2-diag.log`.

**NÃO EXECUTADO:** geração do MP4 final, FFprobe, duração, frames vermelho→azul e detector
de preto. O bloqueio ocorreu antes da renderização e **não prova incompatibilidade com
H.264**. Conforme a regra de duas tentativas, não foi feita uma terceira tentativa
especulativa. O diagnóstico exige ambiente Chromium estável ou evidência adicional do CI.

## H — Regressão ampliada e responsividade

| Frente | Resultado | Evidência |
|---|---|---|
| Fast final | **PASSOU**: 494 testes, 393.518 s de duração, 493 aprovados, 1 skip, zero falhas/erros | `hf0059-final-fast.json`, exit 0 |
| Render completa | **INTERROMPIDA SEM VEREDITO**: timeout do runner aos 1.800.000 ms | `hf0059-final-render.timeout`; JSON/stderr vazios e exit ausente |
| Biblioteca de mídia HTTP | **PASSOU** | `pr36-media-library-final.log` |
| Multiformato HTTP | **PASSOU** | `pr36-multi-format-final.log` |
| Diagnóstico/runner | **PASSOU COM SKIP** | `hf005-diagnostic-focused.log` |
| Cinco testes causais | **PASSOU COM SKIP** | `hf005-five-causal.log` |
| Rede, filesystem, integridade | **COBERTOS PELAS SUÍTES** | fast/render e testes de segurança; auditoria estrita tem ressalvas de mídia |
| Isolamento, recuperação e fila | **COBERTOS PELAS SUÍTES** | reinício, ZIP, revisão localizada, persistência e concorrência limitada |

### H.1 — Overflow do Studio

A navegação real reprovou inicialmente em Planejamento, Vídeos, Carrosséis e Conexões.
As causas foram confirmadas por medição DOM: labels flex sem `min-width: 0`, selects com
largura intrínseca, radio herdando `min-width: 180px` e cinco tabelas sem scroller.

Correção mínima:

- `tools/studio/style.css`: labels/inputs limitados à largura disponível; checkbox/radio
  com 16 px e quebra de texto; `.table-scroll` com `overflow-x: auto`.
- `tools/studio/index.html`: wrappers em `#profiles-table`, `#media-table`,
  `#c-media-table`, `#conn-table` e `#conn-history-table`; `#works-table` já tinha wrapper.

Revalidação com Playwright real em nove páginas × seis larguras:

- `scrollWidth == innerWidth` em todos os 54 casos; zero overflow documental.
- Zero erros de console/página.
- A 320 px, as tabelas de Vídeos, Carrosséis e Conexões têm viewport de 234 px, conteúdo
  de 640 px e `overflowX: auto`, sem vazar para a página.
- Capturas de Planejamento, Vídeos, Conexões e desktop foram inspecionadas visualmente.

Evidências: `.workspace/logs/hf005/ui-responsive/verify_navigation.py`,
`navigation-after.json` e capturas `after-*.png`. O servidor de validação foi encerrado
pelo limite de tempo da tarefa após a coleta; não permaneceu como serviço.

## I — Segurança, integridade, isolamento e auditoria de supply chain

### I.1 — Segurança

- Nenhum dos seis workflows usa `pull_request_target`.
- `hyperframes-validation.yml`: `pull_request` sem paths e `workflow_dispatch`,
  `contents: read`, concorrência por workflow/ref com cancelamento, timeout de 45 min,
  matriz Ubuntu/Windows.
- `platform-validation.yml`: push/PR com paths e dispatch, `contents: read`, matriz
  Ubuntu/Windows × Node 22/24; sem timeout/concorrência declarados.
- `studio-frontend-ci.yml`: push/PR com paths e dispatch, `contents: read`, matriz
  Ubuntu/Windows; Playwright/Chromium sem versão fixa; sem timeout/concorrência.
- `temporal-pilot-ci.yml`: timeout de 15 min; sem concorrência.
- `local-render-validation.yml`: matriz Ubuntu/Windows; sem timeout/concorrência.
- `video-preview.yml`: push de MP4 e release; não declara `permissions`, timeout ou
  concorrência. A permissão efetiva depende da configuração do repositório e não foi
  verificada.
- Nenhum workflow declara timeout por passo.

### I.2 — Auditoria estrita de mídia

`.workspace/logs/hf005/hf005-release-audit.json`: `ok=false`, `strict=true`, 84 warnings
`MIDIA_AUSENTE` e 8 erros `MIDIA_ORFA`. As oito mídias são preexistentes e foram preservadas:

```text
.workspace/archives/operacao-resultado-23/entrega-piloto/criativo-03-reel/reel-instagram-9x16-sem-audio.mp4
.workspace/archives/operacao-resultado-24/delivery-v2/03-reel/reel-instagram-9x16.mp4
.workspace/archives/operacao-resultado-24/delivery-v2/review/board-carousel.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-11.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-16.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-2.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/frame-6.png
.workspace/archives/operacao-resultado-24/delivery-v2/review/storyboard-reel.png
```

Nenhum arquivo foi removido para obter verde.

### I.3 — Dependências, lockfiles e licenças

- HyperFrames e `@hyperframes/producer` fixados em `0.9.103`; Node `>=22`; lock v3 com
  URLs e integridades SHA-512.
- Studio exige Node `>=22.12.0 <25.0.0`; dependências diretas com versões exatas e lock v3.
- Platform sem dependências de runtime; devDependencies exatas e lock v3.
- Adaptador Python usa stdlib e módulos locais; não há lock Python versionado para
  Studio/adaptador. O único `pyproject.toml` rastreado pertence à skill `video-use`.
- `puppeteer` 25.13.0 e `@astryxdesign/core` possuem scripts de instalação; merecem
  revisão de supply chain, não remoção automática.
- HyperFrames: Apache-2.0. Pacotes diretos do frontend: MIT. Arimo: SIL OFL 1.1 integral.
  GSAP 3.15.0 vendorizado remete aos termos oficiais; não há texto integral separado.
  A licença de `@hyperframes/producer` está ausente no lock, embora o pacote instalado
  contenha Apache-2.0; ausência no lock não é autorização.
- Bundle EGM: Apache-2.0. Não foi localizado `THIRD_PARTY_NOTICES` consolidado.
- Todas as actions usam tags mutáveis (`checkout@v4`, `setup-node@v4`, `setup-python@v5`,
  `upload-artifact@v4`, `setup-ffmpeg@v2`), não SHA de 40 caracteres.
- CI instala Playwright/Chromium sem pin e não declara checksum explícito do Chrome
  headless fixado no workflow.

**Estado:** auditoria **CONCLUÍDA**; pinning, notices, locks Python e permissões efetivas
permanecem **PENDENTES DE DECISÃO/TRABALHO**, sem alteração especulativa nesta rodada.

## J — Integração da pilha

A ordem autorizada é `main ← #36 ← #37 ← #38`. A #36 e a #37 já foram atualizadas por push
normal. A #38 incorporou o HEAD final da #37 por merge normal (`01ba948`) e concluiu as
provas HTTP locais no estado reconciliado.

Critérios para considerar a pilha tecnicamente pronta:

1. Regressão render completa com exit 0 e contagem registrada.
2. Prova H.264 sintética com MP4 e FFprobe, ou bloqueio documentado sem alegação de êxito.
3. Todos os checks obrigatórios verdes no SHA final de cada PR.
4. `git diff origin/main...HEAD --check` limpo no HEAD commitado.
5. Nenhuma alteração de outra sessão perdida; nenhuma worktree externa criada.
6. Aprovação humana em itens editoriais, visuais, comerciais e de licença quando aplicável.

Nenhum desses critérios foi substituído por teste legado FFmpeg. Nenhuma PR foi movida de
Draft, mesclada ou auto-mesclada.

## K — Pendências humanas e bloqueios

| Classificação | Item |
|---|---|
| **PENDENTE DE CI** | Runs de render real dos SHAs `1112115` (#36) e `7f25069` (#37); todos os checks do SHA final da #38 após reconciliação/push |
| **PENDENTE TÉCNICO** | Regressão render completa interrompida por timeout; concluir em janela adequada ou por faixas autorizadas; observar CI do SHA de fechamento da #38 |
| **BLOQUEADO** | Prova H.264 sintética: Chromium fecha em `Target.setDiscoverTargets`; nenhuma terceira tentativa especulativa |
| **BLOQUEADO** | Auditoria estrita de mídia: oito `MIDIA_ORFA` preexistentes; remoção exige decisão do titular |
| **PENDENTE HUMANO** | Aprovação estética, editorial e comercial; decisão Arial/Arimo; aceite das capturas responsivas |
| **PENDENTE HUMANO** | Permissões efetivas de `video-preview.yml`; pinning de actions/Playwright; notices de licença; locks Python; scripts de instalação |
| **NÃO AUTORIZADO** | Merge na `main`, auto-merge, rebase, force push, deploy, publicação/agendamento e alteração de credenciais |

### K.1 — Portabilidade e exceções

Diretórios intencionais criados sob a raiz: `.workspace/logs/hf005/`,
`.workspace/logs/hf005/ui-responsive/`, `.workspace/tmp/hf005/` e subdiretórios de caches,
perfis Chromium e provas H.264 dentro de `.workspace/`. Nenhuma worktree foi criada ou
removida nesta rodada. Ferramentas portáteis usadas: Git Bash, Node 22, GitHub CLI 2.63.2,
FFmpeg/FFprobe 9.1-essentials e Chromium/Playwright 1255.

**Exceções automáticas do harness:** saídas longas de Grep, background e subagentes foram
gravadas em `C:/Users/Usuario/.qoder/tmp/.../tool-outputs/` e
`C:/Users/Usuario/AppData/Local/Temp/qoder-cli/...`; o SDK do navegador interno também
reside fora do checkout. Foram saídas automáticas, não artefatos intencionais do projeto.
A conformidade integral da regra de portabilidade permanece **BLOQUEADA** por essas
exceções, que devem ser declaradas no handoff final.

Temporários descartáveis e o inventário final de Git/worktrees serão registrados no
handoff de fechamento. Evidências locais não sincronizam entre estações; resultados que
precisarem sobreviver à retomada devem ser preservados no diretório versionado adequado
ou transferidos por autorização expressa.

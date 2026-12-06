# R4.2 Fase B — contexto técnico verificado

Registro da recuperação do contexto técnico exigida pela §6 da missão. Caminhos são
relativos a `<RAIZ>` (`git rev-parse --show-toplevel` do checkout principal da estação).
Tudo que aqui consta foi lido na árvore versionada da branch
`feat/r42-presets-comerciais`; nada foi inferido de memória ou de log de outra estação.

## 1. Documentos canônicos lidos

| Caminho | O que forneceu |
| --- | --- |
| `AGENTS.md` | Regra de raiz portátil (`<RAIZ>`), proibição de arquivo fora dela, política de vídeo sem áudio, chamadas por rede, arte quadrada compartilhada, autorização do fluxo Marca Salão até DRAFT, instalação EGM. |
| `docs/README.md` | Índice central; ordem de leitura; "as quatro frentes do projeto (não misturar)"; tabela de fontes canônicas por assunto; o que o índice deliberadamente não cobre; regra de atualizar a fonte canônica na mesma entrega. |
| `docs/contexto/README.md` | Tabela "qual fonte consultar"; restrição de que marca, domínio, tema e regras comerciais pertencem ao projeto consumidor e a implementação compartilhada permanece independente deles; decisões arquiteturais vigentes. |
| `docs/contexto/ESTADO-ATUAL.md` | Base declarada `origin/main` @ `8cfaea8a`; políticas vigentes de `--clean`; fatias reutilizáveis "Estilos visuais reutilizáveis (VisualStyle v1)" e "Modelos reutilizáveis e variações em série" (`tools/studio_templates.py`); `preset_runner`/`factory_cli` congelados; A-15 (`requireSrt`). |
| `docs/contexto/PROXIMOS-PASSOS.md` | Fila vigente (I-016F, I-016, N-003, N-001), itens humanos 10-13, critério para encerrar uma tarefa. |
| `docs/contexto/HANDOFF.md` | Procedimento de retomada e limites ("handoff é contexto, não autorização"). |
| `docs/governanca/CI-E-PRS.md` | Gatilhos reais dos workflows, gates locais, padrão de PR, matriz evento-checks, risco MAX_PATH em nomes de worktree, teto de 120 min com piso 90 travado por teste. |
| `docs/governanca/DOCUMENTACAO.md` | Fontes de verdade por assunto; distinguir confirmado/descrito/histórico/hipótese; proibir caminho absoluto de máquina em documento versionado; `.workspace/` é por estação. |
| `docs/governanca/MAPA-DOCUMENTAL.md` | Cobertura documental e dependências de caminho em código (documentos que não podem ser movidos). |
| `docs/guia-painel-video-studio.md` | Uso diário do Video Studio local; formatos fixos (9:16 1080x1920, 1:1 1080x1080, 4:5 1080x1350); "Vídeo limpo" equivale a `captionsMode: clean`; todo pacote nasce `autoPublish: false`; separação entre `items` (travam) e `advisories` (não travam). |
| `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` | Pins HyperFrames 0.9.103 e `@hyperframes/producer@0.9.103`; Chrome via `HYPERFRAMES_BROWSER_PATH`; sessão interativa obrigatória; proibição de `--no-sandbox` e `HYPERFRAMES_CHROME_SANDBOX=0`; aceite h264 1080x1920 30/1 yuv420p, 1 vídeo / 0 áudio, sha256 batendo com `delivery-manifest.json`. |
| `docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md` | Sem faixa de áudio, sem legenda queimada, sem SRT por padrão; narração TXT obrigatória por cena e tempo em `04-legendas/`; sem `captionBand` em composição nova. |
| `docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md` | HyperFrames é motor principal atrás do adaptador (`renderer.adapter: "hyperframes"`); seleção registrada no manifesto; fallback nunca silencioso; templates históricos intocados. |
| `docs/decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md` | Identidades: Marca Salão (plataforma), Meu Salão (PWA), Studio Bella (fictício); "meu salão" é claim proibido no tenant. |
| `docs/planejamento/R42-MISSAO-presets-comerciais.md` | Contrato da missão (2 268 linhas), §5 a §7 lidos nesta fase. |
| `docs/planejamento/R42-DRIVER.md` | Contrato do driver, fila, trava `RUN.lock`, classes de evidência. |

`docs/contexto/ARQUITETURA.md` **não existe** na árvore. A §6 pede sua leitura "se existente";
a única referência no repositório é `docs/planejamento/R42-MISSAO-presets-comerciais.md:351`,
já condicionada. Registrado como não aplicável, não como falha.

## 2. Artefatos versionados da R4.1 localizados

Pacote editorial (`02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/`):
`comparativo-b-c.md`, `comparativo-b-c-painel.png`, `cta-e-destinos-r41.md`,
`direcao-de-cenas-r41.md`, `exploracao-hyperframes-r41.md`, `fase-l-studio-r41.md`,
`fase-p-correcoes-fabrica.md`, `legenda-facebook-r41-candidato-c.txt`,
`legenda-instagram-r41-candidato-c.txt`, `pedido-r41-candidato-c.video-request.json`,
`qa-audiovisual-r41.md`, `ressalvas-identidade-r41.md`, `roteiro-visual-r41.md`,
`storyboard-r41-candidato-c.md`, `verificacao-visual-r41.md`.

Projeto nativo (`renderers/hyperframes/compositions/marca-salao/r41-candidato-c/`):
`index.html`, `index.motion.json`, `narracao.txt`, `vendor/`, `assets/` (6 PNG +
`provenance.json`) e `compositions/c1-hook..c5-cta` (`.html` + `.motion.json` cada).

Narração canônica: `04-legendas/r41_candidato_c_narracao.txt`.

Contexto herdado do candidato B: `02-reels-shorts/r4-agenda-por-profissional/`
(`campanha-r4.editorial.json`, `direcao-de-cenas.md`, `midias-e-licencas.md`,
`pacote-avaliacao/01..12`, `pacote-avaliacao/09-manifesto.json`).

Fontes de captura: `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v27/fontes/`
(`CAP-02-inapp-semana-scroll.png` 665x605, sha `52424a3d...f44c`;
`CAP-03-v24-filtro.jpg` 1080x1920, sha `455505b4...fc7a`).

## 3. Estrutura verificada do projeto nativo

- `index.html`: composição `r41-candidato-c-main`, `data-duration="25"`, cinco clipes
  contíguos sem sobreposição: c1 0-4 s, c2 4-10 s, c3 10-15 s, c4 15-21 s, c5 21-25 s.
- Cada cena tem `gsap.timeline({ paused: true })`, `tl.seek(0)` e registro em
  `window.__timelines["<id>"]` — seekável, requisito de render determinístico.
- Sidecars `.motion.json`: 6 arquivos (índice + 5 cenas), campos `duration` e
  `assertions` (`appearsBy`, `before`, `staysInFrame`); 12 no índice e 6/5/5/5/4 nas cenas.
  Não há schema JSON versionado para esse sidecar; ele é lido por
  `renderers/hyperframes/adapter/native-project.mjs` e validado heurística e offline por
  `.agents/skills/motion-quality-reviewer/scripts/check-motion.py`.
- `pedido-r41-candidato-c.video-request.json`: `schemaVersion 1`, id
  `r41-candidato-c-motion-comercial`, `locale pt-BR`, três perfis
  (`instagram-reels-video`, `facebook-reels-video`, `youtube-shorts`), seis mídias de
  imagem derivadas, cinco cenas com `durationMs` 4000/6000/5000/6000/4000 (soma 25 000 ms,
  compatível com o `index.html`). A cena 5 reutiliza `r41-m2-agenda` sob o card de marca.
- `assets/provenance.json`: `sources` (2 capturas com sha256 e dimensões), `derived`
  (6 arquivos com região de origem, escala e sha256), `fixes`, `editorialSpec` apontando
  para `02-reels-shorts/r4-agenda-por-profissional/campanha-r4.editorial.json`.
- Allowlist: `tenants/marca-salao/guardrails.json:72-77` guarda 5 hashes; o do candidato C
  é `5496f905ff6f03ff070732164fbc1bfe3aa3ce06a9733554990ef204fee924d9`, pino também em
  `tools/tests/test_tenant_contracts.py:174-184`. O hash normaliza CRLF para LF em
  `.html/.css/.json/.txt/.md/.svg/.xml/.webmanifest`, o que liga o projeto ao `.gitattributes`.
- `.gitattributes`: linhas `text eol=lf` para `02-reels-shorts/**/*.json`,
  `*_narracao.txt`, `tenants/**/*.json` etc.; os commits `dad2141`, `920e6ee` e `b92c6e1`
  estabilizaram bytes do vendor JS e do projeto nativo para o hash ser igual entre estações.

## 4. Significado canônico de F-P1, F-P2 e F-P3

Fonte canônica (checklist original da R4):
`02-reels-shorts/r4-agenda-por-profissional/midias-e-licencas.md:84-87`,
`pacote-avaliacao/08-midias-e-licencas.md:84-87` e
`pacote-avaliacao/12-checklist-aprovacao-humana.md:41-43`.

| ID | Significado canônico | Estado |
| --- | --- | --- |
| F-P1 | O cartão "Confirmado" exibe "Cliente não identificado" (anomalia de fixture); em peça comercial lê-se como defeito. Decisão do titular. | Aberta como decisão editorial humana. |
| F-P2 | Ícone de sino (notificações) no topo da CAP-03 pode ser lido como promessa de notificação. Decisão do titular. | Aberta como decisão editorial humana. |
| F-P3 | "Mariana Silva" (nome fictício de fixture) aparece como profissional. Confirmar com o titular antes de publicar. | Aberta como decisão editorial humana. |
| F-P4 | Divergência `yuvj420p`/`yuv420p` entre cenas. | Resolvida em 05/12/2026 nas Fases I+J do R4. |

### Divergência verificada

A §6.1 afirma que o relatório final da R4.1 trocou a denominação de F-P1 e F-P2. Confrontando
os textos, o observado é diferente do relatado, e precisa ficar registrado assim:

1. **Os rótulos F-P1 e F-P2 não foram invertidos** nos artefatos versionados da R4.1.
   `assets/provenance.json` (`fixes`), `ressalvas-identidade-r41.md:5-19`,
   `roteiro-visual-r41.md:44,58` e `direcao-de-cenas-r41.md:60` associam F-P1 ao texto
   "Cliente não identificado" (recorte dos cartões da cena 4, fonte CAP-02) e F-P2 ao sino
   (recorte abaixo do cabeçalho na cena 2, fonte CAP-03).
2. **F-P2 teve o escopo ampliado**: a definição canônica é o sino; a R4.1 descreve
   "cabeçalho do app (menu hambúrguer e sino)". O menu nunca foi pendência F-P2.
3. **F-P3 é onde houve renomeação real**. Canonicamente F-P3 é o nome fictício "Mariana
   Silva" como profissional. O relatório final da R4.1 (`.workspace/logs/r41/`, local de
   estação, não versionado) redefine F-P3 como "risco de o quadro não deixar claro que se
   trata de ambiente de demonstração", substituindo a questão da identidade fictícia pela
   questão da marcação de demonstração.
4. **Divergência entre nomes citados nos relatórios e assets usados**, verificada por
   inspeção do pixel do próprio asset versionado
   `assets/agenda-filtro-sem-header.png` (região 48,520 990x710 de CAP-03): o quadro exibe
   "AGENDA DO SALÃO / Studio Bella - Demonstração", o seletor de período "23 De Nov - 29 De
   Nov 2026", "Exportar CSV", o campo "Buscar cliente" **e o seletor de profissional com
   "Mariana Silva" escolhido**. Portanto:
   - o nome fictício continua visível na cena 2, ao contrário do que a reformulação de F-P3
     sugere;
   - a narração do candidato C (`04-legendas/r41_candidato_c_narracao.txt`) **não** menciona
     Mariana Silva, enquanto a narração do candidato B a mencionava ("com o profissional
     Mariana Silva selecionado", `pacote-avaliacao/02-roteiro-visual.md:8`). A trilha verbal e
     a trilha visual divergem;
   - `ressalvas-identidade-r41.md:23` diz que o dropdown aparece "nas cenas 2 e 3". Na cena 3
     o asset é `filtro-detalhe.png` (região 462,205 400x67 de CAP-03), ampliação do campo de
     seleção de profissional; a cena 2 é a que carrega o nome no quadro largo.
5. **Proibição de "Exportar CSV" não existe**: `forbiddenUiElements` do tenant cobre apenas
   elementos de pagamento. Um preset não pode assumir que o recorte removeu o botão, nem
   tratá-lo como violação.

### Regra para o sistema de presets

- Usar os IDs canônicos F-P1/F-P2/F-P3 com os significados da tabela acima. Não propagar a
  reformulação da R4.1.
- Presets não herdam decisões editoriais de pacotes anteriores: F-P1, F-P2 e F-P3 são
  decisões do titular, e um preset deve expô-las como escolhas parametrizáveis (recorte da
  região da captura, presença do cabeçalho do app, uso ou não de captura com nome fictício),
  nunca como correção automática presumida.
- A fonte de verdade sobre o que aparece na mídia é `provenance.json` mais o pixel do asset
  derivado, não o texto do relatório.
- Materiais históricos da R4/R4.1 não são editados retroativamente por esta decisão.

## 5. Travas contratuais que um preset deve respeitar

- `platform/schemas/video-request.schema.json` tem `additionalProperties: false` em todos os
  níveis; campos obrigatórios no topo: `schemaVersion`, `id`, `project`, `title`, `profiles`,
  `media`, `scenes`. Cena exige `id`, `durationMs`, `mediaId`, `caption`, `narration`.
  `motionIntent` é fechado em `none` ou `slow-zoom`. Acrescentar campo a um preset implica
  mudar schema, contrato TypeScript, validador e testes na mesma entrega.
- O compilador (`platform/src/compile-video-request.ts`) é puro: sem I/O, relógio, ambiente
  ou marca. Preset não pode injetar comportamento de tempo ou de disco ali.
- Todo projeto nativo HyperFrames novo exige hash próprio na allowlist do tenant mais o pino
  no teste de contratos; o enforcement está em
  `renderers/hyperframes/adapter/tenant.mjs` (`validateNativeProjectHash`) e
  `native-project.mjs`.
- VIDEO CLEAN: `audioPolicy` do tenant fixa `allowAudioTrack: false`,
  `requireExternalNarration: true`, `requireSrt: false`, `ffmpegFlag: "-an"`. O caminho
  legado `tools/preset_runner.py` gera `.srt` e guarda `requireSrt`; está congelado e não é
  base para o sistema de presets comercial.
- Fila: `tools/studio_queue.py`, SQLite em `.workspace/studio/production-queue.sqlite`,
  schema version 1, executor único em série, lease 20 s, estados incluindo `running` e
  `interrupted`. Defeito conhecido I-22 (job preso em `running`, sem watchdog) em
  `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md`.
- Reuso existente a estender, não duplicar: `tools/studio_templates.py` (revisões imutáveis
  com sha256, loja em `.workspace/studio/templates/`) e VisualStyle v1
  (`platform/src/visual-style-contract.ts`, serializador canônico determinístico,
  `--visual-style <arquivo.json>`). A loja de templates é local de estação e não sincroniza.
- Gates: mexer em `tools/`, `schemas/`, `tenants/` ou `docs/` aciona o render real na CI
  (pior caso observado 73,5 min em Windows; teto 120 min com piso 90 travado por teste).
  Worktrees precisam de nomes curtos (MAX_PATH).

## 6. Evidência local de estação (não viaja)

`docs/` e `02-reels-shorts/` versionados sustentam este registro. O relatório final da R4.1
citado pela §6.1 vive só em `.workspace/logs/r41/RELATORIO-R41-REFINAMENTO-CRIATIVO.md`
(classe "local de estação"), e o log desta fase vive em `.workspace/logs/r42/fases/B.md`.
Em outra estação, a divergência de F-P3 precisa ser reafirmada por este arquivo versionado,
não pelo relatório ausente.

## 7. Não verificado nesta fase

- Render real do candidato C nesta estação (nenhum MP4 foi renderizado na Fase B).
- Estado de PRs de outras missões (#51, #58, #59) além do registro da Fase A.
- `docs/contexto/ESTADO-ATUAL.md`, `docs/README.md` e `docs/governanca/CI-E-PRS.md` têm
  defasagens conhecidas (base declarada atrás da `origin/main` real; faixas de testes
  smoke/fast/render desatualizadas; referência pendente a
  `docs/contexto/IDENTIDADES-MARCA-SALAO-MEU-SALAO.md`). Elas são registradas para a Fase C
  e não são corrigidas por esta fase.

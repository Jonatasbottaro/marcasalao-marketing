# Mapa documental consolidado

Inventário da documentação versionada na base `main` @
`05ca7fa10209c648c5ea9cfb5d8a358214c8c396` (2026-11-22), com categoria, situação, fonte
canônica relacionada e ação desta consolidação. Política de manutenção:
[DOCUMENTACAO.md](DOCUMENTACAO.md). Entrada central: [../README.md](../README.md).

> **Nota de cobertura AUD-01 (22/12/2026, base `fd9d228d341e0dafa9dfc53b024253245594cdee`).**
> A varredura completa foi refeita na AUD-01 e está na **seção 19** e no **Apêndice A**: todos
> os `.md` próprios versionados (360 herdados + 3 criados na AUD-01 = 363) recebem uma das
> oito classes oficiais (`CANONICO`, `COMPLEMENTAR`, `HISTORICO`, `DESATUALIZADO`,
> `DUPLICADO`, `CONFLITANTE`, `REFERENCIA_TECNICA`, `PENDENTE_DE_REVISAO`), com observação
> quando há pendência, duplicidade ou conflito. As seções 1–18 e 18-A abaixo são o inventário
> e os adendos históricos das rodadas anteriores (categorias antigas `propria/gerado/editorial`
> preservadas como registro); não são inventário paralelo — o Apêndice A é a cobertura
> completa. Nenhum arquivo foi movido ou apagado; bundles de terceiros (`.agents/`) e
> artefatos locais não versionados (`.workspace/`) são tratados na seção 19.

> **Nota de cobertura (01/12/2026, N-001).** O cabeçalho acima continua descrevendo a varredura de
> 22/11/2026, que é o inventário original e não foi refeito por inteiro. A integração HyperFrames
> (#36 `3235d838`, #37 `a9b49a43`, #38 `f07c1c9a`) e a operação N-001 acrescentaram documentos que
> entram aqui **aditivamente**, sem reescrever as linhas históricas: os documentos de
> `docs/auditorias/` desta operação — `AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001`,
> `MIDIAS-ORFAS-E-GATES-N001`, `INVENTARIO-TERCEIROS-E-LICENCAS-N001` e
> `PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001` (todos os quatro criados em
> 01/12/2026), além de `NS-001-PRONTIDAO-COMERCIAL.md`, que já existia mas **não estava indexado** e
> recebeu em 01/12/2026 uma nota de atualização de estado (não reescrita) —,
> `docs/decisoes/MKT-VIDEO-002`, `MKT-VIDEO-003`, `MKT-BRAND-001` e
> `docs/governanca/CI-E-PRS.md` §7. Uma varredura completa da base `f07c1c9a` é pendência própria,
> declarada em [../contexto/PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md); enquanto ela não é
> feita, **este mapa é índice, não prova de completude**.

**Decisão de organização desta consolidação: nenhum arquivo foi movido.** Motivos:
(i) consumidores de código dependem de caminhos atuais (seção 4); (ii) links relativos
internos e âncoras permaneceriam válidos sem risco; (iii) a tarefa proíbe perda de conteúdo
e apagamento. A centralização é feita por **índice + fontes canônicas + banners de
classificação**, não por movimentação física. Caminhos antigos → novos: **nenhum**.

Categorias: `propria` (documentação do projeto) · `gerado` (produzido por ferramenta) ·
`editorial` (conteúdo de campanha) · `historico` (registro de sessão/aceite/decisão) ·
`terceiros` (bundle externo) · `local` (não versionado, por estação).
Situação: `vigente` · `historico` · `proposta` · `duplicado` · `conflitante`.

## 1. Entrada e regras (raiz)

| Caminho | Finalidade | Categoria | Situação | Canônico related | Ação |
| --- | --- | --- | --- | --- | --- |
| `README.md` | Apresentação e entrada | propria | vigente (contagens corrigidas nesta consolidação) | `docs/README.md` | atualizado: resumo + links; tabela de campanhas corrigida; matriz de formatos mantida com nota de data |
| `AGENTS.md` | Contrato operacional dos agentes | propria | vigente | — | atualizado (rodada de alinhamento): caminhos de servidor substituídos por referências portáteis versionadas + nota de runtime; referências a `docs/README.md` e governança na continuidade técnica |
| `CLAUDE.md` | Entrada de IDE alternativa | propria | vigente (espelho enxuto) | `AGENTS.md` | atualizado: encaminha às mesmas fontes; diretiva `EGM artifact directory: .workspace/tmp/egm` preservada |
| `WORKFLOW.md` | Fluxo de marketing + política VIDEO CLEAN (MKT-VIDEO-002) | propria | vigente | `docs/README.md` §3 | atualizado: fluxo atual ponta a ponta em 6 passos + caminho manual legado rebaixado; links canônicos |
| `contexto_projeto.md` | Devlog acumulativo de sessões | historico | histórico (topo desatualizado) | `docs/contexto/ESTADO-ATUAL.md` | banner de classificação; conteúdo preservado |
| `contexto_projeto_6.md` | Consolidação v6 pós-Etapa 13.1 | historico | histórico (snapshot de `642f570`) | `docs/contexto/ESTADO-ATUAL.md` | banner de snapshot com base/data; números preservados como medição daquela base |

## 2. Contexto e governança (`docs/contexto/`, `docs/governanca/`)

| Caminho | Finalidade | Categoria | Situação | Ação |
| --- | --- | --- | --- | --- |
| `docs/contexto/README.md` | Procedimento de retomada e fontes | propria | vigente | atualizado: ordem de leitura inclui entrada central e governança |
| `docs/contexto/ESTADO-ATUAL.md` | Estado técnico consolidado | propria | vigente + seções históricas | atualizado: seção nova "Base verificada em 22/11/2026" no topo; marcos antigos preservados |
| `docs/contexto/PROXIMOS-PASSOS.md` | Backlog e critérios | propria | vigente + propostas | atualizado: backlog consolidado da auditoria no topo, marcado como proposta |
| `docs/contexto/HANDOFF.md` | Retomada entre sessões | propria | vigente | atualizado: resumo da consolidação e da auditoria |
| `docs/governanca/DOCUMENTACAO.md` | Política de manutenção | propria | **novo** | criado |
| `docs/governanca/MAPA-DOCUMENTAL.md` | Este inventário | propria | **novo** | criado |
| `docs/governanca/CI-E-PRS.md` | Mapa de CI, gates locais e padrão de PRs | propria | **novo** (rodada de alinhamento de 22/11/2026) | criado |
| `docs/README.md` | Entrada central | propria | **novo** | criado |

## 3. Guias operacionais e arquitetura (`docs/`)

| Caminho | Finalidade | Categoria | Situação | Canônico related | Ação |
| --- | --- | --- | --- | --- | --- |
| `docs/arquitetura-fabrica.md` | Arquitetura da fábrica, gates, lentes, manifests | propria | vigente com trechos obsoletos | código (`tools/`) | atualizado: 8 domínios, 7 lentes, 51 módulos/4 faixas, comandos reais; trechos Etapa 5B marcados como históricos |
| `docs/guia-operacional-titular.md` | Rotina diária/semanal do titular | propria | vigente com contagens obsoletas | `docs/arquitetura-fabrica.md` | atualizado: contagens e flags reais |
| `docs/guia-novo-nicho.md` | Onboarding manual de tenant | propria | vigente (scaffolder existe com ressalvas) | `tools/tenant_scaffolder.py` | atualizado: nota sobre scaffolder + bloco de exclude portável como proposta |
| `docs/analytics-utm-playbook.md` | Rotina de analytics/UTM | propria | vigente | `tools/utm_report_importer.py` | mantido; métricas sintéticas já declaradas |
| `docs/rastreio-utm.md` | Convenções de parâmetros UTM | propria | vigente | `tools/campaign_calendar.py` | mantido (referenciado por código) |
| `docs/checklist-decisoes-titular.md` | Decisões abertas pré-publicação | propria | vigente (3 decisões abertas em 21/11) | titular | mantido |
| `docs/ARQUIVAMENTO-DE-CAMPANHAS.md` | Como arquivar material aprovado | propria | vigente | — | mantido |
| `docs/decisoes/MKT-VIDEO-001-*.md` | Decisão de produção modular | historico | histórico ("não iniciada" superado) | `platform/README.md` | banner de registro histórico |
| `docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md` | Padrão VIDEO CLEAN / narração separada (26/11/2026) | propria | vigente | `tools/render_local.py`, `tools/render_pipeline.py`, `tools/produce_video.py`, `AGENTS.md`, `WORKFLOW.md` | opção `--clean` retrocompatível; legado preservado |
| `docs/decisoes/MKT-PLATFORM-001-*.md` | Decisão de núcleo multiprojeto | historico | histórico (idem) | `platform/README.md` | banner |
| `docs/decisoes/MKT-PIPELINE-001-*.md` | Decisão de pipeline por beats/assets | historico | histórico (parcialmente implementado) | `docs/contexto/ESTADO-ATUAL.md` | banner |
| `docs/planejamento/R001-formatos-sociais.md` | Catálogo de formatos e regras oficiais | propria | vigente (fontes certificadas em 07/11) | `platform/src/output-profiles/rules.ts` | mantido |
| `docs/planejamento/R001-changelog.md` | Changelog da revisão R001 | historico | histórico | — | mantido |
| `docs/planejamento/TEMPORAL-01-*.md` | Especificação do piloto | historico | histórico (implementado) | `orchestration/temporal/README.md` | banner |
| `docs/planejamento/TEMPORAL-02-*.md` | PRD de validação no Temporal | proposta | proposta em revisão (fatias integradas) | `docs/contexto/ESTADO-ATUAL.md` | banner de estado parcial |
| `docs/designs/README.md`, `SITEMAP.md`, `GUIA-EGM.md`, `RODADA-NOTURNA-*.md` | Especificações aprovadas via EGM | propria | vigente | `.agents/plugins/egm/` | mantidos |
| `docs/hermes/README.md` + 12 documentos datados | Prompts e configuração Hermes/Postiz | historico | histórico (out–nov/2026), regras vigentes em AGENTS | `marcas/*/comfyui/` | mantidos como histórico |
| `docs/historico/README.md` + 13 aceites | Registros de sessão e aceite | historico | histórico | — | mantidos |
| `docs/auditorias/AUDITORIA-PROJETO-2026-11-22.md` | Auditoria somente leitura | propria | vigente (referência de problemas) | código na base `01074c8` | trazido para esta base; não é prova automática |
| `docs/auditorias/CONSOLIDACAO-DOCUMENTAL-2026-11-22.md` | Relatório desta consolidação | propria | **novo** | — | criado |
| `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md` | Auditoria de prontidão comercial da campanha | propria | vigente (retificada em B2 por MKT-BRAND-001; estado atualizado em 01/12/2026 por nota aditiva e re-lido na API em 02/12/2026, §10) | `tenants/marca-salao/campaigns/`, `02-reels-shorts/ns-001-reels-organizacao-agenda/` | **estava fora deste mapa**; indexado em N-001; B1/B3/B4 re-confirmados como pendência humana, não técnica |
| `docs/auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md` | Mapa modular, três motores, duplicações D1–D8, propostas P1–P6 | propria | **novo/vigente na branch** (base `f07c1c9a`) | `tools/`, `platform/`, `renderers/hyperframes/` | criado em N-001; linhas conferidas por leitura, sem execução de testes nessa seção |
| `docs/auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md` | Causa das mídias órfãs, cegueira de extensões, resultado do release audit | propria | **novo/vigente na branch** (base `f07c1c9a`) | `tools/workspace_doctor.py`, `tools/release_audit.py` | criado em N-001; evidência local de estação, não estado do remoto |
| `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md` | Ativos vendorados com SHA-256, licenças dos 4 lockfiles, FFmpeg, gap de procedência das skills, Arial × Arimo, portabilidade residual | propria | **novo/vigente na branch** (base `f07c1c9a`) | `renderers/hyperframes/`, `*/package-lock.json`, `.agents/`, `tools/bootstrap_ffmpeg.py`, `tenants/*/brand-kit.json` | criado em N-001; medido localmente sem rede; onde falta evidência está `UNCONFIRMED` |
| `docs/auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md` | Matriz das 19 etapas do pipeline (implementada/integrada/testada/aprovação/evidência), verificação multi-marca dos 5 tenants e alternativas A–D da NS-001 | propria | **novo/vigente na branch** (base `f07c1c9a`) | `tools/factory_cli.py`, `tools/release_audit.py`, `02-reels-shorts/deliveries/`, `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md` | criado em N-001; medido em Windows apenas, com `--skip-render`; estado do `Salao02` lido pela API em 01/12 e sujeito a mudança |
| `docs/auditorias/AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md` | Defeitos de layout medidos em Chromium (duplo scroll, painel fixo, dois alvos de toque, pisos de grade) + matriz 7 larguras × 3 abas como asserção do gate | propria | **novo/vigente na branch** (base `577f63ab`) | `tools/studio/frontend/`, `tools/studio/style.css`, `tools/video_studio.py`, `tools/tests/ci_studio_astryx_browser.py` | criado em N-003 CP-04; medido em Windows/Chromium desta estação, sem Linux; o assunto de `e1944a9` enumera quatro defeitos, os pisos de grade (§2.5) entraram no mesmo commit |
| `docs/auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md` | Pacote de decisão de merge da PR #40: estado na API, checks no SHA exato, procedimento, plano pós-merge e riscos | propria | **novo/vigente na branch** (base `577f63ab`) | PR #40 no GitHub, `docs/contexto/ESTADO-ATUAL.md` | criado em N-003A; **não** executa nem autoriza merge; os checks citados valem só para `577f63ab` |
| `docs/auditorias/AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md` | Render real medido (PNG/MP4, `audioStreams=0`), portabilidade dos exemplos e o verde falso do `cmd_prepare` | propria | **novo/vigente na branch** (base `577f63ab`) | `renderers/hyperframes/`, `tools/produce_video.py`, `tools/video_studio.py` | criado em N-003 CP-03/CP-05; decisões humanas listadas, nada alterado |
| `docs/auditorias/AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md` | Tetos de tempo e `permissions` dos 6 workflows, actions por tag mutável, FFmpeg sem digest, arquivos versionados em `.workspace/` | propria | **novo/vigente na branch** (base `577f63ab`) | `.github/workflows/`, `tools/bootstrap_ffmpeg.py`, `.workspace/` | criado em N-003 CP-08; pinagem por SHA e remoção dos arquivos seguem pendentes de autorização |
| `docs/auditorias/AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md` | Três camadas de validação, paridade TS × Ajv verificada, vocabulário limitado do interpretador Python | propria | **novo/vigente na branch** (base `577f63ab`) | `tools/tenant_validator.py`, `platform/src/`, `platform/tests/`, `schemas/` | criado em N-003 CP-06; a travessa `test_10` foi escrita nesta entrega; paridade Python × Ajv (A-09) segue aberta |
| `docs/auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md` | Cobertura real dos tiers, risco de verde sem exportação (`REQUIRE_RENDER`), cegueira de áudio do gate medida e corrigida, `failureCode: null` | propria | **novo/vigente na branch** (base `577f63ab`) | `tools/run_tests.py`, `tools/release_audit.py`, `tools/produce_video.py`, `tools/tests/` | criado em N-003 CP-07; §9–§12 atualizam o fecho: o falso positivo do tier `--render` foi **corrigido** em `86157c5` (tier verde: 365/0 falhas/2 skips) e o teto de 45 min que cancelava o job foi corrigido em `6e8c125`; `REQUIRE_RENDER` e o `failureCode: null` seguem registrados, não corrigidos |
| `docs/auditorias/RELATORIO-FINAL-N003-2026-12-02.md` | Relatório A–T da missão e matriz de prontidão operacional de 23 áreas, com estado, teste, bloqueio e próximo passo por área | propria | **novo/vigente na branch** (head `6e8c125`) | as seis auditorias N-003, `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md`, `docs/governanca/CI-E-PRS.md` | criado no fechamento da N-003; **não** declara CI verde (checks do head final em execução no fechamento) nem autoriza merge, publicação ou agendamento |
| `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` | Causa raiz do I-22, teste RED, correção de vivacidade da fila, regressões, limites e incidente de limpeza com junção | propria | **vigente na `main`** (criado na base `a89604c`, integrado pela PR #48, merge `823d751` de 02/12/2026) | `tools/studio_queue.py`, `tools/tests/test_studio_queue_finalization.py`, `tools/run_tests.py` | criado em I-005; é a única fonte versionada do I-22 (a I-004 não registrou o achado) |
| `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` | Auditoria da `main` e das PRs #41/#46/#47/#48/#49, matriz de conflitos, grafo de integração, CI e proteção, checklist v1, backlog e adendo da autorização controlada; **§R** acrescenta o estado posterior às integrações de 03/12 | propria | **novo/vigente nesta branch** (criado sobre `823d751`, reconciliado com `3538cf8` em 03/12 pela I-013) | PRs #41/#46/#47/#48/#49 na API (todas mescladas em 03/12, §R.2), `tools/run_tests.py`, `.github/workflows/`, `docs/contexto/ESTADO-ATUAL.md` | criado em I-006; a evidência bruta citada (`<RAIZ>/.workspace/logs/i006*`, `i008*`…`i013*`) é local da estação e **não** está versionada — o inventário está em §R.6 |

## 4. Dependências de caminho em código (não mover)

| Documento | Consumidor | Efeito |
| --- | --- | --- |
| `contexto_projeto.md` | `tools/devlog_sync.py:270,337` (alvo padrão) | mover quebraria a consolidação de devlogs |
| `05-review-portal/README.md` | `tools/review_dashboard.py:690,709`; `tools/release_audit.py:76`; `tools/factory_cli.py:53` | arquivo **gerado**; faz parte do gate |
| `docs/rastreio-utm.md` | `tools/campaign_calendar.py:443,1211,1231` (texto de saída) | referência textual em mensagens |
| `docs/analytics-utm-playbook.md` | `tools/utm_report_importer.py:1449`; `tools/utm_simulator.py:521` | idem |
| `docs/planejamento/TEMPORAL-01-*.md` | `.github/workflows/temporal-pilot-ci.yml:12,17` (filtro de path) | mover alteraria gatilho de CI |
| `AGENTS.md`, `CLAUDE.md`, `docs/designs/{README,SITEMAP,GUIA-EGM}.md` | `tools/verify_egm_install.py:206,217` | verificação offline do EGM |
| `templates/*/AGENTS.md`, `templates/*/CLAUDE.md` | carregados por IDEs nos templates | encaminham para raiz; mantidos |

## 5. Documentação técnica de módulos (READMEs de pasta)

| Caminho | Categoria | Situação | Ação |
| --- | --- | --- | --- |
| `platform/README.md` (1212 l.) | propria | vigente | mantido; fonte do núcleo TS |
| `orchestration/temporal/README.md` + `docs/TEMPORAL-02-ELEPHANT-GOLDFISH.md` | propria/historico | vigente + registro de gate | mantidos |
| `tools/produce/README.md` (646 l.) + `studio-preflight.md`, `studio-delivery-verification.md`, `studio-work-backup.md` | propria | vigente | mantidos; canônico do Studio |
| `tools/render/README.md` | propria | vigente | mantido; canônico do render local |
| `tenants/*/campaigns/README.md` (5) | propria | **conflitante** (listam subconjunto das campanhas) | registrados como pendência de índice; não editados nesta consolidação (índices de contrato exigem tarefa própria) |
| `marcas/marcasalao/comfyui/{README,HERMES-POSTIZ,FLUXO-COMPLETO-MARCA-SALAO}.md` | propria | vigente (runbooks do Servidor02) | banners de escopo de estação adicionados na rodada de alinhamento (caminhos absolutos são runtime do servidor; equivalentes portáteis versionados nesta pasta) |
| `marcas/multitrackhub/comfyui/{README,HERMES-POSTIZ-MULTITRACKHUB,POSTIZ-LIMPEZA-POS-PUBLICACAO}.md` | propria/historico | vigente + histórico de limpeza | banner de escopo de estação em `HERMES-POSTIZ-MULTITRACKHUB.md`; demais mantidos |
| `marcas/multitrackhub/identidade-visual/README.md` | propria | vigente | mantido |
| `05-review-portal/README.md` | **gerado** | vigente | não editar à mão |
| `01-insta-stories/{README,EDITAR_CAPCUT}.md`, `02-hooks/README.md`, `03-roteiros/README.md`, `03-youtube-pdf/README.md`, `04-legendas/README.md`, `02-reels-shorts/README.md`, `videos_brutos/README.md` | propria | vigente (guias de pasta) | `01-insta-stories/README.md` e `02-reels-shorts/README.md` corrigidos na rodada de alinhamento (instrução de "adicionar áudio" removida; caminho absoluto de AppImage removido); demais mantidos |
| `templates/CAMPAIGN_TEMPLATE.md` | propria | vigente | mantido |
| `.github/RELEASE_TEMPLATE.md` | propria | **corrigido** na rodada de alinhamento (instrução de adicionar áudio e item "Áudio gravado" removidos; checklist de entrega muda) | mantido no caminho (template do GitHub) |
| `.github/PULL_REQUEST_TEMPLATE.md` | propria | **novo** na rodada de alinhamento | criado |
| `docs/historico/README.md` | propria | vigente | índice ampliado para os 15 registros da pasta |
| `memory/common/_rules/referencias-publicadas-recentes.md` | propria | vigente (regra de referências) | mantido |

## 6. Conteúdo editorial e evidências (não reorganizar)

| Conjunto | Qtd. | Categoria | Situação | Ação |
| --- | --- | --- | --- | --- |
| `00-briefings/` (README, TEMPLATE, NS-001, NS-002 + validações) | 7 md | editorial | vigente (NS-001/NS-002 em validação) | mantidos no caminho |
| `02-hooks/campanhas/*`, `03-roteiros/campanhas/*` | 5 md | editorial | rascunho/validação | mantidos |
| `04-legendas/pacotes-publicacao/<tenant>/<slug>/*.md` | 42 md | **gerado** por `publish_pack` | vigente | não editar à mão |
| `04-legendas/{calendario-editorial.md,instagram_captions,legendas_cards,roteiro_*}` | 6 md | gerado/editorial | vigente/histórico | mantidos |
| `02-reels-shorts/{demo_link_agendamento,ns-001-*,ns002-piloto-01,r002-agenda-ficticia}/*.md` | 7 md | editorial/historico | provas técnicas, não campanhas aprovadas | mantidos |
| `marcas/marcasalao/posts/*/README.md` | 17 md | editorial | histórico de publicações | mantidos |
| `marcas/multitrackhub/posts/*/README.md` | 11 md | editorial | histórico de publicações | mantidos |
| `05-mensuracao/`, `06-validacao-destinos/` (guias + CSVs) | 2 md | propria | ensaios fictícios declarados | mantidos |
| `.workspace/devlogs/etapa5-*.md`, `etapa6-*.md` | 19 md | historico (versionado de propósito) | histórico | mantidos; consolidação via `devlog_sync` |

## 7. Terceiros e local (fora do escopo de edição)

| Conjunto | Categoria | Ação |
| --- | --- | --- |
| `.agents/skills/*`, `.agents/plugins/egm/*`, `.agents/plugins/marketplace.json` (1199 arquivos) | terceiros | não reorganizar |
| `templates/*/hyperframes.json`, `index.html`, `package.json` | terceiros/gerados | não editar |
| `.workspace/{archives,logs,reports,studio,tmp,tools,bundles,snapshots}` | local por estação | não versionar; não limpar nesta tarefa |
| `platform/dist/`, `tools/studio/frontend/dist/` | gerado, não rastreado | não editar |

## 8. Cobertura deste inventário

- **Lidos integralmente nesta tarefa ou na auditoria da mesma data:** todos os documentos
  das seções 1–3, READMEs técnicos da seção 5 (via levantamentos delegados da auditoria),
  cabeçalhos e estados dos editoriais da seção 6.
- **Apenas inventariados (título/primeiras linhas + contagem):** os 42 pacotes sociais,
  os 28 READMEs de posts, os 19 devlogs, os 12 documentos datados de `docs/hermes/`,
  os 13 aceites de `docs/historico/` e os bundles de `.agents/`.
- **Não verificados:** conteúdo remoto (Postiz/ComfyUI/Hermes), PRs ao vivo, e qualquer
  resultado de execução citado como histórico sem reexecução.

## 9. Adendo — migração HyperFrames HF-001 (27/11/2026)

Documentos criados na branch `codex/hyperframes-core-migration` (base `main` `7f1c7ff` +
commits da `codex/operacao-resultado-26`). Entrada: [../migracao-hyperframes/README.md](../migracao-hyperframes/README.md).

| Caminho | Finalidade | Categoria | Situação | Ação |
| --- | --- | --- | --- | --- |
| `docs/migracao-hyperframes/` (11 docs) | Inventários, matriz, arquitetura-alvo, contratos/adaptadores, decisões, plano, critérios, runbook, atualizações/rollback, evidências | propria | **novo** | criados na HF-001 |
| `docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md` | HyperFrames como motor audiovisual principal | propria | **novo** (vigente) | criada; contradição com MKT-VIDEO-001 resolvida por nota datada |
| `docs/decisoes/MKT-VIDEO-001-*.md` | Decisão de produção modular | historico | histórico + nota de classificação 27/11 | nota datada apontando para MKT-VIDEO-003; original preservado |
| `docs/decisoes/MKT-PIPELINE-001-*.md` | Decisão de pipeline por beats/assets | historico | histórico + nota de classificação 27/11 | nota datada: adaptador Renderer concretiza em `renderers/hyperframes/` |
| `renderers/hyperframes/` (README, package.json, scripts, smoke) | Runtime HyperFrames 0.9.103 confinado em `<RAIZ>` | propria | **novo** (vigente) | criado na F3 (commit `89ef85f`) |
| `.agents/skills/` + `skills-lock.json` v2 | Skills HyperFrames atualizadas ao upstream `cfaefdc` | terceiros | vigente | atualizadas pelo procedimento oficial (commit `5d4465c`) |
| `tenants/marca-salao/frame.md` | Design system de vídeo (frontmatter normativo) | propria | vigente (v2, 27/11 — veio da op26) | consumido por máquina a partir do adaptador (F6) |

Nenhum documento existente foi movido ou reescrito; contradições receberam nota datada
sem apagar o registro original (política de [DOCUMENTACAO.md](DOCUMENTACAO.md)).

## 10. Adendo — HyperFrames Creative Engine HF-004.1 (28/11/2026)

Documentos criados/atualizados na branch `codex/hyperframes-creative-hf004`, worktree
`<RAIZ>/.workspace/worktrees/hf004`. Entrada:
[../hyperframes-criativo/README.md](../hyperframes-criativo/README.md).

| Caminho | Finalidade | Categoria | Situação | Ação |
| --- | --- | --- | --- | --- |
| `docs/hyperframes-criativo/` | Direção criativa, design de motion, storyboard, guardrails, registry, skills, templates, plano de testes, evidências, qualidade, backlog, guia e handoff HF-004.1 | propria | **novo/vigente na branch** | criado/atualizado; classificação PARCIAL por aprovação humana pendente |
| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF,README}.md` | Estado e continuidade HF-004.1 | propria | vigente + histórico preservado | seções aditivas com branch, hashes, testes e pendências |
| `docs/README.md` | Entrada central | propria | vigente | adendo e fonte canônica HF-004.1 |
| `renderers/hyperframes/compositions/marca-salao/reel-v4/` | Projeto nativo editável da campanha v4 | propria | vigente na branch | 23 arquivos; hash nativo `cc36aeab…c9c3`; caches `.hyperframes/` não versionados |
| `renderers/hyperframes/compositions/marca-salao/{post-4-5,card-1,card-2,card-3,card-4}.html` | Projetos editáveis dos stills | propria | vigente na branch | oclusão e fallback de fonte corrigidos |
| `renderers/hyperframes/compositions/components/` | Componentes registry consumidos/experimentais | terceiros/propria | vigente na branch | consumo real separado de instalação; licenças registry não inferidas |
| `.agents/skills/{brand-visual-compliance,campaign-factory,creative-director,motion-quality-reviewer,registry-scout,storyboard-motion-director}/` | Skills operacionais HF-004.1 | propria | vigente na branch | seis skills e espelhos; verificação 12/12 |
| `renderers/hyperframes/deliverables/` | PNGs de post/carrossel | gerado | vigente na branch | cinco PNGs pequenos versionados; MP4 de saída permanece local |
| `renderers/hyperframes/TEMPLATE.md`, `hyperframes.lock.json` | Template e lock de runtime/registry | propria | vigente na branch | versões fixadas; sem upgrade do HyperFrames |
| `renderers/hyperframes/{adapter,scripts,tests}/` | Composer, adaptador nativo, wrappers e provas | propria | vigente na branch | integração, isolamento e regressões |
| `tools/{render_hyperframes.py,video_studio.py,studio_queue.py,studio_review.py}` e `tools/studio/` | Ponte e Studio nativo | propria | vigente na branch | inventário, snapshot, divergência, linhagem e contratos clean |
| `tenants/marca-salao/guardrails.json` | Regras textuais/visuais do tenant | propria | vigente na branch | endurecido sem afrouxar claims proibidos |

Evidências locais, MP4, ZIP, staging, extração e caches permanecem em `.workspace/` e
não são inventariados como documentação versionada. Nenhum resultado técnico equivale
a aprovação visual, editorial ou comercial.

## 11. Adendo — fechamento documental HF-004.2 (28/11/2026)

Rodada **exclusivamente documental** na branch `codex/hyperframes-creative-hf004`
(worktree `<RAIZ>/.workspace/worktrees/hf004`): nenhum render, suíte longa, alteração de
código de aplicação, merge, publicação ou deploy. Entrada:
[../hyperframes-criativo/README.md](../hyperframes-criativo/README.md).

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md` | RIP-01/RIP-02/RIP-03: linhas conferidas, risco, correção proposta, testes e aceite | propria | **novo/vigente na branch** | fonte canônica dos achados; **não reproduzidos nem corrigidos**; backlog B17–B19 |
| `docs/migracao-hyperframes/CRONOLOGIA-OPERACOES.md` | Sequência HF-001 → HF-004.2 por rodada | propria | **novo/vigente na branch** | consolidado **por referência** aos documentos canônicos, sem duplicar evidências |
| `docs/contexto/CONTINUIDADE-HF004-OUTRA-IDE.md` | Handoff mestre da estação (§A–§L + checklist de 18 itens) | propria | **novo/vigente na branch** | §J inventaria artefatos locais com SHA-256 recomputado e recomendação de transferência |
| `docs/contexto/PROMPT-RETOMADA-HF004.md` | Prompt pronto para outra IDE/agente | propria | **novo/vigente na branch** | inclui a lista de artefatos que precisam de transferência explícita |
| `docs/hyperframes-criativo/{README,BACKLOG,HANDOFF,GUIA-DO-OPERADOR,EVIDENCIAS}.md` | Consolidação, pendências e evidências | propria | vigente + histórico preservado | pacotes/hashes atualizados para o estado executado; rounds anteriores preservados como histórico |
| `docs/contexto/{README,ESTADO-ATUAL,PROXIMOS-PASSOS}.md` | Índice, estado e próximos passos | propria | vigente | seção HF-004.2 aditiva; links dos quatro documentos novos |
| `docs/README.md` | Entrada central | propria | vigente | adendo HF-004.2 e três linhas de fonte canônica |
| `docs/guia-operacional-titular.md`, `docs/arquitetura-fabrica.md` | Regra de vídeo | propria | correção de exatidão | rótulo legado "vídeo sem áudio" com legenda queimada alinhado à **VIDEO CLEAN (MKT-VIDEO-002)**; caminho legado descrito como histórico |

Hashes, ZIPs, MP4s, logs e contact sheets citados permanecem em `.workspace/` e **não
estão no GitHub**: `.workspace/` é ignorada pelo Git e não sincroniza entre estações.

## 12. Adendo — HF-005.4: desbloqueio final e prontidão (29/11/2026)

Rodada na branch `codex/hyperframes-hardening-hf005`, worktree
`<RAIZ>/.workspace/worktrees/hf005`. Entrada:
[../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md](../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md).

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md` | Causa raiz do Chrome, correção, testes, CI, cache e push da HF-005.4 | propria | **novo/vigente na branch** | fonte canônica da rodada; aponta limites e bloqueios |
| `docs/hyperframes-criativo/HF-005-RELATORIO-HARDENING.md` | Relatório canônico HF-005, agora com §18 | propria | vigente | §18 resume a HF-005.4 e referencia o relatório dedicado |
| `docs/contexto/{ESTADO-ATUAL,HANDOFF,PROXIMOS-PASSOS}.md` | Estado, retomada e prioridades | propria | vigente | seção HF-005.4 aditiva; itens resolvidos da HF-005.3 marcados como históricos |
| `docs/hyperframes-criativo/{README,BACKLOG,PLANO-DE-TESTES,EVIDENCIAS}.md` | Índice, pendências, matriz e evidências | propria | vigente | B28 corrigido, B21/B29 bloqueados, regressão 486/486 e novos logs |
| `docs/contexto/README.md`, `docs/governanca/MAPA-DOCUMENTAL.md` | Índices e mapa documental | propria | vigente | links e seção de fechamento da HF-005.4 |

A seção 11 permanece **histórica**: a frase "não reproduzidos nem corrigidos" descreve a
HF-004.2, não o estado atual. Na HF-005, RIP-01/RIP-03 foram corrigidos com testes e RIP-02
foi provado em execução; a HF-005.4 corrigiu o Chrome do Studio e revalidou a guarda.

Evidências, MP4, ZIP, logs e caches citados permanecem em `.workspace/` e **não estão no
GitHub**: `.workspace/` é ignorada pelo Git e não sincroniza entre estações. Os caches
legados fora da raiz são um bloqueio de armazenamento declarado (B29).

## 13. Adendo — HF-005.5: CI readiness e preparação de integração (29/11/2026)

Rodada na branch `codex/hyperframes-hardening-hf005`, worktree
`<RAIZ>/.workspace/worktrees/hf005`. Entradas:
[../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md](../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md)
e [../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md](../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md).

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md` | Auditoria do workflow, Linux indisponível, validação Windows, cache e prontidão | propria | **novo/vigente na branch** | fonte canônica da HF-005.5; não declara CI verde |
| `docs/hyperframes-criativo/HF-005-5-PROPOSTA-PR.md` | Título, base, estratégia A/B/C, gatilho, segurança, rollback e pendências | propria | **novo/vigente na branch** | proposta; **nenhuma PR aberta** |
| `docs/hyperframes-criativo/HF-005-RELATORIO-HARDENING.md` | Relatório canônico HF-005, agora com §19 | propria | vigente | §19 resume a HF-005.5 e referencia o relatório dedicado |
| `docs/contexto/{ESTADO-ATUAL,HANDOFF,PROXIMOS-PASSOS}.md` | Estado, retomada e prioridades | propria | vigente | seção HF-005.5 aditiva |
| `docs/hyperframes-criativo/{README,BACKLOG,PLANO-DE-TESTES,EVIDENCIAS}.md` | Índice, pendências, matriz e evidências | propria | vigente | B21/B22/B29 atualizados; H55-01..14 |
| `docs/governanca/CI-E-PRS.md` | Mapa de CI e PRs | propria | vigente | linha do workflow HyperFrames e §5; duplicação legada removida |
| `docs/README.md`, `docs/contexto/README.md` | Índices | propria | vigente | adendo e fonte canônica HF-005.5 |

A seção 12 permanece **histórica** para a HF-005.4. A HF-005.5 **não** executou CI, não
abriu PR, não ativou gatilho, não fez merge e não declarou integração concluída. Evidências
locais (logs, MP4, ZIP) continuam em `.workspace/` e não estão no GitHub.

## 14. Adendo — HF-005.9: diagnóstico, regressão ampliada e pilha de PRs (30/11/2026)

Rodada na pilha `main → #36 → #37 → #38`, com worktrees existentes sob
`<RAIZ>/.workspace/worktrees/`. Entrada canônica:
[../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md).

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md` | Seções A–K: Git, C1/C2/C3, PRs, H.264, regressão, segurança e integração | propria | **novo/vigente na branch** | fonte canônica da rodada; não confunde teste local com CI |
| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Estado atual, próximos passos e retomada | propria | vigente | seção HF-005.9 no topo; seções anteriores preservadas como histórico |
| `docs/hyperframes-criativo/{README,PLANO-DE-TESTES,EVIDENCIAS,BACKLOG}.md` | Índice, matriz, evidências e pendências | propria | vigente | aditivos HF-005.9; estados obsoletos de CI/viewport qualificados |
| `docs/governanca/CI-E-PRS.md` | Mapa real dos seis workflows e lacunas | propria | vigente | gatilho/timeout/concorrência atuais do HyperFrames; HF-005.5 mantida histórica |
| `docs/README.md`, `docs/contexto/README.md` | Índices centrais | propria | vigente | adendo e fonte canônica HF-005.9; contagem corrigida para seis workflows |
| `.workspace/logs/hf005/**` | Logs, JSONs, capturas e checkpoints locais | evidência local | **não versionado** | não sincroniza; preservar/transferir somente com autorização |

A HF-005.9 **não** integrou a pilha na main. #36–#38 seguem Draft; as regressões fast e
render completas passaram localmente e o CI dos SHAs finais publicados está verde
(10/10, 6/6, 8/8); o commit documental final de fechamento tem CI próprio em observação.
H.264 sintético e auditoria estrita de mídia têm bloqueios explícitos. Saídas automáticas
do harness fora da raiz são exceção declarada, não autorização para novos artefatos
externos.

**Superação desta linha (registro de 03/12/2026):** o parágrafo acima descreve a rodada
HF-005.9 e não o estado atual. #36, #37 e #38 foram mescladas em 30/11–01/12 (`3235d83`,
`a9b49a4`, `f07c1c9a`), e a cadeia HyperFrames seguinte fechou na `main` com #46 (`ffb397a`,
03/12 03:18Z), #47 (`4057729`, 03/12 11:44Z) e #49 (`402670164`, 03/12 14:25Z). A pilha
`renderers/hyperframes/` está portanto integrada; o que segue aberto é a **aprovação
editorial** — NS-001 HF v1 continua `internal-draft` e gates verdes não aprovam conteúdo.

## 15. Adendo — I-016F: fechamento das homologações I-015/I-016 (05/12/2026)

Rodada documental de fechamento na branch `docs/i016f-fechamento-homologacao` (worktree
`<RAIZ>/.workspace/worktrees/i016f`, base `origin/main` `f8f12093`, merge da PR #55).
Entrada canônica:
[../auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md](../auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md).

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md` | Consolidação I-015 → I-016 → D2 → I-016F: resultado técnico, diagnóstico Chrome (comprovado/indicado/não comprovado), auditoria do patch env.sh, reconciliação 444/447/459, riscos R1–R7, parecer GO COM RESSALVAS | propria | **novo/vigente na branch** | evidências brutas citadas são locais (`.workspace/logs/i015|i016d1|i016d2|i016f/`), não versionadas |
| `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` | Procedimento Windows validado: pré-requisitos com versões medidas, sessão desktop interativa, inicialização, produção, validação ffprobe/hashes, diagnóstico Target closed/STATUS_BREAKPOINT, limitações | propria | **novo/vigente na branch** | complementa o runbook HF-001 e o guia do painel; contextos não interativos não homologados; nunca desativar sandbox |
| `tools/tests/test_render_hyperframes.py` | + `EnvShNativeTempTest`: invariante de que o TEMP chega ao node em forma Windows com o env.sh commitado (patch cygpath redundante) | propria | vigente na branch | módulo já existente na faixa fast; contratos de módulos inalterados |
| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Estado, fila e retomada I-016F | propria | vigente | seções aditivas; cabeçalhos de base atualizados; "PR própria ainda não aberta" e "render real não executado" marcados como superados (D2/PR #53) |
| `docs/README.md` | Entrada central | propria | vigente | adendo I-016F + duas linhas de fonte canônica |
| `docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md` | Runbook HF-001 | propria | vigente + nota datada | correção: o env.sh commitado **não** sobrescreve HOME/USERPROFILE (a regra de não fazer source interativo permanece pelos demais exports) |

Nenhum documento existente foi movido; contradições receberam nota datada sem apagar o
registro original. Dumps Crashpad, patch temporário do env.sh (worktree i015), logs e a
entrega demo permanecem em `.workspace/` — **não sincronizam por Git**; preservação e
descarte exigem autorização do titular.

## 16. Adendo — BK-001: preservação pré-formatação e restauração (08/12/2026)

Rodada da missão **MKT-BACKUP-01** na branch `docs/restauracao-pos-formatacao-2026-12-08`
(worktree `<RAIZ>/.workspace/worktrees/restore-doc`, base `origin/main` `6568f5fe`, merge da
PR #57). A missão preserva, integra documentação e comprova recuperação; **não formata o
computador** e **não abre funcionalidade nova**.

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` | Restauração da estação: 24 itens com caminhos portáveis (`<RAIZ>`), camadas de preservação, refs `backup/*` com SHAs, hashes do bundle, ambiente (deps, builds, FFmpeg, pin do motor), segredos por nome, backup de trabalhos do Studio e prova de recuperação | propria | **novo/vigente** | prova feita em clone limpo com números medidos; **não** autoriza formatar nem reinstalar sem decisão |
| `docs/INICIO-AQUI.md` | Porta de entrada única para qualquer sessão/IDE/estação | propria | novo/vigente (integrado da branch `feat/hf-first-01-studio-functional` `f60a960`) | curta por desenho; remete ao índice e ao ESTADO-ATUAL |
| `docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md` | Direção HyperFrames First do Video Studio | propria | novo/vigente (integrado da mesma branch) | registro de intenção; **não** homologa código |
| `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | Inventário KEEP/DELEGATE/UNVERIFIED e fases 1–4 | proposta | novo/vigente (integrado da mesma branch) | **plano, não execução**; base pinada `6568f5fe` |
| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Estado, fila e retomada da BK-001 | propria | vigente | seções aditivas BK-001 no topo; cabeçalhos de base atualizados para `6568f5fe`; seções I-016F e anteriores preservadas como registro de rodada |
| `docs/README.md` | Índice central | propria | vigente | base do índice re-pinada; 4 linhas de fonte canônica + adendo das integrações #41/#50/#52–#57 |
| `<RAIZ>/.workspace/logs/pre-format-backup/05-MANIFESTO-PRESERVACAO.json` | Manifesto legível por máquina da preservação (refs, SHAs, fsck, bundle, auditoria de 47 branches) | transitório | local | gerado por comando, não à mão; **não versionado** — a versão versionada desta informação é a seção BK-001 do ESTADO-ATUAL |
| `backup/*-2026-12-08` (13 refs remotas) | Snapshots de estados sujos, índices, heads órfãos e evidências | n/a (refs) | publicado | lidas por `git ls-remote`; não são branches de trabalho e não devem ser mescladas |
| `preservacao/2026-12-08/` no branch `backup/pre-format-2026-12-08` | 2.572 arquivos de logs/Studio/arquivos de missão + `MANIFESTO.sha256` + `EXCLUIDOS.md` | propria | publicado (preservação) | o número do cabeçalho de `EXCLUIDOS.md` (2.551) é anterior às últimas inclusões; canônico = 2.572 |

Nesta rodada nenhum documento foi movido ou apagado; as correções de registro (scripts `hf.sh`
existentes, ferramentas de estação inexistentes, artefato de smoke de procedência desconhecida
desclassificado) entraram como nota datada no ESTADO-ATUAL. O bundle de 117 MB e os volumes
excluídos permanecem **somente neste computador** e seguem `PENDENTE DE BACKUP EXTERNO`.

## 17. Adendo — BK-002: consolidação final e dossiê da missão (09/12/2026)

Rodada **MKT-BACKUP-01B**, base `origin/main` `b8156c7b` (merge da PR #61, 2026-12-09T03:50:59Z).
Nenhum documento foi movido ou apagado; as correções de contagem entram como nota datada.

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/operacao/MKT-BACKUP-01/README.md` | Índice do dossiê da missão | propria | novo/vigente | aponta para os relatórios abaixo |
| `docs/operacao/MKT-BACKUP-01/06-RELATORIO-SEGURANCA.md` | Auditoria de credenciais, dados pessoais e superfície do repositório | propria | novo/vigente | cópias **sanitizadas**; originais em `<RAIZ>/.workspace/logs/pre-format-backup/` |
| `docs/operacao/MKT-BACKUP-01/07-COMMITS-E-PUSHES.md` | Refs publicadas, merge e contenção das branches locais | propria | novo/vigente | evidência por `git ls-remote`, nunca por mensagem de push |
| `docs/operacao/MKT-BACKUP-01/08-PULL-REQUESTS-E-MERGES.md` | PR #61 e estado das demais 59 PRs | propria | novo/vigente | #34 e #35 permanecem com CI vermelho |
| `docs/operacao/MKT-BACKUP-01/09-RESULTADOS-TESTES.md` | CI, prova de recuperação, manifestos e bundles | propria | novo/vigente | números medidos, não estimados |
| `docs/operacao/MKT-BACKUP-01/10-VERIFICACAO-RECUPERACAO.md` | Recuperação medida em clone limpo independente | propria | novo/vigente | inclui a reverificação após o merge da PR #61 |
| `docs/operacao/MKT-BACKUP-01/11-PENDENCIAS-FORMATACAO.md` | Bloqueios, decisões do titular e auditoria de perda | propria | novo/vigente | veredito **GO PARCIAL — BACKUP INCOMPLETO** |
| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Seções BK-002 no topo | propria | vigente | cabeçalhos de base re-pinados para `b8156c7b`; seções BK-001 e anteriores preservadas |
| `docs/INICIO-AQUI.md` | Porta de entrada de continuidade | propria | vigente | base re-pinada para `b8156c7b`; comparações de branch reconferidas por ancestralidade; ponteiro para o dossiê e para a fila BK-002 |
| `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | Plano da próxima missão de produto | propria | vigente | base re-pinada; nova seção "Estado da integração em 09/12/2026" |
| `docs/README.md` | Índice central | propria | vigente | base do índice re-pinada; *bullet* e linha de tabela do dossiê MKT-BACKUP-01 |
| `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` | Guia de reconstrução da estação | propria | vigente | contagem corrigida para **14** refs `backup/*`; ponta da `main` e da R4.2 atualizadas |
| `backup/*-2026-12-08` (14 refs remotas) | Snapshots de estados sujos, índices, heads órfãos, evidências e dados do Studio | n/a (refs) | publicado | lidas por `git ls-remote`; não são branches de trabalho e não devem ser mescladas |
| `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/` | Pacote externo da missão | transitório | **local** | definido por `PACOTE.sha256` e `inventario-pacote.json`; **não** versionado e **não** copiado para destino externo |

Correções de registro desta rodada: a contagem de refs `backup/*` passa de 13 (medida em 08/12,
correta para aquela data) para **14**, porque `backup/studio-restante-2026-12-08` foi publicada em
09/12; a ponta de `feat/r42-presets-comerciais` citada no guia de restauração era `364f499` e é
`1b2cdbe`; a comparação dessa branch com a `main`, registrada como "0 atrás" em 08/12, passa a **2 atrás** contra a base `b8156c7b` (por `git rev-list --left-right --count`, 09/12). Nenhum valor histórico foi reescrito: as seções BK-001 permanecem como registro da
rodada em que foram escritas.

## 18. Adendo — BK-002: fechamento do destino do pacote (10/12/2026)

Base `origin/main` `b6b1110c82cc` (merge da PR #63), lida por `git ls-remote` em 10/12/2026.
Nenhum documento foi movido ou apagado; a divergência com o relatório final entra como nota
aditiva, sem reescrita.

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md` | Destino autorizado do pacote, conferência no destino, cadeia de bundles e estado da estação | propria | novo/vigente | medições feitas no destino; nenhum teste do projeto executado |
| `docs/operacao/MKT-BACKUP-01/README.md` | Índice do dossiê | propria | vigente | linha do `13-` acrescentada |
| `docs/contexto/ESTADO-ATUAL.md` | Seção de fechamento da BK-002 no topo | propria | vigente | cabeçalho re-pinado para `b6b1110c`; seções anteriores preservadas |
| `docs/contexto/PROXIMOS-PASSOS.md` | Checklist de 09/12 com os dois primeiros itens encerrados | propria | vigente | cabeçalho re-pinado; nota datada no checklist |
| `docs/contexto/HANDOFF.md` | Handoff da rodada | propria | vigente | nova seção no topo |
| `docs/README.md` | Índice central | propria | vigente | base re-pinada; *bullet* e linha de tabela do dossiê |
| `docs/INICIO-AQUI.md` | Porta de entrada de continuidade | propria | vigente | base re-pinada; veredito e destino do pacote atualizados |
| `<RAIZ>/.workspace/logs/bk002-fechamento/` | Evidências brutas desta sessão | transitório | **local** | três JSON; fora do Git |
| `<RAIZ>/.workspace/tmp/bk002-fechamento/` | Scripts de verificação | transitório | **local** | fora do Git; repositório bare de prova removido ao final |
| `<RAIZ>/.workspace/tools/` | Ferramentas portáteis da estação | transitório | **local** | Node v24.24.0 e FFmpeg/FFprobe; origem e versão em `ORIGEM.md`; fora do Git |

Correções de registro desta rodada: o pacote externo medido no destino é o selo **pós-merge**
(4.992 entradas / 440.675.339 bytes / manifesto `c09a21fa…`), posterior ao pacote de 4.947
entradas / `f0187961d896…` citado no relatório final; o bundle 3 existe e a cadeia cobre 87 de 87
heads vivas, ao contrário do que a seção 17 registra. A linha da seção 17 que descreve o pacote
como "não copiado para destino externo" permanece como registro de 09/12 e foi superada pela
decisão do titular de 10/12.

Reconstrução do ambiente (10/12/2026, após o fechamento): `python tools/video_studio.py --check
--json` passou a devolver `ready: true`. Os documentos que descreviam a estação como não restaurada
foram atualizados com a data da reconstrução, preservando o estado medido no momento do
fechamento. Nenhum teste de fumaça, render ou CI foi executado.

## 18-A. Adendo — HF-FIRST-05H/06A integradas e HF-FIRST-05H.1 (14/12/2026)

_(Numeração corrigida pela AUD-01: havia duas seções “## 18”; o conteúdo desta rodada foi
preservado e a anterior continua em “## 18”.)_

Entrada canônica do estado vigente: topo de `docs/contexto/ESTADO-ATUAL.md` (base `9cc023a1` via PR #72; bases anteriores `ef5b6237` PR #71).
| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/hyperframes-criativo/HF-FIRST-05H-RELATORIO-CONSOLIDACAO-OPERACIONAL.md` | Consolidação operacional (limites de IA, fila, versões, saúde, launcher, doctor) | propria | vigente | integrada pela PR #71 (merge `2b447fde`) |
| `docs/hyperframes-criativo/HF-FIRST-06A-LABORATORIO-CRIATIVO.md` | Laboratório sintético A/B/C | propria | vigente | evidências brutas locais em `.workspace/creative-lab/hf06a/` (não versionadas) |
| `docs/hyperframes-criativo/HF-FIRST-05H-MATRIZ-DE-ACEITE.md` | Matriz 3.0 (142 critérios após B49.2 na 05H.1R) | propria | vigente | atualizada na 05H.1/05H.1R só onde houve evidência nova |
| `docs/hyperframes-criativo/HF-FIRST-05H1-RELATORIO.md` | Revisão documental, correção da recuperação, provas de navegador/visuais | propria | vigente | integrada pela PR #72 (merge `c95f5394`); adendo 05H.1R no próprio relatório |
| `docs/hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md` | B49.2 zoom real: mecanismos medidos; PASS com `chrome.tabs.setZoom` em Chromium | propria | vigente | PR #78 integrada (merge `0f8fe0ac`); gate `tools/ci_studio_hf05h1_zoom_proof.py`; Firefox/WebKit sem prova de zoom |
| `docs/hyperframes-criativo/HF-FIRST-06E-RELATORIO.md` | Jornada operacional do Video Studio: F35 (barra 266→140 px) e F36 (`hidden` 2→0) + prova de navegador | propria | vigente | PR Draft #79 (branch `feat/hf-first-06e-studio-operational`); evidência local em `.workspace/logs/hf-night-consolidation/` |
| `docs/contexto/{README,ESTADO-ATUAL,HANDOFF,PROXIMOS-PASSOS}.md` | Ponto central de continuidade | propria | vigente | topo vigente atualizado (base `0f8fe0ac`); histórico preservado |

> **Nota AUD-01 (22/12/2026):** a linha da tabela acima que diz “PR Draft #79” é registro de
> 14/12/2026; a PR #79 foi mesclada em `dadd54cc68bbe31b279943f46a3a7336ea1e4c67` (21/12/2026).
> Estado vigente no topo de [../contexto/ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md).


## 19. Consolidação AUD-01 — inventário classificado (22/12/2026)

**Missão:** `MS-DOC-1001 / AUD-01` (somente documental). **Base:** `main` @
`fd9d228d341e0dafa9dfc53b024253245594cdee` (PR #80 mesclada) + 3 documentos criados nesta
missão. **Escopo:** todos os `.md` próprios versionados, com classificação única; nenhum
documento foi movido ou apagado. Política: [DOCUMENTACAO.md](DOCUMENTACAO.md); hub:
[../README.md](../README.md); continuidade: [../contexto/CONTINUIDADE-ENTRE-IDES.md](../contexto/CONTINUIDADE-ENTRE-IDES.md);
missões: [GESTAO-DE-MISSOES.md](GESTAO-DE-MISSOES.md).

### 19.1 Classes oficiais

| Classe | Qtd. | Definição |
| --- | --- | --- |
| `CANONICO` | 29 | Fonte de verdade vigente do assunto; prevalece sobre resumos. |
| `COMPLEMENTAR` | 81 | Guia, template, registro editorial ou material de apoio que não contradiz a fonte canônica. |
| `HISTORICO` | 197 | Registro datado de rodada/aceite/auditoria/decisão; preservado, não é estado vigente nem autorização. |
| `DESATUALIZADO` | 2 | Descreve estado/plano superado; mantido no caminho com aviso e pendente de consolidação. |
| `DUPLICADO` | 2 | Conteúdo idêntico a outro documento (hash SHA-256 igual); não é fonte independente. |
| `CONFLITANTE` | 7 | Contradiz regra ou índice vigente; preservado sem edição, registrado como pendência. |
| `REFERENCIA_TECNICA` | 37 | Documentação técnica de módulo/runtime/contrato, consumida por código ou operação. |
| `PENDENTE_DE_REVISAO` | 8 | Não é possível decidir com segurança se está vigente, obsoleto ou conflitante sem revisão futura. |

### 19.2 Contagem por classe (363 documentos próprios)

| Classe | Documentos |
| --- | --- |
| `CANONICO` | 29 |
| `COMPLEMENTAR` | 81 |
| `HISTORICO` | 197 |
| `DESATUALIZADO` | 2 |
| `DUPLICADO` | 2 |
| `CONFLITANTE` | 7 |
| `REFERENCIA_TECNICA` | 37 |
| `PENDENTE_DE_REVISAO` | 8 |
| **Total** | **363** |

Cobertura: 360 `.md` próprios já versionados em `fd9d228d` (inclui 19 devlogs versionados em
`.workspace/devlogs/`; sem eles, 341) + 3 novos na AUD-01 (`CONTINUIDADE-ENTRE-IDES.md`,
`GESTAO-DE-MISSOES.md`, `PROVA-RETOMADA-AUD-01.md`). Conferido pelo Apêndice A e por
`python tools/validate_docs.py`.

### 19.3 Decisões de consolidação

- **Centralização por índice e classificação, sem movimentação física.** `docs/README.md` é
  o hub oficial; fontes canônicas continuam nos caminhos atuais. Motivos: consumidores de
  código dependem de caminhos (seção 4), links relativos e âncoras permanecem válidos, e
  mover/apagar exigiria autorização própria. Caminhos antigos → novos: **nenhum**.
- **Dependências de caminho preservadas** (seção 4): `contexto_projeto.md` →
  `tools/devlog_sync.py`; `05-review-portal/README.md` (gerado); `docs/rastreio-utm.md` e
  `docs/analytics-utm-playbook.md` (mensagens de ferramentas); `docs/planejamento/TEMPORAL-01-*.md`
  (filtro de CI); `AGENTS.md`, `CLAUDE.md`, `docs/designs/{README,SITEMAP,GUIA-EGM}.md` →
  `tools/verify_egm_install.py`; `templates/*/AGENTS.md|CLAUDE.md` (carregados por IDEs nos
  templates). Nada disso foi movido ou editado para acomodar limpeza visual.
- **Histórico preservado com fronteira explícita.** Nos três documentos de contexto,
  `ESTADO-ATUAL.md`, `HANDOFF.md` e `PROXIMOS-PASSOS.md`, a zona vigente termina no marcador
  `AUD-01: FIM-DO-ESTADO-VIGENTE`; abaixo dele ficam as rodadas anteriores (incluindo a
  antiga afirmação “PR #80 Draft”, agora histórica e superada pelo merge `fd9d228d`). Em
  `docs/contexto/CONTINUIDADE-HF004-OUTRA-IDE.md`, `PROMPT-RETOMADA-HF004.md` e
  `docs/hyperframes-criativo/HANDOFF.md`, banners datados indicam o protocolo e o estado
  vigentes. `docs/INICIO-AQUI.md` foi reconciliado (base `fd9d228d`, PR #79/#80 mescladas).
- **Conflitos e duplicidades não foram corrigidos por reescrita.** Os quatro arquivos
  `templates/story_reel_vertical/{AGENTS,CLAUDE}.md` e
  `templates/youtube_horizontal/{AGENTS,CLAUDE}.md` têm SHA-256 idêntico entre si e mantêm
  política pré-VIDEO CLEAN (legendas queimadas + SRT), conflitante com MKT-VIDEO-002: dois
  ficam como `CONFLITANTE` e dois como `DUPLICADO`, sem edição (pendência P-07). Os cinco
  `tenants/*/campaigns/README.md` são `CONFLITANTE` (índices incompletos). Os documentos
  R4.2, o backlog criativo, `TEMPORAL-02` e o checklist de decisões ficam
  `PENDENTE_DE_REVISAO`; `docs/hyperframes-criativo/README.md` e
  `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` ficam `DESATUALIZADO`.
- **Ausência de relatório próprio da HF-FIRST-06F:** não há arquivo dedicado em
  `docs/hyperframes-criativo/`; o estado daquela frente está no topo de `ESTADO-ATUAL.md` e
  no histórico da PR #80. Registrado como pendência P-08, sem inventar relatório.

### 19.4 Terceiros, gerados e locais (fora do inventário de `.md` próprios)

| Conjunto | Tratamento |
| --- | --- |
| `.agents/skills/**`, `.agents/plugins/egm/**`, `.agents/plugins/marketplace.json` | **Terceiros** (bundle EGM/upstream); não reorganizar, não contar como documentação própria. `AGENTS.md`/`CLAUDE.md` só referenciam. |
| `node_modules/`, `platform/dist/`, `tools/studio/frontend/dist/`, caches `.hyperframes/` | Gerados/dependências não versionados; fora do inventário. |
| `.workspace/logs/`, `.workspace/tmp/`, `.workspace/archives/`, `.workspace/worktrees/`, `.workspace/creative-lab/`, `.workspace/tools/`, `.workspace/clones/` | **Locais por estação**, ignorados pelo Git (exceto os 19 devlogs versionados de propósito em `.workspace/devlogs/`). Não sincronizam; o inventário registra os caminhos citados nos documentos e evidências, sem copiar segredos. |
| `.workspace/archives/aud-01/20261222-0902/` | Backup local da AUD-01 (47 itens, `manifesto.json`, `SHA256SUMS.txt`, `verificacao.json`); originais não alterados. |
| `.abacusai/` | Configuração local privada da estação (não versionada); excluída do backup e não inventariada; nenhum segredo copiado. |
| Arquivos gerados de campanha/portal/calendário | Preservados nos caminhos; só mudam pelo gerador (`tools/publish_pack.py`, `tools/review_dashboard.py`, `tools/campaign_calendar.py`). |

## Apêndice A — Inventário classificado completo (AUD-01)

Todos os `.md` próprios versionados considerados na base `fd9d228d` mais os três criados na
AUD-01 (363 linhas, uma por documento). A coluna **Classe** usa exclusivamente as oito
classes da seção 19.1; a coluna **Observação** registra dependência de caminho, geração,
conflito ou pendência quando aplicável.

| Caminho | Classe | Observação |
| --- | --- | --- |
| `.github/PULL_REQUEST_TEMPLATE.md` | COMPLEMENTAR | Template do GitHub; preservado no caminho exigido pela plataforma. |
| `.github/RELEASE_TEMPLATE.md` | COMPLEMENTAR | Template do GitHub; preservado no caminho exigido pela plataforma. |
| `.workspace/devlogs/etapa5-agente1.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente1b.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente2.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente2b.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente3.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente4.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente5.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente6.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente7.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente8.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa5-agente9.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente1.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente2.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente3.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente4.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente5.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente6.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente7.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `.workspace/devlogs/etapa6-agente8.md` | HISTORICO | Devlog versionado de propósito (consolidação via tools/devlog_sync.py); exceção documentada. |
| `00-briefings/README.md` | COMPLEMENTAR | Guia/template de briefing de campanha. |
| `00-briefings/TEMPLATE-BRIEFING.md` | COMPLEMENTAR | Guia/template de briefing de campanha. |
| `00-briefings/campanhas/NS-001/ADAPTACAO-CANAIS-E-UTM.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/AUDITORIA-EDITORIAL-2026-11-24.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/AUDITORIA-IDENTIDADE-VISUAL.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/INVENTARIO-CAPTURAS-E-PLANO-GRAVACAO.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/MATRIZ-VERACIDADE-COMERCIAL.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/NS-001-PACOTE-DE-APROVACAO-EDITORIAL.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/PLANO-CONTINUIDADE-PRODUCAO.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/PLANO-PRODUCAO-VIDEO-STUDIO.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/REGISTRO-APROVACAO-2026-11-24.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/VALIDACAO-EXECUCAO-2026-11-05.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/VALIDACAO-FUNCIONAL-AGENDA.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-001/briefing.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-002/NS-002-H02-variacao-carga-cognitiva.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `00-briefings/campanhas/NS-002/briefing.md` | HISTORICO | Briefing e registros editoriais datados de campanha; preservados no caminho. |
| `01-insta-stories/EDITAR_CAPCUT.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `01-insta-stories/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `02-hooks/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `02-hooks/campanhas/NS-001/RECOMENDACAO-HOOK-2026-11-24.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `02-hooks/campanhas/NS-001/hooks.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `02-hooks/campanhas/NS-002/hooks.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `02-reels-shorts/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `02-reels-shorts/demo_link_agendamento/README.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/hf-piloto-001-organizacao-agenda/README.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/hf-piloto-001-organizacao-agenda/direcao-de-cenas.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/APROVEITAMENTO-NS-002.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/PILOTO-NS-001-REELS.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v1/INDICE-ENTREGA.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/INDICE-ENTREGA.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v21/README-v21.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v22/README-v22.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v23/README-v23.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v24/README-v24.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v25/README-v25.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v26/RELATORIO-FINAL.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v27/GUIA-REUTILIZACAO.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v27/RELATORIO-FINAL.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v28/RELATORIO-FINAL.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/legenda-rascunho.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/prova-local/PROVA-LOCAL.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/resultado-03/RELATORIO.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns-001-reels-organizacao-agenda/resultado-03/handoff-publicacao-manual.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/ns002-piloto-01/README.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `02-reels-shorts/r002-agenda-ficticia/README.md` | HISTORICO | Registro/prova editorial datada de campanha ou piloto; não é campanha aprovada automaticamente. |
| `03-roteiros/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `03-roteiros/campanhas/NS-001/roteiro-001.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `03-roteiros/campanhas/NS-001/storyboard-001.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `03-roteiros/campanhas/NS-002/roteiro-001.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `03-roteiros/campanhas/NS-002/stories-001.md` | HISTORICO | Hooks/roteiro/storyboard datados de campanha; histórico editorial. |
| `03-youtube-pdf/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `04-legendas/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |
| `04-legendas/calendario-editorial.md` | COMPLEMENTAR | Gerado por tools/campaign_calendar.py; não editar à mão. |
| `04-legendas/instagram_captions.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `04-legendas/legendas_cards.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-clinica-vital-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-clinica-vital-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-clinica-vital-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/clinica-vital/camp-saas-demo-clinica-vital-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/estudio-flow/camp-saas-demo-estudio-flow-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-marca-salao-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-marca-salao-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-marca-salao-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-ns001-agenda-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-ns001-agenda-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-ns001-agenda-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-meu-salao-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-meu-salao-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-meu-salao-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/meu-salao/camp-saas-demo-meu-salao-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-multitrack-hub-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-multitrack-hub-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-multitrack-hub-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-completo-multitrack-001/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-completo-multitrack-001/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-completo-multitrack-001/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-rateios-002/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-rateios-002/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-rateios-002/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-stems-workflow-003/facebook-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-stems-workflow-003/instagram-reels.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/pacotes-publicacao/multitrack-hub/camp-shorts-stems-workflow-003/youtube-shorts.md` | COMPLEMENTAR | Pacote social gerado por publish_pack; autoPublish:false; não editar à mão. |
| `04-legendas/roteiro_0802_cadastro_profissional.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `04-legendas/roteiro_demo_link_agendamento.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `04-legendas/roteiro_enviar_link.md` | COMPLEMENTAR | Legenda/roteiro editorial complementar; preservar referência publicada. |
| `05-mensuracao/GUIA-MENSURACAO-NS001-NS002.md` | COMPLEMENTAR | Guia de mensuração/validação de destinos (ensaios fictícios declarados). |
| `05-review-portal/README.md` | REFERENCIA_TECNICA | Gerado por tools/review_dashboard.py; não editar à mão; consumido por gates. |
| `06-validacao-destinos/GUIA-VALIDACAO-DESTINOS-NS001-NS002.md` | COMPLEMENTAR | Guia de mensuração/validação de destinos (ensaios fictícios declarados). |
| `AGENTS.md` | CANONICO | Contrato operacional; diretiva EGM e regras preservadas; verificado por tools/verify_egm_install.py (não mover). |
| `CLAUDE.md` | CANONICO | Entrada resumida de IDE; aponta para AGENTS.md; verificado por tools/verify_egm_install.py (não mover). |
| `README.md` | CANONICO | Apresentação curta do repositório; aponta para docs/README.md. |
| `WORKFLOW.md` | CANONICO | Fluxo de marketing e política VIDEO CLEAN (MKT-VIDEO-002). |
| `contexto_projeto.md` | HISTORICO | Devlog acumulativo; alvo padrão de tools/devlog_sync.py (não mover). |
| `contexto_projeto_6.md` | HISTORICO | Snapshot v6 pós-Etapa 13.1; números da base `642f570`. |
| `docs/ARQUIVAMENTO-DE-CAMPANHAS.md` | COMPLEMENTAR | Procedimento de arquivamento de campanhas. |
| `docs/INICIO-AQUI.md` | COMPLEMENTAR | Porta de entrada curta reconciliada na AUD-01; aponta para o protocolo de continuidade. |
| `docs/README.md` | CANONICO | Hub oficial da documentação (consolidado na AUD-01). |
| `docs/analytics-utm-playbook.md` | CANONICO | Playbook de analytics/UTM; consumidor de código depende do caminho (não mover). |
| `docs/arquitetura-fabrica.md` | CANONICO | Arquitetura da fábrica; contagens na base indicada e trechos históricos sinalizados. |
| `docs/auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-PROJETO-2026-11-22.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/CONSOLIDACAO-DOCUMENTAL-2026-11-22.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/RELATORIO-FINAL-N003-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` | HISTORICO | Auditoria/relatório datado; referência histórica, não prova automática do estado. |
| `docs/checklist-decisoes-titular.md` | PENDENTE_DE_REVISAO | Checklist datado (21/11/2026); conferir decisões ainda abertas antes de usar como estado. |
| `docs/contexto/CONTINUIDADE-ENTRE-IDES.md` | CANONICO | Novo na AUD-01; protocolo obrigatório de retomada entre IDEs e estações. |
| `docs/contexto/CONTINUIDADE-HF004-OUTRA-IDE.md` | HISTORICO | Handoff datado da HF-004 (28/11/2026); banner AUD-01; não é protocolo vigente. |
| `docs/contexto/ESTADO-ATUAL.md` | CANONICO | Zona vigente AUD-01 antes do marcador; seções abaixo são histórico preservado. |
| `docs/contexto/HANDOFF.md` | CANONICO | Zona vigente AUD-01 antes do marcador; seções abaixo são histórico preservado. |
| `docs/contexto/PROMPT-RETOMADA-HF004.md` | HISTORICO | Prompt datado da HF-004; banner AUD-01; não é instrução de retomada. |
| `docs/contexto/PROVA-RETOMADA-AUD-01.md` | COMPLEMENTAR | Novo na AUD-01; prova documental simulada em 22/12/2026 (não executada em outra IDE real). |
| `docs/contexto/PROXIMOS-PASSOS.md` | CANONICO | Zona vigente AUD-01 antes do marcador; seções abaixo são histórico preservado. |
| `docs/contexto/README.md` | CANONICO | Índice de contexto; topo vigente AUD-01. |
| `docs/decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md` | CANONICO | Decisão vigente de marca, vídeo, plataforma ou direção do Studio. |
| `docs/decisoes/MKT-PIPELINE-001-pipeline-criativo-modular.md` | HISTORICO | Decisão histórica; nota datada aponta para a fonte vigente (MKT-VIDEO-002/003 ou platform/README). |
| `docs/decisoes/MKT-PLATFORM-001-plataforma-multiprojeto.md` | HISTORICO | Decisão histórica; nota datada aponta para a fonte vigente (MKT-VIDEO-002/003 ou platform/README). |
| `docs/decisoes/MKT-VIDEO-001-producao-modular.md` | HISTORICO | Decisão histórica; nota datada aponta para a fonte vigente (MKT-VIDEO-002/003 ou platform/README). |
| `docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md` | CANONICO | Decisão vigente de marca, vídeo, plataforma ou direção do Studio. |
| `docs/decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md` | CANONICO | Decisão vigente de marca, vídeo, plataforma ou direção do Studio. |
| `docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md` | CANONICO | Decisão vigente de marca, vídeo, plataforma ou direção do Studio. |
| `docs/designs/GUIA-EGM.md` | CANONICO | Guia multi-harness do EGM; verificado por tools/verify_egm_install.py (não mover). |
| `docs/designs/README.md` | CANONICO | Especificações aprovadas EGM; verificado por tools/verify_egm_install.py (não mover). |
| `docs/designs/RODADA-NOTURNA-FLUXO-CAMPANHA-STUDIO.md` | CANONICO | Especificação aprovada do fluxo integrado de provas/Studio/ZIP/backup. |
| `docs/designs/SITEMAP.md` | CANONICO | Índice de designs aprovados; verificado por tools/verify_egm_install.py (não mover). |
| `docs/governanca/CI-E-PRS.md` | CANONICO | Mapa de CI, gates locais e PRs; nota AUD-01 sobre validador local; não executa CI. |
| `docs/governanca/DOCUMENTACAO.md` | CANONICO | Política de manutenção documental; §6 validador local implementado na AUD-01. |
| `docs/governanca/GESTAO-DE-MISSOES.md` | CANONICO | Novo na AUD-01; estados de missão, critérios e pendências (P-01 a P-09). |
| `docs/governanca/MAPA-DOCUMENTAL.md` | CANONICO | Este inventário classificado (seção 19 e Apêndice A); histórico preservado. |
| `docs/guia-finalizacao-externa-capcut-canva.md` | COMPLEMENTAR | Guia operacional de finalização externa. |
| `docs/guia-novo-nicho.md` | COMPLEMENTAR | Onboarding manual de tenant; scaffolder existe com ressalvas. |
| `docs/guia-operacional-titular.md` | CANONICO | Rotina diária/semanal do titular. |
| `docs/guia-painel-video-studio.md` | CANONICO | Guia de operação do Video Studio. |
| `docs/hermes/2026-10-18/BOT-MARCA-SALAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-18/BOT-MULTITRACK-HUB.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-18/GUIA-COMPLETO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-18/PROMPT-PARA-COLAR-NO-HERMES.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-18/README.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/ARTES-E-GITHUB-AUTONOMOS.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/CORRECAO-LINKS-MARCA-SALAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/CORRECAO-LINKS-MULTITRACK-HUB.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/POSTIZ-CONFIGURACAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/PROMPT-BOT-MARCA-SALAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-19/PROMPT-BOT-MULTITRACK-HUB.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/2026-10-22/PROMPT-BOT-MARCA-SALAO.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/hermes/README.md` | HISTORICO | Prompt/configuração datada Hermes/Postiz; regras vigentes em AGENTS.md. |
| `docs/historico/2026-11-02-apresentacao-sistema-salao02.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-02-continuidade-merge-pr-2.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-02-continuidade-merge-pr-3.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-02-continuidade-merge-pr-4.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-12-alinhamento-entre-estacoes-checklist.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-12-governanca-armazenamento-limpeza-branches.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-14-biblioteca-midia-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-14-edicao-gravacoes-cortes-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-14-enquadramento-previa-montagem-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-14-exportacao-multiformato-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-clipes-api-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-conexoes-texto-imagem-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-entrada-mcp-planejamento-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-fila-producao-lote-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-15-modelos-variacoes-aceite.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-24-operacao-resultado-03-ns001.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-27-operacao-resultado-24.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-27-operacao-resultado-25.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/2026-11-27-operacao-resultado-26.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/historico/README.md` | HISTORICO | Aceite/registro de sessão; histórico preservado. |
| `docs/homologacao/n004/NS001-HF-V11-PR-DRAFT.md` | HISTORICO | Registro datado de homologação; histórico. |
| `docs/homologacao/n004/NS001-HF-V11-REVISAO-VISUAL.md` | HISTORICO | Registro datado de homologação; histórico. |
| `docs/hyperframes-criativo/AVALIACAO-V3-V4.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/BACKLOG.md` | PENDENTE_DE_REVISAO | Backlog datado da frente criativa; conferir itens ainda abertos. |
| `docs/hyperframes-criativo/DESIGN-SYSTEM-MOTION.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/DIRECAO-CRIATIVA.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/EVIDENCIAS.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/GUARDRAILS-VISUAIS.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/GUIA-DO-OPERADOR.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/HANDOFF.md` | HISTORICO | Handoff datado da HF-005.2; banner AUD-01. |
| `docs/hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-5-PROPOSTA-PR.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-6-RELATORIO-RECUPERACAO-CI.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-005-RELATORIO-HARDENING.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-02-RELATORIO-HOMOLOGACAO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-02F-RELATORIO-INTEGRACAO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-03-RELATORIO-CRIATIVO-IA.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-03F-RELATORIO-HOMOLOGACAO-REAL.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-03G-RELATORIO-FECHAMENTO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-04-INVENTARIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-04-RELATORIO-MODO-AVANCADO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05F-MATRIZ-DE-ACEITE.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05G-MATRIZ-DE-ACEITE.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05H-MATRIZ-DE-ACEITE.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05H-RELATORIO-CONSOLIDACAO-OPERACIONAL.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05H1-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06A-LABORATORIO-CRIATIVO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06B-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06C-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06D-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/HF-FIRST-06E-RELATORIO.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/INVENTARIO-RECURSOS.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/PLANO-DE-TESTES.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/PROVENIENCIA-MIDIAS-REEL-V4.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/README.md` | DESATUALIZADO | Snapshot HF-005.2; nota AUD-01 no topo aponta o estado vigente; consolidação pendente (P-09). |
| `docs/hyperframes-criativo/REGISTRY-E-COMPONENTES.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/RELATORIO-QUALIDADE-HF004-1.md` | HISTORICO | Relatório/matriz/evidência datada da frente HyperFrames; registro histórico (não é campanha aprovada). |
| `docs/hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md` | HISTORICO | Revisão independente datada da HF-004.2 (28/11/2026); o próprio texto preserva a análise como histórico e aponta o relatório HF-005 como canônico. |
| `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/STORYBOARD-REEL-V4.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/TEMPLATES.md` | REFERENCIA_TECNICA | Contrato/guia/design/referência técnica da frente criativa HyperFrames. |
| `docs/hyperframes-criativo/skills-proprias/brand-visual-compliance/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/campaign-factory/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/creative-director/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/motion-quality-reviewer/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/registry-scout/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/hyperframes-criativo/skills-proprias/storyboard-motion-director/SKILL.md` | REFERENCIA_TECNICA | Skill documental própria da frente criativa (espelho/registro). |
| `docs/migracao-hyperframes/ARQUITETURA-ALVO.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/ATUALIZACOES-E-ROLLBACK.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/CONTRATOS-E-ADAPTADORES.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/CRITERIOS-DE-ACEITE.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/CRONOLOGIA-OPERACOES.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/DECISOES-E-CONFLITOS.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/EVIDENCIAS.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/HF-006-HANDOFF.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/HF-006-RELATORIO-CONSOLIDACAO.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/INVENTARIO-DOCUMENTAL.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/INVENTARIO-FUNCIONAL.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/MATRIZ-DE-MIGRACAO.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/PLANO-DE-EXECUCAO.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/README.md` | COMPLEMENTAR | Entrada da documentação de migração HyperFrames (HF-001). |
| `docs/migracao-hyperframes/RELATORIO-MASTER.md` | HISTORICO | Relatório/cronologia/evidência datada da migração HyperFrames (HF-001/HF-006). |
| `docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md` | REFERENCIA_TECNICA | Arquitetura/contrato/runbook técnico da migração HyperFrames (HF-001). |
| `docs/operacao/MKT-BACKUP-01/06-RELATORIO-SEGURANCA.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/07-COMMITS-E-PUSHES.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/08-PULL-REQUESTS-E-MERGES.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/09-RESULTADOS-TESTES.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/10-VERIFICACAO-RECUPERACAO.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/11-PENDENCIAS-FORMATACAO.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/MKT-BACKUP-01/README.md` | HISTORICO | Dossiê datado MKT-BACKUP-01/01B; histórico sanitizado. |
| `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` | COMPLEMENTAR | Procedimento operacional de estação (restauração/runbook Windows); não autoriza execução. |
| `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` | COMPLEMENTAR | Procedimento operacional de estação (restauração/runbook Windows); não autoriza execução. |
| `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | DESATUALIZADO | Plano com base antiga pinada; pendente de revisão na investigação HyperFrames futura (P-04/P-09). |
| `docs/planejamento/R001-changelog.md` | HISTORICO | Changelog datado da revisão R001. |
| `docs/planejamento/R001-formatos-sociais.md` | COMPLEMENTAR | Catálogo de formatos e regras; fonte de código em platform/src/output-profiles/rules.ts. |
| `docs/planejamento/R42-CONTRATO-PRESET.md` | PENDENTE_DE_REVISAO | Documento R4.2 de presets; conferência de aderência pendente (P-09). |
| `docs/planejamento/R42-DRIVER.md` | PENDENTE_DE_REVISAO | Documento R4.2 de presets; conferência de aderência pendente (P-09). |
| `docs/planejamento/R42-FASE-I.md` | PENDENTE_DE_REVISAO | Documento R4.2 de presets; conferência de aderência pendente (P-09). |
| `docs/planejamento/R42-FASE-J.md` | PENDENTE_DE_REVISAO | Documento R4.2 de presets; conferência de aderência pendente (P-09). |
| `docs/planejamento/R42-FASE-N.md` | PENDENTE_DE_REVISAO | Documento R4.2 de presets; conferência de aderência pendente (P-09). |
| `docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md` | COMPLEMENTAR | Especificação do piloto; caminho consumido por workflow CI (não mover). |
| `docs/planejamento/TEMPORAL-02-validacao-de-composition.md` | PENDENTE_DE_REVISAO | PRD/proposta em revisão com fatias integradas; conferir estado atual. |
| `docs/rastreio-utm.md` | CANONICO | Convenções UTM; referência textual consumida por tools/campaign_calendar.py (não mover). |
| `marcas/marcasalao/comfyui/FLUXO-COMPLETO-MARCA-SALAO.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/marcasalao/comfyui/HERMES-POSTIZ.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/marcasalao/comfyui/README.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/marcasalao/posts/2026-10-18-apresentacao-agendamento/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-18-como-funciona-agendamento/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-18-gestao-financeira/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-18-organizacao-agenda-equipe/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-19-escolha-servico-profissional-horario/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-20-antes-de-abrir-organize-o-dia/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-20-atendimento-comeca-com-escuta/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-20-portfolio-fiel-sem-filtros/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-22-cuidados-apos-atendimento-previa/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-22-feedback-que-vira-melhoria-bot/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-22-financeiro-quadrado-v4-aprovado/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-22-imprevistos-avise-com-clareza/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-24-fidelizacao-cliente-recorrente/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-25-servicos-sem-duvidas/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-30-orientacao-chegada-salao/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-10-31-conforto-tambem-e-cuidado/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/marcasalao/posts/2026-11-01-troca-profissional-combinado/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/comfyui/HERMES-POSTIZ-MULTITRACKHUB.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/multitrackhub/comfyui/POSTIZ-LIMPEZA-POS-PUBLICACAO.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/multitrackhub/comfyui/README.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/multitrackhub/identidade-visual/README.md` | COMPLEMENTAR | Runbook/guia de integração de marca (escopo e estação próprios). |
| `marcas/multitrackhub/posts/2026-10-17-apresentacao/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-17-como-funcionam-rateios/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-19-prepare-seu-ensaio/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-20-ajuda-e-contato/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-20-busca-no-catalogo/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-22-nomes-claros-nas-pistas/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-23-assinatura-premium/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-25-controle-mixagem/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-30-previa-30-segundos/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-10-31-ensaie-as-transicoes/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `marcas/multitrackhub/posts/2026-11-01-bpm-tom/README.md` | HISTORICO | Registro histórico de publicação da marca. |
| `memory/common/_rules/referencias-publicadas-recentes.md` | COMPLEMENTAR | Regra de referências publicadas recentes; complementa AGENTS.md. |
| `orchestration/temporal/README.md` | REFERENCIA_TECNICA | README técnico do piloto TEMPORAL-01. |
| `orchestration/temporal/docs/TEMPORAL-02-ELEPHANT-GOLDFISH.md` | REFERENCIA_TECNICA | Registro técnico do piloto Temporal/Elephant-Goldfish. |
| `platform/README.md` | REFERENCIA_TECNICA | README técnico do núcleo TypeScript; fonte técnica do módulo. |
| `renderers/hyperframes/README.md` | REFERENCIA_TECNICA | README técnico do runtime HyperFrames. |
| `renderers/hyperframes/TEMPLATE.md` | REFERENCIA_TECNICA | Template técnico do runtime HyperFrames. |
| `templates/CAMPAIGN_TEMPLATE.md` | COMPLEMENTAR | Template de campanha; regras vigentes em AGENTS.md/WORKFLOW.md. |
| `templates/story_reel_vertical/AGENTS.md` | CONFLITANTE | Política pré-VIDEO CLEAN (“legendas queimadas + SRT”); conflita com MKT-VIDEO-002; não editado (P-07). |
| `templates/story_reel_vertical/CLAUDE.md` | DUPLICADO | Hash SHA-256 idêntico ao AGENTS.md desta pasta e aos demais templates; também conflita com VIDEO CLEAN; não editado (P-07). |
| `templates/youtube_horizontal/AGENTS.md` | CONFLITANTE | Política pré-VIDEO CLEAN (“legendas queimadas + SRT”); conflita com MKT-VIDEO-002; não editado (P-07). |
| `templates/youtube_horizontal/CLAUDE.md` | DUPLICADO | Hash SHA-256 idêntico ao AGENTS.md desta pasta e aos demais templates; também conflita com VIDEO CLEAN; não editado (P-07). |
| `tenants/clinica-vital/campaigns/README.md` | CONFLITANTE | Lista subconjunto das campanhas do tenant; índice incompleto/conflitante, pendência P-07; não editado. |
| `tenants/estudio-flow/campaigns/README.md` | CONFLITANTE | Lista subconjunto das campanhas do tenant; índice incompleto/conflitante, pendência P-07; não editado. |
| `tenants/marca-salao/campaigns/README.md` | CONFLITANTE | Lista subconjunto das campanhas do tenant; índice incompleto/conflitante, pendência P-07; não editado. |
| `tenants/marca-salao/frame.md` | CANONICO | Design system de vídeo do tenant (frontmatter normativo). |
| `tenants/meu-salao/campaigns/README.md` | CONFLITANTE | Lista subconjunto das campanhas do tenant; índice incompleto/conflitante, pendência P-07; não editado. |
| `tenants/multitrack-hub/campaigns/README.md` | CONFLITANTE | Lista subconjunto das campanhas do tenant; índice incompleto/conflitante, pendência P-07; não editado. |
| `tenants/multitrack-hub/frame.md` | CANONICO | Design system de vídeo do tenant (frontmatter normativo). |
| `tools/produce/README.md` | REFERENCIA_TECNICA | Guia/contrato técnico do Video Studio; fonte técnica do módulo. |
| `tools/produce/studio-delivery-verification.md` | REFERENCIA_TECNICA | Guia/contrato técnico do Video Studio; fonte técnica do módulo. |
| `tools/produce/studio-preflight.md` | REFERENCIA_TECNICA | Guia/contrato técnico do Video Studio; fonte técnica do módulo. |
| `tools/produce/studio-work-backup.md` | REFERENCIA_TECNICA | Guia/contrato técnico do Video Studio; fonte técnica do módulo. |
| `tools/render/README.md` | REFERENCIA_TECNICA | README técnico do render local e determinismo. |
| `videos_brutos/README.md` | COMPLEMENTAR | Guia de pasta/formato editorial. |

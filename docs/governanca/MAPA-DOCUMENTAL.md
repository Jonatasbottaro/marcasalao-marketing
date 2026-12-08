# Mapa documental consolidado

> **Adendo 08/12/2026:** [INICIO-AQUI](../INICIO-AQUI.md) é a entrada única para IDEs; [MKT-VIDEO-004](../decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md) é a fonte normativa de HyperFrames First e [FINALIZACAO-HYPERFRAMES-FIRST](../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md) é a prioridade de produto. Preservar caminhos com consumidores e documentos históricos.

Inventário da documentação versionada na base `main` @
`05ca7fa10209c648c5ea9cfb5d8a358214c8c396` (2026-11-22), com categoria, situação, fonte
canônica relacionada e ação desta consolidação. Política de manutenção:
[DOCUMENTACAO.md](DOCUMENTACAO.md). Entrada central: [../README.md](../README.md).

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
| `docs/planejamento/R42-MISSAO-presets-comerciais.md` | Missão R4.2: presets comerciais em 22 fases | proposta | em execução na branch `feat/r42-presets-comerciais` (Fase B concluída em 06/12/2026) | `docs/planejamento/R42-DRIVER.md` | fonte das `instructions` da fila; nada integrado à `main` |
| `docs/planejamento/R42-DRIVER.md` | Contrato do driver local (seleção, trava, evidência, re-semeadura) | propria | vigente para a missão R4.2 | automação agendada R4.2; `.workspace/logs/r42/DRIVER.md` (cópia de execução) | cópia local não sincroniza; alterar as duas juntas |
| `docs/planejamento/R42-CONTEXTO-TECNICO.md` | Contexto técnico verificado (Fase B) e significado canônico de F-P1/F-P2/F-P3 | propria | vigente | Fases C..V da missão R4.2 | registra a divergência de nomenclatura da R4.1 sem editar os materiais históricos |
| `docs/planejamento/R42-AUDITORIA-ARQUITETURA.md` | Auditoria da arquitetura atual (Fase C): matriz dos 20 componentes, duplicações, contratos e decisão de reutilização | propria | vigente | Fases E..V da missão R4.2 | conclusões ancoradas em caminho:linha da branch; revalidar âncoras após mudanças em `tools/` e `platform/` |
| `docs/planejamento/R42-SKILLS-E-USO.md` | Inventário das skills e capacidades existentes (Fase D): tabela Skill\|Aplicação\|Evidência, parametrização já suportada pelo motor e lacunas de procedência | propria | vigente | Fases E, F, I, J, N, O, P, Q, R da missão R4.2 | estende `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md` sem duplicá-lo; âncoras valem para HyperFrames 0.9.103 |
| `docs/planejamento/R42-ARQUITETURA-PRESETS.md` | Desenho da arquitetura de presets (Fase E): camadas E.1–E.6, diagrama, mapa de responsabilidades, decisões com alternativa descartada e confronto com a Fase C | propria | proposta (desenho, não implementado) | Fases F..V da missão R4.2 | deriva de `R42-AUDITORIA-ARQUITETURA.md` e `R42-SKILLS-E-USO.md`; âncoras conferidas em `f69ce7f`; a fixação de schema pedida ao fim da fase foi cumprida em `R42-CONTRATO-PRESET.md` (Fase F) |
| `docs/planejamento/R42-FASE-G.md` | Especificação do primeiro preset implementado na Fase G (`pc-saas-product-showcase` v1.0.0): as 5 cenas de 25 s fixos, os 23 parâmetros e os 5 slots de mídia com limites por campo, os 3 slots obrigatórios, o hash canônico do projeto nativo e os gates técnicos executados | propria | experimental — gates técnicos verdes, sem aprovação do titular e sem render de amostra | Fases H..V da missão R4.2; `presets/pc-saas-product-showcase/1.0.0.json` (realocada da Fase J; antes vivia em `platform/examples/presets/`), `platform/examples/presets/pc-saas-product-showcase.c001.instance.json`, `renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase/` | material de demonstração, não campanha; o hash registrado **não** foi adicionado à allowlist de `tenants/marca-salao/guardrails.json` |
| `docs/planejamento/R42-FASE-H.md` | Registro da camada de parametrização segura da Fase H: produtor puro de variáveis (H.1/H.2/H.4), verificação física de mídia com contenção lexical e recusa de symlink/junction (H.3) e conferência das declarações do projeto nativo (H.5); teto de bytes por tipo de mídia e correção do caminho do projeto nativo registradas | propria | implementada na branch, sem entrega ao motor (Fase K) e sem render | Fases I..V da missão R4.2; `platform/src/preset-variables.ts`, `platform/src/preset-media-verify.ts`, `platform/src/preset-composition-verify.ts`, `platform/src/preset-contract.ts` | fecha nesta camada os códigos `MEDIA_FILE_NOT_CHECKED` e `VARIABLES_NOT_DECLARED_IN_COMPOSITION` do contrato; nenhum arquivo do projeto foi escrito fora de `<RAIZ>` |
| `docs/planejamento/R42-FASE-I.md` | Registro da Fase I (hashes, allowlist e integridade): identificação das cinco entradas da allowlist do tenant com commit de origem e projeção, os dois algoritmos de digest vivos no repositório (adaptador normalizado × Video Studio cru), o modelo `rawSha256`/`contentSha256`, o manifesto de nove origens com metadados voláteis fora do digest e o bloqueio seguro por allowlist | propria | implementada na branch como biblioteca; nenhuma hash acrescentada, nenhuma integração com a fila | Fases J..V da missão R4.2; `platform/src/preset-integrity.ts`, `platform/registry/preset-templates.json`, `renderers/hyperframes/adapter/native-project.mjs`, `tenants/marca-salao/guardrails.json` | `tenants/marca-salao/guardrails.json` segue intocado (regressão testada); `pc-saas-product-showcase` verifica como bloqueado até decisão do titular; nenhum arquivo do projeto foi escrito fora de `<RAIZ>` |
| `docs/planejamento/R42-FASE-J.md` | Registro da Fase J (catálogo de presets): por que o catálogo lê `presets/` em vez de escanear `platform/examples/presets/` ou manter um índice, os nove aspectos da §14 com a fonte de cada um, as listas fechadas de falha/aviso/limitação, a coluna única de hash na saída humana e o deslocamento da definição da Fase G por `git mv` | propria | implementada na branch como módulo de camada baixa mais CLI `content:presets`; uma preset real listada, sem integração com o Studio | Fases K..V da missão R4.2; `platform/src/preset-catalog.ts`, `platform/src/preset-catalog-cli.ts`, `presets/pc-saas-product-showcase/1.0.0.json`, `platform/registry/preset-templates.json`, `tenants/marca-salao/guardrails.json` | `tenants/marca-salao/guardrails.json` segue intocado; `c1efc9a4…` continua fora da allowlist, então a preset se anuncia bloqueada; nenhum nome futuro da §14.1 aparece no catálogo ou no código |
| `docs/planejamento/R42-FASE-K.md` | Registro da Fase K (integração com o Video Studio): por que o Python entra como consumidor da CLI TypeScript em vez de segunda implementação, as cinco rotas e a forma de erro, a área "Modelos comerciais" item a item da §15 (K.1 cartões, K.2 fluxo de criação, K.3 cinco cenas, K.4 reuso da biblioteca, K.5 quatro tipos de prévia, K.6 exportação pela Fila, K.7 mensagens), o que a interface não promete e os dois defeitos de leitura encontrados pela verificação em navegador real | propria | implementada na branch como camada Python de projeção mais módulo de UI; verificada em navegador, sem render, sem PR e sem merge | `tools/studio_presets.py`, `tools/studio/presets.js`, `tools/video_studio.py`, `tools/ci_studio_presets_proof.py`, `docs/planejamento/R42-ARQUITETURA-PRESETS.md` | `tenants/marca-salao/guardrails.json` segue intocado (`guardrailsUnchanged: true` na prova de CI); a exportação continua bloqueada por `TENANT_ALLOWLIST` até decisão do titular; a prova de parametrização completa é a Fase P (risco R-1) |
| `docs/planejamento/R42-FASE-L.md` | Registro da Fase L (persistência e reabertura): por que a identidade do vínculo vive no `work.json` em vez de banco paralelo e o que deliberadamente não é persistido, os nove dados de L.1 com a chave exata, os doze passos de L.2 provados duas vezes (HTTP e navegador real com o servidor reiniciado), as quatro recusas e o que cada uma preserva, a regra de cobertura parcial que impede a edição de apagar cenas não mostradas, a recuperação de L.3 com código e mensagem, e o que fica registrado para a R4.3 | propria | implementada na branch e verificada em navegador real, sem render, sem PR e sem merge | `tools/studio_presets.py`, `tools/studio/presets.js`, `tools/video_studio.py`, `tools/ci_studio_preset_reopen_proof.py`, `tools/ci_studio_preset_reopen_ui_proof.py`, `docs/planejamento/R42-FASE-K.md` | `tenants/marca-salao/guardrails.json` segue intocado (`guardrailsUnchanged: true`); a exportação continua bloqueada por `TENANT_ALLOWLIST` até decisão do titular; o `maxlength` do formulário corta texto fora do limite antes do envio, então a recusa por tamanho só é exercitável pela prova HTTP; recuperação universal de trabalhos órfãos fica para a R4.3 |
| `docs/planejamento/R42-FASE-M.md` | Registro da Fase M (consistência entre fila e exportação): como o motor é escolhido hoje nos cinco pontos da §17 com a linha que decide, por que o motor passa a viver no snapshot congelado em vez de ser inferido da modalidade, a fronteira declarada entre trabalho de modelo comercial (o preset manda e a modalidade alheia é bloqueada com motivo visível) e trabalho comum (a modalidade define o motor), as quatro camadas de recusa que não são fallback e as cinco confirmações de M.3 cada uma no seu teste | propria | implementada na branch e provada por teste unitário, sem render, sem PR e sem merge | `tools/studio_queue.py`, `tools/tests/test_studio_engine_consistency.py`, `tools/studio/presets.js`, `docs/planejamento/R42-FASE-L.md`, `docs/planejamento/R42-FASE-K.md` | `tenants/marca-salao/guardrails.json` segue intocado; `c1efc9a4…` continua fora da allowlist, então a exportação permanece bloqueada; a equivalência visual das duas saídas só se prova com render real nas Fases N/P |
| `docs/planejamento/R42-CONTRATO-PRESET.md` | Contrato formal de `PresetDefinition` v1 e `PresetInstance` v1 (Fase F): campos, limites, códigos de recusa, fronteira schema↔validador, teto de duração derivado do catálogo, CLI e a exceção de pureza registrada | propria | vigente para a v1 da camada de presets | Fases G..V da missão R4.2; `platform/src/preset-contract.ts`, `platform/src/validate-preset.ts`, `platform/schemas/preset-*.schema.json` | documenta o que já está implementado na branch; âncoras `caminho:linha` conferidas na revisão de 06/12/2026 — revalidar após mudanças em `platform/` |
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

# Documentação do Marca Salão Marketing — ponto de entrada central

> **Direção vigente (08/12/2026):** comece em [INICIO-AQUI.md](INICIO-AQUI.md). A decisão [MKT-VIDEO-004](decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md) e o [plano de finalização](planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md) orientam as próximas entregas. As seções históricas abaixo mantêm suas bases e datas.

Este é o **ponto de entrada único** da documentação versionada do projeto, para qualquer
IDE ou agente. Ele não substitui as fontes canônicas: aponta para elas. Regras operacionais
continuam em [AGENTS.md](../AGENTS.md); este índice organiza o resto.

- **Base verificada deste índice:** branch `main`, commit
  `402670164d54a7fdf81e485aa26862ce9080d04f` (2026-12-03, merge da PR #49). Consolidação
  documental da integração em [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md) (seções
  N-001 e Integrações 02–03/12/2026). Bases anteriores deste índice: `f07c1c9a`
  (2026-12-01, merge da PR #38) e `05ca7fa` (2026-11-22, registrada em
  [auditorias/CONSOLIDACAO-DOCUMENTAL-2026-11-22.md](auditorias/CONSOLIDACAO-DOCUMENTAL-2026-11-22.md)).
- **Integração da pilha HyperFrames (01/12/2026):** as PRs #36, #37 e #38 foram **mescladas**
  na `main` nos merge commits `3235d838`, `a9b49a43` e `f07c1c9a`. Os adendos abaixo, escritos
  antes da integração, descrevem o estado de suas branches e **não** o estado da `main`: onde
  dizem "sem merge", "nenhuma PR aberta", "integração não concluída", "#36–#38 seguem Draft"
  ou "workflow ausente da
  branch padrão", isso foi superado. `renderers/hyperframes/` e os seis workflows de CI estão
  na `main`; a proteção da `main` vigora na opção C (sem required checks).
- **Integrações de 02–03/12/2026 (#40, #48, #46, #47, #49):** cinco PRs saíram do estado
  "branch" e entraram na `main`, todas como *merge commit* (sem squash), lidas por
  ancestralidade no Git e pela API: **#40** `a89604c` (02/12 18:05Z, base da N-003),
  **#48** `823d751` (02/12 23:01Z, vivacidade da fila/I-22), **#46** `ffb397a`
  (03/12 03:18Z, HF-006 trilha A), **#47** `4057729` (03/12 11:44Z, consolidação de
  produção HyperFrames) e **#49** `402670164` (03/12 14:25Z, refinamento visual NS-001
  HF v1.1). Consequência documental: o que estes adendos e as auditorias chamam de "Draft",
  "não integrado" ou "base `f07c1c9a`/`a89604c`" foi escrito antes dessas datas e vale como
  registro da rodada, não como estado atual. Nenhuma dessas integrações aprova conteúdo
  editorial nem autoriza publicar, agendar ou implantar: **NS-001 HF v1 segue
  `internal-draft`**.
- **Adendo HF-001 (27/11/2026, branch `codex/hyperframes-core-migration`):** migração do
  motor audiovisual para HyperFrames — ver [migracao-hyperframes/](migracao-hyperframes/README.md)
  e [decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md](decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md).
- **Adendo HF-004.1 (28/11/2026, branch `codex/hyperframes-creative-hf004`):** Creative
  Engine, projeto Reel v4, Studio nativo, seis skills, templates, testes e pacote de
  revisão — ver [hyperframes-criativo/README.md](hyperframes-criativo/README.md) e
  [hyperframes-criativo/HANDOFF.md](hyperframes-criativo/HANDOFF.md).
- **Adendo HF-004.2 (28/11/2026, mesma branch):** rodada **documental** de fechamento da
  estação — cronologia HF-001 → HF-004.2, três achados de revisão independente sem
  correção (RIP-01/02/03), pendências B17–B22 e handoff portátil:
  [migracao-hyperframes/CRONOLOGIA-OPERACOES.md](migracao-hyperframes/CRONOLOGIA-OPERACOES.md),
  [hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md](hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md),
  [contexto/CONTINUIDADE-HF004-OUTRA-IDE.md](contexto/CONTINUIDADE-HF004-OUTRA-IDE.md) e
  [contexto/PROMPT-RETOMADA-HF004.md](contexto/PROMPT-RETOMADA-HF004.md). Sem merge,
  deploy, publicação ou alteração de código de aplicação.
- **Adendo HF-005.4 (29/11/2026, branch `codex/hyperframes-hardening-hf005`):**
  desbloqueio do Chrome/Studio no Windows, guarda de rede revalidada, regressão 486/486,
  CI ainda bloqueado e push normal — ver
  [hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md](hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md).
  Sem merge, deploy ou publicação; aprovações humanas pendentes.
- **Adendo HF-005.5 (29/11/2026, mesma branch):** auditoria do workflow, bloqueio
  Linux/CI, validação Windows e proposta de PR A/B/C — ver
  [hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md](hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md)
  e [hyperframes-criativo/HF-005-5-PROPOSTA-PR.md](hyperframes-criativo/HF-005-5-PROPOSTA-PR.md).
  **Nenhuma PR aberta, nenhum gatilho ativado, integração não concluída.**
- **Adendo HF-005.9 (30/11/2026, mesma branch):** diagnóstico do run `46344488611`,
  correções causais das PRs #36/#37/#38, regressões fast e render completas aprovadas
  localmente, responsividade do Studio e preparação da pilha — ver
  [hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md).
  PRs #36–#38 existem e seguem Draft; CI verde nos SHAs finais das três PRs (10/10, 6/6,
  8/8); H.264 sintético e
  auditoria estrita de mídia bloqueados.
- **Adendo I-016F (05/12/2026, branch `docs/i016f-fechamento-homologacao`):** fechamento
  técnico das homologações I-015/I-016 — render real comprovado em sessão desktop
  interativa (job `e9dbea10e478`, sandbox ativo, VIDEO CLEAN reverificado), patch
  temporário do `env.sh` auditado como **redundante** (não promovido, preservado na
  worktree i015, com teste de regressão), procedimento Windows versionado e riscos
  R1–R7 registrados. Ver
  [auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md](auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md)
  e [operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md](operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md).
  Contextos não interativos seguem **não homologados**; o vídeo demo é prova técnica,
  não campanha aprovada. PR Draft própria; sem merge, deploy ou publicação.
- **Estado técnico consolidado:** [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md).
- **Inventário e situação de cada documento:** [governanca/MAPA-DOCUMENTAL.md](governanca/MAPA-DOCUMENTAL.md).
- **Regras de manutenção documental:** [governanca/DOCUMENTACAO.md](governanca/DOCUMENTACAO.md).
- **CI, gates locais e padrão de Pull Requests:** [governanca/CI-E-PRS.md](governanca/CI-E-PRS.md)
  (template em [.github/PULL_REQUEST_TEMPLATE.md](../.github/PULL_REQUEST_TEMPLATE.md)).

> Números, contagens e comandos abaixo foram reconferidos por leitura de código na base
> indicada. Resultados de testes citados em outros documentos são **históricos**, com data
> e SHA próprios; nada nesta consolidação foi executado.

## 1. Ordem de leitura para retomar o trabalho

1. [AGENTS.md](../AGENTS.md) — contrato operacional: armazenamento em `<RAIZ>`, portabilidade
   entre estações, autorizações de publicação/arte/áudio, memória e handoff obrigatório.
2. [contexto/README.md](contexto/README.md) — procedimento de retomada e fontes por assunto.
3. [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md) — o que está implementado e integrado,
   o que está só em branch, o que é proposta, pendências e evidências.
4. [contexto/PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md) — backlog priorizado, critérios
   de aceite e itens que exigem autorização do titular.
5. [contexto/HANDOFF.md](contexto/HANDOFF.md) — resumo da última tarefa relevante e próxima
   ação segura.
6. O guia canônico do assunto da tarefa (seção 3 abaixo).
7. [WORKFLOW.md](../WORKFLOW.md) — fluxo editorial de marketing e política VIDEO CLEAN (MKT-VIDEO-002).

Antes de implementar qualquer coisa: confira branch, HEAD completo, `git status`, worktrees e
sessões concorrentes; `origin/main` local pode estar desatualizado (fetch/pull exigem
autorização específica). Não trate documento histórico como autorização.

## 2. As quatro frentes do projeto (não misturar)

| Frente | O que é | Fonte canônica |
| --- | --- | --- |
| **Fábrica multi-tenant** | Contratos JSON → render FFmpeg → pacotes → calendário → portal → gates. Publicação sempre manual. | [arquitetura-fabrica.md](arquitetura-fabrica.md) |
| **Video Studio local** | Painel HTTP em `127.0.0.1` para criar/revisar/exportar Vídeo, Carrossel e Motion; biblioteca de mídia; fila; ZIP de entrega. | [../tools/produce/README.md](../tools/produce/README.md) |
| **Editorial de campanhas** | Briefing → hooks → roteiro → legendas → aprovação → publicação manual → mensuração. | [../00-briefings/README.md](../00-briefings/README.md) e documentos da própria campanha |
| **Integrações de marca** | ComfyUI/Postiz/Hermes por marca, com guard de proveniência; escopo e estação próprios. | [../marcas/marcasalao/comfyui/README.md](../marcas/marcasalao/comfyui/README.md), [hermes/README.md](hermes/README.md) |

O núcleo TypeScript (`platform/`) e a orquestração (`orchestration/temporal/`) são
**camadas técnicas internas**: contratos puros e piloto local, sem publicação e sem deploy.
Fontes: [../platform/README.md](../platform/README.md) e
[../orchestration/temporal/README.md](../orchestration/temporal/README.md).

## 3. Fontes canônicas por assunto

| Assunto | Fonte canônica | Observação |
| --- | --- | --- |
| Regras de operação e autorização | [AGENTS.md](../AGENTS.md) | Prevalece sobre qualquer guia; IDEs carregam automaticamente |
| Fluxo de marketing e política VIDEO CLEAN | [WORKFLOW.md](../WORKFLOW.md) | Regra essencial; detalhes de produção nos guias abaixo |
| Estado técnico / integração / pendências | [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md) | Único lugar para "o que está na main" |
| Backlog e critérios de aceite | [contexto/PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md) | Propostas nunca como implementação |
| CI, gates locais e padrão de PRs | [governanca/CI-E-PRS.md](governanca/CI-E-PRS.md) | 6 workflows reais + checklist de PR |
| Retomada entre sessões/estações | [contexto/HANDOFF.md](contexto/HANDOFF.md) | Handoff ≠ autorização |
| Arquitetura da fábrica, gates, lentes, manifests | [arquitetura-fabrica.md](arquitetura-fabrica.md) | Contagens reconferidas na base deste índice |
| Rotina diária/semanal do titular | [guia-operacional-titular.md](guia-operacional-titular.md) | Aprovação, handoff, publicação manual, reparo |
| Operação do Studio (CLI + painel + ZIP) | [../tools/produce/README.md](../tools/produce/README.md) | Inclui multiformato, cortes, Motion, biblioteca |
| Execução Windows do HyperFrames/Studio (procedimento validado) | [operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md](operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md) | Sessão desktop interativa obrigatória para render; diagnóstico Chrome/bash; contextos não interativos não homologados |
| Fechamento das homologações I-015/I-016 (I-016F) | [auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md](auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md) | Render real comprovado, patch env.sh redundante, riscos R1–R7; evidências brutas locais em `.workspace/` |
| Render local / adaptador / determinismo | [../tools/render/README.md](../tools/render/README.md) | Limites de determinismo documentados lá |
| Portal de revisão | [../05-review-portal/README.md](../05-review-portal/README.md) | **Gerado** por `tools/review_dashboard.py`; não editar à mão |
| Calendário editorial e matriz UTM | [../04-legendas/calendario-editorial.md](../04-legendas/calendario-editorial.md) | **Gerado** por `tools/campaign_calendar.py`; não editar à mão |
| Analytics, UTM e rotina semanal | [analytics-utm-playbook.md](analytics-utm-playbook.md), [rastreio-utm.md](rastreio-utm.md) | Métricas do repositório são sintéticas até importação real |
| Mensuração e destinos NS-001/NS-002 | [../05-mensuracao/GUIA-MENSURACAO-NS001-NS002.md](../05-mensuracao/GUIA-MENSURACAO-NS001-NS002.md), [../06-validacao-destinos/GUIA-VALIDACAO-DESTINOS-NS001-NS002.md](../06-validacao-destinos/GUIA-VALIDACAO-DESTINOS-NS001-NS002.md) | Ensaios com dados fictícios |
| Novo tenant/nicho | [guia-novo-nicho.md](guia-novo-nicho.md) | Onboarding manual; scaffolder existe com ressalvas (ver ESTADO-ATUAL) |
| Decisões de arquitetura | [decisoes/](decisoes/) | **Registros históricos de intenção**; estado real no ESTADO-ATUAL |
| Identidades de marca (vigente) | [decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md](decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md) | Marca Salão comercial / Meu Salão experiência+PWA / Studio Bella demonstração; não renomear o PWA |
| Motor audiovisual principal (vigente) | [decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md](decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md) | HyperFrames como motor principal; fábrica preservada como orquestração; FFmpeg fallback; sem fallback silencioso |
| Migração HyperFrames (HF-001) | [migracao-hyperframes/README.md](migracao-hyperframes/README.md) | Inventários, matriz, arquitetura-alvo, contratos, runbook, rollback e evidências da migração |
| Creative Engine e campanha v4 (HF-004.1) | [hyperframes-criativo/README.md](hyperframes-criativo/README.md) | Direção criativa, projeto nativo, Studio, skills, registry, testes, backlog e handoff |
| Cronologia das operações HyperFrames (HF-001 → HF-004.2) | [migracao-hyperframes/CRONOLOGIA-OPERACOES.md](migracao-hyperframes/CRONOLOGIA-OPERACOES.md) | Objetivo, entregas, evidências, commits, bloqueios e encadeamento por rodada |
| Hardening e correções finais (HF-005) | [hyperframes-criativo/HF-005-RELATORIO-HARDENING.md](hyperframes-criativo/HF-005-RELATORIO-HARDENING.md) | RIP-01/02/03 e ACH-01: reprodução, correção, testes, risco residual, itens abertos e handoff |
| Desbloqueio final e prontidão (HF-005.4) | [hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md](hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md) | Chrome/Studio, guarda revalidada, regressão 486/486, CI estruturalmente bloqueado, cache externo e push |
| CI readiness e preparação de integração (HF-005.5) | [hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md](hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md) e [HF-005-5-PROPOSTA-PR.md](hyperframes-criativo/HF-005-5-PROPOSTA-PR.md) | Workflow auditado, Linux indisponível, validação Windows, PR A/B/C, gatilho proposto e rollback; nada integrado |
| Diagnóstico, regressão e pilha de PRs (HF-005.9) | [hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md) | Run causal, correções #36/#37/#38, testes locais, H.264 bloqueado, supply chain e pendências humanas |
| Achados da revisão independente (HF-004.2) | [hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md](hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md) | Análise original RIP-01/02/03 + estado após a HF-005 (RIP-01/03 corrigidos; RIP-02 parcial) |
| Retomada da HF-004 em outra IDE (HF-004.2) | [contexto/CONTINUIDADE-HF004-OUTRA-IDE.md](contexto/CONTINUIDADE-HF004-OUTRA-IDE.md) e [contexto/PROMPT-RETOMADA-HF004.md](contexto/PROMPT-RETOMADA-HF004.md) | Handoff mestre (arquitetura, testes, pendências, artefatos locais) e prompt pronto de retomada |
| Planejamento R001/TEMPORAL | [planejamento/](planejamento/) | Especificações; partes implementadas, partes em revisão |
| Missão R4.2 (presets comerciais) | [planejamento/R42-MISSAO-presets-comerciais.md](planejamento/R42-MISSAO-presets-comerciais.md), [planejamento/R42-DRIVER.md](planejamento/R42-DRIVER.md), [planejamento/R42-CONTEXTO-TECNICO.md](planejamento/R42-CONTEXTO-TECNICO.md), [planejamento/R42-AUDITORIA-ARQUITETURA.md](planejamento/R42-AUDITORIA-ARQUITETURA.md), [planejamento/R42-SKILLS-E-USO.md](planejamento/R42-SKILLS-E-USO.md), [planejamento/R42-ARQUITETURA-PRESETS.md](planejamento/R42-ARQUITETURA-PRESETS.md), [planejamento/R42-CONTRATO-PRESET.md](planejamento/R42-CONTRATO-PRESET.md), [planejamento/R42-FASE-G.md](planejamento/R42-FASE-G.md), [planejamento/R42-FASE-H.md](planejamento/R42-FASE-H.md), [planejamento/R42-FASE-I.md](planejamento/R42-FASE-I.md), [planejamento/R42-FASE-J.md](planejamento/R42-FASE-J.md), [planejamento/R42-FASE-K.md](planejamento/R42-FASE-K.md), [planejamento/R42-FASE-L.md](planejamento/R42-FASE-L.md), [planejamento/R42-FASE-M.md](planejamento/R42-FASE-M.md) | Missão em 22 fases, contrato do driver local (fila, trava, evidência), contexto técnico verificado da Fase B, auditoria da arquitetura da Fase C, inventário de skills e capacidades existentes da Fase D, desenho da arquitetura de presets da Fase E, contrato formal de preset da Fase F (schema, validador, CLI, campos), implementação do primeiro preset na Fase G (`pc-saas-product-showcase` v1.0.0: cenas, parâmetros, slots, gates técnicos e limitações declaradas) e camada de parametrização segura da Fase H (valores como dados, verificação física de mídia, conferência das declarações do projeto nativo) e modelo de integridade da Fase I (as cinco hashes da allowlist do tenant identificadas por projeto e projeção, `rawSha256`/`contentSha256`, manifesto de nove origens com metadados voláteis fora do digest e bloqueio seguro sem acrescentar hash); execução em andamento; e catálogo de presets da Fase J (`content:presets`, projeção de `presets/<id>/<versão>.json` sem índice paralelo, com a preset real listada e o bloqueio de allowlist reportado) e integração com o Video Studio da Fase K (área "Modelos comerciais" sobre o sistema visual existente, cinco rotas de projeção do Python sobre a CLI TypeScript, criação de trabalho pelo diálogo, exportação pela Fila de Produção e erros legíveis, com verificação em navegador real) e persistência e reabertura da Fase L (identidade do vínculo gravada no próprio `work.json` — estado, revisão, data, digest, validação e histórico —, salvamento transacional conferido pela camada TypeScript, edição parcial que não apaga as cenas fora da cobertura, quatro recusas que preservam o arquivo anterior byte a byte e reabertura comprovada com o servidor reiniciado de verdade) e consistência entre fila e exportação da Fase M (motor congelado no snapshot de toda modalidade que produz vídeo, ferramenta derivada desse motor, modalidade de outro motor bloqueada com motivo visível nos trabalhos de modelo comercial e promoção que exige manifesto declarando o motor efetivamente utilizado) na branch `feat/r42-presets-comerciais`, sem PR e sem merge |
| Especificações aprovadas (EGM) | [designs/SITEMAP.md](designs/SITEMAP.md) | Bundle EGM em `.agents/plugins/egm/` (terceiros) |
| Integrações Hermes/Postiz/ComfyUI | [hermes/README.md](hermes/README.md), [../marcas/marcasalao/comfyui/FLUXO-COMPLETO-MARCA-SALAO.md](../marcas/marcasalao/comfyui/FLUXO-COMPLETO-MARCA-SALAO.md) | Escopo por marca e por estação; guards fail-closed |
| Auditorias e consolidações | [auditorias/](auditorias/) | Referência de problemas, não prova automática do estado |
| Prontidão comercial da NS-001 | [auditorias/NS-001-PRONTIDAO-COMERCIAL.md](auditorias/NS-001-PRONTIDAO-COMERCIAL.md) | Bloqueadores B1–Bn da campanha antes de publicação; a classificação B2 foi retificada por [decisoes/MKT-BRAND-001](decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md) e o estado foi atualizado por nota aditiva em 01/12/2026 |
| Arquitetura e duplicações (N-001) | [auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md](auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md) | Mapa de módulos e dependências, três motores, sete perguntas por duplicação, D1–D8 e propostas P1–P6; somente leitura |
| Mídias órfãs e gates (N-001) | [auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md](auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md) | Por que o doctor marca 8 mídias como órfãs, cegueira de extensões, resultado do `release_audit` e inventário de mídia versionada |
| Terceiros e licenças (N-001) | [auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md](auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md) | GSAP/Arimo com hash, histogramas dos 4 `package-lock.json`, FFmpeg e sua licença declarada, gap do `skills-lock.json`, Arial × Arimo e portabilidade residual; sem parecer jurídico |
| Pipeline operacional e alternativas da NS-001 (N-001) | [auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md](auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md) | Matriz das 19 etapas (implementada/integrada/testada/depende de aprovação), verificação dos 5 tenants no mesmo motor, por que o gate reprova na estação e passa no CI, e as alternativas A–D com esforço, risco e impacto comercial; não aprova nem publica |
| Responsividade e acessibilidade do Studio (N-003) | [auditorias/AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md](auditorias/AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md) | Quatro defeitos medidos em Chromium e corrigidos (duplo scroll, painel fixo, checkbox de 13 px, link de 21 px) mais o piso de grade que estourava 320 px; matriz de 7 larguras × 3 abas virou asserção do gate |
| Pipeline HyperFrames e onboarding (N-003) | [auditorias/AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md](auditorias/AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md) | Render real medido (PNG/MP4, `audioStreams=0`), por que os 6 exemplos não rodam fora desta estação e o verde falso do `cmd_prepare`; decisões humanas listadas, nada alterado |
| CI, cadeia de suprimentos e `.workspace` (N-003) | [auditorias/AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md](auditorias/AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md) | Tetos de tempo e `permissions` nos 6 workflows, 21 chamadas de actions por tag mutável, FFmpeg sem digest comparado e os 19 arquivos versionados dentro de `.workspace/` |
| Contratos, schemas e multimarca (N-003) | [auditorias/AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md](auditorias/AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md) | As três camadas de validação (Ajv só em teste, validadores TS escritos à mão, interpretador Python próprio), paridade verificada nos testes de contrato e o vocabulário limitado do interpretador — com a travessa nova `test_10`; inclui por que a contagem do gate `--fast` varia entre execuções |
| QA audiovisual, exportação e resiliência (N-003) | [auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md](auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md) | O que cada tier cobre de fato, por que `run_tests.py` pode aprovar o tier `--render` sem exportar nada (`REQUIRE_RENDER` nunca definido), a cegueira de áudio do `release_audit` medida com MP4 real e a correção que compara arquivo × declaração, e o `failureCode: null` do caminho de exceção |
| Parecer de integração da PR #40 (N-003A) | [auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md](auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md) | Estado lido na API (Draft, `mergeable: clean`, base em dia), **8/8 checks `success` no SHA exato `577f63ab`**, composição medida do diff, procedimento de merge com SHA e método, plano pós-merge, riscos e o que o merge **não** resolve. Nenhuma ação de merge executada |
| **Relatório final da N-003** | [auditorias/RELATORIO-FINAL-N003-2026-12-02.md](auditorias/RELATORIO-FINAL-N003-2026-12-02.md) | Consolidação A–T da missão (GitHub, integração, correções, Studio, HyperFrames, contratos, portabilidade, onboarding, multimarca, campanhas, segurança, licenças, QA, documentação, pendências, homologação, PR, handoff) e a **matriz de prontidão operacional de 23 áreas**. Sem declaração de CI verde e sem autorização de merge/publicação |
| Job preso em `running` (I-005) | [auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md](auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md) | Causa raiz do I-22 (exceção na finalização engolida pelo executor), teste RED, liquidação em runtime por evidência, regressões, limites e incidente de limpeza com junção; **integrado na `main` pela PR #48**, merge `823d751` (02/12/2026) |
| Consolidação técnica e preparação da v1 (I-006) | [auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md](auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md) | Estado da `main`, auditoria das PRs #41/#46/#47/#48/#49, matriz 7×7 de conflitos, grafo de dependências, CI e proteção, checklist v1, backlog P0–P3 e o adendo com a execução da autorização controlada. A **§R** separa o snapshot de 02/12 das integrações efetivamente concluídas em 03/12 (#40/#48/#46/#47/#49/#41), do censo atual de PRs e de onde mora cada evidência; não aprova campanha nem publica |
| Aceites e sessões passadas | [historico/](historico/), [../contexto_projeto.md](../contexto_projeto.md), [../.workspace/devlogs/](../.workspace/devlogs/) | **Histórico**: não alterar resultados retroativamente |
| Contratos por tenant | [../tenants/](../tenants/) + [../schemas/](../schemas/) | Contratos, não documentação genérica |
| Templates de produção | [../templates/CAMPAIGN_TEMPLATE.md](../templates/CAMPAIGN_TEMPLATE.md) | Estrutura de entrega; regras em AGENTS/WORKFLOW |

## 4. O que este índice deliberadamente não faz

- Não copia regras de [AGENTS.md](../AGENTS.md) nem de [WORKFLOW.md](../WORKFLOW.md):
  resume e aponta, para não criar versões independentes das regras.
- Não transforma briefings, hooks, roteiros, legendas e posts em documentação de
  arquitetura: conteúdo editorial permanece nas pastas de campanha.
- Não reorganiza bundles de terceiros em `.agents/` nem edita arquivos gerados
  (`05-review-portal/`, `04-legendas/calendario-editorial.*`, `matriz-utm-consolidada.csv`,
  `02-reels-shorts/deliveries/factory-report.json`) sem identificar o gerador.
- Não promete sincronização automática entre estações: o alinhamento é por Git;
  `.workspace/`, aprovações e mídia local **não** sincronizam.
- Não autoriza implementar backlog, produzir mídia, publicar ou agendar nada.

## 5. Manutenção

Qualquer tarefa que mude contrato, comportamento, contagens ou comandos deve atualizar a
fonte canônica correspondente **na mesma entrega**, conforme
[governanca/DOCUMENTACAO.md](governanca/DOCUMENTACAO.md). Divergência entre documento e
código resolve-se corrigindo o documento para refletir o código verificado — ou registrando
o defeito do código no backlog — nunca reescrevendo a regra para legitimar o defeito.
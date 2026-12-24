# Documentação do Marca Salão Marketing — ponto de entrada central

Este é o **ponto de entrada único e oficial** da documentação versionada do projeto, para
qualquer IDE, agente ou estação. Ele não substitui as fontes canônicas: organiza, classifica
e aponta para elas. Regras operacionais continuam em [AGENTS.md](../AGENTS.md); o fluxo de
produção e a política VIDEO CLEAN, em [WORKFLOW.md](../WORKFLOW.md).

**Base verificada em 23/12/2026 (AUD-02.1 a AUD-02.4B-R1):** `main` e `origin/main` @
`4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da **PR #82** — entrega documental
AUD-01/AUD-01.1/AUD-01.4), que inclui a PR #83 (contratos/integridade de presets,
AUD-01.2/AUD-01.3) em `4524f98a7430e2751dd91ff09292fe00d9cebdee` e o merge da PR #80
(HF-FIRST-06F) em `fd9d228d341e0dafa9dfc53b024253245594cdee`; conferida por
`git fetch origin` nesta estação. A PR #79 (HF-FIRST-06E) foi mesclada antes, em
`dadd54cc68bbe31b279943f46a3a7336ea1e4c67`. O ciclo documental AUD-01 está encerrado
(AUD-01.4 parcialmente concluída na execução original; AUD-01.5 concluída e integrada).
As auditorias **AUD-02.1 (MS-CONTEXT-2001)**, **AUD-02.2 (MS-MEMORY-2002)**,
**AUD-02.3 (MS-TOOLS-2003)**, a revisão **AUD-02.3R (MS-TOOLS-REVIEW-2004)** e a pesquisa
**AUD-02.4A (MS-RESEARCH-2005)** o piloto **AUD-02.4B (MS-PILOT-2006)** e a correção **AUD-02.4B-R1 (MS-PILOT-CI-2007)** foram
concluídas em 23/12/2026 e entregues na branch `docs/aud-02-1-context-inventory`; revisão
humana e PR seguem pendentes. Consolidação registrada em
[contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md),
[contexto/HANDOFF.md](contexto/HANDOFF.md), [contexto/PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md)
e [governanca/GESTAO-DE-MISSOES.md](governanca/GESTAO-DE-MISSOES.md). O inventário
classificado vigente (375 documentos) está em
[governanca/MAPA-DOCUMENTAL.md](governanca/MAPA-DOCUMENTAL.md) (§19 e Apêndice A); o registro
histórico das consolidações anteriores foi preservado em
[governanca/MAPA-DOCUMENTAL-HISTORICO.md](governanca/MAPA-DOCUMENTAL-HISTORICO.md). Conferir
sempre a ponta real no Git: afirmações absolutas sobre merges envelhecem a cada integração.

## 1. Ordem de leitura para retomar o trabalho

1. [AGENTS.md](../AGENTS.md) — contrato operacional: armazenamento em `<RAIZ>`,
   portabilidade entre estações, autorizações, memória e handoff obrigatório.
2. [contexto/CONTINUIDADE-ENTRE-IDES.md](contexto/CONTINUIDADE-ENTRE-IDES.md) — protocolo
   obrigatório de retomada em qualquer IDE/estação (12 passos, precedência, execução,
   encerramento e troca de IDE).
3. [contexto/README.md](contexto/README.md) — fontes por assunto e ordem de leitura do
   contexto.
4. [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md) — estado vigente (AUD-01.1): o que
   está integrado na `main`, o que é local/parcial, pendências e evidências. O histórico das
   rodadas anteriores está em [contexto/ESTADO-ATUAL-HISTORICO.md](contexto/ESTADO-ATUAL-HISTORICO.md).
5. [governanca/GESTAO-DE-MISSOES.md](governanca/GESTAO-DE-MISSOES.md) — estados das
   missões: o que está encerrado, parcial, em auditoria concluída e apenas recomendado.
6. [contexto/PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md) — fila vigente; o histórico
   está em [contexto/PROXIMOS-PASSOS-HISTORICO.md](contexto/PROXIMOS-PASSOS-HISTORICO.md).
7. [contexto/HANDOFF.md](contexto/HANDOFF.md) — próxima ação segura; histórico em
   [contexto/HANDOFF-HISTORICO.md](contexto/HANDOFF-HISTORICO.md); handoff não é autorização.
8. O guia canônico do assunto da tarefa (seção 3 abaixo).
9. [WORKFLOW.md](../WORKFLOW.md) — fluxo editorial de marketing e política VIDEO CLEAN
   (MKT-VIDEO-002).
10. [contexto/PROVA-RETOMADA-AUD-01.md](contexto/PROVA-RETOMADA-AUD-01.md) — prova
    documental simulada de que um agente novo responde às perguntas mínimas de retomada.

Antes de implementar qualquer coisa: descubra `<RAIZ>` com `git rev-parse --show-toplevel`;
confira branch, HEAD completo, `git status`, `git worktree list` e sessões concorrentes.
`origin/main` local pode estar desatualizado; fetch/pull dependem da autorização da tarefa.
Não trate documento histórico como estado atual nem como autorização.

## 2. As frentes do projeto (não misturar)

| Frente | O que é | Fonte canônica |
| --- | --- | --- |
| **Fábrica multi-tenant** | Contratos JSON → render FFmpeg → pacotes → calendário → portal → gates. Publicação sempre manual. | [arquitetura-fabrica.md](arquitetura-fabrica.md) |
| **Video Studio local** | Painel HTTP em `127.0.0.1` para criar/revisar/exportar Vídeo, Carrossel e Motion; biblioteca de mídia; fila; ZIP de entrega. | [../tools/produce/README.md](../tools/produce/README.md) |
| **Motor audiovisual HyperFrames** | Motor principal de composição/render (MKT-VIDEO-003), com adaptador, composições, presets e testes próprios. | [../renderers/hyperframes/README.md](../renderers/hyperframes/README.md) e [decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md](decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md) |
| **Editorial de campanhas** | Briefing → hooks → roteiro → legendas → aprovação → publicação manual → mensuração. | [../00-briefings/README.md](../00-briefings/README.md) e documentos da própria campanha |
| **Integrações de marca** | ComfyUI/Postiz/Hermes por marca, com guard de proveniência; escopo e estação próprios. | [../marcas/marcasalao/comfyui/README.md](../marcas/marcasalao/comfyui/README.md), [hermes/README.md](hermes/README.md) |

O núcleo TypeScript (`platform/`) e a orquestração (`orchestration/temporal/`) são camadas
técnicas internas: contratos puros e piloto local, sem publicação e sem deploy. Fontes:
[../platform/README.md](../platform/README.md) e
[../orchestration/temporal/README.md](../orchestration/temporal/README.md).

## 3. Fontes canônicas por assunto

| Assunto | Fonte canônica | Observação |
| --- | --- | --- |
| **Retomada em IDE/estação nova** | [contexto/CONTINUIDADE-ENTRE-IDES.md](contexto/CONTINUIDADE-ENTRE-IDES.md) e [INICIO-AQUI.md](INICIO-AQUI.md) | Protocolo de 12 passos e atalho de entrada; não autorizam trabalho |
| Regras de operação e autorização | [AGENTS.md](../AGENTS.md) | Prevalece sobre qualquer guia; IDEs carregam automaticamente |
| Entrada resumida de IDE | [CLAUDE.md](../CLAUDE.md) | Espelho enxuto; em divergência prevalece `AGENTS.md` |
| Fluxo de marketing e política VIDEO CLEAN | [WORKFLOW.md](../WORKFLOW.md) | Regra essencial; detalhes de produção nos guias abaixo |
| Estado técnico / integração / pendências | [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md) | Único lugar para “o que está na main” (zona vigente) |
| Missões e seus estados | [governanca/GESTAO-DE-MISSOES.md](governanca/GESTAO-DE-MISSOES.md) | Distingue encerrada, parcial local, verificação parcial, atual e recomendada |
| Backlog e critérios de aceite | [contexto/PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md) | Propostas nunca como implementação |
| Handoff / retomada entre sessões | [contexto/HANDOFF.md](contexto/HANDOFF.md) | Handoff ≠ autorização |
| Inventário e classificação documental | [governanca/MAPA-DOCUMENTAL.md](governanca/MAPA-DOCUMENTAL.md) | Inventário único oficial, classes e histórico preservado |
| Regras de manutenção documental | [governanca/DOCUMENTACAO.md](governanca/DOCUMENTACAO.md) | Inclui o validador `tools/validate_docs.py` |
| Engenharia de contexto (AUD-02.1 a AUD-02.4C) | [engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md](engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md), [engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md](engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md), [engenharia-contexto/AUD-02-3-MCPS-SKILLS-E-AGENTES.md](engenharia-contexto/AUD-02-3-MCPS-SKILLS-E-AGENTES.md), [engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md](engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md), [engenharia-contexto/AUD-02-4A-PESQUISA-TECNOLOGICA.md](engenharia-contexto/AUD-02-4A-PESQUISA-TECNOLOGICA.md), [engenharia-contexto/AUD-02-4B-PILOTO-E-BENCHMARKS.md](engenharia-contexto/AUD-02-4B-PILOTO-E-BENCHMARKS.md), [engenharia-contexto/AUD-02-4B-R1-CORRECAO-CI.md](engenharia-contexto/AUD-02-4B-R1-CORRECAO-CI.md), [engenharia-contexto/AUD-02-4C-ARQUITETURA.md](engenharia-contexto/AUD-02-4C-ARQUITETURA.md) e [engenharia-contexto/DECISOES-CONTEXTO.md](engenharia-contexto/DECISOES-CONTEXTO.md) | Registros datados: inventário, memória/EGM, MCPs/skills, revisão, pesquisa, piloto, correção de CI e consolidação arquitetural (proposta para aprovação, na branch experimental) |
| Proposta arquitetural de engenharia de contexto | [decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md](decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md) | `PROPOSTA_PARA_APROVACAO`; não integrada à `main` |
| CI, gates locais e padrão de PRs | [governanca/CI-E-PRS.md](governanca/CI-E-PRS.md) | Mapa de workflows e checklist; estado de PRs é histórico |
| Arquitetura da fábrica, gates, lentes, manifests | [arquitetura-fabrica.md](arquitetura-fabrica.md) | Contagens do código da base indicada |
| Rotina diária/semanal do titular | [guia-operacional-titular.md](guia-operacional-titular.md) | Aprovação, handoff, publicação manual, reparo |
| Operação do Studio (CLI + painel + ZIP) | [guia-painel-video-studio.md](guia-painel-video-studio.md) e [../tools/produce/README.md](../tools/produce/README.md) | Inclui multiformato, cortes, Motion, biblioteca |
| Restauração da estação após formatação | [operacao/RESTAURACAO-POS-FORMATACAO.md](operacao/RESTAURACAO-POS-FORMATACAO.md) | Caminhos portáveis por `<RAIZ>`; não autoriza formatar |
| Dossiê de preservação (MKT-BACKUP-01/01B) | [operacao/MKT-BACKUP-01/README.md](operacao/MKT-BACKUP-01/README.md) | Relatórios sanitizados; evidências brutas ficam em `.workspace/` |
| Execução Windows do HyperFrames/Studio | [operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md](operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md) | Sessão desktop interativa obrigatória para render |
| Fechamento das homologações I-015/I-016 | [auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md](auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md) | Registro datado; evidências brutas locais em `.workspace/` |
| Render local / adaptador / determinismo | [../tools/render/README.md](../tools/render/README.md) | Limites de determinismo documentados lá |
| Portal de revisão | [../05-review-portal/README.md](../05-review-portal/README.md) | **Gerado** por `tools/review_dashboard.py`; não editar à mão |
| Calendário editorial e matriz UTM | [../04-legendas/calendario-editorial.md](../04-legendas/calendario-editorial.md) | **Gerado** por `tools/campaign_calendar.py`; não editar à mão |
| Analytics, UTM e rotina semanal | [analytics-utm-playbook.md](analytics-utm-playbook.md), [rastreio-utm.md](rastreio-utm.md) | Métricas do repositório são sintéticas até importação real |
| Mensuração e destinos NS-001/NS-002 | [../05-mensuracao/GUIA-MENSURACAO-NS001-NS002.md](../05-mensuracao/GUIA-MENSURACAO-NS001-NS002.md), [../06-validacao-destinos/GUIA-VALIDACAO-DESTINOS-NS001-NS002.md](../06-validacao-destinos/GUIA-VALIDACAO-DESTINOS-NS001-NS002.md) | Ensaios com dados fictícios |
| Novo tenant/nicho | [guia-novo-nicho.md](guia-novo-nicho.md) | Onboarding manual; scaffolder existe com ressalvas (ver ESTADO-ATUAL) |
| Decisões de arquitetura e produto | [decisoes/](decisoes/) | Vigentes: MKT-BRAND-001, MKT-VIDEO-002, MKT-VIDEO-003, MKT-VIDEO-004; as demais são registro histórico |
| Identidades de marca | [decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md](decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md) | Marca Salão comercial / Meu Salão experiência+PWA / Studio Bella demonstração |
| VIDEO CLEAN / narração separada | [decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md](decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md) | Sem áudio, sem legenda narrativa queimada, sem SRT por padrão; narração TXT separada |
| Motor audiovisual principal | [decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md](decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md) | HyperFrames como motor principal; fábrica como orquestração; FFmpeg fallback |
| Direção HyperFrames First no Studio | [decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md](decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md) | Não reconstruir o que o motor oferece; não homologa código |
| Migração HyperFrames (HF-001) | [migracao-hyperframes/README.md](migracao-hyperframes/README.md) | Arquitetura, contratos, runbook, rollback e evidências da migração |
| Relatórios HyperFrames/HF-FIRST | [hyperframes-criativo/README.md](hyperframes-criativo/README.md) | Índice da pasta; relatórios datados (até HF-FIRST-06E) e handoffs; 06F está no topo de `ESTADO-ATUAL.md` (sem relatório dedicado) |
| Estado recente HyperFrames/Studio | [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md) (vigente AUD-01.1) | 06D, 06E, 06F.4 (F/G), preset V2 Compact, PR #78/#79/#80 mescladas; histórico em `ESTADO-ATUAL-HISTORICO.md` |
| Planejamento R001, TEMPORAL e R4.2 | [planejamento/](planejamento/) | Especificações e propostas; R42-* pendem conferência de aderência |
| Especificações aprovadas (EGM) | [designs/SITEMAP.md](designs/SITEMAP.md) | Bundle EGM em `.agents/plugins/egm/` (terceiros) |
| Integrações Hermes/Postiz/ComfyUI | [hermes/README.md](hermes/README.md), [../marcas/marcasalao/comfyui/FLUXO-COMPLETO-MARCA-SALAO.md](../marcas/marcasalao/comfyui/FLUXO-COMPLETO-MARCA-SALAO.md) | Escopo por marca e estação; guards fail-closed |
| Auditorias e consolidações | [auditorias/](auditorias/) | Referência de problemas e evidências datadas; não é prova automática do estado |
| Aceites e sessões passadas | [historico/](historico/), [../contexto_projeto.md](../contexto_projeto.md), [../.workspace/devlogs/](../.workspace/devlogs/) | **Histórico**: não alterar resultados retroativamente |
| Contratos por tenant | [../tenants/](../tenants/) + [../schemas/](../schemas/) | Contratos, não documentação genérica |
| Templates de produção | [../templates/CAMPAIGN_TEMPLATE.md](../templates/CAMPAIGN_TEMPLATE.md) | Estrutura de entrega; regras em AGENTS/WORKFLOW |
| Política de vídeo dos templates | [governanca/MAPA-DOCUMENTAL.md](governanca/MAPA-DOCUMENTAL.md) §19.3 e Apêndice A | Templates alinhados ao VIDEO CLEAN na AUD-01.1 (MKT-VIDEO-002); `CLAUDE.md` convertido em ponte para o `AGENTS.md` da pasta |

## 4. Categorias de `docs/` (hub oficial)

Nenhum documento foi movido na AUD-01. A centralização é por índice, fontes canônicas,
classificação e links; paths com consumidores de código permanecem onde estão.

| Diretório | Conteúdo | Classe predominante |
| --- | --- | --- |
| `docs/contexto/` | Estado vigente, handoff, próximos passos, continuidade entre IDEs, prova de retomada | Canônico (topo) + histórico preservado |
| `docs/governanca/` | Política documental, mapa classificado, gestão de missões, CI/PRs | Canônico |
| `docs/decisoes/` | Decisões de marca, vídeo, plataforma e pipeline | Vigentes canônicas; antigas históricas |
| `docs/designs/` | Especificações aprovadas EGM e sitemap | Canônico |
| `docs/engenharia-contexto/` | Inventários e diagnósticos de engenharia de contexto (AUD-02.x) | Histórico (registro datado de auditoria) |
| `docs/auditorias/` | Auditorias e consolidações datadas | Histórico |
| `docs/migracao-hyperframes/` | Migração HF-001, contratos, runbook e HF-006 | Complementar/técnico e histórico |
| `docs/hyperframes-criativo/` | Relatórios HF-004→06E, matrizes, contratos criativos e skills documentais | Histórico e referência técnica; README pendente de consolidação |
| `docs/operacao/` | Restauração, runbook Windows, dossiê MKT-BACKUP-01 | Complementar (procedimentos) e histórico (dossiê) |
| `docs/planejamento/` | R001, TEMPORAL, Finalização HyperFrames First, R4.2 | Complementar/propostas; R42-* pendente de revisão; Finalização HyperFrames First desatualizado |
| `docs/historico/` | Aceites e registros de sessão | Histórico |
| `docs/hermes/` | Prompts e configurações datadas Hermes/Postiz | Histórico |
| `docs/homologacao/` | Registros de homologação NS-001 | Histórico |
| `docs/fixtures/` | Fixtures técnicas (sem `.md`) | Referência técnica |

## 5. O que este índice deliberadamente não faz

- Não copia regras de [AGENTS.md](../AGENTS.md) nem de [WORKFLOW.md](../WORKFLOW.md): resume e
  aponta para não criar versões independentes.
- Não transforma briefings, hooks, roteiros, legendas e posts em documentação de
  arquitetura: conteúdo editorial permanece nas pastas de campanha.
- Não reorganiza bundles de terceiros em `.agents/` nem edita arquivos gerados
  (`05-review-portal/`, `04-legendas/calendario-editorial.*`, `matriz-utm-consolidada.csv`,
  `02-reels-shorts/deliveries/factory-report.json`) sem identificar o gerador.
- Não promete sincronização automática entre estações: o alinhamento é por Git;
  `.workspace/`, aprovações e mídia local **não** sincronizam.
- Não autoriza implementar backlog, produzir mídia, publicar, agendar, fazer merge ou
  iniciar a próxima auditoria.
- Não mantém inventário paralelo: a classificação oficial de cada `.md` próprio está em
  [governanca/MAPA-DOCUMENTAL.md](governanca/MAPA-DOCUMENTAL.md).

## 6. Manutenção e validação

Qualquer tarefa que mude contrato, comportamento, contagens ou comandos deve atualizar a
fonte canônica correspondente **na mesma entrega**, conforme
[governanca/DOCUMENTACAO.md](governanca/DOCUMENTACAO.md). Divergência entre documento e
código resolve-se corrigindo o documento para refletir o código verificado — ou registrando
o defeito no backlog — nunca reescrevendo a regra para legitimar o defeito.

Antes de entregar alteração documental, rodar:

```bash
python tools/validate_docs.py
python tools/tests/test_validate_docs.py
git diff --check
```

O validador é somente leitura, aceita `--root <caminho>` e verifica links internos,
arquivos referenciados, entradas obrigatórias, integridade do mapa (inclusive divergência
entre inventário e arquivos reais), cadeia de leitura sem ciclo, caminhos de máquina e
segredos em zonas vivas, coerência do registro de missões (missão não encerrada não pode
aparecer como em execução) e ausência de `execution-state.json` usado como comando de
retomada. Ele não depende de número de PR, SHA, data, ID de missão ou contagem fixos; os
testes sintéticos em `tools/tests/test_validate_docs.py` cobrem mudança de PR/SHA/missão,
novo documento, referência histórica legítima e divergências. Documentos históricos são
isentos das regras de estado vivo; um marcador genérico opcional
`<!-- FIM-DO-ESTADO-VIGENTE -->` corta a zona viva (o histórico atual já foi separado em
`*-HISTORICO.md`).

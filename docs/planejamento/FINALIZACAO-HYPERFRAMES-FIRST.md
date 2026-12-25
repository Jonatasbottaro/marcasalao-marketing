# Plano de finalização — HyperFrames First

> **Nota de consolidação (P-09, 25/12/2026):** plano histórico datado de 08–09/12/2026;
> a evolução posterior (HyperFrames `0.10.70`, recuperação audiovisual `HF-FIRST-06F.5`,
> validador independente `tools/validate_hyperframes_visual.py` e propagação de variáveis
> dinâmicas nos presets V2/V2 Compact via CLI e Fila do Studio) consolidou o estado vigente.
> Este documento permanece como registro de planejamento **DESATUALIZADO**, não estado
> vigente nem autorização. Estado atual: [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md);
> inventário: [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19.

08/12/2026, base e comparações reconferidas em 09/12/2026. Base consultada: main `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61); comparação da R4.2: +50 commits exclusivos, 2 atrás. Fonte normativa: [MKT-VIDEO-004](../decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md). Estado abaixo é diagnóstico documental/remoto, não nova execução local.

## Estado da integração em 09/12/2026 (MKT-BACKUP-01B)
Os documentos desta direção — [MKT-VIDEO-004](../decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md), este plano e [INICIO-AQUI.md](../INICIO-AQUI.md) — entraram na `main` pela PR #61 com blob idêntico ao da branch de origem (conferido por `git rev-parse`, não por mensagem de merge). **Nenhum código de HF-FIRST-01 entrou na `main`**: `platform/src/preset-media-verify.ts` não existe na base de 09/12/2026 e `feat/hf-first-01-studio-functional` (`f60a960`) segue classificado como **PRESERVADO_BRANCH_REMOTA — não homologado**. A próxima missão de produto continua sendo HF-FIRST-01, Fase 1 (primeiro fluxo utilizável no Studio), sem retomada de automações.

## Estado em 14/12/2026 (HF-FIRST-05H e HF-FIRST-05H.1 integradas)

Consolidação operacional integrada pela PR #71 (merge `2b447fde`):
limites persistentes de IA, fila idempotente vinculada, recuperação de
rascunho, versões, biblioteca, checklist pré-render, centro de saúde,
launcher endurecido e laboratório criativo sintético 06A (A/B renderizadas
com hashes 2/2; C planejada). A HF-FIRST-05H.1, integrada pela PR #72 (merge
`c95f5394`, com as correções 05H.1R dos findings F-01–F-08), corrige a recuperação de
rascunho (conteúdo/aba), adiciona a tela de comparação de candidatas e
homologa recuperação/comparação/pré-render/visual em Chromium, Firefox e
WebKit; ver
[HF-FIRST-05H1-RELATORIO.md](../hyperframes-criativo/HF-FIRST-05H1-RELATORIO.md).
Estado vigente completo: [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md) (topo).

## Estado em 15/12/2026 (HF-FIRST-06C)

Refinamento visual sobre a candidata C: agenda HD 1080×1920 por estado
(problema/solução/benefício), lockup `MARCA SALÃO` corrigido na fonte e
candidata D sintética renderizada para avaliação humana — ver
[HF-FIRST-06C-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06C-RELATORIO.md).
Sem campanha aprovada.

## Estado em 14/12/2026 (HF-FIRST-06B)

Diagnóstico 06A.1: A/B quase iguais por desenho (duplicação + textos),
fundo listrado = fixture sintética do exemplo, acentos ausentes na autoria
(não no pipeline). Candidata C sintética distinta renderizada e preservada
localmente para avaliação humana — ver
[HF-FIRST-06B-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06B-RELATORIO.md).
Sem campanha aprovada.

## Estado em 13/12/2026 (HF-FIRST-05G)

Finalização técnica em PR: política central de IA com orçamento atômico
(zero chamadas reais na missão), Multitrack HyperFrames homologado
(`frame.md` do tenant + R1 hashes 2/2), 12/12 transições, concorrência
entre sessões, Firefox/WebKit automatizados, baseline de desempenho e
launcher Windows. Cobertura da matriz 2.0: **95,9%** (94/98), sem FAIL de
funcionalidade. Ver
[HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md](../hyperframes-criativo/HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md).
Próxima frente: decisões do titular e HF-FIRST-06.

## Estado em 13/12/2026 (HF-FIRST-05F)

Homologação operacional definitiva integrada pela PR #69 (merge `8e53933e`):
seis transições provadas nas duas marcas, planejamento sem perda silenciosa,
regeneração real aprovada, R1 integral com hashes 2/2 e R2 HyperFrames
bloqueado apenas pela ausência de `frame.md` no tenant Multitrack (decisão
do titular). Cobertura comprovada da matriz: **85,7%**, sem FAIL de
funcionalidade. Ver
[HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md](../hyperframes-criativo/HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md).
Próxima frente: decisões do titular e HF-FIRST-06.

## Estado em 12/12/2026 (HF-FIRST-05)

Os três modos estão **integrados no mesmo trabalho** (`productionMode` +
barra de troca no Planejamento, salvamento parcial validado no servidor,
painéis existentes preservados), integrados pela PR #68 (merge `beb57f26`).
Ver
[HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md](../hyperframes-criativo/HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md).
Próxima frente: revisão/merge da PR Draft e, depois, primeira campanha
(HF-FIRST-06).

## Estado em 12/12/2026 (HF-FIRST-04)

Modo **avançado formalizado** e integrado pela PR #67 (merge `52ddfe16`):
workspace sobre os editores existentes (cenas/timeline por ID estável,
propriedades suportadas, preview com estado honesto, camadas derivadas),
aceite do par criativo com integridade durável (gravação única + replay) e
homologação audiovisual local autorizada a partir de trabalho editado no
modo — com hashes 2/2 conferidos na nova homologação da 04F.1 (a integridade
da entrega original da 04 não pôde ser comprovada retroativamente; registro
mantido). Ver
[HF-FIRST-04-RELATORIO-MODO-AVANCADO.md](../hyperframes-criativo/HF-FIRST-04-RELATORIO-MODO-AVANCADO.md).
Próxima frente: **HF-FIRST-05** (integração dos três modos).

## Estado em 11/12/2026 (HF-FIRST-03G)

Fechamento do Criativo IA: aceite atômico do par, edição/regeneração
parcial, hardening de transporte (redirect cross-origin, chaves `AQ.`) e
homologação real com Gemini — proposta real aceita e renderizada na 03F,
Multitrack real válida e regeneração real barrada pelo guardrail nesta
missão (ver
[HF-FIRST-03G-RELATORIO-FECHAMENTO.md](../hyperframes-criativo/HF-FIRST-03G-RELATORIO-FECHAMENTO.md)).
Próxima frente: **HF-FIRST-04** (modo avançado formal).

## Estado em 11/12/2026 (HF-FIRST-03)

Modo **Criativo IA** implementado **em branch** (ver
[HF-FIRST-03-RELATORIO-CRIATIVO-IA.md](../hyperframes-criativo/HF-FIRST-03-RELATORIO-CRIATIVO-IA.md)):
proposta estruturada estagiada com validação determinística e aceite humano,
reaproveitando `llm_adapter`/Conexões/sugestões do planejamento; provedor
simulado homologado em navegador nas duas marcas, provedor real **não**
chamado. Roadmap: **HF-FIRST-04** modo avançado formal, **HF-FIRST-05**
integração dos três modos, **HF-FIRST-06** primeira campanha (aprovação
comercial do titular).

## Estado em 11/12/2026 (HF-FIRST-02)

Homologação funcional e audiovisual concluída **em branch** (ver
[HF-FIRST-02-RELATORIO-HOMOLOGACAO.md](../hyperframes-criativo/HF-FIRST-02-RELATORIO-HOMOLOGACAO.md)):
jornada guiada aprovada em navegador nas duas marcas, Astryx e clássica
aprovadas, render real do preset sintético com VIDEO CLEAN comprovado
(ffprobe + frames). Defeitos P1/P2 do caminho de planejamento/guiado e do
render de preset corrigidos com regressão. Numeração do roadmap a partir
daqui: **HF-FIRST-03** Criativo IA (levantamento na §Z do relatório; infra
`llm_adapter`/Conexões já existe, modo segue bloqueado sem `STUDIO_LLM_*`),
**HF-FIRST-04** modo avançado formal, **HF-FIRST-05** integração dos três
modos, **HF-FIRST-06** primeira campanha (aprov. comercial do titular).

## Estado em 10/12/2026 (HF-FIRST-01A/B)

Implementado **em branch** `feat/hf-first-01-continuacao` (base `main@b6b1110c`), ainda **não integrado nem homologado**: presets comerciais da R4.2 integrados por cherry-pick seletivo (sem a campanha R4/R4.1, que segue nas PRs #58/#59) e modo **guiado** funcional sobre o Studio existente (contrato `productionMode`, painel passo a passo reaproveitando planejamento/preset/cenas/preview/validação/exportação/persistência). O modo Criativo IA **não** foi implementado (exige `STUDIO_LLM_*`); o Avançado é o Studio atual. Conferir a seção HF-FIRST-01A/B em [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md) para evidências, gates pendentes (render real autorizado, navegador) e rastreabilidade por commit. Esta nota não altera o diagnóstico de 09/12 acima.

## Inventário preliminar
| Área | Decisão | Evidência / condição |
|---|---|---|
| Contratos, brand kits, guardrails, formatos | KEEP | platform/, tenants/, fábrica e regras de marketing |
| Studio, trabalhos, fila, mídia, revisão, exportação | KEEP/SIMPLIFY | tools/video_studio.py, tools/studio/, tools/studio_queue.py; preservar persistência e contratos |
| HF-001 e HF-004 | KEEP/DELEGATE | renderers/hyperframes/, docs/hyperframes-criativo/; reutilizar adaptador e projetos nativos |
| Presets comerciais R4.2 | KEEP | branch publicada; platform/src/preset-*, presets/, tools/studio/presets.js; verificar integração e autorização |
| Variação de textos e mídia | DELEGATE | R42-ARQUITETURA-PRESETS: data-var-text, data-var-src, --variables-file e validação nativa; confirmar no pin |
| Motion, animações, preview, timeline, edição | DELEGATE/SIMPLIFY | inventário HF-004; verificar compatibilidade real do editor e da CLI 0.9.103 |
| Wrappers GSAP próprios e receitas duplicadas | UNVERIFIED/SIMPLIFY | HF-004 registra câmeras próprias e componentes parcialmente adaptados; comparar antes de substituir |
| Seis entry points ad hoc de render e PoCs | LEGACY/DEPRECATE candidato | auditoria N-001; verificar chamadores, contratos, campanhas e autorização antes de retirar |
| FFmpeg/ffprobe, caminho legado | KEEP/LEGACY | fallback explícito, compatibilidade e verificação de entrega |
| Validação comercial, segurança e integridade | KEEP | não confundir com validação técnica nativa |
| Automação Qoder | FREEZE expansão | último relato: QODER-03 pausada, consolidação 00B pendente de relatório; não bloquear desenvolvimento manual isolado por automação não homologada |
| Documentação | SIMPLIFY | entrada única docs/INICIO-AQUI.md, mapa e fontes canônicas; não duplicar nem mover arquivos dependentes |

## Fase 1 — primeiro fluxo utilizável (prioridade)
Base limpa isolada, reconciliar trabalho local R4.2 quando disponível; não refazer o catálogo. Corrigir somente impedimentos ao fluxo. Abrir Studio, selecionar marca e criar/reabrir trabalho, usar composição nativa já autorizada para demo ou preset permitido, apresentar preview, validar, exportar quando autorizado, conferir MP4 sem áudio, narração TXT, manifesto e reabertura. Testar navegador real e dois trabalhos independentes; sem aprovação comercial implícita. Se preset estiver bloqueado por allowlist, usar demo já autorizada ou registrar gate; nunca contornar. Prova real de render sintético exige autorização aplicável. Entregar jornada parcial com limitação explícita se ambiente não permitir render. Não criar segundo editor.

## Fase 2 — criação livre
Reusar HF-004, skills e ponte nativa. Briefing livre com referências -> contexto de marca -> agente autorizado ou handoff manual exportável -> composição nativa -> importação/validação -> mesmo fluxo de revisão/entrega. Não simular integração IA; não exigir provider pago. Manter versão editável.

## Fase 3 — avançado e redução de redundância
Qualificar integração do editor/preview nativo, importação, registry, variáveis e recursos suportados. Classificar componentes com evidência e propor substituições pequenas. Descontinuar somente após equivalência, consumidores verificados, testes, rollback e autorização. Não confundir documentação upstream atual com versão instalada.

## Fase 4 — homologação e release
Reconciliar N.4/N.5 e dependências R4.2, build/readiness, isolamento entre marcas, exportação, segurança, CI, documentação e revisão humana. Separar release técnico, audiovisual, editorial e comercial. Pendências NS-001 (destino/UTM e aprovação) devem ser reconferidas, não tratadas como liberadas. Publicação manual após autorização.

## Protocolo de entrega
Cada IDE inicia pelo índice, confere base e trabalho alheio, usa worktree isolada; um agente proprietário por tarefa. Handoff com SHA, diff, comandos, testes e skips, evidências e próxima ação. Não usar número de relatórios como avanço. Priorizar demonstração funcional sobre novas auditorias amplas. Não modificar main, publicar, ampliar escopo ou reativar automação sem autorização correspondente.

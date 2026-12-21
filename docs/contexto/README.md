# Contexto compartilhado do projeto

Este diretório é o ponto de entrada para continuar o trabalho entre computadores, Codex e outros agentes. O objetivo é recuperar fatos do repositório sem depender de uma conversa anterior.

## Estado vigente (fonte principal — ler primeiro)

Verificado em 21/12/2026 (`main` `dadd54cc` merge da PR #79 — HF-FIRST-06E, barra de trabalho ativa F35/F36; PRs #71/#72/#73/#75/#76/#77/#78/#79 integradas):

| Assunto | Fonte de verdade |
|---|---|
| Estado atual do projeto / SHA de referência | **Topo vigente de [ESTADO-ATUAL.md](ESTADO-ATUAL.md)** (seções abaixo são histórico preservado) |
| Como retomar agora | **Topo vigente de [HANDOFF.md](HANDOFF.md)** |
| Próxima ação | **Topo vigente de [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md)** |
| Missão mais recente | [HF-FIRST-06E-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06E-RELATORIO.md) (jornada operacional do Studio; PR Draft #79) sobre [HF-FIRST-06D-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06D-RELATORIO.md) (transições da ponte + candidata E), [HF-FIRST-05H1R-ZOOM-B49.2.md](../hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md) (B49.2 = PASS, PR #78 integrada), [HF-FIRST-06B-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06B-RELATORIO.md) e a matriz em [HF-FIRST-05H-MATRIZ-DE-ACEITE.md](../hyperframes-criativo/HF-FIRST-05H-MATRIZ-DE-ACEITE.md); [PR #80 (Draft)](https://github.com/Jonatasbottaro/marcasalao-marketing/pull/80) — candidatas F e G renderizadas (06F.4), preset V2 Compact registrado (06F.3) |
| Operação diária do Studio | [guia-painel-video-studio.md](../guia-painel-video-studio.md) (§ Operação profissional 05H/05H.1) |
| Evidências locais não versionadas | `.workspace/creative-lab/hf06a/` (candidatos A/B do lab), `.workspace/creative-lab/hf06b/` (candidata C), `.workspace/creative-lab/hf06d/` (candidata E), `.workspace/logs/hf05h1/` (zoom B49.2) e `.workspace/logs/hf-night-consolidation/` (jornada 06E) — **locais por estação, não sincronizam**; hashes conferem nos registros ao lado dos arquivos |
| Decisões ainda necessárias do titular | Avaliação humana dos candidatos A/B/C/D/E do lab (sem campanha iniciada); aprovação comercial para qualquer campanha (HF-FIRST-06); dispositivo físico para teste em aparelho real |

## Ordem de leitura

0. [../README.md](../README.md): **ponto de entrada central** da documentação, com mapa do
   projeto e fontes canônicas por assunto. Este diretório continua sendo a fonte do estado
   técnico e da retomada.
1. [AGENTS.md](../../AGENTS.md): regras de operação, memória, dados e publicação.
2. [ESTADO-ATUAL.md](ESTADO-ATUAL.md): referência consultada, código integrado, alterações em revisão e pendências.
3. [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md): ordem sugerida de trabalho e critérios de conclusão.
4. [HANDOFF.md](HANDOFF.md): procedimento para conferir a situação real e retomar uma tarefa.
5. [platform/README.md](../../platform/README.md): arquitetura, contratos, comandos e limites do núcleo.
6. [WORKFLOW.md](../../WORKFLOW.md): fluxo de produção e política VIDEO CLEAN (MKT-VIDEO-002).
7. [orchestration/temporal/README.md](../../orchestration/temporal/README.md): piloto TEMPORAL-01, comandos, evidência medida e limitações.

## Qual fonte consultar

| Informação | Fonte principal |
| --- | --- |
| Regras de operação e autorização | AGENTS.md e pedido atual do titular |
| Identidades de marca (Marca Salão / Meu Salão / Studio Bella) | [../decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md](../decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md) — decisão vigente; não renomear o PWA Meu Salão |
| Contrato e comportamento executável | Código, schemas e testes do commit consultado |
| Conteúdo e estado editorial de uma campanha | Briefing, hooks, roteiro e registros de aprovação da própria campanha |
| Resultado de teste ou CI | Execução identificada por commit, ambiente e link/log |
| Estado técnico consolidado do projeto | ESTADO-ATUAL.md, reconferido no Git e no GitHub |
| Inventário e situação de cada documento | [../governanca/MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) |
| Regras de manutenção documental | [../governanca/DOCUMENTACAO.md](../governanca/DOCUMENTACAO.md) |
| Estado do piloto de orquestração | orchestration/temporal/README.md e docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md |
| Motor audiovisual e migração HyperFrames (HF-001) | [../migracao-hyperframes/README.md](../migracao-hyperframes/README.md) e [../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md) |
| Creative Engine, campanha v4, skills, templates e testes HF-004.1 | [../hyperframes-criativo/README.md](../hyperframes-criativo/README.md), [HANDOFF](../hyperframes-criativo/HANDOFF.md) e [PLANO-DE-TESTES](../hyperframes-criativo/PLANO-DE-TESTES.md) |
| Retomar a HF-004 em outra IDE ou estação | [CONTINUIDADE-HF004-OUTRA-IDE.md](CONTINUIDADE-HF004-OUTRA-IDE.md) (handoff mestre, §J lista os artefatos locais) e [PROMPT-RETOMADA-HF004.md](PROMPT-RETOMADA-HF004.md) |
| Achados da revisão independente da HF-004.2 (RIP-01/02/03) | [../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md) e [../hyperframes-criativo/BACKLOG.md](../hyperframes-criativo/BACKLOG.md) (B17–B22) |
| HF-005.3/HF-005.4 — hardening, desbloqueio do Chrome e riscos | [../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md](../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md) e [../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md](../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md) |
| HF-005.5 — CI readiness, bloqueio Linux e proposta de PR | [../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md](../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md) e [../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md](../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md) |
| HF-005.9 — diagnóstico de CI, regressão ampliada e pilha #36/#37/#38 | [../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md) |
| Sequência das operações HF-001 → HF-004.2 | [../migracao-hyperframes/CRONOLOGIA-OPERACOES.md](../migracao-hyperframes/CRONOLOGIA-OPERACOES.md) |
| Próxima tarefa | PROXIMOS-PASSOS.md, confrontado com as branches existentes |
| Publicações e rascunhos atuais | Estado remoto real, consultado quando a tarefa envolver conteúdo |

ESTADO-ATUAL.md concentra os fatos técnicos que mudam. Os outros arquivos apontam para ele, em vez de copiar hashes, contagens de testes e situações de PR. O resumo editorial aponta para os documentos da campanha; não é um registro de aprovação.

## Organização do projeto

O repositório reúne quatro frentes:

- fluxo editorial de campanhas: evidência funcional, briefing, hook, roteiro e revisão;
- produção e integrações específicas das marcas em marcas/ e ferramentas existentes;
- núcleo reutilizável em platform/, que recebe dados dos projetos e valida contratos;
- orquestração experimental em orchestration/temporal/, que roda o piloto TEMPORAL-01 sem alterar o núcleo.

A existência dos fluxos anteriores não significa que estejam integrados ao novo núcleo. Marca, domínio, tema e regras comerciais pertencem ao projeto consumidor; a implementação compartilhada deve continuar independente deles.

## Decisões arquiteturais

| Registro | Tema |
| --- | --- |
| [MKT-VIDEO-001](../decisoes/MKT-VIDEO-001-producao-modular.md) | Conteúdo separado da tecnologia de renderização |
| [MKT-PLATFORM-001](../decisoes/MKT-PLATFORM-001-plataforma-multiprojeto.md) | Núcleo reutilizável e configuração por projeto |
| [MKT-PIPELINE-001](../decisoes/MKT-PIPELINE-001-pipeline-criativo-modular.md) | Beats, direção visual, assets, áudio e adaptadores independentes |
| [MKT-VIDEO-002](../decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md) | VIDEO CLEAN: vídeo sem áudio, sem legenda queimada, narração TXT separada |
| [MKT-VIDEO-003](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md) | HyperFrames como motor audiovisual principal (HF-001); fábrica preservada; FFmpeg fallback |

Essas decisões registram o contexto e o escopo da sua criação. Expressões históricas como “Implementação: não iniciada” não descrevem sozinhas o estado do código hoje. Consulte ESTADO-ATUAL.md para saber quais partes já existem e em qual referência.

## Como manter este contexto

- Atualize o estado após uma integração, mudança de contrato ou validação relevante.
- Registre a data, a referência do código e a evidência; diferencie observado, relatado e ainda não verificado.
- Confira merged e o conteúdo efetivamente integrado antes de declarar uma PR concluída na main.
- Preserve registros históricos. Corrija um fato desatualizado no documento ativo sem inventar execução ou aprovação.
- Relatórios de testes comprovam casos exercitados, não equivalência universal nem autorização editorial.
- Credenciais, configurações privadas de dispositivo e transcrições completas não pertencem a este diretório.

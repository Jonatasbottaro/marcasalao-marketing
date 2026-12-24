# Contexto compartilhado do projeto

Este diretório é o ponto de entrada para continuar o trabalho entre computadores, IDEs e
agentes. O objetivo é recuperar fatos do repositório sem depender de uma conversa anterior.
O **hub oficial da documentação** é [../README.md](../README.md); o protocolo obrigatório de
retomada está em [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md).

## Estado vigente (fonte principal — ler primeiro)

Verificado em 23/12/2026 (AUD-02.1 a AUD-02.4B-R1; `main` e `origin/main` @ `4c009a6401d2603ef3c2b832949571db3e004ac6`,
merge da **PR #82** — entrega documental AUD-01/AUD-01.1/AUD-01.4; inclui PR #83 —
contratos/integridade de presets, `4524f98a`; PR #80 — HF-FIRST-06F, 21/12/2026, `fd9d228d`;
PR #79 — HF-FIRST-06E mesclada antes em `dadd54cc…`; PRs #71–#83 integradas). Conferir sempre
a ponta real no Git: afirmações absolutas sobre merges envelhecem a cada integração.

| Assunto | Fonte de verdade |
|---|---|
| Estado atual do projeto / SHA de referência | **[ESTADO-ATUAL.md](ESTADO-ATUAL.md)** (arquivo vigente; histórico em [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md)) |
| Como retomar agora | **[HANDOFF.md](HANDOFF.md)** e [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md) (histórico em [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md)) |
| Próxima ação | **[PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md)** (histórico em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md)) |
| Estados das missões | [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md): MASTER 03A e 03A.1 encerradas; MASTER 04 parcial local; MASTER 04-R verificação parcial; MASTER 04-R1 auditoria concluída; ciclo documental AUD-01 **encerrado** (AUD-01/01.1/01.2/01.3 com auditoria concluída; AUD-01.4 parcialmente concluída na execução original; AUD-01.5 concluída e integrada); **AUD-02.1** (MS-CONTEXT-2001), **AUD-02.2** (MS-MEMORY-2002), **AUD-02.3** (MS-TOOLS-2003), **AUD-02.3R** (MS-TOOLS-REVIEW-2004) e **AUD-02.4A** (MS-RESEARCH-2005) **AUD-02.4B** (MS-PILOT-2006), **AUD-02.4B-R1** (MS-PILOT-CI-2007) e **AUD-02.4C** (MS-ARCH-CONTEXT-2008) com **auditoria concluída na branch experimental** (não integrada à `main`); entregues nas branches documental e de experimento |
| Relatórios recentes da frente HyperFrames | [HF-FIRST-06E-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06E-RELATORIO.md), [HF-FIRST-06D-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06D-RELATORIO.md), [HF-FIRST-05H1R-ZOOM-B49.2.md](../hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md), [HF-FIRST-06B-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06B-RELATORIO.md) e matriz em [HF-FIRST-05H-MATRIZ-DE-ACEITE.md](../hyperframes-criativo/HF-FIRST-05H-MATRIZ-DE-ACEITE.md); a HF-FIRST-06F (F/G e preset V2 Compact) está registrada no topo de `ESTADO-ATUAL.md` e na PR #80 mesclada, sem relatório dedicado na pasta |
| Operação diária do Studio | [guia-painel-video-studio.md](../guia-painel-video-studio.md) (§ Operação profissional 05H/05H.1) |
| Evidências locais não versionadas | `.workspace/creative-lab/hf06a/` (candidatos A/B e galeria), `.workspace/creative-lab/hf06b/` (C), `.workspace/creative-lab/hf06d/` (E), `.workspace/logs/hf05h1/` (zoom B49.2), `.workspace/logs/hf-night-consolidation/` (06E), `.workspace/logs/hf-master-04/` (diagnóstico), `.workspace/tmp/hf-master-04/` e `.workspace/tmp/hf-master-04r/` (scripts), `.workspace/archives/aud-01/20261222-0902/` (backup AUD-01 com manifesto e SHA-256), `.workspace/logs/aud021-context/`, `.workspace/logs/aud022-memory/`, `.workspace/logs/aud023-tools/`, `.workspace/logs/aud023r-review/` e `.workspace/logs/aud024a-research/` e `.workspace/logs/aud024b-pilot/` e `.workspace/logs/aud024b-r1/` (evidências sanitizadas das auditorias AUD-02.1 a AUD-02.4B-R1) — **locais por estação, não sincronizam** |
| Pendências registradas na AUD-01/AUD-02.4B-R1 | HTMLs não consolidados (MASTER 04); ausência de F2/G2/H conforme auditoria anterior; defeitos audiovisuais conhecidos de F/G; investigação HyperFrames futura; auditoria de worktrees; engenharia de contexto com inventário na AUD-02.1, memória/AI Memory/EGM na AUD-02.2 e MCPs/skills/agentes/compatibilidade na AUD-02.3 (relatórios em `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md`, `AUD-02-2-MEMORIA-E-EGM.md` e `AUD-02-3-MCPS-SKILLS-E-AGENTES.md`); achados `CTX-TOOLS-001+` e decisões D12–D19 da AUD-02.3; consolidação editorial de documentos históricos/planejamento e decisões do titular; conflitos de template e índices de campanha foram corrigidos (P-07); decisão do titular sobre o órfão `c7c020a0` (PEND-GIT-02); revisão e uso efetivo de `--skip-check` (PEND-AV-01/02); reconciliação de afirmações WCAG históricas (PEND-AV-03); avaliação de checks obrigatórios na `main` (PEND-GIT-01); ver [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4 |
| Matriz consolidada D1–D41 e proposta arquitetural | [DECISOES-CONTEXTO.md](../engenharia-contexto/DECISOES-CONTEXTO.md) (41 códigos → 20 itens consolidados) e [CTX-ADR-001-ENGENHARIA-CONTEXTO.md](../decisoes/CTX-ADR-001-ENGENHARIA-CONTEXTO.md) (`PROPOSTA_PARA_APROVACAO`, branch experimental) |
| Decisões ainda necessárias do titular | Decisões D1–D11 do item 14 do relatório da AUD-02.2 (destino da PR #1; instalar ou não AI Memory; projeto canônico e markers de marca; perfil do servidor; embeddings/LLM; retenção/captura; evolução do EGM e plugin Antigravity; acesso para PR Draft; escopo da próxima auditoria) e D12–D19 da seção 21.2 do relatório da AUD-02.3 (achados `CTX-TOOLS`, lock de skills, EGM no Antigravity, permissões Postiz, trusts das IDEs, registro do MCP do Studio, PR Draft e AUD-02.4) e D20–D26 da seção 16 do relatório da AUD-02.3R (lock, procedência das skills, plugin EGM, autenticação GitHub, trusts, EOL de `.agents/` e escopo AUD-02.4) D27–D34 da seção 24 do relatório da AUD-02.4A D35–D38 da seção 25 do relatório da AUD-02.4B e D39–D41 da seção 19 da AUD-02.4B-R1 (piloto de indexação, memória local, skills fora do lock, autenticação GitHub, vetores, orquestração, interface documental e escopo AUD-02.4B); continuação da frente MASTER 04/HyperFrames; avaliação humana dos candidatos do lab (sem campanha iniciada); aprovação comercial para qualquer campanha; dispositivo físico para teste em aparelho real |

> `ESTADO-ATUAL.md`, `HANDOFF.md` e `PROXIMOS-PASSOS.md` contêm somente a zona vigente. O
> registro histórico das rodadas anteriores foi preservado sem reescrita em
> `ESTADO-ATUAL-HISTORICO.md`, `HANDOFF-HISTORICO.md`, `PROXIMOS-PASSOS-HISTORICO.md` e
> `MAPA-DOCUMENTAL-HISTORICO.md`: menções antigas a PRs em Draft, bases superadas, MASTER 03A
> ativo ou `execution-state.json` como ponto de retomada pertencem àquele registro e **não**
> ao estado atual.

## Ordem de leitura

0. [docs/README.md](../README.md): **hub oficial** da documentação, com mapa do projeto e
   fontes canônicas por assunto.
1. [AGENTS.md](../../AGENTS.md): regras de operação, armazenamento, memória, dados e publicação.
2. [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md): protocolo de retomada entre IDEs
   e estações (12 passos, precedência, execução, encerramento e troca de IDE).
3. [ESTADO-ATUAL.md](ESTADO-ATUAL.md): arquivo vigente com referência, código integrado,
   alterações locais/parciais e pendências.
4. [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md): fila vigente e critérios de conclusão.
5. [HANDOFF.md](HANDOFF.md): resumo da última entrega e próxima ação segura.
6. [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md): estados das missões e
   distinção entre encerrada, parcial, atual e recomendada.
7. [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md): inventário oficial classificado.
8. [platform/README.md](../../platform/README.md): arquitetura, contratos, comandos e limites do núcleo.
9. [WORKFLOW.md](../../WORKFLOW.md): fluxo de produção e política VIDEO CLEAN (MKT-VIDEO-002).
10. [orchestration/temporal/README.md](../../orchestration/temporal/README.md): piloto TEMPORAL-01, comandos, evidência medida e limitações.

## Qual fonte consultar

| Informação | Fonte principal |
| --- | --- |
| Regras de operação e autorização | AGENTS.md e pedido atual do titular |
| Retomar em outra IDE ou estação | [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md), [docs/README.md](../README.md) e [PROVA-RETOMADA-AUD-01.md](PROVA-RETOMADA-AUD-01.md) |
| Identidades de marca (Marca Salão / Meu Salão / Studio Bella) | [../decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md](../decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md) — decisão vigente; não renomear o PWA Meu Salão |
| Contrato e comportamento executável | Código, schemas e testes do commit consultado |
| Conteúdo e estado editorial de uma campanha | Briefing, hooks, roteiro e registros de aprovação da própria campanha |
| Resultado de teste ou CI | Execução identificada por commit, ambiente e link/log |
| Estado técnico consolidado do projeto | ESTADO-ATUAL.md, reconferido no Git e no GitHub |
| Estados das missões | [../governanca/GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) |
| Inventário e situação de cada documento | [../governanca/MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) |
| Regras de manutenção documental | [../governanca/DOCUMENTACAO.md](../governanca/DOCUMENTACAO.md) |
| Estado do piloto de orquestração | orchestration/temporal/README.md e docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md |
| Motor audiovisual e migração HyperFrames (HF-001) | [../migracao-hyperframes/README.md](../migracao-hyperframes/README.md) e [../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md) |
| Relatórios e contratos criativos HyperFrames | [../hyperframes-criativo/README.md](../hyperframes-criativo/README.md) (índice histórico; estado vigente no topo de ESTADO-ATUAL.md) |
| Retomar a HF-004 em outra IDE (registro histórico) | [CONTINUIDADE-HF004-OUTRA-IDE.md](CONTINUIDADE-HF004-OUTRA-IDE.md) e [PROMPT-RETOMADA-HF004.md](PROMPT-RETOMADA-HF004.md) — histórico; use o protocolo vigente |
| Achados da revisão independente da HF-004.2 (RIP-01/02/03) | [../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md) e [../hyperframes-criativo/BACKLOG.md](../hyperframes-criativo/BACKLOG.md) (B17–B22) |
| HF-005 — hardening, desbloqueio do Chrome e riscos | [../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md](../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md), [../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md](../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md) e [../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md](../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md) |
| HF-005.9 — diagnóstico de CI, regressão ampliada e pilha #36/#37/#38 | [../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md) |
| Sequência das operações HF-001 → HF-004.2 | [../migracao-hyperframes/CRONOLOGIA-OPERACOES.md](../migracao-hyperframes/CRONOLOGIA-OPERACOES.md) |
| Próxima tarefa | Topo de PROXIMOS-PASSOS.md, confrontado com as branches existentes |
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
| [MKT-VIDEO-001](../decisoes/MKT-VIDEO-001-producao-modular.md) | Conteúdo separado da tecnologia de renderização (histórico) |
| [MKT-PLATFORM-001](../decisoes/MKT-PLATFORM-001-plataforma-multiprojeto.md) | Núcleo reutilizável e configuração por projeto (histórico) |
| [MKT-PIPELINE-001](../decisoes/MKT-PIPELINE-001-pipeline-criativo-modular.md) | Beats, direção visual, assets, áudio e adaptadores independentes (histórico) |
| [MKT-BRAND-001](../decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md) | Identidades complementares Marca Salão / Meu Salão / Studio Bella (vigente) |
| [MKT-VIDEO-002](../decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md) | VIDEO CLEAN: vídeo sem áudio, sem legenda queimada, narração TXT separada (vigente) |
| [MKT-VIDEO-003](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md) | HyperFrames como motor audiovisual principal (HF-001); fábrica preservada; FFmpeg fallback (vigente) |
| [MKT-VIDEO-004](../decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md) | Direção HyperFrames First no Video Studio; não homologa código (vigente) |

Essas decisões registram o contexto e o escopo da sua criação. Expressões históricas como “Implementação: não iniciada” não descrevem sozinhas o estado do código hoje. Consulte o topo de ESTADO-ATUAL.md para saber quais partes já existem e em qual referência.

## Como manter este contexto

- Atualize o estado após uma integração, mudança de contrato ou validação relevante.
- Registre a data, a referência do código e a evidência; diferencie observado, relatado e ainda não verificado.
- Confira merged e o conteúdo efetivamente integrado antes de declarar uma PR concluída na main.
- Preserve registros históricos. Corrija um fato desatualizado no documento ativo sem inventar execução ou aprovação.
- Atualize [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) quando o estado de uma missão mudar.
- Relatórios de testes comprovam casos exercitados, não equivalência universal nem autorização editorial.
- Credenciais, configurações privadas de dispositivo e transcrições completas não pertencem a este diretório.
- Rode `python tools/validate_docs.py`, `python tools/tests/test_validate_docs.py` e
  `git diff --check` antes de encerrar alteração documental.

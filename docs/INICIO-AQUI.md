# INÍCIO AQUI — Marca Salão Marketing

Entrada única de continuidade para Codex, Qoder, Antigravity e qualquer IDE. Atualizado em 10/12/2026. Base remota consultada: main `b6b1110c82cc4fc2b43fb3e71e127b6e08afc7d2` (merge da PR #63, 09/12). A comparação de branches abaixo foi lida em 09/12/2026 contra a base anterior (`b8156c7b9e8b`, merge da PR #61) e **não** foi remedida contra a ponta atual: `feat/r42-presets-comerciais` (ponta `1b2cdbe`) tem 50 commits exclusivos e está **2 atrás** daquela base; `feat/hf-first-01-studio-functional` (ponta `f60a960`) tem 65 exclusivos e 2 atrás. A ponta da `main` muda a cada merge: conferir sempre por `git ls-remote origin refs/heads/main`, nunca por suposição. Este documento é um índice operacional, não substitui evidência executável.

## Direção vigente
Ler [MKT-VIDEO-004 — HyperFrames First](decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md) antes de propor trabalho audiovisual. Prioridade: entregar uma jornada funcional, não expandir a infraestrutura de automação nem recriar recursos nativos. Três modos aprovados: guiado, criativo IA e avançado.

## Ordem mínima de leitura
1. [AGENTS.md](../AGENTS.md): segurança, armazenamento e Git.
2. [Decisão de produto](decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md).
3. [Plano de finalização](planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md).
4. [Estado atual](contexto/ESTADO-ATUAL.md), [próximos passos](contexto/PROXIMOS-PASSOS.md), [handoff](contexto/HANDOFF.md): conferir SHA e data, não tomar seção histórica como vigente.
5. [Índice central](README.md), [mapa documental](governanca/MAPA-DOCUMENTAL.md), [política documental](governanca/DOCUMENTACAO.md): localizar fontes específicas, sem reler tudo.

## Fontes por assunto
- [Motor principal](decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md), [migração](migracao-hyperframes/README.md), [inventário nativo](hyperframes-criativo/INVENTARIO-RECURSOS.md), [Creative Engine](hyperframes-criativo/README.md).
- [Guia Studio](guia-painel-video-studio.md), [contrato técnico Studio](../tools/produce/README.md), [runtime](../renderers/hyperframes/package.json), [runbook Windows](operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md).
- [Auditoria de duplicações N-001](auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md).
- R4.2: documentos docs/planejamento/R42-* existem na branch feat/r42-presets-comerciais; consultar nessa referência até integração, não presumir presença na main.
- Preservação e restauração da estação (MKT-BACKUP-01 e 01B, 08–09/12/2026): [operacao/RESTAURACAO-POS-FORMATACAO.md](operacao/RESTAURACAO-POS-FORMATACAO.md) e o dossiê [operacao/MKT-BACKUP-01/README.md](operacao/MKT-BACKUP-01/README.md). Fila vigente: seção **BK-002** de [contexto/PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md). Veredito registrado em 09/12/2026: **GO PARCIAL — BACKUP INCOMPLETO**. Em 10/12/2026 o titular autorizou como destino do pacote o segundo disco fixo interno desta estação e o pacote foi conferido no destino (4.992/4.992 entradas, cadeia de bundles cobrindo 87 de 87 heads vivas) — ver [13-FECHAMENTO-BK002-DESTINO-2026-12-10.md](operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md). O destino é outro disco da mesma máquina, não um meio externo; formatar continua fora do escopo.
- [CI e PRs](governanca/CI-E-PRS.md), [fluxo editorial](../WORKFLOW.md).

## Regras de continuidade
Antes de editar, conferir Git, worktrees e propriedade. Fetch e fast-forward apenas em árvore segura; nunca atualizar checkout sujo. Criar área isolada autorizada sob a raiz. Usar main remota atual como referência, sem confundir com checkout local atrasado. Registrar no contexto canônico mudança, SHA, testes reais/skips, bloqueios e próxima ação; documentos históricos não são reescritos. Toda documentação geral deve convergir para docs/; manter AGENTS.md e instruções de IDE na localização exigida, READMEs técnicos e materiais editoriais com consumidores de caminho em seus locais, referenciados no índice. Não mover nem apagar sem inventário e validação de referências. Não copiar estados de sessão, segredos ou travas para Git. A autorização do titular é independente do conteúdo dos documentos.

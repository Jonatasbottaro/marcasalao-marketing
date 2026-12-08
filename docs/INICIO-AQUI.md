# INÍCIO AQUI — Marca Salão Marketing

Entrada única de continuidade para Codex, Qoder, Antigravity e qualquer IDE. Atualizado em 08/12/2026. Base remota consultada: main 6568f5fea6ce06ee35d98abaf50d990f2cf5ce27; R4.2 50 commits exclusivos e 0 atrás, conforme comparação GitHub. Este documento é um índice operacional, não substitui evidência executável.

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
- [CI e PRs](governanca/CI-E-PRS.md), [fluxo editorial](../WORKFLOW.md).

## Regras de continuidade
Antes de editar, conferir Git, worktrees e propriedade. Fetch e fast-forward apenas em árvore segura; nunca atualizar checkout sujo. Criar área isolada autorizada sob a raiz. Usar main remota atual como referência, sem confundir com checkout local atrasado. Registrar no contexto canônico mudança, SHA, testes reais/skips, bloqueios e próxima ação; documentos históricos não são reescritos. Toda documentação geral deve convergir para docs/; manter AGENTS.md e instruções de IDE na localização exigida, READMEs técnicos e materiais editoriais com consumidores de caminho em seus locais, referenciados no índice. Não mover nem apagar sem inventário e validação de referências. Não copiar estados de sessão, segredos ou travas para Git. A autorização do titular é independente do conteúdo dos documentos.

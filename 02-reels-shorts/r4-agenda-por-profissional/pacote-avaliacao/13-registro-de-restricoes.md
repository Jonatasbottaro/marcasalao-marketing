# 13 · Registro de restrições — R4

Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA (05/12/2026). Restrições da missão e como foram cumpridas nesta rodada.

## 1. Limites de ação autorizados

| Restrição da missão | Cumprimento |
| --- | --- |
| "Não publicar, agendar, executar deploy, contratar serviços, efetuar merge, utilizar provedores pagos ou aprovar comercialmente a campanha em nome do titular" | Nenhuma publicação, agendamento, deploy, merge ou serviço pago; nada foi aprovado comercialmente — pacote entregue para avaliação |
| "Não alterar o checkout principal" / "Não executar pull, reset, checkout de branch ou limpeza sobre esse checkout" | Todo o trabalho na worktree dedicada `.workspace/worktrees/r4`; o checkout principal não foi tocado |
| "Não fazer force-push" / "Não modificar branches de outras sessões" / "Não remover worktrees antigas" | Nenhum push forçado; nenhuma branch de terceiro alterada; nenhuma worktree pré-existente removida |
| "Não alterar a PR #51 do Reanimate" | PR não tocada |
| "Não desabilitar sandbox" / "Não mudar a configuração de segurança para obter um render verde" | Nenhuma configuração alterada; o bloqueio de render foi documentado, não contornado |
| "Não executar publicação em nuvem" / "Não utilizar credenciais de produção de forma insegura" | Operações 100% locais; nenhuma chamada externa além de HEAD de verificação ao site oficial; nenhum segredo em arquivo |
| "Não presuma aprovação editorial" / "Não declare publicação autorizada" / "Não trate aprovação técnica ou merge de código como autorização de publicação" | Estado mantido `draft`; checklist 12 exige aprovação humana explícita |
| "Não inventar avaliações ou depoimentos" | Nenhuma avaliação/depoimento na peça ou legendas |
| "Não divulgar o Plano Start como disponível sem confirmação de lançamento" | Legendas falam apenas em "recursos e planos", genérico |
| "Não utilizar mídia simulada como demonstração factual" | Somente capturas reais do ambiente de demonstração, identificado nas cenas 2 e 4 e nas legendas |

## 2. Regras permanentes do projeto aplicadas

- **Portabilidade e raiz:** todos os arquivos dentro do checkout (`<RAIZ>`); auxiliares em `.workspace/tmp/r4/` (fora do Git); nada fora da raiz; nenhum caminho absoluto de máquina gravado em documento versionado.
- **VIDEO CLEAN:** MP4 sem faixa de áudio (`-an`), sem legendas queimadas, sem SRT como requisito, narração PT-BR em TXT separado em `04-legendas/`; verificado por ffprobe nas 5 mídias de cena.
- **Proveniência obrigatória:** mídia derivada 100% local (`tools/editorial_compose.py`); nenhuma chamada de API de imagem, portanto o guard de arte não foi acionado; rastreabilidade em `provenance.json` com SHA-256 conferidos em disco.
- **Chamadas por rede:** padrão de 19/10/2026 (Facebook URL completa + link da descrição; Instagram só "@marcasalao" até conferir o link externo do perfil).
- **Referências de qualidade:** legendas redigidas sobre o padrão da campanha aprovada mais recente (01/11/2026), conforme regra de 31/10/2026.
- **Servidor Studio:** iniciado para a Fase G e deixado no ar de propósito (render de 1 clique do titular); encerramento previsto na limpeza final da missão, após decisão do titular ou fechamento da rodada.

## 3. Limitação operacional registrada (não é decisão, é fato)

Render não executado nesta sessão por falha de inicialização do Chrome na estação (10 hipóteses refutadas; detalhes no anexo 14). A missão instrui: "Se o executor do agente não conseguir operar em sessão interativa, não repetir indiscriminadamente renders em contexto não interativo. Registrar a limitação e, quando necessário, fornecer ao titular o procedimento mínimo." — cumprido: limitação registrada e procedimento mínimo entregue.

## 4. O que esta rodada NÃO fez (deliberadamente)

- Não criou rascunhos no Postiz (o fluxo do bot só é acionado por pedido de conteúdo novo; esta missão termina em pacote para avaliação).
- Não gerou segunda arte, capa, stories ou formatos adicionais (só mediante pedido).
- Não regenerou mídia após erro; única correção aplicada foi a F-P4 (normalização de cor), dentro da lista de correções autorizadas da Fase J.
- Não versionou MP4 pesado na branch de código; não sincronizou `.workspace/` por cópia manual.

# 01 · Briefing consolidado e plano — R4

Cópia de avaliação do pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA (05/12/2026). Fontes canônicas: [campanha-r4.editorial.json](../campanha-r4.editorial.json), [direcao-de-cenas.md](../direcao-de-cenas.md), [pedido-r4-agenda-por-profissional.video-request.json](../pedido-r4-agenda-por-profissional.video-request.json).

## 1. Objetivo

Fazer um dono ou gestor de pequeno/médio salão compreender que a agenda do Marca Salão se organiza pelo profissional que atende, e levar tráfego orgânico à raiz `marcasalao.com.br`. Primeira campanha comercial candidata produzida pela fábrica (fluxo oficial VideoRequest → Video Studio → HyperFrames), destinada a avaliação e aprovação do titular.

## 2. Público

Donos e gestores de salão com equipe de dois ou mais profissionais e controle manual/fragmentado da agenda. Exclui autônomos sem equipe, profissionais executantes e o cliente final.

## 3. Dor e transformação

- Dor: a agenda mostra o fluxo do salão inteiro; para responder "como está a semana da Mariana?" é preciso contar à mão ou abrir planilha fora do sistema.
- Transformação: sair de "ver a semana toda" para "ver a semana de quem eu escolher", com busca e status como recortes adicionais.

## 4. Evidências autorizadas

Capturas reais da interface `/gestor/agenda` no ambiente de demonstração Studio Bella, versionadas em `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v27/fontes/`: CAP-02 (visão Semana, 665×605, SHA-256 `52424a3d…f44c`) e CAP-03 (moldura do app com painel de filtros, 1080×1920, SHA-256 `455505b4…fc7a`). Matriz de veracidade aplicada: A1, A4, A5, A6, A7, A9, A10. Regiões conferidas por recorte e inspeção visual em 05/12/2026. Nenhuma mídia simulada é apresentada como demonstração factual; o ambiente de demonstração é identificado na cena 2 e na narrativa.

## 5. Claims proibidos observados (`tenants/marca-salao/guardrails.json`)

Lembrete, WhatsApp/SMS, automação, confirmação automática, envio automático, 24 h, "no-show", redução ou zero de faltas, aumento ou garantia de faturamento, agenda sempre cheia, "Meu Salão"; elementos de UI vedados: pagamento, cobrança, "a pagar", checkout, cartão de crédito. A peça não enuncia nenhum deles; o recorte editorial dos cartões mantém a coluna de chips de pagamento fora do quadro (decisão F-B1 com o titular).

## 6. Plano executado (fases A–N)

| Fase | Conteúdo | Estado | Evidência |
| --- | --- | --- | --- |
| A | Contexto, regras e governança | concluída | `docs/contexto/README.md`, AGENTS.md |
| B | Fundamentos técnicos e verificação de destinos | concluída | `marcasalao.com.br` HTTP 200; direção §c5 |
| C | Briefing e conceito (B selecionado: recorte da agenda por profissional) | concluída | `direcao-de-cenas.md` |
| D | Editorial, manifesto e preparo de mídia (`tools/editorial_compose.py`) | concluída | `campanha-r4.editorial.json`, `midia/`, `.workspace/logs/r4/fase-d-*.json` |
| E | Composição, gates de marca/identidade e dry-run | concluída | `.workspace/logs/r4/fase-e-*.json`, `revisao-de-identidade.md` |
| F | Inventário de mídias e licenças + proveniência | concluída | [08-midias-e-licencas.md](08-midias-e-licencas.md), `provenance.json` |
| G | Exercício do fluxo operacional real (Studio, 12 etapas classificadas) | concluída com bloqueio na etapa de render | [14-anexo-fluxo-studio-e-bloqueio-render.md](14-anexo-fluxo-studio-e-bloqueio-render.md) |
| H | Render pela via oficial | alternativa do critério cumprida: bloqueio comprovado + sub-verificações ok; render de 1 clique preparado para o titular | anexo 14; work reabrível no Studio |
| I+J | Revisão de 5 dimensões + única correção elegível (F-P4) executada e verificada | concluída | [11-revisao-tecnica.md](11-revisao-tecnica.md) |
| K | Pacote de entrega | concluída | este pacote |
| L | Checklist de aprovação humana | pronta, aguardando titular | [12-checklist-aprovacao-humana.md](12-checklist-aprovacao-humana.md) |
| M | Commits temáticos, push e Draft PR | a executar após K | — |
| N | Relatório final | a executar | `.workspace/logs/r4/RELATORIO-R4-PRIMEIRA-CAMPANHA.md` |

## 7. Decisões de identidade

Paleta canônica de vídeo do tenant (fundo `#121620`, primário `#F5C107`, texto `#F5F7FA`, secundário `#B4C0D2`); as artes petróleo/menta da NS-001 não entram no quadro, por separação normativa de `frame.md`. A escolha de qual paleta é canônica para vídeo é pendência P1 da auditoria de identidade — decisão do titular, não desta sessão.

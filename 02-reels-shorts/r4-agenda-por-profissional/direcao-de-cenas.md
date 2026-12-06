# Direção de cenas — R4 · Cada profissional, sua semana

## Identificação

- Campanha: `r4-agenda-por-profissional-001` (código interno R4; sem ID de campanha registrado no Postiz)
- Tenant: `marca-salao`
- Perfil/geometria: `instagram-reels-video`, `facebook-reels-video`, `youtube-shorts` — 1080×1920, 9:16, 30 fps
- Duração total: 25 s (5 + 6 + 5 + 4 + 5)
- Responsável pela direção: sessão autônoma R4 (IDE 1), sob a skill `creative-director`
- Estado: `draft` — não representa aprovação visual ou comercial.

## Briefing

- Objetivo: fazer um dono ou gestor de pequeno/médio salão compreender que a agenda do Marca Salão se organiza pelo profissional que atende, e levar tráfego orgânico à raiz `marcasalao.com.br`.
- Público: donos e gestores de salão com equipe de dois ou mais profissionais e controle manual/fragmentado da agenda. Exclui autônomos sem equipe, profissionais executantes e o cliente final.
- Dor/tensão: a agenda mostra o fluxo do salão inteiro; para responder "como está a semana da Mariana?" é preciso contar à mão ou abrir planilha fora do sistema.
- Transformação desejada: sair de "ver a semana toda" para "ver a semana de quem eu escolher", com busca e status como recortes adicionais.
- Evidências disponíveis: capturas reais do ambiente de demonstração Studio Bella versionadas em `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v27/fontes/` (CAP-02 665×605, SHA-256 `52424a3d…`; CAP-03 1080×1920, SHA-256 `455505b4…`), conferidas por recorte e inspeção visual nesta sessão. Matriz de veracidade: A1, A4, A5, A6, A7, A9, A10.
- Claims proibidos relevantes (`tenants/marca-salao/guardrails.json`): lembrete, WhatsApp/SMS, automação, confirmação automática, envio automático, 24 h, "no-show", redução ou zero de faltas, aumento ou garantia de faturamento, agenda sempre cheia, "Meu Salão"; elementos de UI vedados: pagamento, cobrança, "a pagar", checkout, cartão de crédito.

## Tese criativa

O salão inteiro cabe numa agenda, mas a decisão do dono é sobre pessoas: quantos atendimentos cada profissional tem, e o que ainda falta confirmar. A peça começa com essa pergunta e mostra o caminho real do produto — a barra de período com o seletor de profissional já recortado em "Mariana Silva", os três controles de recorte (busca, profissional, status) e o cartão de um atendimento com horário e serviço. A resolução visual é a redução: do fluxo completo para a lista de uma pessoa só, sem prometer resultado, sem automação e sem qualquer tela de pagamento. Fecha com convite verificável à raiz do produto.

## Palavras-chave

1. Recorte
2. Semana
3. Profissional
4. Cartão
5. Controle

## Direção visual

- Tokens canônicos consultados: `tenants/marca-salao/frame.md` (frontmatter `colors`, `typography`, `spacing.headerHeight`, `components.headerOverlay`, `audio`, `captions`), `tenants/marca-salao/brand-kit.json` (palette, headerOverlay, typography), `tenants/marca-salao/guardrails.json`.
- Paleta aplicada: sistema de **vídeo** do tenant — fundo `#121620`, primário `#F5C107`, texto `#F5F7FA`, texto secundário `#B4C0D2`, header `#0E121C`. As artes aprovadas da NS-001 (petróleo `#025C5D` / menta `#EDFCF7`) **não** entram no quadro: `frame.md` separa os dois sistemas e veda misturá-los no mesmo quadro. A escolha de qual paleta é canônica para vídeo fica como pendência de decisão do titular.
- Tipografia: Arial (tokens do tenant), pesos bold em título e corpo; o adaptador também vendoriza Arimo (OFL 1.1) para o render.
- Hierarquia: cabeçalho fixo `MARCA SALAO` + badge `AGENDAMENTO ONLINE` (trilho 2, todo o vídeo) → mídia de prova (trilho 0) → camada de cena (trilho 1) → headline + subline (trilho 3).
- Tratamento de mídia: recortes proporcionais da interface real sobre o fundo normativo, sem esticar (desvio de proporção medido ≤ 0,004 em todas as cenas, `midia/composition-report.json`). A arte CAP-03 é usada **recortada pela moldura do app**, deixando o canvas menta de fora do quadro.
- Motion dominante: deriva controlada de 6 px por cena na mídia (intenção do `editorial_compose`), entrada de texto com barra + fade/slide (GSAP seekable). `motionIntent: none` em todas as cenas — nenhuma sobre-câmera por cima da deriva já embutida.
- Ritmo e transições: cortes secos entre cenas; fades de borda de 0,25 s e de elemento de 0,35 s; sem transições decorativas.
- Áreas seguras e crop: retângulo útil 64,268 950×979 (Reels) e 64,230 928×1209 (Shorts), aproximação Meta/YouTube já usada na NS-001 v2.8. O gate de áreas seguras do `editorial_compose` é duro: a largura de prova foi ajustada de 1080 → 940 → **900** para caber no recorte do Shorts (992 px à direita). Zero violações no relatório final.

## Plano por cena

| # | ID | Função | Início–fim | Texto editorial | Narração externa | Motion | Componente | Evidência |
|---|---|---|---|---|---|---|---|---|
| 1 | `r4-c1-hook` | hook | 0–5 s | Headline "Cada profissional, sua semana" / subline "A agenda do salão organizada por quem atende" | "Você sabe quantos atendimentos cada profissional do seu salão tem nesta semana?" | entrada de texto (barra + fade/slide); mídia com deriva 6 px | `product-proof` (mídia) + card de marca centrado (gerador) | CAP-02 região `filtros-top` (A4/A5/A6) |
| 2 | `r4-c2-filtro-profissional` | demonstração | 5–11 s | Headline "Filtre por profissional" / subline "Ambiente de demonstração — Studio Bella" | "No Marca Salão, a agenda abre com o período, o profissional e o status. Aqui está a semana de 23 a 29 de novembro no ambiente de demonstração, com o profissional Mariana Silva selecionado." | idem | `product-proof` (mídia) + scrim inferior (gerador) | CAP-03 região `app-agenda-filtro` (A4/A5, ambiente demo identificado) |
| 3 | `r4-c3-recortes` | demonstração | 11–16 s | Headline "Busca, profissional e status" / subline "Três recortes para achar o atendimento" | "Você pode buscar um cliente, filtrar por profissional ou por status — a listagem reage a cada recorte." | duas provas encadeadas (janelas 0–5 s e 0,6–5 s) | `product-proof` com 2 partes | CAP-02 `filtros-top` + `cartao-confirmado-limpo` (A4/A5/A6/A7) |
| 4 | `r4-c4-cartoes` | demonstração | 16–20 s | Headline "O dia a dia em um cartão" / subline "Horário, serviço e status do atendimento" | "Cada atendimento registra horário e serviço: das nove às doze e trinta, mechas e iluminação, confirmado; das dezesseis e trinta às dezenove, coloração completa, concluído." | sequência de 2 estados em janelas de 2 s | `status-sequence` (Confirmado → Concluído) | CAP-02 `cartao-confirmado-limpo` e `cartao-concluido-limpo`, valores `09:00 - 12:30`, `Mechas e Iluminação`, `Confirmado`, `16:30 - 19:00`, `Coloração Completa`, `Concluído` (A1/A7) |
| 5 | `r4-c5-cta` | CTA | 20–25 s | Headline "Conheça o Marca Salão" / subline "marcasalao.com.br" | "Conheça o Marca Salão em marcasalao.com.br." | entrada de texto + fade-out final | card de marca (gerador) sobre mídia de referência | domínio oficial verificado em `frame.md` e na regra de chamada do `AGENTS.md`; `marcasalao.com.br` respondeu HTTP 200 na Fase B |

Nenhuma cena simula botão clicável, nenhum texto de fala é queimado e nenhuma faixa de tela está reservada para legenda.

## VIDEO CLEAN

- [x] MP4 previsto sem faixa de áudio (política `-an` do adaptador; a mídia de cena já é gerada sem áudio — `ffprobe` nas cinco cenas mostra um único stream `video`).
- [x] Sem legendas narrativas queimadas.
- [x] Sem arquivo de legenda temporizada como requisito padrão (nenhum `.srt` nesta campanha).
- [x] Narração PT-BR separada em `04-legendas/r4_agenda_por_profissional_001_narracao.txt`, com cenas e tempos.
- [x] Textos gráficos editoriais identificados e preservados (header, headline, subline, barra de marca, textos da própria interface recortada).
- [x] Nenhuma faixa de tela reservada exclusivamente para legenda (`captionBand` ausente no manifesto; o espaço inferior é usado pelo bloco editorial de headline/subline).

## Handoff técnico

- `video-request.json`: `02-reels-shorts/r4-agenda-por-profissional/pedido-r4-agenda-por-profissional.video-request.json`
- Manifesto de mídia: `02-reels-shorts/r4-agenda-por-profissional/campanha-r4.editorial.json` → mídias em `02-reels-shorts/r4-agenda-por-profissional/midia/` + `composition-report.json`
- `storyboard.json`: ainda não gerado — o `beatPlan` contínuo é produzido pelo `compile-video-request` da platform a partir do VideoRequest (evidência do dry-run em `.workspace/logs/r4/fase-d-hf-dryrun.json`); a skill `storyboard-motion-director` fica para a Fase G, quando o pedido entrar pelo Video Studio.
- Componentes registry: nenhum componente do registry HyperFrames é usado nesta peça — a composição é a do gerador do adaptador (`composeProject`), com mídia preparada por `tools/editorial_compose.py` (`product-proof`, `status-sequence`, `static-art` não usado).
- Riscos de motion/legibilidade:
  1. O gerador desenha o **card de marca em tela cheia** sobre a mídia nas funções `hook` e `cta`; a mídia dessas duas cenas não é vista no render. Consequência: a arte de endcard aprovada não aparece quando o CTA vem do gerador.
  2. O scrim inferior do gerador usa os tokens escuros; sobre capturas claras a opacidade ~0,95 é necessária para passar no gate de contraste (achado F12 já registrado no código).
  3. A deriva de 6 px e o fade de 0,35 s reduzem o tempo efetivo de leitura do cartão na cena 4 (2 s por estado); conferir na revisão visual se a subline e o texto da cena competem.
  4. Recorte editorial do cartão: a coluna de chips (status + indicador de pagamento) fica fora do quadro para cumprir `guardrails.json`. O vídeo não mostra o que foi ocultado; a decisão de exibir a interface integral continua com o titular.

## Revisões humanas

- Visual/editorial: pendente — sem revisor designado nesta rodada autônoma.
- Comercial: pendente — responsável comercial não consultado.
- Publicação: não autorizada por este documento.

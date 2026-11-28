# Storyboard — Reel v4 (HF-004.1)

Data: 28/11/2026. Duração: 24,0 s. Geometria: 1080×1920. Taxa: 30 fps.
Direção: **Premium SaaS + Product Motion**. Vídeo CLEAN: sem faixa de áudio, sem
legendas narrativas queimadas e sem SRT por padrão. Os textos em cena são gráficos
editoriais; a narração é entregue em TXT separado.

## Tese criativa

A agenda deixa de ser uma captura distante e passa a ser uma interface compreensível:
primeiro o contexto, depois o período, o horário, os detalhes e o estado. A câmera
aproxima o que importa, a tipografia conduz a leitura e os componentes de interface
sinalizam continuidade. O resultado deve parecer um filme de produto, não uma
sequência de cartões estáticos.

## Estrutura nativa

O host possui cinco subcomposições, cada uma com um único timeline GSAP pausado e
buscável. A quarta composição dura 8 s e contém duas fases internas, preservando os
seis tempos narrativos do HF-003.6 sem criar uma sexta cena.

| # | ID / arquivo | Tempo | Função | Layout e conteúdo | Movimento e componentes |
|---|---|---|---|---|---|
| 1 | `ms-v4-hook` / `hook-v4.html` | 0–4 s | Abertura | Header de marca; kicker datilografado; headline em duas linhas; janela de produto com o recorte seguro do painel | Typewriter adaptado do registry; entrada por máscara das linhas; stagger do kicker/headline/subline; push-in e micro-pan da janela; camadas gráficas de grade e órbita |
| 2 | `ms-v4-agenda` / `agenda-v4.html` | 4–8 s | Demonstração da agenda | Índice editorial “01”; headline “A semana inteira.” / “Em uma só tela.”; captura semanal em janela ampla; rótulos Dia/Semana/Mês | Pan lateral e zoom de câmera; stagger dos rótulos; anel de foco autoral inspirado no `ui-focus-zoom`, sem montagem direta do componente; destaque inline adaptado do registry; transição de entrada por máscara |
| 3 | `ms-v4-horarios` / `horarios-v4.html` | 8–12 s | Destaque de horários | Índice “02”; headline “Cada horário” / “no lugar certo.”; close do horário 09:00–12:30 | Zoom com pan para o horário; anel de foco autoral derivado do padrão `ui-focus-zoom`; máscara horizontal; linha de tempo gráfica; stagger dos metadados editoriais |
| 4 | `ms-v4-agendamentos` / `agendamentos-v4.html` | 12–20 s | Demonstração de agendamentos | Fase A 12–16 s: serviço, profissional e horário; fase B 16–20 s: status “Confirmado” | Push-in na fase A; tags escalonadas; handoff vertical coordenado em 16 s; foco no status na fase B; mudança de cor de acento e nova headline |
| 5 | `ms-v4-cta` / `cta-v4.html` | 20–24 s | Encerramento | Wordmark “Marca Salão”; headline “Conheça o Marca Salão”; URL sem forma de botão; anel de marca | Entrada por escala e rotação leve; desenho de arco/linha; stagger do CTA; settle e hold final de pelo menos 1,2 s |

## Presets de movimento

- `reveal-up`: `fromTo` com `y`, `opacity` e `power3.out`.
- `mask-line`: `clipPath` de `inset(0 100% 0 0)` para `inset(0 0% 0 0)`.
- `camera-push`: transformação no wrapper interno da câmera, nunca no `.clip`.
- `camera-pan`: `xPercent`/`yPercent` e `scale` no mesmo wrapper, com área de cobertura.
- `stagger-soft`: offsets de 0,08–0,12 s, sem aleatoriedade.
- `focus-ring`: anel autoral com `scale` e `opacity`, inspirado no registry `ui-focus-zoom`, sem alegação de integração direta.
- `handoff`: os dois painéis internos trocam de opacidade/posição no mesmo instante,
  sem `display`, `visibility` ou `autoAlpha` no `.clip`.

## Restrições de composição

- Cinco IDs de host, template e timeline devem coincidir.
- IDs descendentes são prefixados por cena; não há IDs duplicados na página montada.
- Cada subcomposição registra exatamente um `gsap.timeline({ paused: true })`.
- Nenhum `tl.play()`, relógio, aleatoriedade não semeada ou dependência de rede.
- GSAP 3.15.0 local em `vendor/gsap.min.js`.
- Câmera somente em wrappers internos; CSS não define `transform` concorrente no
  mesmo elemento animado.
- As capturas completas e os recortes rejeitados não podem entrar no projeto.
- O CTA não simula botão clicável em imagem estática.
- O overlay de marca não cobre a informação principal da interface.

## Narração separada

1. 0–4 s — “Sua agenda, mais organizada.”
2. 4–8 s — “A semana inteira do seu salão em uma só tela.”
3. 8–12 s — “Cada horário do dia no lugar certo.”
4. 12–16 s — “Cada agendamento com serviço, profissional e horário.”
5. 16–20 s — “E o status de cada atendimento sempre à vista.”
6. 20–24 s — “Conheça o Marca Salão.”

## Comparação obrigatória com HF-003.6

Capturar os dois vídeos em 2, 6, 10, 14, 18 e 22 s, mais 0 e 23,9 s. Montar pranchas
lado a lado e registrar diferenças de tipografia, movimento, composição, transições,
uso da interface e CTA. O baseline comprovado é estático nas capturas, com entrada de
texto; portanto a comparação deve usar os pixels reais, não a intenção documental de
zoom que não apareceu no MP4 canônico.

## Gate de revisão

A composição só pode ser considerada pronta para revisão após `check`, snapshots das
cinco cenas e da transição interna, inspeção visual e testes de proveniência. A
aprovação estética final permanece humana; até lá a entrega é rascunho interno.

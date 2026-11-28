# Design System Motion — HF-004

**Data:** 28/11/2026. **Fonte normativa:** `tenants/marca-salao/frame.md`,
`brand-kit.json` e `guardrails.json`. Os valores observados no v4 não criam novos tokens.

## 1. Tokens de marca

| Token | Valor | Uso |
|---|---|---|
| `background` | `#121620` | Fundo principal |
| `surface` | `#222C40` | Cards e superfícies |
| `primary` | `#F5C107` | Destaque, números, badge e âncoras |
| `secondary` | `#4F8CFF` | Apoio, trilhos e dados neutros |
| `accent` | `#28B463` | Confirmação e estado positivo |
| `textPrimary` | `#F5F7FA` | Texto principal |
| `textMuted` | `#B4C0D2` | Texto secundário |
| `headerBg` | `#0E121C` | Header overlay |

Status: confirmado `#28B463`; aguardando `#F5B041`; concluído `#8291AA`.
Usar amarelo com parcimônia: um destaque visual principal por cena. Não misturar esta
paleta de vídeo com a identidade teal/menta da arte estática de feed.

## 2. Tipografia

- **Normativa:** Arial; títulos e corpo em bold.
- **Reel v4:** Arimo local, compatível métrico temporário, em pesos 400/700; o CSS usa
  800 em vários títulos. Isso é um **desvio**, não uma nova regra de marca.
- **Escala observada:** headlines 96–106 px; sublines 30–32 px; labels/chips 28 px;
  endereço do chrome 18 px. Ajustar ao template e validar na resolução final.
- **Hierarquia:** badge pequeno → headline grande → subline muted → prova visual.
- **Legibilidade:** preferir uma ou duas linhas curtas; não reduzir texto para caber em
  área insegura. Revelar por máscara sem deixar o estado final incompleto.

A substituição definitiva por Arial, ou aprovação explícita de Arimo, é pendência humana.

## 3. Layout e safe zones

| Regra | Valor |
|---|---|
| Reel | 1080×1920, 30 fps |
| Safe zone vertical | `y 288–1248` |
| Margem horizontal segura | `x 120–888` |
| Abaixo de `y=840` | limite direito `780` |
| Header overlay | `MARCA SALAO` + `AGENDAMENTO ONLINE` |
| Janela de produto observada | largura 840 px, cantos 30 px |
| Conteúdo editorial observado | `left 130–160 px`, largura 760–800 px |

Elementos essenciais não podem depender de `data-layout-allow-safe-zone` para ficar
legíveis. Header e rodapé têm tratamento específico; a UI da plataforma pode sobrepor
as bordas. O CTA fica acima da área de interface e não simula botão.

## 4. Contrato de movimento

- Uma timeline GSAP pausada por subcomposição; `seek(0)` ao inicializar.
- Registrar em `window.__timelines` com ID igual ao `data-composition-id`.
- Slots do host contíguos, sem sobreposição; cinco IDs únicos no v4.
- Câmera somente no wrapper interno; nunca transformar o `.clip` do host.
- Preferir `transform` e `opacity`; evitar animar layout.
- Sem `tl.play()`, relógio, aleatoriedade não semeada ou dependência de rede.
- O estado final deve permanecer legível até o corte.

## 5. Presets observados

| Preset | Implementação v4 | Uso |
|---|---|---|
| `reveal-up` | `y/yPercent` + `opacity`, 0,54–0,82 s, `power3.out` | Headlines e sublines |
| `mask-line` | wrapper com `overflow:hidden`; linha entra por `yPercent:112` | Duas linhas de título |
| `typewriter` | progresso 0→1 em 1,25 s, `steps(29)` | Kicker do hook |
| `inline-highlight` | escala de fundo 0→1 em 0,62 s | Segunda linha do hook |
| `camera-push` | `scale` 1,02→1,10 no wrapper | Detalhes do agendamento |
| `camera-pan` | `xPercent` + `scale`, 2,35–3,15 s, `sine.inOut` | Agenda e horários |
| `focus-ring` | `opacity` + `scale`, 0,70–0,72 s, `back.out` | Foco de agenda/horário/status |
| `stagger-soft` | offsets 0,08–0,12 s | Provas, tags e ticks |
| `handoff` | saída em 3,85 s; entrada em 4,17 s dentro da cena de 8 s | Transição detalhe → status |
| `cta-settle` | wordmark `expo.out`; hold após 1,9 s | Encerramento |

## 6. Transições e easing

Entre os cinco slots há cortes secos em 4, 8, 12 e 20 s. A transição interna de
agendamentos ocorre por opacidade/posição, sem `display`, `visibility` ou `autoAlpha`
no `.clip`. Easing permitido conforme função: `power3.out` para entrada, `power2.in`
para saída, `sine.inOut` para câmera, `back.out` para foco e `expo.out` para wordmark.

## 7. Vídeo limpo e áudio

O motion não cria áudio nem legendas narrativas. Textos gráficos editoriais podem ser
animados. A narração é TXT separado, com cena e tempos; o MP4 é exportado com `-an` e
deve ter zero streams de áudio. Não reservar banda fixa de legenda por padrão.

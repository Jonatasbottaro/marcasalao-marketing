---
# frame.md — design system de VÍDEO do Multitrack Hub (frame-scale)
#
# Camada normativa = o frontmatter abaixo (colors, typography, spacing, components,
# audio, captions). Ele deriva de fontes canônicas já existentes no repositório:
#   - tenants/multitrack-hub/brand-kit.json   (paleta, headerOverlay, subtitleStyle, tipografia)
#   - tenants/multitrack-hub/guardrails.json  (alegações proibidas, rotas, política de áudio legada)
#   - docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md (padrão de legendas/áudio)
# Prosa = contexto (intenção, quando usar, restrições). Não é token.
#
# Precedência de leitura do pipeline: frame.md → design.md → DESIGN.md.
name: Multitrack Hub
kind: video
scope: reels/shorts 9:16, youtube-shorts, youtube-video-horizontal 16:9, carrossel 1:1 e 4:5
version: 1
updated: 2026-12-13

colors:
  background: "#090D16"
  surface: "#161F30"
  primary: "#06B6D4"      # ciano — acento principal (destaque, busca, badge)
  secondary: "#8B5CF6"    # violeta — apoio (trilhos, dados neutros)
  accent: "#22C55E"       # verde — confirmação/positivo
  textPrimary: "#F1F5F9"
  textMuted: "#94A3B8"
  headerBg: "#060911"
  status:
    confirmed: "#22C55E"
    waiting: "#EAB308"
    done: "#94A3B8"

typography:
  fontFamily: "Arial"
  titleWeight: "bold"
  bodyWeight: "regular"

spacing:
  headerHeight: 170
  # Margem de legenda: só se aplica quando legendas forem solicitadas expressamente
  # (fluxo legado) — NÃO é padrão no modo clean.
  subtitleMarginV: 34

components:
  headerOverlay:
    enabled: true
    label: "MULTITRACK HUB"
    badge: "MULTITRACKS & RATEIOS"
    bg: "#060911"
    text: "#F1F5F9"
  subtitle:
    # Estilo ASS (libass) da legenda queimada. NÃO é padrão do modo clean:
    # aplica-se apenas ao fluxo legado da fábrica ou a legendas pedidas expressamente.
    default: false
    appliesTo: "legacy-or-on-express-request"
    style: "Fontname=Arial,Fontsize=12,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BackColour=&H80000000,Bold=1,Outline=2,Shadow=0,Alignment=2,MarginV=34"

audio:
  allowAudioTrack: false
  requireExternalNarration: true
  ffmpegFlag: "-an"

captions:
  standard: "clean"                 # VIDEO CLEAN — docs/decisoes/MKT-VIDEO-002
  burnNarratedCaptions: false       # sem legendas narrativas queimadas no MP4
  srtByDefault: false               # SRT só por solicitação expressa
  srtOnExpressRequest: true
  legacyFactoryRequireSrt: true     # guardrails legados (requireSrt) permanecem registrados abaixo
  narrationTxtDir: "04-legendas/"   # roteiro de narração em TXT separado (obrigatório)
  preserveGraphicTexts: true        # títulos/chips/CTA gráficos NÃO são legendas narrativas
  reserveCaptionBands: false        # não reservar faixa/área só para legenda queimada
---

# Multitrack Hub — Design system de vídeo (`frame.md`)

Este arquivo é a **verdade de marca para vídeo** do tenant `multitrack-hub`. Ele reframe a
identidade com o **quadro como unidade**, porque o material deste projeto é vídeo curto
(reels/shorts) com **textos gráficos editoriais** — não página web, não áudio de multitrack
embutido e não legenda narrativa queimada. Os tokens do frontmatter são os valores reais
do `brand-kit.json`; a prosa explica intenção e restrições.

## Decisão vigente de formato — VIDEO CLEAN (para produções novas)

Para novas produções do Video Studio vale o padrão **VIDEO CLEAN**
([docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md](../../docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md)):

- MP4 **sem faixa de áudio** (`-an`) — stems/multitracks são o **tema** do vídeo, nunca
  a faixa embutida do MP4.
- **Sem** legendas narrativas queimadas. **Sem SRT por padrão.**
- Roteiro de narração em **TXT separado** em `04-legendas/` (obrigatório).
- Preservar os **textos gráficos editoriais** (títulos, badges, chips de status, CTA).
- Elementos essenciais dentro das **áreas seguras** (sem banda fixa de legenda).

Divergência registrada: o `guardrails.json` deste tenant descreve o fluxo legado da
fábrica (`audioPolicy.requireSrt: true`, `allowAudioTrack: true`), que **permanece
válido e não é removido nem alterado** por este guia — mesma precedência aplicada no
`frame.md` do Marca Salão (novo = VIDEO CLEAN; legado preservado).

## Visão geral

- **Marca:** Multitrack Hub — **catálogo, stems e rateios organizados** num único lugar.
- **Domínio:** https://multitrackhub.com.br (rateios em `/rateios`).
- **Público:** músicos, diretores musicais, produtores e equipes técnicas de bandas e igrejas.
- **Diferenciais reais (não inventar outros):** organização de multitracks/stems com
  BPM e tom; experiência de busca no catálogo; materiais musicais; e o sistema de
  **rateios** (lista de rateios disponíveis, status de vagas e faixas inclusas).
- **Limite de promessa (guardrails):** nunca afirmar whatsapp/telefone comercial,
  faturamento ou lucro garantido, “sem direitos autorais garantido”, “gratuito
  ilimitado”, “100% livre de licenciamento” ou “download automático ilimitado”.
  Sem checkout simulado nem cobrança automática externa nas telas de rateio.
- **Sem UI proibida:** whatsapp, telefone comercial, checkout simulado.

## O quadro (The Frame)

- **Formato primário:** 9:16, `1080x1920`, 30 fps, H.264 / yuv420p — destinos
  `instagram-reels-video`, `facebook-reels-video`, `youtube-shorts`.
- **Variantes locais:** `youtube-video-horizontal` 16:9 `1920x1080`; carrossel 1:1
  `1080x1080` e 4:5 `1080x1350`. A geometria vem do perfil resolvido; o layout acompanha.
- **Camadas (fundo → frente):** captura real do produto (catálogo/rateios) →
  **headerOverlay** (`MULTITRACK HUB` + badge `MULTITRACKS & RATEIOS`) →
  badge/headline/subline da cena → **textos gráficos editoriais**. **Não há camada de
  legenda narrativa queimada no modo clean.** Recorte por cena/destino, movimento
  `none|slow-zoom`.
- **Áreas seguras:** reservar topo (interface Reels/Stories) e base (interface da
  plataforma); headline dentro do corpo da tela e CTA acima do rodapé de interface.
- **Sem áudio (política clean):** MP4 **sem faixa de áudio** (`-an`) e **roteiro de
  narração separado** em `04-legendas/` — mesmo quando o tema for stems/multitracks.

## Regras de composição por tipo de cena

| `kind` | `surface` | Papel | Regra de design |
| --- | --- | --- | --- |
| `hook-card` | `marca` | Gancho (abertura) | Card de marca em fundo `background`; badge curto no topo, headline grande em `textPrimary` (bold), subline em `textMuted`. Dor real: tempo perdido procurando stems espalhados. |
| `catalog` | `public-catalog` | Prova no catálogo | Captura real da rota pública com busca, BPM/tom e direcionamento ao site oficial. A UI do produto é a estrela — não cobrir com cartões. |
| `rateios` | `group-splits` | Prova nos rateios | Captura real de `/rateios`: vagas, status e faixas inclusas. Sem promessa de entrega automática/instantânea sem revisão. |
| `cta-card` | `marca` | Encerramento | Convite com `multitrackhub.com.br` (e seção Rateios quando o tema for rateio). Sem aparência de botão/link clicável desenhado. |

- **Hierarquia:** badge (pequeno, caixa alta) → headline (grande, bold) → subline (muted).
- **Acento:** `primary` (ciano) com parcimônia — um destaque por cena no máximo.

## Textos, legendas e narração (modo clean)

- **Textos gráficos editoriais permanecem** — não são legendas narrativas.
- **Sem legenda narrativa queimada** e **sem SRT por padrão** (só sob pedido expresso;
  nesse caso usa-se o estilo ASS do token `components.subtitle.style`).
- **Roteiro de narração separado** em `04-legendas/` (TXT por cena/tempos, PT-BR).
- Separar `caption`/`narrationText`, `postText` por canal — não se sobrescrevem.

## Chamadas por rede (quando houver texto de publicação)

- **Facebook:** URL completa na legenda — "Acesse pelo link da descrição".
- **Instagram:** link na bio do @multitrackhub (confirmar o link externo real do perfil);
  tema rateios orienta abrir a seção Rateios pelo site.
- Nunca simular botão/adesivo de link clicável dentro do quadro.

## Fazer / Não fazer

**Fazer**
- Mostrar o produto real (catálogo, stems, rateios); ancorar em `multitrackhub.com.br`.
- Reutilizar tokens do `brand-kit.json` em vez de recriar cores.
- Entregar o roteiro de narração separado (`04-legendas/`).

**Não fazer**
- Não queimar legenda narrativa nem gerar SRT por padrão no modo clean.
- Não inserir áudio (stems são tema, não faixa) nem exportar com faixa de áudio.
- Não usar alegações proibidas pelos `guardrails.json`.
- Não copiar identidade/logotipos do Marca Salão nem inventar benefícios/preços.
- Não remover nem reescrever as regras do fluxo legado registradas nos guardrails.

## Adoção

- Em composições HyperFrames, adotar este arquivo como `frame.md` do projeto de vídeo e
  tratar o frontmatter como verdade de marca — layout é livre, brand não é.
- O `brand-kit.json` continua sendo o contrato de token; este `frame.md` é a camada de
  direção de design de vídeo que se apoia nele. Decisões provisórias por ausência de
  evidência no repositório estão marcadas na prosa como limites, nunca como fatos.

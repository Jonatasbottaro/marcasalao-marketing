# Relatório Final — Missão R4.1: Refinamento Criativo, Motion Design e Elevação da Qualidade Comercial

Data: 06/12/2026 · Tenante: marca-salão · Campanha base: `r4-agenda-por-profissional`
Pacote avaliado: **R4.1 — Candidato C — Motion Comercial** (novo; candidato B preservado)
Estação: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` · Worktree da missão: `.workspace/worktrees/r41` · Branch (head da PR #59): `feat/r41-refinamento-motion-comercial` (base `feat/r4-primeira-campanha-piloto` = branch da PR #58)
Autorização executada nesta etapa: "IDE 1 — R4.1: autorização de fechamento" (12 itens), recebida em 06/12/2026.

---

## Índice

- [Resumo](#resumo)
- [1. Diagnóstico da Campanha R4](#1-diagnóstico-da-campanha-r4)
- [2. Candidato B](#2-candidato-b--o-que-foi-analisado)
- [3. Estratégia de Evolução Criativa](#3-estratégia-de-evolução-criativa)
- [4. Skills](#4-skills-usadas)
- [5. Componentes HyperFrames](#5-componentes-hyperframes-utilizados)
- [6. Assets Criados](#6-assets-visuais-criados)
- [7. Correções Editoriais](#7-correções-editoriais)
- [8. Motion Design](#8-motion-design)
- [9. Qualidade Comercial](#9-avaliação-de-qualidade-comercial)
- [10. Comparação Candidato B × Candidato C](#10-comparação-candidato-b--candidato-c)
- [11. Testes](#11-testes)
- [12. Render](#12-render)
- [13. Correções de Fábrica](#13-correções-de-fábrica)
- [14. Recursos Pagos](#14-recursos-pagos)
- [15. Pendências](#15-pendências-humanas)
- [16. Arquivos](#16-arquivos-importantes)
- [Critérios de aceitação da missão](#critérios-de-aceitação-da-missão)
- [Itens da autorização de fechamento](#itens-da-autorização-de-fechamento)
- [Itens da autorização de fechamento](#itens-da-autorização-de-fechamento)
- [Handoff obrigatório (AGENTS.md)](#handoff-obrigatório-agentsmd)
- [Parecer](#parecer-final)

### Correspondência com a estrutura T.1–T.16 exigida pela missão

O relatório usa a numeração de seções da auditoria realizada; a tabela abaixo amarra cada seção obrigatória do §23 do texto da missão ao lugar onde ela foi respondida.

| Exigido | Onde está neste relatório |
| --- | --- |
| T.1 Estado inicial (branch, HEAD, PR, ambiente, arquivos preservados) | Cabeçalho + §16 "Estado do Git" e "CI aplicada à head" |
| T.2 Auditoria do candidato B | §1 (8 defeitos com evidência) e §2 (o que foi lido, nada alterado) |
| T.3 Direção criativa (conceitos e seleção) | §3 (eixos + tabela de conceitos rejeitados) |
| T.4 Skills utilizadas | §4 (usadas na sessão × documentadas, com distinção honesta) |
| T.5 Roteiro refinado | §3 e §7 + `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/roteiro-visual-r41.md` e `storyboard-r41-candidato-c.md` |
| T.6 Motion design | §8 (por cena, transições, anti-excesso, comandos) |
| T.7 Correções editoriais F-P1/F-P2/F-P3 | §7 |
| T.8 Video Studio (etapas e limitações) | §16 (inventário Studio) + `fase-l-studio-r41.md`; limitações na seção de fechamento, item 11 |
| T.9 HyperFrames (composição, validações, render) | §5, §11 e §12 |
| T.10 QA audiovisual | §9 e §11 + `qa-audiovisual-r41.md` |
| T.11 Comparação B × C | §10 (ocupação de pixels + 11 critérios) + §9 (notas) |
| T.12 Entregas (caminhos, tamanhos, hashes) | §16 "Entrega física" e tabela de itens 6–8 da autorização |
| T.13 Correções da fábrica | §13 |
| T.14 Git (branch, commits, PR, CI) | §16 "Estado do Git" e "CI aplicada à head" |
| T.15 Aprovação humana pendente | §15 |
| T.16 Handoff (continuidade, processos, evidências, próximos passos) | §16 (inventário de evidências) + parágrafo "Oportunidade futura" + handoff de AGENTS.md na resposta final |

---

## Resumo

A R4 gerou um vídeo tecnicamente correto, comercialmente fraco. O Candidate C mantém o mesmo spec editorial, as mesmas cinco mensagens e os mesmos tokens de identidade da marca, e reescreve a camada de motion design, hierarquia tipográfica, escala das capturas e transições. O reel continua mudo (VIDEO CLEAN), 9:16, 1080×1920 @ 30 fps, 25,000 s, 750 frames, zero faixa de áudio.

O pacote físico de avaliação contém os dois MP4s lado a lado, painel comparativo em 2 grades, storyboard com anotações de movimento, narração e as ressalvas de aprovação. **Nenhum item deste pacote está publicado ou agendado.**

---

## 1. Diagnóstico da Campanha R4

Problemas **reais** observados no candidato B (frame a frame, não presumidos):

| # | Problema | Evidência objetiva |
| --- | --- | --- |
| 1 | Ritmo lento | Cena 1 byte-idêntica entre t=2,5 s e t=4,6 s (md5 de frames iguais): zero movimento por ~2,1 s em um reel de 25 s. |
| 2 | Preenchimento vertical baixo | Hook com ~3,1 % dos pixels acima de luma 60 (B); o mesmo instante em C mede 16,2 %. |
| 3 | Ausência de destaque visual | Nenhum componente de destaque (anel, varredura, realce) sobre a UI do app; o olho não recebe indicação de onde olhar. |
| 4 | Capturas pequenas | Fonte `agenda-semana.png` 1280×709 exibida em painel de ~385 px de largura; texto interno do app ilegível em celular. |
| 5 | Transições simples | Cortes secos na fronteira de cena e, na cena 4, crossfade que passa por frame escuro (t=18 s: 2,4 % de conteúdo). |
| 6 | Hierarquia tipográfica inadequada | Título de 56 px e subtítulo de 34 px num quadro 1080×1920; título é o menor elemento da cena. |
| 7 | CTA discreto | Em t=23 s o domínio aparece como texto cinza, sem suporte gráfico, competindo com a legenda de rodapé. |
| 8 | Falta de identidade cinematográfica | Somente fades de opacidade; nenhum recurso de movimento que possa ser associado à marca em campanhas futuras. |

## 2. Candidato B — o que foi analisado

- Pedido de produção: `02-reels-shorts/r4-agenda-por-profissional/pedido-r4-agenda-por-profissional.video-request.json` — **lido, não alterado**.
- Composição: o B **não tem HTML de composição versionado**. O que está versionado é o relatório de composição `02-reels-shorts/r4-agenda-por-profissional/midia/composition-report.json` — 5 cenas `r4-m1-hook`…`r4-m5-cta`, todas `mediaType: video` (gravações de tela), canvas 1080×1920@30, `captionBand: null`, fontes e ffmpeg por caminho absoluto de estação. Nenhuma composição HTML do B foi aberta ou editada.
- MP4 de referência: `.workspace/entregas/r41/01-candidato-b/candidato-b.mp4` (1.549.129 B).
- Frames de amostragem do B: `.workspace/worktrees/r41/.workspace/tmp/r41/auditoria-b/frames/` — 15 PNG (`b-t0.4` … `b-t24.6`) com o script de medição `medir.py` ao lado; foi essa a base das ocupações de tela da seção 1.
- Gates herdados: o relatório da fase de produção da R4 já registrava lint/check/brand/motion exit 0 no B; nada foi reaberto para modificá-lo.

**Nenhum arquivo do candidato B foi sobrescrito, renomeado ou movido.**

## 3. Estratégia de Evolução Criativa

Três eixos, decididos na Fase B (conceito C — "Movimento Comercial Editorial") e aplicados sem alterar o texto editorial aprovado:

1. **Prova de produto antecipada** — uma captura real entra já no hook, em banda de 900 px, respondendo "isto é o sistema" nos primeiros 4 s. As capturas restantes sobem para escala 1:1 (990–1035 px de largura útil), sempre como recorte derivado novo, nunca com zoom CSS sobre bitmap.
2. **Hierarquia invertida** — título 76–100 px como elemento dominante, subtítulo 46–56 px, corpo 34 px, microcopy 26–28 px; tudo dentro do safe area do frame.md (texto essencial y 288–1248, x 120–888; abaixo de y 840 o limite direito passa a x 780).
3. **Movimento com intenção** — cada cena tem 2–4 regras de movimento no máximo, todas em transform/opacity, com uma revelação sequencial, um guia de atenção (anel ou varredura) e uma saída que limpa o quadro antes da fronteira.

Conceitos **rejeitados** e por quê:

| Conceito | Motivo da rejeição |
| --- | --- |
| A — Reel cinemático (blackbar, speed ramp, letterbox) | Colisava com a leitura de produto em 9:16 e exigia plano-sequência de UI que as capturas estáticas não sustentam. |
| D — Colagem editorial (corte seco tipográfico, grid explícito) | Estética de revista: quebrava a continuidade com o cabeçalho de produto já canônico da marca. |
| Narração no MP4 / legendas queimadas | Política VIDEO CLEAN vigente (MKT-VIDEO-002). |
| Áudio, música, trilha | Proibido pela regra de produção; a narração vive em TXT separado. |
| Ken Burns contínuo sobre bitmaps | Introduziria borrado sub-pixel e violaria a regra anti-zoom sobre captura; substituído por entradas discretas com pausa paint-only. |
| Reescrever os textos editoriais | Aprovação humana pendente; mudar claims excedia o escopo da missão. |
| Reutilizar recortes crus da cena 3 do B | Continuariam exibindo "Cliente não identificado"; ver §7. |

## 4. Skills usadas

| Skill | Onde aparece a evidência |
| --- | --- |
| `campaign-factory` | Pipeline VideoRequest → direção → storyboard → gates → entrega; `.agents/skills/campaign-factory/scripts/verify-delivery.py` e o contrato VIDEO CLEAN. |
| `creative-director` | `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/direcao-de-cenas-r41.md` — tese, 3–5 palavras-chave, arco e intenção de movimento por cena. |
| `storyboard-motion-director` | `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/storyboard-r41-candidato-c.md` — beat plan contínuo de 25 s com tempos e anotações de movimento. |
| `brand-visual-compliance` | `scripts/validate-brand.py --tenant tenants/marca-salao` exit 0 na Fase G; gate de claims e de identidade. |
| `motion-quality-reviewer` | `scripts/check-motion.py --project-dir renderers/hyperframes/compositions/marca-salao/r41-candidato-c` exit 0 (6 sidecars, 37 asserções). |
| `hyperframes-core` / `hyperframes-cli` | Contrato de timeline pausada, `window.__timelines` e `seek(...)`; `lint`/`check` pelo runtime pinado 0.9.103 em `renderers/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs` (lint: 6 arquivos, 0 erros, 0 avisos; check: rc 0 com 1 info `audio_none`). |
| `hyperframes-animation` | Regras atômicas de movimento (máscara de texto, highlight por clip-path, anéis `back.out`, sweep, cascata) e `scripts/animation-map.mjs` (144 tweens, 0 dead zones). |

**Como registrar isto com honestidade:** as skills `campaign-factory`, `creative-director`, `brand-visual-compliance`, `motion-quality-reviewer` e `hyperframes-animation` foram invocadas nativamente nesta sessão de trabalho (as duas primeiras nas fases iniciais da R4/R4.1, as demais na R4.1 propriamente dita). `storyboard-motion-director`, `hyperframes-core` e `hyperframes-cli` aparecem como base dos artefatos e dos comandos desta missão, mas não como invocação capturada no registro desta mesma sessão — a evidência citada na coluna da direita é o que sustenta cada linha. Nenhuma skill foi usada para instalar, atualizar ou reconfigurar ferramentas.

## 5. Componentes HyperFrames utilizados

- **Projeto nativo** `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/` — índice (host) + 5 sub-composições sequenciais (`c1-hook.html` … `c5-cta.html`), slots contíguos 0/4/10/15/21 s, 25 s totais.
- **Runtime de animação:** GSAP vendorizada em `vendor/gsap.min.js`, uma timeline pausada por cena registrada em `window.__timelines`, seek pelo `seek(...)`.
- **Registry:** nenhum componente instalado do registry nesta campanha. Nenhum `hyperframes add` foi executado; o lock do projeto é `renderers/hyperframes/hyperframes.lock.json` (herdado, 0 entradas usadas por R4.1). Justificativa: a peça é 100 % composição própria para não introduzir dependência externa não auditada.
- **Sem HTML de terceiros:** único JS no pacote é o GSAP vendorizado (`vendor/gsap.min.js`); sem fonte de CDN — Arimo OFL local em `vendor/arimo-latin-400-normal.woff2` e `vendor/arimo-latin-700-normal.woff2`.

## 6. Assets visuais criados

Todas as mídias do projeto nativo estão em `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/assets/` e registradas em `assets/provenance.json` (6 derivados, cada um com fonte, região de recorte, escala e SHA-256). Fontes: `CAP-02-inapp-semana-scroll.png` (665×605) e `CAP-03-v24-filtro.jpg` (1080×…), ambas de `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v27/fontes/` — as mesmas do candidato B. Derivação por crop + scale lanczos + `setsar=1` (método NS-001 HF v1.1), só para mídia estática; o movimento é nativo da composição.

| Arquivo | Dimensão final | Derivação | Uso |
| --- | --- | --- | --- |
| `assets/filtros-agenda.png` | 900×284 | crop 890×280 em (83,930) de CAP-03 | banda de prova da cena 1 |
| `assets/agenda-filtro-sem-header.png` | 990×710 | crop 1:1 990×710 em (48,520) de CAP-03 | cena 2; sem menu/sino (F-P2), com "Studio Bella – Demonstração" (F-P3) |
| `assets/busca-detalhe.png` | 880×154 | crop 400×70 em (118,1128) de CAP-03, LANCZOS 2,2× | cena 3, campo "Buscar cliente" |
| `assets/filtro-detalhe.png` | 880×147 | crop 400×67 em (462,205) de `filtros-agenda.png`, LANCZOS 2,2× | cena 3, seleção de profissional |
| `assets/cartao-confirmado-topo.png` | 900×140 | crop 309×48 em (77,450) de CAP-02, LANCZOS 2,91× | cena 4, cartão 09:00–12:30 (F-P1) |
| `assets/cartao-concluido-topo.png` | 900×137 | crop 309×47 em (77,350) de CAP-02, LANCZOS 2,91× | cena 4, cartão 16:30–19:00 (F-P1) |
| `assets/provenance.json` | — | registro | fonte, região, escala e SHA-256 de cada mídia acima |

**Componentes gráficos:** nenhum arquivo SVG foi criado — o destaque, os anéis, as varreduras e a pílula são `div`s estilizadas dentro das sub-composições (`c1-bar`, `c1-mask` ×3, `c2-bar`, `c2-panel`, `c2-ring-semana`, `c2-ring-pro`, `c3-panel-busca`, `c3-panel-filtro`, `c3-ring`, `c3-sweep`, `c4-chip-confirmado`, `c4-chip-concluido`, `c4-ring`, `c4-sweep`, `c5-bar`, `c5-domain`, `c5-mask`), sempre com tokens canônicos e somente transform/opacity animados.

**Documentos visuais criados:** `storyboard-r41-candidato-c.md` (beat plan anotado), `verificacao-visual-r41.md` (poses e conferência quadro a quadro), `comparativo-b-c.md` + `comparativo-b-c-painel.png` (grade 2×5).

**Nenhuma captura falsa.** Todas as imagens de UI derivam por recorte/escala das fontes canônicas `editorial-v27` (CAP-02/CAP-03 do ambiente de demonstração Studio Bella). Nenhum dado real: os nomes exibidos são os fictícios do ambiente de demonstração. O projeto C não copia `agenda-semana.png` (esse arquivo existe só nos pacotes NS-001).

## 7. Correções editoriais

| ID | Defeito no B | Correção no C |
| --- | --- | --- |
| F-P1 | Cartão de status exibia a linha "Cliente não identificado" (estado vazio do app). | Recorte de 48 px/47 px na parte superior dos cartões (`cartao-*-topo.png`) remove a linha; chip canônico entra por pop. |
| F-P2 | Captura da agenda trazia o cabeçalho do app (menu, sino de notificação), competindo com o cabeçalho da marca desenhado pela composição. | `agenda-filtro-sem-header.png` recorta abaixo do cabeçalho do app: sem menu e sem sino. |
| F-P3 | Risco de o quadro não deixar claro que se trata de ambiente de demonstração. | Mantido "Studio Bella – Demonstração" visível na captura e microcopy "Ambiente de demonstração — Studio Bella" no hook; cena 5 repete "Imagens de ambiente de demonstração". |

Não aplicadas (fora de escopo ou sem necessidade): textos de cena (claims idênticos aos do B), duração, ordem das cenas, paleta, tipografia, identidade do cabeçalho.

## 8. Motion design

### c1-hook (0–4 s)
- `waterfall-entry`: 3 linhas de título em máscara (yPercent 110→0, power3.out), stagger 0,12 s.
- Highlight amarelo em "sua semana" revelado por varredura de barra (scaleX, power2.out).
- Banda de prova sobe 90 px com fade.
- Batida de respiro ~0,75 s: pulso de opacity/scaleX na barra de acento (paint-only).
- Saída 3,65–4,00 s: grupo sobe 140 px e dissolve (power3.in); cabeçalho permanece.

### c2-agenda (4–10 s)
- Título e subtítulo em máscara (200 px→0, power3.out), stagger 0,14 s.
- Captura 1:1 entra de +110 px com fade (power3.out).
- Guia de atenção: anel 1 no seletor "Semana" (2,0 s local) e anel 2 no campo "Mariana Silva" (2,6 s), entrada `back.out(1.7)`.
- Pulso de anel durante a pausa (paint-only, determinístico).
- Saída padrão 5,65 s local; barra sopra sobre o título aos 4,65 s.

### c3-filtros (10–15 s)
- `spring-pop`: scale 0,92→1 (power3.out), defasagem entre os dois painéis.
- Sweep de 240 px atravessando o painel de busca aos 2,2 s locais.
- Anel envolve o campo de profissional aos 3,0 s, pulso aos 3,8 s.
- Kicker, título e subtítulo com máscara de 260 px.

### c4-status (15–21 s)
- Chips "CONFIRMADO"/"CONCLUÍDO" em cascata com `back.out(1.7)`.
- Sweep de 280 px entre os cartões aos 2,4 s.
- Anel de 190 px sobre o cartão CONCLUÍDO aos 3,2 s, pulso aos 4,0 s.
- Pulso de barra aos 4,8 s.

### c5-cta (21–25 s)
- Barra amarela abre desde o centro (scaleX 0→1, power4.out).
- "Conheça o" sobe 150 px; "Marca Salão" sobe 250 px com `delay: ">-0.35"` (sobreposição intencional de 0,35 s).
- Pílula da URL em `back.out(1.4)`.
- Batida de respiro ~0,70 s (pulso de barra + opacidade do rótulo).
- Único fade do pacote: conteúdo 3,6→4,0 s locais (permitido por ser a última cena).

### Transições
Padrão "clear & enter": saída completa ~0,2 s antes da fronteira; conteúdo da cena seguinte inicia +0,35 s e completa até +1,0 s. Slots nativos não podem se sobrepor (`NATIVE_SLOT_GAP_OR_OVERLAP`), então a sobreposição é coordenada entre timelines contíguas, não dentro de um slot. Um frame no limite (t=10,0 s) foi amostrado e mostrou ambos os conteúdos parcialmente presentes: a falha reportada na revisão de motion era um artefato de amostragem no instante exato da fronteira, não flicker real — documentado em `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/comparativo-b-c.md` e `storyboard-r41-candidato-c.md`.

### Regras anti-excesso
Máximo de 2–4 regras por cena; entradas concluídas até 1,6 s local; stagger ≤ 0,5 s; nenhum frame estático acima de 1,0 s; sem tweens de layout (width/height/top/left); sem loops infinitos; sem `Math.random`/`Date.now`/`performance.now`.

### Ferramentas e comandos usados

```bash
# Gates técnicos (todos exit 0)
.agents/skills/brand-visual-compliance/scripts/validate-brand.py --tenant tenants/marca-salao \
  --request .../pedido-r41-candidato-c.video-request.json --composition .../index.html
python .agents/skills/motion-quality-reviewer/scripts/check-motion.py \
  --project-dir renderers/hyperframes/compositions/marca-salao/r41-candidato-c
node renderers/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs lint .
node renderers/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs check .   # runtime 0.9.103
node .agents/skills/hyperframes-animation/scripts/animation-map.mjs <projeto> --out <projeto>/.hyperframes/anim-map
python tools/render_hyperframes.py --request .../pedido-r41-candidato-c.video-request.json --native --profile 1080x1920 --out <mp4>
python .agents/skills/campaign-factory/scripts/verify-delivery.py --delivery-dir ... --video <mp4> \
  --ffprobe <ffprobe> --expected-duration 25 --width 1080 --height 1920 --fps 30
python tools/video_studio.py --check --json    # diagnóstico de ambiente (Fase L)
python tools/run_tests.py --fast         # 529/530 aprovados, 1 pulado (Fase N e revalidação pós-CI)
```

## 9. Avaliação de qualidade comercial

Notas propostas pela missão (a nota de C é **proposta editorial**; aprovação é do titular):

| Meta | B | C | Nota C | Justificativa |
| --- | --- | --- | --- | --- |
| Qualidade técnica ≥ 9/10 | 9 | 9 | **9** atingida | ffprobe h264 1080×1920 30/1, 25,000 s, 750 frames, 0 áudio; SHA = manifesto; gates exit 0. |
| Clareza da mensagem ≥ 8/10 | 8 | 9 | **9** superada | Uma mensagem por cena com guia visual de onde olhar (anel no pill "Semana"). |
| Identidade visual 8/10 | 7 | 8 | **8** atingida | Mesmos tokens; componentes novos derivados do kit; `validate-brand` exit 0. |
| Legibilidade 8/10 | 7 | 8 | **8** atingida | Título 84–100 px, subtítulo 54–56 px, rótulo de URL 40 px, microcopy 26–28 px; contraste 29/29 pares ≥ AA. |
| Impacto comercial 8/10 | 5 | 8 | **8** atingida (proposta) | Prova de produto no 1º quadro (16,2 % vs 3,1 %), status semântico, CTA dominante. |
| Criatividade 8/10 | 5 | 7 | **7** NÃO atingida | Execução sólida de padrões conhecidos, sem conceito visual novo. Declarado em vez de inflado. |
| Dinamismo visual 8/10 | 4 | 8 | **8** atingida | 144 tweens, 0 dead zones; nenhuma cena congelada. |

## 10. Comparação Candidato B × Candidato C

### Ocupação de pixels (luma > 60, mesmos instantes)

| Tempo | Cena | B | C |
| --- | --- | --- | --- |
| 2 s | 1 hook | 3,1 % | 16,2 % |
| 8 s | 2 agenda | 33,3 % | 35,7 % |
| 13 s | 3 busca/filtros | 24,8 % | 14,8 % (painéis desenhos; no B o brilho inclui recortes crus) |
| 18 s | 4 status | 2,4 % | 14,3 % |
| 23 s | 5 CTA | 2,3 % | 4,3 % |

### Quadro comparativo (11 critérios)

Resumido aqui; versão completa em `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/comparativo-b-c.md` e painel em `05-comparativo/`:

Abertura, identidade, aproveitamento da tela, tamanho das capturas, legibilidade, ritmo, motion design, transições, clareza comercial, CTA e qualidade técnica. Em 10 dos 11 critérios C supera B; no critério 11 (qualidade técnica) C **mantém** 9/10: os dois MP4 têm o mesmo contêiner e o mesmo perfil medido (h264 Constrained Baseline level 40, yuv420p, 1080×1920, 30/1, 750 frames, 25,000 s, 0 áudio). A nota de revisão anterior descrevia o B como perfil "High" — a medição com ffprobe em 06/12 não confirma essa diferença, e o critério 11 foi reescrito com os números reais.

## 11. Testes

| Teste | Ferramenta | Resultado |
| --- | --- | --- |
| Conformidade de marca e claims | `validate-brand.py` | exit 0 — "OK: conformidade tecnica de marca e VIDEO CLEAN verificada" |
| Sidecars de motion | `check-motion.py --json` | exit 0 — 6 sidecars, 37 asserções, durações 25/4/6/5/6/4 s, 0 erros |
| Estrutura da composição | `hyperframes lint` (runtime 0.9.103) | rc 0 — 6 arquivos, **0 erros, 0 avisos** (reexecutado em 06/12) |
| Runtime da composição | `hyperframes check` (cache/TEMP confinados em `.workspace/tmp/r41/hfcheck`) | rc 0 — **0 erros, 0 warnings, 1 info `audio_none`**; relatório `…/.hyperframes/artifacts/checks/7426bf9b-919d-4ac3-8cef-012f870b58b5.json`; Chrome não abortou nesta estação em 06/12 |
| Mapa de animação | `animation-map.mjs` | **144 tweens, 144 mapeados, 0 micro-tweens pulados, 0 dead zones** — registro da execução na Fase G, em `qa-audiovisual-r41.md`; na Fase T o re-run exigiu bootstrap de rede (`@hyperframes/producer` ausente do runtime local), o que **não foi feito** por restrição de instalação |
| Integridade da entrega | `verify-delivery.py` | **rc 0 / ok:true** para C (1 stream de vídeo, 0 áudio, h264 yuv420p 1080×1920 @ 30,0, 25,0 s; 10 PNG de prova; narração 1.825 caracteres) e para B (ok:true, 12 PNG). O gate devolve `humanReviewRequired: true` com `approvals {visual:false, commercial:false}` — ou seja, aprovações humanas seguem pendentes por desenho. |

**Observação de contrato (reproduzida na Fase T):** o verificador espera PNGs e `04-legendas/*.txt` **dentro do `--delivery-dir`**. Chamado contra a pasta física montada nesta missão, ele retornou `PNG_COUNT_INSUFFICIENT` e `NARRATION_TXT_MISSING`; os mesmos comandos com `--png-dir` e `--narration-file` explícitos passam. Não é defeito da peça nem do gate: é o layout do pacote físico (pastas temáticas `01-…`/`02-…`) que difere do layout padrão que o script assume. Registrado aqui para que a próxima execução use as flags corretas.
| Suita do repositório | `tools/run_tests.py --fast` | **529/530 aprovados, 0 falhas, 0 erros, 1 pulado** em 327,7 s (34 módulos), incluindo `tools/tests/test_tenant_contracts.py` |
| Entrega física | `sha256sum -c 07-hashes.sha256` | **19/19 OK** (regenerado na Fase T: lista agora cobre todos os arquivos do pacote, exceto o próprio `.sha256`) |
| MP4 | `ffprobe -show_streams` | exatamente 1 stream (vídeo), nenhum áudio |

Nenhum teste falhou na campanha. As falhas encontradas no repositório vieram da CI (ver §13) e estão resolvidas.

## 12. Render

- **Quantos renders:** 1 export oficial do candidato C registrado nos artefatos (Fase I). A Fase M teve tentativas de render pelo caminho padrão abortadas pelo Chrome na estação; a Fase E usou o caminho de fallback. Nenhum `.log` dedicado dessas tentativas foi preservado, então **não afirmo contagem nem duração delas** — a evidência sobrevive nos registros das fases. **0 renders do candidato B nesta missão:** a referência é o MP4 existente da R4, copiado e verificado por ffprobe, não regerado.
- **Qual falhou e por quê:** as tentativas da Fase M falharam por abort do Chrome dentro do sandbox local, sem alterar a composição. Política cumprida: o sandbox do Chrome **não foi desativado**; nenhuma tentativa equivalente foi repetida sem mudança de causa, e a saída foi o caminho de render oficial. Em 06/12 o `hyperframes check` rodou na mesma estação **sem** reproduzir o abort.
- **Tempo (medido pelos carimbos dos artefatos, 06/12, hora local):** rascunhos 08:41:15→08:43:37 · cache conferido 08:43:25 · **export do MP4 concluído 08:44:59 (≈ 94 s de render para 750 frames)** · 10 poses extraídas 08:45:52→08:50:11 · comparação B×C 08:58:42→09:04:13 · painel 09:04:56. Janela total da Fase I: ≈ 24 minutos.
- **Tamanho final:** candidato C = 2.118.133 bytes (2,02 MiB); candidato B = 1.549.129 bytes. ffprobe nos dois: mesma geometria (1080×1920), mesmo fps (30/1), mesmo total de frames (750), mesma duração (25,000 s), mesmo perfil (h264 **Constrained Baseline**, level 40, yuv420p) e **zero faixa de áudio nos dois**. A diferença é de bitrate: 494 kbps no B contra 677 kbps no C (+37 %), coerente com a densidade de conteúdo por quadro que a Fase J mediu (bandas, painéis e cartões desenhados), não com mudança de perfil ou de motor.
- **Arquivos gerados:** 1 MP4 do candidato C + 10 poses PNG de verificação em `.workspace/worktrees/r41/.workspace/tmp/r41/render-frames/` e 17 PNG de pares B×C em `…/tmp/r41/comparacao/`. Nada disso é versionado; o MP4 do candidato B **não** foi regerado (cópia byte-idêntica do pacote da R4, hash conferido).

## 13. Correções de fábrica

- **Aplicadas durante o desenvolvimento: 0** (Fase P). Quatro observações técnicas foram registradas sem correção: (a) a API de criação de trabalho não aceita `id`/`compositionId`, forçando o nome slug; (b) a UI não permite editar um trabalho órfão, mas `POST /api/works/create` com `videoRequestPath` resolve; (c) `tools/render_local.py` é rastreado como sujo na base compartilhada e **não foi tocado**; (d) a verificação de mídia de upload não usa `package_digest` (fora do escopo R4.1).

- **Aplicadas após a CI (06/12, 1 correção em 3 arquivos, commit `dad2141`):** a CI da PR #59 falhou nos dois jobs de render local (ubuntu e windows) com determinismo total. Causa-raiz, na ordem:
  1. `test_05b_hyperframes_native_project_policy_is_validated` comparava o conjunto de hashes **literal** pinado no teste com o conjunto lido de `guardrails.json`. A R4.1 adicionou o projeto nativo `r41-candidato-c` como 5º hash ao allowlist, e o teste — contrato congelado da fábrica — falhou. Precedente exatamente igual em `docs/auditorias/RELATORIO-I-006-CONSOLIDACAO-2026-12-02.md` ("Allowlist do HyperFrames: 4 hashes"). **Correção: atualizar o pino, preservando a semântica do contrato** (nenhuma lógica alterada).
  2. Na estação da CI o mesmo `native_project_inventory()` produzia hash diferente do registrado. Diagnóstico com script próprio (23 arquivos, hash em disco vs. hash com bytes do índice Git): `vendor/gsap.min.js` estava com **10 bytes de CR** no disco e **0 no objeto Git** (72.935 B vs 72.925 B) — o blob commitado havia sido LF-normalizado. Isso é ACH-01: para projeto nativo, os bytes do arquivo **são** o hash. **Correção: `.gitattributes` com `-text` no JS vendorizado do projeto + `text eol=lf` nos artefatos de texto** e `git add --renormalize` — o mesmo padrão já aplicado em `ns001-hf-v1` (HF-006) e `ns001-hf-v11` (HF-007).
  3. Validação local: `git cat-file` vs disco = **0 diferenças** nos 23 arquivos do projeto; inventário recalculado em **4 normalizações** (cru, LF, CRLF, reordenado) sempre `5496f905ff6f…` = hash registrado. Suita `--fast` 529/530 (1 pulado, 0 falhas, 0 erros).

- **Nota honesta:** `git diff --check --cached` sinalizou "trailing whitespace" nos CR preservados de `vendor/gsap.min.js`. É o efeito desejado da regra `-text` (arquivo binário-contratado, não fonte editável), e a CI não executa gate de whitespace. Nada foi disfarçado: o motivo consta da mensagem do commit.

## 14. Recursos pagos

**Nenhum.** Nenhum serviço externo foi contratado, nenhuma API paga foi chamada, nada foi publicado ou agendado. Custo de render: tempo de máquina local. O painel do Video Studio foi usado em modo sandbox/local com `autoPublish: false`.

## 15. Pendências humanas

| # | Pendência | Quem decide | Onde está o material |
| --- | --- | --- | --- |
| 1 | Qual candidato vai para campanha (B ou C) | Titular | `.workspace/entregas/r41/05-comparativo/` + `06-legendas/` |
| 2 | Nota de impacto comercial e de criatividade | Titular (C propõe 8 e 7) | `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/comparativo-b-c.md` §2 |
| 3 | Aprovação editorial das legendas FB/IG | Titular | `entregas/r41/06-legendas/legenda-facebook.txt` e `legenda-instagram.txt` (originais versionados em `r41-candidato-c/legenda-{facebook,instagram}-r41-candidato-c.txt`) |
| 4 | Autorização de publicação/agendamento | Titular (não autorizada nesta missão) | — |
| 5 | Arte de capa | Titular (avaliada e **não produzida**) | `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/cta-e-destinos-r41.md` |
| 6 | Merge/retarget da PR #59 | Titular (PR é Draft; #58 e #51 preservadas) | https://github.com/Jonatasbottaro/marcasalao-marketing/pull/59 |
| 7 | `.srt` do candidato C | Titular — não produzido, por paridade com o pacote da R4 (B também não tem); gera-se do `narracao.txt` sem render novo | `04-legendas/r41_candidato_c_narracao.txt` |

## 16. Arquivos importantes

Diff da PR #59 contra `origin/feat/r4-primeira-campanha-piloto` (medido em 06/12): **42 arquivos alterados, +1.570 / −1 linha**. Distribuição: 15 em `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/`, 23 no projeto nativo `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/` (10 em `compositions/`, 7 em `assets/`, 3 em `vendor/`, 3 na raiz do projeto), 1 em `tools/tests/`, 1 em `tenants/marca-salao/`, 1 em `04-legendas/`, 1 `.gitattributes`. A única linha removida está em `tenants/marca-salao/guardrails.json` (a allowlist ganhou o 5º hash). Nenhum arquivo do Candidato B, da PR #58 ou da PR #51 aparece no diff.

### Composição e projeto nativo (versionados)

| Caminho | Conteúdo |
| --- | --- |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/pedido-r41-candidato-c.video-request.json` | pedido de produção do C |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/direcao-de-cenas-r41.md` | direção criativa |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/roteiro-visual-r41.md` | roteiro por cena |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/storyboard-r41-candidato-c.md` | storyboard com beat plan e anotações de movimento |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/qa-audiovisual-r41.md` | QA audiovisual (poses, gates, ressalvas) |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/comparativo-b-c.md` | comparativo 11 critérios + notas |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/cta-e-destinos-r41.md` | CTA, destinos, regras por rede |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/legenda-{facebook,instagram}-r41-candidato-c.txt` | legendas por rede |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/fase-p-correcoes-fabrica.md` | Fase P: correções de fábrica + aditamento pós-CI |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/fase-l-studio-r41.md` | Fase L: trabalho no Video Studio e classificação Studio/Skill/Código |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/verificacao-visual-r41.md` | conferência quadro a quadro |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/ressalvas-identidade-r41.md` | ressalvas de identidade e desvio de tipografia |
| `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/exploracao-hyperframes-r41.md` | exploração técnica do motor |
| `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/index.html` | host da composição |
| `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/compositions/c1-hook.html` … `c5-cta.html` (+ os 5 `.motion.json` ao lado) | 5 sub-composições |
| `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/c*.motion.json` | 6 sidecars de motion |
| `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/narracao.txt` | narração canônica do projeto |
| `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/assets/provenance.json` | proveniência das mídias |
| `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/vendor/gsap.min.js` | GSAP vendorizada (regra `-text`) |
| `tenants/marca-salao/guardrails.json` | allowlist com o hash `5496f905ff6f…` |
| `tools/tests/test_tenant_contracts.py` | pino do contrato (5 hashes) |
| `.gitattributes` | regras de EOL/`-text` do projeto nativo do C |

### Entregáveis de legenda (versionados)

| Caminho | Conteúdo |
| --- | --- |
| `04-legendas/r41_candidato_c_narracao.txt` | narração PT-BR por cena e tempos (canônico) |

**Desvio declarado:** nenhum `.srt` foi produzido para a R4.1. O pacote da R4 (candidato B) também não tem — `pacote-avaliacao/03-narracao.txt` é o único texto temporizado daquela entrega — e o gate `brand-visual-compliance` trata legenda temporizada como opcional no modo VIDEO CLEAN. A regra geral de produção pede o `.srt`; gerá-lo a partir do `narracao.txt` não exige render novo e fica como decisão do titular (item 7 de pendências).

### Integridade da entrega física

| Caminho | Conteúdo |
| --- | --- |
| `<RAIZ>/.workspace/entregas/r41/MANIFESTO.json` | manifestos das duas peças, política VIDEO CLEAN, `pendente: []` |
| `<RAIZ>/.workspace/entregas/r41/07-hashes.sha256` | 19 arquivos (todo o pacote exceto ele mesmo), `sha256sum -c` 19/19 OK |
| `<RAIZ>/.workspace/entregas/r41/LEIA-ME.md` | como comparar B e C |
| `<RAIZ>/.workspace/entregas/r41/CHECKLIST.md` | checklist técnico e pendências humanas |
| `<RAIZ>/.workspace/entregas/r41/01-candidato-b/` | `candidato-b.mp4`, `delivery-manifest.json`, `status-candidato-b.md` |
| `<RAIZ>/.workspace/entregas/r41/02-candidato-c/` | `candidato-c.mp4`, `delivery-manifest.json`, `narracao-studio.txt` |
| `<RAIZ>/.workspace/entregas/r41/03-narracao/r41_candidato_c_narracao.txt` | narração canônica |
| `<RAIZ>/.workspace/entregas/r41/04-roteiro/` | `storyboard-r41-candidato-c.md`, `pedido-r41-candidato-c.video-request.json`, `cta-e-destinos-r41.md`, `ressalvas-identidade-r41.md` |
| `<RAIZ>/.workspace/entregas/r41/05-comparativo/` | `comparativo-b-c.md`, `comparativo-b-c-painel.png`, `qa-audiovisual-r41.md` |
| `<RAIZ>/.workspace/entregas/r41/06-legendas/` | `legenda-facebook.txt`, `legenda-instagram.txt` |

### Projeto nativo versionado (23 arquivos rastreados)

`renderers/hyperframes/compositions/marca-salao/r41-candidato-c/` = `index.html` + `index.motion.json` + `compositions/c1-hook..c5-cta` (5 HTML + 5 sidecars) + `assets/` (6 PNG + `provenance.json`) + `narracao.txt` + `vendor/` (`gsap.min.js`, `arimo-latin-400-normal.woff2`, `arimo-latin-700-normal.woff2`). Hash do inventário registrado em `tenants/marca-salao/guardrails.json` e pinado em `tools/tests/test_tenant_contracts.py` (5 hashes).

### Evidência local de execução (`.workspace/` da worktree, não versionada)

| Caminho | Conteúdo |
| --- | --- |
| `.workspace/worktrees/r41/.workspace/studio/works/r41-candidato-c/` | `work.json`, `drafts/`, `media/` (6 mídias byte-idênticas), `deliveries/hyperframes/instagram-reels-video/` (MP4 + manifest + narração; id da execução `f64fb9fd05ea…`) |
| `.workspace/worktrees/r41/.workspace/tmp/r41/render-frames/` | 10 PNG de poses do candidato C |
| `.workspace/worktrees/r41/.workspace/tmp/r41/comparacao/` | 17 PNG — pares B×C nos 5 tempos, `filter.txt` e `graph-inline.txt` da métrica de luma |
| `.workspace/worktrees/r41/.workspace/tmp/r41/auditoria-b/` | 15 PNG do B + `medir.py` |
| `.workspace/worktrees/r41/.workspace/tmp/r41/recortes/` | 9 PNG de recortes candidatos (antes da seleção final) |
| `.workspace/worktrees/r41/.workspace/tmp/r41/` | `monta-entrega.py`, `fase-r-entrega.py`, `confere-hash-nativo.py`, `r41-hash.mjs`, `create-work.json`, `cache-antes.json`, `missao-r41-extract.md` |
| `<RAIZ>/.workspace/logs/r41/` | `RELATORIO-R41-REFINAMENTO-CRIATIVO.md` (este arquivo) |
| `<RAIZ>/.workspace/tools/ffmpeg/` | ffmpeg/ffprobe portáteis já existentes na estação, usados somente em modo leitura |

Os renders desta missão não geraram `.log` dedicados em `logs/`: a evidência de cada exportação é o `delivery-manifest.json` do Studio (hash, bytes e ffprobe) e o `cache-antes.json`/`frames` acima.

### Estado do Git

- Branch da missão (head da PR #59): `feat/r41-refinamento-motion-comercial` — 7 commits:
  `2b69d28` feat (composição nativa, 24 arquivos) · `bc77152` docs (pedido, direção, roteiro, storyboard, QA, comparativo, 15 arquivos) · `a84c1f6` docs (narração canônica em `04-legendas/`) · `dad2141` fix (pino do contrato + `-text`/`eol=lf`, 3 arquivos) · `2e2e7e6` docs (aditamento pós-CI da Fase P) · `de12835` docs (critério 11 do comparativo com medição real).
- PR: **#59** (Draft, base `feat/r4-primeira-campanha-piloto` = branch da PR #58) — https://github.com/Jonatasbottaro/marcasalao-marketing/pull/59
- Ref remota duplicada `feat/r41-candidato-c-motion-comercial`: criada por um `push` com refspec trocado durante a missão; contém os mesmos commits e **nenhuma PR**. Não foi removida (excluir branch remota exige autorização do titular).
- PR #58 (head `a1720130…`) e PR #51 (head `3a454b12…`) **intactas**; #51 mesclada (`8cfaea8a`), #58 aberta.

### CI aplicada à head

| Head | Run | Workflow | Jobs | Resultado |
| --- | --- | --- | --- | --- |
| `a84c1f6` | 47648076002 | Validar render local de prova | ubuntu + windows render real | **FAIL** (test_05b, hash nativo) → originou `dad2141` |
| `dad2141` | 47659647319 | Validar motor HyperFrames | ubuntu + windows | **SUCCESS** (14:16–14:23Z) |
| `dad2141` | 47659647240 / 47659642117 | Validar render local de prova | ubuntu + windows (push + PR) | **SUCCESS** (4 jobs) |
| `de12835` | 47662385842 | Validar motor HyperFrames | ubuntu (2,4 min) / windows (8,1 min) | **SUCCESS** |
| `de12835` | 47662385807 | Validar render local de prova | ubuntu render real (50,8 min) / windows render real (73,8 min) | **SUCCESS** |

**Resultado final da CI na head `de12835`: 4/4 checks SUCCESS, sem rerun** (coletado via `gh pr view 59 --json statusCheckRollup` em 06/12 ~15:56Z). O ciclo anterior, em `a84c1f6`, havia falhado nos dois jobs de render real pela asserção de allowlist; `dad2141` corrigiu e os dois heads seguintes passaram. O Windows ficou a ~16 min do teto de 90 min do job — margem apertada, registrada como risco de estação, não da peça.

Leitura dos gatilhos: `local-render-validation.yml` filtra por caminhos (`tools/**`, `platform/**`, `tenants/**`, `docs/**`, `02-reels-shorts/deliveries/**` entre outros) — os commits de docs desta missão, em `02-reels-shorts/r4-agenda-por-profissional/**`, não ampliam o conjunto de gates; o motor HyperFrames não tem filtro de caminhos e por isso roda em todo push/PR. Nenhum render local novo foi disparado pela estação nesta fase.

---

## Critérios de aceitação da missão

| Critério | Estado | Evidência |
| --- | --- | --- |
| Não alterar a campanha original | OK | Nenhum arquivo de B modificado; diffs só em caminhos `r41-candidato-c/`, `04-legendas/r41_*`, guardrails/teste/gitattributes. |
| Não modificar NS-001, NS-002 ou o restante da R002 | OK | Nenhum desses caminhos aparece nos commits. |
| Não publicar nem agendar | OK | `autoPublish: false`; nenhuma chamada de publicação. |
| Não contratar serviços | OK | §14 — nenhum recurso pago. |
| Não desativar o sandbox | OK | Fallback pelo caminho de render oficial; política registrada. |
| Não salvar MP4 no Git | OK | `git ls-files '*r41*candidato*c*.mp4'` vazio; MP4 só em `.workspace/`. |
| Não criar assets falsos | OK | `provenance.json` com origem e SHA-256 de cada recorte. |
| Não usar dados reais | OK | Ambiente de demonstração Studio Bella; microcopy e SRT declaram isso. |
| Não fazer promessas falsas | OK | `validate-brand.py` exit 0 (gate de claims). |
| Não modificar Salão02 | OK | Nenhum caminho de Salão02 nos commits. |
| Não alterar a identidade oficial da marca | OK | Tokens canônicos; componentes novos derivados, sem nova paleta. |
| Não interferir em branches/worktrees de outras sessões | OK | `git worktree list` só confirma a r41 própria; nenhuma branch alheia movida. |
| Não executar merge | OK | PR #59 continua Draft. |
| Não alterar permanentemente a política VIDEO CLEAN | OK | MP4 com 0 streams de áudio; narração em TXT. |
| Não destruir ou re-renderizar o Candidato B sem necessidade | OK | B não foi regerado; MP4 existente copiado e verificado. |
| Criar um candidato C claramente superior | OK (proposta) | §9, §10; aprovação humana pendente. |
| Entregar vídeo MP4 sem áudio | OK | ffprobe: 1 stream de vídeo, nenhum áudio. |
| Entregar storyboard anotado | OK | `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/storyboard-r41-candidato-c.md` (+ cópia física em `entregas/r41/04-roteiro/`). |
| Entregar QA visual | OK | `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/qa-audiovisual-r41.md` e `verificacao-visual-r41.md` com poses e gates. |
| Entregar relatório final | OK | este arquivo. |
| Executar os gates de motion e marca | OK | §11. |
| Validar os entregáveis com ffprobe | OK | §11, §12. |
| Registrar ressalvas de aprovação humana | OK | `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/ressalvas-identidade-r41.md` + `CHECKLIST.md` da entrega física. |
| Manter histórico auditável | OK | 6 commits, PR Draft, manifesto, hashes, logs. |

## Itens da autorização de fechamento

| # | Item da autorização | Estado | Onde |
| --- | --- | --- | --- |
| 1 | Confirmar criação da PR (número, URL, HEAD, base) | OK | §16 "Estado do Git" — PR #59, head `de12835`, base `feat/r4-primeira-campanha-piloto`. |
| 2 | Preservar PR #58 e PR #51 | OK | heads `a1720130` / `3a454b12` inalterados; nenhum comentário ou fechamento. |
| 3 | Conferir arquivos versionados e os três commits temáticos | OK | §16 — commits originais `2b69d28`/`bc77152`/`a84c1f6` + `dad2141` (fix exigido pela CI) + `2e2e7e6`/`de12835` (correções documentais da Fase T). |
| 4 | Verificar os workflows de CI aplicáveis | OK | §16 "CI aplicada à head" — 4/4 SUCCESS em `de12835` (motor ubuntu/windows + render real ubuntu/windows), sem rerun. |
| 5 | Concluir a Fase T e o relatório final | OK | este arquivo. |
| 6 | Confirmar caminhos físicos de B e C | OK | §16 e `CHECKLIST.md`. |
| 7 | Informar caminhos absolutos dos MP4s, comparativo, storyboard, narração e pacote | OK | §16 e resumo final da missão. |
| 8 | Reconfirmar existência, tamanho e SHA-256 do candidato C | OK | 2.118.133 B · `ae7919b1b6db41c4c87c1e1eaac77fdc49dba8eca93b7c6d28c1c3c9098484e5`. |
| 9 | Encerrar exclusivamente os servidores da missão | OK | Porta 8795 livre em 06/12 (netstat: 26 sockets em escuta, nenhum de `node.exe`/`python.exe`); nenhuma instância de navegador de outras sessões foi encerrada. |
| 10 | Preservar a worktree r41 e todas as entregas | OK | Nada removido; `.workspace/worktrees/r41` e `entregas/r41` intactos. |
| 11 | Registrar as limitações de produção/edição de composições nativas pelo Video Studio | OK | §15/§13(a)(b) e `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/fase-l-studio-r41.md` — semeadura por VideoRequest e `nativeProject` são API-only; a UI não expõe esses campos e um trabalho órfão não é reaberto; o hash nativo depende dos bytes em disco, fora do controle da UI. |
| 12 | Registrar, sem implementar, a oportunidade de preset comercial reutilizável | OK | "Oportunidade futura" abaixo. |

**Oportunidade futura (registrada, não implementada):** transformar a composição R4.1 em preset comercial reutilizável — extrair `c1..c5` como template parametrizado por tenant (tokens de `frame.md`, texts, 6 mídias, timings), com `preset.json` no registry local e validação de slot/beat automática. Requisitos a investigar: (i) contrato de template no HyperFrames para parâmetros de sub-composição; (ii) permitir editar projeto nativo pela UI do Video Studio (hoy API-only); (iii) gate de hash por preset. Nenhum código foi escrito para isso.

---

## Handoff obrigatório (AGENTS.md)

- **Raiz oficial do projeto nesta estação:** `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (checkout principal; `git rev-parse --show-toplevel` dentro da worktree devolve o caminho dela, por isso a raiz foi resolvida no checkout principal).
- **Worktree da missão:** `.workspace/worktrees/r41` (branch `feat/r41-refinamento-motion-comercial`) — **preservada** por autorização de fechamento, item 10. Nenhuma worktree foi criada ou removida nesta etapa de fechamento.
- **Diretórios auxiliares usados, todos sob `<RAIZ>`:** `.workspace/entregas/r41/` (pacote físico), `.workspace/logs/r41/` (este relatório), `.workspace/tmp/r41/` (scripts de apoio, `auditoria-b/`, `hfcheck/`, `recortes/`, `render-frames/`, `comparacao/`), `.workspace/worktrees/r41/.workspace/{studio,tmp,devlogs}` (estado interno do Studio/CLI dentro da própria worktree), `.workspace/tools/ffmpeg/` (binários portáteis pré-existentes, uso somente leitura).
- **Arquivos permanentes no Git:** os 42 arquivos do diff da PR #59 (docs da campanha, projeto nativo HyperFrames, `04-legendas/`, `tenants/marca-salao/guardrails.json`, `tools/tests/test_tenant_contracts.py`, `.gitattributes`). Nada essencial ficou só em `.workspace/`.
- **Mantidos somente em `.workspace/` (por política):** os dois MP4s, `MANIFESTO.json`, `CHECKLIST.md`, `LEIA-ME.md`, `07-hashes.sha256`, frames de amostragem, caches `.hyperframes/`, este relatório.
- **Ferramentas portáteis:** ffmpeg/ffprobe já instalados na estação em `.workspace/tools/ffmpeg/`; nenhuma instalação global, nenhum download novo, nenhuma dependência adicionada (`@hyperframes/producer` não foi instalado — ver ressalva do animation-map).
- **Temporários:** não removidos nesta fase, porque o item 10 da autorização manda preservar as evidências da missão para a avaliação visual. Removíveis depois da decisão do titular com `git worktree remove` + `git worktree prune` sobre `.workspace/worktrees/r41` e exclusão de `.workspace/tmp/r41/`.
- **Estado Git:** worktree `## feat/r41-refinamento-motion-comercial...origin/feat/r41-refinamento-motion-comercial` (limpa, em sincronia). Checkout principal `## main...origin/main [behind 252]` com alterações **de outras sessões** (`M tools/render_local.py`, não rastreados `.qoder/`, `skills-lock.json` e arquivos do NS-001) — nada foi tocado, stashado ou commitado ali.
- **Exceção declarada:** o harness do Qoder grava saídas de ferramentas MCP maiores que o limite de contexto em `%TEMP%\qoder-mcp-outputs\` (ex.: o dump de `taskflow_status` lido nesta etapa) e stdout de tarefas em `%TEMP%\qoder-cli\<workspace>\<session>\tasks\`. São artefatos de transporte do próprio aplicativo, criados e controlados por ele, não arquivos do projeto; nada do conteúdo do projeto foi salvo, gerado ou mantido fora de `<RAIZ>`.

---

## Parecer final

**GO COM RESSALVAS** para **revisão visual humana**.

Fundamento: todos os gates técnicos passam (marca, motion, lint, check, animation-map, suita fast 529/530 com 0 falhas, verificação de entrega, ffprobe), a entrega física está verificada byte a byte, a campanha original e os candidatos A/B permanecem intactos, nenhum recurso pago foi usado e nada foi publicado ou agendado. As ressalvas são exatamente as que dependem de decisão humana: escolha entre B e C, notas de impacto comercial e criatividade (7/10 em criatividade é limitação real declarada), aprovação das legendas e a arte de capa não produzida.

Este parecer **não declara aprovação comercial** da campanha. A campanha não está aprovada para publicação enquanto o titular não decidir.

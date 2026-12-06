# Direção de cenas — R4.1 Candidato C (Motion Comercial)

## Identificação

- Campanha: `r4-agenda-por-profissional-001` — refinamento R4.1 "Candidato C — Motion Comercial"
- Tenant: `marca-salao`
- Perfil/geometria: instagram-reels-video, 1080x1920 (9:16), 30 fps
- Duração total: 25 s (cenas 4/6/5/6/4)
- Responsável pela direção: agente autônomo R4.1 (sessão 3bcd1d6a), em nome do titular
- Estado: `draft` — não representa aprovação visual ou comercial.
- Base: candidato B (PR #58) preservado sem alteração; este documento descreve apenas o candidato C.

## Briefing

- Objetivo: elevar impacto comercial, criatividade e dinamismo do reel R4 mantendo fidelidade ao produto (agenda por profissional) e os contratos de marca.
- Público: gestores(as) de salão e estúdios de beleza que acompanham a agenda pelo celular.
- Dor/tensão: agenda dispersa por profissional/período/status; quem vê o vídeo precisa entender o diferencial em segundos.
- Transformação desejada: de "tutorial institucional" para "prova de produto com ritmo comercial".
- Evidências disponíveis: auditoria do candidato B (Fase D) — ocupação 4,0% (hook), 34,3% (agenda), 28,7% (recortes), 20,0% (cartões), 3,0% (CTA); cena 1 byte-idêntica entre 2,5s e 4,6s; metade inferior da tela vazia nas cenas 1 e 5.
- Claims proibidos relevantes: whatsapp/sms/lembrete/24h/automático*/confirmação automática/envio automático/redução de faltas/zero faltas/no-show/faturamento/agenda sempre cheia; UI de pagamento/cobrança/checkout/cartão (guardrails.json). CTA permitida: "Conheça o Marca Salão" + marcasalao.com.br, sem botão clicável simulado.

## Tese criativa

O candidato B perde o momento mais caro do vídeo: os primeiros três segundos mostram uma tela 96% vazia e parada, e a CTA final repete o erro com 97% de tela vazia. O C mantém o mesmo produto, as mesmas capturas reais e as mesmas palavras, mas converte cada cena em prova visível: tipografia grande que chega em batida, capturas reais do produto ocupando o quadro vertical dentro das áreas seguras, destaques gráficos que apontam onde olhar, e uma CTA com presença física. A agenda por profissional deixa de ser descrita e passa a ser demonstrada — o movimento existe para orientar a leitura, nunca por si só (§26 da missão: não confundir complexidade com qualidade).

## Palavras-chave

1. Prova visível
2. Ritmo
3. Foco guiado
4. Vertical cheio
5. CTA com peso

## Comparação das três direções consideradas

| Direção | Essência | Contra o diagnóstico do B | Riscos | Veredito |
| --- | --- | --- | --- | --- |
| A — SaaS Premium | Calma institucional: blur crossfades, tipografia espaçada, ritmo lento | Não corrige dinamismo 4/10 nem impacto 5/10; mantém aparência de tutorial | Reproduziria as notas atuais | Descartada como principal |
| B — Motion Comercial | Tipografia cinética + capturas ampliadas + destaques que apontam + transições coordenadas | Ataca diretamente os três pontos mais fracos (impacto, criatividade, dinamismo) sem inventar features | Excesso de movimento se desenfrear — controlado por teto de regras por cena e revisão motion | **Escolhida** |
| C — Demonstração Guiada | Passo a passo narrado com cursor/ordem numerada | Legível, mas devolve o tom de tutorial e exige overlays de interação (cursor fake) | Simular interação que não ocorreu | Elementos absorvidos (ordem de leitura guiada via destaques) |

**Escolha: B — Motion Comercial**, absorvendo da C o princípio de guiar a leitura com destaques gráficos (não com cursor simulado). Justificativa: única direção que ataca simultaneamente as três notas mais baixas do B (impacto comercial 5, criatividade 5, dinamismo 4) usando apenas recursos autorizados (composição nativa HyperFrames, capturas existentes, elementos gráficos originais), sem claims novos e sem alterar identidade.

## Direção visual

- Tokens canônicos consultados: `tenants/marca-salao/frame.md`, `tenants/marca-salao/brand-kit.json`, `tenants/marca-salao/guardrails.json`; fonte de verdade estrutural: `renderers/hyperframes/compositions/marca-salao/ns001-hf-v11/` (arquitetura nativa já renderizada e aceita).
- Hierarquia: título grande (Arimo 700) ACIMA ou junto da prova; captura real como protagonista do quadro; microcopy de ambiente demonstrativo sempre visível; CTA com escala dominante no endcard.
- Tratamento de mídia: capturas Lanczos já derivadas em `ns001-hf-v11/assets/` (agenda-semana, filtros-agenda, filtro-detalhe, cartao-confirmado, cartao-concluido, endcard) e novas derivações documentadas em proveniência; nada de captura falsificada.
- Motion dominante: entradas com direção consistente (subida), água em cascata no hook (waterfall-entry), pop suave (spring-pop, power3.out, sem overshoot) em cartões/chips, varredura de marcador amarelo #F5C107 para guiar o olho, nudge-curve para reposicionar grupo.
- Ritmo e transições: padrão único "clear & enter" — últimos ~0,4s da cena N o grupo de conteúdo desliza para fora (power3.in); primeiros ~0,4s da cena N+1 o grupo entra de baixo (power3.out); header e fundo permanecem contínuos. Projeto nativo não admite gap nem overlap entre slots (native-project.mjs:280 NATIVE_SLOT_GAP_OR_OVERLAP), portanto a transição é coordenada entre as timelines contíguas. Acento único: varredura de barra amarela na entrada do endcard. Última cena pode fazer fade out (exceção documentada).
- Áreas seguras e crop: texto essencial/CTA/prova de informação dentro do box do GUARDRAILS-VISUAIS §4 (y 288–1248, x 120–888; abaixo de y=840 limite direito x=780); capturas podem sangrar até o usefulRect do perfil (x 64–1014, y 268–1247); header acima de y=288 permitido; validação em fotogramas reais (Fase I/N).

## Plano por cena

| # | ID | Função | Início–fim | Texto editorial | Narração externa (PT-BR, TXT separado) | Motion | Componente | Evidência |
|---|---|---|---|---|---|---|---|---|
| 1 | r41-c1-hook | hook | 0–4s | Título "Cada profissional, sua semana" + sub "A agenda do salão organizada por quem atende" | "Você sabe quantos atendimentos cada profissional do seu salão tem nesta semana? No Marca Salão, a agenda organiza por quem atende." | waterfall-entry do título em beats; captura agenda-semana entra em ~0,8s; varredura amarela no trecho "sua semana"; movimento contínuo | composição nativa c1 | agenda-semana.png (Lanczos de CAP-02, proveniência v11) |
| 2 | r41-c2-agenda | demonstração | 4–10s | Título "A semana de cada profissional" + microcopy "Ambiente de demonstração — Studio Bella" | "Aqui está a semana de 23 a 29 de novembro no ambiente de demonstração, com o profissional Mariana Silva selecionado." | handoff de entrada; captura CAP-03 ampla (usefulRect); marcador amarelo no filtro "Semana"; círculo desenhado no filtro de profissional | composição nativa c2 | CAP-03-v24-filtro.jpg (region app-agenda-filtro) |
| 3 | r41-c3-filtros | demonstração | 10–15s | Título "Busque e filtre o atendimento" | "Você pode buscar um cliente, filtrar por profissional ou por status — a listagem reage a cada recorte." | spring-pop sequencial dos recortes (stagger ≤0,5s); destaque no campo de busca | composição nativa c3 | filtros-agenda.png + filtro-detalhe.png |
| 4 | r41-c4-status | prova | 15–21s | Título "Status que você reconhece" + microcopy demonstrativo | "Cada atendimento registra horário e serviço: confirmado às nove, coloração completa concluída às dezesseis e trinta." | cartões em pop com stagger; chips de status nas cores canônicas (#28B463/#F5B041/#8291AA); highlight nos horários | composição nativa c4 | cartao-confirmado + cartao-concluido (variantes sem "Cliente não identificado" — F-P1 resolvido na Fase G) |
| 5 | r41-c5-cta | CTA | 21–25s | "Conheça o Marca Salão" grande + marcasalao.com.br em chip plano + microcopy de rodapé | "Conheça o Marca Salão em marcasalao.com.br." | acento: barra amarela varre e assenta; tipografia entra em cascata; fade out final permitido | composição nativa c5 | tipografia original sobre tokens |

## Regras de movimento por cena (teto anti-excesso, §26)

- Máximo 2-4 regras atômicas por cena; uma função narrativa por movimento.
- Nenhum frame estático > 1,0 s em cena alguma (B tinha ≥2,1 s no hook).
- Stagger total ≤ 0,5 s por grupo; entradas resolvem até t ≤ 0,5 s do início da cena.
- Sem loops infinitos; respirações finitas com repeat calculado por floor.
- Sem tweens de width/height/top/left; transform + opacity/color apenas; fromTo com estado inicial explícito; timeline pausada única registrada após construção.

## VIDEO CLEAN

- [x] MP4 previsto sem faixa de áudio (`-an`; frame.md audio.allowAudioTrack=false).
- [x] Sem legendas narrativas queimadas.
- [x] Sem arquivo de legenda temporizada como requisito padrão.
- [x] Narração PT-BR separada (TXT com cena/início/fim/texto), produzida na Fase J.
- [x] Textos gráficos editoriais identificados e preservados (títulos, chips, microcopy, CTA).
- [x] Nenhuma faixa de tela reservada exclusivamente para legenda.

## Handoff técnico

- `video-request.json`: `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/pedido-r41-candidato-c.video-request.json` (novo, tempos 4/6/5/6/4)
- `storyboard.json`: beatPlan na Fase F (storyboard-motion-director)
- Componentes registry: nenhum — composição nativa autoral; fonte de verdade estrutural `ns001-hf-v11`; novo projeto em `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/` com hash registrado em `tenants/marca-salao/guardrails.json` (hyperframes.nativeProjectSha256Allowlist) após revisão técnica
- Riscos de motion/legibilidade: destaques sobre bitmap upscaled podem divergir da posição real do elemento (mitigação: medir posição no fotograma real antes de aplicar); escala contínua em bitmap evitada por determinismo (preceito v11); push handoff sem overlap depende de timing exato entre timelines contíguas (mitigação: constantes compartilhadas TRANS=0.4s)

## Revisões humanas

- Visual/editorial: `pendente — revisor e data quando realizada`
- Comercial: `pendente — responsável e data quando realizada`
- Publicação: `não autorizada por este documento`

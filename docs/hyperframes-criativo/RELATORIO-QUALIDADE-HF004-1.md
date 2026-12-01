# Relatório de Qualidade — HF-004.1

**Data:** 28/11/2026. **Classificação:** PARCIAL — entrega técnica em rascunho interno.
**Escopo:** Reel v4, post 4:5, quatro cards 1:1, Video Studio, skills, registry e pacote
portátil. Validação técnica não equivale a aprovação visual, editorial, comercial ou
autorização de publicação.

> **Nota de atualização (HF-004.2, 28/11/2026):** o pacote final foi construído e o
> veredito externo passou a `ok=true`; a estação foi fechada em rodada exclusivamente
> documental, com três achados de revisão independente registrados sem correção em
> [REVISAO-INDEPENDENTE-PENDENCIAS.md](REVISAO-INDEPENDENTE-PENDENCIAS.md). Este relatório
> permanece como veredito da HF-004.1, sem reescrita retroativa.

## 1. Identidade técnica

| Item | Resultado |
|---|---|
| Projeto nativo | `renderers/hyperframes/compositions/marca-salao/reel-v4/` |
| Hash nativo | `db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4` |
| Inventário nativo | 23 arquivos; `.hyperframes/`, symlinks e dependências excluídos |
| Reel | H.264, 1080×1920, 30 fps, 24,0 s, 720 frames, 1 vídeo e 0 áudio |
| SHA-256 do MP4 canônico técnico | `058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff` |
| Runtime | HyperFrames/producer 0.9.103; GSAP local 3.15.0; Arimo local 400/700 |
| Aprovações humanas | visual `false`; editorial `false`; comercial `false` |

O MP4 reconciliado foi escolhido por registrar o hash nativo atual. A comparação
integral com o render v4 anterior obteve PSNR médio de 64,576685 dB e SSIM All de
0,999800; dez pares de frames foram inspecionados. A métrica não compreende semântica
e não substitui revisão humana.

## 2. Entregáveis estáticos

| Arquivo | Geometria | SHA-256 |
|---|---|---|
| `post-4-5-1080x1350.png` | 1080×1350 | `0436687e560cddd1c9254c0f1c6c3852ef7586956d5db1e97fb2ea65cf7a7f3e` |
| `card-01-1080x1080.png` | 1080×1080 | `201baa8e074fb4b549754ac9265e10b64439885172041ea555615d36cc7520da` |
| `card-02-1080x1080.png` | 1080×1080 | `224a3241f60838050e07474dccbf7ba6934c3775c5f7cd23166c2d97da6696ad` |
| `card-03-1080x1080.png` | 1080×1080 | `5d63160743d4ba0c7c247f93a78f08ba1f26579650f633c32e993966e2d8cf79` |
| `card-04-1080x1080.png` | 1080×1080 | `e7dd7143d615486aaf3532315d0c58bf911db23d1e58afe9c905a1c32cc85c6b` |

Defeito confirmado e corrigido: o fundo opaco dos cards cobria o número e a barra
amarela. A camada foi corrigida, as timelines convertidas para `fromTo()` seek-safe e
os cinco stills regenerados. A rodada final `stills-final-02` passou em `check` e
`snapshot`, com exit code 0 nos dez comandos e sem fetch HTTP/Google Fonts. Os PNGs
antigos foram preservados em `.workspace/archives/hyperframes-hf004/pre-hf004-1-stills/`.

## 3. Gates executados

| Gate | Resultado | Evidência principal |
|---|---|---|
| Estrutura, hash nativo, slots, IDs e sidecars | PASSOU | `python-native-skip-render.json`; inventário nativo |
| `check --strict` canônico | PASSOU | `check-v4-strict-current.json`, `ok=true` |
| Timeline e keyframes | PASSOU | `reel-v4-timeline-02.json`; `reel-v4-keyframes-02.json` |
| Render e VIDEO CLEAN | PASSOU | `render-v4-reconciled.json`; ffprobe |
| Proveniência e gate de marca | PASSOU tecnicamente | `assets/provenance.json`; `brand-v4-verify.json` |
| Seis skills | PASSOU | `skills-hf004-final.log`: 12 testes, `OK`, exit 0 |
| Registry | PASSOU COM LIMITAÇÕES | `registry-consumption-recheck-01.log`: 13 checks, 14 limitações, exit 0 |
| Render A/B registry | PASSOU tecnicamente | PSNR/SSIM medidos; zero áudio; não é arte final |
| `media-treatment` | PASSOU em cópia isolada | apply/persistência/clear; frame pós-clear idêntico ao baseline |
| Stills finais | PASSOU | cinco checks + cinco snapshots, todos exit 0 |
| Smoke, adapter-smoke e determinismo | PASSOU | logs `*-hf004-01.log` |
| E2E nativo do Studio | PASSOU | `studio-native-e2e-05.json`, `ok=true` |
| Regressão ampla | PASSOU COM SKIP | `regression-native-08.log`: 75 testes, 0 falhas, 1 skip; exit 0 |
| Interface do Studio em navegador | PARCIAL | DOM, console e rede inspecionados; clique/captura bloqueados por viewport nativo indisponível |

O E2E nativo comprovou persistência do renderer, inventário SHA-256, congelamento,
staging, divergência, render, pacote, reinício e invalidação de revisão após mutação.
Narração retornou HTTP 200; SRT ausente retornou 400 no artefato e 404 na mídia. As três
aprovações permaneceram `false`.

## 4. Registry e criatividade

O Reel v4 usa cinco subcomposições nativas, com uma timeline GSAP pausada e seekable
por cena. A direção é Premium SaaS + Product Motion: push-in/pan de câmera, máscaras,
stagger, tipografia cinética, anéis de foco autorais, handoff coordenado em 16 s e CTA
animado. `typewriter` e `inline-highlight` foram adaptados e executados no hook.
`push-in`, `ui-focus-zoom` e `logo-sting` têm provas isoladas, mas não devem ser
declarados como montagem direta no Reel. O storyboard registra essa distinção.

A comparação HF-003.6 × HF-004 usa pixels reais em 0, 2, 6, 10, 14, 18, 22 e 23,9 s,
mais a transição interna em 16,6/16,8 s. Foram produzidos 10 pares e contact sheet.
A baseline possui conteúdo financeiro proibido; a v4 usa somente cinco recortes
seguros e auditados.

## 5. Pendências e bloqueios

- Aprovação visual, editorial e comercial humana para a versão exata.
- Decisão humana sobre o desvio temporário Arial normativa → Arimo local.
- Revisão humana de legibilidade móvel, transição 16 s, identidade demonstrativa e CTA.
- Interação real por clique/captura no navegador do Studio, bloqueada nesta sessão por
  `NATIVE_BROWSER_VIEWPORT_UNAVAILABLE`.
- B11 resolvido: leitura de subprocesso com `encoding="utf-8", errors="replace"`; a
  regressão final não contém `UnicodeDecodeError`.
- Licença dos componentes registry não declarada; não inferir licença do runtime.

## 6. Pacote portátil

O pacote `hyperframes-hf004-1-campaign-v4-final.zip` é gerado em
`.workspace/archives/hyperframes-hf004/` com os 15 itens obrigatórios, caminhos
relativos, manifesto, `SHA256SUMS.txt` e mídia/fonte editável. Node, Chrome, FFmpeg e o
runtime HyperFrames não estão embutidos; são pré-requisitos externos fixados.

O build e a verificação de extração são executados por
`.workspace/tmp/hf004/package_hf004_1.py`. O veredito final fica em
`.workspace/logs/hf004/package-hf004-1-final-verification.json`, fora do ZIP, para evitar
autorreferência circular. O hash final do ZIP também fica fora do pacote. Sem esse
veredito externo, o item 15 não pode ser declarado concluído.

## 7. Conclusão

Os gates técnicos executados sustentam um rascunho interno completo para revisão.
A campanha não está aprovada para publicação e o resultado global permanece PARCIAL
até as aprovações humanas e a verificação externa final do pacote.

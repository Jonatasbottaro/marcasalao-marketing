# NS-001 — avaliação editorial e visual da v2.8

- **Data:** 02/12/2026 · **Objeto:** `8e2406f7…1962fc` (4 cenas / 22,0 s) · **Narração avaliada:** P-A
- **Método:** leitura de quadros do master + validador de guardrails do projeto + medições de área segura, contraste e corte. **O master não foi alterado.**
- **Relação com a ficha:** dados técnicos, mapa de cenas e condições de CTA estão em [NS001-FICHA-HOMOLOGACAO-V28.md](NS001-FICHA-HOMOLOGACAO-V28.md). Este documento julga o conteúdo.

## 1. Cobertura e limites do método

| O que foi feito | Como |
| --- | --- |
| Leitura de quadros | 9 instantes (0,5 · 3,0 · 7,0 · 9,0 · 11,0 · 13,0 · 15,5 · 18,0 · 21,0 s), em resolução nativa, mais folha de contato de 8 quadros a cada 2,75 s |
| Análise de corte e estabilidade | 88 quadros a 4 fps (22,0 s), diferença entre quadros consecutivos |
| Texto em tela | transcrição visual por cena, submetida ao `validate_text_against_guardrails` com `check_ui_elements=True` |
| Área segura | caixa de conteúdo por quadro, comparada a 269 px (topo), 1248 px (base) e 65 px (laterais) |
| Contraste | razão WCAG 2.1 sobre os tokens do manifesto |

**Limite declarado:** não há motor de OCR nesta estação e não instalei nenhum. A transcrição do texto em tela é **leitura visual de quadros amostrados**, não varredura exaustiva quadro a quadro. Um termo presente por menos de ~0,5 s entre dois instantes amostrados poderia escapar. Os achados abaixo estão todos ancorados em um quadro identificado por tempo.

## 2. Achados

| # | Severidade | Achado | Onde |
| --- | --- | --- | --- |
| F-01 | **P0** | "No-show" em 144 px, maior texto da peça, como clímax da cena 2 | cena 2, ~11 s |
| F-02 | **P0** | UI de pagamento: "A pagar" e "Pago" nos cartões | cenas 1 e 2 |
| F-03 | P1 | "Studio Bella – Demonstração" em tela cheia | cena 3, 12–17 s |
| F-04 | P1 | Cena 3 fora da área segura lateral, com barra de rolagem visível e corte na linha de filtros | cena 3 |
| F-05 | P2 | Logo oficial sem canal alfa: placa branca sobre o fundo menta no endcard | cena 4 |
| F-06 | P2 | Fade para quase preto nos últimos 0,5 s (padrão do pipeline, não do manifesto) | 21,5–22,0 s |
| F-07 | P2 | P-A em C3 afirma resultado filtrado que a arte não mostra | narração |
| F-08 | P2 | QA não audita texto em pixels: T-11 só cobre arquivos de texto | processo |

### F-01 — "No-show" como maior palavra do vídeo (P0)

Na cena 2, o master exibe a palavra **"No-show" a 144 px**, centralizada, em vermelho-tijolo, logo abaixo do cartão da agenda. É o maior texto de toda a peça — maior que o título da cena 1 (80 px) e maior que "Confirmado" e "Concluído" (também 144 px, mas dentro de uma sequência em que o termo vetado é o último e o mais memorável).

Três problemas somados:

1. **Guardrail:** `no-show` está na lista `forbiddenClaims` do tenant. Resultado do validador sobre a transcrição: `CLAIM_FORBIDDEN: termo vetado 'No-show'`.
2. **Idioma:** é o único termo em inglês na peça, num vídeo em português para dono de salão. O roteiro `_final` já resolveu isso na fala ("não compareceu"); a imagem não.
3. **Narrativa:** a peça termina sua demonstração no status negativo. O argumento comercial é "visibilidade da agenda", não "faltas". O clímax escolhido contradiz o benefício.

Evidência: `.workspace/logs/n004/frames-v28/frame-11_0.png` (e o chip correspondente em `frame-0_5.png`).

### F-02 — UI de pagamento em peça de agenda (P0)

Os cartões da captura real trazem os chips **"A pagar"** (cartão de 15:00, cena 1 e fim da cena 2; cartão de 09:00, início das duas cenas) e **"Pago"** (cartão de 16:30). Estimativa a partir dos quadros amostrados: **cerca de 10 dos 22 segundos** têm um chip de pagamento visível.

- `forbiddenUiElements` do tenant inclui `a pagar` e `pagamento`.
- `frame.md` manda compor vídeo "sem UI de pagamento".
- O briefing da campanha é agenda e status; cobrança não faz parte da oferta nem da matriz de veracidade.

Risco comercial concreto: o cartão sugere que o sistema controla recebimento. Se o produto não vende isso — ou vende de outra forma —, a peça promete o que a oferta não cobre.

Evidência: `frame-0_5.png`, `frame-3_0.png` ("A pagar"), `frame-9_0.png` ("Pago"), `frame-11_0.png` ("A pagar").

### F-03 — "Studio Bella" na imagem (P1)

A cena 3 usa a arte aprovada da v2.4, uma captura de tela cheia do aplicativo. No topo do cartão, em tipografia de título, lê-se **"Studio Bella – Demonstração"**, sob o rótulo "AGENDA DO SALÃO".

A decisão D-N4 foi escrita sobre a **fala** ("remover da fala"), e as três propostas de narração de fato não citam o salão. Mas o nome permanece **visível por 5 segundos em tela cheia**, no centro da peça. A decisão, como está redigida, não cobre esse caso — e o efeito prático é o oposto do pretendido: some da locução e fica na imagem.

Não é erro de produção: a arte é aprovada desde a v2.4 e o próprio documento de identidade registra a coexistência dos três nomes como decisão, não como descuido. O que falta é a decisão dizer **onde** o nome pode aparecer.

Evidência: `frame-13_0.png`, `frame-15_5.png` (quadros idênticos — a cena é estática).

### F-04 — Cena 3 fora da área segura e visualmente "inacabada" (P1)

Duas questões distintas no mesmo plano:

1. **Área segura:** a arte ocupa de 16 px a 1058 px na horizontal; o manifesto exige 65 px de margem lateral. No Reels, a coluna de ações (curtir, comentar, compartilhar) fica à direita e pode cobrir a borda direita do cartão — onde estão o sino e o avatar "GS".
2. **Acabamento:** a captura exibe **barra de rolagem vertical** à direita e a imagem **corta a linha de filtros ao meio** na base. Parece captura interrompida, não composição. Num plano de 5 s em tela cheia, é o quadro mais "cru" da peça.

### F-05 — Placa branca atrás do logo (P2)

O logo oficial (`marcas/marcasalao/comfyui/custom_nodes/servidor02_gemini/assets/marcasalao-logo.png`) é **RGB, 512×512, sem canal alfa**, com fundo branco (`#FCFDFD` nos cantos). A placa branca já está **assada na arte aprovada** `CAP-04-cta-marcasalao.jpg` — o pixel em (330,700) é `253,255,254` contra o fundo `237,252,247` — e aparece como um **quadrado branco de ~424 px** em volta do tile verde, visível inclusive em miniatura.

Não compromete leitura nem promessa; compromete acabamento, e é o último quadro que o espectador vê. A causa está a montante (logo sem alfa) e o sintoma está na arte: a correção é uma arte nova de endcard, com transparência real ou placa menta intencional.

Além disso, a legenda do endcard ("Conheça o Marca Salão") termina a 1226 px, **22 px acima** do limite inferior seguro (1248 px). Passa, mas sem folga para a interface do Reels.

### F-06 — Fade para preto no fim (P2)

Entre 21,25 s e 22,00 s o quadro escurece até quase preto (último quadro ≈ RGB 1,14,15). A causa não é a montagem editorial: o compilador do pedido fixa `transitionOut: 'fade'` para o último beat (`platform/src/compile-video-request.ts`), e o adaptador de render aplica `FADE_OUT_SECONDS = 0,5` (`tools/render_local.py`). **Não é configurável pelo manifesto.**

Efeito: o endcard fica na tela ~4,3 s e depois desaparece; em loop, o vídeo reinicia de um quadro preto e a marca não é a última coisa vista. Correção exige mudança de código na plataforma (N-003) ou aceitação registrada do padrão da casa.

### F-07 — P-A promete o que a cena 3 não mostra (P2)

P-A, cena 3: *"Filtre por profissional e acompanhe só os atendimentos dele."* A arte mostra o filtro **preenchido** com "Mariana Silva", mas **não** a lista já filtrada — o documento de narração registra isso explicitamente ("resultados filtrados não visíveis — narração fiel usa 'selecionar um profissional'").

O roteiro `_final` era fiel: *"Selecione o profissional que quiser, como Mariana Silva."* P-A ganhou ritmo e perdeu fidelidade nesse ponto. Ajuste de uma frase resolve, sem mexer no resto da proposta.

### F-08 — O QA não olha para os pixels (P2)

T-11 aplica o validador a arquivos de texto. Nenhuma camada do [CHECKLIST-QA-EDITORIAL.md](CHECKLIST-QA-EDITORIAL.md) pedia a transcrição do **texto em tela**. Foi por essa fresta que F-01 e F-02 atravessaram todas as revisões anteriores — inclusive a que aprovou a arte da v2.4.

Este é o achado mais útil do pacote: o defeito da v2.8 é corrigível; a fresta do processo, se não fechada, repete em toda peça futura.

## 3. Avaliação por dimensão editorial

| Dimensão | Nota | Comentário |
| --- | --- | --- |
| Clareza da mensagem | **alta** | em 22 s entende-se: a agenda mostra horário, serviço e status; dá para filtrar por profissional |
| Adequação ao briefing | **alta** | cobre os três elementos da campanha (agenda, status, filtro) sem promessa |
| Fidelidade imagem × fala | **média** | C1, C2 e C4 alinhadas; C3 promete resultado filtrado que a arte não mostra (F-07) |
| Lastro / veracidade | **alta** | tudo o que aparece existe no cenário de demonstração; microcopies declaram isso |
| Tom de voz | **média** | sóbrio e correto, mas a cena 2 elege o no-show como protagonista |
| Hierarquia | **boa por cena, ruim no conjunto** | cada cena tem um foco; o foco da cena 2 é um termo vetado |
| Ritmo | **alta** | 4 cenas em 22 s, sem corte apressado; folga de 4,9 s na fala |
| Identidade | **coerente com o feed, divergente da norma** | petróleo/menta do feed dentro do vídeo; `frame.md` pede escuro/amarelo (D-N3) |
| CTA | **adequado ao cenário atual** | neutro, sem botão, sem promessa de link — correto para D-N2-C |
| Risco reputacional | **moderado** | "no-show" em destaque e UI de cobrança em peça de agenda |

## 4. Avaliação por dimensão visual

| Dimensão | Nota | Comentário |
| --- | --- | --- |
| Legibilidade | **alta** | 144 px nos status, 80 px no título; lê-se a 360 px de largura |
| Contraste | **alta** | 7,38:1 no petróleo sobre menta; 5,26:1 na microcopy; chips entre 8,18:1 e 8,57:1 |
| Composição | **boa** | um foco por cena, produto como estrela, margens generosas nas cenas 1, 2 e 4 |
| Área segura | **falha na cena 3** | laterais a 16 px contra 65 px exigidos (F-04) |
| Acabamento da arte | **média** | barra de rolagem e corte na linha de filtros (F-04); placa branca no endcard (F-05) |
| Movimento | **discreto e funcional** | planos quase estáticos com deslocamento de 6 px; nada distorce a interface |
| Cortes | **limpos** | trocas em 2,75 · 6,0 · 12,0 · 17,0 s, mais mudanças de estado dentro das cenas 1 e 2; nenhum quadro preto ou salto no meio. Maior variação entre quadros consecutivos fora do fim: 14,9 (17,0 s) |
| Cor | **coerente** | fundo observado `#EBF9F5` × `#EDFCF7` declarado — diferença de conversão, não de token |
| Fechamento | **fraco** | fade para preto em 0,5 s (padrão do pipeline) e placa branca atrás do logo (F-05, F-06) |

## 5. Comparação com as duas referências de qualidade vigentes

Referências: [2026-11-01 — troca de profissional](../../../marcas/marcasalao/posts/2026-11-01-troca-profissional-combinado/README.md) e [2026-10-31 — conforto também é cuidado](../../../marcas/marcasalao/posts/2026-10-31-conforto-tambem-e-cuidado/README.md), conforme [IDENTIDADE-MARCA-SALAO.md](IDENTIDADE-MARCA-SALAO.md) §3.

| Elemento | Referências (feed) | v2.8 (vídeo) | Leitura |
| --- | --- | --- | --- |
| Monograma | MS com tesoura | MS com tesoura, idêntico | **coerente** |
| Petróleo | `#073f40` | `#025C5D` | mesma família, mais saturado |
| Menta | `#c8efe1` | `#EDFCF7` | mesma família, mais clara |
| Papel | `#f6faf7` | — | vídeo não usa |
| CTA | neutra, sem botão | "Conheça o Marca Salão", sem botão | **coerente em espírito** |
| Declaração de demonstração | não declaram | microcopy "Captura real do ambiente de demonstração" | **diferença deliberada** — e ponto forte da peça, não herdado do feed |

A peça **parece** da marca. O que não é idêntico é o token: o vídeo usa uma variação mais saturada do petróleo e uma menta mais clara. Isso é exatamente o objeto de D-N3 — e, para o olho, a diferença é menor entre a v2.8 e o feed do que entre a v2.8 e o `frame.md` escuro/amarelo. A microcopy de demonstração, por sua vez, **não** vem das referências: é acréscimo do vídeo, e um bom acréscimo.

## 6. O que está bom — e deve ser preservado na v2.9

1. **Duração e estrutura.** 4 cenas em 22 s, sem pressa, com folga real para a locução (4,9 s).
2. **Prova real.** A peça mostra o produto, não uma ilustração; a captura é de sessão autenticada do ambiente de demonstração.
3. **Transparência.** As microcopies "Captura real do ambiente de demonstração" e "Dados reais do cenário de demonstração" são raras e corretas: declaram o que o espectador está vendo.
4. **Chips com cor funcional.** Azul/verde/laranja com contraste acima de 8:1 — o código de status se lê sem esforço.
5. **CTA honesto.** "Conheça o Marca Salão" não promete link, não simula botão e funciona no cenário D-N2-C.
6. **Silêncio de áudio real.** Zero faixa de áudio — não uma faixa silenciosa. É a política cumprida no arquivo, não no papel.
7. **Determinismo.** Reexecução independente gerou o mesmo SHA-256. É a peça mais bem identificada do acervo.

## 7. Correções necessárias para a v2.9

Nada disto foi executado nesta operação: exige recomposição e re-render.

| # | Correção | Onde se resolve | Observação |
| --- | --- | --- | --- |
| 1 | Trocar o rótulo do status de "No-show" para "Não compareceu" | manifesto `campanha-v28.editorial.json` (`scenes[1].states`) | resolve F-01 na macro; o chip dentro do cartão vem da captura |
| 2 | Eliminar os chips de pagamento | captura nova do ambiente **ou** máscara sobre a região do chip | resolve F-02; máscara é mais barata, recaptura é mais limpa |
| 3 | Decidir e, se for o caso, remover "Studio Bella" da arte da cena 3 | arte da v2.4 (nova versão) + decisão D-N4 ampliada | resolve F-03 |
| 4 | Reenquadrar a cena 3 dentro da área segura e esconder a barra de rolagem | arte nova da cena 3 | resolve F-04 |
| 5 | Usar logo com canal alfa e subir a legenda do endcard | arte do endcard | resolve F-05 |
| 6 | Remover ou encurtar o fade final | **código da plataforma** (`compile-video-request.ts` + `render_local.py`) — não é configurável por manifesto | resolve F-06; alternativa é aceitar o padrão e registrar |
| 7 | Ajustar C3 de P-A para "selecione o profissional" | texto da narração | resolve F-07 |
| 8 | Acrescentar auditoria de texto em tela ao checklist | [CHECKLIST-QA-EDITORIAL.md](CHECKLIST-QA-EDITORIAL.md) | fecha F-08 |

Os itens 1 a 5 são de arte ou composição; o 6 é técnico de plataforma; o 7 é editorial; o 8 é documental — e é o único que esta operação pode fazer sozinha.

## 8. Veredito

**Reprovada para homologação como master atual. Apta como base para a v2.9.**

A distinção importa: o que a avaliação reprova não é a campanha, o conceito, a duração, a paleta ou a narração — é um conjunto fechado de oito correções: cinco de arte ou composição, uma técnica de plataforma, uma de texto e uma documental. Nada no conteúdo exige refazer a peça do zero. Com F-01 e F-02 resolvidos, a v2.8 deixa de violar o próprio guardrail; com F-03 a F-05, deixa de ter arestas de acabamento.

Enquanto isso não acontecer, a peça **não deve** ser apresentada como homologada — nem internamente.

## 9. O que não foi feito

- Nenhum render, nenhuma recomposição, nenhuma alteração de arte, manifesto ou master.
- Nenhum áudio gerado, nenhuma locução, nenhum TTS.
- Nenhuma publicação, agendamento, rascunho externo ou serviço pago.
- Nenhum OCR instalado; a leitura de texto em tela é visual e amostrada (§1).

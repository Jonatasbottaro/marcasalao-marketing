# NS-001 — análise editorial e mapa de versões

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Campanha:** NS-001 — "Organização e visibilidade da agenda" · peça NS-001-P001
- **Natureza:** análise. Nenhum master foi escolhido, aprovado ou publicado por este documento.
- **Comparação decisória:** [NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md) (sete perguntas, inventário de mídia e candidata).
- **Fontes primárias:** [briefing v0.3](../../../00-briefings/campanhas/NS-001/briefing.md) · [roteiro-001](../../../03-roteiros/campanhas/NS-001/roteiro-001.md) · [storyboard-001](../../../03-roteiros/campanhas/NS-001/storyboard-001.md) · [hooks](../../../02-hooks/campanhas/NS-001/hooks.md) · [matriz de veracidade](../../../00-briefings/campanhas/NS-001/MATRIZ-VERACIDADE-COMERCIAL.md) · [registro de aprovação](../../../00-briefings/campanhas/NS-001/REGISTRO-APROVACAO-2026-11-24.md)

## 1. Identificação

| Campo | Valor |
| --- | --- |
| Código / peça | NS-001 / NS-001-P001 |
| Nome | Organização e visibilidade da agenda — Reels |
| Tenant | `marca-salao` |
| Canais confirmados para produção | Instagram Reels, Facebook Reels, YouTube Shorts |
| Formato | master 9:16, 1080×1920, 30 fps, H.264, zero áudio |
| Status do briefing | v0.3, "em validação" no arquivo; conteúdo aprovado pelo registro de 24/11 |
| Responsável documentado | **não há** — o briefing registra "pendente de definição" |

## 2. Objetivo, público e proposta

- **Objetivo:** mostrar como uma agenda organizada ajuda o salão a visualizar e acompanhar os atendimentos, usando o Marca Salão apenas nos comportamentos validados. Gerar interesse em conhecer a agenda.
- **Público:** responsáveis pela gestão de salões de beleza, com controle manual ou fragmentado dos horários. Não há pesquisa, censo ou dado de público no repositório; idade, renda e volume de salões **não** podem ser afirmados.
- **Proposta comercial na peça:** "conheça a agenda do Marca Salão". O destino comercial (planos, teste de 30 dias) existe no site, mas **não** é o que a peça promete — ver [NS001-CTA-E-DESTINO.md](NS001-CTA-E-DESTINO.md).
- **Dor:** dificuldade de visualizar e acompanhar os agendamentos com clareza. A pergunta de reconhecimento é permitida; afirmar que todo salão tem esse problema **não** é.

## 3. Mensagem e limites de promessa

| Item | Conteúdo aprovado |
| --- | --- |
| Mensagem principal | "Tenha mais clareza sobre os agendamentos do seu salão." |
| Promessa permitida | "Acompanhe os agendamentos do dia, da semana ou do mês em uma agenda organizada." |
| Hook | H15 revisado: "Você consegue visualizar os agendamentos do seu salão com clareza?" |
| CTA | "Conheça a agenda do Marca Salão." (neutra na imagem, sem botão desenhado) |

**Proibido** (briefing §8 e `guardrails.json`): automático/automatizado, WhatsApp, SMS, lembrete, 24 h, redução de faltas, zero faltas, no-show, aumento ou garantia de faturamento, agenda sempre cheia, confirmação automática, "Meu Salão".

## 4. Corte aprovado em 24/11 (7 cenas, 47,0 s)

| Cena | Tempo | Texto de tela | Narração |
| --- | --- | --- | --- |
| 1 — pergunta | 0–5,0 s | "Você consegue visualizar os agendamentos do seu salão com clareza?" | idem |
| 2 — informação espalhada | 5,0–16,0 s | "Informação espalhada: cada lugar mostra um pedaço do dia." | "Quando uma parte da agenda fica no caderno, outra na conversa e outra na planilha, reunir as informações pode tomar tempo…" |
| 3 — dia/semana/mês | 16,0–24,5 s | "O mesmo registro, visto por dia, semana ou mês." | "Na agenda do painel, o registro é o mesmo…" |
| 4 — filtros e busca | 24,5–31,0 s | "Filtrar por profissional, por status, ou buscar pelo nome." | "Dá para filtrar por profissional, por status, ou buscar o nome de um cliente." |
| 5 — detalhes | 31,0–38,5 s | "Abrir um atendimento e ver os dados dele." | "Abrindo o atendimento, aparecem o horário, o cliente e o profissional. Também o serviço, o preço e o status." |
| 6 — confirmar | 38,5–44,0 s | "Atualizar o status do atendimento." | "Quando a gestão confirma o atendimento, o status fica registrado na agenda." |
| 7 — CTA | 44,0–47,0 s | "Conheça a agenda do Marca Salão." | idem |

A narração integral está em [04-legendas/ns001_roteiro_001_narracao.txt](../../../04-legendas/ns001_roteiro_001_narracao.txt) e o SRT em [ns001_roteiro_001.srt](../../../04-legendas/ns001_roteiro_001.srt) (9 cues, 47,0 s).

## 5. Mapa de versões

| Versão | Data | Duração / cenas | Legendas | SRT | Hash do MP4 | Mídia nesta estação | Coberta pela aprovação de 24/11? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **v1** | 24/11 | 47,0 s / 7 | queimadas (caminho legado) | sim (9 cues) | `78017b98…e7816d` (índice) | **não** (master ausente; só o índice) | **sim** (é a peça aprovada) |
| v2 | 25/11 | 47,0 s / 7 (14 beats) | queimadas | sim (14 cues) | `63bef7c1…60b11b` | **sim** (hash recalculado) | não |
| v2.1 | 25/11 | 47,0 s | queimadas | sim | `d8815a49…f8211e` | **sim** | não |
| v2.2 | 25/11 | 47,0 s | queimadas | sim | `2423c61b…9e5da0` | **sim** | não |
| v2.3 | 25/11 | **22,0 s / 4** | queimadas | sim | `6a4664d7…3695f3` | **sim** | **não** (corte novo) |
| v2.4 | 25/11 | 22,0 s / 4 | queimadas | sim | `93f12c82…2694ba` | **sim** | não (artes 3 e 4 aprovadas isoladamente) |
| v2.5 | 25/11 | 22,0 s / 4 | queimadas | sim | `a2170b2a…a4d9e2` | **sim** | não |
| v2.6 | 25/11 | 22,0 s / 4 | queimadas + faixa de contraste | sim | `2823a7c8…ce75c6` | **sim** | não |
| v2.7 | 25/11 | 22,0 s / 4 | queimadas + faixa `#025C5D` | sim | `86fe2a52…c46aae` | **sim** | não |
| **v2.8** | 26/11 | 22,0 s / 4 | **nenhuma** (modo clean) | **não** | `8e2406f7…1962fc` | **sim** (hash confere com o índice) | não |

Observações de rastreabilidade:

- A v1 tem os três MP4 (IG/FB/YT) **byte-idênticos** segundo o índice de entrega: `78017b98a6f3268b0b25dec7c64106b809a5192360e3acd3a4457b35f2e7816d`, 2.138.950 bytes, 1.410 frames, 1 stream de vídeo, **0 de áudio**. O índice aponta para `.workspace/worktrees/ns001-resultado02/…`; essa worktree **não existe nesta estação** e o arquivo não foi localizado em 02/12/2026. O hash não pôde ser recalculado.
- Os masters de v2 a v2.8 **estão presentes** em `.workspace/tmp/ns001-studio-bella-v*/`, com 1080×1920, 30 fps, 1 stream de vídeo e 0 de áudio. Os hashes das versões v2.1 a v2.6, que não constavam do índice, foram recalculados nesta rodada; os de v2.7 e v2.8 conferem com o índice.
- Nenhum MP4 é rastreado pelo Git (`git ls-files '*.mp4'` = 0). Todos os masters são `local-only`; a v1 é `missing`. Ver [CONTRATO-DISPONIBILIDADE-MIDIA.md](CONTRATO-DISPONIBILIDADE-MIDIA.md) §11.
- A mudança de objeto mais importante não é visual: **v2.3 substitui o corte de 7 cenas/47,0 s por 4 cenas/22,0 s**. A aprovação de 24/11 descreve expressamente 7 cenas e 47,0 s.
- A v2.8 é a única alinhada à política VIDEO CLEAN: sem banda de legendas, sem SRT, narração TXT, 0 faixas de áudio, `captionsMode: clean`.
- **Nota de rigor:** a presença de legendas queimadas na v1 é inferida do caminho legado (anterior à flag `--clean`, de 26/11) e do `execution-report` (`captions.blocks: 9`); **não** foi medida pixel a pixel nesta estação. A v2 declara explicitamente legendas queimadas no índice de entrega.

## 6. Comparação dos três candidatos plausíveis

| Dimensão | v1 (47 s) | v2.7 (22 s) | v2.8 (22 s, clean) |
| --- | --- | --- | --- |
| Aprovação editorial do corte | **sim** (24/11) | não | não |
| Política VIDEO CLEAN | não (legado: legenda queimada + SRT) | não (legenda queimada + faixa) | **sim** |
| Mídia presente nesta estação | **não** (só o índice; master ausente) | **sim**, hash conferido | **sim**, hash conferido |
| Reproduzível a partir de insumos versionados | **não nesta estação** (master ausente; mídia de origem não versionada) | master presente; reprodução não testada | master presente com o hash do índice; reprodução não testada |
| Guardrails de texto | narração e SRT limpos (o TXT tem 1 falso positivo em linha de checklist) | SRT limpo | **1 violação real: "no-show"** na narração |
| Identidade | opção A (petróleo/menta) | opção A | opção A |
| Risco editorial | publicar peça de 47 s com legendas queimadas e estrutura antiga | intermediário: legenda queimada + faixa de contraste | corte novo sem aprovação + narração a corrigir |
| Uso recomendado | referência do corte aprovado / fallback documentado | não usar como master | candidato a master **após** correção e nova aprovação |

## 7. Conformidade das narrações contra os guardrails

Execução em 02/12/2026 do validador do próprio projeto (`tools/tenant_validator.validate_text_against_guardrails`) sobre os textos versionados:

| Arquivo | Resultado |
| --- | --- |
| `04-legendas/ns001_roteiro_001.srt` (v1) | 0 violações |
| `04-legendas/ns001_roteiro_001_v2_studio_bella.srt` | 0 violações |
| `04-legendas/ns001_roteiro_001_narracao.txt` (v1) | 1 ocorrência de "lembrete" — **falso positivo**: aparece na linha de checklist "sem lembrete/automação", não na narração falada |
| `04-legendas/ns001_roteiro_001_v27_studio_bella_narracao.txt` | **1 violação real: "no-show"** (mesmo texto da v2.8 original) |
| `04-legendas/ns001_roteiro_001_v28_studio_bella_narracao.txt` | **1 violação real: "no-show"** ("…e no-show quando o cliente não comparece") |
| `04-legendas/ns001_roteiro_001_v28_studio_bella_narracao_final.txt` | **1 ocorrência no arquivo, só na anotação técnica** "(Confirmado → Concluído → No-show)"; **texto falado: 0 violações** |
| `02-reels-shorts/deliveries/marca-salao/camp-saas-demo-ns001-agenda-001/…_narracao.txt` (fábrica) | 0 violações |

Consequência prática: a v2.8, que é a versão mais aderente à política de produção, **não pode ir à aprovação com a narração atual**. Corrigir é editorial, não técnico.

## 8. Matriz de conformidade editorial (frases da v2.8)

| Frase da narração | Linha da matriz | Situação |
| --- | --- | --- |
| "Esta é a agenda da semana no Studio Bella." | A1 (agenda do gestor) | **Risco de identidade**: expõe o salão fictício de demonstração como se fosse parte da oferta. A matriz não cobre essa menção; `frame.md` e MKT-BRAND-001 tratam Studio Bella como demonstração, não como produto |
| "Cada atendimento mostra horário, serviço e status — como esta mechas e iluminação, das nove às doze e meia, confirmada." | A1, A7 | ok — valores conferidos na captura real e no snapshot |
| "O status acompanha cada atendimento: confirmado antes do horário, concluído depois do serviço, e no-show quando o cliente não comparece." | A5 | **bloqueado**: "no-show" é termo vetado para `marca-salao` |
| "A agenda também permite selecionar um profissional, como a Mariana Silva…" | A4 | ok |
| "Marca Salão: o sistema completo de gestão para o seu salão." | A9 (formulação permitida é mais estreita) | **revisar**: "sistema completo de gestão" amplia a promessa aprovada e não tem lastro na matriz |

As frases da v1 estão integralmente mapeadas em A1–A10 e não afirmam item bloqueado.

## 9. Checklist VIDEO CLEAN por candidato

| Requisito (MKT-VIDEO-002) | v1 | v2.7 | v2.8 |
| --- | --- | --- | --- |
| MP4 sem nenhuma faixa de áudio | sim (0 streams) | sim | sim (declarado no relatório; mídia ausente aqui) |
| Sem legendas narrativas queimadas | **não** | **não** | sim |
| Sem SRT por padrão | **não** (SRT versionado) | **não** | sim |
| Narração TXT separada por cenas/tempos | sim | sim | sim |
| Textos gráficos editoriais preservados | sim | sim | sim |
| Sem faixa/área reservada só para legenda | **não** | **não** (faixa `#025C5D` y 1520–1700) | sim |
| Áreas seguras respeitadas | sim (faixa y 1450–1650) | sim | sim (fundo máx. y ≈ 1203,6 < 1247) |
| Legibilidade móvel | não reavaliada nesta estação | verificada por OCR 360×640 | verificada por OCR 360×640 |

## 10. Recomendação para revisão humana (não é escolha de master)

1. **Decidir o objeto antes da peça.** "NS-001" hoje designa três artefatos: 7 cenas/47 s (v1, aprovada), 4 cenas/22 s (v2.3–v2.8, sem aprovação) e 6 cenas/30 s (fábrica). Sem essa decisão, qualquer aprovação é ambígua.
2. **Se a prioridade é cumprir a política vigente**, o caminho é a v2.8: adotar o texto do `_final` (ou a proposta P-A), remover a anotação técnica com "No-show", **reaproveitar o master existente** (`8e2406f7…1962fc`, hash confere com o índice) e submeter o corte de 4 cenas a nova aprovação editorial. Não é necessário recompor a mídia para revisar; re-render é necessário apenas se o texto falado for regravado na composição.
3. **Se a prioridade é publicar o que já foi aprovado**, o caminho é a v1, tratada explicitamente como campanha legada (legendas queimadas + SRT), com aceite escrito dessa condição **e recuperação do master**, que não está nesta estação.
4. **Não declarar master por conveniência.** Nenhuma das duas opções dispensa a decisão de CTA/destino, que hoje reprova.

## 11. Critérios de aprovação da peça

- [ ] Objeto escolhido e registrado (qual corte, qual duração, qual hash).
- [ ] Narração conforme aos guardrails (`validate_text_against_guardrails` = 0 violações).
- [ ] `ffprobe`: 0 streams de áudio; geometria e duração iguais às do manifesto.
- [ ] Identidade conforme a decisão vigente para a campanha (opção A) **ou** decisão explícita de migrar para o `frame.md`.
- [ ] CTA e destino coerentes entre peça, legenda e página de destino.
- [ ] Revisão visual humana registrada (agente não aprova estética).
- [ ] Autorização de publicação específica, por canal e por data.

## 12. Comparação final consolidada

A resposta às sete perguntas de decisão (aprovação, política, correção, mídia, reprodução, decisões humanas e candidata) está em [NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md). Este documento permanece como análise detalhada; a comparação final é o resumo decisório.

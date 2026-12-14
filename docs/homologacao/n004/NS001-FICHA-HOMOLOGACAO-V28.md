# NS-001 — ficha de homologação da v2.8

- **Data:** 02/12/2026 · **Rodada:** 3 (encerramento) · **Base:** `origin/main` @ `f07c1c9` · **Branch:** `codex/n004-campaign-readiness`
- **Objeto:** master de 4 cenas / 22,0 s da campanha NS-001, identificado pelo SHA-256 `8e2406f7…1962fc`.
- **O que esta ficha é:** registro técnico e editorial do objeto, com as medições feitas nesta estação, para que a decisão humana seja tomada sobre dados conferidos.
- **O que esta ficha não é:** aprovação. Homologar exige ato do titular (D-N1) e as correções do §9.

## 0. Origem desta ficha — orientação de trabalho de 02/12/2026

O titular registrou quatro orientações provisórias para esta rodada:

1. a v2.8 é a **candidata prioritária** para homologação, ainda **sem aprovação editorial ou comercial definitiva**;
2. a **narração P-A** é a primeira opção a apresentar para revisão;
3. a **v1 continua preservada** como versão historicamente aprovada;
4. **nenhuma versão pode ser publicada automaticamente**.

Essa orientação **não** é tratada aqui como D-N1 aprovada. Ela está registrada em [DECISOES-HUMANAS-N004.md](DECISOES-HUMANAS-N004.md) como **recomendação pendente de confirmação**, e o §9 explica por que a confirmação não pode recair sobre este master sem correção.

## 1. Identificação

| Campo | Valor |
| --- | --- |
| Marca | Marca Salão |
| Campanha | NS-001 — organização e visibilidade da agenda |
| `campaignId` do manifesto | `ns-001-p001-studio-bella-v28` |
| Manifesto de composição | [`campanha-v28.editorial.json`](../../../02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v28/campanha-v28.editorial.json) |
| Pedido de render | [`pedido-editorial-v28.video-request.json`](../../../02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v28/pedido-editorial-v28.video-request.json) |
| Relatório da operação | [`RELATORIO-FINAL.md`](../../../02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v28/RELATORIO-FINAL.md) |
| Master de referência | `.workspace/tmp/ns001-studio-bella-v28/entrega/NS-001-Studio-Bella-v2.8-instagram.mp4` |
| Cópia no pacote de finalização | `.workspace/tmp/ns001-studio-bella-finalizacao/pacote/NS-001-Studio-Bella-v2.8-master.mp4` |
| Estado de disponibilidade | `local-only` — presente nesta estação, **não versionado** (0 MP4 rastreados no Git) |
| Aprovação vigente | **nenhuma** para este corte; a aprovação de 24/11 cobre 7 cenas / 47,0 s |

## 2. Ficha técnica

Medições executadas nesta estação em 02/12/2026 sobre o arquivo acima.

| Item | Valor medido |
| --- | --- |
| Container | MP4 (`mov,mp4,m4a,3gp,3g2,mj2`) |
| Codec de vídeo | H.264 (`h264`), `yuv420p` |
| Resolução | 1080 × 1920 (9:16) |
| Taxa de quadros | 30/1 fps (constante) |
| Duração | 22,000 s |
| Streams | 1 de vídeo · **0 de áudio** |
| Tamanho | 325.969 bytes |
| SHA-256 | `8e2406f761b28eb40da82780292b6621a4ba5ae10a9fe31f110df12d481962fc` |
| Bitrate médio calculado | ≈ 118,5 kbit/s (`325.969 × 8 ÷ 22,0`) |
| Estrutura | 4 cenas: 6,0 + 6,0 + 5,0 + 5,0 s |
| Fade final | escurecimento para quase preto entre ~21,25 s e 22,00 s (último quadro ≈ RGB 1,14,15) |

**Bitrate baixo não é defeito:** a peça é composta de planos estáticos com deslocamento sutil (`drift: 6`), o que reduz muito a entropia. O valor é compatível com o conteúdo e não indica recompressão destrutiva.

**Reprodutibilidade observada (novo):** as seis cópias presentes nesta estação — três entregáveis por perfil (`facebook`, `instagram`, `youtube`), as saídas brutas de `entrega/` e `entrega-bruta/`, e uma **reexecução independente** em `reexec-clean/` — têm **exatamente o mesmo SHA-256**. Isso prova duas coisas: a identidade do master não depende do caminho, e a reexecução nesta estação é determinística. Consequência prática para P1-4: outra estação pode obter o mesmo arquivo por re-render, sem transporte de binário — desde que use o mesmo manifesto e a mesma cadeia de ferramentas.

## 3. Política VIDEO CLEAN (MKT-VIDEO-002)

| Requisito | Situação na v2.8 | Evidência |
| --- | --- | --- |
| MP4 sem faixa de áudio | **cumpre** | 1 stream de vídeo, 0 de áudio (`ffprobe`) |
| Sem legenda narrativa queimada | **cumpre** | inspeção de quadros em 9 instantes: nenhum texto de fala sobreposto |
| Sem SRT por padrão | **cumpre** | não existe `.srt` para a v2.8 |
| Narração em arquivo separado, por cena e tempo | **cumpre** | [`ns001_roteiro_001_v28_studio_bella_narracao_final.txt`](../../../04-legendas/ns001_roteiro_001_v28_studio_bella_narracao_final.txt) |
| Textos gráficos preservados (não são legenda) | **cumpre** | títulos e chips fazem parte da composição |
| Sem banda reservada para legenda | **cumpre** | composição ocupa a tela inteira; nada reservado |
| Áreas seguras do perfil | **cumpre em parte** | cenas 1, 2 e 4 dentro; **cena 3 encosta a 16 px** nas laterais (§6) |

Duas ressalvas de leitura, para não repetir erro de rodada anterior:

- "Sem legenda queimada" fala de **legenda de fala**. O master tem texto de composição em tela — inclusive a palavra de status em 144 px. Isso não viola VIDEO CLEAN; viola os guardrails do tenant (§5).
- "Áreas seguras" era dado como integralmente cumprido na rodada anterior. A medição desta rodada corrige: a cena 3 não cumpre a margem lateral.

## 4. Mapa de cenas, roteiro e narração candidata

| Cena | Janela | Visual | Fala P-A | Palavras | Fala a 140 ppm |
| --- | --- | --- | --- | --- | --- |
| **C1** | 00:00,0–00:06,0 | captura real da agenda (contexto da semana → cartão 09:00 · Mechas e Iluminação · Confirmado) | "Na agenda da semana, cada atendimento mostra horário, serviço e status." | 11 | 4,7 s em 6,0 s |
| **C2** | 00:06,0–00:12,0 | sequência de status sobre o cartão: Confirmado 09:00 · Concluído 16:30 · No-show 15:00 | "Confirmado, concluído ou não compareceu: o status de cada cliente num relance." | 12 | 5,1 s em 6,0 s |
| **C3** | 00:12,0–00:17,0 | arte aprovada v2.4 (aplicativo com Mariana Silva selecionada) | "Filtre por profissional e acompanhe só os atendimentos dele." | 9 | 3,9 s em 5,0 s |
| **C4** | 00:17,0–00:22,0 | endcard aprovado v2.4 (monograma MS + "Conheça o Marca Salão") | "Conheça o Marca Salão e organize seus atendimentos." | 8 | 3,4 s em 5,0 s |

**Total P-A:** 40 palavras · 17,1 s estimados · folga 4,9 s em 22,0 s · **0 violações** no texto falado.

Texto corrido para a ferramenta externa de voz:

> Na agenda da semana, cada atendimento mostra horário, serviço e status. Confirmado, concluído ou não compareceu: o status de cada cliente num relance. Filtre por profissional e acompanhe só os atendimentos dele. Conheça o Marca Salão e organize seus atendimentos.

**Alternativas registradas:** P-B (pergunta do gestor, 40 palavras, C1 apertada) e P-C (marca e síntese, 35 palavras) em [NS001-NARRACAO-CORRIGIDA.md](NS001-NARRACAO-CORRIGIDA.md).

**Ressalva editorial sobre P-A (nova):** em C3, "acompanhe só os atendimentos dele" descreve um resultado filtrado que **a arte não mostra** — a captura exibe o filtro preenchido, não a lista já filtrada. O roteiro `_final` evitava isso ("Selecione o profissional que quiser, como Mariana Silva"). Ajustar C3 antes de aprovar P-A — ver [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §7, item 7.

**SRT:** não existe para a v2.8, por desenho. Se o canal exigir legenda, o `.srt` será gerado a partir da narração aprovada no momento da entrega, sem tocar no master.

## 5. Texto em tela e guardrails — achado desta rodada

A auditoria das rodadas anteriores validou **texto falado**. O master tem texto **em imagem**. Transcrevi o texto visível de cada cena a partir de quadros e submeti a transcrição ao validador do próprio projeto, com `check_ui_elements=True`, sobre `tenants/marca-salao/guardrails.json`.

| Cena | Texto em tela (transcrito) | Resultado |
| --- | --- | --- |
| C1 | "A agenda da semana" · "Buscar cliente" · "Todos os profissionais" · "Todos status" · "Semana De 23/11 A 29/11" · "15:00 - 15:50 Escova Modelada" · "No-show" · "A pagar" · "09:00 - 12:30 Mechas e Iluminação" · "Confirmado" · "A pagar" · microcopies | **2 violações** — `CLAIM_FORBIDDEN: 'No-show'` · `UI_FORBIDDEN: 'A pagar'` |
| C2 | "Confirmado" · "Concluído" · **"No-show" (144 px)** · "A pagar" · "Pago" · "Status reais dos cartões da agenda" | **2 violações** — `CLAIM_FORBIDDEN: 'No-show'` · `UI_FORBIDDEN: 'A pagar'` |
| C3 | "AGENDA DO SALÃO" · "Studio Bella – Demonstração" · "Acompanhe os atendimentos por período, profissional e status" · "Exportar CSV" · "23 De Nov – 29 De Nov 2026" · "Hoje" · "Dia · Semana · Mês" · "Buscar cliente" · "Mariana Silva" | **0 violações** |
| C4 | "Conheça o Marca Salão" | **0 violações** |

O `frame.md` reforça a regra por outro caminho: a norma de composição de vídeo diz "CTA sem aparência de botão, **sem UI de pagamento**" (`tenants/marca-salao/frame.md`, seção de componentes). O master exibe os chips "A pagar" e "Pago" sobre os cartões da captura.

Por que isso passou até aqui: a camada T-11 do [CHECKLIST-QA-EDITORIAL.md](CHECKLIST-QA-EDITORIAL.md) aplica `validate_text_against_guardrails` a **arquivos de texto** (roteiro, SRT). Nenhuma camada auditava **pixels**. O defeito é do processo de QA, não da peça isolada — e vale para toda peça futura do Marca Salão.

## 6. Medições visuais

Áreas seguras do manifesto: topo 14 % (269 px), base 35 % (1248 px), laterais 6 % (65 px).

| Quadro (s) | Cena | Caixa de conteúdo (x0,y0,x1,y1) | Situação |
| --- | --- | --- | --- |
| 0,5 | C1 | 88, 304, 990, 974 | dentro |
| 3,0 | C1 | 88, 336, 990, 1196 | dentro |
| 7,0 | C2 | 88, 336, 990, 1030 | dentro |
| 9,0 | C2 | 86, 336, 990, 1026 | dentro |
| 11,0 | C2 | 86, 334, 990, 1026 | dentro |
| 13,0 · 15,5 | C3 | 16, 430, 1058, 1212 | **fora nas laterais** (16 px × 65 px exigidos) |
| 18,0 · 21,0 | C4 | 268, 620, 810, 1226 | dentro, mas a legenda fica a 22 px do limite inferior |

Contraste (WCAG 2.1, calculado sobre os tokens do manifesto):

| Combinação | Razão | Mínimo | Situação |
| --- | --- | --- | --- |
| petróleo `#025C5D` sobre menta `#EDFCF7` | 7,38:1 | 3:1 (texto grande) | cumpre AAA |
| texto `#1F2A33` sobre menta | 13,82:1 | 4,5:1 | cumpre AAA |
| microcopy `#5A6B72` sobre menta | 5,26:1 | 4,5:1 | cumpre AA |
| chip Confirmado `#1E3A8A` sobre `#DBEAFE` | 8,49:1 | 4,5:1 | cumpre AAA |
| chip Concluído `#064E3B` sobre `#D1FAE5` | 8,57:1 | 4,5:1 | cumpre AAA |
| chip No-show `#7C2D12` sobre `#FFEDD5` | 8,18:1 | 4,5:1 | cumpre AAA |

Cor observada no quadro renderizado: fundo `#EBF9F5` contra `#EDFCF7` declarado — diferença de 1 a 3 níveis por canal, compatível com a conversão para `yuv420p`; não é divergência de token.

## 7. Condições para liberar o CTA e o destino

Nada aqui autoriza publicação. São as condições que precisam estar verdadeiras, na ordem, para que o CTA deixe de ser genérico.

| # | Condição | Verificação | Depende de |
| --- | --- | --- | --- |
| G1 | O destino responde 200 e serve a mensagem da peça | GET datado na URL final | D-N2 |
| G2 | O destino não contém termo vetado pelo guardrail da campanha | busca por whatsapp, sms, automátic*, no-show, faltas, faturamento | D-N2 |
| G3 | O destino não se apresenta com identidade divergente ("Meu Salão" na vitrine) | leitura da página | D-N2 + D3 do checklist |
| G4 | O CTA da imagem continua neutro e **sem aparência de botão** | inspeção do endcard | já cumprido |
| G5 | Facebook: URL completa na legenda + "Acesse pelo link da descrição" | texto final | D-N5 |
| G6 | Instagram: "link na bio" **somente** com link externo conferido no perfil na data | conferência no perfil | D-N5 |
| G7 | UTMs conforme [`docs/rastreio-utm.md`](../../rastreio-utm.md) | planilha de campanha | D-N6 |
| G8 | Evento de conversão configurado e testado ponta a ponta | teste com UTM | D-N6 |
| G9 | Registro de autorização assinado, com hash, canal e data | [DECISOES-HUMANAS-N004.md](DECISOES-HUMANAS-N004.md) D-N7 | D-N7 |

**Cenário vigente — D-N2-C (sem destino):** o endcard atual já está correto. "Conheça o Marca Salão" é CTA de marca, não promete chegada, não simula botão e não cita bio. A peça pode ser aprovada **sem link** — mas, nesse caso, é campanha de marca e **não mensurável** como conversão.

**Cenário D-N2-A (landing `/conheca-a-agenda`, PR #74):** exige G1 a G3 satisfeitas. Hoje a rota responde **404**; nenhuma legenda deve prometer o que a rota não entrega.

## 8. Estado de D-N1 a D-N7

| ID | Pergunta | Estado em 02/12/2026 | O que falta | O que esta ficha já entrega |
| --- | --- | --- | --- | --- |
| **D-N1** | Qual objeto é a NS-001? | **recomendação registrada, aprovação pendente** | ato do titular, com versão e hash | hash, duração, ficha técnica e a ressalva de que o master atual não passa (§9) |
| **D-N2** | Qual o destino do CTA? | aberta | escolher A/B/C/D e registrar URL | condições G1–G3 do §7 |
| **D-N3** | Qual identidade a peça usa? | aberta | aceitar a exceção petróleo/menta ou migrar ao `frame.md` | paleta e contraste medidos (§6) |
| **D-N4** | "Studio Bella" na comunicação? | aberta **e ampliada** | decidir sobre fala **e** sobre a imagem (§5, cena 3) | inventário do nome em tela |
| **D-N5** | CTA, bio e UTM | aberta | três legendas finais + bio conferida | condições G5–G7 |
| **D-N6** | Analytics e evento | aberta | ferramenta, evento e teste | condição G8 |
| **D-N7** | Autoriza publicar? | aberta | registro assinado | lista de campos no §7 |

Nenhuma das sete pode ser considerada decidida por esta ficha. A única alteração de estado é a de D-N1: deixou de ser "sem resposta" e passou a "recomendação de trabalho registrada, sem aprovação".

## 9. Veredito da ficha

**A v2.8 não é homologável como está.** Não por falha técnica — a peça é a única aderente a VIDEO CLEAN e o master está íntegro — mas por três elementos que aparecem **na imagem** e que o próprio guardrail do tenant veta ou restringe:

1. **"No-show" em 144 px** na cena 2, além dos chips nas cenas 1 e 2 → termo vetado, e no maior texto da peça;
2. **chips "A pagar" e "Pago"** → UI de pagamento, vetada por `guardrails.json` e pelo `frame.md`;
3. **"Studio Bella – Demonstração"** em tela cheia na cena 3 → D-N4 trata da fala; a imagem não estava coberta pela decisão.

Corrigir exige **recomposição e re-render** (v2.9) — fora do escopo desta operação, que não renderiza. O que a ficha entrega é o objeto certo, medido, com a lista fechada do que precisa mudar ([NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §7).

**Consequência para D-N1:** quando o titular confirmar o objeto, o hash registrado deve ser o do corte **aprovado** (v2.9), não o da v2.8. Registrar `8e2406f7…1962fc` como objeto aprovado significaria aprovar uma peça que reprova no próprio guardrail.

## 10. Evidências e reprodução

Quadros extraídos nesta estação, **somente leitura** sobre o master (o arquivo não foi alterado; o hash permanece o do §2):

```powershell
New-Item -ItemType Directory -Force .workspace/logs/n004/frames-v28 | Out-Null
$src = '.workspace/tmp/ns001-studio-bella-v28/entrega/NS-001-Studio-Bella-v2.8-instagram.mp4'
foreach ($t in '0.5','3.0','7.0','9.0','11.0','13.0','15.5','18.0','21.0') {
  & '.workspace/tools/ffmpeg/ffmpeg.exe' -y -hide_banner -loglevel error -ss $t -i $src `
    -frames:v 1 ".workspace/logs/n004/frames-v28/frame-$($t.Replace('.','_')).png"
}
```

Arquivos em `.workspace/logs/n004/frames-v28/` (locais, não versionados; qualquer estação os reproduz com o comando acima). Medições de caixa de conteúdo, contraste, cor e fade foram feitas por script local em `.workspace/tmp/n004/` (`bbox.py`, `contrast.py`, `colors.py`, `cuts.py`, `fade.py`, `onscreen_guardrail.py`).

## 11. Conferência documentação × mídia (02/12/2026)

Cada afirmação do pacote sobre mídia foi confrontada com o disco nesta estação.

| Afirmação documental | Verificação | Estado |
| --- | --- | --- |
| v1 `missing`, 2.138.950 bytes, hash `78017b98…` | nenhum arquivo com esse tamanho em `.workspace/`; o índice aponta para uma worktree já removida | **confirmado** |
| v2.7 `local-only`, 555.870 bytes, `86fe2a52…` | três entregáveis presentes (facebook, instagram, youtube), mesmo hash | **confirmado** |
| v2.8 `local-only`, 325.969 bytes, `8e2406f7…` | seis cópias presentes, mesmo hash | **confirmado** |
| Nenhum MP4 rastreado | `git ls-files '*.mp4'` → 0 | **confirmado** |
| "Áreas seguras: sim" para a v2.8 | medição do §6: cena 3 a 16 px | **corrigido** — [NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md) §4 passou a "não na cena 3" |
| "Reprodução determinística não testada" | reexecução independente com o mesmo SHA-256 | **corrigido** — [NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md) §6 passou a "comprovada nesta estação" |
| "Narração: 0 violações" | válido para o texto falado; a imagem tem 2 violações em C1 e 2 em C2 | **complementado** — §5 desta ficha e P0-8 em [PENDENCIAS-E-DECISOES.md](PENDENCIAS-E-DECISOES.md) |

Nenhuma outra divergência foi encontrada entre o que os 20 documentos afirmam e o que existe no disco. As três correções acima são de **conteúdo de QA**, não de mídia: os arquivos estão onde os documentos dizem que estão.

## 12. O que esta ficha não faz

- Não aprova, não homologa, não publica, não agenda, não renderiza.
- Não altera o master, os manifestos, as artes aprovadas nem os roteiros existentes.
- Não substitui D-N1 a D-N7.

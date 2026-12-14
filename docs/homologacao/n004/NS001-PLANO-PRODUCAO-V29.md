# NS-001 — plano de produção da v2.9

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9` · **Branch:** `codex/n004-campaign-readiness`
- **Objeto:** plano de correção do master v2.8 (`8e2406f7…1962fc`) para um corte v2.9 que passe no próprio guardrail.
- **O que é:** especificação de produção, checklist de QA e critérios de aceite, prontos para execução técnica posterior.
- **O que não é:** produção, aprovação ou homologação da v2.9. **Nada foi renderizado, alterado ou gerado nesta operação.**

## 0. Regras deste plano

1. Os oito achados vêm de [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §2. Nenhum problema novo foi inventado; onde apareceu uma **restrição técnica** (validador, compilador), ela está marcada como restrição, não como achado.
2. A v2.8, seus manifestos, suas artes e todo o histórico permanecem intactos. A v2.9 nasce em diretório próprio.
3. Nomes, caminhos e comandos abaixo foram lidos no repositório nesta estação. Nenhum caminho foi inventado.
4. Decisão editorial não se resolve por plano: onde há escolha de marca, ela está marcada como pendente.

## 1. Matriz dos oito achados

| # | Sev. | Cena | Achado (como está na avaliação) | Origem | Correção na v2.9 |
| --- | --- | --- | --- | --- | --- |
| F-01 | P0 | C2 (6–12 s) | "No-show" a 144 px, maior texto da peça | composição (rótulo de status) | remover o termo da tela — §6 |
| F-02 | P0 | C1 e C2 | chips "A pagar" e "Pago" nos cartões | interface demonstrativa (captura) | recapturar ou recortar antes da coluna de chips — §7 |
| F-03 | P1 | C3 (12–17 s) | "Studio Bella – Demonstração" em tela cheia | arte (captura do app) | decisão pendente, três alternativas — §8 |
| F-04 | P1 | C3 | cena fora da área segura, barra de rolagem visível, corte na linha de filtros | arte + área segura | arte nova, reenquadrada — §8 e §9 |
| F-05 | P2 | C4 (17–22 s) | placa branca atrás do logo; legenda a 22 px do limite | arte (endcard aprovado v2.4) | arte nova de endcard — §10 |
| F-06 | P2 | C4 / fim | fade para preto nos últimos 0,5 s | pipeline (não é manifesto) | aceitar registrando ou abrir item técnico — §10.3 |
| F-07 | P2 | C3 (narração) | P-A promete resultado filtrado que a arte não mostra | roteiro | ajustar a frase de C3 — §11 |
| F-08 | P2 | processo | QA não audita texto em pixels | documental | item T-16 já criado; checklist §12 |

Distribuição: **P0 = 2** (F-01, F-02) · **P1 = 2** (F-03, F-04) · **P2 = 4** (F-05 a F-08).

Por origem: **arte = 3** (F-03, F-04, F-05) · **composição = 1** (F-01) · **interface demonstrativa = 1** (F-02) · **roteiro = 1** (F-07) · **pipeline = 1** (F-06) · **processo = 1** (F-08).

## 2. O que a v2.9 herda e o que muda

**Herdado, sem alteração:** identidade petróleo `#025C5D` / menta `#EDFCF7` / texto `#1F2A33`; grade de 4 cenas **6 + 6 + 5 + 5 s = 22,0 s**; 1080×1920 a 30 fps; ausência total de faixa de áudio; microcopies de transparência; endcard com CTA neutra; tipografia e hierarquia.

**Alterado:** o texto de status da C2, a captura de prova (chips), a arte da C3, a arte da C4 e uma frase da narração candidata.

**Fora do escopo:** cor, duração, ordem das cenas, locução, áudio, publicação.

## 3. Estrutura de arquivos proposta

```
02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v29/
├── campanha-v29.editorial.json
├── pedido-editorial-v29.video-request.json
└── fontes/
    ├── CAP-05-v29-agenda.png        (nova captura ou recorte limpo)
    ├── CAP-06-v29-filtro.png        (arte nova da cena 3)
    └── CAP-07-v29-endcard.png       (arte nova do endcard)
```

A v2.8 continua em `editorial-v28/` e continua sendo a referência de comparação. O padrão de reutilização de fontes já existe: a v2.8 usa `editorial-v27/fontes/` sem recaptura.

Saída de trabalho (fora do Git): `.workspace/tmp/ns001-studio-bella-v29/` com `media/`, `entrega/` e `qc/`.

## 4. Especificação visual corrigida

### C1 — A agenda da semana (0–6 s)

| Item | Especificação |
| --- | --- |
| Componente | `product-context` (0–2,8 s) → `product-proof` (2,6–6,0 s) |
| Título | "A agenda da semana", 80 px, petróleo, y 310 |
| Prova | recorte da agenda com contexto da semana; **sem a coluna de chips** |
| Destaques | "09:00" (200 px) · "Mechas e Iluminação" (76 px) · "Confirmado" (60 px, chip desenhado) |
| Microcopy | "Captura real do ambiente de demonstração" (y 950) · "Dados reais do cenário de demonstração" (y 1170) |
| Texto vetado | nenhum |

Os três destaques são valores verificados na evidência (`values`), e o chip de status é **desenhado pela composição**, não recortado da captura. Por isso a C1 sobrevive à remoção da coluna de chips.

### C2 — Status do atendimento (6–12 s)

| Item | Especificação |
| --- | --- |
| Componente | `status-sequence` |
| Estados | **2** na opção A (Confirmado, Concluído) · **3** na opção B (com "Não compareceu" verificado) |
| Prova | mesmo recorte limpo da C1 |
| Texto grande | o rótulo do estado, 144 px |
| Linha de apoio | "09:00 · Mechas e Iluminação" / "16:30 · Coloração Completa" |
| Microcopy | "Status reais dos cartões da agenda" |
| Texto vetado | **"No-show" proibido** |

Detalhe da opção A: 6,0 s ÷ 2 estados = 3,0 s por estado. Da opção B: 2,0 s por estado.

### C3 — Filtro por profissional (12–17 s)

| Item | Especificação |
| --- | --- |
| Componente | `static-art` com arte nova (`CAP-06-v29-filtro.png`) |
| Conteúdo | captura do app com "Mariana Silva" selecionada no filtro |
| Enquadramento | cartão do app inteiro dentro de x 65–1015; nada cortado na base; barra de rolagem ausente |
| Cabeçalho | decisão pendente (§8) |
| Microcopy | nenhuma nova |

### C4 — Endcard (17–22 s)

| Item | Especificação |
| --- | --- |
| Componente | `brand-endcard` com arte nova (`CAP-07-v29-endcard.png`) |
| Logo | monograma MS/tesoura **com transparência real** (ou placa menta intencional), sem placa branca |
| CTA | "Conheça o Marca Salão" — neutro, sem botão, sem URL |
| Posição da legenda | base do texto ≤ y 1200 (hoje 1226) |
| Áudio | nenhum |

## 5. Texto: o que sai e o que entra

**Sai da composição** (termos vetados por `tenants/marca-salao/guardrails.json`):

| Termo | Onde estava | Substituto |
| --- | --- | --- |
| "No-show" | macro da C2 e chip da captura | "Não compareceu" **se** houver evidência verificável; senão, remover o estado |
| "A pagar", "Pago" | chips das C1 e C2 | nenhum — UI financeira sai de quadro |
| "Studio Bella" | cabeçalho da C3 | decisão pendente (§8) |

**Também vetados e proibidos em qualquer texto novo:** whatsapp, sms, lembrete, 24h, automático e flexões, redução de faltas, faturamento, "meu salão", "sistema completo", pagamento, cobrança, checkout, cartão de crédito.

**Atenção a um resíduo da v2.8:** o pedido `pedido-editorial-v28.video-request.json` tem, nos campos `caption` e `narration`, texto com "no-show" e "sistema completo". Esses campos não vão à imagem no modo clean, mas o pedido da v2.9 deve ser escrito limpo desde o início — inclusive neles — para não reprovar em auditoria de arquivo.

## 6. Cena 2 — o caso "No-show" (decisão editorial)

**Restrição técnica que condiciona a solução:** o validador do motor exige que todo rótulo de status, horário e serviço exista na lista `values` da evidência (`_validate_highlight` em `tools/editorial_compose.py`). A evidência atual contém **"No-show"**, não "Não compareceu". Exibir "Não compareceu" sobre essa captura seria declarar uma proveniência que o arquivo não tem.

Três caminhos, com consequências reais:

| Opção | O que acontece | Custo | Risco |
| --- | --- | --- | --- |
| **A — dois estados** | A sequência mostra Confirmado e Concluído; o terceiro estado sai da peça | zero código; ajuste de manifesto e de uma frase da narração | a peça deixa de mostrar o status negativo — perde um argumento de "visão completa" |
| **B — localização do produto** | O app passa a exibir "Não compareceu"; nova captura gera nova evidência com o valor verificado | depende do produto (outra frente) + nova captura | prazo fora do controle da campanha |
| **C — mudar a mensagem** | A C2 deixa de enumerar status e passa a mostrar horário e serviço | composição nova | muda o argumento da campanha; é decisão editorial, não técnica |

**Não escolho por conta própria.** Registro que A é a única executável hoje sem dependência externa, e que B é a única que preserva a mensagem original. A escolha alimenta D-N1 e deve ser tomada antes do render.

## 7. Cena 2 e C1 — remover a UI financeira

Duas rotas, ambas sem alterar ferramenta:

1. **Recaptura limpa (preferida).** Nova sessão do ambiente de demonstração, com os cartões sem os chips de pagamento, se o produto permitir ocultá-los. Gera nova evidência, novo SHA-256, nova lista de regiões. É a única rota que preserva o cartão inteiro.
2. **Recorte antes da coluna de chips (alternativa).** Na captura atual (665×605), os chips começam em **x ≈ 489** — medido na ampliação de `CAP-02-inapp-semana-scroll.png`, recorte 380–580 px ampliado 4×. Recortar **todas as regiões de prova** — tanto a de contexto da semana quanto a do cartão — com `x` inicial 77 e **largura ≤ 410 px** exclui tanto o chip de status quanto o de pagamento. A região de contexto atual (`w 549`) também alcança o cartão e precisa ser estreitada.

Consequências da rota 2, que precisam de aceite visual: o cartão perde a borda direita (o recorte termina no meio) e o status deixa de aparecer por cor dentro da prova — passa a existir só como texto desenhado. A microcopy "Captura real do ambiente de demonstração" continua verdadeira nos dois casos.

**Máscara sobre o chip não é opção nesta operação:** exigiria um recurso novo de composição (desenho de retângulo sobre a prova), ou seja, alteração de `tools/editorial_compose.py` — proibida aqui e pertencente à N-003.

## 8. Studio Bella — decisão editorial pendente

O nome aparece no cabeçalho da captura da C3. A decisão D-N4 foi escrita sobre a **fala** e não cobre a arte. Três alternativas, sem escolha unilateral:

| Opção | Efeito | O que custa | O que preserva |
| --- | --- | --- | --- |
| **A — remover o nome** | cabeçalho passa a "AGENDA DO SALÃO" + "Demonstração" | arte nova; some a identificação do salão-exemplo | clareza de que é demonstração |
| **B — nome genérico** | "Salão Demonstração" no lugar do nome fictício | arte nova; mantém a leitura de exemplo sem marca inventada | contexto de exemplo |
| **C — manter e declarar** | nome atual + declaração explícita de que é demonstração | exige texto adicional (tela ou fala) e nova validação | continuidade com a v2.4 |

Enquanto a decisão não existe, a produção não deve gerar a arte da C3: qualquer das três exige um arquivo diferente.

## 9. Áreas seguras e margens

Contrato vigente no manifesto (`safeAreas`, base `meta-reels-ads-approximation`): topo 14 %, base 35 %, laterais 6 %.

| Perfil | Topo (px) | Base (conteúdo ≤) | Esquerda ≥ | Direita ≤ |
| --- | --- | --- | --- | --- |
| `instagram-reels-video` | 269 | 1248 | 65 | 1015 |
| `facebook-reels-video` | 269 | 1248 | 65 | 1015 |
| `youtube-shorts` | 230 | 1440 | 65 | 994 |

Aplicação: prova e títulos das C1/C2 dentro de 65–1015; arte da C3 **inteira** dentro de 65–1015 (hoje 16–1058); legenda do endcard ≤ 1200; nada abaixo de 1248 exceto fundo.

Verificação prevista: `--safe-area-preview` gera as sobreposições de QC; a checagem final é a medição da caixa de conteúdo nos quadros renderizados, como no §6 da ficha.

## 10. Endcard e fade

### 10.1 Placa branca (F-05)

A placa está **assada na arte aprovada** `CAP-04-cta-marcasalao.jpg` — não é efeito de composição em tempo de render. A correção é uma arte nova com o monograma em transparência real (ou placa menta deliberada), mantendo "Conheça o Marca Salão" e a posição do conjunto.

### 10.2 Posição da legenda

Hoje o texto termina em y 1226, 22 px acima do limite de 1248. Na arte nova, a base do texto deve ficar em **≤ 1200**, deixando folga para a interface do Reels.

### 10.3 Fade final (F-06)

**Restrição técnica, não escolha de montagem:** o compilador fixa `transitionOut: 'fade'` para o último beat (`platform/src/compile-video-request.ts`) e o adaptador aplica `FADE_OUT_SECONDS = 0.5` (`tools/render_local.py`). Não há campo de manifesto que desligue isso.

Duas saídas legítimas: **(a)** aceitar o padrão da casa e registrá-lo como característica do formato; **(b)** abrir item técnico para a N-003 permitir `cut` no último beat. Este plano **não** altera código; a escolha é do titular.

## 11. Narração candidata

**P-A permanece a candidata** e **não** entra no master: o vídeo continua mudo. O texto vai para `04-legendas/`, em arquivo novo da v2.9, preservando os arquivos da v2.8.

| Cena | P-A (original) | Ajuste necessário |
| --- | --- | --- |
| C1 | "Na agenda da semana, cada atendimento mostra horário, serviço e status." | nenhum |
| C2 | "Confirmado, concluído ou não compareceu: o status de cada cliente num relance." | se a opção A do §6 vencer: "Confirmado ou concluído: o status de cada cliente num relance." |
| C3 | "Filtre por profissional e acompanhe só os atendimentos dele." | **corrigir** (F-07): "Selecione o profissional e veja a agenda dele." |
| C4 | "Conheça o Marca Salão e organize seus atendimentos." | nenhum |

Tempos: 17,1 s estimados em 22,0 s (folga 4,9 s); com o corte de C2, ~16,3 s (folga ~5,7 s). O texto corrido da v2.9 deve ser validado com `validate_text_against_guardrails` **e** com `check_ui_elements=True`, além da transcrição do texto em tela.

## 12. Checklist de inspeção do vídeo renderizado

Camada técnica (executável):

| # | Item | Como |
| --- | --- | --- |
| V-01 | 1 stream de vídeo H.264/yuv420p | `ffprobe` |
| V-02 | 1080×1920, 30/1 fps | `ffprobe` |
| V-03 | Duração = soma das cenas (22,000 s ± 0,05) | `ffprobe` |
| V-04 | **0 streams de áudio** | `ffprobe` (VIDEO CLEAN) |
| V-05 | SHA-256 do MP4 registrado no manifesto e no relatório | `Get-FileHash` |
| V-06 | Os três perfis byte-idênticos ou diferenças justificadas | `Get-FileHash` |
| V-07 | Áreas seguras sem violação nos três perfis | sobreposição + medição de caixa |
| V-08 | Contraste dos textos ≥ 4,5:1 (grande ≥ 3:1) | cálculo sobre tokens |
| V-09 | Fade final: medir o escurecimento e registrar a decisão do §10.3 | amostragem de quadros |

Camada de texto em tela (a que faltava):

| # | Item | Como |
| --- | --- | --- |
| V-10 | Transcrever **todo** o texto visível de cada uma das 4 cenas | quadros em resolução nativa, 2 por cena no mínimo |
| V-11 | Validar a transcrição com `check_ui_elements=True` | `validate_text_against_guardrails` |
| V-12 | Confirmar ausência de termo vetado e de UI financeira | resultado do V-11 = 0 violações |
| V-13 | Confirmar que nenhum texto aparece cortado, sobreposto ou fora de área segura | inspeção dos quadros |

A transcrição do V-10 entra no relatório da operação — não basta o validador rodar sobre o roteiro.

## 13. Critérios de aceite da v2.9

| # | Critério | Evidência exigida |
| --- | --- | --- |
| A-01 | Master gerado, identificado por SHA-256 **do arquivo real** | hash + tamanho + `ffprobe` no relatório |
| A-02 | 0 streams de áudio | `ffprobe` |
| A-03 | 4 cenas, 22,0 s, 1080×1920, 30 fps | `ffprobe` |
| A-04 | Texto em tela: **0 violações** | V-10 a V-12 transcritos e anexados |
| A-05 | Comparação visual com a v2.8: mesmas cenas e tempos; cada diferença listada e justificada | tabela quadro a quadro mais os dois hashes |
| A-06 | Áreas seguras: 0 violações nos três perfis | medições e sobreposições |
| A-07 | Nenhuma UI de pagamento visível em nenhum quadro | inspeção dos quadros da C1 e C2 |
| A-08 | Narração da v2.9 em `04-legendas/`, sem áudio no MP4 | arquivo TXT + `ffprobe` |
| A-09 | D-N1 registrada com o hash da v2.9 — **não** com o da v2.8 | registro datado |
| A-10 | v2.8 e histórico intactos | `git status` limpo e hashes inalterados |

**Nada disso se cumpre por plano.** A-01 a A-10 são condições de aceite da peça gerada; enquanto não houver render, a v2.9 **não existe**.

## 14. Dependências de decisão humana

| Decisão | Pergunta | Bloqueia |
| --- | --- | --- |
| **D-N1** | o objeto é o corte de 22 s? | tudo; o hash a registrar é o da v2.9 |
| **C2** (§6) | dois estados, localização do produto ou mudança de mensagem? | arte da C2, manifesto e narração |
| **D-N4 ampliada** (§8) | o nome do salão fica, sai ou vira genérico? | arte da C3 |
| **D-N3** | mantém a exceção petróleo/menta? | paleta da v2.9 |
| **D-N2/D-N5** | destino, CTA, bio e UTM | legenda final; não bloqueia o render |
| **§10.3** | fade: aceitar o padrão ou abrir item técnico | fechamento do endcard |

D-N1 continua **aberta**. Esta operação não a aprova, e a v2.9 não é considerada aprovada por existir este plano.

## 15. Handoff para produção técnica

### 15.1 Pré-requisitos (verificados nesta estação)

| Ferramenta | Situação |
| --- | --- |
| Python | 3.13.15 no PATH |
| FFmpeg / FFprobe | portáteis em `.workspace/tools/ffmpeg/` (ffmpeg 9.1); o código procura no PATH **ou** nessa pasta |
| Node | v24.20.0 no PATH (ponte `tools/render_bridge.mjs`) |

Se o FFmpeg não estiver no PATH da sessão, expor temporariamente a pasta portátil:

```powershell
$raiz = git rev-parse --show-toplevel
$env:PATH = (Join-Path $raiz '.workspace/tools/ffmpeg') + ';' + $env:PATH
```

### 15.2 Ordem de execução (comandos existentes, a partir da raiz)

```powershell
# 1. composição das mídias de cena
python tools/editorial_compose.py `
  --manifest 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v29/campanha-v29.editorial.json `
  --root . --output-dir .workspace/tmp/ns001-studio-bella-v29/media --json

# 2. prévia de áreas seguras (QC, não entra no MP4)
python tools/editorial_compose.py `
  --manifest 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v29/campanha-v29.editorial.json `
  --root . --output-dir .workspace/tmp/ns001-studio-bella-v29/qc/areas-seguras `
  --safe-area-preview --json

# 3. prévia do pedido, sem render
python tools/produce_video.py `
  --input 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v29/pedido-editorial-v29.video-request.json `
  --plan-only --json

# 4. render VIDEO CLEAN (sem legenda queimada, sem SRT, sem áudio)
python tools/produce_video.py `
  --input 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v29/pedido-editorial-v29.video-request.json `
  --output-dir .workspace/tmp/ns001-studio-bella-v29/entrega --clean --json
```

Reexportação de um perfil, se necessário: acrescentar `--profile youtube-shorts` (ou o perfil em questão) ao comando 4.

### 15.3 Validação

```powershell
# streams, geometria e duração
.workspace/tools/ffmpeg/ffprobe.exe -v error `
  -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt `
  -show_entries format=duration -of default=noprint_wrappers=1 `
  .workspace/tmp/ns001-studio-bella-v29/entrega/NS-001-Studio-Bella-v2.9-instagram.mp4

# hash
Get-FileHash .workspace/tmp/ns001-studio-bella-v29/entrega/NS-001-Studio-Bella-v2.9-instagram.mp4 -Algorithm SHA256

# suítes existentes
python tools/run_tests.py --fast --json
python tools/run_tests.py --render --json   # lento; inclui render real
```

O gate `--fast` é o padrão; `--render` é o que exercita FFmpeg de verdade e deve ser rodado antes de declarar a peça pronta.

### 15.4 Arquivos a criar (nenhum existe ainda)

| Arquivo | Papel |
| --- | --- |
| `editorial-v29/campanha-v29.editorial.json` | manifesto da v2.9, derivado do v28 |
| `editorial-v29/pedido-editorial-v29.video-request.json` | pedido com narração P-A ajustada e textos limpos |
| `editorial-v29/fontes/CAP-05-v29-agenda.png` | evidência de prova sem UI financeira |
| `editorial-v29/fontes/CAP-06-v29-filtro.png` | arte da C3 |
| `editorial-v29/fontes/CAP-07-v29-endcard.png` | arte do endcard |
| `04-legendas/ns001_roteiro_001_v29_narracao.txt` | narração P-A da v2.9 |

Cada asset novo precisa entrar em `assets`/`evidence` com **SHA-256 real** e em `assetScopes` com caminho terminado em `/`. O manifesto valida hash e região: asset sem hash correto não compila.

### 15.5 Dependências e riscos

- **Captura nova:** exige o ambiente de demonstração ativo; é o único passo que depende de algo fora do repositório.
- **Arte da C3 e C4:** dependem das decisões D-N4 e do §10; sem elas, o render para.
- **Fade:** sem mudança de código, o corte termina em fade. Registrar a escolha.
- **Validador:** rótulo de status fora de `values` reprova a compilação — não é bug, é a regra de proveniência.
- **Escopo proibido:** não tocar em `platform/`, `renderers/`, `tools/`, `tools/studio/`, workflows, contratos ou `main`; não alterar as worktrees da N-003.

## 16. Validações executadas nesta operação

| Validação | Resultado |
| --- | --- |
| Guardrail sobre o texto em tela proposto (C1, C2 na opção A, C3, C4) | **0 violações** com `check_ui_elements=True` |
| Guardrail sobre a narração P-A ajustada (duas variantes de C2) | **0 violações** |
| Links relativos do pacote | 0 quebrados |
| Caminhos absolutos de máquina nos documentos | 0 |
| Hash do master v2.8 | inalterado: `8e2406f7…1962fc` / 325.969 bytes |
| Mídia criada nesta operação | **nenhuma** |

O teste do guardrail foi feito sobre a **especificação**, não sobre pixels: ele prova que o texto planejado é limpo, não que o vídeo futuro estará limpo. Essa segunda prova é o V-10 a V-12, depois do render.

## 17. O que este plano não faz

- Não gera mídia, não renderiza, não recorta, não recaptura — **nenhuma mídia final foi criada**.
- Não altera a v2.8, suas artes, seus manifestos ou seu hash.
- Não decide D-N4 nem a opção da C2.
- Não publica, não agenda, não abre PR e não faz merge.
- Não transforma a v2.9 em peça aprovada: o aceite é humano e posterior ao render.

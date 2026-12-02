# NS-001 v2.9 — homologação técnica da produção

- **Operação:** NS-001-PROD-V29 · **Data:** 02/12/2026
- **Branch:** `codex/ns001-v29-controlled-production`, derivada de `a24ec84` (head da N-004)
- **Worktree isolada:** `.workspace/worktrees/ns001-v29`
- **Estado:** master produzido, inspecionado e comparado. **Não aprovado para publicação.**

> Este documento registra o que foi efetivamente gerado e medido. O veredito continua sendo humano: a v2.9 é uma **candidata técnica**, não uma campanha aprovada.

## A — Estado Git

| Item | Valor |
| --- | --- |
| Branch de produção | `codex/ns001-v29-controlled-production` |
| Base | `a24ec84` — head verificado da N-004 (`docs/homologacao/n004` com 21 documentos) |
| Worktree | `.workspace/worktrees/ns001-v29` (dentro de `<RAIZ>`) |
| `main` | não tocada |
| Branch da N-003 | não tocada; nenhuma worktree alheia alterada |
| PR #40 | não tocada |
| Outras worktrees | preservadas (`hf001`, `hf004`, `hf005`, `n001`, `n003`, `n004`, `ns001v2`, `op24`, `op26`) |

`platform/dist` não é versionado: foi copiado do checkout principal para a worktree (mesma árvore de `platform/src`, conferida por `git diff` vazio entre `main` e esta branch). É artefato de build ignorado pelo Git, necessário para o render.

## B — Entradas

| Entrada | Caminho | Estado |
| --- | --- | --- |
| Master v2.8 | `.workspace/tmp/ns001-studio-bella-v28/entrega/NS-001-Studio-Bella-v2.8-instagram.mp4` | íntegro, **não alterado** |
| SHA-256 v2.8 | `8e2406f761b28eb40da82780292b6621a4ba5ae10a9fe31f110df12d481962fc` | confere |
| Tamanho v2.8 | 325.969 bytes · 22,000 s · 660 quadros · 1080×1920 · 30/1 · h264/yuv420p · **0 áudio** | confere |
| Captura da agenda | `editorial-v27/fontes/CAP-02-inapp-semana-scroll.png` | reutilizada, hash inalterado |
| Captura do filtro | `editorial-v27/fontes/CAP-03-v24-filtro.jpg` | reutilizada, hash inalterado |
| Arte de endcard v2.4 | `editorial-v27/fontes/CAP-04-cta-marcasalao.jpg` | **fonte** da arte corrigida |
| Arte de endcard v2.9 | `editorial-v29/fontes/CAP-05-endcard-v29.png` | nova, `d1c30c73a9e7402af98ffde56ac8d6a4d3fb12c24ecbbc54efd967d744d52ee9` |

Arquivos de entrada da composição:

| Arquivo | SHA-256 |
| --- | --- |
| `editorial-v29/campanha-v29.editorial.json` | `41d9efaf658e6f50cf088a306d9aacc3498b2151001fa40f3e3c97fd983ea3ca` |
| `editorial-v29/pedido-editorial-v29.video-request.json` | `18870542dbda8438de5efb8dac38f300846a88524656950c3b2ba2b1e5e5e279` |
| `04-legendas/ns001_roteiro_001_v29_narracao.txt` | `a94a22ffd71c2be61c4c4a69bad2e5000cd8b40faa78dc42e5f83e1339c79976` |

Os JSON estão com terminações de linha LF, como os manifestos v2.7 e v2.8 já versionados: o arquivo em disco é idêntico ao blob do Git, em qualquer estação.

## C — Decisões humanas aplicadas

| Decisão | Aplicação |
| --- | --- |
| **A — cena 2 com dois estados reais** | `status-sequence` passou a **Confirmado** e **Concluído**, únicos estado e horários que a evidência comprova. Nenhum rótulo inventado, nenhuma tradução declarada como fonte, nenhum guardrail desativado. |
| **B — identificação genérica** | A cena 3 deixou de ser a arte estática com o cabeçalho da captura. Passou a ser composição que usa **apenas o recorte da área de filtros** (`x 83, y 930, w 890, h 280`), sem o bloco de título onde estava o nome. A referência genérica é a microcopy **“Ambiente de demonstração”**, coerente com a microcopy já existente na cena 1. Não foi inventado nome de salão: criar um segundo nome fictício apenas trocaria um problema por outro. |
| **C — fade final de 0,5 s** | Mantido o padrão do projeto. `platform/src/compile-video-request.ts` e `tools/render_local.py` **não foram alterados**. O comportamento foi medido no arquivo final (§J, V-09). |

## D — Os oito achados e a resolução

| # | Sev. | Achado | Resolução na v2.9 | Como foi verificado |
| --- | --- | --- | --- | --- |
| F-01 | P0 | “No-show” a 144 px na cena 2 | Estado removido da sequência; nenhuma cena exibe o termo | transcrição dos quadros + guardrail |
| F-02 | P0 | chips “A pagar”/“Pago” | Prova recortada em `x 77..477`; os chips começam em `x≈488` e ficam fora do quadro em todas as cenas | inspeção dos quadros das 4 cenas |
| F-03 | P1 | “Studio Bella – Demonstração” em tela | Cabeçalho fora do recorte; composição nova com “Filtre por profissional” | frame de 13,5 s e 14,0 s |
| F-04 | P1 | Cena 3 fora da área segura, barra de rolagem, corte na linha de filtros | Recorte sem a barra de rolagem e sem corte: cartão inteiro dentro de `x 90..990` | medição de caixa (90..990) |
| F-05 | P2 | placa branca atrás do logo | Arte corrigida: branco da placa substituído pela menta da arte, preservando tile, sombra e tipografia | comparação lado a lado |
| F-06 | P2 | fade para preto nos últimos 0,5 s | **Mantido por decisão humana C**; comportamento medido e registrado | amostragem 21,4 / 21,6 / 21,95 s |
| F-07 | P2 | P-A prometia resultado filtrado | Fala da cena 3 passou a “Selecione o profissional e veja a agenda dele.” | roteiro entregue |
| F-08 | P2 | QA não auditava texto em pixels | Transcrição cena a cena com validador de UI (V-10..V-13) | §J |

## E — Arte

### E.1 Endcard (CAP-05)

Correção pontual sobre a arte aprovada de v2.4: o branco da placa (conectado às bordas do quadro do logo) foi substituído pela menta `#EDFCF7` por preenchimento por contiguidade, e o bloco de texto do CTA foi deslocado 34 px para cima. **Nada foi redesenhado**: tile, monograma, sombra, tipografia e texto são os pixels originais.

| Medida | Antes (CAP-04) | Depois (CAP-05) |
| --- | --- | --- |
| Placa branca | 417 × 417 px (x 330–746, y 620–1036) | ausente |
| Base do texto do CTA | y 1224 | y 1190 |
| Pixels quase-brancos fora do tile (anel de controle) | — | 0 |

### E.2 Recortes usados (nenhuma captura foi editada)

| Região | Origem | Caixa | Uso |
| --- | --- | --- | --- |
| `semana-filtros` | CAP-02 | 64, 95, 514 × 149 | contexto da cena 1 |
| `cartao-confirmado-texto` | CAP-02 | 77, 450, 400 × 93 | prova das cenas 1 e 2 |
| `cartao-concluido-texto` | CAP-02 | 77, 350, 400 × 92 | prova da cena 2 |
| `filtros-agenda` | CAP-03 | 83, 930, 890 × 280 | cena 3 |

Os recortes de cartão terminam em `x 477`, doze pixels antes do início dos chips. O corte à direita fica dentro do preenchimento do cartão — lê-se como detalhe de interface, e a microcopy declara que é captura do ambiente de demonstração.

## F — Composição

| Cena | Componente | Duração | Conteúdo |
| --- | --- | --- | --- |
| 1 | `product-proof` (2 partes) | 6,0 s | contexto com filtros e semana (0–2,8 s) → cartão + 09:00 + Mechas e Iluminação + chip Confirmado |
| 2 | `status-sequence` | 6,0 s | Confirmado (3,0 s) → Concluído (3,0 s) |
| 3 | `product-context` | 5,0 s | “Filtre por profissional” + área de filtros + “Mariana Silva” + “Ambiente de demonstração” |
| 4 | `brand-endcard` (approved-art) | 5,0 s | endcard corrigido, CTA “Conheça o Marca Salão” |

Tipografia Arial bold/regular do sistema, mesma da v2.8. Nenhuma alteração em `tools/editorial_compose.py`, `tools/render_local.py`, `platform/` ou contratos.

## G — Render

```powershell
python tools/produce_video.py `
  --input 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v29/pedido-editorial-v29.video-request.json `
  --output-dir .workspace/tmp/ns001-marca-salao-v29/entrega --clean --json
```

- Código de saída **0**; os três perfis concluídos (`index.json`: `completedCount: 3`).
- `captionsMode: "clean"`, `burned: false`, `blocks: 0` — sem legenda queimada e sem SRT, conforme a política.
- FFmpeg 9.1 (build gyan) portátil em `.workspace/tools/ffmpeg`; Node v24.20.0 para a ponte da plataforma.
- Log em `.workspace/tmp/ns001-marca-salao-v29/render.log`.

## H — FFprobe do master

| Propriedade | Valor |
| --- | --- |
| Codec / pix_fmt | h264 / yuv420p |
| Resolução | 1080 × 1920 (vertical) |
| Taxa de quadros | 30/1 |
| Quadros | 660 |
| Duração | 22,000000 s |
| Streams de vídeo | 1 |
| **Streams de áudio** | **0** |
| Bitrate do arquivo | ≈ 108 kbit/s |

## I — Integridade

| Item | Valor |
| --- | --- |
| Arquivo | `NS-001-Marca-Salao-v2.9-instagram.mp4` (idem facebook, youtube) |
| Tamanho | **297.105 bytes** |
| **SHA-256** | `c2230a68affed5a529d284708166dab742fd5181d1fe9d4587a9bb1009376893` |
| Cópias idênticas | 9 (3 perfis × 3 produções independentes) |
| Mídia versionada no Git | **não** — o master existe apenas em `.workspace/` nesta estação |

Mídias de cena: `ns001-c1-agenda.mp4` 88.623 B (`25056d57f102…`), `ns001-c2-status.mp4` 90.520 B (`04678769149d…`), `ns001-c3-filtro.mp4` 53.952 B (`6d8b1261e5f9…`), `ns001-c4-cta.png` 195.719 B (`f123ff3ae299…`).

## J — QA visual (V-01 a V-13)

| # | Item | Resultado | Evidência |
| --- | --- | --- | --- |
| V-01 | 1 stream de vídeo H.264/yuv420p | **aprovado** | ffprobe |
| V-02 | 1080×1920, 30/1 | **aprovado** | ffprobe |
| V-03 | duração 22,000 s (tolerância ±0,05) | **aprovado** | ffprobe |
| V-04 | 0 streams de áudio | **aprovado** | `-select_streams a` vazio |
| V-05 | SHA-256 registrado | **aprovado** | §I |
| V-06 | três perfis byte-idênticos | **aprovado** | 6 hashes iguais |
| V-07 | áreas seguras nos três perfis | **aprovado**, 0 violações | `composition-report.json` |
| V-08 | contraste ≥ 4,5:1 | **aprovado** | 7,38 · 13,82 · 5,26 · 8,49 · 8,57 |
| V-09 | fade final medido | **aprovado** (mantido por decisão C) | luminância média 186 → 154 → 28 em 21,4 / 21,6 / 21,95 s |
| V-10 | transcrição de todo o texto visível | **aprovado** | §K |
| V-11 | validador com elementos de UI | **aprovado**, 0 violações | §K |
| V-12 | nenhum termo vetado nem UI financeira | **aprovado** | §K |
| V-13 | nada cortado, sobreposto ou fora de área | **aprovado** | caixas de conteúdo abaixo |

Caixas de conteúdo medidas nos quadros do master (limite útil Instagram/Facebook `x 64..1014`, `y 268..1247`; Shorts `x 64..992`, `y 230..1439`):

| Momento | Caixa | Situação |
| --- | --- | --- |
| 0,4–1,5 s (C1 contexto) | 90..990 × 306..828 | dentro |
| 3,0–5,6 s (C1 cartão) | 138..942 × 336..1197 | dentro |
| 6,4–11,5 s (C2) | 138..942 × 336..1053 | dentro |
| 12,6–16,5 s (C3) | 90..990 × 465..1086 | dentro |
| 17,4–21,4 s (C4) | 267..810 × 624..1191 | dentro |
| 21,6–22,0 s | quadro escurecendo (fade) | esperado |

Comparação com a v2.8: a cena 3 saiu de `16..1058 × 430..1212` (fora da área segura) para `90..990 × 465..1086`; o endcard desceu a base do texto de 1226 para 1191.

## K — QA editorial e proveniência

Transcrição do texto efetivamente visível no master:

| Cena | Texto em tela |
| --- | --- |
| 1 | “A agenda da semana” · “Buscar cliente” · “Todos os profissionais” · “Todos status” · “Semana De 23/11 A 29/11” · “09:00 – 12:30” · “Mechas e Iluminação” · “Cliente não identificado” · “09:00” · “Confirmado” · microcopies |
| 2 | “09:00 – 12:30 / Mechas e Iluminação” · “Confirmado” · “09:00 · Mechas e Iluminação” · “16:30 – 19:00 / Coloração Completa” · “Concluído” · “16:30 · Coloração Completa” · “Status reais dos cartões da agenda” |
| 3 | “Filtre por profissional” · “23 De Nov – 29 De Nov 2026” · “Hoje” · “Dia / Semana / Mês” · “Buscar cliente” · “Mariana Silva” · “Ambiente de demonstração” |
| 4 | “Conheça o Marca Salão” |

- `validate_text_against_guardrails(..., check_ui_elements=True)` sobre a transcrição de cada cena e sobre o roteiro completo: **0 violações**.
- Nenhuma ocorrência de “No-show”, “A pagar”, “Pago”, “pagamento”, “cobrança”, “checkout”, “cartão de crédito”.
- Nenhuma ocorrência de “Studio Bella” em imagem ou fala.
- Proveniência: cada valor exibido existe na lista `values` da evidência; o validador do motor reprovaria qualquer rótulo ausente. Nenhum guardrail foi desativado e nenhuma evidência foi editada.
- A captura de origem continua contendo “No-show” e os chips financeiros — por isso as regiões foram recortadas antes deles, e não “corrigidas” na fonte.

## L — Critérios de aceite A-01 a A-10

| # | Critério | Evidência | Status |
| --- | --- | --- | --- |
| A-01 | master gerado com SHA-256 do arquivo real | `c2230a68…6893`, 297.105 B | **aprovado** |
| A-02 | 0 streams de áudio | ffprobe | **aprovado** |
| A-03 | 4 cenas, 22,0 s, 1080×1920, 30 fps | ffprobe + composição 6/6/5/5 | **aprovado** |
| A-04 | texto em tela com 0 violações | V-10..V-12 | **aprovado** |
| A-05 | comparação visual com a v2.8 com diferenças justificadas | §M e pares lado a lado | **aprovado** |
| A-06 | 0 violações de área segura nos três perfis | `composition-report.json` + medições | **aprovado** |
| A-07 | nenhuma UI de pagamento visível | inspeção de todas as cenas | **aprovado** |
| A-08 | narração separada, sem áudio no MP4 | `04-legendas/ns001_roteiro_001_v29_narracao.txt` + ffprobe | **aprovado** |
| A-09 | D-N1 registrada com o hash da v2.9 | **não executado** — depende do titular | **bloqueado** |
| A-10 | v2.8 e histórico intactos | hash e tamanho da v2.8 conferidos; `git status` limpo | **aprovado** |

Conclusão: **tecnicamente apta para revisão humana**, com A-09 pendente por definição. Segue **não aprovada para publicação**.

## M — Reprodutibilidade

Segunda produção completa, mesmas entradas, diretório distinto (`.workspace/tmp/ns001-marca-salao-v29/reexec`):

| Produção | Instagram | Facebook | YouTube |
| --- | --- | --- | --- |
| 1ª (antes da normalização de fim de linha) | `c2230a68…6893` | `c2230a68…6893` | `c2230a68…6893` |
| 2ª (reexecução) | `c2230a68…6893` | `c2230a68…6893` | `c2230a68…6893` |
| 3ª (após converter os JSON para LF) | `c2230a68…6893` | `c2230a68…6893` | `c2230a68…6893` |

Determinismo **medido**, não presumido: 9 arquivos, um único hash. A terceira produção também confirma que a normalização de fim de linha dos JSON não altera um byte do vídeo. Nenhum metadado volátil no MP4.

Diferenças em relação à v2.8, todas intencionais:

| Cena | v2.8 | v2.9 |
| --- | --- | --- |
| 1 | cartão inteiro com chip “A pagar” | cartão recortado antes dos chips; “A pagar” ausente |
| 2 | 3 estados em 2,0 s cada (incluía “No-show”) | 2 estados em 3,0 s cada |
| 3 | arte estática com “Studio Bella – Demonstração”, fora da área segura | composição com recorte da área de filtros, dentro da área segura |
| 4 | placa branca de 417 px; texto em y 1224 | sem placa; texto em y 1190 |

## N — Pendências

| Item | Situação |
| --- | --- |
| **D-N1 — aprovação do corte** | aberta; o hash a registrar é `c2230a68…6893` |
| **D-N2 — destino/CTA** | aberta; `/conheca-a-agenda` continua 404; endcard segue sem link |
| **D-N5/D-N6/D-N7** | abertas; não bloqueiam o master |
| **D-N4 — Studio Bella** | resolvida na arte (nome ausente); a fala da v2.9 já não o menciona |
| Publicação / agendamento | não autorizados; nada publicado |
| Mídia no Git | master fora do Git, por política; única cópia em `.workspace/` desta estação |
| PR | a abrir em Draft sobre `codex/n004-campaign-readiness` |
| OCR pt-BR | não instalado nesta estação; a transcrição foi feita por inspeção dos quadros |

## O — Handoff

- Master e derivados: `.workspace/tmp/ns001-marca-salao-v29/entrega/` (`NS-001-Marca-Salao-v2.9-{instagram,facebook,youtube}.mp4`, `index.json`, por perfil: manifesto de entrega, pacote, relatório de execução, roteiro de narração).
- Composição e QC: `.workspace/tmp/ns001-marca-salao-v29/{media,qc}`; segunda produção em `reexec/`.
- Para reproduzir: expor o FFmpeg portátil no PATH, rodar `editorial_compose.py` com o manifesto v29 e depois `produce_video.py --clean` com o pedido v29 — os comandos exatos estão em [NS001-PLANO-PRODUCAO-V29.md](NS001-PLANO-PRODUCAO-V29.md) §15.
- Para revisar: assistir ao master, conferir os pares lado a lado em `.workspace/tmp/ns001-marca-salao-v29/qc/compare/` e decidir D-N1 registrando versão e hash.
- A v2.8 permanece intacta e continua sendo a referência de comparação.

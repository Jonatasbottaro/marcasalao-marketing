# Relatório final — N-004 (prontidão de campanhas)

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9` · **Branch:** `codex/n004-campaign-readiness`
- **Worktree:** `<RAIZ>/.workspace/worktrees/n004`
- **Natureza:** relatório de fechamento documental. Nenhum código, motor, CI, contrato ou schema foi alterado; nada foi publicado, agendado, aprovado ou renderizado.

## A — Estado Git

| Item | Valor |
| --- | --- |
| Branch | `codex/n004-campaign-readiness` |
| Base | `origin/main` @ `f07c1c9` |
| HEAD de partida | `7eec740` (3 commits sobre a base) |
| Commits desta rodada | 6 na rodada 2; a rodada 3 acrescenta os commits de ficha/avaliação e de registro dos achados (contagem exata no `git log`) |
| Worktree | `<RAIZ>/.workspace/worktrees/n004` |
| Merge / rebase / pull | nenhum executado |
| Escopo do diff | somente `docs/homologacao/n004/**` |

O checkout principal permaneceu intocado, com as alterações de outras sessões preservadas. O `git fetch origin --prune` foi executado; não houve `git pull`.

## B — Pull Request

| Item | Valor |
| --- | --- |
| PR para `codex/n004-campaign-readiness` | **não existe** — busca no GitHub em 02/12/2026 retornou 0 resultados |
| PR #40 | aberta em Draft, head `codex/nightly-consolidation-20261130`; **não é desta branch** |
| Ferramenta | `gh` portátil 2.63.2 presente em `.workspace/tools/gh`, mas sem autenticação; navegador sem sessão GitHub; nenhum token em variável de ambiente |
| Bloqueio | criação exige ação autenticada do titular |
| Link de criação | `https://github.com/Jonatasbottaro/marcasalao-marketing/compare/main...codex/n004-campaign-readiness?expand=1` |
| Título | `docs(homologacao): pacote N-004 de prontidão de campanhas` |
| Corpo | [PR-BODY.md](PR-BODY.md) |

Não houve tentativa repetida de formulário nem extração de credencial.

## C — Documentação

**Criados nesta rodada (3):** `NS001-COMPARACAO-FINAL.md`, `RELATORIO-FINAL-N004.md`, `PR-BODY.md`.

**Criados na rodada 3 (2):** `NS001-FICHA-HOMOLOGACAO-V28.md`, `NS001-AVALIACAO-EDITORIAL-V28.md`. Pacote final: **20 documentos**.

**Revisados nesta rodada (15):** `README.md`, `INVENTARIO-CAMPANHAS.md`, `NS001-ANALISE-EDITORIAL.md`, `NS001-NARRACAO-CORRIGIDA.md`, `NS001-CTA-E-DESTINO.md`, `NS001-DESTINOS-MATRIZ.md`, `IDENTIDADE-MARCA-SALAO.md`, `DECISOES-HUMANAS-N004.md`, `MULTITRACK-HUB-HOMOLOGACAO.md`, `BRIEFING-AUDIO-SILENCIOSO-N003.md`, `CONTRATO-DISPONIBILIDADE-MIDIA.md`, `CHECKLIST-QA-EDITORIAL.md`, `PLANO-PILOTO-OPERACIONAL.md`, `PENDENCIAS-E-DECISOES.md`, `HANDOFF-N004.md`.

Correções materiais aplicadas:

1. **Disponibilidade de mídia invertida:** v1 ausente; v2–v2.8 presentes. Tabela de versões, comparação, inventário, pendências, plano e handoff alinhados.
2. **Narração:** distinção entre fala e anotação técnica; P-C corrigida de 36 para 35 palavras.
3. **Destinos:** nomenclatura unificada em D-N2-A a D-N2-D; a numeração antiga A–D foi removida.
4. **Decisões:** D-N1 a D-N7 ganharam evidência, dependências, status e critério de decisão.
5. **Identidade:** matriz Elemento × Regra × Material × Divergência × Decisão.
6. **Plano:** ordem das nove etapas alinhada (planejamento antes do roteiro).
7. **README:** "três conclusões" corrigido para seis, com a inversão de mídia incluída.

## D — NS-001

| Versão | Corte | Aprovação | Política clean | Master nesta estação |
| --- | --- | --- | --- | --- |
| v1 | 7 cenas / 47,0 s | **sim** (produção, 24/11) | não (legenda queimada + SRT) | **não** (`missing`) |
| v2–v2.2 | 7 cenas / 47,0 s | não | não | sim (`local-only`) |
| v2.3–v2.6 | 4 cenas / 22,0 s | não | não | sim (`local-only`) |
| v2.7 | 4 cenas / 22,0 s | não | não | sim (`local-only`) |
| **v2.8** | 4 cenas / 22,0 s | não | **sim** | **sim** (`local-only`) |

- Aprovação de 24/11 cobre **apenas** o corte de 7 cenas/47,0 s; não cobre publicação, CTA/destino/bio/UTM nem o corte de 22 s.
- Candidata para revisão: **v2.8 + P-A**, com D-N1/D-N2/D-N3/D-N4 e nova aprovação.
- Nenhuma versão foi declarada master final.
- Detalhe: [NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md).

## E — Narração

| Proposta | Palavras | Fala a 140 ppm | Guardrails | Perfil |
| --- | --- | --- | --- | --- |
| P-A — Operacional direta | 40 | 17,1 s | 0 violações | menor custo, mais próxima do `_final` |
| P-B — Pergunta do gestor | 40 | 17,1 s | 0 violações | abertura interrogativa; C1 apertada |
| P-C — Marca e síntese | 35 | 15,0 s | 0 violações | mais folga; abertura mais abstrata |

Recomendação: **P-A**. A v2.8 original tem "no-show" na fala; o `_final` tem a fala limpa e mantém "No-show" apenas na anotação técnica. O validador audita o arquivo inteiro — falso positivo estrutural registrado como P2-7, sem alterar código. Detalhe: [NS001-NARRACAO-CORRIGIDA.md](NS001-NARRACAO-CORRIGIDA.md).

## F — Identidade

- **Marca Salão** = vitrine comercial; **Meu Salão** = experiência/PWA; **Studio Bella** = salão fictício de demonstração. A coexistência é decisão registrada, não erro.
- **Vídeo:** `frame.md` (27/11) manda fundo `#121620` + amarelo `#F5C107`; a NS-001 v2.7/v2.8 usa `#025C5D`/`#EDFCF7`. Conflito datado, decisão D-N3.
- **Tipografia:** contrato diz "Arial"; composições entregam Arimo (OFL 1.1). Correção técnica, não estética.
- **Feed:** verde-petróleo/menta, monograma MS/tesoura, CTA neutra; não misturar com a paleta de vídeo.
- Matriz completa em [IDENTIDADE-MARCA-SALAO.md](IDENTIDADE-MARCA-SALAO.md) §9.

## G — CTA e destinos

| Rota | 02/12/2026 | Situação |
| --- | --- | --- |
| `/conheca-a-agenda` | **404** | único destino desenhado para a campanha; bloqueado |
| `/` | 200 | "Meu Salão", planos pagos, `no-show`, WhatsApp, SMS, faturamento; reprovada |
| `/para-empresas` | 200 | abre com "Aumente seu faturamento"; aprovável após correções |
| `/salons/studio-bella-demonstracao` | 200 | prova, não destino de gestão |
| `/gestor` | 200 | login; não é destino público |

Nenhum destino aprovado. Recomendação: **D-N2-A** (landing do PR #74) como alvo; **D-N2-C** (sem destino) até existir; **D-N2-D** (raiz) reprovada. Detalhe: [NS001-DESTINOS-MATRIZ.md](NS001-DESTINOS-MATRIZ.md).

## H — Decisões humanas

| ID | Pergunta | Status | Critério para decidida |
| --- | --- | --- | --- |
| D-N1 | Qual objeto é a NS-001? | aberta | versão + duração + SHA-256 registrados |
| D-N2 | Qual destino? | aberta | URL final + teste de aceite aprovados |
| D-N3 | Qual identidade? | aberta | tokens e escopo registrados |
| D-N4 | "Studio Bella" na fala? | aberta | texto final com 0 violações |
| D-N5 | CTA, bio e UTM | aberta | 3 legendas finais + bio conferida |
| D-N6 | Analytics e evento | aberta | ferramenta + evento + teste ponta a ponta |
| D-N7 | Autoriza publicar? | aberta | registro assinado com peça, hash, canal, data, legenda, destino e UTM |

Nenhuma decisão foi marcada como aprovada por esta operação. Detalhe: [DECISOES-HUMANAS-N004.md](DECISOES-HUMANAS-N004.md).

## I — Multitrack Hub

- 4 campanhas com **1 stream AAC silencioso** (`anullsrc`); 10 demais com 0 áudio.
- Reprodução mínima confirmada: `mean_volume = max_volume = -91,0 dB`.
- Recomendação editorial: **opção A** — exportar `-an` quando não houver trilha explícita. Implementação, testes e re-render são da N-003.
- Roteiro de teste sugerido: `camp-shorts-rateios-002`, por ter CTA específico (`/rateios`) e dados voláteis (preço/vagas).
- Nenhum código do renderer foi alterado. Detalhe: [BRIEFING-AUDIO-SILENCIOSO-N003.md](BRIEFING-AUDIO-SILENCIOSO-N003.md) e [MULTITRACK-HUB-HOMOLOGACAO.md](MULTITRACK-HUB-HOMOLOGACAO.md).

## J — Mídias

| Estado | Objetos | Consequência |
| --- | --- | --- |
| `versioned` | nenhum MP4 | 0 arquivos rastreados |
| `local-only` | v2, v2.1, v2.2, v2.3, v2.4, v2.5, v2.6, v2.7, v2.8 | revisáveis nesta estação; não viajam |
| `missing` | v1 | não revisável/publicável aqui |
| `unverified` | campanhas de fábrica (14) | checklists dizem `presentOnDisk: true`, mas 0/14 têm MP4 |

O contrato de quatro estados, com `checkedAt` e integridade, está em [CONTRATO-DISPONIBILIDADE-MIDIA.md](CONTRATO-DISPONIBILIDADE-MIDIA.md). Nenhum checklist histórico foi reescrito.

## K — Campanhas

- **2 campanhas editoriais:** NS-001 (peça produzida, aprovação parcial) e NS-002 (aprovação editorial parcial, sem peça).
- **14 campanhas de fábrica**, 5 tenants, 56 slots, 42 pacotes sociais; nenhuma aprovada.
- Prioridade recomendada: **1)** NS-001 v2.8 + P-A; **2)** Multitrack `camp-shorts-rateios-002`; **3)** NS-002; **4)** demais campanhas de fábrica; **5)** v1 como fallback.
- Detalhe: [INVENTARIO-CAMPANHAS.md](INVENTARIO-CAMPANHAS.md) §8.

## L — QA

Cinco camadas que não se substituem: **técnico, visual, editorial, comercial e autorização de publicação**. Nenhum item se torna aprovado por ausência de erro automático; `ok: true`, CI verde ou PSNR alto não são aprovação editorial. Checklist: [CHECKLIST-QA-EDITORIAL.md](CHECKLIST-QA-EDITORIAL.md).

## M — Homologação

O plano tem nove etapas (briefing, planejamento, roteiro, assets, composição, render, QA, revisão/aprovação, entrega), cada uma com entrada, responsável, arquivos, evidência, critério e bloqueio. O ponto de bifurcação é **D-N1**; sem ele, as etapas 4–8 não têm alvo. Publicar não é condição de conclusão. Detalhe: [PLANO-PILOTO-OPERACIONAL.md](PLANO-PILOTO-OPERACIONAL.md).

## N — Testes executados

| Validação | Resultado |
| --- | --- |
| `git diff --check` | sem erros de whitespace |
| Links relativos do pacote | 0 quebrados (script de verificação) |
| Caminhos absolutos de máquina nos documentos | 0 ocorrências |
| `validate_text_against_guardrails` | v1 SRT 0; v1 narração 1 falso positivo; v2.7/v2.8 original 1 real; `_final` 1 só em anotação; P-A/P-B/P-C 0 |
| `ffprobe` dos masters | v2–v2.8: 1080×1920, 30 fps, 1 vídeo / 0 áudio; v1 ausente |
| Reprodução do áudio silencioso | 1 stream AAC; `mean_volume = max_volume = -91,0 dB` |
| HTTP GET | 7 rotas verificadas em 02/12/2026 |
| Contagens | 5 tenants, 14 campanhas, 56 slots, 42 pacotes sociais; 14/14 `presentOnDisk`, 0/14 MP4, 0 MP4 rastreados |
| PR existente para a head | 0 resultados |
| Estrutura Markdown | títulos e tabelas conferidos; sem cercas de código abertas |

**Não executados, por escopo:** suíte completa de testes, render, gates de release, publicação. Nada foi instalado.

## O — Handoff

1. **Base:** `main` @ `f07c1c9`; o pacote é aditivo e restrito a `docs/homologacao/n004/`.
2. **Conflito esperado:** nenhum, salvo se a N-003 criar o mesmo diretório. Se a N-003 for integrada antes, rebasear esta branch e conferir que o diff continua restrito ao pacote.
3. **Índice central:** `docs/README.md` **não** foi alterado de propósito, para não conflitar com a N-003. Ao integrar, adicionar uma linha em "Homologação e campanhas" apontando para `docs/homologacao/n004/README.md`.
4. **PR:** abrir em Draft com [PR-BODY.md](PR-BODY.md); não empilhar na PR #40 nem na N-003 sem necessidade.
5. **Worktree:** remover ao final com `git worktree remove "<RAIZ>/.workspace/worktrees/n004" --force` e `git worktree prune`, após a integração.
6. **Próxima ação segura:** responder **D-N1** em [DECISOES-HUMANAS-N004.md](DECISOES-HUMANAS-N004.md), **sobre o corte corrigido (v2.9)** — não sobre o master atual, que reprova no guardrail.

## P — Rodada 3: ficha, avaliação e encerramento

A orientação de trabalho do titular (v2.8 prioritária, P-A primeiro, v1 preservada, nada automático) foi registrada como **recomendação pendente**, não como D-N1 aprovada.

A ficha de homologação foi preparada e, no processo, encontrou um bloqueio que as rodadas anteriores não tinham visto: **o texto da imagem nunca era auditado**. O resultado:

| Achado | Severidade | Consequência |
| --- | --- | --- |
| "No-show" em 144 px na cena 2 | P0 | termo vetado, maior texto da peça |
| chips "A pagar" e "Pago" nas cenas 1 e 2 | P0 | UI de pagamento, vetada por `guardrails.json` e pelo `frame.md` |
| "Studio Bella – Demonstração" em tela cheia na cena 3 | P1 | D-N4 só cobria a fala |
| cena 3 fora da área segura, com barra de rolagem | P1 | risco de sobreposição no Reels |
| logo sem alfa, legenda a 22 px do limite, fade final | P2 | acabamento do fechamento |
| P-A com promessa de resultado filtrado em C3 | P2 | fidelidade imagem × fala |
| QA sem auditoria de pixels | P2 | defeito de processo — corrigido com o item T-16 |

Acrescentado como resultado positivo: a **reexecução determinística** foi comprovada (seis cópias da v2.8 com o mesmo SHA-256, incluindo `reexec-clean`), o que abre caminho para resolver P1-4 por re-render em vez de transporte de binário.

Veredito: **v2.8 reprovada como master atual, apta como base para a v2.9**. Detalhe em [NS001-FICHA-HOMOLOGACAO-V28.md](NS001-FICHA-HOMOLOGACAO-V28.md) e [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md).

A N-004 encerra aqui: nenhuma frente nova de desenvolvimento foi aberta.

## Conclusão

O pacote está pronto para decisão humana: existe uma candidata clara (v2.8 + P-A), um fallback documentado (v1, com master a recuperar) e sete decisões objetivas. O que impede a publicação não é falta de material nem de análise — é a ausência de decisão sobre objeto, destino, identidade, narração, CTA, medição e autorização.

Com a rodada 3, acrescenta-se uma conclusão incômoda e útil: **a peça mais aderente à política ainda não passa no próprio guardrail**, por texto que está na imagem e que nenhuma camada de QA lia. A correção é fechada — oito itens, cinco de arte ou composição, um técnico, um de texto e um documental — e não exige refazer a campanha. Enquanto ela não for feita, a v2.8 é base técnica, não peça homologada.

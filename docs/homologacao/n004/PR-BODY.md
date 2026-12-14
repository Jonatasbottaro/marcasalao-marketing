# docs(homologacao): pacote N-004 de prontidão de campanhas

> **Draft.** Não integrar, não publicar, não agendar. A branch é documental e não altera código, motor, CI ou contratos.

## Objetivo

Entregar o pacote de prontidão editorial e operacional da N-004: inventário das campanhas, análise e comparação das versões da NS-001, propostas de narração, diagnóstico de CTA/destino, identidade, decisões humanas, preparação da Multitrack Hub, contrato de disponibilidade de mídia, checklist de QA e plano do primeiro piloto.

## Contexto

- **Base:** `origin/main` @ `f07c1c9`.
- **Branch:** `codex/n004-campaign-readiness`.
- **Escopo:** somente `docs/homologacao/n004/`.
- **Operação paralela:** N-003 (técnica). Esta branch não altera nem depende do código novo para ser lida.
- **Nada foi publicado, aprovado, agendado ou renderizado.**

## O que contém

| Documento | Conteúdo |
| --- | --- |
| `README.md` | índice e estado da rodada |
| `RELATORIO-FINAL-N004.md` | relatório A–O |
| `INVENTARIO-CAMPANHAS.md` | 2 campanhas editoriais + 14 de fábrica; prioridade dos pilotos |
| `NS001-COMPARACAO-FINAL.md` | sete perguntas, inventário de mídia e candidata |
| `NS001-FICHA-HOMOLOGACAO-V28.md` | ficha da candidata: técnica, VIDEO CLEAN, cenas, texto em tela, medições e condições de CTA |
| `NS001-AVALIACAO-EDITORIAL-V28.md` | parecer editorial e visual, oito achados e plano de correção da v2.9 |
| `NS001-ANALISE-EDITORIAL.md` | análise detalhada e mapa v1→v2.8 |
| `NS001-NARRACAO-CORRIGIDA.md` | três propostas validadas, dez dimensões |
| `NS001-CTA-E-DESTINO.md` | CTA, verificação HTTP, alternativas D-N2 |
| `NS001-DESTINOS-MATRIZ.md` | 12 rotas, critérios K1–K8, teste de aceite |
| `IDENTIDADE-MARCA-SALAO.md` | três nomes, sistemas de vídeo/feed, matriz de identidade |
| `DECISOES-HUMANAS-N004.md` | D-N1 a D-N7 com evidência, dependências e critério |
| `MULTITRACK-HUB-HOMOLOGACAO.md` | identidade, 4 campanhas, áudio, roteiro de teste |
| `BRIEFING-AUDIO-SILENCIOSO-N003.md` | defeito AAC, causa, opções, critérios T1–T7 |
| `CONTRATO-DISPONIBILIDADE-MIDIA.md` | `presentOnDisk` → quatro estados com `checkedAt` |
| `CHECKLIST-QA-EDITORIAL.md` | cinco camadas de QA e evidência por camada |
| `PLANO-PILOTO-OPERACIONAL.md` | nove etapas com entrada, evidência e bloqueio |
| `PENDENCIAS-E-DECISOES.md` | P0–P3 e decisões humanas |
| `HANDOFF-N004.md` | integração sem conflito e estado da PR |
| `PR-BODY.md` | este texto |

## NS-001 — achado principal

A verificação de 02/12/2026 corrigiu uma conclusão do pacote anterior: **a v1 (única aprovada) não tem master nesta estação**, enquanto **v2, v2.1, v2.2, v2.3, v2.4, v2.5, v2.6, v2.7 e v2.8 têm** master local com hash recalculado. Nenhum MP4 é rastreado pelo Git.

- v1: 7 cenas/47,0 s, aprovação de produção em 24/11, hash de índice `78017b98…e7816d`, arquivo ausente.
- v2.8: 4 cenas/22,0 s, única aderente a VIDEO CLEAN, hash `8e2406f7…1962fc`, sem aprovação do corte.
- Candidata para revisão: **v2.8 + narração P-A**, sujeita a D-N1/D-N2/D-N3/D-N4 e nova aprovação.

**Rodada 3 — o que mudou:** o titular registrou a v2.8 como candidata prioritária e P-A como primeira narração, **sem aprovação**. A preparação da ficha encontrou um bloqueio anteriormente invisível: **o texto da imagem nunca era auditado**. A cena 2 exibe "No-show" a 144 px (termo vetado, maior texto da peça) e as cenas 1 e 2 exibem chips "A pagar"/"Pago" (UI de pagamento vetada pelo `guardrails.json` e pelo `frame.md`). O master também tem "Studio Bella – Demonstração" em tela cheia na cena 3 e encosta a 16 px nas laterais.

Conclusão: a v2.8 é a base técnica certa (única aderente a VIDEO CLEAN, master íntegro, **reexecução determinística comprovada** — seis cópias com o mesmo SHA-256, incluindo `reexec-clean`), mas **não é homologável como está**. Exige re-corte v2.9 com oito correções fechadas — cinco de arte ou composição, uma técnica, uma de texto e uma documental.

## CTA e destinos

- `/conheca-a-agenda` → **404** (GET; 404 também em HEAD).
- `/` → 200, com "Meu Salão", planos pagos e claims vetados (`no-show`, WhatsApp, SMS, faturamento).
- `/para-empresas` → 200, mas abre com "Aumente seu faturamento".
- Nenhum destino aprovado. Recomendação: D-N2-A (landing do PR #74) como alvo; D-N2-C (sem destino) até existir; D-N2-D (raiz) reprovada.

## Identidade

- Conflito datado: `frame.md` (vídeo escuro/amarelo, 27/11) × decisão 4 da NS-001 (petróleo/menta, 24/11).
- "Arial" declarado × Arimo entregue: correção técnica, não escolha estética.
- Três nomes: Marca Salão (vitrine), Meu Salão (PWA), Studio Bella (demonstração).

## Multitrack Hub

- 4 campanhas com **1 stream AAC silencioso** (`anullsrc`); 10 demais com 0 áudio.
- Reprodução mínima: `mean_volume = max_volume = -91,0 dB`.
- Recomendação editorial: exportar `-an` quando não houver trilha explícita (opção A); implementação e testes são da N-003.

## Checklist de QA

Cinco camadas que não se substituem: técnico, visual, editorial, comercial e autorização de publicação. Nenhum item se torna aprovado por ausência de erro automático.

## Decisões humanas

D-N1 (objeto), D-N2 (destino), D-N3 (identidade), D-N4 (Studio Bella, agora cobrindo fala **e** arte), D-N5 (CTA/bio/UTM), D-N6 (analytics) e D-N7 (publicação). **Todas abertas.** A orientação de 02/12/2026 sobre a v2.8 está registrada como recomendação pendente, não como aprovação; quando D-N1 for confirmada, o hash registrado deve ser o da v2.9. Nenhuma publicação antes de D-N7.

## Testes documentais executados

- `git diff --check` — sem erros de whitespace.
- Links relativos e caminhos absolutos — verificados por script.
- `validate_text_against_guardrails` — v1 SRT 0; v1 narração 1 falso positivo; v2.7/v2.8 original 1 real; `_final` 1 só em anotação; P-A/P-B/P-C 0.
- `ffprobe` + SHA-256 — 9 masters verificados; v1 ausente.
- HTTP GET — 7 rotas verificadas em 02/12/2026.
- Contagens — 5 tenants, 14 campanhas, 56 slots, 42 pacotes sociais, 14/14 `presentOnDisk` sem MP4.

## Riscos e bloqueios

1. **PR:** não há sessão autenticada nesta estação; a PR precisa ser aberta pelo titular (link abaixo).
2. **Mídia:** v1 ausente; v2.7/v2.8 local-only; nenhum MP4 versionado.
3. **Destino:** 404 e claims vetados na raiz.
4. **Narração:** texto original com "no-show".
5. **Texto em tela:** "No-show" a 144 px e UI de pagamento na v2.8 — reprova no guardrail do tenant.
6. **Aprovação:** nenhuma versão de 22 s aprovada.

## Relação com a N-003

A N-004 não altera código. O briefing de áudio e o contrato de mídia são entregas para a N-003 implementar. Nenhum arquivo de `platform/`, `renderers/`, `tools/`, workflows, contratos ou schemas foi tocado.

## Critérios de aceite

- [x] Branch sincronizada com `origin/main` @ `f07c1c9`.
- [x] Documentação consistente e links verificados.
- [ ] PR Draft criada — **bloqueada por autenticação**; corpo pronto.
- [x] Comparação das versões NS-001.
- [x] Ficha de homologação da candidata, com hash, duração, resolução e política VIDEO CLEAN.
- [x] Avaliação editorial e visual da v2.8, com achados e plano da v2.9.
- [x] Condições de liberação de CTA e destino documentadas.
- [x] Checklist de QA com auditoria de texto em tela (T-16).
- [x] Alternativas de narração validadas.
- [x] Destinos avaliados.
- [x] Decisões humanas consolidadas.
- [x] Identidade documentada.
- [x] Multitrack com plano de homologação.
- [x] Disponibilidade de mídia diferenciada.
- [x] Campanhas inventariadas.
- [x] Checklist editorial validado.
- [x] Plano de homologação completo.
- [x] Nenhum código funcional alterado.
- [x] Nenhum trabalho da N-003 sobrescrito.
- [x] Nenhuma campanha publicada.

## Como abrir

https://github.com/Jonatasbottaro/marcasalao-marketing/compare/main...codex/n004-campaign-readiness?expand=1

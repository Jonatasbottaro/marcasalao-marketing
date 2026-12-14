# Inventário de campanhas — N-004

- **Data:** 02/12/2026
- **Base de leitura:** `origin/main` @ `f07c1c9` (pilha HyperFrames integrada)
- **Branch desta operação:** `codex/n004-campaign-readiness` (worktree `<RAIZ>/.workspace/worktrees/n004`)
- **Natureza:** inventário editorial. Nenhuma campanha foi aprovada, publicada, agendada ou alterada por este documento.
- **Regra aplicada:** vídeo renderizado, manifesto `ok: true` ou CI verde **não** são aprovação editorial (AGENTS.md; `docs/governanca/DOCUMENTACAO.md` §3).

## 1. Duas camadas de campanha que não se confundem

| Camada | O que é | Onde vive | Estado de aprovação |
| --- | --- | --- | --- |
| **Editorial** | Peças com briefing, hook, roteiro e narrativa próprios | `00-briefings/campanhas/`, `02-hooks/campanhas/`, `03-roteiros/campanhas/`, `02-reels-shorts/ns-001-…` | NS-001: aprovação de produção em 24/11/2026, **sem** publicação. NS-002: aprovação editorial **parcial** em 16/11/2026 |
| **Fábrica multi-tenant** | Campanhas geradas por contrato JSON, 6 cenas/30 s (5 cenas no preset `shorts-completo`) | `tenants/<id>/campaigns/`, `02-reels-shorts/deliveries/`, `04-legendas/pacotes-publicacao/` | **Nenhuma** aprovada; 56 slots com `statusEditorial: aguardando_aprovacao_titular` |

As duas camadas compartilham o nome "NS-001" e isso é uma armadilha real de rastreabilidade — ver §4.

## 2. Camada editorial

| Campanha | Material existente | Versão | Estado | Pendências |
| --- | --- | --- | --- | --- |
| **NS-001** — Organização e visibilidade da agenda | Briefing v0.3 (28 KB); hooks H01–H15; roteiro-001 (7 cenas, 47,0 s); storyboard com tempos; matriz de veracidade (A1–A22); auditoria de identidade; matriz CTA/destino/UTM; 8 versões de peça (v1 → v2.8); legenda-rascunho; registro de aprovação; índice de entrega por versão | v2.8 é a mais recente; os masters de v2 a v2.8 estão presentes nesta estação; a v1 (aprovada) não tem master local | Aprovação **de produção** em 24/11 (7 cenas/47,0 s, opção A de identidade, canais IG/FB/YT). Publicação **não** autorizada. v2.3–v2.8 mudaram o corte para 4 cenas/22,0 s e **não** têm aprovação | Master a definir; CTA/destino/bio/UTM (decisão 7); identidade opção A × `frame.md`; claims do destino; v1 sem mídia local |
| **NS-002** — Jornada pública da cliente | Briefing (30 KB); hooks; roteiro-001; stories-001; variação H02 | rascunho | Aprovação editorial **parcial** (16/11) para avançar hooks e roteiro; capturas, gravação e publicação bloqueadas | Capturas com fixture; decisão de destino; nenhuma peça produzida |

Fonte: [briefing NS-001](../../../00-briefings/campanhas/NS-001/briefing.md), [registro de aprovação](../../../00-briefings/campanhas/NS-001/REGISTRO-APROVACAO-2026-11-24.md), [briefing NS-002](../../../00-briefings/campanhas/NS-002/briefing.md).

## 3. Camada de fábrica — 5 tenants, 14 campanhas

Todas têm contrato JSON validado, manifesto de entrega versionado, SRT e narração TXT versionados, storyboard PNG e pacote social por rede. **Nenhum MP4 está versionado** (política do repositório); a mídia existe apenas em `.workspace/archives/` da estação que renderizou — e, para as campanhas de fábrica, o diretório está vazio nesta estação.

| Tenant | Campanhas | Preset | Cenas / duração | Entrega versionada | Aprovação | Pendência principal |
| --- | --- | --- | --- | --- | --- | --- |
| `marca-salao` | `camp-saas-demo-marca-salao-001` | `saas-demo` | 6 / 30,0 s | manifesto + SRT + narração + PNG | nenhuma | concorre com a NS-001 editorial pelo mesmo nome de tema |
| `marca-salao` | `camp-saas-demo-ns001-agenda-001` | `saas-demo` | 6 / 30,0 s | idem | nenhuma | é a "outra NS-001"; hook H15, mas roteiro de 6 cenas |
| `multitrack-hub` | `camp-shorts-completo-multitrack-001` | `shorts-completo` | 5 / 30,0 s | idem | nenhuma | faixa AAC silenciosa (ver doc próprio) |
| `multitrack-hub` | `camp-multitrack-hub-002` | `shorts-completo` | 5 / 30,0 s | idem | nenhuma | idem |
| `multitrack-hub` | `camp-shorts-rateios-002` | `shorts-completo` | 5 / 30,0 s | idem | nenhuma | idem; preço "a partir de R$ 24,90" e "vagas restantes" envelhecem |
| `multitrack-hub` | `camp-shorts-stems-workflow-003` | `shorts-completo` | 5 / 30,0 s | idem | nenhuma | idem |
| `meu-salao` | `camp-saas-demo-meu-salao-001`, `camp-saas-demo-meu-salao-002`, `camp-meu-salao-002` | `saas-demo` | 6 / 30,0 s | idem | nenhuma | tenant de PWA; não é campanha comercial do Marca Salão |
| `estudio-flow` | `camp-saas-demo-estudio-flow-001`, `-002` | `saas-demo` | 6 / 30,0 s | idem | nenhuma | tenant de demonstração |
| `clinica-vital` | `camp-clinica-vital-002`, `camp-saas-demo-clinica-vital-001`, `-002` | `saas-demo` | 6 / 30,0 s | idem | nenhuma | nicho regulado: `routeRules`/`forbiddenClaims` |

Contagens conferidas no código e no acervo: 5 tenants, 14 campanhas, 56 slots em 7 semanas, 42 na Onda 1 e 14 na Onda 2. Calendário: [calendario-editorial.json](../../../04-legendas/calendario-editorial.json).

### 3.1 O que existe de material por campanha de fábrica

| Item | Existe? | Onde |
| --- | --- | --- |
| Contrato editorial (cenas, headline, caption, narração) | sim | `tenants/<tenant>/campaigns/<slug>.json` |
| Briefing editorial próprio | **não** — a fábrica usa fixture + preset | `tenants/<tenant>/fixtures/` |
| Master MP4 | **não versionado**; ausente nesta estação | `.workspace/archives/<slug>/` (vazio aqui) |
| SRT | sim (fluxo legado `requireSrt: true`) | `02-reels-shorts/deliveries/<tenant>/<slug>/` |
| Narração TXT | sim | idem |
| Storyboard PNG | sim | idem |
| Derivados 1:1 / 16:9 | manifesto sim; mídia não | `02-reels-shorts/deliveries/<tenant>/<slug>/derivatives.json` |
| Pacote social por rede | sim (markdown) | `04-legendas/pacotes-publicacao/<tenant>/<slug>/` |
| Aprovação registrada | **não** | — |

**Achado de integridade:** os `checklist-publicacao.json` gerados declaram `presentOnDisk: true` e `sha256_disk_ok: true` para MP4s que não existem nesta estação. O artefato é um retrato do momento da geração, não do disco atual; não deve ser lido como prova de presença. Exemplo: `04-legendas/pacotes-publicacao/marca-salao/camp-saas-demo-ns001-agenda-001/checklist-publicacao.json`.

## 4. Três objetos chamados "NS-001"

| Objeto | Geometria | Onde | Aprovação |
| --- | --- | --- | --- |
| NS-001 editorial, corte aprovado (v1) | 7 cenas, 47,0 s | `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v1/` (índice) + `.workspace/worktrees/ns001-resultado02/.workspace/tmp/ns001-resultado02/entrega-v1/` (caminho histórico, **ausente**) | produção aprovada em 24/11; publicação não |
| NS-001 editorial, corte novo (v2.3–v2.8) | 4 cenas, 22,0 s | `editorial-v23/` … `editorial-v28/` | **sem** aprovação do corte |
| NS-001 de fábrica | 6 cenas, 30,0 s | `tenants/marca-salao/campaigns/camp-saas-demo-ns001-agenda-001.json` | nenhuma |

Publicar "a NS-001" sem dizer qual é o objeto e qual é o hash do master é erro de rastreabilidade, não detalhe de nomenclatura. A decisão do objeto é humana e está em [PENDENCIAS-E-DECISOES.md](PENDENCIAS-E-DECISOES.md).

## 5. Aprovações registradas no repositório

| Data | Campanha | Escopo real | O que **não** inclui |
| --- | --- | --- | --- |
| 24/11/2026 | NS-001 | briefing v0.3, hook H15 revisado, roteiro de 7 cenas/47,0 s com dois ajustes, identidade opção A, canais IG Reels/FB Reels/YT Shorts, textos de tela e narração, produção da peça de revisão | CTA/destino/bio/UTM (decisão 7), publicação, agendamento, rascunho externo, nome público oficial |
| 16/11/2026 | NS-002 | avanço para hooks e roteiro | capturas, gravação, publicação |
| — | Fábrica (14) | nenhuma | tudo |

Nenhuma aprovação cobre v2.3–v2.8: o registro de 24/11 descreve explicitamente 7 cenas e 47,0 s.

## 6. Estado operacional dos pacotes e do calendário

- 56 slots, todos `aguardando_aprovacao_titular`; `autoPublish: false` no calendário e nos pacotes.
- `04-legendas/pacotes-publicacao/` tem 5 tenants e **42 arquivos markdown** (14 campanhas × 3 redes), todos rascunho.
- `docs/checklist-decisoes-titular.md` registra **3 decisões abertas** (D1 identidade externa, D2 analytics, D3 checklist final); qualquer uma aberta bloqueia a publicação manual.
- A matriz UTM consolidada está em `aguardando_aprovacao_titular`; não há evento de conversão configurado.

## 7. Conclusão do inventário

1. Existe material editorial e técnico suficiente para homologar **uma** campanha sem produzir nada novo — desde que o objeto seja escolhido.
2. A campanha mais próxima da homologação é a **NS-001**, e apenas na versão cujo master exista e cuja aprovação cubra o corte.
3. Nenhuma campanha da fábrica tem briefing editorial próprio nem aprovação; elas servem como prova de escala multimarca, não como peça pronta para publicar.
4. O que falta não é produção: é **decisão de objeto, destino, identidade e autorização**.

## 8. Ordem recomendada para os primeiros pilotos

Critérios: material disponível, maturidade editorial, risco, facilidade de homologação, utilidade para testar a plataforma e dependência de decisão humana.

| Ordem | Piloto | Por que nesta posição | Pré-requisitos | Risco principal |
| --- | --- | --- | --- | --- |
| **1** | **NS-001 v2.8 + narração P-A** (Marca Salão) | única peça com briefing, roteiro, fontes, master presente e política clean; exercita o fluxo editorial completo | D-N1, D-N3, D-N4, D-N2 e nova aprovação do corte | ausência de aprovação do corte de 22 s |
| **2** | **Multitrack Hub `camp-shorts-rateios-002`** | testa multimarca, política de áudio distinta e CTA específico de `/rateios` | correção do áudio (N-003), conferência de preço/vagas, aprovação editorial | faixa AAC silenciosa e dados voláteis |
| **3** | **NS-002 — Jornada pública da cliente** | aprovação editorial parcial já existe; completaria a segunda campanha editorial | produzir peça, capturas e decidir destino | nenhuma peça produzida; capturas bloqueadas |
| **4** | **Demais campanhas de fábrica** (11 restantes) | prova de escala; menor maturidade editorial | briefing próprio, aprovação, mídia e QA | volume sem prioridade e `presentOnDisk` enganoso |
| **5** | **v1 (fallback)** | só se houver urgência e o titular aceitar o legado | recuperar o master; aceite escrito de legenda queimada + SRT | master ausente e política antiga |

A ordem não autoriza publicação: cada piloto continua dependendo de D-N7 e do checklist de QA.

# Pendências e decisões — N-004

- **Data:** 02/12/2026 · **Revisão 2 (fechamento):** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Critério de severidade:** P0 bloqueia homologação/publicação; P1 é necessário para a primeira campanha; P2 é melhoria relevante; P3 é evolução futura.
- **Regra:** item técnico de motor, gate ou CI pertence à **N-003** e aqui aparece apenas como dependência. Não há duplicação de escopo.

## 1. P0 — bloqueia publicação ou homologação essencial

| # | Pendência | Evidência | Arquivo | Impacto | Solução sugerida | Depende da N-003? | Decisão humana? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0-1 | "NS-001" designa três peças diferentes (7 cenas/47 s, 4 cenas/22 s, 6 cenas/30 s) | mapa de versões; contrato da fábrica | `NS001-ANALISE-EDITORIAL.md` §4–§5 | nenhuma aprovação se refere a um objeto único | escolher objeto e registrar hash | não | **sim** (D-N1) |
| P0-2 | Destino da campanha não existe em produção | `HEAD /conheca-a-agenda` → 404 em 02/12 | `NS001-CTA-E-DESTINO.md` §2 | CTA leva a erro; publicação inviável | decidir D-N2-A/B/C/D | não | **sim** (D-N2) |
| P0-3 | Raiz do site contradiz a campanha: "Meu Salão", planos pagos, claims vetados | leitura pública em 02/12; teste de 24/11 reprovado | `NS001-CTA-E-DESTINO.md` §3 | tráfego pago para página incoerente | landing própria (D-N2-A) ou sem destino (D-N2-C) | não | **sim** |
| P0-4 | A v1 aprovada não tem master nesta estação; os masters de v2.7/v2.8 existem, mas são `local-only` | índice da v1 aponta para worktree `ns001-resultado02`, inexistente; hashes de v2.7/v2.8 recalculados | [`NS001-COMPARACAO-FINAL.md`](NS001-COMPARACAO-FINAL.md) §2 | não há mídia da peça aprovada; a candidata aderente à política está presente, mas não viaja entre estações | recuperar o master da v1; transportar a v2.8 para armazenamento versionado ou re-render determinístico | **sim** para publicar fora desta estação | **sim** (D-N1) |
| P0-5 | Narração original da v2.8 viola guardrail ("no-show") e cita "Studio Bella"; o `_final` tem a fala limpa, mas mantém "No-show" em anotação técnica | `validate_text_against_guardrails` em 02/12/2026: 1 violação na v2.8 original; 1 no `_final`, só na nota | [`NS001-NARRACAO-CORRIGIDA.md`](NS001-NARRACAO-CORRIGIDA.md) §1 | impede aprovação editorial da v2.8 | adotar o texto do `_final` ou a proposta P-A; remover a anotação técnica | não | **sim** (D-N4) |
| P0-6 | CTA/destino/bio/UTM sem decisão (decisão 7 do pacote de 24/11) | registro de aprovação, decisão 7 "PENDENTE" | `00-briefings/campanhas/NS-001/REGISTRO-APROVACAO-2026-11-24.md` | publicação bloqueada | decidir por canal e registrar URL | não | **sim** (D-N5) |
| P0-7 | Aprovação de 24/11 cobre 7 cenas/47 s; v2.3–v2.8 não têm aprovação | registro de aprovação, decisão 3 | `NS001-ANALISE-EDITORIAL.md` §5 | "aprovado" não se aplica ao corte novo | nova aprovação para o corte de 22 s, se for o escolhido | não | **sim** |

## 2. P1 — necessário para a primeira campanha operacional

| # | Pendência | Evidência | Arquivo | Impacto | Solução sugerida | Depende da N-003? | Decisão humana? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P1-1 | Conflito de identidade: NS-001 usa paleta de feed contra o `frame.md` | `#025C5D`/`#EDFCF7` no manifesto × `frame.md` | `IDENTIDADE-MARCA-SALAO.md` §4 | peça aprovada e norma vigente divergem | escolher exceção (A), migração (B) ou revisão do frame (C) | não | **sim** (D-N3) |
| P1-2 | Nenhum responsável editorial nomeado | briefing §1: "pendente de definição" | `00-briefings/campanhas/NS-001/briefing.md` | ninguém assina QA nem responde por prazo | nomear responsável | não | **sim** |
| P1-3 | Briefing ainda diz "em validação" apesar da aprovação de 24/11 | briefing §1 × registro de aprovação | idem | leitor novo conclui que não há aprovação | adendo datado com o status real | não | **sim** (aprovar o adendo) |
| P1-4 | Mídia não versionada e não portátil | 0 MP4 rastreados; v2.7/v2.8 em `.workspace/tmp`; v1 `missing` | `INVENTARIO-CAMPANHAS.md` §3.1; `CONTRATO-DISPONIBILIDADE-MIDIA.md` §10 | outra estação não reproduz a peça; a v1 não pode ser revisada | definir transporte ou re-render determinístico; aplicar o contrato de estados | **sim** (política de mídia) | **sim** |
| P1-5 | Link da bio `@marcasalao` não confirmado | AGENTS.md e D3 | `docs/checklist-decisoes-titular.md` D3 | "link na bio" não pode ser prometido | conferir no perfil na data | não | **sim** |
| P1-6 | Legendas por rede são rascunho | `ADAPTACAO-CANAIS-E-UTM.md` §1 | idem | não há texto final para publicar | aprovar 3 legendas finais | não | **sim** |
| P1-7 | Claims do destino sem fonte | site ao vivo; teste de 24/11 | `NS001-CTA-E-DESTINO.md` §3 | risco comercial e reputacional | remover ou lastrear no destino | não | **sim** |

## 3. P2 — melhoria relevante

| # | Pendência | Evidência | Arquivo | Impacto | Solução sugerida | Depende da N-003? | Decisão humana? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P2-1 | Faixa AAC silenciosa nas 4 campanhas Multitrack | `factory-report.json`: `audioStreams: 1`, `aac`; `anullsrc` no runner; clipe de 1 s medido em `-91,0 dB` | [`BRIEFING-AUDIO-SILENCIOSO-N003.md`](BRIEFING-AUDIO-SILENCIOSO-N003.md) | metadado enganoso; QA confunde silêncio com áudio | exportar `-an` sem trilha explícita (opção A), com critérios T1–T7 | **sim** | **sim** (aprovar política) |
| P2-2 | `presentOnDisk: true` e `sha256_disk_ok: true` em 14/14 checklists, com 0/14 MP4 no disco | cruzamento checklist × disco em 02/12/2026; sem `generatedAt` | [`CONTRATO-DISPONIBILIDADE-MIDIA.md`](CONTRATO-DISPONIBILIDADE-MIDIA.md) | pacote parece completo e íntegro quando não está | contrato de 4 estados (`versioned`/`local-only`/`missing`/`unverified`) com `checkedAt` | **sim** (gerador) | não |
| P2-3 | Fluxo legado exige SRT onde a política não exige | `requireSrt: true` nos checklists; 14 manifestos com `srt` | `frame.md` (divergência registrada) | peças novas saem com SRT desnecessário | decidir se o preset legado muda ou se convive | **sim** | **sim** |
| P2-4 | Documentação desatualizada em pontos operacionais | D3 fala em 30,0 s; `release_audit 7/7` (hoje 8 domínios); calendário default 4 semanas | `docs/checklist-decisoes-titular.md`, `docs/rastreio-utm.md` | confunde quem executa | corrigir na consolidação documental | não | não |
| P2-5 | Preço e vagas da Multitrack envelhecem | "a partir de R$ 24,90", "vagas restantes" | `tenants/multitrack-hub/campaigns/camp-shorts-rateios-002.json` | peça desatualizada em pouco tempo | remover número volátil ou versionar com data | não | **sim** |
| P2-6 | 56 slots sem aprovação e sem plano de onda | calendário 7 semanas | `04-legendas/calendario-editorial.json` | volume de trabalho sem prioridade | aprovar Onda 1 antes da Onda 2 | não | **sim** |
| P2-7 | Validador de guardrails audita o roteiro inteiro, inclusive anotações técnicas | `_final` da v2.8: 0 violações na fala, 1 no arquivo ("No-show" entre parênteses) | [`NS001-NARRACAO-CORRIGIDA.md`](NS001-NARRACAO-CORRIGIDA.md) §1 | roteiro correto reprovado por nota de rodapé; falso positivo estrutural | separar bloco falado de metadados na validação, ou ignorar linhas de anotação | **sim** (validador) | não |

## 4. P3 — evolução futura

| # | Pendência | Evidência | Solução | Dono |
| --- | --- | --- | --- | --- |
| P3-1 | "Arial" no contrato × Arimo entregue | inventário N-001 (A-07) | padronizar nome da família e licença | titular + N-003 |
| P3-2 | `run_tests --render` sem `REQUIRE_RENDER` pode aprovar por omissão | auditoria N-003 CP-07 §2 | definir a variável e reexecutar o tier | N-003 |
| P3-3 | `failureCode: null` em exceção do `produce_video` | CP-07 §7 | mapear exceção → código estável | N-003 |
| P3-4 | 19 arquivos versionados em `.workspace/devlogs/` | CP-08 §2.3 | mover ou destrackear (ação destrutiva: exige autorização) | titular |
| P3-5 | 8 mídias órfãs e 84 avisos | auditoria N-001 (A-06) | decisão preservar/transferir/vincular | titular |
| P3-6 | Actions por tag mutável (21 chamadas) | CP-08 §2.1 | pinagem por SHA | titular + N-003 |
| P3-7 | H.264 sintético bloqueado | HF-005.9 | investigar depois da v1 | N-003 |

## 5. Decisões humanas necessárias

> Versão expandida, com alternativas, consequências e recomendação para cada decisão: [`DECISOES-HUMANAS-N004.md`](DECISOES-HUMANAS-N004.md). A tabela abaixo é o resumo; os identificadores são os mesmos.

| ID | Pergunta | Opções | Bloqueia |
| --- | --- | --- | --- |
| **D-N1** | Qual objeto é a NS-001? | v1 (47 s, aprovada, legado) · v2.8 (22 s, clean, sem aprovação) · arquivar e homologar outra | etapas 3–8 do piloto |
| **D-N2** | Qual destino? | D-N2-A landing do PR #74 · D-N2-B `/para-empresas` · D-N2-C sem destino · D-N2-D raiz (reprovada) | publicação e mensuração |
| **D-N3** | Identidade da NS-001 | A exceção petróleo/menta · B migrar para `frame.md` · C revisar o `frame.md` | render final |
| **D-N4** | "Studio Bella" na comunicação? | remover · manter como demonstração declarada | narração |
| **D-N5** | CTA por canal + link da bio | confirmar bio · URL completa no Facebook · descrição no YouTube | legenda final |
| **D-N6** | Analytics e evento de conversão (D2 já existente) | GA4 · Plausible · Umami + evento | mensuração |
| **D-N7** | Autorizar publicação? | sim/não, por canal e data | publicação (sempre manual) |

As decisões D1, D2 e D3 de `docs/checklist-decisoes-titular.md` continuam abertas e se sobrepõem a D-N3, D-N6 e D-N5. **Não criar decisão paralela**: usar o checklist canônico e registrar lá o resultado.

## 6. O que **não** está nesta lista

- Correções de motor, CI, `run_tests`, `release_audit`, contrato e schema: são da N-003 e foram apenas referenciadas.
- Correção de mídia órfã, exclusão de arquivo ou mudança de `.gitignore`: exigem autorização específica e não foram propostas como ação.
- Publicação, agendamento, rascunho externo e anúncio: fora do escopo desta operação.

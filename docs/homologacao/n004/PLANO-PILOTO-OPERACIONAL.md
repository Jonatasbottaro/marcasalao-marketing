# Plano do piloto operacional — primeira homologação ponta a ponta

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Objetivo:** permitir que o titular homologue **uma** campanha completa, reutilizando o que já existe, sem criar campanha nova.
- **Campanha escolhida:** NS-001 (Marca Salão) — é a única com briefing aprovado, roteiro aprovado, peça produzida e registro formal.
- **Natureza:** plano. Nenhuma etapa foi executada por esta operação.

## 1. Princípios

1. **Reutilizar antes de produzir.** Há peça, narração, SRT, manifesto, pacote e registro. O que falta é decisão, não criação.
2. **Uma campanha, um master, um hash.** Sem isso, "aprovado" não se refere a nada.
3. **Cada etapa tem evidência própria.** Etapa sem evidência é etapa não concluída.
4. **Nada publica.** `autoPublish: false` permanece; publicação é manual e posterior.
5. **Dependência explícita da N-003.** O que for motor, gate ou CI é da N-003; este plano não altera código.

## 2. Etapas

### Etapa 1 — Briefing

| Campo | Conteúdo |
| --- | --- |
| Entrada | briefing v0.3 + registro de aprovação de 24/11 |
| Arquivos | `00-briefings/campanhas/NS-001/briefing.md`, `REGISTRO-APROVACAO-2026-11-24.md` |
| Critério de aceite | objetivo, público, dor, promessa permitida e proibições explícitos; aprovação datada |
| Responsável | titular (aprovação); operador editorial (conferência) |
| Evidência | registro datado com escopo |
| Bloqueio | briefing ainda diz "em validação"; o registro de 24/11 é o que sustenta a aprovação — reconciliar o status no arquivo |

### Etapa 2 — Planejamento de produção

| Campo | Conteúdo |
| --- | --- |
| Entrada | decisão do objeto + política de identidade (opção A × `frame.md`) |
| Arquivos | `IDENTIDADE-MARCA-SALAO.md`, `NS001-COMPARACAO-FINAL.md`, `NS001-ANALISE-EDITORIAL.md` |
| Critério de aceite | versão-alvo, duração, paleta, tipografia e política de legendas registradas |
| Responsável | titular |
| Evidência | registro de decisão com data |
| Bloqueio | D-N1 (objeto) e D-N3 (paleta) não resolvidas |

### Etapa 3 — Roteiro e hook

| Campo | Conteúdo |
| --- | --- |
| Entrada | hooks H01–H15; roteiro-001; storyboard com tempos; texto `_final` ou proposta P-A |
| Arquivos | `02-hooks/campanhas/NS-001/hooks.md`, `03-roteiros/campanhas/NS-001/roteiro-001.md`, `storyboard-001.md`, `04-legendas/ns001_roteiro_001_v28_studio_bella_narracao_final.txt` |
| Critério de aceite | 7 cenas/47,0 s (v1) ou 4 cenas/22,0 s (v2.3+) declaradas; cada frase mapeada a A1–A10; nenhuma frase em A12–A21; 0 violações no texto falado |
| Responsável | operador editorial |
| Evidência | matriz de veracidade aplicada, frase a frase + validador de guardrails |
| Bloqueio | **decisão do objeto** (D-N1) |

### Etapa 4 — Assets

| Campo | Conteúdo |
| --- | --- |
| Entrada | fontes versionadas da v2.7 (`editorial-v27/fontes/`: captura real, duas artes aprovadas, snapshot) **ou** mídia da v1, se recuperada |
| Arquivos | `editorial-v27/fontes/*`, `04-legendas/*` |
| Critério de aceite | cada asset com origem, licença e SHA-256; recortes aprovados; nenhuma captura completa bloqueada |
| Responsável | operador editorial |
| Evidência | `asset-manifest` + proveniência |
| Bloqueio | masters de v2.7/v2.8 em `.workspace/tmp` são local-only; a v1 está ausente; nenhum MP4 é versionado |

### Etapa 5 — Composição

| Campo | Conteúdo |
| --- | --- |
| Entrada | manifesto editorial (`campanha-v28.editorial.json`) + fontes |
| Arquivos | `editorial-v28/campanha-v28.editorial.json`, `tools/editorial_compose.py` |
| Critério de aceite | 4 cenas, 22,0 s, sem banda de legenda, áreas seguras, textos gráficos preservados |
| Responsável | técnico (N-003) — execução; operador editorial — conferência |
| Evidência | `composition-report.json` + frames |
| Bloqueio | exige render; não executar em paralelo com a suíte pesada da N-003 |

### Etapa 6 — Render

| Campo | Conteúdo |
| --- | --- |
| Entrada | VideoRequest da versão-alvo + mídia composta; `--clean` |
| Arquivos | `editorial-v28/pedido-editorial-v28.video-request.json`, `tools/produce_video.py` |
| Critério de aceite | 3 perfis, 1080×1920@30, 22,0 s, 0 streams de áudio, `captionsMode: clean`, hash registrado |
| Responsável | técnico (N-003) |
| Evidência | `delivery-manifest.json` + `ffprobe` + SHA-256 |
| Bloqueio | o master de referência existe com `8e2406f7…1962fc`; re-render só é necessário se o texto falado mudar. Divergência de hash bloqueia a identificação do master |

### Etapa 7 — QA

| Campo | Conteúdo |
| --- | --- |
| Entrada | MP4 + checklist |
| Arquivos | `CHECKLIST-QA-EDITORIAL.md` |
| Critério de aceite | técnico completo; visual e editorial assinados por pessoa; 0 violações de guardrail |
| Responsável | QA humano (visual/editorial); ferramenta (técnico) |
| Evidência | checklist preenchido + `ffprobe` + capturas |
| Bloqueio | narração original da v2.8 tem "no-show" e cita "Studio Bella"; usar o `_final` ou a proposta P-A e remover a anotação técnica |

### Etapa 8 — Revisão e aprovação

| Campo | Conteúdo |
| --- | --- |
| Entrada | peça + checklist + destino testado |
| Arquivos | `NS001-CTA-E-DESTINO.md`; `05-review-portal/` ou `approval_cli.py` |
| Critério de aceite | decisão `aprovado` registrada para a versão exata; destino 200 e coerente; CTA/destino/UTM decididos |
| Responsável | titular |
| Evidência | registro em `aprovacoes-titular.json` e/ou documento datado |
| Bloqueio | destino `/conheca-a-agenda` 404; raiz divergente; 3 decisões abertas |

### Etapa 9 — Entrega e handoff

| Campo | Conteúdo |
| --- | --- |
| Entrada | peça aprovada + legendas por rede |
| Arquivos | `04-legendas/pacotes-publicacao/marca-salao/…`, `factory_cli handoff` |
| Critério de aceite | ficha `POSTAGEM-MANUAL.md`, `copy-pronta.txt`, manifesto com `autoPublish: false`, ZIP verificado |
| Responsável | operador editorial |
| Evidência | `handoff-manifest.json` + `delivery_verify` |
| Bloqueio | `handoff --all-approved` devolve `NENHUMA_CAMPANHA_APROVADA_PELO_TITULAR` enquanto não houver aprovação |

## 3. Decisão que destrava o plano

O plano tem **um** ponto de bifurcação: qual peça é a NS-001.

| Caminho | Peça | O que já existe | O que falta |
| --- | --- | --- | --- |
| **P1 — corte aprovado** | v1, 7 cenas/47,0 s | aprovação de produção, SRT, narração | **recuperar o master** (ausente nesta estação); aceitar legado (legendas queimadas + SRT); destino |
| **P2 — política vigente** | v2.8, 4 cenas/22,0 s | manifesto, fontes, relatório técnico, **master presente**, narração | adotar o texto `_final`/P-A; nova aprovação; destino. Re-render só se o texto falado for regravado |

Sem essa escolha, as etapas 4 a 8 não têm alvo.

## 4. Mapa de reutilização

| Insumo | Reutilizável como está? | Observação |
| --- | --- | --- |
| Briefing e hook | sim | reconciliar status "em validação" |
| Roteiro 7 cenas | sim, para P1 | não serve para P2 |
| Manifesto v2.8 | sim, para P2 | fonte da composição |
| Captura real + 2 artes aprovadas | sim | versionadas em `editorial-v27/fontes/` |
| Narração v1 | sim | 0 violações no texto falado; 1 falso positivo ("lembrete") na linha de checklist |
| Narração v2.8 | **parcial** | o texto original tem "no-show" e "Studio Bella"; o `_final` tem a fala limpa, mas mantém "No-show" na anotação; P-A está pronta |
| SRT v1 | sim, se P1 | SRT não é padrão no modo clean |
| Pacote social | parcial | falta decisão de destino/UTM |
| Portal de revisão | sim | ferramenta pronta |

## 5. Critérios de abortar ou pausar

- Divergência de hash entre o render e o manifesto sem explicação.
- Qualquer violação de guardrail no texto final.
- Destino respondendo erro ou conteúdo incompatível no dia da revisão.
- Identidade em conflito não resolvido (I-2).
- Tentativa de publicar antes da autorização específica.

## 6. Definição de concluído

O piloto está concluído quando existir, para uma peça identificada por hash:

1. aprovação editorial registrada;
2. QA técnico, visual e editorial assinados;
3. destino e CTA decididos e testados;
4. pacote de entrega com `autoPublish: false` e ZIP verificado;
5. **ou** decisão explícita de não publicar, registrada com motivo.

Publicar não é condição de conclusão deste plano.

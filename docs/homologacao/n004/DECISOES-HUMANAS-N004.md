# Pacote de decisões humanas — D-N1 a D-N7

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Para quem:** titular do projeto.
- **O que é:** sete decisões que nenhuma automação pode tomar, cada uma com alternativas, consequência e recomendação.
- **O que não é:** autorização de publicação. Decidir D-N1 a D-N6 não publica nada; só D-N7 publica, e apenas a peça que D-N1 identificar.

## Regras deste pacote

1. **Os identificadores D-N1 a D-N7 são os canônicos desta operação.** Não criar decisões paralelas com o mesmo assunto.
2. **As decisões D1, D2 e D3 de [`docs/checklist-decisoes-titular.md`](../../checklist-decisoes-titular.md) continuam válidas e abertas.** D-N3, D-N6 e D-N5 se apoiam nelas e não as substituem — o registro oficial continua sendo aquele checklist.
3. **Sem decisão, o padrão é não publicar.** A ausência de resposta não vira autorização.
4. Toda decisão deve ser registrada com data, opção escolhida e, quando envolver peça, o **hash do arquivo** a que se refere.

## Visão geral

| ID | Pergunta | Opções | Recomendação | Bloqueia |
| --- | --- | --- | --- | --- |
| **D-N1** | Qual peça é a NS-001? | v1 47 s · v2.8 22 s · arquivar | **v2.8** como base, após correções (v2.9) | tudo |
| **D-N2** | Qual o destino do CTA? | D-N2-A landing · D-N2-B `/para-empresas` · D-N2-C sem destino · D-N2-D raiz (reprovada) | **D-N2-A**; **D-N2-C** até A existir | publicação |
| **D-N3** | Qual identidade a peça usa? | A exceção · B migrar · C revisar `frame.md` | **B** para peças novas; **A** só para esta | render final |
| **D-N4** | "Studio Bella" aparece na comunicação? | remover · manter declarado | **remover** da fala **e da arte** | narração |
| **D-N5** | CTA, bio e UTM | por canal | **D-N2-C sem link/bio; D-N2-A com bio confirmada** | legenda final |
| **D-N6** | Analytics e evento | GA4 · Plausible · Umami | **decidir D2 antes de publicar** | mensuração |
| **D-N7** | Autoriza publicar? | sim/não, por canal e data | **não antes de D-N1..D-N6** | publicação |

## Quadro de evidências e critérios

| ID | Evidência principal | Dependências | Status | Critério para considerar decidida |
| --- | --- | --- | --- | --- |
| D-N1 | inventário de mídia: v1 ausente; v2.7/v2.8 presentes; aprovação de 24/11 cobre 7 cenas/47 s ([NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md) §2–§3); texto em tela da v2.8 reprova no guardrail ([NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §2) | D-N3, D-N4, D-N2, D-N7 | **aberta** — recomendação de trabalho registrada, sem aprovação | registro datado com versão, duração e SHA-256 do master **aprovado** (v2.9); se v1, exceção escrita à política |
| D-N2 | `/conheca-a-agenda` 404; raiz com claims vetados; `/para-empresas` com "faturamento" ([NS001-DESTINOS-MATRIZ.md](NS001-DESTINOS-MATRIZ.md)) | PR #74 (Salao02), D-N5, D-N6 | **aberta** | URL final e teste de aceite do destino aprovados (matriz §8) |
| D-N3 | `frame.md` escuro × `#025C5D`/`#EDFCF7` na NS-001 ([IDENTIDADE-MARCA-SALAO.md](IDENTIDADE-MARCA-SALAO.md) §4) | D-N1 | **aberta** | decisão registrada com paleta/tokens e escopo (só NS-001 ou todas as peças novas) |
| D-N4 | fala original da v2.8 cita "Studio Bella"; `_final` não cita; o nome continua visível na arte da cena 3 ([NS001-NARRACAO-CORRIGIDA.md](NS001-NARRACAO-CORRIGIDA.md) §1; [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §2) | D-N1, narração final | **aberta** | texto final e arte aprovados, com 0 violações no falado, no arquivo e em tela |
| D-N5 | decisão 7 do registro de 24/11 pendente; bio não confirmada ([NS001-CTA-E-DESTINO.md](NS001-CTA-E-DESTINO.md) §6) | D-N2, D3 do checklist | **aberta** | três legendas finais com URL/UTM e bio conferida na data |
| D-N6 | D2 aberta; nenhum evento de conversão configurado | D2 do checklist | **aberta** | ferramenta escolhida, evento configurado e teste ponta a ponta |
| D-N7 | nenhuma autorização de publicação registrada | D-N1 a D-N6 | **aberta** | registro assinado com peça, hash, canal, data, legenda, destino, UTMs |

---

## D-N1 — Qual objeto é a NS-001?

**Problema:** "NS-001" designa três artefatos distintos, e nenhuma aprovação se refere a um objeto único.

**Contexto:** não é escolha técnica. Muda o que foi aprovado, a duração, a política de legendas e o custo de produção.

| Opção | O que acontece | Consequência | Reversível? |
| --- | --- | --- | --- |
| **1A — v1 (7 cenas, 47,0 s)** | Publica a peça coberta pela aprovação de 24/11 | Tem aprovação e hash registrado, mas **o master não está nesta estação**; contraria VIDEO CLEAN (legenda queimada + SRT) e dura mais que o padrão de Reels | sim, trocando a peça |
| **1B — v2.8 (4 cenas, 22,0 s)** | Adota o corte novo; exige nova aprovação e correção de narração | Aderente a VIDEO CLEAN e **master presente** (`8e2406f7…1962fc`); sem aprovação do corte e com narração original a substituir | sim |
| **1C — arquivar a NS-001 e homologar outra campanha** | Usa o piloto de feed ou a Multitrack como primeira homologação | Evita a decisão difícil; adia a campanha com melhor material editorial | sim, mas consome a janela |

**Recomendação: 1B**, com três condições: narração substituída (ver [NS001-NARRACAO-CORRIGIDA.md](NS001-NARRACAO-CORRIGIDA.md)), destino resolvido (D-N2) e aprovação específica do corte de 22 s. Se a urgência for publicar **esta semana**, 1A é a única com aprovação — mas o master precisa ser recuperado da estação que o renderizou e a exceção à política deve ser escrita.

**Destrava:** etapas 3 a 8 do piloto.

**Evidência:** [NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md) §2–§3; registro de 24/11; hashes recalculados nesta estação.

**Dependências:** D-N3 (identidade), D-N4 (narração), D-N2 (destino) e D-N7 (publicação).

**Status:** aberta em 02/12/2026; nenhuma resposta registrada.

**Critério para considerar decidida:** registro datado com a versão escolhida, a duração e o SHA-256 do master; se 1A, constar também a exceção escrita à política VIDEO CLEAN.

### Recomendação registrada em 02/12/2026 — **não é aprovação**

Em resposta ao relatório da segunda rodada, o titular registrou quatro orientações de trabalho:

1. a **v2.8** é a **candidata prioritária** para homologação, ainda **sem aprovação editorial ou comercial definitiva**;
2. a narração **P-A** é a primeira opção a apresentar para revisão;
3. a **v1 continua preservada** como versão historicamente aprovada;
4. **nenhuma versão pode ser publicada automaticamente**.

O próprio titular determinou que a orientação **não** vale como D-N1 aprovada, e sim como **recomendação pendente de confirmação**. Este documento registra exatamente isso: D-N1 permanece **aberta**.

**O que a preparação da ficha acrescentou:** o master `8e2406f7…1962fc` **reprova no guardrail do próprio tenant**. A cena 2 exibe "No-show" em 144 px e as cenas 1 e 2 exibem os chips "A pagar" e "Pago". O parecer está em [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §2 e a lista fechada de correções no §7.

Por isso, quando D-N1 for confirmada, o hash registrado deve ser o do corte **aprovado** (v2.9) — não o da v2.8. Registrar o hash atual equivaleria a aprovar uma peça que não passa no seu próprio critério de QA.

**Relação com a ficha:** identificação, ficha técnica, política VIDEO CLEAN, mapa de cenas, texto em tela, medições e condições de CTA estão em [NS001-FICHA-HOMOLOGACAO-V28.md](NS001-FICHA-HOMOLOGACAO-V28.md).

---

## D-N2 — Qual é o destino do CTA?

**Por que é humana:** envolve outro repositório, outra equipe de produto e risco comercial.

| Opção | O que acontece | Consequência | Reversível? |
| --- | --- | --- | --- |
| **D-N2-A — landing `/conheca-a-agenda` (PR #74)** | Destino desenhado para a mensagem, com UTM e evento | Único caminho mensurável. Depende de merge, deploy e do repositório Salao02; hoje responde 404 | sim |
| **D-N2-B — `/para-empresas`** | Usa a página B2B existente | Existe hoje, mas abre com "Aumente seu faturamento" e diz "Meu Salão" | sim |
| **D-N2-C — sem destino (CTA de marca)** | Peça convida sem prometer chegada | Honesto e imediato; não mede conversão | sim |
| **D-N2-D — raiz `/`** | Aponta para a home | **Reprovado**: promessas vetadas, identidade divergente, dado implausível (1.1★) | sim |

**Recomendação: D-N2-A como alvo; D-N2-C até A existir.** Se D-N2-A não avançar em duas semanas, D-N2-B é o plano B — condicionado a corrigir o claim de faturamento e a identidade da vitrine. **D-N2-D não deve receber tráfego.**

Fundamento e evidência rota por rota: [NS001-DESTINOS-MATRIZ.md](NS001-DESTINOS-MATRIZ.md).

**Destrava:** legenda final e teste de aceite do destino.

**Evidência:** verificação HTTP de 02/12/2026 (`/conheca-a-agenda` 404; raiz 200 com `no-show`, WhatsApp, SMS e faturamento; `/para-empresas` 200 com "Aumente seu faturamento").

**Dependências:** repositório Salao02 (PR #74) para D-N2-A; edição de copy no site para D-N2-B; D-N5 e D-N6.

**Status:** aberta em 02/12/2026.

**Critério para considerar decidida:** URL final registrada e teste de aceite da matriz §8 aprovado, incluindo nome, promessa, jornada e UTM.

---

## D-N3 — Qual identidade a peça usa?

**Por que é humana:** duas normas vigentes se contradizem; escolher uma é ato de direção, não de execução.

| Opção | O que acontece | Consequência | Reversível? |
| --- | --- | --- | --- |
| **3A — manter a exceção petróleo/menta da NS-001** | A peça aprovada fica como está; registra-se exceção formal | Resolve hoje, sem re-render. Cria precedente de que a norma de vídeo pode ser ignorada | sim |
| **3B — migrar peças novas para o `frame.md`** | Vídeo escuro/amarelo passa a valer para produção | Alinha discurso e prática. Exige re-render e nova aprovação; a peça atual deixa de servir | não (custo já gasto) |
| **3C — revisar o `frame.md`** | A norma incorpora o sistema de feed | Resolve na raiz, mas é mudança de decisão de marca e afeta campanhas futuras | sim |

**Recomendação: 3B para peças novas, 3A registrada como exceção datada para esta peça** — desde que o titular aceite explicitamente que a NS-001 não segue o `frame.md`. Sem essa aceitação, a peça não deve ser aprovada com a paleta atual.

**Destrava:** render final e checklist de identidade.

**Evidência:** `frame.md` v2 (27/11/2026) × `campanha-v28.editorial.json` (`#025C5D`/`#EDFCF7`); divergência I-2 em [IDENTIDADE-MARCA-SALAO.md](IDENTIDADE-MARCA-SALAO.md) §4.

**Dependências:** D-N1; se 3B, re-render e nova aprovação.

**Status:** aberta em 02/12/2026.

**Critério para considerar decidida:** decisão registrada com os tokens escolhidos e o escopo (somente NS-001 ou todas as peças novas).

---

## D-N4 — "Studio Bella" aparece na comunicação?

**Por que é humana:** é o salão fictício de demonstração; usar o nome na fala pode confundir oferta e exemplo, e há guardrail que não o cobre.

| Opção | O que acontece | Consequência | Reversível? |
| --- | --- | --- | --- |
| **4A — remover da fala** | A narração descreve a tela sem nomear o salão | Menor risco de confusão; a demonstração continua visível na imagem | sim |
| **4B — manter, declarado como demonstração** | A peça diz que é um salão de demonstração | Transparência, ao custo de 4–6 palavras e de um tom menos fluido | sim |

**Recomendação: 4A.** As três propostas de narração já não citam o salão. Se a menção for desejada por estratégia de marca, 4B exige nova redação e nova validação.

**Escopo ampliado em 02/12/2026:** a decisão foi escrita sobre a **fala**, mas o nome aparece **na imagem** — "Studio Bella – Demonstração" ocupa o topo da captura na cena 3, por 5 s em tela cheia. Remover da fala e manter na imagem produz o efeito inverso ao pretendido. Ao decidir, o titular deve cobrir os dois lugares: fala **e** arte. Evidência: [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §2 (F-03); alternativas de arte em [NS001-PLANO-PRODUCAO-V29.md](NS001-PLANO-PRODUCAO-V29.md) §8.

**Destrava:** narração final.

**Evidência:** `ns001_roteiro_001_v28_studio_bella_narracao.txt` cita "Studio Bella"; o `_final` e as três propostas não; validador executado em 02/12/2026.

**Dependências:** D-N1 e o texto final da narração.

**Status:** aberta em 02/12/2026.

**Critério para considerar decidida:** texto final aprovado com 0 violações no texto falado e no arquivo inteiro — **e**, a partir desta rodada, também no texto visível em tela.

---

## D-N5 — CTA, bio e UTM

**Por que é humana:** depende de acesso ao perfil e de decisão comercial por canal.

| Canal | Mecanismo | O que precisa ser decidido |
| --- | --- | --- |
| Instagram | "Conheça o sistema — link na bio" | confirmar o link externo do perfil `@marcasalao` na data; texto na bio não basta |
| Facebook | URL completa + "Acesse pelo link da descrição" | URL final e UTMs |
| YouTube | URL na descrição | conferir o mecanismo vigente no canal |
| Stories | adesivo de link | formato distinto; exige autorização própria |

**Recomendação:** enquanto D-N2 não fechar, usar **CTA sem link** (D-N2-C) e não prometer bio. Com D-N2-A aprovado: URL completa no Facebook, "link na bio" no Instagram **somente após conferir o perfil**, e UTMs definidas em [`docs/rastreio-utm.md`](../../rastreio-utm.md).

**Destrava:** texto final da legenda.

**Evidência:** decisão 7 do registro de 24/11 ainda pendente; link externo do perfil não conferido nesta operação.

**Dependências:** D-N2, D3 do checklist canônico e a matriz de UTM.

**Status:** aberta em 02/12/2026.

**Critério para considerar decidida:** três legendas finais (Instagram, Facebook, YouTube) com URL/UTM e o link da bio conferido na data da publicação.

---

## D-N6 — Analytics e evento de conversão

**Por que é humana:** é a decisão **D2** do checklist canônico, ainda aberta; envolve custo e fornecedor.

| Opção | Consequência |
| --- | --- |
| GA4 | padrão de mercado; exige consentimento e configuração de evento |
| Plausible | simples e leve; plano pago para volume |
| Umami | auto-hospedável; exige infraestrutura |

**Recomendação:** decidir D2 **antes** de qualquer publicação paga. Com D2 aberta, a campanha deve ser registrada como "não mensurável", nunca como "sem resultado".

**Destrava:** mensuração e leitura de resultado.

**Evidência:** `docs/checklist-decisoes-titular.md` D2 aberta; nenhum evento de conversão configurado; UTMs não comprovadas até o cadastro.

**Dependências:** D2 do checklist canônico e D-N2.

**Status:** aberta em 02/12/2026.

**Critério para considerar decidida:** ferramenta escolhida, evento definido, configuração comprovada e teste ponta a ponta com UTM.

---

## D-N7 — Autoriza a publicação?

**Por que é humana:** é o único ato irreversível deste pacote.

Registro mínimo para um "sim" válido:

| Campo | Conteúdo |
| --- | --- |
| Peça e versão | identificação exata (D-N1) |
| Hash do master | SHA-256 do arquivo que vai ao ar |
| Canal e data | com fuso |
| Legenda final | texto aprovado, não "a definir" |
| Destino | URL completa (D-N2) e UTMs (D-N6) |
| Condições | legenda queimada, SRT, áudio — se houver |
| Assinatura | nome, data e onde o registro está |

**Recomendação: não autorizar antes de D-N1 a D-N6.** Aprovação de 24/11 não cobre o corte de 22 s nem a narração nova.

**Destrava:** a publicação — que continua sendo manual.

**Evidência:** nenhum registro de autorização de publicação no repositório; `autoPublish: false` em todos os pacotes.

**Dependências:** D-N1 a D-N6, sem exceção.

**Status:** aberta em 02/12/2026.

**Critério para considerar decidida:** registro assinado com peça, hash do master, canal, data com fuso, legenda final, destino/UTM e condição especial.

---

## Ordem sugerida de decisão

```
D-N1 ──► D-N3 ──► D-N4 ──► D-N2 ──► D-N5 ──► D-N6 ──► D-N7
 (objeto) (identidade) (narração) (destino) (legenda) (medição) (publicar)
```

D-N1 primeiro porque muda tudo. D-N2 pode correr em paralelo (depende de outro time). D-N7 é sempre o último ato.

## O que fica registrado onde

| Decisão | Onde registrar |
| --- | --- |
| D-N1, D-N3, D-N4 | decisão datada neste diretório, com hash da peça |
| D-N2, D-N5 | `docs/checklist-decisoes-titular.md` (D1/D3) + registro de campanha |
| D-N6 | `docs/checklist-decisoes-titular.md` (D2) |
| D-N7 | registro de aprovação da campanha, com os campos acima |

# NS-001 — comparação final das versões (para revisão humana)

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9` · **Branch:** `codex/n004-campaign-readiness`
- **Natureza:** comparação editorial. Nenhum master foi escolhido, aprovado, renderizado, publicado ou agendado por este documento.
- **Pergunta que este documento responde:** qual peça deve ser apresentada ao titular para a primeira homologação, e com quais condições.
- **Correção relevante desta rodada:** o pacote anterior afirmava que a v1 tinha mídia e que a v2.7/v2.8 não tinham. A verificação de 02/12/2026 encontrou o **oposto**: a v1 não está nesta estação e os masters de v2 a v2.8 estão. Ver §2.

## 1. Resposta curta

| # | Pergunta | Resposta |
| --- | --- | --- |
| 1 | Qual versão possui aprovação? | **Somente a v1** (7 cenas/47,0 s), aprovação de **produção** em 24/11/2026; não é aprovação de publicação. Nenhuma versão de 22 s tem aprovação. |
| 2 | Qual atende à política vigente (VIDEO CLEAN)? | **Somente a v2.8** (4 cenas/22,0 s): sem legenda queimada, sem SRT, 0 faixa de áudio, narração em TXT. A v1 e a v2–v2.7 são legado. |
| 3 | Qual precisa de correção? | **v1:** legenda queimada + SRT + corte antigo, e o master não está nesta estação. **v2–v2.7:** legenda queimada. **v2.8:** o roteiro original tem "no-show"; o texto `_final` já corrigiu a fala, mas mantém o termo em anotação técnica. |
| 4 | Quais mídias estão disponíveis? | v2, v2.1, v2.2, v2.3, v2.4, v2.5, v2.6, v2.7 e v2.8 têm master local nesta estação, com hash recalculado. **A v1 não tem master local**; só o índice de entrega registra hash e bytes. |
| 5 | Quais versões podem ser reproduzidas? | v2–v2.8 têm request/manifesto versionados e master presente. A **v2.8 teve reprodução determinística comprovada** em 02/12/2026: seis cópias, incluindo uma reexecução independente, com o mesmo SHA-256. A v1 depende de mídia de origem ausente e de worktree que não existe mais. |
| 6 | Quais decisões são humanas? | D-N1 (objeto), D-N2 (destino), D-N3 (identidade), D-N4 (Studio Bella), D-N5 (CTA/bio/UTM), D-N6 (analytics) e D-N7 (publicação). Ver [DECISOES-HUMANAS-N004.md](DECISOES-HUMANAS-N004.md). |
| 7 | Qual candidata deve ser apresentada? | **v2.8 com a narração P-A** ([NS001-NARRACAO-CORRIGIDA.md](NS001-NARRACAO-CORRIGIDA.md)), após D-N1/D-N2/D-N3/D-N4 e nova aprovação do corte de 22 s. A v1 é fallback apenas com master recuperado e exceção escrita à política. |

**Nenhuma versão é declarada master final aprovado por este documento.**

## 2. Inventário de mídia verificado em 02/12/2026

Método: `ffprobe` do projeto e SHA-256 recalculado no arquivo. Caminhos são relativos a `<RAIZ>` e **não são versionados** (MP4 é ignorado pelo Git).

| Versão | Corte | Arquivo verificado | Bytes | Duração | Streams | SHA-256 (recalculado) | Estado |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v1 | 7 cenas / 47,0 s | índice de entrega (worktree `ns001-resultado02`, removida) | 2.138.950 | 47,0 s (índice) | 1 vídeo / 0 áudio (índice) | `78017b98a6f3268b0b25dec7c64106b809a5192360e3acd3a4457b35f2e7816d` | **missing** — arquivo não localizado |
| v2 | 7 cenas / 47,0 s | `.workspace/tmp/ns001-studio-bella-v2/entrega-v2/…` | 3.377.980 | 47,0 s | 1 vídeo / 0 áudio | `63bef7c1d8c5760949e52bfd25e2e9e7e20ba0dc4ef3a4796de54e32e360b11b` | local-only |
| v2.1 | 7 cenas / 47,0 s | `.workspace/tmp/ns001-studio-bella-v21/entrega-v21/…` | 3.195.295 | 47,0 s | 1 vídeo / 0 áudio | `d8815a49303624c5eacabd9b46065d6415ab0319f966f98ba600dff3c9f8211e` | local-only |
| v2.2 | 7 cenas / 47,0 s | `.workspace/tmp/ns001-studio-bella-v22/entrega/…` | 1.292.344 | 47,0 s | 1 vídeo / 0 áudio | `2423c61bf445650360411e15bb0d07406082fc1ac5dfaab62f210772cf9e5da0` | local-only |
| v2.3 | 4 cenas / 22,0 s | `.workspace/tmp/ns001-studio-bella-v23/entrega/…` | 849.596 | 22,0 s | 1 vídeo / 0 áudio | `6a4664d7bdc5549f123c8e5675eaa6684203a9efe65d83e965f4bd41393695f3` | local-only |
| v2.4 | 4 cenas / 22,0 s | `.workspace/tmp/ns001-studio-bella-v24/entrega/…` | 1.061.958 | 22,0 s | 1 vídeo / 0 áudio | `93f12c82e19109e30a49e7b44f5fcdc04cac290b941a18c3ae5fe9d11f2694ba` | local-only |
| v2.5 | 4 cenas / 22,0 s | `.workspace/tmp/ns001-studio-bella-v25/entrega/…` | 973.608 | 22,0 s | 1 vídeo / 0 áudio | `a2170b2a159ad45483bbc7dd780f242dd03faee3a62490e2bf4aab03f9a4d9e2` | local-only |
| v2.6 | 4 cenas / 22,0 s | `.workspace/tmp/ns001-studio-bella-v26-final/entrega/…` | 244.790 | 22,0 s | 1 vídeo / 0 áudio | `2823a7c83419400ddfbb37a256d6ab2e79f27d124fd3da76e3dab5ed86ce75c6` | local-only |
| v2.7 | 4 cenas / 22,0 s | `.workspace/tmp/ns001-studio-bella-v27/entrega/NS-001-Studio-Bella-v2.7-instagram.mp4` | 555.870 | 22,0 s | 1 vídeo / 0 áudio | `86fe2a527ce6c6e4c65243346c559ff645c929dc4c3ab45ca16c5b25e6c46aae` | local-only |
| **v2.8** | 4 cenas / 22,0 s | `.workspace/tmp/ns001-studio-bella-v28/entrega/NS-001-Studio-Bella-v2.8-instagram.mp4` | 325.969 | 22,0 s | 1 vídeo / 0 áudio | `8e2406f761b28eb40da82780292b6621a4ba5ae10a9fe31f110df12d481962fc` | local-only |

Notas de rastreabilidade:

1. **v2.8 tem duas cópias com o mesmo hash:** a da pasta `entrega/` e `.workspace/tmp/ns001-studio-bella-finalizacao/pacote/NS-001-Studio-Bella-v2.8-master.mp4`. As três saídas por perfil (Facebook/Instagram/YouTube) também compartilham esse hash.
2. **v2.7** tem três saídas por perfil com o mesmo hash `86fe2a52…c46aae`; o `preview/master-v27.mp4` é idêntico.
3. **v1** tem hash e bytes registrados no [índice de entrega](../../../02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v1/INDICE-ENTREGA.md), mas o caminho aponta para `.workspace/worktrees/ns001-resultado02/…`, worktree que não existe nesta estação. Não foi possível recalcular o hash.
4. **Nenhum MP4 é rastreado pelo Git** (`git ls-files '*.mp4'` = 0). Todos os estados acima são `local-only` ou `missing`; nenhum é `versioned`.
5. A disponibilidade foi medida **nesta estação, nesta data**. O contrato de estados está em [CONTRATO-DISPONIBILIDADE-MIDIA.md](CONTRATO-DISPONIBILIDADE-MIDIA.md) — ver §9 para a aplicação a estes dois casos.

## 3. Aprovação: o que a v1 cobre e o que não cobre

O registro de 24/11/2026 aprova:

- briefing v0.3, hook H15 revisado e roteiro de **7 cenas/47,0 s**;
- identidade **opção A** (petróleo/menta);
- canais Instagram Reels, Facebook Reels e YouTube Shorts;
- **produção** da peça de revisão.

Não cobre: publicação, agendamento, CTA/destino/bio/UTM, o corte de 22 s, a narração nova, a paleta exigida pelo `frame.md` posterior ou qualquer versão v2.x.

Consequência: "a v1 está aprovada" é verdade para o corte de 47 s; "a NS-001 está aprovada" é falso, porque hoje o nome designa três objetos diferentes (7 cenas/47 s, 4 cenas/22 s e 6 cenas/30 s da fábrica).

## 4. Política vigente: por que só a v2.8 passa

| Requisito VIDEO CLEAN | v1 | v2–v2.7 | v2.8 |
| --- | --- | --- | --- |
| MP4 sem faixa de áudio | sim (índice) | sim (verificado) | sim (verificado) |
| Sem legenda narrativa queimada | **não** | **não** | sim |
| Sem SRT por padrão | **não** (SRT versionado) | **não** | sim (sem SRT) |
| Narração TXT separada | sim | sim | sim |
| Textos gráficos preservados | sim | sim | sim |
| Sem banda reservada para legenda | **não** | **não** | sim |
| Áreas seguras | sim | sim | **não na cena 3** (16 px nas laterais) |

A v2.8 é a única aderente. Isso **não** a torna aprovada: falta decisão de objeto, correção da narração original, destino e nova aprovação.

## 5. O que precisa de correção, por versão

| Versão | Correção necessária | Bloqueia o quê |
| --- | --- | --- |
| v1 | recuperar o master; aceitar formalmente legenda queimada + SRT; decidir se o corte de 47 s ainda é o objeto | revisão visual e publicação |
| v2–v2.2 | legenda queimada; corte de 47 s sem aprovação; nenhuma vantagem sobre a v1 | não são candidatas |
| v2.3–v2.6 | legenda queimada/faixa; corte de 22 s sem aprovação; são iterações | não são candidatas |
| v2.7 | legenda queimada + faixa `#025C5D`; narração com "no-show"; sem aprovação | não é candidata |
| v2.8 | roteiro original com "no-show" e "Studio Bella"; `_final` com "No-show" em anotação; **texto em tela com "No-show" a 144 px e chips "A pagar"/"Pago"**; sem aprovação do corte | aprovação editorial (exige re-corte v2.9) |

## 6. Reprodução: o que está provado e o que não está

| Versão | Insumos versionados | Master presente | Reprodução executada nesta rodada | Conclusão |
| --- | --- | --- | --- | --- |
| v1 | request, SRT e narração | **não** | não | não reproduzível nesta estação sem a mídia de origem |
| v2–v2.7 | request/manifesto e fontes | sim | não | reprodução possível em princípio; não comprovada |
| v2.8 | request, manifesto, fontes e relatório | sim, hash confere com o índice | sim: reexecução independente gerou o mesmo SHA-256 | master identificável e **reprodução determinística comprovada nesta estação** (6 cópias idênticas, incluindo `reexec-clean`) |

Reproduzir não é pré-requisito para **revisar** a v2.8: o master existe e o hash confere. É pré-requisito para **re-renderizar** com a narração nova, se essa for a decisão.

## 7. Candidata para revisão humana

**v2.8 + narração P-A**, com cinco condições:

1. **D-N1:** titular confirma que o objeto é o corte de 4 cenas/22,0 s. **O hash registrado deve ser o da v2.9** — o master atual (`8e2406f7…1962fc`) exibe "No-show" em 144 px e chips de pagamento, e reprova no guardrail do tenant.
2. **D-N3:** titular decide se a peça mantém a paleta petróleo/menta (exceção datada) ou migra para o `frame.md`.
3. **D-N4:** "Studio Bella" fica fora da fala **e da arte** — a imagem continua sendo a demonstração, mas sem o nome em tela cheia.
4. **D-N2/D-N5:** destino e CTA definidos; sem destino aprovado, a peça não promete link.
5. **Correções da v2.9:** "No-show" → "Não compareceu" no status de tela, remoção dos chips de pagamento, reenquadramento da cena 3 e logo com alfa. Lista fechada em [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §7.

Se a urgência for publicar antes dessas decisões, a **v1** é a única com aprovação — mas exige recuperar o master, aceitar o legado por escrito e registrar a exceção à política. Não é o caminho recomendado.

## 8. O que este documento não faz

- Não escolhe master, não aprova estética, não gera áudio, não renderiza.
- Não altera os arquivos de produção, os SRTs ou as narrações existentes.
- Não publica, não agenda e não cria rascunho externo.

## 9. Aplicação do contrato de disponibilidade

| Objeto | Estado | Consequência prática |
| --- | --- | --- |
| v1 | `missing` (hash conhecido, arquivo ausente) | não pode ser revisada nem publicada nesta estação; recuperar ou re-renderizar |
| v2.7, v2.8 | `local-only` (presente, não rastreado) | revisável nesta estação; não viaja para outra sem transporte explícito |
| v2–v2.6 | `local-only` | idem; valor histórico, não candidatas |

Ver [CONTRATO-DISPONIBILIDADE-MIDIA.md](CONTRATO-DISPONIBILIDADE-MIDIA.md) §4–§5 e §11.

# Próximos passos

**Base verificada do topo vigente (AUD-01, 22/12/2026):** `main` e `origin/main` @
`fd9d228d341e0dafa9dfc53b024253245594cdee` (merge da **PR #80** — HF-FIRST-06F,
21/12/2026; PR #79 mesclada antes em `dadd54cc…`). Tudo abaixo de
`AUD-01: FIM-DO-ESTADO-VIGENTE` é registro histórico das rodadas anteriores; afirmações
como “PR #80 aberta como Draft” ou “PR #79 Draft” valem apenas para aquelas datas.

## AUD-01 — fila vigente após a consolidação documental (22/12/2026)

1. **Nenhuma missão está autorizada.** AUD-02 é apenas **recomendada**; não iniciar sem
   pedido explícito do titular. MASTER 03A/03A.1 estão encerradas e não se retomam por
   registro histórico.
2. **AUD-02 (recomendada, não iniciada):** auditoria de engenharia de contexto — memória,
   skills, MCP e `.ai-memory.toml` (não alterados na AUD-01); incluir auditoria de worktrees
   (17 pré-existentes + `aud01-docs`; principal e `hf06f5` sujos) e reconciliação das
   pendências documentais listadas em [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
3. **MASTER 04 — `PARCIAL_LOCAL`, não consolidado:** preservar e, só com autorização
   explícita, decidir o destino dos 13 HTML no checkout principal e 11 no worktree
   `hf06f5`, dos 17 scripts em `.workspace/tmp/hf-master-04/` e do diagnóstico em
   `.workspace/logs/hf-master-04/diagnostico_falhas.md`. Backup AUD-01 disponível em
   `.workspace/archives/aud-01/20261222-0902/` (local).
4. **MASTER 04-R — `VERIFICACAO_PARCIAL`:** três scripts em
   `.workspace/tmp/hf-master-04r/`; não há homologação. Ausência de F2/G2 (e H) conforme
   auditoria anterior permanece pendência, assim como os defeitos audiovisuais conhecidos de
   F/G. Não corrigir nesta frente documental.
5. **Investigação HyperFrames futura:** não iniciada; escopo e decisão dependem do titular.
   Não há relatório dedicado da HF-FIRST-06F em `docs/hyperframes-criativo/`.
6. **Itens humanos preservados de rodadas anteriores:** avaliação das candidatas do lab
   (A/B/C/D/E/F/G) sem campanha iniciada; teste em dispositivo físico; decisões sobre
   B06.2/B24.3/B30.4 (NOT RUN) e B06.3 (FAIL histórico); aprovação comercial antes de
   qualquer campanha. Nada disso autoriza produção, publicação ou agendamento.
7. **Validação para qualquer entrega documental futura:** `python tools/validate_docs.py` e
   `git diff --check`.

<!-- AUD-01: FIM-DO-ESTADO-VIGENTE -->

**Registro histórico preservado (abaixo).** As seções seguintes descrevem as rodadas até
21/12/2026, com as bases então vigentes (`dadd54cc…` PR #79 e anteriores). A fila **BK-002**,
a **I-016F** e as filas por rodada permanecem como registro; onde contradisserem o topo
vigente, prevalece o topo.

## Registro histórico — cabeçalho anterior (base `dadd54cc`, PR #79)

Base deste índice: `origin/main` @ `dadd54cc68bbe31b279943f46a3a7336ea1e4c67`
(merge da PR #79 — HF-FIRST-06E barra de trabalho ativa F35/F36, 21/12/2026; a seção vigente é a
HF-FIRST-06E no topo. Bases anteriores: `ad0afd96…` PR #77, `9cc023a1…` PR #72, `ef5b6237…` PR #71 e `b6b1110c…` PR #63).
Bases anteriores: `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61),
`6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (merge da PR #57)
e `8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466` (merge da PR #56).
A fila vigente é a **BK-002** abaixo; a BK-001 permanece como registro da rodada anterior. A seção **I-016F** permanece válida como fila técnica da
frente de homologação; onde ela contradisser esta, prevalece esta. As seções datadas anteriores
permanecem como registro da rodada em que foram escritas.

## HF-FIRST-06F.4 — Produção audiovisual (concluída, na branch de feitura) (21/12/2026)

- **Concluído:** candidatas F (R2, 23s/7 cenas/9:16, preset V2) e G (R3, 13s/4 cenas/9:16, preset V2 Compact) renderizadas e validadas (VIDEO CLEAN, ffprobe OK).
- **Variante de preset:** `pc-saas-product-showcase-v2-compact` v1.0.0, registrado e validado via CLI do catálogo.
- **Galeria atualizada:** `.workspace/creative-lab/hf06a/index.html` e `.workspace/creative-lab/hf06f/comparison/index.html`.
- **Orçamento de render:** 3/5 usados (R1 falhou F, R2 sucesso F, R3 sucesso G), 2 restantes.
- **PR #80 aberta como Draft** — aguardando revisão do titular. Não fazer merge.

## HF-FIRST-06E — após a correção F35 (21/12/2026)

Relatório: [HF-FIRST-06E-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06E-RELATORIO.md).

1. **F35 corrigido e provado em navegador:** barra de trabalho ativo 266→140 px
   e select do motor 386×220→220×23 px; testes em
   `tools/tests/test_studio_header_layout_06e.py`.
2. **Esta branch (`feat/hf-first-06e-studio-operational`):** aguarda revisão e
   merge da PR Draft #79, reconciliada com a main pós-PR #78 (`0f8fe0ac`).
3. **Próximas frentes da missão:** revisão de mídias em lote, timeline/preview
   quadro a quadro, Criativo IA com stubs (06F), candidatas F/G, formatos e
   testes prolongados — em branches derivadas da main já integrada, sem
   misturar com esta PR.
4. **Humano:** teste em dispositivo físico e decisões sobre itens NOT RUN da
   matriz (B06.2, B24.3, B30.4).

## HF-FIRST-05H.1R — após B49.2 PASS (21/12/2026)

Relatório: [HF-FIRST-05H1R-ZOOM-B49.2.md](../hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md) · matriz: [HF-FIRST-05H-MATRIZ-DE-ACEITE.md](../hyperframes-criativo/HF-FIRST-05H-MATRIZ-DE-ACEITE.md).

1. **PR #78 integrada** (merge `0f8fe0ac16da687aeec6d7d169ccaf325b6b34ee` sobre
   `ad0afd96`; SHA final revisado `112ff584` com CI 6/6 success); branch/worktree
   preservadas. Base do topo de `ESTADO-ATUAL.md`, `HANDOFF.md` e deste índice
   alinhada ao SHA do merge.
2. **Itens executáveis da matriz:** B06.2/B24.3/B30.4 continuam NOT RUN
   (dependem de decisão/ambiente do titular); B06.3 é FAIL histórico preservado.
3. **Próxima frente técnica:** jornada operacional do Video Studio (HF-FIRST-06E),
   auditoria de formatos/mídias e evolução criativa HyperFrames (06F/06G), em
   branches e PRs Draft próprias.
4. **Humanos:** avaliação das candidatas A–E na galeria local
   `.workspace/creative-lab/hf06a/index.html` e teste em dispositivo físico.


## HF-FIRST-05H.1 — Fila após a revisão e as provas finais (14/12/2026)

Relatório: [HF-FIRST-05H1-RELATORIO.md](../hyperframes-criativo/HF-FIRST-05H1-RELATORIO.md).

1. **PR #72 integrada** (merge `c95f5394`); branch/worktree preservadas.
   Próxima etapa: avaliação humana dos candidatos A/B/C/D/E do lab (galeria local
   em `.workspace/creative-lab/hf06a/index.html`); ver
   [HF-FIRST-06B-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06B-RELATORIO.md) e
   [HF-FIRST-06C-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06C-RELATORIO.md).
2. **HF-FIRST-06 (primeira campanha):** depende de aprovação comercial do
   titular — tema, marca(s) e verba; produção pelo fluxo homologado.
   Candidatos A/B do lab são experimentos técnicos locais, não campanhas.
3. Opcional: roteiro de teste em dispositivo físico (Android/iPhone) quando
   houver aparelho disponível (B30.4 segue NOT RUN por ambiente).

## HF-FIRST-05G — Fila após a finalização técnica (13/12/2026)

Relatório: [HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md](../hyperframes-criativo/HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md).

1. **PR da HF-FIRST-05G**: revisão/merge condicionados pelo titular.
2. **HF-FIRST-06** (primeira campanha): depende de aprovação comercial do
   titular — tema, marca(s) e verba; produção pelo fluxo homologado.
3. Opcional: roteiro de teste em dispositivo físico (Android/iPhone) quando
   houver aparelho disponível.

## HF-FIRST-05F — Fila após a homologação operacional (13/12/2026)

Relatório: [HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md](../hyperframes-criativo/HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md).

1. **PR #69 (HF-FIRST-05F)** integrada (`8e53933e`); branch e worktree
   `hf05f` preservadas.
2. **Decisão do titular:** authorizar `frame.md` do tenant Multitrack Hub
   (destrava HyperFrames na segunda marca) antes de campanha nas duas marcas.
3. **HF-FIRST-06** (primeira campanha) com aprovação comercial do titular;
   regeneração real adicional só com nova autorização de chamadas.

## HF-FIRST-05 — Fila após a integração (12/12/2026)

Relatório: [HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md](../hyperframes-criativo/HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md).

1. **PR #68 (HF-FIRST-05)** integrada (`beb57f26`). Branch e worktree `hf05`
   preservadas.
2. **Regeneração real do Criativo IA**: 1 chamada autorizada retornou HTTP 503
   do provedor (registrada, sem retry). Nova tentativa depende de nova
   autorização de chamada; fluxo segue provado com stub.
3. Depois: primeira campanha real (HF-FIRST-06 do roadmap, aprovação
   comercial do titular).

## HF-FIRST-04 — Fila após o modo avançado (12/12/2026)

Relatório: [HF-FIRST-04-RELATORIO-MODO-AVANCADO.md](../hyperframes-criativo/HF-FIRST-04-RELATORIO-MODO-AVANCADO.md).

1. **PR #67 (HF-FIRST-04)** integrada (`52ddfe16`) após a nova homologação
   audiovisual da 04F.1 (hashes 2/2 conferidos). Branch e worktree `hf04`
   preservadas.
2. **HF-FIRST-05** — navegação unificada guiado/Criativo IA/avançado sobre os
   painéis existentes (`sec-guided`, `sec-creative`, `sec-advanced`).
3. **Regeneração real do Criativo IA** segue pendente de autorização
   específica de chamadas (guardrail barrou o texto na 03G; stub prova o fluxo).

## HF-FIRST-03G — Fila após o fechamento (11/12/2026)

Relatório: [HF-FIRST-03G-RELATORIO-FECHAMENTO.md](../hyperframes-criativo/HF-FIRST-03G-RELATORIO-FECHAMENTO.md).

1. **PR #66 integrada** (merge `4e0bd4f2`); branch e worktree preservadas.
2. **Conexão Gemini na `main`:** reconfigurar pela aba Conexões a partir do
   checkout principal quando for usar o modo real lá (não copiar stores);
   revogar/substituir a chave temporária após a homologação.
3. **HF-FIRST-04** — formalizar o modo avançado (mapeamento na §Z do
   relatório da 03G); depois HF-FIRST-05/06 conforme o roadmap.

## HF-FIRST-03F — Fila após a homologação real (11/12/2026)

Relatório: [HF-FIRST-03F-RELATORIO-HOMOLOGACAO-REAL.md](../hyperframes-criativo/HF-FIRST-03F-RELATORIO-HOMOLOGACAO-REAL.md).

1. **Revisão e merge da PR #66** — Draft atualizada com gates verdes;
   merge depende de autorização específica do titular.
2. **Regeneração real do gancho + Multitrack real** — 2 chamadas quando
   houver nova autorização (capacidades já provadas com stub determinístico).
3. **HF-FIRST-04** — formalizar o modo avançado; depois HF-FIRST-05
   (integração dos três modos) e HF-FIRST-06 (primeira campanha).
4. Reuse proof (§32) e skips de symlink seguem ambientais/fora de escopo.

## HF-FIRST-03 — Fila após o Criativo IA implementado (11/12/2026)

Relatório: [HF-FIRST-03-RELATORIO-CRIATIVO-IA.md](../hyperframes-criativo/HF-FIRST-03-RELATORIO-CRIATIVO-IA.md).

1. **Revisão e merge da PR da HF-FIRST-03** (Draft; merge não autorizado
   nesta missão).
2. **Homologação com provedor real** — só com autorização específica de
   chamadas (roteiro curto na §U do relatório; dados sintéticos).
3. **HF-FIRST-04** — formalizar o modo avançado; depois HF-FIRST-05
   (integração dos três modos) e HF-FIRST-06 (primeira campanha).
4. Reuse proof (§32) e skips de symlink seguem como estavam (ambientais/fora
   de escopo), sem importar campanha R4/R4.1.

## HF-FIRST-02 — Fila após a homologação (11/12/2026)

Relatório: [HF-FIRST-02-RELATORIO-HOMOLOGACAO.md](../hyperframes-criativo/HF-FIRST-02-RELATORIO-HOMOLOGACAO.md).

1. **Push da branch funcional + PR Draft** (credencial/`gh` ausentes nesta
   estação): publicar `feat/hf-first-01-continuacao` no HEAD pós-HF-FIRST-02 e
   abrir a PR; merge continua dependendo de autorização específica.
2. **PR #64** (BK-002, documental): parecer GO já registrado; merge é do titular.
3. **Reuse proof (§32):** segue bloqueado pelos assets R4.1 (PRs #58/#59);
   não importar a campanha só para o teste — reavaliar quando #58/#59 forem
   decididas.
4. **HF-FIRST-03 (Criativo IA):** primeira fatia = liberar `ai-creative`
   quando `STUDIO_LLM_*`/conexão existir e plugar o passo 2 do guiado na
   sugestão estaginada do planejamento (levantamento na §Z do relatório).
5. **Skips de symlink** (7 platform + 1 Python) seguem por ambiente; não
   exigir elevação global para eliminá-los.

## HF-FIRST-01A/B — Fila após a integração de presets e o modo guiado (10/12/2026)

1. **Decisão do titular sobre a PR #64** (fechamento BK-002): conferir e mesclar;
   depois reconciliar o checkout principal (sujeira BK-002 paralela, preservada) e
   **rebasar/mergear a `main` vigente** na branch `feat/hf-first-01-continuacao`
   antes de abrir a PR dela. Merge automático continua proibido.
2. **Homologação audiovisual pendente:** render real em sessão desktop interativa
   com autorização específica (MP4 VIDEO CLEAN + narração TXT + manifesto conferidos
   por ffprobe), nos moldes do runbook Windows. Sem isso, o guiado está implementado
   e testado por suítes, não homologado ponta a ponta.
3. **Homologação visual em navegador pendente:** instalar Playwright Python pelas
   dependências oficiais do CI e rodar o gate de navegador do Studio na branch.
4. **Trabalhos reais do Studio:** não restaurados neste checkout (existem no destino
   autorizado e em `backup/studio-restante-2026-12-08`); restaurar só com decisão,
   sem sobrescrever estado. Variáveis `STUDIO_*` continuam ausentes.
5. **Próxima missão de produto:** modo Criativo IA (reaproveitando `llm_adapter` e o
   contrato `productionMode`), após o gate 2. Não reativar automações.
6. **Pendências independentes inalteradas:** PRs #34/#35, Dependabot, deploy key,
   dados pessoais, proteção de `main`, pacote de campanha R4/R4.1 nas PRs #58/#59.

## BK-002 — Fila após a consolidação (09/12/2026)

### Fechamento da fila (10/12/2026)

Os dois primeiros itens do checklist de 09/12 abaixo — cópia do pacote para destino autorizado e
bundle 3 com a cadeia B1 → B2 → B3 — estão **encerrados** nesta data, com o destino autorizado
pelo titular: o segundo disco fixo interno desta estação (unidade `E:` nesta estação), que não é
o disco do checkout. Medido no destino: pacote com **4.992/4.992 entradas OK**, manifesto
`c09a21fa…`; três bundles com `git bundle verify` okay; cadeia B1 → B2 → B3 provada em
repositório novo cobrindo **87 de 87** heads vivas; as 49 pontas locais daquele clone são todas
alcançáveis pelo remoto. Detalhe e ressalvas em
[../operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md](../operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md).

Ressalva que não fecha: o destino é outro disco **da mesma máquina**. O pacote sobrevive à
formatação do disco do checkout, não à formatação da máquina inteira.

Permanecem abertos, sem alteração, os itens 2 a 8 da lista numerada abaixo (dados pessoais
publicados, deploy key, proteção de `main`, PRs com CI vermelho, PRs em rascunho, PR da rodada
documental e HF-FIRST-01).

**Ambiente da estação (10/12/2026):** reconstruído por autorização do titular — Node portátil
v24.24.0 em `<RAIZ>/.workspace/tools/node/`, `npm ci` + build da `platform` e do frontend do
Studio, `npm install` do HyperFrames `0.9.103`, FFmpeg/FFprobe portáteis em
`<RAIZ>/.workspace/tools/ffmpeg/`; `python tools/video_studio.py --check --json` devolve
**`ready: true`**. Continuam pendentes: variáveis `STUDIO_*` e credenciais, trabalhos do Video
Studio em `<RAIZ>/.workspace/studio/works/`, `gh` e a prova de recuperação do guia (nenhum teste
de fumaça, render ou CI foi executado).

Ordenada por risco de perda. **Nenhum item abaixo autoriza publicar, agendar, implantar,
formatar ou retomar automações.**

1. **Copiar o pacote externo para um destino autorizado e conferir o hash no destino.**
   `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/`, definido por `PACOTE.sha256` e
   `inventario-pacote.json`. Enquanto não existir cópia conferida fora desta máquina, o estado
   oficial é **GO PARCIAL — BACKUP INCOMPLETO** e a formatação não deve acontecer.
2. **Decisão sobre dados pessoais publicados** (auditoria de 09/12/2026): 5 endereços de e-mail
   com 14 ocorrências em 9 arquivos de `origin/main`, e o e-mail do titular com 500 ocorrências
   em `backup/pre-format-2026-12-08` e `backup/studio-restante-2026-12-08`. Remediação exige
   decisão do titular; reescrever histórico remoto é proibido nesta missão.
3. **Decisão sobre a deploy key com escrita** (`Hermes vps 02`): revogar, restringir ou manter.
4. **Decisão sobre proteção de `main`:** hoje não há *required status checks* nem *required
   reviews*; a disciplina de CI depende de quem mescla.
5. **PRs com CI vermelho:** #34 (10 checks `failure`) e #35 (4 checks `failure`). Não mesclar sem
   corrigir; permanecem preservadas remotamente.
6. **PRs Draft aguardando revisão humana:** #1, #31, #43, #44, #45, #51, #58, #59. #30 e #60 são
   Dependabot e exigem decisão de supply chain, não merge automático.
7. **PR desta própria rodada documental:** #62 estava **aberta** em 09/12/2026, com base
   `b8156c7b…` e 15 arquivos sob `docs/`; conteúdo somente documental, nenhuma linha de código.
   Não se registra aqui a SHA da head: a head é a ponta de
   `refs/heads/docs/consolidacao-final-2026-12-09`, e cada commit desta rodada desfaz o valor
   anterior — uma versão desta linha chegou a fixar `4248c6da…` e nasceu superada, porque o push
   que a publicou moveu a branch. Ler por `git ls-remote origin` e pela API da PR antes de agir;
   o estado (aberta ou mesclada) também muda a cada merge.
8. **Próxima missão de produto: HF-FIRST-01**, Fase 1 (primeiro fluxo utilizável no Studio).
   Documentação já integrada na `main`; a branch `feat/hf-first-01-studio-functional` continua
   preservada e **não** homologada.

### Fechamento (09/12/2026, após a PR #62)

- [ ] Copiar `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/` para destino fora deste
      disco e conferir o SHA-256 do `PACOTE.sha256` **no destino** (bloqueio real de formatação).
- [ ] Gerar e conferir o bundle 3 (delta das refs que avançaram desde a captura de B1/B2) e
      testar a cadeia B1 → B2 → B3 num repositório novo.
- [ ] Fechar a PR #63 quando os gates M01–M17 estiverem verdes na head dela; se não estiverem,
      a branch fica como `PRESERVADO_BRANCH_REMOTA`.
- [ ] Decidir as quatro pendências de segurança/privacidade: e-mails e nome de conta publicados,
      deploy key com escrita, ausência de required checks/reviews em `main`.
- [ ] Só depois: retomar HF-FIRST-01 e, com autorização explícita, reativar automações.

**Nota de 10/12/2026:** os dois primeiros itens deste checklist estão **concluídos** — pacote
copiado e conferido no destino autorizado, bundle 3 existente e cadeia B1 → B2 → B3 provada em
repositório novo. Ver
[13-FECHAMENTO-BK002-DESTINO-2026-12-10.md](../operacao/MKT-BACKUP-01/13-FECHAMENTO-BK002-DESTINO-2026-12-10.md).
O terceiro item também: a PR #63 está mesclada na `main` (`b6b1110c`, "Merge da PR #63 (fechamento
documental MKT-BACKUP-01B)"); os gates M01–M17 não foram reconferidos nesta sessão. O ambiente da
estação foi reconstruído no mesmo dia (ver acima). Restam as decisões de segurança/privacidade, as
variáveis/credenciais do Studio, os trabalhos do Video Studio e a prova de recuperação.

## BK-001 — Fila após a preservação pré-formatação (08/12/2026)

Ordenada por risco de perda, não por conveniência de implementação. **Nenhum item abaixo
autoriza publicar, agendar, implantar ou formatar.**

1. **Decisão do titular: destino independente para o bundle (bloqueia "PRONTO PARA
   FORMATAÇÃO").** `git bundle` de 117.120.269 B, sha256
   `982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96`, 175 refs,
   `bundle verify` = ok, mora só em `<RAIZ>/.workspace/archives/pre-format-2026-12-08/bundle/`.
   Copiar para um meio fora deste computador e conferir o sha256 no destino. Enquanto isso não
   existir, o estado oficial é `PENDENTE DE BACKUP EXTERNO`. **A missão não formata o
   computador.**
2. **Missão de produto seguinte: continuar a HF-FIRST-01** (direção
   [../decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md](../decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md),
   fases em [../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md](../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md)).
   Fase 1 = primeiro fluxo utilizável no Studio (criar/reabrir trabalho, composição nativa,
   preview, validação, exportação autorizada, MP4 sem áudio, narração TXT, manifesto,
   reabertura). **Trabalho apenas planejado não é conclusão.** Não reativar nem expandir a
   automação como prioridade.
3. **Render real de vídeo segue pendente** na estação (janela de 1 clique do titular). Antes de
   culpar o ambiente, aplicar o runbook Windows validado; session desktop interativa é
   pré-requisito, não sugestão.
4. **PRs Draft abertas aguardando revisão humana** (nada foi mesclado por esta missão):
   **#58** R4 primeira campanha (`eb9c826`) e **#59** R4.1 candidato C (`de12835`, empilhada na
   #58); **#51**, **#43**, **#44**, **#45**, **#34**, **#35**, **#31**, **#1** seguem como estão;
   **#30** e **#60** são Dependabot e exigem decisão de supply chain, não merge automático.
5. **R4.2 (`feat/r42-presets-comerciais`, `1b2cdbe`, +50/0 atrás)** continua preservada e não
   integrada: integração só com homologação documental e CI, no ordem da Etapa R (documentação →
   correções comprovadas → continuidade → R4.2 → Video Studio → documental final).
6. **Reconstrução da estação nova** segue os 24 itens de
   [../operacao/RESTAURACAO-POS-FORMATACAO.md](../operacao/RESTAURACAO-POS-FORMATACAO.md)
   (deps, builds, FFmpeg portátil, pin do motor `0.9.103`, variáveis `STUDIO_*` por nome, backup
   de trabalhos do Studio, prova de recuperação). **Não declarar restauração integral sem
   instalar as dependências da nova máquina.**

## I-016F — Fila após o fechamento técnico (05/12/2026)

> **Nota aditiva (05/12/2026, integração):** os itens **1** (revisão/merge da PR),
> **2** (destino do patch — R3) e **7** (encerramento da worktree i015) foram
> **concluídos na mesma tarde de 05/12** por autorização específica do titular:
> PR #56 un-Draft + merge como `8cfaea8a` (CI pré 6/6 e pós-merge 2/2, todo verde
> `attempt=1`, zero reruns); patch preservado sem promoção em
> `<RAIZ>/.workspace/archives/i015/` (re-aplicável) e worktrees `i015`/`i016f`
> removidas com preflight; branches remotas e evidências (dumps, logs) intocadas.
> A fila vigente desta frente passa a ser **3–6**. Detalhe em
> [ESTADO-ATUAL.md](ESTADO-ATUAL.md) §"Integração da PR #56".

O que a missão **já entregou** está em [ESTADO-ATUAL.md](ESTADO-ATUAL.md) §I-016F e no
[relatório final](../auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md). O que fica
à frente, em ordem de dependência:

1. **Revisão humana da PR Draft da I-016F** (branch `docs/i016f-fechamento-homologacao`,
   base `main`). Merge e retirada do Draft exigem autorização do titular; a missão não
   os executa.
2. **R3 — destino do patch temporário do `env.sh`** (worktree i015, sem commit).
   Auditado como **redundante** no caminho de produção (teste `EnvShNativeTempTest`).
   Decisão do titular: manter como evidência ou descartar com autorização explícita.
   Não promover sem necessidade comprovada.
3. **R1 — Chrome em contexto não interativo** permanece não homologado (mecanismo exato
   é hipótese). Se recorrer: instrumentar SessionId/window station/job object antes de
   repetir tentativas; análise dos 6 dumps Crashpad preservados é opcional e exige
   autorização. Regra operacional vigente: servidor em sessão desktop interativa
   ([runbook Windows](../operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md)).
4. **R7 — D5 (P3) e vetor junction** da I-015 seguem abertos (itens 3–4 da fila I-016
   abaixo); correção exige nova frente autorizada.
5. **R5 — governança da `main`** sem required checks/reviews (proteção opção C):
   decisão independente do titular.
6. **R4 — P0 comercial do NS-001** (`/conheca-a-agenda` 404, UTMs que não persistem) e
   aprovação editorial/de marca de qualquer peça: inalterados por esta missão. O vídeo
   demo da D2 é **prova técnica, não campanha aprovada**.
7. **Encerramento eventual da worktree i015** (branch já mesclada): só com autorização,
   preservando/transferindo antes o patch e as evidências dependentes.

## I-016 — Fila após a correção dos P3 (04/12/2026)

> **Nota aditiva (05/12/2026, I-016F):** o item 2 abaixo ("falta apenas a produção
> real") foi **concluído pela investigação D2 de 05/12**: job `e9dbea10e478` completed
> em sessão desktop interativa, MP4 + narração TXT + manifesto validados, ffprobe sem
> faixa de áudio — ver §I-016F do ESTADO-ATUAL e o relatório final. O texto original
> é preservado como registro da rodada de 04/12.

O que a missão **já entregou** está em [ESTADO-ATUAL.md](ESTADO-ATUAL.md) §I-016. O que fica à
frente, em ordem de dependência:

1. **I-016 encerrada e integrada.** A PR #53 foi mesclada pelo titular em 2026-12-04T19:20:22Z
   (merge commit `b30e766`, base `main`, head `codex/i015-homologacao-operacional`), com o CI
   da `main` verde no mesmo SHA: `render real` ubuntu 1h1m51s e windows 46m13s, Astryx verde nos
   dois sistemas. Nada pendente nesta frente; D1 foi reavaliado (item 2) e D5 segue abaixo.
2. **D1 (P1, ambiente) — render HyperFrames.** **Reavaliado em 04/12/2026:** não é bloqueio de
   ambiente. Existe Git Bash portátil em `<RAIZ>/.workspace/tools/gitbash` (`bash.exe` 5.2.37,
   MINGW64, criado em 02/12/2026); com `BASH` apontando para ele, `python tools/video_studio.py
   --check --json` devolve `ready: true`. Falta apenas a produção real: rodar `demo-marca-salao`
   com render HyperFrames — MP4 + narração TXT + `delivery-manifest.json`, com `ffprobe`
   confirmando ausência de faixa de áudio. É produção de mídia e exige autorização do titular.
   O `PATH` local não foi alterado; se a estação quiser dispensar a variável `BASH`, registrar o
   bash portátil no `PATH` do processo da tarefa (nunca permanentemente).
3. **D5 (P3) — lote de exportação vem todo pré-marcado.** `video` e `hyperframes` do mesmo
   perfil entram marcados por padrão no modal "Exportar em lote", com risco de render
   duplicado do mesmo destino. Não foi alterado nesta rodada (fora do escopo autorizado).
4. **Vetor de *junction* como teste de regressão** do `diagnostic_path` — recomendação 5 do
   plano de conclusão da I-015, ainda não executada.
5. **P0 comercial do NS-001** (`/conheca-a-agenda` 404, PR #74 em Draft sem checks, UTMs que
   não persistem) — inalterado por esta missão e continua sendo o bloqueio de ponta a ponta.

## N-003 — Fila de fechamento (02/12/2026)

Missão de finalização sobre a base da PR #40. O que a operação **já entregou** está em
[ESTADO-ATUAL.md](ESTADO-ATUAL.md) §N-003. O que fica à frente, em ordem de dependência:

### Técnica (independente de decisão comercial)

1. **`run_tests.py` precisa reconhecer `REQUIRE_RENDER`** (achado CP-07 §2). Hoje
   `tools/run_tests.py` não define nem encaminha a variável, então `--render` numa estação sem
   FFmpeg acessível pode terminar `ok: true` com a exportação real pulada; o CI não tem essa
   brecha porque fixa `REQUIRE_RENDER=1` no passo de suíte completa
   (`.github/workflows/local-render-validation.yml:163-176`). A mudança é pequena mas **altera a
   semântica do gate local** (pular → falhar) e toca `tools/tests/test_run_tests.py`, que fixa as
   faixas por contrato; por isso foi registrada, não aplicada. Fazer com reexecução do tier
   `--render` na estação que tem FFmpeg.
2. **`failureCode` do perfil em exceção** (achado CP-07 §7). `tools/produce_video.py:390-398`
   copia `profile.get('failureCode')` e o caminho de exceção (`:689-698`) nunca o preenche: o
   JSON sai com `failureCode: null` e a razão apenas em `error` (texto humano). Mapear tipo de
   exceção → código estável (`ASSET_MISSING`, `RENDER_INPUT_INVALID`, `IO_FAILURE`, …) sem
   enfraquecer as mensagens atuais. Exige reexecutar o tier de render para manter a evidência.
3. **A-09 segue aberto, e agora com fronteira clara.** A paridade verificada é **TypeScript ×
   Ajv** (28 arquivos de teste, §3 da
   [auditoria de contratos](../auditorias/AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md)).
   O que falta é o outro lado: um teste que compare o veredito do `tenant_validator` **Python**
   com o Ajv sobre `schemas/brand-kit`/`schemas/guardrails`. A travessa nova `test_10` só impede
   que os schemas saiam do vocabulário que o interpretador Python executa; ela **não** prova
   paridade com o JSON Schema completo.
4. **Pinagem por SHA das 21 ações por tag** (CP-08, §CI). Décima de supply chain, não técnica:
   exige decisão do titular sobre política de atualização de actions.
5. **19 arquivos versionados dentro de `.workspace/`** (CP-08). Estão no Git mas a regra de
   armazenamento diz que `.workspace/` é local e ignorado. Reconciliar exige escolher, por
   arquivo: mover para diretório versionado próprio ou remover do índice — **remover é ação
   destrutiva e precisa de autorização explícita**.

6. **Isolar a loja do Video Studio nos testes do tier `--render`** (achado CP-07 §6). O Studio tem
   uma loja por estação (`<RAIZ>/.workspace/studio/{works,templates,template-creations}`) e
   `tools/tests/test_studio_templates.py:399` assere essa lista **vazia** contra o estado real.
   Qualquer operação manual no Studio entre duas execuções de `--render` pinta o gate de vermelho
   sem regressão — foi o que aconteceu nesta missão (3 templates de probe + 1 work). O `tearDown`
   (`:66-80`) só remove os IDs que o próprio teste registrou.
   **Aplicado em 02/12/2026, na forma (c).** A asserção deixou de depender do estado global: o
   teste agora congela os IDs do depósito antes da captura concorrente e confere, depois da
   exceção, (i) `get_templates(project=…)` vazio — o escopo em que a revisão promovida existiria,
   porque `capture_work_snapshot` grava `project` a partir de `work['project']`
   (`tools/studio_templates.py:105`, filtro em `:191`) — e (ii) o conjunto de IDs do depósito
   inalterado, que pega promoção com projeto errado ou ausente. Prova da desacoplagem: com um
   template decoy `modelo-decoy-sonda` plantado no depósito da estação, a forma antiga
   (`== []`) reprovaria e `test_05` passou (`Ran 1 test in 7,300s / OK`); com o depósito limpo o
   módulo inteiro reexecuta `Ran 6 tests in 71,648s / OK`, zero skip.
   O que **permanece** como endurecimento opcional: `video_studio.Studio(root, …)` deriva a loja
   de `self.root` (`tools/video_studio.py:831`), e `_make_studio` (`:93-99`) passa a ROOT real em
   vez do `tmp_root` que já cria em `setUp` — trocar o argumento é uma linha, mas os testes
   referenciam `platform/examples/projects/*.project.json` por caminho relativo, e é por isso que
   `test_campaign_studio_e2e.py:111` copia a árvore inteira para um tmp antes de apontar o Studio
   para lá. As formas (a) raiz sintética com a cópia que o e2e já faz, ou (b) loja em tmp com
   resolução de projeto contra a ROOT, seguem em aberto; nenhuma delas é necessária para o gate
   voltar a ser confiável.

### Técnica (continuação)

7. **Teto de tempo do render × duração medida — aplicado em 02/12/2026 (`6e8c125`).** O
   `timeout-minutes: 45` que a `3002bca` igualizou nos workflows é **menor que a duração medida do
   próprio job**: 70m29s (Windows, `pull_request`) e 69m50s (Windows, `push`) em `577f63ab`, ambos
   `success` sem teto. Com 45, `ebc07da` fechou o Windows `cancelled` por 3 minutos de folga e
   `86157c5` cancelou **os dois** sistemas. Virou 90, com o piso travado por
   `tools/tests/test_ci_workflows.py` (tier `--fast`) e a tabela de durações em
   [CI-E-PRS.md](../governanca/CI-E-PRS.md) §7.10. **Fechado em CI no head técnico:** a leitura de
   12:54Z deu **`ubuntu-latest · render real` e `windows-latest · render real` ambos `success`** em
   `6e8c125` (40m21s e 58m18s) — o teto de 90 min sustentou a duração real nos dois sistemas, que era
   justamente o defeito. **O que fica aberto:** a conclusão dos runs dos commits só-documentais e o
   evento `pull_request` após o Submit da PR. A cota REST não autenticada chegou a esgotar (§7.12),
   mas a janela seguinte mediu os cinco pushes documentais: **cada um disparou dois jobs de render**,
   todos `in_progress` na leitura. Aplicar a mesma regra (teto acima da duração medida daquele job,
   não uma média) se algum workflow novo for criado. Descoberta da
   mesma varredura: `86157c5` e `6e8c125` **não dispararam** os gates Astryx e de contratos de
   `platform/` (só o de render), porque o filtro `on.push.paths` é avaliado sobre os commits do push
   e esses commits tocaram apenas `tools/tests/**` — ver §7.11 e §B do relatório final.
8. **O runner não nomeia os skips.** `tools/run_tests.py` reporta `skipped` como contagem por grupo
   (`_worker` só faz `len(result.skipped)`), então fechar a conta de um skip exige reexecução
   dirigida com stderr em arquivo — foi o preço da atribuição em CP-07 §6 e §11. Adicionar
   `skipReasons: [{case, reason}]` ao payload é pequeno, aditivo e não muda o veredito; fazer com
   reexecução do tier em que o skip aparece. **O tier `--fast` também tem o seu** (1 skip em 512
   casos, o mesmo em `ebc07da`, `86157c5` e `6e8c125`) e ele **não foi nomeado** nesta janela: os
   módulos correm num único batch, então o tail do JSON não revela o caso.

9. **Igualar o guard de FFmpeg do `test_factory_cli` aos módulos vizinhos.**
   `tools/tests/test_factory_cli.py:95-98` guarda o render binário com
   `shutil.which("ffmpeg") and shutil.which("ffprobe")` apenas, enquanto
   `test_render_local.py:55` e `test_editorial_compose_render.py:48` aceitam também o FFmpeg
   portátil da raiz (`<RAIZ>/.workspace/tools/ffmpeg`). Nesta estação o binário existe mas não está
   no `PATH`, então `test_factory_cli.test_02_render_filtered_by_tenant_and_campaign_writes_report`
   é **um dos dois skips do tier `--render`** com a razão literal
   `ffmpeg/ffprobe indisponiveis nesta estacao; render binario nao executavel`
   (prova em [AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md](../auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md) §11).
   Alinhar o guard é uma linha, mas **muda o que o tier cobre**: passa a executar render binário
   onde hoje não executa, com custo de tempo novo. Fazer com reexecução do tier, não isolado.

9b. **Reconfirmar `--fast` e `--smoke` numa árvore limpa (co-tenância no fechamento da N-003).**
   Entre 09:11 e 09:14 (UTC−3) de 02/12/2026 outra sessão alterou, sem commitar, 11 arquivos de
   `tools/` na mesma worktree `.workspace/worktrees/n003` (`editorial_qa.py`, `factory_cli.py`,
   `preset_runner.py`, `publish_pack.py`, `release_audit.py`, `tenant_validator.py` e cinco
   `tools/tests/*`). As edições **não** foram tocadas pelo fechamento. As contagens dos tiers leves
   batem com a árvore versionada (512 e 443, sem os casos novos daquela sessão), mas a janela do
   `--smoke` foi sobreposta à escrita alheia — reexecutar em tree limpa converte inferência em
   evidência. Detalhe em
   [AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md](../auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md)
   §13 e [RELATORIO-FINAL-N003-2026-12-02.md](../auditorias/RELATORIO-FINAL-N003-2026-12-02.md) §O.

### Humana (trava a v1 comercial, não os itens acima)

10. **Decidir a PR #40**: a head `577f63ab` tem 8/8 checks verdes (reconfirmado na API às 04:53Z de
   02/12/2026, mesmo run/job ids do registro N-002) e `mergeable_state: clean`; o pacote de merge
   está em [PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md](../auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md).
   Merge é decisão do titular; nada nesta operação alterou o estado Draft.
11. **Decidir a NS-001** (A-03): qual objeto é a peça, e o pacote de 5 decisões do
   [PR #74 do `Salao02`](../auditorias/NS-001-PRONTIDAO-COMERCIAL.md) §10 — ler o PR, fazer a CI
   rodar no SHA corrente `41dd4a08` (a head é `[skip actions]`), decidir B2 editorial, decidir
   M1/M3, e só então ready → merge → deploy → conferir 200 → reconfirmar link da bio → publicar.
12. **Homologar a primeira campanha ponta a ponta** (N-001 item 2). Continua sem campanha
   "aprovada para publicação"; os vídeos de demonstração/teste não contam. O plano com as 9 etapas
   está em [RELATORIO-FINAL-N003-2026-12-02.md](../auditorias/RELATORIO-FINAL-N003-2026-12-02.md) §R.
13. **Oito mídias órfãs (A-06)** e as **6 decisões de licenciamento (A-07)** seguem como na fila
   da N-001: nada foi removido, nada foi clarificado por esta operação.

## I-005 — Fila do Video Studio (02/12/2026)

Base: `origin/main` @ `a89604c`. Corrigido **em branch** (`codex/i005-queue-liveness`), sem
merge; detalhe completo em
[../auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md](../auditorias/JOB-PRESO-EM-RUNNING-I005-2026-12-02.md).

1. **Aguardar autorização do titular para integrar a PR Draft da I-005.** A correção do I-22
   está verde na árvore congelada; nenhuma integração foi feita nesta operação.
2. **Decidir se o watchdog de ausência de progresso entra em operação própria.** A I-005 fecha
   o caminho da *exceção*; um travamento sem exceção continua sem liquidação em runtime.
3. **Adotar a guarda de limpeza proposta (§8 do relatório)** antes de qualquer nova rotina de
   limpeza em `.workspace/`: nada de `robocopy /MIR`, verificação de reparse point e
   `git worktree remove` como único caminho para áreas de trabalho.

## N-001 — Fila consolidada pós-integração (01/12/2026)

### Obrigatório antes da v1

1. ~~**Fechar o CI do push da `main` em `f07c1c9a`.**~~ **FEITO (01/12/2026):** 4/4 checks
   `success` na API — Astryx (run `46555396266`) e render real (run `46555396315`, Windows
   concluído 02:45:16Z). Nenhuma correção foi necessária na `main`.
2. **Homologar a primeira campanha real ponta a ponta** no motor vigente (HyperFrames +
   VIDEO CLEAN), com QA, pacote de entrega e revisão humana. Nenhum piloto atual chegou a
   "campanha aprovada para publicação".
3. **Resolver A-03 (destino e CTA da NS-001)** — decisão do titular, não técnica. As alternativas
   **A–D com esforço, risco e impacto comercial** estão na §5 de
   [../auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md](../auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md),
   que também corrige a base de 26/11: hoje existe **PR #74 em rascunho** no `Salao02` (landing +
   atribuição UTM + `registration_completed`), mas **a produção segue com `/conheca-a-agenda` 404** e a
   home não cita "Marca Salão" — falta **revisão humana, merge e deploy**, não desenvolvimento. Antes de
   publicar é preciso dizer **qual** NS-001 (fábrica 6/30,0 s ou revisão Studio Bella 7/47,0 s).

### Estabilização

4. ~~**Onboarding reproduzível (A-08)**~~ **FEITO (01/12/2026, branch N-001):** `python
   tools/video_studio.py --check --json` é o comando único de diagnóstico e passou a reportar duas
   camadas — os 5 `items` que travam o painel e as `advisories` (Python vs piso do CI, Node vs
   `engines.node` dos 4 `package.json` que declaram engines, runtime HyperFrames, FFmpeg portátil do
   workspace e orçamento de `MAX_PATH` em Windows, lendo `core.longpaths` sem nunca escrevê-lo).
   `ensure_video_tools()` em `tools/render_local.py` consultou o `.workspace/tools/ffmpeg` do
   checkout principal: worktree não precisa mais de junction nem de cópia de binários. Runbook,
   evidência local e limitações na seção "Runbook de ambiente" de
   [../guia-painel-video-studio.md](../guia-painel-video-studio.md); contrato coberto por
   `tools/tests/test_studio_readiness.py` (12 casos, faixa `fast`). O que **não** foi feito:
   validação em Linux/macOS nesta estação (ver limitação declarada pela própria advisory).
5. **Licenças e componentes de terceiros (A-07):** **inventário feito (01/12/2026)** em
   [../auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md](../auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md)
   — GSAP 3.15.0 (Standard License, 4 cópias idênticas + 1 divergente), Arimo OFL 1.1, FFmpeg 9.1
   (GPL-3.0+ auto-declarada, checksum não pinado), histogramas dos 4 `package-lock.json` e o gap do
   `skills-lock.json` (22 de 31 skills sem procedência registrada). **Nenhum `THIRD_PARTY_NOTICES` foi
   criado**: ele leria como "clareamento aprovado", e três pontos seguem sem evidência local —
   `@hyperframes/producer` sem campo `license` no lock, a licença do upstream `vtake-skills` (só há
   `NOTICE.md` de atribuição) e a política sobre LGPL (`@img/sharp-libvips-*` opcionais) e MPL
   (`lightningcss`). As 6 decisões numeradas do titular estão na §7 do inventário; a de nomenclatura
   tipográfica (Arial × `"Marca Salão Sans"`) é a que trava a NS-001 comercialmente.
6. **Mídias órfãs (A-06):** oito ocorrências preexistentes classificadas, sem exclusão, até
   decisão do titular. Causa e evidência escritas em
   [../auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md](../auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md):
   o gate só lê `02-reels-shorts/deliveries/<tenant>/<slug>/` e um pacote com manifesto próprio em
   `.workspace/archives/` sempre lê como órfão; há ainda cegueira de extensões
   (`tools/workspace_doctor.py:77`). Pendência do titular: reintegrar #1–#2 ao manifesto, arquivar
   #3–#8 com autorização, e decidir a constante única de extensões (P3 da auditoria de arquitetura).
7. **Paridade do validador de tenants (A-09):** o validador Python auxiliar precisa de teste que
   compare seu veredito com o Ajv/JSON Schema.
8. **required checks (opção A):** só após existir job sempre-executado ou nomes de check
   estáveis; hoje a maioria dos workflows tem filtro de caminhos e travaria PRs documentais.
9. **Padrão `requireSrt` de tenant novo × VIDEO CLEAN (A-15):** `tools/tenant_scaffolder.py:78,84`
   grava `requireSrt: true` e `handoff_bundler.py:554`, `publish_bundler.py:248`,
   `review_dashboard.py:279` assumem `true` por omissão (`publish_pack.py:355` assume `false`),
   enquanto MKT-VIDEO-002 torna o SRT opcional. Decisão do titular: manter o caminho legado
   exigente para tenants novos ou alinhar o padrão a clean. Envolve contrato + gates, por isso
   **não** foi alterado nesta operação. Instrução provisória documentada em
   [../guia-novo-nicho.md](../guia-novo-nicho.md).

### Melhorias pós-v1

- Duplicações de responsabilidade auditadas em
  [../auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md](../auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md):
  os três motores (HyperFrames / VideoRequest-FFmpeg / fábrica legada) convivem por decisão, e a
  verificação de VIDEO CLEAN se repete em **sete fronteiras distintas** — repetição intencional, não
  duplicação a fundir. O que exige proposta + testes de aceitação antes de mexer: `transactional_export`
  sem rollback (P1), paridade Ajv × mini-validador (P2), constante única de extensões de mídia (P3),
  inventário de entry points de render (P4) e `editorial_qa` lendo `captionsMode` (P5). Nada disso foi
  alterado nesta operação.
- Prova H.264 sintética (A-12): permanece **bloqueada** após duas falhas idênticas do Chromium;
  exige evidência ambiental nova, não uma terceira tentativa especulativa.

### Evoluções futuras (recomendar, não implementar)

`AudioPlan`, Temporal de produção, worker dedicado de composição, `contentHash`/canonicalização,
TEMPORAL-04. Nenhuma delas tem autorização aberta; a integração da pilha não as implica.

### Bloqueios externos

- Chromium/alvo do H.264 sintético; APIs pagas (proibidas nesta operação); acesso de leitura ao
  destino real da NS-001 quando a sessão não está autenticada.

### Decisões humanas pendentes

Arial × Arimo · aprovação estética/editorial/comercial das peças v2 e v4 · destino da NS-001 ·
configuração de required checks · remoção de caches legados (B29) · destino das mídias órfãs ·
fusão ou arquivamento das PRs legadas #31, #34, #35, #30 e #39.

## HF-005.9 — fechamento técnico da pilha (30/11/2026)

> **Errata (01/12/2026):** os itens 1, 2 e 6 desta seção estão concluídos — #36, #37 e #38
> foram mescladas na `main` (`3235d838`, `a9b49a43`, `f07c1c9a`) com autorização do titular.
> Permanecem válidos os itens 4 (H.264) e 5 (decisões humanas), reorganizados na seção acima.


Relatório: [../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md).

1. **Push normal da #38 concluído** (`5929b27..950da95`, sem force) e **CI do SHA final
   verde** (8/8 check-runs success). O commit documental final de fechamento tem CI
   próprio; observar até completion sem iniciar execução idêntica.
2. **#36 (`fc6e707`) e #37 (`4255504`) confirmadas:** CI do SHA final verde (10/10 e 6/6
   check-runs success, incluindo render real Windows/Ubuntu). Integração segue pendente de
   aprovação humana.
3. **Prova de cortes no CI Windows da #38: verde no SHA final.** O SHA anterior `5929b27`
   havia falhado na asserção de cor; a correção (renderer FFmpeg explícito + `cwd=ROOT`)
   passou sem remover ou enfraquecer o contrato.
4. **Manter H.264 sintético bloqueado** até haver evidência ambiental nova; não repetir
   uma terceira tentativa especulativa nem declarar incompatibilidade.
5. **Decidir humanamente** as oito mídias órfãs, proteção da `main`/required checks,
   permissões de `video-preview.yml`, pinning de actions/Playwright, notices/locks e
   aprovações estética/editorial/comercial.
6. **Não integrar:** merge na main, auto-merge, rebase, force push, deploy, publicação e
   agendamento continuam fora do escopo.

## HF-005.5 — decisão humana antes de integrar (29/11/2026)

Branch `codex/hyperframes-hardening-hf005` no worktree
`<RAIZ>/.workspace/worktrees/hf005`. Relatório:
[../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md](../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md);
proposta: [../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md](../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md).

**Push já concluído:** normal, sem force, `16e6221..3ecb3ba`; HEAD local = origin. Isso
não autoriza merge nem abertura de PR.

1. **Autorizar (ou recusar) a abertura do PR C** e, se for a via staged, dos PRs A/B.
   Nenhuma PR foi aberta.
2. **Autorizar a ativação de `pull_request`** e/ou um `workflow_dispatch`. O workflow
   atual só tem dispatch e está ausente da branch padrão; a correção mínima está proposta,
   não aplicada.
3. **Executar CI Windows/Ubuntu** no HEAD final e vincular os logs; sem isso não há
   prontidão de integração.
4. **Aprovar visual/editorial/comercialmente** a versão exata; decidir Arial × Arimo e
   revisar licenças para o uso pretendido.
5. **Definir required checks/revisores** na proteção da `main` e autorizar o merge commit
   (não squash), se aprovado.
6. **Não** fazer merge, deploy, publicação, agendamento ou force push sem autorização.
7. **B29:** remoção dos caches legados exige autorização e confirmação de ausência de
   processos ativos; não remover por conta própria.

## HF-005.4 — retomada imediata (29/11/2026)

Branch `codex/hyperframes-hardening-hf005` no worktree
`<RAIZ>/.workspace/worktrees/hf005`. Estado e evidências:
[../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md](../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md).

1. **B28 — CONCLUÍDO:** o Chrome completo do sistema é preferido no Windows; exportação
   única e teste de ciclo do Studio passaram. Não reativar `--no-sandbox` para contornar
   falhas futuras sem novo diagnóstico.
2. **B27 — REVALIDADO:** guarda 5/5 e prova real com B em zero requisições. O CLI direto
   continua sem guarda; não declarar cobertura universal.
3. **Regressão — CONCLUÍDA:** 486/486, 0 falhas, 0 erros, 0 skips, 398,024 s, exit 0.
4. **CI — BLOQUEADO:** workflow só `workflow_dispatch`, ausente da branch padrão; sem
   `gh`/token e sem autorização para PR. Não promover gatilho por conta própria.
5. **B29 — BLOQUEADO:** caches legados fora da raiz; remoção exige autorização e ausência
   de processos ativos.
6. **B04/B05/B06 — PENDENTES:** aprovações visual/editorial/comercial e decisão Arial/Arimo.
7. Não integrar à `main`, não publicar, não agendar e não alterar o MP4/ZIP preservados.

## HF-005.2 — retomada imediata (29/11/2026)

Branch `codex/hyperframes-hardening-hf005` no worktree
`<RAIZ>/.workspace/worktrees/hf005`. Estado e achados:
[../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md](../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md), §16.

1. **HF005-R1 (RIP-02) — CONCLUÍDO:** matriz de rede executada no projeto nativo e no
   gerado; controle positivo 200 e fetch/XHR/CSS/img/script/import/redirect/WS/iframe/
   beacon bloqueados, `forbiddenHits=[]`. O adaptador é o caminho protegido; o CLI direto
   não instala a guarda. Risco residual: loopback/serviços locais permanecem alcançáveis.
2. **HF005-R2 (regressão) — CONCLUÍDO:** 486 testes, 0 falhas, 0 erros, 1 skip, 485/486, exit 0; sem mutação de arquivos canônicos.
3. **B26 — CONCLUÍDO:** cena 4 e cena 1 corrigidas e conferidas nos frames do MP4 final;
   artefato atual em `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4`.
4. **B25 — CONCLUÍDO:** fixtures em `.workspace/tmp`, sem mutar arquivos canônicos.
5. **HF005-R3 — push — CONCLUÍDO:** commits técnicos e documentais enviados sem force; HEAD local = remoto (conferir `git log -1`).
6. **HF005-R4 (P0, humano):** aprovações visual, editorial e comercial da versão exata.
7. **B21:** Ubuntu/GitHub Actions **não executado** nesta estação; não declarar paridade.
8. Não integrar à `main`, não publicar, não agendar e não substituir o MP4 HF-004.1.

## HF-004.2 — retomada em outra estação (28/11/2026)

Branch `codex/hyperframes-creative-hf004` (HEAD documental desta rodada), worktree
`<RAIZ>/.workspace/worktrees/hf004`; continua **sem merge, publicação, agendamento ou
deploy**. Handoff completo em
[CONTINUIDADE-HF004-OUTRA-IDE.md](CONTINUIDADE-HF004-OUTRA-IDE.md) e prompt pronto em
[PROMPT-RETOMADA-HF004.md](PROMPT-RETOMADA-HF004.md). Os três achados da revisão
independente estão detalhados em
[../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md).

1. **Transferir os artefatos locais necessários:** ZIPs, MP4s, contact sheets e logs
   vivem em `.workspace/`, que não sincroniza com o GitHub. Lista com hashes na §J do
   documento de continuidade.
2. **RIP-01 (B17, alta):** reproduzir ou refutar em sandbox o escape por
   symlink/junction de `assertInsideRoot()` **antes** de corrigir; depois testes
   negativos e paridade Windows + Ubuntu, preservando a execução legítima em worktree.
3. **RIP-02 (B18, média) e RIP-03 (B19, baixa):** comprobar a proteção real de rede em
   runtime e a política por protocolo para `data:`/`blob:`.
4. **B20 — licenças:** resgatar a licença por componente e por asset do registry, ou
   marcar explicitamente "não utilizável comercialmente".
5. **B21 — evidência multiplataforma:** rodar as suítes HyperFrames em Ubuntu/GitHub
   Actions; a regressão de 75 testes existente foi executada no Windows.
6. **B22 — integração:** decisão do titular sobre ordem de PRs e escopo de merge entre
   `codex/hyperframes-core-migration` (`75f8ca9`), `codex/hyperframes-creative-hf004` e
   `main`.
7. **Aprovação humana da versão exata:** Reel `058c8827…f7dff`, os cinco PNGs,
   decisão Arial/Arimo e interação visual do Studio quando houver viewport nativo.

## HF-004.1 — fechamento humano e portabilidade (28/11/2026)

Branch `codex/hyperframes-creative-hf004`, worktree
`<RAIZ>/.workspace/worktrees/hf004`; **sem merge, publicação, agendamento ou deploy**.
Estado técnico e evidências em
[../hyperframes-criativo/README.md](../hyperframes-criativo/README.md).

1. **Revisão humana da versão exata:** Reel `058c8827…f7dff`, cinco PNGs finais,
   transição 16 s, legibilidade móvel, UI financeira, CTA, crop e identidade. Gates
   técnicos verdes não substituem as aprovações visual/editorial/commercial, hoje `false`.
2. **Tipografia:** decidir Arial normativa ou exceção humana explícita para Arimo local.
3. **B11 (resolvido):** leitura de subprocesso com `encoding="utf-8", errors="replace"`;
   regressão final sem `UnicodeDecodeError`. Manter a leitura robusta sem mascarar
   falhas reais.
4. **Studio:** repetir o teste visual interativo quando houver viewport nativo visível;
   estrutura, console, rede e E2E backend já passaram.
5. **Pacote final (concluído):** o `hyperframes-hf004-1-campaign-v4-final.zip` foi gerado
   do HEAD commitado com árvore limpa e extraído em isolamento; SHA-256 e veredito da
   versão exata estão em `package-hf004-1-final-verification.json` (`ok=true`).
6. **Git:** conferir commits seletivos e push normal da branch; isso não autoriza merge
   na `main` nem alteração das demais worktrees.

## HF-003.6/HF-003.7 — revisão do pacote definitivo (28/11/2026)

Branch `codex/hyperframes-core-migration`, worktree `<RAIZ>/.workspace/worktrees/hf001`;
**sem merge, publicação, agendamento ou deploy**.

1. **Revisão estética do titular:** abrir o ZIP
   `<RAIZ>/.workspace/worktrees/hf001/.workspace/archives/hyperframes-hf001/hf-piloto-001-revisao-visual-hf0036.zip`
   e extrair em diretório isolado. SHA-256:
   `b7b8d7102f21570a4ba041737df7447f98804ad7c8d661055d9ada82b4cc63d3`.
   O pacote tem 29 entradas, 28 hashes verificados, 23 referências internas e os
   quatro vídeos sem áudio; o reel piloto continua sendo o de **24 s**, não o demo
   de 14 s. A captura visual automatizada não foi obtida por viewport indisponível;
   a aprovação estética não foi declarada.
2. **Decisão do titular:** aceitar ou solicitar ajustes específicos. Não regenerar
   o pacote sem mudança aprovada.
3. **PRs/gate/merge:** continuam pendentes de autorização própria; nada foi
   integrado à `main`.
4. **Exceção de portabilidade:** logs da tarefa foram preservados internamente,
   mas placeholders vazios e temporários operacionais do harness Bash fora da raiz
   não foram removidos por propriedade/estado incertos. Ver
   `.workspace/logs/hf0036/incidente-portabilidade/resumo.json` antes de qualquer
   limpeza adicional.

## Operação Master HF-001 — migração HyperFrames (27/11/2026, CONCLUÍDA na branch)

Branch `codex/hyperframes-core-migration` (worktree `.workspace/worktrees/hf001`),
**sem merge**. **F0–F18 concluídas** (runtime 0.9.103 + skills + documentação +
adaptador + Studio/fila + templates/stills + piloto HF-PILOTO-001 + pacote de
revisão F13 + testes/determinismo + falhas herdadas provadas + gate rascunho +
segurança F17 varrida + F18 entregue). Relatório master A–AD versionado em
[../migracao-hyperframes/RELATORIO-MASTER.md](../migracao-hyperframes/RELATORIO-MASTER.md).
Decisões restantes — **todas do titular** (seção AC do relatório):

1. **F13 — revisão humana:** pacote portátil em
   `<RAIZ>/.workspace/tmp/hf-piloto-001/revisao/review.html` (post, carrossel,
   storyboard, player do reel, comparação NS-001 v2 × HyperFrames (corrigido
   em HF-002: 47 s é Resultado 08, não Op24), relatórios).
   **Nenhuma aprovação estética foi declarada** (o agente não visualiza as
   mídias); a decisão de aceite/ajuste é do titular.
2. **PRs A/B/C/D em rascunho:** mapeados por faixa de commits no EVIDENCIAS
   F18; criação formal bloqueada por `gh` ausente (exit 127) — link manual:
   `https://github.com/Jonatasbottaro/marcasalao-marketing/compare/main...codex/hyperframes-core-migration?expand=1`.
   **Merge somente com autorização do titular.** Nota: o CI dos PRs carrega
   duas falhas herdadas da base (platform `output-plan-examples` introduzida
   pelo Op 24 `f01ed60`; smoke `test_08` ambiental de worktree) — correção
   pertence à linha Op 24–26 (PR #35) ou autorização própria.
3. **Gate rascunho:** decidir a promoção de
   `.github/workflows/hyperframes-validation.yml` de `workflow_dispatch` para
   push/PR (caminhos `renderers/hyperframes/**`, `tools/render_hyperframes*`,
   `tenants/*/frame.md`) na integração.
4. **Reconciliações pós-integração:** `skills-lock.json` v2 (branch) vs v1 não
   rastreado do checkout principal; atualizar `platform/README.md`
   ("nenhum renderizador implementado") quando o adaptador for integrado.

## Operação HF-003.5 — continuidade (28/11/2026, concluída na branch)

Branch `codex/hyperframes-core-migration` (worktree `.workspace/worktrees/hf001`),
**sem merge**. Entregue: prova de concorrência dedicada
(`tools/ci_hyperframes_concurrency_proof.py`), seletor visual **Motor**
(HyperFrames / FFmpeg legado) no `tools/studio/`, `Studio.start_export` honrando o
motor do trabalho, e exportação HyperFrames **comprovada pela interface**
(trabalho `hf005-interface-proof-v2`: manifesto `hyperframes`, `captionsMode: clean`,
h264 1080×1920 30 fps 14,0 s, **0 streams de áudio**, ZIP gerado). Persistência
conferida após reinício do backend. Evidência em
[../migracao-hyperframes/EVIDENCIAS.md](../migracao-hyperframes/EVIDENCIAS.md).

1. **Revisão estética (titular):** segue pendente; o fluxo foi testado
   estruturalmente, sem captura visual (`NATIVE_BROWSER_VIEWPORT_UNAVAILABLE`).
2. **PRs e merge:** nada criado nesta etapa; aguardam autorização (ver seção
   anterior, itens 2–4).
3. **Trabalhos de demonstração** `hf005-interface-proof` (falha
   `TENANT_FILES_MISSING`, tenant `clinica-vital`) e `hf005-interface-proof-v2`
   (sucesso) ficam preservados como evidência; não são campanhas aprovadas.

## Operação Resultado 22 — CI Ubuntu/Windows no novo SHA (27/11/2026)

Correção do pipeline audiovisual (drawtext ausente no FFmpeg 6.1-static do CI
Ubuntu) commitada na branch `feat/ns001-studio-bella-v2` (PR #33, rascunho).
Pendências na ordem:

1. **CI Ubuntu e Windows** no novo SHA: os três testes de composição editorial
   e os gates obrigatórios precisam passar nos dois sistemas.
2. **Revisão editorial da v2.8** pelo titular (player em
   `<RAIZ>/.workspace/tmp/ns001-studio-bella-v28/entrega/review.html`).
3. **Merge do PR #33** somente com autorização explícita do titular.
4. **Publicação manual** somente após aprovação; áudio/narração gerados pelo
   titular fora do editor a partir do TXT.

## VIDEO CLEAN — revisão da v2.8 pelo titular (26/11/2026)

Padrão audiovisual atualizado (MKT-VIDEO-002) e primeira aplicação entregue na
branch `feat/ns001-studio-bella-v2` (PR #33, rascunho). Pendências na ordem:

1. **Revisão editorial da v2.8** pelo titular: player em
   `<RAIZ>/.workspace/tmp/ns001-studio-bella-v28/entrega/review.html`
   (3 MP4, narração TXT, QC; sem SRT no modo clean).
2. **Decisão de aprovação/ajuste** da campanha NS-001 v2.8.
3. **Merge do PR #33** somente com autorização explícita do titular.
4. **Publicação manual** somente após aprovação; áudio/narração gerados pelo
   titular fora do editor a partir do TXT; legendas opcionais no CapCut/Canva
   respeitando as áreas seguras.

## Etapa 1 — estabilização do release: CONCLUÍDA com CI verde (24/11/2026, branch `fix/release-check-portabilidade` @ `6b81d33`)

**CI verde nos dois sistemas** (SHA `6b81d33`): runs [45387139303](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/45387139303) e [45387127507](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/45387127507) — Ubuntu e Windows `success`, 41 steps cada, render obrigatório e provas E2E incluídos. **Release local completo (com TypeScript): 9/9 gates ok, exit 0.** PR #29 segue em rascunho aguardando revisão/integração do titular.

Correções pós-23/11: `7615c63` (test_09 do derivative_formats portátil, resolveu step 10) e `6b81d33` (fixture do E2E do Studio copia `tenants/`+`schemas/`+acervo editorial; preflight deixava de bloquear com "nenhum tenant disponivel"). Detalhe e evidências em [ESTADO-ATUAL.md](ESTADO-ATUAL.md) e [HANDOFF.md](HANDOFF.md).

### Registro de 23/11/2026 (gate 8, commit `de91076`)

**9/9 gates do `release_check.py --skip-ts --json` aprovados** (23/11/2026, PATH estilo runner com ffmpeg real), exit code 0:
1. higiene_git — OK
2. typescript — skipped (build/test TypeScript é etapa separada do CI)
3. tenant_validator (5 tenants) — OK
4. editorial_qa (7 lentes) — OK
5. workspace_doctor — OK (ffmpeg/ffprobe origem "PATH", 0 erros)
6. release_audit (8 domínios) — OK
7. bundling (0 bundles, não reprova) — OK
8. unit_tests `--fast` — **456 passed, 0 failed, 0 errors, 0 skipped**
9. e2e — OK

**Correções do commit `de91076` (posterior a `1149a03`):** gate 8 reprovava no CI (Ubuntu + Windows, run `45242091211`) por `test_09_ffmpeg_ausente` — o filtro de PATH por nome de pasta só isolava o binário portátil da estação, não o ffmpeg do runner (instalado via PATH em diretório `bin`). Corrigido: `test_09` remove do PATH apenas a entrada que expõe o ffmpeg real; `test_25` usa descoberta efetiva (PATH/portátil) e falha com `REQUIRE_RENDER=1` sem ffprobe; `test_executive_summary.test_23` usa sandbox sem apagar `.workspace/reports/` compartilhado; `test_release_audit` 25/26 e `test_run_tests.test_17` usam fixtures sintéticas de archives (sem skip de acervo local). Detalhe em [ESTADO-ATUAL.md](ESTADO-ATUAL.md).

**Pendente (resolvido em 24/11/2026):** os runs `45257399186`/`45257382687` (SHA `de91076`) falharam no step 10 (`test_derivative_formats.test_09` dependente de acervo local) — corrigido em `7615c63`; CI verde confirmado em `6b81d33` (ver topo). PR #29 segue em rascunho (https://github.com/Jonatasbottaro/marcasalao-marketing/pull/29) aguardando revisão/integração do titular.

## Etapa 2 — Homologação real da campanha NS-001 (planejamento; não executar nesta rodada)

Registro de continuidade para a próxima fase. **Não produzir nem publicar a campanha agora;** apenas deixar o plano de retomada claro. Diagnóstico de prontidão somente-leitura (24/11/2026) em `.workspace/logs/pr29-finalizacao/diagnostico-ns001-etapa2.md` (local): briefing v0.3 em validação, roteiro rascunho editorial, capturas fixture técnica, UTMs `aguardando_aprovacao_titular`, SRT/narração NS-001 ausentes em `04-legendas/`, nada autorizado para gravação/publicação. Verificações necessárias:

- **Briefing e proposta de valor:** reler o briefing da NS-001 e confirmar proposta de valor, público e diferenciais.
- **Hooks e roteiros finais:** revisar hooks e roteiros aprovados; conferir aderência à política editorial.
- **Capturas reais e atualizadas do produto:** validar que as capturas usadas são reais e atuais.
- **CTA e destino:** confirmar CTA por rede e destino (site oficial `https://marcasalao.com.br`; Facebook com URL completa na legenda; Instagram "link na bio" somente confirmado).
- **Links com UTM:** conferir matriz UTM consolidada e URLs por canal.
- **Narração separada (VIDEO CLEAN, 26/11/2026):** entregar texto de narração em `04-legendas/` (PT-BR, por cenas e tempos); vídeo sem áudio (`-an`, 0 faixas) e **sem legendas queimadas/SRT por padrão** — `.srt` somente por pedido expresso ou campanha legada (decisão `docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md`; opção `--clean` no caminho VideoRequest).
- **Formatos Instagram, Facebook e YouTube:** conferir formatos e durações.
- **Revisão editorial:** rodar `editorial_qa --strict` e revisão humana.
- **Geração dos vídeos:** render real com FFmpeg/FFprobe (descoberta portátil) e inspeção de metadados.
- **Conferência do pacote de entrega:** `delivery_verify`, hashes e artefatos.
- **Aprovação explícita do titular antes de qualquer publicação.**

---

## Fechamento P1 de código — 22/11/2026 (branch `fix/release-gates-p1-2026-11-22`)

Concluídos e medidos nesta branch (base `05ca7fa`, commit de código `7572c77`);
detalhes e resultado literal dos gates em
[ESTADO-ATUAL.md](ESTADO-ATUAL.md) ("Fechamento dos bloqueios P1 de código"):

1. **Gate 7 (`bundling`)** — `verify_all_bundles` + CLI `verify --all`; gate
   invoca o modo correto. *Fechado, executado.*
2. **E2E 8 domínios** — expectativa `{"ok": 8, ...}` com `strict=True`; sandbox
   compartilhado para evitar MAX_PATH. *Fechado, executado (5/5, 8/8 strict).*
3. **Scaffolder fail-closed com rollback** — validação pós-gravação, rollback
   sem tocar tenants preexistentes, dry-run com pré-validação fiel. *Fechado,
   executado (15/15).*

**Resultado:** `python tools/release_check.py --json` → exit 0, 9/9 gates ok, em
22/11/2026 na worktree `fix-p1`. **Integração na `main` pendente de autorização
própria** (merge/PR); até lá, a `main` continua com os gates vermelhos pelos
mesmos motivos.

**Permanecem abertos (não eram escopo desta rodada):** backlog P2/P3 da
consolidação documental (branch `docs/alinhamento-doc-2026-11-22`), incluindo o
escopo misto de `capacityStatus` em `executive_summary`, os testes órfãos do
guard ComfyUI/Postiz, o workflow `video-preview.yml` morto em push, a proposta
de verificação documental no CI e a limpeza autorizada de `.workspace/tmp`.
A faixa `--render` e o CI remoto seguem sem medição nesta rodada.
## Backlog consolidado da auditoria de 22/11/2026 — propostas, não implementações

Lista aditiva da consolidação documental de 22/11/2026, derivada de
[../auditorias/AUDITORIA-PROJETO-2026-11-22.md](../auditorias/AUDITORIA-PROJETO-2026-11-22.md)
e reconferida por leitura de código na base `main` @ `05ca7fa`. **Nenhum item foi
implementado.** Cada item que toca código, teste ou CI exige autorização própria; itens
documentais já executados nesta consolidação estão marcados.

**P1 — gates e regras permanentes**
> **Nota de 22/11/2026:** os itens 1–3 do P1 abaixo foram fechados pela branch
> `fix/release-gates-p1-2026-11-22` (commits `7572c77` e `181cb20`), com gates 9/9
> medidos; ver a seção 'Fechamento P1 de código' acima e o ESTADO-ATUAL.

1. **Corrigir o gate 7 (`bundling`) do `release_check`:** `tools/release_check.py:229-234`
   chama `publish_bundler.py verify` sem `--bundle`, o que é erro de uso (exit 2) e reprova o
   gate em qualquer estação, impedindo os gates 8 e 9 de rodarem. Medido em 22/11/2026 na
   base `7e3d710`. Aceite: `release_check --skip-ts` avançando além do gate 7 em execução
   identificada por SHA/data. *(código)*
2. Atualizar `tests/e2e/test_factory_e2e.py:185,367` para 8 domínios e rodar o gate 9
   isolado; hoje a expectativa de 7 domínios é obsoleta desde `cd2f8ed` (21/11). Aceite:
   `release_check` gate 9 verde em execução identificada por SHA/data. *(código/teste)*
3. Tornar `tenant_scaffolder.py` fail-closed: validar antes de gravar, rollback em falha,
   `ok` derivado da validação, timing de cenas coerente com `format.duration`, remover
   código morto e docstring que promete artefatos não gravados. *(código)*
4. Confinar `tools/tests/test_tenant_scaffolder.py` a `<RAIZ>/.workspace/tmp/` (`mkdtemp`
   com `dir=`) e remover `os.chdir("/")`; redirecionar para sandbox os builds de
   `test_review_dashboard.py` e `test_campaign_calendar.py` que hoje escrevem em
   `05-review-portal/` e `04-legendas/` na raiz real. *(testes)*
5. Commitar/integrar, com autorização própria, a branch documental
   `docs/consolidacao-documental-2026-11-22` (worktree `.workspace/worktrees/consol-doc`).

**P2 — números que orientam decisão**
5. Unificar escopo do `capacityStatus` (global ou por tenant, nunca misturado) e corrigir
   `current.totalSlotsEstimate`/`slotsPerWeekAvg` alimentados com total simulado
   (`tools/campaign_calendar.py:576-577,618-619`); adicionar asserts de valor. *(código)*
6. Calcular fadiga/benchmarks por tenant ou rotular explicitamente como global
   (`tools/utm_report_importer.py:855-888`); rotular `impressions/clicks/ctr` como sessões
   web; corrigir docstring do sinal do z (:527) e mensagem de amostra mínima (:613-616).
   *(código)*
7. Default de semanas do calendário derivado do acervo, ou documentar `--weeks 7`
   (`WEEKS_DEFAULT=4` falha com 14 campanhas). *(código ou doc; doc já corrigido)*
8. Quarentena ou correção de `tools/edit_link_reel.py` (faixa AAC silenciosa, `shell=True`,
   FFmpeg fora do projeto, escrita em `scratch/`). *(código)*
9. Decidir escopo do guard Postiz para tipos não-draft e ligar os testes órfãos de
   `marcas/marcasalao/comfyui/{guard_tests,tests}/` a algum gate; documentar o requisito de
   estação Linux. *(decisão + código)*

**P3 — higiene e documentação**
10. Regenerar os índices `tenants/*/campaigns/README.md` (listam subconjunto das campanhas).
    *(doc de contrato; tarefa própria)*
11. Completar o bloco de `.git/info/exclude` portável no guia de novo nicho (proposta
    documentada em `docs/guia-novo-nicho.md`; aplicação por estação exige decisão).
12. Limpeza autorizada de `.workspace/tmp` (426 MB nesta estação) e works demo; rebuild de
    portal e relatórios executivos após a Etapa 14. *(exige autorização; não feito)*
13. Documentar determinismo por tipo de ZIP e limites de render nos guias (parcialmente
    feito nesta consolidação); decidir constante de marca no núcleo TS
    (`AUDIO_PERMITTED_TENANTS`) e destino da ponte de tenant policy sem consumidor.
14. Revisar uso público da captura NS-001 que mostra marca de instância E2E ("Meu Salão").
    *(decisão editorial do titular)*

**Já executado nesta consolidação (documental):** entrada central `docs/README.md`;
governança (`DOCUMENTACAO.md`, `MAPA-DOCUMENTAL.md`); correção de contagens/comandos em
`README.md`, `docs/arquitetura-fabrica.md`, `docs/guia-operacional-titular.md`; banners de
classificação histórica em `contexto_projeto*.md`, `docs/decisoes/*` e
`docs/planejamento/TEMPORAL-*`; atualização de contexto/handoff.

**Itens que exigem autorização explícita do titular:** qualquer commit/push/integração;
execução de gates/testes de render; limpeza de `.workspace/`; publicação, agendamento ou
rascunhos; produção de mídia real; deploy; nova fatia de TEMPORAL-02.

---

Antes de escolher uma tarefa, reconfira [ESTADO-ATUAL.md](ESTADO-ATUAL.md), a main remota e as PRs. A lista abaixo organiza trabalho possível; não autoriza produção, publicação ou a execução automática de todas as etapas.

A **regra permanente de armazenamento** em [AGENTS.md](../../AGENTS.md) é normativa para toda tarefa: a raiz oficial é o próprio checkout principal (`<RAIZ>` = `git rev-parse --show-toplevel`, qualquer que seja o caminho nesta estação), artefatos auxiliares somente em `.workspace/` por categoria e tarefa, validação de contenção antes de criar arquivo, limpeza ao final e handoff com confirmação textual. A orientação de segurança de worktrees (conferir sessão ativa, `git worktree move`/`remove`, nunca `rm -rf` em worktree registrada, autorização do titular para mover ou remover) faz parte dessa regra.

**O invariante são os arquivos, não o caminho.** O projeto está em mais de um computador e pode ser aberto por IDEs diferentes, cada um com sua pasta local. O que precisa estar idêntico e atualizado em todas as estações são os arquivos versionados, alinhados por Git: atualizar com `fetch`/`pull --ff-only` antes de trabalhar, commitar e enviar o que for permanente ao terminar, nunca alinhar por cópia manual de pastas ou sincronizador de nuvem, e não padronizar caminhos entre máquinas. `.workspace/` é local e não sincroniza — evidência que precise existir em outra estação deve ser versionada. Se um documento recebido afirmar uma raiz que não existe nesta estação ou proibir o diretório onde o checkout está, interromper e pedir decisão ao titular; não realocar por conta própria.

Para as próximas rodadas, o titular prefere agrupar código, integração, testes e documentação de um mesmo resultado em um prompt de entrega. Inclua os pontos de verificação dentro da execução e preserve o escopo de autorização de cada etapa.

## Gate de render da Etapa 6 — concluído em 21/11/2026

O GitHub Actions aprovou o commit `9a800d1` no Windows e no Ubuntu, com a suíte Python de render obrigatório, a prova de `TextOverlayPlan` (`--text-overlays`) e a prova HTTP de clipes na porta `8808`. Consulte o [run 44904714554](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/44904714554). A estabilização dos gates está concluída. Nas próximas alterações que afetem render ou Studio, acompanhe o resultado do workflow no SHA correspondente.

## 1. Deliberar sobre a próxima fatia de TEMPORAL-02

> Manter o projeto bloqueado ou autorizar uma próxima fatia específica de TEMPORAL-02, com escopo delimitado pelo titular. A ratificação da fatia Workflow foi registrada em 11/11/2026 e não autoriza nenhuma fatia posterior.

A main conferida em 11/11/2026 está em `2c409676e58e4e118d865821b9a0cbdd93a22364`. O último commit técnico do núcleo é `d5761b1f37d1a5b5e55e2f1b7422c969e6194957`, com R001 e BeatPlan v1 integrados. Os seis commits posteriores atualizam documentação e governança. A limpeza de 14 branches remotas autorizada pelo titular ficou registrada em `3c44ae4`. A PR #1 (`codex/ai-memory-integration`) é a única aberta na leitura. Em 12/11/2026 o piloto técnico local R002 (vídeo sem áudio, fora do núcleo) foi integrado pelo merge `b7ed1d9bbf397f5e9f14bfddc62c67aa0d4f5cf9` com o corretivo `0ac4bde8e5096ecdf4913a48ad453e066346b213`; não altera `platform/`, `orchestration/` nem os bloqueios abaixo. Também em 12/11/2026 a **execução local de TEMPORAL-02** (cliente, Worker local, CLIs, replay formal e gate Elephant–Goldfish, em `orchestration/temporal/`) foi integrada pelo merge `5376890974d4baf49b341297a9b7b0071a680dc6` a partir de `codex/temporal-02-execucao-local` (`63d04d5`), por pedido explícito do titular; escopo estritamente local, sem alterar os bloqueios de produção abaixo. Ainda em 12/11/2026, o **segundo consumidor real (Multitrack Hub) e os casos de pipeline** foram integrados pelo fast-forward `f8ad1ea..36551ded3e34520a4e7da3c07ee413b19020956b` a partir de `codex/multitrack-pipeline-consumer`, por autorização explícita do titular em entrega multiprojeto; escopo estritamente interno à `platform`, sem alterar os bloqueios abaixo. Na mesma data, o **CreativeExecutionPackage v1** (pacote técnico de execução derivado do pipeline válido, com CLI transacional `content:build-execution-packages`) foi integrado pelo merge commit `dbf4d31c9f0882827f9fdf9bb79f18f00b3d092d` a partir de `codex/creative-execution-package-v1`, por autorização explícita do titular; o pacote não executa nada e não altera os bloqueios abaixo. Ainda em 12/11/2026, o **executor local simulado v1** (consome o pacote e produz somente plano, eventos, relatório, artefatos textuais simulados e hashes, com CLI `content:simulate-execution`) foi integrado pelo merge commit `2824728300f20c89fe02717e29130895996ae85b` a partir de `codex/simulated-execution-runner-v1`, por autorização explícita do titular; o adaptador `simulation` não é renderer, não produz mídia e não altera os bloqueios abaixo. Na sequência, o **primeiro adaptador de render local de prova** foi integrado pelo merge commit `5be61b8cb3c1894088aae950a81469633447c45f` (com workflow de render real em CI nos dois sistemas operacionais), e o **pipeline local de renderização a partir de casos** (`tools/render_pipeline.py`) foi implementado e integrado com prévia (`--plan-only`), render e2e com pacote canônico gerado em memória, promoção atômica com manifesto de entrega versionado (`delivery-manifest.json`), 18 testes dedicados e CI de render real atualizado.

- **TEMPORAL-02-01**: fronteira pública mínima da `platform`, integrada em `f202377fac721aff1d4143a2598f76c03062f0ac`;
- **TEMPORAL-02-02**: `CompositionValidationWorkflowInput` e preflight local, integrados em `29b40783320360350e59a13e39f49a60d2308507`;
- **TEMPORAL-02-03**: Activity real [`validateCompositionActivity`](../../orchestration/temporal/src/activities/composition-validation-activity.ts), integrada em `db84270ad3e51eecb0b562fcdf3a7e36941288ab`, com ratificação estrita registrada em `8f94e0205b470b46da918d78f8136fafa9a2286a`;
- **Fatia Workflow**: [`validateCompositionWorkflow`](../../orchestration/temporal/src/workflows/composition-validation-workflow.ts), [`CompositionValidationWorkflowResult`](../../orchestration/temporal/src/workflows/composition-validation-result.ts), [classificador de falhas](../../orchestration/temporal/src/workflows/composition-validation-failure-classifier.ts) e Retry Policy canônica do PRD integrados e homologados tecnicamente em `f5842107a0f307b4cc208c15fc4509c6d7d31f72`, com ratificação do titular registrada em 11/11/2026;
- **BeatPlan v1 interno**: [`beat-plan-contract.ts`](../../platform/src/beat-plan-contract.ts), [`beat-plan.schema.json`](../../platform/schemas/beat-plan.schema.json), `BeatPlanValidationReport` em [`validation-report.ts`](../../platform/src/validation-report.ts), [`validate-beat-plan.ts`](../../platform/src/validate-beat-plan.ts), [`validate-beat-plan-cli.ts`](../../platform/src/validate-beat-plan-cli.ts) e [dois exemplos](../../platform/examples/beat-plans/), reconciliados em `7d919fc208ac4dfeebe5b0b65a959171e5f093f2` e integrados pelo merge `d5761b1f37d1a5b5e55e2f1b7422c969e6194957`. Integração **técnica e interna**: não amplia a API pública, não se combina com OutputPlan e não entra no Temporal.

A evidência da fatia Workflow é de **17 testes novos, 162 testes aprovados, zero falhas, zero ignorados e repetibilidade 7/7**, exclusivamente em `f584210`. O CI da [branch técnica, run 42950735743](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42950735743), e da [main nesse SHA, run 42953193438](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/42953193438), está verde em Ubuntu e Windows, Node 22. Não são testes dos HEADs posteriores `e86f3c9`, `d5761b1`, `c50dc86`, `9908f3b` e `79fd5da` nem foram repetidos nesta atualização documental. As evidências anteriores de cada fatia e os limites estão em [ESTADO-ATUAL.md](ESTADO-ATUAL.md) e no [README do Temporal](../../orchestration/temporal/README.md).

A evidência do BeatPlan v1 é de **626 testes aprovados, zero falhas e zero skips** na matriz de quatro ambientes — Ubuntu Node 22, Ubuntu Node 24, Windows Node 22 e Windows Node 24 —, com CI da [branch reconciliada, run 43034990448](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43034990448), em `7d919fc`, e da [main, run 43099977731](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43099977731), em `d5761b1`. Esses números pertencem a esses commits e não devem ser atribuídos a um commit documental posterior. O detalhe por componente, as regras e as fronteiras estão em [ESTADO-ATUAL.md](ESTADO-ATUAL.md) e no [README da platform](../../platform/README.md).

A fatia Workflow de TEMPORAL-02 está tecnicamente integrada e homologada no commit `f584210` e **ratificada pelo titular em 11/11/2026**. A ratificação abrange exclusivamente `validateCompositionWorkflow`, `CompositionValidationWorkflowResult`, `classifyCompositionActivityFailure`, a chamada tipada de `validateCompositionActivity`, os resultados `valid`, `invalid` e `failed`, a Retry Policy canônica do PRD, a classificação sanitizada de falhas, os testes puros, os testes de fronteira e os testes com `TestWorkflowEnvironment`, o Worker efêmero usado exclusivamente nos testes e o CI verde em Ubuntu e Windows, Node 22.

A ratificação não aprova o PRD completo e não autoriza nova implementação. Nada fora dessa lista foi ratificado: cliente Temporal de validação, Worker de produção, `workflow.start` da aplicação, Workflow ID e suas políticas, colisão, `contentHash`, replay formal e o gate Elephant–Goldfish seguem bloqueados, como abaixo.

O [PRD de TEMPORAL-02](../planejamento/TEMPORAL-02-validacao-de-composition.md) permanece formalmente em revisão, sem aprovação global. TEMPORAL-02 não está concluído integralmente, e nenhuma implementação posterior foi autorizada. Não reimplementar o Workflow já integrado nem definir antecipadamente qual será a próxima fatia.

Continuam estritamente bloqueados até autorização específica:

- Worker de produção dedicado à composição;
- cliente Temporal de validação;
- `workflow.start` da aplicação;
- Workflow ID de composição;
- `WorkflowIdReusePolicy` e `WorkflowIdConflictPolicy` de composição;
- colisão de Workflow ID;
- replay formal;
- gate Elephant–Goldfish de TEMPORAL-02;
- integração final completa de TEMPORAL-02;
- combinação BeatPlan × OutputPlan;
- combinação de OutputPlan e outros planos no Temporal;
- renderização de campanha real e adaptadores de fornecedores externos;
- `AudioPlan` e `RenderPlan`; (`VisualAnchor` v1, `VisualStyle` v1 e `AssetManifest` v1 integrados apenas no pipeline local, na biblioteca de mídia do Studio e em contratos internos da `platform`, sem entrar no Temporal);
- mídia;
- fornecedores;
- TEMPORAL-04;
- deploy.

Worker efêmero, cliente, `workflow.start` e IDs usados nos testes desta fatia não são implementação desses componentes na aplicação. Replay formal não foi executado nem aprovado, e o gate Elephant–Goldfish de TEMPORAL-01 não vale como aprovação de TEMPORAL-02. `contentHash` continua fora de TEMPORAL-02.

As pré-condições técnicas já cumpridas — fronteira pública, input/preflight, Activity ratificada, Workflow ratificado em escopo estrito, Retry Policy exercitada e núcleo sem dependência Temporal — não substituem a decisão de governança. A ratificação da fatia Workflow não abre autorização automática: qualquer próxima implementação exige decisão separada do titular, com escopo explícito.

## 2. Validação consolidada do pipeline criativo e combinação no Temporal

> A validação consolidada local do pipeline criativo foi autorizada, implementada e integrada na main pelo merge `c461a3ca11e51ffe7082f7b11661632c0024def0` em 12/11/2026. A combinação permanece estritamente local e interna à `platform`, sem integrar ao Temporal.

A combinação LOCAL e determinística entre os contratos foi concluída com sucesso:

- `validateContentPipeline(input)` unifica em uma única execução `ProjectManifest` → `Composition` → `OutputPlan` → compatibilidade `Composition × OutputPlan` → `BeatPlan`;
- Contrato estruturado `ContentPipelineValidationReport` com discriminative union `ContentPipelineStageResult`, DAG de dependências estrito e tratamento aditivo de warnings;
- CLI interna `content:validate-pipeline` com flags `--project`, `--composition`, `--output-plan`, `--beat-plan` e `--json`;
- Fixtures integradas em `platform/examples/pipelines/`;
- 651 testes na platform com CI verde em Ubuntu e Windows × Node 22 e 24.

O que permanece bloqueado e requer deliberação explícita do titular:

- Uso dessa combinação ou de qualquer outro agregador dentro do Temporal;
- Criação de Workflow, Activity ou Worker Temporal para o pipeline consolidado;
- TEMPORAL-04;
- Renderização, adaptadores, geração de vídeo, imagem ou áudio;
- Mídia, fornecedores e deploy.

## 3. Provar o segundo consumidor real — concluído em 12/11/2026

> A prova do segundo consumidor real foi autorizada, implementada e integrada na main pelo fast-forward `f8ad1ea..36551ded3e34520a4e7da3c07ee413b19020956b` em 12/11/2026, a partir da branch `codex/multitrack-pipeline-consumer`. Detalhe e evidências em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), seção Segundo consumidor real — Multitrack Hub e casos de pipeline.

Critérios de conclusão atendidos:

- o mesmo núcleo valida os dois consumidores (Marca Salão e Multitrack Hub) sem condicionais de marca — a varredura de independência de marca do núcleo foi estendida e proíbe também referências à Multitrack Hub em `platform/src` e `platform/schemas`;
- tema, domínio, assets, CTA e políticas são dados do projeto: as fixtures da Multitrack Hub declaram `brandTheme`, `assetRoot`, allowlist e políticas próprios, e o núcleo apenas os valida;
- as configurações não inventam funcionalidades nem importam autorizações de outra marca: as fixtures são técnicas e fictícias, não reutilizam campanha publicada nem credenciais/ids externos, e `valid: true` não concede autorização editorial;
- os fluxos de produção existentes da Multitrack Hub em `marcas/multitrackhub/` continuam identificados como integrações separadas e não foram alterados.

A fixture genérica (`fixture-project`) permanece para testar variações de idioma e formato. Trabalho possível remanescente, não autorizado por esta integração: novos casos de pipeline para outros formatos/perfis, evolução do contrato de caso e qualquer consumo do agregador pelo Temporal (bloqueado).

## 4. Piloto mínimo de composição com títulos editáveis e estilos visuais — concluído em 13/11/2026

> O piloto mínimo de composição com títulos editáveis e estilos visuais reutilizáveis foi autorizado, implementado e integrado via opções `--text-overlays <plano.json>` e `--visual-style <estilo.json>` na CLI `tools/render_pipeline.py`. Detalhes e evidências em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), seções Piloto de composição com títulos editáveis e Estilos visuais reutilizáveis, e em [tools/render/README.md](../../tools/render/README.md).

Critérios de conclusão atendidos:
- **Reaproveitamento do visual**: corrigir ou revisar o título textual na sobreposição ou alterar o estilo visual não exige regenerar nem alterar os assets visuais, o pacote canônico de execução, a legenda sincronizada `.srt` ou o roteiro de narração `.txt`;
- **Origem única e contratos**: `TextOverlayPlan` v1 e `VisualStyle` v1 com validação pura na `platform` e espelhos draft-07 (`platform/schemas/text-overlay-plan.schema.json` e `platform/schemas/visual-style.schema.json`), com intervalos derivados do `CreativeExecutionPackage` canônico e estilo desacoplado de `caseId` (compartilhável entre Marca Salão e Multitrack Hub);
- **Posicionamento e renderização**: títulos aplicados na região superior do quadro com cores hexadecimais convertidas para ASS, fonte configurável e margens superior e horizontais protegidas, preservando as legendas inferiores;
- **Política de áudio e inspeção**: MP4 gerado estritamente sem áudio (`-an`, 0 faixas de áudio), inspecionado e validado via FFprobe;
- **Transacionalidade e rastreabilidade**: promoção atômica, lock com revalidação de colisão sob disputa de destino vazio, e manifesto versionado `delivery-manifest.json` com caminhos, tamanhos e SHA-256 recalculados na leitura direta dos arquivos promovidos (incluindo `textOverlayPlan` mesmo com `overlays: []` e `visualStyle`);
- **Prova visual automatizada**: testes de regressão e inspeção comparativa de quadros (MAE) comprovando isolamento da alteração na região superior tanto na troca de texto quanto na troca de estilo visual.

## 4b. Inventário de mídia de ponta a ponta (`AssetManifest` v1) — concluído em 13/11/2026

> O inventário de mídia de ponta a ponta foi autorizado, implementado e integrado via `tools/prepare_asset_manifest.py`, `--asset-manifest <inventario.json>` e `--check-assets` em `tools/render_pipeline.py`, mantendo retrocompatibilidade integral de `--assets`. Detalhes e evidências em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), seção Inventário de mídia de ponta a ponta (AssetManifest v1), e em [tools/render/README.md](../../tools/render/README.md).

Critérios de conclusão atendidos:
- **Montagem e deduplicação (`prepare_asset_manifest.py`)**: converte associação existente em inventário canônico, deduplica arquivos físicos repetidos, calcula tamanho em bytes e SHA-256 e registra `origin` e `license` (padrão `pending`), preservando os arquivos de origem intactos;
- **Prévia (`--plan-only --asset-manifest`)**: valida referências do inventário e exibe os vínculos na ordem da timeline sem ler mídias nem exigir FFmpeg;
- **Verificação prévia (`--check-assets`)**: verifica contenção na raiz, bytes, SHA-256, dimensões e compatibilidade de duração de vídeo via FFprobe exatamente uma vez por asset único, sem criar diretório de saída;
- **Render e rastreabilidade (`--asset-manifest --output-dir`)**: copia e revalida os bytes verificados em staging (`verified-assets/`), combina com `--text-overlays` e `--visual-style`, gera MP4 sem áudio (`-an`), legendas queimadas, `.srt` e narração `.txt` separados, promove `*-asset-manifest.json` e registra no `delivery-manifest.json` e relatório de execução;
- **Falha segura antes do FFmpeg**: adulteração de byte (`ASSET_HASH_MISMATCH`), arquivo ausente/corrompido, vídeo curto (`ASSET_VIDEO_TOO_SHORT`) e falhas de promoção preservam integralmente entregas anteriores.

Continua bloqueado até deliberação específica: produção de campanhas reais, fornecedores, áudio/TTS, Temporal e deploy.

## 4c. Produção de vídeo por entrada única (`VideoRequest` v1 + `tools/produce_video.py`) — concluído em 13/11/2026

> O titular autorizou em 13/11/2026 uma entrega completa: descrever as cenas em um JSON, conferir a prévia e exportar o vídeo para os perfis escolhidos, com implementação, testes, render de prova, CI e documentação na mesma rodada, e integração à main após os gates. **Integrada na main pelo merge commit `2ba0ee010a24a6183a57e0d67d2214228b033aa3`** (branch `codex/produce-video-single-input-v1`). Detalhes e comandos em [tools/produce/README.md](../../tools/produce/README.md) e [tools/render/README.md](../../tools/render/README.md), seção Produção por entrada única.

Critérios de conclusão atendidos:
- **Entrada única**: contrato `VideoRequest` v1 puro (`platform/src/video-request-contract.ts`, `validate-video-request.ts`, espelho draft-07 `video-request.schema.json` com paridade Ajv) e compilador puro `compile-video-request.ts` que deriva `Composition`, `BeatPlan`, `OutputPlan`, `CreativeExecutionPackage`, associação de mídia e títulos por perfil, resolvendo cada perfil apenas pelo catálogo (`resolveOutputPlan`), respeitando a allowlist do projeto e validando pelo pipeline canônico; casos gerados como rascunhos editoriais;
- **Prévia** (`--plan-only`): perfis resolvidos, duração total, tempos por cena, mídias necessárias e avisos, sem FFmpeg e sem gravação;
- **Exportação**: `tools/produce_video.py` prepara e verifica o `AssetManifest` por perfil (origem/licença por material via `build_asset_manifest_from_registry`) e chama o pipeline local existente; um único pedido gera os três destinos (`instagram-reels-video`, `facebook-reels-video`, `youtube-shorts`) em 9:16 a 30 fps, MP4 sem áudio, SRT e narração TXT;
- **Revisão e recuperação**: `--profile` reexporta um perfil após corrigir cena ou título com promoção transacional; falha de um perfil preserva a entrega anterior e não impede os demais; `index.json` verificável com caminhos válidos após a limpeza do staging; exit ≠ 0 quando algum perfil falha;
- **Prova reproduzível**: exemplos versionados das duas marcas em `tools/produce/examples/`, gerador `tools/make_request_media.py`, seis vídeos inspecionados por FFprobe (1080×1920@30, H.264/yuv420p, 14 s, 0 áudio), 48 hashes conferidos, SRT/TXT válidos, reexportação de um perfil com reutilização de mídia (hash do inventário idêntico) e segundo pedido Multitrack Hub pelo mesmo comando;
- **Gates**: typecheck, contratos e suíte da platform verdes; suíte Python com `REQUIRE_RENDER=1`; CI de render real em Ubuntu e Windows (`.github/workflows/local-render-validation.yml`) com prova do `produce_video`; API pública `["validateComposition"]` inalterada.

Continua bloqueado até decisão explícita: produção de campanhas reais, mídia real, fornecedores, áudio/TTS, publicação, Temporal e deploy. A aprovação editorial e a publicação seguem o fluxo vigente.

## 4d. Painel local de vídeo pelo navegador (Video Studio) — concluído em 13/11/2026

> O titular autorizou em 13/11/2026 uma entrega completa para criar, revisar e exportar um vídeo pelo navegador usando o pipeline existente, com implementação, testes, prova em navegador, CI e documentação na mesma rodada, e integração à main após os gates. **Integrada na main pelo merge commit `8fec01cb2bb4094f7a04ae617ea157ba449fb54d`** (branch `codex/video-studio-local-v1`). Comando: `python tools/video_studio.py --port 8765` (abra `http://127.0.0.1:8765`). Detalhes em [tools/produce/README.md](../../tools/produce/README.md), seção Painel local (Video Studio).

Critérios de conclusão atendidos:
- **Painel local** (`tools/video_studio.py` + `tools/studio/`): servidor HTTP stdlib em `127.0.0.1`; seleção de `ProjectManifest`, perfis do catálogo + allowlist com resolução/FPS/disponibilidade local; cadastro de mídia reutilizável com origem/licença; editor de cenas (adicionar/editar/remover/reordenar; duração, legenda, título, narração); rascunho `VideoRequest v1` (salvar/reabrir/exemplos); prévia via `produce_video.py --plan-only --json` sem FFmpeg; exportação em segundo plano com resultado por perfil; assistir MP4 e baixar MP4/SRT/TXT por referências verificadas nos manifestos; reexportar somente um perfil;
- **Segurança**: Host/Origin validados nas escritas; entradas/saídas confinadas à raiz (`.workspace/`); arquivos servidos apenas por referências dos manifestos promovidos; processos com argumentos estruturados; validação/render/promoção permanecem no pipeline existente;
- **Preservação da última entrega válida**: `merge_index` corrigido para registrar `lastAttempt` e `lastValidDelivery` separadamente, ler índices v1, validar o dono do destino, serializar exportações concorrentes (lock), gravar por substituição atômica e reconciliar pelos manifestos promovidos; uma reexportação que falha mostra o erro e continua abrindo a entrega anterior com hashes preservados;
- **Prova em navegador** (Playwright, checkout local): exemplo Marca Salão carregado, cena editada, prévia conferida, três destinos exportados, MP4 reproduzido no painel, SRT/TXT baixados; exemplo Multitrack Hub pelo mesmo fluxo (seleção por projeto); reexportação de um perfil após alterar título com reutilização de mídia (hash do inventário idêntico); falha provocada com mídia indisponível mostra o erro e ainda abre o vídeo anterior com hashes preservados; FFprobe confirma 1080×1920, 30 fps, duração esperada e zero faixas de áudio;
- **Gates**: suíte da platform e suíte Python com `REQUIRE_RENDER=1` (inclui `test_video_studio.py` e a regressão do índice); CI de render real em Ubuntu e Windows com prova HTTP do painel. API pública da platform inalterada.

Continua bloqueado até decisão explícita: produção de campanhas reais, mídia real, fornecedores, áudio/TTS, publicação, Temporal e deploy. O painel produz arquivos locais para revisão; a aprovação editorial e a publicação seguem o fluxo vigente.

## 4e. R003 — módulo local de carrosséis no painel — concluído em 13/11/2026

> O titular autorizou em 13/11/2026 implementar o R003 (carrosséis locais acessíveis pelo painel existente), com código, testes, prova no navegador, CI e documentação na mesma rodada, e integração à main após os gates. **Integrada na main pelo merge commit `7902e569360e76fc4f18fd4bda82800bf96615ad`** (branch `codex/r003-carousel-local-v1`). Comando do painel: `python tools/video_studio.py --port 8765` (aba **Carrosséis**); CLI: `python tools/produce_carousel.py --input <pedido> --plan-only|--output-dir <entrega> --json`. Detalhes em [tools/produce/README.md](../../tools/produce/README.md), seção Carrosséis (R003).

Critérios de conclusão atendidos:
- **Entrada única** `CarouselRequest v1` (id, projeto, perfil de imagem, cadastro reutilizável de mídias com origem/licença, cards ordenados com id/título/corpo/mídia opcionais); exemplo com capa, conteúdo e fechamento com CTA; texto editável no pedido;
- **Validação e prévia**: schema draft-07 + validador puro + paridade Ajv; `resolveOutputPlan` + allowlist resolvem `instagram-feed-image-square` (geometria do perfil); prévia informa ordem, geometria e erros sem FFmpeg e sem gravação; overflow de texto indica o card;
- **Render local**: JPEGs 1080×1080 com layout reutilizável (margens, contraste, quebra de linha); mídias de origem preservadas ao editar textos e reexportar;
- **Entrega**: nomes numerados, ZIP na mesma ordem, manifesto com id/dimensões/caminhos/tamanhos/SHA-256; promoção sob lock preservando a última entrega válida; remoção de card reflete a nova ordem no conjunto e no ZIP;
- **Painel**: abas Vídeos/Carrosséis com editores próprios; editor de carrossel carrega exemplo, salva/reabre, adiciona/reordena cards, revisa e exporta; imagens na ordem do manifesto com download individual e do ZIP; `export_status` corrigido (finaliza uma vez, resultado em cache em consultas repetidas — regressão coberta);
- **Prova em navegador**: exemplo Marca Salão editado/reordenado, exportado, ZIP baixado (JPEG/dimensões/ordem/hashes conferidos); Multitrack Hub pelo mesmo fluxo; edição de texto reexportada (texto novo na imagem, hash da mídia de origem inalterado); falha com mídia indisponível preserva a entrega anterior; pedido inválido e remoção de card cobertos;
- **Gates**: suíte da platform e suíte Python verdes; CI em Ubuntu/Windows com prova de carrossel preservando a prova de render de vídeo. API pública inalterada.

Continua bloqueado até decisão explícita: produção de campanhas reais, mídia real, fornecedores, publicação, Temporal e deploy. O painel produz arquivos locais para revisão; aprovação editorial e publicação seguem o processo vigente.

## 4f. Aba Motion (contorno animado) no painel — concluído em 13/11/2026

> O titular autorizou em 13/11/2026 entregar a aba Motion no painel existente: abrir um pedido de vídeo, marcar uma região da cena, configurar um contorno animado, conferir a prévia e exportar o MP4 pelo pipeline atual, com código, testes, prova no navegador, CI e documentação na mesma rodada. **Integrada na main pelo merge commit `a825ded6dcfcb33ac4d77f0d315ca311147e2eb5`** (branch `codex/motion-outline-v1`). Comando do painel: `python tools/video_studio.py --port 8765` (aba **Motion**); CLI: `python tools/produce_video.py --input <pedido> --motion-plan <plano.json> --plan-only|--output-dir <entrega> [--profile <id>] --json`.

Critérios de conclusão atendidos:
- **Contrato** `MotionPlan v1` separado do pedido, com `requestId` e efeitos por `sceneId` (região relativa, cor, espessura, intervalo relativo à cena; um efeito por cena); schema draft-07 + paridade Ajv; tempos absolutos pela timeline canônica; valida referência/geometria/intervalo/compatibilidade (cena com zoom → incompatível);
- **Comando** `--motion-plan` em `--plan-only --json` e na exportação (inclusive `--profile`); prévia informa cenas/regions/intervalos resolvidos sem FFmpeg; parâmetros do efeito independentes de fornecedor/LLM;
- **Composição**: contorno sobre o quadro enquadrado antes de títulos/legenda, entrada/saida suaves na janela; recorte inicial = região fixa em cena sem zoom; MP4 sem áudio + SRT + TXT pelo adaptador local;
- **Entrega**: plano canônico promovido com o vídeo, caminho/tamanho/SHA-256 no manifesto, intervalos/regiões no relatório; staging/lock/rollback/`lastValidDelivery` reutilizados;
- **Aba Motion**: carrega rascunho/exemplo, escolhe cena, marca retângulo sobre a prévia enquadrada, ajusta intervalo/cor/espessura, mostra onde o contorno aparece, salva/reabre o plano, exporta um perfil e assiste; jobs com consultas simultâneas finalizando uma vez com o mesmo resultado; última entrega válida preservada em falha;
- **Prova**: agenda fictícia, horário marcado no navegador, quadros antes/durante/depois conferidos; recoloração/posição reexportada com mudança na região esperada e hashes de mídia/SRT/TXT inalterados; Multitrack Hub pelo mesmo editor; região inválida/intervalo fora/referência inexistente/consulta simultânea/falha que preserva cobertos; FFprobe 1080×1920@30, zero áudio;
- **Gates/CI**: platform + suíte Python verdes; prova do efeito no CI de render real em Ubuntu/Windows junto das regressões de vídeo e carrossel; README com caminho mais curto; resumo desatualizado do R003 em ESTADO-ATUAL corrigido.

Continua bloqueado até decisão explícita: produção de campanhas reais, mídia real, fornecedores, publicação, Temporal e deploy. Aprovação editorial e publicação seguem o processo vigente.

## 4g. Primeira versão utilizável do Studio local (Projetos, Trabalhos e retomada) — concluído em 13/11/2026

> O titular autorizou fechar a primeira versão utilizável do Studio local com cadastro de projetos, trabalhos persistentes, produção e retomada de Vídeo, Carrossel e Motion, testes, prova em navegador, CI e documentação na mesma entrega (branch `codex/studio-usable-v1`, integrada na `main` em `52640845e8e194ed3697ff37faa3b4722cf162bd`). Comandos: `python tools/video_studio.py --check --json` e `python tools/video_studio.py --port 8765`. Detalhes em [tools/produce/README.md](../../tools/produce/README.md).

Critérios de conclusão atendidos:
- **Projetos (`ProjectManifest` v1)**: formulário no painel valida o manifesto pelo núcleo da `platform` antes da gravação em `.workspace/studio/projects/`, exibe badge diferenciando projetos cadastrados de exemplos versionados e filtra automaticamente os destinos pelo catálogo + allowlist + módulo aberto (`video`, `carousel`, `motion`);
- **Trabalhos persistentes e mídias compartilhadas**: tela inicial **Trabalhos & Projetos** lista trabalhos recentes com `Reabrir`, cria trabalhos novos (`POST /api/works/create`) e demonstração guiada em 1 clique (**Marca Salão** / **Multitrack Hub**), derivando automaticamente rascunhos, pasta `media/` compartilhada e pastas `deliveries/` dentro de `.workspace/studio/works/<id>/` sem digitar caminhos nem editar JSON;
- **Retomada integral entre reinícios**: documentos de Vídeos (`VideoRequest`), Carrosséis (`CarouselRequest`) e Motion (`MotionPlan` multi-cena com alternância entre cenas sem zoom via `#m-scene-select` e `#m-effects-summary`) são gravados de forma atômica; fechar e reiniciar o servidor HTTP mantém mídias, alterações não exportadas, histórico de `lastAttempt` (incluindo detecção `interrupted` de jobs órfãos e alertas `failed`) e `lastValidDelivery` preservada;
- **Compatibilidade Windows & Gates**: tratamento transparente de caminhos longos no Windows (`render_local.fs_path`), `926/926` testes da `platform`, `143/143` testes Python com `REQUIRE_RENDER=1`, prova end-to-end em navegador Google Chrome real via CDP e prova HTTP ampliada no CI (Ubuntu e Windows). API pública da `platform` inalterada.

Continua bloqueado até decisão explícita: produção de campanhas reais, mídia real, fornecedores externos, áudio/TTS, publicação, Temporal de produção e deploy. O painel local destina-se apenas a criação e revisão local.

## 4h. Revisão editorial e pacote ZIP de entrega no Studio local — concluído em 14/11/2026

> O titular autorizou acrescentar **Revisão & Entrega** ao Studio local (branch `codex/studio-review-delivery-v1` sobre `52640845e8e194ed3697ff37faa3b4722cf162bd`), reunindo ficha editorial, textos por canal fora de `.srt`/narração, revisão humana vinculada por versão e montagem transacional de ZIP final de entrega. Comandos: `python tools/video_studio.py --check --json` e `python tools/video_studio.py --port 8765`. Detalhes em [tools/produce/README.md](../../tools/produce/README.md).

Entregas consolidadas nesta etapa:

- módulos dedicados `tools/studio_review.py` (estado editorial em `editorial.json`, histórico e vínculos em `review-state.json`, invalidação localizada `copy_outdated`/`draft_outdated`/`reexported_pending`, bloqueio de entregas `unlinked`, preservação de falhas/entregas válidas após reinício e concorrência otimista HTTP `409`) e `tools/delivery_package.py` (`packages/<packageId>/delivery.zip` + `package-manifest.json` com bloqueio e promoção atômicos e verificação SHA-256 na criação e no download);
- rotas no servidor HTTP (`tools/video_studio.py`) e nova aba **Revisão & Entrega** (`tools/studio/{index.html,style.css,app.js}`) com player de MP4, strip de carrossel, inspetor verificado de `.srt`/`.txt`, checklist ao vivo, separação física `video/<profileId>/` vs. `motion/<profileId>/` no ZIP e download direto;
- suítes automatizadas (`926/926` da `platform` e `146/146` Python com `REQUIRE_RENDER=1`), prova E2E em Google Chrome real via CDP (Marca Salão, edições isoladas, falha + reinício, trabalho legado `unlinked` bloqueado e Multitrack Hub) e prova HTTP de empacotamento ZIP integrada ao CI (`.github/workflows/local-render-validation.yml`).

## 4i. Aba Planejamento no Studio local — concluído em 14/11/2026

- Contrato `PlanningSuggestion` v1 integrado ao núcleo da `platform` (`platform/src/planning-suggestion-contract.ts`, `platform/src/validate-planning-suggestion.ts`, `platform/schemas/planning-suggestion.schema.json`) e exposto pela ponte (`--planning-suggestion`).
- Aba **Planejamento** (`tools/studio/planning.js` + `tools/studio_planning.py` + `tools/llm_adapter.py`) operando em fluxo em 3 etapas (**1. Ideia e briefing** -> **2. Hook, roteiro e cards** -> **3. Aplicação aos editores**) nos modos **Manual**, **Copiar e importar** e **Modelo local opcional** (`POST /v1/chat/completions`, `qwen3:8b`, desativado por padrão, preservando rascunhos e ZIPs válidos em caso de erro/timeout).
- Isolamento multi-marca por projeto, detecção de lacunas e alegações sem evidência, proteção contra aplicação com cena `pending_media`, sugestões no Motion sem desenho automático, bloqueio de sobrescrita silenciosa (HTTP `409`) e alteração localizada apenas no texto de publicação por canal (`copy_outdated`) sem reencode de MP4 (`0` faixas de áudio).

Continua bloqueado até decisão explícita: publicação automática, geração real de campanhas/mídias externas, áudio/TTS, fornecedores externos, Temporal de produção e deploy em nuvem.

## 4j. Biblioteca de mídia por trabalho conectada ao Planejamento — concluído em 14/11/2026

> O titular autorizou em 14/11/2026 a entrega completa: biblioteca de mídia por trabalho com pedidos visuais revisáveis, referências reutilizáveis, comparação e seleção de versões, adaptadores substituíveis (manual, simulador, Google Gemini opcional), fechamento no fluxo existente de exportação/revisão/ZIP, com código, testes, prova no navegador, CI e documentação na mesma rodada e integração à main após os gates. **Integrada na main pelo merge commit `5d9a900` (PR #8)**, branch técnica `codex/media-library-v1` (HEAD `46f5d93`) a partir do checkpoint `c9601990d4dbb3b291402adb23f17710115b1509`; merge e evidências registrados em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), seção Biblioteca de mídia por trabalho.

Critérios de conclusão atendidos:
- **Pedido revisável**: `ImageRequest` v1 derivado do `requiredMediaDescriptor` de cena/card, com prompt editável, finalidade, enquadramento, proporção/geometria do perfil e prévia do texto exato enviado ao provedor antes da confirmação; títulos, legendas e CTA permanecem nos campos editáveis da peça.
- **Referência reutilizável**: `VisualAnchor` v1 vinculado por ID de versão + SHA-256, com direção visual, elementos obrigatórios e a evitar; reutilizável em várias cenas/cards; envio ao provedor decidido por pedido; mudança de texto ou referência marca candidatos anteriores (`stale`).
- **Biblioteca local**: aba **Mídias** com importação validada pelo conteúdo (PNG/JPEG/WebP, 20 MB, contenção), miniaturas, origem, licença, dimensões, tamanho e SHA-256; versões imutáveis com histórico; associação de arquivos existentes sem cópia; trabalhos legados inicializados deterministicamente.
- **Seleção e proveniência**: comparação de candidatos, seleção aplicada pelo catálogo de mídia do Planejamento + prévia de diferenças, vínculo no rascunho pelos campos atuais, `AssetManifest` do render com caminho/origem/licença/hash; ilustrações geradas distinguíveis de capturas/evidências; materiais simulados marcados; revisão localizada por peça e mídia compartilhada com identificação de todas as peças consumidoras.
- **Adaptadores**: importação manual offline (sem rede/chave), simulador determinístico para fixtures/testes/demonstração, Google Gemini opcional pela API oficial com `GEMINI_API_KEY` apenas no ambiente, diagnósticos pt-BR (timeout, credencial, cota, recusa, sem imagem, arquivo inválido), uma chamada por ação confirmada e sem retry automático; Google simulado no CI e comando de teste real documentado.
- **Fechamento no navegador**: fluxo completo provado nas duas marcas (importar → referência → simulador → comparar → selecionar → aplicar → exportar vídeo/carrossel → revisar → ZIP com hashes conferidos), revisão localizada, mídia compartilhada, imagem inválida, checksum divergente, seleção desatualizada, ausência de chave e recuperação após reinício preservando o ZIP válido anterior; MP4 final inspecionado com FFprobe (zero faixas de áudio).
- **Gates**: typecheck, testes de contratos (paridade Ajv), suíte da platform e suíte Python com `REQUIRE_RENDER=1`, prova HTTP dedicada no CI em Ubuntu e Windows (`tools/ci_media_library_proof.py`).

Continua bloqueado até decisão explícita: publicação/agendamento, fluxo oficial de arte do Marca Salão fora do ComfyUI08 e seu guard, áudio/TTS, Temporal de produção e deploy. O adaptador Gemini atende apenas aos candidatos do Studio no escopo autorizado.

## 4k. Exportação multiformato no Studio local (horizontal 16:9 e carrossel 4:5) — concluído em 14/11/2026

> O titular autorizou em 14/11/2026 a entrega completa: YouTube horizontal no editor de Vídeos e feed retrato 4:5 no editor de Carrosséis, com mídia preparada para o quadro escolhido, prévia, exportação, revisão e ZIP, mais código, testes, prova em navegador, CI e documentação na mesma rodada e integração à main após os gates. **Integrada na main pelo merge commit `bff2e46` (PR #9)**, branch técnica `codex/multi-format-export-v1` (HEAD `6c48f20`) a partir do checkpoint `68b2721cb0d08a28b015b52ec25a56af89708f25`; merge e evidências registrados em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), seção Exportação multiformato.

Critérios de conclusão atendidos:
- **Fonte compartilhada** de exportabilidade local por módulo (catálogo + allowlist + limites do adaptador), coerente entre CLI, API, Planejamento, biblioteca e seletores; distingue perfil desconhecido, fora da allowlist e conhecido sem render local, preservando regras/avisos de publicação por contexto.
- **Vídeo horizontal** 1920×1080@30 H.264 sem áudio, com enquadramento fit+pad documentado, títulos/legendas encaixados no 16:9 e estilos 9:16 preservados; exportação por perfil com falha isolada; Motion restrito a 9:16 com explicação no seletor e na prévia.
- **Carrossel 4:5** 1080×1350 com layout/manifesto pela geometria, overflow por card na prévia, imagens com proporção preservada, JPEGs na ordem + ZIP + hashes dos bytes finais; conjunto válido preservado em falha.
- **Planejamento/Mídias**: escolha por modalidade (1:1 vs 4:5), geometria do pedido de imagem pelo perfil, nota de reenquadramento ao mudar destino, reuso de versão ou novo candidato, prévia do quadro efetivo offline.
- **Revisão/ZIP**: identificação por modalidade/perfil/versão; texto-only do horizontal invalida só aquele canal; ZIP reúne vertical + horizontal + 4:5 + textos aprovados com manifesto conferido.
- **Provas**: FFprobe das duas geometrias (30 fps, H.264, 0 áudio), dimensões/hashes dos JPEGs, aceite no navegador nas duas marcas (allowlist ausente bloqueia; projeto fictício habilita), falha no horizontal preserva vertical, reinício recupera destinos/revisões/ZIP; gates typecheck/contratos/platform/Python `REQUIRE_RENDER=1` e etapa CI dedicada em Ubuntu/Windows.

Continua bloqueado até decisão explícita: publicação/agendamento, fluxo oficial de arte do Marca Salão fora do ComfyUI08 e seu guard, áudio/TTS, Motion em outros enquadramentos, Temporal de produção e deploy.

## 4l. Edição de gravações e cortes por cena no Video Studio — concluído em 14/11/2026

> O titular autorizou em 14/11/2026 a entrega completa: importar uma gravação, escolher trechos para várias cenas, alterar a ordem, conferir a duração e exportar para Reels e YouTube horizontal, com a mesma gravação reutilizável em qualquer cena, no padrão MP4 sem áudio + SRT + narração TXT. **Integrada na main pelo merge commit `74e9b54` (PR #10)**, branch técnica `codex/recording-cuts-v1` (HEAD `cb4c7e5`) a partir do checkpoint `566c05ac890362c030059501ff26a72aa42e7700`; merge e evidências registrados em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), seção Edição de gravações e cortes por cena.

Critérios de conclusão atendidos:
- **Corte no próprio pedido**: `sourceStartMs` opcional por cena de vídeo no `VideoRequest v1`, saída derivada, imagem só duração, legado parte de zero, omitido ≡ zero na versão efetiva; schema fechado + corpus Ajv; prévia `--plan-only` distingue janela da fonte e posição na montagem sem FFmpeg.
- **Importação e edição no navegador**: MP4 H.264 em blocos (limite 256 MiB) com FFprobe e promoção conjunta arquivo + registro; versões preservadas; player mudo com Marcar entrada/saída, campos editáveis, Reproduzir trecho, duração disponível/posição na montagem e erro junto da cena; duplicar/reordenar preservando a janela; salvar/recarregar/reiniciar recupera as escolhas; seek por HTTP Range.
- **Render real**: intervalos por `beatId` via `AssetManifest`, fonte inspecionada/copiada uma vez por render; fim exato aceito e além do arquivo → `SOURCE_CUT_OUT_OF_RANGE` (cena, intervalo, duração); seek preciso entre keyframes com timestamps reiniciados; título/legenda/Motion nos tempos da montagem; `sourceCuts` com identidade e hash da fonte no manifesto/relatório; falha preserva a última entrega válida.
- **Revisão/ZIP**: mudança de início → `draft_outdated` em vídeo e Motion (carrossel independente intacto); reexportação de um perfil muda só o MP4 (fonte/SRT/TXT e outros perfis preservados, comprovado por hashes); ZIP com `sourceCuts` e hashes conferidos.
- **Provas**: fixture de 3 trechos identificáveis com GOP de 3 s; dois trechos com início > 0, trecho reaproveitado e imagem estática; Chromium real (importação, cortes, reordenação, reinício, Reels + horizontal, revisão, ZIP); FFprobe das duas geometrias (30 fps, H.264, 0 áudio, 7,6 s) e quadros verificados por cor do trecho; reexportação com hashes previstos e falha controlada; regressões (legado, entrada negativa/fracionária, corte em imagem, mídia ausente, fim exato/além, troca de mídia, persistência, seek, falha de render) e fluxos existentes de Motion/carrossel/multiformato; gates platform 985/985 + Python 225/225 `REQUIRE_RENDER=1` e etapa CI dedicada em Ubuntu/Windows.

Continua bloqueado até decisão explícita: publicação/agendamento, fluxo oficial de arte do Marca Salão fora do ComfyUI08 e seu guard, áudio/TTS, Motion em outros enquadramentos, Temporal de produção e deploy.

## 4m. Enquadramento por cena/destino e prévia da montagem no Video Studio — integrado na `main` em 15/11/2026 (PR #11 / `cfb0e62`)

> O titular autorizou em 14/11/2026 a entrega completa com dados fictícios sob `<RAIZ>`, publicação da branch técnica `codex/scene-framing-preview-v1` (sobre `7036d64444dd23e0f2a54567125c8918a95b5e15`) e integração via PR após aceite e CI verde. Integrado via PR #11 (`cfb0e62ec15ad7609f32108e2e458da6bb2a3e46`) com CI pós-merge verde nos runs `43671676275` e `43671676254`. Registro detalhado em [docs/historico/2026-11-14-enquadramento-previa-montagem-aceite.md](../historico/2026-11-14-enquadramento-previa-montagem-aceite.md).

Critérios atendidos na entrega local:
- **Contrato e adaptador (`VideoRequest v1` + `AssetManifest` + `--plan-only`)**: `framingByProfile` opcional (`centerX`/`centerY` `[0, 1]`, `zoomPercent` inteiro `[100, 300]`, ausente ≡ **Ajustar**), schema draft-07/Ajv, restauração de perfis removidos, intenção na prévia sem FFmpeg e recorte par em `tools/render_local.py` com bloqueio explícito `FRAMING_MEDIA_METADATA_UNSUPPORTED` (rotação/SAR) oferecendo volta para **Ajustar**.
- **Video Studio (`tools/studio/app.js` + `tools/video_studio.py`)**: seleção de destino (`#v-active-profile`), `#v-assembly-timeline` navegável saltando o player para o início da cena, arraste/teclado/desfazer nos quadros fonte/destino sobre frame da gravação em `sourceStartMs`, **Gerar prévia da montagem** por perfil com HTTP Range `206`, aviso de versão anterior em edições durante/após a geração e cache `<= 4` MP4s em `.workspace/studio/works/<id>/previews/`.
- **Revisão, reexportação e ZIP**: invalidação localizada (`video` + `motion` afetados vs horizontal/carrossel aprovados), reexportação isolada alterando só o MP4 editado (hashes de mídia/SRT/TXT/horizontal preservados), falha controlada preservando entrega válida e manifesto ZIP com `sourceCuts` e `framings` conferidos pelos bytes.
- **Gates executados**: `platform` `994/994` (`test:contracts` `324/324`), Python `229/229` com `REQUIRE_RENDER=1`, prova HTTP `tools/ci_scene_framing_preview_proof.py` integrada ao workflow de render local e aceite em Chromium real (FFprobe `1080×1920` e `1920×1080`, `30/1` fps, `0` áudio, comparação de quadros e ZIP `657104` bytes). Próxima etapa imediata da entrega: limpeza de temporários, PR, CI Ubuntu/Windows (Node 22/24) e merge para `main`.

Continua bloqueado até decisão explícita: publicação/agendamento, fluxo oficial de arte do Marca Salão fora do ComfyUI08 e seu guard, áudio/TTS, Motion fora do 9:16, Temporal de produção e deploy.

### Produção em lote com fila local persistente no Video Studio — implementada em `codex/studio-production-queue-v1` (2026-11-15)

- **Fila persistente (`tools/studio_queue.py`)**: SQLite em `.workspace/studio/production-queue.sqlite` (esquema v1), planejamento por catálogo/allowlist/capacidade (`POST /api/queue/plan`), enfileiramento idempotente com snapshots e hashes SHA-256 congelados (`POST /api/queue/enqueue`), executor único em série por workspace com cerca de tentativa (`--attempt-id` + `--fence-file` em `tools/produce_video.py`, `tools/produce_carousel.py` e `tools/render_pipeline.py` sob `acquire_promotion_lock`), proteção compartilhada com `Studio.start_export`, retomada em reinício (`recover_on_startup`), cancelamento (`POST /api/queue/cancel`), repetição com tratamento de `MEDIA_DIVERGENCE` (`POST /api/queue/retry`) e resumo JSON (`GET /api/queue/batch/summary`).
- **Interface e correção na Revisão (`tools/studio/{index.html,style.css,app.js}`)**: seleção múltipla + modal `#batch-export-dialog`, aba **Fila de Produção** (`#mode-queue`) e correção de `.review-card video` (`max-width: 100%; max-height: 460px;`) eliminando transbordo horizontal do player `16:9` em desktop (`1280x800`) e mobile (`390x844`).
- **Gates executados**: `platform` (`build`, `typecheck`, `test`, `test:contracts` `324/324`), suíte Python completa `233/233` com `REQUIRE_RENDER=1` (incluindo `tools/tests/test_studio_queue.py`), prova HTTP `tools/ci_studio_queue_proof.py --port 8803` integrada ao CI e aceite E2E em Chrome headless via CDP; registro em [2026-11-15-fila-producao-lote-aceite.md](../historico/2026-11-15-fila-producao-lote-aceite.md). Próxima etapa imediata: PR, CI Ubuntu/Windows (Node 22/24) e merge para `main`.

### Modelos reutilizáveis e variações em série no Video Studio — integrada na main em 15/11/2026 (PR #13 / `3f4600b`)

- **Snapshot da fila fechado (`tools/studio_queue.py`)**: snapshot `schemaVersion: 2` congela também o SHA-256 dos bytes do `ProjectManifest`; cada tentativa isola projeto e mídias no staging (`frozen/`), reconfere os hashes e aponta o pedido para as cópias isoladas — o render consome exatamente os bytes verificados, e mudança na origem entre a conferência e o render usa a cópia isolada ou falha antes de promover (`MEDIA_DIVERGENCE`/`PROJECT_DIVERGENCE` com oferta de enfileirar a versão atual). Itens pendentes legados (v1) falham com `SNAPSHOT_LEGACY` e exigem **Enfileirar versão atual**. A Revisão mantém a entrega vinculada à versão enfileirada mesmo com o rascunho editado (`draft_outdated`).
- **Modelos por projeto (`tools/studio_templates.py`)**: armazenamento em `.workspace/studio/templates/<id>/` com revisões imutáveis e mídias copiadas/conferidas por SHA-256 (deduplicadas por hash entre modalidades); captura da versão salva de vídeo/carrossel/Motion com cortes, `framingByProfile`, destinos, estilos, ficha editorial e textos editáveis; detecção de edição concorrente; restrição ao projeto de origem na V1; revalidação de catálogo/allowlist/capacidade local na instanciação.
- **Duplicação e variações**: **Duplicar como rascunho** e **Criar a partir de modelo** (revisão + linhas de variação com nome/título/gancho/CTA; campos em branco herdam da revisão) usam o mesmo serviço transacional — staging, conferência de todos os arquivos e promoção do diretório como unidade; IDs próprios, `requestId` do Motion ajustado, referências internas preservadas, ficha própria, revisão em aberto e entregas vazias. Plano por linha sem criar arquivos; confirmação idempotente com retomada de linhas falhas; colisão de ID/mídia ausente/divergente preserva o existente.
- **Interface e fila**: botões por trabalho e diálogo de variações em **Trabalhos & Projetos**; lista de variações com **Abrir trabalho** e **Enviar para a Fila de Produção**, reutilizando planejamento/confirmação da fila existentes. Exportação segue sem faixa de áudio, com SRT e narração TXT.
- **Provas**: `tools/tests/test_studio_templates.py`, `tools/tests/test_queue_process_restart.py` (reinício real do Studio: retomada, promoção atrasada e reconciliação por `attemptId` com versão única na Revisão) e `tools/ci_studio_templates_proof.py` integrada ao workflow de render local. Registro em [2026-11-15-modelos-variacoes-aceite.md](../historico/2026-11-15-modelos-variacoes-aceite.md).

### Conexões de texto e imagem no Video Studio — integrada na main em 15/11/2026 (PR #14 / `9c90f67`)

- Aba **Conexões** (`tools/studio_connections.py` + rotas `/api/connections/*` + UI): cadastro com ID estável, nome, provedor, capacidades implementadas e modelo/endpoint; seleção de conexão e modelo por projeto para texto e imagem; reutilização de referência de credencial; apenas combinações suportadas nesta versão (texto local OpenAI-compatível e imagem Gemini).
- Credenciais resolvidas no backend no momento da chamada: cofre Windows (CredWriteW/CredReadW), backend simulado nos testes (`STUDIO_CREDENTIAL_BACKEND=simulated`) ou variável de ambiente; conexão sem chave para servidor local aberto. Metadados/escolhas/histórico em `.workspace/studio/connections.json` versionado e atômico, sem ampliar `ProjectManifest`; segredos nunca em respostas, logs, fila, modelos ou ZIPs.
- Legado preservado como padrão de projetos sem seleção (`STUDIO_LLM_*`, `GEMINI_API_KEY`); falhas identificam a conexão e a ação necessária; **Testar** é diagnóstico (models local / metadados Gemini) com estados `CREDENTIAL_REFUSED`, `CREDENTIAL_MISSING`, `MODEL_INCOMPATIBLE`, `RATE_LIMIT`, `UNAVAILABLE`, `TIMEOUT`; histórico com uso/custo/cota/saldo apenas quando o fornecedor informa.
- Provas: `tools/tests/test_studio_connections.py` (7 testes, cofre e servidores simulados), `tools/ci_studio_connections_proof.py` no workflow de render local e aceite em Chromium real (cadastro/TESTAR/seleção/troca de chave/reinício). Registro em [2026-11-15-conexoes-texto-imagem-aceite.md](../historico/2026-11-15-conexoes-texto-imagem-aceite.md). Próximas etapas (geração de vídeo, entrada MCP, pesquisa de referências) ficam para rodadas próprias.

### Clipes por API (texto para vídeo) no Video Studio — integrada na main em 15/11/2026 (PR #15 / `1717966`)

- Primeiro fluxo de geração de clipes: Google Gemini Omni Flash (`gemini-omni-1.2-flash`) pela Interactions API oficial (`POST /v1beta/interactions`; vídeo em `steps[].model_output.content[]`, inline ou `delivery: "uri"`). Veo 3.1 Preview encerrado pelo Google em 22/10/2026. `background=true` não é documentado para o Omni Flash e não é usado; a execução em segundo plano é do Studio, com retomada por `GET /v1beta/interactions/{id}` quando há ID remoto confirmado.
- Módulo `tools/studio_video_api.py`; capacidade `video` nas Conexões (a mesma conexão Google atende imagem e vídeo, com modelo por capacidade); pedido registrado antes da chamada, confirmação explícita com conexão/modelo/texto/parâmetros e avisos de retenção (`store=true`: 55 dias pago / 1 dia gratuito) e cobrança; estados `awaiting/processing/ready/imported/failed/uncertain` em `video-requests.json` por trabalho; clique duplicado/recarregamento recuperam o mesmo pedido; reenvio só com ação explícita; reinício retoma consulta possível e preserva resultados recebidos.
- Importação na Biblioteca reutiliza `studio_media.py` (FFprobe, normalização MP4 H.264, promoção conjunta, versões imutáveis) com exportação silenciosa (`-an`, 0 faixas de áudio verificadas); proveniência com fornecedor/modelo/conexão/parâmetros/hashes; importação repetida devolve a mesma versão; clipe selecionável na cena e saída pela Fila de Produção sem áudio + SRT + TXT.
- Provas com fornecedor simulado e credenciais sintéticas: `tools/tests/test_studio_video_api.py` (8 testes), `tools/ci_studio_video_api_proof.py` (porta 8808, workflow de render local) e aceite em Chromium real; suíte completa `REQUIRE_RENDER=1` 258/258 OK, 0 skips. Registro em [2026-11-15-clipes-api-aceite.md](../historico/2026-11-15-clipes-api-aceite.md). Teste com conta real é validação operacional posterior. Entrada MCP, pesquisa de referências, outros provedores e edição/extensão conversacional ficam para rodadas próprias. Integrada na main pela PR #15 (merge `1717966`), com CI do PR e pós-merge verdes em Ubuntu + Windows.

### Entrada local por agentes (MCP) no Planejamento — integrada na main em 16/11/2026 (PR #17 / `4976c23`)

- Servidor MCP stdio `tools/studio_mcp_server.py` (stdlib, sem SDK) com `consultar_planejamento` e `enviar_proposta`; conversa por HTTP de loopback com o Studio já em execução (porta configurável), preservando Host/Origin; o Studio segue responsável por leitura/validação/gravação. A interface MCP termina no registro da proposta; incorporar/aplicar seguem ações do operador no Planejamento (sem mudança de UI).
- Correção de causa: `validate_and_stage_suggestion` reconfere o `contextFingerprint` sob o lock antes de gravar; conflito preserva estado; dois envios válidos concorrentes geram dois registros.
- Provas: regressão MCP 16/16, prova de uso `tools/ci_studio_mcp_proof.py --port 8810` (passo novo no workflow), Chromium real (4 capturas). Aceite em **Codex CLI oficial 0.169.0** (login ChatGPT, `gpt-6.1-sol`): ferramentas descobertas, `consultar_planejamento` e `enviar_proposta` executadas, proposta `creative` persistida com rascunhos preservados (`sug-b5a65d9a90` na PR; `sug-4205f0002f` no merge de teste). Registro em [2026-11-15-entrada-mcp-planejamento-aceite.md](../historico/2026-11-15-entrada-mcp-planejamento-aceite.md). Integrada na main pelo merge `4976c23`, com PR #17 fechada como integrada e CI da `main` verde em Ubuntu + Windows (run `43906457080`).

### Fluxo integrado de campanha, EGM, ZIP e backup no Video Studio — rodada noturna de 18/11/2026

- **Especificação aprovada e bundle EGM:** pacote EGM instalado na base `b9cba013` e validado via `tools/verify_egm_install.py`; revisão Goldfish executada com especificação arquitetural versionada em [`docs/designs/RODADA-NOTURNA-FLUXO-CAMPANHA-STUDIO.md`](../designs/RODADA-NOTURNA-FLUXO-CAMPANHA-STUDIO.md) (indexada em [`docs/designs/SITEMAP.md`](../designs/SITEMAP.md)) e detalhamento de estado em [ESTADO-ATUAL.md](ESTADO-ATUAL.md).
- **Fluxo ponta a ponta utilizável (`prepare` → Studio → `preflight` → fila → revisão → ZIP → `delivery_verify` → backup/restauração):**
  - `tools/campaign_proof.py` encadeia preparação em `media[].path` (preservando mídias de operador), validação contra `platform`, render sem áudio com proteção de `lastValidDelivery` e HTML de revisão escapado/portátil.
  - `tools/video_studio.py` e UI Astryx oferecem `--prepare`, `/api/examples` dinâmico, abertura genérica (`videoRequestPath` e `template="example:<id>"`), preflight + fila SQLite, geração/verificação de ZIP (`tools/delivery_verify.py` + `/api/works/package/verify`) e backup/restauração portável entre workspaces (`tools/studio_work_backup.py`), exercitados em `tools/tests/test_campaign_studio_e2e.py`.
  - Provas locais `NS-001-P001` (7 cenas, 30 s) e `NS-002-P001` (6 cenas, 30 s) validadas em `instagram-reels-video`, `facebook-reels-video` e `youtube-shorts` (0 áudio, SRT, narração TXT), além de limpeza dos docs de mensuração (`05-mensuracao/`), destinos (`06-validacao-destinos/`) e `prova-local/`.
- **Próximas decisões exclusivas do titular:** revisão editorial e autorização de gravação/aprovação de `NS-001` e `NS-002`; eventual publicação, agendamento ou criação de rascunhos em contas externas/Postiz; deploy e configurações de analytics em produção continuam fora do fluxo automático local.

## 5. Separar as decisões editoriais da execução técnica

Para a NS-001, tratar as pendências apontadas nos documentos da própria campanha. Uma evidência técnica aprovada não aprova o briefing, o hook, o roteiro ou a publicação.

Na próxima validação funcional, registrar o commit executado, alterações locais, ambiente, fixture, comandos, resultados e evidências. Não atribuir retroativamente um commit à execução antiga.

## 6. Preparar a proposta de autorização para execução real em produção da validação de Composition no Temporal

> Próxima entrega recomendada após a integração da execução local de TEMPORAL-02 (12/11/2026, merge `5376890`): **preparar a proposta completa de autorização para execução real (produção/remota) da validação de Composition no Temporal, sem iniciar implementação automaticamente.**

A proposta deve delimitar escopo, componentes, riscos, evidências exigidas e critérios de ratificação, reaproveitando o que já está integrado e ratificado (fronteira pública, input/preflight, Activity, Workflow em escopo estrito, Retry Policy, execução local completa com replay e gate Elephant–Goldfish) e o precedente de gates do R002 e da execução local (reprodução limpa, inspeção técnica real, prova transacional, hashes e documentação no mesmo marco). É trabalho de proposta: Worker de produção, servidor remoto, namespace de produção e deploy continuam bloqueados; a execução real depende de decisão explícita e separada do titular.

## 7. Executor local simulado do CreativeExecutionPackage — concluído em 12/11/2026

> O executor local simulado foi autorizado, implementado e integrado na main pelo merge commit `2824728300f20c89fe02717e29130895996ae85b` em 12/11/2026, a partir da branch `codex/simulated-execution-runner-v1`. Detalhe e evidências em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), seção Executor local simulado v1.

Critérios atendidos: consumo do pacote canônico com validação; estados e eventos determinísticos sem tempo real; artefatos somente textuais/JSON com hashes SHA-256; escrita transacional com confinamento e preservação da saída anterior; falha e cancelamento controlados; retomada segura baseada em relatório anterior; multicase com isolamento de falha; os dois consumidores reais executados; API pública preservada; CI verde nos quatro jobs.

## 8. Primeiro adaptador de renderização local — integrado na main (12/11/2026)

> O titular autorizou explicitamente em 12/11/2026, em duas rodadas: (1) implementar e testar o **primeiro adaptador de renderização local que consome o `CreativeExecutionPackage` v1**, com vídeos locais de prova e dados fictícios, documentação e publicação da branch técnica; (2) corrigir a promoção e o relatório, acrescentar validação com FFmpeg no GitHub Actions e **integrar à main depois que os critérios de aceite fossem cumpridos**.

Estado: **integrado na main** pelo merge commit `5be61b8cb3c1894088aae950a81469633447c45f` (branch `codex/local-render-adapter-v1`, HEAD `e52c88df927a9dddbac09fb175e2ebe4329becd6`, base `fbaf2b76943771bbc1a45c1768f39edbfcf67008`). Critérios cumpridos: renders reais de 14 s e 15 s em 1080×1920@30 com zero faixas de áudio comprovadas por FFprobe; relatório com caminhos finais conferido arquivo a arquivo; rejeição de staging incompatível antes de qualquer escrita; preservação da entrega anterior em falha e exclusão de promoções concorrentes por lock; typecheck, suíte da platform (818/811/0/7), suíte Python (54 testes OK com `REQUIRE_RENDER=1`) e CI de render real verde na branch (run [43309423710](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/43309423710), Ubuntu e Windows); gate em worktree limpa e pós-merge no checkout principal verdes. Detalhe, medições FFprobe, provas de preservação e evidências em [ESTADO-ATUAL.md](ESTADO-ATUAL.md), seção Adaptador de render local de prova, e em [tools/render/README.md](../../tools/render/README.md).

O que a entrega prova: pacote validado pelo núcleo puro (`validateLocalRenderInput` reutilizando `validateCreativeExecutionPackage`); associação explícita beats → assets com contenção real; render FFmpeg local das duas fixtures verticais (14 s e 15 s, 1080×1920@30, H.264/yuv420p, zero áudio); legenda queimada + SRT UTF-8 + narração TXT derivados do pacote; inspeção FFprobe antes da promoção; staging exclusivo validado antes de escrita, promoção exclusiva por lock com backup e restauração da entrega anterior em falha (backup preservado se a restauração falhar); timeouts curtos com diagnóstico; mesma CLI para as duas marcas, diferenças somente nos pacotes e assets; CI dedicado de render real em Ubuntu e Windows que falha se faltar ferramenta/ponte ou se os testes obrigatórios forem pulados.

Continua bloqueado até decisão explícita: renderização de campanha real, mídia real, fornecedores, publicação, Temporal e qualquer ampliação do recorte inicial do adaptador. O executor `simulation` e a API pública da platform permanecem intactos.

## Tarefas secundárias permitidas

1. Reconferir a main e as PRs abertas antes de propor qualquer integração; R001, BeatPlan v1, a regra permanente de armazenamento, a orientação de segurança de worktrees e o contexto atualizado já estão integrados, e nenhuma combinação entre planos está autorizada.
2. Decidir se as cinco branches documentais já integradas podem ser arquivadas, sem exclusão automática: `atualiza-contexto-beat-plan-v1`, `atualiza-contexto-regra-armazenamento`, `reconcilia-beat-plan-v1`, `regra-armazenamento-workspace` e `seguranca-worktrees-workspace`. A limpeza de 11/11/2026 já removeu as 13 superseded e a obsoleta `.worktrees`; o detalhe e os SHA de recuperação estão em [ESTADO-ATUAL.md](ESTADO-ATUAL.md).
3. Decidir o destino da PR #1 (`ai-memory-integration`) como tarefa própria: é a única branch com trabalho real pendente (19 arquivos ausentes da main, incluindo um workflow de CI novo), conflita em `.ai-memory.toml`, `.gitignore` e `AGENTS.md` e está 82 commits atrás. Exige reconciliação com o `AGENTS.md` atual e autorização específica do CI.
4. Não reintroduzir a convenção `.worktrees/`: a branch que a propunha foi excluída por contradizer a regra permanente, e a orientação de segurança aproveitável já está integrada sob `.workspace/` por `79fd5da`.

Os limites do que não fazer agora estão em [ESTADO-ATUAL.md](ESTADO-ATUAL.md); não repeti-los aqui.

## Critério para encerrar uma tarefa

Entregar o comportamento ou documento alterado, a referência Git, as verificações realizadas e as limitações. Registrar a próxima ação concreta no contexto, preservando o histórico e o trabalho das outras branches. Cumprir o handoff obrigatório da regra de armazenamento em [AGENTS.md](../../AGENTS.md), incluindo a confirmação textual de que nada foi criado ou mantido fora da raiz real do checkout nesta máquina e a declaração de qualquer exceção como bloqueio.

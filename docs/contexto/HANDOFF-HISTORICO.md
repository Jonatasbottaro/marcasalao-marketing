# Handoff — histórico preservado (AUD-01.1)

> **Registro histórico.** Conteúdo das rodadas anteriores extraído de
> [HANDOFF.md](HANDOFF.md) na AUD-01.1 (22/12/2026), preservado sem reescrita.
> O estado vigente está somente em [HANDOFF.md](HANDOFF.md). Este documento não é
> estado atual nem autorização; menções a PRs, bases, missões e marcadores antigos
> valem apenas para as datas em que foram escritos.

---

**Registro histórico preservado (abaixo).** Títulos como “estado vigente” referem-se à data
da rodada indicada (máximo 21/12/2026, antes do merge da PR #80). Não são instrução atual.

---

## hf-master-03a — PROMPT MASTER 03A (21/12/2026) — registro histórico da rodada

- **Base:** `main` @ `dadd54cc68bbe31b279943f46a3a7336ea1e4c67` (merge da PR #79 - HF-FIRST-06E, barra de trabalho ativa F35/F36).
- **PR #80 (Draft):** `feat/hf-first-06f-creative-hyperframes` (worktree `.workspace/worktrees/hf06e2`, commit `ae44bc21`) — preset V2 + V2 Compact + candidatas F/G.
- **Candidata F:** renderizada (R2), 23s/7 cenas/9:16, MP4 em `.workspace/tmp/hf03a-cand-f/output/video-instagram-reels-video.mp4`.
- **Candidata G:** renderizada (R3), 13s/4 cenas/9:16, MP4 em `.workspace/tmp/hf03a-cand-g/output/video-instagram-reels-video.mp4`.
- **Orçamento de render:** 3/5 usados (R1 falhou F, R2 sucesso F, R3 sucesso G), 2 restantes (R4, R5).
- **Próxima ação (daquela rodada):** retomar em `.workspace/logs/hf-master-03a/execution-state.json`; atualizar docs finais, revisar PR #80, aguardar decisão do titular sobre merge. Superada: PR #80 mesclada em `fd9d228d`; MASTER 03A encerrada.

---

## HF-FIRST-05H.1R — B49.2 PASS e PR #78 integrada (21/12/2026)

- **Ler primeiro:** topo vigente de [ESTADO-ATUAL.md](ESTADO-ATUAL.md) e
  [HF-FIRST-05H1R-ZOOM-B49.2.md](../hyperframes-criativo/HF-FIRST-05H1R-ZOOM-B49.2.md).
- **PR #78 integrada** (merge `0f8fe0ac16da687aeec6d7d169ccaf325b6b34ee` sobre
  `ad0afd96`; SHA final revisado `112ff584`, CI 6/6 success): B49.2 = PASS via
  `chrome.tabs.setZoom` (extensão temporária `tools/zoom-ext/`, perfil isolado);
  suíte do gate com 57 testes. Matriz em **138 PASS / 142 = 97,2%**.
  Branch/worktree `fix/hf-first-05h1r-zoom-proof` / `hf05h1zoom` preservadas.
- **Evidência:** `.workspace/logs/hf05h1/zoom-proof.json` (canônico da última
  execução) e cópias imutáveis em `.workspace/logs/hf05h1/runs/<runId>/`.

## HF-FIRST-06E — jornada operacional (21/12/2026)

- **Ler primeiro:** topo de [ESTADO-ATUAL.md](ESTADO-ATUAL.md) e
  [HF-FIRST-06E-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06E-RELATORIO.md).
- **PR Draft #79** da branch `feat/hf-first-06e-studio-operational` (worktree
  `.workspace/worktrees/hf06e`, base reconciliada com `origin/main` @ `0f8fe0ac`): corrige a barra de trabalho
  ativo inflada (F35: select de 220 px de altura por `label` column) e registra
  a jornada operacional real (planejamento, mídia com 2 versões, timeline,
  salvar/reabrir).
- **Pendências desta frente:** revisão de formatos, Criativo IA com stubs
  (06F), candidatas F/G, testes prolongados — ver [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md).

## HF-FIRST-05H.1 — revisão documental e provas finais (14/12/2026)

- **Ler primeiro:** topo vigente de [ESTADO-ATUAL.md](ESTADO-ATUAL.md) e
  [HF-FIRST-05H1-RELATORIO.md](../hyperframes-criativo/HF-FIRST-05H1-RELATORIO.md).
  **PR #72 integrada** (merge `c95f5394`); branch/worktree
  `fix/hf-first-05h1-recovery-visual` preservadas. Próxima etapa possível:
  avaliação humana dos candidatos A/B/C/D/E do lab (sem campanha iniciada).
- **HF-FIRST-06B:** diagnóstico A/B e candidata C sintética distintos em
  `.workspace/creative-lab/hf06b/candidate-c/` (galeria única em
  `.workspace/creative-lab/hf06a/index.html`); relatório em
  [HF-FIRST-06B-RELATORIO.md](../hyperframes-criativo/HF-FIRST-06B-RELATORIO.md).
  Pré-render agora alerta mídia sintética (ATENÇÃO, sem bloquear).
- **Recuperação de rascunho:** registros locais por trabalho **e por aba**
  (`<trabalho>:<tabId>`); a oferta compara conteúdo com o persistido (inclusive
  mesma base) e, se o servidor avançou, o salvamento bate na guarda otimista
  (409) em vez de sobrescrever. Prova permanente:
  `tools/ci_studio_hf05h1_browser_proof.py` (R01–R11 × 3 navegadores, após a 05H.1R).
- **Comparação:** aba “Comparar candidatas” no Studio (mesma marca; vídeo
  confinado com sha do manifesto; preferência interna ≠ aprovação comercial).
- **Lab 06A:** evidências locais em `.workspace/creative-lab/hf06a/` (não
  versionadas, por estação); candidato C segue só planejado. Nenhum render
  nem chamada real de IA nas provas da 05H.1.

## HF-FIRST-05G — Finalização técnica (13/12/2026)

- Ver [relatório 05G](../hyperframes-criativo/HF-FIRST-05G-RELATORIO-FINALIZACAO-TECNICA.md)
  e a matriz 2.0 (95,9%). Início diário: `INICIAR-MARCA-SALAO.cmd` na raiz.
- **IA:** política stub-only/orçamento zero nas suítes e provas (fail-closed
  no transporte); uso normal preservado sem as variáveis. Nunca restaurar
  seleções de Conexão em store de prova — usar arquivos temporários por env.
- **Multitrack:** HyperFrames homologado (R1 hashes 2/2); evidência em
  `.workspace/logs/hf05f/evidence/`. Branch/worktree `hf05g` preservadas.

## HF-FIRST-05F — Homologação operacional (13/12/2026)

- Ver [relatório 05F](../hyperframes-criativo/HF-FIRST-05F-RELATORIO-HOMOLOGACAO-OPERACIONAL.md)
  e a matriz (85,7% comprovado; sem FAIL de produto).
- **Planejamento pendente bloqueia a troca de modo** (salvar antes; sem
  save implícito). **PR #69 mergeada (`8e53933e`)**; branch/worktree `hf05f`
  preservadas. Guia operacional do titular em
  `guia-painel-video-studio.md` (§ Operação diária).
- **Regeneração real aprovada** na cópia isolada (1 chamada); original
  `hf03-real-ms` intocado. Desvio de orçamento das jornadas (7 chamadas via
  Conexão restaurada) registrado no relatório — seleções já removidas do
  store hf05f; atenção redobrada ao restaurar metadados em stores de prova.
- **Multitrack HyperFrames bloqueado** por falta de `frame.md` no tenant —
  decisão do titular antes da HF-FIRST-06 nas duas marcas.

## HF-FIRST-05 — Integração dos três modos em PR Draft (12/12/2026)

- **Troca de modo no mesmo trabalho** (barra no Planejamento): salva o draft
  e muda só `productionMode` (parcial no servidor, com gate de IA). Ver
  [HF-FIRST-05](../hyperframes-criativo/HF-FIRST-05-RELATORIO-INTEGRACAO-MODOS.md).
- Prova cruzada guiado⇄avançado⇄Criativo IA (stub) verde. **PR #68 mergeada**
  (`beb57f26`); branch/worktree `hf05` preservadas.
- Pendência herdada: regeneração **real** tentada 1× com autorização —
  provedor retornou **HTTP 503** (sem retry, trabalho preservado). Nova
  tentativa só com nova autorização de chamada.

## HF-FIRST-04 — Modo avançado em PR Draft (12/12/2026)

- **PR Draft** da HF-FIRST-04 sobre a `main` `c3b96910` (ver relatório
  [HF-FIRST-04](../hyperframes-criativo/HF-FIRST-04-RELATORIO-MODO-AVANCADO.md));
  merge não autorizado/executado nesta missão.
- **Workspace avançado** reaproveita draft/preview/fila existentes; duração
  bloqueada com preset vinculado; seleção de cenas por ID estável.
- **Aceite do par durável:** gravação única + replay idempotente + recuperação
  de parcial legado (antes: duas gravações, parcial em crash).
- **Render avançado homologado** localmente (1 produção sintética autorizada);
  regeneração real do Criativo IA segue pendente de autorização de chamadas.
- **04F/04F.1:** findings P1/P2 do Codex corrigidos; nova homologação
  audiovisual autorizada e **aprovada** (hashes 2/2, manifesto × fila,
  ffprobe limpo; evidência original em backup local). **PR #67 mergeada**
  (`52ddfe16`, HEAD `722d06e3` com CI verde). Branch e worktree `hf04`
  preservadas.
- **Próxima frente:** revisão/merge da PR Draft pelo titular; depois
  HF-FIRST-05 (navegação unificada dos três modos).

## HF-FIRST-03G — fechamento e integração (11/12/2026)

- **PR #66 mergeada** (`4e0bd4f2` sobre `86a330fa`; HEAD da PR
  `ca847adf` com CI verde): ver relatório
  [HF-FIRST-03G](../hyperframes-criativo/HF-FIRST-03G-RELATORIO-FECHAMENTO.md).
  Branch e worktree `hf03` preservadas.
- **Conexão Gemini (`gemini-3.8-flash`)** vive no store **da worktree hf03**
  (metadados + referência ao cofre do Windows). Para usar o Criativo IA real
  no checkout principal, **refaça o cadastro pela aba Conexões** a partir
  daquela raiz — não copie arquivos de credencial entre stores. A chave
  temporária deve ser substituída/revogada pelo titular após a homologação.
- **Aceite atômico sob lock;** regeneração real do gancho foi barrada pelo
  guardrail (claim proibida) sem tocar o trabalho homologado.
- **Próxima frente:** HF-FIRST-04 (modo avançado formal) — mapeamento na §Z
  do relatório da 03G.

## HF-FIRST-03F — Criativo IA homologado com provedor real (11/12/2026)

- **Branch/PR:** `feat/hf-first-03-criativo-ia` (worktree `hf03`), **PR #66
  Draft atualizada**; sem merge. Relatório:
  [HF-FIRST-03F](../hyperframes-criativo/HF-FIRST-03F-RELATORIO-HOMOLOGACAO-REAL.md).
- **Conexão real:** “Gemini — Criativo IA” (`gemini-3.8-flash`) no cofre do
  Windows, selecionada para `marca-salao-social` e `multitrack-hub-social`
  no store da **worktree hf03** (não copiada para main/hf02). Nunca a chave.
- **Chamadas (3/3):** 503 transitório → proposta inválida por enum livre
  (prompt reforçado) → **proposta válida aceita** (1350/788/3947 tokens,
  100,6 s). Regeneração real do gancho e Multitrack real **não** executadas
  (orçamento realocado pelo titular; capacidades provadas com stub).
- **Render:** proposta real aceita → aplicar aos editores → fila HyperFrames
  `item-89286b84bc` completed (1080×1920@30, 25,0 s, vídeo 1/áudio 0),
  narração/manifesto conferidos, reabertura estável. Trabalho real
  `hf03-real-ms` permanece no store da hf03 para inspeção; evidência em
  `.workspace/logs/hf03-real/`.
- **Aceite duplo seguro:** endpoint atômico do par sob lock com `pairId` e
  fingerprint pré-conferidos; edição de proposta e regeneração parcial
  reestagiam sem apagar o histórico.
- **Próxima ação segura:** revisar a PR #66; merge só com nova autorização.
  HF-FIRST-04 (modo avançado) é a próxima frente sugerida.

## HF-FIRST-03 — Criativo IA implementado em branch (11/12/2026)

- **Branch** `feat/hf-first-03-criativo-ia` (worktree `.workspace/worktrees/hf03`)
  sobre `main` @ `86a330fa`. PR Draft na entrega; **sem merge**.
- **Como funciona:** com Conexão de texto selecionada para o projeto (ou
  legado `STUDIO_LLM_*` habilitado), o modo `ai-creative` fica escolhível na
  criação e a seção “Criativo IA” aparece no Planejamento: ideia livre →
  contexto autorizado montado pelo servidor → proposta validada
  deterministicamente → estagiada como sugestões briefing+creative →
  aceite humano no fluxo existente. Preset sugerido é só sugestão navegável.
- **Comprovado (mock):** jornada em navegador nas duas marcas + erro
  controlado; unitários `test_studio_creative` (12) no runner (smoke 508/
  fast 577); guiado sem regressão. **Provedor real não chamado nem
  homologado** — roteiro na §U do relatório
  [HF-FIRST-03](../hyperframes-criativo/HF-FIRST-03-RELATORIO-CRIATIVO-IA.md).
- **Próxima ação segura:** revisar a PR; homologar provedor real só com
  autorização específica de chamadas.

## HF-FIRST-02F — integração em curso (11/12/2026)

- **PR #64 MERGE CONCLUÍDO** (`main` @ `2e4c9fdc`). Branch funcional
  reconciliada por merge (`364647ba` + docs); HEAD e destino da PR #65 na
  conversa de entrega e no relatório
  [HF-FIRST-02F](../hyperframes-criativo/HF-FIRST-02F-RELATORIO-INTEGRACAO.md).
- Não excluir a branch funcional nem remover a worktree `hf02` sem
  autorização. Próxima missão: HF-FIRST-03 (Criativo IA, §P do relatório).

## HF-FIRST-02 — homologação concluída em branch (11/12/2026)

- **Base:** `5a9bc113` + 10 commits funcionais/de teste + docs (HEAD em
  `docs/hyperframes-criativo/HF-FIRST-02-RELATORIO-HOMOLOGACAO.md` §A) na branch
  `feat/hf-first-01-continuacao`, worktree `.workspace/worktrees/hf02`.
  Checkout principal `main` @ `b6b1110c` limpo, intocado. **Nada mesclado ou
  publicado**; branch pushada e **PR #65 Draft** aberta
  (https://github.com/Jonatasbottaro/marcasalao-marketing/pull/65).
- **Comprovado:** `--check` ready 6/6 · doctor 0/0 · platform 1131 pass/7 skip
  (symlink EPERM) · smoke 496 (495+1 skip) · fast 565 (564+1 skip) · Astryx e
  clássica em navegador real · jornada guiada nas duas marcas · **render real
  do preset `pc-saas-product-showcase`** (item `item-9c59bc5ab8` completed,
  H.264 1080×1920@30 25,0 s, **1 stream de vídeo / 0 de áudio**, frames e
  manifesto conferidos).
- **Defeitos corrigidos:** salvar planejamento quebrado (`sync.*`), botões
  guiados sem troca de modo, painel guiado cego ao briefing, saves 409
  silenciosos, hidratação que apagava digitação, render de preset impossível
  (duração autoral do host + `narration-pt-br.txt` + hash `d0f3e286…`
  allowlisted com autorização do titular; escopo `internal-draft`).
- **Pendências:** push/PR da branch; merge da PR #64 (titular); reuse proof
  bloqueado por assets R4.1 (§32); próxima missão HF-FIRST-03 (Criativo IA,
  levantamento §Z do relatório). Evidências locais em
  `.workspace/logs/hf02*` (gitignored); MP4 de evidência em
  `.workspace/logs/hf02-render/evidence.mp4`.

## HF-FIRST-01A/B — presets integrados e modo guiado implementados em branch (10/12/2026)

- **Base:** `origin/main` @ `b6b1110c` (merge da PR #63). Branch de trabalho
  `feat/hf-first-01-continuacao` em `.workspace/worktrees/hf-first-01-continuacao`;
  checkout principal sujo (BK-002) preservado e não tocado. **Nada mesclado,
  publicado ou renderizado**; PR #64 segue aberta (docs BK-002; `CodeRabbit` skipped
  é bot externo, não gate).
- **O que a branch contém:** cherry-picks funcionais da R4.2/HF-FIRST-01 (contrato,
  preset `pc-saas-product-showcase`, parametrização/integridade/catálogo, Studio,
  fila) + `9843e06f`; campanha R4/R4.1 deliberadamente fora (PRs #58/#59); modo
  guiado (`productionMode` com default `advanced`, painel guiado sobre as seções
  existentes, Criativo IA indisponível sem `STUDIO_LLM_*`); correção D5 (um destino
  padrão por perfil no lote).
- **Evidência:** platform 1131 aprovados/7 skipped; suítes Python dirigidas verdes;
  provas HTTP de presets/reabertura OK. **Pendentes:** suítes completas no SHA final
  registradas no relatório da missão; render real (autorização + sessão interativa);
  gate de navegador (Playwright ausente); skip de symlink por `WinError 1314` não é
  aprovação.
- **Próxima ação segura:** titular decide a PR #64; reconciliar a `main` na branch;
  só então abrir PR Draft da continuidade. Relatório MKT-RESTORE-01 preservado na
  branch local `docs/mkt-restore-01-recuperacao` (`5c132946`), sem push nesta rodada.
## BK-002 — fechamento: destino do pacote e cadeia provada (10/12/2026)

- **Base:** `origin/main` @ `b6b1110c82cc4fc2b43fb3e71e127b6e08afc7d2` (merge da PR #63),
  lida por `git ls-remote origin refs/heads/main` e idêntica à `main` local. Árvore limpa, nenhuma
  worktree além do próprio checkout, 87 heads remotas vivas.
- **O que fechou:** o titular autorizou como destino do pacote o segundo disco fixo interno desta
  estação (unidade `E:` nesta estação). Conferido **no destino**: 4.992/4.992 entradas do
  manifesto recomputadas por SHA-256, 0 divergentes, 0 ausentes, 440.675.339 bytes, manifesto
  `c09a21faa0c6fc3a148600e8bf41ec6f51e549f6ac876e23a91dcb52b4f48000`; três bundles com
  `git bundle verify` okay; cadeia B1 → B2 → B3 restaurada em repositório bare novo com 135 refs,
  `fsck` rc 0, `refs/heads/main` igual à ponta viva e cobertura de **87 de 87** heads vivas; as 49
  pontas de branch locais do clone preservado são todas alcançáveis pelo remoto.
- **Ressalva que continua valendo:** o destino é outro disco **da mesma máquina**, não um meio
  externo. O pacote sobrevive à formatação do disco do checkout, não à da máquina inteira.
- **Divergência com o relatório publicado:** o `12-RELATORIO-FINAL` mede 4.947 entradas /
  439.211.398 bytes / manifesto `f0187961d896…` e diz que o bundle 3 não existe; o pacote
  encontrado é o selo pós-merge (4.992 / 440.675.339 / `c09a21fa…`) e o bundle 3 existe. Registrado
  como nota aditiva, sem reescrita do relatório.
- **Estação no momento do fechamento:** o checkout era um clone novo — sem `node_modules`, sem
  FFmpeg/ffprobe, sem `gh`, sem worktrees adicionais e sem branches locais além da `main`;
  `.workspace/` só tinha os 19 devlogs versionados. Python 3.15.3, Node 26.15.0.
- **Ambiente reconstruído depois do fechamento (10/12/2026):** por autorização do titular, Node
  portátil v24.24.0 em `<RAIZ>/.workspace/tools/node/` (o Node 26 do sistema está fora do `engines`
  `>=22 <25`; uso por sessão, sem alterar PATH global), `npm ci` + build da `platform` e do
  frontend do Studio, `npm install` do HyperFrames `0.9.103` e FFmpeg/FFprobe portáteis em
  `<RAIZ>/.workspace/tools/ffmpeg/`. `python tools/video_studio.py --check --json` devolve
  **`ready: true`**, sem falhas e sem avisos. Origem e versão em
  `<RAIZ>/.workspace/tools/ORIGEM.md`. Continuam não restaurados: variáveis `STUDIO_*` e
  credenciais, trabalhos do Video Studio (`<RAIZ>/.workspace/studio/works/`) e `gh`.
- **Não executado nesta sessão:** nenhum teste de fumaça, gate, render ou CI. A prova de
  recuperação do guia de restauração continua pendente.
- **Pendências que seguem abertas:** dados pessoais publicados, deploy key com escrita, proteção
  de `main`, PRs #34/#35 com CI vermelho, PRs em rascunho, variáveis/credenciais do Studio e
  trabalhos do Video Studio.
- **Próxima ação segura:** decidir as pendências de segurança/privacidade ou, para voltar a
  produzir, restaurar variáveis/credenciais e trabalhos do Studio conforme
  [../operacao/RESTAURACAO-POS-FORMATACAO.md](../operacao/RESTAURACAO-POS-FORMATACAO.md) e rodar a
  prova de recuperação. Publicação, agendamento, deploy, merge de código não homologado e
  formatação continuam dependendo de autorização específica.
- **Evidências locais:** `<RAIZ>/.workspace/logs/bk002-fechamento/` (três JSON) e
  `<RAIZ>/.workspace/tmp/bk002-fechamento/` (scripts). O repositório bare de prova foi removido
  ao final da sessão; é reproduzível a partir dos bundles do pacote no destino.

## BK-002 — MKT-BACKUP-01B: estado final e o que ainda depende do titular (09/12/2026)

- **Base:** `origin/main` @ `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61,
  2026-12-09T03:50:59Z), lida por `git ls-remote origin` e reconferida em clone limpo. Esta
  rodada integrou **documentação** (9 arquivos, +750/−16); nenhum código entrou na `main`. A
  consolidação documental da **PR #62** (somente arquivos sob `docs/`, nenhum código) é
  publicada em seguida; a
  ponta vigente da `main` deve ser lida por `git ls-remote origin refs/heads/main`.
- **No GitHub (prova, não presunção):** 14 refs `backup/*-2026-12-08`; a branch
  `docs/restauracao-pos-formatacao-2026-12-08` (mesclada); as branches de trabalho preservadas
  `feat/hf-first-01-studio-functional` (`f60a960`), `feat/r42-presets-comerciais` (`1b2cdbe`),
  `feat/r4-primeira-campanha-piloto` (#58 Draft), `feat/r41-refinamento-motion-comercial`
  (#59 Draft), `codex/*` e `docs/*`. As 6 branches locais sem remoto têm seus SHAs contidos em
  refs remotas — **nenhum commit existe só nesta estação**.
- **Recuperação comprovada em clone limpo:** `git clone` com `core.longpaths=true` e
  `core.autocrlf=true` → `npm ci && npm run build` em `platform/` e `tools/studio/frontend/` →
  FFmpeg no PATH → `python tools/video_studio.py --check --json` **`ready: true`** e
  `python tools/run_tests.py --smoke --json` **exit 0** (461 testes, 458 aprovados, 0 falhas,
  0 erros, 3 pulados, 107,149 s). Sem os builds e sem FFmpeg, o mesmo clone devolve `ready: false`
  e 3 erros nomeados.
- **O que NÃO está no GitHub:** o pacote externo
  `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/` (bundles, manifestos, originais com fim
  de linha misto, `tmp` essencial, logs e archives não publicados, evidências e scripts). Ele
  existe **apenas nesta máquina**. Nenhum destino externo foi autorizado.
- **Veredito:** **GO PARCIAL — BACKUP INCOMPLETO**. A formatação continua sendo decisão do
  titular e **não** faz parte desta missão.
- **O que ler primeiro numa máquina nova:**
  [../INICIO-AQUI.md](../INICIO-AQUI.md) → [../operacao/RESTAURACAO-POS-FORMATACAO.md](../operacao/RESTAURACAO-POS-FORMATACAO.md)
  → [MKT-BACKUP-01](../operacao/MKT-BACKUP-01/README.md) → este arquivo →
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md) seção BK-002.
- **Handoff não é autorização:** publicação, agendamento, deploy, merge de código não homologado,
  exclusão de branches/worktrees, reativação de automações e formatação continuam dependendo de
  autorização específica.

- **Fechamento (09/12, após a PR #62):** a `main` passou a `0823ce354c931b76d0d71d12efedb78da9d27562` (merge de 2 pais, só `docs/`).
  O relatório final da rodada está em `docs/operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md`
  (branch `docs/mkt-backup-01b-fechamento`, PR #63) com o estado consolidado em `backup-state.json`.
  Provas novas desta sequência: 9/9 pontas locais alcançáveis por refs remotas
  (`56-ALCANCALEBILIDADE-REMOTA.json`), pacote externo reconferido **4,947/4,947 entradas recomputadas, 439,211,398 bytes, 0 divergentes, 0 ausentes** integral
  (`59-VERIFICACAO-PACOTE-EXTERNO.json`) e cadeia offline cobrindo **83 de 86 pontas vivas do remoto cobertas por B1 e B2, 3 fora** das pontas
  vivas (`64-CADEIA-BUNDLES.json`; manifesto `f0187961d896`). **Persiste o bloqueio:** nenhuma
  cópia do pacote fora
  deste computador, e o bundle 3 ainda não existe. Veredito **GO PARCIAL — BACKUP INCOMPLETO**.
## BK-001 — MKT-BACKUP-01: o que está protegido e o que depende do titular (08/12/2026)

- **Base:** `origin/main` @ `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (merge da PR #57,
  2026-12-05T23:52:14Z), lida por `git ls-remote origin` em 08/12/2026. Esta rodada **não**
  mesclou código: a integração foi documental (3 páginas de direção da HF-FIRST-01 + o
  procedimento de restauração), nesta branch `docs/restauracao-pos-formatacao-2026-12-08`.
- **Preservado no remoto (prova, não presunção):** 13 refs `backup/*-2026-12-08` e as branches
  experimentais `feat/hf-first-01-studio-functional` (`f60a960`, sem PR),
  `feat/r42-presets-comerciais` (`1b2cdbe`, sem PR), `feat/r4-primeira-campanha-piloto` (#58
  Draft) e `feat/r41-refinamento-motion-comercial` (#59 Draft). Auditoria completa das 47
  branches locais está em
  `<RAIZ>/.workspace/logs/pre-format-backup/05-MANIFESTO-PRESERVACAO.json`.
- **Recuperação comprovada em clone limpo:** `git clone` da `main` → `npm ci && npm run build`
  em `platform/` e `tools/studio/frontend/` → FFmpeg portátil em
  `<RAIZ>/.workspace/tools/ffmpeg` → `python tools/video_studio.py --check --json` **`ready:
  true`** e `python tools/run_tests.py --smoke --json` **exit 0** (461 testes, 458 aprovados,
  0 falhas, 0 erros, 3 pulados, 107,149 s). Sem FFmpeg, o mesmo clone devolve exit 1 com 3 erros
  nomeados em `test_build_video` — o contrato de código não mudou.
- **Bloqueio de formatação (ação humana):** nenhum destino independente foi nomeado para o
  bundle de 117 MB. Estado oficial `PENDENTE DE BACKUP EXTERNO`. A formatação em si **não** é
  parte desta missão.
- **O que ler primeiro numa máquina nova:**
  [../INICIO-AQUI.md](../INICIO-AQUI.md) → [../operacao/RESTAURACAO-POS-FORMATACAO.md](../operacao/RESTAURACAO-POS-FORMATACAO.md)
  → este arquivo → [ESTADO-ATUAL.md](ESTADO-ATUAL.md) seção BK-001.
- **Handoff não é autorização:** publicação, agendamento, deploy, merge de código não homologado,
  exclusão de branches/worktrees e formatação continuam dependendo de autorização específica.

## I-016F — integração da PR #56 e encerramento de ambiente (05/12/2026)

- **Base:** `origin/main` @ `8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466` (merge da própria
  PR #56, 2026-12-05T20:58:58Z), reconferida por `git fetch --prune` + API. Este handoff
  fecha a rodada: nada pendente de execução técnica nesta frente.
- **O que se integrou:** a PR Draft #56 (branch `docs/i016f-fechamento-homologacao`,
  head `3a454b12`, 9 arquivos, +725/−12) recebeu autorização específica do titular,
  foi un-Draft via GraphQL e mesclada via REST com SHA pinado — merge commit `8cfaea8a`,
  2 pais, **árvore == árvore da head**, diff head..main 0 arquivos.
- **CI (todo verde, `attempt=1`, zero reruns):** pré-merge 6/6 no head `3a454b12`
  (HyperFrames ubuntu 2,0 / windows 8,1 min; render real ubuntu 51,0 e 51,5 / windows
  72,9 e 55,1 min); pós-merge 2/2 no commit `8cfaea8a` (run `47568523502`: ubuntu
  61,6 / windows 73,0 min). O flake intermitente só-Windows não ocorreu.
- **Encerramento de ambiente (autorizado):** worktrees `i016f` e `i015` removidas sem
  `--force` após preflight; patch não commitado do `env.sh` **preservado antes** em
  `<RAIZ>/.workspace/archives/i015/` (diff, snapshot, manifesto com sha256,
  `git apply --check` re-aplicável); branch local `codex/i015-homologacao-operacional`
  preservada em `cdd8663` (ancestral da `main`); nenhuma branch removida; 6 dumps
  Crashpad e logs `i015/`, `i016/`, `i016d1/`, `i016d2/`, `i016f/` intocados;
  checkout principal não modificado (continua atrasado/sujo por decisão de estação).
- **Riscos após o fechamento:** R1 (Chrome não interativo — hipótese, regra operacional
  no runbook Windows), R4 (aprovação comercial inexistente; vídeo demo é prova técnica),
  R5 (required checks da `main`), R7 (D5 + vetor junction). R2/R3/R6 encerrados ou
  mitigados (R3 por preservação sem promoção).
- **Próxima ação segura:** para produzir mídia, seguir
  [../operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md](../operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md)
  em sessão desktop interativa; para causas maiores, ler §8–§9 do
  [relatório final](../auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md). Nenhuma
  merge, publicação ou ativação de gate está autorizada por este registro.

## I-016F — fechamento técnico das homologações I-015/I-016 (05/12/2026)

- **Base:** `origin/main` @ `f8f12093a49cd02a463b8c8500ceb77bb446ed74` (merge da PR #55),
  reconferida por `git fetch --prune` + API em 05/12/2026. Branch
  `docs/i016f-fechamento-homologacao`, worktree `<RAIZ>/.workspace/worktrees/i016f`.
  Push normal, sem force; PR **Draft própria**; nada mesclado, publicado, agendado ou
  implantado por esta missão.
- **O que mudou (documental + 1 teste):** criados
  `docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md` (consolidação, diagnóstico
  Chrome em três camadas, auditoria do patch, riscos R1–R7, parecer **GO COM RESSALVAS**)
  e `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` (procedimento Windows validado);
  `EnvShNativeTempTest` em `tools/tests/test_render_hyperframes.py`; notas aditivas em
  `docs/README.md`, `MAPA-DOCUMENTAL.md` §15, `ESTADO-ATUAL.md` (cabeçalho + seção I-016F),
  `PROXIMOS-PASSOS.md` (cabeçalho corrigido + fila I-016F) e nota datada no runbook HF-001
  (env.sh commitado **não** redireciona HOME/USERPROFILE).
- **Fatos consolidados:** render real comprovado na D2 (job `e9dbea10e478`, ~40 s, sessão
  desktop interativa, sandbox ativo); VIDEO CLEAN reverificado por ffprobe independente
  (1 vídeo / 0 áudio, 1080×1920 30 fps 14 s); hashes do MP4
  (`52806609…`) e da narração (`ff7fc2d6…`) recomputados e conferidos; check `90202ea9`
  todo ok; Studio `overallStatus=completed`. Patch temporário do env.sh (worktree i015)
  classificado **redundante** por testes T1–T5 — não promovido, não removido; a afirmação
  "necessário" do complemento D2 foi retificada por nota aditiva. Contagens 444/447/459
  reconciliadas sem contradição (SHAs diferentes).
- **Validações reais desta missão (05/12, worktree i016f):** `test_render_hyperframes`
  11 casos (10 ok + 1 skip habitual de symlink), `test_run_tests` 47 ok, probes T1–T5,
  sha256 + ffprobe. **Não executados:** `--fast`/`--render` completos e novo render
  (proporcionalidade — render real já comprovado; checks de outro SHA não validam o
  commit novo).
- **Preservado (não tocar sem autorização):** worktree i015 intacta com o patch env.sh
  sem commit; 6 dumps Crashpad e logs `i016d1/`/`i016d2/`; evidências `i015/`/`i016f/`;
  checkout principal não tocado (defasado, sujo pré-existente de outra sessão); branch
  remota da I-015 preservada.
- **Pendências:** revisão/merge da PR Draft (titular); R3 destino do patch; R1 contextos
  não interativos não homologados; R4 aprovação comercial (vídeo demo é prova técnica);
  R5 required checks da `main`; R7 D5 + vetor junction. Todas detalhadas no relatório
  final §8–§9.
- **Próxima ação segura:** ler o relatório final e o runbook Windows; para produzir,
  seguir o runbook em **sessão desktop interativa** com `BASH` apontando para o bash
  portátil; para revisar a PR, usar o diff da branch `docs/i016f-fechamento-homologacao`.
  Nenhuma ação de merge/publicação é autorizada por este handoff.

## I-016 — correção dos P3 da homologação I-015 (04/12/2026)

- **Base:** `origin/main` @ `1e8ef73a` (merge da PR #52), reconferida por `git fetch --prune`
  em 04/12/2026. Branch `codex/i015-homologacao-operacional`, worktree
  `<RAIZ>/.workspace/worktrees/i015`, com `bf100e2`, `674f701`, `e2a4077` (I-015), `cb1f97f`
  (correção dos P3) e seis commits de registro documental e de CI. Push normal, sem force;
  nada publicado, agendado ou implantado.
- **Integração:** PR **#53** mesclada pelo titular em 2026-12-04T19:20:22Z, merge commit
  `b30e76604f4d03a3e7f11a684b3f258eccc90071` (10 commits preservados); branch remota e worktree
  `i015` mantidos, sem force-push.

**O que mudou (`cb1f97f`):** 10 arquivos, +317 / −27.

| Defeito | Correção | Arquivos |
| --- | --- | --- |
| D2 (P3) — salvar na Etapa 3 apagava `ideaText`/briefing | flag de hidratação + `canSyncFields()` + escrita só de campo presente; estado de outro trabalho invalidado; `savePlanning()` recusa gravar sem planejamento carregado | `tools/studio/ui-sync.js` (novo), `tools/studio/planning.js`, `tools/studio/index.html` |
| D3 (P3) — cabeçalho "Conta" com o tenant do seletor | `syncHeaderTenant()` lê `#studio-tenant-select` e re-tenta até ~5 s até a lista de tenants chegar | `tools/studio/app.js` |
| D4 (P3) — `--check` dizia "Ambiente pronto" sem bash | item `bash` em `check_readiness()` quando o runtime HyperFrames está instalado, via `render_hyperframes.bash_check()` | `tools/video_studio.py` |

**O que mudou (registro documental):** este handoff, a seção I-016 em
`ESTADO-ATUAL.md`, a fila em `PROXIMOS-PASSOS.md` e a linha de `items` no
guia do painel do Video Studio.

- **Validações reais (04/12/2026, HEAD `cb1f97f`, esta estação):**
  `python tools/run_tests.py --smoke --json` → **459 total / 458 aprovados / 0 falhas / 0 erros /
  1 skip / 125,7 s** (447 antes dos P3). Faixas: `fast` 34, `smoke` 30.
  `test_studio_ui_sync` 9 OK, `test_studio_readiness` 15 OK, `test_run_tests` 47 OK.
  `python tools/video_studio.py --check` → `ready: false`, seis itens, faltando apenas `bash`.
  `node --check` e `git diff --check` limpos. No painel (porta 8792): Conta muda de
  "Clínica Vital" para "Marca Salão" ao abrir `demo-marca-salao`; salvar pela Etapa 3 no mesmo
  tick do "Reabrir" preserva `ideaText` e `briefing.objective`; editar e salvar persiste.
  **Não executados:** `--render` nesta estação (produção de mídia fora do escopo autorizado);
  o ambiente já dispõe de bash portátil em `<RAIZ>/.workspace/tools/gitbash` — ver D1 nas
  pendências. O CI foi apurado à parte, no item de CI abaixo.
- **CI — apurado e corrigido (04/12/2026):** a branch estava vermelha desde a I-015 enquanto a
  `main` em `1e8ef73` passava. Três correções, só de teste: `bcdffdd`
  (`test_candidates_derivam_do_git_do_path` assumia Windows;
  `test_sem_runtime_hyperframes_nao_exige_bash` assumia runtime ausente, mas o job instala o
  runtime) e `14375ba` (`test_campaign_studio_e2e.test_01...` exigia exatamente cinco ids e no
  tier de render o `--check` devolve seis, com `bash`). Medido no head `14375ba`: run de push
  `47380373890` com **ubuntu `render real` aprovado (38m11s) e windows `render real` aprovado
  (1h0m42s)**; no run do evento `pull_request` (`47380387346`), ubuntu aprovado em 1h1m0s e
  windows pendente no fechamento. Astryx e HyperFrames passaram nos dois sistemas. `--fast`
  local no head `bcdffdd`: 529 / 528 aprovados / 1 skip / 0 falhas.
- **Pendências:** (1) **D1 reavaliado** — não é bloqueio de ambiente: há Git Bash portátil em
  `<RAIZ>/.workspace/tools/gitbash` (`bash.exe` 5.2.37, MINGW64) e, com `BASH` apontando para
  ele, `python tools/video_studio.py --check --json` devolve `ready: true`; o que falta é a
  produção real com render HyperFrames, que é produção de mídia e depende de autorização do
  titular; (2) **D5** aberto (lote de exportação todo pré-marcado). Nenhuma delas foi contornada
  por relaxamento de teste. A revisão e o merge da PR #53, antes pendentes, foram concluídos.
- **Próxima ação segura:** com autorização do titular, rodar uma produção real de
  `demo-marca-salao` com render HyperFrames nesta estação, usando
  `BASH=<RAIZ>/.workspace/tools/gitbash/bin/bash.exe` — MP4 + narração TXT +
  `delivery-manifest.json`, com `ffprobe` confirmando ausência de faixa de áudio. A PR #53
  **já foi mesclada** (`b30e766`) com o CI da `main` verde; nada mais depende dela.
  O texto abaixo permanece como registro do corpo efetivamente usado na criação; nele, a frase
  sobre D1 reflete o que se sabia à época e foi superada pela reavaliação de 04/12/2026
  (bash portátil disponível, `ready: true` com `BASH`).

  **Título:** `fix(studio): corrige D2, D3 e D4 da homologação I-015 e torna a readiness honesta`

  **Corpo:**

  ```markdown
  ## O que muda
  Corrige os três P3 da homologação I-015, com teste de regressão para cada um.

  - **D2** — salvar o planejamento a partir da Etapa 3 apagava `ideaText` e o briefing. Os
    botões do stepper chamam `savePlanning()` e a leitura do DOM não checava hidratação nem
    presença do campo. Agora há flag de hidratação, guarda `canSyncFields()` e escrita só de
    campo presente (`tools/studio/ui-sync.js`); estado de outro trabalho é invalidado e
    `savePlanning()` recusa gravar sem planejamento carregado.
  - **D3** — o cabeçalho "Conta" e o selo HyperFrames seguiam o tenant selecionado antes. Passa
    a refletir o tenant do trabalho aberto (id correto `#studio-tenant-select`, com re-tentativa
    até a lista de tenants carregar).
  - **D4** — `python tools/video_studio.py --check` dizia "Ambiente pronto" mesmo sem bash, que
    o motor HyperFrames exige (`ENV_MISSING_BASH`). Agora o item `bash` aparece quando o
    runtime HyperFrames está instalado e a readiness reprova de forma explícita.

  ## Testes
  - `python tools/run_tests.py --smoke --json` → 459 total / 458 aprovados / 0 falhas /
    1 skip / 125,7 s (447 antes). Faixas contratuais: fast 34, smoke 30.
  - Novo `tools/tests/test_studio_ui_sync.py` (9 casos), `ReadinessBashTest` em
    `test_studio_readiness.py`, contrato de ids em `test_video_studio.py` e contagem em
    `test_run_tests.py`.
  - `--fast` e `--render` não executados nesta estação (render exige bash — D1). CI não conferido.

  ## Fora de escopo
  Nada foi mesclado, publicado, agendado ou implantado. D1 (bash/render) e D5 (lote
  pré-marcado) continuam abertos e estão registrados em `docs/contexto/PROXIMOS-PASSOS.md`.
  ```

## N-003 — operação noturna de consolidação e finalização (02/12/2026)

- **Fonte desta operação:** branch `codex/n003-operational-readiness` **empilhada sobre a head da
  PR #40** (`577f63ab`), com `origin/main` ainda em `f07c1c9a`; worktree em
  `<RAIZ>/.workspace/worktrees/n003`. PR própria em **Draft**, com base na branch da #40 — a #40
  **não** foi revisada, desemrascada nem mesclada por esta missão. Push normal, sem force; `main`
  intocada; nada publicado, agendado, deployado ou removido.
- **Checkpoints concluídos:**
  | CP | Entrega | Onde |
  | --- | --- | --- |
  | CP-00 | Inventário de estação e preservação do estado pré-existente | `.workspace/logs/n003/CP-00-INVENTARIO.md` (local) |
  | N-003A | Parecer de integração da PR #40: API re-lida, **8/8 checks `success` no SHA `577f63ab`**, procedimento de merge, plano pós-merge e riscos — sem mesclar | [PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md](../auditorias/PARECER-INTEGRACAO-PR-40-N003-2026-12-02.md) |
  | CP-01 | CI pós-merge da `main` reconfirmada; baseline `--smoke`/`--fast` medida | `baseline-smoke.json`, `baseline-fast.json` (local) |
  | CP-02 | Baseline de qualidade medido antes de qualquer mudança (`--smoke`/`--fast`, diagnóstico, `release_check`) | `.workspace/logs/n003/CP-02-BASELINE.md`, `CP-02b-*.json/log` (local) |
  | CP-03 | Pipeline HyperFrames e onboarding auditados com render real medido | [AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md](../auditorias/AUDITORIA-PIPELINE-HYPERFRAMES-E-ONBOARDING-N003-2026-12-02.md) |
  | CP-04 | Responsividade/acessibilidade medidas em Chromium nas 7 larguras e corrigidas | [AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md](../auditorias/AUDITORIA-RESPONSIVIDADE-E-ACESSIBILIDADE-STUDIO-N003-2026-12-02.md), commits `e1944a9` + `59c3319` |
  | CP-05 | Onboarding/portabilidade diagnosticados na estação (diagnóstico em camadas, FFmpeg da raiz principal, orçamento de caminho) | mesmo doc CP-03; `.workspace/logs/n003/CP-04-diag.json` (local) |
  | CP-06 | Contratos, schemas e multimarca: três camadas mapeadas, paridade verificada, vocabulário travado por teste | [AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md](../auditorias/AUDITORIA-CONTRATOS-E-SCHEMAS-N003-2026-12-02.md), commit `cb4f1c5` (`test_10`) |
  | CP-07 | QA audiovisual: cegueira de áudio do gate medida e corrigida com medição no arquivo | [AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md](../auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md), commit `768cb2b` |
  | CP-08 | CI, supply chain e `.workspace` versionado | [AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md](../auditorias/AUDITORIA-CI-E-GOVERNANCA-N003-2026-12-02.md), commit `3002bca` |
  | NS-001 | Estado re-lido na API (PR #74 ainda Draft, 0 checks na head) e pacote de 5 decisões humanas | [NS-001-PRONTIDAO-COMERCIAL.md](../auditorias/NS-001-PRONTIDAO-COMERCIAL.md) §10, commit `0c15373` |
  | Fechamento | Relatório A–T da missão + **matriz de prontidão operacional de 23 áreas**; plano de homologação da primeira campanha (§R) | [RELATORIO-FINAL-N003-2026-12-02.md](../auditorias/RELATORIO-FINAL-N003-2026-12-02.md) |
- **Gates medidos nesta estação (evidência local, não presumida).** Números finais da pilha:
  `--smoke` **29 módulos / 443 casos / 442 aprovados / 0 falhas / 1 skip / 123,4 s**;
  `--fast` **32 / 508 / 507 / 0 / 1 skip / 459,2 s** no head `86157c5`
  (`CP-07k-fast-after-test05-fix.json`) e **reexecutado no head `6e8c125`: 33 / 512 / 511 / 0 /
  1 skip / 346,95 s / `ok: true`** (`CP-07o-fast-6e8c125.json`) — os 4 casos extras são o módulo
  `test_ci_workflows`, e o skip é o mesmo de antes, **sem nome no JSON** (o runner só entrega a
  quantidade; é a lacuna do item 8);
  `--render` **24 / 365 / 363 aprovados / 0 falhas / 0 erros / 2 skips / 2.596,4 s / `ok: true`**
  (`CP-07l-render-86157c5.json`, lido do **JSON final**, não da existência do processo). A falha que
  o tier tinha era **ambiental e autoinfligida** — `test_studio_templates.test_05` assere lista
  vazia e encontrou os templates do meu próprio probe de Studio; corrigida **por escopo, não por
  relaxamento** (`86157c5`), e os 2 skips agora têm nome e motivo literal: symlink sem privilégio
  (`WinError 1314`) e o guard de `PATH` do `test_factory_cli.py:95-98`, que não tem o fallback do
  FFmpeg portátil que os módulos vizinhos têm. Faixas contratuais: **29/33/24 (união 57)**.
- **Defeito de CI desta pilha, corrigido com regressão:** o `timeout-minutes: 45` aplicado em
  `3002bca` era menor que a duração medida do job de render (70m29s em Windows no `577f63ab`) e
  **cancelou** o gate nos heads `ebc07da` (Windows) e `86157c5` (os dois sistemas). Elevado para 90
  em `6e8c125`, com `tools/tests/test_ci_workflows.py` travando teto ≥ duração medida, `timeout` em
  todo job e `permissions` em todo workflow. **Medido na janela de fechamento (12:54Z): os dois jobs
  de `6e8c125` fecharam `success`** — Ubuntu 40m21s, Windows 58m18s. A correção está provada em CI
  nos dois sistemas, mas **nenhum CI verde é declarado para a pilha**: os cinco pushes documentais
  também disparam o gate de render (dois jobs cada, todos `in_progress` na leitura) e não existe
  check `pull_request` antes do Submit — reler antes de afirmar cobertura (tabela de durações, rota
  REST e a armadilha do `total None` em
  [CI-E-PRS.md](../governanca/CI-E-PRS.md) §7.10–§7.12).
- **A cadeia canônica `release_check --skip-ts` não fecha verde nesta estação, e o motivo é de
  disco:** `{"ok": false, "totalGates": 9, "passedGates": 4}` — higiene_git, tenant_validator e
  editorial_qa ok, typescript skipped, e **`workspace_doctor` reprova no 5º gate**, abortando antes
  dos gates 6–9. Os 8 erros são `MIDIA_ORFA` em `.workspace/archives/operacao-resultado-23/…` da
  **raiz principal** (o doctor é escopado à estação: `mainRoot` é o checkout pai, não o worktree) e
  a remoção dessas mídias é justamente o que a missão proíbe sem autorização. Os gates 6–9 foram
  então executados um a um: `release_audit --strict` idêntico ao baseline (mesmo SHA-256 das três
  corridas), `publish_bundler verify --all` → `ok: true` com **`checkedCount: 0`** (verde vazio:
  estação sem bundles é ok por desenho, `tools/publish_bundler.py:594`), `--fast` acima, e
  `python -m unittest discover -s tests/e2e -v` → **`Ran 5 tests in 34.304s / OK`**. Detalhes em
  [AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md](../auditorias/AUDITORIA-QA-AUDIOVISUAL-E-RESILIENCIA-N003-2026-12-02.md)
  §9.
- **Quatro achados que travam "confiar no verde", um deles já fechado:** (a) `tools/run_tests.py`
  nunca define ou encaminha `REQUIRE_RENDER`, então `--render` sem FFmpeg pode aprovar por omissão;
  (b) `tools/produce_video.py:390-398` devolve `failureCode: null` quando o perfil falha por exceção
  (`:689-698`) — a razão só existe como texto; (c) o Video Studio tem **uma loja por estação**
  (`<RAIZ>/.workspace/studio/{works,templates,template-creations}`) e uma asserção do tier lia esse
  estado real, então operar o Studio na mesma worktree entre duas execuções de `--render` pintava o
  gate de vermelho sem regressão — foi exatamente o que aconteceu acima; (d) o gate 7 de
  empacotamento aprova com `checkedCount: 0` numa estação sem bundles.
  **(c) foi corrigido nesta janela**, na asserção e não na loja: `test_studio_templates.test_05`
  agora escopo por projeto + compara o conjunto de IDs do depósito antes/depois, com prova de
  desacoplagem por template decoy (§10 da auditoria de QA). (a) e (b) seguem porque mudam semântica
  de gate e exigem reexecução do tier pesado; (d) segue porque "estação sem bundles é ok, sem
  problemas" é contrato com teste próprio (`tools/tests/test_publish_bundler.py:334`) — a cobertura
  real vem de `test_11`/`test_12`, que correm no `--fast`. Numerados em
  [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md) §N-003, itens técnicos 1, 2, 6, 8 e 9, e fila humana 10–13.
- **Revalidação depois da correção do teste:** `python tools/run_tests.py --fast --json` no head
  `86157c5` → `{"ok": true, "total": 508, "passed": 507, "failed": 0, "errors": 0, "skipped": 1,
  "durationSeconds": 459.182}` (`CP-07k-fast-after-test05-fix.json`) — mesmo total e mesmo skip
  único do fechamento anterior, com a duração inflada pela execução concorrente de outros testes na
  mesma estação. O `--render` foi **reexecutado no SHA corrigido e o número está na tabela acima**
  (linha de gates), lido do JSON final; **não foi reexecutado em `6e8c125`**, que só muda CI e
  testes, e o tier leve cobre esse conteúdo.

- **Contrato de faixas reconfirmado na base anterior a `6e8c125`:** smoke 28 / fast 32 / render 24
  (união 56),
  derivado em `tools/run_tests.py:61-139` (`SMOKE_MODULES` = `FAST_MODULES` menos os 4
  `HEAVY_CONTRACT_MODULES`). O **total de casos** não é contrato: sobe/desce com subTest dinâmico
  (`tools/tests/test_publish_pack.py:144`) e com estado de disco da estação.
- **Diagnóstico de ambiente medido:** Python 3.15.2 e Node 26.13.1 ativos (fora do
  `engines >=22.12.0 <25.0.0` e do piso 3.12 do CI); FFmpeg/FFprobe 9.1-essentials na raiz
  principal, alcançados pela worktree via `ensure_video_tools()`; `gh` ausente do PATH (o gh
  portátil não está autenticado), então o estado do GitHub foi lido pela MCP/API, não por CLI.
  Playwright/Chromium em `.workspace/tools/{pyvenv,pw-browsers}`.
- **Pendência humana concentrada:** revisar e decidir a **PR #40** (recomendação da auditoria:
  aprovar com ressalvas) e o **PR #74 do `Salao02`** (ler, fazer CI rodar no SHA `41dd4a08`,
  decidir B2 editorial e M1/M3, só então ready → merge → deploy → conferir `/conheca-a-agenda` 200
  → reconfirmar link da bio → publicar). Nenhuma dessas ações foi executada nem está autorizada por
  esta missão.
- **Próxima ação segura:** criar/ler os checks da PR Draft da N-003 no SHA final, integrar #40 e a
  N-003 somente com autorização específica, e então atacar os itens 1–3 da fila N-003 (gate
  `REQUIRE_RENDER`, `failureCode` de exceção, paridade Python × Ajv do A-09) com reexecução do tier
  pesado na estação que possui FFmpeg.
- **Portabilidade:** toda evidência transitória ficou em `<RAIZ>/.workspace/{logs,tmp}/n003/`
  (fora do Git); nada foi criado fora de `<RAIZ>`; nenhum documento versionado grava caminho
  absoluto de máquina. Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido
  fora de `<RAIZ>`.

## N-001 — operação noturna de consolidação e pré-finalização (01/12/2026)

- **Fonte desta operação:** branch `codex/nightly-consolidation-20261130` sobre
  `origin/main` @ `f07c1c9a`; worktree em `<RAIZ>/.workspace/worktrees/n001`. **PR em Draft #40**
  (<https://github.com/Jonatasbottaro/marcasalao-marketing/pull/40>) com o corpo trazendo as evidências
  abaixo. Push normal da branch exclusiva (sem force); `main` intocada; nenhum merge, deploy,
  publicação ou remoção de arquivo foi feito.
- **Checkpoints concluídos:**
  | CP | Entrega | Onde |
  | --- | --- | --- |
  | CP-01 | CI pós-merge da `main` em `f07c1c9a` confirmado (4/4) | `docs/contexto/PROXIMOS-PASSOS.md` item 1 |
  | CP-02 | Reconciliação documental da pilha HyperFrames (A-04/A-05) | commit `ec86211`, `docs/contexto/ESTADO-ATUAL.md` |
  | CP-03 | Políticas ativas alinhadas a VIDEO CLEAN e identidade | commit `ccb9ecf`, `docs/decisoes/MKT-VIDEO-002/003`, `MKT-BRAND-001` |
  | CP-04 | Auditoria de arquitetura, três motores e duplicações (A-10) | `docs/auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md` |
  | CP-05 | Onboarding reproduzível + diagnóstico de ambiente em camadas (A-08) | `docs/guia-painel-video-studio.md` §"Runbook de ambiente"; `tools/video_studio.py` (`items`/`advisories`), `tools/render_local.py` (FFmpeg da raiz principal), 12 casos em `tools/tests/test_studio_readiness.py` |
  | CP-06 | Inventário de terceiros, licenças e portabilidade residual (A-07/A-11/A-12) | `docs/auditorias/INVENTARIO-TERCEIROS-E-LICENCAS-N001-2026-12-01.md` |
  | CP-07 | Mídias órfãs e por que os gates reprovam na estação (A-06) | `docs/auditorias/MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md` |
  | CP-08 | Matriz das 19 etapas, verificação dos 5 tenants, alternativas A–D | `docs/auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md` |
  | CP-09 | Validação final no HEAD fechado + PR Draft publicado | bandas `--smoke` 28 módulos/438 casos (437 pass, 1 skip, 89,8 s) e `--fast` 32 módulos/506 casos (505 pass, 1 skip, 329,4 s), ambas `ok: true`, `failureNames: []`; `release_check --json` 4 gates ok e `workspace_doctor` reprovando por estado de estação; `--check` `ready: true`; CI do PR #40 fechou **8/8 `success`** na head `7ea3a3b` (detalhe no ponto seguinte) |
- **CI do PR #40 — consultada na API, não presumida:** 10 check-runs registrados na abertura (head
  `638ddf0`), 4 de 8 verdes no head documental `35d765e`, e **8 de 8 `success` na head `7ea3a3b`**:
  `HyperFrames 0.9.103` e `Astryx Studio Frontend`, cada um em `windows-latest` **e** `ubuntu-latest`,
  mais 4 jobs `render real`. As duas conclusões `cancelled` vistas em `afb27d3` são efeito do push
  seguinte sobre a mesma matriz, não falha de build. O commit que acrescenta esta linha é documental e
  reexecuta a matriz: quem for mesclar deve reler os checks no SHA corrente da head — não neste texto.
- **Contrato de bandas verificado nesta branch:** smoke 28 / fast 32 / render 24 (união 56), contra
  27/31/24 (união 55) na `main`; fixado como contrato em `tools/tests/test_run_tests.py`.
- **Diagnóstico de ambiente medido (não presumido):** Python 3.15.2 e Node 26.13.1 ativos, fora dos
  pisos declarados (CI: 3.12 e Node 22/24); `renderers/hyperframes/node_modules` ausente em todos os
  checkouts desta estação; FFmpeg/FFprobe 9.1-essentials_build na raiz principal, alcançados pela
  worktree sem junction. O `--check` entrega `ready: true` com 2 avisos (`nodeEngines`,
  `hyperframesRuntime`) — os avisos **não** bloqueiam, por desenho.
- **Pendência humana concentrada (não executável por agente):** revisar / mesclar / deployar o **PR #74** do
  `Salao02` (landing `/conheca-a-agenda`, allowlist de UTM, `registration_completed`; **0 check-runs**
  na head `41dd4a08` porque esse HEAD é um commit documental com `[skip actions]` — a `ci.yml` rodou
  5× na branch, todas `success`, inclusive no último commit técnico `d328883f`; no `Salao02`, o
  `push` na `main` dispara `deploy-rules.yml` sobre o projeto Firebase `salao02-v2`);
  dizer **qual NS-001** é publicável (fábrica 6/30,0 s × revisão Studio Bella
  7/47,0 s aprovada em 24/11); as 8 mídias órfãs (A-06); a constante única de extensões (P3); A-09
  (paridade Python × Ajv); A-15 (`requireSrt` × VIDEO CLEAN); claims/depoimentos/e-mail da home
  (M1/M2/M3); e as 3 decisões de nomenclatura UTM.
- **Ferramentas sem teste:** `tools/script_to_subtitles.py` não tem nenhum importador no repositório;
  `tools/commercial_text.py` só é exercitado indiretamente por `test_produce_v3` (banda `render`).
  Nenhuma foi removida.
- **Retomar com:** `git fetch origin --prune` → conferir se `origin/main` avançou sobre `f07c1c9a` →
  `python tools/run_tests.py --fast --json` → `python tools/video_studio.py --check` (ou
  `python tools/workspace_doctor.py --check --json`) → ler o índice `docs/README.md` e o item 3 de
  `docs/contexto/PROXIMOS-PASSOS.md`.
- **Evidências locais desta operação:** `<RAIZ>/.workspace/worktrees/n001/.workspace/logs/n001-cp05/`
  (smoke/fast/check JSON), `n001-cp06/` (varreduras de terceiros), `n001-cp08/` (fábrica, gates,
  HTML público) e `n001-cp09/` (validação final) — todos sob a pasta `.workspace/` **da worktree**.
  A CP-07 gravou os audits estritos no `.workspace/logs/n001/` do **checkout principal**
  (`release_audit-worktree-f07c1c9a.json`, `release_audit-2026-12-01.json`), byte a byte compatível
  com a reexecução de `n001-cp08/release_audit_strict.json`. São **locais e ignoradas pelo Git**;
  tudo que precisa existir em outra estação foi versionado nos documentos listados acima.

## HF-005.9 — operação noturna de estabilização (30/11/2026)

- **Fonte:** [../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](../hyperframes-criativo/HF-005-9-RELATORIO-DIAGNOSTICO-CI.md).
- **Git:** `main` intocada em `7f1c7ff`; #36 em `fc6e707` (CI 10/10 verde), #37 em
  `4255504` (CI 6/6 verde), #38 com merge de fechamento `fa6413b` (incorpora `4255504`)
  seguido de commits documentais; push normal concluído (`5929b27..950da95`, CI 8/8
  verde); as três PRs Draft. Nenhuma worktree criada ou removida; alterações de outras
  sessões preservadas.
- **Concluído local:** run `46344488611` diagnosticado (`IndentationError` na revisão/ZIP);
  correções #36/#37/#38; sete provas HTTP legadas verdes nas bases #36/#37 e no HEAD
  mesclado `fa6413b` da #38; regressão render completa 365 testes, 364 pass, 1 skip,
  exit 0 (2948,205 s); fast mesclada 494 testes, 493 pass, 1 skip, exit 0 (385,355 s);
  responsividade 9 páginas × 6 larguras sem overflow; auditoria de workflows,
  dependências, licenças e permissões efetivas.
- **Pendente técnico:** CI do commit documental final de fechamento da #38 (os checks dos
  SHAs técnicos publicados já estão verdes); limpeza de temporários e inventário final.
- **Bloqueado:** H.264 sintético após duas falhas idênticas do Chromium; auditoria estrita
  com oito mídias órfãs preexistentes; exceções automáticas de saída do harness fora da
  raiz impedem confirmação integral de portabilidade.
- **Próxima ação segura:** observar o CI do commit documental final até completion;
  decisões humanas seguem pendentes. Não presumir integração por regressão local verde
  nem por CI verde: as PRs seguem Draft e o merge exige autorização.
- **Limites:** nenhum merge na main, auto-merge, rebase, force push, reset destrutivo,
  deploy, publicação, agendamento ou alteração de credenciais. Aprovações humanas seguem
  pendentes; este handoff não as substitui.

## HF-005.5 — CI readiness e preparação de integração (29/11/2026)

- **Branch/base:** `codex/hyperframes-hardening-hf005`, worktree
  `<RAIZ>/.workspace/worktrees/hf005`; HEAD de auditoria `16e6221`; `main` `7f1c7ff`
  intocada; **sem merge, PR, deploy, publicação ou force push**.
- **Estado:** auditoria de CI e preparação de integração concluída; **integração não
  concluída**. Relatório:
  [../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md](../hyperframes-criativo/HF-005-5-RELATORIO-CI-PRONTIDAO.md);
  proposta: [../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md](../hyperframes-criativo/HF-005-5-PROPOSTA-PR.md).
- **Workflow:** só `workflow_dispatch`, ausente de `origin/main`; dispatch bloqueado. A
  menor correção (`pull_request:` + `workflow_dispatch:`, sem paths) está documentada e
  **não foi aplicada**.
- **Testes:** guarda 5/5; Chrome 158.0.8127.89 com sandbox; wrapper 0.9.103; precedência de
  `HYPERFRAMES_BROWSER_PATH`. Baseline Python 486/486 preservado (HF-005.4, 398,024 s).
- **Linux:** não executado; WSL ausente, sem Docker/Podman, Node 22 e Python 3.12 ausentes.
  Nenhuma instalação. Não declarar paridade.
- **Git:** HEAD local = `origin`; `main` ancestral; 69 commits no HEAD de auditoria
  (38+8+23, mais os documentais); sem conflito simulado. Worktrees `main`, `hf001`, `hf004`, `hf005`, `ns001v2`, `op24`, `op26`
  preservadas.
- **Push:** normal, sem force, em etapas após os commits documentais; HEAD local = `origin`
  (conferir `git log -1`).
- **Artefatos:** MP4 `0f006ef5…f9b0a6` (5.286.851 bytes), ZIP `8e11253f…bcd3` e composição
  `cc36aeab…c9c3` (23 arquivos) preservados.
- **Cache:** 324.418.224 + 750.651.223 bytes; nenhuma escrita nova; **B29** bloqueado.
- **Pendências:** autorização de PR/gatilho, CI Windows/Ubuntu verde, aprovações humanas,
  decisão Arial/Arimo e remoção autorizada dos caches.

## HF-005.4 — desbloqueio final e prontidão de integração (29/11/2026)

- **Branch/base:** `codex/hyperframes-hardening-hf005`, worktree
  `<RAIZ>/.workspace/worktrees/hf005`; `main` intocada; **sem merge, deploy, publicação,
  agendamento, PR ou force push**.
- **Estado:** B28 **CORRIGIDO**; o Chrome completo do sistema é preferido no Windows e o
  Studio voltou a completar exportação. Detalhe em
  [../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md](../hyperframes-criativo/HF-005-4-RELATORIO-DESBLOQUEIO.md).
- **Testes:** teste de ciclo do Studio que falhava passou em 150,252 s; guarda 5/5; suíte
  `--fast` **486/486, 0 falhas, 0 erros, 0 skips**, 398,024 s, exit 0.
- **CI:** workflow só `workflow_dispatch`, ainda ausente da branch padrão; sem `gh`, token
  ou PR autorizado. Windows/Ubuntu **NÃO EXECUTADOS**; não declarar paridade.
- **Artefatos:** MP4 `reel-v4-hf0052.mp4` (5.286.851 bytes, SHA-256
  `0f006ef5…f9b0a6`), ZIP `hf0052-reel-v4-delivery.zip` (`8e11253f…bcd3`) e composição
  nativa `cc36aeab…c9c3` (23 arquivos) preservados sem novo render.
- **Cache externo:** `%USERPROFILE%\.cache\hyperframes` (324.418.224 bytes) e
  `%USERPROFILE%\.cache\puppeteer` (750.651.223 bytes) são legados fora da raiz;
  **BLOQUEIO B29** declarado, não removidos por serem compartilhados. Nenhuma escrita nova
  observada nesta rodada; o cache novo fica em `.workspace`.
- **Push:** normal, sem force, após os commits seletivos; HEAD local = origin
  (`git log -1`).
- **Pendências:** aprovações visual/editorial/comercial, CI Ubuntu/Windows, decisão
  Arial/Arimo e remoção autorizada dos caches legados.

## HF-005.3 — endurecimento residual RIP-02 e auditoria noturna (29/11/2026)

- **Branch/base:** `codex/hyperframes-hardening-hf005`, worktree
  `<RAIZ>/.workspace/worktrees/hf005`, HEAD de partida `3ee5f40`; `main` intocada;
  **sem merge, deploy ou publicação**.
- **RIP-02:** guard por navegador/página, porta loopback exata, `CONNECT`/WS externos
  negados, preload fail-closed. Testes 5/5, exit 0. Prova real A/B com B recebendo zero
  requisições, incluindo IPv4, `localhost`, `[::1]`, redirect, iframe e subcomposição.
- **Adaptador/CLI:** `check` nativo passou com hash `cc36aeab…c9c3` (23 arquivos);
  `scripts/hf.sh --version` = 0.9.103. `npx hyperframes` fora do wrapper continua sem
  guarda — risco residual documentado, **BLOQUEADO**.
- **Ambiente:** removido redirecionamento de `HOME`/`USERPROFILE` que travava o Chrome
  158; `HYPERFRAMES_CACHE_DIR` confinado em `.workspace`.
- **Video Studio:** 54 testes, 1 falha, 1 skip; ciclo completo falhava com Chrome
  `2147483651`, reproduzido com e sem guarda. **RESOLVIDO na HF-005.4** pela preferência
  pelo Chrome completo do sistema.
- **Artefatos:** MP4 `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4` (5.286.851 bytes,
  SHA-256 `0f006ef5…f9b0a6`, 1080×1920/30 fps/24 s/0 áudio) e ZIP
  `.workspace/tmp/hf005/hf0052-reel-v4-delivery.zip` (`8e11253f…bcd3`) preservados;
  nenhum render novo, composição nativa intocada.
- **CI:** workflow apenas `workflow_dispatch`; dispatch bloqueado por falta de `gh`,
  token e senha e por o workflow ainda não existir na branch padrão.
  Windows/Ubuntu **NÃO EXECUTADOS**.
- **Regressão `--fast`:** **486 testes, 0 falhas, 0 erros, 0 skips**, 486/486 em 396,352 s,
  exit 0 (`.workspace/logs/hf005/hf0053-suite-full2.log`). A referência HF-005.2 foi
  486/0/0/1 em 399,9 s. O caso forçado completo do Studio continuava vermelho por Chrome
  (`2147483651`) **naquela rodada**; foi resolvido na HF-005.4, conforme acima.
- **Cache externo:** `%USERPROFILE%\.cache\hyperframes` (324 MB) e
  `%USERPROFILE%\.cache\puppeteer` (751 MB) são legados fora da raiz; **BLOQUEIO**
  declarado, não removidos por serem compartilhados. O cache novo é confinado por
  `HYPERFRAMES_CACHE_DIR`.
- **Push:** tentado após `c9c27ef`, `690f0df` e `b11d41c`; ficou **BLOQUEADO** por
  credencial (`SEC_E_NO_CREDENTIALS`, exit 128) naquela rodada. **RESOLVIDO na HF-005.4**
  com push normal, sem force; HEAD local = origin (`git log -1`).
- **Pendências:** aprovações humana/editorial/comercial, viewport interativo do Studio,
  Ubuntu/CI e decisão Arial/Arimo. A exportação do Studio foi desbloqueada na HF-005.4.

## HF-005.2 — correção visual, RIP-02 e regressão final (29/11/2026)

- **Branch/base:** `codex/hyperframes-hardening-hf005`, worktree
  `<RAIZ>/.workspace/worktrees/hf005`, base `845b7b5`; `main` `7f1c7ff` é ancestral;
  **não integrada à main, sem merge, deploy ou publicação**.
- **Visual:** cena 4 restaura Cliente, Serviço, Profissional/Mariana Silva e horário,
  com faixa e chips na área segura; cena 1 move o sublinhado abaixo dos descendentes.
  `check` 0 erros/0 avisos e frames do MP4 final inspecionados.
- **RIP-02:** prova de execução no projeto nativo e no gerado, com proxy de negação e
  preload Node; controle positivo 200 e fetch/XHR/CSS/img/script/import/redirect/WS/
  iframe/beacon bloqueados. O adaptador é obrigatório para a guarda; o CLI direto não a
  instala. Loopback permanece alcançável por desenho.
- **Hash nativo:** `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3`,
  23 arquivos; allowlist revisada tecnicamente, sem aprovação anterior herdada.
- **MP4:** `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4`, 5.286.851 bytes, SHA-256
  `0f006ef5…f9b0a6`, H.264 1080×1920/30 fps/24 s/0 áudio. O MP4 HF-004.1 foi preservado.
- **Pacote interno:** `.workspace/tmp/hf005/hf0052-reel-v4-delivery.zip`, 5.753.733 bytes,
  SHA-256 `8e11253f…bcd3`, 6 entradas, sem SRT; player e `verificacao.json` inclusos.
- **B25:** fixtures em `.workspace/tmp`; suíte não altera arquivos canônicos.
- **Regressão:** 486 testes, 0 falhas, 0 erros, 1 skip, exit 0; 485/486 aprovados em 399,9 s (`hf0052-suite-final.log`).
- **Push:** commits seletivos e documentais na `origin/codex/hyperframes-hardening-hf005`, sem force; local = remoto (conferir `git log -1`).
- **Pendências:** aprovações humana/editorial/comercial, Ubuntu/CI (B21), Arial/Arimo (B06).

## HF-004.1 — entrega técnica da Creative Engine e campanha v4 (28/11/2026)

- **Branch/base:** `codex/hyperframes-creative-hf004`, worktree
  `<RAIZ>/.workspace/worktrees/hf004`, base `75f8ca9add3c9f41703f9444610514c3939efef0`;
  **não integrada à main, sem merge**.
- **Reel:** projeto nativo com hash
  `db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4` e 23 arquivos;
  MP4 canônico técnico `058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff`,
  H.264 1080×1920 30 fps, 24 s, zero áudio.
- **Stills:** post 4:5 e quatro cards 1:1 regenerados offline após corrigir oclusão e
  fetch de fontes; cinco checks/snapshots aprovados e PNGs inspecionados. Aceite humano
  permanece pendente.
- **Studio:** inventário, snapshot, staging, divergência, persistência e linhagem
  implementados; E2E nativo `ok=true`, incluindo SRT 400/404, ZIP sem SRT e invalidação
  de revisão após mutação. Cliques/capturas visuais seguem bloqueados por viewport
  nativo indisponível.
- **Testes:** 75 testes, 0 falhas, 1 skip de symlink por privilégio Windows, exit code 0
  (`regression-native-08.log`, `OK (skipped=1)`). B11 resolvido: leitura de subprocesso
  com `encoding="utf-8", errors="replace"`; nenhum `UnicodeDecodeError` no log final.
  Smoke, adapter-smoke, determinismo, skills e registry verdes.
- **Pacote:** ZIP preliminar de 153 entradas extraído e aprovado nos 15 itens, hashes,
  CRC, zero áudio e check offline. ZIP final `hyperframes-hf004-1-campaign-v4-final.zip`
  deve ser gerado do HEAD commitado; hash e veredito externos ao ZIP.
- **Próxima ação segura:** titular revisar a versão exata e decidir aceite/ajustes;
  depois decidir Arial/Arimo. Commits/push não autorizam merge,
  publicação, agendamento ou deploy.
- **Fonte completa:** [../hyperframes-criativo/HANDOFF.md](../hyperframes-criativo/HANDOFF.md),
  [BACKLOG](../hyperframes-criativo/BACKLOG.md) e
  [EVIDENCIAS](../hyperframes-criativo/EVIDENCIAS.md).

## HF-003.6/HF-003.7 — recuperação segura e revisão visual (28/11/2026)

- **Branch/commit:** `codex/hyperframes-core-migration`, worktree
  `<RAIZ>/.workspace/worktrees/hf001`, commit técnico
  `b7b86f6e21bcaa1d8fbc79bd107e56968039ac81`; **sem merge na main**.
- **Motor:** HyperFrames preferencial somente para trabalho novo sem escolha
  explícita e tenant pronto; `frame.md` + `brand-kit.json` + `guardrails.json` são
  obrigatórios. FFmpeg continua default legado/fallback. Nenhum tenant foi alterado,
  nenhum arquivo fictício criado e `autoPublish` permanece falso.
- **Concorrência:** prova2 verde, complementar à prova original; dois lotes
  independentes, lease serial, isolamento de entregas/snapshots, falha e
  cancelamento isolados.
- **Testes da recuperação:** fila 9/9, mídia 44/44 e templates 6/6, todos em
  primeiro plano, exit 0, TEMP dentro de `<RAIZ>/.workspace/tmp/hf0036-tests`.
- **Pacote definitivo:** `hf-piloto-001-revisao-visual-hf0036.zip` em
  `<RAIZ>/.workspace/worktrees/hf001/.workspace/archives/hyperframes-hf001/`;
  6.380.951 bytes; SHA-256
  `b7b8d7102f21570a4ba041737df7447f98804ad7c8d661055d9ada82b4cc63d3`.
  ZIP não refeito: CRC, 28 hashes, 23 referências e quatro vídeos sem áudio
  revalidados; HTML abriu com os players carregados e sem rede externa.
- **Limitação:** navegador interno sem viewport visível; não houve captura visual.
  O pacote continua **sem aprovação estética** e não é campanha publicada.
- **Incidente:** saída externa da tarefa interrompida e dez logs concluídos foram
  preservados em `.workspace/logs/hf0036/incidente-portabilidade/` e removidos
  externamente. Sete placeholders vazios e temporários automáticos
  `%TEMP%/qoder-bash-owner-*`/`qoder-*-cwd` permaneceram sem remoção por estado ou
  propriedade incertos; exceção operacional documentada, sem alterar configuração
  global.
- **Próxima ação segura:** titular revisar o ZIP/HF-003.6 e decidir aceite ou
  ajustes estéticos. PRs, gate e merge continuam dependentes de autorização
  específica; não publicar, agendar ou fazer deploy. Evidência completa em
  [../migracao-hyperframes/EVIDENCIAS.md](../migracao-hyperframes/EVIDENCIAS.md#hf-0036hf-0037--fechamento-técnico-pacote-visual-e-recuperação-segura-28112026).

## Operação Master HF-001 — migração HyperFrames (em execução, 27/11/2026)

- **Objetivo:** promover o HyperFrames a motor principal de composição/renderização
  audiovisual, preservando a fábrica como orquestração + inteligência editorial +
  governança. Decisão canônica:
  [MKT-VIDEO-003](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md);
  documentação da migração em [../migracao-hyperframes/](../migracao-hyperframes/README.md).
- **Branch:** `codex/hyperframes-core-migration` (worktree
  `<RAIZ>/.workspace/worktrees/hf001`), base `codex/operacao-resultado-26` `3cf2fdc`
  (= `main` `7f1c7ff` + 6 commits, incluindo `tenants/marca-salao/frame.md` e o fix
  VIDEO CLEAN do Studio). Commits da op26 foram enviados ao remoto para preservar o
  `frame.md` entre estações.
- **Concluído:** F0 auditoria Git; F1/F2 inventários + matriz + MKT-VIDEO-003 +
  notas datadas em MKT-VIDEO-001/MKT-PIPELINE-001; F3 runtime HyperFrames **0.9.103
  pinado** em `renderers/hyperframes/` (commit `89ef85f`) com caches confinados em
  `<RAIZ>/.workspace/tmp/hf001/` via wrappers (`hf.sh`/`hf-project.sh`/`config/env.sh`)
  e smoke verde (h264 1080×1920, ~10 s, **0 streams de áudio**); F4 skills atualizadas
  pelo procedimento oficial (commit `5d4465c`, 25 skills, lock v2 upstream `cfaefdc`);
  F15/F16 docs de atualização/rollback.
- **Incidente corrigido:** primeira instalação gravou caches npm+Chrome (823 MB) em
  `/.workspace` fora de `<RAIZ>` (bug de caminho Windows no env); movidos para dentro
  da raiz, env corrigido com case `[A-Za-z]:[/\\]*` + sanity check; vazamento
  verificado e eliminado. Detalhe em
  [../migracao-hyperframes/EVIDENCIAS.md](../migracao-hyperframes/EVIDENCIAS.md).
- **Concluído (até 27/11/2026):** F0 auditoria Git; F1/F2 inventários + matriz +
  MKT-VIDEO-003; F3 runtime **0.9.103 pinado** (commit `89ef85f`, caches confinados
  em `<RAIZ>/.workspace/tmp/hf001/` via wrappers, smoke verde 0 áudio); F4 skills
  (commit `5d4465c`, 25 skills, lock v2 `cfaefdc`); PR A docs (commit `3fca35a`);
  F6 adaptador (`renderers/hyperframes/adapter/` + `tools/render_hyperframes.py`,
  smoke verde, decisão CLI); F7/F8 Studio+fila (commit `8ceb8d5`, prova HTTP verde);
  F9/F10 templates por `narrativeFunction` + stills PNG (commit `f06c355`); F12
  piloto HF-PILOTO-001 (commit `eabb13c`; post/carrossel/reel reais verificados);
  F13 pacote de revisão montado (`review.html` + relatórios + comparação v2 × HF +
  re-render byte-idêntico de 40,7 s) — **aprovação estética pendente do titular**;
  F14 smokes + determinismo dedicado verdes, duas falhas herdadas da base provadas
  como pré-existentes, workflow rascunho `hyperframes-validation.yml`
  (dispatch-only, workflows ativos intocados); F15/F16 docs de
  atualização/rollback; F17 varreduras de segurança com saída real (nenhum segredo
  no código novo/piloto/entregas; nenhum comando de nuvem); **F18 concluída com
  bloqueio registrado**: branch completa enviada (9 commits de fase + fechamento,
  **sem merge**), PRs A/B/C/D mapeados por faixa de commits com link manual
  (`gh` ausente, exit 127), relatório master A–AD versionado em
  [../migracao-hyperframes/RELATORIO-MASTER.md](../migracao-hyperframes/RELATORIO-MASTER.md).
- **Pendente (decisões do titular, na ordem):** (1) revisão humana do pacote F13
  (`<RAIZ>/.workspace/tmp/hf-piloto-001/revisao/review.html`) — aceite/ajuste
  estético; (2) criação formal dos PRs A/B/C/D em rascunho (gh/token) e eventual
  merge, somente com autorização explícita; (3) decisão sobre a promoção do gate
  rascunho a push/PR; (4) correção das falhas herdadas (linha Op 24–26 / PR #35)
  para o CI verde dos PRs C/D; (5) reconciliações pós-integração
  (`skills-lock.json` v2; `platform/README.md`). Detalhe na seção AC do
  RELATORIO-MASTER.
- **Restrições vigentes:** sem merge para `main`, sem publicação/agendamento, sem
  serviços pagos/nuvem, templates históricos intocados, fábrica legada congelada,
  VIDEO CLEAN em toda produção nova, `autoPublish: false`.
- **Próxima ação segura:** a operação está encerrada na branch. Ao retomar,
  conferir `git status`/`git log` da worktree hf001 e o estado do remoto, **ler a
  seção AC do
  [../migracao-hyperframes/RELATORIO-MASTER.md](../migracao-hyperframes/RELATORIO-MASTER.md)**
  e aguardar/executar somente a decisão do titular (revisão F13, PRs, gate,
  merge). Nenhuma implementação adicional foi autorizada.

## Operação HF-003.5 — concorrência, seletor visual e exportação HyperFrames pela interface (28/11/2026)

Seção aditiva; **não integrada à `main`**, sem merge/deploy/publicação. Branch
`codex/hyperframes-core-migration`, worktree `<RAIZ>/.workspace/worktrees/hf001`.
Evidência completa em
[../migracao-hyperframes/EVIDENCIAS.md](../migracao-hyperframes/EVIDENCIAS.md#hf-0035--concorrência-da-fila-seletor-visual-e-exportação-hyperframes-pela-interface-28112026).

- **Cinco estados mantidos separados (não confundir):** (1) backend HyperFrames
  funcionando; (2) frontend do Studio funcionando; (3) integração visual do
  HyperFrames funcionando; (4) exportação HyperFrames comprovada **pela interface**;
  (5) qualidade estética **pendente do titular**. Os itens 1–4 têm prova executada
  nesta seção; o item 5 não foi avaliado.
- **Fila (concorrência, item 1 do brief):** nova prova
  `tools/ci_hyperframes_concurrency_proof.py` verde — dois trabalhos submetidos
  simultaneamente com a mesma `idempotencyKey` convergiram em **um lote**
  (`batch-b8d4644130`, 2/2 completed), lease de executor **negada** a um rival,
  **1 tentativa por item**, isolamento de `outputDir`, cancelamento de item pendente
  (`CANCELLED_BY_USER`) e recusa de cancelamento de item `running`, manifesto
  `hyperframes` sem SRT, snapshot congelado com `renderer.adapter=hyperframes` e
  `tenantId=marca-salao`. Regressão: `ci_hyperframes_queue_proof.py` e
  `ci_studio_queue_proof.py` verdes (5/5). Fila de produção **preservada**
  (51 itens, 0 interrupted).
- **Seletor visual (item 2 do brief):** `tools/studio/index.html`,
  `tools/studio/app.js` e `tools/studio/style.css` ganharam o controle **Motor**
  (HyperFrames / FFmpeg (legado)) na barra do trabalho ativo, gravando por
  `/api/works/renderer/save`. **Nenhum trabalho antigo troca de motor automaticamente.**
- **Exportação pela interface (itens 3 e 4 do brief):** `Studio.start_export` passou a
  honrar `renderer.adapter` (antes usava sempre FFmpeg). Trabalho novo
  `hf005-interface-proof-v2` criado, configurado, pré-visualizado, enfileirado,
  renderizado, aprovado e empacotado **por controles visuais**: manifesto
  `adapter/renderer = hyperframes`, `captionsMode: clean`, MP4 **h264 1080×1920 30 fps
  14,0 s com 0 streams de áudio** (ffprobe independente), sha
  `c562d4668098ab0f…9573fd3`, ZIP de entrega gerado.
- **Persistência:** backend reiniciado (PID 12332 → 14380); trabalho, seletor
  **HyperFrames** e fila reabrem sem itens `running`/`interrupted`.
- **Limitação registrada:** navegador interno sem viewport visível
  (`NATIVE_BROWSER_VIEWPORT_UNAVAILABLE`) — fluxo testado por script no DOM e
  snapshot estrutural, **sem captura visual e sem aprovação estética**.
- **Próxima ação segura:** aguardar decisão do titular (revisão estética, PRs,
  merge). Nada foi publicado, agendado ou integrado.
## Operação Resultado 22 — correção FFmpeg/CI Ubuntu (27/11/2026)

- **Causa raiz:** o build `6.1-static` (johnvansickle) que o
  `FedericoCarboni/setup-ffmpeg@v2` instala no Ubuntu não inclui `drawtext`;
  Windows (6.1-full gyan) e local (9.1-essentials gyan) incluem.
- **Código:** `tools/editorial_compose.py` com `has_filter()` (cache por
  binário) + fallback ASS (`subtitles` + `fontsdir`); `run_ffmpeg` captura
  4000 caracteres do stderr; novo teste `test_fallback_ass_sem_drawtext`.
  Workflow inalterado (gates preservados).
- **Verificações:** `test_editorial_compose_render` 4/4; suítes relacionadas
  112/112 OK (REQUIRE_RENDER=1, 926 s); fallback validado por ffprobe (sem
  áudio, h264/yuv420p, 360x640, 2,0 s) e reprodutibilidade byte-idêntica.
- **Branch:** `feat/ns001-studio-bella-v2` (worktree `.workspace/worktrees/ns001v2`),
  PR #33 em rascunho; **sem merge/publicação**.
- **Próxima ação:** conferir CI Ubuntu e Windows no novo SHA do PR #33; depois,
  revisão editorial da NS-001 v2.8 pelo titular.

## Operação VIDEO CLEAN — padrão audiovisual + NS-001 v2.8 (26/11/2026)

- **Decisão vigente:** MKT-VIDEO-002 (`docs/decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md`)
  — vídeo sem áudio e sem legendas narrativas queimadas; SRT somente por pedido
  expresso; narração TXT separada obrigatória; textos editoriais preservados; espaço
  da antiga banda de legendas reaproveitado; campanhas antigas intactas.
- **Branch:** `feat/ns001-studio-bella-v2` (worktree `.workspace/worktrees/ns001v2`),
  PR #33 em rascunho; **sem merge/publicação**.
- **Código:** `--clean` retrocompatível em `render_local.py`/`render_pipeline.py`/
  `produce_video.py` (default `False` = legado com legenda+SRT). Contrato TS e
  fábrica legada inalterados. Testes novos: `CleanModeContractTest`,
  `test_20_clean_render_sem_srt_e_sem_legendas_queimadas`, `TestVideoCleanV28`.
- **NS-001 v2.8:** manifesto/pedido/relatório em
  `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v28/`; fontes reutilizadas
  da v2.7; narração em `04-legendas/ns001_roteiro_001_v28_studio_bella_narracao.txt`.
  Entrega local em `<RAIZ>/.workspace/tmp/ns001-studio-bella-v28/entrega/`
  (3 MP4 idênticos sha `8e2406f7…`, player, QC, ZIP; **sem SRT**).
- **Verificações:** 0 faixas de áudio; banda antiga 100% fundo limpo; correlação
  ≥ 0,9977; OCR dos destaques OK; áreas seguras 0 violações; smoke 415/416 (falha
  ambiental pré-existente). Suíte render completa: **93/93 OK, 0 falhas, 0 skips**;
  evidência em `<RAIZ>/.workspace/tmp/ns001-studio-bella-v28/qc/testes-render.json`.
- **Próxima ação do titular:** revisar a v2.8 no player (`review.html`), decidir
  aprovação/ajuste e autorizar (ou não) merge do PR #33 e publicação manual.
- **Restrições respeitadas:** nada fora de `<RAIZ>`; `.workspace/` local não
  versionado; v2.7 e histórico preservados; Salão02 não tocado; sem recaptura.

## Operação Resultado 03 — NS-001, distribuição manual e mensuração real (24/11/2026)

- **Base:** `main` @ `bcabc00`. Registros versionados em
  [`02-reels-shorts/ns-001-reels-organizacao-agenda/resultado-03/`](../../02-reels-shorts/ns-001-reels-organizacao-agenda/resultado-03/RELATORIO.md)
  e [`docs/historico/2026-11-24-operacao-resultado-03-ns001.md`](../historico/2026-11-24-operacao-resultado-03-ns001.md).
- **Gate de publicação reprovado; nada publicado/agendado.** A Resultado 02 aprovou editorialmente a
  produção e gerou vídeo real de revisão (47 s, 0 áudio) na branch `feat/ns-001-resultado02-producao`
  @ `5412db4` (worktree `.workspace/worktrees/ns001-resultado02`, **integrada na main via merge
  `7e9c41c` em 24/11/2026**, autorizado pelo titular). Publicação,
  decisão 7 (CTA/destino/bio/UTM) e revisão humana seguem pendentes.
- **Destino reprovado** no teste renderizado (desktop+celular): site exibe "Meu Salão", jornada de
  marketplace/assinatura incompatível com o CTA e claims proibidos/sem evidência. Bloqueio de
  publicação registrado; site não alterado.
- **Recomendação única:** C — ajustar CTA ou destino antes da próxima campanha. NS-002 não iniciada.
  Ciclo **pendente** até publicação manual efetiva do titular.
- **Próxima ação do titular:** decidir nome público/destino, assinar decisão 7, conferir bio IG +
  mecanismo Shorts, revisar a peça v1 e autorizar publicação manual. (Integração da branch de
  produção já realizada: merge `7e9c41c`.)

## Operação Finalização — PR #29 com CI verde (24/11/2026)

- **Branch:** `fix/release-check-portabilidade` @ **`6b81d33`** (push em `origin`); base `main` @ `423f720`. PR #29 **em rascunho**, sem merge/deploy/publicação.
- **Cadeia de correções desta rodada:**
  1. `7615c63` — `test_derivative_formats.test_09` exigia `.workspace/archives` local (ausente em checkout limpo); trocada por asserção de resolução determinística. Resolveu o step 10 do CI.
  2. `6b81d33` — fixture do E2E do Studio (`_prepare_isolated_workspace` em `tools/tests/test_campaign_studio_e2e.py`) copiava só `tools/`+`platform/`; sem `tenants/` o preflight bloqueava (`nenhum tenant disponivel para o preflight`, `video_studio.py:850`). Agora copia também `tenants/`, `schemas/`, `02-reels-shorts/`, `01-insta-stories/`, `04-legendas/` (contrato de `test_studio_work_backup._copy_repo_subdirs`). +12 linhas, só fixture; produção intacta.
- **Verificação local:** E2E Studio `REQUIRE_RENDER=1` 2 testes OK (render real, ZIP, backup/restauração); 169 testes render + 36 backup OK; step 10 combinado 416 OK; `release_check.py --json` completo **com TypeScript** → 9/9 gates ok, exit 0.
- **CI verde (SHA `6b81d33`):** runs [45387139303](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/45387139303) e [45387127507](https://github.com/Jonatasbottaro/marcasalao-marketing/actions/runs/45387127507) — Ubuntu e Windows `success`, 41 steps cada, render obrigatório e provas E2E incluídos.
- **Evidências locais:** `.workspace/logs/pr29-finalizacao/checkpoint-B.md` (causa raiz, reprodução, níveis 1-4) e `.workspace/tmp/repro-ci/` (logs de reprodução, lotes e release).
- **Próxima etapa:** Etapa 2 — homologação operacional/editorial da NS-001. Diagnóstico somente-leitura em `.workspace/logs/pr29-finalizacao/diagnostico-ns001-etapa2.md`: briefing v0.3 em validação, roteiro rascunho, capturas fixture, UTMs `aguardando_aprovacao_titular`, nada autorizado para gravação/publicação. **Aprovação explícita do titular necessária.**
- **Restrições respeitadas:** nada fora de `<RAIZ>`; `.workspace/` local não versionado; nenhum trabalho de outra sessão descartado; PR em rascunho.

## Etapa 1 — estabilização do release (correção final do gate 8, 23/11/2026)

- **Branch:** `fix/release-check-portabilidade` @ `de91076` (push em `origin`); base `main` @ `423f720`. Arquivos temporários em `.workspace/` (não versionados).
- **O que foi feito (commit `de91076`, posterior a `1149a03`):**
  1. Reproduzida a falha do gate 8 em condições de CI: com o FFmpeg vindo do PATH num diretório `bin/` (como no runner), `test_09_ffmpeg_ausente` falhava com `AssertionError: True is not false` — o filtro de PATH por nome de pasta só funcionava na estação (pasta portátil `ffmpeg`).
  2. `test_09_ffmpeg_ausente` agora remove do PATH apenas a entrada que expõe o ffmpeg real (`shutil.which`), preservando as demais; funciona no runner e na estação.
  3. `test_25_ffprobe_metadata_encontra_ffprobe_real` usa a descoberta efetiva (PATH ou cópia portátil) sem mock; com `REQUIRE_RENDER=1` e nenhum ffprobe, falha em vez de skipar.
  4. `test_executive_summary.test_23` gera relatórios e portal em sandbox próprio, sem apagar `.workspace/reports/<tenant>/` compartilhado.
  5. `test_release_audit` 25/26 e `test_run_tests.test_17` usam fixtures sintéticas de archives, sem depender de acervo real não versionado da estação.
- **Verificação local (Windows, PATH estilo runner, Python 3.13.15):** `release_check.py --skip-ts --json` **9/9 gates, exit 0**; `unit_tests` **456/456 passed / 0 failed / 0 errors / 0 skipped**; `workspace_doctor` ok (ffmpeg/ffprobe origem `PATH`); módulos doctor 51/51; `tenant_validator`, `factory_cli`, `utm_simulator`, `release_audit --strict` (8/8), E2E e `git diff --check` aprovados.
- **CI (desfecho em 24/11/2026):** runs `45257399186`/`45257382687` (SHA `de91076`) falharam no step 10 por `test_derivative_formats.test_09` (dependência de `.workspace/archives` local) — corrigido em `7615c63`; gate 8 passou. Desfecho completo na seção de 24/11/2026 no topo (CI verde em `6b81d33`).
- **Pendente (resolvido em 24/11/2026):** CI verde confirmado nos dois sistemas; PR #29 segue em rascunho (https://github.com/Jonatasbottaro/marcasalao-marketing/pull/29) aguardando revisão/integração do titular. Não merge, não publicar redes sociais, não deploy.
- **Restrições respeitadas:** nada fora de `<RAIZ>`; `.workspace/` local e não versionado; nenhuma branch/trabalho de outra sessão excluído.

## Etapa 1 — estabilização do release (concluída com êxito, 23/11/2026)

- **Branch:** `fix/release-check-portabilidade` @ `eb3c064` (push em `origin`); base `main` @ `423f720`. Arquivos temporários em `.workspace/` (não versionados).
- **O que foi feito:**
  1. Instalado ffmpeg/ffprobe portátil via `tools/bootstrap_ffmpeg.py` em `<RAIZ>/.workspace/tools/ffmpeg/` (ffmpeg 9.1-essentials, validado com `-version`), sem instalação global.
  2. Testada descoberta de binários reais (PATH e portátil) no `workspace_doctor.py`; teste 09 (`ffmpeg_ausente`) ajustado para isolar PATH de poluição global.
  3. Adicionados testes 25 (`_ffprobe_metadata` com ffprobe real via PATH) e 26 (retorna `None` sem ffprobe) em `tools/tests/test_workspace_doctor.py`. 26/26 testes OK isolados.
  4. `python tools/release_check.py --json` (sem `--skip-ts`): **9/9 gates aprovados**, exit code 0 (higiene_git, typescript, tenant_validator, editorial_qa, workspace_doctor, release_audit, bundling, unit_tests `--fast` com 453 passed / 0 failed / 0 errors / 3 skipped, e2e OK).
  5. Gate 8 corrigido: 5 testes condicionados à ausência de `.workspace/archives/`/`.workspace/reports/` pulam (skip) quando o estado da estação não tem esses arquivos locais não versionados; cada módulo passa isoladamente e no suíte completo.
  6. Worktree órfão não registrada em `.workspace/worktrees/fix-release-check-portabilidade/` removida.
  7. Commit `eb3c064` e push feitos na branch `fix/release-check-portabilidade`.
- **Pendente:** criar PR em rascunho contra `main` (link manual: https://github.com/Jonatasbottaro/marcasalao-marketing/compare/main...fix/release-check-portabilidade?expand=1; `gh` não instalado e sem `GITHUB_TOKEN`); consultar GitHub Actions (Ubuntu + Windows) após o PR; corrigir falhas relacionadas à alteração, se houver.
- **Restrições respeitadas:** não merge, não publicar redes sociais, não deploy, não excluir branches/trabalhos de outras sessões, nada fora de `<RAIZ>`, `.workspace/` local e não versionado.

## Última tarefa relevante — consolidação documental (22/11/2026)

- **Base utilizada:** `main` @ `05ca7fa10209c648c5ea9cfb5d8a358214c8c396`; trabalho isolado
  na worktree `<RAIZ>/.workspace/worktrees/consol-doc`, branch
  `docs/consolidacao-documental-2026-11-22`, **sem commit** (integração exige autorização
  própria). `origin/main` local = `276ee41`, possivelmente desatualizado.
- **Mudanças realizadas:** somente documentação — entrada central `docs/README.md`;
  `docs/governanca/{DOCUMENTACAO,MAPA-DOCUMENTAL}.md`; atualização de
  `docs/contexto/{README,ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md`, `README.md` raiz,
  `CLAUDE.md`, `WORKFLOW.md`, `docs/arquitetura-fabrica.md`,
  `docs/guia-operacional-titular.md`, `docs/guia-novo-nicho.md`; banners históricos em
  `contexto_projeto.md`, `contexto_projeto_6.md`, `docs/decisoes/*`,
  `docs/planejamento/TEMPORAL-{01,02}-*.md`; relatório
  `docs/auditorias/CONSOLIDACAO-DOCUMENTAL-2026-11-22.md`. Nenhum arquivo movido ou apagado.
- **Validações realmente executadas:** somente leitura — varredura de links relativos,
  conferência de contagens por tuplas/código, `git status`/`diff`, contenção de caminhos por
  realpath. **Nenhum teste, gate, render ou CLI do projeto foi executado.**
- **Alterações pendentes de outras sessões:** no checkout principal, a sessão concorrente
  commitou a Etapa 14 (`5058a94`, `05ca7fa`) e alternou a branch para `main`; ao início
  desta tarefa havia edições não commitadas em `tools/tests/test_run_tests.py` e
  `test_tenant_scaffolder.py`, depois commitadas por aquela sessão. Nada disso foi tocado
  aqui.
- **Próxima ação segura:** revisar o diff da branch documental e decidir integração
  (autorização própria); em seguida atacar P1 do backlog em
  [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md) (E2E de 8 domínios e scaffolder fail-closed),
  cada um com autorização e execução de gate identificada por SHA/data.
- **Limites:** esta consolidação não autoriza implementar backlog, produzir mídia,
  publicar/agendar, limpar `.workspace/` ou remover worktrees. A worktree com mudanças
  **foi preservada**.

Este arquivo descreve a retomada. Os fatos que mudam ficam em [ESTADO-ATUAL.md](ESTADO-ATUAL.md); as prioridades ficam em [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md). Não copiar suas tabelas para cá.

## 1. Recuperar a referência correta

Leia AGENTS.md e o [índice de contexto](README.md). No computador de trabalho, identifique o clone ou worktree real, a branch, o remoto e as alterações locais.

Comandos de inspeção:

```bash
git rev-parse --show-toplevel
git status --short
git remote -v
git branch --show-current
git fetch origin --prune
git log -8 --oneline
```

Uma pasta sincronizada sem .git pode conter arquivos úteis, mas não comprova a identidade do commit executado. Preserve alterações locais e use uma cópia isolada quando houver risco de mistura. Atualize por fast-forward somente quando o checkout e a branch permitirem; não descarte trabalho para sincronizar.

Em uma sessão que só tenha a integração do GitHub, leia as mesmas referências no remoto e informe esse limite. Não afirme ter verificado o computador local.

## 2. Comparar o contexto com o Git

- Confira o código da main e a situação real das PRs referenciadas no estado atual.
- Diferencie código integrado, branch de trabalho e proposta documental.
- Leia o README da platform do commit em que a tarefa será executada.
- Confira se a funcionalidade proposta já existe em alguma branch relevante.
- Quando o snapshot documental estiver antigo, corrija o estado com evidência do remoto; não use uma conversa ou anexo anterior como substituto.

## 3. Escolher uma tarefa e verificar o resultado

Defina um incremento com consumidor e critério de conclusão claros. Use os scripts realmente presentes no package.json da branch; um comando disponível numa PR pode não existir na main anterior à integração.

Para mudanças de código, use instalação pelo lockfile, verificações de tipos e testes apropriados. Para alterações apenas documentais, confira links, referências e coerência factual; não é necessário refazer serviços ou geração de mídia por causa da documentação.

Mantenha distintos:

- resultado observado em execução própria;
- resultado de CI consultado e vinculado a um HEAD;
- resultado apenas relatado em documento;
- hipótese ou ponto ainda não verificado.

## 4. Registrar a passagem

Ao encerrar:

- informe base, branch, commit/PR e arquivos alterados;
- registre verificações e limitações, incluindo ocorrências ainda sem diagnóstico;
- atualize ESTADO-ATUAL.md quando o estado técnico mudar;
- atualize a lista de prioridades somente quando a conclusão alterar a próxima tarefa;
- preserve as aprovações e os estados dos documentos editoriais.

## Limites da retomada

O handoff é contexto, não uma autorização independente. Continuam valendo o pedido atual e AGENTS.md: produção, dados, publicação, credenciais e memória têm seus próprios limites. Não importar transcrições completas, configurações privadas ou históricos de outros projetos para tentar preencher lacunas.
## HF-005 — handoff da rodada de hardening (28/11/2026)

Branch `codex/hyperframes-hardening-hf005`, worktree
`<RAIZ>/.workspace/worktrees/hf005`, base `845b7b5`. Dois commits locais:
`c4d9828` (código/testes) e o commit documental `docs(hf005)` no HEAD da branch.
RIP-01 e RIP-03 corrigidos com testes; RIP-02 com guarda fail-closed e prova de
execução pendente; ACH-01 corrigido preservando a allowlist `db2ffe0a…`.

Bloqueios reais: navegador/render não abrem neste sandbox (`EPERM spawn`) e o push
falhou com `schannel SEC_E_NO_CREDENTIALS` (exit 128); nada foi contornado.
Aprovações visual, editorial e comercial seguem pendentes. Fonte canônica:
[../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md](../hyperframes-criativo/HF-005-RELATORIO-HARDENING.md).

---

## Handoff AUD-01.4 (22/12/2026) — preservado na reconciliação AUD-02.1 (23/12/2026)

> **Registro histórico.** Conteúdo que era a zona vigente de [HANDOFF.md](HANDOFF.md) na
> base `4524f98a` (22/12/2026), preservado sem reescrita quando a AUD-02.1 reconciliou os
> documentos pós-merge da PR #82 (integrada em `4c009a64`). As menções abaixo a "PR #82
> (Draft) ainda não mesclada", "AUD-01.4 em fase de integração" e "AUD-02 recomendada"
> valem apenas para a data indicada e **não** são estado atual.

# Handoff: retomar o projeto

## AUD-01.4 — handoff vigente (22/12/2026)

- **Ler primeiro:** [docs/README.md](../README.md),
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md),
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md), [PROXIMOS-PASSOS.md](PROXIMOS-PASSOS.md),
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) e
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19/Apêndice A. Esses arquivos de
  estado contêm só a zona vigente; o histórico foi preservado em
  [ESTADO-ATUAL-HISTORICO.md](ESTADO-ATUAL-HISTORICO.md),
  [HANDOFF-HISTORICO.md](HANDOFF-HISTORICO.md),
  [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md) e
  [MAPA-DOCUMENTAL-HISTORICO.md](../governanca/MAPA-DOCUMENTAL-HISTORICO.md).
- **Base verificada:** `main` e `origin/main` @
  `4524f98a7430e2751dd91ff09292fe00d9cebdee` — **PR #83 mesclada** (contratos/integridade de
  presets), que inclui a **PR #80 mesclada** em 21/12/2026 (PR #79 mesclada antes em
  `dadd54cc68bbe31b279943f46a3a7336ea1e4c67`).
- **Entrega AUD-01/AUD-01.1:** consolidação documental na branch
  `docs/aud-01-documentation-governance` (worktree `.workspace/worktrees/aud01-docs`),
  **PR #82 (Draft)** —
  https://github.com/Jonatasbottaro/marcasalao-marketing/pull/82 —
  aberta e **não mesclada**. Entrega: hub [docs/README.md](../README.md), protocolo
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md), registro
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md), inventário classificado
  [MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md), validador
  `tools/validate_docs.py` com testes sintéticos `tools/tests/test_validate_docs.py` e prova
  [PROVA-RETOMADA-AUD-01.md](PROVA-RETOMADA-AUD-01.md). Somente documentação: zero renders,
  zero IA externa, zero alteração funcional/preset/tenant/campanha, zero
  merge/publicação/deploy.
- **Integração AUD-01.4:** a PR #83 (contratos/integridade de presets, AUD-01.2/AUD-01.3)
  foi integrada na `main` por merge commit `4524f98a`; a branch da PR #82 foi atualizada com
  essa main. A frente documental AUD-01/AUD-01.1 permanece somente documental.
- **Estados:** AUD-01.4 (MS-MERGE-1005) em fase de integração (integração controlada das PRs
  #83 e #82); AUD-01, AUD-01.1, AUD-01.2 e AUD-01.3 com `AUDITORIA_CONCLUIDA` (AUD-01.2/3
  integradas via PR #83); MASTER 03A e 03A.1 `ENCERRADA`; MASTER 04 `PARCIAL_LOCAL`; MASTER
  04-R `VERIFICACAO_PARCIAL`; MASTER 04-R1 `AUDITORIA_CONCLUIDA`; AUD-02 `RECOMENDADA`,
  **não iniciada e sem autorização**.
- **Trabalho local preservado:** HTMLs do MASTER 04 (13 no checkout principal, 11 no
  worktree `hf06f5`), scripts em `.workspace/tmp/hf-master-04/` e
  `.workspace/tmp/hf-master-04r/`, diagnóstico em `.workspace/logs/hf-master-04/` e backup
  `.workspace/archives/aud-01/20261222-0902/` (manifesto e SHA-256). O checkout principal
  está sujo de propósito e não foi alterado. `.workspace/` é local, não sincroniza.
- **Pendências:** HTMLs não consolidados; ausência de F2/G2/H; defeitos audiovisuais
  conhecidos de F/G; investigação HyperFrames futura; auditoria de worktrees; auditoria de
  engenharia de contexto (memória/skills/MCP/`.ai-memory.toml`, candidata a AUD-02);
  ausência de relatório dedicado 06F; consolidação de documentos históricos/planejamento
  (P-09); decisões comerciais/editoriais do titular (P-10). Ver
  [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md) §4.
- **Validações executadas na entrega:** `python tools/validate_docs.py` (somente leitura),
  `python tools/tests/test_validate_docs.py` e `git diff --check`; sem suítes de
  render/audiovisual.
- **Próxima ação segura:** a AUD-01.4 conduz a integração controlada: a PR #83 já está
  integrada na `main`; a branch da PR #82 foi atualizada com a main e está em reconciliação
  documental. Revisar/decidir a PR #82 (Draft) sem merge automático. Aguardar pedido
  explícito do titular para qualquer missão além desta; para retomar, seguir os 12 passos de
  [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md). **Não** retomar MASTER 03A ou
  outra missão encerrada por `.workspace/logs/.../execution-state.json` (é registro
  operacional histórico) e **não** iniciar AUD-02 sem autorização.

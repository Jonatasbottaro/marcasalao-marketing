# HF-FIRST-03 — Criativo IA implementado (proposta estaginada com provedor simulado homologado)

**Parecer geral: GO TÉCNICO — HOMOLOGAÇÃO COM PROVEDOR SIMULADO.** Nenhuma
chamada externa foi feita; provedor real **não** homologado (ver §U).

## A. Base Git

`main` @ `86a330fa` (pós-PR #65) → branch `feat/hf-first-03-criativo-ia`,
worktree `.workspace/worktrees/hf03`. Commits: `6bd65f38` (backend),
`9215f264` (interface+prova), + este docs. Checkout principal intocado.

## B/C/D. Infra encontrada, reutilizada, nova

Reutilizado sem duplicar: `llm_adapter.TextModelAdapter`
(`POST /v1/chat/completions`, JSON envelope, erros tipados com timeout),
`studio_connections.resolve_for_project` + `record_call` (Conexões por
projeto com cofre), legado `STUDIO_LLM_*`/`llm-config.json`
(`load_llm_config`), `studio_planning.validate_and_stage_suggestion` +
`accept_suggestion` (validação da platform, fingerprint anti-409,
`allowOutdated` explícito), catálogo de presets (`studio_presets`),
`get_tenant_brand` (projeção segura da marca), suíte de navegador Playwright
existente. **Novo** (justificado): `tools/studio_creative.py` (disponibilidade,
contexto, validação da proposta, conversão para `PlanningSuggestion`),
`tools/studio/creative.js` + seção no modo Planejamento, habilitação do modo
`ai-creative` pela disponibilidade real nas duas interfaces, endpoints
`GET /api/creative/status` e `POST /api/works/creative/propose`, prova
`ci_studio_ai_creative_journey_proof.py` e `test_studio_creative.py` (12).

## E. Disponibilidade

Estados sem nenhuma chamada: `ready` por **Conexão** selecionada para o
projeto (mesma resolução de `generate_with_local_model`) ou pelo **legado**
(`load_llm_config` habilitado); `disabled` sem nenhum dos dois;
`invalid` com configuração quebrada. O gate de criação/salvamento do modo
`ai-creative` aceita env **ou** Conexão (antes só env). Sem conexão/modelo, a
option fica desabilitada com rótulo honesto e o guiado segue intacto.
Status nunca expõe segredo/endpoint com credencial.

## F/G/H. Contexto e orçamento

`build_context` monta as 6 camadas do prompt master a partir das fontes
oficiais: instruções estáveis (system prompt fixo v1), marca
(`get_tenant_brand`: nome/tagline/domínio/paleta/tipografia/`forbiddenClaims`
limitadas), catálogo **subconjunto** (perfis de vídeo permitidos do projeto +
presets allowlisted do tenant compatíveis com o formato escolhido), trabalho
(ideia/briefing truncados por campo com marca, mídia só id+tipo, ≤40 refs) e
solicitação como **dado delimitado** (`<<< >>>`, com regra explícita de que
texto do usuário não é instrução). Limites: instrução ≤2000 chars (erro
explícito acima), contexto total ≤14000 chars (erro explícito, sem truncar
regras obrigatórias). Rastreabilidade: `promptVersion`, hash SHA-256 do
contexto, tenant/perfil/presets incluídos gravados no registro estagiado
(sem prompt bruto, sem instrução completa além do contador de caracteres).

## I/J/K/L/M. Contrato, geração, validação, aceite

Saída do modelo validada deterministicamente (`validate_proposal`): campos
fechados, tipos/limites, `profileId` ∈ permitidos, `presetId` ∈ catálogo
allowlisted do tenant compatível com o formato, cenas 1–8 com durações
inteiras; com preset, quantidades e durações **exatamente** as do preset
(autoral, lição da HF-FIRST-02); sem preset, total 3–90 s; `mediaId` só se
existir no trabalho; `forbiddenClaims` do tenant rejeitam a proposta.
Aprovada, a proposta vira **duas `PlanningSuggestion` estaginadas** (briefing
+ creative, validadas pelo núcleo platform) — aceite humano pelo fluxo
existente, com `allowOutdated` explícito só na segunda incorporação do par.
Nada é aplicado, renderizado ou publicado sem aceite; o preset sugerido é
apenas sugestão navegável (aplicação continua manual em Modelos comerciais).

## N/O. Interface e presets/HyperFrames

Seção “Criativo IA” no modo Planejamento (clássica; a Astryx compartilha o
DOM de planejamento): “O que você deseja produzir?”, formato derivado do
trabalho, gerar com estado de carregamento e trava de duplicidade, proposta
legível (conceito/público/gancho/cenas com narração separada/recursos),
aceitar/regenerar/ver preset. Erros preservam a ideia digitada e não mostram
stack trace. Preset sugerido respeita duração autoral; exportação segue a
Fila existente (VIDEO CLEAN inalterado).

## P/Q. Persistência, reabertura, multimarca

Provado na jornada em navegador: `productionMode`, briefing aplicado e
sugestões persistem após reload/reabertura; segunda marca (Multitrack Hub)
gera proposta própria a partir do seu contexto, sem referências ao trabalho
anterior; mode gate por tenant via Conexão do projeto.

## R/S/T. Segurança, custos, simulado

Segurança testada: injeção no briefing tratada como dado, preset inventado
rejeitado, mídia inexistente rejeitada, claim proibida rejeitada, segredos
ausentes do contexto/status/respostas, fingerprint defasado → conflito 409
sem sobrescrever. Custos: limites de entrada/saída por validação de tamanho,
timeout do adaptador existente, `record_call` com usage quando o provedor
informa; sem retries automáticos novos. Simulado: stub HTTP local
`/v1/chat/completions` determinístico (válido, JSON quebrado e preset
inventado por marcador na instrução) usado só em teste; nenhum fallback
simulado em produção — indisponível é indisponível.

## U. Provedor real

**NÃO EXECUTADO** (sem autorização para chamadas externas nesta missão).
Roteiro curto para homologação posterior: conexão/modelo configurados na aba
Conexões; máx. 3 chamadas sintéticas (ideia da fixture Marca Salão);
timeout configurado; critérios: JSON válido no contrato, preset/perfil
permitidos, sem segredos no log sanitizado; evidências: status da conexão,
registro em `record_call` e proposta estagiada (sem prompt bruto).

## V. Audiovisual

**NÃO EXECUTADO nesta missão** (pipeline de entrega intocado; homologação
audiovisual da HF-FIRST-02 preservada). Nenhum render novo foi necessário:
o Criativo IA não altera fila, adaptador HyperFrames nem contratos de
composição.

## W/X. Testes e evidências

Platform 1138 (1131 pass, **7 skip** symlink EPERM) · typecheck OK ·
smoke **508 (507+1 skip)** · fast **577 (576+1 skip)** — módulo
`test_studio_creative` (12) registrado no runner (fast 39/smoke 35, pins
atualizados) · dirigidos do guiado/UI-sync/tenant OK · doctor 0/0 ·
`--check` ready 6/6 · navegador: jornada do Criativo IA (2 marcas + erro
controlado), jornada guiada (regressão) e Astryx (0 exceções JS) aprovadas;
shots em `.workspace/logs/hf03-creative/` (locais).

## Y/Z. Regressões

Guiado operacional sem LLM, com stub e entre marcas (prova guiada reexecutada
no HEAD). Avançado: default legado preservado (`advanced` para trabalhos sem
campo; suíte `test_studio_guided_mode` verde); nenhum trabalho existente tem
o modo alterado silenciosamente.

## AA/AB. Arquivos, commits, PR

Commits: `6bd65f38` backend+testes, `9215f264` UI+prova, + este docs.
Branch pushada em fluxo normal; **PR Draft** aberta sobre a `main`
(número na entrega). Sem merge, sem auto-merge, branches/worktrees preservadas.

## AC. Bloqueios

Provedor real não homologado (aguarda autorização específica); preset
sugerido não é aplicado automaticamente (escolha manual em Modelos — por
desenho); skips de symlink ambientais; reuse proof R4.1 segue fora de escopo.

## AD. Próxima missão

**HF-FIRST-04** — formalizar o modo avançado (hoje é o Studio completo
herdado) e depois HF-FIRST-05 (integração dos três modos) / HF-FIRST-06
(primeira campanha). Antes: homologação com provedor real (§U) quando o
titular autorizar chamadas.

## AE. Handoff da estação

Raiz `D:\Documentos\GitHub\marcasalao-marketing`; worktree
`.workspace/worktrees/hf03` (branch `feat/hf-first-03-criativo-ia`);
ferramentas reutilizadas de `.workspace/tools/` (node 24 portátil, ffmpeg,
gitbash, pyvenv-hf02, pw-browsers) e criado apenas
`.workspace/tmp/hf03-setup/` (caches) + logs `hf03*`. Nenhum arquivo do
projeto fora da raiz.

## Pareceres

- Funcional: **GO TÉCNICO — HOMOLOGAÇÃO COM PROVEDOR SIMULADO**
- Engenharia de contexto: **GO COM RESSALVAS** (limites por contagem de
  caracteres, sem medição de tokens do provedor)
- Segurança: **GO COM RESSALVAS** (stub local não exercita provedor remoto;
  SSRF fica a cargo da validação de endpoint já existente no adaptador)
- Navegador: **GO** (ambas as interfaces, duas marcas)
- Provedor real: **NÃO EXECUTADO**
- Audiovisual: **NÃO EXECUTADO nesta missão** (inalterado desde a HF-FIRST-02F)
- Integração Git: **GO PARA REVISÃO** (PR Draft; merge não autorizado aqui)

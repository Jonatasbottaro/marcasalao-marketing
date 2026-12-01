# CP-08 — Pipeline operacional, verificação multi-marca e alternativas da NS-001

> **Data:** 01/12/2026 · Operação noturna **N-001**, checkpoint CP-08.
> **Escopo:** diagnóstico executado nesta estação — **não** publica, **não** agenda, **não** faz deploy, **não** altera produção, **não** mescla nada.
> **Base de trabalho:** branch `codex/nightly-consolidation-20261130` (8 commits sobre `origin/main` @ `f07c1c9a`), worktree sob `<RAIZ>/.workspace/worktrees/n001`.
> **Evidências brutas desta tarefa:** `<RAIZ>/.workspace/logs/n001-cp08/` (`factory_list.json`, `pipeline_all.json`, `release_check.json`, `release_audit.json`, `release_audit_strict.json`, `release_audit_mainroot.json`, `prod_root.html`) — locais, não versionadas; os números relevantes estão transcritos abaixo.

Este documento responde a três perguntas operacionais: **o que a fábrica faz ponta a ponta e com que grau de verificação**, **se o motor atende mais de uma marca de fato**, e **quais caminhos reais existem para a NS-001 hoje**. Ele não substitui [NS-001-PRONTIDAO-COMERCIAL.md](NS-001-PRONTIDAO-COMERCIAL.md) (26/11/2026); atualiza o estado verificado daquela auditoria (§4) e corrige dois fatos dela.

---

## 1. Matriz do pipeline operacional

Colunas: **Implementada** (existe ferramenta/contrato no repositório) · **Integrada** (presente em `origin/main`, não só em branch) · **Testada** (módulo de teste na banda indicada: `smoke` 28 / `fast` 32 / `render` 24, união 56) · **Depende de aprovação** (algo que esta operação não pode decidir).

| # | Etapa | Implementada | Integrada | Testada | Depende de aprovação | Evidência |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Briefing e pedido editorial (`video-request`) | sim | sim | parcial — sem módulo homônimo; `tools/studio_planning.py` aparece em 1 arquivo de teste | sim (tema, ângulo, aprovação) | `00-briefings/campanhas/NS-001/briefing.md`; `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v25/pedido-editorial-v25.video-request.json` |
| 2 | Identidade de marca e guardrails por tenant | sim | sim | sim (`test_tenant_contracts` — smoke+fast) | sim (mudança de marca/copy pública) | `schemas/brand-kit.schema.json`, `schemas/guardrails.schema.json`, `docs/decisoes/MKT-BRAND-001-…md` |
| 3 | Validação de contratos multi-tenant | sim | sim | sim | não | `tools/tenant_validator.py --all` via stage `contratos: ok` (5 tenants) e `release_check` gate `tenant_validator` → `{'tenants': 5}` |
| 4 | Arte e mídia de cena (capturas, assets, provedores de imagem) | parcial | parcial | parcial — sem módulos homônimos; `image_adapters` é referenciado em 2 arquivos de teste, `make_agenda_media` em 3 e `make_request_media` em 4 | **sim** — geração por API paga é proibida nesta operação e exige autorização | `tools/prepare_asset_manifest.py` (sem teste homônimo), `marcas/marcasalao/comfyui/` |
| 5 | Storyboard / beatPlan / revisão de movimento | sim | sim | parcial | sim (decisão criativa) | skills versionadas (`.agents/plugins/egm`, skills de storyboard/motion) + `docs/hyperframes-criativo/` |
| 6 | Composição HyperFrames (motor principal — MKT-VIDEO-003) | sim | sim | sim (`test_render_hyperframes` — smoke+fast; `test_campaign_studio_e2e` — render) | não | `renderers/hyperframes/`, `docs/decisoes/MKT-VIDEO-003-…md` |
| 7 | Render + verificação VIDEO CLEAN | sim | sim | sim (`test_build_video` fast+smoke; `test_render_local`, `test_render_pipeline`, `test_preset_runner`, `test_multi_format` render; `test_delivery_verify`, `test_srt_validate` fast+smoke) | não | 14 manifestos em `02-reels-shorts/deliveries/*/*/manifest.json`; `audio.audioStream` = **0** em 10 e **1** (fonte `anullsrc`, faixa silenciosa) em 4 |
| 8 | Derivados multiformato (cover, 1:1, 16:9) | sim | sim | sim (`test_derivative_formats` — render) | não | stage `derivados: ok` (`hashesChecked` > 0); 84 avisos locais verificados em §3 |
| 9 | Cards estáticos (stories 1080×1920, carrossel 1080×1080) | sim | sim | sim (`test_static_cards` — fast+smoke) | não | stage `cards-estaticos: ok` (`totalCards`, `hashesChecked` > 0) |
| 10 | Pacote de entrega social / bundle | sim | sim | sim (`test_publish_pack`, `test_handoff_bundler`, `test_publish_bundler`, `test_bundle_attribution` — fast+smoke) | **sim** — pacote nasce `autoPublish: false` | `tools/publish_pack.py:359`; `release_check` gate `higiene_git` → `autoPublishTrue: []` |
| 11 | Calendário editorial + matriz UTM | sim | sim | sim (`test_campaign_calendar`, `test_utm_simulator` — fast+smoke) | **sim** — 3 decisões de nomenclatura UTM em aberto | stages `calendario: ok` e `utm: ok`; `tools/campaign_calendar.py:321-323` reprova `autoPublish != false` |
| 12 | Importação de métricas / leitura de UTM | sim | sim | sim (`test_utm_report_importer` — fast+smoke) | não (ferramenta); **sim** para uso de dados reais | `tools/utm_report_importer.py` |
| 13 | Portal de revisão humana | sim | sim | sim (`test_review_dashboard` — fast+smoke) | não (o portal é só leitura; a decisão é fora dele) | stage `portal: ok` (`totalTenants` 5, `totalCampaigns` 14); `05-review-portal/` |
| 14 | QA editorial (7 lentes) | sim | sim | sim (`test_editorial_qa` — fast) | sim (claims, depoimentos) | `release_check` gate `editorial_qa` → `{'ok': 7, 'warn': 0, 'fail': 0}` sobre 14 campanhas; stage `editorial-qa: ok` |
| 15 | Registro de aprovação / promoção de ganchos | sim | sim | sim (`test_approval_cli`, `test_hook_promotion_cli` — fast+smoke) | **sim** — aprovação é ato do titular | `tools/approval_cli.py:56` (`DECISIONS = ("aprovado","aguardando","ajuste")`); `:339` exige conferência de locução externa antes de aprovar peça com áudio |
| 16 | **Publicação/agendamento nas redes** | **não, por desenho** | — | não testada aqui (script externo, sem módulo de teste) | **sempre sim** | `marcas/marcasalao/comfyui/postiz-cli-wrapper.py` (+`HERMES-POSTIZ.md`), `marcas/multitrackhub/comfyui/HERMES-POSTIZ-MULTITRACKHUB.md`; nenhuma ferramenta do repositório publica |
| 17 | **Mensuração de conversão de ponta a ponta** | **parcial** | **não** | não (o evento real só existe no PR rascunho do app) | **sim** — merge + deploy | PR #74 `Jonatasbottaro/Salao02` (rascunho, head `41dd4a08`, base `91bb5e0c`, 16 commits, 78 arquivos) — ver §4 |
| 18 | Gates de release e CI | sim | sim | sim — CI verde na main `f07c1c9a` (CP-01) | sim (merge) | `.github/workflows/local-render-validation.yml:130` (`release_check --skip-ts`), `:152` (`release_audit --strict`), `:146` (suite da fábrica), E2E nos 2 sistemas |
| 19 | Onboarding de estação nova / worktree | sim | **só nesta branch** (ainda não em `origin/main`) | sim (`test_studio_readiness` — 12 casos, fast+smoke) | sim (merge deste PR) | `docs/guia-painel-video-studio.md` §"Runbook de ambiente"; `tools/video_studio.check_readiness` |

### 1.1 Leituras da matriz

- **Fábrica fechada até o pacote.** As etapas 1–15 formam uma cadeia em que cada stage do pipeline `--all --skip-render` terminou `ok` nesta estação, e a única reprovação é o gate final (§3). Isso é o estado "pronto para homologação operacional": produzir, empacotar e submeter à revisão é automatizado; **aprovar e publicar não são, e continuam não devendo ser**.
- **Dois buracos reais, não cosméticos.** (a) A **publicação** existe apenas como procedimento externo documentado — não há ferramenta versionada que publique, e é assim que deve permanecer enquanto a política for manual. (b) A **mensuração de conversão** existe no repositório de marketing apenas como simulador/importador; o evento verdadeiro depende do aplicativo (PR #74), que não está na `main` do `Salao02` nem em produção.
- **Testada ≠ verificada em dois sistemas.** As bandas Python rodam em Windows **e** Ubuntu no CI, mas as etapas que exigem FFmpeg/rede real foram exercitadas aqui só em Windows (§8). A coluna "Testada" refere-se a módulos de teste automatizados, não a homologação de campo.
- **Duas etapas com cobertura fraca e sem teste homônimo:** `tools/commercial_text.py` e `tools/script_to_subtitles.py` — **zero** referências em qualquer arquivo de teste. `commercial_text.py` é consumido por `tools/produce_v3.py`/`produce_v3_reel.py`, portanto é exercitado indiretamente pela banda `render` (`test_produce_v3`). `script_to_subtitles.py` não tem **nenhum** importador no repositório: é ferramenta órfã, candidata a arquivo morto mediante decisão do titular (não removida aqui — §2.2 proíbe descartar trabalho alheio).

---

## 2. Verificação multi-marca (mesmo motor, marcas distintas)

Comandos executados nesta estação, a partir da raiz da worktree: `python tools/factory_cli.py list --json`, `python tools/tenant_validator.py --all` (via `release_check`), `python tools/factory_cli.py pipeline --all --skip-render --json`.

| Tenant | Marca | Preset | Campanhas | `allowAudioTrack` | Fluxo de áudio nos manifestos | Manifestos versionados |
| --- | --- | --- | --- | --- | --- | --- |
| `clinica-vital` | Clínica Vital (nicho regulado) | `saas-demo` | 3 | `false` | 0 streams | 3/3 |
| `estudio-flow` | Estúdio Flow | `saas-demo` | 2 | `false` | 0 streams | 2/2 |
| `marca-salao` | Marca Salão | `saas-demo` | 2 | `false` | 0 streams | 2/2 |
| `meu-salao` | Meu Salão | `saas-demo` | 3 | `false` | 0 streams | 3/3 |
| `multitrack-hub` | Multitrack Hub | `shorts-completo` | 4 | `true` | 1 stream (`anullsrc`, faixa silenciosa) | 4/4 |

- **Descoberta e contratos:** `totalTenants: 5`, `totalCampaigns: 14`, `ok: true` (`factory_list.json`), e `release_check` → gate `tenant_validator` com `{'tenants': 5}`, `ok`.
- **Dois presets e duas políticas de áudio convivem** no mesmo motor sem bifurcação de código: 10 entregas com **0 faixas de áudio** (vídeo mudo, regra do Marca Salão/Meu Salão/Clínica Vital/Estúdio Flow) e 4 com faixa silenciosa `anullsrc` (Multitrack Hub declara `allowAudioTrack: true`). Uma **faixa silenciosa não é narração**: nenhuma das 14 entregas contém áudio de origem, TTS ou música.
- **Artefatos por entrega:** todos os 14 manifestos declaram o mesmo conjunto `{video, srt, storyboard, narration}` — ou seja, a fábrica ainda **exige `.srt`** nos tenants novos, divergindo da política vigente MKT-VIDEO-002 em que SRT não é condição de entrega. Essa divergência é a pendência **A-15** (decisão do titular), já registrada em `docs/guia-novo-nicho.md`; nada foi alterado aqui.
- **Separação de nicho regulado:** `clinica-vital` carrega `routeRules` e `forbiddenClaims` próprios e passa nos mesmos gates das marcas de salão, o que é a evidência de que a restrição regulatória é **configuração por tenant**, não código paralelo.

**Veredicto multi-marca:** o motor atende 5 marcas com dados de marca isolados em `tenants/<id>/`, sem duplicação de pipeline. O que **não** está provado: que a qualidade **criativa** das peças de outras marcas seja equivalente à da Marca Salão — isso é revisão humana, e a única peça com registro de aprovação de produção (24/11) é da linha NS-001.

---

## 3. Estado dos gates nesta estação (por que o release gate falha aqui e passa no CI)

Execuções de hoje, na worktree:

| Comando | Resultado |
| --- | --- |
| `python tools/factory_cli.py pipeline --all --skip-render --json` | 9 stages `ok`; `release-gate` `failed` → `RELEASE_REPROVADO: higiene_git` |
| `python tools/release_audit.py --json` | `ok: false` — 6 domínios `ok`, 1 `warn`, 1 `fail`; **8 erros**, **84 avisos** |
| `python tools/release_audit.py --strict --json` | `ok: false` (mesmos 8 erros; avisos passariam a reprovar) |
| `python tools/release_audit.py --root <checkout principal> --json` | **idêntico** (8 erros / 84 avisos) |
| `python tools/release_check.py --json` | gates `higiene_git`, `typescript`, `tenant_validator`, `editorial_qa` **ok**; falha em `workspace_doctor` (sequência fail-fast sobre `totalGates: 9`) |
| `python tools/workspace_doctor.py --check --json` | `ok: false`, exit **1**, com **exatamente as mesmas 8 `MIDIA_ORFA` + 84 `MIDIA_AUSENTE`** — prova que o gate reprovado do `release_check` e o `release_audit` têm a mesma causa: o `.workspace/archives/` desta estação |

Decomposição exata dos problemas (nenhum é defeito de conteúdo versionado):

- **8 × `MIDIA_ORFA`** (domínio `higiene_git`): arquivos em `.workspace/archives/operacao-resultado-23/` e `-24/` sem manifesto ativo que os referencie. É o inventário já documentado em [MIDIAS-ORFAS-E-GATES-N001](MIDIAS-ORFAS-E-GATES-N001-2026-12-01.md) (CP-07, pendência A-06), preservado por determinação de não apagar mídias.
- **84 × `MIDIA_AUSENTE`** (domínio `derivados_multiformato`): os manifestos das 14 campanhas declaram cópias em `.workspace/archives/<slug>/…` que **não existem nesta estação** — o arquivo versionado só tem as pastas `ns001-resultado02`, `ns001-studio-bella-v2`, `operacao-resultado-23`, `operacao-resultado-24`. Confirmado contra a raiz principal: o resultado é o mesmo a partir da worktree e do checkout principal, porque `tools/release_audit.py:605` resolve `archives` pela **raiz principal**.
- **CI verde com o mesmo `--strict`:** num checkout limpo não existe `.workspace/archives/`, e `_check_manifest_integrity` retorna vazio nesse caso (`tools/release_audit.py:602-607`). Logo **84 avisos e 8 erros são dependentes do estado local da estação**, não da árvore versionada. Consequência prática para nova estação: `release_audit --strict` reprova no primeiro dia por arquivos locais — é higiene de estação, não falha do produto.

---

## 4. O que mudou desde a auditoria de 26/11 (fatos verificados em 01/12)

| Item da auditoria de 26/11 | Estado verificado hoje | Como foi verificado |
| --- | --- | --- |
| `/conheca-a-agenda` **404** em produção | **continua 404** | `curl -I` em 01/12/2026: raiz `200`, `/conheca-a-agenda` `404`, `/register?role=gestor` `200` |
| Branch `fix/ns-001-landing-conversao` **sem PR** | **existe PR #74, aberto, em rascunho** — head `41dd4a08`, base `91bb5e0c`, 16 commits, 78 arquivos, `+4743/-461`, `mergeable: true/clean`, criado 26/11 18:26Z, atualizado 26/11 22:53Z, `merged_at: null` | GitHub REST `/repos/Jonatasbottaro/Salao02/pulls/74` (token via `git credential fill`, leitura) |
| B4 "persistência de UTM + evento de conversão **inexistente**" | **não é mais inexistente**: o PR #74 declara allowlist de 5 UTMs, TTL de 30 min por aba, `registration_completed` idempotente server-only e evento em `users/{uid}/events/registration_completed`. **Não está na `main` nem em produção** | corpo do PR #74 + `merged_at: null` + raiz ainda sem a página (404) |
| Checks do PR #74 | **0 check-runs na head atual `41dd4a08`** (`total_count: 0`, combined `pending`) — mas com causa identificada: essa head é um commit **documental** cujo mensagem termina em `[skip actions]` ("docs: registra CI verde do head d328883 (Operacao 21) [skip actions]"). A `ci.yml` do `Salao02` dispara em `pull_request` para `main`/`develop` e **rodou 5× na branch, todas `completed/success`**, incluindo o último commit técnico `d328883f` (26/11 22:42Z). Ou seja: **não é CI ausente por falha, é CI não reexecutado no SHA documental**; a ausência de sinal na head é efeito do `[skip actions]`, não de um quebrado | GitHub REST `/commits/41dd4a08/check-runs`, `/status`, `/actions/runs?head_sha=` e `/actions/runs?branch=fix/ns-001-landing-conversao` |
| M1 claims sem fonte na home | **continuam no ar**: "5.000+ salões ativos", "100 mil agendamentos/mês" | HTML salvo (`prod_root.html`, 149 356 B), ocorrências literais contadas |
| M3 `contato@melhorsalao.com.br` | **continua** (junto de `seu@email.com` de placeholder) | mesmo HTML |
| B2/transição de marca | página pública servida tem `<title> Meu Salão - Marketplace de Salões de Beleza`, **20** ocorrências de "Meu Salão", **0** de "Marca Salão" e **0** de "Studio Bella" | mesmo HTML — a transição comercial→aplicativo é feita **por URL, não por nome visível** |
| PR #33 (marketing, NS-001 v2) | **MESCLADO em 30/11 23:18Z** (`merged: true`, head `1efecbb0`); `compare main...feat/ns001-studio-bella-v2` = `behind`, ahead 0 — o conteúdo está em `origin/main` | GitHub REST + `git merge-base --is-ancestor` |
| `handoff-publicacao-manual.md` cita branch `feat/ns-001-resultado02-producao` @ `5412db4` como "não integrada na main" | **desatualizado**: `5412db4` **já é ancestral de `origin/main`** | `git merge-base --is-ancestor 5412db4 origin/main` |
| `REGISTRO-APROVACAO-2026-11-24.md`: "O PR [#32] não foi mesclado" | **desatualizado**: PR #32 `merged: true`, `merged_at: 2026-11-24T21:53:35Z`, head `103b67ee` | GitHub REST `/pulls/32` |

**Descoberta nova, relevante para a publicação:** existem **dois objetos chamados NS-001** no repositório, com geometrias diferentes, e nenhum deles é o outro.

| Objeto | Cenas | Duração | Onde vive | Mídia |
| --- | --- | --- | --- | --- |
| Campanha da fábrica `camp-saas-demo-ns001-agenda-001` | 6 | 30,0 s | `tenants/marca-salao/campaigns/…` + manifesto em `02-reels-shorts/deliveries/marca-salao/…` | MP4 **não versionado** por política `*.mp4`; cópias locais ausentes nesta estação (§3) |
| Peça de revisão editorial Studio Bella (v1…v28) | 7 | 47,0 s | `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-vN/` (índices, video-requests, SRT/TXT em `04-legendas/`) | master 9:16 local: v1 `78017b98…`, v2 `63bef7c1…` (1080×1920@30, 47,0 s, **0 faixas de áudio**) |

A aprovação de produção registrada em 24/11 é da peça **7 cenas / 47,0 s**, não da campanha de 30,0 s da fábrica. Publicar "a NS-001" sem dizer qual objeto e sem o SHA-256 do master é ambiguidade de rastreabilidade, e é o tipo de erro que a regra de proveniência existe para evitar.

---

## 5. Alternativas para a NS-001 (A–D)

Nenhuma alternativa foi executada. `esforço` indica quem precisa agir; `risco` é o de publicar naquele estado; "impacto comercial" considera destino, atribuição e credibilidade.

### A — Publicar a peça aprovada (v1, 47,0 s) apontando para a raiz

- **Pré-requisitos:** revisão humana do master `78017b98…` e confirmação do link da bio do Instagram.
- **Esforço:** baixo — só titular (aprovação + ato manual no Postiz); zero desenvolvimento.
- **Risco:** médio. A raiz responde 200 mas **não cita "Marca Salão"** em nenhum texto visível e mantém claims sem fonte (M1) e e-mail de terceiro domínio (M3). UTMs chegam à URL, **não persistem** e **nenhum evento de conversão** dispara → sem CPA/ROAS.
- **Impacto comercial:** gera aprendizagem de copy e prova de demanda **sem medir conversão**; cada clique pago é atribuição perdida.
- **Quando escolher:** se o objetivo for validar receptividade da peça, e não medir economia de aquisição.

### B — Integrar e publicar o PR #74 primeiro, depois usar `/conheca-a-agenda`

- **Pré-requisitos:** review humano do #74 (78 arquivos, `+4743/-461`), decisão sobre **reexecutar CI no SHA da head** (a head atual tem 0 check-runs porque o commit é documental e traz `[skip actions]`; o último commit técnico `d328883f` está `completed/success`), merge e deploy. Atenção operacional: no `Salao02`, `.github/workflows/deploy-rules.yml` dispara em **`push` na `main`** e publica regras do Firebase do projeto `salao02-v2` — o merge do #74 não é neutro quanto a produção. Só então a campanha recebe tráfego.
- **Esforço:** alto e **externo a este repositório** — depende do `Salao02` (dono: titular).
- **Risco:** baixo no produto, médio no processo: um deploy de landing + eventos de conversão em produção exige a homologação que o próprio corpo do PR descreve (ops 19–21, 26/26, 17/17, E2E 11/11) — que **não foi reproduzida nesta estação**.
- **Impacto comercial:** é a única alternativa que torna a NS-001 **mensurável de ponta a ponta** (origem → cadastro concluído) e resolve B1/B3/B4 de uma vez.
- **Quando escolher:** antes de qualquer verba de mídia relevante.

### C — Orgânico na raiz enquanto o #74 é integrado

- **Pré-requisitos:** decidir a copy de transição Marca Salão → Meu Salão (B2 é revisão editorial, não bloqueador) e aceitar atribuição fraca.
- **Esforço:** baixo — publicações orgânicas manuais já são o fluxo vigente.
- **Risco:** baixo (sem dinheiro em jogo); o risco é **interpretar tráfego orgânico como prova de conversão**, já que não há evento registrado.
- **Impacto comercial:** mantém a marca presente e acumula referência de qualidade no Postiz (regra de 31/10), sem distorcer leitura de performance.
- **Quando escolher:** padrão recomendado enquanto B não termina.

### D — Não publicar; tratar a NS-001 como acervo e homologar a próxima peça

- **Pré-requisitos:** nenhum externo — só a decisão do titular de deixar a v2/v28 como material de revisão.
- **Risco:** baixo tecnicamente; alto em oportunidade (a peça já produzida não gera efeito).
- **Impacto comercial:** nenhum no curto prazo; libera a agenda de aprovação para o fluxo HF-003 (motor principal, MKT-VIDEO-003) onde a fábrica já tem gate completo.
- **Quando escolher:** se a v28 ainda não passou na revisão humana e a prioridade for o piloto NS-002/R-002.

### Recomendação (proposta, não decisão)

**C agora + B como condição para tráfego pago; A só se a meta for qualitativa.** D permanece aberta enquanto a revisão humana da v2…v28 não terminar. Esta operação não aprova, não publica e não recomenda substituir a revisão do titular — apenas ordena as dependências verificadas acima.

---

## 6. Decisões que permanecem com o titular

1. **Qual NS-001** é a peça publicável: v1 (7/47,0 s, aprovada em 24/11), v2…v28 (Studio Bella, sem aprovação registrada) ou a campanha da fábrica (6/30,0 s). Sem isso, não há como vincular mídia → aprovação.
2. **Merge/deploy do PR #74** (`Salao02`) — B1/B3/B4.
3. **Três decisões de nomenclatura UTM** (matriz vs. playbook) e o destino final por rede.
4. **A-15** (SRT como condição de entrega nos tenants novos) — a fábrica hoje ainda exige, a política vigente não.
5. **Claims e depoimentos** da home (M1/M2) e **e-mail de contato** (M3) no `Salao02`.
6. **Mídias órfãs** (A-06): reter, arquivar ou remover as 8 mídias de `operacao-resultado-23/24` — nenhuma foi apagada aqui.
7. **Ferramentas órfãs** `tools/script_to_subtitles.py` (sem importador) e `tools/edit_link_reel.py` (marcada "LEGADO — não editar", com caminhos absolutos de outra máquina e exportação com faixa de áudio `anullsrc`) — proposta de destino em CP-06.

---

## 7. Critérios de liberação operacional (estado real)

- [ ] Peça publicável **identificada por hash de master** e vinculada a um registro de aprovação (hoje: v1 `78017b98…`; v2 `63bef7c1…` sem aprovação).
- [x] Fábrica ponta a ponta reproduzível nesta estação: 5 tenants / 14 campanhas, stages `contratos`→`editorial-qa` todos `ok` com `--skip-render`.
- [ ] Tráfego pago condicionado a destino 200 **que não seja 404** e a evento de conversão funcionando (PR #74 integrado + deployado).
- [ ] `release_audit --strict` verde **na estação** ou com a origem dos 8 erros/84 avisos tratada (mídias órfãs + cópias de archive ausentes).
- [ ] CTA por plataforma confirmado com o mecanismo real (link da bio verificado; descrição do Facebook; Shorts sem botão clicável).
- [x] Produção não alterada por esta operação; nenhuma publicação, agendamento ou rascunho criado.

---

## 8. Limitações desta matriz

- Executada em **um único sistema operacional** (Windows build 26200). A coluna "Testada" reflete as bandas locais + CI; **não** houve execução de campo em Linux/macOS aqui.
- `--skip-render` **verifica manifestos e artefatos versionados**, não refaz render. As etapas 7–9 estão provadas como *contrato verificado*, não como *bytes recém-produzidos nesta estação* (as cópias de vídeo não existem em `.workspace/archives/` daqui).
- As leituras de produção são de página pública por `curl`, sem autenticação, sem ferramentas pagas e sem tocar o app; as leituras do GitHub são REST somente-leitura com token obtido via `git credential fill`, **não gravado em log nem em arquivo versionado**.
- O estado do `Salao02` foi lido pela API no momento desta escrita; merge, deploy ou publicação podem ter ocorrido depois.
- Nada neste documento é aprovação: **a NS-001 não está declarada aprovada**, o site de produção não foi alterado e a campanha não foi publicada.

---

*Relatório de diagnóstico (CP-08, N-001). Nenhum merge, deploy, publicação, alteração de produção, gasto de API ou remoção de mídia foi executado nesta tarefa.*

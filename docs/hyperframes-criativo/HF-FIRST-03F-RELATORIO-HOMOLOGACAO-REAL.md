# HF-FIRST-03F — Finalização do Criativo IA: aceite seguro, edição, provedor real e render originado

## A. Git e HEAD

Base `main` @ `86a330fa`; branch `feat/hf-first-03-criativo-ia` (worktree
`hf03`), HEAD ao fim da missão registrados na entrega. PR **#66 Draft**
atualizada por push normal; nenhum merge.

## B. Revisão da HF-FIRST-03

Implementação conferida no código (não só no relatório): disponibilidade,
contexto, validação, estagiamento duplo, aceite, UI e provas — conforme
descrito no relatório da HF-FIRST-03, com as lacunas tratadas abaixo.

## C/D. Aceite duplo, concorrência e persistência

O aceite em duas chamadas com `allowOutdated` na segunda permitia que uma
edição manual entre os dois aceites fosse sobrescrita silenciosamente.
**Correção:** `studio_creative.accept_pair` executa briefing+creative sob
**um único lock** (RLock existente), verificando antes: registros presentes
neste trabalho, `pairId` mútuo entre os dois, mesma base de fingerprint e
nenhuma mudança desde a geração. Divergência → `CREATIVE_CONFLICT` sem
aplicar nada; par de outro trabalho → `NOT_FOUND`; replay → conflito.
Provado por testes (`test_13`–`test_15`), incluindo edição manual
intermediária preservada e falha parcial nomeada (`CREATIVE_PAIR_PARTIAL`,
recuperável pela caixa de sugestões).

## E. Engenharia de contexto

Limites conferidos e mantidos (instrução ≤2000, contexto ≤14000 chars, ≤40
mídias), sem tokenizer novo e sem alegar equivalência caracteres↔tokens. O
prompt de sistema passou a enumerar o enum exato de `narrativeFunction`
(aprendo com a chamada real nº 2). Truncamentos só em campos opcionais do
trabalho, sempre marcados; regras obrigatórias nunca truncadas (estouro →
erro explícito).

## F. Transporte LLM

Revisão: endpoint validado (sem credencial embutida na URL — passadoa rejeitar
userinfo), timeout do configurado aplicado, resposta limitada a 2 MB
(`LLM_RESPONSE_TOO_LARGE`), logs só com metadados via `record_call`.
Authorization Keys `AQ.` **e** chaves padrão aceitas (sem filtro local de
prefixo — não havia nenhum); no host oficial do Google o adaptador envia
`Authorization: Bearer` **e** `x-goog-api-key`; nos demais hosts só Bearer.
Provedores locais continuam permitidos (sem bloqueio genérico de rede
privada — a conexão é configurada pelo operador no cofre).

## G. Edição de propostas

Editor implementado na seção Criativo IA: conceito/objetivo/público/tom/
mensagem/gancho/CTA editáveis, textos/títulos/narração/mídia por cena
(seletor de mídias do trabalho + descritor). “Salvar edição” revalida no
servidor inteiro (`validate_proposal`) e **reestagia** um par novo —
o histórico preserva a proposta anterior; edição inválida não destrói a
última válida (testes `test_15`).

## H. Regeneração parcial

`POST /api/works/creative/regenerate-field` para `hook`, `cta`,
`sceneNarration` e `sceneCaption`: altera só o campo autorizado, revalida a
proposta completa, preserva durações/preset/demais cenas e reestagia o par
sem aplicar nada. Provado com stub (`test_16`) e na jornada em navegador.
Regeneração **real** do gancho ficou fora do orçamento após a realocação
aprovada pelo titular (ver §M).

## I. Storyboard/timeline

Representação temporal na proposta: barra proporcional às durações com
início–fim por cena, textos, narração e estado da mídia (selecionada /
descritor / placeholder identificado). Sem editor audiovisual novo e sem
imagens fictícias apresentadas como reais.

## J. Presets

Sugestão continua **não autoaplicada**: a IA só pode indicar preset
allowlisted do tenant compatível com o formato, com durações autorais
exigidas na validação; a escolha segue manual em Modelos comerciais, com o
botão “Ver preset sugerido” levando até lá. Nenhuma allowlist foi alterada
pelo modelo ou por esta missão além da revisão já homologada da HF-FIRST-02F.

## K/L. Astryx e clássica

A mesma seção de Planejamento serve às duas interfaces; a Astryx ganhou a
habilitação do modo pela disponibilidade real (fetch de status na criação).
Jornada provada em navegador nas duas superfícies (criação Astryx + painel
clássico compartilhado), com foco/responsividade já cobertos na HF-FIRST-03.

## M/N/O/P. Provedor real, chamadas e qualidade

Conexão **“Gemini — Criativo IA”** (`google-gemini`, modelo
`gemini-3.8-flash` confirmado na listagem da credencial, endpoint
`/v1beta/openai/chat/completions`, timeout 120 s, chave só no cofre do
Windows), selecionada para `marca-salao-social` e `multitrack-hub-social`.
**3 chamadas de geração no total, sem retries automáticos nem fallback:**

1. **503 UNAVAILABLE** do provedor (“model currently experiencing high
   demand”) — sem proposta; contabilizada.
2. Resposta válida do provedor **rejeitada pela validação determinística**:
   `narrativeFunction` em texto livre (`"Abertura / Gancho"`). Tokens
   registrados: entrada 1272, saída 825, total 4132. O prompt do sistema foi
   reforçado com o enum exato (sem custo de chamada).
3. **Proposta válida e estagiada**: latência 100,55 s; tokens 1350/788/3947.
   Conceito de agenda digital/agendamento online, público de profissionais
   de beleza, tom comercial moderno, gancho direto (“ainda organizando os
   horários… em anotações no papel?”), 5 cenas coerentes (problema →
   demonstração → explicação → prova → CTA) com narrações completas e
   `mediaId`s reais do trabalho; preset `pc-saas-product-showcase` com
   durações autorais exatas; CTA para o domínio oficial; nenhum claim
   proibido. **Classificação: aceitável** (relevância/coerência/temporalidade
   boas; título grande da cena 1 no render veio do editor, não da proposta —
   ver §Q).

Regeneração real do gancho e proposta real Multitrack **não executadas**:
o titular realocou o orçamento para a nova tentativa Marca Salão
(isolamento e regeneração já provados com stub determinístico).

## Q/R/S/T. Render originado, ffprobe, narração/manifesto, reabertura

Após aprovação humana expressa, a proposta real aceita foi aplicada
(aceite atômico + aplicar aos editores) e renderizada pela Fila
(HyperFrames, perfil `instagram-reels-video`, item `item-89286b84bc` →
`completed`): **H.264 1080×1920@30, 25,0 s, 1 stream de vídeo, 0 de áudio**.
Frames inspecionados conferem com a proposta (caption do gancho, mídia
selecionada nas cenas, CTA final); narração TXT da entrega contém as
narrações da proposta; hashes do `delivery-manifest.json` recomputados e
iguais (vídeo e narração). Reabertura: modo `ai-creative` e briefing
preservados, fila estável (nenhum render/generation automático). Evidência
local em `.workspace/logs/hf03-real/` (não versionada).

## U. Testes e skips (HEAD final dos gates)

`--check` ready 6/6 · doctor 0/0 · platform 1138 (**1131 pass, 7 skip**
symlink EPERM) · smoke **516 (515+1 skip)** · fast **585 (584+1 skip)** ·
dirigidos criativo/conexões/guiado/UI-sync/tenant verdes · navegador:
jornada Criativo IA (stub, 2 marcas, edição+regeneração), jornada guiada
(regressão) e Astryx aprovadas · `git diff --check` limpo exceto avisos
pré-existentes no vendor GSAP hash-pinned (intocado de propósito).

## V. Regressões

Guiado sem IA, com stub e entre marcas: aprovado. Avançado: default legado
preservado (suíte dedicada verde). Nenhuma regressão impeditiva.

## W/X. Reviews, CI e PR #66

PR **#66 Draft** atualizada por push normal com os commits da missão;
nenhum review concluído até o fechamento (ausência não tratada como
aprovação). Checks do GitHub no HEAD final ficam registrados na entrega.
**Sem merge** (não autorizado nesta etapa), sem auto-merge.

## Y. Bloqueios

Provedor real homologado **parcialmente** (1 proposta válida de 3 chamadas;
503 transitório do modelo e 1 rejeição de contrato consumiram o orçamento);
regeneração real do gancho e Multitrack real pendentes de nova autorização;
skips de symlink ambientais; vendor GSAP com avisos históricos de
`diff --check` (hash-pinned).

## Z. Handoff para HF-FIRST-04

Base estável e integrada na branch: Criativo IA completo com stub e com
proposta real renderizada. Próximo passo sugerido: formalizar o **modo
avançado** (HF-FIRST-04) sobre o contrato `productionMode`, reutilizando a
jornada e os componentes já homologados — e, quando o titular autorizar,
repetir a regeneração real do gancho + Multitrack real (2 chamadas) com o
prompt já reforçado.

## Pareceres

- Funcional: **GO TÉCNICO — HOMOLOGAÇÃO COM PROVEDOR SIMULADO + 1 PROPOSTA REAL ACEITA E RENDERIZADA**
- Segurança: **GO COM RESSALVAS** (provedor remoto exercitado 3×; SSRF continua apoiado na configuração do operador + negações existentes)
- Engenharia de contexto: **GO COM RESSALVAS** (limites por caracteres; latência real de 100 s observada no thinking do modelo)
- Navegador: **GO**
- Provedor real: **GO COM RESSALVAS** (1 proposta válida de 3 chamadas; 503 transitório e 1 rejeição de contrato consumiram o orçamento — regeneração real e Multitrack real não executados)
- Audiovisual: **GO** (render originado da proposta real aceita, VIDEO CLEAN conferido por ffprobe/frames/manifesto)
- Integração Git: **GO PARA REVISÃO** (PR #66 Draft atualizada; merge não executado)

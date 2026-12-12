# HF-FIRST-03G — Fechamento do Criativo IA e integração da PR #66 (11/12/2026)

## A. Git

Base `main` @ `86a330fa`; branch `feat/hf-first-03-criativo-ia` (worktree
`hf03`) com os commits da HF-FIRST-03/03F + `42e13c15` (transporte) + este
docs. PR **#66 Draft** atualizada por push normal; merge executado na missão
após gates — SHA resultante e CI pós-merge registrados na conversa de
entrega (este arquivo entra na PR antes do merge).

## B. Regeneração parcial real (chamada 1/2 desta missão)

Chave `AQ.` do titular (cofre do Windows) + descoberta nativa
`GET /v1beta/models` com `x-goog-api-key` cadastraram a conexão
“Gemini — Criativo IA” (`gemini-3.8-flash`, timeout 120 s) selecionada para
`marca-salao-social` e `multitrack-hub-social` no store da worktree `hf03`.
A regeneração real do gancho da proposta homologada foi **rejeitada pela
validação determinística**: o texto sugerido continha “whatsapp”, claim
proibida do tenant (`CREATIVE_FORBIDDEN_CLAIM`) — nada foi estagiado e a
proposta/trabalho originais permaneceram intactos (snapshot lógico em
`.workspace/logs/hf03-real/snapshot-pre-regen/`). O guardrail funcionou em
produção real; a regeneração de gancho aprovada segue provada com stub.

## C/D. Multitrack real, chamadas, latência e consumo (chamada 2/2)

Proposta Multitrack Hub válida em **87,8 s** (tokens 1073 entrada / 866 saída
/ 2475 total reportado — inclui raciocínio). Qualidade: **aceitável** —
conceito de gestão centralizada de stems/multitracks, público correto
(músicos/produtores/equipes), domínio oficial `multitrackhub.com.br`,
mídias reais do trabalho template, zero referências ao Marca Salão
(isolamento conferido por varredura textual). Sem preset (nenhum allowlisted
para o tenant — comportamento correto do catálogo). Total da missão:
**2 chamadas de geração** (orçamento autorizado), sem retries/fallback;
somam-se às 3 da HF-FIRST-03F, com autorizações distintas por missão.

## E. Engenharia de contexto

Mantidas as 6 camadas e limites (instrução ≤2000, contexto ≤14000 chars,
≤40 mídias); o prompt agora enumera o enum exato de `narrativeFunction`
(causa da rejeição na 03F). Sem medição de tokens local — limites por
caracteres, documentados como tais.

## F. Segurança do transporte

Sem filtro local de prefixo de chave (busca por `AIza`: zero ocorrências);
normalização remove whitespace da chave; credencial em URL é rejeitada;
resposta limitada a 2 MB; **redirect cross-origin é recusado**
(`LLM_REDIRECT_BLOCKED`, destino nem é contatado) e, no mesmo host, as
credenciais são removidas do request redirecionado; `x-goog-api-key` só para
`*.generativelanguage.googleapis.com`, ao lado do Bearer documentado.
Provedores locais/próprios do operador continuam permitidos.

## G/H/I. Edição, regeneração, storyboard (estado entregue)

Editor campo/cena com revalidação no servidor, regeneração parcial
(gancho/CTA/narrações/captions) com reestagiamento, storyboard temporal
proporcional e estado de mídia por cena — tudo já homologado na 03F e
reconfirmado pelas suítes/jornada no HEAD final.

## J. Presets

Sugestão não autoaplicada; durações autorais exigidas; nenhuma allowlist
alterada nesta missão. A proposta real da 03F (preset `pc-saas-product-showcase`)
segue a única renderizada de ponta a ponta.

## K/L. Interfaces

Astryx e clássica aprovadas nas jornadas (HEAD anterior); nesta missão a UI
ganhou timer decorrido real durante gerações demoradas (sem percentual
fictício) e trava de aceite durante saves em voo.

## M/N/O/P. Provedor real, consumo, render preservado

Provedor real: **GO COM RESSALVAS** — conexão e geração reais comprovadas
(1 proposta aceita + render na 03F; Multitrack válida nesta missão;
regeneração real barrada pelo guardrail). Consumo sempre via `record_call`
(tokens do provedor, sem somar categorias além do reportado; sem custo
inventado). Render da 03F (`item-89286b84bc`) preservado e não repetido —
o código audiovisual não mudou nesta missão além do guard de redirect no
adaptador, coberto por testes locais.

## Q/R/S/T. Registros, reabertura, gates, regressões

Trabalho real `hf03-real-ms` preservado (snapshot pré-regen + evidência em
`.workspace/logs/hf03-real/`, não versionados). Gates no HEAD final:
platform 1131 pass/7 skip · smoke 515+1 skip · fast 584+1 skip (contagens
registradas na entrega) · jornadas guiada/criativo verdes · doctor/check
verdes · `diff --check` limpo exceto vendor GSAP hash-pinned pré-existente.

## U/V. Testes e segurança do aceite

Aceite atômico do par sob lock único com `pairId` e fingerprint conferidos
antes de aplicar; falha simulada na 2ª incorporação produz
`CREATIVE_PAIR_PARTIAL` nomeado (briefing aplicado, roteiro recuperável pela
caixa de sugestões) — risco residual documentado: crash entre as duas
gravações deixa o par parcialmente aplicado, recuperável por regeneração.

## Concorrência assíncrona (verificação específica pré-merge)

Auditoria pedida sobre troca rápida de trabalhos, respostas fora de ordem,
operações concorrentes no mesmo trabalho, títulos idênticos e troca de
tenant durante uma operação. A proteção usa identificadores estáveis —
`id` do trabalho + projeto + `tenantId` do próprio trabalho capturados no
início da operação, além de token monotônico por operação (o observador do
título ativo é apenas um gatilho de UX; a decisão nunca depende dele).
Resposta obsoleta é descartada sem tocar a UI atual; o par já estagiado no
servidor permanece no histórico do trabalho de origem (sem perda de dados).
Salvamento/edição/regeneração/aceite são serializados no cliente (uma
operação de proposta por vez) e o servidor mantém lock + fingerprint +
vínculo `pairId`. Lacuna encontrada e corrigida: `saveEditProposal`/
`regenerate` não tinham trava de operação em voo nem token. Provas:
testes 23 (títulos idênticos vinculam por ID, inclusive no aceite cruzado),
24 (duas edições concorrentes no mesmo trabalho sem corrupção, pares
íntegros no histórico) e 25 (contexto preso à origem/tenant capturado);
perna de navegador da jornada do Criativo IA com troca A→B→A rápida,
títulos idênticos, troca de tenant e conferência de preservação no
servidor. A sincronização da prova aguardava o valor já digitado no input
em vez do reestagiamento — corrigida para esperar a resposta 200.

## W/X/Y. Reviews, PR #66, merge

PR #66 **mergeada** pelo método merge, com SHA pinado:
merge commit `4e0bd4f23e4b13c8700a52d50b48c3fc09156130` sobre a base
`86a330fa`. CI do SHA exato da PR (`ca847adf`) verde por nome de job
(6 success + CodeRabbit skipped); uma falha inicial do job
`windows-latest · Astryx Studio Frontend` foi flake de infraestrutura
(`ERR_CONNECTION_REFUSED` transitório em `/api/readiness` na Etapa 9 da
prova, com todas as etapas funcionais concluídas) — rerun do job falho
terminou **success** sem mudança de código. Revisão do Codex: a última
revisão concluída (sobre `6cb62106`) teve 1 finding P2 (edição durante
operação em voo), corrigido em `ca847adf` e revalidado pela jornada
completa; as tentativas de revisão sobre `ca847adf` falharam por
infraestrutura do bot (status `failed`, nenhum finding emitido contra o
código final) — a compensação foi revisão integral local do delta de
29 linhas + jornada de navegador completa + gates. Ausência de review do
bot não foi tratada como aprovação. Validação pós-merge na `main`
(`4e0bd4f2`): readiness, doctor, smoke (523+1 skip), jornada guiada e
jornada do Criativo IA com stub (incl. render e concorrência) verdes; CI
pós-merge do merge commit acompanhado até a conclusão e registrado na
conversa de entrega. Branch `feat/hf-first-03-criativo-ia` e worktree
`hf03` preservadas, sem force-push, sem deleção e sem auto-merge de
qualquer outra PR. Varredura de segredos no diff final: zero hits.

## Z. Handoff para HF-FIRST-04 (modo avançado formal)

Mapeamento (sem implementar): o “avançado” hoje é o Studio completo herdado
(modos Vídeo/Carrossel/Motion/Planejamento/Mídias/Revisão/Fila). Capacidades
a formalizar: editor de composição por cenas com timeline/camadas oriundas
dos editores existentes, parâmetros de preset via Modelos comerciais,
preview por capacidade do motor, validação determinística já existente e
exportação pela Fila — interoperando com guiado/criativo pelo mesmo
`productionMode`, sem segundo editor/motor. Lacunas prováveis: timeline
visual de composição no padrão do storyboard do Criativo IA e navegação
unificada dos três modos (`HF-FIRST-05`).

## Pareceres

- Funcional: **GO**
- Segurança: **GO COM RESSALVAS** (risco residual de aplicação parcial em crash entre gravações)
- Provedor real: **GO COM RESSALVAS** (regeneração real barrada pelo guardrail; orçamento respeitado)
- Audiovisual: **GO** (preservado da 03F; nada no pipeline mudou)
- Integração Git: **GO PARA REVISÃO** (merge condicionado aos checks do SHA exato)

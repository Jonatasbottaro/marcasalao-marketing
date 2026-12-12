# HF-FIRST-04 — Modo avançado formal (12/12/2026)

## A. Base Git e HEAD

Base `main` @ `c3b96910fd87121d8619894bfdbf10343f2097a4`; branch
`feat/hf-first-04-modo-avancado` (worktree `hf04`), 3 commits de código/teste
+ este docs. PR aberta como **Draft** (sem merge, sem auto-merge).
Worktrees `hf02`/`hf03` preservadas.

## B. Inventário funcional

Matriz completa em [HF-FIRST-04-INVENTARIO.md](HF-FIRST-04-INVENTARIO.md):
editores de vídeo/carrossel/motion, planejamento, mídias, presets, fila,
preview e validação já funcionais (A); timeline apenas em Vídeos e seleção
por índice (B); variáveis de preset expostas no painel de instância (C);
undo global e navegação unificada planejados (D); editor nativo estilo
Premiere **não suportado** pelo HyperFrames 0.9.103 (E); drag-and-drop fora
da v1 (F).

## C. Capacidades nativas HyperFrames (versão fixada 0.9.103)

Render via `@hyperframes/producer` na fila existente (job congelado),
preview de montagem pelo mesmo grafo com fingerprint vs. draft, verificação
ffprobe do artefato e manifesto com hashes. Nenhum editor/timeline/motor de
animação paralelo foi criado; não há editor visual nativo de composição na
versão instalada para integrar.

## D. Componentes reaproveitados

Draft `VideoRequest` e `renderScenes`/framing do editor de Vídeos, preview
(`preview-render`/badge/plano/frame-info), planejamento e seus saves,
biblioteca de mídias do trabalho, painel de presets, validação determinística
do servidor, fila/D5/congelamento, manifestos e o fluxo de salvamento atual.

## E. Componentes novos e justificativas

- `tools/studio/advanced.js` + seção `#sec-advanced`: lacuna concreta — o modo
  `advanced` era apenas o default silencioso, sem identificação nem workspace.
- `studio_planning.accept_suggestions_atomic`: lacuna concreta — aceite do par
  em duas gravações deixava parcial em crash (Checkpoint A).
- Prova `ci_studio_advanced_journey_proof.py` e este inventário/relatório.

## F. Integridade durável do aceite do Criativo IA (Checkpoint A)

Risco **confirmado**: `accept_pair` gravava `planning.json` duas vezes; crash
entre elas deixava o briefing aplicado e o roteiro antigo, com conflito na
nova tentativa. Correção proporcional (sem banco novo): a mutação foi extraída
de `accept_suggestion` sem mudança de comportamento e o aceite múltiplo grava
o documento **uma única vez** (`temp+fsync+os.replace`), carimbando
`pairAppliedPairId` na mesma escrita. Replay do aceite é idempotente
(`alreadyApplied`) e falha de disco vira `CREATIVE_PERSIST_FAILED` com o
documento anterior intacto. **Correção HF-FIRST-04F (finding P1 do Codex):**
a recuperação automática de parcial legado foi removida — briefing
coincidente não prova ausência de edições posteriores nas cenas; o estado
legado agora vira conflito nomeado `CREATIVE_PAIR_PARTIAL_LEGACY` (409) que
preserva briefing aplicado **e** edições manuais posteriores. Testes 19
(injeção de falha), 26 (replay) e 27 (legado preserva edição) verdes; suítes
criativo+guiado+prova-avançada 42/42. Commit independente `63d1c2c0` +
correção na 04F.

## G. Estrutura do modo avançado

Seção própria no Planejamento, visível somente com
`productionMode=advanced` (espelho de `sec-guided`/`sec-creative`):
resumo (trabalho/projeto/tenant/perfil/FPS/cenas/total/sem-mídia), nota de
preset, grade Cenas · Preview · Propriedades, timeline, camadas e ações
(salvar trabalho, abrir Vídeos, validar na Revisão). Estados tratados:
sem trabalho (seção oculta), sem cenas, cena sem mídia válida, preview
indisponível/desatualizado/falha, erro de salvamento com preservação das
edições em memória. `productionMode` continua não sendo autorização: as
permissões seguem nos mecanismos existentes.

## H. Timeline

Segmentos proporcionais às durações reais do draft, com início→fim e duração
por cena, duração total, perfil/FPS no resumo e destaque da cena selecionada.
Sem dados fictícios: vazia quando o draft não tem cenas.

## I. Cenas e seleção sincronizada

Lista de cenas, timeline e propriedades selecionam a **mesma entidade pelo ID
estável** (`data-scene-id`); o índice interno do editor de Vídeos é resolvido
pelo ID a cada clique. Editar no painel reflete no card de Vídeos (provado na
jornada) e vice-versa via re-render dos editores existentes.

## J. Camadas

Lista derivada dos campos reais da cena selecionada: mídia vinculada,
enquadramento do destino ativo, título sobreposto, legenda e narração como
**referência a roteiro TXT externo** (não faixa de áudio). Sem estrutura de
layers paralela, sem reordenação fictícia (ordenação real = ordem das cenas,
já editável acima/abaixo no editor de Vídeos).

## K. Propriedades

Somente parâmetros já suportados pelo contrato/editor: id, duração (ms),
função narrativa, movimento (`motionIntent`), mídia do trabalho, título,
legenda e narração. Sem posição/escala/rotação/opacidade inventados — esses
não existem no contrato de cena da versão atual fora do enquadramento
fit/fill já existente em Vídeos.

## L. Textos

Mesmos campos do editor de Vídeos (`title`, `caption`, `narration`), com a
mesma persistência/validação de salvamento do trabalho. Título sobreposto e
legenda são textos gráficos editoriais; narração fica em TXT separado.

## M. Mídias

Select exclusivamente com ids do catálogo do trabalho (`draft.media`);
nenhum caminho arbitrário, download ou referência cruzada de tenant.

## N. Presets

O painel mostra o preset vinculado (id/versão) e **bloqueia a duração** —
durações autorais do preset são geridas em Modelos comerciais. Nenhuma
allowlist, hash ou conteúdo-fonte de preset é alterado ao editar a instância;
template/preset/instância/parâmetros/job congelado permanecem distintos.

## O. Animações

Apenas `motionIntent` já suportado (`none`, `slow-zoom`) e o enquadramento
existente. Sem motor novo, sem JavaScript arbitrário de usuário.

## P. Preview

Estado honesto derivado do badge real do preview de montagem: atual,
desatualizado (montagem mudou), gerando, falha, sem prévia ou plano calculado
(sem FFmpeg). Preview de plano nunca é apresentado como reprodução
audiovisual; o botão abre a seção real em Vídeos. Nenhum render é disparado
por edição de campo (apenas `schedulePreviewStatusRefresh`, como nos editores).

## Q. Validação

Nenhum segundo validador: o resumo do workspace conta cenas sem mídia válida
e o botão leva à Revisão & Entrega existente; a autoridade continua no
servidor (salvamento/fila rejeitam inválidos — negativa de duração 0 na prova).

## R. Exportação

Somente a fila existente (D5/congelamento/identidades/preset/engine), VIDEO
CLEAN, narração TXT e manifesto. Sem SRT anunciado, sem pipeline novo.

## S. Persistência

Edições vivem no mesmo draft e persistem no salvamento atual do trabalho,
com as proteções de concorrência/saves serializados existentes e guarda de
origem (`id|projeto|tenantId`) no painel. Jornadas com stub provam
persistência/reabertura nos três modos (guiado, criativo, avançado).

## T. Segurança e concorrência

Sem chamadas externas, sem código arbitrário de proposta/campo, sem
enfraquecer guardrails. O workspace recusa mutação quando a origem exibida
não é mais o trabalho ativo. Aceite do par criativo agora é gravação única
com replay idempotente (Checkpoint A).

## U. Multimarca

Marca Salão e Multitrack Hub provados na jornada avançada (mesmos templates
de cada marca, resumos isolados, sem vazamento de projeto/tenant).

## V. Compatibilidade com Guiado e Criativo IA

Trabalhos antigos sem `productionMode` seguem lendo como `advanced` (default
já testado); guiado e criativo mantêm painéis próprios e exclusivos.
Transição formal completa entre os três modos fica para a HF-FIRST-05.
O trabalho real `hf03-real-ms` não foi tocado.

## W. Responsividade e acessibilidade

Grid do workspace colapsa para 1 coluna em ≤900px (provado a 390px na
jornada: `scrollWidth == innerWidth`). Desktop é o alvo principal.
Botões nativos (teclado/foco do tema existente) para seleção de cenas;
nenhuma operação depende de drag. Conformidade WCAG integral **não** é
declarada.

## X. Testes e skips (HEAD de código `b467789c`)

- Platform: **1131 pass / 7 skip** (typecheck limpo).
- Smoke (HEAD final 04F): **532 pass / 1 skip**; Fast (HEAD final 04F):
  **601 pass / 1 skip** (inclui o novo módulo `test_studio_advanced_proof`,
  6 testes, e o teste 28 dopar fresco; contagem de módulos do runner
  atualizada 39→40/35→36).
  Medições intermediárias na worktree nova registraram 523/592 com 3 skips —
  os 2 extras eram o runtime HyperFrames ainda não instalado ali; após
  `npm ci` do renderer, o módulo roda 10 pass + 1 skip de symlink
  (ambiental, mesma baseline da 03G). Skips **não** contam como aprovação.
- Criativo IA + guiado + prova avançada (unitários): 42/42.
- Jornadas de navegador: guiada ✔ (1 flake de timing de clique na 1ª corrida,
  verde na reexecução), Criativo IA stub ✔, Astryx ✔, **avançada ✔**.

## Y. Evidências de navegador

Prova avançada com capturas do workspace em
`.workspace/logs/hf04-advanced/runs/` (local, não versionada) + relatório
`advanced-journey.json`. Console sem exceções JS na prova avançada.

## Z. Situação audiovisual

**Homologação executada** (autorização específica da missão): uma produção
sintética local a partir do trabalho efetivamente editado no modo avançado —
MP4 h264 **1080×1920, 12,5 s, 1 faixa de vídeo / 0 de áudio** (ffprobe),
narração editada presente no TXT, frame extraído e inspecionado, manifesto de
entrega presente na execução.

**Reavaliação HF-FIRST-04F — NO-GO para a comprovação de integridade
daquela entrega:** ao recuperar as evidências, constatou-se que o manifesto
e a narração originais estavam **ausentes** — a limpeza da própria prova
(`finally` com `rmtree` do trabalho criado) apagou o diretório
`deliveries/` após o run, preservando apenas a cópia do MP4
(`advanced-evidence.mp4`, 511.979 bytes, sha256 recomputado sobre a cópia) e
os registros da fila (item/attempt completed, `delivery_manifest_sha256`
`756ab78a…` no SQLite). Nenhum hash esperado dos artefatos sobreviveu em
nenhum registro, portanto **zero hashes puderam ser conferidos contra
expectativa** — validação offline anterior usou o manifesto da 03F e não
substitui a evidência da 04 (registrado aqui para não repetir o erro). A
prova foi endurecida na 04F: preservação de manifesto/narração em RUNS antes
da limpeza, verificação confinada à raiz com falha explícita para
ausente/divergente/zero/escape, 6 testes negativos determinísticos e flag
`--no-render`. **Ação necessária para encerrar a ressalva:** autorização
específica para **uma nova** renderização sintética do modo avançado nessas
condições endurecidas (não executada na 04F por falta dessa autorização).

**Nova homologação HF-FIRST-04F.1 (evidência independente, bem-sucedida):**
autorizada pelo titular, uma nova renderização sintética local foi executada
com a prova endurecida, preservando manifesto, narração, MP4 e frame em
`.workspace/logs/hf04-advanced/runs/` **antes** de qualquer limpeza (com
backup hashado da evidência original da 04 intacto). Resultado: item
`item-c367ab5174`, attempt `att-53b80f246897`, modalidade HyperFrames;
hashes do manifesto **2 esperados / 2 verificados / 2 coincidentes /
0 ausentes / 0 divergentes** (vídeo `e3960b5d…`, narração `2b58900e…`);
sha256 do manifesto preservado confere com o registro da fila
(`f6a865ae…`); ffprobe h264 1080×1920@30, 12,5 s, 1 vídeo/0 áudio; narração
editada presente no TXT. O registro histórico da falha de preservação da
primeira entrega permanece acima — esta homologação é uma produção nova e
independente, não uma reescrita retroativa.

## AA. Commits e arquivos

1. `63d1c2c0` integridade durável do aceite (planning/creative/testes).
2. `ad985e09` workspace avançado + inventário.
3. `b467789c` prova de navegador avançada.
4. Este relatório/docs. Arquivos: `tools/studio/advanced.js`,
   `index.html`, `style.css`, ganchos em `app.js`/`planning.js`,
   `studio_planning.py`, `studio_creative.py`, testes e docs.

## AB. Branch e PR

Branch `feat/hf-first-04-modo-avancado` pushada; PR **Draft** aberta sobre a
`main` vigente, sem auto-merge e sem merge nesta missão. CI da PR acompanha
o SHA exato; nenhuma branch anterior foi tocada.

## AC. Limitações

- Duração bloqueada com preset vinculado (decisão conservadora; edição fina
  de durações autorais permanece em Modelos comerciais).
- Sem undo/redo global de draft (histórico existente de sugestões/framing).
- Sem drag-and-drop (reordenação pelos controles existentes).
- Propriedades geométricas livres (posição/rotação/escala) não existem no
  contrato de cena atual e não foram inventadas.
- Hashes do manifesto da render local da prova: ver §Z.
- Preview avançado reflete o estado do preview de Vídeos; sem prévia gerada,
  o estado honesto é “indisponível”.

## AD. Pendências

- Regeneração parcial **real** do Criativo IA continua pendente de
  autorização de chamadas (barrada pelo guardrail na 03G; provada com stub).
- CDP/revisão do bot sobre o SHA final, se aplicável, acompanha a PR Draft.
- Navegação unificada dos três modos: HF-FIRST-05.

## AE. Handoff para HF-FIRST-05

Unificar a navegação guiado/criativo/avançado sobre os três painéis já
existentes (`sec-guided`, `sec-creative`, `sec-advanced`) e o mesmo
`productionMode`, sem novo modelo de trabalho: transições devem preservar
draft/planejamento/preset, usar IDs estáveis de cena e as guardas de
concorrência das missões 03G/04A. A timeline do modo avançado é o candidato
natural a componente compartilhado.

## AF. Handoff operacional da estação

Raiz `D:\Documentos\GitHub\marcasalao-marketing`; auxiliares apenas sob
`<RAIZ>/.workspace/` (`worktrees/hf04`, `tmp/hf04-setup`, `logs/hf04*`);
evidências e builds locais (platform/frontend/runtime) não versionados;
worktrees `hf02`/`hf03` preservadas; nenhum arquivo do projeto fora da raiz.

## Pareceres

- Funcionalidade: **GO**
- Integridade: **GO** (aceite durável corrigido e testado)
- Segurança: **GO COM RESSALVAS** (nenhuma chamada externa; regeneração real pendente de autorização)
- Navegador: **GO** (guiado/criativo/Astryx/avançado verdes; 1 flake de timing na guiada)
- Audiovisual: **GO** pela nova homologação independente da 04F.1 (hashes
  2/2 conferidos, manifesto íntegro vs. fila, ffprobe limpo) — mantido o
  registro de que a integridade da entrega original da 04 não pôde ser
  comprovada retroativamente (§Z)
- Compatibilidade: **GO** (legados abrem como advanced; guiado/criativo sem regressão)
- Integração Git: **GO PARA REVISÃO** (PR Draft; merge não autorizado nesta missão)

# ETAPA D — Reconciliação dos itens R4.2 em atraso

Gerado em 2026-12-07T16:48:54Z a partir da sessão delegada `reconcilia-r42` (somente-leitura) contra `docs/planejamento/R42-MISSAO-presets-comerciais.md`, `docs/planejamento/R42-DRIVER.md`, os documentos de fase versionados e o código de `origin/feat/r42-presets-comerciais` (`1b2cdbe`, 50 commits sobre `origin/main` `6568f5f`).

Regras aplicadas (DRIVER l.92–115): documento de planejamento não é evidência de execução; evidência só em `.workspace/` ou no ledger do TaskFlow vale **zero** como prova; na dúvida entre 'já feito' e 'não comprovável aqui', o estado é pendente. Por isso nenhum item é reconduzido a `completed` a partir do log local alheio — o que existe é revalidação.

## Sumário

| Item | Origem | § | Estado | Prioridade | Autorização |
| --- | --- | --- | --- | --- | --- |
| Q03 — N.0 revalidar reuse do preset | T-063 (§18 N.1–N.3) | §18 | **parcialmente implementado** | P0 | autonomous |
| Q03 — N.4 fluxo operacional pelo Studio | T-064 (§18 N.4) | §18 | **pendente** | P1 | autonomous |
| Q03 — N.5 testes negativos de campo | T-065 (§18 N.5) | §18 | **parcialmente implementado** | P0 | autonomous |
| Q03 — O testes automatizados | T-055 (§19) | §19 | **parcialmente implementado** | P1 | autonomous |
| Q03 — P renderizações reais | T-056 (§20) | §20 | **depende do titular** | P0 | needs-holder-approval |
| Q03 — Q QA visual e criativo | T-057 (§21) | §21 | **bloqueado** | P2 | needs-holder-approval |
| Q03 — R experiência do operador | T-058 (§22) | §22 | **pendente** | P2 | autonomous |
| Q03 — S entregas físicas | T-059 (§23) | §23 | **pendente** | P3 | autonomous |
| Q03 — T documentação | T-060 (§24) | §24 | **pendente** | P1 | autonomous |
| Q03 — U Git, commits e PR Draft | T-061 (§25) | §25 | **parcialmente implementado** | P1 | autonomous |
| Q03 — V relatório final, aceite e parecer | T-062 (§26–§29) | §26–§29 | **depende do titular** | P3 | needs-holder-approval |

Contagem: 3 parcialmente implementados (N.0, N.5, O + U), 1 bloqueado (Q), 3 dependentes do titular (P, V + Q por aprovação criativa), 3 pendentes sem implementação (N.4, R, S, T).

---

## Q03 — N.0 revalidar reuse do preset

- **Identificador original:** T-063 (§18 N.1–N.3) (seção §18 da missão)
- **Descrição:** Provar que o MESMO preset (pc-saas-product-showcase 1.0.0) gera duas campanhas diferentes sem tocar código: instância R (reprodução de referência do candidato C) e instância C2 (funcionalidade real diferente).
- **Objetivo:** Tabela N.1 com onze dimensões medidas + prova HTTP versionada que afirme, por sha256 e git diff, que nenhum arquivo de template, registro, catálogo ou allowlist mudou.
- **Prioridade:** P0
- **Dependências:** —
- **Arquivos envolvidos:** `tools/ci_studio_preset_reuse_proof.py`, `docs/planejamento/R42-FASE-N.md`, `platform/registry/preset-templates.json`, `presets/pc-saas-product-showcase`, `renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase`, `tenants/marca-salao/guardrails.json`
- **Estado comprovado:** parcialmente implementado
- **Evidência existente:** VERSIONADA: commit 999a594 + docs/planejamento/R42-FASE-N.md; branch 1b2cdbe == origin. NÃO-VERSIONADA: os gates do run vivem só em .workspace/logs/r42/runs/2026-12-07T0611Z-* (estado de harness = prova zero pelo DRIVER l.100).
- **Critérios de aceite:** Reexecutar NESTA estação: 2 instâncias com presetId/version corretos; git diff --name-only vazio nos arquivos de template/registro/catálogo; sha256 idênticos antes/depois; 11 dimensões preenchidas sem declarar aprovação visual.
- **Testes necessários:** `python tools/ci_studio_preset_reuse_proof.py --port 8808`; `python tools/ci_studio_presets_proof.py`; `python tools/run_tests.py --fast`
- **Riscos:** A-04 (JPEG com extensão .png passa), A-05 (guardrails.json diverge entre refs — medir git ls-files -s).
- **Autorização necessária:** continuidade já registrada no DRIVER l.121; sem render, sem API paga, sem PR.
- **Próxima ação concreta:** Rodar a prova de reuse na worktree .workspace/worktrees/r42 e gravar o log em .workspace/logs/r42/runs/<UTC>-N.0-revalidacao.md.

## Q03 — N.4 fluxo operacional pelo Studio

- **Identificador original:** T-064 (§18 N.4) (seção §18 da missão)
- **Descrição:** Literal da missão: 'Executar o fluxo normal pelo Video Studio: Abrir Studio → Selecionar preset → Criar trabalho → Preencher campos → Selecionar mídias → Validar → Visualizar → Salvar → Reabrir → Exportar → Conferir arquivos. Registrar todas as intervenções técnicas.'
- **Objetivo:** Comprovar autonomia operacional ponta a ponta em navegador real, sem HTTP manual, script personalizado nem edição de arquivos internos.
- **Prioridade:** P1
- **Dependências:** Q03 — N.0 revalidar reuse do preset
- **Arquivos envolvidos:** `tools/ci_studio_preset_reopen_ui_proof.py`, `tools/studio/frontend`, `tools/video_studio.py`
- **Estado comprovado:** pendente
- **Evidência existente:** Nenhuma versionada. Quatro logs locais de COLISÃO/bloqueio de continuidade (runs 06:20Z, 07:14Z, 08:12Z, 09:10Z de 07/12) — entrada de bloqueio, não de execução. Nenhum commit de N.4.
- **Critérios de aceite:** Fluxo completo em navegador a partir da instância criada pela interface, captura por etapa, registro de console, ausência de pageerror, exportação projetada pela fila, e lista explícita de toda intervenção técnica.
- **Testes necessários:** `adaptar tools/ci_studio_preset_reopen_ui_proof.py para o fluxo N.4`; `python tools/run_tests.py --fast`
- **Riscos:** Bloqueio histórico do Chrome nesta estação: preservar evidência, marcar blocked, não repetir tentativa equivalente, não desativar sandbox, não trocar de motor.
- **Autorização necessária:** navegador real + Studio cobertos pela continuidade; zero render nesta fase.
- **Próxima ação concreta:** Subir o Studio em porta dedicada e executar o roteiro UI derivado do provedor existente; em bloqueio de Chrome, registrar e encerrar sem segunda tentativa.

## Q03 — N.5 testes negativos de campo

- **Identificador original:** T-065 (§18 N.5) (seção §18 da missão)
- **Descrição:** Matriz negativa com os dez cenários literais da missão: campo obrigatório vazio; texto longo demais; mídia ausente; formato incorreto; arquivo inválido; ID de preset inexistente; versão incompatível; projeto modificado indevidamente; tenant incompatível; caminho de mídia não autorizado.
- **Objetivo:** Cada cenário recusado com código e mensagem próprios, sem efeito colateral no disco; gap registrado como defeito, não como aprovação.
- **Prioridade:** P0
- **Dependências:** Q03 — N.0 revalidar reuse do preset
- **Arquivos envolvidos:** `platform/src/preset-media-verify.ts:263-296`, `platform/src/preset-contract.ts:101-104`, `platform/src/preset-integrity.ts`, `platform/src/validate-preset.ts`, `platform/tests/preset-media-verify.test.ts`, `novo tools/ci_studio_preset_negative_proof.py`
- **Estado comprovado:** parcialmente implementado
- **Evidência existente:** VERSIONADA parcial: 7 dos 10 códigos de recusa já existem e têm teste (PRESET_MEDIA_EXTENSION_MISMATCH, TYPE_MISMATCH, PATH_ESCAPE, PRESET_INSTANCE_MEDIA_ORIGIN_NOT_ALLOWED, TENANT_ALLOWLIST, NATIVE_PROJECT_HASH_NOT_ALLOWED). Nenhum script de matriz N.5. R42-FASE-N.md:24 admite 'os três hoje sem prova'.
- **Critérios de aceite:** Dez recusas executadas pelas rotas oficiais e pela CLI, cada uma com código+mensagem; diff apenas adiciona recusa/registro; nenhuma asserção removida ou enfraquecida.
- **Testes necessários:** `novo tools/ci_studio_preset_negative_proof.py`; `npm test (platform)`; `python tools/run_tests.py --fast`
- **Riscos:** A-04 CONFIRMADO VIVO: preset-media-verify.ts:264 compara a extensão só contra o conjunto aceito e :274-283 calcula realType sem jamais compará-lo à extensão — JPEG nomeado .png passa. Corrigir exige FORTALECER o validador.
- **Autorização necessária:** mudança em platform/src é permitida na branch da missão; sem PR, sem merge.
- **Próxima ação concreta:** Escrever a asserção realType↔extensão e o caso JPEG-com-.png; depois a matriz dos dez cenários.

## Q03 — O testes automatizados

- **Identificador original:** T-055 (§19) (seção §19 da missão)
- **Descrição:** Literal: 'Criar testes proporcionais ao escopo. Não utilizar apenas testes superficiais de existência de arquivos', cobrindo unitários, integração, interface, segurança, regressão e suítes gerais.
- **Objetivo:** Fechar lacunas de cobertura das camadas de preset com testes reais e executar as suítes documentadas sem mexer em thresholds.
- **Prioridade:** P1
- **Dependências:** Q03 — N.5 testes negativos de campo
- **Arquivos envolvidos:** `platform/tests/preset-validation.test.ts`, `platform/tests/preset-variables.test.ts`, `platform/tests/preset-integrity.test.ts`, `platform/tests/preset-media-verify.test.ts`, `platform/tests/preset-composition-verify.test.ts`, `platform/tests/preset-catalog.test.ts`, `tools/run_tests.py`
- **Estado comprovado:** parcialmente implementado
- **Evidência existente:** VERSIONADA: 9 arquivos platform/tests/preset-*.test.ts e run_tests.py com test_studio_preset_identity e test_preset_runner. NÃO versionado: nenhum docs/planejamento/R42-FASE-O.md e nenhum commit de fase O.
- **Critérios de aceite:** Matriz O.1–O.4 coberta item a item com mapa teste→requisito; --smoke, --fast e a suíte render com rc 0; regressão R4/R4.1/NS-001/fila preservada; zero asserção removida.
- **Testes necessários:** `python tools/run_tests.py --smoke --json`; `python tools/run_tests.py --fast --json`; `python tools/run_tests.py --render --json`; `npm test && npm run typecheck`
- **Riscos:** Fechar O sem corrigir A-04 repete a lacuna de segurança. R-1 não tem teste de propagação às sub-composições.
- **Autorização necessária:** executar suítes sem alterar thresholds já está autorizado; --render consome ~60–75 min.
- **Próxima ação concreta:** Rodar --fast e npm test, escrever docs/planejamento/R42-FASE-O.md com o mapa teste→requisito e a primeira lacuna (JPEG→.png) herdada de N.5.

## Q03 — P renderizações reais

- **Identificador original:** T-056 (§20) (seção §20 da missão)
- **Descrição:** Literal: 'Após concluir a implementação e os previews, executar renderizações reais controladas' — uma da instância de referência e uma da nova, com HyperFrames integrado, FFmpeg/FFprobe e runtime fixado.
- **Objetivo:** Dois MP4 reais com resolução, FPS, duração, codec, frames, ausência de áudio, integridade, narração, manifesto e hashes validados.
- **Prioridade:** P0
- **Dependências:** Q03 — O testes automatizados
- **Arquivos envolvidos:** `renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase`, `renderers/hyperframes/hf_adapter.mjs:359`, `platform/src/preset-variables.ts`, `tenants/marca-salao/guardrails.json`
- **Estado comprovado:** depende do titular
- **Evidência existente:** Nenhuma. R42-FASE-N.md:148 registra 'Nenhum render' e .workspace/entregas/r42/ está vazio [medido 07/12]. Nenhum MP4 versionado (a missão proíbe versionar automaticamente).
- **Critérios de aceite:** Dois MP4 com os onze atributos medidos por ffprobe, zero faixas de áudio (VIDEO CLEAN), manifesto e hashes conferidos.
- **Testes necessários:** `ffprobe por MP4`; `python tools/run_tests.py --render --json`; `conferência de hashes da árvore derivada`
- **Riscos:** R-1: o host index.html declara zero data-composition-variables; as 28 vivem nas cinco subcomposições (R42-FASE-J.md:200-233). Passar variáveis pelo âmbito raiz pode renderizar sem as substituições silenciosamente; materializar no host cai em NATIVE_PROJECT_HASH_NOT_ALLOWED. A allowlist do tenant não contém o hash canônico c1efc9a4… de propósito → exportação bloqueia em TENANT_ALLOWLIST.
- **Autorização necessária:** DECISÃO DO TITULAR obrigatória antes de render: composição derivada + registrar hash, OU revisar o template declarando variáveis no host. Adicionar hash à allowlist é proibição permanente.
- **Próxima ação concreta:** Abrir a decisão R-1 ao titular com as duas opções e a constatação do bloqueio de allowlist; registrar a resposta em docs/planejamento/R42-FASE-P.md.

## Q03 — Q QA visual e criativo

- **Identificador original:** T-057 (§21) (seção §21 da missão)
- **Descrição:** Literal: 'Avaliar se a transformação da campanha em preset preservou a qualidade criativa do candidato C' — catorze critérios visuais, títulos de comprimentos diferentes e mídias de dimensões distintas.
- **Objetivo:** Comparativo Candidato C × instância R × instância C2 e registro das limitações sem tentar resolvê-las.
- **Prioridade:** P2
- **Dependências:** Q03 — P renderizações reais
- **Arquivos envolvidos:** `.workspace/entregas/r41/02-candidato-c`, `.workspace/entregas/r42/04-comparativos`
- **Estado comprovado:** bloqueado
- **Evidência existente:** Nenhuma na branch. O candidato C versionado existe (assets + provenance.json); o lado preset não existe porque P não rodou.
- **Critérios de aceite:** Comparativo de três objetos nas catorze dimensões, com diferença visual relevante registrada; aprovação final é do titular.
- **Testes necessários:** `capturas/fotogramas por cena pela suíte --render`; `conferência de áreas seguras por perfil de saída`
- **Riscos:** A-01 (CTA redundante) é defeito editorial herdado que a N.3 vetou corrigir; A-03 (contagem de movimento) diverge do número citado pela missão.
- **Autorização necessária:** aprovação criativa é humana por definição da missão.
- **Próxima ação concreta:** Adiar; pré-registrar A-01 e A-03 na documentação da fase.

## Q03 — R experiência do operador

- **Identificador original:** T-058 (§22) (seção §22 da missão)
- **Descrição:** Preencher a tabela de doze operações (escolher composição … localizar arquivos) com antes/depois da R4.2 e evidência, classificando cada uma em seis níveis de autonomia; 'não atribuir porcentagens arbitrárias de prontidão'.
- **Objetivo:** Medir a autonomia real conquistada pela interface, declarando denominador e metodologia.
- **Prioridade:** P2
- **Dependências:** Q03 — Q QA visual e criativo
- **Arquivos envolvidos:** `tools/studio/frontend`, `docs/planejamento/R42-FASE-R.md (a criar)`
- **Estado comprovado:** pendente
- **Evidência existente:** Indícios versionados: R42-FASE-K.md e R42-FASE-L.md + commits b675fd4/52a0912/04cd3ed (prova de reabertura em navegador real). A tabela das doze operações não existe.
- **Critérios de aceite:** Doze linhas com evidência apontando arquivo/commit; métrica com denominador declarado; frase de que a execução do agente não substitui homologação humana.
- **Testes necessários:** `reaproveitar capturas de N.4; nenhuma suíte nova`
- **Riscos:** Sem N.4 executado, a tabela vira presunção — o que o DRIVER l.113 veda.
- **Autorização necessária:** fase marcada independent:true no DRIVER l.45; só é honesta depois de N.4.
- **Próxima ação concreta:** Extrair da evidência de N.4 as linhas 'Criar trabalho/Validar/Salvar/Reabrir/Exportar' e escrever R42-FASE-R.md.

## Q03 — S entregas físicas

- **Identificador original:** T-059 (§23) (seção §23 da missão)
- **Descrição:** Criar <RAIZ>/.workspace/entregas/r42/ com a árvore da missão (LEIA-ME, 01-preset, 02-instancia-referencia, 03-instancia-nova, 04-comparativos, 05-interface, 06-validacoes, HASHES-SHA256.txt), conferindo existência, tamanho, integridade, hash e decodificação antes de informar caminhos.
- **Objetivo:** Entrega física verificável do preset e das duas instâncias.
- **Prioridade:** P3
- **Dependências:** Q03 — R experiência do operador
- **Arquivos envolvidos:** `.workspace/entregas/r42/ (existe, vazio [medido])`, `platform/examples/presets`
- **Estado comprovado:** pendente
- **Evidência existente:** Nenhuma. Por construção esta fase produz evidência SÓ LOCAL: .workspace/ não sincroniza (DRIVER l.99).
- **Critérios de aceite:** Cada caminho absoluto informado com existence+size+sha256+decode conferidos; manifesto íntegro.
- **Testes necessários:** `sha256sum contra HASHES-SHA256.txt`; `ffprobe de cada MP4`; `conferência do manifesto`
- **Riscos:** Se o resumo não for promovido para docs/planejamento/, a próxima estação reabre tudo.
- **Autorização necessária:** escrita dentro de <RAIZ>/.workspace/ é autorizada.
- **Próxima ação concreta:** Adiar até P/Q; ao executar, gerar também R42-FASE-S.md declarando o que é local.

## Q03 — T documentação

- **Identificador original:** T-060 (§24) (seção §24 da missão)
- **Descrição:** Criar/atualizar guia do operador (dez passos), guia técnico (dez temas), guia para novos presets (dez etapas) e atualização de contexto, distinguindo implementado / validado / limitação / proposta futura / aprovação pendente.
- **Objetivo:** Documentação canônica da nova capacidade, sem duplicação.
- **Prioridade:** P1
- **Dependências:** Q03 — S entregas físicas
- **Arquivos envolvidos:** `docs/planejamento/R42-CONTRATO-PRESET.md`, `docs/planejamento/R42-ARQUITETURA-PRESETS.md`, `docs/contexto/ESTADO-ATUAL.md`, `docs/README.md`, `docs/governanca/MAPA-DOCUMENTAL.md`
- **Estado comprovado:** pendente
- **Evidência existente:** Versionados: cinco docs técnicos das fases F–J servem de matéria-prima. Não existe guia de operador nem guia de criação de presets.
- **Critérios de aceite:** T.1–T.4 presentes com os itens listados; zero afirmação de 'validado' sem evidência; limitações A-01…A-05 e R-1 nomeadas.
- **Testes necessários:** `python tools/run_tests.py --fast (portabilidade de doc)`; `conferência de links relativos`
- **Riscos:** Documentar parametrização como concluída violaria R42-FASE-J.md:224.
- **Autorização necessária:** escrita na branch autorizada; melhor custo-benefício entre as pendentes.
- **Próxima ação concreta:** Escrever docs/planejamento/R42-FASE-T.md ancorado nos docs F–J, com R-1 e A-04 como limitação.

## Q03 — U Git, commits e PR Draft

- **Identificador original:** T-061 (§25) (seção §25 da missão)
- **Descrição:** Manter commits temáticos, revisar diff e git diff --check antes do push, excluir caches, conferir segredos, 'Criar PR Draft própria' e registrar a cadeia main → #58 → #59 → nova PR. 'Não executar merge. Não retirar o Draft sem autorização.'
- **Objetivo:** Abrir a PR Draft da R4.2 sobre a base correta e monitorar os workflows.
- **Prioridade:** P1
- **Dependências:** Q03 — T documentação
- **Arquivos envolvidos:** `feat/r42-presets-comerciais`, `docs/governanca/CI-E-PRS.md`, `.github/workflows`
- **Estado comprovado:** parcialmente implementado
- **Evidência existente:** VERSIONADA: 50 commits na branch, HEAD 1b2cdbe == origin [medido 07/12], descendente da branch da #59 e de origin/main. NÃO feito: nenhuma PR da r42 (gh pr list → #58, #59 e #51 seguem Draft).
- **Critérios de aceite:** PR Draft criada com base na branch da #59 enquanto ela estiver aberta; git diff --check limpo; nenhum segredo staged; workflows consultados sem rerun indiscriminado.
- **Testes necessários:** `git diff --check origin/main...HEAD`; `python tools/run_tests.py --fast antes do push`
- **Riscos:** Abrir PR antes de P/Q apresenta parametrização como pronta. Força-push e merge permanecem proibidos.
- **Autorização necessária:** PR Draft está prevista para a fase U; retirar de Draft e merge exigem o titular.
- **Próxima ação concreta:** Ao fechar T: rodar git diff --check e criar a PR Draft com base em feat/r41-refinamento-motion-comercial.

## Q03 — V relatório final, aceite e parecer

- **Identificador original:** T-062 (§26–§29) (seção §26–§29 da missão)
- **Descrição:** Criar o relatório V.1–V.15, cruzar com os critérios de aceite (§27), as condições de no-go (§28) e o formato obrigatório da resposta final (§29).
- **Objetivo:** Parecer honesto de estado, pendências e handoff.
- **Prioridade:** P3
- **Dependências:** Q03 — U Git, commits e PR Draft
- **Arquivos envolvidos:** `.workspace/logs/r42/RELATORIO-R42-PRESETS-COMERCIAIS.md (a criar, só local)`
- **Estado comprovado:** depende do titular
- **Evidência existente:** Nenhuma. Existe só o rascunho de consolidação A–M em .workspace/logs/r42/runs/2026-12-07T0545Z-*.md — local, sem valor de prova (DRIVER l.99-112).
- **Critérios de aceite:** V.1–V.15 completos; §27 julgado item a item com evidência versionada; no-go declarado quando aplicável; nenhuma fase 'aprovada' sem aprovação humana.
- **Testes necessários:** `nenhum novo; consolidar saídas de O/P`
- **Riscos:** §28 provavelmente dispara no-go hoje: sem render real nem prova de R-1, 'reutilização comprovada' e 'qualidade preservada' não se sustentam.
- **Autorização necessária:** o aceite final é do titular.
- **Próxima ação concreta:** Adiar; ao chegar, declarar R-1 e A-04 como pendências e P/Q como não concluídas.

## Gate de revalidação N.0

N.0 não é trabalho novo: é a reexecução das verificações N.1–N.3 **nesta estação**, porque os gates que sustentaram o fechamento de T-063 vivem em `.workspace/logs/r42/runs/` e o ledger é estado de harness. O DRIVER exige revalidar antes de confiar no `completed` herdado; sem N.0 fechado, o pai T-054 não fecha e O/P perdem base.

## Itens que não rodam sem o titular

- **P** — escolher entre composição derivada com hash registrado ou revisão do template (e adicionar hash à allowlist é proibição permanente).
- **Q** — aprovação criativa é humana.
- **U** — PR Draft só na sua fase; retirar de Draft exige autorização.
- **V** — aceite final.
- **BK-19/20/21/26/30/32** do inventário técnico (allowlist, proteção da branch, motor default, render headless, devlogs versionados, NS-001).

## Próxima tarefa elegível (seleção determinística)

`Q03 — N.0 revalidar reuse do preset`: dependências satisfeitas com evidência versionada alcançável, menor sequência, sem render, sem navegador e sem decisão humana. Substituto legítimo se o Studio não subir nesta estação: `Q03 — N.5` (determinística, corrige A-04), formalmente dependente de N.0.

## Incertezas declaradas

- Os gates `ci_studio_preset_reuse_proof.py`, `run_tests.py --fast` e `npm test` **não** foram executados pela sessão de auditoria; as contagens 1138/555 citadas de `R42-FASE-N.md` são **[declarado]** de outra estação.
- Se `platform/node_modules` e o runtime do Studio permitem reexecutar a prova HTTP sem instalação nesta máquina, não foi verificado (instalar seria escrita).
- Os três cenários de N.5 sem prova não estão nomeados no documento; A-04/arquivo inválido é inferência, os outros dois ficaram como **[não identificado]**.


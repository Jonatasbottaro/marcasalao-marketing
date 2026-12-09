"""Gera o backlog consolidado da fundação (ETAPAS D, E, F) a partir das fontes medidas.

Fontes (nada é inventado aqui):
  - ETAPA D: reconciliação dos 11 itens R4.2 (N.0, N.4, N.5, O..V) feita contra a missão
    `docs/planejamento/R42-MISSAO-presets-comerciais.md`, `R42-DRIVER.md`, os docs de fase
    versionados e o código da branch `feat/r42-presets-comerciais` (sessão delegada
    `reconcilia-r42`, 07/12/2026).
  - ETAPA E: inventário dos 32 candidatos de backlog técnico (sessão delegada
    `auditoria-backlog`, 07/12/2026), com estado [medido] por arquivo:linha.

Saídas:
  - ../02-RECONCILIACAO-R42.md        (relatório da ETAPA D)
  - ../03-BACKLOG-CONSOLIDADO.json    (artefato M.3)
  - ../../state/BACKLOG.json          (fila persistente usada pelo mecanismo da ETAPA F)

Executar da raiz do projeto: python .workspace/logs/qoder-foundation/continuity/build_backlog.py
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
FOUNDIR = os.path.dirname(HERE)
STATE = os.path.join(FOUNDIR, "state")
RAIZ = os.path.abspath(os.path.join(FOUNDIR, "..", "..", ".."))
UTC = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ------------------------------------------------------------------ ETAPA D: 11 itens
# Campos por item (missão §15): id, origem, seção, descrição, objetivo, prioridade,
# dependências, arquivos, estado comprovado, evidência, critérios, testes, riscos,
# autorização necessária, próxima ação concreta.
R42 = [
 dict(id="Q03 — N.0 revalidar reuse do preset", src="T-063 (§18 N.1–N.3)", sec="§18",
  desc="Provar que o MESMO preset (pc-saas-product-showcase 1.0.0) gera duas campanhas diferentes sem tocar código: instância R (reprodução de referência do candidato C) e instância C2 (funcionalidade real diferente).",
  obj="Tabela N.1 com onze dimensões medidas + prova HTTP versionada que afirme, por sha256 e git diff, que nenhum arquivo de template, registro, catálogo ou allowlist mudou.",
  pri="P0", deps=[], state="partial",
  files=["tools/ci_studio_preset_reuse_proof.py", "docs/planejamento/R42-FASE-N.md",
         "platform/registry/preset-templates.json", "presets/pc-saas-product-showcase",
         "renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase",
         "tenants/marca-salao/guardrails.json"],
  ev="VERSIONADA: commit 999a594 + docs/planejamento/R42-FASE-N.md; branch 1b2cdbe == origin. NÃO-VERSIONADA: os gates do run vivem só em .workspace/logs/r42/runs/2026-12-07T0611Z-* (estado de harness = prova zero pelo DRIVER l.100).",
  crit="Reexecutar NESTA estação: 2 instâncias com presetId/version corretos; git diff --name-only vazio nos arquivos de template/registro/catálogo; sha256 idênticos antes/depois; 11 dimensões preenchidas sem declarar aprovação visual.",
  tests=["python tools/ci_studio_preset_reuse_proof.py --port 8808",
         "python tools/ci_studio_presets_proof.py", "python tools/run_tests.py --fast"],
  risks="A-04 (JPEG com extensão .png passa), A-05 (guardrails.json diverge entre refs — medir git ls-files -s).",
  auth="autonomous", authNote="continuidade já registrada no DRIVER l.121; sem render, sem API paga, sem PR.",
  next="Rodar a prova de reuse na worktree .workspace/worktrees/r42 e gravar o log em .workspace/logs/r42/runs/<UTC>-N.0-revalidacao.md."),

 dict(id="Q03 — N.4 fluxo operacional pelo Studio", src="T-064 (§18 N.4)", sec="§18",
  desc="Literal da missão: 'Executar o fluxo normal pelo Video Studio: Abrir Studio → Selecionar preset → Criar trabalho → Preencher campos → Selecionar mídias → Validar → Visualizar → Salvar → Reabrir → Exportar → Conferir arquivos. Registrar todas as intervenções técnicas.'",
  obj="Comprovar autonomia operacional ponta a ponta em navegador real, sem HTTP manual, script personalizado nem edição de arquivos internos.",
  pri="P1", deps=["Q03 — N.0 revalidar reuse do preset"], state="pending",
  files=["tools/ci_studio_preset_reopen_ui_proof.py", "tools/studio/frontend", "tools/video_studio.py"],
  ev="Nenhuma versionada. Quatro logs locais de COLISÃO/bloqueio de continuidade (runs 06:20Z, 07:14Z, 08:12Z, 09:10Z de 07/12) — entrada de bloqueio, não de execução. Nenhum commit de N.4.",
  crit="Fluxo completo em navegador a partir da instância criada pela interface, captura por etapa, registro de console, ausência de pageerror, exportação projetada pela fila, e lista explícita de toda intervenção técnica.",
  tests=["adaptar tools/ci_studio_preset_reopen_ui_proof.py para o fluxo N.4", "python tools/run_tests.py --fast"],
  risks="Bloqueio histórico do Chrome nesta estação: preservar evidência, marcar blocked, não repetir tentativa equivalente, não desativar sandbox, não trocar de motor.",
  auth="autonomous", authNote="navegador real + Studio cobertos pela continuidade; zero render nesta fase.",
  next="Subir o Studio em porta dedicada e executar o roteiro UI derivado do provedor existente; em bloqueio de Chrome, registrar e encerrar sem segunda tentativa."),

 dict(id="Q03 — N.5 testes negativos de campo", src="T-065 (§18 N.5)", sec="§18",
  desc="Matriz negativa com os dez cenários literais da missão: campo obrigatório vazio; texto longo demais; mídia ausente; formato incorreto; arquivo inválido; ID de preset inexistente; versão incompatível; projeto modificado indevidamente; tenant incompatível; caminho de mídia não autorizado.",
  obj="Cada cenário recusado com código e mensagem próprios, sem efeito colateral no disco; gap registrado como defeito, não como aprovação.",
  pri="P0", deps=["Q03 — N.0 revalidar reuse do preset"], state="partial",
  files=["platform/src/preset-media-verify.ts:263-296", "platform/src/preset-contract.ts:101-104",
         "platform/src/preset-integrity.ts", "platform/src/validate-preset.ts",
         "platform/tests/preset-media-verify.test.ts", "novo tools/ci_studio_preset_negative_proof.py"],
  ev="VERSIONADA parcial: 7 dos 10 códigos de recusa já existem e têm teste (PRESET_MEDIA_EXTENSION_MISMATCH, TYPE_MISMATCH, PATH_ESCAPE, PRESET_INSTANCE_MEDIA_ORIGIN_NOT_ALLOWED, TENANT_ALLOWLIST, NATIVE_PROJECT_HASH_NOT_ALLOWED). Nenhum script de matriz N.5. R42-FASE-N.md:24 admite 'os três hoje sem prova'.",
  crit="Dez recusas executadas pelas rotas oficiais e pela CLI, cada uma com código+mensagem; diff apenas adiciona recusa/registro; nenhuma asserção removida ou enfraquecida.",
  tests=["novo tools/ci_studio_preset_negative_proof.py", "npm test (platform)",
         "python tools/run_tests.py --fast"],
  risks="A-04 CONFIRMADO VIVO: preset-media-verify.ts:264 compara a extensão só contra o conjunto aceito e :274-283 calcula realType sem jamais compará-lo à extensão — JPEG nomeado .png passa. Corrigir exige FORTALECER o validador.",
  auth="autonomous", authNote="mudança em platform/src é permitida na branch da missão; sem PR, sem merge.",
  next="Escrever a asserção realType↔extensão e o caso JPEG-com-.png; depois a matriz dos dez cenários."),

 dict(id="Q03 — O testes automatizados", src="T-055 (§19)", sec="§19",
  desc="Literal: 'Criar testes proporcionais ao escopo. Não utilizar apenas testes superficiais de existência de arquivos', cobrindo unitários, integração, interface, segurança, regressão e suítes gerais.",
  obj="Fechar lacunas de cobertura das camadas de preset com testes reais e executar as suítes documentadas sem mexer em thresholds.",
  pri="P1", deps=["Q03 — N.5 testes negativos de campo"], state="partial",
  files=["platform/tests/preset-validation.test.ts", "platform/tests/preset-variables.test.ts",
         "platform/tests/preset-integrity.test.ts", "platform/tests/preset-media-verify.test.ts",
         "platform/tests/preset-composition-verify.test.ts", "platform/tests/preset-catalog.test.ts",
         "tools/run_tests.py"],
  ev="VERSIONADA: 9 arquivos platform/tests/preset-*.test.ts e run_tests.py com test_studio_preset_identity e test_preset_runner. NÃO versionado: nenhum docs/planejamento/R42-FASE-O.md e nenhum commit de fase O.",
  crit="Matriz O.1–O.4 coberta item a item com mapa teste→requisito; --smoke, --fast e a suíte render com rc 0; regressão R4/R4.1/NS-001/fila preservada; zero asserção removida.",
  tests=["python tools/run_tests.py --smoke --json", "python tools/run_tests.py --fast --json",
         "python tools/run_tests.py --render --json", "npm test && npm run typecheck"],
  risks="Fechar O sem corrigir A-04 repete a lacuna de segurança. R-1 não tem teste de propagação às sub-composições.",
  auth="autonomous", authNote="executar suítes sem alterar thresholds já está autorizado; --render consome ~60–75 min.",
  next="Rodar --fast e npm test, escrever docs/planejamento/R42-FASE-O.md com o mapa teste→requisito e a primeira lacuna (JPEG→.png) herdada de N.5."),

 dict(id="Q03 — P renderizações reais", src="T-056 (§20)", sec="§20",
  desc="Literal: 'Após concluir a implementação e os previews, executar renderizações reais controladas' — uma da instância de referência e uma da nova, com HyperFrames integrado, FFmpeg/FFprobe e runtime fixado.",
  obj="Dois MP4 reais com resolução, FPS, duração, codec, frames, ausência de áudio, integridade, narração, manifesto e hashes validados.",
  pri="P0", deps=["Q03 — O testes automatizados"], state="needs_human",
  files=["renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase",
         "renderers/hyperframes/hf_adapter.mjs:359", "platform/src/preset-variables.ts",
         "tenants/marca-salao/guardrails.json"],
  ev="Nenhuma. R42-FASE-N.md:148 registra 'Nenhum render' e .workspace/entregas/r42/ está vazio [medido 07/12]. Nenhum MP4 versionado (a missão proíbe versionar automaticamente).",
  crit="Dois MP4 com os onze atributos medidos por ffprobe, zero faixas de áudio (VIDEO CLEAN), manifesto e hashes conferidos.",
  tests=["ffprobe por MP4", "python tools/run_tests.py --render --json", "conferência de hashes da árvore derivada"],
  risks="R-1: o host index.html declara zero data-composition-variables; as 28 vivem nas cinco subcomposições (R42-FASE-J.md:200-233). Passar variáveis pelo âmbito raiz pode renderizar sem as substituições silenciosamente; materializar no host cai em NATIVE_PROJECT_HASH_NOT_ALLOWED. A allowlist do tenant não contém o hash canônico c1efc9a4… de propósito → exportação bloqueia em TENANT_ALLOWLIST.",
  auth="needs-holder-approval",
  authNote="DECISÃO DO TITULAR obrigatória antes de render: composição derivada + registrar hash, OU revisar o template declarando variáveis no host. Adicionar hash à allowlist é proibição permanente.",
  next="Abrir a decisão R-1 ao titular com as duas opções e a constatação do bloqueio de allowlist; registrar a resposta em docs/planejamento/R42-FASE-P.md."),

 dict(id="Q03 — Q QA visual e criativo", src="T-057 (§21)", sec="§21",
  desc="Literal: 'Avaliar se a transformação da campanha em preset preservou a qualidade criativa do candidato C' — catorze critérios visuais, títulos de comprimentos diferentes e mídias de dimensões distintas.",
  obj="Comparativo Candidato C × instância R × instância C2 e registro das limitações sem tentar resolvê-las.",
  pri="P2", deps=["Q03 — P renderizações reais"], state="blocked",
  files=[".workspace/entregas/r41/02-candidato-c", ".workspace/entregas/r42/04-comparativos"],
  ev="Nenhuma na branch. O candidato C versionado existe (assets + provenance.json); o lado preset não existe porque P não rodou.",
  crit="Comparativo de três objetos nas catorze dimensões, com diferença visual relevante registrada; aprovação final é do titular.",
  tests=["capturas/fotogramas por cena pela suíte --render", "conferência de áreas seguras por perfil de saída"],
  risks="A-01 (CTA redundante) é defeito editorial herdado que a N.3 vetou corrigir; A-03 (contagem de movimento) diverge do número citado pela missão.",
  auth="needs-holder-approval", authNote="aprovação criativa é humana por definição da missão.",
  next="Adiar; pré-registrar A-01 e A-03 na documentação da fase."),

 dict(id="Q03 — R experiência do operador", src="T-058 (§22)", sec="§22",
  desc="Preencher a tabela de doze operações (escolher composição … localizar arquivos) com antes/depois da R4.2 e evidência, classificando cada uma em seis níveis de autonomia; 'não atribuir porcentagens arbitrárias de prontidão'.",
  obj="Medir a autonomia real conquistada pela interface, declarando denominador e metodologia.",
  pri="P2", deps=["Q03 — Q QA visual e criativo"], state="pending",
  files=["tools/studio/frontend", "docs/planejamento/R42-FASE-R.md (a criar)"],
  ev="Indícios versionados: R42-FASE-K.md e R42-FASE-L.md + commits b675fd4/52a0912/04cd3ed (prova de reabertura em navegador real). A tabela das doze operações não existe.",
  crit="Doze linhas com evidência apontando arquivo/commit; métrica com denominador declarado; frase de que a execução do agente não substitui homologação humana.",
  tests=["reaproveitar capturas de N.4; nenhuma suíte nova"],
  risks="Sem N.4 executado, a tabela vira presunção — o que o DRIVER l.113 veda.",
  auth="autonomous", authNote="fase marcada independent:true no DRIVER l.45; só é honesta depois de N.4.",
  next="Extrair da evidência de N.4 as linhas 'Criar trabalho/Validar/Salvar/Reabrir/Exportar' e escrever R42-FASE-R.md."),

 dict(id="Q03 — S entregas físicas", src="T-059 (§23)", sec="§23",
  desc="Criar <RAIZ>/.workspace/entregas/r42/ com a árvore da missão (LEIA-ME, 01-preset, 02-instancia-referencia, 03-instancia-nova, 04-comparativos, 05-interface, 06-validacoes, HASHES-SHA256.txt), conferindo existência, tamanho, integridade, hash e decodificação antes de informar caminhos.",
  obj="Entrega física verificável do preset e das duas instâncias.",
  pri="P3", deps=["Q03 — R experiência do operador"], state="pending",
  files=[".workspace/entregas/r42/ (existe, vazio [medido])", "platform/examples/presets"],
  ev="Nenhuma. Por construção esta fase produz evidência SÓ LOCAL: .workspace/ não sincroniza (DRIVER l.99).",
  crit="Cada caminho absoluto informado com existence+size+sha256+decode conferidos; manifesto íntegro.",
  tests=["sha256sum contra HASHES-SHA256.txt", "ffprobe de cada MP4", "conferência do manifesto"],
  risks="Se o resumo não for promovido para docs/planejamento/, a próxima estação reabre tudo.",
  auth="autonomous", authNote="escrita dentro de <RAIZ>/.workspace/ é autorizada.",
  next="Adiar até P/Q; ao executar, gerar também R42-FASE-S.md declarando o que é local."),

 dict(id="Q03 — T documentação", src="T-060 (§24)", sec="§24",
  desc="Criar/atualizar guia do operador (dez passos), guia técnico (dez temas), guia para novos presets (dez etapas) e atualização de contexto, distinguindo implementado / validado / limitação / proposta futura / aprovação pendente.",
  obj="Documentação canônica da nova capacidade, sem duplicação.",
  pri="P1", deps=["Q03 — S entregas físicas"], state="pending",
  files=["docs/planejamento/R42-CONTRATO-PRESET.md", "docs/planejamento/R42-ARQUITETURA-PRESETS.md",
         "docs/contexto/ESTADO-ATUAL.md", "docs/README.md", "docs/governanca/MAPA-DOCUMENTAL.md"],
  ev="Versionados: cinco docs técnicos das fases F–J servem de matéria-prima. Não existe guia de operador nem guia de criação de presets.",
  crit="T.1–T.4 presentes com os itens listados; zero afirmação de 'validado' sem evidência; limitações A-01…A-05 e R-1 nomeadas.",
  tests=["python tools/run_tests.py --fast (portabilidade de doc)", "conferência de links relativos"],
  risks="Documentar parametrização como concluída violaria R42-FASE-J.md:224.",
  auth="autonomous", authNote="escrita na branch autorizada; melhor custo-benefício entre as pendentes.",
  next="Escrever docs/planejamento/R42-FASE-T.md ancorado nos docs F–J, com R-1 e A-04 como limitação."),

 dict(id="Q03 — U Git, commits e PR Draft", src="T-061 (§25)", sec="§25",
  desc="Manter commits temáticos, revisar diff e git diff --check antes do push, excluir caches, conferir segredos, 'Criar PR Draft própria' e registrar a cadeia main → #58 → #59 → nova PR. 'Não executar merge. Não retirar o Draft sem autorização.'",
  obj="Abrir a PR Draft da R4.2 sobre a base correta e monitorar os workflows.",
  pri="P1", deps=["Q03 — T documentação"], state="partial",
  files=["feat/r42-presets-comerciais", "docs/governanca/CI-E-PRS.md", ".github/workflows"],
  ev="VERSIONADA: 50 commits na branch, HEAD 1b2cdbe == origin [medido 07/12], descendente da branch da #59 e de origin/main. NÃO feito: nenhuma PR da r42 (gh pr list → #58, #59 e #51 seguem Draft).",
  crit="PR Draft criada com base na branch da #59 enquanto ela estiver aberta; git diff --check limpo; nenhum segredo staged; workflows consultados sem rerun indiscriminado.",
  tests=["git diff --check origin/main...HEAD", "python tools/run_tests.py --fast antes do push"],
  risks="Abrir PR antes de P/Q apresenta parametrização como pronta. Força-push e merge permanecem proibidos.",
  auth="autonomous", authNote="PR Draft está prevista para a fase U; retirar de Draft e merge exigem o titular.",
  next="Ao fechar T: rodar git diff --check e criar a PR Draft com base em feat/r41-refinamento-motion-comercial."),

 dict(id="Q03 — V relatório final, aceite e parecer", src="T-062 (§26–§29)", sec="§26–§29",
  desc="Criar o relatório V.1–V.15, cruzar com os critérios de aceite (§27), as condições de no-go (§28) e o formato obrigatório da resposta final (§29).",
  obj="Parecer honesto de estado, pendências e handoff.",
  pri="P3", deps=["Q03 — U Git, commits e PR Draft"], state="needs_human",
  files=[".workspace/logs/r42/RELATORIO-R42-PRESETS-COMERCIAIS.md (a criar, só local)"],
  ev="Nenhuma. Existe só o rascunho de consolidação A–M em .workspace/logs/r42/runs/2026-12-07T0545Z-*.md — local, sem valor de prova (DRIVER l.99-112).",
  crit="V.1–V.15 completos; §27 julgado item a item com evidência versionada; no-go declarado quando aplicável; nenhuma fase 'aprovada' sem aprovação humana.",
  tests=["nenhum novo; consolidar saídas de O/P"],
  risks="§28 provavelmente dispara no-go hoje: sem render real nem prova de R-1, 'reutilização comprovada' e 'qualidade preservada' não se sustentam.",
  auth="needs-holder-approval", authNote="o aceite final é do titular.",
  next="Adiar; ao chegar, declarar R-1 e A-04 como pendências e P/Q como não concluídas."),
]

# ------------------------------------------------------- ETAPA E: 32 candidatos técnicos
# (número, título, estado [medido], evidência, mapeamento para o estado da fila)
E32 = [
 (1, "D5: exportação pode duplicar o mesmo perfil na fila", "aberto",
  "tools/studio/app.js:3835 + tools/studio_queue.py:651,702,828 (selectedByDefault); chave de dedupe (wid,mod,pid) em studio_queue.py:872; mitigação só no gate de opt-in :793",
  "pending", "P1", "autonomous", ["duplicar render do mesmo perfil"], []),
 (2, "Persistência do planejamento não é transacional", "partial",
  "atômico por arquivo em tools/video_studio.py:277-300; quatro escritas separadas em tools/studio_planning.py:537,1840,1860,1899",
  "partial", "P2", "autonomous", ["queda no meio deixa planning.json/videoDraft/motionPlan/work.json divergentes"], []),
 (3, "Fila sem watchdog de ausência de progresso", "partial",
  "lease em tools/studio_queue.py:42, recover_on_startup :1499 e _reconcile_running_item :1513; testes tools/tests/test_queue_process_restart.py:253,290,369; zero ocorrências de 'watchdog' em tools/ na origin/main e na r42 [medido]",
  "pending", "P1", "autonomous", ["hang sem exceção continua travando a fila"], []),
 (4, "Testes de CI compartilham loja e portas fixas", "partial",
  "loja global da estação em tools/tests/test_studio_templates.py:94; portas fixas 8803/8804/8807/8808/8810/8813/8815/8816 nos ci_*_proof.py; ArchivesGuard em tools/run_tests.py:257",
  "pending", "P1", "autonomous", ["duas automações paralelas colidem em loja/porta"], []),
 (5, "I-22: fila presa em running sem watchdog", "ja-corrigido",
  "merge 823d751 (PR #48) na origin/main + tools/tests/test_studio_queue_finalization.py:1; a main LOCAL (7f1c7ff [medido]) não tem a correção",
  "completed", "P0", "autonomous", [], []),
 (6, "Fila pode rodar motor diferente do escolhido", "aberto",
  "RENDERER_MISMATCH só em origin/feat/r42-presets-comerciais:tools/studio_queue.py:1602,1866 + tools/tests/test_studio_engine_consistency.py:319; na origin/main o snapshot congela motor só para hyperframes (studio_queue.py:492)",
  "validated", "P0", "autonomous", ["correção existe mas não integrada na main"], ["Q03 — U Git, commits e PR Draft"]),
 (7, "Paridade Python × Ajv nos presets", "partial",
  "tools/studio_presets.py:1-8,31,165 consome o contrato TS, não reimplementa; paridade TS×Ajv em platform/tests/contracts/* [medido: sem dois validadores em conflito para presets]",
  "validated", "P3", "autonomous", [], []),
 (8, "A-09: sem teste de paridade do tenant_validator Python × Ajv", "aberto",
  "docs/contexto/PROXIMOS-PASSOS.md:103; zero ocorrências de 'ajv' em tools/tests/test_* que citem tenant_validator [medido]",
  "pending", "P2", "autonomous", ["paridade entre camadas não comprovada"], []),
 (9, "Validação de caminhos de mídia (path escape)", "ja-corrigido",
  "platform/src/preset-media-verify.ts:240-256 (lstatSync por componente), PRESET_MEDIA_FILE_MISSING/NOT_REGULAR_FILE — só na r42",
  "validated", "P1", "autonomous", ["contrato ausente na main"], ["Q03 — U Git, commits e PR Draft"]),
 (10, "Validação de URLs (SSRF)", "ja-corrigido",
  "platform/src/relative-path.ts:25,96-100 + platform/tests/path-url-validation.test.ts:103-128; três desvios Ajv×TS declarados em :1-9",
  "completed", "P2", "autonomous", [], []),
 (11, "Isolamento multi-tenant na camada preset", "ja-corrigido",
  "platform/src/validate-preset.ts:876,997,1000 + tools/studio_presets.py:837 + tools/tests/test_studio_preset_identity.py:92 — só na r42",
  "validated", "P1", "autonomous", ["não integrado na main"], ["Q03 — U Git, commits e PR Draft"]),
 (12, "Junction/symlink em diagnostic_path sem teste", "partial",
  "cobertura de junction só na camada preset (platform/tests/preset-media-verify.test.ts:209, preset-integrity.test.ts:390); sem teste de junction para diagnostic_path (tools/tests/test_render_hyperframes.py:51-61 cobre só symlink)",
  "pending", "P2", "autonomous", ["recomendação 5 da I-015 não executada"], []),
 (13, "Códigos estáveis de falha incompletos no render", "partial",
  "40+ códigos PRESET_* em platform/src/validate-preset.ts; mas tools/produce_video.py:689-698 emite failureCode: null",
  "partial", "P1", "autonomous", ["máquina não distingue causa de falha no caminho de render"], []),
 (14, "A-04: JPEG nomeado .png passa na validação de mídia", "aberto",
  "platform/src/preset-media-verify.ts:275-283 calcula realType e nunca o compara à extensão; platform/src/preset-contract.ts:101-104 aceita ['.png','.jpg','.jpeg','.webp']",
  "pending", "P0", "autonomous", ["validador mais permissivo que o contrato"], []),
 (15, "REQUIRE_RENDER não é encaminhado pelo run_tests", "aberto",
  "lido por tools/tests/test_multi_format.py:31, test_produce_video.py:56, test_campaign_proof.py:218; fixado em .github/workflows/local-render-validation.yml:174; tools/run_tests.py não define nem encaminha (só :27,:334) [medido]",
  "pending", "P0", "autonomous", ["gate local pode reportar ok com exportação pulada"], []),
 (16, "Runner não reporta motivo dos skips", "partial",
  "tools/run_tests.py:190,282 sem skipReasons; docs/governanca/CI-E-PRS.md:106 alega '0 skips'",
  "partial", "P2", "autonomous", ["gate não prova quais casos não rodaram"], []),
 (17, "Testes com estado global da estação", "aberto",
  "tools/tests/test_studio_templates.py:94 opera na loja real; 8 portas fixas; 13 arquivos platform/tests/*.test.ts usam os.tmpdir() fora de <RAIZ>",
  "pending", "P1", "autonomous", ["viola a regra de armazenamento do AGENTS.md e impede paralelismo"], []),
 (18, "Regressões da pilha de preset só na branch", "partial",
  "test_studio_queue_finalization.py:1 (main), test_tenant_contracts.py:174-199 (allowlist), test_studio_preset_identity.py:41-169 (só r42)",
  "partial", "P1", "autonomous", ["main não protege o contrato de identidade de trabalho"], []),
 (19, "Allowlist de hashes diverge entre refs", "aberto",
  "4 hashes em tools/tests/test_tenant_contracts.py:174-181 e tenants/marca-salao/guardrails.json na origin/main; 5 na r42 (adicionou 5496f905ff6f…) [medido]",
  "pending", "P0", "needs-holder-approval", ["integrar a r42 sem o guardrails.json correspondente quebra o gate"], []),
 (20, "Proteção da main sem nenhum required check", "aberto",
  "gh api .../branches/main/protection → enforce_admins=true e sem required_status_checks [medido 07/12]",
  "needs_human", "P1", "needs-holder-approval", ["nada impede merge sem CI verde"], []),
 (21, "HyperFrames virou motor default, não opt-in", "aberto",
  "tools/video_studio.py:798-800 (DEFAULT='ffmpeg', PREFERRED='hyperframes'), :2061-2064 (tenant_hyperframes_ready → default), :824-837; decisão docs/decisoes/MKT-VIDEO-003",
  "pending", "P1", "needs-holder-approval", ["trabalho novo cai em hyperframes sem pedido explícito"], []),
 (22, "Resolução de FFmpeg em worktree", "ja-corrigido",
  "tools/render_local.py:212-234 consulta <root>/.workspace/tools/ffmpeg e a raiz principal via bootstrap_ffmpeg._resolve_main_root (:224)",
  "completed", "P2", "autonomous", [], []),
 (23, "VIDEO CLEAN (--clean) com -an", "ja-corrigido",
  "tools/produce_video.py:610, render_pipeline.py:982, render_local.py:919/680, studio_queue.py:1749; testes test_render_pipeline.py:1170-1196 e test_build_video.py:176-205",
  "completed", "P0", "autonomous", [], []),
 (24, "Narração fora de 04-legendas no fluxo de preset", "partial",
  "obrigatória no HF (tools/render_hyperframes.py:298-304); no fluxo preset vai para o diretório do trabalho (tools/studio_presets.py:654,675)",
  "pending", "P2", "needs-holder-approval", ["diverge da redação da regra no AGENTS.md"], []),
 (25, "Manifestos de entrega", "ja-corrigido",
  "tools/render_pipeline.py:124,575; render_hyperframes.py:288; consumo em studio_queue.py:1432 e studio_work_backup.py:453-457; vínculo motor↔manifesto testado na r42 (29ff4ce)",
  "completed", "P1", "autonomous", [], []),
 (26, "Render não interativo não homologado", "aberto",
  "só comprovado em sessão desktop interativa: docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md §R1; docs/contexto/PROXIMOS-PASSOS.md:38; runbook docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md",
  "needs_human", "P1", "needs-holder-approval", ["sem garantia de headless em CI/serviço"], []),
 (27, "Exportação multiformato fora do contrato de preset", "aberto",
  "máx. 3 perfis (platform/src/preset-contract.ts:164), só 3 verticais de vídeo homologados (:60-64), mídia de entrada .mp4/.mov (:103)",
  "pending", "P2", "autonomous", ["carrossel/feed quadrado fora do contrato"], []),
 (28, "Docs de governança divergem das faixas de teste", "aberto",
  "docs/governanca/CI-E-PRS.md:23 (main local) declara smoke 25/fast 29/render 22/all 51; origin/main:37 declara smoke 29/fast 33; teste real na origin/main é test_31_fast_preserva_34_modulos_e_smoke_30 (tools/tests/test_run_tests.py:481-492); docs/contexto/ESTADO-ATUAL.md:3 fixa base 8cfaea8 com origin/main em 6568f5f",
  "pending", "P1", "autonomous", ["docs não servem como lista de trabalho confiável"], []),
 (29, "Caminhos literais de máquina em docs versionados", "aberto",
  ".workspace/devlogs/etapa5-agente3.md:7,136,140; etapa5-agente9.md:7; contexto_projeto.md:940,1213,1416; 02-reels-shorts/ns-001-.../resultado-03/RELATORIO.md:70 (C:/Users/Loja/...)",
  "pending", "P2", "autonomous", ["viola 'documento versionado não fixa caminho de máquina'"], []),
 (30, "19 arquivos versionados dentro de .workspace/", "aberto",
  "[medido] .workspace/devlogs/etapa5-agente*.md e etapa6-agente*.md rastreados em ambas as refs — exceção documentada em docs/governanca/CI-E-PRS.md:140 (tools/devlog_sync.py)",
  "needs_human", "P3", "needs-holder-approval", ["tensão com a regra de que .workspace/ não sincroniza"], []),
 (31, "Evidências locais não sincronizadas", "aberto",
  "[medido] 04-legendas/ns001_roteiro_001_v2*_studio_bella{.srt,_narracao.txt} e 02-reels-shorts/.../editorial-v2/ estão untracked nesta estação; skills-lock.json idem",
  "pending", "P2", "needs-holder-approval", ["entrega existe só nesta máquina"], []),
 (32, "NS-001: pendências comerciais do resultado-03", "aberto",
  "02-reels-shorts/ns-001-reels-organizacao-agenda/resultado-03/RELATORIO.md:11,15-17,50-53,80,91-92 — revisão humana pendente, CTA reprovado no teste renderizado, UTMs aguardando aprovação, publicação não feita",
  "needs_human", "P1", "needs-holder-approval", ["nada automatizável sem decisão do titular"], []),
]

STATUS_LABEL = {"pending": "pendente", "ready": "pronto", "partial": "parcialmente implementado",
                "validated": "corrigido, aguardando integração", "blocked": "bloqueado",
                "needs_human": "depende do titular", "completed": "concluído"}
CLASSIFY = {"Implementado": "código presente na ref medida", "Testado": "teste exercita o contrato",
            "Integrado": "alcançável em origin/main"}


def items():
    out = []
    seq = 0
    for it in R42:
        seq += 1
        out.append({
            "id": it["id"], "sourceId": it["src"], "title": it["id"], "description": it["desc"],
            "goal": it["obj"], "priority": it["pri"], "status": it["state"],
            "dependencies": it["deps"], "acceptanceCriteria": [c for c in it["crit"].split("; ")],
            "evidence": [it["ev"]], "requiredTests": it["tests"], "ownership": "automation",
            "authorization": it["auth"], "authorizationNote": it["authNote"], "attempts": [],
            "blocker": None if it["state"] not in ("blocked", "needs_human") else it["risks"],
            "risks": it["risks"], "files": it["files"], "missionSection": it["sec"],
            "nextAction": it["next"], "lastUpdatedUtc": UTC, "lane": "r42-fila",
        })
    for (n, title, estado, ev, st, pri, auth, impact, deps) in E32:
        seq += 1
        out.append({
            "id": f"BK-{n:02d} {title}", "sourceId": f"E.{n}", "title": title,
            "description": f"Inventário técnico {n}: {title}",
            "goal": "; ".join(impact) if impact else "sem impacto pendente identificado",
            "priority": pri, "status": st, "dependencies": deps,
            "acceptanceCriteria": [f"evidência de correção versionada e executável em origin/main"]
            if st != "completed" else ["já integrado em origin/main com teste"],
            "evidence": [ev], "requiredTests": ["python tools/run_tests.py --fast"],
            "ownership": "automation",
            # Faixa técnica NÃO é trabalho selecionável nesta fundação: o titular ainda não aprovou
            # nenhuma correção do inventário, e a missão proíbe implementá-la aqui.
            "authorization": "proposed", "suggestedAuthorization": auth,
            "authorizationNote": "importado da auditoria como CANDIDATO; só vira trabalho de automação "
            "quando o titular mover authorization para mission:qoder03 (não inferir aprovação do inventário)",
            "attempts": [], "blocker": None,
            "impact": impact, "auditEstado": estado, "lane": "backlog-tecnico",
            "lastUpdatedUtc": UTC,
        })
    return out


def backlog():
    its = items()
    return {"schema": "qoder-foundation/backlog@1", "generatedAtUtc": UTC, "raiz": RAIZ,
            "policy": {
                "mapeamentoEstado": STATUS_LABEL,
                "regraIntegracao": "corrigido só em branch = validated, nunca completed; completed exige evidência alcançável em origin/main",
                "autorizacao": "itens com authorization != autonomous/mission:qoder03/reopened-by-holder não são selecionáveis pela automação",
                "faixas": "lane=r42-fila carrega autorização do titular (06/12) e é a única faixa selecionável agora; "
                "lane=backlog-tecnico é candidato investigado pela auditoria com authorization=proposed — "
                "o inventário NÃO autoriza implementar (MISSÃO QODER-02 §ETAPA E)",
                "fontes": ["sessão reconcilia-r42 (ETAPA D)", "sessão auditoria-backlog (ETAPA E)",
                           "R42-DRIVER.md", "docs/planejamento/R42-FASE-*.md", "código 1b2cdbe/6568f5f"]},
            "sequence": {it["id"]: i + 1 for i, it in enumerate(its)},
            "items": its}


def render_reconciliation_md():
    L = ["# ETAPA D — Reconciliação dos itens R4.2 em atraso",
         "",
         f"Gerado em {UTC} a partir da sessão delegada `reconcilia-r42` (somente-leitura) contra "
         "`docs/planejamento/R42-MISSAO-presets-comerciais.md`, `docs/planejamento/R42-DRIVER.md`, "
         "os documentos de fase versionados e o código de `origin/feat/r42-presets-comerciais` "
         "(`1b2cdbe`, 50 commits sobre `origin/main` `6568f5f`).",
         "",
         "Regras aplicadas (DRIVER l.92–115): documento de planejamento não é evidência de execução; "
         "evidência só em `.workspace/` ou no ledger do TaskFlow vale **zero** como prova; na dúvida "
         "entre 'já feito' e 'não comprovável aqui', o estado é pendente. Por isso nenhum item é "
         "reconduzido a `completed` a partir do log local alheio — o que existe é revalidação.",
         "",
         "## Sumário", "",
         "| Item | Origem | § | Estado | Prioridade | Autorização |", "| --- | --- | --- | --- | --- | --- |"]
    for it in R42:
        L.append(f"| {it['id']} | {it['src']} | {it['sec']} | **{STATUS_LABEL[it['state']]}** | "
                 f"{it['pri']} | {it['auth']} |")
    L += ["", "Contagem: 3 parcialmente implementados (N.0, N.5, O + U), 1 bloqueado (Q), "
          "3 dependentes do titular (P, V + Q por aprovação criativa), 3 pendentes sem implementação "
          "(N.4, R, S, T).", "", "---", ""]
    for it in R42:
        L += [f"## {it['id']}", "",
              f"- **Identificador original:** {it['src']} (seção {it['sec']} da missão)",
              f"- **Descrição:** {it['desc']}",
              f"- **Objetivo:** {it['obj']}",
              f"- **Prioridade:** {it['pri']}",
              f"- **Dependências:** {', '.join(it['deps']) if it['deps'] else '—'}",
              f"- **Arquivos envolvidos:** " + ", ".join(f"`{f}`" for f in it["files"]),
              f"- **Estado comprovado:** {STATUS_LABEL[it['state']]}",
              f"- **Evidência existente:** {it['ev']}",
              f"- **Critérios de aceite:** {it['crit']}",
              f"- **Testes necessários:** " + "; ".join(f"`{t}`" for t in it["tests"]),
              f"- **Riscos:** {it['risks']}",
              f"- **Autorização necessária:** {it['authNote']}",
              f"- **Próxima ação concreta:** {it['next']}", ""]
    L += ["## Gate de revalidação N.0", "",
          "N.0 não é trabalho novo: é a reexecução das verificações N.1–N.3 **nesta estação**, porque "
          "os gates que sustentaram o fechamento de T-063 vivem em `.workspace/logs/r42/runs/` e o "
          "ledger é estado de harness. O DRIVER exige revalidar antes de confiar no `completed` "
          "herdado; sem N.0 fechado, o pai T-054 não fecha e O/P perdem base.", "",
          "## Itens que não rodam sem o titular", "",
          "- **P** — escolher entre composição derivada com hash registrado ou revisão do template "
          "(e adicionar hash à allowlist é proibição permanente).",
          "- **Q** — aprovação criativa é humana.",
          "- **U** — PR Draft só na sua fase; retirar de Draft exige autorização.",
          "- **V** — aceite final.",
          "- **BK-19/20/21/26/30/32** do inventário técnico (allowlist, proteção da branch, motor "
          "default, render headless, devlogs versionados, NS-001).", "",
          "## Próxima tarefa elegível (seleção determinística)", "",
          "`Q03 — N.0 revalidar reuse do preset`: dependências satisfeitas com evidência versionada "
          "alcançável, menor sequência, sem render, sem navegador e sem decisão humana. Substituto "
          "legítimo se o Studio não subir nesta estação: `Q03 — N.5` (determinística, corrige A-04), "
          "formalmente dependente de N.0.", "",
          "## Incertezas declaradas", "",
          "- Os gates `ci_studio_preset_reuse_proof.py`, `run_tests.py --fast` e `npm test` **não** "
          "foram executados pela sessão de auditoria; as contagens 1138/555 citadas de "
          "`R42-FASE-N.md` são **[declarado]** de outra estação.",
          "- Se `platform/node_modules` e o runtime do Studio permitem reexecutar a prova HTTP sem "
          "instalação nesta máquina, não foi verificado (instalar seria escrita).",
          "- Os três cenários de N.5 sem prova não estão nomeados no documento; A-04/arquivo inválido "
          "é inferência, os outros dois ficaram como **[não identificado]**.", ""]
    return "\n".join(L) + "\n"


def main():
    os.makedirs(STATE, exist_ok=True)
    bl = backlog()
    js = json.dumps(bl, ensure_ascii=False, indent=2) + "\n"
    for target in (os.path.join(FOUNDIR, "03-BACKLOG-CONSOLIDADO.json"),
                   os.path.join(STATE, "BACKLOG.json")):
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(js)
    with open(os.path.join(FOUNDIR, "02-RECONCILIACAO-R42.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render_reconciliation_md())
    print(json.dumps({"itens": len(bl["items"]), "filaR42": len(R42), "tecnico": len(E32),
                      "escritos": ["02-RECONCILIACAO-R42.md", "03-BACKLOG-CONSOLIDADO.json",
                                   "state/BACKLOG.json"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()

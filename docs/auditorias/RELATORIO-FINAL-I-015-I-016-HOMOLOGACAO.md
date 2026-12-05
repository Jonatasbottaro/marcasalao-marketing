# Relatório final — fechamento técnico das homologações I-015 e I-016 (missão I-016F)

- **Base verificada:** `origin/main` `f8f12093a49cd02a463b8c8500ceb77bb446ed74`
  (merge da PR #55, 2026-12-05T02:05:11Z), conferida por `git fetch --prune` + API do
  GitHub em 05/12/2026. Branch deste documento: `docs/i016f-fechamento-homologacao`,
  worktree `<RAIZ>/.workspace/worktrees/i016f`.
- **Data de fechamento:** 05/12/2026.
- **Natureza:** consolidação documental e auditoria de evidências já produzidas. Nenhum
  render longo foi repetido; nenhum merge, deploy, publicação ou agendamento executado.
- **Evidências brutas:** `.workspace/logs/i015/`, `.workspace/logs/i016d1/`,
  `.workspace/logs/i016d2/`, `.workspace/logs/i016f/` e entregas em
  `.workspace/worktrees/i015/.workspace/studio/works/demo-marca-salao/` — **locais da
  estação, não versionadas, não sincronizam por Git**. Este relatório e o
  [runbook Windows](../operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md) são o registro portátil.

## 1. Identificação e escopo

| Campo | Valor |
| --- | --- |
| Missão | I-016F — consolidação, governança e fechamento das homologações I-015/I-016 |
| Estação | Windows 11 build 26200, sessão desktop interativa (Console, Ativo) |
| `<RAIZ>` | o checkout principal desta estação (`git rev-parse --show-toplevel`) |
| Worktree própria | `<RAIZ>/.workspace/worktrees/i016f`, branch `docs/i016f-fechamento-homologacao` |
| Base | `origin/main` `f8f12093` — documentação independente, sem empilhamento (a I-015/I-016 já está integrada via PR #53) |
| Checkout principal | **não tocado** (defasado e com alterações locais pré-existentes de outra sessão) |
| Worktree i015 | preservada intacta, incluindo o patch temporário do `env.sh` sem commit |
| PR da missão | Draft própria, criada sobre a `main`; nenhuma PR de outra sessão alterada |

Fontes lidas integralmente antes de consolidar: relatório I-015
(`RELATORIO-I-015-HOMOLOGACAO-OPERACIONAL.md`), complemento I-016 D2
(`COMPLEMENTO-I-016-D2.md`), seções I-016 de `ESTADO-ATUAL`/`PROXIMOS-PASSOS`/`HANDOFF`,
AGENTS.md, política documental, mapa documental, CI-E-PRS, guia do painel, runbook HF-001,
decisões MKT-VIDEO-002/003. Estado das PRs #53/#54/#55 verificado na API (não presumido).

## 2. Histórico consolidado (I-015 → I-016 → D2 → I-016F)

1. **I-015 (04/12/2026)** — homologação operacional ponta a ponta sobre a branch
   `codex/i015-homologacao-operacional` (base `1e8ef73a`). Fluxo briefing → planejamento →
   mídias → Video Studio → pré-voo → fila exercitado com a fixture `demo-marca-salao`.
   Três correções com teste (C1: erro opaco sem bash → causa explícita + pré-voo
   `ENV_MISSING_BASH`; C2: erro da aplicação aos editores invisível → alerta na tela;
   C3: opções de aplicar sem conteúdo pré-marcadas → desabilitadas com motivo).
   Smoke 444 → 447 testes. Parecer **GO COM RESSALVAS**: sem bash, sem MP4 (D1).
   Cinco defeitos registrados D1–D5. Nenhum vídeo produzido então.
2. **I-016 (04/12/2026)** — correção dos P3 remanescentes: D2 (salvar da Etapa 3 apagava
   `ideaText`/briefing → hidratação + escrita só de campo presente), D3 (cabeçalho com
   tenant errado → lê o trabalho aberto), D4 (`--check` dizia "Ambiente pronto" sem bash →
   item `bash` na readiness). Commit `cb1f97f`; smoke **459 testes / 458 ok / 1 skip**.
   CI da branch corrigido (3 correções só de teste) e verde; **PR #53 mesclada pelo titular
   em 2026-12-04T19:20:22Z** (merge `b30e766`), CI da `main` verde no mesmo SHA.
   D1 reavaliado: bash portátil existe em `<RAIZ>/.workspace/tools/gitbash` (5.2.37
   MINGW64) — registro corrigido pelas PRs #54 (04/12 22:43Z) e #55 (05/12 02:05Z, merge
   `f8f12093`). D5 (lote pré-marcado) seguiu aberto.
3. **I-016 D2 (05/12/2026)** — investigação autorizada da falha de Chrome: quatro
   tentativas de render falharam no startup do Chrome (`Target closed`,
   exit `2147483651 = 0x80000003 STATUS_BREAKPOINT`, dumps Crashpad pré-perfil). Probes
   controlados com sandbox ativo e logging oficial mostraram a configuração funcional em
   sessão interativa. **Quinta tentativa, em sessão desktop interativa normal: job
   `e9dbea10e478` completed em ~40 s**, check `ok=true`/`browserSkipped=false`, MP4 +
   narração TXT + manifesto válidos, Studio `overallStatus=completed`. Nenhum ajuste de
   código necessário. Patch temporário do `env.sh` presente nos dois lados (falhas e
   sucesso) — não era o fator diferenciante.
4. **I-016F (05/12/2026, esta missão)** — preflight e verificação de PRs na API; auditoria
   do patch `env.sh` (Fase B); consolidação e reverificação independente das evidências
   (Fase C); runbook Windows e este relatório (Fases D/E); correções documentais simples
   (Fase F); validação leve (Fase G); riscos R1–R7 (§8); PR Draft própria (Fase I);
   limpeza restrita ao que a missão criou (Fase J).

## 3. Resultado técnico — o que foi efetivamente comprovado

Matriz completa (14 etapas, com natureza execução/histórico/aprovação humana e limitações)
em `<RAIZ>/.workspace/logs/i016f/fase-c-matriz-evidencias.md` (local). Síntese verificável:

| Frente | Resultado | Natureza |
| --- | --- | --- |
| Ambiente + bash | `ready: true` com `BASH` apontando para o bash portátil; sem bash, readiness reprova com causa clara | execução (I-016/D4) + histórico (I-015) |
| Runtime HyperFrames | 0.9.103 pinado, instalado e refletido no manifesto | execução (conferido nas worktrees i015 e i016f) |
| Render real | Job `e9dbea10e478` completed (~40 s), Chrome real com sandbox ativo | execução (D2); CI `render real` verde em ubuntu/windows nos runs `47380373890`/`47407260555` (histórico, SHA `cb1f97f`/`b30e766`) |
| VIDEO CLEAN | ffprobe **reexecutado em 05/12 pela I-016F**: h264 1080×1920 30/1 fps yuv420p 14.000000 s, **1 vídeo / 0 áudio** | execução (reverificação independente) |
| Integridade | sha256 recomputados pela I-016F conferem: MP4 `52806609b3870375a577a16c37b18097a40a9b0fb697bd8599149469331a5090` (437.908 bytes); narração TXT `ff7fc2d654427e37319281e095c9dc1da3c71f49784505d3ca84e6773a8e8f0d` (408 bytes) | execução |
| Check do motor | Relatório `90202ea9-66ca-49d3-a55b-49dc11e216ea`: `ok=true`, `browserSkipped=false`; lint/runtime/layout/motion/contrast/craft/audio todos `ok=true` | execução (D2), relido pela I-016F |
| Manifesto | `delivery-manifest.json` schemaVersion 1, adapter hyperframes 0.9.103, packageId `execution-v1-35152ea5a848c7e686c0b47ba080c8681fce9d53c84a47948c18f3c77a28ce7a` | execução (lido integralmente) |
| Studio | `export-status` `ok=true`/`completed`; `/api/works/open` → `overallStatus=completed`, `completedCount=1` | execução (D2), JSON relido pela I-016F |
| Narração | TXT pt-BR por cena/tempo (0–4 / 4–10 / 10–14 s); áudio não gerado (política do projeto); sem SRT no modo clean (MKT-VIDEO-002) | execução |

**O vídeo produzido é prova técnica de homologação, NÃO campanha comercialmente aprovada.**
Aprovação editorial, de marca e comercial permanece pendência humana (§9).

## 4. Diagnóstico Chrome — três conclusões distintas (obrigatório preservar)

- **Comprovado:** a renderização real foi concluída na sessão de desktop interativa
  utilizada (job `e9dbea10e478`, sandbox habilitado, check ok). A configuração — binário
  Chrome 158.0.8127.108, argumentos headless do runtime, env allowlisted, perfil/TEMP sob
  `.workspace/tmp/hf001/` em formato Windows — é funcional: probes exatos ficaram vivos e
  o render completou.
- **Fortemente indicado:** o contexto de lançamento do Chrome (contexto de execução do
  processo servidor) influencia a falha observada. As quatro falhas anteriores ocorreram
  com servidor iniciado em contexto não interativo; a intermitência da sessão anterior
  (2 checks ok entre falhas) é consistente com contextos alternados de lançamento.
- **Ainda não comprovado:** qual mecanismo específico do contexto não interativo provoca
  o aborto (window station/desktop não interativo, Job object com restrições de UI ou
  token restrito herdado do executor — hipóteses abertas). Não comprovável post-mortem
  sem instrumentação; os 6 dumps Crashpad preservados em `.workspace/logs/i016d2/crashdumps/`
  podem identificar o módulo faultante com depurador (análise não executada).

**Nenhuma causa-raiz definitiva é declarada.** O sandbox nunca foi desativado em nenhuma
tentativa ou probe; desativá-lo não é caminho de contorno aceitável.

## 5. Patch temporário do `env.sh` — auditoria e destino

Alteração não versionada na worktree i015 (`renderers/hyperframes/config/env.sh`, +25
linhas, dois blocos `case MINGW*|MSYS*|CYGWIN*` convertendo TEMP/TMP/TMPDIR e caches de
MSYS para Windows via `cygpath -w`), registrada em
`.workspace/logs/i016d2/env-sh-temporario.diff` (local).

**Classificação: REDUNDANTE no caminho de produção.** Testes dirigidos controlados
(T1–T5, sem Chrome; registro em `.workspace/logs/i016f/fase-b-env-sh.md`, local):

| # | Experimento | Resultado |
| --- | --- | --- |
| T1 | node nativo spawned por bash com TEMP POSIX | MSYS2 converte automaticamente para forma Windows |
| T2 | cadeia real com `env.sh` **commitado** (sem patch) | TEMP chega ao node em forma nativa; `mkdtempSync` funciona |
| T3 | caminho com espaços | conversão correta preservada |
| T4 | cadeia python → bash → node (a do adaptador) | idem T2 — o patch não é necessário |
| T5 | node sem parent MSYS (contexto de probe) | ENOENT `\c\…` só se reproduz aqui — fora do caminho de produção |

Consequências:

1. A afirmação da D2 de que o patch era "necessário" foi **retificada por nota aditiva**
   no complemento (texto original preservado, conforme política documental).
2. **Não promovido** ao código permanente (regra de decisão da missão: sem necessidade
   comprovada, não versionar). **Não removido** da worktree i015 (proibição expressa).
3. Teste de regressão criado nesta missão: `EnvShNativeTempTest` em
   `tools/tests/test_render_hyperframes.py` — fixa o invariante de que o TEMP chega ao
   node em forma Windows e o `mkdtemp` do perfil funciona com o `env.sh` commitado.
   Executado: módulo com 11 casos, 10 ok + 1 skip habitual (symlink sem privilégio).
4. Destino recomendado: manter o patch como evidência local na i015 até decisão do
   titular; se a worktree for encerrada um dia, o descarte do patch exige autorização
   explícita (R3).

## 6. Reconciliação das contagens de teste (444 / 447 / 459)

Logs brutos relidos pela I-016F em `.workspace/logs/i015/` (local):

| Log | Total | OK | Skip | Contexto |
| --- | --- | --- | --- | --- |
| `baseline-smoke.log` | 444 | 443 | 1 | baseline pré-correções I-015 |
| `pos-fix-smoke.log` | 447 | 446 | 1 | pós C1–C3 (I-015) |
| `pos-fix-p3-smoke.log` | 458 | 457 | 1 | pós-P3 intermediário (I-016) |
| `pos-fix-p3-smoke-2.log` / `-final.log` | 459 | 458 | 1 | final I-016 em `cb1f97f` |

**Sem contradição:** os números são totais de casos executados em SHAs/momentos diferentes
(o aumento corresponde aos testes novos das correções). O skip único é
`test_rejects_symlink_escape` (sem privilégio de symlink no Windows), habitual. Os
contratos de `tools/run_tests.py` pinam contagem de **módulos** por faixa (fast/smoke),
não de casos — o caso novo da I-016F não altera contrato.

## 7. Testes — próprios desta missão vs herdados

**Executados pela I-016F (05/12/2026, worktree i016f, base `f8f12093` + alterações):**

| Verificação | Resultado |
| --- | --- |
| `python tools/tests/test_render_hyperframes.py -v` (com `EnvShNativeTempTest` novo) | 11 casos: 10 ok, 1 skip (symlink), 0 falhas |
| `python tools/tests/test_run_tests.py` (contratos de faixas) | 47 ok |
| Testes dirigidos T1–T5 da Fase B (conversão MSYS, sem Chrome) | conforme §5 |
| Recomputação sha256 (MP4 + TXT) e `ffprobe` independente | conferem (§3) |
| `git diff --check`, verificação de links/índices dos documentos tocados | ver §10 e registro da Fase G em `.workspace/logs/i016f/` (local) |

**Herdados (não reexecutados nesta missão; valem para seus SHAs originais):** smoke 459
(`cb1f97f`), `--fast` 529/528 (`bcdffdd`), módulos D2/D3/D4 (9/15/47), CI runs
`47380373890`/`47407260555`, render real D2 (~40 s). **Não executados:** tiers `--fast` e
`--render` completos nesta missão (proporcionalidade: nenhuma alteração funcional no
adaptador; o render real já está comprovado e a missão proíbe repeti-lo). Checks de CI de
outro SHA não são tratados como validação do commit novo — o CI da PR própria é apurado
na Fase I e registrado no relatório de fechamento local.

## 8. Riscos e pendências remanescentes (R1–R7)

| Risco | Severidade | Impacto | Evidência | Status | Próximo responsável | Próxima ação | Autorização necessária |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **R1 — Chrome em contexto não interativo** | Alta (para automação) | Render não homologado fora de sessão desktop interativa; mecanismo exato da falha aberto | 4 jobs failed + 6 dumps Crashpad (`.workspace/logs/i016d2/`, local); probes D2 §3 | Aberto — mitigado por regra operacional (runbook §3) | Titular + próxima sessão técnica | Se recorrer: instrumentar SessionId/window station/job object; opcional analisar dumps com depurador | Sim para investigação adicional; nunca para desativar sandbox |
| **R2 — Execução Windows limitada a uma estação/composição** | Média | Outras versões, composições longas e máquinas precisam de evidência própria | Runbook §8; homologação cobre Win11 26200 / Chrome 158 / HF 0.9.103 / demo 14 s | Aberto — documentado | Operador de cada estação | Revalidar pelo runbook ao trocar estação/versão | Não para seguir o runbook; sim para produção de mídia |
| **R3 — Destino do patch temporário env.sh** | Baixa | Patch redundante permanece sem commit na worktree i015; risco de promoção indevida ou descarte acidental | Auditoria Fase B (§5); diff preservado | Aberto — decisão humana pendente | Titular | Decidir manter como evidência ou descartar; não promover sem necessidade comprovada | Sim (descarte ou promoção) |
| **R4 — Campanha comercial não aprovada** | Alta (comercial) | O vídeo é prova técnica; publicação sem aprovação editorial/de marca violaria o fluxo | §3; NS-001 segue `internal-draft`; P0 comercial do NS-001 aberto | Aberto — fora do escopo técnico | Titular (editorial/marca) | Aprovação humana da peça e retomada do P0 NS-001 | Sim (publicação/agendamento sempre manual) |
| **R5 — Governança da `main` sem required checks** | Média | Proteção opção C bloqueia force-push/deleção, mas não exige checks/reviews para merge | CI-E-PRS §7; leituras de proteção nas rodadas I-006/I-011 | Aberto — questão independente de governança | Titular | Decidir ativar required checks/rulesets | Sim (configuração de proteção) |
| **R6 — Evidências locais não portáteis** | Média | Logs, checks, dumps e entregas em `.workspace/` não viajam entre estações; perda local = perda de evidência | AGENTS.md; matriz Fase C | Aberto — mitigado por este relatório + runbook versionados | Cada estação | Preservar `.workspace/logs/i015|i016d1|i016d2|i016f/`; transferir evidência crítica só com autorização | Sim para mover/remover evidências |
| **R7 — Pendências I-015 remanescentes** | Baixa–Média | D5 (lote de exportação todo pré-marcado, risco de render duplicado); vetor de junction como teste de regressão do `diagnostic_path` não convertido | Relatório I-015 §14.7/§14.10; PROXIMOS-PASSOS §I-016 itens 3–4 | Aberto — registrado, não corrigido nesta missão | Próxima sessão técnica | Corrigir D5 com teste (escopo/UX a decidir); converter vetor junction em teste | Sim para nova frente de implementação |

Nenhum desses riscos foi corrigido nesta missão além do registro documental e do teste
de regressão do `env.sh` (que protege a conclusão da Fase B, não altera produção).

## 9. Pendências humanas (decisões do titular)

1. **Revisão e merge da PR Draft desta missão** — a I-016F não executa merge nem retira
   o Draft sem autorização.
2. **R3:** destino final do patch temporário do `env.sh` na worktree i015.
3. **R4:** aprovação editorial/de marca de qualquer peça antes de publicação; o vídeo
   demo não é campanha aprovada.
4. **R5:** ativar (ou não) required checks/rulesets na `main`.
5. **R1 (opcional):** autorizar análise dos dumps Crashpad ou nova instrumentação se a
   falha de Chrome recorrer.
6. **D5 e vetor junction (R7):** autorizar a próxima frente de correções.
7. **Encerramento da worktree i015** (branch remota já mesclada): só com autorização,
   preservando ou transferindo antes o patch e as evidências dependentes.

## 10. Documentação produzida e correções simples (Fases E/F)

Criados nesta missão (branch `docs/i016f-fechamento-homologacao`):

| Arquivo | Conteúdo |
| --- | --- |
| `docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md` | este relatório |
| `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` | procedimento Windows validado (pré-requisitos, sessão interativa, produção, validação ffprobe, diagnóstico, limitações) |
| `tools/tests/test_render_hyperframes.py` | + `EnvShNativeTempTest` (regressão do invariante MSYS→Windows, Fase B) |

Atualizados aditivamente (histórico preservado, notas datadas):

- `docs/README.md` — adendo I-016F + linhas de fonte canônica (runbook Windows, relatório final).
- `docs/governanca/MAPA-DOCUMENTAL.md` — §15 adendo I-016F com os documentos novos.
- `docs/contexto/ESTADO-ATUAL.md` — cabeçalho de base atualizado para `f8f12093` (bases
  anteriores preservadas) + seção I-016F; nota aditiva na seção I-016 apontando a
  superação do "render real não executado" pela D2.
- `docs/contexto/PROXIMOS-PASSOS.md` — cabeçalho corrigido (a PR #53 **foi mesclada**; a
  frase "PR própria ainda não aberta" era histórico apresentado como vigente) + fila
  I-016F; item D1 marcado como concluído pela D2 com evidência.
- `docs/contexto/HANDOFF.md` — seção I-016F no topo (base, mudanças, validações,
  pendências, próxima ação segura).
- `docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md` — nota datada corrigindo a afirmação
  de que o `env.sh` sobrescreve `HOME`/`USERPROFILE`: o `env.sh` commitado **não**
  redireciona HOME/USERPROFILE (comentário normativo no próprio arquivo; Chrome 158
  trava com perfil redirecionado). A regra de nunca fazer `source env.sh` em shell
  interativo permanece válida pelos demais exports.

Não promovidos a versionado (por política): dumps binários, logs volumosos, perfis de
navegador, artefatos temporários, credenciais, caminhos pessoais. Evidências citadas de
`.workspace/` declaradas locais em todos os pontos. Nenhum documento sobre Reanimate
alterado; nenhum PRD atualizado indiscriminadamente.

## 11. Parecer final

**GO COM RESSALVAS** para o fechamento técnico das homologações I-015/I-016.

Justificativa objetiva:

- O caminho operacional ponta a ponta (briefing → planejamento → mídias → Studio →
  pré-voo → fila → HyperFrames → entrega → validação) foi **comprovado com render real**
  em sessão desktop interativa, sandbox ativo, check do motor ok e VIDEO CLEAN
  reverificado de forma independente (0 faixas de áudio, hashes conferidos).
- Os impedimentos de ambiente da I-015 (bash) e os P3 (D2/D3/D4) estão corrigidos e
  integrados na `main` (PR #53, CI verde); D1 foi reavaliado e retificado (#54/#55).
- O patch temporário foi auditado com testes controlados: redundante, não promovido,
  preservado, com regressão do invariante real.
- As ressalvas são as dos riscos R1–R7: contexto não interativo **não homologado**
  (mecanismo da falha ainda hipótese), validação limitada a uma estação/composição,
  governança da `main` sem required checks, evidências locais não portáteis, D5 e vetor
  junction abertos, e **aprovação comercial inexistente** — homologação técnica não é
  liberação comercial.

## 12. Continuidade (handoff)

- **Próximo agente:** ler `docs/contexto/HANDOFF.md` §I-016F, este relatório e o runbook
  Windows. Para operar produção: seguir o runbook em sessão interativa; para nova
  investigação de Chrome: preservar evidências e instrumentar contexto antes de repetir
  tentativas.
- **Estado preservado:** worktree i015 intacta (patch `env.sh` sem commit); 6 dumps
  Crashpad, logs `i016d1/`/`i016d2/` e evidências `i015/`/`i016f/` em `.workspace/` da
  estação; checkout principal não tocado; branch remota da I-015 preservada.
- **O que viaja por Git:** este relatório, o runbook, o teste de regressão e as notas
  aditivas nos documentos de contexto/governança. **O que não viaja:** toda a evidência
  bruta e a entrega demo (`.workspace/`).
- Registro de execução da missão (fases A–J, testes, Git, limpeza) em
  `<RAIZ>/.workspace/logs/i016f/RELATORIO-FECHAMENTO-I-015-I-016.md` (local).
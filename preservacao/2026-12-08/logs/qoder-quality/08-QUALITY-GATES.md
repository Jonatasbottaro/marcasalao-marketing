# 08 — Quality gates do projeto (aplicação proporcional)

Etapa M. A missão pede aplicação **proporcional** à tarefa auditada e proíbe executar a matriz
pesada inteira em todas as rodadas. O objeto desta rodada é o **mecanismo de continuidade e
automação** da QODER-03, mais a coerência documental e de base da branch da R4.2. Gates de
produto audiovisual foram tratados como não aplicáveis ou não validados, e isso está declarado
abaixo — não omitido.

Legenda de veredito: `ATENDIDO`, `ATENDIDO COM RESSALVA`, `NÃO VALIDADO`, `NÃO APLICÁVEL`.

## QG01 — Arquitetura

| Item | Situação |
| --- | --- |
| Separação de responsabilidades | Supervisor e executor com competências disjuntas, formalizadas em `03-CONTRATO-SUPERVISOR-EXECUTOR.md` |
| Modularidade | Um único módulo de continuidade (`qf.py`, 63 667 bytes) com subcomandos; contratos separados por documento |
| Reutilização | Suíte sintética e regressão reutilizam o mesmo módulo; `ci_studio_preset_negative_proof.py` reutiliza helpers de `ci_studio_presets_proof` |
| Ausência de duplicação indevida | Verificado: nenhum job substituto criado; nenhum segundo domínio de trava |
| Compatibilidade com contratos | Contrato de sete campos preservado; trava continua `RUN.lock` com `RUN.lock.guard` |

**Veredito: ATENDIDO COM RESSALVA.** Ressalvas: dois candidatos de hardening identificados e
não aplicados (Q04-F05, Q04-F06) e schemas de estado/backlog/bloqueios/atestação existem apenas
no código, sem documento de schema (`14-INVENTARIO-PORTABILIDADE.md`).

## QG02 — Multi-tenant

| Item | Situação |
| --- | --- |
| Isolamento | Não reexecutado nesta rodada |
| Identificação de tenant | Não reexecutado |
| Presets | Leitura estática: a execução agendada toca `platform/src/preset-media-verify.ts` e seu teste |
| Configuração por marca | Comparada entre refs: três blobs distintos de `tenants/marca-salao/guardrails.json` |
| Ausência de cruzamento indevido | Não reexecutado |

**Veredito: NÃO VALIDADO.** Apenas leitura estática de guardrails. `test_tenant_contracts` e
`tenant_validator --all` existem, mas **não foram executados nesta missão**; nenhum resultado
deles é afirmação deste relatório. Divergência registrada em Q04-F07.

## QG03 — Video Studio

**Veredito: NÃO VALIDADO.** Nenhuma rota HTTP, fila, biblioteca de mídia ou exportação foi
exercitada por esta sessão. A única observação é que a execução agendada em andamento modificou
`platform/src/preset-media-verify.ts` e `platform/tests/preset-media-verify.test.ts` na worktree
`r42` — o conteúdo dessas mudanças não foi revisado por esta sessão e não é avaliado aqui.

## QG04 — Contratos

| Item | Situação |
| --- | --- |
| JSON Schema | Não existe arquivo de schema; contratos são implícitos em `qf.py` |
| Validadores | `state-read`, `backlog-validate`, `domain-check`, `gate-check` |
| Compatibilidade Python e TypeScript | Não avaliada nesta rodada |
| Campos obrigatórios | Exercitados pela suíte sintética e pela regressão |
| Campos inválidos / entradas inesperadas | Exercitados: a regressão usa cópia enfraquecida do módulo e espera 8 falhas específicas |
| Rejeição de caminhos indevidos | Coberto pela regra de `<RAIZ>`; nenhuma escrita fora da raiz foi observada |

**Veredito: ATENDIDO COM RESSALVA.** Evidência: `06-RELATORIO-TESTES-REGRESSAO.md` — sintético
18/18 (17 REAL, 1 SIM), regressão 18/18 (16 REAL, 2 SIM), prova vermelho-verde com
`redGreenOk: true`. Ressalvas: ausência de JSON Schema formal e de avaliação de compatibilidade
entre Python e TypeScript.

## QG05 — Segurança

| Item | Situação |
| --- | --- |
| Credenciais | Varredura de padrões (`gho_`, `ghp_`, `Bearer`, `api_key`, `sk-`) em `qoder-quality/` e `qoder-foundation/`: nenhum arquivo |
| Permissões | Job em Auto Approval, sem Full Access; nenhuma permissão ampliada |
| Validação de parâmetros | Posse por par (`sessionId`, `runId`); `state-write` verifica propriedade |
| Isolamento de arquivos | Todas as escritas desta sessão sob `<RAIZ>/.workspace/` |
| Traversal / symlinks / junctions | Não auditados no código do produto (fora do escopo desta rodada) |

**Veredito: ATENDIDO NO ESCOPO DA MISSÃO.** Nota explícita: o `integrityHash` da atestação é
detecção de corrupção, **não** assinatura digital; isso está declarado no contrato e no prompt
revisado.

## QG06 — Pipeline audiovisual

**Veredito: NÃO APLICÁVEL.** Nenhum render, nenhum manifesto, nenhuma invocação de FFmpeg,
nenhuma composição HyperFrames nesta missão. Preservação de renderer e integridade de pacotes
não foram exercitadas.

## QG07 — VIDEO CLEAN

| Item | Situação |
| --- | --- |
| Ausência de áudio nos fluxos proibidos | Nada foi produzido; nenhum áudio gerado |
| Narração separada | Nenhuma narração gerada |
| Legenda narrativa queimada | Nenhuma |
| SRT | Nenhum SRT produzido por esta missão |
| Títulos e CTA gráficos | Não aplicável |
| Exceções históricas | Respeitadas: nenhum post, campanha ou entrega foi alterada |

**Veredito: ATENDIDO, COM RESSALVA DOCUMENTAL.** A divergência entre `AGENTS.md` (exige `.srt`),
o gate QG07 da missão (ausência de SRT por padrão) e `guardrails.json` (`requireSrt: false`) está
registrada em Q04-F07 e **não** foi resolvida por esta sessão. Nenhum render real foi executado.

## QG08 — Testes

| Item | Situação |
| --- | --- |
| Testes unitários e de contrato | Suíte sintética 18/18 |
| Testes de integração | Regressão QODER-04 18/18, com alvo `qf.py` sha256 `6f06639a…` |
| Testes negativos | 8 casos da regressão falham de propósito na cópia enfraquecida |
| Testes de regressão | Prova vermelho-verde: 10 passam, 8 falham, `redGreenOk: true` |
| Testes E2E permitidos | Nenhum executado |
| Skips relevantes | Runner não registra motivos (Q04-F04) |
| Falsos positivos | Não detectados; a prova vermelho-verde reduz o risco de teste que passa sempre |

**Veredito: ATENDIDO COM RESSALVA.** Ressalvas: Q04-F03 (gate local `--full-tests` não exige
render), Q04-F04 (motivos de pulo ausentes), Q04-F11 (na branch r42, 6 das 16 provas não
aparecem em nenhum workflow; no checkout principal, as 9 provas existentes estão todas no
workflow `local-render-validation.yml`).

## QG09 — Git

| Item | Situação |
| --- | --- |
| Alterações externas ao escopo | Nenhuma: nenhum commit, push, PR, merge, rebase ou deploy |
| Integridade da branch | `main` local intocada; `origin/main` e `r42` inalteradas por esta sessão |
| Preservação de trabalho anterior | 8 entradas sujas da `main` preservadas; worktrees existentes preservadas; blocker anterior preservado com histórico |
| Segredos e artefatos indevidos | Nenhum segredo; nenhum artefato versionado |

**Veredito: ATENDIDO.** Observação: a worktree `.workspace/worktrees/r42` está modificada, mas
pela execução **agendada** (`2c454311-…`), não por esta sessão supervisora.

## QG10 — Documentação

| Item | Situação |
| --- | --- |
| Correspondência código × documentação | Auditado: Q04-F01 (faixas e nome de teste citados no doc de CI) e Q04-F02 (nome de teste na `main` local) |
| Estado real do projeto | Q04-F10 (checkout 252 atrás; base de auditoria precisa ser declarada) |
| Critérios de aceite | Definidos por finding em `09-FINDINGS.json` |
| Limitações | Declaradas em cada documento desta pasta e no handoff |
| Handoffs | `15-HANDOFF.md` |
| Governança | Nenhum documento versionado foi alterado; `AGENTS.md` intacto |

**Veredito: ATENDIDO COM RESSALVA.** Ressalvas: Q04-F01, Q04-F02, Q04-F08 (base errada na
auditoria de backlog, corrigida) e a lacuna de portabilidade do mecanismo (`14`).

## Não executado nesta rodada

- Suíte oficial `python tools/run_tests.py` em qualquer faixa.
- `npm test` da platform.
- `release_check.py`, `tenant_validator.py`, `workspace_doctor.py`, `release_audit.py`.
- Qualquer render real, FFmpeg, HyperFrames ou E2E.
- Auditoria de traversal, symlink e junction no código do produto.

Nenhum resultado dessas execuções é afirmado neste relatório. A missão proíbe render real
dependente do titular e consumo de API paga, e pede aplicação proporcional dos gates.

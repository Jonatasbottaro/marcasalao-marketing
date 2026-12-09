# 14 — Inventário de portabilidade

Etapa W. Este inventário responde a uma pergunta: **o que outra estação precisaria para
operar a QODER-03 e, futuramente, a QODER-04?** Nenhum arquivo foi versionado, commitado ou
enviado: a missão proíbe commit e push.

## 1. Princípio

Pelo `AGENTS.md`: `.workspace/` é local por desenho, ignorada pelo Git e **não sincroniza**.
Arquivo necessário em outro computador não pode viver só em `.workspace/`. O alinhamento entre
estações é por Git.

## 2. Assimetria medida

| Camada | Onde vive | Sobrevive à troca de estação? |
| --- | --- | --- |
| Prompt recorrente da QODER-03 | no próprio job (`revision: 2`) | **sim** |
| Configuração do job (intervalo, expiração, permissões) | no job | **sim** |
| Módulo de continuidade `qf.py` | `.workspace/logs/qoder-foundation/continuity/qf.py` | **não** |
| Estado (`CURRENT-STATE.json`, `BACKLOG.json`, `BLOCKERS.json`, `RUN-HISTORY.jsonl`) | `.workspace/logs/qoder-foundation/state/` | **não** |
| Trava `RUN.lock` | `.workspace/tmp/qoder02/` | **não** (e não deve) |
| Testes sintéticos e de regressão | `.workspace/logs/qoder-foundation/continuity/` | **não** |
| Contratos e relatórios da missão | `.workspace/logs/qoder-foundation/` e `.workspace/logs/qoder-quality/` | **não** |

Consequência: **em outra estação, o job continuaria existindo e disparando, mas o primeiro
comando `python qf.py …` falharia por arquivo ausente.** O prompt está no job; o mecanismo não.

## 3. Candidatos a versionar

| Artefato | Caminho atual | Caminho versionado proposto | Observação |
| --- | --- | --- | --- |
| Módulo de continuidade | `.workspace/logs/qoder-foundation/continuity/qf.py` (63 667 bytes) | `tools/qoder_continuity.py` | é o núcleo; exige teste de contrato no CI |
| Suíte sintética | `continuity/synthetic_tests.py` (36 354 bytes) | `tools/tests/test_qoder_continuity.py` | hoje roda fora do CI |
| Regressão QODER-04 | `continuity/regression_qoder04.py` (25 056 bytes) | `tools/tests/test_qoder_continuity_regression.py` | hoje roda fora do CI |
| Construtor de backlog | `continuity/build_backlog.py` (38 549 bytes) | `tools/qoder_backlog_build.py` | hoje fora do CI |
| Contrato de continuidade | `04-CONTRATO-CONTINUIDADE.md` | `docs/planejamento/QODER-03-DRIVER.md` | documento canônico |
| Contrato de concorrência | `05-CONTRATO-CONCORRENCIA.md` | `docs/planejamento/QODER-03-DRIVER.md` (seção) | mesma fonte |
| Prompt revisado da QODER-03 | `qoder-quality/11-PROMPT-QODER03-REVISTO.txt` | `docs/planejamento/QODER-03-PROMPT.md` | o texto no job é a fonte; o versionado é cópia de referência |
| Prompt da QODER-04 | `qoder-quality/13-PROMPT-RECORRENTE-QODER04.md` | `docs/planejamento/QODER-04-QUALITY.md` | não ativado |
| Schemas (estado, backlog, bloqueios, atestação) | implícitos em `qf.py` | `docs/planejamento/QODER-SCHEMAS.md` | hoje só no código |
| Runbook de atestação | `qoder-quality/03-CONTRATO-SUPERVISOR-EXECUTOR.md` | `docs/governanca/RUNBOOK-ATESTACAO.md` | Q04-F09 pede runbook |
| Contrato de findings | `qoder-quality/09-FINDINGS.json` + `13-PROMPT…` | `docs/planejamento/QODER-04-FINDINGS.md` | define campos e estados |

Nenhum desses caminhos foi criado. Todos são propostas.

## 4. O que **não** deve ser versionado

| Item | Motivo |
| --- | --- |
| `CONTROL-PLANE-ATTESTATION.json` e `.revoked.json` | validade de 24 h e identidade do supervisor; é estado de sessão |
| `RUN.lock`, `RUN.lock.guard`, `RUN.lock.orphan-*` | trava e evidência local |
| `CURRENT-STATE.json`, `BACKLOG.json`, `BLOCKERS.json`, `RUN-HISTORY.jsonl` | estado de estação e de sessão; contém `sessionId`, `runId`, `host` |
| Transcrições de sessão e `.qoder/` | dados do aplicativo, fora do repositório |
| Credenciais, tokens, `.env` | nunca |
| Caminhos absolutos de máquina em documento | usar `<RAIZ>` |

## 5. Condições para versionar (quando o titular autorizar)

1. Autorização explícita para alterar a árvore versionada.
2. Teste de contrato novo para `qf.py` dentro do runner oficial, ou justificativa para manter
   as suítes fora do CI (hoje as suítes sintética e de regressão da continuidade rodam fora do
   CI; e na branch r42 há 6 provas sem destino em workflow, ver Q04-F11).
3. `python tools/run_tests.py --fast` verde na mesma árvore.
4. Atualização da fonte canônica em `docs/governanca/MAPA-DOCUMENTAL.md`.
5. Nenhum caminho de máquina, nenhuma credencial e nenhum `sessionId` no conteúdo versionado.
6. Branch técnica isolada e PR — a missão proíbe abrir PR, então isto fica para depois.

## 6. Riscos se nada for versionado

- Troca de estação quebra a automação no primeiro comando.
- Auditoria futura não terá acesso ao mecanismo que está auditando.
- Os testes que provam o incidente (sintético e regressão) existem só nesta estação.
- Um segundo agente, em outra estação, poderia recriar um mecanismo incompatível por falta de
  referência — exatamente o que a missão proíbe ("não recrie indiscriminadamente a
  infraestrutura").

## 7. Estado

| Item | Estado |
| --- | --- |
| Arquivos versionados nesta missão | nenhum |
| Commits | nenhum |
| Push | nenhum |
| PR | nenhum |
| Propostas de caminho | 11, todas não aplicadas |

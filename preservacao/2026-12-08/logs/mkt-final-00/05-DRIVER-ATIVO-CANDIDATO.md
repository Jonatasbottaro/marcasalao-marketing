# 05 — Driver ativo versus driver candidato (Etapa I)

Missão: MKT-FINAL-00. Data da medição: 2026-12-08. Estação: `ESCRITORIO`.
Raiz usada: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (`git rev-parse --show-toplevel`).
HEAD do checkout principal no momento: `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` (branch `main`, árvore suja preservada).

Rótulos: **[medido]** = executado nesta missão; **[lido]** = lido do arquivo; **[declarado]** = affirmation de artefato anterior; **[deduzido]**; **[não comprovado]**.

## 1. Método

1. Recálculo de tamanho e `sha256` dos três módulos. **[medido]**
2. Contagem de subcomandos por `add_parser("...")` — não por busca textual livre. **[medido]**
3. Contagem de marcadores F22 (disciplina de raiz) e F24 (schema de histórico) por token. **[medido]**
4. Execução das três suítes existentes contra os três módulos, em fixtures temporárias dentro de `<RAIZ>/.workspace/tmp/mkt-final-00/`, para não sobrescrever evidências anteriores. **[medido]**
5. Leitura do código de resolução do plano de controle e de `CP_REQUIRED`. **[lido]**

## 2. As três variantes existentes

Não existem duas implementações: existem **três**.

| Variante | Caminho | Bytes | sha256 | Subcomandos | Plano de controle | F22 | F24 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ativo | `.workspace/logs/qoder-foundation/continuity/qf.py` | 63.667 | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` | 20 | não (0 ocorrências no código) | 0 | 7 |
| Candidato (qoder05) | `.workspace/tmp/qoder05/cand/qf.py` | 74.667 | `29db5650de3397b0378648480f54cb0c785040058f2691cae2254e5f0040edc2` | 20 | sim | 12 | 7 |
| Staging | `.workspace/logs/qoder-context/staging/tools/qoder_continuity.py` | 93.078 | `86042acc84229bb7cfe9ceb799d5c3c2fce9566342b274f2b1866ae9c2abcfa7` | 23 | sim | 18 | 47 |

Detalhe dos marcadores **[medido]**:

- F22 (tokens `discover_root`, `inside_any`, `root_file_exists`, `root-audit`, `root_audit`): ativo 0; candidato `discover_root` 2, `inside_any` 3, `root_file_exists` 7; staging `discover_root` 2, `inside_any` 3, `root_file_exists` 8, `root-audit` 2, `root_audit` 3.
- F24 (tokens `schemaVersion`, `eventId`, `eventType`, `startedUtc`, `history-verify`, `history_verify`, `closure-status`, `closure_status`): ativo `schemaVersion` 5, `startedUtc` 2; candidato idem; staging `schemaVersion` 14, `eventId` 20, `eventType` 5, `startedUtc` 2, `history-verify` 1, `history_verify` 2, `closure-status` 1, `closure_status` 2.

Subcomandos exclusivos do staging **[medido]**: `closure-status`, `history-verify`, `root-audit`. Nenhum subcomando do ativo falta no staging.

Suíte associada: `.workspace/logs/qoder-context/staging/tools/tests/test_qoder_continuity.py`, 66.233 B, sha256 prefixo `efb6a4fb6a73225c` **[medido]**.

## 3. Achados materiais desta etapa

### MKT00-D01 — a evidência "42/42" pertence ao staging, não ao candidato

`q06-GREEN.json` registra `alvoSha256 = 86042acc…` (staging) e `linhaDeBase` = driver ativo; `q06-RED.json` registra `alvoSha256 = 29db5650…` (candidato) com 23 casos e 19 falhas. **[lido]**

O relatório anterior pareia "driver candidato" com "42 testes aprovados". Esse pareamento está errado: os 42/42 são do artefato de staging, e o artefato chamado candidato **não** passa a suíte de 42 casos — medido agora: 20 falhas em 42. **[medido]**

### MKT00-D02 — 42/42 exige `QODER_CTX_BASE`; sem ele há um caso omitido reportado como aprovação

Sem `QODER_CTX_BASE`, a suíte roda 42 testes com 1 omitido (`TestEquivalenciaESemPublicacao.test_ctx19_equivalencia`, motivo `linha de base ausente`) e imprime `[PASS] CTX-19 … (NAO_COMPROVADO)`. Com `QODER_CTX_BASE` apontando para o driver ativo, os 42 executam sem omissão. **[medido]**

Ou seja: a equivalência entre mecanismo antigo e candidato portável **não** é exercitada por padrão, e o caso omitido aparece no relatório como `[PASS]`.

### MKT00-D03 — a suíte de 42 casos sempre devolve código de saída 0

Não há `sys.exit` no arquivo. Medido: 26 falhas e código de saída 0. **[medido]**

Consequência: essa suíte não pode ser usada como gate de CI por código de saída. Qualquer uso futuro exige corrigir o runner ou ler o manifesto.

### MKT00-D04 — o staging introduz uma pré-condição obrigatória que o ativo não tem

`CP_REQUIRED` **[lido]**:

```
"attest-write": ("old_automation_id", "new_automation_id"),
"attest-verify": ("old_automation_id",),
"domain-check":  ("old_automation_id",),
"gate-check":    ("old_automation_id",),
```

Resolução do plano **[lido]**: flag `--control-plane` > `$QODER_CONTROL_PLANE` > `<root>/control-plane.json`.

Sem plano, `domain-check` no staging devolve `{"result":"REFUSED","reason":"plano-de-controle-incompleto","problems":["identificador-nao-resolvido: old_automation_id"]}`; o driver ativo, no mesmo sandbox, devolve `BLOCKED` com `blockingCount: 1`. Com o plano presente, as saídas dos dois são **idênticas** (mesmos sinais, mesmo `blockingCount`). **[medido]**

Impacto nas suítes homologadas **[medido]**:

| Driver | 18 sintética sem plano | 18 sintética com plano | 18 regressão sem plano | 18 regressão com plano |
| --- | --- | --- | --- | --- |
| Ativo | 18/18 | 18/18 | 18/18 | 18/18 |
| Candidato | 17/18 | 18/18 | 4/18 | 18/18 |
| Staging | 17/18 | 18/18 | 4/18 | 18/18 |

O driver ativo não tem código de plano de controle (0 ocorrências), portanto a pré-condição não existe para ele. **[medido]**

### MKT00-D05 — as evidências `g3` do candidato foram produzidas sob pré-condição não declarada

`g3-candidato-synthetic.txt` e `g3-candidato-regression.txt` registram 18/18. O `synthetic-results.json` do próprio candidato (07/12 18:19) registra T15 com `domainJobDisabled: "CLEAR"` e `blockingCount: 0`, resultado só alcançável com o plano resolvido. Em fixture limpa, sem plano, o mesmo caso falha com `REFUSED`. **[medido]**

Conclusão: os 18/18 do candidato são condicionais a um plano de controle que o artefato de evidência não menciona.

### MKT00-D06 — CTX-19 compara 4 comandos e reporta 5

`MATRIX = ["lock-status", "breaker-status", "state-read", "history-read"]` e `comandosComparados = len(MATRIX) + 1`. O `lock-acquire` é executado nos dois módulos, mas não entra em `diffs`; a asserção `assertEqual(divergencias, {})` cobre 4 comandos. **[lido]**

Cobertura real da equivalência: 4 dos 20 subcomandos do ativo e 4 dos 23 do staging.

### MKT00-D07 — o driver ativo não confina junção que escapa da raiz

Na execução contra o ativo, `TestRaizEConfinamento.test_ctx14_junction_fora_da_raiz` é omitido com o motivo `confinamento nominal: junção não foi recusada (achado, não sucesso)`. **[medido]**

A própria suíte classifica isso como achado, não como aprovação. É a lacuna F22 do ativo, agora medida por comportamento e não apenas por contagem de marcadores.

### MKT00-D08 — o candidato real à migração é o staging

O staging é o único artefato que satisfaz o contrato novo (42/42 com linha de base) e, com o plano de controle suprido, também o contrato homologado (18/18 + 18/18). **[medido]**

O artefato `.workspace/tmp/qoder05/cand/qf.py` falha o contrato novo (20 falhas) e não é intercambiável com o staging: falta-lhe o schema de histórico (F24 com 7 marcadores, sem `eventId`/`eventType`) e os três subcomandos novos.

### MKT00-D09 — `q06-GREEN-1.json` tem erro registrado

O arquivo rotulado GREEN-1 registra `total: 41`, `falhas: 0`, `erros: 1`, `omitidos: 0`. **[lido]** Um artefato com erro não deve ser lido como aprovação limpa; o GREEN final (42 casos, 0 erros) é o único inequívoco, e foi reproduzido nesta missão.

## 4. Auditoria exigida pela Etapa I

| Item | Situação | Base |
| --- | --- | --- |
| Caminho e hash do driver ativo | verificado | [medido] |
| Caminho e hash do driver candidato | verificado; há dois candidatos possíveis, o do qoder05 e o de staging | [medido] |
| Versão / contratos | os módulos não expõem versão própria; contratos são os subcomandos e `CP_REQUIRED` | [lido] |
| Testes associados | 42 casos (staging), 18 sintética e 18 regressão (foundation) | [medido] |
| Dependências | staging importa apenas stdlib; a suíte assere ausência de `subprocess`, `requests` e `urllib` no driver | [medido] |
| Estado operacional | QODER-03 pausada nesta missão; atestação `att-3c9179cc…` vigente até 2026-12-08T21:11:58Z | [medido] / [lido] |
| Schema de histórico (F24) | presente só no staging | [medido] |
| Disciplina de raiz (F22) | presente no candidato e no staging; ausente no ativo | [medido] |
| Rejeição de caminho | ativa no staging para `--root`; o próprio código declara que não confina `--root` fora do projeto porque as fixtures vivem ao lado do checkout | [lido] |
| Equivalência antigo × portável | parcial: 4 comandos, e só com `QODER_CTX_BASE` | [medido] |
| Breaker, checkpoint, posse, atestação, revogação, backlog | exercitados pelas suítes de 18 casos contra o staging com plano; **não** foram auditados linha a linha nesta etapa | [medido] quanto à aprovação; [não comprovado] quanto à semântica interna |
| Portabilidade entre estações reais | não comprovada: as fixtures são sintéticas e de uma única estação | [declarado] pela própria `declaracao` do manifesto |

## 5. Consequências para as etapas seguintes

1. **Etapa K** — o que deve ser versionado é o artefato de staging mais a suíte, e não o `cand/qf.py`. O plano de controle é fato de estação: versiona-se o **contrato** (schema, `CP_REQUIRED`, ordem de resolução), nunca os UUIDs.
2. **Etapa L** — o gate de testes precisa de duas correções antes de valer: código de saída não nulo em falha e execução de CTX-19 com linha de base explícita.
3. **Etapa M** — a migração do driver ativo exige provisionar o plano de controle da estação; sem isso, `domain-check`, `gate-check` e as atestações passam a devolver `REFUSED` onde antes devolviam `BLOCKED`/`CLEAR`. Isso é mudança de contrato, não equivalência.
4. **Etapa N** — os achados D01, D02, D03, D04, D05, D06 e D07 devem entrar na reconciliação dos findings.

## 6. Reprodução

```bash
cd <RAIZ>
export TEMP="$PWD/.workspace/tmp/mkt-final-00" TMP="$PWD/.workspace/tmp/mkt-final-00" TMPDIR="$PWD/.workspace/tmp/mkt-final-00"

# 42 casos contra o staging, com linha de base (reproduz o GREEN)
QODER_CTX_ALVO="$PWD/.workspace/logs/qoder-context/staging/tools/qoder_continuity.py" \
QODER_CTX_BASE="$PWD/.workspace/logs/qoder-foundation/continuity/qf.py" \
QODER_CTX_REPORT="$PWD/.workspace/logs/mkt-final-00/evidencia-suite-staging-com-base.json" \
python .workspace/logs/qoder-context/staging/tools/tests/test_qoder_continuity.py

# 18 sintética + 18 regressão contra o staging, com plano de controle
D=.workspace/tmp/mkt-final-00/homolog-staging
cp .workspace/logs/qoder-context/staging/tools/qoder_continuity.py "$D/qf.py"
cp .workspace/logs/qoder-foundation/continuity/synthetic_tests.py "$D/"
cp .workspace/logs/qoder-foundation/continuity/regression_qoder04.py "$D/"
QODER_CONTROL_PLANE="$PWD/.workspace/logs/qoder-context/staging/control-plane.example.json" \
python "$D/synthetic_tests.py"
QODER_CONTROL_PLANE="$PWD/.workspace/logs/qoder-context/staging/control-plane.example.json" \
python "$D/regression_qoder04.py"
```

Ambiente: Python 3.15.2, Windows, host `ESCRITORIO`, `TEMP`/`TMP`/`TMPDIR` redirecionados para dentro de `<RAIZ>`.

# K.10 — Consolidação, contratos declarativos e versionamento local

Missão MKT-FINAL-00B · tarefa T-011 · 08/12/2026
Branch real confirmada: `integration/qoder-continuity` (base `6568f5f`, ponta da PR #57 mesclada).
Worktree de trabalho: `<RAIZ>/.workspace/worktrees/f00c`.

Marcas: **[medido]** = executado nesta estação com saída lida; **[lido]** = texto do arquivo;
**[declarado]** = asserção de documento anterior; **[deduzido]** = conclusão minha.

## 1. Instrução e critérios (literais do prompt)

> Consolidar na branch integration/qoder-continuity (confirmar o nome real, nao criar duplicata):
> tools/qoder_continuity.py, tools/tests/test_qoder_continuity.py, testes de Q06-F01, testes do
> runner, schemas, documentacao operacional, contrato de continuidade, runbook, documentacao de
> migracao e rollback. Layout oficial do projeto. Separar rigorosamente versionavel [...] de nao
> versionavel [...]. O mecanismo deve ser inicializavel em clone limpo sem herdar propriedades de
> outra estacao.

| critério | estado | evidência |
| --- | --- | --- |
| "Lista de arquivos versionaveis e nao versionaveis aprovada por inspecao" | **cumprido** | `docs/continuidade/INVENTARIO-VERSIONAVEL.md` §2–§3 + varredura §4 reexecutada **[medido]** |
| "nenhum item proibido na arvore versionavel" | **cumprido** | suíte `test_qoder_continuity_clone_limpo.py` C-l02/C-l03 **[medido: 14/14 OK]**; a varredura acusou 2 literais **neste próprio** inventário e eles foram reescritos |
| "mecanismo inicializavel em clone limpo (provado por fixture)" | **cumprido** | fixture de clone sob `TMPBASE` com `git init` **simulado por diretório** (sem executável `git`): C-l04/C-l05 raiz própria, C-l09/C-l10 recusa auditável, C-l11/C-l12 plano local destrói a recusa, C-l14 runner + relatório conforme o schema **do clone** |
| "branch real confirmada sem duplicata" | **cumprido** | `git branch --list 'integration/*'` → 3 ramos, `integration/qoder-continuity` único com esse nome; os outros pertencem a outras tarefas **[medido na sessão anterior]** |
| "Layout oficial do projeto" | **cumprido** | `docs/continuidade/` (família) + `docs/operacao/QODER-RUNBOOK.md` + `schemas/` na raiz + `tools/tests/` — precedentes `docs/migracao-hyperframes/` e `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md` **[lido]** |

## 2. Entregas desta etapa

### 2.1 Contratos declarativos (9 schemas)

Gerados a partir de documentos **realmente emitidos** pelo candidato (bancada
`.workspace/tmp/mkt-final-00/k10-emit.py`, fora do Git), não de memória do código:
`state`, `backlog`, `blockers`, `attestation`, `attestation-revocation`, `history`,
`control-plane`, `runlock`, `runner-report`.

`tools/tests/test_continuity_schemas.py` (14 casos) confere conformidade **e** não-vacuidade do
validador, com um sub-validador embutido do subset draft-07 — sem `jsonschema`, que não existe na
estação **[medido: ModuleNotFoundError]**.

Defeito real encontrado no processo: o driver calcula `validUntilUtc` com `"%Y-%m-%dT%H:%M:%SZ"`
(:815/:819) enquanto `utcnow()` (:180) emite milissegundos. Uma schema única recusava documento
legítimo do próprio driver. Correção: dois padrões (`UTC_MS` estrito para carimbos do driver,
`UTC_PATTERN` com fração opcional). **[medido: falha `s09` → verde após a divisão]**

### 2.2 Documentação consolidada (layout oficial)

| arquivo | papel |
| --- | --- |
| `docs/continuidade/README.md` | índice da família |
| `docs/continuidade/CONTRATO-CONTINUIDADE.md` | contrato técnico §0–§16, com âncoras por linha |
| `docs/continuidade/INVENTARIO-VERSIONAVEL.md` | versionável × estado de estação, varredura e exceções |
| `docs/continuidade/MIGRACAO-E-ROLLBACK.md` | M0–M6, compatibilidade de formato, rollback por cenário |
| `docs/operacao/QODER-RUNBOOK.md` | P1–P15 de operação multiestação |

Registro nos índices: linha em `docs/README.md` §3 e adendo §16 em
`docs/governanca/MAPA-DOCUMENTAL.md`.

Correções aplicadas sobre o runbook de staging (que era candidato não commitado):

- removidas as duas afirmações de estado já superadas ("`docs/operacao/` não existe no HEAD" e
  "não commitado") — **`docs/operacao/` existe** em `6568f5f` **[medido]**;
- bloco de renovação de atestação reescrito para a interface real do candidato
  (`attest-write --supervisor-session-id/--workspace-id/--evidence-ref/--old-automation-revision`;
  IDs de automação **omitidos** = resolvidos pelo plano de controle). As flags
  `--old-automation-id/--new-automation-id` do staging existem, mas com default resolvido pelo
  plano, não como par obrigatório **[lido: `:2069-2088`, `:2064-2065]`**;
- referências pendentes a "doc 05 / 06 / 10 / 15" (que moram só em `.workspace/logs/`) substituídas
  pelos documentos versionados desta pasta;
- todas as chamadas reordenadas para `--root X <cmd> --raiz Y` (**ver §4.2 abaixo**).

### 2.3 Suíte de clone limpo

`tools/tests/test_qoder_continuity_clone_limpo.py` — 14 casos, quatro grupos:
manifesto/identidade, raiz, plano de controle, runner. Cada recusa tem par de não-vacuidade
(C-l03 planta e vê; C-l11/C-l12 destroem a recusa com plano local; C-l07 mostra que a descoberta
**sobe**, logo `--raiz` precisa ser pinado em worktree).

## 3. Banda consolidada da família (runner oficial, modo `regressao`)

**[medido 08/12, relatórios em `.workspace/tmp/mkt-final-00/k10-runner/`]**

| suíte | total | passed | failed | errors | skipped | exit | veredito |
| --- | --- | --- | --- | --- | --- | --- | --- |
| test_qoder_continuity | 42 | 41 | 0 | 0 | 1 | 2 | INCOMPLETO |
| …_confinamento | 18 | 16 | 0 | 0 | 2 | 2 | INCOMPLETO |
| …_worktree | 11 | 10 | 0 | 0 | 1 | 2 | INCOMPLETO |
| …_plano_de_controle | 30 | 30 | 0 | 0 | 0 | 0 | APROVADO |
| …_contabilidade | 14 | 14 | 0 | 0 | 0 | 0 | APROVADO |
| …_q06f01 | 18 | 18 | 0 | 0 | 0 | 0 | APROVADO |
| …_higiene | 7 | 7 | 0 | 0 | 0 | 0 | APROVADO |
| …_clone_limpo | 14 | 14 | 0 | 0 | 0 | 0 | APROVADO |
| test_continuity_schemas | 14 | 14 | 0 | 0 | 0 | 0 | APROVADO |
| test_continuity_runner | 10 | 10 | 0 | 0 | 0 | 0 | APROVADO |
| test_continuity_runner_modos | 11 | 11 | 0 | 0 | 0 | 0 | APROVADO |
| **total** | **189** | **184** | **0** | **0** | **4** | — | 8/11 APROVADO |

Os 4 skips são `requiredSkipped` (`optionalSkipped = 0`), todos de estação, com motivo explícito no
relatório:

- 3 × symlink — `OSError: [WinError 1314] O cliente não tem o privilégio necessário`
  (`k6_03`, `k6_04`, `w09`);
- 1 × `test_ctx19_equivalencia` — "linha de base ausente" (a equivalência entre drivers precisa de
  baseline gerada por outra etapa).

Zero falha, zero erro. Os três `INCOMPLETO` são o veredito correto: o runner **não** promove suíte
com skip obrigatório a `APROVADO`. Isso é a banda de estação, não do código — ver §6.

## 4. Fatos novos medidos nesta etapa (entraram no contrato)

### 4.1 A recusa de raiz aninhada funciona na prática

Apontar `--root` para dentro da própria worktree produz, com exit 2:

```
reason: raiz-operacional-duplicada
signature: .workspace/worktrees/<x>/.workspace/
detected:  <caminho da worktree>/.workspace/tmp/...
hint: o estado do driver vive na RAIZ do projeto; uma worktree é descartável e leva o estado
      embora (QODER-05, Q05-F22)
```

`root-audit` acrescenta `suggestedRoot` e `note: "root-audit não cria nem recusa em silêncio"`.
**[medido 08/12]** — confirma que o patch P1/Q05-F22 não é só texto no cabeçalho.

### 4.2 `--raiz` **não** é flag global, e argparse também sai com 2

`--root X --raiz Y domain-check` falha com `argument cmd: invalid choice: '<caminho>'`; a ordem
válida é `--root X domain-check --raiz Y` **[medido]**. Como o argparse devolve **2** em erro de uso
— o mesmo código de recusa de negócio — distinguir por exit code é impossível; o que separa é a
stdout vazia (argparse escreve em stderr) contra o JSON `{"result": "REFUSED", ...}` **[lido:
`common(p)` `:2037-2040]`**. Registrado no contrato §14.1 e refletido em todos os exemplos do
runbook.

### 4.3 `lock-status` lido com o driver versionado contra a estação real

```
{"present": false, "path": "<RAIZ>/.workspace/tmp/qoder02\\RUN.lock"}   exit 0
```

**[medido 08/12]** — nenhuma trava viva no root do driver legado nesta estação neste instante.
`present: false` é o estado da **trava**, não do plano TaskFlow (lição de rodadas anteriores).

## 5. Dívida da K.9 liquidada aqui

A ressalva **K.9 R1** (suítes deixavam resíduo sob `TMPBASE`) foi fechada com ciclo TDD
vermelho→verde na sessão anterior: suíte de higiene 7/7, resíduo **347 → 2 diretórios de
agrupamento vazios**, paridade byte-a-byte dos 9 contadores nos relatórios R6/R7 antes e depois.
Nesta etapa a contagem de resíduo foi reconfirmada em **2** após rodar as 11 suítes **[medido]** —
a suíte de clone limpo não acrescentou resíduo, o que também prova o próprio `tearDown` dela.

## 6. Ressalvas de K.10

- **R1 — banda é de estação.** Os 4 `requiredSkipped` só zeram numa estação com privilégio de
  symlink e com a baseline de equivalência presente. Nenhuma suíte foi enfraquecida para "fechar
  verde"; o veredito `INCOMPLETO` é o contrato funcionando.
- **R2 — schemas derivadas, não especificadas.** As schemas foram extraídas de exemplares emitidos
  pelo driver. Campo que o driver nunca emite no sandbox não aparece na schema; a igualdade
  schema↔código é garantida pelas suítes, não por construção formal.
- **R3 — fixtures de clone imitam `git init` por diretório.** Suficiente para `discover_root` (que
  só vê existência de `.git`), **insuficiente** para qualquer teste que use o executável `git`. Se
  um dia o mecanismo passar a chamar `git`, C-l04/C-l05/C-l07 precisam ser reescritos.
- **R4 — `.workspace/devlogs/` está versionado** (19 arquivos, commit `8fc7cef`) apesar da regra
  `.workspace/` em `.git/info/exclude` **[medido]**. O inventário registra a exceção; a limpeza de
  worktree não pode assumir que nada ali dentro é local.
- **R5 — nada foi commitado.** Os 26 arquivos do manifesto estão como `??` na worktree. Commit
  exige autorização; a K.10 entrega a árvore pronta e inspecionada, não a integração.
- **R6 — as três provas continuam fora do workflow de CI.** Nada em `.github/` foi tocado nesta
  missão (proibição literal); a integração do runner ao CI é etapa própria.

## 7. Critério "sem duplicata" — como foi conferido

`integration/qoder-continuity` é o único ramo com esse nome; `tools/qoder_continuity.py` e
`tools/continuity_runner.py` **não existem** em `6568f5f` (`git ls-files` vazio para os dois
caminhos) **[medido]**, então a consolidação cria, não sobrepõe. O mecanismo legado `qf.py`
permanece em `.workspace/logs/` e **não** é duplicado no Git — é o predecessor não versionável
(inventário §3).

## 8. Próximo passo seguro

K.11 / T-012 — integração do runner ao fluxo oficial **sem** tocar workflow remoto: contagens de
contrato coerentes, nenhum teste pesado em suíte rápida, e a lacuna K.9 R5 (caminho de skip
opcional sem cobertura de suíte de produção). Antes disso: nada de commit sem autorização do
titular.

# K.1 — Inventário definitivo dos drivers (MKT-FINAL-00B)

Gerado em 2026-12-08, sessao `30051992-5fc6-4e1f-918b-e375f352f681`.
Todos os hashes foram recalculados nesta sessao com `sha256sum`. Nenhum hash historico foi
reutilizado. Nenhuma evidencia de uma versao foi atribuida a outra.

Rotulos: **[medido]** = comando executado nesta sessao · **[lido]** = conteudo de arquivo ·
**[declarado]** = afirmacao de terceiro · **[deduzido]** = inferencia · **[nao comprovado]**.

---

## 1. Identificacao das quatro versoes

| Versao | Papel | Caminho |
| --- | --- | --- |
| **A** | Driver ativo em producao | `.workspace/logs/qoder-foundation/continuity/qf.py` |
| **B** | Candidato anterior (QODER-05) | `.workspace/tmp/qoder05/cand/qf.py` |
| **C** | Staging da QODER-06 | `.workspace/logs/qoder-context/staging/tools/qoder_continuity.py` |
| **D** | Candidato corrigido da MKT-FINAL-00 | `.workspace/worktrees/f00c/tools/qoder_continuity.py` |

## 2. Hashes, tamanhos e linhas

[medido] `sha256sum` + `stat -c%s` + contagem de linhas, nesta sessao:

| Versao | Bytes | Linhas | SHA-256 |
| --- | --- | --- | --- |
| A | 63667 | 1433 | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |
| B | 74667 | 1654 | `29db5650de3397b0378648480f54cb0c785040058f2691cae2254e5f0040edc2` |
| C | 93078 | 2020 | `86042acc84229bb7cfe9ceb799d5c3c2fce9566342b274f2b1866ae9c2abcfa7` |
| D | 97994 | 2117 | `ef944e4b11eb061e38ccfd28e906ab2fcc9db87028d8ec47fa6d0462506cc495` |

Os prefixes historicos citados no prompt (`6f06639afd5e`, `29db5650de33`, `86042acc`) conferem com
os hashes completos recalculados [medido]. D nao tinha hash historico; e o primeiro registro.

## 3. Origem declarada e cabecalho

[medido] Primeira linha de cada arquivo:

| Versao | Docstring de abertura |
| --- | --- |
| A | `Fundação QODER-02 — mecanismos auxiliares de continuidade` |
| B | `QODER-05 — driver de continuidade portável (candidato a ` |
| C | `QODER-05 — driver de continuidade portável (candidato a ` |
| D | `QODER-05 — driver de continuidade portável (candidato a ` |

[medido] B, C e D compartilham a mesma docstring de abertura. A origem genealogica de D e C em
relacao a B **nao e comprovada por este dado**: a docstring e a mesma, mas isso nao distingue
copia de derivacao. O que e comprovado e a cadeia de tamanho: A < B < C < D.

## 4. Contratos declarados no codigo

[medido] Constantes de schema encontradas por varredura:

| Constante | A | B | C | D |
| --- | --- | --- | --- | --- |
| `SCHEMA_STATE` = `qoder-foundation/state@1` | SIM | SIM | SIM | SIM |
| `SCHEMA_BACKLOG` = `qoder-foundation/backlog@1` | SIM | SIM | SIM | SIM |
| `SCHEMA_BLOCKERS` = `qoder-foundation/blockers@1` | SIM | SIM | SIM | SIM |
| `SCHEMA_LOCK` = `qoder-foundation/runlock@2` | SIM | SIM | SIM | SIM |
| `SCHEMA_ATTESTATION` = `qoder-foundation/attestation@1` | SIM | SIM | SIM | SIM |
| `SCHEMA_REVOCATION` = `qoder-foundation/attestation-revocation@1` | SIM | SIM | SIM | SIM |
| `SCHEMA_HISTORY` = `qoder-foundation/history@2` | **AUSENTE** | **AUSENTE** | SIM | SIM |

**A e B nao declaram contrato de historico.** Isto e a manifestacao no codigo do Q05-F24.

[medido] Nenhuma das quatro versoes declara constantes `EXIT_*` no formato `NOME = inteiro`; os
codigos de saida sao `EXIT_OK`, `EXIT_REFUSED`, `EXIT_ERROR` = 0, 2, 3 conforme leitura anterior
do modulo D — a definicao exata em A, B e C e **[nao comprovada]** nesta etapa e sera medida na
Etapa K.2.

## 5. Subcomandos

[medido] Extraidos por `add_parser("...")`:

| Versao | Quantidade | Lista |
| --- | --- | --- |
| A | 20 | attest-revoke, attest-verify, attest-write, backlog-next, backlog-transition, backlog-validate, breaker-close, breaker-record, breaker-status, domain-check, evidence-record, gate-check, history-append, history-read, lock-acquire, lock-heartbeat, lock-release, lock-status, state-read, state-write |
| B | 20 | identica a A |
| C | 23 | A + `closure-status`, `history-verify`, `root-audit` |
| D | 23 | identica a C |

Os tres subcomandos novos de C e D sao exatamente os que cobrem os defeitos conhecidos:
`root-audit` (F22), `history-verify` (F24) e `closure-status` (fechamento parcial).

## 6. Mapa de correcoes

[medido] Presenca literal do marcador no codigo-fonte:

| Correcao | Marcador | A | B | C | D |
| --- | --- | --- | --- | --- | --- |
| F22 — recusa de raiz operacional duplicada | `raiz-operacional-duplicada` | — | — | SIM | SIM |
| F22 — auditoria de raiz | `def cmd_root_audit` | — | — | SIM | SIM |
| F24 — contrato de historico | `SCHEMA_HISTORY` | — | — | SIM | SIM |
| F24 — contrato gravado no append | `rec["contract"] = SCHEMA_HISTORY` | — | — | SIM | SIM |
| H-17 — correcao de `lockReleased` no checkpoint | `def stamp_state_released` | — | — | SIM | SIM |
| Q06-F01 — medicao do estado | `def measured_snapshot` | — | — | — | SIM |
| Q06-F01 — confronto declarado x medido | `def confront_declared` | — | — | — | SIM |
| Q06-F01 — marcador de nao verificado | `declaredUnverified` | — | — | — | SIM |
| Q06-F01 — motivo de recusa | `REASON_CIRCUITO_MEDIDO` | — | — | — | SIM |
| Q06-F01 — campos do mecanismo | `MECHANISM_FIELDS` | — | — | — | SIM |
| Vista autoral | `def author_view` | — | — | SIM | SIM |
| Plano de controle | `QODER_CONTROL_PLANE` | — | SIM | SIM | SIM |
| Resolucao de caminho real | `os.path.realpath` | — | SIM | SIM | SIM |
| Historico legacy | `legacy` | — | SIM | SIM | SIM |
| Verificacao explicita de link | `os.path.islink` | — | — | — | — |

### 6.1 Leitura do mapa

- **A nao tem nenhuma das correcoes.** Nem F22, nem F24, nem H-17, nem Q06-F01, nem plano de
  controle, nem `os.path.realpath`, nem tratamento de historico legacy. O driver em producao e o
  mais pobre das quatro versoes.
- **B** acrescenta plano de controle, `realpath` e tratamento legacy, mas nao F22, F24 nem H-17.
- **C** acrescenta F22, F24, H-17 e os tres subcomandos novos sobre B.
- **D** acrescenta Q06-F01 sobre C.
- **Nenhuma versao usa `os.path.islink`.** Se a correcao do escape por junction depende apenas de
  `os.path.realpath`, isso e **[nao comprovado]** ate a Etapa K.6 medir o comportamento real em
  Windows. Ver item 9.

## 7. Interface de linha de comando

[medido] `--help` de cada modulo. Ambos usam `--root` como argumento **global** (antes do
subcomando) e `--raiz` por subcomando (depois).

| Aspecto | A | D |
| --- | --- | --- |
| Nome do programa no `usage` | `qf.py` | `qf.py` |
| `--root` | `diretório de estado (sandbox nos testes)` | identico |
| Texto de `--raiz` | `raiz do projeto (git rev-parse)` | `raiz do projeto; omitido = checkout principal resolvido por .git (nunca o diretório de trabalho cru)` |
| `--control-plane` | **ausente** | `json desta estação com oldAutomationId, newAutomationId e legacyLocks` |
| `gate-check --old-automation-id` | ausente | presente, `omitido = resolvido pelo plano de controle da estação` |

**Diferenca de semantica de `--raiz`:** A descreve resolucao por `git rev-parse`; D descreve
resolucao por `.git` do checkout **principal**, com a ressalva explicita de nunca usar o diretorio
de trabalho cru. Nao e uma diferenca apenas de texto: a Etapa K.3 tera de classificar se a
resolucao efetiva diverge, e a Etapa K.4 depende disso.

**Defeito cosmetico em D:** o `usage` continua anunciando `qf.py` embora o arquivo se chame
`qoder_continuity.py`. Nao afeta comportamento; registrado para a Etapa K.12.

## 8. Dependencias ambientais

[medido] Imports de todas as quatro versoes: `__future__`, `argparse`, `datetime`, `fcntl`,
`hashlib`, `json`, `msvcrt`, `os`, `socket`, `sys`, `time`.

| Dependencia | Natureza | Observacao |
| --- | --- | --- |
| Python 3 | obrigatoria | [medido] `python -V` = **Python 3.15.2** nesta estacao |
| `fcntl` / `msvcrt` | mutua, com fallback | [medido] A linhas 248-270 e D linhas 308-330: tenta `fcntl`, cai para `msvcrt`, e sem nenhum dos dois levanta `GuardUnavailable("sem fcntl/msvcrt: exclusão mútua indisponível nesta plataforma")` |
| `git` | obrigatoria | resolucao de raiz e `--git-common-dir`; a ausencia degrada a resolucao para diretorio de trabalho |
| `QODER_CONTROL_PLANE` | opcional, por versao | [medido] ausente em A; presente em B, C, D. Em D: flag `--control-plane` > `$QODER_CONTROL_PLANE` > `<root>/control-plane.json` |
| Windows / POSIX | ambas | [medido] as quatro versoes tem `if __name__ == "__main__"` e `sys.exit` |

Nenhuma das quatro versoes importa biblioteca de terceiros [medido].

## 9. Limitacoes por versao

### A — driver ativo

1. **Sem contrato de historico.** As 12 linhas de `RUN-HISTORY.jsonl` em producao tem
   `schemaVersion: null`, `contract: null`, `eventId: null` [medido no K.0].
2. **Produz Q06-F01 em producao.** A ultima linha declara `CIRCUIT_OPEN` com o circuito medido
   `CLOSED` [medido no K.0].
3. **Sem F22:** nao recusa raiz operacional duplicada.
4. **Sem `os.path.realpath`:** e a versao a que o CTX-14 atribui o escape por junction. O defeito
   **nao foi reproduzido nesta sessao**; a atribuicao vem do finding, nao de medicao propria.
   [nao comprovado nesta etapa]
5. **Sem plano de controle:** `--control-plane` e `$QODER_CONTROL_PLANE` nao existem.
6. **Sem tratamento de historico legacy.**
7. **Suite de 42 casos:** 26 falhas e 2 skips [lido de `evidencia-suite42-ativo.txt`, nao remedi
   nesta etapa].

### B — candidato anterior

1. Sem F22, sem F24, sem H-17, sem Q06-F01.
2. **Depende de plano de controle:** sem plano a regressao deu 4/18 e a sintetica 17/18; com plano,
   18/18 e 18/18 [lido das evidencias `evidencia-candidato-*.txt`].
3. Suite de 42 casos: 20 falhas [lido de `evidencia-suite42-candidato.txt`].

### C — staging

1. Sem Q06-F01.
2. **Depende de plano de controle:** mesma medicao de B (4/18 e 17/18 sem plano; 18/18 com plano)
   [lido de `evidencia-staging-*.txt`].
3. Suite de 42 casos: 42/42 `OK` **com base** (`evidencia-suite-staging-com-base.txt`), mas
   `OK (skipped=1)` **sem base** (`evidencia-suite-staging.txt`). A diferenca entre os dois
   arquivos e o primeiro registro do problema que a Etapa K.3 vai tratar.

### D — candidato corrigido

1. Contem todas as correcoes de C mais Q06-F01.
2. Suite de 42 casos: 42/42 `OK` [lido de `suite42-pos-correcao.txt`]; suite de contabilidade
   14/14 `OK` [lido de `evidencia-contabilidade-GREEN.txt`]; sintetica 18/18 e regressao QA-AUTO
   18/18 [lido de `evidencia-corrigido-*.txt`].
3. **Nao roda a suite de 42 casos a partir de worktree** — a resolucao de `TMPBASE` aponta para
   dentro da propria worktree e o driver recusa com `raiz-operacional-duplicada`. Medido antes como
   34 falhas e 2 skips. E o assunto da Etapa K.4.
4. `usage` anuncia `qf.py` (cosmetico).
5. **Nao usa `os.path.islink`:** confinamento de junction/symlink depende so de `realpath`.
   [nao comprovado]
6. A suite de 42 casos do worktree e byte-identica a do staging (`efb6a4fb…`) [medido]; a suite
   homologada nao foi alterada.

## 10. Testes aplicaveis por versao

[medido] Quatro suites existem nesta estacao:

| Suite | Arquivo | Casos | Alvo |
| --- | --- | --- | --- |
| Contexto, historico e recuperacao | `tools/tests/test_qoder_continuity.py` | 42 | `QODER_CTX_ALVO` |
| Contabilidade operacional (Q06-F01) | `tools/tests/test_qoder_continuity_contabilidade.py` | 14 | `QODER_CTX_ALVO` |
| Sintetica | `continuity/synthetic_tests.py` | 18 | modulo sob teste |
| QA-AUTO / regressao QODER-04 | `continuity/regression_qoder04.py` | 18 | modulo sob teste |

| Versao | 42 casos | Contabilidade | Sintetica | QA-AUTO |
| --- | --- | --- | --- | --- |
| A | roda, 26 falhas + 2 skips | **nao aplicavel** (exige `measured_snapshot`) | 18/18 [lido] | 18/18 [lido] |
| B | roda, 20 falhas | **nao aplicavel** | 17/18 sem plano, 18/18 com plano [lido] | 4/18 sem plano, 18/18 com plano [lido] |
| C | roda, 42/42 com base, 41/42 + 1 skip sem base | 12 de 14 falham [lido de `evidencia-contabilidade-RED-contra-staging.txt`: 6 failures + 6 errors] | 17/18 sem plano, 18/18 com plano [lido] | 4/18 sem plano, 18/18 com plano [lido] |
| D | roda, 42/42 | 14/14 | 18/18 | 18/18 |

**A suite de contabilidade so e aplicavel a D.** Ela assere `measuredState` e
`declaredUnverified`, campos que nao existem em A, B nem C. Usar essa suite contra C como
"prova de que C tambem funciona" seria falso: contra C ela falha 12 de 14, e essa falha e a
prova do defeito, nao da suite.

## 11. Classificacao de D

**D ainda nao e candidata final homologada.** [deduzido] Tres condicoes faltam:

1. A suite de 42 casos nao roda a partir da worktree (Etapa K.4).
2. O runner pode devolver exit 0 com falhas, o que torna todos os "OK" acima dependentes do modo
   de invocacao (Etapa K.2). **Enquanto isso nao for corrigido, nenhum resultado desta tabela e
   um veredito de homologacao.**
3. O confinamento de junction/symlink nao foi exercitado (Etapa K.6).

Alem disso, D nao foi comparada comando a comando com A, exceto pelos cinco subcomandos ja
comparados antes desta missao. A Etapa K.3 tera de ampliar essa comparacao e classificar cada
subcomando como Equivalente / Diferenca intencional / Regressao / Nao aplicavel / Nao comprovado.

## 12. Proximo passo

Etapa K.2 — correcao do falso sucesso da suite. Prioridade P1: enquanto o exit code nao refletir o
resultado efetivo, nenhum "42/42 OK" desta missao e evidencia de aprovacao.

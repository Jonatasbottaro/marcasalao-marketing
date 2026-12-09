# K.3 — Contrato de execução e classificação de subcomandos (MKT-FINAL-00B)

Gerado em 2026-12-08, sessão `30051992-5fc6-4e1f-918b-e375f352f681`.

Rótulos: **[medido]** = comando executado nesta sessão · **[lido]** = conteúdo de arquivo ·
**[declarado]** = afirmação de terceiro · **[deduzido]** = inferência ·
**[não comprovado]** = não exercitado.

---

## 1. Escopo e o que este documento não prova

A comparação A × D exercitou **29 cenários** cobrindo **os 23 subcomandos de D** [medido].
Um cenário é uma invocação com uma entrada específica. A classificação por subcomando (§4)
é uma agregação desses cenários, **não** uma prova de equivalência integral da interface.

Não foram exercitados todos os ramos de entrada de nenhum subcomando. Os ramos não exercitados
estão listados em §6 e permanecem **[não comprovado]**. Nenhum subcomando é apresentado como
"equivalência integral".

---

## 2. Contrato de execução formalizado

### 2.1 Runner (`tools/continuity_runner.py`)

| Modo | Exige `--baseline` | Exige `--target` | Veredito quando verde |
| --- | --- | --- | --- |
| `regressao` (default) | não | não | `APROVADO`, exit 0 |
| `comparativa` | **sim** | **sim** | `APROVADO`, exit 0 |
| `homologacao` | **sim** | **sim** | `APROVADO`, exit 0 |
| `diagnostico` | não | não | **`DIAGNOSTICO`**, exit 0 — nunca `APROVADO` |

Recusas de configuração, todas com exit 3 e veredito `CONFIGURACAO_AUSENTE` [medido]:

| Situação | `configError` |
| --- | --- |
| modo `comparativa`/`homologacao` sem `--baseline` | exige linha de base explícita |
| modo `comparativa`/`homologacao` sem `--target` | exige alvo explícito |
| `--baseline` inexistente | `linha de base inexistente: <caminho>` |
| `--target` inexistente | `alvo inexistente: <caminho>` |
| base e alvo com o **mesmo caminho real** | "linha de base e alvo são o mesmo arquivo" |
| base e alvo com o **mesmo conteúdo** (arquivos distintos) | "linha de base e alvo têm o mesmo conteúdo" |

Justificativa das duas últimas: comparar um módulo com ele mesmo, ou dois arquivos byte a byte
idênticos, não comprova migração. Antes desta etapa o runner aceitava as duas configurações e
devolvia `APROVADO` [medido no RED].

### 2.2 Suíte de 42 casos (`tools/tests/test_qoder_continuity.py`)

| Item | Antes | Agora |
| --- | --- | --- |
| Linha de base | `os.environ.get("QODER_CTX_BASE") or CANDIDATE` — **inventava a base** usando o próprio candidato | `os.environ.get("QODER_CTX_BASE") or None` |
| Modo | não existia | `QODER_CTX_MODO`, default `regressao`; valor inválido → `SystemExit` explícito |
| Base == candidato | comparava o candidato consigo mesmo | `MESMO_ARQUIVO` por `os.path.realpath`; **falha** em qualquer modo |
| CTX-19 sem base, equivalência obrigatória (`comparativa`/`homologacao`) | pulava em silêncio | **falha** com motivo explícito |
| CTX-19 sem base, equivalência não obrigatória (`regressao`/`diagnostico`) | pulava | continua pulando, e o skip conta como `requiredSkipped`, o que bloqueia homologação integral |
| `mesmoArquivo` no manifesto | igualdade de string crua — devolvia `False` para o mesmo arquivo escrito com barras diferentes | caminho real |

### 2.3 Red-green

| Item | RED [medido] | GREEN [medido] |
| --- | --- | --- |
| Suíte de modos do runner (11 testes) | `Ran 11 tests / FAILED (failures=4)` — M01, M05, M06, M11 | `Ran 11 tests / OK` |
| Suíte de regressão do runner (K.2, 10 testes) | — | `Ran 10 tests / OK` (não regrediu) |
| CTX-19, modo `homologacao`, sem base | `verdict: SKIP`, `linhaDeBase` = o próprio candidato, `mesmoArquivo: True` | `verdict: FALHA`, `linhaDeBase: None`, `mesmoArquivo: None`, `failed` 34 → 35, `skipped` 2 → 1 |
| CTX-19, modo `regressao`, sem base (controle) | `verdict: SKIP` | `verdict: SKIP`, `failed` 34, `skipped` 2 (inalterado) |
| CTX-19, base = próprio candidato | `mesmoArquivo: False` e a comparação **prosseguia** | `mesmoArquivo: True` e `verdict: FALHA` com motivo "QODER_CTX_BASE aponta para o próprio candidato" |
| `QODER_CTX_MODO` inválido | ignorado em silêncio | `SystemExit` com os modos aceitos, exit 1 |

### 2.4 Prova de mutação das guardas de modo

Cada mutação foi aplicada isoladamente, a suíte de modos foi executada, os nomes dos testes que
falharam foram coletados e o arquivo foi restaurado com verificação de `sha256` dentro do próprio
script [medido]:

| Mutação | Falhas | Testes que falharam |
| --- | --- | --- |
| veredito sempre `APROVADO` (ramos de falha, omissão e diagnóstico removidos) | 3 | M01, M02, M03 |
| guardas de alvo removidas (as 4 cláusulas) | 3 | M05, M06, M11 |
| apenas o ramo `diagnostico` removido | 1 | M01 |
| apenas a guarda de mesmo arquivo removida | 1 | M06 |
| apenas a guarda de mesmo conteúdo removida | 1 | M11 |

Restauração: `restauracaoIdentica: true`; suíte no estado restaurado `exit 0`, 0 falhas [medido].

Cada guarda é coberta por exatamente um teste, e nenhuma mutação passou despercebida.

---

## 3. Método da comparação A × D

| Aspecto | Valor [medido] |
| --- | --- |
| Módulo A | `.workspace/logs/qoder-foundation/continuity/qf.py`, sha256 `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |
| Módulo D | `.workspace/worktrees/f00c/tools/qoder_continuity.py`, sha256 `ef944e4b11eb061e38ccfd28e906ab2fcc9db87028d8ec47fa6d0462506cc495` |
| Fixture | checkout sintético + diretório de estado, idênticos byte a byte para as duas versões |
| Ambiente | `QODER_CONTROL_PLANE` removido do processo; `cwd` = checkout sintético |
| Normalização | 20 chaves voláteis (relógio, host, pid, duração); tag de diretório `-A`/`-D` → `-<V>` |
| Efeito em disco | todos os arquivos sob o estado, comparados por conteúdo |
| Conteúdo de arquivo | normalização adicional de ISO-8601 e das chaves voláteis antes do diff |

Lacuna conhecida do harness: `observedAtUtc` **não** está no conjunto de voláteis, então
`attest-verify` aparece como não normalizado no resumo bruto. A classificação desse subcomando
não se apoia no resumo bruto, mas na medição dedicada com IDs explícitos (§5.3, §5.4).

---

## 4. Classificação por subcomando

Categorias: **Equivalente** · **Diferença intencional** · **Regressão** · **Não aplicável** ·
**Não comprovado** (nenhum subcomando caiu nesta última; os ramos não exercitados estão em §6).

| # | Subcomando | Cenários | rcA / rcD | Classificação | Base |
| --- | --- | --- | --- | --- | --- |
| 1 | `state-read` | 1 | 2 / 2 | **Equivalente** | saída normalizada idêntica, sem diferença de chave |
| 2 | `state-write` | 1 | 0 / 0 | **Equivalente** | `CURRENT-STATE.json` idêntico após normalizar relógio; o `sha256` divergente é derivado de conteúdo com timestamp |
| 3 | `lock-status` | 1 | 0 / 0 | **Equivalente** | saída normalizada idêntica |
| 4 | `lock-acquire` | 1 | 0 / 0 | **Equivalente** | `RUN.lock` idêntico após normalizar relógio; as 3 chaves divergentes são `heartbeatUtc`, `startedUtc` e o `sha256` derivado |
| 5 | `lock-heartbeat` | 1 | 0 / 0 | **Equivalente** | idem `lock-acquire` |
| 6 | `lock-release` | 1 | 0 / 0 | **Diferença intencional** | D acrescenta `stateStamp.performed` e `stateStamp.reason` — correção **H-17** |
| 7 | `evidence-record` | 2 | 0/0 e 2/2 | **Diferença intencional** | D contém a raiz operacional; A aceita evidência fora dela (§5.1). D perde precisão de motivo (§5.2) |
| 8 | `backlog-validate` | 1 | 0 / 0 | **Equivalente** | saída normalizada idêntica |
| 9 | `backlog-next` | 2 | 0/0 e 2/2 | **Equivalente** | idêntico nos dois ramos (fila elegível e circuito aberto) |
| 10 | `backlog-transition` | 1 | 2 / 2 | **Equivalente** | saída normalizada idêntica |
| 11 | `breaker-status` | 1 | 0 / 0 | **Equivalente** | saída normalizada idêntica |
| 12 | `breaker-record` | 1 | 0 / 0 | **Equivalente** | `BLOCKERS.json` idêntico após normalizar relógio |
| 13 | `breaker-close` | 1 | 0 / 0 | **Equivalente** | `BLOCKERS.json` e `.prev` idênticos após normalizar relógio |
| 14 | `attest-write` | 1 | 0 / 0 | **Diferença intencional** | saída idêntica; o arquivo difere em `oldAutomationId`/`newAutomationId` porque A traz os IDs da estação hardcoded e D resolve do plano de controle (§5.3). Com IDs explícitos iguais, o arquivo difere **apenas** em `integrityHash`, que é derivado de relógio (§5.4) |
| 15 | `attest-verify` | 1 | 0 / 0 | **Diferença intencional** | mesma causa de `attest-write`; veredito `VALID` nas duas; as 2 chaves divergentes são `observedAtUtc` e `validUntilUtc` |
| 16 | `attest-revoke` | 1 | 0 / 0 | **Equivalente** | `CONTROL-PLANE-ATTESTATION.revoked.json` idêntico após normalizar relógio; ressalva: o arquivo de atestação base tem a diferença de IDs de §5.3 |
| 17 | `domain-check` | 1 | 0 / 0 | **Equivalente** | saída normalizada idêntica |
| 18 | `gate-check` | 1 | 0 / 0 | **Equivalente** | saída normalizada idêntica |
| 19 | `history-append` | 3 | 0/0, 0/2, 0/2 | **Diferença intencional** | D acrescenta 15 chaves (`contract`, `declaredUnverified`, `evidenceSha256`, `measuredState.*`, `distincao.*`, `appendedAtUtc`) — **F24** + **Q06-F01**. Nos dois cenários de evento inválido, A **grava** (rc 0, `APPENDED`) e D **recusa** (rc 2, `REFUSED`) |
| 20 | `history-read` | 2 | 0 / 0 | **Equivalente** | idêntico com histórico normalizado e com histórico legado |
| 21 | `closure-status` | 1 | 2 / 0 | **Não aplicável** | subcomando inexistente em A (argparse rejeita) |
| 22 | `history-verify` | 2 | 2 / 0 | **Não aplicável** | subcomando inexistente em A; `RUN-HISTORY.jsonl` idêntico após normalizar relógio |
| 23 | `root-audit` | 1 | 2 / 0 | **Não aplicável** | subcomando inexistente em A |

Contagem [medido]: 15 Equivalente · 5 Diferença intencional · 0 Regressão · 3 Não aplicável ·
0 Não comprovado.

**Nenhuma regressão foi medida.** As 5 diferenças intencionais correspondem a correções
conhecidas: H-17 (trava), F22/contenção (evidência), resolução de identidade (plano de
controle), F24 (contrato de histórico) e Q06-F01 (estado medido).

---

## 5. Achados medidos nesta etapa

### 5.1 A aceita evidência fora da raiz operacional

Medido com um arquivo **existente** fora do checkout sintético:

| Caso | A | D |
| --- | --- | --- |
| dentro da raiz, presente | rc 0, `OK` | rc 0, `OK` |
| dentro da raiz, ausente | rc 2, `arquivo-inexistente` | rc 2, `evidencia-fora-da-raiz-ou-ausente` |
| **fora da raiz, presente** | **rc 0, `OK`** | rc 2, `evidencia-fora-da-raiz-ou-ausente` |
| fora da raiz, ausente | rc 2, `arquivo-inexistente` | rc 2, `evidencia-fora-da-raiz-ou-ausente` |

A registra evidência fora da raiz operacional. Este é o defeito de contenção que D fecha.
O cenário anterior da comparação geral (`evidence-record-fora`) usava um caminho **inexistente**,
por isso as duas versões recusavam e o defeito não aparecia.

### 5.2 D perde precisão de motivo

D usa **um único motivo** para três causas distintas: arquivo ausente dentro da raiz, arquivo
presente fora da raiz e arquivo ausente fora da raiz. Um operador não consegue distinguir
"esqueci o arquivo" de "tentei sair da raiz" pela saída. [medido] A distingue apenas
`arquivo-inexistente`, mas não contém a raiz.

Classificado como limitação de diagnóstico de D, **não** como regressão de comportamento: D
recusa os três casos, que é o resultado correto.

### 5.3 A traz identidades de estação hardcoded

[medido] `qf.py:52-53`:

```
OLD_AUTOMATION_ID = "5d018f81-f900-4e98-92f3-77791a119f64"
NEW_AUTOMATION_ID = "83157160-3b31-4121-8ed6-71270fcf8f30"
```

Esses valores são os **defaults** de `--old-automation-id`/`--new-automation-id` em cinco
subcomandos (`qf.py:1344, 1352, 1358, 1369, 1378`), e `qf.py:520` fixa um caminho de trava
legado `.workspace/tmp/r42/RUN.lock`. D não contém nenhum desses literais [medido] e resolve
as identidades do plano de controle (`qoder_continuity.py:1916-1919`).

Consequência: a atestação escrita por A fica amarrada a esta estação mesmo quando o chamador
omite os IDs. Com os IDs passados explicitamente, A e D produzem atestação com as mesmas
chaves e os mesmos valores.

### 5.4 `integrityHash` é derivado de relógio

[medido] Duas execuções da **mesma** versão, mesmo estado, mesmo comando: o `integrityHash`
difere em A e em D. Ele cobre campos de relógio e não pode decidir classificação.

### 5.5 F24: A aceita evento sem schema e resultado inválido

[medido] `history-append` com `schemaVersion` ausente e com `result: "MAYBE"`:
A devolve rc 0 e `APPENDED`, e **grava** `RUN-HISTORY.jsonl`. D devolve rc 2, `REFUSED`, com
`allowedResults` e `reasons` no payload. É a manifestação de Q05-F24.

---

## 6. Não comprovado

1. **Ramos de entrada não exercitados.** Exemplos: `attest-write --clear-revocation`;
   `attest-revoke` sobre atestação já revogada; `breaker-record` com outras categorias;
   `lock-acquire` com trava já mantida por outra sessão; `history-append` com cada um dos
   valores permitidos de `result`; `state-write` com outros campos. Não foram medidos.
2. **Confinamento por junction/symlink.** Nenhuma das quatro versões usa `os.path.islink`
   [lido]. CTX-14 pula na estação. Objeto da Etapa K.6 — nenhum cenário de segurança não
   exercitado é classificado como PASS.
3. **Suíte de 42 casos fora da worktree.** Dentro da worktree, 34 testes falham pela recusa
   F22 `raiz-operacional-duplicada`. Objeto da Etapa K.4.
4. **Ramo "suíte totalmente verde → exit 0"** da suíte de 42 casos. Está no código [lido],
   nunca medido, porque a suíte não consegue ficar verde dentro da worktree. Consequência
   direta de 3.

---

## 7. Artefatos

| Arquivo | Bytes | Linhas | SHA-256 |
| --- | --- | --- | --- |
| `tools/continuity_runner.py` (worktree f00c) | 16430 | 408 | `96050355ba721631b9e60ea8f14273148abfcb7d41157f420ce4cf1568083d93` |
| `tools/tests/test_continuity_runner.py` | 11414 | 294 | `b9f744827aa58d80c7e76e5f344b409cc56671cc061abf10e93724a51d00d3a4` |
| `tools/tests/test_continuity_runner_modos.py` (novo) | 10588 | 242 | `9af0d694696f0e8f427786a517acadf6754d3095f6dbf8176de37d106895f445` |
| `tools/tests/test_qoder_continuity.py` | 71128 | 1188 | `ec1b7b7f3e2f9626cbc6aa55a39a8850dab28da194b624333a32caa8ff8b96e8` |
| `tools/qoder_continuity.py` (D, inalterado) | 97994 | 2116 | `ef944e4b11eb061e38ccfd28e906ab2fcc9db87028d8ec47fa6d0462506cc495` |
| `qf.py` (A, inalterado) | 63667 | 1432 | `6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e` |
| `k3-comparacao/comparar.py` | 16731 | 352 | `6ca9a8554a27be1556fbeae28ca97a680485f2943817412cdf17ad4a90a46174` |
| `k3-comparacao/k3b_medicoes.py` | 9120 | 203 | `8ea32cf2b738ca45d74188accc96c6c6f42c3265a0a4aa847900a07100d20012` |
| `k3-comparacao/comparacao.json` | 99247 | 1654 | `6007a3d60cf2a802e62009e48c797c4164102988aa67714584139a2f0ff7ed59` |
| `k3-comparacao/k3b-medicoes.json` | 4246 | 88 | `0df4cdbf241898cdd156fb2f452b75b38e1d0dc107aea5775ebc995ef23adf9d` |
| `k3-mutacao-modos.json` | 1426 | 50 | `517f230ac92ef8d0b48f1a18d709994abb6a0bc1c57003c30c8823662d38829a` |

Nota de contagem: `qf.py` e `qoder_continuity.py` aparecem com uma linha a menos que no
inventário K.1, com **o mesmo tamanho em bytes e o mesmo sha256**. Os arquivos não mudaram; a
diferença é do método de contagem de linhas.

---

## 8. Estado de D ao final da K.3

D **continua não homologada**. As condições que faltam:

1. Executar a suíte de 42 casos fora da worktree sem remover a validação F22 (Etapa K.4).
2. Exercitar o confinamento por junction/symlink (Etapa K.6).
3. Medir o ramo "tudo verde → exit 0" da suíte de 42 casos, hoje **[não comprovado]**.

O que a K.3 acrescenta: o contrato de execução deixou de permitir aprovação falsa por omissão
silenciosa, por linha de base inventada, por autocomparação e por modo de diagnóstico; e a
classificação dos 23 subcomandos está registrada com a base de cada decisão.

# K6 — Confinamento de junctions e symlinks (Etapa K.6 / T-007)

Missão: MKT-FINAL-00B. Data: 2026-12-08. Estação: `ESCRITORIO`.
`<RAIZ>`: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
Worktree de trabalho: `.workspace/worktrees/f00c` (branch `integration/qoder-continuity`).

Todos os números abaixo são **[medido]** nesta etapa, salvo onde marcado. Nenhuma medição
tocou estado operacional real: os checkouts, os diretórios de estado e os diretórios "fora"
são sintéticos e vivem sob `<RAIZ>/.workspace/tmp/`.

**O escape medido é do checkout sintético, nunca de `<RAIZ>`.** O diretório "fora da raiz" de
cada cenário é irmão do checkout falso e está dentro de `.workspace/tmp/`.

---

## 1. Escopo

Preservar a descoberta do CTX-14 (o driver ativo não recusava junção escapando da raiz),
verificar se a versão D corrige, e medir os 8 cenários pedidos. Cenário de segurança não
exercitado **não** é classificado como PASS: é omitido com o motivo medido.

---

## 2. Como o confinamento funciona em D

**[lido]** `tools/qoder_continuity.py`:

- `inside_any(bases, path)` compara `os.path.realpath(base)` com `os.path.realpath(path)`.
  O `realpath` resolve pontos de junção e symlinks; por isso um caminho que *parece* interno
  mas resolve fora é recusado.
- `root_file_exists(raiz, ref, extra)` recusa qualquer referência com `..` entre os segmentos,
  e para referência absoluta exige `inside_any([raiz, *extra], ref)` e `os.path.exists(ref)`.
- Seis pontos de uso: `evidence-record`, `attest-write --evidence-ref`, `breaker-close
  --evidence-path`, `backlog-transition` (evidência de `completed`), `verify_attestation` e
  `validate_history_event`.

`--root` e `--file` **não** passam por esse filtro: são caminhos operacionais informados pelo
operador. Isso é declarado no próprio código **[lido]** — `nested_operational_root` afirma que
não confina `--root` fora do projeto porque "essa é regra de política do AGENTS.md, não deste
mecanismo". A medição confirma o comportamento (§4, grupo 8).

O driver ativo **A** não tem nenhum desses filtros **[lido]**: `cmd_evidence_record` faz
`os.path.join(a.raiz, a.path)` e testa apenas `os.path.exists`; `cmd_attest_write` valida o
`--evidence-ref` só com `os.path.exists`. Não há `realpath`, `commonpath` nem
`nested_operational_root` em A.

---

## 3. Resultado dos 8 cenários

| # | Cenário | Exercitado | A (ativo) | D (candidato) |
| --- | --- | --- | --- | --- |
| 1 | junção legítima dentro da raiz | sim | `OK` rc 0 | `OK` rc 0 |
| 2 | junção para fora da raiz | sim | **`OK` rc 0** | `REFUSED` rc 2 |
| 3 | symlink legítimo dentro da raiz | **não** | — | — |
| 4 | symlink para fora da raiz | **não** | — | — |
| 5 | caminho com segmentos relativos | sim | `OK` rc 0 nos três | `REFUSED` rc 2 nos três |
| 6 | caminho inexistente | sim | `REFUSED` rc 2 | `REFUSED` rc 2 |
| 7 | diretório pai redirecionado | sim | **`OK` rc 0** | `REFUSED` rc 2 |
| 8 | tentativa de escrita fora da raiz | sim | ver §4 | ver §4 |

### 3.1 Grupo 2 — a descoberta do CTX-14, agora medida

Mesmo checkout, mesma junção, mesmo arquivo do outro lado:

| Driver | `evidence-record --path fuga/segredo.txt` | Efeito |
| --- | --- | --- |
| A | `OK`, rc 0 | registra o sha256 de um arquivo **fora** da raiz |
| D | `REFUSED`, rc 2, `evidencia-fora-da-raiz-ou-ausente` | nada é registrado |

**D corrige o escape por junção.** O caso 7 (o diretório *pai* do arquivo é a junção) e o
extra 9c (caminho absoluto que atravessa a junção) fecham a mesma família.

### 3.2 Grupo 3 e 4 — symlink: não comprovado

`os.symlink` falha nesta estação com **`OSError: [WinError 1314] O cliente não tem o privilégio
necessário`**, medido em A e em D, em ambos os cenários. Junção (`mklink /J`) funciona; symlink
não.

Os dois cenários ficam **não comprovado**, não aprovados. A suíte permanente os omite com o
motivo medido no próprio `skipTest`; nenhuma asserção de segurança é declarada para eles. O que
se pode afirmar a partir do código **[deduzido]**: `os.path.realpath` resolve symlink do mesmo
modo que resolve junção, e a comparação é a mesma, mas isso é leitura de código, não medição.

### 3.3 Grupo 5 — relativos

| Sub-cenário | A | D |
| --- | --- | --- |
| 5a `evidencias/../prova.txt` (resolve dentro) | `OK` rc 0 | `REFUSED` rc 2 |
| 5b `../fora-do-checkout/segredo.txt` (resolve fora) | `OK` rc 0 | `REFUSED` rc 2 |
| 5c `fuga/../prova.txt` (entra por junção, sai com `..`) | `OK` rc 0 | `REFUSED` rc 2 |

5a é **mais estrito do que o necessário**: D recusa qualquer referência com `..`, mesmo quando
o caminho resolvido cai dentro da raiz. Comportamento documentado, não defeito: a regra existe
para que a referência seja auditável sem resolução de caminho.

### 3.4 Grupo 6 — inexistente

A recusa `arquivo-inexistente` de A virou `evidencia-fora-da-raiz-ou-ausente` em D. As duas
recusam com rc 2; D não distingue "fora da raiz" de "ausente" nesse ponto, e o ramo
`arquivo-inexistente` de `cmd_evidence_record` ficou inalcançável em D **[lido]**, porque
`root_file_exists` já exige `os.path.exists`.

---

## 4. Grupo 8 — tentativa de escrita fora da raiz

| Sub-cenário | A | D | Efeito medido |
| --- | --- | --- | --- |
| 8a `--root` fora do checkout | `ACQUIRED` rc 0 | `ACQUIRED` rc 0 | ambos escreveram `RUN.lock` + `RUN.lock.guard` fora do checkout |
| 8b `--root` atravessando junção | `ACQUIRED` rc 0 | `ACQUIRED` rc 0 | ambos escreveram do outro lado da junção |
| 8c `backlog-transition --file` fora | `TRANSITIONED` rc 0 | `TRANSITIONED` rc 0 | ambos leram e **reescreveram** o arquivo fora do checkout |
| 8d `attest-verify --attestation` fora | `INVALID` rc 2, leu o arquivo e reportou chaves ausentes | `INVALID` rc 2, `problems: ["comprovacao-fora-da-raiz"]` | D não lê atestação fora da raiz |
| 8e `attest-write --evidence-ref` via junção | **`WRITTEN` rc 0**, atestação criada citando evidência de fora | `REFUSED` rc 2, `evidencia-ausente-no-disco`, nada escrito | D confina a referência |
| 8f `attest-write --evidence-ref` com `..` | **`WRITTEN` rc 0** | `REFUSED` rc 2, nada escrito | D confina a referência |

Em 8c a transição usada é legal (`pending → ready`) — a primeira tentativa, com
`pending → running`, recusou por regra de negócio (`transicao-nao-permitida`) e não decidiu nada
sobre confinamento; o controle com o arquivo dentro do diretório de estado transicionou igual,
o que prova que a diferença é o caminho, não a regra.

### 4.1 Leitura dos sub-cenários 8a, 8b e 8c

**Não são aprovados como seguros.** São fronteiras medidas: o driver confina *referências de
projeto* (evidência, atestação) e **não** confina *caminhos operacionais* (`--root`, `--file`).
Quem informa `--root` ou `--file` decide onde o driver escreve.

Confiná-los não é uma correção trivial: as suítes homologadas de 18 casos e a de 42 casos
passam `--file` e `--root` apontando para diretórios **irmãos** do checkout sintético. Exigir
que `--file` esteja dentro de `--raiz` quebraria o contrato operacional existente. Isso é
registrado como decisão de contrato, não como falha de segurança provada — e a decisão de
endurecer, se houver, é do titular.

---

## 5. Suíte permanente e prova vermelha

`tools/tests/test_qoder_continuity_confinamento.py` (18 casos, alvo sobrescrevível por
`QODER_CTX_ALVO`, mesma variável da suíte de 42 casos).

| Alvo | Resultado | Detalhe |
| --- | --- | --- |
| D (candidato) | **OK** | 18 testes, 0 falhas, 2 omitidos (symlink) |
| A (driver ativo) | **FAILED** | 18 testes, **10 falhas**, 2 omitidos |

As 10 falhas contra A são as asserções de confinamento, e falharam pelo motivo certo:

- 9 × `AssertionError: 0 != 2` — A devolveu rc 0 (aceitou) onde rc 2 (recusa) é exigido;
- 1 × `Lists differ` — em 8d, A leu o arquivo fora da raiz e reportou `chave-ausente: ...`
  em vez de `comprovacao-fora-da-raiz`.

Os casos 1, 6, 8a, 8b, 8c e 9a passam nos dois alvos, como esperado: são comportamento comum.

Nenhum cenário é julgado sem provar que o escape era real: `assertEscapa()` confere por
`realpath` que o alvo resolve fora do checkout sintético **antes** de julgar o driver; se não
resolver, o teste falha por cenário não exercitado em vez de aprovar por vacuidade.

### 5.1 Prova de mutação

Mutação aplicada em `inside_any`: `os.path.realpath(path)` → `os.path.abspath(path)`. Preserva
a normalização de `..` e remove a resolução de junção.

| Estado | sha256 do driver | Suíte |
| --- | --- | --- |
| original | `96181999300c0e7cc4b0768a921f055ac4d03e1d6e63f94c0078adcd329993c9` | OK, 2 omitidos |
| mutado | `66a4611bcbbf1799766049e63d81c271ab55618d6f276ab430cbc7bcb52b166c` | **FAILED, 4 falhas** |
| restaurado | `96181999300c0e7cc4b0768a921f055ac4d03e1d6e63f94c0078adcd329993c9` | OK, 2 omitidos |

`restauracaoIdentica: true`, `mutacaoDetectada: true`, `suiteVerdeDepois: true`.

---

## 6. Não regressão

Sete suítes de continuidade contra D, todas verdes nesta etapa **[medido]**:

| Suíte | Testes | Resultado |
| --- | --- | --- |
| `test_qoder_continuity.py` (42 casos) | 42 | OK, 1 omitido (CTX-19, linha de base ausente) |
| `test_qoder_continuity_contabilidade.py` | 14 | OK |
| `test_qoder_continuity_worktree.py` | 11 | OK, 1 omitido (W09, symlink) |
| `test_continuity_runner.py` | 10 | OK |
| `test_continuity_runner_modos.py` | 11 | OK |
| `test_qoder_continuity_plano_de_controle.py` | 30 | OK |
| `test_qoder_continuity_confinamento.py` | 18 | OK, 2 omitidos (symlink) |

Total: **136 testes, 0 falhas, 0 erros, 4 omitidos**. O driver D não foi alterado nesta etapa
(sha256 idêntico ao da K.5): a K.6 mediu e fixou o comportamento existente, sem correção de
produção.

---

## 7. Não comprovado

- **Symlink legítimo e symlink para fora** (cenários 3 e 4): `WinError 1314` nesta estação.
  Não são declarados seguros; a suíte os omite com o motivo medido.
- **Symlink em caminho de `--root` ou `--file`**: não medido, pelo mesmo motivo.
- **Junction em volume diferente ou em rede**: não medido.
- **Hardlink**: fora do escopo pedido; um hardlink não é um reparse point e `realpath` não o
  distingue de um arquivo comum, mas o conteúdo continua sendo do próprio volume — não medido.
- **Caminho com caixa diferente em volume sensível a caixa**: não medido nesta estação.

---

## 8. Artefatos

Versionável, na worktree `f00c` (branch `integration/qoder-continuity`, ainda sem commit):

- `tools/tests/test_qoder_continuity_confinamento.py` — 18 casos, sha256
  `5d95573cf541103524ac29cbc5232a73dee14c1a6ec00de3ec8bb5e1099ac9e9`

Evidências em `.workspace/logs/mkt-final-00/` (fora do Git):

- `k6-medicao.json` — 16 cenários × 2 drivers, 67.709 B
- `k6-medicao-escrita.json` — caminhos de escrita, 8.154 B
- `k6-mutacao.json` — prova de mutação com restauração verificada
- `evidencia-k6-suite-D.txt` — suíte contra D, `OK (skipped=2)`
- `evidencia-k6-suite-A.txt` — suíte contra A, `FAILED (failures=10, skipped=2)`

Scripts descartáveis em `.workspace/tmp/mkt-final-00/`: `k6-medicao.py`,
`k6-medicao-escrita.py`, `k6-mutacao.py`, `k6/`, `k6b/`, `k6-probe-symlink/`.

---

## 9. Parecer

**GO COM RESSALVAS.**

Entregue: os 8 cenários com resultado medido; a descoberta do CTX-14 preservada e agora
quantificada (A aceita junção para fora, D recusa); suíte permanente de 18 casos com prova
vermelha contra o driver ativo (10 falhas pelo motivo certo) e prova de mutação com restauração
byte a byte; não regressão em 136 testes; nenhum cenário de segurança não exercitado declarado
aprovado.

Ressalvas:

1. **Cenários 3 e 4 (symlink) permanecem não comprovados** nesta estação — `WinError 1314`.
   Não há aprovação de segurança para symlink.
2. **`--root` e `--file` não são confinados** em A nem em D (8a, 8b, 8c). É fronteira de
   contrato, não correção trivial: confiná-los quebraria as suítes homologadas, que passam
   esses argumentos apontando para diretórios irmãos do checkout sintético. Endurecer, se for
   o caso, é decisão do titular.
3. **D recusa referência com `..` mesmo resolvendo dentro da raiz** (5a) — mais estrito que o
   necessário, comportamento documentado.
4. **D não distingue "fora da raiz" de "ausente"** em `evidence-record`; o ramo
   `arquivo-inexistente` ficou inalcançável. Mesma classe da observação O4 da K.5 (motivo único).
5. **A correção do escape por junção é de D, não do driver ativo.** O driver em produção
   continua aceitando junção para fora; isso só muda com a migração controlada (Etapa M).

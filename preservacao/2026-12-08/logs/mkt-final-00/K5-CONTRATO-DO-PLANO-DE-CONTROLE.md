# K5 — Contrato do plano de controle (Etapa K.5 / T-006)

Missão: MKT-FINAL-00B. Data: 2026-12-08. Estação: `ESCRITORIO`.
`<RAIZ>`: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
Worktree de trabalho: `.workspace/worktrees/f00c` (branch `integration/qoder-continuity`).

Todos os números abaixo são **[medido]** nesta etapa, salvo onde marcado. Nenhuma medição
tocou estado operacional real: os diretórios de estado e os checkouts usados são sintéticos e
vivem sob `<RAIZ>/.workspace/tmp/mkt-final-00/`.

---

## 1. Escopo

Esta etapa formaliza a dependência do **plano de controle** do driver de continuidade: o que
ele é, onde é procurado, qual candidato vence, o que é recusado e o que é aceito. Cobre os
quatro comportamentos exigidos — ausência, corrupção, outra estação, outro repositório — e
cria a fixture sintética própria que os testes usam.

Não versiona plano operacional real, atestação real nem identidade local. **Não existe
`control-plane.json` em nenhum diretório de estado real desta estação** **[medido]** (§12).

---

## 2. Finalidade

O plano de controle é a única fonte de três fatos de estação, que saíram do código permanente
no patch P2 do driver:

| Fato | Campo | Consumido por |
| --- | --- | --- |
| Identificador da automação antiga desta estação | `oldAutomationId` | `attest-write`, `attest-verify`, `domain-check`, `gate-check` |
| Identificador da automação nova desta estação | `newAutomationId` | `attest-write` |
| Travas do domínio de execução anterior | `legacyLocks` | `domain-check` |

Sem plano resolvido, os quatro comandos que dependem desses identificadores **recusam**; os
demais 19 subcomandos seguem sem plano. **[medido]** (§8).

---

## 3. Schema

Campos lidos pelo driver **[lido]** em `apply_control_plane`:

| Campo | Tipo aceito | Efeito |
| --- | --- | --- |
| `oldAutomationId` | qualquer valor truthy | preenche `--old-automation-id` quando a CLI não informou |
| `newAutomationId` | qualquer valor truthy | preenche `--new-automation-id` quando a CLI não informou |
| `legacyLocks` | lista (ou ausente/`null`) | normalizada em pares `(caminho, rótulo)` |

`legacyLocks` aceita duas formas de entrada:

```json
[[".workspace/tmp/legado/RUN.lock", "trava do domínio anterior"],
 {"path": ".workspace/tmp/legado/outro.lock", "label": "rótulo do dicionário"},
 {"path": ".workspace/tmp/legado/sem-rotulo.lock"}]
```

Rótulo ausente ou vazio vira `"trava legada"`. **[medido]** (cenário S13; teste P17).

Campos **não** lidos: `schema`, `estacao`, `finalidade` e qualquer chave desconhecida são
ignorados sem erro **[medido]** (cenários S12 e S23; testes P28 e P30).

### Fixture sintética própria

`tools/tests/fixtures/control-plane.sintetico.json` (versionável, 1.031 B). Usa apenas
identificadores com o prefixo `SINTETICO-` e um caminho de trava genérico
`.workspace/tmp/legado/RUN.lock`. O teste P01 prova que a fixture é bem formada, não carrega
identidade real e é aceita pelo driver.

---

## 4. Origem e localização

O plano é **estado de estação**, não artefato do repositório. Ele é procurado no diretório de
estado (`--root`), nunca no checkout (`--raiz`) **[medido]** (cenário S17; teste P10).

Precedência **[medido]** (cenários S06, S07, S08; testes P06, P07, P08):

1. `--control-plane <caminho>` (flag do subcomando)
2. `$QODER_CONTROL_PLANE`
3. `<root>/control-plane.json`

Vence o **primeiro candidato que existe**. Não há fallback: se o candidato mais prioritário
existe e é ilegível, o driver recusa mesmo havendo um candidato válido abaixo dele
**[medido]** (cenários S09 e S10; testes P11 e P12).

`--old-automation-id` / `--new-automation-id` informados na CLI vencem o plano **[medido]**
(cenário S14; teste P09). Não existe flag de CLI para `legacyLocks`: o plano é a única fonte.

---

## 5. Forma de configuração

Três formas, em ordem de precedência: flag do subcomando, variável de ambiente
`QODER_CONTROL_PLANE`, arquivo `<root>/control-plane.json`. Um plano presente em outro
diretório de estado **não** é encontrado **[medido]** (teste P10).

A variável `QODER_CONTROL_PLANE` é um caminho de arquivo, não um conteúdo JSON.

---

## 6. Regras de validação

Regras medidas no driver corrigido:

| # | Regra | Efeito | Evidência |
| --- | --- | --- | --- |
| V1 | Candidato ilegível (JSON malformado, encoding inválido, erro de leitura, diretório, arquivo vazio) | recusa `plano-ilegivel: <caminho>` | S09, S10, S11, S19, S20 / P11–P15 |
| V2 | JSON válido cujo topo não é objeto | recusa `plano-ilegivel: <caminho>` | S11 / P13 |
| V3 | Sem nenhum candidato | plano vazio; comandos obrigatórios recusam `identificador-nao-resolvido: <campo>` | S01, S03, S04 / P02, P04 |
| V4 | Identificador vazio (`""`) | recusa `identificador-nao-resolvido: <campo>` | S21 / P16 |
| V5 | `legacyLocks` presente e não-lista | recusa `legacyLocks-deveria-ser-lista` | S18 / P18 |
| V6 | Entrada de `legacyLocks` irreconhecível | recusa `legacyLocks-entrada-invalida: <índice>` | S18, S18b / P19, P20 |

V5 e V6 são **novas** nesta etapa (§9). As demais já eram o comportamento do driver.

A recusa é sempre `{"result":"REFUSED","reason":"plano-de-controle-incompleto","problems":[...],
"searched":[flag, env, "<root>/control-plane.json"],"hint":"..."}` com código de saída 2.

---

## 7. Efeito colateral da recusa

O diretório de estado é criado (`os.makedirs`) **antes** da resolução do plano: uma recusa por
plano ainda assim materializa `<root>` vazio **[medido]** (cenário S01b; teste P05). Nenhum
arquivo é gravado dentro dele.

---

## 8. Comportamento na ausência

| Comando | Sem plano | Evidência |
| --- | --- | --- |
| `domain-check` | recusa, `problems=["identificador-nao-resolvido: old_automation_id"]` | S01 / P02 |
| `gate-check` | recusa, idem | S03 / P04 |
| `attest-verify` | recusa, idem | S04 / P04 |
| `attest-write` | recusa, idem | P04 |
| `lock-status` (e os demais 19) | prossegue, código 0, `legacy_locks` vazio | S02 / P03 |

`searched` lista os três caminhos consultados, com `null` onde não havia valor **[medido]**
(teste P02).

---

## 9. Defeito provado e correção delimitada

### 9.1 Prova

Mesmo checkout, mesma trava presente no disco (`travaPresenteNoDisco: true`), dois planos:

| Plano | `domain-check --old-job-disabled` | Código |
| --- | --- | --- |
| `legacyLocks` bem formado | `BLOCKED`, `blockingCount: 1` | 2 |
| `legacyLocks` como string | `CLEAR`, `blockingCount: 0` | 0 |

**[medido]** — cenário S18. Um plano malformado desligava em silêncio a verificação do domínio
anterior: exatamente a classe de fail-open que o patch P1 fechou para o `--raiz`. Entradas
individuais irreconhecíveis também eram descartadas em silêncio (cenário S18b).

### 9.2 Correção

Alteração única em `apply_control_plane` (`tools/qoder_continuity.py`): `legacyLocks` presente
e não-lista, ou com entrada irreconhecível, passa a gerar problema e o driver **recusa**.
Nenhuma outra função foi tocada; nenhum import foi acrescentado.

| | sha256 do driver D | bytes |
| --- | --- | --- |
| antes da K.5 | `ef944e4b11eb061e38ccfd28e906ab2fcc9db87028d8ec47fa6d0462506cc495` | 97.994 |
| depois da K.5 | `96181999300c0e7cc4b0768a921f055ac4d03e1d6e63f94c0078adcd329993c9` | 98.649 |

O driver anterior foi reconstruído byte a byte a partir do atual e o sha256 conferido com o
valor registrado na K.3/K.4 **[medido]** (`reconstrucaoByteExata: true`).

### 9.3 Ciclo TDD

| Passo | Resultado |
| --- | --- |
| RED | suíte nova, 30 casos: 3 falhas — P18 (`0 != 2`, `CLEAR`), P19 (`BLOCKED != REFUSED`), P20 (`0 != 2`, `CLEAR`) |
| GREEN | após a correção: 30/30 |
| Mutação | precedência flag × env invertida em `load_control_plane`: suíte falha (rc 1); restaurado com sha256 idêntico; suíte volta a 30/30 |

A falha vermelha foi por conteúdo (`CLEAR` onde se exigia recusa), não por erro de execução.

---

## 10. Comportamento na corrupção

Corrupção do candidato mais prioritário **não** degrada para um candidato inferior válido: o
driver recusa e informa o caminho culpado **[medido]** (cenários S09, S10; testes P11, P12).
Casos cobertos: JSON malformado, topo não-objeto, arquivo vazio, caminho apontando para um
diretório.

Limitação: `reason` é `plano-de-controle-incompleto` também para corrupção. A distinção está
em `problems` (`plano-ilegivel:` versus `identificador-nao-resolvido:`) **[medido]**.

---

## 11. Comportamento em outra estação e em outro repositório

O plano **não tem campo de identidade**. O driver usa o que encontrar no diretório de estado e
não verifica se o plano pertence a esta estação ou a este repositório.

| Cenário | Comportamento medido | Evidência |
| --- | --- | --- |
| Plano com identificadores de outra estação | aceito; a atestação grava o `oldAutomationId` estrangeiro junto com o `stationIdentity` do host **atual** | S15 / P25 |
| Plano aplicado a outro repositório (`--raiz` distinto) | aceito; a atestação grava o `repositoryIdentity` da outra raiz | S16 / P26 |
| `legacyLocks` com `--raiz` distinto | os caminhos são resolvidos contra a raiz informada: a mesma trava bloqueia numa raiz e não bloqueia na outra | S16 / P27 |
| Plano em outro diretório de estado | não é encontrado; o comando recusa por identificador não resolvido | S17 / P10 |

A confiança está no **diretório de estado**, não no conteúdo do plano. Esta é uma fronteira de
confiança documentada, não um defeito provado: o contrato declarado em P2 não promete
verificação de identidade.

---

## 12. Dependência das suítes homologadas de 18 casos

As duas suítes homologadas (`synthetic_tests.py` e `regression_qoder04.py`, cópias do driver
ativo em `.workspace/logs/qoder-foundation/continuity/`) **não mencionam o plano de controle**
**[medido]**: dependem de `QODER_CONTROL_PLANE` presente por acaso no ambiente. Nenhuma das
duas traz UUID real no código-fonte **[medido]**.

Contra o driver D corrigido, mesmo sandbox:

| Configuração | Sintética | Regressão |
| --- | --- | --- |
| sem plano | 17/18 (falha T15) | 4/18 |
| plano de staging (com identidade real) | 18/18 | 18/18 |
| fixture sintética desta etapa | 18/18 | 17/18 (falha QA-AUTO-07) |
| fixture sintética + `.workspace/tmp/r42/RUN.lock` | 18/18 | 18/18 |

Os números "sem plano" reproduzem exatamente os da Etapa L (17/18 e 4/18) **[medido]**.

Conclusão **[medido]**: a regressão não depende de identidade real — depende do **conteúdo** de
`legacyLocks`. QA-AUTO-07 cria `.workspace/tmp/r42/RUN.lock` e exige `BLOCKED`; um plano que não
declare esse caminho não produz o sinal. Um plano totalmente sintético que declare o caminho
fecha 18/18 nas duas suítes.

**Ressalva aberta**: as cópias ativas continuam depending de variável ambiental. Corrigi-las
exigiria editar arquivos do driver ativo, fora do escopo desta etapa; fica para K.8/K.10 e para
a migração controlada (Etapa M).

---

## 13. Não regressão

| Verificação | Resultado |
| --- | --- |
| Suíte de 42 casos | 42 testes, OK, 1 omitido (CTX-19, linha de base ausente) |
| Contabilidade | 14 testes, OK |
| Worktree (K.4) | 11 testes, OK, 1 omitido (W09 symlink) |
| Runner | 10 testes, OK |
| Runner — modos | 11 testes, OK |
| Contrato do plano (nova) | 30 testes, OK |
| Sintética 18 casos, D anterior × D corrigido, mesmo plano | 18/18 e 18/18 |
| Regressão 18 casos, D anterior × D corrigido, mesmo plano | 17/18 e 17/18, mesma falha QA-AUTO-07 |
| Comparação A × D, 29 cenários | paridade estrutural confirmada |

Total: 118 testes nas seis suítes de continuidade, 0 falhas, 0 erros, 2 omitidos.

Sobre a comparação A × D: a única divergência estrutural entre a execução da K.3 (driver
anterior) e a desta etapa é `attest-verify`, e ela **reaparece entre duas execuções do mesmo
driver corrigido** (1 e 2 chaves divergentes) — é variância de relógio na fronteira de segundo,
não efeito da correção **[medido]**.

---

## 14. Observações medidas e não corrigidas

Nenhuma delas é fail-open provado; são fronteiras do contrato atual.

| # | Observação | Evidência |
| --- | --- | --- |
| O1 | `schema` é declarado pelas fixtures e por nenhuma linha de código: um plano com `schema` desconhecido é aceito | S12 / P28 |
| O2 | O tipo do identificador não é validado: `oldAutomationId: 12345` e `newAutomationId: ["lista"]` entram na atestação | S22 / P29 |
| O3 | Não há vínculo de identidade entre plano e estação/repositório | §11 |
| O4 | `reason` único para corrupção e incompletude | §10 |
| O5 | Recusa por plano ainda cria o diretório de estado | §7 |

O1 e O2 estão codificados como **comportamento documentado** em P28 e P29: se uma etapa futura
endurecer o mecanismo, esses dois testes têm de ser revistos conscientemente.

---

## 15. Fato operacional para a Etapa M

O diretório de estado de produção `.workspace/logs/qoder-foundation/state` **não contém
`control-plane.json`**, e contém uma atestação real (`CONTROL-PLANE-ATTESTATION.json`,
07/12 18:11) **[medido]**. Se o driver D for promovido e executado contra esse estado sem flag
nem variável, os quatro comandos obrigatórios recusam. A migração controlada (Etapa M) precisa
instalar um plano de estação — que é exatamente o artefato que **não** pode ser versionado.

---

## 16. Não comprovado

- Plano ilegível por permissão de arquivo (sem meio de simular nesta estação): **não
  comprovado**. O ramo `OSError` de `read_json` existe no código, mas não foi exercitado.
- Plano em rede ou em caminho com symlink: **não comprovado** (W09 da K.4 segue sem symlink
  nesta estação).
- Comportamento em outra estação real: **não comprovado**; o que foi medido é o comportamento
  do driver diante de um plano com identificadores de outra estação, nesta estação.

---

## 17. Artefatos

Versionáveis, na worktree `f00c` (branch `integration/qoder-continuity`, ainda sem commit):

- `tools/tests/fixtures/control-plane.sintetico.json`
- `tools/tests/test_qoder_continuity_plano_de_controle.py`
- `tools/qoder_continuity.py` (driver D, corrigido)

Evidências em `.workspace/logs/mkt-final-00/` (fora do Git):

- `k5-medicao.json` — 25 cenários medidos contra o driver anterior
- `k5-mutacao.json` — prova de mutação com restauração verificada
- `k5-homolog-18.json` — suítes de 18 casos, driver anterior × corrigido
- `k5-homolog-r42.json` — dependência do conteúdo de `legacyLocks`
- `k5-comparacao-paridade.json` — paridade estrutural A × D

Scripts descartáveis em `.workspace/tmp/mkt-final-00/`: `k5-medicao.py`, `k5-mutacao.py`,
`k5-homolog.py`, `k5-homolog-r42.py`, `k5-comparacao/`, `k5-probe/`, `k5-homolog/`.

---

## 18. Parecer

**GO COM RESSALVAS.**

Entregue: contrato do plano de controle documentado e versionável; fixture sintética própria;
30 testes que configuram explicitamente a dependência e cobrem ausência, corrupção, outra
estação e outro repositório; um defeito fail-open provado e corrigido com ciclo red-green e
prova de mutação; nenhuma regressão nas 118 asserções das seis suítes nem na comparação A × D
de 29 cenários.

Ressalvas:

1. As cópias ativas das suítes de 18 casos continuam dependendo de `QODER_CONTROL_PLANE` no
   ambiente; não foram tocadas por serem arquivos do driver ativo.
2. O plano de estação que a Etapa M precisa **não existe** nesta estação e não pode ser
   versionado — a migração precisa de uma decisão do titular sobre como instalá-lo.
3. O1 (schema não validado) e O2 (tipo do identificador não validado) permanecem abertos.
4. Permissão de arquivo e symlink seguem não comprovados nesta estação.

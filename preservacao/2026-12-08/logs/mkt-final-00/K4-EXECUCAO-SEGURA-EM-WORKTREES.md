# K.4 — Execução segura em worktrees (MKT-FINAL-00B, T-005)

Data de execução: 2026-12-08 (UTC). Estação `ESCRITORIO`.
`<RAIZ>` desta estação: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
Worktree de trabalho: `<RAIZ>/.workspace/worktrees/f00c`, branch `integration/qoder-continuity`.

Rótulos usados: **[medido]** = saída de comando lida nesta sessão; **[lido]** = texto de
arquivo lido; **[declarado]** = afirmação de artefato, não reverificada aqui;
**[deduzido]** = inferência minha, não medição; **[não comprovado]** = lacuna.

---

## 1. Escopo e o que esta etapa não podia fazer

A K.4 pede que as suítes de continuidade executem a partir de uma worktree **sem** que a
validação F22 (`raiz-operacional-duplicada`) seja removida ou enfraquecida, e que os dez
cenários mínimos sejam cobertos com evidência, sem tocar estado operacional real.

Proibição explícita do prompt, respeitada: **"Não resolver o problema removendo a validação de
F22"**. O driver candidato **D** não foi alterado nesta etapa — sha256
`ef944e4b11eb061e38ccfd28e906ab2fcc9db87028d8ec47fa6d0462506cc495` (97994 B), idêntico antes e
depois de todas as execuções **[medido]**. A correção é no *harness* de teste.

---

## 2. Defeito medido e causa raiz

**Causa raiz [lido + medido]:** `tools/tests/test_qoder_continuity.py` resolvia a base de
temporários por `find_repo_root(HERE)`, que sobe até o ancestral `.git` mais próximo. Num
checkout principal `.git` é **diretório**; numa worktree linked `.git` é **arquivo** com
`gitdir: <principal>/.git/worktrees/<nome>`. Como `os.path.exists` é verdadeiro nos dois casos,
a resolução devolvia a **própria worktree**, e a base de temporários virava
`<RAIZ>/.workspace/worktrees/f00c/.workspace/tmp/qoder-continuity-tests` — exatamente a
assinatura `.workspace/worktrees/<x>/.workspace/` que F22 recusa.

O efeito tinha duas metades, e a segunda é a mais grave:

1. os testes eram recusados pelo driver, e
2. **a própria suíte materializava a árvore duplicada que F22 existe para impedir.** O resíduo
   `.workspace/worktrees/f00c/.workspace/tmp/ctx-*.{json,txt}` (14 arquivos) encontrado no
   início desta etapa é o rastro disso **[medido]**.

**Medição do "antes", feita nesta sessão** (`k4-antes.py`, mutação com restauração verificada):

| | total | passed | failed | errors | skipped | exit | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| suíte de 42 casos, TMPBASE pelo ancestral `.git` | 42 | 6 | **34** | 0 | 2 | 1 | REPROVADO |

**32 das 34 falhas** trazem `raiz-operacional-duplicada` no detalhe registrado pelo runner
**[medido]**. As outras duas (`test_h11_evento_duplicado_divergente_recusado` e
`test_h14_evidencia_modificada_apos_registro`) registram apenas `AssertionError: 2 != 0`:
o runner grava `tipo: valor` e essas asserções não têm mensagem, então a causa delas **não
está no relatório**. Atribuí-las a F22 seria **[deduzido]** (rc 2 é recusa), não medição.

---

## 3. Correção aplicada

Todas as alterações estão em `tools/tests/test_qoder_continuity.py` (harness), sha256 final
`6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` (74249 B).

1. **`main_checkout_root(start)`** — resolução por filesystem puro: `.git` diretório → o
   próprio diretório; `.git` arquivo → lê `gitdir:` e, se o diretório pai do gitdir é
   `worktrees`, devolve o checkout principal (`dirname` três níveis acima do gitdir).
   Não usa Git de propósito: as fixtures sintéticas destes testes imitam uma worktree sem
   serem uma, e o Git as interpretaria como o repositório real acima delas.
2. **`validar_tmpbase(caminho, main)`** — recusa (ValueError) base fora de `<main>/.workspace/`
   e base com assinatura de árvore duplicada. Passou a ser aplicada na carga do módulo, de modo
   que uma base errada não seja usada em silêncio.
3. **`TMPBASE = validar_tmpbase(<MAIN>/.workspace/tmp/qoder-continuity-tests, MAIN)`**.
4. **CTX-03** (`caminho de outra estação`) passou a resolver em `MAIN`.
5. **`QODER_CTX_REPORT` relativo** passou a resolver em `MAIN`. Medido: o manifesto
   `k4-manifest-relativo.json` (29188 B) apareceu sob `<RAIZ>/.workspace/logs/mkt-final-00/` e
   **não** sob a worktree **[medido]**.
6. **Manifesto** passou a registrar `raizPrincipal` e `baseDeTemporarios` além de `raiz`.

### Separação A/B/C/D exigida pela etapa

| | o que é | onde mora | verificado por |
| --- | --- | --- | --- |
| A | localização do módulo testado | `tools/qoder_continuity.py` ao lado da suíte | `CANDIDATE` (baseado em `HERE`) |
| B | arquivos temporários de teste | `<MAIN>/.workspace/tmp/qoder-continuity-tests` | `validar_tmpbase`, W06 |
| C | raiz operacional legítima | `--raiz`/`--root` do driver, no checkout principal | W01, W02, W05 |
| D | evidências | `<MAIN>/.workspace/logs/mkt-final-00/` | manifesto e relatórios do runner |

---

## 4. Ciclo TDD

| passo | medição |
| --- | --- |
| RED (antes da correção) | 7 falhas + 1 skip em `test_qoder_continuity_worktree` **[medido]** |
| motivo das falhas | `main_checkout_root` e `validar_tmpbase` ausentes — falha de asserção, não erro de sintaxe |
| GREEN | 10 ok + 1 skip (W09) **[medido]** |
| mutação M-K4-01 | TMPBASE revertido ao ancestral `.git` → 5 testes acusam (W01, W02, W04, W05, W06) **[medido]** |
| restauração | sha256 `6521341c…` idêntico ao original; controle pós-restauração `rc=0` **[medido]** |

A mutação prova que os testes detectam o defeito e não apenas acompanham a implementação.

---

## 5. Os cenários mínimos (W01–W11)

Suíte nova: `tools/tests/test_qoder_continuity_worktree.py`, sha256
`ca18eded5de05138a5114098e1e947cbd85872cfa6d9a37f42c2cbbf82da4d5a` (20941 B).
Execução pelo runner: 11 testes, 10 passaram, 0 falharam, 0 erros, **1 skip obrigatório**,
exit 2, verdict `INCOMPLETO` **[medido]**.

| id | cenário | classe | resultado medido |
| --- | --- | --- | --- |
| W01 | checkout principal | REAL | resolução devolve o próprio checkout; `lock-acquire` → `ACQUIRED` |
| W02 | worktree | REAL | resolve no checkout principal; nenhuma `.workspace` criada dentro da worktree |
| W03 | subdiretório | REAL | profundidades distintas (worktree e principal) convergem para o principal |
| W04 | caminho com espaços | REAL | espaço e cedilha no checkout e na worktree; `ACQUIRED` |
| W05 | raiz operacional explícita | REAL | cwd na worktree + `--raiz` explícita → trava no principal |
| W06 | diretório temporário inválido | REAL | `validar_tmpbase` rejeita temp do sistema, worktree interna e pasta irmã |
| W07 | tentativa de `.workspace` duplicada | REAL | `REFUSED`/`raiz-operacional-duplicada` direto e por `..`; nada materializado |
| W08 | junction | REAL | junction para a worktree não esconde a assinatura; `REFUSED`; nada materializado |
| W09 | symlink | **NAO_COMPROVADO** | **não exercitável nesta estação** — ver §8 |
| W10 | caminho fora da raiz | REAL | a suíte rejeita; o driver **não** confina (registrado, não endossado) |
| W11 | concordância com Git | REAL | `git rev-parse --git-common-dir` concorda com a resolução por filesystem |

W11 não estava na lista mínima; foi acrescentado porque o resolutor é filesystem puro e
precisava de contraprova externa no ambiente real.

---

## 6. Medições de integração (todas a partir da worktree f00c, via runner)

| suíte | modo | total | passed | failed | errors | skipped | exit | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `test_qoder_continuity_worktree` | regressão | 11 | 10 | 0 | 0 | 1 | 2 | INCOMPLETO |
| `test_qoder_continuity_contabilidade` | regressão | 14 | 14 | 0 | 0 | 0 | 0 | APROVADO |
| `test_continuity_runner` (K.2) | regressão | 10 | 10 | 0 | 0 | 0 | 0 | APROVADO |
| `test_continuity_runner_modos` (K.3) | regressão | 11 | 11 | 0 | 0 | 0 | 0 | APROVADO |
| suíte de 42 casos, sem linha de base | regressão | 42 | 41 | 0 | 0 | 1 | 2 | INCOMPLETO |
| suíte de 42 casos, base = A, alvo = D | homologação | 42 | 42 | 0 | 0 | 0 | 0 | APROVADO |

**88 testes distintos; 0 falhas; 0 erros.** Nenhuma execução apresentou recusa por
`raiz-operacional-duplicada` **[medido]**.

Os dois skips obrigatórios têm causas distintas e nenhuma é defeito do mecanismo:

* `test_w09_symlink` — limitação de privilégio da estação (§8);
* `test_ctx19_equivalencia` — linha de base ausente, que é o comportamento contratual
  introduzido na K.3; com base informada o caso roda e passa.

### Efeito colateral medido, não previsto

`test_ctx14_junction_fora_da_raiz` **deixou de pular** e passou a passar: com a base de
temporários no checkout principal, o cenário de junção que escapa da raiz passou a ser
exercitado de verdade, e o driver recusa a evidência por trás da junção
(`evidencia-fora-da-raiz-ou-ausente`) **[medido]**. Antes desta etapa esse caso era
registrado como `NAO_COMPROVADO` com skip — ou seja, a K.4 converteu uma lacuna em medição.

---

## 7. Resíduo da K.2 fechado

A K.2 deixou em aberto o ramo "tudo verde → exit 0", que nunca tinha sido medido. **Foi medido
agora**: suíte de 42 casos em modo `homologacao`, `--baseline` = driver A
(`qf.py`, sha256 `6f06639a…`), `--target` = driver D (`qoder_continuity.py`, sha256
`ef944e4b…`) → **42/42, 0 skips, exitCode 0, verdict APROVADO** **[medido]**.

Dois mecanismos independentes concordam sobre o mesmo resultado:

* `continuity_runner.py` → `exitCode 0`, `verdict APROVADO`;
* execução direta da suíte (`__main__` próprio, com `sys.exit`) → `EXIT_SUITE=0`.

O manifesto por caso (`k4-manifest-relativo.json`) registra 42 casos, 42 testes executados,
42 aprovados, e a classificação `REAL 37 / SIMULACAO 4 / ESTATICA 0 / NAO_COMPROVADO 1` — o
caso não comprovado é **CTX-08** (o driver não revalida `head` contra o Git; lacuna já
registrada desde a QODER-05) **[medido]**.

### Ressalva obrigatória sobre o que 42/42 não prova

O registro de CTX-19 contém a frase `suítesHomologadas: "18/18 sintética + 18/18 regressão nos
dois módulos (execução separada, evidências g3-*.txt)"`. Isso é **[declarado]** dentro do
artefato: as duas suítes de 18 casos **não foram reexecutadas na K.4** e não são afirmadas
aqui. Além disso, CTX-19 compara **5 comandos**, não a interface inteira — a classificação dos
23 subcomandos está na K.3 e continua valendo. Um 42/42 verde **não** é equivalência integral.

---

## 8. Não comprovado

**W09 (symlink) não é exercitável nesta estação.** Medido de duas formas:

* `os.symlink` → `OSError: [WinError 1314] O cliente não tem o privilégio necessário`;
* `CreateSymbolicLinkW` com `SYMBOLIC_LINK_FLAG_ALLOW_UNPRIVILEGED_CREATE` (0x2) →
  retorno 1280, `erroWin32 1314`.

O Developer Mode está desligado, então não há symlink sem privilégio. O cenário é registrado
como `NAO_COMPROVADO` e o teste **pula** — nunca é aprovado. Como a suíte não declara testes
opcionais, o skip é de teste obrigatório e o runner devolve `INCOMPLETO` (exit 2). **Isto
bloqueia homologação integral da suíte K.4 até que uma estação com privilégio de symlink a
execute.** A equivalência entre symlink e junction é **[deduzido]**, não medição: o que foi
medido é que `os.path.realpath` resolve a junction para o alvo e que a guarda de F22 opera
sobre o caminho resolvido.

**Confinamento de `--root` fora do projeto:** o driver não confina; W10 mediu
`lock-acquire` aceitando um `--root` fora da raiz do projeto sintético. Isso é regra de
política do AGENTS.md, não deste mecanismo — está registrado no próprio cenário, sem endosso.

---

## 9. Isolamento do estado operacional real

* Nenhum arquivo sob `<RAIZ>/.workspace/logs/qoder-foundation` foi modificado hoje após 15:00
  local (janela das execuções) **[medido]**.
* `CURRENT-STATE.json` e `CURRENT-STATE.json.prev` reais existem e não foram tocados.
* Nenhum `RUN.lock` foi criado fora das worktrees.
* `<RAIZ>/.workspace/tmp/qoder-continuity-tests` terminou **vazia** — as fixtures são removidas
  no `tearDown` **[medido]**.
* Resíduo remanescente **dentro** da worktree f00c (criado antes da correção, e pela execução
  RED): `.workspace/tmp/ctx-*.{json,txt}` (14 arquivos), `.workspace/tmp/mkt-final-00/`
  (1 arquivo) e o diretório vazio `.workspace/tmp/qoder-continuity-tests`. É descartável e
  está na lista de limpeza da missão. **Não** remover `.workspace/devlogs/` (19 arquivos
  rastreados na branch) **[medido]**.

---

## 10. Artefatos

| arquivo | bytes | sha256 |
| --- | --- | --- |
| `tools/tests/test_qoder_continuity.py` (modificado) | 74249 | `6521341ccc774be51abc36e257fbb31aa70799de903df4f2efe5fd9ee19e0eb8` |
| `tools/tests/test_qoder_continuity_worktree.py` (novo) | 20941 | `ca18eded5de05138a5114098e1e947cbd85872cfa6d9a37f42c2cbbf82da4d5a` |
| `tools/qoder_continuity.py` (D, **inalterado**) | 97994 | `ef944e4b11eb061e38ccfd28e906ab2fcc9db87028d8ec47fa6d0462506cc495` |
| `.workspace/tmp/mkt-final-00/k4-mutacao.py` | 2736 | `58fcbd7a2b6e69989d51b8bbbc251155367bfb350b46dca6fda4745ea2b640d5` |
| `.workspace/tmp/mkt-final-00/k4-mutacao.json` | 1010 | `4f3b01cd9807f7153d5ae0827eabca797d99058d8bf1b200338f439618961524` |
| `.workspace/tmp/mkt-final-00/k4-antes.py` | 2991 | `1282731308beef06daac5fee57235ba5e9d641bae28d73496827d3774908005b` |
| `.workspace/tmp/mkt-final-00/k4-antes.json` | 2046 | `3dfc763a7c6bebad1e82d785eb96db18bcc6ada2b0ebe0ef7578fc9a38118d93` |
| `.workspace/logs/mkt-final-00/k4-suite-worktree.json` | 2159 | relatório do runner (W01–W11) |
| `.workspace/logs/mkt-final-00/k4-suite42-sem-base.json` | 5748 | 42/41/0/1, exit 2 |
| `.workspace/logs/mkt-final-00/k4-suite42-homologacao-com-base.json` | 6003 | 42/42, exit 0 |
| `.workspace/logs/mkt-final-00/k4-suite42-antes-da-correcao.json` | 31669 | `3fdd8cc6df8dd6466fc21ddfad7ed899edfb5b93f9e7ae88daa8ecddb0175701` — 42/6/34/2, exit 1 |
| `.workspace/logs/mkt-final-00/k4-manifest-relativo.json` | 29188 | manifesto por caso, 42 casos |
| `.workspace/logs/mkt-final-00/k4-test_qoder_continuity_contabilidade.json` | 2335 | 14/14 |
| `.workspace/logs/mkt-final-00/k4-test_continuity_runner.json` | 1972 | 10/10 |
| `.workspace/logs/mkt-final-00/k4-test_continuity_runner_modos.json` | 2195 | 11/11 |

Sondas descartáveis **removidas nesta etapa**: `.workspace/tmp/k4-probe/` (`probe_junction.py`,
`probe_symlink.py` e seus diretórios-alvo). O diretório não existe mais **[medido]**.

---

## 11. Estado de D

D **permanece não homologada**. O que a K.4 fez foi remover um obstáculo de execução que
impedia a medição, não uma aprovação:

* 34 falhas por `raiz-operacional-duplicada` → **0**;
* o ramo "tudo verde → exit 0" da K.2 → **medido**;
* `CTX-14` (junction escapando da raiz) → deixou de ser lacuna, **passa**;
* **W09 (symlink) continua não exercitado** e bloqueia homologação integral da suíte K.4;
* K.5 (contrato do plano de controle), K.6 (confinamento junction/symlink em 8 cenários) e
  K.7 (Q06-F01 em 10 pontos) seguem abertas.

**Parecer da K.4: GO COM RESSALVA.** A ressalva é única e nomeada: W09 não exercitado por
privilégio da estação. Ela não é contornável nesta máquina e não foi contornada.

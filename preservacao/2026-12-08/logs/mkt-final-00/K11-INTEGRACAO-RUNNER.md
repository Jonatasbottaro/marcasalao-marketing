# K.11 — Integração das suítes de continuidade ao runner oficial

Missão MKT-FINAL-00B, tarefa T-012. Estação Windows (`os.name = nt`), Python 3.15.2,
branch `integration/qoder-continuity`, base `6568f5f`, worktree
`<RAIZ>/.workspace/worktrees/f00c`. Data do run: 08/12/2026. Nenhuma escrita abaixo do
`<RAIZ>` do checkout principal; **nada commitado, nada enviado**.

## 1. O problema, medido antes de mexer

`tools/run_tests.py` é **partição fechada**: todo módulo presente em `tools/tests/` precisa
estar em `FAST_MODULES` ou `RENDER_MODULES`. Um módulo órfão não é pulado — derruba o runner.

Estado **antes** desta etapa **[medido, `.workspace/logs/mkt-final-00/k11/`]**:

| prova | resultado |
| --- | --- |
| `python tools/run_tests.py --fast --json` | **exit 2**, stdout **vazio** (`fast-antes.stdout.txt` = 0 bytes), stderr listando **11 módulos sem classificação** (`fast-antes.stderr.txt`) |
| `python -m unittest tools/tests/test_run_tests.py` | **2 falhas + 2 erros** (`contrato-modulo-antes.txt`): `test_01` exige `unclassified == []`; `test_29` exige `present == fast ∪ render` |
| `partition_modules('.')` | smoke 30 / fast 34 / render 25 / **unclassified 11** |

Ou seja: as 11 suítes da continuidade, criadas nas etapas K.1–K.10, eram **invisíveis ao gate
oficial** — e pior, enquanto não classificadas, o próprio runner oficial não rodava. O gate 8 de
`tools/release_check.py` chama `run_tests.py --fast --json` (`release_check.py:26,247-249`), então
a árvore reprovava por erro de uso, não por contrato.

## 2. Decisão por suíte

Critério de escolha do grupo é o que o próprio `run_tests.py` declara no docstring e o que a
lista `HEAVY_CONTRACT_MODULES` usa na prática: **mecanismo** (sandbox Git completo, ponte
Node/MCP, servidor HTTP local) e dominação de tempo, não a duração bruta.

Varredura das 11 suítes **[lido]**: nenhuma invoca FFmpeg/FFprobe, nenhuma usa
`http.server`/`socketserver`, nenhuma sobe Node; as chamadas a `git` são só de leitura
(`rev-parse`, `cat-file -t`, `status --porcelain`). Referência de custo do grupo pesado existente:
`test_release_audit` — 27 casos em **121,0 s** **[medido]**.

Medida isolada por módulo, exatamente como a CI faz (`python -m unittest tools/tests/<mod>.py`,
cwd = worktree, `PYTHONUTF8=1`) **[medido 08/12, reexecutado após as edições de doc]**:

| suíte | casos | dur. | grupo | no smoke? | justificativa |
| --- | --- | --- | --- | --- | --- |
| `test_qoder_continuity` | 42 | 20,1 s | FAST | sim | núcleo do driver; 1 skip condicional |
| `test_qoder_continuity_clone_limpo` | 14 | 2,8 s | FAST | sim | inicialização em clone limpo (§2–§4) |
| `test_qoder_continuity_confinamento` | 18 | 3,6 s | FAST | sim | raiz e confinamento (§3); 2 skips |
| `test_qoder_continuity_contabilidade` | 14 | 9,1 s | FAST | sim | circuit breaker (§9) |
| `test_qoder_continuity_higiene` | 7 | 1,9 s | FAST | sim | ausência de resíduo por caso |
| `test_qoder_continuity_plano_de_controle` | 30 | 6,8 s | FAST | sim | precedência e recusa (§4) |
| `test_qoder_continuity_q06f01` | 18 | 8,2 s | FAST | sim | declaração × medição (§10) |
| `test_qoder_continuity_worktree` | 11 | 2,1 s | FAST | sim | worktree não vira raiz; 1 skip |
| `test_continuity_schemas` | 14 | 4,0 s | FAST | sim | conformidade dos 9 schemas + validador não-vazio |
| `test_continuity_runner` | 10 | 2,9 s | FAST | sim | exit codes e invariantes do runner (§14.2) |
| `test_continuity_runner_modos` | 11 | 3,0 s | FAST | sim | modos regressao/comparativa/homologacao/diagnostico |
| **somatório (11)** | **189** | **64,5 s** | — | — | máx. de um módulo: 20,1 s |

**Nenhuma entrou em `HEAVY_CONTRACT_MODULES`**, que permanece as mesmas 4 entradas. Todas entraram
em `FAST_MODULES`, logo todas aparecem em `SMOKE_MODULES = FAST − HEAVY` — ficam visíveis ao loop
rápido de dev **e** ao gate oficial.

## 3. Verde, medido

| prova | depois |
| --- | --- |
| `partition_modules('.')` | **smoke 41 / fast 45 / render 25 / unclassified 0 / absent 0** |
| `python -m unittest tools/tests/test_run_tests.py` | **47/47 OK**, `Ran 47 tests in 3.447s` (`contrato-modulo-depois.txt`) |
| `python tools/run_tests.py --smoke --json` | **exit 0**, `ok: true`, 41 módulos, **650 casos: 643 aprovados, 0 falhas, 0 erros, 7 pulados**, **151,186 s** (`smoke-depois.json`) |
| `python tools/run_tests.py --fast --json` | exit 1, 45 módulos, 703 casos (690 ok, **0 falhas, 5 erros**, 8 pulados), 292,8 s (`fast-depois.json`) |
| `archivesGuard` | `filesBefore 0`, `restored []`, `discarded []`, `ok: true` nas duas faixas |

Os 5 erros de `--fast` são **todos** em `test_studio_connections` e se reproduzem com o módulo
isolado, sem relação com a classificação: `platform/dist` e as dependências de Node ausentes nesta
estação **[medido]**. Por isso a prova de banda desta etapa é `--smoke` (exit 0), e `--fast` é
reportado como estado da estação, não como qualidade do código.

## 4. Contrato de contagem atualizado com causa

`test_run_tests.py::test_31_fast_preserva_33_modulos_e_smoke_29` fixava fast 33 / smoke 29 — já
defasado da própria base, que media 34/30. Renomeada, seguindo o precedente da casa (N-001 01/12,
N-003 02/12, I-016 04/12):

`test_31_fast_preserva_45_modulos_e_smoke_41`, com comentário datando a causa (as 11 suítes de
continuidade classificadas em `FAST_MODULES`; partição fechada ⇒ exit 2; gate 8 de
`release_check.py`) e apontando este relatório.

## 5. Documentação sincronizada

| arquivo | alteração |
| --- | --- |
| `docs/continuidade/CONTRATO-CONTINUIDADE.md` | nova §16.1 "Registro no runner oficial da fábrica": racional do registro, critério de exclusão de HEAVY, custos medidos e a tabela de bandas com as três linhas medidas |
| `docs/continuidade/INVENTARIO-VERSIONAVEL.md` | §4 reescrito: varredura estrita sobre os **28** arquivos, tabela de vereditos (3 falsos positivos do próprio detector + 2 vazamentos reais corrigidos), lista derivada por `git status` em vez de literal de máquina |
| `docs/continuidade/README.md` | peça nova: runner oficial da fábrica, com pointer à §16.1 |
| `docs/operacao/QODER-RUNBOOK.md` | P2: linha do runner oficial com a nota "partição fechada ⇒ módulo não classificado derruba o runner com exit 2 e reprova o gate 8" |
| `docs/arquitetura-fabrica.md` | §5.1 matriz 41/45/25/70 + dois parágrafos datados (causa, critério de HEAVY, deriva pré-existente); linhas 426–429 do bloco de comandos corrigidos para 41/45/25/70 |
| `docs/guia-operacional-titular.md` | bloco de comandos e tabela §4.1: 41/45/25/70 e os tempos medidos nesta estação no lugar dos números da Etapa 13.1 (base `276ee41`, nunca reexecutados) |
| `docs/migracao-hyperframes/INVENTARIO-FUNCIONAL.md` | linha §6 "(25/29/22/51)" → "(41/45/25/70, medido 08/12/2026)" |
| `docs/contexto/ESTADO-ATUAL.md` | seção nova no topo registrando K.10 + K.11 com o RED→GREEN, as bandas e a banda da estação |

## 6. Correções de registro feitas por esta etapa

- **Contagem do manifesto: 26 → 28.** A etapa K.10 afirmou "26 arquivos do manifesto". Medido com
  `git status --porcelain --untracked-files=all`: **28** (11 suítes + 9 schemas + 4
  `docs/continuidade/` + 2 módulos + 1 fixture + 1 `docs/operacao/QODER-RUNBOOK.md`). Os 26 são
  subproduto de um corte que omitiu as suítes do runner. Corrigido em §4 do inventário.
- **Premissa refutada: "existem suítes fora do `tools/tests/` invisíveis ao runner".** Havia a
  suspeita de módulos de teste da continuidade morando fora do diretório escaneado. Medido:
  `partition_modules('.')` devolve **unclassified 0 / absent 0**, e `tools/continuity_tests/` **não
  existe** nesta árvore. As 11 suítes estão todas em `tools/tests/` (o único diretório escaneado por
  `tests_dir()`), então não há suíte de infraestrutura de continuidade fora do gate. Registrado
  porque a premissa era falsa, não porque "ficou tudo bem".
- **Deriva pré-existente de doc × código.** A matriz de §5.1 dizia 25/29/22/51 quando a base já
  media 30/34/25 em `6568f5f`. Não foi herdada: os números vivos foram reescritos com a medição
  desta etapa. Registros **datados** de auditorias anteriores (`docs/auditorias/*`,
  `docs/contexto/HANDOFF.md`, seções históricas de `ESTADO-ATUAL.md`) foram **preservados** como
  estão — são medições de suas próprias bases.
- **Desvio de raiz das evidências.** As provas de K.11 foram escritas primeiro em
  `.workspace/worktrees/f00c/.workspace/tmp/k11/` — o `.workspace/` aninhado que o runbook P2
  documenta e que morreria com a worktree. Movidas para
  `<RAIZ>/.workspace/logs/mkt-final-00/k11/` (9 arquivos, conteúdo conferido) e o diretório
  aninhado ficou vazio **[medido]**.

## 7. Visibilidade na CI sem tocar workflow

`git status --short -- .github` **vazio [medido]**. As suítes ficam visíveis por dois caminhos que
já existem em `local-render-validation.yml`:

1. o gate 8 de `release_check.py` (`--skip-ts --json`, linha 140), que agora executa os 45 módulos;
2. o laço `for test_file in tools/tests/test*.py` (linhas 178+) com `REQUIRE_RENDER='1'`, que
   descobre os arquivos por glob — já os executava, mas sem a partição válida o runner oficial
   falhava antes.

## 8. Ressalvas

- **R1 — nada commitado.** 8 arquivos versionados modificados + os não rastreados da continuidade
  continuam na worktree. Autorização de commit local é do titular; a §3 da missão autoriza commits
  **condicionais** nas branches já autorizadas, e nada aqui foi commitado por decisão própria.
- **R2 — `--fast` desta estação não é verde.** 5 erros de ambiente em `test_studio_connections`;
  `test_editorial_qa` 1 falha; `test_studio_mcp` 0 casos coletados. Reproduzidos isoladamente,
  anteriores a esta etapa. A asserção de banda desta etapa é `--smoke` (exit 0) + o contrato 47/47.
- **R3 — durações são de estação com FFmpeg portátil e Node ausente.** Os 151,2 s de `--smoke` e
  os 64,5 s das 11 suítes valem para esta máquina; a banda de CI é outra medição.
- **R4 — `--render` não foi reexecutado** nesta etapa (25 módulos inalterados, ~43 min). A faixa
  mudou de 22 para 25 na base, não por esta etapa.
- **R5 — M0 do plano de migração continua aberto.** `MIGRACAO-E-ROLLBACK.md` exige 3 runs limpos e
  há 1; classificação no runner oficial não é evidência de migração.

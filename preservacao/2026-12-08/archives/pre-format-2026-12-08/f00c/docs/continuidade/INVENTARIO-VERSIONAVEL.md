# Inventário versionável × estado de estação

Separa o que **deve** estar no Git (e portanto existe em qualquer estação depois de um `git pull`)
do que **não pode** estar (porque é concreto de uma máquina, de uma execução ou contém segredo).
A lista é o contrato de portabilidade: se um artefato precisa existir em outra estação e só está em
`.workspace/`, ele está no lugar errado.

## 1. Pergunta-guia

| teste | se sim |
| --- | --- |
| Serve para *reconstruir* o mecanismo do zero em um clone limpo? | versionável |
| Muda a cada execução, a cada run, a cada sessão? | **não** versionável |
| Identifica uma máquina, um job, uma sessão, um workspace concretos? | **não** versionável |
| Pode abrir acesso, crédito ou publicação? (token, segredo, credencial) | **jamais** versionável |
| É evidência bruta de um run passado? | não versionável; o que se versiona é a **conclusão** documentada |

Caso ambíguo: uma evidência que precisa existir em outra estação. Nesse caso ela vira **documento
conclusivo** versionado (com as marcas [lido]/[medido]), e o log bruto que a sustentou continua fora
do Git. Cópia manual de pasta entre máquinas não é alternativa — o alinhamento é por Git.

## 2. Árvore versionável (manifesto aprovado por inspeção)

### 2.1 Código

| caminho | papel |
| --- | --- |
| `tools/qoder_continuity.py` | driver de continuidade portável (contrato §2–§13) |
| `tools/continuity_runner.py` | runner de suítes: modos, exit codes, relatório conforme schema |

### 2.2 Schemas (`schemas/`, draft-07, subset autovalidável)

| caminho | documento modelado |
| --- | --- |
| `qoder-foundation-state.schema.json` | `CURRENT-STATE.json` |
| `qoder-foundation-backlog.schema.json` | `BACKLOG.json` |
| `qoder-foundation-blockers.schema.json` | `BLOCKERS.json` |
| `qoder-foundation-attestation.schema.json` | `CONTROL-PLANE-ATTESTATION.json` |
| `qoder-foundation-attestation-revocation.schema.json` | `CONTROL-PLANE-ATTESTATION.revoked.json` |
| `qoder-foundation-history.schema.json` | linha de `RUN-HISTORY.jsonl` |
| `qoder-foundation-runlock.schema.json` | `RUN.lock` (texto `chave: valor`, 7 chaves) |
| `qoder-foundation-control-plane.schema.json` | `control-plane.json` da estação |
| `qoder-continuity-runner-report.schema.json` | relatório do runner |

As schemas **não** exigem `jsonschema`: a suíte que as confere embute um sub-validador do subset
usado **[lido: `tools/tests/test_continuity_schemas.py`, conjunto `PALAVRAS_USADAS`]**. Motivo: a estação limpa
onde o mecanismo tem de inicializar não tem essa biblioteca **[medido: `ModuleNotFoundError`]**.

### 2.3 Fixtures sintéticas

| caminho | papel |
| --- | --- |
| `tools/tests/fixtures/control-plane.sintetico.json` | plano de controle de teste; IDs prefixados `SINTETICO-` **[medido: suíte `s05`]** |

### 2.4 Suítes de contrato

| caminho | contrato ancorado |
| --- | --- |
| `tools/tests/test_qoder_continuity.py` | núcleo do driver |
| `tools/tests/test_qoder_continuity_confinamento.py` | raiz e confinamento (§3) |
| `tools/tests/test_qoder_continuity_worktree.py` | worktree não vira raiz |
| `tools/tests/test_qoder_continuity_plano_de_controle.py` | precedência e recusa (§4) |
| `tools/tests/test_qoder_continuity_contabilidade.py` | circuit breaker (§9) |
| `tools/tests/test_qoder_continuity_q06f01.py` | declaração × medição (§10) |
| `tools/tests/test_qoder_continuity_higiene.py` | ausência de resíduo por caso |
| `tools/tests/test_qoder_continuity_clone_limpo.py` | inicialização em clone limpo (§2–§4) |
| `tools/tests/test_continuity_schemas.py` | conformidade dos documentos + validador não-vazio |
| `tools/tests/test_continuity_runner.py` | exit codes e invariantes do runner (§14.2) |
| `tools/tests/test_continuity_runner_modos.py` | modos do runner |
| `tools/tests/test_qoder_continuity_posse.py` | posse da trava é o par `(sessionId, runId)` em `lock-heartbeat`/`lock-release` (§7; 6 casos, Etapa L) |
| `tools/tests/test_qoder_continuity_mutua.py` | exclusão mútua da trava sob processos concorrentes, incluindo a reivindicação órfã e a evidência preservada (§7; 5 casos, Etapa L) |

### 2.5 Documentação

| caminho | conteúdo |
| --- | --- |
| `docs/continuidade/README.md` | índice da família |
| `docs/continuidade/CONTRATO-CONTINUIDADE.md` | contrato técnico |
| `docs/continuidade/INVENTARIO-VERSIONAVEL.md` | este arquivo |
| `docs/continuidade/MIGRACAO-E-ROLLBACK.md` | migrar e reverter |
| `docs/operacao/QODER-RUNBOOK.md` | operação em qualquer estação |

## 3. Nunca versionável (estado de estação / estado de execução)

Raiz de referência: `<RAIZ>` = saída de `git rev-parse --show-toplevel` do **checkout principal**.

| caminho | o que é | por quê fica fora |
| --- | --- | --- |
| `<RAIZ>/.workspace/logs/qoder-foundation/state/BACKLOG.json` (+`.prev`) | backlog real | estado de execução; muda a cada transição |
| `…/state/CURRENT-STATE.json` (+`.prev`, `current-state.payload.json`) | checkpoint real | posse de run concreto (`ownerSessionId`) |
| `…/state/BLOCKERS.json` (+`.prev`) | bloqueios e circuito medidos | estado de execução |
| `…/state/CONTROL-PLANE-ATTESTATION.json` (+`.prev`) | atestação viva | UUID de job + sessão do supervisor + host |
| `…/state/RUN-HISTORY.jsonl` | histórico real | linhas com session/run IDs medidos |
| `…/state/HANDOFF.md` | handoff do último run | dado **não confiável**; transitório |
| `…/state/RUN.lock`, `RUN.lock.guard` | trava viva e guarda de SO | lock; `host` embute hostname e caminho absoluto |
| `<RAIZ>/.workspace/tmp/qoder02/RUN.lock` | trava do **driver legado** | idem; e é a trava que o runbook ensina a procurar |
| `<RAIZ>/.workspace/logs/qoder-foundation/runs/` | logs brutos de run | evidência transitória |
| `<RAIZ>/.workspace/logs/qoder-foundation/continuity/` | mecanismo **A** (produção ativa) | predecessor; não se versiona duplicado funcional |
| `…/continuity/regression-qoder04-results.json`, `synthetic-results.json` | saídas de teste | resultado de execução, não contrato |
| `…/continuity/build_candidate.py`, `regression_qoder04.py`, `synthetic_tests.py` | scripts de bancada | ferramentas de transição da missão |
| `<RAIZ>/.workspace/logs/qoder-context/staging/` | staging da derivação | cópia intermediária |
| `<RAIZ>/.workspace/worktrees/*` | worktrees auxiliares | área de trabalho local |
| `<RAIZ>/.workspace/clones/*` | clones auxiliares | área de trabalho local |
| `<RAIZ>/.workspace/tmp/qoder-continuity-tests/` | `TMPBASE` das suítes | resíduo de teste (deve ficar **vazio** ao fim) |
| `<RAIZ>/.workspace/tmp/<tarefa>/` | patches, baselines, fixtures descartáveis, downloads | temporário |
| `<RAIZ>/.workspace/tools/<ferramenta>/` | ferramenta portátil baixada | binário externo, registrado em log, não no Git |
| `<RAIZ>/.workspace/archives/*` | evidências preservadas localmente | só vira versionável se **conclusão documentada** |
| qualquer `__pycache__/` | cache de bytecode | regenerável |
| fora de `<RAIZ>`: `%TEMP%`, `%TMP%`, `C:\tmp`, pasta de usuário, transcrições de sessão, cache de saída de MCP, ledger do plugin TaskFlow | não controlados por este projeto | ver §5 |

### 3.1 Duas exceções medidas à regra "`.workspace/` não é versionado"

- `<RAIZ>/.git/info/exclude` contém a regra `.workspace/`, então a pasta não aparece em
  `git status` **[medido]**.
- Apesar disso, `.workspace/devlogs/` tem **19 arquivos versionados** no HEAD (resgate de devlogs de
  worktrees, commit `8fc7cef`) **[medido: `git ls-tree -r HEAD -- .workspace | wc -l` = 19]**. Arquivo
  já rastreado vence a regra de ignore. Conclusão operacional: **não** trate `.workspace/` como se
  nada ali estivesse no Git, e **não** apague `devlogs/` ao limpar.
- Consequência para worktree: `git worktree remove` remove o diretório, inclusive a cópia local de
  `devlogs/` — o conteúdo está seguro no repositório comum, mas conferir antes **[lido: regra de
  AGENTS.md sobre `git worktree remove`]**.

## 4. Varredura de proibidos (como se prova a limpeza)

Padrões procurados nos 30 arquivos versionáveis do manifesto §2 (17 não-teste + 13 suítes):

```bash
ARQS=$(git status --porcelain --untracked-files=all | sed -n 's/^?? //p')
grep -nEi '[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}' \
          '[A-Za-z]:[\\/]+users' '\bgh[pousr]_' 'password|secret|token' $ARQS
grep -ni "<hostname-da-estacao>" $ARQS   # o literal é lido de socket.gethostname(), não publicado
```

As três primeiras classes são as mesmas que a suíte de clone limpo codifica em `PROIBIDOS`
(caminho de casa, prefixo de token, UUID) **[lido: `test_qoder_continuity_clone_limpo.py:74-78`]**;
o hostname entra aqui como quarto padrão e fica como placeholder porque publicar o nome real da
estação seria o próprio vazamento que se procura.

Resultado **[medido 08/12/2026, Etapa L, reexecutado com a 13ª suíte: 30 arquivos varridos, 5 linhas
acusadas pelas três classes de identidade + hostname em 2 arquivos, 0 vazamentos reais, 28 arquivos
limpos; a classe adicional `password|secret|token` acusa 16 linhas em 3 arquivos — somando as duas
taxonomias, 21 linhas em 3 arquivos e 27 arquivos limpos]**:

| ocorrência | veredito |
| --- | --- |
| `test_qoder_continuity.py:326,329` | **falso positivo legítimo** — os literais que a própria suíte usa como detector de vazamento (caminho de casa, usuário, unidade de disco) |
| `test_qoder_continuity.py:746,750` | **falso positivo legítimo** — detector de segredos + prefixo de token público com marcador `SINTETICO` e zeros (token fabricado, não credencial) |
| `test_qoder_continuity_clone_limpo.py:164,165` | **falso positivo legítimo** — a isca do caso de não-vacuidade (UUID, caminho de casa e prefixo de token fabricados para provar que o detector vê as três classes) |
| `test_qoder_continuity.py:326,329` e `:745,750`, `test_qoder_continuity_clone_limpo.py:76,141,164,165,168` | **falso positivo legítimo** na classe `password\|secret\|token` — são os próprios literais e os nomes de padrão que as duas suítes usam como detector |
| `docs/continuidade/INVENTARIO-VERSIONAVEL.md` (12 linhas desta seção e do manifesto §2.4 na medição de 08/12) | **falso positivo legítimo** na classe `password\|secret\|token` — a palavra "segredo"/"token" em prosa que descreve o padrão; nenhuma credencial, caminho de casa ou UUID reais. Os números de linha não são citados porque mudam a cada edição deste próprio documento: a varredura é reexecutada por etapa e o conjunto de arquivos é o que fica estável |
| hostname real no bloco de padrões desta seção | **vazamento real**, corrigido em 08/12/2026 (K.11) para placeholder |
| hostname + caminho de casa + prefixo de token em `CONTRATO-CONTINUIDADE.md` §2 e na tabela deste §4 | **vazamento real**, corrigido nas inspeções da K.10 e da K.11 para `<hostname>` / `<caminho>\<checkout>` e para descrição do padrão |

As 5 linhas acusadas pelas classes de **identidade** (UUID, caminho de casa, prefixo de token) e pelo
hostname estão **todas dentro dos dois arquivos que implementam o detector**;
`test_qoder_continuity_posse.py` e `test_qoder_continuity_mutua.py` retornam zero em todas as cinco
classes **[medido]**. Os outros 28 arquivos (2 módulos, 9 schemas, 1 fixture, 5 documentos, 11 suítes)
retornam zero nas classes de identidade **[medido]**. A quarta classe do
bloco de comandos (`password|secret|token`) é deliberadamente mais larga que as três codificadas em
`PROIBIDOS`: ela acusa também prosa que **fala** do padrão, por isso aparece rotulada à parte e não entra
na contagem de vazamentos.

A varredura é **estrita sobre todo o manifesto, sem exceção de arquivo**: na primeira execução ela
acusou literais dentro dos próprios documentos que descrevem o detector, que foram reescritos como
descrição. Um corte que excluísse "arquivos que documentam o detector" escondiria exatamente o tipo
de vazamento que se procura. As suítes ficam de fora do corte de *identidade* apenas na fixture de
clone limpo (`MANIFESTO` = 17 arquivos: 2 módulos, 9 schemas, 1 fixture, 5 docs) porque contêm os
literais do detector; a varredura deste §4 cobre os 29 e rotula cada acerto acima **[lido]**.

A varredura tem de ser **não-vazia por construção**: a suíte de clone limpo planta um caminho
proibido, um UUID e um token e confirma que o detector vê as três classes, senão "zero ocorrências"
poderia significar só um detector quebrado **[medido: caso `C-l03`, 3/3 classes detectadas]**.

## 5. Exceções declaradas (bloqueio, não omissão)

Três escritas fora de `<RAIZ>` não são controladas por este projeto nem por este mecanismo:

1. cache de saída do transporte MCP;
2. ledger interno do plugin TaskFlow;
3. transcrições de sessão do cliente.

Nenhuma delas contém arquivo do projeto criado por esta missão. São declaradas aqui porque exceção
real é **bloqueio declarado**, nunca omissão.

## 6. Consequência operacional

O mecanismo é inicializável em clone limpo: `git clone` + `python tools/qoder_continuity.py
--root <dir-de-estado> …` funciona sem herdar `control-plane.json`, atestação, trava ou backlog de
outra estação — e **recusa** com `plano-de-controle-incompleto` (+`searched`+`hint`) quando um
comando precisa de identidade local que não existe ali. Prova por fixture:
`tools/tests/test_qoder_continuity_clone_limpo.py`.

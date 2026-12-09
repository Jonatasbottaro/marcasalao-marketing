# 06 — Relatório de portabilidade dos mecanismos

QODER-05, ETAPA E + §30 G. Afirmação controlada pelo que foi **medido nesta estação**. Nada aqui
comprova troca real entre dois computadores: não havia segunda máquina disponível **[declarado]**.

## 1. Barreiras encontradas no mecanismo ativo (`qf.py`)

| # | barreira | evidência | classe |
| --- | --- | --- | --- |
| P-1 | IDs de job do agendador **embutidos como constante** (`OLD_AUTOMATION_ID = 5d018f81…`, `NEW_AUTOMATION_ID = 83157160…`) | **[medido: `qf.py:52-53`]** | UUID local de estação; em outra máquina o valor é outro e o gate mente |
| P-2 | Trava legada apontando **caminho de estação** (`OLD_LOCKS` → `.workspace/tmp/r42/RUN.lock…`) | **[medido: `qf.py:519`]** | nome relativo OK, conteúdo é fato de máquina |
| P-3 | `--raiz` com default **implícito do CWD** | **[medido: CTX-01, experimento diferencial §4]** | fail-open: fora da raiz, o `domain-check` fica vazio e aparenta saúde |
| P-4 | Sem confinamento de caminho: `..`, absoluto fora da raiz, junction/symlink | **[medido: ausência de primitiva; CTX-13/14 no ativo = comportamento a corrigir]** | escrita fora de `<RAIZ>` possível |
| P-5 | `relevantState` **volátil** dentro do fingerprint do circuito | **[medido: `qf.py:1180-1193`]** | contagem de bloqueio zera por ruído de estado, não por resolução |
| P-6 | `host_tag()` = `gethostname() | abspath('.')` grava caminho absoluto de máquina | **[medido: `qf.py:137`]** | aceita o desenho (atestação é local), mas o valor vaza para artefatos |
| P-7 | Revalidação de `HEAD` inexistente: driver aceita SHA fantasma (`0`×40) | **[medido: CTX-08 → `NAO_COMPROVADO`]** | gap de contrato, não corrigido aqui (fora do escopo dos patches) |

## 2. Candidato portável preparado

Arquivo: `.workspace/logs/qoder-context/staging/tools/qoder_continuity.py`
Origem: `qf.py` sha256 `6f06639afd5e83a0…` → candidato sha256 `29db5650de33…`
Transformação: **21 patches ancorados**, gerados por `evidencias/build_candidate.py`, que aborta se
qualquer âncora aparecer número diferente do esperado ou se o SHA de origem divergir **[medido]**.
1432 → 1653 linhas (`wc -l`, remedido 22:23:13Z). O módulo ativo **não foi modificado** **[medido: sha de origem inalterado]**.
Convenção do gerador: `evidencias/build_candidate.py` conta **segmentos de `split('\n')`**, que é 1 a mais
quando o arquivo termina em newline — por isso a evidência bruta registra 1433/1654 para os mesmos bytes
**[medido: `wc -l` × `split` no mesmo arquivo]**. O número contratual é o **sha256**, não a contagem.

| barreira | tratamento no candidato | prova |
| --- | --- | --- |
| P-1 | `CONTROL_PLANE_ENV = QODER_CONTROL_PLANE`, `--control-plane`, `<raiz>/control-plane.json`; constantes passam a `None` e os comandos exigentes recusam com **lista do que foi procurado** | **[medido: CTX-17 — inicialização controlada sem arquivos locais]** |
| P-2 | `OLD_LOCKS = ()`; `a.legacy_locks` vem do plano de controle (exemplo: `staging/control-plane.example.json`) | **[medido: `domain-check` lê `legacy_locks` da estação]** |
| P-3 | `discover_root()`: sobe até 8 níveis procurando `.git` (diretório **ou** arquivo `gitdir:` de worktree) e `prepare_runtime()` recusa `raiz-nao-resolvida` / `raiz-inexistente` | **[medido: CTX-01/02/13]** |
| P-4 | primitivas `inside_any()` (via `os.path.realpath`) e `root_file_exists()`; 6 pontos de chamada + `cmd_evidence_record` recusam `evidencia-fora-da-raiz-ou-ausente` | **[medido: CTX-13/14]** |
| P-5 | patch P4: `--classification tecnica|prevista`; `prevista` zera `consecutive`, grava `plannedExpiry` e **retorna recusa fail-closed** | **[medido: CTX-16]** |
| P-6 | preservado de propósito: atestação é prova de estação e deve continuar host-vinculada | **[declarado: decisão, ver 05 §5 R-2]** |
| P-7 | não tratado — registrado como gap para QODER-06 | **[medido: CTX-08]** |

Restrição mantida: imports dentro da allowlist T09 da suíte homologada (sem `subprocess`) — por
isso a descoberta de raiz é feita com `os` puro em vez de chamar `git` **[medido]**.

## 3. Paridade com o mecanismo atual (CTX-19)

| suíte | contra `qf.py` | contra candidato |
| --- | --- | --- |
| `synthetic_tests.py` | 18/18 (REAL=17, SIM=1), exit 0 | 18/18 (REAL=17, SIM=1), exit 0 |
| `regression_qoder04.py` | 18/18 (REAL=16, SIM=2), exit 0 | 18/18 (REAL=16, SIM=2), exit 0 |

Copialdas das suítes **byte-idênticas** (sha conferido) e cada implementação com diretório de
estado isolado, para não contaminar a outra **[medido]**. As suítes foram alimentadas por um
`control-plane.json` de estação — **não** enfraqueci asserções para passarem **[medido]**.

## 4. Experimento diferencial (a prova mais forte da missão)

Mesmo comando (`domain-check`) rodado **de dentro de `.workspace/worktrees/r42`**:

- **baseline**: raiz implícita = a própria worktree → `locks: []`, ou seja, **ausência de bloqueio
  por vacuidade** (fail-open).
- **candidato**: raiz resolvida = checkout principal → a **trava órfã da R4.2 aparece**.

Ambos continuaram `BLOCKED` pelo sinal não relacionado do job (não passei `--old-job-disabled`),
registrado honestamente: o diferencial prova a **resolução de raiz e o descobrimento de locks**,
não um veredito global diferente **[medido: `evidencias/g3-*.txt`]**.

## 5. Arquivos permanentes candidatos (staging, sem commit)

| destino versionável | hoje | staging |
| --- | --- | --- |
| `tools/qoder_continuity.py` | não existe | **[criado]** |
| `tools/tests/test_qoder_continuity.py` | não existe | **[criado]** |
| `docs/planejamento/QODER-03-DRIVER.md` | só `.workspace` | **[a preparar — pendência]** |
| `docs/operacao/QODER-RUNBOOK.md` | não existe | **[a preparar — pendência]** |
| `control-plane.example.json` | não existe | **[criado — exemplo, não estado real]** |

## 6. O que **não** portei (e por quê)

- **Estado**: `BACKLOG.json` e achados vivem em `.workspace/logs/` → `git ls-files .workspace/logs`
  = 0 **[medido]**. Mecanismo portável lendo estado não versionado = nova estação começa cega.
  Plano no doc 09; executar exige commit, proibido aqui **[decisão do §5]**.
- **Caminho literal em documento**: `BACKLOG.json` carrega caminho absoluto de máquina no campo de
  evidência, e 19 arquivos em `.workspace/devlogs/*.md` + `contexto_projeto.md` fixam
  `D:/MEGA/Marketing/...` **[medido]**.
- **Evidências fora do projeto**: `%TEMP%/audit_all_16b.json` (17.551 bytes, mtime 19:22:12Z,
  sha256 `6b72e49c…`) **[medido]** — registrado, não movido nem excluído, à espera de decisão.

## 7. Limites da prova (frase obrigatória do §24)

**Fixtures de uma única estação não comprovam portabilidade operacional entre computadores
reais.** CTX-02/CTX-04/CTX-05/CTX-10 simulam raiz, host e sessão diferentes **dentro desta
máquina** **[medido: 4 casos classificados `SIMULACAO` no manifest]**. A portabilidade real fica
**NAO_COMPROVADO** até uma segunda estação executar o runbook.

## 8. G08/G09 — parecer

**G08 (driver portável preparado): GO** — arquivo gerado, testado, zero UUID de estação, zero
caminho literal, fail-closed.
**G09 (compatibilidade com o mecanismo atual validada): GO** — 4/4 execuções das duas suítes
homologadas verdes nos dois módulos + comparação passo a passo normalizada.
**Ressalva única:** nenhum dos dois equivale a "portável entre computadores"; isso depende do
versionamento (doc 09) e de uma segunda estação.

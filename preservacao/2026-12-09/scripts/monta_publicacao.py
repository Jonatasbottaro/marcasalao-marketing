"""Monta os arquivos estagiados da publicacao (docs canonicos + dossie sanitizado)."""
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
STAGE = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b")
BASE = "origin/main"
MAIN = "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99"
HEAD61 = "eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0"

VARIANTES_RAIZ = set()
for forma in (RAIZ, RAIZ.replace("\\", "/"), RAIZ.replace("/", "\\")):
    VARIANTES_RAIZ.add(forma)
    VARIANTES_RAIZ.add(forma.lower())
    VARIANTES_RAIZ.add(forma.upper())
VARIANTES_RAIZ = sorted(VARIANTES_RAIZ, key=len, reverse=True)
EMAIL = re.compile(r"([A-Za-z0-9._%+-]{1,})@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def mascarar(m):
    local, dom = m.group(1), m.group(2)
    if dom.lower() == "github.com":
        return m.group(0)
    return (local[:1] if len(local) <= 3 else local[:3]) + "***@" + dom


def sanitizar(t):
    for v in VARIANTES_RAIZ:
        t = t.replace(v, "<RAIZ>")
    return EMAIL.sub(mascarar, t)


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True).stdout


def blob(caminho):
    return git("show", "%s:%s" % (BASE, caminho)).decode("utf-8")


def grava(caminho_rel, conteudo):
    destino = os.path.join(STAGE, caminho_rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(conteudo)
    return destino


def substitui(texto, antigo, novo, rotulo):
    if antigo not in texto:
        raise SystemExit("ANCORA NAO ENCONTRADA: %s" % rotulo)
    return texto.replace(antigo, novo, 1)


# ---------------------------------------------------------------- ESTADO-ATUAL
BK002_ESTADO = """## BK-002 — MKT-BACKUP-01B: consolidação final, pacote externo e decisão de formatação (09/12/2026)

Continuação da BK-001. **Nenhuma funcionalidade nova, nenhuma automação reativada, nenhuma
publicação de campanha, nenhuma formatação.** O que mudou nesta rodada: a documentação de
restauração e a direção HF-FIRST-01 entraram na `main` (PR #61), o pacote externo foi montado e
medido, e a decisão de formatação foi reavaliada com evidência.

1. **Main no início desta rodada (base desta PR): `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99`** —
   merge da PR #61 em 2026-12-09T03:50:59Z, 2 pais, **árvore do merge idêntica à da head**
   `eafbf7eb…`. Diff `6568f5fe..b8156c7b`: 9 arquivos, +750/−16, **exclusivamente
   documentação**. Conferido no clone de recuperação (`.workspace/clones/recuperacao-w`), não no
   checkout original. **Esta PR (#62) também é exclusivamente documental** (12 arquivos,
   nenhum código): depois do merge dela, a ponta da `main` passa a ser o commit de merge da #62 e
   **deve ser lida por `git ls-remote origin refs/heads/main`**, nunca por suposição.
2. **Branches de preservação: 14 refs `backup/*`** (correção: o checkpoint informava 12 e uma
   medição intermediária registrou 13, antes da publicação de `backup/studio-restante-2026-12-08`).
   Todas lidas por `git ls-remote` e idênticas às locais: `hf004-dirty` `10a905d`,
   `i001-pr40-dirty` `8e49eec`, `i006-rec41` `0899ac7`, `i041-index` `faa5732`,
   `main-dirty` `3e07a26`, `n003-dirty` `73ee588`, `n003-head` `66ce21b`, `orphan-i008` `f325ab1`,
   `orphan-i009` `84256f1`, `pre-format` `09f1038`, `qoder-continuity` `fef4875`,
   `r42-dirty` `635467f`, `sim-i006-compat` `7c07539`, `studio-restante` `4061ba6`.
3. **Trabalho integrado nesta rodada:** apenas documentação — `docs/INICIO-AQUI.md`,
   `docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md`,
   `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md`,
   `docs/operacao/RESTAURACAO-POS-FORMATACAO.md`, `docs/README.md`, `docs/contexto/*` e
   `docs/governanca/MAPA-DOCUMENTAL.md`. **Nenhum código foi integrado.** Os três documentos da
   HF-FIRST-01 têm blob **idêntico** ao da branch `feat/hf-first-01-studio-functional`: não há
   segunda integração a fazer.
4. **Trabalho preservado sem merge** (`PRESERVADO_BRANCH_REMOTA`), medido por blob contra a
   `main`: `feat/hf-first-01-studio-functional` `f60a960` (170 arquivos exclusivos, 65 commits),
   `feat/r42-presets-comerciais` `1b2cdbe` (162 arquivos, 50 commits),
   `feat/r4-primeira-campanha-piloto` `eb9c826` (41 arquivos, PR #58 Draft),
   `feat/r41-refinamento-motion-comercial` `de12835` (83 arquivos, PR #59 Draft),
   `codex/n004-campaign-readiness` `a24ec84` (72), `codex/ns001-v29-controlled-production`
   `4482124` (78), `codex/ns001-v291-visual-refinement` `ea9e226` (84),
   `codex/operacao-resultado-24` `2bb1414` (214, PR #34 com CI vermelho),
   `codex/operacao-resultado-26` `3cf2fdc` (214, PR #35 com CI vermelho),
   `docs/future-reanimate-001` `6f60874` (22), `docs/handoff-pos-merge-pr29` `675e2c4` (215) e
   `codex/ai-memory-integration` `ed43716` (177, PR #1 Draft).
5. **Estado das funcionalidades:** Video Studio `ready: true` **depois** de `npm ci && npm run
   build` em `platform/` e `tools/studio/frontend/` e de FFmpeg no PATH (sem isso, `ready: false`
   e 3 erros nomeados). Runtime HyperFrames **ausente** na estação. R4 e R4.1 seguem em avaliação
   humana. R4.2 (Fases A–M e N.1–N.3 concluídas; N.4 e N.5 em `awaiting_validation`) **não**
   integrada. PRs #34 e #35 com CI vermelho, não mescladas. Nenhuma campanha foi publicada.
6. **Procedimento de recuperação:** `git clone` com `core.longpaths=true` e `core.autocrlf=true`
   (ambos obrigatórios por medição), `git fetch origin '+refs/heads/*:refs/remotes/origin/*'`,
   builds de `platform/` e `tools/studio/frontend/`, FFmpeg no PATH, sobreposição de
   `preservacao/2026-12-08/studio-restante/` sobre `.workspace/studio/`, e conferência por
   `MANIFESTO.sha256`. Guia completo: [../operacao/RESTAURACAO-POS-FORMATACAO.md](../operacao/RESTAURACAO-POS-FORMATACAO.md).
7. **Dependências e variáveis:** Node (declarado `>=22 <25`; a estação usou 26.13.1), Python
   3.15.2, FFmpeg/FFprobe, HyperFrames `0.9.103`. Variáveis por nome, **sem valores**:
   `STUDIO_CREDENTIAL_BACKEND`, `STUDIO_CREDENTIAL_STORE_PATH`, `STUDIO_LLM_ENABLED`,
   `STUDIO_LLM_ENDPOINT`, `STUDIO_LLM_MODEL`, `STUDIO_LLM_TEMPERATURE`, `STUDIO_LLM_TIMEOUT_SEC`,
   `STUDIO_MCP_PORT`, `STUDIO_QUEUE_DB_PATH`.
8. **Pacote externo:** `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/`, definido por
   `PACOTE.sha256` e `inventario-pacote.json`. Conteúdo: 2 bundles Git, 3 manifestos publicados,
   originais com fim de linha misto (7 de logs + 2 do Studio), `tmp` essencial, logs e archives
   não publicados, evidências e scripts. **Nenhum destino externo foi autorizado pelo titular**:
   enquanto o pacote não for copiado e conferido fora desta máquina, o veredito permanece
   **GO PARCIAL — BACKUP INCOMPLETO**.
9. **Decisões que dependem do titular:** (a) destino externo do pacote; (b) endereços de e-mail
   pessoais publicados em `origin/main` (5 endereços, 14 ocorrências, 9 arquivos) e o e-mail do
   próprio titular nas duas branches de preservação (500 ocorrências); (c) deploy key com
   permissão de escrita (`Hermes vps 02`); (d) ausência de *required status checks* e de
   *required reviews* em `main` — a disciplina de CI hoje é manual.
10. **Próxima missão de desenvolvimento:** HF-FIRST-01, Fase 1 (primeiro fluxo utilizável no
    Studio), conforme [../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md](../planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md).
    Não reativar automações como prioridade.

"""

t = blob("docs/contexto/ESTADO-ATUAL.md")
t = substitui(t,
              "Base verificada deste cabeçalho: `origin/main` @ `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27`\n"
              "(merge da PR #57, 2026-12-05T23:52:14Z), reconferida por `git ls-remote origin` nesta estação em\n"
              "08/12/2026 (missão MKT-BACKUP-01). Bases anteriores deste cabeçalho:\n",
              "Base verificada deste cabeçalho: `origin/main` @ `%s`\n"
              "(merge da PR #61, 2026-12-09T03:50:59Z), reconferida por `git ls-remote origin` nesta estação em\n"
              "09/12/2026 (missão MKT-BACKUP-01B). Bases anteriores deste cabeçalho:\n"
              "`6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (merge da PR #57, 2026-12-05T23:52:14Z),\n" % MAIN,
              "ESTADO-ATUAL cabecalho")
t = substitui(t, "## BK-001 — MKT-BACKUP-01: preservação pré-formatação e prova de recuperação (08/12/2026)",
              BK002_ESTADO + "## BK-001 — MKT-BACKUP-01: preservação pré-formatação e prova de recuperação (08/12/2026)",
              "ESTADO-ATUAL insercao BK-002")
grava("docs/contexto/ESTADO-ATUAL.md", t)

# ---------------------------------------------------------------- PROXIMOS-PASSOS
BK002_FILA = """## BK-002 — Fila após a consolidação (09/12/2026)

Ordenada por risco de perda. **Nenhum item abaixo autoriza publicar, agendar, implantar,
formatar ou retomar automações.**

1. **Copiar o pacote externo para um destino autorizado e conferir o hash no destino.**
   `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/`, definido por `PACOTE.sha256` e
   `inventario-pacote.json`. Enquanto não existir cópia conferida fora desta máquina, o estado
   oficial é **GO PARCIAL — BACKUP INCOMPLETO** e a formatação não deve acontecer.
2. **Decisão sobre dados pessoais publicados** (auditoria de 09/12/2026): 5 endereços de e-mail
   com 14 ocorrências em 9 arquivos de `origin/main`, e o e-mail do titular com 500 ocorrências
   em `backup/pre-format-2026-12-08` e `backup/studio-restante-2026-12-08`. Remediação exige
   decisão do titular; reescrever histórico remoto é proibido nesta missão.
3. **Decisão sobre a deploy key com escrita** (`Hermes vps 02`): revogar, restringir ou manter.
4. **Decisão sobre proteção de `main`:** hoje não há *required status checks* nem *required
   reviews*; a disciplina de CI depende de quem mescla.
5. **PRs com CI vermelho:** #34 (10 checks `failure`) e #35 (4 checks `failure`). Não mesclar sem
   corrigir; permanecem preservadas remotamente.
6. **PRs Draft aguardando revisão humana:** #1, #31, #43, #44, #45, #51, #58, #59. #30 e #60 são
   Dependabot e exigem decisão de supply chain, não merge automático.
7. **Próxima missão de produto: HF-FIRST-01**, Fase 1 (primeiro fluxo utilizável no Studio).
   Documentação já integrada na `main`; a branch `feat/hf-first-01-studio-functional` continua
   preservada e **não** homologada.

"""

t = blob("docs/contexto/PROXIMOS-PASSOS.md")
t = substitui(t,
              "Base deste índice: `origin/main` @ `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (merge da\n"
              "PR #57, 2026-12-05T23:52:14Z; reconferida por `git ls-remote origin` em 08/12/2026, missão\n"
              "MKT-BACKUP-01). Base anterior: `8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466` (merge da PR #56).\n"
              "A fila vigente é a **BK-001** abaixo.",
              "Base deste índice: `origin/main` @ `%s` (merge da\n"
              "PR #61, 2026-12-09T03:50:59Z; reconferida por `git ls-remote origin` em 09/12/2026, missão\n"
              "MKT-BACKUP-01B). Bases anteriores: `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (merge da PR #57)\n"
              "e `8cfaea8a3c7bec60d6b60ff2f4e7a398cdbbe466` (merge da PR #56).\n"
              "A fila vigente é a **BK-002** abaixo; a BK-001 permanece como registro da rodada anterior." % MAIN,
              "PROXIMOS-PASSOS cabecalho")
t = substitui(t, "## BK-001 — Fila após a preservação pré-formatação (08/12/2026)",
              BK002_FILA + "## BK-001 — Fila após a preservação pré-formatação (08/12/2026)",
              "PROXIMOS-PASSOS insercao BK-002")
grava("docs/contexto/PROXIMOS-PASSOS.md", t)

# ---------------------------------------------------------------- HANDOFF
BK002_HANDOFF = """## BK-002 — MKT-BACKUP-01B: estado final e o que ainda depende do titular (09/12/2026)

- **Base:** `origin/main` @ `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61,
  2026-12-09T03:50:59Z), lida por `git ls-remote origin` e reconferida em clone limpo. Esta
  rodada integrou **documentação** (9 arquivos, +750/−16); nenhum código entrou na `main`. A
  consolidação documental da **PR #62** (12 arquivos, nenhum código) é publicada em seguida; a
  ponta vigente da `main` deve ser lida por `git ls-remote origin refs/heads/main`.
- **No GitHub (prova, não presunção):** 14 refs `backup/*-2026-12-08`; a branch
  `docs/restauracao-pos-formatacao-2026-12-08` (mesclada); as branches de trabalho preservadas
  `feat/hf-first-01-studio-functional` (`f60a960`), `feat/r42-presets-comerciais` (`1b2cdbe`),
  `feat/r4-primeira-campanha-piloto` (#58 Draft), `feat/r41-refinamento-motion-comercial`
  (#59 Draft), `codex/*` e `docs/*`. As 6 branches locais sem remoto têm seus SHAs contidos em
  refs remotas — **nenhum commit existe só nesta estação**.
- **Recuperação comprovada em clone limpo:** `git clone` com `core.longpaths=true` e
  `core.autocrlf=true` → `npm ci && npm run build` em `platform/` e `tools/studio/frontend/` →
  FFmpeg no PATH → `python tools/video_studio.py --check --json` **`ready: true`** e
  `python tools/run_tests.py --smoke --json` **exit 0** (461 testes, 458 aprovados, 0 falhas,
  0 erros, 3 pulados, 107,149 s). Sem os builds e sem FFmpeg, o mesmo clone devolve `ready: false`
  e 3 erros nomeados.
- **O que NÃO está no GitHub:** o pacote externo
  `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/` (bundles, manifestos, originais com fim
  de linha misto, `tmp` essencial, logs e archives não publicados, evidências e scripts). Ele
  existe **apenas nesta máquina**. Nenhum destino externo foi autorizado.
- **Veredito:** **GO PARCIAL — BACKUP INCOMPLETO**. A formatação continua sendo decisão do
  titular e **não** faz parte desta missão.
- **O que ler primeiro numa máquina nova:**
  [../INICIO-AQUI.md](../INICIO-AQUI.md) → [../operacao/RESTAURACAO-POS-FORMATACAO.md](../operacao/RESTAURACAO-POS-FORMATACAO.md)
  → [MKT-BACKUP-01](../operacao/MKT-BACKUP-01/README.md) → este arquivo →
  [ESTADO-ATUAL.md](ESTADO-ATUAL.md) seção BK-002.
- **Handoff não é autorização:** publicação, agendamento, deploy, merge de código não homologado,
  exclusão de branches/worktrees, reativação de automações e formatação continuam dependendo de
  autorização específica.

"""

t = blob("docs/contexto/HANDOFF.md")
t = substitui(t, "## BK-001 — MKT-BACKUP-01: o que está protegido e o que depende do titular (08/12/2026)",
              BK002_HANDOFF + "## BK-001 — MKT-BACKUP-01: o que está protegido e o que depende do titular (08/12/2026)",
              "HANDOFF insercao BK-002")
grava("docs/contexto/HANDOFF.md", t)

# ---------------------------------------------------------------- MAPA-DOCUMENTAL
ADENDO17 = """
## 17. Adendo — BK-002: consolidação final e dossiê da missão (09/12/2026)

Rodada **MKT-BACKUP-01B**, base `origin/main` `b8156c7b` (merge da PR #61, 2026-12-09T03:50:59Z).
Nenhum documento foi movido ou apagado; as correções de contagem entram como nota datada.

| Caminho | Finalidade | Categoria | Situação | Observação |
| --- | --- | --- | --- | --- |
| `docs/operacao/MKT-BACKUP-01/README.md` | Índice do dossiê da missão | propria | novo/vigente | aponta para os relatórios abaixo |
| `docs/operacao/MKT-BACKUP-01/06-RELATORIO-SEGURANCA.md` | Auditoria de credenciais, dados pessoais e superfície do repositório | propria | novo/vigente | cópias **sanitizadas**; originais em `<RAIZ>/.workspace/logs/pre-format-backup/` |
| `docs/operacao/MKT-BACKUP-01/07-COMMITS-E-PUSHES.md` | Refs publicadas, merge e contenção das branches locais | propria | novo/vigente | evidência por `git ls-remote`, nunca por mensagem de push |
| `docs/operacao/MKT-BACKUP-01/08-PULL-REQUESTS-E-MERGES.md` | PR #61 e estado das demais 59 PRs | propria | novo/vigente | #34 e #35 permanecem com CI vermelho |
| `docs/operacao/MKT-BACKUP-01/09-RESULTADOS-TESTES.md` | CI, prova de recuperação, manifestos e bundles | propria | novo/vigente | números medidos, não estimados |
| `docs/operacao/MKT-BACKUP-01/10-VERIFICACAO-RECUPERACAO.md` | Recuperação medida em clone limpo independente | propria | novo/vigente | inclui a reverificação após o merge da PR #61 |
| `docs/operacao/MKT-BACKUP-01/11-PENDENCIAS-FORMATACAO.md` | Bloqueios, decisões do titular e auditoria de perda | propria | novo/vigente | veredito **GO PARCIAL — BACKUP INCOMPLETO** |
| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Seções BK-002 no topo | propria | vigente | cabeçalhos de base re-pinados para `b8156c7b`; seções BK-001 e anteriores preservadas |
| `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` | Guia de reconstrução da estação | propria | vigente | contagem corrigida para **14** refs `backup/*`; ponta da `main` e da R4.2 atualizadas |
| `backup/*-2026-12-08` (14 refs remotas) | Snapshots de estados sujos, índices, heads órfãos, evidências e dados do Studio | n/a (refs) | publicado | lidas por `git ls-remote`; não são branches de trabalho e não devem ser mescladas |
| `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/` | Pacote externo da missão | transitório | **local** | definido por `PACOTE.sha256` e `inventario-pacote.json`; **não** versionado e **não** copiado para destino externo |

Correções de registro desta rodada: a contagem de refs `backup/*` passa de 13 (medida em 08/12,
correta para aquela data) para **14**, porque `backup/studio-restante-2026-12-08` foi publicada em
09/12; a ponta de `feat/r42-presets-comerciais` citada no guia de restauração era `364f499` e é
`1b2cdbe`. Nenhum valor histórico foi reescrito: as seções BK-001 permanecem como registro da
rodada em que foram escritas.
"""

t = blob("docs/governanca/MAPA-DOCUMENTAL.md")
grava("docs/governanca/MAPA-DOCUMENTAL.md", t.rstrip("\n") + "\n" + ADENDO17)

# ---------------------------------------------------------------- RESTAURACAO
ATUALIZACAO = """
## Atualização de 09/12/2026 (MKT-BACKUP-01B)

Esta seção atualiza o guia depois do merge da PR #61 e da montagem do pacote externo.

### Main na data desta publicação

`main` = `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61, 2026-12-09T03:50:59Z). O
diff contra a base deste guia (`6568f5fe…`) é de 9 arquivos de documentação; nenhum código, nenhum
arquivo em `tools/` ou `platform/` mudou. As medições de manifesto, de fim de linha e de smoke
continuam válidas. A consolidação documental da PR #62 é publicada em seguida e também não toca
código; a ponta vigente da `main` deve ser lida por `git ls-remote origin refs/heads/main`.

### Pacote externo (o que não está no GitHub)

Caminho: `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/`.
O pacote é definido por dois arquivos que devem ser lidos **no momento da cópia**:

- `PACOTE.sha256` — uma linha por arquivo, no formato `<sha256>  <caminho relativo>  <bytes>`;
- `inventario-pacote.json` — totais, bytes por seção e `sha256DoManifestoDoPacote` (o sha256 do
  próprio `PACOTE.sha256`, que é a identidade do pacote).

Conteúdo por seção: `bundles/` (2 bundles Git), `manifestos/` (3 manifestos publicados),
`originais-cr/` (originais com fim de linha misto: 7 de logs e 2 de dados do Studio),
`tmp-essencial/` (arquivos de `.workspace/tmp` classificados como essenciais),
`logs-nao-publicados/` e `archives-nao-publicados/` (material de `.workspace` fora do Git),
`evidencias/` (relatórios e JSONs da missão) e `scripts/` (scripts de medição usados).

Instruções de cópia e verificação (não executadas: nenhum destino externo foi autorizado):

```bash
# 1. conferir o manifesto do pacote antes da copia
sha256sum "<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/PACOTE.sha256"

# 2. copiar o diretorio inteiro para o destino autorizado

# 3. no destino, validar todos os arquivos
cd <destino>/pacote-externo-2026-12-09
python - <<'PY'
import hashlib, pathlib
raiz = pathlib.Path(".")
falhas = 0
for linha in (raiz / "PACOTE.sha256").read_text(encoding="utf-8").splitlines():
    if not linha.strip():
        continue
    esquerda, bytes_esperados = linha.rsplit("  ", 1)
    sha_esperado, caminho = esquerda.rsplit("  ", 1)
    dados = (raiz / caminho).read_bytes()
    ok = hashlib.sha256(dados).hexdigest() == sha_esperado and len(dados) == int(bytes_esperados)
    falhas += 0 if ok else 1
    print("OK   " if ok else "FALHA", caminho)
print("falhas:", falhas)
PY
```

**Não use `awk` nem `cut` com colunas fixas:** 96 dos caminhos do pacote contêm espaços, e o
manifesto tem o tamanho na **última** coluna. O verificador acima separa da direita para a
esquerda, que é a única leitura correta desse formato.

### Bundles Git

| Arquivo | Bytes | SHA-256 | `git bundle verify` | Refs |
| --- | --- | --- | --- | --- |
| `backup-pre-format-2026-12-08.bundle` | 117.120.269 | `982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96` | ok (rc 0) | 175 |
| `backup-complementar-2026-12-09.bundle` | 26.431.427 | `c87e0229a2d1e7cb46714308212650bfffad981f54a43a4e11b9df33c0138903` | ok (rc 0) | 2 |

O complementar é delta: exige `6568f5fe…` e `09f1038a…`, presentes no principal. Nenhum dos dois
cobre commits posteriores a `eafbf7eb…`; um segundo bundle complementar é gerado depois desta
publicação e deve ser copiado junto.

### Dados do Video Studio

`backup/studio-restante-2026-12-08` publica 6.227 arquivos de `.workspace/studio` de 19 bases de
worktree mais 1 arquivo do checkout principal, conferidos por manifesto no clone de recuperação
(6.227/6.227, 0 ausentes, 0 divergências). `MANIFESTO.sha256` registra os bytes publicados e
`MANIFESTO-LOCAL.sha256` registra os bytes originais do disco; a diferença são caracteres CR
removidos pelo Git em 2 arquivos, cujos originais estão em `originais-cr/studio-restante/`.

### Segurança

Nenhuma credencial real foi encontrada no repositório (345.649 arquivos varridos; os achados de
alta severidade são sintéticos e estão documentados em
`docs/operacao/MKT-BACKUP-01/06-RELATORIO-SEGURANCA.md`). Há, porém, **exposição confirmada de
dados pessoais**: 5 endereços de e-mail em 9 arquivos de `origin/main` e o e-mail do titular em
duas branches de preservação. A remediação exige decisão do titular; esta missão não reescreve
histórico remoto nem apaga branches.
"""

t = blob("docs/operacao/RESTAURACAO-POS-FORMATACAO.md")
t = substitui(t,
              "- Este arquivo é versionado na branch `docs/restauracao-pos-formatacao-2026-12-08`, a partir de\n"
              "  `origin/main`.",
              "- Este arquivo está versionado na `main` (integrado pela PR #61 em 09/12/2026); a branch de\n"
              "  origem `docs/restauracao-pos-formatacao-2026-12-08` permanece publicada.",
              "RESTAURACAO intro")
t = substitui(t,
              "`main`. Ponta no momento da captura: `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27`\n"
              "(verificado por `git ls-remote`, não pela mensagem de um comando local).",
              "`main`. Ponta no momento da captura: `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27`\n"
              "(verificado por `git ls-remote`, não pela mensagem de um comando local). A ponta da `main`\n"
              "na data desta publicação é `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61,\n"
              "09/12/2026), que acrescenta a este guia 9 arquivos de documentação e nenhum código; a\n"
              "consolidação documental da PR #62 é publicada em seguida. A ponta vigente deve sempre ser\n"
              "lida por `git ls-remote origin refs/heads/main`.",
              "RESTAURACAO main")
t = substitui(t, "## 4. Branches de preservação (13 refs)", "## 4. Branches de preservação (14 refs)",
              "RESTAURACAO 13->14")
t = substitui(t,
              "backup/sim-i006-compat-2026-12-08      7c07539\n```",
              "backup/sim-i006-compat-2026-12-08      7c07539\n"
              "backup/studio-restante-2026-12-08      4061ba6   ← 6.227 arquivos de dados do Video Studio + manifestos\n```",
              "RESTAURACAO lista de refs")
t = substitui(t, "| `feat/r42-presets-comerciais` | `364f499` |", "| `feat/r42-presets-comerciais` | `1b2cdbe` |",
              "RESTAURACAO r42")
t = substitui(t,
              "| `feat/hf-first-01-studio-functional` | `f60a960f` | HF-FIRST-01: `docs/INICIO-AQUI.md`, `docs/decisoes/MKT-VIDEO-004…`, `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md`, `platform/src/preset-media-verify.ts` — **nenhum desses está na `main`** |",
              "| `feat/hf-first-01-studio-functional` | `f60a960f` | HF-FIRST-01: os 3 documentos (`docs/INICIO-AQUI.md`, `docs/decisoes/MKT-VIDEO-004…`, `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md`) já estão na `main` com blob idêntico (PR #61); `platform/src/preset-media-verify.ts` e os demais arquivos exclusivos medidos contra a `main` de 09/12 **não** estão |",
              "RESTAURACAO hf-first")
t = substitui(t,
              "Fontes:\n`docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` e `docs/INICIO-AQUI.md` — que hoje vivem **só**\n"
              "na branch `feat/hf-first-01-studio-functional`, ainda não integradas à `main`.",
              "Fontes:\n`docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` e `docs/INICIO-AQUI.md` — integradas à `main`\n"
              "pela PR #61 em 09/12/2026 (blobs idênticos aos da branch `feat/hf-first-01-studio-functional`).",
              "RESTAURACAO proxima missao")
t = substitui(t,
              "1. Integrar a documentação HyperFrames First na `main` (itens 1–2 da Etapa R de MKT-BACKUP-01).",
              "1. ~~Integrar a documentação HyperFrames First na `main`~~ — **concluído** pela PR #61 (09/12/2026).",
              "RESTAURACAO ordem 1")
grava("docs/operacao/RESTAURACAO-POS-FORMATACAO.md", t.rstrip("\n") + "\n" + ATUALIZACAO)

# ---------------------------------------------------------------- dossie sanitizado
DOSSIE = [
    "06-RELATORIO-SEGURANCA.md",
    "07-COMMITS-E-PUSHES.md",
    "08-PULL-REQUESTS-E-MERGES.md",
    "09-RESULTADOS-TESTES.md",
    "10-VERIFICACAO-RECUPERACAO.md",
    "11-PENDENCIAS-FORMATACAO.md",
]
for nome in DOSSIE:
    bruto = open(os.path.join(LOGS, nome), encoding="utf-8").read()
    grava("docs/operacao/MKT-BACKUP-01/" + nome, sanitizar(bruto))

LEIA = """# Dossiê MKT-BACKUP-01 / MKT-BACKUP-01B

Evidências da missão de preservação, integração e preparação da estação para formatação
(08–09/12/2026). Estas são cópias **sanitizadas** para publicação: caminhos absolutos da estação
foram trocados por `<RAIZ>` e endereços de e-mail foram mascarados. Os originais íntegros
permanecem em `<RAIZ>/.workspace/logs/pre-format-backup/` e no pacote externo.

| Arquivo | Conteúdo |
| --- | --- |
| `06-RELATORIO-SEGURANCA.md` | auditoria de credenciais, dados pessoais e superfície do repositório |
| `07-COMMITS-E-PUSHES.md` | refs publicadas, merge da PR #61 e contenção das branches locais |
| `08-PULL-REQUESTS-E-MERGES.md` | PR #61 e estado das demais PRs do repositório |
| `09-RESULTADOS-TESTES.md` | CI, prova de recuperação em clone limpo, manifestos e bundles |
| `10-VERIFICACAO-RECUPERACAO.md` | recuperação medida em clone independente, antes e depois do merge |
| `11-PENDENCIAS-FORMATACAO.md` | bloqueios, decisões do titular e auditoria de perda |

Contexto: [../RESTAURACAO-POS-FORMATACAO.md](../RESTAURACAO-POS-FORMATACAO.md),
[../../contexto/ESTADO-ATUAL.md](../../contexto/ESTADO-ATUAL.md) (seção BK-002) e
[../../contexto/HANDOFF.md](../../contexto/HANDOFF.md).

Este dossiê **não** autoriza formatar, publicar, agendar, implantar nem reativar automações.
"""
grava("docs/operacao/MKT-BACKUP-01/README.md", LEIA)

total = 0
for r, ds, fs in os.walk(STAGE):
    for f in fs:
        total += os.path.getsize(os.path.join(r, f))
print("arquivos estagiados:", sum(len(fs) for _, _, fs in os.walk(STAGE)), "| bytes:", total)
for r, ds, fs in os.walk(STAGE):
    for f in sorted(fs):
        p = os.path.join(r, f)
        print("  %-58s %8d B" % (os.path.relpath(p, STAGE).replace(os.sep, "/"), os.path.getsize(p)))

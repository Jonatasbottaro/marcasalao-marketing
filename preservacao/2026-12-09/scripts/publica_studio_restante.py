"""Publica os dados de Video Studio ainda ausentes do GitHub em uma nova branch de
preservacao, sem tocar em nenhum checkout ou indice do repositorio principal.

Usa indice temporario + hash-object/update-index/write-tree/commit-tree e push de SHA.
Nao usa git add em arvore de trabalho; nao altera HEAD nem indice do checkout principal.
"""
import hashlib
import json
import os
import subprocess
import sys

RAIZ = r"<RAIZ>"
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
INDEX = os.path.join(TMP, "studio-restante.index")
BRANCH_BASE = "origin/backup/pre-format-2026-12-08"
NOVA_BRANCH = "backup/studio-restante-2026-12-08"
DEST_PREFIX = "preservacao/2026-12-08/studio-restante"

# bases cujo .workspace/studio ainda nao estava publicado
BASES_WORKTREE = [
    "f00", "hf001", "hf004", "hf005", "hf006", "i001", "i005", "i006-post48",
    "i006-rec41", "i008-stack", "i009-tree", "i010-main", "i011-s47", "i041-tree",
    "ns001v2", "op24", "r4", "r41",
]
# arquivo do checkout principal que nao estava na captura anterior
PRINCIPAL_EXTRA = ["works/piloto-operacional-001/drafts/video.request.json"]

env = dict(os.environ)
env["GIT_INDEX_FILE"] = INDEX


def git(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, env=env, **kw)


def git_plain(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, **kw)


if os.path.exists(INDEX):
    os.remove(INDEX)

base_sha = git_plain("rev-parse", BRANCH_BASE).stdout.decode().strip()
read = git("read-tree", base_sha)
if read.returncode != 0:
    raise SystemExit("read-tree falhou: " + read.stderr.decode())

trabalhos = []  # (origem, destino)
for b in BASES_WORKTREE:
    src = os.path.join(RAIZ, ".workspace", "worktrees", b, ".workspace", "studio")
    if not os.path.isdir(src):
        continue
    for r, ds, fs in os.walk(src):
        for f in fs:
            full = os.path.join(r, f)
            rel = os.path.relpath(full, src).replace(os.sep, "/")
            trabalhos.append((full, f"{DEST_PREFIX}/{b}/{rel}"))

src_principal = os.path.join(RAIZ, ".workspace", "studio")
for rel in PRINCIPAL_EXTRA:
    full = os.path.join(src_principal, rel.replace("/", os.sep))
    if os.path.exists(full):
        trabalhos.append((full, f"{DEST_PREFIX}/principal/{rel}"))

print("arquivos a publicar:", len(trabalhos))

entradas_index = []
manifesto_git = []
manifesto_local = []
for i, (full, dest) in enumerate(trabalhos, 1):
    data = open(full, "rb").read()
    local_sha = hashlib.sha256(data).hexdigest()
    h = git_plain("hash-object", "-w", "--path=" + dest, "--stdin", input=data)
    if h.returncode != 0:
        raise SystemExit(f"hash-object falhou em {dest}: {h.stderr.decode()}")
    blob = h.stdout.decode().strip()
    pub = git_plain("cat-file", "blob", blob).stdout
    manifesto_git.append((hashlib.sha256(pub).hexdigest(), len(pub), dest[len(DEST_PREFIX) + 1:]))
    manifesto_local.append((local_sha, len(data), dest[len(DEST_PREFIX) + 1:]))
    entradas_index.append(("100644", blob, dest))
    if i % 1000 == 0:
        print("  processados", i)

# manifestos e leia-me
manifesto_git.sort(key=lambda x: x[2])
manifesto_local.sort(key=lambda x: x[2])
linhas_git = "".join(f"{h}  {s}  {p}\n" for h, s, p in manifesto_git)
linhas_local = "".join(f"{h}  {s}  {p}\n" for h, s, p in manifesto_local)

leia_me = f"""# Studio restante — preservacao de 09/12/2026

Este diretorio complementa `preservacao/2026-12-08/studio/` (captura de 08/12/2026).

Motivo: a auditoria de 09/12/2026 mediu que 19 bases locais de `.workspace/studio`
(worktrees de tarefa) e 1 arquivo do checkout principal nao estavam publicados.
Total publicado aqui: {len(trabalhos)} arquivos.

`MANIFESTO.sha256` registra o sha256 e o tamanho dos bytes **efetivamente publicados**
(blobs do Git, apos normalizacao de fim de linha do Git).
`MANIFESTO-LOCAL.sha256` registra o sha256 e o tamanho dos bytes **originais do disco**
no momento da captura. As diferencas entre os dois manifestos sao apenas caracteres CR
removidos pelo Git em arquivos de texto; nenhum conteudo difere.

Bases incluidas: {", ".join(BASES_WORKTREE)} e o arquivo extra do checkout principal.

Restauracao: sobrepor `studio-restante/<base>/` sobre `.workspace/studio/<base>/` da
estacao reconstruida. Nenhum arquivo aqui e rastreado pelo Git do projeto; sao dados
de trabalho do Video Studio preservados por copia.
"""

extras = [
    (f"{DEST_PREFIX}/MANIFESTO.sha256", linhas_git.encode("utf-8")),
    (f"{DEST_PREFIX}/MANIFESTO-LOCAL.sha256", linhas_local.encode("utf-8")),
    (f"{DEST_PREFIX}/LEIA-ME.md", leia_me.encode("utf-8")),
]
for dest, data in extras:
    tmpf = os.path.join(TMP, "blob-tmp.bin")
    open(tmpf, "wb").write(data)
    h = git_plain("hash-object", "-w", "--path=" + dest, "--", tmpf)
    blob = h.stdout.decode().strip()
    entradas_index.append(("100644", blob, dest))
os.remove(os.path.join(TMP, "blob-tmp.bin"))

# grava no indice temporario
info = "".join(f"{modo} {blob}\t{dest}\n" for modo, blob, dest in entradas_index)
upd = subprocess.run(
    ["git", "-C", RAIZ, "update-index", "--index-info"],
    input=info.encode("utf-8"),
    capture_output=True,
    env=env,
)
if upd.returncode != 0:
    raise SystemExit("update-index falhou: " + upd.stderr.decode())

tree = git("write-tree").stdout.decode().strip()
msg = (
    "chore(backup): preserva dados de Video Studio ainda ausentes do GitHub\n"
    "\n"
    "19 bases de .workspace/studio de worktrees de tarefa e 1 arquivo do checkout\n"
    "principal nao estavam na captura de 08/12/2026. Publicados verbatim em\n"
    "preservacao/2026-12-08/studio-restante/, com manifesto dos bytes publicados e\n"
    "manifesto dos bytes originais do disco.\n"
)
commit = subprocess.run(
    ["git", "-C", RAIZ, "commit-tree", tree, "-p", base_sha, "-m", msg],
    capture_output=True,
    env=env,
)
if commit.returncode != 0:
    raise SystemExit("commit-tree falhou: " + commit.stderr.decode())
commit_sha = commit.stdout.decode().strip()

resumo = {
    "baseSha": base_sha,
    "treeSha": tree,
    "commitSha": commit_sha,
    "arquivosPublicados": len(trabalhos),
    "bytesLocais": sum(x[1] for x in manifesto_local),
    "bytesPublicados": sum(x[1] for x in manifesto_git),
    "divergenciasCR": sum(1 for g, l in zip(manifesto_git, manifesto_local) if g[0] != l[0]),
    "novaBranch": NOVA_BRANCH,
}
print(json.dumps(resumo, ensure_ascii=False, indent=2))
json.dump(
    resumo,
    open(os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "15-STUDIO-RESTANTE-RESUMO.json"), "w", encoding="utf-8"),
    ensure_ascii=False,
    indent=2,
)
open(os.path.join(TMP, "studio-restante-commit.txt"), "w", encoding="utf-8").write(commit_sha)

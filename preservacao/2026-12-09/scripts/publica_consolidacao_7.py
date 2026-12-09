"""Commit 7 da PR #62: procedimento de restauro testado no guia de restauracao.

Pai = commit 6 publicado (f2b393a9). Sem --execute apenas mostra o diff e nao envia.
Push fast-forward com guarda de ancestralidade e de posicao remota; nunca force.
"""
import json
import os
import subprocess
import sys

RAIZ = r"<RAIZ>"
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
STAGE = os.path.join(TMP, "pub-01b")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
INDEX = os.path.join(TMP, "pub-01b-7.index")
PAI = "f2b393a9e028e1cb2d860a5620092db392bf16ba"
BRANCH = "docs/consolidacao-final-2026-12-09"
EXECUTAR = "--execute" in sys.argv

env = dict(os.environ)
env["GIT_INDEX_FILE"] = INDEX


def git(*args):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, env=env)


if os.path.exists(INDEX):
    os.remove(INDEX)
if git("read-tree", PAI).returncode != 0:
    raise SystemExit("read-tree falhou")

arquivos = sorted(
    [(p, os.path.relpath(p, STAGE).replace(os.sep, "/"))
     for r, _d, fs in os.walk(STAGE) for p in [os.path.join(r, f) for f in fs]],
    key=lambda x: x[1])

entradas = []
for full, dest in arquivos:
    data = open(full, "rb").read()
    h = subprocess.run(["git", "-C", RAIZ, "hash-object", "-w", "--path=" + dest, "--stdin"],
                       input=data, capture_output=True)
    if h.returncode != 0:
        raise SystemExit("hash-object falhou em %s" % dest)
    entradas.append(("100644", h.stdout.decode().strip(), dest))

info = "".join("%s %s\t%s\n" % e for e in entradas).encode("utf-8")
if subprocess.run(["git", "-C", RAIZ, "update-index", "--index-info"], input=info,
                  capture_output=True, env=env).returncode != 0:
    raise SystemExit("update-index falhou")

tree = git("write-tree").stdout.decode().strip()

msg = (
    "docs(restauracao): publica o procedimento de restauro dos bundles e a cobertura medida\n"
    "\n"
    "O guia registrava o tamanho, o SHA-256 e o resultado de git bundle verify dos dois bundles,\n"
    "mas nao continha nenhum comando de restauracao e antecipava um segundo bundle complementar\n"
    "que ainda nao existe.\n"
    "\n"
    "Entra a composicao medida das 175 pontas do bundle principal (46 refs/heads, 83\n"
    "refs/remotes/origin, 36 worktrees/HEAD, 7 checkpoints t3, 1 hf007, 1 tag, 1 HEAD); o\n"
    "procedimento de restauro executado nesta estacao sobre um repositorio nuvem vazio, que\n"
    "reproduz 132 refs e fsck sem quebra de integridade; o alerta de que 83 pontas vivem em\n"
    "refs/remotes/origin/*, onde um refspec unico nao chega; e a cobertura ponta a ponta de 83 de\n"
    "86 refs/heads do remoto, com os 3 refs ainda sem copia offline nomeados.\n"
)
commit = subprocess.run(["git", "-C", RAIZ, "commit-tree", tree, "-p", PAI, "-m", msg],
                        capture_output=True, env=env)
if commit.returncode != 0:
    raise SystemExit("commit-tree falhou")
sha = commit.stdout.decode().strip()

print("pai   :", PAI)
print("tree  :", tree)
print("commit:", sha)
print("\ncontra o pai:")
print(git("diff", "--stat", PAI, sha).stdout.decode())
print("contra origin/main:")
print(git("diff", "--shortstat", "origin/main", sha).stdout.decode())
fora = [l for l in git("diff", "--name-only", "origin/main", sha).stdout.decode().split()
        if not l.startswith("docs/")]
print("fora de docs/:", fora if fora else "nenhum")

if git("merge-base", "--is-ancestor", PAI, sha).returncode != 0:
    raise SystemExit("recusado: nao e fast-forward")
ls_antes = git("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("\nremoto antes:", ls_antes)
if not ls_antes.startswith(PAI):
    raise SystemExit("recusado: a branch remota nao esta no pai esperado")

if not EXECUTAR:
    print("\nmodo somente leitura; use --execute para publicar")
    sys.exit(0)

push = git("push", "origin", "%s:refs/heads/%s" % (sha, BRANCH))
print("push rc:", push.returncode)
if push.stderr:
    print("push stderr:", push.stderr.decode().strip()[:300])

ls = git("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("ls-remote depois:", ls)
print("CORRESPONDENCIA:", "SINCRONIZADA" if ls.split()[0:1] == [sha] else "DIVERGENTE/VAZIA")

json.dump({"pai": PAI, "tree": tree, "commit": sha, "branch": BRANCH, "lsRemote": ls,
           "shortstatContraMain": git("diff", "--shortstat", "origin/main", sha).stdout.decode().strip()},
          open(os.path.join(LOGS, "41-COMMIT7-PR62.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

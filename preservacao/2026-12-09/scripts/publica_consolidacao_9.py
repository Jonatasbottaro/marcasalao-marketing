"""Commit 9 da PR #62: remove a SHA de head auto-invalidada do item 7.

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
INDEX = os.path.join(TMP, "pub-01b-9.index")
PAI = "4679ef2aea5f1c0915ff24620a16aadb482d08a1"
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

msg = """
docs(contexto): retira a SHA de head auto-invalidada do item 7 da fila BK-002

O commit anterior fixava a head 4248c6da, mas o proprio push que publicou aquela linha
avancou a branch para 4679ef2a: o valor nasceu superado. O item passa a tratar a head como a
ponta de refs/heads/docs/consolidacao-final-2026-12-09, a ler por git ls-remote, e registra o
episodio como motivo de nao fixar valores que a propia rodada desfaz.
"""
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
          open(os.path.join(LOGS, "44-COMMIT9-PR62.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

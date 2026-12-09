"""Segundo commit da consolidacao: corrige a auto-referencia da ponta da main.

Pai = commit ja publicado (3f9359a6). O push e fast-forward, sem force.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
STAGE = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b")
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
INDEX = os.path.join(TMP, "pub-01b-2.index")
PAI = "b93ab83b76f363029a9cfedc019edbad6c91d238"
BASE_MAIN = "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99"
BRANCH = "docs/consolidacao-final-2026-12-09"

env = dict(os.environ)
env["GIT_INDEX_FILE"] = INDEX


def git(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, env=env, **kw)


def git_plain(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, **kw)


if os.path.exists(INDEX):
    os.remove(INDEX)

r = git("read-tree", PAI)
if r.returncode != 0:
    raise SystemExit("read-tree falhou: " + r.stderr.decode())

arquivos = []
for raiz, _, fs in os.walk(STAGE):
    for f in fs:
        p = os.path.join(raiz, f)
        arquivos.append((p, os.path.relpath(p, STAGE).replace(os.sep, "/")))
arquivos.sort(key=lambda x: x[1])

entradas = []
for full, dest in arquivos:
    data = open(full, "rb").read()
    h = git_plain("hash-object", "-w", "--path=" + dest, "--stdin", input=data)
    if h.returncode != 0:
        raise SystemExit("hash-object falhou em %s: %s" % (dest, h.stderr.decode()))
    entradas.append(("100644", h.stdout.decode().strip(), dest))

info = "".join("%s %s\t%s\n" % e for e in entradas).encode("utf-8")
upd = subprocess.run(["git", "-C", RAIZ, "update-index", "--index-info"], input=info,
                     capture_output=True, env=env)
if upd.returncode != 0:
    raise SystemExit("update-index falhou: " + upd.stderr.decode())

tree = git("write-tree").stdout.decode().strip()

msg = (
    "docs(backup): remove numeros de diff auto-referenciais\n"
    "\n"
    "ESTADO-ATUAL e HANDOFF citavam +871/-16 como diff da propria PR #62, valor que muda\n"
    "a cada commit da branch. A redacao passa a afirmar o que e estavel: 12 arquivos de\n"
    "documentacao e nenhum codigo.\n"
    "\n"
    "Afetados: docs/contexto/ESTADO-ATUAL.md e docs/contexto/HANDOFF.md.\n"
)
commit = subprocess.run(["git", "-C", RAIZ, "commit-tree", tree, "-p", PAI, "-m", msg],
                        capture_output=True, env=env)
if commit.returncode != 0:
    raise SystemExit("commit-tree falhou: " + commit.stderr.decode())
commit_sha = commit.stdout.decode().strip()

diff = git_plain("diff", "--stat", PAI, commit_sha).stdout.decode()
print("pai   :", PAI)
print("tree  :", tree)
print("commit:", commit_sha)
print()
print(diff)

anc = git_plain("merge-base", "--is-ancestor", PAI, commit_sha).returncode
print("pai e ancestral do novo commit (fast-forward seguro):", anc == 0)

push = git_plain("push", "origin", "%s:refs/heads/%s" % (commit_sha, BRANCH))
print("push rc:", push.returncode)
if push.stderr:
    print("push stderr:", push.stderr.decode().strip()[:400])

ls = git_plain("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
publicado = ls.split()[0] if ls else ""
print("ls-remote:", ls)
print("CORRESPONDENCIA:", "SINCRONIZADA" if publicado == commit_sha else "DIVERGENTE/VAZIA")

json.dump({"pai": PAI, "tree": tree, "commit": commit_sha, "branch": BRANCH,
           "lsRemote": ls,
           "correspondencia": "SINCRONIZADA" if publicado == commit_sha else "DIVERGENTE"},
          open(os.path.join(TMP, "pub-01b-commit-2.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

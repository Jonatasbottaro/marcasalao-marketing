"""Commit 6 da PR #62: MAPA-DOCUMENTAL secao 17 (tres linhas + nota de correcao) e a
saidas das contagens auto-referenciais em ESTADO-ATUAL e HANDOFF.

Pai = commit 5 ja publicado (7dbd8225). Confere ancestralidade e posicao remota antes
de enviar; push fast-forward, sem force.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
STAGE = os.path.join(TMP, "pub-01b")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
INDEX = os.path.join(TMP, "pub-01b-6.index")
PAI = "7dbd82253a6e1c19009fe085c41875dfd19a3ac0"
BRANCH = "docs/consolidacao-final-2026-12-09"

env = dict(os.environ)
env["GIT_INDEX_FILE"] = INDEX


def git(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, env=env, **kw)


def git_plain(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, **kw)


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
    h = git_plain("hash-object", "-w", "--path=" + dest, "--stdin", input=data)
    if h.returncode != 0:
        raise SystemExit("hash-object falhou em %s" % dest)
    entradas.append(("100644", h.stdout.decode().strip(), dest))

info = "".join("%s %s\t%s\n" % e for e in entradas).encode("utf-8")
if subprocess.run(["git", "-C", RAIZ, "update-index", "--index-info"], input=info,
                  capture_output=True, env=env).returncode != 0:
    raise SystemExit("update-index falhou")

tree = git("write-tree").stdout.decode().strip()

msg = (
    "docs(governanca): registra os re-pins na secao 17 e remove contagens da propria PR\n"
    "\n"
    "MAPA-DOCUMENTAL secao 17 passa a listar docs/INICIO-AQUI.md,\n"
    "docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md e docs/README.md entre os arquivos da\n"
    "rodada BK-002, e a nota de correcao registra que a comparacao da R4.2 com a main passou de\n"
    "\"0 atras\" para 2 atras contra b8156c7b (medida por git rev-list --left-right --count).\n"
    "\n"
    "ESTADO-ATUAL e HANDOFF afirmavam que a propria PR #62 tinha \"12 arquivos\"; o numero muda\n"
    "a cada commit da branch, entao passa a \"somente arquivos sob docs/, nenhum codigo\".\n"
    "Nenhum valor historico de rodadas anteriores foi reescrito.\n"
)
commit = subprocess.run(["git", "-C", RAIZ, "commit-tree", tree, "-p", PAI, "-m", msg],
                        capture_output=True, env=env)
if commit.returncode != 0:
    raise SystemExit("commit-tree falhou")
sha = commit.stdout.decode().strip()

print("pai   :", PAI)
print("tree  :", tree)
print("commit:", sha)
print()
print(git_plain("diff", "--stat", PAI, sha).stdout.decode())
print("cumulativo contra origin/main:")
print(git_plain("diff", "--stat", "origin/main", sha).stdout.decode())

if git_plain("merge-base", "--is-ancestor", PAI, sha).returncode != 0:
    raise SystemExit("recusado: nao e fast-forward")
ls_antes = git_plain("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("remoto antes do push:", ls_antes)
if not ls_antes.startswith(PAI):
    raise SystemExit("recusado: a branch remota nao esta no pai esperado")

push = git_plain("push", "origin", "%s:refs/heads/%s" % (sha, BRANCH))
print("push rc:", push.returncode)
if push.stderr:
    print("push stderr:", push.stderr.decode().strip()[:300])

ls = git_plain("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("ls-remote depois:", ls)
print("CORRESPONDENCIA:", "SINCRONIZADA" if ls.split()[0:1] == [sha] else "DIVERGENTE/VAZIA")
print("main:", git_plain("ls-remote", "origin", "refs/heads/main").stdout.decode().strip())

json.dump({"pai": PAI, "tree": tree, "commit": sha, "branch": BRANCH, "lsRemote": ls},
          open(os.path.join(LOGS, "39-COMMIT6-PR62.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

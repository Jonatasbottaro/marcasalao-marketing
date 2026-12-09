"""Commit 5 da PR #62: re-pin da base nos documentos canonicos da ETAPA Y (sec 30)
+ remocao de contagem auto-referencial.

Pai = head ja publicado (3535737a). Confere ancestralidade antes de enviar; push
fast-forward, sem force.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
STAGE = os.path.join(TMP, "pub-01b")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
INDEX = os.path.join(TMP, "pub-01b-5.index")
PAI = "3535737addf5d81e0c3f6a21b21d0d5223258be2"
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
for raiz_dir, _dirs, fs in os.walk(STAGE):
    for f in fs:
        p = os.path.join(raiz_dir, f)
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
    "docs(contexto): re-pina a base nos documentos de entrada da estacao\n"
    "\n"
    "Secao 30 da missao pede que INICIO-AQUI, ESTADO-ATUAL, PROXIMOS-PASSOS, HANDOFF e\n"
    "FINALIZACAO-HYPERFRAMES-FIRST registrem a main remota final, as branches relevantes e a\n"
    "proxima missao. INICIO-AQUI e FINALIZACAO ainda citavam main 6568f5fe e afirmavam que\n"
    "feat/r42-presets-comerciais estava \"0 atras\"; medido em 09/12/2026 por\n"
    "git rev-list --left-right --count contra b8156c7b, sao 50 commits exclusivos e 2 atras\n"
    "(feat/hf-first-01-studio-functional: 65 exclusivos, 2 atras). A ponta da main muda a cada\n"
    "merge, entao os documentos passam a fixar a base consultada e a mandar ler a ponta por\n"
    "git ls-remote.\n"
    "\n"
    "Tambem: o indice central docs/README.md ganha o ponteiro do dossier MKT-BACKUP-01 e a\n"
    "lista de bases anteriores; MAPA-DOCUMENTAL secao 17 registra os tres arquivos; e as\n"
    "assercoes \"(12 arquivos, nenhum codigo)\" sobre a propria PR sao trocadas por \"somente\n"
    "arquivos sob docs/\", que nao muda a cada push.\n"
    "\n"
    "Afetados: docs/INICIO-AQUI.md, docs/README.md,\n"
    "docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md, docs/governanca/MAPA-DOCUMENTAL.md,\n"
    "docs/contexto/ESTADO-ATUAL.md, docs/contexto/HANDOFF.md. Nenhum codigo.\n"
)
commit = subprocess.run(["git", "-C", RAIZ, "commit-tree", tree, "-p", PAI, "-m", msg],
                        capture_output=True, env=env)
if commit.returncode != 0:
    raise SystemExit("commit-tree falhou: " + commit.stderr.decode())
sha = commit.stdout.decode().strip()

print("pai   :", PAI)
print("tree  :", tree)
print("commit:", sha)
print()
print(git_plain("diff", "--stat", PAI, sha).stdout.decode())

anc = git_plain("merge-base", "--is-ancestor", PAI, sha).returncode
print("pai e ancestral do novo commit (fast-forward seguro):", anc == 0)
if anc != 0:
    raise SystemExit("recusado: nao e fast-forward")

# reconfere que o remoto ainda esta no pai antes de enviar
ls_antes = git_plain("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("remoto antes do push:", ls_antes)
if not ls_antes.startswith(PAI):
    raise SystemExit("recusado: a branch remota nao esta no pai esperado")

push = git_plain("push", "origin", "%s:refs/heads/%s" % (sha, BRANCH))
print("push rc:", push.returncode)
if push.stderr:
    print("push stderr:", push.stderr.decode().strip()[:400])

ls = git_plain("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
publicado = ls.split()[0] if ls else ""
print("ls-remote depois:", ls)
print("CORRESPONDENCIA:", "SINCRONIZADA" if publicado == sha else "DIVERGENTE/VAZIA")

mmain = git_plain("ls-remote", "origin", "refs/heads/main").stdout.decode().strip()
print("main (nao deve ter mudado):", mmain)

json.dump({"pai": PAI, "tree": tree, "commit": sha, "branch": BRANCH, "lsRemote": ls,
           "mainApos": mmain,
           "correspondencia": "SINCRONIZADA" if publicado == sha else "DIVERGENTE"},
          open(os.path.join(LOGS, "38-COMMIT5-PR62.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("\nevidencia: .workspace/logs/pre-format-backup/38-COMMIT5-PR62.json")

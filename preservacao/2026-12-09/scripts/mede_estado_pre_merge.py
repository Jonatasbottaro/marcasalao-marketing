"""Medida de consolidacao (pre-merge) para o relatorio final da MKT-BACKUP-01B.

Somente leitura: ls-remote, rev-list/merge-base locais e API de PRs.
Grava 55-ESTADO-FINAL-PRE-MERGE.json.
"""
import json
import os
import subprocess
import urllib.error
import urllib.request

RAIZ = r"<RAIZ>"
OUT = os.path.join(RAIZ, r".workspace\logs\pre-format-backup\55-ESTADO-FINAL-PRE-MERGE.json")
REPO = "jonatasbottaro/marcasalao-marketing"


def git(*a, inp=None):
    i = inp.encode() if isinstance(inp, str) else inp
    return subprocess.run(list(a), capture_output=True, input=i, cwd=RAIZ).stdout.decode("utf-8", "replace")


def token():
    for l in git("git", "credential", "fill", inp="protocol=https\nhost=github.com\n\n").splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    raise SystemExit("sem token")


TOK = token()


def api(path):
    req = urllib.request.Request("https://api.github.com" + path,
                                 headers={"Authorization": "Bearer " + TOK,
                                          "Accept": "application/vnd.github+json",
                                          "User-Agent": "mkt-backup-01b"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode("utf-8", "replace")[:200]}


res = {}
# --- refs remotas
rem = {}
for l in git("git", "ls-remote", "--heads", "origin").splitlines():
    sha, ref = l.split()
    rem[ref.replace("refs/heads/", "")] = sha
res["headsRemotas"] = len(rem)
res["backupRemotas"] = sorted(k for k in rem if k.startswith("backup/"))
res["codexRemotas"] = sorted(k for k in rem if k.startswith("codex/"))
res["r42ouQoder"] = sorted(k for k in rem if "r42" in k or "qoder" in k or "continuity" in k)
tags = [l.split()[1] for l in git("git", "ls-remote", "--tags", "origin").splitlines() if "refs/tags/" in l]
res["tagsRemotas"] = tags

# --- refs locais e contencao
locais = {}
for l in git("git", "for-each-ref", "--format=%(objectname) %(refname:short)", "refs/heads").splitlines():
    sha, nome = l.split(" ", 1)
    locais[nome] = sha
res["headsLocais"] = len(locais)
MAIN = rem.get("main", "")
lstri = git("git", "ls-remote", "origin", "refs/heads/main").split()
MAIN = lstri[0] if lstri else MAIN
res["mainRemota"] = MAIN
itens = []
for nome, sha in sorted(locais.items()):
    rsha = rem.get(nome)
    cont = subprocess.run(["git", "merge-base", "--is-ancestor", sha, "origin/main"], cwd=RAIZ).returncode == 0
    so_local = rsha is None
    it = {"branch": nome, "local": sha, "remoto": rsha,
          "igual": (rsha == sha), "contido_na_main": cont, "so_local": so_local}
    if so_local and not cont:
        it["observacao"] = "ponta local sem remoto e fora da main"
    itens.append(it)
res["branchesLocais"] = itens
res["soLocaisNaoContidasNaMain"] = [i["branch"] for i in itens if i["so_local"] and not i["contido_na_main"]]
res["divergentes"] = [i for i in itens if i["remoto"] and i["remoto"] != i["local"]]

# --- PRs
st, prs = api("/repos/%s/pulls?state=all&per_page=100&sort=created&direction=desc" % REPO)
res["prStatus"] = st
res["prs"] = []
if isinstance(prs, list):
    for p in prs:
        res["prs"].append({"numero": p["number"], "titulo": p["title"][:70], "estado": p["state"],
                           "draft": p.get("draft"), "merged": p.get("merged"),
                           "head": p["head"]["sha"], "headRef": p["head"]["ref"],
                           "base": p["base"]["ref"], "merge_sha": p.get("merge_commit_sha")})
res["abertas"] = [p for p in res["prs"] if p["estado"] == "open"]
res["mescladas"] = [p["numero"] for p in res["prs"] if p["merged"]]
res["rascunho"] = [p["numero"] for p in res["prs"] if p["estado"] == "open" and p["draft"]]

with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)

print("main remota:", MAIN)
print("heads locais/remotas:", res["headsLocais"], "/", res["headsRemotas"])
print("backup/* remotas:", len(res["backupRemotas"]))
print("refs com r42/qoder/continuity:", res["r42ouQoder"])
print("tags:", res["tagsRemotas"])
print("so locais fora da main:", res["soLocaisNaoContidasNaMain"])
print("divergentes:", [(d["branch"], d["local"][:8], d["remoto"][:8]) for d in res["divergentes"]])
print("PRs abertas:", [(p["numero"], "DRAFT" if p["draft"] else "open") for p in res["abertas"]])
print("PRs mescladas:", res["mescladas"])
print("gravado:", OUT)

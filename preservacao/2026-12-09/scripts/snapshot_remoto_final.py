import json
import os
import subprocess
import urllib.error
import urllib.request

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
REPO = "Jonatasbottaro/marcasalao-marketing"


def token():
    p = subprocess.run(["git", "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n",
                       capture_output=True, text=True)
    for l in p.stdout.splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1]
    raise SystemExit("sem token")


TOK = token()


def req(caminho):
    r = urllib.request.Request("https://api.github.com" + caminho,
                               headers={
                                   "Authorization": "Bearer " + TOK,
                                   "Accept": "application/vnd.github+json",
                                   "X-GitHub-Api-Version": "2022-11-28",
                                   "User-Agent": "mkt-backup-01",
                               })
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args),
                          capture_output=True, text=True).stdout


# branches remotas
refs = []
for linha in git("ls-remote", "--heads", "origin").splitlines():
    sha, ref = linha.split("\t")
    refs.append({"branch": ref.replace("refs/heads/", ""), "sha": sha})
refs.sort(key=lambda x: x["branch"])

# branches locais
locais = {}
for linha in git("for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads").splitlines():
    nome, sha = linha.split(" ")
    locais[nome] = sha

for r in refs:
    r["shaLocal"] = locais.get(r["branch"])
    r["correspondencia"] = "SINCRONIZADA" if r["shaLocal"] == r["sha"] else (
        "DIVERGENTE" if r["shaLocal"] else "SEM_LOCAL")

# PRs (todas)
prs = []
pagina = 1
while True:
    st, lote = req("/repos/%s/pulls?state=all&per_page=100&page=%d&sort=created&direction=desc" % (REPO, pagina))
    if st != 200 or not lote:
        break
    prs.extend(lote)
    if len(lote) < 100:
        break
    pagina += 1

prsResumo = []
for p in prs:
    prsResumo.append({
        "numero": p["number"],
        "titulo": p["title"],
        "estado": p["state"],
        "draft": p["draft"],
        "base": p["base"]["ref"],
        "head": p["head"]["ref"],
        "headSha": p["head"]["sha"],
        "merged": p.get("merged"),
        "mergedAt": p.get("merged_at"),
        "mergeCommitSha": p.get("merge_commit_sha"),
        "criadoEm": p.get("created_at"),
        "url": p["html_url"],
    })
prsResumo.sort(key=lambda x: x["numero"])

main_sha = git("ls-remote", "origin", "refs/heads/main").split()[0]

st, cr = req("/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, main_sha))
checksMain = [{"nome": c["name"], "status": c["status"], "conclusao": c.get("conclusion"),
               "app": (c.get("app") or {}).get("slug")} for c in cr.get("check_runs", [])]

saida = {
    "capturadoEm": subprocess.run(["python", "-c", "import datetime;print(datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))"],
                                  capture_output=True, text=True).stdout.strip(),
    "mainRemota": main_sha,
    "totalBranchesRemotas": len(refs),
    "branchesRemotas": refs,
    "branchesLocaisSemRemoto": sorted(set(locais) - {r["branch"] for r in refs}),
    "totalPRs": len(prsResumo),
    "prs": prsResumo,
    "checkRunsDaMain": checksMain,
}

destino = os.path.join(LOGS, "27-ESTADO-REMOTO-FINAL.json")
json.dump(saida, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("gravado:", destino)
print("main:", main_sha)
print("branches remotas:", len(refs))
print("PRs:", len(prsResumo))
print("abertas:", sum(1 for p in prsResumo if p["estado"] == "open"))
print("mescladas:", sum(1 for p in prsResumo if p["merged"]))
print("locais sem remoto:", saida["branchesLocaisSemRemoto"])

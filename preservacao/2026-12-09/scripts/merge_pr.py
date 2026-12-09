import json
import subprocess
import sys
import urllib.error
import urllib.request

REPO = "Jonatasbottaro/marcasalao-marketing"
PR = "61"
EXECUTAR = "--execute" in sys.argv
TITULO = "Merge da PR #61 (documentacao de restauracao pos-formatacao e direcao HF-FIRST-01)"


def token():
    p = subprocess.run(["git", "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n",
                       capture_output=True, text=True)
    for l in p.stdout.splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1]
    raise SystemExit("sem token")


TOK = token()


def req(metodo, caminho, corpo=None):
    dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
    r = urllib.request.Request("https://api.github.com" + caminho, data=dados, method=metodo,
                               headers={
                                   "Authorization": "Bearer " + TOK,
                                   "Accept": "application/vnd.github+json",
                                   "X-GitHub-Api-Version": "2022-11-28",
                                   "User-Agent": "mkt-backup-01",
                                   "Content-Type": "application/json",
                               })
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


st, pr = req("GET", "/repos/%s/pulls/%s" % (REPO, PR))
head = pr["head"]["sha"]
base_sha = pr["base"]["sha"]
print("PR #%s | estado=%s draft=%s mergeable=%s/%s" % (
    PR, pr["state"], pr["draft"], pr.get("mergeable"), pr.get("mergeable_state")))
print("head:", pr["head"]["ref"], head)
print("base:", pr["base"]["ref"], base_sha)

st, runs = req("GET", "/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, head))
bloqueios = []
resumo = []
for cr in runs.get("check_runs", []):
    nome = cr["name"]
    status = cr["status"]
    concl = cr.get("conclusion")
    resumo.append((nome, status, concl))
    if status != "completed":
        bloqueios.append("%s ainda em %s" % (nome, status))
    elif concl not in ("success", "skipped", "neutral"):
        bloqueios.append("%s concluiu como %s" % (nome, concl))

print("\ncheck-runs (%d):" % len(resumo))
for nome, status, concl in resumo:
    print("  %-42s %-12s %s" % (nome, status, concl))

st, main_ref = req("GET", "/repos/%s/git/ref/heads/main" % REPO)
main_atual = main_ref["object"]["sha"]
print("\nmain atual:", main_atual)
if main_atual != base_sha:
    bloqueios.append("base desatualizada: main=%s base=%s" % (main_atual, base_sha))

print("\nBLOQUEIOS:", bloqueios if bloqueios else "nenhum")

if not EXECUTAR:
    print("\nmodo somente leitura; use --execute para mesclar")
    sys.exit(0 if not bloqueios else 2)

if bloqueios:
    print("merge recusado pelos gates")
    sys.exit(2)

st, resp = req("PUT", "/repos/%s/pulls/%s/merge" % (REPO, PR),
               {"commit_title": TITULO, "merge_method": "merge"})
print("\nmerge HTTP", st, "|", json.dumps(resp, ensure_ascii=False)[:400])

st, pr2 = req("GET", "/repos/%s/pulls/%s" % (REPO, PR))
print("merged:", pr2.get("merged"), "| merged_at:", pr2.get("merged_at"),
      "| merge_commit_sha:", pr2.get("merge_commit_sha"))

p = subprocess.run(["git", "ls-remote", "origin", "refs/heads/main"],
                   capture_output=True, text=True, check=True)
print("git ls-remote main:", p.stdout.strip())

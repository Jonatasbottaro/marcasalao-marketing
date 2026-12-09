"""Mede o estado real da PR #62 por SHA, sem confiar na lista agregada nem no monitor."""
import json
import re
import subprocess
import urllib.error
import urllib.request

RAIZ = r"<RAIZ>"
REPO = "jonatasbottaro/marcasalao-marketing"
HEAD = "cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7"
BASE = "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99"
PASTAS = ("f2b393a9", "4679ef2a", "4248c6da", "882eb0d"[:8], HEAD[:8])
SAIDA = RAIZ + r"\.workspace\logs\pre-format-backup\50-PR62-POR-SHA.json"


def git(*args, stdin=None):
    inp = stdin.encode() if isinstance(stdin, str) else stdin
    p = subprocess.run(list(args), capture_output=True, input=inp, cwd=RAIZ)
    return p.stdout.decode("utf-8", "replace")


def token():
    out = git("git", "credential", "fill", stdin="protocol=https\nhost=github.com\n\n")
    for l in out.splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    raise SystemExit("sem token")


TOKEN = token()


def api(path):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        headers={
            "Authorization": "Bearer " + TOKEN,
            "Accept": "application/vnd.github+json",
            "User-Agent": "mkt-backup-01b",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode("utf-8", "replace")[:300]}
    except Exception as e:  # rede instavel: registrar, nao adivinhar
        return 0, {"error": type(e).__name__ + ": " + str(e)[:200]}


res = {"head": HEAD, "base": BASE}
res["ls_remote_main"] = git("git", "ls-remote", "--heads", "origin", "main").split()[:1]
res["ls_remote_docs"] = git("git", "ls-remote", "--heads", "origin", "docs/consolidacao-final-2026-12-09").split()[:1]

st, pr = api("/repos/%s/pulls/62" % REPO)
res["pr_status"] = st
if st == 200:
    res["pr"] = {
        "state": pr.get("state"),
        "draft": pr.get("draft"),
        "merged": pr.get("merged"),
        "head": pr["head"]["sha"],
        "base": pr["base"]["sha"],
        "mergeable": pr.get("mergeable"),
        "mergeable_state": pr.get("mergeable_state"),
        "commits": pr.get("commits"),
        "changed_files": pr.get("changed_files"),
        "additions": pr.get("additions"),
        "deletions": pr.get("deletions"),
    }
else:
    res["pr"] = pr

st, cr = api("/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, HEAD))
runs = cr.get("check_runs", []) if st == 200 else []
res["head_check_runs"] = [
    {
        "name": c["name"],
        "status": c["status"],
        "conclusion": c.get("conclusion"),
        "head_sha": c["head_sha"],
        "started": c.get("started_at"),
        "html": c.get("html_url"),
    }
    for c in runs
]
res["head_por_conclusao"] = {}
for c in runs:
    k = "%s/%s" % (c["status"], c.get("conclusion"))
    res["head_por_conclusao"][k] = res["head_por_conclusao"].get(k, 0) + 1

# Quantos check-runs o GitHub agregou para a PR (pode misturar pontas superadas)
st, agg = api("/repos/%s/pulls/62/check-runs?per_page=100" % REPO)
if st == 200:
    res["agregado_por_sha"] = {}
    res["agregado_cancelados"] = []
    for c in agg.get("check_runs", []):
        res["agregado_por_sha"][c["head_sha"][:8]] = res["agregado_por_sha"].get(c["head_sha"][:8], 0) + 1
        if c.get("conclusion") == "cancelled":
            res["agregado_cancelados"].append({"sha": c["head_sha"][:8], "name": c["name"], "status": c["status"]})
else:
    res["agregado"] = agg

st, rv = api("/repos/%s/pulls/62/reviews?per_page=100" % REPO)
res["reviews"] = len(rv) if isinstance(rv, list) else rv

with open(SAIDA, "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)

print("main:", res["ls_remote_main"], "| docs:", res["ls_remote_docs"])
print("PR:", res.get("pr"))
print("runs na HEAD:", len(res["head_check_runs"]), res["head_por_conclusao"])
for c in res["head_check_runs"]:
    print("   %-56s %s/%s  head=%s" % (c["name"][:56], c["status"], c["conclusion"], c["head_sha"][:8]))
print("agregado por sha:", res.get("agregado_por_sha"))
print("cancelados no agregado:", res.get("agregado_cancelados"))
print("reviews:", res["reviews"])
print("gravado:", SAIDA)

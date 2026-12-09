import json
import subprocess
import sys
import urllib.request

REPO = "Jonatasbottaro/marcasalao-marketing"
PR = sys.argv[1] if len(sys.argv) > 1 else "61"


def token():
    p = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n",
        capture_output=True, text=True,
    )
    for linha in p.stdout.splitlines():
        if linha.startswith("password="):
            return linha.split("=", 1)[1]
    raise SystemExit("sem token no credential helper: " + p.stdout + p.stderr)


TOK = token()


def get(caminho):
    req = urllib.request.Request(
        "https://api.github.com" + caminho,
        headers={
            "Authorization": "Bearer " + TOK,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "mkt-backup-01",
        },
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode("utf-8"))


pr = get("/repos/%s/pulls/%s" % (REPO, PR))
print("numero:", pr["number"])
print("titulo:", pr["title"])
print("estado:", pr["state"], "| draft:", pr["draft"])
print("base:", pr["base"]["ref"], pr["base"]["sha"])
print("head:", pr["head"]["ref"], pr["head"]["sha"])
print("mergeable:", pr.get("mergeable"), "| mergeable_state:", pr.get("mergeable_state"))
print("commits:", pr["commits"], "| arquivos:", pr["changed_files"],
      "| +%s/-%s" % (pr["additions"], pr["deletions"]))
print("merged:", pr.get("merged"), "| merged_at:", pr.get("merged_at"),
      "| merge_commit_sha:", pr.get("merge_commit_sha"))

head = pr["head"]["sha"]
runs = get("/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, head))
print("\ncheck-runs:", runs.get("total_count"))
vistos = {}
for cr in runs.get("check_runs", []):
    chave = (cr["name"], cr.get("app", {}).get("slug"))
    vistos.setdefault(chave, []).append(cr)
for (nome, app), lista in sorted(vistos.items()):
    for cr in lista:
        print("  %-42s %-12s %-10s run=%s os=%s" % (
            nome, cr["status"], cr.get("conclusion"),
            cr.get("run_id"), cr.get("name", "")[:0] or "-"))

status = get("/repos/%s/commits/%s/status" % (REPO, head))
print("\nstatus combinado:", status.get("state"))
for st in status.get("statuses", []):
    print("  %-30s %s" % (st["context"], st["state"]))

revs = get("/repos/%s/pulls/%s/reviews" % (REPO, PR))
print("\nrevisoes:", len(revs))
for rv in revs:
    print("  %s | %s | %s" % (rv["user"]["login"], rv["state"], rv.get("submitted_at")))

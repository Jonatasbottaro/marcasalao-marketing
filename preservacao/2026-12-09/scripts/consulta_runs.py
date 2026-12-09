import json
import subprocess
import urllib.request

REPO = "Jonatasbottaro/marcasalao-marketing"
BRANCH = "docs/restauracao-pos-formatacao-2026-12-08"


def token():
    p = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n",
        capture_output=True, text=True,
    )
    for linha in p.stdout.splitlines():
        if linha.startswith("password="):
            return linha.split("=", 1)[1]
    raise SystemExit("sem token")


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


runs = get("/repos/%s/actions/runs?branch=%s&per_page=30" % (REPO, BRANCH))
print("workflow_runs:", runs.get("total_count"))
for r in runs.get("workflow_runs", []):
    print("\nrun %s | %s | %s | %s" % (r["id"], r["name"], r["status"], r["conclusion"]))
    print("  head_sha:", r["head_sha"])
    print("  criado:", r["created_at"], "| iniciado:", r["run_started_at"],
          "| atualizado:", r["updated_at"])
    jobs = get("/repos/%s/actions/runs/%s/jobs?per_page=100" % (REPO, r["id"]))
    for j in jobs.get("jobs", []):
        print("   job %-46s %-12s %-10s ini=%s fim=%s" % (
            j["name"], j["status"], j.get("conclusion"),
            j.get("started_at"), j.get("completed_at")))

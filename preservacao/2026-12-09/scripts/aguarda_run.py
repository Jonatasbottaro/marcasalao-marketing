import json
import subprocess
import sys
import time
import urllib.request

REPO = "Jonatasbottaro/marcasalao-marketing"
RUN = sys.argv[1] if len(sys.argv) > 1 else "48214416841"
LIMITE = int(sys.argv[2]) if len(sys.argv) > 2 else 900


def token():
    p = subprocess.run(["git", "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n",
                       capture_output=True, text=True)
    for l in p.stdout.splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1]
    raise SystemExit("sem token")


TOK = token()


def get(c):
    req = urllib.request.Request("https://api.github.com" + c, headers={
        "Authorization": "Bearer " + TOK,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "mkt-backup-01",
    })
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode("utf-8"))


anterior = None
inicio = time.time()
while time.time() - inicio < LIMITE:
    jobs = get("/repos/%s/actions/runs/%s/jobs?per_page=100" % (REPO, RUN))
    estado = tuple((j["name"], j["status"], j.get("conclusion")) for j in jobs.get("jobs", []))
    if estado != anterior:
        for nome, status, concl in estado:
            print("job %s | %s | %s" % (nome, status, concl), flush=True)
        anterior = estado
    if all(j["status"] == "completed" for j in jobs.get("jobs", [])):
        run = get("/repos/%s/actions/runs/%s" % (REPO, RUN))
        print("RUN %s CONCLUIDO status=%s conclusion=%s" % (
            RUN, run["status"], run["conclusion"]), flush=True)
        break
    time.sleep(45)
else:
    print("TIMEOUT aguardando run %s" % RUN, flush=True)

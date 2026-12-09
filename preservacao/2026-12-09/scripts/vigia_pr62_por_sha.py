import json
import os
import subprocess
import urllib.request

RAIZ = r"<RAIZ>"
HEAD = "cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7"
STATE = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "vigia-pr62-estado.txt")
REPO = "Jonatasbottaro/marcasalao-marketing"
OK = ("success", "skipped", "neutral")


def token():
    p = subprocess.run(["git", "credential", "fill"], cwd=RAIZ,
                       input="protocol=https\nhost=github.com\n\n".encode(),
                       capture_output=True)
    for l in p.stdout.decode(errors="replace").splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    raise SystemExit("sem token")


def api(url):
    req = urllib.request.Request("https://api.github.com" + url,
                                 headers={"Authorization": "token " + token(),
                                          "Accept": "application/vnd.github+json",
                                          "User-Agent": "mktbackup01b"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


runs = [c for c in api("/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, HEAD)).get("check_runs", [])
        if c.get("head_sha") == HEAD]

melhor = {}
for c in runs:
    atual = melhor.get(c["name"])
    if atual is None or c.get("id", 0) > atual.get("id", 0):
        melhor[c["name"]] = c

novo = ";".join("%s=%s/%s" % (n, r["status"], r.get("conclusion")) for n, r in sorted(melhor.items()))
antigo = open(STATE, encoding="utf-8").read().strip() if os.path.exists(STATE) else ""

if novo != antigo:
    with open(STATE, "w", encoding="utf-8") as fh:
        fh.write(novo)
    print("ESTADO PR #62 cc8dc7ae -> " + novo, flush=True)
    if melhor and all(r["status"] == "completed" for r in melhor.values()):
        ruins = [n for n, r in sorted(melhor.items()) if r.get("conclusion") not in OK]
        if ruins:
            print("TODOS_CONCLUIDOS_COM_FALHA " + ",".join(ruins), flush=True)
        else:
            print("TODOS_CONCLUIDOS_VERDE", flush=True)

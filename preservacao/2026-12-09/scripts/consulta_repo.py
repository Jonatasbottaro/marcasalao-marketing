import json
import subprocess
import urllib.request

REPO = "Jonatasbottaro/marcasalao-marketing"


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
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


st, repo = get("/repos/" + REPO)
print("visibilidade:", repo.get("visibility"), "| privado:", repo.get("private"))
print("default_branch:", repo.get("default_branch"))
print("size:", repo.get("size"), "| forks:", repo.get("forks_count"),
      "| watchers:", repo.get("watchers_count"))
print("arquivado:", repo.get("archived"), "| desabilitado:", repo.get("disabled"))
print("security_and_analysis:", json.dumps(repo.get("security_and_analysis"), ensure_ascii=False))
print("permissoes do token:", json.dumps(repo.get("permissions"), ensure_ascii=False))

st, prot = get("/repos/%s/branches/main/protection" % REPO)
print("\nprotecao main: HTTP", st)
if st == 200:
    print(json.dumps(prot, ensure_ascii=False)[:1200])
else:
    print(str(prot)[:300])

st, rules = get("/repos/%s/rulesets" % REPO)
print("\nrulesets: HTTP", st)
if st == 200:
    print(json.dumps(rules, ensure_ascii=False)[:800])
else:
    print(str(rules)[:300])

st, collab = get("/repos/%s/collaborators" % REPO)
print("\ncolaboradores: HTTP", st)
if st == 200:
    print("total:", len(collab), "| logins:", [c["login"] for c in collab])
else:
    print(str(collab)[:200])

st, hooks = get("/repos/%s/hooks" % REPO)
print("\nwebhooks: HTTP", st)
if st == 200:
    print("total:", len(hooks))
else:
    print(str(hooks)[:200])

st, keys = get("/repos/%s/keys" % REPO)
print("deploy keys: HTTP", st, "| total:", len(keys) if st == 200 else "-")

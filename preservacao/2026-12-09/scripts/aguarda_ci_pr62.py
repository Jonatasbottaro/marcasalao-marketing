"""Aguarda o ultimo check da head viva da PR #62, com re-leitura direta (sem confiar em vigia).

Imprime so transicoes e sai quando nenhum check da head estiver in_progress, ou no teto.
"""
import datetime
import json
import subprocess
import sys
import time
import urllib.request

RAIZ = r"<RAIZ>"
REPO = "Jonatasbottaro/marcasalao-marketing"
TETO = int(sys.argv[1]) if len(sys.argv) > 1 else 500
OK = ("success", "skipped", "neutral")


def token():
    p = subprocess.run(["git", "-C", RAIZ, "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n".encode(), capture_output=True)
    for l in p.stdout.decode(errors="replace").splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    raise SystemExit("sem token")


def head_viva():
    p = subprocess.run(["git", "-C", RAIZ, "ls-remote", "--heads", "origin",
                        "refs/heads/docs/consolidacao-final-2026-12-09"], capture_output=True)
    linha = p.stdout.decode(errors="replace").strip()
    return linha.split()[0] if linha else ""


def agregado(sha):
    r = urllib.request.Request(
        "https://api.github.com/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, sha),
        headers={"Authorization": "Bearer " + token(), "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "mkt-backup-01b"})
    with urllib.request.urlopen(r, timeout=60) as x:
        dados = json.loads(x.read().decode("utf-8"))
    melhor = {}
    for c in dados.get("check_runs", []):
        if c.get("head_sha") != sha:
            continue
        atual = melhor.get(c["name"])
        if atual is None or c.get("id", 0) > atual.get("id", 0):
            melhor[c["name"]] = c
    return melhor


print("head ao vivo:", head_viva())
fim = time.time() + TETO
ultimo = None
while time.time() < fim:
    sha = head_viva()
    try:
        m = agregado(sha)
    except Exception as e:
        print("erro ao ler (%s)" % type(e).__name__, flush=True)
        time.sleep(45)
        continue
    assin = ";".join("%s=%s/%s" % (n, c["status"], c.get("conclusion") or "-")
                     for n, c in sorted(m.items()))
    if assin != ultimo:
        print("%s  %s" % (datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%S"), assin),
              flush=True)
        ultimo = assin
    if m and all(c["status"] == "completed" for c in m.values()):
        ruins = [n for n, c in sorted(m.items()) if (c.get("conclusion") or "") not in OK]
        print("CONCLUIDO semFalha=%s ruins=%s" % (not ruins, ruins or "nenhum"), flush=True)
        sys.exit(0 if not ruins else 2)
    time.sleep(45)
print("TETO atingido; ainda em andamento:", flush=True)
print(ultimo, flush=True)
sys.exit(3)

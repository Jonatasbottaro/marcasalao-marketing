"""Vigia os check-runs da PR #62 e imprime uma linha por TRANSICAO de estado.

Nao imprime relogio nem heartbeat: a assinatura e apenas o conjunto de estados.
Sai quando todos os checks estiverem concluidos.
"""
import json
import subprocess
import sys
import time
import urllib.request

RAIZ = r"<RAIZ>"
REPO = "Jonatasbottaro/marcasalao-marketing"
PR = 62
HEAD_SHA = "cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7"
INTERVALO = 120


def token():
    p = subprocess.run(["git", "-C", RAIZ, "credential", "fill"],
                       input=b"protocol=https\nhost=github.com\n\n", capture_output=True)
    for linha in p.stdout.decode(errors="replace").split("\n"):
        if linha.startswith("password="):
            return linha.split("=", 1)[1].strip()
    raise SystemExit("sem token")


def checks():
    req = urllib.request.Request(
        "https://api.github.com/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, HEAD_SHA),
        headers={"Authorization": "Bearer " + token(),
                 "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28",
                 "User-Agent": "mkt-backup-01b"},
    )
    with urllib.request.urlopen(req) as r:
        dados = json.loads(r.read().decode("utf-8"))
    return sorted((c["name"], c["status"], c["conclusion"] or "-") for c in dados.get("check_runs", []))


anterior = None
while True:
    try:
        atual = checks()
    except Exception as e:
        print("ERRO ao ler checks: %s" % type(e).__name__, flush=True)
        time.sleep(INTERVALO)
        continue
    if atual != anterior:
        print("PR#%d checks=%d | %s" % (
            PR, len(atual),
            " ; ".join("%s=%s/%s" % (n, s, c) for n, s, c in atual)), flush=True)
        anterior = atual
    if atual and all(s == "completed" for _, s, _ in atual):
        print("PR#%d TODOS CONCLUIDOS" % PR, flush=True)
        sys.exit(0)
    time.sleep(INTERVALO)

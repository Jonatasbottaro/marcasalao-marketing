"""Leitura crua dos check-runs da head viva da PR #62, com id e head_sha.

Motivo: o vigia antigo imprime o conjunto cru sem filtrar por head_sha nem agrupar por id, e as
duas ultima notificacoes dele (HyperFrames "cancelled" / windows "render real" success)
contradizem a medicao filtrada. Aqui cada linha e identificada, e o agregado usa o maior id
por nome - a semantica de "ultima tentativa" que o gate M09 exige. Somente leitura.
"""
import json
import os
import subprocess
import urllib.request

RAIZ = r"<RAIZ>"
REPO = "Jonatasbottaro/marcasalao-marketing"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")


def token():
    p = subprocess.run(["git", "-C", RAIZ, "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n".encode(), capture_output=True)
    for l in p.stdout.decode(errors="replace").splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    raise SystemExit("sem token")


TOK = token()


def api(url):
    r = urllib.request.Request("https://api.github.com" + url,
                               headers={"Authorization": "Bearer " + TOK,
                                        "Accept": "application/vnd.github+json",
                                        "X-GitHub-Api-Version": "2022-11-28",
                                        "User-Agent": "mkt-backup-01b"})
    with urllib.request.urlopen(r, timeout=60) as x:
        return json.loads(x.read().decode("utf-8"))


head = api("/repos/%s/pulls/62" % REPO)["head"]["sha"]
print("head viva da PR #62:", head)
p = subprocess.run(["git", "-C", RAIZ, "ls-remote", "--heads", "origin",
                    "refs/heads/docs/consolidacao-final-2026-12-09"], capture_output=True)
linha = p.stdout.decode(errors="replace").strip()
print("branch no remoto:", linha.split()[0] if linha else "AUSENTE")

dados = api("/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, head)).get("check_runs", [])
print("runs brutos no endpoint da head:", len(dados))
print()
print("%-8s %-10s %-46s %-12s %-10s %s" % ("id", "head_sha", "nome", "status", "conclusao", "inicio"))
for c in sorted(dados, key=lambda x: (x["name"], x.get("id", 0))):
    print("%-8s %-10s %-46s %-12s %-10s %s" % (
        c.get("id"), (c.get("head_sha") or "")[:9], c["name"], c["status"],
        c.get("conclusion") or "-", (c.get("started_at") or "")[11:19]))

melhor = {}
for c in dados:
    atual = melhor.get(c["name"])
    if atual is None or c.get("id", 0) > atual.get("id", 0):
        melhor[c["name"]] = c
OK = ("success", "skipped", "neutral")
print("\nagregado por nome (maior id):")
for n, c in sorted(melhor.items()):
    print("  %-46s %-12s %-10s head=%s" % (n, c["status"], c.get("conclusion") or "-",
                                           (c.get("head_sha") or "")[:9]))
pend = [n for n, c in sorted(melhor.items()) if c["status"] != "completed"]
ruins = [n for n, c in sorted(melhor.items())
         if c["status"] == "completed" and (c.get("conclusion") or "") not in OK]
print("\nEM_ANDAMENTO:", pend or "nenhum")
print("CONCLUIDOS_NAO_OK:", ruins or "nenhum")
print("M09:", "ATENDIDO" if not pend and not ruins else "BLOQUEADO")

doc = {"head": head, "bruto": len(dados),
       "runs": [{"id": c.get("id"), "head_sha": c.get("head_sha"), "nome": c["name"],
                 "status": c["status"], "conclusao": c.get("conclusion"),
                 "startedAt": c.get("started_at"), "completedAt": c.get("completed_at")}
                for c in sorted(dados, key=lambda x: (x["name"], x.get("id", 0)))],
       "agregadoMaiorId": {n: {"status": c["status"], "conclusao": c.get("conclusion"),
                               "head_sha": c.get("head_sha"), "id": c.get("id")}
                           for n, c in sorted(melhor.items())},
       "emAndamento": pend, "concluidosNaoOk": ruins,
       "m09": "ATENDIDO" if not pend and not ruins else "BLOQUEADO"}
import datetime
doc["medidoEm"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
dest = os.path.join(LOGS, "65-CI-HEAD-PR62-COM-ID.json")
json.dump(doc, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\ngravado:", dest.replace(RAIZ, "<RAIZ>"))

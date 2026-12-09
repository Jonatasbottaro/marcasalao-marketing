"""Monta a tabela de consolidacao de branches: SHA local, SHA remoto, divergencia,
distancia para a main e PRs abertas. Somente leitura.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"


def git(*args):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")


locais = git("for-each-ref", "--format=%(refname:short)\t%(objectname)", "refs/heads").stdout.splitlines()
remotos = {}
for l in git("for-each-ref", "--format=%(refname:short)\t%(objectname)", "refs/remotes/origin").stdout.splitlines():
    nome, sha = l.split("\t")
    remotos[nome.replace("origin/", "", 1)] = sha

mainSha = remotos.get("main", "")

prs = subprocess.run(
    ["gh", "pr", "list", "--state", "open", "--limit", "100", "--json", "number,headRefName,baseRefName,isDraft,title,mergeable,statusCheckRollup"],
    capture_output=True,
    text=True,
    encoding="utf-8",
    cwd=RAIZ,
)
prsJson = json.loads(prs.stdout) if prs.returncode == 0 and prs.stdout.strip() else []
prPorHead = {}
for p in prsJson:
    prPorHead.setdefault(p["headRefName"], []).append(
        {
            "numero": p["number"],
            "base": p["baseRefName"],
            "draft": p["isDraft"],
            "titulo": p["title"],
            "mergeable": p.get("mergeable"),
            "checks": [
                {"nome": c.get("name") or c.get("context"), "status": c.get("status"), "conclusao": c.get("conclusion")}
                for c in (p.get("statusCheckRollup") or [])
            ],
        }
    )

linhas = []
for l in locais:
    nome, sha = l.split("\t")
    remoto = remotos.get(nome)
    if remoto is None:
        estado = "SEM_REMOTO"
        ahead = behind = None
    elif remoto == sha:
        estado = "SINCRONIZADA"
        ahead = behind = 0
    else:
        cnt = git("rev-list", "--left-right", "--count", f"{sha}...{remoto}").stdout.strip()
        a, b = (cnt.split() + ["?", "?"])[:2]
        ahead, behind = int(a), int(b)
        estado = "DIVERGENTE" if ahead and behind else ("REMOTO_NA_FRENTE" if behind else "LOCAL_NA_FRENTE")
    if mainSha:
        cnt2 = git("rev-list", "--left-right", "--count", f"{sha}...{mainSha}").stdout.strip()
        a2, b2 = (cnt2.split() + ["?", "?"])[:2]
        aheadMain, behindMain = int(a2), int(b2)
    else:
        aheadMain = behindMain = None
    linhas.append(
        {
            "branch": nome,
            "shaLocal": sha,
            "shaRemoto": remoto,
            "correspondencia": estado,
            "aheadRemoto": ahead,
            "behindRemoto": behind,
            "aheadMain": aheadMain,
            "behindMain": behindMain,
            "prsAbertas": prPorHead.get(nome, []),
        }
    )

destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "21-CONSOLIDACAO-BRANCHES.json")
json.dump({"mainRemota": mainSha, "branches": linhas, "prsAbertas": prsJson}, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print(f"{'branch':52s} {'estado':18s} {'a/b remoto':12s} {'a/b main':10s} PRs")
for x in sorted(linhas, key=lambda y: y["branch"]):
    prs_txt = ",".join(f"#{p['numero']}{'(draft)' if p['draft'] else ''}" for p in x["prsAbertas"])
    print(
        f"{x['branch']:52s} {x['correspondencia']:18s} "
        f"{str(x['aheadRemoto'])+'/'+str(x['behindRemoto']):12s} "
        f"{str(x['aheadMain'])+'/'+str(x['behindMain']):10s} {prs_txt}"
    )
print()
print("PRs abertas (resumo):")
for p in prsJson:
    checks = p.get("statusCheckRollup") or []
    ok = sum(1 for c in checks if c.get("conclusion") == "SUCCESS")
    fail = sum(1 for c in checks if c.get("conclusion") == "FAILURE")
    pend = sum(1 for c in checks if c.get("status") in ("IN_PROGRESS", "QUEUED", "PENDING"))
    print(f"  #{p['number']:3d} base={p['baseRefName']:10s} draft={p['isDraft']!s:5s} checks ok/fail/pend={ok}/{fail}/{pend}  {p['headRefName']}")

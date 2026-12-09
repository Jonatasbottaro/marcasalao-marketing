import json
import subprocess

RAIZ = r"<RAIZ>"
OUT = RAIZ + "/.workspace/logs/pre-format-backup/56-ALCANCALEBILIDADE-REMOTA.json"


def g(*a):
    r = subprocess.run(["git", "--no-optional-locks"] + list(a), cwd=RAIZ, capture_output=True)
    return r.returncode, r.stdout.decode(errors="replace").strip()


loss = json.load(open(RAIZ + "/.workspace/logs/pre-format-backup/47-AUDITORIA-PERDAS-FINAIS.json", encoding="utf-8"))
tips = [(x["branch"], x["localSha"]) for x in loss["pontasLocaisDivergentes"]]

rc, out = g("ls-remote", "origin")
remotesha = {}
for l in out.splitlines():
    if l.strip():
        sha, ref = l.split("\t")
        remotesha[ref] = sha

res = []
for nome, sha in tips:
    alc = []
    for ref, rsha in remotesha.items():
        if not ref.startswith("refs/heads/"):
            continue
        rc2, _ = g("merge-base", "--is-ancestor", sha, rsha)
        if rc2 == 0:
            alc.append(ref)
    res.append({
        "branch": nome,
        "localSha": sha,
        "refs_remotas_que_a_alcancam": len(alc),
        "exemplos": sorted(alc)[:4],
        "alcancavel_no_remoto": len(alc) > 0,
    })

doc = {
    "fonte_dos_pontas": "47-AUDITORIA-PERDAS-FINAIS.json -> pontasLocaisDivergentes",
    "metodo": "git ls-remote origin + git merge-base --is-ancestor <ponta> <sha_remoto> para cada refs/heads/*",
    "total_pontas": len(res),
    "alcancaveis_por_refs_remotas": sum(1 for r in res if r["alcancavel_no_remoto"]),
    "nao_alcancaveis": [r["branch"] for r in res if not r["alcancavel_no_remoto"]],
    "pontas": res,
}
with open(OUT, "w", encoding="utf-8") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=2)
print(json.dumps({k: v for k, v in doc.items() if k != "pontas"}, ensure_ascii=False, indent=2))
for r in res:
    print(r["branch"], r["localSha"], r["refs_remotas_que_a_alcancam"], r["exemplos"][:2])

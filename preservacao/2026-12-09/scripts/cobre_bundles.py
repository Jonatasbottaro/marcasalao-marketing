"""Classifica cada ref remota pela cobertura dos bundles ja existentes.

Leitura apenas: fetch sem --prune, bundle list-heads, merge-base --is-ancestor.
Objetivo: decidir exatamente o que o bundle complementar 3 precisa cobrir,
sem duplicar o que ja esta nos bundles 1 e 2.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
B1 = os.path.join(RAIZ, ".workspace", "archives", "pre-format-2026-12-08",
                  "bundle", "backup-pre-format-2026-12-08.bundle")
B2 = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09",
                  "bundles", "backup-complementar-2026-12-09.bundle")


def git(*a, check=False):
    r = subprocess.run(["git", "-C", RAIZ, *a], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit("git %s falhou: %s" % (" ".join(a), r.stderr.strip()[:300]))
    return r


f = git("fetch", "origin")
print("fetch rc:", f.returncode, (f.stderr or "").strip()[-300:])

tips = []
for nome, caminho in (("bundle1", B1), ("bundle2", B2)):
    r = git("bundle", "list-heads", caminho, check=True)
    pares = [l.split(maxsplit=1) for l in r.stdout.splitlines() if l.strip()]
    print("%s: %d refs" % (nome, len(pares)))
    for sha, ref in pares:
        tips.append((sha, ref, nome))

sha_tipos = {s for s, _, _ in tips}

linhas = git("ls-remote", "--heads", "origin", check=True).stdout.splitlines()
remotas = []
for l in linhas:
    sha, ref = l.split("\t")
    remotas.append((sha, ref))
print("\nrefs remotas (heads):", len(remotas))

cobertas, nao_cobertas = [], []
for sha, ref in remotas:
    if sha in sha_tipos:
        cobertas.append((sha, ref, "igual a um head dos bundles"))
        continue
    achado = None
    for tsha, tref, origem in tips:
        if git("merge-base", "--is-ancestor", sha, tsha).returncode == 0:
            achado = "%s (%s)" % (tref, origem)
            break
    if achado:
        cobertas.append((sha, ref, "ancestral de " + achado))
    else:
        nao_cobertas.append((sha, ref))

print("cobertas:", len(cobertas), "| nao cobertas:", len(nao_cobertas))
print("\nNAO COBERTAS PELOS BUNDLES 1 E 2:")
for sha, ref in nao_cobertas:
    print("  %-64s %s" % (ref, sha))

# tags?
tg = git("ls-remote", "--tags", "origin").stdout.splitlines()
print("\nrefs de tags:", len(tg))

saida = {
    "fetchRc": f.returncode,
    "bundlesExistentes": [
        {"bundle": n, "caminho": os.path.basename(c),
         "refs": len([1 for s, r, o in tips if o == n])}
        for n, c in (("bundle1", B1), ("bundle2", B2))
    ],
    "refsRemotasTotais": len(remotas),
    "cobertas": [{"sha": s, "ref": r, "motivo": m} for s, r, m in cobertas],
    "naoCobertas": [{"sha": s, "ref": r} for s, r in nao_cobertas],
    "tagsRemotas": len(tg),
}
json.dump(saida, open(os.path.join(LOGS, "35-COBERTURA-BUNDLES.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("\nevidencia: .workspace/logs/pre-format-backup/35-COBERTURA-BUNDLES.json")

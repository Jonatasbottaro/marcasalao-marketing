"""Mede o que existe em .workspace (tmp, logs, archives) e nao esta publicado em nenhuma
branch de preservacao, por identidade de blob git. Somente leitura.
"""
import collections
import hashlib
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
CLONE = os.path.join(RAIZ, ".workspace", "clones", "recuperacao-w")
REFS = ["origin/backup/pre-format-2026-12-08", "origin/backup/studio-restante-2026-12-08"]
IGNORAR_DIRS = {"node_modules", ".venv", "venv", "dist", "build", "__pycache__", ".git", "pw-browsers", "gitbash", "pyvenv"}
ALVOS = [".workspace/tmp", ".workspace/logs", ".workspace/archives"]


def git(*args):
    return subprocess.run(["git", "-C", CLONE, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")


publicados = set()
for ref in REFS:
    for l in git("ls-tree", "-r", ref).stdout.splitlines():
        meta = l.split("\t", 1)[0].split()
        if len(meta) >= 3 and meta[1] == "blob":
            publicados.add(meta[2])

print("blobs publicados distintos:", len(publicados))

resumo = {}
naoPublicados = []
for alvo in ALVOS:
    base = os.path.join(RAIZ, alvo.replace("/", os.sep))
    if not os.path.isdir(base):
        continue
    cont = collections.Counter()
    bytesNao = collections.Counter()
    for r, ds, fs in os.walk(base):
        ds[:] = [d for d in ds if d not in IGNORAR_DIRS]
        for f in fs:
            full = os.path.join(r, f)
            try:
                data = open(full, "rb").read()
            except OSError:
                continue
            blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            if blob in publicados:
                cont["publicado"] += 1
                continue
            rel = os.path.relpath(full, base).replace(os.sep, "/")
            ext = os.path.splitext(rel)[1].lower() or "(sem)"
            cont["nao_" + ext] += 1
            bytesNao[ext] += len(data)
            naoPublicados.append({"alvo": alvo, "rel": rel, "bytes": len(data), "ext": ext, "sha256": hashlib.sha256(data).hexdigest()})
    resumo[alvo] = {"contagem": dict(cont), "bytesNaoPublicados": dict(bytesNao)}

destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "22-LACUNAS-WORKSPACE.json")
json.dump({"resumo": resumo, "naoPublicados": naoPublicados}, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

for alvo, v in resumo.items():
    print("==", alvo)
    for k, n in sorted(v["contagem"].items(), key=lambda x: -x[1])[:18]:
        b = v["bytesNaoPublicados"].get(k.replace("nao_", ""), 0)
        print(f"   {k:22s} {n:7d}  {b:>14,} B")
print("total nao publicados:", len(naoPublicados), "bytes:", f"{sum(x['bytes'] for x in naoPublicados):,}")

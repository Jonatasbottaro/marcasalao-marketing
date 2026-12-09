import json
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
SAIDA = RAIZ + "/.workspace/logs/pre-format-backup/25-REFS-REMOTAS.json"

p = subprocess.run(["git", "-C", RAIZ, "ls-remote", "--heads", "origin"],
                   capture_output=True, text=True, check=True)
remotas = {}
for linha in p.stdout.splitlines():
    partes = linha.split()
    if len(partes) == 2:
        sha, ref = partes
        remotas[ref.replace("refs/heads/", "")] = sha

locais = {}
p2 = subprocess.run(["git", "-C", RAIZ, "for-each-ref",
                     "--format=%(refname:short)\t%(objectname)", "refs/heads/"],
                    capture_output=True, text=True, check=True)
for linha in p2.stdout.splitlines():
    partes = linha.split("\t")
    if len(partes) == 2:
        locais[partes[0]] = partes[1]

correspondencia = {}
for nome, sha in sorted(remotas.items()):
    local = locais.get(nome)
    if local is None:
        estado = "SEM_LOCAL"
    elif local == sha:
        estado = "SINCRONIZADA"
    else:
        estado = "DIVERGENTE"
    correspondencia[nome] = {"shaRemoto": sha, "shaLocal": local, "estado": estado}

so_local = sorted(set(locais) - set(remotas))

doc = {
    "medidoEm": subprocess.run(["date", "-u", "+%Y-%m-%dT%H:%M:%SZ"],
                               capture_output=True, text=True).stdout.strip(),
    "metodo": "git ls-remote --heads origin (evidencia de push independente da mensagem)",
    "totalRefsRemotas": len(remotas),
    "refsRemotas": correspondencia,
    "branchesSoLocais": {n: locais[n] for n in so_local},
}

with open(SAIDA, "w", encoding="utf-8") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=2)

print("refs remotas:", len(remotas))
print("sincronizadas:", sum(1 for v in correspondencia.values() if v["estado"] == "SINCRONIZADA"))
print("divergentes:", [k for k, v in correspondencia.items() if v["estado"] == "DIVERGENTE"])
print("sem local:", [k for k, v in correspondencia.items() if v["estado"] == "SEM_LOCAL"])
print("so locais:", so_local)
print()
for nome in ("main", "docs/restauracao-pos-formatacao-2026-12-08",
             "backup/pre-format-2026-12-08", "backup/studio-restante-2026-12-08",
             "feat/hf-first-01-studio-functional", "feat/r42-presets-comerciais",
             "backup/qoder-continuity-2026-12-08"):
    print("%-46s %s" % (nome, correspondencia.get(nome, {}).get("shaRemoto", "AUSENTE")))

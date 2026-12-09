"""Verifica os bundles Git do pacote externo: tamanho, sha256, verify e refs."""
import hashlib
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
DEST = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")


def sha256_arquivo(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True, text=True)


resultado = []
for nome in sorted(os.listdir(os.path.join(DEST, "bundles"))):
    caminho = os.path.join(DEST, "bundles", nome)
    item = {
        "arquivo": nome,
        "caminhoRelativoAoPacote": "bundles/" + nome,
        "bytes": os.path.getsize(caminho),
        "sha256": sha256_arquivo(caminho),
        "mtimeLocal": subprocess.run(["python", "-c",
                                      "import os,sys,datetime;print(datetime.datetime.fromtimestamp(os.path.getmtime(sys.argv[1])).isoformat())",
                                      caminho], capture_output=True, text=True).stdout.strip(),
    }
    v = git("bundle", "verify", caminho)
    item["verifyReturnCode"] = v.returncode
    item["verifySaida"] = [l for l in v.stdout.splitlines() if l.strip()][:12]
    item["verifyErro"] = v.stderr.strip()[:400]
    h = git("bundle", "list-heads", caminho)
    refs = [l.split()[-1] for l in h.stdout.splitlines() if l.strip()]
    item["refsNoBundle"] = len(refs)
    item["refs"] = refs[:200]
    resultado.append(item)

saida = {
    "verificadoEm": subprocess.run(["python", "-c",
                                    "import datetime;print(datetime.datetime.now().strftime('%Y-%m-%dT%H:%M:%S'))"],
                                   capture_output=True, text=True).stdout.strip(),
    "bundles": resultado,
}
destino = os.path.join(LOGS, "29-BUNDLES.json")
json.dump(saida, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
for b in resultado:
    print("%s | %d B | sha256=%s | verify rc=%d | refs=%d" % (
        b["arquivo"], b["bytes"], b["sha256"], b["verifyReturnCode"], b["refsNoBundle"]))
    for l in b["verifySaida"]:
        print("   ", l)
    if b["verifyErro"]:
        print("   ERRO:", b["verifyErro"])

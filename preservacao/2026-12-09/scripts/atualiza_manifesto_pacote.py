import hashlib
import json
import os
import subprocess
import sys

RAIZ = subprocess.run(
    ["git", "rev-parse", "--show-toplevel"],
    capture_output=True, text=True, check=True,
).stdout.strip()

PACOTE = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09")
MANIFESTO = os.path.join(PACOTE, "PACOTE.sha256")

linhas = []
total_bytes = 0
total_arquivos = 0
por_secao = {}

for base, _dirs, arquivos in os.walk(PACOTE):
    for nome in arquivos:
        caminho = os.path.join(base, nome)
        if os.path.abspath(caminho) == os.path.abspath(MANIFESTO):
            continue
        if nome == "inventario-pacote.json":
            continue
        h = hashlib.sha256()
        tam = 0
        with open(caminho, "rb") as fh:
            while True:
                bloco = fh.read(1024 * 1024)
                if not bloco:
                    break
                h.update(bloco)
                tam += len(bloco)
        rel = os.path.relpath(caminho, PACOTE).replace(os.sep, "/")
        linhas.append("%s  %s  %d" % (h.hexdigest(), rel, tam))
        total_bytes += tam
        total_arquivos += 1
        secao = rel.split("/")[0] if "/" in rel else "(raiz)"
        por_secao.setdefault(secao, [0, 0])
        por_secao[secao][0] += 1
        por_secao[secao][1] += tam

linhas.sort(key=lambda l: l.split("  ", 1)[1])
with open(MANIFESTO, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(linhas) + "\n")

with open(MANIFESTO, "rb") as fh:
    sha_manifesto = hashlib.sha256(fh.read()).hexdigest()

resumo = {
    "pacote": PACOTE,
    "arquivos": total_arquivos,
    "bytes": total_bytes,
    "porSecao": {k: {"arquivos": v[0], "bytes": v[1]} for k, v in sorted(por_secao.items())},
    "sha256DoManifestoDoPacote": sha_manifesto,
}
with open(os.path.join(PACOTE, "inventario-pacote.json"), "w", encoding="utf-8") as fh:
    json.dump(resumo, fh, ensure_ascii=False, indent=2)

print(json.dumps(resumo, ensure_ascii=False, indent=2))

"""Confere o pacote externo entrada por entrada, a partir do manifesto publicado.

Prova o que o SS6 e SS9 pedem: existencia real dos arquivos nos destinos registrados, e nao
apenas a presenca de uma linha no manifesto. Somente leitura.
"""
import hashlib
import json
import os
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                      check=True).stdout.strip().replace("\\", "/")
PACOTE = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09")
MAN = os.path.join(PACOTE, "PACOTE.sha256")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")

ok = 0
diver = []
faltando = []
bytes_ok = 0
por_secao = {}

for linha in open(MAN, encoding="utf-8"):
    linha = linha.rstrip("\n")
    if not linha:
        continue
    sha, resto = linha.split("  ", 1)
    caminho, tam = resto.rsplit("  ", 1)
    tam = int(tam)
    absoluto = os.path.join(PACOTE, caminho.replace("/", os.sep))
    secao = caminho.split("/")[0]
    por_secao.setdefault(secao, {"ok": 0, "divergentes": 0, "faltando": 0, "bytes": 0})
    if not os.path.exists(absoluto):
        faltando.append(caminho)
        por_secao[secao]["faltando"] += 1
        continue
    h = hashlib.sha256()
    n = 0
    with open(absoluto, "rb") as fh:
        for bloco in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloco)
            n += len(bloco)
    if h.hexdigest() == sha and n == tam:
        ok += 1
        bytes_ok += n
        por_secao[secao]["ok"] += 1
        por_secao[secao]["bytes"] += n
    else:
        diver.append({"caminho": caminho, "esperado": sha[:16], "obtido": h.hexdigest()[:16],
                      "bytesEsperados": tam, "bytesObtidos": n})
        por_secao[secao]["divergentes"] += 1

doc = {
    "pacote": PACOTE.replace(RAIZ, "<RAIZ>"),
    "manifesto": MAN.replace(RAIZ, "<RAIZ>"),
    "entradasNoManifesto": ok + len(diver) + len(faltando),
    "verificadasIdenticas": ok,
    "divergentes": diver[:20],
    "divergentesTotal": len(diver),
    "ausentes": faltando[:20],
    "ausentesTotal": len(faltando),
    "bytesRecomputados": bytes_ok,
    "porSecao": por_secao,
    "conclusao": "PACOTE INTEGRAL" if not diver and not faltando else "PACOTE COM DESVIOS",
}
json.dump(doc, open(os.path.join(LOGS, "59-VERIFICACAO-PACOTE-EXTERNO.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print(json.dumps({k: v for k, v in doc.items() if k not in ("porSecao", "divergentes", "ausentes")},
                 ensure_ascii=False, indent=2))
print("por secao:")
for s, v in sorted(por_secao.items()):
    print("  %-24s ok=%-6d diver=%-3d falta=%-3d %d B" % (s, v["ok"], v["divergentes"], v["faltando"], v["bytes"]))

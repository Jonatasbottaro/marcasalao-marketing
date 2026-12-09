"""Lista ocorrencias de e-mail em refs publicadas, agrupadas por dominio, com a parte
local mascarada. Nao imprime o endereco completo.
"""
import collections
import json
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
REFS = [
    "origin/backup/pre-format-2026-12-08",
    "origin/backup/studio-restante-2026-12-08",
    "origin/backup/main-dirty-2026-12-08",
    "origin/backup/hf004-dirty-2026-12-08",
    "origin/backup/r42-dirty-2026-12-08",
    "origin/backup/n003-dirty-2026-12-08",
    "origin/backup/i041-index-2026-12-08",
    "origin/backup/i001-pr40-dirty-2026-12-08",
    "origin/backup/i006-rec41-2026-12-08",
    "origin/backup/n003-head-2026-12-08",
    "origin/backup/orphan-i008-2026-12-08",
    "origin/backup/orphan-i009-2026-12-08",
    "origin/backup/qoder-continuity-2026-12-08",
    "origin/backup/sim-i006-compat-2026-12-08",
    "origin/docs/restauracao-pos-formatacao-2026-12-08",
    "origin/main",
]
RX = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
DOMINIOS_REAIS = {"gmail.com", "melhorsalao.com.br", "marcasalao.local", "github.com"}

vistos = set()
ocorr = collections.Counter()
arquivos = collections.defaultdict(set)
for ref in REFS:
    out = subprocess.run(["git", "-C", RAIZ, "ls-tree", "-r", ref], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    for l in out.splitlines():
        meta, path = l.split("\t", 1)
        partes = meta.split()
        if len(partes) < 3 or partes[1] != "blob" or partes[2] in vistos:
            continue
        vistos.add(partes[2])
        blob = subprocess.run(["git", "-C", RAIZ, "cat-file", "blob", partes[2]], capture_output=True).stdout
        if b"\x00" in blob[:4096]:
            continue
        for m in RX.finditer(blob.decode("utf-8", "replace")):
            e = m.group(0).lower()
            dom = e.split("@")[-1]
            if dom not in DOMINIOS_REAIS:
                continue
            local = e.split("@")[0]
            masc = local[:3] + "*" * max(1, len(local) - 3)
            chave = f"{masc}@{dom}"
            ocorr[chave] += 1
            arquivos[chave].add(f"{ref}:{path}")

res = {
    "dominiosConsiderados": sorted(DOMINIOS_REAIS),
    "ocorrencias": {k: v for k, v in ocorr.most_common()},
    "arquivosPorEnderecoMascarado": {k: sorted(v)[:12] for k, v in arquivos.items()},
}
destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "20-EMAILS-PUBLICADOS.json")
json.dump(res, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
for k, v in ocorr.most_common():
    print(f"{v:5d}  {k}")
    for a in sorted(arquivos[k])[:6]:
        print("        ", a)

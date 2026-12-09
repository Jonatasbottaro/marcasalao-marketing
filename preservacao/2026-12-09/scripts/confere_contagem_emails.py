import re
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
REF = "origin/backup/pre-format-2026-12-08"

saida = subprocess.run(
    ["git", "-C", RAIZ, "grep", "-I", "-o", "-E",
     "[A-Za-z0-9._%+-]+@gmail\\.com", REF],
    capture_output=True, text=True, errors="replace",
).stdout

linhas = saida.splitlines()
print("linhas de saida:", len(linhas))
enderecos = {}
for l in linhas:
    partes = l.split(":", 1)
    m = partes[1] if len(partes) > 1 else l
    enderecos[m] = enderecos.get(m, 0) + 1
for e, n in sorted(enderecos.items(), key=lambda kv: -kv[1])[:10]:
    local, dom = e.split("@")
    print("  %s***(%d chars)@%s : %d" % (local[:3], len(local), dom, n))
print("total de matches:", sum(enderecos.values()))

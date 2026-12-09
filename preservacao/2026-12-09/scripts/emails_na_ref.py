import re
import subprocess
import sys

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
REF = sys.argv[1] if len(sys.argv) > 1 else "origin/main"

saida = subprocess.run(
    ["git", "-C", RAIZ, "grep", "-I", "-n", "-E",
     "[A-Za-z0-9._%+-]+@(melhorsalao\\.com\\.br|gmail\\.com)", REF],
    capture_output=True, text=True, errors="replace",
).stdout

padrao = re.compile(r"[A-Za-z0-9._%+-]+@(?:melhorsalao\.com\.br|gmail\.com)")
por_endereco = {}
por_arquivo = {}
for linha in saida.splitlines():
    if ":" not in linha:
        continue
    partes = linha.split(":", 2)
    if len(partes) < 3:
        continue
    arquivo = partes[1]
    for m in padrao.findall(partes[2]):
        por_endereco.setdefault(m, set()).add(arquivo)
        por_arquivo.setdefault(arquivo, set()).add(m)


def mascara(e):
    local, dom = e.split("@")
    if len(local) <= 4:
        return local[:3] + "*" * max(1, len(local) - 3) + "@" + dom
    return local[:3] + "*" * (len(local) - 3) + "@" + dom


print("ref:", REF, "| linhas com hit:", len(saida.splitlines()))
print("arquivos distintos:", len(por_arquivo))
print()
for end, arquivos in sorted(por_endereco.items(), key=lambda kv: -len(kv[1])):
    print("%-40s %3d arquivo(s)" % (mascara(end), len(arquivos)))
    for a in sorted(arquivos):
        print("      ", a)

"""Confere se o token sintetico de prova positiva aparece em outro lugar da estacao.
Nao imprime o valor: apenas conta ocorrencias e lista caminhos.
"""
import os
import re

RAIZ = r"<RAIZ>"
SCRIPT = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "varre_segredos.py")
IGNORAR = {"node_modules", ".venv", "venv", "dist", "build", "__pycache__", "pw-browsers", "gitbash", "pyvenv", ".git"}

txt = open(SCRIPT, encoding="utf-8", errors="replace").read()
m = re.search(r"gh[pousr]_[A-Za-z0-9]{16,}", txt)
if not m:
    raise SystemExit("token nao encontrado no script")
alvo = m.group(0).encode("utf-8")
print("tamanho do token de prova:", len(alvo), "| prefixo:", alvo[:4].decode())

ocorrencias = []
varridos = 0
for base in [".workspace", "."]:
    raiz = os.path.join(RAIZ, base)
    for r, ds, fs in os.walk(raiz):
        ds[:] = [d for d in ds if d not in IGNORAR]
        if base == "." and r.startswith(os.path.join(RAIZ, ".workspace")):
            continue
        for f in fs:
            full = os.path.join(r, f)
            try:
                if os.path.getsize(full) > 4 * 1024 * 1024:
                    continue
                data = open(full, "rb").read()
            except OSError:
                continue
            varridos += 1
            if alvo in data:
                ocorrencias.append(os.path.relpath(full, RAIZ).replace(os.sep, "/"))

print("arquivos varridos:", varridos)
print("arquivos que contem o token:", len(ocorrencias))
for o in ocorrencias[:40]:
    print("   ", o)

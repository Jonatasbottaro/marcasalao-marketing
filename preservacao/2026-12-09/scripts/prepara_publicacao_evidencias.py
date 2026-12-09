"""Copia sanitizada dos artefatos da missao para publicacao em branch remota.

Uso: python prepara_publicacao_evidencias.py <destino>
Regras: caminho absoluto da estacao -> <RAIZ>; e-mails -> mascarados.
"""
import os
import re
import subprocess
import sys

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
DEST = sys.argv[1] if len(sys.argv) > 1 else None
if not DEST:
    raise SystemExit("informe o diretorio de destino")

VARIANTES_RAIZ = set()
for forma in (RAIZ, RAIZ.replace("\\", "/"), RAIZ.replace("/", "\\")):
    VARIANTES_RAIZ.add(forma)
    VARIANTES_RAIZ.add(forma.lower())
    VARIANTES_RAIZ.add(forma.upper())
VARIANTES_RAIZ = sorted(VARIANTES_RAIZ, key=len, reverse=True)

EMAIL = re.compile(r"([A-Za-z0-9._%+-]{1,})@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def mascarar(m):
    local, dom = m.group(1), m.group(2)
    if dom.lower() in ("github.com",):
        return m.group(0)
    if len(local) <= 3:
        return local[:1] + "***@" + dom
    return local[:3] + "***@" + dom


def sanitizar(texto):
    for v in VARIANTES_RAIZ:
        texto = texto.replace(v, "<RAIZ>")
    return EMAIL.sub(mascarar, texto)


os.makedirs(DEST, exist_ok=True)
copiados = []
for nome in sorted(os.listdir(LOGS)):
    origem = os.path.join(LOGS, nome)
    if not os.path.isfile(origem):
        continue
    with open(origem, "rb") as fh:
        bruto = fh.read()
    try:
        texto = bruto.decode("utf-8")
    except UnicodeDecodeError:
        continue
    limpo = sanitizar(texto)
    destino = os.path.join(DEST, nome)
    with open(destino, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(limpo)
    copiados.append((nome, len(bruto), len(limpo.encode("utf-8"))))

print("arquivos copiados:", len(copiados))
for nome, antes, depois in copiados:
    print("  %-42s %10d -> %10d" % (nome, antes, depois))

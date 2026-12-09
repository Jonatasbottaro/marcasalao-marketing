"""Descobre por que o sanitizer deixou sobra em um arquivo, mostrando apenas contexto mascarado."""
import os
import re
import subprocess
import sys

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                      check=True).stdout.strip().replace("\\", "/")
HOME = os.path.expanduser("~").replace("\\", "/")
CONTA = os.path.basename(HOME)
VARIANTES = set()
for forma in (RAIZ, RAIZ.replace("\\", "/"), RAIZ.replace("/", "\\")):
    VARIANTES.add(forma); VARIANTES.add(forma.lower()); VARIANTES.add(forma.upper())
VARIANTES = sorted(VARIANTES, key=len, reverse=True)
RX_HOME = re.compile(r"[A-Za-z]:(?:\\{1,2}|/+)Users(?:\\{1,2}|/+)" + re.escape(CONTA) + r"[^\"'\s)]*")
RX_USERS_SOLTO = re.compile(r"(?<![A-Za-z0-9])Users(?:\\{1,2}|/+)" + re.escape(CONTA))
EMAIL = re.compile(r"([A-Za-z0-9._%+-]{1,})@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def mascarar(m):
    local, dom = m.group(1), m.group(2)
    if dom.lower() == "github.com":
        return m.group(0)
    return (local[:1] if len(local) <= 3 else local[:3]) + "***@" + dom


def sanitizar(texto):
    for v in VARIANTES:
        texto = texto.replace(v, "<RAIZ>")
    texto = RX_HOME.sub("<HOME>", texto)
    texto = RX_USERS_SOLTO.sub("<HOME>", texto)
    texto = texto.replace(CONTA, "<CONTA>").replace(CONTA.lower(), "<CONTA>")
    return EMAIL.sub(mascarar, texto)


alvo = sys.argv[1]
bruto = open(alvo, encoding="utf-8").read()
limpo = sanitizar(bruto)
for i, (a, b) in enumerate(zip(bruto.splitlines(), limpo.splitlines()), 1):
    if CONTA.lower() in b.lower() or RX_HOME.search(b) or RX_USERS_SOLTO.search(b):
        print("linha %d SOBRA: %s" % (i, b.replace(CONTA, "<CONTA>")[:160]))
print("conta no original:", bruto.count(CONTA), "| sobra apos sanitizar:",
      len(re.findall(re.escape(CONTA), limpo, re.I)))

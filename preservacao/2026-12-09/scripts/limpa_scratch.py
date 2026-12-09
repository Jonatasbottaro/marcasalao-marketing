r"""Remove diretorios de scratch desta estacao com suporte a caminho longo (\\?\).

Uso: python limpa_scratch.py <caminho> [<caminho> ...]
Recusa qualquer caminho fora de <RAIZ>/.workspace/.
"""
import os
import shutil
import subprocess
import sys

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                      check=True).stdout.strip().replace("\\", "/")
WORK = os.path.join(RAIZ, ".workspace").replace("\\", "/")


def longo(p):
    p = os.path.abspath(p).replace("/", "\\")
    return p if p.startswith("\\\\?\\") else "\\\\?\\" + p


for alvo in sys.argv[1:]:
    a = os.path.abspath(alvo.replace("\\", "/")).replace("\\", "/")
    if not a.startswith(WORK + "/") or a == WORK:
        print("RECUSADO (fora de <RAIZ>/.workspace/):", alvo)
        continue
    if not os.path.exists(a):
        print("ja removido:", alvo)
        continue
    shutil.rmtree(longo(a))
    print("removido" if not os.path.exists(a) else "FALHOU", alvo)

import json
import os
import re
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")

PADROES = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "caminho_estacao": re.compile(r"[A-Za-z]:[\\/]{1,2}(?:Users|Marketing|Repos)"),
    "token_gh": re.compile(r"gh[pousr]_[A-Za-z0-9]{16,}"),
    "bearer": re.compile(r"[Bb]earer\s+[A-Za-z0-9._-]{8,}"),
}

relatorio = {}
for nome in sorted(os.listdir(LOGS)):
    caminho = os.path.join(LOGS, nome)
    if not os.path.isfile(caminho):
        continue
    with open(caminho, "rb") as fh:
        bruto = fh.read()
    try:
        texto = bruto.decode("utf-8")
    except UnicodeDecodeError:
        relatorio[nome] = {"bytes": len(bruto), "binario": True}
        continue
    cont = {}
    for chave, pad in PADROES.items():
        achados = pad.findall(texto)
        if achados:
            cont[chave] = len(achados)
    relatorio[nome] = {"bytes": len(bruto), "hits": cont}

print("%-42s %10s  %s" % ("arquivo", "bytes", "hits"))
for nome, info in relatorio.items():
    print("%-42s %10d  %s" % (nome, info["bytes"],
                              json.dumps(info.get("hits", info.get("binario")), ensure_ascii=False)))

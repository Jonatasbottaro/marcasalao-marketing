"""Refaz o pacote externo (secao 9): re-copia evidencias e scripts, regenera o manifesto
e varre o pacote quanto ao token vivo. O pacote e OFFLINE: preserva caminhos de estacao,
que ja foram mascarados apenas no que vai ao Git.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, r".workspace\logs\pre-format-backup")
SCRIPTS = os.path.join(RAIZ, r".workspace\tmp\mktbackup")
PACOTE = os.path.join(RAIZ, r".workspace\archives\pacote-externo-2026-12-09")
EVID = os.path.join(PACOTE, "evidencias")
PSCO = os.path.join(PACOTE, "scripts")
MANIFESTO = os.path.join(PACOTE, "PACOTE.sha256")
INV = os.path.join(PACOTE, "inventario-pacote.json")
OUT = os.path.join(RAIZ, r".workspace\logs\pre-format-backup\54-PACOTE-EXTERNO-ATUALIZADO.json")
TXT_EXT = {".md", ".json", ".txt", ".py", ".sh", ".ps1", ".srt", ".csv", ".yaml", ".yml", ".toml", ".html"}
RXG = re.compile(r"gh[a-z]_[A-Za-z0-9]{20,}")


def git(*a, inp=None):
    i = inp.encode() if isinstance(inp, str) else inp
    return subprocess.run(list(a), capture_output=True, input=i, cwd=RAIZ).stdout.decode("utf-8", "replace")


def token_vivo():
    for l in git("git", "credential", "fill", inp="protocol=https\nhost=github.com\n\n").splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    return ""


res = {"pacote": PACOTE, "copias": {}, "token_vivo_no_pacote": [], "candidatos_gh": []}

TOK = token_vivo()
res["token_vivo_obtido"] = bool(TOK)

os.makedirs(EVID, exist_ok=True)
os.makedirs(PSCO, exist_ok=True)
n = 0
for f in sorted(os.listdir(LOGS)):
    a = os.path.join(LOGS, f)
    if os.path.isfile(a):
        shutil.copy2(a, os.path.join(EVID, f))
        n += 1
res["copias"]["evidencias"] = n
n = 0
for f in sorted(os.listdir(SCRIPTS)):
    a = os.path.join(SCRIPTS, f)
    if os.path.isfile(a) and f.endswith(".py"):
        shutil.copy2(a, os.path.join(PSCO, f))
        n += 1
res["copias"]["scripts"] = n

# varredura de credencial viva sobre arquivos de texto (bundles binarios sao cobertos pela
# prova de que o valor nunca esteve em nenhum blob, evidencia 53)
varridos = 0
for base, _d, arquivos in os.walk(PACOTE):
    for nome in arquivos:
        caminho = os.path.join(base, nome)
        if os.path.splitext(nome)[1].lower() not in TXT_EXT:
            continue
        try:
            with open(caminho, "r", encoding="utf-8", errors="ignore") as fh:
                texto = fh.read(4 * 1024 * 1024)
        except OSError:
            continue
        varridos += 1
        rel = os.path.relpath(caminho, PACOTE).replace(os.sep, "/")
        if TOK and TOK in texto:
            res["token_vivo_no_pacote"].append(rel)
        for m in RXG.finditer(texto):
            res["candidatos_gh"].append({"arquivo": rel, "comprimento": len(m.group(0))})
res["copias"]["varridos_como_texto"] = varridos
res["candidatos_gh"] = res["candidatos_gh"][:20]

# manifesto
linhas = []
total_bytes = 0
total_arquivos = 0
por_secao = {}
for base, _d, arquivos in os.walk(PACOTE):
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
                b = fh.read(1024 * 1024)
                if not b:
                    break
                h.update(b)
                tam += len(b)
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
sha_manifesto = hashlib.sha256(open(MANIFESTO, "rb").read()).hexdigest()
res["arquivos"] = total_arquivos
res["bytes"] = total_bytes
res["porSecao"] = {k: {"arquivos": v[0], "bytes": v[1]} for k, v in sorted(por_secao.items())}
res["sha256DoManifesto"] = sha_manifesto

with open(INV, "w", encoding="utf-8", newline="\n") as fh:
    json.dump({k: v for k, v in res.items() if k != "copias"}, fh, ensure_ascii=False, indent=1)

print(json.dumps({"arquivos": total_arquivos, "bytes": total_bytes, "GiB": round(total_bytes / 2**30, 3),
                  "secoes": res["porSecao"], "sha256DoManifesto": sha_manifesto[:20] + "...",
                  "token_vivo_no_pacote": res["token_vivo_no_pacote"],
                  "candidatos_gh": res["candidatos_gh"], "varridos": varridos},
                 ensure_ascii=False, indent=1))

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    json.dump(res, fh, ensure_ascii=False, indent=1)
print("gravado:", OUT)

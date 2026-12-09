"""Monta o pacote de backup externo em <RAIZ>/.workspace/archives/pacote-externo-2026-12-09.

Copia apenas material nao recuperavel pelo GitHub (ou cujo byte original nao e
reproduzivel por checkout). Calcula sha256 de cada arquivo e grava PACOTE.sha256.
"""
import hashlib
import json
import os
import shutil
import subprocess

RAIZ = r"<RAIZ>"
DEST = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")


def sha256_arquivo(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def copiar(origem, destino_rel):
    destino = os.path.join(DEST, destino_rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    shutil.copyfile(origem, destino)
    return destino


secoes = {}

# 1) bundles
b1 = os.path.join(RAIZ, ".workspace", "archives", "pre-format-2026-12-08", "bundle", "backup-pre-format-2026-12-08.bundle")
b2 = os.path.join(DEST, "bundles", "backup-complementar-2026-12-09.bundle")
copiar(b1, "bundles/backup-pre-format-2026-12-08.bundle")
secoes["bundles"] = [b1, b2]

# 2) manifestos publicados
for nome, spec in [
    ("preservacao-MANIFESTO.sha256", "origin/backup/pre-format-2026-12-08:preservacao/2026-12-08/MANIFESTO.sha256"),
    ("studio-restante-MANIFESTO.sha256", "origin/backup/studio-restante-2026-12-08:preservacao/2026-12-08/studio-restante/MANIFESTO.sha256"),
    ("studio-restante-MANIFESTO-LOCAL.sha256", "origin/backup/studio-restante-2026-12-08:preservacao/2026-12-08/studio-restante/MANIFESTO-LOCAL.sha256"),
]:
    dados = subprocess.run(["git", "-C", RAIZ, "show", spec], capture_output=True).stdout
    destino = os.path.join(DEST, "manifestos", nome)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, "wb").write(dados)
    secoes.setdefault("manifestos", []).append(destino)

# 3) originais com fim de linha misto (nao reproduziveis por checkout)
residuais = json.load(open(os.path.join(LOGS, "10-DIVERGENCIAS-CONTEUDO.json"), encoding="utf-8"))
linhas_originais = []
for item in residuais:
    origem = os.path.join(RAIZ, ".workspace", item["path"].replace("/", os.sep))
    if not os.path.isfile(origem):
        continue
    destino_rel = "originais-cr/" + item["path"]
    copiar(origem, destino_rel)
    linhas_originais.append(f"{sha256_arquivo(origem)}  {os.path.getsize(origem)}  {item['path']}\n")
    secoes.setdefault("originais-cr", []).append(os.path.join(DEST, destino_rel.replace("/", os.sep)))
open(os.path.join(DEST, "originais-cr", "MANIFESTO-ORIGINAIS.sha256"), "w", encoding="utf-8").write("".join(sorted(linhas_originais)))

# 4) tmp essencial
ess = json.load(open(os.path.join(LOGS, "23-TMP-ESSENCIAL.json"), encoding="utf-8"))
for x in ess["essencial"]:
    origem = os.path.join(RAIZ, ".workspace", "tmp", x["rel"].replace("/", os.sep))
    if not os.path.isfile(origem):
        continue
    destino_rel = "tmp-essencial/" + x["rel"]
    copiar(origem, destino_rel)
    secoes.setdefault("tmp-essencial", []).append(os.path.join(DEST, destino_rel.replace("/", os.sep)))

# 5) logs e archives nao publicados
lac = json.load(open(os.path.join(LOGS, "22-LACUNAS-WORKSPACE.json"), encoding="utf-8"))
for x in lac["naoPublicados"]:
    if x["alvo"] == ".workspace/logs":
        origem = os.path.join(RAIZ, ".workspace", "logs", x["rel"].replace("/", os.sep))
        destino_rel = "logs-nao-publicados/" + x["rel"]
    elif x["alvo"] == ".workspace/archives" and x["ext"] != ".bundle":
        origem = os.path.join(RAIZ, ".workspace", "archives", x["rel"].replace("/", os.sep))
        destino_rel = "archives-nao-publicados/" + x["rel"]
    else:
        continue
    if not os.path.isfile(origem):
        continue
    copiar(origem, destino_rel)
    secoes.setdefault("logs-nao-publicados" if x["alvo"] == ".workspace/logs" else "archives-nao-publicados", []).append(
        os.path.join(DEST, destino_rel.replace("/", os.sep))
    )

# 6) evidencias e scripts
for f in sorted(os.listdir(LOGS)):
    origem = os.path.join(LOGS, f)
    if os.path.isfile(origem):
        copiar(origem, "evidencias/" + f)
        secoes.setdefault("evidencias", []).append(os.path.join(DEST, "evidencias", f))
scripts = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
for f in sorted(os.listdir(scripts)):
    origem = os.path.join(scripts, f)
    if os.path.isfile(origem) and f.endswith((".py", ".sh", ".md", ".txt")):
        copiar(origem, "scripts/" + f)
        secoes.setdefault("scripts", []).append(os.path.join(DEST, "scripts", f))

# 7) inventario + PACOTE.sha256
todos = []
for r, ds, fs in os.walk(DEST):
    for f in fs:
        p = os.path.join(r, f)
        if os.path.relpath(p, DEST).replace(os.sep, "/") in ("PACOTE.sha256", "inventario-pacote.json"):
            continue
        todos.append(p)
linhas = []
for p in sorted(todos):
    rel = os.path.relpath(p, DEST).replace(os.sep, "/")
    linhas.append(f"{sha256_arquivo(p)}  {os.path.getsize(p)}  {rel}\n")
open(os.path.join(DEST, "PACOTE.sha256"), "w", encoding="utf-8").write("".join(linhas))

resumo = {
    "pacote": DEST.replace(RAIZ, "<RAIZ>"),
    "arquivos": len(todos),
    "bytes": sum(os.path.getsize(p) for p in todos),
    "secoes": {k: {"arquivos": len(v), "bytes": sum(os.path.getsize(p) for p in v)} for k, v in secoes.items()},
    "sha256DoManifestoDoPacote": sha256_arquivo(os.path.join(DEST, "PACOTE.sha256")),
}
json.dump(resumo, open(os.path.join(DEST, "inventario-pacote.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(resumo, ensure_ascii=False, indent=2))

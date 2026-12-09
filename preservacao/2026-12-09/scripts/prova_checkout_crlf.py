"""Prova de recuperacao byte-exata: faz checkout da branch de preservacao em worktree
temporaria do clone de recuperacao (core.autocrlf=true) e compara o sha256 dos 399
arquivos divergentes com o valor do MANIFESTO.sha256.
"""
import hashlib
import json
import os
import shutil
import subprocess

RAIZ = r"<RAIZ>"
CLONE = os.path.join(RAIZ, ".workspace", "clones", "recuperacao-w")
WT = os.path.join(RAIZ, ".workspace", "clones", "recuperacao-w-preservacao")
BR = "origin/backup/pre-format-2026-12-08"
PRE = "preservacao/2026-12-08/"


def git(*args):
    return subprocess.run(["git", "-C", CLONE, *args], capture_output=True, text=True, encoding="utf-8")


sha = git("rev-parse", BR).stdout.strip()
attrs = git("ls-tree", "--name-only", sha, "--", ".gitattributes").stdout.strip()

if os.path.exists(WT):
    raise SystemExit("worktree ja existe: " + WT)

add = git("-c", "core.longpaths=true", "worktree", "add", "--detach", WT, sha)
if add.returncode != 0:
    raise SystemExit("falha worktree add: " + add.stderr)

div = json.load(open(os.path.join(RAIZ, ".workspace/logs/pre-format-backup/07-VERIFICACAO-MANIFESTO-CLONE.json"), encoding="utf-8"))["divergencias"]

ok = []
falhas = []
for x in div:
    p = os.path.join(WT, PRE.replace("/", os.sep), x["path"].replace("/", os.sep))
    if not os.path.exists(p):
        falhas.append({"path": x["path"], "erro": "AUSENTE_NO_CHECKOUT"})
        continue
    b = open(p, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    if h == x["sha256_esperado"]:
        ok.append(x["path"])
    else:
        falhas.append(
            {
                "path": x["path"],
                "sha256_esperado": x["sha256_esperado"],
                "sha256_checkout": h,
                "bytes_esperados": x["tamanho_esperado"],
                "bytes_checkout": len(b),
            }
        )

res = {
    "commit": sha,
    "gitattributesNaBranch": attrs or "AUSENTE",
    "coreAutocrlfDoClone": git("config", "--get", "core.autocrlf").stdout.strip(),
    "divergenciasTestadas": len(div),
    "byteExatasAposCheckout": len(ok),
    "aindaDivergentes": falhas,
}
print(json.dumps(res, ensure_ascii=False, indent=2))
json.dump(
    res,
    open(os.path.join(RAIZ, ".workspace/logs/pre-format-backup/11-PROVA-CHECKOUT-CRLF.json"), "w", encoding="utf-8"),
    ensure_ascii=False,
    indent=2,
)

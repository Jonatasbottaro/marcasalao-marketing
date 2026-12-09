import collections
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
wts = subprocess.run(
    ["git", "-C", RAIZ, "worktree", "list", "--porcelain"],
    capture_output=True,
    text=True,
    encoding="utf-8",
).stdout
paths = [l.split(" ", 1)[1].strip() for l in wts.splitlines() if l.startswith("worktree ")]
res = {}
for p in paths:
    nome = "PRINCIPAL" if os.path.normcase(p) == os.path.normcase(RAIZ) else os.path.basename(p)
    r = subprocess.run(
        ["git", "-C", p, "--no-optional-locks", "status", "--porcelain", "--untracked-files=normal"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    linhas = [l for l in r.stdout.splitlines() if l.strip()]
    mod = [l for l in linhas if l[:2].strip() and not l.startswith("??")]
    naoRast = [l for l in linhas if l.startswith("??")]
    res[nome] = {
        "caminho": p.replace(RAIZ, "<RAIZ>"),
        "modificados": len(mod),
        "naoRastreados": len(naoRast),
        "exemplosMod": [l[3:] for l in mod[:8]],
        "exemplosNaoRast": [l[3:] for l in naoRast[:10]],
        "erro": r.stderr.strip()[:200],
    }

json.dump(
    res,
    open(os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "17-STATUS-WORKTREES.json"), "w", encoding="utf-8"),
    ensure_ascii=False,
    indent=2,
)
for k, v in res.items():
    if v["modificados"] or v["naoRastreados"] or v["erro"]:
        print(f"{k:18s} mod={v['modificados']:4d} naoRast={v['naoRastreados']:4d} {v['erro'][:60]}")
        for e in v["exemplosMod"][:6]:
            print("      M", e)
        for e in v["exemplosNaoRast"][:8]:
            print("      ?", e)

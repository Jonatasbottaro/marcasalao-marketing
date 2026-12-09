import hashlib, io, json, os, subprocess, datetime, sys

RAIZ = "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT = os.path.join(RAIZ, ".workspace/logs/qoder-quality/evidencias/snapshot-pre-experimento.json")

def sh(args, cwd=RAIZ):
    try:
        r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=120)
        return {"rc": r.returncode, "out": r.stdout.strip(), "err": r.stderr.strip()[:400]}
    except Exception as e:
        return {"rc": -1, "out": "", "err": str(e)[:200]}

def sha(path):
    p = os.path.join(RAIZ, path)
    if not os.path.isfile(p):
        return None
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(65536), b""):
            h.update(b)
    return h.hexdigest()

def git_state(cwd):
    return {
        "head": sh(["git", "rev-parse", "HEAD"], cwd),
        "branch": sh(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd),
        "status": sh(["git", "status", "--short", "--branch"], cwd),
        "diffStat": sh(["git", "diff", "--stat"], cwd),
        "treeHash": sh(["git", "rev-parse", "HEAD^{tree}"], cwd),
    }

files = [
    ".workspace/logs/qoder-foundation/state/BACKLOG.json",
    ".workspace/logs/qoder-foundation/state/CURRENT-STATE.json",
    ".workspace/logs/qoder-foundation/state/RUN-HISTORY.json",
    ".workspace/logs/qoder-foundation/state/BLOCKERS.json",
    ".workspace/logs/qoder-foundation/state/CONTROL-PLANE-ATTESTATION.json",
    ".workspace/logs/qoder-foundation/continuity/qf.py",
    ".workspace/logs/qoder-quality/11-PROMPT-QODER03-REVISTO.txt",
]

lockroot = os.path.join(RAIZ, ".workspace/tmp/qoder02")
locks = sorted(os.listdir(lockroot)) if os.path.isdir(lockroot) else []

snap = {
    "capturedAtUtc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
    "purpose": "Etapa P/J: isolamento antes do experimento supervisionado no ambiente agendado",
    "raiz": RAIZ,
    "mainCheckout": git_state(RAIZ),
    "worktreeR42": git_state(os.path.join(RAIZ, ".workspace/worktrees/r42")),
    "fileSha256": {f: sha(f) for f in files},
    "lockRootListing": locks,
    "lockRoot": os.path.relpath(lockroot, RAIZ).replace(os.sep, "/"),
}
with io.open(OUT, "w", encoding="utf-8") as f:
    json.dump(snap, f, ensure_ascii=False, indent=2)
print(json.dumps({"out": OUT, "mainHead": snap["mainCheckout"]["head"]["out"],
                  "r42Head": snap["worktreeR42"]["head"]["out"],
                  "r42Status": snap["worktreeR42"]["status"]["out"][:600],
                  "mainStatus": snap["mainCheckout"]["status"]["out"][:400],
                  "locks": locks}, ensure_ascii=False, indent=2))

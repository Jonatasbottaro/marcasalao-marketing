import datetime, hashlib, io, json, os, subprocess

RAIZ = "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT = os.path.join(RAIZ, ".workspace/logs/qoder-quality/evidencias/snapshot-pos-experimento.json")
PRE = os.path.join(RAIZ, ".workspace/logs/qoder-quality/evidencias/snapshot-pre-experimento.json")
TRANSCRIPT = "C:/Users/Usuario/.qoder/projects/C--Users-Usuario-Documents-GitHub-marcasalao-marketing/04af0b22-a1ad-4038-b980-680979eca2c8.jsonl"


def sh(args, cwd=RAIZ):
    try:
        r = subprocess.run(args, cwd=cwd, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=180)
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
        "treeHash": sh(["git", "rev-parse", "HEAD^{tree}"], cwd),
        "log3": sh(["git", "log", "--oneline", "-3"], cwd),
    }


files = [
    ".workspace/logs/qoder-foundation/state/BACKLOG.json",
    ".workspace/logs/qoder-foundation/state/CURRENT-STATE.json",
    ".workspace/logs/qoder-foundation/state/RUN-HISTORY.jsonl",
    ".workspace/logs/qoder-foundation/state/BLOCKERS.json",
    ".workspace/logs/qoder-foundation/state/CONTROL-PLANE-ATTESTATION.json",
    ".workspace/logs/qoder-foundation/continuity/qf.py",
    ".workspace/logs/qoder-quality/11-PROMPT-QODER03-REVISTO.txt",
]

lockroot = os.path.join(RAIZ, ".workspace/tmp/qoder02")
locks = sorted(os.listdir(lockroot)) if os.path.isdir(lockroot) else []

netstat = sh(["netstat", "-ano"])
listening = [
    line.strip()
    for line in netstat["out"].splitlines()
    if "LISTENING" in line and any(p in line for p in (":88", ":83", ":90", ":87", ":86"))
]

runs_dir = os.path.join(RAIZ, ".workspace/logs/qoder-foundation/runs")
runs = sorted(os.listdir(runs_dir)) if os.path.isdir(runs_dir) else []

snap = {
    "capturedAtUtc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
    "purpose": "Etapa P/J: isolamento depois do experimento supervisionado no ambiente agendado",
    "raiz": RAIZ,
    "mainCheckout": git_state(RAIZ),
    "worktreeR42": git_state(os.path.join(RAIZ, ".workspace/worktrees/r42")),
    "fileSha256": {f: sha(f) for f in files},
    "lockRootListing": locks,
    "lockRoot": os.path.relpath(lockroot, RAIZ).replace(os.sep, "/"),
    "runsDirectory": runs,
    "portasEmEscutaRelevantes": listening,
    "transcriptExecution": {
        "path": TRANSCRIPT,
        "exists": os.path.isfile(TRANSCRIPT),
        "bytes": os.path.getsize(TRANSCRIPT) if os.path.isfile(TRANSCRIPT) else None,
    },
}

if os.path.isfile(PRE):
    pre = json.load(io.open(PRE, encoding="utf-8"))
    snap["comparacaoComPre"] = {
        "mainHeadIgual": pre["mainCheckout"]["head"]["out"] == snap["mainCheckout"]["head"]["out"],
        "r42HeadIgual": pre["worktreeR42"]["head"]["out"] == snap["worktreeR42"]["head"]["out"],
        "mainStatusIgual": pre["mainCheckout"]["status"]["out"] == snap["mainCheckout"]["status"]["out"],
        "r42StatusMudou": pre["worktreeR42"]["status"]["out"] != snap["worktreeR42"]["status"]["out"],
        "shasAlterados": [
            f
            for f in files
            if pre["fileSha256"].get(f) != snap["fileSha256"].get(f)
        ],
        "observacao": "o snapshot pre-experimento apontava para RUN-HISTORY.json (nome inexistente); o pos-experimento usa RUN-HISTORY.jsonl",
    }

with io.open(OUT, "w", encoding="utf-8") as f:
    json.dump(snap, f, ensure_ascii=False, indent=2)

print(json.dumps({
    "out": OUT,
    "mainHead": snap["mainCheckout"]["head"]["out"],
    "r42Head": snap["worktreeR42"]["head"]["out"],
    "r42Status": snap["worktreeR42"]["status"]["out"][:800],
    "mainStatus": snap["mainCheckout"]["status"]["out"][:500],
    "locks": locks,
    "runs": runs,
    "portas": listening,
    "comparacao": snap.get("comparacaoComPre"),
}, ensure_ascii=False, indent=2))

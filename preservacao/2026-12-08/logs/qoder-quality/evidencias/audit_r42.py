import json, io, os, subprocess, datetime

RAIZ = "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT = os.path.join(RAIZ, ".workspace/logs/qoder-quality/evidencias/auditoria-r42-git.json")
BR = "feat/r42-presets-comerciais"

def g(args, cwd=RAIZ):
    r = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True, timeout=180)
    return {"rc": r.returncode, "out": r.stdout.strip(), "err": r.stderr.strip()[:300]}

res = {
    "auditadoEmUtc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
    "branchAuditada": BR,
    "mainHead": g(["rev-parse", "main"])["out"],
    "r42Head": g(["rev-parse", BR])["out"],
    "mergeBase": g(["merge-base", "main", BR])["out"],
    "commitsAhead": g(["rev-list", "--count", "main.." + BR])["out"],
    "commitsBehind": g(["rev-list", "--count", BR + "..main"])["out"],
}
res["commits"] = g(["log", "--pretty=format:%h|%ad|%an|%s", "--date=iso-strict", "main.." + BR])["out"].splitlines()
res["diffStatMergeBase"] = g(["diff", "--stat", "main..." + BR])["out"].splitlines()
res["diffNameStatus"] = g(["diff", "--name-status", "main..." + BR])["out"].splitlines()
res["arquivosR42Planejamento"] = g(["ls-tree", "-r", "--name-only", BR, "docs/planejamento/"])["out"].splitlines()
res["worktreeR42Status"] = g(["status", "--porcelain"], cwd=os.path.join(RAIZ, ".workspace/worktrees/r42"))["out"].splitlines()
res["mainStatus"] = g(["status", "--porcelain"])["out"].splitlines()

# A-05: guardrails.json entre refs
gr = {}
for ref in ["main", BR, "origin/main", "origin/" + BR]:
    r = g(["ls-tree", ref, "tenants/marca-salao/guardrails.json"])
    gr[ref] = r["out"] or "(ausente)"
res["guardrailsLsTree"] = gr
res["guardrailsIguaisMainVsR42"] = gr.get("main") == gr.get(BR)

with io.open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=2)

print(json.dumps({
    "out": os.path.relpath(OUT, RAIZ).replace(os.sep, "/"),
    "mainHead": res["mainHead"][:12],
    "r42Head": res["r42Head"][:12],
    "mergeBase": res["mergeBase"][:12],
    "ahead": res["commitsAhead"],
    "behind": res["commitsBehind"],
    "nCommits": len(res["commits"]),
    "nArquivosDiff": len(res["diffNameStatus"]),
    "r42Dirty": len(res["worktreeR42Status"]),
    "mainDirty": len(res["mainStatus"]),
    "guardrails": gr,
    "guardrailsIguais": res["guardrailsIguaisMainVsR42"],
}, ensure_ascii=False, indent=2))

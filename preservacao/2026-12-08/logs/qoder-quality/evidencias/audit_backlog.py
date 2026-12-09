import json, io, os, re, datetime, collections

RAIZ = "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
BACKLOG = os.path.join(RAIZ, ".workspace/logs/qoder-foundation/state/BACKLOG.json")
OUT = os.path.join(RAIZ, ".workspace/logs/qoder-quality/evidencias/auditoria-backlog.json")
AUTH_OK = {"autonomous", "mission:qoder03", "reopened-by-holder"}

d = json.load(io.open(BACKLOG, encoding="utf-8"))
items = d.get("items") or d.get("tasks") or []
by_id = {it.get("id"): it for it in items}

dup = [k for k, v in collections.Counter(it.get("id") for it in items).items() if v > 1]
counts = collections.Counter(it.get("status") for it in items)
lanes = collections.Counter(it.get("lane") for it in items)
auths = collections.Counter(it.get("authorization") for it in items)
prios = collections.Counter(it.get("priority") for it in items)
owners = collections.Counter(it.get("ownership") for it in items)

path_re = re.compile(r"[A-Za-z0-9_./\-]+\.(?:md|json|py|ts|txt|srt|mp4|log|yml|yaml)")
def evidence_probe(ev):
    if not isinstance(ev, str):
        return {"tipo": type(ev).__name__, "existe": None}
    cands = set(path_re.findall(ev))
    res = []
    for c in sorted(cands):
        p = os.path.join(RAIZ, c)
        if os.path.exists(p):
            res.append(c)
    return {"caminhosCitados": sorted(cands), "existemNaRaiz": res}

rows = []
problems = []
for it in items:
    iid = it.get("id")
    st = it.get("status")
    deps = it.get("dependencies") or []
    dep_state = []
    for dep in deps:
        d_it = by_id.get(dep)
        if d_it is None:
            dep_state.append({"id": dep, "estado": "INEXISTENTE"})
            problems.append({"item": iid, "tipo": "dependencia-inexistente", "detalhe": dep})
        else:
            dep_state.append({"id": dep, "estado": d_it.get("status")})
    ev = it.get("evidence")
    evs = ev if isinstance(ev, list) else ([ev] if ev else [])
    probes = [evidence_probe(e) for e in evs]
    auth = it.get("authorization")
    if auth not in AUTH_OK and st not in ("completed",):
        problems.append({"item": iid, "tipo": "autorizacao-fora-do-conjunto", "detalhe": auth, "estado": st})
    if not it.get("acceptanceCriteria"):
        problems.append({"item": iid, "tipo": "sem-criterio-de-aceite", "detalhe": None})
    if st == "completed":
        for p in probes:
            if p.get("caminhosCitados") and not p.get("existemNaRaiz"):
                problems.append({"item": iid, "tipo": "evidencia-citada-ausente-na-raiz",
                                 "detalhe": p["caminhosCitados"]})
    rows.append({
        "id": iid,
        "status": st,
        "priority": it.get("priority"),
        "lane": it.get("lane"),
        "authorization": auth,
        "ownership": it.get("ownership"),
        "dependencies": dep_state,
        "acceptanceCriteria": it.get("acceptanceCriteria") or [],
        "requiredTests": it.get("requiredTests") or [],
        "evidenceCount": len(evs),
        "evidenceProbe": probes,
        "attempts": len(it.get("attempts") or []),
        "blocker": it.get("blocker"),
        "risks": it.get("risks"),
        "missionSection": it.get("missionSection"),
        "nextAction": it.get("nextAction"),
        "lastUpdatedUtc": it.get("lastUpdatedUtc"),
    })

def pick(sub):
    return [r for r in rows if sub in r["id"]]

out = {
    "auditadoEmUtc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
    "arquivo": os.path.relpath(BACKLOG, RAIZ).replace(os.sep, "/"),
    "totalItens": len(items),
    "idsDuplicados": dup,
    "contagemPorStatus": dict(counts),
    "contagemPorLane": dict(lanes),
    "contagemPorAutorizacao": dict(auths),
    "contagemPorPrioridade": dict(prios),
    "contagemPorOwnership": dict(owners),
    "itens": rows,
    "problemas": problems,
    "destaques": {
        "N.0": pick("N.0"),
        "N.4": pick("N.4"),
        "N.5": pick("N.5"),
    },
}
with io.open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print(json.dumps({
    "out": os.path.relpath(OUT, RAIZ).replace(os.sep, "/"),
    "total": len(items),
    "duplicados": dup,
    "status": dict(counts),
    "lanes": dict(lanes),
    "auth": dict(auths),
    "prios": dict(prios),
    "problemas": problems[:20],
    "nProblemas": len(problems),
}, ensure_ascii=False, indent=2))

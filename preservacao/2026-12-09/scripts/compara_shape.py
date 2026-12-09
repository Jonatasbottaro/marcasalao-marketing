import json
A = r"<RAIZ>\.workspace\tmp\mktbackup\clone-smoke.json"
B = r"<RAIZ>\.workspace\tmp\mktbackup\prova-w\smoke.json"
for lbl, p in (("ANTIGO clone-smoke", A), ("NOVO prova-w", B)):
    d = json.load(open(p, encoding="utf-8"))
    print("=" * 70)
    print(lbl, "|", p.split("\\")[-1])
    print("=" * 70)
    print("chaves:", list(d))
    mods = d.get("modules")
    print("modules tipo:", type(mods).__name__, "len", len(mods) if hasattr(mods, "__len__") else "-")
    if mods:
        print("  item0 tipo:", type(mods[0]).__name__, "->", json.dumps(mods[0], ensure_ascii=False)[:200])
    for k in ("results", "by_category", "archivesGuard", "partition"):
        if k in d:
            v = d[k]
            print(f"{k}: presente ({type(v).__name__}, {len(v) if hasattr(v,'__len__') else ''})")
    print("numéricos:", {k: d[k] for k in ("ok","total","passed","failed","errors","skipped","durationSeconds") if k in d})
    if "results" in d:
        for r in d["results"]:
            print("  grupo", r.get("group"), "rc", r.get("returncode"), "total", r.get("total"),
                  "fail", r.get("failed"), "err", r.get("errors"), "skip", r.get("skipped"),
                  "failureNames", json.dumps(r.get("failureNames"), ensure_ascii=False)[:400])
            for t in (r.get("tail") or [])[-6:]:
                print("     tail|", t[:160])
    print()

import json, collections
p = r"<RAIZ>\.workspace\tmp\mktbackup\prova-w\smoke.json"
d = json.load(open(p, encoding="utf-8"))
m = d["modules"]
print("outcomes:", dict(collections.Counter(x["outcome"] for x in m)))
print()
for x in m:
    if x["outcome"] != "passed":
        print("=" * 72)
        print(x["outcome"], "|", x["nodeid"])
        print("=" * 72)
        print((x.get("error") or "(sem erro)"))
        print()

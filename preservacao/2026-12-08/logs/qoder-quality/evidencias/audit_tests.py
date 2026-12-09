import json, io, os, re, subprocess, datetime

RAIZ = "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT = os.path.join(RAIZ, ".workspace/logs/qoder-quality/evidencias/auditoria-testes-ci.json")
REFS = {"main": "main", "r42": "feat/r42-presets-comerciais"}

def show(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=RAIZ, capture_output=True, text=True, errors="replace")
    return r.stdout if r.returncode == 0 else None

def parse_tuple(src, name):
    m = re.search(name + r"\s*=\s*\((.*?)\)", src, re.S)
    if not m:
        return None
    return re.findall(r'"([^"]+)"', m.group(1))

def count_tests(src):
    if src is None:
        return None
    return len(re.findall(r"^\s*def test_\w+", src, re.M))

def bands_doc(ref):
    src = show(ref, "docs/governanca/CI-E-PRS.md")
    if src is None:
        return None
    out = {}
    for line in src.splitlines():
        low = line.lower()
        for band in ("smoke", "fast", "render", "all", "heavy"):
            if band in low and re.search(r"\d", line):
                nums = re.findall(r"\b(\d{1,4})\b", line)
                if nums:
                    out.setdefault(band, []).append({"linha": line.strip()[:200], "numeros": nums})
    return out

res = {"auditadoEmUtc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
       "metodo": "estatico: git show por ref; contagem de casos = ocorrencias de 'def test_' (aproximacao estatica)",
       "refs": {}}

for label, ref in REFS.items():
    src = show(ref, "tools/run_tests.py")
    if src is None:
        res["refs"][label] = {"erro": "tools/run_tests.py ausente"}
        continue
    fast = parse_tuple(src, "FAST_MODULES") or []
    render = parse_tuple(src, "RENDER_MODULES") or []
    heavy = parse_tuple(src, "HEAVY_CONTRACT_MODULES") or []
    smoke = [m for m in fast if m not in heavy]
    tree = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, "tools/tests/"],
                          cwd=RAIZ, capture_output=True, text=True).stdout.splitlines()
    present = sorted(os.path.basename(p)[:-3] for p in tree
                     if os.path.basename(p).startswith("test_") and p.endswith(".py"))
    known = set(fast) | set(render)
    def case_counts(mods):
        total = 0
        per = {}
        for m in mods:
            s = show(ref, f"tools/tests/{m}.py")
            c = count_tests(s)
            per[m] = c
            total += (c or 0)
        return {"modulos": len(mods), "casosEstaticos": total, "porModulo": per}
    res["refs"][label] = {
        "ref": ref,
        "fastModulos": len(fast),
        "renderModulos": len(render),
        "heavyModulos": len(heavy),
        "smokeModulos": len(smoke),
        "allModulos": len(fast) + len(render),
        "presentes": len(present),
        "naoClassificados": [m for m in present if m not in known],
        "ausentes": sorted(known - set(present)),
        "heavyLista": heavy,
        "fast": case_counts(fast),
        "render": case_counts(render),
        "smoke": case_counts(smoke),
        "bandasDocumentadas": bands_doc(ref),
        "runnerMencionaREQUIRE_RENDER": "REQUIRE_RENDER" in src,
        "runnerReportaMotivoSkip": bool(re.search(r"skip.*reason|motivo.*skip|skipReason", src, re.I)),
    }

with io.open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=2)

summary = {}
for label, d in res["refs"].items():
    if "erro" in d:
        summary[label] = d
        continue
    summary[label] = {
        "smoke": f'{d["smokeModulos"]} mod / {d["smoke"]["casosEstaticos"]} casos',
        "fast": f'{d["fastModulos"]} mod / {d["fast"]["casosEstaticos"]} casos',
        "render": f'{d["renderModulos"]} mod / {d["render"]["casosEstaticos"]} casos',
        "all": f'{d["allModulos"]} mod',
        "heavy": d["heavyLista"],
        "naoClassificados": d["naoClassificados"],
        "ausentes": d["ausentes"],
        "REQUIRE_RENDER": d["runnerMencionaREQUIRE_RENDER"],
        "motivoSkip": d["runnerReportaMotivoSkip"],
    }
print(json.dumps({"out": os.path.relpath(OUT, RAIZ).replace(os.sep, "/"), "resumo": summary}, ensure_ascii=False, indent=2))

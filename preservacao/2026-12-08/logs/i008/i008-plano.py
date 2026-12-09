#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""I-008 §6 — quais suítes da banda --render precisam ser reexecutadas na árvore
combinada C3, considerando (a) arquivos de teste alterados e (b) grafo de importação
dos módulos de produção alterados. Compara blobs com as cabeças já medidas em CI."""
import json
import os
import re
import subprocess
import sys

R = r"C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT = os.path.join(R, ".workspace", "logs", "i008")
C3 = open(os.path.join(OUT, "i008-final-commit.txt"), encoding="utf-8").read().strip()
T0 = "0899ac7007c05b8731a4b3d0ed6b519da2300121"
HEADS = {
    "#46": "fa015939d",
    "#47": "68761d8b4",
    "#49": "79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f",
}


def git(*args):
    return subprocess.run(["git", "-C", R, *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout


def blob(ref, path):
    out = git("rev-parse", f"{ref}:{path}").strip()
    return out if out and "unknown revision" not in out else "AUSENTE"


# --- 1) suítes medidas na banda de T0 -------------------------------------
prev = json.load(open(os.path.join(OUT, "..", "i006", "rec41-render-suites.json"),
                      encoding="utf-8"))
rows = prev["suites"] if isinstance(prev, dict) else prev
suites = sorted({r.get("modulo") or r.get("module") or r.get("suite") for r in rows})
print(f"suítes da banda --render medidas em T0: {len(suites)}")
print("  " + ", ".join(suites))

# --- 2) arquivos alterados T0 -> C3 ---------------------------------------
changed = [p for p in git("diff", "--name-only", T0, C3, "--", "tools").splitlines() if p]
changed_tests = {os.path.basename(p)[:-3] for p in changed
                 if p.startswith("tools/tests/") and p.endswith(".py")}
changed_src = {os.path.basename(p)[:-3] for p in changed
               if not p.startswith("tools/tests/") and p.endswith(".py")}
print(f"\narquivos .py alterados pela pilha sobre T0:")
print(f"  testes: {sorted(changed_tests)}")
print(f"  código: {sorted(changed_src)}")

# a banda grava os módulos com prefixo test_; manter a mesma forma
changed_suites = {m if m.startswith("test_") else f"test_{m}" for m in changed_tests}
direct = [s for s in suites if s in changed_suites]
print(f"\n(A) suítes cujo próprio arquivo de teste mudou: {direct}")

# --- 3) grafo: suítes que importam os módulos de código alterados ---------
importers = {}
for s in suites:
    body = git("show", f"{C3}:tools/tests/{s}.py")
    hits = sorted({m for m in changed_src
                   if re.search(rf"\b(import|from)\s+\S*\b{re.escape(m)}\b", body)
                   or re.search(rf"\b{re.escape(m)}\.", body)
                   or f'"{m}"' in body or f"'{m}'" in body
                   or f"{m}.py" in body})
    if hits:
        importers[s] = hits
print(f"\n(B) suítes que referenciam módulos de código alterados:")
for s, hits in sorted(importers.items()):
    print(f"  {s:<34} -> {hits}")

deps = sorted(set(direct) | set(importers))
indirect = [s for s in importers if s not in direct]
untouched = [s for s in suites if s not in deps]
print(f"\nCONCLUSAO §6")
print(f"  reexecutar na árvore combinada ({len(deps)}): {deps}")
print(f"    (diretas {len(direct)} / por dependência {len(indirect)}: {indirect})")
print(f"  evidência transferível de T0 ({len(untouched)}): {untouched}")

# --- 4) blobs da árvore combinada × cabeças com CI ------------------------
gate_files = [
    "renderers/hyperframes/tests/security.test.mjs",
    "tenants/marca-salao/guardrails.json",
    "tools/tests/test_tenant_contracts.py",
    "tools/tests/test_produce_video.py",
    "tools/tests/test_render_hyperframes.py",
    "tools/produce_video.py",
    "tools/render_hyperframes.py",
    "tools/run_tests.py",
    "tools/video_studio.py",
    "tools/studio_queue.py",
    ".gitattributes",
]
print("\n(C) blob C3 × cabeças testadas em CI (IGUAL = evidência remota aproveitaível)")
print(f"  {'arquivo':<56} {'#46':<7} {'#47':<7} {'#49':<7}")
for p in gate_files:
    c3b = blob(C3, p)
    cells = []
    for label in ("#46", "#47", "#49"):
        cells.append("IGUAL" if blob(HEADS[label], p) == c3b else "difere")
    print(f"  {p:<56} {cells[0]:<7} {cells[1]:<7} {cells[2]:<7}")

# --- 5) o que exatamente difere em test_tenant_contracts / run_tests ------
print("\n(D) conteúdo da diferença C3 × #49 nos dois arquivos que diferem")
for p in ("tools/tests/test_tenant_contracts.py", "tools/run_tests.py"):
    d = git("diff", "--stat", HEADS["#49"], C3, "--", p)
    print(f"  {p}: {d.strip().splitlines()[-1] if d.strip() else 'sem diferença'}")
json.dump({"reexecutar": deps, "transferivel": untouched,
           "diretas": direct, "dependentes": indirect,
           "por_dependencia": importers, "c3": C3, "t0": T0},
          open(os.path.join(OUT, "i008-plan-testes.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("\ngravado: i008-plan-testes.json")

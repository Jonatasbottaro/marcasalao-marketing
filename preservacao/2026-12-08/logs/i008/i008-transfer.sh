#!/usr/bin/env bash
# I-008 §6 — transferibilidade de evidência: compara blobs da árvore combinada (C3)
# com as árvores cujos testes/CI já foram medidos, e deriva as suítes a reexecutar.
set -uo pipefail
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i008"
cd "$R" || exit 8
C3=$(cat "$OUT/i008-final-commit.txt")
T0=0899ac7007c05b8731a4b3d0ed6b519da2300121
MAIN=$(git rev-parse origin/main)
P46=fa015939d; P47=68761d8b4; P49=79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f

echo "# I-008 §6 — o que a pilha muda sobre a árvore já bandada (T0 = 0899ac7)"
echo "UTC $(date -u +%FT%TZ)   C3=$C3"
echo
echo "## 1) arquivos de código/teste alterados por #46+#47+#49 sobre T0"
git diff --name-only "$T0" "$C3" -- tools platform schemas renderers .github | sed 's/^/  /'
echo
echo "## 2) suítes Python tocadas (nome do arquivo == módulo de teste)"
git diff --name-only "$T0" "$C3" -- tools/tests | sed 's#.*/##; s#\.py$##' | sort > "$OUT/i008-tocadas.txt"
cat "$OUT/i008-tocadas.txt" | sed 's/^/  /'
echo
echo "## 3) suítes NÃO tocadas pela pilha (evidência de T0 transferível)"
python - "$OUT" <<'PY'
import json, subprocess, sys, os
out = sys.argv[1]
c3 = open(os.path.join(out, "i008-final-commit.txt"), encoding="utf-8").read().strip()
t0 = "0899ac7007c05b8731a4b3d0ed6b519da2300121"
changed = subprocess.run(["git", "diff", "--name-only", t0, c3, "--", "tools/tests"],
                         capture_output=True, text=True).stdout.splitlines()
mods = {os.path.basename(p)[:-3] for p in changed if p.endswith(".py")}
prev = json.load(open(os.path.join(out, "..", "i006", "rec41-render-suites.json"), encoding="utf-8"))
rows = prev["suites"] if isinstance(prev, dict) and "suites" in prev else prev
names = []
for r in rows:
    n = r.get("modulo") or r.get("module") or r.get("suite") or r.get("name")
    if n:
        names.append(n)
names = sorted(set(names))
print(f"  bandadas em T0: {len(names)} suítes")
toc = [n for n in names if n in mods]
ntoc = [n for n in names if n not in mods]
print(f"  tocadas pela pilha ({len(toc)}): {toc}")
print(f"  intocadas ({len(ntoc)}): transferível")
# arquivos de suporte alterados fora de tools/tests
sup = [p for p in subprocess.run(["git", "diff", "--name-only", t0, c3, "--", "tools"],
                                 capture_output=True, text=True).stdout.splitlines()
       if not p.startswith("tools/tests/")]
print("  suporte alterado em tools/:")
for p in sup:
    print(f"    - {p}")
dep = set()
for p in sup:
    base = os.path.basename(p)[:-3]
    for n in names:
        src = f"tools/{base}.py"
        try:
            body = subprocess.run(["git", "show", f"{c3}:tools/{n}.py"], capture_output=True, text=True).stdout
        except Exception:
            continue
        if base in body:
            dep.add(n)
print(f"  suítes que importam módulos alterados ({len(dep)}): {sorted(dep)}")
PY
echo
echo "## 4) identidade de blobs entre C3 e as cabeças com evidência de CI"
chk() { # chk <path> <ref>
  local a b
  a=$(git rev-parse "$C3:$1" 2>/dev/null || echo AUSENTE)
  b=$(git rev-parse "$2:$1" 2>/dev/null || echo AUSENTE)
  printf "  %-58s C3=%s  vs %s=%s  %s\n" "$1" "${a:0:9}" "${3}" "${b:0:9}" "$( [ "$a" = "$b" ] && echo IGUAL || echo DIFERE )"
}
for p in renderers/hyperframes/tests/security.test.mjs tenants/marca-salao/guardrails.json \
         tools/tests/test_tenant_contracts.py tools/run_tests.py tools/produce_video.py \
         tools/render_hyperframes.py .gitattributes; do
  chk "$p" "$P49" "#49head"
done
echo
echo "## 5) diff de conteúdo dos gate-files críticos (C3 × #49 head)"
git diff --stat "$P49" "$C3" -- renderers tenants .gitattributes tools/run_tests.py | tail -8
echo
echo "## 6) workflows: o que a pilha altera em .github"
git diff --name-only "$T0" "$C3" -- .github | sed 's/^/  /'
git diff "$MAIN" "$C3" -- .github/workflows/local-render-validation.yml | head -30

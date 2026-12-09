#!/usr/bin/env bash
# I-008 §5 — registro determinístico das simulações (merge-tree apenas, sem criar commits novos).
set -uo pipefail
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i008"
cd "$R" || exit 8
MAIN=$(git rev-parse origin/main)
T0=0899ac7007c05b8731a4b3d0ed6b519da2300121
C1=$(cat "$OUT/i008-step-146.sha"); C2=$(cat "$OUT/i008-step-247.sha"); C3=$(cat "$OUT/i008-step-349.sha")
P46=fa015939d; P47=68761d8b4; P49=79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f

echo "# I-008 §5 — simulação da pilha (git merge-tree --write-tree, read-only)"
echo "UTC: $(date -u +%FT%TZ)"
echo "origin/main: $MAIN"
echo "#41 head publicado: $(git rev-parse 108a1146d)"
echo "#41 reconciliada (T0, pais 823d751+108a114): $T0"
echo
echo "| passo | base | head | rc | árvore | conflitos |"
echo "| --- | --- | --- | --- | --- | --- |"
row() {
  local label="$1" base="$2" head="$3" out rc tree rest
  out=$(git merge-tree --write-tree --name-only "$base" "$head" 2>&1); rc=$?
  tree=$(printf '%s\n' "$out" | head -1)
  rest=$(printf '%s\n' "$out" | tail -n +2 | tr '\n' ' ')
  [ -z "$rest" ] && rest="nenhum"
  echo "| $label | ${base:0:9} | ${head:0:9} | $rc | ${tree:0:9} | $rest |"
}
row "main × #41 (sem reconciliar)" "$MAIN" 108a1146d
row "main × #41 (T0 reconciliada)" "$MAIN" "$T0"
row "T0 × #46" "$T0" "$P46"
row "C1 × #47" "$C1" "$P47"
row "C2 × #49" "$C2" "$P49"
row "T0 × #49 (atalho linear)" "$T0" "$P49"
echo
echo "commits sintéticos da pilha (dangling, nenhuma ref criada):"
echo "  C1=${C1:-?}  C2=${C2:-?}  C3=${C3:-?}"
echo "  árvores: C1=$(git rev-parse ${C1}^{tree}) C2=$(git rev-parse ${C2}^{tree}) C3=$(git rev-parse ${C3}^{tree})"
echo
echo "T0 é fast-forward a partir de main? $(git merge-base --is-ancestor "$MAIN" "$T0" && echo 'SIM (main é pai de T0)' || echo NAO)"
echo "C3 contém tudo? pais de C3: $(git log -1 --format='%p' "$C3")"
echo
echo "diff C3 × T0 (o que #46+#47+#49 acrescentam sobre a #41 reconciliada):"
git diff --stat "$T0" "$C3" | tail -3
echo
echo "arquivos alterados pela pilha completa vs origin/main, por área:"
git diff --name-only "$MAIN" "$C3" | awk -F/ '{print $1}' | sort | uniq -c | sort -rn
echo
echo "verificação de sobreposição de arquivos entre as PRs (mesmo arquivo em 2+ PRs):"
python - "$MAIN" "$C3" <<'PY'
import subprocess, sys
main = sys.argv[1]
def files(a, b):
    out = subprocess.run(["git", "diff", "--name-only", a, b], capture_output=True, text=True, check=True).stdout
    return set(x for x in out.splitlines() if x)
sets = {
    "#41": files("823d75198ee367ad5b0da4390677a54ff4daac1c", "0899ac7007c05b8731a4b3d0ed6b519da2300121"),
    "#46": files("f07c1c9ac", "fa015939d"),
    "#47": files("fa015939d", "68761d8b4"),
    "#49": files("68761d8b4", "79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f"),
}
for k, v in sets.items():
    print(f"  {k}: {len(v)} arquivos")
keys = list(sets)
for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        inter = sets[keys[i]] & sets[keys[j]]
        if inter:
            print(f"  sobreposição {keys[i]} ∩ {keys[j]} = {len(inter)}: {sorted(inter)[:6]}")
PY

#!/usr/bin/env bash
# I-008 §5 — pilha #41(reconciliada) -> #46 -> #47 -> #49 sobre origin/main,
# 100% por merge-tree/commit-tree (nenhuma ref criada, nenhum push).
set -uo pipefail
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUTB="$R/.workspace/logs/i008"
OUTP='C:\Users\Usuario\Documents\GitHub\marcasalao-marketing\.workspace\logs\i008'
cd "$R" || exit 8

MAIN=$(git rev-parse origin/main)
T0=0899ac7007c05b8731a4b3d0ed6b519da2300121   # #41 reconciliada (pais: main 823d751 + 108a114)
P46=fa015939d
P47=68761d8b4
P49=79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f

echo "UTC $(date -u +%FT%TZ)"
echo "origin/main = $MAIN"
echo "T0 (#41 reconciliada) = $T0"
echo "  T0 contém main? $(git merge-base --is-ancestor "$MAIN" "$T0" && echo SIM || echo NAO)  -> merge da #41 é $( [ "$(git rev-parse "$MAIN")" = "$(git merge-base "$MAIN" "$T0")" ] && echo 'fast-forward' || echo 'merge real' )"
echo

step() { # step <rotulo> <base-commit> <head-commit>
  local label="$1" base="$2" head="$3"
  local out rc tree rest
  out=$(git merge-tree --write-tree --name-only "$base" "$head" 2>&1); rc=$?
  tree=$(printf '%s\n' "$out" | head -1)
  rest=$(printf '%s\n' "$out" | tail -n +2)
  echo "### $label"
  echo "  base=$base"
  echo "  head=$head"
  echo "  merge-tree rc=$rc  (0=limpo, 1=conflito)"
  echo "  tree=$tree"
  if [ -n "$rest" ]; then
    echo "  conflitos:"
    printf '%s\n' "$rest" | sed 's/^/    - /'
  else
    echo "  conflitos: nenhum"
  fi
  # commit sintético para encadear
  local cmt
  cmt=$(git commit-tree "$tree" -p "$base" -p "$head" -m "i008-simulacao: $label")
  echo "  commit_simulacao=$cmt"
  printf '%s' "$cmt" > "$OUTB/i008-step-${label//[^A-Za-z0-9]/}.sha"
  echo "  delta_stat_vs_base:"
  git diff --stat "$base" "$tree" | tail -6 | sed 's/^/    /'
  echo
  LAST_CMT="$cmt"; LAST_TREE="$tree"
}

step "1-46" "$T0" "$P46"
C1=$LAST_CMT
step "2-47" "$C1" "$P47"
C2=$LAST_CMT
step "3-49" "$C2" "$P49"
C3=$LAST_CMT
TREE_FINAL=$LAST_TREE

echo "=== resultado da pilha sequencial ==="
echo "  commit_final_simulado = $C3"
echo "  tree_final            = $TREE_FINAL"
echo
echo "=== atalho: main + #41 + #49 (a #49 já contém #46 e #47) ==="
SHORT=$(git merge-tree --write-tree --name-only "$T0" "$P49" 2>&1); rc=$?
STREE=$(printf '%s\n' "$SHORT" | head -1)
echo "  rc=$rc tree=$STREE"
echo "  igual à pilha sequencial? $( [ "$STREE" = "$TREE_FINAL" ] && echo 'SIM — árvore idêntica' || echo 'NAO — árvore difere' )"
if [ "$STREE" != "$TREE_FINAL" ]; then
  echo "  diferença:"
  git diff --stat "$TREE_FINAL" "$STREE" | tail -12 | sed 's/^/    /'
fi
echo
echo "=== delta total integrado vs origin/main ==="
git diff --stat "$MAIN" "$TREE_FINAL" | tail -4
echo "  arquivos em docs/: $(git diff --name-only "$MAIN" "$TREE_FINAL" -- docs | wc -l)"
echo "  arquivos em tools/: $(git diff --name-only "$MAIN" "$TREE_FINAL" -- tools | wc -l)"
echo "  arquivos em tenants/: $(git diff --name-only "$MAIN" "$TREE_FINAL" -- tenants | wc -l)"
echo "  arquivos em platform/: $(git diff --name-only "$MAIN" "$TREE_FINAL" -- platform | wc -l)"
echo
echo "=== pré-projeção do conflito da #41 sem reconciliação (contraste) ==="
git merge-tree --write-tree --name-only "$MAIN" 108a1146d 2>&1 | head -8 | sed 's/^/  /'
echo
echo "UTC $(date -u +%FT%TZ)"
printf '%s\n' "$C3" > "$OUTB/i008-final-commit.txt"
printf '%s\n' "$TREE_FINAL" > "$OUTB/i008-final-tree.txt"
echo "gravado em i008-final-commit.txt / i008-final-tree.txt"

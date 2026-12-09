#!/usr/bin/env bash
# I-009 §3 — revalidação da árvore combinada no head novo da #49 (fc98bb8).
# Somente leitura no remoto: merge-tree (in-memory) + commit-tree local em objeto solto.
# Nenhum push, nenhum merge remoto, nenhuma ref criada.
set -uo pipefail
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i009"
mkdir -p "$OUT"
cd "$R" || exit 9

MAIN=823d75198ee367ad5b0da4390677a54ff4daac1c
H41=108a1146d8d479025773c6b7628d37f9fefad2c5
T0=0899ac7007c05b8731a4b3d0ed6b519da2300121
H46=fa015939d
H47=68761d8b4
H49n=fc98bb8fe8c2a508cc18c607b4bd101250936171
H49v=05bcb96d86d70e4f54b56b1926fa3c8a405cdbad
C3=f325ab11f8b538d365a3fc92e089e00a4a8010b9
H50=c8d56105fa56186b917fa1d80e97fb9e17f5ba35
L50=b026efd

export GIT_AUTHOR_NAME="I-009" GIT_AUTHOR_EMAIL="i009@local"
export GIT_COMMITTER_NAME="I-009" GIT_COMMITTER_EMAIL="i009@local"

echo "=== data UTC ==="; date -u +"%Y-%m-%dT%H:%M:%SZ"

# degrau <rotulo> <commit-base> <head> -> stdout: "COMMIT TREE"; stderr: diagnóstico
degrau() {
  local out rc tree commit
  out=$(git merge-tree --write-tree "$2" "$3" 2>&1); rc=$?
  tree=$(printf '%s\n' "$out" | head -1 | cut -d' ' -f1)
  if [ "$rc" -ne 0 ]; then
    printf '%-40s rc=%s CONFLITO:\n' "$1" "$rc" >&2
    printf '%s\n' "$out" | sed -n '2,25p' >&2
    return 1
  fi
  commit=$(git commit-tree "$tree" -p "$2" -p "$3" -m "I-009 simulacao: $1")
  printf '%-40s rc=0 limpo  tree=%s commit=%s\n' "$1" "${tree:0:12}" "${commit:0:9}" >&2
  printf '%s %s' "$commit" "$tree"
}

echo
echo "=== escada main -> #46 -> #47 -> #49(fc98bb8) -> #41(T0) ==="
{ read -r C1 T1; } < <(degrau "P1 main x #46" "$MAIN" "$H46" | tail -1)
{ read -r C2 T2; } < <(degrau "P2 C1 x #47" "$C1" "$H47" | tail -1)
{ read -r C3n T3n; } < <(degrau "P3 C2 x #49@fc98bb8" "$C2" "$H49n" | tail -1)
{ read -r C4 T4; } < <(degrau "P4 C3n x #41(T0)" "$C3n" "$T0" | tail -1)

echo
echo "===对照组: escada com o head VALIDADO na I-008 (#49@05bcb96) ==="
{ read -r C3v T3v; } < <(degrau "Q3 C2 x #49@05bcb96" "$C2" "$H49v" | tail -1)
{ read -r C4v T4v; } < <(degrau "Q4 C3v x #41(T0)" "$C3v" "$T0" | tail -1)

echo
echo "=== cruzamentos documentais sobre C4 (árvore final I-009) ==="
degrau "D1 C4 x #50@c8d5610 (remoto)" "$C4" "$H50" >/dev/null
degrau "D2 C4 x #50@b026efd (local)" "$C4" "$L50" >/dev/null
degrau "D3 C4 x #41-publicado@108a114" "$C4" "$H41" >/dev/null

echo
echo "=== comparação com a I-008 ==="
C3T=$(git rev-parse "$C3^{tree}")
echo "T3n (46+47+49@fc98bb8) = $T3n"
echo "T3v (46+47+49@05bcb96) = $T3v"
echo "T4  (final I-009)      = $T4"
echo "T4v (final com head antigo) = $T4v"
echo "C3' (I-008 final)      = $C3T"
echo
echo "--- T3n vs T3v ---"; git diff-tree -r --name-status --no-commit-id "$T3v" "$T3n"; echo "^^ vazio = idênticas"
echo "--- T3n vs T3v excluindo docs/ ---"; git diff-tree -r --name-status --no-commit-id "$T3v" "$T3n" -- ':!docs'; echo "^^ vazio = só documentação"
echo "--- T4 vs C3' ---"; git diff-tree -r --name-status --no-commit-id "$C3T" "$T4"; echo "^^ vazio = árvore integrada inalterada pela deriva"
echo "--- T4 vs C3' excluindo docs/ ---"; git diff-tree -r --name-status --no-commit-id "$C3T" "$T4" -- ':!docs'; echo "^^ vazio = só documentação"
echo "--- T4 vs T4v ---"; git diff-tree -r --name-status --no-commit-id "$T4v" "$T4"; echo "^^"

echo
echo "=== objetos soltos criados (sem ref) ==="
for c in "$C1" "$C2" "$C3n" "$C4" "$C3v" "$C4v"; do git log --format='%h %s' -1 "$c" 2>/dev/null | cut -c1-90; done

{ echo "# data $(date -u +%FT%TZ)"
  echo "C1=$C1"; echo "T1=$T1"; echo "C2=$C2"; echo "T2=$T2"; echo "C3n=$C3n"; echo "T3n=$T3n"
  echo "C4=$C4"; echo "T4=$T4"; echo "C3v=$C3v"; echo "T3v=$T3v"; echo "C4v=$C4v"; echo "T4v=$T4v"; } > "$OUT/i009-trees.env"
echo; cat "$OUT/i009-trees.env"

#!/usr/bin/env bash
# Etapa G/D de MKT-BACKUP-01: transforma o estado sujo de uma worktree em um commit
# de preservacao, SEM alterar a worktree de origem (HEAD, branch, indice e arquivos
# intactos) e SEM criar novo checkout.
#
# Metodo: indice temporario + hash-object --path (mesma normalizacao que `git add`
# aplicaria) + write-tree + commit-tree + update-ref. So adiciona objetos e uma ref.
#
# Uso: preserva_sujo.sh <base-commit> <dir-da-worktree> <ref-destino> <lista-de-arquivos> <mensagem>
set -euo pipefail

RAIZ="$(git -C "$(dirname "$0")/../../.." rev-parse --show-toplevel)"
BASE="$1"; WT="$2"; REF="refs/heads/$3"; LISTA="$4"; MSG="$5"

WT_ABS="$(cd "$WT" && pwd)"
[ -f "$LISTA" ] || { echo "lista inexistente: $LISTA" >&2; exit 1; }

TMPDIR_TASK="$RAIZ/.workspace/tmp/mktbackup"
mkdir -p "$TMPDIR_TASK"
IDX="$TMPDIR_TASK/index.$(basename "$3")"
rm -f "$IDX"

export GIT_DIR="$RAIZ/.git"
export GIT_WORK_TREE="$WT_ABS"
export GIT_INDEX_FILE="$IDX"

git read-tree "$BASE"

n=0
while IFS= read -r f; do
  [ -z "$f" ] && continue
  if [ ! -e "$WT_ABS/$f" ]; then echo "  AUSENTE na origem: $f" >&2; continue; fi
  blob="$(git hash-object -w --path="$f" -- "$WT_ABS/$f")"
  git update-index --add --cacheinfo "100644,$blob,$f"
  n=$((n+1))
done < "$LISTA"

TREE="$(git write-tree)"
COMMIT="$(git commit-tree "$TREE" -p "$BASE" -m "$MSG")"
git update-ref "$REF" "$COMMIT"
unset GIT_INDEX_FILE
echo "PRESERVADO $3"
echo "  base:   $BASE"
echo "  arq:    $n"
echo "  tree:   $TREE"
echo "  commit: $COMMIT"

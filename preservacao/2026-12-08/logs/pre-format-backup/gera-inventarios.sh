#!/usr/bin/env bash
# MKT-BACKUP-01 — gera os inventários 01 (Git) e 02 (worktrees) a partir de comandos reais.
# Somente leitura sobre o repositório; escreve apenas sob <RAIZ>/.workspace/logs/pre-format-backup/.
set -u
RAIZ="$(git rev-parse --show-toplevel)"
OUT="$RAIZ/.workspace/logs/pre-format-backup"
mkdir -p "$OUT"
UTC="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

# ---------------------------------------------------------------- 01 — Git
{
  echo "# 01 — Inventário Git (MKT-BACKUP-01)"
  echo
  echo "- Gerado em: \`$UTC\` por comando, a partir de saída real (não transcrito à mão)."
  echo "- Raiz: \`$RAIZ\`"
  echo
  echo "## Referência oficial"
  echo
  echo '```'
  git remote -v
  echo '```'
  echo
  echo "## Estado do checkout principal"
  echo
  echo '```'
  echo "branch: $(git rev-parse --abbrev-ref HEAD)"
  echo "HEAD:   $(git rev-parse HEAD)"
  echo "origin/main: $(git rev-parse origin/main)"
  git rev-list --left-right --count main...origin/main | awk '{print "main vs origin/main: ahead="$1" behind="$2}'
  echo '```'
  echo
  echo "## Status (working tree do checkout principal)"
  echo
  echo '```'
  git status --short
  echo '```'
  echo
  echo "## Stashes"
  echo
  echo '```'
  git stash list
  echo "(vazio = nenhum stash)"
  echo '```'
  echo
  echo "## Tags"
  echo
  echo '```'
  git tag
  echo '```'
  echo
  echo "## Git LFS"
  echo
  echo '```'
  git lfs env 2>&1 | sed -n '1,12p'
  echo '--- .gitattributes ---'
  cat .gitattributes 2>/dev/null || echo "(sem .gitattributes)"
  echo '--- ponteiros LFS versionados ---'
  git grep -l "git-lfs.github.com/spec/v1" HEAD -- 2>/dev/null | head -20 || echo "(nenhum pointer LFS encontrado na HEAD)"
  echo '```'
  echo
  echo "## Branches locais: upstream, ahead/behind"
  echo
  echo '```'
  printf "%-46s %-10s %-8s %-48s %s\n" BRANCH HEAD AHEAD BEHIND UPSTREAM
  git for-each-ref --format='%(refname:short)|%(objectname:short)|%(upstream:short)|%(upstream:track)' refs/heads \
  | while IFS='|' read -r b h u t; do
      a=$(echo "$t" | sed -n 's/.*ahead \([0-9]*\).*/\1/p'); bh=$(echo "$t" | sed -n 's/.*behind \([0-9]*\).*/\1/p')
      printf "%-46s %-10s %-8s %-48s %s\n" "$b" "$h" "${a:-0}" "${bh:-0}" "${u:-<nenhum>}"
    done
  echo '```'
  echo
  echo "## Publicação: HEAD local já existe em alguma ref remota?"
  echo
  echo '```'
  for b in $(git for-each-ref --format='%(refname:short)' refs/heads); do
    h=$(git rev-parse "$b")
    cont=$(git for-each-ref --format='%(refname:short)' refs/remotes/origin \
      | while read -r r; do if git merge-base --is-ancestor "$h" "$r" 2>/dev/null; then echo "$r"; break; fi; done)
    if [ -z "$cont" ]; then printf "%-46s head=%s  SÓ-LOCAL (não contido em nenhuma ref remota)\n" "$b" "${h:0:7}";
    else printf "%-46s head=%s  publicado (contido em %s)\n" "$b" "${h:0:7}" "$cont"; fi
  done
  echo '```'
  echo
  echo "## Commits exclusivos das branches não publicadas"
  echo
  echo '```'
  for b in codex/n003-operational-readiness feat/hf-first-01-studio-functional integration/i006-pr41-reconcile sim/i006-compat; do
    up=$(git rev-parse --abbrev-ref "$b@{upstream}" 2>/dev/null || echo origin/main)
    echo "--- $b (vs $up): $(git rev-list --count "$up..$b") commits exclusivos"
    git log --oneline --no-decorate "$up..$b"
    echo
  done
  echo '```'
} > "$OUT/01-INVENTARIO-GIT.md"

# ---------------------------------------------------------------- 02 — worktrees
{
  echo "# 02 — Inventário de worktrees (MKT-BACKUP-01)"
  echo
  echo "- Gerado em: \`$UTC\` por comando (somente leitura, \`--no-optional-locks\`)."
  echo "- Classificação conforme §7 do PROMPT MASTER."
  echo
  echo '```'
  git worktree list --porcelain
  echo '```'
  echo
  echo "## Estado por worktree (branch, HEAD, sujo, não rastreado, commits exclusivos)"
  echo
  echo '```'
  printf "%-52s %-10s %-26s %5s %5s %s\n" CAMINHO HEAD BRANCH MOD UNK EXCLUSIVOS
  git worktree list --porcelain | sed -n 's/^worktree //p' | while read -r p; do
    [ -d "$p" ] || { printf "%-52s %s\n" "$p" "AUSENTE"; continue; }
    h=$(git --no-optional-locks -C "$p" rev-parse --short HEAD 2>/dev/null)
    br=$(git --no-optional-locks -C "$p" rev-parse --abbrev-ref HEAD 2>/dev/null)
    st=$(git --no-optional-locks -C "$p" status --porcelain 2>/dev/null)
    m=$(printf '%s\n' "$st" | grep -c '^.[MDRUA]'); u=$(printf '%s\n' "$st" | grep -c '^??')
    up=$(git --no-optional-locks -C "$p" rev-parse --abbrev-ref '@{upstream}' 2>/dev/null)
    if [ -n "$up" ]; then excl=$(git rev-list --count "$up..HEAD" 2>/dev/null); else excl="?"; fi
    printf "%-52s %-10s %-26s %5s %5s %s\n" "${p#C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/}" "$h" "$br" "$m" "$u" "$excl"
  done
  echo '```'
  echo
  echo "## Detalhe das worktrees sujas"
  echo
  echo '```'
  git worktree list --porcelain | sed -n 's/^worktree //p' | while read -r p; do
    [ -d "$p" ] || continue
    st=$(git --no-optional-locks -C "$p" status --porcelain 2>/dev/null)
    [ -z "$st" ] && continue
    echo "=== $p"
    printf '%s\n' "$st"
    echo
  done
  echo '```'
} > "$OUT/02-INVENTARIO-WORKTREES.md"

echo "gerado: $OUT/01-INVENTARIO-GIT.md"
echo "gerado: $OUT/02-INVENTARIO-WORKTREES.md"
wc -l "$OUT/01-INVENTARIO-GIT.md" "$OUT/02-INVENTARIO-WORKTREES.md"

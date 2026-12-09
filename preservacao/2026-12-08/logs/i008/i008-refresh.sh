#!/usr/bin/env bash
# I-008 — re-confirmacao de SHAs e gates (nao trabalhar com referencia desatualizada).
# Somente leitura: GETs na API. Nenhuma escrita, nenhum push, nenhuma mudanca de Draft.
# Args: <dir-de-saida-posix> — evitar literal de caminho dentro do python chamado sem args.
set -uo pipefail
OUT="${1:?uso: i008-refresh.sh <dir-saida>}"
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OWNER="Jonatasbottaro"; REPO="marcasalao-marketing"
API="https://api.github.com/repos/$OWNER/$REPO"
GH_TOKEN=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
[ -z "$GH_TOKEN" ] && { echo "sem token"; exit 9; }
api_get() {
  local code
  code=$(curl -sS -o "$2" -w '%{http_code}' -H "Authorization: Bearer $GH_TOKEN" \
    -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28' "$1")
  echo "HTTP $code  $1"
}
echo "=== UTC ==="; date -u +"%Y-%m-%dT%H:%M:%SZ"; echo

PIN41=108a1146d8d479025773c6b7628d37f9fefad2c5
PIN46=fa015939d
PIN47=68761d8b4
PIN49=79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f

for n in 41 46 47 49 50; do
  api_get "$API/pulls/$n" "$OUT/i008-refresh-pr$n.json" >/dev/null
  python - "$OUT/i008-refresh-pr$n.json" "$n" <<'PY'
import json, sys
p, n = sys.argv[1], sys.argv[2]
d = json.load(open(p, encoding="utf-8"))
print("PR #%s  state=%s merged=%s draft=%s" % (n, d.get("state"), d.get("merged"), d.get("draft")))
print("   head=%s  base=%s" % (d["head"]["sha"], d["base"]["sha"][:9]))
print("   mergeable=%s mergeable_state=%s rebaseable=%s" % (d.get("mergeable"), d.get("mergeable_state"), d.get("rebaseable")))
print("   updated=%s  commits=%s changed_files=%s  +%s/-%s" % (
    d.get("updated_at"), d.get("commits"), d.get("changed_files"),
    d.get("additions"), d.get("deletions")))
print("   merge_commit_sha=%s" % d.get("merge_commit_sha"))
PY
done
echo
echo "=== PINs usados na pilha simulada (conferencia de deriva) ==="
for pair in "41:$PIN41" "46:$PIN46" "47:$PIN47" "49:$PIN49"; do
  n=${pair%%:*}; pin=${pair#*:}
  now=$(python -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['head']['sha'])" "$OUT/i008-refresh-pr$n.json" 2>/dev/null)
  case "$now" in
    "$pin"*) echo "  #$n head IGUAL ao pin ($pin)";;
    *) echo "  #$n head MUDOU: pin=$pin agora=$now  -> REVIFICAR";;
  esac
done
echo
api_get "$API/commits/$PIN49/check-runs?per_page=100" "$OUT/i008-refresh-pr49-checkruns.json"
python - "$OUT/i008-refresh-pr49-checkruns.json" <<'PY'
import json, sys, collections
d = json.load(open(sys.argv[1], encoding="utf-8"))
print("check-runs no head da #49:", d.get("total_count"))
agg = collections.OrderedDict()
for c in d.get("check_runs", []):
    agg.setdefault(c["name"], []).append((c["status"], c["conclusion"], c.get("html_url", "")))
for name, runs in agg.items():
    for st, con, url in runs:
        print("  %-40s %-12s %-10s" % (name, st, con if con else "-"))
PY
echo
echo "=== origin/main e derivas das branches ==="
cd "$R" && git ls-remote origin refs/heads/main refs/heads/docs/i006-consolidacao refs/heads/integration/i006-pr41-reconcile 2>/dev/null

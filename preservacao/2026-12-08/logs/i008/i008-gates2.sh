#!/usr/bin/env bash
# I-008 §3 — mecânica real dos merges x exigência de revisão; e §4 check-suites por event.
set -uo pipefail
RWIN='C:\Users\Usuario\Documents\GitHub\marcasalao-marketing'
R="$RWIN"
OUTP="$RWIN\.workspace\logs\i008"       # forma Windows p/ argv do python
OUTB="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i008"  # forma POSIX p/ curl/bash
OWNER="Jonatasbottaro"; REPO="marcasalao-marketing"
API="https://api.github.com/repos/$OWNER/$REPO"
GH_TOKEN=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
[ -z "$GH_TOKEN" ] && { echo "sem token"; exit 9; }

gh_get() {
  local code
  code=$(curl -sS -o "$2" -w '%{http_code}' -H "Authorization: Bearer $GH_TOKEN" \
    -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28' "$API$1")
  echo "HTTP $code  $1"
}

echo "=== UTC ==="; date -u +"%Y-%m-%dT%H:%M:%SZ"

echo
echo "=== A) metadados de merge das PRs fechadas ==="
for p in 39 40 44 45 48; do
  gh_get "/pulls/$p" "$OUTB/i008-pr$p.json" >/dev/null
  python - "$p" "$OUTP/i008-pr$p.json" <<'PY'
import json,sys
p,body=sys.argv[1],sys.argv[2]
pr=json.load(open(body,encoding='utf-8'))
mb=pr.get('merged_by') or {}
print(f"  PR#{p}: state={pr.get('state')} merged={pr.get('merged')} "
      f"merge_commit={str(pr.get('merge_commit_sha'))[:9]} merged_by={mb.get('login')} "
      f"merged_at={pr.get('merged_at')} commits={pr.get('commits')} "
      f"mergeable={pr.get('mergeable')}/{pr.get('mergeable_state')} "
      f"auto_merge={bool(pr.get('auto_merge'))}")
PY
done

echo
echo "=== B) commits de merge na main (autor/committer + mecânica) ==="
git -C "$R" log --first-parent --merges -n 8 --format='  %h pais=%p author=%an <%ae> %cI | %s' origin/main
echo "  --- últimos 6 não-merge na primeira ponta ---"
git -C "$R" log --first-parent -n 6 --no-merges --format='  %h %cI %an | %s' origin/main

echo
echo "=== C) reviews aprovando alguma PR do repo (busca ampla) ==="
for p in 41 46 47 49 50; do
  gh_get "/pulls/$p/reviews" "$OUTB/i008-pr$p-reviews.json" >/dev/null
  python - "$p" "$OUTP/i008-pr$p-reviews.json" <<'PY'
import json,sys
rv=json.load(open(sys.argv[2],encoding='utf-8'))
print(f"  PR#{sys.argv[1]}: reviews={len(rv) if isinstance(rv,list) else rv}")
if isinstance(rv,list):
    for x in rv: print(f"     - {x.get('user',{}).get('login')} {x.get('state')} {x.get('submitted_at')}")
PY
done

echo
echo "=== D) check-suites do head da #49 por event ==="
gh_get "/pulls/49" "$OUTB/i008-pr49.json" >/dev/null
S49=$(python - "$OUTP/i008-pr49.json" <<'PY'
import json,sys
pr=json.load(open(sys.argv[1],encoding='utf-8'))
print(pr['head']['sha'])
PY
)
echo "  head #49 = $S49"
gh_get "/commits/$S49/check-suites?per_page=100" "$OUTB/i008-pr49-check-suites.json" >/dev/null
python - "$OUTP/i008-pr49-check-suites.json" <<'PY'
import json,sys
from collections import defaultdict
d=json.load(open(sys.argv[1],encoding='utf-8'))
suites=d.get('check_suites',[])
print(f"  total_suites={len(suites)}")
by=defaultdict(list)
for s in suites: by[s.get('event')].append(s)
for ev in sorted(by, key=lambda x: str(x)):
    print(f"  --- event={ev} ({len(by[ev])} suites) ---")
    for s in sorted(by[ev], key=lambda x: str(x.get('workflow'))):
        print(f"     wf={str(s.get('workflow')):<34} head={(s.get('head_sha') or '')[:9]} "
              f"status={s.get('status'):<12} concl={str(s.get('conclusion')):<10} "
              f"runs={s.get('runs')} latest={s.get('latest_check_runs_count')} "
              f"submitted={s.get('submitted_at')} url={s.get('html_url','')}")
PY
echo "=== fim ==="

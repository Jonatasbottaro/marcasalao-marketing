#!/usr/bin/env bash
# I-008 §3/§4 — visibilidade do repo, refresh da #41, runs de Actions por event.
set -uo pipefail
RWIN='C:\Users\Usuario\Documents\GitHub\marcasalao-marketing'
OUTP="$RWIN\.workspace\logs\i008"
OUTB="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i008"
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
echo "=== UTC ==="; date -u +"%Y-%m-%dT%H:%M:%SZ"

echo
echo "=== A) visibilidade/plan do repo (explica enforcement de reviews) ==="
api_get "https://api.github.com/repos/$OWNER/$REPO" "$OUTB/i008-repo.json" >/dev/null
python - "$OUTP/i008-repo.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
for k in ('name','private','visibility','has_issues','default_branch','permissions','owner'):
    v=d.get(k)
    if k=='permissions' and isinstance(v,dict): v={x:v[x] for x in v if isinstance(v[x],bool)}
    if k=='owner' and isinstance(v,dict): v=v.get('login')
    print(f"  {k}: {v}")
PY

echo
echo "=== B) refresh #41 (endpoint individual) + ancestrais ==="
api_get "$API/pulls/41" "$OUTB/i008-pr41-v2.json" >/dev/null
python - "$OUTP/i008-pr41-v2.json" <<'PY'
import json,sys
pr=json.load(open(sys.argv[1],encoding='utf-8'))
print(f"  #41 mergeable={pr.get('mergeable')} mergeable_state={pr.get('mergeable_state')} "
      f"merge_commit_sha={str(pr.get('merge_commit_sha'))[:9]} draft={pr.get('draft')} "
      f"state={pr.get('state')} updated={pr.get('updated_at')}")
print(f"  base={pr['base']['sha'][:9]} ({pr['base']['ref']}) head={pr['head']['sha'][:9]} ({pr['head']['ref']})")
PY
git -C "$R" fetch origin --prune --quiet
echo "  origin/main = $(git -C "$R" rev-parse --short=9 origin/main)  full=$(git -C "$R" rev-parse origin/main)"
echo "  a89604c5 e ancestral de 823d75198? $(git -C "$R" merge-base --is-ancestor a89604c5b5a861e9a2e80a74135e1a876ec038e8 origin/main && echo SIM || echo NAO)"
echo "  commits main desde o base da #41: $(git -C "$R" rev-list --count a89604c5b5a861e9a2e80a74135e1a876ec038e8..origin/main)"
git -C "$R" log --format='    %h %cI %s' a89604c5b5a861e9a2e80a74135e1a876ec038e8..origin/main

echo
echo "=== C) runs de Actions no head da #49 (79fe146c6) por event ==="
api_get "$API/actions/runs?head_sha=79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f&per_page=100" "$OUTB/i008-pr49-runs.json" >/dev/null
python - "$OUTP/i008-pr49-runs.json" <<'PY'
import json,sys
from collections import defaultdict
d=json.load(open(sys.argv[1],encoding='utf-8'))
runs=d.get('workflow_runs',[])
print(f"  total_runs={len(runs)} (total_count={d.get('total_count')})")
by=defaultdict(list)
for r in runs: by[r.get('event')].append(r)
for ev in sorted(by):
    print(f"  --- event={ev}: {len(by[ev])} runs ---")
    for r in sorted(by[ev], key=lambda x: (str(x.get('name')), str(x.get('run_attempt')))):
        st=r.get('status'); co=r.get('conclusion')
        dur=''
        if r.get('created_at') and r.get('updated_at'):
            from datetime import datetime
            f='%Y-%m-%dT%H:%M:%SZ'
            dt=datetime.strptime(r['updated_at'],f)-datetime.strptime(r['created_at'],f)
            dur=f" dur={int(dt.total_seconds())}s"
        print(f"     id={r.get('id')} attempt={r.get('run_attempt')} {str(r.get('name'))[:38]:<38} "
              f"wf_file={str(r.get('path') or r.get('name'))[:34]:<34} status={st:<12} concl={str(co):<10}{dur} "
              f"branch={r.get('head_branch')} check_suita={r.get('check_suite',{}).get('id')}")
PY

echo
echo "=== D) check-runs agregados por nome no head da #49 ==="
api_get "$API/commits/79fe146c6e86c985b2bd2bd0a4fb70cc67d8f56f/check-runs?per_page=100" "$OUTB/i008-pr49-checkruns.json" >/dev/null
python - "$OUTP/i008-pr49-checkruns.json" <<'PY'
import json,sys
from collections import defaultdict
d=json.load(open(sys.argv[1],encoding='utf-8'))
crs=d.get('check_runs',[])
print(f"  total_check_runs={len(crs)}")
agg=defaultdict(list)
for c in crs: agg[c['name']].append(c)
for n in sorted(agg):
    for c in agg[n]:
        det=c.get('details_url') or ''
        print(f"  {n[:52]:<52} status={c['status']:<11} concl={str(c['conclusion']):<10} "
              f"app={c.get('app',{}).get('name')} det_url={det[:88]}")
        print(f"      started={c.get('started_at')} completed={c.get('completed_at')} output_title={str((c.get('output') or {}).get('title'))[:60]}")
PY
echo "=== fim ==="

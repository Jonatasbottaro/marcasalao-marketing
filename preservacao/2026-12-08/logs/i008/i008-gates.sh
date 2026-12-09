#!/usr/bin/env bash
# I-008 §3/§4 — evidência read-only: proteção da main, revisões das PRs mescladas,
# estado de merge das PRs abertas e check-suites da #49 separados por `event`.
set -uo pipefail
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i008"
mkdir -p "$OUT"
OWNER="Jonatasbottaro"
REPO="marcasalao-marketing"
API="https://api.github.com/repos/$OWNER/$REPO"

GH_TOKEN=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
if [ -z "${GH_TOKEN}" ]; then echo "sem token"; exit 9; fi

gh_get() { # gh_get <path> <outfile>
  local path="$1" out="$2"
  local code
  code=$(curl -sS -o "$out" -w '%{http_code}' \
    -H "Authorization: Bearer $GH_TOKEN" -H 'Accept: application/vnd.github+json' \
    -H 'X-GitHub-Api-Version: 2022-11-28' "$API$path")
  echo "HTTP $code  $path"
}

echo "=== data UTC ==="
date -u +"%Y-%m-%dT%H:%M:%SZ"

echo
echo "=== 1) protection bruta da main ==="
gh_get "/branches/main/protection" "$OUT/i008-protection-raw.json"
python - "$OUT/i008-protection-raw.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
for k in sorted(d):
    v=d[k]
    enabled = v.get('enabled') if isinstance(v,dict) and 'enabled' in v else v
    print(f"  {k}: {json.dumps(enabled,ensure_ascii=False)[:150]}")
print("  chaves:", sorted(d))
PY

echo
echo "=== 2) endpoint específico required_pull_request_reviews ==="
gh_get "/branches/main/protection/required_pull_request_reviews" "$OUT/i008-req-reviews.json"
head -c 300 "$OUT/i008-req-reviews.json"; echo

echo
echo "=== 3) revisões das PRs mescladas (prova empírica de exigência de approval) ==="
for p in 40 44 45 48; do
  gh_get "/pulls/$p/reviews" "$OUT/i008-pr$p-reviews.json" >/dev/null
  python - "$p" "$OUT/i008-pr$p-reviews.json" <<'PY'
import json,sys
p,body=sys.argv[1],sys.argv[2]
try: rv=json.load(open(body,encoding='utf-8'))
except Exception as e: print(f"  PR#{p}: leitura falhou {e}"); raise SystemExit
if not isinstance(rv,list): print(f"  PR#{p}: {rv}"); raise SystemExit
from collections import Counter
c=Counter(x.get('state') for x in rv)
print(f"  PR#{p}: total={len(rv)} estados={dict(c)}")
for x in rv:
    print(f"     - {x.get('user',{}).get('login')} {x.get('state')} submitted={x.get('submitted_at')}")
PY
done

echo
echo "=== 4) PRs abertas: mergeable / mergeable_state / head ==="
gh_get "/pulls?state=open&per_page=100" "$OUT/i008-open-prs.json" >/dev/null
python - "$OUT/i008-open-prs.json" <<'PY'
import json,sys
for pr in json.load(open(sys.argv[1],encoding='utf-8')):
    print(f"  #{pr['number']:<3} {pr['title'][:52]:<52} draft={str(pr['draft']):<5} "
          f"mergeable={pr.get('mergeable')} state={pr.get('mergeable_state')} "
          f"head={pr['head']['sha'][:9]} base={pr['base']['sha'][:9]} upd={pr['updated_at']}")
PY

echo
echo "=== 5) check-suites do head atual da #49 separados por event ==="
S49=$(python -c "
import json;d=json.load(open('$OUT/i008-open-prs.json',encoding='utf-8'))
print([p['head']['sha'] for p in d if p['number']==49][0])")
echo "  head #49 = $S49"
gh_get "/commits/$S49/check-suites" "$OUT/i008-pr49-check-suites.json" >/dev/null
python - "$S49" "$OUT/i008-pr49-check-suites.json" <<'PY'
import json,sys
sha,body=sys.argv[1],sys.argv[2]
d=json.load(open(body,encoding='utf-8'))
suites=d.get('check_suites',[])
print(f"  total_suites={len(suites)}")
for s in sorted(suites,key=lambda x:(x.get('event') or '',x.get('workflow') or '')):
    print(f"  event={str(s.get('event')):<13} wf={str(s.get('workflow')):<32} "
          f"head={(s.get('head_sha') or '')[:9]} status={s.get('status'):<12} "
          f"conclusion={str(s.get('conclusion')):<10} "
          f"runs={s.get('runs')} latest={str(s.get('latest_check_runs_count'))} "
          f"submitted={s.get('submitted_at')}")
PY
gh_get "/commits/$S49/check-runs?per_page=100" "$OUT/i008-pr49-check-runs.json" >/dev/null
python - "$OUT/i008-pr49-check-runs.json" <<'PY'
import json
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/dev/stdin',encoding='utf-8'))
for c in d.get('check_runs',[]):
    print(f"  {c['name'][:58]:<58} status={c['status']:<11} concl={str(c['conclusion']):<10} "
          f"started={c.get('started_at')} completed={c.get('completed_at')}")
PY
echo "=== fim ==="

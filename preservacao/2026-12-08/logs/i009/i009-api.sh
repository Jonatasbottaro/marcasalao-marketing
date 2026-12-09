#!/usr/bin/env bash
# I-009 — evidência read-only pela API: estado das PRs, check-runs do head novo da #49,
# proteção da main e sincronismo da branch da #50. Nenhuma escrita remota.
set -uo pipefail
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i009"
mkdir -p "$OUT"
OWNER="Jonatasbottaro"; REPO="marcasalao-marketing"
API="https://api.github.com/repos/$OWNER/$REPO"

GH_TOKEN=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
if [ -z "${GH_TOKEN}" ]; then echo "sem token"; exit 9; fi

gh_get() { local code; code=$(curl -sS -o "$2" -w '%{http_code}' -H "Authorization: Bearer $GH_TOKEN" -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28' "$API$1"); echo "HTTP $code  $1"; }

echo "=== data UTC ==="; date -u +"%Y-%m-%dT%H:%M:%SZ"

echo; echo "=== 1) PRs ==="
for n in 41 46 47 49 50; do gh_get "/pulls/$n" "$OUT/i009-pr-$n.json"; done
python - "$OUT" <<'PY'
import json, sys, os
out = sys.argv[1]
for n in (41, 46, 47, 49, 50):
    d = json.load(open(os.path.join(out, f"i009-pr-{n}.json"), encoding="utf-8"))
    print(f"#{n:<3} {d['state']:6} draft={str(d['draft']):5} "
          f"head={d['head']['sha'][:9]} base={d['base']['sha'][:9]} "
          f"mergeable={d.get('mergeable')} state={d.get('mergeable_state')} "
          f"mcsha={(d.get('merge_commit_sha') or '')[:9]} "
          f"commits={d['commits']} files={d.get('changed_files')} +{d.get('additions')}/-{d.get('deletions')} "
          f"updated={d['updated_at']}")
    print(f"      head.ref={d['head']['ref']}  repo={d['head']['repo']['full_name'] if d['head'].get('repo') else '?'}")
PY

echo; echo "=== 2) check-runs do head novo da #49 (fc98bb8) ==="
gh_get "/commits/fc98bb8fe8c2a508cc18c607b4bd101250936171/check-runs?per_page=100" "$OUT/i009-checks-49new.json"
python - "$OUT/i009-checks-49new.json" <<'PY'
import json, sys, re, datetime
d = json.load(open(sys.argv[1], encoding="utf-8"))
rows = d.get("check_runs", [])
print(f"total_count={d.get('total_count')}  recebidos={len(rows)}")
utc = datetime.timezone.utc
now = datetime.datetime.now(utc)
for c in sorted(rows, key=lambda x: (x["name"], x.get("completed_at") or "")):
    det = c.get("details_url") or ""
    m = re.search(r"/actions/runs/(\d+)", det)
    run = m.group(1) if m else "-"
    st, con = c["status"], c.get("conclusion")
    started, done = c.get("started_at"), c.get("completed_at")
    dur = ""
    if started and done:
        s = datetime.datetime.fromisoformat(started.replace("Z", "+00:00")).replace(tzinfo=utc)
        e = datetime.datetime.fromisoformat(done.replace("Z", "+00:00")).replace(tzinfo=utc)
        dur = f" {(e-s).total_seconds()/60:5.1f}min"
    live = ""
    if st != "completed" and started:
        s = datetime.datetime.fromisoformat(started.replace("Z", "+00:00")).replace(tzinfo=utc)
        live = f" (rodando ha {(now-s).total_seconds()/60:.1f}min)"
    print(f"  {c['name'][:44]:44} {st:12} {str(con):8} run={run:>12}{dur}{live}")
PY

echo; echo "=== 3) proteção da main ==="
gh_get "/branches/main/protection" "$OUT/i009-protection-raw.json"
gh_get "/branches/main/protection/required_pull_request_reviews" "$OUT/i009-req-reviews.json"
gh_get "/branches/main/protection/required_status_checks" "$OUT/i009-req-status.json"
python - "$OUT/i009-protection-raw.json" "$OUT/i009-req-reviews.json" "$OUT/i009-req-status.json" <<'PY'
import json, sys
raw = json.load(open(sys.argv[1], encoding="utf-8"))
print("chaves presentes em /protection:", sorted(raw.keys()))
print("required_status_checks (no corpo):", "AUSENTE" if "required_status_checks" not in raw else raw["required_status_checks"])
print("enforce_admins:", raw.get("enforce_admins", {}).get("enabled"))
for p, lbl in ((sys.argv[2], "required_pull_request_reviews"), (sys.argv[3], "required_status_checks (endpoint)")):
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        print(lbl, "ERRO", e); continue
    if "message" in d:
        print(f"{lbl}: HTTP-erro {d.get('message')}")
    else:
        print(f"{lbl}: {json.dumps(d, ensure_ascii=False)[:400]}")
PY

echo; echo "=== 4) sincronismo da branch da #50 ==="
gh_get "/branches/docs%2Fi006-consolidacao" "$OUT/i009-branch-50.json"
python - "$OUT/i009-branch-50.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
if "commit" in d:
    print("remoto head:", d["commit"]["sha"][:9], "|", d["commit"]["commit"]["message"].splitlines()[0])
else:
    print("resposta:", json.dumps(d)[:300])
PY

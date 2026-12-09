#!/usr/bin/env bash
# Re-medida pontual da PR #49 + check-runs do HEAD alvo. Uso no fecho da banda.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i009"
SHA=fc98bb8fe8c2a508cc18c607b4bd101250936171
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
API=https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing
AH='-H "Authorization: Bearer x"'
curl -sS -H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' \
  "$API/pulls/49" -o "$OUT/i009-pr49-recheck.json"
curl -sS -H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' \
  "$API/commits/$SHA/check-runs?per_page=100" -o "$OUT/i009-checks-49new-3.json"
curl -sS -H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' \
  "$API/branches/codex%2Fns001-hf-v11-visual-refinement" -o "$OUT/i009-BASEBRANCH49-recheck.json"
python - "$OUT" <<'PY'
import json, sys, os, datetime
out = sys.argv[1]
pr = json.load(open(os.path.join(out, 'i009-pr49-recheck.json'), encoding='utf-8'))
br = json.load(open(os.path.join(out, 'i009-BASEBRANCH49-recheck.json'), encoding='utf-8'))
ck = json.load(open(os.path.join(out, 'i009-checks-49new-3.json'), encoding='utf-8'))
print("AGORA           ", datetime.datetime.now(datetime.timezone.utc).strftime('%FT%TZ'))
print("PR49 head       ", pr['head']['sha'][:9], "| updated_at", pr['updated_at'], "| merged", pr['merged'])
print("PR49 mergeable  ", pr.get('mergeable'), pr.get('mergeable_state'), "| draft", pr['draft'])
print("BRANCH49 tip    ", br['commit']['sha'][:9], "| deriva nova?", br['commit']['sha'][:9] != pr['head']['sha'][:9])
rows = ck.get('check_runs', [])
print("check-runs      ", len(rows))
for c in sorted(rows, key=lambda x: x['name']):
    st, cc = c['status'], c.get('conclusion')
    t = c.get('started_at'); rt = c.get('completed_at')
    dur = ''
    if t and rt:
        f = '%Y-%m-%dT%H:%M:%SZ'
        d = (datetime.datetime.strptime(rt, f) - datetime.datetime.strptime(t, f)).total_seconds() / 60
        dur = f"{d:.1f}min"
    print(f"  {c['name'][:44]:44s} {st:12s} {str(cc):10s} started={t} {dur}")
PY

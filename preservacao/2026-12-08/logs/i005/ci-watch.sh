#!/bin/sh
# Observa os check-runs do SHA mais recente da PR #48 ate todos concluirem.
SHA="$1"
SEEN=""
while true; do
  OUT=$(GITHUB_TOKEN="$GITHUB_TOKEN" python - "$SHA" <<'PY'
import json, os, sys, urllib.request
sha = sys.argv[1]
tok = os.environ.get('GITHUB_TOKEN', '')
url = ('https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing/commits/%s/check-runs?per_page=50' % sha)
req = urllib.request.Request(url, headers={'Accept': 'application/vnd.github+json',
                                          'Authorization': 'Bearer ' + tok})
try:
    d = json.load(urllib.request.urlopen(req))
except Exception as exc:
    print('API_ERROR %s' % exc)
    raise SystemExit(0)
pend = 0
for c in d.get('check_runs', []):
    st = c['status']
    co = c.get('conclusion')
    if st != 'completed':
        pend += 1
    print('%s|%s|%s' % (c['name'], st, co))
print('TOTAL %d PENDENTES %d' % (d.get('total_count', 0), pend))
PY
)
  NEW=$(printf '%s\n' "$OUT" | grep -v '^TOTAL' | grep '|completed|')
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    if ! printf '%s\n' "$SEEN" | grep -Fxq "$line"; then
      echo "CHECK $line"
      SEEN="${SEEN}${line}
"
    fi
  done <<EOF
$NEW
EOF
  PEND=$(printf '%s\n' "$OUT" | grep '^TOTAL' | awk '{for(i=1;i<=NF;i++) if($i=="PENDENTES") print $(i+1)}')
  TOT=$(printf '%s\n' "$OUT" | grep '^TOTAL' | awk '{for(i=1;i<=NF;i++) if($i=="TOTAL") print $(i+1)}')
  [ -z "$PEND" ] && PEND="-1"
  if [ "$TOT" != "" ] && [ "$TOT" -gt 0 ] && [ "$PEND" = "0" ]; then
    printf '%s\n' "$OUT" | grep '^TOTAL' | sed 's/^/CI /'
    echo "CI_CONCLUIDA sha=$SHA"
    break
  fi
  sleep 90
done

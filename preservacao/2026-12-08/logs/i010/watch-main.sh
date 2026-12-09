#!/usr/bin/env bash
# Monitor: espera os 2 check-runs de render real na main pos-merge (ffb397add) fecharem.
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
SHA=ffb397add251feca7b08769727aaa9851b11d4ce
while true; do
  TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
  JSON=$(curl -sS -H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' \
    "https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing/commits/$SHA/check-runs?per_page=100" 2>/dev/null)
  LINE=$(printf '%s' "$JSON" > /c/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mon-main.json; python - <<'PY' 2>/dev/null
import json
try:
    d = json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/mon-main.json', encoding='utf-8'))
except Exception:
    print('API_INVALIDA'); raise SystemExit
rows = d.get('check_runs', [])
pend = [c for c in rows if c['status'] != 'completed']
if not rows:
    print('SEM_CHECKS')
elif not pend:
    conc = {}
    for c in rows:
        conc[c.get('conclusion')] = conc.get(c.get('conclusion'), 0) + 1
    print('MAIN FECHOU', f"{len(rows)} check-runs", conc)
else:
    print(f'pendente {len(pend)}')
PY
)
  case "$LINE" in
    *"FECHOU"*|SEM_CHECKS*|API_INVALIDA*) echo "$(date -u +%FT%TZ) $LINE"; break;;
  esac
  sleep 180
done

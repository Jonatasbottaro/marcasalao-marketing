#!/usr/bin/env bash
# Monitor silencioso: só imprime quando os 6 check-runs do head fc98bb8 fecham.
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
SHA=fc98bb8fe8c2a508cc18c607b4bd101250936171
prev=""
while true; do
  TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
  JSON=$(curl -sS -H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' \
    "https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing/commits/$SHA/check-runs?per_page=100" 2>/dev/null)
  LINE=$(python - "$JSON" <<'PY' 2>/dev/null
import json,sys
try: d=json.loads(sys.argv[1])
except Exception: print("API_INVALIDA"); raise SystemExit
rows=d.get("check_runs",[])
pend=[c for c in rows if c["status"]!="completed"]
if not rows: print("SEM_CHECKS")
elif not pend:
    conc={}
    for c in rows: conc[c.get("conclusion")]=conc.get(c.get("conclusion"),0)+1
    print("FECHOU", f"{len(rows)} check-runs", conc)
else:
    print(f"ainda {len(pend)} pendente(s)")
PY
)
  case "$LINE" in
    FECHOU*|SEM_CHECKS*|API_INVALIDA*) echo "$(date -u +%FT%TZ) $LINE"; break;;
  esac
  sleep 180
done

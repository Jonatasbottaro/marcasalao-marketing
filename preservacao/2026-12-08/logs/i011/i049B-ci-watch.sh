#!/usr/bin/env bash
R=/c/Users/Usuario/Documents/GitHub/marcasalao-marketing
L="$R/.workspace/logs/i011"
RUN=47126444191
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill | grep '^password=' | cut -d= -f2)
for i in $(seq 1 80); do
  curl -s -H "Authorization: Bearer $TOK" -H "Accept: application/vnd.github+json" \
    "https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing/actions/runs/$RUN" \
    -o "$L/i049B-run-poll.json"
  ST=$(LW="$L" python -c "
import json,os
try:
    r=json.load(open(os.path.join(os.environ['LW'],'i049B-run-poll.json'),encoding='utf-8'))
    print('%s|%s' % (r.get('status'), r.get('conclusion')))
except Exception as e:
    print('parse_error|%s' % e)
")
  echo "poll=$i $(date -u +%FT%TZ) $ST" >> "$L/i049B-ci-watch.log"
  case "$ST" in
    completed*|action_required*|cancelled*|failed*|timed_out*|skipped*|startup_failure*)
      echo "CI49_DONE run=$RUN $ST"
      exit 0
      ;;
  esac
  sleep 60
done
echo "CI49_TIMEOUT run=$RUN last=$ST"

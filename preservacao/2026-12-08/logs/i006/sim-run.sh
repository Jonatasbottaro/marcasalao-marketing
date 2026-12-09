#!/bin/sh
# I-006-B2: testes aplicaveis sobre a arvore combinada (origin/main + #41 + #48).
SIM="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/i006-sim"
LOG="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i006"
cd "$SIM" || exit 1
echo "### HEAD_sim=$(git rev-parse --short HEAD) = origin/main@a89604c5b + #41 + resolucao #48"
echo "### inicio=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "--- run_tests --fast --json ---"
python tools/run_tests.py --fast --json > "$LOG/sim-fast.json" 2> "$LOG/sim-fast.err"
echo "exit_fast=$?"
python - "$LOG/sim-fast.json" <<'PY'
import json,sys
try:
    d=json.load(open(sys.argv[1],encoding='utf-8'))
except Exception as e:
    print('JSON_PARSE_FAIL',e); raise SystemExit(0)
print(f"fast: total={d['total']} passed={d['passed']} failed={d['failed']} errors={d['errors']} "
      f"skipped={d['skipped']} dur={d['durationSeconds']}s ok={d['ok']} guard_ok={d['archivesGuard'].get('ok')}")
for r in d['results']:
    print(f"  grupo={r['group']} total={r.get('total')} failed={r.get('failed')} errors={r.get('errors')} skipped={r.get('skipped')} ok={r.get('ok')}")
    for m in r.get('modules',[]):
        if not m.get('ok'):
            print('    MODULO_FALHO', m.get('name'), m.get('returncode'))
PY
for t in test_studio_queue_finalization test_queue_process_restart test_release_audit test_studio_queue; do
  echo "--- $t ---"
  python "tools/tests/$t.py" 2>&1 | grep -E "^(Ran |OK|FAILED)" | tail -3
done
echo "### git_status_apos=$(git status --short | wc -l) linhas"
echo "### fim=$(date -u +%Y-%m-%dT%H:%M:%SZ)"

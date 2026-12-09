#!/bin/sh
# I-006 pos-merge da #48: valida a main 823d751 com as suites aplicaveis da fila.
R="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W="$R/.workspace/worktrees/i006-post48"
LOG="$R/.workspace/logs/i006"
cd "$W" || exit 9

echo "### HEAD_main_pos48=$(git rev-parse HEAD)"
echo "### inicio=$(date -u +%Y-%m-%dT%H:%M:%SZ)"

cp -r "$R/platform/dist" "$W/platform/dist" 2>/dev/null
echo "### platform_dist=$( [ -f platform/dist/src/validate-project-cli.js ] && echo materializado || echo AUSENTE )"

echo "### partitions (so contagem, sem executar)"
python - <<'PY'
import sys; sys.path.insert(0,'tools')
import run_tests
p=run_tests.partition_modules('.')
for k in ('smoke','fast','render'):
    v=p.get(k) or []
    print('  %-7s %d' % (k,len(v)))
extra=set()
for k,v in p.items():
    if k not in ('smoke','fast','render'): extra.add(k)
print('  outras_chaves',sorted(extra))
allm=set()
for k in ('smoke','fast','render'): allm |= set(p.get(k) or [])
print('  uniao',len(allm))
PY

python tools/tests/test_run_tests.py 2>&1 | tail -3
echo "exit_run_tests=$?"

python tools/run_tests.py --fast --json > "$LOG/post48-fast.json" 2> "$LOG/post48-fast.err"
echo "exit_fast=$?"
python - "$LOG/post48-fast.json" <<'PY'
import json,sys
r=json.load(open(sys.argv[1],encoding='utf-8'))
print('fast: total=%s passed=%s failed=%s errors=%s skipped=%s dur=%.3fs ok=%s guard_ok=%s'%(
 r['total'],r['passed'],r['failed'],r['errors'],r['skipped'],r['durationSeconds'],r['ok'],
 r['archivesGuard'].get('ok')))
PY

for t in test_studio_queue_finalization test_queue_process_restart test_studio_queue test_release_audit test_video_studio; do
  echo "--- $t ---"
  start=$(date -u +%s)
  python "tools/tests/$t.py" 2>&1 | tail -3
  echo "  duracao=$(( $(date -u +%s) - start ))s"
done

echo "### git_status_apos=$(git status --short | wc -l) linhas"
echo "### fim=$(date -u +%Y-%m-%dT%H:%M:%SZ)"

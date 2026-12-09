#!/bin/sh
# Validacao da arvore reconciliada (merge 0899ac7) — faixa fast + suites de fila.
R="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W="$R/.workspace/worktrees/i006-rec41"
L="$R/.workspace/logs/i006"
LOG="$L/rec41-tests.log"
: > "$LOG"
cd "$W" || exit 1
echo "### HEAD_rec41=$(git rev-parse HEAD)" >> "$LOG"
echo "### inicio=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
if [ ! -d platform/dist ]; then
  cp -r "$R/platform/dist" platform/dist 2>/dev/null && echo "### platform_dist=materializado" >> "$LOG" || echo "### platform_dist=AUSENTE" >> "$LOG"
fi
echo "### particoes (so contagem)" >> "$LOG"
python - >> "$LOG" 2>&1 <<'PY'
import sys
sys.path.insert(0, 'tools')
import run_tests
p = run_tests.partition_modules('.')
for k in ('smoke', 'fast', 'render', 'unclassified', 'absent'):
    print('  %-13s%d' % (k, len(p.get(k, []))))
print('  uniao', len(set(p.get('smoke', []) + p.get('fast', []) + p.get('render', []))))
PY
echo "### test_run_tests (contrato de faixas)" >> "$LOG"
python tools/tests/test_run_tests.py >> "$LOG" 2>&1
echo "exit_run_tests=$?" >> "$LOG"
echo "### faixa fast" >> "$LOG"
python tools/run_tests.py --fast --json > "$L/rec41-fast.json" 2> "$L/rec41-fast.err"
echo "exit_fast=$?" >> "$LOG"
python - >> "$LOG" 2>&1 <<'PY'
import json
d = json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i006/rec41-fast.json', encoding='utf-8'))
print('fast: total=%s passed=%s failed=%s errors=%s skipped=%s dur=%ss ok=%s guard_ok=%s' % (
    d.get('total'), d.get('passed'), d.get('failed'), d.get('errors'), d.get('skipped'),
    d.get('durationSeconds'), d.get('ok'), (d.get('archivesGuard') or {}).get('ok')))
PY
for t in test_studio_queue_finalization test_queue_process_restart test_studio_queue test_studio_templates test_release_audit test_video_studio; do
  echo "--- $t ---" >> "$LOG"
  s=$(date +%s)
  python "tools/tests/$t.py" >> "$LOG" 2>&1
  echo "exit_$t=$? duracao=$(( $(date +%s) - s ))s" >> "$LOG"
done
echo "### fim=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"

#!/bin/bash
# I-011 fechamento: suites de fila (I-22) na arvore simulada 7eb98aed0
R=/c/Users/Usuario/Documents/GitHub/marcasalao-marketing
W=$R/.workspace/worktrees/i011-s47
L=$R/.workspace/logs/i011
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
cd "$W" || exit 9
echo "### inicio $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "HEAD=$(git rev-parse HEAD)"
echo "TREE=$(git rev-parse HEAD^{tree})"
for m in test_studio_queue_finalization test_queue_process_restart test_studio_queue; do
  echo "=== $m ==="
  t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" -v >"$L/i011F-queue-$m.log" 2>&1
  rc=$?
  t1=$(date +%s)
  echo "rc=$rc dur=$((t1-t0))s"
  tail -4 "$L/i011F-queue-$m.log"
done
echo "### fim $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "sujo_na_worktree=$(git status --short | wc -l)"

#!/bin/bash
# I-011 Etapa B: validacao critica na nova main (commit de merge 405772941)
R=/c/Users/Usuario/Documents/GitHub/marcasalao-marketing
L="$R/.workspace/logs/i011"
W="$R/.workspace/worktrees/i011-s47"
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
cd "$W" || exit 9

MERGE=40577294164ce15367227170c9726ab6902eea93
HEAD=$(git rev-parse HEAD)
echo "### inicio $(date -u +%Y-%m-%dT%H:%M:%SZ)  HEAD=$HEAD"
[ "$HEAD" = "$MERGE" ] || { echo "ABORT: worktree nao esta no commit de merge"; exit 8; }

run_py() {
  m="$1"; tag="$2"
  t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" > "$L/i011B-$tag-$m.log" 2>&1
  rc=$?
  echo "$m rc=$rc dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "$L/i011B-$tag-$m.log" | tr '\n' ' ')"
}

echo "--- [1] seguranca do adaptador + allowlist (G7) ---"
t0=$(date +%s)
node --test renderers/hyperframes/tests/security.test.mjs > "$L/i011B-security.log" 2>&1
echo "security rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^# (tests|pass|fail)' "$L/i011B-security.log" | tr '\n' ' ')"

echo "--- [2] banda --fast (contratos HyperFrames, tenants, doctor) ---"
t0=$(date +%s)
python tools/run_tests.py --fast --json > "$L/i011B-fast.json" 2>&1
echo "fast rc=$? dur=$(( $(date +%s)-t0 ))s"

echo "--- [3] regressoes I-22 (fila) ---"
for m in test_studio_queue_finalization test_queue_process_restart test_studio_queue; do run_py "$m" queue; done

echo "--- [4] contratos da #46 ---"
for m in test_produce_video test_render_local; do run_py "$m" contracts; done

echo "--- [5] Video Studio ---"
for m in test_video_studio test_campaign_studio_e2e; do run_py "$m" studio; done

echo "### fim $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "sujo_na_worktree=$(git status --short | wc -l)"
echo "python_vivos=$(tasklist 2>/dev/null | grep -ci python.exe)"
echo "ffmpeg_vivos=$(tasklist 2>/dev/null | grep -ci ffmpeg.exe)"

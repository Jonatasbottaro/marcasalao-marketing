#!/bin/bash
# I-049B banda critica no commit de merge REAL da PR #49 (402670164d54).
# Mesmas 9 fases da banda da #47, para paridade de contrato.
R=/c/Users/Usuario/Documents/GitHub/marcasalao-marketing
L="$R/.workspace/logs/i011"
WT="$R/.workspace/worktrees/i011-s47"
MERGE=402670164d54a7fdf81e485aa26862ce9080d04f
export PATH="$R/.workspace/tools/ffmpeg:$PATH"; export PYTHONUTF8=1
cd "$WT" || exit 9
HEADN=$(git rev-parse HEAD)
[ "$HEADN" = "$MERGE" ] || { echo "ABORT: worktree nao esta no commit de merge ($HEADN)"; exit 8; }
SUJO=$(git status --porcelain | wc -l)
[ "$SUJO" = "0" ] || { echo "ABORT: worktree suja ($SUJO arquivos)"; exit 8; }
echo "### inicio $(date -u +%Y-%m-%dT%H:%M:%SZ)  HEAD=$HEADN  sujo=$SUJO"

echo "--- [1] seguranca do adaptador + allowlist (G7) ---"
t0=$(date +%s)
node --test renderers/hyperframes/tests/security.test.mjs >"$L/i049B-security.log" 2>&1
echo "security rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E 'tests |pass |fail ' "$L/i049B-security.log" | tr '\n' ' ')"

echo "--- [2] banda --fast (contratos HyperFrames, tenants, allowlist) ---"
t0=$(date +%s)
python tools/run_tests.py --fast --json >"$L/i049B-fast.json" 2>&1
echo "fast rc=$? dur=$(( $(date +%s)-t0 ))s"
python -c "
import json
d=json.load(open(r'C:\Users\Usuario\Documents\GitHub\marcasalao-marketing\.workspace\logs\i011\i049B-fast.json',encoding='utf-8'))
print('   fast:',d['total'],'total,',d['passed'],'ok,',d['failed'],'fail,',d['errors'],'err,',d['skipped'],'skip |',len(d['modules']),'modulos | archives_ok=',d['archivesGuard']['ok'])
" 2>&1

echo "--- [3] regressoes I-22 (fila) ---"
for m in test_studio_queue_finalization test_queue_process_restart test_studio_queue; do
  t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" >"$L/i049B-$m.log" 2>&1
  echo "$m rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "$L/i049B-$m.log" | tr '\n' ' ')"
done

echo "--- [4] contratos da #46 ---"
for m in test_produce_video test_render_local; do
  t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" >"$L/i049B-$m.log" 2>&1
  echo "$m rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "$L/i049B-$m.log" | tr '\n' ' ')"
done

echo "--- [5] Video Studio ---"
for m in test_video_studio test_campaign_studio_e2e; do
  t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" >"$L/i049B-$m.log" 2>&1
  echo "$m rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "$L/i049B-$m.log" | tr '\n' ' ')"
done

echo "--- [6] composicao nativa HF v1.1 (novo nesta main) ---"
for m in test_studio_media test_studio_preflight; do
  t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" >"$L/i049B-$m.log" 2>&1
  echo "$m rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "$L/i049B-$m.log" | tr '\n' ' ')"
done

echo "### fim $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "sujo_na_worktree=$(git status --porcelain | wc -l)"
echo "python_vivos=$(tasklist //FI "IMAGENAME eq python.exe" 2>/dev/null | grep -c python.exe)"
echo "ffmpeg_vivos=$(tasklist //FI "IMAGENAME eq ffmpeg.exe" 2>/dev/null | grep -c ffmpeg.exe)"
echo "HEAD_final=$(git rev-parse HEAD)"

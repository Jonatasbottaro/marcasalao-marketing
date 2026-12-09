#!/bin/bash
R=/c/Users/Usuario/Documents/GitHub/marcasalao-marketing
export PATH="$R/.workspace/tools/ffmpeg:$PATH"; export PYTHONUTF8=1
cd "$R/.workspace/worktrees/i011-s47" || exit 9
echo "### inicio $(date -u +%Y-%m-%dT%H:%M:%SZ)  HEAD=$(git rev-parse HEAD)"
for m in test_produce_video test_render_local; do
  t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" >"C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i011/i011F-$m.log" 2>&1
  echo "$m rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i011/i011F-$m.log" | tr '\n' ' ')"
done
echo "### fim $(date -u +%Y-%m-%dT%H:%M:%SZ)"

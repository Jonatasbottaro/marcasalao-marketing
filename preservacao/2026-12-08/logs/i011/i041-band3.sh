#!/usr/bin/env bash
# Banda 3 de prontidao da #41: blocos que faltam para paridade com a banda de aceite da #49
# (seguranca/allowlist, trio I-22, contratos da #46) na arvore integrada main+41 com platform/dist.
R=/c/Users/Usuario/Documents/GitHub/marcasalao-marketing
W="$R/.workspace/worktrees/i041-tree"
L="$R/.workspace/logs/i011"
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
cd "$W" || exit 9

echo "### inicio $(date -u +%Y-%m-%dT%H:%M:%SZ)  HEAD=$(git rev-parse HEAD)"
echo "MERGE_HEAD=$(git rev-parse -q --verify MERGE_HEAD || echo ausencia)"
echo "cli_platform=$(test -f platform/dist/src/validate-project-cli.js && echo presente || echo ausente)"
echo "sujos_antes=$(git status --porcelain | wc -l)"

run() {
  local m="$1"
  local t0; t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" >"$L/i041b3-$m.log" 2>&1
  echo "$m rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "$L/i041b3-$m.log" | tr '\n' ' ')"
}

echo "--- [1] seguranca do adaptador + allowlist (G7) ---"
t0=$(date +%s)
node --test renderers/hyperframes/tests/security.test.mjs >"$L/i041b3-security.log" 2>&1
echo "security rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E 'tests |pass |fail ' "$L/i041b3-security.log" | tr '\n' ' ')"

echo "--- [2] regressoes I-22 (fila) ---"
run test_studio_queue_finalization
run test_queue_process_restart
run test_studio_queue

echo "--- [3] contratos da #46 ---"
run test_produce_video
run test_render_local

echo "### fim $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "sujos_depois=$(git status --porcelain | wc -l)"
echo "python_vivos=$(tasklist //FI "IMAGENAME eq python.exe" 2>/dev/null | grep -c python.exe)"
echo "ffmpeg_vivos=$(tasklist //FI "IMAGENAME eq ffmpeg.exe" 2>/dev/null | grep -c ffmpeg.exe)"
echo "HEAD_final=$(git rev-parse HEAD)"
echo "MERGE_HEAD_final=$(git rev-parse -q --verify MERGE_HEAD || echo ausencia)"

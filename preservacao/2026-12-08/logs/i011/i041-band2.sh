#!/usr/bin/env bash
# Re-execucao da banda de prontidao da PR #41 na arvore integrada, agora com platform/dist presente.
# Controla a hipotese: as falhas da banda 1 sao do ambiente da worktree nova, nao do conteudo da #41.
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
  python -m unittest discover -s tools/tests -p "$m.py" >"$L/i041b2-$m.log" 2>&1
  echo "$m rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "$L/i041b2-$m.log" | tr '\n' ' ')"
}

echo "--- [1] banda --fast na arvore integrada (com dist) ---"
t0=$(date +%s)
python tools/run_tests.py --fast --json >"$L/i041b2-fast.log" 2>&1
echo "fast rc=$? dur=$(( $(date +%s)-t0 ))s"
LW="$L" python -c "
import os,json
d=json.load(open(os.path.join(os.environ['LW'],'i041b2-fast.log'),encoding='utf-8'))
print('fast total=%s passed=%s failed=%s errors=%s skipped=%s modulos=%s' % (
  d['total'],d['passed'],d['failed'],d['errors'],d['skipped'],len(d['modules'])))
print('falhas=',d['results'][0].get('failureNames'))
" 2>&1 | tail -4

echo "--- [2] suites que falharam na banda 1 ---"
run test_studio_connections
run test_studio_templates
run test_video_studio
run test_studio_media
run test_studio_preflight
run test_campaign_studio_e2e

echo "### fim $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "sujos_depois=$(git status --porcelain | wc -l)"
echo "python_vivos=$(tasklist //FI "IMAGENAME eq python.exe" 2>/dev/null | grep -c python.exe)"
echo "ffmpeg_vivos=$(tasklist //FI "IMAGENAME eq ffmpeg.exe" 2>/dev/null | grep -c ffmpeg.exe)"
echo "HEAD_final=$(git rev-parse HEAD)"
echo "MERGE_HEAD_final=$(git rev-parse -q --verify MERGE_HEAD || echo ausencia)"

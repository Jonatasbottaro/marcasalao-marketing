#!/usr/bin/env bash
# Banda de prontidao da PR #41 na arvore integrada main(402670164) + #41(108a1146d)
# Worktree isolada, merge --no-commit resolvido com --ours nos 4 docs (validacao de codigo).
R=/c/Users/Usuario/Documents/GitHub/marcasalao-marketing
W="$R/.workspace/worktrees/i041-tree"
L="$R/.workspace/logs/i011"
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
cd "$W" || exit 9

echo "### inicio $(date -u +%Y-%m-%dT%H:%M:%SZ)  HEAD=$(git rev-parse HEAD)"
echo "merge_em_andamento=$(test -f .git-MERGE_HEAD-marker; ls .git 2>/dev/null | head -0) MERGE_HEAD=$(git rev-parse -q --verify MERGE_HEAD || echo ausencia)"
echo "sujos_antes=$(git status --porcelain | wc -l)"

run() {
  local m="$1"
  local t0; t0=$(date +%s)
  python -m unittest discover -s tools/tests -p "$m.py" >"$L/i041-$m.log" 2>&1
  echo "$m rc=$? dur=$(( $(date +%s)-t0 ))s :: $(grep -E '^(Ran |OK|FAILED)' "$L/i041-$m.log" | tr '\n' ' ')"
}

echo "--- [1] banda --fast na arvore integrada ---"
t0=$(date +%s)
python tools/run_tests.py --fast --json >"$L/i041-fast.log" 2>&1
echo "fast rc=$? dur=$(( $(date +%s)-t0 ))s"
tail -3 "$L/i041-fast.log"

echo "--- [2] suites tocadas pela #41 ---"
run test_ci_workflows
run test_run_tests
run test_release_audit
run test_studio_templates
run test_tenant_contracts

echo "--- [3] superficie de render/estudio ---"
run test_video_studio
run test_studio_media
run test_studio_preflight
run test_campaign_studio_e2e

echo "--- [4] contrato de contagem na arvore integrada ---"
python - <<'PY'
import re
t = open('tools/run_tests.py', encoding='utf-8').read()
def tup(n):
    m = re.search(n + r'\s*=\s*\((.*?)\)', t, re.S)
    return re.findall(r'"([^"]+)"', m.group(1)) if m else []
f, r, h = tup('FAST_MODULES'), tup('RENDER_MODULES'), tup('HEAVY_CONTRACT_MODULES')
print('fast=%d smoke=%d render=%d heavy=%d ci_workflows_em_fast=%s' % (
    len(f), len([m for m in f if m not in h]), len(r), len(h), 'test_ci_workflows' in f))
PY

echo "### fim $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "sujos_depois=$(git status --porcelain | wc -l)"
echo "python_vivos=$(tasklist //FI "IMAGENAME eq python.exe" 2>/dev/null | grep -c python.exe)"
echo "ffmpeg_vivos=$(tasklist //FI "IMAGENAME eq ffmpeg.exe" 2>/dev/null | grep -c ffmpeg.exe)"
echo "HEAD_final=$(git rev-parse HEAD)"

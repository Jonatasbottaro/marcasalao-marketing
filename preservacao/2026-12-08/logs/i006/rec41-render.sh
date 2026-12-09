#!/bin/sh
# Banda de render REAL na arvore reconciliada (merge 0899ac7).
# FFmpeg/FFprobe portaveis dentro de <RAIZ>/.workspace/tools/ffmpeg (exigido pela regra de raiz).
R="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W="$R/.workspace/worktrees/i006-rec41"
L="$R/.workspace/logs/i006"
LOG="$L/rec41-render.log"
: > "$LOG"
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
export REQUIRE_RENDER=1
cd "$W" || exit 9
{
  echo "### HEAD_rec41=$(git rev-parse HEAD)"
  echo "### inicio=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "### ambiente"
  echo "  python: $(python --version 2>&1)"
  echo "  node:   $(node --version 2>&1)"
  echo "  ffmpeg: $(ffmpeg -version 2>&1 | head -1)"
  echo "  ffprobe: $(ffprobe -version 2>&1 | head -1)"
  echo "  git:    $(git --version)"
  echo "  REQUIRE_RENDER=$REQUIRE_RENDER"
  echo "### banda --render (json em rec41-render.json)"
} >> "$LOG" 2>&1
s=$(date +%s)
python tools/run_tests.py --render --json > "$L/rec41-render.json" 2> "$L/rec41-render.err"
rc=$?
echo "exit_render=$rc duracao=$(( $(date +%s) - s ))s" >> "$LOG" 2>&1
python - >> "$LOG" 2>&1 <<'PY'
import json
try:
    d = json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i006/rec41-render.json', encoding='utf-8'))
except Exception as exc:
    print('leitura-json-falhou', exc); raise SystemExit
print('render: total=%s passed=%s failed=%s errors=%s skipped=%s dur=%ss ok=%s guard_ok=%s' % (
    d.get('total'), d.get('passed'), d.get('failed'), d.get('errors'), d.get('skipped'),
    d.get('durationSeconds'), d.get('ok'), (d.get('archivesGuard') or {}).get('ok')))
for r in (d.get('results') or []):
    print('  grupo=%s total=%s failed=%s errors=%s skipped=%s dur=%ss ok=%s modulos=%s' % (
        r.get('group'), r.get('total'), r.get('failed'), r.get('errors'),
        r.get('skipped'), r.get('durationSeconds'), r.get('ok'), r.get('totalModules')))
    for name in (r.get('failureNames') or []):
        print('    FALHA:', name)
PY
echo "### fim=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"

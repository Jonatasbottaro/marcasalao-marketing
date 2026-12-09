#!/bin/sh
# Etapa 2 da arvore reconciliada 0899ac7: renders reais.
# 1) medicao suíte por suíte (rec41_render_suites.py, mesma rotina de _run_group)
# 2) banda oficial `run_tests.py --render --json` (artefato canonico do contrato)
# PATH em forma POSIX: o MSYS nao resolve executaveis declarados como "C:/...",
# foi isso que tornou a tentativa anterior (23:45:42Z) invalida.
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W="$R/.workspace/worktrees/i006-rec41"
L="$R/.workspace/logs/i006"
LOG="$L/rec41-render2.log"
: > "$LOG"
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
export REQUIRE_RENDER=1
cd "$W" || exit 9
{
  echo "### HEAD_rec41=$(git rev-parse HEAD)"
  echo "### inicio=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "### ambiente"
  echo "  python:  $(python --version 2>&1)"
  echo "  node:    $(node --version 2>&1)"
  echo "  ffmpeg:  $(command -v ffmpeg)"
  echo "  ffprobe: $(command -v ffprobe)"
  echo "  versao:  $(ffmpeg -version 2>&1 | head -1)"
  echo "  git:     $(git --version)"
  echo "  REQUIRE_RENDER=$REQUIRE_RENDER"
} >> "$LOG" 2>&1
if ! command -v ffmpeg >/dev/null 2>&1 || ! command -v ffprobe >/dev/null 2>&1; then
  echo "### abortivo=ffmpeg/ffprobe ausentes no PATH, banda nao executada" >> "$LOG"
  exit 8
fi
echo "### etapa1 = medicao por suíte" >> "$LOG"
s1=$(date +%s)
python "$L/rec41_render_suites.py" >> "$LOG" 2>&1
rc1=$?
echo "exit_etapa1=$rc1 duracao=$(( $(date +%s) - s1 ))s" >> "$LOG" 2>&1
echo "### etapa2 = banda oficial --render --json" >> "$LOG"
s2=$(date +%s)
python tools/run_tests.py --render --json > "$L/rec41-render.json" 2> "$L/rec41-render.err"
rc2=$?
echo "exit_etapa2=$rc2 duracao=$(( $(date +%s) - s2 ))s" >> "$LOG" 2>&1
python - >> "$LOG" 2>&1 <<'PY'
import json
try:
    d = json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i006/rec41-render.json', encoding='utf-8'))
except Exception as exc:
    print('leitura-json-falhou', exc)
    raise SystemExit
print('banda_oficial: total=%s passed=%s failed=%s errors=%s skipped=%s dur=%ss ok=%s guard_ok=%s' % (
    d.get('total'), d.get('passed'), d.get('failed'), d.get('errors'), d.get('skipped'),
    d.get('durationSeconds'), d.get('ok'), (d.get('archivesGuard') or {}).get('ok')))
for r in (d.get('results') or []):
    print('  grupo=%s modulos=%s total=%s failed=%s errors=%s skipped=%s dur=%ss ok=%s' % (
        r.get('group'), r.get('totalModules'), r.get('total'), r.get('failed'),
        r.get('errors'), r.get('skipped'), r.get('durationSeconds'), r.get('ok')))
    for name in (r.get('failureNames') or []):
        print('    FALHA:', name)
PY
echo "### fim=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"

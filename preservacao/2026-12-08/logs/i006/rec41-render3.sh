#!/bin/sh
# Retomada da banda --render na arvore 0899ac7.
#   sh rec41-render3.sh suites   -> 12 suites restantes, medida por suite
#   sh rec41-render3.sh banda    -> banda oficial --render --json (processo unico)
#   sh rec41-render3.sh all      -> as duas, na ordem (pode exceder o limite de 2h)
# PATH em forma POSIX: o MSYS nao resolve executaveis declarados como "C:/...".
# Blindagem extra: o ArchivesGuard da worktree fotografou 0 arquivos (a worktree nao
# tem .workspace/archives), entao os masters reais do checkout principal sao
# fotografados antes e depois de cada etapa e conferidos por diff.
STAGE="${1:-all}"
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W="$R/.workspace/worktrees/i006-rec41"
L="$R/.workspace/logs/i006"
LOG="$L/rec41-render3.log"
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
export REQUIRE_RENDER=1
cd "$W" || exit 9

[ -f "$LOG" ] || : > "$LOG"

archive_shots () {
  ( cd "$R" && python -c "
import hashlib, json, os, sys
base='.workspace/archives'
out={}
for dp,_,fs in os.walk(base):
    for f in fs:
        if f.endswith(('.mp4','.png','.jpg','.zip')):
            p=os.path.join(dp,f)
            h=hashlib.sha256()
            with open(p,'rb') as fh:
                for b in iter(lambda: fh.read(1<<20), b''):
                    h.update(b)
            out[p.replace(chr(92),'/')]=h.hexdigest()
json.dump(out, open(sys.argv[1],'w',encoding='utf-8'), indent=1, sort_keys=True)
print('masters_fotografados=%s' % len(out))
" "$1" )
}

compare_masters () {
python - "$L" "$1" "$2" <<'PY'
import json, sys
L, before, after = sys.argv[1:4]
a = json.load(open(L + '/' + before + '.json', encoding='utf-8'))
b = json.load(open(L + '/' + after + '.json', encoding='utf-8'))
diff = [k for k in set(a) | set(b) if a.get(k) != b.get(k)]
print('masters_divergentes=%s (%s vs %s)' % (len(diff), before, after))
for k in diff:
    print('  ', k, (a.get(k) or 'AUSENTE')[:16], '->', (b.get(k) or 'CRIADO')[:16])
PY
}

{
  echo ""
  echo "############ $STAGE inicio=$(date -u +%Y-%m-%dT%H:%M:%SZ) HEAD=$(git rev-parse HEAD)"
  echo "  ffmpeg:  $(command -v ffmpeg || echo AUSENTE)"
  echo "  ffprobe: $(command -v ffprobe || echo AUSENTE)"
  echo "  python:  $(python --version 2>&1)  node: $(node --version 2>&1)"
  echo "  REQUIRE_RENDER=$REQUIRE_RENDER"
} >> "$LOG" 2>&1

if ! command -v ffmpeg >/dev/null 2>&1 || ! command -v ffprobe >/dev/null 2>&1; then
  echo "### abortivo: FFmpeg/FFprobe ausentes do PATH - banda NAO executada" >> "$LOG" 2>&1
  exit 8
fi

if [ "$STAGE" = "suites" ] || [ "$STAGE" = "all" ]; then
  archive_shots "$L/rec41-masters-before.json" >> "$LOG" 2>&1
  {
    echo "### etapa1-resumida = suites faltantes (parse de rec41-render2.log)"
    python "$L/rec41_render_suites_resume.py"
    echo "rc_resumo=$?"
  } >> "$LOG" 2>&1
  archive_shots "$L/rec41-masters-after.json" >> "$LOG" 2>&1
  compare_masters rec41-masters-before rec41-masters-after >> "$LOG" 2>&1
fi

if [ "$STAGE" = "banda" ] || [ "$STAGE" = "all" ]; then
  archive_shots "$L/rec41-masters-before-banda.json" >> "$LOG" 2>&1
  {
    echo "### etapa2 = banda oficial --render --json (processo unico)"
  } >> "$LOG" 2>&1
  s=$(date +%s)
  python tools/run_tests.py --render --json > "$L/rec41-render.json" 2> "$L/rec41-render.err"
  rc=$?
  echo "exit_render=$rc duracao=$(( $(date +%s) - s ))s" >> "$LOG" 2>&1
  python - >> "$LOG" 2>&1 <<'PY'
import json
d = json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i006/rec41-render.json', encoding='utf-8'))
print('render_oficial: total=%s passed=%s failed=%s errors=%s skipped=%s dur=%ss ok=%s guard_ok=%s' % (
    d.get('total'), d.get('passed'), d.get('failed'), d.get('errors'), d.get('skipped'),
    d.get('durationSeconds'), d.get('ok'), (d.get('archivesGuard') or {}).get('ok')))
print('guard_arquivos_antes=%s' % (d.get('archivesGuard') or {}).get('filesBefore'))
for r in (d.get('results') or []):
    print('  grupo=%s total=%s failed=%s errors=%s skipped=%s dur=%ss ok=%s modulos=%s' % (
        r.get('group'), r.get('total'), r.get('failed'), r.get('errors'),
        r.get('skipped'), r.get('durationSeconds'), r.get('ok'), r.get('totalModules')))
    for name in (r.get('failureNames') or []):
        print('    FALHA:', name)
PY
  archive_shots "$L/rec41-masters-after-banda.json" >> "$LOG" 2>&1
  compare_masters rec41-masters-before-banda rec41-masters-after-banda >> "$LOG" 2>&1
fi

echo "############ $STAGE fim=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG" 2>&1

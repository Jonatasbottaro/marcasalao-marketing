#!/usr/bin/env bash
# Prova da Etapa X: recipe de restauração executado de fato na base limpa.
set -u
R="/c/<HOME>/Documents/GitHub/marcasalao-marketing"
C="$R/.workspace/clones/recuperacao-w"
FF="$R/.workspace/tools/ffmpeg"
O="$R/.workspace/tmp/mktbackup/prova-x"
mkdir -p "$O"
{
  echo "inicio_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "estacao=Windows 10.0.26200 x64 | python=C:/Python315 (3.15.2) | node=v26.13.1 | npm=$(npm -v)"
  echo "clone_head=$(cd "$C" && git rev-parse HEAD)"
  cd "$C/platform" || exit 70
  echo "--- passo 1: npm ci (platform) ---"
  t0=$(date +%s); npm ci --no-audit --no-fund > "$O/npm-ci-platform.log" 2>&1; rc1=$?; t1=$(date +%s)
  echo "npm_ci_platform exit=$rc1 dur=$((t1-t0))s"
  t0=$(date +%s); npm run build > "$O/build-platform.log" 2>&1; rc2=$?; t1=$(date +%s)
  echo "build_platform exit=$rc2 dur=$((t1-t0))s"
  echo "dist_existe=$( [ -d "$C/platform/dist/src" ] && echo sim || echo nao )"
  echo "--- passo 2: frontend ---"
  cd "$C/tools/studio/frontend" || exit 70
  t0=$(date +%s); npm ci --no-audit --no-fund > "$O/npm-ci-frontend.log" 2>&1; rc3=$?; t1=$(date +%s)
  echo "npm_ci_frontend exit=$rc3 dur=$((t1-t0))s"
  t0=$(date +%s); npm run build > "$O/build-frontend.log" 2>&1; rc4=$?; t1=$(date +%s)
  echo "build_frontend exit=$rc4 dur=$((t1-t0))s"
  echo "frontend_dist=$(ls "$C/tools/studio/frontend/dist" 2>/dev/null | head -4 | tr '\n' ' ')"
  echo "--- passo 3: verificadores ---"
  cd "$C" || exit 70
  PATH="$FF:$PATH" python tools/video_studio.py --check --json > "$O/check-final.json" 2> "$O/check-final.err"
  echo "video_studio_check exit=$?"
  PATH="$FF:$PATH" python tools/run_tests.py --smoke --json > "$O/smoke-final.json" 2> "$O/smoke-final.err"
  echo "smoke_final exit=$?"
  echo "fim_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
} > "$O/relatorio.txt" 2>&1
cat "$O/relatorio.txt"
echo "== resumo smoke =="
python -c "
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
print('total',d['total'],'passed',d['passed'],'failed',d['failed'],'errors',d['errors'],'skipped',d['skipped'],'ok',d['ok'],'dur',d['durationSeconds'])
for r in d['results']: print(' grupo',r['group'],'rc',r['returncode'],'err',r['errors'],'fail',r['failed'],r.get('failureNames'))
" "$O/smoke-final.json" 2>&1 | head -8
echo "== resumo check =="
python -c "
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
print('ready',d['ready'],'|',d['summary'])
for it in d['items']: print(('OK  ' if it['ok'] else 'FALH'),it['id'],'|',(it.get('detail') or '')[:90])
" "$O/check-final.json" 2>&1 | head -10

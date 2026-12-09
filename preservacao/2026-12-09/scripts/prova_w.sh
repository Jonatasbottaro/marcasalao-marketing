#!/usr/bin/env bash
# Etapa W/M: smoke real na base limpa, com metadados de ambiente.
set -u
R="/c/<HOME>/Documents/GitHub/marcasalao-marketing"
C="$R/.workspace/clones/recuperacao-w"
M="$R/.workspace/tmp/mktbackup"
OUT="$M/prova-w"
mkdir -p "$OUT"
{
  echo "inicio_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "cmd=python tools/run_tests.py --smoke --json"
  echo "cwd=$C"
  echo "python_path=$(command -v python)"
  echo "python_v=$(python -V 2>&1)"
  cd "$C" || exit 70
  echo "head_clonado=$(git rev-parse HEAD)"
  echo "head_origin_main=$(git rev-parse origin/main)"
  echo "branch=$(git rev-parse --abbrev-ref HEAD)"
  echo "arquivo_sucio_em_tools_video_studio=$(cd "$C" && git status --short -- tools/video_studio.py | wc -l)"
} > "$OUT/metadata.txt" 2>&1
cat "$OUT/metadata.txt"
cd "$C" || exit 70
t0=$(date +%s)
python tools/run_tests.py --smoke --json > "$OUT/smoke.json" 2> "$OUT/smoke.err"
rc=$?
t1=$(date +%s)
echo "exit_code=$rc" >> "$OUT/metadata.txt"
echo "duracao_segundos=$((t1 - t0))" >> "$OUT/metadata.txt"
echo "fim_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$OUT/metadata.txt"
echo "bytes_json=$(stat -c%s "$OUT/smoke.json")" >> "$OUT/metadata.txt"
echo "bytes_err=$(stat -c%s "$OUT/smoke.err")" >> "$OUT/metadata.txt"
echo "== metadata final =="
cat "$OUT/metadata.txt"
echo "== head do json =="
head -c 900 "$OUT/smoke.json"

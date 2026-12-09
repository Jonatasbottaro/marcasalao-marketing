#!/usr/bin/env bash
# I-009 §2/§3 — faixa de confirmação na árvore combinada do head NOVO da #49 (C4, tree 80eb5893).
# A deriva da #49 é só documentação, então isto é confirmação de integridade, não nova evidência.
set -uo pipefail
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W="$R/.workspace/worktrees/i009-tree"
L="$R/.workspace/logs/i009"
SRC="$R/.workspace/worktrees/i008-stack"
COMMIT="${COMMIT:-84256f1f095ae5f15b90b57d44c4250580e88108}"
LOG="$L/i009-run.log"
mkdir -p "$L"

export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
export REQUIRE_RENDER=1

{
  echo "################ I-009 confirmação da árvore combinada no head novo"
  echo "UTC inicio: $(date -u +%FT%TZ)"
  if [ ! -d "$W" ]; then
    echo "-- criando worktree $W em $COMMIT"
    git -C "$R" worktree add --detach "$W" "$COMMIT" 2>&1 | tail -3
  else
    echo "-- worktree já existe, atualizando para $COMMIT"
    git -C "$W" checkout --detach "$COMMIT" 2>&1 | tail -3
  fi
  echo "head: $(git -C "$W" rev-parse HEAD)  tree: $(git -C "$W" rev-parse 'HEAD^{tree}')"
  echo "sujo: $(git -C "$W" status --porcelain --untracked-files=all | wc -l) entradas"

  # platform/dist é gitignored: precisa ser provisionado (lição da tentativa 1 da I-008)
  if [ ! -d "$W/platform/dist" ]; then
    echo "-- provisionando platform/dist a partir de i008-stack"
    mkdir -p "$W/platform"
    cp -r "$SRC/platform/dist" "$W/platform/dist"
  fi
  echo "platform/dist: $(find "$W/platform/dist" -type f | wc -l) arquivos"
  echo "python: $(python --version 2>&1)  node: $(node --version 2>&1)"
  echo "ffmpeg: $(command -v ffmpeg || echo AUSENTE)"
  echo "ffprobe: $(command -v ffprobe || echo AUSENTE)"
} | tee -a "$LOG"

if ! command -v ffmpeg >/dev/null || ! command -v ffprobe >/dev/null; then
  echo "PREFLIGHT FALHOU: ffmpeg/ffprobe ausentes." | tee -a "$LOG"; exit 8
fi

echo "### etapa-fast (run_tests.py --fast --json)" | tee -a "$LOG"
( cd "$W" && python tools/run_tests.py --fast --json > "$L/i009-fast.json" 2> "$L/i009-fast.err" )
echo "  exit_fast=$?" | tee -a "$LOG"
python - "$L/i009-fast.json" <<'PY' | tee -a "$LOG"
import json, sys
try:
    d = json.load(open(sys.argv[1], encoding="utf-8"))
except Exception as exc:
    print("  JSON ilegível:", exc); sys.exit(0)
t = d.get("totals", d)
print(f"  FAST: total={t.get('total')} passed={t.get('passed')} failed={t.get('failed')} "
      f"errors={t.get('errors')} skipped={t.get('skipped')} ok={d.get('ok')} dur={t.get('durationSeconds')}s")
for m in d.get("modules", []):
    if m.get("failed") or m.get("errors"):
        print("    FALHA:", m.get("module"), m)
print("  skips:", [ (m.get("module"), s) for m in d.get("modules", []) for s in (m.get("skippedNames") or []) ][:8])
PY
echo "UTC fim: $(date -u +%FT%TZ)" | tee -a "$LOG"

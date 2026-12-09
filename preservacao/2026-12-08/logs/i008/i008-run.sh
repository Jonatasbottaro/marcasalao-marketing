#!/usr/bin/env bash
# I-008 §6 — faixas da árvore combinada C3 (fast completo + 14 suítes de render).
# PATH em forma POSIX: a forma Windows "C:/..." NÃO é resolvida pelo MSYS (lição do I-006).
set -uo pipefail
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
W="$R/.workspace/worktrees/i008-stack"
L="$R/.workspace/logs/i008"
STAGE="${STAGE:-all}"
LOG="$L/i008-run.log"

export PATH="$W/.workspace/tools/ffmpeg:$R/.workspace/tools/ffmpeg:$PATH"
export PYTHONUTF8=1
export REQUIRE_RENDER=1

{
  echo "################ I-008 faixas da árvore combinada STAGE=$STAGE"
  echo "UTC inicio: $(date -u +%FT%TZ)"
  echo "head: $(git -C "$W" rev-parse HEAD)  tree: $(git -C "$W" rev-parse 'HEAD^{tree}')"
  echo "python: $(python --version 2>&1)  node: $(node --version 2>&1)"
  echo "REQUIRE_RENDER=$REQUIRE_RENDER PYTHONUTF8=$PYTHONUTF8"
  echo "ffmpeg: $(command -v ffmpeg || echo AUSENTE)"
  echo "ffprobe: $(command -v ffprobe || echo AUSENTE)"
  echo "runtime HyperFrames (node_modules): $([ -f "$W/renderers/hyperframes/node_modules/hyperframes/package.json" ] && echo PRESENTE || echo AUSENTE)"
  echo "previsao da faixa fast em C3': total=513 passed=511 failed=0 errors=0 skipped=2"
} | tee -a "$LOG"

if ! command -v ffmpeg >/dev/null || ! command -v ffprobe >/dev/null; then
  echo "PREFLIGHT FALHOU: ffmpeg/ffprobe ausentes do PATH — abortando sem rodar nada." | tee -a "$LOG"
  exit 8
fi

if [ "$STAGE" = "fast" ] || [ "$STAGE" = "all" ]; then
  echo "### etapa-fast (run_tests.py --fast --json na árvore C3)" | tee -a "$LOG"
  ( cd "$W" && python tools/run_tests.py --fast --json > "$L/i008-fast.json" 2> "$L/i008-fast.err" )
  echo "  exit_fast=$?" | tee -a "$LOG"
  python - "$L/i008-fast.json" <<'PY' | tee -a "$LOG"
import json, sys
try:
    d = json.load(open(sys.argv[1], encoding="utf-8"))
except Exception as exc:
    print("  LEITURA FALHOU:", exc); raise SystemExit(1)
print("  fast agregado:", json.dumps({k: d.get(k) for k in ("ok","total","passed","failed","errors","skipped","durationSeconds")}))
print("  guard:", json.dumps(d.get("guard") or d.get("archivesGuard") or {}))
for banda in ("fast","smoke"):
    b = d.get(banda)
    if isinstance(b, dict):
        print(f"  {banda}:", json.dumps({k: b.get(k) for k in ("ok","total","passed","failed","errors","skipped")}))
res = d.get("results")
if isinstance(res, dict):
    for mod, r in res.items():
        if isinstance(r, dict) and (r.get("failed") or r.get("errors")):
            print(f"  FALHA em {mod}:", r.get("failureNames"))
PY
fi

if [ "$STAGE" = "render" ] || [ "$STAGE" = "all" ]; then
  echo "### etapa-render (14 suítes alcançadas pela pilha)" | tee -a "$LOG"
  python "$L/i008_render_suites.py" >> "$L/i008-render-suites.log" 2>&1
  echo "  exit_render=$?" | tee -a "$LOG"
  tail -n 30 "$L/i008-render-suites.log" | tee -a "$LOG"
fi

echo "UTC fim: $(date -u +%FT%TZ)" | tee -a "$LOG"

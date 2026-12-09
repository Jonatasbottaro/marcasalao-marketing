#!/usr/bin/env bash
# I-010 — faixa --fast na main pos-merge (ffb397add). Worktree isolada, platform/dist provisionado.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i010"
W="$R/.workspace/worktrees/i010-main"
SRC="$R/.workspace/worktrees/i009-tree"
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export REQUIRE_RENDER=1
export PYTHONUTF8=1
export TMPDIR="$R/.workspace/tmp/i010-tests"
mkdir -p "$TMPDIR"

echo "### inicio $(date -u +%FT%TZ)"
echo "HEAD=$(git -C "$W" rev-parse HEAD)"
echo "tree=$(git -C "$W" rev-parse HEAD^{tree})"
echo "sujo antes: $(git -C "$W" status --porcelain --untracked-files=all | wc -l) entradas"
ls "$W/platform" >/dev/null 2>&1
command -v ffmpeg >/dev/null || { echo "ABORTA: ffmpeg nao resolvido"; exit 90; }
command -v ffprobe >/dev/null || { echo "ABORTA: ffprobe nao resolvido"; exit 90; }
ffmpeg -version | head -1
python -c "import sys;print('python',sys.version.split()[0])"

if [ ! -d "$W/platform/dist" ]; then
  echo "provisionando platform/dist de i009-tree ..."
  mkdir -p "$W/platform"
  cp -r "$SRC/platform/dist" "$W/platform/dist"
  echo "arquivos copiados: $(find "$W/platform/dist" -type f | wc -l)"
fi
echo "sujo apos provisionar (dist e gitignored): $(git -C "$W" status --porcelain --untracked-files=all | wc -l) entradas"
echo
echo "### faixa --fast"
cd "$W" && python tools/run_tests.py --fast --json > "$OUT/i010-fast.json" 2> "$OUT/i010-fast.err"
RC=$?
echo "rc=$RC  fim=$(date -u +%FT%TZ)"
python - "$OUT/i010-fast.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
for k in ('schemaVersion','mode','ok','total','passed','failed','errors','skipped','durationSeconds'):
    print(f"  {k:16s} = {d.get(k)}")
print("  modules = ", len(d.get('modules') or []))
print("  archivesGuard = ", d.get('archivesGuard'))
print("  partition = ", d.get('partition'))
bad = [r for r in d.get('results', []) if r.get('status') not in ('passed', 'skipped')]
print("  casos nao-passados:", len(bad))
for r in bad[:20]:
    print("   ", r.get('status'), r.get('name', r.get('id', '?'))[:90])
sk = [r for r in d.get('results', []) if r.get('status') == 'skipped']
print("  skips nomeados:")
for r in sk:
    print("   ", r.get('name', r.get('id', '?')), "|", str(r.get('reason', r.get('message', '')))[:90])
PY
echo
echo "### residuos na worktree"
git -C "$W" status --porcelain --untracked-files=all | head -10
echo "total sujo: $(git -C "$W" status --porcelain --untracked-files=all | wc -l)"
tail -5 "$OUT/i010-fast.err" 2>/dev/null

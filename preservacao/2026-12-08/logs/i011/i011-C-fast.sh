#!/usr/bin/env bash
# I-011-C — banda --fast na ARVORE SIMULADA do merge da PR #47 (commit pendente 7eb98ae).
# Somente-leitura quanto ao Git: nao publica nada, nao altera PR, nao faz merge real.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i011"
W="$R/.workspace/worktrees/i011-s47"
SRC="$R/.workspace/worktrees/i010-main"
export PATH="$R/.workspace/tools/ffmpeg:$PATH"
export REQUIRE_RENDER=1
export PYTHONUTF8=1
export TMPDIR="$R/.workspace/tmp/i011-tests"
mkdir -p "$TMPDIR"

echo "### inicio $(date -u +%FT%TZ)"
echo "HEAD=$(git -C "$W" rev-parse HEAD)"
echo "tree=$(git -C "$W" rev-parse HEAD^{tree})"
echo "parent1=$(git -C "$W" rev-parse HEAD^1)"
echo "parent2=$(git -C "$W" rev-parse HEAD^2)"
command -v ffmpeg >/dev/null || { echo "ABORTA: ffmpeg nao resolvido"; exit 90; }
command -v ffprobe >/dev/null || { echo "ABORTA: ffprobe nao resolvido"; exit 90; }
ffmpeg -version | head -1
python -c "import sys;print('python',sys.version.split()[0])"

if [ ! -d "$W/platform/dist" ]; then
  echo "provisionando platform/dist de i010-main ..."
  mkdir -p "$W/platform"
  cp -r "$SRC/platform/dist" "$W/platform/dist"
  echo "arquivos copiados: $(find "$W/platform/dist" -type f | wc -l)"
fi
echo "sujo apos provisionar (dist e gitignored): $(git -C "$W" status --porcelain --untracked-files=all | wc -l) entradas"
echo
echo "### banda --fast na arvore simulada"
cd "$W" && python tools/run_tests.py --fast --json > "$OUT/i011-C-fast.json" 2> "$OUT/i011-C-fast.err"
RC=$?
echo "rc=$RC  fim=$(date -u +%FT%TZ)"
python - "$OUT/i011-C-fast.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
for k in ('schemaVersion','mode','ok','total','passed','failed','errors','skipped','durationSeconds'):
    print(f"  {k:16s} = {d.get(k)}")
print("  modules = ", len(d.get('modules') or []))
bad = [r for r in d.get('results', []) if r.get('status') not in ('passed','skipped')]
print("  casos nao-passados:", len(bad))
for r in bad[:20]:
    print("   ", r.get('status'), str(r.get('name') or r.get('id') or '?')[:90])
sk = [r for r in d.get('results', []) if r.get('status') == 'skipped']
print("  skips nomeados:")
for r in sk:
    print("   ", str(r.get('name') or r.get('id') or '?'), "|", str(r.get('reason', r.get('message', '')))[:90])
PY
echo
echo "### residuos na worktree simulada"
git -C "$W" status --porcelain --untracked-files=all | head -10
echo "total sujo: $(git -C "$W" status --porcelain --untracked-files=all | wc -l)"
tail -5 "$OUT/i011-C-fast.err" 2>/dev/null

#!/usr/bin/env bash
# I-011 sec.3 - inventario obrigatorio de preservacao (SOMENTE LEITURA, exceto cp do prompt).
set -uo pipefail
RAIZ="$(git -C /c/Users/Usuario/Documents/GitHub/marcasalao-marketing rev-parse --show-toplevel)"
cd "$RAIZ" || exit 1
OUT="$RAIZ/.workspace/logs/i011"
mkdir -p "$OUT"
R() { echo; echo "### $*"; }

R "agora"
date -u +%FT%TZ

R "git status --short --branch"
git status --short --branch 2>&1 | head -40

R "git remote -v"
git remote -v 2>&1

R "branch atual + SHA local"
git rev-parse --abbrev-ref HEAD 2>&1
git rev-parse HEAD 2>&1

R "git fetch origin --prune"
git fetch origin --prune 2>&1 | tail -20

R "SHA remoto (ls-remote)"
git ls-remote origin refs/heads/main \
  refs/heads/codex/hf006-trilha-a \
  refs/heads/codex/hf006-hyperframes-production-consolidation \
  refs/heads/codex/ns001-hf-v11-visual-refinement \
  refs/heads/codex/n003-operational-readiness \
  refs/heads/docs/i006-consolidacao 2>&1

R "git worktree list --porcelain"
git worktree list --porcelain 2>&1

R "operacoes git incompletas (rebase/merge/cherry)"
for f in MERGE_HEAD REBASE_DIR REBASE-apply REBASE-merge CHERRY_PICK_HEAD BISECT_LOG; do
  [ -e "$RAIZ/.git/$f" ] && echo "EXISTS $f" || true
done
echo "fim-check-operacoes"

R "reparse points / juncoes sob a raiz (nivel 2)"
PYTHONUTF8=1 python - <<'PY'
import os, ctypes
from ctypes import wintypes
root = r"C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
FILE_ATTRIBUTE_REPARSE = 0x400
found = 0
for dirpath, dirnames, _ in os.walk(root):
    rel = os.path.relpath(dirpath, root)
    depth = 0 if rel == '.' else rel.count(os.sep) + 1
    if depth >= 3:
        dirnames[:] = []
        continue
    for d in list(dirnames):
        p = os.path.join(dirpath, d)
        try:
            a = ctypes.windll.kernel32.GetFileAttributesW(wintypes.LPCWSTR(p))
        except Exception:
            a = -1
        if a != -1 and (a & FILE_ATTRIBUTE_REPARSE):
            found += 1
            print("REPARSE:", os.path.relpath(p, root))
        if d in ('node_modules', '.git') :
            dirnames.remove(d)
print("total_reparse_niveis_1_2:", found)
PY

R "processos vivos relevantes"
PYTHONUTF8=1 python - <<'PY'
import subprocess, csv, io
r = subprocess.run(['tasklist','/FO','CSV','/NH'], capture_output=True, text=True, errors='replace')
rows = list(csv.reader(io.StringIO(r.stdout)))
want = {'bash.exe','sh.exe','tail.exe','sleep.exe','python.exe','node.exe','ffmpeg.exe',
        'ffprobe.exe','chrome.exe','msedge.exe','curl.exe','git.exe'}
live = [x for x in rows if x and x[0].lower() in want]
print("processos relevantes vivos:", len(live))
for x in live:
    print("  ", x[0], "PID="+x[1])
ps = r'''
Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(tail|sleep|ffmpeg|ffprobe|chrome|msedge)\.exe$' } |
 ForEach-Object { $cl = if ($_.CommandLine) { ($_.CommandLine -replace '[\r\n\t]',' ') } else { '(n/d)' }
   "{0} PID={1} :: {2}" -f $_.Name, $_.ProcessId, $cl.Substring(0,[Math]::Min(220,$cl.Length)) }
'''
p = subprocess.run(['powershell','-NoProfile','-Command',ps], capture_output=True, text=True, errors='replace')
print("--- watchers/media explicitos ---")
print(p.stdout.strip() or "(nenhum)")
PY

R "portas em escuta por processos deste projeto"
netstat -ano 2>/dev/null | grep -i listen | head -25

R "estado das PRs na API"
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
API="https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing"
OUTWIN="$(printf '%s' "$OUT" | sed 's#^/c/#C:/#')"
for n in 41 46 47 49 50; do
  curl -sS -H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' "$API/pulls/$n" -o "$OUT/i011-pr-$n.json"
  PYTHONUTF8=1 python -c "
import json
d=json.load(open(r'$OUTWIN/i011-pr-$n.json',encoding='utf-8'))
print(f\"#{d['number']}: state={d['state']} draft={d['draft']} merged={d['merged_at'] is not None} head={d['head']['sha'][:10]} base={d['base']['ref']} base_sha={d['base']['sha'][:10]} updated={d['updated_at']}\")"
done
echo "FIM I-011-PREFLIGHT"

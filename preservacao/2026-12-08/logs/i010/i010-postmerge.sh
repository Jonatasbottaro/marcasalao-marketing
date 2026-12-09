#!/usr/bin/env bash
# I-010 POS-MERGE — validacao da main, preservacao de ramos e estado das outras PRs. Somente leitura.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i010"
OUTWIN="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010"
API="https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing"
MSHA=ffb397add251feca7b08769727aaa9851b11d4ce
PIN=fa015939d1801b77bd0e1f08804ef79d08ef61a4
MAIN_ANTES=823d75198ee367ad5b0da4390677a54ff4daac1c
TREE_ESP=0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
HDR=(-H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28')

echo "### UTC $(date -u +%FT%TZ)"
git -C "$R" fetch origin --prune -q
echo
echo "== 1. ponteiros remotos =="
git -C "$R" ls-remote origin refs/heads/main refs/heads/codex/hf006-trilha-a \
  refs/heads/codex/hf006-hyperframes-production-consolidation \
  refs/heads/codex/ns001-hf-v11-visual-refinement refs/heads/codex/n003-operational-readiness \
  refs/heads/docs/i006-consolidacao | tee "$OUT/i010-posrefs.txt"
echo
echo "== 2. commit de merge =="
git -C "$R" log -1 --format='sha=%H%nparents=%P%ntree=%T%nauthor=%an %ae %aI%ncommitter=%cn %ce %cI%nsubject=%s%nbody=%b' "$MSHA" \
  | tee "$OUT/i010-mergecommit.txt"
echo "tree == prevista $TREE_ESP ? $([ "$(git -C "$R" rev-parse "$MSHA^{tree}")" = "$TREE_ESP" ] && echo SIM || echo NAO)"
echo "main tip == merge sha ? $([ "$(git -C "$R" ls-remote origin refs/heads/main | cut -f1)" = "$MSHA" ] && echo SIM || echo NAO)"
echo "pais esperados: $MAIN_ANTES + $PIN"
echo
echo "== 3. conteudo efetivo na main =="
echo "diff main_antes..main_depois:"
git -C "$R" diff --stat "$MAIN_ANTES" "$MSHA" | tail -9
echo "delecoes de arquivo (deve ser vazio):"
git -C "$R" diff --name-status --diff-filter=D "$MAIN_ANTES" "$MSHA"
echo "identico a arvore prevista (rc=0)? diff TREE_ESP vs main:"
git -C "$R" diff --stat "$TREE_ESP" "$MSHA" | tail -3
echo "(vazio = a main pos-merge e byte-identica a previsao da I-009)"
echo
echo "== 4. PRs =="
for PR in 41 46 47 49 50; do
  curl -sS "${HDR[@]}" "$API/pulls/$PR" -o "$OUT/i010-pos-pr-$PR.json"
  python - "$OUTWIN/i010-pos-pr-$PR.json" "$PR" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
print(f"  #{sys.argv[2]:>2} state={d['state']:6} merged={str(d['merged']):5} draft={str(d['draft']):5}"
      f" head={d['head']['sha'][:9]} base={d['base']['ref']}/{d['base']['sha'][:9]}"
      f" merge_sha={str(d.get('merge_commit_sha'))[:9]} mergeable={d.get('mergeable')}/{d.get('mergeable_state')}"
      f" updated={d['updated_at']}")
PY
done
echo
echo "== 5. ramo da #46 preservado? =="
code=$(curl -sS -o "$OUT/i010-pos-branch46.json" -w '%{http_code}' "${HDR[@]}" "$API/branches/codex%2Fhf006-trilha-a")
echo "GET /branches/codex/hf006-trilha-a -> HTTP $code tip=$(python -c "import json;print(json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010/i010-pos-branch46.json',encoding='utf-8')).get('commit',{}).get('sha','?')[:9])" 2>/dev/null)"
echo
echo "== 6. checks disparados na nova main =="
curl -sS "${HDR[@]}" "$API/commits/$MSHA/check-runs?per_page=100" -o "$OUT/i010-pos-checks-main.json"
python - "$OUTWIN/i010-pos-checks-main.json" <<'PY'
import json, sys
rows = json.load(open(sys.argv[1], encoding='utf-8')).get('check_runs', [])
print(f"  {len(rows)} check-run(s) na main pos-merge:")
for c in sorted(rows, key=lambda x: x['name']):
    print(f"   {c['name'][:46]:46s} {c['status']:12s} {str(c.get('conclusion'))}")
PY
echo
echo "== 7. gates da #49 (re-media) =="
curl -sS "${HDR[@]}" "$API/commits/fc98bb8fe8c2a508cc18c607b4bd101250936171/check-runs?per_page=100" -o "$OUT/i010-pos-checks-49.json"
python - "$OUTWIN/i010-pos-checks-49.json" <<'PY'
import json, sys, datetime
rows = json.load(open(sys.argv[1], encoding='utf-8')).get('check_runs', [])
f = '%Y-%m-%dT%H:%M:%SZ'
for c in sorted(rows, key=lambda x: x['name']):
    t, r = c.get('started_at'), c.get('completed_at')
    dur = f"{(datetime.datetime.strptime(r,f)-datetime.datetime.strptime(t,f)).total_seconds()/60:.1f}min" if t and r else (
        f"em curso ha {(datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)-datetime.datetime.strptime(t,f)).total_seconds()/60:.1f}min" if t else '-')
    print(f"   {c['name'][:44]:44s} {c['status']:12s} {str(c.get('conclusion')):10s} {dur}")
print("  pendentes =", sum(1 for c in rows if c['status'] != 'completed'))
PY
echo
echo "== 8. status local =="
git -C "$R" status --short --branch | head -10
echo "worktrees = $(git -C "$R" worktree list --porcelain | grep -c '^worktree')"

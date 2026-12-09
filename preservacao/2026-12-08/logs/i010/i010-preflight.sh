#!/usr/bin/env bash
# I-010 PREFLIGHT — somente LEITURA. Nenhuma escrita no Git, nenhuma escrita na API.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i010"
mkdir -p "$OUT"
OWNER=Jonatasbottaro; REPO=marcasalao-marketing
API="https://api.github.com/repos/$OWNER/$REPO"
PIN=fa015939d1801b77bd0e1f08804ef79d08ef61a4
MAIN_ANTES=823d75198ee367ad5b0da4390677a54ff4daac1c
TREE_ESP=0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6

TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
HDR=(-H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28')

echo "### UTC $(date -u +%FT%TZ)"
echo
echo "== 1. refs locais (pos-fetch) =="
git -C "$R" ls-remote origin refs/heads/main refs/heads/codex/hf006-trilha-a > "$OUT/i010-refs.txt"
cat "$OUT/i010-refs.txt"
MAIN_NOW=$(git -C "$R" ls-remote origin refs/heads/main | cut -f1)
echo "main == $MAIN_ANTES ? $([ "$MAIN_NOW" = "$MAIN_ANTES" ] && echo SIM || echo "NAO -> $MAIN_NOW")"
echo
echo "== 2. API: PRs 46/47/49/50/41 =="
for PR in 41 46 47 49 50; do
  curl -sS "${HDR[@]}" "$API/pulls/$PR" -o "$OUT/i010-pr-$PR.json"
  python - "$OUT/i010-pr-$PR.json" "$PR" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
print(f"  #{sys.argv[2]:>2s} head={d['head']['sha'][:9]} base={d['base']['ref']}/{d['base']['sha'][:9]}"
      f" draft={d['draft']} merged={d['merged']} mergeable={d.get('mergeable')}/{d.get('mergeable_state')}"
      f" commits={d['commits']} files={d['changed_files']} +{d['additions']}/-{d['deletions']}"
      f" updated={d['updated_at']}")
PY
done
echo
echo "== 3. checks no PIN =="
curl -sS "${HDR[@]}" "$API/commits/$PIN/check-runs?per_page=100" -o "$OUT/i010-checks-46.json"
python - "$OUT/i010-checks-46.json" <<'PY'
import json, sys, datetime
rows = json.load(open(sys.argv[1], encoding='utf-8')).get('check_runs', [])
ok = 0
for c in sorted(rows, key=lambda x: x['name']):
    t, r = c.get('started_at'), c.get('completed_at')
    dur = ''
    if t and r:
        f = '%Y-%m-%dT%H:%M:%SZ'
        dur = f"{(datetime.datetime.strptime(r,f)-datetime.datetime.strptime(t,f)).total_seconds()/60:.1f}min"
    print(f"  {c['name'][:44]:44s} {c['status']:11s} {str(c.get('conclusion')):10s} {dur}")
    ok += (c['status'] == 'completed' and c.get('conclusion') == 'success')
print(f"  -> {ok}/{len(rows)} success")
PY
echo
echo "== 4. protecao da main + config do repo =="
for ep in "branches/main/protection" "branches/main/protection/required_pull_request_reviews" "branches/main/protection/required_status_checks"; do
  fn="$OUT/i010-$(basename $ep).json"
  code=$(curl -sS -o "$fn" -w '%{http_code}' "${HDR[@]}" "$API/$ep")
  echo "  $ep -> HTTP $code"
done
curl -sS "${HDR[@]}" "$API" -o "$OUT/i010-repo.json"
python - "$OUT" <<'PY'
import json, os, sys
d = json.load(open(os.path.join(sys.argv[1], 'i010-repo.json'), encoding='utf-8'))
print("  repo:", {k: d.get(k) for k in ('allow_merge_commit','allow_squash_merge','allow_rebase_merge','delete_branch_on_merge','allow_update_branch','allow_auto_merge')})
rv = json.load(open(os.path.join(sys.argv[1], 'required_pull_request_reviews.json'), encoding='utf-8'))
print("  reviews:", {k: rv.get(k) for k in ('required_approving_review_count','dismiss_stale_reviews','require_code_owner_reviews','require_last_push_approval')})
ba = json.load(open(os.path.join(sys.argv[1], 'protection.json'), encoding='utf-8'))
print("  enforce_admins:", ba.get('enforce_admins'), "| blocks_creations:", ba.get('blocks_creations'), "| lock_branch:", ba.get('lock_branch'))
PY
echo
echo "== 5. revisoes e times da #46 =="
curl -sS "${HDR[@]}" "$API/pulls/46/reviews" -o "$OUT/i010-reviews-46.json"
python -c "
import json;d=json.load(open('$OUT/i010-reviews-46.json',encoding='utf-8'));print('  reviews =',len(d), [ (r['user']['login'],r['state']) for r in d])"
curl -sS "${HDR[@]}" "$API/pulls/46/teams?per_page=100" -o "$OUT/i010-teams-46.json"
echo "  teams: $(python -c "import json;print(len(json.load(open('$OUT/i010-teams-46.json',encoding='utf-8'))))")"
echo
echo "== 6. mergeability local (fonte autoritativa) =="
OUTT=$(git -C "$R" merge-tree --write-tree "$MAIN_NOW" "$PIN"); RC=$?
TREE=$(printf '%s\n' "$OUTT" | head -1 | cut -d' ' -f1)
echo "  rc=$RC tree=$TREE"
echo "  == prevista $TREE_ESP ? $([ "$TREE" = "$TREE_ESP" ] && echo SIM || echo NAO)"
echo "  head == pin ? $([ "$(git -C "$R" rev-parse origin/codex/hf006-trilha-a)" = "$PIN" ] && echo SIM || echo NAO)"
echo "  diff main..pin:"
git -C "$R" diff --stat "$MAIN_NOW" "$PIN" | tail -10
echo "  merge-base(main, pin) = $(git -C "$R" merge-base "$MAIN_NOW" "$PIN")"
echo
echo "== 7. gates da #49 (fc98bb8fe) =="
curl -sS "${HDR[@]}" "$API/commits/fc98bb8fe8c2a508cc18c607b4bd101250936171/check-runs?per_page=100" -o "$OUT/i010-checks-49.json"
python - "$OUT/i010-checks-49.json" <<'PY'
import json, sys, datetime
rows = json.load(open(sys.argv[1], encoding='utf-8')).get('check_runs', [])
for c in sorted(rows, key=lambda x: x['name']):
    t, r = c.get('started_at'), c.get('completed_at')
    dur = ''
    if t and r:
        f = '%Y-%m-%dT%H:%M:%SZ'
        dur = f"{(datetime.datetime.strptime(r,f)-datetime.datetime.strptime(t,f)).total_seconds()/60:.1f}min"
    elif t:
        f = '%Y-%m-%dT%H:%M:%SZ'
        dur = f"em curso ha {(datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)-datetime.datetime.strptime(t,f)).total_seconds()/60:.1f}min"
    print(f"  {c['name'][:44]:44s} {c['status']:11s} {str(c.get('conclusion')):10s} {dur}")
PY
echo
echo "== 8. worktrees / status =="
git -C "$R" worktree list --porcelain | grep -c '^worktree'
git -C "$R" status --short --branch | head -12

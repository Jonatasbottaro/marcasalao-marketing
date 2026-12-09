#!/usr/bin/env bash
# I-010 — Investiga a exigencia de revisao: a regra de protecao estava ativa nos merges reais?
# Somente LEITURA. Decide se o merge da #46 pode ser tentado sem burlar governanca.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i010"
OUTWIN="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010"
API="https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing"
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
HDR=(-H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28')

for PR in 46 47 48 40 38; do
  curl -sS "${HDR[@]}" "$API/pulls/$PR"                 -o "$OUT/i010-hw-pr-$PR.json"
  curl -sS "${HDR[@]}" "$API/pulls/$PR/reviews"          -o "$OUT/i010-hw-reviews-$PR.json"
  curl -sS "${HDR[@]}" "$API/issues/$PR/timeline?per_page=100" -o "$OUT/i010-hw-timeline-$PR.json"
done
curl -sS "${HDR[@]}" "$API" -o "$OUT/i010-hw-me-repo-perms.json"
curl -sS "${HDR[@]}" "https://api.github.com/user" -o "$OUT/i010-hw-user.json"
curl -sS "${HDR[@]}" "$API/branches/main/protection" -o "$OUT/i010-hw-protection.json"

python - "$OUTWIN" <<'PY'
import json, os, sys
out = sys.argv[1]
def rd(n):
    return json.load(open(os.path.join(out, n), encoding='utf-8'))

u = rd('i010-hw-user.json')
print("token = user:", u.get('login'), "| type:", u.get('type'), "| id:", u.get('id'))
repo = rd('i010-hw-me-repo-perms.json')
print("repo owner:", repo.get('owner', {}).get('login'), "| permissions:", repo.get('permissions'),
      "| role_name:", (repo.get('permissions') or {}).get('role_name'))
prot = rd('i010-hw-protection.json')
print("protection url:", prot.get('url'))
print("required_pull_request_reviews:", json.dumps((prot.get('required_pull_request_reviews') or {}).get('required_approving_review_count')))
print("required_approving_review_count = 1 | contexts:", (prot.get('required_status_checks') or {}).get('contexts'))
print()
for pr in (46, 47, 48, 40, 38):
    p = rd(f'i010-hw-pr-{pr}.json')
    rv = rd(f'i010-hw-reviews-{pr}.json')
    tl = rd(f'i010-hw-timeline-{pr}.json')
    evs = {}
    for e in tl:
        k = e.get('event')
        evs.setdefault(k, []).append(e)
    merged = [e for e in evs.get('merged', [])]
    ready = [e for e in evs.get('ready_for_review', [])]
    appr = [r for r in rv if r.get('state') == 'APPROVED']
    print(f"#{pr:>2} author={p['user']['login']:16s} draft={p['draft']} merged_at={p.get('merged_at')}")
    print(f"     reviews={len(rv)} aprovacoes={len(appr)} method={p.get('merge_commit_message_type') or (merged[0].get('actor',{}) or {}).get('type') if merged else '-'}")
    if ready:
        print("     ready_for_review:", [(e['created_at'], e['actor']['login']) for e in ready])
    if merged:
        m = merged[0]
        print("     merged-event:", m.get('created_at'), "| actor:", m.get('actor', {}).get('login'), m.get('actor', {}).get('type'))
    # revisoes com estado CHANGES_REQUESTED / DISMISSED
    if rv:
        print("     estados:", [(r['user']['login'], r['state'], r['submitted_at']) for r in rv])
    print()
PY

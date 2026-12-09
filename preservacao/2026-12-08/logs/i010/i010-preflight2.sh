#!/usr/bin/env bash
# I-010 PREFLIGHT-bis — corriga a leitura das paths (Python nativo exige forma C:/) e
# confirma que a arvore prevista nao apaga conteudo da main. Somente LEITURA.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
RWIN="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i010"
OUTWIN="$RWIN/.workspace/logs/i010"
OWNER=Jonatasbottaro; REPO=marcasalao-marketing
API="https://api.github.com/repos/$OWNER/$REPO"
PIN=fa015939d1801b77bd0e1f08804ef79d08ef61a4
MAIN=823d75198ee367ad5b0da4390677a54ff4daac1c
TREE=0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
HDR=(-H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28')

curl -sS "${HDR[@]}" "$API/pulls/46/reviews" -o "$OUT/i010-reviews-46.json"
curl -sS "${HDR[@]}" "$API/pulls/46/requested_reviewers" -o "$OUT/i010-reqrev-46.json"
curl -sS "${HDR[@]}" "$API/pulls/46/teams?per_page=100" -o "$OUT/i010-teams-46.json"
curl -sS "${HDR[@]}" "$API/contents/.github/CODEOWNERS" -o "$OUT/i010-codeowners.json"
curl -sS "${HDR[@]}" "$API/contents/.github/workflows" -o "$OUT/i010-workflows.json"
curl -sS "${HDR[@]}" "$API/commits/$MAIN/status" -o "$OUT/i010-main-status.json"

python - "$OUTWIN" "$MAIN" "$TREE" "$PIN" <<'PY'
import json, os, subprocess, sys
out, main, tree, pin = sys.argv[1:5]

def rd(n):
    return json.load(open(os.path.join(out, n), encoding='utf-8'))

rv = rd('i010-reviews-46.json')
print("reviews #46 =", len(rv), [(r['user']['login'], r['state']) for r in rv])
rr = rd('i010-reqrev-46.json')
print("requested_reviewers:", rr.get('users'), rr.get('teams'))
print("teams #46 =", len(rd('i010-teams-46.json')))
co = rd('i010-codeowners.json')
print("CODEOWNERS presente?", co.get('name') if isinstance(co, dict) else 'lista', "| HTTP-shape:", type(co).__name__)
if isinstance(co, dict) and co.get('encoding') == 'base64':
    import base64
    body = base64.b64decode(co['content']).decode('utf-8', 'replace')
    lines = [l for l in body.splitlines() if l.strip() and not l.startswith('#')]
    print("  regras CODEOWNERS ativas =", len(lines))
    for l in lines[:8]:
        print("   ", l)

req = rd('required_pull_request_reviews.json') if os.path.exists(os.path.join(out, 'required_pull_request_reviews.json')) else None
alt = os.path.join(out, 'i010-required_pull_request_reviews.json')
req = json.load(open(alt, encoding='utf-8')) if os.path.exists(alt) else req
print("protection/required_pull_request_reviews:", {k: (req or {}).get(k) for k in
      ('required_approving_review_count', 'dismiss_stale_reviews', 'require_code_owner_reviews',
       'require_last_push_approval')})
prot = json.load(open(os.path.join(out, 'i010-protection.json'), encoding='utf-8')) if os.path.exists(os.path.join(out, 'i010-protection.json')) else None
if prot:
    print("protection raw: enforce_admins=", prot.get('enforce_admins'),
          "| url=", prot.get('url', '')[:70])
    print("  required_status_checks =", prot.get('required_status_checks'))
    print("  restrictions =", prot.get('restrictions'))
    print("  required_linear_history =", prot.get('required_linear_history'),
          "| lock_branch =", prot.get('lock_branch'),
          "| allow_force_pushes =", prot.get('allow_force_pushes'),
          "| allow_deletions =", prot.get('allow_deletions'))
    print("  required_conversation_resolution =", prot.get('required_conversation_resolution'))

st = rd('i010-main-status.json')
print("main 823d75198 combo =", st.get('status'), "| states:",
      [(s['context'][:34], s['state']) for s in st.get('statuses', [])][:6])
print("  check-runs na main =", len(st.get('statuses', [])), "| (legado) combined:", len(st.get('statuses', [])))
PY

echo
echo "== arvore prevista: o que ela muda contra a main atual =="
git -C "$R" diff --stat "$MAIN" "$TREE" | tail -12
echo
echo "== deletorios na arvore prevista (NAO pode haver) =="
git -C "$R" diff --name-status --diff-filter=D "$MAIN" "$TREE"
echo "(vazio acima = nenhum arquivo da main e perdido pelo merge)"
echo
echo "== igualdade conteudo-PR: arvore prevista vs (main + diff oficial da PR) =="
git -C "$R" diff --name-only "$MAIN" "$TREE" | sort > "$OUT/i010-posmerge-files.txt"
python - "$OUT" "$API" <<'PY'
import json, os, sys, urllib.request
out, api = sys.argv[1:3]
files = [l.strip() for l in open(os.path.join(out, 'i010-posmerge-files.txt'), encoding='utf-8') if l.strip()]
print("arquivos que o merge altera na main:", len(files))
for f in files:
    print("  ", f)
PY
echo
echo "== diff 3-dot (o que a PR traz) vs 2-dot (leituras enganosas) =="
echo "3-dot:"; git -C "$R" diff --stat "$MAIN...$PIN" | tail -3
echo "2-dot main..pin (contem o que a main ganhou depois, NAO e o efeito do merge):"; git -C "$R" diff --stat "$MAIN" "$PIN" | tail -2

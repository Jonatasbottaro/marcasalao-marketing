#!/usr/bin/env bash
# I-010 EXECUCAO-2 — merge da PR #46. Correcao de metodo registrada:
#   PATCH /pulls/46 {"draft":false} devolve HTTP 200 mas NAO sai de Draft (no-op ja observado
#   na I-006 com a #48: merge48-undraft.txt). O caminho que funciona e GraphQL
#   markPullRequestReadyForReview (merge48-undraft2.txt), seguido de PUT /pulls/46/merge.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i010"
OUTWIN="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010"
API="https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing"
GQL="https://api.github.com/graphql"
PIN=fa015939d1801b77bd0e1f08804ef79d08ef61a4
MAIN_ANTES=823d75198ee367ad5b0da4390677a54ff4daac1c
TREE_ESP=0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6
fail() { echo; echo "ABORTA: $1"; exit 1; }
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
HDR=(-H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28')

echo "### re-verify $(date -u +%FT%TZ)"
HEAD_NOW=$(git -C "$R" ls-remote origin refs/heads/codex/hf006-trilha-a | cut -f1)
MAIN_NOW=$(git -C "$R" ls-remote origin refs/heads/main | cut -f1)
echo "head=$HEAD_NOW main=$MAIN_NOW"
[ "$HEAD_NOW" = "$PIN" ] || fail "head saiu do pin"
[ "$MAIN_NOW" = "$MAIN_ANTES" ] || fail "main avancou desde a revalidacao"
T=$(git -C "$R" merge-tree --write-tree "$MAIN_NOW" "$PIN" | head -1 | cut -d' ' -f1)
[ "$T" = "$TREE_ESP" ] || fail "merge-tree difere da arvore prevista"
echo "merge-tree ok"

NODE=$(curl -sS "${HDR[@]}" "$API/pulls/46" | python -c 'import json,sys;d=json.load(sys.stdin);print(d["node_id"],d["draft"],d["head"]["sha"])')
NID=$(printf '%s' "$NODE" | cut -d' ' -f1); DRT=$(printf '%s' "$NODE" | cut -d' ' -f2); SH=$(printf '%s' "$NODE" | cut -d' ' -f3)
echo "node_id=$NID draft=$DRT head=$SH"
[ "$SH" = "$PIN" ] || fail "head da API difere do pin"

if [ "$DRT" = "True" ]; then
  echo
  echo "### PASSO 1 — GraphQL markPullRequestReadyForReview"
  printf '{"query":"mutation($id: ID!){ markPullRequestReadyForReview(input:{pullRequestId:$id}){ pullRequest { id isDraft } } }","variables":{"id":"%s"}}' "$NID" > "$OUT/i010-gql-undraft.body"
  code=$(curl -sS -X POST -H "Authorization: Bearer $TOK" -H 'Content-Type: application/json' \
    "$GQL" --data @"$OUT/i010-gql-undraft.body" -o "$OUT/i010-gql-undraft.json" -w '%{http_code}')
  echo "HTTP $code -> $(head -c 300 "$OUT/i010-gql-undraft.json")"
  sleep 3
  AFTER=$(curl -sS "${HDR[@]}" "$API/pulls/46" | python -c 'import json,sys;d=json.load(sys.stdin);print(d["draft"],d["mergeable"],d["mergeable_state"],d["head"]["sha"][:9],d["updated_at"])')
  echo "DEPOIS: draft/mergeable = $AFTER"
  [ "$(printf '%s' "$AFTER" | cut -d' ' -f1)" = "False" ] || fail "continua Draft apos GraphQL"
fi

echo
echo "### PASSO 2 — PUT /merge (merge_method=merge, sha pin, sem delete_branch)"
code=$(curl -sS -X PUT "${HDR[@]}" -H 'Content-Type: application/json' \
  -d "{\"sha\":\"$PIN\",\"merge_method\":\"merge\",\"commit_message\":\"Integracao da PR #46 (Trilha A: roteamento explicito de motor no CLI + versao do renderer no manifesto). Merge commit, sem squash, sem rebase, ramo codex/hf006-trilha-a preservado.\"}" \
  "$API/pulls/46/merge" -o "$OUT/i010-merge-result.json" -w '%{http_code}')
echo "PUT /merge -> HTTP $code"
echo "corpo: $(head -c 400 "$OUT/i010-merge-result.json")"
[ "$code" = "200" ] || fail "merge recusado pelo GitHub (HTTP $code) — ler o corpo acima; NAO contornar protecao"

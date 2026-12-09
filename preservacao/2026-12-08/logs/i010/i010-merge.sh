#!/usr/bin/env bash
# I-010 EXECUCAO — merge da PR #46 na main, autorizada pelo titular em 03:13Z.
# Autorizacao: "retirar o estado Draft da PR #46 e integra-la a main por merge commit,
#              com pin do HEAD fa015939d1801b77bd0e1f08804ef79d08ef61a4".
# Condicoes: merge_method=merge (sem squash/rebase), NAO excluir codex/hf006-trilha-a,
#            interromper se houver bloqueio de revisao ou de checks.
# Refugo de seguranca: re-pin imediatamente antes de CADA escrita; qualquer divergencia aborta.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i010"
API="https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing"
PIN=fa015939d1801b77bd0e1f08804ef79d08ef61a4
MAIN_ANTES=823d75198ee367ad5b0da4390677a54ff4daac1c
TREE_ESP=0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
HDR=(-H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28')
fail() { echo; echo "ABORTA: $1"; echo "rc_written=$(date -u +%FT%TZ)"; exit 1; }

echo "### pre-write re-verification $(date -u +%FT%TZ)"
git -C "$R" fetch origin --prune -q || fail "fetch falhou"
HEAD_NOW=$(git -C "$R" ls-remote origin refs/heads/codex/hf006-trilha-a | cut -f1)
MAIN_NOW=$(git -C "$R" ls-remote origin refs/heads/main | cut -f1)
echo "head codex/hf006-trilha-a = $HEAD_NOW"
echo "main                      = $MAIN_NOW"
[ "$HEAD_NOW" = "$PIN" ]       || fail "head da #46 mudou do pin autorizado"
[ "$MAIN_NOW" = "$MAIN_ANTES" ] || fail "main avancou desde a revalidacao ($MAIN_NOW)"

# checks ainda verdes no pin?
curl -sS "${HDR[@]}" "$API/commits/$PIN/check-runs?per_page=100" -o "$OUT/i010-prewrite-checks.json"
N=$(python -c "
import json;d=json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010/i010-prewrite-checks.json',encoding='utf-8'))['check_runs']
print(sum(1 for c in d if c['status']=='completed' and c.get('conclusion')=='success'), len(d))")
echo "checks success/total = $N"
[ "$N" = "4 4" ] || fail "checks no pin nao estao 4/4 success ($N)"

# mergeability local re-medida
T=$(git -C "$R" merge-tree --write-tree "$MAIN_NOW" "$PIN" >/dev/null 2>&1; git -C "$R" merge-tree --write-tree "$MAIN_NOW" "$PIN" | head -1 | cut -d' ' -f1)
echo "merge-tree = $T"
[ "$T" = "$TREE_ESP" ] || fail "arvore do merge difere da prevista"

PR=$(curl -sS "${HDR[@]}" "$API/pulls/46")
DRAFT=$(printf '%s' "$PR" | python -c 'import json,sys;print(json.load(sys.stdin)["draft"])')
HEADAPI=$(printf '%s' "$PR" | python -c 'import json,sys;print(json.load(sys.stdin)["head"]["sha"])')
BASEREF=$(printf '%s' "$PR" | python -c 'import json,sys;print(json.load(sys.stdin)["base"]["ref"])')
MERGABLE=$(printf '%s' "$PR" | python -c 'import json,sys;v=json.load(sys.stdin);print(v.get("mergeable"),v.get("mergeable_state"))')
echo "API: draft=$DRAFT head=$HEADAPI base=$BASEREF mergeable=$MERGABLE"
[ "$BASEREF" = "main" ] || fail "base nao e main"
[ "$HEADAPI" = "$PIN" ] || fail "head da API difere do pin"

if [ "$DRAFT" = "True" ]; then
  echo
  echo "### PASSO 1 — sair de Draft (autorizacao (A))"
  curl -sS -X PATCH "${HDR[@]}" "$API/pulls/46" -d '{"draft": false}' \
    -o "$OUT/i010-draft-off.json" -w "http=%{http_code}\n"
  D2=$(python -c "import json;print(json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010/i010-draft-off.json',encoding='utf-8'))['draft'])")
  echo "draft agora = $D2"
  [ "$D2" = "False" ] || fail "PR continua Draft apos PATCH"
else
  echo "(PR ja estava fora de Draft)"
fi

echo
echo "### PASSO 2 — merge commit com pin (autorizacao (B))"
curl -sS -X PUT "${HDR[@]}" "$API/pulls/46/merge" \
  -H 'Content-Type: application/json' \
  -d "{\"sha\": \"$PIN\", \"merge_method\": \"merge\", \"commit_message\": \"Integracao da PR #46 (Trilha A: roteamento explicito de motor no CLI + versao do renderer no manifesto). Merge commit, sem squash, sem rebase, ramo codex/hf006-trilha-a preservado.\"}" \
  -o "$OUT/i010-merge-result.json" -w "http=%{http_code}\n"
python - <<'PY'
import json
d = json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010/i010-merge-result.json', encoding='utf-8'))
print("merged =", d.get('merged'))
print("sha    =", d.get('sha'))
print("method =", d.get('merged_by') and 'merge' or '-')
print("message=", d.get('message'))
if 'sha' not in d:
    print(">>> SEM sha no retorno — tratar como falha/bloqueio")
PY
MERGED_SHA=$(python -c "import json;print(json.load(open('C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010/i010-merge-result.json',encoding='utf-8')).get('sha',''))")
[ -n "$MERGED_SHA" ] || fail "merge nao retornou sha (bloqueio possivel: ver i010-merge-result.json)"
echo "MERGED_SHA=$MERGED_SHA"

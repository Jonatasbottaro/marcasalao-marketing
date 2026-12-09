#!/usr/bin/env bash
# I-010 — Situacao da PR #47 para a proxima decisao (somente leitura).
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i010"
OUTWIN="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i010"
API="https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing"
MAIN=ffb397add251feca7b08769727aaa9851b11d4ce
H47=68761d8b41784f0e4968ccb561c97d82f280cfc7
H46=fa015939d1801b77bd0e1f08804ef79d08ef61a4
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
HDR=(-H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json')

echo "### UTC $(date -u +%FT%TZ)"
echo
echo "== ancestralidade =="
git -C "$R" merge-base --is-ancestor "$H46" "$MAIN" && echo "  #46 head e ancestral da main pos-merge? SIM" || echo "  NAO"
git -C "$R" merge-base --is-ancestor "$H47" "$MAIN" && echo "  #47 head ja esta na main? SIM" || echo "  #47 head ainda NAO esta na main (esperado)"
echo "  merge-base(main, #47) = $(git -C "$R" merge-base "$MAIN" "$H47")"
echo
echo "== o que a #47 traz para a main (3-dot) =="
git -C "$R" diff --stat "$MAIN...$H47" | tail -4
echo
echo "== merge-tree(main pos-merge x #47) =="
O=$(git -C "$R" merge-tree --write-tree "$MAIN" "$H47"); RC=$?
echo "  rc=$RC tree=$(printf '%s\n' "$O" | head -1 | cut -d' ' -f1)"
[ "$RC" -ne 0 ] && printf '%s\n' "$O" | sed -n '2,20p'
echo
echo "== comparacao com a arvore da I-009 (P2 = main_antes x #46 x #47) =="
echo "  I-009 P2 tree = 14991276df3d...  (main 823d751 x #46 x #47)"
P2=$(git -C "$R" merge-tree --write-tree 823d75198ee367ad5b0da4390677a54ff4daac1c "$H47" 2>/dev/null | head -1 | cut -d' ' -f1)
echo "  merge-tree(823d751 x #47) = $P2  <- nao comparavel diretamente (falta #46)"
T47=$(git -C "$R" merge-tree --write-tree "$MAIN" "$H47" | head -1 | cut -d' ' -f1)
echo "  merge-tree($MAIN x #47) = $T47"
echo "  igual a 14991276df3d (previsao da I-009)? $([ "$T47" = "14991276df3d" ] && echo SIM || echo "conferir prefixo")"
git -C "$R" rev-parse "$T47" 2>/dev/null | cut -c1-12
echo
echo "== base atual da #47 e o efeito de mesclar nela =="
python - "$OUTWIN/i010-pos-pr-47.json" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
print("  base.ref      =", d['base']['ref'])
print("  base.sha      =", d['base']['sha'])
print("  head.sha      =", d['base']['sha'][:9] and d['head']['sha'][:9])
print("  diff-vs-base  =", d['changed_files'], "arquivos +%s/-%s em %s commits" % (d['additions'], d['deletions'], d['commits']))
print("  merge_commit_sha (test-merge do GitHub) =", str(d.get('merge_commit_sha'))[:9])
PY
echo
echo "== divergencia entre as duas bases possiveis =="
echo "  diff (#47 vs base atual fa015939d):"
git -C "$R" diff --shortstat "$H46" "$H47"
echo "  diff (#47 vs main pos-merge):"
git -C "$R" diff --shortstat "$MAIN" "$H47" | head -2
echo "  (3-dot) conteudo proprio da #47 contra a main:"
git -C "$R" diff --shortstat "$MAIN...$H47"
echo
echo "== checks da #47 no head 68761d8b4 =="
curl -sS "${HDR[@]}" "$API/commits/$H47/check-runs?per_page=100" -o "$OUT/i010-checks-47.json"
python - "$OUTWIN/i010-checks-47.json" <<'PY'
import json, sys
rows = json.load(open(sys.argv[1], encoding='utf-8')).get('check_runs', [])
ok = sum(1 for c in rows if c['status'] == 'completed' and c.get('conclusion') == 'success')
pend = sum(1 for c in rows if c['status'] != 'completed')
fail = sum(1 for c in rows if c.get('conclusion') not in (None, 'success'))
print(f"  {len(rows)} check-runs: {ok} success, {pend} pendentes, {fail} nao-success")
PY

#!/usr/bin/env bash
# PRONTUARIO da PRIMEIRA integracao (I-009) — NAO EXECUTAR SEM A AUTORIZACAO (A)+(B) DO TITULAR.
#
# Autorizacao minima exigida (formulada na secao 12.7 do RELATORIO I-009):
#   "Autorizo retirar o estado Draft da PR #46 e mescla-la na main com merge commit,
#    pin fa015939d, sem squash, sem rebase e sem excluir o ramo."
#
# Dupla trava: este script recusa qualquer escrita a menos que AMBOS os marcadores abaixo
# sejam fornecidos manualmente na linha de comando, com os valores exatos. Sem eles, ele
# apenas imprime o plano e sai com rc=65.
set -u
R="/c/Users/Usuario/Documents/GitHub/marcasalao-marketing"
OUT="$R/.workspace/logs/i009"
OWNER=Jonatasbottaro
REPO=marcasalao-marketing
PR=46
PIN=fa015939d
SHA_FULL=fa015939d   # conferir com i009-pr-46.json antes de rodar
TREE_ESPERADA=0b85d0c1a3a8ce1e8b8c2bb6860c28385f8bc0c6
MAIN_ANTES=823d75198ee367ad5b0da4390677a54ff4daac1c

echo "PLANO (nao executado sem as travas):"
echo "  1. PATCH /pulls/$PR  {\"draft\": false}                 # sai de Draft"
echo "  2. PUT   /pulls/$PR/merge {merge_method: \"merge\", sha: \"$SHA_FULL\"}"
echo "     - merge_method merge (NAO squash, NAO rebase)"
echo "     - sha = pin condicional: o GitHub recusa se o head mudou"
echo "     - sem DELETE em /git/refs/heads/codex/hf006-trilha-a (base da PR #47)"
echo "  3. Validacao pos-merge: arvore == $TREE_ESPERADA"
echo "     main avanca de $MAIN_ANTES para 1 merge commit com 2 pais"
echo "     checks da main: 6 check-runs esperados (paths docs/** no push, ver I-008 4.5)"

if [ "${I009_DRAFT_OK:-}" != "SIM-PROVADO-POR-ITEM-A" ] || [ "${I009_MERGE_OK:-}" != "SIM-PROVADO-POR-ITEM-B" ]; then
  echo
  echo "rc=65 BLOQUEADO: faltam I009_DRAFT_OK e I009_MERGE_OK com os valores exatos."
  echo "Isto e deliberado: a instrucao I-009 probe merge e probe desmarcar Draft."
  exit 65
fi

# --- a partir daqui so roda com as duas autorizacoes explicitas ---
TOK=$(printf 'protocol=https\nhost=github.com\n\n' | git -C "$R" credential fill 2>/dev/null | grep '^password=' | cut -d= -f2-)
API="https://api.github.com/repos/$OWNER/$REPO"
HDR=(-H "Authorization: Bearer $TOK" -H 'Accept: application/vnd.github+json' -H 'X-GitHub-Api-Version: 2022-11-28')

# Re-pin imediato: recusa se o head ou a base mudaram desde a I-009.
NOW=$(curl -sS "${HDR[@]}" "$API/pulls/$PR")
HEAD_NOW=$(printf '%s' "$NOW" | python -c 'import json,sys; print(json.load(sys.stdin)["head"]["sha"])')
DRAFT_NOW=$(printf '%s' "$NOW" | python -c 'import json,sys; print(json.load(sys.stdin)["draft"])')
MAIN_NOW=$(git -C "$R" ls-remote origin refs/heads/main | cut -f1)
echo "head=$HEAD_NOW draft=$DRAFT_NOW main=$MAIN_NOW"
[ "${HEAD_NOW:0:9}" = "$PIN" ] || { echo "rc=66 ABORTA: head da #$PR mudou de $PIN"; exit 66; }
[ "$MAIN_NOW" = "$MAIN_ANTES" ] || echo "AVISO: main avancou de $MAIN_ANTES para $MAIN_NOW — revalidar merge-tree antes"

if [ "$DRAFT_NOW" = "True" ]; then
  curl -sS -X PATCH "${HDR[@]}" "$API/pulls/$PR" -d '{"draft":false}' -o "$OUT/pronto-draft-off.json"
  echo "draft->ready: $(python -c "import json;print(json.load(open('$OUT/pronto-draft-off.json',encoding='utf-8'))['draft'])")"
fi

curl -sS -X PUT "${HDR[@]}" "$API/pulls/$PR/merge" \
  -d "{\"sha\":\"$HEAD_NOW\",\"merge_method\":\"merge\",\"commit_message\":\"I-009 integracao da PR #46 (Trilha A: roteamento de motor no CLI + versao do renderer no manifesto)\"}" \
  -o "$OUT/pronto-merge.json"
cat "$OUT/pronto-merge.json"

git -C "$R" fetch origin --prune
git -C "$R" cat-file -p "origin/main^{tree}" | head -1 >/dev/null
NEW_TREE=$(git -C "$R" rev-parse "origin/main^{tree}")
echo "pos-merge main=$(git -C "$R" rev-parse origin/main) tree=$NEW_TREE"
[ "$NEW_TREE" = "$TREE_ESPERADA" ] && echo "OK: arvore identica a prevista" \
  || echo "DIVERGENCIA de arvore — conferir antes de avancar para a #47"
git -C "$R" log --format='parents=%p refs=%D %s' -n 1 origin/main
git -C "$R" status --short --branch

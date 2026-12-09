#!/bin/bash
# I-049A Etapa A: re-target da PR #49 para main + saida de Draft.
# Duas escritas, cada uma precedida de reconfirmacao e seguida de leitura.
# Qualquer divergencia interrompe antes da proxima escrita.
R=/c/Users/Usuario/Documents/GitHub/marcasalao-marketing
L="$R/.workspace/logs/i011"
export LW="C:\\Users\\Usuario\\Documents\\GitHub\\marcasalao-marketing\\.workspace\\logs\\i011"
API=https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing
HEADPINS=fc98bb8fe8c2a508cc18c607b4bd101250936171
MERGE47=40577294164ce15367227170c9726ab6902eea93
TOK=$(printf "protocol=https\nhost=github.com\n\n" | git -C "$R" credential fill | sed -n 's/^password=//p')
AU="Authorization: Bearer $TOK"
AC="Accept: application/vnd.github+json"
CT="Content-Type: application/json"

gate() { # $1=label  -> le PR em $L/i049A-pr-$STEP.json, imprime estado, devolve 0 se ok para escrever
  code=$(curl -s -o "$L/i049A-pr-$STEP.json" -w "%{http_code}" -H "$AU" -H "$AC" "$API/pulls/49")
  [ "$code" = "200" ] || { echo "ABORT($1): http=$code"; return 1; }
  python - "$1" <<'PY'
import json,os,sys
label=sys.argv[1]
p=json.load(open(os.path.join(os.environ['LW'],'i049A-pr-%s.json'%os.environ['STEP']),encoding='utf-8'))
print("[%s] state=%s draft=%s base=%s head=%s merged_at=%s mergeable=%s/%s" % (
    label,p['state'],p['draft'],p['base']['ref'],p['head']['sha'][:9],p['merged_at'],
    p['mergeable'],p['mergeable_state']))
ok = (p['state']=='open' and p['merged_at'] is None
      and p['head']['sha']=='%s'%os.environ['HEADPINS'])
print("gate=%s" % ("ALLOW" if ok else "DENY"))
sys.exit(0 if ok else 1)
PY
}

echo "### inicio $(date -u +%Y-%m-%dT%H:%M:%SZ)"
git -C "$R" ls-remote origin refs/heads/main | grep -q "$MERGE47" || { echo "ABORT: main nao e o merge da #47"; exit 8; }
echo "preflight: origin/main = $MERGE47  OK"

# ---- escrita 1: base -> main -------------------------------------------------
export STEP=preflight-1 HEADPINS
gate "antes-do-retarget" || exit 7
[ "$(python -c "
import json,os;p=json.load(open(os.path.join(os.environ['LW'],'i049A-pr-preflight-1.json'),encoding='utf-8'));print(p['base']['ref'])")" = "codex/hf006-hyperframes-production-consolidation" ] \
  || { echo "ABORT: base ja mudou"; exit 7; }
echo "--- PATCH base=main $(date -u +%Y-%m-%dT%H:%M:%SZ)"
curl -s -X PATCH -H "$AU" -H "$AC" -H "$CT" -o "$L/i049A-patch-base.json" -w "http=%{http_code}\n" \
  -d '{"base":"main"}' "$API/pulls/49"
python -c "
import json,os;p=json.load(open(os.path.join(os.environ['LW'],'i049A-patch-base.json'),encoding='utf-8'))
print('  agora: base=%s head=%s draft=%s state=%s updated=%s' % (p['base']['ref'],p['head']['sha'][:9],p['draft'],p['state'],p['updated_at']))"
git -C "$R" ls-remote origin refs/heads/codex/ns001-hf-v11-visual-refinement | grep -q "$HEADPINS" \
  || echo "  ALERTA: branch v11 mudou de ponta"

# ---- escrita 2: sair de Draft -----------------------------------------------
export STEP=preflight-2
sleep 3
gate "antes-do-un-draft" || { echo "ABORT: nao prosseguir para un-draft"; exit 7; }
NODE=$(python -c "
import json,os;p=json.load(open(os.path.join(os.environ['LW'],'i049A-pr-preflight-2.json'),encoding='utf-8'));print(p['node_id'])")
DRAFT=$(python -c "
import json,os;p=json.load(open(os.path.join(os.environ['LW'],'i049A-pr-preflight-2.json'),encoding='utf-8'));print('1' if p['draft'] else '0')")
BASEOK=$(python -c "
import json,os;p=json.load(open(os.path.join(os.environ['LW'],'i049A-pr-preflight-2.json'),encoding='utf-8'));print('1' if p['base']['ref']=='main' else '0')")
[ "$BASEOK" = "1" ] || { echo "ABORT: re-target nao consolidou"; exit 7; }
[ "$DRAFT" = "1" ] || { echo "ja esta fora de Draft — nenhuma escrita feita"; exit 0; }
echo "--- markPullRequestReadyForReview ($NODE) $(date -u +%Y-%m-%dT%H:%M:%SZ)"
curl -s -X POST -H "$AU" -H "$AC" -H "$CT" -o "$L/i049A-undraft.json" -w "http=%{http_code}\n" \
  -d "{\"query\":\"mutation(\$id: ID!){ markPullRequestReadyForReview(input:{pullRequestId:\$id}){ pullRequest { id isDraft } } }\",\"variables\":{\"id\":\"$NODE\"}}" \
  https://api.github.com/graphql
cat "$L/i049A-undraft.json"
echo
echo "### fim $(date -u +%Y-%m-%dT%H:%M:%SZ)"

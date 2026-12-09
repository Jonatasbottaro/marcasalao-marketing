"""Merge da PR #62 (consolidacao documental MKT-BACKUP-01B) com gates verificados.

Somente leitura por padrao. Uso --execute para mesclar.
Gates: PR aberta e nao-draft; mergeable true; todos os check-runs completed com
conclusao success/skipped/neutral; main ainda igual a base da PR; head confere com
o SHA publicado esperado.
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
REPO = "Jonatasbottaro/marcasalao-marketing"
PR = "62"
HEAD_ESPERADO = "cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7"
BASE_ESPERADA = "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99"
EXECUTAR = "--execute" in sys.argv
TITULO = "Merge da PR #62 (consolidacao documental final MKT-BACKUP-01B)"


def token():
    p = subprocess.run(["git", "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n",
                       capture_output=True, text=True)
    for l in p.stdout.splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1]
    raise SystemExit("sem token")


TOK = token()


def req(metodo, caminho, corpo=None):
    dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
    r = urllib.request.Request("https://api.github.com" + caminho, data=dados, method=metodo,
                               headers={
                                   "Authorization": "Bearer " + TOK,
                                   "Accept": "application/vnd.github+json",
                                   "X-GitHub-Api-Version": "2022-11-28",
                                   "User-Agent": "mkt-backup-01b",
                                   "Content-Type": "application/json",
                               })
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def git(*a):
    return subprocess.run(["git", "-C", RAIZ, *a], capture_output=True, text=True)


st, pr = req("GET", "/repos/%s/pulls/%s" % (REPO, PR))
head = pr["head"]["sha"]
base_sha = pr["base"]["sha"]
bloqueios = []
print("PR #%s | estado=%s draft=%s mergeable=%s/%s" % (
    PR, pr["state"], pr["draft"], pr.get("mergeable"), pr.get("mergeable_state")))
print("head:", head, "| esperado:", HEAD_ESPERADO)
print("base:", base_sha, "| esperada:", BASE_ESPERADA)
print("commits=%s arquivos=%s +%s -%s" % (pr["commits"], pr["changed_files"],
                                          pr["additions"], pr["deletions"]))

if pr["state"] != "open":
    bloqueios.append("PR nao esta aberta (%s)" % pr["state"])
if pr["draft"]:
    bloqueios.append("PR ainda e draft")
if pr.get("mergeable") is not True:
    bloqueios.append("mergeable != true (%s / %s)" % (pr.get("mergeable"), pr.get("mergeable_state")))
if head != HEAD_ESPERADO:
    bloqueios.append("head divergente do SHA revisado")
if base_sha != BASE_ESPERADA:
    bloqueios.append("base da PR divergente da esperada")

st, runs = req("GET", "/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, head))
# O GitHub acumula check_suites de pushes anteriores na mesma head: a lista crua mistura
# pontas superadas (um "cancelled" antigo nao representa a tentativa vigente). Gate correto =
# ultima tentativa por nome.
por_nome = {}
brutos = [c for c in runs.get("check_runs", []) if c.get("head_sha") == head]
for cr in brutos:
    atual = por_nome.get(cr["name"])
    if atual is None or cr.get("id", 0) > atual.get("id", 0):
        por_nome[cr["name"]] = cr
resumo = []
for nome in sorted(por_nome):
    cr = por_nome[nome]
    status, concl = cr["status"], cr.get("conclusion")
    resumo.append((nome, status, concl))
    if status != "completed":
        bloqueios.append("%s ainda em %s" % (nome, status))
    elif concl not in ("success", "skipped", "neutral"):
        bloqueios.append("%s concluiu como %s" % (nome, concl))

print("\ncheck-runs brutos na head: %d | agrupados por nome: %d" % (
    len([c for c in runs.get("check_runs", []) if c.get("head_sha") == head]), len(resumo)))
print("check-runs (ultima tentativa por nome):")
for nome, status, concl in sorted(resumo):
    print("  %-46s %-12s %s" % (nome, status, concl))

st, main_ref = req("GET", "/repos/%s/git/ref/heads/main" % REPO)
main_atual = main_ref["object"]["sha"]
print("\nmain atual:", main_atual)
if main_atual != base_sha:
    bloqueios.append("base desatualizada: main=%s base=%s" % (main_atual, base_sha))

st, revisoes = req("GET", "/repos/%s/pulls/%s/reviews" % (REPO, PR))
print("revisoes registradas:", len(revisoes) if isinstance(revisoes, list) else revisoes)

print("\nBLOQUEIOS:", bloqueios if bloqueios else "nenhum")
if not EXECUTAR:
    print("\nmodo somente leitura; use --execute para mesclar")
    sys.exit(0 if not bloqueios else 2)
if bloqueios:
    print("merge recusado pelos gates")
    sys.exit(2)

st, resp = req("PUT", "/repos/%s/pulls/%s/merge" % (REPO, PR),
               {"commit_title": TITULO, "merge_method": "merge"})
print("\nmerge HTTP", st, "|", json.dumps(resp, ensure_ascii=False)[:400])

st, pr2 = req("GET", "/repos/%s/pulls/%s" % (REPO, PR))
novo_main = pr2.get("merge_commit_sha")
print("merged:", pr2.get("merged"), "| merged_at:", pr2.get("merged_at"), "| merge_commit_sha:", novo_main)

p = git("ls-remote", "origin", "refs/heads/main")
ls_main = p.stdout.strip()
print("git ls-remote main:", ls_main)
remoto_sha = ls_main.split()[0] if ls_main else ""

f = git("fetch", "origin", "--prune")
print("fetch rc:", f.returncode)

pais = git("rev-list", "--parents", "-n", "1", novo_main).stdout.split()[1:]
tree = git("rev-parse", "%s^{tree}" % novo_main).stdout.strip()
arvore_head = git("rev-parse", "%s^{tree}" % HEAD_ESPERADO).stdout.strip()
stat = git("diff", "--shortstat", BASE_ESPERADA, novo_main).stdout.strip()
nomes = git("diff", "--name-only", BASE_ESPERADA, novo_main).stdout.split()
fora_docs = [n for n in nomes if not n.startswith("docs/")]

print("\npos-merge:")
print("  pais:", pais, "(esperado [%s, %s])" % (BASE_ESPERADA, HEAD_ESPERADO))
print("  tree do merge:", tree, "| tree do head:", arvore_head,
      "| identicas:", tree == arvore_head)
print("  diff base..main:", stat)
print("  arquivos fora de docs/:", fora_docs if fora_docs else "nenhum")

saida = {
    "pr": int(PR),
    "head": head,
    "base": base_sha,
    "checks": [{"nome": n, "status": s, "conclusao": c} for n, s, c in resumo],
    "mergeHttp": st,
    "merged": pr2.get("merged"),
    "mergedAt": pr2.get("merged_at"),
    "mergeCommitSha": novo_main,
    "lsRemoteMain": ls_main,
    "lsRemoteIgualAoMergeCommit": remoto_sha == novo_main,
    "parents": pais,
    "treeMerge": tree,
    "treeHead": arvore_head,
    "arvoresIdenticas": tree == arvore_head,
    "diffShortstat": stat,
    "arquivosForaDocs": fora_docs,
    "mergeMethod": "merge (2 pais, sem squash, sem force)",
}
json.dump(saida, open(os.path.join(LOGS, "34-MERGE-PR62.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("\nevidencia: .workspace/logs/pre-format-backup/34-MERGE-PR62.json")

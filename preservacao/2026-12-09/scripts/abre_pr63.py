"""Abre a PR #63 (fechamento documental da MKT-BACKUP-01B) via API REST do GitHub.

Guardas antes de criar: a branch existe no remoto, a base e a main viva, e o SHA da head
confere com o publicado. O token vem de `git credential fill` e nunca e impresso.
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

RAIZ = r"<RAIZ>"
REPO = "Jonatasbottaro/marcasalao-marketing"
HEAD = "docs/mkt-backup-01b-fechamento"
BASE = "main"
TITULO = "docs(backup): relatorio final da MKT-BACKUP-01B, estado consolidado e pins de pos-merge"
BODY = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pr-body-fechamento.md")
EXECUTAR = "--execute" in sys.argv
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")


def token():
    p = subprocess.run(["git", "credential", "fill"], cwd=RAIZ,
                       input="protocol=https\nhost=github.com\n\n".encode(), capture_output=True)
    for l in p.stdout.decode(errors="replace").splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    raise SystemExit("sem token")


TOK = token()


def req(metodo, caminho, corpo=None):
    dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
    r = urllib.request.Request("https://api.github.com" + caminho, data=dados, method=metodo,
                               headers={"Authorization": "Bearer " + TOK,
                                        "Accept": "application/vnd.github+json",
                                        "X-GitHub-Api-Version": "2022-11-28",
                                        "User-Agent": "mkt-backup-01b",
                                        "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def ref_local(nome):
    """SHA de uma ref no remoto via `git ls-remote` (sem token no caminho da URL)."""
    p = subprocess.run(["git", "-C", RAIZ, "ls-remote", "--heads", "origin", "refs/heads/" + nome],
                       capture_output=True)
    linha = p.stdout.decode(errors="replace").strip()
    return linha.split()[0] if linha else None


main_git = ref_local(BASE)
head_git = ref_local(HEAD)
st, main_ref = req("GET", "/repos/%s/git/ref/heads/%s" % (REPO, BASE))
main_sha = main_ref["object"]["sha"] if st == 200 else None
st2, head_ref = req("GET", "/repos/%s/git/ref/heads/%s" % (REPO, HEAD))
head_sha = head_ref["object"]["sha"] if st2 == 200 else None
print("base main  API/ls-remote:", main_sha, "/", main_git)
print("head       API/ls-remote:", head_sha, "/", head_git)
if not main_sha or not head_sha:
    raise SystemExit("ref ausente; nada criado")
if main_sha != main_git or head_sha != head_git:
    raise SystemExit("divergencia entre API e ls-remote; nada criado")

# Idempotencia: se ja existe uma PR aberta para esta head, nao se cria outra.
st, abertas = req("GET", "/repos/%s/pulls?state=open&per_page=100" % REPO)
ja = [p for p in abertas if isinstance(abertas, list) and p["head"]["sha"] == head_sha]
if ja:
    print("PR ja aberta para esta head:", [(p["number"], p["html_url"]) for p in ja])
    sys.exit(0)

corpo = open(BODY, encoding="utf-8").read()
for marca, valor in (("{{BASE_SHA}}", main_sha), ("{{HEAD_SHA}}", head_sha),
                     ("{{MERGE_MAIN_SHA}}", main_sha)):
    corpo = corpo.replace(marca, valor)
if "{{" in corpo:
    raise SystemExit("marcadores nao resolvidos no corpo da PR")
# Gate de sanitizacao: o corpo vai ao GitHub publico. Caminho de estacao, conta ou token
# vivo no texto = nada criado.
conta = os.path.basename(os.path.expanduser("~"))
if TOK and TOK in corpo:
    raise SystemExit("recusado: o corpo da PR contem o token vivo")
for padrao in ("C:/Users", "C:\\Users", conta):
    if padrao and padrao in corpo:
        raise SystemExit("recusado: o corpo da PR expoe dado da estacao (%s)" % padrao)
print("corpo:", len(corpo), "caracteres | gate de sanitizacao: OK")
if not EXECUTAR:
    print("\nmodo somente leitura; use --execute para abrir a PR")
    sys.exit(0)

st, pr = req("POST", "/repos/%s/pulls" % REPO,
             {"title": TITULO, "head": HEAD, "base": BASE, "body": corpo, "draft": False})
print("HTTP", st)
if st in (201, 200):
    doc = {"numero": pr["number"], "url": pr["html_url"], "head": pr["head"]["sha"],
           "base": pr["base"]["sha"], "criadaEm": pr["created_at"]}
    json.dump(doc, open(os.path.join(LOGS, "60-PR63.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(json.dumps(doc, ensure_ascii=False, indent=2))
else:
    print(str(pr)[:600])

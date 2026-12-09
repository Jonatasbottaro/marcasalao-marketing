"""Constroi o commit da consolidacao por plumbing e publica a branch de documentacao.

Nao usa git add na arvore de trabalho; nao altera HEAD nem indice do checkout principal.
A branch so e publicada depois de escrever a arvore; o push e por SHA e a evidencia e
lida por git ls-remote.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
STAGE = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b")
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
INDEX = os.path.join(TMP, "pub-01b.index")
BASE = "origin/main"
BRANCH = "docs/consolidacao-final-2026-12-09"

env = dict(os.environ)
env["GIT_INDEX_FILE"] = INDEX


def git(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, env=env, **kw)


def git_plain(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, **kw)


if os.path.exists(INDEX):
    os.remove(INDEX)

base_sha = git_plain("rev-parse", BASE).stdout.decode().strip()
r = git("read-tree", base_sha)
if r.returncode != 0:
    raise SystemExit("read-tree falhou: " + r.stderr.decode())

arquivos = []
for raiz, _, fs in os.walk(STAGE):
    for f in fs:
        p = os.path.join(raiz, f)
        arquivos.append((p, os.path.relpath(p, STAGE).replace(os.sep, "/")))
arquivos.sort(key=lambda x: x[1])

entradas = []
for full, dest in arquivos:
    data = open(full, "rb").read()
    h = git_plain("hash-object", "-w", "--path=" + dest, "--stdin", input=data)
    if h.returncode != 0:
        raise SystemExit("hash-object falhou em %s: %s" % (dest, h.stderr.decode()))
    entradas.append(("100644", h.stdout.decode().strip(), dest))

info = "".join("%s %s\t%s\n" % e for e in entradas).encode("utf-8")
upd = subprocess.run(["git", "-C", RAIZ, "update-index", "--index-info"], input=info,
                     capture_output=True, env=env)
if upd.returncode != 0:
    raise SystemExit("update-index falhou: " + upd.stderr.decode())

tree = git("write-tree").stdout.decode().strip()

msg = (
    "docs(backup): consolidacao final MKT-BACKUP-01B, dossie e pacote externo\n"
    "\n"
    "Atualiza os cinco documentos canonicos de continuidade para a main vigente\n"
    "(b8156c7b, merge da PR #61 em 2026-12-09T03:50:59Z) e publica o dossie sanitizado\n"
    "da missao em docs/operacao/MKT-BACKUP-01/.\n"
    "\n"
    "- ESTADO-ATUAL, PROXIMOS-PASSOS e HANDOFF recebem as secoes BK-002 no topo; as\n"
    "  secoes BK-001 e anteriores permanecem intactas como registro de rodada.\n"
    "- MAPA-DOCUMENTAL ganha o adendo 17 com o dossie e as correcoes de contagem.\n"
    "- RESTAURACAO-POS-FORMATACAO passa a listar as 14 refs backup/*, a ponta vigente\n"
    "  da main e a ponta real de feat/r42-presets-comerciais (1b2cdbe).\n"
    "- Nenhum codigo, nenhuma configuracao e nenhum arquivo de ferramenta foi alterado.\n"
    "- Nenhuma secao historica foi reescrita: a contagem de 13 refs da BK-001 era correta\n"
    "  em 08/12/2026 e foi preservada.\n"
)
commit = subprocess.run(["git", "-C", RAIZ, "commit-tree", tree, "-p", base_sha, "-m", msg],
                        capture_output=True, env=env)
if commit.returncode != 0:
    raise SystemExit("commit-tree falhou: " + commit.stderr.decode())
commit_sha = commit.stdout.decode().strip()

# diff contra a base, para conferir o que sera publicado
diff = git_plain("diff", "--stat", base_sha, commit_sha).stdout.decode()
numstat = git_plain("diff", "--numstat", base_sha, commit_sha).stdout.decode().strip().split("\n")
add = sum(int(l.split("\t")[0]) for l in numstat if l and l.split("\t")[0] != "-")
rem = sum(int(l.split("\t")[1]) for l in numstat if l and l.split("\t")[1] != "-")

print("base  :", base_sha)
print("tree  :", tree)
print("commit:", commit_sha)
print("arquivos:", len(entradas), "| +%d / -%d" % (add, rem))
print()
print(diff)

push = git_plain("push", "origin", "%s:refs/heads/%s" % (commit_sha, BRANCH))
print("push rc:", push.returncode)
if push.stderr:
    print("push stderr:", push.stderr.decode().strip()[:600])

ls = git_plain("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("ls-remote:", ls)
publicado = ls.split()[0] if ls else ""
print("CORRESPONDENCIA:", "SINCRONIZADA" if publicado == commit_sha else "DIVERGENTE/VAZIA")

resumo = {
    "baseSha": base_sha,
    "treeSha": tree,
    "commitSha": commit_sha,
    "branch": BRANCH,
    "arquivosPublicados": len(entradas),
    "linhasAdicionadas": add,
    "linhasRemovidas": rem,
    "lsRemote": ls,
    "correspondencia": "SINCRONIZADA" if publicado == commit_sha else "DIVERGENTE",
}
json.dump(resumo, open(os.path.join(TMP, "pub-01b-commit.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

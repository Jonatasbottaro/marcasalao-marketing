"""Publica as evidencias da missao MKT-BACKUP-01B em branch de preservacao remota.

Sanitiza: caminho absoluto da estacao -> <RAIZ>; e-mails -> mascarados (exceto @github.com).
Valida que todo JSON publicado continua parseavel. Nao usa git add; nao toca HEAD/indice.
"""
import hashlib
import json
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
INDEX = os.path.join(TMP, "preservacao-01b.index")
BASE = "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99"
BRANCH = "backup/mkt-backup-01b-2026-12-09"
PREFIX = "preservacao/2026-12-09/logs/pre-format-backup"

env = dict(os.environ)
env["GIT_INDEX_FILE"] = INDEX

VARIANTES = set()
for forma in (RAIZ, RAIZ.replace("\\", "/"), RAIZ.replace("/", "\\")):
    for v in (forma, forma.lower(), forma.upper()):
        VARIANTES.add(v)
VARIANTES = sorted(VARIANTES, key=len, reverse=True)
EMAIL = re.compile(r"([A-Za-z0-9._%+-]{1,})@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def mascarar(m):
    local, dom = m.group(1), m.group(2)
    if dom.lower() == "github.com":
        return m.group(0)
    return (local[:1] if len(local) <= 3 else local[:3]) + "***@" + dom


def sanitizar(t):
    for v in VARIANTES:
        t = t.replace(v, "<RAIZ>")
    return EMAIL.sub(mascarar, t)


def git(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, env=env, **kw)


def git_plain(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, **kw)


if os.path.exists(INDEX):
    os.remove(INDEX)
r = git("read-tree", BASE)
if r.returncode != 0:
    raise SystemExit("read-tree falhou: " + r.stderr.decode())

entradas = []
manifesto = []
problemas = []
for nome in sorted(os.listdir(LOGS)):
    origem = os.path.join(LOGS, nome)
    if not os.path.isfile(origem):
        continue
    bruto = open(origem, "rb").read()
    try:
        texto = bruto.decode("utf-8")
    except UnicodeDecodeError:
        problemas.append("nao-utf8: " + nome)
        continue
    limpo = sanitizar(texto)
    if nome.endswith(".json"):
        try:
            json.loads(limpo)
        except Exception as e:
            problemas.append("json invalido apos sanitizacao: %s (%s)" % (nome, type(e).__name__))
    dados = limpo.encode("utf-8")
    dest = "%s/%s" % (PREFIX, nome)
    h = git_plain("hash-object", "-w", "--path=" + dest, "--stdin", input=dados)
    if h.returncode != 0:
        raise SystemExit("hash-object falhou em %s: %s" % (dest, h.stderr.decode()))
    blob = h.stdout.decode().strip()
    pub = git_plain("cat-file", "blob", blob).stdout
    manifesto.append((hashlib.sha256(pub).hexdigest(), len(pub), nome))
    entradas.append(("100644", blob, dest))

manifesto.sort(key=lambda x: x[2])
linhas = "".join("%s  %d  %s\n" % m for m in manifesto)

leia = """# Preservação MKT-BACKUP-01B — 09/12/2026

Este diretório publica as evidências da missão **MKT-BACKUP-01B** (consolidação final,
pacote externo e decisão de formatação), que não fazem parte da `main`.

- Base desta branch: `main` @ `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99`.
- Origem: `<RAIZ>/.workspace/logs/pre-format-backup/` desta estação.
- **Sanitização aplicada:** caminhos absolutos da estação foram trocados por `<RAIZ>` e endereços
  de e-mail foram mascarados (`joa***@dominio`), exceto `@github.com`. Os originais íntegros
  permanecem no disco da estação e no pacote externo, e **não** estão nesta branch.
- `MANIFESTO.sha256` registra o sha256 e o tamanho dos bytes **efetivamente publicados** (blobs
  do Git, após a normalização de fim de linha do Git), no formato
  `<sha256>  <bytes>  <nome>`.
- Total publicado: %d arquivos.

As evidências não autorizam formatar, publicar, agendar, implantar, mesclar código não homologado
nem reativar automações. Elas são registro de medição.
""" % len(manifesto)

extras = [
    ("preservacao/2026-12-09/MANIFESTO.sha256", linhas.encode("utf-8")),
    ("preservacao/2026-12-09/LEIA-ME.md", leia.encode("utf-8")),
]
for dest, dados in extras:
    tmpf = os.path.join(TMP, "blob-pres.bin")
    open(tmpf, "wb").write(dados)
    h = git_plain("hash-object", "-w", "--path=" + dest, "--", tmpf)
    entradas.append(("100644", h.stdout.decode().strip(), dest))
os.remove(os.path.join(TMP, "blob-pres.bin"))

info = "".join("%s %s\t%s\n" % e for e in entradas).encode("utf-8")
upd = subprocess.run(["git", "-C", RAIZ, "update-index", "--index-info"], input=info,
                     capture_output=True, env=env)
if upd.returncode != 0:
    raise SystemExit("update-index falhou: " + upd.stderr.decode())
tree = git("write-tree").stdout.decode().strip()

msg = (
    "chore(backup): preserva as evidencias da missao MKT-BACKUP-01B\n"
    "\n"
    "Publica os %d artefatos de medicao da missao (inventarios, manifestos, auditorias de\n"
    "seguranca, estado remoto final, bundles, conteudo exclusivo por branch e lacunas do\n"
    "Video Studio), sanitizados: caminhos da estacao viram <RAIZ> e e-mails sao mascarados.\n"
    "\n"
    "Base: main b8156c7b. Nenhum arquivo da main foi alterado; esta branch existe apenas\n"
    "para que as evidencias nao dependam deste computador.\n"
) % len(manifesto)
commit = subprocess.run(["git", "-C", RAIZ, "commit-tree", tree, "-p", BASE, "-m", msg],
                        capture_output=True, env=env)
if commit.returncode != 0:
    raise SystemExit("commit-tree falhou: " + commit.stderr.decode())
commit_sha = commit.stdout.decode().strip()

numstat = git_plain("diff", "--numstat", BASE, commit_sha).stdout.decode().strip().split("\n")
add = sum(int(l.split("\t")[0]) for l in numstat if l and l.split("\t")[0] != "-")
rem = sum(int(l.split("\t")[1]) for l in numstat if l and l.split("\t")[1] != "-")

push = git_plain("push", "origin", "%s:refs/heads/%s" % (commit_sha, BRANCH))
ls = git_plain("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
publicado = ls.split()[0] if ls else ""

resumo = {
    "base": BASE,
    "tree": tree,
    "commit": commit_sha,
    "branch": BRANCH,
    "arquivos": len(entradas),
    "linhasAdicionadas": add,
    "linhasRemovidas": rem,
    "bytesPublicados": sum(m[1] for m in manifesto),
    "pushRc": push.returncode,
    "lsRemote": ls,
    "correspondencia": "SINCRONIZADA" if publicado == commit_sha else "DIVERGENTE",
    "problemas": problemas,
}
print(json.dumps(resumo, ensure_ascii=False, indent=2))
json.dump(resumo, open(os.path.join(LOGS, "32-PRESERVACAO-EVIDENCIAS.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

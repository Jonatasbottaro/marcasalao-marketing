"""Terceiro lote de evidencias da MKT-BACKUP-01B na branch de preservacao.

Mesmo contrato do lote 2 (sanitizar -> hash-object -> write-tree -> gate -> commit-tree ->
fast-forward). Diferencas: o pai e lido vivo do remoto (nunca chumbado) e a mensagem registra o
fechamento da rodada (merge da #62, bundle 3, estado final).
"""
import hashlib
import json
import os
import re
import subprocess
import sys

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip().replace("\\", "/")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
SCRIPTS = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
TMPD = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
INDEX = os.path.join(TMPD, "evid-3.index")
BRANCH = "backup/mkt-backup-01b-2026-12-09"
PREF = "preservacao/2026-12-09"
EXECUTAR = "--execute" in sys.argv
EVIDENCIA = "58-PUBLICACAO-EVIDENCIAS-3.json"
NOTA_FECHAMENTO = os.environ.get("NOTA_FECHAMENTO", "lote de fechamento da rodada B")

env = dict(os.environ)
env["GIT_INDEX_FILE"] = INDEX

VARIANTES = set()
for forma in (RAIZ, RAIZ.replace("\\", "/"), RAIZ.replace("/", "\\")):
    VARIANTES.add(forma); VARIANTES.add(forma.lower()); VARIANTES.add(forma.upper())
VARIANTES = sorted(VARIANTES, key=len, reverse=True)
EMAIL = re.compile(r"([A-Za-z0-9._%+-]{1,})@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")
HOME = os.path.expanduser("~").replace("\\", "/")
RX_HOME = re.compile(r"[A-Za-z]:(?:\\{1,2}|/+)Users(?:\\{1,2}|/+)" +
                     re.escape(os.path.basename(HOME)) + r"[^\"'\s)]*")
RX_USERS_SOLTO = re.compile(r"(?<![A-Za-z0-9])Users(?:\\{1,2}|/+)" +
                            re.escape(os.path.basename(HOME)))


def mascarar(m):
    local, dom = m.group(1), m.group(2)
    if dom.lower() == "github.com":
        return m.group(0)
    return (local[:1] if len(local) <= 3 else local[:3]) + "***@" + dom


def sanitizar(texto):
    for v in VARIANTES:
        texto = texto.replace(v, "<RAIZ>")
    texto = RX_HOME.sub("<HOME>", texto)
    texto = RX_USERS_SOLTO.sub("<HOME>", texto)
    # O nome da conta de <CONTA> e dado pessoal da estacao: sai tambem dos literais que os
    # proprios scripts usam como padrao de busca (a semantica de medicao segue legivel).
    conta_local = os.path.basename(HOME)
    for variante in (conta_local, conta_local.lower(), conta_local.upper(), conta_local.title()):
        texto = texto.replace(variante, "<CONTA>")
    return EMAIL.sub(mascarar, texto)


def git(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, env=env, **kw)


def gitp(*args, **kw):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, **kw)


def blob_para(destino, texto):
    dados = texto.encode("utf-8")
    h = gitp("hash-object", "-w", "--path=" + destino, "--stdin", input=dados)
    if h.returncode != 0:
        raise SystemExit("hash-object falhou em " + destino)
    return h.stdout.decode().strip(), len(dados)


linha = gitp("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
campos = linha.split()
if len(campos) != 2:
    raise SystemExit("branch de preservacao nao encontrada no remoto (%r)" % linha)
PAI = campos[0]
print("pai vivo:", PAI)

itens = []
for nome in sorted(os.listdir(LOGS)):
    origem = os.path.join(LOGS, nome)
    if not os.path.isfile(origem):
        continue
    try:
        texto = sanitizar(open(origem, encoding="utf-8").read())
    except UnicodeDecodeError:
        print("pulando nao-utf8:", nome)
        continue
    dest = "%s/logs/pre-format-backup/%s" % (PREF, nome)
    sha, _ = blob_para(dest, texto)
    itens.append((dest, sha))

_scripts = []
for nome in sorted(os.listdir(SCRIPTS)):
    if not nome.endswith((".py", ".sh")):
        continue
    origem = os.path.join(SCRIPTS, nome)
    if not os.path.isfile(origem):
        continue
    try:
        texto = sanitizar(open(origem, encoding="utf-8").read())
    except UnicodeDecodeError:
        print("pulando script nao-utf8:", nome)
        continue
    _scripts.append((nome, texto))

print("logs a publicar:", len(itens), "| scripts a publicar:", len(_scripts))

if os.path.exists(INDEX):
    os.remove(INDEX)
if git("read-tree", PAI).returncode != 0:
    raise SystemExit("read-tree falhou")


def aplicar(pares):
    info = "".join("100644 %s\t%s\n" % (b, p) for p, b in pares).encode("utf-8")
    if gitp("update-index", "--index-info", input=info, env=env).returncode != 0:
        raise SystemExit("update-index falhou")


aplicar(itens)


def linhas_manifesto(pares):
    saida = []
    for dest, sha in sorted(pares):
        content = gitp("cat-file", "blob", sha).stdout
        saida.append("%s  %d  %s" % (hashlib.sha256(content).hexdigest(), len(content),
                                     os.path.basename(dest)))
    return "\n".join(saida) + "\n"


man_logs = linhas_manifesto(itens)
man_sha = gitp("hash-object", "-w", "--stdin", input=man_logs.encode("utf-8")).stdout.decode().strip()

script_itens = []
for nome, texto in _scripts:
    sha, _ = blob_para("%s/scripts/%s" % (PREF, nome), texto)
    script_itens.append(("%s/scripts/%s" % (PREF, nome), sha))
aplicar(script_itens)
man_scripts = linhas_manifesto(script_itens)
mansha_sha = gitp("hash-object", "-w", "--stdin", input=man_scripts.encode("utf-8")).stdout.decode().strip()

LEIA = open(os.path.join(TMPD, "LEIA-ME-3.md"), encoding="utf-8").read()
leia_sha = gitp("hash-object", "-w", "--stdin", input=LEIA.encode("utf-8")).stdout.decode().strip()
aplicar([("%s/LEIA-ME.md" % PREF, leia_sha),
         ("%s/MANIFESTO.sha256" % PREF, man_sha),
         ("%s/MANIFESTO-SCRIPTS.sha256" % PREF, mansha_sha)])

tree = git("write-tree").stdout.decode().strip()

conta = os.path.basename(HOME)
vazios = []
publicados = [l for l in gitp("ls-tree", "-r", "--name-only", tree).stdout.decode("utf-8", "replace")
              .splitlines() if l.startswith(PREF + "/")]
for f in publicados:
    corpo = gitp("cat-file", "blob", "%s:%s" % (tree, f)).stdout.decode("utf-8", "replace")
    if RX_HOME.search(corpo) or RX_USERS_SOLTO.search(corpo):
        vazios.append((f, "caminho de estacao"))
    if conta.lower() in corpo.lower():
        vazios.append((f, "nome de conta"))
    for m in EMAIL.findall(corpo):
        if m[1].lower() != "github.com" and "***" not in m[0]:
            vazios.append((f, "email cru"))
            break
print("arquivos publicados no subtree:", len(publicados))
if vazios:
    for f, k in vazios[:10]:
        print("  SANITIZACAO INSUFICIENTE:", k, f)
    raise SystemExit("recusado: %d arquivos ainda expõem dados da estação" % len(vazios))
print("gate de sanitizacao: OK")

msg = ("backup(evidencias): fechamento da MKT-BACKUP-01B (%s)\n"
       "\n"
       "Terceiro lote na branch de preservacao. Acrescenta as medices posteriores ao segundo lote:\n"
       "checks por SHA da PR #62, auditoria de seguranca v2, prova de ausencia de credencial viva,\n"
       "pacote externo atualizado, estado final pre-merge, alcancabilidade remota das pontas\n"
       "divergentes e os recibos de merge e de bundle, quando ja existentes.\n"
       "\n"
       "Pai lido vivo do remoto (%s). Nenhum force, nenhuma reescrita, nenhuma exclusao.\n"
       "Este proprio recibo (%s) nao pode estar no commit que o publica: fica no pacote externo."
       % (NOTA_FECHAMENTO, PAI[:12], EVIDENCIA))
commit = git("commit-tree", tree, "-p", PAI, "-m", msg).stdout.decode().strip()
print("tree  :", tree)
print("commit:", commit)
print("\nnovos/mudancas em relacao ao pai:")
print(gitp("diff", "--stat", PAI, commit).stdout.decode()[-900:])

if gitp("merge-base", "--is-ancestor", PAI, commit).returncode != 0:
    raise SystemExit("recusado: nao e fast-forward")
antes = gitp("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("\nremoto antes:", antes)
if not antes.startswith(PAI):
    raise SystemExit("recusado: a branch remota saiu do pai esperado")
if not EXECUTAR:
    print("\nmodo somente leitura; use --execute para publicar")
    sys.exit(0)

push = gitp("push", "origin", "%s:refs/heads/%s" % (commit, BRANCH))
print("push rc:", push.returncode, (push.stderr.decode().strip()[-200:] if push.stderr else ""))
depois = gitp("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("ls-remote depois:", depois)
doc = {"pai": PAI, "tree": tree, "commit": commit, "logs": len(itens),
       "scripts": len(script_itens), "lsRemote": depois,
       "correspondencia": depois.split()[0:1] == [commit]}
json.dump(doc, open(os.path.join(LOGS, EVIDENCIA), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(doc, ensure_ascii=False, indent=2))

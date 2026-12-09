"""Publica o segundo lote de evidencias da MKT-BACKUP-01B na branch de preservacao.

Adiciona sob preservacao/2026-12-09/:
  logs/pre-format-backup/*   (todos os artefatos numerados, inclusive 33..47)
  scripts/*                  (.py e .sh que produziram as medicoes)
  MANIFESTO.sha256           (subtree logs, mesmo contrato ja verificado: nome sem pasta)
  MANIFESTO-SCRIPTS.sha256   (subtree scripts, mesmo formato)
  LEIA-ME.md                 (regenerado)

Sanitiza antes de hash-object: caminho da estacao -> <RAIZ>, e-mails mascarados.
O manifesto e calculado sobre os BLOBS DO GIT, por isso ha duas fases de write-tree.
Fast-forward com guarda de posicao remota; nunca force.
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
INDEX = os.path.join(TMPD, "evid-2.index")
BRANCH = "backup/mkt-backup-01b-2026-12-09"
PAI = "abbdaa7b3ac3fd2e27c5d0bd9edcd2a519ab7c46"
PREF = "preservacao/2026-12-09"
EXECUTAR = "--execute" in sys.argv

env = dict(os.environ)
env["GIT_INDEX_FILE"] = INDEX

VARIANTES = set()
for forma in (RAIZ, RAIZ.replace("\\", "/"), RAIZ.replace("/", "\\")):
    VARIANTES.add(forma); VARIANTES.add(forma.lower()); VARIANTES.add(forma.upper())
VARIANTES = sorted(VARIANTES, key=len, reverse=True)
EMAIL = re.compile(r"([A-Za-z0-9._%+-]{1,})@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")
HOME = os.path.expanduser("~").replace("\\", "/")
# Casa qualquer caminho de estacao: unidade + Users/<conta> + resto, com barra ou
# barra dupla escapada em literal de Python. A conta aparece aqui, entao nao pode
# sobreviver ao sanitizar apenas por nao ser exatamente o RAIZ.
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
    # Primeiro o RAIZ (preserva o significado de "raiz do projeto"); depois o resto
    # da estacao, que nao e RAIZ e ainda exporia a conta de <CONTA> da maquina.
    texto = RX_HOME.sub("<HOME>", texto)
    texto = RX_USERS_SOLTO.sub("<HOME>", texto)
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


itens = []           # (caminho_no_repo, blob_sha)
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

# Manifestos calculados sobre os blobs reais do Git.
def linhas_manifesto(pares):
    saida = []
    for dest, sha in sorted(pares):
        content = gitp("cat-file", "blob", sha).stdout
        saida.append("%s  %d  %s" % (hashlib.sha256(content).hexdigest(), len(content),
                                     os.path.basename(dest)))
    return "\n".join(saida) + "\n"

logs_pairs = [(p, b) for p, b in itens]
man_logs = linhas_manifesto(logs_pairs)
man_sha = gitp("hash-object", "-w", "--stdin", input=man_logs.encode("utf-8")).stdout.decode().strip()

script_itens = []
for nome, texto in _scripts:
    sha, _ = blob_para("%s/scripts/%s" % (PREF, nome), texto)
    script_itens.append(("%s/scripts/%s" % (PREF, nome), sha))
aplicar(script_itens)
man_scripts = linhas_manifesto(script_itens)
mansha_sha = gitp("hash-object", "-w", "--stdin", input=man_scripts.encode("utf-8")).stdout.decode().strip()

LEIA = """# Preservação MKT-BACKUP-01B — 09/12/2026

Este diretório publica as evidências da missão **MKT-BACKUP-01B** (consolidação final,
pacote externo e decisão de formatação), que não fazem parte da `main`.

- Base desta branch: `main` @ `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99`.
- Origem: `<RAIZ>/.workspace/logs/pre-format-backup/` e `<RAIZ>/.workspace/tmp/mktbackup/`
  desta estação.
- **Sanitização aplicada:** caminhos absolutos da estação trocados por `<RAIZ>` e endereços
  de e-mail mascarados (`joa***@dominio`), exceto `@github.com`. Os originais íntegros
  permanecem no disco da estação e no pacote externo, e **não** estão nesta branch.
- `MANIFESTO.sha256` cobre `logs/pre-format-backup/` e `MANIFESTO-SCRIPTS.sha256` cobre
  `scripts/`. Formato de ambos: `<sha256>  <bytes>  <nome-sem-pasta>`, calculado sobre os
  **blobs do Git** (após a normalização de fim de linha), não sobre os arquivos do disco.
- Publicado neste lote: %d arquivos de evidência e %d scripts.
- Os scripts são as ferramentas que produziram as medições; alguns são sondas pontuais de um
  passo específico, e estão aqui por reprodutibilidade, não como código de produção.

Verificar um nome publicado:

```sh
git -C <clone> cat-file blob <ref>:preservacao/2026-12-09/logs/pre-format-backup/<NOME> \\
  | sha256sum
```

As evidências não autorizam formatar, publicar, agendar, implantar, mesclar código não homologado
nem reativar automações. Elas são registro de medição.
""" % (len(itens), len(script_itens))

leia_sha = gitp("hash-object", "-w", "--stdin", input=LEIA.encode("utf-8")).stdout.decode().strip()
aplicar([("%s/LEIA-ME.md" % PREF, leia_sha),
         ("%s/MANIFESTO.sha256" % PREF, man_sha),
         ("%s/MANIFESTO-SCRIPTS.sha256" % PREF, mansha_sha)])

tree = git("write-tree").stdout.decode().strip()

# Gate de sanitizacao: nada do subtree publicado pode reter caminho de estacao,
# nome da conta ou e-mail nao mascado. Se algo escapar, o commit nao acontece.
conta = os.path.basename(HOME)
vazios = []
for f in [l for l in gitp("ls-tree", "-r", "--name-only", tree).stdout.decode("utf-8", "replace")
          .splitlines() if l.startswith(PREF + "/")]:
    corpo = gitp("cat-file", "blob", "%s:%s" % (tree, f)).stdout.decode("utf-8", "replace")
    if RX_HOME.search(corpo) or RX_USERS_SOLTO.search(corpo):
        vazios.append((f, "caminho de estacao"))
    for m in EMAIL.findall(corpo):
        if m[1].lower() != "github.com" and "***" not in m[0]:
            vazios.append((f, "email cru"))
            break
print("arquivos publicados no subtree:", len([l for l in gitp("ls-tree", "-r", "--name-only", tree)
                                              .stdout.decode("utf-8", "replace").splitlines()
                                              if l.startswith(PREF + "/")]))
if vazios:
    for f, k in vazios[:10]:
        print("  SANITIZACAO INSUFICIENTE:", k, f)
    raise SystemExit("recusado: %d arquivos ainda expõem dados da estação" % len(vazios))
print("gate de sanitizacao: OK (nenhum caminho de estacao, conta ou e-mail cru)")

msg = ("backup(evidencias): segundo lote da MKT-BACKUP-01B com as medices de consolidacao\n"
       "\n"
       "Acrescenta os artefatos numerados 33..47 (verificacao do clone de recuperacao, cobertura\n"
       "de bundles, docs na main, paridade de estagio, commits 5..9 da PR #62, auditoria de perdas\n"
       "final) e os %d scripts que produziram as medicoes, antes existentes so no disco da estacao.\n"
       "\n"
       "MANIFESTO.sha256 mantem o contrato ja verificado (nome sem pasta, subtree de logs) e entra\n"
       "MANIFESTO-SCRIPTS.sha256 para a subtree nova. Caminhos da estacao viram <RAIZ> e e-mails\n"
       "sao mascarados antes de qualquer hash-object.\n" % len(_scripts))
commit = git("commit-tree", tree, "-p", PAI, "-m", msg).stdout.decode().strip()
print("tree  :", tree)
print("commit:", commit)
print("\nnovos em relacao ao pai:")
print(gitp("diff", "--stat", PAI, commit).stdout.decode()[-900:])

if gitp("merge-base", "--is-ancestor", PAI, commit).returncode != 0:
    raise SystemExit("recusado: nao e fast-forward")
antes = gitp("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("\nremoto antes:", antes)
if not antes.startswith(PAI):
    raise SystemExit("recusado: a branch remota nao esta no pai esperado")
if not EXECUTAR:
    print("\nmodo somente leitura; use --execute para publicar")
    sys.exit(0)

push = gitp("push", "origin", "%s:refs/heads/%s" % (commit, BRANCH))
print("push rc:", push.returncode, (push.stderr.decode().strip()[-200:] if push.stderr else ""))
depois = gitp("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("ls-remote depois:", depois)
print("CORRESPONDENCIA:", "SINCRONIZADA" if depois.split()[0:1] == [commit] else "DIVERGENTE")
json.dump({"pai": PAI, "tree": tree, "commit": commit, "logs": len(itens),
           "scripts": len(script_itens), "lsRemote": depois},
          open(os.path.join(LOGS, "48-PUBLICACAO-EVIDENCIAS-2.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

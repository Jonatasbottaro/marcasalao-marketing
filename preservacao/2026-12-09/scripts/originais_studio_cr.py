"""Identifica os arquivos cujo bytes originais diferem dos publicados (CR) e preserva os originais."""
import hashlib
import json
import os
import shutil
import subprocess

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
DEST = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09")
PREFIXO = "preservacao/2026-12-08/studio-restante"
BRANCH = "origin/backup/studio-restante-2026-12-08"


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True).stdout


def ler_manifesto(nome):
    bruto = git("show", "%s:%s/%s" % (BRANCH, PREFIXO, nome))
    itens = {}
    for l in bruto.decode("utf-8").splitlines():
        if not l.strip():
            continue
        h, b, p = l.split("  ", 2)
        itens[p] = (h, int(b))
    return itens


git_pub = ler_manifesto("MANIFESTO.sha256")
git_loc = ler_manifesto("MANIFESTO-LOCAL.sha256")

diferentes = sorted(p for p in git_pub if git_pub[p][0] != git_loc.get(p, ("", 0))[0])
print("entradas publicadas:", len(git_pub), "| entradas locais:", len(git_loc))
print("divergentes:", len(diferentes))

linhas = []
destino_dir = os.path.join(DEST, "originais-cr")
os.makedirs(destino_dir, exist_ok=True)
resultado = []
for p in diferentes:
    partes = p.split("/", 1)
    base, rel = partes[0], partes[1]
    if base == "principal":
        origem = os.path.join(RAIZ, ".workspace", "studio", rel.replace("/", os.sep))
    else:
        origem = os.path.join(RAIZ, ".workspace", "worktrees", base, ".workspace", "studio",
                              rel.replace("/", os.sep))
    existe = os.path.isfile(origem)
    item = {"caminhoNoBranch": p, "origemLocal": origem.replace(RAIZ, "<RAIZ>"), "existe": existe}
    if existe:
        dados = open(origem, "rb").read()
        item["bytesOriginais"] = len(dados)
        item["sha256Original"] = hashlib.sha256(dados).hexdigest()
        item["sha256EsperadoManifestoLocal"] = git_loc[p][0]
        item["confereComManifestoLocal"] = item["sha256Original"] == git_loc[p][0]
        item["bytesPublicados"] = git_pub[p][1]
        item["sha256Publicado"] = git_pub[p][0]
        item["identicoSemCR"] = dados.replace(b"\r\n", b"\n") == dados.replace(b"\r\n", b"\n")
        sem_cr = dados.replace(b"\r", b"")
        item["identicoIgnorandoTodoCR"] = hashlib.sha256(sem_cr).hexdigest() == git_pub[p][0]
        destino = os.path.join(destino_dir, "studio-restante", base, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        shutil.copyfile(origem, destino)
        item["destinoNoPacote"] = os.path.relpath(destino, DEST).replace(os.sep, "/")
        linhas.append("%s  %d  %s\n" % (item["sha256Original"], item["bytesOriginais"],
                                         item["destinoNoPacote"]))
    resultado.append(item)
    print(json.dumps(item, ensure_ascii=False, indent=2))

if linhas:
    with open(os.path.join(destino_dir, "MANIFESTO-ORIGINAIS-STUDIO.sha256"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write("".join(sorted(linhas)))

json.dump({"branch": BRANCH, "divergentes": resultado},
          open(os.path.join(LOGS, "31-ORIGINAIS-STUDIO-CR.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("gravado 31-ORIGINAIS-STUDIO-CR.json")

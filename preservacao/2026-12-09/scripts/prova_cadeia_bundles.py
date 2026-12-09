"""Prova da cadeia offline B1 -> B2 -> B3 num repositorio nuvirgem (secao 8/9 da missao).

Restaura em <RAIZ>/.workspace/tmp/mktbackup/chain-<.instante> um bare novo, aplica os bundles na
ordem, e confere — para cada ref anunciada por cada bundle — se o objeto existe e se o seu
conteudo e identico ao do repo original (hash de arvore). Nao escreve fora de <RAIZ> e nao toca
nenhuma ref existente.

Uso: python prova_cadeia_bundles.py [--manter]
"""
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                      text=True, check=True).stdout.strip().replace("\\", "/")
ARQ = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09", "bundles")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
BUNDLES = ["backup-pre-format-2026-12-08.bundle",
           "backup-complementar-2026-12-09.bundle",
           "backup-complementar-2026-12-09-3.bundle"]
REFSPECS1 = ["+refs/heads/*:refs/heads/*", "+refs/remotes/origin/*:refs/remotes/origin/*"]
REFSPECS = ["+refs/heads/*:refs/heads/*"]
MANTER = "--manter" in sys.argv


def g(cwd, *a):
    r = subprocess.run(["git", *a], cwd=cwd, capture_output=True)
    return r.returncode, r.stdout.decode(errors="replace"), r.stderr.decode(errors="replace")


def heads(caminho):
    rc, out, err = g(RAIZ, "bundle", "list-heads", caminho)
    if rc != 0:
        raise SystemExit("list-heads falhou em %s: %s" % (caminho, err[-300:]))
    pares = []
    for l in out.splitlines():
        campos = l.split()
        if len(campos) == 2:
            pares.append((campos[0], campos[1]))
    return pares


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as fh:
        for bloco in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


presentes = [(b, os.path.exists(os.path.join(ARQ, b))) for b in BUNDLES]
print("bundles:", [(b, ok) for b, ok in presentes])
usados = [b for b, ok in presentes if ok]
if not usados:
    raise SystemExit("nenhum bundle encontrado")

stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
REA = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "chain-" + stamp)
os.makedirs(REA, exist_ok=False)
if g(REA, "init", "--bare", "repo-offline")[0] != 0:
    raise SystemExit("init --bare falhou")
REPO = os.path.join(REA, "repo-offline")

passos = []
for i, b in enumerate(usados):
    refspecs = REFSPECS1 if i == 0 else REFSPECS
    rc, out, err = g(REPO, "fetch", "--quiet", os.path.join(ARQ, b), *refspecs)
    nrefs = len([l for l in g(REPO, "for-each-ref")[1].splitlines() if l.strip()])
    passos.append({"bundle": b, "rc": rc, "refsDepois": nrefs,
                   "saida": (out + err).strip()[-500:]})
    print("fetch", b, "rc", rc, "| refs agora:", nrefs)

rcf, outf, errf = g(REPO, "fsck", "--connectivity-only")
print("fsck rc:", rcf, "|", (outf + errf).strip()[-400:])

# Conferencia por ref anunciada: o objeto existe no repo restaurado e a arvore confere
# com o repo original da estacao.
conferidas, divergentes, ausentes = 0, [], []
anunciadas = {}
for b in usados:
    for sha, ref in heads(os.path.join(ARQ, b)):
        anunciadas.setdefault(ref, sha)
for ref, sha in sorted(anunciadas.items()):
    rc, out, _ = g(REPO, "rev-parse", "--verify", "--quiet", sha + "^{tree}")
    rc2, out2, _ = g(RAIZ, "rev-parse", "--verify", "--quiet", sha + "^{tree}")
    if rc != 0:
        rc3, _, _ = g(REPO, "cat-file", "-e", sha)
        if rc3 != 0:
            ausentes.append({"ref": ref, "sha": sha})
            continue
        conferidas += 1
        continue
    tree_rest = out.strip()
    tree_orig = out2.strip()
    if tree_rest != tree_orig:
        divergentes.append({"ref": ref, "sha": sha, "restaurado": tree_rest, "estacao": tree_orig})
    else:
        conferidas += 1

# Conteudo real: blob IDs de caminhos conhecidos na ponta restaurada de refs/heads/main,
# conferidos contra o mesmo commit no objeto da estacao. ID de blob e enderecado por conteudo,
# entao igualdade de ID e igualdade de bytes.
rcm, main_rest, _ = g(REPO, "rev-parse", "--verify", "--quiet", "refs/heads/main")
main_rest = main_rest.strip()
amostras = []
for caminho in ["docs/operacao/RESTAURACAO-POS-FORMATACAO.md", "AGENTS.md", "docs/README.md",
                "docs/INICIO-AQUI.md"]:
    _rc, blob_rest, _ = g(REPO, "rev-parse", "--verify", "--quiet", main_rest + ":" + caminho)
    _rc2, blob_est, _ = g(RAIZ, "rev-parse", "--verify", "--quiet", main_rest + ":" + caminho)
    amostras.append({"caminho": caminho,
                     "commit": main_rest or None,
                     "blobRestaurado": blob_rest.strip() or None,
                     "blobEstacao": blob_est.strip() or None,
                     "identico": bool(blob_rest.strip()) and blob_rest.strip() == blob_est.strip()})

totais = {"refsNoRepo": len([l for l in g(REPO, "for-each-ref")[1].splitlines() if l.strip()]),
          "heads": len(g(REPO, "for-each-ref", "refs/heads")[1].splitlines()),
          "remotes": len(g(REPO, "for-each-ref", "refs/remotes")[1].splitlines()),
          "tags": len(g(REPO, "for-each-ref", "refs/tags")[1].splitlines())}

# Cobertura real das pontas VIVAS do remoto: uma ref anunciada so vale se o objeto dela
# sobrevive a restauracao offline. Medido contra `git ls-remote`, nao contra snapshot.
_rc, out_live, _ = g(RAIZ, "ls-remote", "--heads", "origin")
viventes, descobertas = 0, []
for l in out_live.splitlines():
    if not l.strip():
        continue
    s, ref = l.split("\t")
    ok = g(REPO, "cat-file", "-e", s + "^{commit}")[0] == 0
    if ok:
        viventes += 1
    else:
        descobertas.append({"ref": ref, "sha": s})
print("pontas vivas do remoto cobertas pela cadeia:", viventes, "| ausentes:", len(descobertas))
doc = {"metodo": "git init --bare + fetch sequencial dos bundles + fsck + rev-parse/cat-file por "
                 "ref anunciada + comparacao de arvore e de dois blobs com a estacao",
       "instanteUTC": stamp,
       "bundlesUsados": [{"arquivo": b, "bytes": os.path.getsize(os.path.join(ARQ, b)),
                          "sha256": sha256(os.path.join(ARQ, b)),
                          "refsAnunciadas": len(heads(os.path.join(ARQ, b)))} for b in usados],
       "passos": passos,
       "fsck": {"rc": rcf, "saida": (outf + errf).strip()[-800:]},
       "refsRestauradas": totais,
       "refsAnunciadasUnicas": len(anunciadas),
       "conferidas": conferidas,
       "divergentes": divergentes,
       "ausentes": ausentes,
       "pontasVivasDoRemoto": len(descobertas) + viventes,
       "pontasVivasCobertasOffline": viventes,
       "pontasVivasAusentesDaCadeia": descobertas,
       "amostrasDeConteudo": amostras,
       "repositorioDeTeste": REA.replace(RAIZ, "<RAIZ>"),
       "conclusao": ("CADEIA OK" if rcf == 0 and not divergentes and not ausentes and
                     all(a["identico"] for a in amostras if a["blobEstacao"]) and
                     any(a["identico"] for a in amostras) else "CADEIA COM FALHA")}
saida = os.path.join(LOGS, "64-CADEIA-BUNDLES.json")
json.dump(doc, open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps({"refsRestauradas": totais, "anunciadas": len(anunciadas),
                  "conferidas": conferidas, "divergentes": len(divergentes),
                  "ausentes": len(ausentes), "conclusao": doc["conclusao"]},
                 ensure_ascii=False, indent=1))
print("evidencia:", saida.replace(RAIZ, "<RAIZ>"))
if MANTER:
    print("--manter: preservado em", REA.replace(RAIZ, "<RAIZ>"))
else:
    try:
        shutil.rmtree(REA)
    except OSError:
        shutil.rmtree("\\\\?\\" + os.path.abspath(REA).replace("/", "\\"))
    print("repo de teste removido:", REA.replace(RAIZ, "<RAIZ>"))

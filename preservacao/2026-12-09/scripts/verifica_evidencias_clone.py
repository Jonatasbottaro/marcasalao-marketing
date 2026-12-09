"""Verifica no clone de recuperacao independente que a branch de evidencias publicada
recupera os bytes exatamente como o MANIFESTO.sha256 registra.

So leitura: fetch de refs + cat-file. Nao toca a arvore de trabalho do clone.
"""
import hashlib
import json
import os
import subprocess

CLONE = r"<RAIZ>\.workspace\clones\recuperacao-w"
REF = "backup/mkt-backup-01b-2026-12-09"
PREFIX = "preservacao/2026-12-09"


def g(*args):
    return subprocess.run(["git", "-C", CLONE, *args], capture_output=True)


f = g("fetch", "origin", "+refs/heads/%s:refs/remotes/origin/%s" % (REF, REF))
print("fetch rc:", f.returncode, f.stderr.decode().strip()[:300])

ls = g("ls-remote", "--heads", "origin", "refs/heads/" + REF).stdout.decode().strip()
print("ls-remote:", ls)
rev = g("rev-parse", "refs/remotes/origin/" + REF).stdout.decode().strip()
print("no clone:", rev)
print("corresponde ao remoto:", bool(ls) and ls.split()[0] == rev)

manifesto_blob = g("show", "%s:%s/MANIFESTO.sha256" % ("refs/remotes/origin/" + REF, PREFIX)).stdout
linhas = [l for l in manifesto_blob.decode("utf-8").splitlines() if l.strip()]
print("entradas no manifesto:", len(linhas))

lista = g("ls-tree", "-r", "--name-only", "refs/remotes/origin/" + REF).stdout.decode().split()
publicados = [p for p in lista if p.startswith(PREFIX + "/logs/pre-format-backup/")]
print("arquivos na branch:", len(publicados))

ok = falha = ausente = 0
divergencias = []
for linha in linhas:
    sha, bytes_esperados, nome = linha.rsplit("  ", 2)[0], linha.rsplit("  ", 2)[1], linha.rsplit("  ", 2)[2]
    caminho = "%s/logs/pre-format-backup/%s" % (PREFIX, nome)
    r = g("cat-file", "blob", "refs/remotes/origin/%s:%s" % (REF, caminho))
    if r.returncode != 0:
        ausente += 1
        divergencias.append("AUSENTE " + nome)
        continue
    dados = r.stdout
    if hashlib.sha256(dados).hexdigest() == sha and len(dados) == int(bytes_esperados):
        ok += 1
    else:
        falha += 1
        divergencias.append("DIVERGENTE %s" % nome)

sobram = [p.split("/")[-1] for p in publicados]
faltam_no_manifesto = sorted(set(sobram) - {l.rsplit("  ", 2)[2] for l in linhas})

print()
print("conferidos: %d ok | %d divergentes | %d ausentes" % (ok, falha, ausente))
print("arquivos na branch sem entrada no manifesto:", faltam_no_manifesto)
for d in divergencias[:10]:
    print("  ", d)

json.dump({
    "branch": REF,
    "remoto": ls,
    "clone": rev,
    "corresponde": bool(ls) and ls.split()[0] == rev,
    "entradasManifesto": len(linhas),
    "arquivosNaBranch": len(publicados),
    "ok": ok,
    "divergentes": falha,
    "ausentes": ausente,
    "semEntradaNoManifesto": faltam_no_manifesto,
    "metodo": "git cat-file blob no clone de recuperacao, sha256 recomputado",
}, open(os.path.join(r"<RAIZ>",
                     ".workspace", "logs", "pre-format-backup",
                     "33-VERIFICACAO-EVIDENCIAS-CLONE.json"), "w", encoding="utf-8"),
     ensure_ascii=False, indent=2)

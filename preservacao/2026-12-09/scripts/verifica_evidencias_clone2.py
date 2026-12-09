"""Verifica o segundo lote publicado a partir do CLONE INDEPENDENTE, nao do checkout original.

Secao 5 da missao: a prova de recuperacao nao pode vir do mesmo checkout que originou o
trabalho. Aqui o fetch e feito em .workspace/clones/recuperacao-w e a leitura e por
git cat-file dentro daquele clone.

Confere os dois manifestos publicados:
  preservacao/2026-12-09/MANIFESTO.sha256         -> subtree logs/pre-format-backup/
  preservacao/2026-12-09/MANIFESTO-SCRIPTS.sha256 -> subtree scripts/
Formato: "<sha256>  <bytes>  <nome-sem-pasta>".
Escreve 49-VERIFICACAO-EVIDENCIAS-CLONE-2.json.
"""
import hashlib
import json
import os
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                      text=True, check=True).stdout.strip().replace("\\", "/")
CLONE = os.path.join(RAIZ, ".workspace", "clones", "recuperacao-w")
BRANCH = "backup/mkt-backup-01b-2026-12-09"
REF = "refs/remotes/origin/" + BRANCH
PREF = "preservacao/2026-12-09"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")


def g(*args, cwd=CLONE):
    return subprocess.run(["git", "-C", cwd, *args], capture_output=True)


def txt(b):
    return b.decode("utf-8", "replace")


f = g("fetch", "-q", "origin", "+refs/heads/%s:%s" % (BRANCH, REF))
print("fetch rc:", f.returncode, txt(f.stderr).strip()[-200:])

ls = txt(g("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout).strip()
no_clone = txt(g("rev-parse", REF).stdout).strip()
print("ls-remote:", ls)
print("no clone :", no_clone)
print("parecido :", ls.split()[0] == no_clone)

rel = {
    "MANIFESTO.sha256": PREF + "/logs/pre-format-backup/",
    "MANIFESTO-SCRIPTS.sha256": PREF + "/scripts/",
}
resumo = {}
for nome, prefixo in rel.items():
    q = g("cat-file", "blob", "%s:%s/%s" % (REF, PREF, nome))
    if q.returncode != 0:
        raise SystemExit("manifesto ausente no clone: " + nome)
    bruto = q.stdout
    ok = diverge = ausente = 0
    detalhes = []
    for linha in txt(bruto).splitlines():
        if not linha.strip():
            continue
        esquerda, caminho = linha.rsplit("  ", 1)
        sha_esperado, bytes_esperados = esquerda.rsplit("  ", 1)
        b = g("cat-file", "blob", "%s:%s%s" % (REF, prefixo, caminho))
        if b.returncode != 0:
            ausente += 1
            detalhes.append(["AUSENTE", caminho])
            continue
        real = hashlib.sha256(b.stdout).hexdigest()
        if real == sha_esperado and len(b.stdout) == int(bytes_esperados):
            ok += 1
        else:
            diverge += 1
            detalhes.append(["DIVERGENTE", caminho, len(b.stdout), int(bytes_esperados)])
    resumo[nome] = {"entradas": ok + diverge + ausente, "ok": ok,
                    "divergentes": diverge, "ausentes": ausente, "amostra": detalhes[:5]}
    print("%-28s entradas=%3d ok=%3d divergentes=%d ausentes=%d" %
          (nome, ok + diverge + ausente, ok, diverge, ausente))

tudo = all(v["divergentes"] == 0 and v["ausentes"] == 0 for v in resumo.values())
print("\nVEREDITO:", "RESTAURA E CONFERE PELO CLONE INDEPENDENTE" if tudo else "HA PENDENCIA")
json.dump({"ref": REF, "noClone": no_clone, "lsRemote": ls,
           "manifestos": resumo, "tudoOk": tudo},
          open(os.path.join(LOGS, "49-VERIFICACAO-EVIDENCIAS-CLONE-2.json"), "w",
               encoding="utf-8"), ensure_ascii=False, indent=2)

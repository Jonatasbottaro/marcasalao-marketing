"""Bundle 3: delta offline dos refs que os bundles 1 e 2 ainda nao alcancam.

Exclusoes = uniao das pontas anunciadas por B1 e B2 (tudo que ja tem copia offline).
Inclusoes = refs/heads/* atuais que mudaram desde a captura deles.
Somente leitura alem da criacao do arquivo de bundle.
"""
import datetime
import hashlib
import json
import os
import subprocess
import sys

RAIZ = r"<RAIZ>"
ARQ = os.path.join(RAIZ, ".workspace", "archives", "pacote-externo-2026-12-09", "bundles")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
B1 = os.path.join(ARQ, "backup-pre-format-2026-12-08.bundle")
B2 = os.path.join(ARQ, "backup-complementar-2026-12-09.bundle")
B3 = os.path.join(ARQ, "backup-complementar-2026-12-09-3.bundle")
DESTINOS = [
    "refs/heads/main",
    "refs/heads/docs/consolidacao-final-2026-12-09",
    "refs/heads/docs/mkt-backup-01b-fechamento",
    "refs/heads/backup/mkt-backup-01b-2026-12-09",
]


def g(*a):
    r = subprocess.run(["git", "-C", RAIZ] + list(a), capture_output=True)
    return r.returncode, r.stdout.decode(errors="replace"), r.stderr.decode(errors="replace")


def heads_do_bundle(caminho):
    rc, out, _ = g("bundle", "list-heads", caminho)
    if rc != 0:
        raise SystemExit("list-heads falhou em %s" % caminho)
    return {l.split()[1]: l.split()[0] for l in out.splitlines() if len(l.split()) == 2}


def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as fh:
        for bloco in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


rc, out, _ = g("ls-remote", "origin")
remoto = {}
for l in out.splitlines():
    if l.strip():
        s, ref = l.split("\t")
        remoto[ref] = s

h1 = heads_do_bundle(B1)
h2 = heads_do_bundle(B2)
exclusoes = sorted(set(list(h1.values()) + list(h2.values())))
offline = set(exclusoes)
# Varredura completa: toda ref do remoto cuja ponta nao esta em B1 nem em B2 e um buraco
# offline real. Os DESTINOS conhecidos entram primeiro, por ordem.
prioritarias = [r for r in DESTINOS if r in remoto]
outras = sorted(r for r, s in remoto.items()
                if (r.startswith("refs/heads/") or r.startswith("refs/tags/")) and s not in offline
                and r not in prioritarias)
inclusoes = prioritarias + outras
faltando = [r for r in DESTINOS if r not in remoto]
print("exclusoes (pontas ja offline):", len(exclusoes))
print("incluidas por prioridade:", [(r, remoto[r][:10]) for r in prioritarias])
print("incluidas por varredura:", len(outras))
print("ausentes do remoto:", faltando)
# O bundle so pode anunciar uma ponta cujos objetos existem NESTE repositorio. Sem essa
# conferencia, `bundle create` falha no meio ou - pior - produz um delta que nao restaura nada.
sem_objeto = [r for r in inclusoes if g("cat-file", "-e", remoto[r] + "^{commit}")[0] != 0]
if sem_objeto:
    raise SystemExit("objetos ausentes na estacao (faca `git fetch origin --prune`): %s"
                     % [(r, remoto[r][:10]) for r in sem_objeto])
if not inclusoes:
    raise SystemExit("nenhuma ref a incluir; nada criado")
if os.path.exists(B3):
    print("ATENCAO: bundle 3 ja existe; nao sobrescrevo. Apague por decisao propria se quiser refazer.")
    sys.exit(3)

args = ["bundle", "create", B3] + [remoto[r] + ":" + r for r in inclusoes] + ["^" + s for s in exclusoes]
rc, out, err = g(*args)
print("bundle create rc:", rc)
print((err or out)[-1200:])
if rc != 0 or not os.path.exists(B3):
    raise SystemExit("bundle 3 nao criado")

rcv, outv, errv = g("bundle", "verify", "--quiet", B3)
rcp, outp, _ = g("bundle", "list-heads", B3)
tam = os.path.getsize(B3)
doc = {
    "arquivo": B3.replace(RAIZ, "<RAIZ>"),
    "bytes": tam,
    "sha256": sha256(B3),
    "verifyRc": rcv,
    "verifySaida": (outv + errv).strip()[-800:],
    "refsAnunciadas": [l.strip() for l in outp.splitlines() if l.strip()],
    "exclusoes": len(exclusoes),
    "prereqsNecessarios": sorted(set(h2.values()) - set(h1.values())) ,
    "refs_incluidas": {r: remoto[r] for r in inclusoes},
    "prioritarias": prioritarias, "varredura": outras,
    "capturadoEm": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
}
json.dump(doc, open(os.path.join(LOGS, "57-BUNDLE-3.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps({k: v for k, v in doc.items() if k != "refsAnunciadas"}, ensure_ascii=False, indent=2))

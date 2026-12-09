"""Auditoria de perdas final (secao 31 da missao MKT-BACKUP-01B).

Mede, somente leitura:
  1. pontas de branch locais que diferem do remoto, e se cada uma esta nos bundles;
  2. stashes em cada worktree;
  3. arquivos sujos de cada worktree sujo, comparados byte a byte com os refs
     backup/*-2026-12-08 publicados (tolerante a CRLF).

Escreve .workspace/logs/pre-format-backup/47-AUDITORIA-PERDAS-FINAIS.json.
Nenhum caminho absoluto de estacao entra na saida.
"""
import json
import os
import subprocess

TMP = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(TMP, "..", "..", ".."))
RAIZ = R.replace("\\", "/")
BUNDLES = RAIZ + "/.workspace/archives/pacote-externo-2026-12-09/bundles"
OUT = os.path.join(R, ".workspace", "logs", "pre-format-backup", "47-AUDITORIA-PERDAS-FINAIS.json")


def sh(*args, cwd=None, **kw):
    return subprocess.run(list(args), capture_output=True, cwd=cwd or R, **kw)


def txt(b):
    return b.decode("utf-8", "replace")


tips = []
for nome in sorted(os.listdir(BUNDLES)):
    for l in txt(sh("git", "bundle", "list-heads", BUNDLES + "/" + nome).stdout).splitlines():
        if l.strip():
            tips.append(l.split()[0])

locais = {}
for l in txt(sh("git", "for-each-ref", "--format=%(objectname) %(refname:lstrip=2)",
                "refs/heads").stdout).splitlines():
    if l.strip():
        sha, ref = l.split()
        locais[ref] = sha

remoto = {}
for l in txt(sh("git", "ls-remote", "--heads", "origin").stdout).splitlines():
    sha, ref = l.split()
    remoto[ref.replace("refs/heads/", "")] = sha

divergentes = []
for ref, sha in sorted(locais.items()):
    if remoto.get(ref) == sha:
        continue
    if sha in tips:
        cobertura = "tip exato no bundle"
    elif any(sh("git", "merge-base", "--is-ancestor", sha, t).returncode == 0 for t in tips):
        cobertura = "ancestral de tip no bundle"
    else:
        cobertura = "NAO COBERTO"
    divergentes.append({"branch": ref, "localSha": sha[:12],
                        "remotoSha": (remoto.get(ref) or "AUSENTE")[:12],
                        "cobertaPorBundle": cobertura})

worktrees = [l.split(" ", 1)[1].strip().replace("\\", "/")
             for l in txt(sh("git", "worktree", "list", "--porcelain").stdout).splitlines()
             if l.startswith("worktree ")]

stashes = {}
for w in worktrees:
    q = sh("git", "stash", "list", cwd=w)
    n = len([x for x in txt(q.stdout).splitlines() if x.strip()]) if q.returncode == 0 else -1
    if n:
        stashes[os.path.relpath(w, R).replace("\\", "/")] = n

CAND = {
    "f00c": ["backup/pre-format-2026-12-08", "backup/qoder-continuity-2026-12-08",
             "backup/orphan-i008-2026-12-08", "backup/orphan-i009-2026-12-08"],
    "i041-tree": ["backup/i041-index-2026-12-08", "backup/pre-format-2026-12-08"],
    "n003": ["backup/n003-dirty-2026-12-08", "backup/n003-head-2026-12-08",
             "backup/pre-format-2026-12-08"],
    "r42": ["backup/r42-dirty-2026-12-08", "backup/pre-format-2026-12-08"],
    "hf004": ["backup/hf004-dirty-2026-12-08", "backup/pre-format-2026-12-08"],
    "i001-pr40": ["backup/i001-pr40-dirty-2026-12-08", "backup/pre-format-2026-12-08"],
    "principal": ["backup/main-dirty-2026-12-08", "backup/pre-format-2026-12-08"],
}

sujas = {}
total_pend = 0
for nome, candidatos in CAND.items():
    w = R if nome == "principal" else os.path.join(R, ".workspace", "worktrees", nome)
    if not os.path.isdir(w):
        continue
    caminhos = [l[3:].strip().strip('"')
                for l in txt(sh("git", "status", "--porcelain", cwd=w).stdout).splitlines()
                if l.strip() and not l[3:].strip().endswith("/")]
    refs = [r for r in candidatos
            if sh("git", "rev-parse", "--verify", "refs/heads/" + r).returncode == 0]
    arvore = {r: {x.strip() for x in txt(sh("git", "ls-tree", "-r", "--name-only",
                                           "refs/heads/" + r).stdout).splitlines()} for r in refs}
    identico = difere = ausente = naoarq = 0
    pend = []
    for p in caminhos:
        fp = os.path.join(w, p.replace("/", os.sep))
        if not os.path.isfile(fp):
            naoarq += 1
            continue
        dados = open(fp, "rb").read()
        h = {txt(sh("git", "hash-object", "--stdin", input=dados).stdout).strip(),
             txt(sh("git", "hash-object", "--stdin",
                    input=dados.replace(b"\r\n", b"\n")).stdout).strip()}
        achou = visto = False
        for r in refs:
            if p not in arvore[r]:
                continue
            visto = True
            q = sh("git", "rev-parse", "refs/heads/%s:%s" % (r, p))
            if q.returncode == 0 and txt(q.stdout).strip() in h:
                achou = True
                break
        if achou:
            identico += 1
        elif visto:
            difere += 1
            pend.append(["CONTEUDO DIFERE DOS REFS", p])
        else:
            ausente += 1
            pend.append(["CAMINHO AUSENTE NOS REFS", p])
    chave = "principal" if nome == "principal" else ".workspace/worktrees/" + nome
    suje = {"arquivos": len(caminhos), "identico": identico, "difere": difere,
            "ausente": ausente, "naoSaoArquivos": naoarq, "refsTestados": refs,
            "pendencias": pend[:20]}
    total_pend += difere + ausente
    if caminhos:
        print("%-14s sujos=%3d identico=%3d difere=%2d ausente=%2d" %
              (chave, len(caminhos), identico, difere, ausente))

resumo = {
    "bundlesTipsAnunciados": len(tips),
    "ramaisLocais": len(locais),
    "ramaisRemotos": len(remoto),
    "pontasLocaisDivergentes": divergentes,
    "divergentesNaoCobertas": [d for d in divergentes if d["cobertaPorBundle"] == "NAO COBERTO"],
    "worktrees": len(worktrees),
    "stashesNaoVazios": stashes,
    "sujasPorWorktree": sujas,
    "arquivosSujosNaoPreservados": total_pend,
}
print("\ndivergentes:", len(divergentes), "| nao cobertos:",
      len(resumo["divergentesNaoCobertas"]), "| stash:", stashes or "nenhum",
      "| sujos nao preservados:", total_pend)
json.dump(resumo, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("escrito:", OUT.replace(R + os.sep, "").replace("\\", "/"))

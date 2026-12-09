"""Confere se o estado sujo atual do checkout principal esta preservado no remoto."""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
REFS = [
    "origin/main",
    "origin/backup/main-dirty-2026-12-08",
    "origin/backup/pre-format-2026-12-08",
    "origin/backup/studio-restante-2026-12-08",
    "origin/backup/qoder-continuity-2026-12-08",
    "origin/backup/r42-dirty-2026-12-08",
    "origin/backup/n003-dirty-2026-12-08",
    "origin/backup/i041-index-2026-12-08",
    "origin/backup/hf004-dirty-2026-12-08",
    "origin/backup/i001-pr40-dirty-2026-12-08",
    "origin/docs/restauracao-pos-formatacao-2026-12-08",
]


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True, text=True)


linhas = git("status", "--porcelain").stdout.splitlines()
itens = []
for l in linhas:
    if not l.strip():
        continue
    codigo = l[:2]
    caminho = l[3:].strip().strip('"')
    itens.append((codigo, caminho))

resultado = []
for codigo, caminho in itens:
    p = os.path.join(RAIZ, caminho.replace("/", os.sep))
    entrada = {"codigo": codigo, "caminho": caminho, "existeNoDisco": os.path.exists(p)}
    if os.path.isfile(p):
        h = subprocess.run(["git", "-C", RAIZ, "hash-object", "--path=" + caminho, p],
                           capture_output=True, text=True).stdout.strip()
        entrada["blobSha"] = h
        entrada["bytes"] = os.path.getsize(p)
        encontrado = []
        for ref in REFS:
            r = git("cat-file", "-e", "%s:%s" % (ref, caminho))
            if r.returncode != 0:
                continue
            sha = git("rev-parse", "%s:%s" % (ref, caminho)).stdout.strip()
            if sha == h:
                encontrado.append(ref)
            else:
                entrada.setdefault("mesmoCaminhoOutroConteudo", []).append(ref)
        entrada["preservadoIdenticoEm"] = encontrado
        entrada["preservado"] = bool(encontrado)
    elif os.path.isdir(p):
        entrada["tipo"] = "diretorio"
        arqs = []
        for r, ds, fs in os.walk(p):
            for f in fs:
                arqs.append(os.path.relpath(os.path.join(r, f), RAIZ).replace(os.sep, "/"))
        entrada["arquivos"] = len(arqs)
        naoPreservados = []
        for rel in arqs:
            pa = os.path.join(RAIZ, rel.replace("/", os.sep))
            h = subprocess.run(["git", "-C", RAIZ, "hash-object", "--path=" + rel, pa],
                               capture_output=True, text=True).stdout.strip()
            achou = False
            for ref in REFS:
                r2 = git("cat-file", "-e", "%s:%s" % (ref, rel))
                if r2.returncode == 0 and git("rev-parse", "%s:%s" % (ref, rel)).stdout.strip() == h:
                    achou = True
                    break
            if not achou:
                naoPreservados.append(rel)
        entrada["naoPreservados"] = naoPreservados
        entrada["preservado"] = not naoPreservados
    resultado.append(entrada)

saida = {"refsConsultadas": REFS, "itens": resultado,
         "todosPreservados": all(i.get("preservado") for i in resultado)}
destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "28-ESTADO-SUJO-ATUAL.json")
json.dump(saida, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(saida, ensure_ascii=False, indent=2)[:4000])

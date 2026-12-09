"""Verifica se o conteudo atual de cada worktree suja esta preservado em branch publicada.

Para cada arquivo modificado ou nao rastreado (nao ignorado), calcula o blob git com os
mesmos filtros do git add e confere se esse blob existe na arvore da branch de backup
correspondente. Nao altera nenhum checkout.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
MAPA = {
    "PRINCIPAL": ("backup/main-dirty-2026-12-08", RAIZ),
    "f00c": ("backup/qoder-continuity-2026-12-08", os.path.join(RAIZ, ".workspace", "worktrees", "f00c")),
    "hf004": ("backup/hf004-dirty-2026-12-08", os.path.join(RAIZ, ".workspace", "worktrees", "hf004")),
    "i001-pr40": ("backup/i001-pr40-dirty-2026-12-08", os.path.join(RAIZ, ".workspace", "worktrees", "i001-pr40")),
    "i041-tree": ("backup/i041-index-2026-12-08", os.path.join(RAIZ, ".workspace", "worktrees", "i041-tree")),
    "n003": ("backup/n003-dirty-2026-12-08", os.path.join(RAIZ, ".workspace", "worktrees", "n003")),
    "r42": ("backup/r42-dirty-2026-12-08", os.path.join(RAIZ, ".workspace", "worktrees", "r42")),
}


def git(cwd, *args, **kw):
    return subprocess.run(["git", "-C", cwd, *args], capture_output=True, **kw)


relatorio = {}
for nome, (branch, caminho) in MAPA.items():
    st = git(caminho, "--no-optional-locks", "status", "--porcelain", "-uall")
    linhas = [l for l in st.stdout.decode("utf-8", "replace").splitlines() if l.strip()]
    arquivos = []
    for l in linhas:
        if l.startswith("??"):
            arquivos.append(("naoRastreado", l[3:].strip().strip('"')))
        elif l[:2].strip() and l[:2].strip() != "!!":
            arquivos.append(("modificado", l[3:].strip().strip('"')))
    tree = git(RAIZ, "ls-tree", "-r", branch).stdout.decode("utf-8", "replace")
    blobsBranch = set()
    for l in tree.splitlines():
        meta = l.split("\t", 1)[0].split()
        if len(meta) >= 3:
            blobsBranch.add(meta[2])
    preservados = []
    ausentes = []
    for tipo, rel in arquivos:
        full = os.path.join(caminho, rel.replace("/", os.sep))
        if not os.path.isfile(full):
            ausentes.append({"tipo": tipo, "path": rel, "motivo": "nao_e_arquivo_regular"})
            continue
        data = open(full, "rb").read()
        h = git(RAIZ, "hash-object", "--path=" + rel.replace(os.sep, "/"), "--stdin", input=data)
        if h.returncode != 0:
            ausentes.append({"tipo": tipo, "path": rel, "motivo": "hash-object falhou"})
            continue
        blob = h.stdout.decode().strip()
        if blob in blobsBranch:
            preservados.append({"tipo": tipo, "path": rel, "blob": blob})
        else:
            ausentes.append({"tipo": tipo, "path": rel, "blob": blob, "bytes": len(data)})
    relatorio[nome] = {
        "branch": branch,
        "arquivosConsiderados": len(arquivos),
        "preservados": len(preservados),
        "naoPreservados": ausentes,
    }

destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "18-WORKTREES-SUJAS-PRESERVACAO.json")
json.dump(relatorio, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

for nome, v in relatorio.items():
    print(f"{nome:12s} branch={v['branch']:38s} arquivos={v['arquivosConsiderados']:4d} preservados={v['preservados']:4d} faltando={len(v['naoPreservados'])}")
    for a in v["naoPreservados"][:15]:
        print("      FALTA", a["tipo"], a["path"], a.get("bytes", ""), a.get("motivo", ""))

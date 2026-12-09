"""Compara o inventario local de dados do Video Studio com o que foi publicado na
branch de preservacao, por identidade de blob git (nao por nome de caminho).

Saida: classificacao por base local e por tipo de arquivo, sem imprimir conteudo.
"""
import collections
import hashlib
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
CLONE = os.path.join(RAIZ, ".workspace", "clones", "recuperacao-w")
BR = "origin/backup/pre-format-2026-12-08"
PRE = "preservacao/2026-12-08/studio/"


def git(*args, **kw):
    return subprocess.run(["git", "-C", CLONE, *args], capture_output=True, **kw)


# blobs publicados (sha1 do blob) -> caminho publicado
pub = {}
out = git("ls-tree", "-r", BR, "--", "preservacao/2026-12-08/studio").stdout.decode("utf-8", "replace")
for line in out.splitlines():
    meta, path = line.split("\t", 1)
    sha = meta.split()[2]
    pub.setdefault(sha, []).append(path[len(PRE):])

bases = [os.path.join(RAIZ, ".workspace", "studio")]
wtroot = os.path.join(RAIZ, ".workspace", "worktrees")
for d in sorted(os.listdir(wtroot)):
    p = os.path.join(wtroot, d, ".workspace", "studio")
    if os.path.isdir(p):
        bases.append(p)

TIPOS = {
    ".mp4": "video",
    ".mov": "video",
    ".webm": "video",
    ".png": "imagem",
    ".jpg": "imagem",
    ".jpeg": "imagem",
    ".webp": "imagem",
    ".svg": "imagem",
    ".json": "json",
    ".jsonl": "json",
    ".txt": "texto",
    ".md": "texto",
    ".srt": "legenda",
    ".sqlite": "banco",
    ".log": "log",
    ".html": "html",
    ".js": "codigo",
    ".css": "codigo",
    ".wav": "audio",
    ".mp3": "audio",
    ".zip": "pacote",
}


def tipo_de(rel):
    ext = os.path.splitext(rel)[1].lower()
    if ext in TIPOS:
        return TIPOS[ext]
    return "outro"


resumo = {}
naoPublicados = []
total = 0
for b in bases:
    nome = "principal" if b == bases[0] else os.path.basename(os.path.dirname(os.path.dirname(b)))
    cont = collections.Counter()
    bytesPub = 0
    bytesNao = 0
    for r, ds, fs in os.walk(b):
        for f in fs:
            full = os.path.join(r, f)
            rel = os.path.relpath(full, b).replace(os.sep, "/")
            try:
                data = open(full, "rb").read()
            except OSError:
                continue
            total += 1
            blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            t = tipo_de(rel)
            if blob in pub:
                cont["publicado_" + t] += 1
                bytesPub += len(data)
            else:
                cont["naoPublicado_" + t] += 1
                bytesNao += len(data)
                naoPublicados.append(
                    {
                        "base": nome,
                        "rel": rel,
                        "bytes": len(data),
                        "tipo": t,
                        "sha256": hashlib.sha256(data).hexdigest(),
                    }
                )
    resumo[nome] = {
        "arquivos": sum(v for k, v in cont.items() if k.startswith("publicado_")) + sum(v for k, v in cont.items() if k.startswith("naoPublicado_")),
        "bytesPublicados": bytesPub,
        "bytesNaoPublicados": bytesNao,
        "contagem": dict(cont),
    }

saida = {
    "branch": BR,
    "blobsPublicadosDistintos": len(pub),
    "arquivosLocaisAnalisados": total,
    "resumoPorBase": resumo,
    "naoPublicados": naoPublicados,
}
destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "13-STUDIO-LACUNAS.json")
json.dump(saida, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("arquivos locais analisados:", total)
print("nao publicados:", len(naoPublicados), "bytes:", sum(x["bytes"] for x in naoPublicados))
porTipo = collections.Counter()
bytesTipo = collections.Counter()
for x in naoPublicados:
    porTipo[x["tipo"]] += 1
    bytesTipo[x["tipo"]] += x["bytes"]
for t, n in porTipo.most_common():
    print(f"   {t:10s} {n:6d} arquivos  {bytesTipo[t]:>12,} B")
print("--- por base (nao publicados) ---")
porBase = collections.Counter()
bytesBase = collections.Counter()
for x in naoPublicados:
    porBase[x["base"]] += 1
    bytesBase[x["base"]] += x["bytes"]
for b, n in porBase.most_common():
    print(f"   {b:20s} {n:6d} arquivos  {bytesBase[b]:>12,} B")

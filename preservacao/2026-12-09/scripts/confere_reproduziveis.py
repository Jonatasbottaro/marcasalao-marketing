import hashlib
import os
import subprocess

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()

REFS = [
    "origin/backup/hf004-dirty-2026-12-08",
    "origin/backup/i001-pr40-dirty-2026-12-08",
    "origin/backup/i006-rec41-2026-12-08",
    "origin/backup/i041-index-2026-12-08",
    "origin/backup/main-dirty-2026-12-08",
    "origin/backup/n003-dirty-2026-12-08",
    "origin/backup/n003-head-2026-12-08",
    "origin/backup/orphan-i008-2026-12-08",
    "origin/backup/orphan-i009-2026-12-08",
    "origin/backup/pre-format-2026-12-08",
    "origin/backup/qoder-continuity-2026-12-08",
    "origin/backup/r42-dirty-2026-12-08",
    "origin/backup/sim-i006-compat-2026-12-08",
    "origin/backup/studio-restante-2026-12-08",
    "origin/docs/restauracao-pos-formatacao-2026-12-08",
    "origin/feat/hf-first-01-studio-functional",
    "origin/feat/r42-presets-comerciais",
    "origin/main",
]

publicados = set()
for ref in REFS:
    p = subprocess.run(["git", "-C", RAIZ, "ls-tree", "-r", ref],
                       capture_output=True, text=True, errors="replace")
    for linha in p.stdout.splitlines():
        partes = linha.split(None, 3)
        if len(partes) >= 3 and partes[1] == "blob":
            publicados.add(partes[2])

print("blobs publicados (uniao das 18 refs):", len(publicados))


def blob_sha(dados):
    return hashlib.sha1(("blob %d\0" % len(dados)).encode() + dados).hexdigest()


ALVOS = [
    ".workspace/tmp/hf007/gallery",
    ".workspace/tmp/hf007/ns001-hf-v11",
    ".workspace/tmp/hf005/h264-proof",
    ".workspace/tmp/hf005/cache",
    ".workspace/tmp/hf001/smoke",
    ".workspace/tmp/hf001/smoke-run",
    ".workspace/tmp/op22/diag-out",
    ".workspace/tmp/op22/logs",
    ".workspace/tmp/qoder06/tmp",
    ".workspace/tmp/t017/tmp",
]

for alvo in ALVOS:
    caminho = os.path.join(RAIZ, alvo.replace("/", os.sep))
    if not os.path.isdir(caminho):
        print("\n%s: AUSENTE" % alvo)
        continue
    total = 0
    publicados_local = 0
    nao_publicados = []
    for r, _ds, fs in os.walk(caminho):
        for f in fs:
            fp = os.path.join(r, f)
            try:
                with open(fp, "rb") as fh:
                    dados = fh.read()
            except OSError:
                continue
            total += 1
            if blob_sha(dados) in publicados or blob_sha(dados.replace(b"\r\n", b"\n")) in publicados:
                publicados_local += 1
            else:
                nao_publicados.append((os.path.relpath(fp, RAIZ).replace(os.sep, "/"),
                                       os.path.getsize(fp)))
    bytes_np = sum(b for _p, b in nao_publicados)
    print("\n%s: %d arquivos | %d ja publicados | %d NAO publicados (%d bytes)"
          % (alvo, total, publicados_local, len(nao_publicados), bytes_np))
    for p, b in sorted(nao_publicados, key=lambda x: -x[1])[:12]:
        print("    %12d  %s" % (b, p))

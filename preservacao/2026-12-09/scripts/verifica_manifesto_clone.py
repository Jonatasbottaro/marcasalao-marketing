"""Confere, no clone de recuperacao, cada entrada do MANIFESTO.sha256 da branch de preservacao.

Le o manifesto por plumbing (sem checkout), compara sha256 e tamanho de cada blob
publicado no GitHub com o valor registrado. Nao imprime conteudo de arquivo.
"""
import hashlib
import json
import subprocess
import sys

BRANCH = sys.argv[2] if len(sys.argv) > 2 else "origin/backup/pre-format-2026-12-08"
PREFIX = sys.argv[3] if len(sys.argv) > 3 else "preservacao/2026-12-08/"
REPO = sys.argv[1] if len(sys.argv) > 1 else "."


def git(*args, **kw):
    return subprocess.run(["git", "-C", REPO, *args], capture_output=True, **kw)


manifest = git("show", f"{BRANCH}:{PREFIX}MANIFESTO.sha256").stdout
entries = []
for line in manifest.split(b"\n"):
    if not line.strip():
        continue
    parts = line.split(b"  ", 2)
    if len(parts) != 3:
        entries.append((None, None, line, "LINHA_MALFORMADA"))
        continue
    entries.append((parts[0].decode(), int(parts[1]), parts[2], None))

proc = subprocess.Popen(
    ["git", "-C", REPO, "cat-file", "--batch"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
)

ok = 0
falhas = []
ausentes = []
bytes_lidos = 0
for digest, size, relpath, parse_err in entries:
    if parse_err:
        falhas.append({"path": relpath.decode("utf-8", "replace"), "erro": parse_err})
        continue
    spec = BRANCH + ":" + PREFIX + relpath.decode("utf-8")
    proc.stdin.write(spec.encode("utf-8") + b"\n")
    proc.stdin.flush()
    header = proc.stdout.readline().decode().strip()
    if header.endswith("missing"):
        ausentes.append(relpath.decode("utf-8", "replace"))
        continue
    _sha, _tipo, declared = header.split(" ")
    declared = int(declared)
    data = proc.stdout.read(declared)
    proc.stdout.read(1)  # newline final
    bytes_lidos += declared
    got = hashlib.sha256(data).hexdigest()
    if got == digest and declared == size:
        ok += 1
    else:
        falhas.append(
            {
                "path": relpath.decode("utf-8", "replace"),
                "sha256_esperado": digest,
                "sha256_obtido": got,
                "tamanho_esperado": size,
                "tamanho_obtido": declared,
            }
        )

proc.stdin.close()
proc.wait()

resultado = {
    "branch": BRANCH,
    "prefixo": PREFIX,
    "entradasManifesto": len(entries),
    "conferidasComSucesso": ok,
    "ausentesNaBranch": ausentes,
    "divergencias": falhas,
    "bytesLidos": bytes_lidos,
    "sha256DoManifesto": hashlib.sha256(manifest).hexdigest(),
}
print(json.dumps(resultado, ensure_ascii=False, indent=2))

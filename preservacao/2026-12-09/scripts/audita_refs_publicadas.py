"""Auditoria de padroes sensiveis em todas as refs publicadas relevantes.

Varre por plumbing (sem checkout), deduplicando blobs por SHA. Nunca imprime valores:
apenas padrao, caminho e linha. Saida em JSON.
"""
import collections
import json
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
LIMITE = 4 * 1024 * 1024

PADROES = [
    ("token_github_classico", "alta", re.compile(r"gh[pousr]_[A-Za-z0-9]{16,}")),
    ("token_github_fino", "alta", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("token_slack", "alta", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("chave_aws", "alta", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("chave_privada", "alta", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("jwt", "alta", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("openai_key", "alta", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("authorization_header", "media", re.compile(r"(?i)authorization\s*[:=]\s*\S+")),
    ("cookie_header", "media", re.compile(r"(?i)\bcookie\s*[:=]\s*\S+")),
    ("url_autenticada", "media", re.compile(r"(?i)https?://[^\s\"']*[?&](token|access_token|key|secret|signature)=[^\s\"'&]+")),
    ("atribuicao_segredo", "media", re.compile(r"(?i)\b(api[_-]?key|secret|password|senha|token)\b\s*[:=]\s*[\"']?[A-Za-z0-9_\-]{8,}")),
    ("bearer_solto", "media", re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{12,}")),
    ("email", "baixa", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("caminho_absoluto_estacao", "baixa", re.compile(r"[A-Za-z]:[\\/]{1,2}Users[\\/]{1,2}Usuario|/home/[a-z0-9_]+/")),
]

refs = subprocess.run(
    ["git", "-C", RAIZ, "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin"],
    capture_output=True,
    text=True,
    encoding="utf-8",
).stdout.split()
alvo = [r for r in refs if r.startswith("origin/backup/") or r in (
    "origin/main",
    "origin/docs/restauracao-pos-formatacao-2026-12-08",
    "origin/feat/hf-first-01-studio-functional",
    "origin/feat/r42-presets-comerciais",
)]

vistos = {}
porRef = {}
for ref in alvo:
    out = subprocess.run(
        ["git", "-C", RAIZ, "ls-tree", "-r", "-l", ref],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    ).stdout
    entradas = []
    for l in out.splitlines():
        meta, path = l.split("\t", 1)
        partes = meta.split()
        if len(partes) < 4 or partes[1] != "blob":
            continue
        sha, tamanho = partes[2], int(partes[3])
        if tamanho > LIMITE:
            continue
        entradas.append((sha, tamanho, path))
    porRef[ref] = {"arquivos": len(entradas), "bytes": sum(e[1] for e in entradas)}
    for sha, tamanho, path in entradas:
        vistos.setdefault(sha, []).append((ref, path))

proc = subprocess.Popen(
    ["git", "-C", RAIZ, "cat-file", "--batch"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
)
contagem = collections.Counter()
hitsAlta = []
hitsMedia = []
emails = collections.Counter()
varridos = 0
binarios = 0
for sha, refsDoBlob in vistos.items():
    proc.stdin.write(sha.encode() + b"\n")
    proc.stdin.flush()
    header = proc.stdout.readline().decode().strip()
    if header.endswith("missing"):
        continue
    _s, _t, n = header.split(" ")
    n = int(n)
    data = proc.stdout.read(n)
    proc.stdout.read(1)
    if b"\x00" in data[:4096]:
        binarios += 1
        continue
    varridos += 1
    txt = data.decode("utf-8", "replace")
    ref0, path0 = refsDoBlob[0]
    for nome, sev, rx in PADROES:
        for m in rx.finditer(txt):
            contagem[nome] += 1
            linha = txt.count("\n", 0, m.start()) + 1
            if sev == "alta":
                hitsAlta.append({"ref": ref0, "path": path0, "linha": linha, "padrao": nome, "tamanhoMatch": len(m.group(0))})
            elif sev == "media":
                hitsMedia.append({"ref": ref0, "path": path0, "linha": linha, "padrao": nome, "tamanhoMatch": len(m.group(0))})
            if nome == "email":
                emails[m.group(0).lower()] += 1
proc.stdin.close()
proc.wait()

res = {
    "refsAuditadas": alvo,
    "resumoPorRef": porRef,
    "blobsDistintos": len(vistos),
    "blobsTextoVarridos": varridos,
    "blobsBinariosIgnorados": binarios,
    "contagemPorPadrao": dict(contagem),
    "hitsAltaSeveridade": hitsAlta,
    "hitsMediaSeveridade": hitsMedia,
    "dominiosDeEmail": dict(collections.Counter(e.split("@")[-1] for e in emails)),
    "emailsDistintos": len(emails),
}
destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "19-AUDITORIA-REFS-PUBLICADAS.json")
json.dump(res, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("refs auditadas:", len(alvo))
print("blobs distintos:", len(vistos), "| texto varrido:", varridos, "| binarios:", binarios)
print("contagem por padrao:")
for k, v in contagem.most_common():
    print(f"   {k:28s} {v}")
print("hits alta:", len(hitsAlta), "| hits media:", len(hitsMedia))
print("dominios de email:", dict(collections.Counter(e.split("@")[-1] for e in emails)))

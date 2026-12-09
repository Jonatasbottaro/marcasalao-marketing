"""Confere os arquivos estagiados antes de publicar."""
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
STAGE = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b")
BASE = "origin/main"


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True).stdout


arquivos = []
for r, ds, fs in os.walk(STAGE):
    for f in sorted(fs):
        arquivos.append(os.path.join(r, f))
arquivos.sort()

print("== 1. tamanho original vs estagiado ==")
for p in arquivos:
    rel = os.path.relpath(p, STAGE).replace(os.sep, "/")
    orig = git("cat-file", "-s", "%s:%s" % (BASE, rel))
    print("  %-58s orig %8s  novo %8d" % (rel, orig.decode().strip() or "-", os.path.getsize(p)))

print()
print("== 2. caminho absoluto da estacao (deve ser zero) ==")
variantes = [RAIZ, RAIZ.replace("\\", "/"), RAIZ.replace("/", "\\"),
             RAIZ.lower(), RAIZ.upper(), "C:\\Users", "C:/Users", "c:\\users"]
achou = 0
for p in arquivos:
    t = open(p, encoding="utf-8").read()
    for v in variantes:
        if v in t:
            print("  %s -> %r" % (os.path.relpath(p, STAGE), v))
            achou += 1
print("  ocorrencias:", achou)

print()
print("== 3. e-mails (deve haver so mascarados ou github.com) ==")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
total = 0
for p in arquivos:
    t = open(p, encoding="utf-8").read()
    for m in EMAIL.finditer(t):
        e = m.group(0)
        if "***" in e or e.lower().endswith("@github.com"):
            continue
        print("  %s -> %s" % (os.path.relpath(p, STAGE), e))
        total += 1
print("  e-mails nao mascarados:", total)

print()
print("== 4. glifos CJK / cirilicos (deve ser zero) ==")
GLIFO = re.compile(r"[\u3000-\u9fff\uac00-\ud7af\u0400-\u04ff]")
n = 0
for p in arquivos:
    t = open(p, encoding="utf-8").read()
    for i, linha in enumerate(t.split("\n"), 1):
        if GLIFO.search(linha):
            print("  %s:%d %s" % (os.path.relpath(p, STAGE), i, linha.strip()[:120]))
            n += 1
print("  linhas com glifo:", n)

print()
print("== 5. termos proibidos / sensiveis ==")
TERMOS = ["gho_", "ghp_", "github_pat_", "BEGIN PRIVATE KEY", "BEGIN RSA", "AIza", "sk-",
          "password=", "senha=", "token=", "Bearer "]
for p in arquivos:
    t = open(p, encoding="utf-8").read()
    for termo in TERMOS:
        if termo in t:
            print("  %s -> %r" % (os.path.relpath(p, STAGE), termo))
print("  (fim)")

print()
print("== 6. presenca de <RAIZ> e das secoes BK-002 ==")
for rel in ["docs/contexto/ESTADO-ATUAL.md", "docs/contexto/HANDOFF.md",
            "docs/contexto/PROXIMOS-PASSOS.md", "docs/governanca/MAPA-DOCUMENTAL.md",
            "docs/operacao/RESTAURACAO-POS-FORMATACAO.md"]:
    t = open(os.path.join(STAGE, rel.replace("/", os.sep)), encoding="utf-8").read()
    print("  %-48s BK-002=%s  14refs=%s  b8156c7b=%s" % (
        rel, "BK-002" in t, ("14 refs" in t or "14)" in t or "(14 refs" in t),
        "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99" in t))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Varredura de segredos no conteudo novo do branch de preservacao.

Valida o proprio detector com uma prova positiva sintetica (arquivo temporario fora
da arvore versionada) antes de confiar no resultado negativo.
"""
import os
import re
import sys

WT = "<RAIZ>/.workspace/worktrees/backup-tree"
TMP = "<RAIZ>/.workspace/tmp/mktbackup"

PAT = [
    ("github-token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("aws-access-key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("pem-private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}\b")),
    ("openai-key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("anthropic-key", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}\b")),
    ("generic-assignment", re.compile(
        r"(?i)\b(password|passwd|secret|api[_-]?key|access[_-]?token|auth[_-]?token|token)\b"
        r"\s*[:=]\s*['\"][^'\"\s]{12,}['\"]")),
    ("bearer", re.compile(r"(?i)\bauthorization\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._\-]{16,}")),
    ("url-creds", re.compile(r"[a-zA-Z][a-zA-Z0-9+.\-]*://[^/\s:@]{1,64}:[^/\s@]{1,64}@[^\s/]{1,255}")),
]

files = sys.argv[1:]
if not files:
    print("uso: varre_segredos.py <arquivo...>")
    sys.exit(2)

# --- prova positiva -------------------------------------------------------
ctrl = os.path.join(TMP, "prova-positiva-sintetica.txt")
with open(ctrl, "w", encoding="utf-8") as fh:
    fh.write("token sintetica: ghp_AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\n")
    fh.write("password = \"sinteticapass1234\"\n")
hits = []
for nome, rx in PAT:
    with open(ctrl, encoding="utf-8") as fh:
        if rx.search(fh.read()):
            hits.append(nome)
os.remove(ctrl)
print("PROVA POSITIVA: detectadas", len(hits), "classes ->", ", ".join(hits))
if len(hits) < 2:
    print("SCANNER NAO VALIDADO - interrompo sem declarar limpo")
    sys.exit(1)

# --- varredura real -------------------------------------------------------
total_hits = []
lidos = 0
for f in files:
    p = f if os.path.isabs(f) else os.path.join(WT, f)
    if os.path.isdir(p):
        for root, _d, fs in os.walk(p):
            for x in fs:
                total_hits.append(("DIR", os.path.join(root, x)))
        continue
    try:
        raw = open(p, "rb").read()
    except OSError as e:
        print("  ERRO lendo", p, e)
        sys.exit(1)
    txt = raw.decode("utf-8", "replace")
    lidos += 1
    for nome, rx in PAT:
        for m in rx.finditer(txt):
            line = txt[:m.start()].count("\n") + 1
            total_hits.append((nome, f, line))

print(f"arquivos varridos: {lidos}")
if total_hits:
    print("RESULTADO: OCORRENCIAS ENCONTRADAS")
    for h in total_hits:
        print("  ", h[0], h[1], h[2] if len(h) > 2 else "")
    sys.exit(3)
print("RESULTADO: nenhuma ocorrência (scanner validado pela prova positiva acima)")

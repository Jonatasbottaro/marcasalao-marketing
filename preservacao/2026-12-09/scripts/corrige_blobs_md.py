#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Corrige a geracao de BLOBS.md: separador de milhar so no numero, sonda sem backtick."""
import os
import re
import subprocess

RAIZ = "<RAIZ>"
WT = os.path.join(RAIZ, ".workspace", "worktrees", "backup-tree")
DST = os.path.join(WT, "preservacao", "2026-12-08", "dangling", "blobs")
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
PATH = os.path.join(DST, "BLOBS.md")


def n(v):
    return f"{v:,}".replace(",", ".")


txt = open(PATH, encoding="utf-8").read()
lines = txt.splitlines()

KIND = {"codigo Python": "código Python", "composicao HTML": "composição HTML",
        "dados JSON": "dados JSON"}

out = []
sizes = []
for ln in lines:
    if ln.startswith("| `") and "| nenhum commit em nenhuma ref |" in ln:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        # SHA | Bytes | Tipo | Arquivo | Sonda | Candidato | Historico
        sha = cells[0]
        size = int(cells[1].replace(".", ""))
        sizes.append(size)
        kind = KIND.get(cells[2], cells[2])
        probe = cells[4].strip("`").replace("`", "'").replace("|", "¦")
        cand = cells[5]
        hist = cells[6]
        fname = cells[3]
        out.append(f"| {sha} | {n(size)} | {kind} | {fname} | `{probe}` | {cand} | {hist} |")
    else:
        out.append(ln)

txt2 = "\n".join(out) + "\n"
txt2 = txt2.replace("- total de conteúdo: 568.717 bytes.", f"- total de conteúdo: {n(sum(sizes))} bytes.")
open(PATH, "w", encoding="utf-8", newline="\n").write(txt2)
print("linhas:", len(out), "soma dos bytes:", n(sum(sizes)))
bad = [l for l in out if l.startswith("| `") and "nenhum commit" in l and ("``" in l or l.count("|") != 8)]
print("linhas com aspas/backticks aninhados ou colunas erradas:", len(bad))
for b in bad[:3]:
    print("  ", b[:150])

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""I-009 — resolução dos 2 conflitos documentais da #50 contra a pilha, por chave de linha.

Cada linha de tabela é identificada pelo caminho do documento citado. Assim a união
não duplica linhas que os dois lados reescreveram com palavras diferentes.
"""
import io
import os
import re
import subprocess

R = r"C:/Users/Usuario/Documents/GitHub/marcasalao-marketing"
STACK = "84256f1f095ae5f15b90b57d44c4250580e88108"
PR50_REMOTE = "c8d56105fa56186b917fa1d80e97fb9e17f5ba35"
PR50_LOCAL = "b026efd"
BASE = "823d75198ee367ad5b0da4390677a54ff4daac1c"
OUT = os.path.join(R, ".workspace", "logs", "i009")
ANCHOR = "JOB-PRESO-EM-RUNNING-I005"


def show(ref, path):
    return subprocess.run(["git", "-C", R, "show", f"{ref}:{path}"],
                          capture_output=True, text=True, encoding="utf-8", check=True).stdout


def key_of(line):
    m = re.search(r"`?(docs/[A-Za-z0-9_./-]+|[A-Za-z0-9_.-]+\.md)`?", line)
    return m.group(1) if m else None


def rows(lines):
    d = {}
    for l in lines:
        if l.startswith("|") and key_of(l):
            d.setdefault(key_of(l), []).append(l)
    return d


for path in ("docs/README.md", "docs/governanca/MAPA-DOCUMENTAL.md"):
    ours = show(STACK, path).splitlines()
    theirs = show(PR50_REMOTE, path).splitlines()
    base = show(BASE, path).splitlines()
    ro, rt, rb = rows(ours), rows(theirs), rows(base)

    only_theirs = [k for k in rt if k not in ro]
    both_diff = [k for k in rt if k in ro and rt[k] != ro[k]]
    both_same = [k for k in rt if k in ro and rt[k] == ro[k]]

    print(f"=== {path}")
    print(f"  chaves: pilha={len(ro)} #50={len(rt)} base={len(rb)}")
    print(f"  iguais nos dois lados : {len(both_same)}")
    print(f"  SÓ na #50 (acréscimo real): {only_theirs}")
    print(f"  nos dois, texto diferente : {both_diff}")
    for k in both_diff:
        print(f"    chave {k}")
        for l in rb.get(k, []):
            print(f"      BASE : {l[:130]}")
        for l in ro.get(k, []):
            print(f"      PILHA: {l[:130]}")
        for l in rt.get(k, []):
            print(f"      #50  : {l[:130]}")

    res = list(ours)
    ai = next((i for i, l in enumerate(res) if ANCHOR in l), None)
    extra = [rt[k][0] for k in only_theirs if k in rt]
    if ai is not None and extra:
        res = res[:ai + 1] + extra + res[ai + 1:]
    name = "resolvido-" + os.path.basename(path)
    with io.open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as fh:
        fh.write("\n".join(res) + "\n")
    rrows = rows("\n".join(res).splitlines())
    dup = {k: len(v) for k, v in rrows.items() if len(v) > 1}
    print(f"  -> {name}: {len(res)} linhas | chaves={len(rrows)} | duplicadas={dup}")
    print(f"     marcadores de conflito: {sum(1 for l in res if l.startswith(('<<<<<<<','>>>>>>>','=======','|||||||')))}")
    print()

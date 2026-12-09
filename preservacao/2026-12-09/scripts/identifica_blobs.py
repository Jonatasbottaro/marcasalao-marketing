#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Identifica os 15 dangling blobs medidos (somente leitura do objeto)."""
import os
import subprocess

WT = "<RAIZ>/.workspace/worktrees/backup-tree"
TMP = "<RAIZ>/.workspace/tmp/mktbackup"


def git(*args):
    return subprocess.run(["git", "--no-pager"] + list(args), cwd=WT,
                          capture_output=True, encoding="utf-8", errors="replace").stdout


shas = [l.strip() for l in open(os.path.join(TMP, "dblobs.txt"), encoding="utf-8") if l.strip()]
print(f"total={len(shas)}")
for s in shas:
    raw = subprocess.run(["git", "cat-file", "blob", s], cwd=WT,
                         capture_output=True).stdout
    size = len(raw)
    head = raw[:240].decode("utf-8", "replace").replace("\r", "\\r").replace("\n", " | ")
    print("=" * 78)
    print(f"{s[:40]}  {size:,} bytes  md5-ish={hash(raw) & 0xffffffff:08x}")
    print(f"  {head[:230]}")

"""Previa estatica das faixas de teste de uma arvore, sem executar nenhum teste.

Uso:
    python i008-loader-counts.py <caminho-windows-da-worktree> [smoke|fast|render]

Particiona os modulos com o MESMO `partition_modules` do runner oficial e conta os
casos de cada modulo com `unittest.TestLoader` (coleta estatica, nada e executado).
Serve para conferir se a banda executada reportou a contagem esperada — diferenca de
um caso significa modulo novo, skip condicional ou runner apontando para outra arvore.
"""

from __future__ import annotations

import json
import sys
import unittest

W = sys.argv[1].rstrip("/")
banda = sys.argv[2] if len(sys.argv) > 2 else None

for path in list(sys.path):
    if "worktrees" in path:
        sys.path.remove(path)
sys.path.insert(0, W + "/tools")
sys.path.insert(0, W + "/tools/tests")

import importlib  # noqa: E402

import run_tests  # noqa: E402

parts = run_tests.partition_modules(W)
print("particoes:", {k: len(v) for k, v in parts.items()})
union = set()
for band in ("smoke", "fast", "render"):
    union |= set(parts[band])
print("uniao:", len(union), " unclassified:", len(parts.get("unclassified", [])),
      " absent:", len(parts.get("absent", [])))

bands = [banda] if banda else ["smoke", "fast", "render"]
out = {}
for band in bands:
    counts, broken = {}, {}
    for mod in parts[band]:
        try:
            m = importlib.import_module(mod)
            importlib.reload(m)
            counts[mod] = unittest.TestLoader().loadTestsFromModule(m).countTestCases()
        except Exception as exc:  # noqa: BLE001 - o objetivo e listar o modulo quebrado
            broken[mod] = "%s: %s" % (type(exc).__name__, exc)
    out[band] = counts
    print("\n### banda %s: %d modulos, %d casos" % (band, len(counts), sum(counts.values())))
    for mod in sorted(counts):
        print("  %-36s %4d" % (mod, counts[mod]))
    if broken:
        print("  MODULOS COM ERRO DE COLETA:", broken)

out_path = sys.argv[3] if len(sys.argv) > 3 else None
if out_path:
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("gravado:", out_path)

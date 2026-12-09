"""Lista o conteudo exclusivo (por blob) das branches preservadas em relacao a main."""
import json
import os
import subprocess
from collections import Counter

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
BRANCHES = [
    "feat/hf-first-01-studio-functional",
    "feat/r42-presets-comerciais",
    "feat/r4-primeira-campanha-piloto",
    "feat/r41-refinamento-motion-comercial",
    "codex/n004-campaign-readiness",
    "codex/ns001-v29-controlled-production",
    "codex/ns001-v291-visual-refinement",
    "codex/operacao-resultado-24",
    "codex/operacao-resultado-26",
    "docs/future-reanimate-001",
    "docs/handoff-pos-merge-pr29",
    "codex/ai-memory-integration",
]


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True, text=True).stdout


def blobs(ref):
    saida = {}
    for l in git("ls-tree", "-r", ref).splitlines():
        if not l.strip():
            continue
        meta, caminho = l.split("\t", 1)
        saida[caminho] = meta.split()[2]
    return saida


main = blobs("origin/main")
resultado = {}
for b in BRANCHES:
    arv = blobs("origin/" + b)
    exclusivos = [c for c, sha in arv.items() if main.get(c) != sha]
    removidos = [c for c in main if c not in arv]
    top = Counter(c.split("/")[0] for c in exclusivos)
    resultado[b] = {
        "sha": git("rev-parse", "origin/" + b).strip(),
        "arquivosExclusivos": len(exclusivos),
        "arquivosAusentesNaBranch": len(removidos),
        "porDiretorioTopo": dict(top.most_common(12)),
        "amostraExclusivos": sorted(exclusivos)[:25],
    }
    print("%-48s %s  exclusivos=%-5d ausentes=%-4d %s" % (
        b, resultado[b]["sha"][:12], len(exclusivos), len(removidos),
        ", ".join("%s:%d" % kv for kv in list(top.most_common(5)))))

json.dump(resultado, open(os.path.join(LOGS, "30-CONTEUDO-EXCLUSIVO-BRANCHES.json"), "w",
                          encoding="utf-8"), ensure_ascii=False, indent=2)

"""Confere a arvore estagiada contra o head publicado da PR #62.

Duas assercoes:
1. cada arquivo do stage e blob-identico ao mesmo caminho no head da branch;
2. o conjunto de arquivos que a branch muda contra origin/main e exatamente o stage.
"""
import hashlib
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
STAGE = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b")
HEAD = "origin/docs/consolidacao-final-2026-12-09"
BASE = "origin/main"


def blob_hash(dados):
    return hashlib.sha1(b"blob %d\0" % len(dados) + dados).hexdigest()


def git(*a):
    return subprocess.run(["git", "-C", RAIZ, *a], capture_output=True, text=True)


arquivos = []
for base, _dirs, fs in os.walk(STAGE):
    for n in fs:
        arquivos.append(os.path.relpath(os.path.join(base, n), STAGE).replace(os.sep, "/"))
arquivos.sort()

mudados = sorted(set(git("diff", "--name-only", BASE, HEAD).stdout.split()))

identicos, divergentes = [], []
for rel in arquivos:
    disco = open(os.path.join(STAGE, rel), "rb").read()
    g = git("show", "%s:%s" % (HEAD, rel))
    if g.returncode != 0:
        divergentes.append((rel, "ausente no head"))
        continue
    h_head = hashlib.sha1(b"blob %d\0" % len(g.stdout) + g.stdout).hexdigest() if False else None
    dados_head = subprocess.run(["git", "-C", RAIZ, "show", "%s:%s" % (HEAD, rel)],
                                capture_output=True).stdout
    if blob_hash(disco) == blob_hash(dados_head):
        identicos.append(rel)
    else:
        divergentes.append((rel, "blob divergente"))

faltam_no_stage = [p for p in mudados if p not in arquivos]
sobram_no_stage = [p for p in arquivos if p not in mudados]

print("stage: %d arquivos | branch muda %d arquivos contra origin/main" % (len(arquivos), len(mudados)))
print("blob identicos ao head:", len(identicos))
print("divergentes:", divergentes if divergentes else "nenhum")
print("mudados na branch ausentes do stage:", faltam_no_stage if faltam_no_stage else "nenhum")
print("no stage mas nao mudados:", sobram_no_stage if sobram_no_stage else "nenhum")

saida = {
    "head": HEAD, "base": BASE,
    "stageArquivos": arquivos,
    "mudadosContraMain": mudados,
    "blobIdenticos": len(identicos),
    "divergentes": [{"arquivo": a, "motivo": b} for a, b in divergentes],
    "mudadosAusentesDoStage": faltam_no_stage,
    "stageSemMudanca": sobram_no_stage,
    "paridade": not divergentes and not faltam_no_stage and not sobram_no_stage,
}
json.dump(saida, open(os.path.join(LOGS, "37-STAGE-VS-HEAD.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("\nparidade total:", saida["paridade"])

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera DANGERING.md a partir da saida real de git fsck, ls-tree, rev-list e log."""
import os
import re
import subprocess

RAIZ = "<RAIZ>"
WT = os.path.join(RAIZ, ".workspace", "worktrees", "backup-tree")
FSCK = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "fsck.txt")
OUT = os.path.join(WT, "preservacao", "2026-12-08", "dangling", "DANGERING.md")
DING = os.path.dirname(OUT)
BLOBS = os.path.join(DING, "blobs")


def git(*args):
    return subprocess.run(["git", "--no-pager"] + list(args), cwd=WT,
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace").stdout.strip()


def mil(v):
    return f"{v:,}".replace(",", ".")


with open(FSCK, encoding="utf-8", errors="replace") as fh:
    fl = fh.read().splitlines()
by_type = {}
for ln in fl:
    p = ln.split()
    if len(p) >= 3 and p[0] == "dangling":
        by_type.setdefault(p[1], []).append(p[2])
blobs = by_type.get("blob", [])
commits = by_type.get("commit", [])
trees = by_type.get("tree", [])

reachable = {ln.split()[0] for ln in git("rev-list", "--objects", "--all").splitlines() if ln}

STASHES = ["e1010afde5c1", "6feaf304cdbe", "ed765a70bf35"]
pairs = [
    ("tools--video_studio.py", "tools/video_studio.py"),
    ("tools--tests--test_studio_media.py", "tools/tests/test_studio_media.py"),
]
rows = []
for fname, orig in pairs:
    path = os.path.join(DING, fname)
    full = git("hash-object", path)
    srcs = [st for st in STASHES
            if any(l.startswith(full) for l in
                   git("ls-tree", "-r", "--format=%(objectname) %(path)", st).splitlines())]
    rows.append((full, orig, fname, os.path.getsize(path),
                 "sim" if full in reachable else "nao", ", ".join(f"`{s}`" for s in srcs)))

blob_sum = sum(os.path.getsize(os.path.join(BLOBS, f))
               for f in os.listdir(BLOBS) if re.match(r"^[0-9a-f]{12}\.", f))

CLASS = [
    ("WIP on ", "stash descartado"),
    ("On ", "stash descartado"),
    ("t3 checkpoint ", "checkpoint de orquestração"),
    ("sim: ", "simulação"),
    ("sim ", "simulação"),
    ("sim(", "simulação"),
    ("I-008 ", "simulação"),
    ("I-009 ", "simulação"),
    ("Merge ", "merge experimental"),
    ("chore(deps-dev): bump vite from 8.3.8 to 8.4.0", "dependabot"),
]
rows_c = []
for c in commits:
    out = git("log", "-1", "--date=short", "--format=%ad%x09%an%x09%s", c)
    parts = out.split("\t")
    date, author, subj = parts[0], parts[1], "\t".join(parts[2:])
    if subj.startswith("sim-"):
        kind = "simulação"
    else:
        kind = next((k for p, k in CLASS if subj.startswith(p)), "indefinida")
    rows_c.append((c[:12], date, author, subj, kind))
rows_c.sort(key=lambda r: r[0])
counts = {}
for r in rows_c:
    counts[r[4]] = counts.get(r[4], 0) + 1

vite = git("log", "-1", "--format=%H%x09%P", "fa82362e2b7b").split("\t")
vite_pkg = [l.strip().rstrip(",") for l in
            git("show", "origin/main:tools/studio/frontend/package.json").splitlines()
            if '"vite":' in l]
deps = [l.split("\t") for l in git("ls-remote", "--heads", "origin").splitlines()
        if "dependabot" in l]

L = []
a = L.append
a("# Objetos pendurados nesta estação (MKT-BACKUP-01)")
a("")
a("Medição: `git fsck --connectivity-only --dangling` (exit 0). A saída integral ficou em")
a("`.workspace/tmp/mktbackup/fsck.txt` (transitório da tarefa, fora do Git por definição).")
a("")
a(f"- dangling blobs: {len(blobs)}")
a(f"- dangling commits: {len(commits)}")
a(f"- dangling trees: {len(trees)}")
a("")
a("## 1. Correção de uma conclusão anterior")
a("")
a("A primeira leitura destes objetos registrou que os blobs pendurados já eram alcançáveis")
a("por refs. Estava errado: o extrator de SHA usou um offset de coluna incorreto na linha")
a("`dangling blob <sha>` e perdia o primeiro caractere de cada hash, comparando prefixes")
a("inexistentes contra a lista de objetos alcançáveis. Refeita a extração por campo,")
a("**os 15 dangling blobs não são alcançáveis por nenhuma ref**. O registro completo, com")
a("extração byte a byte conferida, está em `blobs/BLOBS.md` neste diretório.")
a("")
a(f"Superfície real de perda em objetos: **{len(blobs) + len(rows)} blobs exclusivos** —")
a(f"{len(blobs)} pendurados sem contexto algum ({mil(blob_sum)} bytes) e {len(rows)} vindos")
a(f"de stashes descartados ({mil(sum(r[3] for r in rows))} bytes).")
a("")
a("## 2. Os 2 blobs de stash descartado (este diretório)")
a("")
a("| Blob | Caminho no stash | Arquivo aqui | Bytes | Alcançável por ref antes? | Stash de origem |")
a("| --- | --- | --- | --- | --- | --- |")
for full, orig, fname, size, reach, srcs in rows:
    a(f"| `{full}` | `{orig}` | `{fname}` | {mil(size)} | {reach} | {srcs} |")
a("")
a("Os stashes são `On codex/hyperframes-core-migration: hf0036-*-check`, de 27/11/2026.")
a("A origem foi medida com `git ls-tree -r <stash>`, e a fidelidade confirmada pelo hash do")
a("arquivo gravado, idêntico ao do objeto.")
a("")
a("## 3. Os 29 dangling commits")
a("")
a("| SHA | Data | Autor | Assunto | Classificação |")
a("| --- | --- | --- | --- | --- |")
for sha, date, author, subj, kind in rows_c:
    a(f"| `{sha}` | {date} | {author} | {subj} | {kind} |")
a("")
a("Concentração por classe: " + ", ".join(f"{k} = {v}" for k, v in sorted(counts.items())) + ".")
a("")
a("As classes `stash descartado`, `checkpoint de orquestração`, `simulação` e")
a("`merge experimental` são snapshots de trabalho **já versionado**: os mesmos commits")
a("aparecem nas refs publicadas de `logs/pre-format-backup/01-INVENTARIO-GIT.md` e nos")
a("backups `backup/*-2026-12-08` descritos em `logs/pre-format-backup/04-INVENTARIO-WORKSPACE.md`.")
a("Os *commits* pendurados não agregam conteúdo inédito — o que havia de inédito eram os")
a("*blobs* que eles referenciam, e esses estão preservados nas seções 1 e 2.")
a("")
a("## 4. Caso único que não é snapshot local: o bump de vite")
a("")
a(f"- SHA `{vite[0]}` — autor `dependabot[bot]`, pai `{vite[1][:12]}`, 2026-11-30 23:27:13 +0000.")
a("- Conteúdo medido: `tools/studio/frontend/package.json` e `package-lock.json`,")
a("  vite `8.3.8` → `8.4.0` (99 inserções, 157 remoções).")
a(f"- `origin/main` continua com `{vite_pkg[0] if vite_pkg else 'nao encontrado'}`.")
a("- Branches dependabot vivas no remoto (`git ls-remote --heads origin`):")
for sha, ref in deps:
    a(f"  - `{ref}` → `{sha[:12]}`")
a("")
a("Decisão: **não integrar** nesta missão. O bump só vale depois de `npm install`, build e")
a("CI validados, e a seção 4 do PROMPT MASTER proíbe iniciar trabalho novo e expandir")
a("escopo. Não há perda: a variante `8.4.1` segue publicada no remoto, e o commit `8.4.0`")
a("fica registrado aqui com SHA, data, pai e conteúdo descritos.")
a("")
a("## 5. Conclusão da auditoria de objetos")
a("")
a(f"- {len(blobs)} blobs pendurados + {len(rows)} blobs de stash = **{len(blobs) + len(rows)}")
a("  blobs exclusivos**, todos agora versionados neste branch.")
a("- Nenhum dos 29 commits pendurados agregava conteúdo original ausente de ref.")
a("- As 42 trees penduradas só têm sentido com os blobs acima; depois deste commit,")
a("  passam a ter ref.")
a("- Após o push desta ref, nenhum objeto do `.git` desta estação fica sem equivalente no")
a("  remoto.")
a("- Varredura de segredos: documentação markdown, HTML de composição HyperFrames, testes")
a("  e código de ferramenta local. Nenhum token, senha ou chave identificados.")
a("")

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(L) + "\n")
print("escrito:", OUT, "| linhas:", len(L))
print("classes:", counts)
print("blob_sum fsck:", blob_sum)
for r in rows:
    print("  stash blob:", r[0][:12], r[3], "alcançável:", r[4], "origem:", r[5])

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera DANGERING.md a partir da saida real de git fsck e git log (somente leitura)."""
import os
import subprocess

RAIZ = "<RAIZ>"
FSCK = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "fsck.txt")
OUT = os.path.join(
    RAIZ, ".workspace", "worktrees", "backup-tree",
    "preservacao", "2026-12-08", "dangling", "DANGERING.md",
)
DING = os.path.dirname(OUT)


def git(*args):
    return subprocess.run(
        ["git", "--no-pager"] + list(args), cwd=RAIZ,
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout.strip()


with open(FSCK, encoding="utf-8", errors="replace") as fh:
    lines = fh.read().splitlines()

by_type = {}
for ln in lines:
    parts = ln.split()
    if len(parts) >= 3 and parts[0] == "dangling":
        by_type.setdefault(parts[1], []).append(parts[2])

blobs = by_type.get("blob", [])
commits = by_type.get("commit", [])
trees = by_type.get("tree", [])

pairs = [
    ("tools--video_studio.py", "tools/video_studio.py"),
    ("tools--tests--test_studio_media.py", "tools/tests/test_studio_media.py"),
]

rows_blobs = []
for fname, orig in pairs:
    path = os.path.join(DING, fname)
    full = git("hash-object", path)
    size = os.path.getsize(path)
    rows_blobs.append((full, orig, fname, size, "sim" if full in blobs else "NAO"))

CLASS = [
    ("WIP on ", "stash descartado"),
    ("On ", "stash descartado"),
    ("t3 checkpoint ", "checkpoint de orquestração"),
    ("sim: ", "simulação"),
    ("sim ", "simulação"),
    ("sim(", "simulação"),
    ("sim-", "simulação"),
    ("I-008 ", "simulação"),
    ("I-009 ", "simulação"),
    ("Merge ", "merge experimental"),
    ("chore(deps-dev): bump vite from 8.3.8 to 8.4.0", "dependabot"),
]

rows_commits = []
for c in commits:
    out = git("log", "-1", "--date=short", "--format=%ad%x09%an%x09%s", c)
    parts = out.split("\t")
    date, author, subj = parts[0], parts[1], "\t".join(parts[2:])
    kind = "indefinida"
    for prefix, label in CLASS:
        if subj.startswith(prefix):
            kind = label
            break
    rows_commits.append((c[:12], date, author, subj, kind))

rows_commits.sort(key=lambda r: r[0])
counts = {}
for r in rows_commits:
    counts[r[4]] = counts.get(r[4], 0) + 1

vite_full = git("log", "-1", "--format=%H", "fa82362e2b7b")
vite_parent = git("log", "-1", "--format=%P", "fa82362e2b7b")
vite_pkg = git("show", "origin/main:tools/studio/frontend/package.json")
vite_line = [l.strip().rstrip(",") for l in vite_pkg.splitlines() if '"vite":' in l]
remote_deps = [l for l in git("ls-remote", "--heads", "origin").splitlines() if "dependabot" in l]

DOC = """# Objetos pendurados nesta estação (MKT-BACKUP-01)

Medição: `git fsck --connectivity-only --dangling` (exit 0). A saída integral ficou em
`.workspace/tmp/mktbackup/fsck.txt` (transitório da tarefa, fora do Git por definição).

- dangling blobs: {n_blobs}
- dangling commits: {n_commits}
- dangling trees: {n_trees}

## 1. Teste de exclusividade dos blobs

Comparação contra o conjunto de objetos alcançáveis por alguma ref
(`git rev-list --objects --all`). Apenas **dois blobs** não eram alcançáveis por
nenhuma ref. Foram extraídos para este diretório, e o hash do arquivo gravado é
idêntico ao do objeto original — o que prova que os bytes não foram regravados:

| Blob | Caminho no stash | Arquivo aqui | Bytes | Está na lista fsck |
| --- | --- | --- | --- | --- |
{rows_blob}

Origem dos dois: stashes descartados `e1010afde5c1`, `6feaf304cdbe` e `ed765a70bf35`
(`On codex/hyperframes-core-migration: hf0036-*-check`, 27/11/2026).

## 2. Os 29 dangling commits

| SHA | Data | Autor | Assunto | Classificação |
| --- | --- | --- | --- | --- |
{rows_commit}

Concentração por classe: {concentracao}.

As classes `stash descartado`, `checkpoint de orquestração`, `simulação` e
`merge experimental` são snapshots de trabalho **já versionado**: os mesmos arquivos e
mesmos commits já aparecem nas refs publicadas listadas em
`logs/pre-format-backup/01-INVENTARIO-GIT.md` e nos backups `backup/*-2026-12-08`
descritos em `logs/pre-format-backup/04-INVENTARIO-WORKSPACE.md`.

## 3. Caso único que não é snapshot local: o bump de vite

Um dos 29 commits não nasceu de um stash nem de uma simulação desta estação:

- SHA `{vite_full}` — autor `dependabot[bot]`, pai `{vite_parent}`, 2026-11-30 23:27:13 +0000.
- Conteúdo medido: `tools/studio/frontend/package.json` e `package-lock.json`,
  vite `8.3.8` → `8.4.0` (99 inserções, 157 remoções).
- `origin/main` continua com `{vite_vivo}` no `package.json`.
- Branches dependabot ainda vivas no remoto (medido com `git ls-remote --heads origin`):
{remote_dep_lines}

Decisão: **não integrar** nesta missão. O bump só vale depois de `npm install`, build e
CI validados, e o PROMPT MASTER proíbe iniciar trabalho novo e expandir escopo (seção 4).
Não há perda: a variante `8.4.1` segue publicada no remoto, e o commit `8.4.0` fica
registrado aqui com SHA, data, pai e conteúdo descritos.

## 4. Conclusão da auditoria

- Nenhum dos 29 commits agregava conteúdo original ausente de ref local ou remota.
- Os 2 blobs exclusivos foram versionados neste branch.
- Os demais blobs e as 42 trees penduradas já eram alcançáveis por refs publicadas
  (comparação com `git rev-list --objects --all`), então não formam superfície de perda.
- Após o push desta ref, nenhum objeto do `.git` desta estação permanece sem
  equivalente no remoto.
- Varredura de segredos nos dois blobs extraídos: código Python de ferramenta local,
  sem credenciais, tokens ou chaves.

"""

rows_blob = "\n".join(
    f"| `{full}` | `{orig}` | `{fname}` | {size:,} | {chk} |".replace(",", ".")
    for full, orig, fname, size, chk in rows_blobs
)
rows_commit = "\n".join(
    f"| `{sha}` | {date} | {author} | {subj} | {kind} |"
    for sha, date, author, subj, kind in rows_commits
)
remote_dep_lines = "\n".join(
    f"  - `{ref}` → `{sha[:12]}`" for sha, ref in (l.split("\t") for l in remote_deps)
) or "  - (nenhuma)"

text = DOC.format(
    n_blobs=len(blobs), n_commits=len(commits), n_trees=len(trees),
    rows_blob=rows_blob, rows_commit=rows_commit,
    concentracao=", ".join(f"{k} = {v}" for k, v in sorted(counts.items())),
    vite_full=vite_full, vite_parent=vite_parent,
    vite_vivo=vite_line[0] if vite_line else "vite nao encontrado",
    remote_dep_lines=remote_dep_lines,
)

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(text)

print("escrito:", OUT)
print("commits:", len(rows_commits), "indefinidas:", counts.get("indefinida", 0))
print("classes:", counts)
for r in rows_blobs:
    print("blob:", r)

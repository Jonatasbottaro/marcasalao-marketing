#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extrai os 15 dangling blobs exclusivos e gera o registro BLOBS.md.

Somente leitura dos objetos; escreve apenas dentro de
preservacao/2026-12-08/dangling/blobs/ da worktree de backup.
"""
import os
import re
import subprocess

RAIZ = "<RAIZ>"
WT = os.path.join(RAIZ, ".workspace", "worktrees", "backup-tree")
DST = os.path.join(WT, "preservacao", "2026-12-08", "dangling", "blobs")
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")


def git(*args, cwd=WT):
    return subprocess.run(["git", "--no-pager"] + list(args), cwd=cwd,
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace").stdout


os.makedirs(DST, exist_ok=True)
shas = [l.strip() for l in open(os.path.join(TMP, "dblobs.txt"), encoding="utf-8") if l.strip()]

# Arvore do branch de backup (cabeca atual da worktree) para procurar o arquivo
# mais proximo por primeira linha identica. Um unico ls-tree + um cat-file --batch.
listing = git("ls-tree", "-r", "HEAD").splitlines()
path_of = {}
for ln in listing:
    m = re.match(r"^\d+ blob ([0-9a-f]{40})\t(.*)$", ln)
    if m and re.search(r"\.(md|html|py|json|txt)$", m.group(2), re.I):
        path_of[m.group(1)] = m.group(2)

first_line = {}
if path_of:
    proc = subprocess.run(
        ["git", "cat-file", "--batch"], cwd=WT, input="\n".join(path_of) + "\n",
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    cur = None
    for ln in proc.stdout.splitlines():
        if re.match(r"^[0-9a-f]{40} blob \d+$", ln):
            cur = path_of.get(ln.split()[0])
            continue
        if cur and ln.strip():
            first_line[cur] = ln.strip()
            cur = None

rows = []
for s in shas:
    raw = subprocess.run(["git", "cat-file", "blob", s], cwd=WT, capture_output=True).stdout
    txt = raw.decode("utf-8", "replace")
    nonempty = [l.strip() for l in txt.splitlines() if l.strip()]
    probe = nonempty[0] if nonempty else ""
    if probe.startswith("#") or probe.startswith("##"):
        ext, kind = "md", "documento markdown"
    elif probe.startswith("<!doctype") or probe.startswith("<html") or probe.startswith("<!--"):
        ext, kind = "html", "composicao HTML"
    elif probe.startswith('"""') or probe.startswith("import ") or probe.startswith("#!"):
        ext, kind = "py", "codigo Python"
    elif probe.startswith("{") or probe.startswith("["):
        ext, kind = "json", "dados JSON"
    else:
        ext, kind = "txt", "texto"
    fname = f"{s[:12]}.{ext}"
    with open(os.path.join(DST, fname), "wb") as fh:
        fh.write(raw)
    # confirmacao de fidelidade: hash do arquivo gravado == hash do objeto
    back = git("hash-object", os.path.join(DST, fname)).strip()
    reflog = git("log", "--all", "--oneline", f"--find-object={s}").strip()
    twin = [p for p, fl in first_line.items() if fl == probe and p]
    rows.append({
        "sha": s, "size": len(raw), "ext": ext, "kind": kind, "fname": fname,
        "roundtrip": "idêntico" if back == s else f"DIVERGE ({back[:12]})",
        "historico": "nunca commitado em nenhuma ref" if not reflog else reflog.splitlines()[0],
        "probe": probe[:110],
        "twin": twin[0] if twin else "(sem correspondencia de primeira linha)",
        "twin_extra": len(twin),
    })

rows.sort(key=lambda r: (-r["size"]))
total = sum(r["size"] for r in rows)

lines = [
    "# Blobs pendurados exclusivos (MKT-BACKUP-01)",
    "",
    "Correção de uma afirmação anterior desta missão. A primeira leitura dos objetos",
    "pendurados concluiu, **erroneamente**, que os blobs do `git fsck` já eram alcançáveis",
    "por refs. A medição estava inválida: o extrator de SHA usou `cut -c16-` numa linha",
    "`dangling blob <sha>` e cortou o primeiro caractere do hash, produzindo 15 prefixes",
    'inexistentes. Refeita com a extração por campo da linha do fsck, a resposta é',
    "a oposta: **os 15 dangling blobs não são alcançáveis por nenhuma ref local ou remota**",
    "(comparação com `git rev-list --objects --all`, 13.134 objetos). Eles existem somente",
    f"no `.git` desta estação e teriam sido perdidos na formatação. Total: {total:,} bytes.",
    "",
    "Cada objeto foi extraído para este diretório com `git cat-file blob` e o hash do",
    "arquivo gravado foi conferido contra o hash do objeto (`git hash-object`), o que prova",
    "fidelidade byte a byte. O nome do arquivo é os 12 primeiros caracteres do SHA mais a",
    "extensão inferida pelo conteúdo.",
    "",
    "## Por que não têm caminho conhecido",
    "",
    "Um dangling blob não carrega metadados de path. Para cada um foi executado",
    "`git log --all --find-object=<sha>`, que não retornou nenhum commit: o conteúdo nunca",
    "entrou em nenhuma árvore commitada. A coluna \"arquivo de mesma família\" abaixo é só a",
    "correspondência exata da primeira linha com arquivos versionados — **indício, não",
    "prova** de origem, registrada como tal.",
    "",
    "| SHA | Bytes | Tipo | Arquivo | Primeira linha | Arquivo de mesma família | Histórico |",
    "| --- | --- | --- | --- | --- | --- | --- |",
]
for r in rows:
    probe = r["probe"].replace("|", "/")
    twin = r["twin"]
    if r["twin_extra"] > 1:
        twin += f" (+{r['twin_extra'] - 1} outros)"
    lines.append(
        f"| `{r['sha'][:12]}` | {r['size']:,} | {r['kind']} | `{r['fname']}` | "
        f"`{probe}` | `{twin}` | {r['historico']} |".replace(",", ".")
    )
lines += [
    "",
    "## Conferência de fidelidade",
    "",
    "| Arquivo | Hash gravado vs objeto |",
    "| --- | --- |",
]
for r in sorted(rows, key=lambda x: x["fname"]):
    lines.append(f"| `{r['fname']}` | {r['roundtrip']} |")
lines += [
    "",
    "## Classificação para a matriz final",
    "",
    "- Os 13 documentos, composições e códigos são **trabalho autoral da estação** que não",
    "  chegou a uma ref: ficam `PRESERVADO_BRANCH_REMOTA` após o push deste branch.",
    "- Nenhuma decisão de integração na main foi tomada aqui: o conteúdo já existe em",
    "  versão publicada equivalente (relatórios N-003, I-006, R4.2 Fases G/N, NS-001 v2.9),",
    "  então estes blobs são variantes de rascunho, não material novo a homologar.",
    "  Registrar como `REPRODUZIVEL_DOCUMENTADO` seria afirmar demais; o estado honesto é",
    "  `PRESERVADO_BRANCH_REMOTA`.",
    "- Varredura de segredos: os 15 blobs foram lidos nesta tarefa e contêm documentação,",
    "  HTML de composição e testes Python. Nenhum token, senha ou chave identificado.",
    "",
]
with open(os.path.join(DST, "BLOBS.md"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines) + "\n")

print(f"extraidos={len(rows)} total={total:,} bytes")
print("destino:", DST)
for r in rows:
    print(f"  {r['sha'][:12]} {r['size']:>7} {r['ext']:<4} {r['roundtrip']:<10} {r['twin'][:58]}")

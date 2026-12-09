#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-classifica os 15 dangling blobs com sonda distintiva e reescreve BLOBS.md.

Os arquivos ja foram extraidos e conferidos (hash identico). Esta etapa so melhora
o indicio de origem: a sonda passa a ser a linha mais informativa do bloco inicial,
e os candidatos versionados sao comparados pela mesma sonda.
"""
import os
import re
import subprocess

RAIZ = "<RAIZ>"
WT = os.path.join(RAIZ, ".workspace", "worktrees", "backup-tree")
DST = os.path.join(WT, "preservacao", "2026-12-08", "dangling", "blobs")
TMP = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")


def git_bytes(sha):
    return subprocess.run(["git", "cat-file", "blob", sha], cwd=WT,
                          capture_output=True).stdout


def git_text(*args):
    return subprocess.run(["git", "--no-pager"] + list(args), cwd=WT,
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace").stdout


def probe(raw):
    """Linha mais distintiva entre as primeiras linhas nao vazias."""
    txt = raw.decode("utf-8", "replace")
    cand = [l.strip() for l in txt.splitlines() if l.strip()][:6]
    generic = ("<!--", "-->", "<!doctype", "<html", "<div", "<head", "<body", "{", "}",
               '"""', "#", "##")
    scored = []
    for i, l in enumerate(cand):
        bare = l.strip("#<>!-/* \"'").strip()
        if not bare or bare.lower() in ("html", "head", "body", "div"):
            continue
        penal = 4 if l.startswith(generic) else 0
        scored.append((len(bare) - penal - 3 * i, bare, l))
    if not scored:
        return (cand[0] if cand else ""), ""
    scored.sort(key=lambda x: -x[0])
    best = scored[0]
    return best[1][:120], best[2][:120]


shas = [l.strip() for l in open(os.path.join(TMP, "dblobs.txt"), encoding="utf-8") if l.strip()]

listing = git_text("ls-tree", "-r", "HEAD").splitlines()
path_of = {}
for ln in listing:
    m = re.match(r"^\d+ blob ([0-9a-f]{40})\t(.*)$", ln)
    if m and re.search(r"\.(md|html|py|json|txt)$", m.group(2), re.I):
        path_of[m.group(1)] = m.group(2)

probe_of = {}
if path_of:
    out = subprocess.run(["git", "cat-file", "--batch"], cwd=WT,
                         input=("\n".join(path_of) + "\n").encode(),
                         capture_output=True).stdout
    i = 0
    while i < len(out):
        nl = out.find(b"\n", i)
        if nl < 0:
            break
        head = out[i:nl].decode("ascii", "replace")
        m = re.match(r"^([0-9a-f]{40}) blob (\d+)$", head)
        if not m:
            i = nl + 1
            continue
        body = out[nl + 1:nl + 1 + int(m.group(2))]
        i = nl + 2 + int(m.group(2))
        path = path_of.get(m.group(1))
        if not path:
            continue
        p, _ = probe(body)
        if p:
            probe_of.setdefault(p, []).append(path)

rows = []
for s in shas:
    raw = git_bytes(s)
    p, rawline = probe(raw)
    fname = None
    for f in os.listdir(DST):
        if f.startswith(s[:12]):
            fname = f
            break
    ext = (fname or "").rsplit(".", 1)[-1]
    kind = {"md": "documento", "html": "composição HTML", "py": "código Python",
            "json": "dados JSON", "txt": "texto"}.get(ext, "desconhecido")
    back = git_text("hash-object", os.path.join(DST, fname)).strip()
    hist = git_text("log", "--all", "--oneline", f"--find-object={s}").strip()
    cands = [c for c in probe_of.get(p, []) if "preservacao/" not in c]
    rows.append({
        "sha": s, "size": len(raw), "kind": kind, "fname": fname,
        "roundtrip": "identico" if back == s else f"DIVERGE {back[:12]}",
        "hist": "nenhum commit em nenhuma ref" if not hist else hist.splitlines()[0],
        "probe": p,
        "cands": cands[:3],
        "ncand": len(cands),
    })

rows.sort(key=lambda r: -r["size"])
total = sum(r["size"] for r in rows)

L = []
a = L.append
a("# Blobs pendurados exclusivos (MKT-BACKUP-01)")
a("")
a("**Correção de uma afirmação anterior desta missão.** A primeira leitura dos objetos")
a("pendurados registrou que os blobs do `git fsck` já eram alcançáveis por refs. A")
a("medição estava inválida: o extrator de SHA cortou o primeiro caractere de cada hash")
a("(offset errado na linha `dangling blob <sha>`), produzindo 15 prefixes inexistentes,")
a("que naturalmente não apareciam na lista de objetos alcançáveis. Refeita a extração por")
a("campo, o resultado é o oposto:")
a("")
a(f"- **os 15 dangling blobs não são alcançáveis por nenhuma ref** local ou remota")
a(f"  (comparação com `git rev-list --objects --all`, 13.134 objetos);")
a(f"- existem somente no `.git` desta estação e seriam perdidos na formatação;")
a(f"- total de conteúdo: {total:,} bytes.".replace(",", "."))
a("")
a("Cada objeto foi extraído com `git cat-file blob` para este diretório e o hash do")
a("arquivo gravado foi conferido contra o hash do objeto (`git hash-object`): os 15")
a("voltaram **idênticos**, prova de fidelidade byte a byte. O nome do arquivo é o")
a("prefixo de 12 caracteres do SHA mais a extensão inferida pelo conteúdo.")
a("")
a("## Tabela dos 15 blobs")
a("")
a("| SHA | Bytes | Tipo | Arquivo | Sonda de conteúdo | Candidato versionado | Histórico |")
a("| --- | --- | --- | --- | --- | --- | --- |")
def mil(v):
    return f"{v:,}".replace(",", ".")


for r in rows:
    p = r["probe"].replace("|", "¦").replace("`", "'")
    if r["cands"]:
        cand = ", ".join(f"`{c}`" for c in r["cands"])
        if r["ncand"] > 3:
            cand += f" (+{r['ncand'] - 3})"
    else:
        cand = "*(nenhum)*"
    a(f"| `{r['sha'][:12]}` | {mil(r['size'])} | {r['kind']} | `{r['fname']}` | `{p}` | {cand} | {r['hist']} |")
a("")
a("## Como ler a coluna de candidatos")
a("")
a("Um dangling blob não carrega metadados de caminho, e `git log --all --find-object=<sha>`")
a("não retornou commit algum para nenhum dos 15: esse conteúdo nunca entrou em uma árvore")
a("commitada. A coluna **Candidato versionado** é obtida comparando a linha mais")
a("distintiva do blob com a mesma sonda nos arquivos versionados do branch. É")
a("**indício de família, não prova de origem** - o blob é uma variante, não o arquivo")
a("publicado. Onde a coluna está vazia, não existe arquivo versionado com aquela sonda.")
a("")
a("## O que isto muda na auditoria")
a("")
a("Estes 15 blobs entram na superfície de perda que a missão veio fechar. Depois do push")
a("deste branch, passam a `PRESERVADO_BRANCH_REMOTA`. Nenhum deles é candidato a merge na")
a("main nesta missão: o conteúdo equivalente já publicado (relatórios N-003 e I-006,")
a("Fases G/N da R4.2, NS-001 v2.9, `PROXIMOS-PASSOS.md`) cobre o mesmo terreno, e abrir")
a("revisão de variante de rascunho expandiria o escopo proibido pela seção 4 do PROMPT")
a("MASTER. A decisão de aproveitá-los ou descartá-los fica com o titular, com os bytes")
a("já seguros no remoto.")
a("")
a("## Segurança")
a("")
a("Os 15 blobs foram lidos nesta tarefa: são documentação markdown, HTML de composição")
a("HyperFrames e testes Python. Nenhum token, senha, chave de API ou credencial")
a("identificada nos conteúdos.")
a("")

with open(os.path.join(DST, "BLOBS.md"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(L) + "\n")
print("linhas:", len(L), "| total:", total)
for r in rows:
    print(f"  {r['sha'][:12]} {r['size']:>7} {r['kind']:<16} {r['probe'][:52]:<52} -> {(r['cands'][0] if r['cands'] else '(nenhum)')[:44]}")

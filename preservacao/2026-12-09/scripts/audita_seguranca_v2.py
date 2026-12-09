"""Auditoria de seguranca v2 sobre o remoto real (origin/*), com prova de comprimento.

Nunca imprime um valor: para cada ocorrencia de prefixo de credencial, registra apenas
o prefixo, o comprimento da sequencia alfanumerica que o segue, e o arquivo/linha.
Um comprimento >= 20 significa credencial real publicada -> escalar ao titular.
"""
import json
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
OUT = os.path.join(RAIZ, r".workspace\logs\pre-format-backup\52-AUDITORIA-SEGURANCA-V2.json")
RX_RUN = re.compile(r"[A-Za-z0-9_\-]{1,120}")

PREFIXES = ["ghp_", "gho_", "ghs_", "ghu_", "ghr_", "github_pat_", "xoxb-", "xoxp-", "AKIA", "AIza"]
MARKERS = ["Authorization: Bearer", "Set-Cookie:", "Cookie:", "password=", "id_token", "access_token", "refresh_token"]

ALVOS = {
    "origin/main (toda a arvore)": ("origin/main", ""),
    "origin/main docs": ("origin/main", "docs"),
    "head da PR #62 docs": ("cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7", "docs"),
    "backup/mkt-backup-01b (tip 73f34f8e) preservacao": ("73f34f8ef9592f7dffdf0bfb3603667630aecbd1", "preservacao"),
    "backup/pre-format-2026-12-08 (09f1038a) preservacao": ("09f1038a", "preservacao"),
    "pai substituido abbdaa7b preservacao": ("abbdaa7b", "preservacao"),
}
CONTAS = ["<CONTA>", "C:/Users", "C:" + chr(92) + "Users"]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}")


def git(*a):
    return subprocess.run(list(a), capture_output=True, cwd=RAIZ).stdout.decode("utf-8", "replace")


def dec(b):
    return b.decode("utf-8", "replace")


def partes(linha):
    """`<tree>:<caminho>:<n>:<texto>` -> (caminho, n)."""
    seg = linha.split(":")
    if len(seg) < 4:
        return linha, 0
    return ":".join(seg[1:-2]) if len(seg) > 4 else seg[1], seg[-2]


res = {}
for nome, (rev, sub) in ALVOS.items():
    bloco = {"rev": rev[:12], "sub": sub or "(arvore inteira)"}
    escopo = [rev] + (["--", sub] if sub else [])
    for c in CONTAS:
        r = subprocess.run(["git", "grep", "-o", "-I", "--fixed-strings", "-e", c] + escopo, capture_output=True, cwd=RAIZ)
        por_arq = {}
        for l in dec(r.stdout).splitlines():
            f, n = partes(l)
            por_arq[f] = por_arq.get(f, 0) + 1
        if por_arq:
            bloco["conta::" + c] = {"ocorrencias": sum(por_arq.values()), "arquivos": por_arq}
    # credenciais: prefixo + comprimento da sequencia seguinte
    ach = []
    for p in PREFIXES:
        r = subprocess.run(["git", "grep", "-n", "-I", "--fixed-strings", "-e", p] + escopo, capture_output=True, cwd=RAIZ)
        for l in dec(r.stdout).splitlines():
            f, n = partes(l)
            texto = l.rsplit(":", 1)[-1]
            comprimentos = []
            for m in re.finditer(re.escape(p), texto):
                resto = texto[m.end():]
                run = RX_RUN.match(resto)
                comprimentos.append(len(run.group(0)) if run else 0)
            ach.append({"prefixo": p, "arquivo": f, "linha": n, "comprimentos": comprimentos})
    if ach:
        mx = max(max(a["comprimentos"]) if a["comprimentos"] else 0 for a in ach)
        bloco["prefixos_credencial"] = {"total": len(ach), "maior_comprimento": mx,
                                        "credencial_real": bool(mx >= 20),
                                        "amostra": ach[:12]}
    mar = {}
    for m in MARKERS:
        r = subprocess.run(["git", "grep", "-c", "-I", "--fixed-strings", "-e", m] + escopo, capture_output=True, cwd=RAIZ)
        linhas = [l for l in dec(r.stdout).splitlines() if l.strip()]
        if linhas:
            tot = 0
            arquivos = {}
            for l in linhas:
                # saida de -c: "<tree>:<caminho>:<contagem>"
                corpo = l.split(":", 1)[1] if l.count(":") >= 2 else l
                f = corpo.rsplit(":", 1)[0]
                try:
                    k = int(l.rsplit(":", 1)[-1])
                except ValueError:
                    continue
                tot += k
                arquivos[f] = arquivos.get(f, 0) + k
            mar[m] = {"ocorrencias": tot, "arquivos": arquivos}
    if mar:
        bloco["marcadores"] = mar
    r = subprocess.run(["git", "grep", "-o", "-I", "-E", EMAIL.pattern] + escopo, capture_output=True, cwd=RAIZ)
    doms, por_arq = {}, {}
    for l in dec(r.stdout).splitlines():
        f, n = partes(l)
        corpo = l.rsplit(":", 1)[-1]
        if "@" not in corpo:
            continue
        d = corpo.split("@", 1)[1].lower()
        if d in ("github.com",):
            continue
        doms[d] = doms.get(d, 0) + 1
        por_arq[f] = por_arq.get(f, 0) + 1
    bloco["emails_nao_github"] = {"dominios": doms, "arquivos": por_arq}
    res[nome] = bloco
    print("==", nome)
    for k, v in bloco.items():
        if k.startswith("conta::"):
            print("   %-22s %4d ocorrencias em %d arquivos" % (k[7:], v["ocorrencias"], len(v["arquivos"])))
            for f, c in sorted(v["arquivos"].items(), key=lambda kv: -kv[1])[:8]:
                print("        %4d  %s" % (c, f))
        elif k == "prefixos_credencial":
            print("   credenciais: %d ocorrencias, maior sequencia=%d, REAL=%s" % (v["total"], v["maior_comprimento"], v["credencial_real"]))
            for a in v["amostra"]:
                print("        %s len=%s %s:%s" % (a["prefixo"], a["comprimentos"], a["arquivo"], a["linha"]))
        elif k == "marcadores":
            for m, d in v.items():
                print("   marcador %-22s %4d em %d arquivos" % (m, d["ocorrencias"], len(d["arquivos"])))
        elif k == "emails_nao_github":
            reais = {d: c for d, c in v["dominios"].items() if "." in d and not d[0].isdigit()}
            print("   e-mails (fora @github.com):", reais, "em", len(v["arquivos"]), "arquivos")

with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("\ngravado:", OUT)

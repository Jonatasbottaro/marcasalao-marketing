"""Varre os arquivos de Studio ainda nao publicados em busca de padroes sensiveis
e de caminhos absolutos de estacao. Nao imprime valores: apenas padrao, caminho e linha.
"""
import collections
import json
import os
import re

RAIZ = r"<RAIZ>"
INV = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "13-STUDIO-LACUNAS.json")

PADROES = [
    ("token_github_classico", re.compile(r"gh[pousr]_[A-Za-z0-9]{16,}")),
    ("token_github_fino", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("token_slack", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("chave_aws", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("chave_privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("jwt", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("openai_key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("authorization_header", re.compile(r"(?i)authorization\s*[:=]\s*\S+")),
    ("cookie_header", re.compile(r"(?i)\bcookie\s*[:=]\s*\S+")),
    ("url_autenticada", re.compile(r"(?i)https?://[^\s\"']*[?&](token|access_token|key|secret|signature)=[^\s\"'&]+")),
    ("atribuicao_segredo", re.compile(r"(?i)\b(api[_-]?key|secret|password|senha|token)\b\s*[:=]\s*[\"']?[A-Za-z0-9_\-]{8,}")),
    ("bearer_solto", re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{12,}")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("telefone_br", re.compile(r"(?<!\d)(?:\+?55\s?)?\(?\d{2}\)?\s?9?\d{4}[-\s]?\d{4}(?!\d)")),
    ("cpf", re.compile(r"(?<!\d)\d{3}\.?\d{3}\.?\d{3}-?\d{2}(?!\d)")),
    ("caminho_absoluto_estacao", re.compile(r"[A-Za-z]:[\\/]{1,2}Users[\\/]{1,2}<CONTA>|/home/[a-z0-9_]+/|%LOCALAPPDATA%|%TEMP%")),
]

TEXTO = {".json", ".jsonl", ".txt", ".md", ".srt", ".html", ".js", ".css", ".yml", ".yaml", ".csv", ".log", ".sh", ".py", ""}

inv = json.load(open(INV, encoding="utf-8"))
naoPublicados = inv["naoPublicados"]

bases = {"principal": os.path.join(RAIZ, ".workspace", "studio")}
wtroot = os.path.join(RAIZ, ".workspace", "worktrees")
for d in sorted(os.listdir(wtroot)):
    p = os.path.join(wtroot, d, ".workspace", "studio")
    if os.path.isdir(p):
        bases[d] = p

contagem = collections.Counter()
arquivosComHit = {}
emails = collections.Counter()
maiorCaminho = 0
maiorRel = ""
varridos = 0
binarios = 0

for x in naoPublicados:
    base = bases.get(x["base"])
    if not base:
        continue
    full = os.path.join(base, x["rel"].replace("/", os.sep))
    if not os.path.exists(full):
        continue
    ext = os.path.splitext(x["rel"])[1].lower()
    if ext not in TEXTO:
        binarios += 1
        continue
    try:
        b = open(full, "rb").read()
    except OSError:
        continue
    if b"\x00" in b[:4096]:
        binarios += 1
        continue
    varridos += 1
    txt = b.decode("utf-8", "replace")
    for nome, rx in PADROES:
        for m in rx.finditer(txt):
            contagem[nome] += 1
            arquivosComHit.setdefault(x["base"] + "/" + x["rel"], collections.Counter())[nome] += 1
            if nome == "email":
                emails[m.group(0).lower()] += 1
    # caminho mais longo possivel no destino publicado
    destino = "preservacao/2026-12-08/studio-restante/" + x["base"] + "/" + x["rel"]
    if len(destino) > maiorCaminho:
        maiorCaminho = len(destino)
        maiorRel = destino

res = {
    "arquivosNaoPublicados": len(naoPublicados),
    "arquivosTextoVarridos": varridos,
    "arquivosBinariosNaoVarridos": binarios,
    "contagemPorPadrao": dict(contagem),
    "arquivosComAlgumHit": len(arquivosComHit),
    "emailsDistintos": len(emails),
    "dominiosDeEmail": dict(collections.Counter(e.split("@")[-1] for e in emails)),
    "maiorCaminhoDestino": maiorCaminho,
    "maiorCaminhoDestinoRelativo": maiorRel,
    "arquivosComHit": {k: dict(v) for k, v in sorted(arquivosComHit.items())},
}
destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "14-STUDIO-LACUNAS-SEGURANCA.json")
json.dump(res, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("texto varrido:", varridos, "| binarios:", binarios)
print("contagem por padrao:")
for k, v in contagem.most_common():
    print(f"   {k:28s} {v}")
print("arquivos com algum hit:", len(arquivosComHit))
print("dominios de email:", dict(collections.Counter(e.split('@')[-1] for e in emails)))
print("maior caminho destino:", maiorCaminho, maiorRel[:120])

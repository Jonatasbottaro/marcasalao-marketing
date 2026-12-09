"""Varre o material candidato ao pacote externo (tmp essencial, logs e archives nao
publicados) em busca de credenciais. Nao imprime valores: padrao, caminho e linha.
"""
import collections
import json
import os
import re

RAIZ = r"<RAIZ>"
LACUNAS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "22-LACUNAS-WORKSPACE.json")
TMP_ESS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "23-TMP-ESSENCIAL.json")

PADROES = [
    ("token_github_classico", "alta", re.compile(r"gh[pousr]_[A-Za-z0-9]{16,}")),
    ("token_github_fino", "alta", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("token_slack", "alta", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("chave_aws", "alta", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("chave_privada", "alta", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("jwt", "alta", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("openai_key", "alta", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("authorization_header", "media", re.compile(r"(?i)authorization\s*[:=]\s*\S+")),
    ("cookie_header", "media", re.compile(r"(?i)\bcookie\s*[:=]\s*\S+")),
    ("url_autenticada", "media", re.compile(r"(?i)https?://[^\s\"']*[?&](token|access_token|key|secret|signature)=[^\s\"'&]+")),
    ("bearer_solto", "media", re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{12,}")),
    ("atribuicao_segredo", "media", re.compile(r"(?i)\b(api[_-]?key|secret|password|senha|token)\b\s*[:=]\s*[\"']?[A-Za-z0-9_\-]{8,}")),
]

lac = json.load(open(LACUNAS, encoding="utf-8"))
ess = json.load(open(TMP_ESS, encoding="utf-8"))
candidatos = []
for x in lac["naoPublicados"]:
    if x["alvo"] in (".workspace/logs", ".workspace/archives") and x["ext"] != ".bundle":
        candidatos.append((x["alvo"], x["rel"]))
for x in ess["essencial"]:
    candidatos.append((".workspace/tmp", x["rel"]))

contagem = collections.Counter()
hits = []
varridos = 0
binarios = 0
for alvo, rel in candidatos:
    full = os.path.join(RAIZ, alvo.replace("/", os.sep), rel.replace("/", os.sep))
    if not os.path.isfile(full):
        continue
    try:
        data = open(full, "rb").read()
    except OSError:
        continue
    if b"\x00" in data[:4096]:
        binarios += 1
        continue
    varridos += 1
    txt = data.decode("utf-8", "replace")
    for nome, sev, rx in PADROES:
        for m in rx.finditer(txt):
            contagem[nome] += 1
            linha = txt.count("\n", 0, m.start()) + 1
            hits.append({"alvo": alvo, "rel": rel, "linha": linha, "padrao": nome, "severidade": sev, "tamanhoMatch": len(m.group(0))})

res = {
    "candidatos": len(candidatos),
    "textoVarrido": varridos,
    "binariosIgnorados": binarios,
    "contagemPorPadrao": dict(contagem),
    "hits": hits,
}
destino = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "24-PACOTE-SEGURANCA.json")
json.dump(res, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("candidatos:", len(candidatos), "| texto:", varridos, "| binarios:", binarios)
for k, v in contagem.most_common():
    print(f"   {k:24s} {v}")
alta = [h for h in hits if h["severidade"] == "alta"]
print("hits alta:", len(alta))
for h in alta[:25]:
    print("   ", h["padrao"], h["alvo"] + "/" + h["rel"], "linha", h["linha"], "tam", h["tamanhoMatch"])
print("hits media:", len(hits) - len(alta))
porArq = collections.Counter((h["alvo"] + "/" + h["rel"], h["padrao"]) for h in hits if h["severidade"] == "media")
for (p, pad), n in porArq.most_common(15):
    print(f"   {n:4d} {pad:22s} {p}")

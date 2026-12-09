"""Inspecao mascarada dos hits de severidade alta/media: mostra apenas forma e contexto
estrutural, nunca o valor completo do segredo candidato.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
AUD = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup", "19-AUDITORIA-REFS-PUBLICADAS.json")
d = json.load(open(AUD, encoding="utf-8"))
alvos = d["hitsAltaSeveridade"] + [h for h in d["hitsMediaSeveridade"] if h["padrao"] in ("url_autenticada", "bearer_solto")]

vistos = set()
for h in alvos:
    chave = (h["ref"], h["path"], h["linha"], h["padrao"])
    if chave in vistos:
        continue
    vistos.add(chave)
    spec = f"{h['ref']}:{h['path']}"
    out = subprocess.run(["git", "-C", RAIZ, "show", spec], capture_output=True)
    if out.returncode != 0:
        print("ERRO ao ler", spec)
        continue
    txt = out.stdout.decode("utf-8", "replace").splitlines()
    i = h["linha"] - 1
    linha = txt[i] if 0 <= i < len(txt) else ""
    # mascara: mantem apenas os 4 primeiros caracteres do trecho suspeito
    import re

    def mascara(m):
        s = m.group(0)
        return s[:4] + "*" * (len(s) - 4) + f"  <len={len(s)}>"

    padrao = {
        "chave_privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        "token_github_classico": r"gh[pousr]_[A-Za-z0-9]{16,}",
        "url_autenticada": r"https?://[^\s\"']*[?&](token|access_token|key|secret|signature)=[^\s\"'&]+",
        "bearer_solto": r"(?i)bearer\s+[A-Za-z0-9._\-]{12,}",
    }[h["padrao"]]
    mascarada = re.sub(padrao, mascara, linha)
    print(f"--- {h['padrao']} | {h['ref']} | {h['path']}:{h['linha']}")
    print("    ", mascarada.strip()[:220])
    if h["padrao"] == "chave_privada":
        bloco = "\n".join(txt[i : i + 30])
        print("     linhas do bloco PEM:", sum(1 for l in txt[i : i + 40] if l.strip().startswith("-----")))
        print("     contem marcador sintetico:", "BLOCO_SINTETICO_TESTE" in bloco or "SINTETICO" in bloco.upper())
        print("     tamanho do arquivo:", len(out.stdout), "bytes")

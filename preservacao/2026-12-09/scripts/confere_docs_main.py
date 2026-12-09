"""Confere na origin/main o que a secao 3 do PROMPT MASTER pede para verificar.

Leitura apenas: git show origin/main:<caminho> via subprocess (o Bash do Windows
mangle os dois-pontos do arg). Registra presenca, blob, sha256 e tamanho de cada
documento canonicamente exigido, e procura referencias a branches/PRs em
AGENTS.md e README.md.
"""
import hashlib
import json
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
BASE = "origin/main"

DOCS = [
    "docs/INICIO-AQUI.md",
    "docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md",
    "docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md",
    "docs/operacao/RESTAURACAO-POS-FORMATACAO.md",
    "docs/governanca/DOCUMENTACAO.md",
    "docs/governanca/MAPA-DOCUMENTAL.md",
    "docs/governanca/CI-E-PRS.md",
    "docs/README.md",
    "docs/contexto/README.md",
    "docs/contexto/ESTADO-ATUAL.md",
    "docs/contexto/PROXIMOS-PASSOS.md",
    "docs/contexto/HANDOFF.md",
    "AGENTS.md",
    "README.md",
    "WORKFLOW.md",
]


def show(caminho):
    r = subprocess.run(["git", "-C", RAIZ, "show", "%s:%s" % (BASE, caminho)],
                       capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout


def blobsha(dados):
    cab = b"blob %d\0" % len(dados)
    return hashlib.sha1(cab + dados).hexdigest(), hashlib.sha256(dados).hexdigest()


resultado = {}
for c in DOCS:
    dados = show(c)
    if dados is None:
        resultado[c] = {"presente": False}
        print("AUSENTE  ", c)
        continue
    bs, sha256 = blobsha(dados)
    linhas = dados.decode("utf-8", "replace").splitlines()
    resultado[c] = {"presente": True, "blob": bs, "sha256": sha256,
                    "bytes": len(dados), "linhas": len(linhas)}
    print("presente %9d B  %4d linhas  %s" % (len(dados), len(linhas), c))

# referencias a missao / PRs / branches nos arquivos da raiz
alvos = ["AGENTS.md", "README.md", "docs/README.md", "docs/contexto/README.md"]
padroes = {
    "PR #": r"#\d{2,3}\b",
    "backup/*": r"backup/[a-z0-9\-]+",
    "feat/hf-first": r"feat/hf-first-01-studio-functional",
    "MKT-BACKUP": r"MKT-BACKUP-01[A-B]?",
    "HF-FIRST": r"HF-FIRST-01",
    "RESTAURACAO": r"RESTAURACAO-POS-FORMATACAO",
    "SHA curto": r"\b[0-9a-f]{8,40}\b",
}
refs = {}
for a in alvos:
    dados = show(a)
    if dados is None:
        continue
    texto = dados.decode("utf-8", "replace")
    achados = {}
    for nome, pat in padroes.items():
        hits = sorted(set(re.findall(pat, texto)))
        if hits:
            achados[nome] = hits[:25] if nome != "SHA curto" else hits[:12]
    refs[a] = achados

print("\nreferencias encontradas:")
for a, ach in refs.items():
    print(" ", a)
    for nome, hits in ach.items():
        print("    %-12s %s" % (nome, ", ".join(hits)))

json.dump({"base": BASE, "shaBase": subprocess.run(
    ["git", "-C", RAIZ, "rev-parse", BASE], capture_output=True, text=True).stdout.strip(),
    "documentos": resultado, "referencias": refs},
    open(os.path.join(LOGS, "36-DOCS-NA-MAIN.json"), "w", encoding="utf-8"),
    ensure_ascii=False, indent=2)
print("\nevidencia: .workspace/logs/pre-format-backup/36-DOCS-NA-MAIN.json")

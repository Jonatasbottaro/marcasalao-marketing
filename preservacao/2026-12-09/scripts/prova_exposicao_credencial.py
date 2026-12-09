"""Prova decisiva de exposicao: o token vivo aparece em algum arvore publicada?

O valor nunca vai para argv, arquivo de saida, nem stdout. Trabalhamos apenas com
comprimentos, sha256 e contagens.
"""
import hashlib
import json
import os
import re
import subprocess

RAIZ = r"<RAIZ>"
TMP = os.path.join(RAIZ, r".workspace\tmp\mktbackup")
PAT = os.path.join(TMP, "probe-token.txt")
OUT = os.path.join(RAIZ, r".workspace\logs\pre-format-backup\53-PROVA-EXPOSICAO-CREDENCIAL.json")

res = {"metodo": "git grep -F -f <arquivo-com-o-valor> contra cada arvore; stdout so com prazos e comprimentos"}


def git(*a):
    return subprocess.run(list(a), capture_output=True, cwd=RAIZ)


def dec(b):
    return b.decode("utf-8", "replace")


def token_vivo():
    p = git("git", "credential", "fill")
    inp = ("protocol=https" + chr(10) + "host=github.com" + chr(10) + chr(10)).encode()
    p = subprocess.run(["git", "credential", "fill"], input=inp, capture_output=True, cwd=RAIZ)
    for l in dec(p.stdout).splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1].strip()
    return ""


TOK = token_vivo()
res["token_vivo"] = {"obtido": bool(TOK), "comprimento": len(TOK),
                     "sha256_16": hashlib.sha256(TOK.encode()).hexdigest()[:16] if TOK else None}
with open(PAT, "w", encoding="utf-8", newline="\n") as f:
    f.write(TOK + chr(10))

REVOS = [
    ("origin/main", "origin/main"),
    ("head da PR #62", "cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7"),
    ("backup/mkt-backup-01b tip", "73f34f8ef9592f7dffdf0bfb3603667630aecbd1"),
    ("backup/mkt-backup-01b pai abbdaa7b", "abbdaa7b"),
    ("backup/pre-format-2026-12-08", "09f1038a"),
    ("integration/qoder-continuity", "origin/integration/qoder-continuity"),
]
res["busca_do_valor_vivo"] = {}
for nome, rev in REVOS:
    r = git("git", "grep", "-l", "-I", "-F", "-f", PAT, rev)
    arquivos = [l for l in dec(r.stdout).splitlines() if l.strip()]
    res["busca_do_valor_vivo"][nome] = {"rev": rev[:12], "arquivos": arquivos, "code": r.returncode}
    print("%-34s arquivos com o valor vivo: %d" % (nome, len(arquivos)))

# adjudicacao das duas candidatas de comprimento >= 20
CAND = [
    ("preservacao/2026-12-09/scripts/varre_segredos.py", 38, "73f34f8ef9592f7dffdf0bfb3603667630aecbd1"),
    ("preservacao/2026-12-08/archives/pre-format-2026-12-08/f00c/tools/tests/test_qoder_continuity.py", 750, "09f1038a"),
]
res["candidatas_comprimento_alto"] = []
RX = re.compile(r"gh[a-z]_[A-Za-z0-9]{8,}")
for caminho, linha, rev in CAND:
    blob = dec(git("git", "cat-file", "blob", rev + ":" + caminho).stdout)
    linhas = blob.split(chr(10))
    alvo = linhas[linha - 1] if linha - 1 < len(linhas) else ""
    runs = RX.findall(alvo)
    vizinhos = " ".join(linhas[max(0, linha - 6):linha + 3])
    igual_vivo = any(r == TOK for r in runs)
    entrada = {"arquivo": caminho, "linha": linha, "quantos_runs": len(runs),
               "comprimentos": [len(r) for r in runs],
               "sha256_primeiro": hashlib.sha256(runs[0].encode()).hexdigest()[:16] if runs else None,
               "ignora_maiusculas_placeholder": bool(re.search(r"sintetic|fake|exemplo|placeholder|demo|teste|invalid|xxxx", vizinhos, re.I)),
               "palavras_vizinhas": re.findall(r"[A-Za-z][A-Za-z_ -]{3,24}", vizinhos)[:14],
               "igual_ao_token_vivo": igual_vivo}
    res["candidatas_comprimento_alto"].append(entrada)
    print("  %s:%d runs=%s comprimentos=%s placeholder_proximo=%s igual_ao_vivo=%s"
          % (caminho.split("/")[-1], linha, len(runs), entrada["comprimentos"],
             entrada["ignora_maiusculas_placeholder"], igual_vivo))

os.remove(PAT)
res["probe_apagado"] = not os.path.exists(PAT)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("\nprobe removido:", res["probe_apagado"], "| gravado:", OUT)

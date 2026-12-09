"""ETAPA de seguranca (secao 7 / 17 / 18): audita o que ja esta publicado no remoto.

Somente leitura. Nunca imprime valores sensiveis: registra contagens e nomes de
arquivo, jamais o conteudo casado.
"""
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
OUT = os.path.join(RAIZ, r".workspace\logs\pre-format-backup\51-AUDITORIA-SEGURANCA-PUBLICA.json")

# padroes procurados -> rotulo na evidencia. Nenhum valor e copiado para o relatorio.
PADROES = {
    "conta_da_estacao": ["<CONTA>"],
    "caminho_de_estacao": ["C:/Users", "C:" + chr(92) + "Users"],
    "token_github": ["ghp_", "gho_", "ghs_", "github_pat_", "ghu_", "ghr_"],
    "outro_credential": ["xoxb-", "xoxp-", "AKIA", "AIza", "BEGIN RSA PRIVATE", "BEGIN OPENSSH", "BEGIN PRIVATE"],
    "cabecalho_autorizacao": ["Authorization: Bearer", "Set-Cookie:", "Cookie: ", "password="],
}


def grep_counts(tree, subpath, pats):
    """Retorna {arquivo: n} para cada padroes, usando a base de objetos (sem checkout)."""
    achados = {}
    for p in pats:
        args = ["git", "grep", "-o", "-I", "--fixed-strings", "-e", p, tree, "--", subpath]
        r = subprocess.run(args, capture_output=True, cwd=RAIZ)
        for linha in r.stdout.decode("utf-8", "replace").splitlines():
            # formato: <tree>:<caminho>:<linha>:<texto>
            chave = linha.split(":", 2)
            if len(chave) < 3:
                continue
            nome = chave[2].rsplit(":", 1)[0]
            achados[nome] = achados.get(nome, 0) + 1
    return achados


def email_stats(tree, subpath):
    r = subprocess.run(["git", "grep", "-o", "-I", "-E", "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+", tree, "--", subpath],
                       capture_output=True, cwd=RAIZ)
    dominios, arquivos = {}, set()
    for linha in r.stdout.decode("utf-8", "replace").splitlines():
        corpo = linha.rsplit(":", 1)[-1]
        nome = linha.split(":", 2)[2].rsplit(":", 1)[0] if linha.count(":") >= 3 else "?"
        if "@" not in corpo:
            continue
        dom = corpo.split("@", 1)[1].strip(").,\"'").lower()
        arquivos.add(nome)
        dominios[dom] = dominios.get(dom, 0) + 1
    return {"arquivos": len(arquivos), "dominios": dominios}


ALVOS = [
    ("origin_main", "refs/heads/main", "docs"),
    ("origin_main_raiz", "refs/heads/main", "AGENTS.md"),
    ("pr62_head", "cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7", "docs"),
    ("backup_tip", "73f34f8ef9592f7dffdf0bfb3603667630aecbd1", "preservacao"),
    ("backup_pai_anterior", "abbdaa7b", "preservacao"),
    ("backup_2026_12_08", None, "preservacao"),
]

# resolve pontas remotas reais
def rev(refname):
    r = subprocess.run(["git", "ls-remote", "--heads", "origin", refname], capture_output=True, cwd=RAIZ)
    p = r.stdout.decode().split()
    return p[0] if p else None


res = {"metodo": "git grep -o sobre a base de objetos do remoto; contagens apenas, nenhum valor transcrito",
       "ressalva": "ausencia de padrao nao equivale a garantia absoluta de ausencia de dado sensivel",
       "alvos": {}}

if not ALVOS[-1][1]:
    ALVOS[-1] = ("backup_2026_12_08", rev("backup/pre-format-2026-12-08"), "preservacao")

for nome, sha, sub in ALVOS:
    if not sha:
        res["alvos"][nome] = {"erro": "ref ausente"}
        continue
    bloco = {}
    for rot, pats in PADROES.items():
        hits = grep_counts(sha, sub, pats)
        if hits:
            bloco[rot] = {"ocorrencias": sum(hits.values()), "arquivos": len(hits),
                          "top": sorted(hits.items(), key=lambda kv: -kv[1])[:6]}
    bloco["emails"] = email_stats(sha, sub)
    res["alvos"][nome] = bloco
    print("==", nome, sha[:8] if sha else "?", "(", sub, ")")
    for k, v in bloco.items():
        if k == "emails":
            print("   emails:", v)
        else:
            print("   %s: %d ocorrencias em %d arquivos" % (k, v["ocorrencias"], v["arquivos"]))

with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("\ngravado:", OUT)

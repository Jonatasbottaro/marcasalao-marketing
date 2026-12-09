"""Atualiza o corpo da PR #62 para a head 4248c6da (commit 7) e a tabela de 7 commits."""
import json
import subprocess
import urllib.request
import urllib.error
import os

RAIZ = r"<RAIZ>"
REPO = "Jonatasbottaro/marcasalao-marketing"
PR = "62"
NOVO_HEAD = "4248c6dae4c1d0d77eb933663baf21440b71a21c"
NOVA_TREE = "31db3b15e32d39a0cc30918ef24be209ee7aeddf"

p = subprocess.run(["git", "credential", "fill"],
                   input="protocol=https\nhost=github.com\n\n",
                   capture_output=True, text=True, cwd=RAIZ)
tok = None
for l in p.stdout.splitlines():
    if l.startswith("password="):
        tok = l.split("=", 1)[1]
assert tok, "sem token"


def req(metodo, corpo=None):
    dados = json.dumps(corpo).encode("utf-8") if corpo else None
    r = urllib.request.Request("https://api.github.com/repos/%s/pulls/%s" % (REPO, PR),
                               data=dados, method=metodo,
                               headers={"Authorization": "Bearer " + tok,
                                        "Accept": "application/vnd.github+json",
                                        "User-Agent": "mkt-backup-01b",
                                        "Content-Type": "application/json"})
    with urllib.request.urlopen(r) as x:
        return json.loads(x.read().decode("utf-8"))


pr = req("GET")
b = pr["body"]


def sub(texto, antigo, novo, rotulo):
    n = texto.count(antigo)
    if n != 1:
        raise SystemExit("ANCORA %s: %d ocorrencias (esperado 1)" % (rotulo, n))
    return texto.replace(antigo, novo)


b = sub(b, "head   : f2b393a9e028e1cb2d860a5620092db392bf16ba",
        "head   : " + NOVO_HEAD, "head")
b = sub(b, "tree   : 3f0880aa0e26fc8b72d15c695db939493ee8020f",
        "tree   : " + NOVA_TREE, "tree")
b = sub(b, "arquivos: 15 | +917 / -20 | 6 commits",
        "arquivos: 15 | +980 / -20 | 7 commits", "contagem")
b = sub(b, "publicacao: git ls-remote -> f2b393a9…  refs/heads/docs/consolidacao-final-2026-12-09  (SINCRONIZADA)",
        "publicacao: git ls-remote -> 4248c6da…  refs/heads/docs/consolidacao-final-2026-12-09  (SINCRONIZADA)",
        "ls-remote")
b = sub(b, "A branch tem 6 commits, todos documentais",
        "A branch tem 7 commits, todos documentais", "frase commits")

ancora_tabela = "| `f2b393a9` | registra os re-pins no mapa documental |"
i = b.index(ancora_tabela)
fim = b.index("\n", i)
linha = ("\n| `4248c6da` | publica o restauro dos bundles | o guia tinha hashes e `bundle verify` "
         "mas nenhum comando de restauracao; entram o procedimento executado nesta estacao (132 refs, "
         "fsck limpo), a composicao das 175 pontas e a cobertura 83/86 com os 3 refs sem copia offline |")
b = b[:fim] + linha + b[fim:]

out = req("PATCH", {"body": b})
pr2 = req("GET")
print("HTTP ok | head:", pr2["head"]["sha"], "| commits:", pr2["commits"],
      "| arquivos:", pr2["changed_files"], "| mergeable:", pr2["mergeable"], pr2["mergeable_state"])
print("linhas do corpo:", len(pr2["body"].splitlines()))
json.dump({"head": pr2["head"]["sha"], "tree": NOVA_TREE, "commits": pr2["commits"],
           "files": pr2["changed_files"], "updated": pr2["updated_at"]},
          open(os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup",
                            "42-CORPO-PR62-C7.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

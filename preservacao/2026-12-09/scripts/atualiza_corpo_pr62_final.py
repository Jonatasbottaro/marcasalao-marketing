"""Atualiza o corpo da PR #62 para a head final (f2b393a9) e a tabela de 6 commits.

PATCH no corpo nao muda o head e nao reinicia o CI.
"""
import json
import os
import subprocess
import urllib.request
import urllib.error

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
REPO = "Jonatasbottaro/marcasalao-marketing"
NOVO_HEAD = "f2b393a9e028e1cb2d860a5620092db392bf16ba"
NOVA_TREE = "3f0880aa0e26fc8b72d15c695db939493ee8020f"

out = subprocess.run(["git", "credential", "fill"],
                     input="protocol=https\nhost=github.com\n\n", cwd=RAIZ,
                     capture_output=True, text=True)
tok = dict(l.split("=", 1) for l in out.stdout.splitlines()).get("password")
if not tok:
    raise SystemExit("sem token: " + (out.stderr or "").strip()[:200])


def req(metodo, caminho, corpo=None):
    dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
    r = urllib.request.Request("https://api.github.com" + caminho, data=dados, method=metodo,
                               headers={"Authorization": "Bearer " + tok,
                                        "Accept": "application/vnd.github+json",
                                        "X-GitHub-Api-Version": "2022-11-28",
                                        "User-Agent": "mkt-backup-01b",
                                        "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def sub(t, antigo, novo, rotulo):
    if t.count(antigo) != 1:
        raise SystemExit("ANCORA (%d x): %s" % (t.count(antigo), rotulo))
    return t.replace(antigo, novo)


st, pr = req("GET", "/repos/%s/pulls/62" % REPO)
assert st == 200
b = pr["body"]

b = sub(b, "head   : 3535737addf5d81e0c3f6a21b21d0d5223258be2",
        "head   : " + NOVO_HEAD, "head")
b = sub(b, "tree   : 59272fa297b4e08ebf624a1e270268749b29b0b4",
        "tree   : " + NOVA_TREE, "tree")
b = sub(b, "arquivos: 12 | +896 / -16 | 4 commits",
        "arquivos: 15 | +917 / -20 | 6 commits", "contagem")
b = sub(b, "publicacao: git ls-remote -> 3535737a…  refs/heads/docs/consolidacao-final-2026-12-09  (SINCRONIZADA)",
        "publicacao: git ls-remote -> f2b393a9…  refs/heads/docs/consolidacao-final-2026-12-09  (SINCRONIZADA)",
        "publicacao")

b = sub(b, "A branch tem 4 commits, todos documentais e todos por *plumbing* (sem `git add`, sem tocar HEAD\nnem o índice do checkout principal):",
        "A branch tem 6 commits, todos documentais e todos por *plumbing* (sem `git add`, sem tocar HEAD\nnem o índice do checkout principal):",
        "frase 4 commits")

b = sub(b, "| `3535737a` | remove números de diff auto-referenciais | `ESTADO-ATUAL` e `HANDOFF` citavam `+871/−16` como diff da própria PR, valor que muda a cada commit |",
        "| `3535737a` | remove números de diff auto-referenciais | `ESTADO-ATUAL` e `HANDOFF` citavam `+871/−16` como diff da própria PR, valor que muda a cada commit |\n"
        "| `7dbd8225` | re-pina a base nos documentos de entrada | a seção 30 da missão exige que `INICIO-AQUI`, `FINALIZACAO-HYPERFRAMES-FIRST` e o índice central registrem a main remota e a próxima missão; os dois primeiros ainda diziam `main 6568f5fe` e que a R4.2 estava \"0 atrás\", quando a medição de 09/12 dá 50 commits exclusivos e **2 atrás** contra `b8156c7b` |\n"
        "| `f2b393a9` | registra os re-pins no mapa documental | `MAPA-DOCUMENTAL` §17 ganha as três linhas dos arquivos re-pinados e a nota de que a comparação da R4.2 mudou de \"0 atrás\" para 2 atrás; `ESTADO-ATUAL` e `HANDOFF` deixam de afirmar que a própria PR tem \"12 arquivos\", contagem que muda a cada push |",
        "tabela commits")

st, resp = req("PATCH", "/repos/%s/pulls/62" % REPO, {"body": b})
print("PATCH HTTP", st)
st2, pr2 = req("GET", "/repos/%s/pulls/62" % REPO)
print("head:", pr2["head"]["sha"], "| commits:", pr2["commits"], "| arquivos:", pr2["changed_files"],
      "| +%s -%s" % (pr2["additions"], pr2["deletions"]))
print("draft:", pr2["draft"], "| mergeable:", pr2["mergeable"], pr2["mergeable_state"])
json.dump({"head": pr2["head"]["sha"], "tree": NOVA_TREE, "commits": pr2["commits"],
           "arquivos": pr2["changed_files"], "adicoes": pr2["additions"],
           "remocoes": pr2["deletions"], "mergeableState": pr2["mergeable_state"],
           "httpPatch": st},
          open(os.path.join(LOGS, "40-CORPO-PR62-FINAL.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

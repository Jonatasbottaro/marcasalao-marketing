"""Atualiza o corpo da PR #62 para os valores finais da head."""
import json
import subprocess
import urllib.request

RAIZ = r"<RAIZ>"
REPO = "Jonatasbottaro/marcasalao-marketing"
PR = 62


def token():
    p = subprocess.run(["git", "-C", RAIZ, "credential", "fill"],
                       input=b"protocol=https\nhost=github.com\n\n", capture_output=True)
    for linha in p.stdout.decode(errors="replace").split("\n"):
        if linha.startswith("password="):
            return linha.split("=", 1)[1].strip()
    raise SystemExit("sem token")


def api(metodo, caminho, dados=None):
    req = urllib.request.Request(
        "https://api.github.com" + caminho,
        data=json.dumps(dados).encode("utf-8") if dados is not None else None,
        method=metodo,
        headers={"Authorization": "Bearer " + token(),
                 "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28",
                 "User-Agent": "mkt-backup-01b"},
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode("utf-8"))


atual = api("GET", "/repos/%s/pulls/%d" % (REPO, PR))
corpo = atual["body"]

trocas = [
    ("head   : 3f9359a6c088fe5cea4cd5380bb1355efdb957ac",
     "head   : 3535737addf5d81e0c3f6a21b21d0d5223258be2"),
    ("tree   : 4e3afec44fdf3f9ec64e94ea86e89d2b8c314b80",
     "tree   : 59272fa297b4e08ebf624a1e270268749b29b0b4"),
    ("arquivos: 12 | +871 / -16",
     "arquivos: 12 | +896 / -16 | 4 commits"),
    ("publicacao: git ls-remote -> 3f9359a6…  refs/heads/docs/consolidacao-final-2026-12-09  (SINCRONIZADA)",
     "publicacao: git ls-remote -> 3535737a…  refs/heads/docs/consolidacao-final-2026-12-09  (SINCRONIZADA)"),
]
faltou = [a for a, _ in trocas if a not in corpo]
if faltou:
    raise SystemExit("ancoras nao encontradas no corpo: %r" % faltou)
for a, n in trocas:
    corpo = corpo.replace(a, n, 1)

historico = """
## 7. Histórico de commits desta PR

A branch tem 4 commits, todos documentais e todos por *plumbing* (sem `git add`, sem tocar HEAD
nem o índice do checkout principal):

| Commit | Assunto | Motivo |
| --- | --- | --- |
| `3f9359a6` | consolidação final + dossiê | publicação inicial |
| `46da6d6f` | corrige a auto-referência da ponta da `main` | os docs afirmavam que a `main` final da rodada era `b8156c7b`, o que deixa de ser verdade quando esta própria PR é mesclada |
| `b93ab83b` | corrige o formato do manifesto do pacote | o guia descrevia `PACOTE.sha256` como `<sha256> <bytes> <caminho>` e mandava verificar com `awk` de colunas fixas; o formato real é `<sha256> <caminho> <bytes>` e 96 caminhos contêm espaços, então o comando publicado falharia |
| `3535737a` | remove números de diff auto-referenciais | `ESTADO-ATUAL` e `HANDOFF` citavam `+871/−16` como diff da própria PR, valor que muda a cada commit |

Nenhum commit alterou código, configuração, workflow, schema ou ferramenta.
"""
corpo = corpo.rstrip("\n") + "\n" + historico

pr = api("PATCH", "/repos/%s/pulls/%d" % (REPO, PR), {"body": corpo})
print(json.dumps({
    "numero": pr["number"],
    "headSha": pr["head"]["sha"],
    "baseSha": pr["base"]["sha"],
    "commits": pr["commits"],
    "changed_files": pr["changed_files"],
    "additions": pr["additions"],
    "deletions": pr["deletions"],
    "draft": pr["draft"],
    "mergeable_state": pr.get("mergeable_state"),
}, ensure_ascii=False, indent=2))

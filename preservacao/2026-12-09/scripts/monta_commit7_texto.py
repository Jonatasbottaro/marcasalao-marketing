"""Correcao do guia de restauracao para o commit 7 da PR #62.

Troca o paragrafo que antecipava um bundle futuro por: composicao medida das 175 pontas,
o procedimento de restauro realmente executado nesta estacao e a cobertura exata dos
bundles (83 de 86 refs/heads do remoto) com os 3 refs ainda sem copia offline.
"""
import hashlib
import os

RAIZ = r"<RAIZ>"
GUIA = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b",
                    "docs", "operacao", "RESTAURACAO-POS-FORMATACAO.md")

ANTIGO = (
    "O complementar é delta: exige `6568f5fe…` e `09f1038a…`, presentes no principal. Nenhum dos dois\n"
    "cobre commits posteriores a `eafbf7eb…`; um segundo bundle complementar é gerado depois desta\n"
    "publicação e deve ser copiado junto."
)

NOVO = """O complementar é delta: exige `6568f5fe…` e `09f1038a…`, que dentro do principal são
respectivamente `refs/heads/integration/qoder-continuity` e
`refs/heads/backup/pre-format-2026-12-08`. Ele anuncia 2 pontas:
`docs/restauracao-pos-formatacao-2026-12-08` em `eafbf7eb…` e
`backup/studio-restante-2026-12-08` em `4061ba6f…`.

#### Composição das 175 pontas do bundle principal

Medido com `git bundle list-heads` sobre o arquivo:

| Namespace | Pontas |
| --- | --- |
| `refs/heads/*` | 46 |
| `refs/remotes/origin/*` | 83 |
| `worktrees/<nome>/HEAD` | 36 |
| `refs/t3/orchestration-v2/checkpoints/*/ordinal/*` | 7 |
| `refs/hf007/pr48` | 1 |
| `refs/tags/v0.1-demo-link-agendamento` | 1 |
| `HEAD` | 1 |

#### Restauração testada nesta estação

Estes comandos foram executados sobre um repositório recém-criado e reproduziram o resultado
descrito abaixo. `<RAIZ>` é o valor de `git rev-parse --show-toplevel` na sua estação.

```sh
git init -q --bare <RAIZ>/.workspace/tmp/restaura-prova.git

git -C <RAIZ>/.workspace/tmp/restaura-prova.git fetch -q \\
  <RAIZ>/.workspace/archives/pacote-externo-2026-12-09/bundles/backup-pre-format-2026-12-08.bundle \\
  "+refs/heads/*:refs/heads/*" "+refs/remotes/*:refs/remotes/*"

git -C <RAIZ>/.workspace/tmp/restaura-prova.git fetch -q \\
  <RAIZ>/.workspace/archives/pacote-externo-2026-12-09/bundles/backup-complementar-2026-12-09.bundle \\
  "+refs/heads/*:refs/heads/*"

git -C <RAIZ>/.workspace/tmp/restaura-prova.git fsck --connectivity-only
```

Resultado medido: **132 refs** — 48 `refs/heads/*` (46 do principal + 2 do complementar), 83
`refs/remotes/origin/*` e 1 tag; 14 delas são `refs/heads/backup/*`. O `fsck` não reporta quebra de
integridade, apenas o aviso de `HEAD` apontando para uma branch inexistente em repositório nuvem.

Duas armadilhas reais desse procedimento:

- **83 das pontas não são branches locais**: vivem em `refs/remotes/origin/*`. Um fetch que mapeie só
  `refs/heads/*` devolve 46 refs e parece ter perdido metade do trabalho. Os dois refspecs acima não
  são opcionais.
- As 36 refs `worktrees/*/HEAD` e as 7 `refs/t3/…/checkpoints/*` não entram num clone comum: as
  primeiras são estado local de `.git/worktrees/`, e os checkpoints do Taskflow não são branches de
  código. O conteúdo versionado que ambos referenciam está nas refs de branch restauradas.

#### Cobertura medida e o bundle que ainda falta

Testada ponta a ponta com `git merge-base --is-ancestor` contra cada uma das 86 `refs/heads/*` do
remoto: **83 cobertas** pelos dois bundles, **3 não cobertas**.

| Ref não coberta | Por quê |
| --- | --- |
| `main` | o principal congela `refs/heads/main` em `7f1c7ffd…` e `refs/remotes/origin/main` em `6568f5fe…`, ambos anteriores aos merges de 09/12 |
| `docs/consolidacao-final-2026-12-09` | criada nesta rodada, depois da captura |
| `backup/mkt-backup-01b-2026-12-09` | criada nesta rodada, depois da captura |

Um terceiro bundle delta cobre exatamente essas três pontas, com os pré-requisitos já satisfeitos
pela cadeia 1 → 2, e é gerado **depois** do merge da PR #62. Até que ele exista e seja verificado,
esses três refs existem apenas no remoto do GitHub: nenhuma cópia offline deste pacote os cobre."""

s = open(GUIA, encoding="utf-8").read()
n = s.count(ANTIGO)
if n != 1:
    raise SystemExit("ANCORA %d VEZES (esperado 1)" % n)
s = s.replace(ANTIGO, NOVO)
open(GUIA, "w", encoding="utf-8", newline="\n").write(s)

print("substituicao aplicada")
print("bytes:", len(s.encode("utf-8")))
print("sha256:", hashlib.sha256(s.encode("utf-8")).hexdigest())
for termo in ("　", "、", "。", "的", "м", "и", "ш"):
    if termo in s:
        print("ALERTA glifo nao-portugues:", repr(termo))
print("vigentes sem correcao:", s.count("é gerado depois desta"))

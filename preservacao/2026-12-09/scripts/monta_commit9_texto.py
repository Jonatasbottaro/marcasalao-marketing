"""Commit 9: remove o SHA de head auto-invalidado que o commit 8 publicou.

O item 7 de PROXIMOS-PASSOS fixava a head 4248c6da, mas o proprio push do commit que
escreveu aquela linha avancou a branch para 4679ef2a. Passa a mandar ler a ponta por
git ls-remote em vez de registrar um valor que cada commit seguinte desfaz.
"""
import hashlib
import os

RAIZ = r"<RAIZ>"
DOC = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b",
                   "docs", "contexto", "PROXIMOS-PASSOS.md")

ANTIGO = """7. **PR desta própria rodada documental:** #62 estava **aberta** em 09/12/2026 com a head
   `4248c6dae4c1d0d77eb933663baf21440b71a21c`, base `b8156c7b…`, 15 arquivos sob `docs/` e
   +980/−20. Só traz conteúdo documental; nenhuma linha de código. O estado atual (aberta,
   mesclada ou não) muda a cada merge, então conferir por `git ls-remote origin refs/heads/main`
   e pela API antes de agir — não assumir o valor registrado aqui."""

NOVO = """7. **PR desta própria rodada documental:** #62 estava **aberta** em 09/12/2026, com base
   `b8156c7b…` e 15 arquivos sob `docs/`; conteúdo somente documental, nenhuma linha de código.
   Não se registra aqui a SHA da head: a head é a ponta de
   `refs/heads/docs/consolidacao-final-2026-12-09`, e cada commit desta rodada desfaz o valor
   anterior — uma versão desta linha chegou a fixar `4248c6da…` e nasceu superada, porque o push
   que a publicou moveu a branch. Ler por `git ls-remote origin` e pela API da PR antes de agir;
   o estado (aberta ou mesclada) também muda a cada merge."""

s = open(DOC, encoding="utf-8").read()
if s.count(ANTIGO) != 1:
    raise SystemExit("ANCORA %d vezes (esperado 1)" % s.count(ANTIGO))
s = s.replace(ANTIGO, NOVO)
for termo in ("carries", "　", "、", "。", "的", "м", "ш"):
    if termo in s:
        raise SystemExit("glifo/termo indevido: %r" % termo)
open(DOC, "w", encoding="utf-8", newline="\n").write(s)
print("ok | bytes:", len(s.encode("utf-8")), "| sha256:", hashlib.sha256(s.encode("utf-8")).hexdigest())

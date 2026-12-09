"""Commit 8 da PR #62: registra a propria PR na fila BK-002 de PROXIMOS-PASSOS.

Redacao sem volatility: descreve o estado em 09/12/2026 e manda conferir o remoto,
para a linha nao virar mentira depois do merge que ela mesma descreve.
"""
import hashlib
import os

RAIZ = r"<RAIZ>"
DOC = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b",
                   "docs", "contexto", "PROXIMOS-PASSOS.md")

ANTIGO = """7. **Próxima missão de produto: HF-FIRST-01**, Fase 1 (primeiro fluxo utilizável no Studio).
   Documentação já integrada na `main`; a branch `feat/hf-first-01-studio-functional` continua
   preservada e **não** homologada."""

NOVO = """7. **PR desta própria rodada documental:** #62 estava **aberta** em 09/12/2026 com a head
   `4248c6dae4c1d0d77eb933663baf21440b71a21c`, base `b8156c7b…`, 15 arquivos sob `docs/` e
   +980/−20. Só traz conteúdo documental; nenhuma linha de código. O estado atual (aberta,
   mesclada ou não) muda a cada merge, então conferir por `git ls-remote origin refs/heads/main`
   e pela API antes de agir — não assumir o valor registrado aqui.
8. **Próxima missão de produto: HF-FIRST-01**, Fase 1 (primeiro fluxo utilizável no Studio).
   Documentação já integrada na `main`; a branch `feat/hf-first-01-studio-functional` continua
   preservada e **não** homologada."""

s = open(DOC, encoding="utf-8").read()
if s.count(ANTIGO) != 1:
    raise SystemExit("ANCORA %d vezes (esperado 1)" % s.count(ANTIGO))
s = s.replace(ANTIGO, NOVO)
for termo in ("carries", "　", "、", "。", "的", "м", "и", "ш"):
    if termo in s:
        raise SystemExit("glifo/termo indevido no texto publicado: %r" % termo)
open(DOC, "w", encoding="utf-8", newline="\n").write(s)
print("ok | bytes:", len(s.encode("utf-8")), "| sha256:", hashlib.sha256(s.encode("utf-8")).hexdigest())

"""Conclui o commit 5: MAPA-DOCUMENTAL (linhas de Secao 17 + nota de correcao) e a
remocao das contagens auto-referenciais em ESTADO-ATUAL e HANDOFF.

Os tres primeiros arquivos (INICIO-AQUI, FINALIZACAO, README) ja foram escritos por
monta_commit5.py; este script assume o stage nesse estado.
"""
import os

RAIZ = r"<RAIZ>"
STAGE = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b")


def substitui(texto, antigo, novo, rotulo):
    if antigo not in texto:
        raise SystemExit("ANCORA NAO ENCONTRADA: %s" % rotulo)
    if texto.count(antigo) != 1:
        raise SystemExit("ANCORA AMBIGUA (%d x): %s" % (texto.count(antigo), rotulo))
    return texto.replace(antigo, novo)


def ler(rel):
    return open(os.path.join(STAGE, rel.replace("/", os.sep)), encoding="utf-8").read()


def gravar(rel, texto):
    destino = os.path.join(STAGE, rel.replace("/", os.sep))
    with open(destino, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(texto)
    print("escrito %6d B  %s" % (len(texto.encode("utf-8")), rel))


# ---------- MAPA-DOCUMENTAL ----------
t = ler("docs/governanca/MAPA-DOCUMENTAL.md")
t = substitui(
    t,
    "| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Seções BK-002 no topo | propria | vigente | cabeçalhos de base re-pinados para `b8156c7b`; seções BK-001 e anteriores preservadas |",
    "| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Seções BK-002 no topo | propria | vigente | cabeçalhos de base re-pinados para `b8156c7b`; seções BK-001 e anteriores preservadas |\n"
    "| `docs/INICIO-AQUI.md` | Porta de entrada de continuidade | propria | vigente | base re-pinada para `b8156c7b`; comparações de branch reconferidas por ancestralidade; ponteiro para o dossiê e para a fila BK-002 |\n"
    "| `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | Plano da próxima missão de produto | propria | vigente | base re-pinada; nova seção \"Estado da integração em 09/12/2026\" |\n"
    "| `docs/README.md` | Índice central | propria | vigente | base do índice re-pinada; *bullet* e linha de tabela do dossiê MKT-BACKUP-01 |",
    "MAPA linhas",
)
t = substitui(
    t,
    "`1b2cdbe`. Nenhum valor histórico foi reescrito:",
    "`1b2cdbe`; a comparação dessa branch com a `main`, registrada como \"0 atrás\" em 08/12, passa "
    "a **2 atrás** contra a base `b8156c7b` (por `git rev-list --left-right --count`, 09/12). "
    "Nenhum valor histórico foi reescrito:",
    "MAPA correcoes",
)
gravar("docs/governanca/MAPA-DOCUMENTAL.md", t)

# ---------- contagens auto-referenciais ----------
t = ler("docs/contexto/ESTADO-ATUAL.md")
t = substitui(
    t,
    "**Esta PR (#62) também é exclusivamente documental** (12 arquivos,\n    nenhum código):",
    "**Esta PR (#62) também é exclusivamente documental** (somente arquivos\n    sob `docs/`, nenhum código):",
    "ESTADO contagem",
)
gravar("docs/contexto/ESTADO-ATUAL.md", t)

t = ler("docs/contexto/HANDOFF.md")
t = substitui(
    t,
    "consolidação documental da **PR #62** (12 arquivos, nenhum código) é publicada em seguida; a",
    "consolidação documental da **PR #62** (somente arquivos sob `docs/`, nenhum código) é\n"
    "  publicada em seguida; a",
    "HANDOFF contagem",
)
gravar("docs/contexto/HANDOFF.md", t)

total = sum(len(fs) for _r, _d, fs in os.walk(STAGE))
print("\nstage agora com %d arquivos" % total)

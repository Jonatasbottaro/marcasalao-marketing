"""Commit 5 da PR #62: re-pina a base nos documentos canonicos da secao 30 (ETAPA Y)
e remove as contagens auto-referenciais que mudam a cada push.

Medicoes que sustentam as mudancas (09/12/2026, git --no-optional-locks):
  origin/main                     b8156c7b  (merge da PR #61, 2026-12-09T03:50:59Z)
  feat/r42-presets-comerciais     1b2cdbe   50 exclusivos / 2 atras
  feat/hf-first-01-studio-functional f60a960 65 exclusivos / 2 atras
"""
import os
import subprocess

RAIZ = r"<RAIZ>"
STAGE = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b")
BASE = "origin/main"


def show(ref, caminho):
    r = subprocess.run(["git", "-C", RAIZ, "show", "%s:%s" % (ref, caminho)], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("git show falhou: %s:%s" % (ref, caminho))
    return r.stdout.decode("utf-8")


def substitui(texto, antigo, novo, rotulo):
    if antigo not in texto:
        raise SystemExit("ANCORA NAO ENCONTRADA: %s" % rotulo)
    if texto.count(antigo) != 1:
        raise SystemExit("ANCORA AMBIGUA (%d x): %s" % (texto.count(antigo), rotulo))
    return texto.replace(antigo, novo)


def gravar(rel, texto):
    destino = os.path.join(STAGE, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(texto)
    print("escrito %6d B  %s" % (len(texto.encode("utf-8")), rel))


# ---------- docs/INICIO-AQUI.md ----------
p = os.path.join(STAGE, "docs", "INICIO-AQUI.md")
if not os.path.isfile(p):
    gravar("docs/INICIO-AQUI.md", show(BASE, "docs/INICIO-AQUI.md"))
t = open(p, encoding="utf-8").read()

t = substitui(
    t,
    "Atualizado em 08/12/2026. Base remota consultada: main 6568f5fea6ce06ee35d98abaf50d990f2cf5ce27; "
    "R4.2 50 commits exclusivos e 0 atrás, conforme comparação GitHub. Este documento é um índice "
    "operacional, não substitui evidência executável.",
    "Atualizado em 09/12/2026. Base remota consultada: main "
    "`b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61, 09/12 03:50Z). Comparação por "
    "ancestralidade no Git, lida em 09/12/2026: `feat/r42-presets-comerciais` (ponta `1b2cdbe`) tem "
    "50 commits exclusivos e está **2 atrás** dessa base; `feat/hf-first-01-studio-functional` "
    "(ponta `f60a960`) tem 65 exclusivos e 2 atrás. A ponta da `main` muda a cada merge: conferir "
    "sempre por `git ls-remote origin refs/heads/main`, nunca por suposição. Este documento é um "
    "índice operacional, não substitui evidência executável.",
    "INICIO-AQUI base",
)

t = substitui(
    t,
    "- [CI e PRs](governanca/CI-E-PRS.md), [fluxo editorial](../WORKFLOW.md).",
    "- Preservação e restauração da estação (MKT-BACKUP-01 e 01B, 08–09/12/2026): "
    "[operacao/RESTAURACAO-POS-FORMATACAO.md](operacao/RESTAURACAO-POS-FORMATACAO.md) e o dossiê "
    "[operacao/MKT-BACKUP-01/README.md](operacao/MKT-BACKUP-01/README.md). Fila vigente: seção "
    "**BK-002** de [contexto/PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md). Veredito registrado "
    "em 09/12/2026: **GO PARCIAL — BACKUP INCOMPLETO** (há material que só existe neste computador; "
    "formatar continua fora do escopo).\n"
    "- [CI e PRs](governanca/CI-E-PRS.md), [fluxo editorial](../WORKFLOW.md).",
    "INICIO-AQUI dossie",
)
gravar("docs/INICIO-AQUI.md", t)

# ---------- docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md ----------
p = os.path.join(STAGE, "docs", "planejamento", "FINALIZACAO-HYPERFRAMES-FIRST.md")
if not os.path.isfile(p):
    gravar("docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md",
           show(BASE, "docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md"))
t = open(p, encoding="utf-8").read()

t = substitui(
    t,
    "08/12/2026. Base consultada: main 6568f5fea6ce06ee35d98abaf50d990f2cf5ce27, comparação da "
    "R4.2: +50 commits, 0 atrás.",
    "08/12/2026, base e comparações reconferidas em 09/12/2026. Base consultada: main "
    "`b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (merge da PR #61); comparação da R4.2: +50 commits "
    "exclusivos, 2 atrás.",
    "FINALIZACAO base",
)

t = substitui(
    t,
    "## Inventário preliminar",
    "## Estado da integração em 09/12/2026 (MKT-BACKUP-01B)\n"
    "Os documentos desta direção — [MKT-VIDEO-004](../decisoes/MKT-VIDEO-004-hyperframes-first-"
    "video-studio.md), este plano e [INICIO-AQUI.md](../INICIO-AQUI.md) — entraram na `main` pela "
    "PR #61 com blob idêntico ao da branch de origem (conferido por `git rev-parse`, não por "
    "mensagem de merge). **Nenhum código de HF-FIRST-01 entrou na `main`**: "
    "`platform/src/preset-media-verify.ts` não existe na base de 09/12/2026 e "
    "`feat/hf-first-01-studio-functional` (`f60a960`) segue classificado como "
    "**PRESERVADO_BRANCH_REMOTA — não homologado**. A próxima missão de produto continua sendo "
    "HF-FIRST-01, Fase 1 (primeiro fluxo utilizável no Studio), sem retomada de automações.\n"
    "\n"
    "## Inventário preliminar",
    "FINALIZACAO estado",
)
gravar("docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md", t)

# ---------- docs/README.md ----------
p = os.path.join(STAGE, "docs", "README.md")
if not os.path.isfile(p):
    gravar("docs/README.md", show(BASE, "docs/README.md"))
t = open(p, encoding="utf-8").read()

t = substitui(
    t,
    "- **Base verificada deste índice:** branch `main`, commit\n"
    "  `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` (2026-12-05 23:52Z, merge da PR #57). Consolidação\n"
    "  documental da integração em [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md). Bases\n"
    "  anteriores deste índice: `402670164d54` (2026-12-03, merge da PR #49), `f07c1c9a`",
    "- **Base verificada deste índice:** branch `main`, commit\n"
    "  `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` (2026-12-09 03:50Z, merge da PR #61). Consolidação\n"
    "  documental da integração em [contexto/ESTADO-ATUAL.md](contexto/ESTADO-ATUAL.md). Bases\n"
    "  anteriores deste índice: `6568f5fea6ce` (2026-12-05, merge da PR #57), `402670164d54`\n"
    "  (2026-12-03, merge da PR #49), `f07c1c9a`",
    "README base",
)

t = substitui(
    t,
    "  [operacao/RESTAURACAO-POS-FORMATACAO.md](operacao/RESTAURACAO-POS-FORMATACAO.md). Nenhuma\n"
    "  dessas páginas autoriza publicar, agendar, implantar ou formatar.",
    "  [operacao/RESTAURACAO-POS-FORMATACAO.md](operacao/RESTAURACAO-POS-FORMATACAO.md). Nenhuma\n"
    "  dessas páginas autoriza publicar, agendar, implantar ou formatar.\n"
    "- **Consolidação final da preservação (MKT-BACKUP-01B, 09/12/2026):** dossiê da missão em\n"
    "  [operacao/MKT-BACKUP-01/README.md](operacao/MKT-BACKUP-01/README.md) — segurança, commits e\n"
    "  pushes, pull requests e merges, resultados de testes, verificação de recuperação e pendências\n"
    "  de formatação. Fila vigente: seção **BK-002** de\n"
    "  [contexto/PROXIMOS-PASSOS.md](contexto/PROXIMOS-PASSOS.md). Veredito registrado:\n"
    "  **GO PARCIAL — BACKUP INCOMPLETO**; o pacote externo ainda depende de cópia para destino\n"
    "  autorizado pelo titular.",
    "README bullet",
)

t = substitui(
    t,
    "| Execução Windows do HyperFrames/Studio (procedimento validado) |",
    "| Dossiê da missão de preservação (MKT-BACKUP-01/01B) | "
    "[operacao/MKT-BACKUP-01/README.md](operacao/MKT-BACKUP-01/README.md) | Relatórios sanitizados; "
    "evidências brutas permanecem em `<RAIZ>/.workspace/logs/pre-format-backup/` |\n"
    "| Execução Windows do HyperFrames/Studio (procedimento validado) |",
    "README tabela",
)
gravar("docs/README.md", t)

# ---------- docs/governanca/MAPA-DOCUMENTAL.md ----------
p = os.path.join(STAGE, "docs", "governanca", "MAPA-DOCUMENTAL.md")
t = open(p, encoding="utf-8").read()

t = substitui(
    t,
    "| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Seções BK-002 no topo | "
    "propria | vigente | cabeçalhos de base re-pinados para `b8156c7b`; seções BK-001 e anteriores "
    "preservadas |",
    "| `docs/contexto/{ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md` | Seções BK-002 no topo | "
    "propria | vigente | cabeçalhos de base re-pinados para `b8156c7b`; seções BK-001 e anteriores "
    "preservadas |\n"
    "| `docs/INICIO-AQUI.md` | Porta de entrada de continuidade | propria | vigente | base "
    "re-pinada para `b8156c7b`; comparações de branch reconferidas por ancestralidade; ponteiro para "
    "o dossiê e para a fila BK-002 |\n"
    "| `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | Plano da próxima missão | propria | "
    "vigente | base re-pinada; nova seção \"Estado da integração em 09/12/2026\" |\n"
    "| `docs/README.md` | Índice central | propria | vigente | base do índice re-pinada; bullet e "
    "linha de tabela do dossiê MKT-BACKUP-01 |",
    "MAPA linhas 17",
)

t = substitui(
    t,
    "`feat/r42-presets-comerciais` citada no guia de restauração era `364f499` e é `1b2cdbe`.",
    "`feat/r42-presets-comerciais` citada no guia de restauração era `364f499` e é `1b2cdbe`; a "
    "comparação dessa branch com a `main`, registrada como \"0 atrás\" em 08/12, passa a **2 atrás** "
    "contra a base `b8156c7b` (medida por `git rev-list --left-right --count` em 09/12).",
    "MAPA correcoes",
)
gravar("docs/governanca/MAPA-DOCUMENTAL.md", t)

# ---------- contagens auto-referenciais ----------
p = os.path.join(STAGE, "docs", "contexto", "ESTADO-ATUAL.md")
t = open(p, encoding="utf-8").read()
t = substitui(
    t,
    "**Esta PR (#62) também é exclusivamente documental** (12 arquivos,\n"
    "    nenhum código):",
    "**Esta PR (#62) também é exclusivamente documental** (somente arquivos\n"
    "    sob `docs/`, nenhum código):",
    "ESTADO contagem",
)
gravar("docs/contexto/ESTADO-ATUAL.md", t)

p = os.path.join(STAGE, "docs", "contexto", "HANDOFF.md")
t = open(p, encoding="utf-8").read()
t = substitui(
    t,
    "consolidação documental da **PR #62** (12 arquivos, nenhum código) é publicada em seguida; a",
    "consolidação documental da **PR #62** (somente arquivos sob `docs/`, nenhum código) é\n"
    "  publicada em seguida; a",
    "HANDOFF contagem",
)
gravar("docs/contexto/HANDOFF.md", t)

print("\ncommit 5 preparado no stage:", len(os.listdir(STAGE)), "pastas de entrada")

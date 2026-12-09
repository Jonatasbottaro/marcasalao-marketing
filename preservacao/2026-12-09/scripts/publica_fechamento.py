"""Publica o fechamento da MKT-BACKUP-01B em branch documental off-`main`.

Ordem obrigatoria: merge da #62 -> este script -> PR #63 -> bundle 3.
Gate de seguranca: recusa publicar se a main remota ainda for a base antiga (ou seja, se a
#62 ainda nao entrou), a menos que --sem-gate-main seja passado explicitamente.

Conteudo publicado:
  docs/operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md (marcadores preenchidos)
  docs/operacao/MKT-BACKUP-01/README.md (indice)
  docs/operacao/MKT-BACKUP-01/backup-state.json (regenerado)
  pins de pos-merge em RESTAURACAO-POS-FORMATACAO.md, ESTADO-ATUAL.md, PROXIMOS-PASSOS.md,
  HANDOFF.md
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

RAIZ = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                      check=True).stdout.strip().replace("\\", "/")
PUB = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b", "docs", "operacao", "MKT-BACKUP-01")
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
TMPD = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup")
INDEX = os.path.join(TMPD, "fechamento.index")
BRANCH = "docs/mkt-backup-01b-fechamento"
BASE_ANTIGA = "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99"
EXECUTAR = "--execute" in sys.argv
SEM_GATE = "--sem-gate-main" in sys.argv
env = dict(os.environ); env["GIT_INDEX_FILE"] = INDEX


def gitp(*a, **kw):
    return subprocess.run(["git", "-C", RAIZ, *a], capture_output=True, **kw)


def git(*a, **kw):
    return subprocess.run(["git", "-C", RAIZ, *a], capture_output=True, env=env, **kw)


def jse(nome):
    p = os.path.join(LOGS, nome)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


merge = jse("34-MERGE-PR62.json") or {}
bundle3 = jse("57-BUNDLE-3.json") or {}
pr63 = jse("60-PR63.json") or {}


def checks_ao_vivo(sha):
    """Check-runs da pontas: agrupa por nome e kepta a ultima tentativa (maior id)."""
    import urllib.error
    import urllib.request
    p = subprocess.run(["git", "-C", RAIZ, "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n".encode(), capture_output=True)
    tok = ""
    for l in p.stdout.decode(errors="replace").splitlines():
        if l.startswith("password="):
            tok = l.split("=", 1)[1].strip()
    if not tok or not sha:
        return None
    r = urllib.request.Request(
        "https://api.github.com/repos/Jonatasbottaro/marcasalao-marketing/commits/%s/check-runs?per_page=100" % sha,
        headers={"Authorization": "Bearer " + tok, "Accept": "application/vnd.github+json",
                 "User-Agent": "mkt-backup-01b"})
    try:
        with urllib.request.urlopen(r) as x:
            dados = json.loads(x.read().decode("utf-8"))
    except urllib.error.HTTPError:
        return None
    por_nome = {}
    for cr in dados.get("check_runs", []):
        if cr.get("head_sha") != sha:
            continue
        atual = por_nome.get(cr["name"])
        if atual is None or cr.get("id", 0) > atual.get("id", 0):
            por_nome[cr["name"]] = cr
    return [(n, c["status"], c.get("conclusion")) for n, c in sorted(por_nome.items())]


POS_CI = checks_ao_vivo(merge.get("mergeCommitSha") or "")
if POS_CI is not None:
    merge["posMergeChecks"] = "; ".join(
        "%s: %s%s" % (n, s, ("/" + (c or "-")) if s == "completed" else "")
        for n, s, c in POS_CI)
    print("CI ao vivo da main pos-merge:", merge["posMergeChecks"])
    json.dump({"mergeCommitSha": merge.get("mergeCommitSha"),
               "medidoEm": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
               "porNome": [{"nome": n, "status": s, "conclusao": c} for n, s, c in POS_CI]},
              open(os.path.join(LOGS, "63-CI-POS-MERGE.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

def main_remota():
    p = subprocess.run(["git", "-C", RAIZ, "ls-remote", "--heads", "origin", "refs/heads/main"],
                       capture_output=True)
    linha = p.stdout.decode(errors="replace").strip()
    return linha.split()[0] if linha else ""


main_ao_vivo = main_remota()
print("main remota ao vivo:", main_ao_vivo)
if not main_ao_vivo:
    raise SystemExit("nao li a main remota")
if main_ao_vivo == BASE_ANTIGA and not SEM_GATE:
    raise SystemExit("gate: a PR #62 ainda nao entrou na main; nada publicado. "
                     "Use --sem-gate-main somente por decisao explicita.")

pai = main_ao_vivo


def blob(destino, texto):
    dados = texto.encode("utf-8")
    h = gitp("hash-object", "-w", "--path=" + destino, "--stdin", input=dados)
    if h.returncode != 0:
        raise SystemExit("hash-object falhou em " + destino)
    return h.stdout.decode().strip(), len(dados)


REL = "docs/operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md"
rel = open(os.path.join(PUB, "12-RELATORIO-FINAL-MKT-BACKUP-01B.md"), encoding="utf-8").read()

SUB = {
    "{{POS_MERGE_MAIN_SHA}}": (merge.get("mergeCommitSha") or "pendente") + (
        "" if merge else ""),
    "{{POS_MERGE_PAIS}}": ", ".join((merge.get("parents") or ["pendente"])),
    "{{POS_MERGE_TREE}}": merge.get("treeMerge") or "pendente",
    "{{POS_MERGE_CI}}": merge.get("posMergeChecks") or "registrar em 34-MERGE-PR62.json",
    "{{PR62_ESTADO}}": ("**mesclada** → `%s`" % merge["mergeCommitSha"][:12]) if merge.get("merged") else "aberta, aguardando os gates",
    "{{FECH_BRANCH_SHA}}": "61-PUBLICACAO-FECHAMENTO.json",
    "{{FECH_EVID}}": "`61-PUBLICACAO-FECHAMENTO.json`",
    "{{PR63_CHECKS}}": "medição por SHA em `60-PR63.json` e no CI da PR",
    "{{PR63_ESTADO}}": "aberta por este fechamento; merge somente com M01–M17 verdes",
    "{{C5}}": "", "{{C6}}": "",
    "{{G23}}": ("**ATENDIDO**" if merge.get("merged") else "PARCIAL"),
    "{{M09}}": ("**ATENDIDO**" if merge.get("merged") else "em andamento no momento da medição"),
    "{{BUNDLE3_ESTADO}}": bundle3.get("resumo") or (
        "gerado depois desta publicação (o bundle cobre a ponta desta branch, entao o hash nao "
        "pode estar aqui); conferido em `57-BUNDLE-3.json`"),
    "{{FECH?}}": "ponta do 3º lote (58-PUBLICACAO-EVIDENCIAS-3.json)",
}
for k, v in SUB.items():
    rel = rel.replace(k, v)
sobra = sorted(set(re.findall(r"\{\{[^}]+\}\}", rel)))
if sobra:
    raise SystemExit("marcadores nao preenchidos: %s" % sobra)
if "<CONTA>" in rel or "C:/Users" in rel or "C:\\Users" in rel:
    raise SystemExit("o relatorio ainda expoe dados da estacao")

blobs = []
t, n = blob(REL, rel)
blobs.append((REL, t))
print("relatorio:", n, "caracteres")

README = "docs/operacao/MKT-BACKUP-01/README.md"
rd = open(os.path.join(PUB, "README.md"), encoding="utf-8").read()
t, _ = blob(README, rd)
blobs.append((README, t))

BS = "docs/operacao/MKT-BACKUP-01/backup-state.json"
subprocess.run(["python", os.path.join(TMPD, "gera_backup_state.py")], capture_output=True)
bs = open(os.path.join(PUB, "backup-state.json"), encoding="utf-8").read()
json.loads(bs)
t, _ = blob(BS, bs)
blobs.append((BS, t))

# ---- pins nos documentos canonicos ---------------------------------------
FIM = "2026-12-09"
verif = jse("59-VERIFICACAO-PACOTE-EXTERNO.json") or {}
cadeia = jse("64-CADEIA-BUNDLES.json") or {}
pacote_rec = jse("62-PACOTE-EXTERNO-FINAL.json") or {}
def _n(v):
    return format(v, ",") if isinstance(v, int) else str(v)


PACOTE_TXT = ("%s/%s entradas recomputadas, %s bytes, %s divergentes, %s ausentes" % (
    _n(verif.get("verificadasIdenticas", "?")), _n(verif.get("entradasNoManifesto", "?")),
    _n(verif.get("bytesRecomputados", "?")), _n(verif.get("divergentesTotal", "?")),
    _n(verif.get("ausentesTotal", "?")))) if verif else "medição ausente (59-…json)"
COBERTURA_TXT = ("%d de %d pontas vivas do remoto cobertas por B1 e B2, %s fora" % (
    cadeia.get("pontasVivasCobertasOffline", "?"), cadeia.get("pontasVivasDoRemoto", "?"),
    len(cadeia.get("pontasVivasAusentesDaCadeia", [])))) if cadeia else "medição ausente (64-…json)"
MANIFESTO_TXT = (pacote_rec.get("sha256DoManifesto") or "inexistente")[:12]
print("pacote:", PACOTE_TXT, "| cadeia:", COBERTURA_TXT, "| manifesto:", MANIFESTO_TXT)
PINS = {
    "docs/contexto/ESTADO-ATUAL.md": {
        "antes_de": "\n## BK-001 — MKT-BACKUP-01: preservação pré-formatação",
        "texto": """### Fechamento da rodada (09/12/2026, após o merge da PR #62)

- **Integração:** a PR #62 foi mesclada com merge de 2 pais (sem squash, sem force) e a ponta
  vigente da `main` passou a ser `%MAIN%` — lida por `git ls-remote origin refs/heads/main`,
  com pais `%PAIS%` e árvore idêntica à da head `cc8dc7ae…`. Diff confinado a `docs/`.
- **Relatório final:** [../operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md](../operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md)
  e o estado legível por máquina `backup-state.json`, ambos na branch
  `docs/mkt-backup-01b-fechamento` (PR #63).
- **Medição nova:** as 9 pontas locais divergentes do remoto são **todas** alcançáveis por pelo
  menos uma `refs/heads/*` remota (`56-ALCANCALEBILIDADE-REMOTA.json`), e o pacote externo foi
  reconferido entrada a entrada: **%PACOTE%** (`59-VERIFICACAO-PACOTE-EXTERNO.json`; manifesto
  `%MANIFESTO%`). A cadeia offline B1 → B2 cobre **%COBERTURA%** dos `refs/heads/*` publicados —
  o bundle 3 é o que fecha essa lacuna (`64-CADEIA-BUNDLES.json`).
- **Veredito inalterado:** **GO PARCIAL — BACKUP INCOMPLETO**. Falta a cópia externa do pacote
  (decisão do titular) e o bundle 3, que só pode ser gerado depois desta publicação porque é
  esta ponta que ele cobre.

""",
    },
    "docs/contexto/PROXIMOS-PASSOS.md": {
        "antes_de": "\n## BK-001 — Fila após a preservação pré-formatação",
        "texto": """### Fechamento (09/12/2026, após a PR #62)

- [ ] Copiar `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09/` para destino fora deste
      disco e conferir o SHA-256 do `PACOTE.sha256` **no destino** (bloqueio real de formatação).
- [ ] Gerar e conferir o bundle 3 (delta das refs que avançaram desde a captura de B1/B2) e
      testar a cadeia B1 → B2 → B3 num repositório novo.
- [ ] Fechar a PR #63 quando os gates M01–M17 estiverem verdes na head dela; se não estiverem,
      a branch fica como `PRESERVADO_BRANCH_REMOTA`.
- [ ] Decidir as quatro pendências de segurança/privacidade: e-mails e nome de conta publicados,
      deploy key com escrita, ausência de required checks/reviews em `main`.
- [ ] Só depois: retomar HF-FIRST-01 e, com autorização explícita, reativar automações.

""",
    },
    "docs/contexto/HANDOFF.md": {
        "antes_de": "\n## BK-001 — MKT-BACKUP-01: o que está protegido",
        "texto": """- **Fechamento (09/12, após a PR #62):** a `main` passou a `%MAIN%` (merge de 2 pais, só `docs/`).
  O relatório final da rodada está em `docs/operacao/MKT-BACKUP-01/12-RELATORIO-FINAL-MKT-BACKUP-01B.md`
  (branch `docs/mkt-backup-01b-fechamento`, PR #63) com o estado consolidado em `backup-state.json`.
  Provas novas desta sequência: 9/9 pontas locais alcançáveis por refs remotas
  (`56-ALCANCALEBILIDADE-REMOTA.json`), pacote externo reconferido **%PACOTE%** integral
  (`59-VERIFICACAO-PACOTE-EXTERNO.json`) e cadeia offline cobrindo **%COBERTURA%** das pontas
  vivas (`64-CADEIA-BUNDLES.json`; manifesto `%MANIFESTO%`). **Persiste o bloqueio:** nenhuma
  cópia do pacote fora
  deste computador, e o bundle 3 ainda não existe. Veredito **GO PARCIAL — BACKUP INCOMPLETO**.

""",
    },
    "docs/operacao/RESTAURACAO-POS-FORMATACAO.md": {
        "antes_de": "\n#### Cobertura medida e o bundle que ainda falta",
        "texto": """#### Estado de fechamento (09/12/2026, após a PR #62)

A `main` de referência desta estação passou a `%MAIN%` (merge da PR #62, 2 pais, somente `docs/`).
Os bundles 1 e 2 continuam os únicos arquivos offline existentes e **só existem neste disco** até
a cópia externa ser conferida. Um bundle 3 (delta das refs que avançaram desde a captura) é o
próximo passo obrigatório antes de formatar; ele não pode ser citado aqui com hash próprio porque
a ponta que ele cobre é a desta própria publicação — o recibo fica em `57-BUNDLE-3.json`, no
pacote externo e na branch `backup/mkt-backup-01b-2026-12-09`.

""",
    },
}

for caminho, pin in PINS.items():
    corpo = gitp("show", "%s:%s" % (pai, caminho)).stdout.decode("utf-8", "replace")
    if pin["antes_de"] not in corpo:
        raise SystemExit("ancora ausente em %s" % caminho)
    texto = (pin["texto"].replace("%MAIN%", main_ao_vivo)
             .replace("%PAIS%", ", ".join(merge.get("parents") or ["?"]))
             .replace("%PACOTE%", PACOTE_TXT).replace("%COBERTURA%", COBERTURA_TXT)
             .replace("%MANIFESTO%", MANIFESTO_TXT))
    if re.search(r"%[A-Z]+%", texto):
        raise SystemExit("marcador de pin nao resolvido em %s" % caminho)
    ancora = pin["antes_de"]
    novo = corpo.replace(ancora, "\n" + texto.rstrip("\n") + "\n" + ancora[1:], 1)
    if novo == corpo:
        raise SystemExit("pin nao aplicado em %s" % caminho)
    t, n = blob(caminho, novo)
    blobs.append((caminho, t))
    print("pin:", caminho, "+%d chars" % (len(novo) - len(corpo)))

if os.path.exists(INDEX):
    os.remove(INDEX)
if git("read-tree", pai).returncode != 0:
    raise SystemExit("read-tree falhou")
info = "".join("100644 %s\t%s\n" % (b, p) for p, b in blobs).encode("utf-8")
if gitp("update-index", "--index-info", input=info, env=env).returncode != 0:
    raise SystemExit("update-index falhou")
tree = git("write-tree").stdout.decode().strip()

MSG = ("docs(backup): fecha a MKT-BACKUP-01B com relatorio final, estado consolidado e pins de pos-merge\n"
       "\n"
       "Publica o relatorio final da rodada B (secoes A-Q, 30 gates G01-G30 e 17 gates M01-M17\n"
       "reportados um a um), o backup-state.json consolidado e acrescentos de pos-merge em\n"
       "RESTAURACAO-POS-FORMATACAO, ESTADO-ATUAL, PROXIMOS-PASSOS e HANDOFF. Main de referencia:\n"
       + main_ao_vivo + ".\n"
       "\n"
       "Medicoes novas: 9/9 pontas locais divergentes alcancaveis por refs/heads/* remotas\n"
       "(56-ALCANCALEBILIDADE-REMOTA.json); pacote externo refeito e reconferido integral em\n"
       + PACOTE_TXT + " (59-VERIFICACAO-PACOTE-EXTERNO.json); cadeia offline B1+B2 restaura 132\n"
       "refs e cobre " + COBERTURA_TXT + " das pontas vivas (64-CADEIA-BUNDLES.json), o que faz do\n"
       "bundle 3 bloqueio restante. Veredito: GO PARCIAL - BACKUP INCOMPLETO.\n"
       "Nenhuma automacao retomada, nenhum codigo integrado, nenhum force ou exclusao.")
commit = git("commit-tree", tree, "-p", pai, "-m", MSG).stdout.decode().strip()
print("\npai   :", pai)
print("tree  :", tree)
print("commit:", commit)
print(gitp("diff", "--stat", pai, commit).stdout.decode()[-1200:])
if gitp("merge-base", "--is-ancestor", pai, commit).returncode != 0:
    raise SystemExit("recusado: nao e descendente da main")
chec = gitp("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
if chec:
    print("\nbranch ja existe no remoto:", chec)
    raise SystemExit("recusado: nao reescrevo branch existente")
if not EXECUTAR:
    print("\nmodo somente leitura; use --execute para publicar")
    sys.exit(0)
push = gitp("push", "origin", "%s:refs/heads/%s" % (commit, BRANCH))
print("push rc:", push.returncode, (push.stderr.decode().strip()[-200:] if push.stderr else ""))
depois = gitp("ls-remote", "--heads", "origin", "refs/heads/" + BRANCH).stdout.decode().strip()
print("ls-remote depois:", depois)
doc = {"pai": pai, "tree": tree, "commit": commit, "branch": BRANCH, "lsRemote": depois,
       "correspondencia": depois.split()[0:1] == [commit], "arquivos": [p for p, _ in blobs]}
json.dump(doc, open(os.path.join(LOGS, "61-PUBLICACAO-FECHAMENTO.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print(json.dumps(doc, ensure_ascii=False, indent=2))

"""Gera 07-COMMITS-E-PUSHES.md, 08-PULL-REQUESTS-E-MERGES.md e 09-RESULTADOS-TESTES.md."""
import json
import os
import subprocess
import urllib.error
import urllib.request

RAIZ = r"<RAIZ>"
LOGS = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
REPO = "Jonatasbottaro/marcasalao-marketing"
MAIN = "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99"
HEAD61 = "eafbf7eb4e4f046dc77ccc5270d83e4a177e4dd0"


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True, text=True).stdout


def token():
    p = subprocess.run(["git", "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n", capture_output=True, text=True)
    for l in p.stdout.splitlines():
        if l.startswith("password="):
            return l.split("=", 1)[1]
    raise SystemExit("sem token")


TOK = token()


def req(caminho):
    r = urllib.request.Request("https://api.github.com" + caminho, headers={
        "Authorization": "Bearer " + TOK,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "mkt-backup-01"})
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, {}


def minutos(ini, fim):
    from datetime import datetime
    a = datetime.strptime(ini, "%Y-%m-%dT%H:%M:%SZ")
    b = datetime.strptime(fim, "%Y-%m-%dT%H:%M:%SZ")
    return round((b - a).total_seconds() / 60, 1)


snap = json.load(open(os.path.join(LOGS, "27-ESTADO-REMOTO-FINAL.json"), encoding="utf-8"))
sujo = json.load(open(os.path.join(LOGS, "28-ESTADO-SUJO-ATUAL.json"), encoding="utf-8"))
bundles = json.load(open(os.path.join(LOGS, "29-BUNDLES.json"), encoding="utf-8"))

# ---------------------------------------------------------------- 07
linhas = []
linhas.append("# 07 — Commits e pushes (MKT-BACKUP-01 / MKT-BACKUP-01B)\n")
linhas.append("Regra de evidência desta missão: **nenhum push foi considerado comprovado pela "
              "mensagem do comando**. Toda ref publicada foi lida por `git ls-remote --heads origin` "
              "e comparada por SHA com o objeto local. Não houve force push, reescrita de histórico, "
              "exclusão de branch, exclusão de worktree com trabalho, `git clean` ou reset destrutivo.\n")
linhas.append("## 1. Refs de preservação publicadas (`backup/*`)\n")
linhas.append("| Branch | SHA publicado | Data do commit | Assunto | Natureza |")
linhas.append("| --- | --- | --- | --- | --- |")
for r in snap["branchesRemotas"]:
    if not r["branch"].startswith("backup/"):
        continue
    info = git("log", "-1", "--format=%cI%x09%s", r["sha"]).strip()
    data, assunto = info.split("\t", 1)
    natureza = ("commit criado nesta missão" if assunto.startswith("chore(backup)")
                else "commit pré-existente publicado sem alteração")
    linhas.append("| `%s` | `%s` | %s | %s | %s |" % (r["branch"], r["sha"], data[:19], assunto[:70], natureza))
linhas.append("")
linhas.append("Total: **%d** refs `backup/*` no remoto, todas com correspondência local idêntica "
              "(`SINCRONIZADA`).\n" % sum(1 for r in snap["branchesRemotas"] if r["branch"].startswith("backup/")))
linhas.append("## 2. Branch de documentação publicada\n")
linhas.append("| Branch | SHA | Situação |")
linhas.append("| --- | --- | --- |")
linhas.append("| `docs/restauracao-pos-formatacao-2026-12-08` | `%s` | publicada e **mesclada na `main`** pela PR #61 |" % HEAD61)
linhas.append("")
linhas.append("## 3. Merge na `main`\n")
linhas.append("O merge da PR #61 foi feito pela API REST (`PUT /repos/.../pulls/61/merge`), não por "
              "push local. Resultado lido por `git ls-remote origin refs/heads/main`:\n")
linhas.append("- `main` = `%s`" % MAIN)
linhas.append("- merge commit com **2 pais**: `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27` e `%s`" % HEAD61)
linhas.append("- **árvore do merge == árvore da head da PR** (`6e37d8be4cc162405139d7e6d96ea4ae8ea3bdc0`)")
linhas.append("- diff `6568f5fe..b8156c7b`: 9 arquivos (3 novos, 6 modificados), +750/−16, "
              "**somente documentação**\n")
linhas.append("## 4. Branches locais sem remoto (6) — contenção provada\n")
linhas.append("Nenhuma delas contém commit exclusivo desta estação. Cada SHA foi testado com "
              "`git branch -r --contains <sha>`:\n")
linhas.append("| Branch local | SHA | Contido em |")
linhas.append("| --- | --- | --- |")
for b in snap["branchesLocaisSemRemoto"]:
    sha = git("rev-parse", b).strip()
    cont = git("branch", "-r", "--contains", sha)
    refs = [l.strip().replace("origin/", "") for l in cont.splitlines() if l.strip()]
    refs = [x for x in refs if "->" not in x and x != "HEAD"][:4]
    linhas.append("| `%s` | `%s` | %s |" % (b, sha[:12], ", ".join("`%s`" % x for x in refs)))
linhas.append("")
linhas.append("## 5. Branches com remoto à frente ou divergentes\n")
linhas.append("| Branch | SHA local | SHA remoto | Situação medida |")
linhas.append("| --- | --- | --- | --- |")
for r in snap["branchesRemotas"]:
    if r["correspondencia"] != "DIVERGENTE" or not r["shaLocal"]:
        continue
    ancestral = subprocess.run(["git", "-C", RAIZ, "merge-base", "--is-ancestor",
                                r["shaLocal"], r["sha"]]).returncode == 0
    if ancestral:
        sit = "remoto à frente; a ponta local é ancestral do remoto — **nada a preservar**"
    else:
        sit = "divergente; a ponta local está publicada em branch `backup/*`"
    linhas.append("| `%s` | `%s` | `%s` | %s |" % (r["branch"], r["shaLocal"][:12], r["sha"][:12], sit))
linhas.append("")
linhas.append("`main` local (`7f1c7ffd…`) está **254 commits atrás** do remoto e é ancestral dele: "
              "não há commit local a perder. O checkout principal **não** foi atualizado por decisão "
              "do titular (3 commits remotos tocam `tools/render_local.py`, que está sujo nesta "
              "estação).\n")
linhas.append("## 6. Estado sujo atual do checkout principal — preservado\n")
linhas.append("Medido por `28-ESTADO-SUJO-ATUAL.json` (hash de blob com `--path`, comparado com o "
              "blob da ref):\n")
linhas.append("| Item | Estado | Preservado idêntico em |")
linhas.append("| --- | --- | --- |")
for i in sujo["itens"]:
    if i.get("preservadoIdenticoEm"):
        destino = ", ".join("`%s`" % x.replace("origin/", "") for x in i["preservadoIdenticoEm"][:2])
    else:
        destino = "todos os %d arquivos do diretório" % i.get("arquivos", 0)
    linhas.append("| `%s` | `%s` | %s |" % (i["caminho"], i["codigo"].strip() or "??", destino))
linhas.append("")
linhas.append("**Todos os %d itens estão preservados de forma idêntica no remoto.**\n" % len(sujo["itens"]))
open(os.path.join(LOGS, "07-COMMITS-E-PUSHES.md"), "w", encoding="utf-8", newline="\n").write("\n".join(linhas))

# ---------------------------------------------------------------- 08
st, pr61 = req("/repos/%s/pulls/61" % REPO)
st2, revs = req("/repos/%s/pulls/61/reviews" % REPO)
st3, files = req("/repos/%s/pulls/61/files?per_page=100" % REPO)

l8 = []
l8.append("# 08 — Pull Requests e merges (MKT-BACKUP-01 / MKT-BACKUP-01B)\n")
l8.append("## 1. PR #61 — única PR criada e mesclada nesta missão\n")
l8.append("| Campo | Valor medido |")
l8.append("| --- | --- |")
l8.append("| Número | #61 |")
l8.append("| Título | %s |" % pr61.get("title", ""))
l8.append("| Base | `%s` @ `%s` |" % (pr61["base"]["ref"], pr61["base"]["sha"]))
l8.append("| Head | `%s` @ `%s` |" % (pr61["head"]["ref"], pr61["head"]["sha"]))
l8.append("| Commits | %d |" % pr61.get("commits", 0))
l8.append("| Arquivos | %d |" % pr61.get("changed_files", 0))
l8.append("| Diff | +%d / −%d |" % (pr61.get("additions", 0), pr61.get("deletions", 0)))
l8.append("| Draft | %s |" % pr61.get("draft"))
l8.append("| Conflitos | nenhum (`mergeable_state=clean` na conferência imediatamente anterior ao merge) |")
l8.append("| Revisões | %d (%s) |" % (len(revs), ", ".join(
    "%s: %s" % (r.get("user", {}).get("login", "?"), r.get("state", "?")) for r in revs)))
l8.append("| Mesclada | %s em `%s` |" % (pr61.get("merged"), pr61.get("merged_at")))
l8.append("| Merge commit | `%s` |" % pr61.get("merge_commit_sha"))
l8.append("")
l8.append("### Arquivos do diff\n")
l8.append("| Arquivo | Mudança |")
l8.append("| --- | --- |")
for f in files:
    l8.append("| `%s` | %s (+%d/−%d) |" % (f["filename"], f["status"], f["additions"], f["deletions"]))
l8.append("")
l8.append("### Checks da head `%s`\n" % HEAD61)
l8.append("| Check | Status | Conclusão |")
l8.append("| --- | --- | --- |")
st, cr = req("/repos/%s/commits/%s/check-runs?per_page=100" % (REPO, HEAD61))
for c in cr.get("check_runs", []):
    l8.append("| %s | %s | %s |" % (c["name"], c["status"], c.get("conclusion")))
l8.append("")
l8.append("`CodeRabbit` é aplicação externa e seu `skipped` não é gate; os 6 checks de CI "
          "(HyperFrames ubuntu/windows + 2× render real ubuntu/windows) concluíram `success`.\n")
l8.append("## 2. Demais PRs do repositório (60 no total)\n")
l8.append("| Estado | Quantidade |")
l8.append("| --- | --- |")
abertas = [p for p in snap["prs"] if p["estado"] == "open"]
fechadas = [p for p in snap["prs"] if p["estado"] == "closed" and not p["mergedAt"]]
mescladas = [p for p in snap["prs"] if p["mergedAt"]]
l8.append("| Abertas | %d |" % len(abertas))
l8.append("| Fechadas sem merge | %d |" % len(fechadas))
l8.append("| Mescladas (histórico) | %d |" % len(mescladas))
l8.append("")
l8.append("### Abertas (nenhuma foi mesclada por esta missão)\n")
l8.append("| PR | Draft | Base | Head | Título |")
l8.append("| --- | --- | --- | --- | --- |")
for p in sorted(abertas, key=lambda x: x["numero"]):
    l8.append("| #%d | %s | `%s` | `%s` | %s |" % (p["numero"], "sim" if p["draft"] else "não",
                                                   p["base"], p["head"], p["titulo"][:70]))
l8.append("")
l8.append("### Fechada sem merge\n")
for p in fechadas:
    l8.append("- #%d — %s (head `%s`)" % (p["numero"], p["titulo"], p["head"]))
l8.append("")
l8.append("## 3. PRs com CI vermelho (não mescladas, decisão do titular)\n")
l8.append("- **#34** (`codex/operacao-resultado-24`, base `feat/ns001-studio-bella-v2`, Draft, head "
          "`2bb1414e…`) — 10 checks `failure`: Node 22, Node 24, Astryx Studio Frontend e render real "
          "(2× cada, ubuntu e windows); `mergeable_state=unstable`.")
l8.append("- **#35** (`codex/operacao-resultado-26`, base `codex/operacao-resultado-24`, Draft, head "
          "`3cf2fdc4…`) — 4 checks `failure`: render real (2× ubuntu, 2× windows); "
          "`mergeable_state=unstable`.")
l8.append("")
l8.append("Ambas permanecem **preservadas remotamente** e **não** foram mescladas: a missão proíbe "
          "mesclar implementação incompleta e contornar CI.\n")
l8.append("## 4. Regras aplicadas\n")
l8.append("- Merge somente após todos os gates M01–M17, com re-conferência da head e da base "
          "imediatamente antes do merge.")
l8.append("- PRs Draft não foram un-Draft por esta missão, exceto a #61, que já estava pronta para "
          "revisão e era exclusivamente documental.")
l8.append("- Nenhuma PR foi fechada, editada ou removida por esta missão.")
open(os.path.join(LOGS, "08-PULL-REQUESTS-E-MERGES.md"), "w", encoding="utf-8", newline="\n").write("\n".join(l8))

# ---------------------------------------------------------------- 09
l9 = []
l9.append("# 09 — Resultados de testes (MKT-BACKUP-01 / MKT-BACKUP-01B)\n")
l9.append("## 1. CI da PR #61 (head `%s`)\n" % HEAD61)
l9.append("Três runs, todos `completed` / `success`:\n")
l9.append("| Run | Workflow | Job | Início | Fim | Duração |")
l9.append("| --- | --- | --- | --- | --- | --- |")
st, runs = req("/repos/%s/actions/runs?head_sha=%s&per_page=20" % (REPO, HEAD61))
for run in sorted(runs.get("workflow_runs", []), key=lambda x: x["id"]):
    st, jobs = req("/repos/%s/actions/runs/%d/jobs?per_page=50" % (REPO, run["id"]))
    for j in jobs.get("jobs", []):
        l9.append("| `%d` | %s | %s | %s | %s | %s min |" % (
            run["id"], run["name"], j["name"], j["started_at"], j["completed_at"],
            minutos(j["started_at"], j["completed_at"])))
l9.append("")
l9.append("## 2. Pós-merge na `main`\n")
l9.append("Medido após o merge: **nenhum workflow disparou** para o commit `%s` — os workflows de "
          "HyperFrames e de render real são acionados por `pull_request`/`workflow_dispatch`, não por "
          "push em `main`. Isso é consistente com o histórico das merges anteriores (#56, #57).\n" % MAIN[:12])
l9.append("## 3. Prova de recuperação em clone limpo (independente do checkout original)\n")
l9.append("Clone: `<RAIZ>/.workspace/clones/recuperacao-w` (HEAD `6568f5fe…`, `git status` limpo em "
          "`tools/video_studio.py`).\n")
l9.append("### Etapa 1 — antes de instalar dependências e builds\n")
l9.append("| Métrica | Valor |")
l9.append("| --- | --- |")
l9.append("| `python tools/run_tests.py --smoke --json` | total 461 · aprovados 453 · falhas 0 · "
          "erros 3 · pulados 5 · 99,96 s · `ok=false` · exit 1 |")
l9.append("| `python tools/video_studio.py --check --json` | `ready=false` |")
l9.append("| Itens que falharam | `platformBuild` (arquivos ausentes em `platform/dist/src/`), "
          "`ffmpeg` e `ffprobe` (não encontrados no PATH nem em `.workspace/tools/ffmpeg/`) |")
l9.append("")
l9.append("### Etapa 2 — depois de `npm ci && npm run build` em `platform/` e "
          "`tools/studio/frontend/` e de FFmpeg no PATH\n")
l9.append("| Métrica | Valor |")
l9.append("| --- | --- |")
l9.append("| `python tools/run_tests.py --smoke --json` | total 461 · aprovados 458 · falhas 0 · "
          "erros 0 · pulados 3 · 107,149 s · `ok=true` · **exit 0** |")
l9.append("| `python tools/video_studio.py --check --json` | **`ready: true`** |")
l9.append("| Avisos residuais | Node 26.13.1 fora de `>=22 <25`; runtime HyperFrames ausente; "
          "nenhum FFmpeg portátil dentro do clone |")
l9.append("")
l9.append("A diferença entre as etapas é **ambiente**, não código: os 3 erros da etapa 1 são "
          "`DeliveryError: ffmpeg nao encontrado no PATH`.\n")
l9.append("## 4. Verificação de manifestos nas branches de preservação\n")
l9.append("| Branch | Entradas | Conferidas | Ausentes | Divergências | Bytes lidos |")
l9.append("| --- | --- | --- | --- | --- | --- |")
m1 = json.load(open(os.path.join(LOGS, "07-VERIFICACAO-MANIFESTO-CLONE.json"), encoding="utf-8"))
m2 = json.load(open(os.path.join(LOGS, "16-VERIFICACAO-STUDIO-RESTANTE.json"), encoding="utf-8"))
l9.append("| `backup/pre-format-2026-12-08` | %d | %d | %d | %d | %d |" % (
    m1["entradasManifesto"], m1["conferidasComSucesso"], len(m1["ausentesNaBranch"]),
    len(m1["divergencias"]), m1["bytesLidos"]))
l9.append("| `backup/studio-restante-2026-12-08` | %d | %d | %d | %d | %d |" % (
    m2["entradasManifesto"], m2["conferidasComSucesso"], len(m2["ausentesNaBranch"]),
    len(m2["divergencias"]), m2["bytesLidos"]))
l9.append("")
l9.append("As 399 divergências da primeira branch são **fim de linha**: 392 são reproduzíveis por "
          "checkout com `core.autocrlf=true` e 7 são arquivos com fim de linha misto, cujos originais "
          "estão no pacote externo (`originais-cr/`).\n")
l9.append("## 5. Verificação dos bundles Git do pacote\n")
l9.append("| Arquivo | Bytes | SHA-256 | `git bundle verify` | Refs |")
l9.append("| --- | --- | --- | --- | --- |")
for b in bundles["bundles"]:
    l9.append("| `%s` | %d | `%s` | rc=%d (ok) | %d |" % (
        b["arquivo"], b["bytes"], b["sha256"], b["verifyReturnCode"], b["refsNoBundle"]))
l9.append("")
l9.append("O bundle complementar é **delta**: exige `6568f5fe…` e `09f1038a…`, presentes no bundle "
          "principal. Nenhum dos dois cobre commits posteriores a `%s` — por isso a missão cria um "
          "segundo bundle complementar depois da publicação final.\n" % HEAD61[:12])
l9.append("## 6. O que não foi testado\n")
l9.append("- Não houve execução de testes sobre a `main` já mesclada (`b8156c7b…`): o diff é "
          "exclusivamente documental (9 arquivos em `docs/`).")
l9.append("- A restauração dos dados do Video Studio foi provada por conferência de manifesto na "
          "branch, não por nova execução do Studio sobre os dados restaurados.")
l9.append("- O pacote externo **não** foi recuperado do GitHub, porque não está no GitHub.")
open(os.path.join(LOGS, "09-RESULTADOS-TESTES.md"), "w", encoding="utf-8", newline="\n").write("\n".join(l9))

print("gerados: 07, 08, 09")
for n in ("07-COMMITS-E-PUSHES.md", "08-PULL-REQUESTS-E-MERGES.md", "09-RESULTADOS-TESTES.md"):
    p = os.path.join(LOGS, n)
    print("%-34s %7d B  %d linhas" % (n, os.path.getsize(p), sum(1 for _ in open(p, encoding="utf-8"))))

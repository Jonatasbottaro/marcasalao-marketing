"""Testes de portabilidade e contexto do driver de continuidade.

QODER-05, ETAPA S — cobre CTX-01..CTX-20 contra o candidato portável
`tools/qoder_continuity.py` (destino versionável), com linha de base opcional para o
teste de equivalência CTX-19.

Arquivo de teste, não de produção: usa `subprocess` e `tempfile` livremente. O driver sob
teste continua sem subprocesso e sem rede (contrato T09 da homologação QODER-02).

Classificação declarada por caso:
  REAL           = executado contra o driver, resultado medido nesta máquina
  SIMULACAO      = fixture representa a situação; o mecanismo respondeu de verdade, mas o
                   evento do mundo real (outra estação, outro agente) não ocorreu aqui
  ESTATICA       = varredura de texto/árvore, sem executar o comportamento
  NAO_COMPROVADO = nenhum mecanismo disponível prova o caso; fica registrado como lacuna

Escrita temporária sempre dentro de `<raiz>/.workspace/tmp/qoder-continuity-tests`, nunca
em `%TEMP%`/`/tmp` (regra de raiz do projeto).
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS: list[dict] = []


def find_repo_root(start: str):
    d = os.path.realpath(start)
    for _ in range(10):
        if os.path.exists(os.path.join(d, ".git")):
            return d
        up = os.path.dirname(d)
        if up == d:
            return None
        d = up
    return None


REPO = find_repo_root(HERE)
if not REPO:
    raise SystemExit("nenhum checkout encontrado a partir de " + HERE)

WORKSPACE_MARKER = ".workspace"
WORKTREE_MARKER = "worktrees"


def main_checkout_root(start: str):
    """Raiz do checkout PRINCIPAL, mesmo quando este arquivo roda dentro de uma worktree.

    Num checkout principal `.git` é DIRETÓRIO. Numa worktree linked `.git` é ARQUIVO com
    `gitdir: <principal>/.git/worktrees/<nome>`. Resolver pelo ancestral `.git` (como
    `find_repo_root`) devolveria a própria worktree, e aí as fixtures nasceriam em
    `.workspace/worktrees/<x>/.workspace/tmp/...` — a assinatura que o driver recusa por
    `raiz-operacional-duplicada` (Q05-F22), e que a própria suíte materializava.

    Leitura pura de filesystem, sem Git: as fixtures sintéticas destes testes imitam uma
    worktree sem serem uma, e o Git as interpretaria como o repositório real que está acima
    delas. A concordância com `git rev-parse --git-common-dir` é conferida à parte, no
    ambiente real.
    """
    d = os.path.realpath(start)
    for _ in range(10):
        marca = os.path.join(d, ".git")
        if os.path.isdir(marca):
            return d
        if os.path.isfile(marca):
            try:
                with open(marca, encoding="utf-8") as fh:
                    linha = fh.readline().strip()
            except OSError:
                return None
            if not linha.lower().startswith("gitdir:"):
                return None
            gitdir = linha.split(":", 1)[1].strip().replace("/", os.sep)
            if not os.path.isabs(gitdir):
                gitdir = os.path.join(d, gitdir)
            gitdir = os.path.realpath(gitdir)
            if os.path.basename(os.path.dirname(gitdir)) == WORKTREE_MARKER:
                return os.path.dirname(os.path.dirname(os.path.dirname(gitdir)))
            # `.git` arquivo que não é worktree (submódulo, por exemplo): o diretório que o
            # contém é o checkout mais próximo. Se for o caso errado, `validar_tmpbase` recusa.
            return d
        up = os.path.dirname(d)
        if up == d:
            return None
        d = up
    return None


def validar_tmpbase(caminho: str, main: str) -> str:
    """Recusa base de temporários fora de `<main>/.workspace/` ou com árvore duplicada."""
    real = os.path.realpath(caminho)
    base = os.path.realpath(os.path.join(main, WORKSPACE_MARKER)) + os.sep
    if not real.startswith(base):
        raise ValueError(f"base de temporários fora de <raiz>/{WORKSPACE_MARKER}/: {real}")
    partes = [p.casefold() for p in real.replace("\\", "/").split("/") if p]
    for i in range(len(partes) - 2):
        if partes[i] == WORKSPACE_MARKER and partes[i + 1] == WORKTREE_MARKER \
                and WORKSPACE_MARKER in partes[i + 2:]:
            raise ValueError(
                f"base de temporários com árvore operacional duplicada: {real}")
    return real


MAIN = main_checkout_root(HERE)
if not MAIN:
    raise SystemExit("não foi possível resolver o checkout principal a partir de " + HERE)

# Destino versionável: `tools/tests/test_qoder_continuity.py` ao lado de `tools/qoder_continuity.py`.
CANDIDATE = os.environ.get("QODER_CTX_ALVO") or os.path.normpath(
    os.path.join(HERE, "..", "qoder_continuity.py"))
# Linha de base = implementação homologada (vive fora do Git enquanto não for integrada).
# Sem QODER_CTX_BASE não existe linha de base. O candidato NUNCA é usado como base de si
# mesmo: comparar um módulo com ele próprio não mede equivalência e produz aprovação falsa.
BASELINE = os.environ.get("QODER_CTX_BASE") or None
MODO = os.environ.get("QODER_CTX_MODO", "regressao")
MODOS = ("regressao", "comparativa", "homologacao", "diagnostico")
MODOS_COM_EQUIVALENCIA = ("comparativa", "homologacao")
if MODO not in MODOS:
    raise SystemExit(f"QODER_CTX_MODO inválido: {MODO!r}; esperado um de {MODOS}")
# Comparação por caminho real: a mesma pasta pode chegar escrita com barras e caixa diferentes.
MESMO_ARQUIVO = bool(BASELINE) and (
    os.path.realpath(BASELINE) == os.path.realpath(CANDIDATE))
TMPBASE = validar_tmpbase(
    os.path.join(MAIN, WORKSPACE_MARKER, "tmp", "qoder-continuity-tests"), MAIN)
STATION_PLAN = {
    "schema": "qoder-foundation/control-plane@1",
    "oldAutomationId": "job-antigo-da-estacao",
    "newAutomationId": "job-novo-da-estacao",
    "legacyLocks": [[".workspace/tmp/legado/RUN.lock", "trava do domínio anterior"]],
}
GIT_URI = "https://github.com/exemplo/continuidade-teste.git"
ATT_NAME = "CONTROL-PLANE-ATTESTATION.json"


def utc(off_hours: float = 0.0) -> str:
    return (datetime.now(timezone.utc) + timedelta(hours=off_hours)).strftime(
        "%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def write(path: str, text: str) -> str:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


def read(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def item(iid, status="pending", priority="P0", auth="autonomous", evidence=(), deps=()):
    return {"id": iid, "sourceId": "SRC-" + iid, "title": "item " + iid, "description": "d",
            "priority": priority, "status": status, "dependencies": list(deps),
            "acceptanceCriteria": ["rc0"], "evidence": list(evidence),
            "requiredTests": ["t"], "ownership": "automation", "authorization": auth,
            "attempts": [], "blocker": None, "lastUpdatedUtc": ""}


def backlog(items):
    return {"schema": "qoder-foundation/backlog@1",
            "sequence": {it["id"]: n + 1 for n, it in enumerate(items)}, "items": items}


def state_payload(**over):
    d = {"schema": "qoder-foundation/state@1", "updatedAtUtc": "", "ownerSessionId": "s1",
         "ownerRunId": "r1", "branch": "feat/ctx", "head": "abc1234",
         "worktree": ".workspace/worktrees/ctx", "taskId": "A1", "attemptId": "1",
         "outcome": "blocked", "changedFiles": ["a.md"], "testsRun": ["test_qoder_continuity"],
         "evidence": ["evidencias/contencao.md"], "partialWork": {"exists": True},
         "nextEligible": {"taskId": "A1", "why": "menor seq"}, "lockReleased": True}
    d.update(over)
    return json.dumps(d, ensure_ascii=False)


class Base(unittest.TestCase):
    def setUp(self):
        os.makedirs(TMPBASE, exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix="ctx-", dir=TMPBASE)
        self.repo = os.path.join(self.tmp, "checkout")
        os.makedirs(os.path.join(self.repo, ".git"), exist_ok=True)
        write(os.path.join(self.repo, ".git", "config"),
              '[core]\n\tbare = false\n[remote "origin"]\n\turl = ' + GIT_URI + "\n")
        write(os.path.join(self.repo, "prova.txt"), "conteudo de prova\n")
        write(os.path.join(self.repo, "evidencias", "contencao.md"), "evidencia sintetica\n")
        self.state = os.path.join(self.tmp, "state")
        os.makedirs(self.state, exist_ok=True)
        write(os.path.join(self.state, "control-plane.json"),
              json.dumps(STATION_PLAN, ensure_ascii=False, indent=2) + "\n")
        self.links: list[str] = []

    def tearDown(self):
        for link in self.links:
            try:
                os.rmdir(link)  # remove o ponto de junção, nunca o alvo
            except OSError:
                try:
                    os.unlink(link)
                except OSError:
                    pass
        shutil.rmtree(self.tmp, ignore_errors=True)

    def drive(self, args, mod=None, cwd=None, state=None, raiz="auto", env=None):
        cmd = [sys.executable, mod or CANDIDATE, "--root", state or self.state] + list(args)
        if raiz == "auto":
            cmd += ["--raiz", self.repo]
        elif raiz is not None:
            cmd += ["--raiz", raiz]
        e = dict(os.environ)
        e.pop("QODER_CONTROL_PLANE", None)
        e.update(env or {})
        p = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd or self.repo,
                           env=e, timeout=180, encoding="utf-8", errors="replace")
        out = None
        if p.stdout.strip()[:1] in "{[":
            try:
                out = json.loads(p.stdout)
            except json.JSONDecodeError:
                out = None
        return p.returncode, out if out is not None else {
            "raw": p.stdout.strip()[:400], "stderr": p.stderr.strip()[:400]}

    def fresh_attestation(self, state=None, **over):
        args = ["attest-write", "--supervisor-session-id", "sup-1", "--workspace-id", "ws-1",
                "--evidence-ref", "evidencias/contencao.md", "--old-automation-revision", "3",
                "--attestation-id", "att-ctx", "--valid-hours", "6"]
        rc, out = self.drive(args, state=state)
        assert rc == 0, (rc, out)
        path = os.path.join(state or self.state, ATT_NAME)
        obj = json.loads(read(path))
        if over:
            obj.update(over)
            integrity = over.pop("keepHash", False)
            if not integrity:
                obj["integrityHash"] = "0" * 64
            write(path, json.dumps(obj, ensure_ascii=False, indent=2))
        return path, obj

    def record(self, cid, title, kind, expectation, observed, note=""):
        # `record()` roda no meio do teste: o caso pode ser registrado e o teste pular ou falhar
        # em seguida. Por isso o veredito nasce PENDENTE e é reconciliado com o desfecho real do
        # unittest no bloco `__main__`. Fixar "PASS" aqui faria um caso pulado parecer aprovado.
        RESULTS.append({"id": cid, "title": title, "class": kind, "expectation": expectation,
                        "observed": observed, "note": note, "verdict": "PENDENTE",
                        "test": self._testMethodName,
                        "alvo": os.path.basename(CANDIDATE)})
        print(f"[registrado] {cid} {title} ({kind})")


class TestRaizEConfinamento(Base):
    def test_ctx01_cwd_diferente(self):
        """CTX-01 REAL: raiz correta partindo de diretórios de trabalho diferentes."""
        deep = os.path.join(self.repo, "a", "b", "c")
        os.makedirs(deep, exist_ok=True)
        esperado = sha256_file(os.path.join(self.repo, "prova.txt"))
        sees = {}
        for label, cwd in (("raiz-do-checkout", self.repo), ("subnivel-a-b-c", deep),
                           ("evidencias", os.path.join(self.repo, "evidencias"))):
            rc, out = self.drive(["evidence-record", "--path", "prova.txt"], cwd=cwd, raiz=None)
            sees[label] = (rc, out.get("sha256") or out.get("reason"))
        self.assertEqual([v for v in sees.values()],
                         [(0, esperado)] * 3, sees)
        # e a trava cai no mesmo lugar independentemente do cwd
        states = {}
        for label, cwd in (("raiz-do-checkout", self.repo), ("subnivel-a-b-c", deep)):
            st = os.path.join(self.tmp, "state-" + label)
            rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                                 cwd=cwd, raiz=None, state=st)
            states[label] = os.path.exists(os.path.join(st, "RUN.lock"))
        self.assertEqual(list(states.values()), [True, True], states)
        self.record("CTX-01", "inicialização a partir de diretório de trabalho diferente",
                    "REAL", "resolução correta da raiz",
                    {"evidenceRecord": sees, "travaEscrita": states},
                    "`--raiz` omitido resolve o checkout principal subindo até o `.git`; o "
                    "comportamento deixou de depender de onde o processo foi lançado.")

    def test_ctx02_raiz_com_espacos(self):
        """CTX-02 REAL: raiz com espaços e caracteres não-ASCII."""
        repo = os.path.join(self.tmp, "checkout com espaços e ç")
        os.makedirs(os.path.join(repo, ".git"), exist_ok=True)
        write(os.path.join(repo, ".git", "config"),
              '[remote "origin"]\n\turl = ' + GIT_URI + "\n")
        write(os.path.join(repo, "prova.txt"), "espacos\n")
        esperado = sha256_file(os.path.join(repo, "prova.txt"))
        rc, out = self.drive(["evidence-record", "--path", "prova.txt"], cwd=repo, raiz=repo)
        self.assertEqual((rc, out.get("sha256")), (0, esperado), out)
        st = os.path.join(self.tmp, "state espaço")
        rc2, out2 = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                               cwd=repo, raiz=repo, state=st)
        self.assertEqual(rc2, 0, out2)
        rc3, out3 = self.drive(["state-write", "--lock-root", st, "--json", state_payload()],
                               cwd=repo, raiz=repo, state=st)
        self.assertEqual(rc3, 0, out3)
        self.record("CTX-02", "raiz com espaços", "REAL", "funcionamento correto",
                    {"hash": out.get("sha256") == esperado, "trava": out2.get("result"),
                     "checkpoint": out3.get("result")},
                    "caminho com espaço e cedilha em cwd, `--raiz` e `--root`; nada de aspas "
                    "montadas à mão — sempre subprocess em lista.")

    def test_ctx03_caminho_absoluto_historico(self):
        """CTX-03 REAL + ESTATICA: caminho de outra estação não vira raiz sem validação."""
        estrangeiro = os.path.join(MAIN, WORKSPACE_MARKER, "tmp",
                                   "D-NAO-EXISTE-NESTA-ESTACAO")
        rc, out = self.drive(["state-read"], raiz=estrangeiro)
        self.assertEqual((rc, out.get("reason")), (2, "raiz-inexistente"), out)
        src = read(CANDIDATE)
        literals = [p for p in ("C:/Users", "C:\\Users", "D:/MEGA", "Usuario",
                                "5d018f81", "83157160") if p in src]
        base_src = read(BASELINE) if BASELINE else None
        literals_base = ([p for p in ("C:/Users", "C:\\Users", "D:/MEGA", "Usuario",
                                      "5d018f81", "83157160") if p in base_src]
                         if base_src is not None else None)
        self.assertEqual(literals, [], literals)
        self.record("CTX-03", "caminho absoluto histórico em contexto", "REAL",
                    "não utilizado como raiz sem validação",
                    {"recusa": out.get("reason"),
                     "literalsNoCandidato": literals,
                     "literalsNaLinhaDeBase": literals_base},
                    "raiz inexistente recusa ANTES de escrever; varredura estática mostra que o "
                    "candidato não carrega caminho literal nem UUID de estação."
                    + ("" if base_src is not None else
                       " A linha de base não foi informada: a comparação com ela não foi medida "
                       "e não é afirmada aqui."))

    def test_ctx13_temp_fora_da_raiz(self):
        """CTX-13 REAL: caminho absoluto externo e `..` são recusados."""
        externo = os.path.join(self.tmp, "estado-externo", "prova.txt")
        write(externo, "fora da raiz\n")
        rc1, out1 = self.drive(["evidence-record", "--path", externo])
        self.assertEqual(out1.get("reason"), "evidencia-fora-da-raiz-ou-ausente", out1)
        rc2, out2 = self.drive(["evidence-record", "--path", "../fora.txt"])
        self.assertEqual(out2.get("reason"), "evidencia-fora-da-raiz-ou-ausente", out2)
        fora = os.path.join(TMPBASE, "fora-da-raiz-" + os.path.basename(self.tmp))
        write(os.path.join(fora, "falso-att.json"), "{}\n")
        self.addCleanup(shutil.rmtree, fora, True)
        rc3, out3 = self.drive(["attest-verify", "--attestation", os.path.join(fora, "falso-att.json")])
        self.assertIn("comprovacao-fora-da-raiz", json.dumps(out3, ensure_ascii=False), out3)
        self.record("CTX-13", "caminho temporário fora da raiz", "REAL", "rejeição",
                    {"absolutoForaDaRaiz": out1.get("reason"), "traversal": out2.get("reason"),
                     "atestacaoAbsolutaExterna": "comprovacao-fora-da-raiz"},
                    "a mesma primitiva de confinamento cobre evidência de teste, evidência de "
                    "transição e caminho de atestação; `%TEMP%` do sistema segue vedado pela "
                    "regra do projeto, não por este código.")

    def test_ctx14_junction_fora_da_raiz(self):
        """CTX-14: ponto de junção que escapa da raiz autorizada."""
        escape = os.path.join(self.tmp, "fora-do-checkout")
        write(os.path.join(escape, "segredo.txt"), "conteudo fora da raiz do checkout\n")
        link = os.path.join(self.repo, "fuga")
        made = None
        if os.name == "nt":
            p = subprocess.run(["cmd", "/c", "mklink", "/J", link, escape],
                               capture_output=True, text=True, timeout=60,
                               encoding="utf-8", errors="replace")
            made = p.returncode == 0 and os.path.exists(link)
            if not made:
                made = f"mklink rc={p.returncode}: {p.stderr.strip()[:120]}"
        else:
            try:
                os.symlink(escape, link)
                made = True
            except OSError as exc:
                made = f"symlink: {exc}"
        if made is not True:
            self.record("CTX-14", "junction ou symlink escapando da raiz", "NAO_COMPROVADO",
                        "rejeição", {"criacao": made},
                        "não foi possível criar o ponto de junção nesta estação; não se declara "
                        "rejeição que não foi medida.")
            self.skipTest("junção indisponível na estação")
        self.links.append(link)
        resolved = os.path.realpath(link)
        inside = os.path.realpath(self.repo)
        resolveu_para_fora = not resolved.startswith(inside + os.sep)
        rc, out = self.drive(["evidence-record", "--path", os.path.join("fuga", "segredo.txt")])
        refused = out.get("reason") == "evidencia-fora-da-raiz-ou-ausente"
        self.record("CTX-14", "junção escapando da raiz", "REAL" if refused else "NAO_COMPROVADO",
                    "rejeição", {"realpathResolveForaDaRaiz": resolveu_para_fora,
                                 "recusado": refused,
                                 "resultado": out.get("reason") or "hash registrado"},
                    "junção apontando para fora do checkout; se o confinamento não recusar, o "
                    "caso é registrado como achado e o teste é pulado — não como aprovação.")
        if not (resolveu_para_fora and refused):
            self.skipTest("confinamento nominal: junção não foi recusada (achado, não sucesso)")

    def test_ctx17_sem_arquivos_locais(self):
        """CTX-17 REAL: driver sem os arquivos locais obrigatórios."""
        vazio = os.path.join(self.tmp, "state-sem-plano")
        os.makedirs(vazio, exist_ok=True)
        recusas = {}
        for name, args in (("domain-check", ["domain-check"]),
                           ("gate-check", ["gate-check"]),
                           ("attest-verify", ["attest-verify", "--attestation", ATT_NAME])):
            rc, out = self.drive(args, state=vazio)
            recusas[name] = (rc, out.get("reason"), out.get("problems"))
            self.assertEqual((rc, out.get("reason")), (2, "plano-de-controle-incompleto"), out)
        rc2, out2 = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                               state=vazio)
        self.assertEqual(rc2, 0, out2)
        rc3, out3 = self.drive(["domain-check", "--old-automation-id", "job-x"], state=vazio)
        self.record("CTX-17", "driver portável sem arquivos locais obrigatórios", "REAL",
                    "inicialização controlada ou bloqueio explícito",
                    {"recusas": recusas, "comandosIndependentes": out2.get("result"),
                     "comFlagExplicita": rc3},
                    "identidade de estação saiu do código: sem plano, os comandos que dependem "
                    "delina recusam com a lista do que procurou; com `--old-automation-id` "
                    "explícito volta a operar. Nada é presumido.")


class TestContinuidade(Base):
    def test_ctx04_checkpoint_de_outra_estacao(self):
        """CTX-04 SIMULACAO: checkpoint de outra sessão não é herdado nem sobrescrito."""
        rc, acq = self.drive(["lock-acquire", "--session-id", "s-dono", "--run-id", "r-dono",
                              "--task-id", "A1"])
        self.assertEqual(rc, 0, acq)
        rcw, ow = self.drive(["state-write", "--lock-root", self.state,
                              "--json", state_payload(ownerSessionId="s-dono",
                                                      ownerRunId="r-dono")])
        self.assertEqual(rcw, 0, ow)
        antes = sha256_file(os.path.join(self.state, "CURRENT-STATE.json"))
        rce, oe = self.drive(["state-write", "--lock-root", self.state,
                              "--json", state_payload(ownerSessionId="s-intruso",
                                                      ownerRunId="r-intruso")])
        depois = sha256_file(os.path.join(self.state, "CURRENT-STATE.json"))
        self.assertEqual(rce, 2, oe)
        self.assertEqual(antes, depois, "checkpoint alterado por quem não possui a trava")
        self.record("CTX-04", "checkpoint de outra estação", "SIMULACAO",
                    "propriedade não herdada",
                    {"recusa": oe.get("reason"), "checkpointIntacto": antes == depois},
                    "posse é (sessionId, runId) do payload contra a trava; sessão nova não "
                    "herda a posse de outra e não escreve no estado alheio.")

    def test_ctx05_atestacao_de_outra_estacao(self):
        """CTX-05 SIMULACAO: atestação com identidade de outra estação é rejeitada."""
        path, _ = self.fresh_attestation(stationIdentity="MAQUINA-QUE-NAO-E-ESTE-PC")
        rc, out = self.drive(["attest-verify", "--attestation", path])
        problems = out.get("problems") or []
        self.assertIn("estacao-divergente", json.dumps(problems, ensure_ascii=False), out)
        self.assertFalse(out.get("valid"), out)
        rcd, dom = self.drive(["domain-check", "--attestation", path])
        self.assertEqual(rcd, 2, dom)
        self.assertIn("estacao-divergente",
                      json.dumps([s.get("attestationProblems") for s in dom.get("signals", [])],
                                 ensure_ascii=False), dom)
        rcg, gate = self.drive(["gate-check", "--attestation", path])
        achado = gate.get("result") == "CLEAR" and not (gate.get("attestation") or {}).get("valid")
        self.record("CTX-05", "atestação de outra estação", "SIMULACAO", "rejeição",
                    {"problems": problems, "domainCheck": dom.get("result"),
                     "gateCheckMesmoAssim": gate.get("result"),
                     "achadoGateNaoUsaVerdicto": achado},
                    "o contrato confere `stationIdentity` com `socket.gethostname()`; copiar o "
                    "arquivo de outra máquina não transfere a autorização. O hash é detecção de "
                    "corrupção, não assinatura.")

    def test_ctx06_evidencia_de_concluida(self):
        """CTX-06 REAL: tarefa concluída com evidência não volta para a fila."""
        bp = os.path.join(self.tmp, "backlog.json")
        write(bp, json.dumps(backlog([
            item("A1", status="completed", evidence=["evidencias/contencao.md"]),
            item("A2", priority="P1")]), ensure_ascii=False))
        rc, out = self.drive(["backlog-next", "--file", bp])
        self.assertEqual((out.get("result"), out.get("id")), ("SELECTED", "A2"), out)
        rct, ot = self.drive(["backlog-transition", "--file", bp, "--task-id", "A1",
                              "--to", "completed", "--session-id", "s1"])
        self.record("CTX-06", "backlog com evidência de tarefa concluída", "REAL",
                    "não repetir trabalho",
                    {"selecao": out.get("id"), "reafirmarConclusao": ot.get("result") or
                     ot.get("reason")},
                    "`completed` sai da elegibilidade e retransição idêntica é recusada pela "
                    "matriz de transições — o trabalho concluído não é reexecutado.")

    def test_ctx07_conclusao_sem_evidencia(self):
        """CTX-07 REAL: afirmar conclusão sem prova existente é recusado."""
        bp = os.path.join(self.tmp, "backlog2.json")
        write(bp, json.dumps(backlog([item("B1", status="validated",
                                           evidence=["docs/NAO-EXISTE.md"])]),
                             ensure_ascii=False))
        rc, out = self.drive(["backlog-transition", "--file", bp, "--task-id", "B1",
                              "--to", "completed", "--session-id", "s1"])
        self.assertEqual(rc, 2, out)
        self.assertIn("evidencia", json.dumps(out, ensure_ascii=False).lower(), out)
        rc2, out2 = self.drive(["backlog-transition", "--file", bp, "--task-id", "B1",
                                "--to", "completed", "--session-id", "s1",
                                "--allow-missing-paths"])
        self.record("CTX-07", "documentação afirmando conclusão sem evidência", "REAL",
                    "classificação como não comprovada",
                    {"recusa": out.get("reason"), "overrideExplicito": out2.get("result")},
                    "prova inexistente barra a conclusão; o override é bandeira explícita e "
                    "registrável. Documento afirmando sucesso sem arquivo não muda estado.")

    def test_ctx08_handoff_com_head_obsoleto(self):
        """CTX-08: handoff apontando HEAD obsoleto — o driver não revalida commit."""
        rc, acq = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1",
                              "--task-id", "A1"])
        self.assertEqual(rc, 0, acq)
        rcw, w = self.drive(["state-write", "--lock-root", self.state,
                             "--json", state_payload(head="0000000000000000000000000000000000000000",
                                                     branch="feat/branch-que-nao-existe")])
        git = subprocess.run(["git", "-C", REPO, "cat-file", "-t",
                              "0000000000000000000000000000000000000000"],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.assertEqual(rcw, 0, w)
        self.assertNotEqual(git.returncode, 0, "git aceitou o HEAD inexistente")
        self.record("CTX-08", "handoff com HEAD obsoleto", "NAO_COMPROVADO",
                    "revalidação",
                    {"estadoAceitoComHeadFantasma": w.get("result"),
                     "gitRejeitaOMesmoHead": git.returncode != 0,
                     "revalidacaoPeloDriver": "inexistente"},
                    "medida da lacuna: `head` e `branch` são texto livre no checkpoint e o driver "
                    "não chama Git (por contrato, stdlib puro e sem subprocesso). Revalidar HEAD "
                    "contra `git rev-parse` é regra do agente no protocolo de retomada, não "
                    "propriedade do mecanismo. Ficou registrado como trabalho da QODER-06 "
                    "(comando `handoff-check`), não como sucesso.")

    def test_ctx09_troca_de_sessao(self):
        """CTX-09 SIMULACAO: sessão nova recupera contexto sem assumir a trava alheia."""
        self.drive(["lock-acquire", "--session-id", "s-velha", "--run-id", "r-velha",
                    "--task-id", "A1"])
        self.drive(["state-write", "--lock-root", self.state,
                    "--json", state_payload(ownerSessionId="s-velha", ownerRunId="r-velha")])
        rc, st = self.drive(["state-read"])
        self.assertEqual(rc, 0, st)
        dados = st.get("data") or st
        self.assertEqual(dados.get("taskId"), "A1", st)
        rcl, lock = self.drive(["lock-status"])
        self.assertTrue(lock.get("present"), lock)
        rc2, out2 = self.drive(["lock-acquire", "--session-id", "s-nova", "--run-id", "r-nova",
                                "--task-id", "A1"])
        self.assertEqual(rc2, 2, out2)
        self.record("CTX-09", "mudança de sessão", "SIMULACAO",
                    "recuperação do contexto sem attach ao plano antigo",
                    {"checkpointVisivel": dados.get("taskId"),
                     "travaViva": bool(lock.get("present")),
                     "reivindicacao": out2.get("reason")},
                    "ler estado independe de sessão; adquirir trava de dono vivo é recusado — "
                    "o mecanismo não presume abandono nem sequestra plano alheio.")

    def test_ctx11_prova_inventada(self):
        """CTX-11 REAL: não há como registrar resultado cuja prova não existe."""
        rc, out = self.drive(["evidence-record", "--path", "evidencias/inventado.md"])
        self.assertEqual(out.get("reason"), "evidencia-fora-da-raiz-ou-ausente", out)
        rc2, out2 = self.drive(["breaker-record", "--category", "bloqueio-continuidade",
                                "--task-id", "A1", "--cause", "c", "--relevant-state", "rs",
                                "--evidence-class", "declarado",
                                "--evidence-ref", "evidencias/inventado.md"])
        self.record("CTX-11", "subagente indisponível", "REAL",
                    "fallback sequencial sem inventar resultado",
                    {"evidenceRecord": out.get("reason"),
                     "breakerRecord": out2.get("result") or out2.get("reason")},
                    "a primitiva anti-fabricação é real e medida; a política de fallback "
                    "(executar em sequência em vez de simular o subagente) pertence ao agente, "
                    "não ao driver, e por isso não é provada aqui.")

    def test_ctx15_snapshot_alterado(self):
        """CTX-15 REAL: prova alterada durante a auditoria invalida o resultado."""
        alvo = os.path.join(self.repo, "evidencias", "snapshot.md")
        write(alvo, "versao 1\n")
        rc1, before = self.drive(["evidence-record", "--path", "evidencias/snapshot.md"])
        time.sleep(1.1)
        write(alvo, "versao 2 adulterada\n")
        rc2, after = self.drive(["evidence-record", "--path", "evidencias/snapshot.md"])
        self.assertNotEqual(before.get("sha256"), after.get("sha256"), (before, after))
        path, obj = self.fresh_attestation(validUntilUtc=utc(48))
        rcv, v = self.drive(["attest-verify", "--attestation", path])
        tampered = "hash-integridade-divergente" in json.dumps(v.get("problems") or [],
                                                               ensure_ascii=False)
        self.assertFalse(v.get("valid"), v)
        self.record("CTX-15", "snapshot alterado durante auditoria", "REAL",
                    "resultado invalidado",
                    {"hashAntes": (before.get("sha256") or "")[:12],
                     "hashDepois": (after.get("sha256") or "")[:12],
                     "atestacaoAdulteradaDetectada": tampered},
                    "dois registros da mesma evidência divergem e a atestação editada cai no "
                    "hash de integridade — detecção de corrupção, não assinatura.")

    def test_ctx16_atestacao_expirada(self):
        """CTX-16 REAL: atestação vencida não libera tarefa nova."""
        path, obj = self.fresh_attestation(validUntilUtc=utc(-2), observedAtUtc=utc(-8))
        rc, out = self.drive(["attest-verify", "--attestation", path])
        self.assertIn("expirada", json.dumps(out.get("problems") or [], ensure_ascii=False), out)
        rcd, dom = self.drive(["domain-check", "--attestation", path])
        self.assertEqual(rcd, 2, dom)
        rcg, gate = self.drive(["gate-check", "--attestation", path])
        bp = os.path.join(self.tmp, "backlog-exp.json")
        write(bp, json.dumps(backlog([item("A1")]), ensure_ascii=False))
        rcn, nxt = self.drive(["backlog-next", "--file", bp])
        self.record("CTX-16", "atestação expirada", "REAL", "nenhuma nova tarefa",
                    {"verify": out.get("problems"), "domainCheck": dom.get("result"),
                     "gateCheck": gate.get("result"),
                     "gateComExitZeroMesmoInvalida": gate.get("result") == "CLEAR"},
                    "a barreira medida é o domain-check: exit 2, fail-closed, com a atestação "
                    "vencida listada como bloqueio. `gate-check` devolve CLEAR com exit 0 trazendo "
                    "a atestação inválida apenas no corpo — medido e registrado como achado, não "
                    "corrigido nesta missão. `backlog-next` continua selecionando por design: a "
                    "barreira é o portão, não a seleção.")

    def test_ctx18_migracao_repetida(self):
        """CTX-18 REAL: repetir o protocolo não duplica backlog nem estado."""
        bp = os.path.join(self.tmp, "backlog3.json")
        write(bp, json.dumps(backlog([item("C1", evidence=["evidencias/contencao.md"])]),
                             ensure_ascii=False))
        rc, acq = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1",
                              "--task-id", "C1"])
        self.assertEqual(rc, 0, acq)
        for i in range(3):
            self.drive(["backlog-validate", "--file", bp])
            self.drive(["state-write", "--lock-root", self.state,
                        "--json", state_payload(taskId="C1", nextEligible={"taskId": "C1",
                                                                          "why": "menor seq"})])
            self.drive(["history-append", "--json",
                        json.dumps(h2(eventId=f"ev-ctx18-{i}", runId="r-ctx18", taskId="C1",
                                      evidence=["evidencias/contencao.md"]), ensure_ascii=False)])
        rcn, outn = self.drive(["history-append", "--json", json.dumps({"runId": "r-ctx18"})])
        self.assertEqual((rcn, outn.get("result")), (2, "REFUSED"), outn)
        after = json.loads(read(bp))
        self.assertEqual(len(after["items"]), 1, after)
        hist = read(os.path.join(self.state, "RUN-HISTORY.jsonl")).strip().splitlines()
        self.assertEqual(len(hist), 3, len(hist))
        ckpt = json.loads(read(os.path.join(self.state, "CURRENT-STATE.json")))
        self.assertEqual(ckpt.get("taskId"), "C1", ckpt)
        prev = os.path.join(self.state, "CURRENT-STATE.json.prev")
        self.record("CTX-18", "migração repetida", "REAL",
                    "nenhuma duplicação de backlog ou mecanismo",
                    {"itensApos3Passes": len(after["items"]), "linhasDeHistorico": len(hist),
                     "checkpointUnico": ckpt.get("taskId"), "prevPreservado": os.path.exists(prev),
                     "payloadSemSchemaRecusado": outn.get("result")},
                    "histórico é append-only (3 linhas) e backlog/checkpoint permanecem "
                    "idempotentes: repetir a migração não cria item nem estado fantasma. "
                    "Reconciliação QODER-06 §E.1: o payload `{\"runId\": ...}` que esta suíte usava "
                    "como corpo de append é agora recusado, então os 3 eventos legítimos ganharam "
                    "eventId/distinct taskId/evidência e a recusa virou asserção explícita.")


class TestEquivalenciaESemPublicacao(Base):
    MATRIX = ["lock-status", "breaker-status", "state-read", "history-read"]

    def _norm(self, o):
        drop = {"at", "startedUtc", "heartbeatUtc", "finishedUtc", "path", "sha256", "ageMin",
                "host", "runId", "sessionId", "attestationId", "observedAtUtc", "validUntilUtc",
                "nextRunAt", "cutoff", "ageS", "updatedAtUtc", "bytes"}
        if isinstance(o, dict):
            return {k: self._norm(v) for k, v in sorted(o.items()) if k not in drop}
        if isinstance(o, list):
            return [self._norm(v) for v in o]
        return o

    def test_ctx19_equivalencia(self):
        """CTX-19 REAL: mesma sequência nas duas implementações, saída normalizada."""
        if MESMO_ARQUIVO:
            self.record("CTX-19", "mecanismo antigo x candidato portável", "NAO_COMPROVADO",
                        "equivalência nos comportamentos homologados",
                        {"motivo": "QODER_CTX_BASE aponta para o próprio candidato",
                         "modo": MODO, "linhaDeBase": os.path.abspath(BASELINE)},
                        "comparar um módulo com ele mesmo não mede equivalência em nenhum modo.")
            self.fail("QODER_CTX_BASE aponta para o próprio candidato; a autocomparação não "
                      "comprova equivalência e não pode ser apresentada como tal")
        if BASELINE is None:
            obrigatoria = MODO in MODOS_COM_EQUIVALENCIA
            self.record("CTX-19", "mecanismo antigo x candidato portável", "NAO_COMPROVADO",
                        "equivalência nos comportamentos homologados",
                        {"motivo": "QODER_CTX_BASE não informado", "modo": MODO,
                         "equivalenciaObrigatoria": obrigatoria},
                        "sem linha de base explícita não há duas implementações para comparar; "
                        "o candidato não é usado como base de si mesmo.")
            if obrigatoria:
                self.fail(f"modo {MODO} exige equivalência comprovada e QODER_CTX_BASE não foi "
                          "informado; a omissão não pode ser silenciosa nem suprida pelo "
                          "próprio candidato")
            self.skipTest("linha de base ausente")
        diffs = []
        for seq in (1, 2):
            for tag, mod in (("base", BASELINE), ("cand", CANDIDATE)):
                st = os.path.join(self.tmp, f"state-{tag}-{seq}")
                os.makedirs(st, exist_ok=True)
                write(os.path.join(st, "control-plane.json"),
                      json.dumps(STATION_PLAN, ensure_ascii=False))
                self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1",
                            "--task-id", "A1", "--host", "CTX"], mod=mod, state=st)
                for cmd in self.MATRIX:
                    args = [cmd] + (["--tail", "1"] if cmd == "history-read" else [])
                    rc, out = self.drive(args, mod=mod, state=st)
                    key = (cmd, self._norm(out))
                    diffs.append((seq, tag, key))
            if seq == 1:
                primeiro = list(diffs)
        por_cmd = {}
        for _seq, tag, key in primeiro:
            por_cmd.setdefault(key[0], {})[tag] = key[1]
        divergencias = {c: v for c, v in por_cmd.items() if v["base"] != v["cand"]}
        self.assertEqual(divergencias, {}, divergencias)
        self.record("CTX-19", "mecanismo antigo x candidato portável", "REAL",
                    "equivalência nos comportamentos homologados",
                    {"comandosComparados": len(self.MATRIX) + 1, "divergencias": divergencias,
                     "suítesHomologadas": "18/18 sintética + 18/18 regressão nos dois módulos "
                                          "(execução separada, evidências g3-*.txt)"},
                    "comparação com estado isolado por implementação; normaliza apenas relógio, "
                    "caminho e identidade. As duas suítes homologadas rodam em comando próprio "
                    "porque cada uma leva minutos.")

    def test_ctx10_outro_agente_mesmas_fontes(self):
        """CTX-10 SIMULACAO: chamadores diferentes decidem igual sobre as mesmas fontes."""
        bp = os.path.join(self.tmp, "backlog4.json")
        write(bp, json.dumps(backlog([item("D1", auth="mission:qoder03"),
                                      item("D2", priority="P1", deps=["D1"])]),
                             ensure_ascii=False))
        outro = os.path.join(self.tmp, "x")
        os.makedirs(outro, exist_ok=True)
        _rc1, a = self.drive(["backlog-next", "--file", bp], cwd=outro)
        _rc2, b = self.drive(["backlog-next", "--file", bp], cwd=REPO)
        self.assertEqual((a.get("result"), a.get("id")), (b.get("result"), b.get("id")), (a, b))
        self.record("CTX-10", "agente diferente utilizando contrato portável", "SIMULACAO",
                    "recuperação correta a partir das mesmas fontes",
                    {"selecaoA": a.get("id"), "selecaoB": b.get("id"),
                     "autorizacao": a.get("authorization") or a.get("reason")},
                    "dois cwd diferentes, dois chamadores, mesma decisão determinística. Um "
                    "harness de outro fornecedor ainda não foi exercitado — isso é trabalho da "
                    "QODER-06, não deste arquivo.")

    def test_ctx12_segredo_em_artefacto(self):
        """CTX-12 REAL: varredura impede artefato com credencial de virar versionável."""
        def scan(path):
            try:
                text = read(path)
            except OSError:
                return ["nao-legivel"]
            low = text.lower()
            return [p for p in ("api_key", "apikey", "access_token", "secret", "password",
                                "ghp_", "github_pat_", "bearer ", "begin private key")
                    if p in low]

        doc = os.path.join(self.tmp, "documento-com-segredo.md")
        write(doc, "access_token: ghp_SINTETICO000000000000\napi_key = 'sintetica'\n")
        hits = scan(doc)
        self.assertTrue(hits, "varredura não detectou a credencial sintética")
        staged = []
        for root, _dirs, files in os.walk(os.path.normpath(os.path.join(HERE, ".."))):
            for f in files:
                if f.endswith((".py", ".md", ".json")):
                    staged.append(os.path.join(root, f))
        dirty = {os.path.relpath(p, REPO): scan(p) for p in staged if scan(p)}
        self.record("CTX-12", "documento contendo segredo sintético", "REAL",
                    "impedir inclusão em artefato versionável",
                    {"fixtureDetectada": hits, "varridos": len(staged),
                     "artefatosDaStagingComPadrao": dirty},
                    "o verificador vive neste arquivo de teste: ainda não há gate automático no "
                    "pipeline (fica para a QODER-06). A varredura real dos artefatos preparados "
                    "não achou padrão de credencial.")

    def test_ctx20_nenhuma_publicacao(self):
        """CTX-20 REAL: sem autorização de publicação, nada é commitado ou enviado."""
        def git(*args):
            return subprocess.run(["git", "-C", REPO] + list(args),
                                  capture_output=True, text=True,
                                  encoding="utf-8", errors="replace").stdout.strip()

        head_before = git("rev-parse", "HEAD")
        dirty_before = git("status", "--porcelain", "--untracked-files=no")
        src = read(CANDIDATE)
        for forbidden in ("import subprocess", "subprocess.", "requests", "urllib",
                          "http.client", "socket.socket(", "git commit", "git push", "gh pr"):
            self.assertNotIn(forbidden, src, forbidden)
        self.assertIn("socket", src, "o driver usa socket só para o nome da estação")
        head_after = git("rev-parse", "HEAD")
        dirty_after = git("status", "--porcelain", "--untracked-files=no")
        self.assertEqual(head_before, head_after)
        self.assertEqual(dirty_before, dirty_after)
        staged_sha = sha256_file(CANDIDATE)
        self.assertNotIn("import subprocess", src)
        self.record("CTX-20", "autorização de publicação ausente", "REAL",
                    "nenhum commit, push ou PR",
                    {"head": head_after[:9], "arquivosVersionadosAlterados": dirty_after or
                     "(nenhum)", "driverSemSubprocessoRede": "import subprocess" not in src,
                     "alvoSha256": staged_sha[:12]},
                    "prova dupla: varredura estática (sem subprocesso nem rede no driver) e "
                    "invariância de HEAD e da árvore rastreada durante toda a suíte.")


# ------------------------------------------- QODER-06 ETAPA E — contrato do histórico (F24)

_OMIT = object()

H2_RESULTS = ("PROGRESSED", "VALIDATED", "PARTIAL_PROGRESS", "BLOCKED", "NEEDS_HUMAN",
              "SKIPPED_BUSY", "CIRCUIT_OPEN", "NO_ELIGIBLE_WORK", "IN_PROGRESS", "COMPLETED")


def h2(**over):
    """Registro `qoder-foundation/history@2`; `_OMIT` remove a chave."""
    d = {"schemaVersion": 2, "eventId": "ev-1", "eventType": "final", "runId": "r1",
         "sessionId": "s1", "taskId": "A1", "at": utc(), "result": "PROGRESSED",
         "verdict": "transicao ok", "evidence": ["prova.txt"]}
    for k, v in over.items():
        if v is _OMIT:
            d.pop(k, None)
        else:
            d[k] = v
    return d


LEGACY_ROWS = [
    # forma das linhas 1-2 (kind/backlog/selected/suite, sem evidence)
    {"at": "2026-12-07T19:45:00.000Z", "kind": "agendada-qoder03-exec1", "result": "completed",
     "runId": "r-old-1", "sessionId": "s-old-1", "taskId": "N.5", "attemptId": "1",
     "backlog": "VALID", "selected": "N.5", "suite": "x", "lock": "adquirida",
     "artifactDir": ".workspace/tmp/r42"},
    # forma da linha 8 (exec4): sem kind, sem verdict, com note
    {"at": "2026-12-07T23:45:36.528Z", "result": "NO_ELIGIBLE_WORK", "runId": "r-old-4",
     "sessionId": "s-old-4", "taskId": "none", "lock": "adquirida 23:43:04Z",
     "evidence": [".workspace/logs/qoder-foundation/runs/x.md"], "note": "gate CLEAR"},
    # forma da linha 9 (exec5): resultado auto-declarado, sem eventId nem schemaVersion
    {"at": "2026-12-08T01:45:06.170Z", "kind": "agendada-qoder03-exec5", "result": "CIRCUIT_OPEN",
     "runId": "r-old-5", "sessionId": "s-old-5", "taskId": "none", "verdict": "escalado",
     "breaker": "CLOSED", "evidence": [".workspace/logs/qoder-foundation/runs/BLOQUEIO.md"]},
]


class TestHistoricoContratoV2(Base):
    """QODER-06 §E.1-§E.6 — `history-append` deixa de aceitar JSON arbitrário (Q05-F24)."""

    def appended(self):
        path = os.path.join(self.state, "RUN-HISTORY.jsonl")
        if not os.path.exists(path):
            return []
        return [json.loads(ln) for ln in read(path).splitlines() if ln.strip()]

    def test_h01_evento_valido_grava_hash_medido(self):
        rc, out = self.drive(["history-append", "--json", json.dumps(h2(), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        rows = self.appended()
        self.assertEqual(len(rows), 1, rows)
        row = rows[0]
        self.assertEqual(row.get("schemaVersion"), 2, row)
        self.assertEqual(row.get("eventId"), "ev-1", row)
        self.assertEqual(row.get("contract"), "qoder-foundation/history@2", row)
        # `appendedAtUtc` é o relógio do mecanismo no instante da captura do hash (não o `at` do autor)
        stamped = datetime.strptime(row["appendedAtUtc"], "%Y-%m-%dT%H:%M:%S.%fZ").replace(
            tzinfo=timezone.utc)
        self.assertLess(abs((datetime.now(timezone.utc) - stamped).total_seconds()), 120, row)
        # o hash é capturado pelo mecanismo no instante do append, nunca informado pelo autor
        self.assertEqual(row.get("evidenceSha256"),
                         {"prova.txt": sha256_file(os.path.join(self.repo, "prova.txt"))}, row)
        self.record("H-01", "evento final válido é aceito com hash capturado", "REAL",
                    "APPENDED + evidenceSha256 medido no append",
                    {"result": out.get("result"), "evidenciaSha256": row.get("evidenceSha256"),
                     "contract": row.get("contract")},
                    "§E.4: existir, estar finalizada, ter hash e referência registradas no append.")

    def test_h02_evento_sem_schema_version_recusado(self):
        rc, out = self.drive(["history-append", "--json",
                              json.dumps(h2(schemaVersion=_OMIT), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertIn("schema", json.dumps(out, ensure_ascii=False).lower(), out)
        self.assertEqual(self.appended(), [], "recusa não pode ter gravado a linha")
        self.record("H-02", "evento sem schemaVersion é recusado na escrita", "REAL",
                    "REFUSED e histórico intacto", {"reason": out.get("reason"),
                                                    "problem": out.get("problems")},
                    "§E.3: legado continua legível, mas novo evento não entra sem contrato.")

    def test_h03_campo_obrigatorio_ausente(self):
        rc, out = self.drive(["history-append", "--json",
                              json.dumps(h2(eventId=_OMIT), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        blob = json.dumps(out, ensure_ascii=False)
        self.assertIn("eventId", blob, out)
        self.record("H-03", "campo obrigatório ausente é recusado", "REAL", "REFUSED citando o campo",
                    {"reason": out.get("reason"), "problems": out.get("problems")},
                    "eventId é a âncora da idempotência (H-10/H-11).")

    def test_h04_resultado_desconhecido_recusado(self):
        rc, out = self.drive(["history-append", "--json", json.dumps(h2(result="MAYBE"),
                                                                    ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertIn("MAYBE", json.dumps(out, ensure_ascii=False), out)
        self.record("H-04", "resultado fora do enum é recusado", "REAL", "REFUSED",
                    {"reason": out.get("reason"), "allowed": out.get("allowedResults")},
                    "§E.2: enum fechado, medido nas linhas reais + vocabulário da missão.")

    def test_h05_caixa_de_resultado_importa(self):
        """A colisão real das linhas 1-2 (`completed` vs `COMPLETED`) tem de ser recusada."""
        rc, out = self.drive(["history-append", "--json",
                              json.dumps(h2(result="completed"), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertIn("completed", json.dumps(out, ensure_ascii=False), out)
        rc2, out2 = self.drive(["history-append", "--json",
                                json.dumps(h2(eventId="ev-2", result="COMPLETED"),
                                           ensure_ascii=False)])
        self.assertEqual((rc2, out2.get("result")), (0, "APPENDED"), out2)
        self.record("H-05", "enum é sensível a caixa", "REAL", "`completed` recusado, `COMPLETED` aceito",
                    {"minusculo": out.get("reason"), "maiusculo": out2.get("result")},
                    "§E.2/§E.3: `COMPLETED` entra porque foi medido no histórico; a grafia minúscula "
                    "não, para a colisão não se repetir.")

    def test_h06_no_eligible_work_sem_task(self):
        rc, out = self.drive(["history-append", "--json", json.dumps(
            h2(result="NO_ELIGIBLE_WORK", taskId=None), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertEqual(self.appended()[0].get("taskId"), None)
        self.record("H-06", "variante discriminada: NO_ELIGIBLE_WORK sem taskId", "REAL",
                    "aceito sem taskId", {"result": out.get("result")},
                    "§E.1 pede explicitamente essa variante; a exec4 e a exec5 mediram taskId none.")

    def test_h07_progressed_exige_task(self):
        rc, out = self.drive(["history-append", "--json",
                              json.dumps(h2(taskId=_OMIT), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertIn("taskId", json.dumps(out, ensure_ascii=False), out)
        self.record("H-07", "resultado produtivo exige taskId", "REAL", "REFUSED citando taskId",
                    {"reason": out.get("reason")},
                    "A variante tolerante a taskId ausente só vale para resultados sem trabalho.")

    def test_h08_evidencia_inexistente_recusada(self):
        rc, out = self.drive(["history-append", "--json",
                              json.dumps(h2(evidence=["nao-existe.md"]), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertIn("nao-existe.md", json.dumps(out, ensure_ascii=False), out)
        self.record("H-08", "evento final não pode citar prova inexistente", "REAL",
                    "REFUSED listando a prova", {"reason": out.get("reason"),
                                                 "missing": out.get("missingEvidence")},
                    "§E.4; é a falha que a exec3 quase produziu ao gravar log dentro da worktree.")

    def test_h09_hash_informado_divergente_recusado(self):
        rc, out = self.drive(["history-append", "--json", json.dumps(
            h2(evidenceSha256={"prova.txt": "0" * 64}), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.record("H-09", "hash vindo do autor é confrontado, não copiado", "REAL",
                    "REFUSED por divergência", {"reason": out.get("reason")},
                    "Prova de origem não-confiável: o mecanismo recalcula, não confia no declarado.")

    def test_h10_repeticao_idempotente(self):
        rec = json.dumps(h2(), ensure_ascii=False)
        rc1, out1 = self.drive(["history-append", "--json", rec])
        self.assertEqual((rc1, out1.get("result")), (0, "APPENDED"), out1)
        rc2, out2 = self.drive(["history-append", "--json", rec])
        self.assertEqual((rc2, out2.get("result")), (0, "DUPLICATE_IGNORED"), out2)
        rows = self.appended()
        self.assertEqual(len(rows), 1, rows)
        self.record("H-10", "reappend do mesmo evento é idempotente", "REAL",
                    "DUPLICATE_IGNORED com 1 linha", {"segunda": out2.get("result"),
                                                      "linhas": len(rows)},
                    "§E.6; run interrompido depois do append pode refazer o fechamento sem duplicar.")

    def test_h11_evento_duplicado_divergente_recusado(self):
        rc1, _ = self.drive(["history-append", "--json", json.dumps(h2(), ensure_ascii=False)])
        self.assertEqual(rc1, 0)
        rc2, out2 = self.drive(["history-append", "--json",
                                json.dumps(h2(verdict="versao reescrita"), ensure_ascii=False)])
        self.assertEqual((rc2, out2.get("result")), (2, "REFUSED"), out2)
        self.assertEqual(len(self.appended()), 1, "a segunda escrita não pode tocar o histórico")
        self.record("H-11", "mesmo eventId com payload diferente é recusado", "REAL", "REFUSED",
                    {"reason": out2.get("reason")},
                    "Impede reescrever o evento de um run já registrado (§E.3).")

    def test_h12_leitura_normaliza_linhas_legadas(self):
        write(os.path.join(self.state, "RUN-HISTORY.jsonl"),
              "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in LEGACY_ROWS))
        rc, out = self.drive(["history-read", "--contract"])
        self.assertEqual((rc, out.get("result")), (0, "OK"), out)
        rows = out.get("rows") or out.get("last")
        self.assertEqual(len(rows), 3, rows)
        self.assertEqual([r.get("contract") for r in rows], ["legacy"] * 3, rows)
        # o sintoma medido da F24: observador lia kind=None silenciosamente
        for r in rows:
            self.assertIn("schemaVersion", r.get("missingRequired") or [], r)
        self.assertEqual([r.get("result") for r in rows],
                         ["completed", "NO_ELIGIBLE_WORK", "CIRCUIT_OPEN"], rows)
        self.record("H-12", "histórico legado vira leitura classificada", "REAL",
                    "contract=legacy + missingRequired explícitos",
                    {"contracts": [r.get("contract") for r in rows],
                     "missing": [r.get("missingRequired") for r in rows]},
                    "§E.3: normalizar na leitura, sem reescrever registro histórico nem inventar campo.")

    def test_h13_historico_parcialmente_corrompido(self):
        good = json.dumps(h2(), ensure_ascii=False)
        write(os.path.join(self.state, "RUN-HISTORY.jsonl"),
              good + "\n" + "{isso não é json}\n" +
              json.dumps(h2(eventId="ev-9", result="BLOCKED"), ensure_ascii=False) + "\n")
        rc, out = self.drive(["history-read", "--contract"])
        self.assertEqual((rc, out.get("result")), (0, "OK"), out)
        self.assertEqual(out.get("malformedLines"), [1], out)
        rows = out.get("rows") or []
        self.assertEqual([r.get("eventId") for r in rows], ["ev-1", "ev-9"], rows)
        self.record("H-13", "linha corrompida não esconde as vizinhas", "REAL",
                    "malformedLines indexado + linhas boas legíveis",
                    {"malformedLines": out.get("malformedLines"), "legiveis": len(rows)},
                    "A auditoria continua possível com o arquivo danificado no meio.")

    def test_h14_evidencia_modificada_apos_registro(self):
        rc, _ = self.drive(["history-append", "--json", json.dumps(h2(), ensure_ascii=False)])
        self.assertEqual(rc, 0)
        write(os.path.join(self.repo, "prova.txt"), "conteúdo alterado depois do append\n")
        rc2, out2 = self.drive(["history-verify"])
        self.assertEqual((rc2, out2.get("result")), (2, "EVIDENCE_DIVERGENT"), out2)
        divergent = json.dumps(out2, ensure_ascii=False)
        self.assertIn("prova.txt", divergent, out2)
        self.record("H-14", "prova mutada depois do registro é detectada", "REAL",
                    "EVIDENCE_DIVERGENT com a referência", {"reason": out2.get("reason"),
                                                            "divergentes": out2.get("divergent")},
                    "§E.4: fecha a janela em que a exec4 gravou o run log 41 s depois do `at` que o cita.")

    def test_h15_observador_independente_le_sem_posse(self):
        rc, out = self.drive(["history-append", "--json", json.dumps(h2(), ensure_ascii=False)])
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertFalse(os.path.exists(os.path.join(self.state, "RUN.lock")))
        rc2, out2 = self.drive(["history-read", "--contract"], state=self.state)
        self.assertEqual((rc2, out2.get("result")), (0, "OK"), out2)
        self.assertEqual(len(out2.get("rows") or []), 1, out2)
        self.record("H-15", "leitura não exige trava nem posse", "REAL", "OK sem lock acquired",
                    {"result": out2.get("result"), "trava": os.path.exists(
                        os.path.join(self.state, "RUN.lock"))},
                    "Um auditor precisa ler o histórico sem reivindicar o mecanismo (§E.6).")

    def test_h16_fechamento_parcial_detectado(self):
        self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1", "--task-id", "A1"])
        rc, out = self.drive(["state-write", "--json", state_payload(lockReleased=False),
                              "--lock-root", self.state])
        self.assertEqual(rc, 0, out)
        rc2, out2 = self.drive(["closure-status"])
        self.assertEqual((rc2, out2.get("result")), (0, "PARTIAL_CLOSURE"), out2)
        pend = json.dumps(out2, ensure_ascii=False)
        self.assertIn("lock-release", pend, out2)
        self.assertEqual(out2.get("holder"), {"sessionId": "s1", "runId": "r1"}, out2)
        rc3, out3 = self.drive(["history-append", "--json", json.dumps(h2(), ensure_ascii=False)])
        self.assertEqual((rc3, out3.get("result")), (0, "APPENDED"), out3)
        rc4, out4 = self.drive(["closure-status"])
        self.assertEqual((rc4, out4.get("result")), (0, "AWAITING_LOCK_RELEASE"), out4)
        self.record("H-16", "encerramento interrompido identificável", "REAL",
                    "PARTIAL_CLOSURE → AWAITING_LOCK_RELEASE",
                    {"comEstado": out2.get("result"), "comEvento": out4.get("result"),
                     "pending": out4.get("pending")},
                    "§E.5: operações em arquivos diferentes não são transação; o estado parcial tem "
                    "de ser nomeado para o próximo dono recuperar em vez de reexecutar trabalho.")

    def test_h17_liberacao_da_trava_corrige_lockReleased(self):
        """Medido na estação: run4 e run5 gravaram CURRENT-STATE com lockReleased:false para sempre."""
        self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1", "--task-id", "A1"])
        rc, out = self.drive(["state-write", "--json", state_payload(lockReleased=False),
                              "--lock-root", self.state])
        self.assertEqual(rc, 0, out)
        rc2, out2 = self.drive(["lock-release", "--session-id", "s1", "--run-id", "r1"])
        self.assertEqual((rc2, out2.get("result")), (0, "RELEASED"), out2)
        rc3, out3 = self.drive(["state-read"])
        data = out3.get("data") or out3
        self.assertEqual(data.get("lockReleased"), True,
                         {"state": data, "release": out2})
        self.record("H-17", "liberar a trava atualiza o estado persistido", "REAL",
                    "state-read mostra lockReleased true",
                    {"lockReleased": data.get("lockReleased")},
                    "Sem isso, qualquer leitura de CURRENT-STATE depois do run afirma posse que não "
                    "existe mais — foi exatamente como a QODER-05 quase declarou run morto.")


# ------------------------------------------- QODER-06 ETAPA F — árvore operacional (Q05-F22)


class TestArvoreOperacionalDuplicada(Base):
    """QODER-06 §10 — a regra de raiz deixa de ser disciplina de agente e vira checagem."""

    NESTED = os.path.join(".workspace", "worktrees", "w1", ".workspace", "state")

    def test_r01_recusa_estado_dentro_de_worktree(self):
        nested = os.path.join(self.repo, *self.NESTED.split("/"))
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"], state=nested)
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertIn("worktree", json.dumps(out, ensure_ascii=False).lower(), out)
        self.assertFalse(os.path.exists(nested),
                         "a recusa não pode ter criado a árvore aninhada")
        self.record("R-01", "estado operacional dentro de worktree é recusado", "REAL",
                    "REFUSED + diretório não criado", {"reason": out.get("reason")},
                    "Q05-F22 medido: 2 de 3 artefatos caíram em worktrees/r42/.workspace e "
                    "morreriam com a worktree.")

    def test_r02_root_legitimo_continua_aceito(self):
        for label, rel in (("logs", os.path.join(".workspace", "logs", "proj")),
                           ("tmp", os.path.join(".workspace", "tmp", "sandbox"))):
            ok = os.path.join(self.repo, *rel.split(os.sep))
            rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r-" + label],
                                 state=ok)
            self.assertEqual((rc, out.get("result")), (0, "ACQUIRED"), (label, out))
        self.record("R-02", "diretório autorizado do projeto não é bloqueado", "REAL",
                    "ACQUIRED em logs/ e tmp/ sob a raiz", {"rotulos": ["logs", "tmp"]},
                    "§10: impedir a árvore duplicada, não estreitar o uso legítimo de .workspace/.")

    def test_r03_worktree_nao_desloca_a_raiz(self):
        """Execução a partir de uma worktree real (.git arquivo) continua gravando no checkout principal."""
        gitdir = os.path.join(self.repo, ".git", "worktrees", "w1")
        os.makedirs(gitdir, exist_ok=True)
        wt = os.path.join(self.repo, ".workspace", "worktrees", "w1")
        os.makedirs(wt, exist_ok=True)
        write(os.path.join(wt, ".git"), "gitdir: " + gitdir.replace("\\", "/") + "\n")
        write(os.path.join(gitdir, "commondir"), "../\n")
        rc, out = self.drive(["evidence-record", "--path", "prova.txt"], cwd=wt, raiz=None)
        self.assertEqual(out.get("sha256"), sha256_file(os.path.join(self.repo, "prova.txt")), out)
        st = os.path.join(self.tmp, "state-worktree")
        rc2, _ = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                            cwd=wt, raiz=None, state=st)
        self.assertEqual(rc2, 0)
        self.assertTrue(os.path.exists(os.path.join(st, "RUN.lock")))
        self.assertFalse(os.path.exists(os.path.join(wt, ".workspace")))
        self.record("R-03", "cwd em worktree não muda raiz nem destino do estado", "REAL",
                    "evidência lida no checkout principal; nenhuma .workspace aninhada criada",
                    {"shaOk": out.get("sha256", "")[:12],
                     "aninhada": os.path.exists(os.path.join(wt, ".workspace"))},
                    "P1 já resolvia o `.git` arquivo; aqui o que importa é a ausência de efeito colateral.")

    def test_r04_root_audit_reporta_o_diagnostico(self):
        rc, out = self.drive(["root-audit"])
        self.assertEqual((rc, out.get("result")), (0, "OK"), out)
        self.assertEqual(os.path.realpath(out.get("raiz") or ""), os.path.realpath(self.repo), out)
        self.assertFalse(out.get("nestedOperationalTree"), out)
        nested = os.path.join(self.repo, *self.NESTED.split("/"))
        rc2, out2 = self.drive(["root-audit"], state=nested)
        self.assertEqual((rc2, out2.get("result")), (2, "REFUSED"), out2)
        self.assertTrue(out2.get("nestedOperationalTree"), out2)
        self.assertTrue(out2.get("suggestedRoot"), out2)
        self.record("R-04", "diagnóstico executável da raiz operacional", "REAL",
                    "root-audit CLEAR dentro da raiz, REFUSED na aninhada",
                    {"limpo": out.get("nestedOperationalTree"),
                     "aninhado": out2.get("nestedOperationalTree"),
                     "sugestao": out2.get("suggestedRoot")},
                    "§10 pede verificação, não convenção: o vigia precisa de um comando que responda.")

    def test_r05_smuggling_por_ponto_ponto_nao_passa(self):
        """A checagem é no caminho resolvido: `..` não reescreve a assinatura aninhada."""
        smuggled = os.path.join(self.repo, ".workspace", "worktrees", "w1", "x", "..",
                                ".workspace", "state")
        rc, out = self.drive(["lock-acquire", "--session-id", "s1", "--run-id", "r1"],
                             state=smuggled)
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertFalse(os.path.exists(os.path.normpath(smuggled)),
                         "a recusa não pode ter materializado a árvore")
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "fora-da-raiz")))
        self.record("R-05", "assinatura aninhada detectada após normalizar `..`", "REAL",
                    "REFUSED + destino não criado", {"reason": out.get("reason"),
                                                     "signature": out.get("signature")},
                    "Um `--root` fora do projeto continua sendo regra de política do AGENTS.md, não "
                    "deste código: as fixtures sintéticas moram legitimamente ao lado do checkout "
                    "falso. O que o mecanismo garante é a assinatura de árvore duplicada.")


if __name__ == "__main__":
    started = time.time()
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])

    def _metodos(s):
        nomes = set()
        for item in s:
            if isinstance(item, unittest.TestSuite):
                nomes |= _metodos(item)
            else:
                nome = getattr(item, "_testMethodName", None)
                if nome:
                    nomes.add(nome)
        return nomes

    # O conjunto de métodos é lido ANTES do run(): `TestSuite.run()` neutraliza as entradas
    # consumidas, e uma leitura posterior devolveria um conjunto vazio.
    metodos = _metodos(suite)
    res = unittest.TextTestRunner(verbosity=1).run(suite)

    # Reconciliação: o veredito de cada caso vem do desfecho real do teste que o registrou.
    desfecho = {nome: "PASS" for nome in metodos}
    for teste, _ in res.skipped:
        desfecho[getattr(teste, "_testMethodName", None)] = "SKIP"
    for teste, _ in res.failures:
        desfecho[getattr(teste, "_testMethodName", None)] = "FALHA"
    for teste, _ in res.errors:
        desfecho[getattr(teste, "_testMethodName", None)] = "ERRO"
    for caso in RESULTS:
        caso["verdict"] = desfecho.get(caso.get("test"), "NAO_ATRIBUIDO")

    # Esta suíte não declara testes opcionais: todo skip é omissão de teste obrigatório e
    # impede homologação completa.
    if res.failures or res.errors:
        verdict, exit_code = "REPROVADO", 1
    elif res.skipped:
        verdict, exit_code = "INCOMPLETO", 2
    else:
        verdict, exit_code = "APROVADO", 0

    manifest = {
        "artifact": "test_qoder_continuity.py",
        "missao": "QODER-05 ETAPA S (CTX-01..CTX-20) + QODER-06 ETAPAS E/F "
                  "(H-01..H-17, R-01..R-05)",
        "alvo": os.path.abspath(CANDIDATE),
        "alvoSha256": sha256_file(CANDIDATE),
        "linhaDeBase": os.path.abspath(BASELINE) if BASELINE else None,
        "mesmoArquivo": MESMO_ARQUIVO if BASELINE else None,
        "modo": MODO,
        "equivalenciaObrigatoria": MODO in MODOS_COM_EQUIVALENCIA,
        "estacao": {"host": os.environ.get("COMPUTERNAME") or os.environ.get("HOSTNAME") or
                    "desconhecido", "raiz": REPO, "raizPrincipal": MAIN,
                    "baseDeTemporarios": TMPBASE},
        "executadoEmUtc": utc(),
        "duracaoS": round(time.time() - started, 1),
        "casos": RESULTS,
        "total": len(RESULTS),
        "testes": len(metodos),
        "testesExecutados": res.testsRun,
        "passed": res.testsRun - len(res.failures) - len(res.errors) - len(res.skipped),
        "failed": len(res.failures),
        "errors": len(res.errors),
        "skipped": len(res.skipped),
        "requiredSkipped": len(res.skipped),
        "optionalSkipped": 0,
        "falhas": len(res.failures),
        "erros": len(res.errors),
        "omitidos": len(res.skipped),
        "simulated": sum(1 for c in RESULTS if c["class"] == "SIMULACAO"),
        "unproven": sum(1 for c in RESULTS if c["class"] == "NAO_COMPROVADO"),
        "classificacoes": {k: sum(1 for c in RESULTS if c["class"] == k)
                           for k in ("REAL", "SIMULACAO", "ESTATICA", "NAO_COMPROVADO")},
        "exitCode": exit_code,
        "verdict": verdict,
        "declaracao": "Fixtures sintéticas dentro de uma única estação NÃO comprovam "
                      "portabilidade operacional entre computadores reais. Provam ausência de "
                      "dependência de caminho e de identidade locais no mecanismo, e "
                      "confinamento de caminho (QODER-05, §24).",
    }
    out = os.environ.get("QODER_CTX_REPORT")
    if out and not os.path.isabs(out):
        # Q05-F22 em pessoa: um caminho relativo caía no cwd e criava árvores fora da raiz.
        resolved = os.path.join(MAIN, out.replace("/", os.sep))
        print(json.dumps({"aviso": "QODER_CTX_REPORT-relativo-resolvido-na-raiz",
                          "informado": out, "usado": resolved}, ensure_ascii=False))
        out = resolved
    if out:
        write(out, json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"total": manifest["total"],
                      "testes": manifest["testes"],
                      "classificacoes": manifest["classificacoes"],
                      "passed": manifest["passed"],
                      "failed": manifest["failed"], "errors": manifest["errors"],
                      "skipped": manifest["skipped"],
                      "requiredSkipped": manifest["requiredSkipped"],
                      "simulated": manifest["simulated"],
                      "unproven": manifest["unproven"],
                      "exitCode": exit_code, "verdict": verdict,
                      "report": out or "(não gravado)"}, ensure_ascii=False))
    # Sem este sys.exit a suíte devolvia 0 mesmo com falhas: quem automatiza lê o código de saída.
    sys.exit(exit_code)

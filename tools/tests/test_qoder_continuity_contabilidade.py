"""Contabilidade operacional do driver de continuidade (MKT-FINAL-00, ETAPA J).

Cobre o finding Q06-F01: o histórico autodeclarava `CIRCUIT_OPEN` enquanto o próprio
mecanismo registrava circuito `CLOSED`, e o checkpoint afirmava `lockReleased: false`
com a trava já ausente. A causa raiz medida é que `validate_history_event` só validava
forma (schema, campos obrigatórios, enum, evidência) e nunca confrontava o `result`
autoral com o estado que o mecanismo mede.

Regra que estes testes exigem do driver:
  1. O mecanismo MEDE circuito e trava no instante do append.
  2. Uma declaração autoral que contradiga a medição é RECUSADA (nada é gravado).
  3. Uma declaração que não pode ser confrontada (estado desconhecido) é ACEITA, mas
     fica marcada em `declaredUnverified` — nunca tratada como comprovada.
  4. A linha anexada carrega `measuredState` (medição do mecanismo), e esse campo não
     entra na visão autoral: reappend do mesmo evento continua idempotente.
  5. O mecanismo distingue intenção de liberação, liberação efetiva, confirmação
     posterior e estado ainda desconhecido; confirmação posterior nunca é registrada
     como realizada.

Escrita temporária sempre em `<checkout-principal>/.workspace/tmp/qoder-continuity-tests`.
O diretório é resolvido pelo `--git-common-dir`, e não pelo ancestral `.git` do arquivo:
dentro de uma worktree o ancestral `.git` é um arquivo, e o driver recusa estado sob
`.workspace/worktrees/<x>/.workspace/` (`raiz-operacional-duplicada`).
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
_OMIT = object()

REASON_CIRCUITO = "resultado-contradiz-circuito-medido"
REASON_TRAVA = "liberacao-contradiz-trava-medida"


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


def main_checkout_root(start: str):
    """Raiz do checkout PRINCIPAL, mesmo quando o teste roda dentro de uma worktree."""
    try:
        p = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=start,
                           capture_output=True, text=True, timeout=60)
        if p.returncode == 0:
            common = os.path.realpath(p.stdout.strip())
            if os.path.basename(common) == ".git":
                return os.path.dirname(common)
    except (OSError, subprocess.SubprocessError):
        pass
    return find_repo_root(start)


MAIN = main_checkout_root(HERE)
if not MAIN:
    raise SystemExit("nenhum checkout encontrado a partir de " + HERE)

CANDIDATE = os.environ.get("QODER_CTX_ALVO") or os.path.normpath(
    os.path.join(HERE, "..", "qoder_continuity.py"))
TMPBASE = os.path.join(MAIN, ".workspace", "tmp", "qoder-continuity-tests")
STATION_PLAN = {
    "schema": "qoder-foundation/control-plane@1",
    "oldAutomationId": "job-antigo-da-estacao",
    "newAutomationId": "job-novo-da-estacao",
    "legacyLocks": [[".workspace/tmp/legado/RUN.lock", "trava do domínio anterior"]],
}
GIT_URI = "https://github.com/exemplo/continuidade-teste.git"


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


def state_payload(**over):
    d = {"schema": "qoder-foundation/state@1", "updatedAtUtc": "", "ownerSessionId": "s1",
         "ownerRunId": "r1", "branch": "feat/ctx", "head": "abc1234",
         "worktree": ".workspace/worktrees/ctx", "taskId": "A1", "attemptId": "1",
         "outcome": "blocked", "changedFiles": ["a.md"], "testsRun": ["test_qoder_continuity"],
         "evidence": ["evidencias/contencao.md"], "partialWork": {"exists": True},
         "nextEligible": {"taskId": "A1", "why": "menor seq"}, "lockReleased": False}
    d.update(over)
    return json.dumps(d, ensure_ascii=False)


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


class Base(unittest.TestCase):
    def setUp(self):
        os.makedirs(TMPBASE, exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix="ctb-", dir=TMPBASE)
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

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    # ------------------------------------------------------------------ utilidades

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

    def append(self, event):
        return self.drive(["history-append", "--json", json.dumps(event, ensure_ascii=False)])

    def appended(self):
        path = os.path.join(self.state, "RUN-HISTORY.jsonl")
        if not os.path.exists(path):
            return []
        return [json.loads(ln) for ln in read(path).splitlines() if ln.strip()]

    def blockers_closed(self):
        """Estado em que o mecanismo já registrou circuito fechado (fixture explícita)."""
        write(os.path.join(self.state, "BLOCKERS.json"), json.dumps(
            {"schema": "qoder-foundation/blockers@1", "events": [], "blockers": {},
             "circuit": {"state": "CLOSED", "opens": 0}},
            ensure_ascii=False, indent=2) + "\n")

    def block(self, **over):
        args = ["breaker-record", "--category", "infra", "--task-id", "A1",
                "--cause", "porta-ocupada", "--relevant-state", "estado-medido",
                "--evidence-class", "log", "--evidence-ref", "evidencias/contencao.md",
                "--required-action", "decisao-do-titular"]
        return self.drive(args + list(over.get("extra", [])))

    def acquire(self, run_id="r1", task_id="A1"):
        return self.drive(["lock-acquire", "--session-id", "s1", "--run-id", run_id,
                           "--task-id", task_id])

    def release(self, run_id="r1", session_id="s1"):
        return self.drive(["lock-release", "--session-id", session_id, "--run-id", run_id])

    def assertDistincao(self, out):
        d = out.get("distincao")
        self.assertIsInstance(d, dict, out)
        for key in ("intencaoDeLiberacao", "liberacaoEfetiva", "confirmacaoPosterior",
                    "estadoAindaDesconhecido"):
            self.assertIn(key, d, out)
        self.assertIs(d["confirmacaoPosterior"], False, out)


class TestContabilidadeOperacional(Base):
    """Os 12 cenários exigidos pela ETAPA J, mais o estado ainda desconhecido."""

    # ---------------------------------------------------------------- 1. circuito fechado

    def test_j01_circuito_fechado(self):
        """J-01: circuito fechado e medido; nada é recusado por contradição."""
        self.blockers_closed()
        rc, out = self.append(h2())
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        ms = row.get("measuredState")
        self.assertIsInstance(ms, dict, row)
        self.assertEqual(ms["circuit"]["state"], "CLOSED", row)
        self.assertEqual(ms["circuit"]["source"], "BLOCKERS.json", row)
        self.assertIs(ms["lock"]["present"], False, row)
        self.assertEqual(row.get("declaredUnverified"), [], row)
        self.assertDistincao(out)
        self.assertIs(out["distincao"]["estadoAindaDesconhecido"], False, out)

    # ---------------------------------------------------------------- 2. primeiro bloqueio

    def test_j02_primeiro_bloqueio(self):
        """J-02: um bloqueio não abre o circuito; declarar CIRCUIT_OPEN é recusado."""
        self.blockers_closed()
        rc, out = self.block()
        self.assertEqual((rc, out.get("result")), (0, "BLOCK_RECORDED"), out)
        self.assertEqual(out["circuit"]["state"], "CLOSED", out)
        self.assertEqual(out["consecutive"], 1, out)

        rc, out = self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertEqual(out.get("reason"), REASON_CIRCUITO, out)
        self.assertEqual(self.appended(), [], "recusa não pode ter gravado linha")
        self.assertDistincao(out)
        self.assertEqual(out["measuredState"]["circuit"]["state"], "CLOSED", out)

        rc, out = self.append(h2(eventId="ev-2", result="BLOCKED", verdict="bloqueado"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertEqual(self.appended()[0]["measuredState"]["circuit"]["state"], "CLOSED")

    # ------------------------------------------------- 3. segundo bloqueio equivalente

    def test_j03_segundo_bloqueio_equivalente(self):
        """J-03: dois bloqueios equivalentes abrem o circuito; aí CIRCUIT_OPEN é coerente."""
        self.blockers_closed()
        rc1, out1 = self.block()
        self.assertEqual((rc1, out1.get("result")), (0, "BLOCK_RECORDED"), out1)
        rc2, out2 = self.block()
        self.assertEqual((rc2, out2.get("result")), (2, "CIRCUIT_OPEN"), out2)
        self.assertEqual(out2["circuit"]["state"], "OPEN", out2)
        self.assertEqual(out2["consecutive"], 2, out2)

        rc, out = self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "OPEN", row)
        self.assertEqual(row["declaredUnverified"], [], row)

    # ---------------------------------------------------------------- 4. circuito aberto

    def test_j04_circuito_aberto(self):
        """J-04: com o circuito aberto, um resultado que não o afirma continua aceito e a
        divergência fica VISÍVEL na linha, em vez de silenciosa."""
        self.blockers_closed()
        self.block()
        rc, out = self.block()
        self.assertEqual(out.get("result"), "CIRCUIT_OPEN", out)

        rc, out = self.append(h2(result="PROGRESSED"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["result"], "PROGRESSED", row)
        self.assertEqual(row["measuredState"]["circuit"]["state"], "OPEN", row)

    # ---------------------------------------------------------------- 5. resolução autorizada

    def test_j05_resolucao_autorizada(self):
        """J-05: `breaker-close` com evidência fecha o circuito; a declaração antiga volta
        a ser recusada e o histórico anterior não é reescrito."""
        self.blockers_closed()
        self.block()
        self.block()
        rc, out = self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)

        rc, out = self.drive(["breaker-close", "--evidence-path", "prova.txt"])
        self.assertEqual((rc, out.get("result")), (0, "CIRCUIT_CLOSED"), out)
        self.assertEqual(out["circuit"]["state"], "CLOSED", out)

        rc, out = self.append(h2(eventId="ev-2", result="CIRCUIT_OPEN",
                                 verdict="circuito aberto de novo"))
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertEqual(out.get("reason"), REASON_CIRCUITO, out)
        rows = self.appended()
        self.assertEqual(len(rows), 1, rows)
        self.assertEqual(rows[0]["measuredState"]["circuit"]["state"], "OPEN", rows[0])

    # ---------------------------------------------------------------- 6. trava ainda presente

    def test_j06_trava_ainda_presente(self):
        """J-06: declarar liberação com a trava presente é recusado (resultado futuro
        gravado como realizado); declarar não-liberação é aceito."""
        self.blockers_closed()
        rc, out = self.acquire()
        self.assertEqual(rc, 0, out)

        rc, out = self.append(h2(lockReleased=True, verdict="trava liberada"))
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertEqual(out.get("reason"), REASON_TRAVA, out)
        self.assertEqual(self.appended(), [], "recusa não pode ter gravado linha")
        self.assertDistincao(out)
        self.assertIs(out["distincao"]["intencaoDeLiberacao"], True, out)
        self.assertIs(out["distincao"]["liberacaoEfetiva"], False, out)
        self.assertTrue(os.path.exists(os.path.join(self.state, "RUN.lock")),
                        "a recusa não pode ter mexido na trava")

        rc, out = self.append(h2(eventId="ev-2", lockReleased=False, verdict="posse mantida"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertIs(self.appended()[0]["measuredState"]["lock"]["present"], True)

    # ---------------------------------------------------------------- 7. liberação confirmada

    def test_j07_liberacao_confirmada(self):
        """J-07: com a trava efetivamente ausente, declarar liberação é aceito e a linha
        registra a medição do mecanismo."""
        self.blockers_closed()
        rc, out = self.acquire()
        self.assertEqual(rc, 0, out)
        rc, out = self.release()
        self.assertEqual(rc, 0, out)
        self.assertFalse(os.path.exists(os.path.join(self.state, "RUN.lock")), out)

        rc, out = self.append(h2(lockReleased=True, verdict="trava liberada"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertIs(row["measuredState"]["lock"]["present"], False, row)
        self.assertEqual(row["declaredUnverified"], [], row)
        self.assertDistincao(out)
        self.assertIs(out["distincao"]["liberacaoEfetiva"], True, out)

    # ---------------------------------------------------------------- 8. falha após liberação

    def test_j08_falha_apos_liberacao(self):
        """J-08: run que falha depois de liberar registra a falha e a liberação; uma
        afirmação de posse que não existe mais é recusada."""
        self.blockers_closed()
        self.acquire()
        self.release()

        rc, out = self.append(h2(result="BLOCKED", lockReleased=True,
                                 verdict="falhou apos liberar a trava"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertIs(self.appended()[0]["measuredState"]["lock"]["present"], False)

        rc, out = self.append(h2(eventId="ev-2", result="BLOCKED", lockReleased=False,
                                 verdict="ainda de posse"))
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertEqual(out.get("reason"), REASON_TRAVA, out)
        self.assertIs(out["distincao"]["intencaoDeLiberacao"], False, out)
        self.assertIs(out["distincao"]["liberacaoEfetiva"], True, out)
        self.assertEqual(len(self.appended()), 1, self.appended())

    # ---------------------------------------------------------------- 9. encerramento parcial

    def test_j09_encerramento_parcial(self):
        """J-09: checkpoint escrito, evento final anexado e trava ainda presente são
        estágios distintos e nomeados."""
        self.blockers_closed()
        rc, out = self.acquire()
        self.assertEqual(rc, 0, out)
        rc, out = self.drive(["state-write", "--json", state_payload(),
                              "--lock-root", self.state])
        self.assertEqual(rc, 0, out)
        rc, out = self.drive(["closure-status"])
        self.assertEqual((rc, out.get("result")), (0, "PARTIAL_CLOSURE"), out)
        self.assertEqual(out.get("pending"), ["evento-final-no-historico", "lock-release"], out)

        rc, out = self.append(h2(lockReleased=False, verdict="posse mantida"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        rc, out = self.drive(["closure-status"])
        self.assertEqual((rc, out.get("result")), (0, "AWAITING_LOCK_RELEASE"), out)

        rc, out = self.release()
        self.assertEqual(rc, 0, out)
        rc, out = self.drive(["closure-status"])
        self.assertEqual((rc, out.get("result")), (0, "CLOSED"), out)

    # ---------------------------------------------------------------- 10. recuperação idempotente

    def test_j10_recuperacao_idempotente(self):
        """J-10: reappend do mesmo evento continua idempotente mesmo com o estado medido
        mudando entre as duas chamadas; payload divergente segue recusado."""
        self.blockers_closed()
        ev = h2()
        rc, out = self.append(ev)
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertIn("measuredState", self.appended()[0])

        rc, out = self.acquire()
        self.assertEqual(rc, 0, out)

        rc, out = self.append(ev)
        self.assertEqual((rc, out.get("result")), (0, "DUPLICATE_IGNORED"), out)
        self.assertEqual(len(self.appended()), 1, self.appended())

        rc, out = self.append(dict(ev, verdict="versao reescrita"))
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        self.assertEqual(out.get("reason"), "evento-duplicado-divergente", out)
        self.assertEqual(len(self.appended()), 1, self.appended())

    # ---------------------------------------------------------------- 11. NO_ELIGIBLE_WORK

    def test_j11_no_eligible_work(self):
        """J-11: `NO_ELIGIBLE_WORK` continua aceito sem taskId e com taskId."""
        self.blockers_closed()
        rc, out = self.append(h2(result="NO_ELIGIBLE_WORK", taskId=None,
                                 verdict="fila sem item elegivel"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertIsNone(self.appended()[0].get("taskId"))

        rc, out = self.append(h2(eventId="ev-2", result="NO_ELIGIBLE_WORK",
                                 verdict="fila sem item elegivel"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertEqual(self.appended()[1]["measuredState"]["circuit"]["state"], "CLOSED")

    # ---------------------------------------------------------------- 12. ausência de taskId

    def test_j12_ausencia_de_taskid(self):
        """J-12: a regra de taskId é preservada — só os resultados de `HISTORY_NO_TASK_OK`
        dispensam o campo."""
        self.blockers_closed()
        for i, result in enumerate(("PROGRESSED", "COMPLETED", "VALIDATED")):
            rc, out = self.append(h2(eventId=f"ev-{i}", result=result, taskId=_OMIT))
            self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
            self.assertIn("taskId", json.dumps(out, ensure_ascii=False), out)
        self.assertEqual(self.appended(), [], "nenhuma recusa pode ter gravado linha")

        for i, result in enumerate(("BLOCKED", "NEEDS_HUMAN", "SKIPPED_BUSY")):
            rc, out = self.append(h2(eventId=f"ev-ok-{i}", result=result, taskId=_OMIT))
            self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertEqual(len(self.appended()), 3, self.appended())

    # ------------------------------------------------- 13. estado ainda desconhecido

    def test_j13_estado_ainda_desconhecido(self):
        """J-13: sem `BLOCKERS.json` o circuito é DESCONHECIDO; a declaração é aceita mas
        marcada como não verificada — nunca tratada como comprovada."""
        rc, out = self.append(h2(result="CIRCUIT_OPEN", verdict="circuito aberto"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        row = self.appended()[0]
        self.assertEqual(row["measuredState"]["circuit"]["state"], "DESCONHECIDO", row)
        self.assertEqual(row["measuredState"]["circuit"]["source"], "ausente", row)
        self.assertEqual(row["declaredUnverified"], ["circuit"], row)
        self.assertDistincao(out)
        self.assertIs(out["distincao"]["estadoAindaDesconhecido"], True, out)

        # a trava é sempre mensurável: nunca entra em declaredUnverified
        rc, out = self.append(h2(eventId="ev-2", lockReleased=True, verdict="liberada"))
        self.assertEqual((rc, out.get("result")), (0, "APPENDED"), out)
        self.assertEqual(self.appended()[1]["declaredUnverified"], [], self.appended()[1])

    # ------------------------------------------------- integridade das evidências

    def test_j14_contradiccao_nao_toca_arquivo(self):
        """J-14: uma recusa por contradição não altera nenhum arquivo do estado."""
        self.blockers_closed()
        self.acquire()
        before = {p: (os.path.exists(os.path.join(self.state, p)),
                      sha256_file(os.path.join(self.state, p))
                      if os.path.exists(os.path.join(self.state, p)) else None)
                  for p in ("BLOCKERS.json", "RUN.lock", "RUN-HISTORY.jsonl")}
        self.assertFalse(before["RUN-HISTORY.jsonl"][0], before)

        rc, out = self.append(h2(lockReleased=True, verdict="trava liberada"))
        self.assertEqual((rc, out.get("result")), (2, "REFUSED"), out)
        after = {p: (os.path.exists(os.path.join(self.state, p)),
                     sha256_file(os.path.join(self.state, p))
                     if os.path.exists(os.path.join(self.state, p)) else None)
                 for p in before}
        self.assertEqual(before, after, "a recusa não pode ter escrito nada")


if __name__ == "__main__":
    unittest.main(verbosity=2)

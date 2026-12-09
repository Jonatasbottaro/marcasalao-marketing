"""QODER-04 (Etapa I) — regressão QA-AUTO-01..18 do mecanismo de continuidade.

Reutiliza os helpers homologados de `synthetic_tests.py` (mesmo sandbox, mesmo subprocess real)
sem alterar aquele arquivo. Cada caso declara a classe de evidência:

  REAL = o módulo foi exercitado de fato (processo, disco, releitura)
  SIM  = o cenário depende do harness Qoder (agendador) e foi modelado por entrada equivalente;
         comprova a decisão do módulo, não o comportamento interno do Qoder.

Uso: python regression_qoder04.py [--keep]
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import sys
import time
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import qf  # noqa: E402  (apenas para recomputar o hash canônico em casos de adulteração)
import synthetic_tests  # noqa: E402
from synthetic_tests import (BACKLOG_OK, HOST, QF, SANDBOX, acquire, fresh,  # noqa: E402
                             run, state_payload, write_backlog)

# Permite rodar a MESMA suíte contra uma variante do módulo (prova red-green). Sem a
# variável, o alvo é o `qf.py` homologado.
QF_ALVO = os.environ.get("QF_ALVO")
if QF_ALVO:
    synthetic_tests.QF = os.path.abspath(QF_ALVO)

RESULTS: list[dict] = []
FAKE = os.path.join(SANDBOX, "raiz")
ATT = os.path.join(SANDBOX, "CONTROL-PLANE-ATTESTATION.json")
EVID_REL = "evidencias/contencao-qoder03.md"


def qcheck(tid, name, kind, steps, expect, observed, ok, note=""):
    RESULTS.append({"id": tid, "name": name, "class": kind, "expectation": expect,
                    "observed": observed, "commands": steps, "verdict": "PASS" if ok else "FAIL",
                    "note": note})
    print(f"[{'PASS' if ok else 'FAIL'}] {tid} {name} ({kind})")


def fake_raiz():
    """Raiz isolada com `.git/config` legível (identidade de repositório sem subprocesso)."""
    os.makedirs(os.path.join(FAKE, ".git"), exist_ok=True)
    with open(os.path.join(FAKE, ".git", "config"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write('[core]\n\tbare = false\n[remote "origin"]\n\turl = https://github.com/exemplo/teste.git\n')
    os.makedirs(os.path.join(FAKE, "evidencias"), exist_ok=True)
    with open(os.path.join(FAKE, EVID_REL), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("evidencia de contencao (QODER-03)\n")
    return FAKE


def write_attestation(**over):
    args = ["attest-write", "--raiz", FAKE, "--supervisor-session-id", "sup-1",
            "--workspace-id", "ws-1", "--evidence-ref", EVID_REL,
            "--old-automation-revision", "3", "--source", "qoder_cron list"]
    for k, v in over.items():
        flag = "--" + k.replace("_", "-")
        if v is True:
            args.append(flag)
        else:
            args += [flag, str(v)]
    return run(args)


def tamper(fn):
    with open(ATT, "r", encoding="utf-8") as fh:
        obj = json.load(fh)
    fn(obj)
    if obj.pop("__no_rehash", False) is not True:
        obj["integrityHash"] = qf.attestation_digest(obj)
    with open(ATT, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)
    return obj


def domain(*extra):
    return run(["domain-check", "--raiz", FAKE] + list(extra))


def problems(out):
    """Problemas da atestação no sinal bloqueante de job; [] quando não há sinal (esperado em red)."""
    for s in out.get("signals", []):
        if s.get("kind") == "job" and s.get("blocking"):
            return s.get("attestationProblems") or []
    return []


def blockers(out, kind):
    return [s for s in out.get("signals", []) if s.get("kind") == kind and s.get("blocking")]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def iso(delta_seconds=0):
    return (datetime.now(timezone.utc) + timedelta(seconds=delta_seconds)).strftime(
        "%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


# --------------------------------------------------------------------------- casos


def qa01():
    fresh(); fake_raiz()
    rc1, clear, _ = domain("--old-job-disabled")
    rc2, blocked, _ = domain("--old-job-disabled", "--studio-port-listening")
    ok = (rc1 == 0 and clear.get("result") == "CLEAR" and clear.get("blockingCount") == 0 and
          rc2 == 2 and blocked.get("result") == "BLOCKED")
    qcheck("QA-AUTO-01", "agendador disponível e antiga desativada; domínio limpo",
           "SIM",
           ["domain-check --old-job-disabled", "domain-check --old-job-disabled --studio-port-listening"],
           "domínio aprovado só quando as demais verificações também passam",
           {"limpo": clear.get("result"), "comPorta": blocked.get("result"),
            "sinais": clear.get("signals")}, ok,
           "SIM: a disponibilidade de qoder_cron no executor é modelada pela flag; o que se prova "
           "é a decisão do módulo.")


def qa02():
    fresh(); fake_raiz()
    rc, out, _ = domain()
    job = [s for s in out.get("signals", []) if s.get("kind") == "job"]
    ok = rc == 2 and out.get("result") == "BLOCKED" and len(job) == 1 and job[0].get("blocking")
    qcheck("QA-AUTO-02", "qoder_cron indisponível e sem comprovação alternativa", "REAL",
           ["domain-check (sem flags)"],
           "BLOCKED: sem atestação válida, a automação antiga continua não confirmada",
           {"resultado": out.get("result"), "sinalJob": job}, ok,
           "comportamento original preservado: nenhuma flag nova é exigida para continuar bloqueando.")


def qa03():
    fresh(); fake_raiz()
    rcw, w, _ = write_attestation()
    rcv, v, _ = run(["attest-verify", "--raiz", FAKE, "--attestation", ATT])
    rcd, d, _ = domain("--attestation", ATT)
    att = [s for s in d.get("signals", []) if s.get("kind") == "attestation"]
    ok = (rcw == 0 and w.get("result") == "WRITTEN" and rcv == 0 and v.get("result") == "VALID" and
          rcd == 0 and d.get("result") == "CLEAR" and len(att) == 1 and att[0].get("blocking") is False
          and att[0].get("validUntilUtc"))
    qcheck("QA-AUTO-03", "atestação válida do supervisor libera o domínio", "REAL",
           ["attest-write", "attest-verify", "domain-check --attestation"],
           "CLEAR com sinal de atestação não bloqueante, id e validade registrados",
           {"escrita": w.get("result"), "verificacao": v.get("result"), "dominio": d.get("result"),
            "atestacao": att}, ok,
           "a atestação é evidência histórica do supervisor, não estado vivo do agendador.")


def qa04():
    fresh(); fake_raiz()
    write_attestation()
    tamper(lambda o: o.__setitem__("validUntilUtc", iso(-3600)))
    rc1, exp, _ = domain("--attestation", ATT)
    tamper(lambda o: (o.__setitem__("observedAtUtc", iso(-30 * 3600)),
                      o.__setitem__("validUntilUtc", iso(3600))))
    rc2, over, _ = domain("--attestation", ATT)
    p1 = problems(exp)
    p2 = problems(over)
    ok = (rc1 == 2 and "expirada" in p1 and rc2 == 2 and "validade-acima-do-teto" in p2)
    qcheck("QA-AUTO-04", "atestação expirada ou com validade acima do teto de 24 h", "REAL",
           ["attest-write", "adulterar validUntilUtc (passado)", "domain-check --attestation",
            "adulterar observedAtUtc/validUntilUtc (30 h)", "domain-check --attestation"],
           "BLOCKED em ambos; validade curta não é renovável por reuso do arquivo",
           {"expirada": p1, "acimaDoTeto": p2}, ok,
           "o hash foi recalculado em ambos os casos: o bloqueio vem da regra de validade, "
           "não de corrupção.")


def qa05():
    fresh(); fake_raiz()
    write_attestation()
    tamper(lambda o: o.__setitem__("repositoryIdentity", "github.com/outro/repo"))
    rc1, repo, _ = domain("--attestation", ATT)
    tamper(lambda o: o.__setitem__("stationIdentity", "ESTACAO-INEXISTENTE"))
    rc2, st, _ = domain("--attestation", ATT)
    p1 = problems(repo)
    p2 = problems(st)
    ok = (rc1 == 2 and "repositorio-divergente" in p1 and rc2 == 2 and "estacao-divergente" in p2)
    qcheck("QA-AUTO-05", "atestação de outro repositório ou de outra estação", "REAL",
           ["attest-write", "adulterar repositoryIdentity", "domain-check --attestation",
            "adulterar stationIdentity", "domain-check --attestation"],
           "BLOCKED: a atestação não é transferível entre repositórios nem entre estações",
           {"repositorio": p1, "estacao": p2}, ok,
           "identidade do repositório lida do próprio `.git/config` pelo executor.")


def qa06():
    fresh(); fake_raiz()
    write_attestation()
    tamper(lambda o: (o.__setitem__("oldAutomationId", "00000000-0000-0000-0000-000000000000"),
                      o.__setitem__("__no_rehash", True)))
    rc1, corrupt, _ = domain("--attestation", ATT)
    with open(ATT, "w", encoding="utf-8") as fh:
        fh.write("{nao-e-json")
    rc2, bad, _ = domain("--attestation", ATT)
    p1 = problems(corrupt)
    p2 = problems(bad)
    ok = rc1 == 2 and "integridade-violada" in p1 and rc2 == 2 and any("ilegivel" in x for x in p2)
    qcheck("QA-AUTO-06", "atestação corrompida ou ilegível", "REAL",
           ["attest-write", "adulterar campo sem recalcular hash", "domain-check --attestation",
            "gravar JSON malformado", "domain-check --attestation"],
           "BLOCKED: o hash detecta corrupção; arquivo ilegível não é tratado como ausente",
           {"corrompida": p1, "ilegivel": p2}, ok,
           "SHA-256 é detecção de corrupção, não assinatura digital (missão §10.1).")


def qa07():
    fresh(); fake_raiz()
    write_attestation()
    lockdir = os.path.join(FAKE, ".workspace", "tmp", "r42")
    os.makedirs(lockdir, exist_ok=True)
    with open(os.path.join(lockdir, "RUN.lock"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"sessionId: s-antiga\nrunId: r-antigo\ntaskId: T-041\nattemptId: 1\n"
                 f"startedUtc: {iso(-600)}\nheartbeatUtc: {iso(-60)}\nhost: {HOST}\n")
    rc, out, _ = domain("--attestation", ATT)
    locks = blockers(out, "lock")
    ok = rc == 2 and out.get("result") == "BLOCKED" and len(locks) == 1
    qcheck("QA-AUTO-07", "atestação válida com trava antiga viva (< 90 min)", "REAL",
           ["attest-write", "criar .workspace/tmp/r42/RUN.lock recente", "domain-check --attestation"],
           "BLOCKED: a atestação não substitui as verificações independentes de concorrência",
           {"resultado": out.get("result"), "travaViva": locks}, ok,
           "a proteção de domínio continua obrigatória mesmo com comprovação do supervisor.")


def qa08():
    fresh(); fake_raiz()
    write_attestation()
    rc, out, _ = domain("--attestation", ATT, "--active-execution-sessions", "sess-exec-1")
    sess = blockers(out, "session")
    ok = rc == 2 and out.get("result") == "BLOCKED" and len(sess) == 1
    qcheck("QA-AUTO-08", "atestação válida com sessão de execução ativa", "REAL",
           ["attest-write", "domain-check --attestation --active-execution-sessions sess-exec-1"],
           "BLOCKED: execução concorrente observada impede o domínio",
           {"resultado": out.get("result"), "sessao": sess}, ok,
           "a observação de sessão ativa é informada pelo executor; o módulo recusa.")


def qa09():
    fresh(); fake_raiz()
    write_attestation()
    rc, out, _ = domain("--attestation", ATT, "--old-job-observed-enabled")
    job = blockers(out, "job")
    ok = rc == 2 and out.get("result") == "BLOCKED" and len(job) == 1
    qcheck("QA-AUTO-09", "contradição entre atestação e observação do agendador", "REAL",
           ["attest-write", "domain-check --attestation --old-job-observed-enabled"],
           "BLOCKED: sinal contraditório prevalece sobre a comprovação histórica",
           {"resultado": out.get("result"), "sinalJob": job}, ok,
           "nenhum sinal contraditório é ignorado para obter sucesso (missão §10.4).")


def qa10():
    fresh(); fake_raiz()
    write_attestation()
    base = ["breaker-record", "--category", "ferramenta-ausente-no-harness", "--task-id", "B2",
            "--cause", "qoder_cron_indisponivel", "--relevant-state", "domain-check",
            "--evidence-class", "log-run", "--threshold", "2"]
    run(base + ["--evidence-ref", "runs/a.md"])
    rc2, rec, _ = run(base + ["--evidence-ref", "runs/b.md"])
    rcg, gate, _ = run(["gate-check", "--raiz", FAKE, "--attestation", ATT])
    bp = write_backlog(json.loads(json.dumps(BACKLOG_OK)))
    rcn, nxt, _ = run(["backlog-next", "--raiz", FAKE, "--file", bp])
    ok = (rec.get("result") == "CIRCUIT_OPEN" and rcg == 2 and
          gate.get("result") == "LOGICAL_SUSPENSION" and gate.get("realDeactivation") is False and
          rcn == 2 and nxt.get("result") == "CIRCUIT_OPEN" and "id" not in nxt)
    qcheck("QA-AUTO-10", "circuito aberto sem qoder_cron: suspensão lógica", "REAL",
           ["breaker-record x2 (mesma digital)", "gate-check", "backlog-next"],
           "suspensão lógica: nenhuma tarefa eleita, e a saída distingue suspensão de desativação",
           {"circuito": rec.get("result"), "gate": gate.get("result"),
            "selecao": nxt.get("result"), "idEleito": nxt.get("id")}, ok,
           "a lista `eligible` do CIRCUIT_OPEN é diagnóstica e não autoriza trabalho.")


def qa11():
    fresh(); fake_raiz()
    acquire("s1", "r1")
    rc1, refused, _ = run(["state-write", "--raiz", FAKE, "--lock-root", SANDBOX,
                           "--json", state_payload(ownerSessionId="s2", ownerRunId="r2")])
    rc2, wrote, _ = run(["state-write", "--raiz", FAKE, "--lock-root", SANDBOX,
                         "--json", state_payload()])
    rc3, noLock, _ = run(["state-write", "--raiz", FAKE, "--lock-root", os.path.join(SANDBOX, "vazio"),
                          "--json", state_payload()])
    ok = (rc1 == 2 and refused.get("result") == "REFUSED" and
          refused.get("reason") == "sem-posse-da-trava" and
          rc2 == 0 and wrote.get("result") == "WRITTEN" and
          wrote.get("ownership", {}).get("verified") is True and
          rc3 == 2 and noLock.get("result") == "REFUSED")
    qcheck("QA-AUTO-11", "checkpoint só é escrito pelo dono da trava", "REAL",
           ["lock-acquire s1/r1", "state-write --lock-root com dono s2/r2",
            "state-write --lock-root com dono s1/r1", "state-write --lock-root inexistente"],
           "REFUSED sem posse (sessionId, runId); WRITTEN com posse verificada",
           {"outroDono": refused.get("result"), "proprioDono": wrote.get("result"),
            "semTrava": noLock.get("result")}, ok,
           "a recusa não altera o checkpoint anterior.")


def qa12():
    fresh(); fake_raiz()
    bp = write_backlog(json.loads(json.dumps(BACKLOG_OK)))
    base = ["breaker-record", "--category", "concorrencia", "--task-id", "A1",
            "--cause", "lock_tomado_por_outro_run", "--relevant-state", "lock-held",
            "--evidence-class", "log-run", "--threshold", "2"]
    run(base + ["--evidence-ref", "runs/x.md"])
    run(base + ["--evidence-ref", "runs/y.md"])
    with open(os.path.join(SANDBOX, "BLOCKERS.json"), "r", encoding="utf-8") as fh:
        before = json.load(fh)
    ev = os.path.join(SANDBOX, "evidencia-resolucao.md")
    with open(ev, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("resolucao comprovada\n")
    rc, closed, _ = run(["breaker-close", "--raiz", FAKE, "--task-id", "A1", "--evidence-path", ev])
    with open(os.path.join(SANDBOX, "BLOCKERS.json"), "r", encoding="utf-8") as fh:
        after = json.load(fh)
    rcn, nxt, _ = run(["backlog-next", "--raiz", FAKE, "--file", bp])
    blk = list(after.get("blockers", {}).values())[0]
    ok = (rc == 0 and closed.get("result") == "CIRCUIT_CLOSED" and
          len(after["events"]) > len(before["events"]) and
          blk.get("state") == "closed" and blk.get("closureEvidence") and
          after["circuit"]["state"] == "CLOSED" and rcn == 0 and nxt.get("result") == "SELECTED")
    qcheck("QA-AUTO-12", "resolução formal do bloqueio com evidência, preservando histórico", "REAL",
           ["breaker-record x2", "breaker-close --task-id A1 --evidence-path real",
            "backlog-next"],
           "bloqueio fechado com evidência, eventos preservados e seleção restabelecida",
           {"fechamento": closed.get("result"), "eventosAntes": len(before["events"]),
            "eventosDepois": len(after["events"]), "estadoBloqueio": blk.get("state"),
            "selecao": nxt.get("result")}, ok,
           "nenhum evento ou bloqueio anterior foi apagado (missão §12).")


def qa13():
    fresh(); fake_raiz()
    acquire("s1", "r1")
    run(["state-write", "--raiz", FAKE, "--lock-root", SANDBOX, "--json", state_payload()])
    rc, other, _ = acquire("s2", "r1")
    rcs, st, _ = run(["state-read", "--raiz", FAKE])
    ok = (rc == 2 and other.get("result") == "HELD_BY_OTHER" and
          "sessionId" in (other.get("reason") or "") and
          rcs == 0 and st.get("result") == "VALID" and
          st.get("data", {}).get("ownerSessionId") == "s1")
    qcheck("QA-AUTO-13", "executor reiniciado: posse é o par (sessionId, runId)", "REAL",
           ["lock-acquire s1/r1", "state-write", "lock-acquire s2/r1 (mesmo runId)", "state-read"],
           "retomada idempotente é recusada a outra sessão; o checkpoint continua legível",
           {"outraSessao": other.get("result"), "motivo": other.get("reason"),
            "checkpoint": st.get("result")}, ok,
           "correção de hardening: o ramo de retomada comparava apenas runId.")


def qa14():
    fresh(); fake_raiz()
    acquire("s1", "r1")
    run(["state-write", "--raiz", FAKE, "--lock-root", SANDBOX, "--json", state_payload()])
    bp = write_backlog(json.loads(json.dumps(BACKLOG_OK)))
    run(["breaker-record", "--category", "ambiente", "--task-id", "B2", "--cause", "chrome_abort",
         "--relevant-state", "browser", "--evidence-class", "log-run"])
    alvos = [os.path.join(SANDBOX, "CURRENT-STATE.json"), bp, os.path.join(SANDBOX, "BLOCKERS.json")]
    antes = {p: sha(p) for p in alvos}
    rc, w, _ = write_attestation()
    depois = {p: sha(p) for p in alvos}
    ok = rc == 0 and w.get("result") == "WRITTEN" and antes == depois
    qcheck("QA-AUTO-14", "escrita de controle do supervisor não toca o estado operacional", "REAL",
           ["state-write", "backlog", "breaker-record", "hash dos 3 arquivos", "attest-write",
            "hash dos 3 arquivos"],
           "nenhum byte de checkpoint, backlog ou bloqueios é alterado pela atestação",
           {"escrita": w.get("result"), "hashesIguais": antes == depois}, ok,
           "supervisor e executor não disputam o mesmo arquivo de estado.")


def qa15():
    fresh(); fake_raiz()
    write_attestation()
    rcr, rev, _ = run(["attest-revoke", "--raiz", FAKE, "--reason", "evidencia-reobservada",
                       "--by-session-id", "sup-1"])
    rcd, blocked, _ = domain("--attestation", ATT)
    rcw, refused, _ = write_attestation()
    rcw2, again, _ = write_attestation(clear_revocation=True)
    rcd2, clear, _ = domain("--attestation", ATT)
    p = problems(blocked)
    ok = (rcr == 0 and rev.get("result") == "REVOKED" and rev.get("attestationKept") is True and
          rcd == 2 and "revogada" in p and rcw == 2 and
          refused.get("reason") == "revogacao-vigente" and rcw2 == 0 and
          again.get("result") == "WRITTEN" and rcd2 == 0 and clear.get("result") == "CLEAR")
    qcheck("QA-AUTO-15", "revogação local da atestação", "REAL",
           ["attest-write", "attest-revoke", "domain-check --attestation",
            "attest-write (sem --clear-revocation)", "attest-write --clear-revocation",
            "domain-check --attestation"],
           "revogação bloqueia o uso, preserva o arquivo e exige reobservação explícita",
           {"revogada": p, "reatestarSemLimpar": refused.get("reason"),
            "reatestarLimpando": again.get("result"), "dominioDepois": clear.get("result")}, ok,
           "a atestação revogada não é apagada: a evidência continua auditável.")


def qa16():
    fresh(); fake_raiz()
    write_attestation()
    base = ["breaker-record", "--category", "ferramenta-ausente-no-harness", "--task-id", "B2",
            "--cause", "qoder_cron_indisponivel", "--relevant-state", "domain-check",
            "--evidence-class", "log-run", "--threshold", "2"]
    run(base + ["--evidence-ref", "runs/a.md"])
    run(base + ["--evidence-ref", "runs/b.md"])
    bp = write_backlog(json.loads(json.dumps(BACKLOG_OK)))
    rcg, gate, _ = run(["gate-check", "--raiz", FAKE])
    rcn, nxt, _ = run(["backlog-next", "--raiz", FAKE, "--file", bp])
    rcl, lock, _ = run(["lock-status", "--raiz", FAKE])
    ok = (rcg == 2 and gate.get("result") == "LOGICAL_SUSPENSION" and
          rcn == 2 and nxt.get("result") == "CIRCUIT_OPEN" and
          lock.get("present") is False)
    qcheck("QA-AUTO-16", "disparo agendado com circuito aberto: nenhuma aquisição", "REAL",
           ["breaker-record x2", "gate-check", "backlog-next", "lock-status"],
           "o run encerra no gate, não elege tarefa e não adquire trava",
           {"gate": gate.get("result"), "selecao": nxt.get("result"),
            "travaPresente": lock.get("present")}, ok,
           "a ordem do prompt revisado é gate-check antes de qualquer aquisição.")


def qa17():
    fresh(); fake_raiz()
    run(["state-write", "--raiz", FAKE, "--json", state_payload(taskId="T-1")])
    run(["state-write", "--raiz", FAKE, "--json", state_payload(taskId="T-2")])
    p = os.path.join(SANDBOX, "CURRENT-STATE.json")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write('{"schema": "qoder-foundation/state@1", "truncado')
    rc, out, _ = run(["state-read", "--raiz", FAKE])
    ok = (rc == 0 and out.get("result") == "RECOVERED_FROM_PREV" and
          out.get("data", {}).get("taskId") == "T-1" and out.get("quarantined"))
    qcheck("QA-AUTO-17", "checkpoint corrompido por escrita interrompida", "REAL",
           ["state-write T-1", "state-write T-2", "truncar CURRENT-STATE.json", "state-read"],
           "recuperação a partir do .prev, com o arquivo corrompido preservado em .invalid/",
           {"resultado": out.get("result"), "taskIdRecuperado": out.get("data", {}).get("taskId"),
            "quarentena": bool(out.get("quarantined"))}, ok,
           "nenhum estado é inventado: só o .prev válido é servido.")


def qa18():
    fresh(); fake_raiz()
    rc1, w1, _ = write_attestation()
    id1 = w1.get("attestationId")
    rc2, w2, _ = write_attestation()
    id2 = w2.get("attestationId")
    files = sorted(n for n in os.listdir(SANDBOX) if n.startswith("CONTROL-PLANE-ATTESTATION"))
    rc3, v, _ = run(["attest-verify", "--raiz", FAKE, "--attestation", ATT])
    ok = (rc1 == 0 and rc2 == 0 and id1 != id2 and
          files == ["CONTROL-PLANE-ATTESTATION.json", "CONTROL-PLANE-ATTESTATION.json.prev"] and
          rc3 == 0 and v.get("result") == "VALID" and v.get("attestationId") == id2)
    qcheck("QA-AUTO-18", "atestação idempotente: uma única vigente, anterior preservada", "SIM",
           ["attest-write", "attest-write", "listagem do diretório", "attest-verify"],
           "sem duplicatas; a anterior fica em .prev e a vigente é a última",
           {"ids": [id1, id2], "arquivos": files, "vigente": v.get("attestationId")}, ok,
           "SIM: a não-duplicação do JOB agendado é do plano de controle (verificada por "
           "`qoder_cron list` no relatório); aqui só se prova a idempotência do arquivo.")


def main():
    casos = [qa01, qa02, qa03, qa04, qa05, qa06, qa07, qa08, qa09, qa10, qa11, qa12, qa13, qa14,
             qa15, qa16, qa17, qa18]
    for fn in casos:
        try:
            fn()
        except Exception as exc:
            qcheck(fn.__name__.upper(), fn.__doc__ or "", "REAL", [], "sem exceção",
                   {"excecao": f"{type(exc).__name__}: {exc}"}, False)
    passed = sum(1 for r in RESULTS if r["verdict"] == "PASS")
    real = sum(1 for r in RESULTS if r["class"] == "REAL")
    sim = sum(1 for r in RESULTS if r["class"] == "SIM")
    out = {"executedAtUtc": iso(), "python": sys.version.split()[0], "sandbox": SANDBOX,
           "qfTarget": synthetic_tests.QF, "qfSha256": sha(synthetic_tests.QF),
           "total": len(RESULTS), "pass": passed,
           "fail": len(RESULTS) - passed, "real": real, "sim": sim, "results": RESULTS}
    with open(os.path.join(HERE, "regression-qoder04-results.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
    print(f"\n{passed}/{len(RESULTS)} PASS  (REAL={real}, SIM={sim})")
    if not os.environ.get("QF_KEEP"):
        shutil.rmtree(SANDBOX, ignore_errors=True)
    return 0 if passed == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())

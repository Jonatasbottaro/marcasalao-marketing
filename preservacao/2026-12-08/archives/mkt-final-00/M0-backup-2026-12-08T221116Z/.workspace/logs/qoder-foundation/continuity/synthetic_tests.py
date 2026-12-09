"""ETAPA J — homologação sintética dos mecanismos auxiliares (T01–T15).

Executa o módulo `qf.py` como processo real (subprocess) contra um sandbox de estado, para
cada caso: comando, resultado observado, código de saída e asserção. Nada aqui toca o
diretório de estado vivo da automação, o ledger do Qoder, redes, APIs ou render.

Classificação obrigatória por caso (missão §17):
  - REAL  = o mecanismo foi exercitado de fato (processo, disco, conteúdo lido de volta)
  - SIM   = cenário depende do harness Qoder (agendador, sessão, TaskFlow) e foi modelado
            por entrada equivalente; comprova a decisão do módulo, não o comportamento interno
            do Qoder.

Uso: python synthetic_tests.py [--keep]
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
QF = os.path.join(HERE, "qf.py")
SANDBOX = os.path.join(HERE, "sandbox")
RESULTS: list[dict] = []
HOST = f"ESCRITORIO | {os.path.abspath('.')}"


def run(args, stdin=None, cwd=None):
    p = subprocess.run([sys.executable, QF, "--root", SANDBOX] + args,
                       input=stdin, capture_output=True, text=True, cwd=cwd or os.path.abspath("."))
    try:
        out = json.loads(p.stdout)
    except Exception:
        out = {"raw": p.stdout.strip(), "stderr": p.stderr.strip()[:400]}
    return p.returncode, out, p.stderr


def spawn(args):
    return subprocess.Popen([sys.executable, QF, "--root", SANDBOX] + args,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def check(tid, name, kind, steps, expect, observed, ok, note=""):
    RESULTS.append({"id": tid, "name": name, "class": kind, "expectation": expect,
                    "observed": observed, "commands": steps, "verdict": "PASS" if ok else "FAIL",
                    "note": note})
    print(f"[{'PASS' if ok else 'FAIL'}] {tid} {name} ({kind})")


def fresh():
    if os.path.exists(SANDBOX):
        shutil.rmtree(SANDBOX)
    os.makedirs(SANDBOX)


def age_lock(minutes: int, run_id="old-run", session_id="old-session"):
    """Regrava a trava com heartbeat antigo, como faria um run interrompido."""
    p = os.path.join(SANDBOX, "RUN.lock")
    started = (datetime.now(timezone.utc) - timedelta(minutes=minutes + 5)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    hb = (datetime.now(timezone.utc) - timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    body = (f"sessionId: {session_id}\nrunId: {run_id}\ntaskId: T-X\nattemptId: 1\n"
            f"startedUtc: {started}\nheartbeatUtc: {hb}\nhost: {HOST}\n")
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(body)
    return p


def acquire(sid, rid, **kw):
    args = ["lock-acquire", "--session-id", sid, "--run-id", rid, "--task-id", "T-1",
            "--host", HOST]
    for k, v in kw.items():
        if v is True:
            args.append("--" + k.replace("_", "-"))
    return run(args)


def state_payload(**over):
    d = {"schema": "qoder-foundation/state@1", "updatedAtUtc": "", "ownerSessionId": "s1",
         "ownerRunId": "r1", "branch": "feat/x", "head": "abc", "worktree": ".workspace/worktrees/r42",
         "taskId": "T-1", "attemptId": "1", "outcome": "blocked", "changedFiles": ["a.md"],
         "testsRun": ["qf.py selftest"], "evidence": ["x.txt"], "partialWork": {"exists": True},
         "nextEligible": {"taskId": "T-1", "why": "menor seq"}, "lockReleased": True}
    d.update(over)
    return json.dumps(d, ensure_ascii=False)


BACKLOG_OK = {
    "schema": "qoder-foundation/backlog@1",
    "sequence": {"A1": 1, "B2": 2, "C3": 3, "D4": 4},
    "items": [
        {"id": "A1", "sourceId": "T-063", "title": "revalidar N.1-N.3", "description": "gate",
         "priority": "P0", "status": "pending", "dependencies": [], "acceptanceCriteria": ["rc0"],
         "evidence": [], "requiredTests": ["reuse_proof"], "ownership": "automation",
         "authorization": "autonomous", "attempts": [], "blocker": None, "lastUpdatedUtc": ""},
        {"id": "B2", "sourceId": "T-064", "title": "fluxo N.4 navegador", "description": "ui",
         "priority": "P1", "status": "pending", "dependencies": ["A1"], "acceptanceCriteria": ["12 passos"],
         "evidence": [], "requiredTests": ["ui"], "ownership": "automation",
         "authorization": "autonomous", "attempts": [], "blocker": None, "lastUpdatedUtc": ""},
        {"id": "C3", "sourceId": "T-055", "title": "testes automatizados", "description": "O",
         "priority": "P1", "status": "pending", "dependencies": ["B2"], "acceptanceCriteria": ["suite"],
         "evidence": [], "requiredTests": ["run_tests"], "ownership": "automation",
         "authorization": "mission:qoder03", "attempts": [], "blocker": None, "lastUpdatedUtc": ""},
        {"id": "D4", "sourceId": "T-065", "title": "testes negativos N.5", "description": "sem dependencia",
         "priority": "P2", "status": "pending", "dependencies": [], "acceptanceCriteria": ["10 recusas"],
         "evidence": [], "requiredTests": ["negative_proof"], "ownership": "automation",
         "authorization": "autonomous", "attempts": [], "blocker": None, "lastUpdatedUtc": ""},
    ],
}


def write_backlog(obj, name="BACKLOG.json"):
    p = os.path.join(SANDBOX, name)
    with open(p, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)
    return p


# ------------------------------------------------------------------------ casos


def t01():
    fresh()
    rc, out, _ = run(["lock-status"])
    rc2, acq, _ = acquire("sess-1", "run-1")
    back = read_lock()
    ok = (not out.get("present")) and acq.get("result") == "ACQUIRED" and \
        back["fields"]["runId"] == "run-1" and len(back["contractProblems"]) == 0 and rc2 == 0
    check("T01", "aquisição em ambiente limpo", "REAL",
          ["lock-status", "lock-acquire", "lock-status"],
          "sem trava -> ACQUIRED com os 7 campos e posse verificada por releitura",
          {"primeiro": out.get("present"), "resultado": acq.get("result"),
           "campos": sorted(back.get("fields", {})), "rc": rc2}, ok)


def read_lock():
    rc, out, _ = run(["lock-status"])
    return out


def t02():
    rc, acq, _ = acquire("sess-1", "run-1")
    rc2, again, _ = acquire("sess-1", "run-1")
    ok = again.get("result") == "REACQUIRED" and rc2 == 0
    check("T02", "retomada idempotente do mesmo run", "REAL",
          ["lock-acquire (repetido, mesmo sessionId+runId)"],
          "reexecução não gera segunda posse nem trava nova",
          {"resultado": again.get("result"), "rc": rc2,
           "runIdAinda": read_lock()["fields"].get("runId")}, ok,
          "idempotência exige o par (sessionId, runId); runId novo seria colisão (T04).")


def t03():
    # sessão completamente nova, sem memória de conversa, lendo só o disco
    run(["lock-release", "--run-id", "run-1"])
    payload = state_payload(ownerSessionId="sess-NOVA", ownerRunId="run-NOVA", outcome="blocked")
    rcw, w, _ = run(["state-write", "--json", payload])
    rcr, r, _ = run(["state-read"])
    rcn, nxt, _ = run(["backlog-next", "--file", write_backlog(BACKLOG_OK)])
    ok = w.get("result") == "WRITTEN" and r.get("result") == "VALID" and \
        r["data"]["ownerSessionId"] == "sess-NOVA" and nxt.get("result") == "SELECTED" and \
        nxt.get("id") == "A1"
    check("T03", "mudança de identidade de sessão (D03)", "REAL",
          ["lock-release", "state-write", "state-read", "backlog-next"],
          "sessão nova recupera branch/HEAD/tarefa/próxima pela leitura dos arquivos, sem ledger",
          {"escrita": w.get("result"), "leitura": r.get("result"),
           "ownerLido": r.get("data", {}).get("ownerSessionId"),
           "selecao": nxt.get("id"), "rc": [rcw, rcr, rcn]}, ok,
          "o sessionId é DADO gravado, não chave de acesso: nada aqui o exige igual ao anterior.")


def t04():
    fresh()
    rcA, a, _ = acquire("sess-A", "run-A")
    rcB, b, _ = acquire("sess-B", "run-B", no_running_item=True, session_inactive=True)
    single = a.get("result") == "ACQUIRED" and b.get("result") == "HELD_BY_OTHER" and rcB == 2
    # corrida real: 8 processos simultâneos por trava inexistente
    fresh()
    procs = [spawn(["lock-acquire", "--session-id", f"s{i}", "--run-id", f"r{i}", "--host", HOST])
             for i in range(8)]
    wins, others = [], []
    for pr in procs:
        so, _ = pr.communicate()
        try:
            d = json.loads(so)
        except Exception:
            d = {"result": "PARSE_FAIL"}
        (wins if d.get("result") == "ACQUIRED" else others).append(d.get("result"))
    race_ok = len(wins) == 1 and len(others) == 7
    ok = single and race_ok
    check("T04", "concorrência: dois runs + corrida de 8 processos", "REAL",
          ["lock-acquire A", "lock-acquire B", "8x lock-acquire simultâneos (Popen)"],
          "exatamente um vencedor em cada corrida; perdedores recusados com rc!=0",
          {"sequencial": [a.get("result"), b.get("result")],
           "concorrentes": {"vencedores": len(wins), "recusados": len(others),
                            "rcs": sorted([pr.returncode for pr in procs])}}, ok)


def t05():
    fresh()
    acquire("sess-A", "run-A")
    rc, hb, _ = run(["lock-heartbeat", "--run-id", "run-INTRUSO"])
    back = read_lock()
    ok = hb.get("result") == "NOT_OWNER" and rc == 2 and back["fields"]["runId"] == "run-A"
    check("T05", "heartbeat indevido", "REAL",
          ["lock-heartbeat --run-id de outro run"],
          "recusa e heartbeatUtc do dono não é renovado nem sobrescrito",
          {"resultado": hb.get("result"), "rc": rc,
           "donoPreservado": back["fields"].get("runId")}, ok)


def t06():
    rc, rel, _ = run(["lock-release", "--run-id", "run-INTRUSO"])
    back = read_lock()
    ok = rel.get("result") == "NOT_OWNER" and rc == 2 and back.get("present")
    rc2, rel2, _ = run(["lock-release", "--run-id", "run-A"])
    ok = ok and rel2.get("result") == "RELEASED" and not os.path.exists(os.path.join(SANDBOX, "RUN.lock")) \
        and rel2.get("verified") is True and rc2 == 0
    check("T06", "liberação indevida e liberação legítima", "REAL",
          ["lock-release de outro runId", "lock-release do dono"],
          "trava de outro dono nunca removida; remoção legítima confirmada por existsSync",
          {"intruso": rel.get("result"), "aindaPresente": bool(back.get("present")),
           "dono": rel2.get("result"), "existsSyncAfter": rel2.get("existsSyncAfter")}, ok)


def t07():
    fresh()
    age_lock(minutes=240, run_id="old-run", session_id="old-session")
    rcNoAge, denied, _ = run(["lock-acquire", "--session-id", "s", "--run-id", "r", "--host", HOST])
    rcPar, partial, _ = run(["lock-acquire", "--session-id", "s", "--run-id", "r2", "--host", HOST,
                             "--no-running-item"])
    rcOther, otherhost, _ = run(["lock-acquire", "--session-id", "s", "--run-id", "r3",
                                 "--host", "OUTRA-MAQUINA | /nao/existe",
                                 "--no-running-item", "--session-inactive"])
    rcFull, full, _ = run(["lock-acquire", "--session-id", "s", "--run-id", "r4", "--host", HOST,
                           "--no-running-item", "--session-inactive"])
    files = sorted(os.listdir(SANDBOX))
    preserved = [f for f in files if "orphan" in f]
    back = read_lock()
    ok = (denied.get("result") == "HELD_BY_OTHER" and partial.get("result") == "HELD_BY_OTHER"
          and otherhost.get("result") == "HELD_BY_OTHER" and full.get("result") == "CLAIMED"
          and preserved and back["fields"]["runId"] == "r4"
          and "c3_nenhuma_sessao_ativa_do_dono" in partial.get("evaluation", {}).get("missing", [])
          and "c4_host_coincide" in otherhost.get("evaluation", {}).get("missing", []))
    check("T07", "interrupção/anomalia: reivindicação de trava órfã", "REAL",
          ["age_lock(240min)", "acquire sem corroborações", "acquire com 1 de 4", "acquire host errado",
           "acquire com todas as corroborações"],
          "idade sozinha não reivindica; falta de qualquer corroboração recusa; reivindicada com sucesso "
          "preserva a trava anterior e grava o novo runId",
          {"semCorroboracao": denied.get("result"), "parcial": partial.get("result"),
           "faltavam": partial.get("evaluation", {}).get("missing"),
           "hostDivergente": otherhost.get("result"), "faltavamHost": otherhost.get("evaluation", {}).get("missing"),
           "completa": full.get("result"),
           "preservadaComo": preserved, "novoDono": back["fields"].get("runId")}, ok,
          "as corroborações 2 e 3 (item running / sessão ativa) são informadas pelo agente porque só o "
          "harness as conhece; o módulo RECUSA sem elas — é o guard-rail verificável.")


def t08():
    fresh()
    acquire("s1", "r1")
    run(["state-write", "--json", state_payload(ownerRunId="v1")])
    run(["state-write", "--json", state_payload(ownerRunId="v2")])
    p = os.path.join(SANDBOX, "CURRENT-STATE.json")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write('{"schema": "qoder-foundation/state@1", "updatedAtUtc": "trunc')
    rc, rec, _ = run(["state-read"])
    ok = rec.get("result") == "RECOVERED_FROM_PREV" and rec.get("data", {}).get("ownerRunId") == "v1"
    # agora sem prev válido também
    with open(p, "w", encoding="utf-8") as fh:
        fh.write("\x00\x01binário")
    os.unlink(p + ".prev")
    rc2, un, _ = run(["state-read"])
    qdir = os.path.join(SANDBOX, ".invalid")
    ok = ok and un.get("result") == "UNRECOVERABLE" and os.path.isdir(qdir) and len(os.listdir(qdir)) >= 2
    check("T08", "checkpoint inválido ou incompleto", "REAL",
          ["state-write x2", "corromper CURRENT-STATE.json (JSON truncado)", "state-read",
           "corromper de novo + remover .prev", "state-read"],
          "detectar, colocar em quarentena, preservar/restituir a última versão válida; sem prev -> estado bloqueado",
          {"recuperacao": rec.get("result"), "versaoRecuperada": rec.get("data", {}).get("ownerRunId"),
           "semPrev": un.get("result"), "quarentena": sorted(os.listdir(qdir))}, ok)


def t09():
    # TaskFlow indisponível: o módulo é stdlib puro. Prova estática + execução real sem harness.
    src = open(QF, encoding="utf-8").read()
    imports = sorted({ln.split()[1].split(".")[0] for ln in src.splitlines()
                      if ln.strip().startswith(("import ", "from "))})
    # fcntl/msvcrt são primitivas de bloqueio de arquivo do próprio SO (stdlib), introduzidas
    # na FASE C da QODER-03 para serializar a seção crítica da trava. Não são dependência de
    # harness: o módulo continua sem rede, sem Qoder e sem TaskFlow.
    allowed = ("__future__", "argparse", "hashlib", "json", "os", "socket", "sys", "time",
               "datetime", "fcntl", "msvcrt")
    outside = [m for m in imports if m not in allowed]
    refs = outside
    bp = write_backlog(json.loads(json.dumps(BACKLOG_OK)))
    env = {k: v for k, v in os.environ.items() if "QODER" not in k.upper() and "TASKFLOW" not in k.upper()}
    p = subprocess.run([sys.executable, QF, "--root", SANDBOX, "backlog-next", "--file", bp],
                       capture_output=True, text=True, env=env, cwd=os.path.abspath("."))
    out = json.loads(p.stdout) if p.stdout.strip().startswith("{") else {"raw": p.stdout[:200]}
    ok = p.returncode == 0 and not refs and out.get("result") == "SELECTED" and out.get("id") == "A1"
    check("T09", "TaskFlow indisponível", "SIM",
          ["varredura estática de importações/refs de harness em qf.py",
           "backlog-next com ambiente sem variáveis QODER/TASKFLOW"],
          "backlog/checkpoint próprios continuam operando; TaskFlow deixa de ser gate",
          {"dependenciasExternas": refs, "rc": p.returncode, "selecao": out.get("id"),
           "resultado": out.get("result")}, ok,
          "SIM: modela a indisponibilidade suprimindo variáveis de ambiente e provando que nenhuma "
          "chamada de harness existe no módulo. Não prova o comportamento interno do plugin TaskFlow.")


def t10():
    fresh()
    cyc = json.loads(json.dumps(BACKLOG_OK))
    cyc["items"][0]["dependencies"] = ["C3"]  # A1 <- C3 <- B2 <- A1
    p = write_backlog(cyc, "CYCLE.json")
    rc, v, _ = run(["backlog-validate", "--file", p])
    rc2, n, _ = run(["backlog-next", "--file", p])
    dup = json.loads(json.dumps(BACKLOG_OK))
    dup["items"].append(dict(dup["items"][0]))
    noCrit = json.loads(json.dumps(BACKLOG_OK))
    noCrit["items"][1]["acceptanceCriteria"] = []
    rc3, d, _ = run(["backlog-validate", "--file", write_backlog(dup, "DUP.json")])
    rc4, nc, _ = run(["backlog-validate", "--file", write_backlog(noCrit, "NOCRIT.json")])
    ok = ("dependencia-circular" in " ".join(v.get("problems", [])) and
          n.get("result") == "BLOCKED" and "ids-duplicados" in " ".join(d.get("problems", [])) and
          "sem-criterio-de-aceite" in " ".join(nc.get("problems", [])))
    check("T10", "dependência circular, ID duplicado, critério ausente", "REAL",
          ["backlog-validate CYCLE/DUP/NOCRIT", "backlog-next CYCLE"],
          "validação recusa e seleção não escolhe item de backlog inválido",
          {"ciclo": v.get("problems"), "selecao": n.get("result"), "duplicado": d.get("problems"),
           "semCriterio": nc.get("problems")}, ok)


def _complete_a1(p):
    evf = os.path.join(SANDBOX, "gate-a1.log")
    with open(evf, "w", encoding="utf-8") as fh:
        fh.write("rc=0" + chr(10))
    bl = json.load(open(p, encoding="utf-8"))
    bl["items"][0]["evidence"] = [evf]
    write_backlog(bl)
    for to in ("ready", "running", "awaiting_validation", "validated", "completed"):
        run(["backlog-transition", "--file", p, "--task-id", "A1", "--to", to])


def t11():
    fresh()
    p = write_backlog(json.loads(json.dumps(BACKLOG_OK)))
    _complete_a1(p)
    before = run(["backlog-next", "--file", p])[1]
    base = ["breaker-record", "--category", "concorrencia", "--task-id", "B2", "--cause",
            "lock_tomado_por_outro_run", "--blocking-dep", "A1", "--relevant-state",
            "lock-held", "--evidence-class", "log-run", "--threshold", "2"]
    rc1, o1, _ = run(base + ["--evidence-ref", "runs/2026-12-07T1010Z-bloqueio.md"])
    rc2, o2, _ = run(base + ["--evidence-ref", "runs/2026-12-07T1210Z-bloqueio.md"])
    rcs, st, _ = run(["breaker-status"])
    after = run(["backlog-next", "--file", p])[1]
    # alternância de causa na MESMA tarefa: o terceiro igual abre o circuito (anti-evasão)
    d4 = ["breaker-record", "--category", "ambiente", "--task-id", "D4", "--relevant-state",
          "browser", "--evidence-class", "log-run", "--threshold", "2"]
    altA = run(d4 + ["--cause", "chrome_abort"])[1]
    altB = run(d4 + ["--cause", "porta_em_uso"])[1]
    altA2 = run(d4 + ["--cause", "chrome_abort"])[1]
    ok = ("B2" in before.get("eligible", []) and "D4" in before.get("eligible", []) and
          o1.get("result") == "BLOCK_RECORDED" and o1.get("fingerprint") == o2.get("fingerprint") and
          o2.get("result") == "CIRCUIT_OPEN" and o2.get("consecutive") == 2 and
          st.get("result") == "OPEN" and "B2" not in after.get("eligible", []) and
          "D4" in after.get("eligible", []) and altA2.get("result") == "CIRCUIT_OPEN" and
          altB.get("result") == "BLOCK_RECORDED")
    check("T11", "estagnação: duas execuções bloqueadas com a mesma causa (D06)", "REAL",
          ["concluir A1 com evidência", "backlog-next (linha de base)",
           "breaker-record log das 10:10Z", "breaker-record log das 12:10Z (mesma digital)",
           "breaker-status", "backlog-next", "3x breaker-record alternando causa em D4"],
          "CIRCUIT_OPEN no 2º bloqueio igual; digital estável sem timestamp/mensagem; item travado sai "
          "da seleção sem afetar os demais; alternar causa não evita o circuito",
          {"linhaDeBase": before.get("eligible"), "primeiro": o1.get("result"),
           "segundo": o2.get("result"), "consecutivo": o2.get("consecutive"),
           "digitaisIguais": o1.get("fingerprint") == o2.get("fingerprint"),
           "circuito": st.get("result"), "apos": after.get("eligible"),
           "alternancia": [altA.get("result"), altB.get("result"), altA2.get("result")]}, ok,
          "threshold=2 conforme D06, sem precisar do 3º run. Reset por caminho de log novo seria evasão "
          "automática: a contagem só reinicia com sucesso real ou fechamento com evidência.")


def t12():
    ev = os.path.join(SANDBOX, "evidencia-resolucao.md")
    with open(ev, "w", encoding="utf-8") as fh:
        fh.write("prova de resolução: trava liberada e item reexecutado com rc 0")
    rc0, noEv, _ = run(["breaker-close"])
    rcW, wrong, _ = run(["breaker-close", "--evidence-path", "C:/caminho/que/nao/existe.md"])
    rc1, closed, _ = run(["breaker-close", "--task-id", "B2", "--evidence-path", ev])
    rc2, st, _ = run(["breaker-status"])
    after = run(["backlog-next", "--file", os.path.join(SANDBOX, "BACKLOG.json")])[1]
    # sucesso registrado na tarefa travada também libera a seleção (T12b)
    succ = run(["breaker-record", "--category", "ambiente", "--task-id", "D4", "--cause",
                "chrome_abort", "--relevant-state", "browser", "--evidence-class", "log-run",
                "--outcome", "success"])[1]
    afterSucc = run(["backlog-next", "--file", os.path.join(SANDBOX, "BACKLOG.json")])[1]
    ok = (noEv.get("result") == "REFUSED" and wrong.get("result") == "REFUSED" and
          closed.get("result") == "CIRCUIT_CLOSED" and st.get("result") == "CLOSED" and
          "B2" in after.get("eligible", []) and "D4" not in after.get("eligible", []) and
          succ.get("result") == "SUCCESS_RECORDED" and succ.get("blockersClosed") and
          "D4" in afterSucc.get("eligible", []))
    check("T12", "recuperação do circuito aberto", "REAL",
          ["breaker-close sem evidência", "breaker-close com evidência inexistente",
           "breaker-close --task-id B2 --evidence-path real", "breaker-status", "backlog-next",
           "breaker-record --outcome success em D4", "backlog-next"],
          "fechamento exige evidência objetiva existente no disco e devolve a elegibilidade; bloqueio "
          "de outra tarefa permanece; sucesso real também fecha os bloqueios da própria tarefa",
          {"semEvidencia": noEv.get("result"), "evidenciaFalsa": wrong.get("result"),
           "fechamento": closed.get("result"), "circuito": st.get("result"),
           "aposFechamento": after.get("eligible"), "sucesso": succ.get("result"),
           "blockersClosed": succ.get("blockersClosed"), "aposSucesso": afterSucc.get("eligible")}, ok,
          "retomar por idade ou por desejo de progredir é recusado: só evidência ou avanço real fecha.")


def t13():
    p = write_backlog(json.loads(json.dumps(BACKLOG_OK)))
    run(["breaker-close", "--evidence-path", os.path.join(SANDBOX, "evidencia-resolucao.md")])
    rcNoEv, refused, _ = run(["backlog-transition", "--file", p, "--task-id", "A1", "--to", "completed"])
    rcSkip, skip, _ = run(["backlog-transition", "--file", p, "--task-id", "A1", "--to", "ready"])
    rcReadyDone, readyDone, _ = run(["backlog-transition", "--file", p, "--task-id", "A1", "--to", "completed"])
    evf = os.path.join(SANDBOX, "gate.log")
    with open(evf, "w", encoding="utf-8") as fh:
        fh.write("rc=0\n")
    bl = json.load(open(p, encoding="utf-8"))
    bl["items"][0]["evidence"] = [evf]
    write_backlog(bl)
    chain = []
    for to in ("running", "awaiting_validation", "validated"):
        chain.append(run(["backlog-transition", "--file", p, "--task-id", "A1", "--to", to])[1].get("result"))
    rcDone, done, _ = run(["backlog-transition", "--file", p, "--task-id", "A1", "--to", "completed"])
    rc3, after, _ = run(["backlog-transition", "--file", p, "--task-id", "A1", "--to", "blocked"])
    nxt = run(["backlog-next", "--file", p])[1]
    ok = (refused.get("result") == "REFUSED" and skip.get("result") == "TRANSITIONED" and
          readyDone.get("result") == "REFUSED" and chain == ["TRANSITIONED"] * 3 and
          done.get("result") == "TRANSITIONED" and after.get("result") == "REFUSED" and
          nxt.get("id") == "B2")
    check("T13", "conclusão de tarefa e progressão da fila", "REAL",
          ["pending->completed sem evidência", "pending->ready", "ready->completed sem validação",
           "ready->running->awaiting_validation->validated->completed com evidência real",
           "completed->blocked", "backlog-next"],
          "nenhuma conclusão sem validação nem evidência; completed é terminal; a seleção avança ao sucessor",
          {"semEvidencia": refused.get("result"), "paraReady": skip.get("result"),
           "readyParaCompleted": readyDone.get("result"), "cadeia": chain,
           "concluida": done.get("result"), "posConclusao": after.get("result"),
           "proximo": nxt.get("id")}, ok,
          "B2 só virou elegível porque A1 fechou com evidência conferida no disco, não por presunção.")


def t14():
    bl = json.loads(json.dumps(BACKLOG_OK))
    for it in bl["items"]:
        it["status"] = "completed"
        it["evidence"] = ["qualquer"]
    p = write_backlog(bl, "DONE.json")
    rc, out, _ = run(["backlog-next", "--file", p])
    auth = json.loads(json.dumps(BACKLOG_OK))
    for it in auth["items"]:
        it["authorization"] = "none"
    rc2, out2, _ = run(["backlog-next", "--file", write_backlog(auth, "NOAUTH.json")])
    only = json.loads(json.dumps(BACKLOG_OK))
    only["items"][0]["authorization"] = "none"
    rc5, out5, _ = run(["backlog-next", "--file", write_backlog(only, "PARTIAL.json")])
    ok = (out.get("result") == "NO_ELIGIBLE_WORK" and rc == 2 and
          out2.get("result") == "NO_ELIGIBLE_WORK" and rc2 == 2 and
          out5.get("result") == "SELECTED" and out5.get("id") != "A1" and
          "A1" not in out5.get("eligible", []))
    check("T14", "nenhuma tarefa elegível e guarda de autorização", "REAL",
          ["backlog-next com tudo completed", "backlog-next com autorização negada em todos os itens",
           "backlog-next com autorização negada só no item de menor sequência"],
          "termina sem inventar trabalho; item fora do escopo aprovado nunca é selecionado",
          {"concluidos": out.get("result"), "rc": rc, "semAutorizacao": out2.get("result"),
           "rcSemAutorizacao": rc2, "parcial": out5.get("result"), "escolhido": out5.get("id"),
           "elegiveis": out5.get("eligible")}, ok,
          "o terceiro cenário é o que impede a automação de abrir fase fora do escopo aprovado "
          "apenas porque ela é a próxima da fila.")


def find_raiz():
    # sobe a partir do arquivo do teste: o cwd do runner não é contrato de nada
    d = os.path.dirname(os.path.abspath(__file__))
    while True:
        if os.path.isdir(os.path.join(d, ".workspace", "tmp", "r42")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            raise RuntimeError("RAIZ não encontrada a partir de " + __file__)
        d = parent


def t15():
    # parser tolerante ao formato real da trava órfã deixada pelo domínio antigo (campos com `=`)
    fresh()
    orphan = os.path.join(find_raiz(), ".workspace", "tmp", "r42",
                          "RUN.lock.orphan-2026-12-07T1111Z.txt")
    if not os.path.isfile(orphan):
        raise RuntimeError("evidência real ausente: " + orphan)
    real = open(orphan, encoding="utf-8").read()
    p = os.path.join(SANDBOX, "RUN.lock")
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(real)
    rc, st, _ = run(["lock-status"])
    parsed_ok = st.get("fields", {}).get("sessionId") == "786555bd-6efa-43d1-a316-5e2b53d835c9" and \
        not st.get("contractProblems")
    age = st.get("heartbeatAgeMin")
    rc2, acq, _ = run(["lock-acquire", "--session-id", "s", "--run-id", "r", "--host", HOST,
                       "--no-running-item", "--session-inactive"])
    compat = acq.get("result") in ("CLAIMED", "HELD_BY_OTHER")
    # domain-check: trava viva do domínio antigo bloqueia; só resíduo preservado não bloqueia
    os.unlink(os.path.join(SANDBOX, "RUN.lock")) if os.path.exists(os.path.join(SANDBOX, "RUN.lock")) else None
    rcd1, d1, _ = run(["domain-check", "--studio-port-listening"])
    rcd2, d2, _ = run(["domain-check", "--old-job-disabled"])
    rcd3, d3, _ = run(["domain-check"])
    ok = parsed_ok and compat and d1.get("result") == "BLOCKED" and d3.get("result") == "BLOCKED" and \
        d2.get("result") in ("CLEAR", "BLOCKED")
    check("T15", "conflito com a automação antiga", "REAL",
          ["copiar a trava órfã real (formato `=`) para o sandbox", "lock-status", "lock-acquire",
           "domain-check com porta em escuta / job desativado / sem flags"],
          "o parser lê o formato do domínio antigo sem violar o contrato; sinais de concorrência antiga bloqueiam",
          {"camposLidos": sorted(st.get("fields", {})), "idadeMin": age,
           "problemasContrato": st.get("contractProblems"), "aquisicaoCompativel": acq.get("result"),
           "domainPorta": d1.get("result"), "domainJobDisabled": d2.get("result"),
           "domainSemFlags": d3.get("result"),
           "blockingCount": d2.get("blockingCount")}, ok,
          "O caminho novo da trava não elimina a concorrência com a trava antiga: o domain-check é a "
          "camada que verifica o domínio anterior, não o nome do arquivo.")


def _collect(procs):
    out = []
    for kind, idx, pr in procs:
        so, _ = pr.communicate()
        try:
            d = json.loads(so)
        except Exception:
            d = {"result": "PARSE_FAIL"}
        out.append({"kind": kind, "idx": idx, "result": d.get("result"), "rc": pr.returncode})
    return out


def t16():
    # FASE C da QODER-03: N reivindicadores simultâneos sobre a MESMA trava órfã.
    fresh()
    age_lock(minutes=240, run_id="old-run", session_id="old-session")
    procs = [("claim", i, spawn(["lock-acquire", "--session-id", f"s{i}", "--run-id", f"c{i}",
                                 "--host", HOST, "--no-running-item", "--session-inactive"]))
             for i in range(8)]
    res = _collect(procs)
    wins = [r for r in res if r["result"] in ("CLAIMED", "ACQUIRED")]
    back = read_lock()
    orphans = sorted(f for f in os.listdir(SANDBOX) if "orphan" in f)
    ok = (len(wins) == 1 and back.get("present") and
          back["fields"].get("runId") == f"c{wins[0]['idx']}" and
          not back.get("contractProblems") and len(orphans) == 1 and
          all(r["rc"] in (0, 2) for r in res))
    check("T16", "corrida de reivindicação: 8 reivindicadores na mesma trava órfã", "REAL",
          ["age_lock(240min)", "8x lock-acquire simultâneos com todas as corroborações"],
          "exatamente um dono; os demais reencontram a trava nova e são recusados; uma única "
          "evidência órfã preservada",
          {"resultados": sorted(r["result"] for r in res), "vencedores": len(wins),
           "donoFinal": back.get("fields", {}).get("runId"), "orfaos": orphans,
           "rcs": sorted(r["rc"] for r in res)}, ok,
          "antes do guard de SO, dois reivindicadores podiam reler a mesma trava velha, criar "
          "tickets distintos (nome por runId) e vencer os dois: dois donos simultâneos.")


def t17():
    fresh()
    age_lock(minutes=240, run_id="old-run", session_id="old-session")
    procs = [("claim", i, spawn(["lock-acquire", "--session-id", f"s{i}", "--run-id", f"c{i}",
                                 "--host", HOST, "--no-running-item", "--session-inactive"]))
             for i in range(4)]
    procs += [("release", i, spawn(["lock-release", "--run-id", "old-run"])) for i in range(4)]
    res = _collect(procs)
    wins = [r for r in res if r["kind"] == "claim" and r["result"] in ("CLAIMED", "ACQUIRED")]
    released = [r for r in res if r["kind"] == "release" and r["result"] == "RELEASED"]
    back = read_lock()
    final = (back.get("fields") or {}).get("runId") if back.get("present") else None
    ok = (len(wins) <= 1 and all(r["rc"] in (0, 2) for r in res) and
          (not wins or (back.get("present") and final == f"c{wins[0]['idx']}")))
    check("T17", "corrida release x reivindicação", "REAL",
          ["age_lock(240min)", "4x lock-acquire + 4x lock-release(old-run) simultâneos"],
          "release obsoleto nunca apaga a trava de quem reivindicou: se alguém venceu, o arquivo "
          "final é dele",
          {"venceu": [f"c{r['idx']}" for r in wins], "released": len(released),
           "donoFinal": final, "presente": bool(back.get("present")),
           "rcs": sorted(r["rc"] for r in res)}, ok,
          "invariante: quem leu o runId antigo antes da troca não pode remover a trava nova.")


def t18():
    fresh()
    age_lock(minutes=240, run_id="old-run", session_id="old-session")
    procs = [("claim", 0, spawn(["lock-acquire", "--session-id", "s0", "--run-id", "c0",
                                 "--host", HOST, "--no-running-item", "--session-inactive"]))]
    procs += [("hb", i, spawn(["lock-heartbeat", "--run-id", "old-run"])) for i in range(4)]
    res = _collect(procs)
    wins = [r for r in res if r["kind"] == "claim" and r["result"] in ("CLAIMED", "ACQUIRED")]
    hbs = [r for r in res if r["kind"] == "hb" and r["result"] == "HEARTBEATED"]
    back = read_lock()
    final = (back.get("fields") or {}).get("runId") if back.get("present") else None
    ok = (len(wins) <= 1 and all(r["rc"] in (0, 2) for r in res) and
          (not wins or (back.get("present") and final == "c0")))
    check("T18", "corrida heartbeat x reivindicação", "REAL",
          ["age_lock(240min)", "1x lock-acquire + 4x lock-heartbeat(old-run) simultâneos"],
          "heartbeat do dono antigo não ressuscita a posse sobre a trava de quem reivindicou",
          {"venceu": len(wins), "heartbeatsAceitos": len(hbs), "donoFinal": final,
           "rcs": sorted(r["rc"] for r in res)}, ok,
          "invariante: ler->validar->escrever do heartbeat não pode intercalar com a substituição "
          "da trava por outro run.")


def main():
    for fn in (t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15,
               t16, t17, t18):
        try:
            fn()
        except Exception as exc:
            check(fn.__name__.upper(), fn.__doc__ or "", "REAL", [], "sem exceção",
                  {"excecao": f"{type(exc).__name__}: {exc}"}, False)
    passed = sum(1 for r in RESULTS if r["verdict"] == "PASS")
    real = sum(1 for r in RESULTS if r["class"] == "REAL")
    sim = sum(1 for r in RESULTS if r["class"] == "SIM")
    out = {"executedAtUtc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "python": sys.version.split()[0], "sandbox": SANDBOX, "total": len(RESULTS),
           "pass": passed, "fail": len(RESULTS) - passed, "real": real, "sim": sim,
           "results": RESULTS}
    with open(os.path.join(HERE, "synthetic-results.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
    print(f"\n{passed}/{len(RESULTS)} PASS  (REAL={real}, SIM={sim})")
    if not os.environ.get("QF_KEEP"):
        shutil.rmtree(SANDBOX, ignore_errors=True)
    return 0 if passed == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())

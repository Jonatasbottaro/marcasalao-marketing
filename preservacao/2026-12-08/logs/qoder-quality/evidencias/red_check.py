"""Prova red-green da QODER-04: as proteções novas são detectadas pelos testes?

Gera uma CÓPIA de `qf.py` com quatro proteções removidas (o anti-padrão que a missão proíbe)
e roda a MESMA suíte `regression_qoder04.py` contra ela. Espera-se que os casos que dependem
de cada proteção FALHEM. O `qf.py` homologado não é alterado.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONT = os.path.abspath(os.path.join(HERE, "..", "..", "logs", "qoder-foundation", "continuity"))
QF = os.path.join(CONT, "qf.py")
SUITE = os.path.join(CONT, "regression_qoder04.py")
OUT = os.path.join(HERE, "qf_sem_protecao.py")

PATCHES = [
    ("atestacao-cega",
     "            verdict = attestation_verdict(a.raiz, a.attestation, a.old_automation_id,\n"
     "                                          a.attestation_scope)",
     "            verdict = {\"valid\": True, \"path\": a.attestation, \"attestationId\": \"cego\",\n"
     "                       \"validUntilUtc\": \"9999\", \"observedAtUtc\": \"9999\"}"),
    ("checkpoint-sem-posse", "    if a.lock_root:", "    if False:"),
    ("retomada-sem-sessionid",
     "            if cur_fields.get(\"sessionId\") != a.session_id:",
     "            if False:"),
    ("selecao-sem-circuito",
     "    if a.circuit_open or circuit.get(\"state\") == \"OPEN\":",
     "    if False:"),
]


def main() -> int:
    src = open(QF, encoding="utf-8").read()
    for name, old, new in PATCHES:
        n = src.count(old)
        if n != 1:
            print(json.dumps({"erro": f"patch {name} nao aplicado", "ocorrencias": n}))
            return 3
        src = src.replace(old, new)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(src)
    env = dict(os.environ, QF_ALVO=OUT)
    p = subprocess.run([sys.executable, SUITE], capture_output=True, text=True, env=env,
                       cwd=os.path.abspath(os.path.join(CONT, "..", "..", "..")))
    res = json.load(open(os.path.join(CONT, "regression-qoder04-results.json"), encoding="utf-8"))
    falhas = [r["id"] for r in res["results"] if r["verdict"] == "FAIL"]
    esperado = {"QA-AUTO-04", "QA-AUTO-05", "QA-AUTO-06", "QA-AUTO-15", "QA-AUTO-11",
                "QA-AUTO-13", "QA-AUTO-10", "QA-AUTO-16"}
    faltando = sorted(esperado - set(falhas))
    print(json.dumps({
        "alvo": OUT,
        "patches": [n for n, _, _ in PATCHES],
        "total": res["total"], "pass": res["pass"], "fail": res["fail"],
        "falhas": falhas,
        "esperadoNaoDetectado": faltando,
        "redGreenOk": not faltando,
        "stdoutTail": p.stdout.strip().splitlines()[-3:],
    }, ensure_ascii=False, indent=2))
    return 0 if not faltando else 1


if __name__ == "__main__":
    sys.exit(main())

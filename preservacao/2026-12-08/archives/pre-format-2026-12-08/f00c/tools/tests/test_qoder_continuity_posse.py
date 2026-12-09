"""Posse da trava de execução (MKT-FINAL-00B, Etapa L).

Defeito medido nesta sessão: `lock-status` imprime `sessionId` e `runId` do dono em texto
aberto, e `lock-heartbeat`/`lock-release` comparavam **somente** `runId` — os dois subcomandos
nem aceitavam `--session-id`. Resultado executado: uma sessão estranha, com o runId lido do
próprio `lock-status`, obteve `HEARTBEATED` (renovando a posse alheia indefinidamente) e depois
`RELEASED` com `verified: true`, apagando a trava de um run vivo. O contrato do módulo diz o
contrário: a docstring afirma "heartbeat e liberação condicionados à posse"
(`tools/qoder_continuity.py:32`) e o acquire declara "posse é (sessionId, runId)"
(`tools/qoder_continuity.py:496`).

O que esta suíte prova:

* POS-01/02: um intruso que só conhece o runId **não** renova nem libera a trava alheia;
* POS-03: o dono legítimo (par correto) continua sendo aceito — a correção não quebra o fluxo;
* POS-04: sem `--session-id` o comando não roda (argparse recusa antes de tocar qualquer arquivo);
* POS-05/06: as recusas por runId divergente e por sessionId divergente continuam NOT_OWNER;
* em **todas** as recusas o arquivo da trava fica byte a byte idêntico (sha256 medido) e o
  estado do run dono não é carimbado como liberado.

Classificação: REAL — o driver foi executado de verdade contra estado sintético em
`<raiz>/.workspace/tmp/qoder-continuity-tests`; o "intruso" é outra sessão sintética, não um
agente real (SIMULACAO do evento do mundo, REAL do comportamento do mecanismo).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE = os.path.join(HERE, "test_qoder_continuity.py")


def _carregar_suite_base():
    spec = importlib.util.spec_from_file_location("ctx_suite_posse", SUITE)
    if spec is None or spec.loader is None:
        raise ImportError("não foi possível carregar " + SUITE)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["ctx_suite_posse"] = modulo
    spec.loader.exec_module(modulo)
    return modulo


CTX = _carregar_suite_base()
TMPBASE = CTX.TMPBASE
CANDIDATE = CTX.CANDIDATE
GIT_URI = CTX.GIT_URI


def sha(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


class TestPosseDaTrava(unittest.TestCase):
    def setUp(self):
        os.makedirs(TMPBASE, exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix="posse-", dir=TMPBASE)
        self.repo = os.path.join(self.tmp, "checkout")
        os.makedirs(os.path.join(self.repo, ".git"), exist_ok=True)
        with open(os.path.join(self.repo, ".git", "config"), "w", encoding="utf-8") as fh:
            fh.write('[core]\n\tbare = false\n[remote "origin"]\n\turl = ' + GIT_URI + "\n")
        self.state = os.path.join(self.tmp, "state")
        os.makedirs(self.state, exist_ok=True)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def drive(self, args):
        # --root é flag global (antes do subcomando); --raiz é flag do subcomando (depois).
        cmd = [sys.executable, CANDIDATE, "--root", self.state] + list(args) + ["--raiz", self.repo]
        p = subprocess.run(cmd, capture_output=True, text=True, cwd=self.repo,
                           encoding="utf-8", errors="replace", timeout=180)
        out = None
        if p.stdout.strip()[:1] == "{":
            try:
                out = json.loads(p.stdout)
            except json.JSONDecodeError:
                out = None
        return p.returncode, out if out is not None else {"raw": p.stdout.strip()[:300],
                                                          "stderr": p.stderr.strip()[:300]}

    def adquirir(self, sessao="SESSAO-A", run="RUN-A"):
        rc, out = self.drive(["lock-acquire", "--session-id", sessao, "--run-id", run])
        assert rc == 0, (rc, out)
        return os.path.join(self.state, "RUN.lock")

    def test_pos01_heartbeat_de_intruso_com_apenas_run_id_e_recusado(self):
        """POS-01: conhecer o runId (que o lock-status publica) não autoriza renovar a trava."""
        lock = self.adquirir()
        antes = sha(lock)
        rc, out = self.drive(["lock-heartbeat", "--run-id", "RUN-A"])
        self.assertEqual(rc, 2, {"saida": out, "motivo": "heartbeat sem posse completa nao pode ser exit 0"})
        self.assertEqual(sha(lock), antes, "recusa não pode alterar a trava")

    def test_pos02_release_de_intruso_nao_remove_a_trava(self):
        """POS-02: liberação por quem não é o par dono deixa a trava intacta no disco."""
        lock = self.adquirir()
        antes = sha(lock)
        rc, out = self.drive(["lock-release", "--run-id", "RUN-A"])
        self.assertEqual(rc, 2, {"saida": out, "motivo": "release sem posse completa nao pode ser exit 0"})
        self.assertTrue(os.path.exists(lock), "trava de outro dono nunca é removida")
        self.assertEqual(sha(lock), antes, "recusa não pode alterar a trava")
        rc2, st = self.drive(["lock-status"])
        self.assertEqual((st or {}).get("present"), True, st)

    def test_pos03_posse_legitima_continua_aceita(self):
        """POS-03: o dono (par correto) renova e libera — a correção não quebra o fluxo real."""
        lock = self.adquirir()
        rc, hb = self.drive(["lock-heartbeat", "--session-id", "SESSAO-A", "--run-id", "RUN-A"])
        self.assertEqual((hb or {}).get("result"), "HEARTBEATED", hb)
        self.assertEqual(rc, 0, hb)
        rc2, rel = self.drive(["lock-release", "--session-id", "SESSAO-A", "--run-id", "RUN-A"])
        self.assertEqual((rel or {}).get("result"), "RELEASED", rel)
        self.assertEqual(rel.get("verified"), True, rel)
        self.assertEqual(rc2, 0, rel)
        self.assertFalse(os.path.exists(lock))

    def test_pos04_sem_session_id_o_comando_nem_rouda(self):
        """POS-04: o par é obrigatório na interface; sem ele o driver recusa antes de escrever."""
        lock = self.adquirir()
        antes = sha(lock)
        for sub in ("lock-heartbeat", "lock-release"):
            rc, out = self.drive([sub, "--run-id", "RUN-A"])
            self.assertNotEqual(rc, 0, {"sub": sub, "saida": out})
            self.assertIn("--session-id", out.get("stderr", "") + json.dumps(out, ensure_ascii=False),
                          {"sub": sub, "saida": out})
        self.assertEqual(sha(lock), antes, "nenhum dos dois pode tocar a trava")

    def test_pos05_run_id_divergente_continua_not_owner(self):
        """POS-05: comportamento já correto preservado (sessão certa, run errado)."""
        lock = self.adquirir()
        antes = sha(lock)
        rc, out = self.drive(["lock-heartbeat", "--session-id", "SESSAO-A", "--run-id", "OUTRO-RUN"])
        self.assertEqual((out or {}).get("result"), "NOT_OWNER", out)
        self.assertEqual(rc, 2, out)
        self.assertEqual(sha(lock), antes)

    def test_pos06_sessao_divergente_com_mesmo_run_id_e_not_owner(self):
        """POS-06: mesma regra do acquire — posse é o par, metade não autoriza nada."""
        lock = self.adquirir()
        antes = sha(lock)
        rc, out = self.drive(["lock-heartbeat", "--session-id", "SESSAO-B", "--run-id", "RUN-A"])
        self.assertEqual((out or {}).get("result"), "NOT_OWNER", out)
        self.assertEqual(rc, 2, out)
        rc2, rel = self.drive(["lock-release", "--session-id", "SESSAO-B", "--run-id", "RUN-A"])
        self.assertEqual((rel or {}).get("result"), "NOT_OWNER", rel)
        self.assertEqual(rc2, 2, rel)
        self.assertTrue(os.path.exists(lock))
        self.assertEqual(sha(lock), antes)
        # e o dono legitimo segue conseguindo liberar depois das recusas
        rc3, ok = self.drive(["lock-release", "--session-id", "SESSAO-A", "--run-id", "RUN-A"])
        self.assertEqual((ok or {}).get("result"), "RELEASED", ok)
        self.assertEqual(rc3, 0, ok)


if __name__ == "__main__":
    unittest.main(verbosity=2)

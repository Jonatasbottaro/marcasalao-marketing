"""Contrato de modos do runner de continuidade (MKT-FINAL-00B, Etapa K.3).

A Etapa K.2 provou que o runner não aprova falsamente uma suíte que falhou. Esta suíte
cobre o que K.2 não cobriu: **o que cada modo promete**. Um runner que devolve `APROVADO`
para um diagnóstico parcial, ou que aceita uma linha de base apontando para o próprio
alvo, transforma uma execução honesta em prova de algo que não foi medido.

Contrato:

  M01 diagnóstico verde ................ exit 0, verdict DIAGNOSTICO (nunca APROVADO)
  M02 diagnóstico com falha ............. exit != 0, verdict != APROVADO
  M03 diagnóstico com obrigatório omitido exit != 0, verdict != APROVADO
  M04 comparativa sem --baseline ........ exit 3, CONFIGURACAO_AUSENTE
  M05 comparativa sem --target .......... exit 3, CONFIGURACAO_AUSENTE
  M06 comparativa com base == alvo ...... exit 3, CONFIGURACAO_AUSENTE
  M07 comparativa com base != alvo ...... exit 0, APROVADO, dois sha256 distintos
  M08 homologação sem --baseline ........ exit 3, CONFIGURACAO_AUSENTE
  M09 regressão sem base nem alvo ....... exit 0, APROVADO
  M10 regressão com --baseline .......... exit 0, baseline registrado, sem exigir alvo
  M11 comparativa com base == alvo em conteúdo distinto de caminho ... exit 3

Nenhum SKIP pode ser contabilizado como PASS.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
RUNNER = os.path.normpath(os.path.join(HERE, "..", "continuity_runner.py"))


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
    d = os.path.realpath(start)
    for _ in range(10):
        if os.path.exists(os.path.join(d, ".git")):
            return d
        up = os.path.dirname(d)
        if up == d:
            return None
        d = up
    return None


MAIN = main_checkout_root(HERE)
TMPBASE = os.path.join(MAIN, ".workspace", "tmp", "runner-modos")

SUITE_VERDE = '''
import unittest
RESULTS = []
class T(unittest.TestCase):
    def test_m01_ok(self):
        self.assertTrue(True)
    def test_m02_ok(self):
        self.assertEqual(1, 1)
'''

SUITE_UMA_FALHA = '''
import unittest
RESULTS = []
class T(unittest.TestCase):
    def test_f01_ok(self):
        self.assertTrue(True)
    def test_f02_falha(self):
        self.assertEqual(1, 2, "assertion proposital")
'''

SUITE_OBRIGATORIO_OMITIDO = '''
import unittest
RESULTS = []
class T(unittest.TestCase):
    def test_o01_presente(self):
        self.assertTrue(True)
'''


def write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


class Base(unittest.TestCase):
    def setUp(self):
        import shutil
        self.tmp = os.path.join(TMPBASE, self.id().rsplit(".", 1)[-1])
        if os.path.isdir(self.tmp):
            shutil.rmtree(self.tmp)
        os.makedirs(self.tmp, exist_ok=True)
        self.report = os.path.join(self.tmp, "relatorio.json")

    def suite(self, body: str, name: str = "sintetica.py") -> str:
        path = os.path.join(self.tmp, name)
        write(path, body)
        return path

    def modulo(self, name: str, body: str) -> str:
        path = os.path.join(self.tmp, name)
        write(path, body)
        return path

    def run_runner(self, suite_path: str, *extra: str):
        args = [sys.executable, RUNNER, "--suite", suite_path, "--report", self.report]
        args.extend(extra)
        p = subprocess.run(args, capture_output=True, text=True, timeout=300,
                           cwd=self.tmp, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        return p.returncode, p.stdout, p.stderr

    def manifest_from_stdout(self, stdout: str):
        for line in reversed([ln for ln in stdout.splitlines() if ln.strip()]):
            try:
                return json.loads(line)
            except json.JSONDecodeError:
                continue
        self.fail(f"nenhum JSON no stdout do runner:\n{stdout[:2000]}")


class TestModosDoRunner(Base):
    # M01 — diagnóstico verde não é aprovação
    def test_M01_diagnostico_verde_nao_e_aprovacao(self):
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "diagnostico")
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertNotEqual(m["verdict"], "APROVADO",
                            f"diagnóstico parcial não pode ser apresentado como aprovação: {m}")
        self.assertEqual(m["verdict"], "DIAGNOSTICO", m)
        self.assertEqual(m["mode"], "diagnostico", m)

    # M02 — diagnóstico com falha não é aprovação
    def test_M02_diagnostico_com_falha_nao_e_aprovacao(self):
        rc, out, err = self.run_runner(self.suite(SUITE_UMA_FALHA), "--mode", "diagnostico")
        m = self.manifest_from_stdout(out)
        self.assertNotEqual(rc, 0, (rc, out, err))
        self.assertNotEqual(m["verdict"], "APROVADO", m)
        self.assertEqual(m["failed"], 1, m)

    # M03 — diagnóstico com obrigatório omitido não é aprovação
    def test_M03_diagnostico_com_obrigatorio_omitido_nao_e_aprovacao(self):
        path = self.suite(SUITE_OBRIGATORIO_OMITIDO)
        req = os.path.join(self.tmp, "obrigatorios.json")
        write(req, json.dumps({"required": ["test_o01_presente", "test_o02_ausente"]}))
        rc, out, err = self.run_runner(path, "--mode", "diagnostico", "--required", req)
        m = self.manifest_from_stdout(out)
        self.assertNotEqual(rc, 0, (rc, out, err))
        self.assertNotEqual(m["verdict"], "APROVADO", m)
        self.assertEqual(m["requiredMissing"], ["test_o02_ausente"], m)

    # M04 — comparativa sem linha de base não homologa
    def test_M04_comparativa_sem_baseline_recusa(self):
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "comparativa")
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 3, (rc, out, err))
        self.assertEqual(m["verdict"], "CONFIGURACAO_AUSENTE", m)
        self.assertIn("baseline", m["configError"], m)

    # M05 — comparativa sem alvo não homologa: sem alvo não há o que comparar
    def test_M05_comparativa_sem_target_recusa(self):
        base = self.modulo("base.py", "BASE = 1\n")
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "comparativa",
                                       "--baseline", base)
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 3, (rc, out, err))
        self.assertEqual(m["verdict"], "CONFIGURACAO_AUSENTE", m)
        self.assertIn("target", m["configError"], m)

    # M06 — linha de base igual ao alvo não é comparação
    def test_M06_baseline_igual_ao_target_recusa(self):
        alvo = self.modulo("alvo.py", "ALVO = 1\n")
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "comparativa",
                                       "--baseline", alvo, "--target", alvo)
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 3, (rc, out, err))
        self.assertEqual(m["verdict"], "CONFIGURACAO_AUSENTE", m)
        self.assertIn("mesmo arquivo", m["configError"], m)

    # M07 — comparativa com base e alvo distintos, suíte verde
    def test_M07_comparativa_com_base_e_alvo_distintos_aprova(self):
        base = self.modulo("base.py", "BASE = 1\n")
        alvo = self.modulo("alvo.py", "ALVO = 2\n")
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "comparativa",
                                       "--baseline", base, "--target", alvo)
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "APROVADO", m)
        self.assertNotEqual(m["baseline"]["sha256"], m["target"]["sha256"], m)
        self.assertEqual(m["mode"], "comparativa", m)

    # M08 — homologação sem linha de base não homologa
    def test_M08_homologacao_sem_baseline_recusa(self):
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "homologacao")
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 3, (rc, out, err))
        self.assertEqual(m["verdict"], "CONFIGURACAO_AUSENTE", m)

    # M09 — regressão de um driver não exige base nem alvo
    def test_M09_regressao_sem_base_nem_alvo_aprova(self):
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "regressao")
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "APROVADO", m)
        self.assertIsNone(m["baseline"], m)
        self.assertIsNone(m["target"], m)

    # M10 — regressão com linha de base informada registra sem exigir alvo
    def test_M10_regressao_com_baseline_registra_sem_exigir_alvo(self):
        base = self.modulo("base.py", "BASE = 1\n")
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "regressao",
                                       "--baseline", base)
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "APROVADO", m)
        self.assertEqual(m["baseline"]["sha256"],
                         __import__("hashlib").sha256(b"BASE = 1\n").hexdigest(), m)
        self.assertIsNone(m["target"], m)

    # M11 — base e alvo em arquivos distintos porém de conteúdo idêntico não provam migração
    def test_M11_baseline_com_conteudo_identico_ao_target_recusa(self):
        base = self.modulo("base.py", "CONTEUDO = 1\n")
        alvo = self.modulo("alvo.py", "CONTEUDO = 1\n")
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE), "--mode", "comparativa",
                                       "--baseline", base, "--target", alvo)
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 3, (rc, out, err))
        self.assertEqual(m["verdict"], "CONFIGURACAO_AUSENTE", m)
        self.assertIn("mesmo conteúdo", m["configError"], m)


if __name__ == "__main__":
    unittest.main(verbosity=2)

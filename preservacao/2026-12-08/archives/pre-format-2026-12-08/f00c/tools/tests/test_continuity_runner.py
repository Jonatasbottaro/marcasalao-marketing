"""Regressão do próprio runner de continuidade.

Estes testes não exercitam o driver: exercitam o **runner** que decide se uma suíte foi
homologada. Cada cenário usa uma suíte sintética mínima, escrita em disco no momento do teste,
para que o resultado seja controlado e não dependa do estado real do repositório.

Contrato coberto (MKT-FINAL-00B, Etapa K.2):

  1. suíte inteiramente verde ............... exit 0, verdict APROVADO
  2. uma assertion falhando ................. exit != 0, verdict REPROVADO
  3. uma exceção não tratada ................ exit != 0, verdict REPROVADO
  4. um teste obrigatório omitido ........... exit != 0, verdict INCOMPLETO
  5. um teste opcional omitido .............. exit 0, ressalva registrada
  6. vários testes falhando ................. exit != 0, contagem exata
  7. erro na geração do relatório ........... exit code da suíte preservado
  8. interrupção antes do término ........... exit != 0, verdict INTERROMPIDO
  9. configuração obrigatória ausente ....... exit != 0, verdict CONFIGURACAO_AUSENTE
 10. relatório incompatível com exit code ... exit != 0, verdict INCONSISTENTE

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
TMPBASE = os.path.join(MAIN, ".workspace", "tmp", "runner-regression")

SUITE_VERDE = '''
import unittest
RESULTS = []
class T(unittest.TestCase):
    def test_r01_ok(self):
        self.assertTrue(True)
    def test_r02_ok(self):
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

SUITE_UMA_EXCECAO = '''
import unittest
RESULTS = []
class T(unittest.TestCase):
    def test_e01_ok(self):
        self.assertTrue(True)
    def test_e02_erro(self):
        raise RuntimeError("excecao proposital nao tratada")
'''

SUITE_OBRIGATORIO_OMITIDO = '''
import unittest
RESULTS = []
class T(unittest.TestCase):
    def test_o01_presente(self):
        self.assertTrue(True)
'''

SUITE_OPCIONAL_OMITIDO = '''
import unittest
RESULTS = []
OPTIONAL_TESTS = {
    "test_p02_opcional": "cenário dependente de recurso ausente nesta estação",
}
class T(unittest.TestCase):
    def test_p01_ok(self):
        self.assertTrue(True)
    def test_p02_opcional(self):
        self.skipTest("recurso indisponível na estação")
'''

SUITE_VARIOS_FALHANDO = '''
import unittest
RESULTS = []
class T(unittest.TestCase):
    def test_v01_ok(self):
        self.assertTrue(True)
    def test_v02_falha(self):
        self.assertEqual(1, 2)
    def test_v03_falha(self):
        self.assertEqual("a", "b")
    def test_v04_falha(self):
        self.assertIn(3, [1, 2])
    def test_v05_erro(self):
        raise ValueError("boom")
'''

SUITE_INTERROMPIDA = '''
import unittest
RESULTS = []
class T(unittest.TestCase):
    def test_i01_ok(self):
        self.assertTrue(True)
    def test_i02_interrompe(self):
        raise KeyboardInterrupt()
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

    def run_runner(self, suite_path: str, *extra: str):
        args = [sys.executable, RUNNER, "--suite", suite_path, "--report", self.report]
        args.extend(extra)
        p = subprocess.run(args, capture_output=True, text=True, timeout=300,
                           cwd=self.tmp, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        return p.returncode, p.stdout, p.stderr

    def load_report(self):
        with open(self.report, encoding="utf-8") as fh:
            return json.load(fh)

    def manifest_from_stdout(self, stdout: str):
        """O runner imprime o manifesto em JSON na última linha não vazia do stdout."""
        for line in reversed([ln for ln in stdout.splitlines() if ln.strip()]):
            try:
                return json.loads(line)
            except json.JSONDecodeError:
                continue
        self.fail(f"nenhum JSON no stdout do runner:\n{stdout[:2000]}")


class TestRunnerRegressao(Base):
    # 1 — suíte inteiramente verde
    def test_01_suite_verde_aprova(self):
        rc, out, err = self.run_runner(self.suite(SUITE_VERDE))
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "APROVADO", m)
        self.assertEqual(m["exitCode"], 0, m)
        self.assertEqual((m["total"], m["passed"], m["failed"], m["errors"],
                          m["skipped"], m["requiredSkipped"]), (2, 2, 0, 0, 0, 0), m)

    # 2 — uma assertion falhando
    def test_02_uma_assertion_falhando_reprova(self):
        rc, out, err = self.run_runner(self.suite(SUITE_UMA_FALHA))
        m = self.manifest_from_stdout(out)
        self.assertNotEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "REPROVADO", m)
        self.assertEqual(m["failed"], 1, m)
        self.assertEqual(m["errors"], 0, m)
        self.assertEqual(m["passed"], 1, m)

    # 3 — uma exceção não tratada
    def test_03_excecao_nao_tratada_reprova(self):
        rc, out, err = self.run_runner(self.suite(SUITE_UMA_EXCECAO))
        m = self.manifest_from_stdout(out)
        self.assertNotEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "REPROVADO", m)
        self.assertEqual(m["errors"], 1, m)
        self.assertEqual(m["failed"], 0, m)

    # 4 — um teste obrigatório omitido
    def test_04_obrigatorio_omitido_nao_homologa(self):
        path = self.suite(SUITE_OBRIGATORIO_OMITIDO)
        req = os.path.join(self.tmp, "obrigatorios.json")
        write(req, json.dumps({"required": ["test_o01_presente", "test_o02_ausente"]}))
        rc, out, err = self.run_runner(path, "--required", req)
        m = self.manifest_from_stdout(out)
        self.assertNotEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "INCOMPLETO", m)
        self.assertEqual(m["requiredMissing"], ["test_o02_ausente"], m)
        self.assertEqual(m["failed"], 0, m)
        self.assertEqual(m["errors"], 0, m)

    # 5 — um teste opcional omitido
    def test_05_opcional_omitido_aprova_com_ressalva(self):
        rc, out, err = self.run_runner(self.suite(SUITE_OPCIONAL_OMITIDO))
        m = self.manifest_from_stdout(out)
        self.assertEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "APROVADO", m)
        self.assertEqual(m["skipped"], 1, m)
        self.assertEqual(m["optionalSkipped"], 1, m)
        self.assertEqual(m["requiredSkipped"], 0, m)
        self.assertEqual(m["passed"], 1,
                         f"SKIP não pode ser contabilizado como PASS: {m}")
        self.assertTrue(m["ressalvas"], m)
        self.assertIn("recurso indisponível", json.dumps(m["ressalvas"], ensure_ascii=False), m)

    # 6 — vários testes falhando
    def test_06_varios_falhando_contagem_exata(self):
        rc, out, err = self.run_runner(self.suite(SUITE_VARIOS_FALHANDO))
        m = self.manifest_from_stdout(out)
        self.assertNotEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "REPROVADO", m)
        self.assertEqual((m["total"], m["passed"], m["failed"], m["errors"]),
                         (5, 1, 3, 1), m)

    # 7 — erro na geração do relatório
    def test_07_erro_de_relatorio_nao_altera_exit_code(self):
        path = self.suite(SUITE_VERDE)
        bloqueado = os.path.join(self.tmp, "nao-e-arquivo")
        os.makedirs(bloqueado, exist_ok=True)
        args = [sys.executable, RUNNER, "--suite", path, "--report", bloqueado]
        p = subprocess.run(args, capture_output=True, text=True, timeout=300, cwd=self.tmp)
        m = self.manifest_from_stdout(p.stdout)
        self.assertEqual(p.returncode, 0, (p.returncode, p.stdout, p.stderr))
        self.assertEqual(m["verdict"], "APROVADO", m)
        self.assertTrue(m["reportError"], m)

    # 8 — interrupção antes do término
    def test_08_interrupcao_nao_aprova(self):
        rc, out, err = self.run_runner(self.suite(SUITE_INTERROMPIDA))
        m = self.manifest_from_stdout(out)
        self.assertNotEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "INTERROMPIDO", m)

    # 9 — configuração obrigatória ausente
    def test_09_configuracao_ausente_explicita(self):
        inexistente = os.path.join(self.tmp, "nao-existe.py")
        rc, out, err = self.run_runner(inexistente)
        m = self.manifest_from_stdout(out)
        self.assertNotEqual(rc, 0, (rc, out, err))
        self.assertEqual(m["verdict"], "CONFIGURACAO_AUSENTE", m)
        self.assertTrue(m.get("configError"), m)

    # 10 — relatório incompatível com o código de saída
    def test_10_relatorio_incompativel_detectado(self):
        path = self.suite(SUITE_VERDE)
        inoculacao = os.path.join(self.tmp, "sabotagem.py")
        write(inoculacao, (
            "import continuity_runner as cr\n"
            "def sabota(caminho, manifesto):\n"
            "    cr._escrever_json(caminho, dict(manifesto, exitCode=99, verdict='INVENTADO'))\n"
            "cr.write_report = sabota\n"
        ))
        args = [sys.executable, RUNNER, "--suite", path, "--report", self.report,
                "--plugin", inoculacao]
        p = subprocess.run(args, capture_output=True, text=True, timeout=300, cwd=self.tmp,
                           env={**os.environ, "PYTHONPATH": os.path.dirname(RUNNER),
                                "PYTHONDONTWRITEBYTECODE": "1"})
        m = self.manifest_from_stdout(p.stdout)
        self.assertNotEqual(p.returncode, 0, (p.returncode, p.stdout, p.stderr))
        self.assertEqual(m["verdict"], "INCONSISTENTE", m)
        self.assertTrue(m.get("inconsistencia"), m)


if __name__ == "__main__":
    unittest.main(verbosity=2)

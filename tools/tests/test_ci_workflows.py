"""Testes (unittest) de higiene dos workflows do GitHub Actions.

Fixa os dois invariantes que a igualizacao de `permissions:` e `timeout-minutes`
estabeleceu, e o ponto em que ela quase quebrou o gate mais pesado do repositorio:

  1. Todo job declara `timeout-minutes`: sem teto, um job pendurado consome as
     6h do default do GitHub.
  2. Todo workflow declara `permissions:` no topo: o minimo de escopo deixa de
     depender do default do repositorio.
  3. O teto do job de render nao pode ficar abaixo da duracao medida do proprio
     job. Em `577f63ab`, sem teto, `windows-latest · render real` levou ~70 min e
     passou; o teto de 45 min introduzido em `3002bca` cancelou o mesmo job em
     `ebc07da` ("The job has exceeded the maximum execution time of 45m0s"). Um
     teto menor que a duracao real nao e' seguranca, e' um vermelho programado.

A fabrica nao tem PyYAML como dependencia, entao o parsing e' textual: so' precisa
enxergar as chaves que vivem no nivel de job (indentacao 2 = job, 4 = chave do
job). Comentarios e linhas vazias sao ignorados.
"""

from __future__ import annotations

import os
import re
import unittest

REPO_ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
WORKFLOWS_DIR = os.path.join(REPO_ROOT, ".github", "workflows")

# Piso por job, derivado da duracao medida na API do GitHub (check runs dos
# heads 577f63ab e ebc07da). Um job so' precisa de teto maior do que o tempo que
# ele realmente leva; o piso da assercao deixa margem para a variacao de runner.
JOB_TIMEOUT_FLOORS = {
    "local-render-validation.yml": {"render-real": 90},
}


def _workflow_names():
    return sorted(
        name
        for name in os.listdir(WORKFLOWS_DIR)
        if name.endswith((".yml", ".yaml"))
    )


def _read_lines(name):
    with open(os.path.join(WORKFLOWS_DIR, name), "r", encoding="utf-8") as handle:
        return handle.read().splitlines()


def _job_timeouts(lines):
    """Mapa ``{job_id: timeout_minutes or None}`` das chaves de nivel de job."""
    jobs = {}
    in_jobs = False
    current = None
    for raw in lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        key = raw.strip()
        if indent == 0:
            in_jobs = key == "jobs:"
            current = None
            continue
        if not in_jobs:
            continue
        if indent == 2 and key.endswith(":"):
            current = key[:-1].strip()
            jobs.setdefault(current, None)
            continue
        if indent == 4 and current and key.startswith("timeout-minutes:"):
            jobs[current] = int(key.split(":", 1)[1].strip())
    return jobs


class CiWorkflowsTest(unittest.TestCase):
    def test_01_todo_job_declara_timeout(self) -> None:
        self.assertTrue(_workflow_names(), "nenhum workflow encontrado")
        faltando = []
        for name in _workflow_names():
            for job_id, timeout in _job_timeouts(_read_lines(name)).items():
                if timeout is None:
                    faltando.append(f"{name}:{job_id}")
        self.assertEqual(faltando, [], f"jobs sem timeout-minutes: {faltando}")

    def test_02_todo_workflow_declara_permissions(self) -> None:
        sem_permissions = [
            name
            for name in _workflow_names()
            if not any(
                line.startswith("permissions:") for line in _read_lines(name)
            )
        ]
        self.assertEqual(
            sem_permissions, [], f"workflows sem permissions: no topo: {sem_permissions}"
        )

    def test_03_teto_do_render_cobre_a_duracao_medida(self) -> None:
        for name, floors in JOB_TIMEOUT_FLOORS.items():
            jobs = _job_timeouts(_read_lines(name))
            for job_id, floor in floors.items():
                self.assertIn(job_id, jobs, f"{name} nao tem o job {job_id}")
                timeout = jobs[job_id]
                self.assertIsNotNone(timeout, f"{name}:{job_id} sem timeout")
                self.assertGreaterEqual(
                    timeout,
                    floor,
                    f"{name}:{job_id} tem teto de {timeout} min, abaixo do piso "
                    f"{floor} min medido no proprio job",
                )

    def test_04_teto_declarado_e_inteiro_positivo(self) -> None:
        padrao = re.compile(r"^\s{4}timeout-minutes:\s*(\S+)\s*$")
        for name in _workflow_names():
            for line in _read_lines(name):
                match = padrao.match(line)
                if not match:
                    continue
                self.assertTrue(
                    match.group(1).isdigit(),
                    f"{name}: timeout-minutes nao e' inteiro: {line!r}",
                )
                self.assertGreater(int(match.group(1)), 0, name)


if __name__ == "__main__":
    unittest.main()

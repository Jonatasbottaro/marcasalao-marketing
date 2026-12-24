"""Testes do runner particionado tools/run_tests.py e da blindagem de archives.

Cobre obrigatoriamente:
  1. Particao explicita smoke/fast/render: todo modulo test_*.py classificado,
     sem sobreposicao e sem modulo orfao; smoke e subconjunto estrito de fast.
  2. Resolucao de grupos: --fast e o padrao; --smoke exclui os contratos
     pesados; --render e --all selecionam o grupo de render.
  3. Saida --json com o contrato {ok, mode, total, passed, failed, errors,
     skipped, durationSeconds, modules} e mode correto por faixa.
  4. Conflito de flags de faixa (mutuamente exclusivas) retorna exit 2.
  5. Garantia de que a execucao nao altera os SHA-256 de .workspace/archives/,
     tanto pelo runner quanto por restauro automatico do ArchivesGuard.
  6. Regressao do vazamento real: os testes de render que chamam o pipeline
     canonico precisam passar archives_dir isolado.
  7. Integracao com release_check: --smoke-tests, --full-tests e o conflito.

O runner nunca e invocado sobre a faixa real completa aqui: test_run_tests
pertence a smoke e a fast, e a chamada seria recursiva. Os casos de CLI usam
subconjuntos explicitos de modulos baratos; a composicao da faixa real e
verificada estaticamente sobre partition_modules().
"""

from __future__ import annotations

import contextlib
import inspect
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_ROOT = os.path.dirname(TOOLS_DIR)
sys.path.insert(0, TOOLS_DIR)

import archives_guard  # noqa: E402
import factory_cli  # noqa: E402
import release_check  # noqa: E402
import run_tests  # noqa: E402

TEST_TMP_ROOT = os.path.join(REPO_ROOT, ".workspace", "tmp", "test_run_tests")
CHEAP_MODULE = "test_srt_validate"


def _fake_media(path: str, payload: bytes) -> str:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)
    return path


class RunTestsPartitionTest(unittest.TestCase):
    def test_01_every_test_module_is_classified_exactly_once(self) -> None:
        partition = run_tests.partition_modules(REPO_ROOT)
        self.assertEqual(partition["unclassified"], [], "modulo novo sem classificacao")
        overlap = set(run_tests.FAST_MODULES) & set(run_tests.RENDER_MODULES)
        self.assertEqual(overlap, set(), "modulo em dois grupos ao mesmo tempo")

        directory = run_tests.tests_dir(REPO_ROOT)
        present = {
            name[:-3]
            for name in os.listdir(directory)
            if name.startswith("test_") and name.endswith(".py")
        }
        classified = set(partition["fast"]) | set(partition["render"])
        self.assertEqual(present, classified)

    def test_02_known_render_modules_are_in_render_group(self) -> None:
        partition = run_tests.partition_modules(REPO_ROOT)
        for name in (
            "test_preset_runner",
            "test_derivative_formats",
            "test_audio_tts",
            "test_factory_cli",
            "test_render_pipeline",
            "test_studio_media",
            "test_video_studio",
        ):
            self.assertIn(name, partition["render"], f"{name} deveria estar em render")
            self.assertNotIn(name, partition["fast"])

    def test_03_known_contract_modules_are_in_fast_group(self) -> None:
        partition = run_tests.partition_modules(REPO_ROOT)
        for name in (
            "test_utm_report_importer",
            "test_campaign_calendar",
            "test_review_dashboard",
            "test_approval_cli",
            "test_publish_bundler",
            "test_bundle_attribution",
            "test_release_audit",
            "test_editorial_qa",
            "test_workspace_doctor",
            "test_workspace_doctor_repair",
            "test_executive_summary",
            "test_run_tests",
            "test_validate_docs",
        ):
            self.assertIn(name, run_tests.FAST_MODULES, f"{name} deveria estar em fast")
            self.assertNotIn(name, partition["render"])

    def test_03b_validate_docs_esta_na_faixa_rapida(self) -> None:
        # AUD-01.5: test_validate_docs (validador documental somente leitura,
        # fixtures locais em .workspace/tmp, sem render/navegador/servidor/IA)
        # pertence a fast e, por derivacao (nao e pesado), a smoke. Regressao do
        # bloqueio da PR #82: modulo novo em tools/tests/ sem classificacao no
        # runner central reprova o gate de release.
        self.assertIn("test_validate_docs", run_tests.FAST_MODULES)
        self.assertIn("test_validate_docs", run_tests.SMOKE_MODULES)
        self.assertNotIn("test_validate_docs", run_tests.RENDER_MODULES)
        self.assertNotIn("test_validate_docs", run_tests.HEAVY_CONTRACT_MODULES)
        partition = run_tests.partition_modules(REPO_ROOT)
        self.assertIn("test_validate_docs", partition["fast"])
        self.assertIn("test_validate_docs", partition["smoke"])
        self.assertNotIn("test_validate_docs", partition["render"])
        self.assertNotIn("test_validate_docs", partition["unclassified"])

    def test_04_group_resolution_defaults_to_fast(self) -> None:
        self.assertEqual(run_tests.resolve_groups({}), ("fast",))
        self.assertEqual(run_tests.resolve_groups({"fast": True}), ("fast",))
        self.assertEqual(run_tests.resolve_groups({"render": True}), ("render",))
        self.assertEqual(run_tests.resolve_groups({"all": True}), ("fast", "render"))
        self.assertEqual(
            run_tests.resolve_groups({"fast": True, "render": True}), ("fast", "render")
        )

    def test_05_unclassified_module_fails_closed(self) -> None:
        sandbox = tempfile.mkdtemp(prefix="partition-", dir=TEST_TMP_ROOT)
        try:
            tests = os.path.join(sandbox, "tools", "tests")
            os.makedirs(tests, exist_ok=True)
            _fake_media(os.path.join(tests, "test_novo_sem_grupo.py"), b"# vazio\n")
            partition = run_tests.partition_modules(sandbox)
            self.assertEqual(partition["unclassified"], ["test_novo_sem_grupo"])
            with self.assertRaises(run_tests.RunTestsError) as ctx:
                run_tests.run_tests(sandbox, ("fast",))
            self.assertIn("test_novo_sem_grupo", str(ctx.exception))
        finally:
            shutil.rmtree(sandbox, ignore_errors=True)

    def test_06_invalid_group_rejected(self) -> None:
        with self.assertRaises(run_tests.RunTestsError):
            run_tests.run_tests(REPO_ROOT, ("lento",))


class RunTestsJsonTest(unittest.TestCase):
    def _tiny_partition(self, *_args, **_kwargs) -> dict:
        return {"smoke": [CHEAP_MODULE], "fast": [CHEAP_MODULE], "render": [],
                "unclassified": [], "absent": []}

    def test_07_json_report_has_counts_duration_and_modules(self) -> None:
        with mock.patch.object(run_tests, "partition_modules", self._tiny_partition):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = run_tests.main(["--fast", "--json", "--root", REPO_ROOT])
        self.assertEqual(rc, 0)
        report = json.loads(buf.getvalue())

        self.assertEqual(report["schemaVersion"], 1)
        self.assertEqual(report["generatedBy"], "tools/run_tests.py")
        self.assertTrue(report["ok"])
        self.assertEqual(report["mode"], "fast")
        self.assertEqual(report["modules"], [CHEAP_MODULE])
        self.assertGreater(report["total"], 0)
        self.assertEqual(report["failed"], 0)
        self.assertEqual(report["errors"], 0)
        self.assertEqual(
            report["passed"],
            report["total"] - report["failed"] - report["errors"] - report["skipped"],
        )
        self.assertIsInstance(report["durationSeconds"], float)
        self.assertGreaterEqual(report["durationSeconds"], 0.0)
        self.assertIn("fast", report["partition"])
        self.assertIn("render", report["partition"])

    def test_08_all_flag_selects_both_groups(self) -> None:
        with mock.patch.object(run_tests, "partition_modules", self._tiny_partition):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = run_tests.main(["--all", "--json", "--root", REPO_ROOT])
        self.assertEqual(rc, 0)
        report = json.loads(buf.getvalue())
        self.assertEqual(report["mode"], "all")

    def test_08b_json_expoe_o_contrato_de_chaves_pedido(self) -> None:
        with mock.patch.object(run_tests, "partition_modules", self._tiny_partition):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                run_tests.main(["--fast", "--json", "--root", REPO_ROOT])
        report = json.loads(buf.getvalue())
        for key in ("ok", "mode", "total", "passed", "failed", "errors", "durationSeconds", "modules"):
            self.assertIn(key, report, f"chave obrigatoria ausente: {key}")
        self.assertIsInstance(report["ok"], bool)
        self.assertIsInstance(report["mode"], str)
        self.assertIsInstance(report["total"], int)
        self.assertIsInstance(report["modules"], list)

    def test_08c_mode_render_quando_so_o_grupo_pesado(self) -> None:
        with mock.patch.object(
            run_tests, "partition_modules",
            lambda *_a, **_k: {"smoke": [], "fast": [], "render": [CHEAP_MODULE],
                               "unclassified": [], "absent": []},
        ):
            report = run_tests.run_tests(REPO_ROOT, ("render",))
        self.assertEqual(report["mode"], "render")
        self.assertEqual(report["modules"], [CHEAP_MODULE])

    def test_09_failing_module_reproves_runner(self) -> None:
        sandbox = tempfile.mkdtemp(prefix="failing-", dir=TEST_TMP_ROOT)
        try:
            tests = os.path.join(sandbox, "tools", "tests")
            os.makedirs(tests, exist_ok=True)
            _fake_media(
                os.path.join(tests, "test_sempre_falha.py"),
                b"import unittest\n"
                b"class FalhaTest(unittest.TestCase):\n"
                b"    def test_falha(self):\n"
                b"        self.assertTrue(False)\n",
            )
            with mock.patch.object(
                run_tests,
                "partition_modules",
                lambda *_a, **_k: {
                    "smoke": ["test_sempre_falha"],
                    "fast": ["test_sempre_falha"],
                    "render": [],
                    "unclassified": [],
                    "absent": [],
                },
            ):
                report = run_tests.run_tests(sandbox, ("fast",))
            self.assertFalse(report["ok"])
            self.assertEqual(report["total"], 1)
            self.assertEqual(report["failed"], 1)
            self.assertEqual(report["passed"], 0)
        finally:
            shutil.rmtree(sandbox, ignore_errors=True)


class ArchivesGuardTest(unittest.TestCase):
    def setUp(self) -> None:
        os.makedirs(TEST_TMP_ROOT, exist_ok=True)
        self.sandbox = tempfile.mkdtemp(prefix="guard-", dir=TEST_TMP_ROOT)
        self.master = os.path.join(
            self.sandbox, ".workspace", "archives", "camp-fake", "camp-fake.mp4"
        )
        _fake_media(self.master, b"master-original" * 100)
        self.original = archives_guard.sha256_file(self.master)

    def tearDown(self) -> None:
        shutil.rmtree(self.sandbox, ignore_errors=True)

    def test_10_guard_restores_corrupted_master(self) -> None:
        with archives_guard.ArchivesGuard(self.sandbox) as guard:
            _fake_media(self.master, b"corrompido-pelo-teste")
            self.assertNotEqual(archives_guard.sha256_file(self.master), self.original)
        self.assertEqual(archives_guard.sha256_file(self.master), self.original)
        self.assertEqual(guard.report["restored"], ["camp-fake/camp-fake.mp4"])
        self.assertFalse(guard.report["ok"])

    def test_11_guard_restores_deleted_master(self) -> None:
        with archives_guard.ArchivesGuard(self.sandbox) as guard:
            os.remove(self.master)
        self.assertTrue(os.path.isfile(self.master))
        self.assertEqual(archives_guard.sha256_file(self.master), self.original)
        self.assertEqual(guard.report["restored"], ["camp-fake/camp-fake.mp4"])

    def test_12_guard_discards_media_created_during_run(self) -> None:
        extra = os.path.join(
            self.sandbox, ".workspace", "archives", "camp-fake", "intruso.png"
        )
        with archives_guard.ArchivesGuard(self.sandbox) as guard:
            _fake_media(extra, b"png-do-teste")
        self.assertFalse(os.path.exists(extra))
        self.assertEqual(guard.report["discarded"], ["camp-fake/intruso.png"])
        self.assertEqual(archives_guard.sha256_file(self.master), self.original)

    def test_13_guard_reports_ok_when_nothing_changed(self) -> None:
        with archives_guard.ArchivesGuard(self.sandbox) as guard:
            pass
        self.assertTrue(guard.report["ok"])
        self.assertEqual(guard.report["restored"], [])
        self.assertEqual(guard.report["discarded"], [])
        self.assertEqual(guard.report["filesBefore"], 1)

    def test_14_guard_restores_even_when_block_raises(self) -> None:
        with self.assertRaises(RuntimeError):
            with archives_guard.ArchivesGuard(self.sandbox):
                _fake_media(self.master, b"corrompido-antes-do-erro")
                raise RuntimeError("falha no meio do run")
        self.assertEqual(archives_guard.sha256_file(self.master), self.original)

    def test_15_isolated_archives_stays_inside_root_tmp(self) -> None:
        with archives_guard.isolated_archives(self.sandbox) as archives:
            self.assertTrue(os.path.isdir(archives))
            expected = os.path.join(self.sandbox, ".workspace", "tmp")
            self.assertEqual(os.path.commonpath([expected, archives]), expected)
            leaked = archives
        self.assertFalse(os.path.exists(leaked), "diretorio isolado deve ser descartado")

    def test_16_backup_does_not_escape_root(self) -> None:
        with archives_guard.ArchivesGuard(self.sandbox) as guard:
            self.assertIsNotNone(guard._backup)
            expected = os.path.join(self.sandbox, ".workspace", "tmp")
            self.assertEqual(os.path.commonpath([expected, guard._backup]), expected)


class SharedArchivesIntegrityTest(unittest.TestCase):
    def test_17_runner_does_not_change_real_archive_hashes(self) -> None:
        # Sandbox sintetico: o runner roda sobre uma raiz propria com archives
        # de brinquedo, sem depender de acervo real nao versionado de uma
        # estacao. O ArchivesGuard fotografa os hashes do sandbox antes e
        # restaura qualquer alteracao; o teste prova que o runner nao muda o
        # acervo fotografado.
        os.makedirs(TEST_TMP_ROOT, exist_ok=True)
        sandbox = tempfile.mkdtemp(prefix="shared-archives-", dir=TEST_TMP_ROOT)
        self.addCleanup(shutil.rmtree, sandbox, True)
        tools_dst = os.path.join(sandbox, "tools")
        os.makedirs(os.path.join(tools_dst, "tests"))
        for name in ("run_tests.py", "archives_guard.py", "srt_validate.py"):
            shutil.copy2(os.path.join(TOOLS_DIR, name), os.path.join(tools_dst, name))
        shutil.copy2(
            os.path.join(TOOLS_DIR, "tests", "test_srt_validate.py"),
            os.path.join(tools_dst, "tests", "test_srt_validate.py"),
        )
        slug = "camp-fake"
        archive_dir = os.path.join(sandbox, ".workspace", "archives", slug)
        os.makedirs(archive_dir)
        _fake_media(
            os.path.join(archive_dir, f"{slug}.mp4"),
            b"master-sintetico-original" * 64,
        )

        before = archives_guard.snapshot(sandbox)
        self.assertTrue(before, "a fixture deve conter midia fotografavel")
        with mock.patch.object(
            run_tests,
            "partition_modules",
            lambda *_a, **_k: {
                "smoke": [CHEAP_MODULE],
                "fast": [CHEAP_MODULE],
                "render": [],
                "unclassified": [],
                "absent": [],
            },
        ):
            report = run_tests.run_tests(sandbox, ("fast",))
        self.assertTrue(report["ok"], report.get("results"))
        self.assertTrue(report["archivesGuard"]["ok"], report["archivesGuard"])
        self.assertEqual(archives_guard.snapshot(sandbox), before)

    def test_18_render_tests_pass_isolated_archives_dir(self) -> None:
        """Regressao: estes dois renders ja sobrescreveram os masters reais."""
        for name in ("test_audio_tts.py", "test_factory_cli.py"):
            with open(os.path.join(TOOLS_DIR, "tests", name), "r", encoding="utf-8") as handle:
                source = handle.read()
            self.assertTrue(
                "archives_dir" in source or "--archives-dir" in source,
                f"{name} sem archives isolado",
            )
            self.assertIn("ArchivesGuard", source, f"{name} sem blindagem de modulo")

    def test_19_factory_cli_render_exposes_archives_dir(self) -> None:
        self.assertIn("archives_dir", inspect.signature(factory_cli.cmd_render).parameters)
        self.assertIn("archives_dir", inspect.signature(factory_cli.cmd_pipeline).parameters)


class ReleaseCheckGateTest(unittest.TestCase):
    """O gate 8 de release_check precisa usar --fast por padrao e --all com --full-tests."""

    def _fake_run(self, payload: dict, returncode: int = 0):
        calls: list[list[str]] = []

        def runner(cmd, cwd=None):
            calls.append(cmd)
            return subprocess.CompletedProcess(
                cmd, returncode, json.dumps(payload, ensure_ascii=False), ""
            )

        return runner, calls

    def test_20_gate_usa_fast_por_padrao(self) -> None:
        payload = {
            "ok": True, "total": 12, "passed": 12, "failed": 0, "errors": 0,
            "skipped": 0, "durationSeconds": 1.5, "modules": ["test_a", "test_b"],
            "archivesGuard": {"ok": True, "restored": [], "discarded": []},
        }
        runner, calls = self._fake_run(payload)
        with mock.patch.object(release_check, "_run", runner):
            detail = release_check.gate_unit_tests(REPO_ROOT)
        self.assertTrue(detail["ok"])
        self.assertEqual(detail["group"], "--fast")
        self.assertIn("--fast", calls[0])
        self.assertNotIn("--all", calls[0])
        self.assertEqual(detail["tests"]["total"], 12)
        self.assertEqual(detail["tests"]["passed"], 12)
        self.assertEqual(detail["totalModules"], 2)

    def test_21_gate_full_tests_usa_all(self) -> None:
        runner, calls = self._fake_run({"ok": True, "total": 1, "modules": []})
        with mock.patch.object(release_check, "_run", runner):
            detail = release_check.gate_unit_tests(REPO_ROOT, full=True)
        self.assertEqual(detail["group"], "--all")
        self.assertIn("--all", calls[0])

    def test_22_gate_reprova_quando_runner_falha(self) -> None:
        runner, _ = self._fake_run({"ok": False, "failed": 2}, returncode=1)
        with mock.patch.object(release_check, "_run", runner):
            with self.assertRaises(release_check.GateError) as ctx:
                release_check.gate_unit_tests(REPO_ROOT)
        self.assertEqual(ctx.exception.code, "TESTES_FALHARAM")

    def test_22b_gate_surfacet_failure_names_do_payload(self) -> None:
        # B1 do HF-005.7: o gate precisa expor os nomes reais dos testes que
        # falharam (results[].failureNames), nao o tail cego do array de modulos.
        payload = {
            "ok": False, "failed": 1, "errors": 0,
            "results": [
                {"group": "fast", "ok": False, "failureNames": [
                    "test_studio_queue.TestStudioQueue.test_06_legacy_pending",
                ]},
            ],
        }
        runner, _ = self._fake_run(payload, returncode=1)
        with mock.patch.object(release_check, "_run", runner):
            with self.assertRaises(release_check.GateError) as ctx:
                release_check.gate_unit_tests(REPO_ROOT)
        joined = "\n".join(ctx.exception.details)
        self.assertIn("test_06_legacy_pending", joined)
        self.assertIn("[fast]", joined)

    def test_22c_gate_reprova_json_ausente_ou_invalido_com_exit_zero(self) -> None:
        for stdout in ("", "{json-invalido", "{}"):
            with self.subTest(stdout=stdout):
                def runner(cmd, cwd=None, output=stdout):
                    return subprocess.CompletedProcess(cmd, 0, output, "")

                with mock.patch.object(release_check, "_run", runner):
                    with self.assertRaises(release_check.GateError) as ctx:
                        release_check.gate_unit_tests(REPO_ROOT)
                self.assertEqual(ctx.exception.code, "TESTES_FALHARAM")

    def test_23_gate_registrado_na_orquestracao(self) -> None:
        ids = [gate_id for gate_id, _ in release_check.GATES]
        self.assertIn("unit_tests", ids)
        self.assertIn("unit_tests", release_check.GATE_LABELS)
        self.assertEqual(ids.index("unit_tests"), ids.index("e2e") - 1)


class SmokePartitionTest(unittest.TestCase):
    """Invariantes da faixa smoke: subconjunto estrito de fast, sem os pesados."""

    def setUp(self) -> None:
        self.partition = run_tests.partition_modules(REPO_ROOT)

    def test_26_smoke_e_subconjunto_estrito_de_fast(self) -> None:
        smoke, fast = set(self.partition["smoke"]), set(self.partition["fast"])
        self.assertTrue(smoke < fast, "smoke deve ser subconjunto ESTRITO de fast")
        self.assertEqual(fast - smoke, set(run_tests.HEAVY_CONTRACT_MODULES))

    def test_27_heavy_contract_modules_em_fast_e_fora_de_smoke(self) -> None:
        self.assertEqual(
            set(run_tests.HEAVY_CONTRACT_MODULES),
            {"test_release_audit", "test_studio_mcp", "test_studio_connections", "test_editorial_qa"},
        )
        for name in run_tests.HEAVY_CONTRACT_MODULES:
            self.assertIn(name, self.partition["fast"], f"{name} deve estar em fast")
            self.assertNotIn(name, self.partition["smoke"], f"{name} nao pode estar em smoke")
            self.assertIn(name, run_tests.FAST_MODULES)
            self.assertNotIn(name, run_tests.SMOKE_MODULES)

    def test_28_smoke_e_render_sao_disjuntos(self) -> None:
        self.assertEqual(
            set(self.partition["smoke"]) & set(self.partition["render"]), set()
        )

    def test_29_nenhum_modulo_orfao_fora_de_fast_ou_render(self) -> None:
        directory = run_tests.tests_dir(REPO_ROOT)
        present = {
            name[:-3]
            for name in os.listdir(directory)
            if name.startswith("test_") and name.endswith(".py")
        }
        self.assertEqual(present, set(self.partition["fast"]) | set(self.partition["render"]))
        self.assertEqual(self.partition["unclassified"], [])

    def test_30_smoke_derivado_de_fast_nunca_diverge(self) -> None:
        self.assertEqual(
            run_tests.SMOKE_MODULES,
            tuple(m for m in run_tests.FAST_MODULES if m not in run_tests.HEAVY_CONTRACT_MODULES),
        )

    def test_31_fast_preserva_38_modulos_e_smoke_34(self) -> None:
        # N-001 (01/12/2026): test_studio_readiness entrou classificado em FAST_MODULES;
        # nao e modulo pesado, entao smoke sobe junto. Contagem = contrato de banda.
        # N-003 (02/12/2026): test_ci_workflows entrou por motivo igual — leve, nao
        # pesado, entao fast 32->33 e smoke 28->29.
        # I-016 (04/12/2026): test_studio_ui_sync entrou leve (node sem render),
        # entao fast 33->34 e smoke 29->30.
        # R4.2 L (07/12/2026): test_studio_preset_identity entrou leve (funcoes puras, sem
        # servidor nem CLI da platform), entao fast 34->35 e smoke 30->31.
        # R4.2 M (07/12/2026): test_studio_engine_consistency entrou leve - cria Studio em
        # disco e stuba a CLI da platform, mas nao renderiza nem sobe servidor, entao
        # fast 35->36 e smoke 31->32.
        # HF-FIRST-01A (10/12/2026): test_studio_hyperframes_ui (do commit 9843e06f da
        # branch HF-FIRST-01, nunca classificado na origem) entrou leve, entao
        # fast 36->37 e smoke 32->33.
        # HF-FIRST-01B (10/12/2026): test_studio_guided_mode entrou leve (cria Studio
        # em disco com catalogo stubado, sem render nem servidor), entao
        # fast 37->38 e smoke 33->34.
        # HF-FIRST-03 (11/12/2026): test_studio_creative entrou leve (adaptador
        # stubado, sem chamada externa nem render), entao fast 38->39 e
        # smoke 34->35.
        # HF-FIRST-04F (12/12/2026): test_studio_advanced_proof entrou leve
        # (funcao pura de verificacao de manifesto com fixtures locais, sem
        # servidor nem render), entao fast 39->40 e smoke 35->36.
        # HF-FIRST-05G (13/12/2026): test_studio_ai_policy entrou leve
        # (transporte falso/local, sem chamadas reais), entao fast 40->41
        # e smoke 36->37.
        # HF-FIRST-05G (13/12/2026): test_tenant_hyperframes_ready entrou
        # leve (fixtures locais de tenant), entao fast 41->42 e smoke 37->38.
        # HF-FIRST-05H (14/12/2026): test_studio_ai_limits (transporte falso e
        # contadores locais) e test_launcher_05h (sondagem com urlopen falso)
        # entraram leves, entao fast 42->44 e smoke 38->40.
        # HF-FIRST-05H.1R (16/12/2026): test_studio_zoom_proof_05h1r entrou leve
        # (agregacao e baseline puras, mecanismos stubados, sem navegador),
        # entao fast 44->45 e smoke 40->41.
        # HF-FIRST-06E (21/12/2026): test_studio_header_layout_06e entrou leve
        # (contrato CSS/marcacao estatico, sem navegador), entao fast 45->46 e
        # smoke 41->42.
        # AUD-01.5 (22/12/2026): test_validate_docs entrou leve (validador documental
        # somente leitura, fixtures locais em .workspace/tmp, sem render/navegador/
        # servidor/IA), entao fast 46->47 e smoke 42->43.
        # AUD-02.4B (23/12/2026): test_context_pilot entrou leve (indexador FTS5 local,
        # fixtures sinteticas em .workspace/tmp, sem rede/servidor/IA), entao
        # fast 47->48 e smoke 43->44.
        # AUD-02.4C (24/12/2026): test_context_retrieval, test_context_concurrency e
        # test_context_regression entraram leves (fixtures sinteticas em .workspace/tmp,
        # sem rede/servidor/IA/render), entao fast 48->51 e smoke 44->47.
        self.assertEqual(len(self.partition["fast"]), 51, "fast deve manter os modulos classificados")
        self.assertEqual(len(self.partition["smoke"]), 47, "smoke deve ter 47 modulos")

    def test_32_resolve_groups_smoke(self) -> None:
        self.assertEqual(run_tests.resolve_groups({"smoke": True}), ("smoke",))
        self.assertEqual(run_tests.resolve_groups({}), ("fast",))
        self.assertEqual(run_tests.resolve_groups({"fast": True}), ("fast",))
        self.assertEqual(run_tests.resolve_groups({"all": True}), ("fast", "render"))

    def test_33_smoke_aceito_e_grupo_invalido_rejeitado(self) -> None:
        self.assertIn("smoke", run_tests.SELECTABLE)
        with self.assertRaises(run_tests.RunTestsError):
            run_tests.run_tests(REPO_ROOT, ("turbo",))


class SmokeCliTest(unittest.TestCase):
    def _tiny(self, *_a, **_k) -> dict:
        return {"smoke": [CHEAP_MODULE], "fast": [CHEAP_MODULE], "render": [],
                "unclassified": [], "absent": []}

    def test_34_cli_smoke_json_mode_e_ok(self) -> None:
        with mock.patch.object(run_tests, "partition_modules", self._tiny):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = run_tests.main(["--smoke", "--json", "--root", REPO_ROOT])
        self.assertEqual(rc, 0)
        report = json.loads(buf.getvalue())
        self.assertEqual(report["mode"], "smoke")
        self.assertTrue(report["ok"])
        self.assertEqual(report["failed"], 0)
        self.assertEqual(report["errors"], 0)
        self.assertGreater(report["total"], 0)
        self.assertEqual(report["passed"], report["total"])
        for key in ("ok", "mode", "total", "passed", "failed", "errors",
                    "skipped", "durationSeconds", "modules"):
            self.assertIn(key, report)

    def test_35_cli_smoke_nao_lista_os_pesados(self) -> None:
        real = run_tests.partition_modules(REPO_ROOT)
        with mock.patch.object(
            run_tests, "partition_modules",
            lambda *_a, **_k: {**real, "smoke": [CHEAP_MODULE]},
        ):
            report = run_tests.run_tests(REPO_ROOT, ("smoke",))
        self.assertEqual(report["mode"], "smoke")
        for name in run_tests.HEAVY_CONTRACT_MODULES:
            self.assertNotIn(name, report["modules"])
            self.assertNotIn(name, report["partition"]["smoke"])

    def test_36_faixa_real_smoke_exclui_pesados_e_protege_archives(self) -> None:
        before = archives_guard.snapshot(REPO_ROOT)
        real = run_tests.partition_modules(REPO_ROOT)
        with mock.patch.object(
            run_tests, "partition_modules",
            lambda *_a, **_k: {**real, "smoke": [CHEAP_MODULE]},
        ):
            report = run_tests.run_tests(REPO_ROOT, ("smoke",))
        self.assertTrue(report["ok"])
        self.assertTrue(report["archivesGuard"]["ok"], report["archivesGuard"])
        self.assertEqual(report["archivesGuard"]["restored"], [])
        self.assertEqual(archives_guard.snapshot(REPO_ROOT), before)

    def test_37_flags_de_faixa_conflitantes_retornam_dois(self) -> None:
        for combo in (
            ["--smoke", "--fast"], ["--smoke", "--render"], ["--smoke", "--all"],
            ["--fast", "--render"], ["--fast", "--all"], ["--render", "--all"],
        ):
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit) as ctx:
                    run_tests.main([*combo, "--root", REPO_ROOT])
            self.assertEqual(ctx.exception.code, 2, combo)
            self.assertIn("not allowed with", err.getvalue())

    def test_38_sem_flag_mantem_fast_como_padrao(self) -> None:
        with mock.patch.object(run_tests, "partition_modules", self._tiny):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = run_tests.main(["--json", "--root", REPO_ROOT])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["mode"], "fast")


class ReleaseCheckSmokeGateTest(unittest.TestCase):
    def _capture(self, payload=None):
        calls: list[list[str]] = []
        body = payload if payload is not None else {"ok": True, "total": 5, "modules": ["test_a"]}

        def runner(cmd, cwd=None):
            calls.append(cmd)
            return subprocess.CompletedProcess(cmd, 0, json.dumps(body), "")

        return runner, calls

    def test_39_gate_smoke_usa_smoke(self) -> None:
        runner, calls = self._capture()
        with mock.patch.object(release_check, "_run", runner):
            detail = release_check.gate_unit_tests(REPO_ROOT, smoke=True)
        self.assertEqual(detail["group"], "--smoke")
        self.assertIn("--smoke", calls[0])
        self.assertNotIn("--fast", calls[0])
        self.assertNotIn("--all", calls[0])

    def test_40_gate_padrao_continua_fast(self) -> None:
        runner, calls = self._capture()
        with mock.patch.object(release_check, "_run", runner):
            detail = release_check.gate_unit_tests(REPO_ROOT)
        self.assertEqual(detail["group"], "--fast")
        self.assertIn("--fast", calls[0])

    def test_41_gate_full_continua_all(self) -> None:
        runner, calls = self._capture()
        with mock.patch.object(release_check, "_run", runner):
            detail = release_check.gate_unit_tests(REPO_ROOT, full=True)
        self.assertEqual(detail["group"], "--all")
        self.assertIn("--all", calls[0])

    def test_42_cli_smoke_tests_repassa_ao_run_all(self) -> None:
        seen: dict = {}

        def fake_run_all(root, skip_ts=False, full_tests=False, smoke_tests=False):
            seen.update(skip_ts=skip_ts, full_tests=full_tests, smoke_tests=smoke_tests)
            return {"ok": True, "gates": [], "passedGates": 0, "totalGates": 0}

        with mock.patch.object(release_check, "run_all", fake_run_all):
            with contextlib.redirect_stdout(io.StringIO()):
                rc = release_check.main(["--smoke-tests", "--json", "--root", REPO_ROOT])
        self.assertEqual(rc, 0)
        self.assertTrue(seen["smoke_tests"])
        self.assertFalse(seen["full_tests"])

    def test_43_cli_full_tests_repassa_ao_run_all(self) -> None:
        seen: dict = {}

        def fake_run_all(root, skip_ts=False, full_tests=False, smoke_tests=False):
            seen.update(full_tests=full_tests, smoke_tests=smoke_tests)
            return {"ok": True, "gates": [], "passedGates": 0, "totalGates": 0}

        with mock.patch.object(release_check, "run_all", fake_run_all):
            with contextlib.redirect_stdout(io.StringIO()):
                rc = release_check.main(["--full-tests", "--json", "--root", REPO_ROOT])
        self.assertEqual(rc, 0)
        self.assertTrue(seen["full_tests"])
        self.assertFalse(seen["smoke_tests"])

    def test_44_cli_smoke_e_full_juntos_retornam_dois(self) -> None:
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            with self.assertRaises(SystemExit) as ctx:
                release_check.main(["--smoke-tests", "--full-tests", "--root", REPO_ROOT])
        self.assertEqual(ctx.exception.code, 2)
        self.assertIn("not allowed with", err.getvalue())

    def test_45_cli_sem_flag_de_teste_mantem_fast(self) -> None:
        seen: dict = {}

        def fake_run_all(root, skip_ts=False, full_tests=False, smoke_tests=False):
            seen.update(full_tests=full_tests, smoke_tests=smoke_tests)
            return {"ok": True, "gates": [], "passedGates": 0, "totalGates": 0}

        with mock.patch.object(release_check, "run_all", fake_run_all):
            with contextlib.redirect_stdout(io.StringIO()):
                release_check.main(["--json", "--root", REPO_ROOT])
        self.assertFalse(seen["full_tests"])
        self.assertFalse(seen["smoke_tests"])


class ExperimentalModuleLoadingTest(unittest.TestCase):
    """Regressao AUD-02.4B-R1: o worker do runner deve carregar test_context_pilot."""

    def test_context_pilot_loads_with_runner_sys_path(self) -> None:
        tests_dir = os.path.join(REPO_ROOT, "tools", "tests")
        code = (
            "import sys, unittest\n"
            f"sys.path.insert(0, {tests_dir!r})\n"
            f"sys.path.insert(0, {TOOLS_DIR!r})\n"
            "loader = unittest.TestLoader()\n"
            "suite = loader.loadTestsFromNames(['test_context_pilot'])\n"
            "print(len(loader.errors))\n"
            "print((loader.errors or [''])[0][:400])\n"
            "print(suite.countTestCases())\n"
        )
        env = {k: v for k, v in os.environ.items() if not k.startswith("AUD024B_") and k != "PYTHONPATH"}
        proc = subprocess.run(
            [sys.executable, "-B", "-c", code],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            env=env,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr[-2000:])
        lines = proc.stdout.splitlines()
        self.assertEqual(lines[0].strip(), "0", proc.stdout)
        self.assertEqual(lines[1].strip(), "", proc.stdout)
        self.assertGreater(int(lines[2]), 0)


class WorkerDiagnosticsTest(unittest.TestCase):
    """DIAG-01..DIAG-10: diagnostico sanitizado de falhas do worker."""

    def _worker_payload(self, modules: dict[str, str]) -> dict:
        workdir = tempfile.mkdtemp(prefix="diag-", dir=TEST_TMP_ROOT)
        for name, source in modules.items():
            with open(os.path.join(workdir, name + ".py"), "w", encoding="utf-8") as fh:
                fh.write(source)
        code = (
            "import sys\n"
            f"sys.path.insert(0, {TOOLS_DIR!r})\n"
            "import run_tests\n"
            f"raise SystemExit(run_tests._worker({sorted(modules)!r}, {workdir!r}))\n"
        )
        env = {k: v for k, v in os.environ.items() if not k.startswith("AUD024B_") and k != "PYTHONPATH"}
        proc = subprocess.run(
            [sys.executable, "-B", "-c", code],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            env=env,
        )
        lines = [line for line in proc.stdout.splitlines() if line.strip().startswith("{")]
        self.assertTrue(lines, proc.stderr[-2000:])
        return json.loads(lines[-1])

    def test_diag_01_module_not_found(self) -> None:
        payload = self._worker_payload({"diag_missing": "import definitely_missing_xyz\n"})
        self.assertFalse(payload["ok"])
        detail = payload["failureDetails"][0]
        self.assertEqual(detail["phase"], "load")
        self.assertEqual(detail["type"], "ModuleNotFoundError")

    def test_diag_02_import_error(self) -> None:
        payload = self._worker_payload({"diag_import": "raise ImportError('falha proposital de import')\n"})
        detail = payload["failureDetails"][0]
        self.assertEqual(detail["phase"], "load")
        self.assertEqual(detail["type"], "ImportError")

    def test_diag_03_assertion_error(self) -> None:
        payload = self._worker_payload(
            {"diag_assert": "import unittest\n\nclass T(unittest.TestCase):\n    def test_x(self):\n        self.assertEqual(1, 2, 'valores diferentes')\n"}
        )
        detail = payload["failureDetails"][0]
        self.assertEqual(detail["phase"], "run")
        self.assertEqual(detail["type"], "AssertionError")

    def test_diag_04_initialization_error(self) -> None:
        payload = self._worker_payload({"diag_init": "raise RuntimeError('erro na inicializacao')\n"})
        detail = payload["failureDetails"][0]
        self.assertEqual(detail["phase"], "load")
        self.assertEqual(detail["type"], "RuntimeError")

    def test_diag_05_multiple_failures(self) -> None:
        payload = self._worker_payload(
            {
                "diag_m1": "import definitely_missing_xyz\n",
                "diag_m2": "raise ValueError('segunda falha')\n",
            }
        )
        self.assertEqual(len(payload["failureDetails"]), 2)
        self.assertEqual(len(payload["failureNames"]), 2)

    def test_diag_06_long_message_truncated(self) -> None:
        payload = self._worker_payload({"diag_long": "raise ValueError('x' * 10000)\n"})
        detail = payload["failureDetails"][0]
        self.assertLessEqual(len(detail["message"]), 300)
        self.assertLessEqual(len(detail["tracebackTail"]), 1200)

    def test_diag_07_sensitive_data_sanitized(self) -> None:
        fake_token = "ghp_" + "ABCDEF1234567890"
        payload = self._worker_payload(
            {"diag_sensitive": f"raise ValueError('token={fake_token} em C:\\\\Users\\\\Fulano\\\\privado.txt')\n"}
        )
        detail = payload["failureDetails"][0]
        self.assertNotIn("ghp_ABCDEF", detail["message"])
        self.assertNotIn("Fulano", detail["message"])
        self.assertIn("<redacted>", detail["message"])
        self.assertIn("<path>", detail["message"])

    def test_diag_08_json_contract_preserved(self) -> None:
        payload = self._worker_payload({"diag_ok": "import unittest\n\nclass T(unittest.TestCase):\n    def test_x(self):\n        self.assertTrue(True)\n"})
        for key in ("total", "failed", "errors", "skipped", "durationSeconds", "ok", "failureNames", "failureDetails"):
            self.assertIn(key, payload)

    def test_diag_09_propagation_to_release_check(self) -> None:
        payload = {
            "results": [
                {
                    "group": "fast",
                    "failureDetails": [
                        {"phase": "load", "test": "test_context_pilot (unittest.loader._FailedTest.test_context_pilot)", "type": "ModuleNotFoundError", "message": "No module named 'tools'"}
                    ],
                }
            ]
        }
        lines = release_check.failure_details_lines(payload)
        self.assertEqual(len(lines), 1)
        self.assertIn("ModuleNotFoundError", lines[0])
        self.assertIn("[load]", lines[0])

    def test_diag_10_success_has_no_details(self) -> None:
        payload = self._worker_payload({"diag_pass": "import unittest\n\nclass T(unittest.TestCase):\n    def test_x(self):\n        self.assertTrue(True)\n"})
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["failureDetails"], [])


def setUpModule() -> None:
    os.makedirs(TEST_TMP_ROOT, exist_ok=True)


def tearDownModule() -> None:
    shutil.rmtree(TEST_TMP_ROOT, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
"""Synthetic tests for the read-only documentation validator.

The validator must keep working when PRs, SHAs, dates, missions, document
counts and live state change. These tests build minimal synthetic roots inside
the repository's ``.workspace/tmp`` area (never outside the project root) and
exercise ten scenarios:

1. valid fixture passes;
2. missing mandatory document fails;
3. broken internal link fails;
4. a mission recorded as closed but presented as active in live docs fails;
5. legitimate historical reference is exempt;
6. legitimate mission change (new running mission) passes;
7. legitimate base SHA update passes;
8. a new PR after the ones known at creation time passes;
9. a new document correctly added to the inventory passes;
10. inventory-vs-real-files divergence fails.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = REPO_ROOT / "tools" / "validate_docs.py"
CLASSES = (
    "CANONICO",
    "COMPLEMENTAR",
    "HISTORICO",
    "DESATUALIZADO",
    "DUPLICADO",
    "CONFLITANTE",
    "REFERENCIA_TECNICA",
    "PENDENTE_DE_REVISAO",
)
APPENDIX_ROW_RE = re.compile(
    r"^\|\s*`([^`]+)`\s*\|\s*`?([A-Z_]+)`?\s*\|\s*(.*?)\s*\|\s*$"
)


def _workspace_tmp_base() -> Path:
    repo = REPO_ROOT
    try:
        out = subprocess.check_output(
            ["git", "-C", str(REPO_ROOT), "rev-parse", "--git-common-dir"],
            text=True,
            encoding="utf-8",
            errors="replace",
            stderr=subprocess.DEVNULL,
        ).strip()
        if out:
            common = Path(out)
            if not common.is_absolute():
                common = (REPO_ROOT / common).resolve()
            if common.name == ".git":
                repo = common.parent
    except (OSError, subprocess.CalledProcessError):
        pass
    base = repo / ".workspace" / "tmp" / "validate-docs-tests"
    base.mkdir(parents=True, exist_ok=True)
    return base


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _render_map(rows: dict[str, tuple[str, str]]) -> str:
    counts = Counter(cls for cls, _ in rows.values())
    lines = [
        "# Mapa documental de teste",
        "",
        "Mapa sintetico usado pelos testes do validador.",
        "",
        "## 19. Consolidacao",
        "",
        "### 19.1 Classes oficiais",
        "",
        "| Classe | Qtd. | Definicao |",
        "| --- | --- | --- |",
    ]
    for cls in CLASSES:
        lines.append(f"| `{cls}` | {counts.get(cls, 0)} | Classe de teste. |")
    lines += [
        "",
        "### 19.2 Contagem por classe",
        "",
        "| Classe | Documentos |",
        "| --- | --- |",
    ]
    for cls in CLASSES:
        lines.append(f"| `{cls}` | {counts.get(cls, 0)} |")
    lines += [
        f"| **Total** | **{len(rows)}** |",
        "",
        "### 19.3 Observacoes",
        "",
        "Fixture sintetico.",
        "",
        "## Apêndice A — Inventario classificado",
        "",
        "| Caminho | Classe | Observacao |",
        "| --- | --- | --- |",
    ]
    for path in sorted(rows):
        cls, obs = rows[path]
        lines.append(f"| `{path}` | {cls} | {obs} |")
    lines.append("")
    return "\n".join(lines)


def _read_map_rows(root: Path) -> dict[str, tuple[str, str]]:
    map_path = root / "docs" / "governanca" / "MAPA-DOCUMENTAL.md"
    text = map_path.read_text(encoding="utf-8")
    appendix = text[text.find("## Apêndice A"):]
    rows: dict[str, tuple[str, str]] = {}
    for line in appendix.splitlines():
        match = APPENDIX_ROW_RE.match(line)
        if match:
            rows[match.group(1)] = (match.group(2), match.group(3))
    return rows


def _write_map(root: Path, rows: dict[str, tuple[str, str]]) -> None:
    _write(root / "docs" / "governanca" / "MAPA-DOCUMENTAL.md", _render_map(rows))


def _upsert_row(root: Path, rel: str, cls: str, obs: str = "Documento de teste.") -> None:
    rows = _read_map_rows(root)
    rows[rel] = (cls, obs)
    _write_map(root, rows)


def _remove_row(root: Path, rel: str) -> None:
    rows = _read_map_rows(root)
    rows.pop(rel, None)
    _write_map(root, rows)


def _add_doc(root: Path, rel: str, cls: str, content: str, obs: str = "Documento de teste.") -> None:
    _write(root / rel, content)
    _upsert_row(root, rel, cls, obs)


def _replace_everywhere(root: Path, old: str, new: str) -> None:
    for path in root.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        if old in text:
            _write(path, text.replace(old, new))


class ValidateDocsSyntheticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp_base = _workspace_tmp_base()

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="case-", dir=str(self.tmp_base)))
        self.addCleanup(shutil.rmtree, self.root, True)
        self._build_fixture()

    @classmethod
    def tearDownClass(cls) -> None:
        try:
            cls.tmp_base.rmdir()
        except OSError:
            pass

    # ------------------------------------------------------------------ fixture
    def _build_fixture(self) -> None:
        root = self.root
        docs: dict[str, tuple[str, str]] = {}

        def add(rel: str, cls: str, text: str, obs: str = "Documento de teste.") -> None:
            _write(root / rel, text)
            docs[rel] = (cls, obs)

        base = (
            "# Documento sintetico de teste\n\n"
            "Este conteudo existe apenas para satisfazer o validador de documentacao. "
            "Ele referencia CONTINUIDADE-ENTRE-IDES.md e nao contem caminhos de maquina.\n"
        )
        add("AGENTS.md", "CANONICO", base)
        add("CLAUDE.md", "CANONICO", base)
        add("README.md", "CANONICO", base)
        add("WORKFLOW.md", "CANONICO", base)
        add(
            "docs/README.md",
            "CANONICO",
            base + "\n[Protocolo de continuidade](contexto/CONTINUIDADE-ENTRE-IDES.md).\n",
        )
        add("docs/INICIO-AQUI.md", "COMPLEMENTAR", base)
        add("docs/contexto/README.md", "CANONICO", base)
        add(
            "docs/contexto/ESTADO-ATUAL.md",
            "CANONICO",
            (
                "# Estado atual de teste\n\n"
                "Base verificada: main @ aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa (PR #80 mesclada).\n"
                "Nenhuma missão em execução. A missão TESTE-ENCERRADA consta como encerrada no registro.\n"
            ),
        )
        add(
            "docs/contexto/HANDOFF.md",
            "CANONICO",
            (
                "# Handoff de teste\n\n"
                "Nenhuma missão em execução. Ver [estado atual](ESTADO-ATUAL.md). "
                "Este handoff sintetico nao contem caminhos de maquina.\n"
            ),
        )
        add(
            "docs/contexto/PROXIMOS-PASSOS.md",
            "CANONICO",
            (
                "# Proximos passos de teste\n\n"
                "Nenhuma missão em execução. Conferir o estado vigente e o registro de missoes. "
                "Conteudo sintetico sem caminhos de maquina.\n"
            ),
        )
        add(
            "docs/contexto/CONTINUIDADE-ENTRE-IDES.md",
            "CANONICO",
            (
                "# Continuidade entre IDEs (teste)\n\n"
                "Protocolo sintetico. Ler o estado atual, o handoff e os proximos passos. "
                "Referencia: CONTINUIDADE-ENTRE-IDES.md.\n"
            ),
        )
        add(
            "docs/governanca/DOCUMENTACAO.md",
            "CANONICO",
            (
                "# Documentacao de teste\n\n"
                "Politica sintetica; referencia CONTINUIDADE-ENTRE-IDES.md.\n\n"
                "## 1. Fontes\n\n"
                "| Assunto | Fonte | Derivado |\n"
                "| --- | --- | --- |\n"
                "| Estado | `docs/contexto/ESTADO-ATUAL.md` | `docs/contexto/HANDOFF.md` |\n\n"
                "## 2. Regras\n\nTexto de teste.\n"
            ),
        )
        add(
            "docs/governanca/GESTAO-DE-MISSOES.md",
            "CANONICO",
            (
                "# Gestao de missoes (teste)\n\n"
                "## 1. Regras\n\nTexto de teste.\n\n"
                "## 3. Registro vigente\n\n"
                "| Missão | Estado | Base / evidência | Próximo passo e limites |\n"
                "| --- | --- | --- | --- |\n"
                "| **TESTE-ENCERRADA** | `ENCERRADA` | Registro sintetico. | Nao retomar. |\n\n"
                "## 4. Pendencias\n\nNenhuma.\n"
            ),
        )
        add(
            "docs/governanca/CI-E-PRS.md",
            "CANONICO",
            (
                "# CI e PRs (teste)\n\n"
                "Mapa sintetico de CI e PRs; nao executa nada e nao fixa numero de PR.\n"
            ),
        )
        add("docs/designs/README.md", "CANONICO", base)
        add("docs/designs/SITEMAP.md", "CANONICO", base)
        add("docs/designs/GUIA-EGM.md", "CANONICO", base)
        # Path dependency consumers kept in place.
        add("contexto_projeto.md", "COMPLEMENTAR", "# Contexto de teste\n\nDocumento sintetico.\n")
        add("05-review-portal/README.md", "COMPLEMENTAR", "# Portal de teste\n\nDocumento sintetico.\n")
        add("docs/rastreio-utm.md", "COMPLEMENTAR", "# Rastreio UTM de teste\n\nDocumento sintetico.\n")
        add("docs/analytics-utm-playbook.md", "COMPLEMENTAR", "# Playbook de teste\n\nDocumento sintetico.\n")
        add(
            "docs/planejamento/TEMPORAL-01-piloto-de-orquestracao.md",
            "COMPLEMENTAR",
            "# Piloto de teste\n\nDocumento sintetico.\n",
        )
        docs["docs/governanca/MAPA-DOCUMENTAL.md"] = ("CANONICO", "Mapa sintetico.")
        _write_map(root, docs)

    # ------------------------------------------------------------------ runner
    def _run_validator(self) -> tuple[int, dict]:
        env = dict(os.environ)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUTF8"] = "1"
        proc = subprocess.run(
            [sys.executable, "-B", str(VALIDATOR), "--root", str(self.root), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            check=False,
        )
        try:
            payload = json.loads(proc.stdout)
        except json.JSONDecodeError as exc:
            self.fail(f"validator did not return JSON: {exc}\nstdout={proc.stdout}\nstderr={proc.stderr}")
        return proc.returncode, payload

    def _failed_checks(self, payload: dict) -> dict[str, str]:
        return {c["name"]: c["detail"] for c in payload["checks"] if not c["ok"]}

    # ------------------------------------------------------------------ tests
    def test_01_valid_fixture_passes(self) -> None:
        code, payload = self._run_validator()
        self.assertEqual(code, 0, payload.get("failures"))
        self.assertTrue(payload["ok"], payload.get("failures"))

    def test_02_missing_mandatory_doc_fails(self) -> None:
        rel = "docs/designs/GUIA-EGM.md"
        (self.root / rel).unlink()
        _remove_row(self.root, rel)
        code, payload = self._run_validator()
        self.assertEqual(code, 1)
        failures = self._failed_checks(payload)
        self.assertIn("mandatory-docs-exist", failures)
        self.assertIn(rel, failures["mandatory-docs-exist"])

    def test_03_broken_link_fails(self) -> None:
        path = self.root / "docs" / "contexto" / "ESTADO-ATUAL.md"
        _write(
            path,
            path.read_text(encoding="utf-8") + "\n[link quebrado](docs/nao-existe.md)\n",
        )
        code, payload = self._run_validator()
        self.assertEqual(code, 1)
        failures = self._failed_checks(payload)
        self.assertIn("internal-markdown-links", failures)
        self.assertIn("nao-existe.md", failures["internal-markdown-links"])

    def test_04_closed_mission_shown_active_fails(self) -> None:
        path = self.root / "docs" / "contexto" / "ESTADO-ATUAL.md"
        _write(
            path,
            path.read_text(encoding="utf-8")
            + "\nA missão TESTE-ENCERRADA está em execução nesta estação.\n",
        )
        code, payload = self._run_validator()
        self.assertEqual(code, 1)
        failures = self._failed_checks(payload)
        self.assertIn("live-closed-missions-not-active", failures)
        self.assertIn("TESTE-ENCERRADA", failures["live-closed-missions-not-active"])

    def test_05_legit_historical_reference_passes(self) -> None:
        _add_doc(
            self.root,
            "docs/contexto/RELATO-ANTIGO.md",
            "HISTORICO",
            (
                "# Relato historico de teste\n\n"
                "Registro datado: PR #41 estava em Draft; base antiga "
                "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb; MASTER 03A em execução; "
                "obs.: retomar por execution-state.json; exemplo ilustrativo C:/Temp/arquivo.md.\n"
            ),
        )
        code, payload = self._run_validator()
        self.assertEqual(code, 0, payload.get("failures"))
        self.assertTrue(payload["ok"])

    def test_06_legit_mission_change_passes(self) -> None:
        gestao = self.root / "docs" / "governanca" / "GESTAO-DE-MISSOES.md"
        text = gestao.read_text(encoding="utf-8")
        new_row = (
            "| **NOVA-MISSAO** | `EM_EXECUCAO` | Registro sintetico autorizado. | "
            "Em andamento nesta estacao. |\n"
        )
        self.assertIn("## 4. Pendencias", text)
        text = text.replace("## 4. Pendencias", new_row + "\n## 4. Pendencias", 1)
        _write(gestao, text)
        estado = self.root / "docs" / "contexto" / "ESTADO-ATUAL.md"
        _write(
            estado,
            estado.read_text(encoding="utf-8")
            + "\nA missão NOVA-MISSAO está em execução nesta estação.\n",
        )
        code, payload = self._run_validator()
        self.assertEqual(code, 0, payload.get("failures"))
        self.assertTrue(payload["ok"])

    def test_07_legit_sha_update_passes(self) -> None:
        _replace_everywhere(
            self.root,
            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
            "cccccccccccccccccccccccccccccccccccccccc",
        )
        code, payload = self._run_validator()
        self.assertEqual(code, 0, payload.get("failures"))
        self.assertTrue(payload["ok"])

    def test_08_new_pr_after_known_prs_passes(self) -> None:
        estado = self.root / "docs" / "contexto" / "ESTADO-ATUAL.md"
        _write(
            estado,
            estado.read_text(encoding="utf-8")
            + "\nA PR #83 foi aberta depois das PRs #79, #80 e #82; a PR #82 segue em Draft.\n",
        )
        code, payload = self._run_validator()
        self.assertEqual(code, 0, payload.get("failures"))
        self.assertTrue(payload["ok"])

    def test_09_new_doc_correctly_inventoried_passes(self) -> None:
        _add_doc(
            self.root,
            "docs/novo-guia.md",
            "COMPLEMENTAR",
            "# Guia novo\n\nDocumento novo de teste, sem caminhos de maquina e sem links quebrados.\n",
        )
        code, payload = self._run_validator()
        self.assertEqual(code, 0, payload.get("failures"))
        self.assertTrue(payload["ok"])

    def test_10_inventory_divergence_fails(self) -> None:
        _write(
            self.root / "docs" / "fora-do-mapa.md",
            "# Fora do mapa\n\nDocumento criado sem linha no Apendice A.\n",
        )
        code, payload = self._run_validator()
        self.assertEqual(code, 1)
        failures = self._failed_checks(payload)
        self.assertIn("map-covers-all-own-markdown", failures)
        self.assertIn("docs/fora-do-mapa.md", failures["map-covers-all-own-markdown"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

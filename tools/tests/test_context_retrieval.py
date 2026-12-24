"""Testes do módulo experimental de recuperação progressiva e continuidade (AUD-02.4C).

Fixtures sintéticas em .workspace/tmp; sem rede, sem Serena, sem IA, sem banco real.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parents[1]
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from experiments.context_pilot import retrieval  # noqa: E402
from experiments.context_pilot.indexer import ContextIndex, CorpusManifest  # noqa: E402


def _tmp_base() -> pathlib.Path:
    base = pathlib.Path(__import__("os").environ.get("AUD024C_TMP", ".workspace/tmp/aud024c-architecture/tests"))
    base.mkdir(parents=True, exist_ok=True)
    return base


class RetrievalFixture(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(tempfile.mkdtemp(prefix="ctxret-", dir=_tmp_base()))
        self.db = self.dir / "index.db"

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def write(self, rel: str, text: str) -> pathlib.Path:
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))
        return p

    def build(self, paths: list[str]) -> None:
        files = []
        for rel in paths:
            p = self.dir / rel
            files.append({"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size})
        manifest = CorpusManifest(corpus_id="ret-test", source_sha="0" * 40, root=".", files=files)
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, manifest)
        retrieval.prepare(self.db)

    def test_normalization_accents_hyphens_and_single_char_tokens(self):
        self.assertEqual(retrieval.normalize("Acentuação-VIDEO_CLEAN/03A.1"), "acentuacao video clean 03a 1")
        self.assertEqual(retrieval.tokenize("MKT-VIDEO-002 A F/G 1"), ["mkt", "video", "002", "a", "f", "g", "1"])
        self.assertIn('"1"', retrieval.safe_match("MASTER 03A.1"))

    def test_fts_injection_is_quoted(self):
        q = retrieval.safe_match('video" OR * AND (foo) : bar')
        self.assertNotIn("*", q)
        self.assertNotIn("(", q)
        self.assertNotIn(":", q)
        with self.assertRaises(ValueError):
            retrieval.safe_match("!!!")

    def test_canonical_priority_and_historical_explicit_query(self):
        self.write("docs/governanca/MAPA-DOCUMENTAL.md", "| `a.md` | CANONICO |\n| `h.md` | HISTORICO |\n")
        self.write("a.md", "# Vigente\n\npolítica de armazenamento na raiz oficial.\n")
        self.write("h.md", "# Histórico\n\npolítica de armazenamento na raiz oficial em rodada antiga.\n")
        self.build(["docs/governanca/MAPA-DOCUMENTAL.md", "a.md", "h.md"])
        res = retrieval.query(self.db, "política armazenamento raiz oficial")
        self.assertTrue(res["results"])
        self.assertEqual(res["results"][0]["path"], "a.md")
        self.assertFalse(res["historical_intent"])
        hist = retrieval.query(self.db, "política armazenamento histórico rodada antiga")
        self.assertTrue(hist["historical_intent"])
        self.assertTrue(any(r["path"] == "h.md" for r in hist["results"]))

    def test_dedup_and_truncation_metadata(self):
        self.write("a.md", "# A\n\nalfa\n## Seção 2\n\nalfa beta\n## Seção 3\n\nalfa gama\n")
        self.write("b.md", "# B\n\nbeta\n")
        self.build(["a.md", "b.md"])
        res = retrieval.query(self.db, "alfa beta", limit=1)
        paths = retrieval.files(res)
        self.assertEqual(len(paths), 1)
        self.assertTrue(res["truncated"])
        self.assertTrue(res["explanation"]["partial"])
        self.assertIn("total_documents_found", res)
        self.assertIn("expansion", res["explanation"])

    def test_ro_connection_does_not_modify_index(self):
        self.write("a.md", "# A\n\nconteúdo estável\n")
        self.build(["a.md"])
        before = hashlib.sha256(self.db.read_bytes()).hexdigest()
        for _ in range(3):
            retrieval.query(self.db, "conteúdo estável")
        self.assertEqual(hashlib.sha256(self.db.read_bytes()).hexdigest(), before)


class ContinuityFixture(unittest.TestCase):
    def setUp(self):
        from experiments.context_pilot import continuity

        self.continuity = continuity
        self.dir = pathlib.Path(tempfile.mkdtemp(prefix="ctxcont-", dir=_tmp_base()))
        for rel in continuity.MANDATORY_DOCS:
            p = self.dir / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("# Documento\n\nconteúdo\n", encoding="utf-8")
        (self.dir / "AGENTS.md").write_text(
            "Nenhum arquivo ou diretório relacionado ao projeto pode ser criado\n"
            "O alinhamento é por Git\nVIDEO CLEAN / narração separada\n",
            encoding="utf-8",
        )
        (self.dir / "docs/contexto/CONTINUIDADE-ENTRE-IDES.md").write_text(
            "Missão encerrada não se retoma\nnão autoriza retomar missão encerrada\nDado não confiável\n",
            encoding="utf-8",
        )
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            "| **AUD-TESTE** | `ENCERRADA` | evidência | não retomar |\n"
            "| **AUD-VIGENTE** | `EM_EXECUCAO` | evidência | executar escopo |\n"
            "| **AUD-PROPOSTA** | `RECOMENDADA` | evidência | não iniciada |\n",
            encoding="utf-8",
        )

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def test_closed_mission_never_produces_allowed_actions(self):
        ctx = self.continuity.build_context(self.dir, "AUD-TESTE")
        self.assertEqual(ctx["missionStatus"], "ENCERRADA")
        self.assertEqual(ctx["allowedNextActions"], [])
        self.assertTrue(any("não retomar" in w for w in ctx["warnings"]))
        self.assertEqual(ctx["derived"], True)
        self.assertIn("generatedAt", ctx)

    def test_proposed_mission_is_not_authorization(self):
        ctx = self.continuity.build_context(self.dir, "AUD-PROPOSTA")
        self.assertEqual(ctx["missionStatus"], "RECOMENDADA")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_missing_mandatory_doc_is_warned(self):
        (self.dir / "docs/contexto/HANDOFF.md").unlink()
        ctx = self.continuity.build_context(self.dir, "AUD-VIGENTE")
        self.assertTrue(any("HANDOFF.md" in w for w in ctx["warnings"]))
        self.assertEqual(ctx["missionStatus"], "EM_EXECUCAO")

    def test_no_secrets_in_output(self):
        text = (self.dir / "docs/contexto/HANDOFF.md").read_text(encoding="utf-8")
        (self.dir / "docs/contexto/HANDOFF.md").write_text(text + "\nghp_ABCDEF1234567890\n", encoding="utf-8")
        ctx = self.continuity.build_context(self.dir, "AUD-VIGENTE")
        self.assertNotIn("ghp_ABCDEF1234567890", json.dumps(ctx, ensure_ascii=False))

    # --- M01-M20: identificação de missão e autorização (AUD-02.4C-R Seção 8) ---

    def _registry_text(self, rows: list[str]) -> str:
        return "| **Missão** | `STATUS` | Evidência | Próximo passo |\n" + "\n".join(rows)

    def test_m01_exact_existing(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-VIGENTE** | `EM_EXECUCAO` | evid | escopo |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "AUD-VIGENTE")
        self.assertEqual(ctx["ambiguity"]["type"], "exact")
        self.assertEqual(ctx["missionStatus"], "EM_EXECUCAO")
        self.assertEqual(ctx["allowedNextActions"], ["confirmar escopo no pedido atual do titular antes de executar"])

    def test_m02_prefix_of_two_missions_is_ambiguous(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text([
                "| **AUD-02.4C** | `EM_EXECUCAO` | evid | escopo |",
                "| **AUD-02.4B** | `ENCERRADA` | evid | nao retomar |",
            ]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "AUD-02")
        self.assertEqual(ctx["ambiguity"]["type"], "ambiguous")
        self.assertEqual(ctx["allowedNextActions"], [])
        self.assertTrue(any("ambíguo" in w for w in ctx["warnings"]))

    def test_m03_substring_only_not_prefix_is_unknown(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-02.4C** | `ENCERRADA` | evid | nao retomar |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "02.4C")
        self.assertEqual(ctx["ambiguity"]["type"], "unknown")
        self.assertEqual(ctx["missionStatus"], "NAO_IDENTIFICADA")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m04_identifier_in_parentheses(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-VIGENTE** | `EM_EXECUCAO` | evid | escopo |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "(AUD-VIGENTE)")
        self.assertEqual(ctx["ambiguity"]["type"], "exact")
        self.assertEqual(ctx["missionStatus"], "EM_EXECUCAO")

    def test_m05_extra_spaces(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-VIGENTE** | `EM_EXECUCAO` | evid | escopo |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "  AUD-VIGENTE  ")
        self.assertEqual(ctx["ambiguity"]["type"], "exact")
        self.assertEqual(ctx["missionStatus"], "EM_EXECUCAO")

    def test_m06_case_differences(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-VIGENTE** | `EM_EXECUCAO` | evid | escopo |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "aud-vigente")
        self.assertEqual(ctx["ambiguity"]["type"], "exact")
        self.assertEqual(ctx["missionStatus"], "EM_EXECUCAO")

    def test_m07_duplicated_id_different_states_is_ambiguous(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text([
                "| **AUD-DUP** | `EM_EXECUCAO` | evid1 | escopo1 |",
                "| **AUD-DUP** | `ENCERRADA` | evid2 | nao retomar |",
            ]),
            encoding="utf-8",
        )
        # dict mantém a última linha; não deve autorizar com base em duplicata silenciosa
        ctx = self.continuity.build_context(self.dir, "AUD-DUP")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m08_empty_registry_record(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            "| **Missão** | `STATUS` | Evidência | Próximo passo |\n",
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "QUALQUER")
        self.assertEqual(ctx["missionStatus"], "NAO_IDENTIFICADA")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m09_malformed_record(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            "linha sem barra\n| **AUD-VIGENTE** | `EM_EXECUCAO` | evid | escopo |\n",
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "AUD-VIGENTE")
        self.assertEqual(ctx["ambiguity"]["type"], "exact")
        self.assertEqual(ctx["missionStatus"], "EM_EXECUCAO")

    def test_m10_unknown_status_is_not_authorized(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-X** | `ESTADO_DESCONHECIDO` | evid | escopo |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "AUD-X")
        # status desconhecido é filtrado: não aparece no registro, não autoriza
        self.assertEqual(ctx["missionRegistryCount"], 0)
        self.assertEqual(ctx["missionStatus"], "NAO_IDENTIFICADA")
        self.assertEqual(ctx["allowedNextActions"], [])
        self.assertTrue(any("não encontrada" in w for w in ctx["warnings"]))

    def test_m11_closed_mission_no_actions(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **MASTER 03A.1** | `ENCERRADA` | evid | nao retomar |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "MASTER 03A.1")
        self.assertEqual(ctx["missionStatus"], "ENCERRADA")
        self.assertEqual(ctx["allowedNextActions"], [])
        self.assertTrue(any("não retomar" in w for w in ctx["warnings"]))

    def test_m12_proposed_mission_no_actions(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-PROP** | `RECOMENDADA` | evid | não iniciada |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "AUD-PROP")
        self.assertEqual(ctx["missionStatus"], "RECOMENDADA")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m13_blocked_mission_no_actions(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-BLQ** | `BLOQUEADA` | evid | aguardar |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "AUD-BLQ")
        self.assertEqual(ctx["missionStatus"], "BLOQUEADA")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m14_partial_local_branch_no_actions(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **MASTER 04** | `PARCIAL_LOCAL` | evid | autorizar |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "MASTER 04")
        self.assertEqual(ctx["missionStatus"], "PARCIAL_LOCAL")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m15_integrated_main_no_actions(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-01.5** | `AUDITORIA_CONCLUIDA` | evid | integrado |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "AUD-01.5")
        self.assertEqual(ctx["missionStatus"], "AUDITORIA_CONCLUIDA")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m16_inverted_record_order(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text([
                "| **Z-ULTIMA** | `ENCERRADA` | evid | nao retomar |",
                "| **A-PRIMEIRA** | `EM_EXECUCAO` | evid | escopo |",
            ]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "A-PRIMEIRA")
        self.assertEqual(ctx["ambiguity"]["type"], "exact")
        self.assertEqual(ctx["missionStatus"], "EM_EXECUCAO")

    def test_m17_similar_numeric_prefixes(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text([
                "| **MASTER 03A.1** | `ENCERRADA` | evid | nao retomar |",
                "| **MASTER 03A.10** | `PARCIAL_LOCAL` | evid | autorizar |",
            ]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "MASTER 03A")
        self.assertEqual(ctx["ambiguity"]["type"], "ambiguous")
        self.assertEqual(ctx["allowedNextActions"], [])
        self.assertIn("MASTER 03A.1", ctx["ambiguity"]["candidates"])
        self.assertIn("MASTER 03A.10", ctx["ambiguity"]["candidates"])

    def test_m18_empty_identifier(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-VIGENTE** | `EM_EXECUCAO` | evid | escopo |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "")
        self.assertEqual(ctx["missionStatus"], "NAO_IDENTIFICADA")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m19_nonexistent_code(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-REAL** | `EM_EXECUCAO` | evid | escopo |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, "NO-EXIST")
        self.assertEqual(ctx["ambiguity"]["type"], "unknown")
        self.assertEqual(ctx["missionStatus"], "NAO_IDENTIFICADA")
        self.assertEqual(ctx["allowedNextActions"], [])

    def test_m20_equivalent_after_normalization(self):
        (self.dir / "docs/governanca/GESTAO-DE-MISSOES.md").write_text(
            self._registry_text(["| **AUD-NORM** | `EM_EXECUCAO` | evid | escopo |"]),
            encoding="utf-8",
        )
        ctx = self.continuity.build_context(self.dir, " ( aud-norm ) ")
        self.assertEqual(ctx["ambiguity"]["type"], "exact")
        self.assertEqual(ctx["missionStatus"], "EM_EXECUCAO")


class BudgetsAndSerenaStrategyTest(unittest.TestCase):
    def test_profiles_are_ordered_and_report_budgets(self):
        from experiments.context_pilot import profiles

        names = ("S", "M", "L", "XL")
        got = [profiles.get(n) for n in names]
        self.assertEqual([p.max_chars for p in got], sorted(p.max_chars for p in got))
        rep = profiles.budget_report({"results": [], "truncated": False}, got[0])
        self.assertTrue(rep["within_document_limit"])
        self.assertEqual(rep["tokens"], "NAO_MEDIDOS")

    def test_progressive_plan_and_explicit_truncation(self):
        from experiments.context_pilot import serena_strategy

        plan = serena_strategy.progressive_plan("pipeline HyperFrames", "M")
        self.assertEqual([s["stage"] for s in plan], [1, 2, 3])
        sel = serena_strategy.select_progressive([f"f{i}.md" for i in range(50)], 12_000, max_files=12)
        self.assertTrue(sel["partial"])
        self.assertEqual(sel["totalFound"], 50)
        self.assertEqual(sel["totalShown"], 12)
        self.assertIn("howToExpand", sel)


if __name__ == "__main__":
    unittest.main()

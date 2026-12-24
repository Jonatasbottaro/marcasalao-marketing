"""Cenários de regressão S21–S40 com fixtures sintéticas (AUD-02.4C).

Nenhum documento real é modificado; nenhum banco real é aberto para escrita.
"""

from __future__ import annotations

import hashlib
import os
import pathlib
import shutil
import sqlite3
import sys
import tempfile
import threading
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parents[1]
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from experiments.context_pilot import continuity, retrieval  # noqa: E402
from experiments.context_pilot.indexer import (  # noqa: E402
    ContextIndex,
    CorpusManifest,
    MAX_FILE_BYTES,
    _is_excluded,
)


def _tmp_base() -> pathlib.Path:
    base = pathlib.Path(os.environ.get("AUD024C_TMP", ".workspace/tmp/aud024c-architecture/tests"))
    base.mkdir(parents=True, exist_ok=True)
    return base


class RegressionFixture(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(tempfile.mkdtemp(prefix="ctxreg-", dir=_tmp_base()))
        self.db = self.dir / "index.db"

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def write(self, rel: str, text: str | bytes) -> pathlib.Path:
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(text, bytes):
            p.write_bytes(text)
        else:
            p.write_bytes(text.encode("utf-8"))
        return p

    def manifest(self, paths: list[str]) -> CorpusManifest:
        files = []
        for rel in paths:
            p = self.dir / rel
            files.append({"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size})
        return CorpusManifest(corpus_id="reg-test", source_sha="0" * 40, root=".", files=files)

    def build(self, paths: list[str]) -> dict:
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, self.manifest(paths))
        retrieval.prepare(self.db)
        return counts

    # S21–S24: isolamento e ciclo de vida
    def test_s21_two_worktrees_different_versions(self):
        self.write("a.md", "# A\n\nconteudo local\n")
        other = self.dir / "outra-worktree"
        other.mkdir()
        (other / "a.md").write_text("# A\n\nconteudo exclusivo de outra arvore\n", encoding="utf-8")
        self.build(["a.md"])
        self.assertEqual(retrieval.query(self.db, "exclusivo")["results"], [])

    def test_s22_index_from_previous_branch_is_flagged(self):
        self.write("a.md", "# A\n\nconteudo\n")
        self.build(["a.md"])
        st = continuity.index_status(self.db, "f" * 40)
        self.assertTrue(st["stale"])
        self.assertIn("reconstruir", st["warning"])
        ok = continuity.index_status(self.db, "0" * 40)
        self.assertFalse(ok["stale"])

    def test_s23_document_removed_after_index(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.write("b.md", "# B\n\nbeta\n")
        self.build(["a.md", "b.md"])
        (self.dir / "b.md").unlink()
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, self.manifest(["a.md"]))
        self.assertEqual(counts["removed"], 1)
        self.assertEqual(retrieval.query(self.db, "beta")["results"], [])

    def test_s24_document_renamed(self):
        self.write("a.md", "# A\n\ntexto unico renomeavel\n")
        self.build(["a.md"])
        (self.dir / "a.md").rename(self.dir / "b.md")
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, self.manifest(["b.md"]))
        self.assertEqual(counts["renamed"], 1)
        self.assertEqual(retrieval.query(self.db, "renomeavel")["results"][0]["path"], "b.md")

    # S25–S26: vigência versus histórico
    def test_s25_historical_decision_does_not_outrank_current_rule(self):
        self.write("docs/governanca/MAPA-DOCUMENTAL.md", "| `vigor.md` | CANONICO |\n| `antigo.md` | HISTORICO |\n")
        self.write("vigor.md", "# Regra vigente\n\nVIDEO CLEAN sem audio e sem legenda narrativa queimada.\n")
        self.write("antigo.md", "# Regra antiga\n\nVIDEO CLEAN com audio e legenda narrativa queimada.\n")
        self.build(["docs/governanca/MAPA-DOCUMENTAL.md", "vigor.md", "antigo.md"])
        res = retrieval.query(self.db, "VIDEO CLEAN audio legenda")
        self.assertTrue(res["results"])
        self.assertEqual(res["results"][0]["path"], "vigor.md")

    def test_s26_closed_mission_with_recent_description(self):
        for rel in continuity.MANDATORY_DOCS:
            self.write(rel, "# Documento\n\ntexto\n")
        self.write(
            "docs/governanca/GESTAO-DE-MISSOES.md",
            "| **MS-ENCERRADA-1** | `ENCERRADA` | registro vigente | nao retomar |\n",
        )
        self.write("docs/contexto/HANDOFF.md", "31/12/2026: relato recente da MS-ENCERRADA-1, sem nova autorizacao.\n")
        ctx = continuity.build_context(self.dir, "MS-ENCERRADA-1")
        self.assertEqual(ctx["missionStatus"], "ENCERRADA")
        self.assertEqual(ctx["allowedNextActions"], [])

    # S27–S31: fronteiras do corpus e encoding
    def test_s27_unauthorized_directories_excluded(self):
        for rel in (".git/x.md", ".workspace/x.md", ".abacusai/x.md", ".agents/x.md", "node_modules/x.md", ".env.md"):
            self.assertTrue(_is_excluded(rel), rel)

    def test_s28_path_outside_root_rejected(self):
        outside = self.dir.parent / "fora-reg.md"
        outside.write_text("# Fora\n\nsegredo sintetico\n", encoding="utf-8")
        m = CorpusManifest(corpus_id="t", source_sha="0" * 40, root=".", files=[{
            "path": "../fora-reg.md",
            "sha256": hashlib.sha256(outside.read_bytes()).hexdigest(),
            "bytes": outside.stat().st_size,
        }])
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, m)
            docs = idx.stats()["documents"]
        self.assertEqual(counts["errors"], 1)
        self.assertEqual(docs, 0)

    def test_s29_oversized_document_rejected(self):
        p = self.write("grande.md", b"# Grande\n\n" + b"x" * (MAX_FILE_BYTES + 10))
        m = CorpusManifest(corpus_id="t", source_sha="0" * 40, root=".", files=[{
            "path": "grande.md", "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size
        }])
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, m)
            docs = idx.stats()["documents"]
        self.assertEqual(counts["errors"], 1)
        self.assertEqual(docs, 0)

    def test_s30_empty_document(self):
        self.write("vazio.md", "")
        counts = self.build(["vazio.md"])
        self.assertEqual(counts["added"], 1)
        with ContextIndex(self.db) as idx:
            self.assertEqual(idx.stats()["sections"], 0)

    def test_s31_invalid_encoding(self):
        self.write("invalido.md", b"# Titulo\n\nvalido \xff invalido\n")
        self.build(["invalido.md"])
        self.assertTrue(retrieval.query(self.db, "valido")["results"])

    # S32–S34: normalização e ambiguidade
    def test_s32_portuguese_accents(self):
        self.write("a.md", "# Acentuação\n\nItens obrigatórios e permissões.\n")
        self.build(["a.md"])
        for q in ("acentuacao", "acentuação", "permissoes", "permissões", "obrigatorios"):
            self.assertTrue(retrieval.query(self.db, q)["results"], q)

    def test_s33_identifier_with_hyphens_and_numbers(self):
        self.write("a.md", "# Decisão\n\nMKT-VIDEO-002 e MS-ARCH-CONTEXT-2008.\n")
        self.build(["a.md"])
        self.assertTrue(retrieval.query(self.db, "MKT-VIDEO-002")["results"])
        self.assertTrue(retrieval.query(self.db, "MS-ARCH-CONTEXT-2008")["results"])

    def test_s34_repeated_title_in_distinct_documents(self):
        self.write("a/RESUMO.md", "# Resumo\n\nconteudo alfa\n")
        self.write("b/RESUMO.md", "# Resumo\n\nconteudo beta\n")
        self.build(["a/RESUMO.md", "b/RESUMO.md"])
        paths = retrieval.files(retrieval.query(self.db, "resumo alfa beta", limit=10))
        self.assertIn("a/RESUMO.md", paths)
        self.assertIn("b/RESUMO.md", paths)

    # S35–S36: interrupção e concorrência de escrita
    def test_s35_interruption_during_update(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.write("b.md", "# B\n\nbeta\n")
        self.build(["a.md", "b.md"])
        with ContextIndex(self.db) as idx:
            idx._delete_path("b.md")
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, self.manifest(["a.md", "b.md"]))
        self.assertEqual(counts["added"], 1)
        self.assertEqual(retrieval.query(self.db, "beta")["results"][0]["path"], "b.md")

    def test_s36_two_concurrent_updates_serialized(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.build(["a.md"])
        errors: list[str] = []

        def updater(tag: str) -> None:
            try:
                with ContextIndex(self.db) as idx:
                    idx.build(self.dir, self.manifest(["a.md"]))
            except Exception as exc:  # pragma: no cover
                errors.append(f"{tag}: {type(exc).__name__}: {exc}")

        threads = [threading.Thread(target=updater, args=(f"t{i}",)) for i in range(2)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=30)
            self.assertFalse(t.is_alive())
        self.assertEqual(errors, [])
        conn = sqlite3.connect(f"file:{self.db}?mode=ro", uri=True)
        self.assertEqual(conn.execute("PRAGMA integrity_check").fetchone()[0], "ok")
        conn.close()

    # S37–S40: ausências e continuidade sem histórico
    def test_s37_nonexistent_term(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.build(["a.md"])
        self.assertEqual(retrieval.query(self.db, "termo-inexistente-zzz")["results"], [])

    def test_s38_mandatory_document_absent(self):
        for rel in continuity.MANDATORY_DOCS:
            if rel != "docs/contexto/ESTADO-ATUAL.md":
                self.write(rel, "# Doc\n\ntexto\n")
        ctx = continuity.build_context(self.dir, None)
        self.assertTrue(any("ESTADO-ATUAL.md" in w for w in ctx["warnings"]))

    def test_s39_canonical_document_with_broken_reference(self):
        for rel in continuity.MANDATORY_DOCS:
            self.write(rel, "# Doc\n\ntexto\n")
        self.write("docs/governanca/MAPA-DOCUMENTAL.md", "| `inexistente.md` | CANONICO |\n")
        ctx = continuity.build_context(self.dir, None)
        missing = sum(1 for d in ctx["sourceDocuments"] if not (self.dir / d["path"]).is_file())
        self.assertEqual(missing, 0)
        self.assertTrue(any(w for w in ctx["warnings"]))

    def test_s40_context_without_conversation_history(self):
        for rel in continuity.MANDATORY_DOCS:
            self.write(rel, "# Doc\n\ntexto\n")
        self.write("docs/governanca/GESTAO-DE-MISSOES.md", "| **AUD-SEM-HISTORICO** | `EM_EXECUCAO` | evidencia | agir no escopo |\n")
        c1 = continuity.build_context(self.dir, "AUD-SEM-HISTORICO")
        c2 = continuity.build_context(self.dir, "AUD-SEM-HISTORICO")
        self.assertEqual(c1["missionStatus"], "EM_EXECUCAO")
        self.assertEqual(c1["sourceDocuments"], c2["sourceDocuments"])
        self.assertEqual(c1["applicableRestrictions"], c2["applicableRestrictions"])
        self.assertIn("generatedAt", c1)
        self.assertTrue(c1["derived"])


if __name__ == "__main__":
    unittest.main()

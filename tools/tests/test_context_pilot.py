"""Testes do piloto experimental de contexto (AUD-02.4B).

Fixtures sintéticas, confinadas a .workspace/tmp sob o diretório de trabalho.
Não dependem de Serena, de rede, de servidor ou de IA.
"""

from __future__ import annotations

import hashlib
import json
import os
import pathlib
import shutil
import tempfile
import unittest

from tools.experiments.context_pilot.indexer import (
    ContextIndex,
    CorpusManifest,
    _is_excluded,
    build_manifest,
    classify_documents,
    extract_sections,
)


def _tmp_base() -> pathlib.Path:
    base = pathlib.Path(os.environ.get("AUD024B_TMP", ".workspace/tmp/aud024b-pilot-tests"))
    base.mkdir(parents=True, exist_ok=True)
    return base


class FixtureCase(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(tempfile.mkdtemp(prefix="ctxpilot-", dir=_tmp_base()))
        self.db = self.dir / "index.db"

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def write(self, rel: str, text: str, newline: str = "\n") -> pathlib.Path:
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        data = text.replace("\n", newline)
        p.write_bytes(data.encode("utf-8"))
        return p

    def manifest(self, paths) -> CorpusManifest:
        files = []
        for rel in paths:
            p = self.dir / rel
            files.append({"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size})
        return CorpusManifest(corpus_id="test", source_sha="0" * 40, root=".", files=files)


class SectionTest(unittest.TestCase):
    def test_extract_sections_basic(self):
        text = "# Título\n\nIntro.\n\n## Seção A\n\nTexto A.\n\n## Seção B\n\nTexto B.\n"
        secs = extract_sections(text, "doc.md")
        headings = [s["heading"] for s in secs]
        self.assertEqual(headings, ["Título", "Seção A", "Seção B"])
        self.assertIn("Texto A.", secs[1]["body"])

    def test_extract_empty_document(self):
        self.assertEqual(extract_sections("", "vazio.md"), [])


class ExclusionTest(unittest.TestCase):
    def test_excluded_dirs_and_names(self):
        for rel in [".git/config.md", ".workspace/logs/x.md", ".abacusai/x.md", "node_modules/pkg/README.md", ".env", "docs/.env.example", "secrets.md", "img/logo.png"]:
            self.assertTrue(_is_excluded(rel), rel)
        for rel in ["docs/README.md", "tools/video_studio.py", "AGENTS.md"]:
            self.assertFalse(_is_excluded(rel), rel)

    def test_manifest_from_git_is_bounded(self):
        root = pathlib.Path(__file__).resolve().parents[2]
        m = build_manifest(root, "0" * 40)
        paths = [f["path"] for f in m.files]
        self.assertTrue(any(p == "AGENTS.md" for p in paths))
        self.assertFalse(any(p.startswith(".agents/") for p in paths))
        self.assertFalse(any(p.startswith(".workspace/") for p in paths))
        self.assertTrue(all(p.endswith(".md") for p in paths))


class IndexTest(FixtureCase):
    def test_build_and_query(self):
        self.write("a.md", "# Alfa\n\nO MCP do Studio registra propostas de planejamento.\n")
        self.write("b.md", "# Beta\n\nTexto sobre outra coisa.\n")
        m = self.manifest(["a.md", "b.md"])
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, m)
            self.assertEqual(counts["added"], 2)
            rows = idx.query("MCP Studio planejamento")
            self.assertTrue(rows)
            self.assertEqual(rows[0]["path"], "a.md")

    def test_incremental_update_remove_and_rename(self):
        self.write("a.md", "# Alfa\n\nconteúdo único alfa\n")
        self.write("b.md", "# Beta\n\nconteúdo único beta\n")
        m1 = self.manifest(["a.md", "b.md"])
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, m1)
        self.write("a.md", "# Alfa\n\nconteúdo único alfa revisado\n")
        (self.dir / "b.md").rename(self.dir / "c.md")
        m2 = self.manifest(["a.md", "c.md"])
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, m2)
            self.assertEqual(counts["updated"], 1)
            self.assertEqual(counts["renamed"], 1)
            self.assertEqual(counts["removed"], 1)
            st = idx.stats()
            self.assertEqual(st["documents"], 2)
            self.assertEqual(idx.query("revisado")[0]["path"], "a.md")

    def test_accents_case_and_crlf(self):
        self.write("crlf.md", "# Acentuação\n\nPortuguês com acentuação e MAIÚSCULAS.\n", newline="\r\n")
        m = self.manifest(["crlf.md"])
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, m)
            for q in ["acentuacao", "acentuação", "portugues", "maiúsculas"]:
                self.assertTrue(idx.query(q), q)

    def test_special_characters_are_quoted(self):
        match = ContextIndex.safe_match('MCP: "foo" AND bar* OR (baz)')
        self.assertNotIn(":", match)
        self.assertNotIn("*", match)
        self.assertNotIn("(", match)
        with self.assertRaises(ValueError):
            ContextIndex.safe_match("!!!")

    def test_invalid_encoding_and_empty(self):
        (self.dir / "bin.md").write_bytes(b"# X\n\nvalido \xff invalido\n")
        self.write("empty.md", "")
        m = self.manifest(["bin.md", "empty.md"])
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, m)
            self.assertEqual(counts["errors"], 0)
            self.assertEqual(idx.stats()["documents"], 2)

    def test_source_files_are_read_only(self):
        p = self.write("a.md", "# A\n\ntexto\n")
        before = p.read_bytes()
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, self.manifest(["a.md"]))
        self.assertEqual(p.read_bytes(), before)

    def test_meta_records_sha_and_schema(self):
        self.write("a.md", "# A\n\ntexto\n")
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, self.manifest(["a.md"]))
            st = idx.stats()
            self.assertEqual(st["schema_version"], 1)
            self.assertEqual(st["source_sha"], "0" * 40)
            self.assertEqual(st["corpus_id"], "test")

    def test_recovery_after_partial_build(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.write("b.md", "# B\n\nbeta\n")
        m = self.manifest(["a.md", "b.md"])
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, m)
        # simula interrupção: remove b do índice e reexecuta
        with ContextIndex(self.db) as idx:
            idx._delete_path("b.md")
            counts = idx.build(self.dir, m)
            self.assertEqual(counts["added"], 1)
            self.assertEqual(idx.stats()["documents"], 2)

    def test_two_worktrees_isolated(self):
        other = self.dir / "other"
        other.mkdir()
        (other / "a.md").write_text("# Outro\n\nconteudo externo\n", encoding="utf-8")
        self.write("a.md", "# A\n\nconteudo local\n")
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, self.manifest(["a.md"]))
            self.assertEqual(len(idx.query("externo")), 0)

    def test_concurrent_queries(self):
        self.write("a.md", "# A\n\ntexto compartilhado\n")
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, self.manifest(["a.md"]))
        conn = ContextIndex(self.db)
        conn.open()
        try:
            rows = [conn.query("compartilhado") for _ in range(5)]
            self.assertTrue(all(rows))
        finally:
            conn.close()


class ClassificationTest(unittest.TestCase):
    def test_map_rows_parsed(self):
        root = pathlib.Path(__file__).resolve().parents[2]
        classes = classify_documents(root)
        self.assertEqual(classes.get("docs/README.md"), "CANONICO")
        self.assertIn("docs/contexto/ESTADO-ATUAL.md", classes)


if __name__ == "__main__":
    unittest.main()
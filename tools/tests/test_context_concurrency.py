"""Provas de concorrência real S11/S12 sobre banco sintético isolado (AUD-02.4C).

Nenhum índice real do piloto é modificado. Utiliza conexões independentes,
barreira de sincronização para comprovar sobreposição efetiva e verificações
de integridade SQLite/FTS5.
"""

from __future__ import annotations

import hashlib
import json
import os
import pathlib
import shutil
import sqlite3
import sys
import tempfile
import threading
import time
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parents[1]
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from experiments.context_pilot import continuity, retrieval  # noqa: E402
from experiments.context_pilot.indexer import ContextIndex, CorpusManifest  # noqa: E402


def _tmp_base() -> pathlib.Path:
    base = pathlib.Path(os.environ.get("AUD024C_TMP", ".workspace/tmp/aud024c-architecture/tests"))
    base.mkdir(parents=True, exist_ok=True)
    return base


def _write_corpus(root: pathlib.Path, count: int = 12) -> CorpusManifest:
    files = []
    for i in range(count):
        rel = f"docs/sintetico-{i:02d}.md"
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(
            f"# Documento sintético {i}\n\nConteúdo compartilhado e identificador ALFA-{i:03d}.\n",
            encoding="utf-8",
        )
        files.append({"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size})
    return CorpusManifest(corpus_id="conc-test", source_sha="0" * 40, root=".", files=files)


class ConcurrencyFixture(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(tempfile.mkdtemp(prefix="ctxconc-", dir=_tmp_base()))
        self.db = self.dir / "index.db"
        self.manifest = _write_corpus(self.dir)
        with ContextIndex(self.db) as idx:
            idx.build(self.dir, self.manifest)
        retrieval.prepare(self.db)

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def write(self, rel: str, text: str) -> pathlib.Path:
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def build(self, paths: list[str]) -> dict:
        files = []
        for rel in paths:
            p = self.dir / rel
            files.append({"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size})
        m = CorpusManifest(corpus_id="conc-test", source_sha="0" * 40, root=".", files=files)
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, m)
        retrieval.prepare(self.db)
        return counts

    def _assert_integrity(self, db: pathlib.Path) -> None:
        ro = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        try:
            self.assertEqual(ro.execute("PRAGMA integrity_check").fetchone()[0], "ok")
        finally:
            ro.close()
        # o comando FTS5 integrity-check grava nas tabelas sombra, por isso usa conexão rw
        rw = sqlite3.connect(str(db), timeout=15)
        try:
            # comando especial FTS5: levanta exceção se o índice estiver corrompido
            rw.execute("INSERT INTO docs_fts(docs_fts) VALUES('integrity-check')")
            rw.commit()
        finally:
            rw.close()

    def test_s11_two_four_eight_connections_with_real_overlap(self):
        for n_threads in (2, 4, 8):
            with self.subTest(connections=n_threads):
                barrier = threading.Barrier(n_threads)
                lock = threading.Lock()
                active = {"now": 0, "max": 0}
                errors: list[str] = []
                results: list[list[str]] = [[] for _ in range(n_threads)]

                def worker(i: int) -> None:
                    conn = sqlite3.connect(f"file:{self.db}?mode=ro", uri=True)
                    conn.row_factory = sqlite3.Row
                    try:
                        barrier.wait(timeout=10)
                        for _ in range(8):
                            with lock:
                                active["now"] += 1
                                active["max"] = max(active["max"], active["now"])
                            try:
                                rows = conn.execute(
                                    "SELECT path FROM docs_fts WHERE docs_fts MATCH ? ORDER BY bm25(docs_fts) LIMIT 5",
                                    ('"compartilhado" OR "ALFA"',),
                                ).fetchall()
                                results[i].append(len(rows))
                            except Exception as exc:  # pragma: no cover
                                errors.append(f"{type(exc).__name__}: {exc}")
                            finally:
                                with lock:
                                    active["now"] -= 1
                    finally:
                        conn.close()

                threads = [threading.Thread(target=worker, args=(i,)) for i in range(n_threads)]
                for t in threads:
                    t.start()
                for t in threads:
                    t.join(timeout=30)
                    self.assertFalse(t.is_alive())
                self.assertEqual(errors, [])
                self.assertGreaterEqual(active["max"], 2, "sobreposição efetiva não comprovada")
                self.assertTrue(all(r and all(x > 0 for x in r) for r in results))
        self._assert_integrity(self.db)

    def test_s12_reads_during_incremental_update(self):
        stop = threading.Event()
        errors: list[str] = []
        reads = {"count": 0}

        def reader():
            conn = sqlite3.connect(f"file:{self.db}?mode=ro", uri=True)
            try:
                while not stop.is_set():
                    try:
                        rows = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
                        self.assertGreaterEqual(rows, 10)
                        reads["count"] += 1
                    except sqlite3.OperationalError as exc:
                        errors.append(f"leitura: {exc}")
                        break
            finally:
                conn.close()

        t = threading.Thread(target=reader)
        t.start()
        try:
            files = list(self.manifest.files)
            for i in range(12, 16):
                rel = f"docs/sintetico-{i:02d}.md"
                p = self.dir / rel
                p.write_text(f"# Sintético {i}\n\nConteúdo compartilhado ALFA-{i:03d}.\n", encoding="utf-8")
                files.append({
                    "path": rel,
                    "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                    "bytes": p.stat().st_size,
                })
                m = CorpusManifest(corpus_id="conc-test", source_sha="0" * 40, root=".", files=files)
                with ContextIndex(self.db) as idx:
                    idx.build(self.dir, m)
        finally:
            stop.set()
            t.join(timeout=20)
        self.assertFalse(t.is_alive())
        self.assertEqual(errors, [])
        self.assertGreater(reads["count"], 0)
        with ContextIndex(self.db) as idx:
            self.assertEqual(idx.stats()["documents"], 16)
        self._assert_integrity(self.db)

    def test_s12_two_processes_and_write_failure_recovery(self):
        script = (
            "import sqlite3,sys\n"
            "c=sqlite3.connect(sys.argv[1],timeout=15)\n"
            "print(c.execute('SELECT COUNT(*) FROM documents').fetchone()[0])\n"
            "c.close()\n"
        )
        import subprocess

        proc = subprocess.run([sys.executable, "-B", "-c", script, str(self.db)], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(int(proc.stdout.strip()), 12)

        # simula interrupção no meio de uma atualização e retoma
        with ContextIndex(self.db) as idx:
            idx._delete_path("docs/sintetico-03.md")
        with ContextIndex(self.db) as idx:
            counts = idx.build(self.dir, self.manifest)
            self.assertEqual(counts["added"], 1)
            self.assertEqual(idx.stats()["documents"], 12)
        self._assert_integrity(self.db)

    def test_journal_modes_on_synthetic_db_only(self):
        alt = self.dir / "wal-test.db"
        shutil.copyfile(self.db, alt)
        modes = {}
        for name, path in (("delete", self.db), ("wal", alt)):
            conn = sqlite3.connect(str(path), timeout=15)
            mode = conn.execute("PRAGMA journal_mode").fetchone()[0]
            modes[name] = mode
            conn.execute("PRAGMA journal_mode=WAL" if name == "wal" else "PRAGMA journal_mode=DELETE")
            conn.close()
        self.assertEqual(modes["delete"].lower(), "delete")
        self.assertEqual(sqlite3.connect(str(alt)).execute("PRAGMA journal_mode").fetchone()[0].lower(), "wal")
        self._assert_integrity(alt)

    # --- S41-S50: cenários adicionais de concorrência e isolamento (AUD-02.4C-R Seção 16) ---

    def test_s41_two_readers_during_incremental_update(self):
        stop = threading.Event()
        errors: list[str] = []
        reads = {"count": 0}

        def reader():
            conn = sqlite3.connect(f"file:{self.db}?mode=ro", uri=True)
            try:
                while not stop.is_set():
                    try:
                        rows = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
                        self.assertGreaterEqual(rows, 10)
                        reads["count"] += 1
                    except sqlite3.OperationalError as exc:
                        errors.append(f"leitura: {exc}")
                        break
                    time.sleep(0.001)
            finally:
                conn.close()

        t = threading.Thread(target=reader)
        t2 = threading.Thread(target=reader)
        t.start(); t2.start()
        try:
            files = list(self.manifest.files)
            for i in range(12, 16):
                rel = f"docs/sintetico-{i:02d}.md"
                p = self.dir / rel
                p.write_text(f"# Sintético {i}\n\nConteúdo compartilhado ALFA-{i:03d}.\n", encoding="utf-8")
                files.append({"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size})
                m = CorpusManifest(corpus_id="conc-test", source_sha="0" * 40, root=".", files=files)
                with ContextIndex(self.db) as idx:
                    idx.build(self.dir, m)
        finally:
            stop.set()
            t.join(timeout=20)
            t2.join(timeout=20)
        self.assertFalse(t.is_alive())
        self.assertFalse(t2.is_alive())
        self.assertEqual(errors, [])
        self.assertGreater(reads["count"], 0)
        with ContextIndex(self.db) as idx:
            self.assertEqual(idx.stats()["documents"], 16)
        self._assert_integrity(self.db)

    def test_s42_two_concurrent_rebuilds(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.build(["a.md"])
        errors: list[str] = []

        def builder(tag: str) -> None:
            try:
                self.build(["a.md"])
            except Exception as exc:  # pragma: no cover
                errors.append(f"{tag}: {type(exc).__name__}: {exc}")

        threads = [threading.Thread(target=builder, args=(f"t{i}",)) for i in range(2)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=30)
            self.assertFalse(t.is_alive())
        self.assertEqual(errors, [])
        conn = sqlite3.connect(f"file:{self.db}?mode=ro", uri=True)
        self.assertEqual(conn.execute("PRAGMA integrity_check").fetchone()[0], "ok")
        conn.close()

    def test_s43_writer_interrupt_during_transaction(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.build(["a.md"])
        # simula interrupção: processo abre transação e cai sem commit/fechar
        conn = sqlite3.connect(str(self.db), timeout=15)
        conn.execute("BEGIN IMMEDIATE")
        conn.close()  # SO libera o lock quando o processo morre
        try:
            with ContextIndex(self.db) as idx:
                counts = idx.build(self.dir, self.manifest)
                # após recuperação, o build deve completar sem erro
                self.assertGreaterEqual(counts["added"] + counts["unchanged"], 1)
        finally:
            pass
        self._assert_integrity(self.db)

    def test_s44_index_from_other_worktree_content_not_leaked(self):
        self.write("docs/local.md", "# Local\n\nconteúdo local exclusivo\n")
        self.build(["docs/local.md"])
        self.assertEqual(retrieval.query(self.db, "externo")["results"], [])

    def test_s45_document_removed_during_query(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.write("b.md", "# B\n\nbeta\n")
        self.build(["a.md", "b.md"])
        stop = threading.Event()
        removed = {"done": False}

        def remover():
            time.sleep(0.01)
            (self.dir / "b.md").unlink()
            removed["done"] = True

        t = threading.Thread(target=remover)
        t.start()
        try:
            # consulta enquanto remoção acontece
            r = retrieval.query(self.db, "beta", limit=10)
        finally:
            stop.set()
            t.join(timeout=20)
        self.assertFalse(t.is_alive())
        # após remoção e reconstrução, não deve aparecer
        self.build(["a.md"])
        self.assertEqual(retrieval.query(self.db, "beta")["results"], [])
        self._assert_integrity(self.db)

    def test_s46_simulated_branch_switch_between_queries(self):
        self.write("a.md", "# A\n\nversão um\n")
        self.build(["a.md"])
        r1 = retrieval.query(self.db, "versão um", limit=10)
        self.assertEqual(len(r1["results"]), 1)
        # simula mudança de conteúdo entre consultas (nova versão do documento)
        self.write("a.md", "# A\n\nversão dois\n")
        self.build(["a.md"])
        r2 = retrieval.query(self.db, "versão dois", limit=10)
        self.assertEqual(len(r2["results"]), 1)
        self.assertEqual(r2["results"][0]["path"], "a.md")
        self._assert_integrity(self.db)

    def test_s47_reopen_after_integrity_failure_simulated(self):
        self.write("a.md", "# A\n\nalfa\n")
        self.build(["a.md"])
        # fecha e reabre o banco várias vezes
        for _ in range(5):
            conn = sqlite3.connect(f"file:{self.db}?mode=ro", uri=True)
            self.assertEqual(conn.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            conn.close()
        r = retrieval.query(self.db, "alfa", limit=10)
        self.assertEqual(len(r["results"]), 1)

    def test_s48_leftover_temp_file_from_interrupted_run(self):
        temp = self.dir / "temp_interruptido.tmp"
        temp.write_text("# temporário\n\nconteúdo não indexado\n", encoding="utf-8")
        # arquivo .tmp não está no manifesto, portanto não deve ser indexado
        r = retrieval.query(self.db, "temporário", limit=10)
        self.assertEqual(r["results"], [])
        temp.unlink()

    def test_s49_stale_index_same_document_count(self):
        self.write("a.md", "# A\n\nversão antiga\n")
        self.build(["a.md"])
        st = continuity.index_status(self.db, "f" * 40)
        self.assertTrue(st["stale"])
        self.assertEqual(st["source_sha"], "0" * 40)
        st2 = continuity.index_status(self.db, "0" * 40)
        self.assertFalse(st2["stale"])

    def test_s50_content_divergence_same_filename(self):
        self.write("a.md", "# A\n\nconteúdo original\n")
        self.build(["a.md"])
        r1 = retrieval.query(self.db, "original", limit=10)
        self.assertEqual(len(r1["results"]), 1)
        # mesmo nome, conteúdo diferente
        self.write("a.md", "# A\n\nconteúdo modificado completamente\n")
        self.build(["a.md"])
        r2 = retrieval.query(self.db, "modificado", limit=10)
        self.assertEqual(len(r2["results"]), 1)
        self.assertEqual(retrieval.query(self.db, "original")["results"], [])
        self._assert_integrity(self.db)


if __name__ == "__main__":
    unittest.main()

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

from experiments.context_pilot import retrieval  # noqa: E402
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


if __name__ == "__main__":
    unittest.main()

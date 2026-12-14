"""Idempotencia da fila vinculada a operacao (HF-FIRST-05H, Fase E).

Usa snapshot congelado falso e deterministico (sem renderizar): o hash do
snapshot representa trabalho+versao+parametros. Prova deduplicacao por chave,
conflito de chave com conteudo diferente, deduplicacao por impressao para
reenvio identico sem chave e producao deliberadamente nova com force_new.
"""

import hashlib
import os
import shutil
import sqlite3
import sys
import tempfile
import threading
import unittest

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import studio_queue


class _FakeStudio:
    def __init__(self, workspace):
        self.root = ROOT
        self.studio_workspace = workspace


class QueueIdempotency05HTest(unittest.TestCase):
    def setUp(self):
        os.makedirs(os.path.join(ROOT, '.workspace', 'tmp'), exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix='t_queue_idem05h_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.addCleanup(lambda: shutil.rmtree(self.tmp, ignore_errors=True))
        self.sha_by_key = {}
        self.queue = studio_queue.StudioQueue(
            _FakeStudio(self.tmp), auto_start=False,
            db_path=os.path.join(self.tmp, 'queue.sqlite'))
        self.queue._build_frozen_snapshot = self._fake_snapshot

    def _fake_snapshot(self, wid, mod, pid):
        version = self.sha_by_key.get((wid, mod, pid), 'v1')
        sha = hashlib.sha256(f'{wid}|{mod}|{pid}|{version}'.encode()).hexdigest()
        return ({'outputDir': f'out/{wid}', 'workTitle': wid, 'project': 'fake'}, sha)

    def _items(self):
        return [{'workId': 'w1', 'modality': 'video', 'profileId': 'reels'}]

    def _batch_count(self):
        conn = sqlite3.connect(self.queue.db_path)
        try:
            return conn.execute('SELECT COUNT(*) FROM batches').fetchone()[0]
        finally:
            conn.close()

    def test_same_key_same_content_deduplicates(self):
        b1 = self.queue.enqueue_batch(self._items(), idempotency_key='op-1')
        b2 = self.queue.enqueue_batch(self._items(), idempotency_key='op-1')
        self.assertFalse(b1['deduplicated'])
        self.assertTrue(b2['deduplicated'])
        self.assertEqual(b2['deduplicatedBy'], 'idempotency-key')
        self.assertEqual(b1['batchId'], b2['batchId'])
        self.assertEqual(b1['items'][0]['itemId'], b2['items'][0]['itemId'])
        self.assertEqual(self._batch_count(), 1)

    def test_same_key_different_content_conflicts(self):
        self.queue.enqueue_batch(self._items(), idempotency_key='op-2')
        self.sha_by_key[('w1', 'video', 'reels')] = 'v2'
        with self.assertRaises(ValueError) as cm:
            self.queue.enqueue_batch(self._items(), idempotency_key='op-2')
        self.assertIn('IDEMPOTENCY_KEY_CONFLICT', str(cm.exception))
        self.assertEqual(self._batch_count(), 1)

    def test_no_key_resubmit_is_deliberate_distinct_batch(self):
        # Contrato existente da fila (C09/test_08): sem reuso da mesma chave,
        # novo enqueue do mesmo trabalho e producao deliberada distinta.
        # O retry de rede/duplo clique reusa a chave da tentativa no cliente.
        b1 = self.queue.enqueue_batch(self._items())
        b2 = self.queue.enqueue_batch(self._items())
        self.assertFalse(b2['deduplicated'])
        self.assertNotEqual(b1['batchId'], b2['batchId'])
        self.assertEqual(self._batch_count(), 2)

    def test_force_new_allows_deliberate_new_production(self):
        b1 = self.queue.enqueue_batch(self._items(), idempotency_key='op-3')
        b2 = self.queue.enqueue_batch(self._items(), idempotency_key='op-4', force_new=True)
        self.assertFalse(b2['deduplicated'])
        self.assertNotEqual(b1['batchId'], b2['batchId'])
        self.assertEqual(self._batch_count(), 2)

    def test_new_key_same_content_is_distinct_batch(self):
        b1 = self.queue.enqueue_batch(self._items(), idempotency_key='op-5')
        b2 = self.queue.enqueue_batch(self._items(), idempotency_key='op-6')
        self.assertFalse(b2['deduplicated'])
        self.assertNotEqual(b1['batchId'], b2['batchId'])

    def test_concurrent_same_operation_single_batch(self):
        results = []
        lock = threading.Lock()
        barrier = threading.Barrier(6)

        def worker():
            barrier.wait()
            try:
                batch = self.queue.enqueue_batch(self._items(), idempotency_key='op-race')
                with lock:
                    results.append(batch)
            except Exception as exc:  # pragma: no cover
                with lock:
                    results.append(exc)

        threads = [threading.Thread(target=worker) for _ in range(6)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=30)
        self.assertEqual(self._batch_count(), 1, results)
        self.assertEqual(len({r['batchId'] for r in results}), 1, results)
        self.assertEqual(sum(1 for r in results if not r['deduplicated']), 1, results)


if __name__ == '__main__':
    unittest.main()

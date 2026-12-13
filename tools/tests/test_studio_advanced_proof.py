"""Testes negativos da verificacao de manifesto da prova avancada (HF-FIRST-04F).

A prova `ci_studio_advanced_journey_proof.py` nao pode produzir falso
positivo de integridade: manifesto ausente, artefato ausente, hash
divergente, zero entradas e caminho fora da raiz autorizada falham
explicitamente. Playwright/video_studio sao stubados apenas para importar
a funcao pura de verificacao.
"""

import hashlib
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import types
import unittest

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)


def _load_proof():
    for name in ('playwright', 'playwright.sync_api', 'video_studio', 'render_local'):
        if name not in sys.modules:
            sys.modules[name] = types.ModuleType(name)
    sys.modules['playwright'].sync_api = sys.modules['playwright.sync_api']
    sys.modules['playwright.sync_api'].sync_playwright = lambda *a, **k: None
    path = os.path.join(TOOLS, 'ci_studio_advanced_journey_proof.py')
    spec = importlib.util.spec_from_file_location('adv_proof_under_test', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class AdvancedManifestVerificationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = _load_proof()

    def setUp(self):
        os.makedirs(os.path.join(ROOT, '.workspace', 'tmp'), exist_ok=True)
        self.root = tempfile.mkdtemp(prefix='t_adv_manifest_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.work = os.path.join(self.root, 'work')
        os.makedirs(self.work)

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def _write(self, rel, data):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as fh:
            fh.write(data)
        return path

    def _manifest(self, entries):
        path = self._write('work/delivery-manifest.json', b'')
        with open(path, 'w', encoding='utf-8') as fh:
            json.dump({'artifacts': entries}, fh)
        return path

    def _entry(self, rel, data):
        self._write(rel, data)
        return {'path': rel.replace(os.sep, '/'), 'sha256': hashlib.sha256(data).hexdigest()}

    def test_ok_recomputes_all_hashes(self):
        video = self._entry('work/out/video.mp4', b'video-bytes')
        narr = self._entry('work/out/narration.txt', b'narracao')
        man = self._manifest({'video': video, 'narration': narr})
        checked = self.proof.verify_manifest_hashes(man, self.work, self.root)
        self.assertEqual(checked, 2)

    def test_missing_manifest_fails(self):
        with self.assertRaises(AssertionError):
            self.proof.verify_manifest_hashes(os.path.join(self.work, 'nope.json'), self.work, self.root)

    def test_missing_artifact_fails(self):
        man = self._manifest({'video': {'path': 'work/out/ghost.mp4', 'sha256': '0' * 64}})
        with self.assertRaises(AssertionError):
            self.proof.verify_manifest_hashes(man, self.work, self.root)

    def test_hash_mismatch_fails(self):
        entry = self._entry('work/out/video.mp4', b'real')
        entry['sha256'] = '0' * 64
        man = self._manifest({'video': entry})
        with self.assertRaises(AssertionError):
            self.proof.verify_manifest_hashes(man, self.work, self.root)

    def test_zero_entries_fails(self):
        man = self._manifest({})
        with self.assertRaises(AssertionError):
            self.proof.verify_manifest_hashes(man, self.work, self.root)

    def test_escape_path_fails(self):
        outside = os.path.join(os.path.dirname(self.root), f'fora-{os.path.basename(self.root)}.txt')
        with open(outside, 'wb') as fh:
            fh.write(b'fora')
        try:
            man = self._manifest({'x': {'path': f'../{os.path.basename(outside)}',
                                         'sha256': hashlib.sha256(b'fora').hexdigest()}})
            with self.assertRaises(AssertionError):
                self.proof.verify_manifest_hashes(man, self.work, self.root)
        finally:
            os.remove(outside)


class IntegratedProofPathTest(unittest.TestCase):
    def test_archives_dir_resolved_inside_principal_root(self):
        mod = _load_proof()
        # Carrega tambem o modulo integrado (mesmos stubs de playwright/video_studio).
        path = os.path.join(TOOLS, 'ci_studio_integrated_render_journey_proof.py')
        spec = importlib.util.spec_from_file_location('integrated_proof_under_test', path)
        integrated = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(integrated)
        main_root = integrated.principal_root(integrated.ROOT)
        arch = os.path.realpath(integrated.ARCH)
        self.assertEqual(os.path.commonpath([arch, os.path.realpath(main_root)]),
                         os.path.realpath(main_root))
        self.assertTrue(arch.endswith(os.path.join('.workspace', 'logs', 'hf05f', 'evidence')), arch)


if __name__ == '__main__':
    unittest.main()

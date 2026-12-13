"""Prontidao HyperFrames por tenant (HF-FIRST-05G Checkpoint E).

Existir nao basta: frame.md vazio e JSON invalido continuam nao-prontos;
fixtures negativas nao podem virar ready por presenca de arquivo.
"""

import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import video_studio


class TenantHyperframesReadyTest(unittest.TestCase):
    def setUp(self):
        os.makedirs(os.path.join(ROOT, '.workspace', 'tmp'), exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix='t_tenant_ready_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.addCleanup(lambda: shutil.rmtree(self.tmp, ignore_errors=True))

    def _tenant(self, tid='t-test', frame='# Frame\n' + ('x' * 300), kit='{}', guard='{}'):
        base = os.path.join(self.tmp, 'tenants', tid)
        os.makedirs(base, exist_ok=True)
        if frame is not None:
            with open(os.path.join(base, 'frame.md'), 'w', encoding='utf-8') as fh:
                fh.write(frame)
        if kit is not None:
            with open(os.path.join(base, 'brand-kit.json'), 'w', encoding='utf-8') as fh:
                fh.write(kit if isinstance(kit, str) else json.dumps(kit))
        if guard is not None:
            with open(os.path.join(base, 'guardrails.json'), 'w', encoding='utf-8') as fh:
                fh.write(guard if isinstance(guard, str) else json.dumps(guard))
        return base

    def test_valid_fixture_is_ready(self):
        self._tenant(kit={'tenantId': 't-test'}, guard={'tenantId': 't-test'})
        ok, reason = video_studio.tenant_hyperframes_ready(self.tmp, 't-test')
        self.assertTrue(ok, reason)

    def test_missing_frame_is_not_ready(self):
        self._tenant(frame=None)
        ok, reason = video_studio.tenant_hyperframes_ready(self.tmp, 't-test')
        self.assertFalse(ok)
        self.assertIn('frame.md', reason)

    def test_empty_frame_is_not_ready(self):
        self._tenant(frame='curto')
        ok, reason = video_studio.tenant_hyperframes_ready(self.tmp, 't-test')
        self.assertFalse(ok)

    def test_invalid_brand_kit_is_not_ready(self):
        self._tenant(kit='{nao-json')
        ok, reason = video_studio.tenant_hyperframes_ready(self.tmp, 't-test')
        self.assertFalse(ok)
        self.assertIn('brand-kit.json', reason)

    def test_missing_guardrails_is_not_ready(self):
        self._tenant(guard=None)
        ok, reason = video_studio.tenant_hyperframes_ready(self.tmp, 't-test')
        self.assertFalse(ok)

    def test_unknown_tenant_is_not_ready(self):
        ok, reason = video_studio.tenant_hyperframes_ready(self.tmp, 'tenant-que-nao-existe')
        self.assertFalse(ok)

    def test_empty_tenant_name_is_not_ready(self):
        ok, _ = video_studio.tenant_hyperframes_ready(self.tmp, '')
        self.assertFalse(ok)

    def test_real_tenants_are_ready(self):
        for tid in ('marca-salao', 'multitrack-hub'):
            ok, reason = video_studio.tenant_hyperframes_ready(ROOT, tid)
            self.assertTrue(ok, f'{tid}: {reason}')


if __name__ == '__main__':
    unittest.main()

"""Launcher diario (HF-FIRST-05H Fase O): sondagem distingue estados."""

import io
import json
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import launcher_studio


class _FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def read(self):
        return json.dumps(self._payload).encode('utf-8')

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class LauncherProbe05HTest(unittest.TestCase):
    def _probe_with(self, payload):
        with mock.patch.object(launcher_studio.urllib.request, 'urlopen',
                               return_value=_FakeResponse(payload)):
            return launcher_studio.probe(timeout=0.1)

    def test_ready_state(self):
        self.assertEqual(self._probe_with({'ok': True, 'readiness': {'ready': True}}), 'ready')

    def test_studio_not_ready_state(self):
        self.assertEqual(
            self._probe_with({'ok': True, 'readiness': {'ready': False, 'items': []}}),
            'studio-not-ready')

    def test_other_service_state(self):
        self.assertEqual(self._probe_with({'hello': 'world'}), 'other')

    def test_down_state(self):
        def boom(url, timeout=None):
            raise OSError('connection refused')
        with mock.patch.object(launcher_studio.urllib.request, 'urlopen', boom):
            self.assertEqual(launcher_studio.probe(timeout=0.1), 'down')


if __name__ == '__main__':
    unittest.main()

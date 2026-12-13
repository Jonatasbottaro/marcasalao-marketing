"""Politica central de consumo de IA (HF-FIRST-05G, Checkpoint B/C).

Garante, sem nenhuma chamada real:
- offline bloqueia tudo; stub-only bloqueia endpoint nao-loopback ANTES da
  transmissao (inclusive quando a config efetiva vem de Conexao salva ou de
  llm-config.json legado, que tem precedencia sobre o ambiente);
- orcamento externo com reserva atomica persistente: concorrentes nao
  estouram o saldo, reinicio nao restaura saldo, erro tambem conta;
- policy/budget invalidos falham fechados;
- overrides de store (STUDIO_CONNECTIONS_FILE/STUDIO_LLM_CONFIG_FILE)
  confinados a raiz.
"""

import json
import os
import shutil
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import llm_adapter
import studio_connections
import video_studio

EXT = 'https://generativelanguage.googleapis.com/v1beta/openai/chat/completions'
LOOP = 'http://127.0.0.1:11434/v1/chat/completions'


class AiPolicyTest(unittest.TestCase):
    def setUp(self):
        os.makedirs(os.path.join(ROOT, '.workspace', 'tmp'), exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix='t_ai_policy_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.addCleanup(lambda: shutil.rmtree(self.tmp, ignore_errors=True))

    def _env(self, **kw):
        base = {'STUDIO_AI_POLICY': 'stub-only', 'STUDIO_AI_BUDGET_CALLS': '0',
                'STUDIO_AI_BUDGET_FILE': os.path.join(self.tmp, 'budget.json')}
        base.update(kw)
        return mock.patch.dict(os.environ, base, clear=False)

    def _adapter(self, endpoint):
        return llm_adapter.TextModelAdapter({
            'enabled': True, 'endpoint': endpoint, 'model': 'm-test',
            'timeoutSec': 5.0, 'temperature': 0.2})

    def test_offline_blocks_everything_before_transport(self):
        with self._env(STUDIO_AI_POLICY='offline'):
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                self._adapter(LOOP).request_stage_json('creative', 's', 'u')
            self.assertEqual(cm.exception.code, 'AI_OFFLINE_MODE')

    def test_stub_only_blocks_external_even_from_saved_connection(self):
        # Simula a config efetiva resolvida de uma Conexao salva (externa):
        # a politica no transporte bloqueia antes de qualquer transmissao.
        hits = []
        orig_open = llm_adapter.urllib.request.OpenerDirector.open

        def spy(self, req, timeout=None):
            hits.append(req.full_url)
            return orig_open(self, req, timeout=timeout)

        with self._env():
            with mock.patch.object(llm_adapter.urllib.request.OpenerDirector, 'open', spy):
                with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                    self._adapter(EXT).request_stage_json('creative', 's', 'u')
        self.assertEqual(cm.exception.code, 'AI_EXTERNAL_CALL_BLOCKED')
        self.assertEqual(hits, [])

    def test_stub_only_allows_loopback(self):
        seen = {}

        class Stub(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_POST(self):
                n = int(self.headers.get('Content-Length') or 0)
                seen['body'] = json.loads(self.rfile.read(n).decode('utf-8'))
                data = json.dumps({'choices': [{'message': {'content': '{"ok": 1}'}}]}).encode()
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        srv = ThreadingHTTPServer(('127.0.0.1', 0), Stub)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            url = f'http://127.0.0.1:{srv.server_address[1]}/v1/chat/completions'
            with self._env():
                out = self._adapter(url).request_stage_json('creative', 's', 'u')
            self.assertEqual(out['parsed'], {'ok': 1})
        finally:
            srv.shutdown()

    def test_invalid_policy_fails_closed(self):
        with self._env(STUDIO_AI_POLICY='modoturbina'):
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(EXT)
            self.assertEqual(cm.exception.code, 'AI_POLICY_UNAVAILABLE')

    def test_budget_zero_blocks_external_before_transport(self):
        with self._env(STUDIO_AI_POLICY='external', STUDIO_AI_BUDGET_CALLS='0'):
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(EXT)
            self.assertEqual(cm.exception.code, 'AI_BUDGET_EXHAUSTED')

    def test_budget_reservation_atomic_and_persistent(self):
        budget_file = os.path.join(self.tmp, 'budget.json')
        results = []
        lock = threading.Lock()

        def worker():
            try:
                llm_adapter.enforce_ai_policy('https://example.com/v1/chat/completions')
                with lock:
                    results.append('ok')
            except llm_adapter.LLMAdapterError as exc:
                with lock:
                    results.append(exc.code)

        with self._env(STUDIO_AI_POLICY='external', STUDIO_AI_BUDGET_CALLS='3',
                       STUDIO_AI_BUDGET_FILE=budget_file):
            threads = [threading.Thread(target=worker) for _ in range(10)]
            for t in threads:
                t.start()
            for t in threads:
                t.join(timeout=30)
            self.assertEqual(results.count('ok'), 3, results)
            self.assertEqual(results.count('AI_BUDGET_EXHAUSTED'), 7, results)
            # Persistencia: nova "sessao" continua com o saldo consumido.
            with self.assertRaises(llm_adapter.LLMAdapterError):
                llm_adapter.enforce_ai_policy('https://example.com/v1/chat/completions')
            status = llm_adapter.ai_policy_status()
            self.assertEqual(status['budgetCallsUsed'], 3)
            self.assertEqual(status['budgetCallsLimit'], 3)

    def test_invalid_budget_fails_closed(self):
        with self._env(STUDIO_AI_POLICY='external', STUDIO_AI_BUDGET_CALLS='banana'):
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(EXT)
            self.assertEqual(cm.exception.code, 'AI_POLICY_UNAVAILABLE')

    def test_loopback_does_not_consume_budget(self):
        budget_file = os.path.join(self.tmp, 'budget.json')
        with self._env(STUDIO_AI_POLICY='external', STUDIO_AI_BUDGET_CALLS='1',
                       STUDIO_AI_BUDGET_FILE=budget_file):
            llm_adapter.enforce_ai_policy(LOOP)
            llm_adapter.enforce_ai_policy(LOOP)
            self.assertFalse(os.path.isfile(budget_file))

    def test_connections_discovery_blocked_by_policy(self):
        with self._env():
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                studio_connections._http_get_json(
                    'https://generativelanguage.googleapis.com/v1beta/models', {}, 5.0)
            self.assertEqual(cm.exception.code, 'AI_EXTERNAL_CALL_BLOCKED')

    def test_store_overrides_confined_to_root(self):
        studio = video_studio.Studio(ROOT, 0, auto_start_queue=False)
        self.addCleanup(lambda: studio.close())
        inside = os.path.join(self.tmp, 'connections.json')
        outside = os.path.join(os.path.dirname(ROOT), 'fora-connections.json')
        with mock.patch.dict(os.environ, {'STUDIO_CONNECTIONS_FILE': inside}, clear=False):
            self.assertEqual(studio_connections.connections_path(studio),
                             os.path.realpath(inside))
        with mock.patch.dict(os.environ, {'STUDIO_CONNECTIONS_FILE': outside}, clear=False):
            with self.assertRaises(ValueError):
                studio_connections.connections_path(studio)
        with mock.patch.dict(os.environ, {'STUDIO_LLM_CONFIG_FILE': outside}, clear=False):
            with self.assertRaises(ValueError):
                llm_adapter.llm_config_path(studio)

    def test_legacy_config_endpoint_blocked_by_policy(self):
        # llm-config.json legado com endpoint externo: load devolve externo,
        # mas a politica stub-only barra antes da transmissao.
        legacy = os.path.join(self.tmp, 'llm-config.json')
        with open(legacy, 'w', encoding='utf-8') as fh:
            json.dump({'enabled': True, 'endpoint': EXT, 'model': 'gemini-3.8-flash',
                       'timeoutSec': 30.0, 'temperature': 0.2}, fh)
        studio = video_studio.Studio(ROOT, 0, auto_start_queue=False)
        self.addCleanup(lambda: studio.close())
        with self._env(STUDIO_LLM_CONFIG_FILE=legacy):
            cfg = llm_adapter.load_llm_config(studio)
            self.assertEqual(cfg['endpoint'], EXT)
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(cfg['endpoint'])
            self.assertEqual(cm.exception.code, 'AI_EXTERNAL_CALL_BLOCKED')


if __name__ == '__main__':
    unittest.main()

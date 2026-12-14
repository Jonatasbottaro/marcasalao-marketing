"""Limites persistentes de IA salvos pela interface (HF-FIRST-05H, Checkpoint C).

Sem nenhuma chamada real: transporte externo e exercitado apenas via
enforce_ai_policy com endpoints ficticios (a reserva acontece antes do envio,
e nenhum envio e feito nestes testes) e medido por contadores persistidos.
"""

import json
import os
import shutil
import sys
import tempfile
import threading
import unittest
from unittest import mock

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import llm_adapter
import studio_ai_limits

EXT = 'https://example.com/v1/chat/completions'


class AiLimitsTest(unittest.TestCase):
    def setUp(self):
        os.makedirs(os.path.join(ROOT, '.workspace', 'tmp'), exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix='t_ai_limits_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.addCleanup(lambda: shutil.rmtree(self.tmp, ignore_errors=True))
        self.limits_file = os.path.join(self.tmp, 'ai-limits.json')
        self.budget_file = os.path.join(self.tmp, 'budget.json')

    def _env(self, **kw):
        base = {'STUDIO_AI_POLICY': 'external', 'STUDIO_AI_BUDGET_CALLS': '',
                'STUDIO_AI_BUDGET_FILE': self.budget_file,
                'STUDIO_AI_LIMITS_FILE': self.limits_file}
        base.update(kw)
        return mock.patch.dict(os.environ, base, clear=False)

    def test_validate_zero_is_explicit_and_null_is_unlimited(self):
        out = studio_ai_limits.validate_limits({'daily': 0, 'monthly': None, 'perWork': {'w1': 2}})
        self.assertEqual(out['daily'], 0)
        self.assertIsNone(out['monthly'])
        self.assertEqual(out['perWork'], {'w1': 2})

    def test_validate_rejects_invalid_values(self):
        for bad in ({'daily': -1}, {'daily': 1.5}, {'daily': True}, {'daily': '3'},
                    {'unknown': 1}, {'perWork': {'': 1}}, {'perBrand': []}):
            with self.assertRaises(ValueError, msg=str(bad)):
                studio_ai_limits.validate_limits(bad)

    def test_daily_limit_persists_and_blocks(self):
        with self._env():
            studio_ai_limits.save_limits({'daily': 2})
            llm_adapter.enforce_ai_policy(EXT)
            llm_adapter.enforce_ai_policy(EXT)
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(EXT)
            self.assertEqual(cm.exception.code, 'AI_LIMIT_EXHAUSTED')
            status = studio_ai_limits.public_status()
            self.assertEqual(status['usageToday'], 2)

    def test_zero_daily_blocks_immediately(self):
        with self._env():
            studio_ai_limits.save_limits({'daily': 0})
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(EXT)
            self.assertEqual(cm.exception.code, 'AI_LIMIT_EXHAUSTED')

    def test_per_execution_limit_with_context(self):
        with self._env():
            studio_ai_limits.save_limits({'perExecution': 1})
            ctx = {'executionId': 'exec-1'}
            llm_adapter.enforce_ai_policy(EXT, ctx)
            with self.assertRaises(llm_adapter.LLMAdapterError):
                llm_adapter.enforce_ai_policy(EXT, ctx)
            # outra execucao tem saldo proprio
            llm_adapter.enforce_ai_policy(EXT, {'executionId': 'exec-2'})

    def test_per_work_and_per_brand_limits(self):
        with self._env():
            studio_ai_limits.save_limits({'perWork': {'w-a': 1}, 'perBrand': {'ms': 1}})
            llm_adapter.enforce_ai_policy(EXT, {'workId': 'w-a', 'brandId': 'ms'})
            with self.assertRaises(llm_adapter.LLMAdapterError):
                llm_adapter.enforce_ai_policy(EXT, {'workId': 'w-a'})
            with self.assertRaises(llm_adapter.LLMAdapterError):
                llm_adapter.enforce_ai_policy(EXT, {'brandId': 'ms'})
            llm_adapter.enforce_ai_policy(EXT, {'workId': 'w-b', 'brandId': 'mth'})

    def test_saving_limits_preserves_usage(self):
        with self._env():
            studio_ai_limits.save_limits({'daily': 5})
            llm_adapter.enforce_ai_policy(EXT)
            studio_ai_limits.save_limits({'daily': 5, 'monthly': 9})
            self.assertEqual(studio_ai_limits.public_status()['usageToday'], 1)

    def test_env_budget_zero_still_blocks_with_unlimited_ui(self):
        # A interface nunca amplia restricao de ambiente/teste (mais restritivo vence).
        with self._env(STUDIO_AI_BUDGET_CALLS='0'):
            studio_ai_limits.save_limits({'daily': 100})
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(EXT)
            self.assertEqual(cm.exception.code, 'AI_BUDGET_EXHAUSTED')

    def test_ui_limit_blocks_even_with_env_budget_available(self):
        with self._env(STUDIO_AI_BUDGET_CALLS='50'):
            studio_ai_limits.save_limits({'daily': 0})
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(EXT)
            self.assertEqual(cm.exception.code, 'AI_LIMIT_EXHAUSTED')

    def test_invalid_limits_file_fails_closed(self):
        with open(self.limits_file, 'w', encoding='utf-8') as fh:
            fh.write('{nao-json')
        with self._env():
            with self.assertRaises(llm_adapter.LLMAdapterError) as cm:
                llm_adapter.enforce_ai_policy(EXT)
            self.assertEqual(cm.exception.code, 'AI_LIMITS_UNAVAILABLE')
            self.assertFalse(studio_ai_limits.public_status()['valid'])

    def test_no_limits_file_means_unlimited(self):
        with self._env():
            for _ in range(3):
                llm_adapter.enforce_ai_policy(EXT)

    def test_concurrent_reservations_respect_daily_limit(self):
        with self._env():
            studio_ai_limits.save_limits({'daily': 3})
            results = []
            lock = threading.Lock()

            def worker():
                try:
                    studio_ai_limits.reserve()
                    with lock:
                        results.append('ok')
                except studio_ai_limits.AiLimitError as exc:
                    with lock:
                        results.append(exc.code)

            threads = [threading.Thread(target=worker) for _ in range(10)]
            for t in threads:
                t.start()
            for t in threads:
                t.join(timeout=30)
            self.assertEqual(results.count('ok'), 3, results)
            self.assertEqual(results.count('AI_LIMIT_EXHAUSTED'), 7, results)

    def test_policy_status_exposes_persistent_limits(self):
        with self._env():
            studio_ai_limits.save_limits({'daily': 4})
            status = llm_adapter.ai_policy_status()
            self.assertEqual(status['persistentLimits']['limits']['daily'], 4)


if __name__ == '__main__':
    unittest.main()

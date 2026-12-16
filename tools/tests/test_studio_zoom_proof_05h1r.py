"""Testes do gate B49.2 (HF-FIRST-05H1R zoom): agregacao, baseline e exit codes.

Nenhum navegador e iniciado aqui: os mecanismos sao substituidos por dublês
controlados. A prova real de zoom continua em
tools/ci_studio_hf05h1_zoom_proof.py, executada separadamente.
"""

import os
import sys
import unittest
from unittest import mock

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import ci_studio_hf05h1_zoom_proof as gate

FATORES = [1.0, 1.25, 1.5, 1.75, 2.0]


def modo(overflow=0, erros=None):
    return {'overflowPx': overflow, 'modos': {}, 'erros': erros or []}


def passo(zoom, modos=None, aplicado=True):
    step = {'zoom': zoom, 'aplicado': aplicado, 'depois': {'dpr': zoom, 'innerWidth': 1424 / zoom}}
    if modos is not None:
        step['modos'] = modos
    return step


def mecanismo(passos, aplicado=True):
    return {'mecanismo': 'dublê', 'aplicado': aplicado, 'passos': passos}


class ZoomAppliedTest(unittest.TestCase):
    """B: baseline neutra nao pode virar falso positivo."""

    def test_fator_neutro_nao_conta_como_zoom(self):
        base = {'dpr': 1.0, 'innerWidth': 1424}
        self.assertFalse(gate.zoom_applied(base, dict(base), 1.0))

    def test_zoom_real_exige_dpr_e_viewport_juntos(self):
        base = {'dpr': 1.0, 'innerWidth': 1424}
        real = {'dpr': 1.5, 'innerWidth': 949}
        self.assertTrue(gate.zoom_applied(base, real, 1.5))

    def test_apenas_dpr_nao_e_zoom_de_pagina(self):
        base = {'dpr': 1.0, 'innerWidth': 1424}
        so_dpr = {'dpr': 1.5, 'innerWidth': 1424}
        self.assertFalse(gate.zoom_applied(base, so_dpr, 1.5))

    def test_apenas_viewport_nao_e_zoom_de_pagina(self):
        base = {'dpr': 1.0, 'innerWidth': 1424}
        so_largura = {'dpr': 1.0, 'innerWidth': 949}
        self.assertFalse(gate.zoom_applied(base, so_largura, 1.5))

    def test_baseline_diferente_de_1440_nao_altera_julgamento(self):
        base = {'dpr': 1.0, 'innerWidth': 1280}
        real = {'dpr': 1.25, 'innerWidth': 1024}
        self.assertTrue(gate.zoom_applied(base, real, 1.25))


class AgregacaoTest(unittest.TestCase):
    """C: agregacao estrita, sem PASS parcial."""

    def test_todos_os_niveis_confirmados_pode_passar(self):
        passos = [passo(f, modo()) for f in FATORES]
        status, metrics, _ = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'PASS')
        self.assertEqual(len(metrics), len(FATORES))

    def test_nenhum_mecanismo_aplicado_e_blocked(self):
        status, metrics, _ = gate.aggregate_status([mecanismo([], aplicado=False)], FATORES)
        self.assertEqual(status, 'BLOCKED')
        self.assertEqual(metrics, {})

    def test_nivel_ausente_nao_e_pass(self):
        passos = [passo(f, modo()) for f in FATORES if f != 1.75]
        status, _, detail = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'BLOCKED')
        self.assertIn('175%', detail)

    def test_varredura_omitida_nao_e_pass(self):
        passos = [passo(f, None) for f in FATORES]
        status, metrics, _ = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'BLOCKED')
        self.assertEqual(metrics, {})

    def test_varredura_repetida_em_100_nao_substitui_niveis(self):
        passos = [passo(1.0, modo()) for _ in FATORES]
        status, _, _ = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'BLOCKED')

    def test_erro_de_modo_reprova_mesmo_com_overflow_zero(self):
        modos = modo()
        modos['erros'] = ['compare: TimeoutError']
        passos = [passo(f, modos) for f in FATORES]
        status, _, detail = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'FAIL')
        self.assertIn('erro', detail)

    def test_overflow_positivo_reprova(self):
        passos = [passo(f, modo(overflow=0)) for f in FATORES]
        passos[-1]['modos'] = modo(overflow=12)
        status, _, detail = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'FAIL')
        self.assertIn('overflow', detail)

    def test_overflow_ausente_reprova(self):
        passos = [passo(f, modo()) for f in FATORES]
        passos[0]['modos'] = {'overflowPx': None, 'modos': {}, 'erros': []}
        status, _, _ = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'FAIL')

    def test_usa_o_primeiro_mecanismo_aplicado(self):
        ruim = mecanismo([passo(f, modo(overflow=5)) for f in FATORES])
        bom = mecanismo([passo(f, modo()) for f in FATORES])
        status, _, _ = gate.aggregate_status([ruim, bom], FATORES)
        self.assertEqual(status, 'FAIL')


class ExitCodeTest(unittest.TestCase):
    """F: exit code coerente com cada estado."""

    def test_contrato_de_exit_codes(self):
        self.assertEqual(gate.EXIT['PASS'], 0)
        self.assertEqual(gate.EXIT['FAIL'], 1)
        self.assertEqual(gate.EXIT['BLOCKED'], 2)
        self.assertEqual(gate.EXIT['ERROR'], 3)

    def test_estados_distintos_nao_colidem(self):
        self.assertEqual(len(set(gate.EXIT.values())), len(gate.EXIT))


class IsolamentoTest(unittest.TestCase):
    """D: identificacao propria e caminhos sob a raiz."""

    def test_reset_report_limpa_entre_execucoes(self):
        gate.note('a', 'b')
        self.assertTrue(gate.report)
        gate.reset_report()
        self.assertEqual(gate.report, [])

    def test_caminhos_ficam_sob_a_raiz(self):
        for caminho in (gate.RUNS, gate.VISUAL, gate.MAIN_ROOT):
            self.assertTrue(os.path.realpath(caminho).startswith(os.path.realpath(gate.MAIN_ROOT)),
                            caminho)

    def test_perfil_temporario_nao_e_perfil_pessoal(self):
        with open(gate.__file__, encoding='utf-8') as fh:
            fonte = fh.read()
        self.assertIn('zoom-proof-', fonte)
        self.assertNotIn('AppData', fonte)


class ImportacaoTest(unittest.TestCase):
    """F14: o modulo precisa importar fora do Windows (CI roda ubuntu-latest)."""

    def test_import_nao_depende_de_wintypes_no_topo(self):
        with open(gate.__file__, encoding='utf-8') as fh:
            fonte = fh.read()
        topo = fonte.split('# ---------------------------------------------------------------- SendInput')[0]
        self.assertNotIn('from ctypes import wintypes', topo)
        self.assertNotIn('WinDLL', topo)

    def test_simula_plataforma_nao_windows(self):
        import importlib
        import subprocess
        codigo = (
            "import sys, types\n"
            "sys.modules['ctypes'] = types.ModuleType('ctypes')\n"
            "sys.modules['ctypes'].Structure = object\n"
            "sys.modules['ctypes'].Union = object\n"
            "sys.modules['ctypes'].POINTER = lambda *a: None\n"
            "sys.modules['ctypes'].c_ulong = int\n"
            "sys.modules['ctypes'].byref = lambda *a: None\n"
            "sys.modules['ctypes'].sizeof = lambda *a: 0\n"
            "sys.modules['ctypes'].WinDLL = None\n"
            "sys.modules['ctypes'].WINFUNCTYPE = None\n"
            "sys.platform = 'linux'\n"
            "import importlib.util\n"
            f"spec = importlib.util.spec_from_file_location('gate_linux', {gate.__file__!r})\n"
            "m = importlib.util.module_from_spec(spec)\n"
            "spec.loader.exec_module(m)\n"
            "assert m.send_input(0x11) == 0\n"
            "assert m.find_hwnd(1) is None\n"
            "assert m.force_foreground(None)['match'] is False\n"
            "print('ok')\n"
        )
        r = subprocess.run([sys.executable, '-c', codigo], capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        self.assertIn('ok', r.stdout)


class MecanismoTest(unittest.TestCase):
    """A/E: mecanismo nao aplicado e falhas de encerramento."""

    def test_send_input_indisponivel_retorna_zero(self):
        with mock.patch.object(gate, 'user32', None):
            self.assertEqual(gate.send_input(gate.VK_CONTROL), 0)

    def test_force_foreground_sem_hwnd_nao_quebra(self):
        resultado = gate.force_foreground(None)
        self.assertFalse(resultado['match'])

    def test_retry_para_quando_nao_e_target_closed(self):
        chamadas = []

        def fake(pw, url, factors, sweep=False):
            chamadas.append(1)
            return {'mecanismo': 'x', 'aplicado': False, 'passos': [],
                    'motivo': 'SendInput retornou 0 e o zoom nao mudou'}

        with mock.patch.object(gate, '_accelerator_once', side_effect=fake):
            resultado = gate.try_chromium_accelerator(None, 'http://x/', FATORES)
        self.assertEqual(len(chamadas), 1)
        self.assertFalse(resultado['aplicado'])

    def test_retry_repete_em_target_closed_e_desiste(self):
        chamadas = []

        def fake(pw, url, factors, sweep=False):
            chamadas.append(1)
            return {'mecanismo': 'x', 'aplicado': False, 'passos': [],
                    'motivo': 'TargetClosedError: closed'}

        with mock.patch.object(gate, '_accelerator_once', side_effect=fake), \
                mock.patch.object(gate.time, 'sleep', return_value=None):
            resultado = gate.try_chromium_accelerator(None, 'http://x/', FATORES)
        self.assertEqual(len(chamadas), 2)
        self.assertIn('2 tentativas', resultado['motivo'])

    def test_retry_repete_em_timeout_de_cdp(self):
        chamadas = []

        def fake(pw, url, factors, sweep=False):
            chamadas.append(1)
            return {'mecanismo': 'x', 'aplicado': False, 'passos': [],
                    'motivo': 'TimeoutError: BrowserType.connect_over_cdp: Timeout 30000ms exceeded.'}

        with mock.patch.object(gate, '_accelerator_once', side_effect=fake), \
                mock.patch.object(gate.time, 'sleep', return_value=None):
            resultado = gate.try_chromium_accelerator(None, 'http://x/', FATORES)
        self.assertEqual(len(chamadas), 2)
        self.assertIn('2 tentativas', resultado['motivo'])

    def test_retry_para_quando_aplica(self):
        chamadas = []

        def fake(pw, url, factors, sweep=False):
            chamadas.append(1)
            return {'mecanismo': 'x', 'aplicado': True, 'passos': []}

        with mock.patch.object(gate, '_accelerator_once', side_effect=fake):
            resultado = gate.try_chromium_accelerator(None, 'http://x/', FATORES)
        self.assertEqual(len(chamadas), 1)
        self.assertTrue(resultado['aplicado'])

    def test_firefox_sem_inicio_registra_motivo(self):
        class PW:
            class firefox:
                @staticmethod
                def launch(**kwargs):
                    raise RuntimeError('Failed to launch the browser process')

        resultado = gate.try_firefox_dppx(PW, 'http://x/', FATORES)
        self.assertFalse(resultado['aplicado'])
        self.assertIn('Firefox nao inicia', resultado['motivo'])


if __name__ == '__main__':
    unittest.main()

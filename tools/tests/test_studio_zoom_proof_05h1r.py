"""Testes do gate B49.2 (HF-FIRST-05H1R zoom): agregacao, baseline e exit codes.

Nenhum navegador e iniciado aqui: os mecanismos sao substituidos por dublês
controlados. A prova real de zoom continua em
tools/ci_studio_hf05h1_zoom_proof.py, executada separadamente.
"""

import builtins
import json
import os
import sys
import tempfile
import types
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

    def test_100_neutro_varrido_e_125_a_200_aplicados_pode_passar(self):
        passos = [passo(1.0, modo())] + [passo(f, modo()) for f in FATORES if f > 1.0]
        status, metrics, _ = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'PASS')
        self.assertIn('100%', metrics)
        self.assertEqual(len(metrics), len(FATORES))

    def test_100_sem_varredura_nao_e_pass(self):
        passos = [passo(f, modo()) for f in FATORES if f > 1.0]
        status, _, detail = gate.aggregate_status([mecanismo(passos)], FATORES)
        self.assertEqual(status, 'BLOCKED')
        self.assertIn('100%', detail)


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


class EstadoNeutroTest(unittest.TestCase):
    """G: 100% e estado neutro confirmado, nao "zoom aplicado"."""

    def test_100_neutro_nao_conta_como_zoom(self):
        base = {'dpr': 1.0, 'innerWidth': 1440}
        self.assertTrue(gate.neutral_ok(base, dict(base)))
        self.assertTrue(gate.state_established(base, dict(base), 1.0))
        self.assertFalse(gate.state_established(base, {'dpr': 1.25, 'innerWidth': 1152}, 1.0))

    def test_125_exige_dpr_e_viewport_juntos(self):
        base = {'dpr': 1.0, 'innerWidth': 1440}
        self.assertTrue(gate.state_established(base, {'dpr': 1.25, 'innerWidth': 1152}, 1.25))
        self.assertFalse(gate.state_established(base, {'dpr': 1.0, 'innerWidth': 1152}, 1.25))
        self.assertFalse(gate.state_established(base, {'dpr': 1.25, 'innerWidth': 1440}, 1.25))

    def test_125_pressiona_duas_vezes_e_mede_contra_a_baseline(self):
        niveis = [1.1, 1.25, 1.5, 1.75, 2.0]
        estado = {'n': 0}
        base = {'dpr': 1.0, 'innerWidth': 1440}

        def reset():
            estado['n'] = 0
            return 1

        def zoom_in():
            estado['n'] = min(estado['n'] + 1, len(niveis))
            return 1

        def medir():
            nivel = 1.0 if estado['n'] == 0 else niveis[estado['n'] - 1]
            return {'dpr': nivel, 'innerWidth': 1440 / nivel}

        after, presses, ok, _ = gate.establish_zoom(reset, zoom_in, medir, base, 1.25, lambda: None)
        self.assertTrue(ok)
        self.assertEqual(presses, 2)
        self.assertAlmostEqual(after['dpr'], 1.25)

    def test_send_input_bloqueado_nao_estabelece_estado(self):
        base = {'dpr': 1.0, 'innerWidth': 1440}
        after, presses, ok, ret = gate.establish_zoom(
            lambda: 0, lambda: 0, lambda: dict(base), base, 1.25, lambda: None)
        self.assertFalse(ok)
        self.assertEqual(presses, 1)
        self.assertEqual(ret, 0)
        self.assertEqual(after, base)

    def test_100_sem_mudanca_estabelece_neutro_sem_pressionar(self):
        base = {'dpr': 1.0, 'innerWidth': 1440}
        after, presses, ok, _ = gate.establish_zoom(
            lambda: 1, lambda: 1, lambda: dict(base), base, 1.0, lambda: None)
        self.assertTrue(ok)
        self.assertEqual(presses, 0)


class DsfNaoEZoomTest(unittest.TestCase):
    """H: DSF nao pode virar PASS mesmo mudando dpr e viewport juntos."""

    def test_dsf_nunca_concorre_a_pass(self):
        class Page:
            def __init__(self, metrics):
                self.metrics = metrics

            def goto(self, *args, **kwargs):
                pass

            def wait_for_timeout(self, *args, **kwargs):
                pass

            def evaluate(self, *args, **kwargs):
                return self.metrics

        class Ctx:
            def __init__(self, metrics):
                self.metrics = metrics

            def new_page(self):
                return Page(self.metrics)

        class Browser:
            def __init__(self, metrics):
                self.metrics = metrics

            def new_context(self, viewport=None):
                return Ctx(self.metrics)

            def close(self):
                pass

        class Chromium:
            @staticmethod
            def launch(args=None):
                factor = 1.0
                for arg in args or []:
                    if arg.startswith('--force-device-scale-factor='):
                        factor = float(arg.split('=', 1)[1])
                return Browser({'dpr': factor, 'innerWidth': 1440 / factor,
                                'innerHeight': 900 / factor, 'docClientW': 1440 / factor})

        class PW:
            chromium = Chromium()

        resultado = gate.try_chromium_dsf(PW, 'http://x/', FATORES)
        self.assertFalse(resultado['aplicado'])
        self.assertTrue(resultado['passos'])
        self.assertTrue(any(p['medidoComoZoom'] for p in resultado['passos']))


class FocoSeguroTest(unittest.TestCase):
    """I: sem foco confirmado, nao injetar entrada na janela ativa do titular."""

    def test_foco_nao_confirmado_nao_envia_entrada(self):
        self.assertFalse(gate.focus_ready(None))
        self.assertFalse(gate.focus_ready({'erro': 'hwnd ausente'}))
        self.assertFalse(gate.focus_ready({'match': False}))
        self.assertTrue(gate.focus_ready({'match': True}))

    def test_foreground_matches_exige_a_janela_alvo(self):
        class U:
            def GetForegroundWindow(self):
                return 77

        with mock.patch.object(gate, 'user32', U()):
            self.assertTrue(gate.foreground_matches(77))
            self.assertFalse(gate.foreground_matches(88))
        with mock.patch.object(gate, 'user32', None):
            self.assertFalse(gate.foreground_matches(77))


class CaminhoBrowsersTest(unittest.TestCase):
    """J: PLAYWRIGHT_BROWSERS_PATH aponta para o diretorio que contem os builds."""

    def test_browsers_termina_em_pw_browsers(self):
        self.assertEqual(os.path.basename(os.path.normpath(gate.BROWSERS)), 'pw-browsers')


class MainErrorTest(unittest.TestCase):
    """K: falha de importacao/servidor vira ERROR (3), com JSON gravado."""

    def _tmp(self):
        base = os.path.join(gate.MAIN_ROOT, '.workspace', 'tmp')
        os.makedirs(base, exist_ok=True)
        return tempfile.TemporaryDirectory(dir=base)

    def test_falha_de_importacao_sai_error(self):
        with self._tmp() as tmp:
            old = (gate.RUNS, gate.VISUAL)
            gate.RUNS, gate.VISUAL = tmp, os.path.join(tmp, 'visual')
            try:
                real_import = builtins.__import__

                def fake_import(name, *args, **kwargs):
                    if name == 'playwright' or name.startswith('playwright.'):
                        raise ImportError('playwright ausente')
                    return real_import(name, *args, **kwargs)

                with mock.patch('builtins.__import__', side_effect=fake_import):
                    code = gate.main(1, [1.0])
                self.assertEqual(code, gate.EXIT['ERROR'])
                with open(os.path.join(tmp, 'zoom-proof.json'), encoding='utf-8') as fh:
                    payload = json.load(fh)
                self.assertEqual(payload['status'], 'ERROR')
                self.assertEqual(payload['exit'], gate.EXIT['ERROR'])
            finally:
                gate.RUNS, gate.VISUAL = old

    def test_falha_do_servidor_sai_error(self):
        with self._tmp() as tmp:
            old = (gate.RUNS, gate.VISUAL)
            gate.RUNS, gate.VISUAL = tmp, os.path.join(tmp, 'visual')
            fake_vs = types.ModuleType('video_studio')

            def boom(*args, **kwargs):
                raise RuntimeError('servidor nao subiu')

            fake_vs.make_server = boom
            fake_pw = types.ModuleType('playwright')
            fake_sync = types.ModuleType('playwright.sync_api')
            fake_sync.sync_playwright = lambda: None
            try:
                with mock.patch.dict(sys.modules, {'video_studio': fake_vs,
                                                   'playwright': fake_pw,
                                                   'playwright.sync_api': fake_sync}):
                    code = gate.main(1, [1.0])
                self.assertEqual(code, gate.EXIT['ERROR'])
            finally:
                gate.RUNS, gate.VISUAL = old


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


class FirefoxNaoEZoomTest(unittest.TestCase):
    """devPixelsPerPx e escala de DPI, nao zoom de pagina: nunca concorre a PASS."""

    def test_preferencia_perfeita_ainda_nao_e_pass(self):
        class Page:
            def __init__(self, metrics):
                self.metrics = metrics

            def goto(self, *args, **kwargs):
                pass

            def wait_for_timeout(self, *args, **kwargs):
                pass

            def evaluate(self, *args, **kwargs):
                return self.metrics

        class Ctx:
            def __init__(self, metrics):
                self.metrics = metrics

            def new_page(self):
                return Page(self.metrics)

        class Browser:
            def __init__(self, metrics):
                self.metrics = metrics

            def new_context(self, viewport=None):
                return Ctx(self.metrics)

            def close(self):
                pass

        class Firefox:
            @staticmethod
            def launch(**kwargs):
                prefs = kwargs.get('firefox_user_prefs') or {}
                pref = float(prefs.get('layout.css.devPixelsPerPx', 1.0))
                return Browser({'dpr': pref, 'innerWidth': 1440 / pref,
                                'innerHeight': 900 / pref, 'docClientW': 1440 / pref})

        class PW:
            firefox = Firefox()

        resultado = gate.try_firefox_dppx(PW, 'http://x/', FATORES)
        self.assertFalse(resultado['aplicado'])
        self.assertFalse(resultado['elegivel'])
        self.assertTrue(any(p['medidoComoZoom'] for p in resultado['passos'] if p['zoom'] > 1.0))
        self.assertIn('escala de DPI', resultado['motivo'])
        status, _, _ = gate.aggregate_status([resultado], FATORES)
        self.assertNotEqual(status, 'PASS')


class ElegibilidadeTest(unittest.TestCase):
    """Mecanismo inelegivel nao concorre a PASS nem declarando-se aplicado."""

    def test_mecanismo_inelegivel_e_ignorado_mesmo_aplicado(self):
        passos = [passo(f, modo()) for f in FATORES]
        ruim = {'mecanismo': 'escala', 'aplicado': True, 'elegivel': False, 'passos': passos}
        status, metrics, _ = gate.aggregate_status([ruim], FATORES)
        self.assertEqual(status, 'BLOCKED')
        self.assertEqual(metrics, {})


class MainPassTest(unittest.TestCase):
    """Caminho positivo controlado: sequencia valida completa -> PASS e exit 0."""

    def test_sequencia_valida_completa_sai_pass(self):
        base = os.path.join(gate.MAIN_ROOT, '.workspace', 'tmp')
        os.makedirs(base, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=base) as tmp:
            old = (gate.RUNS, gate.VISUAL)
            gate.RUNS, gate.VISUAL = tmp, os.path.join(tmp, 'visual')
            passos = [passo(1.0, modo())] + [passo(f, modo()) for f in FATORES if f > 1.0]
            acelerador = {'mecanismo': 'chromium Ctrl+Plus (SendInput)',
                          'aplicado': True, 'passos': passos}
            extensao = {'mecanismo': 'chromium chrome.tabs.setZoom (extensao de prova)',
                        'aplicado': False, 'elegivel': True, 'motivo': 'nao tentado'}
            dsf = {'mecanismo': 'chromium --force-device-scale-factor',
                   'aplicado': False, 'elegivel': False, 'passos': []}
            ff = {'mecanismo': 'firefox layout.css.devPixelsPerPx',
                  'aplicado': False, 'elegivel': False, 'passos': []}

            class Navegador:
                version = '0.0-teste'

                def close(self):
                    pass

            class Tipo:
                @staticmethod
                def launch(args=None, **kwargs):
                    return Navegador()

            class PW:
                chromium = Tipo()
                firefox = Tipo()
                webkit = Tipo()

            class Sync:
                def __enter__(self):
                    return PW()

                def __exit__(self, *args):
                    return False

            class Httpd:
                def serve_forever(self):
                    return None

                def shutdown(self):
                    pass

                def server_close(self):
                    pass

            class Studio:
                def create_project(self, *args, **kwargs):
                    return None

                def create_work(self, *args, **kwargs):
                    return None

                def close(self):
                    pass

            fake_vs = types.ModuleType('video_studio')
            fake_vs.make_server = lambda *a, **k: (Httpd(), Studio())
            fake_pw = types.ModuleType('playwright')
            fake_sync = types.ModuleType('playwright.sync_api')
            fake_sync.sync_playwright = lambda: Sync()
            try:
                with mock.patch.dict(sys.modules, {'video_studio': fake_vs,
                                                   'playwright': fake_pw,
                                                   'playwright.sync_api': fake_sync}), \
                        mock.patch.object(gate, 'try_chromium_accelerator', return_value=acelerador), \
                        mock.patch.object(gate, 'try_chromium_tabs_zoom', return_value=extensao), \
                        mock.patch.object(gate, 'try_chromium_dsf', return_value=dsf), \
                        mock.patch.object(gate, 'try_firefox_dppx', return_value=ff), \
                        mock.patch.object(gate.shutil, 'rmtree'):
                    code = gate.main(1, FATORES)
                self.assertEqual(code, gate.EXIT['PASS'])
                with open(os.path.join(tmp, 'zoom-proof.json'), encoding='utf-8') as fh:
                    payload = json.load(fh)
                self.assertEqual(payload['status'], 'PASS')
                self.assertEqual(payload['exit'], 0)
                self.assertEqual(len(payload['metricas']), len(FATORES))
                self.assertTrue(payload['meta']['runId'])
                run_id = payload['meta']['runId']
                copia = os.path.join(tmp, 'runs', run_id, 'zoom-proof.json')
                self.assertTrue(os.path.isfile(copia))
                with open(copia, encoding='utf-8') as fh:
                    self.assertEqual(json.load(fh)['status'], 'PASS')
                self.assertTrue(os.path.isdir(os.path.join(tmp, 'runs', run_id, 'visual-zoom')))
                bloco = [p for p in payload['passos'] if p['passo'] == 'mecanismos'][0]
                nomes = [a['mecanismo'] for a in bloco['resultado']]
                self.assertIn('chromium chrome.tabs.setZoom (extensao de prova)', nomes)
                self.assertEqual(len(nomes), 4)
            finally:
                gate.RUNS, gate.VISUAL = old


class ResultadoAntigoTest(unittest.TestCase):
    """Resultado de execucao anterior nao sobrevive como se fosse o atual."""

    def _tmp(self):
        base = os.path.join(gate.MAIN_ROOT, '.workspace', 'tmp')
        os.makedirs(base, exist_ok=True)
        return tempfile.TemporaryDirectory(dir=base)

    def test_resultado_anterior_e_removido_antes_de_medir(self):
        with self._tmp() as tmp:
            old = (gate.RUNS, gate.VISUAL)
            gate.RUNS, gate.VISUAL = tmp, os.path.join(tmp, 'visual')
            try:
                caminho = os.path.join(tmp, 'zoom-proof.json')
                with open(caminho, 'w', encoding='utf-8') as fh:
                    json.dump({'status': 'PASS', 'exit': 0}, fh)
                gate.clear_previous_result()
                self.assertFalse(os.path.exists(caminho))
            finally:
                gate.RUNS, gate.VISUAL = old

    def test_limpar_canonico_preserva_arquivo_por_execucao(self):
        with self._tmp() as tmp:
            old = (gate.RUNS, gate.VISUAL)
            gate.RUNS, gate.VISUAL = tmp, os.path.join(tmp, 'visual')
            try:
                antigo = os.path.join(tmp, 'runs', '20260101T000000-1', 'zoom-proof.json')
                os.makedirs(os.path.dirname(antigo), exist_ok=True)
                with open(antigo, 'w', encoding='utf-8') as fh:
                    json.dump({'status': 'PASS', 'exit': 0}, fh)
                with open(os.path.join(tmp, 'zoom-proof.json'), 'w', encoding='utf-8') as fh:
                    json.dump({'status': 'PASS', 'exit': 0}, fh)
                gate.clear_previous_result()
                self.assertTrue(os.path.isfile(antigo))
            finally:
                gate.RUNS, gate.VISUAL = old

    def test_diretorio_de_saida_invalido_sai_error(self):
        with self._tmp() as tmp:
            bloqueio = os.path.join(tmp, 'arquivo')
            with open(bloqueio, 'w', encoding='utf-8') as fh:
                fh.write('x')
            old = (gate.RUNS, gate.VISUAL)
            gate.RUNS, gate.VISUAL = os.path.join(bloqueio, 'sub'), os.path.join(bloqueio, 'vis')
            try:
                code = gate.main(1, [1.0])
                self.assertEqual(code, gate.EXIT['ERROR'])
            finally:
                gate.RUNS, gate.VISUAL = old

    def test_execucao_interrompida_nao_deixa_pass_antigo(self):
        with self._tmp() as tmp:
            old = (gate.RUNS, gate.VISUAL)
            gate.RUNS, gate.VISUAL = tmp, os.path.join(tmp, 'visual')
            try:
                caminho = os.path.join(tmp, 'zoom-proof.json')
                with open(caminho, 'w', encoding='utf-8') as fh:
                    json.dump({'status': 'PASS', 'exit': 0}, fh)
                fake_vs = types.ModuleType('video_studio')

                def boom(*args, **kwargs):
                    raise KeyboardInterrupt()

                fake_vs.make_server = boom
                fake_pw = types.ModuleType('playwright')
                fake_sync = types.ModuleType('playwright.sync_api')
                fake_sync.sync_playwright = lambda: None
                with mock.patch.dict(sys.modules, {'video_studio': fake_vs,
                                                   'playwright': fake_pw,
                                                   'playwright.sync_api': fake_sync}):
                    with self.assertRaises(KeyboardInterrupt):
                        gate.main(1, [1.0])
                self.assertFalse(os.path.exists(caminho))
            finally:
                gate.RUNS, gate.VISUAL = old


class EvidenciaTest(unittest.TestCase):
    """Falha ao gravar a evidencia vira ERROR (3), nunca PASS/FAIL silencioso."""

    def test_falha_ao_gravar_resultado_sai_error(self):
        base = os.path.join(gate.MAIN_ROOT, '.workspace', 'tmp')
        os.makedirs(base, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=base) as tmp:
            # Um diretorio com o nome do arquivo faz open(..., 'w') falhar (OSError).
            os.makedirs(os.path.join(tmp, 'zoom-proof.json'))
            old = (gate.RUNS, gate.VISUAL)
            gate.RUNS, gate.VISUAL = tmp, os.path.join(tmp, 'visual')
            real_import = builtins.__import__

            def fake_import(name, *args, **kwargs):
                if name == 'playwright' or name.startswith('playwright.'):
                    raise ImportError('playwright ausente')
                return real_import(name, *args, **kwargs)

            try:
                with mock.patch('builtins.__import__', side_effect=fake_import):
                    code = gate.main(1, [1.0])
                self.assertEqual(code, gate.EXIT['ERROR'])
                self.assertTrue(os.path.isdir(os.path.join(tmp, 'zoom-proof.json')))
            finally:
                gate.RUNS, gate.VISUAL = old


class TabsZoomExtensaoTest(unittest.TestCase):
    """chrome.tabs.setZoom: zoom de pagina real, sem depender de SendInput.

    A extensao de prova e minima (permissao `tabs`, host 127.0.0.1) e vive em
    tools/zoom-ext. Nenhum teste aqui abre navegador: o contexto e substituido.
    """

    def test_extensao_declarada_como_elegivel(self):
        with mock.patch.object(gate, 'CHROME', os.path.join(gate.ROOT, 'nao-existe', 'chrome.exe')):
            resultado = gate._tabs_zoom_once(None, 'http://127.0.0.1:1/', FATORES)
        self.assertTrue(resultado['elegivel'])
        self.assertFalse(resultado['aplicado'])

    def test_sem_chrome_registra_motivo_sem_excecao(self):
        with mock.patch.object(gate, 'CHROME', os.path.join(gate.ROOT, 'nao-existe', 'chrome.exe')):
            resultado = gate._tabs_zoom_once(None, 'http://127.0.0.1:1/', FATORES)
        self.assertFalse(resultado['aplicado'])
        self.assertIn('chrome ausente', resultado['motivo'])

    def test_sem_manifesto_registra_motivo_sem_excecao(self):
        with mock.patch.object(gate, 'CHROME', sys.executable), \
                mock.patch.object(gate, 'EXT', os.path.join(gate.ROOT, 'nao-existe')):
            resultado = gate._tabs_zoom_once(None, 'http://127.0.0.1:1/', FATORES)
        self.assertFalse(resultado['aplicado'])
        self.assertIn('extensao de prova ausente', resultado['motivo'])

    def test_manifesto_minimo_sem_coleta(self):
        caminho = os.path.join(gate.EXT, 'manifest.json')
        with open(caminho, encoding='utf-8') as fh:
            manifesto = json.load(fh)
        self.assertEqual(manifesto['manifest_version'], 3)
        self.assertEqual(manifesto['permissions'], ['tabs'])
        self.assertEqual(manifesto['host_permissions'], ['http://127.0.0.1/*'])
        self.assertNotIn('content_scripts', manifesto)
        self.assertTrue(os.path.isfile(os.path.join(gate.EXT, manifesto['background']['service_worker'])))

    def test_zoom_aplicado_pela_extensao_pode_passar(self):
        passos = [passo(1.0, modo())] + [passo(f, modo()) for f in FATORES if f > 1.0]
        extensao = {'mecanismo': 'chromium chrome.tabs.setZoom (extensao de prova)',
                    'aplicado': True, 'elegivel': True, 'passos': passos}
        status, metrics, _ = gate.aggregate_status([extensao], FATORES)
        self.assertEqual(status, 'PASS')
        self.assertEqual(len(metrics), len(FATORES))

    def test_extensao_nao_aplicada_nao_vira_pass(self):
        extensao = {'mecanismo': 'chromium chrome.tabs.setZoom (extensao de prova)',
                    'aplicado': False, 'elegivel': True, 'motivo': 'sem chrome'}
        status, metrics, _ = gate.aggregate_status([extensao], FATORES)
        self.assertEqual(status, 'BLOCKED')
        self.assertEqual(metrics, {})

    def test_retry_para_quando_a_extensao_aplica(self):
        aplicado = {'mecanismo': 'chromium chrome.tabs.setZoom (extensao de prova)',
                    'aplicado': True, 'elegivel': True, 'passos': []}
        with mock.patch.object(gate, '_tabs_zoom_once', return_value=aplicado) as falso:
            resultado = gate.try_chromium_tabs_zoom(None, 'http://127.0.0.1:1/', FATORES)
        self.assertTrue(resultado['aplicado'])
        self.assertEqual(falso.call_count, 1)

    def test_retry_nao_repete_motivo_nao_recuperavel(self):
        sem_chrome = {'mecanismo': 'chromium chrome.tabs.setZoom (extensao de prova)',
                      'aplicado': False, 'elegivel': True, 'motivo': 'chrome ausente'}
        with mock.patch.object(gate, '_tabs_zoom_once', return_value=sem_chrome) as falso:
            resultado = gate.try_chromium_tabs_zoom(None, 'http://127.0.0.1:1/', FATORES)
        self.assertFalse(resultado['aplicado'])
        self.assertEqual(falso.call_count, 1)


if __name__ == '__main__':
    unittest.main()

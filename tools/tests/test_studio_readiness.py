"""Testes focados do diagnostico de ambiente do Video Studio (N-001, A-08).

Cobrem apenas a camada de inspecao: parsing de versao, avaliacao de range, shape
do payload de ``check_readiness`` e o fato de que ``advisories`` nunca mudam o
veredito ``ready``. Nenhum render e nenhum servidor HTTP.
"""

from __future__ import annotations

import contextlib
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import bootstrap_ffmpeg  # noqa: E402
import render_local  # noqa: E402
import video_studio  # noqa: E402

WORKTREE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BIN_NAMES = ('ffmpeg.exe', 'ffprobe.exe') if os.name == 'nt' else ('ffmpeg', 'ffprobe')


@contextlib.contextmanager
def sandbox_dir():
    """Diretorio temporario sob <RAIZ>/.workspace, como exige a regra do projeto."""
    base = os.path.join(WORKTREE, '.workspace', 'tmp', 'n001-readiness')
    os.makedirs(base, exist_ok=True)
    path = tempfile.mkdtemp(prefix='case-', dir=base)
    try:
        yield path
    finally:
        shutil.rmtree(path, ignore_errors=True)


def which_sem_ffmpeg(binary):
    if os.path.basename(str(binary)).lower().startswith(('ffmpeg', 'ffprobe')):
        return None
    return shutil.which(binary)


class VersionParsingTest(unittest.TestCase):
    def test_formas_de_versao(self):
        self.assertEqual(video_studio._parse_version('v26.13.1'), (26, 13, 1))
        self.assertEqual(video_studio._parse_version('22.2.0'), (22, 2, 0))
        # A forma curta aparece em engines.node (">=22"); sem ela o range leria como violado.
        self.assertEqual(video_studio._parse_version('22'), (22,))
        self.assertIsNone(video_studio._parse_version('disponivel'))
        self.assertIsNone(video_studio._parse_version(''))

    def test_range_aberto_e_fechado(self):
        self.assertTrue(video_studio._version_in_range((22, 0, 0), '>=22 <25'))
        self.assertTrue(video_studio._version_in_range((24, 22, 1), '>=22 <25'))
        self.assertFalse(video_studio._version_in_range((26, 13, 1), '>=22 <25'))
        self.assertFalse(video_studio._version_in_range((20, 0, 0), '>=22 <25'))
        self.assertTrue(video_studio._version_in_range((26, 13, 1), '>=22'))
        self.assertFalse(video_studio._version_in_range(None, '>=22'))

    def test_range_fora_do_subconjunto_suportado_nao_passa(self):
        # Token sem operador valido e "nao atendido", nunca OK silencioso.
        self.assertFalse(video_studio._version_in_range((22, 0, 0), '22.x'))


class ReadinessPayloadShapeTest(unittest.TestCase):
    def setUp(self):
        self.payload = video_studio.check_readiness(WORKTREE)

    def test_cinco_itens_centrais_na_ordem(self):
        # Contrato existente (test_campaign_studio_e2e): os cinco ids permanecem, na mesma ordem.
        # I-016 (D4): 'bash' pode vir depois deles quando o runtime HyperFrames existe.
        ids = [item['id'] for item in self.payload['items']]
        self.assertEqual(ids[:5], ['python', 'node', 'platformBuild', 'ffmpeg', 'ffprobe'])
        self.assertLessEqual(set(ids[5:]), {'bash'})

    def test_advisories_sao_aditivos_e_autodescritivos(self):
        self.assertIn('advisories', self.payload)
        self.assertIn('advisorySummary', self.payload)
        self.assertEqual(
            {adv['id'] for adv in self.payload['advisories']},
            {'pythonVersion', 'nodeEngines', 'hyperframesRuntime', 'ffmpegPortable',
             'windowsPathBudget'},
        )
        for adv in self.payload['advisories']:
            for key in ('id', 'label', 'ok', 'detail', 'instruction'):
                self.assertIn(key, adv)
            self.assertIsInstance(adv['ok'], bool)
            self.assertTrue(adv['detail'], f"{adv['id']} sem diagnostico")

    def test_ready_nao_e_afetado_por_advisories(self):
        # Advisories informam; o gate continua sendo a conjuncao dos itens centrais.
        fake = [{'id': 'simulado', 'label': 'Simulado', 'ok': False,
                 'detail': 'advisory falso reprovado', 'instruction': 'nada'}]
        with mock.patch.object(sys, 'version_info', (3, 12, 0)), \
                mock.patch.object(sys, 'version', '3.12.0'), \
                mock.patch.object(video_studio, 'REQUIRED_PLATFORM_MODULES', ()), \
                mock.patch.object(video_studio.shutil, 'which',
                                  side_effect=lambda name: name if name in ('node', 'ffmpeg', 'ffprobe') else None), \
                mock.patch.object(video_studio, '_tool_version_safe', return_value='1.0.0'), \
                mock.patch.object(render_local, 'ensure_video_tools'), \
                mock.patch.object(video_studio.render_hyperframes, 'bash_check',
                                  return_value=(True, 'bash disponivel: C:/fake/bash.exe')), \
                mock.patch.object(video_studio, '_environment_advisories', return_value=fake):
            second = video_studio.check_readiness(WORKTREE)
        self.assertTrue(second['ready'])
        self.assertTrue(all(i['ok'] for i in second['items']), second['items'])
        self.assertEqual(second['advisorySummary'], ['Simulado: advisory falso reprovado'])
        self.assertIn('Simulado: advisory falso reprovado', second['summary'])

    def test_comandos_recomendados_cobrem_onboarding(self):
        cmds = self.payload['recommendedCommands']
        for key in ('check', 'prepare', 'start', 'installHyperFrames', 'doctor'):
            self.assertIn(key, cmds)
        self.assertIn('npm install', cmds['installHyperFrames'])

    def test_item_python_reflete_o_piso_do_ci(self):
        item = next(i for i in self.payload['items'] if i['id'] == 'python')
        self.assertEqual(item['ok'], sys.version_info[:3] >= video_studio.MIN_PYTHON)
        self.assertIn('3.12', item['detail'])

    def test_leitura_de_engines_veio_dos_package_json(self):
        ranges = video_studio._read_node_ranges(WORKTREE)
        self.assertIn('platform/package.json', ranges)
        self.assertIn('renderers/hyperframes/package.json', ranges)
        for spec in ranges.values():
            self.assertTrue(spec.startswith('>='), spec)


class PythonFloorTest(unittest.TestCase):
    def test_versao_abaixo_do_piso_fala_e_orienta(self):
        real = sys.version_info
        # check_readiness so faz slice [:3]; uma tupla comum substitui sys.version_info.
        with mock.patch.object(sys, 'version_info', (3, 10, 14)), \
                mock.patch.object(sys, 'version', '3.10.14 (mock, default, Nov  1 2026)'):
            payload = video_studio.check_readiness(WORKTREE)
        item = next(i for i in payload['items'] if i['id'] == 'python')
        self.assertFalse(item['ok'])
        self.assertTrue(item['instruction'])
        self.assertIn('3.12', item['detail'])
        adv = next(a for a in payload['advisories'] if a['id'] == 'pythonVersion')
        self.assertFalse(adv['ok'])
        self.assertGreaterEqual(real[:2], (3, 8))  # sanidade: o teste nao pressupoe SO antigo


class MainRootFfmpegTest(unittest.TestCase):
    """A correcao de A-08: em worktree, o FFmpeg portatil mora na raiz principal."""

    def setUp(self):
        self._path_backup = os.environ.get('PATH', '')
        self.addCleanup(os.environ.__setitem__, 'PATH', self._path_backup)

    def test_encontra_binarios_da_raiz_principal(self):
        with sandbox_dir() as tmp:
            main_root = os.path.join(tmp, 'main')
            tools = bootstrap_ffmpeg._tools_dir(main_root)
            os.makedirs(tools)
            for name in BIN_NAMES:
                with open(os.path.join(tools, name), 'w', encoding='utf-8') as handle:
                    handle.write('#!/bin/sh\n')
            worktree = os.path.join(main_root, '.workspace', 'worktrees', 'tarefa')
            os.makedirs(worktree)

            with mock.patch.object(render_local.shutil, 'which', side_effect=which_sem_ffmpeg), \
                    mock.patch.object(bootstrap_ffmpeg, '_resolve_main_root',
                                      return_value=main_root):
                render_local.ensure_video_tools(worktree)

            self.assertTrue(os.environ['PATH'].startswith(tools),
                            'PATH deveria receber o ffmpeg portatil da raiz principal')

    def test_ausencia_continua_falando_alto(self):
        with sandbox_dir() as tmp:
            with mock.patch.object(render_local.shutil, 'which', side_effect=which_sem_ffmpeg), \
                    mock.patch.object(bootstrap_ffmpeg, '_resolve_main_root', return_value=tmp):
                with self.assertRaises(render_local.build_video.DeliveryError) as ctx:
                    render_local.ensure_video_tools(os.path.join(tmp, 'worktree'))
        self.assertIn('bootstrap_ffmpeg', str(ctx.exception))


class ReadinessBashTest(unittest.TestCase):
    """I-016 (D4): o check de ambiente precisa refletir o bash exigido pelo HyperFrames."""

    HF_DIR = os.path.join('renderers', 'hyperframes', 'node_modules', 'hyperframes')

    def _check(self, bash_ok, runtime_present=True):
        real_isdir = os.path.isdir

        hf_suffix = self.HF_DIR.replace('\\', '/')

        def fake_isdir(path):
            # Normaliza os dois lados: no CI Linux o runtime existe de fato e o
            # separador do caminho recebido nao e o mesmo do padrao.
            if str(path).replace('\\', '/').endswith(hf_suffix):
                return runtime_present
            return real_isdir(path)

        with mock.patch.object(sys, 'version_info', (3, 12, 0)), \
                mock.patch.object(sys, 'version', '3.12.0'), \
                mock.patch.object(video_studio, 'REQUIRED_PLATFORM_MODULES', ()), \
                mock.patch.object(video_studio.shutil, 'which',
                                  side_effect=lambda name: name if name in ('node', 'ffmpeg', 'ffprobe') else None), \
                mock.patch.object(video_studio, '_tool_version_safe', return_value='1.0.0'), \
                mock.patch.object(render_local, 'ensure_video_tools'), \
                mock.patch.object(video_studio.render_hyperframes, 'bash_check',
                                  return_value=(bash_ok, 'bash do Git ausente: teste' if not bash_ok else 'ok')), \
                mock.patch.object(video_studio.os.path, 'isdir', side_effect=fake_isdir):
            return video_studio.check_readiness(WORKTREE)

    def test_bash_reprovado_derruba_o_ready(self):
        payload = self._check(bash_ok=False)
        item = next(i for i in payload['items'] if i['id'] == 'bash')
        self.assertFalse(item['ok'])
        self.assertTrue(item['instruction'])
        self.assertFalse(payload['ready'])
        self.assertIn('Git Bash', payload['summary'])

    def test_bash_aprovado_mantem_o_ready(self):
        payload = self._check(bash_ok=True)
        item = next(i for i in payload['items'] if i['id'] == 'bash')
        self.assertTrue(item['ok'])
        self.assertIsNone(item['instruction'])
        self.assertTrue(payload['ready'])

    def test_sem_runtime_hyperframes_nao_exige_bash(self):
        payload = self._check(bash_ok=False, runtime_present=False)
        self.assertNotIn('bash', [i['id'] for i in payload['items']])
        self.assertTrue(payload['ready'])


if __name__ == '__main__':
    unittest.main()

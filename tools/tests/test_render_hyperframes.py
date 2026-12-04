import json
import os
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import render_hyperframes


REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class HyperframesDiagnosticTest(unittest.TestCase):
    def setUp(self):
        tmp_base = os.path.join(REPO_ROOT, '.workspace', 'tmp')
        os.makedirs(tmp_base, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix='hf-diag-test-', dir=tmp_base)
        self.root = self.temp.name
        os.makedirs(os.path.join(self.root, '.workspace'))
        self.env = mock.patch.dict(os.environ, {}, clear=False)
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.temp.cleanup()

    def test_accepts_missing_file_inside_workspace(self):
        target = os.path.join(self.root, '.workspace', 'logs', 'diag.log')
        os.environ['HF005_DIAG'] = target
        self.assertEqual(render_hyperframes.diagnostic_path(self.root), os.path.realpath(target))

    def test_rejects_relative_outside_and_non_file_paths(self):
        cases = [
            'diag.log',
            os.path.join(self.root, 'diag.log'),
            os.path.join(self.root, '..', 'diag.log'),
            os.path.join(self.root, '.workspace'),
        ]
        for target in cases:
            with self.subTest(target=target):
                os.environ['HF005_DIAG'] = target
                with self.assertRaises(render_hyperframes.render_local.InputFileError):
                    render_hyperframes.diagnostic_path(self.root)

    @unittest.skipUnless(hasattr(os, 'symlink'), 'symlink indisponivel')
    def test_rejects_symlink_escape(self):
        outside = os.path.join(self.root, '..', os.path.basename(self.root) + '-outside.log')
        link = os.path.join(self.root, '.workspace', 'diag.log')
        try:
            os.symlink(outside, link)
        except OSError as exc:
            self.skipTest(f'symlink nao permitido: {exc}')
        os.environ['HF005_DIAG'] = link
        with self.assertRaises(render_hyperframes.render_local.InputFileError):
            render_hyperframes.diagnostic_path(self.root)

    def test_run_adapter_rejects_unsafe_diagnostic_before_spawn(self):
        os.environ['HF005_DIAG'] = os.path.join(REPO_ROOT, '..', 'hf005-diag-escape.log')
        args = SimpleNamespace(quality='draft', native_project=None, still=False, skip_render=True)
        with mock.patch.object(render_hyperframes.subprocess, 'run') as run:
            with self.assertRaises(render_hyperframes.render_local.InputFileError):
                render_hyperframes.run_adapter(
                    REPO_ROOT, args, 'profile.json', self.root, None, 'marca-salao')
        run.assert_not_called()

    def test_checkpoints_do_not_duplicate_paths_or_adapter_stdout(self):
        target = os.path.join(self.root, '.workspace', 'diag.log')
        os.environ['HF005_DIAG'] = target
        args = SimpleNamespace(quality='draft', native_project=None, still=False, skip_render=True)
        result = SimpleNamespace(returncode=0, stdout='{"ok":true}', stderr='')
        with mock.patch.object(render_hyperframes, '_resolve_bash', return_value='bash'), \
             mock.patch.object(render_hyperframes.subprocess, 'check_output', return_value=''), \
             mock.patch.object(render_hyperframes.subprocess, 'run', return_value=result):
            render_hyperframes.run_adapter(
                REPO_ROOT, args, 'profile.json', self.root, None, 'marca-salao')
        with open(target, encoding='utf-8') as handle:
            checkpoints = handle.read()
        self.assertIn('PY_ADAPTER_RETURNED rc=0', checkpoints)
        self.assertNotIn('PY_ADAPTER_STDOUT', checkpoints)
        self.assertNotIn('wrapper=', checkpoints)
        self.assertNotIn('{"ok":true}', checkpoints)


class RendererVersionTest(unittest.TestCase):
    """HF-006 G4: o manifesto de entrega registra a versao real do runtime."""

    def test_versao_reflete_runtime_instalado(self):
        pkg = os.path.join(REPO_ROOT, 'renderers', 'hyperframes', 'node_modules',
                           'hyperframes', 'package.json')
        if not os.path.isfile(pkg):
            raise unittest.SkipTest('runtime HyperFrames nao instalado nesta estacao')
        with open(pkg, 'r', encoding='utf-8') as handle:
            installed = json.load(handle)['version']
        self.assertEqual(render_hyperframes.renderer_version(REPO_ROOT), installed)


class BashResolutionTest(unittest.TestCase):
    """I-015: sem bash o adaptador estourava FileNotFoundError opaco."""

    def test_candidates_derivam_do_git_do_path(self):
        # I-016: a derivacao a partir do `git` do PATH so existe no Windows; o
        # `os.name` e forcado para exercitar esse ramo em qualquer runner.
        fake_git = os.path.join(os.sep, 'fake', 'git', 'cmd', 'git.exe')
        with mock.patch.object(render_hyperframes.shutil, 'which', side_effect=lambda name: fake_git if name == 'git' else None), \
                mock.patch.object(render_hyperframes.os, 'name', 'nt'):
            candidates = render_hyperframes._bash_candidates()
        git_dir = os.path.dirname(os.path.dirname(os.path.realpath(fake_git)))
        self.assertIn(os.path.join(git_dir, 'bin', 'bash.exe'), candidates)
        self.assertIn(os.path.join(git_dir, 'usr', 'bin', 'bash.exe'), candidates)

    def test_no_linux_nao_inventa_caminho_de_git_bash(self):
        # I-016: fora do Windows os candidatos derivados do Git nao se aplicam.
        env = dict(render_hyperframes.os.environ)
        env.pop('BASH', None)
        with mock.patch.object(render_hyperframes.shutil, 'which', side_effect=lambda name: '/usr/bin/git' if name == 'git' else None), \
                mock.patch.object(render_hyperframes.os, 'name', 'posix'), \
                mock.patch.dict(render_hyperframes.os.environ, env, clear=True):
            candidates = render_hyperframes._bash_candidates()
        self.assertEqual(candidates, [])

    def test_sem_bash_erra_com_causa_clara(self):
        with mock.patch.object(render_hyperframes, '_bash_candidates', return_value=[]), \
                mock.patch.object(render_hyperframes.shutil, 'which', return_value=None):
            with self.assertRaises(render_hyperframes.render_local.InputFileError) as ctx:
                render_hyperframes._resolve_bash()
        self.assertIn('bash', str(ctx.exception))

    def test_bash_check_nao_levanta_excecao(self):
        with mock.patch.object(render_hyperframes, '_bash_candidates', return_value=[]), \
                mock.patch.object(render_hyperframes.shutil, 'which', return_value=None):
            ok, detail = render_hyperframes.bash_check()
        self.assertFalse(ok)
        self.assertIn('bash', detail)


if __name__ == '__main__':
    unittest.main()

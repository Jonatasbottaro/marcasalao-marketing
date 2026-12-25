import contextlib
import io
import json
import os
import re
import shutil
import subprocess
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


class EnvShNativeTempTest(unittest.TestCase):
    """I-016F: processos nativos (Node/Chrome) nao resolvem caminhos MSYS (/c/...).

    O env.sh commitado exporta TEMP em forma POSIX; o MSYS2 converte a variavel
    ao spawnar o node nativo. Este teste fixa o invariante de que o TEMP chega
    ao node em forma Windows e o mkdtemp do perfil funciona — sem precisar de
    conversao manual via cygpath no env.sh.
    """

    def test_temp_chega_ao_node_em_forma_nativa(self):
        if os.name != 'nt':
            raise unittest.SkipTest('conversao MSYS so se aplica no Windows')
        runtime = os.path.join(REPO_ROOT, 'renderers', 'hyperframes',
                               'node_modules', 'hyperframes')
        if not os.path.isdir(runtime):
            raise unittest.SkipTest('runtime HyperFrames nao instalado nesta estacao')
        try:
            bash = render_hyperframes._resolve_bash()
        except render_hyperframes.render_local.InputFileError as exc:
            raise unittest.SkipTest(f'bash indisponivel: {exc}')
        if not shutil.which('node'):
            raise unittest.SkipTest('node indisponivel no PATH')
        node_script = (
            'const fs=require("fs"),os=require("os");'
            'const d=fs.mkdtempSync(os.tmpdir()+"/i016f-probe-");'
            'fs.rmdirSync(d);'
            'console.log(JSON.stringify({temp:process.env.TEMP,tmpdir:os.tmpdir()}))'
        )
        script = ("source renderers/hyperframes/config/env.sh && node -e '"
                  + node_script + "'")
        result = subprocess.run([bash, '-c', script], cwd=REPO_ROOT,
                                capture_output=True, text=True, timeout=120)
        self.assertEqual(result.returncode, 0,
                         f'env.sh/node falhou: {result.stderr[-800:]}')
        payload = json.loads(result.stdout.strip().splitlines()[-1])
        self.assertRegex(payload['temp'], r'^[A-Za-z]:[\\/]')
        self.assertRegex(payload['tmpdir'], r'^[A-Za-z]:[\\/]')


class SkipCheckPropagationTest(unittest.TestCase):
    """AUD-01.3: --skip-check e opt-in explicito, nao ha fallback automatico.

    Todos os subprocessos sao simulados; nenhum render, check ou navegador e
    iniciado. O adaptador real so e lido como fonte para garantir que os
    controles locais obrigatorios (guardrails, allowlist de hash nativo, guarda
    de rede e rehash pos-render) continuam antes/depois do check.
    """

    def setUp(self):
        tmp_base = os.path.join(REPO_ROOT, '.workspace', 'tmp')
        os.makedirs(tmp_base, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix='hf-skip-check-test-', dir=tmp_base)
        self.root = self.temp.name
        os.makedirs(os.path.join(self.root, '.workspace', 'tmp'), exist_ok=True)
        wrapper = os.path.join(self.root, 'renderers', 'hyperframes', 'scripts', 'hf-adapter.sh')
        os.makedirs(os.path.dirname(wrapper), exist_ok=True)
        with open(wrapper, 'w', encoding='utf-8') as handle:
            handle.write('#!/usr/bin/env bash\n')
        self.env = mock.patch.dict(os.environ, {}, clear=False)
        self.env.start()
        os.environ.pop('HF005_DIAG', None)
        os.environ.pop('HYPERFRAMES_TASK', None)

    def tearDown(self):
        self.env.stop()
        self.temp.cleanup()

    def _main_argv(self, *extra):
        return [
            '--input', os.path.join(self.root, 'pedido.video-request.json'),
            '--root', self.root,
            '--tenant', 'marca-salao',
            *extra,
        ]

    def _run_main(self, argv, adapter_result):
        profile = {'profileId': 'facebook-reels-video', 'status': 'compiled'}
        request = {'id': 'pedido-teste', 'project': 'manifest.json'}
        with mock.patch.object(render_hyperframes, 'load_request', return_value=request), \
             mock.patch.object(render_hyperframes, 'resolve_tenant', return_value='marca-salao'), \
             mock.patch.object(
                 render_hyperframes.produce_video, 'run_bridge_video_request',
                 return_value={'ok': True, 'profiles': [profile]}), \
             mock.patch.object(render_hyperframes, '_resolve_bash', return_value='bash'), \
             mock.patch.object(render_hyperframes.subprocess, 'check_output', return_value=''), \
             mock.patch.object(
                 render_hyperframes.subprocess, 'run', return_value=adapter_result) as run_mock, \
             contextlib.redirect_stdout(io.StringIO()) as out:
            rc = render_hyperframes.main(argv)
        return rc, out.getvalue(), run_mock

    def test_comportamento_padrao_omite_skip_check(self):
        result = SimpleNamespace(returncode=0, stdout='{"ok":true}', stderr='')
        rc, output, run_mock = self._run_main(self._main_argv(), result)
        self.assertEqual(rc, 0, output)
        self.assertEqual(run_mock.call_count, 1)
        cmd = run_mock.call_args.args[0]
        self.assertNotIn('--skip-check', cmd, 'sem flag explicita, o wrapper nunca envia --skip-check')
        self.assertIn('--quality', cmd)
        self.assertIn('draft', cmd)

    def test_propagacao_explicita_envia_skip_check_uma_unica_vez(self):
        result = SimpleNamespace(returncode=0, stdout='{"ok":true}', stderr='')
        rc, output, run_mock = self._run_main(
            self._main_argv('--skip-check', '--skip-render'), result)
        self.assertEqual(rc, 0, output)
        self.assertEqual(run_mock.call_count, 1)
        cmd = run_mock.call_args.args[0]
        self.assertEqual(cmd.count('--skip-check'), 1)
        self.assertIn('--skip-render', cmd)

    def test_falha_do_check_nao_aciona_skip_check_automaticamente(self):
        failure = SimpleNamespace(
            returncode=4,
            stdout=json.dumps({
                'ok': False,
                'failureCode': 'HF_CHECK_FAILED',
                'exitCode': 4,
                'detail': '[hf-network-guard] bloqueado: accounts.google.com:443',
            }),
            stderr='',
        )
        rc, output, run_mock = self._run_main(self._main_argv(), failure)
        self.assertEqual(rc, 1)
        payload = json.loads(output)
        self.assertEqual(payload['failureCode'], 'HF_CHECK_FAILED')
        self.assertEqual(payload['adapterExitCode'], 4)
        self.assertEqual(run_mock.call_count, 1, 'nao ha segunda tentativa automatica com --skip-check')
        cmd = run_mock.call_args.args[0]
        self.assertNotIn('--skip-check', cmd)

    def test_erro_do_motor_com_skip_check_explicito_permanece_falha(self):
        engine_failure = SimpleNamespace(
            returncode=5,
            stdout=json.dumps({
                'ok': False,
                'failureCode': 'HF_RENDER_FAILED',
                'exitCode': 2,
                'detail': 'render nativo falhou',
            }),
            stderr='engine stderr',
        )
        rc, output, run_mock = self._run_main(self._main_argv('--skip-check'), engine_failure)
        self.assertEqual(rc, 1)
        payload = json.loads(output)
        self.assertEqual(payload['failureCode'], 'HF_RENDER_FAILED')
        self.assertEqual(payload['adapterExitCode'], 5)
        self.assertIn('engine stderr', payload['adapterStderr'])
        self.assertEqual(run_mock.call_count, 1)
        cmd = run_mock.call_args.args[0]
        self.assertEqual(cmd.count('--skip-check'), 1, 'o erro do motor nao dispara outra tentativa')

    def test_resposta_invalida_do_adaptador_nao_vira_sucesso(self):
        invalid = SimpleNamespace(returncode=4, stdout='nao-e-json', stderr='falha')
        rc, output, run_mock = self._run_main(self._main_argv(), invalid)
        self.assertEqual(rc, 1)
        payload = json.loads(output)
        self.assertEqual(payload['failureCode'], 'ADAPTER_FAILED')
        self.assertEqual(payload['adapterExitCode'], 4)
        self.assertEqual(run_mock.call_count, 1)
        self.assertNotIn('--skip-check', run_mock.call_args.args[0])

    def test_skip_check_preserva_controles_locais_obrigatorios(self):
        adapter_path = os.path.join(
            REPO_ROOT, 'renderers', 'hyperframes', 'adapter', 'hf_adapter.mjs')
        with open(adapter_path, encoding='utf-8') as handle:
            adapter = handle.read()
        wrapper_path = os.path.join(REPO_ROOT, 'tools', 'render_hyperframes.py')
        with open(wrapper_path, encoding='utf-8') as handle:
            wrapper = handle.read()

        self.assertIn('skipCheck: false', adapter, 'skip-check e opt-in, nunca padrao')
        self.assertNotIn('skipCheck: true', adapter)
        # A guarda de rede so e dispensada quando check E render sao pulados;
        # --skip-check sozinho em render/still continua exigindo preload e env restrita.
        self.assertIn(
            'if ((!args.skipCheck || !args.skipRender) && !existsSync(NETWORK_GUARD_PRELOAD))',
            adapter,
        )
        self.assertIn(
            'if ((!args.skipCheck || !args.skipRender) && !networkRestricted())',
            adapter,
        )
        self.assertIn('validateGuardrails(tenant, profile.plan.beats)', adapter)
        self.assertIn('if (composed.nativeProject && !validateNativeProjectHash(tenant, composed.projectHash))', adapter)
        self.assertIn('if (!args.skipCheck) {', adapter)
        self.assertIn("'check'", adapter)
        self.assertIn('HF_CHECK_FAILED', adapter)
        guardrails_pos = adapter.index('validateGuardrails(tenant, profile.plan.beats)')
        allowlist_pos = adapter.index('validateNativeProjectHash(tenant, composed.projectHash)')
        skip_check_pos = adapter.index('if (!args.skipCheck) {')
        check_pos = adapter.index("runCommand(HF_CLI, ['check']")
        self.assertLess(guardrails_pos, skip_check_pos, 'guardrails rodam mesmo com --skip-check')
        self.assertLess(allowlist_pos, skip_check_pos, 'allowlist nativa roda mesmo com --skip-check')
        self.assertLess(skip_check_pos, check_pos)
        unchanged_calls = re.findall(
            r'(?m)^\s*verifyNativeProjectUnchanged\(composed\)\s*$', adapter)
        self.assertEqual(len(unchanged_calls), 3, 'skip-render, still e render revalidam o projeto nativo')

        self.assertIn("parser.add_argument('--skip-check', action='store_true'", wrapper)
        self.assertEqual(wrapper.count("cmd.append('--skip-check')"), 1)
        self.assertEqual(wrapper.count("getattr(args, 'skip_check', False)"), 1)
        export_block = wrapper[wrapper.index('def export_delivery'):wrapper.index('def main(')]
        self.assertNotIn('--skip-check', export_block, 'helper de exportacao/entrega nao injeta skip-check')
        self.assertNotIn('skip_check', export_block)

    def test_propagacao_explicita_de_variables_file(self):
        result = SimpleNamespace(returncode=0, stdout='{"ok":true}', stderr='')
        vars_path = os.path.join(self.temp.name, 'vars.json')
        with open(vars_path, 'w', encoding='utf-8') as handle:
            json.dump({'demo-titulo': 'Agenda organizada'}, handle)
        rc, output, run_mock = self._run_main(
            self._main_argv('--variables-file', vars_path, '--skip-render'), result)
        self.assertEqual(rc, 0, output)
        cmd = run_mock.call_args.args[0]
        self.assertIn('--variables-file', cmd)
        self.assertEqual(cmd[cmd.index('--variables-file') + 1], vars_path)

    def test_propagacao_explicita_de_media_bindings(self):
        result = SimpleNamespace(returncode=0, stdout='{"ok":true}', stderr='')
        bindings_path = os.path.join(self.temp.name, 'bindings.json')
        with open(bindings_path, 'w', encoding='utf-8') as handle:
            json.dump([{'slotId': 'captura-principal', 'path': '.workspace/tmp/a.png', 'required': True}], handle)
        rc, output, run_mock = self._run_main(
            self._main_argv('--media-bindings', bindings_path, '--skip-render'), result)
        self.assertEqual(rc, 0, output)
        cmd = run_mock.call_args.args[0]
        self.assertIn('--media-bindings', cmd)
        self.assertEqual(cmd[cmd.index('--media-bindings') + 1], bindings_path)


if __name__ == '__main__':
    unittest.main()

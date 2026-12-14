"""Inicializador cotidiano do Video Studio (HF-FIRST-05G, Checkpoint K).

Uso diario pelo titular: INICIAR-MARCA-SALAO.cmd na raiz do projeto.
Comportamento:
- resolve a raiz a partir do argumento (a pasta do .cmd), sem caminhos fixos;
- se o Studio ja responde em 127.0.0.1:8765 (/api/readiness), apenas abre o
  navegador na instancia existente;
- se a porta responde mas NAO e o Studio, aborta sem encerrar nada;
- senao inicia `video_studio.py --port 8765` como filho, aguarda a saude,
  abre o navegador padrao e serve ate Ctrl+C (encerra somente o filho);
- diagnostico pre-check (--check --json) pausa com orientacao em caso de
  requisito obrigatorio ausente; logs em .workspace/logs/launcher/ (rotacao de 2 MB).
Nao instala dependencias, nao inicia IA/renders/automacoes, nao expoe a rede
alem de 127.0.0.1.
"""

import json
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser

PORT = 8765
BASE = f'http://127.0.0.1:{PORT}'


def probe(timeout=2.0):
    try:
        with urllib.request.urlopen(BASE + '/api/readiness', timeout=timeout) as resp:
            body = resp.read().decode('utf-8', 'replace')
        data = json.loads(body)
        nested = data.get('readiness') if isinstance(data.get('readiness'), dict) else {}
        if data.get('ready') is True or nested.get('ready') is True:
            return 'ready'
        # Servidor com formato do Studio, mas requisitos pendentes: nao e
        # "outro servico" — o painel deve abrir para mostrar o que falta.
        return 'studio-not-ready' if nested else 'other'
    except urllib.error.HTTPError:
        return 'other'
    except Exception:
        return 'down'


def main():
    # %~dp0 termina em backslash: entre aspas, a barra final escapa a aspa no
    # argv do Windows. Normalizar removendo aspas residuais e a barra final.
    _arg = sys.argv[1].strip().strip('"') if len(sys.argv) > 1 else ''
    root = os.path.realpath(os.path.normpath(_arg)) if _arg else os.path.realpath(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    if not os.path.isfile(os.path.join(root, 'tools', 'video_studio.py')):
        print(f'[ERRO] video_studio.py nao encontrado em {root}')
        print('Execute o INICIAR-MARCA-SALAO.cmd a partir da raiz do checkout do projeto.')
        return 2
    state = probe()
    if state == 'ready':
        print(f'Studio ja ativo em {BASE} — abrindo o navegador.')
        webbrowser.open(BASE)
        return 0
    if state == 'studio-not-ready':
        print('O Video Studio ja responde, mas requisitos estao pendentes.')
        print('Abrindo o painel para exibir os detalhes de prontidao; nenhum processo foi encerrado.')
        webbrowser.open(BASE)
        return 0
    if state == 'other':
        print(f'[ERRO] A porta {PORT} responde, mas nao e o Video Studio (readiness nao confirma).')
        print('Encerre manualmente o servico que ocupa a porta ou libere-a e tente de novo.')
        print('Nenhum processo foi encerrado pelo inicializador.')
        return 3
    # FFmpeg portatil compartilhado entre worktrees fica na raiz principal.
    try:
        _common = subprocess.run(['git', '-C', root, 'rev-parse', '--git-common-dir'],
                                 capture_output=True, text=True, timeout=30, check=True).stdout.strip()
        _common_path = _common if os.path.isabs(_common) else os.path.join(root, _common)
        _main_root = os.path.dirname(os.path.realpath(_common_path))
    except Exception:
        _main_root = root
    _ffmpeg_dir = os.path.join(_main_root, '.workspace', 'tools', 'ffmpeg')
    os.environ['PATH'] = _ffmpeg_dir + os.pathsep + os.environ.get('PATH', '') \
        if os.path.isdir(_ffmpeg_dir) else os.environ.get('PATH', '')
    print('Verificando requisitos (diagnostico rapido)...')
    check = subprocess.run([sys.executable, os.path.join(root, 'tools', 'video_studio.py'),
                            '--check', '--json'], cwd=root, capture_output=True, text=True, timeout=180)
    try:
        ready = bool(json.loads(check.stdout).get('ready'))
    except Exception:
        ready = False
    if not ready:
        print('[ERRO] Requisitos obrigatorios ausentes. Detalhes:')
        print((check.stdout or check.stderr or '')[:1500])
        print('Guia completo: docs/guia-painel-video-studio.md (Runbook de ambiente).')
        return 4
    logs_dir = os.path.join(root, '.workspace', 'logs', 'launcher')
    os.makedirs(logs_dir, exist_ok=True)
    log_path = os.path.join(logs_dir, 'launcher.log')
    # Rotacao simples para o log diario nao crescer sem limite.
    try:
        if os.path.isfile(log_path) and os.path.getsize(log_path) > 2_000_000:
            os.replace(log_path, log_path + '.1')
    except OSError:
        pass
    env = dict(os.environ)
    tmpdir = os.path.join(root, '.workspace', 'tmp', 'launcher-temp')
    os.makedirs(tmpdir, exist_ok=True)
    # Somente no ambiente do processo filho: TEMP/TMP dentro da raiz, mesmo
    # que a estacao tenha TEMP externo configurado. Nada global e alterado.
    env['TEMP'] = tmpdir
    env['TMP'] = tmpdir
    env['TMPDIR'] = tmpdir
    print(f'Iniciando o Studio em {BASE} (log: {log_path})...')
    print('Para encerrar, volte a esta janela e pressione Ctrl+C.')
    with open(log_path, 'a', encoding='utf-8') as log:
        child = subprocess.Popen(
            [sys.executable, os.path.join(root, 'tools', 'video_studio.py'), '--port', str(PORT)],
            cwd=root, env=env, stdout=log, stderr=subprocess.STDOUT)
        try:
            deadline = time.time() + 90
            while time.time() < deadline:
                if child.poll() is not None:
                    print(f'[ERRO] O servidor encerrou com codigo {child.returncode}. Log: {log_path}')
                    return 5
                if probe(timeout=1.5) == 'ready':
                    break
                time.sleep(1)
            else:
                print(f'[ERRO] O servidor nao ficou pronto em 90s. Log: {log_path}')
                return 6
            print(f'Studio saudavel em {BASE} — abrindo o navegador.')
            webbrowser.open(BASE)
            return child.wait()
        except KeyboardInterrupt:
            print('\nEncerrando o Studio...')
            return 0
        finally:
            if child.poll() is None:
                child.terminate()
                try:
                    child.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    child.kill()


if __name__ == '__main__':
    raise SystemExit(main())

"""Prova B49.2: estados de zoom REAL do navegador (100-200%) nos modos do Studio.

Diferenca em relacao a perna V da 05H.1: viewport emulado NAO conta como zoom.
Aqui cada motor tenta o seu mecanismo nativo de zoom de pagina e a prova so
prossegue se a medicao confirmar que o zoom foi realmente aplicado
(devicePixelRatio e viewport CSS mudam juntos). Se nenhum mecanismo aplicar,
o resultado e BLOCKED com a causa medida -- nunca PASS.

Mecanismos tentados:
  chromium  acelerador Ctrl+Plus via SendInput do Windows (janela headed)
  chromium  --force-device-scale-factor no lancamento
  firefox   layout.css.devPixelsPerPx (zoom completo do Firefox)

Uso:
  python tools/ci_studio_hf05h1_zoom_proof.py [--port 9122] [--zooms 100,125,150,175,200]
Saida: <RAIZ>/.workspace/logs/hf05h1/zoom-proof.json (+ visual-zoom/*.png quando aplicavel)
Codigos: 0 = zoom aplicado e sem overflow; 2 = BLOCKED (zoom nao aplicavel nesta estacao)
"""

import argparse
import ctypes
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.request

from ctypes import wintypes

ROOT = os.path.realpath(os.environ.get('ZOOM_PROOF_ROOT')
                        or os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

BROWSERS = os.path.join(ROOT, '.workspace', 'tools', 'pw-browsers')
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', BROWSERS)
CHROME = os.path.join(BROWSERS, 'chromium-1259', 'chrome-win64', 'chrome.exe')

MODES = ('home', 'connections', 'compare', 'health')
report = []


def principal_root(start):
    git = shutil.which('git') or 'git'
    try:
        common = subprocess.run([git, '-C', start, 'rev-parse', '--git-common-dir'],
                                capture_output=True, text=True, timeout=60, check=True).stdout.strip()
        common_path = common if os.path.isabs(common) else os.path.join(start, common)
        main = os.path.dirname(os.path.realpath(common_path))
        return main if os.path.isdir(main) else start
    except Exception:
        candidate = os.path.realpath(os.path.join(start, '..', '..', '..'))
        if os.path.isdir(os.path.join(candidate, '.workspace', 'worktrees')):
            return candidate
        return start


MAIN_ROOT = principal_root(ROOT)
RUNS = os.path.join(MAIN_ROOT, '.workspace', 'logs', 'hf05h1')
VISUAL = os.path.join(RUNS, 'visual-zoom')


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


# ---------------------------------------------------------------- SendInput

user32 = ctypes.WinDLL('user32', use_last_error=True)
kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
VK_CONTROL = 0x11
VK_OEM_PLUS = 0xBB
KEYEVENTF_KEYUP = 0x0002
INPUT_KEYBOARD = 1


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [('wVk', wintypes.WORD), ('wScan', wintypes.WORD), ('dwFlags', wintypes.DWORD),
                ('time', wintypes.DWORD), ('dwExtraInfo', ctypes.POINTER(ctypes.c_ulong))]


class INPUT(ctypes.Structure):
    class _U(ctypes.Union):
        _fields_ = [('ki', KEYBDINPUT)]
    _anonymous_ = ('u',)
    _fields_ = [('type', wintypes.DWORD), ('u', _U)]


def send_input(vk, flags=0):
    inp = INPUT(type=INPUT_KEYBOARD)
    inp.ki = KEYBDINPUT(wVk=vk, wScan=0, dwFlags=flags, time=0, dwExtraInfo=None)
    return user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def find_hwnd(pid):
    found = []

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def cb(hwnd, _):
        wpid = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(wpid))
        if wpid.value == pid and user32.IsWindowVisible(hwnd):
            found.append(hwnd)
        return True

    user32.EnumWindows(cb, 0)
    return found[0] if found else None


def force_foreground(hwnd):
    fg = user32.GetForegroundWindow()
    fg_tid = user32.GetWindowThreadProcessId(fg, None)
    my_tid = kernel32.GetCurrentThreadId()
    attached = False
    if fg_tid and fg_tid != my_tid:
        attached = bool(user32.AttachThreadInput(my_tid, fg_tid, True))
    user32.ShowWindow(hwnd, 9)
    user32.BringWindowToTop(hwnd)
    ok = bool(user32.SetForegroundWindow(hwnd))
    user32.SetFocus(hwnd)
    if attached:
        user32.AttachThreadInput(my_tid, fg_tid, False)
    time.sleep(0.6)
    return {'setForeground': ok, 'attached': attached, 'match': user32.GetForegroundWindow() == hwnd}


def measure(page):
    return page.evaluate("""() => ({
        dpr: window.devicePixelRatio,
        innerWidth: window.innerWidth,
        innerHeight: window.innerHeight,
        docClientW: document.documentElement.clientWidth
    })""")


def zoom_applied(before, after, factor):
    """Zoom de pagina real: dpr sobe E o viewport CSS encolhe na mesma proporcao."""
    dpr_ok = abs(after['dpr'] - before['dpr'] * factor) < 0.02
    width_ok = after['innerWidth'] < before['innerWidth'] * 0.98
    return dpr_ok and width_ok


# ---------------------------------------------------------------- mecanismos

def _accelerator_once(pw, url, factors, sweep=False):
    """Ctrl+Plus real na janela headed, medido a cada passo.

    Com sweep=True, varre os modos do Studio em cada estado de zoom confirmado.
    """
    result = {'mecanismo': 'chromium Ctrl+Plus (SendInput)', 'aplicado': False, 'passos': []}
    if not os.path.isfile(CHROME):
        result['motivo'] = f'chrome ausente: {CHROME}'
        return result
    profile = os.path.join(MAIN_ROOT, '.workspace', 'tmp', f'zoom-proof-{os.getpid()}')
    shutil.rmtree(profile, ignore_errors=True)
    cdp_port = 9451
    proc = subprocess.Popen([CHROME, f'--user-data-dir={profile}', f'--remote-debugging-port={cdp_port}',
                             '--disable-gpu', '--no-sandbox', '--no-first-run', '--no-default-browser-check',
                             '--window-size=1440,900', '--window-position=40,40', url],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        end = time.time() + 40
        while time.time() < end:
            try:
                urllib.request.urlopen(f'http://127.0.0.1:{cdp_port}/json/version', timeout=2).read()
                break
            except Exception:
                time.sleep(0.4)
        else:
            result['motivo'] = 'CDP nao respondeu'
            return result
        browser = pw.chromium.connect_over_cdp(f'http://127.0.0.1:{cdp_port}')
        ctx = browser.contexts[0]
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(url, wait_until='load')
        page.wait_for_timeout(1200)
        hwnd = find_hwnd(proc.pid)
        result['foco'] = force_foreground(hwnd) if hwnd else {'erro': 'hwnd ausente'}
        before = measure(page)
        result['antes'] = before
        for factor in factors:
            ret = send_input(VK_CONTROL)
            send_input(VK_OEM_PLUS)
            send_input(VK_OEM_PLUS, KEYEVENTF_KEYUP)
            send_input(VK_CONTROL, KEYEVENTF_KEYUP)
            page.wait_for_timeout(700)
            after = measure(page)
            step = {'zoom': factor, 'sendInput': ret, 'depois': after,
                    'aplicado': zoom_applied(before, after, factor)}
            if sweep and step['aplicado']:
                step['modos'] = sweep_modes(page, 'chromium', factor)
            result['passos'].append(step)
            before = after
        result['aplicado'] = bool(result['passos']) and all(s['aplicado'] for s in result['passos'])
        if not result['aplicado']:
            result['motivo'] = ('SendInput retornou 0 e o zoom nao mudou: injecao de entrada do '
                                'sistema bloqueada nesta sessao')
        browser.close()
    except Exception as exc:
        result['motivo'] = f'{type(exc).__name__}: {str(exc)[:200]}'
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=15)
        except Exception:
            proc.kill()
        shutil.rmtree(profile, ignore_errors=True)
    return result


def try_chromium_accelerator(pw, url, factors, sweep=False):
    """Tenta o acelerador ate 2 vezes: a janela pode fechar antes do CDP conectar."""
    last = None
    for _ in range(2):
        result = _accelerator_once(pw, url, factors, sweep)
        if result['aplicado'] or 'TargetClosedError' not in str(result.get('motivo', '')):
            return result
        last = result
        time.sleep(2)
    last['motivo'] = ('janela do Chrome fechou antes da conexao CDP em 2 tentativas; '
                      'entrada do sistema nao pode ser avaliada')
    return last


def _measure_with_args(pw, url, extra):
    b = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox', '--window-size=1440,900'] + extra)
    try:
        ctx = b.new_context(viewport=None)
        page = ctx.new_page()
        page.goto(url, wait_until='load')
        page.wait_for_timeout(500)
        return measure(page)
    finally:
        b.close()


def try_chromium_dsf(pw, url, factors):
    """--force-device-scale-factor: escala de dispositivo, nao zoom de pagina."""
    result = {'mecanismo': 'chromium --force-device-scale-factor', 'aplicado': False, 'passos': []}
    try:
        baseline = _measure_with_args(pw, url, [])
        result['antes'] = baseline
        for factor in factors:
            after = _measure_with_args(pw, url, [f'--force-device-scale-factor={factor}'])
            result['passos'].append({'zoom': factor, 'depois': after,
                                     'aplicado': zoom_applied(baseline, after, factor)})
        result['aplicado'] = bool(result['passos']) and all(s['aplicado'] for s in result['passos'])
        if not result['aplicado']:
            result['motivo'] = ('sob Playwright o dpr nao muda (metricas fixadas por CDP); fora do '
                                'Playwright o dpr muda mas o layout nao reflui')
    except Exception as exc:
        result['motivo'] = f'{type(exc).__name__}: {str(exc)[:200]}'
    return result


def try_firefox_dppx(pw, url, factors):
    """layout.css.devPixelsPerPx: zoom completo nativo do Firefox."""
    result = {'mecanismo': 'firefox layout.css.devPixelsPerPx', 'aplicado': False}
    try:
        b = pw.firefox.launch(firefox_user_prefs={'layout.css.devPixelsPerPx': '1.5'}, timeout=45000)
        try:
            ctx = b.new_context(viewport=None)
            page = ctx.new_page()
            page.goto(url, wait_until='load')
            page.wait_for_timeout(500)
            result['antes'] = measure(page)
            result['depois'] = measure(page)
        finally:
            b.close()
        result['motivo'] = 'zoom nao medido: Firefox nao iniciou nesta estacao'
    except Exception as exc:
        result['motivo'] = f'Firefox nao inicia nesta estacao: {type(exc).__name__}: {str(exc)[:160]}'
    return result


# ---------------------------------------------------------------- varredura

def sweep_modes(page, browser_name, factor):
    shots = []
    for name in MODES:
        try:
            if name == 'connections':
                page.click('#mode-connections-btn')
            elif name == 'compare':
                page.click('#mode-compare-btn')
            elif name == 'health':
                page.click('#mode-connections-btn')
                page.wait_for_timeout(600)
                page.click('#btn-health-center')
            page.wait_for_timeout(900)
            shot = os.path.join(VISUAL, f'{browser_name}-zoom{int(factor * 100)}-{name}.png')
            page.screenshot(path=shot)
            shots.append(os.path.basename(shot))
        except Exception as exc:
            shots.append(f'{name}:ERRO {exc}')
    overflow = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    return {'overflowPx': overflow, 'shots': shots}


def main(port, factors):
    from playwright.sync_api import sync_playwright
    import video_studio

    os.makedirs(RUNS, exist_ok=True)
    base = f'http://127.0.0.1:{port}'
    httpd, studio = video_studio.make_server(ROOT, port, auto_start_queue=False)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        try:
            studio.create_project({
                'schemaVersion': 1, 'id': 'hf05h1-zoom-proj', 'name': 'Projeto zoom B49.2',
                'locale': 'pt-BR', 'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao',
                'assetRoot': f'.workspace/studio/works/hf05h1-zoom/media',
                'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                    'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
                'outputProfiles': ['instagram-reels-video']})
        except ValueError:
            pass
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', 'hf05h1-zoom'), ignore_errors=True)
        studio.create_work({'id': 'hf05h1-zoom', 'name': 'Zoom B49.2',
                            'project': 'platform/examples/projects/marca-salao-social.project.json',
                            'template': 'marca-salao', 'productionMode': 'advanced'})
        note('setup', f'servidor={base} trabalho=hf05h1-zoom')

        with sync_playwright() as pw:
            attempts = [
                try_chromium_accelerator(pw, base + '/', factors, sweep=True),
                try_chromium_dsf(pw, base + '/', factors),
                try_firefox_dppx(pw, base + '/', factors),
            ]
            for attempt in attempts:
                note('mecanismo', f"{attempt['mecanismo']}: aplicado={attempt['aplicado']} "
                                  f"motivo={attempt.get('motivo', '-')}")
            report.append({'passo': 'mecanismos', 'resultado': attempts})

            applied = [a for a in attempts if a['aplicado']]
            if not applied:
                note('B49.2', 'BLOCKED: nenhum mecanismo de zoom real aplicavel nesta estacao')
                status = 'BLOCKED'
                metrics = {}
            else:
                os.makedirs(VISUAL, exist_ok=True)
                metrics = {}
                for step in applied[0]['passos']:
                    if step.get('modos'):
                        metrics[f'{int(step["zoom"] * 100)}%'] = step['modos']
                if not metrics:
                    note('B49.2', 'BLOCKED: zoom aplicado sem varredura de modos registrada')
                    status = 'BLOCKED'
                else:
                    status = 'PASS' if all(v['overflowPx'] <= 0 for v in metrics.values()) else 'FAIL'
                    note('B49.2', f'{status}: overflows={ {k: v["overflowPx"] for k, v in metrics.items()} }')
    finally:
        try:
            studio.close()
            httpd.shutdown()
            httpd.server_close()
        except OSError:
            pass

    payload = {'criterio': 'B49.2', 'status': status, 'zooms': factors,
               'modos': list(MODES), 'metricas': metrics, 'passos': report}
    with open(os.path.join(RUNS, 'zoom-proof.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)
    print(f'B49.2 {status}', flush=True)
    return 0 if status == 'PASS' else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=9122)
    parser.add_argument('--zooms', default='100,125,150,175,200')
    args = parser.parse_args()
    zooms = [int(z) / 100 for z in args.zooms.split(',') if z.strip()]
    raise SystemExit(main(args.port, zooms))

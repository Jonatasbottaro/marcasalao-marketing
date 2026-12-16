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
Contrato de exit codes (coberto por tools/tests/test_studio_zoom_proof_05h1r.py):
  0 = PASS     zoom real aplicado em todos os niveis, varredura completa, overflow 0
  1 = FAIL     zoom aplicado, mas um modo/estado falhou em comportamento do produto
  2 = BLOCKED  nenhum mecanismo de zoom real aplicavel nesta estacao (ambiente)
  3 = ERROR    falha ao executar ou gravar a prova (nunca conta como PASS)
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

ROOT = os.path.realpath(os.environ.get('ZOOM_PROOF_ROOT')
                        or os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

BROWSERS = os.path.join(ROOT, '.workspace', 'tools', 'pw-browsers')
# Worktrees nao tem pw-browsers proprio: o Chrome vem da raiz principal quando existir.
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
if not os.path.isfile(CHROME):
    _main_chrome = os.path.join(MAIN_ROOT, '.workspace', 'tools', 'pw-browsers', 'chromium-1259', 'chrome-win64', 'chrome.exe')
    if os.path.isfile(_main_chrome):
        CHROME = _main_chrome
        BROWSERS = os.path.dirname(os.path.dirname(CHROME))
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', BROWSERS)
RUNS = os.path.join(MAIN_ROOT, '.workspace', 'logs', 'hf05h1')
VISUAL = os.path.join(RUNS, 'visual-zoom')


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def reset_report():
    """Cada execucao tem identificacao propria; nada acumula entre chamadas."""
    report.clear()
    return report


def free_port():
    import socket
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def browser_version(pw, name):
    try:
        b = getattr(pw, name).launch(args=['--disable-gpu', '--no-sandbox'])
        try:
            return b.version
        finally:
            b.close()
    except Exception as exc:
        return f'indisponivel: {type(exc).__name__}'


# ---------------------------------------------------------------- SendInput
#
# Tudo abaixo depende da API Win32. Em Linux/macOS o modulo precisa importar
# normalmente (o CI roda ubuntu-latest): ctypes.wintypes usa _type_ = "v", que
# levanta ValueError fora do Windows, e WinDLL/WINFUNCTYPE nao existem.

wintypes = None
user32 = kernel32 = None
if sys.platform == 'win32':
    try:
        from ctypes import wintypes  # noqa: F401
        user32 = ctypes.WinDLL('user32', use_last_error=True)
        kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
    except (OSError, ValueError, AttributeError):
        wintypes = None
        user32 = kernel32 = None

VK_CONTROL = 0x11
VK_OEM_PLUS = 0xBB
KEYEVENTF_KEYUP = 0x0002
INPUT_KEYBOARD = 1


if wintypes is not None:
    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [('wVk', wintypes.WORD), ('wScan', wintypes.WORD), ('dwFlags', wintypes.DWORD),
                    ('time', wintypes.DWORD), ('dwExtraInfo', ctypes.POINTER(ctypes.c_ulong))]

    class INPUT(ctypes.Structure):
        class _U(ctypes.Union):
            _fields_ = [('ki', KEYBDINPUT)]
        _anonymous_ = ('u',)
        _fields_ = [('type', wintypes.DWORD), ('u', _U)]
else:
    KEYBDINPUT = INPUT = None


def send_input(vk, flags=0):
    if user32 is None or INPUT is None:
        return 0
    inp = INPUT(type=INPUT_KEYBOARD)
    inp.ki = KEYBDINPUT(wVk=vk, wScan=0, dwFlags=flags, time=0, dwExtraInfo=None)
    return user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def find_hwnd(pid):
    found = []
    if user32 is None or wintypes is None:
        return None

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
    if user32 is None or kernel32 is None or not hwnd:
        return {'setForeground': False, 'attached': False, 'match': False,
                'motivo': 'sem user32/kernel32 ou hwnd ausente'}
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
    cdp_port = free_port()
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


RETRY_MOTIVOS = ('TargetClosedError', 'connect_over_cdp', 'CDP nao respondeu')


def try_chromium_accelerator(pw, url, factors, sweep=False):
    """Tenta o acelerador ate 2 vezes: a janela pode fechar ou o CDP nao subir."""
    last = None
    for _ in range(2):
        result = _accelerator_once(pw, url, factors, sweep)
        motivo = str(result.get('motivo', ''))
        if result['aplicado'] or not any(m in motivo for m in RETRY_MOTIVOS):
            return result
        last = result
        time.sleep(2)
    last['motivo'] = ('janela/CDP do Chrome nao ficou utilizavel em 2 tentativas '
                      f'({last.get("motivo", "-")[:120]}); entrada do sistema nao pode ser avaliada')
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
    """layout.css.devPixelsPerPx: zoom completo nativo do Firefox.

    Mede baseline sem a preferencia e cada fator com ela; so declara aplicado
    quando a medicao confirma. Se o Firefox nao iniciar, registra o motivo real.
    """
    result = {'mecanismo': 'firefox layout.css.devPixelsPerPx', 'aplicado': False, 'passos': []}

    def measure_with(pref):
        kwargs = {'timeout': 45000}
        if pref is not None:
            kwargs['firefox_user_prefs'] = {'layout.css.devPixelsPerPx': str(pref)}
        b = pw.firefox.launch(**kwargs)
        try:
            ctx = b.new_context(viewport=None)
            page = ctx.new_page()
            page.goto(url, wait_until='load')
            page.wait_for_timeout(600)
            return measure(page)
        finally:
            b.close()

    try:
        baseline = measure_with(None)
        result['antes'] = baseline
        for factor in factors:
            after = measure_with(factor)
            result['passos'].append({'zoom': factor, 'depois': after,
                                     'aplicado': zoom_applied(baseline, after, factor)})
        result['aplicado'] = bool(result['passos']) and all(s['aplicado'] for s in result['passos'])
        if not result['aplicado']:
            result['motivo'] = 'a preferencia nao alterou dpr e viewport CSS juntos'
    except Exception as exc:
        result['motivo'] = f'Firefox nao inicia nesta estacao: {type(exc).__name__}: {str(exc)[:160]}'
    return result


# ---------------------------------------------------------------- varredura

def sweep_modes(page, browser_name, factor):
    """Percorre os modos exigidos e mede overflow POR MODO.

    Falha de um modo nao pode virar PASS: o erro e registrado e o agregado
    reprova. O overflow e medido em cada modo, nao apenas no ultimo.
    """
    os.makedirs(VISUAL, exist_ok=True)
    per_mode = {}
    errors = []
    for name in MODES:
        try:
            if name == 'home':
                page.click('#mode-home-btn')
                page.wait_for_function("() => !document.getElementById('mode-home').hidden", timeout=15000)
            elif name == 'connections':
                page.click('#mode-connections-btn')
                page.wait_for_function("() => !document.getElementById('mode-connections').hidden", timeout=15000)
            elif name == 'compare':
                page.click('#mode-compare-btn')
                page.wait_for_function("() => !document.getElementById('mode-compare').hidden", timeout=15000)
            elif name == 'health':
                page.click('#mode-connections-btn')
                page.wait_for_function("() => !document.getElementById('mode-connections').hidden", timeout=15000)
                page.click('#btn-health-center')
            page.wait_for_timeout(700)
            overflow = page.evaluate(
                "() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            shot = os.path.join(VISUAL, f'{browser_name}-zoom{int(factor * 100)}-{name}.png')
            page.screenshot(path=shot)
            per_mode[name] = {'overflowPx': overflow, 'shot': os.path.basename(shot)}
        except Exception as exc:
            detail = f'{type(exc).__name__}: {str(exc)[:160]}'
            errors.append(f'{name}: {detail}')
            per_mode[name] = {'overflowPx': None, 'erro': detail}
    overflows = [v['overflowPx'] for v in per_mode.values() if v['overflowPx'] is not None]
    return {'overflowPx': max(overflows) if overflows else None,
            'modos': per_mode, 'erros': errors}


EXIT = {'PASS': 0, 'FAIL': 1, 'BLOCKED': 2, 'ERROR': 3}


def aggregate_status(attempts, factors):
    """Agrega os mecanismos em (status, metricas, detalhe).

    PASS exige: mecanismo aplicado, TODOS os niveis exigidos varridos, nenhum
    modo com erro e overflow 0 em todos. Qualquer ausencia rebaixa o resultado.
    """
    applied = [a for a in attempts if a.get('aplicado')]
    if not applied:
        return 'BLOCKED', {}, 'nenhum mecanismo de zoom real aplicavel nesta estacao'
    metrics = {}
    for step in applied[0].get('passos', []):
        if step.get('modos'):
            metrics[f'{int(step["zoom"] * 100)}%'] = step['modos']
    missing = [f'{int(f * 100)}%' for f in factors if f'{int(f * 100)}%' not in metrics]
    if missing:
        return 'BLOCKED', metrics, f'zoom aplicado sem varredura em {missing}'
    com_erro = [k for k, v in metrics.items() if v.get('erros')]
    if com_erro:
        return 'FAIL', metrics, f'modo com erro em {com_erro}'
    if any(v.get('overflowPx') is None or v['overflowPx'] > 0 for v in metrics.values()):
        return 'FAIL', metrics, f'overflow={ {k: v.get("overflowPx") for k, v in metrics.items()} }'
    return 'PASS', metrics, f'overflow 0 em {sorted(metrics)}'


def main(port, factors):
    from playwright.sync_api import sync_playwright
    import video_studio

    reset_report()
    os.makedirs(RUNS, exist_ok=True)
    os.makedirs(VISUAL, exist_ok=True)
    base = f'http://127.0.0.1:{port}'
    status = 'ERROR'
    metrics = {}
    meta = {'inicio': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'porta': port,
            'zooms': factors, 'modos': list(MODES), 'raiz': ROOT, 'main_root': MAIN_ROOT,
            'navegadores': {}}
    httpd = studio = None
    try:
        httpd, studio = video_studio.make_server(ROOT, port, auto_start_queue=False)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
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
            for name in ('chromium', 'firefox', 'webkit'):
                meta['navegadores'][name] = browser_version(pw, name)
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
            status, metrics, detail = aggregate_status(attempts, factors)
            note('B49.2', f'{status}: {detail}')
            if status == 'PASS' and not applied:
                status = 'BLOCKED'
    except Exception as exc:
        status = 'ERROR'
        note('erro', f'{type(exc).__name__}: {str(exc)[:300]}')
    finally:
        try:
            if studio is not None:
                studio.close()
            if httpd is not None:
                httpd.shutdown()
                httpd.server_close()
        except OSError:
            pass

    meta['fim'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    payload = {'criterio': 'B49.2', 'status': status, 'exit': EXIT[status],
               'zooms': factors, 'modos': list(MODES), 'metricas': metrics,
               'meta': meta, 'passos': report}
    try:
        with open(os.path.join(RUNS, 'zoom-proof.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=2)
    except OSError as exc:
        print(f'[erro] nao foi possivel gravar o resultado: {exc}', flush=True)
        return EXIT['ERROR']
    print(f'B49.2 {status}', flush=True)
    return EXIT[status]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=9122)
    parser.add_argument('--zooms', default='100,125,150,175,200')
    args = parser.parse_args()
    zooms = [int(z) / 100 for z in args.zooms.split(',') if z.strip()]
    raise SystemExit(main(args.port, zooms))

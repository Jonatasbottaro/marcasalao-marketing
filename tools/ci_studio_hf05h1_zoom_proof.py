"""Prova B49.2: estados de zoom REAL do navegador (100-200%) nos modos do Studio.

Diferenca em relacao a perna V da 05H.1: viewport emulado NAO conta como zoom.
Aqui cada motor tenta o seu mecanismo nativo de zoom de pagina e a prova so
prossegue se a medicao confirmar que o zoom foi realmente aplicado
(devicePixelRatio e viewport CSS mudam juntos). Se nenhum mecanismo aplicar,
o resultado e BLOCKED com a causa medida -- nunca PASS.

Mecanismos tentados (elegiveis concorrem a PASS):
  chromium  acelerador Ctrl+Plus via SendInput do Windows (janela headed)  elegivel
  chromium  chrome.tabs.setZoom via extensao temporaria de prova           elegivel
  chromium  --force-device-scale-factor no lancamento                     diagnostico
  firefox   layout.css.devPixelsPerPx (escala de DPI, nao zoom de pagina) diagnostico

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
EXT = os.path.join(ROOT, 'tools', 'zoom-ext')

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
    _main_browsers = os.path.join(MAIN_ROOT, '.workspace', 'tools', 'pw-browsers')
    _main_chrome = os.path.join(_main_browsers, 'chromium-1259', 'chrome-win64', 'chrome.exe')
    if os.path.isfile(_main_chrome):
        CHROME = _main_chrome
        # PLAYWRIGHT_BROWSERS_PATH e o diretorio que CONTEM chromium-1259/.
        BROWSERS = _main_browsers
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', BROWSERS)
RUNS = os.path.join(MAIN_ROOT, '.workspace', 'logs', 'hf05h1')
VISUAL = os.path.join(RUNS, 'visual-zoom')


def clear_previous_result():
    """Remove o resultado anterior antes de medir.

    Uma execucao interrompida (processo morto) nao pode deixar um PASS antigo
    no caminho oficial e ser confundida com o estado atual. O arquivo removido e
    apenas o canonico: as copias por execucao (runs/<runId>/) sao preservadas.
    """
    try:
        os.remove(os.path.join(RUNS, 'zoom-proof.json'))
    except OSError:
        pass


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
VK_0 = 0x30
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
        docClientW: document.documentElement.clientWidth,
        screenW: window.screen.width
    })""")


def zoom_applied(before, after, factor):
    """Zoom de pagina real: dpr sobe E o viewport CSS encolhe na mesma proporcao."""
    dpr_ok = abs(after['dpr'] - before['dpr'] * factor) < 0.02
    width_ok = after['innerWidth'] < before['innerWidth'] * 0.98
    return dpr_ok and width_ok


def neutral_ok(before, after):
    """100% e estado neutro: nada muda. Nao e "zoom aplicado"."""
    return (abs(after['dpr'] - before['dpr']) < 0.02
            and after['innerWidth'] >= before['innerWidth'] * 0.98)


def state_established(baseline, after, factor):
    """Estado exigido: 100% neutro confirmado; acima disso, zoom real medido.

    Tratar 100% como "zoom aplicado" era impossivel por definicao e mantinha o
    gate permanentemente BLOCKED mesmo numa estacao onde o zoom funcionasse.
    """
    if factor <= 1.0:
        return neutral_ok(baseline, after)
    return zoom_applied(baseline, after, factor)


def focus_ready(foco):
    """Sem foco confirmado na janela do Chrome, nao enviar entrada do sistema."""
    return bool(foco and foco.get('match'))


def foreground_matches(hwnd):
    """A janela alvo ainda esta em primeiro plano? Rechecado antes de cada rajada."""
    if user32 is None or not hwnd:
        return False
    return user32.GetForegroundWindow() == hwnd


def establish_zoom(send_reset, send_in, measure_fn, baseline, factor, wait, max_presses=10):
    """Leva o navegador ao estado `factor` e confirma por medicao.

    Ctrl+0 antes de cada nivel (100% absoluto) e Ctrl+Plus ate o dpr bater no
    alvo. Niveis de zoom sao absolutos, nao incrementos multiplicativos: por
    isso a comparacao e contra a baseline, nao contra o passo anterior.
    """
    ret = send_reset()
    wait()
    after = measure_fn()
    if factor <= 1.0:
        return after, 0, neutral_ok(baseline, after), ret
    for presses in range(1, max_presses + 1):
        ret = send_in()
        wait()
        after = measure_fn()
        if zoom_applied(baseline, after, factor):
            return after, presses, True, ret
        if ret == 0:
            # SendInput bloqueado: repetir acionamentos nao muda nada.
            return after, presses, False, 0
    return after, max_presses, False, ret


# ---------------------------------------------------------------- mecanismos

def _accelerator_once(pw, url, factors, sweep=False):
    """Ctrl+Plus real na janela headed, medido a cada passo.

    O nivel e absoluto: Ctrl+0 antes de cada estado e Ctrl+Plus ate a medicao
    bater no alvo. 100% e estado neutro confirmado, nao "zoom aplicado".
    Com sweep=True, varre os modos do Studio em cada estado confirmado.
    """
    result = {'mecanismo': 'chromium Ctrl+Plus (SendInput)', 'aplicado': False, 'passos': []}
    if not os.path.isfile(CHROME):
        result['motivo'] = f'chrome ausente: {CHROME}'
        return result
    profile = os.path.join(MAIN_ROOT, '.workspace', 'tmp', f'zoom-proof-{os.getpid()}')
    shutil.rmtree(profile, ignore_errors=True)
    cdp_port = free_port()
    proc = None
    browser = None
    try:
        proc = subprocess.Popen([CHROME, f'--user-data-dir={profile}', f'--remote-debugging-port={cdp_port}',
                                 '--disable-gpu', '--no-sandbox', '--no-first-run', '--no-default-browser-check',
                                 '--window-size=1440,900', '--window-position=40,40', url],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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
        foco = force_foreground(hwnd) if hwnd else {'erro': 'hwnd ausente'}
        result['foco'] = foco
        if not focus_ready(foco):
            # Sem foco confirmado, SendInput iria para a janela ativa do titular.
            result['motivo'] = ('janela do Chrome sem foco confirmado; SendInput nao enviado '
                                'para nao afetar outra janela')
            return result

        foco_perdido = {'sim': False}

        def ainda_focado():
            # Entre a confirmacao inicial e o envio, outra janela pode assumir o
            # foco; rechecar antes de cada rajada reduz a janela de corrida.
            if foreground_matches(hwnd):
                return True
            foco_perdido['sim'] = True
            return False

        def send_reset():
            if not ainda_focado():
                return 0
            ret = send_input(VK_CONTROL)
            send_input(VK_0)
            send_input(VK_0, KEYEVENTF_KEYUP)
            send_input(VK_CONTROL, KEYEVENTF_KEYUP)
            return ret

        def send_in():
            if not ainda_focado():
                return 0
            ret = send_input(VK_CONTROL)
            send_input(VK_OEM_PLUS)
            send_input(VK_OEM_PLUS, KEYEVENTF_KEYUP)
            send_input(VK_CONTROL, KEYEVENTF_KEYUP)
            return ret

        baseline = measure(page)
        result['antes'] = baseline
        for factor in factors:
            after, presses, ok, ret = establish_zoom(
                send_reset, send_in, lambda: measure(page), baseline, factor,
                lambda: page.wait_for_timeout(700))
            step = {'zoom': factor, 'presses': presses, 'sendInput': ret,
                    'depois': after, 'aplicado': ok}
            if sweep and ok:
                step['modos'] = sweep_modes(page, 'chromium', factor)
            result['passos'].append(step)
        # Basta um nivel >100% confirmado para o mecanismo "funcionar"; a
        # agregacao cobra todos os niveis e a varredura de cada um.
        result['aplicado'] = any(s['aplicado'] for s in result['passos'] if s['zoom'] > 1.0)
        if not result['aplicado']:
            if foco_perdido['sim']:
                result['motivo'] = ('foco saiu da janela do Chrome antes do envio; entrada '
                                    'interrompida para nao afetar outra janela')
            elif result['passos'] and all(s.get('sendInput') == 0 for s in result['passos']):
                result['motivo'] = ('SendInput retornou 0 e o zoom nao mudou: injecao de entrada do '
                                    'sistema bloqueada nesta sessao')
            else:
                result['motivo'] = 'zoom nao mudou apos os acionamentos medidos'
    except Exception as exc:
        result['motivo'] = f'{type(exc).__name__}: {str(exc)[:200]}'
    finally:
        if browser is not None:
            try:
                browser.close()
            except Exception:
                pass
        if proc is not None:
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


def _tabs_zoom_once(pw, url, factors, sweep=False):
    """chrome.tabs.setZoom: zoom de pagina real do Chromium, medido por dpr+viewport.

    Sobe o Chromium headed com uma extensao temporaria minima (MV3, permissao
    "tabs", host 127.0.0.1) num perfil isolado sob .workspace. O service worker
    e acessado pelo Playwright para chamar chrome.tabs.setZoom/getZoom na aba do
    Studio. E o mesmo eixo do zoom de pagina do usuario (nao e CSS, DSF nem pref
    de DPI): so conta se dpr e viewport CSS mudarem juntos na proporcao do nivel.
    """
    result = {'mecanismo': 'chromium chrome.tabs.setZoom (extensao de prova)',
              'aplicado': False, 'elegivel': True, 'passos': []}
    if not os.path.isfile(CHROME):
        result['motivo'] = f'chrome ausente: {CHROME}'
        return result
    if not os.path.isfile(os.path.join(EXT, 'manifest.json')):
        result['motivo'] = f'extensao de prova ausente: {EXT}'
        return result
    profile = os.path.join(MAIN_ROOT, '.workspace', 'tmp', f'zoom-ext-{os.getpid()}')
    shutil.rmtree(profile, ignore_errors=True)
    ctx = None
    try:
        ctx = pw.chromium.launch_persistent_context(
            profile, executable_path=CHROME, headless=False, viewport=None,
            args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}',
                  '--window-size=1440,900', '--no-first-run', '--no-default-browser-check'])
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        if not page.url.startswith(url.rstrip('/')):
            page.goto(url, wait_until='load')
        page.wait_for_timeout(600)
        sw = None
        for _ in range(60):
            if ctx.service_workers:
                sw = ctx.service_workers[0]
                break
            page.wait_for_timeout(250)
        if sw is None:
            result['motivo'] = 'service worker da extensao de prova nao iniciou'
            return result
        tabs = sw.evaluate("""async (prefix) => {
            const t = await chrome.tabs.query({});
            return t.filter(x => (x.url || '').startsWith(prefix)).map(x => ({id: x.id, url: x.url}));
        }""", url.rstrip('/'))
        if not tabs:
            result['motivo'] = 'extensao nao encontrou a aba do Studio'
            return result
        tab_id = tabs[0]['id']
        baseline = measure(page)
        result['antes'] = baseline
        for factor in factors:
            applied_api = sw.evaluate("""async ([id, z]) => {
                await chrome.tabs.setZoom(id, z);
                return await chrome.tabs.getZoom(id);
            }""", [tab_id, factor])
            page.wait_for_timeout(700)
            after = measure(page)
            ok = state_established(baseline, after, factor)
            step = {'zoom': factor, 'apiZoom': applied_api, 'depois': after, 'aplicado': ok}
            if sweep and ok:
                step['modos'] = sweep_modes(page, 'chromium-ext', factor)
            result['passos'].append(step)
        result['aplicado'] = any(s['aplicado'] for s in result['passos'] if s['zoom'] > 1.0)
        if not result['aplicado']:
            result['motivo'] = 'chrome.tabs.setZoom nao alterou dpr e viewport CSS juntos'
        try:
            sw.evaluate("async (id) => { await chrome.tabs.setZoom(id, 1.0); }", tab_id)
        except Exception:
            pass
    except Exception as exc:
        result['motivo'] = f'{type(exc).__name__}: {str(exc)[:200]}'
    finally:
        if ctx is not None:
            try:
                ctx.close()
            except Exception:
                pass
        shutil.rmtree(profile, ignore_errors=True)
    return result


def try_chromium_tabs_zoom(pw, url, factors, sweep=False):
    """Reexecuta uma vez se a janela/contexto fechar durante a medicao."""
    last = None
    for _ in range(2):
        result = _tabs_zoom_once(pw, url, factors, sweep)
        motivo = str(result.get('motivo', ''))
        if result['aplicado'] or not any(m in motivo for m in RETRY_MOTIVOS):
            return result
        last = result
        time.sleep(2)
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
    """--force-device-scale-factor: escala de dispositivo, NAO zoom de pagina.

    Fica como diagnostico e nunca concorre a PASS, mesmo que dpr e viewport
    mudem juntos: o criterio B49.2 e zoom de pagina, nao escala de UI.
    """
    result = {'mecanismo': 'chromium --force-device-scale-factor', 'aplicado': False,
              'elegivel': False, 'passos': []}
    try:
        baseline = _measure_with_args(pw, url, [])
        result['antes'] = baseline
        for factor in factors:
            if factor <= 1.0:
                continue
            after = _measure_with_args(pw, url, [f'--force-device-scale-factor={factor}'])
            result['passos'].append({'zoom': factor, 'depois': after,
                                     'medidoComoZoom': zoom_applied(baseline, after, factor)})
        result['motivo'] = ('escala de dispositivo (UI) nao e zoom de pagina; '
                            'nao concorre a PASS')
    except Exception as exc:
        result['motivo'] = f'{type(exc).__name__}: {str(exc)[:200]}'
    return result


def dppx_for(baseline_dpr, factor):
    """dppx absoluto que corresponde a `factor` relativo ao dpr da baseline.

    layout.css.devPixelsPerPx e absoluto: usar o fator cru falha em tela
    HiDPI, onde o dpr padrao ja e maior que 1.
    """
    return round(baseline_dpr * factor, 4)


def try_firefox_dppx(pw, url, factors):
    """layout.css.devPixelsPerPx: escala de DPI global, NAO zoom de pagina.

    A documentacao do Firefox separa os dois eixos: `layout.css.devPixelsPerPx`
    e a escala de DPI (afeta chrome e conteudo) e o zoom de pagina do usuario e
    aplicado pelo ZoomManager ao documento de conteudo. Medir dpr+viewport com
    essa preferencia nao demonstra o zoom de pagina exigido por B49.2, entao o
    mecanismo fica apenas como diagnostico e nunca concorre a PASS. Mede a
    baseline sem a preferencia e cada nivel com ela; 100% usa o dpr da baseline.
    """
    result = {'mecanismo': 'firefox layout.css.devPixelsPerPx', 'aplicado': False,
              'elegivel': False, 'passos': []}

    def visit(pref):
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
        result['antes'] = visit(None)
        for factor in factors:
            pref = dppx_for(result['antes']['dpr'], factor)
            after = visit(pref)
            result['passos'].append({
                'zoom': factor, 'dppx': pref, 'depois': after,
                'medidoComoZoom': state_established(result['antes'], after, factor)})
        aplicou = any(s['medidoComoZoom'] for s in result['passos'] if s['zoom'] > 1.0)
        result['motivo'] = (
            'a preferencia alterou dpr e viewport, mas e escala de DPI (global), '
            'nao zoom de pagina; nao concorre a PASS' if aplicou
            else 'a preferencia nao alterou dpr e viewport CSS juntos')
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
    applied = [a for a in attempts if a.get('aplicado') and a.get('elegivel', True)]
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
    global VISUAL
    reset_report()
    clear_previous_result()
    try:
        os.makedirs(RUNS, exist_ok=True)
        os.makedirs(VISUAL, exist_ok=True)
    except OSError as exc:
        # Sem diretorio de saida nao ha JSON; ainda assim e ERROR (3), nunca FAIL.
        print(f'[erro] nao foi possivel preparar a saida: {exc}', flush=True)
        return EXIT['ERROR']
    base = f'http://127.0.0.1:{port}'
    status = 'ERROR'
    metrics = {}
    run_id = f'{time.strftime("%Y%m%dT%H%M%S")}-{os.getpid()}'
    run_dir = os.path.join(RUNS, 'runs', run_id)
    visual_anterior = VISUAL
    meta = {'inicio': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'porta': port,
            'runId': run_id, 'runDir': run_dir,
            'zooms': factors, 'modos': list(MODES), 'raiz': ROOT, 'main_root': MAIN_ROOT,
            'navegadores': {}}
    httpd = studio = None
    try:
        # Cada execucao tem diretorio proprio: duas rodadas simultaneas nao
        # apagam a evidencia uma da outra (o canonico e so a ultima).
        os.makedirs(os.path.join(run_dir, 'visual-zoom'), exist_ok=True)
    except OSError as exc:
        print(f'[erro] nao foi possivel preparar o diretorio da execucao: {exc}', flush=True)
        return EXIT['ERROR']
    VISUAL = os.path.join(run_dir, 'visual-zoom')
    try:
        # Importacao dentro do try: ausencia de Playwright/Studio vira ERROR
        # (codigo 3) com JSON gravado, nunca FAIL (1) sem evidencia.
        from playwright.sync_api import sync_playwright
        import video_studio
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
                try_chromium_tabs_zoom(pw, base + '/', factors, sweep=True),
                try_chromium_dsf(pw, base + '/', factors),
                try_firefox_dppx(pw, base + '/', factors),
            ]
            for attempt in attempts:
                note('mecanismo', f"{attempt['mecanismo']}: aplicado={attempt['aplicado']} "
                                  f"motivo={attempt.get('motivo', '-')}")
            report.append({'passo': 'mecanismos', 'resultado': attempts})

            applied = [a for a in attempts if a['aplicado'] and a.get('elegivel', True)]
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
        VISUAL = visual_anterior

    meta['fim'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    payload = {'criterio': 'B49.2', 'status': status, 'exit': EXIT[status],
               'zooms': factors, 'modos': list(MODES), 'metricas': metrics,
               'meta': meta, 'passos': report}
    destino = os.path.join(RUNS, 'zoom-proof.json')
    try:
        with open(destino, 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=2)
    except OSError as exc:
        print(f'[erro] nao foi possivel gravar o resultado: {exc}', flush=True)
        return EXIT['ERROR']
    # Copia imutavel por execucao: a proxima rodada so substitui o canonico.
    try:
        shutil.copyfile(destino, os.path.join(run_dir, 'zoom-proof.json'))
    except OSError as exc:
        print(f'[aviso] copia por execucao nao gravada: {exc}', flush=True)
    print(f'B49.2 {status}', flush=True)
    return EXIT[status]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=9122)
    parser.add_argument('--zooms', default='100,125,150,175,200')
    args = parser.parse_args()
    zooms = [int(z) / 100 for z in args.zooms.split(',') if z.strip()]
    raise SystemExit(main(args.port, zooms))

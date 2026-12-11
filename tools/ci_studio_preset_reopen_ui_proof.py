"""Prova em navegador real do ciclo L (persistir, recusar, reiniciar, reabrir) — Fase L.

Complementa `tools/ci_studio_preset_reopen_proof.py`, que exercita as mesmas rotas por HTTP.
Aqui quem fala e o operador: o Chromium abre a area "Modelos comerciais", escolhe o trabalho
criado pelo modelo, salva uma edicao, ve a recusa do contrato sem perder o que digitou, descarta
a edicao, revalida pela camada TypeScript, e entao — com o servidor reiniciado de verdade —
reabre o painel e confere que titulo, narracao e midia voltaram gravados. As capturas e o log de
console ficam em `.workspace/logs/r42/runs/`, e cada captura afirma o proprio conteudo
(`contains=...`): seletor que acerta outro cartao produz falha, nao uma imagem repetida.

Nada aqui renderiza, publica ou agenda. A exportacao continua saindo pela Fila de Producao e
bloqueada pela allowlist do tenant — o ultimo passo verifica justamente que esse estado nao se
moveu.

Uso local (mesmos pre-requisitos de `tools/tests/ci_studio_astryx_browser.py`):
  pip install playwright
  python -m playwright install chromium
  python tools/ci_studio_preset_reopen_ui_proof.py [--port 8819]
"""

import argparse
import json
import os
import shutil
import sys
import threading

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import ci_studio_presets_proof as k  # noqa: E402
import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

RUNS = os.path.join(ROOT, '.workspace', 'logs', 'r42', 'runs')
SHOTS = os.path.join(RUNS, 'shots')
WORK_ID = 'ui-preset-reopen'
IDENTITY = '#preset-work-panel .review-card:has-text("revisão")'
FORM = '#preset-work-panel .review-card:has(#preset-field-hook-titulo)'
console_lines = []
calls = []
report = []


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def shot(page, name, sel=None, contains=None):
    """Captura com alvo: sem `sel`, a janela visivel; com `sel`, o elemento inteiro.

    `contains` faz a captura se autoguardar: se o seletor acertou outro cartao, o passo falha na
    hora em vez de produzir uma imagem identica a anterior.
    """
    os.makedirs(SHOTS, exist_ok=True)
    target = os.path.join(SHOTS, name)
    if sel:
        loc = page.locator(sel).first
        if contains:
            text = loc.inner_text()
            assert contains in text, f'{sel} nao contem {contains!r}: {text[:200]}'
        loc.scroll_into_view_if_needed()
        page.wait_for_timeout(350)
        loc.screenshot(path=target)
    else:
        page.screenshot(path=target)
    note('captura', os.path.relpath(target, ROOT).replace(os.sep, '/') + (f' <- {sel}' if sel else ''))


def identity_text(page):
    return page.locator(IDENTITY).first.inner_text()


def open_modelos(page):
    # init() do Studio e assincrono e termina com setMode('home'): se a area for aberta antes
    # disso, o proprio init a reoculta. Entra, espera assentar e reentra se necessario.
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(2000)
    for attempt in range(4):
        page.click('#mode-presets-btn')
        page.wait_for_selector('#preset-cards .review-card', timeout=25000)
        page.wait_for_function("() => document.querySelectorAll('#preset-work-select option').length > 1",
                               timeout=25000)
        page.wait_for_timeout(1200)
        if not page.evaluate("() => document.getElementById('mode-presets').hidden"):
            return
        print(f'tentativa {attempt + 1}: o init reocultou a area; reabrindo', flush=True)
    raise AssertionError('a area de modelos nao ficou aberta depois de quatro entradas')


def pick_work(page):
    page.select_option('#preset-work-select', WORK_ID)
    page.wait_for_selector('#preset-work-panel .review-card', timeout=25000)
    page.wait_for_selector('#preset-field-hook-titulo', timeout=25000)


def watch(page):
    page.on('console', lambda m: console_lines.append(f'{m.type}: {m.text}'))
    page.on('pageerror', lambda e: console_lines.append(f'pageerror: {e}'))
    page.on('response', lambda r: calls.append((r.url.split('/api/')[-1], r.status))
            if '/api/presets/' in r.url else None)


def js_value(page, sel):
    return page.evaluate("([s]) => { const el = document.querySelector(s); return el ? el.value : null; }",
                         [sel])


def wait_badge(page, pattern, label):
    page.wait_for_function("""(re) => {
        const cards = [...document.querySelectorAll('#preset-work-panel .review-card')];
        const card = cards.find(c => /revis/.test(c.innerText));
        return !!card && new RegExp(re).test(card.innerText.replace(/\\s+/g, ' '));
    }""", arg=pattern, timeout=25000)
    note(label, pattern)


def wait_text(page, sel, pattern, label, timeout=25000):
    try:
        page.wait_for_function("""([s, re]) => {
            const el = document.querySelector(s);
            return !!el && new RegExp(re).test((el.innerText || '').replace(/\\s+/g, ' '));
        }""", arg=[sel, pattern], timeout=timeout)
    except Exception:
        note('diagnostico-' + label, json.dumps({
            'seletor': sel, 'procura': pattern,
            'texto': page.inner_text(sel) if page.query_selector(sel) else '<sem elemento>',
            'chamadas': calls[-6:],
            'console': console_lines[-4:],
        }, ensure_ascii=False))
        raise
    note(label, pattern)


def wait_save_error(page):
    try:
        page.wait_for_selector('.preset-save-error', timeout=25000)
    except Exception:
        note('diagnostico', json.dumps({
            'valor-titulo': js_value(page, '#preset-field-hook-titulo'),
            'comprimento': len(js_value(page, '#preset-field-hook-titulo') or ''),
            'maxlength': page.evaluate("""() => {
                const el = document.querySelector('#preset-field-hook-titulo');
                return el && el.getAttribute ? el.getAttribute('maxlength') : null;
            }"""),
            'respostas-save': calls[-3:],
            'painel': page.inner_text('#preset-work-panel')[:240],
        }, ensure_ascii=False))
        raise


def click_save(page):
    """Clica "Salvar alterações" e devolve o HTTP real da rota: o painel nao decide sozinho."""
    with page.expect_response(lambda r: '/api/presets/save' in r.url, timeout=25000) as got:
        page.click('#preset-work-panel button:has-text("Salvar alterações")')
    return got.value.status


def revision_of(page):
    text = identity_text(page).replace('\n', ' ')
    return text.split('revisão')[1].strip().split(' ')[0]


def dump_console(port):
    os.makedirs(RUNS, exist_ok=True)
    with open(os.path.join(RUNS, f'console-ui-{port}.log'), 'w', encoding='utf-8', newline='\n') as handle:
        handle.write('\n'.join(console_lines) + '\n')


def main(port):
    base = f'http://127.0.0.1:{port}'
    media_abs = os.path.join(k.ROOT, *k.MEDIA_DIR.split('/'))
    shutil.rmtree(os.path.join(k.ROOT, '.workspace', 'studio', 'works', WORK_ID), ignore_errors=True)
    shutil.rmtree(media_abs, ignore_errors=True)
    for name in ('abertura', 'principal', 'recurso-a', 'recurso-b', 'selo'):
        k._media_file(f'{name}.png', 'blue')

    httpd, studio = video_studio.make_server(k.ROOT, port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    httpd2 = studio2 = None
    browsers = []
    proj = ''
    try:
        proj = k._http_json(f'{base}/api/projects/create', 'POST', {
            'schemaVersion': 1, 'id': 'ui-preset-reopen-proj', 'name': 'UI Reabertura L',
            'locale': 'pt-BR', 'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao',
            'assetRoot': k.MEDIA_DIR,
            'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
            'outputProfiles': ['instagram-reels-video'],
        })['path']
        used = k._http_json(f'{base}/api/presets/use', 'POST', k._use_body(
            workId=WORK_ID, project=proj, name='Reabertura L (UI)',
            narration={'s1-abertura': 'Abertura criada pelo formulario do modelo.'}))
        note('seed', f"trabalho {used['work']['id']} · instancia {used['work']['preset']['instanceFile']}")

        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            browsers.append(browser)
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            watch(page)
            page.goto(base + '/', wait_until='load', timeout=60000)
            open_modelos(page)
            note('passo 1', 'area "Modelos comerciais" aberta com o cartao do modelo e a lista de trabalhos')
            shot(page, 'l-01-catalogo.png')

            pick_work(page)
            text = identity_text(page)
            assert 'estado instanciado' in text, text[:400]
            assert revision_of(page) == '1', text[:400]
            assert 'arquivo conforme o registro' in text, text[:400]
            assert 'Tenant marca-salao' in text and 'marca-salao' in text, text[:400]
            assert 'validate-preset-cli' in text, text[:400]
            assert 'Histórico de gravações' in text, text[:400]
            note('passo 2', 'cartao de identidade: estado "instanciado", revisao 1, arquivo conforme o registro')
            shot(page, 'l-02-identidade.png', IDENTITY, contains='estado instanciado')

            page.fill('#preset-field-hook-titulo', 'Agenda por pessoa')
            page.fill('#preset-panel-narr-s1-abertura', 'Cada pessoa abre a semana em um painel so.')
            note('passo 3a', f'POST /api/presets/save respondeu HTTP {click_save(page)}')
            wait_badge(page, 'estado regravado.*revis[ãa]o 2', 'passo 3')
            assert not page.query_selector('.preset-save-error'), 'salvamento legitimo virou erro'
            assert 'criado' in identity_text(page) and 'editado' in identity_text(page)
            note('passo 3b', 'historico do cartao traz as duas acoes: criado e editado')
            shot(page, 'l-03-salvo.png', IDENTITY, contains='estado regravado')

            # L.2: o proprio input limita o comprimento (maxlength=20), entao texto longo demais
            # nao chega a sair do formulario. A recusa de contrato alcancavel pelo painel e o
            # obrigatorio vazio; a recusa por tamanho fica provada no proof HTTP.
            page.fill('#preset-field-hook-titulo', 'X' * 40)
            clamped = page.input_value('#preset-field-hook-titulo')
            assert len(clamped) == 20, clamped
            note('passo 4a', f'input com maxlength devolve {len(clamped)} caracteres dos 40 digitados: '
                             'valor fora do limite nao e submetido pelo formulario')
            page.fill('#preset-field-cta-encerramento', '')
            note('passo 4c', f'POST /api/presets/save recusou com HTTP {click_save(page)}')
            wait_save_error(page)
            err = page.inner_text('.preset-save-error')
            note('passo 4-texto', err.replace('\n', ' ')[:220])
            assert 'continua a mesma' in err, err[:400]
            assert page.input_value('#preset-field-hook-titulo') == 'X' * 20, \
                'a recusa nao pode descartar o que o operador digitou'
            assert revision_of(page) == '2', 'recusa nao conta como salvamento'
            still = k._http_json(f'{base}/api/works/preset?workId={WORK_ID}')
            assert still['identity']['revision'] == 2, still['identity']
            assert still['instance']['values'].get('cta-encerramento'), 'recusa esvaziou o arquivo gravado'
            note('passo 4b', 'recusa exibida na caixa de erro, formulario preservado, revisao segue 2 '
                             'e o arquivo no disco mantem o CTA anterior')
            shot(page, 'l-04-recusa.png', '.preset-save-error', contains='continua a mesma')

            page.click('#preset-work-panel button:has-text("Descartar edição")')
            page.wait_for_function("() => (document.querySelector('#preset-field-hook-titulo') || {}).value"
                                   " === 'Agenda por pessoa'", timeout=25000)
            assert page.input_value('#preset-field-cta-encerramento'), 'descartar nao reocupou o CTA do disco'
            note('passo 5', 'descartar recarrega a instancia gravada: titulo e CTA voltam ao valor do disco')
            shot(page, 'l-05-descartado.png', FORM, contains='Salvar alterações')
            with page.expect_response(lambda r: '/api/presets/validate' in r.url, timeout=25000) as got:
                page.click('#preset-btn-validate')
            note('passo 6a', f'botao revalidar chamou POST /api/presets/validate: HTTP {got.value.status}')
            wait_text(page, '#preset-validation-block', 'contract is valid|Instância|válida', 'passo 6b')
            browser.close()
            browsers.pop()

        studio.close()
        httpd.shutdown()
        httpd.server_close()
        httpd2, studio2 = video_studio.make_server(k.ROOT, port)
        threading.Thread(target=httpd2.serve_forever, daemon=True).start()
        note('passo 7', 'servidor reiniciado de verdade na mesma porta (nada de memoria de tela)')

        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            browsers.append(browser)
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            watch(page)
            page.goto(base + '/', wait_until='load', timeout=60000)
            open_modelos(page)
            pick_work(page)
            assert page.input_value('#preset-field-hook-titulo') == 'Agenda por pessoa', 'parametro nao persistiu'
            assert page.input_value('#preset-panel-narr-s1-abertura') == 'Cada pessoa abre a semana em um painel so.'
            # O <select> de midia e preenchido pela biblioteca assincrona: esperar
            # estabilizar antes de ler, em vez de exigir sincronia da tela.
            page.wait_for_function("""() => {
                const el = document.querySelector('#preset-slot-captura-principal');
                return !!el && el.value.endsWith('principal.png');
            }""", timeout=25000)
            assert 'instância gravada' in page.inner_text('#preset-work-panel')
            assert 'arquivo conforme o registro' in identity_text(page)
            note('passo 8', 'reaberto apos o reinicio: titulo, narracao e midia voltam gravados no formulario')
            shot(page, 'l-06-reaberto.png', FORM, contains='Salvar alterações')

            page.fill('#preset-field-hook-titulo', 'Duas telas por dia')
            note('passo 9a', f'POST /api/presets/save respondeu HTTP {click_save(page)}')
            wait_badge(page, 'revis[ãa]o 3', 'passo 9')
            note('passo 9b', 'a edicao continuou sobre a instancia reaberta, sem duplicar o trabalho')
            shot(page, 'l-07-revisao3.png', IDENTITY, contains='revisão 3')

            panel = page.inner_text('#preset-work-panel')
            assert 'allowlist' in panel.lower(), panel[-500:]
            assert 'render' in panel.lower() and 'fila' in panel.lower(), 'saida continua pela Fila de Producao'
            assert not page.query_selector('#preset-work-panel button:has-text("Exportar agora")')
            note('passo 10', 'saida segue pela Fila de Producao (allowlist liberada na HF-FIRST-02); nenhum botao de render na area de modelos')
            shot(page, 'l-08-exportacao.png', '#preset-work-panel .review-card:has-text("Fila de Produção")',
                 contains='Fila de Produção')
            browser.close()
            browsers.pop()

        final = k._http_json(f'{base}/api/works/preset?workId={WORK_ID}')
        assert final['identity']['revision'] == 3, final['identity']
        assert final['identity']['matches'] is True, final['identity']
        assert [h['action'] for h in final['identity']['history']] == ['criado', 'editado', 'editado']
        assert final['instance']['values']['hook-titulo'] == 'Duas telas por dia', final['instance']
        note('passo 11', 'estado no disco apos o ciclo: revisao 3, tres entradas de historico, '
                         f"digest {final['identity']['manifestSha256'][:12]}… batendo com o arquivo")
        assert not os.path.exists(os.path.join(k.ROOT, '.workspace', 'studio', 'works', WORK_ID,
                                               'preset-instance.next.json'))
        note('passo 12', 'nenhum arquivo de conferencia ficou no trabalho')

        note('chamadas', json.dumps(calls, ensure_ascii=False))
        dump_console(port)
        errors = [ln for ln in console_lines if ln.startswith('error') or ln.startswith('pageerror')]
        unexpected = []
        for ln in errors:
            # O ciclo L recusa edicoes de proposito: 400/409 esperado no console nao e erro de pagina.
            if 'favicon' in ln or ('Failed to load resource' in ln and 'status of 4' in ln):
                continue
            unexpected.append(ln)
        print('console-errors:', json.dumps(errors, ensure_ascii=False))
        assert not unexpected, unexpected
        with open(os.path.join(RUNS, 'l-navegador.json'), 'w', encoding='utf-8', newline='\n') as handle:
            json.dump(report, handle, ensure_ascii=False, indent=2)
        print('studio-preset-reopen UI proof ok')
        return 0
    finally:
        if console_lines:
            dump_console(port)
        for srv, http in ((studio, httpd), (studio2, httpd2)):
            try:
                if http is not None:
                    srv.close()
                    http.shutdown()
                    http.server_close()
            except OSError:
                pass
        shutil.rmtree(os.path.join(k.ROOT, '.workspace', 'studio', 'works', WORK_ID), ignore_errors=True)
        shutil.rmtree(media_abs, ignore_errors=True)
        p_abs = os.path.join(k.ROOT, *proj.split('/')) if proj else ''
        if p_abs and os.path.exists(p_abs):
            os.remove(p_abs)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8819)
    raise SystemExit(main(parser.parse_args().port))

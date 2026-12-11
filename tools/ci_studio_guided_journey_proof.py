"""Homologacao em navegador real da jornada do modo guiado (HF-FIRST-02, Fase 03).

Percorre pela interface real: criar trabalho guiado (Marca Salao e Multitrack Hub),
briefing com persistencia na navegacao entre etapas, erro controlado e correcao,
estado honesto de preview (plano sem FFmpeg), preparo de exportacao com a
correcao D5 (um destino padrao por perfil no lote) e reabertura apos recarregar.
Nao renderiza, nao publica e nao agenda: a exportacao e so preparada/conferida.

Uso local (mesmos pre-requisitos de tools/tests/ci_studio_astryx_browser.py):
  pip install playwright
  python -m playwright install chromium
  python tools/ci_studio_guided_journey_proof.py [--port 8831]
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

import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

RUNS = os.path.join(ROOT, '.workspace', 'logs', 'hf02-guided', 'runs')
SHOTS = os.path.join(RUNS, 'shots')
report = []
console_lines = []
created = []


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def shot(page, name, sel=None, contains=None):
    os.makedirs(SHOTS, exist_ok=True)
    target = os.path.join(SHOTS, name)
    if sel:
        loc = page.locator(sel).first
        if contains:
            text = loc.inner_text()
            assert contains in text, f'{sel} nao contem {contains!r}: {text[:200]}'
        try:
            loc.scroll_into_view_if_needed(timeout=5000)
            page.wait_for_timeout(350)
            loc.screenshot(path=target)
        except Exception:
            page.screenshot(path=target)
    else:
        page.screenshot(path=target)
    note('captura', os.path.relpath(target, ROOT).replace(os.sep, '/'))


def guided_step_text(page, marker):
    return page.evaluate("""(m) => {
        const items = [...document.querySelectorAll('#guided-steps .guided-step')];
        const li = items.find(i => i.innerText.includes(m));
        return li ? li.innerText.replace(/\\s+/g, ' ') : null;
    }""", marker)


def wait_guided(page, marker, expect, label, timeout=25000):
    page.wait_for_function("""([m, e]) => {
        const items = [...document.querySelectorAll('#guided-steps .guided-step')];
        const li = items.find(i => i.innerText.includes(m));
        return !!li && li.innerText.includes(e);
    }""", arg=[marker, expect], timeout=timeout)
    note(label, guided_step_text(page, marker)[:220])


def http_json(path, method='GET', body=None):
    import urllib.request
    data = json.dumps(body).encode() if body is not None else None
    headers = {}
    if body is not None:
        headers['Content-Type'] = 'application/json'
        headers['Origin'] = path.split('/api/')[0]
    req = urllib.request.Request(path, data=data, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.load(resp)


def create_work(page, base, work_id, name, tenant, template):
    page.goto(base + '/', wait_until='load', timeout=60000)
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1500)
    # Selecionar o tenant pela UI do cabecalho (como o operador): o trabalho
    # nasce no tenant selecionado ali; selecionar so via API divergiria.
    page.wait_for_function("""() => {
        const s = document.getElementById('studio-tenant-select');
        return s && [...s.options].some(o => o.value === arguments);
    }""".replace('arguments', repr(tenant)), timeout=30000)
    page.select_option('#studio-tenant-select', tenant)
    page.wait_for_timeout(1200)
    assert page.input_value('#studio-tenant-select') == tenant
    page.fill('#work-name', name)
    page.fill('#work-id', work_id)
    proj_values = page.evaluate("""() => [...document.querySelectorAll('#work-project option')].map(o => o.value)""")
    proj = next((v for v in proj_values if tenant.split('-')[0] in v), proj_values[0] if proj_values else '')
    page.select_option('#work-project', proj)
    page.select_option('#work-template', template)
    page.select_option('#work-mode', 'guided')
    created.append(work_id)
    page.click('#btn-create-work')
    page.wait_for_function("""() => {
        const s = document.getElementById('sec-guided');
        return s && !s.hidden && document.querySelectorAll('#guided-steps .guided-step').length === 8;
    }""", timeout=60000)
    page.wait_for_selector('#mode-video', state='visible', timeout=30000)
    note('criar', f'{work_id} criado em modo guiado (tenant {tenant}, projeto {proj})')
    work = http_json(f'{base}/api/works/open?id={work_id}').get('work') or {}
    assert work.get('productionMode') == 'guided', work.get('productionMode')
    assert work.get('tenantId') == tenant, work.get('tenantId')
    assert page.input_value('#studio-tenant-select') == tenant, 'cabecalho de tenant divergente do trabalho aberto'
    return work


IDEA = 'Mostrar em cenas curtas como a agenda do salao se organiza (demonstracao sintetica HF02).'
OBJECTIVE = 'Homologar a jornada guiada do Video Studio'


def fill_briefing(page, idea=IDEA, objective=OBJECTIVE):
    page.fill('#p-idea-text', idea)
    page.fill('#p-b-product', 'Marca Salao (demonstracao sintetica HF02)')
    page.fill('#p-b-audience', 'Donos de salao de beleza')
    page.fill('#p-b-objective', objective)
    page.fill('#p-b-core', 'Agenda organizada em um painel so')
    page.fill('#p-b-evidence', 'Tela ficticia de demonstracao, sem dados pessoais')
    page.fill('#p-b-cta', 'Conheca o Marca Salao no site oficial')
    page.fill('#p-b-tone', 'Pratico, direto, sem jargao')


def journey(page, base, work_id, slug):
    # O painel guiado vive no modo Planejamento: ativar a aba antes de usa-lo.
    # Esperar a leitura assincrona do planejamento terminar antes de digitar:
    # a hidratacao posterior sobrescreve os campos (corrida real do painel).
    with page.expect_response(lambda r: '/api/works/planning?' in r.url and r.status == 200, timeout=30000):
        page.click('#mode-planning-btn')
    page.wait_for_selector('#mode-planning', state='visible', timeout=20000)
    page.wait_for_selector('#sec-guided', state='visible', timeout=20000)
    page.wait_for_timeout(600)
    # Acessibilidade: navegar por Tab ate um botao do roteiro e conferir o
    # indicador de foco visivel (regressao HF02: outline ausente).
    page.evaluate('() => document.body.focus()')
    focus_visible = False
    for _ in range(60):
        page.keyboard.press('Tab')
        got = page.evaluate("""() => {
            const el = document.activeElement;
            if (!el || el.tagName !== 'BUTTON' || !el.closest('#guided-steps')) return null;
            const cs = getComputedStyle(el);
            return {text: el.innerText.trim(), outline: cs.outlineStyle, shadow: cs.boxShadow !== 'none'};
        }""")
        if got:
            focus_visible = got['outline'] != 'none' or got['shadow']
            note('a11y-foco', f"botao {got['text']!r} focado por Tab; outline={got['outline']} sombra={got['shadow']}")
            break
    assert focus_visible, 'botao guiado focado por teclado sem indicador visivel'
    # Passo 2: briefing com ida/volta entre etapas do planejamento.
    page.click('#p-stage-btn-briefing')
    page.wait_for_selector('#p-stage1-section', timeout=20000)
    fill_briefing(page)
    page.click('#p-btn-save-stage1')
    wait_guided(page, '2. Ideia e briefing', 'registrado', 'passo2-briefing')
    shot(page, f'{slug}-01-briefing.png', '#sec-guided', contains='Ideia e briefing')

    page.click('#p-stage-btn-apply')
    page.wait_for_timeout(600)
    page.click('#p-stage-btn-briefing')
    page.wait_for_timeout(600)
    assert 'organiza' in page.input_value('#p-idea-text'), 'briefing perdido ao navegar entre etapas'
    assert page.input_value('#p-b-objective') == 'Homologar a jornada guiada do Video Studio'
    note('passo2-navegacao', 'ideia e objetivo preservados apos ir a etapa 3 e voltar')

    # Erro controlado e correcao (passo 6 da jornada): esvaziar ideia/objetivo
    # deve produzir recusa visivel do servidor ou o estado pendente no painel.
    page.fill('#p-idea-text', '')
    page.fill('#p-b-objective', '')
    page.click('#p-btn-save-stage1')
    page.wait_for_timeout(1500)
    err_text = page.evaluate("""() => {
        const b = document.getElementById('p-error-box');
        return b && !b.hidden ? (b.innerText || '').replace(/\\s+/g, ' ').slice(0, 220) : '';
    }""")
    step_now = guided_step_text(page, '2. Ideia e briefing') or ''
    note('passo6-erro-controlado', f'erro_visivel={err_text!r} passo={step_now[:160]!r}')
    assert err_text or 'Briefing pendente' in step_now, 'esvaziar o briefing nao produziu recusa nem estado pendente'
    fill_briefing(page)
    page.click('#p-btn-save-stage1')
    wait_guided(page, '2. Ideia e briefing', 'registrado', 'passo6-corrigido')

    # Passo 3/4: estado de formato/preset e cenas do modelo inicial.
    note('passo3-formato-preset', guided_step_text(page, '3. Formato e preset')[:220])
    note('passo4-cenas', guided_step_text(page, '4. Cenas e textos')[:220])

    # O botao do passo 3 precisa trocar para o modo Modelos comerciais (a secao
    # alvo vive em outro modo; so rolar a pagina nao surte efeito visivel).
    page.locator('.guided-step', has_text='3. Formato e preset').get_by_role('button', name='Escolher preset').click()
    page.wait_for_selector('#mode-presets', state='visible', timeout=20000)
    note('passo3-modo', 'botao "Escolher preset" ativou o modo Modelos comerciais')
    shot(page, f'{slug}-02-preset-library.png')

    # Passo 5: preview honesto por plano (sem FFmpeg; nao e render).
    page.click('#mode-planning-btn')
    page.wait_for_selector('#mode-planning', state='visible', timeout=20000)
    page.locator('.guided-step', has_text='5. Preview').get_by_role('button', name='Ver preview').click()
    page.wait_for_selector('#sec-preview', state='visible', timeout=20000)
    note('passo5-modo', 'botao "Ver preview" ativou o modo Videos na secao de preview')
    page.click('#btn-preview')
    page.wait_for_function("""() => {
        const o = document.getElementById('preview-output');
        return o && o.innerText.trim().length > 0;
    }""", timeout=30000)
    page.evaluate('() => { if (typeof renderGuidedMode === "function") renderGuidedMode(); }')
    note('passo5-preview-plano', guided_step_text(page, '5. Preview')[:220])
    shot(page, f'{slug}-02-preview-plano.png', '#sec-preview', contains='Prévia')

    # Passo 7 (preparo, sem renderizar): secao de exportacao e plano D5 via API local.
    page.click('#mode-video-btn')
    page.wait_for_selector('#sec-export', state='visible', timeout=20000)
    opts = page.evaluate("""() => [...document.querySelectorAll('#export-profile option')].map(o => o.value)""")
    note('passo7-exportacao', f'perfis oferecidos no preparo: {opts}')
    plan = http_json(base + '/api/queue/plan', 'POST', {'workIds': [work_id]})
    items = plan.get('items') or plan.get('plan') or []
    defaults = []
    for it in items if isinstance(items, list) else []:
        for d in (it.get('destinations') or []):
            if d.get('selectedByDefault'):
                defaults.append((it.get('profileId') or it.get('profile'), d.get('engine') or d.get('tool')))
    note('passo7-D5', f'destinos padrao por perfil no lote: {defaults}')
    for prof in {p for p, _ in defaults}:
        same = [e for p, e in defaults if p == prof]
        assert len(same) == 1, f'D5 violado: perfil {prof} com destinos padrao {same}'

    # Passo 8: salvar, recarregar a pagina e reabrir o trabalho.
    page.evaluate('() => { if (typeof saveWork === "function") saveWork(false); }')
    page.wait_for_timeout(1500)
    page.reload(wait_until='load')
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1500)
    page.evaluate("""(id) => { if (typeof openWork === 'function') openWork(id); }""", work_id)
    try:
        page.wait_for_function("""() => { const s = document.getElementById('sec-guided'); return s && !s.hidden; }""", timeout=15000)
    except Exception:
        row = page.locator('tr', has_text=work_id).get_by_role('button', name='Reabrir')
        row.click()
        page.wait_for_function("""() => { const s = document.getElementById('sec-guided'); return s && !s.hidden; }""", timeout=30000)
    page.click('#mode-planning-btn')
    page.wait_for_selector('#mode-planning', state='visible', timeout=20000)
    page.click('#p-stage-btn-briefing')
    page.wait_for_timeout(800)
    assert 'organiza' in page.input_value('#p-idea-text'), 'briefing nao persistiu apos reabrir'
    assert page.input_value('#p-b-objective') == 'Homologar a jornada guiada do Video Studio'
    again = http_json(f'{base}/api/works/open?id={work_id}').get('work') or {}
    assert again.get('productionMode') == 'guided', again.get('productionMode')
    note('passo8-reabertura', 'trabalho guiado reaberto apos reload: briefing, modo e painel preservados')
    shot(page, f'{slug}-03-reaberto.png', '#sec-guided', contains='Salvar e reabrir')


def main(port):
    base = f'http://127.0.0.1:{port}'
    httpd, studio = video_studio.make_server(ROOT, port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            page.on('console', lambda m: console_lines.append(f'{m.type}: {m.text}'))
            page.on('pageerror', lambda e: console_lines.append(f'pageerror: {e}'))
            page.on('request', lambda r: (
                note('save-payload', (r.post_data or '')[:260])
                if '/planning/save' in r.url else None))

            create_work(page, base, 'hf02-guided-ms', 'HF02 Jornada Marca Salao', 'marca-salao', 'marca-salao')
            shot(page, 'ms-00-guiado-criado.png', '#sec-guided', contains='Modo guiado')
            journey(page, base, 'hf02-guided-ms', 'ms')

            create_work(page, base, 'hf02-guided-mth', 'HF02 Jornada Multitrack', 'multitrack-hub', 'multitrack-hub')
            journey(page, base, 'hf02-guided-mth', 'mth')

            ms = (http_json(base + '/api/works/open?id=hf02-guided-ms').get('work') or {})
            assert ms.get('productionMode') == 'guided', 'trabalho da primeira marca foi contaminado pela segunda'
            note('isolamento', 'trabalho marca-salao preservado apos a jornada multitrack-hub')
            browser.close()

        errors = [ln for ln in console_lines if ln.startswith('error') or ln.startswith('pageerror')]
        unexpected = [ln for ln in errors if 'favicon' not in ln and 'status of 4' not in ln]
        print('console-errors:', json.dumps(errors, ensure_ascii=False)[:1200])
        assert not unexpected, unexpected
        os.makedirs(RUNS, exist_ok=True)
        with open(os.path.join(RUNS, 'guided-journey.json'), 'w', encoding='utf-8', newline='\n') as handle:
            json.dump(report, handle, ensure_ascii=False, indent=2)
        print('studio-guided-journey proof ok')
        return 0
    finally:
        try:
            studio.close()
            httpd.shutdown()
            httpd.server_close()
        except OSError:
            pass
        for wid in created:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8831)
    raise SystemExit(main(parser.parse_args().port))

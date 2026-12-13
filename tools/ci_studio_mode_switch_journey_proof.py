"""Jornada de integracao dos tres modos (HF-FIRST-05).

Prova em navegador real, com stub local de LLM (nenhuma chamada externa):
criar no guiado -> salvar briefing -> trocar para o avancado (mesmo trabalho)
-> editar cena -> trocar para o guiado (draft preservado) -> trocar para o
Criativo IA -> gerar proposta (stub) -> editar sem salvar -> trocar para o
avancado (nada aplicado) -> voltar ao Criativo IA (par estagiado preservado
no historico) -> recarregar e conferir modo/draft/briefing persistidos.
Inclui perna Multitrack de isolamento. Nao renderiza.

Uso:
  python tools/ci_studio_mode_switch_journey_proof.py [--port 9021]
"""

import argparse
import json
import os
import shutil
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

RUNS = os.path.join(ROOT, '.workspace', 'logs', 'hf05-modes', 'runs')
SHOTS = os.path.join(RUNS, 'shots')
report = []
created = []

CAPTION_MARKER = 'Legenda integrada HF05'
OBJECTIVE = 'Homologar a integracao dos tres modos'


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def shot(page, name, sel=None):
    os.makedirs(SHOTS, exist_ok=True)
    target = os.path.join(SHOTS, name)
    try:
        page.locator(sel).first.screenshot(path=target) if sel else page.screenshot(path=target)
    except Exception:
        page.screenshot(path=target)
    note('captura', os.path.relpath(target, ROOT).replace(os.sep, '/'))


def http_open(base, work_id):
    import urllib.request
    with urllib.request.urlopen(f'{base}/api/works/open?id={work_id}', timeout=90) as resp:
        return json.load(resp)


class _StubHandler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):
        length = int(self.headers.get('Content-Length') or 0)
        raw = self.rfile.read(length).decode('utf-8', 'replace')
        try:
            body = json.loads(raw)
        except ValueError:
            body = {}
        prop = {
            'concept': 'Agenda inteligente para profissionais de beleza',
            'objective': 'Converter profissionais para o agendamento online',
            'audience': 'Profissionais de beleza',
            'tone': 'Comercial moderno',
            'coreMessage': 'Menos mensagens, mais atendimentos',
            'hook': 'Sua agenda ainda depende de mensagens?',
            'profileId': 'instagram-reels-video',
            'presetId': 'pc-saas-product-showcase',
            'scenes': [
                {'narrativeFunction': 'hook', 'durationMs': 4000,
                 'caption': 'Sua agenda ainda depende de mensagens?',
                 'narration': 'Sua agenda ainda depende de mensagens?'},
                {'narrativeFunction': 'demonstration', 'durationMs': 6000,
                 'caption': 'A rotina em uma tela', 'narration': 'A rotina em uma tela.'},
                {'narrativeFunction': 'explanation', 'durationMs': 5000,
                 'caption': 'Dois pontos da tela', 'narration': 'Dois pontos da tela.'},
                {'narrativeFunction': 'proof', 'durationMs': 6000,
                 'caption': 'O que muda no dia', 'narration': 'O que muda no dia.'},
                {'narrativeFunction': 'cta', 'durationMs': 4000,
                 'caption': 'Conheça o sistema', 'narration': 'Conheça o Marca Salão.'},
            ],
            'cta': 'Conheça o Marca Salão',
            'captionPost': {'title': 'Agenda inteligente',
                            'postText': 'Menos mensagens. Mais atendimentos.',
                            'hashtags': '#MarcaSalao'},
        }
        payload = {'model': body.get('model') or 'stub-1',
                   'choices': [{'message': {'content': json.dumps(prop, ensure_ascii=False)}}],
                   'usage': {'prompt_tokens': 10, 'completion_tokens': 10, 'total_tokens': 20}}
        data = json.dumps(payload, ensure_ascii=False).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def create_work(page, base, work_id, name, tenant, template, mode):
    page.goto(base + '/', wait_until='load', timeout=60000)
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1500)
    page.wait_for_function("""(t) => {
        const s = document.getElementById('studio-tenant-select');
        return s && [...s.options].some(o => o.value === t);
    }""", arg=tenant, timeout=30000)
    page.select_option('#studio-tenant-select', tenant)
    page.wait_for_timeout(1200)
    vals = page.evaluate("""() => [...document.querySelectorAll('#work-project option')].map(o => o.value)""")
    proj = next((v for v in vals if tenant.split('-')[0] in v), vals[0] if vals else '')
    page.select_option('#work-project', proj)
    page.select_option('#work-template', template)
    page.select_option('#work-mode', mode)
    page.fill('#work-name', name)
    page.fill('#work-id', work_id)
    created.append(work_id)
    page.click('#btn-create-work')
    page.wait_for_selector('#mode-video', state='visible', timeout=60000)
    work = http_open(base, work_id).get('work') or {}
    assert work.get('productionMode') == mode, work.get('productionMode')
    note('criar', f'{work_id} criado em modo {mode} (tenant {tenant})')
    return work


def switch_mode(page, target):
    btn = page.locator(f'#btn-mode-{target}')
    btn.scroll_into_view_if_needed(timeout=15000)
    btn.click()
    sec = {'guided': '#sec-guided', 'ai-creative': '#sec-creative', 'advanced': '#sec-advanced'}[target]
    page.wait_for_selector(sec, state='visible', timeout=30000)
    page.wait_for_timeout(600)
    note('troca', f'modo ativo apos troca: {page.locator("#mode-switch-current").inner_text()[:120]}')


def main(port):
    stub = ThreadingHTTPServer(('127.0.0.1', 0), _StubHandler)
    stub_port = stub.server_address[1]
    threading.Thread(target=stub.serve_forever, daemon=True).start()
    env_keys = ('STUDIO_LLM_ENABLED', 'STUDIO_LLM_ENDPOINT', 'STUDIO_LLM_MODEL', 'STUDIO_LLM_TIMEOUT_SEC')
    saved_env = {k: os.environ.get(k) for k in env_keys}
    os.environ['STUDIO_LLM_ENABLED'] = '1'
    os.environ['STUDIO_LLM_ENDPOINT'] = f'http://127.0.0.1:{stub_port}/v1/chat/completions'
    os.environ['STUDIO_LLM_MODEL'] = 'stub-modes-1'
    os.environ['STUDIO_LLM_TIMEOUT_SEC'] = '30'
    base = f'http://127.0.0.1:{port}'
    httpd, studio = video_studio.make_server(ROOT, port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))

            # MS: guiado -> avancado (edita cena) -> guiado (draft preservado)
            create_work(page, base, 'hf05-modes-ms', 'HF05 Tres Modos MS', 'marca-salao', 'marca-salao', 'guided')
            page.click('#mode-planning-btn')
            page.wait_for_selector('#sec-mode-switch', state='visible', timeout=30000)
            page.wait_for_selector('#sec-guided', state='visible', timeout=30000)
            assert page.locator('#btn-mode-guided').is_disabled(), 'botao do modo atual deveria estar desabilitado'
            page.fill('#p-idea-text', 'Mostrar a agenda organizada em cenas curtas (demo HF05).')
            page.fill('#p-b-objective', OBJECTIVE)
            page.click('#p-btn-save-stage1')
            page.wait_for_timeout(1500)
            note('guiado-briefing', 'briefing salvo no modo guiado')

            switch_mode(page, 'advanced')
            assert page.locator('#sec-guided').is_hidden()
            assert page.input_value('#p-b-objective') == OBJECTIVE, 'briefing perdido na troca guiado->avancado'
            scene_id = page.evaluate("() => String((draft.scenes || [])[0].id)")
            page.locator(f'#advanced-timeline [data-scene-id="{scene_id}"]').first.click()
            page.fill('#advanced-f-caption', CAPTION_MARKER)
            page.fill('#advanced-f-narration', 'Naracao integrada HF05 editada no avancado.')
            page.wait_for_timeout(500)
            note('avancado-edicao', f'cena {scene_id} editada no workspace avancado')
            shot(page, 'ms-01-avancado.png', '#sec-advanced')

            switch_mode(page, 'guided')
            assert page.locator('#sec-advanced').is_hidden()
            data = http_open(base, 'hf05-modes-ms')
            assert data['work']['productionMode'] == 'guided', data['work'].get('productionMode')
            scene = next(s for s in data['videoRequest']['scenes'] if str(s['id']) == scene_id)
            assert scene.get('caption') == CAPTION_MARKER, scene
            assert 'Naracao integrada HF05' in (scene.get('narration') or ''), scene
            note('avancado->guiado', 'draft editado no avancado persistido e preservado no guiado')

            # -> Criativo IA (stub): gera, suja sem salvar, troca (nada aplicado), volta
            switch_mode(page, 'ai-creative')
            with page.expect_response(lambda r: '/api/works/planning?' in r.url and r.status == 200, timeout=30000):
                page.click('#p-btn-refresh')
            page.wait_for_timeout(800)
            page.fill('#creative-instruction', 'Video vertical apresentando o agendamento online.')
            page.click('#btn-creative-generate')
            page.wait_for_selector('#creative-proposal', state='visible', timeout=60000)
            page.fill('#creative-f-hook', 'Hook nao salvo HF05')
            page.wait_for_function("""() => {
                const b = document.getElementById('btn-creative-accept');
                return b && b.disabled;
            }""", timeout=15000)
            note('criativo-stub', 'proposta gerada pelo stub; edicao nao salva trava o aceite')
            switch_mode(page, 'advanced')
            plan = page.evaluate("""async (id) => {
                const d = await fetch('/api/works/planning?id=' + encodeURIComponent(id)).then(r => r.json());
                return d.planning || {};
            }""", 'hf05-modes-ms')
            assert plan.get('briefing', {}).get('objective') == OBJECTIVE, plan.get('briefing')
            hist = plan.get('suggestionHistory') or []
            assert any((r.get('creativeProposal') or {}).get('pairId') for r in hist), 'par estagiado sumiu do historico'
            note('criativo->avancado', 'edicao nao salva NAO aplicada; par estagiado preservado no historico')

            switch_mode(page, 'ai-creative')
            page.wait_for_timeout(800)
            # Mesmo trabalho: a proposta estagiada permanece visivel, com a
            # edicao nao salva preservada e o aceite ainda travado (dirty).
            # (Limpeza por ID so ocorre ao trocar de TRABALHO — journeys 03G.)
            volta = page.evaluate("""() => {
                const hook = document.getElementById('creative-f-hook');
                const b = document.getElementById('btn-creative-accept');
                return {hook: hook ? hook.value : null, acceptDisabled: b ? b.disabled : null};
            }""")
            assert volta['hook'] == 'Hook nao salvo HF05', volta
            assert volta['acceptDisabled'] is True, volta
            note('volta-criativo', 'mesmo trabalho: proposta e edicao nao salva preservadas; aceite segue travado')

            # Estado final: avancado + reload + persistencia
            switch_mode(page, 'advanced')
            page.reload(wait_until='load')
            page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
            page.wait_for_timeout(1500)
            page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", 'hf05-modes-ms')
            page.wait_for_function('() => !!(window.planningOverview && window.planningOverview.planning)', timeout=60000)
            page.click('#mode-planning-btn')
            page.wait_for_selector('#sec-advanced', state='visible', timeout=30000)
            assert page.input_value('#p-b-objective') == OBJECTIVE
            final = http_open(base, 'hf05-modes-ms')
            assert final['work']['productionMode'] == 'advanced'
            fscene = next(s for s in final['videoRequest']['scenes'] if str(s['id']) == scene_id)
            assert fscene.get('caption') == CAPTION_MARKER, fscene
            note('reabertura', 'modo advanced, briefing e cena editada persistidos apos reload')

            # MTH: isolamento entre marcas na troca de modos
            create_work(page, base, 'hf05-modes-mth', 'HF05 Tres Modos MTH', 'multitrack-hub', 'multitrack-hub', 'advanced')
            page.click('#mode-planning-btn')
            page.wait_for_selector('#sec-mode-switch', state='visible', timeout=30000)
            switch_mode(page, 'guided')
            mth = http_open(base, 'hf05-modes-mth').get('work') or {}
            assert mth.get('productionMode') == 'guided' and mth.get('tenantId') == 'multitrack-hub', mth
            ms = http_open(base, 'hf05-modes-ms').get('work') or {}
            assert ms.get('productionMode') == 'advanced', ms.get('productionMode')
            note('isolamento', 'troca no MTH nao alterou o trabalho Marca Salao')
            shot(page, 'mth-01-modos.png', '#sec-mode-switch')
            browser.close()
            assert not errors, errors[:3]
        os.makedirs(RUNS, exist_ok=True)
        with open(os.path.join(RUNS, 'mode-switch-journey.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
        print('studio-mode-switch journey proof ok')
        return 0
    finally:
        for k, v in saved_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        try:
            studio.close()
            httpd.shutdown()
            httpd.server_close()
        except OSError:
            pass
        stub.shutdown()
        for wid in created:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=9021)
    raise SystemExit(main(parser.parse_args().port))

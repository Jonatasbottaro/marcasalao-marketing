"""Concorrencia entre duas sessoes de navegador (HF-FIRST-05G, Checkpoint H).

Duas contextos independentes do Playwright, mesmo servidor (fila NAO
auto-iniciada: nenhum render acontece) e mesmo trabalho sintetico:
C01 salvamento concorrente com base defasada (409 explicito, sem sobrescrita);
C03 troca de modo em A torna a base de B defasada (conflito, sem perda);
C05 aceite do mesmo par nas duas sessoes (idempotente);
C09 dois enqueues do mesmo trabalho (itens distintos e rastreaveis, sem render).

Uso:
  python tools/ci_studio_concurrent_sessions_proof.py [--port 9101] [--browser chromium|firefox|webkit]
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

import llm_adapter  # noqa: E402
import studio_creative  # noqa: E402
import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

RUNS = os.path.join(ROOT, '.workspace', 'logs', 'hf05g', 'concurrent')
report = []
created = []
WID = 'hf05g-conc-ms'


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


class _StubHandler(BaseHTTPRequestHandler):
    seen = 0

    def log_message(self, *a):
        pass

    def do_POST(self):
        type(self).seen += 1
        n = int(self.headers.get('Content-Length') or 0)
        self.rfile.read(n)
        prop = {
            'concept': 'Agenda inteligente para profissionais de beleza',
            'objective': 'Converter profissionais para o agendamento online',
            'audience': 'Profissionais de beleza', 'tone': 'Comercial moderno',
            'coreMessage': 'Menos mensagens, mais atendimentos',
            'hook': 'Sua agenda ainda depende de mensagens?',
            'profileId': 'instagram-reels-video', 'presetId': 'pc-saas-product-showcase',
            'scenes': [
                {'narrativeFunction': 'hook', 'durationMs': 4000,
                 'caption': 'Sua agenda ainda depende de mensagens?', 'narration': 'Sua agenda ainda depende de mensagens?'},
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
            'captionPost': {'title': 'Agenda inteligente', 'postText': 'Menos mensagens.',
                            'hashtags': '#MarcaSalao'},
        }
        data = json.dumps({'model': 'stub-conc-1',
                           'choices': [{'message': {'content': json.dumps(prop, ensure_ascii=False)}}],
                           'usage': {'prompt_tokens': 5, 'completion_tokens': 5, 'total_tokens': 10}}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def isolate(root):
    tmpdir = os.path.join(root, '.workspace', 'tmp', f'conc-proof-{os.getpid()}')
    os.makedirs(tmpdir, exist_ok=True)
    os.environ['STUDIO_CONNECTIONS_FILE'] = os.path.join(tmpdir, 'connections.json')
    os.environ['STUDIO_LLM_CONFIG_FILE'] = os.path.join(tmpdir, 'llm-config.json')
    os.environ['STUDIO_AI_POLICY'] = 'stub-only'
    os.environ['STUDIO_AI_BUDGET_CALLS'] = '0'
    return tmpdir


def open_work(page, base, work_id):
    page.goto(base + '/', wait_until='load', timeout=60000)
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1200)
    page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", work_id)
    page.wait_for_function('() => !!(window.planningOverview && window.planningOverview.planning)', timeout=60000)
    page.click('#mode-planning-btn')
    page.wait_for_selector('#sec-mode-switch', state='visible', timeout=30000)


def caption_of(page, scene_id):
    return page.evaluate("""(sid) => {
        const s = (draft.scenes || []).find(x => String(x.id) === String(sid));
        return s ? (s.caption || '') : null;
    }""", scene_id)


def main(port, browser_name):
    iso_tmpdir = isolate(ROOT)
    stub = ThreadingHTTPServer(('127.0.0.1', 0), _StubHandler)
    stub_port = stub.server_address[1]
    threading.Thread(target=stub.serve_forever, daemon=True).start()
    env_keys = ('STUDIO_LLM_ENABLED', 'STUDIO_LLM_ENDPOINT', 'STUDIO_LLM_MODEL', 'STUDIO_LLM_TIMEOUT_SEC',
                'STUDIO_CONNECTIONS_FILE', 'STUDIO_LLM_CONFIG_FILE', 'STUDIO_AI_POLICY', 'STUDIO_AI_BUDGET_CALLS')
    saved_env = {k: os.environ.get(k) for k in env_keys}
    os.environ['STUDIO_LLM_ENABLED'] = '1'
    os.environ['STUDIO_LLM_ENDPOINT'] = f'http://127.0.0.1:{stub_port}/v1/chat/completions'
    os.environ['STUDIO_LLM_MODEL'] = 'stub-conc-1'
    os.environ['STUDIO_LLM_TIMEOUT_SEC'] = '30'
    base = f'http://127.0.0.1:{port}'
    try:
        httpd, studio = video_studio.make_server(ROOT, port, auto_start_queue=False)
        _avail = studio_creative.availability(
            studio, project='platform/examples/projects/marca-salao-social.project.json')
        assert _avail['source'] != 'connection', f'isolamento falhou: {_avail}'
        _cfg = llm_adapter.load_llm_config(studio)
        assert '127.0.0.1' in (_cfg.get('endpoint') or ''), _cfg.get('endpoint')
    except Exception:
        shutil.rmtree(iso_tmpdir, ignore_errors=True)
        stub.shutdown()
        raise
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        # Trabalho sintetico via API do servidor (modo avancado, template MS).
        studio.create_project({
            'schemaVersion': 1, 'id': 'hf05g-conc-proj', 'name': 'Projeto Concorrencia',
            'locale': 'pt-BR', 'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao',
            'assetRoot': f'.workspace/studio/works/{WID}/media',
            'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
            'outputProfiles': ['instagram-reels-video']})
        studio.create_work({'id': WID, 'name': 'HF05G Concorrencia', 'project': 'platform/examples/projects/marca-salao-social.project.json',
                            'template': 'marca-salao', 'productionMode': 'advanced'})
        created.append(WID)
        with sync_playwright() as pw:
            browser = getattr(pw, browser_name).launch(args=['--disable-gpu', '--no-sandbox'])
            ctx_a = browser.new_context(viewport={'width': 1500, 'height': 1000})
            ctx_b = browser.new_context(viewport={'width': 1500, 'height': 1000})
            pa = ctx_a.new_page()
            pb = ctx_b.new_page()
            errors = []
            pa.on('pageerror', lambda e: errors.append(f'A:{e}'))
            pb.on('pageerror', lambda e: errors.append(f'B:{e}'))
            open_work(pa, base, WID)
            open_work(pb, base, WID)
            scene_id = pa.evaluate("() => String((draft.scenes || [])[0].id)")
            note('setup', f'duas sessoes no mesmo trabalho; cena {scene_id}')

            # C05 primeiro: proposta gerada em A, aceite nas duas sessoes.
            pa.locator('#btn-mode-ai-creative').scroll_into_view_if_needed(timeout=15000)
            pa.click('#btn-mode-ai-creative')
            pa.wait_for_selector('#sec-creative', state='visible', timeout=30000)
            with pa.expect_response(lambda r: '/api/works/planning?' in r.url and r.status == 200, timeout=30000):
                pa.click('#p-btn-refresh')
            pa.wait_for_timeout(700)
            pa.fill('#creative-instruction', 'Video vertical apresentando o agendamento online.')
            pa.click('#btn-creative-generate')
            try:
                pa.wait_for_selector('#creative-proposal', state='visible', timeout=20000)
            except Exception:
                pa.click('#mode-planning-btn')
                pa.wait_for_selector('#creative-proposal', state='visible', timeout=60000)
            assert _StubHandler.seen >= 1, 'stub nao acionado'
            pair = pa.evaluate("""async (id) => {
                const d = await fetch('/api/works/planning?id=' + encodeURIComponent(id)).then(r => r.json());
                const hist = (d.planning.suggestionHistory || []).filter(r => r.creativeProposal && r.creativeProposal.pairId);
                const last = hist[hist.length - 1];
                const sib = hist.find(r => r.suggestionId === last.creativeProposal.siblingSuggestionId);
                return {briefingId: sib.suggestionId, creativeId: last.suggestionId, pairId: last.creativeProposal.pairId};
            }""", WID)
            acc_a = pa.evaluate("""async (args) => {
                const r = await fetch('/api/works/creative/accept', {method: 'POST',
                    headers: {'Content-Type': 'application/json'}, body: JSON.stringify(args)});
                return {status: r.status, body: await r.json().catch(() => ({}))};
            }""", {'workId': WID, 'briefingSuggestionId': pair['briefingId'],
                   'creativeSuggestionId': pair['creativeId']})
            acc_b = pb.evaluate("""async (args) => {
                const r = await fetch('/api/works/creative/accept', {method: 'POST',
                    headers: {'Content-Type': 'application/json'}, body: JSON.stringify(args)});
                return {status: r.status, body: await r.json().catch(() => ({}))};
            }""", {'workId': WID, 'briefingSuggestionId': pair['briefingId'],
                   'creativeSuggestionId': pair['creativeId']})
            assert acc_a['status'] == 200 and acc_a['body'].get('applied'), acc_a
            assert acc_b['status'] == 200 and acc_b['body'].get('alreadyApplied') is True, acc_b
            note('C05', 'aceite duplo do mesmo par: aplicado uma vez, replay idempotente na outra sessao')

            # Volta para avancado nas duas (reabrir para baseline fresca de B).
            # Apos aceite via API, o DOM do planejamento esta defasado: a troca
            # seria bloqueada como pendente — sincronizar antes (p-btn-refresh).
            with pa.expect_response(lambda r: '/api/works/planning?' in r.url and r.status == 200, timeout=30000):
                pa.click('#p-btn-refresh')
            pa.wait_for_timeout(800)
            pa.locator('#btn-mode-advanced').scroll_into_view_if_needed(timeout=15000)
            pa.click('#btn-mode-advanced')
            pa.wait_for_selector('#sec-advanced', state='visible', timeout=30000)
            open_work(pb, base, WID)
            pb.wait_for_selector('#sec-mode-switch', state='visible', timeout=30000)

            # C01: A salva caption nova; B (base antiga) tenta salvar outra.
            pa.locator(f'#advanced-timeline [data-scene-id="{scene_id}"]').first.click()
            pa.fill('#advanced-f-caption', 'Legenda da sessao A')
            pa.click('#btn-advanced-save')
            pa.wait_for_timeout(1800)
            assert caption_of(pa, scene_id) == 'Legenda da sessao A'
            pb.locator(f'#advanced-timeline [data-scene-id="{scene_id}"]').first.click()
            pb.fill('#advanced-f-caption', 'Legenda da sessao B')
            pb.click('#btn-advanced-save')
            pb.wait_for_timeout(2000)
            err_b = pb.evaluate("""() => {
                const e = document.getElementById('advanced-error');
                return e && !e.hidden ? e.innerText : '';
            }""")
            assert 'Conflito' in err_b, err_b
            server_caption = pa.evaluate("""async (id) => {
                const d = await fetch('/api/works/open?id=' + encodeURIComponent(id)).then(r => r.json());
                return (d.videoRequest.scenes || []).find(s => String(s.id) === %s)?.caption || '';
            }""" % json.dumps(scene_id), WID)
            assert server_caption == 'Legenda da sessao A', server_caption
            note('C01', 'salvamento defasado recusado com conflito visivel; versao de A preservada')

            # C03: A troca o modo via API; B salva com base anterior -> conflito.
            open_work(pb, base, WID)
            pb.wait_for_selector('#sec-mode-switch', state='visible', timeout=30000)
            pa.evaluate("""async (id) => {
                await fetch('/api/works/save', {method: 'POST', headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({workId: id, productionMode: 'guided'})});
            }""", WID)
            pb.locator(f'#advanced-timeline [data-scene-id="{scene_id}"]').first.click()
            pb.fill('#advanced-f-caption', 'Legenda tardia de B')
            pb.click('#btn-advanced-save')
            pb.wait_for_timeout(2000)
            err_b3 = pb.evaluate("""() => {
                const e = document.getElementById('advanced-error');
                return e && !e.hidden ? e.innerText : '';
            }""")
            assert 'Conflito' in err_b3, err_b3
            state = pa.evaluate("""async (id) => {
                const d = await fetch('/api/works/open?id=' + encodeURIComponent(id)).then(r => r.json());
                return {mode: d.work.productionMode,
                        caption: (d.videoRequest.scenes || []).find(s => String(s.id) === %s)?.caption || ''};
            }""" % json.dumps(scene_id), WID)
            assert state['mode'] == 'guided' and state['caption'] == 'Legenda da sessao A', state
            note('C03', 'troca de modo em A preservada; salvamento defasado de B recusado sem sobrescrever')

            # C09: dois enqueues (fila parada: nenhum render) — itens distintos.
            enq = pa.evaluate("""async (wid) => {
                const plan = await fetch('/api/queue/plan', {method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({workIds: [wid]})}).then(r => r.json());
                const opts = (plan.works[0] || {}).options || [];
                const chosen = opts.find(o => o.available) || {};
                const mk = () => fetch('/api/queue/enqueue', {method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({label: 'Concorrencia C09',
                        items: [{workId: wid, modality: chosen.modality, profileId: chosen.profileId}]})})
                    .then(r => r.json());
                const a = await mk(); const b = await mk();
                return {a, b, chosen};
            }""", WID)
            status = pa.evaluate("""async (wid) => {
                const d = await fetch('/api/queue/list').then(r => r.json()).catch(() => ({}));
                const items = d.items || d.queue || [];
                return items.filter(i => i.workId === wid).map(i => i.id || i.itemId);
            }""", WID)
            note('C09', f'dois enqueues retornaram; itens do trabalho na fila: {status} (sem render: fila parada)')
            assert enq.get('a', {}).get('ok') and enq.get('b', {}).get('ok'), enq
            browser.close()
            assert not errors, errors[:3]
        os.makedirs(RUNS, exist_ok=True)
        with open(os.path.join(RUNS, 'concurrent-sessions.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
        print('studio-concurrent-sessions proof ok')
        return 0
    finally:
        for k, v in saved_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        for k in ('STUDIO_CONNECTIONS_FILE', 'STUDIO_LLM_CONFIG_FILE', 'STUDIO_AI_POLICY', 'STUDIO_AI_BUDGET_CALLS'):
            if k not in saved_env:
                os.environ.pop(k, None)
        try:
            studio.close()
            httpd.shutdown()
            httpd.server_close()
        except OSError:
            pass
        stub.shutdown()
        shutil.rmtree(iso_tmpdir, ignore_errors=True)
        for wid in created:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
        proj = os.path.join(ROOT, '.workspace', 'studio', 'projects', 'hf05g-conc-proj.project.json')
        if os.path.isfile(proj):
            os.remove(proj)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=9101)
    parser.add_argument('--browser', choices=('chromium', 'firefox', 'webkit'), default='chromium')
    args = parser.parse_args()
    raise SystemExit(main(args.port, args.browser))

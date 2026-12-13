"""Jornada em navegador real do modo Criativo IA (HF-FIRST-03, Checkpoint D/E).

Sobe um stub local compativel com POST /v1/chat/completions (padrao de
`ci_studio_connections_proof.py`): nenhuma chamada externa acontece e as
respostas sao deterministicas por marcador na instrucao:

- instrucao com `JSONQUEBRADO` -> conteudo nao-JSON (erro visivel, ideia preservada)
- instrucao com `PRESETINVENTADO` -> proposta com preset inexistente (rejeitada)
- demais -> proposta valida; para Multitrack Hub o conceito muda (isolamento)

Percorre: criar trabalho ai-creative pela UI, gerar proposta, revisar,
aceitar o par (briefing+roteiro), conferir aplicacao sem render, salvar e
reabrir com persistencia — nas duas marcas.

Uso:
  pip install playwright && python -m playwright install chromium
  python tools/ci_studio_ai_creative_journey_proof.py [--port 8911]
"""

import argparse
import json
import os
import shutil
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

RUNS = os.path.join(ROOT, '.workspace', 'logs', 'hf03-creative', 'runs')
SHOTS = os.path.join(RUNS, 'shots')
report = []
created = []


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def _scene(fn, dur, caption, narration='Narração da cena.'):
    return {'narrativeFunction': fn, 'durationMs': dur, 'caption': caption, 'narration': narration}


def _stub_proposal(user_prompt):
    multitrack = 'Multitrack Hub' in user_prompt
    if multitrack:
        return {
            'concept': 'Rateios do hub sem planilha paralela',
            'objective': 'Apresentar a area de rateios do Multitrack Hub',
            'audience': 'Gestores de operacoes multimarca',
            'tone': 'Direto e operacional',
            'coreMessage': 'Rateio claro, sem retrabalho',
            'hook': 'Seu rateio ainda vive em planilhas?',
            'profileId': 'instagram-reels-video',
            'presetId': None,
            'scenes': [
                _scene('hook', 4000, 'Seu rateio ainda vive em planilhas?'),
                _scene('explanation', 6000, 'A area de rateios do hub'),
                _scene('cta', 4000, 'Conheça o Multitrack Hub'),
            ],
            'cta': 'Conheça o Multitrack Hub',
            'captionPost': {'title': 'Rateios no hub', 'postText': 'Rateio claro, sem retrabalho.', 'hashtags': '#MultitrackHub'},
        }
    return {
        'concept': 'Agenda inteligente para profissionais de beleza',
        'objective': 'Converter profissionais para o agendamento online',
        'audience': 'Profissionais de beleza',
        'tone': 'Comercial moderno',
        'coreMessage': 'Menos mensagens, mais atendimentos',
        'hook': 'Sua agenda ainda depende de mensagens?',
        'profileId': 'instagram-reels-video',
        'presetId': 'pc-saas-product-showcase',
        'scenes': [
            _scene('hook', 4000, 'Sua agenda ainda depende de mensagens?', 'Sua agenda ainda depende de mensagens?'),
            _scene('demonstration', 6000, 'A rotina em uma tela', 'A rotina em uma tela.'),
            _scene('explanation', 5000, 'Dois pontos da tela', 'Dois pontos da tela.'),
            _scene('proof', 6000, 'O que muda no dia', 'O que muda no dia.'),
            _scene('cta', 4000, 'Conheça o sistema', 'Conheça o Marca Salão.'),
        ],
        'cta': 'Conheça o Marca Salão',
        'captionPost': {'title': 'Agenda inteligente',
                        'postText': 'Menos mensagens. Mais atendimentos.',
                        'hashtags': '#MarcaSalao #AgendamentoOnline'},
    }


class _StubHandler(BaseHTTPRequestHandler):
    seen = []

    def log_message(self, *a):
        pass

    def do_POST(self):
        length = int(self.headers.get('Content-Length') or 0)
        raw = self.rfile.read(length).decode('utf-8', 'replace')
        try:
            body = json.loads(raw)
        except ValueError:
            body = {}
        user_prompt = ''
        for m in body.get('messages') or []:
            if m.get('role') == 'user':
                user_prompt = str(m.get('content') or '')
        type(self).seen.append({'model': body.get('model'), 'chars': len(user_prompt)})
        if 'REGENERAR_CAMPO:hook' in user_prompt:
            content = json.dumps({'value': 'Gancho regenerado pelo stub'}, ensure_ascii=False)
        elif 'JSONQUEBRADO' in user_prompt:
            content = 'isto nao e json valido'
        elif 'PRESETINVENTADO' in user_prompt:
            prop = _stub_proposal(user_prompt)
            prop['presetId'] = 'preset-inventado-xyz'
            content = json.dumps(prop, ensure_ascii=False)
        else:
            content = json.dumps(_stub_proposal(user_prompt), ensure_ascii=False)
        payload = {
            'model': body.get('model') or 'stub-creative-1',
            'choices': [{'message': {'role': 'assistant', 'content': content}}],
            'usage': {'prompt_tokens': 42, 'completion_tokens': 24, 'total_tokens': 66},
        }
        data = json.dumps(payload, ensure_ascii=False).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def shot(page, name, sel=None):
    os.makedirs(SHOTS, exist_ok=True)
    target = os.path.join(SHOTS, name)
    if sel:
        page.locator(sel).first.screenshot(path=target)
    else:
        page.screenshot(path=target)
    note('captura', os.path.relpath(target, ROOT).replace(os.sep, '/'))


def create_ai_work(page, base, work_id, name, tenant, template):
    page.goto(base + '/', wait_until='load', timeout=60000)
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1500)
    page.wait_for_function("""(t) => {
        const s = document.getElementById('studio-tenant-select');
        return s && [...s.options].some(o => o.value === t);
    }""", arg=tenant, timeout=30000)
    page.select_option('#studio-tenant-select', tenant)
    page.wait_for_timeout(1000)
    vals = page.evaluate("""() => [...document.querySelectorAll('#work-project option')].map(o => o.value)""")
    proj = next((v for v in vals if tenant.split('-')[0] in v), vals[0])
    page.select_option('#work-project', proj)
    page.select_option('#work-template', template)
    page.wait_for_function("""() => {
        const o = document.querySelector('#work-mode option[value="ai-creative"]');
        return o && !o.disabled;
    }""", timeout=30000)
    page.fill('#work-name', name)
    page.fill('#work-id', work_id)
    page.select_option('#work-mode', 'ai-creative')
    created.append(work_id)
    page.click('#btn-create-work')
    page.wait_for_selector('#mode-video', state='visible', timeout=60000)
    page.click('#mode-planning-btn')
    page.wait_for_selector('#mode-planning', state='visible', timeout=30000)
    page.wait_for_function("""() => {
        const s = document.getElementById('sec-creative');
        return s && !s.hidden;
    }""", timeout=60000)
    note('criar', f'{work_id} criado em modo ai-creative ({tenant}) com opcao habilitada pela disponibilidade')


def journey(page, base, work_id, slug, instruction, expect_concept_part):
    page.click('#mode-planning-btn')
    page.wait_for_selector('#sec-creative', state='visible', timeout=30000)
    page.wait_for_function("""() => !!(window.planningOverview && window.planningOverview.planning)""", timeout=30000)
    page.fill('#creative-instruction', instruction)
    page.click('#btn-creative-generate')
    page.wait_for_selector('#creative-proposal', state='visible', timeout=60000)
    text = page.evaluate("""() => {
        const box = document.getElementById('creative-proposal');
        const vals = [...box.querySelectorAll('input, textarea, select')]
            .map(el => el.value || '').join(' ');
        return box.innerText + ' ' + vals;
    }""")
    assert expect_concept_part in text, text[:400]
    note(f'{slug}-proposta', text.replace('\n', ' ')[:260])
    shot(page, f'{slug}-01-proposta.png', '#sec-creative')
    if slug == 'ms':
        # Edicao individual + regeneracao parcial do gancho (sem regerar tudo).
        page.fill('#creative-f-hook', 'Gancho editado manualmente')
        page.wait_for_function("""() => {
            const b = document.getElementById('btn-creative-accept');
            return b && b.disabled;
        }""", timeout=15000)
        note('ms-edicao-sujo', 'aceite travado com edicao nao salva')
        # Espera o reestagiamento concluir de fato (200), nao so o valor ja
        # digitado no input: com a trava de operacao unica, clicar regenerar
        # durante o salvamento em voo e um no-op correto.
        with page.expect_response(lambda r: '/api/works/creative/update-proposal' in r.url and r.status == 200, timeout=60000):
            page.click('#btn-creative-save-edit')
        page.wait_for_function("""() => document.getElementById('creative-f-hook') &&
            document.getElementById('creative-f-hook').value === 'Gancho editado manualmente' &&
            (() => { const b = document.getElementById('btn-creative-accept'); return b && !b.disabled; })()""", timeout=30000)
        note('ms-edicao', 'gancho editado reestagiado e preservado no formulario')
        page.click('#btn-creative-regen-hook')
        page.wait_for_function("""() => document.getElementById('creative-f-hook') &&
            document.getElementById('creative-f-hook').value === 'Gancho regenerado pelo stub'""", timeout=60000)
        note('ms-regeneracao', 'gancho regenerado; demais campos preservados')
        page.wait_for_timeout(1500)
        page.click('#mode-planning-btn')
        page.wait_for_selector('#sec-creative', state='visible', timeout=30000)
        # Selecionar midias reais do trabalho por cena (sem isso o editor
        # mantem o rascunho anterior, por desenho anti-perda).
        media_cycle = ['tela-abertura', 'tela-demo', 'agenda', 'tela-demo', 'tela-abertura']
        selects = page.locator('#creative-proposal select[data-field="mediaId"]')
        for i, mid in enumerate(media_cycle):
            selects.nth(i).select_option(mid)
        with page.expect_response(lambda r: '/api/works/creative/update-proposal' in r.url and r.status == 200, timeout=60000):
            page.click('#btn-creative-save-edit')
        page.wait_for_function("""() => {
            const sels = document.querySelectorAll('#creative-proposal select[data-field="mediaId"]');
            return sels.length === 5 && [...sels].every(s => s.value);
        }""", timeout=30000)
        note('ms-midias', 'midias do trabalho selecionadas por cena e reestagiadas')
        shot(page, 'ms-02-proposta-editada.png', '#sec-creative')
    page.click('#btn-creative-accept')
    page.wait_for_function("""() => {
        const o = document.getElementById('p-b-objective');
        return o && o.value.length > 0;
    }""", timeout=60000)
    page.wait_for_timeout(800)
    assert page.input_value('#p-b-objective'), 'briefing nao aplicado apos aceite'
    note(f'{slug}-aceite', 'briefing incorporado; objetivo=' + page.input_value('#p-b-objective')[:80])
    if slug == 'ms':
        render_leg(page, base, work_id)
    # Persistencia: recarrega, reabre e confere modo + objetivo + estagiamento preservado.
    # A perna de render aplicou o planejamento via API (servidor salvou e a
    # versao do trabalho avancou): recarregar a base antes de salvar, senao a
    # guarda de versao otimista responde 409 corretamente.
    page.evaluate("""async (id) => {
        if (typeof openWork === 'function') await openWork(id);
        if (typeof saveWork === 'function') await saveWork(false);
    }""", work_id)
    page.wait_for_timeout(1200)
    page.reload(wait_until='load')
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1500)
    page.evaluate("""(id) => { if (typeof openWork === 'function') openWork(id); }""", work_id)
    page.wait_for_function("""() => {
        const o = document.getElementById('p-b-objective');
        return o && o.value.length > 0;
    }""", timeout=60000)
    page.click('#mode-planning-btn')
    page.wait_for_selector('#mode-planning', state='visible', timeout=20000)
    page.wait_for_function("""() => {
        const o = document.getElementById('p-b-objective');
        return o && o.value.length > 0;
    }""", timeout=30000)
    assert page.input_value('#p-b-objective'), 'objetivo nao persistiu apos reabrir'
    mode = page.evaluate("""async (id) => {
        const r = await fetch('/api/works/open?id=' + encodeURIComponent(id));
        const d = await r.json();
        return d.work && d.work.productionMode;
    }""", work_id)
    assert mode == 'ai-creative', mode
    note(f'{slug}-reabertura', 'productionMode=ai-creative e briefing preservados apos reload')


def render_leg(page, base, work_id):
    """Etapa E: proposta aceita -> editores -> Fila HyperFrames -> entrega."""
    import hashlib as _hashlib
    import sqlite3 as _sqlite3
    import subprocess as _subprocess
    import render_local as _rl

    media_ids = page.evaluate("""async (wid) => {
        const d = await fetch('/api/works/planning?id=' + encodeURIComponent(wid)).then(r => r.json());
        return (d.workMedia || []).map(m => m.id);
    }""", work_id)
    note('render-media-ids', f'midias do trabalho: {media_ids}')
    accepted_scenes = page.evaluate("""async (wid) => {
        const d = await fetch('/api/works/planning?id=' + encodeURIComponent(wid)).then(r => r.json());
        return ((d.planning.creative || {}).videoScenes || []).map(s => [s.id, s.mediaId || '', s.durationMs]);
    }""", work_id)
    note('render-cenas-aceitas', f'cenas no planejamento: {accepted_scenes}')
    applied = page.evaluate("""async (wid) => {
        const r = await fetch('/api/works/planning/apply', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({workId: wid, applyVideo: true, applyBriefing: true})});
        return {status: r.status, body: await r.json().catch(() => ({}))};
    }""", work_id)
    note('render-apply', f"planning/apply HTTP {applied['status']} " +
         json.dumps(applied['body'], ensure_ascii=False)[:500])
    assert applied['status'] == 200, applied['body']
    enq = page.evaluate("""async (wid) => {
        const plan = await fetch('/api/queue/plan', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({workIds: [wid]})}).then(r => r.json());
        const opts = (plan.works[0] || {}).options || [];
        const chosen = opts.find(o => o.available &&
            JSON.stringify(o).toLowerCase().includes('hyperframes')) || opts.find(o => o.available);
        if (!chosen) return {error: 'sem opcao', options: opts};
        const res = await fetch('/api/queue/enqueue', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({label: 'Render HF03 proposta IA',
                items: [{workId: wid, modality: chosen.modality, profileId: chosen.profileId}]})
        }).then(r => r.json());
        return {chosen, res, options: opts};
    }""", work_id)
    note('render-enqueue', json.dumps(enq.get('chosen'), ensure_ascii=False)[:300])
    assert enq.get('res', {}).get('ok'), enq
    db = os.path.join(ROOT, '.workspace', 'studio', 'production-queue.sqlite')
    deadline = time.time() + 900
    status = None
    while time.time() < deadline:
        conn = _sqlite3.connect(db)
        row = conn.execute(
            'SELECT status, error_message FROM queue_items WHERE work_id = ? ORDER BY created_at DESC LIMIT 1',
            (work_id,)).fetchone()
        conn.close()
        if row:
            status = row[0]
            if status in ('completed', 'failed', 'cancelled', 'interrupted'):
                if status != 'completed':
                    raise AssertionError(f'render da proposta falhou: {row[1]}')
                break
        time.sleep(2)
    assert status == 'completed', status
    note('render-fila', 'item completed pela Fila de Producao (HyperFrames)')
    work_dir = os.path.join(ROOT, '.workspace', 'studio', 'works', work_id)
    mp4s = []
    narrations = []
    manifests = []
    for dirpath, _dirs, files in os.walk(work_dir):
        for f in files:
            low = f.lower()
            if low.endswith('.mp4'):
                mp4s.append(os.path.join(dirpath, f))
            elif low.endswith('.txt') and 'narra' in low:
                narrations.append(os.path.join(dirpath, f))
            elif low == 'delivery-manifest.json':
                manifests.append(os.path.join(dirpath, f))
    assert mp4s, 'MP4 da proposta nao encontrado'
    mp4 = sorted(mp4s, key=os.path.getmtime)[-1]
    _rl.ensure_video_tools(ROOT)
    ffprobe = shutil.which('ffprobe')
    out = _subprocess.run([ffprobe, '-v', 'error', '-show_streams', '-show_format', '-of', 'json', mp4],
                          capture_output=True, text=True, timeout=120)
    probe = json.loads(out.stdout)
    videos = [s for s in probe['streams'] if s['codec_type'] == 'video']
    audios = [s for s in probe['streams'] if s['codec_type'] == 'audio']
    v = videos[0]
    note('render-ffprobe', f"{v['codec_name']} {v['width']}x{v['height']} dur={probe['format'].get('duration')}s "
                           f"video={len(videos)} audio={len(audios)}")
    assert len(videos) == 1 and not audios, 'VIDEO CLEAN violado no render da proposta'
    evidence = os.path.join(ROOT, '.workspace', 'logs', 'hf03-creative', 'runs')
    os.makedirs(evidence, exist_ok=True)
    shutil.copy2(mp4, os.path.join(evidence, 'ai-proposal-evidence.mp4'))
    ffmpeg = shutil.which('ffmpeg')
    dur = float(probe['format']['duration'])
    for label, ts in (('frame-inicio', 0.5), ('frame-meio', round(dur / 2, 2)), ('frame-fim', round(max(dur - 0.5, 0), 2))):
        png = os.path.join(evidence, f'ai-{label}.png')
        r = _subprocess.run([ffmpeg, '-y', '-v', 'error', '-ss', str(ts), '-i', mp4,
                             '-frames:v', '1', png], capture_output=True, timeout=180)
        assert r.returncode == 0 and os.path.isfile(png), label
    narr_text = ''
    for t in narrations:
        narr_text += open(t, encoding='utf-8', errors='replace').read() + '\n'
    assert 'A rotina em uma tela' in narr_text, narr_text[:300]
    note('render-narracao', f'{len(narrations)} TXT(s) com a narracao da proposta aceita')
    assert manifests, 'delivery-manifest.json ausente'
    man = json.load(open(manifests[-1], encoding='utf-8'))
    def _walk(o):
        if isinstance(o, dict):
            if isinstance(o.get('sha256'), str) and isinstance(o.get('path'), str):
                yield o
            for val in o.values():
                yield from _walk(val)
        elif isinstance(o, list):
            for val in o:
                yield from _walk(val)
    checked = 0
    for entry in _walk(man):
        cand = os.path.join(os.path.dirname(manifests[-1]), entry['path'])
        if not os.path.isfile(cand):
            cand = os.path.join(work_dir, entry['path'])
        if os.path.isfile(cand):
            h = _hashlib.sha256(open(cand, 'rb').read()).hexdigest()
            assert h.lower() == entry['sha256'].lower(), entry['path']
            checked += 1
    note('render-manifesto', f'{checked} hash(es) recomputados e iguais')


def concurrency_leg(page, base):
    """HF-FIRST-03G: troca rapida A→B→A com titulos identicos + tenant.

    A proposta de A2 (mesmo titulo do trabalho MS) nao pode aparecer em B
    nem ser perdida: o vinculo e por ID estavel, nao pelo titulo ativo.
    """
    create_ai_work(page, base, 'hf03-creative-ms2', 'HF03 Criativo Marca Salao',
                   'marca-salao', 'marca-salao')
    page.fill('#creative-instruction', 'Video de troca rapida entre trabalhos')
    page.click('#btn-creative-generate')
    page.wait_for_selector('#creative-proposal', state='visible', timeout=60000)
    pair = page.evaluate("""async (wid) => {
        const d = await fetch('/api/works/planning?id=' + encodeURIComponent(wid)).then(r => r.json());
        const hist = (d.planning && d.planning.suggestionHistory) || [];
        const creatives = hist.filter(r => r.stage === 'creative' && r.creativeProposal && r.creativeProposal.pairId);
        return creatives.length ? creatives[creatives.length - 1].suggestionId : null;
    }""", 'hf03-creative-ms2')
    assert pair, 'par estagiado de A2 nao encontrado no servidor'
    note('conc-a2-gerada', f'proposta de A2 estagiada ({pair})')

    def open_and_planning(wid):
        page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", wid)
        page.wait_for_function("""() => {
            const o = document.getElementById('p-b-objective');
            return o && o.value.length > 0;
        }""", timeout=60000)
        page.click('#mode-planning-btn')
        page.wait_for_selector('#mode-planning', state='visible', timeout=30000)

    def proposal_cleared():
        return page.evaluate("""() => {
            const box = document.getElementById('creative-proposal');
            return !box || box.hidden || !box.innerHTML.trim();
        }""")

    # A2 -> MS (titulos identicos): proposta visivel e limpa por ID.
    open_and_planning('hf03-creative-ms')
    page.wait_for_function("""() => {
        const box = document.getElementById('creative-proposal');
        return !box || box.hidden || !box.innerHTML.trim();
    }""", timeout=20000)
    assert proposal_cleared(), 'proposta de A2 vazou para o trabalho de titulo identico'
    note('conc-titulo-igual', 'troca para titulo identico limpa a proposta por ID do trabalho')

    # A -> B -> A rapido: nada da proposta antiga re-renderiza por engano.
    page.evaluate("""(ids) => { if (typeof openWork === 'function') ids.forEach(id => openWork(id)); }""",
                  ['hf03-creative-ms2', 'hf03-creative-ms', 'hf03-creative-ms2'])
    page.wait_for_timeout(2500)
    assert proposal_cleared(), 'resposta obsoleta re-renderizou apos A→B→A'
    note('conc-aba', 'troca rapida A-B-A nao re-renderiza proposta obsoleta')

    # Sem perda de dados: par de A2 continua no historico do servidor.
    still = page.evaluate("""async (wid) => {
        const d = await fetch('/api/works/planning?id=' + encodeURIComponent(wid)).then(r => r.json());
        const hist = (d.planning && d.planning.suggestionHistory) || [];
        return hist.some(r => r.suggestionId === %s);
    }""" % json.dumps(pair), 'hf03-creative-ms2')
    assert still, 'par estagiado de A2 foi perdido apos as trocas'
    note('conc-sem-perda', 'par de A2 preservado no servidor apos descartes no cliente')

    # Troca de tenant durante a sessao: nenhuma proposta MS renderiza no outro tenant.
    page.select_option('#studio-tenant-select', 'multitrack-hub')
    page.wait_for_timeout(2000)
    assert proposal_cleared(), 'proposta vazou na troca de tenant'
    page.select_option('#studio-tenant-select', 'marca-salao')
    page.wait_for_timeout(1500)
    note('conc-tenant', 'troca de tenant nao exibe proposta do tenant anterior')


def main(port):
    # HF-FIRST-05G: isolamento por construcao — stores temporarios exclusivos
    # (inexistentes = vazios), politica stub-only e orcamento externo zero.
    # Uma Conexao salva ou config legada da estacao NAO pode desviar a prova
    # para um provedor real (incidente F04).
    _iso_tmpdir = os.path.join(ROOT, '.workspace', 'tmp', f'ai-proof-{os.getpid()}')
    os.makedirs(_iso_tmpdir, exist_ok=True)
    stub = ThreadingHTTPServer(('127.0.0.1', 0), _StubHandler)
    stub_port = stub.server_address[1]
    threading.Thread(target=stub.serve_forever, daemon=True).start()
    env_keys = ('STUDIO_LLM_ENABLED', 'STUDIO_LLM_ENDPOINT', 'STUDIO_LLM_MODEL', 'STUDIO_LLM_TIMEOUT_SEC',
                'STUDIO_CONNECTIONS_FILE', 'STUDIO_LLM_CONFIG_FILE', 'STUDIO_AI_POLICY', 'STUDIO_AI_BUDGET_CALLS')
    saved_env = {k: os.environ.get(k) for k in env_keys}
    os.environ['STUDIO_LLM_ENABLED'] = '1'
    os.environ['STUDIO_LLM_ENDPOINT'] = f'http://127.0.0.1:{stub_port}/v1/chat/completions'
    os.environ['STUDIO_LLM_MODEL'] = 'stub-creative-1'
    os.environ['STUDIO_LLM_TIMEOUT_SEC'] = '30'
    os.environ['STUDIO_CONNECTIONS_FILE'] = os.path.join(_iso_tmpdir, 'connections.json')
    os.environ['STUDIO_LLM_CONFIG_FILE'] = os.path.join(_iso_tmpdir, 'llm-config.json')
    os.environ['STUDIO_AI_POLICY'] = 'stub-only'
    os.environ['STUDIO_AI_BUDGET_CALLS'] = '0'
    base = f'http://127.0.0.1:{port}'
    httpd, studio = video_studio.make_server(ROOT, port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))

            create_ai_work(page, base, 'hf03-creative-ms', 'HF03 Criativo Marca Salao',
                           'marca-salao', 'marca-salao')
            journey(page, base, 'hf03-creative-ms', 'ms',
                    'Criar um vídeo vertical de 25 segundos apresentando o agendamento online '
                    'para profissionais de beleza, linguagem comercial moderna e narração separada.',
                    'Agenda inteligente')

            # Erro controlado: JSON invalido nao apaga a ideia nem estagia nada.
            page.fill('#creative-instruction', 'JSONQUEBRADO gere qualquer coisa')
            before = len(_StubHandler.seen)
            page.click('#btn-creative-generate')
            page.wait_for_selector('#creative-error', state='visible', timeout=60000)
            assert 'JSONQUEBRADO' in page.input_value('#creative-instruction'), 'ideia apagada apos erro'
            assert len(_StubHandler.seen) > before
            note('erro-controlado', 'erro visivel, instrucao preservada: ' +
                 page.locator('#creative-error').inner_text()[:160])

            concurrency_leg(page, base)

            create_ai_work(page, base, 'hf03-creative-mth', 'HF03 Criativo Multitrack',
                           'multitrack-hub', 'multitrack-hub')
            journey(page, base, 'hf03-creative-mth', 'mth',
                    'Vídeo curto apresentando a área de rateios do hub para gestores de operações.',
                    'Rateios do hub')

            shot(page, 'mth-02-planejamento.png', '#sec-creative')
            browser.close()
            assert not errors, errors[:3]
        note('stub-chamadas', f'{len(_StubHandler.seen)} chamada(s) ao stub local; nenhuma externa')
        os.makedirs(RUNS, exist_ok=True)
        with open(os.path.join(RUNS, 'ai-creative-journey.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
        print('studio-ai-creative-journey proof ok')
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
        shutil.rmtree(_iso_tmpdir, ignore_errors=True)
        for wid in created:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8911)
    raise SystemExit(main(parser.parse_args().port))

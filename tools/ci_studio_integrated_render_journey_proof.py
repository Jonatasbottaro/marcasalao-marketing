"""Homologacao audiovisual INTEGRADA dos tres modos (HF-FIRST-05F, Checkpoint P).

R1 (Marca Salao): guiado -> Criativo IA (stub, aceitar) -> avancado (editar
cena) -> guiado (preservacao) -> salvar/reabrir -> fila HyperFrames -> entrega.
R2 (Multitrack Hub): avancado -> guiado -> Criativo IA (stub, NAO aceitar)
-> avancado (editar cena/duracao) -> salvar/reabrir -> fila -> entrega,
sem vazamento da outra marca.

Cada render preserva MP4/manifesto/narracao/frame em
.workspace/archives/hf05f/<R1|R2>/ ANTES da limpeza das fixtures, e os hashes
do manifesto sao recomputados com a verificacao endurecida da prova avancada.
Orçamento da missao: no maximo estas 2 renderizacoes (R3 e reserva).

Uso:
  python tools/ci_studio_integrated_render_journey_proof.py [--port 9051]
"""

import argparse
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess as _subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')


def principal_root(start):
    """Raiz do checkout principal via --git-common-dir (correta em checkout
    normal e em worktree, sem assumir profundidade de diretorio)."""
    git = shutil.which('git') or 'git'
    try:
        common = _subprocess.run([git, '-C', start, 'rev-parse', '--git-common-dir'],
                                  capture_output=True, text=True, timeout=60, check=True).stdout.strip()
        common_path = common if os.path.isabs(common) else os.path.join(start, common)
        main = os.path.dirname(os.path.realpath(common_path))
        return main if os.path.isdir(main) else start
    except Exception:
        return start


MAIN_ROOT = principal_root(ROOT)
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import llm_adapter  # noqa: E402
import render_local as _rl  # noqa: E402
import studio_creative  # noqa: E402
import video_studio  # noqa: E402
from ci_studio_advanced_journey_proof import verify_manifest_hashes  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

ARCH = os.path.join(MAIN_ROOT, '.workspace', 'logs', 'hf05f', 'evidence')
assert os.path.commonpath([os.path.realpath(ARCH), os.path.realpath(MAIN_ROOT)]) == os.path.realpath(MAIN_ROOT), \
    f'evidence fora da raiz autorizada: {ARCH}'
report = []
created = []


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def http_open(base, wid):
    import urllib.request
    with urllib.request.urlopen(f'{base}/api/works/open?id={wid}', timeout=90) as resp:
        return json.load(resp)


class _StubHandler(BaseHTTPRequestHandler):
    seen = 0

    def log_message(self, *a):
        pass

    def do_POST(self):
        type(self).seen += 1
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
        if 'Multitrack' in user_prompt:
            prop = {
                'concept': 'Rateios do hub sem planilha paralela',
                'objective': 'Apresentar a area de rateios do Multitrack Hub',
                'audience': 'Gestores de operacoes multimarca',
                'tone': 'Direto e operacional',
                'coreMessage': 'Rateio claro, sem retrabalho',
                'hook': 'Seu rateio ainda vive em planilhas?',
                'profileId': 'instagram-reels-video',
                'presetId': None,
                'scenes': [
                    {'narrativeFunction': 'hook', 'durationMs': 4000,
                     'caption': 'Seu rateio ainda vive em planilhas?',
                     'narration': 'Seu rateio ainda vive em planilhas?'},
                    {'narrativeFunction': 'explanation', 'durationMs': 6000,
                     'caption': 'A area de rateios do hub', 'narration': 'A area de rateios do hub.'},
                    {'narrativeFunction': 'cta', 'durationMs': 4000,
                     'caption': 'Conheça o Multitrack Hub', 'narration': 'Conheça o Multitrack Hub.'},
                ],
                'cta': 'Conheça o Multitrack Hub',
                'captionPost': {'title': 'Rateios no hub',
                                'postText': 'Rateio claro, sem retrabalho.',
                                'hashtags': '#MultitrackHub'},
            }
        else:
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
                                'hashtags': '#MarcaSalao #AgendamentoOnline'},
            }
        payload = {'model': body.get('model') or 'stub-integrated-1',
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
    page.click('#btn-create-work')
    page.wait_for_selector('#mode-video', state='visible', timeout=60000)
    # So registra para limpeza DEPOIS da criacao confirmada: um ID preexistente
    # rejeitado pelo servidor nunca deve ser apagado pelo finally da prova.
    created.append(work_id)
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
    page.wait_for_timeout(500)
    note('troca', f'modo atual: {page.locator("#mode-switch-current").inner_text()[:100]}')


def planning_objective(page, work_id):
    return page.evaluate("""async (id) => {
        const d = await fetch('/api/works/planning?id=' + encodeURIComponent(id)).then(r => r.json());
        return (((d.planning || {}).briefing) || {}).objective || '';
    }""", work_id)


def render_and_preserve(page, base, work_id, leg, narration_marker, forbidden=()):
    outdir = os.path.join(ARCH, leg)
    os.makedirs(outdir, exist_ok=True)
    enq = page.evaluate("""async (wid) => {
        const plan = await fetch('/api/queue/plan', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({workIds: [wid]})}).then(r => r.json());
        const opts = (plan.works[0] || {}).options || [];
        const chosen = opts.find(o => o.available && o.modality === 'hyperframes');
        if (!chosen) return {error: 'sem opcao hyperframes', options: opts};
        const res = await fetch('/api/queue/enqueue', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({label: 'Render integrado HF05F ' + wid,
                items: [{workId: wid, modality: chosen.modality, profileId: chosen.profileId}]})
        }).then(r => r.json());
        return {chosen, res};
    }""", work_id)
    note(f'{leg}-enqueue', json.dumps(enq.get('chosen'), ensure_ascii=False)[:260])
    assert enq.get('chosen', {}).get('modality') == 'hyperframes', (
        f"modalidade escolhida nao e HyperFrames: {enq.get('chosen')}")
    assert enq.get('res', {}).get('ok'), enq
    db = os.path.join(ROOT, '.workspace', 'studio', 'production-queue.sqlite')
    deadline = time.time() + 900
    status = None
    while time.time() < deadline:
        conn = sqlite3.connect(db)
        row = conn.execute(
            'SELECT status, error_message FROM queue_items WHERE work_id = ? ORDER BY created_at DESC LIMIT 1',
            (work_id,)).fetchone()
        conn.close()
        if row:
            status = row[0]
            if status in ('completed', 'failed', 'cancelled', 'interrupted'):
                if status != 'completed':
                    raise AssertionError(f'render {leg} falhou: {row[1]}')
                break
        time.sleep(2)
    assert status == 'completed', status
    note(f'{leg}-fila', 'item completed pela Fila de Producao (HyperFrames)')
    work_dir = os.path.join(ROOT, '.workspace', 'studio', 'works', work_id)
    mp4s, narrations, manifests = [], [], []
    for dirpath, _dirs, files in os.walk(work_dir):
        for f in files:
            low = f.lower()
            if low.endswith('.mp4'):
                mp4s.append(os.path.join(dirpath, f))
            elif low.endswith('.txt') and 'narra' in low:
                narrations.append(os.path.join(dirpath, f))
            elif low == 'delivery-manifest.json':
                manifests.append(os.path.join(dirpath, f))
    assert mp4s and manifests, (mp4s, manifests)
    mp4 = sorted(mp4s, key=os.path.getmtime)[-1]
    manifest = sorted(manifests, key=os.path.getmtime)[-1]
    # Preserva TUDO antes de qualquer verificacao adicional/limpeza.
    shutil.copy2(mp4, os.path.join(outdir, 'evidence.mp4'))
    shutil.copy2(manifest, os.path.join(outdir, 'delivery-manifest.json'))
    for t in narrations:
        shutil.copy2(t, os.path.join(outdir, 'narration-' + os.path.basename(t)))
    _rl.ensure_video_tools(ROOT)
    ffprobe = shutil.which('ffprobe')
    out = _subprocess.run([ffprobe, '-v', 'error', '-show_streams', '-show_format', '-of', 'json', mp4],
                          capture_output=True, text=True, timeout=120)
    probe = json.loads(out.stdout)
    videos = [s for s in probe['streams'] if s['codec_type'] == 'video']
    audios = [s for s in probe['streams'] if s['codec_type'] == 'audio']
    v = videos[0]
    note(f'{leg}-ffprobe', f"{v['codec_name']} {v['width']}x{v['height']} dur={probe['format'].get('duration')}s "
                            f"video={len(videos)} audio={len(audios)}")
    assert len(videos) == 1 and not audios, 'VIDEO CLEAN violado'
    narr_text = ''
    for t in narrations:
        narr_text += open(t, encoding='utf-8', errors='replace').read() + '\n'
    assert narration_marker in narr_text, narr_text[:400]
    for bad in forbidden:
        assert bad.lower() not in narr_text.lower(), f'vazamento {bad!r} na narracao de {leg}'
    ffmpeg = shutil.which('ffmpeg')
    for label, ts in (('inicio', 0.5), ('meio', 3.0)):
        png = os.path.join(outdir, f'frame-{label}.png')
        r = _subprocess.run([ffmpeg, '-y', '-v', 'error', '-ss', str(ts), '-i', mp4,
                             '-frames:v', '1', png], capture_output=True, timeout=180)
        assert r.returncode == 0 and os.path.isfile(png), label
    checked = verify_manifest_hashes(manifest, work_dir, ROOT)
    record = {
        'leg': leg, 'workId': work_id, 'manifest_sha256': hashlib.sha256(open(manifest, 'rb').read()).hexdigest(),
        'hashes_verificados': checked,
        'ffprobe': {'codec': v['codec_name'], 'width': v.get('width'), 'height': v.get('height'),
                    'duration': probe['format'].get('duration'), 'video': len(videos), 'audio': len(audios)},
        'narracao_marker': narration_marker,
        'arquivos_preservados': sorted(os.listdir(outdir)),
    }
    json.dump(record, open(os.path.join(outdir, 'render-record.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    note(f'{leg}-manifesto', f'{checked} hash(es) recomputados e iguais; evidencia preservada em {outdir}')
    return record


def leg_r1(page, base):
    wid = 'hf05f-r1-ms'
    create_work(page, base, wid, 'HF05F R1 Marca Salao', 'marca-salao', 'marca-salao', 'guided')
    page.click('#mode-planning-btn')
    page.wait_for_selector('#sec-guided', state='visible', timeout=30000)
    page.wait_for_selector('#sec-mode-switch', state='visible', timeout=30000)
    page.fill('#p-idea-text', 'Apresentar o agendamento online em cenas curtas (demo HF05F).')
    page.fill('#p-b-objective', 'Homologar o fluxo integrado R1')
    page.click('#p-btn-save-stage1')
    page.wait_for_timeout(1500)
    switch_mode(page, 'ai-creative')
    with page.expect_response(lambda r: '/api/works/planning?' in r.url and r.status == 200, timeout=30000):
        page.click('#p-btn-refresh')
    page.wait_for_timeout(700)
    page.fill('#creative-instruction', 'Video vertical apresentando o agendamento online para saloes.')
    page.click('#btn-creative-generate')
    try:
        page.wait_for_selector('#creative-proposal', state='visible', timeout=20000)
    except Exception:
        # Corrida conhecida do refreshStatus: reativar o Planejamento reavalia a secao.
        page.click('#mode-planning-btn')
        page.wait_for_selector('#creative-proposal', state='visible', timeout=60000)
    assert _StubHandler.seen >= 1, 'stub nao foi acionado: provedor real pode ter sido usado (isolamento falhou)'
    with page.expect_response(lambda r: '/api/works/creative/accept' in r.url and r.status == 200, timeout=60000):
        page.click('#btn-creative-accept')
    page.wait_for_timeout(1200)
    # Aceite efetivo: as cenas da proposta entram no planejamento do trabalho.
    applied_scenes = page.evaluate("""async (id) => {
        const d = await fetch('/api/works/planning?id=' + encodeURIComponent(id)).then(r => r.json());
        return (((d.planning || {}).creative) || {}).videoScenes || [];
    }""", wid)
    assert any(s.get('id') == 'scene-1-hook' for s in applied_scenes), applied_scenes
    note('r1-aceite-cenas', f'{len(applied_scenes)} cena(s) da proposta aplicadas no planejamento')
    note('r1-aceite', 'proposta do stub aceita explicitamente no trabalho sintetico R1')
    switch_mode(page, 'advanced')
    scene_id = page.evaluate("() => String((draft.scenes || [])[0].id)")
    page.locator(f'#advanced-timeline [data-scene-id="{scene_id}"]').first.click()
    page.fill('#advanced-f-caption', 'Legenda integrada R1 HF05F')
    page.fill('#advanced-f-narration', 'Naracao integrada R1 HF05F editada no avancado.')
    page.wait_for_timeout(500)
    switch_mode(page, 'guided')
    scene = next(s for s in http_open(base, wid)['videoRequest']['scenes'] if str(s['id']) == scene_id)
    assert scene.get('caption') == 'Legenda integrada R1 HF05F', scene
    note('r1-avancado-guiado', 'edicao do avancado preservada ao retornar ao guiado')
    page.evaluate("(id) => { if (typeof saveWork === 'function') saveWork(false); }", wid)
    page.wait_for_timeout(1500)
    page.reload(wait_until='load')
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1200)
    page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", wid)
    page.wait_for_function('() => !!(window.planningOverview && window.planningOverview.planning)', timeout=60000)
    page.click('#mode-planning-btn')
    page.wait_for_selector('#sec-guided', state='visible', timeout=30000)
    reopened = http_open(base, wid)
    assert reopened['work']['productionMode'] == 'guided'
    rscene = next(s for s in reopened['videoRequest']['scenes'] if str(s['id']) == scene_id)
    assert 'Naracao integrada R1 HF05F' in (rscene.get('narration') or ''), rscene
    note('r1-reabertura', 'estado persistido apos reload (modo guiado, edicao preservada)')
    return render_and_preserve(page, base, wid, 'R1', 'Naracao integrada R1 HF05F')


def leg_r2(page, base):
    wid = 'hf05f-r2-mth'
    create_work(page, base, wid, 'HF05F R2 Multitrack', 'multitrack-hub', 'multitrack-hub', 'advanced')
    page.click('#mode-planning-btn')
    page.wait_for_selector('#sec-advanced', state='visible', timeout=30000)
    switch_mode(page, 'guided')
    switch_mode(page, 'ai-creative')
    with page.expect_response(lambda r: '/api/works/planning?' in r.url and r.status == 200, timeout=30000):
        page.click('#p-btn-refresh')
    page.wait_for_timeout(700)
    page.fill('#creative-instruction', 'Video curto do Multitrack Hub para equipes de bandas.')
    page.click('#btn-creative-generate')
    try:
        page.wait_for_selector('#creative-proposal', state='visible', timeout=20000)
    except Exception:
        page.click('#mode-planning-btn')
        page.wait_for_selector('#creative-proposal', state='visible', timeout=60000)
    assert 'rateio' in page.input_value('#creative-f-hook').lower(), page.input_value('#creative-f-hook')
    note('r2-criativo', 'proposta Multitrack do stub revisada (NAO aceita neste cenario)')
    switch_mode(page, 'advanced')
    scene_id = page.evaluate("() => String((draft.scenes || [])[0].id)")
    page.locator(f'#advanced-timeline [data-scene-id="{scene_id}"]').first.click()
    page.fill('#advanced-f-duration', '5000')
    page.fill('#advanced-f-narration', 'Naracao integrada R2 HF05F do Multitrack Hub.')
    page.wait_for_timeout(500)
    page.click('#btn-advanced-save')
    page.wait_for_timeout(1800)
    page.reload(wait_until='load')
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1200)
    page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", wid)
    page.wait_for_function('() => !!(window.planningOverview && window.planningOverview.planning)', timeout=60000)
    page.click('#mode-planning-btn')
    page.wait_for_selector('#sec-advanced', state='visible', timeout=30000)
    reopened = http_open(base, wid)
    rscene = next(s for s in reopened['videoRequest']['scenes'] if str(s['id']) == scene_id)
    assert rscene.get('durationMs') == 5000, rscene
    assert 'Naracao integrada R2 HF05F' in (rscene.get('narration') or ''), rscene
    note('r2-reabertura', 'duracao e narracao editadas persistidas apos reload')
    return render_and_preserve(page, base, wid, 'R2', 'Naracao integrada R2 HF05F',
                                 forbidden=('Marca Salão', 'agendamento'))


def _isolate_saved_connections(root):
    """Remove seleções de Conexões E a config legada durante a prova.

    `studio_creative.resolve_config` prioriza a Conexão selecionada do
    projeto sobre o legado por ambiente, e `load_llm_config` le a config
    legada salva com o ambiente apenas como fallback — sem isolar os dois,
    uma estação configurada faria chamadas reais em vez do stub (P1 05F).
    Retorna os bytes originais para restore no finally.
    """
    saved = {}
    path = os.path.join(root, '.workspace', 'studio', 'connections.json')
    if os.path.isfile(path):
        raw = open(path, 'rb').read()
        saved['connections'] = raw
        try:
            doc = json.loads(raw.decode('utf-8'))
        except Exception:
            doc = None
        if doc and doc.get('selections'):
            doc['selections'] = {}
            with open(path, 'w', encoding='utf-8') as fh:
                json.dump(doc, fh, ensure_ascii=False, indent=1)
    legacy = os.path.join(root, '.workspace', 'studio', 'llm-config.json')
    if os.path.isfile(legacy):
        saved['legacy'] = open(legacy, 'rb').read()
        os.replace(legacy, legacy + '.proof-bak')
    return saved


def _restore_saved_connections(root, saved):
    if not saved:
        return
    if saved.get('connections') is not None:
        path = os.path.join(root, '.workspace', 'studio', 'connections.json')
        with open(path, 'wb') as fh:
            fh.write(saved['connections'])
    legacy = os.path.join(root, '.workspace', 'studio', 'llm-config.json')
    if saved.get('legacy') is not None:
        with open(legacy, 'wb') as fh:
            fh.write(saved['legacy'])
        if os.path.isfile(legacy + '.proof-bak'):
            os.remove(legacy + '.proof-bak')
    elif os.path.isfile(legacy + '.proof-bak'):
        os.replace(legacy + '.proof-bak', legacy)


def main(port):
    _saved_conn_raw = _isolate_saved_connections(ROOT)
    stub = ThreadingHTTPServer(('127.0.0.1', 0), _StubHandler)
    stub_port = stub.server_address[1]
    threading.Thread(target=stub.serve_forever, daemon=True).start()
    env_keys = ('STUDIO_LLM_ENABLED', 'STUDIO_LLM_ENDPOINT', 'STUDIO_LLM_MODEL', 'STUDIO_LLM_TIMEOUT_SEC')
    saved_env = {k: os.environ.get(k) for k in env_keys}
    os.environ['STUDIO_LLM_ENABLED'] = '1'
    os.environ['STUDIO_LLM_ENDPOINT'] = f'http://127.0.0.1:{stub_port}/v1/chat/completions'
    os.environ['STUDIO_LLM_MODEL'] = 'stub-integrated-1'
    os.environ['STUDIO_LLM_TIMEOUT_SEC'] = '30'
    base = f'http://127.0.0.1:{port}'
    try:
        httpd, studio = video_studio.make_server(ROOT, port)
        for _proj in ('platform/examples/projects/marca-salao-social.project.json',
                      'platform/examples/projects/multitrack-hub-social.project.json'):
            _avail = studio_creative.availability(studio, project=_proj)
            assert _avail['source'] != 'connection', (
                f'isolamento falhou: { _proj} resolveria para Conexao salva ({_avail})')
        _cfg = llm_adapter.load_llm_config(studio)
        assert '127.0.0.1' in (_cfg.get('endpoint') or ''), (
            f'endpoint efetivo nao e o stub local: {_cfg.get("endpoint")!r}')
    except Exception:
        _restore_saved_connections(ROOT, _saved_conn_raw)
        stub.shutdown()
        raise
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            rec1 = leg_r1(page, base) if LEG in ('all', 'R1') else None
            rec2 = leg_r2(page, base) if LEG in ('all', 'R2') else None
            browser.close()
            assert not errors, errors[:3]
            os.makedirs(ARCH, exist_ok=True)
            summary = {'R1': rec1, 'R2': rec2}
            json.dump(summary, open(os.path.join(ARCH, 'renders-summary.json'), 'w', encoding='utf-8'),
                      ensure_ascii=False, indent=1)
            print('studio-integrated-render journey proof ok')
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
        _restore_saved_connections(ROOT, _saved_conn_raw)
        for wid in created:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)


LEG = 'all'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=9051)
    parser.add_argument('--leg', choices=('all', 'R1', 'R2'), default='all',
                        help='executa somente a perna indicada (economiza o orcamento de renders)')
    args = parser.parse_args()
    LEG = args.leg
    raise SystemExit(main(args.port))

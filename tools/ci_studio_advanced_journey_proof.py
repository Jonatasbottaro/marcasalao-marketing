"""Jornada em navegador real do modo avancado (HF-FIRST-04).

Percorre pela interface real: criar trabalho advanced nas duas marcas,
workspace avancado (cenas/timeline/propriedades/preview honesto), selecao
sincronizada por ID estavel, edicao de duracao/texto/narracao/midia,
negativa de duracao invalida, sincronia com o editor de Videos,
persistencia e reabertura, e UMA renderizacao sintetica autorizada a
partir do trabalho efetivamente editado (fila existente, HyperFrames),
com verificacao VIDEO CLEAN, narracao TXT, manifesto e inspecao de frame.

Uso:
  python tools/ci_studio_advanced_journey_proof.py [--port 8979]
"""

import argparse
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess as _subprocess
import sys
import time

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import render_local as _rl  # noqa: E402
import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

RUNS = os.path.join(ROOT, '.workspace', 'logs', 'hf04-advanced', 'runs')
SHOTS = os.path.join(RUNS, 'shots')
report = []
created = []

NARRATION_MARKER = 'Naracao avancada HF04 homologacao'
CAPTION_MARKER = 'Legenda avancada HF04'
NEW_DURATION = 4500


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def shot(page, name, sel=None):
    os.makedirs(SHOTS, exist_ok=True)
    target = os.path.join(SHOTS, name)
    try:
        if sel:
            page.locator(sel).first.screenshot(path=target)
        else:
            page.screenshot(path=target)
    except Exception:
        page.screenshot(path=target)
    note('captura', os.path.relpath(target, ROOT).replace(os.sep, '/'))


def http_json(path, method='GET', body=None):
    import urllib.request
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(path, data=data, method=method)
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.load(resp)


def create_advanced_work(page, base, work_id, name, tenant, template):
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
    page.select_option('#work-mode', 'advanced')
    page.fill('#work-name', name)
    page.fill('#work-id', work_id)
    created.append(work_id)
    page.click('#btn-create-work')
    page.wait_for_selector('#mode-video', state='visible', timeout=60000)
    work = http_json(f'{base}/api/works/open?id={work_id}').get('work') or {}
    assert work.get('productionMode') == 'advanced', work.get('productionMode')
    assert work.get('tenantId') == tenant, work.get('tenantId')
    note('criar', f'{work_id} criado em modo advanced (tenant {tenant})')
    return work


def open_planning_advanced(page, work_id):
    page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", work_id)
    page.wait_for_function("""() => !!(window.planningOverview && window.planningOverview.planning)""",
                           timeout=60000)
    page.click('#mode-planning-btn')
    page.wait_for_selector('#mode-planning', state='visible', timeout=30000)
    page.wait_for_selector('#sec-advanced', state='visible', timeout=30000)


def draft_scene(page, scene_id):
    return page.evaluate("""(sid) => {
        const s = (draft.scenes || []).find(x => String(x.id) === String(sid));
        return s ? JSON.parse(JSON.stringify(s)) : null;
    }""", scene_id)


def editing_leg(page, base, work_id):
    open_planning_advanced(page, work_id)
    page.wait_for_timeout(1200)
    summary = page.locator('#advanced-summary').inner_text()
    note('adv-resumo', summary[:240])
    scene_ids = page.evaluate("""() => (draft.scenes || []).map(s => String(s.id))""")
    assert scene_ids, 'trabalho do template sem cenas no draft'
    note('adv-cenas', f'{len(scene_ids)} cena(s) do template: {scene_ids}')
    shot(page, 'adv-01-workspace.png', '#sec-advanced')

    # Selecao sincronizada pela timeline (segundo segmento, se houver).
    target_id = scene_ids[1] if len(scene_ids) > 1 else scene_ids[0]
    page.locator(f'#advanced-timeline [data-scene-id="{target_id}"]').first.click()
    page.wait_for_function("""(sid) => {
        const inp = document.getElementById('advanced-f-id');
        return inp && String(inp.value) === String(sid);
    }""", arg=target_id, timeout=15000)
    note('adv-selecao-timeline', f'timeline selecionou a cena {target_id} por ID estavel')

    # Negativa: duracao invalida e ignorada (servidor/editor nao aceitam 0).
    before_dur = draft_scene(page, target_id)['durationMs']
    page.fill('#advanced-f-duration', '0')
    page.wait_for_timeout(600)
    after_dur = draft_scene(page, target_id)['durationMs']
    assert after_dur == before_dur, f'duracao invalida foi aplicada: {before_dur} -> {after_dur}'
    note('adv-negativa-duracao', f'duracao 0 ignorada (permanece {before_dur}ms)')

    # Edicoes suportadas: duracao, legenda, narracao e midia.
    page.fill('#advanced-f-duration', str(NEW_DURATION))
    page.fill('#advanced-f-caption', CAPTION_MARKER)
    page.fill('#advanced-f-narration', NARRATION_MARKER + ' em cena editada pelo modo avancado.')
    page.wait_for_timeout(400)
    media_opts = page.evaluate("""() => [...document.querySelectorAll('#advanced-f-media option')].map(o => o.value).filter(Boolean)""")
    cur_media = draft_scene(page, target_id).get('mediaId') or ''
    alt_media = next((m for m in media_opts if m != cur_media), '')
    if alt_media:
        page.select_option('#advanced-f-media', alt_media)
        page.wait_for_timeout(600)
        note('adv-midia', f'midia da cena {target_id}: {cur_media!r} -> {alt_media!r}')
    else:
        note('adv-midia', 'template com uma unica midia; selecao mantida')
    edited = draft_scene(page, target_id)
    assert edited['durationMs'] == NEW_DURATION, edited
    assert edited.get('caption') == CAPTION_MARKER, edited
    assert NARRATION_MARKER in (edited.get('narration') or ''), edited
    note('adv-edicao', f"propriedades aplicadas no draft da cena {target_id}")

    # Sincronia com o editor de Videos: o card da cena reflete a edicao.
    # (No shell Astryx o botao classico nao troca o modo; setMode e a API real.)
    page.evaluate("() => { if (typeof setMode === 'function') setMode('video'); }")
    page.wait_for_selector('#mode-video', state='visible', timeout=30000)
    page.wait_for_timeout(800)
    synced = page.evaluate("""(sid) => {
        const cards = [...document.querySelectorAll('#scenes-list .scene')];
        const card = cards.find(c => {
            const inp = c.querySelector('input[type="text"]');
            return inp && String(inp.value) === String(sid);
        });
        if (!card) return null;
        const vals = [...card.querySelectorAll('input, textarea')].map(el => el.value || '');
        return {active: card.classList.contains('active-scene'), vals};
    }""", target_id)
    assert synced and any(CAPTION_MARKER in v for v in synced['vals']), synced
    note('adv-sincronia-videos', f"card da cena em Videos reflete a edicao (ativa={synced['active']})")

    # Volta ao Planejamento: painel avancado segue mostrando a edicao.
    page.click('#mode-planning-btn')
    page.wait_for_selector('#sec-advanced', state='visible', timeout=30000)
    page.wait_for_function("""(cap) => {
        const inp = document.getElementById('advanced-f-caption');
        return inp && inp.value === cap;
    }""", arg=CAPTION_MARKER, timeout=15000)
    preview_txt = page.locator('#advanced-preview').inner_text()
    assert 'Preview' in preview_txt and 'atualizada' not in preview_txt.lower() or 'atual' in preview_txt.lower(), preview_txt
    note('adv-preview-estado', preview_txt.replace('\n', ' ')[:220])
    shot(page, 'adv-02-editado.png', '#sec-advanced')
    return target_id, alt_media


def save_and_reopen(page, base, work_id, scene_id):
    page.click('#btn-advanced-save')
    page.wait_for_timeout(2000)
    err = page.evaluate("""() => {
        const b = document.getElementById('advanced-error');
        return b && !b.hidden ? b.innerText : '';
    }""")
    assert not err, err
    page.reload(wait_until='load')
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1500)
    open_planning_advanced(page, work_id)
    page.wait_for_timeout(1000)
    persisted = draft_scene(page, scene_id)
    assert persisted and persisted.get('caption') == CAPTION_MARKER, persisted
    assert persisted.get('durationMs') == NEW_DURATION, persisted
    assert NARRATION_MARKER in (persisted.get('narration') or ''), persisted
    mode = page.evaluate("""async (id) => {
        const d = await fetch('/api/works/open?id=' + encodeURIComponent(id)).then(r => r.json());
        return d.work && d.work.productionMode;
    }""", work_id)
    assert mode == 'advanced', mode
    note('adv-reabertura', f'cena {scene_id} persistida apos reload (modo advanced preservado)')
    shot(page, 'adv-03-reaberto.png', '#sec-advanced')


def _walk_manifest(o):
    if isinstance(o, dict):
        if isinstance(o.get('sha256'), str) and isinstance(o.get('path'), str):
            yield o
        for val in o.values():
            yield from _walk_manifest(val)
    elif isinstance(o, list):
        for val in o:
            yield from _walk_manifest(val)


def _inside_root(path, root):
    rp = os.path.realpath(path)
    rr = os.path.realpath(root)
    return os.path.commonpath([rp, rr]) == rr


def verify_manifest_hashes(manifest_path, work_dir, root):
    """Recomputa os hashes do manifesto; qualquer divergencia FALHA a prova.

    Manifesto ausente, artefato ausente, caminho fora da raiz autorizada,
    hash divergente ou zero hashes verificados levantam AssertionError —
    nunca um passe silencioso (HF-FIRST-04F). Retorna a contagem verificada.
    """
    assert os.path.isfile(manifest_path), f'manifesto nao encontrado: {manifest_path}'
    man = json.load(open(manifest_path, encoding='utf-8'))
    entries = list(_walk_manifest(man))
    assert entries, 'manifesto sem entradas com sha256/path: nenhum hash a verificar'
    checked = 0
    for entry in entries:
        raw = entry['path'].replace('\\', '/')
        direct = os.path.join(root, raw)
        if not _inside_root(direct, root):
            raise AssertionError(f'caminho do manifesto fora da area autorizada: {entry["path"]}')
        candidates = [direct,
                      os.path.join(os.path.dirname(os.path.abspath(manifest_path)), raw),
                      os.path.join(work_dir, raw)]
        cand = next((c for c in candidates if os.path.isfile(c) and _inside_root(c, root)), None)
        if cand is None:
            base = os.path.basename(raw)
            for dirpath, _d, files in os.walk(work_dir):
                if base in files:
                    found = os.path.join(dirpath, base)
                    if _inside_root(found, root):
                        cand = found
                    break
        assert cand, f'artefato do manifesto nao localizado: {entry["path"]}'
        h = hashlib.sha256(open(cand, 'rb').read()).hexdigest()
        assert h.lower() == entry['sha256'].lower(), f'hash divergente: {entry["path"]}'
        checked += 1
    assert checked >= 1, 'nenhum hash do manifesto foi recomputado'
    return checked


def render_leg(page, base, work_id):
    """Unica renderizacao sintetizada autorizada: trabalho editado no modo avancado."""
    enq = page.evaluate("""async (wid) => {
        const plan = await fetch('/api/queue/plan', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({workIds: [wid]})}).then(r => r.json());
        const opts = (plan.works[0] || {}).options || [];
        const chosen = opts.find(o => o.available &&
            JSON.stringify(o).toLowerCase().includes('hyperframes')) || opts.find(o => o.available);
        if (!chosen) return {error: 'sem opcao', options: opts, plan};
        const res = await fetch('/api/queue/enqueue', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({label: 'Render HF04 modo avancado',
                items: [{workId: wid, modality: chosen.modality, profileId: chosen.profileId}]})
        }).then(r => r.json());
        return {chosen, res};
    }""", work_id)
    note('render-enqueue', json.dumps(enq.get('chosen'), ensure_ascii=False)[:300])
    assert enq.get('res', {}).get('ok'), enq
    db = os.path.join(ROOT, '.workspace', 'studio', 'production-queue.sqlite')
    deadline = time.time() + 900
    status = None
    while time.time() + 0 < deadline:
        conn = sqlite3.connect(db)
        row = conn.execute(
            'SELECT status, error_message FROM queue_items WHERE work_id = ? ORDER BY created_at DESC LIMIT 1',
            (work_id,)).fetchone()
        conn.close()
        if row:
            status = row[0]
            if status in ('completed', 'failed', 'cancelled', 'interrupted'):
                if status != 'completed':
                    raise AssertionError(f'render do modo avancado falhou: {row[1]}')
                break
        time.sleep(2)
    assert status == 'completed', status
    note('render-fila', 'item completed pela Fila de Producao (HyperFrames)')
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
    assert mp4s, 'MP4 do modo avancado nao encontrado'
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
    assert len(videos) == 1 and not audios, 'VIDEO CLEAN violado no render avancado'
    narr_text = ''
    for t in narrations:
        narr_text += open(t, encoding='utf-8', errors='replace').read() + '\n'
    assert NARRATION_MARKER in narr_text, narr_text[:400]
    note('render-narracao', 'narracao editada no modo avancado presente no TXT separado')
    ffmpeg = shutil.which('ffmpeg')
    os.makedirs(RUNS, exist_ok=True)
    shutil.copy2(mp4, os.path.join(RUNS, 'advanced-evidence.mp4'))
    png = os.path.join(RUNS, 'advanced-frame.png')
    r = _subprocess.run([ffmpeg, '-y', '-v', 'error', '-ss', '0.5', '-i', mp4,
                         '-frames:v', '1', png], capture_output=True, timeout=180)
    assert r.returncode == 0 and os.path.isfile(png), 'frame de inspecao nao extraido'
    assert manifests, 'delivery-manifest.json ausente'
    # Preserva as evidencias ANTES de qualquer verificacao/limpeza: a prova
    # apaga os trabalhos criados no finally (HF-FIRST-04 perdeu assim o
    # manifesto/narracao originais — nao repetir).
    shutil.copy2(manifests[-1], os.path.join(RUNS, 'advanced-delivery-manifest.json'))
    for t in narrations:
        shutil.copy2(t, os.path.join(RUNS, 'advanced-narration-' + os.path.basename(t)))
    checked = verify_manifest_hashes(manifests[-1], work_dir, ROOT)
    note('render-manifesto', f'{checked} hash(es) recomputados e iguais; frame inspecionado em advanced-frame.png')


def responsive_leg(page):
    page.set_viewport_size({'width': 390, 'height': 800})
    page.wait_for_timeout(1200)
    cols = page.evaluate("""() => {
        const g = document.querySelector('.advanced-grid');
        return g ? getComputedStyle(g).gridTemplateColumns.split(' ').filter(Boolean).length : -1;
    }""")
    sw = page.evaluate("""() => ({iw: window.innerWidth, sw: document.documentElement.scrollWidth})""")
    note('responsivo-390', f'grid do workspace em {cols} coluna(s); innerWidth={sw["iw"]} scrollWidth={sw["sw"]}')
    assert cols == 1, f'workspace nao colapsou para 1 coluna em 390px (cols={cols})'
    page.set_viewport_size({'width': 1500, 'height': 1000})
    page.wait_for_timeout(600)


def main(port, render=True):
    base = f'http://127.0.0.1:{port}'
    httpd, studio = video_studio.make_server(ROOT, port)
    threading = __import__('threading')
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))

            create_advanced_work(page, base, 'hf04-advanced-ms', 'HF04 Avancado Marca Salao',
                                 'marca-salao', 'marca-salao')
            scene_id, _alt = editing_leg(page, base, 'hf04-advanced-ms')
            save_and_reopen(page, base, 'hf04-advanced-ms', scene_id)
            responsive_leg(page)
            if render:
                render_leg(page, base, 'hf04-advanced-ms')
            else:
                note('render-pulado', '--no-render: nenhuma renderizacao executada nesta corrida (sem novo render real)')

            # Multimarca: mesmo workspace no Multitrack Hub, isolado.
            create_advanced_work(page, base, 'hf04-advanced-mth', 'HF04 Avancado Multitrack',
                                 'multitrack-hub', 'multitrack-hub')
            open_planning_advanced(page, 'hf04-advanced-mth')
            page.wait_for_timeout(1200)
            mth_summary = page.locator('#advanced-summary').inner_text()
            assert 'multitrack' in mth_summary.lower(), mth_summary
            assert 'marca-salao-social' not in mth_summary.lower(), mth_summary
            scene_ids = page.evaluate("""() => (draft.scenes || []).map(s => String(s.id))""")
            note('mth-workspace', f'sem vazamento Marca Salao; cenas do template: {scene_ids}')
            if scene_ids:
                page.locator(f'#advanced-timeline [data-scene-id="{scene_ids[0]}"]').first.click()
                page.wait_for_function("""(sid) => {
                    const inp = document.getElementById('advanced-f-id');
                    return inp && String(inp.value) === String(sid);
                }""", arg=scene_ids[0], timeout=15000)
            ms_again = http_json(f'{base}/api/works/open?id=hf04-advanced-ms').get('work') or {}
            assert ms_again.get('productionMode') == 'advanced', ms_again.get('productionMode')
            note('isolamento', 'trabalho marca-salao preservado apos a jornada multitrack-hub')
            shot(page, 'mth-01-workspace.png', '#sec-advanced')
            browser.close()
            assert not errors, errors[:3]
        os.makedirs(RUNS, exist_ok=True)
        with open(os.path.join(RUNS, 'advanced-journey.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
        print('studio-advanced-journey proof ok')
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
    parser.add_argument('--port', type=int, default=8979)
    parser.add_argument('--no-render', action='store_true',
                        help='pula a perna de renderizacao (nenhum render real nesta corrida)')
    args = parser.parse_args()
    raise SystemExit(main(args.port, render=not args.no_render))

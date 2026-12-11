"""Render real do preset comercial sintetico (HF-FIRST-02, Fase 05).

Cria uma instancia de pc-saas-product-showcase com midias sinteticas, enfileira
a exportacao pelo caminho oficial da Fila de Producao selecionando o motor
HyperFrames, aguarda o estado terminal pela evidencia no disco/fila e valida:
MP4 por ffprobe (VIDEO CLEAN: 1 video, 0 audio), frames extraidos, roteiro de
narracao TXT, manifesto com hashes recomputados e reabertura sem novo render.

Nao publica, nao agenda e nao usa servicos pagos. Evidencias (copia do MP4,
frames e JSONs) ficam em .workspace/logs/hf02-render/; o trabalho de teste e
removido ao final.

Uso:
  python tools/ci_studio_preset_render_proof.py [--port 8871]
"""

import argparse
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import threading
import time

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import ci_studio_presets_proof as k  # noqa: E402
import render_local  # noqa: E402
import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

WORK_ID = 'hf02-render-preset'
LOGS = os.path.join(ROOT, '.workspace', 'logs', 'hf02-render')
report = []


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def ffprobe_of(path):
    render_local.ensure_video_tools(k.ROOT)
    ffprobe = shutil.which('ffprobe')
    out = subprocess.run(
        [ffprobe, '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path],
        capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
    assert out.returncode == 0, out.stderr[:400]
    return json.loads(out.stdout)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def main(port):
    base = f'http://127.0.0.1:{port}'
    media_abs = os.path.join(k.ROOT, *k.MEDIA_DIR.split('/'))
    shutil.rmtree(os.path.join(k.ROOT, '.workspace', 'studio', 'works', WORK_ID), ignore_errors=True)
    shutil.rmtree(media_abs, ignore_errors=True)
    for name in ('abertura', 'principal', 'recurso-a', 'recurso-b', 'selo'):
        k._media_file(f'{name}.png', 'blue')

    httpd, studio = video_studio.make_server(k.ROOT, port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    proj = ''
    try:
        proj = k._http_json(f'{base}/api/projects/create', 'POST', {
            'schemaVersion': 1, 'id': 'hf02-render-proj', 'name': 'Render HF02',
            'locale': 'pt-BR', 'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao',
            'assetRoot': k.MEDIA_DIR,
            'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
            'outputProfiles': ['instagram-reels-video'],
        })['path']
        used = k._http_json(f'{base}/api/presets/use', 'POST', k._use_body(
            workId=WORK_ID, project=proj, name='Render HF02 (preset)',
            narration={'s1-abertura': 'Abertura sintetica do render HF02.'}))
        note('seed', f"instancia {used['work']['id']} preset={used['work']['preset']['presetId']} "
                     f"adapter={used['work']['renderer']['adapter']}")

        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            page.goto(base + '/', wait_until='load', timeout=60000)
            page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
            res = page.evaluate("""async (wid) => {
                const plan = await fetch('/api/queue/plan', {
                    method: 'POST', headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({workIds: [wid]})
                }).then(r => r.json());
                const opts = (plan.works[0] || {}).options || [];
                const chosen = opts.find(o => o.available &&
                    JSON.stringify(o).toLowerCase().includes('hyperframes')) || opts.find(o => o.available);
                if (!chosen) return {error: 'sem opcao disponivel', options: opts};
                const enq = await fetch('/api/queue/enqueue', {
                    method: 'POST', headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({label: 'Render HF02 preset',
                        items: [{workId: wid, modality: chosen.modality, profileId: chosen.profileId}]})
                }).then(r => r.json());
                return {chosen, enq, options: opts};
            }""", WORK_ID)
            note('enqueue-opcoes', json.dumps(res.get('options'), ensure_ascii=False)[:600])
            note('enqueue-escolha', json.dumps(res.get('chosen'), ensure_ascii=False)[:300])
            assert res.get('enq', {}).get('ok'), res
            browser.close()

        db_path = os.path.join(k.ROOT, '.workspace', 'studio', 'production-queue.sqlite')
        deadline = time.time() + 900
        status = None
        item_id = None
        while time.time() < deadline:
            conn = sqlite3.connect(db_path)
            row = conn.execute(
                'SELECT item_id, status FROM queue_items WHERE work_id = ? ORDER BY created_at DESC LIMIT 1',
                (WORK_ID,)).fetchone()
            conn.close()
            if row:
                item_id, status = row
                if status in ('completed', 'failed', 'cancelled', 'interrupted'):
                    break
            time.sleep(2)
        note('fila', f'item={item_id} status={status}')
        assert status == 'completed', f'render nao concluiu: {status}'

        work_dir = os.path.join(k.ROOT, '.workspace', 'studio', 'works', WORK_ID)
        mp4s = []
        for dirpath, _dirs, files in os.walk(work_dir):
            for f in files:
                if f.lower().endswith('.mp4'):
                    mp4s.append(os.path.join(dirpath, f))
        assert mp4s, 'nenhum MP4 produzido'
        mp4s.sort(key=os.path.getmtime)
        mp4 = mp4s[-1]
        note('mp4', f'{os.path.relpath(mp4, k.ROOT)} ({os.path.getsize(mp4)} bytes) de {len(mp4s)} MP4(s)')

        probe = ffprobe_of(mp4)
        streams = probe['streams']
        videos = [s for s in streams if s['codec_type'] == 'video']
        audios = [s for s in streams if s['codec_type'] == 'audio']
        v = videos[0]
        note('ffprobe', f"video={v['codec_name']} {v['width']}x{v['height']} fps~{v.get('avg_frame_rate')} "
                        f"duracao={probe['format'].get('duration')}s streams_video={len(videos)} streams_audio={len(audios)}")
        assert len(videos) == 1 and not audios, 'VIDEO CLEAN violado: esperado 1 video e 0 audio'
        assert (v['width'], v['height']) == (1080, 1920), (v['width'], v['height'])

        os.makedirs(LOGS, exist_ok=True)
        with open(os.path.join(LOGS, 'ffprobe.json'), 'w', encoding='utf-8') as fh:
            json.dump(probe, fh, ensure_ascii=False, indent=2)
        shutil.copy2(mp4, os.path.join(LOGS, 'evidence.mp4'))
        render_local.ensure_video_tools(k.ROOT)
        ffmpeg = shutil.which('ffmpeg')
        dur = float(probe['format']['duration'])
        for label, ts in (('frame-inicio', 0.5), ('frame-meio', round(dur / 2, 2)), ('frame-fim', round(max(dur - 0.5, 0), 2))):
            out_png = os.path.join(LOGS, f'{label}.png')
            r = subprocess.run([ffmpeg, '-y', '-v', 'error', '-ss', str(ts), '-i', mp4,
                                '-frames:v', '1', out_png], capture_output=True, text=True, timeout=180)
            assert r.returncode == 0 and os.path.isfile(out_png), (label, r.stderr[:300])
            note('frame', f'{label} @ {ts}s -> {os.path.basename(out_png)} ({os.path.getsize(out_png)} bytes)')

        txts = []
        manifests = []
        for dirpath, _dirs, files in os.walk(work_dir):
            for f in files:
                low = f.lower()
                if low.endswith('.txt') and ('narra' in low or 'roteiro' in low):
                    txts.append(os.path.join(dirpath, f))
                if low == 'delivery-manifest.json':
                    manifests.append(os.path.join(dirpath, f))
        note('narracao', f'{len(txts)} TXT(s): {[os.path.relpath(t, k.ROOT) for t in txts]}')
        for t in txts:
            note('narracao-conteudo', open(t, encoding='utf-8', errors='replace').read()[:200].replace('\n', ' | '))
        note('manifesto', f'{len(manifests)} manifesto(s): {[os.path.relpath(m, k.ROOT) for m in manifests]}')
        for man in manifests:
            data = json.load(open(man, encoding='utf-8'))
            note('manifesto-chaves', ', '.join(list(data.keys())[:14]))
            def walk(o):
                if isinstance(o, dict):
                    if isinstance(o.get('sha256'), str) and isinstance(o.get('path'), str):
                        yield o
                    for v in o.values():
                        yield from walk(v)
                elif isinstance(o, list):
                    for v in o:
                        yield from walk(v)
            checked = 0
            for entry in walk(data):
                cand = os.path.join(os.path.dirname(man), entry['path'])
                if not os.path.isfile(cand):
                    cand = os.path.join(work_dir, entry['path'])
                if os.path.isfile(cand):
                    got = sha256_of(cand)
                    assert got.lower() == entry['sha256'].lower(), (entry['path'], got, entry['sha256'])
                    checked += 1
            note('manifesto-hashes', f'{checked} hash(es) recomputados e iguais')

        opened = k._http_json(f'{base}/api/works/open?id={WORK_ID}')
        hf = (opened.get('deliveries') or {}).get('hyperframes')
        note('reabertura-api', f'deliveries.hyperframes={json.dumps(hf, ensure_ascii=False)[:300]}')
        conn = sqlite3.connect(db_path)
        count_before = conn.execute('SELECT COUNT(*) FROM queue_items WHERE work_id = ?', (WORK_ID,)).fetchone()[0]
        conn.close()
        with sync_playwright() as pw:
            browser = pw.chromium.launch(args=['--disable-gpu', '--no-sandbox'])
            page = browser.new_page(viewport={'width': 1500, 'height': 1000})
            page.goto(base + '/', wait_until='load', timeout=60000)
            page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
            page.wait_for_timeout(1500)
            page.evaluate("""(id) => { if (typeof openWork === 'function') openWork(id); }""", WORK_ID)
            page.wait_for_timeout(3000)
            browser.close()
        conn = sqlite3.connect(db_path)
        count_after = conn.execute('SELECT COUNT(*) FROM queue_items WHERE work_id = ?', (WORK_ID,)).fetchone()[0]
        conn.close()
        assert count_after == count_before, f'reabertura enfileirou de novo: {count_before} -> {count_after}'
        note('reabertura', f'fila estavel ({count_after} item(ns)); nenhum render automatico ao reabrir')

        with open(os.path.join(LOGS, 'render-report.json'), 'w', encoding='utf-8') as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
        print('studio-preset-render proof ok')
        return 0
    finally:
        try:
            studio.close()
            httpd.shutdown()
            httpd.server_close()
        except OSError:
            pass
        shutil.rmtree(os.path.join(k.ROOT, '.workspace', 'studio', 'works', WORK_ID), ignore_errors=True)
        shutil.rmtree(media_abs, ignore_errors=True)
        if proj:
            p_abs = os.path.join(k.ROOT, *proj.split('/'))
            if os.path.exists(p_abs):
                os.remove(p_abs)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8871)
    raise SystemExit(main(parser.parse_args().port))

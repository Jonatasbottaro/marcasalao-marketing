"""Laboratorio criativo sintetico HF-FIRST-06A (sem IA, sem publicacao).

Renderiza no maximo 2 candidatas sinteticas (R1/R2) pela Fila de Producao com
HyperFrames local e VIDEO CLEAN:
- Candidata A (Marca Salao, institucional): trabalho sintetico criado e
  renderizado;
- Candidata B (registro de variante): DUPLICACAO da A pela funcionalidade de
  duplicar trabalhos, com roteiro problema/solucao distinto, renderizada;
- Candidata C: apenas plano registrado (PLANNED_NOT_RENDERED), sem gasto de
  render.
Cada render preserva MP4/manifesto/narracao/ffprobe/frames/contact-sheet e
registro com hashes recomputados em .workspace/creative-lab/hf06a/ ANTES de
qualquer limpeza. Nenhuma chamada real de IA: politica stub-only + orcamento
0 + stores isolados em .workspace/tmp/hf06a/.

Uso: python tools/ci_studio_creative_lab_06a.py [--skip-render]
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)


def principal_root(start):
    git = shutil.which('git') or 'git'
    try:
        common = subprocess.run([git, '-C', start, 'rev-parse', '--git-common-dir'],
                                capture_output=True, text=True, timeout=60, check=True).stdout.strip()
        common_path = common if os.path.isabs(common) else os.path.join(start, common)
        main = os.path.dirname(os.path.realpath(common_path))
        return main if os.path.isdir(main) else start
    except Exception:
        return start


MAIN_ROOT = principal_root(ROOT)
LAB_DIR = os.path.join(MAIN_ROOT, '.workspace', 'creative-lab', 'hf06a')
TMP_DIR = os.path.join(ROOT, '.workspace', 'tmp', 'hf06a')
assert os.path.commonpath([os.path.realpath(LAB_DIR), os.path.realpath(MAIN_ROOT)]) == os.path.realpath(MAIN_ROOT)
os.makedirs(TMP_DIR, exist_ok=True)
os.makedirs(LAB_DIR, exist_ok=True)

os.environ['STUDIO_AI_POLICY'] = 'stub-only'
os.environ['STUDIO_AI_BUDGET_CALLS'] = '0'
os.environ['STUDIO_AI_BUDGET_FILE'] = os.path.join(TMP_DIR, 'ai-budget.json')
os.environ['STUDIO_AI_LIMITS_FILE'] = os.path.join(TMP_DIR, 'ai-limits.json')
os.environ['STUDIO_CONNECTIONS_FILE'] = os.path.join(TMP_DIR, 'connections.json')
os.environ['STUDIO_LLM_CONFIG_FILE'] = os.path.join(TMP_DIR, 'llm-config.json')
_tool_candidates = [os.path.join(MAIN_ROOT, '.workspace', 'tools', 'ffmpeg'),
                    os.path.join(MAIN_ROOT, '.workspace', 'tools', 'node24')]
_node_root = os.path.join(MAIN_ROOT, '.workspace', 'tools', 'node')
if os.path.isdir(_node_root):
    for _entry in sorted(os.listdir(_node_root)):
        _tool_candidates.append(os.path.join(_node_root, _entry))
for _tools in _tool_candidates:
    if os.path.isdir(_tools) and _tools not in os.environ.get('PATH', ''):
        os.environ['PATH'] = _tools + os.pathsep + os.environ.get('PATH', '')
_gbash = os.path.join(MAIN_ROOT, '.workspace', 'tools', 'gitbash', 'bin', 'bash.exe')
if os.path.isfile(_gbash):
    # O wrapper do adaptador HyperFrames roda via bash POSIX: sem este BASH,
    # o shell resolvido pode nao executar o wrapper (codigo 127).
    os.environ['BASH'] = _gbash

import render_local as _rl  # noqa: E402
import video_studio  # noqa: E402

report = []


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def _walk_entries(node):
    if isinstance(node, dict):
        if isinstance(node.get('path'), str) and isinstance(node.get('sha256'), str):
            yield node
        for value in node.values():
            yield from _walk_entries(value)
    elif isinstance(node, list):
        for value in node:
            yield from _walk_entries(value)


def verify_manifest(manifest_path):
    man = json.load(open(manifest_path, encoding='utf-8'))
    entries = list(_walk_entries(man))
    assert entries, 'manifesto sem entradas com sha256/path'
    checked = 0
    for entry in entries:
        raw = entry['path'].replace('\\', '/')
        direct = os.path.realpath(os.path.join(ROOT, raw))
        assert os.path.commonpath([direct, os.path.realpath(ROOT)]) == os.path.realpath(ROOT), entry['path']
        assert os.path.isfile(direct), f'artefato ausente: {entry["path"]}'
        digest = hashlib.sha256(open(direct, 'rb').read()).hexdigest()
        assert digest.lower() == entry['sha256'].lower(), f'hash divergente: {entry["path"]}'
        checked += 1
    return checked


def customize_scenes(vreq, narration_lines, title_caption):
    scenes = vreq.get('scenes') or []
    for idx, scene in enumerate(scenes):
        if not isinstance(scene, dict):
            continue
        if idx < len(narration_lines):
            scene['narration'] = narration_lines[idx]
        if idx == 0 and title_caption:
            for key in ('caption', 'title', 'headline', 'text'):
                if isinstance(scene.get(key), str) and scene[key].strip():
                    scene[key] = title_caption
                    break
    return vreq


def render_and_preserve(studio, work_id, candidate_dir, idem_key, label):
    plan = studio.queue.plan_batch([work_id])
    options = (plan['works'][0] or {}).get('options') or []
    chosen = next((o for o in options if o.get('available') and o.get('modality') == 'hyperframes'), None)
    assert chosen, f'sem opcao HyperFrames disponivel para {work_id}: {options}'
    batch = studio.queue.enqueue_batch(
        [{'workId': work_id, 'modality': chosen['modality'], 'profileId': chosen['profileId']}],
        idempotency_key=idem_key, label=label)
    note('enqueue', f'{work_id} lote {batch["batchId"]} item {batch["items"][0]["itemId"]}')
    deadline = time.time() + 1200
    status = None
    while time.time() < deadline:
        current = studio.queue.get_batch(batch['batchId'])
        status = current.get('batchStatus') or (current.get('counts') or {})
        counts = current.get('counts') or {}
        if counts.get('completed') == counts.get('total') and counts.get('total'):
            status = 'completed'
            break
        if current.get('batchStatus') in ('failed', 'cancelled', 'interrupted', 'partial'):
            raise AssertionError(f'render falhou para {work_id}: {current}')
        if counts.get('failed'):
            raise AssertionError(f'render falhou para {work_id}: {current}')
        time.sleep(3)
    assert status == 'completed', (work_id, status)
    note('render', f'{work_id} completed pela Fila de Producao (HyperFrames)')

    work_dir = os.path.join(ROOT, '.workspace', 'studio', 'works', work_id)
    manifests = []
    for dirpath, _dirs, files in os.walk(work_dir):
        if 'delivery-manifest.json' in files:
            manifests.append(os.path.join(dirpath, 'delivery-manifest.json'))
    assert manifests, 'manifesto de entrega nao encontrado'
    manifest = sorted(manifests, key=os.path.getmtime)[-1]
    man = json.load(open(manifest, encoding='utf-8'))
    artifacts = man.get('artifacts') or {}
    video_entry = artifacts.get('video') or {}
    narration_entry = artifacts.get('narration') or {}
    mp4_src = os.path.join(ROOT, video_entry['path'].replace('\\', '/'))
    narration_src = os.path.join(ROOT, narration_entry['path'].replace('\\', '/')) if narration_entry.get('path') else None
    assert os.path.isfile(mp4_src), mp4_src

    # Preserva primeiro, verifica depois.
    os.makedirs(candidate_dir, exist_ok=True)
    shutil.copy2(mp4_src, os.path.join(candidate_dir, 'evidence.mp4'))
    shutil.copy2(manifest, os.path.join(candidate_dir, 'delivery-manifest.json'))
    if narration_src and os.path.isfile(narration_src):
        shutil.copy2(narration_src, os.path.join(candidate_dir, 'narration.txt'))
    checked = verify_manifest(manifest)
    manifest_sha = hashlib.sha256(open(manifest, 'rb').read()).hexdigest()

    _rl.ensure_video_tools(ROOT)
    ffprobe = shutil.which('ffprobe') or os.path.join(MAIN_ROOT, '.workspace', 'tools', 'ffmpeg', 'ffprobe.exe')
    ffmpeg = shutil.which('ffmpeg') or os.path.join(MAIN_ROOT, '.workspace', 'tools', 'ffmpeg', 'ffmpeg.exe')
    probe_out = subprocess.run([ffprobe, '-v', 'error', '-show_streams', '-show_format', '-of', 'json', mp4_src],
                               capture_output=True, text=True, timeout=120)
    probe = json.loads(probe_out.stdout)
    json.dump(probe, open(os.path.join(candidate_dir, 'ffprobe.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    videos = [s for s in probe['streams'] if s['codec_type'] == 'video']
    audios = [s for s in probe['streams'] if s['codec_type'] == 'audio']
    assert len(videos) == 1 and not audios, 'VIDEO CLEAN violado (audio presente)'
    duration = float(probe['format'].get('duration') or 0)
    frame_files = []
    for label_frame, ts in (('inicio', 0.5), ('meio', max(0.6, duration / 2.0)), ('fim', max(0.7, duration - 0.5))):
        png = os.path.join(candidate_dir, f'frame-{label_frame}.png')
        run = subprocess.run([ffmpeg, '-y', '-v', 'error', '-ss', f'{ts:.2f}', '-i', mp4_src,
                              '-frames:v', '1', png], capture_output=True, timeout=180)
        assert run.returncode == 0 and os.path.isfile(png), label_frame
        frame_files.append(png)
    sheet = os.path.join(candidate_dir, 'contact-sheet.png')
    sheet_run = subprocess.run([
        ffmpeg, '-y', '-v', 'error',
        '-i', frame_files[0], '-i', frame_files[1], '-i', frame_files[2],
        '-filter_complex', '[0:v]scale=360:-1[a];[1:v]scale=360:-1[b];[2:v]scale=360:-1[c];[a][b][c]hstack=inputs=3',
        '-frames:v', '1', sheet], capture_output=True, timeout=180)
    assert sheet_run.returncode == 0 and os.path.isfile(sheet), 'contact-sheet'
    record = {
        'workId': work_id,
        'batchId': batch['batchId'],
        'itemId': batch['items'][0]['itemId'],
        'manifestSha256': manifest_sha,
        'hashesVerified': checked,
        'mp4Sha256': hashlib.sha256(open(os.path.join(candidate_dir, 'evidence.mp4'), 'rb').read()).hexdigest(),
        'ffprobe': {'codec': videos[0].get('codec_name'), 'width': videos[0].get('width'),
                    'height': videos[0].get('height'), 'duration': duration,
                    'videoStreams': len(videos), 'audioStreams': len(audios)},
        'captionsMode': man.get('captionsMode'),
        'preservedFiles': sorted(os.listdir(candidate_dir)),
        'renderedAt': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
    }
    json.dump(record, open(os.path.join(candidate_dir, 'render-record.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    note('preservado', f'{candidate_dir}: {checked} hash(es) conferidos; ffprobe {record["ffprobe"]}')
    return record


def find_marca_salao_project(studio):
    for proj in studio.list_projects():
        path = (proj.get('path') or '')
        if 'marca-salao' in path:
            return path
    raise AssertionError('projeto Marca Salao nao encontrado no catalogo')


def build_gallery(candidates):
    rows = []
    for cand in candidates:
        record = cand.get('record') or {}
        probe = record.get('ffprobe') or {}
        if cand['status'] == 'rendered':
            media = f'<video controls muted playsinline src="{cand["dir"]}/evidence.mp4" style="max-width:240px"></video>'
            sheet = f'<img src="{cand["dir"]}/contact-sheet.png" alt="Contact sheet {cand["id"]}" style="max-width:520px">'
        else:
            media = '<p>Planejada — nenhum render executado.</p>'
            sheet = ''
        rows.append(f'''<section><h2>{cand['title']}</h2><p>{cand['direction']}</p>
<p>Estado: <strong>{cand['status']}</strong> · Trabalho: {cand.get('workId') or '—'} · Duração: {probe.get('duration', '—')}s · {probe.get('width', '—')}x{probe.get('height', '—')}</p>
{media}{sheet}
<div><label>Legibilidade (0–5) <input type="number" min="0" max="5" placeholder=""></label>
<label>Movimento (0–5) <input type="number" min="0" max="5" placeholder=""></label>
<label>Marca (0–5) <input type="number" min="0" max="5" placeholder=""></label>
<label>Chamada (0–5) <input type="number" min="0" max="5" placeholder=""></label>
<label>Preferida? <input type="checkbox"></label>
<label>Notas <input type="text" placeholder="avaliação humana local (preferência não é aprovação comercial)"></label></div>
</section>''')
    html = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
            '<title>Laboratório Criativo HF-FIRST-06A</title></head><body>'
            '<h1>Laboratório Criativo — HF-FIRST-06A</h1>'
            '<p>Candidatas sintéticas locais. Avaliação humana fica vazia por padrão; preferência registrada aqui não é aprovação comercial nem autorização de publicação.</p>'
            + '\n'.join(rows) + '</body></html>')
    with open(os.path.join(LAB_DIR, 'index.html'), 'w', encoding='utf-8') as fh:
        fh.write(html)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skip-render', action='store_true', help='apenas planeja candidatos A/B/C (0 renders)')
    args = parser.parse_args()
    studio = video_studio.Studio(ROOT, 0, auto_start_queue=True)
    candidates = []
    try:
        project = find_marca_salao_project(studio)
        # Candidata A — institucional Marca Salao
        wid_a = 'hf06a-cand-a-ms'
        work_dir_a = os.path.join(ROOT, '.workspace', 'studio', 'works', wid_a)
        if os.path.isdir(work_dir_a):
            shutil.rmtree(work_dir_a, ignore_errors=True)
        studio.create_work({'id': wid_a, 'name': 'Lab 06A A — Institucional Marca Salao',
                            'project': project, 'template': 'marca-salao', 'productionMode': 'guided'})
        studio.save_work_renderer({'workId': wid_a, 'renderer': 'hyperframes'})
        opened_a = studio.open_work(wid_a)
        vreq_a = customize_scenes(opened_a['videoRequest'], [
            'Marca Salao: organizar o salao em um so lugar, com calma e clareza.',
            'Agenda, atendimento e clientes reunidos em uma rotina simples.',
            'Menos papel solto, mais tempo para cuidar de quem chega.',
            'Conheca o Marca Salao e monte seu salao do seu jeito.',
        ], 'Marca Salao — seu salao organizado')
        studio.save_work({'workId': wid_a, 'videoRequest': vreq_a, 'captionsMode': 'clean'})
        check_a = studio.preflight_check(wid_a)
        note('preflight A', f'{check_a["status"]}: '
             + '; '.join(f'{i["code"]}={i["status"]}' for i in check_a['items']))
        assert check_a['status'] != 'BLOQUEADO', check_a
        cand_a = {'id': 'candidate-a', 'title': 'Candidata A — Institucional (Marca Salao)',
                  'direction': 'Institucional serena: promessa de organizacao e calma para o salao.',
                  'status': 'planned_not_rendered', 'workId': wid_a}
        if not args.skip_render:
            record_a = render_and_preserve(studio, wid_a, os.path.join(LAB_DIR, 'candidate-a'),
                                           f'lab06a-r1-cand-a-{os.getpid()}', 'Lab 06A R1 candidata A institucional')
            cand_a.update(status='rendered', record=record_a, dir='candidate-a')
            studio.save_work_evaluation({'workId': wid_a, 'evaluation': {
                'preferred': False, 'scores': {}, 'notes': ''}})
        candidates.append(cand_a)

        # Candidata B — variante por DUPLICACAO da A, direcao problema/solucao
        wid_b = 'hf06a-cand-b-ms'
        work_dir_b = os.path.join(ROOT, '.workspace', 'studio', 'works', wid_b)
        if os.path.isdir(work_dir_b):
            shutil.rmtree(work_dir_b, ignore_errors=True)
        dup = studio.duplicate_work({'workId': wid_a, 'newId': wid_b, 'name': 'Lab 06A B — Problema/Solucao'})
        assert (dup.get('work') or {}).get('id') == wid_b
        studio.save_work_renderer({'workId': wid_b, 'renderer': 'hyperframes'})
        opened_b = studio.open_work(wid_b)
        vreq_b = customize_scenes(opened_b['videoRequest'], [
            'Horario perdido e cliente esperando resposta: o dia vira correria.',
            'Com tudo anotado em um so lugar, a agenda deixa de depender da memoria.',
            'O Marca Salao organiza servicos, horarios e atendimentos.',
            'Troque a correria por uma rotina leve. Comeca hoje.',
        ], 'Sem correria: problema vira solucao')
        studio.save_work({'workId': wid_b, 'videoRequest': vreq_b, 'captionsMode': 'clean'})
        check_b = studio.preflight_check(wid_b)
        note('preflight B', f'{check_b["status"]}: '
             + '; '.join(f'{i["code"]}={i["status"]}' for i in check_b['items']))
        assert check_b['status'] != 'BLOQUEADO', check_b
        cand_b = {'id': 'candidate-b', 'title': 'Candidata B — Problema/Solucao (variante da A)',
                  'direction': 'Dor concreta (atraso/confusao) -> solucao -> chamada leve. Variante duplicada da A.',
                  'status': 'planned_not_rendered', 'workId': wid_b}
        if not args.skip_render:
            record_b = render_and_preserve(studio, wid_b, os.path.join(LAB_DIR, 'candidate-b'),
                                           f'lab06a-r2-cand-b-{os.getpid()}', 'Lab 06A R2 candidata B problema/solucao')
            cand_b.update(status='rendered', record=record_b, dir='candidate-b')
            studio.save_work_evaluation({'workId': wid_b, 'evaluation': {
                'preferred': False, 'scores': {}, 'notes': ''}})
        candidates.append(cand_b)

        # Candidata C — somente plano (sem render)
        cand_c = {'id': 'candidate-c', 'title': 'Candidata C — Motion comercial (planejada)',
                  'direction': 'Ritmo de motion comercial: cortes por batida visual, tipografia cinetica e fecho com chamada.',
                  'status': 'planned_not_rendered', 'workId': None}
        candidates.append(cand_c)
        plan_c = {
            'candidate': 'C', 'status': 'PLANNED_NOT_RENDERED', 'rendersUsed': 0,
            'concept': 'Motion comercial sintetico: abertura tipografica, tres batidas visuais e endcard com chamada.',
            'scenes': [
                {'beat': 'abertura', 'intent': 'gancho tipografico em movimento'},
                {'beat': 'prova', 'intent': 'sequencia rapida de diferenciais'},
                {'beat': 'fecho', 'intent': 'chamada + marca'},
            ],
            'note': 'Nao renderizada por orcamento do laboratorio (R1/R2 apenas; R3/R4 preservados).',
        }
        json.dump(plan_c, open(os.path.join(LAB_DIR, 'candidate-c-plan.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)

        build_gallery(candidates)
        summary = {'rendersUsed': 0 if args.skip_render else 2, 'realAiCalls': 0,
                   'candidates': [{k: v for k, v in c.items() if k != 'record'} | (
                       {'record': c.get('record')} if c.get('record') else {}) for c in candidates],
                   'steps': report, 'generatedAt': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
        dest = os.path.join(LAB_DIR, 'lab-summary.json')
        json.dump(summary, open(dest, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        note('resumo', dest)
        return 0
    finally:
        try:
            studio.close()
        except Exception:
            pass


if __name__ == '__main__':
    raise SystemExit(main())

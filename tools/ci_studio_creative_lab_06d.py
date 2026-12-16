"""Laboratorio criativo HF-FIRST-06D: candidata E com transicoes sobrepostas.

Mesma narrativa/agenda HD da D, demonstrando a correcao da ponte: entradas
de texto comecam 0.25s antes da virada (saida do beat anterior sobreposta)
e a abertura nasce parcialmente visivel — sem quadro so com cabecalho nos
instantes 0s/viradas (diagnostico 06D por luminancia YAVG).

Orcamento 06D: ate 2 renders; este script consome 1 com --render.
Sem a flag, apenas planeja + preview (0 renders).
Evidencias em <RAIZ>/.workspace/creative-lab/hf06d/candidate-e/ (nao versionadas).

Uso:
  python tools/ci_studio_creative_lab_06d.py [--render]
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
        candidate = os.path.realpath(os.path.join(start, '..', '..', '..'))
        return candidate if os.path.isdir(os.path.join(candidate, '.workspace', 'worktrees')) else start


MAIN_ROOT = principal_root(ROOT)
LAB_OLD = os.path.join(MAIN_ROOT, '.workspace', 'creative-lab', 'hf06a')
LAB_NEW = os.path.join(MAIN_ROOT, '.workspace', 'creative-lab', 'hf06d')
LAB_D = os.path.join(MAIN_ROOT, '.workspace', 'creative-lab', 'hf06c')
LAB_C = os.path.join(MAIN_ROOT, '.workspace', 'creative-lab', 'hf06b')
CAND_DIR = os.path.join(LAB_NEW, 'candidate-e')
TMP_DIR = os.path.join(ROOT, '.workspace', 'tmp', 'hf06d')
for _d in (LAB_OLD, LAB_NEW, CAND_DIR, TMP_DIR):
    assert os.path.commonpath([os.path.realpath(_d), os.path.realpath(MAIN_ROOT)]) == os.path.realpath(MAIN_ROOT)
    os.makedirs(_d, exist_ok=True)

os.environ['STUDIO_AI_POLICY'] = 'stub-only'
os.environ['STUDIO_AI_BUDGET_CALLS'] = '0'
os.environ['STUDIO_AI_BUDGET_FILE'] = os.path.join(TMP_DIR, 'ai-budget.json')
os.environ['STUDIO_AI_LIMITS_FILE'] = os.path.join(TMP_DIR, 'ai-limits.json')
os.environ['STUDIO_CONNECTIONS_FILE'] = os.path.join(TMP_DIR, 'connections.json')
os.environ['STUDIO_LLM_CONFIG_FILE'] = os.path.join(TMP_DIR, 'llm-config.json')
_tool_candidates = [os.path.join(MAIN_ROOT, '.workspace', 'tools', 'ffmpeg')]
_node_root = os.path.join(MAIN_ROOT, '.workspace', 'tools', 'node')
if os.path.isdir(_node_root):
    for _entry in sorted(os.listdir(_node_root)):
        _tool_candidates.append(os.path.join(_node_root, _entry))
_gbash_dir = os.path.join(MAIN_ROOT, '.workspace', 'tools', 'gitbash', 'bin')
if os.path.isdir(_gbash_dir):
    _tool_candidates.append(_gbash_dir)
    _gbash = os.path.join(_gbash_dir, 'bash.exe')
    if os.path.isfile(_gbash):
        os.environ['BASH'] = _gbash
for _tools in _tool_candidates:
    if os.path.isdir(_tools) and _tools not in os.environ.get('PATH', ''):
        os.environ['PATH'] = _tools + os.pathsep + os.environ.get('PATH', '')

import render_local as _rl  # noqa: E402
import video_studio  # noqa: E402

report = []
WID_E = 'hf06d-cand-e-ms'

PLAN_SCENES = [
    {'id': 'gancho', 'durationMs': 4000, 'mediaId': 'agenda-problema', 'motionIntent': 'none',
     'narrativeFunction': 'hook', 'title': 'Marca Salão',
     'caption': 'Segunda-feira, 9h: tudo ao mesmo tempo',
     'narration': 'Segunda-feira, nove horas: três clientes esperando e um telefone que não para.'},
    {'id': 'contexto', 'durationMs': 5000, 'mediaId': 'agenda-problema', 'motionIntent': 'slow-zoom',
     'narrativeFunction': 'explanation', 'title': 'O problema',
     'caption': 'Horários espalhados viram correria',
     'narration': 'Quando os horários ficam espalhados, a manhã vira uma sequência de desencontros.'},
    {'id': 'solucao', 'durationMs': 6000, 'mediaId': 'agenda-solucao', 'motionIntent': 'slow-zoom',
     'narrativeFunction': 'demonstration', 'title': 'Demonstração',
     'caption': 'A agenda organizada, em um só lugar (tela ilustrativa)',
     'narration': 'Com tudo anotado em um só lugar, você enxerga o dia antes de ele começar. Tela ilustrativa, sem dados reais.'},
    {'id': 'beneficio', 'durationMs': 5000, 'mediaId': 'agenda-beneficio', 'motionIntent': 'none',
     'narrativeFunction': 'demonstration', 'title': 'Benefício',
     'caption': 'Agendamento online, agenda e profissionais reunidos',
     'narration': 'Agendamento online, agenda do salão e profissionais a poucos toques — sem caçar conversa antiga.'},
    {'id': 'fecho', 'durationMs': 4000, 'mediaId': 'agenda-solucao', 'motionIntent': 'none',
     'narrativeFunction': 'cta', 'title': 'Marca Salão',
     'caption': 'Conheça o Marca Salão — link na bio',
     'narration': 'Conheça o Marca Salão e organize a agenda do seu salão.'},
]

BRIEFING = {
    'objective': 'Mostrar a agenda organizada do salão em uma manhã realista de segunda-feira.',
    'audience': 'Donas e donos de salão que começam o dia no telefone, entre atendimento e horários.',
    'coreMessage': 'Tudo anotado em um só lugar, você enxerga o dia antes de ele começar.',
    'supportEvidence': 'Tela ilustrativa da agenda gerada pelo Studio (make_agenda_media), sem dados reais de clientes.',
    'hook': 'Segunda-feira, 9h: três clientes, dois horários, um telefone só.',
    'scriptSummary': 'Gancho → contexto (horários espalhados) → agenda ilustrativa → benefício → chamada.',
    'cta': 'Conheça o Marca Salão — link na bio',
}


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


def render_and_preserve(studio, work_id, candidate_dir, idem_key, label):
    # Retomada: evidencia ja preservada de tentativa concluida nao rerenderiza.
    preserved_mp4 = os.path.join(candidate_dir, 'evidence.mp4')
    preserved_manifest = os.path.join(candidate_dir, 'delivery-manifest.json')
    if os.path.isfile(preserved_mp4) and os.path.isfile(preserved_manifest):
        completed = [it for it in studio.queue.list_queue(work_id=work_id).get('items', [])
                     if it.get('status') == 'completed']
        assert completed, 'retomada sem item completed na fila'
        last = completed[-1]
        batch = {'batchId': last.get('batchId'), 'items': [last]}
        note('retomada', f'reuso da evidencia preservada {batch["batchId"]} sem novo render')
        return _finalize_preserved(studio, work_id, candidate_dir, batch)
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
        counts = current.get('counts') or {}
        if counts.get('completed') == counts.get('total') and counts.get('total'):
            status = 'completed'
            break
        if current.get('batchStatus') in ('failed', 'cancelled', 'interrupted', 'partial') or counts.get('failed'):
            raise AssertionError(f'render falhou para {work_id}: {current}')
        time.sleep(3)
    assert status == 'completed', (work_id, status)
    note('render', f'{work_id} completed pela Fila de Producao (HyperFrames)')

    return _finalize_preserved(studio, work_id, candidate_dir, batch)


def _finalize_preserved(studio, work_id, candidate_dir, batch):
    work_dir = os.path.join(ROOT, '.workspace', 'studio', 'works', work_id)
    manifests = []
    if os.path.isdir(work_dir):
        for dirpath, _dirs, files in os.walk(work_dir):
            if 'delivery-manifest.json' in files:
                manifests.append(os.path.join(dirpath, 'delivery-manifest.json'))
    preserved_manifest = os.path.join(candidate_dir, 'delivery-manifest.json')
    preserved_mp4 = os.path.join(candidate_dir, 'evidence.mp4')
    preserved_narration = os.path.join(candidate_dir, 'narration.txt')
    resume = not manifests and os.path.isfile(preserved_manifest) and os.path.isfile(preserved_mp4)
    if resume:
        manifest = preserved_manifest
        mp4_src = preserved_mp4
        narration_src = preserved_narration if os.path.isfile(preserved_narration) else None
    else:
        assert manifests, 'manifesto de entrega nao encontrado'
        manifest = sorted(manifests, key=os.path.getmtime)[-1]
        man = json.load(open(manifest, encoding='utf-8'))
        artifacts = man.get('artifacts') or {}
        narration_entry = artifacts.get('narration') or {}
        video_entry = artifacts.get('video') or {}
        mp4_src = os.path.join(ROOT, video_entry['path'].replace('\\', '/'))
        narration_src = os.path.join(ROOT, narration_entry['path'].replace('\\', '/')) if narration_entry.get('path') else None
        assert os.path.isfile(mp4_src), mp4_src
    man = json.load(open(manifest, encoding='utf-8'))
    artifacts = man.get('artifacts') or {}

    os.makedirs(candidate_dir, exist_ok=True)
    if resume:
        checked = 0
        for entry, copy_path in (((artifacts.get('video') or {}), preserved_mp4),
                                 ((artifacts.get('narration') or {}), preserved_narration)):
            if entry.get('sha256') and os.path.isfile(copy_path):
                digest = hashlib.sha256(open(copy_path, 'rb').read()).hexdigest()
                assert digest.lower() == str(entry['sha256']).lower(), 'hash preservado diverge do manifesto'
                checked += 1
        assert checked >= 1, 'nenhum hash preservado conferido'
    else:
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
    stamps = [('inicio', 0.5), ('meio', max(0.6, duration / 2.0)), ('fim', max(0.7, duration - 0.5))]
    acc = 0.0
    for idx, sc in enumerate(PLAN_SCENES, start=1):
        stamps.append((f'cena{idx}', acc + (sc['durationMs'] / 1000.0) / 2.0))
        acc += sc['durationMs'] / 1000.0
    stamps = [(label_frame, min(ts, max(0.6, duration - 0.6))) for label_frame, ts in stamps]
    for label_frame, ts in stamps:
        png = os.path.join(candidate_dir, f'frame-{label_frame}.png')
        run = subprocess.run([ffmpeg, '-y', '-v', 'error', '-ss', f'{ts:.2f}', '-i', mp4_src,
                              '-frames:v', '1', png], capture_output=True, timeout=180)
        assert run.returncode == 0 and os.path.isfile(png), label_frame
        if label_frame in ('inicio', 'meio', 'fim'):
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
        'attemptId': (batch['items'][0] or {}).get('lastAttemptId'),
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


def build_gallery(candidate_e_record):
    def card(title, direction, work_id, media_rel, sheet_rel, narration_rel, probe_text):
        return (f'<section><h2>{title}</h2><p>{direction}</p>'
                f'<p>Trabalho: {work_id} · {probe_text}</p>'
                f'<video controls muted playsinline src="{media_rel}" style="max-width:240px"></video>'
                f'<p><img src="{sheet_rel}" alt="Contact sheet {title}" style="max-width:520px"></p>'
                f'<p><a href="{narration_rel}">Narração (TXT)</a></p></section>')

    def old_card(cand_dir, title, direction):
        rec_path = os.path.join(LAB_OLD, cand_dir, 'render-record.json')
        if not os.path.isfile(rec_path):
            return ''
        rec = json.load(open(rec_path, encoding='utf-8'))
        probe = rec.get('ffprobe') or {}
        return card(title, direction, rec.get('workId'),
                    f'{cand_dir}/evidence.mp4', f'{cand_dir}/contact-sheet.png', f'{cand_dir}/narration.txt',
                    f"{probe.get('duration')}s · {probe.get('width')}x{probe.get('height')}")

    sections = [
        old_card('candidate-a', 'Candidata A — Institucional (06A)', 'Institucional serena; template de demonstração com mídia sintética listrada.'),
        old_card('candidate-b', 'Candidata B — Problema/Solução (06A)', 'Variante por duplicação da A: só caption inicial e narrações diferiam.'),
    ]
    rec_c_path = os.path.join(LAB_C, 'candidate-c', 'render-record.json')
    if os.path.isfile(rec_c_path):
        rec_c = json.load(open(rec_c_path, encoding='utf-8'))
        probe_c = rec_c.get('ffprobe') or {}
        sections.append(card('Candidata C — Agenda em um só lugar (06B)',
                             'Problema/solução em 5 cenas/24s com a agenda 540x960 do template (titulo cortado/pixelado na avaliacao).',
                             rec_c.get('workId'), '../hf06b/candidate-c/evidence.mp4', '../hf06b/candidate-c/contact-sheet.png',
                             '../hf06b/candidate-c/narration.txt',
                             f"{probe_c.get('duration')}s · {probe_c.get('width')}x{probe_c.get('height')}"))
    rec_d_path = os.path.join(LAB_D, 'candidate-d', 'render-record.json')
    if os.path.isfile(rec_d_path):
        rec_d = json.load(open(rec_d_path, encoding='utf-8'))
        probe_d = rec_d.get('ffprobe') or {}
        sections.append(card('Candidata D — Agenda HD em três estados (06C)',
                             'Agenda HD por estado; transições com vale de cabeçalho-só aos 0s/20s (diagnóstico 06D).',
                             rec_d.get('workId'), '../hf06d/candidate-e/evidence.mp4', '../hf06d/candidate-e/contact-sheet.png',
                             '../hf06d/candidate-e/narration.txt',
                             f"{probe_d.get('duration')}s · {probe_d.get('width')}x{probe_d.get('height')}"))
    if candidate_e_record:
        probe = candidate_e_record.get('ffprobe') or {}
        sections.append(card('Candidata E — Transições sobrepostas (06D)',
                             'Mesma narrativa/agenda HD da D, com entradas sobrepostas às saídas (sem quadro só-cabeçalho nas viradas).',
                             WID_E, '../hf06d/candidate-e/evidence.mp4', '../hf06d/candidate-e/contact-sheet.png',
                             '../hf06d/candidate-e/narration.txt',
                             f"{probe.get('duration')}s · {probe.get('width')}x{probe.get('height')}"))
    else:
        sections.append('<section><h2>Candidata E — Transições sobrepostas (06D)</h2><p>Planejada; render ainda não executado.</p></section>')
    html = ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
            '<title>Laboratório Criativo — candidatas A/B/C/D/E</title></head><body>'
            '<h1>Laboratório Criativo — Marca Salão (local, sem publicação)</h1>'
            '<p>A/B: experimentos 06A. C: 06B (agenda 540x960). D: 06C (agendas HD). E: 06D (transições sobrepostas). '
            'Nenhuma candidata é campanha aprovada.</p>'
            + '\n'.join(s for s in sections if s) + '</body></html>')
    with open(os.path.join(LAB_OLD, 'index.html'), 'w', encoding='utf-8') as fh:
        fh.write(html)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--render', action='store_true', help='consome 1 render do orcamento conjunto')
    args = parser.parse_args()
    studio = video_studio.Studio(ROOT, 0, auto_start_queue=True)
    record_e = None
    try:
        work_dir = os.path.join(ROOT, '.workspace', 'studio', 'works', WID_E)
        if os.path.isdir(work_dir):
            shutil.rmtree(work_dir, ignore_errors=True)
        studio.create_work({'id': WID_E, 'name': 'Lab 06D E — Transições sobrepostas',
                            'project': 'platform/examples/projects/marca-salao-social.project.json',
                            'template': 'marca-salao', 'productionMode': 'guided'})
        studio.save_planning({'workId': WID_E, 'briefing': BRIEFING})
        studio.save_work_renderer({'workId': WID_E, 'renderer': 'hyperframes'})
        opened = studio.open_work(WID_E)
        vreq = json.loads(json.dumps(opened['videoRequest']))
        base_scene = dict((vreq.get('scenes') or [{}])[0])
        import make_agenda_hd
        media_rel_dir = opened['work']['paths']['mediaDir']
        hd_entries = []
        for variant in ('problema', 'solucao', 'beneficio'):
            rel = f"{media_rel_dir}/agenda-{variant}-hd.png"
            make_agenda_hd.write_agenda_hd_png(studio.confine_workspace(rel), variant)
            hd_entries.append({'id': f'agenda-{variant}', 'path': rel, 'type': 'image',
                               'origin': 'synthetic-illustrative', 'license': 'owned-synthetic'})
        scenes = []
        for spec in PLAN_SCENES:
            scene = dict(base_scene)
            scene.update(spec)
            scenes.append(scene)
        vreq['scenes'] = scenes
        vreq['media'] = hd_entries
        vreq['profiles'] = ['instagram-reels-video']
        vreq['title'] = 'Marca Salão — agenda organizada em HD (candidata E experimental)'
        studio.save_work({'workId': WID_E, 'videoRequest': vreq, 'captionsMode': 'clean'})
        check = studio.preflight_check(WID_E)
        note('preflight E', f'{check["status"]}: ' + '; '.join(f'{i["code"]}={i["status"]}' for i in check['items']))
        assert check['status'] != 'BLOQUEADO', check
        # Preview sem render: confere acentos na composição gerada.
        preview = studio.hyperframes_preview({'workId': WID_E})
        assert preview['returncode'] == 0, preview
        workdir = (preview.get('verdict') or {}).get('workdir') or ''
        found_accents = False
        found_lockup = False
        for dirpath, _dirs, files in os.walk(workdir):
            for fname in files:
                if fname.lower().endswith(('.html', '.json', '.txt', '.js')):
                    try:
                        txt = open(os.path.join(dirpath, fname), encoding='utf-8', errors='replace').read()
                    except OSError:
                        continue
                    if 'Salão' in txt and 'Demonstração' in txt:
                        found_accents = True
                    if 'MARCA SALÃO' in txt:
                        found_lockup = True
        assert found_accents, 'acentos não encontrados na composição da preview'
        assert found_lockup, 'lockup MARCA SALÃO não encontrado na composição da preview'
        note('preview E', 'composição gerada com acentos e lockup MARCA SALÃO — sem render')
        plan_doc = {
            'candidate': 'E', 'status': 'RENDERED' if args.render else 'PLANNED_NOT_RENDERED',
            'rendersBudgetUsedByThisScript': 1 if args.render else 0,
            'briefing': BRIEFING, 'scenes': PLAN_SCENES, 'totalDurationMs': sum(s['durationMs'] for s in PLAN_SCENES),
            'differencesVsD': [
                'transicoes sobrepostas na ponte (entrada 0.25s antes da virada + saida do beat anterior)',
                'abertura nasce parcialmente visivel (sem quadro so-cabecalho no t=0 nem aos 20s)',
                'mesmas agendas HD (make_agenda_hd) e lockup MARCA SALÃO da candidata D',
            ],
            'note': 'Síntese experimental local; não é campanha aprovada nem autorização de publicação.',
        }
        json.dump(plan_doc, open(os.path.join(LAB_NEW, 'candidate-e-plan.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        if args.render:
            record_e = render_and_preserve(studio, WID_E, CAND_DIR,
                                           f'lab06d-r1-cand-e-{os.getpid()}', 'Lab 06D R1 candidata E transicoes')
            studio.save_work_evaluation({'workId': WID_E, 'evaluation': {
                'preferred': False, 'scores': {}, 'notes': ''}})
        build_gallery(record_e)
        summary = {
            'rendersUsedByThisScript': 1 if args.render else 0,
            'realAiCalls': 0,
            'candidateE': {'workId': WID_E, 'status': 'rendered' if record_e else 'planned_not_rendered',
                           'record': record_e},
            'steps': report,
            'generatedAt': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        }
        dest = os.path.join(LAB_NEW, 'lab-summary.json')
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

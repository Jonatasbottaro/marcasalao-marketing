"""Baseline quantitativa de estabilidade/desempenho (HF-FIRST-05G, Checkpoint J).

Mede em processo (sem rede, sem IA, sem render) latencias de abertura de
trabalho, salvamento, troca de modo (parcial) e overview de planejamento
para trabalhos de 1/5/10 cenas, com ciclos repetidos de alternancia,
salvamentos e reaberturas (P10 = reinicializacao da instancia Studio).
Saida: JSON em .workspace/logs/hf05g/perf-baseline.json (raiz principal)
com mediana/p95/min/max por operacao. Nenhuma comparacao antes/depois e
feita aqui — esta e a linha de base mensuravel para futuras regressoes.

Uso: python tools/ci_studio_perf_baseline.py
"""

import json
import os
import shutil
import statistics
import sys
import tempfile
import time

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
MAIN_ROOT = os.path.realpath(os.path.join(ROOT, '..', '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

os.environ.setdefault('STUDIO_AI_POLICY', 'stub-only')
os.environ.setdefault('STUDIO_AI_BUDGET_CALLS', '0')

import studio_planning  # noqa: E402
import studio_queue  # noqa: E402
import video_studio  # noqa: E402


def stats(samples):
    if not samples:
        return {}
    xs = sorted(samples)
    p95 = xs[min(len(xs) - 1, int(0.95 * len(xs)))]
    return {'n': len(xs), 'medianMs': round(statistics.median(xs), 2),
            'p95Ms': round(p95, 2), 'minMs': round(xs[0], 2), 'maxMs': round(xs[-1], 2)}


def timed(fn, samples, reps):
    for _ in range(reps):
        t0 = time.perf_counter()
        fn()
        samples.append((time.perf_counter() - t0) * 1000.0)


def main():
    work_ids = []
    studios = []
    out = {'scenarios': {}}
    try:
        for n_scenes in (1, 5, 10):
            studio = video_studio.Studio(ROOT, 0, auto_start_queue=False)
            studios.append(studio)
            studio.queue = studio_queue.StudioQueue(
                studio, auto_start=False,
                db_path=os.path.join(ROOT, '.workspace', 'tmp', f'perf-{n_scenes}.sqlite'))
            wid = f'hf05g-perf-{n_scenes}'
            work_ids.append(wid)
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
            proj = f'hf05g-perf-proj-{n_scenes}'
            studio.create_project({
                'schemaVersion': 1, 'id': proj, 'name': f'Perf {n_scenes}',
                'locale': 'pt-BR', 'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao',
                'assetRoot': f'.workspace/studio/works/{wid}/media',
                'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                    'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
                'outputProfiles': ['instagram-reels-video']})
            created = studio.create_work({
                'id': wid, 'name': f'Perf {n_scenes} cenas',
                'project': f'.workspace/studio/projects/{proj}.project.json',
                'template': 'blank', 'productionMode': 'advanced'})
            vreq = dict(created['videoRequest'])
            vreq['scenes'] = [
                {'id': f'cena-{i + 1}', 'durationMs': 4000, 'mediaId': '', 'caption': f'Cena {i + 1}',
                 'narration': f'Naracao {i + 1}.', 'narrativeFunction': 'demonstration',
                 'motionIntent': 'none'}
                for i in range(n_scenes)]
            studio.save_work({'workId': wid, 'videoRequest': vreq})
            base_updated = studio.open_work(wid)['work']['updatedAt']

            s_open, s_save, s_switch, s_overview = [], [], [], []
            timed(lambda: studio.open_work(wid), s_open, 20)

            state = {'mode': 'advanced', 'base': base_updated}

            def do_save():
                opened = studio.open_work(wid)
                studio.save_work({'workId': wid, 'videoRequest': vreq,
                                  'baseUpdatedAt': opened['work']['updatedAt']})
            timed(do_save, s_save, 20)

            def do_switch():
                target = 'guided' if state['mode'] == 'advanced' else 'advanced'
                opened = studio.open_work(wid)
                saved = studio.save_work({'workId': wid, 'productionMode': target,
                                          'baseUpdatedAt': opened['work']['updatedAt']})
                state['mode'] = saved['work']['productionMode']

            timed(do_switch, s_switch, 50)
            timed(lambda: studio_planning.build_planning_overview(studio, wid), s_overview, 20)
            out['scenarios'][f'P-{n_scenes}-cenas'] = {
                'open': stats(s_open), 'save': stats(s_save),
                'modeSwitch': stats(s_switch), 'planningOverview': stats(s_overview)}
            print(f"{n_scenes} cena(s): open med={stats(s_open)['medianMs']}ms "
                  f"save med={stats(s_save)['medianMs']}ms switch med={stats(s_switch)['medianMs']}ms "
                  f"overview med={stats(s_overview)['medianMs']}ms", flush=True)
            studio.close()
            studios.remove(studio)
        dest_dir = os.path.join(MAIN_ROOT, '.workspace', 'logs', 'hf05g')
        os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, 'perf-baseline.json')
        with open(dest, 'w', encoding='utf-8') as fh:
            json.dump(out, fh, ensure_ascii=False, indent=1)
        print('perf-baseline:', dest)
        return 0
    finally:
        for st in studios:
            try:
                st.close()
            except Exception:
                pass
        for wid in work_ids:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
            proj = os.path.join(ROOT, '.workspace', 'studio', 'projects', f'hf05g-perf-proj-{wid.rsplit("-", 1)[-1]}.project.json')
            if os.path.isfile(proj):
                os.remove(proj)


if __name__ == '__main__':
    raise SystemExit(main())

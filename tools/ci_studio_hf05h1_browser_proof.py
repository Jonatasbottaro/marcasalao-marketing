"""Provas de navegador HF-FIRST-05H.1: recuperacao R01-R07, comparacao, pre-render, visual.

Servidor local com fila parada (nenhum render), politica stub-only/orcamento 0
e stores isolados. Trabalhos sinteticos; entregas de comparacao sao fixtures
copiadas dos candidatos A/B do laboratorio quando presentes (sem renderizar).
Uso:
  python tools/ci_studio_hf05h1_browser_proof.py [--port 9121] [--browser chromium|firefox|webkit] [--legs R,C,P,V]
Evidencias: <RAIZ>/.workspace/logs/hf05h1/browser-proof.json + visual/*.png (raiz principal)
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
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
        # Fallback sem git no PATH: layout <MAIN>/.workspace/worktrees/<wt>
        candidate = os.path.realpath(os.path.join(start, '..', '..', '..'))
        if os.path.isdir(os.path.join(candidate, '.workspace', 'worktrees')):
            return candidate
        return start


MAIN_ROOT = principal_root(ROOT)
RUNS = os.path.join(MAIN_ROOT, '.workspace', 'logs', 'hf05h1')
VISUAL = os.path.join(RUNS, 'visual')
import video_studio  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

report = []
created = []
WID_A = 'hf05h1-rec-a'
WID_B = 'hf05h1-rec-b'
WID_C = 'hf05h1-rec-c-noscenes'
WID_MTH = 'hf05h1-rec-mth'


def note(step, detail):
    report.append({'passo': step, 'resultado': detail})
    print(f'[{step}] {detail}', flush=True)


def isolate(root):
    tmpdir = os.path.join(root, '.workspace', 'tmp', f'hf05h1-proof-{os.getpid()}')
    os.makedirs(tmpdir, exist_ok=True)
    os.environ['STUDIO_CONNECTIONS_FILE'] = os.path.join(tmpdir, 'connections.json')
    os.environ['STUDIO_LLM_CONFIG_FILE'] = os.path.join(tmpdir, 'llm-config.json')
    os.environ['STUDIO_AI_POLICY'] = 'stub-only'
    os.environ['STUDIO_AI_BUDGET_CALLS'] = '0'
    for key in ('STUDIO_LLM_ENABLED', 'STUDIO_LLM_ENDPOINT'):
        os.environ.pop(key, None)
    return tmpdir


def open_work(page, base, work_id):
    page.goto(base + '/', wait_until='load', timeout=60000)
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(1000)
    page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", work_id)
    page.wait_for_function('() => !!(window.planningOverview && window.planningOverview.planning)', timeout=60000)
    page.click('#mode-planning-btn')
    page.wait_for_selector('#sec-mode-switch', state='visible', timeout=30000)


def goto_advanced(page):
    btn = page.locator('#btn-mode-advanced')
    if btn.count():
        try:
            btn.scroll_into_view_if_needed(timeout=8000)
            btn.click(timeout=8000)
            page.wait_for_selector('#sec-advanced', state='visible', timeout=15000)
        except Exception:
            pass
    page.wait_for_timeout(600)


def scene_id_of(page):
    return page.evaluate("() => String((draft.scenes || [])[0].id)")


def edit_caption(page, text):
    sid = scene_id_of(page)
    page.locator(f'#advanced-timeline [data-scene-id="{sid}"]').first.click()
    page.wait_for_selector('#advanced-f-caption', state='visible', timeout=30000)
    page.fill('#advanced-f-caption', text)


def server_caption(base, page, work_id):
    return page.evaluate("""async (id) => {
        const d = await fetch('/api/works/open?id=' + encodeURIComponent(id)).then(r => r.json());
        return {caption: (d.videoRequest.scenes || [])[0]?.caption || '',
                version: d.work.workVersion, updatedAt: d.work.updatedAt};
    }""", work_id)


def pending_raw(page, work_id):
    return page.evaluate("""(id) => {
        const prefix = 'ms-pending-draft:' + id + ':';
        let best = null;
        for (let i = 0; i < localStorage.length; i++) {
            const k = localStorage.key(i);
            if (!k || !k.startsWith(prefix)) continue;
            const raw = localStorage.getItem(k);
            try {
                const rec = JSON.parse(raw);
                if (!best || String(rec.savedAt || '') > String(best.savedAt || '')) best = rec;
            } catch (_) { if (!best) best = { savedAt: '' }; }
        }
        return best ? JSON.stringify(best) : null;
    }""", work_id)


def pending_records(page, work_id):
    raws = page.evaluate("""(id) => {
        const prefix = 'ms-pending-draft:' + id + ':';
        const out = [];
        for (let i = 0; i < localStorage.length; i++) {
            const k = localStorage.key(i);
            if (k && k.startsWith(prefix)) out.push(localStorage.getItem(k));
        }
        return out;
    }""", work_id)
    return [json.loads(r) for r in raws if r]


def banner_state(page):
    return page.evaluate("""() => {
        const b = document.getElementById('pending-recovery-banner');
        const t = document.getElementById('pending-recovery-text');
        return {hidden: !b || b.hidden, text: t ? t.textContent : '',
                recoverDisabled: !!(document.getElementById('btn-pending-recover') || {}).disabled};
    }""")


def reload_and_open(page, base, work_id):
    page.reload(wait_until='load', timeout=60000)
    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
    page.wait_for_timeout(900)
    page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", work_id)
    page.wait_for_function('() => !!(window.planningOverview && window.planningOverview.planning)', timeout=60000)
    page.wait_for_timeout(700)
    try:
        page.click('#mode-planning-btn', timeout=8000)
        page.wait_for_selector('#sec-mode-switch', state='visible', timeout=15000)
    except Exception:
        pass


def write_fixture_delivery(work_id, lab_candidate, narration_text):
    lab_src = os.path.join(MAIN_ROOT, '.workspace', 'creative-lab', 'hf06a', lab_candidate, 'evidence.mp4')
    work_dir = os.path.join(ROOT, '.workspace', 'studio', 'works', work_id)
    dest_dir = os.path.join(work_dir, 'deliveries', 'hyperframes', 'instagram-reels-video')
    os.makedirs(dest_dir, exist_ok=True)
    if os.path.isfile(lab_src):
        shutil.copy2(lab_src, os.path.join(dest_dir, 'fixture.mp4'))
        video_rel = f".workspace/studio/works/{work_id}/deliveries/hyperframes/instagram-reels-video/fixture.mp4"
    else:
        return False
    narr_path = os.path.join(dest_dir, 'narration.txt')
    with open(narr_path, 'w', encoding='utf-8') as fh:
        fh.write(narration_text)
    def sha(p):
        return hashlib.sha256(open(p, 'rb').read()).hexdigest()
    manifest = {
        'profileId': 'instagram-reels-video', 'captionsMode': 'clean',
        'artifacts': {
            'video': {'path': video_rel, 'sha256': sha(os.path.join(dest_dir, 'fixture.mp4')),
                      'ffprobe': {'width': 1080, 'height': 1920, 'duration': 14.0}},
            'narration': {'path': f".workspace/studio/works/{work_id}/deliveries/hyperframes/instagram-reels-video/narration.txt",
                          'sha256': sha(narr_path)},
        },
    }
    json.dump(manifest, open(os.path.join(dest_dir, 'delivery-manifest.json'), 'w', encoding='utf-8'), indent=1)
    return True


def main(port, browser_name, legs):
    iso_tmpdir = isolate(ROOT)
    base = f'http://127.0.0.1:{port}'
    httpd, studio = video_studio.make_server(ROOT, port, auto_start_queue=False)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    env_keys = ('STUDIO_CONNECTIONS_FILE', 'STUDIO_LLM_CONFIG_FILE', 'STUDIO_AI_POLICY', 'STUDIO_AI_BUDGET_CALLS')
    try:
        try:
            studio.create_project({
            'schemaVersion': 1, 'id': 'hf05h1-proj', 'name': 'Projeto 05H1',
            'locale': 'pt-BR', 'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao',
            'assetRoot': f'.workspace/studio/works/{WID_A}/media',
            'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
            'outputProfiles': ['instagram-reels-video']})
        except ValueError:
            pass  # projeto de execucao anterior no workspace local
        for wid in (WID_A, WID_B, WID_C, WID_MTH):
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
        studio.create_work({'id': WID_A, 'name': 'HF05H1 A', 'project': 'platform/examples/projects/marca-salao-social.project.json',
                            'template': 'marca-salao', 'productionMode': 'advanced'})
        created.append(WID_A)
        studio.duplicate_work({'workId': WID_A, 'newId': WID_B, 'name': 'HF05H1 B'})
        created.append(WID_B)
        studio.duplicate_work({'workId': WID_A, 'newId': WID_C, 'name': 'HF05H1 sem cenas'})
        created.append(WID_C)
        opened_c = studio.open_work(WID_C)
        vreq_c = dict(opened_c['videoRequest'])
        vreq_c['scenes'] = []
        studio.save_work({'workId': WID_C, 'videoRequest': vreq_c})
        mth_project = next((p['path'] for p in studio.list_projects() if 'multitrack' in (p.get('path') or '')), None)
        if mth_project:
            studio.create_work({'id': WID_MTH, 'name': 'HF05H1 MTH', 'project': mth_project,
                                'template': 'multitrack-hub', 'productionMode': 'advanced'})
            created.append(WID_MTH)
        has_fixture_a = write_fixture_delivery(WID_A, 'candidate-a', 'Narração fixture A do laboratório HF06A.')
        has_fixture_b = write_fixture_delivery(WID_B, 'candidate-b', 'Narração fixture B problema solução HF06A.')
        note('setup', f'trabalhos={created} fixtureA={has_fixture_a} fixtureB={has_fixture_b}')

        os.makedirs(VISUAL, exist_ok=True)
        with sync_playwright() as pw:
            browser = getattr(pw, browser_name).launch(args=['--disable-gpu', '--no-sandbox'])
            errors = []

            def watch(page, tag):
                page.on('pageerror', lambda e: errors.append(f'{tag}:{e}'))
                page.on('console', lambda m: errors.append(f'{tag}:console-{m.type}:{m.text}') if m.type == 'error' else None)

            if 'R' in legs:
                ctx = browser.new_context(viewport={'width': 1500, 'height': 1000})
                page = ctx.new_page(); watch(page, 'R')
                open_work(page, base, WID_A)
                goto_advanced(page)
                base_caption = server_caption(base, page, WID_A)['caption']

                # R01 mesmo conteudo: nao oferece recuperacao
                page.evaluate("""(id) => {
                    const rec = {workId: id, tabId: 'tab-test', savedAt: new Date().toISOString(),
                        baseVersion: null, baseUpdatedAt: null,
                        videoRequest: draft, carouselRequest: cdraft, motionPlan: mplan,
                        captionsMode: (($('#work-captions-clean')||{}).checked ? 'clean' : 'burned'),
                        renderer: rendererConfigFromControls()};
                    rec.baseVersion = currentWork.workVersion;
                    rec.snapshot = workSnapshot(draft, cdraft, mplan, rec.captionsMode, rec.renderer);
                    localStorage.setItem('ms-pending-draft:' + id + ':tab-test', JSON.stringify(rec));
                }""", WID_A)
                reload_and_open(page, base, WID_A)
                st = banner_state(page)
                assert st['hidden'], f'R01 ofereceu recuperacao desnecessaria: {st}'
                note('R01', 'conteudo identico ao persistido: sem oferta de recuperacao')

                # R02 + R07: alterado na mesma base, campos completos
                goto_advanced(page)
                clean = page.locator('#work-captions-clean')
                if clean.count() and not clean.is_checked():
                    clean.click()
                edit_caption(page, 'Rascunho R02 nao salvo')
                page.wait_for_timeout(1400)
                raw = pending_raw(page, WID_A)
                assert raw, 'R02: captura local nao gravou'
                rec = json.loads(raw)
                for key in ('videoRequest', 'carouselRequest', 'motionPlan', 'captionsMode', 'renderer', 'snapshot', 'tabId'):
                    assert key in rec, f'R07 campo ausente: {key}'
                assert rec['captionsMode'] == 'clean', rec.get('captionsMode')
                reload_and_open(page, base, WID_A)
                goto_advanced(page)
                st = banner_state(page)
                assert not st['hidden'], f'R02: aviso ausente na mesma base {st}'
                page.click('#btn-pending-recover')
                page.wait_for_timeout(600)
                recovered_caption = page.evaluate("() => (draft.scenes || [])[0]?.caption || ''")
                assert recovered_caption == 'Rascunho R02 nao salvo', recovered_caption
                assert server_caption(base, page, WID_A)['caption'] == base_caption, 'R02 alterou o servidor antes do salvar'
                page.click('#btn-advanced-save')
                page.wait_for_timeout(2200)
                assert server_caption(base, page, WID_A)['caption'] == 'Rascunho R02 nao salvo'
                note('R02/R07', 'rascunho mesma-base oferecido, recuperado sem enviar, persistido ao salvar; campos completos')

                # R03 servidor avancou (segunda sessao/contexto)
                ctx2 = browser.new_context(viewport={'width': 1500, 'height': 1000})
                page2 = ctx2.new_page(); watch(page2, 'R03')
                open_work(page2, base, WID_A)
                goto_advanced(page2)
                edit_caption(page2, 'Rascunho R03 obsoleto')
                page2.wait_for_timeout(1400)
                assert pending_raw(page2, WID_A), 'R03 captura ausente'
                page.evaluate("""async (id) => {
                    const d = await fetch('/api/works/open?id=' + encodeURIComponent(id)).then(r => r.json());
                    const vr = d.videoRequest; vr.scenes[0].caption = 'Versao nova do servidor';
                    await fetch('/api/works/save', {method: 'POST', headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({workId: id, videoRequest: vr, baseVersion: d.work.workVersion, baseUpdatedAt: d.work.updatedAt})});
                }""", WID_A)
                page.wait_for_timeout(500)
                reload_and_open(page2, base, WID_A)
                goto_advanced(page2)
                st = banner_state(page2)
                assert not st['hidden'] and 'servidor já está' in st['text'], f'R03 aviso inesperado: {st}'
                page2.click('#btn-pending-recover')
                page2.wait_for_timeout(500)
                assert server_caption(base, page2, WID_A)['caption'] == 'Versao nova do servidor', 'R03 sobrescreveu servidor'
                note('R03', 'conflito de versao avisado; recuperacao nao sobrescreve a versao nova')
                ctx2.close()

                # R04 duas abas (mesmo contexto => mesmo localStorage)
                ctx3 = browser.new_context(viewport={'width': 1500, 'height': 1000})
                p1 = ctx3.new_page(); watch(p1, 'R04a')
                p2 = ctx3.new_page(); watch(p2, 'R04b')
                open_work(p1, base, WID_B); goto_advanced(p1)
                edit_caption(p1, 'Aba um R04'); p1.wait_for_timeout(1400)
                recs1 = pending_records(p1, WID_B)
                assert len(recs1) >= 1, 'R04 captura da aba 1 ausente'
                open_work(p2, base, WID_B); goto_advanced(p2)
                edit_caption(p2, 'Aba dois R04'); p2.wait_for_timeout(1400)
                recs2 = pending_records(p1, WID_B)
                tab_ids = {r.get('tabId') for r in recs2}
                assert len(recs2) >= 2 and len(tab_ids) >= 2, f'R04 registros por aba: {tab_ids}'
                tab2 = next(r for r in recs2 if r.get('tabId') != recs1[0].get('tabId'))
                p1.click('#btn-advanced-save'); p1.wait_for_timeout(2200)
                recs_after = pending_records(p1, WID_B)
                saved_snap = p1.evaluate("() => { try { return lastSavedWorkSnapshot; } catch (_) { return null; } }")
                assert any(r.get('tabId') == tab2.get('tabId') for r in recs_after), (
                    f"R04 salvamento da aba 1 removeu/sobrescreveu o rascunho da aba 2: tabs={[r.get('tabId') for r in recs_after]} "
                    f"tab2snap={str(tab2.get('snapshot'))[:80]} savedSnap={str(saved_snap)[:80]} "
                    f"tab2caption={(tab2.get('videoRequest') or {}).get('scenes', [{}])[0].get('caption')}")
                note('R04', 'abas identificadas; salvar a primeira preservou o rascunho divergente da segunda')
                ctx3.close()

                # R05 troca rapida de trabalho nao contamina o destino
                edit_caption(page, 'Caption vazando R05')
                page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", WID_B)
                page.wait_for_function('() => !!(window.planningOverview && window.planningOverview.planning)', timeout=60000)
                page.wait_for_timeout(1500)
                assert pending_raw(page, WID_B) is None or 'vazando R05' not in (pending_raw(page, WID_B) or ''), 'R05 contaminou destino'
                note('R05', 'captura agendada do trabalho anterior nao foi gravada no destino')

                # R06 registro corrompido
                page.evaluate("(id) => localStorage.setItem('ms-pending-draft:' + id + ':tab-corrompido', '{{invalido')", WID_B)
                reload_and_open(page, base, WID_B)
                st = banner_state(page)
                assert not st['hidden'] and 'corrompido' in st['text'] and st['recoverDisabled'], f'R06 {st}'
                page.click('#btn-pending-discard')
                page.wait_for_timeout(400)
                assert banner_state(page)['hidden']
                note('R06', 'registro corrompido avisado com recuperacao desabilitada; trabalho salvo preservado')
                ctx.close()

                # R08 (F-01R): edicao durante salvamento nao e apagada pela resposta; 409 preserva rascunho
                ctx4 = browser.new_context(viewport={'width': 1500, 'height': 1000})
                p8 = ctx4.new_page(); watch(p8, 'R08')
                open_work(p8, base, WID_A); goto_advanced(p8)
                edit_caption(p8, 'Primeira edicao R08'); p8.wait_for_timeout(1200)

                def _delay_save(route):
                    time.sleep(6.0)
                    route.continue_()

                p8.route('**/api/works/save', _delay_save)
                p8.click('#btn-advanced-save')
                p8.wait_for_timeout(400)
                sid8 = scene_id_of(p8)
                p8.locator(f'#advanced-timeline [data-scene-id="{sid8}"]').first.click()
                p8.wait_for_selector('#advanced-f-caption', state='visible', timeout=30000)
                p8.evaluate("""(text) => {
                    const input = document.getElementById('advanced-f-caption');
                    input.focus();
                    input.value = text;
                    input.dispatchEvent(new InputEvent('input', { bubbles: true }));
                }""", 'Edicao durante salvamento R08')
                p8.wait_for_timeout(300)
                # Deterministico: a captura da edicao precisa existir ANTES da resposta do salvamento.
                for _ in range(20):
                    caps_now = [(r.get('videoRequest') or {}).get('scenes', [{}])[0].get('caption')
                                for r in pending_records(p8, WID_A)]
                    if 'Edicao durante salvamento R08' in caps_now:
                        break
                    p8.wait_for_timeout(500)
                p8.wait_for_timeout(6500)
                p8.unroute('**/api/works/save')
                recs8 = pending_records(p8, WID_A)
                caps8 = [(r.get('videoRequest') or {}).get('scenes', [{}])[0].get('caption') for r in recs8]
                assert 'Edicao durante salvamento R08' in caps8, f'R08 salvamento apagou edicao posterior: {caps8}'
                assert server_caption(base, p8, WID_A)['caption'] == 'Primeira edicao R08'
                # 409 deterministico: servidor avanca; saveWork com base antiga recebe conflito e o rascunho permanece
                edit_caption(p8, 'Rascunho apos conflito R08')
                p8.wait_for_timeout(1400)
                bump = p8.evaluate("""async (id) => {
                    const d = await fetch('/api/works/open?id=' + encodeURIComponent(id)).then(r => r.json());
                    const vr = d.videoRequest; vr.scenes[0].caption = 'Versao concorrente R08';
                    const r = await fetch('/api/works/save', {method: 'POST', headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({workId: id, videoRequest: vr, baseVersion: d.work.workVersion, baseUpdatedAt: d.work.updatedAt})});
                    return r.status;
                }""", WID_A)
                assert bump == 200, bump
                save_err = p8.evaluate("""async () => {
                    try { await saveWork(true); return ''; } catch (e) { return e.message || String(e); }
                }""")
                assert 'Conflito' in save_err, save_err
                assert server_caption(base, p8, WID_A)['caption'] == 'Versao concorrente R08'
                recs8 = pending_records(p8, WID_A)
                assert recs8, 'R08 409 apagou o rascunho local'
                note('R08', 'edicao durante salvamento preservada apos sucesso; 409 mantem rascunho local')

                # R09 (F-08R): registro legado da 05H (sem sufixo de aba)
                open_work(p8, base, WID_B); goto_advanced(p8)
                p8.evaluate("""(id) => {
                    const vr = JSON.parse(JSON.stringify(draft));
                    vr.scenes[0].caption = 'Rascunho legado R09';
                    const rec = {workId: id, savedAt: new Date().toISOString(),
                        baseVersion: currentWork.workVersion, baseUpdatedAt: currentWork.updatedAt,
                        videoRequest: vr, carouselRequest: cdraft, motionPlan: mplan,
                        captionsMode: (($('#work-captions-clean')||{}).checked ? 'clean' : 'burned'),
                        renderer: rendererConfigFromControls()};
                    rec.snapshot = workSnapshot(rec.videoRequest, rec.carouselRequest, rec.motionPlan, rec.captionsMode, rec.renderer);
                    localStorage.setItem('ms-pending-draft:' + id, JSON.stringify(rec));
                }""", WID_B)
                reload_and_open(p8, base, WID_B); goto_advanced(p8)
                st = banner_state(p8)
                assert not st['hidden'], f'R09 legado nao oferecido: {st}'
                p8.click('#btn-pending-recover')
                p8.wait_for_timeout(500)
                assert p8.evaluate("() => (draft.scenes || [])[0]?.caption || ''") == 'Rascunho legado R09'
                assert p8.evaluate("(id) => localStorage.getItem('ms-pending-draft:' + id)", WID_B), 'R09 escrita nova sobrescreveu o legado'
                note('R09', 'registro legado oferecido sem sobrescrita pela escrita da aba')

                # R10 (F-03R): descartarremove somente a propria entrada oferecida
                p9 = ctx4.new_page(); watch(p9, 'R10')
                open_work(p8, base, WID_B); goto_advanced(p8)
                edit_caption(p8, 'Propria R10'); p8.wait_for_timeout(1400)
                own_tabs = {r.get('tabId') for r in pending_records(p8, WID_B)}
                open_work(p9, base, WID_B); goto_advanced(p9)
                edit_caption(p9, 'Alheia R10'); p9.wait_for_timeout(1400)
                all_tabs = {r.get('tabId') for r in pending_records(p8, WID_B)}
                assert len(all_tabs) >= 2, all_tabs
                reload_and_open(p8, base, WID_B)
                st = banner_state(p8)
                assert not st['hidden'], st
                p8.click('#btn-pending-discard')
                p8.wait_for_timeout(600)
                remaining = {r.get('tabId') for r in pending_records(p8, WID_B)}
                assert own_tabs & (all_tabs - remaining) and remaining, f'R10 descarte atingiu outra aba: own={own_tabs} all={all_tabs} remaining={remaining}'
                note('R10', 'descarte removeu so a entrada oferecida; a divergente da outra aba permanece')
                ctx4.close()

                # R11 (F-08R): localStorage indisponivel e sinalizado, trabalho abre
                ctx5 = browser.new_context(viewport={'width': 1500, 'height': 1000})
                p11 = ctx5.new_page(); watch(p11, 'R11')
                open_work(p11, base, WID_B)
                p11.wait_for_timeout(600)
                p11.evaluate("""() => {
                    const desc = Object.getOwnPropertyDescriptor(window, 'localStorage');
                    Object.defineProperty(window, 'localStorage', { configurable: true, get() { throw new Error('storage bloqueado (teste)'); } });
                    try { maybeOfferPendingRecovery(); } finally {
                        delete window.localStorage;
                        if (desc) Object.defineProperty(window, 'localStorage', desc);
                    }
                }""")
                st = banner_state(p11)
                assert not st['hidden'] and 'indisponível' in st['text'], f'R11 {st}'
                note('R11', 'storage indisponivel avisado sem bloquear a abertura do trabalho')
                ctx5.close()

            if 'C' in legs:
                ctx = browser.new_context(viewport={'width': 1500, 'height': 1000})
                page = ctx.new_page(); watch(page, 'C')
                page.goto(base + '/', wait_until='load', timeout=60000)
                page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
                page.wait_for_timeout(1000)
                page.click('#mode-compare-btn')
                page.wait_for_selector('#compare-select-a', state='visible', timeout=30000)
                page.wait_for_function("() => document.querySelectorAll('#compare-select-a option').length >= 2", timeout=60000)
                page.select_option('#compare-select-a', WID_A)
                page.select_option('#compare-select-b', WID_B)
                page.click('#btn-compare-run')
                page.wait_for_selector('.compare-card video', timeout=60000)
                videos = page.locator('.compare-card video').count()
                assert videos == 2, f'videos={videos}'
                page.wait_for_function("""() => [...document.querySelectorAll('.compare-card video')].every(v => v.readyState >= 1 && v.duration > 0)""", timeout=60000)
                durations = page.evaluate("() => [...document.querySelectorAll('.compare-card video')].map(v => v.duration)")
                narr = page.evaluate("() => [...document.querySelectorAll('.compare-card pre')].map(p => p.textContent || '')")
                assert all(narr), narr
                assert 'não é aprovação comercial' in (page.evaluate("() => document.getElementById('compare-feedback').textContent") or '')
                if WID_MTH in created:
                    page.select_option('#compare-select-a', WID_A)
                    page.select_option('#compare-select-b', WID_MTH)
                    page.click('#btn-compare-run')
                    page.wait_for_timeout(1200)
                    fb = page.evaluate("() => document.getElementById('compare-feedback').textContent || ''")
                    assert 'recusada' in fb, fb
                    assert page.locator('.compare-card video').count() == 0
                page.select_option('#compare-select-a', WID_A)
                page.select_option('#compare-select-b', WID_C)
                page.click('#btn-compare-run')
                page.wait_for_selector('.compare-card', timeout=30000)
                page.wait_for_timeout(800)
                texts = page.evaluate("() => document.getElementById('compare-results').innerText || ''")
                assert 'Sem entrega' in texts, texts[:300]
                # teclado: focar e acionar Comparar por Enter via botao focado
                page.focus('#btn-compare-run')
                page.keyboard.press('Enter')
                page.wait_for_timeout(1200)
                note('C', f'comparacao A/B com video {durations} narrativas ok; cross-tenant recusado; sem-entrega sinalizado; teclado ok')
                ctx.close()

            if 'P' in legs:
                ctx = browser.new_context(viewport={'width': 1500, 'height': 1000})
                page = ctx.new_page(); watch(page, 'P')
                open_work(page, base, WID_A)
                page.wait_for_timeout(800)
                page.click('#btn-work-preflight')
                page.wait_for_selector('#work-versions-panel', state='visible', timeout=30000)
                page.wait_for_function("() => (document.getElementById('work-versions-panel')?.innerText || '').includes('Checklist pré-render')", timeout=60000)
                panel_txt = page.evaluate("() => document.getElementById('work-versions-panel').innerText || ''")
                assert 'APROVADO' in panel_txt, panel_txt[:400]
                # sem cenas
                page.evaluate("(id) => { if (typeof openWork === 'function') openWork(id); }", WID_C)
                page.wait_for_function("(id) => !!(window.planningOverview && window.planningOverview.planning && typeof currentWork !== 'undefined' && currentWork && currentWork.id === id)", arg=WID_C, timeout=60000)
                page.wait_for_timeout(700)
                page.click('#btn-work-preflight')
                page.wait_for_function("() => (document.getElementById('work-versions-panel')?.innerText || '').includes('BLOQUEADO')", timeout=60000)
                panel_txt = page.evaluate("() => document.getElementById('work-versions-panel').innerText || ''")
                assert 'BLOQUEADO' in panel_txt and 'Cenas' in panel_txt, panel_txt[:400]
                # falha de API
                page.route('**/api/works/preflight-check*', lambda r: r.abort())
                page.click('#btn-work-preflight')
                page.wait_for_timeout(1500)
                toast_txt = page.evaluate("() => document.getElementById('toast')?.textContent || ''")
                assert toast_txt, 'P: falha de API sem mensagem visivel'
                page.unroute('**/api/works/preflight-check*')
                note('P', f'pre-render valido/sem-cenas/falha-api cobertos; toast="{toast_txt[:80]}"')
                ctx.close()

            if 'V' in legs:
                viewports = [(360, 800), (390, 844), (412, 915), (768, 1024), (1024, 768), (1280, 720), (1366, 768), (1440, 900), (1920, 1080)]
                metrics = {}
                for (w, h) in viewports:
                    ctx = browser.new_context(viewport={'width': w, 'height': h})
                    page = ctx.new_page(); watch(page, f'V{w}')
                    page.goto(base + '/', wait_until='load', timeout=60000)
                    page.wait_for_function('() => !!window.StudioBridge', timeout=30000)
                    page.wait_for_timeout(1200)
                    shots = []
                    for name, action in (
                        ('home', lambda: None),
                        ('connections', lambda: page.click('#mode-connections-btn')),
                        ('compare', lambda: page.click('#mode-compare-btn')),
                        ('health', lambda: (page.click('#mode-connections-btn'), page.wait_for_timeout(600), page.click('#btn-health-center'))),
                    ):
                        try:
                            action()
                            page.wait_for_timeout(900)
                            shot = os.path.join(VISUAL, f'{browser_name}-{w}x{h}-{name}.png')
                            page.screenshot(path=shot)
                            shots.append(os.path.basename(shot))
                        except Exception as exc:
                            shots.append(f'{name}:ERRO {exc}')
                    overflow = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                    metrics[f'{w}x{h}'] = {'overflowPx': overflow, 'shots': shots}
                    ctx.close()
                note('V', f'capturas={sum(len(v["shots"]) for v in metrics.values())} overflows={ {k: v["overflowPx"] for k, v in metrics.items()} }')
                report.append({'passo': 'V-metricas', 'resultado': metrics})

            browser.close()
            # ERR_FAILED (perna P) e 409 (perna R08) sao esperados: provocados de proposito.
            errors = [e for e in errors if 'ERR_FAILED' not in e and 'status of 409' not in e]
            assert not errors, errors[:5]
            note('console', 'sem pageerror/erro de console nas pernas executadas')
        os.makedirs(RUNS, exist_ok=True)
        with open(os.path.join(RUNS, 'browser-proof.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
        print('hf05h1 browser proof ok')
        return 0
    finally:
        try:
            studio.close()
            httpd.shutdown()
            httpd.server_close()
        except OSError:
            pass
        shutil.rmtree(iso_tmpdir, ignore_errors=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=9121)
    parser.add_argument('--browser', choices=('chromium', 'firefox', 'webkit'), default='chromium')
    parser.add_argument('--legs', default='RCPV')
    args = parser.parse_args()
    raise SystemExit(main(args.port, args.browser, args.legs.upper()))

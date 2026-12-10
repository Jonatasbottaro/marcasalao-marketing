"""Testes da fila local persistente de producao em lote no Video Studio."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import build_video
import make_agenda_media
import render_local
import studio_queue
import studio_review
import video_studio


REQUIRE_RENDER = os.environ.get('REQUIRE_RENDER') == '1'


def _tools_available():
    try:
        build_video.get_ffmpeg()
        build_video.get_ffprobe()
        return True
    except build_video.DeliveryError:
        return False


def _create_color_video(path, color, duration_s=2.0, width=1280, height=720, fps=30):
    ffmpeg = build_video.get_ffmpeg()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    cmd = [
        ffmpeg, '-y', '-f', 'lavfi',
        '-i', f'color=c={color}:s={width}x{height}:r={fps}:d={duration_s}',
        '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-an', path,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    if res.returncode != 0:
        raise RuntimeError(f'ffmpeg color video failed: {res.stderr}')


def _wait_batch_settled(queue, batch_id, timeout=180.0):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        batch = queue.get_batch(batch_id)
        counts = batch['counts']
        if counts['queued'] == 0 and counts['running'] == 0:
            return batch
        time.sleep(0.25)
    raise TimeoutError(f'batch {batch_id} did not settle within {timeout}s')


class TestStudioQueue(unittest.TestCase):
    def setUp(self):
        self.tmp_root = tempfile.mkdtemp(prefix='t_studio_queue_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.work_ids = []
        self.project_files = []
        self.studios = []

    def tearDown(self):
        for st in self.studios:
            try:
                st.close()
            except Exception:
                pass
        for wid in self.work_ids:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
        for pfile in self.project_files:
            if os.path.exists(pfile):
                try:
                    os.remove(pfile)
                except OSError:
                    pass
        shutil.rmtree(self.tmp_root, ignore_errors=True)

    def _make_studio(self, auto_start=True):
        db_path = os.path.join(self.tmp_root, 'queue.sqlite')
        st = video_studio.Studio(ROOT, 0, auto_start_queue=False)
        st.queue = studio_queue.StudioQueue(st, auto_start=auto_start, db_path=db_path)
        self.studios.append(st)
        return st

    def _seed_work(self, studio, work_id, template, suffix='v1'):
        self.work_ids.append(work_id)
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', work_id), ignore_errors=True)
        proj_id = f'tq-{work_id}'
        proj_res = studio.create_project({
            'schemaVersion': 1,
            'id': proj_id,
            'name': f'Projeto {work_id}',
            'locale': 'pt-BR',
            'timezone': 'America/Sao_Paulo',
            'brandTheme': 'marca-salao' if template == 'marca-salao' else 'multitrack-hub',
            'assetRoot': f'.workspace/studio/works/{work_id}/media',
            'contentPolicies': {
                'requireApprovedBriefing': True,
                'requireApprovedScript': True,
                'prohibitPersonalData': True,
                'requireFunctionalEvidence': True,
            },
            'outputProfiles': [
                'instagram-reels-video',
                'youtube-video-horizontal',
                'instagram-feed-image-square',
                'instagram-feed-image-portrait',
            ],
        })
        project = proj_res['path']
        self.project_files.append(studio.confine(project))
        opened = studio.create_work({
            'id': work_id,
            'name': f'Trabalho {work_id}',
            'project': project,
            'template': template,
        })
        work = opened['work']
        media_dir = studio.confine(work['paths']['mediaDir'])
        clip_rel = f"{work['paths']['mediaDir']}/clip-{suffix}.mp4"
        clip_abs = studio.confine(clip_rel)
        if _tools_available():
            _create_color_video(clip_abs, 'blue' if template == 'marca-salao' else 'green', duration_s=2.5)
        else:
            os.makedirs(media_dir, exist_ok=True)
            with open(clip_abs, 'wb') as f:
                f.write(b'fake-mp4-bytes-' + work_id.encode('utf-8'))

        vreq = json.loads(json.dumps(opened['videoRequest']))
        vreq['media'] = list(vreq.get('media') or []) + [
            {'id': 'clip-1', 'type': 'video', 'path': clip_rel, 'origin': 'synthetic-demo', 'license': 'owned-synthetic'}
        ]
        vreq['scenes'][0]['mediaId'] = 'clip-1'
        vreq['scenes'][0]['sourceStartMs'] = 300
        vreq['scenes'][0]['durationMs'] = 1200
        vreq['scenes'][0]['framingByProfile'] = {
            'instagram-reels-video': {'centerX': 0.75, 'centerY': 0.5, 'zoomPercent': 140},
            'youtube-video-horizontal': {'centerX': 0.5, 'centerY': 0.5, 'zoomPercent': 100},
        }
        vreq['profiles'] = ['instagram-reels-video', 'youtube-video-horizontal']

        creq = json.loads(json.dumps(opened['carouselRequest']))
        creq['profile'] = 'instagram-feed-image-portrait'

        mplan = json.loads(json.dumps(opened['motionPlan']))
        for eff in mplan.get('effects') or []:
            if eff.get('sceneId') == vreq['scenes'][0]['id']:
                eff['startMs'] = 0
                eff['endMs'] = min(int(eff.get('endMs') or 1000), 1000)
        studio.save_work({
            'workId': work_id,
            'videoRequest': vreq,
            'carouselRequest': creq,
            'motionPlan': mplan,
        })
        return studio.open_work(work_id)

    def test_01_schema_idempotency_and_unavailable_options(self):
        studio = self._make_studio(auto_start=False)
        self.assertEqual(studio.queue.schema_version(), studio_queue.QUEUE_SCHEMA_VERSION)
        w1 = f'tq-ms-{os.getpid()}'
        w2 = f'tq-mh-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')
        self._seed_work(studio, w2, 'multitrack-hub')

        plan = studio.queue.plan_batch([w1, w2])
        self.assertEqual(len(plan['works']), 2)
        # Motion em youtube-video-horizontal deve aparecer indisponivel com motivo claro
        ms_opts = plan['works'][0]['options']
        yt_motion = next(
            (o for o in ms_opts if o['modality'] == 'motion' and o['profileId'] == 'youtube-video-horizontal'),
            None,
        )
        self.assertIsNotNone(yt_motion)
        self.assertFalse(yt_motion['available'])
        self.assertIn('9:16', yt_motion['unavailableReason'])

        items = [
            {'workId': w1, 'modality': 'video', 'profileId': 'instagram-reels-video'},
            {'workId': w1, 'modality': 'carousel', 'profileId': 'instagram-feed-image-portrait'},
        ]
        b1 = studio.queue.enqueue_batch(items, idempotency_key='idem-test-01', label='Lote Idempotente')
        self.assertFalse(b1['deduplicated'])
        b2 = studio.queue.enqueue_batch(items, idempotency_key='idem-test-01', label='Lote Idempotente')
        self.assertTrue(b2['deduplicated'])
        self.assertEqual(b1['batchId'], b2['batchId'])
        self.assertEqual(len(b1['items']), len(b2['items']))

        # Cancelar item pendente exclui da execucao
        cancelled = studio.queue.cancel_item(b1['items'][1]['itemId'])
        self.assertEqual(cancelled['status'], 'cancelled')
        with self.assertRaises(ValueError):
            studio.queue.cancel_item(b1['items'][1]['itemId'])

    def test_02_atomic_claim_and_destination_lock(self):
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-race-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')
        batch = studio.queue.enqueue_batch([
            {'workId': w1, 'modality': 'video', 'profileId': 'instagram-reels-video'},
        ])
        item_id = batch['items'][0]['itemId']

        # Duas tentativas concorrentes de assumir o mesmo item
        claimed = []
        barrier = threading.Barrier(2)

        def racer():
            barrier.wait()
            it, _ = studio.queue._claim_next_item()
            if it is not None:
                claimed.append(it['item_id'])

        t1 = threading.Thread(target=racer)
        t2 = threading.Thread(target=racer)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        self.assertEqual(claimed, [item_id])

        # Concorrencia pelo mesmo destino bloqueia exportacao avulsa
        out_dir = batch['items'][0]['outputDir']
        studio.queue._set_active_destination(out_dir, item_id, 'att-fake')
        try:
            with self.assertRaises(ValueError):
                studio.start_export({}, out_dir, profile='instagram-reels-video', work_id=w1)
        finally:
            studio.queue._set_active_destination(None)

    def test_03_mixed_batch_render_ffprobe_review_zip_and_divergence(self):
        if not REQUIRE_RENDER and not _tools_available():
            self.skipTest('FFmpeg/FFprobe indisponivel')
        studio = self._make_studio(auto_start=True)
        w1 = f'tq-mix-ms-{os.getpid()}'
        w2 = f'tq-mix-mh-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')
        self._seed_work(studio, w2, 'multitrack-hub')

        batch = studio.queue.enqueue_batch([
            {'workId': w1, 'modality': 'video', 'profileId': 'instagram-reels-video'},
            {'workId': w1, 'modality': 'video', 'profileId': 'youtube-video-horizontal'},
            {'workId': w1, 'modality': 'carousel', 'profileId': 'instagram-feed-image-portrait'},
            {'workId': w1, 'modality': 'motion', 'profileId': 'instagram-reels-video'},
            {'workId': w2, 'modality': 'video', 'profileId': 'instagram-reels-video'},
            {'workId': w2, 'modality': 'video', 'profileId': 'youtube-video-horizontal'},
        ], idempotency_key=f'mix-{os.getpid()}')

        # Cancela o ultimo item antes de iniciar
        cancelled_id = batch['items'][-1]['itemId']
        studio.queue.cancel_item(cancelled_id)

        settled = _wait_batch_settled(studio.queue, batch['batchId'], timeout=240.0)
        failed_diag = [(i['modality'], i['profileId'], i['errorMessage']) for i in settled['items'] if i['status'] == 'failed']
        self.assertEqual(settled['counts']['failed'], 0, f'failed items: {failed_diag}')
        self.assertEqual(settled['counts']['completed'], 5, f'settled: {settled["counts"]}')
        self.assertEqual(settled['counts']['cancelled'], 1)

        # Confere FFprobe nos MP4s promovidos (geometria, 30 fps, 0 audio)
        ffprobe = build_video.get_ffprobe()
        for it in settled['items']:
            if it['status'] != 'completed':
                continue
            man_abs = studio.confine_workspace(it['deliveryManifestPath'])
            with open(man_abs, 'r', encoding='utf-8') as f:
                manifest = json.load(f)
            if it['modality'] == 'carousel':
                self.assertEqual(manifest['geometry'], {'width': 1080, 'height': 1350})
                for card in manifest['cards']:
                    cabs = studio.confine_workspace(card['path'])
                    self.assertEqual(render_local.sha256_file(cabs), card['sha256'])
            else:
                v_art = manifest['artifacts']['video']
                v_abs = studio.confine_workspace(v_art['path'])
                self.assertEqual(render_local.sha256_file(v_abs), v_art['sha256'])
                probe = subprocess.run(
                    [ffprobe, '-v', 'error', '-show_streams', '-of', 'json',
                     build_video._probe_path(v_abs)],
                    capture_output=True, text=True, encoding="utf-8", errors="replace", check=True,
                )
                streams = json.loads(probe.stdout)['streams']
                v_streams = [s for s in streams if s.get('codec_type') == 'video']
                a_streams = [s for s in streams if s.get('codec_type') == 'audio']
                self.assertEqual(len(v_streams), 1)
                self.assertEqual(len(a_streams), 0)
                self.assertEqual(v_streams[0]['r_frame_rate'], '30/1')
                if it['profileId'] == 'instagram-reels-video':
                    self.assertEqual((v_streams[0]['width'], v_streams[0]['height']), (1080, 1920))
                else:
                    self.assertEqual((v_streams[0]['width'], v_streams[0]['height']), (1920, 1080))

        # Aprovar uma peca na Revisao e gerar ZIP
        rev = studio.get_review_overview(w1)
        reels_piece = next(p for p in rev['pieces'] if p['pieceKey'] == 'video:instagram-reels-video')
        self.assertEqual(reels_piece['status'], 'pending_review')
        studio.decide_review({
            'workId': w1,
            'targetType': 'piece',
            'modality': 'video',
            'profileId': 'instagram-reels-video',
            'decision': 'approved_for_local_delivery',
            'expectedVersionId': reels_piece['deliveryVersionId'],
            'note': 'qa-queue',
        })
        pkg_res = studio.create_package({
            'workId': w1,
            'pieces': [{'modality': 'video', 'profileId': 'instagram-reels-video', 'expectedVersionId': reels_piece['deliveryVersionId']}],
        })
        self.assertTrue((pkg_res.get('packageDelivery') or {}).get('available') or (pkg_res.get('lastValidDelivery') or {}).get('zipSha256'))

        # Alterar apenas enquadramento do rascunho -> entrega pertence a versao anterior (draft_outdated)
        opened = studio.open_work(w1)
        vreq = opened['videoRequest']
        vreq['scenes'][0]['framingByProfile']['instagram-reels-video']['centerX'] = 0.2
        studio.save_work({'workId': w1, 'videoRequest': vreq})
        rev_after = studio.get_review_overview(w1)
        reels_after = next(p for p in rev_after['pieces'] if p['pieceKey'] == 'video:instagram-reels-video')
        self.assertEqual(reels_after['status'], 'draft_outdated')

    def test_04_crash_recovery_fence_and_media_divergence_retry(self):
        if not REQUIRE_RENDER and not _tools_available():
            self.skipTest('FFmpeg/FFprobe indisponivel')
        w1 = f'tq-rec-{os.getpid()}'
        studio1 = self._make_studio(auto_start=False)
        self._seed_work(studio1, w1, 'marca-salao')

        # 1. Enfileira 2 itens e simula queda durante render no item 1
        batch = studio1.queue.enqueue_batch([
            {'workId': w1, 'modality': 'video', 'profileId': 'instagram-reels-video'},
            {'workId': w1, 'modality': 'carousel', 'profileId': 'instagram-feed-image-portrait'},
        ])
        it1_id = batch['items'][0]['itemId']
        it2_id = batch['items'][1]['itemId']

        # Reivindica manualmente it1 como running com PID morto (simulando queda durante render)
        claimed, att1 = studio1.queue._claim_next_item()
        self.assertEqual(claimed['item_id'], it1_id)
        studio1.queue.release_executor_lease()

        # Reinicia novo Studio/Queue -> it1 vira interrupted, it2 retoma e conclui
        studio2 = self._make_studio(auto_start=True)
        settled = _wait_batch_settled(studio2.queue, batch['batchId'], timeout=120.0)
        it1_after = next(i for i in settled['items'] if i['itemId'] == it1_id)
        it2_after = next(i for i in settled['items'] if i['itemId'] == it2_id)
        self.assertEqual(it1_after['status'], 'interrupted')
        self.assertEqual(it2_after['status'], 'completed')
        studio2.close()

        # 2. Simula queda exatamente na janela entre promocao e registro de conclusao
        studio3 = self._make_studio(auto_start=False)
        hit_window = threading.Event()

        def stop_at_window(item_row, attempt_row):
            hit_window.set()
            raise RuntimeError('simulated crash after promotion')

        studio3.queue._test_before_record_completion = stop_at_window
        studio3.queue.retry_item(it1_id, use_current=False)
        try:
            studio3.queue.run_once()
        except RuntimeError:
            pass
        self.assertTrue(hit_window.is_set())
        studio3.queue.release_executor_lease()

        # Reinicia novo Studio -> comprova promocao pelo attemptId e reconcilia idempotentemente
        studio4 = self._make_studio(auto_start=True)
        it1_reconciled = studio4.queue.get_item(it1_id)
        self.assertEqual(it1_reconciled['status'], 'completed')
        self.assertIsNotNone(it1_reconciled['deliveryVersionId'])

        # Chamar record_export_lineage novamente com o mesmo attemptId nao duplica versao
        rev = studio4.get_review_overview(w1)
        reels_piece = next(p for p in rev['pieces'] if p['pieceKey'] == 'video:instagram-reels-video')
        vcount_before = reels_piece['versionsCount']
        with studio4.queue._connect() as c4:
            item_row_4 = c4.execute('SELECT * FROM queue_items WHERE item_id=?', (it1_id,)).fetchone()
        c4.close()
        studio4.queue._record_review_for_item(
            item_row_4,
            it1_reconciled['lastAttemptId'],
            {'status': 'completed', 'profiles': [{'profileId': 'instagram-reels-video', 'status': 'completed'}]},
        )
        rev2 = studio4.get_review_overview(w1)
        reels_piece2 = next(p for p in rev2['pieces'] if p['pieceKey'] == 'video:instagram-reels-video')
        self.assertEqual(reels_piece2['versionsCount'], vcount_before)
        studio4.close()

        # 3. Divergencia de midia apos enfileiramento + retry com versao atual
        studio5 = self._make_studio(auto_start=False)
        batch2 = studio5.queue.enqueue_batch([
            {'workId': w1, 'modality': 'video', 'profileId': 'youtube-video-horizontal'},
        ])
        yt_id = batch2['items'][0]['itemId']
        # Modifica os bytes da midia fonte no disco
        opened = studio5.open_work(w1)
        clip_abs = studio5.confine(opened['videoRequest']['media'][-1]['path'])
        _create_color_video(clip_abs, 'red', duration_s=2.5)
        studio5.queue.run_once()
        yt_failed = studio5.queue.get_item(yt_id)
        self.assertEqual(yt_failed['status'], 'failed')
        self.assertEqual(yt_failed['errorCode'], 'MEDIA_DIVERGENCE')
        self.assertTrue(yt_failed['canUseCurrent'])

        # Tentar novamente com snapshot anterior falha com canUseCurrent=True
        with self.assertRaises(studio_queue.QueueConflictError) as ctx:
            studio5.queue.retry_item(yt_id, use_current=False)
        self.assertTrue(ctx.exception.can_use_current)

        # Enfileirar versao atual conclui com sucesso
        studio5.queue.retry_item(yt_id, use_current=True)
        studio5.queue.start_executor()
        settled2 = _wait_batch_settled(studio5.queue, batch2['batchId'], timeout=120.0)
        self.assertEqual(settled2['items'][0]['status'], 'completed')

    def test_05_project_divergence_and_frozen_bytes(self):
        if not REQUIRE_RENDER and not _tools_available():
            self.skipTest('FFmpeg/FFprobe indisponivel')
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-frz-{os.getpid()}'
        opened = self._seed_work(studio, w1, 'marca-salao')
        project_rel = opened['work']['project']
        project_abs = studio.confine(project_rel)

        # 1. ProjectManifest alterado apos enfileiramento -> erro acionavel por peca
        batch = studio.queue.enqueue_batch([
            {'workId': w1, 'modality': 'video', 'profileId': 'instagram-reels-video'},
        ])
        item_id = batch['items'][0]['itemId']
        with open(project_abs, 'r', encoding='utf-8') as f:
            pdoc = json.load(f)
        pdoc['outputProfiles'] = list(pdoc['outputProfiles']) + ['facebook-reels-video']
        with open(project_abs, 'w', encoding='utf-8') as f:
            json.dump(pdoc, f, ensure_ascii=False, indent=2)
        studio.queue.run_once()
        failed = studio.queue.get_item(item_id)
        self.assertEqual(failed['status'], 'failed')
        self.assertEqual(failed['errorCode'], 'PROJECT_DIVERGENCE')
        self.assertTrue(failed['canUseCurrent'])
        with self.assertRaises(studio_queue.QueueConflictError) as ctx:
            studio.queue.retry_item(item_id, use_current=False)
        self.assertEqual(ctx.exception.code, 'PROJECT_DIVERGENCE')
        self.assertTrue(ctx.exception.can_use_current)

        # 2. Bytes congelados: origem muda DEPOIS do isolamento e ANTES do render.
        # A tentativa deve concluir usando a copia isolada (hash da fonte original).
        studio.queue.retry_item(item_id, use_current=True)
        studio.queue.run_once()
        self.assertEqual(studio.queue.get_item(item_id)['status'], 'completed')
        opened = studio.open_work(w1)
        clip_rel = opened['videoRequest']['media'][-1]['path']
        clip_abs = studio.confine(clip_rel)
        original_sha = render_local.sha256_file(clip_abs)
        batch2 = studio.queue.enqueue_batch([
            {'workId': w1, 'modality': 'video', 'profileId': 'instagram-reels-video'},
        ])
        item2_id = batch2['items'][0]['itemId']

        original_stage = studio.queue._stage_frozen_inputs
        mutated = {'done': False}

        def stage_then_mutate(snapshot, staging_dir):
            req = original_stage(snapshot, staging_dir)
            if not mutated['done']:
                mutated['done'] = True
                _create_color_video(clip_abs, 'red', duration_s=2.5)
                with open(project_abs, 'a', encoding='utf-8') as f:
                    f.write('\n')
            return req

        studio.queue._stage_frozen_inputs = stage_then_mutate
        try:
            studio.queue.run_once()
        finally:
            studio.queue._stage_frozen_inputs = original_stage
        done = studio.queue.get_item(item2_id)
        self.assertEqual(done['status'], 'completed', done.get('errorMessage'))
        man_abs = studio.confine_workspace(done['deliveryManifestPath'])
        with open(man_abs, 'r', encoding='utf-8') as f:
            manifest = json.load(f)
        cuts = manifest.get('sourceCuts') or []
        self.assertTrue(cuts, 'sourceCuts ausente no manifesto')
        self.assertEqual(cuts[0]['sha256'], original_sha, 'render nao usou os bytes originais isolados')
        self.assertNotEqual(render_local.sha256_file(clip_abs), original_sha)

        # 3. A Revisao vincula a entrega a versao enfileirada, mesmo com rascunho editado
        vreq = studio.open_work(w1)['videoRequest']
        vreq['title'] = 'Titulo editado depois da fila'
        studio.save_work({'workId': w1, 'videoRequest': vreq})
        rev = studio.get_review_overview(w1)
        piece = next(p for p in rev['pieces'] if p['pieceKey'] == 'video:instagram-reels-video')
        self.assertEqual(piece['status'], 'draft_outdated')
        state = studio_review._load_review_state(studio, w1, studio_review.merged_work_paths(studio, w1))
        stored = state['pieces']['video:instagram-reels-video']['versions'][-1]
        self.assertNotEqual(stored['requestSnapshot'].get('title'), 'Titulo editado depois da fila')

    def test_06_legacy_pending_snapshot_requires_current_version(self):
        if not REQUIRE_RENDER and not _tools_available():
            self.skipTest('FFmpeg/FFprobe indisponivel')
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-leg-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')
        batch = studio.queue.enqueue_batch([
            {'workId': w1, 'modality': 'video', 'profileId': 'instagram-reels-video'},
        ])
        item_id = batch['items'][0]['itemId']
        # Simula item pendente gravado pelo esquema anterior (sem projectManifestSha256)
        with studio.queue._db_lock:
            conn = studio.queue._connect()
            try:
                row = conn.execute('SELECT snapshot_json FROM queue_items WHERE item_id=?', (item_id,)).fetchone()
                snap = json.loads(row['snapshot_json'])
                snap['schemaVersion'] = 1
                snap.pop('projectManifestSha256', None)
                conn.execute('UPDATE queue_items SET snapshot_json=? WHERE item_id=?',
                             (json.dumps(snap, ensure_ascii=False), item_id))
            finally:
                conn.close()
        studio.queue.run_once()
        legacy = studio.queue.get_item(item_id)
        self.assertEqual(legacy['status'], 'failed')
        self.assertEqual(legacy['errorCode'], 'SNAPSHOT_LEGACY')
        self.assertTrue(legacy['canUseCurrent'])
        with self.assertRaises(studio_queue.QueueConflictError) as ctx:
            studio.queue.retry_item(item_id, use_current=False)
        self.assertEqual(ctx.exception.code, 'SNAPSHOT_LEGACY')
        studio.queue.retry_item(item_id, use_current=True)
        studio.queue.run_once()
        renewed = studio.queue.get_item(item_id)
        self.assertEqual(renewed['status'], 'completed', renewed.get('errorMessage'))

    def test_08_native_project_snapshot_staging_divergence_retry_and_restart(self):
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-native-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')
        native_abs = os.path.join(self.tmp_root, 'native')
        os.makedirs(os.path.join(native_abs, 'compositions'), exist_ok=True)
        index_abs = os.path.join(native_abs, 'index.html')
        with open(index_abs, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write('<div data-composition-id="native-queue-test" data-duration="1"></div>\n')
        with open(os.path.join(native_abs, 'compositions', 'scene.html'), 'w', encoding='utf-8', newline='\n') as handle:
            handle.write('<template><div data-composition-id="native-queue-test"></div></template>\n')
        native_rel = studio.rel(native_abs)
        renderer = {'adapter': 'hyperframes', 'mode': 'native', 'nativeProject': native_rel}
        studio.save_work({'workId': w1, 'renderer': renderer})

        snap, _ = studio.queue._build_frozen_snapshot(w1, 'hyperframes', 'instagram-reels-video')
        self.assertEqual(snap['renderer'], {'adapter': 'hyperframes', 'mode': 'native', 'nativeProject': native_rel})
        self.assertEqual(snap['captionsMode'], 'clean')
        self.assertEqual(snap['nativeProject']['path'], native_rel)
        self.assertEqual(len(snap['nativeProject']['files']), 2)
        staged = studio.queue._stage_frozen_native_project(snap, os.path.join(self.tmp_root, 'stage'))
        staged_inventory = studio.native_project_inventory(studio.rel(staged))
        self.assertEqual(staged_inventory['sha256'], snap['nativeProject']['sha256'])
        self.assertNotEqual(os.path.realpath(staged), os.path.realpath(native_abs))

        batch = studio.queue.enqueue_batch([
            {'workId': w1, 'modality': 'hyperframes', 'profileId': 'instagram-reels-video'},
        ])
        item_id = batch['items'][0]['itemId']
        with open(index_abs, 'a', encoding='utf-8', newline='\n') as handle:
            handle.write('<!-- mutated after enqueue -->\n')
        studio.queue.run_once()
        failed = studio.queue.get_item(item_id)
        self.assertEqual(failed['status'], 'failed')
        self.assertEqual(failed['errorCode'], 'NATIVE_PROJECT_DIVERGENCE')
        self.assertTrue(failed['canUseCurrent'])
        with self.assertRaises(studio_queue.QueueConflictError) as ctx:
            studio.queue.retry_item(item_id, use_current=False)
        self.assertEqual(ctx.exception.code, 'NATIVE_PROJECT_DIVERGENCE')
        self.assertTrue(ctx.exception.can_use_current)

        renewed = studio.queue.retry_item(item_id, use_current=True)
        self.assertEqual(renewed['status'], 'queued')
        renewed_native = json.loads(renewed['snapshotJson'])['nativeProject'] if renewed.get('snapshotJson') else None
        if renewed_native is None:
            with studio.queue._db_lock:
                conn = studio.queue._connect()
                try:
                    row = conn.execute('SELECT snapshot_json FROM queue_items WHERE item_id=?', (item_id,)).fetchone()
                    renewed_native = json.loads(row['snapshot_json'])['nativeProject']
                finally:
                    conn.close()
        self.assertNotEqual(renewed_native['sha256'], snap['nativeProject']['sha256'])

        studio.close()
        db_path = os.path.join(self.tmp_root, 'queue.sqlite')
        studio2 = video_studio.Studio(ROOT, 0, auto_start_queue=False)
        studio2.queue = studio_queue.StudioQueue(studio2, auto_start=False, db_path=db_path)
        self.studios.append(studio2)
        with open(index_abs, 'a', encoding='utf-8', newline='\n') as handle:
            handle.write('<!-- mutated after restart -->\n')
        studio2.queue.run_once()
        failed_after_restart = studio2.queue.get_item(item_id)
        self.assertEqual(failed_after_restart['status'], 'failed')
        self.assertEqual(failed_after_restart['errorCode'], 'NATIVE_PROJECT_DIVERGENCE')

    def test_09_native_project_hash_changes_draft_fingerprint(self):
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-native-fp-{os.getpid()}'
        opened = self._seed_work(studio, w1, 'marca-salao')
        request = json.loads(json.dumps(opened['videoRequest']))
        first, _ = studio_review.compute_draft_snapshot(
            studio, 'hyperframes', request, None, None, profile_id='instagram-reels-video',
            native_project_sha256='a' * 64,
        )
        second, payload = studio_review.compute_draft_snapshot(
            studio, 'hyperframes', request, None, None, profile_id='instagram-reels-video',
            native_project_sha256='b' * 64,
        )
        self.assertNotEqual(first, second)
        self.assertEqual(payload['nativeProjectSha256'], 'b' * 64)

    def test_10_generic_hyperframes_review_selects_current_draft(self):
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-hf-review-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')
        studio.save_work({'workId': w1, 'renderer': {'adapter': 'hyperframes'}})

        overview = studio.get_review_overview(w1)
        piece = next(p for p in overview['pieces'] if p['pieceKey'] == 'hyperframes:instagram-reels-video')
        self.assertTrue(piece['selectedInDraft'])
        self.assertEqual(piece['status'], 'no_delivery')
        self.assertFalse(any(p['pieceKey'] == 'video:instagram-reels-video' for p in overview['pieces']))

    def test_07_plan_batch_marks_invalid_preview_unavailable_and_isolates_modalities(self):
        """Contrato controlado: preview() retornando returncode != 0 sem excecao marca indisponivel."""
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-prev-mock-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')

        def fake_preview(request, profile=None, kind='video', motion_plan=None):
            if kind == 'video' and motion_plan is None:
                return {
                    'returncode': 3,
                    'result': {
                        'status': 'error',
                        'error': 'Erro: entrada invalida (VIDEO_REQUEST_INVALID: scenes[0].durationMs)',
                    },
                }
            if kind == 'carousel':
                return {'returncode': 0, 'result': {'status': 'preview', 'overflowCards': []}}
            return {'returncode': 0, 'result': {'status': 'preview', 'profiles': []}}

        studio.preview = fake_preview
        plan = studio.queue.plan_batch([w1])
        opts = plan['works'][0]['options']
        vid_opts = [o for o in opts if o['modality'] == 'video']
        mot_opts = [o for o in opts if o['modality'] == 'motion']
        car_opts = [o for o in opts if o['modality'] == 'carousel']

        self.assertTrue(vid_opts)
        for o in vid_opts:
            self.assertFalse(o['available'])
            self.assertFalse(o['selectedByDefault'])
            self.assertIn('VIDEO_REQUEST_INVALID', o['unavailableReason'] or '')

        self.assertTrue(mot_opts)
        for o in mot_opts:
            self.assertFalse(o['available'])
            self.assertFalse(o['selectedByDefault'])

        self.assertTrue(any(o['available'] for o in car_opts))
        for o in car_opts:
            if o['available']:
                self.assertIsNone(o['unavailableReason'])

    def test_08_plan_batch_real_producer_rejections(self):
        """Produtor real: rascunho invalido em uma modalidade ou Motion nao bloqueia modalidades validas."""
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-prev-real-{os.getpid()}'
        opened = self._seed_work(studio, w1, 'marca-salao')

        # 1) Carrossel valido, Video invalido (durationMs <= 0)
        vreq_bad = json.loads(json.dumps(opened['videoRequest']))
        vreq_bad['scenes'][0]['durationMs'] = 0
        studio.save_work({'workId': w1, 'videoRequest': vreq_bad})
        plan1 = studio.queue.plan_batch([w1])
        opts1 = plan1['works'][0]['options']
        v_reels1 = next(o for o in opts1 if o['modality'] == 'video' and o['profileId'] == 'instagram-reels-video')
        c_port1 = next(o for o in opts1 if o['modality'] == 'carousel' and o['profileId'] == 'instagram-feed-image-portrait')
        self.assertFalse(v_reels1['available'])
        self.assertFalse(v_reels1['selectedByDefault'])
        self.assertTrue(v_reels1['unavailableReason'])
        self.assertTrue(c_port1['available'])
        self.assertIsNone(c_port1['unavailableReason'])

        # 2) Video valido, Motion invalido (endMs fora da cena), Carrossel invalido (overflow de texto)
        vreq_ok = json.loads(json.dumps(opened['videoRequest']))
        creq_bad = json.loads(json.dumps(opened['carouselRequest']))
        creq_bad['cards'][0]['body'] = ('Texto muito longo para estourar a area do card. ' * 25).strip()
        mplan_bad = json.loads(json.dumps(opened['motionPlan']))
        mplan_bad['effects'][0]['endMs'] = 999999
        studio.save_work({'workId': w1, 'videoRequest': vreq_ok, 'carouselRequest': creq_bad, 'motionPlan': mplan_bad})

        plan2 = studio.queue.plan_batch([w1])
        opts2 = plan2['works'][0]['options']
        v_reels2 = next(o for o in opts2 if o['modality'] == 'video' and o['profileId'] == 'instagram-reels-video')
        m_reels2 = next(o for o in opts2 if o['modality'] == 'motion' and o['profileId'] == 'instagram-reels-video')
        c_port2 = next(o for o in opts2 if o['modality'] == 'carousel' and o['profileId'] == 'instagram-feed-image-portrait')

        self.assertTrue(v_reels2['available'], v_reels2.get('unavailableReason'))
        self.assertFalse(m_reels2['available'])
        self.assertFalse(m_reels2['selectedByDefault'])
        self.assertTrue(m_reels2['unavailableReason'])
        self.assertFalse(c_port2['available'])
        self.assertFalse(c_port2['selectedByDefault'])
        self.assertIn(creq_bad['cards'][0]['id'], c_port2['unavailableReason'] or '')

    def test_12_plan_batch_d5_um_destino_marcado_por_perfil(self):
        """D5 (HF-FIRST-01A): video+hyperframes+motion do mesmo perfil nao entram
        pre-marcados juntos; por (trabalho, perfil) no maximo um destino marcado
        por padrao e o motor principal (hyperframes) prevalece."""
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-d5-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')
        studio.save_work({'workId': w1, 'renderer': {'adapter': 'hyperframes'}})

        def fake_preview(request, profile=None, kind='video', motion_plan=None):
            if kind == 'carousel':
                return {'returncode': 0, 'result': {'status': 'preview', 'overflowCards': []}}
            return {'returncode': 0, 'result': {'status': 'preview', 'profiles': [
                {'profileId': 'instagram-reels-video', 'status': 'compiled'},
            ]}}

        studio.preview = fake_preview
        plan = studio.queue.plan_batch([w1])
        opts = plan['works'][0]['options']

        by_profile = {}
        for o in opts:
            by_profile.setdefault(o['profileId'], []).append(o)
        for pid, group in by_profile.items():
            marked = [o['modality'] for o in group if o['selectedByDefault']]
            self.assertLessEqual(len(marked), 1, f'{pid}: destinos marcados por padrao {marked}')

        reels = [o for o in opts if o['profileId'] == 'instagram-reels-video']
        hf = [o for o in reels if o['modality'] == 'hyperframes']
        self.assertTrue(hf and hf[0]['available'], hf)
        marked_reels = [o['modality'] for o in reels if o['selectedByDefault']]
        self.assertEqual(marked_reels, ['hyperframes'])

    def test_09_captions_mode_frozen_snapshot(self):
        """VIDEO CLEAN (MKT-VIDEO-002): o snapshot congela o modo de legenda; default e 'burned'."""
        studio = self._make_studio(auto_start=False)
        w1 = f'tq-captions-{os.getpid()}'
        self._seed_work(studio, w1, 'marca-salao')

        # Sem captionsMode no trabalho -> legado 'burned'
        snap, _ = studio.queue._build_frozen_snapshot(w1, 'video', 'instagram-reels-video')
        self.assertEqual(snap.get('captionsMode'), 'burned')

        # Com 'clean' salvo -> congela 'clean'
        studio.save_work({'workId': w1, 'captionsMode': 'clean'})
        snap_clean, _ = studio.queue._build_frozen_snapshot(w1, 'video', 'instagram-reels-video')
        self.assertEqual(snap_clean.get('captionsMode'), 'clean')

        # Valor invalido nao contamina o snapshot
        studio.save_work({'workId': w1, 'captionsMode': 'burned'})
        snap_burned, _ = studio.queue._build_frozen_snapshot(w1, 'video', 'instagram-reels-video')
        self.assertEqual(snap_burned.get('captionsMode'), 'burned')


class PreflightBashTest(unittest.TestCase):
    """I-015: o pre-voo do HyperFrames tem de acusar a ausencia de bash."""

    def _queue(self, tmp_root):
        st = video_studio.Studio(ROOT, 0, auto_start_queue=False)
        st.queue = studio_queue.StudioQueue(
            st, auto_start=False, db_path=os.path.join(tmp_root, 'preflight-bash.sqlite')
        )
        return st

    def test_bloqueia_hyperframes_sem_bash(self):
        tmp_root = tempfile.mkdtemp(prefix='t_preflight_bash_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        st = self._queue(tmp_root)
        try:
            with mock.patch.object(studio_queue.render_hyperframes, 'bash_check',
                                   return_value=(False, 'bash do Git ausente: teste')):
                checks, blockers, _, _ = st.queue._preflight_environment({'items': []}, 'hyperframes')
            by_id = {c['id']: c for c in checks}
            self.assertIn('env:bash', by_id)
            self.assertEqual(by_id['env:bash']['status'], 'failed')
            self.assertIn('ENV_MISSING_BASH', [b['code'] for b in blockers])
        finally:
            st.close()
            shutil.rmtree(tmp_root, ignore_errors=True)

    def test_passa_hyperframes_com_bash(self):
        tmp_root = tempfile.mkdtemp(prefix='t_preflight_bash_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        st = self._queue(tmp_root)
        try:
            with mock.patch.object(studio_queue.render_hyperframes, 'bash_check',
                                   return_value=(True, 'bash disponivel: C:/fake/bash.exe')):
                checks, blockers, _, _ = st.queue._preflight_environment({'items': []}, 'hyperframes')
            by_id = {c['id']: c for c in checks}
            self.assertEqual(by_id['env:bash']['status'], 'passed')
            self.assertNotIn('ENV_MISSING_BASH', [b['code'] for b in blockers])
        finally:
            st.close()
            shutil.rmtree(tmp_root, ignore_errors=True)


if __name__ == '__main__':
    unittest.main()

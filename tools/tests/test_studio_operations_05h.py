"""Operacoes profissionais (HF-FIRST-05H): versoes, biblioteca, comparacao e pre-render.

Trabalhos sinteticos locais; nenhuma chamada de IA e nenhum render real.
"""

import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import studio_queue
import video_studio


class Operations05HTest(unittest.TestCase):
    def setUp(self):
        self.tmp_root = tempfile.mkdtemp(prefix='t_ops05h_', dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.work_ids = []
        self.project_files = []
        self.studio = video_studio.Studio(ROOT, 0, auto_start_queue=False)
        self.studio.queue = studio_queue.StudioQueue(
            self.studio, auto_start=False, db_path=os.path.join(self.tmp_root, 'queue.sqlite'))

    def tearDown(self):
        try:
            self.studio.close()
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

    def _seed(self, work_id, name):
        self.work_ids.append(work_id)
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', work_id), ignore_errors=True)
        proj_res = self.studio.create_project({
            'schemaVersion': 1, 'id': f'ops-{work_id}', 'name': f'Projeto {work_id}',
            'locale': 'pt-BR', 'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao',
            'assetRoot': f'.workspace/studio/works/{work_id}/media',
            'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
            'outputProfiles': ['instagram-reels-video', 'instagram-feed-image-square'],
        })
        project = proj_res['path']
        self.project_files.append(self.studio.confine(project))
        opened = self.studio.create_work({
            'id': work_id, 'name': name, 'project': project, 'template': 'marca-salao',
        })
        work = opened['work']
        clip_rel = f"{work['paths']['mediaDir']}/clip-1.mp4"
        clip_abs = self.studio.confine(clip_rel)
        os.makedirs(os.path.dirname(clip_abs), exist_ok=True)
        with open(clip_abs, 'wb') as fh:
            fh.write(b'fake-synthetic-mp4')
        vreq = json.loads(json.dumps(opened['videoRequest']))
        vreq['media'] = [{'id': 'clip-1', 'type': 'video', 'path': clip_rel,
                          'origin': 'synthetic', 'license': 'owned-synthetic'}]
        if vreq.get('scenes'):
            vreq['scenes'][0]['mediaId'] = 'clip-1'
            vreq['scenes'][0]['durationMs'] = 1500
        vreq['profiles'] = ['instagram-reels-video']
        self.studio.save_work({'workId': work_id, 'videoRequest': vreq, 'captionsMode': 'clean'})
        return work_id, vreq

    def test_versions_snapshot_and_restore_as_new(self):
        wid, vreq1 = self._seed(f'ops-ver-{os.getpid()}', 'Versoes')
        current = self.studio.open_work_light(wid)
        v_first = int(current.get('workVersion', 0))
        vreq2 = json.loads(json.dumps(vreq1))
        vreq2['scenes'][0]['durationMs'] = 2222
        self.studio.save_work({
            'workId': wid, 'videoRequest': vreq2,
            'baseVersion': v_first, 'baseUpdatedAt': current.get('updatedAt'),
        })
        versions = self.studio.list_work_versions(wid)['versions']
        self.assertTrue(any(v['version'] == v_first for v in versions), versions)
        restored = self.studio.restore_work_version({'workId': wid, 'version': v_first})
        self.assertEqual(restored['restoredFromVersion'], v_first)
        self.assertGreater(int(restored['work']['workVersion']), v_first + 1)
        reopened = self.studio.open_work(wid)
        self.assertEqual(reopened['videoRequest']['scenes'][0]['durationMs'], 1500)

    def test_library_filters(self):
        wid_a, _ = self._seed(f'ops-lib-a-{os.getpid()}', 'Almanaque Azul')
        wid_b, _ = self._seed(f'ops-lib-b-{os.getpid()}', 'Boletim Verde')
        by_q = [w['id'] for w in self.studio.list_works({'q': 'almanaque'})]
        self.assertIn(wid_a, by_q)
        self.assertNotIn(wid_b, by_q)
        by_none = [w['id'] for w in self.studio.list_works({'q': 'termo-que-nao-existe-xyz'})]
        self.assertEqual(by_none, [])

    def test_evaluation_and_compare(self):
        wid_a, _ = self._seed(f'ops-cmp-a-{os.getpid()}', 'Candidata A')
        wid_b, _ = self._seed(f'ops-cmp-b-{os.getpid()}', 'Candidata B')
        saved = self.studio.save_work_evaluation({
            'workId': wid_a,
            'evaluation': {'preferred': True, 'scores': {'legibilidade': 4}, 'notes': 'preferida no lab'},
        })
        self.assertTrue(saved['evaluation']['preferred'])
        with self.assertRaises(ValueError):
            self.studio.save_work_evaluation({
                'workId': wid_a, 'evaluation': {'scores': {'legibilidade': 9}}})
        compared = self.studio.compare_works([wid_a, wid_b, 'nao-existe-xyz'])
        self.assertFalse(compared['evaluationIsCommercialApproval'])
        self.assertEqual(len(compared['candidates']), 3)
        self.assertFalse(compared['candidates'][2]['found'])
        self.assertTrue(compared['candidates'][0]['evaluation']['preferred'])
        self.assertIn('delivery', compared['candidates'][0])
        self.assertFalse(compared['candidates'][0]['delivery']['hasDelivery'])
        self.assertFalse(compared['crossTenant'])

    def test_preflight_check_clean_work(self):
        wid, _ = self._seed(f'ops-pre-{os.getpid()}', 'Preflight')
        result = self.studio.preflight_check(wid)
        codes = {item['code']: item['status'] for item in result['items']}
        self.assertEqual(codes.get('scenes'), 'APROVADO')
        self.assertEqual(codes.get('media'), 'APROVADO')
        self.assertEqual(codes.get('captions'), 'APROVADO')
        self.assertIn(result['status'], ('APROVADO', 'ATENCAO'))

    def _edit_work_json(self, wid, **changes):
        import video_studio as _vs
        paths = self.studio.work_paths(wid)
        work_abs = self.studio.confine_workspace(paths['workFile'])
        with open(work_abs, 'r', encoding='utf-8') as fh:
            doc = json.load(fh)
        original = json.loads(json.dumps(doc))
        doc.update(changes)
        _vs.atomic_write_json(work_abs, doc)
        return original

    def _restore_work_json(self, wid, original):
        import video_studio as _vs
        paths = self.studio.work_paths(wid)
        _vs.atomic_write_json(self.studio.confine_workspace(paths['workFile']), original)

    def test_compare_tenant_resolution_and_refusals(self):
        wid_a, _ = self._seed(f'ops-tenant-a-{os.getpid()}', 'Tenant A')
        wid_b, _ = self._seed(f'ops-tenant-b-{os.getpid()}', 'Tenant B')
        # mesmo tenant valido: nao recusa
        compared = self.studio.compare_works([wid_a, wid_b])
        self.assertFalse(compared['comparisonRefused'])
        # tenant diferente explicito: recusa sem revelar entrega/avaliacao
        original_b = self._edit_work_json(wid_b, tenantId='multitrack-hub')
        compared = self.studio.compare_works([wid_a, wid_b])
        self.assertTrue(compared['crossTenant'])
        self.assertTrue(compared['comparisonRefused'])
        self.assertIsNone(compared['candidates'][1]['delivery']['narration'])
        self._restore_work_json(wid_b, original_b)
        # legado resolvivel pelo projeto (brandTheme): tenantId vazio resolve
        original_b = self._edit_work_json(wid_b, tenantId='')
        compared = self.studio.compare_works([wid_a, wid_b])
        self.assertFalse(compared['tenantUnconfirmed'], compared)
        self.assertFalse(compared['comparisonRefused'])
        # legado sem resolucao segura: recusa por tenant nao confirmado
        self._restore_work_json(wid_b, original_b)
        original_b = self._edit_work_json(wid_b, tenantId='', project='nao-existe.project.json')
        compared = self.studio.compare_works([wid_a, wid_b])
        self.assertTrue(compared['tenantUnconfirmed'])
        self.assertTrue(compared['comparisonRefused'])
        self._restore_work_json(wid_b, original_b)
        # tenant vazio no primeiro candidato tambem recusa
        original_a = self._edit_work_json(wid_a, tenantId='', project='nao-existe.project.json')
        compared = self.studio.compare_works([wid_a, wid_b])
        self.assertTrue(compared['tenantUnconfirmed'])
        self._restore_work_json(wid_a, original_a)

    def test_compare_delivery_hash_required_and_missing_file(self):
        wid, _ = self._seed(f'ops-deliv-{os.getpid()}', 'Entrega fixture')
        import hashlib as _hl
        work = self.studio.open_work_light(wid)
        rel_dir = f".workspace/studio/works/{wid}/deliveries/hyperframes/instagram-reels-video"
        dir_abs = self.studio.confine_workspace(rel_dir)
        os.makedirs(dir_abs, exist_ok=True)
        video_abs = os.path.join(dir_abs, 'fixture.mp4')
        with open(video_abs, 'wb') as fh:
            fh.write(b'fake-fixture-mp4')
        video_rel = f'{rel_dir}/fixture.mp4'
        manifest_path = os.path.join(dir_abs, 'delivery-manifest.json')

        def _write_manifest(video_entry):
            doc = {'profileId': 'instagram-reels-video',
                   'artifacts': {'video': video_entry}}
            with open(manifest_path, 'w', encoding='utf-8') as fh:
                json.dump(doc, fh)

        # sem sha256: nao reproduzivel e endpoint recusa
        _write_manifest({'path': video_rel})
        info = self.studio.compare_delivery_info(work)
        self.assertTrue(info['hasDelivery'])
        self.assertFalse(info['videoReady'])
        with self.assertRaises(ValueError):
            self.studio.verified_compare_video_path(wid)
        # sha divergente: recusa
        _write_manifest({'path': video_rel, 'sha256': '0' * 64})
        with self.assertRaises(ValueError):
            self.studio.verified_compare_video_path(wid)
        # sha correto: serve o caminho confinado
        _write_manifest({'path': video_rel, 'sha256': _hl.sha256(b'fake-fixture-mp4').hexdigest()})
        self.assertEqual(self.studio.verified_compare_video_path(wid), video_abs)
        # arquivo ausente: estado distinto
        os.remove(video_abs)
        info = self.studio.compare_delivery_info(work)
        self.assertTrue(info['artifactMissing'])
        self.assertFalse(info['hasDelivery'])
        with self.assertRaises(ValueError):
            self.studio.verified_compare_video_path(wid)

    def test_concurrent_save_conflict_no_silent_overwrite(self):
        wid, vreq = self._seed(f'ops-conc-{os.getpid()}', 'Concorrencia')
        current = self.studio.open_work_light(wid)
        base_version = current.get('workVersion', 0)
        first = json.loads(json.dumps(vreq))
        first['scenes'][0]['durationMs'] = 1800
        self.studio.save_work({'workId': wid, 'videoRequest': first,
                               'baseVersion': base_version, 'baseUpdatedAt': current.get('updatedAt')})
        second = json.loads(json.dumps(vreq))
        second['scenes'][0]['durationMs'] = 1900
        with self.assertRaises(Exception):
            self.studio.save_work({'workId': wid, 'videoRequest': second,
                                   'baseVersion': base_version, 'baseUpdatedAt': current.get('updatedAt')})
        reopened = self.studio.open_work(wid)
        self.assertEqual(reopened['videoRequest']['scenes'][0]['durationMs'], 1800)

    def test_health_center_local_only(self):
        result = self.studio.health_center()
        codes = {c['code'] for c in result['checks']}
        self.assertTrue({'readiness', 'hyperframes', 'ai-policy', 'queue', 'works'} <= codes, codes)
        self.assertIn(result['status'], ('ok', 'atencao', 'erro'))

    def test_preflight_missing_media_blocks(self):
        wid, _ = self._seed(f'ops-pre2-{os.getpid()}', 'Preflight Falho')
        work = self.studio.open_work_light(wid)
        media_abs = self.studio.confine(f".workspace/studio/works/{wid}/media/clip-1.mp4")
        os.remove(media_abs)
        result = self.studio.preflight_check(wid)
        codes = {item['code']: item['status'] for item in result['items']}
        self.assertEqual(codes.get('media'), 'BLOQUEADO')
        self.assertEqual(result['status'], 'BLOQUEADO')


if __name__ == '__main__':
    unittest.main()

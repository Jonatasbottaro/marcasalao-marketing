"""Testes de consistencia entre motor declarado e fila/exportacao (R4.2 Fase M, secao 17).

Nada aqui renderiza midia, sobe servidor ou chama a CLI da platform: o catalogo de perfis e
stubado (``_listing``) porque ``Studio.list_profiles`` invoca ``platform/dist``. O contrato real
de allowlist e de execucao continua em ``tools/tests/test_studio_queue.py`` (faixa render) e em
``tools/ci_studio_preset_reopen_proof.py``. As cinco provas de M.3 sao cobertas assim:

  selecao  -> test_02 (o plano resolve o motor do modelo e bloqueia a modalidade alheia)
  trabalho -> test_03/test_04 (a modalidade define o motor em trabalho comum; a associacao sobrevive)
  reabertura -> test_05 (reabrir nao altera o motor nem o snapshot congelado)
  exportacao -> test_06/test_07 (a fila recusa modalidade alheia ao modelo e so invoca a ferramenta do motor)
  manifesto -> test_08/test_09 (promocao exige que o manifesto declare o motor congelado)
"""

import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import render_local
import studio_queue
import video_studio


PROFILE_FIELDS = {
    'instagram-reels-video': {'mediaKind': 'video', 'aspectRatio': '9:16', 'name': 'Reels'},
    'youtube-video-horizontal': {'mediaKind': 'video', 'aspectRatio': '16:9', 'name': 'YouTube'},
    'instagram-feed-image-portrait': {'mediaKind': 'image', 'aspectRatio': '4:5', 'name': 'Feed'},
}


def _listing():
    """Catalogo deterministico: os tres destinos locais ficam 'allowed' sem depender da platform."""
    profiles = []
    for pid, meta in PROFILE_FIELDS.items():
        profiles.append({
            'id': pid,
            'name': meta['name'],
            'mediaKind': meta['mediaKind'],
            'aspectRatio': meta['aspectRatio'],
            'availability': 'allowed',
            'localExport': {
                'video': {'supported': meta['mediaKind'] == 'video'},
                'carousel': {'supported': meta['mediaKind'] == 'image'},
                'motion': {'supported': pid == 'instagram-reels-video'},
            },
            'localExportVideo': meta['mediaKind'] == 'video',
            'localExportCarousel': meta['mediaKind'] == 'image',
            'localExportMotion': pid == 'instagram-reels-video',
            'compatibleModules': (['video', 'motion'] if pid == 'instagram-reels-video'
                                  else ['video'] if meta['mediaKind'] == 'video' else ['carousel']),
        })
    return {'profiles': profiles, 'compatibleProfiles': profiles, 'project': {'outputProfiles': [
        p['id'] for p in profiles]}}


class EngineConsistencyTest(unittest.TestCase):
    def setUp(self):
        self.tmp_root = tempfile.mkdtemp(prefix='t_studio_engine_',
                                         dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.work_ids = []
        self.project_files = []
        self.studios = []
        patcher = mock.patch.object(video_studio.Studio, 'list_profiles',
                                    side_effect=lambda *a, **k: _listing())
        patcher.start()
        self.addCleanup(patcher.stop)
        # addCleanup roda em LIFO: primeiro fecha o Studio, depois limpa a arvore de runtime.
        for cleanup in (self._remove_tmp, self._remove_works, self._close_studios):
            self.addCleanup(cleanup)

    def _close_studios(self):
        for st in self.studios:
            try:
                st.close()
            except Exception:
                pass

    def _remove_tmp(self):
        shutil.rmtree(self.tmp_root, ignore_errors=True)

    def _remove_works(self):
        """O Studio cria em .workspace/studio/, nao no tmp_root: sem isto a suíte acumula lixo."""
        for wid in self.work_ids:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid),
                          ignore_errors=True)
        for pfile in self.project_files:
            if os.path.exists(pfile):
                try:
                    os.remove(pfile)
                except OSError:
                    pass

    def _studio(self):
        st = video_studio.Studio(ROOT, 0, auto_start_queue=False)
        st.queue = studio_queue.StudioQueue(st, auto_start=False,
                                            db_path=os.path.join(self.tmp_root, 'queue.sqlite'))
        self.studios.append(st)
        return st

    def _work(self, studio, work_id, renderer=None, template='marca-salao', preset_engine=None):
        """Cria projeto + trabalho com motor explicito e rascunhos salvos (sem renderizar).

        `preset_engine` simula o que a camada de modelos comerciais grava no trabalho criado a
        partir de um preset (``work['renderer']`` + ``work['preset']['engine']``).
        """
        self.work_ids.append(work_id)
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', work_id), ignore_errors=True)
        self.project_files.append(os.path.join(ROOT, '.workspace', 'studio', 'projects',
                                               f'eng-{work_id}.project.json'))
        brand = 'marca-salao' if template == 'marca-salao' else 'multitrack-hub'
        proj_res = studio.create_project({
            'schemaVersion': 1,
            'id': f'eng-{work_id}',
            'name': f'Projeto {work_id}',
            'locale': 'pt-BR',
            'timezone': 'America/Sao_Paulo',
            'brandTheme': brand,
            'assetRoot': f'.workspace/studio/works/{work_id}/media',
            'contentPolicies': {
                'requireApprovedBriefing': True,
                'requireApprovedScript': True,
                'prohibitPersonalData': True,
                'requireFunctionalEvidence': True,
            },
            'outputProfiles': list(PROFILE_FIELDS),
        })
        payload = {'id': work_id, 'name': f'Trabalho {work_id}', 'project': proj_res['path'],
                   'template': template}
        if renderer is not None:
            payload['renderer'] = renderer
        opened = studio.create_work(payload)
        work = opened['work']
        clip_rel = f"{work['paths']['mediaDir']}/clip-1.mp4"
        clip_abs = studio.confine(clip_rel)
        os.makedirs(os.path.dirname(clip_abs), exist_ok=True)
        with open(render_local.fs_path(clip_abs), 'wb') as handle:
            handle.write(b'synthetic-bytes-' + work_id.encode('utf-8'))
        vreq = json.loads(json.dumps(opened['videoRequest']))
        vreq['media'] = list(vreq.get('media') or []) + [
            {'id': 'clip-1', 'type': 'video', 'path': clip_rel,
             'origin': 'synthetic-demo', 'license': 'owned-synthetic'}]
        vreq['profiles'] = ['instagram-reels-video', 'youtube-video-horizontal']
        creq = json.loads(json.dumps(opened['carouselRequest']))
        creq['profile'] = 'instagram-feed-image-portrait'
        studio.save_work({'workId': work_id, 'videoRequest': vreq, 'carouselRequest': creq,
                          'motionPlan': json.loads(json.dumps(opened['motionPlan']))})
        if preset_engine:
            work_abs = studio.confine_workspace(studio.work_paths(work_id)['workFile'])
            with open(render_local.fs_path(work_abs), 'r', encoding='utf-8') as handle:
                doc = json.load(handle)
            doc['renderer'] = {'adapter': preset_engine}
            doc['preset'] = {'presetId': 'pc-agenda-por-profissional',
                             'engine': {'renderer': preset_engine, 'pinnedVersion': '0.1.1'}}
            with open(render_local.fs_path(work_abs), 'w', encoding='utf-8', newline='\n') as handle:
                json.dump(doc, handle, ensure_ascii=False)
        return studio.open_work(work_id)

    def _option(self, plan, wid, modality, pid):
        for work in plan['works']:
            if work['workId'] != wid:
                continue
            for opt in work['options']:
                if opt['modality'] == modality and opt['profileId'] == pid:
                    return opt
        return None

    # ---- M.1: motor declarado e resolvido na selecao --------------------------------------
    def test_01_a_normalizacao_preserva_a_escolha_explicita_do_motor(self):
        self.assertEqual(
            video_studio._normalize_renderer_config({'adapter': 'hyperframes'}, 'ffmpeg')['adapter'],
            'hyperframes', 'a escolha explicita do preset nao pode ser substituida pelo legado')
        self.assertEqual(video_studio._normalize_renderer_config(None, 'hyperframes')['adapter'],
                         'hyperframes')
        self.assertEqual(studio_queue.declared_renderer({}), 'ffmpeg',
                         'trabalho legado sem renderer declara o motor que sempre usou')
        self.assertEqual(studio_queue.declared_renderer({'renderer': {'adapter': 'HyperFrames'}}),
                         'hyperframes')

    def test_02_o_plano_resolve_o_motor_do_modelo_e_expoe_o_bloqueio(self):
        studio = self._studio()
        wid = f'eng-plan-{os.getpid()}'
        self._work(studio, wid, preset_engine='hyperframes')
        plan = studio.queue.plan_batch([wid])
        entry = plan['works'][0]
        self.assertEqual(entry['renderer'], 'hyperframes')
        self.assertTrue(entry['presetBound'])
        video_opt = self._option(plan, wid, 'video', 'youtube-video-horizontal')
        self.assertIsNotNone(video_opt, 'a modalidade alheia continua visivel, nao some do plano')
        self.assertFalse(video_opt['available'])
        self.assertIn('HyperFrames', video_opt['unavailableReason'])
        motion_opt = self._option(plan, wid, 'motion', 'instagram-reels-video')
        self.assertFalse(motion_opt['available'])
        self.assertIn('motor', motion_opt['unavailableReason'])
        hf_opt = self._option(plan, wid, 'hyperframes', 'youtube-video-horizontal')
        self.assertIsNotNone(hf_opt, 'o motor do modelo precisa oferecer a propria modalidade')
        carousel_opt = self._option(plan, wid, 'carousel', 'instagram-feed-image-portrait')
        self.assertTrue(carousel_opt['available'], 'carrossel nao e composicao de video')

    def test_03_em_trabalho_comum_a_modalidade_define_o_motor_sem_bloqueio(self):
        studio = self._studio()
        wid = f'eng-common-{os.getpid()}'
        self._work(studio, wid, renderer={'adapter': 'hyperframes'})
        plan = studio.queue.plan_batch([wid])
        entry = plan['works'][0]
        self.assertFalse(entry['presetBound'])
        video_opt = self._option(plan, wid, 'video', 'youtube-video-horizontal')
        self.assertTrue(video_opt['available'],
                        'sem modelo comercial o operador escolhe o destino na fila')
        snap, _ = studio.queue._build_frozen_snapshot(wid, 'video', 'youtube-video-horizontal')
        self.assertEqual(snap['renderer']['adapter'], 'ffmpeg',
                         'a fila congela o motor que de fato vai produzir a peca')

    def test_04_o_trabalho_preserva_a_associacao_com_o_motor(self):
        studio = self._studio()
        wid = f'eng-keep-{os.getpid()}'
        opened = self._work(studio, wid, preset_engine='hyperframes')
        self.assertEqual(opened['work']['renderer']['adapter'], 'hyperframes')
        self.assertEqual(opened['work']['preset']['engine']['renderer'], 'hyperframes')
        studio.save_work({'workId': wid, 'briefing': {'objetivo': 'provar M.3'}})
        again = studio.open_work(wid)['work']
        self.assertEqual(studio_queue.declared_renderer(again), 'hyperframes',
                         'salvar outro campo nao pode reescrever o motor nem descolar o preset')
        self.assertEqual(again['preset']['engine']['renderer'], 'hyperframes')

    def test_05_a_reabertura_nao_altera_o_motor_nem_o_snapshot(self):
        studio = self._studio()
        wid = f'eng-reopen-{os.getpid()}'
        self._work(studio, wid, preset_engine='hyperframes')
        first = studio.open_work(wid)
        second = studio.open_work(wid)
        self.assertEqual(first['work']['renderer'], second['work']['renderer'])
        snap_a, sha_a = studio.queue._build_frozen_snapshot(wid, 'hyperframes',
                                                            'youtube-video-horizontal')
        snap_b, sha_b = studio.queue._build_frozen_snapshot(wid, 'hyperframes',
                                                            'youtube-video-horizontal')
        self.assertEqual(sha_a, sha_b, 'reabrir o trabalho nao pode alterar a foto congelada')
        self.assertEqual(snap_a['renderer']['adapter'], 'hyperframes')
        self.assertEqual(snap_a['captionsMode'], 'clean', 'HyperFrames segue VIDEO CLEAN')

    # ---- M.2: nenhum fallback silencioso ---------------------------------------------------
    def test_06_a_fila_recusa_modalidade_de_outro_motor_para_o_modelo(self):
        studio = self._studio()
        wid = f'eng-hf-{os.getpid()}'
        self._work(studio, wid, preset_engine='hyperframes')
        with self.assertRaises(ValueError) as ctx:
            studio.queue._build_frozen_snapshot(wid, 'video', 'youtube-video-horizontal')
        self.assertIn('declara o motor HyperFrames', str(ctx.exception))
        self.assertIn('Enfileire a modalidade HyperFrames', str(ctx.exception))
        with self.assertRaises(ValueError) as batch:
            studio.queue.enqueue_batch([{'workId': wid, 'modality': 'video',
                                         'profileId': 'youtube-video-horizontal'}])
        self.assertIn('HyperFrames', str(batch.exception))
        ok, ok_sha = studio.queue._build_frozen_snapshot(wid, 'hyperframes',
                                                         'youtube-video-horizontal')
        self.assertTrue(ok_sha)
        self.assertEqual(ok['renderer']['adapter'], 'hyperframes')

    def test_07_a_fila_congela_o_motor_e_a_ferramenta_correspondente(self):
        studio = self._studio()
        wid = f'eng-snap-{os.getpid()}'
        self._work(studio, wid, renderer={'adapter': 'ffmpeg'})
        video_snap, _ = studio.queue._build_frozen_snapshot(wid, 'video', 'youtube-video-horizontal')
        self.assertEqual(video_snap['renderer'], {'adapter': 'ffmpeg'})
        self.assertEqual(studio_queue.export_tool_for_modality('video'), 'produce_video.py')
        self.assertEqual(studio_queue.MODALITY_RENDERERS[video_snap['modality']], 'ffmpeg')
        carousel_snap, _ = studio.queue._build_frozen_snapshot(
            wid, 'carousel', 'instagram-feed-image-portrait')
        self.assertNotIn('renderer', carousel_snap, 'carrossel nao produz composicao de video')
        self.assertEqual(studio_queue.export_tool_for_modality('carousel'), 'produce_carousel.py')
        self.assertEqual(studio_queue.export_tool_for_modality('hyperframes'),
                         'render_hyperframes.py')
        self.assertIsNone(studio_queue.renderer_promotion_conflict(carousel_snap, {}),
                          'o guard nao pode barrar entregas que nao tem motor de video')

    # ---- M.3: o manifesto informa o motor efetivamente usado -------------------------------
    def _attempt_rows(self, studio, wid, snapshot, snap_sha, output_rel):
        item_row = {
            'item_id': 'item-1', 'batch_id': 'batch-1', 'work_id': wid, 'modality': 'hyperframes',
            'profile_id': 'youtube-video-horizontal', 'output_dir': output_rel,
            'snapshot_json': json.dumps(snapshot), 'snapshot_sha256': snap_sha,
            'last_attempt_id': 'atp-1',
        }
        attempt_row = {'attempt_id': 'atp-1', 'fence_path': None, 'pid': None,
                       'staging_dir': self.tmp_root}
        return item_row, attempt_row

    def _manifest(self, studio, output_rel, profile_id, body):
        target = studio.confine_workspace(os.path.join(output_rel, profile_id))
        os.makedirs(render_local.fs_path(target), exist_ok=True)
        path = os.path.join(target, 'delivery-manifest.json')
        with open(render_local.fs_path(path), 'w', encoding='utf-8', newline='\n') as handle:
            json.dump(body, handle, ensure_ascii=False)
        return path

    def test_08_a_promocao_exige_manifesto_do_motor_congelado(self):
        studio = self._studio()
        wid = f'eng-promo-{os.getpid()}'
        self._work(studio, wid, renderer={'adapter': 'hyperframes'})
        snap, snap_sha = studio.queue._build_frozen_snapshot(wid, 'hyperframes',
                                                            'youtube-video-horizontal')
        output_rel = snap['outputDir']
        item_row, attempt_row = self._attempt_rows(studio, wid, snap, snap_sha, output_rel)

        # Entrega produzida pelo adaptador local (o fallback da R4) nunca e promovida como nativa.
        self._manifest(studio, output_rel, 'youtube-video-horizontal', {
            'schemaVersion': 1, 'adapter': 'local-pipeline-render', 'attemptId': 'atp-1',
            'captionsMode': 'clean', 'artifacts': {}})
        self.assertIsNone(studio.queue._verify_attempt_promotion(item_row, attempt_row))
        reason = studio.queue._promotion_refusal_reason(item_row, attempt_row)
        self.assertEqual(reason[0], 'RENDERER_MISMATCH')
        self.assertIn('hyperframes', reason[1])

        # Manifesto do proprio motor: o guard de motor passa e a recusa volta a ser a generica.
        self._manifest(studio, output_rel, 'youtube-video-horizontal', {
            'schemaVersion': 1, 'renderer': {'adapter': 'hyperframes', 'engine': 'hyperframes'},
            'attemptId': 'atp-1', 'captionsMode': 'clean', 'artifacts': {}})
        self.assertIsNone(studio.queue._verify_attempt_promotion(item_row, attempt_row),
                          'artefatos ausentes ainda bloqueiam a promocao')
        self.assertIsNone(studio.queue._promotion_refusal_reason(item_row, attempt_row),
                          'o motor declarado no manifesto bate com o snapshot')

    def test_09_as_duas_formas_reais_de_manifesto_declaram_o_motor(self):
        # tools/render_hyperframes.py:321 grava renderer.adapter; tools/render_pipeline.py:887 grava
        # adapter no topo do documento. Os dois sao reconhecidos, e nada vazio passa em branco.
        hf_manifest = {'renderer': {'adapter': 'hyperframes', 'engine': 'hyperframes'}}
        pipeline_manifest = {'adapter': 'local-pipeline-render'}
        self.assertEqual(studio_queue.manifest_renderer(hf_manifest), 'hyperframes')
        self.assertEqual(studio_queue.manifest_renderer(pipeline_manifest), 'local-pipeline-render')
        self.assertEqual(studio_queue.MANIFEST_RENDERERS['hyperframes'], 'hyperframes')
        self.assertEqual(studio_queue.MANIFEST_RENDERERS['ffmpeg'], 'local-pipeline-render')
        self.assertIsNone(studio_queue.renderer_promotion_conflict(
            {'renderer': {'adapter': 'ffmpeg'}}, pipeline_manifest))
        self.assertIsNone(studio_queue.renderer_promotion_conflict(
            {'renderer': {'adapter': 'hyperframes'}}, hf_manifest))
        conflict = studio_queue.renderer_promotion_conflict(
            {'renderer': {'adapter': 'hyperframes'}}, pipeline_manifest)
        self.assertIn('snapshot congela', conflict)
        self.assertIn("'hyperframes'", conflict)
        silent = studio_queue.renderer_promotion_conflict(
            {'renderer': {'adapter': 'hyperframes'}}, {'attemptId': 'atp-1'})
        self.assertIn('nao declara motor', silent)
        self.assertIsNone(studio_queue.renderer_promotion_conflict(
            {'renderer': {'adapter': 'motor-desconhecido'}}, {}),
            'motor fora da tabela nao gera recusa inventada; a selecao ja barrou na entrada')

    def test_10_as_mensagens_de_recusa_distinguem_os_dois_lados(self):
        to_video = studio_queue.renderer_modality_conflict('w1', 'video', 'hyperframes')
        to_hf = studio_queue.renderer_modality_conflict('w1', 'hyperframes', 'ffmpeg')
        self.assertIn('Enfileire a modalidade HyperFrames', to_video)
        self.assertIn('Escolha o motor no trabalho', to_hf)
        self.assertIsNone(studio_queue.renderer_modality_conflict('w1', 'carousel', 'hyperframes'),
                          'carrossel nao tem motor de video para conflitar')
        self.assertIsNone(studio_queue.renderer_modality_conflict('w1', 'motion', 'ffmpeg'))
        self.assertTrue(callable(studio_queue.StudioQueue._promotion_refusal_reason))


if __name__ == '__main__':
    unittest.main()

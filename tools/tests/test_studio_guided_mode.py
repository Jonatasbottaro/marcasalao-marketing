"""Testes do contrato de modo de producao do trabalho (HF-FIRST-01B).

Cobre o campo productionMode: default compativel ('advanced') para trabalhos
antigos e criados sem o campo, persistencia de 'guided' na criacao/salvamento/
reabertura, rejeicao de valor invalido e do modo criativo IA sem LLM habilitado
pelas variaveis STUDIO_LLM_*, e isolamento entre projetos/marcas. Nada aqui
renderiza midia nem sobe servidor; o catalogo de perfis e stubado como em
test_studio_engine_consistency.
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

import llm_adapter
import studio_queue
import video_studio

PROFILE_FIELDS = {
    'instagram-reels-video': {'mediaKind': 'video', 'aspectRatio': '9:16', 'name': 'Reels'},
    'instagram-feed-image-square': {'mediaKind': 'image', 'aspectRatio': '1:1', 'name': 'Feed'},
}


def _listing():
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
                'motion': {'supported': meta['mediaKind'] == 'video'},
            },
            'localExportVideo': meta['mediaKind'] == 'video',
            'localExportCarousel': meta['mediaKind'] == 'image',
            'localExportMotion': meta['mediaKind'] == 'video',
            'compatibleModules': (['video', 'motion'] if meta['mediaKind'] == 'video' else ['carousel']),
        })
    return {'profiles': profiles, 'compatibleProfiles': profiles,
            'project': {'outputProfiles': [p['id'] for p in profiles]}}


class GuidedModeTest(unittest.TestCase):
    def setUp(self):
        self.tmp_root = tempfile.mkdtemp(prefix='t_studio_guided_',
                                         dir=os.path.join(ROOT, '.workspace', 'tmp'))
        self.work_ids = []
        self.project_files = []
        self.studios = []
        patcher = mock.patch.object(video_studio.Studio, 'list_profiles',
                                    side_effect=lambda *a, **k: _listing())
        patcher.start()
        self.addCleanup(patcher.stop)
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

    def _create(self, studio, work_id, brand='marca-salao', **extra):
        self.work_ids.append(work_id)
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', work_id),
                      ignore_errors=True)
        proj_id = f'guided-{work_id}'
        self.project_files.append(os.path.join(
            ROOT, '.workspace', 'studio', 'projects', f'{proj_id}.project.json'))
        proj_res = studio.create_project({
            'schemaVersion': 1,
            'id': proj_id,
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
        payload = {'id': work_id, 'name': f'Trabalho {work_id}',
                   'project': proj_res['path'], 'template': 'blank'}
        payload.update(extra)
        return studio.create_work(payload)

    def test_01_default_avancado_para_compatibilidade(self):
        studio = self._studio()
        opened = self._create(studio, f'guiado-default-{os.getpid()}')
        self.assertEqual(opened['work']['productionMode'], 'advanced')
        reopened = studio.open_work(opened['work']['id'])
        self.assertEqual(reopened['work']['productionMode'], 'advanced')

    def test_02_guided_persiste_cria_salva_e_reabre(self):
        studio = self._studio()
        wid = f'guiado-01-{os.getpid()}'
        opened = self._create(studio, wid, productionMode='guided')
        self.assertEqual(opened['work']['productionMode'], 'guided')
        # salvar sem o campo preserva o modo
        studio.save_work({'workId': wid, 'name': 'Guiado renomeado'})
        self.assertEqual(studio.open_work(wid)['work']['productionMode'], 'guided')
        listed = {w['id']: w for w in studio.list_works()}
        self.assertEqual(listed[wid]['productionMode'], 'guided')
        # mudar explicitamente troca e persiste
        studio.save_work({'workId': wid, 'productionMode': 'advanced'})
        self.assertEqual(studio.open_work(wid)['work']['productionMode'], 'advanced')

    def test_03_modo_invalido_e_rejeitado(self):
        studio = self._studio()
        with self.assertRaises(ValueError) as ctx:
            self._create(studio, f'guiado-inv-{os.getpid()}', productionMode='turbo')
        self.assertIn('modo de producao invalido', str(ctx.exception))

    def test_04_ai_creative_exige_llm_habilitado(self):
        studio = self._studio()
        wid = f'guiado-ia-{os.getpid()}'
        with mock.patch.object(llm_adapter, '_env_override_defaults',
                               return_value={'enabled': False, 'endpoint': ''}):
            with self.assertRaises(ValueError) as ctx:
                self._create(studio, wid, productionMode='ai-creative')
            self.assertIn('STUDIO_LLM', str(ctx.exception))
        with mock.patch.object(llm_adapter, '_env_override_defaults',
                               return_value={'enabled': True, 'endpoint': 'http://127.0.0.1:11434/v1'}):
            opened = self._create(studio, wid + '-ok', productionMode='ai-creative')
        self.assertEqual(opened['work']['productionMode'], 'ai-creative')

    def test_05_trabalho_antigo_sem_campo_le_como_avancado(self):
        studio = self._studio()
        wid = f'guiado-old-{os.getpid()}'
        self._create(studio, wid, productionMode='guided')
        work_abs = studio.confine_workspace(f'.workspace/studio/works/{wid}/work.json')
        with open(work_abs, 'r', encoding='utf-8') as handle:
            doc = json.load(handle)
        doc.pop('productionMode', None)
        with open(work_abs, 'w', encoding='utf-8') as handle:
            json.dump(doc, handle)
        self.assertEqual(studio.open_work(wid)['work']['productionMode'], 'advanced')

    def test_06_isolamento_entre_marcas(self):
        studio = self._studio()
        w_guided = self._create(studio, f'guiado-ms-{os.getpid()}', productionMode='guided')
        w_adv = self._create(studio, f'guiado-mh-{os.getpid()}', brand='multitrack-hub')
        self.assertEqual(studio.open_work(w_guided['work']['id'])['work']['productionMode'], 'guided')
        self.assertEqual(studio.open_work(w_adv['work']['id'])['work']['productionMode'], 'advanced')


    def test_07_troca_parcial_de_modo_preserva_draft(self):
        # HF-FIRST-05: salvar so o productionMode nao toca nos drafts.
        studio = self._studio()
        wid = f'guiado-switch-{os.getpid()}'
        opened = self._create(studio, wid, productionMode='guided')
        vreq = dict(opened['videoRequest'])
        vreq['scenes'] = [{
            'id': 'cena-1', 'durationMs': 4000, 'mediaId': '', 'caption': 'Legenda integrada',
            'narration': 'Naracao integrada.', 'narrativeFunction': 'hook', 'motionIntent': 'none',
        }]
        studio.save_work({'workId': wid, 'videoRequest': vreq})
        studio.save_work({'workId': wid, 'productionMode': 'advanced'})
        reopened = studio.open_work(wid)
        self.assertEqual(reopened['work']['productionMode'], 'advanced')
        scenes = reopened['videoRequest']['scenes']
        self.assertEqual(scenes[0]['caption'], 'Legenda integrada')
        self.assertEqual(scenes[0]['id'], 'cena-1')

    def test_08_troca_para_ai_creative_sem_llm_e_rejeitada(self):
        studio = self._studio()
        wid = f'guiado-switch-ia-{os.getpid()}'
        self._create(studio, wid, productionMode='guided')
        with mock.patch.object(llm_adapter, '_env_override_defaults',
                               return_value={'enabled': False, 'endpoint': ''}):
            with self.assertRaises(ValueError):
                studio.save_work({'workId': wid, 'productionMode': 'ai-creative'})
        self.assertEqual(studio.open_work(wid)['work']['productionMode'], 'guided')


    def test_09_save_com_base_desatualizada_conflita(self):
        # HF-FIRST-05G Checkpoint H: salvamento com baseUpdatedAt defasada
        # nao sobrescreve a versao mais nova de outra sessao.
        import studio_review

        studio = self._studio()
        wid = f'guiado-versao-{os.getpid()}'
        opened = self._create(studio, wid, productionMode='guided')
        base_at = opened['work']['updatedAt']
        base_version = opened['work'].get('workVersion', 0)
        studio.save_work({'workId': wid, 'name': 'Gravado pela sessao A',
                          'baseUpdatedAt': base_at, 'baseVersion': base_version})
        with self.assertRaises(studio_review.ReviewVersionConflictError):
            studio.save_work({'workId': wid, 'name': 'Gravado pela sessao B',
                              'baseUpdatedAt': base_at, 'baseVersion': base_version})
        self.assertEqual(studio.open_work(wid)['work']['name'], 'Gravado pela sessao A')
        fresh = studio.open_work(wid)['work']
        self.assertGreater(fresh.get('workVersion', 0), base_version)
        studio.save_work({'workId': wid, 'name': 'Gravado pela sessao B',
                          'baseUpdatedAt': fresh['updatedAt'],
                          'baseVersion': fresh.get('workVersion', 0)})
        self.assertEqual(studio.open_work(wid)['work']['name'], 'Gravado pela sessao B')


if __name__ == '__main__':
    unittest.main()

"""Testes da identidade persistida e do salvamento de instancia (R4.2 Fase L).

Só funções puras da camada `studio_presets`: nada aqui sobe servidor, chama a CLI da
platform ou toca mídia. O ciclo completo pela interface HTTP fica em
`tools/ci_studio_preset_reopen_proof.py`.
"""

import os
import sys
import unittest

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import studio_presets as sp

SCENES = [{'id': 's1-abertura', 'name': 'Abertura'}, {'id': 's2-encerramento', 'name': 'Encerramento'}]
FIELDS = [
    {'id': 'hook-titulo', 'scene': 's1-abertura', 'required': True, 'editable': True},
    {'id': 'cta-encerramento', 'scene': 's2-encerramento', 'required': True, 'editable': True},
    {'id': 'marca-exibicao', 'scene': 's2-encerramento', 'required': True, 'editable': False},
]
SLOTS = [
    {'slotId': 'midia-abertura', 'scene': 's1-abertura', 'required': True},
    {'slotId': 'selo-encerramento', 'scene': 's2-encerramento', 'required': True},
]
ENTRY = {'fields': FIELDS, 'media': SLOTS, 'structure': {'scenes': SCENES}}
VALIDATION = {'valid': True, 'exitCode': 0, 'valueCount': 3}


def _work():
    return {'id': 'campanha-prova', 'tenantId': 'marca-salao', 'preset': {
        'presetId': 'pc-prova', 'revision': 0, 'history': [],
        'integrity': {'tenant': 'marca-salao'},
    }}


class StatusTest(unittest.TestCase):
    def test_codigo_de_posse_e_versao_vira_conflito(self):
        self.assertEqual(sp.http_status('PRESET_WORK_TENANT_CONFLICT'), 409)
        self.assertEqual(sp.http_status('PRESET_INSTANCE_STALE'), 409)

    def test_codigos_anteriores_nao_mudam_de_classe(self):
        self.assertEqual(sp.http_status('PRESET_LAYER_BUILD_MISSING'), 503)
        self.assertEqual(sp.http_status('PRESET_PERSISTENCE_FAILED'), 500)
        self.assertEqual(sp.http_status('PRESET_NOT_FOUND'), 404)
        self.assertEqual(sp.http_status('PRESET_INSTANCE_INVALID'), 400)
        self.assertEqual(sp.http_status('CODIGO_NOVOQUALQUER'), 400)


class StampIdentityTest(unittest.TestCase):
    def test_criacao_e_regravacao_marcam_estado_e_revisao(self):
        work = _work()
        submission = {'profiles': ['instagram-reels-video'], 'values': {'hook-titulo': 'X'},
                      'media': SLOTS}
        narration = {'scenes': [{'sceneId': 's1-abertura', 'text': 'Oi'}, {'sceneId': 's2-encerramento', 'text': ''}]}
        sp._stamp_identity(ENTRY, work, submission, narration, 'abc', VALIDATION, 'criado')
        first = dict(work['preset'])
        self.assertEqual(first['state'], 'instanciado')
        self.assertEqual(first['revision'], 1)
        self.assertEqual(first['manifestSha256'], 'abc')
        self.assertTrue(first['savedAt'])
        self.assertEqual(first['lastValidation']['by'], 'validate-preset-cli')
        self.assertEqual(first['lastValidation']['valueCount'], 3)
        self.assertEqual([h['action'] for h in first['history']], ['criado'])
        self.assertEqual(first['history'][0]['summary']['narratedScenes'], ['s1-abertura'])
        sp._stamp_identity(ENTRY, work, submission, narration, 'def', VALIDATION, 'editado')
        self.assertEqual(work['preset']['state'], 'regravado')
        self.assertEqual(work['preset']['revision'], 2)
        self.assertEqual(work['preset']['manifestSha256'], 'def')
        self.assertEqual([h['action'] for h in work['preset']['history']], ['criado', 'editado'])
        self.assertEqual([h['revision'] for h in work['preset']['history']], [1, 2])

    def test_historico_para_no_teto_e_descarta_o_mais_antigo(self):
        work = _work()
        submission = {'profiles': ['instagram-reels-video'], 'values': {}, 'media': []}
        for _ in range(sp.PRESET_HISTORY_LIMIT + 5):
            sp._stamp_identity(ENTRY, work, submission, {'scenes': []}, 'd', VALIDATION, 'editado')
        self.assertEqual(len(work['preset']['history']), sp.PRESET_HISTORY_LIMIT)
        self.assertEqual(work['preset']['revision'], sp.PRESET_HISTORY_LIMIT + 5)
        self.assertEqual(work['preset']['history'][0]['revision'], 6)


class TenantGuardTest(unittest.TestCase):
    def test_mesmo_tenant_ou_registro_sem_tenant_passam(self):
        work = _work()
        sp._work_tenant_guard(work, work['preset'])
        sp._work_tenant_guard({'id': 'x', 'tenantId': 'qualquer'}, {'integrity': {}})

    def test_tenant_diferente_recusa_e_nada_realoa(self):
        work = _work()
        work['tenantId'] = 'multitrack-hub'
        with self.assertRaises(sp.PresetLayerError) as ctx:
            sp._work_tenant_guard(work, work['preset'])
        self.assertEqual(ctx.exception.code, 'PRESET_WORK_TENANT_CONFLICT')
        self.assertEqual(sp.http_status(ctx.exception.code), 409)
        self.assertEqual(ctx.exception.details['workTenant'], 'multitrack-hub')
        self.assertEqual(ctx.exception.details['presetTenant'], 'marca-salao')
        self.assertIn('recrie o trabalho', ctx.exception.message)


class MergeSubmissionTest(unittest.TestCase):
    def _persisted(self):
        return {'values': {'hook-titulo': 'velho', 'cta-encerramento': 'Conheca',
                           'marca-exibicao': 'Marca Salao'},
                'media': [{'slotId': 'midia-abertura', 'path': 'a.png', 'origin': 'screen-capture'},
                          {'slotId': 'selo-encerramento', 'path': 'b.png', 'origin': 'tenant-asset-library'}]}

    def test_sem_cobertura_a_edicao_reescreve_a_instancia(self):
        submission = {'coveredScenes': None,
                      'values': {'hook-titulo': 'novo', 'cta-encerramento': 'Assine'},
                      'media': [{'slotId': 'midia-abertura', 'path': 'c.png', 'origin': 'screen-capture'}]}
        values, media = sp._merge_submission(ENTRY, self._persisted(), submission)
        self.assertEqual(values, {'hook-titulo': 'novo', 'cta-encerramento': 'Assine',
                                  'marca-exibicao': 'Marca Salao'})
        self.assertEqual([m['slotId'] for m in media], ['midia-abertura'])
        self.assertEqual(media[0]['path'], 'c.png')

    def test_fora_da_cobertura_valor_e_midia_continuam_valendo(self):
        submission = {'coveredScenes': ['s1-abertura'], 'values': {'hook-titulo': 'novo'},
                      'media': [{'slotId': 'midia-abertura', 'path': 'c.png', 'origin': 'screen-capture'}]}
        values, media = sp._merge_submission(ENTRY, self._persisted(), submission)
        self.assertEqual(values['cta-encerramento'], 'Conheca')
        self.assertEqual(values['marca-exibicao'], 'Marca Salao')
        self.assertEqual({m['slotId'] for m in media}, {'midia-abertura', 'selo-encerramento'})
        self.assertEqual(len(media), 2, 'o espaco reenviado nao pode duplicar')
        self.assertEqual(next(m for m in media if m['slotId'] == 'midia-abertura')['path'], 'c.png')

    def test_midia_de_fora_substitui_a_antiga_sem_repetir_o_espaco(self):
        submission = {'coveredScenes': None, 'values': {},
                      'media': [{'slotId': 'selo-encerramento', 'path': 'novo.png', 'origin': 'tenant-asset-library'}]}
        _, media = sp._merge_submission(ENTRY, self._persisted(), submission)
        self.assertEqual([m['path'] for m in media], ['novo.png'])

    def test_instancia_vazia_nao_quebra_a_fusao(self):
        values, media = sp._merge_submission(ENTRY, {}, {'coveredScenes': ['s1-abertura'],
                                                        'values': {'hook-titulo': 'novo'}, 'media': []})
        self.assertEqual(values, {'hook-titulo': 'novo'})
        self.assertEqual(media, [])


class NarrationTextsTest(unittest.TestCase):
    PERSISTED = {'scenes': [{'sceneId': 's1-abertura', 'text': 'Abertura antiga.'},
                            {'sceneId': 's2-encerramento', 'text': 'Chamada gravada.'}]}

    def test_edicao_parcial_preserva_a_cena_fora_da_cobertura(self):
        texts = sp._narration_texts(ENTRY, self.PERSISTED, ['s1-abertura'], {'s1-abertura': 'Nova abertura.'})
        self.assertEqual(texts, {'s1-abertura': 'Nova abertura.', 's2-encerramento': 'Chamada gravada.'})

    def test_sem_cobertura_o_texto_ausente_vira_vazio_de_proposito(self):
        texts = sp._narration_texts(ENTRY, self.PERSISTED, None, {'s1-abertura': 'Somente a abertura.'})
        self.assertEqual(texts['s2-encerramento'], '')

    def test_arquivo_ausente_nao_apaga_o_que_a_edicao_traz(self):
        texts = sp._narration_texts(ENTRY, {}, ['s2-encerramento'], {'s1-abertura': 'X', 's2-encerramento': 'Y'})
        self.assertEqual(texts, {'s1-abertura': 'X', 's2-encerramento': 'Y'})


class PathsTest(unittest.TestCase):
    def test_o_rascunho_de_conferencia_fica_ao_lado_da_instancia(self):
        work = {'paths': {'workDir': '.workspace/studio/works/campanha'}}
        self.assertEqual(sp.instance_path_of(work), '.workspace/studio/works/campanha/preset-instance.json')
        self.assertEqual(sp.instance_staging_path_of(work),
                         '.workspace/studio/works/campanha/preset-instance.next.json')
        self.assertEqual(sp.narration_text_path_of(work), '.workspace/studio/works/campanha/preset-narracao.txt')

    def test_cobertura_malformada_recusa_antes_de_ler_disco(self):
        with self.assertRaises(sp.PresetLayerError) as ctx:
            sp.check_submission(None, ENTRY, {'profileIds': [], 'values': {}, 'media': [],
                                              'coveredScenes': 's1-abertura'})
        self.assertEqual(ctx.exception.code, 'PRESET_PAYLOAD_INVALID')


if __name__ == '__main__':
    unittest.main()

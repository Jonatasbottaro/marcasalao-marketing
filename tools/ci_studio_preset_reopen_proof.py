"""Prova HTTP de persistência e reabertura da área "Modelos comerciais" (CI, Fase L).

Cobre o ciclo §16 da missão sobre o trabalho criado pela Fase K: identidade gravada no próprio
`work.json` (estado, revisão, datas, digest do manifesto, histórico), salvamento de uma edição
pela rota `/api/presets/save`, edição parcial que não apaga as cenas fora da cobertura, recusas
que preservam a instância anterior byte a byte (inclusive quando o arquivo foi mexido por fora
ou carrega parâmetro travado), vínculo de outro tenant recusado na leitura e na escrita, e
reabertura depois de reiniciar o servidor.

Nada aqui renderiza, publica ou agenda. A exportação continua bloqueada pela allowlist do
tenant — a prova verifica justamente que o bloqueio não se moveu.
"""

import argparse
import hashlib
import json
import os
import shutil
import threading
import urllib.error
import urllib.request

import ci_studio_presets_proof as k
import render_local
import video_studio

ROOT = k.ROOT
WORK_ID = 'ci-preset-reopen'
SCENES = ['s1-abertura', 's2-demonstracao', 's3-recursos', 's4-valor', 's5-encerramento']
PROJECT = {
    'schemaVersion': 1, 'id': 'ci-preset-reopen-proj', 'name': 'CI Reabertura L', 'locale': 'pt-BR',
    'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao', 'assetRoot': k.MEDIA_DIR,
    'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                        'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
    'outputProfiles': ['instagram-reels-video'],
}


def _abs(studio, rel):
    return render_local.fs_path(studio.confine_workspace(rel))


def _bytes(studio, rel):
    with open(_abs(studio, rel), 'rb') as handle:
        return handle.read()


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _write(studio, rel, data):
    with open(_abs(studio, rel), 'wb') as handle:
        handle.write(data)


def _panel(base, work_id):
    return k._http_json(f'{base}/api/works/preset?workId={work_id}')


def _error(url, method='GET', body=None):
    try:
        k._http_json(url, method, body)
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode('utf-8'))
    raise AssertionError(f'requisicao aceita sem erro: {url}')


def _save_body(work_id, **over):
    body = {'workId': work_id, 'values': k._values(), 'media': k._media(),
            'narration': {'s1-abertura': 'Abertura da prova de reabertura.'}, 'coveredScenes': SCENES}
    body.update(over)
    return body


def main(argv=None):
    parser = argparse.ArgumentParser(description='Prova HTTP de persistencia e reabertura de modelos')
    parser.add_argument('--port', type=int, default=8818)
    args = parser.parse_args(argv)

    media_abs = render_local.fs_path(os.path.join(ROOT, *k.MEDIA_DIR.split('/')))
    work_rel_dir = f'.workspace/studio/works/{WORK_ID}'
    shutil.rmtree(os.path.join(ROOT, *work_rel_dir.split('/')), ignore_errors=True)
    shutil.rmtree(media_abs, ignore_errors=True)
    with open(k.GUARDRAILS, 'rb') as handle:
        guardrails_before = _sha(handle.read())
    for name in ('abertura', 'principal', 'recurso-a', 'recurso-b', 'selo'):
        k._media_file(f'{name}.png', 'blue')
    k._media_file('quadrada.png', 'green', width=640, height=640)

    base = f'http://127.0.0.1:{args.port}'
    httpd, studio = video_studio.make_server(ROOT, args.port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    studio2 = httpd2 = None
    project_path = None
    try:
        project_path = k._http_json(f'{base}/api/projects/create', 'POST', PROJECT)['path']

        # 1. L.1: aplicar o modelo já registra a identidade no próprio work.json.
        used = k._http_json(f'{base}/api/presets/use', 'POST', k._use_body(
            workId=WORK_ID, project=project_path, name='Reabertura L',
            narration={'s1-abertura': 'Abertura da prova de reabertura.',
                       's3-recursos': 'Detalhe do filtro por pessoa.'}))
        work = used['work']
        rels = work['preset']
        instance_rel, workfile_rel = rels['instanceFile'], work['paths']['workFile']
        created_bytes = _bytes(studio, instance_rel)
        panel = _panel(base, WORK_ID)
        ident = panel['identity']
        assert panel['hasPreset'] is True and panel['persisted'] is True, panel['workId']
        assert ident['state'] == 'instanciado' and ident['revision'] == 1, ident
        assert ident['workId'] == WORK_ID, ident
        assert ident['workTenant'] == ident['presetTenant'] == ident['instanceTenant'] == 'marca-salao', ident
        assert ident['composition'] == work['renderer']['nativeProject'], ident
        assert ident['matches'] is True and ident['manifestSha256'] == _sha(created_bytes), ident
        assert ident['validation']['valid'] is True, ident['validation']
        assert ident['validation']['by'] == 'validate-preset-cli', ident['validation']
        assert [h['action'] for h in ident['history']] == ['criado'], ident['history']
        assert [h['revision'] for h in ident['history']] == [1], ident['history']
        assert ident['history'][0]['summary']['narratedScenes'] == ['s1-abertura', 's3-recursos'], \
            ident['history'][0]
        assert panel['warnings'] == [], panel['warnings']
        stored = json.loads(_bytes(studio, workfile_rel).decode('utf-8'))
        assert stored['preset']['manifestSha256'] == _sha(created_bytes), sorted(stored['preset'])
        assert stored['preset']['history'][0]['action'] == 'criado', stored['preset']['history']
        assert stored['renderer'] == work['renderer'] and stored['project'] == work['project'], stored['id']
        txt_rel = rels['narrationTextFile']
        assert 'Detalhe do filtro por pessoa.' in _bytes(studio, txt_rel).decode('utf-8')

        # 2. L.2: salvar a edição substitui a instância e acrescenta uma revisão ao histórico.
        edited = dict(k._values(), **{'hook-titulo': 'Agenda por pessoa'})
        saved = k._http_json(f'{base}/api/presets/save', 'POST', _save_body(
            WORK_ID, values=edited,
            narration={'s1-abertura': 'Abertura reescrita na edição.', 's3-recursos': 'Detalhe do filtro.'}))
        after = _bytes(studio, instance_rel)
        doc = json.loads(after.decode('utf-8'))
        assert after != created_bytes
        assert doc['values']['hook-titulo'] == 'Agenda por pessoa', doc['values']
        assert 'marca-exibicao' not in doc['values'], 'brand kit nao se grava como escolha do operador'
        assert [m['slotId'] for m in doc['media']] == [m['slotId'] for m in k._media()], doc['media']
        assert saved['identity']['state'] == 'regravado' and saved['identity']['revision'] == 2, saved['identity']
        assert saved['identity']['manifestSha256'] == _sha(after), saved['identity']
        assert [h['action'] for h in saved['identity']['history']] == ['criado', 'editado'], saved['identity']
        assert saved['saved']['revision'] == 2 and saved['saved']['manifestSha256'] == _sha(after), saved['saved']
        assert saved['validation']['valid'] is True, saved['validation']
        stage_rel = f'{work_rel_dir}/preset-instance.next.json'
        assert not os.path.exists(_abs(studio, stage_rel)), 'a conferencia nao pode sobrar no trabalho'
        text = _bytes(studio, txt_rel).decode('utf-8')
        assert 'Abertura reescrita na edição.' in text and 'Detalhe do filtro.' in text, text[:200]
        assert 'VIDEO CLEAN' in text, 'o roteiro continua entregue como texto separado'
        assert 'preset-instance.next.json' not in os.listdir(_abs(studio, work_rel_dir)), \
            'a edicao salva nao deixa rascunho no trabalho'
        assert _panel(base, WORK_ID)['identity']['revision'] == 2, 'identidade precisa estar no disco'

        # 3. L.2: texto acima do limite é recusado antes de tocar em qualquer arquivo.
        bad = k._expect_error(f'{base}/api/presets/save', _save_body(
            WORK_ID, values=dict(edited, **{'hook-titulo': 'X' * 40})), 400)
        assert bad['code'] == 'PRESET_INSTANCE_INVALID', bad
        assert '20 caracteres' in json.dumps(bad, ensure_ascii=False), bad
        assert _bytes(studio, instance_rel) == after, 'a instancia gravada nao pode mudar numa recusa'
        assert not os.path.exists(_abs(studio, stage_rel)), 'recusa de formulario nem escreve o rascunho'
        again = _panel(base, WORK_ID)
        assert again['identity']['revision'] == 2 and again['identity']['matches'] is True, again['identity']
        assert again['instance']['values']['hook-titulo'] == 'Agenda por pessoa', again['instance']

        # 4. L.3: a instância mexida por fora vale mais que a formulação vencida da tela.
        drifted = json.loads(after.decode('utf-8'))
        drifted['values']['cta-encerramento'] = 'Assine ja'
        _write(studio, instance_rel, json.dumps(drifted, ensure_ascii=False, indent=2).encode('utf-8'))
        watch = _panel(base, WORK_ID)
        assert watch['identity']['matches'] is False, watch['identity']
        assert watch['identity']['actualSha256'] == _sha(_bytes(studio, instance_rel)), watch['identity']
        assert any('mudou fora do editor' in w for w in watch['warnings']), watch['warnings']
        stale = k._expect_error(f'{base}/api/presets/save', _save_body(WORK_ID, values=edited), 409)
        assert stale['code'] == 'PRESET_INSTANCE_STALE', stale
        assert 'reabra o trabalho' in json.dumps(stale, ensure_ascii=False).lower(), stale
        assert json.loads(_bytes(studio, instance_rel).decode('utf-8'))['values']['cta-encerramento'] == 'Assine ja'
        assert not os.path.exists(_abs(studio, stage_rel))

        # 5. L.3: parâmetro travado carregado no arquivo é recusado pela camada, sem substituir nada.
        locked = json.loads(after.decode('utf-8'))
        locked['values']['marca-exibicao'] = 'Marca Inventada'
        locked_bytes = json.dumps(locked, ensure_ascii=False, indent=2).encode('utf-8')
        _write(studio, instance_rel, locked_bytes)
        record = json.loads(_bytes(studio, workfile_rel).decode('utf-8'))
        record['preset']['manifestSha256'] = _sha(locked_bytes)  # registro coerente: a recusa vem do contrato
        _write(studio, workfile_rel, json.dumps(record, ensure_ascii=False, indent=2).encode('utf-8'))
        refused = k._expect_error(f'{base}/api/presets/save', _save_body(WORK_ID, values=edited), 400)
        assert refused['code'] == 'PRESET_INSTANCE_REJECTED', refused
        assert 'marca-exibicao' in json.dumps(refused, ensure_ascii=False), refused
        assert _bytes(studio, instance_rel) == locked_bytes, 'recusa da camada nao pode tocar na instancia'
        assert os.path.exists(_abs(studio, instance_rel))
        assert not os.path.exists(_abs(studio, stage_rel)), 'so o arquivo de conferencia pode sumir'
        assert _panel(base, WORK_ID)['identity']['revision'] == 2, 'a recusa nao conta como salvamento'
        restored = json.loads(after.decode('utf-8'))  # o brand kit volta a ser preenchido pela definicao
        restored_bytes = json.dumps(restored, ensure_ascii=False, indent=2).encode('utf-8')
        _write(studio, instance_rel, restored_bytes)
        record = json.loads(_bytes(studio, workfile_rel).decode('utf-8'))
        record['preset']['manifestSha256'] = _sha(restored_bytes)
        _write(studio, workfile_rel, json.dumps(record, ensure_ascii=False, indent=2).encode('utf-8'))
        back = _panel(base, WORK_ID)
        assert back['identity']['matches'] is True and back['warnings'] == [], back['warnings']
        after = restored_bytes  # o conteudo pode ser regrafado; o registro acompanha o que esta no disco

        # 6. L.2: continuar a edição de uma cena não apaga as outras (cobertura parcial).
        partial = k._http_json(f'{base}/api/presets/save', 'POST', _save_body(
            WORK_ID, values={'beneficio-titulo': 'Dois cliques no painel'}, media=[], narration={'s4-valor': 'Valor da semana.'},
            coveredScenes=['s4-valor']))
        podoc = json.loads(_bytes(studio, instance_rel).decode('utf-8'))
        assert partial['identity']['revision'] == 3, partial['identity']
        assert podoc['values']['beneficio-titulo'] == 'Dois cliques no painel', podoc['values']
        assert podoc['values']['hook-titulo'] == 'Agenda por pessoa', 'a cena fora da cobertura nao foi apagada'
        assert [m['slotId'] for m in podoc['media']] == [m['slotId'] for m in k._media()], podoc['media']
        alltext = _bytes(studio, txt_rel).decode('utf-8')
        assert 'Abertura reescrita na edição.' in alltext and 'Detalhe do filtro.' in alltext, alltext[:300]
        assert 'Valor da semana.' in alltext, alltext[:300]
        after = _bytes(studio, instance_rel)

        # 7. L.3: vínculo de outro tenant é recusado na leitura e na escrita, sem adotar o trabalho.
        hijack = json.loads(_bytes(studio, workfile_rel).decode('utf-8'))
        hijack['tenantId'] = 'multitrack-hub'
        _write(studio, workfile_rel, json.dumps(hijack, ensure_ascii=False, indent=2).encode('utf-8'))
        for url, method, body in ((f'{base}/api/works/preset?workId={WORK_ID}', 'GET', None),
                                  (f'{base}/api/presets/save', 'POST', _save_body(WORK_ID, values=edited)),
                                  (f'{base}/api/presets/validate', 'POST', {'workId': WORK_ID})):
            status, payload = _error(url, method, body)
            assert status == 409 and payload['code'] == 'PRESET_WORK_TENANT_CONFLICT', (method, status, payload)
            assert _bytes(studio, instance_rel) == after, 'a recusa de posse nao pode reescrever a instancia'
        hijack['tenantId'] = 'marca-salao'
        _write(studio, workfile_rel, json.dumps(hijack, ensure_ascii=False, indent=2).encode('utf-8'))
        assert _panel(base, WORK_ID)['identity']['revision'] == 3, 'o trabalho volta a abrir normalmente'

        # 8. L.2: reinício real do servidor — o trabalho reabre com os mesmos parâmetros e mídias.
        studio.close()
        httpd.shutdown()
        httpd.server_close()
        httpd2, studio2 = video_studio.make_server(ROOT, args.port)
        threading.Thread(target=httpd2.serve_forever, daemon=True).start()
        reopened = _panel(base, WORK_ID)
        assert reopened['persisted'] is True and len(reopened['scenes']) == 5, reopened['persisted']
        assert reopened['identity']['state'] == 'regravado' and reopened['identity']['revision'] == 3, \
            reopened['identity']
        assert reopened['identity']['matches'] is True and reopened['identity']['manifestSha256'] == _sha(after)
        assert reopened['instance']['values']['hook-titulo'] == 'Agenda por pessoa', reopened['instance']
        assert [m['slotId'] for m in reopened['instance']['media']] == [m['slotId'] for m in k._media()]
        by_scene = {s['sceneId']: s for s in reopened['scenes']}
        assert by_scene['s4-valor']['fields'][0]['value'] == 'Dois cliques no painel', by_scene['s4-valor']
        narr = {sid: by_scene[sid]['narration'] for sid in SCENES}
        assert narr['s1-abertura'] == 'Abertura reescrita na edição.', narr
        assert narr['s3-recursos'] == 'Detalhe do filtro.', narr
        assert narr['s4-valor'] == 'Valor da semana.', narr
        assert narr['s2-demonstracao'] == '' and narr['s5-encerramento'] == '', narr
        assert all(s['validation'] == 'ready' for s in reopened['scenes']), \
            [s['sceneId'] for s in reopened['scenes'] if s['validation'] != 'ready']
        assert reopened['export']['blocked'] == 'TENANT_ALLOWLIST', reopened['export']
        assert reopened['warnings'] == [], reopened['warnings']
        assert _sha(_bytes(studio2, instance_rel)) == _sha(after), 'o reinicio nao alterou a instancia'
        # Continuar a edição depois de reabrir usa a mesma rota, e o histórico ganha a 4a entrada.
        last = k._http_json(f'{base}/api/presets/save', 'POST', _save_body(
            WORK_ID, values=dict(k._values(), **{'hook-titulo': 'Agenda por pessoa'}),
            narration={'s1-abertura': 'Abertura reescrita na edição.', 's3-recursos': 'Detalhe do filtro.',
                       's4-valor': 'Valor da semana.'}))
        assert last['identity']['revision'] == 4, last['identity']
        assert [h['action'] for h in last['identity']['history']] == ['criado', 'editado', 'editado', 'editado']
        assert last['instance']['values']['demo-titulo'] == 'A semana em uma tela', last['instance']
        assert not os.path.exists(_abs(studio2, stage_rel))
        files = sorted(os.listdir(_abs(studio2, work_rel_dir)))
        assert files.count('preset-instance.next.json') == 0, files
        assert 'preset-instance.json' in files and 'preset-narracao.txt' in files, files

        studio2.close()
        httpd2.shutdown()
        httpd2.server_close()
        studio2 = httpd2 = None

        with open(k.GUARDRAILS, 'rb') as handle:
            assert _sha(handle.read()) == guardrails_before, 'a fase L nao toca no guardrail do tenant'

        print('studio-preset-reopen CI HTTP proof ok')
        print(json.dumps({
            'presetId': k.PRESET_ID, 'workId': WORK_ID, 'revisions': 4,
            'historyActions': [h['action'] for h in last['identity']['history']],
            'refusals': ['PRESET_INSTANCE_INVALID', 'PRESET_INSTANCE_STALE',
                         'PRESET_INSTANCE_REJECTED', 'PRESET_WORK_TENANT_CONFLICT'],
            'manifestSha256': last['identity']['manifestSha256'][:12],
            'exportBlock': last['export']['blocked'], 'guardrailsUnchanged': True,
        }, ensure_ascii=False))
        return 0
    finally:
        for srv in (studio, studio2):
            if srv is not None:
                try:
                    srv.close()
                except OSError:
                    pass
        shutil.rmtree(os.path.join(ROOT, *work_rel_dir.split('/')), ignore_errors=True)
        shutil.rmtree(media_abs, ignore_errors=True)
        if project_path:
            p_abs = render_local.fs_path(os.path.join(ROOT, *project_path.split('/')))
            if os.path.exists(p_abs):
                try:
                    os.remove(p_abs)
                except OSError:
                    pass


if __name__ == '__main__':
    raise SystemExit(main())

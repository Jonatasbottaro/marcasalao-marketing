"""Prova HTTP da area "Modelos comerciais" no Video Studio (CI, Fase K).

Cobre: catalogo + card com os aspectos da secao 14, detalhe com 23 parametros e 5 espacos,
aplicacao do modelo criando o trabalho pelo fluxo oficial, instancia + narracao em TXT separada
(VIDEO CLEAN), painel das cinco cenas com estado de validacao, os dez casos de erro de K.7
(midia ausente, midia invalida, texto excedente, formato incompativel, proveniencia, contencao,
compilacao/runtime, id invalido, tenant errado, trabalho sem modelo), saida bloqueada pela
allowlist sem contorno, e recuperacao apos reinicio do servidor.

Nada aqui renderiza, publica ou agenda: a exportacao e apenas projetada a partir da Fila existente.
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import urllib.error
import urllib.request

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import build_video
import render_local
import video_studio

PRESET_ID = 'pc-saas-product-showcase'
WORK_ID = 'ci-preset-showcase'
MEDIA_DIR = '.workspace/tmp/ci-studio-presets'
GUARDRAILS = os.path.join(ROOT, 'tenants', 'marca-salao', 'guardrails.json')
NEGATIVE_WORKS = ('ci-preset-nomedia', 'ci-preset-long', 'ci-preset-brand', 'ci-preset-fmt',
                  'ci-preset-origin', 'ci-preset-escape', 'ci-preset-absent', 'ci-preset-tenant',
                  'ci-preset-prof', 'ci-preset-x')


def _http_json(url, method='GET', body=None):
    data = None
    headers = {}
    if body is not None:
        data = json.dumps(body).encode('utf-8')
        headers['Content-Type'] = 'application/json'
        headers['Origin'] = url.split('/api/')[0]
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.loads(resp.read().decode('utf-8'))


def _http_text(url):
    with urllib.request.urlopen(urllib.request.Request(url), timeout=30) as resp:
        return resp.status, resp.read().decode('utf-8')


def _expect_error(url, body, expected_status):
    try:
        _http_json(url, 'POST', body)
    except urllib.error.HTTPError as exc:
        payload = json.loads(exc.read().decode('utf-8'))
        assert exc.code == expected_status, (exc.code, expected_status, payload)
        return payload
    raise AssertionError(f'requisicao aceita sem erro: {url}')


def _media_file(name, color, width=1920, height=1080):
    ffmpeg = build_video.get_ffmpeg()
    path = render_local.fs_path(os.path.join(ROOT, *f'{MEDIA_DIR}/{name}'.split('/')))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    res = subprocess.run([ffmpeg, '-v', 'error', '-y', '-f', 'lavfi',
                          '-i', f'color=c={color}:s={width}x{height}', '-frames:v', '1', path],
                         capture_output=True, text=True, timeout=120)
    if res.returncode != 0:
        raise RuntimeError(f'ffmpeg png falhou ({name}): {res.stderr}')


def _media_video(name):
    ffmpeg = build_video.get_ffmpeg()
    path = render_local.fs_path(os.path.join(ROOT, *f'{MEDIA_DIR}/{name}'.split('/')))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    res = subprocess.run([ffmpeg, '-v', 'error', '-y', '-f', 'lavfi',
                          '-i', 'color=c=black:s=320x240:r=30:d=1', '-c:v', 'libx264', '-an', path],
                         capture_output=True, text=True, timeout=120)
    if res.returncode != 0:
        raise RuntimeError(f'ffmpeg mp4 falhou ({name}): {res.stderr}')


def _values():
    return {
        'hook-categoria': 'VISAO DA EQUIPE',
        'hook-titulo': 'Um painel por pessoa',
        'hook-destaque': 'sem planilha a parte',
        'demo-titulo': 'A semana em uma tela',
        'recursos-titulo': 'Filtro e detalhe',
        'beneficio-titulo': 'O que a equipe ve',
        'cta-encerramento': 'Conheca o sistema',
    }


def _media():
    return [
        {'slotId': 'midia-abertura', 'path': f'{MEDIA_DIR}/abertura.png', 'origin': 'screen-capture'},
        {'slotId': 'captura-principal', 'path': f'{MEDIA_DIR}/principal.png', 'origin': 'screen-capture'},
        {'slotId': 'captura-recurso-a', 'path': f'{MEDIA_DIR}/recurso-a.png', 'origin': 'screen-capture'},
        {'slotId': 'captura-recurso-b', 'path': f'{MEDIA_DIR}/recurso-b.png', 'origin': 'screen-capture'},
        {'slotId': 'selo-encerramento', 'path': f'{MEDIA_DIR}/selo.png', 'origin': 'tenant-asset-library'},
    ]


def _use_body(**over):
    body = {'presetId': PRESET_ID, 'workId': 'ci-preset-x',
            'profileIds': ['instagram-reels-video'], 'values': _values(), 'media': _media()}
    body.update(over)
    return body


def main(argv=None):
    parser = argparse.ArgumentParser(description='Prova HTTP da area de modelos comerciais')
    parser.add_argument('--port', type=int, default=8806)
    args = parser.parse_args(argv)

    media_abs = render_local.fs_path(os.path.join(ROOT, *MEDIA_DIR.split('/')))
    shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', WORK_ID), ignore_errors=True)
    for wid in NEGATIVE_WORKS:
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
    shutil.rmtree(media_abs, ignore_errors=True)
    with open(GUARDRAILS, 'rb') as handle:
        guardrails_before = hashlib.sha256(handle.read()).hexdigest()

    for name in ('abertura', 'principal', 'recurso-a', 'recurso-b', 'selo'):
        _media_file(f'{name}.png', 'blue')
    _media_file('quadrada.png', 'green', width=640, height=640)
    _media_video('clip.mp4')

    base = f'http://127.0.0.1:{args.port}'
    httpd, studio = video_studio.make_server(ROOT, args.port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    project_path = None
    try:
        # 1. Catalogo (K.1): a area existe, nomeia o modelo e traz os aspectos do card.
        cat = _http_json(f'{base}/api/presets')
        assert cat['areaLabel'] == 'Modelos comerciais', cat['areaLabel']
        card = next(c for c in cat['presets'] if c['presetId'] == PRESET_ID)
        for key in ('name', 'description', 'category', 'formats', 'durationLabel', 'sceneCount',
                    'fieldCount', 'slotCount', 'status', 'version', 'integrity', 'preview',
                    'engine', 'messages'):
            assert card.get(key) not in (None, '', [], {}), key
        assert (card['sceneCount'], card['fieldCount'], card['slotCount']) == (5, 23, 5), card
        assert card['preview']['thumbnail']['isPlaybackProof'] is False
        # HF-FIRST-02: o hash revisado do preset entrou na allowlist do tenant
        # (autorizacao expressa para a homologacao tecnica do render sintetico).
        assert card['preview']['finalRender']['blockedBy'] is None
        assert card['integrity']['identity'] and 'templateSha256' not in card['integrity']
        assert card['engine']['label'] == 'HyperFrames'
        assert not any(m['code'] == 'TEMPLATE_NOT_ALLOWLISTED' for m in card['messages'])
        assert cat['summary']['directory'] == 'presets'
        assert cat['readyCount'] == 1, 'o preset revisado conta como pronto na allowlist'

        # 1b. Fios da interface (K.1/K.3/K.4): a area existe no shell, o modulo e servido,
        #     e a midia so vem da biblioteca existente — nada de segundo uploader na area de modelos.
        status, shell = _http_text(f'{base}/')
        assert status == 200, status
        for marker in ('id="mode-presets"', 'id="mode-presets-btn"', 'id="preset-cards"',
                       'id="preset-work-panel"', 'id="preset-dialog-root"',
                       'src="/static/presets.js"'):
            assert marker in shell, marker
        status, script = _http_text(f'{base}/static/presets.js')
        assert status == 200, status
        assert 'window.StudioPresets' in script
        assert "api('/api/presets')" in script, 'o card le o catalogo da Fase J'
        assert '/api/works/media-library?id=' in script, 'as midias veem da biblioteca existente'
        assert '/library-media?work=' in script, 'a miniatura reutiliza o servidor da biblioteca'
        assert 'media/import' not in script, 'a area de modelos nao pode criar segundo sistema de upload'
        assert '/api/queue/enqueue' not in script, 'a exportacao comeca na Fila de Producao, nao aqui'
        status, css = _http_text(f'{base}/static/style.css')
        assert status == 200 and '.preset-grid' in css

        # 2. Detalhe (K.2/K.3): parametros, espacos e cenas chegam para o formulario.
        det = _http_json(f'{base}/api/presets/get?id={PRESET_ID}')['preset']
        assert len(det['fields']) == 23 and len(det['media']) == 5 and len(det['scenes']) == 5
        assert {s['id'] for s in det['scenes']} == {'s1-abertura', 's2-demonstracao', 's3-recursos',
                                                     's4-valor', 's5-encerramento'}
        assert {f['id'] for f in det['fields'] if not f['editable']} == {'marca-exibicao', 'dominio'}
        assert det['durations'] == {'totalMs': 25000, 'minMs': 25000, 'maxMs': 25000, 'ceilingMs': 90000}

        # 3. K.7: modelo/versao ausentes, id de trabalho fora do padrao.
        miss = _expect_error(f'{base}/api/presets/use', _use_body(presetId='pc-que-nao-existe'), 404)
        assert miss['code'] == 'PRESET_NOT_FOUND', miss
        bad_ver = _expect_error(f'{base}/api/presets/use', _use_body(version='9.9.9'), 404)
        assert bad_ver['code'] == 'PRESET_VERSION_NOT_FOUND', bad_ver
        bad_id = _expect_error(f'{base}/api/presets/use', _use_body(workId='CI Preset Invalido'), 400)
        assert bad_id['code'] == 'PRESET_WORK_ID_INVALID', bad_id

        # 4. K.7: midia obrigatoria ausente vira frase de operador, nao traceback.
        no_media = _expect_error(f'{base}/api/presets/use',
                                 _use_body(workId='ci-preset-nomedia', media=[]), 400)
        assert no_media['code'] == 'PRESET_INSTANCE_INVALID', no_media
        slot_issues = {s['slotId']: s for s in no_media['presetDetails']['slotIssues']}
        assert slot_issues['captura-principal']['ok'] is False
        assert 'obrigatoria' in slot_issues['captura-principal']['message']

        # 5. K.7: texto excedente, brand kit, formato, proveniencia, contencao, arquivo ausente.
        long = _expect_error(f'{base}/api/presets/use',
                             _use_body(workId='ci-preset-long',
                                       values=dict(_values(), **{'hook-titulo': 'X' * 40})), 400)
        fi = {f['id']: f for f in long['presetDetails']['fieldIssues']}
        assert fi['hook-titulo']['ok'] is False
        assert '20 caracteres' in fi['hook-titulo']['message'], fi['hook-titulo']
        assert 'limite e 20' in fi['hook-titulo']['message']

        brand = _expect_error(f'{base}/api/presets/use',
                              _use_body(workId='ci-preset-brand',
                                        values=dict(_values(), **{'marca-exibicao': 'Outra Marca'})), 400)
        assert 'brand kit' in json.dumps(brand, ensure_ascii=False), brand

        fmt = _expect_error(f'{base}/api/presets/use', _use_body(
            workId='ci-preset-fmt',
            media=_media() + [{'slotId': 'captura-recurso-a', 'path': f'{MEDIA_DIR}/clip.mp4',
                               'origin': 'screen-capture'}]), 400)
        s = {x['slotId']: x for x in fmt['presetDetails']['slotIssues']}
        assert 'formato incompativel' in s['captura-recurso-a']['message'], s['captura-recurso-a']

        prov = _expect_error(f'{base}/api/presets/use', _use_body(
            workId='ci-preset-origin',
            media=[dict(_media()[0], origin='photo')] + _media()[1:]), 400)
        po = {x['slotId']: x for x in prov['presetDetails']['slotIssues']}
        assert 'origem' in po['midia-abertura']['message'], po['midia-abertura']

        esc = _expect_error(f'{base}/api/presets/use', _use_body(
            workId='ci-preset-escape',
            media=[dict(_media()[1], path='../../outside.png')] + _media()[2:]), 400)
        eo = {x['slotId']: x for x in esc['presetDetails']['slotIssues']}
        assert 'fora da raiz' in eo['captura-principal']['message'], eo['captura-principal']

        absent = _expect_error(f'{base}/api/presets/use', _use_body(
            workId='ci-preset-absent',
            media=[dict(_media()[1], path=f'{MEDIA_DIR}/nao-existe.png')] + _media()[2:]), 400)
        ao = {x['slotId']: x for x in absent['presetDetails']['slotIssues']}
        assert 'nao existe' in ao['captura-principal']['message'], ao['captura-principal']

        tenant = _expect_error(f'{base}/api/presets/use',
                               _use_body(workId='ci-preset-tenant', tenantId='multitrack-hub'), 400)
        assert tenant['code'] == 'PRESET_TENANT_MISMATCH', tenant

        prof = _expect_error(f'{base}/api/presets/use', _use_body(
            workId='ci-preset-prof', profileIds=['instagram-feed-image-square']), 400)
        assert 'formato deste modelo' in json.dumps(prof, ensure_ascii=False), prof

        slot_extra = _expect_error(f'{base}/api/presets/use', _use_body(
            workId='ci-preset-nomedia',
            media=_media() + [{'slotId': 'slot-que-nao-existe', 'path': f'{MEDIA_DIR}/selo.png'}]), 400)
        xs = {x['slotId']: x for x in slot_extra['presetDetails']['slotIssues']}
        assert 'nao e um espaco de midia' in xs['slot-que-nao-existe']['message'], xs

        # 6. Projeto do tenant + aplicacao real do modelo (K.2/K.4).
        proj_res = _http_json(f'{base}/api/projects/create', 'POST', {
            'schemaVersion': 1, 'id': 'ci-preset-proj', 'name': 'CI Presets', 'locale': 'pt-BR',
            'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao', 'assetRoot': MEDIA_DIR,
            'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
            'outputProfiles': ['instagram-reels-video', 'facebook-reels-video'],
        })
        project_path = proj_res['path']
        used = _http_json(f'{base}/api/presets/use', 'POST', _use_body(
            workId=WORK_ID, project=project_path,
            profileIds=['instagram-reels-video', 'facebook-reels-video'],
            values=dict(_values(), **{'destaque-x': 240, 'destaque-y': 160}),
            narration={'s1-abertura': 'Cada pessoa do time abre a semana em um painel so.',
                       's5-encerramento': 'Conheca o sistema no link da descricao.'},
        ))
        work = used['work']
        assert work['preset']['presetId'] == PRESET_ID
        assert work['preset']['integrity']['authorization'] == 'allowlisted'
        assert work['preset']['integrity']['nativeProject'] == work['renderer']['nativeProject']
        assert work['renderer']['adapter'] == 'hyperframes', work['renderer']
        assert used['validation']['valid'] is True, used['validation']
        assert used['validation']['exitCode'] == 0, used['validation']
        assert used['instance']['profileIds'] == ['instagram-reels-video', 'facebook-reels-video']
        assert len(used['instance']['media']) == 5
        assert used['instance']['values']['destaque-x'] == 240
        assert 'marca-exibicao' not in used['instance']['values'], \
            'campo do brand kit nao deve ser gravado como escolha do operador'
        assert 'narration' not in used['instance'], 'o schema da instancia veta campos adicionais'
        assert used['narration']['totalMs'] == 25000 and len(used['narration']['scenes']) == 5

        for rel in (work['preset']['instanceFile'], work['preset']['narrationFile'],
                    work['preset']['narrationTextFile']):
            assert os.path.isfile(render_local.fs_path(studio.confine_workspace(rel))), rel
        with open(render_local.fs_path(studio.confine_workspace(
                work['preset']['narrationTextFile'])), encoding='utf-8') as handle:
            txt = handle.read()
        assert 'ROTEIRO DE NARRACAO' in txt and 'VIDEO CLEAN' in txt
        assert 's1-abertura' in txt and '[00:00' in txt and 'Cada pessoa do time' in txt
        assert 'Conheca o sistema no link da descricao.' in txt
        assert 'sem narracao prevista' in txt
        assert not any(ord(c) > 0x2fff for c in txt), 'glifo nao latino na narracao'

        # 7. Painel das cinco cenas (K.3) com estado de validacao por cena.
        state = _http_json(f'{base}/api/works/preset?workId={WORK_ID}')
        assert state['hasPreset'] is True and state['persisted'] is True
        assert len(state['scenes']) == 5
        by_scene = {s['sceneId']: s for s in state['scenes']}
        assert all(s['validation'] == 'ready' for s in state['scenes']), by_scene
        assert by_scene['s1-abertura']['narration'].startswith('Cada pessoa')
        assert by_scene['s2-demonstracao']['narration'] == ''
        assert by_scene['s2-demonstracao']['slots'][0]['state'] == 'filled'
        filled = {f['id'] for f in by_scene['s1-abertura']['fields'] if f['state'] == 'filled'}
        assert {'hook-categoria', 'hook-titulo', 'hook-destaque'} <= filled
        brand_fields = {f['id']: f for f in by_scene['s5-encerramento']['fields']}
        assert brand_fields['marca-exibicao']['state'] == 'default', brand_fields['marca-exibicao']
        selo = next(s for s in by_scene['s5-encerramento']['slots'] if s['slotId'] == 'selo-encerramento')
        assert selo['state'] == 'filled' and selo['path'].endswith('selo.png'), selo
        assert state['preview']['animatedPreview']['available'] is False
        assert state['engine']['availability'] == 'ready', state['engine']

        # 8. K.6: saida so pela Fila de Producao, com o bloqueio da allowlist declarado.
        exp = state['export']
        assert exp['route'] == 'fila-de-producao' and exp['manualCommandAllowed'] is False
        assert exp['startEndpoint'] == '/api/queue/enqueue'
        assert exp['blocked'] is None and exp['blockMessage'] is None, exp
        assert {p['profileId'] for p in exp['profiles']} == {'facebook-reels-video',
                                                             'instagram-reels-video'}, exp['profiles']
        assert all(p['resolved'] and p['exportState'] == 'tool-export-observed' for p in exp['profiles'])
        assert exp['counts']['queued'] == 0 and exp['hasAttemptHistory'] is False
        assert exp['environment']['availability'] in ('ready', 'unavailable'), exp['environment']

        # 9. Revalidacao pela CLI da platform (mesma fonte, sem segunda implementacao).
        again = _http_json(f'{base}/api/presets/validate', 'POST', {'workId': WORK_ID})
        assert again['valid'] is True and again['exitCode'] == 0, again
        # A contagem da camada canonica inclui os campos nao editaveis do brand kit, que ela mesma
        # preenche a partir da definicao; o Studio grava na instancia so o que o operador escolheu.
        editable_gap = len([f for f in det['fields'] if not f['editable']])
        assert again['valueCount'] == len(used['instance']['values']) + editable_gap, again
        assert again['parameterCount'] == 23 and again['sceneCount'] == 5, again
        assert again['mediaSlotCount'] == 5, again
        plain = _http_json(f'{base}/api/works/create', 'POST', {
            'id': 'ci-preset-x', 'name': 'Trabalho sem modelo', 'project': project_path,
            'template': 'marca-salao', 'renderer': {'adapter': 'ffmpeg'},
        })
        assert plain['work'].get('preset') is None
        no_link = _http_json(f'{base}/api/works/preset?workId=ci-preset-x')
        assert no_link['hasPreset'] is False, no_link
        refused = _expect_error(f'{base}/api/presets/validate', {'workId': 'ci-preset-x'}, 404)
        assert refused['code'] == 'PRESET_WORK_UNLINKED', refused
        gone = _expect_error(f'{base}/api/presets/validate', {'workId': 'ci-preset-que-nao-existe'}, 404)
        assert gone['code'] == 'PRESET_WORK_UNLINKED', gone

        # 10. Reinicio: o vinculo do modelo e a instancia permanecem (K.1/K.3).
        studio.close()
        httpd.shutdown()
        httpd.server_close()
        httpd2, studio2 = video_studio.make_server(ROOT, args.port)
        threading.Thread(target=httpd2.serve_forever, daemon=True).start()
        try:
            reopened = _http_json(f'{base}/api/works/open?id={WORK_ID}')
            assert reopened['work']['preset']['presetId'] == PRESET_ID
            after = _http_json(f'{base}/api/works/preset?workId={WORK_ID}')
            assert len(after['scenes']) == 5 and after['persisted'] is True
            assert after['export']['blocked'] is None
            assert [s['slotId'] for s in after['instance']['media']] == [
                'midia-abertura', 'captura-principal', 'captura-recurso-a', 'captura-recurso-b',
                'selo-encerramento']
        finally:
            studio2.close()
            httpd2.shutdown()
            httpd2.server_close()

        # 11. Guardrail intocado: a camada informa o bloqueio, nunca o abre por conta propria.
        with open(GUARDRAILS, 'rb') as handle:
            assert hashlib.sha256(handle.read()).hexdigest() == guardrails_before

        print('studio-presets CI HTTP proof ok')
        print(json.dumps({
            'presetId': PRESET_ID, 'workId': WORK_ID,
            'instanceFile': work['preset']['instanceFile'],
            'narrationTextFile': work['preset']['narrationTextFile'],
            'valueCount': len(used['instance']['values']),
            'mediaCount': len(used['instance']['media']),
            'validateExitCode': used['validation']['exitCode'],
            'exportBlock': exp['blocked'],
            'environment': exp['environment']['availability'],
            'guardrailsUnchanged': True,
        }, ensure_ascii=False))
        return 0
    finally:
        try:
            studio.close()
        except Exception:
            pass
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', WORK_ID),
                      ignore_errors=True)
        for wid in NEGATIVE_WORKS:
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid),
                          ignore_errors=True)
        shutil.rmtree(media_abs, ignore_errors=True)
        if project_path:
            p_abs = render_local.fs_path(studio.confine(project_path))
            if os.path.exists(p_abs):
                try:
                    os.remove(p_abs)
                except OSError:
                    pass


if __name__ == '__main__':
    raise SystemExit(main())

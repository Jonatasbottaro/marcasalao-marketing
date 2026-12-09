"""Prova da matriz negativa de presets comerciais (CI, secao 18 N.5 da missao R4.2).

Executa os dez cenarios literais da missao — campo obrigatorio vazio, texto longo demais,
midia ausente, formato incorreto, arquivo invalido, id de preset inexistente, versao
incompativel, projeto modificado indevidamente, tenant incompativel e caminho de midia nao
autorizado — contra cada autoridade que hoje os atende: a rota oficial do Video Studio, a CLI
da platform (`validate-preset-cli` / `preset-catalog-cli`) e as camadas compiladas de
verificacao fisica e de integridade. Cada linha registra codigo e mensagem proprios.

O que nao e recusado por nenhuma autoridade nao vira aprovacao: sai em `lacunas` como defeito
declarado, com a autoridade que deveria atender. Nenhuma assercao existente e removida ou
enfraquecida; nenhuma allowlist, registro, template, definicao ou guardrail e tocado (os
hashes anterior/depois saem no relatorio).

Nada aqui renderiza, publica, agenda ou gera audio: nenhum cenario pede render, e a exportacao
continua bloqueada pela allowlist do tenant (decisao do titular).
"""

import argparse
import hashlib
import json
import os
import pathlib
import shutil
import socket
import struct
import subprocess
import sys
import threading
import urllib.error
import urllib.request
import zlib

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import render_local
import video_studio
from ci_studio_presets_proof import _expect_error, _http_json

PRESET_ID = 'pc-saas-product-showcase'
PRESET_VERSION = '1.0.0'
DEF_REL = os.path.join('presets', PRESET_ID, f'{PRESET_VERSION}.json')
TEMPLATE_DIR = 'renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase'
REGISTRY = 'platform/registry/preset-templates.json'
GUARDRAILS = 'tenants/marca-salao/guardrails.json'
CATALOG_CLI = os.path.join('platform', 'dist', 'src', 'preset-catalog-cli.js')
VALIDATE_CLI = os.path.join('platform', 'dist', 'src', 'validate-preset-cli.js')
DIST_SRC = os.path.join('platform', 'dist', 'src')

MEDIA_DIR = '.workspace/tmp/q03-n5-media'
TMP_DIR = '.workspace/tmp/q03-n5'
BASE_WORK = 'q03n-base'
NEGATIVE_WORKS = ('q03n-campo-vazio', 'q03n-texto-longo', 'q03n-midia-ausente', 'q03n-formato',
                  'q03n-arquivo-invalido', 'q03n-versao', 'q03n-tenant', 'q03n-caminho',
                  'q03n-origem')
ALL_WORKS = (BASE_WORK,) + NEGATIVE_WORKS

# Os dez cenarios da secao 18 N.5, na ordem literal da missao.
SCENARIOS = (
    'campo obrigatorio vazio', 'texto longo demais', 'midia ausente', 'formato incorreto',
    'arquivo invalido', 'id de preset inexistente', 'versao incompativel',
    'projeto modificado indevidamente', 'tenant incompativel', 'caminho de midia nao autorizado',
)

ROLES = ('midia-abertura', 'captura-principal', 'captura-recurso-a', 'captura-recurso-b',
         'selo-encerramento')


def _abs(rel):
    return render_local.fs_path(os.path.join(ROOT, *rel.split('/')))


def _work_dir(work_id):
    return os.path.join(ROOT, '.workspace', 'studio', 'works', work_id)


def _read(rel):
    with open(_abs(rel), 'rb') as handle:
        return handle.read()


def _tree_sha(rel_dir):
    """Hash agregado da arvore versionada: nome + bytes de cada arquivo, em ordem fixa."""
    digest = hashlib.sha256()
    base = _abs(rel_dir)
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames.sort()
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, base).replace(os.sep, '/')
            with open(full, 'rb') as handle:
                digest.update(rel.encode('utf-8'))
                digest.update(handle.read())
    return digest.hexdigest()


def _snapshot():
    return {
        'presetDef': hashlib.sha256(_read(DEF_REL)).hexdigest(),
        'registry': hashlib.sha256(_read(REGISTRY)).hexdigest(),
        'guardrails': hashlib.sha256(_read(GUARDRAILS)).hexdigest(),
        'templateTree': _tree_sha(TEMPLATE_DIR),
    }


# --------------------------------------------------------------- fixtures de bytes
# Mesmas assinaturas dos fixtures de platform/tests/preset-media-verify.test.ts: a matriz
# negativa precisa de imagem cujo subtipo farejado seja conhecido sem depender de FFmpeg.

def _png(width, height):
    head = b'\x89PNG\r\n\x1a\n' + struct.pack('>I', 13) + b'IHDR'
    head += struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0)
    head += struct.pack('>I', zlib.crc32(b'IHDR' + head[16:29]) & 0xffffffff)
    raw = b'\x00' * (width * 4)
    idat = zlib.compress(raw * max(height, 1), 9)
    return (head
            + struct.pack('>I', len(idat)) + b'IDAT' + idat
            + struct.pack('>I', zlib.crc32(b'IDAT' + idat) & 0xffffffff)
            + struct.pack('>I', 0) + b'IEND'
            + struct.pack('>I', zlib.crc32(b'IEND') & 0xffffffff))


def _jpeg(width, height):
    soi_app0 = bytes([0xff, 0xd8, 0xff, 0xe0, 0x00, 0x10, 0x4a, 0x46, 0x49, 0x46, 0x00,
                      0x01, 0x01, 0x00, 0x00, 0x01, 0x00, 0x01, 0x00, 0x00])
    sof = bytes([0xff, 0xc0]) + struct.pack('>H', 17) + bytes([8])
    sof += struct.pack('>HH', height, width) + bytes([3, 0x01, 0x22, 0x00, 0x02, 0x11, 0x01,
                                                      0x03, 0x11, 0x01])
    return soi_app0 + sof + bytes([0xff, 0xd9])


def _webp(width, height):
    body = bytearray(30)
    body[0:4] = b'RIFF'
    struct.pack_into('<I', body, 4, 22)
    body[8:12] = b'WEBP'
    body[12:16] = b'VP8X'
    struct.pack_into('<I', body, 16, 10)
    body[20:24] = bytes([0x10, 0, 0, 0])
    cw, ch = width - 1, height - 1
    body[24:27] = bytes([cw & 0xff, (cw >> 8) & 0xff, (cw >> 16) & 0xff])
    body[27:30] = bytes([ch & 0xff, (ch >> 8) & 0xff, (ch >> 16) & 0xff])
    return bytes(body)


def _mp4():
    return (struct.pack('>I', 32) + b'ftyp' + b'isom' + b'isom' + b'\x00' * 4 + b'isom'
            + b'\x00' * 20)


def _write_media(rel_in_media, data):
    path = _abs(f'{MEDIA_DIR}/{rel_in_media}')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as handle:
        handle.write(data)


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
    return [{'slotId': slot, 'path': f'{MEDIA_DIR}/{slot}.png',
             'origin': 'tenant-asset-library' if slot == 'selo-encerramento' else 'screen-capture'}
            for slot in ROLES]


def _use_body(**over):
    body = {'presetId': PRESET_ID, 'workId': 'q03n-x', 'profileIds': ['instagram-reels-video'],
            'values': _values(), 'media': _media()}
    body.update(over)
    return body


# ------------------------------------------------------------------------ autoridades

def _port_is_free(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(('127.0.0.1', port)) != 0


def _run_cli(*argv):
    res = subprocess.run(['node', *argv], cwd=ROOT,
                         capture_output=True, text=True, timeout=180, encoding='utf-8')
    return res


def _cli_validate(instance_obj, label):
    """Instancia sintetica no tmp da tarefa; a CLI nao abre midia, so confere o contrato."""
    path = _abs(f'{TMP_DIR}/inst-{label}.json')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as handle:
        json.dump(instance_obj, handle, ensure_ascii=False, indent=1, sort_keys=True)
    res = _run_cli(VALIDATE_CLI, '--preset', DEF_REL, '--instance', f'{TMP_DIR}/inst-{label}.json',
                   '--json')
    try:
        payload = json.loads(res.stdout)
    except (json.JSONDecodeError, ValueError):
        payload = {'raw': res.stdout.strip()[:400], 'stderr': res.stderr.strip()[:400]}
    codes = [e['code'] for e in payload.get('errors') or []]
    messages = [e.get('message') or '' for e in payload.get('errors') or []]
    return {'exit': res.returncode, 'valid': payload.get('valid'), 'codes': codes,
            'messages': messages}


def _cli_catalog(*argv):
    res = _run_cli(CATALOG_CLI, *argv)
    try:
        payload = json.loads(res.stdout)
    except (json.JSONDecodeError, ValueError):
        payload = None
    return {'exit': res.returncode, 'payload': payload,
            'stderr': ' '.join(res.stderr.split())[:300]}


def _node(script, payload):
    """Chama os modulos compilados da platform (autoridade real das camadas fisica/integridade)."""
    res = subprocess.run(['node', '--input-type=module', '-e', script], cwd=ROOT, input=json.dumps(payload),
                         capture_output=True, text=True, timeout=240, encoding='utf-8')
    if res.returncode != 0:
        raise RuntimeError(f'node harness falhou ({res.returncode}): {res.stderr[:800]}')
    return json.loads(res.stdout)


_PHYSICAL_SCRIPT = r'''
import { readFileSync } from 'node:fs'
import { verifyPresetMediaFiles } from %(media)s
import { validatePresetDefinition } from %(validate)s
import { hashNativeProjectDirectory } from %(integrity)s

const input = JSON.parse(readFileSync(0, 'utf8'))
const definition = validatePresetDefinition(JSON.parse(readFileSync(input.defPath, 'utf8')))
if (!definition.ok) {
    console.log(JSON.stringify({ error: 'definicao-base-recusada', code: definition.failureCode }))
} else {
    const media = input.mediaCases.map((caseItem) => {
        const result = verifyPresetMediaFiles(definition.preset, {
            schemaVersion: 1, id: 'q03-n5', campaignId: 'c-2026-12-q03', presetId: definition.preset.id,
            presetVersion: definition.preset.version, tenant: definition.preset.composition.tenant,
            profileIds: definition.preset.compatibility.outputProfiles.map((p) => p.profileId),
            values: {}, media: [{ slotId: caseItem.slotId, type: caseItem.type, path: caseItem.path,
                                  origin: caseItem.origin }],
        }, { stagingRoot: input.stagingRoot })
        return result.ok
            ? { name: caseItem.name, refused: false, ok: true }
            : { name: caseItem.name, refused: true, code: result.failureCode, subject: result.subject,
                message: result.message }
    })
    const drift = input.driftCases.map((caseItem) => {
        const hashed = hashNativeProjectDirectory(caseItem.dir)
        if (!hashed.ok) {
            return { name: caseItem.name, refused: true, code: hashed.failureCode, message: hashed.message }
        }
        return { name: caseItem.name, refused: false, contentSha256: hashed.value.contentSha256,
                 files: hashed.value.files.length }
    })
    console.log(JSON.stringify({ media, drift }))
}
'''


def _physical_script():
    def uri(name):
        return pathlib.Path(os.path.join(ROOT, DIST_SRC, name)).as_uri()

    return (_PHYSICAL_SCRIPT
            % {'media': json.dumps(uri('preset-media-verify.js')),
               'validate': json.dumps(uri('validate-preset.js')),
               'integrity': json.dumps(uri('preset-integrity.js'))})


# -------------------------------------------------------------------------- matriz

def _row(rows, scenario, authority, code, message, refused, note=''):
    rows.append({'cenario': scenario, 'autoridade': authority, 'recusa': refused,
                 'codigo': code, 'mensagem': message, 'nota': note})
    flag = 'RECUSA' if refused else 'ACEITO'
    print(f'  [{flag}] {scenario} :: {authority} :: {code or "-"} :: {(message or "")[:110]}')


def _route_refusal(rows, scenario, base, work_id, body, expected_status, expect_code=None,
                   needle=None, authority_label='rota oficial /api/presets/use'):
    """Executa a rota, exige recusa com codigo+mensagem e confere que nada ficou no disco."""
    payload = _expect_error(f'{base}/api/presets/use', body, expected_status)
    code = payload.get('code')
    message = payload.get('error') or payload.get('message') or ''
    if expect_code:
        assert code == expect_code, (scenario, code, expect_code, message)
    if needle:
        assert needle in json.dumps(payload, ensure_ascii=False), (scenario, needle, message)
    left = os.path.isdir(_work_dir(work_id))
    refused = bool(code) and bool(message.strip())
    _row(rows, scenario, authority_label, code, message, refused,
         f'HTTP {expected_status}; trabalho na disco apos recusa: {left}')
    return payload, left


def main(argv=None):
    parser = argparse.ArgumentParser(description='Matriz negativa de presets comerciais (N.5)')
    parser.add_argument('--port', type=int, default=8812)
    args = parser.parse_args(argv)

    if not _port_is_free(args.port):
        print(json.dumps({'result': 'PORT_BUSY', 'port': args.port,
                          'next': 'reenvie com --port em outra porta; nao ha segundo servidor'}))
        return 3
    for mod in ('preset-media-verify.js', 'validate-preset-cli.js', 'preset-catalog-cli.js'):
        if not os.path.isfile(os.path.join(ROOT, DIST_SRC, mod)):
            print(json.dumps({'result': 'BUILD_MISSING', 'missing': mod,
                              'next': 'npm run build em platform/ antes da matriz'}))
            return 3

    rows, left_dirs = [], []
    shutil.rmtree(_abs(MEDIA_DIR), ignore_errors=True)
    shutil.rmtree(_abs(TMP_DIR), ignore_errors=True)
    for wid in ALL_WORKS:
        shutil.rmtree(_work_dir(wid), ignore_errors=True)
    before = _snapshot()
    os.makedirs(_abs(TMP_DIR), exist_ok=True)

    # Midias validas para o cenario de controle: PNG de verdade, 1080x1920, dentro da raiz.
    for slot in ROLES:
        _write_media(f'{slot}.png', _png(1080, 1920))
    # Casos negativos de arquivo: texto como imagem e video em espaco de imagem.
    _write_media('lixo.png', b'isto nao e uma imagem, e texto puro de teste negativo')
    _write_media('clipe.mp4', _mp4())
    # Raiz de staging da camada fisica, separada da area do Studio.
    staging = _abs(f'{TMP_DIR}/staging')
    os.makedirs(os.path.join(staging, 'midia'), exist_ok=True)
    with open(os.path.join(staging, 'midia', 'ok.png'), 'wb') as handle:
        handle.write(_png(1080, 1920))
    with open(os.path.join(staging, 'midia', 'lixo.png'), 'wb') as handle:
        handle.write(b'isto nao e uma imagem, e texto puro de teste negativo')
    with open(os.path.join(staging, 'midia', 'jpeg-disfarcado.png'), 'wb') as handle:
        handle.write(_jpeg(1080, 1920))
    with open(os.path.join(staging, 'midia', 'fora-da-lista.gif'), 'wb') as handle:
        handle.write(b'GIF89a' + b'\x00' * 40)

    base = f'http://127.0.0.1:{args.port}'
    httpd, studio = video_studio.make_server(ROOT, args.port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    project_path, instance_doc, tamper = None, None, {}
    try:
        # Aplicacao oficial de controle: sem ela as instancias sinteticas da CLI seriam
        # adivinhacao, e a missao veta segunda fonte de verdade.
        proj_res = _http_json(f'{base}/api/projects/create', 'POST', {
            'schemaVersion': 1, 'id': 'q03n-proj', 'name': 'Q03 N.5', 'locale': 'pt-BR',
            'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao', 'assetRoot': MEDIA_DIR,
            'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
            'outputProfiles': ['instagram-reels-video'],
        })
        project_path = proj_res['path']
        used = _http_json(f'{base}/api/presets/use', 'POST', _use_body(
            workId=BASE_WORK, project=project_path,
            narration={'midia-abertura': 'Painel de controle da equipe na semana.'}))
        instance_abs = render_local.fs_path(studio.confine_workspace(used['work']['preset']['instanceFile']))
        with open(instance_abs, encoding='utf-8') as handle:
            instance_doc = json.load(handle)
        # Fato de partida das linhas de CLI: a instancia que a propria rota gravou foi aceita
        # pela CLI da platform. Sem isso as mutacoes abaixo seriam suposicao.
        ctrl = (used['work']['preset'].get('lastValidation') or {})
        _row(rows, '_controle', 'rota oficial + CLI validate-preset', f'exit {ctrl.get("exitCode")}',
             f'instancia de controle revision={used["work"]["preset"].get("revision")} '
             f'valid={ctrl.get("valid")} valores={ctrl.get("valueCount")}',
             ctrl.get('valid') is True, 'base das dez mutacoes abaixo')

        # 1. Campo obrigatorio vazio.
        body = _use_body(workId='q03n-campo-vazio', project=project_path,
                         values={k: v for k, v in _values().items() if k != 'hook-titulo'})
        _, left = _route_refusal(rows, SCENARIOS[0], base, 'q03n-campo-vazio', body, 400,
                                 'PRESET_INSTANCE_INVALID', 'campo obrigatorio')
        left_dirs.append(('1', left))
        cli = _cli_validate({**instance_doc, 'values': {k: v for k, v in instance_doc['values'].items()
                                                        if k != 'hook-titulo'}}, 'campo-vazio')
        _row(rows, SCENARIOS[0], 'CLI validate-preset', (cli['codes'] or [None])[0],
             (cli['messages'] or [''])[0], bool(cli['codes']), f'exit {cli["exit"]}')

        # 2. Texto longo demais.
        body = _use_body(workId='q03n-texto-longo', project=project_path,
                         values=dict(_values(), **{'hook-titulo': 'X' * 40}))
        _, left = _route_refusal(rows, SCENARIOS[1], base, 'q03n-texto-longo', body, 400,
                                 'PRESET_INSTANCE_INVALID', 'limite e 20')
        left_dirs.append(('2', left))
        cli = _cli_validate({**instance_doc, 'values': {**instance_doc['values'],
                                                        'hook-titulo': 'X' * 40}}, 'texto-longo')
        _row(rows, SCENARIOS[1], 'CLI validate-preset', (cli['codes'] or [None])[0],
             (cli['messages'] or [''])[0], bool(cli['codes']), f'exit {cli["exit"]}')

        # 3. Midia ausente.
        body = _use_body(workId='q03n-midia-ausente', project=project_path,
                         media=[m for m in _media() if m['slotId'] != 'captura-principal'])
        _, left = _route_refusal(rows, SCENARIOS[2], base, 'q03n-midia-ausente', body, 400,
                                 'PRESET_INSTANCE_INVALID', 'midia obrigatoria')
        left_dirs.append(('3', left))
        cli = _cli_validate({**instance_doc, 'media': [m for m in instance_doc['media']
                                                       if m['slotId'] != 'captura-principal']},
                            'midia-ausente')
        _row(rows, SCENARIOS[2], 'CLI validate-preset', (cli['codes'] or [None])[0],
             (cli['messages'] or [''])[0], bool(cli['codes']), 'slot obrigatorio sem midia')

        # 4. Formato incorreto (video em espaco de imagem).
        body = _use_body(workId='q03n-formato', project=project_path,
                         media=[dict(m, **({'path': f'{MEDIA_DIR}/clipe.mp4'}
                                           if m['slotId'] == 'captura-recurso-a' else {}))
                                for m in _media()])
        _, left = _route_refusal(rows, SCENARIOS[3], base, 'q03n-formato', body, 400,
                                 'PRESET_INSTANCE_INVALID', 'formato incompativel')
        left_dirs.append(('4', left))
        cli = _cli_validate({**instance_doc, 'media': [
            dict(m, **({'type': 'video', 'path': 'clipe.mp4'} if m['slotId'] == 'captura-recurso-a' else {}))
            for m in instance_doc['media']]}, 'formato')
        _row(rows, SCENARIOS[3], 'CLI validate-preset', (cli['codes'] or [None])[0],
             (cli['messages'] or [''])[0], bool(cli['codes']), 'tipo fora do aceito pelo slot')

        # 5. Arquivo invalido. A rota nao abre bytes: o que ela recusa e o que ela aceita e o
        #    estado medido desta matriz; a recusa fisica e da camada compilada.
        control_route = _http_json(f'{base}/api/works/preset?workId={BASE_WORK}')
        assert control_route['hasPreset'] is True
        try:
            accepted = _http_json(f'{base}/api/presets/use', 'POST', _use_body(
                workId='q03n-arquivo-invalido', project=project_path,
                media=[dict(_media()[1], path=f'{MEDIA_DIR}/lixo.png')] + _media()[2:]))
            refused_route, detail = False, f'rota aceitou bytes nao-imagem (valid=' \
                                        f'{accepted["validation"]["valid"]})'
        except urllib.error.HTTPError as exc:
            payload = json.loads(exc.read().decode('utf-8'))
            refused_route, detail = True, f'HTTP {exc.code} {payload.get("code")}'
        _row(rows, SCENARIOS[4], 'rota oficial /api/presets/use', 'PRESET_MEDIA_TYPE_MISMATCH'
             if refused_route else 'LACUNA-DE-ROTA', detail, refused_route,
             'a rota confere extensao, nao bytes (CLI da platform declara "nao abre midia")')
        cli = _cli_validate({**instance_doc, 'media': [
            dict(m, **({'path': 'lixo.png'} if m['slotId'] == 'captura-principal' else {}))
            for m in instance_doc['media']]}, 'arquivo-invalido')
        _row(rows, SCENARIOS[4], 'CLI validate-preset', (cli['codes'] or [None])[0],
             (cli['messages'] or [''])[0], bool(cli['codes']),
             'contrato de dados: PNG com extensao .png e aceito sem abrir o arquivo')

        # 6. ID de preset inexistente.
        try:
            payload = _expect_error(f'{base}/api/presets/use',
                                    _use_body(presetId='pc-que-nao-existe'), 404)
            _row(rows, SCENARIOS[5], 'rota oficial /api/presets/use', payload.get('code'),
                 payload.get('error') or payload.get('message'), True, 'HTTP 404')
        except AssertionError as exc:
            _row(rows, SCENARIOS[5], 'rota oficial /api/presets/use', None, str(exc), False,
                 'id inexistente foi aceito')
        cat = _cli_catalog('--preset', 'pc-que-nao-existe', '--root', '.', '--json')
        _row(rows, SCENARIOS[5], 'CLI preset-catalog', f'exit {cat["exit"]}',
             cat['stderr'] or 'sem saida', cat['exit'] != 0, 'catalogo nao inventa preset')

        # 7. Versao incompativel.
        _, left = _route_refusal(rows, SCENARIOS[6], base, 'q03n-versao',
                                 _use_body(workId='q03n-versao', version='9.9.9'), 404,
                                 'PRESET_VERSION_NOT_FOUND', '9.9.9')
        left_dirs.append(('7', left))
        cli = _cli_validate({**instance_doc, 'presetVersion': '9.9.9'}, 'versao')
        _row(rows, SCENARIOS[6], 'CLI validate-preset', (cli['codes'] or [None])[0],
             (cli['messages'] or [''])[0], bool(cli['codes']), 'instancia pinada em outra versao')

        # 8. Projeto modificado indevidamente: a instancia gravada muda por fora do editor.
        assert instance_doc, 'sem instancia de controle nao ha cenario 8'
        with open(instance_abs, 'rb') as handle:
            tamper['original'] = handle.read()
        drifted = json.loads(tamper['original'].decode('utf-8'))
        drifted['values']['hook-titulo'] = 'Titulo trocado por fora do Studio'
        with open(instance_abs, 'w', encoding='utf-8', newline='\n') as handle:
            json.dump(drifted, handle, ensure_ascii=False, indent=2)
        panel = _http_json(f'{base}/api/works/preset?workId={BASE_WORK}')
        warned = any('mudou fora do editor' in w for w in panel.get('warnings') or [])
        _row(rows, SCENARIOS[7], 'rota oficial /api/works/preset',
             'PRESET_INSTANCE_DRIFT_DETECTED' if warned else 'LACUNA-DE-ROTA',
             ' | '.join(panel.get('warnings') or []) or 'painel nao percebeu a alteracao',
             warned, f'identity.matches={panel["identity"]["matches"]}; '
                     f'gravado={panel["identity"]["manifestSha256"] is not None}')
        with open(instance_abs, 'wb') as handle:
            handle.write(tamper['original'])
        restored = _http_json(f'{base}/api/works/preset?workId={BASE_WORK}')
        assert restored['identity']['matches'] is True, restored['identity']
        cat = _cli_catalog('--preset', PRESET_ID, '--version', PRESET_VERSION, '--root', '.', '--json')
        auth = ((cat['payload'] or {}).get('integrity') or {}).get('authorization')
        _row(rows, SCENARIOS[7], 'CLI preset-catalog',
             f'integrity.authorization={auth}', f'exit {cat["exit"]}; {cat["stderr"] or auth}',
             auth == 'not-allowlisted',
             'adicionar hash a allowlist e decisao do titular; a matriz nao toca o registro')

        # 9. Tenant incompativel.
        _, left = _route_refusal(rows, SCENARIOS[8], base, 'q03n-tenant',
                                 _use_body(workId='q03n-tenant', project=project_path,
                                           tenantId='multitrack-hub'), 400, 'PRESET_TENANT_MISMATCH',
                                 None)
        left_dirs.append(('9', left))
        cli = _cli_validate({**instance_doc, 'tenant': 'multitrack-hub'}, 'tenant')
        _row(rows, SCENARIOS[8], 'CLI validate-preset', (cli['codes'] or [None])[0],
             (cli['messages'] or [''])[0], bool(cli['codes']), 'instancia de outro tenant')

        # 10. Caminho de midia nao autorizado (traversal) e origem nao admitida.
        _, left = _route_refusal(rows, SCENARIOS[9], base, 'q03n-caminho', _use_body(
            workId='q03n-caminho', project=project_path,
            media=[dict(m, **({'path': '../../fora-do-projeto.png'} if m['slotId'] == 'captura-principal' else {}))
                   for m in _media()]), 400, 'PRESET_INSTANCE_INVALID', 'fora da raiz')
        left_dirs.append(('10', left))
        _, _ = _route_refusal(rows, SCENARIOS[9], base, 'q03n-origem', _use_body(
            workId='q03n-origem', project=project_path,
            media=[dict(m, **({'origin': 'foto-externa'} if m['slotId'] == 'captura-principal' else {}))
                   for m in _media()]), 400, None, 'origem',
            authority_label='rota oficial /api/presets/use (origem)')
        cli = _cli_validate({**instance_doc, 'media': [
            dict(m, **({'path': '../../fora.png'} if m['slotId'] == 'captura-principal' else {}))
            for m in instance_doc['media']]}, 'caminho')
        _row(rows, SCENARIOS[9], 'CLI validate-preset', (cli['codes'] or [None])[0],
             (cli['messages'] or [''])[0], bool(cli['codes']), 'caminho fora da forma relativa')

        # Camada fisica: a unica autoridade que abre bytes hoje.
        physical = _node(_physical_script(), {
            'defPath': _abs(DEF_REL),
            'stagingRoot': staging,
            'mediaCases': [
                {'name': 'controle png', 'slotId': 'captura-principal', 'type': 'image',
                 'path': 'midia/ok.png', 'origin': 'screen-capture'},
                {'name': 'arquivo ausente', 'slotId': 'captura-principal', 'type': 'image',
                 'path': 'midia/nao-existe.png', 'origin': 'screen-capture'},
                {'name': 'bytes nao-imagem', 'slotId': 'captura-principal', 'type': 'image',
                 'path': 'midia/lixo.png', 'origin': 'screen-capture'},
                {'name': 'A-04 jpeg como .png', 'slotId': 'captura-principal', 'type': 'image',
                 'path': 'midia/jpeg-disfarcado.png', 'origin': 'screen-capture'},
                {'name': 'extensao fora da lista', 'slotId': 'captura-principal', 'type': 'image',
                 'path': 'midia/fora-da-lista.gif', 'origin': 'screen-capture'},
                {'name': 'traversal', 'slotId': 'captura-principal', 'type': 'image',
                 'path': '../fora.png', 'origin': 'screen-capture'},
                {'name': 'origem nao admitida', 'slotId': 'captura-principal', 'type': 'image',
                 'path': 'midia/ok.png', 'origin': 'foto-externa'},
            ],
            'driftCases': [
                {'name': 'template real', 'dir': _abs(TEMPLATE_DIR)},
            ],
        })
        by_name = {c['name']: c for c in physical['media']}
        assert by_name['controle png'].get('ok') is True, 'o controle valido da camada fisica recuou'
        for scenario_index, case_name in ((2, 'arquivo ausente'), (3, 'extensao fora da lista'),
                                          (4, 'bytes nao-imagem'), (4, 'A-04 jpeg como .png'),
                                          (9, 'traversal'), (9, 'origem nao admitida')):
            case = by_name[case_name]
            _row(rows, SCENARIOS[scenario_index], 'camada fisica verifyPresetMediaFiles',
                 case.get('code'), case.get('message'), case.get('refused'), case_name)
        drift = physical['drift'][0]
        allow = json.loads(_read(GUARDRAILS).decode('utf-8'))
        listed = drift.get('contentSha256') in (allow.get('hyperframes') or {}).get(
            'nativeProjectSha256Allowlist', [])
        _row(rows, SCENARIOS[7], 'camada de integridade hashNativeProjectDirectory',
             'PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED' if not listed else 'EM-ALLOWLIST',
             f'hash recalculado do projeto nativo {drift.get("contentSha256")} em '
             f'{drift.get("files")} arquivos; presente na allowlist do tenant: {listed}',
             not listed, 'a autoridade e a projecao de conteudo recalculada, nao o hash declarado')

        # Consistencia da matriz: dez cenarios, cada um com ao menos uma recusa medida.
        covered = {r['cenario'] for r in rows if r['recusa']}
        missing = [s for s in SCENARIOS if s not in covered]
        assert not missing, f'cenarios sem nenhuma recusa medida: {missing}'
        lacunas = [r for r in rows if not r['recusa']]
        after = _snapshot()
        unchanged = all(before[k] == after[k] for k in before)
        assert unchanged, {'motivo': 'arquivo versionado mudou durante a matriz', 'antes': before,
                           'depois': after}
        live = sorted(w for w in ALL_WORKS if os.path.isdir(_work_dir(w)))

        print('q03 n.5 matriz negativa ok')
        print('LINHAS ' + json.dumps(rows, ensure_ascii=False))
        print(json.dumps({
            'porta': args.port, 'preset': f'{PRESET_ID}@{PRESET_VERSION}',
            'cenarios': len(SCENARIOS), 'linhas': len(rows),
            'recusas': len([r for r in rows if r['recusa']]),
            'aceitos': len(lacunas),
            'lacunas': [f'{l["cenario"]} :: {l["autoridade"]}' for l in lacunas],
            'hashes': before, 'guardrailsUnchanged': True, 'worksDuringRun': live,
        }, ensure_ascii=False, indent=1))
        return 0
    finally:
        try:
            studio.close()
        except Exception:
            pass
        httpd.shutdown()
        httpd.server_close()
        for wid in ALL_WORKS:
            shutil.rmtree(_work_dir(wid), ignore_errors=True)
        shutil.rmtree(_abs(MEDIA_DIR), ignore_errors=True)
        shutil.rmtree(_abs(TMP_DIR), ignore_errors=True)
        if project_path:
            try:
                p_abs = render_local.fs_path(studio.confine(project_path))
                if os.path.exists(p_abs):
                    os.remove(p_abs)
            except OSError:
                pass
        # Prova de limpeza so vale se o corpo rodou sem excecao: nao mascara falha da matriz.
        if sys.exc_info()[1] is None:
            residue = sorted(w for w in ALL_WORKS if os.path.isdir(_work_dir(w)))
            leftover = [t for t in (MEDIA_DIR, TMP_DIR) if os.path.exists(_abs(t))]
            assert not residue, f'residuo de trabalho no disco: {residue}'
            assert not leftover, f'pasta temporaria da matriz permaneceu: {leftover}'
            print('q03 n.5 limpeza confirmada: nenhum trabalho nem pasta temporaria da matriz no disco')


if __name__ == '__main__':
    raise SystemExit(main())

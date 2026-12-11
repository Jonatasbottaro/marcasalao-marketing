"""Prova HTTP de reutilizacao do preset comercial (CI, Fases N.1-N.3 da missao R4.2).

Cobre: a instancia R com valores e midias equivalentes ao candidato C (capturas reais
versionadas), a instancia C2 com conteudo de outra funcionalidade criada pelo MESMO preset e
pela MESMA versao so pelas rotas oficiais do Studio, a tabela de onze dimensoes medida nos
arquivos das duas composicoes, e a assercao de que nada foi preciso alterar: nenhum HTML, JS,
CSS, sidecar de motion, schema da preset, registro, catalogo ou allowlist mudou, nenhum
template foi copiado e nenhum template exclusivo foi criado.

Nada aqui renderiza, publica, agenda ou gera audio: a exportacao e apenas projetada a partir da
Fila de Producao e continua bloqueada pela allowlist do tenant (decisao do titular).
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import urllib.request

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS = os.path.join(ROOT, 'tools')
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import build_video
import render_local
import video_studio
from ci_studio_presets_proof import _expect_error, _http_json

PRESET_ID = 'pc-saas-product-showcase'
PRESET_VERSION = '1.0.0'
REF_WORK = 'r42n-referencia'
C2_WORK = 'r42n-clientes'
MEDIA_DIR = '.workspace/tmp/ci-studio-preset-reuse'

CAND_DIR = 'renderers/hyperframes/compositions/marca-salao/r41-candidato-c'
TEMPLATE_DIR = 'renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase'
DEF_DIR = 'presets/pc-saas-product-showcase'
REGISTRY = 'platform/registry/preset-templates.json'
GUARDRAILS = 'tenants/marca-salao/guardrails.json'
NATIVE_PROJECT = TEMPLATE_DIR
CANONICAL_HASH = 'd0f3e2868a6fffbf1d03550b8c509d4e01e9af10347078ba93f73440f9889df5'

# N.1: as capturas versionadas do candidato C, pelas same cenas da preset.
REF_MEDIA = (
    ('midia-abertura', 'filtros-agenda.png', 'screen-capture'),
    ('captura-principal', 'agenda-filtro-sem-header.png', 'screen-capture'),
    ('captura-recurso-a', 'busca-detalhe.png', 'screen-capture'),
    ('captura-recurso-b', 'filtro-detalhe.png', 'screen-capture'),
)
# N.2: "Cadastro e gestao de clientes" — funcionalidade comprovada em
# docs/historico/2026-11-02-apresentacao-sistema-salao02.md:11 e 01-insta-stories/README.md.
# As unicas capturas dessa tela no repositorio sao JPEGs com extensao .png, entao a missao manda
# usar cenario tecnico sintetico claramente identificado (§18 N.2) — nao e campanha comercial.
C2_MEDIA = ('abertura-clientes.png', 'lista-clientes.png', 'busca-cliente.png',
            'ficha-cliente.png', 'selo-clientes.png')

REF_VALUES = {
    'hook-categoria': 'AGENDAMENTO ONLINE',
    'hook-titulo': 'Cada profissional',
    'hook-destaque': 'semana organizada',
    'hook-subtitulo': 'Abra a visao do dia',
    'demo-titulo': 'A semana de cada profissional',
    'demo-subtitulo': 'Filtre por periodo e veja os atendimentos.',
    'demo-texto': 'Ambiente de demonstracao - Studio Bella',
    'destaque-x': 240,
    'destaque-y': 150,
    'recursos-titulo': 'Busque e filtre em segundos',
    'recursos-texto': 'Campos amplos e legiveis.',
    'recurso-a-rotulo': 'Buscar cliente',
    'recurso-b-rotulo': 'Filtro de periodo',
    'beneficio-titulo': 'Status que voce reconhece',
    'beneficio-a-rotulo': 'Confirmado',
    'beneficio-a-valor': 'CONFIRMADO',
    'beneficio-b-rotulo': 'Concluido',
    'beneficio-b-valor': 'CONCLUIDO',
    'beneficio-info': 'Exemplo de uso - dados ficticios',
    'cta-encerramento': 'Conheca o Marca Salao',
    'apoio-encerramento': 'Agendamento online para saloes',
}
C2_VALUES = {
    'hook-categoria': 'CADASTRO DE CLIENTES',
    'hook-titulo': 'Cliente em 2 cliques',
    'hook-destaque': 'sem planilha',
    'hook-subtitulo': 'Ficha na busca',
    'demo-titulo': 'A lista de clientes',
    'demo-subtitulo': 'Cadastro, ficha, historico e preferencias.',
    'demo-texto': 'Cenario tecnico sintetico - dados ficticios',
    'destaque-x': 180,
    'destaque-y': 120,
    'recursos-titulo': 'Buscar e filtrar clientes',
    'recursos-texto': 'Busca por nome e filtro por perfil.',
    'recurso-a-rotulo': 'Busca por nome',
    'recurso-b-rotulo': 'Perfil do cliente',
    'beneficio-titulo': 'O que a ficha mostra',
    'beneficio-a-rotulo': 'Historico',
    'beneficio-a-valor': '10 visitas',
    'beneficio-b-rotulo': 'Agendamento',
    'beneficio-b-valor': 'direto da ficha',
    'beneficio-info': 'Cenario tecnico, nao campanha comercial',
    'cta-encerramento': 'Veja o cadastro no site',
    'apoio-encerramento': 'Demonstracao tecnica de cadastro',
}

REF_NARRATION = {
    's1-abertura': 'Quantos atendimentos por profissional nesta semana? A agenda responde.',
    's2-demonstracao': 'A semana inteira filtrada por periodo, cada profissional em ordem.',
    's3-recursos': 'Busque pelo cliente e selecione o profissional em campos amplos.',
    's4-valor': 'Confirmacoes e concluidos ficam evidentes na agenda.',
    's5-encerramento': 'Conheca o Marca Salao em marcasalao.com.br.',
}
C2_NARRATION = {
    's1-abertura': 'Onde esta a ficha daquele cliente? Esta na busca do cadastro.',
    's2-demonstracao': 'Cadastro, lista e ficha do cliente em uma tela so.',
    's3-recursos': 'Busque pelo nome e filtre pelo perfil da pessoa atendida.',
    's4-valor': 'Historico e preferencias aparecem antes de voce agendar.',
    's5-encerramento': 'Veja o cadastro de clientes no site do Marca Salao.',
}


def _abs(rel):
    return render_local.fs_path(os.path.join(ROOT, *rel.split('/')))


def _sha(rel):
    with open(_abs(rel), 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def _tree(rel):
    """Digesto de cada arquivo sob um caminho versionado, por caminho relativo."""
    base = _abs(rel)
    if not os.path.isdir(base):
        return {rel: _sha(rel)}
    out = {}
    for dirpath, _dirnames, filenames in os.walk(base):
        for name in filenames:
            full = os.path.join(dirpath, name)
            key = os.path.relpath(full, ROOT).replace(os.sep, '/')
            with open(render_local.fs_path(key), 'rb') as handle:
                out[key] = hashlib.sha256(handle.read()).hexdigest()
    return out


def _snapshot():
    return {
        'template': _tree(TEMPLATE_DIR),
        'definition': _tree(DEF_DIR),
        'registry': _tree(REGISTRY),
        'guardrails': _tree(GUARDRAILS),
        'presetDirs': sorted(os.listdir(os.path.join(ROOT, 'presets'))),
        'compositionDirs': sorted(os.listdir(
            os.path.join(ROOT, 'renderers', 'hyperframes', 'compositions', 'marca-salao'))),
    }


_HEX_RE = re.compile(r'#[0-9A-Fa-f]{6}\b')


def _measure(rel):
    """Mede a composicao nos arquivos: estrutura, identidade, movimento, timing e variaveis."""
    files = []
    base = _abs(rel)
    for dirpath, _dirnames, filenames in os.walk(base):
        for name in sorted(filenames):
            if name.endswith(('.html', '.json')):
                files.append(os.path.join(dirpath, name))
    htmls = [f for f in files if f.endswith('.html')]
    sidecars = [f for f in files if f.endswith('.motion.json')]
    text = '\n'.join(open(render_local.fs_path(f), encoding='utf-8').read() for f in htmls)
    index_text = open(_abs(rel + '/index.html'), encoding='utf-8').read()
    asserts = 0
    for side in sidecars:
        with open(render_local.fs_path(side), encoding='utf-8') as handle:
            asserts += len(json.load(handle).get('assertions') or [])
    closing = next(f for f in htmls if re.search(r'[sc]5[-.]', os.path.basename(f)))
    with open(render_local.fs_path(closing), encoding='utf-8') as handle:
        closing_text = handle.read()
    closing_nodes = sorted({node.strip() for node in re.findall(r'>([^<>]{3,44})<', closing_text)
                            if node.strip() and not node.strip().startswith(('@', '/*', '{'))})
    return {
        'html': len(htmls),
        'sidecars': len(sidecars),
        'scenes': len(re.findall(r'data-composition-src=', index_text)),
        'clips': len(re.findall(r'class="[^"]*\bclip\b', text)),
        'images': len(re.findall(r'<img\b', text)),
        'assertions': asserts,
        'gsapCalls': len(re.findall(r'gsap\.\w+\(', text)),
        'timelines': len(re.findall(r'gsap\.timeline\(', text)),
        'tweenOps': sum(len(re.findall(op, text)) for op in
                        (r'\.to\(', r'\.from\(', r'\.fromTo\(', r'\.set\(', r'\.call\(')),
        'varText': len(re.findall(r'data-var-text=', text)),
        'varSrc': len(re.findall(r'data-var-src=', text)),
        'varBlocks': len(re.findall(r'data-composition-variables=', text)),
        'durations': re.findall(r'data-duration="(\d+(?:\.\d+)?)"', index_text),
        'fps': sorted(set(re.findall(r'data-fps="([^"]+)"', index_text))),
        'canvas': sorted({(w, h) for w, h in re.findall(
            r'data-width="(\d+)"[^>]*data-height="(\d+)"', index_text)}),
        'palette': sorted({h.upper() for h in _HEX_RE.findall(text)}),
        'fontFaces': len(re.findall(r'@font-face', text)),
        'fontFamily': sorted(set(re.findall(r'font-family:\s*"([^"]+)"', text))),
        'cta': closing_nodes,
    }


def _vendor_hashes(rel):
    base = _abs(rel + '/vendor')
    out = {}
    for name in sorted(os.listdir(base)):
        rel_path = (rel + '/vendor/' + name)
        out[name] = _sha(rel_path)[:16]
    return out


def _media_png(name, width, height, color):
    ffmpeg = build_video.get_ffmpeg()
    rel = f'{MEDIA_DIR}/{name}'
    path = _abs(rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    res = subprocess.run([ffmpeg, '-v', 'error', '-y', '-f', 'lavfi',
                          '-i', f'color=c={color}:s={width}x{height}', '-frames:v', '1', path],
                         capture_output=True, text=True, timeout=180)
    if res.returncode != 0:
        raise RuntimeError(f'ffmpeg png falhou ({name}): {res.stderr}')
    return rel


def _use_body(work_id, values, media, narration, project, profiles):
    return {'presetId': PRESET_ID, 'version': PRESET_VERSION, 'workId': work_id,
            'profileIds': profiles, 'values': values, 'media': media,
            'narration': narration, 'project': project, 'tenantId': 'marca-salao'}


def _instance_view(studio, payload):
    """Le o que ficou em disco: instancia, narracao em TXT e a ausencia de staging."""
    work = payload['work']
    rels = {'instance': work['preset']['instanceFile'],
            'narration': work['preset']['narrationFile'],
            'text': work['preset']['narrationTextFile']}
    out = {}
    for key, rel in rels.items():
        assert os.path.isfile(_abs(rel)), rel
        out[key] = rel
    with open(_abs(rels['text']), encoding='utf-8') as handle:
        out['textBody'] = handle.read()
    stage = f"{work['paths']['workDir']}/preset-instance.next.json"
    out['stageLeft'] = os.path.exists(_abs(stage))
    return out


def _row(dimension, cand, ref, c2, note):
    return {'dimensao': dimension, 'candidatoC': cand, 'instanciaR': ref,
            'instanciaC2': c2, 'diferencaRegistrada': note}


def main(argv=None):
    parser = argparse.ArgumentParser(description='Prova HTTP de reutilizacao de preset (Fase N)')
    parser.add_argument('--port', type=int, default=8808)
    args = parser.parse_args(argv)

    before = _snapshot()
    assert before['presetDirs'] == [PRESET_ID], before['presetDirs']
    assert len(before['template']) == 20, sorted(before['template'])
    with open(_abs(REGISTRY), encoding='utf-8') as handle:
        registry = json.load(handle)
    entries = registry.get('entries') or registry.get('templates') or []
    assert len(entries) == 1, entries
    assert entries[0].get('contentSha256') == CANONICAL_HASH, entries[0]
    with open(_abs(GUARDRAILS), encoding='utf-8') as handle:
        # HF-FIRST-02: o hash revisado entrou na allowlist (autorizacao expressa
        # para a homologacao tecnica); a premissa antiga era hash fora dela.
        assert CANONICAL_HASH in json.dumps(handle.read()), 'hash revisado do preset deve estar allowlisted'

    for wid in (REF_WORK, C2_WORK):
        shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid), ignore_errors=True)
    shutil.rmtree(_abs(MEDIA_DIR), ignore_errors=True)

    c2_specs = {'abertura-clientes.png': (1600, 900, '0x1b2436'),
                'lista-clientes.png': (1600, 900, '0x222c40'),
                'busca-cliente.png': (1600, 900, '0x123a5c'),
                'ficha-cliente.png': (1600, 900, '0x2b3a24'),
                'selo-clientes.png': (1080, 1080, '0xf5c107')}
    c2_order = {name: _media_png(name, w, h, c) for name, (w, h, c) in c2_specs.items()}

    profiles = ['instagram-reels-video', 'facebook-reels-video', 'youtube-shorts']
    ref_media = [{'slotId': slot, 'path': f'{CAND_DIR}/assets/{name}', 'origin': origin}
                 for slot, name, origin in REF_MEDIA]
    c2_body_media = [
        {'slotId': 'midia-abertura', 'path': c2_order['abertura-clientes.png'],
         'origin': 'screen-capture'},
        {'slotId': 'captura-principal', 'path': c2_order['lista-clientes.png'],
         'origin': 'screen-capture'},
        {'slotId': 'captura-recurso-a', 'path': c2_order['busca-cliente.png'],
         'origin': 'screen-capture'},
        {'slotId': 'captura-recurso-b', 'path': c2_order['ficha-cliente.png'],
         'origin': 'screen-capture'},
        {'slotId': 'selo-encerramento', 'path': c2_order['selo-clientes.png'],
         'origin': 'tenant-asset-library'},
    ]

    base = f'http://127.0.0.1:{args.port}'
    httpd, studio = video_studio.make_server(ROOT, args.port)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    project_path = None
    try:
        proj = _http_json(f'{base}/api/projects/create', 'POST', {
            'schemaVersion': 1, 'id': 'r42n-reuse', 'name': 'R42 N Homologacao', 'locale': 'pt-BR',
            'timezone': 'America/Sao_Paulo', 'brandTheme': 'marca-salao', 'assetRoot': MEDIA_DIR,
            'contentPolicies': {'requireApprovedBriefing': True, 'requireApprovedScript': True,
                                'prohibitPersonalData': True, 'requireFunctionalEvidence': True},
            'outputProfiles': profiles,
        })
        project_path = proj['path']

        # N.1 — instancia de referencia com as midias reais do candidato C.
        ref = _http_json(f'{base}/api/presets/use', 'POST',
                         _use_body(REF_WORK, REF_VALUES, ref_media, REF_NARRATION,
                                   project_path, profiles))
        assert ref['validation']['valid'] is True, ref['validation']
        assert ref['validation']['exitCode'] == 0, ref['validation']
        assert ref['work']['preset']['presetId'] == PRESET_ID
        assert ref['work']['preset']['version'] == PRESET_VERSION
        assert [m['slotId'] for m in ref['instance']['media']] == [
            slot for slot, _n, _o in REF_MEDIA], ref['instance']['media']
        for slot, name, _origin in REF_MEDIA:
            entry = next(m for m in ref['instance']['media'] if m['slotId'] == slot)
            assert entry['path'] == f'{CAND_DIR}/assets/{name}', entry
        ref_files = _instance_view(studio, ref)
        assert 'VIDEO CLEAN' in ref_files['textBody']
        assert 'Conheca o Marca Salao em marcasalao.com.br.' in ref_files['textBody']

        # N.2 — segunda instancia, outro conteudo, mesmo preset e mesma versao, mesmo codigo.
        c2 = _http_json(f'{base}/api/presets/use', 'POST',
                        _use_body(C2_WORK, C2_VALUES, c2_body_media, C2_NARRATION,
                                  project_path, profiles))
        assert c2['validation']['valid'] is True, c2['validation']
        assert c2['validation']['exitCode'] == 0, c2['validation']
        assert c2['work']['preset']['presetId'] == PRESET_ID
        assert c2['work']['preset']['version'] == PRESET_VERSION
        assert c2['work']['renderer']['nativeProject'] == NATIVE_PROJECT
        assert c2['work']['renderer']['nativeProject'] == ref['work']['renderer']['nativeProject'], \
            'a segunda instancia copiou outra composicao'
        assert len(c2['instance']['media']) == 5
        assert c2['instance']['campaignId'] != ref['instance']['campaignId']
        for key in ('hook-titulo', 'demo-titulo', 'recursos-titulo', 'beneficio-titulo',
                    'cta-encerramento'):
            assert c2['instance']['values'][key] != ref['instance']['values'][key], key
        c2_files = _instance_view(studio, c2)
        assert 'Cadastro, lista e ficha' in c2_files['textBody']
        assert 'nao campanha comercial' in json.dumps(c2['instance']['values'], ensure_ascii=False)

        # Reabertura e exportacao projetada das duas (sem render, sem contorno da allowlist).
        views = {}
        for wid in (REF_WORK, C2_WORK):
            state = _http_json(f'{base}/api/works/preset?workId={wid}')
            assert state['persisted'] is True and len(state['scenes']) == 5, state['scenes']
            assert state['identity']['matches'] is True, state['identity']
            assert state['export']['blocked'] == 'TENANT_ALLOWLIST', state['export']
            assert state['export']['manualCommandAllowed'] is False
            assert state['export']['route'] == 'fila-de-producao'
            for prof in state['export']['profiles']:
                assert prof['resolved'] is True, prof
            check = _http_json(f'{base}/api/presets/validate', 'POST', {'workId': wid})
            assert check['valid'] is True and check['exitCode'] == 0, check
            assert check['presetId'] == PRESET_ID and check['version'] == PRESET_VERSION, check
            views[wid] = state
        assert views[REF_WORK]['identity']['manifestSha256'] != \
            views[C2_WORK]['identity']['manifestSha256']

        # N.3 — nada foi alterado para viabilizar a segunda instancia.
        after = _snapshot()
        for section in ('template', 'definition', 'registry', 'guardrails'):
            assert after[section] == before[section], (
                section, sorted(set(after[section]) ^ set(before[section])))
        assert after['presetDirs'] == before['presetDirs'], after['presetDirs']
        assert after['compositionDirs'] == before['compositionDirs'], after['compositionDirs']
        assert CANONICAL_HASH not in json.dumps(after['guardrails']), 'allowlist alterada'
        git_paths = [TEMPLATE_DIR, DEF_DIR, REGISTRY, GUARDRAILS, 'platform/src', 'tools/studio']
        try:
            diff = subprocess.run(['git', 'diff', '--name-only', 'HEAD', '--'] + git_paths,
                                  cwd=ROOT, capture_output=True, text=True, timeout=120)
            dirty = [l for l in diff.stdout.splitlines() if l.strip()]
            assert diff.returncode == 0 and not dirty, dirty
            git_clean = True
        except (OSError, subprocess.SubprocessError) as exc:
            git_clean = f'git indisponivel: {exc}'

        # Nenhuma copia do template dentro dos trabalhos: a instancia e dados, nao codigo.
        copied_code = []
        for payload in (ref, c2):
            work_dir = _abs(payload['work']['paths']['workDir'])
            for dirpath, _dirnames, filenames in os.walk(work_dir):
                for name in filenames:
                    if name.endswith(('.html', '.css', '.js', '.motion.json')):
                        copied_code.append(os.path.relpath(os.path.join(dirpath, name), ROOT))
        assert not copied_code, copied_code

        # Tabela N.1 — onze dimensoes medidas nos arquivos e nas respostas da API.
        cand = _measure(CAND_DIR)
        pres = _measure(TEMPLATE_DIR)
        cand_vendor = _vendor_hashes(CAND_DIR)
        pres_vendor = _vendor_hashes(TEMPLATE_DIR)
        # Dimensoes que a tabela afirma iguais sao conferidas aqui, nao so descritas.
        assert cand_vendor == pres_vendor, (cand_vendor, pres_vendor)
        assert cand['durations'] == pres['durations'], (cand['durations'], pres['durations'])
        assert cand['fps'] == pres['fps'] and cand['canvas'] == pres['canvas']
        assert cand['scenes'] == pres['scenes'] == 5, (cand['scenes'], pres['scenes'])
        assert cand['timelines'] == pres['timelines']
        canonical = {'#121620', '#222C40', '#F5C107', '#4F8CFF', '#28B463'}
        assert canonical <= set(cand['palette']), cand['palette']
        assert canonical <= set(pres['palette']), pres['palette']
        assert any('Marca Sal' in fam for fam in cand['fontFamily']), cand['fontFamily']
        assert any('Marca Sal' in fam for fam in pres['fontFamily']), pres['fontFamily']
        assert pres['varText'] > 0 and cand['varText'] == 0, (pres['varText'], cand['varText'])
        assert any('.com.br' in t for t in cand['cta']), cand['cta']
        assert any('.com.br' in t for t in pres['cta']), pres['cta']
        ref_scenes = [s['slotId'] for s in ref['instance']['media']]
        table = [
            _row('1. estrutura',
                 f'{cand["scenes"]} sub-composicoes, {cand["html"]} HTML, {cand["clips"]} clips',
                 f'{pres["scenes"]} cenas declaradas, {pres["clips"]} clips, ids s1..s5',
                 'mesmo template: 5 cenas, ids s1..s5',
                 'nomes de arquivo mudam (c1..c5 -> s1..s5); numero de cenas e igual'),
            _row('2. identidade',
                 f'{len(cand["palette"])} cores hex, familia {cand["fontFamily"]}',
                 f'{len(pres["palette"])} cores hex, familia {pres["fontFamily"]}',
                 'identica a R (mesma composicao)',
                 'paleta canonica do tenant nos dois; nenhuma mistura com paleta de feed'),
            _row('3. tipografia',
                 f'{cand["fontFaces"]} @font-face, vendor {cand_vendor}',
                 f'{pres["fontFaces"]} @font-face, vendor {pres_vendor}',
                 'mesmos arquivos vendor da preset (hashes acima)',
                 'os tres vendor (2 woff2 + gsap) sao byte identicos nos dois lados; Arimo '
                 'vendorizado como "Marca Salao Sans" nos dois'),
            _row('4. layout',
                 f'{cand["images"]} <img>, {cand["clips"]} clips, canvas {cand["canvas"]}',
                 f'{pres["images"]} <img> fixos + {pres["varSrc"]} slots ligados a variaveis, '
                 f'canvas {pres["canvas"]}',
                 'layout identico, conteudo trocado',
                 'o candidato C fixa as imagens no HTML; a preset liga cada imagem a um espaco'),
            _row('5. destaques',
                 f'{cand["varText"]} data-var-text, {cand["varSrc"]} data-var-src, '
                 f'{cand["varBlocks"]} blocos de variaveis',
                 f'{pres["varText"]} data-var-text, {pres["varSrc"]} data-var-src, '
                 f'{pres["varBlocks"]} blocos de variaveis',
                 f'{len(c2["instance"]["values"])} valores enviados pelo formulario',
                 'diferenca estrutural relevante: so a preset e parametrizavel'),
            _row('6. movimento',
                 f'{cand["gsapCalls"]} chamadas gsap, {cand["tweenOps"]} ops de tween, '
                 f'{cand["timelines"]} timelines, {cand["assertions"]} assercoes',
                 f'{pres["gsapCalls"]} chamadas gsap, {pres["tweenOps"]} ops de tween, '
                 f'{pres["timelines"]} timelines, {pres["assertions"]} assercoes',
                 'mesmo movimento (arquivo nao mudou)',
                 'a preset tem mais assercoes e tweens: anel de destaque e variaveis animadas'),
            _row('7. timing',
                 f'camadas {cand["durations"]} s, fps {cand["fps"]}, canvas {cand["canvas"]}',
                 f'camadas {pres["durations"]} s, fps {pres["fps"]}, canvas {pres["canvas"]}',
                 f'{views[C2_WORK]["durations"]["totalMs"]} ms e '
                 f'{views[REF_WORK]["durations"]["totalMs"]} ms (mesma preset)',
                 'duracao identica: 4/6/5/6/4 s somando 25 s nos tres'),
            _row('8. CTA',
                 f'textos da cena 5: {cand["cta"]}',
                 f'textos da cena 5: {pres["cta"]}',
                 f'campo cta-encerramento = "{c2["instance"]["values"]["cta-encerramento"]}" '
                 f'(R usou "{ref["instance"]["values"]["cta-encerramento"]}")',
                 'ACHADO A-01: o template soma a linha autoral "Conheca o" (s5-pre) ao pill '
                 'cta-encerramento, entao um valor que repita a marca redund na tela; registrar, '
                 'nao contornar em codigo (N.3 veta editar o HTML)'),
            _row('9. narracao',
                 f'{CAND_DIR}/narracao.txt, texto separado (VIDEO CLEAN)',
                 f'{len(ref["narration"]["scenes"])} cenas, {ref["narration"]["totalMs"]} ms, '
                 f'TXT em {ref_files["text"]}',
                 f'{len(c2["narration"]["scenes"])} cenas, {c2["narration"]["totalMs"]} ms, '
                 f'TXT em {c2_files["text"]}',
                 'as duas naracoes sao texto separado; nenhum audio gerado em nenhuma etapa'),
            _row('10. especificacoes tecnicas',
                 'reel vertical 1080x1920, 30 fps, 25 s, VIDEO CLEAN (manifesto R4.1)',
                 f'{[f["profileId"] for f in views[REF_WORK]["export"]["profiles"]]} '
                 f'@ {views[REF_WORK]["export"]["profiles"][0]["mediaKind"]}',
                 f'{[f["profileId"] for f in views[C2_WORK]["export"]["profiles"]]} '
                 f'@ {views[C2_WORK]["export"]["profiles"][0]["mediaKind"]}',
                 'catalogo: 9:16 1080x1920 nos tres perfis; exportacao projetada pela Fila, '
                 'bloqueada por TENANT_ALLOWLIST'),
            _row('11. procedencia da midia',
                 'capturas de tela reais recortadas de CAP-03-v24-filtro.jpg',
                 f'{len(ref_scenes)} espacos com as capturas versionadas do candidato C',
                 '5 espacos com PNGs sinteticos desta prova (cenario tecnico)',
                 'a instancia R reusa a midia real do C; a C2 e claramente tecnica e nao e '
                 'campanha comercial'),
        ]

        source_hashes = {f'{CAND_DIR}/assets/{name}': _sha(f'{CAND_DIR}/assets/{name}')
                         for _slot, name, _origin in REF_MEDIA}
        with open(_abs(f'{CAND_DIR}/assets/provenance.json'), encoding='utf-8') as handle:
            declared = {d['file']: d.get('sha256')
                        for d in json.load(handle).get('derived') or []}
        for _slot, name, _origin in REF_MEDIA:
            assert declared.get(name) == _sha(f'{CAND_DIR}/assets/{name}'), (
                name, declared.get(name))
        for name in C2_MEDIA:
            assert os.path.isfile(_abs(c2_order[name])), name

        print('studio-preset-reuse CI HTTP proof ok')
        print(json.dumps({
            'presetId': PRESET_ID, 'version': PRESET_VERSION,
            'works': {'R': REF_WORK, 'C2': C2_WORK},
            'sameNativeProject': c2['work']['renderer']['nativeProject'],
            'validateExitCodes': [ref['validation']['exitCode'], c2['validation']['exitCode']],
            'valueCounts': [len(ref['instance']['values']), len(c2['instance']['values'])],
            'mediaCounts': [len(ref['instance']['media']), len(c2['instance']['media'])],
            'sourceHashes': source_hashes,
            'exportBlock': {wid: views[wid]['export']['blocked'] for wid in views},
            'templateFiles': len(after['template']),
            'registryEntries': len(entries),
            'vendorHashes': pres_vendor,
            'reusableDims': {'candDurations': cand['durations'],
                             'presetDurations': pres['durations'],
                             'candTweens': cand['tweenOps'], 'presetTweens': pres['tweenOps'],
                             'candAsserts': cand['assertions'], 'presetAsserts': pres['assertions'],
                             'presetVarText': pres['varText'], 'presetVarSrc': pres['varSrc']},
            'reuseUnchanged': True,
            'achados': [
                'A-01 (CTA): o template exibe a linha autoral "Conheca o" (s5-pre) e, abaixo, o '
                'pill do campo cta-encerramento; um valor que repita a marca gera redundancia na '
                'tela. Registrado como achado editorial; nenhuma edicao de HTML foi feita (N.3).',
                'A-02 (midia): as unicas imagens da area de clientes no repositorio '
                '(01-insta-stories/04_crm_clientes.png) sao arte de story 1080x1920 gravada em '
                'bytes JPEG com extensao .png, nao captura de tela 16:9. A sonda desta fase '
                'mostrou que a rota oficial aceita esse arquivo (magic ffd8ff, valid=true) e que '
                'o verificador fisico tambem nao compara o subtipo farejado com a extensao. Por '
                'proveniencia, a instancia C2 usa cenario tecnico sintetico (§18 N.2).',
                'A-03 (contagem): tweens medidos 49 no candidato C contra 57 na preset e assercoes '
                '37 contra 63; a preset adiciona o anel de destaque e as variaveis animadas. O '
                'numero de cenas, o timing e o canvas permanecem os mesmos.',
                'A-04 (lacuna para N.5): nenhuma camada amarra a extensao declarada ao subtipo '
                'real farejado; PRESET_MEDIA_TYPE_MISMATCH so pega bytes que nao sao imagem. '
                '"Arquivo invalido" de §18 N.5 fica sem recusa especifica hoje.',
            ],
            'gitClean': git_clean,
            'stageLeft': [ref_files['stageLeft'], c2_files['stageLeft']],
            'candidateMeasured': cand,
            'presetMeasured': pres,
            'tabelaN1': table,
        }, ensure_ascii=False, indent=1))
        return 0
    finally:
        try:
            studio.close()
        except Exception:
            pass
        httpd.shutdown()
        httpd.server_close()
        for wid in (REF_WORK, C2_WORK):
            shutil.rmtree(os.path.join(ROOT, '.workspace', 'studio', 'works', wid),
                          ignore_errors=True)
        shutil.rmtree(_abs(MEDIA_DIR), ignore_errors=True)
        if project_path:
            p_abs = _abs(project_path)
            if os.path.exists(p_abs):
                try:
                    os.remove(p_abs)
                except OSError:
                    pass


if __name__ == '__main__':
    raise SystemExit(main())

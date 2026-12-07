"""Camada de consumo do catalogo de presets comerciais no Video Studio (R4.2 Fase K).

O Python e CONSUMIDOR da camada `platform/`: a projecao do catalogo vem de
`preset-catalog-cli.js` (Fase J) e a conferencia da instancia vem de
`validate-preset-cli.js` (Fases F/H/I). Nenhum schema, regra de integridade, allowlist
ou limite de parametrizacao e reimplementado aqui — ver docs/planejamento/R42-FASE-J.md
§11.1 e R42-FASE-I.md §9.2.

Este modulo nao renderiza, nao publica, nao agenda e nao altera guardrails. A criacao do
trabalho passa pelo fluxo oficial `VideoStudio.create_work`; a exportacao continua sendo a
Fila de Producao existente. A narracao fica em TXT separado, por cenas e tempos, conforme a
decisao MKT-VIDEO-002 (VIDEO CLEAN).
"""

import json
import os
import re
import shutil
import subprocess

import render_local
import video_studio

CATALOG_CLI = ('platform', 'dist', 'src', 'preset-catalog-cli.js')
VALIDATE_CLI = ('platform', 'dist', 'src', 'validate-preset-cli.js')

# Nome sugerido pela §15 para a area do operador; o codigo nao fixa a apresentacao.
PRESET_AREA_LABEL = 'Modelos comerciais'

# K.5: quatro planos diferentes. Miniatura nunca e prova de reproducao.
PREVIEW_KINDS = ('thumbnail', 'staticPreview', 'animatedPreview', 'finalRender')

_KEBAB_RE = re.compile(r'^[a-z][a-z0-9]*(-[a-z0-9]+)*$')
_VIDEO_EXT = ('mp4', 'mov', 'webm')
_IMAGE_EXT = ('png', 'jpg', 'jpeg', 'webp')

# Mensagens de operador (K.7). O texto tecnico da camada continua no campo `technical`.
_LIMITATION_TEXTS = {
    'DURATION_FIXED': 'A duracao deste modelo e fixa; a v1 nao ajusta o tempo por campanha.',
    'STATUS_EXPERIMENTAL': 'Modelo em execucao experimental: a aprovacao editorial e comercial continua sendo sua.',
    'TEMPLATE_NOT_ALLOWLISTED': (
        'O projeto nativo deste modelo ainda nao esta na allowlist do tenant. Sem essa decisao do '
        'titular, o guardrail bloqueia o render — nada aqui contorna o bloqueio.'),
    'FORMAT_SOURCE_PENDING': (
        'Algum formato ainda tem pendencia de fonte no catalogo de saida; o detalhe esta no registro tecnico.'),
    'FORMAT_EXPORT_UNVERIFIED': (
        'Existe formato listado cuja exportacao ainda nao foi observada na pratica: estar no catalogo '
        'nao significa exportador pronto.'),
}

# Ordens de espera curtas: a camada e local e nao deve travar o painel.
_CLI_TIMEOUT_SECONDS = 90


# K.7: o job da Fila fala em codigos; o operador recebe frase. O codigo bruto continua no item.
_QUEUE_MESSAGE_BY_CODE = {
    'EXPORT_FAILED': ('A exportacao falhou no motor. Abra o historico do item na Fila de Producao: la esta '
                      'o log do adaptador, incluindo indisponibilidade do navegador de render.'),
    'EXPORT_TIMEOUT': ('A exportacao passou do tempo limite e foi encerrada. Reenvie pela Fila de Producao; '
                       'o trabalho e a instancia nao foram alterados.'),
    'PREVIEW_EXECUTION_ERROR': ('A previa nao rodou. A causa costuma ser o navegador ou o runtime do motor; '
                                'o log tecnico esta no historico do item da Fila.'),
    'PREVIEW_REJECTED': ('A previa foi recusada pelo contrato de saida. Confira as midias e os textos antes '
                         'de reenviar; nada foi publicado.'),
    'MEDIA_DIVERGENCE': ('Uma midia mudou depois de o job entrar na fila. Reenvie para congelar a versao '
                         'atual; a entrega anterior continua preservada.'),
    'MEDIA_HASH_MISMATCH': ('O conteudo de uma midia nao bate com o hash congelado no job. Reenvie pela Fila '
                            'para registrar a versao atual.'),
    'MEDIA_FILE_MISSING': ('Uma midia do trabalho sumiu do disco. Reabra a biblioteca de midias e selecione '
                           'o arquivo de novo.'),
    'NATIVE_PROJECT_DIVERGENCE': ('O projeto nativo do modelo mudou em relacao ao congelado no job. Isso e o '
                                  'guardrail de integridade agindo: nada foi reescrito no template.'),
    'NATIVE_PROJECT_HASH_NOT_ALLOWED': ('O hash do projeto nativo nao esta na allowlist do tenant. Abrir a '
                                        'allowlist e decisao do titular; o bloqueio nao foi contornado.'),
    'PROJECT_DIVERGENCE': ('O projeto cadastrado mudou depois de o job entrar na fila. Reenvie pela Fila.'),
    'ENV_MISSING_HYPERFRAMES': ('O runtime HyperFrames nao esta instalado nesta estacao, entao previa e '
                                'exportacao nao rodam. O trabalho continua editavel.'),
    'ENV_MISSING_BASH': ('Falta um shell POSIX para o adaptador HyperFrames nesta estacao; a exportacao nao '
                         'pode comecar.'),
    'INTERRUPTED_INCONCLUSIVE': ('O job foi interrompido antes de a entrega ser comprovada. A entrega anterior '
                                 'continua valendo; reenvie pela Fila.'),
    'CANCELLED_BY_USER': ('Este job foi cancelado. Nada foi entregue nem descartado.'),
    'PROFILE_NOT_ALLOWED': ('O perfil escolhido nao esta liberado para este trabalho; selecione um formato do '
                            'proprio modelo.'),
}

# K.7: indisponibilidade de camada nao e erro do operador (503); falha de gravacao do
# proprio Studio tampouco (500). O resto e demanda rejeitada com explicacao (400).
_UNAVAILABLE_CODES = frozenset({
    'PRESET_RUNTIME_UNAVAILABLE',
    'PRESET_LAYER_BUILD_MISSING',
    'PRESET_LAYER_TIMEOUT',
    'PRESET_LAYER_NO_OUTPUT',
    'PRESET_LAYER_BAD_OUTPUT',
})
_SERVER_CODES = frozenset({'PRESET_PERSISTENCE_FAILED', 'PRESET_INSTANCE_UNREADABLE'})
# K.7: "nao existe" nao e falha do servidor nem recusa de demanda: e 404 com frase propria.
_NOT_FOUND_CODES = frozenset({
    'PRESET_NOT_FOUND',
    'PRESET_VERSION_NOT_FOUND',
    'PRESET_WORK_UNLINKED',
    'PRESET_DEFINITION_MISSING',
})


def http_status(code):
    if code in _UNAVAILABLE_CODES:
        return 503
    if code in _SERVER_CODES:
        return 500
    if code in _NOT_FOUND_CODES:
        return 404
    return 400


class PresetLayerError(ValueError):
    """Falha da camada de presets com codigo estavel e mensagem legivel ao operador."""

    def __init__(self, code, message, details=None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details or {}


def _node():
    node = shutil.which('node')
    if not node:
        raise PresetLayerError(
            'PRESET_RUNTIME_UNAVAILABLE',
            'Node nao encontrado no PATH: o catalogo de modelos comerciais nao pode ser lido '
            'nem validado nesta maquina.',
        )
    return node


def _cli_path(studio, parts):
    cli = os.path.join(studio.root, *parts)
    if not os.path.isfile(render_local.fs_path(cli)):
        raise PresetLayerError(
            'PRESET_LAYER_BUILD_MISSING',
            'A camada platform/ esta sem build, entao os modelos comerciais estao indisponiveis. '
            'Execute `npm run build` dentro de platform/ e reabra o painel.',
            details={'expected': '/'.join(parts)},
        )
    return cli


def _run_cli(studio, cli, args):
    try:
        res = subprocess.run(
            [_node(), cli, *args, '--json'],
            cwd=render_local.fs_path(studio.root),
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace',
            timeout=_CLI_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        raise PresetLayerError(
            'PRESET_LAYER_TIMEOUT',
            'A camada de modelos comerciais nao respondeu dentro do tempo esperado; tente novamente.',
            details={'timeoutSeconds': _CLI_TIMEOUT_SECONDS},
        )
    stdout = (res.stdout or '').strip()
    if not stdout:
        raise PresetLayerError(
            'PRESET_LAYER_NO_OUTPUT',
            'A camada de modelos comerciais nao devolveu resultado. O erro tecnico esta no log do '
            'Video Studio (aba console do servidor).',
            details={'exitCode': res.returncode, 'stderr': (res.stderr or '')[:800]},
        )
    try:
        return json.loads(stdout), res.returncode
    except ValueError as exc:
        raise PresetLayerError(
            'PRESET_LAYER_BAD_OUTPUT',
            'A camada de modelos comerciais devolveu um JSON ilegivel; o conteudo bruto ficou no log.',
            details={'error': str(exc), 'stdoutHead': stdout[:400]},
        )


def read_catalog(studio):
    """Projecao do catalogo lida da CLI da Fase J. Fonte unica: `presets/` rastreado no Git.

    A leitura e sempre do catalogo inteiro: com `--preset` a CLI devolve a entrada solta, sem o
    involucro `entries`/`warnings`, e `find_preset` precisa dos dois para distinguir "preset
    inexistente" de "versao errada de uma preset que existe".
    """
    cli = _cli_path(studio, CATALOG_CLI)
    payload, code = _run_cli(studio, cli, ['--root', studio.root])
    if not payload.get('entries'):
        warnings = payload.get('warnings') or []
        detail = '; '.join(str(w.get('detail') or w.get('code') or '') for w in warnings).strip('; ')
        raise PresetLayerError(
            'PRESET_CATALOG_UNREADABLE',
            ('Nenhum modelo comercial esta instalado e legivel nesta estacao'
             + (f': {detail}' if detail else '.')),
            details={'exitCode': code, 'warnings': warnings, 'summary': payload.get('summary')},
        )
    return payload


def _seconds(ms):
    return round(ms / 1000.0, 1) if isinstance(ms, int) else None


def _format_state(fmt):
    if not fmt.get('resolved'):
        return 'unresolved'
    return 'export-observed' if fmt.get('exportState') == 'tool-export-observed' else 'export-unverified'


def _format_line(fmt):
    bits = [fmt.get('name') or fmt.get('profileId') or '—']
    if fmt.get('aspectRatio'):
        bits.append(fmt['aspectRatio'])
    if fmt.get('width') and fmt.get('height'):
        bits.append(f"{fmt['width']}×{fmt['height']}")
    return {
        'profileId': fmt.get('profileId'),
        'text': ' · '.join(str(b) for b in bits if b),
        'state': _format_state(fmt),
        'pendingRuleIds': fmt.get('pendingRuleIds') or [],
        'exportState': fmt.get('exportState'),
    }


def _engine_projection(studio, entry):
    engine = entry.get('engine') or {}
    renderer = engine.get('renderer')
    tenant_id = (entry.get('integrity') or {}).get('tenant')
    ready, reason = False, 'o modelo nao declara tenant no registro de integridade'
    if renderer == 'hyperframes' and tenant_id:
        try:
            ready, reason = video_studio.tenant_hyperframes_ready(studio.root, tenant_id)
        except (OSError, ValueError) as exc:
            ready, reason = False, f'falha ao consultar a prontidao do tenant: {exc}'
    elif renderer not in ('hyperframes', 'ffmpeg'):
        reason = f'motor "{renderer}" desconhecido pelo Studio'
    return {
        'label': {'hyperframes': 'HyperFrames', 'ffmpeg': 'FFmpeg'}.get(renderer, renderer or '—'),
        'renderer': renderer,
        'pinnedVersion': engine.get('pinnedEngineVersion'),
        'minVersion': engine.get('minEngineVersion'),
        'capabilities': engine.get('capabilities') or [],
        'tenant': tenant_id,
        'availability': 'ready' if ready else 'unavailable',
        'reason': reason,
    }


def _preview_projection(entry):
    """K.5: quatro planos separados, cada um com o que se pode afirmar dele hoje."""
    preview = entry.get('preview') or {}
    integrity = entry.get('integrity') or {}
    still_ready = bool(preview.get('stillCapabilityDeclared') and preview.get('projectDirectoryPresent'))
    allowlisted = integrity.get('authorization') == 'allowlisted'
    return {
        'thumbnail': {
            'kind': 'Miniatura do modelo',
            'available': bool(preview.get('pregeneratedStillPath')),
            'path': preview.get('pregeneratedStillPath'),
            'isPlaybackProof': False,
            'note': 'A miniatura e identidade visual; nao prova que a composicao reproduz.',
        },
        'staticPreview': {
            'kind': 'Previa estatica',
            'available': still_ready,
            'isPlaybackProof': False,
            'note': ('Still de um quadro gerado pelo motor sobre o projeto nativo. Mostra um instante, '
                     'nao a animacao.'),
        },
        'animatedPreview': {
            'kind': 'Previa animada',
            'available': False,
            'isPlaybackProof': False,
            'note': ('Ainda nao ha previa animada comprovada para este modelo nesta estacao; ela so pode '
                     'ser afirmada com render real.'),
        },
        'finalRender': {
            'kind': 'Render final',
            'available': allowlisted,
            'blockedBy': None if allowlisted else 'TENANT_ALLOWLIST',
            'isPlaybackProof': True,
            'note': ('Sai pela Fila de Producao do Studio, nunca por comando manual. '
                     + ('Allowlist do tenant aberta.' if allowlisted else
                        'Bloqueado ate a decisao do titular sobre o hash do projeto nativo.')),
        },
    }


def _env_projection(studio):
    """K.7 (runtime/browser): reaproveita a verificacao de ambiente que a Fila ja usa.

    O Chrome nao e lancado por esta camada: ele vive dentro do adaptador HyperFrames, entao a
    unica afirmacao honesta aqui e o que o pre-voo oficial ja sabe (node, build da platform,
    bash do adaptador, FFmpeg/FFprobe). Falha de navegador chega depois, como resultado do job.
    """
    try:
        items = (studio.check_readiness() or {}).get('items') or []
    except Exception as exc:  # noqa: BLE001 - leitura de ambiente nunca derruba o painel
        return {'availability': 'unknown', 'reason': f'falha ao ler o ambiente: {exc}', 'blocks': []}
    by_id = {i.get('id'): i for i in items if isinstance(i, dict)}
    blocks = []
    for req_id, label in (('node', 'Node.js'), ('platformBuild', 'build da platform'),
                          ('ffmpeg', 'FFmpeg'), ('ffprobe', 'FFprobe')):
        info = by_id.get(req_id) or {}
        if not info.get('ok'):
            blocks.append({'subject': req_id, 'label': label,
                           'message': info.get('detail') or f'{label} indisponivel nesta estacao.',
                           'action': info.get('instruction')})
    return {
        'availability': 'ready' if not blocks else 'unavailable',
        'reason': None if not blocks else blocks[0]['message'],
        'blocks': blocks,
    }


def _export_projection(studio, entry, work_id, preset):
    """K.6: saida so pelo fluxo oficial (Fila de Producao) + ultimo resultado observado."""
    integrity = entry.get('integrity') or {}
    allowlisted = integrity.get('authorization') == 'allowlisted'
    by_profile = {f.get('profileId'): f for f in entry.get('formats') or []}
    profiles = []
    for pid in preset.get('profileIds') or []:
        fmt = by_profile.get(pid) or {}
        profiles.append({
            'profileId': pid,
            'resolved': bool(fmt.get('resolved')),
            'exportState': fmt.get('exportState'),
            'pendingRuleIds': fmt.get('pendingRuleIds') or [],
            'mediaKind': fmt.get('mediaKind'),
        })
    try:
        items = (studio.queue.list_queue(work_id=work_id) or {}).get('items') or []
    except Exception as exc:  # noqa: BLE001 - fila ausente nao pode esconder o estado do modelo
        items, queue_error = [], f'falha ao ler a Fila de Producao: {exc}'
    else:
        queue_error = None
    last = []
    counts = {'queued': 0, 'running': 0, 'completed': 0, 'failed': 0, 'cancelled': 0}
    for item in items:
        st = item.get('status')
        counts[st] = counts.get(st, 0) + 1
        last.append({
            'itemId': item.get('itemId'),
            'profileId': item.get('profileId'),
            'modality': item.get('modality'),
            'status': st,
            'errorCode': item.get('errorCode'),
            'errorMessage': item.get('errorMessage'),
            'userMessage': _queue_user_message(item),
            'finishedAt': item.get('finishedAt'),
            'deliveryVersionId': item.get('deliveryVersionId'),
        })
    last.sort(key=lambda i: i.get('finishedAt') or i.get('itemId') or '')
    blocked = None if allowlisted else 'TENANT_ALLOWLIST'
    return {
        'route': 'fila-de-producao',
        'startEndpoint': '/api/queue/enqueue',
        'manualCommandAllowed': False,
        'profiles': profiles,
        'blocked': blocked,
        'blockMessage': None if allowlisted else (
            'A exportacao deste modelo segue bloqueada pelo guardrail do tenant: o projeto nativo nao '
            'esta na allowlist. O trabalho continua editavel; abrir a allowlist e decisao do titular.'
        ),
        'environment': _env_projection(studio),
        'queueError': queue_error,
        'counts': counts,
        'attempts': last[-5:],
        'hasAttemptHistory': bool(last),
    }


def _queue_user_message(item):
    """Traduz o codigo tecnico do job em frase de operador, preservando o log tecnico ao lado."""
    code = item.get('errorCode')
    if not code:
        return None
    template = _QUEUE_MESSAGE_BY_CODE.get(code)
    if template is None:
        return ('A Fila de Producao registrou uma falha neste trabalho. O detalhe tecnico esta no '
                'historico do item; nada foi descartado.')
    return template


def _messages(entry, engine_state):
    out = [{'code': lim.get('code'),
            'message': _LIMITATION_TEXTS.get(lim.get('code'), lim.get('detail') or lim.get('code')),
            'technical': lim.get('detail')} for lim in entry.get('limitations') or []]
    if engine_state.get('availability') == 'unavailable':
        out.append({
            'code': 'PRESET_ENGINE_UNAVAILABLE',
            'message': ('O motor deste tenant nao esta pronto: o trabalho pode ser criado e editado, mas '
                        'previa e exportacao ficam indisponiveis.'),
            'technical': engine_state.get('reason'),
        })
    return out


def _card(entry):
    """Os nove aspectos da §14 que o card mostra, mais integridade, preview e mensagens."""
    structure = entry.get('structure') or {}
    integrity = entry.get('integrity') or {}
    return {
        'presetId': entry.get('presetId'),
        'version': entry.get('version'),
        'name': entry.get('name'),
        'category': entry.get('category'),
        'description': entry.get('description'),
        'status': entry.get('status'),
        'latest': bool(entry.get('latest')),
        'definitionPath': entry.get('definitionPath'),
        'formats': [_format_line(f) for f in entry.get('formats') or []],
        'durationLabel': (f'{_seconds(structure.get("totalDurationMs"))} segundos'
                          if _seconds(structure.get('totalDurationMs')) is not None
                          else 'duracao indisponivel'),
        'sceneCount': structure.get('sceneCount'),
        'scenes': structure.get('scenes') or [],
        'fieldCount': len(entry.get('fields') or []),
        'slotCount': len(entry.get('media') or []),
        'integrity': {
            'registered': bool(integrity.get('registered')),
            'authorization': integrity.get('authorization'),
            # Fase J §5: uma coluna de identidade para o operador, nunca duas de hash.
            'identity': integrity.get('templateSha256'),
            'localDerivationMatches': (integrity.get('templateSha256') == integrity.get('localDerivationSha256')),
            'nativeProject': integrity.get('project'),
            'nativeProjectScope': integrity.get('nativeProjectScope'),
            'tenant': integrity.get('tenant'),
            'evidence': integrity.get('evidence'),
        },
    }


def list_presets(studio):
    """Cartoes para a area "Modelos comerciais" (K.1)."""
    payload = read_catalog(studio)
    cards = []
    for entry in payload.get('entries') or []:
        engine_state = _engine_projection(studio, entry)
        card = _card(entry)
        card['engine'] = engine_state
        card['preview'] = _preview_projection(entry)
        card['messages'] = _messages(entry, engine_state)
        cards.append(card)
    return {
        'areaLabel': PRESET_AREA_LABEL,
        'presets': cards,
        'readyCount': sum(1 for c in cards if c['integrity']['authorization'] == 'allowlisted'),
        'summary': payload.get('summary') or {},
        'warnings': payload.get('warnings') or [],
    }


def find_preset(studio, preset_id, version=None):
    if not preset_id or not _KEBAB_RE.match(preset_id):
        raise PresetLayerError('PRESET_ID_INVALID',
                               'Identificador de modelo invalido: use kebab-case (ex.: pc-saas-product-showcase).')
    entries = [e for e in (read_catalog(studio).get('entries') or [])
               if e.get('presetId') == preset_id]
    if not entries:
        raise PresetLayerError(
            'PRESET_NOT_FOUND',
            f'Nenhum modelo instalado com o id "{preset_id}". Nomes citados no plano de produto ainda '
            'nao sao presets reais.',
        )
    if version:
        exact = [e for e in entries if e.get('version') == version]
        if not exact:
            raise PresetLayerError(
                'PRESET_VERSION_NOT_FOUND',
                f'O modelo "{preset_id}" nao tem a versao {version} instalada; versoes disponiveis: '
                + ', '.join(str(e.get('version')) for e in entries) + '.',
            )
        return exact[0]
    latest = [e for e in entries if e.get('latest')]
    if len(latest) == 1:
        return latest[0]
    if len(entries) > 1:
        raise PresetLayerError(
            'PRESET_VERSION_REQUIRED',
            'O modelo "{0}" tem mais de uma versao instalada; escolha uma ({1}).'.format(
                preset_id, ', '.join(str(e.get('version')) for e in entries)),
        )
    return entries[0]


def preset_detail(studio, preset_id, version=None):
    """Detalhe completo do card: campos por cena, espacos de midia, preview e mensagens (K.2/K.3/K.4)."""
    entry = find_preset(studio, preset_id, version)
    engine_state = _engine_projection(studio, entry)
    detail = _card(entry)
    detail['engine'] = engine_state
    detail['preview'] = _preview_projection(entry)
    detail['messages'] = _messages(entry, engine_state)
    detail['fields'] = entry.get('fields') or []
    detail['media'] = entry.get('media') or []
    detail['durations'] = {
        'totalMs': (entry.get('structure') or {}).get('totalDurationMs'),
        'minMs': (entry.get('structure') or {}).get('durationMinMs'),
        'maxMs': (entry.get('structure') or {}).get('durationMaxMs'),
        'ceilingMs': (entry.get('structure') or {}).get('durationCeilingMs'),
    }
    return detail


def _validate_value(field, raw):
    """Mensagens por campo (K.2/K.7); a regra canona e da camada, aqui so se explica o limite."""
    fid = field.get('id')
    label = field.get('label') or fid
    limit_text = field.get('limitMessage') or ''
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        if field.get('required'):
            return {'id': fid, 'ok': False, 'message': f'{label}: campo obrigatorio. {limit_text}'.strip()}
        return {'id': fid, 'ok': True, 'skipped': True}
    if field.get('type') == 'number':
        try:
            value = float(raw)
        except (TypeError, ValueError):
            return {'id': fid, 'ok': False, 'message': f'{label}: informe um numero.'}
        low, high = field.get('minValue'), field.get('maxValue')
        if low is not None and value < low:
            return {'id': fid, 'ok': False,
                    'message': f'{label}: {value} esta abaixo do minimo {low}. {limit_text}'.strip()}
        if high is not None and value > high:
            return {'id': fid, 'ok': False,
                    'message': f'{label}: {value} esta acima do maximo {high}. {limit_text}'.strip()}
        return {'id': fid, 'ok': True, 'value': int(value) if value == int(value) else value}
    text = str(raw)
    limit = field.get('maxLength')
    if isinstance(limit, int) and len(text) > limit:
        return {'id': fid, 'ok': False,
                'message': f'{label}: tem {len(text)} caracteres, o limite e {limit}. {limit_text}'.strip()}
    enum = field.get('enumValues') or []
    if enum and text not in enum:
        return {'id': fid, 'ok': False,
                'message': f'{label}: escolha um valor entre {", ".join(enum)}.'}
    return {'id': fid, 'ok': True, 'value': text}


def _slot_missing_text(slot):
    on_missing = slot.get('onMissing')
    tail = ('sem ela a cena fica bloqueada.' if on_missing == 'block'
            else 'o projeto mantem o fallback autoral.' if on_missing == 'authored-fallback'
            else 'o comportamento ausente segue o contrato do modelo.')
    return (f'{slot.get("slotId")}: midia obrigatoria ({slot.get("aspectRatio")} '
            f'{slot.get("recommendedWidth")}×{slot.get("recommendedHeight")}) — '
            f'{slot.get("purpose") or ""} {tail}').strip()


def _slot_projection(studio, slot, asset_path, origin):
    """K.4: o preenchimento vem da biblioteca existente do trabalho; nada de upload proprio aqui."""
    if not asset_path:
        if slot.get('required'):
            return {'ok': False, 'slotId': slot.get('slotId'), 'message': _slot_missing_text(slot)}
        return {'ok': True, 'slotId': slot.get('slotId'), 'skipped': True}
    try:
        abs_path = studio.confine(asset_path)
    except ValueError as exc:
        return {'ok': False, 'slotId': slot.get('slotId'),
                'message': f'{slot.get("slotId")}: caminho de midia fora da raiz do projeto ({exc}).'}
    if not os.path.isfile(render_local.fs_path(abs_path)):
        return {'ok': False, 'slotId': slot.get('slotId'),
                'message': f'{slot.get("slotId")}: midia ausente — "{asset_path}" nao existe. Escolha outro '
                           'arquivo na biblioteca do trabalho.'}
    ext = os.path.splitext(asset_path)[1].lower().lstrip('.')
    kind = 'video' if ext in _VIDEO_EXT else 'image' if ext in _IMAGE_EXT else 'other'
    accepted = slot.get('acceptedTypes') or []
    if accepted and kind not in accepted:
        return {'ok': False, 'slotId': slot.get('slotId'),
                'message': f'{slot.get("slotId")}: formato incompativel — "{ext or "sem extensao"}" e do tipo '
                           f'{kind}; este espaco aceita {", ".join(accepted)}.'}
    allowed_origins = slot.get('allowedOrigins') or []
    if allowed_origins and origin and origin not in allowed_origins:
        return {'ok': False, 'slotId': slot.get('slotId'),
                'message': f'{slot.get("slotId")}: origem "{origin}" nao admitida por este espaco '
                           f'(apenas {", ".join(allowed_origins)}).'}
    return {
        'ok': True,
        'slotId': slot.get('slotId'),
        'path': studio.rel(abs_path),
        'type': kind,
        'origin': origin or (allowed_origins[0] if allowed_origins else 'studio-work'),
        'aspectRatio': slot.get('aspectRatio'),
        'recommendedWidth': slot.get('recommendedWidth'),
        'recommendedHeight': slot.get('recommendedHeight'),
    }


def _profile_selection(entry, requested):
    """K.2: o operador so escolhe entre os perfis pinados pela definicao — nada de lista livre."""
    by_id = {f.get('profileId'): f for f in entry.get('formats') or []}
    chosen, problems = [], []
    for pid in requested or []:
        if pid in by_id and pid not in chosen:
            chosen.append(pid)
        elif pid not in by_id:
            problems.append(f'"{pid}" nao e um formato deste modelo (disponiveis: {", ".join(by_id)}).')
    if not chosen:
        problems.append('selecione ao menos um formato do modelo.')
    elif len(chosen) > 3:
        problems.append('o contrato da instancia aceita no maximo 3 formatos por campanha.')
    return chosen, problems


def instance_document(entry, work_id, tenant_id, profiles, values, media):
    """Documento no formato `platform/schemas/preset-instance.schema.json` (adicionais vetados)."""
    slug = re.sub(r'[^a-z0-9-]+', '-', str(work_id).lower()).strip('-') or 'campanha'
    return {
        'schemaVersion': 1,
        'id': f'{entry.get("presetId")}-{slug}',
        'campaignId': slug,
        'presetId': entry.get('presetId'),
        'presetVersion': entry.get('version'),
        'tenant': tenant_id,
        'profileIds': profiles,
        'values': values,
        'media': media,
    }


def instance_path_of(work):
    return f"{work['paths']['workDir']}/preset-instance.json"


def narration_path_of(work):
    return f"{work['paths']['workDir']}/preset-narration.json"


def narration_text_path_of(work):
    return f"{work['paths']['workDir']}/preset-narracao.txt"


def _project_for_tenant(studio, tenant_id):
    """Resolve o ProjectManifest do tenant entre os projetos que o proprio Studio ja lista."""
    if not tenant_id:
        raise PresetLayerError('PRESET_TENANT_MISSING',
                               'O modelo nao declara tenant e nenhum foi informado; selecione um tenant antes.')
    for proj in studio.list_projects():
        path = proj.get('path') or ''
        if proj.get('id') == tenant_id or os.path.basename(path).startswith(f'{tenant_id}.'):
            return path
    raise PresetLayerError(
        'PRESET_PROJECT_MANIFEST_MISSING',
        f'O tenant "{tenant_id}" nao tem projeto cadastrado no Studio nesta estacao. Cadastre o projeto '
        'antes de usar o modelo.',
        details={'tenant': tenant_id},
    )


def build_narration(entry, narration_by_scene):
    """Roteiro de narracao por cenas e tempos (VIDEO CLEAN): texto separado, nunca audio."""
    scenes = []
    cursor = 0
    declared = narration_by_scene or {}
    for scene in (entry.get('structure') or {}).get('scenes') or []:
        duration = scene.get('durationMs') or 0
        text = str(declared.get(scene.get('id')) or declared.get(scene.get('name')) or '').strip()
        scenes.append({
            'sceneId': scene.get('id'),
            'name': scene.get('name'),
            'startMs': cursor,
            'durationMs': duration,
            'endMs': cursor + duration,
            'text': text,
        })
        cursor += duration
    return {'schemaVersion': 1, 'sceneCount': len(scenes), 'totalMs': cursor, 'scenes': scenes}


def narration_text_lines(narration):
    def stamp(ms):
        total = ms // 1000
        return f'{total // 60:02d}:{total % 60:02d}'
    lines = [
        'ROTEIRO DE NARRACAO (texto separado — VIDEO CLEAN: o video nao contem faixa de audio)',
        'Organizado por cenas e tempos. Copie para uma ferramenta externa.',
        '',
    ]
    for scene in narration['scenes']:
        lines.append(f"[{stamp(scene['startMs'])}–{stamp(scene['endMs'])}] "
                     f"{scene['name']} ({scene['sceneId']}, {scene['durationMs']} ms)")
        lines.append(scene['text'] or '— sem narracao prevista para esta cena —')
        lines.append('')
    return '\n'.join(lines)


def instantiate(studio, body):
    """Aplica o modelo: valida na entrada, cria o trabalho pelo fluxo oficial e persiste a instancia."""
    if not isinstance(body, dict):
        raise PresetLayerError('PRESET_PAYLOAD_INVALID', 'Dados do modelo invalidos.')
    preset_id = (body.get('presetId') or '').strip()
    version = (body.get('version') or '').strip() or None
    entry = find_preset(studio, preset_id, version)
    work_id = (body.get('workId') or '').strip()
    if not _KEBAB_RE.match(work_id):
        raise PresetLayerError('PRESET_WORK_ID_INVALID',
                               'O id do trabalho deve usar kebab-case: letras minusculas, numeros e hifens.')

    integrity = entry.get('integrity') or {}
    tenant_id = (body.get('tenantId') or '').strip() or integrity.get('tenant')
    native_project = integrity.get('project')
    if not native_project:
        raise PresetLayerError('PRESET_PROJECT_UNDECLARED',
                               'O modelo nao declara projeto nativo no registro de integridade; nada foi criado.')
    if integrity.get('tenant') and tenant_id != integrity.get('tenant'):
        raise PresetLayerError(
            'PRESET_TENANT_MISMATCH',
            f'Este modelo pertence ao tenant "{integrity.get("tenant")}". Troque o tenant para "{integrity.get("tenant")}" '
            'ou escolha outro modelo.',
        )

    profiles, problems = _profile_selection(entry, body.get('profileIds') or body.get('formats'))
    fields = {f.get('id'): f for f in entry.get('fields') or []}
    field_results, values = [], {}
    raw_values = body.get('values') if isinstance(body.get('values'), dict) else {}
    for fid, raw in raw_values.items():
        field = fields.get(fid)
        if field is None:
            field_results.append({'id': fid, 'ok': False, 'message': f'{fid} nao e um parametro deste modelo.'})
            continue
        if not field.get('editable', True):
            field_results.append({'id': fid, 'ok': False,
                                  'message': f'{field.get("label") or fid}: vem do brand kit do tenant e nao e '
                                             'editavel por campanha.'})
            continue
        checked = _validate_value(field, raw)
        field_results.append(checked)
        if checked.get('ok') and 'value' in checked:
            values[fid] = checked['value']
    missing_required = [f for f in entry.get('fields') or []
                        if f.get('required') and f.get('editable', True) and f.get('id') not in values]
    for field in missing_required:
        problems.append(_validate_value(field, None)['message'])

    declared_slots = entry.get('media') or []
    by_slot = {s.get('slotId'): s for s in declared_slots}
    slot_results, media = [], []
    seen_slots = set()
    for item in body.get('media') or []:
        slot_id = item.get('slotId') if isinstance(item, dict) else None
        slot = by_slot.get(slot_id)
        if slot is None:
            slot_results.append({'ok': False, 'slotId': slot_id,
                                 'message': f'{slot_id}: nao e um espaco de midia deste modelo '
                                            f'(disponiveis: {", ".join(by_slot)}).'})
            continue
        seen_slots.add(slot_id)
        res = _slot_projection(studio, slot, item.get('path'), item.get('origin'))
        slot_results.append(res)
        if res.get('ok') and not res.get('skipped'):
            media.append({'slotId': res['slotId'], 'type': res['type'], 'path': res['path'], 'origin': res['origin']})
    for slot in declared_slots:
        if slot.get('slotId') in seen_slots:
            continue
        res = _slot_projection(studio, slot, None, None)
        slot_results.append(res)

    blocking = problems + [r['message'] for r in field_results if not r.get('ok')] \
        + [r['message'] for r in slot_results if not r.get('ok')]
    if blocking:
        raise PresetLayerError(
            'PRESET_INSTANCE_INVALID',
            'O modelo nao foi aplicado: ' + ' '.join(blocking),
            details={'profiles': profiles, 'fieldIssues': field_results, 'slotIssues': slot_results},
        )

    narration = build_narration(entry, body.get('narration') if isinstance(body.get('narration'), dict) else {})
    manifest = instance_document(entry, work_id, tenant_id, profiles, values, media)
    project_rel = (body.get('project') or '').strip() or _project_for_tenant(studio, tenant_id)
    created = studio.create_work({
        'id': work_id,
        'name': (body.get('name') or '').strip() or f'{entry.get("name")} — {work_id}',
        'project': project_rel,
        'tenantId': tenant_id,
        'renderer': {'adapter': (entry.get('engine') or {}).get('renderer') or 'hyperframes',
                     'nativeProject': native_project},
        'overwrite': bool(body.get('overwrite')),
    })
    work = created['work']
    work['preset'] = {
        'schemaVersion': 1,
        'presetId': entry.get('presetId'),
        'version': entry.get('version'),
        'name': entry.get('name'),
        'category': entry.get('category'),
        'status': entry.get('status'),
        'definitionPath': entry.get('definitionPath'),
        'profileIds': profiles,
        'engine': {'renderer': (entry.get('engine') or {}).get('renderer'),
                   'pinnedVersion': (entry.get('engine') or {}).get('pinnedEngineVersion')},
        'sceneCount': (entry.get('structure') or {}).get('sceneCount'),
        'totalDurationMs': (entry.get('structure') or {}).get('totalDurationMs'),
        'instanceFile': instance_path_of(work),
        'narrationFile': narration_path_of(work),
        'narrationTextFile': narration_text_path_of(work),
        'integrity': {
            'identity': integrity.get('templateSha256'),
            'authorization': integrity.get('authorization'),
            'nativeProject': integrity.get('project'),
            'nativeProjectScope': integrity.get('nativeProjectScope'),
            'evidence': integrity.get('evidence'),
        },
        'createdAt': video_studio.now_iso(),
    }
    try:
        video_studio.atomic_write_json(studio.confine_workspace(instance_path_of(work)), manifest)
        video_studio.atomic_write_json(studio.confine_workspace(narration_path_of(work)), narration)
        target = studio.confine_workspace(narration_text_path_of(work))
        os.makedirs(render_local.fs_path(os.path.dirname(target)), exist_ok=True)
        with open(render_local.fs_path(target), 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(narration_text_lines(narration))
        video_studio.atomic_write_json(studio.confine_workspace(work['paths']['workFile']), work)
    except (OSError, ValueError) as exc:
        raise PresetLayerError(
            'PRESET_PERSISTENCE_FAILED',
            'O trabalho foi criado, mas a instancia do modelo nao pode ser gravada. Reabra o trabalho e '
            'tente novamente; o arquivo de log tecnica do servidor tem o detalhe.',
            details={'error': str(exc), 'workId': work_id},
        )
    return {
        'work': work,
        'instance': manifest,
        'narration': narration,
        'validation': _validate_manifest(studio, work['preset']['definitionPath'], instance_path_of(work)),
    }


def _validate_manifest(studio, definition_rel, manifest_rel):
    """Conferencia na camada TypeScript — a autoridade do contrato nao vive no Python."""
    cli = _cli_path(studio, VALIDATE_CLI)
    definition = studio.confine(definition_rel)
    manifest_abs = studio.confine_workspace(manifest_rel)
    payload, code = _run_cli(studio, cli, ['--preset', definition, '--instance', manifest_abs])
    return {
        'valid': bool(payload.get('valid')),
        'exitCode': code,
        'errors': payload.get('errors') or [],
        'warnings': payload.get('warnings') or [],
        'sceneCount': payload.get('sceneCount'),
        'parameterCount': payload.get('parameterCount'),
        'mediaSlotCount': payload.get('mediaSlotCount'),
        'valueCount': payload.get('valueCount'),
        'summary': payload.get('summary'),
    }


def _open_work_or_missing(studio, work_id):
    """Abre o trabalho com frase de operador quando ele nao existe nesta estacao."""
    if not work_id or not _KEBAB_RE.match(str(work_id).strip()):
        raise PresetLayerError(
            'PRESET_WORK_ID_INVALID',
            'O id do trabalho deve usar kebab-case; nada foi lido.',
        )
    try:
        return studio.open_work(str(work_id).strip())
    except ValueError as exc:
        raise PresetLayerError(
            'PRESET_WORK_UNLINKED',
            f'O trabalho "{work_id}" nao existe nesta estacao, entao nao ha modelo para mostrar. Crie-o '
            f'na area "{PRESET_AREA_LABEL}".',
            details={'error': str(exc), 'workId': work_id},
        )


def work_preset_state(studio, work_id):
    """Painel do trabalho criado por modelo (K.3): cenas, campos, espacos, narracao e estados."""
    opened = _open_work_or_missing(studio, work_id)
    work = opened['work']
    preset = work.get('preset') if isinstance(work.get('preset'), dict) else None
    if not preset:
        return {'hasPreset': False, 'workId': work_id}
    entry = find_preset(studio, preset['presetId'], preset.get('version'))
    manifest_abs = studio.confine_workspace(instance_path_of(work))
    persisted = os.path.isfile(render_local.fs_path(manifest_abs))
    instance = {}
    if persisted:
        try:
            with open(render_local.fs_path(manifest_abs), 'r', encoding='utf-8') as handle:
                instance = json.load(handle)
        except (OSError, ValueError) as exc:
            raise PresetLayerError(
                'PRESET_INSTANCE_UNREADABLE',
                'A instancia gravada no trabalho esta ilegivel; reabra e salve novamente. Nada foi '
                'descartado automaticamente.',
                details={'error': str(exc), 'path': instance_path_of(work)},
            )
    values = instance.get('values') or {}
    media = {m.get('slotId'): m for m in instance.get('media') or []}
    narration = {}
    narration_abs = studio.confine_workspace(narration_path_of(work))
    if os.path.isfile(render_local.fs_path(narration_abs)):
        try:
            with open(render_local.fs_path(narration_abs), 'r', encoding='utf-8') as handle:
                narration = json.load(handle)
        except (OSError, ValueError):
            narration = {}
    narr_by_scene = {s.get('sceneId'): s.get('text') for s in narration.get('scenes') or []}

    scenes = []
    for scene in (entry.get('structure') or {}).get('scenes') or []:
        sid = scene.get('id')
        fields = []
        for field in [f for f in entry.get('fields') or [] if f.get('scene') == sid]:
            filled = field.get('id') in values
            fields.append({
                'id': field.get('id'),
                'label': field.get('label'),
                'type': field.get('type'),
                'required': bool(field.get('required')),
                'editable': bool(field.get('editable', True)),
                'maxLength': field.get('maxLength'),
                'minValue': field.get('minValue'),
                'maxValue': field.get('maxValue'),
                'limitMessage': field.get('limitMessage'),
                'defaultValue': field.get('defaultValue'),
                'value': values.get(field.get('id')),
                'state': 'filled' if filled else ('missing' if field.get('required') else 'default'),
            })
        slots = []
        for slot in [s for s in entry.get('media') or [] if s.get('scene') == sid]:
            bound = media.get(slot.get('slotId'))
            slots.append({
                'slotId': slot.get('slotId'),
                'purpose': slot.get('purpose'),
                'required': bool(slot.get('required')),
                'aspectRatio': slot.get('aspectRatio'),
                'recommendedWidth': slot.get('recommendedWidth'),
                'recommendedHeight': slot.get('recommendedHeight'),
                'acceptedTypes': slot.get('acceptedTypes') or [],
                'allowedOrigins': slot.get('allowedOrigins') or [],
                'onMissing': slot.get('onMissing'),
                'path': (bound or {}).get('path'),
                'state': 'filled' if bound else ('missing' if slot.get('required') else 'optional'),
            })
        scenes.append({
            'sceneId': sid,
            'name': scene.get('name'),
            'purpose': next((s.get('purpose') for s in entry.get('media') or [] if s.get('scene') == sid), None),
            'durationMs': scene.get('durationMs'),
            'fields': fields,
            'slots': slots,
            'narration': narr_by_scene.get(sid, ''),
            'validation': ('blocked' if any(f['state'] == 'missing' for f in fields)
                           or any(s['state'] == 'missing' for s in slots) else 'ready'),
        })
    engine_state = _engine_projection(studio, entry)
    return {
        'hasPreset': True,
        'workId': work_id,
        'preset': preset,
        'persisted': persisted,
        'instance': instance,
        'scenes': scenes,
        'formats': [_format_line(f) for f in entry.get('formats') or []],
        'preview': _preview_projection(entry),
        'engine': engine_state,
        'export': _export_projection(studio, entry, str(work_id), preset),
        'messages': _messages(entry, engine_state),
        'durations': {'totalMs': (entry.get('structure') or {}).get('totalDurationMs')},
    }


def validate_work_instance(studio, work_id):
    """Valida a instancia persistida de um trabalho contra a definicao pinada."""
    opened = _open_work_or_missing(studio, work_id)
    work = opened['work']
    preset = work.get('preset') if isinstance(work.get('preset'), dict) else None
    if not preset:
        raise PresetLayerError(
            'PRESET_WORK_UNLINKED',
            f'O trabalho {work_id} nao foi criado a partir de um modelo comercial; abra um modelo em '
            f'"{PRESET_AREA_LABEL}" antes de validar.',
        )
    if not os.path.isfile(render_local.fs_path(studio.confine_workspace(instance_path_of(work)))):
        raise PresetLayerError(
            'PRESET_INSTANCE_NOT_PERSISTED',
            'A instancia do modelo nao esta gravada neste trabalho. Salve o trabalho pela area '
            f'"{PRESET_AREA_LABEL}" antes de validar.',
            details={'expected': instance_path_of(work)},
        )
    if not os.path.isfile(render_local.fs_path(studio.confine(preset.get('definitionPath') or ''))):
        raise PresetLayerError(
            'PRESET_DEFINITION_MISSING',
            f'A definicao do modelo nao esta no caminho versionado esperado ({preset.get("definitionPath")}). '
            'Confira se a branch da missao esta presente nesta estacao.',
        )
    validation = _validate_manifest(studio, preset['definitionPath'], instance_path_of(work))
    return {
        'workId': work_id,
        'presetId': preset.get('presetId'),
        'version': preset.get('version'),
        'instanceFile': instance_path_of(work),
        **validation,
    }

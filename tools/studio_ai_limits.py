"""Limites persistentes de consumo de IA configurados pela interface (HF-FIRST-05H).

Complementa a politica central de `llm_adapter` (05G): alem do orcamento por
variavel de ambiente, o usuario pode salvar limites por execucao, por dia
(America/Sao_Paulo), por mes, por trabalho e por marca. Regras:

- o limite MAIS restritivo entre ambiente e interface vence; salvar um limite
  na interface nunca amplia restricao de ambiente/teste;
- `0` e um limite explicito valido (bloqueia); ausente/`null` = sem limite
  naquele escopo (nao e a mesma coisa que 0);
- valor invalido (negativo, nao inteiro, booleano) ou arquivo ilegivel falha
  FECHADO: nenhuma chamada externa e enviada;
- a reserva e atomica (lockfile) e persistente; salvar limites preserva os
  contadores de uso (nao reseta saldo silenciosamente);
- chamadas em loopback (stub local) nao consomem estes limites, seguindo a
  mesma isencao do orcamento de ambiente em `llm_adapter`.
"""

import json
import os
import time
from datetime import datetime, timezone

try:
    from zoneinfo import ZoneInfo
    _SAO_PAULO = ZoneInfo('America/Sao_Paulo')
except Exception:  # pragma: no cover - tzdata ausente
    from datetime import timedelta
    _SAO_PAULO = timezone(timedelta(hours=-3), 'America/Sao_Paulo')

LIMITS_SCHEMA_VERSION = 1
_SCOPE_KEYS = ('perExecution', 'daily', 'monthly')
_MAP_KEYS = ('perWork', 'perBrand')


class AiLimitError(RuntimeError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code
        self.message = message


def _unavailable(message):
    return AiLimitError('AI_LIMITS_UNAVAILABLE', message)


def limits_path():
    raw = (os.environ.get('STUDIO_AI_LIMITS_FILE') or '').strip()
    return raw or os.path.join('.workspace', 'studio', 'ai-limits.json')


def _empty_limits():
    return {'perExecution': None, 'daily': None, 'monthly': None, 'perWork': {}, 'perBrand': {}}


def _empty_doc():
    return {
        'schemaVersion': LIMITS_SCHEMA_VERSION,
        'limits': _empty_limits(),
        'usage': {'executions': {}, 'days': {}, 'months': {}, 'works': {}, 'brands': {}},
    }


def _validate_limit_value(value, label):
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f'{label}: esperado inteiro >= 0 ou null')
    if value < 0:
        raise ValueError(f'{label}: esperado inteiro >= 0 ou null')
    return value


def validate_limits(raw):
    """Normaliza/valida o payload de limites da interface (ValueError se invalido)."""
    if raw is None:
        raw = {}
    if not isinstance(raw, dict):
        raise ValueError('limites invalidos: esperado objeto')
    unknown = set(raw) - set(_SCOPE_KEYS + _MAP_KEYS)
    if unknown:
        raise ValueError(f"limites invalidos: campo(s) desconhecido(s): {', '.join(sorted(unknown))}")
    out = _empty_limits()
    for key in _SCOPE_KEYS:
        if key in raw:
            out[key] = _validate_limit_value(raw.get(key), key)
    for key in _MAP_KEYS:
        value = raw.get(key)
        if value is None:
            continue
        if not isinstance(value, dict):
            raise ValueError(f'{key}: esperado objeto com ids mapeados para inteiros >= 0 ou null')
        normalized = {}
        for ident, limit in value.items():
            if not isinstance(ident, str) or not ident.strip():
                raise ValueError(f'{key}: identificador invalido')
            normalized[ident.strip()] = _validate_limit_value(limit, f'{key}.{ident}')
        out[key] = normalized
    return out


def _validate_usage(raw):
    if not isinstance(raw, dict):
        raise ValueError('uso invalido')
    usage = {'executions': {}, 'days': {}, 'months': {}, 'works': {}, 'brands': {}}
    for section in usage:
        values = raw.get(section) or {}
        if not isinstance(values, dict):
            raise ValueError(f'uso.{section} invalido')
        for key, count in values.items():
            if isinstance(count, bool) or not isinstance(count, int) or count < 0:
                raise ValueError(f'uso.{section}.{key} invalido')
            usage[section][str(key)] = count
    return usage


def _load_doc(path):
    if not os.path.isfile(path):
        return _empty_doc()
    try:
        with open(path, 'r', encoding='utf-8') as handle:
            doc = json.load(handle)
        if not isinstance(doc, dict) or doc.get('schemaVersion') != LIMITS_SCHEMA_VERSION:
            raise ValueError('versao/schema invalido')
        doc = {
            'schemaVersion': LIMITS_SCHEMA_VERSION,
            'limits': validate_limits(doc.get('limits') or {}),
            'usage': _validate_usage(doc.get('usage') or {}),
        }
        return doc
    except AiLimitError:
        raise
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        raise _unavailable(
            f'Registro de limites de IA ilegivel ({exc}); chamadas externas bloqueadas por seguranca. '
            'Corrija ou remova o arquivo de limites para continuar.') from exc


def _lock(path):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    lock_path = path + '.lock'
    fd = None
    deadline = time.monotonic() + 10.0
    while fd is None:
        try:
            fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except (FileExistsError, PermissionError):
            try:
                if time.time() - os.path.getmtime(lock_path) > 30:
                    os.remove(lock_path)
                    continue
            except OSError:
                pass
            if time.monotonic() > deadline:
                raise _unavailable('Nao foi possivel reservar o limite de IA (lock ocupado); nenhuma chamada foi enviada.')
            time.sleep(0.05)
    return fd, lock_path


def _unlock(fd, lock_path):
    if fd is not None:
        os.close(fd)
        try:
            os.remove(lock_path)
        except OSError:
            pass


def _write_atomic(path, doc):
    tmp = f'{path}.tmp-{os.getpid()}'
    with open(tmp, 'w', encoding='utf-8') as handle:
        json.dump(doc, handle, ensure_ascii=False, indent=2)
        handle.flush()
        try:
            os.fsync(handle.fileno())
        except OSError:
            pass
    os.replace(tmp, path)


def _day_month_keys(now=None):
    local = (now or datetime.now(timezone.utc)).astimezone(_SAO_PAULO)
    return local.strftime('%Y-%m-%d'), local.strftime('%Y-%m')


def save_limits(raw_limits):
    """Salva os limites da interface preservando os contadores de uso."""
    limits = validate_limits(raw_limits)
    path = limits_path()
    fd, lock_path = _lock(path)
    try:
        doc = _load_doc(path)
        doc['limits'] = limits
        _write_atomic(path, doc)
        return public_status(doc)
    except AiLimitError:
        raise
    except OSError as exc:
        raise _unavailable(f'Nao foi possivel persistir os limites de IA ({exc}); nada foi salvo.') from exc
    finally:
        _unlock(fd, lock_path)


def public_status(doc=None):
    """Resumo publico para o painel (nunca levanta por arquivo invalido)."""
    path = limits_path()
    try:
        current = doc if doc is not None else _load_doc(path)
    except AiLimitError as exc:
        return {'valid': False, 'error': str(exc), 'limits': _empty_limits(), 'usageToday': 0, 'usageThisMonth': 0,
                'dayKey': _day_month_keys()[0], 'monthKey': _day_month_keys()[1]}
    day_key, month_key = _day_month_keys()
    usage = current['usage']
    return {
        'valid': True,
        'limits': current['limits'],
        'usageToday': usage['days'].get(day_key, 0),
        'usageThisMonth': usage['months'].get(month_key, 0),
        'dayKey': day_key,
        'monthKey': month_key,
        'usageByWork': dict(usage['works']),
        'usageByBrand': dict(usage['brands']),
        'configured': limits_path() != os.path.join('.workspace', 'studio', 'ai-limits.json'),
    }


def _prune_usage(usage, day_key):
    # Mantem o historico diario enxuto; contadores por trabalho/marca/execucao
    # sao preservados (execucoes antigas sao removidas apos 7 dias de chave).
    days = usage['days']
    for key in sorted(days)[:-92]:
        days.pop(key, None)


def reserve(context=None):
    """Reserva 1 unidade em todos os escopos aplicaveis ou bloqueia sem enviar.

    `context` opcional: {'executionId': str, 'workId': str, 'brandId': str}.
    Sem executionId, a execucao e a chamada isolada: o limite por execucao
    0 bloqueia e >=1 permite (nao acumula entre chamadas distintas).
    """
    context = context if isinstance(context, dict) else {}
    path = limits_path()
    if not os.path.isfile(path):
        return
    fd, lock_path = _lock(path)
    try:
        doc = _load_doc(path)
        limits = doc['limits']
        usage = doc['usage']
        day_key, month_key = _day_month_keys()
        execution_id = str(context.get('executionId') or '').strip() or None
        work_id = str(context.get('workId') or '').strip() or None
        brand_id = str(context.get('brandId') or '').strip() or None

        checks = []
        if execution_id and limits['perExecution'] is not None:
            checks.append(('execucao', execution_id, usage['executions'].get(execution_id, 0), limits['perExecution']))
        if limits['daily'] is not None:
            checks.append(('dia', day_key, usage['days'].get(day_key, 0), limits['daily']))
        if limits['monthly'] is not None:
            checks.append(('mes', month_key, usage['months'].get(month_key, 0), limits['monthly']))
        if work_id and work_id in limits['perWork'] and limits['perWork'][work_id] is not None:
            checks.append((f'trabalho {work_id}', work_id, usage['works'].get(work_id, 0), limits['perWork'][work_id]))
        if brand_id and brand_id in limits['perBrand'] and limits['perBrand'][brand_id] is not None:
            checks.append((f'marca {brand_id}', brand_id, usage['brands'].get(brand_id, 0), limits['perBrand'][brand_id]))
        if execution_id is None and limits['perExecution'] == 0:
            raise AiLimitError('AI_LIMIT_EXHAUSTED', 'Limite de IA por execucao = 0 (interface); nenhuma chamada foi enviada.')
        for label, _key, used, limit in checks:
            if used >= limit:
                raise AiLimitError(
                    'AI_LIMIT_EXHAUSTED',
                    f'Limite de IA ({label}) esgotado ({used}/{limit}); nenhuma chamada foi enviada. '
                    'Ajuste os limites em Conexoes somente com autorizacao expressa.')
        if execution_id:
            usage['executions'][execution_id] = usage['executions'].get(execution_id, 0) + 1
        usage['days'][day_key] = usage['days'].get(day_key, 0) + 1
        usage['months'][month_key] = usage['months'].get(month_key, 0) + 1
        if work_id:
            usage['works'][work_id] = usage['works'].get(work_id, 0) + 1
        if brand_id:
            usage['brands'][brand_id] = usage['brands'].get(brand_id, 0) + 1
        _prune_usage(usage, day_key)
        _write_atomic(path, doc)
    except AiLimitError:
        raise
    except OSError as exc:
        raise _unavailable(f'Nao foi possivel persistir a reserva do limite de IA ({exc}); nenhuma chamada foi enviada.') from exc
    finally:
        _unlock(fd, lock_path)

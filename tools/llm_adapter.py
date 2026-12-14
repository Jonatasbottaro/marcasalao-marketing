"""Adaptador opcional de modelo de texto local e ponto de extensao de imagem.

Mantem o adaptador de texto (POST /v1/chat/completions, ex.: qwen3:8b)
estritamente separado do ponto de extensao para futuros provedores de imagem.
Nesta etapa, midias visuais continuam baseadas exclusivamente em descritores de
necessidade e selecao de arquivos locais do trabalho.

Nao possui dependencias externas: usa apenas biblioteca padrao Python.
"""

import json
import os
import re
import socket
import time
import urllib.error
import urllib.request
from urllib.parse import urlparse

import studio_ai_limits
import studio_review

DEFAULT_LLM_CONFIG = {
    'schemaVersion': 1,
    'enabled': False,
    'endpoint': 'http://127.0.0.1:11434/v1/chat/completions',
    'model': 'qwen3:8b',
    'timeoutSec': 15.0,
    'temperature': 0.2,
}


class LLMAdapterError(RuntimeError):
    """Erro estruturado do adaptador de modelo local com diagnostico em portugues."""

    def __init__(self, code, message, detail=None):
        super().__init__(message)
        self.code = code
        self.detail = detail


class LLMUnavailableError(LLMAdapterError):
    def __init__(self, message, detail=None):
        super().__init__('LLM_UNAVAILABLE', message, detail=detail)


class LLMTimeoutError(LLMAdapterError):
    def __init__(self, message, detail=None):
        super().__init__('LLM_TIMEOUT', message, detail=detail)


class LLMEmptyResponseError(LLMAdapterError):
    def __init__(self, message, detail=None):
        super().__init__('LLM_EMPTY_RESPONSE', message, detail=detail)


class LLMInvalidJsonError(LLMAdapterError):
    def __init__(self, message, detail=None):
        super().__init__('LLM_INVALID_JSON', message, detail=detail)


def _env_override_defaults():
    cfg = dict(DEFAULT_LLM_CONFIG)
    raw_enabled = os.environ.get('STUDIO_LLM_ENABLED')
    if raw_enabled is not None:
        cfg['enabled'] = raw_enabled.strip().lower() in ('1', 'true', 'yes', 'on')
    raw_endpoint = os.environ.get('STUDIO_LLM_ENDPOINT')
    if raw_endpoint and raw_endpoint.strip():
        cfg['endpoint'] = raw_endpoint.strip()
    raw_model = os.environ.get('STUDIO_LLM_MODEL')
    if raw_model and raw_model.strip():
        cfg['model'] = raw_model.strip()
    raw_timeout = os.environ.get('STUDIO_LLM_TIMEOUT_SEC')
    if raw_timeout and raw_timeout.strip():
        try:
            cfg['timeoutSec'] = float(raw_timeout.strip())
        except ValueError:
            pass
    raw_temp = os.environ.get('STUDIO_LLM_TEMPERATURE')
    if raw_temp and raw_temp.strip():
        try:
            cfg['temperature'] = float(raw_temp.strip())
        except ValueError:
            pass
    raw_effort = os.environ.get('STUDIO_LLM_REASONING_EFFORT')
    if raw_effort and raw_effort.strip():
        cfg['reasoningEffort'] = raw_effort.strip()
    return cfg


MAX_RESPONSE_BYTES = 2_000_000

# ---------------------------------------------------------------------------
# Politica central de chamadas externas de IA (HF-FIRST-05G, Checkpoint B)
#
# Ponto unico de controle no transporte: toda geracao de texto passa por
# TextModelAdapter.request_stage_json e todo diagnostico de Conexoes passa
# por studio_connections._http_get_json, ambos chamando enforce_ai_policy()
# ANTES de transmitir. Sem a variavel STUDIO_AI_POLICY, o comportamento
# normal de operacao e preservado ('external'). Testes/provas definem
# 'stub-only' (so loopback) e/ou STUDIO_AI_BUDGET_CALLS=0: uma Conexao salva
# ou config legada com endpoint externo e BLOQUEADA antes da transmissao,
# sem que o segredo ou a existencia da chave configurem autorizacao.
# O orcamento conta apenas chamadas externas (loopback nao consome); a
# reserva e atomica (lockfile) e persistente (arquivo), e requisicoes com
# erro tambem contam (reserva antes do envio, contabilizacao conservadora).
# ---------------------------------------------------------------------------

AI_POLICIES = ('external', 'offline', 'stub-only')


def ai_policy():
    raw = (os.environ.get('STUDIO_AI_POLICY') or '').strip().lower()
    if not raw:
        return 'external'
    return raw if raw in AI_POLICIES else 'invalid'


def _is_loopback_url(url):
    host = (urlparse(url).hostname or '').lower()
    return host in ('localhost', '::1') or host.startswith('127.')


def _ai_budget_limit():
    raw = (os.environ.get('STUDIO_AI_BUDGET_CALLS') or '').strip()
    if not raw:
        return None
    try:
        value = int(raw)
    except ValueError:
        raise LLMAdapterError(
            'AI_POLICY_UNAVAILABLE',
            'STUDIO_AI_BUDGET_CALLS invalido (esperado inteiro >= 0); chamadas externas bloqueadas por seguranca.')
    if value < 0:
        raise LLMAdapterError(
            'AI_POLICY_UNAVAILABLE',
            'STUDIO_AI_BUDGET_CALLS invalido (esperado inteiro >= 0); chamadas externas bloqueadas por seguranca.')
    return value


def ai_budget_file():
    raw = (os.environ.get('STUDIO_AI_BUDGET_FILE') or '').strip()
    return raw or None


def _budget_state_read(path):
    try:
        with open(path, 'r', encoding='utf-8') as handle:
            doc = json.load(handle)
        used = int(doc.get('used', 0))
        return used if used >= 0 else None
    except (OSError, ValueError, TypeError, AttributeError):
        return None


def _reserve_ai_budget():
    """Reserva atomica de 1 unidade antes da transmissao (falha = nao envia)."""
    limit = _ai_budget_limit()
    if limit is None:
        return
    path = ai_budget_file() or os.path.join('.workspace', 'studio', 'ai-budget.json')
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    lock_path = path + '.lock'
    fd = None
    deadline = time.monotonic() + 10.0
    while fd is None:
        try:
            fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except (FileExistsError, PermissionError):
            # Windows: abrir lock existente pode dar PermissionError (sharing
            # violation) em vez de FileExistsError — ambos sao contencao.
            try:
                if time.time() - os.path.getmtime(lock_path) > 30:
                    os.remove(lock_path)
                    continue
            except OSError:
                pass
            if time.monotonic() > deadline:
                raise LLMAdapterError(
                    'AI_POLICY_UNAVAILABLE',
                    'Nao foi possivel reservar o orcamento de IA (lock ocupado); nenhuma chamada foi enviada.')
            time.sleep(0.05)
    try:
        used = _budget_state_read(path)
        if used is None:
            if os.path.isfile(path):
                raise LLMAdapterError(
                    'AI_POLICY_UNAVAILABLE',
                    'Registro de orcamento de IA ilegivel; chamadas externas bloqueadas por seguranca.')
            used = 0
        if used >= limit:
            raise LLMAdapterError(
                'AI_BUDGET_EXHAUSTED',
                f'Orcamento de chamadas externas de IA esgotado ({used}/{limit}); nenhuma chamada foi enviada. '
                'Aumente STUDIO_AI_BUDGET_CALLS somente com autorizacao expressa ou use o stub local.')
        tmp = f'{path}.tmp-{os.getpid()}'
        with open(tmp, 'w', encoding='utf-8') as handle:
            json.dump({'used': used + 1, 'limit': limit}, handle, ensure_ascii=False)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except LLMAdapterError:
        raise
    except OSError as exc:
        raise LLMAdapterError(
            'AI_POLICY_UNAVAILABLE',
            f'Nao foi possivel persistir a reserva do orcamento de IA ({exc}); nenhuma chamada foi enviada.')
    finally:
        if fd is not None:
            os.close(fd)
            try:
                os.remove(lock_path)
            except OSError:
                pass


def enforce_ai_policy(endpoint, context=None):
    """Bloqueia chamadas externas conforme a politica antes de transmitir.

    HF-FIRST-05H: apos a politica/orcamento de ambiente (05G), aplica tambem
    os limites persistentes salvos pela interface (studio_ai_limits). O mais
    restritivo vence: limite da interface nunca amplia a politica de
    ambiente/teste. `context` opcional {'executionId','workId','brandId'}
    identifica os escopos por execucao/trabalho/marca.
    """
    policy = ai_policy()
    if policy == 'invalid':
        raise LLMAdapterError(
            'AI_POLICY_UNAVAILABLE',
            'STUDIO_AI_POLICY invalido (use external, offline ou stub-only); chamadas bloqueadas por seguranca.')
    if policy == 'offline':
        raise LLMAdapterError(
            'AI_OFFLINE_MODE',
            'Modo offline: chamadas a provedores de IA estao bloqueadas nesta execucao. '
            'O trabalho foi preservado; use o modo Manual/Copiar e importar ou o stub local.')
    if _is_loopback_url(endpoint):
        return
    if policy == 'stub-only':
        raise LLMAdapterError(
            'AI_EXTERNAL_CALL_BLOCKED',
            'Politica stub-only: chamada externa a provedor de IA bloqueada antes do envio '
            '(endpoint nao-loopback). Em testes, use somente o stub local.')
    _reserve_ai_budget()
    try:
        studio_ai_limits.reserve(context)
    except studio_ai_limits.AiLimitError as exc:
        raise LLMAdapterError(exc.code, exc.message) from exc


def ai_policy_status():
    limit = None
    try:
        limit = _ai_budget_limit()
    except LLMAdapterError:
        limit = 'invalid'
    used = None
    budget_file = ai_budget_file()
    if budget_file and os.path.isfile(budget_file):
        used = _budget_state_read(budget_file)
    return {
        'policy': ai_policy(),
        'budgetCallsLimit': limit,
        'budgetCallsUsed': used,
        'budgetFileConfigured': bool(budget_file),
        'externalCallsAllowed': ai_policy() == 'external',
        'persistentLimits': studio_ai_limits.public_status(),
    }


def validate_endpoint_url(url):
    if not isinstance(url, str) or not url.strip():
        raise ValueError('endpoint do modelo local nao pode ser vazio')
    cleaned = url.strip()
    if any(ch.isspace() for ch in cleaned):
        raise ValueError('endpoint do modelo local nao pode conter espacos')
    parsed = urlparse(cleaned)
    if parsed.scheme not in ('http', 'https') or not parsed.hostname:
        raise ValueError('endpoint do modelo local deve usar http:// ou https:// com host valido (ex.: http://127.0.0.1:11434/v1/chat/completions)')
    if parsed.username or parsed.password:
        # Credencial embutida na URL vaza em logs/erros; segredos pertencem ao
        # cofre das Conexoes (campo apiKey interno do adaptador).
        raise ValueError('endpoint do modelo local nao pode embutir credenciais na URL; use o cofre de Conexoes')
    return cleaned


def normalize_llm_config(raw, fallback=None):
    base = dict(fallback or _env_override_defaults())
    if not isinstance(raw, dict):
        return base
    enabled = bool(raw.get('enabled', base['enabled']))
    endpoint = validate_endpoint_url(raw.get('endpoint') if 'endpoint' in raw else base['endpoint'])
    model = str(raw.get('model') if 'model' in raw else base['model']).strip()
    if not model:
        raise ValueError('nome do modelo local nao pode ser vazio (ex.: qwen3:8b)')
    try:
        timeout_sec = float(raw.get('timeoutSec', base['timeoutSec']))
    except (TypeError, ValueError):
        raise ValueError('timeout (segundos) do modelo local deve ser numerico')
    if timeout_sec < 0.2 or timeout_sec > 300.0:
        raise ValueError('timeout do modelo local deve ficar entre 0.2 e 300 segundos')
    try:
        temperature = float(raw.get('temperature', base['temperature']))
    except (TypeError, ValueError):
        raise ValueError('temperature do modelo local deve ser numerica')
    if temperature < 0.0 or temperature > 1.5:
        raise ValueError('temperature do modelo local deve ficar entre 0.0 e 1.5')
    reasoning_effort = raw.get('reasoningEffort', base.get('reasoningEffort'))
    if reasoning_effort is not None:
        reasoning_effort = str(reasoning_effort).strip().lower() or None
        if reasoning_effort is not None and reasoning_effort not in REASONING_EFFORTS:
            raise ValueError('reasoningEffort deve ser um de: ' + ', '.join(REASONING_EFFORTS))
    api_key = raw.get('apiKey', base.get('apiKey'))
    if api_key is not None and not isinstance(api_key, str):
        raise ValueError('apiKey do modelo local deve ser texto')
    if isinstance(api_key, str):
        # Colar uma chave nao pode introduzir espacos/quebras (Authorization
        # Keys AQ. e chaves padrao nao contem whitespace valido).
        api_key = ''.join(api_key.split())
    cfg = {
        'schemaVersion': 1,
        'enabled': enabled,
        'endpoint': endpoint,
        'model': model,
        'timeoutSec': round(timeout_sec, 3),
        'temperature': round(temperature, 3),
        'apiKey': (api_key or '').strip() or None,
    }
    if reasoning_effort:
        cfg['reasoningEffort'] = reasoning_effort
    return cfg


def llm_config_path(studio):
    # Override exclusivo por construcao para testes/provas (isolamento do
    # store real); fora da raiz do studio = erro, nunca fallback silencioso.
    override = (os.environ.get('STUDIO_LLM_CONFIG_FILE') or '').strip()
    if override:
        candidate = override if os.path.isabs(override) else os.path.join(studio.root, override)
        candidate = os.path.realpath(candidate)
        root = os.path.realpath(studio.root)
        if os.path.commonpath([candidate, root]) != root:
            raise ValueError('STUDIO_LLM_CONFIG_FILE fora da raiz do projeto')
        return candidate
    return studio.confine_workspace('.workspace/studio/llm-config.json')


def load_llm_config(studio):
    defaults = _env_override_defaults()
    path = llm_config_path(studio)
    if os.path.isfile(path):
        try:
            with open(path, 'r', encoding='utf-8') as handle:
                raw = json.load(handle)
            return normalize_llm_config(raw, fallback=defaults)
        except (OSError, ValueError):
            return defaults
    return defaults


def save_llm_config(studio, payload):
    current = load_llm_config(studio)
    normalized = normalize_llm_config(payload, fallback=current)
    # Credenciais pertencem as Conexoes/cofre; o arquivo legado nunca guarda chave.
    normalized.pop('apiKey', None)
    target = llm_config_path(studio)
    studio_review.atomic_write_json(target, normalized)
    return normalized


REASONING_EFFORTS = ('minimal', 'low', 'medium', 'high', 'xhigh', 'none')


class _GuardedRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Redirecionamento para outro host e recusado; no mesmo host, as
    credenciais nao sao reenviadas. Evita vazar a chave do provedor
    configurado para um destino escolhido pela resposta do servidor."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is None:
            return None
        if (urlparse(newurl).scheme, urlparse(newurl).netloc) != (urlparse(req.full_url).scheme, urlparse(req.full_url).netloc):
            raise LLMAdapterError(
                'LLM_REDIRECT_BLOCKED',
                'O provedor respondeu com redirecionamento para outro host; recusado por seguranca.')
        new.remove_header('Authorization')
        new.remove_header('x-goog-api-key')
        return new


def extract_json_object_from_text(raw_text):
    """Extrai objeto JSON de texto puro ou cercado em blocos markdown ```json ... ```."""
    if not isinstance(raw_text, str) or not raw_text.strip():
        raise LLMEmptyResponseError('A resposta do modelo ou texto colado esta vazia.')
    stripped = raw_text.strip()

    fence = re.search(r'```(?:json)?\s*([\s\S]*?)```', stripped, re.IGNORECASE)
    candidate = fence.group(1).strip() if fence else stripped

    if not candidate.startswith('{'):
        first_brace = candidate.find('{')
        last_brace = candidate.rfind('}')
        if first_brace != -1 and last_brace > first_brace:
            candidate = candidate[first_brace:last_brace + 1]

    try:
        parsed = json.loads(candidate)
    except json.JSONDecodeError as exc:
        raise LLMInvalidJsonError(
            f'JSON invalido na resposta (linha {exc.lineno}, coluna {exc.colno}): {exc.msg}. '
            'Corrija a sintaxe JSON mantendo apenas um objeto no formato da etapa.',
            detail={'lineno': exc.lineno, 'colno': exc.colno, 'msg': exc.msg},
        )
    if not isinstance(parsed, dict):
        raise LLMInvalidJsonError(
            'A resposta precisa ser um objeto JSON ({...}), e nao lista, numero ou texto solto.'
        )
    return parsed


class TextModelAdapter:
    """Adaptador de texto para servidores locais compativeis com POST /v1/chat/completions."""

    def __init__(self, config):
        self.config = normalize_llm_config(config)

    def request_stage_json(self, stage, system_prompt, user_prompt):
        if not self.config.get('enabled'):
            raise LLMAdapterError(
                'LLM_DISABLED',
                'Adaptador de modelo local esta desligado. Ative-o na aba Planejamento ou use o modo Manual / Copiar e importar.',
            )
        endpoint = validate_endpoint_url(self.config['endpoint'])
        enforce_ai_policy(endpoint)
        timeout_sec = float(self.config['timeoutSec'])
        body = {
            'model': self.config['model'],
            'messages': [
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_prompt},
            ],
            'temperature': float(self.config['temperature']),
            'stream': False,
        }
        # Opt-in explicito (config): provedores compativeis OpenAI aceitam
        # reasoning_effort; omitido por padrao para nao quebrar provedores locais.
        if self.config.get('reasoningEffort'):
            body['reasoning_effort'] = self.config['reasoningEffort']
        encoded = json.dumps(body, ensure_ascii=False).encode('utf-8')
        headers = {'Content-Type': 'application/json', 'Accept': 'application/json'}
        if self.config.get('apiKey'):
            headers['Authorization'] = f'Bearer {self.config["apiKey"]}'
            # Authorization Keys do Gemini (prefixo AQ.) sao aceitas nos dois
            # esquemas documentados; no host oficial enviamos tambem o header
            # nativo, sem vazar a chave para endpoints de terceiros.
            if (urlparse(endpoint).hostname or '').endswith('generativelanguage.googleapis.com'):
                headers['x-goog-api-key'] = self.config['apiKey']
        req = urllib.request.Request(
            endpoint,
            data=encoded,
            headers=headers,
            method='POST',
        )
        opener = urllib.request.build_opener(_GuardedRedirectHandler())
        try:
            with opener.open(req, timeout=timeout_sec) as resp:
                raw_bytes = resp.read(MAX_RESPONSE_BYTES + 1)
                if len(raw_bytes) > MAX_RESPONSE_BYTES:
                    raise LLMAdapterError(
                        'LLM_RESPONSE_TOO_LARGE',
                        f'Resposta do modelo excede o limite de {MAX_RESPONSE_BYTES} bytes na etapa "{stage}". '
                        'Reduza o contexto ou ajuste a proposta.',
                    )
        except urllib.error.HTTPError as exc:
            err_body = ''
            try:
                err_body = exc.read().decode('utf-8', errors='replace')[:300]
            except OSError:
                pass
            raise LLMUnavailableError(
                f'Servidor local retornou HTTP {exc.code} na etapa "{stage}": {err_body or exc.reason}. '
                'Verifique o endpoint e o nome do modelo configurado.',
                detail={'httpStatus': exc.code},
            )
        except urllib.error.URLError as exc:
            reason = exc.reason
            if isinstance(reason, (TimeoutError, socket.timeout)) or 'timed out' in str(reason).lower():
                raise LLMTimeoutError(
                    f'Tempo limite excedido ({timeout_sec}s) aguardando resposta do modelo "{self.config["model"]}" na etapa "{stage}". '
                    'Seu rascunho atual foi preservado.',
                )
            raise LLMUnavailableError(
                f'Modelo local indisponivel em {endpoint}: {reason}. '
                'Confira se o servidor local esta rodando ou use Copiar e importar / Manual.',
            )
        except (TimeoutError, socket.timeout):
            raise LLMTimeoutError(
                f'Tempo limite excedido ({timeout_sec}s) aguardando resposta do modelo "{self.config["model"]}" na etapa "{stage}". '
                'Seu rascunho atual foi preservado.',
            )

        if not raw_bytes or not raw_bytes.strip():
            raise LLMEmptyResponseError(
                f'Servidor local devolveu corpo vazio na etapa "{stage}". Rascunho preservado.'
            )
        try:
            payload = json.loads(raw_bytes.decode('utf-8'))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise LLMInvalidJsonError(
                f'Envelope HTTP do servidor local nao e JSON valido na etapa "{stage}": {exc}.'
            )

        choices = payload.get('choices') if isinstance(payload, dict) else None
        if not isinstance(choices, list) or not choices:
            raise LLMEmptyResponseError(
                f'Resposta do modelo local veio sem "choices" na etapa "{stage}". Rascunho preservado.'
            )
        first = choices[0] if isinstance(choices[0], dict) else {}
        message = first.get('message') if isinstance(first.get('message'), dict) else {}
        content = message.get('content')
        if content is None and isinstance(first.get('text'), str):
            content = first.get('text')
        if not isinstance(content, str) or not content.strip():
            raise LLMEmptyResponseError(
                f'Modelo local "{self.config["model"]}" retornou conteudo vazio na etapa "{stage}". Rascunho preservado.'
            )

        parsed = extract_json_object_from_text(content)
        return {
            'parsed': parsed,
            'rawText': content,
            'model': payload.get('model') or self.config['model'],
            'endpoint': endpoint,
            'usage': payload.get('usage') if isinstance(payload.get('usage'), dict) else None,
        }


class ImageProviderExtensionPoint:
    """Ponto de extensao desacoplado para provedores visuais.

    A geracao de imagens acontece na biblioteca de midia por trabalho
    (studio_media.py + image_adapters.py), por acao confirmada do operador:
    importacao manual, simulador deterministico ou Google Gemini opcional.
    O adaptador de texto acima permanece independente e inalterado.
    """

    provider_id = 'media-library'
    supports_external_generation = True

    @staticmethod
    def status():
        return {
            'providerId': 'media-library',
            'supportsExternalGeneration': True,
            'message': 'Pedidos visuais na biblioteca de midia: importacao manual, simulador e Google Gemini opcional, sempre por acao confirmada.',
        }

    @staticmethod
    def summarize_media_requirements(video_scenes, carousel_cards, work_media_ids):
        available = set(work_media_ids or [])
        requirements = []
        for scene in video_scenes or []:
            mid = str(scene.get('mediaId') or '').strip()
            requirements.append({
                'targetKind': 'video_scene',
                'targetId': scene.get('id'),
                'descriptor': scene.get('requiredMediaDescriptor') or '',
                'mediaId': mid or None,
                'status': 'selected' if (mid and mid in available) else 'pending_local_file',
            })
        for card in carousel_cards or []:
            mid = str(card.get('mediaId') or '').strip()
            requirements.append({
                'targetKind': 'carousel_card',
                'targetId': card.get('id'),
                'descriptor': card.get('requiredMediaDescriptor') or '',
                'mediaId': mid or None,
                'status': 'selected' if (mid and mid in available) else ('optional_text_only' if not card.get('requiredMediaDescriptor') else 'pending_local_file'),
            })
        return requirements

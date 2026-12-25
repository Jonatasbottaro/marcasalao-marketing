"""Fila local persistente de producao em lote para o Video Studio.

Persiste lotes, itens (trabalho + modalidade + perfil) e tentativas em SQLite
sob `.workspace/studio/production-queue.sqlite`, com executor unico em serie por
workspace, cerca de promocao por tentativa, retomada segura apos reinicio e
integracao idempotente com a Revisao e o pacote ZIP.
"""

from __future__ import annotations

import ctypes
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import uuid
from datetime import datetime, timezone

import produce_carousel
import produce_video
import render_hyperframes
import render_local
import studio_review


QUEUE_SCHEMA_VERSION = 1
PREFLIGHT_SCHEMA_VERSION = 1
SNAPSHOT_SCHEMA_VERSION = 2
VALID_STATUSES = ('queued', 'running', 'completed', 'failed', 'cancelled', 'interrupted')
VALID_MODALITIES = ('video', 'carousel', 'motion', 'hyperframes')
# Modos de legenda do trabalho. 'burned' e o legado (legenda queimada + SRT);
# 'clean' e o VIDEO CLEAN (MKT-VIDEO-002): sem legenda queimada e sem SRT,
# roteiro de narracao TXT preservado. So o modulo de video/motion usa o modo.
CAPTIONS_MODES = ('burned', 'clean')
LEASE_STALE_SECONDS = 20.0
EXPORT_TIMEOUT_SECONDS = 300

MODALITY_LABELS = {
    'video': 'Video',
    'carousel': 'Carrossel',
    'motion': 'Motion',
    'hyperframes': 'HyperFrames',
}

# Fase M (missao R4.2, secao 17): a fila congela no snapshot o motor que vai produzir a peca.
# Em trabalho de modelo comercial o motor ja vem do preset e a modalidade alheia e bloqueada;
# em trabalho comum a modalidade escolhida pelo operador e a decisao do motor. Carrossel nao
# produz composicao de video, entao nao entra na tabela.
MODALITY_RENDERERS = {
    'video': 'ffmpeg',
    'motion': 'ffmpeg',
    'hyperframes': 'hyperframes',
}
# `adapter` gravado no manifesto de entrega por cada motor (tools/render_hyperframes.py:42 e
# tools/render_pipeline.py:49). A promocao so certifica entrega do motor congelado no snapshot.
MANIFEST_RENDERERS = {
    'hyperframes': 'hyperframes',
    'ffmpeg': 'local-pipeline-render',
}


def preset_bound(work):
    """O trabalho nasceu de um modelo comercial: a identidade da composicao pertence a um motor."""
    preset = work.get('preset') if isinstance(work.get('preset'), dict) else {}
    return bool(preset.get('presetId') or preset.get('engine'))


def declared_renderer(work):
    """Motor que o trabalho declara usar para composicoes de video ('ffmpeg' quando ausente)."""
    renderer = work.get('renderer') if isinstance(work.get('renderer'), dict) else {}
    return str(renderer.get('adapter') or 'ffmpeg').strip().lower()


def renderer_modality_conflict(work_id, modality, adapter):
    """Motivo de recusa quando a modalidade pede um motor diferente do que o trabalho declara (M.2)."""
    expected = MODALITY_RENDERERS.get(modality)
    if expected is None or adapter == expected:
        return None
    if adapter == 'hyperframes':
        return (
            f'trabalho {work_id} declara o motor HyperFrames. A modalidade {modality} produz pelo '
            'adaptador local, que nao representa a mesma composicao. Enfileire a modalidade HyperFrames.'
        )
    return (
        f'trabalho {work_id} nao declara o motor HyperFrames (motor atual: {adapter}). Escolha o motor '
        'no trabalho antes de enfileirar a modalidade HyperFrames.'
    )


def manifest_renderer(manifest):
    """Identidade do motor declarada no manifesto de entrega (formas dos dois adaptadores)."""
    renderer = manifest.get('renderer') if isinstance(manifest.get('renderer'), dict) else {}
    return str(renderer.get('adapter') or manifest.get('adapter') or '').strip().lower()


def renderer_promotion_conflict(snapshot, manifest):
    """Motivo de recusa quando a entrega promove outro motor (M.3, nenhum fallback oculto)."""
    snap_renderer = snapshot.get('renderer') if isinstance(snapshot.get('renderer'), dict) else {}
    adapter = snap_renderer.get('adapter')
    expected = MANIFEST_RENDERERS.get(adapter)
    if expected is None:
        return None
    found = manifest_renderer(manifest)
    if not found:
        return (f"snapshot congela o motor '{adapter}', mas o manifesto de entrega nao declara motor.")
    if found != expected:
        return (
            f"snapshot congela o motor '{adapter}' (manifesto esperado '{expected}'), "
            f"mas a entrega declara '{found}'."
        )
    return None


def export_tool_for_modality(modality):
    """Ferramenta que produz a modalidade; o motor correspondente ja foi validado no snapshot (M.1)."""
    if modality == 'carousel':
        return 'produce_carousel.py'
    if modality == 'hyperframes':
        return 'render_hyperframes.py'
    return 'produce_video.py'


def hyperframes_runtime_ready(root):
    """Verifica a presenca do runtime HyperFrames pinado e do adaptador (HF-001)."""
    fs = render_local.fs_path
    hf_cli = os.path.join(root, 'renderers', 'hyperframes', 'node_modules', 'hyperframes', 'bin', 'hyperframes.mjs')
    adapter = os.path.join(root, 'renderers', 'hyperframes', 'adapter', 'hf_adapter.mjs')
    wrapper = os.path.join(root, 'renderers', 'hyperframes', 'scripts', 'hf-adapter.sh')
    entry = os.path.join(root, 'tools', 'render_hyperframes.py')
    if not os.path.isfile(fs(hf_cli)):
        return False, 'Runtime HyperFrames ausente: rode npm install em renderers/hyperframes.'
    if not os.path.isfile(fs(adapter)) or not os.path.isfile(fs(wrapper)):
        return False, 'Adaptador HyperFrames ausente: renderers/hyperframes/adapter incompleto.'
    if not os.path.isfile(fs(entry)):
        return False, 'Entrada Python ausente: tools/render_hyperframes.py.'
    return True, None


def _safe_rollback(conn):
    try:
        if conn.in_transaction:
            conn.execute('ROLLBACK')
    except sqlite3.Error:
        pass


def now_iso():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _pid_is_alive(pid):
    if not isinstance(pid, int) or pid <= 0:
        return False
    if os.name == 'nt':
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        STILL_ACTIVE = 259
        handle = ctypes.windll.kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
        if not handle:
            return False
        try:
            exit_code = ctypes.c_ulong()
            if ctypes.windll.kernel32.GetExitCodeProcess(handle, ctypes.byref(exit_code)):
                return exit_code.value == STILL_ACTIVE
            return False
        finally:
            ctypes.windll.kernel32.CloseHandle(handle)
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False


class QueueConflictError(ValueError):
    """Erro de conflito ou indisponibilidade recuperavel na fila."""

    def __init__(self, code, message, can_use_current=False):
        super().__init__(message)
        self.code = code
        self.message = message
        self.can_use_current = can_use_current


class StudioQueue:
    """Gerenciador persistente da fila de producao em lote por workspace."""

    def __init__(self, studio, auto_start=True, db_path=None):
        self.studio = studio
        self.workspace_dir = studio.studio_workspace
        self.db_path = db_path or os.environ.get('STUDIO_QUEUE_DB_PATH') or os.path.join(self.workspace_dir, 'production-queue.sqlite')
        self.fences_dir = os.path.join(self.workspace_dir, 'queue-fences')
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        os.makedirs(self.fences_dir, exist_ok=True)

        self._db_lock = threading.RLock()
        self._wake_event = threading.Event()
        self._stop_event = threading.Event()
        self._worker_thread = None
        self._executor_id = f'exec-{uuid.uuid4().hex[:10]}'
        self._has_lease = False

        self._active_lock = threading.Lock()
        self._active_output_dir = None
        self._active_attempt_id = None
        self._active_item_id = None

        # Hooks opcionais para sincronizacao deterministica em testes
        self._test_before_record_completion = None
        self._test_on_attempt_started = None

        self._init_db()
        if auto_start:
            self.start_executor()

    def _connect(self):
        conn = sqlite3.connect(self.db_path, timeout=30.0, isolation_level=None, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute('PRAGMA journal_mode=WAL')
        conn.execute('PRAGMA foreign_keys=ON')
        return conn

    def _init_db(self):
        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS schema_meta (
                        key TEXT PRIMARY KEY,
                        value TEXT NOT NULL
                    )
                ''')
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS executor_leases (
                        workspace_root TEXT PRIMARY KEY,
                        executor_id TEXT NOT NULL,
                        pid INTEGER NOT NULL,
                        acquired_at TEXT NOT NULL,
                        heartbeat_at TEXT NOT NULL
                    )
                ''')
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS batches (
                        batch_id TEXT PRIMARY KEY,
                        idempotency_key TEXT UNIQUE,
                        label TEXT,
                        created_at TEXT NOT NULL,
                        updated_at TEXT NOT NULL,
                        summary_json TEXT
                    )
                ''')
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS queue_items (
                        item_id TEXT PRIMARY KEY,
                        batch_id TEXT NOT NULL REFERENCES batches(batch_id) ON DELETE CASCADE,
                        position INTEGER NOT NULL,
                        work_id TEXT NOT NULL,
                        modality TEXT NOT NULL,
                        profile_id TEXT NOT NULL,
                        output_dir TEXT NOT NULL,
                        status TEXT NOT NULL,
                        snapshot_json TEXT NOT NULL,
                        snapshot_sha256 TEXT NOT NULL,
                        created_at TEXT NOT NULL,
                        started_at TEXT,
                        finished_at TEXT,
                        updated_at TEXT NOT NULL,
                        error_code TEXT,
                        error_message TEXT,
                        last_attempt_id TEXT,
                        delivery_version_id TEXT,
                        delivery_manifest_path TEXT,
                        delivery_manifest_sha256 TEXT
                    )
                ''')
                conn.execute('''
                    CREATE INDEX IF NOT EXISTS idx_queue_items_batch_pos
                    ON queue_items(batch_id, position)
                ''')
                conn.execute('''
                    CREATE INDEX IF NOT EXISTS idx_queue_items_status_created
                    ON queue_items(status, created_at, position)
                ''')
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS queue_attempts (
                        attempt_id TEXT PRIMARY KEY,
                        item_id TEXT NOT NULL REFERENCES queue_items(item_id) ON DELETE CASCADE,
                        attempt_number INTEGER NOT NULL,
                        snapshot_sha256 TEXT NOT NULL,
                        snapshot_source TEXT NOT NULL,
                        status TEXT NOT NULL,
                        pid INTEGER,
                        fence_path TEXT,
                        staging_dir TEXT,
                        started_at TEXT NOT NULL,
                        finished_at TEXT,
                        error_code TEXT,
                        error_message TEXT,
                        promoted_manifest_path TEXT,
                        promoted_manifest_sha256 TEXT,
                        delivery_version_id TEXT
                    )
                ''')
                conn.execute('''
                    INSERT OR IGNORE INTO schema_meta (key, value) VALUES ('schema_version', ?)
                ''', (str(QUEUE_SCHEMA_VERSION),))
                conn.execute('COMMIT')
            except Exception:
                conn.execute('ROLLBACK')
                raise
            finally:
                conn.close()

    def schema_version(self):
        with self._db_lock:
            conn = self._connect()
            try:
                row = conn.execute("SELECT value FROM schema_meta WHERE key='schema_version'").fetchone()
                return int(row['value']) if row else 0
            finally:
                conn.close()

    # ---- Lease de executor unico por workspace ----
    def acquire_executor_lease(self):
        now = now_iso()
        now_ts = time.time()
        pid = os.getpid()
        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                row = conn.execute(
                    'SELECT * FROM executor_leases WHERE workspace_root=?',
                    (self.studio.root,),
                ).fetchone()
                if row is not None and row['executor_id'] != self._executor_id:
                    other_pid = int(row['pid'])
                    try:
                        hb_dt = datetime.strptime(row['heartbeat_at'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
                        age = now_ts - hb_dt.timestamp()
                    except ValueError:
                        age = LEASE_STALE_SECONDS + 1
                    if _pid_is_alive(other_pid) and age < LEASE_STALE_SECONDS:
                        conn.execute('ROLLBACK')
                        self._has_lease = False
                        return False
                conn.execute('''
                    INSERT INTO executor_leases (workspace_root, executor_id, pid, acquired_at, heartbeat_at)
                    VALUES (?, ?, ?, ?, ?)
                    ON CONFLICT(workspace_root) DO UPDATE SET
                        executor_id=excluded.executor_id,
                        pid=excluded.pid,
                        acquired_at=excluded.acquired_at,
                        heartbeat_at=excluded.heartbeat_at
                ''', (self.studio.root, self._executor_id, pid, now, now))
                conn.execute('COMMIT')
                self._has_lease = True
                return True
            except Exception:
                conn.execute('ROLLBACK')
                raise
            finally:
                conn.close()

    def refresh_executor_lease(self):
        now = now_iso()
        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                cur = conn.execute(
                    'UPDATE executor_leases SET heartbeat_at=? WHERE workspace_root=? AND executor_id=?',
                    (now, self.studio.root, self._executor_id),
                )
                conn.execute('COMMIT')
                self._has_lease = cur.rowcount == 1
                return self._has_lease
            except Exception:
                conn.execute('ROLLBACK')
                raise
            finally:
                conn.close()

    def release_executor_lease(self):
        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                conn.execute(
                    'DELETE FROM executor_leases WHERE workspace_root=? AND executor_id=?',
                    (self.studio.root, self._executor_id),
                )
                conn.execute('COMMIT')
            except Exception:
                conn.execute('ROLLBACK')
            finally:
                conn.close()
        self._has_lease = False

    def start_executor(self):
        if self._worker_thread is not None and self._worker_thread.is_alive():
            return
        self._stop_event.clear()
        if self.acquire_executor_lease():
            self.recover_on_startup()
        self._worker_thread = threading.Thread(target=self._worker_loop, daemon=True, name='studio-queue-worker')
        self._worker_thread.start()
        self._wake_event.set()

    def stop_executor(self, timeout=5.0):
        self._stop_event.set()
        self._wake_event.set()
        if self._worker_thread is not None and self._worker_thread.is_alive():
            self._worker_thread.join(timeout=timeout)
        self.release_executor_lease()

    def is_destination_active(self, output_dir_rel):
        norm = self.studio._normalize_rel(output_dir_rel)
        with self._active_lock:
            return self._active_output_dir == norm

    def _set_active_destination(self, output_dir_rel, item_id=None, attempt_id=None):
        norm = self.studio._normalize_rel(output_dir_rel) if output_dir_rel else None
        with self._active_lock:
            self._active_output_dir = norm
            self._active_item_id = item_id
            self._active_attempt_id = attempt_id

    # ---- Planejamento e validacao de destinos ----
    def _catalog_for_project(self, project_rel):
        listing = self.studio.list_profiles(project_rel or None)
        all_profiles = listing.get('profiles') or []
        by_id = {p['id']: p for p in all_profiles if isinstance(p, dict) and p.get('id')}
        video_profiles = {
            pid: p for pid, p in by_id.items()
            if p.get('mediaKind') == 'video' and p.get('availability') == 'allowed' and p.get('localExportVideo')
        }
        image_profiles = {
            pid: p for pid, p in by_id.items()
            if p.get('mediaKind') == 'image' and p.get('availability') == 'allowed' and p.get('localExportCarousel')
        }
        motion_profiles = {
            pid: p for pid, p in by_id.items()
            if p.get('mediaKind') == 'video' and p.get('availability') == 'allowed' and p.get('localExportMotion')
        }
        return {
            'all': by_id,
            'video': video_profiles,
            'carousel': image_profiles,
            'motion': motion_profiles,
            'project': listing.get('project'),
        }

    def _build_frozen_snapshot(self, work_id, modality, profile_id):
        if modality not in VALID_MODALITIES:
            raise ValueError(f'modalidade invalida: {modality}')
        opened = self.studio.open_work(work_id)
        work = opened['work']
        project_rel = work.get('project')
        if not project_rel:
            raise ValueError(f'trabalho {work_id} sem projeto configurado')
        cat = self._catalog_for_project(project_rel)
        wpaths = work.get('paths') or self.studio.work_paths(work_id)
        # M.1/M.2: em trabalho de modelo comercial o motor vem do preset; em trabalho comum a
        # modalidade escolhida na fila define o motor e o snapshot congela essa definicao.
        renderer_adapter = declared_renderer(work)
        frozen_renderer = MODALITY_RENDERERS.get(modality, renderer_adapter)
        if preset_bound(work):
            conflict = renderer_modality_conflict(work_id, modality, renderer_adapter)
            if conflict:
                raise ValueError(conflict)
            frozen_renderer = renderer_adapter

        if modality == 'carousel':
            if profile_id not in cat['carousel']:
                pmeta = cat['all'].get(profile_id)
                reason = (pmeta or {}).get('blockReason') or f'perfil de carrossel indisponivel no catalogo/allowlist: {profile_id}'
                raise ValueError(reason)
            req = opened.get('carouselRequest')
            if not isinstance(req, dict) or not req.get('cards'):
                raise ValueError(f'trabalho {work_id} nao possui carrossel salvo com cards')
            req_snapshot = json.loads(json.dumps(req))
            req_snapshot['project'] = project_rel
            req_snapshot['profile'] = profile_id
            motion_snapshot = None
            output_dir = wpaths['carouselDeliveryDir']
            draft_fp, _ = studio_review.compute_draft_snapshot(
                self.studio, 'carousel', None, req_snapshot, None, profile_id=profile_id
            )
            media_origins = studio_review._hash_media_list(self.studio, req_snapshot.get('media', []))
        else:
            if profile_id not in cat['video']:
                pmeta = cat['all'].get(profile_id)
                reason = (pmeta or {}).get('blockReason') or f'perfil de video indisponivel no catalogo/allowlist: {profile_id}'
                raise ValueError(reason)
            pmeta = cat['video'][profile_id]
            req = opened.get('videoRequest')
            if not isinstance(req, dict) or not req.get('scenes'):
                raise ValueError(f'trabalho {work_id} nao possui pedido de video salvo com cenas')
            req_snapshot = json.loads(json.dumps(req))
            req_snapshot['project'] = project_rel
            profiles_list = list(req_snapshot.get('profiles') or [])
            if profile_id not in profiles_list:
                profiles_list.append(profile_id)
            req_snapshot['profiles'] = profiles_list

            motion_snapshot = None
            native_snapshot = None
            output_dir = wpaths['videoDeliveryDir']
            if modality == 'hyperframes':
                output_dir = wpaths['hyperframesDeliveryDir']
                renderer = work.get('renderer') if isinstance(work.get('renderer'), dict) else {}
                if renderer.get('adapter') == 'hyperframes' and renderer.get('nativeProject'):
                    native_snapshot = self.studio.native_project_inventory(renderer['nativeProject'])
            if modality == 'motion':
                if profile_id not in cat['motion']:
                    raise ValueError(f'Motion local disponivel apenas para perfis verticais 9:16 ({profile_id} e {pmeta.get("aspectRatio")})')
                mplan = opened.get('motionPlan')
                if not isinstance(mplan, dict) or not mplan.get('effects'):
                    raise ValueError(f'trabalho {work_id} nao possui MotionPlan salvo com efeitos')
                motion_snapshot = json.loads(json.dumps(mplan))
                if req_snapshot.get('id'):
                    motion_snapshot['requestId'] = req_snapshot['id']
                output_dir = wpaths['motionDeliveryDir']

            draft_fp, _ = studio_review.compute_draft_snapshot(
                self.studio, modality, req_snapshot, None, motion_snapshot, profile_id=profile_id,
                native_project_sha256=native_snapshot['sha256'] if native_snapshot else None,
            )
            media_origins = studio_review._hash_media_list(self.studio, req_snapshot.get('media', []))

        project_abs = self.studio.confine(project_rel)
        if not os.path.isfile(render_local.fs_path(project_abs)):
            raise ValueError(f'ProjectManifest do trabalho {work_id} nao encontrado: {project_rel}')
        project_sha = render_local.sha256_file(project_abs)

        captions_mode = work.get('captionsMode')
        if captions_mode not in CAPTIONS_MODES:
            captions_mode = 'burned'
        if modality == 'hyperframes':
            # O motor HyperFrames e sempre VIDEO CLEAN (MKT-VIDEO-002/MKT-VIDEO-003)
            captions_mode = 'clean'

        snapshot = {
            'schemaVersion': SNAPSHOT_SCHEMA_VERSION,
            'workId': work_id,
            'workTitle': work.get('title') or work_id,
            'project': project_rel,
            'projectManifestSha256': project_sha,
            'workUpdatedAt': work.get('updatedAt'),
            'modality': modality,
            'profileId': profile_id,
            'outputDir': output_dir,
            'captionsMode': captions_mode,
            'request': req_snapshot,
            'motionPlan': motion_snapshot,
            'mediaOrigins': media_origins,
            'draftFingerprint': draft_fp,
        }
        if modality != 'carousel':
            # M.1: a fila declara o motor que vai produzir a peca; o manifesto confirma na promocao.
            snapshot['renderer'] = {'adapter': frozen_renderer}
        if modality == 'hyperframes':
            # O adaptador exige tenant real (guardrails por marca); congela a
            # resolucao do Studio (tenantId do trabalho -> brandTheme do projeto)
            # para o executor nao depender do id do manifesto do projeto.
            tenant_id = self.studio._resolve_tenant_id(work_id=work_id, project_rel=project_rel)
            if not tenant_id:
                raise ValueError(f'trabalho {work_id} sem tenant resolvivel para render HyperFrames')
            if native_snapshot:
                snapshot['renderer'].update({'mode': 'native', 'nativeProject': native_snapshot['path']})
                snapshot['nativeProject'] = native_snapshot
            snapshot['tenantId'] = tenant_id
        snapshot_sha = studio_review.canonical_sha256(snapshot)
        return snapshot, snapshot_sha

    @staticmethod
    def _extract_preview_error(preview_res, default='Rascunho rejeitado na previa.'):
        if not isinstance(preview_res, dict):
            return default
        result = preview_res.get('result')
        if isinstance(result, dict):
            overflow = result.get('overflowCards')
            if isinstance(overflow, list) and overflow:
                return (
                    'Texto excede a area do card no carrossel ('
                    + ', '.join(str(c) for c in overflow)
                    + '). Reduza o texto dos cards indicados.'
                )
            err_msg = result.get('error')
            if isinstance(err_msg, str) and err_msg.strip():
                return err_msg.strip()
            profiles = result.get('profiles')
            if isinstance(profiles, list):
                for entry in profiles:
                    if isinstance(entry, dict) and entry.get('status') != 'compiled':
                        return StudioQueue._extract_profile_preview_error(entry)
        rc = preview_res.get('returncode')
        if rc not in (None, 0):
            return f'{default} (codigo {rc})'
        return default

    @staticmethod
    def _extract_profile_preview_error(profile_entry):
        if not isinstance(profile_entry, dict):
            return 'Perfil rejeitado na previa.'
        errors = profile_entry.get('errors') or []
        parts = []
        for item in errors:
            if not isinstance(item, dict):
                continue
            msg = str(item.get('message') or '').strip()
            code = str(item.get('code') or '').strip()
            path = str(item.get('path') or '').strip()
            if msg and code and code not in msg:
                piece = f'{code}: {msg}'
            else:
                piece = msg or code
            if path and path not in piece:
                piece = f'{piece} ({path})' if piece else path
            if piece:
                parts.append(piece)
        if parts:
            return '; '.join(parts)
        fcode = profile_entry.get('failureCode')
        if isinstance(fcode, str) and fcode.strip():
            return f'Perfil rejeitado na previa ({fcode.strip()}).'
        return 'Perfil rejeitado na previa.'

    def plan_batch(self, work_ids):
        """Lista opcoes disponiveis e indisponiveis por trabalho antes da confirmacao."""
        if not isinstance(work_ids, list) or not work_ids:
            raise ValueError('selecione pelo menos um trabalho')
        works_out = []
        seen = set()
        for wid in work_ids:
            if not isinstance(wid, str) or wid in seen:
                continue
            seen.add(wid)
            opened = self.studio.open_work(wid)
            work = opened['work']
            project_rel = work.get('project')
            cat = self._catalog_for_project(project_rel)
            wpaths = work.get('paths') or self.studio.work_paths(wid)
            v_req = opened.get('videoRequest')
            c_req = opened.get('carouselRequest')
            m_plan = opened.get('motionPlan')
            # M.1/M.2: o plano declara o motor do trabalho. So o modelo comercial tem motor preso;
            # em trabalho comum a modalidade escolhida define o motor e por isso nunca e bloqueada.
            work_adapter = declared_renderer(work)
            from_model = preset_bound(work)
            video_engine_reason = renderer_modality_conflict(wid, 'video', work_adapter) if from_model else None
            motion_engine_reason = renderer_modality_conflict(wid, 'motion', work_adapter) if from_model else None

            options = []
            # Videos
            v_check_ok = None
            v_check_err = None
            v_profile_map = {}
            v_preview_rc = 0
            if isinstance(v_req, dict) and v_req.get('scenes'):
                try:
                    tmp_req = json.loads(json.dumps(v_req))
                    tmp_req['project'] = project_rel
                    req_profiles = list(tmp_req.get('profiles') or [])
                    if req_profiles:
                        for pid, pmeta in cat['all'].items():
                            if (
                                pmeta.get('mediaKind') == 'video'
                                and pmeta.get('availability') == 'allowed'
                                and pmeta.get('localExportVideo')
                                and pid not in req_profiles
                            ):
                                req_profiles.append(pid)
                        tmp_req['profiles'] = req_profiles
                    v_prev = self.studio.preview(tmp_req, kind='video')
                    v_preview_rc = v_prev.get('returncode', 0) if isinstance(v_prev, dict) else 1
                    v_res = (v_prev.get('result') or {}) if isinstance(v_prev, dict) else {}
                    v_profiles = v_res.get('profiles') if isinstance(v_res, dict) else None
                    if v_res.get('status') == 'error' or (v_preview_rc != 0 and not isinstance(v_profiles, list)):
                        v_check_ok = False
                        v_check_err = self._extract_preview_error(v_prev, 'Rascunho de video rejeitado na previa.')
                    else:
                        if isinstance(v_profiles, list):
                            v_profile_map = {
                                p['profileId']: p for p in v_profiles
                                if isinstance(p, dict) and p.get('profileId')
                            }
                        if v_preview_rc != 0 and not v_profile_map:
                            v_check_ok = False
                            v_check_err = self._extract_preview_error(v_prev, 'Rascunho de video rejeitado na previa.')
                        else:
                            v_check_ok = True
                except Exception as exc:
                    v_check_ok = False
                    v_check_err = str(exc)
            else:
                v_check_ok = False
                v_check_err = 'Rascunho de video ausente ou sem cenas salvas.'

            for pid, pmeta in cat['all'].items():
                if pmeta.get('mediaKind') != 'video':
                    continue
                if pmeta.get('availability') != 'allowed' and not (isinstance(v_req, dict) and pid in (v_req.get('profiles') or [])):
                    continue
                selected_in_req = isinstance(v_req, dict) and pid in (v_req.get('profiles') or [])
                local_ok = bool(pmeta.get('availability') == 'allowed' and pmeta.get('localExportVideo'))
                p_entry = v_profile_map.get(pid)
                if video_engine_reason:
                    avail = False
                    reason = video_engine_reason
                elif not local_ok:
                    avail = False
                    reason = pmeta.get('blockReason') or (pmeta.get('localExport') or {}).get('video', {}).get('reason') or 'Perfil indisponivel para video local.'
                elif not v_check_ok:
                    avail = False
                    reason = v_check_err
                elif p_entry is not None and p_entry.get('status') != 'compiled':
                    avail = False
                    reason = self._extract_profile_preview_error(p_entry)
                elif v_preview_rc != 0 and p_entry is None:
                    avail = False
                    reason = self._extract_preview_error({'returncode': v_preview_rc, 'result': {}}, 'Rascunho de video rejeitado na previa.')
                else:
                    avail = True
                    reason = None
                options.append({
                    'workId': wid,
                    'workTitle': work.get('title') or wid,
                    'project': project_rel,
                    'modality': 'video',
                    'modalityLabel': 'Video',
                    'profileId': pid,
                    'profileLabel': pmeta.get('name') or pid,
                    'aspectRatio': pmeta.get('aspectRatio'),
                    'outputDir': wpaths['videoDeliveryDir'],
                    'selectedByDefault': selected_in_req and avail,
                    'available': avail,
                    'unavailableReason': reason,
                })

            # Carrosseis
            c_check_ok = None
            c_check_err = None
            if isinstance(c_req, dict) and c_req.get('cards'):
                try:
                    tmp_creq = json.loads(json.dumps(c_req))
                    tmp_creq['project'] = project_rel
                    c_prev = self.studio.preview(tmp_creq, kind='carousel')
                    c_rc = c_prev.get('returncode', 0) if isinstance(c_prev, dict) else 1
                    c_res = (c_prev.get('result') or {}) if isinstance(c_prev, dict) else {}
                    if c_rc != 0 or c_res.get('status') == 'error' or c_res.get('overflowCards'):
                        c_check_ok = False
                        c_check_err = self._extract_preview_error(c_prev, 'Rascunho de carrossel rejeitado na previa.')
                    else:
                        c_check_ok = True
                except Exception as exc:
                    c_check_ok = False
                    c_check_err = str(exc)
            else:
                c_check_ok = False
                c_check_err = 'Rascunho de carrossel ausente ou sem cards salvos.'

            for pid, pmeta in cat['all'].items():
                if pmeta.get('mediaKind') != 'image':
                    continue
                if pmeta.get('availability') != 'allowed' and not (isinstance(c_req, dict) and c_req.get('profile') == pid):
                    continue
                selected_in_req = isinstance(c_req, dict) and c_req.get('profile') == pid
                local_ok = bool(pmeta.get('availability') == 'allowed' and pmeta.get('localExportCarousel'))
                avail = bool(c_check_ok and local_ok)
                if not local_ok:
                    reason = pmeta.get('blockReason') or (pmeta.get('localExport') or {}).get('carousel', {}).get('reason') or 'Perfil indisponivel para carrossel local.'
                elif not c_check_ok:
                    reason = c_check_err
                else:
                    reason = None
                options.append({
                    'workId': wid,
                    'workTitle': work.get('title') or wid,
                    'project': project_rel,
                    'modality': 'carousel',
                    'modalityLabel': 'Carrossel',
                    'profileId': pid,
                    'profileLabel': pmeta.get('name') or pid,
                    'aspectRatio': pmeta.get('aspectRatio'),
                    'outputDir': wpaths['carouselDeliveryDir'],
                    'selectedByDefault': selected_in_req and avail,
                    'available': avail,
                    'unavailableReason': reason,
                })

            # Motion (somente 9:16 quando permitido)
            has_motion = isinstance(m_plan, dict) and bool(m_plan.get('effects'))
            motion_candidates = [
                pid for pid, pmeta in cat['all'].items()
                if pmeta.get('mediaKind') == 'video'
                and pmeta.get('availability') == 'allowed'
                and pmeta.get('aspectRatio') == '9:16'
                and pmeta.get('localExportMotion')
            ]
            m_check_ok = True
            m_check_err = None
            m_profile_map = {}
            if v_check_ok and has_motion and motion_candidates:
                try:
                    tmp_mreq = json.loads(json.dumps(v_req))
                    tmp_mreq['project'] = project_rel
                    tmp_mreq['profiles'] = motion_candidates
                    tmp_mplan = json.loads(json.dumps(m_plan))
                    if tmp_mreq.get('id'):
                        tmp_mplan['requestId'] = tmp_mreq['id']
                    m_prev = self.studio.preview(tmp_mreq, kind='video', motion_plan=tmp_mplan)
                    m_rc = m_prev.get('returncode', 0) if isinstance(m_prev, dict) else 1
                    m_res = (m_prev.get('result') or {}) if isinstance(m_prev, dict) else {}
                    m_profiles = m_res.get('profiles') if isinstance(m_res, dict) else None
                    if m_res.get('status') == 'error' or (m_rc != 0 and not isinstance(m_profiles, list)):
                        m_check_ok = False
                        m_check_err = self._extract_preview_error(m_prev, 'Plano de Motion rejeitado na previa.')
                    else:
                        if isinstance(m_profiles, list):
                            m_profile_map = {
                                p['profileId']: p for p in m_profiles
                                if isinstance(p, dict) and p.get('profileId')
                            }
                        if m_rc != 0 and not m_profile_map:
                            m_check_ok = False
                            m_check_err = self._extract_preview_error(m_prev, 'Plano de Motion rejeitado na previa.')
                except Exception as exc:
                    m_check_ok = False
                    m_check_err = str(exc)

            for pid, pmeta in cat['all'].items():
                if pmeta.get('mediaKind') != 'video':
                    continue
                if pmeta.get('availability') != 'allowed':
                    continue
                is_vertical = pmeta.get('aspectRatio') == '9:16'
                local_ok = bool(pmeta.get('localExportMotion'))
                m_entry = m_profile_map.get(pid)
                if motion_engine_reason:
                    avail = False
                    reason = motion_engine_reason
                elif not is_vertical:
                    avail = False
                    reason = f'Motion local exige perfil vertical 9:16 ({pid} e {pmeta.get("aspectRatio")}).'
                elif not local_ok:
                    avail = False
                    reason = pmeta.get('blockReason') or 'Perfil indisponivel para Motion local.'
                elif not has_motion:
                    avail = False
                    reason = 'Plano de Motion sem efeitos salvos.'
                elif not v_check_ok:
                    avail = False
                    reason = v_check_err
                elif not m_check_ok:
                    avail = False
                    reason = m_check_err
                elif m_entry is not None and m_entry.get('status') != 'compiled':
                    avail = False
                    reason = self._extract_profile_preview_error(m_entry)
                else:
                    avail = True
                    reason = None
                options.append({
                    'workId': wid,
                    'workTitle': work.get('title') or wid,
                    'project': project_rel,
                    'modality': 'motion',
                    'modalityLabel': 'Motion',
                    'profileId': pid,
                    'profileLabel': f'{pmeta.get("name") or pid} (Motion)',
                    'aspectRatio': pmeta.get('aspectRatio'),
                    'outputDir': wpaths['motionDeliveryDir'],
                    'selectedByDefault': bool(avail),
                    'available': avail,
                    'unavailableReason': reason,
                })

            # HyperFrames (somente quando o trabalho seleciona o motor explicitamente)
            if work_adapter == 'hyperframes':
                hf_ok, hf_reason = hyperframes_runtime_ready(self.studio.root)
                for pid, pmeta in cat['all'].items():
                    if pmeta.get('mediaKind') != 'video':
                        continue
                    if pmeta.get('availability') != 'allowed' and not (isinstance(v_req, dict) and pid in (v_req.get('profiles') or [])):
                        continue
                    selected_in_req = isinstance(v_req, dict) and pid in (v_req.get('profiles') or [])
                    local_ok = bool(pmeta.get('availability') == 'allowed' and pmeta.get('localExportVideo'))
                    p_entry = v_profile_map.get(pid)
                    if not local_ok:
                        avail = False
                        reason = pmeta.get('blockReason') or 'Perfil indisponivel para video local.'
                    elif not hf_ok:
                        avail = False
                        reason = hf_reason
                    elif not v_check_ok:
                        avail = False
                        reason = v_check_err
                    elif p_entry is not None and p_entry.get('status') != 'compiled':
                        avail = False
                        reason = self._extract_profile_preview_error(p_entry)
                    else:
                        avail = True
                        reason = None
                    options.append({
                        'workId': wid,
                        'workTitle': work.get('title') or wid,
                        'project': project_rel,
                        'modality': 'hyperframes',
                        'modalityLabel': 'HyperFrames',
                        'profileId': pid,
                        'profileLabel': f'{pmeta.get("name") or pid} (HyperFrames)',
                        'aspectRatio': pmeta.get('aspectRatio'),
                        'outputDir': wpaths['hyperframesDeliveryDir'],
                        'selectedByDefault': selected_in_req and avail,
                        'available': avail,
                        'unavailableReason': reason,
                    })

            # D5 (HF-FIRST-01A): video/hyperframes/motion do mesmo perfil eram
            # pre-marcados juntos pelo selectedByDefault de origem, o que
            # enfileirava o mesmo destino duas vezes por motores diferentes.
            # Normaliza: por (trabalho, perfil), no maximo um destino marcado
            # por padrao — o motor principal (hyperframes) prevalece. A escolha
            # explicita do usuario no modal nao passa por este plano.
            _mode_pref = {'hyperframes': 0, 'video': 1, 'motion': 2, 'carousel': 3}
            _by_profile = {}
            for _opt in options:
                _by_profile.setdefault(_opt.get('profileId'), []).append(_opt)
            for _group in _by_profile.values():
                _marked = [o for o in _group if o.get('selectedByDefault')]
                if len(_marked) > 1:
                    _marked.sort(key=lambda o: _mode_pref.get(o.get('modality'), 99))
                    for _extra in _marked[1:]:
                        _extra['selectedByDefault'] = False

            works_out.append({
                'workId': wid,
                'title': work.get('title') or wid,
                'project': project_rel,
                'updatedAt': work.get('updatedAt'),
                'renderer': work_adapter,
                'presetBound': from_model,
                'allowlist': (cat.get('project') or {}).get('outputProfiles'),
                'options': options,
            })

        return {'works': works_out}

    # ---- Enfileiramento idempotente ----
    def enqueue_batch(self, items, idempotency_key=None, label=None, force_new=False):
        # HF-FIRST-05H Fase E: a chave de idempotencia fica VINCULADA ao
        # conteudo da operacao (impressao dos snapshots congelados: trabalho,
        # modalidade, perfil e hash do snapshot, que por sua vez vincula a
        # versao do trabalho). Reenvio identico devolve o lote existente;
        # mesma chave com conteudo diferente e conflito explicito; producao
        # deliberadamente nova usa chave nova e/ou force_new=True.
        if not isinstance(items, list) or not items:
            raise ValueError('selecione pelo menos uma peca para enfileirar')
        clean_key = idempotency_key.strip() if isinstance(idempotency_key, str) and idempotency_key.strip() else None

        prepared = []
        seen_tuples = set()
        for entry in items:
            if not isinstance(entry, dict):
                raise ValueError('item de lote invalido')
            wid = entry.get('workId')
            mod = entry.get('modality')
            pid = entry.get('profileId')
            key = (wid, mod, pid)
            if key in seen_tuples:
                continue
            seen_tuples.add(key)
            snapshot, snap_sha = self._build_frozen_snapshot(wid, mod, pid)
            prepared.append((wid, mod, pid, snapshot['outputDir'], snapshot, snap_sha))

        if not prepared:
            raise ValueError('nenhuma peca valida selecionada para o lote')

        fingerprint = hashlib.sha256(json.dumps(
            [[wid, mod, pid, snap_sha] for (wid, mod, pid, _out, _snap, snap_sha) in prepared],
            ensure_ascii=False, separators=(',', ':')).encode('utf-8')).hexdigest()

        def _stored_fingerprint(conn, batch_id_value):
            row = conn.execute(
                'SELECT summary_json FROM batches WHERE batch_id=?', (batch_id_value,)).fetchone()
            if row is None or not row['summary_json']:
                return None
            try:
                doc = json.loads(row['summary_json'])
            except (ValueError, TypeError):
                return None
            return doc.get('operationFingerprint') if isinstance(doc, dict) else None

        batch_id = f'batch-{uuid.uuid4().hex[:10]}'
        now = now_iso()
        deduplicated_id = None
        deduplicated_by = None

        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                if clean_key:
                    existing = conn.execute(
                        'SELECT batch_id FROM batches WHERE idempotency_key=?',
                        (clean_key,),
                    ).fetchone()
                    if existing is not None:
                        stored = _stored_fingerprint(conn, existing['batch_id'])
                        if stored is not None and stored != fingerprint:
                            conn.execute('ROLLBACK')
                            raise ValueError(
                                'IDEMPOTENCY_KEY_CONFLICT: esta chave ja foi usada para outra operacao '
                                '(trabalho/versao/parametros diferentes). Use uma nova chave para produzir '
                                'conteudo diferente; nenhum lote duplicado foi criado.')
                        deduplicated_id = existing['batch_id']
                        deduplicated_by = 'idempotency-key'
                # Sem a MESMA chave, um novo enqueue e uma producao deliberada
                # e cria item distinto (contrato C09/test_08 da fila): o retry
                # de rede/duplo clique e deduplicado no cliente reusando a
                # mesma chave por tentativa, e o servidor garante o vinculo
                # chave<->conteudo acima. Deduplicar so pela impressao aqui
                # suprimiria producoes legitimas repetidas do mesmo trabalho.
                if deduplicated_id is not None:
                    conn.execute('ROLLBACK')
                else:
                    conn.execute('''
                        INSERT INTO batches (batch_id, idempotency_key, label, created_at, updated_at, summary_json)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (batch_id, clean_key, label or f'Lote ({len(prepared)} pecas)', now, now,
                          json.dumps({'operationFingerprint': fingerprint}, ensure_ascii=False)))

                    for pos, (wid, mod, pid, out_dir, snap, snap_sha) in enumerate(prepared, start=1):
                        item_id = f'item-{uuid.uuid4().hex[:10]}'
                        conn.execute('''
                            INSERT INTO queue_items (
                                item_id, batch_id, position, work_id, modality, profile_id, output_dir,
                                status, snapshot_json, snapshot_sha256, created_at, updated_at
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, 'queued', ?, ?, ?, ?)
                        ''', (
                            item_id, batch_id, pos, wid, mod, pid, out_dir,
                            json.dumps(snap, ensure_ascii=False), snap_sha, now, now,
                        ))
                    conn.execute('COMMIT')
            except Exception:
                try:
                    conn.execute('ROLLBACK')
                except Exception:
                    pass
                raise
            finally:
                conn.close()

        if deduplicated_id is not None:
            batch = self.get_batch(deduplicated_id)
            batch['deduplicated'] = True
            batch['deduplicatedBy'] = deduplicated_by
            return batch
        self._wake_event.set()
        batch = self.get_batch(batch_id)
        batch['deduplicated'] = False
        batch['deduplicatedBy'] = None
        return batch

    # ---- Consultas e resumo ----
    def _row_to_item_dict(self, row, attempts_by_item=None):
        snap = json.loads(row['snapshot_json'])
        attempts = list((attempts_by_item or {}).get(row['item_id'], []))
        can_use_current = row['error_code'] in ('MEDIA_DIVERGENCE', 'PROJECT_DIVERGENCE', 'NATIVE_PROJECT_DIVERGENCE', 'SNAPSHOT_UNAVAILABLE', 'SNAPSHOT_LEGACY')
        return {
            'itemId': row['item_id'],
            'batchId': row['batch_id'],
            'position': row['position'],
            'workId': row['work_id'],
            'workTitle': snap.get('workTitle') or row['work_id'],
            'project': snap.get('project'),
            'modality': row['modality'],
            'modalityLabel': MODALITY_LABELS.get(row['modality'], row['modality']),
            'profileId': row['profile_id'],
            'outputDir': row['output_dir'],
            'status': row['status'],
            'snapshotSha256': row['snapshot_sha256'],
            'draftFingerprint': snap.get('draftFingerprint'),
            'createdAt': row['created_at'],
            'startedAt': row['started_at'],
            'finishedAt': row['finished_at'],
            'updatedAt': row['updated_at'],
            'errorCode': row['error_code'],
            'errorMessage': row['error_message'],
            'canUseCurrent': can_use_current,
            'lastAttemptId': row['last_attempt_id'],
            'deliveryVersionId': row['delivery_version_id'],
            'deliveryManifestPath': row['delivery_manifest_path'],
            'deliveryManifestSha256': row['delivery_manifest_sha256'],
            'attempts': attempts,
        }

    @staticmethod
    def _derive_batch_counts(items):
        counts = {s: 0 for s in VALID_STATUSES}
        for it in items:
            st = it['status']
            if st in counts:
                counts[st] += 1
        total = len(items)
        if counts['running'] > 0:
            batch_status = 'running'
        elif counts['queued'] > 0:
            batch_status = 'queued'
        elif total > 0 and counts['completed'] == total:
            batch_status = 'completed'
        elif total > 0 and counts['cancelled'] == total:
            batch_status = 'cancelled'
        elif counts['completed'] > 0:
            batch_status = 'partial'
        elif counts['interrupted'] > 0:
            batch_status = 'interrupted'
        else:
            batch_status = 'failed'
        return {
            'total': total,
            **counts,
            'batchStatus': batch_status,
        }

    def _load_attempts_map(self, conn, item_ids):
        if not item_ids:
            return {}
        placeholders = ','.join('?' for _ in item_ids)
        rows = conn.execute(
            f'SELECT * FROM queue_attempts WHERE item_id IN ({placeholders}) ORDER BY attempt_number ASC',
            tuple(item_ids),
        ).fetchall()
        out = {}
        for r in rows:
            out.setdefault(r['item_id'], []).append({
                'attemptId': r['attempt_id'],
                'attemptNumber': r['attempt_number'],
                'snapshotSha256': r['snapshot_sha256'],
                'snapshotSource': r['snapshot_source'],
                'status': r['status'],
                'pid': r['pid'],
                'startedAt': r['started_at'],
                'finishedAt': r['finished_at'],
                'errorCode': r['error_code'],
                'errorMessage': r['error_message'],
                'promotedManifestPath': r['promoted_manifest_path'],
                'deliveryVersionId': r['delivery_version_id'],
            })
        return out

    def get_batch(self, batch_id):
        with self._db_lock:
            conn = self._connect()
            try:
                b = conn.execute('SELECT * FROM batches WHERE batch_id=?', (batch_id,)).fetchone()
                if b is None:
                    raise ValueError(f'lote desconhecido: {batch_id}')
                rows = conn.execute(
                    'SELECT * FROM queue_items WHERE batch_id=? ORDER BY position ASC',
                    (batch_id,),
                ).fetchall()
                attempts_map = self._load_attempts_map(conn, [r['item_id'] for r in rows])
                items = [self._row_to_item_dict(r, attempts_map) for r in rows]
                counts = self._derive_batch_counts(items)
                return {
                    'batchId': b['batch_id'],
                    'idempotencyKey': b['idempotency_key'],
                    'label': b['label'],
                    'createdAt': b['created_at'],
                    'updatedAt': b['updated_at'],
                    'counts': counts,
                    'batchStatus': counts['batchStatus'],
                    'items': items,
                }
            finally:
                conn.close()

    def get_item(self, item_id):
        with self._db_lock:
            conn = self._connect()
            try:
                r = conn.execute('SELECT * FROM queue_items WHERE item_id=?', (item_id,)).fetchone()
                if r is None:
                    raise ValueError(f'item desconhecido: {item_id}')
                attempts_map = self._load_attempts_map(conn, [item_id])
                return self._row_to_item_dict(r, attempts_map)
            finally:
                conn.close()

    def list_queue(self, status=None, work_id=None, batch_id=None):
        with self._db_lock:
            conn = self._connect()
            try:
                batch_rows = conn.execute('SELECT * FROM batches ORDER BY created_at DESC').fetchall()
                all_item_rows = conn.execute('SELECT * FROM queue_items ORDER BY created_at ASC, position ASC').fetchall()
                attempts_map = self._load_attempts_map(conn, [r['item_id'] for r in all_item_rows])
                all_items = [self._row_to_item_dict(r, attempts_map) for r in all_item_rows]
                by_batch = {}
                for it in all_items:
                    by_batch.setdefault(it['batchId'], []).append(it)

                batches = []
                for b in batch_rows:
                    b_items = by_batch.get(b['batch_id'], [])
                    counts = self._derive_batch_counts(b_items)
                    batches.append({
                        'batchId': b['batch_id'],
                        'idempotencyKey': b['idempotency_key'],
                        'label': b['label'],
                        'createdAt': b['created_at'],
                        'updatedAt': b['updated_at'],
                        'counts': counts,
                        'batchStatus': counts['batchStatus'],
                    })

                filtered = []
                for it in all_items:
                    if status and it['status'] != status:
                        continue
                    if work_id and it['workId'] != work_id:
                        continue
                    if batch_id and it['batchId'] != batch_id:
                        continue
                    filtered.append(it)

                global_counts = self._derive_batch_counts(all_items)
                return {
                    'schemaVersion': self.schema_version(),
                    'executorActive': self._has_lease,
                    'counts': global_counts,
                    'batches': batches,
                    'items': filtered,
                }
            finally:
                conn.close()

    def export_batch_summary(self, batch_id):
        batch = self.get_batch(batch_id)
        batch['exportedSummaryAt'] = now_iso()
        return batch

    # ---- Cancelamento e nova tentativa ----
    def cancel_item(self, item_id):
        now = now_iso()
        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                row = conn.execute('SELECT * FROM queue_items WHERE item_id=?', (item_id,)).fetchone()
                if row is None:
                    conn.execute('ROLLBACK')
                    raise ValueError(f'item desconhecido: {item_id}')
                if row['status'] != 'queued':
                    conn.execute('ROLLBACK')
                    raise ValueError(f'apenas itens na fila (queued) podem ser cancelados (estado atual: {row["status"]})')
                cur = conn.execute('''
                    UPDATE queue_items
                    SET status='cancelled', finished_at=?, updated_at=?, error_code='CANCELLED_BY_USER',
                        error_message='Cancelado pelo operador antes da execucao.'
                    WHERE item_id=? AND status='queued'
                ''', (now, now, item_id))
                if cur.rowcount != 1:
                    conn.execute('ROLLBACK')
                    raise ValueError('item nao estava mais pendente para cancelamento')
                conn.execute('UPDATE batches SET updated_at=? WHERE batch_id=?', (now, row['batch_id']))
                conn.execute('COMMIT')
            except Exception:
                _safe_rollback(conn)
                raise
            finally:
                conn.close()
        return self.get_item(item_id)

    def _validate_snapshot_inputs(self, snapshot):
        work_id = snapshot.get('workId')
        modality = snapshot.get('modality')
        profile_id = snapshot.get('profileId')
        project_rel = snapshot.get('project')
        if int(snapshot.get('schemaVersion') or 1) < SNAPSHOT_SCHEMA_VERSION or not snapshot.get('projectManifestSha256'):
            raise QueueConflictError(
                'SNAPSHOT_LEGACY',
                f'O snapshot da peca {work_id}/{modality}/{profile_id} foi enfileirado antes do congelamento do ProjectManifest. '
                'Enfileire a versao atual para produzir com insumos verificados.',
                can_use_current=True,
            )
        try:
            self.studio.open_work(work_id)
        except Exception as exc:
            raise QueueConflictError('SNAPSHOT_UNAVAILABLE', f'Trabalho {work_id} indisponivel: {exc}', can_use_current=False)

        try:
            project_abs = self.studio.confine(project_rel)
        except ValueError:
            raise QueueConflictError('PROJECT_DIVERGENCE', f'ProjectManifest fora da raiz: {project_rel}', can_use_current=True)
        if not os.path.isfile(render_local.fs_path(project_abs)):
            raise QueueConflictError(
                'PROJECT_DIVERGENCE',
                f'ProjectManifest ausente desde o enfileiramento ({project_rel}). Enfileire a versao atual ou restaure o arquivo.',
                can_use_current=True,
            )
        if render_local.sha256_file(project_abs) != snapshot['projectManifestSha256']:
            raise QueueConflictError(
                'PROJECT_DIVERGENCE',
                f'ProjectManifest modificado desde o enfileiramento ({project_rel}). Enfileire a versao atual para usar o projeto vigente.',
                can_use_current=True,
            )

        native_snapshot = snapshot.get('nativeProject')
        if native_snapshot is not None:
            try:
                current_native = self.studio.native_project_inventory(native_snapshot.get('path'))
            except ValueError as exc:
                raise QueueConflictError('NATIVE_PROJECT_DIVERGENCE', str(exc), can_use_current=True)
            if current_native['sha256'] != native_snapshot.get('sha256'):
                raise QueueConflictError(
                    'NATIVE_PROJECT_DIVERGENCE',
                    'Projeto HyperFrames nativo modificado desde o enfileiramento. Enfileire a versao atual.',
                    can_use_current=True,
                )

        cat = self._catalog_for_project(project_rel)
        if modality == 'carousel':
            if profile_id not in cat['carousel']:
                raise QueueConflictError('SNAPSHOT_UNAVAILABLE', f'Perfil de carrossel {profile_id} nao esta mais permitido no catalogo.', can_use_current=True)
        else:
            if profile_id not in cat['video']:
                raise QueueConflictError('SNAPSHOT_UNAVAILABLE', f'Perfil de video {profile_id} nao esta mais permitido no catalogo.', can_use_current=True)
            if modality == 'motion' and profile_id not in cat['motion']:
                raise QueueConflictError('SNAPSHOT_UNAVAILABLE', f'Perfil {profile_id} nao suporta Motion 9:16.', can_use_current=True)

        for mo in snapshot.get('mediaOrigins') or []:
            rel_path = mo.get('path')
            expected_sha = mo.get('sha256')
            if not rel_path:
                continue
            try:
                abs_path = self.studio.confine(rel_path)
            except ValueError:
                raise QueueConflictError('MEDIA_DIVERGENCE', f'Caminho de midia fora da raiz: {rel_path}', can_use_current=True)
            if not os.path.isfile(render_local.fs_path(abs_path)):
                raise QueueConflictError(
                    'MEDIA_DIVERGENCE',
                    f'Midia ausente desde o enfileiramento ({mo.get("mediaId") or rel_path}). Enfileire a versao atual ou restaure o arquivo.',
                    can_use_current=True,
                )
            if expected_sha:
                actual_sha = render_local.sha256_file(abs_path)
                if actual_sha != expected_sha:
                    raise QueueConflictError(
                        'MEDIA_DIVERGENCE',
                        f'Midia modificada desde o enfileiramento ({mo.get("mediaId") or rel_path}). Enfileire a versao atual para usar os novos bytes.',
                        can_use_current=True,
                    )

    def _stage_frozen_inputs(self, snapshot, staging_dir):
        """Isola os bytes verificados (projeto + midias) no staging da tentativa.

        O produtor consome exatamente estes bytes: se a origem mudar entre a
        conferencia inicial e o render, a tentativa usa a copia isolada ou falha
        antes de promover.
        """
        fs = render_local.fs_path
        frozen_dir = os.path.join(staging_dir, 'frozen')
        media_dir = os.path.join(frozen_dir, 'media')
        os.makedirs(media_dir, exist_ok=True)

        project_abs = self.studio.confine(snapshot['project'])
        project_stage = os.path.join(frozen_dir, 'project.json')
        shutil.copyfile(fs(project_abs), fs(project_stage))
        if render_local.sha256_file(project_stage) != snapshot['projectManifestSha256']:
            raise QueueConflictError(
                'PROJECT_DIVERGENCE',
                f'ProjectManifest mudou durante o isolamento dos bytes ({snapshot["project"]}). Enfileire a versao atual.',
                can_use_current=True,
            )

        path_map = {}
        for idx, mo in enumerate(snapshot.get('mediaOrigins') or []):
            rel_path = mo.get('path')
            expected_sha = mo.get('sha256')
            if not rel_path or not expected_sha:
                continue
            src_abs = self.studio.confine(rel_path)
            if not os.path.isfile(fs(src_abs)):
                raise QueueConflictError(
                    'MEDIA_DIVERGENCE',
                    f'Midia ausente antes do isolamento ({mo.get("mediaId") or rel_path}). Enfileire a versao atual ou restaure o arquivo.',
                    can_use_current=True,
                )
            name = f'{idx:02d}-{os.path.basename(rel_path)}'
            dst_abs = os.path.join(media_dir, name)
            shutil.copyfile(fs(src_abs), fs(dst_abs))
            if render_local.sha256_file(dst_abs) != expected_sha:
                raise QueueConflictError(
                    'MEDIA_DIVERGENCE',
                    f'Midia modificada durante o isolamento dos bytes ({mo.get("mediaId") or rel_path}). Enfileire a versao atual para usar os novos bytes.',
                    can_use_current=True,
                )
            path_map[rel_path] = self.studio.rel(dst_abs)

        req = json.loads(json.dumps(snapshot['request']))
        req['project'] = self.studio.rel(project_stage)
        for item in req.get('media') or []:
            if isinstance(item, dict) and item.get('path') in path_map:
                item['path'] = path_map[item['path']]
        return req

    def _stage_frozen_native_project(self, snapshot, staging_dir):
        native = snapshot.get('nativeProject')
        if not native:
            return None
        try:
            current = self.studio.native_project_inventory(native.get('path'))
        except ValueError as exc:
            raise QueueConflictError('NATIVE_PROJECT_DIVERGENCE', str(exc), can_use_current=True)
        if current['sha256'] != native.get('sha256'):
            raise QueueConflictError(
                'NATIVE_PROJECT_DIVERGENCE',
                'Projeto nativo divergiu antes do isolamento. Enfileire a versao atual.',
                can_use_current=True,
            )
        source = self.studio.confine(native['path'])
        target = os.path.join(staging_dir, 'frozen', 'native-project')
        os.makedirs(target, exist_ok=True)
        for item in native.get('files') or []:
            rel_path = item.get('path')
            if not rel_path or os.path.isabs(rel_path) or '..' in rel_path.replace('\\', '/').split('/'):
                raise QueueConflictError('NATIVE_PROJECT_DIVERGENCE', 'Inventario nativo contem caminho invalido.', can_use_current=True)
            src = os.path.realpath(os.path.join(source, rel_path))
            if not render_local.contained(source, src):
                raise QueueConflictError('NATIVE_PROJECT_DIVERGENCE', f'Arquivo nativo escapa do projeto: {rel_path}', can_use_current=True)
            dst = os.path.join(target, rel_path)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(render_local.fs_path(src), render_local.fs_path(dst))
            if render_local.sha256_file(dst) != item.get('sha256'):
                raise QueueConflictError('NATIVE_PROJECT_DIVERGENCE', f'Arquivo nativo divergiu durante a copia: {rel_path}', can_use_current=True)
        staged = self.studio.native_project_inventory(self.studio.rel(target))
        if staged['sha256'] != native['sha256']:
            raise QueueConflictError('NATIVE_PROJECT_DIVERGENCE', 'Hash do projeto nativo isolado divergiu.', can_use_current=True)
        return target

    def retry_item(self, item_id, use_current=False):
        now = now_iso()
        with self._db_lock:
            conn = self._connect()
            try:
                row = conn.execute('SELECT * FROM queue_items WHERE item_id=?', (item_id,)).fetchone()
                if row is None:
                    raise ValueError(f'item desconhecido: {item_id}')
                if row['status'] not in ('failed', 'interrupted'):
                    raise ValueError(f'apenas itens falhos ou interrompidos podem ser reexecutados (estado atual: {row["status"]})')
                snap = json.loads(row['snapshot_json'])
                snap_sha = row['snapshot_sha256']
            finally:
                conn.close()

        if use_current:
            snap, snap_sha = self._build_frozen_snapshot(row['work_id'], row['modality'], row['profile_id'])
        else:
            self._validate_snapshot_inputs(snap)

        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                cur = conn.execute('''
                    UPDATE queue_items
                    SET status='queued', snapshot_json=?, snapshot_sha256=?,
                        error_code=NULL, error_message=NULL, started_at=NULL, finished_at=NULL, updated_at=?
                    WHERE item_id=? AND status IN ('failed', 'interrupted')
                ''', (json.dumps(snap, ensure_ascii=False), snap_sha, now, item_id))
                if cur.rowcount != 1:
                    conn.execute('ROLLBACK')
                    raise ValueError('item mudou de estado antes da nova tentativa')
                conn.execute('UPDATE batches SET updated_at=? WHERE batch_id=?', (now, row['batch_id']))
                conn.execute('COMMIT')
            except Exception:
                conn.execute('ROLLBACK')
                raise
            finally:
                conn.close()

        self._wake_event.set()
        return self.get_item(item_id)

    # ---- Recuperacao apos reinicio / queda ----
    def _revoke_fence(self, fence_path):
        if not fence_path:
            return
        try:
            os.makedirs(os.path.dirname(fence_path), exist_ok=True)
            fd, tmp = tempfile.mkstemp(prefix='.fence-', suffix='.tmp', dir=os.path.dirname(fence_path))
            with os.fdopen(fd, 'w', encoding='utf-8') as handle:
                json.dump({'revoked': True, 'revokedAt': now_iso()}, handle)
            os.replace(tmp, fence_path)
        except OSError:
            pass

    def _verify_attempt_promotion(self, item_row, attempt_row):
        """Comprova se o destino possui promocao valida pertencente exatamente a attempt_id."""
        attempt_id = attempt_row['attempt_id']
        output_rel = item_row['output_dir']
        modality = item_row['modality']
        profile_id = item_row['profile_id']
        fs = render_local.fs_path
        try:
            out_abs = self.studio.confine_workspace(output_rel)
        except ValueError:
            return None

        if modality == 'carousel':
            manifest_abs = os.path.join(out_abs, 'carousel-manifest.json')
            if not os.path.isfile(fs(manifest_abs)):
                return None
            try:
                with open(fs(manifest_abs), 'r', encoding='utf-8') as handle:
                    manifest = json.load(handle)
            except (OSError, ValueError):
                return None
            if manifest.get('attemptId') != attempt_id or manifest.get('profileId') != profile_id:
                return None
            for card in manifest.get('cards') or []:
                cpath = card.get('path')
                csha = card.get('sha256')
                if not cpath or not csha:
                    return None
                cabs = self.studio.confine_workspace(cpath)
                if not os.path.isfile(fs(cabs)) or render_local.sha256_file(cabs) != csha:
                    return None
            zinfo = manifest.get('zip') or {}
            if zinfo.get('path'):
                zabs = self.studio.confine_workspace(zinfo['path'])
                if not os.path.isfile(fs(zabs)) or render_local.sha256_file(zabs) != zinfo.get('sha256'):
                    return None
            # Reconcilia index.json caso a queda tenha ocorrido antes ou durante sua gravacao
            index_abs = os.path.join(out_abs, 'index.json')
            needs_index = True
            if os.path.isfile(fs(index_abs)):
                try:
                    with open(fs(index_abs), 'r', encoding='utf-8') as handle:
                        idx = json.load(handle)
                    if (idx.get('lastValidDelivery') or {}).get('attemptId') == attempt_id:
                        needs_index = False
                except (OSError, ValueError):
                    needs_index = True
            if needs_index:
                manifest_rel = self.studio.rel(manifest_abs)
                index_payload = {
                    'schemaVersion': 1,
                    'requestId': manifest.get('requestId'),
                    'lastAttempt': {'status': 'completed', 'manifest': manifest_rel, 'attemptId': attempt_id},
                    'lastValidDelivery': {'status': 'completed', 'manifest': manifest_rel, 'cardCount': len(manifest.get('cards') or []), 'attemptId': attempt_id},
                }
                fd, tmp = tempfile.mkstemp(prefix='.index-', suffix='.tmp', dir=out_abs)
                with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as handle:
                    json.dump(index_payload, handle, ensure_ascii=False, indent=2)
                    handle.write('\n')
                os.replace(tmp, index_abs)
            return {
                'manifestAbs': manifest_abs,
                'manifestRel': self.studio.rel(manifest_abs),
                'manifestSha256': render_local.sha256_file(manifest_abs),
                'result': {'status': 'completed', 'profileId': profile_id},
            }

        # Video ou Motion
        manifest_abs = os.path.join(out_abs, profile_id, 'delivery-manifest.json')
        if not os.path.isfile(fs(manifest_abs)):
            return None
        try:
            with open(fs(manifest_abs), 'r', encoding='utf-8') as handle:
                manifest = json.load(handle)
        except (OSError, ValueError):
            return None
        if manifest.get('attemptId') != attempt_id:
            return None
        snap = json.loads(item_row['snapshot_json'])
        # M.3: a promocao so vale se o manifesto declara o motor congelado no snapshot da fila.
        if renderer_promotion_conflict(snap, manifest):
            return None
        artifacts = manifest.get('artifacts') or {}
        # VIDEO CLEAN (MKT-VIDEO-002): entregas clean nao produzem SRT;
        # o roteiro de narracao TXT permanece obrigatorio.
        required_keys = ('video', 'narration') if manifest.get('captionsMode') == 'clean' else ('video', 'srt', 'narration')
        for key in required_keys:
            art = artifacts.get(key)
            if not isinstance(art, dict) or not art.get('path') or not art.get('sha256'):
                return None
            art_abs = self.studio.confine_workspace(art['path'])
            if not os.path.isfile(fs(art_abs)) or render_local.sha256_file(art_abs) != art['sha256']:
                return None
        # Reconcilia index.json a partir dos manifestos caso necessario
        index_abs = os.path.join(out_abs, 'index.json')
        needs_index = True
        if os.path.isfile(fs(index_abs)):
            try:
                with open(fs(index_abs), 'r', encoding='utf-8') as handle:
                    idx = json.load(handle)
                entry = next((p for p in (idx.get('profiles') or []) if p.get('profileId') == profile_id), None)
                if entry and (entry.get('lastValidDelivery') or {}).get('attemptId') == attempt_id:
                    needs_index = False
            except (OSError, ValueError):
                needs_index = True
        if needs_index:
            req_id = (snap.get('request') or {}).get('id') or item_row['work_id']
            produce_video.reconcile_index_from_manifests(out_abs, req_id)
        return {
            'manifestAbs': manifest_abs,
            'manifestRel': self.studio.rel(manifest_abs),
            'manifestSha256': render_local.sha256_file(manifest_abs),
            'result': {'status': 'completed', 'profiles': [{'profileId': profile_id, 'status': 'completed'}]},
        }

    def _promotion_refusal_reason(self, item_row, attempt_row):
        """Distingue recusa por motor divergente (M.2) da recusa generica por promocao ilegivel."""
        if not attempt_row or item_row['modality'] == 'carousel':
            return None
        fs = render_local.fs_path
        try:
            manifest_abs = os.path.join(
                self.studio.confine_workspace(item_row['output_dir']),
                item_row['profile_id'], 'delivery-manifest.json',
            )
            if not os.path.isfile(fs(manifest_abs)):
                return None
            with open(fs(manifest_abs), 'r', encoding='utf-8') as handle:
                manifest = json.load(handle)
        except (OSError, ValueError):
            return None
        if manifest.get('attemptId') != attempt_row['attempt_id']:
            return None
        snap = json.loads(item_row['snapshot_json'])
        conflict = renderer_promotion_conflict(snap, manifest)
        if not conflict:
            return None
        return 'RENDERER_MISMATCH', (
            f'{conflict} A entrega nao e promovida para nao apresentar saida de outro motor '
            'como se fosse a composicao escolhida.'
        )

    def _record_review_for_item(self, item_row, attempt_id, result_payload):
        snap = json.loads(item_row['snapshot_json'])
        lineage_job = {
            'jobId': attempt_id,
            'workId': item_row['work_id'],
            'status': 'completed',
            'outputDir': item_row['output_dir'],
            'profile': item_row['profile_id'],
            'kind': 'carousel' if item_row['modality'] == 'carousel' else 'video',
            'result': result_payload,
            'exportLineage': {
                'modality': item_row['modality'],
                'request': snap.get('request'),
                'motionPlan': snap.get('motionPlan'),
                'mediaOrigins': snap.get('mediaOrigins') or [],
                'nativeProject': snap.get('nativeProject'),
                'renderer': snap.get('renderer'),
            },
        }
        res = studio_review.record_export_lineage(self.studio, lineage_job) or {}
        piece_key = f"{item_row['modality']}:{item_row['profile_id']}"
        return (res.get('versionIds') or {}).get(piece_key)

    def recover_on_startup(self):
        """Reconcilia itens em running encontrados apos reinicio ou queda do servidor."""
        with self._db_lock:
            conn = self._connect()
            try:
                running_rows = conn.execute(
                    "SELECT * FROM queue_items WHERE status='running' ORDER BY created_at ASC, position ASC"
                ).fetchall()
            finally:
                conn.close()

        for item_row in running_rows:
            self._reconcile_running_item(item_row)

    def _reconcile_running_item(self, item_row):
        """Reconcilia UM item em 'running' pelo criterio de promocao comprovada.

        Usado pelo restart (recover_on_startup) e pelo executor quando a execucao
        aborta no meio (I-005): a conclusao de um item depende so da evidencia da
        propria tentativa, nunca do estado de outros itens.
        """
        attempt_id = item_row['last_attempt_id']
        attempt_row = None
        if attempt_id:
            with self._db_lock:
                conn = self._connect()
                try:
                    attempt_row = conn.execute(
                        'SELECT * FROM queue_attempts WHERE attempt_id=?', (attempt_id,)
                    ).fetchone()
                finally:
                    conn.close()

        if attempt_row is not None and attempt_row['fence_path']:
            self._revoke_fence(attempt_row['fence_path'])
        if attempt_row is not None and attempt_row['pid'] and _pid_is_alive(int(attempt_row['pid'])):
            # Aguarda brevemente o processo orfao encerrar apos revogacao da cerca
            deadline = time.monotonic() + 2.0
            while time.monotonic() < deadline and _pid_is_alive(int(attempt_row['pid'])):
                time.sleep(0.1)

        proven = self._verify_attempt_promotion(item_row, attempt_row) if attempt_row else None
        now = now_iso()
        if proven is not None:
            delivery_version_id = self._record_review_for_item(item_row, attempt_id, proven['result'])
            self.studio._write_export_status(item_row['output_dir'], {
                'jobId': attempt_id,
                'kind': 'carousel' if item_row['modality'] == 'carousel' else 'video',
                'profile': item_row['profile_id'],
                'outputDir': item_row['output_dir'],
                'workId': item_row['work_id'],
                'status': 'completed',
                'returncode': 0,
                'result': proven['result'],
                'finishedAt': now,
            })
            with self._db_lock:
                conn = self._connect()
                try:
                    conn.execute('BEGIN IMMEDIATE')
                    conn.execute('''
                        UPDATE queue_attempts
                        SET status='completed', finished_at=?, promoted_manifest_path=?,
                            promoted_manifest_sha256=?, delivery_version_id=?
                        WHERE attempt_id=?
                    ''', (now, proven['manifestRel'], proven['manifestSha256'], delivery_version_id, attempt_id))
                    conn.execute('''
                        UPDATE queue_items
                        SET status='completed', finished_at=?, updated_at=?,
                            error_code=NULL, error_message=NULL,
                            delivery_version_id=?, delivery_manifest_path=?, delivery_manifest_sha256=?
                        WHERE item_id=?
                    ''', (now, now, delivery_version_id, proven['manifestRel'], proven['manifestSha256'], item_row['item_id']))
                    conn.execute('UPDATE batches SET updated_at=? WHERE batch_id=?', (now, item_row['batch_id']))
                    conn.execute('COMMIT')
                except Exception:
                    conn.execute('ROLLBACK')
                    raise
                finally:
                    conn.close()
        else:
            err_msg = 'Execucao interrompida antes da promocao comprovada; entrega anterior preservada.'
            self.studio._write_export_status(item_row['output_dir'], {
                'jobId': attempt_id,
                'kind': 'carousel' if item_row['modality'] == 'carousel' else 'video',
                'profile': item_row['profile_id'],
                'outputDir': item_row['output_dir'],
                'workId': item_row['work_id'],
                'status': 'interrupted',
                'error': err_msg,
                'interruptedAt': now,
            })
            with self._db_lock:
                conn = self._connect()
                try:
                    conn.execute('BEGIN IMMEDIATE')
                    if attempt_id:
                        conn.execute('''
                            UPDATE queue_attempts
                            SET status='interrupted', finished_at=?, error_code='INTERRUPTED_INCONCLUSIVE',
                                error_message=?
                            WHERE attempt_id=?
                        ''', (now, err_msg, attempt_id))
                    conn.execute('''
                        UPDATE queue_items
                        SET status='interrupted', finished_at=?, updated_at=?,
                            error_code='INTERRUPTED_INCONCLUSIVE', error_message=?
                        WHERE item_id=?
                    ''', (now, now, err_msg, item_row['item_id']))
                    conn.execute('UPDATE batches SET updated_at=? WHERE batch_id=?', (now, item_row['batch_id']))
                    conn.execute('COMMIT')
                except Exception:
                    conn.execute('ROLLBACK')
                    raise
                finally:
                    conn.close()

    # ---- Execucao em serie ----
    def _claim_next_item(self):
        now = now_iso()
        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                candidates = conn.execute(
                    "SELECT * FROM queue_items WHERE status='queued' ORDER BY created_at ASC, position ASC"
                ).fetchall()
                for row in candidates:
                    if self.studio.is_single_export_active(row['output_dir']):
                        continue
                    attempt_num = conn.execute(
                        'SELECT COALESCE(MAX(attempt_number), 0) + 1 FROM queue_attempts WHERE item_id=?',
                        (row['item_id'],),
                    ).fetchone()[0]
                    attempt_id = f'att-{uuid.uuid4().hex[:12]}'
                    staging_dir = os.path.join(self.studio.root, '.workspace', 'tmp', f'queue-{attempt_id}')
                    fence_path = os.path.join(self.fences_dir, f'{attempt_id}.fence')
                    cur = conn.execute('''
                        UPDATE queue_items
                        SET status='running', started_at=?, finished_at=NULL, updated_at=?,
                            error_code=NULL, error_message=NULL, last_attempt_id=?
                        WHERE item_id=? AND status='queued'
                    ''', (now, now, attempt_id, row['item_id']))
                    if cur.rowcount != 1:
                        continue
                    conn.execute('''
                        INSERT INTO queue_attempts (
                            attempt_id, item_id, attempt_number, snapshot_sha256, snapshot_source,
                            status, fence_path, staging_dir, started_at
                        ) VALUES (?, ?, ?, ?, 'frozen', 'running', ?, ?, ?)
                    ''', (attempt_id, row['item_id'], attempt_num, row['snapshot_sha256'], fence_path, staging_dir, now))
                    conn.execute('UPDATE batches SET updated_at=? WHERE batch_id=?', (now, row['batch_id']))
                    conn.execute('COMMIT')
                    claimed = conn.execute('SELECT * FROM queue_items WHERE item_id=?', (row['item_id'],)).fetchone()
                    attempt = conn.execute('SELECT * FROM queue_attempts WHERE attempt_id=?', (attempt_id,)).fetchone()
                    return claimed, attempt
                conn.execute('COMMIT')
                return None, None
            except Exception:
                conn.execute('ROLLBACK')
                raise
            finally:
                conn.close()

    def _finish_failed_item(self, item_row, attempt_row, status, error_code, error_message):
        now = now_iso()
        self.studio._write_export_status(item_row['output_dir'], {
            'jobId': attempt_row['attempt_id'],
            'kind': 'carousel' if item_row['modality'] == 'carousel' else 'video',
            'profile': item_row['profile_id'],
            'outputDir': item_row['output_dir'],
            'workId': item_row['work_id'],
            'status': status,
            'error': error_message,
            'finishedAt': now,
        })
        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                conn.execute('''
                    UPDATE queue_attempts
                    SET status=?, finished_at=?, error_code=?, error_message=?
                    WHERE attempt_id=?
                ''', (status, now, error_code, error_message, attempt_row['attempt_id']))
                conn.execute('''
                    UPDATE queue_items
                    SET status=?, finished_at=?, updated_at=?, error_code=?, error_message=?
                    WHERE item_id=?
                ''', (status, now, now, error_code, error_message, item_row['item_id']))
                conn.execute('UPDATE batches SET updated_at=? WHERE batch_id=?', (now, item_row['batch_id']))
                conn.execute('COMMIT')
            except Exception:
                conn.execute('ROLLBACK')
                raise
            finally:
                conn.close()

    def _execute_item(self, item_row, attempt_row):
        attempt_id = attempt_row['attempt_id']
        staging_dir = attempt_row['staging_dir']
        fence_path = attempt_row['fence_path']
        snap = json.loads(item_row['snapshot_json'])

        self._set_active_destination(item_row['output_dir'], item_row['item_id'], attempt_id)
        try:
            # 1. Revalidacao dos insumos congelados antes de rodar FFmpeg
            try:
                self._validate_snapshot_inputs(snap)
            except QueueConflictError as exc:
                self._finish_failed_item(item_row, attempt_row, 'failed', exc.code, exc.message)
                return

            os.makedirs(staging_dir, exist_ok=True)
            with open(fence_path, 'w', encoding='utf-8') as handle:
                json.dump({'attemptId': attempt_id, 'itemId': item_row['item_id'], 'revoked': False}, handle)

            try:
                staged_request = self._stage_frozen_inputs(snap, staging_dir)
                native_project_stage = self._stage_frozen_native_project(snap, staging_dir)
            except QueueConflictError as exc:
                self._finish_failed_item(item_row, attempt_row, 'failed', exc.code, exc.message)
                return

            req_path = os.path.join(staging_dir, 'request.json')
            with open(req_path, 'w', encoding='utf-8', newline='\n') as handle:
                json.dump(staged_request, handle, ensure_ascii=False, indent=2)

            output_abs = self.studio.confine_workspace(item_row['output_dir'])
            # M.1: a fila so invoca a ferramenta do motor congelado no snapshot. Divergencia nao e
            # tratada como fallback silencioso: nenhuma composicao de outro motor e produzida.
            snap_renderer = snap.get('renderer') if isinstance(snap.get('renderer'), dict) else {}
            expected_renderer = MODALITY_RENDERERS.get(item_row['modality'])
            frozen_adapter = str(snap_renderer.get('adapter') or '').strip().lower()
            if expected_renderer is not None and frozen_adapter and frozen_adapter != expected_renderer:
                self._finish_failed_item(
                    item_row, attempt_row, 'failed', 'RENDERER_MISMATCH',
                    f"snapshot congela o motor '{frozen_adapter}' para a modalidade {item_row['modality']} "
                    f"(motor esperado: '{expected_renderer}'). Nenhuma ferramenta alternativa foi invocada.",
                )
                return
            tool_name = export_tool_for_modality(item_row['modality'])
            cmd = [
                sys.executable,
                os.path.join(self.studio.tools, tool_name),
                '--input', req_path,
                '--root', self.studio.root,
                '--output-dir', output_abs,
                '--profile', item_row['profile_id'],
                '--attempt-id', attempt_id,
                '--fence-file', fence_path,
                '--json',
            ]
            if item_row['modality'] != 'carousel':
                cmd.extend(['--staging', os.path.join(staging_dir, 'render')])
                if snap.get('captionsMode') == 'clean':
                    # VIDEO CLEAN: sem legenda queimada e sem SRT (narracao TXT preservada)
                    cmd.append('--clean')
                if item_row['modality'] == 'hyperframes' and snap.get('tenantId'):
                    cmd.extend(['--tenant', str(snap['tenantId'])])
                if item_row['modality'] == 'hyperframes' and native_project_stage:
                    cmd.extend(['--native-project', native_project_stage])
                    preset_inst_abs = os.path.join(self.studio.works_dir, item_row['work_id'], 'preset-instance.json')
                    if os.path.isfile(render_local.fs_path(preset_inst_abs)):
                        try:
                            with open(render_local.fs_path(preset_inst_abs), 'r', encoding='utf-8') as inst_h:
                                inst_doc = json.load(inst_h)
                            inst_values = inst_doc.get('values') if isinstance(inst_doc, dict) else None
                            if isinstance(inst_values, dict) and inst_values:
                                vars_path = os.path.join(staging_dir, 'preset-variables.json')
                                with open(vars_path, 'w', encoding='utf-8', newline='\n') as vars_h:
                                    json.dump(inst_values, vars_h, ensure_ascii=False, indent=2)
                                cmd.extend(['--variables-file', vars_path])
                            inst_media = inst_doc.get('media') if isinstance(inst_doc, dict) else None
                            if isinstance(inst_media, list) and inst_media:
                                bindings = [
                                    {
                                        'slotId': m.get('slotId'),
                                        'path': m.get('path'),
                                        'required': True,
                                    }
                                    for m in inst_media
                                    if isinstance(m, dict) and m.get('slotId') and m.get('path')
                                ]
                                if bindings:
                                    bindings_path = os.path.join(staging_dir, 'preset-media-bindings.json')
                                    with open(bindings_path, 'w', encoding='utf-8', newline='\n') as bind_h:
                                        json.dump(bindings, bind_h, ensure_ascii=False, indent=2)
                                    cmd.extend(['--media-bindings', bindings_path])
                        except (OSError, ValueError):
                            pass
                if item_row['modality'] == 'motion' and snap.get('motionPlan'):
                    plan_path = os.path.join(staging_dir, 'motion.plan.json')
                    with open(plan_path, 'w', encoding='utf-8', newline='\n') as handle:
                        json.dump(snap['motionPlan'], handle, ensure_ascii=False, indent=2)
                    cmd.extend(['--motion-plan', plan_path])

            out_log = os.path.join(staging_dir, 'stdout.json')
            err_log = os.path.join(staging_dir, 'stderr.log')
            with open(out_log, 'w', encoding='utf-8') as out_h, open(err_log, 'w', encoding='utf-8') as err_h:
                proc = subprocess.Popen(
                    cmd, stdout=out_h, stderr=err_h, stdin=subprocess.DEVNULL,
                    text=True, encoding='utf-8', errors='replace',
                )
                with self._db_lock:
                    conn = self._connect()
                    try:
                        conn.execute('BEGIN IMMEDIATE')
                        conn.execute('UPDATE queue_attempts SET pid=? WHERE attempt_id=?', (proc.pid, attempt_id))
                        conn.execute('COMMIT')
                    finally:
                        conn.close()
                if self._test_on_attempt_started is not None:
                    self._test_on_attempt_started(item_row, attempt_row, proc)
                try:
                    code = proc.wait(timeout=EXPORT_TIMEOUT_SECONDS)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()
                    self._finish_failed_item(
                        item_row, attempt_row, 'failed', 'EXPORT_TIMEOUT',
                        f'Tempo limite ({EXPORT_TIMEOUT_SECONDS}s) excedido ao exportar {item_row["profile_id"]}.',
                    )
                    return

            try:
                with open(out_log, 'r', encoding='utf-8') as handle:
                    result = json.load(handle)
            except (OSError, ValueError):
                result = {}
            try:
                with open(err_log, 'r', encoding='utf-8') as handle:
                    err_text = handle.read().strip()
            except OSError:
                err_text = ''

            if code != 0:
                err_summary = (
                    result.get('error')
                    or next(
                        (p.get('failureCode') or p.get('error')
                         for p in (result.get('profiles') or [])
                         if isinstance(p, dict) and p.get('status') != 'completed'),
                        None,
                    )
                    or err_text
                    or f'exportacao falhou (codigo {code})'
                )
                err_code = 'QUEUE_FENCE_REVOKED' if 'QUEUE_FENCE_REVOKED' in err_summary else 'EXPORT_FAILED'
                st = 'interrupted' if err_code == 'QUEUE_FENCE_REVOKED' else 'failed'
                self._finish_failed_item(item_row, attempt_row, st, err_code, err_summary)
                return

            if self._test_before_record_completion is not None:
                self._test_before_record_completion(item_row, attempt_row)

            proven = self._verify_attempt_promotion(item_row, attempt_row)
            if proven is None:
                refusal = self._promotion_refusal_reason(item_row, attempt_row)
                self._finish_failed_item(
                    item_row, attempt_row, 'failed',
                    refusal[0] if refusal else 'MANIFEST_VERIFICATION_FAILED',
                    refusal[1] if refusal else
                    'Promocao concluida sem manifesto ou artefatos verificaveis para esta tentativa.',
                )
                return

            delivery_version_id = self._record_review_for_item(item_row, attempt_id, result or proven['result'])
            now = now_iso()
            self.studio._write_export_status(item_row['output_dir'], {
                'jobId': attempt_id,
                'kind': 'carousel' if item_row['modality'] == 'carousel' else 'video',
                'profile': item_row['profile_id'],
                'outputDir': item_row['output_dir'],
                'workId': item_row['work_id'],
                'status': 'completed',
                'returncode': 0,
                'result': result or proven['result'],
                'finishedAt': now,
            })
            with self._db_lock:
                conn = self._connect()
                try:
                    conn.execute('BEGIN IMMEDIATE')
                    conn.execute('''
                        UPDATE queue_attempts
                        SET status='completed', finished_at=?, promoted_manifest_path=?,
                            promoted_manifest_sha256=?, delivery_version_id=?
                        WHERE attempt_id=?
                    ''', (now, proven['manifestRel'], proven['manifestSha256'], delivery_version_id, attempt_id))
                    conn.execute('''
                        UPDATE queue_items
                        SET status='completed', finished_at=?, updated_at=?,
                            error_code=NULL, error_message=NULL,
                            delivery_version_id=?, delivery_manifest_path=?, delivery_manifest_sha256=?
                        WHERE item_id=?
                    ''', (now, now, delivery_version_id, proven['manifestRel'], proven['manifestSha256'], item_row['item_id']))
                    conn.execute('UPDATE batches SET updated_at=? WHERE batch_id=?', (now, item_row['batch_id']))
                    conn.execute('COMMIT')
                except Exception:
                    conn.execute('ROLLBACK')
                    raise
                finally:
                    conn.close()
        finally:
            self._set_active_destination(None)
            shutil.rmtree(staging_dir, ignore_errors=True)
            if fence_path and os.path.exists(fence_path):
                try:
                    os.remove(fence_path)
                except OSError:
                    pass

    def run_once(self):
        """Executa no maximo um item pendente se este executor detiver o lease."""
        if not self._has_lease and not self.acquire_executor_lease():
            return False
        self.refresh_executor_lease()
        item_row, attempt_row = self._claim_next_item()
        if item_row is None:
            return False
        try:
            self._execute_item(item_row, attempt_row)
        except Exception:
            # I-005: uma excecao nao prevista (inclusive na finalizacao) nao pode
            # deixar o item preso em 'running' ate um reinicio do servidor.
            traceback.print_exc()
            self._settle_crashed_item(item_row, attempt_row)
        return True

    def _item_is_running(self, item_id):
        try:
            return self.get_item(item_id).get('status') == 'running'
        except Exception:
            traceback.print_exc()
            return False

    def _force_interrupted_status(self, item_row, attempt_row, error_code, error_message):
        """Ultimo recurso: grava o estado terminal so no banco, sem artefatos de status.

        Serve quando a finalizacao e a conciliacao falham por I/O. O invariante de
        vivacidade nao pode depender de escrever export-status: o item nao segue em
        'running'. A ausencia do artefato fica registrada no traceback do passo anterior.
        """
        now = now_iso()
        with self._db_lock:
            conn = self._connect()
            try:
                conn.execute('BEGIN IMMEDIATE')
                if attempt_row is not None:
                    conn.execute('''
                        UPDATE queue_attempts
                        SET status='interrupted', finished_at=?, error_code=?, error_message=?
                        WHERE attempt_id=? AND status='running'
                    ''', (now, error_code, error_message, attempt_row['attempt_id']))
                conn.execute('''
                    UPDATE queue_items
                    SET status='interrupted', finished_at=?, updated_at=?, error_code=?, error_message=?
                    WHERE item_id=? AND status='running'
                ''', (now, now, error_code, error_message, item_row['item_id']))
                conn.execute('UPDATE batches SET updated_at=? WHERE batch_id=?', (now, item_row['batch_id']))
                conn.execute('COMMIT')
            except Exception:
                conn.execute('ROLLBACK')
                raise
            finally:
                conn.close()

    def _settle_crashed_item(self, item_row, attempt_row):
        """Liquida um item cuja execucao abortou sem registrar resultado terminal.

        Ordem de resolucao, do resultado mais fundamentado para o menos: (1)
        conciliacao pelo criterio ja usado no restart (promocao comprovada ->
        completed; sem prova -> interrupted); (2) falha estruturada com erro de
        execucao; (3) estado terminal gravado so no banco. Cada etapa roda apenas
        enquanto o item segue em 'running', entao item concluido ou cancelado por
        outro caminho nao e rebaixado. Nenhuma etapa promove entrega sem evidencia.
        """
        message = ('A execucao abortou antes de registrar o resultado; nenhuma entrega foi '
                   'promovida para esta tentativa. Re-encaminhe o item para nova tentativa.')
        if not self._item_is_running(item_row['item_id']):
            return
        try:
            self._reconcile_running_item(item_row)
        except Exception:
            traceback.print_exc()
        if not self._item_is_running(item_row['item_id']):
            return
        try:
            self._finish_failed_item(item_row, attempt_row, 'interrupted', 'EXECUTION_ABORTED', message)
        except Exception:
            traceback.print_exc()
        if not self._item_is_running(item_row['item_id']):
            return
        try:
            self._force_interrupted_status(item_row, attempt_row, 'EXECUTION_ABORTED', message)
        except Exception:
            traceback.print_exc()

    def _worker_loop(self):
        consecutive_failures = 0
        while not self._stop_event.is_set():
            try:
                did_work = self.run_once()
                if did_work:
                    consecutive_failures = 0
                    continue
            except Exception:
                # I-005: `except Exception: pass` ocultava os abortos do executor e
                # impedia qualquer diagnostico. Limita-se o volume para nao inundar o log.
                consecutive_failures += 1
                if consecutive_failures == 1 or consecutive_failures % 100 == 0:
                    print(f'[queue] executor falhou ({consecutive_failures} vezes seguidas):',
                          file=sys.stderr)
                    traceback.print_exc()
            self._wake_event.wait(timeout=0.5)
            self._wake_event.clear()

    # ---- Diagnostico de pre-voo por destino ----
    def _preflight_environment(self, readiness, modality):
        items_by_id = {
            it['id']: it for it in (readiness.get('items') or [])
            if isinstance(it, dict) and it.get('id')
        }
        required_ids = ['python', 'node', 'platformBuild']
        if modality in ('video', 'motion'):
            required_ids.extend(['ffmpeg', 'ffprobe'])
        elif modality == 'carousel':
            required_ids.append('ffmpeg')
        elif modality == 'hyperframes':
            required_ids.extend(['ffmpeg', 'ffprobe'])

        checks = []
        blockers = []
        for req_id in required_ids:
            info = items_by_id.get(req_id) or {'id': req_id, 'label': req_id, 'ok': False, 'detail': f'{req_id} ausente.', 'instruction': None}
            if info.get('ok'):
                checks.append({
                    'id': f'env:{req_id}',
                    'label': info.get('label') or req_id,
                    'status': 'passed',
                    'code': 'ENV_OK',
                    'message': f"{info.get('label') or req_id} disponivel.",
                })
            else:
                code = f'ENV_MISSING_{req_id.upper()}'
                msg = info.get('detail') or f'{req_id} ausente.'
                action = info.get('instruction') or f'Instale ou configure {req_id}.'
                checks.append({
                    'id': f'env:{req_id}',
                    'label': info.get('label') or req_id,
                    'status': 'failed',
                    'code': code,
                    'message': msg,
                    'subject': req_id,
                    'action': action,
                })
                blockers.append({
                    'code': code,
                    'message': msg,
                    'subject': req_id,
                    'action': action,
                })
        has_bridge = bool((items_by_id.get('node') or {}).get('ok') and (items_by_id.get('platformBuild') or {}).get('ok'))
        has_ffprobe = bool((items_by_id.get('ffprobe') or {}).get('ok'))
        if modality == 'hyperframes':
            # I-015: o adaptador roda por um shell POSIX; sem bash o job falhava
            # com FileNotFoundError opaco depois de o pre-voo dizer "pronto".
            bash_ok, bash_detail = render_hyperframes.bash_check()
            if bash_ok:
                checks.append({
                    'id': 'env:bash',
                    'label': 'Git Bash (adaptador HyperFrames)',
                    'status': 'passed',
                    'code': 'ENV_OK',
                    'message': bash_detail,
                })
            else:
                checks.append({
                    'id': 'env:bash',
                    'label': 'Git Bash (adaptador HyperFrames)',
                    'status': 'failed',
                    'code': 'ENV_MISSING_BASH',
                    'message': bash_detail,
                    'subject': 'bash',
                    'action': 'Instale Git for Windows (bash em <Git>/bin/bash.exe) ou defina a variavel BASH.',
                })
                blockers.append({
                    'code': 'ENV_MISSING_BASH',
                    'message': bash_detail,
                    'subject': 'bash',
                    'action': 'Instale Git for Windows (bash em <Git>/bin/bash.exe) ou defina a variavel BASH.',
                })
            hf_ok, hf_reason = hyperframes_runtime_ready(self.studio.root)
            if hf_ok:
                checks.append({
                    'id': 'env:hyperframes',
                    'label': 'Runtime HyperFrames',
                    'status': 'passed',
                    'code': 'ENV_OK',
                    'message': 'Runtime HyperFrames e adaptador presentes.',
                })
            else:
                checks.append({
                    'id': 'env:hyperframes',
                    'label': 'Runtime HyperFrames',
                    'status': 'failed',
                    'code': 'ENV_MISSING_HYPERFRAMES',
                    'message': hf_reason,
                    'subject': 'hyperframes',
                    'action': 'Rode npm install em renderers/hyperframes e confira o adaptador.',
                })
                blockers.append({
                    'code': 'ENV_MISSING_HYPERFRAMES',
                    'message': hf_reason,
                    'subject': 'hyperframes',
                    'action': 'Rode npm install em renderers/hyperframes e confira o adaptador.',
                })
        return checks, blockers, has_bridge, has_ffprobe

    def _preflight_check_file(self, rel_path, expected_sha256, media_type, has_ffprobe, file_cache):
        cache_key = (rel_path, media_type, has_ffprobe)
        cached = file_cache.get(cache_key)
        if cached is None:
            entry = {
                'confined': True,
                'exists': False,
                'actualSha256': None,
                'probe': None,
                'probeError': None,
            }
            try:
                abs_path = self.studio.confine(rel_path)
            except ValueError:
                entry['confined'] = False
            else:
                fs_p = render_local.fs_path(abs_path)
                if os.path.isfile(fs_p):
                    entry['exists'] = True
                    try:
                        entry['actualSha256'] = render_local.sha256_file(abs_path)
                    except OSError as exc:
                        entry['probeError'] = str(exc)
                    if media_type == 'video' and has_ffprobe and entry['probeError'] is None:
                        try:
                            import render_pipeline
                            entry['probe'] = render_pipeline._probe_and_extract_media_metadata(
                                self.studio.root, rel_path, 'video', abs_path
                            )
                        except Exception as exc:
                            entry['probeError'] = str(exc)
            file_cache[cache_key] = entry
            cached = entry

        if not cached['confined']:
            return {
                'status': 'failed',
                'code': 'MEDIA_PATH_OUTSIDE_ROOT',
                'message': f"Caminho de midia fora da raiz do projeto: '{rel_path}'.",
                'action': 'Mova ou reimporte a midia para dentro da pasta do trabalho.',
                'probe': None,
            }
        if not cached['exists']:
            return {
                'status': 'failed',
                'code': 'MEDIA_FILE_MISSING',
                'message': f"Arquivo de midia ausente: '{rel_path}'.",
                'action': f"Restaure o arquivo '{rel_path}' ou associe outra midia no Studio.",
                'probe': None,
            }
        if expected_sha256 and cached['actualSha256'] and cached['actualSha256'] != expected_sha256:
            return {
                'status': 'failed',
                'code': 'MEDIA_HASH_MISMATCH',
                'message': f"Arquivo '{rel_path}' diverge do hash SHA-256 esperado.",
                'action': f"Restaure a versao original de '{rel_path}' ou atualize a midia no trabalho.",
                'probe': cached['probe'],
            }
        if cached['probeError'] is not None:
            return {
                'status': 'failed',
                'code': 'MEDIA_INSPECTION_FAILED',
                'message': f"Falha ao inspecionar midia '{rel_path}': {cached['probeError']}",
                'action': f"Verifique se '{rel_path}' e um arquivo valido e legivel.",
                'probe': None,
            }
        return {
            'status': 'passed',
            'code': 'MEDIA_OK',
            'message': f"Midia '{rel_path}' acessivel.",
            'action': None,
            'probe': cached['probe'],
        }

    def _expected_media_sha256(self, media_item, media_library):
        if isinstance(media_item, dict):
            for key in ('expectedSha256', 'sha256'):
                val = media_item.get(key)
                if isinstance(val, str) and val.strip():
                    return val.strip()
        if not isinstance(media_library, dict):
            return None
        mid = (media_item or {}).get('id')
        rel_path = str((media_item or {}).get('path') or '').strip()
        for asset in media_library.get('assets') or []:
            if not isinstance(asset, dict):
                continue
            active_vid = asset.get('activeVersionId')
            for ver in asset.get('versions') or []:
                if not isinstance(ver, dict):
                    continue
                if active_vid and ver.get('versionId') != active_vid:
                    continue
                if (rel_path and ver.get('path') == rel_path) or (mid and asset.get('assetId') == mid):
                    sha = ver.get('sha256')
                    if isinstance(sha, str) and sha.strip():
                        return sha.strip()
        return None

    def _preflight_media(self, opened, modality, has_ffprobe, file_cache):
        checks = []
        blockers = []
        pending = []
        req = opened.get('carouselRequest') if modality == 'carousel' else opened.get('videoRequest')
        if not isinstance(req, dict):
            return checks, blockers, pending
        media_by_id = {
            m.get('id'): m for m in (req.get('media') or [])
            if isinstance(m, dict) and m.get('id')
        }
        media_library = opened.get('mediaLibrary')

        if modality == 'carousel':
            refs = [(c.get('id') or f'card-{idx}', c.get('mediaId'), None) for idx, c in enumerate(req.get('cards') or []) if isinstance(c, dict)]
            required_media = False
        else:
            refs = [(s.get('id') or f'scene-{idx}', s.get('mediaId'), s) for idx, s in enumerate(req.get('scenes') or []) if isinstance(s, dict)]
            required_media = True

        referenced_count = 0
        pending_ffprobe_added = False
        for item_id, media_id, scene_obj in refs:
            if not media_id:
                if required_media:
                    msg = f"Cena '{item_id}' sem midia associada."
                    act = f"Associe uma midia a cena '{item_id}' no editor de Videos e salve."
                    blockers.append({'code': 'MEDIA_PENDING', 'message': msg, 'subject': item_id, 'action': act})
                    checks.append({'id': f'media:{item_id}', 'label': f'Midia ({item_id})', 'status': 'failed', 'code': 'MEDIA_PENDING', 'message': msg, 'subject': item_id, 'action': act})
                continue
            if media_id == 'pending_media':
                msg = f"Item '{item_id}' esta com midia pendente (pending_media)."
                act = f"Selecione ou importe uma midia para '{item_id}' e salve o trabalho."
                blockers.append({'code': 'MEDIA_PENDING', 'message': msg, 'subject': item_id, 'action': act})
                checks.append({'id': f'media:{item_id}', 'label': f'Midia ({item_id})', 'status': 'failed', 'code': 'MEDIA_PENDING', 'message': msg, 'subject': item_id, 'action': act})
                continue
            media_item = media_by_id.get(media_id)
            if media_item is None:
                msg = f"Item '{item_id}' referencia midia inexistente '{media_id}'."
                act = f"Cadastre a midia '{media_id}' ou selecione uma midia valida para '{item_id}'."
                blockers.append({'code': 'MEDIA_REFERENCE_MISSING', 'message': msg, 'subject': f'{item_id}:{media_id}', 'action': act})
                checks.append({'id': f'media:{item_id}', 'label': f'Midia ({item_id})', 'status': 'failed', 'code': 'MEDIA_REFERENCE_MISSING', 'message': msg, 'subject': f'{item_id}:{media_id}', 'action': act})
                continue

            referenced_count += 1
            rel_path = str(media_item.get('path') or '').strip()
            if not rel_path:
                msg = f"Midia '{media_id}' usada em '{item_id}' esta sem caminho."
                act = f"Associe um arquivo valido a midia '{media_id}'."
                blockers.append({'code': 'MEDIA_PATH_MISSING', 'message': msg, 'subject': f'{item_id}:{media_id}', 'action': act})
                checks.append({'id': f'media:{item_id}', 'label': f'Midia ({item_id})', 'status': 'failed', 'code': 'MEDIA_PATH_MISSING', 'message': msg, 'subject': f'{item_id}:{media_id}', 'action': act})
                continue

            expected_sha = self._expected_media_sha256(media_item, media_library)
            mtype = media_item.get('type') or ('image' if modality == 'carousel' else 'video')
            res = self._preflight_check_file(rel_path, expected_sha, mtype, has_ffprobe, file_cache)
            if res['status'] != 'passed':
                blockers.append({'code': res['code'], 'message': res['message'], 'subject': f'{item_id}:{rel_path}', 'action': res['action']})
                checks.append({'id': f'media:{item_id}', 'label': f'Midia ({item_id})', 'status': 'failed', 'code': res['code'], 'message': res['message'], 'subject': f'{item_id}:{rel_path}', 'action': res['action']})
                continue

            if mtype == 'video' and scene_obj is not None:
                if not has_ffprobe:
                    if not pending_ffprobe_added:
                        pending_ffprobe_added = True
                        p_entry = {
                            'id': f'media:{item_id}:duration',
                            'code': 'MEDIA_PROBE_PENDING_FFPROBE',
                            'message': 'Duracao da midia de video nao verificada porque FFprobe esta ausente.',
                            'action': 'Instale FFprobe para validar cortes e duracao dos clipes.',
                        }
                        pending.append(p_entry)
                        checks.append({'id': p_entry['id'], 'label': f'Duracao ({item_id})', 'status': 'pending', 'code': p_entry['code'], 'message': p_entry['message'], 'subject': item_id, 'action': p_entry['action']})
                elif res['probe'] is not None:
                    asset_dur_s = res['probe'].get('_rawDurationSeconds')
                    dur_ms = int(scene_obj.get('durationMs') or 0)
                    src_start_ms = int(scene_obj.get('sourceStartMs') or 0)
                    if src_start_ms > 0:
                        req_end_s = (src_start_ms + dur_ms) / 1000.0
                        if asset_dur_s is None or req_end_s > asset_dur_s + 0.001:
                            msg = f"Corte da cena '{item_id}' [{src_start_ms}ms -> {src_start_ms + dur_ms}ms] excede a duracao do clipe ({0.0 if asset_dur_s is None else asset_dur_s:.3f}s)."
                            act = f"Reduza sourceStartMs ou durationMs da cena '{item_id}'."
                            blockers.append({'code': 'SOURCE_CUT_OUT_OF_RANGE', 'message': msg, 'subject': item_id, 'action': act})
                            checks.append({'id': f'media:{item_id}', 'label': f'Midia ({item_id})', 'status': 'failed', 'code': 'SOURCE_CUT_OUT_OF_RANGE', 'message': msg, 'subject': item_id, 'action': act})
                            continue
                    elif asset_dur_s is None or (asset_dur_s + 0.05) < (dur_ms / 1000.0):
                        msg = f"Clipe '{rel_path}' ({0.0 if asset_dur_s is None else asset_dur_s:.3f}s) e menor que a cena '{item_id}' ({dur_ms / 1000.0:.3f}s)."
                        act = f"Reduza a duracao da cena '{item_id}' ou escolha um clipe mais longo."
                        blockers.append({'code': 'ASSET_VIDEO_TOO_SHORT', 'message': msg, 'subject': item_id, 'action': act})
                        checks.append({'id': f'media:{item_id}', 'label': f'Midia ({item_id})', 'status': 'failed', 'code': 'ASSET_VIDEO_TOO_SHORT', 'message': msg, 'subject': item_id, 'action': act})
                        continue

            checks.append({
                'id': f'media:{item_id}',
                'label': f'Midia ({item_id})',
                'status': 'passed',
                'code': 'MEDIA_OK',
                'message': f"Midia de '{item_id}' verificada ({rel_path}).",
                'subject': item_id,
            })

        if modality == 'carousel' and referenced_count == 0 and not blockers:
            checks.append({
                'id': 'media:carousel',
                'label': 'Midias do carrossel',
                'status': 'passed',
                'code': 'MEDIA_OPTIONAL_TEXT_ONLY',
                'message': 'Carrossel usa apenas fundo e texto nos cards.',
            })
        return checks, blockers, pending

    def _preflight_single_item(self, item, readiness, opened_cache, catalog_cache, file_cache):
        work_id = str(item.get('workId') or '').strip()
        modality = str(item.get('modality') or '').strip()
        profile_id = str(item.get('profileId') or '').strip()

        checks = []
        blockers = []
        warnings = []
        pending_checks = []

        env_checks, env_blockers, has_bridge, has_ffprobe = self._preflight_environment(readiness, modality)
        checks.extend(env_checks)
        blockers.extend(env_blockers)

        if modality not in VALID_MODALITIES:
            msg = f"Modalidade invalida: '{modality}'. Use video, carousel ou motion."
            act = 'Informe uma modalidade valida: video, carousel ou motion.'
            blockers.append({'code': 'INVALID_MODALITY', 'message': msg, 'subject': modality, 'action': act})
            checks.append({'id': 'modality', 'label': 'Modalidade', 'status': 'failed', 'code': 'INVALID_MODALITY', 'message': msg, 'subject': modality, 'action': act})

        opened = None
        if not work_id:
            msg = 'Identificador do trabalho (workId) nao informado.'
            act = 'Informe um workId valido.'
            blockers.append({'code': 'WORK_ID_MISSING', 'message': msg, 'action': act})
            checks.append({'id': 'work', 'label': 'Trabalho', 'status': 'failed', 'code': 'WORK_ID_MISSING', 'message': msg, 'action': act})
        else:
            if work_id not in opened_cache:
                try:
                    opened_cache[work_id] = (self.studio.open_work(work_id), None)
                except ValueError as exc:
                    opened_cache[work_id] = (None, str(exc))
            opened, open_err = opened_cache[work_id]
            if opened is None:
                msg = open_err or f'Trabalho nao encontrado: {work_id}.'
                act = f"Verifique o workId '{work_id}' ou crie/abra o trabalho no Video Studio."
                blockers.append({'code': 'WORK_NOT_FOUND', 'message': msg, 'subject': work_id, 'action': act})
                checks.append({'id': 'work', 'label': 'Trabalho', 'status': 'failed', 'code': 'WORK_NOT_FOUND', 'message': msg, 'subject': work_id, 'action': act})
            else:
                checks.append({'id': 'work', 'label': 'Trabalho', 'status': 'passed', 'code': 'WORK_OK', 'message': f"Trabalho '{work_id}' carregado.", 'subject': work_id})

        work = (opened or {}).get('work') or {}
        work_title = work.get('title') or work.get('name') or work_id
        project_rel = work.get('project')
        cat = None
        if opened is not None:
            if not project_rel:
                msg = f"Trabalho '{work_id}' sem ProjectManifest configurado."
                act = 'Associe um ProjectManifest valido ao trabalho no Studio.'
                blockers.append({'code': 'PROJECT_MANIFEST_MISSING', 'message': msg, 'subject': work_id, 'action': act})
                checks.append({'id': 'project', 'label': 'Projeto', 'status': 'failed', 'code': 'PROJECT_MANIFEST_MISSING', 'message': msg, 'subject': work_id, 'action': act})
            else:
                if project_rel not in catalog_cache:
                    try:
                        catalog_cache[project_rel] = (self._catalog_for_project(project_rel), None)
                    except Exception as exc:
                        catalog_cache[project_rel] = (None, str(exc))
                cat, cat_err = catalog_cache[project_rel]
                if cat is None:
                    msg = f"Falha ao carregar ProjectManifest '{project_rel}': {cat_err}"
                    act = 'Corrija ou recrie o ProjectManifest do trabalho.'
                    blockers.append({'code': 'PROJECT_MANIFEST_INVALID', 'message': msg, 'subject': project_rel, 'action': act})
                    checks.append({'id': 'project', 'label': 'Projeto', 'status': 'failed', 'code': 'PROJECT_MANIFEST_INVALID', 'message': msg, 'subject': project_rel, 'action': act})

        profile_ok = False
        if cat is not None and modality in VALID_MODALITIES:
            pmeta = cat['all'].get(profile_id)
            if pmeta is None:
                msg = f"Perfil '{profile_id}' nao encontrado no catalogo."
                act = 'Escolha um profileId valido do catalogo de saida.'
                blockers.append({'code': 'PROFILE_NOT_FOUND', 'message': msg, 'subject': profile_id, 'action': act})
                checks.append({'id': 'profile', 'label': 'Perfil e allowlist', 'status': 'failed', 'code': 'PROFILE_NOT_FOUND', 'message': msg, 'subject': profile_id, 'action': act})
            else:
                expected_kind = 'image' if modality == 'carousel' else 'video'
                if pmeta.get('mediaKind') != expected_kind:
                    msg = f"Perfil '{profile_id}' ({pmeta.get('mediaKind')}) e incompativel com a modalidade '{modality}'."
                    act = f"Escolha um perfil compativel com '{modality}'."
                    blockers.append({'code': 'PROFILE_MODALITY_INCOMPATIBLE', 'message': msg, 'subject': profile_id, 'action': act})
                    checks.append({'id': 'profile', 'label': 'Perfil e allowlist', 'status': 'failed', 'code': 'PROFILE_MODALITY_INCOMPATIBLE', 'message': msg, 'subject': profile_id, 'action': act})
                elif pmeta.get('availability') != 'allowed':
                    msg = pmeta.get('blockReason') or f"Perfil '{profile_id}' bloqueado pela allowlist do projeto."
                    act = f"Adicione '{profile_id}' em outputProfiles no ProjectManifest ou escolha um perfil permitido."
                    blockers.append({'code': 'PROFILE_NOT_ALLOWED', 'message': msg, 'subject': profile_id, 'action': act})
                    checks.append({'id': 'profile', 'label': 'Perfil e allowlist', 'status': 'failed', 'code': 'PROFILE_NOT_ALLOWED', 'message': msg, 'subject': profile_id, 'action': act})
                elif modality in ('video', 'hyperframes') and not pmeta.get('localExportVideo'):
                    msg = pmeta.get('blockReason') or (pmeta.get('localExport') or {}).get('video', {}).get('reason') or f"Perfil '{profile_id}' indisponivel para video local."
                    act = 'Escolha um perfil suportado para exportacao local de video.'
                    blockers.append({'code': 'PROFILE_LOCAL_EXPORT_UNSUPPORTED', 'message': msg, 'subject': profile_id, 'action': act})
                    checks.append({'id': 'profile', 'label': 'Perfil e allowlist', 'status': 'failed', 'code': 'PROFILE_LOCAL_EXPORT_UNSUPPORTED', 'message': msg, 'subject': profile_id, 'action': act})
                elif modality == 'carousel' and not pmeta.get('localExportCarousel'):
                    msg = pmeta.get('blockReason') or (pmeta.get('localExport') or {}).get('carousel', {}).get('reason') or f"Perfil '{profile_id}' indisponivel para carrossel local."
                    act = 'Escolha um perfil suportado para exportacao local de carrossel.'
                    blockers.append({'code': 'PROFILE_LOCAL_EXPORT_UNSUPPORTED', 'message': msg, 'subject': profile_id, 'action': act})
                    checks.append({'id': 'profile', 'label': 'Perfil e allowlist', 'status': 'failed', 'code': 'PROFILE_LOCAL_EXPORT_UNSUPPORTED', 'message': msg, 'subject': profile_id, 'action': act})
                elif modality == 'motion' and (pmeta.get('aspectRatio') != '9:16' or not pmeta.get('localExportMotion')):
                    msg = f"Motion local exige perfil vertical 9:16 ({profile_id} e {pmeta.get('aspectRatio')})."
                    act = 'Selecione um perfil vertical 9:16 (ex.: instagram-reels-video) para Motion.'
                    blockers.append({'code': 'MOTION_LOCAL_UNSUPPORTED_GEOMETRY', 'message': msg, 'subject': profile_id, 'action': act})
                    checks.append({'id': 'profile', 'label': 'Perfil e allowlist', 'status': 'failed', 'code': 'MOTION_LOCAL_UNSUPPORTED_GEOMETRY', 'message': msg, 'subject': profile_id, 'action': act})
                else:
                    profile_ok = True
                    checks.append({'id': 'profile', 'label': 'Perfil e allowlist', 'status': 'passed', 'code': 'PROFILE_OK', 'message': f"Perfil '{profile_id}' autorizado para '{modality}'.", 'subject': profile_id})

        draft_ok = False
        if opened is not None and modality in VALID_MODALITIES:
            v_req = opened.get('videoRequest')
            c_req = opened.get('carouselRequest')
            m_plan = opened.get('motionPlan')
            if modality == 'carousel':
                if not isinstance(c_req, dict) or not c_req.get('cards'):
                    msg = f"Trabalho '{work_id}' sem rascunho de carrossel salvo com cards."
                    act = 'Abra a aba Carrosseis no Studio, adicione ao menos um card e salve.'
                    blockers.append({'code': 'DRAFT_CAROUSEL_MISSING', 'message': msg, 'subject': work_id, 'action': act})
                    checks.append({'id': 'draft', 'label': 'Rascunho salvo', 'status': 'failed', 'code': 'DRAFT_CAROUSEL_MISSING', 'message': msg, 'subject': work_id, 'action': act})
                else:
                    draft_ok = True
                    checks.append({'id': 'draft', 'label': 'Rascunho salvo', 'status': 'passed', 'code': 'DRAFT_OK', 'message': f"Rascunho de carrossel com {len(c_req['cards'])} card(s)."})
            else:
                if not isinstance(v_req, dict) or not v_req.get('scenes'):
                    msg = f"Trabalho '{work_id}' sem rascunho de video salvo com cenas."
                    act = 'Abra a aba Videos no Studio, adicione ao menos uma cena e salve.'
                    blockers.append({'code': 'DRAFT_VIDEO_MISSING', 'message': msg, 'subject': work_id, 'action': act})
                    checks.append({'id': 'draft', 'label': 'Rascunho salvo', 'status': 'failed', 'code': 'DRAFT_VIDEO_MISSING', 'message': msg, 'subject': work_id, 'action': act})
                elif modality == 'motion' and (not isinstance(m_plan, dict) or not m_plan.get('effects')):
                    msg = f"Trabalho '{work_id}' sem MotionPlan salvo com efeitos."
                    act = 'Abra a aba Motion no Studio, configure ao menos um efeito e salve.'
                    blockers.append({'code': 'DRAFT_MOTION_MISSING', 'message': msg, 'subject': work_id, 'action': act})
                    checks.append({'id': 'draft', 'label': 'Rascunho salvo', 'status': 'failed', 'code': 'DRAFT_MOTION_MISSING', 'message': msg, 'subject': work_id, 'action': act})
                else:
                    draft_ok = True
                    checks.append({'id': 'draft', 'label': 'Rascunho salvo', 'status': 'passed', 'code': 'DRAFT_OK', 'message': f"Rascunho de {modality} salvo com {len(v_req['scenes'])} cena(s)."})

        if opened is not None and draft_ok and project_rel and profile_ok:
            if not has_bridge:
                p_entry = {
                    'id': 'preview',
                    'code': 'PREVIEW_PENDING_PREREQUISITES',
                    'message': 'Previa do produtor pendente porque Node.js ou o build de platform/ estao ausentes.',
                    'action': 'Instale Node.js >= 22 e execute npm run build em platform/.',
                }
                pending_checks.append(p_entry)
                checks.append({'id': 'preview', 'label': 'Previa do produtor', 'status': 'pending', 'code': p_entry['code'], 'message': p_entry['message'], 'action': p_entry['action']})
            else:
                try:
                    if modality == 'carousel':
                        tmp_creq = json.loads(json.dumps(opened['carouselRequest']))
                        tmp_creq['project'] = project_rel
                        tmp_creq['profile'] = profile_id
                        prev = self.studio.preview(tmp_creq, profile=profile_id, kind='carousel')
                        rc = prev.get('returncode', 0)
                        res = prev.get('result') or {}
                        overflow = res.get('overflowCards') or []
                        if overflow:
                            msg = self._extract_preview_error(prev)
                            act = f"Reduza o texto dos cards indicados ({', '.join(str(c) for c in overflow)}) e salve."
                            blockers.append({'code': 'CAROUSEL_TEXT_OVERFLOW', 'message': msg, 'subject': ','.join(str(c) for c in overflow), 'action': act})
                            checks.append({'id': 'preview', 'label': 'Previa do produtor', 'status': 'failed', 'code': 'CAROUSEL_TEXT_OVERFLOW', 'message': msg, 'subject': ','.join(str(c) for c in overflow), 'action': act})
                        elif rc != 0 or res.get('status') == 'error':
                            msg = self._extract_preview_error(prev, 'Carrossel rejeitado na previa.')
                            act = 'Corrija os campos do carrossel indicados pela previa e salve o trabalho.'
                            blockers.append({'code': 'PREVIEW_REJECTED', 'message': msg, 'subject': profile_id, 'action': act})
                            checks.append({'id': 'preview', 'label': 'Previa do produtor', 'status': 'failed', 'code': 'PREVIEW_REJECTED', 'message': msg, 'subject': profile_id, 'action': act})
                        else:
                            for w in res.get('warnings') or []:
                                if isinstance(w, dict):
                                    warnings.append({'code': w.get('code') or 'PREVIEW_WARNING', 'message': w.get('message') or w.get('code') or 'Aviso', 'subject': w.get('path')})
                            checks.append({'id': 'preview', 'label': 'Previa do produtor', 'status': 'passed', 'code': 'PREVIEW_OK', 'message': f"Previa do carrossel aprovada para '{profile_id}'.", 'subject': profile_id})
                    else:
                        tmp_req = json.loads(json.dumps(opened['videoRequest']))
                        tmp_req['project'] = project_rel
                        tmp_req['profiles'] = [profile_id]
                        tmp_mplan = None
                        if modality == 'motion':
                            tmp_mplan = json.loads(json.dumps(opened['motionPlan']))
                            if tmp_req.get('id'):
                                tmp_mplan['requestId'] = tmp_req['id']
                        prev = self.studio.preview(tmp_req, profile=profile_id, kind='video', motion_plan=tmp_mplan)
                        rc = prev.get('returncode', 0)
                        res = prev.get('result') or {}
                        profiles_out = res.get('profiles') if isinstance(res, dict) else None
                        p_entry = None
                        if isinstance(profiles_out, list):
                            p_entry = next((p for p in profiles_out if isinstance(p, dict) and p.get('profileId') == profile_id), profiles_out[0] if profiles_out else None)
                        if res.get('status') == 'error' or (rc != 0 and p_entry is None):
                            msg = self._extract_preview_error(prev, 'Rascunho rejeitado na previa.')
                            act = 'Corrija o rascunho conforme o erro indicado pela previa e salve.'
                            blockers.append({'code': 'PREVIEW_REJECTED', 'message': msg, 'subject': profile_id, 'action': act})
                            checks.append({'id': 'preview', 'label': 'Previa do produtor', 'status': 'failed', 'code': 'PREVIEW_REJECTED', 'message': msg, 'subject': profile_id, 'action': act})
                        elif p_entry is not None and p_entry.get('status') != 'compiled':
                            fcode = p_entry.get('failureCode') or 'PREVIEW_REJECTED'
                            msg = self._extract_profile_preview_error(p_entry)
                            subj = next((e.get('path') for e in (p_entry.get('errors') or []) if isinstance(e, dict) and e.get('path')), profile_id)
                            act = 'Corrija o item apontado na previa e salve o trabalho.'
                            blockers.append({'code': fcode, 'message': msg, 'subject': subj, 'action': act})
                            checks.append({'id': 'preview', 'label': 'Previa do produtor', 'status': 'failed', 'code': fcode, 'message': msg, 'subject': subj, 'action': act})
                        else:
                            for w in (p_entry or {}).get('warnings') or []:
                                if isinstance(w, dict):
                                    warnings.append({'code': w.get('code') or 'PREVIEW_WARNING', 'message': w.get('message') or w.get('code') or 'Aviso', 'subject': w.get('path')})
                            checks.append({'id': 'preview', 'label': 'Previa do produtor', 'status': 'passed', 'code': 'PREVIEW_OK', 'message': f"Previa aprovada para '{profile_id}'.", 'subject': profile_id})
                except Exception as exc:
                    msg = f'Falha ao executar previa: {exc}'
                    act = 'Verifique os rascunhos salvos e tente novamente.'
                    blockers.append({'code': 'PREVIEW_EXECUTION_ERROR', 'message': msg, 'subject': profile_id, 'action': act})
                    checks.append({'id': 'preview', 'label': 'Previa do produtor', 'status': 'failed', 'code': 'PREVIEW_EXECUTION_ERROR', 'message': msg, 'subject': profile_id, 'action': act})

        if opened is not None and draft_ok and modality in VALID_MODALITIES:
            m_checks, m_blockers, m_pending = self._preflight_media(opened, modality, has_ffprobe, file_cache)
            checks.extend(m_checks)
            blockers.extend(m_blockers)
            pending_checks.extend(m_pending)

        suggested_actions = []
        seen_actions = set()
        for b in blockers:
            act = b.get('action')
            if act and act not in seen_actions:
                seen_actions.add(act)
                suggested_actions.append(act)
        for p in pending_checks:
            act = p.get('action')
            if act and act not in seen_actions:
                seen_actions.add(act)
                suggested_actions.append(act)

        status = 'ready' if not blockers else 'blocked'
        if status == 'ready' and pending_checks:
            summary = 'Destino pronto nas verificacoes executadas (ha checagens pendentes).'
        elif status == 'ready':
            summary = 'Destino pronto para producao local.'
        else:
            summary = f"Destino bloqueado ({len(blockers)} impedimento(s)): {blockers[0]['message']}"

        return {
            'workId': work_id,
            'workTitle': work_title,
            'project': project_rel,
            'modality': modality,
            'profileId': profile_id,
            'status': status,
            'summary': summary,
            'checks': checks,
            'blockers': blockers,
            'warnings': warnings,
            'pendingChecks': pending_checks,
            'suggestedActions': suggested_actions,
        }

    def preflight(self, items):
        """Diagnostico de pre-voo sem efeitos colaterais para uma lista de destinos."""
        if not isinstance(items, list) or not items:
            raise ValueError('informe ao menos um item para diagnostico')
        readiness = self.studio.check_readiness()
        opened_cache = {}
        catalog_cache = {}
        file_cache = {}
        results = []
        for item in items:
            if not isinstance(item, dict):
                raise ValueError('item de diagnostico invalido')
            results.append(self._preflight_single_item(item, readiness, opened_cache, catalog_cache, file_cache))
        return {
            'schemaVersion': PREFLIGHT_SCHEMA_VERSION,
            'ready': all(r['status'] == 'ready' for r in results) and bool(results),
            'items': results,
        }

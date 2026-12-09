"""QODER-05 — driver de continuidade portável (candidato a `tools/qoder_continuity.py`).

Origem: derivação literal de `.workspace/logs/qoder-foundation/continuity/qf.py`
(SHA-256 6f06639afd5e83a0922b8cb3700d4e459702c1c8d4422715d37637e05db15d6e), gerada por `.workspace/logs/qoder-context/evidencias/
build_candidate.py`. O comportamento homologado das missões QODER-02/03/04 foi preservado;
quatro patches mínimas foram aplicadas, cada uma ancorada em texto único do arquivo-fonte:
  P1 `raiz`: `--raiz` deixa de defaultar para o diretório de trabalho e passa a ser resolvido
     pelo checkout principal (reconhece worktree via `.git` arquivo), com recusa explícita
     quando não resolvível. Fecha o caminho fail-open em que `domain-check` procurava as
     travas do domínio anterior relativo ao CWD e reportava CLEAR sem tê-las visto.
  P2 `plano de controle`: identificadores locais de automação e caminhos do domínio de
     execução anterior saem do código permanente. Resolução: flag > `$QODER_CONTROL_PLANE` >
     `<root>/control-plane.json`. Sem resolução, os comandos que dependem deles RECUSAM.
  P3 `confinamento`: toda referência a arquivo do projeto é validada dentro de `<raiz>` ou
     do `--root`, rejeitando caminho absoluto externo e `..` em referência relativa.
  P4 `classificação`: `breaker-record --classification prevista` registra expiração prevista
     de atestação sem alimentar o limiar do circuito, preservando o fail-closed.

Escopo: infraestrutura AUXILIAR da automação (missões QODER-02/QODER-03). Não implementa
funcionalidade do produto Marca Salão, não toca em TaskFlow, não toca no ledger do plugin,
não publica, não agenda, não consome API.

Escopo: infraestrura AUXILIAR da automação (missões QODER-02/QODER-03). Não implementa
funcionalidade do produto Marca Salão, não toca em TaskFlow, não toca no ledger do plugin,
não publica, não agenda, não consome API.

Requisitos que este módulo satisfaz (missões/etapas):
  - D02/D03: estado persistido em arquivos; nenhuma dependência de sessionId anterior.
  - ETAPA F: backlog com schema, detecção de IDs duplicados, dependências ausentes, ciclos,
    itens sem critério de aceite, itens fora de escopo; seleção determinística.
  - ETAPA G: trava de 7 campos, aquisição exclusiva, posse por (sessionId, runId),
    heartbeat e liberação condicionados à posse, reivindicação órfã com corroborações.
    As seções críticas de acquire/heartbeat/release são serializadas por bloqueio de arquivo
    do SO (`RUN.lock.guard`): cada comando é um processo separado, e sem essa exclusão um
    heartbeat ou release poderia intercalar com uma reivindicação e produzir dois donos.
  - ETAPA H: checkpoint atômico, schema validado, quarentena de arquivo corrompido,
    preservação da última versão válida.
  - ETAPA I: circuit breaker com impressão digital estável (sem timestamp nem mensagem).

100% stdlib, cross-platform (Windows e POSIX). `--root` define o diretório de estado; em
produção é `<RAIZ>/.workspace/logs/qoder-foundation/state`, nos testes sintéticos é um
sandbox. Saída sempre em JSON na stdout; códigos: 0 ok, 2 recusa de negócio, 3 erro.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import socket
import sys
import time
from datetime import datetime, timezone

SCHEMA_STATE = "qoder-foundation/state@1"
SCHEMA_BACKLOG = "qoder-foundation/backlog@1"
SCHEMA_BLOCKERS = "qoder-foundation/blockers@1"
SCHEMA_LOCK = "qoder-foundation/runlock@2"

# Contrato do histórico de execuções (QODER-06, Etapa E — fecha Q05-F24). Antes do contrato,
# `history-append` aceitava JSON arbitrário: as 9 linhas reais da estação têm 9 conjuntos de
# chaves diferentes e 7 grafias de resultado, incluindo a colisão `completed`/`COMPLETED`. Um
# observador que lesse a linha 8 com os acessores da linha 7 recebia `None` em silêncio.
SCHEMA_HISTORY = "qoder-foundation/history@2"
# Enum fechado. `COMPLETED` e `IN_PROGRESS` entram porque foram MEDIDOS no histórico desta
# estação; os demais são o vocabulário vigente das missões. Caixa é parte do contrato: a
# grafia minúscula é recusada exatamente para a colisão não se repetir.
HISTORY_RESULTS = ("PROGRESSED", "VALIDATED", "PARTIAL_PROGRESS", "BLOCKED", "NEEDS_HUMAN",
                   "SKIPPED_BUSY", "CIRCUIT_OPEN", "NO_ELIGIBLE_WORK", "IN_PROGRESS", "COMPLETED")
HISTORY_TYPES = ("final", "intermediate")
HISTORY_REQUIRED_ALWAYS = ("schemaVersion", "eventId", "eventType", "runId", "sessionId", "at")
# Variantes discriminadas (§E.1): resultados sem trabalho elegível não têm tarefa.
HISTORY_NO_TASK_OK = ("NO_ELIGIBLE_WORK", "CIRCUIT_OPEN", "NEEDS_HUMAN", "BLOCKED", "SKIPPED_BUSY")
# Campos que o MECANISMO acrescenta no append. Nenhum deles pode entrar na visão autoral: a
# idempotência por `eventId` compara só o que o autor escreveu.
MECHANISM_FIELDS = ("contract", "appendedAtUtc", "evidenceSha256", "measuredState",
                    "declaredUnverified")
# Q06-F01: o histórico autodeclarava `CIRCUIT_OPEN` com o circuito medido `CLOSED`, e o
# checkpoint afirmava `lockReleased: false` com a trava já ausente. Validar forma não basta:
# a declaração autoral tem de ser confrontada com o que o mecanismo mede no instante do append.
REASON_CIRCUITO_MEDIDO = "resultado-contradiz-circuito-medido"
REASON_TRAVA_MEDIDA = "liberacao-contradiz-trava-medida"
CIRCUIT_DESCONHECIDO = "DESCONHECIDO"
# Enum fechado do circuito. `measured_snapshot` só aceita estes dois como ESTADO MEDIDO; qualquer
# outra grafia é desconhecimento, nunca um fato.
CIRCUIT_STATES = ("OPEN", "CLOSED")
# Assinatura Q05-F22: estado do driver recriado dentro de uma worktree, onde morreria com ela.
WORKTREE_MARKER = "worktrees"
WORKSPACE_MARKER = ".workspace"

# Comprovação de plano de controle (QODER-04, Etapa E). Produzida SOMENTE pelo supervisor
# interativo após consulta real ao agendador; consumida pelo executor quando `qoder_cron`
# não existe no ambiente agendado. É evidência HISTÓRICA: pode ficar desatualizada, por isso
# tem validade curta, revogação local e verificações independentes que continuam obrigatórias.
SCHEMA_ATTESTATION = "qoder-foundation/attestation@1"
SCHEMA_REVOCATION = "qoder-foundation/attestation-revocation@1"
ATTESTATION_NAME = "CONTROL-PLANE-ATTESTATION.json"
REVOCATION_NAME = "CONTROL-PLANE-ATTESTATION.revoked.json"
ATTESTATION_SCOPE = "qoder03-continuity"
ATTESTATION_MAX_HOURS = 24
ATTESTATION_SOURCES = ("qoder_cron list",)
# P2: identificador de job é ESTADO DE ESTAÇÃO (o UUID local do agendador), não contrato
# permanente. Em outra estação o valor é outro; quem precisa dele resolve pelo plano de
# controle e o driver recusa quando não consegue resolver.
OLD_AUTOMATION_ID = None
NEW_AUTOMATION_ID = None
CONTROL_PLANE_ENV = "QODER_CONTROL_PLANE"
CONTROL_PLANE_NAME = "control-plane.json"
# Comandos cujo veredito depende de qual automação é a antiga/nova desta estação.
CP_REQUIRED = {
    "attest-write": ("old_automation_id", "new_automation_id"),
    "attest-verify": ("old_automation_id",),
    "domain-check": ("old_automation_id",),
    "gate-check": ("old_automation_id",),
}
ATTESTATION_KEYS = (
    "schemaVersion",
    "attestationId",
    "repositoryIdentity",
    "stationIdentity",
    "workspaceIdentity",
    "observedAtUtc",
    "validUntilUtc",
    "supervisorIdentity",
    "source",
    "oldAutomationId",
    "oldAutomationEnabled",
    "oldAutomationRunningAt",
    "oldAutomationNextRunAt",
    "oldAutomationRevision",
    "newAutomationId",
    "authorizedScope",
    "evidenceReference",
    "integrityHash",
)

LOCK_FIELDS = (
    "sessionId",
    "runId",
    "taskId",
    "attemptId",
    "startedUtc",
    "heartbeatUtc",
    "host",
)
LOCK_NAME = "RUN.lock"

STATUSES = (
    "pending",
    "ready",
    "running",
    "partial",
    "awaiting_validation",
    "validated",
    "blocked",
    "needs_human",
    "completed",
)

# Transições permitidas. Nenhuma passagem direta pending -> completed sem validação.
TRANSITIONS = {
    "pending": {"ready", "blocked", "needs_human"},
    "ready": {"running", "blocked", "needs_human"},
    "running": {"partial", "awaiting_validation", "blocked", "needs_human"},
    "partial": {"running", "awaiting_validation", "blocked", "needs_human"},
    "awaiting_validation": {"validated", "running", "blocked", "needs_human"},
    "validated": {"completed", "running", "blocked"},
    "blocked": {"ready", "running", "needs_human"},
    "needs_human": {"ready", "blocked"},
    "completed": set(),
}

# Itens não podem ser revendados por automação sem estas autorizações explícitas.
AUTH_OK = {"autonomous", "mission:qoder03", "reopened-by-holder"}

EXIT_OK, EXIT_REFUSED, EXIT_ERROR = 0, 2, 3


def utcnow() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def parse_utc(value: str) -> float:
    """Epoch segundos de um ISO-8601 com Z ou offset. -1 se inválido."""
    if not value:
        return -1.0
    try:
        v = value.strip()
        if v.endswith("Z"):
            v = v[:-1] + "+00:00"
        dt = datetime.fromisoformat(v)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.timestamp()
    except Exception:
        return -1.0


def host_tag() -> str:
    return f"{socket.gethostname()} | {os.path.abspath('.')}"


def parse_when(value) -> float:
    """Aceita ISO-8601 ou epoch em milissegundos (formato do agendador). -1 se inválido."""
    if value is None:
        return -1.0
    s = str(value).strip()
    if s.isdigit() and len(s) >= 12:
        try:
            return int(s) / 1000.0
        except ValueError:
            return -1.0
    return parse_utc(s)


# ---------------------------------------------------------------- escritas atômicas


def atomic_write(path: str, text: str, keep_prev: bool = False) -> dict:
    """Escreve por tmp + fsync + os.replace. Em falha, a versão anterior permanece."""
    d = os.path.dirname(path) or "."
    os.makedirs(d, exist_ok=True)
    prev_ok = os.path.exists(path)
    if keep_prev and prev_ok:
        with open(path, "rb") as fh:
            with open(path + ".prev", "wb") as out:
                out.write(fh.read())
    tmp = f"{path}.tmp.{os.getpid()}.{int(time.time() * 1000) % 100000}"
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
        return {"ok": True, "path": path, "prevKept": keep_prev and prev_ok}
    except Exception:
        try:
            if os.path.exists(tmp):
                os.unlink(tmp)
        except Exception:
            pass
        raise


def read_json(path: str) -> dict:
    """Retorna {"ok", "data"} ou {"ok": false, "error"} — nunca levanta para o chamador."""
    if not os.path.exists(path):
        return {"ok": False, "error": "absent"}
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return {"ok": True, "data": json.load(fh)}
    except json.JSONDecodeError as exc:
        return {"ok": False, "error": "malformed-json", "detail": str(exc)}
    except UnicodeDecodeError as exc:
        return {"ok": False, "error": "malformed-encoding", "detail": str(exc)}
    except OSError as exc:
        return {"ok": False, "error": "unreadable", "detail": str(exc)}


def quarantine(root: str, name: str) -> str | None:
    src = os.path.join(root, name)
    if not os.path.exists(src):
        return None
    qdir = os.path.join(root, ".invalid")
    os.makedirs(qdir, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    # sufixo monotônico: duas corrupções no mesmo segundo não podem sobrescrever a evidência
    for suffix in range(1000):
        dst = os.path.join(qdir, f"{name}.{stamp}{'' if suffix == 0 else '.' + str(suffix)}.quarantined")
        if not os.path.exists(dst):
            break
    os.replace(src, dst)
    return dst


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ----------------------------------------------------------------------- trava (G)


def lock_path(root: str) -> str:
    return os.path.join(root, LOCK_NAME)


# Exclusão mútua entre comandos de trava. A posse de longa duração é por conteúdo
# (sessionId, runId); a seção crítica de CADA comando (ler -> validar -> escrever) precisa
# ser serializada, senão um heartbeat ou um release pode intercalar com uma reivindicação e
# produzir dois proprietários simultâneos. O bloqueio é de arquivo do SO: morre com o
# processo, portanto não deixa mutex órfão travando a automação para sempre.
GUARD_NAME = "RUN.lock.guard"
GUARD_TIMEOUT_S = 5.0


class GuardBusy(Exception):
    """Outro comando de trava ocupa a seção crítica."""


class GuardUnavailable(Exception):
    """Plataforma sem primitiva de bloqueio de arquivo."""


def _guard_primitive():
    try:
        import fcntl

        return "fcntl", fcntl
    except ImportError:
        pass
    try:
        import msvcrt

        return "msvcrt", msvcrt
    except ImportError:
        return None, None


class Guard:
    def __init__(self, root: str):
        self.path = os.path.join(root, GUARD_NAME)
        self.fd = None
        self.kind = None

    def __enter__(self):
        kind, mod = _guard_primitive()
        if mod is None:
            raise GuardUnavailable("sem fcntl/msvcrt: exclusão mútua indisponível nesta plataforma")
        self.kind = kind
        os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
        self.fd = os.open(self.path, os.O_CREAT | os.O_RDWR)
        if os.fstat(self.fd).st_size == 0:
            os.write(self.fd, b"\0")
        deadline = time.time() + GUARD_TIMEOUT_S
        while True:
            try:
                if kind == "fcntl":
                    mod.flock(self.fd, mod.LOCK_EX | mod.LOCK_NB)
                else:
                    os.lseek(self.fd, 0, os.SEEK_SET)
                    mod.locking(self.fd, mod.LK_NBLCK, 1)
                return self
            except OSError:
                if time.time() >= deadline:
                    os.close(self.fd)
                    self.fd = None
                    raise GuardBusy("seção crítica ocupada por outro comando de trava")
                time.sleep(0.02)

    def __exit__(self, exc_type, exc, tb):
        if self.fd is None:
            return False
        kind, mod = _guard_primitive()
        try:
            if kind == "fcntl":
                mod.flock(self.fd, mod.LOCK_UN)
            else:
                os.lseek(self.fd, 0, os.SEEK_SET)
                mod.locking(self.fd, mod.LK_UNLCK, 1)
        except OSError:
            pass
        finally:
            os.close(self.fd)
            self.fd = None
        return False


def guarded(fn):
    """Envolve um comando de trava na seção crítica; recusa em vez de seguir sem exclusão."""
    def wrapper(a):
        try:
            with Guard(a.root):
                return fn(a)
        except GuardBusy as exc:
            print(json.dumps({"result": "GUARD_BUSY", "reason": str(exc)},
                             ensure_ascii=False, indent=2))
            return EXIT_REFUSED
        except GuardUnavailable as exc:
            print(json.dumps({"result": "GUARD_UNAVAILABLE", "reason": str(exc)},
                             ensure_ascii=False, indent=2))
            return EXIT_REFUSED

    wrapper.__name__ = fn.__name__
    return wrapper


def parse_lock(text: str) -> tuple[dict, list[str]]:
    """Aceita `chave: valor` e `chave=valor` (a trava órfã real usava `=`)."""
    fields: dict[str, str] = {}
    problems: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        sep = ": " if ": " in line else ("=" if "=" in line else None)
        if sep is None:
            problems.append(f"linha-sem-separador: {line[:40]}")
            continue
        k, v = line.split(sep, 1)
        fields[k.strip()] = v.strip()
    missing = [f for f in LOCK_FIELDS if f not in fields]
    if missing:
        problems.append("campos-ausentes: " + ",".join(missing))
    extra = [k for k in fields if k not in LOCK_FIELDS]
    if extra:
        problems.append("campos-extras: " + ",".join(extra))
    return fields, problems


def render_lock(fields: dict) -> str:
    return "".join(f"{k}: {fields.get(k, '')}\n" for k in LOCK_FIELDS)


def read_lock(root: str) -> dict:
    p = lock_path(root)
    if not os.path.exists(p):
        return {"present": False, "path": p}
    try:
        with open(p, "r", encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        return {"present": True, "path": p, "error": f"unreadable: {exc}"}
    fields, problems = parse_lock(text)
    hb = parse_utc(fields.get("heartbeatUtc", ""))
    age = (time.time() - hb) if hb > 0 else None
    return {
        "present": True,
        "path": p,
        "fields": fields,
        "contractProblems": problems,
        "heartbeatAgeMin": round(age / 60.0, 2) if age is not None else None,
        "sha256": sha256_file(p),
    }


def claim_eval(lock: dict, corroborations: dict, max_age_min: int,
               hb_interval_min: int = 10) -> dict:
    """Reivindicação segura: idade é condição necessária, NUNCA suficiente (DRIVER l.175-193)."""
    if not lock.get("present"):
        return {"allowed": True, "reason": "no-lock", "checks": {}, "missing": []}
    fields = lock.get("fields", {}) or {}
    problems = lock.get("contractProblems", []) or []
    age = lock.get("heartbeatAgeMin")
    checks = {
        # condição necessária: trava parada além do teto de um run
        "c0_idade_acima_de_max_age": bool(age is not None and age > max_age_min),
        # corroboração 1: heartbeat parado por mais de 3 intervalos de heartbeat
        "c1_heartbeat_parado_por_3_intervalos": bool(age is not None and age > 3 * hb_interval_min),
        "c2_nenhum_item_running_desse_owner": bool(corroborations.get("no_running_item")),
        "c3_nenhuma_sessao_ativa_do_dono": bool(corroborations.get("session_inactive")),
        "c4_host_coincide": str(fields.get("host", "")) == corroborations.get("host"),
    }
    missing = [k for k, v in checks.items() if not v]
    return {
        "allowed": not missing,
        "reason": "corroborated" if not missing else "faltam-corroboracoes",
        "checks": checks,
        "missing": missing,
        "ageMin": age,
        "contractProblems": problems,
        "ownerRunId": fields.get("runId"),
    }


def cmd_lock_status(a) -> int:
    print(json.dumps(read_lock(a.root), ensure_ascii=False, indent=2))
    return EXIT_OK


@guarded
def cmd_lock_acquire(a) -> int:
    fields = {
        "sessionId": a.session_id,
        "runId": a.run_id,
        "taskId": a.task_id or "none",
        "attemptId": a.attempt_id or "none",
        "startedUtc": a.started_utc or utcnow(),
        "heartbeatUtc": utcnow(),
        "host": a.host or host_tag(),
    }
    p = lock_path(a.root)
    os.makedirs(a.root, exist_ok=True)
    try:
        fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        cur = read_lock(a.root)
        cur_fields = cur.get("fields") or {}
        if cur_fields.get("runId") == a.run_id:
            if cur_fields.get("sessionId") != a.session_id:
                print(json.dumps({"result": "HELD_BY_OTHER",
                                  "reason": "mesmo runId com sessionId divergente: posse é (sessionId, runId)",
                                  "current": cur}, ensure_ascii=False, indent=2))
                return EXIT_REFUSED
            ev = claim_eval(cur, {"no_running_item": True, "session_inactive": True,
                                  "host": cur_fields.get("host")},
                            a.max_age_min, a.heartbeat_interval_min)
            out = {"result": "REACQUIRED", "note": "mesmo (sessionId, runId): retomada idempotente do próprio run",
                   "evaluation": ev}
            print(json.dumps(out, ensure_ascii=False, indent=2))
            return EXIT_OK
        ev = claim_eval(cur, {"no_running_item": a.no_running_item,
                              "session_inactive": a.session_inactive,
                              "host": a.host or host_tag()},
                        a.max_age_min, a.heartbeat_interval_min)
        if not ev["allowed"]:
            print(json.dumps({"result": "HELD_BY_OTHER", "evaluation": ev,
                              "current": cur}, ensure_ascii=False, indent=2))
            return EXIT_REFUSED
        # Reivindicação dentro do guard: a avaliação acima e a substituição abaixo não podem
        # ser intercaladas por outro comando de trava (ver Guard).
        # Preserva a evidência da trava derrubada antes de substituir.
        orphan = os.path.join(a.root, f"RUN.lock.orphan-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.{(cur.get('fields') or {}).get('runId', 'unknown')}")
        try:
            with open(p, "rb") as src, open(orphan, "wb") as dst:
                dst.write(src.read())
        except OSError:
            pass
        atomic_write(p, render_lock(fields))
        back = read_lock(a.root)
        ok = (back.get("fields") or {}).get("runId") == a.run_id
        print(json.dumps({"result": "CLAIMED" if ok else "CLAIM_VERIFY_FAILED",
                          "evaluation": ev, "preservedAs": orphan, "lock": back},
                         ensure_ascii=False, indent=2))
        return EXIT_OK if ok else EXIT_REFUSED
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render_lock(fields))
        fh.flush()
        os.fsync(fd)
    back = read_lock(a.root)
    if (back.get("fields") or {}).get("runId") != a.run_id:
        print(json.dumps({"result": "LOST_RACE", "note": "releitura mostra outro runId",
                          "lock": back}, ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    print(json.dumps({"result": "ACQUIRED", "lock": back}, ensure_ascii=False, indent=2))
    return EXIT_OK


@guarded
def cmd_lock_heartbeat(a) -> int:
    cur = read_lock(a.root)
    if not cur.get("present"):
        print(json.dumps({"result": "NO_LOCK"}, ensure_ascii=False))
        return EXIT_REFUSED
    fields_cur = cur.get("fields") or {}
    # Posse é o par (sessionId, runId), mesma regra do acquire. Só o runId não autoriza:
    # ele é publicado pelo lock-status, então qualquer sessão o leria e renovaria a trava alheia.
    if fields_cur.get("runId") != a.run_id or fields_cur.get("sessionId") != a.session_id:
        print(json.dumps({"result": "NOT_OWNER",
                          "reason": "sessionId e runId precisam coincidir com a trava",
                          "ownerSessionId": fields_cur.get("sessionId"),
                          "ownerRunId": fields_cur.get("runId")},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    fields = dict(cur["fields"])
    fields["heartbeatUtc"] = utcnow()
    atomic_write(lock_path(a.root), render_lock(fields))
    print(json.dumps({"result": "HEARTBEATED", "lock": read_lock(a.root)}, ensure_ascii=False, indent=2))
    return EXIT_OK


def stamp_state_released(root: str, run_id: str) -> dict:
    """Q05-F24/E.5: liberar a trava tem de aparecer no estado, senão o CURRENT-STATE afirma posse eterna.

    Só reescreve quando o dono do estado é o run que liberou; checkpoint de outro run não é tocado.
    """
    path = os.path.join(root, "CURRENT-STATE.json")
    r = read_json(path)
    if not r.get("ok"):
        return {"performed": False, "reason": r.get("error", "sem-estado-escrito")}
    data = dict(r["data"])
    if data.get("ownerRunId") != run_id:
        return {"performed": False, "reason": "estado-de-outro-run",
                "stateOwnerRunId": data.get("ownerRunId")}
    if data.get("lockReleased") is True:
        return {"performed": False, "reason": "ja-estampado"}
    data["lockReleased"] = True
    data["updatedAtUtc"] = utcnow()
    problems = validate_state(data)
    if problems:
        return {"performed": False, "reason": "estado-invalido", "problems": problems}
    res = atomic_write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
    back = read_json(path)
    ok = bool(res.get("ok")) and back.get("ok") and back["data"].get("lockReleased") is True
    return {"performed": ok, "result": res.get("result"), "verified": ok}


@guarded
def cmd_lock_release(a) -> int:
    cur = read_lock(a.root)
    if not cur.get("present"):
        print(json.dumps({"result": "NO_LOCK", "verified": True}, ensure_ascii=False))
        return EXIT_OK
    cur_fields = cur.get("fields") or {}
    # Mesma regra do heartbeat: liberar exige o par (sessionId, runId). Um runId lido do
    # lock-status não pode apagar a trava de um run vivo.
    if cur_fields.get("runId") != a.run_id or cur_fields.get("sessionId") != a.session_id:
        print(json.dumps({"result": "NOT_OWNER", "reason": "trava de outro dono nunca é removida",
                          "ownerSessionId": cur_fields.get("sessionId"),
                          "ownerRunId": cur_fields.get("runId")},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    p = lock_path(a.root)
    os.unlink(p)
    stamp = stamp_state_released(a.root, a.run_id)
    print(json.dumps({"result": "RELEASED", "existsSyncAfter": os.path.exists(p),
                      "verified": not os.path.exists(p), "stateStamp": stamp},
                     ensure_ascii=False, indent=2))
    return EXIT_OK


# --------------------------------------------------------------- domínio antigo (G)


# P2: quais travas pertenciam ao domínio de execução anterior também é fato de estação.
# O valor desta estação vive em `<root>/control-plane.json` (`legacyLocks`). Vazio por
# padrão: sem plano de controle, `domain-check` recusa antes de olhar qualquer caminho.
OLD_LOCKS: tuple = ()


def normalize_repo(url: str) -> str:
    u = (url or "").strip().lower()
    if u.endswith(".git"):
        u = u[:-4]
    for prefix in ("https://", "http://", "ssh://", "git@"):
        if u.startswith(prefix):
            u = u[len(prefix):]
            break
    if ":" in u.split("/")[0]:
        u = u.replace(":", "/", 1)
    return u.rstrip("/")


def repo_identity(raiz: str) -> str:
    """Identidade do repositório que o PRÓPRIO executor consegue observar, só por leitura de arquivo.

    Não usa subprocesso nem rede: lê `.git/config` (com resolução de gitdir/commondir para
    worktree). '' quando não é possível observar — e nesse caso a atestação é recusada.
    """
    cfg = _git_config_path(raiz)
    if not cfg:
        return ""
    try:
        with open(cfg, "r", encoding="utf-8", errors="replace") as fh:
            lines = fh.read().splitlines()
    except OSError:
        return ""
    in_origin = False
    for raw in lines:
        line = raw.strip()
        if line.startswith("[") and line.endswith("]"):
            in_origin = line.replace(" ", "").lower().startswith('[remote"origin"]')
            continue
        if in_origin and line.lower().startswith("url"):
            _, _, val = line.partition("=")
            return normalize_repo(val)
    return ""


def _git_config_path(raiz: str) -> str:
    dotgit = os.path.join(raiz, ".git")
    if os.path.isdir(dotgit):
        cand = os.path.join(dotgit, "config")
        return cand if os.path.isfile(cand) else ""
    if os.path.isfile(dotgit):
        try:
            with open(dotgit, "r", encoding="utf-8", errors="replace") as fh:
                first = fh.readline().strip()
        except OSError:
            return ""
        if not first.lower().startswith("gitdir:"):
            return ""
        gitdir = first.split(":", 1)[1].strip()
        if not os.path.isabs(gitdir):
            gitdir = os.path.join(raiz, gitdir)
        common = os.path.join(gitdir, "commondir")
        base = gitdir
        if os.path.isfile(common):
            try:
                with open(common, "r", encoding="utf-8", errors="replace") as fh:
                    rel = fh.readline().strip()
                if rel:
                    base = rel if os.path.isabs(rel) else os.path.normpath(os.path.join(gitdir, rel))
            except OSError:
                base = gitdir
        cand = os.path.join(base, "config")
        return cand if os.path.isfile(cand) else ""
    return ""


def new_attestation_id() -> str:
    seed = f"{time.time_ns()}|{os.getpid()}|".encode("utf-8") + os.urandom(16)
    return "att-" + hashlib.sha256(seed).hexdigest()[:24]



def attestation_digest(obj: dict) -> str:
    body = {k: v for k, v in obj.items() if k != "integrityHash"}
    canon = json.dumps(body, sort_keys=True, ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def verify_attestation(obj, raiz: str, expect_old_id: str, expect_scope: str,
                       now: float | None = None) -> dict:
    """Valida uma atestação. O hash detecta CORRUPÇÃO; não comprova autenticidade nem autorização."""
    if not isinstance(obj, dict):
        return {"valid": False, "problems": ["nao-e-objeto"]}
    problems = []
    for k in ATTESTATION_KEYS:
        if k not in obj:
            problems.append(f"chave-ausente: {k}")
    if problems:
        return {"valid": False, "problems": problems}
    if obj.get("schemaVersion") != SCHEMA_ATTESTATION:
        problems.append(f"schema-incorreto: {obj.get('schemaVersion')}")
    if obj.get("integrityHash") != attestation_digest(obj):
        problems.append("integridade-violada")
    if obj.get("source") not in ATTESTATION_SOURCES:
        problems.append(f"origem-nao-prevista: {obj.get('source')}")
    if obj.get("oldAutomationId") != expect_old_id:
        problems.append("job-antigo-divergente")
    if obj.get("oldAutomationEnabled") is not False:
        problems.append("antiga-nao-registrada-como-desativada")
    if obj.get("oldAutomationRunningAt") not in (None, "", "null"):
        problems.append("antiga-com-execucao-registrada")
    if obj.get("authorizedScope") != expect_scope:
        problems.append("escopo-divergente")
    if obj.get("revokedAtUtc"):
        problems.append("revogada")
    repo = repo_identity(raiz)
    if not repo or obj.get("repositoryIdentity") != repo:
        problems.append("repositorio-divergente")
    if obj.get("stationIdentity") != socket.gethostname():
        problems.append("estacao-divergente")
    obs = parse_utc(str(obj.get("observedAtUtc", "")))
    val = parse_utc(str(obj.get("validUntilUtc", "")))
    now = time.time() if now is None else now
    if obs <= 0 or val <= 0:
        problems.append("datas-invalidas")
    else:
        if now < obs:
            problems.append("observacao-no-futuro")
        if now > val:
            problems.append("expirada")
        if (val - obs) > ATTESTATION_MAX_HOURS * 3600:
            problems.append("validade-acima-do-teto")
    exp = parse_when(obj.get("newAutomationExpiresAtUtc"))
    if exp > 0 and val > exp:
        problems.append("validade-acima-da-expiracao-da-automacao")
    ref = str(obj.get("evidenceReference") or "")
    if not ref or not root_file_exists(raiz, ref):
        problems.append("evidencia-ausente-no-disco")
    return {"valid": not problems, "problems": problems}


def attestation_verdict(raiz: str, path: str, expect_old_id: str, scope: str,
                        root: str | None = None) -> dict:
    """P3: a atestação só é lida se estiver dentro da raiz ou do diretório de estado."""
    if not path:
        return {"valid": False, "problems": ["comprovacao-ausente"], "path": None}
    if not root_file_exists(raiz, path, extra=(root,)):
        return {"valid": False, "problems": ["comprovacao-fora-da-raiz"], "path": path}
    p = path if os.path.isabs(path) else os.path.join(raiz, path.replace("/", os.sep))
    rev_p = os.path.join(os.path.dirname(p), REVOCATION_NAME)
    if os.path.exists(rev_p):
        r = read_json(rev_p)
        return {"valid": False, "problems": ["revogada"], "path": p,
                "revocation": r.get("data") if r.get("ok") else {"ilegivel": r.get("error")}}
    if not os.path.exists(p):
        return {"valid": False, "problems": ["comprovacao-ausente"], "path": p}
    r = read_json(p)
    if not r.get("ok"):
        return {"valid": False, "problems": [f"ilegivel: {r.get('error')}"], "path": p}
    v = verify_attestation(r["data"], raiz, expect_old_id, scope)
    v["path"] = p
    if v["valid"]:
        v["attestationId"] = r["data"].get("attestationId")
        v["validUntilUtc"] = r["data"].get("validUntilUtc")
        v["observedAtUtc"] = r["data"].get("observedAtUtc")
    return v


def cmd_attest_write(a) -> int:
    """Supervisor interativo grava a atestação a partir de uma consulta REAL ao agendador."""
    path = os.path.join(a.root, ATTESTATION_NAME)
    rev_p = os.path.join(a.root, REVOCATION_NAME)
    if os.path.exists(rev_p) and not a.clear_revocation:
        print(json.dumps({"result": "REFUSED", "reason": "revogacao-vigente",
                          "note": "revogue explicitamente com --clear-revocation para reatestar"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    if a.old_automation_enabled:
        print(json.dumps({"result": "REFUSED", "reason": "antiga-observada-ativa",
                          "note": "não é possível atestar desativação de automação ativa"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    if a.old_automation_running_at not in (None, "", "null"):
        print(json.dumps({"result": "REFUSED", "reason": "antiga-com-execucao-ativa"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    if a.source not in ATTESTATION_SOURCES:
        print(json.dumps({"result": "REFUSED", "reason": f"origem-nao-prevista: {a.source}"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    if not a.evidence_ref or not root_file_exists(a.raiz, a.evidence_ref):
        print(json.dumps({"result": "REFUSED", "reason": "evidencia-ausente-no-disco"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    repo = repo_identity(a.raiz)
    if not repo:
        print(json.dumps({"result": "REFUSED", "reason": "repositorio-nao-observavel"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    hours = min(float(a.valid_hours), ATTESTATION_MAX_HOURS)
    if hours <= 0:
        print(json.dumps({"result": "REFUSED", "reason": "validade-invalida"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    obs = utcnow()
    val = datetime.fromtimestamp(time.time() + hours * 3600, tz=timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")
    exp = parse_when(a.new_automation_expires_at)
    if exp > 0 and parse_utc(val) > exp:
        val = datetime.fromtimestamp(exp, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    payload = {
        "schemaVersion": SCHEMA_ATTESTATION,
        "attestationId": a.attestation_id or new_attestation_id(),
        "repositoryIdentity": repo,
        "stationIdentity": socket.gethostname(),
        "workspaceIdentity": a.workspace_id,
        "observedAtUtc": obs,
        "validUntilUtc": val,
        "supervisorIdentity": {"sessionId": a.supervisor_session_id, "host": socket.gethostname(),
                               "role": "supervisor-interativo"},
        "source": a.source,
        "oldAutomationId": a.old_automation_id,
        "oldAutomationEnabled": False,
        "oldAutomationRunningAt": None,
        "oldAutomationNextRunAt": a.old_automation_next_run_at or None,
        "oldAutomationRevision": a.old_automation_revision,
        "newAutomationId": a.new_automation_id,
        "authorizedScope": a.authorized_scope,
        "evidenceReference": a.evidence_ref,
        "newAutomationExpiresAtUtc": a.new_automation_expires_at or None,
        "validityHours": round(hours, 3),
        "integrityNote": "sha256 do corpo canônico: detecta corrupção; não é assinatura digital",
    }
    payload["integrityHash"] = attestation_digest(payload)
    if a.clear_revocation and os.path.exists(rev_p):
        os.unlink(rev_p)
    res = atomic_write(path, json.dumps(payload, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
    back = read_json(path)
    v = verify_attestation(back.get("data", {}), a.raiz, a.old_automation_id, a.authorized_scope)
    print(json.dumps({"result": "WRITTEN" if v["valid"] else "VERIFY_FAILED", "write": res,
                      "path": path, "attestationId": payload["attestationId"],
                      "validUntilUtc": val, "selfCheck": v}, ensure_ascii=False, indent=2))
    return EXIT_OK if v["valid"] else EXIT_REFUSED


def cmd_attest_verify(a) -> int:
    v = attestation_verdict(a.raiz, a.attestation, a.old_automation_id, a.attestation_scope,
                            root=a.root)
    print(json.dumps({"result": "VALID" if v["valid"] else "INVALID", **v},
                     ensure_ascii=False, indent=2))
    return EXIT_OK if v["valid"] else EXIT_REFUSED


def cmd_attest_revoke(a) -> int:
    path = os.path.join(a.root, ATTESTATION_NAME)
    rev_p = os.path.join(a.root, REVOCATION_NAME)
    cur = read_json(path)
    payload = {
        "schemaVersion": SCHEMA_REVOCATION,
        "revokedAtUtc": utcnow(),
        "reason": a.reason,
        "by": {"sessionId": a.by_session_id, "host": socket.gethostname()},
        "attestationId": (cur.get("data") or {}).get("attestationId") if cur.get("ok") else None,
        "note": "a atestação não é apagada; a revogação bloqueia seu uso",
    }
    res = atomic_write(rev_p, json.dumps(payload, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
    print(json.dumps({"result": "REVOKED", "write": res, "attestationKept": os.path.exists(path)},
                     ensure_ascii=False, indent=2))
    return EXIT_OK


def cmd_domain_check(a) -> int:
    """Verificação de compatibilidade com o domínio de execução anterior (ETAPA G)."""
    signals = []
    for rel, label in (a.legacy_locks or OLD_LOCKS):
        p = os.path.join(a.raiz, rel.replace("/", os.sep))
        if ".." in rel.replace("\\", "/").split("/"):
            signals.append({"kind": "lock", "path": p, "label": label,
                            "blocking": True,
                            "note": "referencia de trava legada com traversal"})
            continue
        if os.path.exists(p):
            st = os.stat(p)
            age_min = round((time.time() - st.st_mtime) / 60.0, 1)
            signals.append({"kind": "lock", "path": p, "label": label, "ageMin": age_min,
                            "blocking": rel.endswith("RUN.lock") and age_min < 90})
    if a.old_job_observed_enabled:
        signals.append({"kind": "job", "label": "automação antiga observada como ATIVA",
                        "blocking": True})
    elif not a.old_job_disabled:
        if a.attestation:
            verdict = attestation_verdict(a.raiz, a.attestation, a.old_automation_id,
                                          a.attestation_scope, root=a.root)
            if verdict["valid"]:
                signals.append({"kind": "attestation",
                                "label": "comprovação do supervisor aceita (histórica, revalidável)",
                                "blocking": False, "path": verdict.get("path"),
                                "attestationId": verdict.get("attestationId"),
                                "observedAtUtc": verdict.get("observedAtUtc"),
                                "validUntilUtc": verdict.get("validUntilUtc")})
            else:
                signals.append({"kind": "job",
                                "label": "automação antiga não confirmada como desativada",
                                "blocking": True, "attestationProblems": verdict["problems"],
                                "attestationPath": verdict.get("path")})
        else:
            signals.append({"kind": "job", "label": "automação antiga não confirmada como desativada",
                            "blocking": True})
    if a.studio_port_listening:
        signals.append({"kind": "port", "label": "porta do Studio em escuta", "blocking": True})
    if a.active_execution_sessions:
        signals.append({"kind": "session", "label": "sessões de execução ativas",
                        "ids": a.active_execution_sessions, "blocking": True})
    blocking = [s for s in signals if s.get("blocking")]
    print(json.dumps({"result": "BLOCKED" if blocking else "CLEAR",
                      "signals": signals, "blockingCount": len(blocking)},
                     ensure_ascii=False, indent=2))
    return EXIT_REFUSED if blocking else EXIT_OK


def cmd_gate_check(a) -> int:
    """Pré-verificação do executor (ETAPA F): com circuito OPEN, suspender logicamente o trabalho."""
    data = load_blockers(a.root)
    circuit = data.get("circuit", {})
    if circuit.get("state") == "OPEN":
        print(json.dumps({
            "result": "LOGICAL_SUSPENSION",
            "circuit": circuit,
            "instructions": [
                "nenhuma tarefa nova; nenhuma implementação; nenhum teste pesado",
                "registrar o bloqueio e encerrar o run",
                "solicitar ao supervisor a PAUSA REAL do agendamento (isto NÃO é desativação)",
            ],
            "realDeactivation": False,
        }, ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    out = {"result": "CLEAR", "circuit": circuit, "realDeactivation": False}
    if a.attestation:
        out["attestation"] = attestation_verdict(a.raiz, a.attestation, a.old_automation_id,
                                                 a.attestation_scope, root=a.root)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return EXIT_OK



# ------------------------------------------------------------- checkpoint (H)


STATE_KEYS = ("schema", "updatedAtUtc", "ownerSessionId", "ownerRunId", "branch", "head",
              "worktree", "taskId", "attemptId", "outcome", "changedFiles", "testsRun",
              "evidence", "partialWork", "nextEligible", "lockReleased")


def validate_state(obj: dict) -> list[str]:
    problems = []
    if not isinstance(obj, dict):
        return ["estado: nao-e-objeto"]
    for k in STATE_KEYS:
        if k not in obj:
            problems.append(f"chave-ausente: {k}")
    if obj.get("schema") != SCHEMA_STATE:
        problems.append(f"schema-incorreto: {obj.get('schema')}")
    if obj.get("outcome") not in (None, "completed", "blocked", "failed", "none", "noop"):
        problems.append(f"outcome-invalido: {obj.get('outcome')}")
    for k in ("changedFiles", "testsRun", "evidence"):
        if k in obj and not isinstance(obj[k], list):
            problems.append(f"{k}-deveria-ser-lista")
    return problems


def cmd_state_write(a) -> int:
    path = os.path.join(a.root, "CURRENT-STATE.json")
    try:
        payload = json.loads(a.json) if a.json else json.load(sys.stdin)
    except Exception as exc:
        print(json.dumps({"result": "ERROR", "error": f"entrada-invalida: {exc}"}))
        return EXIT_ERROR
    payload.setdefault("schema", SCHEMA_STATE)
    payload["updatedAtUtc"] = utcnow()
    problems = validate_state(payload)
    if problems:
        print(json.dumps({"result": "REFUSED", "problems": problems,
                          "note": "arquivo anterior permanece intacto"}, ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    ownership = {"verified": False, "lockRoot": a.lock_root}
    if a.lock_root:
        cur = read_lock(a.lock_root)
        f = cur.get("fields") or {}
        ok = bool(cur.get("present")) and f.get("sessionId") == payload.get("ownerSessionId") \
            and f.get("runId") == payload.get("ownerRunId")
        if not ok:
            print(json.dumps({"result": "REFUSED", "reason": "sem-posse-da-trava",
                              "payloadOwner": {"sessionId": payload.get("ownerSessionId"),
                                               "runId": payload.get("ownerRunId")},
                              "lock": cur, "note": "arquivo anterior permanece intacto"},
                             ensure_ascii=False, indent=2))
            return EXIT_REFUSED
        ownership = {"verified": True, "lockRoot": a.lock_root}
    res = atomic_write(path, json.dumps(payload, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
    # sanidade pós-escrita
    back = read_json(path)
    ok = back.get("ok") and not validate_state(back.get("data", {}))
    print(json.dumps({"result": "WRITTEN" if ok else "VERIFY_FAILED", "write": res,
                      "ownership": ownership,
                      "revalidated": bool(ok), "sha256": sha256_file(path)},
                     ensure_ascii=False, indent=2))
    return EXIT_OK if ok else EXIT_REFUSED


def cmd_state_read(a) -> int:
    path = os.path.join(a.root, "CURRENT-STATE.json")
    r = read_json(path)
    if r.get("ok"):
        problems = validate_state(r["data"])
        if not problems:
            print(json.dumps({"result": "VALID", "source": "current", "data": r["data"]},
                             ensure_ascii=False, indent=2))
            return EXIT_OK
        quarantined = quarantine(a.root, "CURRENT-STATE.json")
        print(json.dumps({"result": "INVALID", "problems": problems, "quarantined": quarantined},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    if r.get("error") in ("malformed-json", "malformed-encoding", "unreadable"):
        quarantined = quarantine(a.root, "CURRENT-STATE.json")
        prev = read_json(path + ".prev")
        if prev.get("ok") and not validate_state(prev["data"]):
            print(json.dumps({"result": "RECOVERED_FROM_PREV", "corrupted": r["error"],
                              "quarantined": quarantined, "data": prev["data"]},
                             ensure_ascii=False, indent=2))
            return EXIT_OK
        print(json.dumps({"result": "UNRECOVERABLE", "corrupted": r["error"],
                          "quarantined": quarantined, "prev": prev.get("error", "absent-or-invalid")},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    print(json.dumps({"result": "NO_STATE", "note": "primeira execução: criar estado inicial"},
                     ensure_ascii=False, indent=2))
    return EXIT_REFUSED


# ---------------------------------------------------------------- backlog (F)


def validate_backlog(obj: dict) -> dict:
    problems: list[str] = []
    if not isinstance(obj, dict) or not isinstance(obj.get("items"), list):
        return {"ok": False, "problems": ["backlog: sem lista 'items'"]}
    if obj.get("schema") != SCHEMA_BACKLOG:
        problems.append(f"schema-incorreto: {obj.get('schema')}")
    ids = [it.get("id") for it in obj["items"]]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problems.append("ids-duplicados: " + ",".join(map(str, dup)))
    known = set(ids)
    for it in obj["items"]:
        iid = it.get("id", "?")
        for k in ("id", "title", "priority", "status", "acceptanceCriteria", "authorization"):
            if k not in it:
                problems.append(f"{iid}: campo-ausente {k}")
        for d in it.get("dependencies", []) or []:
            if d not in known:
                problems.append(f"{iid}: dependencia-inexistente {d}")
        if not it.get("acceptanceCriteria"):
            problems.append(f"{iid}: sem-criterio-de-aceite")
        if it.get("status") not in STATUSES:
            problems.append(f"{iid}: status-invalido {it.get('status')}")
    # ciclos (DFS com cores)
    g = {it.get("id"): [d for d in (it.get("dependencies") or []) if d in known] for it in obj["items"]}
    WHITE, GREY, BLACK = 0, 1, 2
    color = {k: WHITE for k in g}
    cycles: list[str] = []

    def walk(n, stack):
        color[n] = GREY
        for m in g.get(n, []):
            if color.get(m) == GREY:
                cycles.append(" -> ".join(stack + [n, m]))
            elif color.get(m) == WHITE:
                walk(m, stack + [n])
        color[n] = BLACK

    for n in list(g):
        if color[n] == WHITE:
            walk(n, [])
    if cycles:
        problems.append("dependencia-circular: " + " | ".join(sorted(set(cycles))))
    return {"ok": not problems, "problems": problems, "counts": status_counts(obj)}


def status_counts(obj: dict) -> dict:
    c: dict[str, int] = {}
    for it in obj.get("items", []):
        c[it.get("status", "?")] = c.get(it.get("status", "?"), 0) + 1
    return c


def cmd_backlog_validate(a) -> int:
    r = read_json(a.file)
    if not r.get("ok"):
        print(json.dumps({"result": "INVALID", "error": r.get("error")}, ensure_ascii=False))
        return EXIT_REFUSED
    v = validate_backlog(r["data"])
    print(json.dumps({"result": "VALID" if v["ok"] else "INVALID", **v}, ensure_ascii=False, indent=2))
    return EXIT_OK if v["ok"] else EXIT_REFUSED


def cmd_backlog_next(a) -> int:
    r = read_json(a.file)
    if not r.get("ok"):
        print(json.dumps({"result": "ERROR", "error": r.get("error")}, ensure_ascii=False))
        return EXIT_ERROR
    bl = r["data"]
    v = validate_backlog(bl)
    if not v["ok"]:
        print(json.dumps({"result": "BLOCKED", "reason": "backlog-invalido",
                          "problems": v["problems"]}, ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    by_id = {it["id"]: it for it in bl["items"]}
    eligible = []
    for it in bl["items"]:
        # `partial` é retomável: trabalho existe mas não foi validado — é justamente o caso da fila herdada
        if it["status"] not in ("ready", "pending", "partial"):
            continue
        deps_ok = all(by_id[d]["status"] == "completed" for d in it.get("dependencies", []) or [])
        if not deps_ok:
            continue
        if it.get("authorization") not in AUTH_OK:
            continue
        if any(b.get("taskId") == it["id"] for b in blockers_open(a.root)):
            continue  # item com bloqueador aberto fica inelegível até o circuito fechar
        eligible.append(it)
    order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    seq = bl.get("sequence", {}) or {}
    eligible.sort(key=lambda it: (order.get(it.get("priority"), 9), seq.get(it["id"], 999), it["id"]))
    # Suspensão lógica (ETAPA F): com o circuito aberto NENHUMA tarefa é eleita. A lista de
    # elegíveis continua no JSON apenas como diagnóstico para o titular — não é autorização.
    circuit = load_blockers(a.root).get("circuit", {})
    if a.circuit_open or circuit.get("state") == "OPEN":
        print(json.dumps({"result": "CIRCUIT_OPEN", "circuit": circuit,
                          "note": "suspensão lógica: nenhuma tarefa nova; o run deve encerrar",
                          "eligible": [e["id"] for e in eligible],
                          "eligibleIsDiagnosticOnly": True,
                          "realDeactivation": False}, ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    if not eligible:
        print(json.dumps({"result": "NO_ELIGIBLE_WORK", "counts": v["counts"]}, ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    nxt = eligible[0]
    print(json.dumps({"result": "SELECTED", "id": nxt["id"], "title": nxt.get("title"),
                      "priority": nxt.get("priority"), "eligibleCount": len(eligible),
                      "eligible": [e["id"] for e in eligible]}, ensure_ascii=False, indent=2))
    return EXIT_OK


def cmd_backlog_transition(a) -> int:
    r = read_json(a.file)
    if not r.get("ok"):
        print(json.dumps({"result": "ERROR", "error": r.get("error")}, ensure_ascii=False))
        return EXIT_ERROR
    bl = r["data"]
    it = next((x for x in bl["items"] if x.get("id") == a.task_id), None)
    if it is None:
        print(json.dumps({"result": "NOT_FOUND", "taskId": a.task_id}, ensure_ascii=False))
        return EXIT_REFUSED
    src, dst = it["status"], a.to
    if dst not in TRANSITIONS.get(src, set()):
        print(json.dumps({"result": "REFUSED", "from": src, "to": dst,
                          "allowed": sorted(TRANSITIONS.get(src, set())),
                          "reason": "transicao-nao-permitida"}, ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    if dst == "completed":
        if not it.get("evidence"):
            print(json.dumps({"result": "REFUSED", "reason": "completed-exige-evidencia"},
                             ensure_ascii=False))
            return EXIT_REFUSED
        missing = [p for p in it.get("evidence", [])
                   if not root_file_exists(a.raiz, p, extra=(a.root,))]
        if missing and not a.allow_missing_paths:
            print(json.dumps({"result": "REFUSED", "reason": "evidencia-ausente-no-disco",
                              "missing": missing}, ensure_ascii=False, indent=2))
            return EXIT_REFUSED
    it["status"] = dst
    it["lastUpdatedUtc"] = utcnow()
    if a.note:
        it["blocker"] = None if dst != "blocked" else {"reason": a.note, "at": utcnow()}
    it.setdefault("attempts", []).append({"at": utcnow(), "to": dst, "by": a.session_id or "cli"})
    atomic_write(a.file, json.dumps(bl, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
    print(json.dumps({"result": "TRANSITIONED", "id": a.task_id, "from": src, "to": dst},
                     ensure_ascii=False, indent=2))
    return EXIT_OK


# ------------------------------------------------------- circuit breaker (I)


def fingerprint(cat: str, task: str, cause: str, dep: str, state: str, evidence: str) -> str:
    """Digerida só a partir de dados estáveis: sem timestamp, sem mensagem livre."""
    canon = json.dumps({"category": cat, "taskId": task, "cause": cause, "blockingDep": dep,
                        "relevantState": state, "evidenceClass": evidence},
                       sort_keys=True, ensure_ascii=True)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()[:16]


def load_blockers(root: str) -> dict:
    path = os.path.join(root, "BLOCKERS.json")
    r = read_json(path)
    if r.get("ok") and isinstance(r["data"], dict):
        data = r["data"]
        data.setdefault("schema", SCHEMA_BLOCKERS)
        data.setdefault("events", [])
        data.setdefault("blockers", {})
        data.setdefault("circuit", {"state": "CLOSED", "opens": 0})
        return data
    return {"schema": SCHEMA_BLOCKERS, "events": [], "blockers": {},
            "circuit": {"state": "CLOSED", "opens": 0}}


def blockers_from(data: dict) -> list:
    return [x for x in data.get("blockers", {}).values() if x.get("state") == "open"]


def blockers_open(root: str) -> list:
    return blockers_from(load_blockers(root))


def cmd_breaker_record(a) -> int:
    """Janela de estagnação = bloqueios desde a última resolução daquela tarefa.

    A contagem NÃO reinicia por caminho de log diferente: um novo `runs/<UTC>-*.md` é
    consequência de mais uma tentativa, não evidência de resolução. Só `success` (fase
    realmente avançou) ou `breaker-close` com evidência reabrem a elegibilidade. Assim,
    alternar causas distintas não evita o circuito (limitação do "consecutivo" literal).
    """
    fp = fingerprint(a.category, a.task_id, a.cause, a.blocking_dep or "none",
                    a.relevant_state, a.evidence_class)
    path = os.path.join(a.root, "BLOCKERS.json")
    data = load_blockers(a.root)
    events = data["events"]
    if a.outcome == "success":
        events.append({"kind": "success", "taskId": a.task_id, "at": utcnow(),
                       "note": a.note or ""})
        # tarefa avançou de fato: os bloqueios abertos dela deixam de travar a seleção
        closed = []
        for fpk, blk in data["blockers"].items():
            if blk.get("taskId") == a.task_id and blk.get("state") == "open":
                blk["state"] = "closed"
                blk["closedAtUtc"] = utcnow()
                blk["closureKind"] = "success-registrado"
                closed.append(fpk)
        if closed and not blockers_from(data):
            data["circuit"]["state"] = "CLOSED"
            data["circuit"]["closedAtUtc"] = utcnow()
        atomic_write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
        print(json.dumps({"result": "SUCCESS_RECORDED", "taskId": a.task_id,
                          "blockersClosed": closed, "circuit": data["circuit"]},
                         ensure_ascii=False, indent=2))
        return EXIT_OK
    events.append({"kind": "blocked", "fingerprint": fp, "taskId": a.task_id,
                   "category": a.category, "cause": a.cause,
                   "blockingDep": a.blocking_dep or "none",
                   "relevantState": a.relevant_state, "evidenceClass": a.evidence_class,
                   "evidenceRef": a.evidence_ref or "none", "at": utcnow()})
    # janela: ignorar tudo anterior à última resolução desta tarefa
    start = 0
    for i, e in enumerate(events):
        if e.get("kind") in ("success", "closure") and e.get("taskId") in (a.task_id, "*"):
            start = i + 1
    window = events[start:]
    same = [e for e in window if e.get("fingerprint") == fp and e.get("kind") == "blocked"]
    blocked_total = [e for e in window if e.get("kind") == "blocked"]
    agg = data["blockers"].get(fp, {
        "fingerprint": fp, "taskId": a.task_id, "category": a.category, "cause": a.cause,
        "blockingDep": a.blocking_dep or "none", "relevantState": a.relevant_state,
        "evidenceClass": a.evidence_class, "firstSeenUtc": utcnow(), "state": "open",
        "evidenceRefs": []})
    agg["consecutive"] = len(same)
    agg["state"] = "open"
    agg["blockedSinceResolution"] = len(blocked_total)
    agg["lastSeenUtc"] = utcnow()
    if a.evidence_ref:
        agg["evidenceRefs"] = (agg.get("evidenceRefs") or []) + [a.evidence_ref]
    data["blockers"][fp] = agg
    circuit = data["circuit"]
    if getattr(a, "classification", "tecnica") == "prevista":
        # Expiração prevista de atestação é condição conhecida do plano de supervisão, não
        # falha técnica repetitiva. Continua fail-closed: o bloqueio fica ABERTO (exclui o
        # item da seleção) e o comando devolve recusa; apenas o limiar do circuito é
        # preservado para não confundir vencimento programado com estagnação.
        agg["classification"] = "prevista"
        agg["consecutive"] = 0
        circuit["plannedExpiry"] = {"fingerprint": fp, "taskId": a.task_id,
                                    "cause": a.cause, "at": utcnow()}
        atomic_write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
        print(json.dumps({"result": "PLANNED_EXPIRY_RECORDED", "fingerprint": fp,
                          "blockerState": "open", "circuit": circuit,
                          "note": "expiracao prevista registrada sem abrir o circuito; renovacao compete ao supervisor interativo"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    if agg["consecutive"] >= a.threshold:
        if circuit.get("state") != "OPEN":
            circuit.update({"state": "OPEN", "opens": circuit.get("opens", 0) + 1,
                            "fingerprint": fp, "openedAtUtc": utcnow(),
                            "requiredAction": a.required_action or "decisao-do-titular"})
        result = "CIRCUIT_OPEN"
    else:
        result = "BLOCK_RECORDED"
    atomic_write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
    print(json.dumps({"result": result, "fingerprint": fp, "threshold": a.threshold,
                      "consecutive": agg["consecutive"],
                      "blockedSinceResolution": agg["blockedSinceResolution"],
                      "circuit": circuit}, ensure_ascii=False, indent=2))
    return EXIT_OK if result == "BLOCK_RECORDED" else EXIT_REFUSED


def cmd_breaker_status(a) -> int:
    data = load_blockers(a.root)
    print(json.dumps({"result": data.get("circuit", {}).get("state", "CLOSED"),
                      "circuit": data.get("circuit"), "openBlockers": blockers_open(a.root)},
                     ensure_ascii=False, indent=2))
    return EXIT_OK


def cmd_breaker_close(a) -> int:
    """Retomada só com evidência objetiva de resolução: a evidência tem de existir no disco."""
    path = os.path.join(a.root, "BLOCKERS.json")
    data = load_blockers(a.root)
    open_items = [x for x in data["blockers"].values() if x.get("state") == "open"]
    if a.task_id:
        open_items = [x for x in open_items if x.get("taskId") == a.task_id]
    if not open_items:
        print(json.dumps({"result": "NOTHING_OPEN", "circuit": data["circuit"]},
                         ensure_ascii=False, indent=2))
        return EXIT_OK
    if not a.evidence_path:
        print(json.dumps({"result": "REFUSED", "reason": "closure-exige-evidencia-obj"},
                         ensure_ascii=False))
        return EXIT_REFUSED
    missing = [p for p in a.evidence_path if not root_file_exists(a.raiz, p, extra=(a.root,))]
    if missing:
        print(json.dumps({"result": "REFUSED", "reason": "evidencia-de-resolucao-ausente",
                          "missing": missing}, ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    scope = a.task_id or "*"
    for x in open_items:
        x["state"] = "closed"
        x["closedAtUtc"] = utcnow()
        x["closureEvidence"] = a.evidence_path
    data["events"].append({"kind": "closure", "taskId": scope, "at": utcnow(),
                           "evidence": a.evidence_path})
    data["circuit"]["state"] = "CLOSED"
    data["circuit"]["closedAtUtc"] = utcnow()
    data["circuit"]["closeEvidence"] = a.evidence_path
    atomic_write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n", keep_prev=True)
    print(json.dumps({"result": "CIRCUIT_CLOSED", "scope": scope, "evidence": a.evidence_path,
                      "circuit": data["circuit"],
                      "remainingOpenBlockers": [x.get("fingerprint") for x in blockers_from(data)],
                      "note": "bloqueios de outras tarefas permanecem abertos e seguem excluindo seus itens; "
                              "o circuito reabre no próximo bloqueio igual (limiar 2)"},
                     ensure_ascii=False, indent=2))
    return EXIT_OK


# ------------------------------------------------------------ histórico (H)


def measured_snapshot(root: str) -> dict:
    """O que o mecanismo MEDE agora. Nada aqui vem da declaração do autor.

    `BLOCKERS.json` ausente não é circuito fechado: é estado ainda desconhecido. `load_blockers`
    devolve `CLOSED` por omissão justamente para não travar quem só quer ler; aqui a ausência
    do arquivo é preservada como desconhecimento.

    O mesmo vale para um arquivo ilegível, para um JSON sem a chave `circuit` e para um
    `circuit.state` fora do enum. Medir `CLOSED` a partir de qualquer um deles gravaria no
    histórico um fato que o mecanismo não mediu, e recusar `CIRCUIT_OPEN` por "contradição"
    seria recusar com base numa medição inventada.
    """
    path = os.path.join(root, "BLOCKERS.json")
    if not os.path.exists(path):
        circuit = {"state": CIRCUIT_DESCONHECIDO, "source": "ausente"}
    else:
        r = read_json(path)
        if not isinstance(r.get("data"), dict):
            circuit = {"state": CIRCUIT_DESCONHECIDO, "source": "corrompido"}
        else:
            circ = r["data"].get("circuit")
            if not isinstance(circ, dict):
                circuit = {"state": CIRCUIT_DESCONHECIDO, "source": "sem-circuit"}
            else:
                state = circ.get("state")
                if not isinstance(state, str) or state not in CIRCUIT_STATES:
                    circuit = {"state": CIRCUIT_DESCONHECIDO, "source": "estado-fora-do-enum",
                               "registrado": state}
                else:
                    circuit = {"state": state, "source": "BLOCKERS.json"}
    lock = read_lock(root)
    return {"circuit": circuit, "lock": {"present": bool(lock.get("present"))}}


def state_distinction(rec: dict, measured: dict) -> dict:
    """Quatro coisas que não podem ser confundidas no fechamento de um run.

    `confirmacaoPosterior` é sempre `False`: no instante do append o mecanismo não pode saber
    o que ainda não aconteceu, e gravá-la como realizada foi exatamente o defeito Q06-F01.
    """
    declared = rec.get("lockReleased")
    return {
        "intencaoDeLiberacao": declared if isinstance(declared, bool) else None,
        "liberacaoEfetiva": not measured["lock"]["present"],
        "confirmacaoPosterior": False,
        "estadoAindaDesconhecido": measured["circuit"]["state"] == CIRCUIT_DESCONHECIDO,
    }


def confront_declared(rec: dict, measured: dict):
    """Devolve a contradição encontrada, ou `None` quando a declaração é sustentável.

    Só recusa o que a medição CONTRADIZ. O que a medição não alcança (circuito desconhecido)
    não vira recusa nem vira prova: vira `declaredUnverified`.
    """
    if rec.get("result") == "CIRCUIT_OPEN":
        state = measured["circuit"]["state"]
        if state not in ("OPEN", CIRCUIT_DESCONHECIDO):
            return {"reason": REASON_CIRCUITO_MEDIDO,
                    "contradiction": {"claim": "result", "declared": "CIRCUIT_OPEN",
                                      "measured": measured["circuit"]}}
    declared = rec.get("lockReleased")
    if isinstance(declared, bool):
        present = measured["lock"]["present"]
        if declared == present:
            return {"reason": REASON_TRAVA_MEDIDA,
                    "contradiction": {"claim": "lockReleased", "declared": declared,
                                      "measured": measured["lock"]}}
    return None


def declared_unverified(rec: dict, measured: dict) -> list:
    """Afirmações autorais que o mecanismo não conseguiu confrontar neste instante."""
    unverified = []
    if rec.get("result") == "CIRCUIT_OPEN" and \
            measured["circuit"]["state"] == CIRCUIT_DESCONHECIDO:
        unverified.append("circuit")
    return unverified


def measured_payload(rec: dict, measured: dict) -> dict:
    out = dict(measured)
    out["distincao"] = state_distinction(rec, measured)
    out["measuredAtUtc"] = utcnow()
    return out


def cmd_history_append(a) -> int:
    try:
        rec = json.loads(a.json) if a.json else json.load(sys.stdin)
    except Exception as exc:
        print(json.dumps({"result": "ERROR", "error": f"entrada-invalida: {exc}"}))
        return EXIT_ERROR
    verdict = validate_history_event(rec, a.raiz, a.root)
    if verdict["problems"]:
        print(json.dumps({"result": "REFUSED", "reasons": verdict["problems"],
                          "missingEvidence": verdict.get("missing") or [],
                          "allowedResults": verdict.get("allowedResults", list(HISTORY_RESULTS)),
                          "contract": SCHEMA_HISTORY,
                          "note": "nenhuma linha anexada; histórico anterior intacto"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    rows, _ = history_rows(a.root)
    for r in rows:
        if isinstance(r, dict) and r.get("eventId") == rec.get("eventId"):
            if author_view(r) == author_view(rec):
                print(json.dumps({"result": "DUPLICATE_IGNORED", "eventId": rec["eventId"],
                                  "note": "mesmo evento já registrado; fechamento pode ser refeito "
                                          "sem duplicar a linha"}, ensure_ascii=False, indent=2))
                return EXIT_OK
            print(json.dumps({"result": "REFUSED", "reason": "evento-duplicado-divergente",
                              "eventId": rec["eventId"],
                              "note": "o eventId já existe com payload diferente; reescrever o "
                                      "evento de um run encerrado é proibido (§E.3)"},
                             ensure_ascii=False, indent=2))
            return EXIT_REFUSED
    # A idempotência vem primeiro: refazer o fechamento de um evento já registrado não pode
    # depender do estado medido agora. Só evento NOVO é confrontado com a medição.
    measured = measured_snapshot(a.root)
    clash = confront_declared(rec, measured)
    if clash:
        print(json.dumps({"result": "REFUSED", "reason": clash["reason"],
                          "contradiction": clash["contradiction"],
                          "measuredState": measured_payload(rec, measured),
                          "distincao": state_distinction(rec, measured),
                          "note": "nenhuma linha anexada; histórico anterior intacto; a "
                                  "declaração autoral contradiz o estado medido pelo mecanismo"},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    rec["contract"] = SCHEMA_HISTORY
    rec["evidenceSha256"] = verdict["evidenceSha256"]
    rec["measuredState"] = measured_payload(rec, measured)
    rec["declaredUnverified"] = declared_unverified(rec, measured)
    rec["appendedAtUtc"] = utcnow()
    path = os.path.join(a.root, "RUN-HISTORY.jsonl")
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    _, bad = history_rows(a.root)
    print(json.dumps({"result": "APPENDED", "records": len(rows) + 1, "eventId": rec["eventId"],
                      "contract": SCHEMA_HISTORY, "evidenceSha256": rec["evidenceSha256"],
                      "measuredState": rec["measuredState"],
                      "declaredUnverified": rec["declaredUnverified"],
                      "distincao": rec["measuredState"]["distincao"],
                      "malformedLines": bad, "path": path}, ensure_ascii=False, indent=2))
    return EXIT_OK


def author_view(rec) -> str:
    """Payload autoral, sem os campos que o mecanismo acrescenta no append."""
    d = {k: v for k, v in (rec or {}).items() if k not in MECHANISM_FIELDS}
    return json.dumps(d, ensure_ascii=False, sort_keys=True)


def evidence_full_path(raiz: str, state_root: str, ref: str) -> str:
    slashed = str(ref).replace("\\", "/")
    if os.path.isabs(ref) or slashed.startswith(("/", "//")) or len(slashed) > 1 and slashed[1] == ":":
        return slashed
    for base in (raiz, state_root):
        p = os.path.join(base, slashed.replace("/", os.sep))
        if os.path.exists(p):
            return p
    return os.path.join(raiz, slashed.replace("/", os.sep))


def cmd_history_verify(a) -> int:
    """Confronta os hashes capturados no append contra o disco agora (§E.4)."""
    rows, bad = history_rows(a.root)
    divergent, absent, unverifiable = [], [], []
    checked = 0
    for i, r in enumerate(rows):
        if not isinstance(r, dict):
            continue
        if r.get("schemaVersion") != 2:
            continue
        stored = r.get("evidenceSha256") or {}
        if not stored:
            unverifiable.append({"index": i, "eventId": r.get("eventId"),
                                 "motivo": "hash-nao-capturado-no-append"})
            continue
        for ref, want in stored.items():
            checked += 1
            full = evidence_full_path(a.raiz, a.root, ref)
            if not os.path.exists(full):
                absent.append({"index": i, "eventId": r.get("eventId"), "evidence": ref})
                continue
            got = sha256_file(full)
            if got != want:
                divergent.append({"index": i, "eventId": r.get("eventId"), "evidence": ref,
                                  "registrado": want[:12], "atual": got[:12]})
    out = {"result": "OK", "comparados": checked, "divergentes": divergent, "ausentes": absent,
           "naoVerificaveis": unverifiable, "malformedLines": bad,
           "note": "hash medido agora é diferente de hash registrado no instante da execução (§E.3)"}
    code = EXIT_OK
    if divergent or absent:
        out["result"] = "EVIDENCE_DIVERGENT"
        code = EXIT_REFUSED
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return code


def cmd_closure_status(a) -> int:
    """Nomeia o estágio do fechamento para que um run interrompido seja recuperável (§E.5)."""
    lock = read_lock(a.root)
    st = read_json(os.path.join(a.root, "CURRENT-STATE.json"))
    rows, bad = history_rows(a.root)
    last = rows[-1] if rows else None
    last_final = isinstance(last, dict) and last.get("eventType") == "final"
    holder = (lock.get("fields") or {}) if lock.get("present") else {}
    state_owner = (st.get("data") or {}) if st.get("ok") else {}
    unverified = last.get("declaredUnverified") if isinstance(last, dict) else None
    unverified = unverified if isinstance(unverified, list) else []
    out = {"lockPresent": bool(lock.get("present")),
           "holder": {"sessionId": holder.get("sessionId"), "runId": holder.get("runId")},
           "stateWritten": bool(st.get("ok")),
           "finalEvent": last_final,
           "declaredUnverified": unverified,
           "naoConfrontado": bool(unverified),
           "lastEvent": {"eventId": (last or {}).get("eventId") if isinstance(last, dict) else None,
                         "runId": (last or {}).get("runId") if isinstance(last, dict) else None,
                         "result": (last or {}).get("result") if isinstance(last, dict) else None},
           "malformedLines": bad}
    # Trava ausente com estado que ainda afirma posse: o carimbo de liberação nunca foi aplicado.
    # Só é sinalizado sem trava; com a trava presente, `lockReleased: false` é o estado normal.
    out["estadoSemCarimbo"] = bool(st.get("ok")) and not lock.get("present") \
        and state_owner.get("lockReleased") is not True
    if not lock.get("present"):
        out["result"] = "CLOSED" if last_final else "NO_LOCK"
        out["pending"] = ["carimbo-de-liberacao"] if out["estadoSemCarimbo"] else []
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return EXIT_OK
    if last_final and (not state_owner or (last or {}).get("runId") == state_owner.get("ownerRunId")):
        out["result"] = "AWAITING_LOCK_RELEASE"
        out["pending"] = ["lock-release"]
    elif last_final:
        # O evento final existe; o que não bate é o dono do estado. Pedir o evento de novo seria
        # afirmar que ele falta, e ele não falta.
        out["result"] = "PARTIAL_CLOSURE"
        out["stage"] = "estado-de-outro-run"
        out["pending"] = ["lock-release"]
    elif st.get("ok"):
        out["result"] = "PARTIAL_CLOSURE"
        out["stage"] = "estado-escrito-sem-evento-final"
        out["pending"] = ["evento-final-no-historico", "lock-release"]
    else:
        out["result"] = "IN_PROGRESS"
        out["pending"] = ["checkpoint-de-estado", "evento-final-no-historico", "lock-release"]
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return EXIT_OK


def cmd_root_audit(a) -> int:
    nested = nested_operational_root(a.root)
    out = {"result": "REFUSED" if nested else "OK",
           "raiz": a.raiz, "raizSource": getattr(a, "raizSource", None),
           "root": os.path.realpath(a.root).replace("\\", "/"),
           "cwd": os.getcwd().replace("\\", "/"),
           "nestedOperationalTree": nested,
           "rootCreated": os.path.isdir(a.root),
           "lockPresent": bool(read_lock(a.root).get("present")),
           "controlPlane": getattr(a, "control_plane_path", None)}
    if nested:
        out.update(nested_root_report(a.root))
        out["nestedOperationalTree"] = True
        out["note"] = "root-audit não cria nem recusa em silêncio: reporta a assinatura e a sugestão"
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return EXIT_REFUSED if nested else EXIT_OK


def _json_bad(line: str) -> bool:
    try:
        json.loads(line)
        return False
    except Exception:
        return True


def cmd_history_read(a) -> int:
    path = os.path.join(a.root, "RUN-HISTORY.jsonl")
    if not os.path.exists(path):
        print(json.dumps({"result": "NO_HISTORY", "records": []}, ensure_ascii=False))
        return EXIT_OK
    if getattr(a, "contract", False):
        rows, bad = history_rows(a.root)
        classified = [classify_history_row(r) for r in rows if isinstance(r, dict)]
        legacy = sum(1 for c in classified if c["contract"] == "legacy")
        nao_confrontadas = sum(1 for c in classified if c.get("declaredUnverified"))
        print(json.dumps({"result": "OK", "total": len(classified), "malformedLines": bad,
                          "legacyRows": legacy, "contractRows": len(classified) - legacy,
                          "naoConfrontadas": nao_confrontadas,
                          "note": "legado é classificado na leitura; nenhum registro histórico é "
                                  "reescrito (§E.3); naoConfrontadas conta as linhas cuja "
                                  "declaração autoral não pôde ser confrontada pelo mecanismo",
                          "rows": classified},
                         ensure_ascii=False, indent=2))
        return EXIT_OK
    recs, bad = [], []
    with open(path, "r", encoding="utf-8") as fh:
        for i, ln in enumerate(fh.read().splitlines()):
            if not ln.strip():
                continue
            try:
                recs.append(json.loads(ln))
            except Exception:
                bad.append(i)
    last = recs[-a.tail:] if a.tail else recs
    print(json.dumps({"result": "OK", "total": len(recs), "malformedLines": bad, "last": last},
                     ensure_ascii=False, indent=2))
    return EXIT_OK


def cmd_evidence_record(a) -> int:
    """Prova de escrita íntegra: hash do arquivo versionado/log, para o checkpoint."""
    if not root_file_exists(a.raiz, a.path, extra=(a.root,)):
        print(json.dumps({"result": "REFUSED", "reason": "evidencia-fora-da-raiz-ou-ausente",
                          "path": a.path}, ensure_ascii=False))
        return EXIT_REFUSED
    p = os.path.join(a.raiz, a.path.replace("/", os.sep))
    if not os.path.exists(p):
        print(json.dumps({"result": "REFUSED", "reason": "arquivo-inexistente", "path": p},
                         ensure_ascii=False))
        return EXIT_REFUSED
    print(json.dumps({"result": "OK", "path": a.path, "sha256": sha256_file(p),
                      "bytes": os.stat(p).st_size}, ensure_ascii=False, indent=2))
    return EXIT_OK


# ------------------------------------------- P1/P2/P3: resolução explícita de contexto

def discover_root(start=None):
    """Raiz = checkout principal. Worktree tem `.git` arquivo; sobe para o repositório comum.

    Não usa subprocess: o driver continua stdlib puro e funciona sem o executável `git` no
    PATH. Devolve None quando nenhum `.git` é encontrado, em vez de aceitar o CWD calado.
    """
    d = os.path.realpath(start or os.getcwd())
    hops = 0
    while hops < 8:
        git = os.path.join(d, ".git")
        if os.path.exists(git):
            if os.path.isfile(git):
                try:
                    with open(git, encoding="utf-8") as fh:
                        text = fh.read()
                except OSError:
                    return None
                if "gitdir:" not in text:
                    return d
                g = text.split("gitdir:", 1)[1].strip().replace("\\", "/")
                cut = g.find("/.git/")
                if cut <= 0:
                    return d
                d = os.path.realpath(g[:cut])
                hops += 1
                continue
            return d
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent
        hops += 1
    return None


def inside_any(bases, path):
    """True se `path` resolve dentro de alguma base autorizada (P3)."""
    for b in bases:
        if not b:
            continue
        rb = os.path.realpath(b)
        rp = os.path.realpath(path)
        if rp == rb or rp.startswith(rb + os.sep):
            return True
    return False


def root_file_exists(raiz, ref, extra=()):
    """Referência de projeto: relativo à raiz sem `..`, ou absoluto dentro das bases (P3)."""
    if not ref:
        return False
    slashed = str(ref).replace("\\", "/")
    if os.path.isabs(ref) or slashed.startswith(("/", "//")) or len(slashed) > 1 and slashed[1] == ":":
        return inside_any([raiz, *extra], ref) and os.path.exists(ref)
    if ".." in slashed.split("/"):
        return False
    p = os.path.join(raiz, slashed.replace("/", os.sep))
    return inside_any([raiz, *extra], p) and os.path.exists(p)


# --------------------------------------------------------- árvore operacional duplicada (F22)


def path_parts(path: str) -> list:
    return [p.casefold() for p in os.path.normpath(os.path.realpath(path)).replace("\\", "/")
            .split("/") if p not in ("", ".")]


def nested_operational_root(path: str) -> bool:
    """True se o caminho RESOLVIDO tem a assinatura `.workspace/worktrees/<x>/.workspace/...`.

    Detecta depois de normalizar, então `..`, separador misto e caixa não burlam a checagem.
    Não confina `--root` fora do projeto: as fixtures sintéticas dos testes moram ao lado do
    checkout falso por desenho, e essa é regra de política do AGENTS.md, não deste mecanismo.
    """
    parts = path_parts(path)
    for i in range(len(parts) - 2):
        if parts[i] == WORKSPACE_MARKER and parts[i + 1] == WORKTREE_MARKER:
            if WORKSPACE_MARKER in parts[i + 2:]:
                return True
    return False


def suggest_operational_root(path: str) -> str:
    """Mesmo caminho sem o segmento `worktrees/<x>` — a desduplicação mecânica da assinatura."""
    parts = [p for p in os.path.normpath(os.path.realpath(path)).replace("\\", "/").split("/") if p]
    lowered = [p.casefold() for p in parts]
    for i in range(len(lowered) - 2):
        if lowered[i] == WORKSPACE_MARKER and lowered[i + 1] == WORKTREE_MARKER and \
                WORKSPACE_MARKER in lowered[i + 2:]:
            j = i + 2
            while j < len(lowered) and lowered[j] != WORKSPACE_MARKER:
                j += 1
            kept = parts[:i + 1] + parts[j:]
            sep = "/" if not kept or not kept[0].endswith(":") else ""
            return sep + "/".join(kept)
    return os.path.realpath(path)


def nested_root_report(root: str) -> dict:
    return {"result": "REFUSED", "reason": "raiz-operacional-duplicada",
            "signature": ".workspace/worktrees/<x>/.workspace/",
            "detected": os.path.realpath(root).replace("\\", "/"),
            "suggestedRoot": suggest_operational_root(root).replace("\\", "/"),
            "hint": "o estado do driver vive na RAIZ do projeto; uma worktree é descartável e "
                    "leva o estado embora (QODER-05, Q05-F22)"}


# ------------------------------------------------------------- contrato de histórico (F24)


def validate_history_event(rec, raiz: str, state_root: str) -> dict:
    """Retorna {"problems": [...], "missing": [...], "evidenceSha256": {...}} sem escrever nada."""
    if not isinstance(rec, dict):
        return {"problems": ["evento-nao-e-objeto"], "missing": [], "evidenceSha256": {}}
    problems: list = []
    missing: list = []
    if "schemaVersion" not in rec:
        return {"problems": ["schema-version-ausente",
                             "novos eventos exigem " + SCHEMA_HISTORY +
                             "; legado é lido, nunca anexado às cegas"],
                "missing": ["schemaVersion"], "evidenceSha256": {}}
    if rec.get("schemaVersion") != 2:
        return {"problems": [f"schema-version-incompativel: {rec.get('schemaVersion')!r}"],
                "missing": [], "evidenceSha256": {}}
    for key in HISTORY_REQUIRED_ALWAYS:
        val = rec.get(key)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(key)
    if missing:
        return {"problems": ["campo-obrigatorio-ausente"], "missing": missing,
                "evidenceSha256": {}}
    etype = rec.get("eventType")
    if etype not in HISTORY_TYPES:
        problems.append(f"tipo-de-evento-desconhecido: {etype!r} (esperado em {list(HISTORY_TYPES)})")
    result = rec.get("result")
    is_final = etype == "final"
    if is_final:
        if not result or not str(result).strip():
            problems.append("resultado-ausente-em-evento-final")
        if etype == "final" and not (rec.get("evidence") or []):
            problems.append("evidencia-ausente-em-evento-final")
    if result is not None:
        if result not in HISTORY_RESULTS:
            hint = ""
            if isinstance(result, str) and result.upper() in HISTORY_RESULTS:
                hint = " (a grafia maiúscula é a canônica)"
            problems.append(f"resultado-desconhecido: {result!r}{hint}")
    task_id = rec.get("taskId")
    if is_final and result not in HISTORY_NO_TASK_OK and not (
            isinstance(task_id, str) and task_id.strip()):
        problems.append(f"taskId-obrigatorio-para: {result}")
    verdict = rec.get("verdict")
    if is_final and not (isinstance(verdict, str) and verdict.strip()):
        problems.append("verdict-ausente-em-evento-final")
    refs = rec.get("evidence") or []
    if not isinstance(refs, list):
        problems.append("evidence-deve-ser-lista")
        refs = []
    absent, hashes, nao_arquivo = [], {}, []
    for ref in refs:
        if not root_file_exists(raiz, ref, extra=(state_root,)):
            absent.append(ref)
            continue
        slashed = str(ref).replace("\\", "/")
        full = ref if os.path.isabs(ref) or len(slashed) > 1 and slashed[1] == ":" else \
            os.path.join(raiz, slashed.replace("/", os.sep))
        if not os.path.exists(full):
            full = os.path.join(state_root, slashed)
        if not os.path.isfile(full):
            nao_arquivo.append(ref)
            continue
        hashes[slashed] = sha256_file(full)
    if absent:
        problems.append("evidencia-ausente-no-disco")
    if nao_arquivo:
        problems.append("evidencia-nao-e-arquivo")
    declared = rec.get("evidenceSha256")
    if declared not in (None, {}):
        if not isinstance(declared, dict):
            problems.append("evidenceSha256-deve-ser-objeto")
        else:
            wrong = sorted(k for k, v in declared.items() if hashes.get(str(k)) not in (None, v))
            if wrong:
                problems.append("evidencia-hash-divergente")
    return {"problems": problems, "missing": absent, "evidenceSha256": hashes,
            "naoArquivo": nao_arquivo,
            "allowedResults": list(HISTORY_RESULTS)}


def history_rows(root: str) -> tuple:
    """(linhas válidas, índices malformed) de RUN-HISTORY.jsonl, sem alterar o arquivo."""
    path = os.path.join(root, "RUN-HISTORY.jsonl")
    if not os.path.exists(path):
        return [], []
    rows, bad = [], []
    with open(path, "r", encoding="utf-8") as fh:
        for i, ln in enumerate(fh.read().splitlines()):
            if not ln.strip():
                continue
            try:
                rows.append(json.loads(ln))
            except Exception:
                rows.append(None)
                bad.append(i)
    return rows, bad


def classify_history_row(row) -> dict:
    """Adaptador de leitura (§E.3): legado vira classe explícita em vez de `None` silencioso."""
    if row is None:
        return {"contract": "corrompida", "missingRequired": ["json-valido"]}
    if not isinstance(row, dict):
        return {"contract": "corrompida", "missingRequired": ["objeto-json"]}
    v2 = row.get("schemaVersion") == 2
    need = list(HISTORY_REQUIRED_ALWAYS) + (["evidence"] if v2 else [])
    missing = [k for k in need if not row.get(k)]
    return {"contract": SCHEMA_HISTORY if v2 else "legacy",
            "schemaVersion": row.get("schemaVersion", "ausente"),
            "eventId": row.get("eventId"),
            "eventType": row.get("eventType") or ("legacy" if not v2 else "desconhecido"),
            "result": row.get("result"),
            "runId": row.get("runId"),
            "at": row.get("at"),
            "missingRequired": missing,
            "resultForaDoEnum": bool(row.get("result")) and row.get("result") not in HISTORY_RESULTS,
            "hashCapturado": bool(row.get("evidenceSha256")),
            # Sem estes dois campos o adaptador de leitura apagava a diferença entre uma linha
            # plenamente confrontada e uma cuja declaração o mecanismo não conseguiu medir.
            "declaredUnverified": row.get("declaredUnverified"),
            "measuredState": row.get("measuredState"),
            "evidence": row.get("evidence") or []}



def load_control_plane(a):
    """Plano de controle da estação: flag > `$QODER_CONTROL_PLANE` > `<root>/control-plane.json`."""
    cands = []
    if getattr(a, "control_plane", None):
        cands.append(a.control_plane)
    env = os.environ.get(CONTROL_PLANE_ENV)
    if env:
        cands.append(env)
    cands.append(os.path.join(a.root, CONTROL_PLANE_NAME))
    for c in cands:
        if c and os.path.exists(c):
            r = read_json(c)
            if r.get("ok") and isinstance(r.get("data"), dict):
                return r["data"], c
            return {"erro": f"plano-ilegivel: {c}"}, c
    return None, None


def apply_control_plane(a):
    """Preenche o que a CLI não informou. Devolve lista de problemas (vazio = ok)."""
    cp, cp_path = load_control_plane(a)
    a.controlPlanePath = cp_path
    if cp and cp.get("erro"):
        return [cp["erro"]]
    cp = cp or {}
    if hasattr(a, "old_automation_id") and a.old_automation_id is None:
        a.old_automation_id = cp.get("oldAutomationId")
    if getattr(a, "new_automation_id", None) is None:
        a.new_automation_id = cp.get("newAutomationId")
    legacy = []
    problems = []
    bruto = cp.get("legacyLocks")
    if bruto is None:
        bruto = []
    elif not isinstance(bruto, list):
        # Descartar em silêncio faria `domain-check` deixar de ver a trava do domínio anterior
        # e reportar CLEAR sem tê-la visto: plano malformado tem de RECUSAR, não degradar.
        problems.append("legacyLocks-deveria-ser-lista")
        bruto = []
    for i, item in enumerate(bruto):
        if isinstance(item, (list, tuple)) and len(item) == 2 \
                and all(isinstance(v, str) for v in item):
            legacy.append((item[0], item[1]))
        elif isinstance(item, dict) and isinstance(item.get("path"), str) and item["path"] \
                and (item.get("label") is None or isinstance(item.get("label"), str)):
            legacy.append((item["path"], item.get("label") or "trava legada"))
        else:
            problems.append(f"legacyLocks-entrada-invalida: {i}")
    a.legacy_locks = tuple(legacy)
    for field in CP_REQUIRED.get(getattr(a, "cmd", ""), ()):
        if not getattr(a, field, None):
            problems.append(f"identificador-nao-resolvido: {field}")
    return problems


def prepare_runtime(a, ap):
    """Resolve raiz e plano de controle antes de qualquer comando. None = prosseguir."""
    if getattr(a, "raiz", "") == "":
        ap.error("--raiz vazio; aponte o checkout principal")
    if a.raiz is None:
        found = discover_root()
        if not found:
            print(json.dumps({"result": "REFUSED",
                              "reason": "raiz-nao-resolvida",
                              "detail": "nenhum .git encontrado subindo a partir de " + os.getcwd(),
                              "hint": "passe --raiz <checkout principal> ou rode de dentro do repositório"},
                         ensure_ascii=False, indent=2))
            return EXIT_REFUSED
        a.raiz = found
        a.raizSource = "git-descoberto"
    else:
        a.raiz = os.path.realpath(a.raiz)
        a.raizSource = "explicito"
    if not os.path.isdir(a.raiz):
        print(json.dumps({"result": "REFUSED", "reason": "raiz-inexistente", "raiz": a.raiz},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    problems = apply_control_plane(a)
    if problems:
        print(json.dumps({"result": "REFUSED", "reason": "plano-de-controle-incompleto",
                          "problems": problems,
                          "searched": [getattr(a, "control_plane", None),
                                       os.environ.get(CONTROL_PLANE_ENV),
                                       os.path.join(a.root, CONTROL_PLANE_NAME)],
                          "hint": "Declare o plano da estação em <root>/control-plane.json ou por --control-plane."},
                         ensure_ascii=False, indent=2))
        return EXIT_REFUSED
    return None


# --------------------------------------------------------------------------- CLI


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="qoder_continuity.py", description=__doc__.splitlines()[0])
    ap.add_argument("--root", required=True, help="diretório de estado (sandbox nos testes)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("--raiz", default=None,
                      help="raiz do projeto; omitido = checkout principal resolvido por .git " 
                           "(nunca o diretório de trabalho cru)")
        p.add_argument("--control-plane",
                      help="json desta estação com oldAutomationId, newAutomationId e legacyLocks")

    p = sub.add_parser("lock-status"); common(p); p.set_defaults(fn=cmd_lock_status)
    p = sub.add_parser("lock-acquire"); common(p)
    p.add_argument("--session-id", required=True); p.add_argument("--run-id", required=True)
    p.add_argument("--task-id"); p.add_argument("--attempt-id"); p.add_argument("--started-utc")
    p.add_argument("--host")
    p.add_argument("--no-running-item", action="store_true")
    p.add_argument("--session-inactive", action="store_true")
    p.add_argument("--max-age-min", type=int, default=90)
    p.add_argument("--heartbeat-interval-min", type=int, default=10)
    p.set_defaults(fn=cmd_lock_acquire)
    p = sub.add_parser("lock-heartbeat"); common(p)
    p.add_argument("--session-id", required=True); p.add_argument("--run-id", required=True)
    p.set_defaults(fn=cmd_lock_heartbeat)
    p = sub.add_parser("lock-release"); common(p)
    p.add_argument("--session-id", required=True); p.add_argument("--run-id", required=True)
    p.set_defaults(fn=cmd_lock_release)
    p = sub.add_parser("domain-check"); common(p)
    p.add_argument("--old-job-disabled", action="store_true")
    p.add_argument("--old-job-observed-enabled", action="store_true",
                   help="executor OBSERVOU a automação antiga ativa: bloqueia mesmo com atestação")
    p.add_argument("--attestation", help="caminho de CONTROL-PLANE-ATTESTATION.json")
    p.add_argument("--attestation-scope", default=ATTESTATION_SCOPE)
    p.add_argument("--old-automation-id", default=OLD_AUTOMATION_ID,
                   help="omitido = resolvido pelo plano de controle da estação")
    p.add_argument("--studio-port-listening", action="store_true")
    p.add_argument("--active-execution-sessions", nargs="*", default=[])
    p.set_defaults(fn=cmd_domain_check)
    p = sub.add_parser("attest-write"); common(p)
    p.add_argument("--supervisor-session-id", required=True)
    p.add_argument("--workspace-id", required=True)
    p.add_argument("--evidence-ref", required=True)
    p.add_argument("--old-automation-id", default=OLD_AUTOMATION_ID,
                   help="omitido = resolvido pelo plano de controle da estação")
    p.add_argument("--old-automation-revision", required=True)
    p.add_argument("--old-automation-next-run-at")
    p.add_argument("--old-automation-enabled", action="store_true",
                   help="se presente, a atestação é recusada (antiga ativa)")
    p.add_argument("--old-automation-running-at")
    p.add_argument("--new-automation-id", default=NEW_AUTOMATION_ID,
                   help="omitido = resolvido pelo plano de controle da estação")
    p.add_argument("--new-automation-expires-at")
    p.add_argument("--authorized-scope", default=ATTESTATION_SCOPE)
    p.add_argument("--source", default="qoder_cron list")
    p.add_argument("--valid-hours", type=float, default=24.0)
    p.add_argument("--attestation-id")
    p.add_argument("--clear-revocation", action="store_true")
    p.set_defaults(fn=cmd_attest_write)
    p = sub.add_parser("attest-verify"); common(p)
    p.add_argument("--attestation", required=True)
    p.add_argument("--attestation-scope", default=ATTESTATION_SCOPE)
    p.add_argument("--old-automation-id", default=OLD_AUTOMATION_ID,
                   help="omitido = resolvido pelo plano de controle da estação")
    p.set_defaults(fn=cmd_attest_verify)
    p = sub.add_parser("attest-revoke"); common(p)
    p.add_argument("--reason", required=True)
    p.add_argument("--by-session-id", required=True)
    p.set_defaults(fn=cmd_attest_revoke)
    p = sub.add_parser("gate-check"); common(p)
    p.add_argument("--attestation")
    p.add_argument("--attestation-scope", default=ATTESTATION_SCOPE)
    p.add_argument("--old-automation-id", default=OLD_AUTOMATION_ID,
                   help="omitido = resolvido pelo plano de controle da estação")
    p.set_defaults(fn=cmd_gate_check)
    p = sub.add_parser("state-write"); common(p); p.add_argument("--json")
    p.add_argument("--lock-root", help="diretório da trava: exige posse (sessionId, runId) do payload")
    p.set_defaults(fn=cmd_state_write)
    p = sub.add_parser("state-read"); common(p); p.set_defaults(fn=cmd_state_read)
    p = sub.add_parser("backlog-validate"); common(p); p.add_argument("--file", required=True)
    p.set_defaults(fn=cmd_backlog_validate)
    p = sub.add_parser("backlog-next"); common(p); p.add_argument("--file", required=True)
    p.add_argument("--circuit-open", action="store_true")
    p.set_defaults(fn=cmd_backlog_next)
    p = sub.add_parser("backlog-transition"); common(p); p.add_argument("--file", required=True)
    p.add_argument("--task-id", required=True); p.add_argument("--to", required=True)
    p.add_argument("--session-id"); p.add_argument("--note")
    p.add_argument("--allow-missing-paths", action="store_true")
    p.set_defaults(fn=cmd_backlog_transition)
    p = sub.add_parser("breaker-record"); common(p)
    p.add_argument("--category", required=True); p.add_argument("--task-id", required=True)
    p.add_argument("--cause", required=True); p.add_argument("--blocking-dep")
    p.add_argument("--relevant-state", required=True); p.add_argument("--evidence-class", required=True)
    p.add_argument("--evidence-ref"); p.add_argument("--required-action")
    p.add_argument("--outcome", choices=("blocked", "success"), default="blocked")
    p.add_argument("--note")
    p.add_argument("--threshold", type=int, default=2)
    p.add_argument("--classification", choices=("tecnica", "prevista"), default="tecnica",
                   help="prevista = vencimento programado; nao alimenta o limiar do circuito")
    p.set_defaults(fn=cmd_breaker_record)
    p = sub.add_parser("breaker-status"); common(p); p.set_defaults(fn=cmd_breaker_status)
    p = sub.add_parser("breaker-close"); common(p)
    p.add_argument("--task-id")
    p.add_argument("--evidence-path", action="append", default=[])
    p.set_defaults(fn=cmd_breaker_close)
    p = sub.add_parser("history-append"); common(p); p.add_argument("--json"); p.set_defaults(fn=cmd_history_append)
    p = sub.add_parser("history-read"); common(p); p.add_argument("--tail", type=int, default=0)
    p.add_argument("--contract", action="store_true",
                   help="classifica cada linha (contrato vs legado) em vez de devolver o JSON bruto")
    p.set_defaults(fn=cmd_history_read)
    p = sub.add_parser("history-verify"); common(p)
    p.set_defaults(fn=cmd_history_verify)
    p = sub.add_parser("closure-status"); common(p)
    p.set_defaults(fn=cmd_closure_status)
    p = sub.add_parser("root-audit"); common(p)
    p.set_defaults(fn=cmd_root_audit)
    p = sub.add_parser("evidence-record"); common(p); p.add_argument("--path", required=True)
    p.set_defaults(fn=cmd_evidence_record)
    return ap


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = build_parser()
    a = ap.parse_args(argv)
    # Q05-F22: a guarda vem ANTES de qualquer criação de diretório. O `makedirs` abaixo era
    # exatamente o mecanismo que materializava `.workspace/worktrees/<x>/.workspace/...`.
    if getattr(a, "fn", None) is not cmd_root_audit:
        if nested_operational_root(a.root):
            print(json.dumps(nested_root_report(a.root), ensure_ascii=False, indent=2))
            return EXIT_REFUSED
        os.makedirs(a.root, exist_ok=True)
    refused = prepare_runtime(a, ap)
    if refused is not None:
        return refused
    try:
        return a.fn(a)
    except SystemExit:
        raise
    except Exception as exc:  # nunca deixa stack trace silenciar o JSON de erro
        print(json.dumps({"result": "ERROR", "error": type(exc).__name__, "detail": str(exc)},
                         ensure_ascii=False, indent=2))
        return EXIT_ERROR


if __name__ == "__main__":
    sys.exit(main())

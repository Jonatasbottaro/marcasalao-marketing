#!/usr/bin/env python3
"""Recalcula hashes SHA-256 do lock HyperFrames sem acesso a rede."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import PurePosixPath
from typing import Any


class InputError(Exception):
    """Entrada ou lock invalido."""


SHA256 = re.compile(r"^[0-9a-f]{64}$")
WINDOWS_ABSOLUTE = re.compile(r"^[A-Za-z]:[/\\]")


def _contained(root: str, candidate: str) -> bool:
    try:
        return os.path.commonpath([os.path.realpath(root), os.path.realpath(candidate)]) == os.path.realpath(root)
    except ValueError:
        return False


def _safe_relative(project_dir: str, key: str) -> tuple[str | None, str | None]:
    normalized = key.replace("\\", "/")
    path = PurePosixPath(normalized)
    if not normalized or path.is_absolute() or WINDOWS_ABSOLUTE.match(normalized) or ".." in path.parts:
        return None, f"caminho de lock inseguro: {key!r}"
    candidate = os.path.realpath(os.path.join(project_dir, *path.parts))
    if not _contained(project_dir, candidate):
        return None, f"caminho fora do diretorio do projeto: {key!r}"
    return normalized, candidate


def _sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_lock(path: str) -> tuple[dict[str, Any], dict[str, str], bool]:
    if not os.path.isfile(path):
        raise InputError(f"arquivo de lock nao encontrado: {path}")
    try:
        with open(path, "r", encoding="utf-8-sig") as handle:
            data = json.load(handle)
    except json.JSONDecodeError as exc:
        raise InputError(f"lock JSON invalido: linha {exc.lineno}, coluna {exc.colno}: {exc.msg}") from exc
    except (OSError, UnicodeError) as exc:
        raise InputError(f"nao foi possivel ler o lock: {exc}") from exc
    if not isinstance(data, dict):
        raise InputError("o lock deve ser um objeto JSON")
    wrapped = isinstance(data.get("files"), dict) and "schemaVersion" in data
    files = data["files"] if wrapped else data
    if not isinstance(files, dict) or not files:
        raise InputError("o lock nao contem entradas de arquivos")
    for key, value in files.items():
        if not isinstance(key, str) or not isinstance(value, str) or not SHA256.fullmatch(value):
            raise InputError(f"entrada de lock invalida: {key!r}: {value!r}")
    return data, dict(files), wrapped


def _atomic_write(path: str, data: dict[str, Any]) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    descriptor, temporary = tempfile.mkstemp(prefix=".hf004-lock-", suffix=".tmp", dir=parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2, sort_keys=True)
            handle.write("\n")
        os.replace(temporary, path)
    except BaseException:
        try:
            os.remove(temporary)
        except OSError:
            pass
        raise


def update_lock(project_dir: str, lock_path: str, check_only: bool,
                extra_paths: list[str]) -> dict[str, Any]:
    if not os.path.isdir(project_dir):
        raise InputError(f"diretorio do projeto nao encontrado: {project_dir}")
    project_dir = os.path.realpath(project_dir)
    lock_path = os.path.realpath(lock_path)
    if not _contained(project_dir, lock_path):
        raise InputError(f"o lock deve ficar dentro do diretorio do projeto: {lock_path}")
    document, files, wrapped = _load_lock(lock_path)

    for supplied in extra_paths:
        candidate = supplied if os.path.isabs(supplied) else os.path.join(project_dir, supplied)
        if not _contained(project_dir, candidate):
            raise InputError(f"--path fora do diretorio do projeto: {supplied}")
        if not os.path.isfile(candidate):
            raise InputError(f"arquivo de --path nao encontrado: {supplied}")
        key = os.path.relpath(os.path.realpath(candidate), project_dir).replace("\\", "/")
        files.setdefault(key, "")

    errors: list[dict[str, str]] = []
    changed: list[str] = []
    unchanged = 0
    for key in sorted(files):
        normalized, path = _safe_relative(project_dir, key)
        if not normalized or not path:
            errors.append({"code": "LOCK_PATH_UNSAFE", "path": key,
                           "message": path or "caminho invalido"})
            continue
        if not os.path.isfile(path):
            errors.append({"code": "LOCK_FILE_MISSING", "path": key,
                           "message": f"arquivo registrado nao encontrado: {path}"})
            continue
        try:
            actual = _sha256(path)
        except OSError as exc:
            errors.append({"code": "LOCK_READ_ERROR", "path": key, "message": str(exc)})
            continue
        previous = files[key]
        if not SHA256.fullmatch(previous):
            previous = ""
        if previous != actual:
            changed.append(key)
            files[key] = actual
        else:
            unchanged += 1

    wrote = False
    if errors:
        pass
    elif changed and not check_only:
        ordered = {key: files[key] for key in sorted(files)}
        if wrapped:
            document["files"] = ordered
        else:
            document = ordered
        _atomic_write(lock_path, document)
        wrote = True
    elif changed and check_only:
        for key in changed:
            errors.append({"code": "LOCK_HASH_MISMATCH", "path": key,
                           "message": "hash em desacordo; execute sem --check para atualizar"})

    return {
        "ok": not errors,
        "offline": True,
        "networkUsed": False,
        "checkOnly": check_only,
        "wrote": wrote,
        "checked": len(files),
        "changed": changed,
        "unchanged": unchanged,
        "lock": lock_path,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verifica ou atualiza hashes SHA-256 de hyperframes.lock.json, sem rede."
    )
    parser.add_argument("--project-dir", required=True, help="diretorio que contem compositions e o lock")
    parser.add_argument("--lock", help="caminho do lock (padrao: <project-dir>/hyperframes.lock.json)")
    parser.add_argument("--check", action="store_true", help="nao escreve; falha se houver divergencia")
    parser.add_argument("--path", action="append", default=[],
                        help="arquivo instalado a incluir/atualizar, relativo ao projeto")
    parser.add_argument("--json", action="store_true", help="emite relatorio JSON")
    args = parser.parse_args(argv)
    lock_path = args.lock or os.path.join(args.project_dir, "hyperframes.lock.json")
    try:
        report = update_lock(args.project_dir, lock_path, args.check, args.path)
    except InputError as exc:
        if args.json:
            print(json.dumps({"ok": False, "offline": True, "networkUsed": False,
                              "errors": [{"code": "INPUT_ERROR", "message": str(exc)}]},
                             ensure_ascii=False, indent=2))
        else:
            print(f"ERRO: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"ERRO de E/S: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    elif report["ok"]:
        action = "verificado" if args.check else ("atualizado" if report["wrote"] else "integro")
        print(f"OK: lock {action}; {report['checked']} arquivo(s), {len(report['changed'])} alterado(s).")
        print("Operacao offline; nenhuma instalacao de componente foi executada.")
    else:
        for error in report["errors"]:
            print(f"[{error['code']}] {error['path']}: {error['message']}", file=sys.stderr)
        print(f"FALHOU: {len(report['errors'])} problema(s).", file=sys.stderr)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

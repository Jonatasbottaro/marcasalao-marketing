#!/usr/bin/env python3
"""Valida sidecars .motion.json e a seekability estatica de timelines HyperFrames."""

from __future__ import annotations

import argparse
import html.parser
import json
import math
import os
import re
import sys
from typing import Any


class InputError(Exception):
    """Entrada ausente ou invalida."""


def _load_json(path: str) -> tuple[Any | None, dict[str, str] | None]:
    try:
        with open(path, "r", encoding="utf-8-sig") as handle:
            return json.load(handle), None
    except json.JSONDecodeError as exc:
        return None, {"code": "MOTION_JSON_INVALID", "path": path,
                      "message": f"linha {exc.lineno}, coluna {exc.colno}: {exc.msg}"}
    except (OSError, UnicodeError) as exc:
        return None, {"code": "MOTION_READ_ERROR", "path": path, "message": str(exc)}


def _finite_number(value: Any) -> bool:
    return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(value)


def _selector(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip()) and not any(char in value for char in "\r\n")


def _validate_assertion(assertion: Any, duration: float, index: int,
                        path: str) -> list[dict[str, str]]:
    location = f"{path}:assertions[{index}]"
    if not isinstance(assertion, dict):
        return [{"code": "MOTION_ASSERTION_INVALID", "path": location,
                 "message": "cada assertion deve ser um objeto"}]
    kind = assertion.get("kind")
    errors: list[dict[str, str]] = []
    if kind not in ("appearsBy", "before", "staysInFrame"):
        errors.append({"code": "MOTION_ASSERTION_KIND", "path": location,
                       "message": f"kind nao suportado: {kind!r}"})
        return errors
    if kind in ("appearsBy", "staysInFrame"):
        if not _selector(assertion.get("selector")):
            errors.append({"code": "MOTION_SELECTOR_INVALID", "path": location,
                           "message": "selector ausente ou invalido"})
    if kind == "appearsBy":
        by_sec = assertion.get("bySec")
        if not _finite_number(by_sec) or by_sec < 0 or by_sec > duration:
            errors.append({"code": "MOTION_APPEARS_BY_INVALID", "path": location,
                           "message": f"bySec deve estar entre 0 e {duration}: {by_sec!r}"})
    if kind == "before":
        if not _selector(assertion.get("a")) or not _selector(assertion.get("b")):
            errors.append({"code": "MOTION_SELECTOR_INVALID", "path": location,
                           "message": "before exige seletores a e b validos"})
        elif assertion["a"] == assertion["b"]:
            errors.append({"code": "MOTION_ORDER_INVALID", "path": location,
                           "message": "before nao pode comparar o mesmo selector"})
    return errors


class _CompositionParser(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.slots: list[dict[str, str | None]] = []
        self.roots: list[dict[str, str | None]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("data-composition-src"):
            self.slots.append(values)
        elif values.get("data-composition-id") and values.get("data-duration"):
            self.roots.append(values)


def _contained(root: str, candidate: str) -> bool:
    try:
        return os.path.commonpath([os.path.realpath(root), os.path.realpath(candidate)]) == os.path.realpath(root)
    except ValueError:
        return False


def _timeline_errors(html_path: str) -> list[dict[str, str]]:
    try:
        with open(html_path, "r", encoding="utf-8-sig") as handle:
            text = handle.read()
    except (OSError, UnicodeError) as exc:
        return [{"code": "MOTION_HTML_READ_ERROR", "path": html_path, "message": str(exc)}]
    errors: list[dict[str, str]] = []
    if not re.search(r"gsap\s*\.\s*timeline\s*\(\s*\{[^}]*\bpaused\s*:\s*true\b", text, re.S):
        errors.append({"code": "TIMELINE_NOT_SEEKABLE", "path": html_path,
                       "message": "a timeline GSAP precisa ser criada com paused: true"})
    if not re.search(r"\.\s*seek\s*\(", text):
        errors.append({"code": "TIMELINE_NOT_SEEKABLE", "path": html_path,
                       "message": "a timeline precisa expor/executar seek(...)"})
    if "window.__timelines" not in text:
        errors.append({"code": "TIMELINE_NOT_REGISTERED", "path": html_path,
                       "message": "a timeline precisa ser registrada em window.__timelines"})
    return errors


def _validate_host(project_dir: str, sidecar_path: str, duration: float) -> list[dict[str, str]]:
    html_path = os.path.join(project_dir, "index.html")
    sidecar_path = os.path.realpath(sidecar_path)
    if os.path.realpath(sidecar_path) != os.path.realpath(os.path.join(project_dir, "index.motion.json")):
        return []
    if not os.path.isfile(html_path):
        return [{"code": "MOTION_HOST_HTML_MISSING", "path": html_path,
                 "message": "index.motion.json exige index.html"}]
    try:
        with open(html_path, "r", encoding="utf-8-sig") as handle:
            parser = _CompositionParser()
            parser.feed(handle.read())
    except (OSError, UnicodeError) as exc:
        return [{"code": "MOTION_HOST_HTML_INVALID", "path": html_path, "message": str(exc)}]
    errors: list[dict[str, str]] = []
    if not parser.slots:
        errors.append({"code": "MOTION_HOST_SLOTS_MISSING", "path": html_path,
                       "message": "o host nao declara slots data-composition-src"})
    if parser.roots:
        try:
            root_duration = float(parser.roots[0]["data-duration"])
            if not math.isfinite(root_duration) or abs(root_duration - duration) > 0.001:
                errors.append({"code": "MOTION_HOST_DURATION_MISMATCH", "path": html_path,
                               "message": f"duracao do host {root_duration}; sidecar {duration}"})
        except (TypeError, ValueError):
            errors.append({"code": "MOTION_HOST_DURATION_INVALID", "path": html_path,
                           "message": "data-duration do host invalido"})
    else:
        errors.append({"code": "MOTION_HOST_ROOT_MISSING", "path": html_path,
                       "message": "raiz com data-composition-id e data-duration ausente"})

    slots: list[tuple[float, float, dict[str, str | None]]] = []
    for index, slot in enumerate(parser.slots):
        try:
            start = float(slot.get("data-start"))
            slot_duration = float(slot.get("data-duration"))
            if not math.isfinite(start) or not math.isfinite(slot_duration) or start < 0 or slot_duration <= 0:
                raise ValueError
        except (TypeError, ValueError):
            errors.append({"code": "MOTION_SLOT_TIMING_INVALID", "path": f"{html_path}:slot[{index}]",
                           "message": "data-start/data-duration invalidos"})
            continue
        slots.append((start, slot_duration, slot))
        source = slot.get("data-composition-src") or ""
        source_path = os.path.realpath(os.path.join(os.path.dirname(html_path), source))
        if not source or not _contained(project_dir, source_path):
            errors.append({"code": "MOTION_SLOT_SOURCE_INVALID", "path": f"{html_path}:slot[{index}]",
                           "message": f"src fora do projeto ou vazio: {source!r}"})
            continue
        if not os.path.isfile(source_path):
            errors.append({"code": "MOTION_SLOT_HTML_MISSING", "path": source_path,
                           "message": "HTML do slot ausente"})
        motion_path = os.path.splitext(source_path)[0] + ".motion.json"
        if not os.path.isfile(motion_path):
            errors.append({"code": "MOTION_SLOT_SIDECAR_MISSING", "path": motion_path,
                           "message": "sidecar do slot ausente"})
        else:
            child, load_error = _load_json(motion_path)
            if load_error:
                errors.append(load_error)
            elif not isinstance(child, dict) or child.get("duration") != slot_duration:
                child_duration = child.get("duration") if isinstance(child, dict) else None
                errors.append({"code": "MOTION_SLOT_DURATION_MISMATCH", "path": motion_path,
                               "message": f"duracao {child_duration!r}; slot {slot_duration}"})

    slots.sort(key=lambda item: item[0])
    expected_start = 0.0
    for start, slot_duration, _slot in slots:
        if abs(start - expected_start) > 0.001:
            errors.append({"code": "MOTION_TIMELINE_GAP", "path": html_path,
                           "message": f"slot inicia em {start}; esperado {expected_start}"})
        expected_start = start + slot_duration
    if slots and abs(expected_start - duration) > 0.001:
        errors.append({"code": "MOTION_HOST_DURATION_MISMATCH", "path": html_path,
                       "message": f"slots terminam em {expected_start}; sidecar {duration}"})
    return errors


def check_motion(project_dir: str) -> dict[str, Any]:
    if not os.path.isdir(project_dir):
        raise InputError(f"diretorio do projeto nao encontrado: {project_dir}")
    sidecars: list[str] = []
    for root, dirs, names in os.walk(project_dir):
        dirs[:] = sorted(d for d in dirs if d not in (".git", "node_modules", ".hyperframes", "vendor"))
        for name in sorted(names):
            if name.endswith(".motion.json"):
                sidecars.append(os.path.join(root, name))
    if not sidecars:
        raise InputError(f"nenhum sidecar .motion.json encontrado em {project_dir}")

    errors: list[dict[str, str]] = []
    reports: list[dict[str, Any]] = []
    for sidecar in sidecars:
        data, load_error = _load_json(sidecar)
        if load_error:
            errors.append(load_error)
            continue
        if not isinstance(data, dict):
            errors.append({"code": "MOTION_SIDECAR_INVALID", "path": sidecar,
                           "message": "o sidecar deve ser um objeto JSON"})
            continue
        duration = data.get("duration")
        if not _finite_number(duration) or duration <= 0:
            errors.append({"code": "MOTION_DURATION_INVALID", "path": sidecar,
                           "message": f"duration deve ser positivo e finito: {duration!r}"})
            continue
        assertions = data.get("assertions")
        if not isinstance(assertions, list) or not assertions:
            errors.append({"code": "MOTION_ASSERTIONS_MISSING", "path": sidecar,
                           "message": "assertions deve ser uma lista nao vazia"})
            assertions = []
        for index, assertion in enumerate(assertions):
            errors.extend(_validate_assertion(assertion, float(duration), index, sidecar))
        html_path = sidecar[:-len(".motion.json")] + ".html"
        if not os.path.isfile(html_path):
            errors.append({"code": "MOTION_HTML_MISSING", "path": html_path,
                           "message": "HTML correspondente ao sidecar ausente"})
        else:
            errors.extend(_timeline_errors(html_path))
        errors.extend(_validate_host(project_dir, sidecar, float(duration)))
        reports.append({"path": sidecar, "duration": duration, "assertions": len(assertions)})

    return {
        "ok": not errors,
        "staticAnalysisOnly": True,
        "runtimeExecuted": False,
        "humanReviewRequired": True,
        "approvals": {"visual": False, "commercial": False},
        "sidecars": reports,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Valida .motion.json, assertions, slots contiguos e timelines GSAP seekable."
    )
    parser.add_argument("--project-dir", required=True, help="diretorio da composicao HyperFrames")
    parser.add_argument("--json", action="store_true", help="emite relatorio JSON")
    args = parser.parse_args(argv)
    try:
        report = check_motion(args.project_dir)
    except InputError as exc:
        if args.json:
            print(json.dumps({"ok": False, "errors": [{"code": "INPUT_ERROR", "message": str(exc)}]},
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
        print(f"OK: {len(report['sidecars'])} sidecar(s) e timeline estatica seekable.")
        print("Runtime, snapshots e revisao visual humana ainda precisam ser executados.")
    else:
        for error in report["errors"]:
            print(f"[{error['code']}] {error['path']}: {error['message']}", file=sys.stderr)
        print(f"FALHOU: {len(report['errors'])} problema(s).", file=sys.stderr)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

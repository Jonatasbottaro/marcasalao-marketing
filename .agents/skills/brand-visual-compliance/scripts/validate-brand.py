#!/usr/bin/env python3
"""Valida tokens, guardrails e politica VIDEO CLEAN sem dependencias externas."""

from __future__ import annotations

import argparse
import html.parser
import json
import math
import os
import re
import sys
import unicodedata
from typing import Any


class InputError(Exception):
    """Entrada ausente ou invalida."""


def _read_text(path: str, label: str) -> str:
    if not os.path.isfile(path):
        raise InputError(f"{label} nao encontrado: {path}")
    try:
        with open(path, "r", encoding="utf-8-sig") as handle:
            return handle.read()
    except (OSError, UnicodeError) as exc:
        raise InputError(f"nao foi possivel ler {label} '{path}': {exc}") from exc


def _load_json(path: str, label: str) -> dict[str, Any]:
    try:
        value = json.loads(_read_text(path, label))
    except json.JSONDecodeError as exc:
        raise InputError(
            f"{label} JSON invalido em {path}: linha {exc.lineno}, coluna {exc.colno}: {exc.msg}"
        ) from exc
    if not isinstance(value, dict):
        raise InputError(f"{label} deve ser um objeto JSON: {path}")
    return value


def _strip_yaml_comment(line: str) -> str:
    quote = ""
    escaped = False
    for index, char in enumerate(line):
        if escaped:
            escaped = False
            continue
        if char == "\\" and quote == '"':
            escaped = True
            continue
        if quote:
            if char == quote:
                quote = ""
            continue
        if char in ("'", '"'):
            quote = char
        elif char == "#" and (index == 0 or line[index - 1].isspace()):
            return line[:index].rstrip()
    return line.rstrip()


def _yaml_scalar(raw: str, line_number: int) -> Any:
    value = raw.strip()
    if not value:
        raise InputError(f"frame.md: valor YAML vazio na linha {line_number}")
    lowered = value.lower()
    if lowered in ("true", "false"):
        return lowered == "true"
    if lowered in ("null", "~"):
        return None
    if re.fullmatch(r"[-+]?\d+", value):
        return int(value)
    if re.fullmatch(r"[-+]?(?:\d+\.\d*|\d*\.\d+)(?:[eE][-+]?\d+)?", value):
        return float(value)
    if value.startswith('"'):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError as exc:
            raise InputError(f"frame.md: string YAML invalida na linha {line_number}: {exc.msg}") from exc
        if not isinstance(parsed, str):
            raise InputError(f"frame.md: valor inesperado na linha {line_number}")
        return parsed
    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            raise InputError(f"frame.md: string YAML sem fechamento na linha {line_number}")
        return value[1:-1].replace("''", "'")
    if value.startswith(("[", "{", "|", ">", "&", "*", "!")):
        raise InputError(
            f"frame.md: sintaxe YAML nao suportada na linha {line_number}; use mapa/escalar simples"
        )
    return value


def parse_frame_frontmatter(text: str) -> dict[str, Any]:
    """Le o subconjunto de YAML usado pelo frame.md: mapas e escalares."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise InputError("frame.md deve iniciar com frontmatter YAML delimitado por ---")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise InputError("frame.md nao possui o delimitador final --- do frontmatter")

    root: dict[str, Any] = {}
    stack: list[tuple[int, dict[str, Any]]] = [(-1, root)]
    for number in range(1, end):
        original = lines[number]
        if not original.strip() or original.lstrip().startswith("#"):
            continue
        indent = len(original) - len(original.lstrip(" "))
        if "\t" in original[:indent]:
            raise InputError(f"frame.md: tabulacao nao permitida na linha {number + 1}")
        content = _strip_yaml_comment(original.strip())
        if not content:
            continue
        key, separator, raw = content.partition(":")
        key = key.strip()
        if not separator or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", key):
            raise InputError(f"frame.md: chave YAML invalida na linha {number + 1}: {content!r}")
        while len(stack) > 1 and stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1]
        if key in parent:
            raise InputError(f"frame.md: chave YAML duplicada '{key}' na linha {number + 1}")
        if raw.strip() == "":
            child: dict[str, Any] = {}
            parent[key] = child
            stack.append((indent, child))
        else:
            parent[key] = _yaml_scalar(raw, number + 1)
    if not root:
        raise InputError("frame.md: frontmatter YAML vazio")
    return root


def _dig(data: Any, path: str) -> Any:
    current = data
    for part in path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def _mapping(value: Any, path: str, errors: list[dict[str, str]]) -> dict[str, Any]:
    if not isinstance(value, dict):
        errors.append({"code": "SCHEMA_INVALID", "path": path, "message": "deve ser um mapa"})
        return {}
    return value


def _hex(value: Any) -> str:
    return value.strip().upper() if isinstance(value, str) else ""


def _same_token(expected: Any, actual: Any, path: str, errors: list[dict[str, str]]) -> None:
    if isinstance(expected, str) and expected.startswith("#"):
        equal = _hex(expected) == _hex(actual)
    else:
        equal = expected == actual
    if not equal:
        errors.append({
            "code": "BRAND_TOKEN_MISMATCH",
            "path": path,
            "message": f"esperado {expected!r}, encontrado {actual!r}",
        })


def _require_bool(data: Any, path: str, expected: bool, code: str,
                  errors: list[dict[str, str]]) -> None:
    actual = _dig(data, path)
    if actual is not expected:
        errors.append({
            "code": code,
            "path": path,
            "message": f"esperado {str(expected).lower()}, encontrado {actual!r}",
        })


def _normalize(value: str) -> str:
    decomposed = unicodedata.normalize("NFKD", value.casefold())
    without_accents = "".join(char for char in decomposed if not unicodedata.combining(char))
    return re.sub(r"\s+", " ", without_accents).strip()


def _iter_strings(value: Any, path: str = ""):
    if isinstance(value, str):
        yield path or "$", value
    elif isinstance(value, dict):
        for key, child in value.items():
            if str(key).casefold() in {
                "id", "mediaid", "compositionid", "path", "src", "url", "project",
                "profiles", "profile", "motionintent", "narrativefunction", "type",
                "origin", "license", "kind", "surface",
            }:
                continue
            yield from _iter_strings(child, f"{path}.{key}" if path else str(key))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from _iter_strings(child, f"{path}[{index}]")


class _VisibleText(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self._ignored = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in ("script", "style"):
            self._ignored += 1
        for key, value in attrs:
            if value and key.lower() in ("alt", "aria-label", "title", "placeholder"):
                self.parts.append(value)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in ("script", "style") and self._ignored:
            self._ignored -= 1

    def handle_data(self, data: str) -> None:
        if not self._ignored and data.strip():
            self.parts.append(data)


def validate_config(frame: dict[str, Any], brand: dict[str, Any],
                    guardrails: dict[str, Any]) -> list[dict[str, str]]:
    errors: list[dict[str, str]] = []
    frame_colors = _mapping(_dig(frame, "colors"), "frame.colors", errors)
    brand_colors = _mapping(_dig(brand, "palette"), "brand.palette", errors)
    for key in ("background", "surface", "primary", "secondary", "accent", "textPrimary", "textMuted"):
        _same_token(_dig(frame_colors, key), _dig(brand_colors, key),
                    f"colors.{key}", errors)

    for key in ("fontFamily", "titleWeight", "bodyWeight"):
        _same_token(_dig(frame, f"typography.{key}"), _dig(brand, f"typography.{key}"),
                    f"typography.{key}", errors)

    frame_header = _mapping(_dig(frame, "components.headerOverlay"),
                            "frame.components.headerOverlay", errors)
    brand_header = _mapping(_dig(brand, "headerOverlay"), "brand.headerOverlay", errors)
    _require_bool(frame_header, "enabled", True, "BRAND_TOKEN_MISMATCH", errors)
    _require_bool(brand_header, "enabled", True, "BRAND_TOKEN_MISMATCH", errors)
    _same_token(_dig(frame_header, "label"), _dig(brand_header, "label"),
                "components.headerOverlay.label", errors)
    _same_token(_dig(frame_header, "badge"), _dig(brand_header, "badgeText"),
                "components.headerOverlay.badge", errors)
    _same_token(_dig(frame_header, "bg"), _dig(brand_header, "bgColor"),
                "components.headerOverlay.bg", errors)
    _same_token(_dig(frame_header, "text"), _dig(brand_header, "textColor"),
                "components.headerOverlay.text", errors)
    _same_token(_dig(frame_colors, "headerBg"), _dig(brand_header, "bgColor"),
                "colors.headerBg", errors)

    _require_bool(frame, "audio.allowAudioTrack", False, "AUDIO_POLICY_VIOLATION", errors)
    _require_bool(frame, "audio.requireExternalNarration", True, "CLEAN_POLICY_VIOLATION", errors)
    if _dig(frame, "audio.ffmpegFlag") != "-an":
        errors.append({"code": "CLEAN_POLICY_VIOLATION", "path": "audio.ffmpegFlag",
                       "message": "a exportacao deve usar -an"})
    _require_bool(frame, "captions.burnNarratedCaptions", False, "CLEAN_POLICY_VIOLATION", errors)
    _require_bool(frame, "captions.srtByDefault", False, "CLEAN_POLICY_VIOLATION", errors)
    _require_bool(frame, "captions.preserveGraphicTexts", True, "CLEAN_POLICY_VIOLATION", errors)
    _require_bool(frame, "captions.reserveCaptionBands", False, "CLEAN_POLICY_VIOLATION", errors)
    if _dig(frame, "captions.standard") != "clean":
        errors.append({"code": "CLEAN_POLICY_VIOLATION", "path": "captions.standard",
                       "message": "o padrao deve ser clean"})
    narration_dir = _dig(frame, "captions.narrationTxtDir")
    if not isinstance(narration_dir, str) or narration_dir.replace("\\", "/").rstrip("/") != "04-legendas":
        errors.append({"code": "CLEAN_POLICY_VIOLATION", "path": "captions.narrationTxtDir",
                       "message": "a narracao externa deve ficar em 04-legendas/"})

    _require_bool(guardrails, "audioPolicy.allowAudioTrack", False,
                  "AUDIO_POLICY_VIOLATION", errors)
    _require_bool(guardrails, "audioPolicy.requireExternalNarration", True,
                  "CLEAN_POLICY_VIOLATION", errors)
    _require_bool(guardrails, "audioPolicy.requireSrt", False,
                  "CLEAN_POLICY_VIOLATION", errors)
    if _dig(guardrails, "audioPolicy.ffmpegFlag") != "-an":
        errors.append({"code": "CLEAN_POLICY_VIOLATION", "path": "audioPolicy.ffmpegFlag",
                       "message": "a exportacao deve usar -an"})

    brand_audio = _dig(brand, "audioPolicy")
    if isinstance(brand_audio, dict):
        _require_bool(brand_audio, "allowAudioTrack", False, "AUDIO_POLICY_VIOLATION", errors)
        _require_bool(brand_audio, "requireExternalNarration", True,
                      "CLEAN_POLICY_VIOLATION", errors)
        _require_bool(brand_audio, "requireSrt", False, "CLEAN_POLICY_VIOLATION", errors)

    for key in ("forbiddenClaims", "forbiddenUiElements"):
        terms = _dig(guardrails, key)
        if not isinstance(terms, list) or not terms or not all(isinstance(t, str) and t.strip() for t in terms):
            errors.append({"code": "SCHEMA_INVALID", "path": f"guardrails.{key}",
                           "message": "deve ser uma lista nao vazia de termos"})
    return errors


def validate_copy(frame: dict[str, Any], brand: dict[str, Any],
                  guardrails: dict[str, Any], sources: list[tuple[str, Any]]) -> list[dict[str, str]]:
    del frame, brand
    terms: list[tuple[str, str]] = []
    for key in ("forbiddenClaims", "forbiddenUiElements"):
        for term in _dig(guardrails, key) or []:
            if isinstance(term, str) and term.strip():
                terms.append((key, _normalize(term)))
    errors: list[dict[str, str]] = []
    seen: set[tuple[str, str, str]] = set()
    for source_name, source_value in sources:
        for path, text in _iter_strings(source_value):
            normalized = _normalize(text)
            if not normalized:
                continue
            for category, term in terms:
                if term in normalized:
                    marker = (source_name, path, term)
                    if marker not in seen:
                        seen.add(marker)
                        errors.append({
                            "code": "GUARDRAILS_VIOLATION",
                            "path": f"{source_name}:{path}",
                            "message": f"termo proibido ({category}): {term!r} em {text!r}",
                        })
    return errors


def build_report(tenant: str, request: str | None, composition: str | None,
                 texts: list[str]) -> dict[str, Any]:
    frame_path = os.path.join(tenant, "frame.md")
    brand_path = os.path.join(tenant, "brand-kit.json")
    guardrails_path = os.path.join(tenant, "guardrails.json")
    frame = parse_frame_frontmatter(_read_text(frame_path, "frame.md"))
    brand = _load_json(brand_path, "brand-kit.json")
    guardrails = _load_json(guardrails_path, "guardrails.json")
    errors = validate_config(frame, brand, guardrails)

    sources: list[tuple[str, Any]] = []
    if request:
        request_data = _load_json(request, "VideoRequest")
        scenes = request_data.get("scenes")
        if not isinstance(scenes, list) or not scenes:
            errors.append({"code": "SCHEMA_INVALID", "path": "request.scenes",
                           "message": "deve ser uma lista nao vazia"})
        sources.append((request, request_data))
    if composition:
        parser = _VisibleText()
        parser.feed(_read_text(composition, "composicao HTML"))
        sources.append((composition, "\n".join(parser.parts)))
    sources.extend((f"--text[{index}]", text) for index, text in enumerate(texts, 1))
    errors.extend(validate_copy(frame, brand, guardrails, sources))

    return {
        "ok": not errors,
        "technicalOnly": True,
        "humanReviewRequired": True,
        "approvals": {"visual": False, "editorial": False, "commercial": False},
        "checkedFiles": [frame_path, brand_path, guardrails_path]
                        + ([request] if request else []) + ([composition] if composition else []),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Valida frame.md, brand-kit.json, guardrails.json, textos e politica VIDEO CLEAN."
    )
    parser.add_argument("--tenant", required=True, help="diretorio do tenant com os tres arquivos normativos")
    parser.add_argument("--request", help="VideoRequest JSON cujo texto sera inspecionado")
    parser.add_argument("--composition", help="HTML com texto visivel a inspecionar")
    parser.add_argument("--text", action="append", default=[], help="texto adicional a inspecionar")
    parser.add_argument("--json", action="store_true", help="emite relatorio JSON")
    args = parser.parse_args(argv)
    try:
        report = build_report(args.tenant, args.request, args.composition, args.text)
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
        print("OK: conformidade tecnica de marca e VIDEO CLEAN verificada.")
        print("Revisao visual, editorial e comercial humana continua obrigatoria.")
    else:
        for error in report["errors"]:
            print(f"[{error['code']}] {error['path']}: {error['message']}", file=sys.stderr)
        print(f"FALHOU: {len(report['errors'])} problema(s).", file=sys.stderr)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

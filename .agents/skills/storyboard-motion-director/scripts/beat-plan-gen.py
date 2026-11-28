#!/usr/bin/env python3
"""Converte VideoRequest v1 em beatPlan continuo e narracao TXT separada."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from typing import Any


class InputError(Exception):
    """Entrada ausente ou invalida."""


NARRATIVE_FUNCTIONS = {
    "hook", "context", "problem", "demonstration", "explanation", "proof",
    "transition", "cta", "closing",
}
MOTION_COMPONENTS = {
    "none": "editorial-static",
    "slow-zoom": "camera-dolly-zoom",
}
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_SAFE_INTEGER = 9007199254740991


def _read_request(path: str) -> dict[str, Any]:
    if not os.path.isfile(path):
        raise InputError(f"VideoRequest nao encontrado: {path}")
    try:
        with open(path, "r", encoding="utf-8-sig") as handle:
            data = json.load(handle)
    except json.JSONDecodeError as exc:
        raise InputError(f"VideoRequest JSON invalido: linha {exc.lineno}, coluna {exc.colno}: {exc.msg}") from exc
    except (OSError, UnicodeError) as exc:
        raise InputError(f"nao foi possivel ler o VideoRequest: {exc}") from exc
    if not isinstance(data, dict):
        raise InputError("VideoRequest deve ser um objeto JSON")
    return data


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _timestamp(milliseconds: int) -> str:
    seconds, millis = divmod(milliseconds, 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}.{millis:03d}"


def build_plan(request: dict[str, Any], plan_id: str | None = None,
               composition_prefix: str | None = None) -> tuple[dict[str, Any] | None, list[dict[str, str]]]:
    errors: list[dict[str, str]] = []
    if request.get("schemaVersion") != 1:
        errors.append({"code": "REQUEST_SCHEMA_VERSION", "path": "schemaVersion",
                       "message": "somente VideoRequest schemaVersion 1 e suportado"})
    request_id = request.get("id")
    if not _nonempty(request_id) or not KEBAB.fullmatch(request_id):
        errors.append({"code": "REQUEST_ID_INVALID", "path": "id",
                       "message": "id deve ser kebab-case"})
        request_id = "video-request"
    locale = request.get("locale", "pt-BR")
    if locale != "pt-BR":
        errors.append({"code": "REQUEST_LOCALE_INVALID", "path": "locale",
                       "message": "a narracao desta skill deve ser pt-BR"})
    resolved_plan_id = plan_id or f"{request_id}-beat-plan"
    if not KEBAB.fullmatch(resolved_plan_id):
        errors.append({"code": "PLAN_ID_INVALID", "path": "--plan-id",
                       "message": "plan-id deve ser kebab-case"})
    prefix = composition_prefix or request_id
    if not KEBAB.fullmatch(prefix):
        errors.append({"code": "COMPOSITION_PREFIX_INVALID", "path": "--composition-prefix",
                       "message": "composition-prefix deve ser kebab-case"})

    media = request.get("media")
    media_ids: set[str] = set()
    if not isinstance(media, list) or not media:
        errors.append({"code": "REQUEST_MEDIA_INVALID", "path": "media",
                       "message": "media deve ser uma lista nao vazia"})
    else:
        for index, item in enumerate(media):
            if not isinstance(item, dict) or not _nonempty(item.get("id")):
                errors.append({"code": "REQUEST_MEDIA_ID_INVALID", "path": f"media[{index}].id",
                               "message": "cada midia precisa de id"})
                continue
            media_id = item["id"]
            if media_id in media_ids:
                errors.append({"code": "REQUEST_MEDIA_ID_DUPLICATE", "path": f"media[{index}].id",
                               "message": f"id duplicado: {media_id}"})
            media_ids.add(media_id)

    scenes = request.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        errors.append({"code": "REQUEST_SCENES_INVALID", "path": "scenes",
                       "message": "scenes deve ser uma lista nao vazia"})
        scenes = []

    beat_plan: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    cursor_ms = 0
    for index, scene in enumerate(scenes):
        path = f"scenes[{index}]"
        if not isinstance(scene, dict):
            errors.append({"code": "REQUEST_SCENE_INVALID", "path": path,
                           "message": "cada cena deve ser um objeto"})
            continue
        scene_id = scene.get("id")
        if not _nonempty(scene_id) or not KEBAB.fullmatch(scene_id):
            errors.append({"code": "SCENE_ID_INVALID", "path": f"{path}.id",
                           "message": "id deve ser kebab-case"})
            scene_id = f"scene-{index + 1}"
        elif scene_id in seen_ids:
            errors.append({"code": "SCENE_ID_DUPLICATE", "path": f"{path}.id",
                           "message": f"id duplicado: {scene_id}"})
        seen_ids.add(scene_id)

        duration = scene.get("durationMs")
        if isinstance(duration, bool) or not isinstance(duration, int) or duration <= 0 or duration > MAX_SAFE_INTEGER:
            errors.append({"code": "SCENE_DURATION_INVALID", "path": f"{path}.durationMs",
                           "message": "durationMs deve ser inteiro positivo e seguro"})
            continue
        if cursor_ms + duration > MAX_SAFE_INTEGER:
            errors.append({"code": "PLAN_DURATION_OVERFLOW", "path": f"{path}.durationMs",
                           "message": "duracao total excede o limite seguro"})
            continue
        media_id = scene.get("mediaId")
        if not _nonempty(media_id) or media_id not in media_ids:
            errors.append({"code": "SCENE_MEDIA_UNKNOWN", "path": f"{path}.mediaId",
                           "message": f"mediaId ausente ou nao cadastrado: {media_id!r}"})
        caption = scene.get("caption")
        narration = scene.get("narration")
        if not _nonempty(caption):
            errors.append({"code": "SCENE_CAPTION_INVALID", "path": f"{path}.caption",
                           "message": "caption deve conter texto editorial"})
            caption = ""
        if not _nonempty(narration):
            errors.append({"code": "SCENE_NARRATION_INVALID", "path": f"{path}.narration",
                           "message": "narration deve conter o roteiro externo"})
            narration = ""
        title = scene.get("title") or caption
        if not _nonempty(title):
            errors.append({"code": "SCENE_TITLE_INVALID", "path": f"{path}.title",
                           "message": "title/caption deve conter texto"})
            title = ""

        narrative = scene.get("narrativeFunction", "context")
        if narrative not in NARRATIVE_FUNCTIONS:
            errors.append({"code": "SCENE_NARRATIVE_FUNCTION_INVALID", "path": f"{path}.narrativeFunction",
                           "message": f"funcao narrativa nao suportada: {narrative!r}"})
            narrative = "context"
        motion = scene.get("motionIntent", "none")
        if motion not in MOTION_COMPONENTS:
            errors.append({"code": "SCENE_MOTION_INTENT_INVALID", "path": f"{path}.motionIntent",
                           "message": f"motionIntent {motion!r} fora do VideoRequest v1"})
            motion = "none"
        variables = scene.get("variables", {})
        if not isinstance(variables, dict):
            errors.append({"code": "SCENE_VARIABLES_INVALID", "path": f"{path}.variables",
                           "message": "variables deve ser um objeto"})
            variables = {}
        else:
            variables = dict(variables)
        variables.update({"mediaId": media_id, "caption": caption, "title": title})

        start_ms = cursor_ms
        end_ms = start_ms + duration
        cursor_ms = end_ms
        beat_plan.append({
            "beatId": scene_id,
            "sceneId": scene_id,
            "compositionId": f"{prefix}-{scene_id}",
            "order": index + 1,
            "startMs": start_ms,
            "durationMs": duration,
            "endMs": end_ms,
            "startSec": round(start_ms / 1000, 3),
            "endSec": round(end_ms / 1000, 3),
            "narrativeFunction": narrative,
            "motionIntent": motion,
            "component": MOTION_COMPONENTS[motion],
            "transition": scene.get("transition", "cut"),
            "variables": variables,
            "narration": narration,
        })

    if errors:
        return None, errors
    plan = {
        "schemaVersion": 1,
        "requestId": request_id,
        "planId": resolved_plan_id,
        "title": request.get("title", request_id),
        "locale": locale,
        "durationMs": cursor_ms,
        "durationSec": round(cursor_ms / 1000, 3),
        "beatPlan": beat_plan,
        "metadata": {
            "status": "draft",
            "generatedBy": "storyboard-motion-director/scripts/beat-plan-gen.py",
            "technicalOnly": True,
            "humanReviewRequired": True,
            "approvals": {"visual": False, "editorial": False, "commercial": False},
        },
    }
    return plan, []


def narration_text(plan: dict[str, Any]) -> str:
    lines = [f"Narracao — {plan.get('title', plan['requestId'])}", "Idioma: pt-BR", ""]
    for beat in plan["beatPlan"]:
        start = _timestamp(beat["startMs"])
        end = _timestamp(beat["endMs"])
        lines.extend([
            f"Cena {beat['order']}: {beat['sceneId']} [{start} – {end}]",
            beat["narration"].strip(),
            "",
        ])
    return "\n".join(lines).rstrip() + "\n"


def _atomic_write(path: str, content: str) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix=".hf004-", suffix=".tmp", dir=parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        os.replace(temporary, path)
    except BaseException:
        try:
            os.remove(temporary)
        except OSError:
            pass
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Converte video-request.json em beatPlan continuo; opcionalmente grava narracao TXT."
    )
    parser.add_argument("--input", required=True, help="VideoRequest JSON")
    parser.add_argument("--output", required=True, help="JSON de saida com beatPlan")
    parser.add_argument("--plan-id", help="id kebab-case do plano")
    parser.add_argument("--composition-prefix", help="prefixo kebab-case dos compositionId")
    parser.add_argument("--narration-txt", help="caminho opcional do roteiro PT-BR separado")
    parser.add_argument("--json", action="store_true", help="emite relatorio JSON")
    args = parser.parse_args(argv)
    try:
        request = _read_request(args.input)
        plan, errors = build_plan(request, args.plan_id, args.composition_prefix)
        if errors:
            report = {"ok": False, "errors": errors, "approvals": {
                "visual": False, "editorial": False, "commercial": False}}
            if args.json:
                print(json.dumps(report, ensure_ascii=False, indent=2))
            else:
                for error in errors:
                    print(f"[{error['code']}] {error['path']}: {error['message']}", file=sys.stderr)
            return 1
        assert plan is not None
        _atomic_write(args.output, json.dumps(plan, ensure_ascii=False, indent=2) + "\n")
        if args.narration_txt:
            _atomic_write(args.narration_txt, narration_text(plan))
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

    report = {
        "ok": True,
        "technicalOnly": True,
        "output": args.output,
        "narrationTxt": args.narration_txt,
        "beats": len(plan["beatPlan"]),
        "durationMs": plan["durationMs"],
        "humanReviewRequired": True,
        "approvals": plan["metadata"]["approvals"],
    }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"OK: {len(plan['beatPlan'])} beat(s), {plan['durationMs']} ms, gravados em {args.output}.")
        print("Plano tecnico draft; aprovacao visual, editorial e comercial nao concedida.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

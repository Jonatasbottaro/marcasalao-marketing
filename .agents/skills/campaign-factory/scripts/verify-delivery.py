#!/usr/bin/env python3
"""Verifica a entrega tecnica VIDEO CLEAN usando ffprobe e PNG/TXT via stdlib."""

from __future__ import annotations

import argparse
import binascii
import json
import os
import shutil
import struct
import subprocess
import sys
import zlib
from fractions import Fraction
from typing import Any


class InputError(Exception):
    """Entrada ou ferramenta indisponivel."""


def _number(value: Any, label: str) -> float:
    if isinstance(value, bool):
        raise ValueError(f"{label} invalido")
    result = float(value)
    if result != result or result in (float("inf"), float("-inf")):
        raise ValueError(f"{label} nao finito")
    return result


def _positive(value: Any, label: str) -> float:
    result = _number(value, label)
    if result <= 0:
        raise ValueError(f"{label} deve ser positivo")
    return result


def _probe(ffprobe: str, video: str) -> dict[str, Any]:
    executable = ffprobe
    if not os.path.isfile(executable):
        executable = shutil.which(ffprobe) or ""
    if not executable or not os.path.isfile(executable):
        raise InputError(f"ffprobe nao encontrado: {ffprobe}")
    command = [executable, "-v", "error", "-show_streams", "-show_format", "-of", "json", video]
    try:
        result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8",
                                errors="replace", timeout=30)
    except subprocess.TimeoutExpired as exc:
        raise InputError("ffprobe excedeu 30s ao inspecionar o MP4") from exc
    except OSError as exc:
        raise InputError(f"nao foi possivel executar ffprobe '{ffprobe}': {exc}") from exc
    if result.returncode != 0:
        detail = (result.stderr or "").strip() or f"exit {result.returncode}"
        raise InputError(f"ffprobe falhou ao inspecionar '{video}': {detail}")
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise InputError(f"ffprobe retornou JSON invalido: {exc.msg}") from exc
    if not isinstance(payload, dict):
        raise InputError("ffprobe retornou um objeto JSON inesperado")
    return payload


def _inspect_video(info: dict[str, Any], expected_width: int, expected_height: int,
                   expected_fps: float, expected_duration: float,
                   tolerance: float) -> tuple[dict[str, Any], list[dict[str, str]]]:
    errors: list[dict[str, str]] = []
    streams = info.get("streams")
    if not isinstance(streams, list):
        streams = []
        errors.append({"code": "FFPROBE_SCHEMA_INVALID", "message": "streams ausente ou invalido"})
    videos = [s for s in streams if isinstance(s, dict) and s.get("codec_type") == "video"]
    audios = [s for s in streams if isinstance(s, dict) and s.get("codec_type") == "audio"]
    if len(videos) != 1:
        errors.append({"code": "VIDEO_STREAM_COUNT", "message":
                       f"esperado 1 stream de video, encontrado {len(videos)}"})
    if audios:
        errors.append({"code": "AUDIO_STREAM_PRESENT", "message":
                       f"VIDEO CLEAN exige zero audio; encontrado {len(audios)} faixa(s)"})

    measured_width = measured_height = None
    measured_fps = None
    codec = pix_fmt = None
    if videos:
        video = videos[0]
        try:
            measured_width = int(video.get("width"))
            measured_height = int(video.get("height"))
        except (TypeError, ValueError):
            errors.append({"code": "VIDEO_GEOMETRY_INVALID", "message":
                           f"geometria invalida: {video.get('width')!r}x{video.get('height')!r}"})
        if (measured_width, measured_height) != (expected_width, expected_height):
            errors.append({"code": "VIDEO_GEOMETRY_MISMATCH", "message":
                           f"geometria {measured_width}x{measured_height}; esperado "
                           f"{expected_width}x{expected_height}"})
        codec = video.get("codec_name")
        pix_fmt = video.get("pix_fmt")
        if codec != "h264":
            errors.append({"code": "VIDEO_CODEC_MISMATCH", "message":
                           f"codec {codec!r}; esperado h264"})
        if pix_fmt != "yuv420p":
            errors.append({"code": "VIDEO_PIXEL_FORMAT", "message":
                           f"pix_fmt {pix_fmt!r}; esperado yuv420p"})
        rate = video.get("avg_frame_rate") or video.get("r_frame_rate") or "0/1"
        try:
            measured_fps = float(Fraction(str(rate)))
            if measured_fps <= 0:
                raise ValueError("fps nao positivo")
        except (ValueError, ZeroDivisionError):
            errors.append({"code": "VIDEO_FPS_INVALID", "message": f"fps invalido: {rate!r}"})
        if measured_fps is not None and abs(measured_fps - expected_fps) > 0.01:
            errors.append({"code": "VIDEO_FPS_MISMATCH", "message":
                           f"fps {measured_fps:.3f}; esperado {expected_fps:.3f}"})

    format_info = info.get("format") if isinstance(info.get("format"), dict) else {}
    duration_value = format_info.get("duration")
    if duration_value in (None, "N/A"):
        duration_value = videos[0].get("duration") if videos else None
    try:
        measured_duration = _positive(duration_value, "duracao do MP4")
    except (TypeError, ValueError):
        measured_duration = None
        errors.append({"code": "VIDEO_DURATION_INVALID", "message":
                       f"duracao invalida: {duration_value!r}"})
    if measured_duration is not None and abs(measured_duration - expected_duration) > tolerance:
        errors.append({"code": "VIDEO_DURATION_MISMATCH", "message":
                       f"duracao {measured_duration:.3f}s; esperada {expected_duration:.3f}s "
                       f"(tolerancia {tolerance:.3f}s)"})

    return ({
        "videoStreams": len(videos), "audioStreams": len(audios), "codec": codec,
        "pixelFormat": pix_fmt, "width": measured_width, "height": measured_height,
        "fps": measured_fps, "duration": measured_duration,
    }, errors)


def _inspect_png(path: str, expected_width: int, expected_height: int) -> tuple[dict[str, Any], list[dict[str, str]]]:
    try:
        with open(path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        return {}, [{"code": "PNG_READ_ERROR", "path": path, "message": str(exc)}]
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        return {}, [{"code": "PNG_SIGNATURE_INVALID", "path": path,
                     "message": "assinatura PNG ausente ou corrompida"}]
    offset = 8
    seen_ihdr = False
    seen_idat = False
    seen_iend = False
    width = height = None
    idat_parts: list[bytes] = []
    while offset + 12 <= len(data):
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk_type = data[offset + 4:offset + 8]
        end = offset + 12 + length
        if end > len(data):
            return {}, [{"code": "PNG_TRUNCATED", "path": path,
                         "message": f"chunk {chunk_type!r} truncado"}]
        payload = data[offset + 8:offset + 8 + length]
        stored_crc = struct.unpack(">I", data[offset + 8 + length:end])[0]
        computed_crc = binascii.crc32(chunk_type + payload) & 0xFFFFFFFF
        if stored_crc != computed_crc:
            return {}, [{"code": "PNG_CRC_INVALID", "path": path,
                         "message": f"CRC invalido no chunk {chunk_type!r}"}]
        if not seen_ihdr:
            if chunk_type != b"IHDR" or length != 13:
                return {}, [{"code": "PNG_IHDR_INVALID", "path": path,
                             "message": "o primeiro chunk deve ser IHDR com 13 bytes"}]
            width, height, bit_depth, color_type, compression, filtering, interlace = struct.unpack(
                ">IIBBBBB", payload
            )
            if width <= 0 or height <= 0:
                return {}, [{"code": "PNG_IHDR_INVALID", "path": path,
                             "message": "dimensoes do PNG devem ser positivas"}]
            allowed_depths = {0: (1, 2, 4, 8, 16), 2: (8, 16), 3: (1, 2, 4, 8),
                              4: (8, 16), 6: (8, 16)}
            if color_type not in allowed_depths or bit_depth not in allowed_depths[color_type]:
                return {}, [{"code": "PNG_IHDR_INVALID", "path": path,
                             "message": "profundidade de bits ou tipo de cor invalido"}]
            if compression != 0 or filtering != 0 or interlace not in (0, 1):
                return {}, [{"code": "PNG_IHDR_INVALID", "path": path,
                             "message": "metodos de compressao, filtro ou entrelacamento invalidos"}]
            seen_ihdr = True
        elif chunk_type == b"IDAT":
            seen_idat = True
            idat_parts.append(payload)
        elif chunk_type == b"IEND":
            if length != 0:
                return {}, [{"code": "PNG_IEND_INVALID", "path": path,
                             "message": "IEND deve ter comprimento zero"}]
            seen_iend = True
            offset = end
            break
        offset = end
    errors: list[dict[str, str]] = []
    if seen_idat:
        try:
            decoder = zlib.decompressobj()
            decompressed = decoder.decompress(b"".join(idat_parts)) + decoder.flush()
            if not decoder.eof or decoder.unused_data or not decompressed:
                raise zlib.error("fluxo zlib incompleto ou com dados excedentes")
        except zlib.error as exc:
            errors.append({"code": "PNG_IDAT_INVALID", "path": path,
                           "message": f"dados de imagem PNG invalidos: {exc}"})
    if not seen_ihdr or not seen_idat or not seen_iend:
        errors.append({"code": "PNG_CHUNKS_MISSING", "path": path,
                       "message": "PNG precisa conter IHDR, IDAT e IEND"})
    if (width, height) != (expected_width, expected_height):
        errors.append({"code": "PNG_GEOMETRY_MISMATCH", "path": path,
                       "message": f"geometria {width}x{height}; esperada "
                                  f"{expected_width}x{expected_height}"})
    return {"width": width, "height": height, "bytes": len(data)}, errors


def _files(directory: str, suffix: str) -> list[str]:
    if not os.path.isdir(directory):
        return []
    return sorted(os.path.join(root, name)
                  for root, _dirs, names in os.walk(directory)
                  for name in names if name.casefold().endswith(suffix))


def verify_delivery(delivery_dir: str, video: str | None, ffprobe: str,
                    width: int, height: int, fps: float, duration: float,
                    tolerance: float, png_dir: str | None,
                    min_pngs: int, narration_file: str | None) -> dict[str, Any]:
    if not os.path.isdir(delivery_dir):
        raise InputError(f"diretorio de entrega nao encontrado: {delivery_dir}")
    if video is None:
        candidates = _files(delivery_dir, ".mp4")
        if len(candidates) != 1:
            raise InputError(f"esperado 1 MP4 em {delivery_dir}, encontrado {len(candidates)}; use --video")
        video = candidates[0]
    if not os.path.isfile(video):
        raise InputError(f"MP4 nao encontrado: {video}")
    if not video.casefold().endswith(".mp4"):
        errors = [{"code": "VIDEO_EXTENSION_INVALID", "path": video,
                   "message": "a entrega principal deve ser MP4"}]
        return {"ok": False, "errors": errors, "technicalOnly": True,
                "humanReviewRequired": True, "approvals": {"visual": False, "commercial": False}}

    errors: list[dict[str, str]] = []
    inspection: dict[str, Any] = {}
    try:
        info = _probe(ffprobe, video)
        inspection, video_errors = _inspect_video(info, width, height, fps, duration, tolerance)
        errors.extend(video_errors)
    except InputError as exc:
        errors.append({"code": "FFPROBE_UNAVAILABLE", "path": video, "message": str(exc)})

    png_root = png_dir or delivery_dir
    pngs = _files(png_root, ".png")
    if len(pngs) < min_pngs:
        errors.append({"code": "PNG_COUNT_INSUFFICIENT", "path": png_root,
                       "message": f"esperados ao menos {min_pngs} PNG(s), encontrado {len(pngs)}"})
    png_reports = []
    for path in pngs:
        details, png_errors = _inspect_png(path, width, height)
        png_reports.append({"path": path, **details})
        errors.extend(png_errors)

    narration_dir = os.path.join(delivery_dir, "04-legendas")
    narrations = [narration_file] if narration_file else _files(narration_dir, ".txt")
    if not narrations:
        errors.append({"code": "NARRATION_TXT_MISSING", "path": narration_dir,
                       "message": "forneca o roteiro PT-BR separado em 04-legendas/"})
    narration_reports = []
    for path in narrations:
        try:
            with open(path, "r", encoding="utf-8-sig") as handle:
                text = handle.read()
            if not text.strip():
                raise ValueError("arquivo vazio")
            narration_reports.append({"path": path, "characters": len(text.strip())})
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append({"code": "NARRATION_TXT_INVALID", "path": path, "message": str(exc)})

    return {
        "ok": not errors,
        "technicalOnly": True,
        "humanReviewRequired": True,
        "reviewPending": ["ausencia de legendas narrativas queimadas", "qualidade visual", "aprovacao comercial"],
        "approvals": {"visual": False, "commercial": False},
        "video": {"path": video, **inspection},
        "pngs": png_reports,
        "narration": narration_reports,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verifica MP4 via ffprobe, geometria/fps/duracao, zero audio, PNGs e narracao TXT."
    )
    parser.add_argument("--delivery-dir", required=True, help="diretorio da entrega")
    parser.add_argument("--video", help="MP4 especifico; sem isso, exige exatamente um MP4 no diretorio")
    parser.add_argument("--ffprobe", default="ffprobe", help="caminho do ffprobe (padrao: PATH)")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--fps", type=float, default=30.0)
    parser.add_argument("--expected-duration", type=float, required=True, help="duracao esperada em segundos")
    parser.add_argument("--duration-tolerance", type=float, default=0.2)
    parser.add_argument("--png-dir", help="diretorio das provas PNG (padrao: delivery-dir)")
    parser.add_argument("--min-pngs", type=int, default=1)
    parser.add_argument("--narration-file", help="TXT especifico (padrao: 04-legendas/*.txt)")
    parser.add_argument("--json", action="store_true", help="emite relatorio JSON")
    args = parser.parse_args(argv)
    if args.width <= 0 or args.height <= 0 or args.fps <= 0 or args.expected_duration <= 0:
        print("ERRO: width, height, fps e expected-duration devem ser positivos.", file=sys.stderr)
        return 2
    if args.duration_tolerance < 0 or args.min_pngs < 0:
        print("ERRO: tolerancia e min-pngs nao podem ser negativos.", file=sys.stderr)
        return 2
    try:
        report = verify_delivery(args.delivery_dir, args.video, args.ffprobe, args.width,
                                 args.height, args.fps, args.expected_duration,
                                 args.duration_tolerance, args.png_dir, args.min_pngs,
                                 args.narration_file)
    except InputError as exc:
        if args.json:
            print(json.dumps({"ok": False, "technicalOnly": True,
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
        print("OK: MP4, PNGs e narracao TXT passaram na verificacao tecnica VIDEO CLEAN.")
        print("Revisao visual e aprovacao comercial humana continuam pendentes.")
    else:
        for error in report["errors"]:
            location = f" ({error['path']})" if error.get("path") else ""
            print(f"[{error['code']}]{location}: {error['message']}", file=sys.stderr)
        print(f"FALHOU: {len(report['errors'])} problema(s).", file=sys.stderr)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

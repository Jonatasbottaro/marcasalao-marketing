"""Validador audiovisual independente para composicoes e videos HyperFrames (PEND-AV-04).

Duas frentes complementares, acionaveis separadamente ou em conjunto:
  1. Auditoria estatica pre-render (--project-dir [--preset-json] [--guardrails]):
     - UTF-8 estrito em .html e .json do projeto (exclui .hyperframes/ e vendor/)
     - Bloqueio de U+FFFD e mojibake comum em PT-BR
     - Bloqueio de chaves duplas ({{ / }}) e tokens nao interpolados ({BG}, {PRIMARY}, ...)
     - Presenca de window.__timelines e ausencia de timeline vazia nas cenas
     - Validacao contra forbiddenClaims e forbiddenUiElements de guardrails.json
     - Consistencia de data-composition-variables (recusa id="placeholder")
  2. Auditoria visual pos-render (--video [--expected-duration] [--timestamps | --scenes-json]):
     - ffprobe: 1080x1920, duracao dentro da tolerancia (+/-0.25s), h264/yuv420p, 0 streams de audio
     - Extracao de quadros no ponto medio de cada cena via ffmpeg
     - Analise objetiva fora do header (y > 170px): % de area util distinta do fundo e desvio padrao de luminancia
     - Deteccao de colapso entre cenas consecutivas (diferenca media de pixels quase nula)

Saida deterministica: exit code 0 (PASS), 1 (FAIL), 2 (uso invalido).
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
DEFAULT_HEADER_HEIGHT = 170
DEFAULT_DURATION_TOLERANCE = 0.25
MIN_USEFUL_AREA_PCT = 3.0
MIN_LUMA_STDDEV = 8.0
MIN_CONSECUTIVE_SCENE_DIFF = 2.0

MOJIBAKE_PATTERNS = (
    "\ufffd",
    "Ã£",
    "Ã§",
    "Ã¡",
    "Ã©",
    "Ã­",
    "Ã³",
    "Ãº",
    "Ãª",
    "Ã´",
    "Ã¢",
    "Ãµ",
    "Ã‰",
    "Ãƒ",
    "Ã‡",
    "â€”",
    "â€“",
)

UNINTERPOLATED_TOKEN_RE = re.compile(r"\{[A-Z][A-Z0-9_]{1,30}\}")
DOUBLE_BRACE_RE = re.compile(r"\{\{|\}\}")
STYLE_BLOCK_RE = re.compile(r"<style\b[^>]*>(.*?)</style>", re.IGNORECASE | re.DOTALL)
SCRIPT_BLOCK_RE = re.compile(r"<script\b[^>]*>(.*?)</script>", re.IGNORECASE | re.DOTALL)
BODY_BLOCK_RE = re.compile(r"<body\b[^>]*>(.*?)</body>", re.IGNORECASE | re.DOTALL)
TAG_RE = re.compile(r"<[^>]+>")
DATA_VARS_RE = re.compile(
    r"""data-composition-variables\s*=\s*(?:'([^']*)'|"([^"]*)")""",
    re.IGNORECASE | re.DOTALL,
)
EMPTY_TIMELINE_TO_RE = re.compile(r"""tl\.to\(\s*\{\s*\}\s*,""")
REAL_TWEEN_RE = re.compile(r"""\btl\.(fromTo|from|to|set)\(\s*["'#.\[]""")


def _find_repo_root(start: Path | None = None) -> Path:
    cur = (start or Path.cwd()).resolve()
    for parent in (cur, *cur.parents):
        if (parent / "AGENTS.md").is_file():
            return parent
    return cur


def find_media_binary(name: str, repo_root: Path | None = None) -> str | None:
    root = _find_repo_root(repo_root)
    ext = ".exe" if os.name == "nt" else ""
    portable = root / ".workspace" / "tools" / "ffmpeg" / f"{name}{ext}"
    if portable.is_file():
        return str(portable)
    found = shutil.which(name)
    return found


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _extract_visible_text(html_text: str) -> str:
    cleaned = STYLE_BLOCK_RE.sub(" ", html_text)
    cleaned = SCRIPT_BLOCK_RE.sub(" ", cleaned)
    cleaned = TAG_RE.sub(" ", cleaned)
    cleaned = html.unescape(cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def _check_text_encoding_and_mojibake(path: Path, rel: str) -> tuple[str | None, list[dict[str, Any]]]:
    issues: list[dict[str, Any]] = []
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        issues.append({
            "code": "INVALID_UTF8",
            "file": rel,
            "message": f"Falha de decodificacao UTF-8 estrita: {exc}",
        })
        return None, issues

    for pat in MOJIBAKE_PATTERNS:
        if pat in text:
            code = "REPLACEMENT_CHAR_U_FFFD" if pat == "\ufffd" else "MOJIBAKE_DETECTED"
            issues.append({
                "code": code,
                "file": rel,
                "pattern": repr(pat),
                "message": f"Sequencia de encoding corrompida encontrada ({pat!r}).",
            })
            break

    return text, issues


def audit_project_static(
    project_dir: Path,
    preset_json_path: Path | None = None,
    guardrails_path: Path | None = None,
) -> dict[str, Any]:
    project_dir = project_dir.resolve()
    issues: list[dict[str, Any]] = []
    checked_files: list[str] = []
    declared_var_ids: set[str] = set()

    if not project_dir.is_dir():
        return {
            "ok": False,
            "projectDir": str(project_dir),
            "checkedFiles": [],
            "issues": [{"code": "PROJECT_DIR_MISSING", "file": str(project_dir), "message": "Diretorio nao encontrado."}],
        }

    forbidden_terms: list[tuple[str, str]] = []
    if guardrails_path is not None and guardrails_path.is_file():
        gdata = json.loads(guardrails_path.read_text(encoding="utf-8"))
        for term in gdata.get("forbiddenClaims", []):
            forbidden_terms.append(("FORBIDDEN_CLAIM", str(term)))
        for term in gdata.get("forbiddenUiElements", []):
            forbidden_terms.append(("FORBIDDEN_UI_ELEMENT", str(term)))

    excluded_dirs = {".hyperframes", "vendor", "node_modules", "__pycache__"}

    for path in sorted(project_dir.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(project_dir).parts
        if any(part in excluded_dirs for part in rel_parts):
            continue
        if path.suffix.lower() not in {".html", ".json"}:
            continue

        rel = path.relative_to(project_dir).as_posix()
        checked_files.append(rel)
        text, enc_issues = _check_text_encoding_and_mojibake(path, rel)
        issues.extend(enc_issues)
        if text is None:
            continue

        if path.suffix.lower() == ".json":
            try:
                json.loads(text)
            except json.JSONDecodeError as exc:
                issues.append({"code": "INVALID_JSON", "file": rel, "message": f"JSON invalido: {exc}"})
            continue

        # HTML checks
        body_match = BODY_BLOCK_RE.search(text)
        body_content = body_match.group(1) if body_match else text
        style_blocks = STYLE_BLOCK_RE.findall(text)
        body_no_script = SCRIPT_BLOCK_RE.sub(" ", body_content)

        for block_name, content in (("style", "\n".join(style_blocks)), ("body", body_no_script)):
            if DOUBLE_BRACE_RE.search(content):
                issues.append({
                    "code": "DOUBLE_BRACE_LEAK",
                    "file": rel,
                    "message": f"Chaves duplas '{{{{' ou '}}}}' encontradas em <{block_name}>.",
                })
            tok = UNINTERPOLATED_TOKEN_RE.search(content)
            if tok:
                issues.append({
                    "code": "UNINTERPOLATED_TEMPLATE_TOKEN",
                    "file": rel,
                    "token": tok.group(0),
                    "message": f"Token nao interpolado {tok.group(0)} encontrado em <{block_name}>.",
                })

        # Guardrails check on visible text
        if forbidden_terms:
            visible_lower = _extract_visible_text(text).lower()
            for code, term in forbidden_terms:
                if term.lower() in visible_lower:
                    issues.append({
                        "code": code,
                        "file": rel,
                        "term": term,
                        "message": f"Termo proibido pelos guardrails encontrado no texto visivel: {term!r}.",
                    })

        # Scene-specific checks (compositions/*.html)
        is_scene = len(rel_parts) >= 2 and rel_parts[0] == "compositions"
        if is_scene:
            if "window.__timelines" not in text:
                issues.append({
                    "code": "MISSING_TIMELINE_REGISTRATION",
                    "file": rel,
                    "message": "Cena nao registra timeline em window.__timelines.",
                })
            else:
                scripts = "\n".join(SCRIPT_BLOCK_RE.findall(text))
                has_real_tween = bool(REAL_TWEEN_RE.search(scripts))
                has_empty_to = bool(EMPTY_TIMELINE_TO_RE.search(scripts))
                if not has_real_tween and has_empty_to:
                    issues.append({
                        "code": "EMPTY_SCENE_TIMELINE",
                        "file": rel,
                        "message": "Cena possui apenas timeline vazia tl.to({}, ...), sem animacao real.",
                    })

            var_match = DATA_VARS_RE.search(text)
            if not var_match:
                issues.append({
                    "code": "MISSING_COMPOSITION_VARIABLES",
                    "file": rel,
                    "message": "Atributo data-composition-variables ausente na cena.",
                })
            else:
                raw_vars = var_match.group(1) if var_match.group(1) is not None else var_match.group(2)
                try:
                    parsed_vars = json.loads(raw_vars)
                    if not isinstance(parsed_vars, list) or not parsed_vars:
                        issues.append({
                            "code": "INVALID_COMPOSITION_VARIABLES",
                            "file": rel,
                            "message": "data-composition-variables deve ser uma lista JSON nao vazia.",
                        })
                    else:
                        for entry in parsed_vars:
                            vid = str(entry.get("id", "")) if isinstance(entry, dict) else ""
                            if vid == "placeholder" or not vid:
                                issues.append({
                                    "code": "PLACEHOLDER_VARIABLE_FORBIDDEN",
                                    "file": rel,
                                    "message": "Variavel dummy 'placeholder' ou sem id encontrada em data-composition-variables.",
                                })
                            else:
                                declared_var_ids.add(vid)
                except json.JSONDecodeError as exc:
                    issues.append({
                        "code": "INVALID_COMPOSITION_VARIABLES_JSON",
                        "file": rel,
                        "message": f"JSON invalido em data-composition-variables: {exc}",
                    })

    if preset_json_path is not None and preset_json_path.is_file():
        pdata = json.loads(preset_json_path.read_text(encoding="utf-8"))
        expected_ids = [
            str(p["id"]) for p in pdata.get("parameters", []) if isinstance(p, dict) and p.get("id")
        ] + [
            str(m["id"]) for m in pdata.get("mediaSlots", []) if isinstance(m, dict) and m.get("id")
        ]
        missing = [eid for eid in expected_ids if eid not in declared_var_ids]
        if missing:
            issues.append({
                "code": "PRESET_VARIABLES_UNDECLARED",
                "file": preset_json_path.name,
                "missing": missing,
                "message": f"Variaveis/slots do preset nao declaradas nas cenas HTML: {', '.join(missing)}.",
            })

    return {
        "ok": len(issues) == 0,
        "projectDir": str(project_dir),
        "checkedFilesCount": len(checked_files),
        "declaredVariablesCount": len(declared_var_ids),
        "issues": issues,
    }


def analyze_rgb_frame(
    rgb_bytes: bytes,
    width: int,
    height: int,
    header_height: int = DEFAULT_HEADER_HEIGHT,
) -> dict[str, Any]:
    expected_len = width * height * 3
    if len(rgb_bytes) < expected_len:
        raise ValueError(f"Buffer RGB incompleto: esperado {expected_len}, recebido {len(rgb_bytes)}")

    start_y = max(0, min(header_height, height - 1))
    offset = start_y * width * 3
    mv = memoryview(rgb_bytes)[offset:expected_len]
    total_pixels = width * (height - start_y)

    # Quantize to 8-step buckets to find predominant background color robustly
    counts: Counter[tuple[int, int, int]] = Counter()
    step = 4  # sample 1/4 of pixels for background mode detection
    for i in range(0, len(mv), 3 * step):
        r, g, b = mv[i], mv[i + 1], mv[i + 2]
        counts[(r >> 3, g >> 3, b >> 3)] += 1

    bg_bucket, _ = counts.most_common(1)[0]
    bg_r = bg_bucket[0] * 8 + 4
    bg_g = bg_bucket[1] * 8 + 4
    bg_b = bg_bucket[2] * 8 + 4

    distinct = 0
    luma_sum = 0.0
    luma_sq_sum = 0.0

    for i in range(0, len(mv), 3):
        r = mv[i]
        g = mv[i + 1]
        b = mv[i + 2]
        if abs(r - bg_r) + abs(g - bg_g) + abs(b - bg_b) > 24:
            distinct += 1
        luma = 0.299 * r + 0.587 * g + 0.114 * b
        luma_sum += luma
        luma_sq_sum += luma * luma

    mean_luma = luma_sum / total_pixels
    variance = max(0.0, (luma_sq_sum / total_pixels) - (mean_luma * mean_luma))
    stddev = math.sqrt(variance)
    useful_pct = (distinct / total_pixels) * 100.0

    return {
        "bgRgb": [bg_r, bg_g, bg_b],
        "usefulAreaPct": round(useful_pct, 2),
        "lumaMean": round(mean_luma, 2),
        "lumaStddev": round(stddev, 2),
        "analyzedPixels": total_pixels,
        "roiRgb": bytes(mv),
    }


def mean_rgb_diff(buf_a: bytes, buf_b: bytes) -> float:
    n = min(len(buf_a), len(buf_b))
    if n == 0:
        return 0.0
    # Sample every 3rd channel stride for speed on large buffers
    total = 0
    count = 0
    for i in range(0, n, 3):
        total += abs(buf_a[i] - buf_b[i]) + abs(buf_a[i + 1] - buf_b[i + 1]) + abs(buf_a[i + 2] - buf_b[i + 2])
        count += 3
    return round(total / count, 2) if count else 0.0


def probe_video_metadata(video_path: Path, ffprobe_bin: str) -> dict[str, Any]:
    proc = subprocess.run(
        [
            ffprobe_bin,
            "-v", "error",
            "-show_entries", "stream=codec_type,codec_name,pix_fmt,width,height,r_frame_rate",
            "-show_entries", "format=duration,size",
            "-of", "json",
            str(video_path),
        ],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe falhou (exit {proc.returncode}): {proc.stderr.strip()}")
    return json.loads(proc.stdout)


def extract_frame_rgb_and_png(
    video_path: Path,
    timestamp: float,
    ffmpeg_bin: str,
    save_png_path: Path | None = None,
    analysis_width: int = 270,
    analysis_height: int = 480,
) -> bytes:
    if save_png_path is not None:
        save_png_path.parent.mkdir(parents=True, exist_ok=True)
        proc_png = subprocess.run(
            [
                ffmpeg_bin,
                "-y",
                "-v", "error",
                "-ss", f"{timestamp:.3f}",
                "-i", str(video_path),
                "-frames:v", "1",
                str(save_png_path),
            ],
            capture_output=True,
            timeout=60,
            check=False,
        )
        if proc_png.returncode != 0:
            raise RuntimeError(f"ffmpeg falhou ao salvar PNG em {timestamp}s: {proc_png.stderr.decode('utf-8', 'replace')}")

    proc_rgb = subprocess.run(
        [
            ffmpeg_bin,
            "-v", "error",
            "-ss", f"{timestamp:.3f}",
            "-i", str(video_path),
            "-frames:v", "1",
            "-vf", f"scale={analysis_width}:{analysis_height}",
            "-f", "rawvideo",
            "-pix_fmt", "rgb24",
            "-",
        ],
        capture_output=True,
        timeout=60,
        check=False,
    )
    if proc_rgb.returncode != 0:
        raise RuntimeError(f"ffmpeg falhou ao extrair RGB em {timestamp}s: {proc_rgb.stderr.decode('utf-8', 'replace')}")
    return proc_rgb.stdout


def audit_video_post_render(
    video_path: Path,
    expected_duration: float | None = None,
    timestamps: list[float] | None = None,
    scene_names: list[str] | None = None,
    save_frames_dir: Path | None = None,
    header_height: int = DEFAULT_HEADER_HEIGHT,
    duration_tolerance: float = DEFAULT_DURATION_TOLERANCE,
    ffprobe_data: dict[str, Any] | None = None,
    frame_buffers: list[tuple[float, bytes, int, int]] | None = None,
) -> dict[str, Any]:
    video_path = video_path.resolve()
    issues: list[dict[str, Any]] = []

    if ffprobe_data is None:
        if not video_path.is_file():
            return {
                "ok": False,
                "video": str(video_path),
                "issues": [{"code": "VIDEO_NOT_FOUND", "message": "Arquivo MP4 nao encontrado."}],
            }
        ffprobe_bin = find_media_binary("ffprobe")
        if not ffprobe_bin:
            return {
                "ok": False,
                "video": str(video_path),
                "issues": [{"code": "FFPROBE_NOT_FOUND", "message": "ffprobe nao encontrado no ambiente."}],
            }
        ffprobe_data = probe_video_metadata(video_path, ffprobe_bin)

    streams = ffprobe_data.get("streams", [])
    video_streams = [s for s in streams if s.get("codec_type") == "video"]
    audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
    fmt = ffprobe_data.get("format", {})
    duration = float(fmt.get("duration", 0.0))

    if not video_streams:
        issues.append({"code": "NO_VIDEO_STREAM", "message": "Nenhuma faixa de video encontrada."})
        vstream: dict[str, Any] = {}
    else:
        vstream = video_streams[0]
        w, h = int(vstream.get("width", 0)), int(vstream.get("height", 0))
        if (w, h) != (1080, 1920):
            issues.append({"code": "INVALID_RESOLUTION", "message": f"Resolucao esperada 1080x1920, obtida {w}x{h}."})
        if vstream.get("codec_name") != "h264":
            issues.append({"code": "INVALID_CODEC", "message": f"Codec esperado h264, obtido {vstream.get('codec_name')}."})
        if vstream.get("pix_fmt") not in (None, "yuv420p"):
            issues.append({"code": "INVALID_PIX_FMT", "message": f"pix_fmt esperado yuv420p, obtido {vstream.get('pix_fmt')}."})

    if len(audio_streams) != 0:
        issues.append({
            "code": "AUDIO_STREAM_FORBIDDEN",
            "message": f"VIDEO CLEAN exige 0 streams de audio, encontrados {len(audio_streams)}.",
        })

    if expected_duration is not None and abs(duration - expected_duration) > duration_tolerance:
        issues.append({
            "code": "DURATION_OUT_OF_TOLERANCE",
            "message": f"Duracao obtida {duration:.3f}s fora de {expected_duration:.3f}s +/- {duration_tolerance:.2f}s.",
        })

    # Scene frame analysis
    scene_results: list[dict[str, Any]] = []
    prev_roi: bytes | None = None

    if frame_buffers is not None:
        extracted = frame_buffers
    else:
        extracted = []
        if timestamps:
            ffmpeg_bin = find_media_binary("ffmpeg")
            if not ffmpeg_bin:
                issues.append({"code": "FFMPEG_NOT_FOUND", "message": "ffmpeg nao encontrado para extrair quadros."})
            else:
                for idx, ts in enumerate(timestamps):
                    label = scene_names[idx] if scene_names and idx < len(scene_names) else f"scene-{idx + 1:02d}"
                    png_path = (save_frames_dir / f"{idx + 1:02d}-{label}.png") if save_frames_dir else None
                    rgb = extract_frame_rgb_and_png(video_path, ts, ffmpeg_bin, save_png_path=png_path)
                    extracted.append((ts, rgb, 270, 480))

    for idx, (ts, rgb, fw, fh) in enumerate(extracted):
        label = scene_names[idx] if scene_names and idx < len(scene_names) else f"scene-{idx + 1:02d}"
        scaled_header = int(round(header_height * (fh / 1920.0)))
        metrics = analyze_rgb_frame(rgb, fw, fh, header_height=scaled_header)
        roi = metrics.pop("roiRgb")
        diff_prev = mean_rgb_diff(prev_roi, roi) if prev_roi is not None else None
        prev_roi = roi

        scene_issues: list[str] = []
        if metrics["usefulAreaPct"] < MIN_USEFUL_AREA_PCT:
            scene_issues.append("EMPTY_OR_SOLID_FRAME")
            issues.append({
                "code": "EMPTY_OR_SOLID_FRAME",
                "scene": label,
                "timestamp": ts,
                "message": f"Cena {label} ({ts}s) com area util baixa ({metrics['usefulAreaPct']}% < {MIN_USEFUL_AREA_PCT}%).",
            })
        if metrics["lumaStddev"] < MIN_LUMA_STDDEV:
            scene_issues.append("LOW_VISUAL_VARIANCE")
            issues.append({
                "code": "LOW_VISUAL_VARIANCE",
                "scene": label,
                "timestamp": ts,
                "message": f"Cena {label} ({ts}s) com variancia visual baixa (stddev {metrics['lumaStddev']} < {MIN_LUMA_STDDEV}).",
            })
        if diff_prev is not None and diff_prev < MIN_CONSECUTIVE_SCENE_DIFF:
            scene_issues.append("CONSECUTIVE_SCENE_COLLAPSE")
            issues.append({
                "code": "CONSECUTIVE_SCENE_COLLAPSE",
                "scene": label,
                "timestamp": ts,
                "message": f"Cena {label} ({ts}s) colapsou com a cena anterior (diff {diff_prev} < {MIN_CONSECUTIVE_SCENE_DIFF}).",
            })

        scene_results.append({
            "scene": label,
            "timestamp": ts,
            "usefulAreaPct": metrics["usefulAreaPct"],
            "lumaMean": metrics["lumaMean"],
            "lumaStddev": metrics["lumaStddev"],
            "diffFromPrev": diff_prev,
            "verdict": "PASS" if not scene_issues else "FAIL",
            "issues": scene_issues,
        })

    return {
        "ok": len(issues) == 0,
        "video": str(video_path),
        "sha256": sha256_file(video_path) if video_path.is_file() else None,
        "metadata": {
            "width": int(vstream.get("width", 0)) if vstream else 0,
            "height": int(vstream.get("height", 0)) if vstream else 0,
            "codec": vstream.get("codec_name"),
            "pixFmt": vstream.get("pix_fmt"),
            "duration": round(duration, 3),
            "audioStreams": len(audio_streams),
            "videoClean": len(audio_streams) == 0,
        },
        "scenes": scene_results,
        "issues": issues,
    }


def _load_timestamps_from_scenes_json(path: Path) -> tuple[list[float], list[str], float | None]:
    data = json.loads(path.read_text(encoding="utf-8"))
    scenes = data.get("scenes", data if isinstance(data, list) else [])
    timestamps: list[float] = []
    names: list[str] = []
    cursor = 0.0
    for sc in scenes:
        dur_ms = float(sc.get("durationMs", 0))
        dur_s = dur_ms / 1000.0 if dur_ms > 0 else float(sc.get("duration", 0))
        timestamps.append(round(cursor + dur_s / 2.0, 3))
        names.append(str(sc.get("id", f"scene-{len(names) + 1}")))
        cursor += dur_s
    return timestamps, names, (round(cursor, 3) if cursor > 0 else None)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validador audiovisual independente para HyperFrames (PEND-AV-04).")
    parser.add_argument("--project-dir", type=Path, help="Diretorio do projeto HyperFrames para auditoria estatica.")
    parser.add_argument("--preset-json", type=Path, help="JSON de contrato do preset (ex.: presets/<id>/1.0.0.json).")
    parser.add_argument("--guardrails", type=Path, help="JSON de guardrails do tenant (ex.: tenants/marca-salao/guardrails.json).")
    parser.add_argument("--video", type=Path, help="Arquivo MP4 renderizado para auditoria visual pos-render.")
    parser.add_argument("--expected-duration", type=float, help="Duracao esperada do video em segundos.")
    parser.add_argument("--duration-tolerance", type=float, default=DEFAULT_DURATION_TOLERANCE)
    parser.add_argument("--timestamps", type=str, help="Lista CSV de timestamps em segundos (ex.: 1.5,4.5,8.0).")
    parser.add_argument("--scenes-json", type=Path, help="JSON com lista de cenas (preset 1.0.0.json ou similar).")
    parser.add_argument("--save-frames-dir", type=Path, help="Diretorio para salvar PNGs extraidos por cena.")
    parser.add_argument("--header-height", type=int, default=DEFAULT_HEADER_HEIGHT)
    parser.add_argument("--json", action="store_true", help="Imprime relatorio em JSON no stdout.")
    args = parser.parse_args(argv)

    if not args.project_dir and not args.video:
        parser.error("Informe ao menos --project-dir ou --video.")

    report: dict[str, Any] = {"schemaVersion": SCHEMA_VERSION, "ok": True}

    if args.project_dir:
        static_res = audit_project_static(args.project_dir, args.preset_json, args.guardrails)
        report["static"] = static_res
        if not static_res["ok"]:
            report["ok"] = False

    if args.video:
        timestamps: list[float] | None = None
        scene_names: list[str] | None = None
        expected_dur = args.expected_duration
        if args.scenes_json:
            ts_list, names, total_dur = _load_timestamps_from_scenes_json(args.scenes_json)
            timestamps = ts_list
            scene_names = names
            if expected_dur is None:
                expected_dur = total_dur
        if args.timestamps:
            timestamps = [float(x.strip()) for x in args.timestamps.split(",") if x.strip()]
        video_res = audit_video_post_render(
            args.video,
            expected_duration=expected_dur,
            timestamps=timestamps,
            scene_names=scene_names,
            save_frames_dir=args.save_frames_dir,
            header_height=args.header_height,
            duration_tolerance=args.duration_tolerance,
        )
        report["video"] = video_res
        if not video_res["ok"]:
            report["ok"] = False

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        status = "PASS" if report["ok"] else "FAIL"
        print(f"[validate_hyperframes_visual] {status}")
        if "static" in report:
            print(f"  static: ok={report['static']['ok']} issues={len(report['static']['issues'])}")
        if "video" in report:
            print(f"  video:  ok={report['video']['ok']} issues={len(report['video']['issues'])}")

    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

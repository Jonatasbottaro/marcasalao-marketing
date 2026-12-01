"""Contratos executaveis das seis skills proprias HyperFrames (HF-004)."""

from __future__ import annotations

import ast
import binascii
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SKILLS_ROOT = ROOT / ".agents" / "skills"
DOCS_SKILLS_ROOT = ROOT / "docs" / "hyperframes-criativo" / "skills-proprias"
WORKSPACE_TMP = ROOT / ".workspace" / "tmp"
os.makedirs(WORKSPACE_TMP, exist_ok=True)

SKILLS = (
    "brand-visual-compliance",
    "campaign-factory",
    "creative-director",
    "motion-quality-reviewer",
    "registry-scout",
    "storyboard-motion-director",
)
SCRIPTS = {
    "brand-visual-compliance": "validate-brand.py",
    "campaign-factory": "verify-delivery.py",
    "motion-quality-reviewer": "check-motion.py",
    "registry-scout": "update-lock.py",
    "storyboard-motion-director": "beat-plan-gen.py",
}
RESOURCES = {
    "brand-visual-compliance": ("scripts/validate-brand.py", "references/guardrails-checklist.md"),
    "campaign-factory": ("scripts/verify-delivery.py", "references/pipeline-recipes.md"),
    "creative-director": ("references/brand-tokens.md", "references/direcao-template.md"),
    "motion-quality-reviewer": ("scripts/check-motion.py", "references/assertion-snippets.md"),
    "registry-scout": ("scripts/update-lock.py", "references/catalog-filter.md"),
    "storyboard-motion-director": ("scripts/beat-plan-gen.py", "references/motion-intent-map.md"),
}


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise AssertionError(f"frontmatter ausente: {path}")
    end = lines.index("---", 1)
    fields: dict[str, str] = {}
    for line in lines[1:end]:
        if not line or line.startswith("#"):
            continue
        if line[0].isspace() or ":" not in line:
            raise AssertionError(f"frontmatter fora do subconjunto simples: {path}: {line!r}")
        key, raw = line.split(":", 1)
        if key in fields:
            raise AssertionError(f"chave duplicada: {path}: {key}")
        value = raw.strip()
        if value.startswith('"'):
            value = json.loads(value)
        fields[key] = value
    return fields


def png_bytes(width: int, height: int) -> bytes:
    def chunk(kind: bytes, payload: bytes) -> bytes:
        checksum = binascii.crc32(kind + payload) & 0xFFFFFFFF
        return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", checksum)

    scanlines = b"".join(b"\x00" + b"\x10\x20\x30" * width for _ in range(height))
    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(scanlines)) + chunk(b"IEND", b"")


class SkillContractTest(unittest.TestCase):
    def test_01_discovery_frontmatter_and_documentation_copies(self) -> None:
        discovered = {path.parent.name for path in SKILLS_ROOT.glob("*/SKILL.md")
                      if path.parent.name in SKILLS}
        self.assertEqual(discovered, set(SKILLS))
        for skill in SKILLS:
            with self.subTest(skill=skill):
                source = SKILLS_ROOT / skill / "SKILL.md"
                mirror = DOCS_SKILLS_ROOT / skill / "SKILL.md"
                fields = frontmatter(source)
                self.assertEqual(set(fields), {"name", "description"})
                self.assertEqual(fields["name"], skill)
                self.assertRegex(fields["name"], r"^[a-z0-9-]+$")
                self.assertTrue(fields["description"].strip())
                self.assertLessEqual(len(fields["description"]), 1024)
                self.assertNotIn("\n", fields["description"])
                self.assertEqual(source.read_bytes(), mirror.read_bytes())
                self.assertLess(len(source.read_text(encoding="utf-8").splitlines()), 500)

    def test_02_no_default_timed_subtitle_requirement(self) -> None:
        pattern = re.compile(r"(?i)(?:\brequireSrt\b|\.srt\b|\bSRT\b)")
        for skill in SKILLS:
            for base in (SKILLS_ROOT / skill, DOCS_SKILLS_ROOT / skill):
                for path in base.rglob("*.md"):
                    with self.subTest(path=str(path.relative_to(ROOT))):
                        self.assertIsNone(pattern.search(path.read_text(encoding="utf-8")))
            text = (SKILLS_ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("VIDEO CLEAN", text)
            self.assertIn("TXT", text)

    def test_03_referenced_resources_exist(self) -> None:
        for skill, resources in RESOURCES.items():
            for relative in resources:
                with self.subTest(skill=skill, resource=relative):
                    self.assertTrue((SKILLS_ROOT / skill / relative).is_file(), relative)
            text = (SKILLS_ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
            for token in re.findall(r"`([^`\n]+)`", text):
                candidate = token.strip()
                if candidate.startswith(("scripts/", "references/")) and " " not in candidate:
                    self.assertTrue((SKILLS_ROOT / skill / candidate).is_file(), candidate)
            self.assertNotIn("TODO:", text)

    def test_04_python_scripts_are_stdlib_and_have_help(self) -> None:
        for skill, filename in SCRIPTS.items():
            script = SKILLS_ROOT / skill / "scripts" / filename
            tree = ast.parse(script.read_text(encoding="utf-8"), filename=str(script))
            imports: set[str] = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports.update(alias.name.split(".")[0] for alias in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imports.add(node.module.split(".")[0])
            self.assertNotIn("PIL", imports)
            self.assertTrue(imports <= set(sys.stdlib_module_names) | {"__future__"}, imports)
            result = subprocess.run([sys.executable, "-B", str(script), "--help"],
                                    cwd=ROOT, capture_output=True, text=True,
                                    encoding="utf-8", errors="replace", timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("usage:", result.stdout.lower())
            self.assertNotIn("Traceback", result.stdout + result.stderr)


class ScriptFixtureTest(unittest.TestCase):
    def setUp(self) -> None:
        self._temporary = tempfile.TemporaryDirectory(prefix="hf004-skills-", dir=WORKSPACE_TMP)
        self.tmp = Path(self._temporary.name)
        self.addCleanup(self._temporary.cleanup)
        self.env = os.environ.copy()
        self.env.update({
            "TEMP": str(self.tmp), "TMP": str(self.tmp), "TMPDIR": str(self.tmp),
            "PYTHONDONTWRITEBYTECODE": "1",
        })

    def run_script(self, skill: str, *arguments: str, extra_env: dict[str, str] | None = None,
                   expected: int | None = 0) -> subprocess.CompletedProcess[str]:
        script = SKILLS_ROOT / skill / "scripts" / SCRIPTS[skill]
        env = self.env.copy()
        if extra_env:
            env.update(extra_env)
        result = subprocess.run([sys.executable, "-B", str(script), *map(str, arguments)],
                                cwd=ROOT, env=env, capture_output=True, text=True,
                                encoding="utf-8", errors="replace", timeout=30)
        self.assertNotIn("Traceback", result.stdout + result.stderr)
        if expected is not None:
            self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def copy_tenant(self) -> Path:
        destination = self.tmp / "tenant"
        destination.mkdir()
        source = ROOT / "tenants" / "marca-salao"
        for name in ("frame.md", "brand-kit.json", "guardrails.json"):
            shutil.copyfile(source / name, destination / name)
        return destination

    def safe_request(self) -> dict:
        return {
            "schemaVersion": 1,
            "id": "pedido-seguro",
            "title": "Campanha segura",
            "locale": "pt-BR",
            "media": [{"id": "midia", "path": "midia.png", "type": "image", "origin": "fixture"}],
            "scenes": [{
                "id": "abertura", "durationMs": 1500, "mediaId": "midia",
                "caption": "Agenda organizada", "title": "Agenda organizada",
                "narration": "Veja sua agenda com clareza.",
                "narrativeFunction": "hook", "motionIntent": "none",
            }],
        }

    def fake_ffprobe(self, payload: dict) -> tuple[Path, dict[str, str]]:
        fixture = self.tmp / "ffprobe-payload.json"
        write_json(fixture, payload)
        fake_python = self.tmp / "fake_ffprobe.py"
        fake_python.write_text(
            "import json, os, sys\n"
            "with open(os.environ['HF004_FAKE_FFPROBE'], encoding='utf-8') as handle:\n"
            "    payload = json.load(handle)\n"
            "json.dump(payload, sys.stdout)\n",
            encoding="utf-8",
        )
        if os.name == "nt":
            wrapper = self.tmp / "ffprobe.cmd"
            wrapper.write_text(f'@"{sys.executable}" "{fake_python}" %*\r\n', encoding="utf-8")
        else:
            wrapper = self.tmp / "ffprobe"
            wrapper.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{fake_python}" "$@"\n', encoding="utf-8")
            wrapper.chmod(0o755)
        return wrapper, {"HF004_FAKE_FFPROBE": str(fixture)}

    def delivery_fixture(self) -> tuple[Path, dict]:
        delivery = self.tmp / "delivery"
        delivery.mkdir()
        (delivery / "video.mp4").write_bytes(b"fixture mp4 inspecionado pelo ffprobe duble")
        (delivery / "prova.png").write_bytes(png_bytes(1080, 1920))
        narration = delivery / "04-legendas" / "narracao.txt"
        narration.parent.mkdir()
        narration.write_text("Cena 1 [00:00.000 - 00:02.000]\nAgenda organizada.\n", encoding="utf-8")
        payload = {
            "streams": [{
                "codec_type": "video", "codec_name": "h264", "width": 1080,
                "height": 1920, "avg_frame_rate": "30/1", "pix_fmt": "yuv420p",
                "duration": "2.0",
            }],
            "format": {"duration": "2.0"},
        }
        return delivery, payload

    def motion_fixture(self) -> Path:
        project = self.tmp / "motion-project"
        project.mkdir()
        (project / "index.html").write_text(
            '<div id="root" data-composition-id="host" data-duration="2">'
            '<div class="clip" data-composition-src="scene.html" data-start="0" '
            'data-duration="2" data-track-index="0"></div></div>'
            '<script>const tl = gsap.timeline({ paused: true }); tl.seek(0); '
            'window.__timelines = { host: tl };</script>', encoding="utf-8")
        write_json(project / "index.motion.json", {
            "duration": 2,
            "assertions": [{"kind": "appearsBy", "selector": "#headline", "bySec": 1}],
        })
        (project / "scene.html").write_text(
            '<div id="headline">Agenda</div><script>'
            'const tl = gsap.timeline({ paused: true }); tl.fromTo("#headline", '
            '{opacity: 0}, {opacity: 1, duration: 1}); tl.seek(0); '
            'window.__timelines = { scene: tl };</script>', encoding="utf-8")
        write_json(project / "scene.motion.json", {
            "duration": 2,
            "assertions": [{"kind": "staysInFrame", "selector": "#headline"}],
        })
        return project

    def test_05_brand_validation_blocks_forbidden_claims(self) -> None:
        tenant = self.copy_tenant()
        request = self.tmp / "request.json"
        write_json(request, self.safe_request())
        result = self.run_script("brand-visual-compliance", "--tenant", tenant,
                                 "--request", request, "--json")
        report = json.loads(result.stdout)
        self.assertTrue(report["ok"])
        self.assertFalse(report["approvals"]["visual"])
        self.assertFalse(report["approvals"]["commercial"])

        forbidden = self.safe_request()
        forbidden["scenes"][0]["caption"] = "Confirmação automática por WhatsApp"
        write_json(request, forbidden)
        result = self.run_script("brand-visual-compliance", "--tenant", tenant,
                                 "--request", request, "--json", expected=1)
        report = json.loads(result.stdout)
        self.assertIn("GUARDRAILS_VIOLATION", {error["code"] for error in report["errors"]})

    def test_06_brand_validation_blocks_token_and_clean_policy_drift(self) -> None:
        tenant = self.copy_tenant()
        request = self.tmp / "request.json"
        write_json(request, self.safe_request())
        brand_path = tenant / "brand-kit.json"
        brand = read_json(brand_path)
        brand["palette"]["primary"] = "#000000"
        write_json(brand_path, brand)
        result = self.run_script("brand-visual-compliance", "--tenant", tenant,
                                 "--request", request, "--json", expected=1)
        self.assertIn("BRAND_TOKEN_MISMATCH", {error["code"] for error in json.loads(result.stdout)["errors"]})

        shutil.copyfile(ROOT / "tenants" / "marca-salao" / "brand-kit.json", brand_path)
        frame_path = tenant / "frame.md"
        frame_path.write_text(frame_path.read_text(encoding="utf-8").replace(
            "burnNarratedCaptions: false", "burnNarratedCaptions: true"), encoding="utf-8")
        result = self.run_script("brand-visual-compliance", "--tenant", tenant,
                                 "--request", request, "--json", expected=1)
        self.assertIn("CLEAN_POLICY_VIOLATION", {error["code"] for error in json.loads(result.stdout)["errors"]})

        request.write_text("{invalid json", encoding="utf-8")
        result = self.run_script("brand-visual-compliance", "--tenant", tenant,
                                 "--request", request, "--json", expected=2)
        report = json.loads(result.stdout)
        self.assertEqual(report["errors"][0]["code"], "INPUT_ERROR")
        self.assertIn("JSON invalido", report["errors"][0]["message"])

    def test_07_delivery_accepts_clean_media_and_rejects_audio_geometry_fps_duration_png(self) -> None:
        delivery, payload = self.delivery_fixture()
        wrapper, env = self.fake_ffprobe(payload)
        arguments = ("--delivery-dir", delivery, "--expected-duration", "2",
                     "--width", "1080", "--height", "1920", "--fps", "30",
                     "--ffprobe", wrapper, "--json")
        result = self.run_script("campaign-factory", *arguments, extra_env=env)
        report = json.loads(result.stdout)
        self.assertTrue(report["ok"])
        self.assertEqual(report["video"]["audioStreams"], 0)
        self.assertTrue(report["humanReviewRequired"])
        self.assertFalse(report["approvals"]["commercial"])

        path_arguments = ("--delivery-dir", delivery, "--expected-duration", "2",
                          "--width", "1080", "--height", "1920", "--fps", "30", "--json")
        path_env = {**env, "PATH": str(self.tmp) + os.pathsep + self.env.get("PATH", "")}
        result = self.run_script("campaign-factory", *path_arguments, extra_env=path_env)
        self.assertTrue(json.loads(result.stdout)["ok"])

        payload["streams"].append({"codec_type": "audio", "codec_name": "aac"})
        write_json(Path(env["HF004_FAKE_FFPROBE"]), payload)
        result = self.run_script("campaign-factory", *arguments, extra_env=env, expected=1)
        self.assertIn("AUDIO_STREAM_PRESENT", {error["code"] for error in json.loads(result.stdout)["errors"]})

        payload["streams"].pop()
        payload["streams"][0]["width"] = 720
        write_json(Path(env["HF004_FAKE_FFPROBE"]), payload)
        result = self.run_script("campaign-factory", *arguments, extra_env=env, expected=1)
        self.assertIn("VIDEO_GEOMETRY_MISMATCH", {error["code"] for error in json.loads(result.stdout)["errors"]})

        payload["streams"][0]["width"] = 1080
        payload["streams"][0]["avg_frame_rate"] = "24/1"
        write_json(Path(env["HF004_FAKE_FFPROBE"]), payload)
        result = self.run_script("campaign-factory", *arguments, extra_env=env, expected=1)
        self.assertIn("VIDEO_FPS_MISMATCH", {error["code"] for error in json.loads(result.stdout)["errors"]})

        payload["streams"][0]["avg_frame_rate"] = "30/1"
        payload["format"]["duration"] = "3"
        write_json(Path(env["HF004_FAKE_FFPROBE"]), payload)
        result = self.run_script("campaign-factory", *arguments, extra_env=env, expected=1)
        self.assertIn("VIDEO_DURATION_MISMATCH", {error["code"] for error in json.loads(result.stdout)["errors"]})

        payload["format"]["duration"] = "2.0"
        write_json(Path(env["HF004_FAKE_FFPROBE"]), payload)
        (delivery / "prova.png").write_bytes(b"not a png")
        result = self.run_script("campaign-factory", *arguments, extra_env=env, expected=1)
        self.assertIn("PNG_SIGNATURE_INVALID", {error["code"] for error in json.loads(result.stdout)["errors"]})

        def chunk(kind: bytes, contents: bytes) -> bytes:
            checksum = binascii.crc32(kind + contents) & 0xFFFFFFFF
            return struct.pack(">I", len(contents)) + kind + contents + struct.pack(">I", checksum)

        ihdr = struct.pack(">IIBBBBB", 1080, 1920, 8, 2, 0, 0, 0)
        broken_png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
                      + chunk(b"IDAT", b"invalid zlib stream") + chunk(b"IEND", b""))
        (delivery / "prova.png").write_bytes(broken_png)
        result = self.run_script("campaign-factory", *arguments, extra_env=env, expected=1)
        self.assertIn("PNG_IDAT_INVALID", {error["code"] for error in json.loads(result.stdout)["errors"]})

    def test_08_delivery_fails_clearly_without_ffprobe(self) -> None:
        delivery, _payload = self.delivery_fixture()
        result = self.run_script("campaign-factory", "--delivery-dir", delivery,
                                 "--expected-duration", "2", "--ffprobe", self.tmp / "missing",
                                 "--json", expected=1)
        report = json.loads(result.stdout)
        self.assertIn("FFPROBE_UNAVAILABLE", {error["code"] for error in report["errors"]})
        self.assertIn("ffprobe", " ".join(error["message"] for error in report["errors"]).lower())

    def test_09_motion_accepts_sidecars_and_blocks_invalid_or_unseekable(self) -> None:
        project = self.motion_fixture()
        result = self.run_script("motion-quality-reviewer", "--project-dir", project, "--json")
        self.assertTrue(json.loads(result.stdout)["ok"])

        sidecar = project / "scene.motion.json"
        data = read_json(sidecar)
        data["assertions"] = [{"kind": "appearsBy", "selector": "#headline", "bySec": 3}]
        write_json(sidecar, data)
        result = self.run_script("motion-quality-reviewer", "--project-dir", project,
                                 "--json", expected=1)
        self.assertIn("MOTION_APPEARS_BY_INVALID",
                      {error["code"] for error in json.loads(result.stdout)["errors"]})

        data["assertions"] = [{"kind": "appearsBy", "selector": "#headline", "bySec": 1}]
        write_json(sidecar, data)
        html = project / "scene.html"
        html.write_text(html.read_text(encoding="utf-8").replace("paused: true", "paused: false"), encoding="utf-8")
        result = self.run_script("motion-quality-reviewer", "--project-dir", project,
                                 "--json", expected=1)
        self.assertIn("TIMELINE_NOT_SEEKABLE", {error["code"] for error in json.loads(result.stdout)["errors"]})

        html.write_text(html.read_text(encoding="utf-8").replace("paused: false", "paused: true"), encoding="utf-8")
        host = project / "index.html"
        host.write_text(host.read_text(encoding="utf-8").replace('data-start="0"', 'data-start="1"'),
                        encoding="utf-8")
        result = self.run_script("motion-quality-reviewer", "--project-dir", project,
                                 "--json", expected=1)
        self.assertIn("MOTION_TIMELINE_GAP", {error["code"] for error in json.loads(result.stdout)["errors"]})

    def test_10_beat_plan_is_contiguous_and_narration_is_separate(self) -> None:
        request = self.safe_request()
        second = dict(request["scenes"][0])
        second.update({"id": "demonstracao", "durationMs": 2500,
                       "narrativeFunction": "demonstration", "motionIntent": "slow-zoom"})
        request["scenes"].append(second)
        input_path = self.tmp / "video-request.json"
        output = self.tmp / "storyboard.json"
        narration = self.tmp / "04-legendas" / "narracao.txt"
        write_json(input_path, request)
        result = self.run_script("storyboard-motion-director", "--input", input_path,
                                 "--output", output, "--narration-txt", narration, "--json")
        self.assertTrue(json.loads(result.stdout)["ok"])
        plan = read_json(output)
        self.assertEqual([beat["startMs"] for beat in plan["beatPlan"]], [0, 1500])
        self.assertEqual([beat["endMs"] for beat in plan["beatPlan"]], [1500, 4000])
        self.assertEqual(plan["beatPlan"][1]["component"], "camera-dolly-zoom")
        self.assertFalse(plan["metadata"]["approvals"]["commercial"])
        self.assertIn("00:00:01.500", narration.read_text(encoding="utf-8"))

        request["scenes"][0]["durationMs"] = 0
        write_json(input_path, request)
        result = self.run_script("storyboard-motion-director", "--input", input_path,
                                 "--output", self.tmp / "invalid.json", "--json", expected=1)
        self.assertIn("SCENE_DURATION_INVALID", {error["code"] for error in json.loads(result.stdout)["errors"]})

    def test_11_registry_lock_updates_offline_and_rejects_unsafe_or_missing(self) -> None:
        project = self.tmp / "registry-project"
        component = project / "compositions" / "components" / "push-in.html"
        component.parent.mkdir(parents=True)
        component.write_text("<div>componente</div>\n", encoding="utf-8")
        lock = project / "hyperframes.lock.json"
        write_json(lock, {"compositions/components/push-in.html": "0" * 64})
        result = self.run_script("registry-scout", "--project-dir", project, "--check", "--json", expected=1)
        self.assertIn("LOCK_HASH_MISMATCH", {error["code"] for error in json.loads(result.stdout)["errors"]})

        result = self.run_script("registry-scout", "--project-dir", project, "--json")
        report = json.loads(result.stdout)
        self.assertTrue(report["offline"])
        self.assertFalse(report["networkUsed"])
        expected_hash = hashlib.sha256(component.read_bytes()).hexdigest()
        self.assertEqual(read_json(lock)["compositions/components/push-in.html"], expected_hash)
        self.run_script("registry-scout", "--project-dir", project, "--check", "--json")

        write_json(lock, {"../escape.html": "0" * 64})
        result = self.run_script("registry-scout", "--project-dir", project, "--check", "--json", expected=1)
        self.assertIn("LOCK_PATH_UNSAFE", {error["code"] for error in json.loads(result.stdout)["errors"]})

        write_json(lock, {"missing.html": "0" * 64})
        result = self.run_script("registry-scout", "--project-dir", project, "--check", "--json", expected=1)
        self.assertIn("LOCK_FILE_MISSING", {error["code"] for error in json.loads(result.stdout)["errors"]})

    def test_12_registry_skill_requires_local_wrapper_and_authorization(self) -> None:
        text = (SKILLS_ROOT / "registry-scout" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("renderers/hyperframes/scripts/hf.sh", text)
        self.assertIn("autorização explícita", text)
        self.assertIn("lock é exclusivamente local", text)
        self.assertIn("Não prometa", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)

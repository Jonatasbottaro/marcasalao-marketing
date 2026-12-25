"""Testes unitarios sinteticos para tools/validate_hyperframes_visual.py (PEND-AV-04)."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import validate_hyperframes_visual as vhv  # noqa: E402


VALID_SCENE_HTML = """<!doctype html>
<html lang="pt-BR"
  data-composition-id="demo-s1"
  data-composition-duration="3"
  data-composition-variables='[{"id":"titulo","type":"string","role":"content","label":"Titulo","default":"Agenda em dia"}]'
>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <div id="root" data-composition-id="demo-s1" data-duration="3" data-fps="30">
        <style>
          #root { --bg: #121620; --primary: #F5C107; color: #F5F7FA; background: var(--bg); }
          .titulo { color: var(--primary); }
        </style>
        <div class="titulo" id="t1" data-var-text="titulo">Agenda em dia</div>
        <script>
          (function () {
            var tl = gsap.timeline({ paused: true });
            tl.fromTo("#t1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4 }, 0.1);
            tl.seek(0);
            window.__timelines = window.__timelines || {};
            window.__timelines["demo-s1"] = tl;
          })();
        </script>
      </div>
    </template>
  </body>
</html>
"""


def _make_solid_rgb(w: int, h: int, color: tuple[int, int, int]) -> bytes:
    return bytes(color) * (w * h)


def _make_patterned_rgb(w: int, h: int, bg: tuple[int, int, int], fg: tuple[int, int, int], shift: int = 0) -> bytes:
    buf = bytearray(bytes(bg) * (w * h))
    # Draw a bright rectangle in the useful area (y > 20% of height)
    y0 = int(h * 0.25) + shift
    y1 = min(h - 2, y0 + int(h * 0.35))
    x0 = int(w * 0.15)
    x1 = int(w * 0.85)
    for y in range(y0, y1):
        row_start = y * w * 3
        for x in range(x0, x1):
            idx = row_start + x * 3
            buf[idx] = fg[0]
            buf[idx + 1] = fg[1]
            buf[idx + 2] = fg[2]
    return bytes(buf)


class TestValidateHyperframesVisualStatic(unittest.TestCase):
    def _create_project(self, scene_html: str) -> tempfile.TemporaryDirectory[str]:
        td = tempfile.TemporaryDirectory()
        root = Path(td.name)
        (root / "compositions").mkdir(parents=True)
        (root / "index.html").write_text("<!doctype html><html><body><div id='root'></div></body></html>", encoding="utf-8")
        (root / "compositions" / "s1.html").write_text(scene_html, encoding="utf-8")
        return td

    def test_valid_scene_passes(self) -> None:
        with self._create_project(VALID_SCENE_HTML) as td:
            res = vhv.audit_project_static(Path(td))
            self.assertTrue(res["ok"], res["issues"])

    def test_replacement_char_u_fffd_fails(self) -> None:
        bad = VALID_SCENE_HTML.replace("Agenda em dia", "MARCA SAL\ufffdO")
        with self._create_project(bad) as td:
            res = vhv.audit_project_static(Path(td))
            self.assertFalse(res["ok"])
            codes = {i["code"] for i in res["issues"]}
            self.assertIn("REPLACEMENT_CHAR_U_FFFD", codes)

    def test_double_brace_in_style_fails(self) -> None:
        bad = VALID_SCENE_HTML.replace(".titulo { color: var(--primary); }", ".titulo {{ color: var(--primary); }}")
        with self._create_project(bad) as td:
            res = vhv.audit_project_static(Path(td))
            self.assertFalse(res["ok"])
            codes = {i["code"] for i in res["issues"]}
            self.assertIn("DOUBLE_BRACE_LEAK", codes)

    def test_uninterpolated_primary_token_fails(self) -> None:
        bad = VALID_SCENE_HTML.replace("var(--primary)", "{PRIMARY}")
        with self._create_project(bad) as td:
            res = vhv.audit_project_static(Path(td))
            self.assertFalse(res["ok"])
            codes = {i["code"] for i in res["issues"]}
            self.assertIn("UNINTERPOLATED_TEMPLATE_TOKEN", codes)

    def test_placeholder_variable_fails(self) -> None:
        bad = VALID_SCENE_HTML.replace('"id":"titulo"', '"id":"placeholder"')
        with self._create_project(bad) as td:
            res = vhv.audit_project_static(Path(td))
            self.assertFalse(res["ok"])
            codes = {i["code"] for i in res["issues"]}
            self.assertIn("PLACEHOLDER_VARIABLE_FORBIDDEN", codes)

    def test_empty_timeline_fails(self) -> None:
        bad = VALID_SCENE_HTML.replace(
            'tl.fromTo("#t1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4 }, 0.1);',
            "tl.to({}, { duration: 3 });",
        )
        with self._create_project(bad) as td:
            res = vhv.audit_project_static(Path(td))
            self.assertFalse(res["ok"])
            codes = {i["code"] for i in res["issues"]}
            self.assertIn("EMPTY_SCENE_TIMELINE", codes)

    def test_forbidden_claim_fails(self) -> None:
        bad = VALID_SCENE_HTML.replace("Agenda em dia", "Confirmação automática no WhatsApp")
        with self._create_project(bad) as td:
            gpath = Path(td) / "guardrails.json"
            gpath.write_text(json.dumps({
                "forbiddenClaims": ["whatsapp", "confirmação automática"],
                "forbiddenUiElements": ["checkout"],
            }), encoding="utf-8")
            res = vhv.audit_project_static(Path(td), guardrails_path=gpath)
            self.assertFalse(res["ok"])
            codes = {i["code"] for i in res["issues"]}
            self.assertIn("FORBIDDEN_CLAIM", codes)


class TestValidateHyperframesVisualPostRender(unittest.TestCase):
    def _ok_probe(self, audio: bool = False, duration: float = 13.0) -> dict:
        streams = [{
            "codec_type": "video",
            "codec_name": "h264",
            "pix_fmt": "yuv420p",
            "width": 1080,
            "height": 1920,
        }]
        if audio:
            streams.append({"codec_type": "audio", "codec_name": "aac"})
        return {"streams": streams, "format": {"duration": str(duration), "size": "102400"}}

    def test_valid_video_and_distinct_scenes_pass(self) -> None:
        w, h = 90, 160
        f1 = _make_patterned_rgb(w, h, (18, 22, 32), (245, 193, 7), shift=0)
        f2 = _make_patterned_rgb(w, h, (18, 22, 32), (79, 140, 255), shift=20)
        res = vhv.audit_video_post_render(
            Path("synthetic.mp4"),
            expected_duration=13.0,
            scene_names=["s1", "s2"],
            ffprobe_data=self._ok_probe(audio=False, duration=13.0),
            frame_buffers=[(1.25, f1, w, h), (4.5, f2, w, h)],
        )
        self.assertTrue(res["ok"], res["issues"])
        self.assertEqual(len(res["scenes"]), 2)
        self.assertTrue(all(s["verdict"] == "PASS" for s in res["scenes"]))

    def test_solid_empty_frame_fails(self) -> None:
        w, h = 90, 160
        empty = _make_solid_rgb(w, h, (18, 22, 32))
        res = vhv.audit_video_post_render(
            Path("synthetic.mp4"),
            expected_duration=13.0,
            scene_names=["s1"],
            ffprobe_data=self._ok_probe(audio=False, duration=13.0),
            frame_buffers=[(1.25, empty, w, h)],
        )
        self.assertFalse(res["ok"])
        codes = {i["code"] for i in res["issues"]}
        self.assertIn("EMPTY_OR_SOLID_FRAME", codes)
        self.assertIn("LOW_VISUAL_VARIANCE", codes)

    def test_video_with_audio_stream_fails(self) -> None:
        w, h = 90, 160
        f1 = _make_patterned_rgb(w, h, (18, 22, 32), (245, 193, 7))
        res = vhv.audit_video_post_render(
            Path("synthetic.mp4"),
            expected_duration=13.0,
            scene_names=["s1"],
            ffprobe_data=self._ok_probe(audio=True, duration=13.0),
            frame_buffers=[(1.25, f1, w, h)],
        )
        self.assertFalse(res["ok"])
        codes = {i["code"] for i in res["issues"]}
        self.assertIn("AUDIO_STREAM_FORBIDDEN", codes)

    def test_consecutive_identical_scenes_fail(self) -> None:
        w, h = 90, 160
        f1 = _make_patterned_rgb(w, h, (18, 22, 32), (245, 193, 7))
        res = vhv.audit_video_post_render(
            Path("synthetic.mp4"),
            expected_duration=13.0,
            scene_names=["s1", "s2"],
            ffprobe_data=self._ok_probe(audio=False, duration=13.0),
            frame_buffers=[(1.25, f1, w, h), (4.5, f1, w, h)],
        )
        self.assertFalse(res["ok"])
        codes = {i["code"] for i in res["issues"]}
        self.assertIn("CONSECUTIVE_SCENE_COLLAPSE", codes)


class TestRealPresetsVariablePropagation(unittest.TestCase):
    """Garante que V2 e V2 Compact propagam window.__hfVariables para todas as cenas."""

    REPO_ROOT = Path(__file__).resolve().parents[2]

    def _assert_preset_propagation(self, preset_id: str) -> None:
        preset_json = self.REPO_ROOT / "presets" / preset_id / "1.0.0.json"
        project_dir = self.REPO_ROOT / "renderers" / "hyperframes" / "compositions" / "marca-salao" / preset_id
        guardrails = self.REPO_ROOT / "tenants" / "marca-salao" / "guardrails.json"
        res = vhv.audit_project_static(project_dir, preset_json_path=preset_json, guardrails_path=guardrails)
        self.assertTrue(res["ok"], f"{preset_id}: {res['issues']}")

        pdata = json.loads(preset_json.read_text(encoding="utf-8"))
        all_html = ""
        for scene_file in sorted((project_dir / "compositions").glob("*.html")):
            txt = scene_file.read_text(encoding="utf-8")
            self.assertIn("window.__hfVariables", txt, f"{scene_file.name} sem propagacao de window.__hfVariables")
            all_html += "\n" + txt

        for param in pdata.get("parameters", []):
            pid = param["id"]
            self.assertIn(f'data-var-text="{pid}"', all_html, f"{preset_id}: parametro {pid} sem binding data-var-text")
        for slot in pdata.get("mediaSlots", []):
            sid = slot["id"]
            self.assertIn(f'data-var-src="{sid}"', all_html, f"{preset_id}: slot {sid} sem binding data-var-src")

    def test_v2_propagates_all_variables_and_passes_static_audit(self) -> None:
        self._assert_preset_propagation("pc-saas-product-showcase-v2")

    def test_v2_compact_propagates_all_variables_and_passes_static_audit(self) -> None:
        self._assert_preset_propagation("pc-saas-product-showcase-v2-compact")


if __name__ == "__main__":
    unittest.main()

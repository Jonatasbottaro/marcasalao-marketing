#!/usr/bin/env python3
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

HF_ROOT = Path(__file__).resolve().parents[1]
COMPONENTS = ("push-in", "ui-focus-zoom", "logo-sting")
REMOTE_GSAP = re.compile(
    r'^\s*<script\s+src="https://cdn\.jsdelivr\.net/npm/gsap@3\.14\.2/dist/gsap\.min\.js"></script>\s*$',
    re.MULTILINE,
)
VARIANTS = {
    "a": {
        "push-in": {"text": "FOCO", "intensity": "standard"},
        "ui-focus-zoom": {
            "anchor_x": 64,
            "anchor_y": 36,
            "zoom": 1.6,
            "zoom_at": 1.4,
            "halo": "show",
            "accent": "green",
            "exit": "none",
        },
        "logo-sting": {"wordmark": "MARCA SALÃO", "accent": "violet"},
    },
    "b": {
        "push-in": {"text": "IMPACTO", "intensity": "bold"},
        "ui-focus-zoom": {
            "anchor_x": 58,
            "anchor_y": 44,
            "zoom": 2.0,
            "zoom_at": 1.1,
            "halo": "hide",
            "accent": "blue",
            "exit": "none",
        },
        "logo-sting": {"wordmark": "HYPERFRAMES", "accent": "blue"},
    },
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def slot(name, start, duration, values, style):
    values_json = json.dumps(values, ensure_ascii=False, separators=(",", ":"))
    return f'''      <div
        id="{name}"
        class="clip"
        data-composition-id="{name}"
        data-composition-src="compositions/{name}.html"
        data-start="{start}"
        data-duration="{duration}"
        data-track-index="0"
        data-width="1080"
        data-height="1920"
        data-variable-values='{values_json}'
        style="{style}"
      ></div>'''


def build(output, variant):
    if output.exists():
        raise SystemExit(f"recuse existing output: {output}")
    output.mkdir(parents=True)
    (output / "compositions").mkdir()
    (output / "vendor").mkdir()

    transformations = []
    for name in COMPONENTS:
        source = HF_ROOT / "compositions" / "components" / f"{name}.html"
        target = output / "compositions" / f"{name}.html"
        text = source.read_text(encoding="utf-8")
        mounted, replacements = REMOTE_GSAP.subn("", text)
        if name == "typewriter":
            expected = 0
        else:
            expected = 1
        if replacements != expected:
            raise SystemExit(f"unexpected remote GSAP count for {name}: {replacements}")
        target.write_text(mounted, encoding="utf-8", newline="\n")
        transformations.append({
            "name": name,
            "source": source.relative_to(HF_ROOT).as_posix(),
            "installed": target.relative_to(output).as_posix(),
            "sourceSha256": sha256(source),
            "mountedSha256": sha256(target),
            "remoteScriptTagsRemoved": replacements,
            "otherChanges": "none",
        })

    for name in ("gsap.min.js", "arimo-latin-400-normal.woff2", "arimo-latin-700-normal.woff2", "ARIMO-LICENSE.txt"):
        source = HF_ROOT / "adapter" / "vendor" / name
        target = output / "vendor" / name
        shutil.copyfile(source, target)
        if sha256(source) != sha256(target):
            raise SystemExit(f"vendor copy mismatch: {name}")

    gsap_hash = sha256(output / "vendor" / "gsap.min.js")
    gsap_hashes = {
        "4408f4ab8934650f768d140eff159cc29df34a710d731e7e34baa64d506504fc",
        "c3a03a345e45bc954cd48c43f11572891f5dca7a5d99348d5bc14753a728618c",
    }
    if gsap_hash not in gsap_hashes:
        raise SystemExit("GSAP hash mismatch")

    values = VARIANTS[variant]
    common_style = "--bg:#121620;--surface:#222c40;--fg:#f5f7fa;--font-display:'Marca Salão Sans';--font-body:'Marca Salão Sans';"
    html = f'''<!doctype html>
<html lang="pt-BR" data-resolution="portrait" id="registry-render-main">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="vendor/gsap.min.js"></script>
    <style>
      @font-face {{
        font-family: "Marca Salão Sans";
        src: url("vendor/arimo-latin-400-normal.woff2") format("woff2");
        font-weight: 400;
        font-display: block;
      }}
      @font-face {{
        font-family: "Marca Salão Sans";
        src: url("vendor/arimo-latin-700-normal.woff2") format("woff2");
        font-weight: 700;
        font-display: block;
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #121620; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
      .clip {{ position: absolute; inset: 0; }}
      .proof-app {{ width: 100%; height: 100%; padding: 8%; background: #eef2f7; color: #172033; font-family: "Marca Salão Sans"; }}
      .proof-app header {{ display: flex; justify-content: space-between; align-items: center; padding: 4%; background: #222c40; color: #f5f7fa; border-radius: 24px; }}
      .proof-app h1 {{ margin: 7% 0 4%; font-size: 72px; }}
      .proof-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4%; }}
      .proof-card {{ min-height: 300px; padding: 7%; background: white; border: 3px solid #d8e0ea; border-radius: 28px; }}
      .proof-card strong {{ display: block; color: #4f8cff; font-size: 54px; margin-bottom: 5%; }}
      .proof-card span {{ font-size: 38px; }}
    </style>
  </head>
  <body>
    <div
      id="root"
      class="clip"
      data-composition-id="registry-render-main"
      data-start="0"
      data-duration="10.7"
      data-track-index="0"
      data-width="1080"
      data-height="1920"
      data-fps="30"
    >
{slot("push-in", 0, 4, values["push-in"], common_style)}
{slot("ui-focus-zoom", 4, 4.5, values["ui-focus-zoom"], common_style + "--brand:#28b463;--accent:#4f8cff;--accent-2:#8b5cf6;")}
{slot("logo-sting", 8.5, 2.2, values["logo-sting"], common_style)}
    </div>
    <template data-slot="ui-focus-zoom-screen">
      <div class="proof-app">
        <header><strong>AGENDA</strong><span>Semana</span></header>
        <h1>Horários do dia</h1>
        <div class="proof-grid">
          <div class="proof-card"><strong>09:00</strong><span>Corte</span></div>
          <div class="proof-card"><strong>10:30</strong><span>Coloração</span></div>
          <div class="proof-card"><strong>14:00</strong><span>Escova</span></div>
          <div class="proof-card"><strong>16:30</strong><span>Hidratação</span></div>
        </div>
      </div>
    </template>
    <script>
      (function () {{
        "use strict";
        var tl = gsap.timeline({{ paused: true }});
        tl.addLabel("end", 10.7);
        tl.seek(0);
        window.__timelines = window.__timelines || {{}};
        window.__timelines["registry-render-main"] = tl;
      }})();
    </script>
  </body>
</html>
'''
    (output / "index.html").write_text(html, encoding="utf-8", newline="\n")
    sidecar = {
        "duration": 10.7,
        "assertions": [
            {"kind": "appearsBy", "selector": '[data-composition-id="push-in"] .pi-headline', "bySec": 1.2},
            {"kind": "appearsBy", "selector": '[data-composition-id="ui-focus-zoom"] .ufz-surface', "bySec": 5.2},
            {"kind": "appearsBy", "selector": '[data-composition-id="logo-sting"] .ls-wordmark', "bySec": 9.4},
            {"kind": "before", "a": '[data-composition-id="push-in"] .pi-headline', "b": '[data-composition-id="ui-focus-zoom"] .ufz-surface'},
            {"kind": "before", "a": '[data-composition-id="ui-focus-zoom"] .ufz-surface', "b": '[data-composition-id="logo-sting"] .ls-wordmark'},
        ],
    }
    (output / "index.motion.json").write_text(json.dumps(sidecar, indent=2) + "\n", encoding="utf-8")
    manifest = {
        "purpose": "HF-004.1 Fase 5: render proof of installed registry components with parameter variants",
        "variant": variant,
        "variables": values,
        "runtime": {"hyperframes": "0.9.103", "gsap": "3.15.0", "gsapSha256": gsap_hash},
        "transformations": transformations,
        "networkPolicy": "local assets only; PRODUCER_RESTRICT_PAGE_NETWORK=1",
        "humanApproval": False,
    }
    (output / "registry-proof-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--variant", choices=tuple(VARIANTS), required=True)
    args = parser.parse_args()
    build(args.output.resolve(), args.variant)
    print(json.dumps({"ok": True, "output": str(args.output.resolve()), "variant": args.variant}))

import json
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).parent
PAGES = [
    ("mode-home-btn", "Trabalhos & Projetos"),
    ("mode-planning-btn", "Planejamento"),
    ("mode-media-btn", "Mídias"),
    ("mode-video-btn", "Vídeos"),
    ("mode-carousel-btn", "Carrosséis"),
    ("mode-motion-btn", "Motion"),
    ("mode-review-btn", "Revisão & Entrega"),
    ("mode-queue-btn", "Fila de Produção"),
    ("mode-connections-btn", "Conexões"),
]
WIDTHS = [320, 360, 390, 414, 768, 1440]
results = []
errors = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    page.on("pageerror", lambda exc: errors.append(f"pageerror: {exc}"))
    page.on("console", lambda msg: errors.append(f"console: {msg.text}") if msg.type == "error" else None)
    page.goto("http://127.0.0.1:8799", wait_until="networkidle")
    for width in WIDTHS:
        page.set_viewport_size({"width": width, "height": 1000})
        pages = []
        for button_id, name in PAGES:
            page.locator(f"#{button_id}").click()
            page.wait_for_timeout(900)
            data = page.evaluate("""() => {
              const mode = document.querySelector('main > div[id^="mode-"]:not([hidden])');
              const heading = mode?.querySelector('h2');
              return {
                visible: !!mode && mode.getBoundingClientRect().width > 0,
                scrollWidth: document.documentElement.scrollWidth,
                innerWidth: window.innerWidth,
                horizontalOverflow: document.documentElement.scrollWidth > window.innerWidth + 1,
                heading: heading?.textContent.trim() || '',
                tableScroller: mode?.querySelector('.table-scroll') ? {
                  overflowX: getComputedStyle(mode.querySelector('.table-scroll')).overflowX,
                  clientWidth: mode.querySelector('.table-scroll').clientWidth,
                  scrollWidth: mode.querySelector('.table-scroll').scrollWidth,
                } : null,
              };
            }""")
            data["name"] = name
            data["button"] = button_id
            pages.append(data)
        results.append({"width": width, "pages": pages})
    browser.close()

payload = {"ok": all(not r["horizontalOverflow"] for width in results for r in width["pages"]) and not errors, "results": results, "errors": errors}
(OUT / "navigation-after.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(payload, ensure_ascii=False, indent=2))
raise SystemExit(0 if payload["ok"] else 1)

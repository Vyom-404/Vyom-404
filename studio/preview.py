"""Dev helper: screenshot SVGs at given animation times (Chromium). usage: preview.py file.svg[,t1,t2]..."""
import sys, os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    for arg in sys.argv[1:]:
        f, *ts = arg.split(","); ts = [float(t) for t in ts] or [0]
        path = os.path.abspath(f)
        for t in ts:
            pg = b.new_page(viewport={"width": 1000, "height": 700})
            pg.goto("file://" + path)
            w, h = pg.evaluate("[document.documentElement.viewBox.baseVal.width, document.documentElement.viewBox.baseVal.height]")
            pg.set_viewport_size({"width": int(w), "height": int(h)})
            pg.evaluate(f"document.documentElement.pauseAnimations(); document.documentElement.setCurrentTime({t})")
            out = f"/home/claude/work/prev/{os.path.basename(f)[:-4]}_{t:g}.png"
            pg.screenshot(path=out); print(out); pg.close()
    b.close()

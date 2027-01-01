# -*- coding: utf-8 -*-
"""用无头 Edge 逐帧渲染 animation.html -> frames/frame_XXXXX.png"""
import sys, os, time, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
FPS = 30
DUR = 62.93
OUT = HERE / "frames"
OUT.mkdir(exist_ok=True)

start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
end = int(sys.argv[2]) if len(sys.argv) > 2 else round(DUR * FPS)
N = round(DUR * FPS)

url = (HERE / "animation.html").as_uri() + "?capture=1"

with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True)
    pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    pg.goto(url)
    pg.wait_for_timeout(400)
    t0 = time.time()
    for i in range(start, end):
        t = i / FPS
        pg.evaluate("window.setTime(%f)" % t)
        pg.screenshot(path=str(OUT / ("frame_%05d.png" % i)))
        if i % 100 == 0:
            el = time.time() - t0
            print("frame %d/%d  elapsed %.1fs  speed %.2f f/s" % (i, end, el, (i - start + 1) / max(el, .001)), flush=True)
    b.close()
    print("done %d..%d in %.1fs" % (start, end, time.time() - t0))

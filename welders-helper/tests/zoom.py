"""High-res crop of the 3D scene. Usage: python zoom.py <index.html> "<js>" <out.png> x y w h [wait-ms]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
x, y, w, h = map(int, sys.argv[4:8]); wait = int(sys.argv[8]) if len(sys.argv) > 8 else 3000
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 844, "height": 390}, device_scale_factor=3)
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate(sys.argv[2]); pg.wait_for_timeout(wait)
    pg.screenshot(path=str(pathlib.Path(__file__).with_name(sys.argv[3])), clip={"x": x, "y": y, "width": w, "height": h})
    print("errors:", errs or "none"); b.close()

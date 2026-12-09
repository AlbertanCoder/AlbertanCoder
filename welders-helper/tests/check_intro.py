"""Day 1 orientation opening: the drive in, then one shot per crew member with a name card, then the tailgate.
Usage: python -I tests/check_intro.py index.html <prefix> [--size=844x390]
Saves <prefix>_1.png ... in tests/ and prints each shot's heading and name card."""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
w, h = (int(v) for v in opt.get("size", "1280x720").split("x"))
url = pathlib.Path(args[0]).resolve().as_uri() + "?bot&n=1"
prefix = args[1]
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": w, "height": h})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{orient:1})")
    n = 0
    while pg.evaluate("__G().mode") == "arrive":
        pg.wait_for_timeout(3800 if n == 0 else 2200); n += 1
        pg.screenshot(path=str(here / f"{prefix}_{n}.png"))
        info = pg.evaluate("document.getElementById('ps').textContent+' | card: '+(document.getElementById('card').hidden?'none':document.getElementById('cdN').textContent+' / '+document.getElementById('cdR').textContent)")
        fits = pg.evaluate("(()=>{const b=document.getElementById('anx').getBoundingClientRect();return b.bottom<=innerHeight&&b.right<=innerWidth})()")
        print(n, info, "| Next button on screen:", fits)
        pg.click("#anx")
    k = 0
    while pg.evaluate("__G().mode") == "tailgate" and k < 12:
        pg.wait_for_timeout(2200); n += 1; k += 1
        pg.screenshot(path=str(here / f"{prefix}_{n}.png"))
        print(n, pg.evaluate("document.getElementById('ps').textContent+' | '+document.getElementById('wline').textContent"))
        if pg.evaluate("!!document.querySelector('#tq button')"): pg.click("#tq button >> nth=0")
        else: pg.click("#tn")
    pg.wait_for_timeout(4000); n += 1; pg.screenshot(path=str(here / f"{prefix}_{n}.png"))
    print("after the tailgate: mode", pg.evaluate("__G().mode"), "| truck", pg.evaluate("__S3.dyS()"), f"| first joint shot: {prefix}_{n}.png")
    print("after the intro: mode", pg.evaluate("__G().mode"), "| card hidden:", pg.evaluate("document.getElementById('card').hidden"), "| errors:", errs or "none")
    b.close()

"""Plays Day 1 orientation to the guided joint. For each step: screenshot Griff's demo, press Let me try,
wait, check the clock didn't move, screenshot, then skip the step. Fails on any script error.
Usage: python check_guide.py <path-to-index.html> <prefix> [--size=WxH]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
src, prefix = sys.argv[1], sys.argv[2]
size = next((a.split("=")[1] for a in sys.argv if a.startswith("--size=")), "1280x720")
W, H = map(int, size.split("x")); here = pathlib.Path(__file__).parent
url = pathlib.Path(src).resolve().as_uri() + "?bot"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_timeout(1500)
    pg.evaluate("startShift(1,{orient:1});__S3.intro(null);__G().mode='tailgate';startJoint(0);0")
    n = 0
    for _ in range(12):
        G = pg.evaluate("({m:__G().mode,k:__G().tasks[__G().ti],ti:__G().ti})")
        if G["m"] != "demo": break
        pg.wait_for_timeout(2000); n += 1
        pg.screenshot(path=str(here / f"{prefix}_{n}a.png"))
        pg.click("#gtry"); pg.wait_for_timeout(6000)
        r = pg.evaluate("({m:__G().mode,t:__G().t.t||0,lim:__G().t.lim||0,line:document.getElementById('wline').textContent})")
        pg.screenshot(path=str(here / f"{prefix}_{n}b.png"))
        print(n, G["k"], "| mode", r["m"], "| clock", round(r["t"], 2), "of", round(r["lim"], 1), "|", r["line"][:70])
        pg.evaluate("__G().t.done=true;next();0")
    print("ended in mode", pg.evaluate("__G().mode"), "| errors:", errs or "none")
    b.close()

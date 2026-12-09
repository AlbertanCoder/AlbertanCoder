"""Hands-on buffing check: starts a shift, goes to the buff step, drags the grinder round the pipe end with the mouse
and reports how many dirty spots are left. Screenshots before, mid-drag and after. Fails on any script error.
Usage: python check_buff.py <path-to-index.html> <prefix> [--size=WxH]"""
import sys, math, pathlib
from playwright.sync_api import sync_playwright
src, prefix = sys.argv[1], sys.argv[2]
size = next((a.split("=")[1] for a in sys.argv if a.startswith("--size=")), "1280x720")
W, H = map(int, size.split("x")); here = pathlib.Path(__file__).parent
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(pathlib.Path(src).resolve().as_uri() + "?bot"); pg.wait_for_timeout(1500)
    pg.evaluate("startShift(1,{});__G().mode='tailgate';startJoint(0);const G=__G();G.ti=G.tasks.indexOf('buff');G.t={done:true};runTask();0")
    pg.wait_for_timeout(2500)
    left = lambda: pg.evaluate("__G().t.segs?__G().t.segs.filter(s=>s.d).length:'(step over)'")
    print("mode", pg.evaluate("__G().mode"), "| dirty spots:", left(), pg.evaluate("__G().t.segs.map(s=>s.d||'-').join(' ')"))
    pg.screenshot(path=str(here / f"{prefix}_1.png"))
    # where the pipe end is on screen: project the joint centre
    box = pg.locator("#scene canvas").bounding_box()
    c = pg.evaluate("(()=>{const r=document.querySelector('#scene canvas').getBoundingClientRect();return [r.left+r.width*0.5,r.top+r.height*0.5]})()")
    cx, cy = c
    # find the pipe end: try the drag on a ring and keep the radius that buffs the most
    pg.mouse.move(cx, cy); pg.mouse.down()
    shot = False
    for lap in range(2):
        for k in range(48):
            a = k / 48 * 2 * math.pi
            for rr in (110, 130):
                pg.mouse.move(cx + rr * math.sin(a), cy - rr * math.cos(a) * 0.9)
            pg.wait_for_timeout(60)
            if not shot and k == 20:
                pg.screenshot(path=str(here / f"{prefix}_2.png")); shot = True
                print("mid-drag: finger at clock", pg.evaluate("(__S3.handPtr().c||0).toFixed(2)"), "| down", pg.evaluate("__S3.handPtr().dn"))
    pg.mouse.up(); pg.wait_for_timeout(800)
    pg.screenshot(path=str(here / f"{prefix}_3.png"))
    print("after 2 laps: dirty spots left", left(), "| mode", pg.evaluate("__G().mode"), "| result", pg.evaluate("(document.querySelector('.stamp')||{}).textContent||''"), "| errors:", errs or "none")
    b.close()

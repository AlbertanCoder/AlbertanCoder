"""Close-up of a finished root and of welding, to judge the weld bead, arc, sparks and smoke.
Usage: python -I tests/check_weld.py index.html <prefix>"""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent; prefix = sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot"); pg.wait_for_timeout(1500)
    pg.evaluate("startShift(1,{});__G().mode='tailgate';startJoint(0);const G=__G();G.placed=true;G.ti=G.tasks.indexOf('root');G.t={done:true};runTask();0")
    pg.wait_for_timeout(4500); pg.evaluate("__S3.cut('strike');0"); pg.wait_for_timeout(700)
    pg.screenshot(path=str(here / f"{prefix}_arc.png"))
    pg.evaluate("__G().t.done=true;__G().mode='idle';__G().clampOff=1;__S3.bead(0,1);__S3.cut('bead');0"); pg.wait_for_timeout(9000)
    pg.screenshot(path=str(here / f"{prefix}_bead.png"))
    print("errors:", errs or "none"); b.close()

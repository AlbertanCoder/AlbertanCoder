"""Free roam scoring (S1.4): Dylan's truck pulls up for a strike (three = fired, end card), a run-off ends the shift,
patience at 0 sends you to the truck, and finishing joint 5 shows the X-ray sheet with the faults saved per joint.
Usage: python -I tests/check_roamscore.py index.html [--size=844x390]   Screenshots rs_<n>.png. Fails on script errors."""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
w, h = (int(v) for v in opt.get("size", "844x390").split("x"))
url = pathlib.Path(args[0]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__S3", timeout=20000); pg.wait_for_timeout(600)
    ev = pg.evaluate
    end = lambda: ev("(()=>{const e=document.getElementById('end');return e.hidden?'(no end card)':e.innerText.replace(/\\s+/g,' ').slice(0,160)})()")
    def fresh(): pg.click("#roamB") if ev("!document.getElementById('intro').hidden") else None; pg.wait_for_timeout(600)
    # 1: three Dylan visits
    fresh()
    for k in range(3):
        ev("roamDylan('slow')"); pg.wait_for_timeout(3600)
        if k == 0: ev("__S3.walkTo(-1.5,2.4)"); pg.wait_for_timeout(300); pg.screenshot(path=str(here / "rs_1.png"))
        print(f"visit {k+1}: strikes", ev("__G().strikes"), "| dyl", ev("__G().dyl"))
        for _ in range(150):  # a visit lasts 7.5 s of game time; wait for it to finish (slow runs take longer)
            pg.wait_for_timeout(200)
            if not ev("__G().dy") or ev("!document.getElementById('end').hidden"): break
    for _ in range(40):
        if ev("!document.getElementById('end').hidden"): break
        pg.wait_for_timeout(200)
    print("after 3 strikes:", end()); pg.screenshot(path=str(here / "rs_2.png"))
    # 2: out of patience
    pg.goto(url); pg.wait_for_function("window.__G && window.__S3", timeout=20000); pg.wait_for_timeout(500); fresh()
    ev("addPat(-100)"); pg.wait_for_timeout(3200); print("patience 0:", end())
    # 3: finish the shift with a few faults on the film
    pg.goto(url); pg.wait_for_function("window.__G && window.__S3", timeout=20000); pg.wait_for_timeout(500); fresh()
    ev("(()=>{const G=__G();for(let j=0;j<5;j++)G.jr[j]={def:j===1?[{k:'wt',at:\"3 o'clock\"},{k:'por',at:\"7 o'clock\"}]:j===3?[{k:'bt',at:\"6 o'clock\"}]:[]};G.j=4;G.t.ph='move';G.t.mvT=0})()")
    for _ in range(75):  # the X-ray card comes up a few seconds after the last joint; slow runs take longer
        pg.wait_for_timeout(200)
        if ev("!document.getElementById('end').hidden"): break
    print("shift done:", end()); pg.screenshot(path=str(here / "rs_3.png"))
    print("joint 2 faults saved:", ev("__G().jr[1].def.length"), "| errors:", errs or "none")
    b.close(); sys.exit(1 if errs else 0)

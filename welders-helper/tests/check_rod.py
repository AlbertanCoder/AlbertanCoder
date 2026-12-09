"""Griff's rod during the root: the tip should touch the arc and no part of the rod should be inside the pipe.
Usage: python -I tests/check_rod.py index.html
Prints, every half second of the weld: how far the tip is from the arc, the closest the rod gets to the pipe surface, and the rod length."""
import sys, pathlib
from playwright.sync_api import sync_playwright
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{});startJoint(0)"); pg.wait_for_timeout(2000)
    pg.evaluate("__G().placed=true;__G().ti=__G().tasks.indexOf('root');enterRoot();__G().t.dur=8")
    worst_gap, worst_clear = 0, 9
    while True:
        pg.wait_for_timeout(500)
        r = pg.evaluate("(()=>{const t=__G().t;if(!t||__G().mode!=='root'||t.done)return null;const c=__S3.rodCheck();return {prog:t.prog,grace:t.grace,pause:t.sw>0,...c}})()")
        if r is None: break
        if r["grace"] > 0 or r["pause"]: continue  # no arc while he gets ready or swaps sides
        worst_gap = max(worst_gap, r["gap"]); worst_clear = min(worst_clear, r["clear"])
        print(f"weld {r['prog']*100:3.0f}%: tip {r['gap']*100:4.1f} cm from the arc, rod {r['clear']*100:5.1f} cm clear of the pipe, rod {r['len']*100:4.1f} cm long")
    ok = worst_gap < .03 and worst_clear > -.005
    print("RESULT:", "PASS" if ok else "FAIL", f"(worst tip gap {worst_gap*100:.1f} cm, worst clearance {worst_clear*100:.1f} cm) | errors:", errs or "none")
    b.close()

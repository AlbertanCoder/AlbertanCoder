"""Root step: close-up on Griff as he nods his hood down and strikes the arc, then a cut back to the joint view.
Usage: python -I tests/check_strike.py index.html <prefix> [--js=extra]
Saves <prefix>_1.png ... in tests/ and prints the step's time at each shot."""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
url = pathlib.Path(args[0]).resolve().as_uri() + "?bot&n=1"
prefix = args[1]
STATE = "(()=>{const t=__G().t;return 'time in step '+t.ct.toFixed(2)+' s, striking '+Math.max(0,t.grace).toFixed(2)+' s left, cut back '+(t.back?'yes':'no')})()"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("window.freeze=()=>{window.__raf=window.__raf||requestAnimationFrame;window.requestAnimationFrame=cb=>{window.__held=cb;return 0}};"
                "window.thaw=()=>{window.requestAnimationFrame=window.__raf;if(window.__held){const c=window.__held;window.__held=null;requestAnimationFrame(c)}};0")
    pg.evaluate("startShift(1,{});startJoint(0);" + opt.get("js", ""))
    pg.wait_for_timeout(2500)
    pg.evaluate("__G().placed=true;__G().ti=__G().tasks.indexOf('root');enterRoot()")
    n = 0
    for at, what in [(.3, "hood up, stinger in"), (.8, "nodding the hood down"), (1.18, "strike"), (1.7, "welding, still close"), (2.4, "cut to the open-side view")]:
        pg.wait_for_function(f"((__G().t.ct||0)>={at})&&(freeze(),true)", polling=10, timeout=15000); n += 1
        state = pg.evaluate(STATE); pg.wait_for_timeout(300)
        pg.screenshot(path=str(here / f"{prefix}_{n}.png")); pg.evaluate("thaw()")
        print(n, what, "|", state)
    pg.evaluate("__G().t.prog=.49")
    for what, cond in [("swap: arc out", "__G().t.sw>0&&__G().t.sw<1.2"), ("far side close-up, nodding", "__G().t.side&&__G().t.sw>0&&__G().t.sw<.35"),
                       ("far side welding", "__G().t.b2>.4"), ("back to the open-side view", "__G().t.back2")]:
        pg.wait_for_function(f"({cond})&&(freeze(),true)", polling=10, timeout=15000); n += 1
        state = pg.evaluate(STATE); pg.wait_for_timeout(300)
        pg.screenshot(path=str(here / f"{prefix}_{n}.png")); pg.evaluate("thaw()")
        print(n, what, "|", state)
    print("errors:", errs or "none")
    b.close()

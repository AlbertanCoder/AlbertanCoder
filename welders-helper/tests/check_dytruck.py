"""Dylan's visit: truck slides in (camera cut), cut to Dylan, he yells, leaves, truck backs out.
Usage: python -I tests/check_dytruck.py index.html <prefix> [--js=extra]
Saves <prefix>_1.png ... in tests/ and prints what happened at each moment."""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
url = pathlib.Path(args[0]).resolve().as_uri() + "?bot&n=1"
prefix = args[1]
STATE = "(()=>{const t=__G().t||{};return 'mode '+__G().mode+', phase '+t.ph+', truck '+__S3.dyS()})()"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{});startJoint(0);" + opt.get("js", ""))
    pg.wait_for_timeout(2500)
    # freeze() stops the frame loop after the current frame so a slow screenshot shows the exact moment; thaw() restarts it
    pg.evaluate("window.freeze=()=>{window.__raf=window.__raf||requestAnimationFrame;window.requestAnimationFrame=cb=>{window.__held=cb;return 0}};"
                "window.thaw=()=>{window.requestAnimationFrame=window.__raf;if(window.__held){const c=window.__held;window.__held=null;requestAnimationFrame(c)}};0")
    pg.evaluate("dylan('slow')")
    shots = [(.9, "sliding in"), (1.95, "stopped, Dylan out"), (2.5, "cut to Dylan")]
    n = 0
    for at, what in shots:
        pg.wait_for_function(f"(__G().t.ph>0||__G().t.t>={at})&&(freeze(),true)", polling=10, timeout=15000); n += 1
        state = pg.evaluate(STATE); pg.wait_for_timeout(300)
        out = here / f"{prefix}_{n}.png"; pg.screenshot(path=str(out)); pg.evaluate("thaw()")
        print(n, what, "|", state)
    pg.wait_for_function("__G().mode==='dylan'&&__G().t.ph===1", timeout=15000)
    pg.wait_for_timeout(800); n += 1; pg.screenshot(path=str(here / f"{prefix}_{n}.png")); print(n, "yelling |", pg.evaluate(STATE))
    pg.evaluate("dyAns(0)")
    pg.wait_for_timeout(1500); n += 1; pg.screenshot(path=str(here / f"{prefix}_{n}.png")); print(n, "verdict, Dylan walking back |", pg.evaluate(STATE))
    pg.evaluate("__G().mode==='verdict'&&afterVerdict()")
    pg.wait_for_function("__S3.dyS()==='backing out'", timeout=30000)
    pg.evaluate("__S3.cut('dytruck')"); pg.wait_for_timeout(1200); n += 1
    pg.screenshot(path=str(here / f"{prefix}_{n}.png")); print(n, "backing out |", pg.evaluate(STATE))
    pg.wait_for_function("__S3.dyS()==='gone'", timeout=30000)
    print("truck gone afterwards | errors:", errs or "none")
    b.close()

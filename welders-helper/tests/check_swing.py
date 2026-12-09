"""Signal step: camera cuts to the hoe lifting the next joint off its skids and swinging it over, then back to the helper.
Usage: python -I tests/check_swing.py index.html <prefix> [--js=extra]
Saves <prefix>_1.png ... in tests/ and prints the pipe height and distance from the line at each moment."""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
url = pathlib.Path(args[0]).resolve().as_uri() + "?bot&n=1"
prefix = args[1]
STATE = "(()=>{const t=__G().t;return 'swing left '+Math.max(0,__G().swing).toFixed(2)+' s, phase '+t.ph+', signal timer '+t.t.toFixed(2)})()"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("window.freeze=()=>{window.__raf=window.__raf||requestAnimationFrame;window.requestAnimationFrame=cb=>{window.__held=cb;return 0}};"
                "window.thaw=()=>{window.requestAnimationFrame=window.__raf;if(window.__held){const c=window.__held;window.__held=null;requestAnimationFrame(c)}};0")
    pg.evaluate("startShift(1,{});startJoint(0);" + opt.get("js", ""))
    pg.wait_for_timeout(2500)
    pg.evaluate("__G().ti=__G().tasks.indexOf('signal');enterSignal();if(__G().t.ph==='stance')stance(__G().t.opts.findIndex(o=>!o.bad&&!o.run))")
    n = 0
    for left, what in [(2.2, "lifting off the skids"), (1.3, "swinging over"), (.3, "lowering"), (0, "back to the helper")]:
        pg.wait_for_function(f"(__G().swing<={left})&&(freeze(),true)", polling=10, timeout=15000); n += 1
        state = pg.evaluate(STATE); pg.wait_for_timeout(300)
        pg.screenshot(path=str(here / f"{prefix}_{n}.png")); pg.evaluate("thaw()")
        print(n, what, "|", state)
    pg.wait_for_timeout(1500); n += 1
    pg.screenshot(path=str(here / f"{prefix}_{n}.png"))
    print(n, "signalling |", pg.evaluate(STATE), "| errors:", errs or "none")
    b.close()

"""Runs the root and takes shots before and after half way, to see the clamp come off."""
import sys, pathlib
from playwright.sync_api import sync_playwright

here = pathlib.Path(__file__).parent
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 844, "height": 390})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url)
    pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{}); const G=__G(); G.ti=G.tasks.indexOf('root'); enterRoot(); G.t.drift=0; G.drift=0")
    lines = []
    for i in range(24):
        pg.wait_for_timeout(500)
        st = pg.evaluate("(() => { const G=__G(), t=G.t; if (G.mode==='root' && !t.done) t.amps=t.target; return {prog: t.prog||0, off: G.clampOff, line: document.getElementById('wline').textContent, mode: G.mode}; })()")
        if not lines or lines[-1] != st["line"]:
            lines.append(st["line"])
        if i == 4:
            pg.screenshot(path=str(here / "clamp_on.png")); print(f"shot 1: prog {st['prog']:.2f}, clamp off: {st['off']}")
        if st["off"] and not (here / "clamp_off.flag").exists():
            pg.wait_for_timeout(1500)
            pg.screenshot(path=str(here / "clamp_off.png")); (here / "clamp_off.flag").write_text("x")
            print(f"shot 2: prog {st['prog']:.2f}, clamp off: {st['off']}")
    (here / "clamp_off.flag").unlink(missing_ok=True)
    print("lines:", " | ".join(lines))
    print("errors:", errs or "none")
    b.close()

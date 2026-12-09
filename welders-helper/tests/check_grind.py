"""Hands-on root grinding (H2): holds the mouse down on the root bead in the 3D view and walks it round the pipe,
stopping on each bad spot until it's flush, then on each section until the wagon tracks are gone.
Usage: python -I tests/check_grind.py index.html [skip-sections] [hold-through-section] [--size=844x390]
Saves grind_0.png (start), grind_1.png (mid-way, grinder down), grind_2.png (done) in tests/."""
import sys, pathlib, json, math
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
w, h = (int(v) for v in opt.get("size", "844x390").split("x"))
url = pathlib.Path(args[0]).resolve().as_uri() + "?bot&n=1"
skip = {int(x) for x in args[1].split(",")} if len(args) > 1 and args[1] else set()
burn = int(args[2]) if len(args) > 2 else -1
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{}); startJoint(0); const G=__G(); G.ti=G.tasks.indexOf('grind'); G.placed=true; __S3.bead(0,1); enterGrind()"); pg.wait_for_timeout(2500)
    pg.screenshot(path=str(here / "grind_0.png"))
    def wait_for(js, limit=80):
        for _ in range(limit):
            if pg.evaluate(js): return True
            pg.wait_for_timeout(30)
        return False
    pt = lambda a: pg.evaluate(f"__S3.beadPt({a})")
    cur = [0.0]
    def go(a):  # walk the grinder along the bead to clock angle a (radians), letting the camera follow
        d = (a - cur[0] + math.pi) % (2 * math.pi) - math.pi
        n = max(1, int(abs(d) / .07))
        for i in range(1, n + 1):
            q = pt(cur[0] + d * i / n); pg.mouse.move(q["x"], q["y"]); pg.wait_for_timeout(35)
        cur[0] = (cur[0] + d) % (2 * math.pi)
    q = pt(0); pg.mouse.move(q["x"], q["y"])
    spots = pg.evaluate("__G().t.spots.map(s=>s.p)")
    # one lap, like a person would: stop on each spot and each section in the order you come to them
    stops = [(p / 100, "spot", i) for i, p in enumerate(spots)] + [(max(((k + j / 10) / 8 for j in range(1, 10)), key=lambda f: min(min(abs(f * 100 - p), 100 - abs(f * 100 - p)) for p in spots)), "sec", k) for k in range(8) if k not in skip]  # the part of each section furthest from any spot
    for n, (f, kind, i) in enumerate(sorted(stops)):
        go(f * 2 * math.pi)
        js = (f"__G().t.spots[{i}].g>=1.08" if kind == "spot" else f"__G().t.secs[{i}].st==='thru'" if i == burn else f"__G().t.secs[{i}].g>=1.08")
        pg.mouse.down(); ok = wait_for(js, 150); pg.mouse.up()  # grinder down only at each stop, like lifting off between spots
        st = pg.evaluate("JSON.stringify([__G().mode,+(__G().t.chase||0).toFixed(2)])")
        print(f"{kind} {i} at {f*100:.0f}%:", "done" if ok else "NOT done", st)
        if n == 4: pg.mouse.down(); pg.wait_for_timeout(150); pg.screenshot(path=str(here / "grind_1.png")); pg.mouse.up()
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(here / "grind_2.png"))
    t = json.loads(pg.evaluate("JSON.stringify(__G().t)"))
    print("sections:", " ".join(f"{s['st']}:{s['g']:.2f}" for s in t["secs"]))
    print("spots:", " ".join(f"{s['k']}:{s['st']}" for s in t["spots"]), "| through:", t["thru"], "| misses:", t["miss"], "| hot pass used:", round(t["chase"], 2))
    pg.click("#gD"); pg.wait_for_timeout(1200)
    print("result:", pg.evaluate("JSON.stringify({stamp:__G().vd&&__G().vd.v.stamp,detail:__G().vd&&__G().vd.v.detail})"))
    print("errors:", errs or "none"); b.close()

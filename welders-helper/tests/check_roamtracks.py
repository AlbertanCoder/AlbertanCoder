"""Free roam joint part 3: root's in; grab the grinder, open the close-up and grind the wagon tracks and spots
(one lap, grinder down only at each stop), then pull the ground and move up to joint 2.
Usage: python -I tests/check_roamtracks.py index.html [--size=844x390]   Screenshots rt_<n>.png. Fails on script errors."""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
import sys, math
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
    pg.click("#roamB"); pg.wait_for_timeout(500)
    ev = pg.evaluate
    job = lambda: ev("document.getElementById('job').textContent")
    act = lambda: ev("(()=>{const b=document.getElementById('act');return b.hidden?'(none)':b.textContent})()")
    def go(x, z): ev(f"__S3.walkTo({x},{z})"); pg.wait_for_timeout(350)
    def use(): pg.keyboard.press("KeyE"); pg.wait_for_timeout(300)
    # skip to the end of the root: joint placed, clamp off, bead in, ground on
    ev("(()=>{const G=__G(),t=G.t;G.placed=true;t.segs.forEach(s=>s.d=null);t.clamp=true;t.clampOff=1;t.grounded=true;__S3.ground(1);__S3.bead(0,1);t.ph='tracks';roamGrindNew()})()")
    pg.wait_for_timeout(400); print("1", ev("__G().t.ph"), "|", job()[:80])
    ip = ev("__S3.itemPos('grinder')"); go(ip[0], ip[1]); use()
    go(-.9, -1.0); print("2 at the joint:", act()); use(); pg.wait_for_timeout(1500)
    print("3 close-up:", ev("__G().t.close"), "|", job()[:70])
    pt = lambda a: ev(f"__S3.beadPt({a})"); cur = [0.0]
    def walk(a):
        d = (a - cur[0] + math.pi) % (2 * math.pi) - math.pi; n = max(1, int(abs(d) / .07))
        for i in range(1, n + 1):
            q = pt(cur[0] + d * i / n); pg.mouse.move(q["x"], q["y"]); pg.wait_for_timeout(35)
        cur[0] = (cur[0] + d) % (2 * math.pi)
    def wait_for(js, limit=6000):  # checked every frame in the page, so the grinder comes off right on time
        try: pg.wait_for_function(js, timeout=limit); return True
        except Exception: return False
    q = pt(0); pg.mouse.move(q["x"], q["y"])
    spots = ev("__G().t.gr.spots.map(s=>s.p)")
    stops = [(p / 100, "spot", i) for i, p in enumerate(spots)] + [(max(((k + j / 10) / 8 for j in range(2, 9)), key=lambda f: min(min(abs(f * 100 - p), 100 - abs(f * 100 - p)) for p in spots)), "sec", k) for k in range(8)]
    done = 0
    for lap in range(2):
      if lap:  # second time round: only what's still bad
        g = ev("(({secs,spots})=>({secs:secs.map(s=>s.st),spots:spots.map(s=>s.st)}))(__G().t.gr)")
        stops = [s for s in stops if (g["spots"] if s[1] == "spot" else g["secs"])[s[2]] == "bad"]; print("  second pass:", len(stops), "left")
      for n, (f, kind, i) in enumerate(sorted(stops)):
        if ev("__G().t.ph") != "tracks": break
        walk(f * 2 * math.pi)
        js = f"__G().t.ph!=='tracks'||__G().t.gr.{'spots' if kind == 'spot' else 'secs'}[{i}].g>=1.04"
        pg.mouse.down(); ok = wait_for(js); pg.mouse.up(); done += ok
        if not ok: print("  missed", kind, i, ev(f"JSON.stringify([__G().t.gr.sa,__G().t.gr.act,+__G().t.gr.sp.toFixed(1)])"), "wanted", round(f * 100, 1))
        if n == 3 and not lap: pg.mouse.down(); pg.wait_for_timeout(150); pg.screenshot(path=str(here / "rt_1.png")); pg.mouse.up()
    walk(cur[0] + .3); pg.wait_for_timeout(500)  # step off the last spot so it counts as feathered
    gr = ev("(({secs,spots,thru,chase})=>({secs:secs.map(s=>s.st),spots:spots.map(s=>s.st),thru,chase:+chase.toFixed(2)}))(__G().t.gr)")
    print("4 stops done:", done, "of", len(stops), "|", gr)
    print("5", ev("__G().t.ph"), "| close-up:", ev("__G().t.close"), "|", job()[:70])
    gp = ev("__S3.groundPos()"); go(gp[0] - .4, gp[1] - .5); print("6 at the ground clamp:", act()); use()
    pg.screenshot(path=str(here / "rt_2.png"))
    pg.wait_for_timeout(3200); print("7 joint", ev("__G().j") + 1, "|", ev("__G().t.ph"), "| still carrying:", ev("__G().t.carry"), "|", job()[:60])
    pg.screenshot(path=str(here / "rt_3.png")); print("errors:", errs or "none")
    b.close(); sys.exit(1 if errs else 0)

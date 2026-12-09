"""Play the grind step in one drag: feather each spot, then run along each section of root until it's clean.
Usage: python check_grind.py <index.html> [skip-sections] [hold-through-section]
  skip-sections: comma list of sections to leave (e.g. 2,5); hold-through-section: one section to hold on until it goes through"""
import sys, pathlib, json
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding="utf-8")
here = pathlib.Path(__file__).parent
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
skip = {int(x) for x in sys.argv[2].split(",")} if len(sys.argv) > 2 and sys.argv[2] else set()
burn = int(sys.argv[3]) if len(sys.argv) > 3 else -1
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 844, "height": 390}, device_scale_factor=1)
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{}); startJoint(0); const G=__G(); G.ti=G.tasks.indexOf('grind'); enterGrind()"); pg.wait_for_timeout(1200)
    box = pg.locator("#gs").bounding_box(); cy = box["y"] + box["height"] * .5
    X = lambda pc: box["x"] + box["width"] * pc / 100
    pg.locator("#gs").screenshot(path=str(here / "grind_0.png"))
    def wait_for(js, limit=80):
        for _ in range(limit):
            if pg.evaluate(js): return True
            pg.wait_for_timeout(30)
        return False
    spots = pg.evaluate("__G().t.spots.map(s=>s.p)")
    pg.mouse.move(X(spots[0]), cy); pg.mouse.down()
    for i, sp in enumerate(spots):
        pg.mouse.move(X(sp), cy, steps=4); wait_for(f"__G().t.spots[{i}].g>=1.08")
    for k in range(8):
        if k in skip: continue
        pg.mouse.move(X(k * 12.5 + 6.25), cy, steps=4)
        wait_for(f"__G().t.secs[{k}].st==='thru'" if k == burn else f"__G().t.secs[{k}].g>=1.08", 150)
        if k == 3: pg.mouse.up(); pg.locator("#gs").screenshot(path=str(here / "grind_1.png")); pg.mouse.down()
    pg.mouse.up(); pg.wait_for_timeout(200)
    pg.locator("#gs").screenshot(path=str(here / "grind_2.png"))
    t = json.loads(pg.evaluate("JSON.stringify(__G().t)"))
    print("sections:", " ".join(f"{s['st']}:{s['g']:.2f}" for s in t["secs"]))
    print("spots:", " ".join(f"{s['k']}:{s['st']}" for s in t["spots"]), "| through:", t["thru"], "| misses:", t["miss"], "| hot pass used:", round(t["chase"], 2))
    pg.click("#gD"); pg.wait_for_timeout(1200)
    print("result:", pg.evaluate("JSON.stringify({stamp:__G().vd&&__G().vd.v.stamp,def:__G().vd&&__G().vd.v.def,detail:__G().vd&&__G().vd.v.detail,quote:__G().vd&&__G().vd.v.quote})"))
    print("errors:", errs or "none"); b.close()

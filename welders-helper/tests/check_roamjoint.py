"""Free roam joint (S1.3): grab the grinder, buff the pipe end in the close-up, then signal the joint in from the pad.
Usage: python -I tests/check_roamjoint.py index.html [--size=844x390]   Screenshots rj_<n>.png. Fails on script errors."""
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
    pg.click("#roamB"); pg.wait_for_timeout(800)
    job = lambda: pg.evaluate("document.getElementById('job').textContent")
    act = lambda: pg.evaluate("(()=>{const b=document.getElementById('act');return b.hidden?'(none)':b.textContent})()")
    st = lambda: pg.evaluate("__G().t.ph")
    print("1", st(), "|", job())
    ip = pg.evaluate("__S3.itemPos('grinder')"); pg.evaluate(f"__S3.walkTo({ip[0]},{ip[1]})"); pg.wait_for_timeout(500); pg.keyboard.press("KeyE"); pg.wait_for_timeout(300)
    print("2 carrying", pg.evaluate("__G().t.carry"), "|", job())
    pg.evaluate("__S3.walkTo(-0.9,0.9)"); pg.wait_for_timeout(600); print("3 at the pipe end, button:", act())
    pg.screenshot(path=str(here / "rj_1.png"))
    pg.keyboard.press("KeyE"); pg.wait_for_timeout(1500); print("4 close-up:", pg.evaluate("__G().t.close"), "|", job()[:60])
    # drag round the rim like check_buff does
    c = pg.locator("#scene canvas").bounding_box(); cx, cy = c["x"] + c["width"] / 2, c["y"] + c["height"] / 2
    for lap in range(4):
        if st() != "buff": break
        segs = pg.evaluate("__G().t.segs.map(s=>s.d?1:0)")
        for i, d in enumerate(segs):
            if not d: continue
            a = i * math.pi / 4
            q = pg.evaluate(f"(()=>{{const v=new THREE.Vector3(0,0,0);return null}})()")
            pt = pg.evaluate(f"__S3.rimPt({a})"); pg.mouse.move(pt["x"], pt["y"]); pg.mouse.down(); pg.wait_for_timeout(1100); pg.mouse.up()
            if i == 2 and lap == 0: pg.screenshot(path=str(here / "rj_2.png"))
    pg.wait_for_timeout(500); print("5", st(), "| left:", pg.evaluate("__G().t.segs.filter(s=>s.d).length"), "|", job()[:70])
    pg.wait_for_timeout(3000); pg.evaluate("__S3.walkTo(-1.6,1.4)"); pg.wait_for_timeout(500)
    print("6 pad shown:", pg.evaluate("!document.getElementById('spad').hidden"), "|", job()[:70])
    pg.screenshot(path=str(here / "rj_3.png"))
    # steer it in: swing toward 0, then down, then stop
    for _ in range(200):
        t = pg.evaluate("(({x,y,vx,vy,ph})=>({x,y,vx,vy,ph}))(__G().t)")
        if t["ph"] != "bring": break
        c = ("L" if t["x"] > 0 else "R") if abs(t["x"]) > .1 else ("D" if t["y"] > .1 else "S")
        pg.evaluate(f"roamSig('{c}')"); pg.wait_for_timeout(120)
    print("7", st(), "| bumps:", pg.evaluate("__G().t.bumps"), "|", job()[:60]); pg.wait_for_timeout(6000)
    pg.screenshot(path=str(here / "rj_4.png"))
    print("8", st(), "| clamp on:", pg.evaluate("__G().t.clamp"), "| errors:", errs or "none")
    b.close(); sys.exit(1 if errs else 0)

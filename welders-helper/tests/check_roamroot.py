"""Free roam joint part 2: from Kurt's clamp, put the ground on, preheat with the torch and temp stick, belt the rod can
and amp remote, then run Griff's root: hand rods on his call, follow his amp calls, grind his stops. Uses ?rod=6 so it's quick.
Usage: python -I tests/check_roamroot.py index.html [--size=844x390]   Screenshots rr_<n>.png. Fails on script errors."""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
import sys
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
w, h = (int(v) for v in opt.get("size", "844x390").split("x"))
url = pathlib.Path(args[0]).resolve().as_uri() + "?bot&n=1&rod=6"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__S3", timeout=20000); pg.wait_for_timeout(600)
    pg.click("#roamB"); pg.wait_for_timeout(500)
    ev = pg.evaluate
    job = lambda: ev("document.getElementById('job').textContent")
    act = lambda: ev("(()=>{const b=document.getElementById('act');return b.hidden?'(none)':b.textContent})()")
    # skip to Kurt's clamp (buff and signal are covered by check_roamjoint.py)
    ev("(()=>{const t=__G().t;t.segs.forEach(s=>s.d=null);t.ph='fit';t.fitT=0;__G().placed=true})()")
    for _ in range(100):  # Kurt's clamp takes 5 s of game time; a slow run needs longer in real time
        pg.wait_for_timeout(200)
        if ev("__G().t.ph") != "fit": break
    print("1", ev("__G().t.ph"), "|", job())
    def go(x, z): ev(f"__S3.walkTo({x},{z})"); pg.wait_for_timeout(350)
    def use(): pg.keyboard.press("KeyE"); pg.wait_for_timeout(250)
    gp = ev("__S3.groundPos()"); go(gp[0] + .3, gp[1] - .3); print("2 at the ground clamp:", act()); use()
    for k in ["rod", "remote", "torch"]:
        ip = ev(f"__S3.itemPos('{k}')"); go(ip[0], ip[1]); print(f"3 at the {k}:", act()); use()
    go(-.9, -1.0); print("4 at the joint with the torch:", act(), "| temp", round(ev("__G().t.T")))
    pg.keyboard.down("KeyE")
    for _ in range(60):
        pg.wait_for_timeout(200)
        if ev("__G().t.T") > 125: break
    pg.screenshot(path=str(here / "rr_1.png")); pg.keyboard.up("KeyE"); pg.wait_for_timeout(150)
    print("5 heated to", round(ev("__G().t.T")), "| button now:", act()); use()
    print("6", ev("__G().t.ph"), "|", job()[:90])
    # the root: a little bot that does whatever Griff needs most
    ip = ev("__S3.itemPos('grinder')"); shots = 0; log = []
    for i in range(900):
        t = ev("(({ph,call,ready,amps,target,stops,carry,rodT,gT,sw})=>({ph,call,ready,amps,target,stops,carry,rodT,gT,sw}))(__G().t)")
        if t["ph"] != "root": break
        if abs(t["amps"] - t["target"]) > 2:
            d = t["target"] - t["amps"]; pg.keyboard.press("BracketRight" if d > 4 else "BracketLeft" if d < -4 else "Equal" if d > 0 else "Minus")
        if t["call"] and not t["ready"]:
            g = ev("__S3.whoPos('griff')"); go(g[0] + .5, g[1] + (.6 if g[1] > 0 else -.6)); a = act()
            if a.startswith("Hand"): use(); log.append("rod")
        elif t["stops"] > 0 and t["carry"] != "grinder":
            ip = ev("__S3.itemPos('grinder')"); go(ip[0], ip[1]); use(); log.append("grinder")
        elif t["stops"] > 0 and not (t["gT"] or 0) > 0:
            go(-.9, -1.0)
            if act().startswith("Grind"): use(); log.append("stop")
        if t["sw"] and shots == 0: pg.screenshot(path=str(here / "rr_2.png")); shots = 1
        if i == 25: pg.screenshot(path=str(here / "rr_3.png"))
        pg.wait_for_timeout(120)
    print("7 bot did:", " ".join(log))
    print("8", ev("__G().t.ph"), "| patience", ev("__G().pat"), "| stops left", ev("__G().t.stops"), "| amps off for", round(ev("__G().t.badT"), 1), "s |", job()[:70])
    pg.screenshot(path=str(here / "rr_4.png")); print("errors:", errs or "none")
    b.close(); sys.exit(1 if errs else 0)

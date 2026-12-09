"""Free roam ("Work a joint"): starts it from the menu, walks the helper with the keyboard and the on-screen stick,
drags to look, and reports where he ended up. Screenshots roam_<n>.png. Fails on any script error.
Usage: python -I tests/check_freeroam.py index.html [--size=844x390]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
w, h = (int(v) for v in opt.get("size", "844x390").split("x"))
url = pathlib.Path(args[0]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h}, has_touch=False)
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "VALIDATE" not in m.text else None)
    pg.goto(url); pg.wait_for_function("window.__G && window.__S3", timeout=20000); pg.wait_for_timeout(800)
    pg.click("#roamB"); pg.wait_for_timeout(1500)
    pos = lambda: pg.evaluate("(()=>{const g=__S3.mePos();return g.map(v=>+v.toFixed(2)).join(', ')})()")
    print("mode:", pg.evaluate("__G().mode"), "| panel shown:", pg.evaluate("getComputedStyle(document.getElementById('panel')).display!=='none'"), "| start at", pos())
    pg.screenshot(path=str(here / "roam_1.png"))
    pg.keyboard.down("KeyW"); pg.wait_for_timeout(1500); pg.keyboard.up("KeyW"); print("after W 1.5 s:", pos())
    pg.keyboard.down("KeyD"); pg.wait_for_timeout(1000); pg.keyboard.up("KeyD"); print("after D 1 s:", pos())
    s = pg.locator("#stick").bounding_box(); cx, cy = s["x"] + s["width"] / 2, s["y"] + s["height"] / 2
    pg.mouse.move(cx, cy); pg.mouse.down(); pg.mouse.move(cx, cy - 60, steps=4); pg.wait_for_timeout(1500)
    pg.screenshot(path=str(here / "roam_2.png")); pg.mouse.up(); print("after stick up 1.5 s:", pos())
    c = pg.locator("#scene canvas").bounding_box(); x0, y0 = c["x"] + c["width"] * .7, c["y"] + c["height"] * .4
    pg.mouse.move(x0, y0); pg.mouse.down(); pg.mouse.move(x0 - 200, y0, steps=8); pg.mouse.up(); pg.wait_for_timeout(800)
    pg.screenshot(path=str(here / "roam_3.png"))
    act = lambda: pg.evaluate("(()=>{const b=document.getElementById('act');return b.hidden?'(no button)':b.textContent})()")
    print("truck box (its own frame):", pg.evaluate("__S3.rigBox()"))
    for k in ["grinder", "rod", "torch", "remote"]:
        ip = pg.evaluate(f"__S3.itemPos('{k}')")
        pg.evaluate(f"__S3.mePut({ip[0]}-0.6,{ip[1]}-0.15)")  # just behind the truck; pg.wait_for_timeout(500)
        print(f"next to the {k} (me at {pos()}): button says '{act()}'", end="")
        pg.keyboard.press("KeyE"); pg.wait_for_timeout(300); print(" | carrying:", pg.evaluate("__G().t.carry"))
    pg.wait_for_timeout(600); pg.screenshot(path=str(here / "roam_4.png"))
    gp = pg.evaluate("__S3.whoPos('griff')"); pg.evaluate(f"__S3.mePut({gp[0]}+0.9,{gp[1]}+0.5)"); pg.wait_for_timeout(500)
    print("next to Griff: button says", repr(act()))
    pg.click("#act"); pg.wait_for_timeout(400); print("Griff says:", pg.evaluate("document.getElementById('wline').textContent"))
    pg.click("#rquit"); pg.wait_for_timeout(500)
    print("after Menu: menu shown:", pg.evaluate("!document.getElementById('intro').hidden"), "| errors:", errs or "none")
    b.close(); sys.exit(1 if errs else 0)

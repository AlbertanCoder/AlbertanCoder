"""Shots of the 3D scene from the game's camera views. Usage: python views.py <index.html> <prefix> <view> [view...] [--clock=H.hh] [--js=extra]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
args = [a for a in sys.argv[2:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[2:] if a.startswith("--"))
prefix, views = args[0], args[1:]
url = pathlib.Path(sys.argv[1]).resolve().as_uri() + "?bot&n=1"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.__G && window.__F", timeout=20000)
    pg.evaluate("startShift(1,{});startJoint(0);" + opt.get("js", ""))
    if "clock" in opt: pg.evaluate(f"__G().clock={opt['clock']}")
    for v in views:
        pg.evaluate(f"__S3.view('{v}')"); pg.wait_for_timeout(1500)
        if "drag" in opt:
            pg.mouse.move(400, 360); pg.mouse.down()
            for k in range(1, 21): pg.mouse.move(400 + int(opt["drag"]) * k / 20, 360 + int(opt.get("dragy", 0)) * k / 20)
            pg.mouse.up()
        if "wheel" in opt:
            pg.mouse.move(400, 360)
            for k in range(10): pg.mouse.wheel(0, int(opt["wheel"]) / 10); pg.wait_for_timeout(60)
        pg.wait_for_timeout(int(opt.get("wait", 2500)))
        out = here / f"{prefix}_{v}.png"; pg.screenshot(path=str(out)); print(v, "->", out.name)
    print("errors:", errs or "none")
    b.close()

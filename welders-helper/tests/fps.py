"""Frames per second during Griff's root pass. Usage: python fps.py <html> [<html>...]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
JS = "new Promise(r=>{let n=0;const t0=performance.now();const f=()=>{n++;if(performance.now()-t0<4000)requestAnimationFrame(f);else r(n/((performance.now()-t0)/1000))};requestAnimationFrame(f)})"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for h in sys.argv[1:]:
        pg = b.new_page(viewport={"width": 844, "height": 390})
        pg.goto(pathlib.Path(h).resolve().as_uri() + "?bot&n=1"); pg.wait_for_function("window.__G && window.__F", timeout=20000)
        pg.evaluate("startShift(1,{});startJoint(0)"); pg.wait_for_timeout(1500); idle = pg.evaluate(JS)
        pg.evaluate("enterRoot()"); pg.wait_for_timeout(1500); weld = pg.evaluate(JS)
        print(f"{pathlib.Path(h).name}: not welding {idle:.1f} fps, welding {weld:.1f} fps"); pg.close()
    b.close()
